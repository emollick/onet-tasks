# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Q3\_2026\_Control\_Assessment\_Memo.docx

[Open the file](output/Q3_2026_Control_Assessment_Memo.docx) · Word document, 42 KB

**Memorandum**

**To:** The Risk Committee: Samuel George, Chair; Hannah Reyes; and members

**From:** Debra Robertson, Director of Information Security, and Judy Huang, Information Security Engineer

**Date:** November 13, 2026, for the meeting of November 19

**Subject:** Third-quarter assessment of the six reported security controls, as at September 30, 2026

#### Our opinion

At September 30, **five of the six controls were not effective**. Awareness, the only red item on the October dashboard, was partly effective and is the strongest of the six. By our own calculation three of the nine indicators are Green, two Amber and four Red; the dashboard showed eight Green and one Red. The dashboard repeated faithfully what the security tools displayed. But a tool does not report what it cannot see, and most of the differences come from that.

#### The matter that should concern you most

**If we lost the database that runs statement composition and job tracking at White Horse Road, we cannot show that we could get it back.** It is one of our five most critical (tier 1) systems. Since September 2, the night after a change to that server, all 29 nightly backups have left the database out. The backup system logged each as “success with warnings”, and the dashboard counted each as complete. The last backup that holds the data was made on September 1, and there is no other copy. The business approved a loss of at most 24 hours of data; at September 30 it stood at 29 days. Even with a good backup, we estimate a restore would take 26 to 34 hours, against the 8 approved. It was not among the systems tested. The timing points to the server change as the cause, but the records do not prove it.

We put this first because it needs no attacker. An ordinary equipment failure would be enough, and the loss could be permanent. An attack is also least likely to be noticed at this same site: its production-floor computers have no protection software, and its sign-in records stopped reaching our monitoring in August.

#### Mr. George’s question: has the awareness program gone backwards?

**No. The records do not show that it has.** The rise from 6.0% to 14.2% has two causes, and neither is a decline in staff behavior.

First, a mail filter on trial in two departments since August 4 opens every link itself to check it. The dashboard counted 62 recipients as having clicked when only the filter had. Without them, 95 of 1,105 recipients opened the link: **8.6%, which is Amber, not Red**. Second, the August and September messages were harder to spot, by their authors’ own grading, than any sent in the second quarter, so 6.0% and 8.6% do not compare like with like. The one fair comparison is between two messages of medium difficulty: 11.7% opened the one in June and 6.0% the one in July. Meanwhile the share of recipients who reported the message doubled, from 15.7% to 30.7%.

One matched pair is too little to prove that clicking has improved. Nor is the result comfortable: about one in ten opened each of the harder messages, and 34 went on to enter data, against 15 in the second quarter.

#### The six controls

| **Control**                  | **Rating**           | **Our reasons**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------------------------|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Endpoint protection**      | **Not effective**    | 53 of 446 computers had no working protection software. They include all 39 that run the presses, inserters and sorters at White Horse Road. We twice simulated ransomware on one of those, in July and September, and no alert was raised either time. The gap can be counted, but we judge the whole production floor too large a part to call this partly effective.                                                                                                                               |
| **Vulnerability management** | **Not effective**    | 146 serious weaknesses recorded as fixed in August were still there in September, past their deadlines, on 24 Haywood Road servers. Three of those are tier 1. The scanner had lost its view inside the servers and took that to mean “fixed”. For the 12 White Horse Road servers and 34 shared plant computers, the scanner has not been able to look inside since August 9 or earlier. Another 51 computers, including the production floor, are not scanned at all.                               |
| **Security monitoring**      | **Not effective**    | After a change on August 19, the two White Horse Road servers that control sign-ins and access rights stopped sending those records. We detected all six simulated attacks on them in July and none of the six in September. The dashboard put the fall in alerts down to tuning. Tuning touched two kinds of alert; all eight kinds stopped at White Horse Road. Outside weekday office hours, an analyst took 4 hours 20 minutes on average to respond to an alert, against 23 minutes within them. |
| **Security awareness**       | **Partly effective** | Nine in ten recipients did not open the link, and reporting is rising and faster. But harder messages still catch about one in ten, and most recipients do not report.                                                                                                                                                                                                                                                                                                                                |
| **Removal of leaver access** | **Not effective**    | 32 of 95 leavers kept access for more than 24 hours: 8 of 44 employees and 24 of 51 agency workers. Five agency accounts were still open on October 1. Four leavers’ accounts were used more than a day after the last shift. One administrator account stayed open for 19 days.                                                                                                                                                                                                                      |
| **Backup and recovery**      | **Not effective**    | The database described above. The Catalogue’s meaning of “not effective” includes failure on a single tier 1 system. The other 33 protected systems each had a backup within its approved limit at September 30, but 26 of them were not tested in the quarter.                                                                                                                                                                                                                                       |

#### The nine indicators: what they are worth as evidence

“Reliance” is how far the indicator, correctly calculated, shows that the control works. “Confidence” is how sure we are of our own figure.

| **Indicator**                                        | **Dashboard** | **Ours**          | **Why the figure differs**                                                                                        | **Reliance on the indicator**                                                  | **Confidence**                     |
|------------------------------------------------------|---------------|-------------------|-------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|------------------------------------|
| KPI-01 Endpoint agent (protection software) coverage | 99.3% Green   | **88.1% Red**     | Dashboard counted only computers that already had the software, some of them retired or duplicated.               | **Limited.** Shows it is installed, not that it stops an attack.               | High                               |
| KPI-02 Scan coverage                                 | 100% Green    | **88.6% Red**     | Dashboard counted only the scanner’s own list.                                                                    | **Limited.** Counts a visit. Only 78.3% were examined inside.                  | High                               |
| KPI-03 Remediation within time limit                 | 97.6% Green   | **72.2% Red**     | 302 fixes were recorded by a scan that could not look inside the computers. 146 reappeared; 156 are unproven.     | **None** this quarter. The scanner took “cannot see” for “fixed”.              | Moderate: 72% to 85%, so not Green |
| KPI-04 Time to acknowledge                           | 65 min Green  | **110 min Amber** | Dashboard included 354 alerts answered by software in about a minute or less. The Catalogue counts analysts only. | **Limited.** Says nothing of attacks that raise no alert.                      | High                               |
| KPI-05 Log source health                             | 100% Green    | **100% Green**    | Same.                                                                                                             | **None.** One record a day passes. Two sources passed on under 1% of normal.   | High                               |
| KPI-06 Phishing click rate                           | 14.2% Red     | **8.6% Amber**    | Dashboard counted the mail filter’s clicks.                                                                       | **Moderate.** Depends on how hard the messages are.                            | High                               |
| KPI-07 Leaver access removal                         | 97.7% Green   | **66.3% Red**     | Dashboard left out agency workers and timed the service ticket, not the departure.                                | **Substantial,** for network accounts only.                                    | High                               |
| KPI-08 Backup job completion                         | 99.6% Green   | **98.6% Green**   | 29 backups did not contain the database.                                                                          | **None** for a single critical system. Counts jobs, not what can be recovered. | High                               |
| KPI-09 Restore test success                          | 100% Green    | **100% Green**    | Same.                                                                                                             | **Low.** 7 of 34 systems; 1 of 5 in tier 1; none timed against its limit.      | High for the count                 |

#### How we know

We worked from system extracts taken on October 1, not from the dashboard. Where we could, we set one record against another that is kept independently. The main findings rest on this evidence:

- **The database backup.** A full backup of that server read about 6,100 GB in July and August. From September 6 it read about 23 GB, and the log names the database files left out.

- **Monitoring at White Horse Road.** Daily records from the two servers fell by more than 99% overnight. The September test confirmed the effect: six attacks, no alert.

- **Fixes that were not fixes.** The scan log shows the scanner was shut out of 70 computers after a security setting changed on August 13. When access returned at Haywood Road, 146 of the “fixed” weaknesses were still there.

- **The mail filter’s clicks.** All 65 of its openings came within 14 seconds of delivery, from one block of internet addresses, and only in the two departments on trial.

- **Computers and leavers.** We matched the network, directory and protection software records machine by machine, and HR and agency end dates against the time each account was closed.

We also reproduced all nine dashboard figures before explaining any difference, and every count can be repeated from the workbook. Two points are judgment rather than record. We treat the 39 production-floor computers as within scope, because the Catalogue covers any Company workstation running Windows; without them, KPI-01 would be Amber and KPI-02 Green. And the restore time is an estimate from smaller tests. You should also know that Ms. Huang is one of the analysts whose response times are measured in KPI-04.

#### What we cannot establish

- **Whether White Horse Road was attacked after August 19.** The sign-in records that would show it did not reach us. We can say that we would not have seen an attack there, not that there was none.

- **How many serious weaknesses the White Horse Road servers have now.** The scanner cannot see them, and the change records show that server updates were cancelled in July, reached only 9 of 36 Windows servers in August, and were put off at that site in September. Our rating rests on the failures proved at Haywood Road; the true position may be worse.

- **Whether the September 1 database backup is still held and would restore.** The records do not give a retention period, and it has not been tested. Until that is known, the Committee should assume there is no usable copy.

- **Who used the four leavers’ accounts, or for what.** We know only that they were signed in to. We cannot say whether any harm was done.

- **Whether earlier quarters were overstated too.** We could recheck only KPI-04, which was 111 minutes in the second quarter, not 66, and KPI-06, which was correct. Please do not rely on the dashboard’s upward trends for the others.

- **Whether anything has been put right since October 1.** Our records end there. The ratings describe September 30 and may not describe today.

## Q3\_2026\_Control\_Assessment\_Workbook.xlsx

[Open the file](output/Q3_2026_Control_Assessment_Workbook.xlsx) · Excel workbook, 1.3 MB

**Sheet: Summary**

