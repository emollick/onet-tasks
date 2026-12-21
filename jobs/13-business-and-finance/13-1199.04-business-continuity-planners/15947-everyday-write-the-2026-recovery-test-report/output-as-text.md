# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026\_Recovery\_Test\_Report.docx

[Open the file](output/2026_Recovery_Test_Report.docx) · Word document, 157 KB

Mid-City Employees Federal Credit Union \| Test date: Saturday, July 18, 2026 \| Report date: August 17, 2026  
Prepared by Ryan Whitfield, Fourth Street Cooperative Services, LLC

#### 1. Summary

On July 18 the credit union rehearsed losing its Main Office to a flood, recovering its systems at a backup site in Sterling, Virginia, and working from Brookland.

**Mid-City can lose its Main Office and serve members from Brookland the same day, but it could not have sent a wire, and it would have lost every document scanned the day before.** Phones and the core system came back inside their targets and much faster than in 2025. Of six objectives, two were met, three were partially met and one was not met.

| **Objective**                      | **Target**                                                                        | **Result**                                                                      | **Rating**        |
|------------------------------------|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------|-------------------|
| **1. Declare and notify**          | Declare in 60 min. All 6 leads confirm in 30 min. 90% of staff confirm in 60 min. | Declared in 40 min. 6 of 6 leads in 27 min. **22 of 26 staff (85%) in 60 min.** | **Partially met** |
| **2. Recover the core system**     | Usable in 4 h. Lose no more than 30 min of data.                                  | Usable in 3 h 25 min. Lost 14 min.                                              | **Met**           |
| **3. Recover document imaging**    | Usable in 8 h. Lose no more than 24 h of data.                                    | Usable in 5 h 40 min. **Lost 32 h 30 min.**                                     | **Partially met** |
| **4. Relocate to Brookland**       | 8 essential staff in 90 min. 6 workstations in 3 h.                               | **6 of 8 staff in 90 min. 5 of 6 workstations in 3 h.**                         | **Not met**       |
| **5. Process member transactions** | 95% of 42 scripts pass. Every critical script passes.                             | 40 of 42 passed (95.2%). **One critical script failed: wire approval.**         | **Partially met** |
| **6. Redirect the main number**    | At Brookland in 2 h. 9 of 10 test calls answered.                                 | 48 min. 9 of 10 answered.                                                       | **Met**           |

**Three problems could stop a recovery. Fix them by September 16.**

- **Wires.** The second approver’s security token was locked in the Main Office safe, and nobody had the PIN for the phone fallback. Wires stopped at this same step in 2025.

- **Imaging backups.** The last two Friday backups before the test failed. The warnings went to the mailbox of an employee who left in January.

- **An expired certificate at the recovery site.** It cost 58 minutes and would have hit any real recovery after June 30. This one is Fourth Street’s failure, not the credit union’s.

**Last year’s findings: two of five are fixed.** The tracker shows all five closed. Phone redirect (25-01) and core recovery (25-03) are fixed. Staff notification (25-02), the wire token (25-04) and relocation equipment (25-05) are not, and should be reopened.

**What we ask of the board:** support reopening those three findings, and have the Supervisory Committee see proof that the three 30-day fixes work before the NCUA examination in October. Section 8 lists 12 findings with an owner and target date for each action.

#### 2. Purpose and scope

This was the credit union’s annual recovery test. It asked one question: if the Main Office is lost, can Mid-City declare a disaster, bring back its core system and document imaging at the Sterling, Virginia recovery site, and serve members from Brookland within the recovery times the board approved on March 25, 2026? It also retested the five findings from June 2025. It was a functional test: staff did the real recovery work in an isolated environment while production kept running.

[TABLE]

##### How results were measured

The rules below were set in the test plan before the test and were not changed.

- **Recovery time (RTO)** runs from the disaster declaration until the business owner signs off that the system is usable. A server being up does not count.

- **Data loss (RPO)** runs back from the disruption to the last transaction recovered or, for a system restored from backup, to the time of the backup used.

- **A workstation is ready** when it is set up, on the branch network and signed on to the recovery domain.

- **A script that fails, then passes on retest, counts as a pass.** The first failure is still reported. A script not run counts as not passed.

- **Ratings:** Met means every criterion was satisfied, Partially met means some were, and Not met means none were.

