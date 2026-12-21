# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_to\_Wayne\_backup\_plan.docx

[Open the file](output/Memo_to_Wayne_backup_plan.docx) · Word document, 39 KB

**To:** Wayne **From:** Network Support, through Jennifer Ortiz **For:** Thursday 18 June 2026, 08:00

##### What we need from you on Thursday

1.  **Approve \$9,767 for the first year,** all in. The orders must be in by 3 pm on Thursday. Friday is a federal holiday, and one day late makes the tape drive miss its first vault pickup.

2.  **Do not sign the insurance statement as it is worded.** One of its five conditions will not be true until 6 July. An untrue statement can void the cover.

3.  **Take advice on export control.** Copies of Pacheco's drawings have been going to our old backup supplier's cloud, and some may be export controlled. They are deleted on 30 June. We need to know what, if anything, we must tell Pacheco about the past, before Jennifer confirms the rules on drawings on 1 July.

##### Why it cannot wait

The measurement files made in 2026 have no backup. They were moved to a new folder on 10 May, and the old system was never told to look there. It reported success every night. As of this week the only copy is on the lab's file server. The first new copy is planned for Thursday night and costs nothing. The licence server, which the benches need to start, and our email have never been backed up.

##### What we are buying

| **What**                                     | **What it is for**                                                                                 | **First year** |
|----------------------------------------------|----------------------------------------------------------------------------------------------------|----------------|
| Tape drive, 5 tapes, cleaning tape           | Pacheco's drawings may not go in any cloud. They want a weekly copy that is unplugged and off site | \$4,398        |
| Vault in Tracy, weekly pickup                | Holds those tapes. Milpitas is \$264 cheaper, but the same earthquake could reach us both          | \$2,315        |
| Cloud storage in Oregon                      | Holds our calibration records, out of state. Includes one disk by courier for the first load       | \$1,801        |
| Email and Microsoft 365 backup               | The insurer requires it                                                                            | \$1,253        |
| **Total** (limit \$10,000, so \$233 is left) | The backup server and its software are already paid for                                            | **\$9,767**    |

\$233 is a thin margin. The cloud bill is the only part that can grow, and it will show month by month. Year two is about \$5,300, because the drive is bought once. Staff time is not included.

##### What it gets us

| **If this happens**                        | **Today**                                                      | **From July**                                                                                                                                                          |
|--------------------------------------------|----------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A server fails at 3 pm                     | Up to a day of work lost. This year's raw data lost completely | At most about two hours of work lost                                                                                                                                   |
| Someone steals an administrator's password | They may be able to delete every backup                        | They cannot. Copies are locked for 31 days, even against us (Pacheco's drawings for 14)                                                                                |
| The lab's file server dies                 | About a day to copy back what we have, and no 2026 data        | The last 12 months back in about 4 hours. We test this on 23 June                                                                                                      |
| We lose the building                       | The old cloud copy, without 2026                               | Calibration records and main servers are in Oregon, about two days to download once we have bought equipment. Office files and Pacheco's drawings are on tape in Tracy |

##### What we can tell Austin

Most of it is yes, but not a plain yes to everything. Jennifer answers clause by clause on 1 July.

- **Yes:** no more than four hours lost, and a suitable off-site location.

- **Yes, once the tests and deliveries on the run sheet are done by 30 June:** off site within 24 hours, recent records back in 8 hours, records that agree with each other, and all three rules for Pacheco's drawings.

- **Not yet. We ask for more time by Wednesday 24 June:** 30 full days of locked copies (ready 22 July), and getting older records back within five days if we lose the building (ready about 1 August). The rules allow this if we ask in time.

- **We do not know yet:** whether we hold ten years of raw data. The file server starts in 2019. Soo-ah and Susan need to find 2016 to 2018, or confirm we did no Pacheco work then.

Two shipped Pacheco orders should already have been destroyed under the new rule (due 11 April and 7 June). They go on 19 June, and the old system is wiped on 30 June. No extension is possible on the rules about drawings.

##### What we can tell Dennis

Four of the five conditions should be met by 30 June, if the tests pass. The fifth needs 14 days of locked copies of every system. The last of them starts on 22 June, so it is true on 6 July. Nothing we can buy changes that. Jennifer should ask Dennis this week whether the insurer will take the statement on 6 July, or one on 30 June that gives the date. Get the answer in writing. Until the condition is met, plan on cover of \$50,000 and not \$1,000,000.

##### What is still a risk

- We own no spare server or storage. After a fire, the five days Pacheco allows depend on buying equipment in the first two or three.

- Someone has to change a tape every Friday and Monday. Justin needs a stand-in.

- The old system is wiped on 30 June, so anything deleted before 18 June can no longer be brought back. We do it because it holds Pacheco's files.

## Run\_sheet\_Justin\_BKP01.docx

[Open the file](output/Run_sheet_Justin_BKP01.docx) · Word document, 50 KB

**For:** Justin Fox **Questions to:** Jennifer Ortiz **Numbers behind this:** backup plan workbook