| Third-quarter 2026 control indicators: values and status |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Brushy Creek Statement Services, Inc.  \|  Quarter: July 1 to September 30, 2026  \|  Definitions and thresholds: ISP-014 version 3.2  \|  Source extracts taken October 1, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every figure on this sheet is a formula that leads back to the source rows on the K sheets. "Dashboard" is the figure circulated on October 9. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Indicator | Counted | Out of | Q3 value | Status | Dashboard value | Dashboard status | Why the figure differs | Reliance as evidence the control works | What limits that reliance | Confidence in our figure | Green at | Amber to | Better is |
| KPI-01 | Endpoint agent coverage | 393 | 446 | 0.8812 | Red | 0.9927 | Green | Dashboard divided the agent console by itself, so a machine with no agent was never counted. It also counted 13 duplicate or retired records and 5 agents that had gone silent. | Limited | Shows that the agent is present and reporting, not that it stops an attack. 21 plant computers are set to alert but not block. | High. Four independent lists agree machine by machine. | 0.97 | 0.92 | High |
| KPI-02 | Scan coverage | 395 | 446 | 0.8857 | Red | 1 | Green | Dashboard divided the scanner's target list by itself. 51 machines are not on that list. | Limited | Counts a visit, not an examination. Of the 395 scanned, 46 could not be looked inside in September; with full access the figure is 78.3%. | High | 0.97 | 0.9 | High |
| KPI-03 | Remediation within time limit | 855 | 1185 | 0.7215 | Red | 0.9764 | Green | 302 closures came from a scan that could not look inside the machine. 146 of them reappeared on September 13; 156 are not shown to have been fixed in time. | None this quarter | The scanner treats "cannot see" as "fixed". It also cannot count weaknesses it did not see. | Moderate. True figure lies between 72.2% and 85.3%. Not Green on any reading. | 0.9 | 0.75 | High |
| KPI-04 | Time to acknowledge (mean minutes) | 496 | mean of these | 110.276 | Amber | 65 | Green | 354 alerts were acknowledged by an automated playbook in under two minutes. The catalogue counts acknowledgement by an analyst. | Limited | Times only the alerts that are raised; White Horse Road directory raised none after August 19. The mean hides 23 minutes in weekday hours and 260 at other times. | High | 90 | 180 | Low |
| KPI-05 | Log source health | 33 | 33 | 1 | Green | 1 | Green | No difference. | None | One event in a day passes. Two sources pass while sending less than 1% of their normal records. | High | 0.98 | 0.95 | High |
| KPI-06 | Simulated phishing click rate | 95 | 1105 | 0.086 | Amber | 0.142 | Red | 62 of the 157 recipients counted had not opened the link. A mail filter on trial in two departments had opened it. | Moderate | Depends on how hard the messages are, and that changed between quarters. The reporting rate is needed beside it. | High | 0.05 | 0.1 | Low |
| KPI-07 | Leaver access removal | 63 | 95 | 0.6632 | Red | 0.977 | Green | Dashboard covered employees only, timed the ticket from its release, and missed second accounts. 51 agency leavers had no tickets. | Substantial | Measures the objective directly, but only for directory accounts. Accounts held inside separate applications are not in the extract. | High | 0.95 | 0.85 | High |
| KPI-08 | Backup job completion | 3085 | 3128 | 0.9863 | Green | 0.996 | Green | 29 jobs finished but left out the WHRSQL01 database. | None for a tier 1 system | Counts jobs, not recoverable systems. One critical system can fail every night and the figure stays Green. | High. 99.6% if the 29 are counted; Green either way. | 0.98 | 0.95 | High |
| KPI-09 | Restore test success | 7 | 7 | 1 | Green | 1 | Green | No difference. | Low | 7 of 34 systems, and 1 of 5 in tier 1. The largest restore was 604 GB; WHRSQL01 is 6,420 GB. Results were not compared with approved recovery times. | High for the count. Too few tests to generalize. | 0.95 | 0.85 | High |
|   | Count of indicators |   |   | This assessment |   | Dashboard |   |   |   |   |   |   |   |   |
|   | Green |   |   | 3 |   | 8 |   |   |   |   |   |   |   |   |
|   | Amber |   |   | 2 |   | 0 |   |   |   |   |   |   |   |   |
|   | Red |   |   | 4 |   | 1 |   |   |   |   |   |   |   |   |

**Sheet: Control ratings**

| Control ratings as at September 30, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ratings use the four terms in ISP-014 section 5. The indicators inform the rating; they do not decide it. References are to sheets in this workbook. |   |   |   |   |   |   |
| Ref | Control | Rating | Objective (ISP-014 section 2) | Reasons | Why not the next rating up | Where to check |
| CTL-01 | Endpoint protection | Not effective | Malicious activity on any managed endpoint is blocked or brought to the attention of an analyst. | 53 of 446 endpoints had no working agent: 39 production-floor computers and 6 Macs with no agent, 5 agents silent since before September 17, and 3 degraded. The simulated file encryption on INS-07, a production-floor computer, raised no alert in July or September. | The gap can be counted, which would point to Partly effective. But it covers every production-floor computer at White Horse Road, the machines that print and insert. We judge that to be a material part of the scope. | K01-02 Endpoints; K05 Detection tests |
| CTL-02 | Vulnerability management | Not effective | Known serious weaknesses on managed endpoints are found and removed within the set time. | 146 weaknesses credited as fixed on August 16 were still present on September 13, past their due date, spread over all 24 Haywood Road Windows servers, including three in tier 1. The 12 White Horse Road servers and 34 shared plant computers have not been examined from the inside since August 9 or … | The failure is proved for three tier 1 systems (HAYERP01, HAYDC01, HAYSFTP1), so Unable to conclude would understate it. | K03 Findings; K02-03 Scan access |
| CTL-03 | Security monitoring | Not effective | Attacks on the directory, endpoints and network are seen and acted on promptly, at both sites, day and night. | White Horse Road domain controllers stopped sending sign-in and access-change records on August 19. All six simulated attacks there were detected in July; none was on September 16. At Haywood Road both were detected in each round. Outside weekday hours an analyst took 260 minutes on average to … | The objective names both sites, day and night. One site's directory is unseen, and the night response is slow. | K05 Log sources; K05 Detection tests; K04-05 Alerts |
| CTL-04 | Security awareness | Partly effective | Staff recognize deceptive mail, do not act on it, and report it quickly. | 91.4% of recipients did not open the link. The share who reported rose from 15.7% to 30.7%, and the median time to report fell from 127 minutes in June to 22 in September. But about one in ten opened the two harder messages, 34 entries of data were recorded in the quarter, and most recipients … | Not Effective because opening is above the 5% threshold and is not isolated: in Plant - Insert it was 13.6%, the highest of any department. | K06 Phishing |
| CTL-05 | Removal of leaver access | Not effective | A person who has left can no longer use the Company's systems. | 32 of 95 leavers kept access for more than 24 hours: 8 of 44 employees and 24 of 51 agency workers. Five agency accounts were still enabled on October 1. Four leavers' accounts were signed in to 28 to 53 hours after the last shift. One administrator account stayed open for 19 days. | Agency workers are more than half of all leavers, and nearly half of them kept access. | K07 Leavers |
| CTL-06 | Backup and recovery | Not effective | Each protected system can be restored within its approved recovery time and recovery point. | WHRSQL01 (tier 1) has had no backup holding its database since September 1, and has no other copy. From a good backup it would take an estimated 26 to 34 hours to restore, against 8 approved. It was not tested. Nothing found suggests the other 33 systems lack a recent backup. | ISP-014: the rating is Not effective where the objective is not met for a tier 1 system. | K08 Backup jobs; K09 Restores |

**Sheet: Dashboard bridge**

| From the October dashboard figure to this assessment |   |   |   |   |
|---|---|---|---|---|
| Each dashboard count was first reproduced from the extracts, then changed one step at a time. |   |   |   |   |
| Ref | Step | Counted | Out of | Value |
| KPI-01 | Dashboard: agent console, status Healthy ÷ all console records | 411 | 414 | 0.9928 |
|   | Remove 9 duplicate records of renamed machines (all shown as Healthy) | 402 | 405 | 0.9926 |
|   | Remove 4 retired machines (all shown as Healthy) | 398 | 401 | 0.9925 |
|   | Remove 5 agents that had not reported since September 17 (status still Healthy) | 393 | 401 | 0.98 |
|   | Divide by every managed endpoint in service: add 39 production-floor computers and 6 Macs | 393 | 446 | 0.8812 |
|   | This assessment | 393 | 446 | 0.8812 |
| KPI-02 | Dashboard: scanner target list | 395 | 395 | 1 |
|   | Add 39 production-floor computers, 6 Macs and 6 remote laptops not on the list | 395 | 446 | 0.8857 |
|   | This assessment | 395 | 446 | 0.8857 |
| KPI-03 | Dashboard: recorded fixed in time | 1157 | 1185 | 0.9764 |
|   | Remove closures by a scan that could not look inside | 855 | 1185 | 0.7215 |
|   | This assessment | 855 | 1185 | 0.7215 |
| KPI-04 | Dashboard: all acknowledged alerts, analysts and playbook (mean minutes) | 850 | mean | 64.6091 |
|   | This assessment: acknowledged by an analyst (mean minutes) | 496 | mean | 110.276 |
| KPI-05 | Dashboard and this assessment | 33 | 33 | 1 |
| KPI-06 | Dashboard: recipients with any opening | 157 | 1105 | 0.1421 |
|   | This assessment: recipients opened by a person (3 of the 65 automated openings were for someone who also opened it) | 95 | 1105 | 0.086 |
| KPI-07 | Dashboard: employee tickets closed within 24 hours of release | 43 | 44 | 0.9773 |
|   | Time from end of last shift, all accounts, employees only | 36 | 44 | 0.8182 |
|   | This assessment: add agency workers | 63 | 95 | 0.6632 |
| KPI-08 | Dashboard: recorded as complete by the server | 3114 | 3128 | 0.9955 |
|   | This assessment: remove 29 jobs that left out the database | 3085 | 3128 | 0.9863 |
| KPI-09 | Dashboard and this assessment | 7 | 7 | 1 |

**Sheet: Ranges**