##### Who wrote this report

Fourth Street planned the test, ran the recovery site and wrote this report, so it is not an independent review. A Supervisory Committee member observed at Brookland. The author did not attend and worked from the records listed in the appendix. They run through July 21, 2026, so any repairs made since then are not reflected.

#### 3. Planning and schedule

Fourth Street planned the test with the VP Operations, who was the sponsor, and the IT Manager. Planning took about three months. The plan raised the bar from 2025: the core data loss target fell from 4 hours to 30 minutes, scripts rose from 28 to 42, the script pass mark rose from 85% to 95%, and imaging was added.

| **Date (2026)**  | **Milestone**                                                                                                                                       |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| April 14         | Kickoff. 2025 findings and the new business impact analysis (BIA) reviewed.                                                                         |
| April 28, May 12 | Objectives and success criteria agreed, then scenario and scripts drafted                                                                           |
| May 19           | Plan issued for a Saturday, June 13 test                                                                                                            |
| June 9           | Test moved to July 18 because the core vendor scheduled a release for June 12 to 14. Objectives unchanged. Plan v1.1 approved by the VP Operations. |
| July 9           | 90-minute walkthrough with team leads at Brookland                                                                                                  |
| July 10          | Staff told the date, but not the scenario or start time                                                                                             |
| July 16          | Go / no-go call: go                                                                                                                                 |

Participants: 18 on site, plus the remaining staff, who only had to confirm the notification

| **Role**                                      | **Filled by**                                                                                        |
|-----------------------------------------------|------------------------------------------------------------------------------------------------------|
| Exercise lead and Brookland recorder          | Fourth Street exercise lead                                                                          |
| Recovery engineer and Sterling recorder       | Fourth Street infrastructure engineer                                                                |
| Declaring authority                           | Chief Executive Officer                                                                              |
| Sponsor; business owner of core and imaging   | VP Operations                                                                                        |
| Other team leads                              | IT Manager; Branch Manager, Main Office; Payments Manager; Contact Center Supervisor                 |
| Essential staff (8), all from the Main Office | Head teller, two tellers, loan officer, loan processor, payments specialist, two contact center reps |
| Site host                                     | Head teller, Brookland                                                                               |
| Observer                                      | Supervisory Committee member                                                                         |

#### 4. How the test was run

**Scenario.** Early on a Saturday, a water main breaks on 14th Street NW and floods the electrical vault at the Main Office. Power and the server room are lost. Nobody can enter for at least 72 hours, and nothing inside can be used or retrieved. Brookland and the Sterling site are unaffected.

The test ran close to schedule and ended 10 minutes late. Times are Eastern, from the two logs. The two recorders checked their clocks against each other before the start.

| **Actual** | **Planned** | **Event**                                                                                                                                                   |
|------------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 08:00      | 08:00       | Start of test. Main Office lost. Replication to Sterling paused to simulate the loss.                                                                       |
| 08:25      | 08:25       | Building engineer reports at least 72 hours before re-entry                                                                                                 |
| 08:40      | By 08:45    | CEO declares a disaster and names Brookland as the alternate site. **Recovery clocks start.**                                                               |
| 08:46      | By 08:45    | First notification message goes to all 26 staff                                                                                                             |
| 09:20      |             | Core data recovered. Last transaction is an ATM withdrawal at 07:46:22.                                                                                     |
| 09:28      |             | Main number is landing at Brookland                                                                                                                         |
| 09:33      |             | Friday night’s imaging backup found to have failed. Thursday night’s is used instead.                                                                       |
| 10:22      | By 10:10    | Last of the 8 essential staff arrives                                                                                                                       |
| 10:36      |             | Core sign-on page will not open at Brookland. The cause is an expired certificate at the recovery site.                                                     |
| 10:45      | 10:45       | “Reporter” calls to ask if deposits are safe. CEO answers at 11:02 from the plan’s holding statement.                                                       |
| 11:34      |             | New certificate installed. Sign-on page opens at Brookland.                                                                                                 |
| 11:36      | 11:30       | Core handed over for validation                                                                                                                             |
| 12:05      |             | VP Operations signs off the core. Remaining scripts begin (planned 12:00, finished 14:44 against 14:30).                                                    |
| 12:30      | By 11:40    | Sixth and last relocation workstation ready                                                                                                                 |
| 13:05      |             | Payments Manager signs off ACH, balanced to the settlement total                                                                                            |
| 13:31      |             | Second wire approval fails. Tried again at 13:47 and fails again.                                                                                           |
| 14:20      | 14:30       | VP Operations signs off imaging, noting that Friday’s scans are missing                                                                                     |
| 15:10      | 15:00       | End of test. Debrief with all participants from 15:20 to 16:05.                                                                                             |
| 16:45      | By 17:30    | Recovery environment torn down and test data wiped. Replication resumed at 16:52 and caught up at 16:58. At 17:10 production checked: no test items posted. |