Work down the list in order. Tick a step only when its check has passed, and write the time beside it. Steps 2 to 10 cost nothing. If you have this on Wednesday, start them then (the drift run to cancel is still Thursday's); the dates after that stay the same.

##### Five rules

- **A lock cannot be undone, by anyone.** Before the first run of any job, read its folders, keep and lock aloud against the settings table at the back.

- **NAS01 is off limits for heavy reading** outside Friday 20:00 to Saturday 06:00 and Saturday 18:00 to Monday 06:00. If a first copy is still reading at 05:45 on a lab day, stop it.

- **PFC-DATA and FS01-OFFICE never get a cloud copy.** Not for a test either.

- **ArcVault stays on** until step 45 says otherwise. Do not delete anything on it before then.

- **■ means hold.** If the check fails, do not go past it. Use the table "If it goes wrong" and ring Jennifer.

##### Dates that cannot move

| **Date**           | **What**                                                                                                    |
|--------------------|-------------------------------------------------------------------------------------------------------------|
| Thu 18 June, 12:00 | Last time to ask Soo-ah to cancel tonight's drift run                                                       |
| Thu 18 June, 15:00 | Orders in. Friday is a federal holiday, so later than this counts as Monday and the drive comes on the 29th |
| Wed 24 June        | Last day for Jennifer's deviation request to reach Austin                                                   |
| Mon 29 June, 09:00 | Tapes ready for the vault pickup                                                                            |
| Tue 30 June        | ArcVault lease ends. Jobs stop at midnight and its cloud copy is deleted                                    |
| Fri 31 July        | Last day to have the ArcVault unit out of the building                                                      |

#### Thursday 18 June

Two people are waiting on you by noon and by 15:00, so do steps 1 to 3 first.

[TABLE]

#### Friday 19 June (Juneteenth: lab open, front office and suppliers closed)

[TABLE]

#### Saturday 20 and Sunday 21 June (from home)

[TABLE]

#### Monday 22 June

[TABLE]

#### Tuesday 23 June

[TABLE]

#### Wednesday 24 June

[TABLE]

#### Thursday 25 June

[TABLE]

#### Friday 26 June

[TABLE]

#### Saturday 27 and Sunday 28 June

[TABLE]

#### Monday 29 June

[TABLE]

#### Tuesday 30 June: stop ArcVault

[TABLE]

#### July

[TABLE]

#### After ArcVault has gone

| **Date**     | **What**                                                                                           |
|--------------|----------------------------------------------------------------------------------------------------|
| Fri 10 July  | Load W3. From now on this is the normal Friday step                                                |
| Sat 11 July  | First monthly fulls of NAS-WORK, CERTS-NOW and BENCH run by themselves. Check on Monday            |
| Mon 13 July  | W3 goes, **W1 comes back**. Cloud copy on for NAS-ARCH-19B                                         |
| Mon 20 July  | Cloud copy on for NAS-ARCH-20A. Nothing else: Susan has the accreditation visit today and tomorrow |
| Wed 22 July  | 30 days of locked copies. Jennifer tells Austin clause 3.3 is met                                  |
| Mon 27 July  | Cloud copy on for NAS-ARCH-20B                                                                     |
| Mon 3 August | All calibration records are in Oregon. Jennifer tells Austin clause 3.4 is met in full             |

#### Settings table

Cloud copy, where there is one, is always Oregon, keep 84 days, lock 31 days, encrypted. Send alerts for every job.

| **Job**                         | **Folders or machines**                                                                                                                | **Schedule**                                                       | **Keep / lock (days)** | **Cloud copy**                |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|------------------------|-------------------------------|
| **SQL-CAL**                     | CalTrace, CertStore, master, msdb, model                                                                                               | Full Sun 02:00. Differential Wed 21:00. Log every hour at :00      | 31 / 31                | Yes                           |
| **NAS-WORK**                    | NAS01 RawData and RawData2, all. **Exclude** RawData\2019 to 2025 and RawData2\2026\01 to 05, but **keep in** 2023\LT-STAB_GaugeBlocks | Full 2nd Sat 18:15. Every 2 h at :15, even hours. **Limit 8 MB/s** | 31 / 31                | Yes                           |
| **CERTS-NOW**                   | FS01 Certs. **Exclude** 2014 to 2025                                                                                                   | Full 2nd Sat 18:15. Every 2 h at :15, even hours                   | 31 / 31                | Yes                           |
| **BENCH**                       | BENCH-03 and BENCH-07, C:\GageData over SMB                                                                                            | Full 2nd Sat 18:15. Every 2 h at :30, even hours                   | 31 / 31                | From 25 June                  |
| **NAS-ARCH-26**                 | RawData2\2026\01 to 05, plus one month each month                                                                                      | Full once, then never. Mon-Fri 04:45, Sat 00:30                    | 31 / 31                | From 25 June                  |
| **NAS-ARCH-23-25**              | RawData\2023, 2024, 2025. **Exclude** LT-STAB_GaugeBlocks                                                                              | as NAS-ARCH-26                                                     | 31 / 31                | From 25 June                  |
| **NAS-ARCH-21-22**              | RawData\2021, 2022                                                                                                                     | as NAS-ARCH-26                                                     | 31 / 31                | From 25 June                  |
| **NAS-ARCH-20B, 20A, 19B, 19A** | RawData\2020\Q3-Q4; 2020\Q1-Q2; 2019\Q3-Q4; 2019\Q1-Q2                                                                                 | as NAS-ARCH-26                                                     | 31 / 31                | One a week in July, 19A first |
| **CERTS-ARCH**                  | FS01 Certs\2014 to 2025                                                                                                                | Full once, then never. Mon-Fri 05:00, Sat 01:00                    | 31 / 31                | From 25 June                  |
| **VM-CORE**                     | DC01, DC02, APP01, FIN01, LIC01                                                                                                        | Full Sat 23:15. Other days 21:15                                   | 31 / 31                | From 25 June                  |
| **SQL01-IMG**                   | SQL01, whole machine                                                                                                                   | Full 3rd Sun 03:15. Daily 03:15                                    | 31 / 31                | No                            |
| **SRV-OTHER**                   | WSUS01 whole. Windows drives of HV01, HV02, FS01 by agent                                                                              | Full 4th Sun 08:00. Daily 00:15                                    | 31 / 31                | No                            |
| **FS01-OFFICE**                 | FS01 Dept, QMS, Home. **Exclude** Dept\Estimating\PFC RFQ models                                                                       | Full 1st Sat 23:00. Mon-Sat 23:00                                  | 31 / 31                | **No**                        |
| **PFC-DATA**                    | NAS01 Customer_Furnished. FS01 Dept\Estimating\PFC RFQ models                                                                          | Full Fri 20:00. Daily 04:30 except Sat                             | **14 / 14**            | **NEVER**                     |
| **NET-CFG**                     | 3 switches, firewall                                                                                                                   | Full 1st of month. Daily 12:30                                     | 31 / 31                | Yes                           |
| **TAPE-WEEKLY**                 | PFC-DATA, FS01-OFFICE. Pool WEEKLY, encrypted, protect 14 days                                                                         | Fri 23:30. Tape in Friday, out Monday                              |                        | Tracy                         |

#### If it goes wrong

| **What**                                                             | **Do this**                                                                                                                                                                                                                                                                                                    |
|----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A.** Soo-ah cannot cancel Thursday, or BKP01 is not ready by 19:00 | Friday 20:00: NAS-WORK, NAS-ARCH-26, PFC-DATA (8.5 h). Saturday 18:15: NAS-ARCH-23-25, then 21-22. Friday 26 June after PFC-DATA: 20B, 20A, 19B, 19A (6.2 h). Run CAL-1 on Saturday 27 June, after these. FS01 jobs still run on Thursday. Tell Jennifer: 14 days becomes **11 July** and 30 days **27 July**. |
| **B.** A NAS01 first copy runs into lab time                         | Stop it. Run it again on Friday 26 June after PFC-DATA if it needs 8 hours or less, otherwise Saturday 27 June 18:15. Move the 14-day and 30-day dates to match.                                                                                                                                               |
| Tape drive comes Monday 29 June                                      | W1 the same day, CAL-1 overnight. Book the \$55 pickup for Tuesday 30 June. Tell Jennifer.                                                                                                                                                                                                                     |
| A 2-hourly or hourly run fails                                       | Start it by hand straight away. Two missed file runs in a row breaks PFC's 4 hours.                                                                                                                                                                                                                            |
| Oldest item in the cloud queue is over 20 hours                      | Turn off cloud copy for VM-CORE and any NAS-ARCH job first, until the queue clears. Leave SQL-CAL, NAS-WORK, CERTS-NOW and BENCH alone.                                                                                                                                                                        |
| Interferometers drop samples                                         | Stop NAS-WORK, check its limit is still 8 MB/s, and tell Soo-ah. Set it to 5 and try again.                                                                                                                                                                                                                    |
| NAS01 itself fails                                                   | Restore the last 12 months, then SQL if needed, then older years. Put the raw data on BKP01's own drive and share it read-only to the lab. Over the network to a new NAS takes too long for PFC.                                                                                                               |
| BKP01 free space below 15%                                           | Tell Jennifer. At 10% free, no job starts.                                                                                                                                                                                                                                                                     |

#### The normal routine from July

| **When**                                       | **What**                                                                                                                            |
|------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Every morning                                  | Read the alerts. Every job green, oldest cloud item under 24 hours, Mailkeep green                                                  |
| Friday by 16:30                                | Load the next weekly tape (W1, W2, W3 in turn). If Friday is closed, load it Thursday                                               |
| Monday by 09:00                                | Tape out and handed over. Check the one coming back. Holiday Monday: book the \$55 pickup for Tuesday                               |
| First Friday of the month                      | Add last month's folder to NAS-ARCH-26. On Monday, once it shows there, exclude it from NAS-WORK                                    |
| When a PFC order ships, or a quote is declined | Delete its folder within **5 days**, recycle bin and snapshots too. Write it in the log. The box and the tapes then clear by day 27 |
| First week of January                          | Move Certs\2026 to CERTS-ARCH the same way, and start excluding it from CERTS-NOW. Make a new NAS-ARCH-27                           |
| Every quarter                                  | Repeat tests 2 and 4. Compare the folders on NAS01 and FS01 with the job list: a folder nobody added is how 2026 was missed         |

#### Test record

| **System**                      | **First good copy (date, time)** | **Restore tested (date)** | **Result** | **Signed** |
|---------------------------------|----------------------------------|---------------------------|------------|------------|
| SQL01: CalTrace and CertStore   |                                  |                           |            |            |
| APP01                           |                                  |                           |            |            |
| LIC01                           |                                  |                           |            |            |
| DC01                            |                                  |                           |            |            |
| NAS01 raw data                  |                                  |                           |            |            |
| FS01 certificates               |                                  |                           |            |            |
| Integrity Check, June 2026      |                                  |                           |            |            |
| May 2026 timed (minutes)        |                                  |                           |            |            |
| Last first copy: NAS-ARCH-21-22 |                                  |                           |            |            |
| Microsoft 365 (Mailkeep)        |                                  |                           |            |            |

## STCL\_backup\_plan.xlsx

[Open the file](output/STCL_backup_plan.xlsx) · Excel workbook, 67 KB

**Sheet: Start here**

| Santa Teresa Calibration: backup plan, June 2026 |   |   |
|---|---|---|
| Prepared for Jennifer Ortiz. Dates assume the orders go in by 15:00 on Thursday 18 June. |   |   |
| Question | Answer | What is behind it |
| Does it fit on BKP01? | 32.9 TB of 39.6 TB | Worst case in June 2027, after a year of growth. Closed years are copied in full once only. |
| Does it fit down the line? | 45% of the week used | New records are in Oregon in about 10 hours at worst. PFC allows 24. |
| Does it fit the \$10,000? | \$9,767, \$233 left | One tape drive, a vault in Tracy, storage in Oregon, and Microsoft 365 backup. |
| Does it keep clear of the lab? | Yes, after one cancelled run | Soo-ah is asked to cancel the drift run of Thursday 18 June. |
| Can we tell Austin yes on 1 July? | Mostly | Two clauses need a deviation request by Wednesday 24 June. Clause 2.1 has an open question about 2016 to 2018 raw files. See "PFC and insurer". |
| Can Wayne sign for Dennis by 30 June? | Not as worded | Fourteen days of locked copies exist on 6 July. A wrong signature can void the cover. |
| What the logs showed about today's backups |   |   |
| Found | Evidence | What it means |
| 2026 raw data is not backed up | Nightly NAS run fell from about 13 GB to 3 GB after 10 May | 1.4 TB moved to RawData2, which no job reads. ArcVault keeps 35 days, and the last copy that held the old location dropped off on 16 June. It is on NAS01 and nowhere else. ArcVault reported Success throughout. First copy: Thursday night. |
| LIC01 is not backed up | Built 3 March, blank in the job column | The benches will not start without it. |
| Two products share the database logs | CT\_Log hourly and ArcVault every 4 hours, in the same chain | Neither has a full set, so a restore to a point in time would fail once the other's files are gone (48 hours). |
| PFC folders go to ArcVault's cloud | Replica copies everything on the appliance | Not allowed from 1 July, and some of that data may be export controlled. Wayne should get advice before we write to Austin about it. |
| PFC orders past the 30-day limit | PO-44817 shipped 12 March, PO-45102 shipped 8 May | Still on NAS01 and ArcVault. |
| The network admin account opens BKP01 | Console signs in with a Domain Admin account | One stolen password would reach every copy. Fixed first, before any lock is set. |
| Microsoft 365 has no backup | Inventory | 590 GB of mail and files. The insurer counts it. |
| Sheets |   |   |
| Jobs | Every job: contents, times, how long, how long kept, where copies go |   |
| Week | The week on one page |   |
| Fits on the box / Fits down the line | The two sums, with a chart each |   |
| Cost | First year, line by line |   |
| Start-up | First copies, seed disk, first tapes, order dates |   |
| Restore times | PFC 3.4 |   |
| PFC and insurer | Clause by clause, and wording for Austin and Dennis |   |
| Rates and assumptions | Where the speeds come from, and what I assumed |   |

**Sheet: Jobs**

| Every backup job |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sizes in GB, decimal. Blue = typed in from the inventory, logs or share report. Black = worked out. "In between" means changes only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Job | What is in it | Read from | Size now (GB) | Full copy runs | Full takes (h) | In-between copies run | They take | New data, working day (GB) | One full, stored (GB) | Keep (days) | Lock (days) | On BKP01 | Oregon cloud | Tracy vault tape |
| 1 | SQL-CAL | CalTrace and CertStore databases, plus master, msdb, model | SQL01 | 352.4 | Sunday 02:00 | 0.698 | Log every hour on the hour. Differential Wed 21:00 | under 1 min; Wed 8 min | 14 | 118.46 | 31 | 31 | Yes | 84 days | First tape |
| 2 | NAS-WORK | Current month of raw data, gauge block study, and anything new on NAS01 that no other job names | NAS01 | 182.2 | 2nd Saturday 18:15 | 6.3264 | Every 2 hours at quarter past | about 5 min | 13.5 | 176.734 | 31 | 31 | Yes | 84 days | First tape |
| 3 | CERTS-NOW | FS01 Certs, current year | FS01 | 192 | 2nd Saturday 18:15 | 0.5802 | Every 2 hours at quarter past | about 3 min | 3.2 | 152.834 | 31 | 31 | Yes | 84 days | First tape |
| 4 | BENCH | C:\\GageData on BENCH-03 and BENCH-07, read over the network | BENCH-03, BENCH-07 | 100 | 2nd Saturday 18:15 | 0.2778 | Every 2 hours at half past | under 1 min | 0.4 | 100 | 31 | 31 | Yes | 84 days | No |
| 5 | NAS-ARCH-26 | Finished 2026 months. One month is added at the start of each month | NAS01 | 1235.8 | Once, then never | 5.9114 | Mon-Fri 04:45, Sat 00:30 | few min | 0 | 1198.73 | 31 | 31 | Yes | 84 days | First tape |
| 6 | NAS-ARCH-23-25 | Raw data 2023 to 2025, less the gauge block study | NAS01 | 4729 | Once, then never | 22.621 | as above | about 10 min | 0 | 4587.14 | 31 | 31 | Yes | 84 days | First tape |
| 7 | NAS-ARCH-21-22 | Raw data 2021 and 2022 | NAS01 | 1920 | Once, then never | 9.1842 | as above | about 10 min | 0 | 1862.4 | 31 | 31 | Yes | 84 days | First tape |
| 8 | NAS-ARCH-20B | Raw data 2020, quarters 3 and 4 | NAS01 | 343.4 | Once, then never | 1.6426 | as above | 2 min | 0 | 333.098 | 31 | 31 | Yes | 84 days | First tape |
| 9 | NAS-ARCH-20A | Raw data 2020, quarters 1 and 2 | NAS01 | 344.6 | Once, then never | 1.6484 | as above | 2 min | 0 | 334.262 | 31 | 31 | Yes | 84 days | First tape |
| 10 | NAS-ARCH-19B | Raw data 2019, quarters 3 and 4 | NAS01 | 300.9 | Once, then never | 1.4393 | as above | 2 min | 0 | 291.873 | 31 | 31 | Yes | 84 days | First tape |
| 11 | NAS-ARCH-19A | Raw data 2019, quarters 1 and 2 | NAS01 | 303.1 | Once, then never | 1.4499 | as above | 2 min | 0 | 294.007 | 31 | 31 | Yes | 84 days | First tape |
| 12 | CERTS-ARCH | FS01 Certs, 2014 to 2025 | FS01 | 1708 | Once, then never | 5.161 | Mon-Fri 05:00, Sat 01:00 | about 10 min | 0 | 1359.58 | 31 | 31 | Yes | 84 days | First tape |
| 13 | VM-CORE | DC01, DC02, APP01, FIN01, LIC01 | HV01, HV02 | 551 | Saturday 23:15 | 1.3757 | Sun-Fri 21:15 | about 15 min | 9.5 | 275.517 | 31 | 31 | Yes | 84 days | No |
| 14 | SQL01-IMG | SQL01, whole machine | HV01 | 741 | 3rd Sunday 03:15 | 1.8501 | Daily 03:15 | 15-30 min | 22 | 463.164 | 31 | 31 | Yes | No | No |
| 15 | SRV-OTHER | WSUS01; Windows drives of HV01, HV02, FS01 | HV01, HV02, FS01 | 598 | 4th Sunday 08:00 | 1.4931 | Daily 00:15 | about 10 min | 6 | 508.005 | 31 | 31 | Yes | No | No |
| 16 | FS01-OFFICE | FS01 Dept (without PFC RFQ models), QMS, Home | FS01 | 1219 | 1st Saturday 23:00 | 3.6834 | Mon-Sat 23:00 | about 30 min | 10.6 | 970.335 | 31 | 31 | Yes | No | Weekly |
| 17 | PFC-DATA | NAS01 Customer\_Furnished; FS01 Estimating\\PFC RFQ models | NAS01, FS01 | 499 | Friday 20:00 | 2.3869 | Daily 04:30 except Sat | about 2 min | 1.3 | 480.377 | 14 | 14 | Yes | NEVER | Weekly |
| 18 | NET-CFG | Switch and firewall settings, as text | Core and 2 access switches, firewall | 0.1 | 1st of month 12:30 | 0.0003 | Daily 12:30 | 1 min | 0 | 0.1 | 31 | 31 | Yes | 84 days | No |
|   | Total on BKP01 |   |   | 15319.5 |   |   |   |   |   | 13506.6 |   |   |   |   |   |
| Jobs that do not use BKP01, or copy from it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Job | What | Where | Size (GB) | When | Takes (h) | Notes |   |   |   |   |   |   |   |   |
|   | M365 (Mailkeep) | 36 mailboxes, OneDrive, 2 SharePoint sites | Microsoft 365 to Mailkeep's cloud | 590 | Daily, their schedule | n/a | Kept 1 year, cannot be altered. Kestrel 12 cannot do Microsoft 365. |   |   |   |   |   |   |   |   |
|   | TAPE-WEEKLY | Newest chain of PFC-DATA and FS01-OFFICE | BKP01 to LTO-8 | 1514.31 | Friday 23:30. Tape in on Friday, out on Monday before 09:00 | 2.1032 | Three tapes in turn. Protected 14 days, so each is written over after 21 days. |   |   |   |   |   |   |   |   |
|   | TAPE-CAL (once) | All calibration records as at 26 June | BKP01 to LTO-8 | 10954.2 | Friday 26 June 16:15 | 15.2142 | One tape, to Tracy on 29 June. Covers the older records off site until the cloud copy of them is in. Stays at Tracy as an extra copy. |   |   |   |   |   |   |   |   |
| Not backed up, on purpose |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NVR01 camera footage (5.9 TB, excluded by the insurer). NAS01 \_Scratch (1.9 TB, Soo-ah can remake it). Bench PCs that write straight to NAS01. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SQL Agent jobs on SQL01: CT\_Log, CT\_Maint\_Full and CT\_Maint\_Diff are turned off on 19 June, because two products taking logs leaves neither with a full set. CT\_IndexRebuild moves from Sunday 02:00 to Saturday 20:00. CT\_CheckDB stays at Sunday 12:00. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Keep works on a whole chain (one full plus its in-between copies). 31 days means the newest copy in a chain is 31 days old before any of it goes, so nothing is ever deleted early. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Week**

| The normal week, from Monday 6 July |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each narrow column is one hour. Dark = runs every week. Striped = only in the one week of the month shown in the label. |   |   |   |   |   |   |   |   |   |   |
|   | Monday |   |   |   | Tuesday |   |   |   | Wednesday |   |
|   | 00 | 06 | 12 | 18 | 00 | 06 | 12 | 18 | 00 | 06 |
| LAB OPEN |   |   |   |   |   |   |   |   |   |   |
| Drift runs |   |   |   |   |   |   |   |   |   |   |
| SQL-CAL log |   |   |   |   |   |   |   |   |   |   |
| SQL-CAL full / diff |   |   |   |   |   |   |   |   |   |   |
| NAS-WORK |   |   |   |   |   |   |   |   |   |   |
| CERTS-NOW |   |   |   |   |   |   |   |   |   |   |
| BENCH |   |   |   |   |   |   |   |   |   |   |
| PFC-DATA |   |   |   |   |   |   |   |   |   |   |
| NAS-ARCH (7 jobs) |   |   |   |   |   |   |   |   |   |   |
| CERTS-ARCH |   |   |   |   |   |   |   |   |   |   |
| VM-CORE |   |   |   |   |   |   |   |   |   |   |
| SQL01-IMG |   |   |   |   |   |   |   |   |   |   |
| SRV-OTHER |   |   |   |   |   |   |   |   |   |   |
| FS01-OFFICE |   |   |   |   |   |   |   |   |   |   |
| NET-CFG |   |   |   |   |   |   |   |   |   |   |
| TAPE-WEEKLY |   |   |   |   |   |   |   |   |   |   |
| Index rebuild (SQL) |   |   |   |   |   |   |   |   |   |   |
| CT\_CheckDB (SQL) |   |   |   |   |   |   |   |   |   |   |
| Internet line busy |   |   |   |   |   |   |   |   |   |   |
| How it avoids the lab: nothing reads NAS01 faster than 8 MB/s outside Friday 20:00 to Saturday 06:00 and Saturday 18:00 to Monday 06:00, except the 04:30 to 06:00 slot, which ArcVault has used every night since April without trouble and where there is now almost nothing to read. |   |   |   |   |   |   |   |   |   |   |
| Why the order matters: CalTrace writes its row after the raw file is closed. The database log goes at 00 minutes and the files at 15 minutes past, so every row in a restored database has its file. |   |   |   |   |   |   |   |   |   |   |
| While a full runs, the in-between copies of that job wait. Every full is at a time when the lab is closed and no new records are being made. |   |   |   |   |   |   |   |   |   |   |
| Please keep Windows patching of HV01 and HV02 out of Saturday 17:00 to Sunday 14:00. Patching stopped the index rebuild on 24 May. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Fits on the box**

| Does it fit on BKP01? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| BKP01 holds 44.0 TB. Kestrel stops starting jobs when less than 10% is free, so the working limit is 39.6 TB. |   |   |   |   |   |   |   |   |   |   |
| 1. The fullest day in the first year, job by job (worst case, every job at its largest together) |   |   |   |   |   |   |   |   |   |   |
| Job | One full, now (GB) | Added by June 2027 (GB) | One full, June 2027 (GB) | New data per cycle (GB) | Days between fulls | Keep (days) | Finished chains held | Most it uses (GB) | Share of limit | How the growth was worked out |
| SQL-CAL | 118.46 | 0 | 118.46 | 180.9 | 7 | 31 | 5 | 1615.26 | 0.0408 | Databases grow slowly. Cycle = a week of logs, rebuild and differential |
| NAS-WORK | 162.96 | 0 | 162.96 | 401.067 | 28 | 31 | 2 | 1291.01 | 0.0326 | Finished months leave this job, so it does not grow much |
| CERTS-NOW | 152.834 | 430 | 582.834 | 92.16 | 28 | 31 | 2 | 1932.82 | 0.0488 | Largest in December. The year moves to CERTS-ARCH in January |
| BENCH | 100 | 100 | 200 | 10 | 28 | 31 | 2 | 620 | 0.0157 | 0.4 GB a day |
| NAS-ARCH-26 | 1198.73 | 3992.22 | 5190.95 | 0 | never | 31 | 0 | 5190.95 | 0.1311 | One month added each month, stored once |
| NAS-ARCH-23-25 | 4587.14 | 0 | 4587.14 | 0 | never | 31 | 0 | 4587.14 | 0.1158 |   |
| NAS-ARCH-21-22 | 1862.4 | 0 | 1862.4 | 0 | never | 31 | 0 | 1862.4 | 0.047 |   |
| NAS-ARCH-20B | 333.098 | 0 | 333.098 | 0 | never | 31 | 0 | 333.098 | 0.0084 |   |
| NAS-ARCH-20A | 334.262 | 0 | 334.262 | 0 | never | 31 | 0 | 334.262 | 0.0084 |   |
| NAS-ARCH-19B | 291.873 | 0 | 291.873 | 0 | never | 31 | 0 | 291.873 | 0.0074 |   |
| NAS-ARCH-19A | 294.007 | 0 | 294.007 | 0 | never | 31 | 0 | 294.007 | 0.0074 |   |
| CERTS-ARCH | 1359.58 | 680 | 2039.58 | 0 | never | 31 | 0 | 2039.58 | 0.0515 | 2026 certificates added in January |
| VM-CORE | 275.517 | 25 | 300.517 | 51 | 7 | 31 | 5 | 2058.1 | 0.052 |   |
| SQL01-IMG | 463.164 | 0 | 463.164 | 882 | 28 | 31 | 2 | 3153.49 | 0.0796 | From the ArcVault log. Will fall once E:\\SQLBackup is cleared |
| SRV-OTHER | 508.005 | 0 | 508.005 | 168 | 28 | 31 | 2 | 1860.02 | 0.047 |   |
| FS01-OFFICE | 970.335 | 115 | 1085.33 | 226 | 28 | 31 | 2 | 3708 | 0.0936 | 1% a month |
| PFC-DATA | 480.377 | 100 | 580.377 | 7.8 | 7 | 14 | 2 | 1756.73 | 0.0444 | Allows for larger open orders |
| NET-CFG | 0.1 | 0 | 0.1 | 0 | 28 | 31 | 2 | 0.3 | 0 |   |
| Total | 13492.8 | 5442.22 | 18935.1 |   |   |   |   | 32929.1 | 0.8315 |   |
| Working limit (44.0 TB less 10%) |   |   |   |   |   |   |   | 39600 |   |   |
| Room left on the worst day |   |   |   |   |   |   |   | 6670.95 |   |   |
| Same jobs with a weekly full of everything and the same 31 days: would need |   |   |   |   |   |   |   | 81039.7 |   | Six fulls of everything. This is why closed years are copied once only. |
| 2. Day by day: the most used in each month |   |   |   |   |   |   |   |   |   |   |
| Month | Most used (GB) | Limit (GB) |   |   |   |   |   |   |   |   |
| 2026-06-01 | 15900 | 39600 |   |   |   |   |   |   |   |   |
| 2026-07-01 | 22580 | 39600 |   |   |   |   |   |   |   |   |
| 2026-08-01 | 24260 | 39600 |   |   |   |   |   |   |   |   |
| 2026-09-01 | 24320 | 39600 |   |   |   |   |   |   |   |   |
| 2026-10-01 | 25860 | 39600 |   |   |   |   |   |   |   |   |
| 2026-11-01 | 25440 | 39600 |   |   |   |   |   |   |   |   |
| 2026-12-01 | 27070 | 39600 |   |   |   |   |   |   |   |   |
| 2027-01-01 | 27900 | 39600 |   |   |   |   |   |   |   |   |
| 2027-02-01 | 26880 | 39600 |   |   |   |   |   |   |   |   |
| 2027-03-01 | 28180 | 39600 |   |   |   |   |   |   |   |   |
| 2027-04-01 | 28410 | 39600 |   |   |   |   |   |   |   |   |
| 2027-05-01 | 28770 | 39600 |   |   |   |   |   |   |   |   |
| 2027-06-01 | 28880 | 39600 |   |   |   |   |   |   |   |   |
| Adds each day's copies and removes each chain on the day Kestrel would. Typed-in results, same rates as above. The section 1 figure is higher because it stacks every job's worst day. |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Fits down the line**

| Does it fit down the internet line? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The firewall allows backup traffic 20 Mbps from 19:00 to 06:00 and all Sunday, and 5 Mbps at other times. GB per day. |   |   |   |   |   |   |   |   |   |
| 1. A normal week |   |   |   |   |   |   |   |   |   |
| GB | Mon | Tue | Wed | Thu | Fri | Sat | Sun | Week | Note |
| Hours at 20 Mbps | 11 | 11 | 11 | 11 | 11 | 11 | 24 | 90 | 19:00 to 06:00, all day Sunday |
| Hours at 5 Mbps | 13 | 13 | 13 | 13 | 13 | 13 | 0 | 78 |   |
| Room on the line (GB) | 128.25 | 128.25 | 128.25 | 128.25 | 128.25 | 128.25 | 216 | 985.5 | 20 Mbps = 9 GB an hour, 5 Mbps = 2.25 |
| SQL-CAL logs | 14 | 14 | 14 | 14 | 14 | 5.7 | 0.8 | 76.5 | Sent whole every time |
| SQL-CAL index rebuild logs | 0 | 0 | 0 | 0 | 0 | 84 | 0 | 84 | Saturday night |
| SQL-CAL full or differential | 0 | 0 | 20.4 | 0 | 0 | 0 | 118.46 | 138.86 |   |
| NAS-WORK | 13.5 | 13.5 | 13.5 | 13.5 | 13.5 | 7.8 | 0 | 75.3 | Stored sizes from the ArcVault log before 10 May |
| CERTS-NOW | 3.2 | 3.2 | 3.2 | 3.2 | 3.2 | 2 | 0 | 18 |   |
| BENCH | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.2 | 0 | 2.2 |   |
| VM-CORE | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 0 | 3.5 | 51 | A later full sends only what changed |
| To send (GB) | 40.6 | 40.6 | 61 | 40.6 | 40.6 | 99.7 | 122.76 | 445.86 |   |
| Room used | 0.3166 | 0.3166 | 0.4756 | 0.3166 | 0.3166 | 0.7774 | 0.5683 | 0.4524 | Never over 100% on any day |
| Longest wait to reach Oregon (h) | 1.4 | 1.4 | 2.9 | 1.4 | 1.9 | 7.9 | - |   | PFC 3.2 allows 24. Add up to 2 hours for the wait until the next copy runs. Worked out quarter hour by quarter hour |
| Same, line 15% slower (h) | 1.9 | 1.9 | 3.4 | 1.9 | 2.9 | 9.7 | - |   | Saturday is the rebuild and the Sunday full. The line is clear by Sunday night |
| 2. The first six weeks: how much is waiting to go up at 06:00 |   |   |   |   |   |   |   |   |   |
| Day | Waiting (GB) | Same, 15% slower | Longest wait (h) | Same, 15% slower | What is happening |   |   |   |   |
| 2026-06-20 | 461 | 481 | 110.9 | 140.9 | First copies of the databases, June raw data and 2026 certificates go up. ArcVault still using the line. |   |   |   |   |
| 2026-06-21 | 389 | 429 | - | - | No rebuild and no SQL full this weekend, to let the line catch up. |   |   |   |   |
| 2026-06-22 | 219 | 291 | 65.4 | 102.2 |   |   |   |   |   |
| 2026-06-23 | 162 | 253 | 52.2 | 93.2 |   |   |   |   |   |
| 2026-06-24 | 105 | 215 | 33.9 | 73.9 |   |   |   |   |   |
| 2026-06-25 | 69 | 198 | 20.4 | 52.7 |   |   |   |   |   |
| 2026-06-26 | 38 | 170 | 4.2 | 39.7 | Seed disk leaves. Line has nearly caught up. |   |   |   |   |
| 2026-06-27 | 38 | 143 | 10.4 | 21.9 |   |   |   |   |   |
| 2026-06-28 | 172 | 296 | - | - | First rebuild and Sunday full. |   |   |   |   |
| 2026-06-29 | 38 | 162 | 3.7 | 52.9 | ArcVault cloud replica turned off after the vault pickup. |   |   |   |   |
| 2026-06-30 | 0 | 91 | 1.4 | 33.7 |   |   |   |   |   |
| 2026-07-01 | 0 | 20 | 2.9 | 19.7 | Rev D starts. New records well inside 24 hours. |   |   |   |   |
| 2026-07-02 | 0 | 0 | 1.4 | 1.9 |   |   |   |   |   |
| 2026-07-06 | 0 | 0 | 3.9 | 5.2 |   |   |   |   |   |
| 2026-07-07 | 207 | 226 | 3.9 | 5.2 | Seed disk loaded at Bayline. NAS-ARCH-19A going up. |   |   |   |   |
| 2026-07-10 | 0 | 35 | 1.9 | 5.9 |   |   |   |   |   |
| 2026-07-14 | 205 | 224 | 3.9 | 5.2 | 19B going up. |   |   |   |   |
| 2026-07-21 | 247 | 266 | 3.9 | 5.2 | 20A going up. |   |   |   |   |
| 2026-07-28 | 246 | 265 | 3.9 | 5.2 | 20B going up. |   |   |   |   |
| 2026-08-01 | 0 | 4 | 7.9 | 9.7 | All calibration records are in Oregon. |   |   |   |   |
| New records wait more than a day until 24 June, or until 30 June if the line runs 15% slow. Rev D starts on 1 July, so both are in time. A later start than 18 June might not be. |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Cost**

| First-year cost against the \$10,000 limit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Prices from Justin's quote sheet. All include tax and freight and are good to 30 June 2026. |   |   |   |   |   |   |   |
| What | Supplier and quote | Quantity | Price | First year | Why |   |   |
| LTO-8 tape drive, card and cable | Calaveras Q-71180 | 1 | 3980 | 3980 | The only way to meet PFC 4.2: a weekly copy that is off-line and off site, and not in a cloud |   |   |
| LTO-8 tapes | Calaveras Q-71180 | 5 | 72 | 360 | 3 weekly tapes in turn, 1 for the calibration records, 1 spare. The 20 LTO-6 tapes in the cabinet do not work in this drive |   |   |
| Cleaning tape | Calaveras Q-71180 | 1 | 58 | 58 |   |   |   |
| Weekly pickup, Tracy vault | Two Rivers TV-0626-14 | 12 | 170 | 2040 | 12-month term. Tracy, not Milpitas: Milpitas is next door and one earthquake could take both (PFC 3.6) |   |   |
| Extra pickups in holiday weeks | Two Rivers TV-0626-14 | 5 | 55 | 275 | No Monday pickup on 7 Sept, 12 Oct, 18 Jan, 15 Feb, 31 May |   |   |
| Microsoft 365 backup, 36 users | Mailkeep MB-3307 | 432 | 2.9 | 1252.8 | 12-month term. The insurer counts hosted email as a business system |   |   |
| Seed disk, one trip | Bayline BL-20931 | 1 | 395 | 395 | Sending 9 TB up our line would take about four months |   |   |
| Cloud storage, Oregon | Bayline BL-20931 |   |   | 1405.77 | From the table below. Grows month by month |   |   |
| Total, first year |   |   |   | 9766.57 |   |   |   |
| Wayne's limit |   |   |   | 10000 |   |   |   |
| Left over |   |   |   | 233.434 | Thin. If cloud data grows faster than planned it shows on the monthly bill in time to act |   |   |
| Year two, roughly |   |   |   | 5276.16 | No drive, tapes or seed disk. Vault, Mailkeep, and cloud at the month-12 rate, before more growth |   |   |
| Cloud storage, month by month (average TB held) |   |   |   |   |   |   |   |
| Month | Archive, certificates, servers sent on the seed disk | 2019 and 2020 raw data | New raw data and certificates | Databases (billed at least 90 days) | Server changes | Total TB | Cost |
| 2026-06-19 | 3.7533 | 0.0627 | 0.5645 | 0.6415 | 0.1168 | 5.1388 | 35.7146 |
| 2026-07-19 | 9.3834 | 0.9399 | 0.9486 | 1.9245 | 0.3504 | 13.5467 | 94.1496 |
| 2026-08-19 | 9.3834 | 1.2532 | 1.3415 | 3.2074 | 0.5839 | 15.7695 | 109.598 |
| 2026-09-19 | 9.3834 | 1.2532 | 1.7435 | 3.8489 | 0.6774 | 16.9064 | 117.499 |
| 2026-10-19 | 9.3834 | 1.2532 | 2.1549 | 3.8489 | 0.6774 | 17.3177 | 120.358 |
| 2026-11-19 | 9.3834 | 1.2532 | 2.5759 | 3.8489 | 0.6774 | 17.7387 | 123.284 |
| 2026-12-19 | 9.3834 | 1.2532 | 3.0068 | 3.8489 | 0.6774 | 18.1697 | 126.279 |
| 2027-01-19 | 9.3834 | 1.2532 | 3.4479 | 3.8489 | 0.6774 | 18.6108 | 129.345 |
| 2027-02-19 | 9.3834 | 1.2532 | 3.8996 | 3.8489 | 0.6774 | 19.0625 | 132.484 |
| 2027-03-19 | 9.3834 | 1.2532 | 4.3622 | 3.8489 | 0.6774 | 19.525 | 135.699 |
| 2027-04-19 | 9.3834 | 1.2532 | 4.8359 | 3.8489 | 0.6774 | 19.9987 | 138.991 |
| 2027-05-19 | 9.3834 | 1.2532 | 5.3211 | 3.8489 | 0.6774 | 20.484 | 142.364 |
| Total |   |   |   |   |   |   | 1405.77 |
| Bayline charges \$6.95 per TB per month and bills every object for at least 90 days. Database copies are sent whole each time, so about 300 GB a week is held for 90 days: 3.8 TB. That is why the cloud keeps 84 days. It costs the same as 31. |   |   |   |   |   |   |   |
| Quotes not used |   |   |   |   |   |   |   |
| Quote | Price |   |   |   | Why not |   |   |
| NorthRim, Montreal | \$2.40 / TB / month |   |   |   | Not in the United States (PFC 3.6), and 12 to 48 hours before a restore even starts |   |   |
| Two Rivers, Milpitas vault | \$148 / month |   |   |   | Saves \$264 a year. Too close to us for the calibration records |   |   |
| SouthGate 200 Mbps fiber | \$4,848 in year one |   |   |   | Over the limit, not installed before August, and the present line is enough |   |   |
| 12-bay disk shelf | \$5,850 |   |   |   | Over the limit, three weeks away, and BKP01 already has room |   |   |
| 20 LTO-6 tapes in the cabinet | free |   |   |   | Kestrel writes to LTO-7 and later, and an LTO-8 drive does not take LTO-6 |   |   |

**Sheet: Start-up**

| Getting from empty to running, 18 June to 1 August |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| First full copies, when they can run, and what goes on the seed disk and the first tapes. |   |   |   |   |   |   |   |   |   |
| 1. First full copies |   |   |   |   |   |   |   |   |   |
| Job | Window | GB to read | MB/s | Hours | Starts | Ends | Window closes | Spare (h) | Note |
| NAS-WORK | Thu 18 June, drift run cancelled | 218 | 58.0705 | 1.0428 | 2026-06-18 19:15 | 2026-06-18 20:17 | 2026-06-19 06:00 | 9.7072 | 182 GB on 14 June plus four days. No speed limit on this one run. Raw data from 2026 has had no backup since 10 May, so it goes first |
| NAS-ARCH-26 | follows NAS-WORK | 1235.8 | 58.0705 | 5.9114 | 2026-06-18 20:17 | 2026-06-19 02:12 | 2026-06-19 06:00 | 3.7958 | January to May 2026 |
| CERTS-ARCH | Thu 18 June evening | 1708 | 91.9285 | 5.161 | 2026-06-18 19:15 | 2026-06-19 00:24 | 2026-06-19 06:00 | 5.589 | FS01 has no quiet-time rule |
| CERTS-NOW | follows CERTS-ARCH | 205 | 91.9285 | 0.6194 | 2026-06-19 00:24 | 2026-06-19 01:01 | 2026-06-19 06:00 | 4.9695 |   |
| SQL-CAL | Fri 19 June noon | 352.4 | n/a | 0.698 | 2026-06-19 12:10 | 2026-06-19 12:51 | 2026-06-19 16:30 | 3.6353 | Front office closed, Justin on site |
| PFC-DATA | Fri 19 June, quiet time | 325 | 58.0705 | 1.5546 | 2026-06-19 20:00 | 2026-06-19 21:33 | 2026-06-20 06:00 | 8.4454 | 499 GB less 174 GB of shipped orders deleted first |
| NAS-ARCH-20B | follows PFC-DATA | 343.4 | 58.0705 | 1.6426 | 2026-06-19 21:33 | 2026-06-19 23:11 | 2026-06-20 06:00 | 6.8027 |   |
| NAS-ARCH-20A | follows | 344.6 | 58.0705 | 1.6484 | 2026-06-19 23:11 | 2026-06-20 00:50 | 2026-06-20 06:00 | 5.1544 |   |
| NAS-ARCH-19B | follows | 300.9 | 58.0705 | 1.4393 | 2026-06-20 00:50 | 2026-06-20 02:17 | 2026-06-20 06:00 | 3.715 |   |
| NAS-ARCH-19A | follows | 303.1 | 58.0705 | 1.4499 | 2026-06-20 02:17 | 2026-06-20 03:44 | 2026-06-20 06:00 | 2.2651 |   |
| VM-CORE | Fri 19 June evening | 551 | 111.254 | 1.3757 | 2026-06-19 19:15 | 2026-06-19 20:37 | 2026-06-20 06:00 | 9.3743 |   |
| FS01-OFFICE | Fri 19 June evening | 1219 | 91.9285 | 3.6834 | 2026-06-19 19:15 | 2026-06-19 22:56 | 2026-06-20 06:00 | 7.0666 |   |
| NAS-ARCH-23-25 | Sat 20 June, quiet time | 4729 | 58.0705 | 22.621 | 2026-06-20 18:15 | 2026-06-21 16:52 | 2026-06-22 06:00 | 13.129 | All the closed years together need 38 h and the longest quiet time is 36 h. That is why they are split |
| NAS-ARCH-21-22 | follows | 1920 | 58.0705 | 9.1842 | 2026-06-21 16:52 | 2026-06-22 02:03 | 2026-06-22 06:00 | 3.9448 | Last one to finish. The 14-day and 30-day counts start here |
| SQL01-IMG | Sun 21 June | 741 | 111.254 | 1.8501 | 2026-06-21 03:15 | 2026-06-21 05:06 | 2026-06-22 06:00 | 24.8999 |   |
| SRV-OTHER | Sun 21 June | 598 | 111.254 | 1.4931 | 2026-06-21 08:00 | 2026-06-21 09:29 | 2026-06-22 06:00 | 20.5069 |   |
| 2. What goes where first |   |   |   |   |   |   |   |   |   |
| Job |   | Seed disk to Oregon (GB) | First tape to Tracy (GB) | Up the line (GB) | When it goes up the line |   |   |   |   |
| NAS-ARCH-26 |   | 1198.73 | 1198.73 | - |   |   |   |   |   |
| NAS-ARCH-23-25 |   | 4587.14 | 4587.14 | - |   |   |   |   |   |
| NAS-ARCH-21-22 |   | 1862.4 | 1862.4 | - |   |   |   |   |   |
| NAS-ARCH-20B |   | - | 333.098 | 333.098 | from Mon 27 July |   |   |   |   |
| NAS-ARCH-20A |   | - | 334.262 | 334.262 | from Mon 20 July |   |   |   |   |
| NAS-ARCH-19B |   | - | 291.873 | 291.873 | from Mon 13 July |   |   |   |   |
| NAS-ARCH-19A |   | - | 294.007 | 294.007 | from Mon 6 July |   |   |   |   |
| CERTS-ARCH |   | 1359.58 | 1359.58 | - |   |   |   |   |   |
| VM-CORE |   | 275.517 | - | - |   |   |   |   |   |
| BENCH |   | 100 | - | - |   |   |   |   |   |
| CERTS-NOW |   | - | 163.182 | 163.182 | from Fri 19 June |   |   |   |   |
| NAS-WORK |   | - | 311.46 | 211.46 | from Fri 19 June |   |   |   |   |
| SQL-CAL |   | - | 218.46 | 118.46 | from Fri 19 June |   |   |   |   |
| Total |   | 9383.36 | 10954.2 | 1746.34 |   |   |   |   |   |
| Room |   | 10000 | 12000 |   |   |   |   |   |   |
| Hours to write |   | 17.3766 | 15.2142 |   |   |   |   |   |   |
| The first tape allows 100 GB each for changes to NAS-WORK and SQL-CAL up to 26 June. If the seed disk shows less than 9.4 TB free, leave VM-CORE and BENCH off it and send them up the line on the next two weekdays. |   |   |   |   |   |   |   |   |   |
| 3. Orders, if placed by 15:00 on Thursday 18 June |   |   |   |   |   |   |   |   |   |
| What | Rule in the quote |   |   |   | Arrives or starts | If ordered Friday or later |   |   |   |
| Tape drive and tapes | 5th business day. Closed on federal holidays (Fri 19 June) |   |   |   | Fri 26 June | Mon 29 June. Misses that morning's pickup; needs the \$55 extra pickup on Tue 30 June |   |   |   |
| Two Rivers, Tracy | Opens 3 business days after signature |   |   |   | Wed 24 June | Thu 25 June. First Monday pickup is still 29 June |   |   |   |
| Bayline seed disk | Arrives 4th business day. In the bucket 5 business days after they get it back |   |   |   | Thu 25 June. Loaded Tue 7 July | Fri 26 June. Loaded about Wed 8 July |   |   |   |
| Bayline storage, Mailkeep | Same day |   |   |   | Thu 18 or Fri 19 June | One day later each day |   |   |   |

**Sheet: Restore times**

| How long to get the records back? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PFC 3.4: records from the last 12 months in 8 hours, after equipment failure. Everything else in 5 business days. |   |   |   |   |   |   |
| 1. Raw data from the last 12 months, if NAS01 fails |   |   |   |   |   |   |
| On the 1st of | New raw data that month (GB) | Last 12 months (GB) | Over the network to a new NAS (h) | Onto BKP01 itself (h) | Inside 8 hours? | What it means |
| 2026-07-01 | 298.7 | 2633.8 | 7.3161 | 3.6581 | Yes, both ways | The network way leaves about 40 minutes for everything else. That is too thin to promise. |
| 2026-08-01 | 307.661 | 2758.8 | 7.6633 | 3.8317 | Yes, both ways |   |
| 2026-09-01 | 316.891 | 2892.76 | 8.0354 | 4.0177 | Only on BKP01 | From about 1 September the network way is over 8 hours. |
| 2026-10-01 | 326.398 | 3036.05 | 8.4335 | 4.2167 | Only on BKP01 | So the plan is to restore the last 12 months onto BKP01's own disks and share them from there. It also gets round having no spare NAS. Tested 23 June: May 2026 (282 GB) must copy in 40 minutes or less. |
| 2026-11-01 | 336.19 | 3179.45 | 8.8318 | 4.4159 | Only on BKP01 |   |
| 2026-12-01 | 346.275 | 3332.64 | 9.2573 | 4.6287 | Only on BKP01 |   |
| 2027-01-01 | 356.663 | 3495.91 | 9.7109 | 4.8554 | Only on BKP01 |   |
| 2027-02-01 | 367.363 | 3623.18 | 10.0644 | 5.0322 | Only on BKP01 |   |
| 2027-03-01 | 378.384 | 3756.74 | 10.4354 | 5.2177 | Only on BKP01 |   |
| 2027-04-01 | 389.736 | 3892.03 | 10.8112 | 5.4056 | Only on BKP01 |   |
| 2027-05-01 | 401.428 | 4033.86 | 11.2052 | 5.6026 | Only on BKP01 |   |
| 2027-06-01 | 413.471 | 4153.69 | 11.538 | 5.769 | Only on BKP01 |   |
| The gauge block study (38 GB) is added to every month. The other parts run at the same time, because they go to different servers: databases about 1.5 h including replaying logs, certificates about 1 h. If HV01 fails, its four servers (1.1 TB) go onto HV02 in about 3 hours, provided HV02 has the … |   |   |   |   |   |   |
| Raw data per month used above (blue = from the share report, quarters split evenly; black = forecast, 3% more each month) |   |   |   |   |   |   |
| Month | GB |   |   |   |   |   |
| 2025-07-01 | 173.7 |   |   |   |   |   |
| 2025-08-01 | 173.7 |   |   |   |   |   |
| 2025-09-01 | 173.6 |   |   |   |   |   |
| 2025-10-01 | 183 |   |   |   |   |   |
| 2025-11-01 | 183 |   |   |   |   |   |
| 2025-12-01 | 183 |   |   |   |   |   |
| 2026-01-01 | 229.4 |   |   |   |   |   |
| 2026-02-01 | 233.8 |   |   |   |   |   |
| 2026-03-01 | 243.1 |   |   |   |   |   |
| 2026-04-01 | 247.9 |   |   |   |   |   |
| 2026-05-01 | 281.6 |   |   |   |   |   |
| 2026-06-01 | 290 |   |   |   |   |   |
| 2026-07-01 | 298.7 |   |   |   |   |   |
| 2026-08-01 | 307.661 |   |   |   |   |   |
| 2026-09-01 | 316.891 |   |   |   |   |   |
| 2026-10-01 | 326.398 |   |   |   |   |   |
| 2026-11-01 | 336.19 |   |   |   |   |   |
| 2026-12-01 | 346.275 |   |   |   |   |   |
| 2027-01-01 | 356.663 |   |   |   |   |   |
| 2027-02-01 | 367.363 |   |   |   |   |   |
| 2027-03-01 | 378.384 |   |   |   |   |   |
| 2027-04-01 | 389.736 |   |   |   |   |   |
| 2027-05-01 | 401.428 |   |   |   |   |   |
| 2027-06-01 | 413.471 |   |   |   |   |   |
| 2. If the building is lost: calibration records and main servers from Oregon |   |   |   |   |   |   |
| What | GB stored | Hours to download |   |   |   | Note |
| Closed raw data, 2019 to May 2026 | 8901.51 | 32.9685 |   |   |   | 2019 and 2020 are in Oregon by about 1 August, the rest by 7 July |
| Certificates | 1512.42 | 5.6015 |   |   |   |   |
| Databases: one full and a week of changes | 214.86 | 0.7958 |   |   |   |   |
| Current raw data and benches | 276.734 | 1.0249 |   |   |   |   |
| Servers (VM-CORE) | 275.517 | 1.0204 |   |   |   |   |
| Total | 11181 | 41.4112 |   |   |   | About two days at full speed. The other three days are for getting replacement storage and a line as fast as ours. Office files and PFC data come from the Tracy tape and need a new LTO-8 drive. |

**Sheet: PFC and insurer**

| What we can and cannot confirm on 1 July |   |   |   |   |
|---|---|---|---|---|
| Read with PFC-QS-114 Rev D and endorsement SH-CY-2206. "Yes if" means do not send until the check in the last column has passed. |   |   |   |   |
| Clause | What it asks | On 1 July | Where we stand | Check before saying it |
| 2.1 | Keep calibration records 10 years | Not yet known | Certificates on FS01 go back to 2014. Raw files on NAS01 start in January 2019. Ten years back is July 2016, so raw files for mid-2016 to 2018 are missing from the inventory. No deviation is possible on this clause. | Soo-ah and Susan: where are the 2016 to 2018 raw files, or did we do PFC work then? By 26 June |
| 3.1 | Lose no more than 4 hours, even to a malicious act | Yes | Databases every hour, raw files, certificates and benches every 2 hours. Locked copies cannot be deleted, and the network admin account no longer opens BKP01. | Lock and sign-in checks of 18 June. Restore test of 25 June |
| 3.2 | Off site within 24 hours | Yes if | New records reach Oregon in about 10 hours at worst. Older records are at Tracy on tape from 29 June and in Oregon from 7 July (2019 and 2020 by about 1 August). | Two Rivers receipt of 29 June. Cloud queue under 24 hours on 30 June |
| 3.3 | Return to any backup of the last 30 days; nobody can alter or delete it | No. Deviation | The lock is on from the first copy, but the first 30 days are only complete on 22 July. Copies from before 18 June are on ArcVault, which was never locked. | Ask for a deviation by 24 June, to 31 July |
| 3.4 | Last 12 months back in 8 hours after equipment failure | Yes if | About 4 hours onto BKP01's own disks. Over the network to a new NAS it would be 7.3 hours now and over 8 from September, so do not plan on that. | Timed test of 23 June: 282 GB in 40 minutes or less |
| 3.4 | Older records, or all records after losing the site, in 5 business days | No. Deviation | Records from June on: yes, from Oregon. Older: not from the cloud until 7 July, and 2019 and 2020 until about 1 August. Until then we would need to buy another tape drive first. | Ask for a deviation by 24 June, to 14 August. Wayne should know we own no spare hardware |
| 3.5 | Certificate, database and raw files agree | Yes if | The database is copied 15 minutes before the files, so every row has its file. CalTrace's Integrity Check screen proves it. | Integrity Check on the test restore of 25 June shows no missing or wrong files |
| 3.6 | Off site in the US, controlled access, not the same regional event | Yes | Oregon. Tracy is the bridge for older records in July, about 40 miles inland. Tell Austin both places by name. | None |
| 4.1 | PFC drawings and models in no third-party cloud | Yes if | Not true today: ArcVault's cloud replica has been taking PFC folders. It is deleted at the end of 30 June. The new plan keeps PFC data out of every cloud. | Vendor's deletion certificate. Search of OneDrive, SharePoint and shared folders finds nothing, or it is cleared |
| 4.2 | Daily, encrypted, weekly copy off-line and off site | Yes if | Daily on BKP01 (encrypted disks). Weekly encrypted tape to Tracy, first on 29 June. | Two Rivers receipt of 29 June |
| 4.3 | Destroyed within 30 days of shipping or of a declined quote, backups too | Yes if | Two orders are already past it: PO-44817 (due 11 April) and PO-45102 (due 7 June). PO-45390 is due 5 July. All three are also on ArcVault. New rule: delete within 5 days of shipping, and the last copy is gone by day 27. | Folders deleted 19 June, declined quotes too. ArcVault wiped 30 June. No deviation is possible |
| Insurer: the five conditions (Dennis, statement due 30 June) |   |   |   |   |
| Condition | What it asks | On 30 June | Where we stand | Check before signing |
| B.1 | Every server, database, business data and hosted email, every working day | Yes | All in the Jobs sheet, including LIC01, WSUS01 and the two hosts, and Microsoft 365 through Mailkeep. | All jobs green for a week by 29 June |
| B.2 | 14 days of locked or off-line restore points for each | No. From 6 July | The last system gets its first locked copy early on Monday 22 June. Fourteen days later is Monday 6 July. Nothing we can buy changes that. | Kestrel and Mailkeep show 14 days for every system |
| B.3 | A network admin account gives no control of backups; second factor | Yes if | BKP01 comes out of the domain on 18 June. Today its console signs in with a Domain Admin account, so today the answer is no. | Domain admin sign-in refused. One-time codes on for Kestrel, Bayline and Mailkeep |
| B.4 | Off-site copies encrypted, keys kept elsewhere | Yes if | Kestrel encrypts cloud and tape. Passphrases in two sealed envelopes, neither with the tapes nor on BKP01. | Envelopes signed for. Mailkeep confirms encryption in writing |
| B.5 | Each critical system restored from the new system, result kept | Yes if | SQL01, APP01, LIC01, DC01, NAS01 raw data and FS01 certificates are tested 23 to 25 June. | Signed test sheet with Jennifer by 29 June |
| Words you can use: deviation request to Austin. Must reach him by Wednesday 24 June (five business days before 1 July) |   |   |   |   |
| Austin, under clause 5.1 of PFC-QS-114 Rev D we ask for a time-limited deviation on three points. We are replacing our backup system this month. |   |   |   |   |
| Clause 3.3. Gap: our new backups are locked against change and deletion from the first copy, but the first copies date from 18 to 22 June, so a full 30 days is not available on 1 July. Interim protection: every copy made since then is locked. Met by 31 July 2026. |   |   |   |   |
| Clause 3.4, second sentence. Gap: after loss of our site, records from before June 2026 cannot be restored from our Oregon copy until it is fully loaded. Interim protection: an encrypted tape of all calibration records held at the Two Rivers vault in Tracy. Met by 14 August 2026. |   |   |   |   |
| Clause 3.2, records from before June 2026 only, in case the Tracy tape is delayed. Interim protection: locked copies on site. Met by 10 July 2026. We will tell you on 29 June if this one is not needed. |   |   |   |   |
| We will send the clause-by-clause confirmation on 1 July. |   |   |   |   |
| Words you can use: to Dennis, this week |   |   |   |   |
| Dennis, conditions 1, 3, 4 and 5 will be met by 30 June. Condition 2 will not: our new system will hold 14 days of locked restore points for every system on 6 July. Wayne cannot sign that all five are met before then. Will Sequoia Harbor accept, in writing, either the signed statement on 6 July, or … |   |   |   |   |

**Sheet: Rates and assumptions**

| Measured rates, and what was assumed |   |   |   |
|---|---|---|---|
| Measured rates |   |   |   |
| Rate | Value | Unit | Where it comes from |
| NAS01 read speed, full copy | 58.0705 | MB/s | ArcVault full of 6 June: 8,397 GB in 40 h 10 min. The 2 May full ran at the same speed (and overran into Monday afternoon). |
| FS01 read speed, full copy | 91.9285 | MB/s | Average of eight Saturday fulls |
| Virtual machine read speed, full copy | 111.254 | MB/s | Average of eight Saturday fulls. Also used for SQL01 image and WSUS01, which have no full in the log |
| Limit set on NAS-WORK | 8 | MB/s | Lab calendar: above roughly 10 MB/s the interferometers drop samples. 8 leaves a margin |
| Tape write speed | 200 | MB/s | Kestrel planning notes, section 7 |
| Restore speed over the 1 Gb network | 100 | MB/s | Kestrel planning notes, section 4 |
| Restore speed onto BKP01's own disks | 200 | MB/s | ASSUMED from the tape figure. Run sheet tests it on 23 June |
| Seed disk write speed | 150 | MB/s | ASSUMED. Typical for a single large disk |
| Internet download | 75 | MB/s | 600 Mbps cable |
| Stored size, raw data | 0.97 |   | Hardly shrinks. ArcVault full of 6 June |
| Stored size, FS01 files | 0.796 |   | ArcVault fulls |
| Stored size, virtual machines | 0.5 |   | ArcVault fulls |
| Stored size, SQL01 image | 0.6251 |   | ArcVault nightly runs |
| SQL full, as SQL Server writes it | 118.46 | GB | SQL01 history, five fulls |
| SQL full, time | 0.698 | hours | SQL01 history |
| SQL logs, a working day | 14 | GB | SQL01 history: both log jobs added together, Monday to Friday |
| SQL logs made by the index rebuild | 84 | GB | SQL01 history, Sundays 17 May, 31 May, 7 June and 14 June |
| SQL differential on a Wednesday | 20.4 | GB | Week of 24 May, when the rebuild did not run: Monday was a holiday, so Thursday's figure = three working days |
| What I assumed |   |   |   |
| Subject | Assumption, and what changes if it is wrong |   |   |
| Go-ahead | Wayne approves on Thursday 18 June and the orders are in by 15:00 that day. Friday is a federal holiday, so an order placed after 15:00 Thursday counts as Monday and the tape drive arrives on Monday 29 June, the day the tape has to leave. |   |   |
| Friday 3 July | Treated as a non-business day for Bayline (Independence Day observed). The seed disk is then loaded by Tuesday 7 July. |   |   |
| One drift run | Soo-ah cancels the run on Thursday 18 June. If she cannot, the fallback in the run sheet moves two dates by about a week. |   |   |
| Finished months | 2026 months that have ended are treated as closed. The share report shows no edits after month end and Soo-ah's sheet says reopened jobs go in the current month. The closed-data jobs still look every working night, so an unexpected edit is caught within a day. |   |   |
| Growth | New raw data 290 GB in June 2026, then 3% more each month. January to May 2026 rose from 229 to 282 GB a month. BKP01 has room for roughly twice this. |   |   |
| BENCH-03 and BENCH-07 | C:\\GageData assumed to be 100 GB in all. The inventory gives the daily amount but not the total. |   |   |
| HV01, HV02, FS01 Windows drives | Assumed 60 GB each. Not in the inventory. Included because the insurer's wording is "the insured's servers" without exceptions. WSUS01 is in for the same reason. |   |   |
| Cameras (NVR01) | Not backed up. The endorsement excludes camera footage. |   |   |
| \_Scratch on NAS01 | Not backed up (1.9 TB). Soo-ah says it can all be made again. |   |   |
| PFC data | Assumed to be only in NAS01\\Customer\_Furnished and FS01\\Dept\\Estimating\\PFC RFQ models. The definition includes "any working copy", so the run sheet has a search of the other folders, OneDrive and SharePoint before anything can reach a cloud. |   |   |
| FS01-OFFICE | Deliberately not sent to Oregon. Office and home folders are where a stray PFC drawing would turn up, and clause 4.1 allows no deviation. It goes to Tracy on the weekly encrypted tape instead. |   |   |
| Encryption on BKP01 | Clause 4.2 wants PFC backups encrypted. The Kestrel notes mention encryption for cloud and tape only, so the run sheet turns on BitLocker for the BKP01 disks before the first copy. |   |   |
| SQL01 image | Planned at its present 741 GB. It will shrink when the old E:\\SQLBackup files go. The inventory figure looks low against the size of those files, so check it on the day. |   |   |
| ArcVault replica | Its log does not give bytes sent in a form that fits the firewall limits, so I reserved 43 GB a day for it (average of the log) until it is turned off on 29 June. |   |   |
| Staff time | Not in the \$10,000. Justin is needed on Saturday 27 June by arrangement. |   |   |
| Replacement hardware | There are no spare servers or storage. The PFC times after losing the whole building assume replacements can be bought within two to three business days. |   |   |