| How far each figure could move on other readings of the records |   |   |   |   |   |
|---|---|---|---|---|---|
| Where a term or record could fairly be read another way, the figure is worked again here. The chosen reading is on the Summary sheet. |   |   |   |   |   |
| Ref | Other reading | Value | Status | Changes our status? | Comment |
| KPI-01 | Leave out all 39 production-floor computers | 0.9656 | Amber | Yes | The catalogue excludes PLCs and lists Windows workstations. These 39 run Windows and are joined to the directory, so they are in. Leaving them out would still not make the figure Green. |
| KPI-01 | Leave out only the 17 that are not in the asset register | 0.9161 | Red | No | INS-16 to INS-18 were installed with a vendor image. We assumed all 17 are Company-owned; the register cannot confirm it. |
| KPI-01 | Count the 3 degraded agents as healthy | 0.8879 | Red | No | Not allowed by the catalogue. |
| KPI-02 | Leave out all 39 production-floor computers | 0.9705 | Green | Yes | The status of KPI-02 depends on these computers being in scope. |
| KPI-02 | Count only scans with full access | 0.7825 | Red | No | The fairer measure of what was examined. |
| KPI-03 | Accept every unproven closure (upper limit) | 0.8532 | Amber | Yes | Only the 146 that reappeared are taken out. |
| KPI-03 | Accept the 50 Haywood Road closures not seen again | 0.7637 | Amber | Yes | The change register shows 9 of 36 Windows servers updated on August 15, so some of the 50 may have been fixed in time. The catalogue dates a fix from the scan that shows it, so we did not count them. |
| KPI-03 | Leave the 156 unproven closures out of both counts | 0.8309 | Amber | Yes | As if they had never been due. |
| KPI-03 | Add August weaknesses that were seen late on Haywood Road servers | 0.6227 | Red | No | None of them was fixed by September 15. White Horse Road would add more; we cannot say how many. |
| KPI-04 | Time the 5 unacknowledged alerts to the last entry in the extract | 116.375 | Amber | No |   |
| KPI-04 | Leave out alerts from authorised tests | 114.98 | Amber | No |   |
| KPI-05 | Count only sources still sending their normal records | 0.9394 | Red | Yes | Not the catalogue definition. Shown because it is nearer to the question the Committee is asking. |
| KPI-06 | Count automated openings as clicks (dashboard) | 0.1421 | Red | Yes | The catalogue counts recipients who opened the link. |
| KPI-07 | Count the 7 re-engaged agency workers as leavers, all late | 0.6176 | Red | No | The catalogue excludes them. |
| KPI-07 | Employees only | 0.8182 | Red | No | Below the Green and Amber thresholds even without agency workers. |
| KPI-08 | Count the 29 incomplete WHRSQL01 jobs as completed | 0.9955 | Green | No | The catalogue does not define "completed". |

**Sheet: Method and limits**

| Method, assumptions and limits |   |
|---|---|
| How to repeat a figure |   |
| 1 | Start at Summary and follow the formula in the Counted or Out of column to the K sheet named in it. |
| 2 | On the K sheet the yellow cells are the totals and the blue columns are tests applied to each row. White columns are copied from the source extract, apart from Group, Area and Comment, which are our labels. |
| 3 | Filter a blue column on 1 or 0 to see exactly which machines, findings, people or jobs were counted. |
| 4 | Dates that set the tests (for example the September 17 agent cut-off) are in yellow cells at the top of the sheet and can be changed. |
| Source files |   |
| 01 Catalogue | ISP-014 version 3.2: definitions, thresholds, ratings |
| 02 Asset sources | Asset register, directory, agent console, network access control. K01-02 sheets |
| 03, 04 Scanner | Findings and host log. K02-03 and K03 sheets. Medium and Low findings are not reported to the Committee and were left out |
| 05, 06, 07 Monitoring | Alerts, daily log volumes, detection tests. K04-05 and K05 sheets |
| 08 Simulations | K06 sheets |
| 09 Joiners and leavers | K07 sheets |
| 10 Backup and restore | K08 and K09 sheets |
| 11 Change register | Used to find the cause of what the figures show |
| 12 Dashboard | Used only for comparison, after our figures were worked |
| Changes that explain the figures |   |
| CHG-4464, Aug 4 | Mail filter opens links at delivery, pilot in Finance and in Claims and Remittance. Cause of the automated openings in KPI-06. |
| CHG-4453, CHG-4480, CHG-4530 | Server updates: July cancelled; August done on 9 of 36 Windows servers; September partly done at Haywood Road and deferred at White Horse Road. Few servers had been updated when the August 16 scan recorded their weaknesses as fixed. |
| CHG-4476, Aug 13 | Security setting turned off remote registry on servers and shared plant computers. The scanner could no longer look inside 70 machines. |
| CHG-4515, Sep 10 | Setting removed from Haywood Road servers only. Findings reappeared at the next scan. |
| CHG-4482, Aug 17 | Alert tuning on two rules, expected to cut those two by about a quarter. Does not explain White Horse Road falling to none on all eight rules. |
| CHG-4488, Aug 19 | White Horse Road event collector retired; forwarding recreated from a default template. Full records stop the same night. |
| CHG-4503, Sep 1 | WHRSQL01 update and service account change. The first backup without the database is the next night. The timing points to this change; the records do not prove the cause. |
| Assumptions |   |
| Production-floor computers | The 39 Windows computers that control presses, inserters, sorters and cameras are managed endpoints. The register lists 22 as "Production equipment"; 17 are not in it. |
| In service | Directory sign-on or network sighting on or after September 1. The directory date can run up to about two weeks behind, so it can leave out a machine but not wrongly include one. |
| Time zones | UTC is taken to Eastern by subtracting 4 hours. Quarter tests on alerts use UTC; using Eastern gives the same 496 alerts and the same mean. |
| Unacknowledged alerts | 5 High or Critical alerts raised on September 30 had no acknowledgement in the extract. They have no time to average and are shown on the Ranges sheet. |
| Restore estimates | System size divided by the slowest and fastest speeds in the seven tests (188 to 248 GB an hour). A very large restore may run at a different speed. |
| Rating of CTL-01 | A judgment between Partly effective and Not effective. The reasons are on the Control ratings sheet. |
| What the records cannot show |   |
| White Horse Road directory, Aug 20 to Sep 30 | Whether an attack took place. The records that would show it did not reach the monitoring system. No alert is not evidence of no attack. |
| White Horse Road servers and shared plant computers | How many serious weaknesses they have now. Nothing has been visible from the inside since August 9 (two computers: August 2). |
| WHRSQL01 | Whether the September 1 copy is still held, whether it would restore, or how long that would really take. |
| Accounts used after departure | Who used the four accounts, or for what. |
| Accounts outside the directory | Whether leavers also kept accounts inside applications that do not use the directory sign-in. |
| Earlier quarters | Q2 could be reworked for KPI-04 (111.1 minutes, against 66 reported) and KPI-06 (6.0%, as reported). The other extracts do not reach back, so the dashboard's rising trends for KPI-01, KPI-02, KPI-03 and KPI-07 should not be relied on. |
| After October 1 | Whether any of these conditions has since been put right. The extracts and the change register end there. |
| Independence | J. Huang, joint author of the memorandum, acknowledged 76 of the 496 alerts timed in KPI-04. J. Stevens and F. Long ran the detection tests. |

**Sheet: K02-03 Scan access**

| Weekly scan: what the scanner could see on each host (file 04) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F = completed with full access (software and updates can be checked).  P = completed but could not look inside ("remote registry not available").  N = host not reached. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Local checks (about 95% of findings) need F. On a P scan they return nothing, and the scanner then records the finding as Fixed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Count by scan |   | 2026-06-07 | 2026-06-14 | 2026-06-21 | 2026-06-28 | 2026-07-05 | 2026-07-12 | 2026-07-19 | 2026-07-26 | 2026-08-02 | 2026-08-09 | 2026-08-16 | 2026-08-23 | 2026-08-30 | 2026-09-06 |
| Full access | F | 382 | 378 | 395 | 382 | 357 | 382 | 395 | 385 | 388 | 376 | 313 | 325 | 312 | 317 |
| Could not look inside | P | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 70 | 70 | 70 | 68 |
| Not reached | N | 13 | 17 | 0 | 13 | 38 | 13 | 0 | 10 | 7 | 19 | 12 | 0 | 13 | 10 |
| Hostname | Directory group | 2026-06-07 | 2026-06-14 | 2026-06-21 | 2026-06-28 | 2026-07-05 | 2026-07-12 | 2026-07-19 | 2026-07-26 | 2026-08-02 | 2026-08-09 | 2026-08-16 | 2026-08-23 | 2026-08-30 | 2026-09-06 |
| HAY-LT-101 | Laptops | F | N | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-102 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-103 | Laptops | F | F | F | F | N | F | F | F | F | F | F | F | F | F |
| HAY-LT-104 | Laptops | F | F | F | F | F | F | F | F | N | F | F | F | F | F |
| HAY-LT-105 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-106 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-107 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-108 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-109 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-110 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-111 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-112 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-113 | Laptops | F | N | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-114 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-115 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-116 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-117 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-118 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-119 | Laptops | F | N | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-120 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | N |
| HAY-LT-121 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-122 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-123 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-124 | Laptops | F | F | F | N | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-125 | Laptops | F | F | F | F | F | F | F | F | F | F | N | F | F | F |
| HAY-LT-126 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-127 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-128 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-129 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-130 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-131 | Laptops | F | F | F | F | N | F | F | F | F | F | F | F | F | F |
| HAY-LT-132 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-133 | Laptops | F | F | F | F | F | F | F | F | F | F | N | F | F | F |
| HAY-LT-134 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-135 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-136 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-137 | Laptops | F | F | F | F | F | N | F | F | F | F | F | F | F | F |
| HAY-LT-138 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-139 | Laptops | F | F | F | F | N | F | F | F | F | F | F | F | F | F |
| HAY-LT-140 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-141 | Laptops | N | N | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-142 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-143 | Laptops | F | F | F | F | N | F | F | F | F | F | F | F | F | F |
| HAY-LT-144 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-145 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-146 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-147 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-148 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-149 | Laptops | F | F | F | F | F | F | F | F | F | N | F | F | F | F |
| HAY-LT-150 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-151 | Laptops | F | F | F | N | F | F | F | F | F | F | F | F | F | F |
| HAY-LT-152 | Laptops | F | F | F | F | F | F | F | F | F | F | F | F | N | F |

… (343 more rows and more columns in the original file)

**Sheet: K01-02 Endpoints**