#### 5. Results by objective

The six objectives had 13 success criteria. Eight were satisfied and five were not.

| **Objective and criterion**          | **Target**             | **Result**                           | **Satisfied?** |
|--------------------------------------|------------------------|--------------------------------------|----------------|
| **1a.** Declaration decision         | 60 min from disruption | 40 min                               | Yes            |
| **1b.** Team leads confirm           | 6 of 6 in 30 min       | 6 of 6 in 27 min                     | Yes            |
| **1c.** All staff confirm            | 90% in 60 min          | 22 of 26, 84.6%                      | No             |
| **2a.** Core usable                  | 4 h                    | 3 h 25 min (08:40 to 12:05)          | Yes            |
| **2b.** Core data loss               | 30 min                 | 13 min 38 s (07:46:22 to 08:00)      | Yes            |
| **3a.** Imaging usable               | 8 h                    | 5 h 40 min (08:40 to 14:20)          | Yes            |
| **3b.** Imaging data loss            | 24 h                   | 32 h 30 min (Thu 23:30 to Sat 08:00) | No             |
| **4a.** Essential staff at Brookland | 8 of 8 in 90 min       | 6 of 8. All 8 at 1 h 42 min          | No             |
| **4b.** Workstations ready           | 6 of 6 in 3 h          | 5 of 6. All 6 at 3 h 50 min          | No             |
| **5a.** Scripts passed               | 95% of 42              | 40 of 42, 95.2%                      | Yes            |
| **5b.** Critical scripts passed      | All 20                 | 19 of 20. Wire approval failed       | No             |
| **6a.** Calls landing at Brookland   | 2 h                    | 48 min (08:40 to 09:28)              | Yes            |
| **6b.** Test calls answered in 60 s  | 9 of 10                | 9 of 10. Slowest answer 41 s         | Yes            |

Figure 1. Time to recover, measured from the declaration

(picture: Bar chart of hours from declaration to recovery against target. Main number 48 min against 2 h. Essential staff 1 h 42 min against 1 h 30 min. Workstations 3 h 50 min against 3 h. Core 3 h 25 min against 4 h, including a 58 minute certificate delay. ACH 4 h 25 min against 6 h. Imaging 5 h 40 min against 8 h. Outgoing wires not recovered when the test ended at 6 h 30 min, against 6 h.)

##### Objective 1. Declare and notify: partially met

The CEO declared in 40 minutes using the checklist in the plan. All six team leads confirmed within 27 minutes of the first message.

Staff confirmation fell short: 22 of 26 within the hour, when 24 were needed. The AlertRoster dashboard showed 24 of 26 at 10:30, but two of those came after the hour, at 74 and 96 minutes. The other two people were never reached:

- A member services rep at the Main Office changed her cell number in April. The roster had the old one and no home number.

- The HR and Office Coordinator had been on leave since mid-June but was still set as active.

The roster check due June 30 should have caught both. It did not happen because the HR and Office Coordinator does it, and nobody covers when she is away. With a correct roster, 23 of 25 (92%) could have confirmed in time and met the target.

The two late confirmations have a different cause. Both part-timers said they ignore texts from numbers they do not know. AlertRoster also made no contact attempts between 30 and 60 minutes after the first message, so anyone missed in the first four tries was not contacted again until the hour was up.

##### Objective 2. Recover the core system: met

Continuous replication, added in March after the 2025 test, worked as intended. The data was at Sterling within minutes, and 25 of 25 sample balances matched production.

