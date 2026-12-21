# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Backup\_Evaluation\_Report\_2026-07-17.docx

[Open the file](output/Backup_Evaluation_Report_2026-07-17.docx) · Word document, 104 KB

**To:** Operations Committee, for the meeting of July 21, 2026

**Through:** Denise Hunt, Director of Information Technology

**From:** Vikram Diaz, Senior Systems Engineer

**Date:** July 17, 2026

#### Conclusions

**1. The present system does not meet the requirements.** In June it fell short of all ten, each in at least one place. The most serious exposures are:

- **Board portal and Energy benchmarking have no backup at all.** They entered service in April and May and were never added to a backup job. If either is lost, its data is lost.

- **Document management** (leases, alteration files, board minutes) has no copy outside 38th Street. It went four days without a backup in June, and restoring it would take about 16 hours; the limit is 8.

- **Property accounting and Payment processing** can lose a full day of entries; the limit is 1 hour. Restoring them would take 6 to 7 hours; the limit is 4.

- **No backup is protected from deletion** by an intruder or an administrator. The cyber insurance policy renewing October 1 requires this.

**2. The requirements can be met by the end of September with equipment and licenses we already own.** The work is mainly changing settings, in the order given in section 2, plus about 14 days of staff time. Recovery times are still planning figures until we test them. Document management is the one most in doubt, so we will test it in the week of August 3.

**3. Do not approve quotation KP-26-20417 (\$24,317.23).** It adds disk at 38th Street, where changing the settings brings use down from 98% to about 34% at no cost. It would not help with eight of the ten requirements. Let it expire on July 31.

##### Decisions requested on July 21

1.  Approve the plan in section 2, with setup starting July 27.

2.  Decline quotation KP-26-20417.

3.  Agree that the main password of the Long Island City backup server is sealed and held outside IT. I suggest Mr. Maldonado holds it. Without this, "administrators included" in BR-5 is not met.

Step 1 of the plan should not wait for the meeting. The backup storage at 38th Street was 98% full on June 29. I estimate the weekly backup of Shared files will start failing for lack of space about July 26, and the storage will be full in September. Ms. Hunt can authorize this step now.

#### 1. Does the present system meet the requirements?

The table takes the ten requirements in turn. Tier 1 is money and tenant accounts; Tier 2 is needed the same day; Tier 3 the next day; Tier 4 is reference and test.

| **Requirement**                                       | **What June 2026 showed**                                                                                                                                   | **Not met by**       |
|-------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| **BR-1** Recovery point: how much work can be lost    | Everything is backed up once a day. Tier 1 needs hourly, Tier 2 every 4 hours. One missed night (June 10) also put three Tier 3 applications over 24 hours. | 15 of 24 servers     |
| **BR-2** Recovery time: how long until users can work | Accounting 6.8 hours and payments 6.2, against 4. Document management 16.3, against 8. Two applications have nothing to restore from.                       | 5 of 16 applications |
| **BR-3** Copy at Long Island City                     | None for Document management, Board portal or Energy benchmarking. The other copies ran on time.                                                            | 4 of 21 servers      |
| **BR-4** Daily history kept                           | 14 days for most servers, against 30 or 35. Shared files keep 30. The old accounting system keeps 60 and needs 14.                                          | 20 of 24 servers     |
| **BR-5** Copy nobody can delete for 14 days           | The protection is available at Long Island City but has never been turned on.                                                                               | 21 of 21 servers     |
| **BR-6** Finished by 06:00 on business days           | The weekly full backup of Shared files ran past 07:00 on all four Mondays. A make-up backup of Document management ran to 11:45 on June 23.                 | 3 of 24 servers      |
| **BR-7** 95% of sessions succeed each month           | Document management 90%: the storage was too full on June 19, 20 and 21, and nobody saw the alert until Monday. The other jobs reached 96.7% or 100%.       | 1 of 11 jobs         |
| **BR-8** Restore tests up to date                     | Accounting, payments and work orders are overdue. The document store, Board portal, Energy, Management reporting and Infrastructure have never been tested. | 8 of 14 applications |
| **BR-9** Storage no more than 80% full                | 38th Street was over 80% on all 61 days read, with a peak of 98.6%. Long Island City was at 43%.                                                            | 1 of 2 sites         |
| **BR-10** New servers protected in 5 business days    | Board portal was due by April 21 and Energy benchmarking by May 13.                                                                                         | 2 of 24 servers      |

BR-3 and BR-5 apply to the 21 servers in Tiers 1 to 3, and BR-8 to the 14 applications there. Three more tests, for accounting application servers, payments and print services, lapse on July 21 and 22.

##### Which applications are exposed

| **Application**                        | **Tier** | **Loss (1)** | **Time (2)** | **Off-site (3)** | **History (4)** | **Locked (5)** | **Hours (6)** | **Reliable (7)** | **Tested (8)** | **Covered (10)** | **Main exposure**                                                           |
|----------------------------------------|----------|--------------|--------------|------------------|-----------------|----------------|---------------|------------------|----------------|------------------|-----------------------------------------------------------------------------|
| Property accounting and receivables    | 1        | No           | No           | Yes              | No              | No             | Yes           | Yes              | No             | Yes              | Up to a day of entries lost (two days around June 24); 6.8 hours to restore |
| Payment and lockbox processing         | 1        | No           | No           | Yes              | No              | No             | Yes           | Yes              | No             | Yes              | Bank files arrive hourly, backed up nightly; 6.2 hours to restore           |
| Work orders and resident service       | 2        | No           | Yes          | Yes              | No              | No             | Yes           | Yes              | No             | Yes              | Up to a day lost; test overdue since March                                  |
| Document management                    | 2        | No           | No           | No               | No              | No             | No            | No               | No             | Yes              | Fails all but coverage; all backups are in one building                     |
| Board portal                           | 2        | No           | No           | No               | No              | No             | –             | –                | No             | No               | No backup. Its log file is also filling the disk, about mid-September       |
| Directory, DNS and sign-on             | 2        | No           | Yes          | Yes              | No              | No             | Yes           | Yes              | Yes            | Yes              | Up to a day lost                                                            |
| Shared files                           | 3        | Yes          | Yes          | Yes              | Yes             | No             | No            | Yes              | Yes            | Yes              | Best protected; Monday overrun                                              |
| Building staff payroll and timekeeping | 3        | No           | Yes          | Yes              | No              | No             | Yes           | Yes              | Yes            | Yes              | Two-day gap June 9 to 11                                                    |
| Violations and compliance tracking     | 3        | No           | Yes          | Yes              | No              | No             | Yes           | Yes              | Yes            | Yes              | Two-day gap June 9 to 11                                                    |
| Energy benchmarking                    | 3        | No           | No           | No               | No              | No             | –             | –                | No             | No               | No backup                                                                   |
| Management reporting                   | 3        | No           | Yes          | Yes              | No              | No             | Yes           | Yes              | No             | Yes              | Two-day gap June 9 to 11; never tested                                      |
| Remote desktop                         | 3        | Yes          | Yes          | Yes              | No              | No             | Yes           | Yes              | Yes            | Yes              | Short history only                                                          |
| Print services                         | 3        | Yes          | Yes          | Yes              | No              | No             | Yes           | Yes              | Yes            | Yes              | Short history only                                                          |
| Infrastructure management              | 3        | Yes          | Yes          | Yes              | No              | No             | Yes           | Yes              | No             | Yes              | Never tested; most recoveries depend on it                                  |
| Legacy accounting archive              | 4        | Yes          | Yes          | –                | Yes             | –              | Yes           | Yes              | –              | Yes              | Meets all that apply                                                        |
| Test and training                      | 4        | Yes          | Yes          | –                | Yes             | –              | Yes           | Yes              | –              | Yes              | Meets all that apply                                                        |

Numbers in the headings are the BR numbers. A dash means the requirement does not apply or there is no backup to judge. BR-9 applies to storage, not applications. The workbook gives the same for each server.

##### Why it falls short

- **Space goes to the wrong things.** The old accounting system and test servers hold 41% of the space in use at 38th Street because of a 60-day setting made in 2022 for two quarter ends. Shared files and Document management take another 53%, mostly because they are copied in full every week, a method the present storage no longer needs.

- **One schedule for everything.** Every job runs once a day, whatever the business can afford to lose.

- **New servers are added by hand,** so two were missed.

- **Failures go unseen.** Alerts go to a mailbox nobody watches at weekends, failed jobs do not try again, and a copy job reports "Success" when it had nothing to copy.

- **Tests are not timed against the limit.** The accounting database test of November 2025 is logged as a pass, but took 5 hours 21 minutes against a limit of 4 hours.

#### 2. What to change, in what order, and what to expect

Space comes first because nothing else is safe at 98% full. Unprotected servers follow, then the insurance condition, then the shorter intervals.

| **Step** | **When**                           | **Change**                                                                                                                                                                                                                   | **Result**                                                                        |
|----------|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| 1        | By July 24, or first thing July 27 | Cut the history of the old accounting and test servers to 14 days (Ms. Jimenez confirmed June 11 that it is not needed). Put Board portal and Energy benchmarking into backup. Send alerts to a phone every day of the week. | 38th Street falls to about 66% full. Every server has a backup.                   |
| 2        | Week of July 27                    | Stop the weekly full backups of Shared files and Document management. Keep 35 days of history. Retry failed jobs. Save the accounting and payment databases' changes every 15 minutes. Test restoring both applications.     | Nights finish on time. At most 15 minutes of accounting and payment entries lost. |
| 3        | Week of August 3                   | Test restoring Document management. Lock the Long Island City copies for 14 days. Start its first copy there. Drop the copy of the old accounting and test servers, which is not required and takes the room needed.         | Insurance condition in place. All of Tiers 1 to 3 have an offsite copy.           |
| 4        | Week of August 10                  | Group the jobs by tier. Run Tier 1 every hour and Tier 2 every 2 hours, so one missed run does not break the limit.                                                                                                          | Recovery points met for every application.                                        |
| 5        | Weeks of August 17 and 24          | Keep standby copies of the accounting and payment servers, refreshed hourly, on the Long Island City host bought in 2025. Switch over to them in a test.                                                                     | Both running again in about 2 hours (planned).                                    |
| 6        | August 31 to September 18          | Clear the remaining overdue tests. Rehearse the loss of production storage. Check weekly for unprotected servers.                                                                                                            | All tests up to date.                                                             |
| 7        | By September 25, then monthly      | Give the insurer the evidence. Report each month against BR-1 to BR-10, first for September.                                                                                                                                 | The Committee sees compliance each month.                                         |

Nadia Alexander's two days a week are enough. The settings, checks and way back for each step are in the workbook.

##### Expected result