| KPI-01 and KPI-02: every managed endpoint in service in September (file 02, with scans from file 04) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Directory, network access control, agent console and asset register were matched by hostname, then by serial number or network address. One row per machine. Blue columns are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In service from | 2026-09-01 | ISP-014 s.3: seen on the network or signed on to the directory in the last month of the quarter |   |   |   |   |   |   |   |   |   |   |   |
| Agent must have reported since | 2026-09-17 | ISP-014 s.3: reported in the last 14 days of the quarter (September 17 to 30) |   |   |   |   |   |   |   |   |   |   |   |
| Group | In service | Healthy agent | Agent coverage | Scanned in Sept | Scan coverage | With full access | Full-access coverage |   |   |   |   |   |   |
| Production-floor computer | 39 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| Shared plant computer | 34 | 32 | 0.9412 | 34 | 1 | 0 | 0 |   |   |   |   |   |   |
| Office desktop | 86 | 85 | 0.9884 | 86 | 1 | 86 | 1 |   |   |   |   |   |   |
| Office laptop | 187 | 183 | 0.9786 | 187 | 1 | 187 | 1 |   |   |   |   |   |   |
| Remote laptop | 42 | 41 | 0.9762 | 36 | 0.8571 | 36 | 0.8571 |   |   |   |   |   |   |
| Mac | 14 | 8 | 0.5714 | 8 | 0.5714 | 8 | 0.5714 |   |   |   |   |   |   |
| Windows server | 36 | 36 | 1 | 36 | 1 | 24 | 0.6667 |   |   |   |   |   |   |
| Linux server | 8 | 8 | 1 | 8 | 1 | 8 | 1 |   |   |   |   |   |   |
| Total | 446 | 393 | 0.8812 | 395 | 0.8857 | 349 | 0.7825 |   |   |   |   |   |   |
| Hostname | Group | Operating system | Asset tag | Asset register | Directory: last sign-on (UTC) | Network: last seen (UTC) | Agent status | Agent last reported (UTC) | Agent policy | In service | Healthy agent | Scanned in Sept | Scanned with full access |
| IJP-01 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4013 | listed as Production equipment, no operating system shown | 2026-09-22 13:58 | 2026-09-25 00:32 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-02 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4016 | listed as Production equipment, no operating system shown | 2026-09-21 07:06 | 2026-09-30 11:04 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-03 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4020 | listed as Production equipment, no operating system shown | 2026-09-26 11:48 | 2026-09-28 21:16 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-04 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-26 11:27 | 2026-09-29 01:36 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-05 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-29 00:09 | 2026-09-30 14:45 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-06 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4022 | listed as Production equipment, no operating system shown | 2026-09-22 05:47 | 2026-09-27 00:55 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-07 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4025 | listed as Production equipment, no operating system shown | 2026-09-22 14:28 | 2026-09-25 03:09 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-08 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4026 | listed as Production equipment, no operating system shown | 2026-09-29 22:26 | 2026-09-23 14:58 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-09 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-23 18:29 | 2026-09-26 17:06 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-10 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-24 08:17 | 2026-09-26 15:35 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-11 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-19 01:51 | 2026-09-22 17:45 | No agent |   |   | 1 | 0 | 0 | 0 |
| IJP-12 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4028 | listed as Production equipment, no operating system shown | 2026-09-22 08:14 | 2026-09-27 22:27 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-01 | Production-floor computer | Windows 10 Enterprise LTSC | BC-3985 | listed as Production equipment, no operating system shown | 2026-09-20 09:51 | 2026-09-26 17:31 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-02 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-22 00:13 | 2026-09-21 01:12 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-03 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-20 05:14 | 2026-09-27 23:52 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-04 | Production-floor computer | Windows 10 Enterprise LTSC | BC-3989 | listed as Production equipment, no operating system shown | 2026-09-27 01:17 | 2026-09-24 00:44 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-05 | Production-floor computer | Windows 10 Enterprise LTSC | BC-3992 | listed as Production equipment, no operating system shown | 2026-09-29 09:42 | 2026-09-23 05:04 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-06 | Production-floor computer | Windows 10 Enterprise LTSC | BC-3996 | listed as Production equipment, no operating system shown | 2026-09-29 06:48 | 2026-09-21 14:31 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-07 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4000 | listed as Production equipment, no operating system shown | 2026-09-20 12:12 | 2026-09-29 09:20 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-08 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4003 | listed as Production equipment, no operating system shown | 2026-09-23 10:51 | 2026-09-21 09:40 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-09 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-21 08:15 | 2026-09-22 10:35 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-10 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-28 05:00 | 2026-09-21 00:09 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-11 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4006 | listed as Production equipment, no operating system shown | 2026-09-24 15:31 | 2026-09-25 04:59 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-12 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4007 | listed as Production equipment, no operating system shown | 2026-09-28 23:48 | 2026-09-25 18:18 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-13 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4008 | listed as Production equipment, no operating system shown | 2026-09-22 01:02 | 2026-09-23 06:42 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-14 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4010 | listed as Production equipment, no operating system shown | 2026-09-19 07:41 | 2026-09-22 14:48 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-15 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-22 12:52 | 2026-09-23 05:21 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-16 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-25 13:58 | 2026-09-29 07:52 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-17 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-23 08:09 | 2026-09-22 14:05 | No agent |   |   | 1 | 0 | 0 | 0 |
| INS-18 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-21 15:27 | 2026-09-23 22:06 | No agent |   |   | 1 | 0 | 0 | 0 |
| QVS-01 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4035 | listed as Production equipment, no operating system shown | 2026-09-30 04:50 | 2026-09-30 08:52 | No agent |   |   | 1 | 0 | 0 | 0 |
| QVS-02 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-20 10:48 | 2026-09-30 03:58 | No agent |   |   | 1 | 0 | 0 | 0 |
| QVS-03 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4037 | listed as Production equipment, no operating system shown | 2026-09-20 14:39 | 2026-09-24 04:11 | No agent |   |   | 1 | 0 | 0 | 0 |
| QVS-04 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4041 | listed as Production equipment, no operating system shown | 2026-09-26 16:06 | 2026-09-30 18:21 | No agent |   |   | 1 | 0 | 0 | 0 |
| QVS-05 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-26 07:19 | 2026-09-25 01:41 | No agent |   |   | 1 | 0 | 0 | 0 |
| SRT-01 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-27 22:06 | 2026-09-30 19:57 | No agent |   |   | 1 | 0 | 0 | 0 |
| SRT-02 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4030 | listed as Production equipment, no operating system shown | 2026-09-19 12:17 | 2026-09-26 10:02 | No agent |   |   | 1 | 0 | 0 | 0 |
| SRT-03 | Production-floor computer | Windows 10 Enterprise LTSC |   | not in asset register | 2026-09-23 15:33 | 2026-09-28 22:57 | No agent |   |   | 1 | 0 | 0 | 0 |
| SRT-04 | Production-floor computer | Windows 10 Enterprise LTSC | BC-4031 | listed as Production equipment, no operating system shown | 2026-09-30 16:07 | 2026-09-24 22:13 | No agent |   |   | 1 | 0 | 0 | 0 |
| WHR-WS-304 | Shared plant computer | Windows 11 Enterprise | BC-3505 | listed | 2026-09-22 11:15 | 2026-09-28 00:41 | Healthy | 2026-09-25 18:10 | Detect only | 1 | 1 | 1 | 0 |
| WHR-WS-305 | Shared plant computer | Windows 11 Enterprise | BC-3507 | listed | 2026-09-20 12:42 | 2026-09-23 20:37 | Healthy | 2026-08-25 07:56 | Prevent | 1 | 0 | 1 | 0 |
| WHR-WS-307 | Shared plant computer | Windows 11 Enterprise | BC-3513 | listed | 2026-09-30 06:00 | 2026-09-21 00:21 | Healthy | 2026-09-27 06:47 | Detect only | 1 | 1 | 1 | 0 |
| WHR-WS-308 | Shared plant computer | Windows 11 Enterprise | BC-3517 | listed | 2026-09-26 09:56 | 2026-09-26 14:15 | Healthy | 2026-09-26 18:55 | Detect only | 1 | 1 | 1 | 0 |
| WHR-WS-309 | Shared plant computer | Windows 11 Enterprise | BC-3521 | listed | 2026-09-24 21:32 | 2026-09-29 18:34 | Healthy | 2026-09-29 12:15 | Detect only | 1 | 1 | 1 | 0 |
| WHR-WS-311 | Shared plant computer | Windows 11 Enterprise | BC-3525 | listed | 2026-09-29 08:53 | 2026-09-30 21:27 | Healthy | 2026-09-30 19:53 | Prevent | 1 | 1 | 1 | 0 |

… (401 more rows in the original file)

**Sheet: K01-02 Excluded**