The result was closer than it looks. The core was ready 35 minutes inside its 4-hour limit, after losing 58 minutes to a certificate on Fourth Street’s recovery gateway that had expired on June 30. Without that delay it would have been ready in about 2 hours 27 minutes. The certificate was not in Fourth Street’s monthly readiness check or in the core recovery runbook (DR-01). The renewal then waited 17 minutes because only one person is registered to approve it, and he was running the exercise. Had he been out of reach for another 35 minutes, the target would have been missed.

The database consistency check also took 40 minutes against 15 in the runbook, because the database has grown about 30% since that number was set.

##### Objective 3. Recover document imaging: partially met

Imaging was usable well inside 8 hours, but from a backup more than a day old. The Friday night full backup had failed because the backup storage was full. The Friday before, July 10, had failed the same way. The newest good copy was from Thursday at 23:30, which put data loss at 32 hours 30 minutes. Had Friday’s backup worked, the loss would have been 8 hours 30 minutes.

All 61 documents scanned that Friday were missing, and the paper was in the closed Main Office. Friday is the busiest scanning day, and some originals are shredded the following week, so a later loss could be permanent.

The IT Manager did not know the backups were failing. Alerts go to the mailbox of a systems administrator who left in January, and it is not forwarded or monitored. The records do not show how many earlier Friday backups failed.

##### Objective 4. Relocate to Brookland: not met

**Staff.** Six of eight essential staff had arrived by 10:10. The payments specialist and the loan processor arrived at 10:17 and 10:22. Both had driven to the Main Office first, because the message said “Essential staff report now” and did not say where. Brookland had been named as the alternate site six minutes before the message went out, but the template has no line for a location. In a real event it would have sent staff to a flooded building.

**Workstations.** Four were ready by 10:48 and five by 11:22. The fifth was slowed by a dead wall jack in the training room. The sixth kit was missing a power adapter and network cable, probably borrowed for a new hire in the spring. The gap was spotted at 09:12 but not closed until 12:30, with an adapter from the training room laptop, which was in the building all along.

##### Objective 5. Process member transactions: partially met

Teller, member account and ACH work ran well. The ACH file balanced to the penny. On the first run 35 scripts passed, 6 failed and 1 was not run. Five of the six failures passed on retest.

| **Area**            | **Scripts** | **Critical** | **Passed first time** | **Passed in the end** |
|---------------------|-------------|--------------|-----------------------|-----------------------|
| Teller              | 12          | 7            | 10                    | 12                    |
| Member accounts     | 6           | 3            | 6                     | 6                     |
| Lending and imaging | 7           | 0            | 6                     | 6                     |
| ACH                 | 5           | 4            | 4                     | 5                     |
| Wires               | 4           | 3            | 3                     | 3                     |
| Cards               | 3           | 1            | 2                     | 3                     |
| General ledger      | 5           | 2            | 4                     | 5                     |
| **Total**           | **42**      | **20**       | **35**                | **40**                |

The seven scripts that did not pass first time

| **Script**       | **What failed**                         | **Cause**                                                           | **Outcome**         |
|------------------|-----------------------------------------|---------------------------------------------------------------------|---------------------|
| WR-03 (critical) | Second person approves an outgoing wire | Token was in the Main Office safe                                   | **Failed twice**    |
| LN-06            | Print a full loan document package      | Forms printer never set up for Brookland                            | **Not run**         |
| GL-04 (critical) | End-of-day batch                        | File path pointed at the Main Office                                | Passed 14:36        |
| AC-03            | Build the ACH return file               | File path pointed at the Main Office                                | Passed 12:59        |
| TL-07, TL-08     | Print a receipt and an official check   | Workstations set to Main Office printers                            | Passed 13:12, 13:18 |
| CD-02            | Order a replacement debit card          | Card vendor had not been told to accept the recovery site’s address | Passed 13:43        |

**Why the wire failed.** Every outgoing wire needs two people, each with a FedLine token. The Payments Manager had hers. The Payments Specialist was issued one last October but was told not to take it home, because of an audit rule on unattended tokens, so it stayed in the Main Office safe. The records do not say why the two tokens are handled differently. The fallback is to phone wires to the corporate credit union, but nobody had the current callback PIN, which was changed last fall. In a real loss of the Main Office, no outgoing wire could have gone out until a second token was found. Mid-City sends about five a day.