| **Requirement**     | **June 2026**                                      | **After the plan**                                                                    | **Shown by**          |
|---------------------|----------------------------------------------------|---------------------------------------------------------------------------------------|-----------------------|
| BR-1 Recovery point | 24 hours; up to 96                                 | Tier 1 databases 15 minutes; other Tier 1 one hour; Tier 2 two hours; Tier 3 24 hours | September report      |
| BR-2 Recovery time  | Accounting 6.8 h, payments 6.2 h, documents 16.3 h | About 2 h, 1.5 h and 1.5 h (planned)                                                  | Tests by August 28    |
| BR-3 Offsite copy   | 17 of 21 servers                                   | 21 of 21                                                                              | August 9              |
| BR-4 History        | 14 days for most                                   | 35 days, Tiers 1 to 3; 14 days, Tier 4                                                | Early September       |
| BR-5 Locked copy    | None                                               | 21 of 21 servers for 14 days                                                          | End of August         |
| BR-6 Working hours  | 5 overruns                                         | None expected                                                                         | From August 3         |
| BR-7 Reliability    | Lowest job 90%                                     | 95% or better, with retries                                                           | September report      |
| BR-8 Restore tests  | 6 of 14 up to date                                 | 14 of 14                                                                              | Mid-September         |
| BR-9 Storage        | 38th Street 98%, Long Island City 43%              | 34% and 62%; 41% and 77% in June 2028                                                 | July 28 (38th Street) |
| BR-10 Coverage      | 22 of 24 servers                                   | 24 of 24, checked weekly                                                              | July 24 to 28         |

(picture: Line chart of backup storage use to June 2028. 38th Street unchanged rises from 98% to 113%. With the plan, 38th Street goes from 34% to 41% and Long Island City from 62% to 77%. The limit is 80%.)

**Figure 1. Use of backup storage at its weekly peak, June 2026 to June 2028.** Growth is the same as in the past year. "With the plan" is the level once the changeover is complete.

##### What is not certain, or cannot be met this way

- **Recovery times have to be proven.** Document management would run directly from the backup while it is moved back. We have done this with two small servers, never with one of 4.9 TB. If the August test fails, the 8-hour limit cannot be met with what we own: the standby host has too little disk and memory for it. I would then return with a cost for disk at Long Island City.

- **Loss of all production storage.** On paper, Tier 1 would be back in about 3 hours, Tier 2 in under 7 and Tier 3 in under 11. Most servers would run, more slowly, from the backup storage until production storage is replaced. The records show no arrangement for replacing it.

- **Long Island City has little room to spare by 2028.** It reaches 77% if we add the same amount of data each year, and 80.4%, just over the limit, if growth compounds. We will review it at 70%, expected about mid-2027. Any future disk purchase is likely to be needed there.

- **Some results take time.** Longer history cannot be created after the fact, and July and August will still show misses. September is the first month that can meet every requirement.

- **A rare long run will break the rules.** If the software loses track of changes on the document server, it must read all of it, about 12 hours. It happened to one Shared files disk on June 9. We would run it at a weekend and report the exception.

- **The locked copy can be a day old.** If an attacker destroyed everything at 38th Street and the standby copies, up to a day of accounting work could still be lost. BRR-2026 allows this, but the Committee should know it.

#### 3. Quotation KP-26-20417

Kestrel Point offers a 48 TB storage shelf for 38th Street at \$24,317.23 including tax, support and installation. The arithmetic is correct. Delivery is 3 to 4 weeks.

|                            | **Nothing changed** | **Buy the shelf only**         | **The plan**               |
|----------------------------|---------------------|--------------------------------|----------------------------|
| Cost of equipment          | None                | \$24,317.23                    | None                       |
| 38th Street use now        | 98%                 | 53%                            | 34%                        |
| 38th Street use, June 2028 | 113%                | 61%                            | 41%                        |
| Requirements met           | 0 of 10             | 2 of 10 (reliability, storage) | 10 of 10, subject to tests |

**I recommend declining it,** for three reasons:

- **The space is already there.** Old history and repeated full backups fill it. Removing them frees more than the plan uses.

- **It does not address the main exposures.** With the shelf, we would still have unprotected servers, daily backups of hourly work, slow restores, no offsite copy of the documents and no locked copy.

- **It is for the wrong site.** If more disk is needed later, it will be at Long Island City.

No capital is set aside for backup in 2026, so the purchase would also need a separate request.

#### 4. Who needs to do what