| Windows, Mac and Linux records that were not counted, and why (file 02) |   |   |   |   |
|---|---|---|---|---|
| These appear in at least one source but are not managed endpoints in service in September, or are a second record of a machine already counted. |   |   |   |   |
| Name | Where it appears | Last seen (UTC) | Reason not counted | Serial or network address |
| DESKTOP-1YYTFBV | Agent console | 2026-04-20 23:27 | Second agent record from before the machine was renamed. Same serial number as HAY-WS-236 | GRNPJFZ |
| DESKTOP-35P6LN3 | Agent console | 2026-07-14 11:57 | Second agent record from before the machine was renamed. Same serial number as HAY-LT-121 | PYXN12R |
| DESKTOP-6H47YB2 | Agent console | 2026-04-11 19:02 | Second agent record from before the machine was renamed. Same serial number as REM-LT-535 | VNT0X96 |
| DESKTOP-6M8HXRV | Agent console | 2026-07-07 20:17 | Second agent record from before the machine was renamed. Same serial number as HAY-WS-226 | K66RF86 |
| DESKTOP-8VVPPJ1 | Agent console | 2026-07-11 13:26 | Second agent record from before the machine was renamed. Same serial number as HAY-LT-179 | CRN12QD |
| DESKTOP-DG0TKH9 | Agent console | 2026-04-18 16:11 | Second agent record from before the machine was renamed. Same serial number as REM-LT-501 | PDMRWMZ |
| DESKTOP-JXSGGXN | Agent console | 2026-07-11 16:26 | Second agent record from before the machine was renamed. Same serial number as HAY-LT-135 | YJG2ZZ9 |
| DESKTOP-M5TH46L | Agent console | 2026-07-17 08:25 | Second agent record from before the machine was renamed. Same serial number as WHR-LT-413 | 3F3KK4K |
| DESKTOP-SCXCWWP | Agent console | 2026-06-12 05:45 | Second agent record from before the machine was renamed. Same serial number as HAY-LT-166 | 0L3ZM0J |
| HAY-LT-601 | Agent console and asset register | 2026-05-18 05:12 | Retired machine; agent record never removed | 0Q63F8D |
| HAY-LT-604 | Agent console and asset register | 2026-06-17 13:17 | Retired machine; agent record never removed | MK80019 |
| HAY-WS-603 | Agent console and asset register | 2026-04-15 04:42 | Retired machine; agent record never removed | QC354S5 |
| WHR-WS-602 | Agent console and asset register | 2026-05-05 13:57 | Retired machine; agent record never removed | 8H4GSKZ |
| KERN-FSE3 | Network access control | 2026-09-06 12:48 | Visiting vendor laptop on the Vendor Wi-Fi guest group; not Company-owned | A4:BB:6D:5D:D6:D9 |
| KERN-FSE4 | Network access control | 2026-09-26 08:41 | Visiting vendor laptop on the Vendor Wi-Fi guest group; not Company-owned | A4:BB:6D:61:73:5B |
| KERN-FSE1 | Network access control | 2026-09-13 06:46 | Visiting vendor laptop on the Vendor Wi-Fi guest group; not Company-owned | A4:BB:6D:B3:9E:BC |
| KERN-FSE2 | Network access control | 2026-09-04 08:36 | Visiting vendor laptop on the Vendor Wi-Fi guest group; not Company-owned | A4:BB:6D:F9:FD:69 |
| BCS-X3H705 | Asset register |   | Old name in register. Counted under current name HAY-LT-119 | X3H705F |
| BCS-1BRW42 | Asset register |   | Old name in register. Counted under current name HAY-LT-125 | 1BRW42X |
| BCS-8S9L10 | Asset register |   | Old name in register. Counted under current name HAY-LT-139 | 8S9L10N |
| BCS-C849GX | Asset register |   | Old name in register. Counted under current name HAY-LT-161 | C849GXM |
| BCS-8YY7DW | Asset register |   | Old name in register. Counted under current name HAY-LT-195 | 8YY7DWC |
| BCS-LCMFRZ | Asset register |   | Old name in register. Counted under current name HAY-WS-211 | LCMFRZ2 |
| BCS-FX6G2Z | Asset register |   | Old name in register. Counted under current name HAY-WS-220 | FX6G2ZP |
| BCS-X9X34Q | Asset register |   | Old name in register. Counted under current name WHR-LT-419 | X9X34QC |
| BCS-S7TQ81 | Asset register |   | Old name in register. Counted under current name REM-LT-523 | S7TQ81W |
| HAY-WS-605 | Asset register |   | Retired in asset register; not seen in September | 262T3VL |
| HAY-LT-606 | Asset register |   | Retired in asset register; not seen in September | J00LSV5 |
| HAY-WS-607 | Asset register |   | Retired in asset register; not seen in September | Z2DVP0H |
| HAY-WS-608 | Asset register |   | Retired in asset register; not seen in September | WMNPDWJ |
| WHR-WS-609 | Asset register |   | Retired in asset register; not seen in September | F926ZG9 |
| HAY-WS-610 | Asset register |   | Retired in asset register; not seen in September | 1N35F6M |
| HAY-WS-611 | Asset register |   | Retired in asset register; not seen in September | 18WF2VG |
| HAY-WS-612 | Asset register |   | Retired in asset register; not seen in September | 0Y6WFP3 |
| WHR-WS-613 | Asset register |   | Retired in asset register; not seen in September | 99B40PJ |
| WHR-WS-614 | Asset register |   | Retired in asset register; not seen in September | WWR0QXD |
| HAY-WS-615 | Asset register |   | Retired in asset register; not seen in September | H14VTCW |
| HAY-LT-616 | Asset register |   | Retired in asset register; not seen in September | 5KBH91J |
| WHR-WS-617 | Asset register |   | Retired in asset register; not seen in September | GDKQ43K |
| HAY-LT-618 | Asset register |   | Retired in asset register; not seen in September | WYXNH6T |
| WHR-WS-619 | Asset register |   | Retired in asset register; not seen in September | 0JQBQTJ |
| HAY-WS-620 | Asset register |   | Retired in asset register; not seen in September | 46Q34XN |
| HAY-WS-621 | Asset register |   | Retired in asset register; not seen in September | 52LJL32 |
| HAY-LT-622 | Asset register |   | Retired in asset register; not seen in September | B0XRSYV |
| HAY-LT-623 | Asset register |   | Retired in asset register; not seen in September | WCGHJJ8 |
| WHR-WS-624 | Asset register |   | Retired in asset register; not seen in September | 5GDJK2P |
| WHR-WS-625 | Asset register |   | Retired in asset register; not seen in September | 60DJ6YN |
| HAY-LT-626 | Asset register |   | Retired in asset register; not seen in September | K6TQR08 |
| HAY-LT-627 | Asset register |   | Retired in asset register; not seen in September | 3KQ9WRY |
| WHR-WS-628 | Asset register |   | Retired in asset register; not seen in September | 4QZ41F3 |
| STOCK-01 | Asset register |   | In stock; not issued | H47WGS9 |
| STOCK-02 | Asset register |   | In stock; not issued | 4DXG1LK |
| STOCK-03 | Asset register |   | In stock; not issued | 6CCFPFR |
| STOCK-04 | Asset register |   | In stock; not issued | 6T52HDR |
| STOCK-05 | Asset register |   | In stock; not issued | 5QG0JGT |
| STOCK-06 | Asset register |   | In stock; not issued | P9LJRCB |
| STOCK-07 | Asset register |   | In stock; not issued | HBHS8PH |

… (46 more rows in the original file)

**Sheet: K03 Findings**

| KPI-03: every Critical and High finding in the scanner export (file 03) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Due date = first seen + 15 days (Critical) or 30 days (High). A closure counts only if the scan that closed it could look inside the host. Blue columns are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter start | 2026-07-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter end | 2026-09-30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Findings due in Q3 | 1185 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recorded fixed in time (dashboard numerator) | 1157 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| less: closed by a scan that could not look inside | 302 | All on the August 16 scan, three days after change CHG-4476 turned off remote registry |   |   |   |   |   |   |   |   |   |   |   |   |   |
| of which reappeared when access returned (Sept 13) | 146 | Haywood Road servers. Known not to have been fixed |   |   |   |   |   |   |   |   |   |   |   |   |   |
| of which Haywood Road, not seen again on Sept 13 | 50 | Absent on Sept 13; that is the first scan able to show it, after the August 18 due date |   |   |   |   |   |   |   |   |   |   |   |   |   |
| of which White Horse Road, still not visible | 106 | 12 servers (102) and 4 shared plant computers (4). No full-access scan since August 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shown fixed in time | 855 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| KPI-03, this assessment | 0.7215 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Upper limit: accept every closure except those that reappeared | 0.8532 | Still below the 90% Green threshold |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Critical and High open at October 1 | 508 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| of which on Haywood Road servers | 492 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| of which reappeared findings still open | 112 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| August updates first seen only on Sept 13 | 188 | Seen late because the scanner was shut out. Had they been seen on August 16 they would have fallen due on September 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Finding | Hostname | Check | Title | Severity | Check type | First seen | Recorded fixed | State at Oct 1 | Due date | Due in Q3 | Recorded fixed in time | Access on closing scan | Closed without sight | Reappeared later | Counted as fixed in time |
| F-441113 | HAYHV01 | 180185 | Windows Server: cumulative security update (April 2026) | High | Local | 2026-04-19 | 2026-07-05 | Fixed | 2026-05-19 | 0 | 0 | F | 0 | 0 | 0 |
| F-440955 | HAYSFTP2 | 180579 | 7-Zip: security update (April 2026) | High | Local | 2026-04-19 | 2026-06-14 | Fixed | 2026-05-19 | 0 | 0 | F | 0 | 0 | 0 |
| F-440916 | HAYSIEM1 | 180679 | curl / libcurl: security update (April 2026) | High | Local | 2026-04-19 | 2026-06-28 | Fixed | 2026-05-19 | 0 | 0 | F | 0 | 0 | 0 |
| F-440941 | WHRCMP01 | 180860 | PostScript / LPD service reports vulnerable version (April 2026) | High | Remote | 2026-04-19 | 2026-06-07 | Fixed | 2026-05-19 | 0 | 0 | F | 0 | 0 | 0 |
| F-442606 | HAY-LT-141 | 180884 | Windows 11: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-21 | Fixed | 2026-06-16 | 0 | 0 | F | 0 | 0 | 0 |
| F-442618 | HAY-LT-161 | 180929 | Google Chrome: security update (May 2026) | Critical | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-01 | 0 | 0 | F | 0 | 0 | 0 |
| F-442256 | HAY-LT-197 | 180899 | Microsoft Edge: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442491 | HAY-LT-218 | 180899 | Microsoft Edge: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442511 | HAY-WS-213 | 180958 | Microsoft Office: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-28 | Fixed | 2026-06-16 | 0 | 0 | F | 0 | 0 | 0 |
| F-441687 | HAY-WS-241 | 180899 | Microsoft Edge: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442244 | HAYAPP01 | 181092 | Windows Server: Hyper-V security update (May 2026) | High | Local | 2026-05-17 | 2026-06-28 | Fixed | 2026-06-16 | 0 | 0 | F | 0 | 0 | 0 |
| F-442096 | HAYAPP01 | 181225 | ASP.NET Core Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441562 | HAYAPP01 | 181264 | Microsoft ODBC / OLE DB driver: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442100 | HAYAPP01 | 181297 | Java Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441689 | HAYAPP02 | 181291 | OpenSSL library bundled with application: update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442430 | HAYAPP02 | 181420 | curl / libcurl: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441591 | HAYAPP03 | 181064 | Windows Server: cumulative security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442492 | HAYAPP03 | 181208 | .NET Framework: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-14 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441550 | HAYDC01 | 181420 | curl / libcurl: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441911 | HAYERP02 | 181181 | Windows Server: Secure Boot DBX update (May 2026) | High | Local | 2026-05-17 | 2026-06-21 | Fixed | 2026-06-16 | 0 | 0 | F | 0 | 0 | 0 |
| F-442057 | HAYERP02 | 181297 | Java Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442027 | HAYEXA01 | 181240 | Microsoft Edge: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441780 | HAYFS01 | 181214 | .NET Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441622 | HAYFS01 | 181511 | HTTP service banner reports vulnerable version (May 2026) | High | Remote | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441837 | HAYFS02 | 181214 | .NET Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-21 | Fixed | 2026-06-16 | 0 | 0 | F | 0 | 0 | 0 |
| F-442192 | HAYFS02 | 181225 | ASP.NET Core Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442590 | HAYFS02 | 181264 | Microsoft ODBC / OLE DB driver: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-21 | Fixed | 2026-06-16 | 0 | 0 | F | 0 | 0 | 0 |
| F-442362 | HAYFS02 | 181291 | OpenSSL library bundled with application: update (May 2026) | High | Local | 2026-05-17 | 2026-06-14 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441975 | HAYHV01 | 181240 | Microsoft Edge: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442073 | HAYHV01 | 181381 | Backup agent: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442281 | HAYHV02 | 181246 | Microsoft Visual C++ Redistributable: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-14 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441681 | HAYHV03 | 181181 | Windows Server: Secure Boot DBX update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442450 | HAYHV03 | 181277 | SQL Server client components: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441959 | HAYHV03 | 181291 | OpenSSL library bundled with application: update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442205 | HAYLOG01 | 181449 | RHEL 9: kernel security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442145 | HAYLOG01 | 181511 | HTTP service banner reports vulnerable version (May 2026) | High | Remote | 2026-05-17 | 2026-07-12 | Fixed | 2026-06-16 | 0 | 0 | F | 0 | 0 | 0 |
| F-442042 | HAYMGT01 | 181420 | curl / libcurl: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-21 | Fixed | 2026-06-16 | 0 | 0 | F | 0 | 0 | 0 |
| F-441821 | HAYMON01 | 181525 | OpenSSH service banner reports vulnerable version (May 2026) | High | Remote | 2026-05-17 | 2026-06-21 | Fixed | 2026-06-16 | 0 | 0 | F | 0 | 0 | 0 |
| F-442346 | HAYPKI01 | 181064 | Windows Server: cumulative security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-441759 | HAYPKI01 | 181246 | Microsoft Visual C++ Redistributable: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-14 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442026 | HAYPKI01 | 181277 | SQL Server client components: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-14 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |
| F-442326 | HAYPRT01 | 181131 | Windows Server: Print Spooler security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-16 | 0 | 1 | F | 0 | 0 | 0 |