The 95% script target was met by one script. One more failure would have left it at 92.9%.

##### Objective 6. Redirect the main number: met

The Contact Center Supervisor redirected the number from home with his own login in 48 minutes, against 2 hours 50 minutes in 2025. Nine of ten test calls were answered by a person, including two placed at the same moment.

The tenth call, the Spanish menu option, rang at an empty Main Office desk and dropped. The written redirect steps leave that option out. It was corrected at 11:14, so for 1 hour 46 minutes after the redirect, Spanish-speaking members could not have reached anyone through their menu option. The objective was met, but this still needs fixing.

##### How this compares with the board’s recovery objectives

The test plan did not set a separate target for every function in the BIA. Measured against the BIA, wires are the one tested function that missed its recovery time.

| **Function (tier)**                           | **BIA limit** | **Recovered in**                                                                                    | **Result**        |
|-----------------------------------------------|---------------|-----------------------------------------------------------------------------------------------------|-------------------|
| Phones (1)                                    | 2 h           | 48 min                                                                                              | **Met**           |
| Share and loan accounting, teller (1)         | 4 h           | 3 h 25 min                                                                                          | **Met**           |
| ACH (1)                                       | 6 h           | 4 h 25 min                                                                                          | **Met**           |
| Wires (1)                                     | 6 h           | Outgoing wires still unavailable when the test ended at 6 h 30 min. Incoming wires could be posted. | **Not recovered** |
| Document imaging, file server (2)             | 8 h           | 5 h 40 min                                                                                          | **Met**           |
| General ledger, cash position, end of day (2) | 24 h          | 6 h 04 min (last script passed)                                                                     | **Met**           |

#### 6. Analysis

Mid-City’s recovery is much faster than a year ago. The replication and second phone login added after the 2025 test paid off. People knew their jobs. Most of what went wrong on July 18 fits three patterns.

- **The recovery still leaned on the Main Office.** The token was in its safe. File paths and printers pointed at it. The Spanish menu option rang there. The message did not tell staff not to go there. Each was a small setting or habit that nobody sees until the building is gone.

- **Routine checks had stopped, and nobody noticed.** The June 30 roster check was missed. The kits had not been checked since February 12. Backup failures went to a dead mailbox. Fourth Street’s monthly readiness check did not cover the certificate.

- **Several steps depended on one person.** One person checks the roster, and one can approve a certificate. One engineer ran both the core and imaging recoveries.

Compared with 2025

| **Measure**                       | **June 2025**    | **July 2026**    |
|-----------------------------------|------------------|------------------|
| Time to declare                   | 52 min           | 40 min           |
| Staff confirmed within 60 minutes | 19 of 25 (76%)   | 22 of 26 (85%)   |
| Main number redirected            | 2 h 50 min       | 48 min           |
| Core system usable                | 5 h 10 min       | 3 h 25 min       |
| Core data lost                    | 3 h 05 min       | 14 min           |
| Workstations ready at 3 hours     | 4 of 6           | 5 of 6           |
| All six workstations ready        | 4 h 20 min       | 3 h 50 min       |
| Scripts passed                    | 24 of 28 (85.7%) | 40 of 42 (95.2%) |
| Second wire approval at Brookland | Failed, no token | Failed, no token |

Ratings are not directly comparable between years, because several targets are tougher and imaging is new.

**What participants said.** Fourteen feedback cards came back. On a 5-point scale, people knew their role better (4.3, up from 3.7) and found the procedures easier to follow (3.6, up from 2.8). The one score that fell was “The instructions I got when the test started were clear” (2.9, down from 3.1), which fits the missing location.

##### What this test does not prove

- **A surprise on a working day.** Staff knew the date, leads had walked through the plan, and both offices were closed. The core was usable 4 hours 5 minutes after the disruption. On a weekday both offices would have had members waiting. An offline teller procedure exists, but nobody has practiced it since 2023.

- **Recovery by anyone else.** The same engineer ran both runbooks. The test did not show that a second person could.

- **Full load.** The recovery systems carried test activity only.

- **Vendor-hosted services and the return to production.** Both were out of scope.

- **Notifying NCUA.** It was not part of the test, and the records do not mention it.