| **Who**                           | **What**                                                                                                                    | **By**                                   |
|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| Operations Committee              | The three decisions on page 1                                                                                               | July 21                                  |
| Denise Hunt                       | Authorize step 1 ahead of the meeting; send evidence to the insurer                                                         | July 20; September 25                    |
| Paul Henderson                    | Carry out step 1; set weekend and holiday cover for alerts; monthly report                                                  | July 24; from October                    |
| Nadia Alexander                   | Steps 2 to 6, from the workbook                                                                                             | July 27 to September 18                  |
| Julia Jimenez                     | Agree that the old accounting system no longer needs a copy at Long Island City; check balances in the accounting tests     | August 3; weeks of July 27 and August 24 |
| Hannah Mendoza                    | Say how long the scanning backlog project will run (it caused over half of last year's growth); check documents in the test | August 3                                 |
| Charlotte Howell, Jennifer Butler | Check work orders, Board portal and Energy benchmarking in their tests                                                      | Weeks of August 17 and 31                |

##### Basis of this report

Findings come from the records of June 2026 and the settings exported July 1; July results were not available. Restore times use the speed measured in nine whole-server tests, about 5.6 GB a minute, with servers restored one after another. Growth repeats June 2025 to June 2026. New servers have no history and take the average. Other assumptions are listed in the workbook.

## Backup\_Evaluation\_Workbook\_2026-07-17.xlsx

[Open the file](output/Backup_Evaluation_Workbook_2026-07-17.xlsx) · Excel workbook, 119 KB

**Sheet: Start here**

| Backup and recovery: assessment, job settings and capacity |   |   |   |   |
|---|---|---|---|---|
| Barrow &amp; Crane Residential Management Corp.  \|  Supports the report to the Operations Committee of July 21, 2026. Test month June 2026. |   |   |   |   |
| Result |   |   |   |   |
| Requirement | June 2026 | Not met by | Expected | When, and how it will be shown |
| BR-1 Recovery point | Not met | 15 of 24 servers | Met | All jobs on the new schedule by August 14; September is the first full month |
| BR-2 Recovery time | Not met | 5 of 16 applications | Met | Tested July 27 to August 28 (T-01, T-02, T-07) |
| BR-3 Offsite copy | Not met | 4 of 21 servers | Met | From August 9, when the first document management copy is complete |
| BR-4 Retention | Not met | 20 of 24 servers | Met | 35 days of points have built up by early September |
| BR-5 Protected copy | Not met | 21 of 21 servers | Met | Lock on from the week of August 3; 14 days locked for every server by the end of August, before the October 1 insurance renewal |
| BR-6 Working hours | Not met | 3 of 24 servers | Met | From Monday August 3 |
| BR-7 Reliability | Not met | 1 of 11 jobs | Met | September is the first full month |
| BR-8 Restore tests | Not met | 8 of 14 applications | Met | Last overdue test in the week of September 8 |
| BR-9 Capacity | Not met | 1 of 2 repositories | Met | 38th Street below 80% once the legacy history is removed; projection to June 2028 on "Capacity projection" |
| BR-10 Coverage | Not met | 2 of 24 servers | Met | By July 24, or July 28 at the latest |
| Repositories |   |   |   |   |
|   | June 30, 2026 | Plan, steady state | June 2028 | Remarks |
| REPO-NYC01, 38th Street | 0.936 | 0.3366 | 0.4078 | Weekly peak was 98.6% on June 18 |
| REPO-LIC01, Long Island City | 0.428 | 0.6211 | 0.7672 | 80.4% in June 2028 if growth compounds instead of adding the same GB each year |
| Where to find things |   |   |   |   |
| Sheet | For | What it holds |   |   |
| Server assessment | Review | Every server against BR-1 to BR-10, with the evidence |   |   |
| Application assessment | Review | The same by application, with restore times |   |   |
| Server to job | Setup | New job, tag, copy job and recovery method for each of the 24 servers |   |   |
| Job settings | Setup | Every setting for the seven backup jobs and the replication job |   |   |
| Copy jobs and repository | Setup | Six copy jobs, repository locking, alerts |   |   |
| Schedule | Setup | Start times by hour and weekly fulls |   |   |
| Setup steps | Setup | Order of work from July 24 to October, with checks and way back |   |   |
| Restore tests | Setup | Test calendar to July 2027 |   |   |
| Recovery sequence | Setup | Order and planning times if production storage is lost |   |   |
| Capacity inputs | Review | Measured sizes, growth and assumptions (yellow cells can be changed) |   |   |
| Capacity projection | Review | Month by month to June 2028, both repositories, with chart |   |   |
| Space during change | Setup | Space week by week while old fulls age out |   |   |
| Fit checks and quote | Review | Standby host, circuit, licenses; quotation KP-26-20417 |   |   |
| June job results | Evidence | Success rate by job, working-hours overruns, repository readings |   |   |
| Requirements | Evidence | Tier table, how each requirement was judged, assumptions |   |   |
| June sessions | Evidence | The June export |   |   |
| Nadia: start here |   |   |   |   |
| 1.  Read "Setup steps" first. It refers to the other Setup sheets in the order you need them. |   |   |   |   |
| 2.  Check on the console before starting: exact software build; whether backup files are kept per machine or per job; whether BCDMS01's guest password was renewed; |   |   |   |   |
| free disk on BCVBR01 for Instant Recovery write cache. The records do not show these. |   |   |   |   |
| 3.  Enter dates and initials in the Done column, and test times in the Result column. |   |   |   |   |

**Sheet: Server assessment**

| Assessment of every server against BRR-2026 (June 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Met / Not met cells are formulas. White columns hold the evidence. Tier 4 is exempt from BR-3, BR-5 and BR-8. BR-9 is judged per repository: see "June job results" and "Capacity projection". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BR-2 is an application requirement and is carried across from "Application assessment". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Server | Application | Tier | Used GB | Job in June | Longest gap (hours) | RPO (hours) | BR-1 Recovery point | BR-2 Recovery time | Copy job | Daily copies kept | BR-3 Offsite copy | Daily points kept | Daily points required | BR-4 Retention | Days locked |
| BCSQL01 | Property accounting and receivables | 1 | 1640 | PROD-SQL | 48 | 1 | Not met | Not met | COPY-PROD-SQL | 14 | Met | 14 | 35 | Not met | 0 |
| BCAPP01 | Property accounting and receivables | 1 | 140 | PROD-APP | 48 | 1 | Not met | Not met | COPY-PROD-APP | 14 | Met | 14 | 35 | Not met | 0 |
| BCAPP02 | Property accounting and receivables | 1 | 138 | PROD-APP | 48 | 1 | Not met | Not met | COPY-PROD-APP | 14 | Met | 14 | 35 | Not met | 0 |
| BCPAY01 | Payment and lockbox processing | 1 | 95 | PROD-APP | 48 | 1 | Not met | Not met | COPY-PROD-APP | 14 | Met | 14 | 35 | Not met | 0 |
| BCWO01 | Work orders and resident service | 2 | 160 | PROD-APP | 48 | 4 | Not met | Met | COPY-PROD-APP | 14 | Met | 14 | 35 | Not met | 0 |
| BCWOSQL01 | Work orders and resident service | 2 | 420 | PROD-SQL | 48 | 4 | Not met | Met | COPY-PROD-SQL | 14 | Met | 14 | 35 | Not met | 0 |
| BCDMS01 | Document management | 2 | 240 | DMS | 96 | 4 | Not met | Not met | None | 0 | Not met | 14 | 35 | Not met | 0 |
| BCDMSFS01 | Document management | 2 | 4900 | DMS | 96 | 4 | Not met | Not met | None | 0 | Not met | 14 | 35 | Not met | 0 |
| BCBRD01 | Board portal | 2 | 320 | None | No backup | 4 | Not met | Not met | None | 0 | Not met | 0 | 35 | Not met | 0 |
| BCDC01 | Directory, DNS and sign-on | 2 | 70 | INFRA | 24 | 4 | Not met | Met | COPY-INFRA | 14 | Met | 14 | 35 | Not met | 0 |
| BCDC02 | Directory, DNS and sign-on | 2 | 68 | INFRA | 24 | 4 | Not met | Met | COPY-INFRA | 14 | Met | 14 | 35 | Not met | 0 |
| BCFS01 | Shared files | 3 | 3300 | FILE | 24 | 24 | Met | Met | COPY-FILE | 14 | Met | 30 | 30 | Met | 0 |
| BCHR01 | Building staff payroll and timekeeping | 3 | 210 | PROD-APP | 48 | 24 | Not met | Met | COPY-PROD-APP | 14 | Met | 14 | 30 | Not met | 0 |
| BCCMP01 | Violations and compliance tracking | 3 | 185 | PROD-APP | 48 | 24 | Not met | Met | COPY-PROD-APP | 14 | Met | 14 | 30 | Not met | 0 |
| BCNRG01 | Energy benchmarking | 3 | 260 | None | No backup | 24 | Not met | Not met | None | 0 | Not met | 0 | 30 | Not met | 0 |
| BCRPT01 | Management reporting | 3 | 640 | PROD-APP | 48 | 24 | Not met | Met | COPY-PROD-APP | 14 | Met | 14 | 30 | Not met | 0 |
| BCRDS01 | Remote desktop | 3 | 132 | INFRA | 24 | 24 | Met | Met | COPY-INFRA | 14 | Met | 14 | 30 | Not met | 0 |
| BCRDS02 | Remote desktop | 3 | 129 | INFRA | 24 | 24 | Met | Met | COPY-INFRA | 14 | Met | 14 | 30 | Not met | 0 |
| BCPRT01 | Print services | 3 | 75 | INFRA | 24 | 24 | Met | Met | COPY-INFRA | 14 | Met | 14 | 30 | Not met | 0 |
| BCVC01 | Infrastructure management | 3 | 96 | INFRA | 24 | 24 | Met | Met | COPY-INFRA | 14 | Met | 14 | 30 | Not met | 0 |
| BCMON01 | Infrastructure management | 3 | 118 | INFRA | 24 | 24 | Met | Met | COPY-INFRA | 14 | Met | 14 | 30 | Not met | 0 |
| BCLEG01 | Legacy accounting archive | 4 | 2900 | LEGACY-TEST | 48 | 168 | Met | Met | COPY-LEGACY-TEST | 60 | Not required | 60 | 14 | Met | 0 |
| BCTST01 | Test and training | 4 | 380 | LEGACY-TEST | 48 | 168 | Met | Met | COPY-LEGACY-TEST | 60 | Not required | 60 | 14 | Met | 0 |
| BCTST02 | Test and training | 4 | 610 | LEGACY-TEST | 48 | 168 | Met | Met | COPY-LEGACY-TEST | 60 | Not required | 60 | 14 | Met | 0 |
| Servers not met |   |   | 17226 |   |   |   | 15 | 8 |   |   | 4 |   |   | 20 |   |

… (more columns in the original file)

**Sheet: Application assessment**

| Assessment by application (June 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Roll-up of "Server assessment". An application is Not met if any of its servers is. BR-9 applies to the repositories (REPO-NYC01 not met, REPO-LIC01 met), so it is not shown here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Restore times use the line fitted to the nine whole-server tests in the log (below), restored one after the other as in those tests. Production storage is assumed to be available. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Application | Tier | Business owner | Servers restored | GB to restore | Restore (min) | Checks (min) | Total (hours) | RTO (hours) | BR-1 Recovery point | BR-2 Recovery time | BR-3 Offsite copy | BR-4 Retention | BR-5 Protected copy | BR-6 Working hours | BR-7 Job reliability |
| Property accounting and receivables | 1 | J. Jimenez | BCSQL01, BCAPP01, BCAPP02 | 1918 | 345.81 | 60 | 6.7635 | 4 | Not met | Not met | Met | Not met | Not met | Met | Met |
| Payment and lockbox processing | 1 | J. Jimenez | BCSQL01, BCPAY01 | 1735 | 313.004 | 60 | 6.2167 | 4 | Not met | Not met | Met | Not met | Not met | Met | Met |
| Work orders and resident service | 2 | C. Howell | BCWO01, BCWOSQL01 | 580 | 105.948 | 25 | 2.1825 | 8 | Not met | Met | Met | Not met | Not met | Met | Met |
| Document management | 2 | H. Mendoza | BCDMS01, BCDMSFS01 | 5140 | 923.417 | 55 | 16.307 | 8 | Not met | Not met | Not met | Not met | Not met | Not met | Not met |
| Board portal | 2 | C. Howell | BCBRD01 | None | - | - | No backup | 8 | Not met | Not met | Not met | Not met | Not met | No backup | No backup |
| Directory, DNS and sign-on | 2 | P. Henderson | BCDC01 (either of the pair) | 70 | 14.52 | 20 | 0.5753 | 8 | Not met | Met | Met | Not met | Not met | Met | Met |
| Shared files | 3 | H. Mendoza | BCFS01 | 3300 | 593.561 | 35 | 10.476 | 24 | Met | Met | Met | Met | Not met | Not met | Met |
| Building staff payroll and timekeeping | 3 | R. Maldonado | BCHR01 | 210 | 39.6178 | 20 | 0.9936 | 24 | Not met | Met | Met | Not met | Not met | Met | Met |
| Violations and compliance tracking | 3 | J. Butler | BCCMP01 | 185 | 35.1361 | 15 | 0.8356 | 24 | Not met | Met | Met | Not met | Not met | Met | Met |
| Energy benchmarking | 3 | J. Butler | BCNRG01 | None | - | - | No backup | 24 | Not met | Not met | Not met | Not met | Not met | No backup | No backup |
| Management reporting | 3 | J. Jimenez | BCRPT01 | 640 | 116.704 | 20 | 2.2784 | 24 | Not met | Met | Met | Not met | Not met | Met | Met |
| Remote desktop | 3 | P. Henderson | BCRDS01 (either of the pair) | 132 | 25.6348 | 20 | 0.7606 | 24 | Met | Met | Met | Not met | Not met | Met | Met |
| Print services | 3 | P. Henderson | BCPRT01 | 75 | 15.4164 | 10 | 0.4236 | 24 | Met | Met | Met | Not met | Not met | Met | Met |
| Infrastructure management | 3 | P. Henderson | BCVC01, BCMON01 | 214 | 40.3349 | 30 | 1.1722 | 24 | Met | Met | Met | Not met | Not met | Met | Met |
| Legacy accounting archive | 4 | J. Jimenez | BCLEG01 | 2900 | 521.853 | 20 | 9.0309 | 120 | Met | Met | Not required | Met | Not required | Met | Met |
| Test and training | 4 | P. Henderson | BCTST01, BCTST02 | 990 | 179.448 | 40 | 3.6575 | 120 | Met | Met | Not required | Met | Not required | Met | Met |
| Applications not met |   |   |   |   |   |   |   |   | 10 | 5 | 3 | 13 | 14 | 2 | 1 |
| Restore speed from the test log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fitted to the whole-server tests at right |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GB per minute | 5.5782 |   | Whole-server test | GB | Minutes |   |   |   |   |   |   |   |   |   |   |
| Fixed minutes per restore | 1.9712 |   | RT-25-07 BCPRT01 | 72 | 16 |   |   |   |   |   |   |   |   |   |   |
|   |   |   | RT-25-08 BCFS01 | 3112 | 562 |   |   |   |   |   |   |   |   |   |   |
|   |   |   | RT-25-09 BCWO01, BCWOSQL01 | 531 | 96 |   |   |   |   |   |   |   |   |   |   |
|   |   |   | RT-25-10 BCHR01 | 201 | 38 |   |   |   |   |   |   |   |   |   |   |
|   |   |   | RT-25-11 BCSQL01 | 1551 | 276 |   |   |   |   |   |   |   |   |   |   |
|   |   |   | RT-26-01 BCDMS01 | 231 | 43 |   |   |   |   |   |   |   |   |   |   |
|   |   |   | RT-26-02 BCDC02 | 67 | 15 |   |   |   |   |   |   |   |   |   |   |
|   |   |   | RT-26-04 BCPAY01 | 94 | 20 |   |   |   |   |   |   |   |   |   |   |
|   |   |   | RT-26-05 BCAPP01 | 139 | 27 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Server to job**

| Where each server goes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Select servers by vSphere tag, not by name. Recovery point and retention are checked by formula against the tier. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Server | Application | Tier | Present job | New job | vSphere tag | Copy job | Planned interval (hours) | RPO (hours) | BR-1 planned | Retention (days) | BR-4 planned | Recovery method | SQL database (recovery model) | Notes for setup |
| BCSQL01 | Property accounting and receivables | 1 | PROD-SQL | T1-SQL | BKP-T1-SQL and REP-T1 | COPY-T1-SQL | 0.25 | 1 | Met | 35 | Met | Failover to replica | PMACCT, LOCKBOX, VENDORAP (FULL) | Nightly image plus log backup every 15 minutes plus hourly replica. Only T1-SQL may handle the logs. |
| BCAPP01 | Property accounting and receivables | 1 | PROD-APP | T1-APP | BKP-T1-APP and REP-T1 | COPY-T1-APP | 1 | 1 | Met | 35 | Met | Failover to replica | - | Hourly backup on the hour and hourly replica on the half hour. |
| BCAPP02 | Property accounting and receivables | 1 | PROD-APP | T1-APP | BKP-T1-APP and REP-T1 | COPY-T1-APP | 1 | 1 | Met | 35 | Met | Failover to replica | - | As BCAPP01. |
| BCPAY01 | Payment and lockbox processing | 1 | PROD-APP | T1-APP | BKP-T1-APP and REP-T1 | COPY-T1-APP | 1 | 1 | Met | 35 | Met | Failover to replica | - | As BCAPP01. Covers bank files that arrive hourly. |
| BCWO01 | Work orders and resident service | 2 | PROD-APP | T2-CORE | BKP-T2-CORE | COPY-T2-CORE | 2 | 4 | Met | 35 | Met | Instant Recovery | - | New chain in T2-CORE. Keep old PROD-APP points 35 days. |
| BCWOSQL01 | Work orders and resident service | 2 | PROD-SQL | T2-CORE | BKP-T2-CORE | COPY-T2-CORE | 2 | 4 | Met | 35 | Met | Instant Recovery | WORKORD (SIMPLE) | New chain in T2-CORE. Leave the database in SIMPLE: the 2-hour image meets the RPO. Keep old PROD-SQL points 35 days. |
| BCDMS01 | Document management | 2 | DMS | DMS | BKP-DMS | COPY-DMS | 2 | 4 | Met | 35 | Met | Instant Recovery | DMSINDEX (FULL) | Stays in DMS. Guest password warning June 25 (7 days): check it was renewed. |
| BCDMSFS01 | Document management | 2 | DMS | DMS | BKP-DMS | COPY-DMS | 2 | 4 | Met | 35 | Met | Instant Recovery | - | Stays in DMS, so no new 4.9 TB full is needed at 38th Street. Virtual disk is 6,000 GB and fills about late 2027 at present growth. |
| BCBRD01 | Board portal | 2 | None | T2-CORE | BKP-T2-CORE | COPY-T2-CORE | 2 | 4 | Met | 35 | Met | Instant Recovery | BOARDPRTL (FULL) | First protected in PROD-SQL (step 1), then moved. Truncate logs, then shrink the 118 GB log file once. |
| BCDC01 | Directory, DNS and sign-on | 2 | INFRA | T2-CORE | BKP-T2-CORE and REP-T1 | COPY-T2-CORE | 2 | 4 | Met | 35 | Met | Instant Recovery | - | Also replicated, so sign-on is available to the Tier 1 replicas. New chain in T2-CORE. |
| BCDC02 | Directory, DNS and sign-on | 2 | INFRA | T2-CORE | BKP-T2-CORE | COPY-T2-CORE | 2 | 4 | Met | 35 | Met | Instant Recovery | - | New chain in T2-CORE. |
| BCFS01 | Shared files | 3 | FILE | FILE | BKP-FILE | COPY-FILE | 24 | 24 | Met | 35 | Met | Instant Recovery | - | Stays in FILE. |
| BCHR01 | Building staff payroll and timekeeping | 3 | PROD-APP | T3-NIGHT | BKP-T3-NIGHT | COPY-T3-NIGHT | 24 | 24 | Met | 35 | Met | Instant Recovery | TIMEKEEP (SIMPLE) | New chain in T3-NIGHT. Keep old PROD-APP points 35 days. |
| BCCMP01 | Violations and compliance tracking | 3 | PROD-APP | T3-NIGHT | BKP-T3-NIGHT | COPY-T3-NIGHT | 24 | 24 | Met | 35 | Met | Instant Recovery | VIOLTRK (SIMPLE) | As BCHR01. |
| BCNRG01 | Energy benchmarking | 3 | None | T3-NIGHT | BKP-T3-NIGHT | COPY-T3-NIGHT | 24 | 24 | Met | 35 | Met | Instant Recovery | METERDATA (SIMPLE) | First protected in PROD-APP (step 1), then moved. |
| BCRPT01 | Management reporting | 3 | PROD-APP | T3-NIGHT | BKP-T3-NIGHT | COPY-T3-NIGHT | 24 | 24 | Met | 35 | Met | Instant Recovery | RPTDW (SIMPLE) | As BCHR01. Warehouse is rebuilt at 02:30; T3-NIGHT is clear of it. |
| BCRDS01 | Remote desktop | 3 | INFRA | T3-NIGHT | BKP-T3-NIGHT | COPY-T3-NIGHT | 24 | 24 | Met | 35 | Met | Instant Recovery | - | Stays in this job (was INFRA). |
| BCRDS02 | Remote desktop | 3 | INFRA | T3-NIGHT | BKP-T3-NIGHT | COPY-T3-NIGHT | 24 | 24 | Met | 35 | Met | Instant Recovery | - | Stays in this job (was INFRA). |
| BCPRT01 | Print services | 3 | INFRA | T3-NIGHT | BKP-T3-NIGHT | COPY-T3-NIGHT | 24 | 24 | Met | 35 | Met | Instant Recovery | - | Stays in this job (was INFRA). |
| BCVC01 | Infrastructure management | 3 | INFRA | T3-NIGHT | BKP-T3-NIGHT | COPY-T3-NIGHT | 24 | 24 | Met | 35 | Met | Instant Recovery | - | Recover first if production storage is lost, straight to an ESXi host. |
| BCMON01 | Infrastructure management | 3 | INFRA | T3-NIGHT | BKP-T3-NIGHT | COPY-T3-NIGHT | 24 | 24 | Met | 35 | Met | Instant Recovery | - | Update VMware Tools. |
| BCLEG01 | Legacy accounting archive | 4 | LEGACY-TEST | LEGACY-TEST | BKP-LEGACY-TEST | None | 24 | 168 | Met | 14 | Met | Full restore | - | No copy at Long Island City (Tier 4; J. Jimenez to confirm). |
| BCTST01 | Test and training | 4 | LEGACY-TEST | LEGACY-TEST | BKP-LEGACY-TEST | None | 24 | 168 | Met | 14 | Met | Full restore | - | Stays in LEGACY-TEST. No copy at Long Island City. |
| BCTST02 | Test and training | 4 | LEGACY-TEST | LEGACY-TEST | BKP-LEGACY-TEST | None | 24 | 168 | Met | 14 | Met | Full restore | - | As BCTST01. Refresh from production adds about 0.3 TB for two to three weeks. |

**Sheet: Job settings**

| Backup and replication job settings |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Enter these on BCVBR01. Six jobs are edited in place (three of them renamed), so their history and full backups are kept. Only T2-CORE and REP-T1 are new. Settings not listed stay as they are (including block size and compression, where a change would force new fulls). |   |   |   |   |   |   |   |   |
| Bold = differs from the present setting, or new. |   |   |   |   |   |   |   |   |
| Setting | T1-SQL | T1-APP | T2-CORE | DMS | T3-NIGHT | FILE | LEGACY-TEST | REP-T1 |
| Built from | PROD-SQL, renamed | PROD-APP, renamed | New job | DMS, edited | INFRA, renamed | FILE, edited | LEGACY-TEST, edited | New job |
| Type | Backup | Backup | Backup | Backup | Backup | Backup | Backup | Replication |
| Servers | BCSQL01 only | BCAPP01, BCAPP02, BCPAY01 | BCDC01, BCDC02, BCWOSQL01, BCWO01, BCBRD01 | BCDMS01, BCDMSFS01 | BCVC01, BCMON01, BCRDS01, BCRDS02, BCPRT01, BCHR01, BCCMP01, BCNRG01, BCRPT01 | BCFS01 | BCLEG01, BCTST01, BCTST02 | BCDC01, BCSQL01, BCAPP01, BCAPP02, BCPAY01 (in this order) |
| Select by tag | BKP-T1-SQL | BKP-T1-APP | BKP-T2-CORE | BKP-DMS | BKP-T3-NIGHT | BKP-FILE | BKP-LEGACY-TEST | REP-T1 |
| Schedule | Daily 22:00 image<br>Log backup every 15 minutes, all day | Every 1 hour, at :00, all day, every day | Every 2 hours from 00:50 (even hours), every day | Every 2 hours from 00:15 (even hours), every day | Daily 20:10 | Daily 21:00 | Daily 00:30 | Every 1 hour, at :30, all day, every day |
| Method | Forward incremental | Forward incremental | Forward incremental | Forward incremental | Forward incremental | Forward incremental | Forward incremental | Incremental replica |
| Synthetic full | Saturday | Saturday | Saturday | Sunday | Saturday | Saturday | Sunday | n/a |
| Active full | None | None | None | None (remove Friday) | None | None (remove Sunday) | None (remove Sunday) | n/a |
| Retention | 35 days | 35 days | 35 days | 35 days | 35 days | 35 days | 14 days | 12 restore points |
| Remove deleted items | After 35 days | After 35 days | After 35 days | After 35 days | After 35 days | After 35 days | Off | n/a |
| Application-aware processing | On<br>Require success | On<br>Try, ignore failures | On<br>Try, ignore failures | On<br>Try, ignore failures | On<br>Try, ignore failures | On<br>Try, ignore failures | Off | On<br>Try, ignore failures |
| SQL log handling | Back up logs every 15 minutes; keep last 14 days | Do not touch logs (no SQL) | Truncate logs (acts on BOARDPRTL) | Truncate logs (DMSINDEX) | Do not touch logs (all SIMPLE) | n/a | n/a | Perform copy only. Must never truncate |
| Automatic retry | 3 times, 10 min apart | 3 times, 5 min apart | 3 times, 10 min apart | 3 times, 10 min apart | 3 times, 10 min apart | 3 times, 10 min apart | 3 times, 10 min apart | 3 times, 5 min apart |
| Target | REPO-NYC01 | REPO-NYC01 | REPO-NYC01 | REPO-NYC01 | REPO-NYC01 | REPO-NYC01 | REPO-NYC01 | BCESX-LIC01, datastore LIC-DS01, thin disks |
| Space check script | Keep | Remove (hourly run) | Not used | Remove (2-hourly run) | Keep | Keep | Keep | n/a |
| Replica settings | n/a | n/a | n/a | n/a | n/a | n/a | n/a | Suffix \_replica; production network names kept (networks are extended, no re-addressing); seed from REPO-LIC01 copies where offered; power on only in failover or isolated test |
| Expected run | 17 to 22 min (June); log runs short | About 8 to 10 min | About 14 min | About 8 to 13 min | About 20 min | About 17 min | About 9 min; 2 h after a test refresh | About 15 to 17 min; time the first week |
| Why | Tier 1 databases lose at most 15 minutes | Tier 1, 1 hour; the replica half an hour later covers one missed run | Tier 2, 4 hours; 2-hourly so one missed run is not a breach | Tier 2, 4 hours; as T2-CORE. No more 12-hour fulls | Tier 3, once a day, outside working hours | Tier 3. No more 10-hour full into Monday | Tier 4. Retention set in 2022 is no longer needed (J. Jimenez, June 11) | Tier 1 back within 4 hours, also if production storage is lost |
| Rules for these jobs |   |   |   |   |   |   |   |   |
| 1.  Run times are estimated from June: about 7 minutes for two or three servers, 13 for seven, plus 0.2 minutes per GB read. Time each job in its first week. On business days no run may pass 30 minutes between 06:00 and 20:00. |   |   |   |   |   |   |   |   |
| 2.  The software has no 30-minute cut-off. If a daytime run passes 30 minutes, stop it and let the next run pick up the change. The usual cause is a change-tracking reset, which makes the job read whole disks (BCFS01, June 9: 188 minutes). A reset on BCDMSFS01 needs about 12 hours: run it on a … |   |   |   |   |   |   |   |   |
| 3.  Do not create a second job that truncates or backs up logs on BCSQL01. It would break the 15-minute log chain. |   |   |   |   |   |   |   |   |
| 4.  Leave storage-level health checks off the hourly and 2-hourly jobs until one has been timed on T3-NIGHT. A long check can hold the backup chain. For the other jobs use the first Sunday of the month. |   |   |   |   |   |   |   |   |
| 5.  The Sunday 14:00 index rebuild on BCSQL01 will make that afternoon's log backups and replica runs larger. It is not a business day, so BR-6 is not affected. |   |   |   |   |   |   |   |   |

**Sheet: Copy jobs and repository**

| Copy jobs to Long Island City, repositories and alerts |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All copies move to the night, when the circuit allows 450 Mbps. "Weekly full" is needed because the repository cannot lock a chain that is merged forward every day, which is how the copies work now. |   |   |   |   |   |   |   |   |
| Copy job | Built from | Source job | Daily start | Mode | Retention | Weekly full (GFS) | Automatic retry | Notes |
| COPY-T3-NIGHT | COPY-INFRA, renamed | T3-NIGHT | 01:00 | Periodic copy, latest restore point | 14 days; deleted items after 21 days | Keep 1 weekly, Sunday, synthetic | 3 times, 10 min | First run carries new fulls for BCHR01, BCCMP01, BCNRG01, BCRPT01 (about 0.65 TB) |
| COPY-FILE | COPY-FILE, edited | FILE | 01:15 | Periodic copy, latest restore point | 14 days; deleted items after 21 days | Keep 1 weekly, Sunday, synthetic | 3 times, 10 min | Was 10:30. FILE now finishes about 21:17 |
| COPY-T1-SQL | COPY-PROD-SQL, renamed | T1-SQL | 01:30 | Periodic copy, latest restore point | 14 days; deleted items after 21 days | Keep 1 weekly, Sunday, synthetic | 3 times, 10 min | Copies the 22:00 image. Logs stay at 38th Street |
| COPY-T1-APP | COPY-PROD-APP, renamed | T1-APP | 01:45 | Periodic copy, latest restore point | 14 days; deleted items after 21 days | Keep 1 weekly, Sunday, synthetic | 3 times, 10 min | Takes the latest hourly point |
| COPY-T2-CORE | New | T2-CORE | 02:00 | Periodic copy, latest restore point | 14 days; deleted items after 21 days | Keep 1 weekly, Sunday, synthetic | 3 times, 10 min | First run about 0.5 TB |
| COPY-DMS | New | DMS | 03:00 | Periodic copy, latest restore point | 14 days; deleted items after 21 days | Keep 1 weekly, Sunday, synthetic | 3 times, 10 min | No DMS copy exists today. First run about 4.7 TB: start Friday August 7 at 19:00, about 26 hours |
| COPY-LEGACY-TEST | Remove | LEGACY-TEST | - | - | - | - | - | Delete the job and its 2.65 TB. Not required for Tier 4, and the space is needed for DMS |
| Repositories |   |   |   |   |   |   |   |   |
| Item | Setting |   |   |   |   |   |   |   |
| REPO-LIC01 | Re-register as a hardened Linux repository. Turn on "Make recent backups immutable for" 14 days. Use a single-use login for deployment; store no password or key on BCVBR01. Keep XFS with reflink (fast clone). |   |   |   |   |   |   |   |
| REPO-LIC01 server | Disable SSH after setup. Non-root service account, no sudo. Disconnect the remote management port. Root password sealed and held outside IT (suggest R. Maldonado). Time from a trusted source. Without these an administrator could still wipe the disks, and BR-5 asks for "anyone, administrators … |   |   |   |   |   |   |   |
| REPO-NYC01 | No change to the volume. Low-space warning at 25% free (now 10%). |   |   |   |   |   |   |   |
| Configuration backup | Stays nightly 19:30 to REPO-LIC01. After the repository is converted, check that the next one succeeds; if it does not, send it to an account-separated share at Long Island City. |   |   |   |   |   |   |   |
| Traffic rule | No change: 300 Mbps 07:00-19:00 Monday to Friday, 450 Mbps otherwise. |   |   |   |   |   |   |   |
| Encryption | The records do not show whether the copies are encrypted. Leave as is and note the setting. |   |   |   |   |   |   |   |
| Alerts |   |   |   |   |   |   |   |   |
| Item | Setting |   |   |   |   |   |   |   |
| Who | Failures go to the IT Operations mailbox and to the phone of the person on duty, seven days a week and on holidays. P. Henderson to set the roster. |   |   |   |   |   |   |   |
| Failed | Any job that fails after its last retry. |   |   |   |   |   |   |   |
| No new point | Any copy session that ends with "No new restore point to copy". The software reports these as Success. |   |   |   |   |   |   |   |
| Late | No usable point for a Tier 1 server in 60 minutes, or a Tier 2 server in 4 hours. |   |   |   |   |   |   |   |
| Long run | Any run over 30 minutes between 06:00 and 20:00 on a business day. |   |   |   |   |   |   |   |
| Space | REPO-NYC01 under 25% free; REPO-LIC01 at 70% and at 75% used; LIC-DS01 at 70%. |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Daily and weekly schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Eastern time. Each mark is a start. Gray columns are business-day working hours (06:00 to 20:00), when only log backups, replication and Tier 1 and 2 incrementals may run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Minute | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 |
| T1-SQL logs | every 15 | x | x | x | x | x | x | x | x | x | x | x | x | x | x |
| T1-APP | :00 | x | x | x | x | x | x | x | x | x | x | x | x | x | x |
| REP-T1 | :30 | x | x | x | x | x | x | x | x | x | x | x | x | x | x |
| DMS | :15 | x |   | x |   | x |   | x |   | x |   | x |   | x |   |
| T2-CORE | :50 | x |   | x |   | x |   | x |   | x |   | x |   | x |   |
| T3-NIGHT | 20:10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FILE | 21:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T1-SQL image | 22:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LEGACY-TEST | 00:30 | x |   |   |   |   |   |   |   |   |   |   |   |   |   |
| COPY-T3-NIGHT | 01:00 |   | x |   |   |   |   |   |   |   |   |   |   |   |   |
| COPY-FILE | 01:15 |   | x |   |   |   |   |   |   |   |   |   |   |   |   |
| COPY-T1-SQL | 01:30 |   | x |   |   |   |   |   |   |   |   |   |   |   |   |
| COPY-T1-APP | 01:45 |   | x |   |   |   |   |   |   |   |   |   |   |   |   |
| COPY-T2-CORE | 02:00 |   |   | x |   |   |   |   |   |   |   |   |   |   |   |
| COPY-DMS | 03:00 |   |   |   | x |   |   |   |   |   |   |   |   |   |   |
| Config backup | 19:30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blue = Tier 1 and 2 jobs. Light blue = Tier 3 and 4, night only. Orange = copies between repositories and the configuration backup. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One hour, in order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minute | Job |   |   | Expected end |   |   |   |   |   |   |   |   |   |   |   |
| :00 | T1-APP |   |   | about :10 |   |   |   |   |   |   |   |   |   |   |   |
| :15 | DMS (even hours) |   |   | about :28 |   |   |   |   |   |   |   |   |   |   |   |
| :30 | REP-T1 |   |   | about :47 |   |   |   |   |   |   |   |   |   |   |   |
| :50 | T2-CORE (even hours) |   |   | about :04 of the next hour |   |   |   |   |   |   |   |   |   |   |   |
| 1.  No server is in two jobs at the same time. Tier 1 servers and BCDC01 are the only ones with both a backup and a replica; their starts are 20 to 30 minutes apart. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.  Runs that start before 06:00 at 04:15 and 04:50 finish by about 05:05. Tier 3 and 4 jobs are finished by about 00:40. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.  Other fixed work: BCRPT01 rebuild 02:30 nightly; BCSQL01 index rebuild Sunday 14:00. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Setup steps**

| Setup steps, in order |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Do the steps in this order: space first, because no other change is safe at 98% full. Do not start a step until the check for the one before has passed. Save the configuration backup and export the job settings before each step. |   |   |   |   |   |   |   |
| Dates assume approval on July 21 and a start on July 27. Effort is an estimate and stays within two days a week from July 27. If steps 1a to 1c are not done by July 24, do them first on July 27 and expect the later steps to slip by a day. |   |   |   |   |   |   |   |
| Step | When | Who | Do this | Check before going on | If it goes wrong | Days | Done |
| 1a | By Fri Jul 24; otherwise first thing Jul 27 | P. Henderson, with D. Hunt's agreement | LEGACY-TEST: retention to 14 days; weekly synthetic full Sunday; remove the Sunday active full. Run the job once so old points are removed. | REPO-NYC01 falls from about 56 TB to about 37 TB used (66%). At least two weekly chains of LEGACY-TEST remain. | Deleted history cannot be brought back. J. Jimenez confirmed June 11 that it is not needed; file that message with the change. | 0.25 |   |
| 1b | Same day | P. Henderson | Add BCBRD01 to PROD-SQL and BCNRG01 to PROD-APP as a temporary home. Both are then copied to Long Island City the next morning. | Restore point for each after the next night; copies present next day. Log space in BOARDPRTL free. | If VSS fails on BCBRD01, take it crash-consistent and fix the guest login. | 0.25 |   |
| 1c | Same day | P. Henderson | BCDMS01: check that the guest login password (7-day warning June 25) was renewed. Put one managed account on all guest logins. Send alerts to a phone, every day of the week. | Application processing succeeds on BCDMS01, BCWOSQL01. Test alert received on a Saturday. |   | 0.25 |   |
| 2a | Week of Jul 27 | N. Alexander | FILE and DMS: remove the active full; set the weekly synthetic full (FILE Saturday, DMS Sunday). | August 1 and 2: synthetic fulls made with fast clone; run time close to a normal night; free space does not fall by the size of a full. Monday August 3: FILE finished by about 21:20. | Go back to the active full for one week. 38th Street has room once step 1a is done. | 0.25 |   |
| 2b | Week of Jul 27 | N. Alexander | All Tier 1-3 jobs: retention to 35 days; deleted items after 35 days. All jobs: 3 retries. Warning at 25% free. | Settings exported and compared with "Job settings". |   | 0.25 |   |
| 2c | Week of Jul 27 | N. Alexander | PROD-SQL: log handling from "Truncate" to "Back up logs", every 15 minutes, keep 14 days. Takes effect for BCSQL01 at once (and BCBRD01 until it moves). Shrink the BOARDPRTL log file once, after the first log backup. | Log backups every 15 minutes for PMACCT, LOCKBOX, VENDORAP. No other job or SQL agent task backs up these logs. Restore one database to a point in time on an isolated server. | Return to "Truncate logs". Do not leave FULL databases with neither. | 0.5 |   |
| 2d | Week of Jul 27 | N. Alexander | Restore test T-01: BCSQL01, BCAPP01, BCPAY01 by Instant Recovery from REPO-NYC01 on an isolated network. | Time recorded from decision to J. Jimenez's release. Closes the two Tier 1 tests. | Record the failure. It does not stop step 3. | 0.75 |   |
| 3a | Week of Aug 3 | N. Alexander | Restore test T-02: BCDMS01 and BCDMSFS01 together by Instant Recovery. Run it before the rest: the plan for document management depends on it. | Both usable within 8 hours, opened by H. Mendoza's team. Record the speed for opening documents. | Tell D. Hunt at once. Document management would then need more disk at Long Island City (see "Fit checks and quote"). | 0.5 |   |
| 3b | Week of Aug 3 | N. Alexander | After J. Jimenez agrees: delete COPY-LEGACY-TEST and its files at Long Island City. | REPO-LIC01 falls by about 2.6 TB, to about 6 TB used. |   | 0.25 |   |
| 3c | Week of Aug 3 | N. Alexander | Convert REPO-LIC01 to a hardened repository with 14-day immutability (see "Copy jobs and repository"). Follow the vendor guide for our exact build; map the existing copy chains to the jobs. Set the weekly full on every copy job. | Try to delete a new copy from the console and as administrator: both must be refused. Configuration backup succeeds that night. | If a chain cannot be mapped the job makes a new full. All four would bring REPO-LIC01 to about 83% for up to three weeks (see "Space during change"). Convert COPY-FILE last. | 1 |   |
| 3d | Fri Aug 7, 19:00 | N. Alexander | Create COPY-DMS and start the first copy (about 4.7 TB, about 26 hours at the night and weekend rate). | Complete by Sunday August 9. Monday's copy takes under 30 minutes. | Pause at 07:00 Monday if not complete and resume at 19:00. | 0.25 |   |
| 4a | Week of Aug 10 | N. Alexander | Create the tags. Create T2-CORE and move BCWO01, BCWOSQL01, BCBRD01, BCDC01, BCDC02 into it. First run after 20:00. Then set the 2-hour schedule. | Full made overnight (about 1,040 GB read, 2 to 3 hours). Daytime runs under 30 minutes. Old points for moved servers still listed. | Put the server back in its old job; the old chain is still there. | 0.5 |   |
| 4b | Week of Aug 10 | N. Alexander | INFRA becomes T3-NIGHT: take out the two domain controllers (now in T2-CORE); add BCHR01, BCCMP01, BCNRG01, BCRPT01. PROD-APP becomes T1-APP and PROD-SQL becomes T1-SQL. Then set the hourly schedule on T1-APP and the 2-hour schedule on DMS. | Each server is in exactly one backup job. Daytime runs under 30 minutes for three business days. | Set the job back to daily while the long run is looked into. | 0.75 |   |
| 4c | Week of Aug 10 | N. Alexander | Rename and retime the copy jobs; create COPY-T2-CORE. | All six copies finished by about 04:30. |   | 0.25 |   |
| 4d | Week of Aug 10 | N. Alexander | Restore tests T-03 to T-05 (print, directory, shared files). | See "Restore tests". |   | 0.5 |   |
| 5a | Week of Aug 17 | N. Alexander | Create REP-T1 to BCESX-LIC01. First run in the evening, 5.5 to 7 hours (2.1 TB used, about half that sent). Then the hourly schedule. | Hourly points for five servers; runs under 30 minutes on business days; log chain of BCSQL01 unbroken. | If a run passes 30 minutes, take BCSQL01 into its own replication job. | 1 |   |
| 5b | Week of Aug 17 | N. Alexander | Write the failover plan: BCDC01, BCSQL01, BCAPP01, BCAPP02, BCPAY01. Add the ESXi hosts to the backup server by address, so recovery works when vCenter is down. Print the plan and keep a copy at each site. | Plan opened and run as a dry run with vCenter disconnected from the backup server. |   | 0.5 |   |
| 5c | Week of Aug 17 | N. Alexander | Restore test T-06 (work orders). | See "Restore tests". |   | 0.5 |   |
| 5d | Week of Aug 24 | N. Alexander, J. Jimenez | Restore test T-07: failover of all five replicas at Long Island City on an isolated network. | Released by J. Jimenez within 4 hours of the decision. Then fail back without keeping changes. | Instant Recovery (tested in step 2d) is the fallback. | 1 |   |
| 6a | Weeks of Aug 31 and Sep 8 | N. Alexander | Restore tests T-08 to T-11 (board portal, energy, reporting, vCenter and monitoring). | See "Restore tests". |   | 1.5 |   |
| 6b | Week of Sep 14 | N. Alexander, P. Henderson | Rehearse loss of production storage: follow "Recovery sequence" as far as Tier 2 on the isolated network. | Tier 1 under 4 hours, Tier 2 under 8 hours, with several servers running from REPO-NYC01 at once. | Report the measured times to the Committee. | 1.5 |   |
| 6c | Week of Sep 14 | N. Alexander | Weekly check: compare the vCenter server list with backup job membership. Add "backup tag set" to the new-server checklist. | No server without a tag. |   | 0.25 |   |
| 7a | By Fri Sep 25 | D. Hunt, P. Henderson | Evidence for the insurer: repository setting, refused-deletion screens, list of locked copies, root password custody. | 14 days of locked copies for all 21 Tier 1-3 servers. |   | 0.5 |   |
| 7b | Early October, then monthly | P. Henderson | First monthly report against BR-1 to BR-10, for September. | All ten met, or the exception explained. |   | 0.5 |   |
|   |   |   |   |   | Total estimated days | 13.75 |   |

**Sheet: Restore tests**

| Restore test calendar, July 2026 to July 2027 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Due dates are the last whole-server test plus the interval in BRR-2026. Time every test from the decision to release by the owner, and record it against the RTO: the present log marks a test as Pass without comparing the time. |   |   |   |   |   |   |   |   |   |   |
| Test | Application | Tier | Servers | Method | Due by | Planned week of | Next one due | What must be shown | RTO (hours) | Result |
| T-01 | Property accounting; Payment processing | 1 | BCSQL01, BCAPP01, BCPAY01 | Instant Recovery from REPO-NYC01 | 2026-02-18 | 2026-07-27 | 2026-10-27 | Balances and lockbox import checked by J. Jimenez | 4 |   |
| T-02 | Document management | 2 | BCDMS01, BCDMSFS01 | Instant Recovery from REPO-NYC01 | 2026-07-20 | 2026-08-03 | 2027-02-03 | Documents open from the content store, which has never been restored | 8 |   |
| T-03 | Print services | 3 | BCPRT01 | Instant Recovery | 2026-07-22 | 2026-08-10 | 2027-08-10 | Test page | 24 |   |
| T-04 | Directory, DNS and sign-on | 2 | BCDC01 | Instant Recovery, isolated network | 2026-08-10 | 2026-08-10 | 2027-02-10 | Sign-on and DNS on isolated network | 8 |   |
| T-05 | Shared files | 3 | BCFS01 | Instant Recovery | 2026-08-19 | 2026-08-10 | 2027-08-10 | Folder permissions; whole server, not single files | 24 |   |
| T-06 | Work orders and resident service | 2 | BCWO01, BCWOSQL01 | Instant Recovery | 2026-03-16 | 2026-08-17 | 2027-02-17 | Ticket opened and closed by C. Howell's team | 8 |   |
| T-07 | Property accounting; Payment processing | 1 | BCDC01, BCSQL01, BCAPP01, BCAPP02, BCPAY01 | Failover to replica | New method | 2026-08-24 | 2026-11-24 | Under 4 hours; first proof of the new method | 4 |   |
| T-08 | Board portal | 2 | BCBRD01 | Instant Recovery | Never tested | 2026-08-31 | 2027-02-28 | Board package opens | 8 |   |
| T-09 | Energy benchmarking | 3 | BCNRG01 | Instant Recovery | Never tested | 2026-08-31 | 2027-08-31 | Meter data current | 24 |   |
| T-10 | Management reporting | 3 | BCRPT01 | Instant Recovery | Never tested | 2026-09-08 | 2027-09-08 | One report run | 24 |   |
| T-11 | Infrastructure management | 3 | BCVC01, BCMON01 | Instant Recovery straight to an ESXi host | Never tested | 2026-09-08 | 2027-09-08 | Works with vCenter off | 24 |   |
| T-12 | Building staff payroll and timekeeping | 3 | BCHR01 | Instant Recovery | 2026-10-14 | 2026-10-05 | 2027-10-05 | Timesheet opened | 24 |   |
| T-13 | Property accounting; Payment processing | 1 | As T-07 | Failover to replica | 2026-11-24 | 2026-11-16 | 2027-02-16 | Under 4 hours | 4 |   |
| T-14 | Document management | 2 | BCDMS01, BCDMSFS01 | Instant Recovery from REPO-LIC01 (locked copy) | 2027-02-03 | 2027-01-25 | 2027-07-25 | Recovery from the locked copy | 8 |   |
| T-15 | Directory; Work orders | 2 | BCDC02; BCWO01, BCWOSQL01 | Instant Recovery | 2027-02-10 | 2027-02-01 | 2027-08-01 | As T-04 and T-06 | 8 |   |
| T-16 | Property accounting; Payment processing | 1 | As T-07 | Failover to replica | 2027-02-16 | 2027-02-08 | 2027-05-08 | Under 4 hours | 4 |   |
| T-17 | Board portal | 2 | BCBRD01 | Instant Recovery | 2027-02-28 | 2027-02-22 | 2027-08-22 | As T-08 | 8 |   |
| T-18 | Violations and compliance tracking | 3 | BCCMP01 | Instant Recovery | 2027-03-10 | 2027-03-01 | 2028-03-01 | HPD and DOB items open | 24 |   |
| T-19 | Property accounting; Payment processing | 1 | As T-07 | Failover to replica | 2027-05-08 | 2027-05-03 | 2027-08-03 | Under 4 hours | 4 |   |
| T-20 | Remote desktop | 3 | BCRDS02 | Instant Recovery | 2027-06-09 | 2027-05-17 | 2028-05-17 | Session opened | 24 |   |
| T-21 | Document management; Directory; Work orders | 2 | As T-14 and T-15 | Instant Recovery | 2027-07-25 | 2027-07-19 | 2028-01-19 | As above | 8 |   |
| T-22 | Property accounting; Payment processing | 1 | As T-07 | Failover to replica | 2027-08-03 | 2027-07-26 | 2027-10-26 | Under 4 hours | 4 |   |
| T-23 | Print services; Shared files | 3 | BCPRT01; BCFS01 | Instant Recovery | 2027-08-10 | 2027-07-26 | 2028-07-26 | As T-03 and T-05 | 24 |   |
| After T-11 every Tier 1 to 3 application has a test in date. BCCMP01, BCRDS01 and BCHR01 are still in date from earlier tests until their dates above. One of each identical pair is enough. Use BCESX-LIC01 or the New York hosts; Instant Recovery needs no datastore space for the disks. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Recovery sequence**

| If production storage is lost: order of recovery after the changes |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Planning times, one person working in sequence. Power-on is the slower of the two Instant Recoveries in the test log (11 minutes); check times come from the log where the server has been tested, otherwise assumed (yellow). |   |   |   |   |   |   |   |   |   |   |
| Not yet proven: nobody has run this many servers, or one of 4.9 TB, from REPO-NYC01. Steps 2d, 3a, 5d and 6b on "Setup steps" test it. |   |   |   |   |   |   |   |   |   |   |
| Order | Server | Application | Tier | Method | Runs on | Power-on (min) | Checks (min) | Elapsed (hours) | RTO (hours) | Within RTO |
| 1 | BCVC01 | Infrastructure management | 3 | Instant Recovery, straight to a host | New York hosts | 11 | 15 | 0.4333 | 24 | Met |
| 2 | BCDC01 | Directory, DNS and sign-on | 2 | Failover to replica | BCESX-LIC01 | 11 | 20 | 0.95 | 8 | Met |
| 3 | BCSQL01 | Property accounting and receivables | 1 | Failover to replica | BCESX-LIC01 | 11 | 45 | 1.8833 | 4 | Met |
| 4 | BCAPP01 | Property accounting and receivables | 1 | Failover to replica | BCESX-LIC01 | 11 | 15 | 2.3167 | 4 | Met |
| 5 | BCAPP02 | Property accounting and receivables | 1 | Failover to replica | BCESX-LIC01 | 11 | 15 | 2.75 | 4 | Met |
| 6 | BCPAY01 | Payment and lockbox processing | 1 | Failover to replica | BCESX-LIC01 | 11 | 15 | 3.1833 | 4 | Met |
| 7 | BCDC02 | Directory, DNS and sign-on | 2 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 20 | 3.7 | 8 | Met |
| 8 | BCWOSQL01 | Work orders and resident service | 2 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 15 | 4.1333 | 8 | Met |
| 9 | BCWO01 | Work orders and resident service | 2 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 25 | 4.7333 | 8 | Met |
| 10 | BCDMSFS01 | Document management | 2 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 35 | 5.5 | 8 | Met |
| 11 | BCDMS01 | Document management | 2 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 20 | 6.0167 | 8 | Met |
| 12 | BCBRD01 | Board portal | 2 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 20 | 6.5333 | 8 | Met |
| 13 | BCFS01 | Shared files | 3 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 35 | 7.3 | 24 | Met |
| 14 | BCHR01 | Building staff payroll and timekeeping | 3 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 20 | 7.8167 | 24 | Met |
| 15 | BCCMP01 | Violations and compliance tracking | 3 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 15 | 8.25 | 24 | Met |
| 16 | BCNRG01 | Energy benchmarking | 3 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 20 | 8.7667 | 24 | Met |
| 17 | BCRPT01 | Management reporting | 3 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 20 | 9.2833 | 24 | Met |
| 18 | BCRDS01 | Remote desktop | 3 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 10 | 9.6333 | 24 | Met |
| 19 | BCRDS02 | Remote desktop | 3 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 10 | 9.9833 | 24 | Met |
| 20 | BCPRT01 | Print services | 3 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 10 | 10.3333 | 24 | Met |
| 21 | BCMON01 | Infrastructure management | 3 | Instant Recovery from REPO-NYC01 | New York hosts | 11 | 15 | 10.7667 | 24 | Met |
| 1.  BCVC01 is brought up first although it is Tier 3: the backup software reaches the hosts through it. If it will not start, use the hosts by address (step 5b). |   |   |   |   |   |   |   |   |   |   |
| 2.  The three Tier 4 servers wait for replacement storage (5 business days). If it has not arrived by then, they can also run from REPO-NYC01. |   |   |   |   |   |   |   |   |   |   |
| 3.  These servers would run from the backup repository until production storage is replaced. The records show no arrangement for replacing NYC-SAN01. |   |   |   |   |   |   |   |   |   |   |
| 4.  Today, the same loss would mean restoring 16.6 TB (the 22 protected servers) at about 5.6 GB a minute, some 50 hours, with no storage in New York to restore to. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Capacity inputs**

| Capacity model: inputs and space per server |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells can be changed; everything on "Capacity projection" follows. TB = 1,000 GB. Space = one full + increments held, the pattern that matches the jobs already using fast clone. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Retention at 38th Street, Tier 1-3 (days) |   |   |   | 35 |   |   |   |   |   |   |   |   |   |
| Retention at 38th Street, Tier 4 (days) |   |   |   | 14 |   |   |   |   |   |   |   |   |   |
| Retention at Long Island City (days) |   |   |   | 14 |   |   |   |   |   |   |   |   |   |
| Extra days held until a weekly chain can be deleted |   |   |   | 6 |   |   |   |   |   |   |   |   |   |
| Repeat factor, jobs run several times a day |   |   |   | 1.5 |   |   |   |   |   |   |   |   |   |
| SQL log backups kept (days) |   |   |   | 14 |   |   |   |   |   |   |   |   |   |
| Log volume, BCSQL01 (GB a day, not compressed) |   |   |   | 27.1 |   |   |   |   |   |   |   |   |   |
| Measured against modelled space, REPO-LIC01 |   |   |   | 1.0118 |   |   |   |   |   |   |   |   |   |
| Peak day against June 30, REPO-NYC01 now |   |   |   | 1.0508 |   |   |   |   |   |   |   |   |   |
| REPO-NYC01 usable (TB) |   |   |   | 56.4 |   |   |   |   |   |   |   |   |   |
| REPO-LIC01 usable (TB) |   |   |   | 20 |   |   |   |   |   |   |   |   |   |
| Compression, new servers |   |   |   | 0.5 |   |   |   |   |   |   |   |   |   |
| Measured by job, June 30 (configuration export) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job |   | Latest full TB | Increment GB a day | Space held TB | Used GB in job | Change GB a day | Full ÷ used | Increment ÷ change |   |   |   |   |   |
| INFRA |   | 0.34 | 7.5 | 0.44 | 688 | 15.1 | 0.4942 | 0.4967 |   |   |   |   |   |
| PROD-APP |   | 0.78 | 17.1 | 1 | 1568 | 34.5 | 0.4974 | 0.4957 |   |   |   |   |   |
| FILE |   | 2.57 | 37 | 13.76 | 3300 | 43.5 | 0.7788 | 0.8506 |   |   |   |   |   |
| PROD-SQL |   | 1.03 | 25.4 | 1.36 | 2060 | 51.4 | 0.5 | 0.4942 |   |   |   |   |   |
| DMS |   | 4.65 | 40 | 14.37 | 5140 | 46.1 | 0.9047 | 0.8677 |   |   |   |   |   |
| LEGACY-TEST |   | 2.14 | 15.8 | 21.86 | 3890 | 24.5 | 0.5501 | 0.6449 |   |   |   |   |   |
| By server |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Server | New job | Used GB Jun 2026 | Used GB Jun 2025 | Change GB a day | Growth GB a year | Growth % | Full, GB on disk | Increment, GB a day | Held at 38th St now GB | Planned at 38th St GB | Planned at LIC GB | At LIC if legacy copy kept GB | Present job |
| BCSQL01 | T1-SQL | 1640 | 1496 | 42.1 | 144 | 0.0963 | 820 | 20.8043 | 1082.72 | 2052.38 | 1250.66 | 1250.66 | PROD-SQL |
| BCAPP01 | T1-APP | 140 | 131 | 2.6 | 9 | 0.0687 | 69.6429 | 1.2887 | 89.2857 | 148.898 | 96.542 | 96.542 | PROD-APP |
| BCAPP02 | T1-APP | 138 | 130 | 2.4 | 8 | 0.0615 | 68.648 | 1.1896 | 88.0102 | 141.806 | 93.5294 | 93.5294 | PROD-APP |
| BCPAY01 | T1-APP | 95 | 84 | 3.5 | 11 | 0.131 | 47.2577 | 1.7348 | 60.5867 | 153.947 | 82.9198 | 82.9198 | PROD-APP |
| BCWO01 | T2-CORE | 160 | 149 | 3.4 | 11 | 0.0738 | 79.5918 | 1.6852 | 102.041 | 183.233 | 114.632 | 114.632 | PROD-APP |
| BCWOSQL01 | T2-CORE | 420 | 372 | 9.3 | 48 | 0.129 | 210 | 4.5957 | 277.282 | 492.637 | 305.475 | 305.475 | PROD-SQL |
| BCDMS01 | DMS | 240 | 214 | 6 | 26 | 0.1215 | 217.121 | 5.2061 | 670.973 | 537.294 | 325.031 | 325.031 | DMS |
| BCDMSFS01 | DMS | 4900 | 4080 | 40.1 | 820 | 0.201 | 4432.88 | 34.7939 | 13699 | 6572.71 | 5189.24 | 5189.24 | DMS |
| BCBRD01 | T2-CORE | 320 | new | 4.9 | 32.9031 | 0.1028 | 160 | 2.45 | 0 | 310.675 | 211.465 | 211.465 | None |
| BCDC01 | T2-CORE | 70 | 66 | 1.8 | 4 | 0.0606 | 34.593 | 0.894 | 44.7674 | 89.5765 | 53.0926 | 53.0926 | INFRA |
| BCDC02 | T2-CORE | 68 | 65 | 1.7 | 3 | 0.0462 | 33.6047 | 0.8444 | 43.4884 | 85.5335 | 51.0875 | 51.0875 | INFRA |
| BCFS01 | FILE | 3300 | 3085 | 43.5 | 215 | 0.0697 | 2570 | 37 | 13760 | 4087 | 3349.03 | 3349.03 | FILE |
| BCHR01 | T3-NIGHT | 210 | 196 | 3.9 | 14 | 0.0714 | 104.464 | 1.933 | 133.929 | 183.719 | 144.813 | 144.813 | PROD-APP |
| BCCMP01 | T3-NIGHT | 185 | 158 | 3.2 | 27 | 0.1709 | 92.0281 | 1.5861 | 117.985 | 157.058 | 125.209 | 125.209 | PROD-APP |
| BCNRG01 | T3-NIGHT | 260 | new | 2.9 | 26.7338 | 0.1028 | 130 | 1.45 | 0 | 189.45 | 160.875 | 160.875 | None |
| BCRPT01 | T3-NIGHT | 640 | 560 | 15.5 | 80 | 0.1429 | 318.367 | 7.6826 | 408.163 | 633.354 | 477.586 | 477.586 | PROD-APP |
| BCRDS01 | T3-NIGHT | 132 | 121 | 2.8 | 11 | 0.0909 | 65.2326 | 1.3907 | 84.4186 | 122.252 | 94.1444 | 94.1444 | INFRA |
| BCRDS02 | T3-NIGHT | 129 | 119 | 2.8 | 10 | 0.084 | 63.75 | 1.3907 | 82.5 | 120.77 | 92.6444 | 92.6444 | INFRA |
| BCPRT01 | T3-NIGHT | 75 | 72 | 1 | 3 | 0.0417 | 37.064 | 0.4967 | 47.9651 | 57.4282 | 47.552 | 47.552 | INFRA |
| BCVC01 | T3-NIGHT | 96 | 90 | 2.6 | 6 | 0.0667 | 47.4419 | 1.2914 | 61.3953 | 100.389 | 74.1337 | 74.1337 | INFRA |
| BCMON01 | T3-NIGHT | 118 | 101 | 2.4 | 17 | 0.1683 | 58.314 | 1.1921 | 75.4651 | 107.188 | 83.1239 | 83.1239 | INFRA |
| BCLEG01 | LEGACY-TEST | 2900 | 2900 | 0.3 | 0 | 0 | 1595.37 | 0.1935 | 16296.7 | 1599.24 | 0 | 1618.1 | LEGACY-TEST |
| BCTST01 | LEGACY-TEST | 380 | 365 | 2.5 | 15 | 0.0411 | 209.049 | 1.6122 | 2135.42 | 241.294 | 0 | 244.139 | LEGACY-TEST |
| BCTST02 | LEGACY-TEST | 610 | 540 | 21.7 | 70 | 0.1296 | 335.578 | 13.9943 | 3427.92 | 615.464 | 0 | 622.722 | LEGACY-TEST |
| Total |   | 17226 | 15094 | 222.9 | 1611.64 |   | 11800 | 146.7 | 52790 | 18983.3 | 12422.8 | 14907.8 |   |
| Growth of the 22 servers with a year of history |   |   |   |   |   | 0.1028 |   |   |   |   |   |   |   |

**Sheet: Capacity projection**

| Projected use of both repositories, June 2026 to June 2028 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Planned settings in steady state, highest point of the week. Figures for the months before October 2026 show what the planned settings would hold; the changeover itself is on "Space during change". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same GB each year = growth of June 2025 to June 2026 repeated. Compounding = the same percentage each year. Limit 80% (BR-9). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | REPO-NYC01, 38th Street (TB), same GB each year |   |   |   |   |   |   |   |   | REPO-LIC01, Long Island City (TB), same GB each year |   |   |   |   |   |
| Month | T1-SQL | T1-APP | T2-CORE | DMS | T3-NIGHT | FILE | LEGACY-TEST | Total TB | Used % | T1-SQL | T1-APP | T2-CORE | DMS | T3-NIGHT | FILE |
| 2026-06-30 | 2.0524 | 0.4447 | 1.1617 | 7.11 | 1.6716 | 4.087 | 2.456 | 18.9833 | 0.3366 | 1.2507 | 0.273 | 0.7358 | 5.5143 | 1.3001 | 3.349 |
| 2026-07-31 | 2.0674 | 0.4476 | 1.1708 | 7.2065 | 1.6864 | 4.1092 | 2.4627 | 19.1506 | 0.3395 | 1.2598 | 0.2748 | 0.7416 | 5.5896 | 1.3116 | 3.3672 |
| 2026-08-31 | 2.0824 | 0.4506 | 1.1799 | 7.303 | 1.7012 | 4.1314 | 2.4694 | 19.3179 | 0.3425 | 1.269 | 0.2765 | 0.7474 | 5.6649 | 1.323 | 3.3854 |
| 2026-09-30 | 2.0974 | 0.4536 | 1.1891 | 7.3995 | 1.716 | 4.1536 | 2.476 | 19.4852 | 0.3455 | 1.2781 | 0.2783 | 0.7532 | 5.7402 | 1.3345 | 3.4036 |
| 2026-10-31 | 2.1124 | 0.4565 | 1.1982 | 7.496 | 1.7307 | 4.1758 | 2.4827 | 19.6525 | 0.3484 | 1.2873 | 0.2801 | 0.759 | 5.8155 | 1.346 | 3.4218 |
| 2026-11-30 | 2.1275 | 0.4595 | 1.2074 | 7.5926 | 1.7455 | 4.1979 | 2.4894 | 19.8197 | 0.3514 | 1.2964 | 0.2818 | 0.7648 | 5.8908 | 1.3575 | 3.4399 |
| 2026-12-31 | 2.1425 | 0.4625 | 1.2165 | 7.6891 | 1.7603 | 4.2201 | 2.4961 | 19.987 | 0.3544 | 1.3056 | 0.2836 | 0.7707 | 5.9661 | 1.3689 | 3.4581 |
| 2027-01-31 | 2.1575 | 0.4654 | 1.2257 | 7.7856 | 1.7751 | 4.2423 | 2.5028 | 20.1543 | 0.3573 | 1.3147 | 0.2854 | 0.7765 | 6.0414 | 1.3804 | 3.4763 |
| 2027-02-28 | 2.1725 | 0.4684 | 1.2348 | 7.8821 | 1.7899 | 4.2645 | 2.5094 | 20.3216 | 0.3603 | 1.3239 | 0.2871 | 0.7823 | 6.1167 | 1.3919 | 3.4945 |
| 2027-03-31 | 2.1875 | 0.4714 | 1.244 | 7.9786 | 1.8046 | 4.2867 | 2.5161 | 20.4889 | 0.3633 | 1.333 | 0.2889 | 0.7881 | 6.192 | 1.4034 | 3.5127 |
| 2027-04-30 | 2.2025 | 0.4743 | 1.2531 | 8.0751 | 1.8194 | 4.3089 | 2.5228 | 20.6562 | 0.3662 | 1.3422 | 0.2907 | 0.7939 | 6.2673 | 1.4148 | 3.5309 |
| 2027-05-31 | 2.2176 | 0.4773 | 1.2622 | 8.1716 | 1.8342 | 4.3311 | 2.5295 | 20.8235 | 0.3692 | 1.3513 | 0.2925 | 0.7998 | 6.3426 | 1.4263 | 3.549 |
| 2027-06-30 | 2.2326 | 0.4803 | 1.2714 | 8.2681 | 1.849 | 4.3533 | 2.5362 | 20.9908 | 0.3722 | 1.3605 | 0.2942 | 0.8056 | 6.4179 | 1.4378 | 3.5672 |
| 2027-07-31 | 2.2476 | 0.4832 | 1.2805 | 8.3646 | 1.8638 | 4.3755 | 2.5428 | 21.1581 | 0.3751 | 1.3696 | 0.296 | 0.8114 | 6.4932 | 1.4493 | 3.5854 |
| 2027-08-31 | 2.2626 | 0.4862 | 1.2897 | 8.4612 | 1.8786 | 4.3977 | 2.5495 | 21.3254 | 0.3781 | 1.3788 | 0.2978 | 0.8172 | 6.5685 | 1.4607 | 3.6036 |
| 2027-09-30 | 2.2776 | 0.4892 | 1.2988 | 8.5577 | 1.8933 | 4.4198 | 2.5562 | 21.4927 | 0.3811 | 1.3879 | 0.2995 | 0.823 | 6.6438 | 1.4722 | 3.6218 |
| 2027-10-31 | 2.2927 | 0.4921 | 1.308 | 8.6542 | 1.9081 | 4.442 | 2.5629 | 21.66 | 0.384 | 1.3971 | 0.3013 | 0.8288 | 6.7191 | 1.4837 | 3.64 |
| 2027-11-30 | 2.3077 | 0.4951 | 1.3171 | 8.7507 | 1.9229 | 4.4642 | 2.5695 | 21.8272 | 0.387 | 1.4062 | 0.3031 | 0.8347 | 6.7944 | 1.4952 | 3.6581 |
| 2027-12-31 | 2.3227 | 0.4981 | 1.3263 | 8.8472 | 1.9377 | 4.4864 | 2.5762 | 21.9945 | 0.39 | 1.4154 | 0.3048 | 0.8405 | 6.8697 | 1.5066 | 3.6763 |
| 2028-01-31 | 2.3377 | 0.501 | 1.3354 | 8.9437 | 1.9525 | 4.5086 | 2.5829 | 22.1618 | 0.3929 | 1.4245 | 0.3066 | 0.8463 | 6.945 | 1.5181 | 3.6945 |
| 2028-02-29 | 2.3527 | 0.504 | 1.3445 | 9.0402 | 1.9672 | 4.5308 | 2.5896 | 22.3291 | 0.3959 | 1.4337 | 0.3084 | 0.8521 | 7.0203 | 1.5296 | 3.7127 |
| 2028-03-31 | 2.3677 | 0.507 | 1.3537 | 9.1367 | 1.982 | 4.553 | 2.5963 | 22.4964 | 0.3989 | 1.4428 | 0.3101 | 0.8579 | 7.0956 | 1.5411 | 3.7309 |
| 2028-04-30 | 2.3828 | 0.51 | 1.3628 | 9.2332 | 1.9968 | 4.5752 | 2.6029 | 22.6637 | 0.4018 | 1.452 | 0.3119 | 0.8638 | 7.1709 | 1.5525 | 3.7491 |
| 2028-05-31 | 2.3978 | 0.5129 | 1.372 | 9.3297 | 2.0116 | 4.5974 | 2.6096 | 22.831 | 0.4048 | 1.4611 | 0.3137 | 0.8696 | 7.2462 | 1.564 | 3.7672 |
| 2028-06-30 | 2.4128 | 0.5159 | 1.3811 | 9.4263 | 2.0264 | 4.6195 | 2.6163 | 22.9983 | 0.4078 | 1.4703 | 0.3155 | 0.8754 | 7.3215 | 1.5755 | 3.7854 |
| Reading the table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.  38th Street stays under half full through June 2028. No extra disk is needed there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.  Long Island City is the repository to watch: about 77% in June 2028 at the same GB each year, and just over 80% (80.4%) if growth compounds. Review at 70%, about mid-2027, and budget for disk there, not at 38th Street. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.  Keeping a copy of the legacy and test servers at Long Island City would pass 80% in 2027 (last column), so that copy has to go. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.  If nothing is changed, the weekly peak at 38th Street reaches 100% in September 2026 (column U). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stress test, June 2028 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   |   |   |   |   | NYC % | LIC % |   |   |   |   |   |   |   |   |
| Compounding growth, and sub-daily runs store three times the daily change |   |   |   |   |   | 0.5063 | 0.8036 |   |   |   |   |   |   |   |   |
| Same GB each year, plus one fresh full of DMS (change tracking lost) |   |   |   |   |   | 0.5174 | 0.7672 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

… (5 more sheets in the original file: Space during change, Fit checks and quote, June job results, Requirements, June sessions)