… (1,932 more rows in the original file)

**Sheet: K04-05 Alerts**

| KPI-04: every alert, April to September 2026 (file 05). Also used for the detection tests and directory alert counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Times UTC. Eastern time is UTC less 4 hours throughout this period. svc-soar is the automated playbook account, not a person. Blue columns are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| High and Critical alerts | Q2 2026 | Q3 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| Raised | 916 | 855 |   |   |   |   |   |   |   |   |   |   |   |   |
| Acknowledged by the automated playbook | 375 | 354 |   |   |   |   |   |   |   |   |   |   |   |   |
| Not acknowledged when the extract was taken | 0 | 5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Acknowledged by an analyst | 541 | 496 |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean minutes, acknowledged by an analyst (KPI-04) | 111.069 | 110.276 |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean minutes, analysts and playbook together (dashboard method) | 65.8516 | 64.6091 |   |   |   |   |   |   |   |   |   |   |   |   |
| Analyst alerts, weekdays 8 to 5 Eastern | 339 | 313 |   |   |   |   |   |   |   |   |   |   |   |   |
| mean minutes | 30.416 | 22.6769 |   |   |   |   |   |   |   |   |   |   |   |   |
| Analyst alerts, all other hours | 202 | 183 |   |   |   |   |   |   |   |   |   |   |   |   |
| mean minutes | 246.422 | 260.103 |   |   |   |   |   |   |   |   |   |   |   |   |
| waited more than 4 hours | 73 | 72 |   |   |   |   |   |   |   |   |   |   |   |   |
| Analyst alerts excluding authorised tests: mean minutes | 111.069 | 114.98 |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean if the unacknowledged are timed to the last entry in the extract | n/a | 116.375 |   |   |   |   |   |   |   |   |   |   |   |   |
| Directory alerts (rules R-1104 to R-1121) | Apr | May | Jun | Jul | Aug | Sep | Q2 monthly mean | Sep against Q2 |   |   |   |   |   |   |
| HAYDC01 (Haywood Road) | 90 | 73 | 72 | 75 | 69 | 91 | 78.3333 | 0.1617 |   |   |   |   |   |   |
| WHRDC01 and WHRDC02 (White Horse Road) | 119 | 144 | 141 | 142 | 95 | 0 | 134.667 | -1 |   |   |   |   |   |   |
| Both sites | 209 | 217 | 213 | 217 | 164 | 91 | 213 | -0.5728 |   |   |   |   |   |   |
| Alert | Created (UTC) | Severity | Rule | Rule name | Log source | Host | Acknowledged (UTC) | Acknowledged by | Disposition | Quarter | High or Critical | Acknowledged by type | Minutes to acknowledge | Weekday 8 to 5 ET |
| A88142 | 2026-04-01 05:40 | Medium | R-2115 | Malware blocked | EDR | HAY-LT-125 | 2026-04-01 05:55 | oncall | Benign - expected activity | Q2 | 0 | Analyst | 15.3833 | 0 |
| A88143 | 2026-04-01 11:51 | High | R-1112 | Domain account created outside provisioning | HAYDC01 | HAYDC01 | 2026-04-01 23:21 | f.long | Benign - expected activity | Q2 | 1 | Analyst | 689.2 | 0 |
| A88147 | 2026-04-01 12:31 | Critical | R-2110 | Credential access: LSASS handle | EDR | WHR-LT-427 | 2026-04-01 12:45 | j.huang | Benign - expected activity | Q2 | 1 | Analyst | 14.6 | 1 |
| A88150 | 2026-04-01 12:31 | High | R-3105 | Large outbound transfer over clear-text protocol | WHRFW01 | WHR-WS-346 | 2026-04-01 13:29 | j.huang | False positive | Q2 | 1 | Analyst | 57.7167 | 1 |
| A88151 | 2026-04-01 12:31 | High | R-2107 | New service from user-writable path | EDR | HAY-LT-227 | 2026-04-01 12:56 | j.huang | False positive | Q2 | 1 | Analyst | 24.5833 | 1 |
| A88154 | 2026-04-01 13:00 | Medium | R-1119 | Multiple account lockouts | WHRDC02 | WHRDC02 | 2026-04-01 14:01 | j.huang | False positive | Q2 | 0 | Analyst | 60.8333 | 1 |
| A88157 | 2026-04-01 13:22 | High | R-2101 | Encoded PowerShell command line | EDR | WHR-WS-353 | 2026-04-01 13:23 | svc-soar | Auto-closed - playbook | Q2 | 1 | Automated | 0.75 | 1 |
| A88158 | 2026-04-01 14:12 | High | R-3105 | Large outbound transfer over clear-text protocol | WHRFW01 | WHR-LT-436 | 2026-04-01 14:28 | f.long | True positive - contained | Q2 | 1 | Analyst | 16.8333 | 1 |
| A88162 | 2026-04-01 14:53 | Medium | R-2115 | Malware blocked | EDR | HAY-LT-125 | 2026-04-01 15:01 | j.stevens | False positive | Q2 | 0 | Analyst | 7.8333 | 1 |
| A88164 | 2026-04-01 16:34 | Medium | R-4107 | Mailbox forwarding rule created | MAILGW | MAILGW | 2026-04-01 19:52 | j.huang | Benign - expected activity | Q2 | 0 | Analyst | 197.9 | 1 |
| A88166 | 2026-04-01 17:43 | Medium | R-1121 | Service account interactive logon | WHRDC02 | WHRDC02 | 2026-04-01 18:27 | j.huang | False positive | Q2 | 0 | Analyst | 44.2167 | 1 |
| A88169 | 2026-04-01 18:47 | High | R-2101 | Encoded PowerShell command line | EDR | HAY-LT-109 | 2026-04-01 18:56 | j.huang | Benign - expected activity | Q2 | 1 | Analyst | 8.8 | 1 |
| A88170 | 2026-04-01 19:36 | High | R-3102 | Outbound connection to known bad address | HAYFW01 | HAY-LT-168 | 2026-04-01 19:37 | svc-soar | True positive - contained | Q2 | 1 | Automated | 0.7333 | 1 |
| A88175 | 2026-04-01 21:49 | Medium | R-2115 | Malware blocked | EDR | WHR-WS-322 | 2026-04-01 23:06 | oncall | False positive | Q2 | 0 | Analyst | 76.8 | 0 |
| A88179 | 2026-04-01 21:49 | Medium | R-2115 | Malware blocked | EDR | HAY-LT-187 | 2026-04-02 12:41 | f.long | Benign - expected activity | Q2 | 0 | Analyst | 891.383 | 0 |
| A88181 | 2026-04-01 22:37 | High | R-2101 | Encoded PowerShell command line | EDR | WHR-LT-438 | 2026-04-01 22:38 | svc-soar | Auto-closed - playbook | Q2 | 1 | Automated | 1.05 | 0 |
| A88186 | 2026-04-01 22:59 | Medium | R-1119 | Multiple account lockouts | WHRDC02 | WHRDC02 | 2026-04-02 06:06 | f.long | True positive - contained | Q2 | 0 | Analyst | 426.883 | 0 |
| A88190 | 2026-04-01 23:39 | High | R-1107 | Kerberos service ticket requests, unusual volume or cipher | WHRDC02 | WHRDC02 | 2026-04-02 08:05 | oncall | True positive - contained | Q2 | 1 | Analyst | 506.367 | 0 |
| A88194 | 2026-04-02 00:48 | Medium | R-2115 | Malware blocked | EDR | WHR-WS-340 | 2026-04-02 08:41 | f.long | Duplicate | Q2 | 0 | Analyst | 472.333 | 0 |
| A88196 | 2026-04-02 06:48 | High | R-2101 | Encoded PowerShell command line | EDR | WHR-LT-419 | 2026-04-02 06:49 | svc-soar | Auto-closed - playbook | Q2 | 1 | Automated | 0.1333 | 0 |
| A88198 | 2026-04-02 09:12 | Medium | R-2115 | Malware blocked | EDR | WHR-WS-357 | 2026-04-02 09:48 | f.long | Benign - expected activity | Q2 | 0 | Analyst | 35.4667 | 0 |
| A88201 | 2026-04-02 09:46 | Medium | R-1119 | Multiple account lockouts | HAYDC01 | HAYDC01 | 2026-04-02 10:26 | f.long | True positive - contained | Q2 | 0 | Analyst | 39.55 | 0 |
| A88203 | 2026-04-02 12:16 | High | R-3102 | Outbound connection to known bad address | HAYFW01 | HAY-WS-258 | 2026-04-02 12:16 | svc-soar | Auto-closed - playbook | Q2 | 1 | Automated | 0.25 | 1 |
| A88205 | 2026-04-02 12:33 | High | R-3102 | Outbound connection to known bad address | HAYFW01 | HAY-LT-232 | 2026-04-02 12:34 | svc-soar | True positive - contained | Q2 | 1 | Automated | 0.4333 | 1 |
| A88210 | 2026-04-02 12:51 | Medium | R-1121 | Service account interactive logon | HAYDC01 | HAYDC01 | 2026-04-02 13:44 | j.stevens | False positive | Q2 | 0 | Analyst | 52.9167 | 1 |
| A88212 | 2026-04-02 12:52 | High | R-2107 | New service from user-writable path | EDR | WHR-WS-329 | 2026-04-02 13:09 | f.long | Benign - expected activity | Q2 | 1 | Analyst | 17.45 | 1 |
| A88217 | 2026-04-02 13:30 | High | R-3102 | Outbound connection to known bad address | HAYFW01 | HAYSFTP1 | 2026-04-02 13:37 | j.huang | False positive | Q2 | 1 | Analyst | 6.9 | 1 |
| A88218 | 2026-04-02 13:37 | Medium | R-1119 | Multiple account lockouts | WHRDC01 | WHRDC01 | 2026-04-02 13:47 | j.huang | False positive | Q2 | 0 | Analyst | 10.2 | 1 |
| A88222 | 2026-04-02 14:26 | Medium | R-2115 | Malware blocked | EDR | HAY-LT-176 | 2026-04-02 14:43 | f.long | Benign - expected activity | Q2 | 0 | Analyst | 17.2 | 1 |
| A88223 | 2026-04-02 14:35 | Medium | R-2115 | Malware blocked | EDR | HAY-WS-254 | 2026-04-02 14:59 | f.long | False positive | Q2 | 0 | Analyst | 23.4167 | 1 |
| A88225 | 2026-04-02 16:24 | High | R-2101 | Encoded PowerShell command line | EDR | WHR-LT-441 | 2026-04-02 16:25 | svc-soar | Auto-closed - playbook | Q2 | 1 | Automated | 0.9333 | 1 |
| A88227 | 2026-04-02 17:11 | High | R-1107 | Kerberos service ticket requests, unusual volume or cipher | WHRDC01 | WHRDC01 | 2026-04-02 18:33 | f.long | Benign - expected activity | Q2 | 1 | Analyst | 81.9833 | 1 |
| A88230 | 2026-04-02 17:28 | Medium | R-2115 | Malware blocked | EDR | WHR-LT-424 | 2026-04-02 17:44 | j.huang | Benign - expected activity | Q2 | 0 | Analyst | 16.1667 | 1 |
| A88235 | 2026-04-02 17:46 | Medium | R-1119 | Multiple account lockouts | HAYDC01 | HAYDC01 | 2026-04-02 18:23 | f.long | Benign - expected activity | Q2 | 0 | Analyst | 37.6 | 1 |
| A88236 | 2026-04-02 18:04 | High | R-4102 | Delivered mail with malicious link, post-delivery verdict | MAILGW | MAILGW | 2026-04-02 18:05 | svc-soar | True positive - contained | Q2 | 1 | Automated | 0.35 | 1 |
| A88238 | 2026-04-02 18:11 | Medium | R-2115 | Malware blocked | EDR | HAY-LT-149 | 2026-04-02 18:38 | f.long | Benign - expected activity | Q2 | 0 | Analyst | 26.35 | 1 |
| A88240 | 2026-04-02 18:27 | Medium | R-1121 | Service account interactive logon | HAYDC01 | HAYDC01 | 2026-04-02 18:53 | f.long | False positive | Q2 | 0 | Analyst | 26.6333 | 1 |
| A88243 | 2026-04-02 19:04 | High | R-4102 | Delivered mail with malicious link, post-delivery verdict | MAILGW | MAILGW | 2026-04-02 19:05 | svc-soar | Auto-closed - playbook | Q2 | 1 | Automated | 0.1667 | 1 |
| A88245 | 2026-04-02 21:30 | Medium | R-2115 | Malware blocked | EDR | HAY-LT-166 | 2026-04-02 21:59 | oncall | False positive | Q2 | 0 | Analyst | 28.7333 | 0 |