The test also carried its own risk. Replication was paused from 08:00 to 16:52, so for almost nine hours production did not have its normal off-site protection. The plan does not say this risk was considered. Next year’s plan should shorten the pause or have it formally accepted.

#### 7. Where last year’s findings stand

The tracker, last updated July 2, 2026, shows all five closed. Two are fixed. On the other three, the first step was taken but the problem was still there on July 18.

| **No.**   | **2025 finding**                                                   | **What was done**                                                     | **What the test showed**                                                                                                                                             | **Standing**             |
|-----------|--------------------------------------------------------------------|-----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| **25-01** | Main number took 2 h 50 min to redirect. One person had the login. | Second login issued and steps written. Closed 09/12/2025.             | Redirected from home in 48 min. The steps miss the Spanish option (new finding 26-08). The IT Manager’s login was not used in the test.                              | **Fixed**                |
| **25-02** | 76% of staff confirmed in 60 min. Contact details out of date.     | Quarterly roster check set up. Closed 01/09/2026.                     | 85% confirmed, still short of 90%. The check was done in December and March, then missed on June 30. Two days later the tracker was updated and still said “closed.” | **Not fixed: reopen**    |
| **25-03** | Core took 5 h 10 min against 4 h.                                  | Continuous replication live and runbook rewritten. Closed 03/17/2026. | Usable in 3 h 25 min with 14 min of data lost. The runbook has gaps (26-03, 26-07), but the original problem is gone.                                                | **Fixed**                |
| **25-04** | Second wire approver had no token at the alternate site.           | Token issued. Closed 10/22/2025.                                      | The same step failed for the same reason. The action called for a token usable from the alternate site, and it was kept in the Main Office safe.                     | **Not fixed: reopen**    |
| **25-05** | 4 of 6 workstations ready in 3 h. Equipment not on hand.           | Six kits built. Closed 02/12/2026.                                    | Five of six in 3 h. The kits helped, but the quarterly check that was part of the action was never done, and Kit 6 was incomplete.                                   | **Partly fixed: reopen** |

The common cause is how items get closed. Each was closed when something was bought, issued or set up, not when it was shown to work. Two of the three also included a repeating check, and nothing on the tracker follows a check once its item is closed.

#### 8. Findings and recommendations

Priorities follow the test plan. **High** could keep a function from being recovered within its time or data limit (fix within 30 days, by September 16, 2026). **Medium** slows recovery or leaves it to luck or one person (within 90 days, by November 15, 2026). **Low** is an improvement to make before the next annual test.

Owners and dates are Fourth Street’s proposals and have not yet been agreed with the people named. An action should be closed only when someone other than its owner has seen the proof in the last column.

[TABLE]

#### 9. Conclusions

Mid-City showed that it can lose its Main Office, recover its core system within the board’s limits and serve members from Brookland the same day. A year ago it could not do that in time.

It also showed that it cannot yet send a wire from Brookland, that imaging backups were failing unnoticed, and that three problems reported as fixed were not. Most of the fixes are small. The problems lasted because nobody was required to prove the fix or keep checking it.

If the High items are done by September 16 and shown to work, the gaps that could stop a recovery will have been addressed before the October examination. This test supports the annual testing called for in the NCUA guidelines at 12 CFR Part 749, Appendix B. The next annual test is due in summer 2027.

#### Appendix. Records used

This report is based on the 2026 Recovery Test Plan v1.1 (June 9, 2026), the Brookland and Sterling exercise logs and sign-in sheet, the validation and test call results, the AlertRoster delivery report (alert AR-260718-01), the debrief notes, the 2026 BIA recovery objectives, the continuity action tracker (July 2, 2026) and the 2025 Recovery Test Report. Where the records left room for doubt, we did the following:

- **Staff confirmations** were counted from the AlertRoster report against the 60-minute cutoff of 09:46, not from the 10:30 dashboard figure in the log. The employee on leave is included, because she was on the active roster. Leaving her out gives 22 of 25 (88%), still short of the target.

- **Imaging data loss** runs to the time of the backup used, as the plan requires, not to the last document scanned.

- **Certificate approval** is logged at 11:07 at Brookland and 11:09 at Sterling. We used the Sterling time.

- **The certificate delay** of 58 minutes runs from the first error at Brookland (10:36) to the sign-on page opening there (11:34).