… (3,514 more rows in the original file)

**Sheet: K05 Log sources**

| KPI-05: events received from each onboarded log source, July 1 to September 30 (file 06) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The indicator asks only whether a source sent one event on September 30. The change columns show what that test misses. Blue columns are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| August 19 (22:30 to 23:59 UTC): change CHG-4488 moved White Horse Road domain controller forwarding to HAYWEC01, with the subscription recreated from the default template. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Onboarded log sources | 33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sent at least one event on September 30 | 33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| KPI-05 as the catalogue defines it | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sources that fell by more than 90% after August 19 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of sources still sending their normal records | 0.9394 | For information. Not the catalogue definition |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Log source | Site | Type | Events Sept 30 | Sent at least one | Daily mean Jul 1 to Aug 19 | Daily mean Aug 20 to Sep 30 | Change | Comment | 2026-07-01 | 2026-07-02 | 2026-07-03 | 2026-07-04 | 2026-07-05 | 2026-07-06 | 2026-07-07 |
| EDR | Cloud | Endpoint agent console | 1186610 | 1 | 1,083,476.98 | 1,083,063.02 | -0.0004 |   | 1226835 | 1256328 | 1284925 | 551545 | 583792 | 1189968 | 1330466 |
| HAYAPP01 | Haywood Rd | Server | 76998 | 1 | 74830.4 | 73627.5 | -0.0161 |   | 90252 | 78088 | 82947 | 59939 | 60128 | 73647 | 83967 |
| HAYAPP02 | Haywood Rd | Server | 38176 | 1 | 34546.4 | 35445.2 | 0.026 |   | 40311 | 36544 | 42003 | 24535 | 24726 | 36324 | 34694 |
| HAYBKP01 | Haywood Rd | Server | 59858 | 1 | 61772.5 | 61124.1 | -0.0105 |   | 71676 | 69813 | 61631 | 51802 | 45739 | 70748 | 73387 |
| HAYDC01 | Haywood Rd | Domain controller | 560746 | 1 | 502782 | 513786 | 0.0219 |   | 666641 | 579578 | 544287 | 270709 | 273930 | 559551 | 537524 |
| HAYERP01 | Haywood Rd | Server | 48675 | 1 | 44865.7 | 44726.1 | -0.0031 |   | 54185 | 48332 | 48951 | 31790 | 36223 | 48034 | 50125 |
| HAYFS01 | Haywood Rd | Server | 88960 | 1 | 82838.3 | 81762.5 | -0.013 |   | 89490 | 92724 | 92925 | 68154 | 66760 | 93246 | 98661 |
| HAYFS02 | Haywood Rd | Server | 82443 | 1 | 70246.6 | 72165.8 | 0.0273 |   | 78816 | 78384 | 68584 | 49627 | 57139 | 72407 | 68188 |
| HAYFW01 | Haywood Rd | Firewall | 5262950 | 1 | 4,177,491.38 | 4,249,156.81 | 0.0172 |   | 5245934 | 4534159 | 5597773 | 1946793 | 2203108 | 5572751 | 5572941 |
| HAYPKI01 | Haywood Rd | Server | 12582 | 1 | 12333 | 12307.3 | -0.0021 |   | 14397 | 12968 | 13552 | 8558 | 9299 | 13413 | 12147 |
| HAYRDG01 | Haywood Rd | Server | 59589 | 1 | 51775.7 | 52696.4 | 0.0178 |   | 61837 | 53650 | 57801 | 35909 | 37072 | 51008 | 58858 |
| HAYSFTP1 | Haywood Rd | Server | 74068 | 1 | 65058.9 | 65375.5 | 0.0049 |   | 68239 | 78195 | 72596 | 46820 | 51538 | 66349 | 72945 |
| HAYSFTP2 | Haywood Rd | Server | 67510 | 1 | 59432.5 | 59306.9 | -0.0021 |   | 57734 | 69382 | 62682 | 49770 | 44993 | 61330 | 60632 |
| HAYSQL01 | Haywood Rd | Server | 82550 | 1 | 71843.8 | 72113.5 | 0.0038 |   | 82911 | 86008 | 81513 | 60729 | 58556 | 71152 | 77445 |
| HAYVPN01 | Haywood Rd | VPN | 45316 | 1 | 33877.2 | 34576.7 | 0.0206 |   | 41238 | 36206 | 39015 | 15542 | 17538 | 44552 | 40006 |
| HAYWEB01 | Haywood Rd | Server | 55636 | 1 | 52177.9 | 51395.3 | -0.015 |   | 62060 | 58768 | 55492 | 39987 | 39712 | 51837 | 58971 |
| HAYWEB02 | Haywood Rd | Server | 48795 | 1 | 40091.7 | 43573.2 | 0.0868 |   | 44392 | 45214 | 42374 | 34017 | 29232 | 48380 | 5196 |
| IDP | Cloud | Identity provider | 136647 | 1 | 128052 | 130437 | 0.0186 |   | 151437 | 150938 | 162750 | 67761 | 68810 | 153397 | 138782 |
| MAILGW | Cloud | Mail gateway | 96726 | 1 | 81316.8 | 79368 | -0.024 |   | 96697 | 93972 | 106226 | 37863 | 38744 | 87458 | 104612 |
| NAC | Haywood Rd | Network access control | 91759 | 1 | 73310 | 71349.8 | -0.0267 |   | 81961 | 92312 | 86836 | 39918 | 35381 | 82859 | 91654 |
| WEBPROXY | Cloud | Web proxy | 2408624 | 1 | 2,261,642.04 | 2,246,644.38 | -0.0066 |   | 2484461 | 2484626 | 2810109 | 998615 | 1120788 | 2991135 | 2717456 |
| WHRCMP01 | White Horse Rd | Server | 76927 | 1 | 65753.3 | 66247.9 | 0.0075 |   | 79731 | 65067 | 66344 | 53307 | 44597 | 75408 | 72178 |
| WHRCMP02 | White Horse Rd | Server | 70079 | 1 | 62153 | 60335.5 | -0.0292 |   | 61763 | 72301 | 63465 | 44795 | 48387 | 64010 | 69313 |
| WHRDC01 | White Horse Rd | Domain controller | 1817 | 1 | 620639 | 2257.81 | -0.9964 | Not explained by any reduction in activity. Sign-in and access-change records stopped | 773304 | 805779 | 672843 | 320690 | 278830 | 791986 | 741947 |
| WHRDC02 | White Horse Rd | Domain controller | 2723 | 1 | 444274 | 2235.86 | -0.995 | Not explained by any reduction in activity. Sign-in and access-change records stopped | 541000 | 504864 | 572111 | 217309 | 238724 | 502809 | 519358 |
| WHRFS01 | White Horse Rd | Server | 65230 | 1 | 62162.5 | 62328.8 | 0.0027 |   | 63378 | 75885 | 65432 | 45743 | 50987 | 68669 | 71801 |
| WHRFW01 | White Horse Rd | Firewall | 3627117 | 1 | 3,272,632.50 | 3,181,570.60 | -0.0278 |   | 3991522 | 3541266 | 3680432 | 1672439 | 1449348 | 3975333 | 3846327 |
| WHRIMG01 | White Horse Rd | Server | 74546 | 1 | 70287.3 | 71199.1 | 0.013 |   | 72805 | 82816 | 71593 | 60569 | 55431 | 74608 | 70736 |
| WHRMES01 | White Horse Rd | Server | 37923 | 1 | 65068 | 48679.7 | -0.2519 | Explained: CHG-4511 moved a module to the ERP on September 8 | 73725 | 77635 | 76869 | 52931 | 53077 | 69147 | 64416 |
| WHRPRT01 | White Horse Rd | Server | 30358 | 1 | 28830.3 | 28961 | 0.0045 |   | 31829 | 28207 | 33937 | 20573 | 21324 | 31926 | 34774 |
| WHRSPL01 | White Horse Rd | Server | 42973 | 1 | 35363.9 | 35656.8 | 0.0083 |   | 42145 | 42356 | 36054 | 29923 | 29675 | 36479 | 39517 |
| WHRSPL02 | White Horse Rd | Server | 49325 | 1 | 44038.3 | 44624.8 | 0.0133 |   | 50908 | 43838 | 53938 | 30303 | 32865 | 47398 | 47129 |
| WHRSQL01 | White Horse Rd | Server | 18552 | 1 | 17976.3 | 17931 | -0.0025 |   | 19844 | 19356 | 17731 | 15284 | 14330 | 20588 | 20094 |

… (more columns in the original file)

**Sheet: K05 Detection tests**

| Simulated attacks, July 15 and September 16: did an alert follow? (files 05 and 07) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The test record holds no results. Each test is scored here by its own rule: the expected alert, on the target, within 60 minutes. Blue columns are formulas over the alert extract. |   |   |   |   |   |   |   |   |   |
| Area |   |   | July 15: tests | July 15: detected | Sept 16: tests | Sept 16: detected |   |   |   |
| White Horse Road directory |   |   | 6 | 6 | 6 | 0 |   |   |   |
| Haywood Road directory |   |   | 2 | 2 | 2 | 2 |   |   |   |
| Other |   |   | 8 | 6 | 8 | 6 |   |   |   |
| Total |   |   | 16 | 14 | 16 | 8 |   |   |   |
| Missed in both rounds: file encryption on INS-07 (a production-floor computer with no agent) and the DNS command channel. Neither rule raised an alert at any time from April to September. |   |   |   |   |   |   |   |   |   |
| Test | Round | Run (UTC) | Simulated attack | Target | Area | Expected rule | Detected | Alerts from this rule, Apr to Sep | Tester note |
| DT-26-101 | 1 | 2026-07-15 13:05 | Password spraying, 1 password x 120 accounts | WHRDC01 | White Horse Road directory | R-1104 | 1 | 178 |   |
| DT-26-102 | 1 | 2026-07-15 13:25 | Kerberoasting, 14 service tickets (RC4) | WHRDC02 | White Horse Road directory | R-1107 | 1 | 172 |   |
| DT-26-103 | 1 | 2026-07-15 13:54 | DCSync using test replication account | WHRDC01 | White Horse Road directory | R-1109 | 1 | 14 | Test replication account disabled after run |
| DT-26-104 | 1 | 2026-07-15 14:20 | Create domain account outside provisioning | WHRDC02 | White Horse Road directory | R-1112 | 1 | 59 |   |
| DT-26-105 | 1 | 2026-07-15 14:38 | Add test account to Server Operators | WHRDC01 | White Horse Road directory | R-1113 | 1 | 73 |   |
| DT-26-106 | 1 | 2026-07-15 14:55 | Clear Security event log | WHRDC02 | White Horse Road directory | R-1116 | 1 | 24 | Log backed up before clearing |
| DT-26-107 | 1 | 2026-07-15 15:14 | Password spraying, 1 password x 120 accounts | HAYDC01 | Haywood Road directory | R-1104 | 1 | 178 |   |
| DT-26-108 | 1 | 2026-07-15 15:32 | Kerberoasting, 14 service tickets (RC4) | HAYDC01 | Haywood Road directory | R-1107 | 1 | 172 |   |
| DT-26-109 | 1 | 2026-07-15 16:00 | PowerShell with encoded command | HAY-WS-233 | Other | R-2101 | 1 | 348 |   |
| DT-26-110 | 1 | 2026-07-15 16:17 | Scheduled task running from user profile | HAY-LT-118 | Other | R-2104 | 1 | 182 |   |
| DT-26-111 | 1 | 2026-07-15 16:43 | New service from ProgramData path | WHRCMP02 | Other | R-2107 | 1 | 125 |   |
| DT-26-112 | 1 | 2026-07-15 17:08 | LSASS memory read (test tool) | HAYAPP02 | Other | R-2110 | 1 | 43 |   |
| DT-26-113 | 1 | 2026-07-15 17:31 | File-encryption simulator, 500 sample files | INS-07 | Other | R-2120 | 0 | 0 | Host isolated from job traffic for the test |
| DT-26-114 | 1 | 2026-07-15 17:56 | Transfer of 2 GB marked file over FTP | WHR-WS-320 | Other | R-3105 | 1 | 102 |   |
| DT-26-115 | 1 | 2026-07-15 18:23 | DNS command channel simulator | HAY-WS-233 | Other | R-3112 | 0 | 0 |   |
| DT-26-116 | 1 | 2026-07-15 18:48 | Link to test malware page, seeded mailbox | MAILGW | Other | R-4102 | 1 | 235 |   |
| DT-26-201 | 2 | 2026-09-16 13:10 | Password spraying, 1 password x 120 accounts | WHRDC01 | White Horse Road directory | R-1104 | 0 | 178 |   |
| DT-26-202 | 2 | 2026-09-16 13:34 | Kerberoasting, 14 service tickets (RC4) | WHRDC02 | White Horse Road directory | R-1107 | 0 | 172 |   |
| DT-26-203 | 2 | 2026-09-16 14:04 | DCSync using test replication account | WHRDC01 | White Horse Road directory | R-1109 | 0 | 14 | Test replication account disabled after run |
| DT-26-204 | 2 | 2026-09-16 14:27 | Create domain account outside provisioning | WHRDC02 | White Horse Road directory | R-1112 | 0 | 59 |   |
| DT-26-205 | 2 | 2026-09-16 14:53 | Add test account to Server Operators | WHRDC01 | White Horse Road directory | R-1113 | 0 | 73 |   |
| DT-26-206 | 2 | 2026-09-16 15:12 | Clear Security event log | WHRDC02 | White Horse Road directory | R-1116 | 0 | 24 | Log backed up before clearing |
| DT-26-207 | 2 | 2026-09-16 15:37 | Password spraying, 1 password x 120 accounts | HAYDC01 | Haywood Road directory | R-1104 | 1 | 178 |   |
| DT-26-208 | 2 | 2026-09-16 15:58 | Kerberoasting, 14 service tickets (RC4) | HAYDC01 | Haywood Road directory | R-1107 | 1 | 172 |   |
| DT-26-209 | 2 | 2026-09-16 16:25 | PowerShell with encoded command | HAY-WS-233 | Other | R-2101 | 1 | 348 |   |
| DT-26-210 | 2 | 2026-09-16 16:43 | Scheduled task running from user profile | HAY-LT-118 | Other | R-2104 | 1 | 182 |   |
| DT-26-211 | 2 | 2026-09-16 17:09 | New service from ProgramData path | WHRCMP02 | Other | R-2107 | 1 | 125 |   |
| DT-26-212 | 2 | 2026-09-16 17:32 | LSASS memory read (test tool) | HAYAPP02 | Other | R-2110 | 1 | 43 |   |
| DT-26-213 | 2 | 2026-09-16 17:52 | File-encryption simulator, 500 sample files | INS-07 | Other | R-2120 | 0 | 0 | Host isolated from job traffic for the test |
| DT-26-214 | 2 | 2026-09-16 18:10 | Transfer of 2 GB marked file over FTP | WHR-WS-320 | Other | R-3105 | 1 | 102 |   |
| DT-26-215 | 2 | 2026-09-16 18:27 | DNS command channel simulator | HAY-WS-233 | Other | R-3112 | 0 | 0 |   |
| DT-26-216 | 2 | 2026-09-16 18:48 | Link to test malware page, seeded mailbox | MAILGW | Other | R-4102 | 1 | 235 |   |

… (6 more sheets in the original file: K06 Events, K06 Phishing, K07 Accounts, K07 Leavers, K08 Backup jobs, K09 Restores)
