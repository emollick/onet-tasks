# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2026-0117\_Cutover\_runbook.xlsx

[Open the file](output/CR-2026-0117_Cutover_runbook.xlsx) · Excel workbook, 41 KB

**Sheet: Start here**

| Cutover runbook: FRDSQL01 to SQL Server 2022 |   |   |   |   |   |
|---|---|---|---|---|---|
| CR-2026-0117. Frio Draw Dairy Producers, Inc. For approval with the upgrade plan of 9 March 2026. All times are Friona local time. |   |   |   |   |   |
| The night in six lines |   |   |   |   |   |
| Users stopped (T0) | 2026-06-21 | Change this one cell if the date moves. Every time on the Cutover, Rollback and First days sheets follows it. |   |   |   |
| Planned release | 2026-06-21 03:09 | Sum of the rehearsed steps. |   |   |   |
| Latest planned release | 2026-06-21 03:28 | With 10 percent contingency. The last planned point to decide on rollback (DBS-07 5.1). |   |   |   |
| Absolute last decision | 2026-06-21 03:40 | After this a rollback would no longer end inside the limit. |   |   |   |
| Receiving limit ends | 2026-06-21 04:30 | A. Freeman: four and a half hours from 1 June. |   |   |   |
| Dispatch plan on the board | 2026-06-21 05:30 | Written on Saturday at 22:30 and copied to the new server at 23:15. Paper copy with A. Freeman. |   |   |   |
| Decision points |   |   |   |   |   |
| Point | When | Who decides | On whose word | Question | If the answer is no |
| D1 Go for the weekend | Thu 18 June, 15:00 | S. Stone | T. Brooks, C. Guzman | Are all lines of script 10 PASS, both rehearsals passed, the exception signed and two sysadmins confirmed? | Move to 18-19 July (needs the Committee: five days past the end of support). |
| D2 Warehouse ready | Sat 20 June, 10:45 | N. Pruitt | T. Brooks, A. Freeman | Is FrioDW online on FRDSQL11, checked clean, and are the figures right? | FrioDW stays on FRDSQL01. Call off the night: the three others need it beside them. |
| D3 Start | Sat 20 June, 23:45 | N. Pruitt | T. Brooks, C. Guzman, A. Freeman | Is the plan for Sunday printed and copied? Copies less than 45 minutes behind? Everyone present? Scale house ready for paper? | Run script 33 with WeekendCancelled = YES. Nothing has changed for users. |
| D4 Move the alias | Sun 21 June, 02:34, or at once when a "stop if" is met | N. Pruitt | T. Brooks, A. Freeman, R. Munoz, B. Contreras | Are the technical checks PASS and have the three owners signed? | Correct it if that can be done by 02:53. If not, rollback. |
| D5 Release | Sun 21 June, 03:09. Last planned time 03:28, absolute last 03:40 | N. Pruitt | T. Brooks | Do sign-ins work at the scale house, on a handheld, at a label printer and in payroll? | Rollback. It takes 50 minutes and loses nothing. |
| D6 Close | Wed 24 June, 03:09 | N. Pruitt | T. Brooks | 72 hours without a fault that needs the old server? | See the Rollback sheet, part B. |
| If N. Pruitt cannot be reached within five minutes, S. Stone decides. If neither answers by 03:28, T. Brooks starts the rollback. |   |   |   |   |   |
| People |   |   |   |   |   |
| Name | Role in this change | Needed |   | Phone | Cover |
| Tamika Brooks | Leads. Runs the scripts of the night. Sysadmin 1 | Sat 20:30 to Sun 06:15. On call after that |   |   | None. If she is not fit before D3, the night is called off |
| Carl Guzman | Second sysadmin, checks each script. Servers, files, alias, applications | Sat 07:00 to 10:45, then 21:30 to Sun 06:15 |   |   | F. Luna, only if he agrees to change his leave |
| Frank Luna | Preparation, rehearsals, follow-up from 29 June | On leave 19 to 28 June. Not called |   |   | T. Brooks |
| Ngozi Pruitt | Decides D2 to D6 | By phone Sat 10:45, 23:45, Sun 02:30 to 03:45 |   |   | S. Stone |
| Sharon Stone | Decides D1. Signs the exception | Thu 18 June, 15:00. By phone Sun 02:30 to 03:45 |   |   | None |
| Andre Freeman | Receiving and dispatch. Validates MilkTrack and the dispatch plan | Sat 09:45, 22:30 and 23:45 to Sun 05:45 |   |   | A night lead he names |
| Ruth Munoz | Make room, packaging, cold storage. Validates LotTrace | Sun 02:00 to 03:30 and 06:00 |   |   | A shift lead she names |
| Bonnie Contreras | Producer Payroll. Envelope with the master key password. Validates ProducerPay | Sun 01:45 to 03:30. Mon 09:00 |   |   | None for the envelope |
| Madison Begay | Change Office. Keeps the log, tells the owners, files this runbook | Sat 23:30 to Sun 04:00 |   |   | One of her staff |
| Help desk lead | Stops and starts applications with C. Guzman | Sat 23:45 to Sun 06:30 |   |   | Weekend rota |
| Yellow cells are filled in by hand: phone numbers by the Change Office before 18 June, actual times and initials on the night. |   |   |   |   |   |
| Rules for the night |   |   |   |   |   |
| - One person runs a script, the other reads the result aloud and initials. Nobody goes on after an error without saying so. |   |   |   |   |   |
| - A step that overruns by more than 5 minutes is reported to T. Brooks at once. All contingency together is 19 minutes. |   |   |   |   |   |
| - Open remote desktop sessions on FRDSQL01, FRDSQL11 and FRDSQL12 and run the scripts there in SQLCMD mode. Script 14 works only this way. |   |   |   |   |   |
| - Passwords come from the vault (SQL-0117). Do not save a script after a password has been typed in. |   |   |   |   |   |
| - FrioDW is not part of the outage sum. It is brought over on Saturday while users still read the old copy, and goes live with the alias. |   |   |   |   |   |

**Sheet: 1 Prepare**

| Preparation, 9 March to 18 June 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| None of these steps stops a user. Steps on FRDSQL01 that change code or settings stand outside the freezes. Nothing is run before the Board has approved the plan, except work on the empty new servers, and the record and key backup of 1 April, which change no database. |   |   |   |   |   |   |   |   |   |   |   |
| No. | Date | Start | Min | Step | Where and script | Person | Checked by | Done when. Stop if | Actual start | Actual end | Initials |
| A. Approval and servers |   |   |   |   |   |   |   |   |   |   |   |
| P1 | 2026-03-20 |   |   | Send the plan and this runbook to the Change Office. The latest date under DBS-07 3.1 is 29 May (15 working days). | Change Office | T. Brooks | M. Begay | Receipt from the Change Office. |   |   |   |
| P2 | 2026-03-27 |   | 60 | Shut down FRDSQL11 and change it from 16 sockets x 1 core to 1 socket x 16 cores. CPU hot add off. Same on FRDSQL12: 1 socket x 8 cores. Same on FRDSQLT1. | vSphere | C. Guzman | F. Luna | VM build record rev 3. Stop if SQL Server later reports fewer than 16 cores in use (script 03). |   |   |   |
| P3 | 2026-03-27 |   | 60 | Open the firewall from FRDSQL11 and FRDSQL12 to frdbk01, frdsafe01, frdlab02, frdhr01, frdedi02, the mail server and each other. Give FRD\\svc\_sql11 and FRD\\svc\_sqlagt11 the share rights that the old service accounts have. | Network, file servers | C. Guzman | F. Luna | Test from both servers, signed in as each service account. |   |   |   |
| P4 | 2026-03-27 |   | 240 | Find the cause of the disk waits of more than 15 seconds on E: and J: during the three replays (nine messages in the FRDSQLT1 error log, 1 and 2 March). FRDSQL11 uses the same storage pool. | Storage | C. Guzman | T. Brooks | Cause known and written down. No such message in rehearsal 3. |   |   |   |
| P5 | 2026-03-31 |   | 180 | Install SQL Server 2022 Standard, default instance, collation SQL\_Latin1\_General\_CP1\_CI\_AS, mixed sign-in, TCP on, instance root D:, tempdb on T:, the licensed key. Cumulative update 21 (16.0.4215) or a later one. The build used in rehearsal 4 is then frozen. | FRDSQL11, FRDSQL12 | F. Luna | C. Guzman | Both servers show the same build. Service principal names registered for svc\_sql11. |   |   |   |
| P6 | 2026-03-31 |   | 60 | Install the FossLab 64-bit ODBC driver and create the system DSN "FossLab". | FRDSQL11, FRDSQL12 | C. Guzman | F. Luna | DSN test succeeds against the lab system. |   |   |   |
| P7 | 2026-04-01 | 09:00 | 10 | Record logins, jobs, settings and the assembly hash. Read the list of code findings. | FRDSQL01, script 01 | F. Luna | T. Brooks | Findings name only the three lot balance procedures and usp\_IndexMaint. Any other goes to T. Brooks. |   |   |   |
| P8 | 2026-04-01 | 10:00 | 5 | Back up certificates and keys. B. Contreras brings the envelope and seals it again. | FRDSQL01, script 02 | F. Luna | B. Contreras | Five files on frdsafe01. Stop if the envelope password does not open the key. |   |   |   |
| P9 | 2026-04-02 | 09:00 | 60 | Set up the instance on both servers, restart the service. | FRDSQL11, FRDSQL12, script 03 | F. Luna | C. Guzman | 16 and 8 cores in use. Stop if not. |   |   |   |
| P10 | 2026-04-02 | 11:00 | 60 | Create logins, mail, linked servers, trusted assembly, jobs (disabled), maintenance procedures and the statement register. | FRDSQL11, FRDSQL12, script 04 | F. Luna | C. Guzman | FRDHR, FRDEDI and FRDLAB answer from both servers. |   |   |   |
| P11 | 2026-04-02 |   |   | Board decision. N. Pruitt settles the second sysadmin. C. Guzman gets sysadmin rights on the five servers until 24 June. |   | S. Stone, N. Pruitt | M. Begay | Minutes. Signed exception to DBS-07 5.2 and 3.3. |   |   |   |
| B. Rehearsal 3 on the real server and edition |   |   |   |   |   |   |   |   |   |   |   |
| P12 | 2026-04-17 | 18:00 |   | Set up FRDSQLT2 as a stand-in for FRDSQL01, with log shipping. In every script set OldServer to FRDSQLT2 and CutoverDate to the rehearsal date. Seed all four databases. | FRDSQLT2, FRDSQL11, FRDSQL12, scripts 05 to 09 | F. Luna | C. Guzman | All copies restoring. Time each restore on FRDSQL12. |   |   |   |
| P13 | 2026-04-18 | 08:00 | 480 | Timed run of the whole cutover on Standard Edition, scripts 10 to 24, then the rollback, scripts 31 to 35. | All, scripts 10 to 35 | T. Brooks | F. Luna | Steps inside the outage add up to 200 minutes or less and CHECKDB to 80 or less. Stop if not: see plan section 8. |   |   |   |
| P14 | 2026-04-18 |   | 30 | Prove that FRDSQL12 accepts the first log backups of FRDSQL11 across the version upgrade. | FRDSQL12, script 24 | C. Guzman | T. Brooks | Files applied. Stop if not: there would be no second copy within four hours. |   |   |   |
| P15 | 2026-04-19 |   |   | Three nightly loads on Standard Edition, with and without the correction to usp\_LoadFactIntake. Compare the rows. | FRDSQL11 | T. Brooks | F. Luna | Dispatch plan written by 04:30 each night. FactIntake rows equal. |   |   |   |
| P16 | 2026-04-20 |   | 1200 | Replay the February week on Standard Edition as R4: levels as restored, with script 07. Then as R5: LotTrace 160 with the trace hint, MilkTrack 160 with the older estimator. FrioDW at 130 and 160. | FRDSQL11 | T. Brooks | F. Luna | No registered statement more than 15 percent over baseline. The results replace the estimates in plan section 6. |   |   |   |
| P17 | 2026-04-21 |   | 45 | Trial settlement for a paid month, compared line by line with the paid run. | FRDSQL11, script 44 | T. Brooks | B. Contreras | EQUAL. Signed by B. Contreras. |   |   |   |
| P18 | 2026-04-24 |   |   | Report of rehearsal 3 to N. Pruitt and the Change Office. |   | T. Brooks | N. Pruitt | Pass or fail for each line of plan section 8. |   |   |   |
| P19 | 2026-05-15 |   |   | Decision on Standard or Enterprise Edition for FRDSQL11, with the quotation from Canyon Rim. |   | N. Pruitt | S. Stone | Decision in writing. |   |   |   |
| C. Rehearsal 4 with the business owners |   |   |   |   |   |   |   |   |   |   |   |
| P20 | 2026-05-29 |   |   | Seed the rehearsal copies again. | FRDSQLT2, FRDSQL11, FRDSQL12, scripts 05 to 09 | F. Luna | C. Guzman | As for rehearsal 3. |   |   |   |
| P21 | 2026-05-30 | 08:00 | 480 | Dress rehearsal with the people, the order and the clock of the night, with rollback. C. Guzman acts as second sysadmin, F. Luna only watches. | All, scripts 10 to 35 | T. Brooks | C. Guzman | 200 minutes or less. Owners complete the Owner checks sheet, including a live scale string from FRDSCL01. |   |   |   |
| P22 | 2026-06-05 |   |   | F. Luna walks T. Brooks and C. Guzman through anything that only he knows. Leave from 19 June is not touched. |   | F. Luna | T. Brooks | Notes filed with the change request. |   |   |   |
| D. Live preparation |   |   |   |   |   |   |   |   |   |   |   |
| P23 | 2026-06-09 | 18:00 | 162 | Seed backups of the three Tier 1 databases. | FRDSQL01, script 05 | F. Luna | T. Brooks | 24 files on frdbk01. |   |   |   |
| P24 | 2026-06-09 | 20:45 | 126 | Copy the 24 files to X:\\Seed on FRDSQL11. | frdbk01 to FRDSQL11 | C. Guzman | F. Luna | robocopy log without errors. |   |   |   |
| P25 | 2026-06-09 | 20:45 | 822 | Copy the 24 files to X:\\Seed on FRDSQL12. 697 GB at about 113 Mbit/s. The courier (two working days of notice, weekdays only) is the reserve. | frdbk01 to FRDSQL12 | C. Guzman | F. Luna | Files there by about 10:30 on 10 June. |   |   |   |
| P26 | 2026-06-09 | 22:51 | 181 | Restore on FRDSQL11 and start following FRDSQL01. | FRDSQL11, script 06 | F. Luna | T. Brooks | Less than 45 minutes behind from the next morning on. |   |   |   |
| P27 | 2026-06-10 | 10:30 |   | Restore on FRDSQL12 and start following FRDSQL01. | FRDSQL12, script 06 | F. Luna | C. Guzman | Less than 45 minutes behind by the next morning. |   |   |   |
| P28 | 2026-06-10 | 14:00 | 2 | Correct the lot balance procedures in production. | FRDSQL01, script 07 | F. Luna | T. Brooks | No procedure left without NOEXPAND. R. Munoz confirms that the handhelds work. If not: REVERT. |   |   |   |
| P29 | 2026-06-14 | 13:30 | 402 | Weekly full CHECKDB on FRDSQL01 (job). Must be clean (DBS-07 4.2). | FRDSQL01, job DBA - CHECKDB | F. Luna | T. Brooks | Clean, finished about 20:10. Six days and four hours before T0. |   |   |   |
| P30 | 2026-06-18 | 09:00 | 20 | Record logins and jobs again and repeat script 04 on both new servers. | Scripts 01 and 04 | F. Luna | T. Brooks | No errors. |   |   |   |
| P31 | 2026-06-18 | 12:00 | 140 | Full backup of FrioDW. | FRDSQL01, script 08 | F. Luna | T. Brooks | 8 files. |   |   |   |
| P32 | 2026-06-18 | 14:00 | 15 | Readiness check on FRDSQL01, FRDSQL11 and FRDSQL12. | Script 10 | T. Brooks | C. Guzman | All PASS. FrioDW shows WARN until the evening. |   |   |   |
| P33 | 2026-06-18 | 14:20 | 137 | Copy the FrioDW files to X:\\Seed on FRDSQL11. | frdbk01 to FRDSQL11 | C. Guzman | F. Luna | robocopy log without errors. |   |   |   |
| P34 | 2026-06-18 | 15:00 | 30 | D1. Go or no-go for the weekend. |   | S. Stone | M. Begay | Decision recorded. |   |   |   |
| P35 | 2026-06-18 | 16:37 | 168 | Restore FrioDW and leave it restoring. | FRDSQL11, script 09 | F. Luna | T. Brooks | State RESTORING at about 19:25. |   |   |   |
| P36 | 2026-06-18 |   | 15 | Tell all departments: no MilkTrack, LotTrace, ProducerPay or reports on Sunday 21 June from 00:00 to 04:30. |   | M. Begay | T. Brooks | Notice sent. Friday 19 June the offices are closed. |   |   |   |

**Sheet: 2 Cutover**

| Cutover, Saturday 20 and Sunday 21 June 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grey bar: inside the outage. Steps marked "side" run beside the critical path. Start and end follow T0 on the first sheet and the minutes in column D. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Path | Start | Min | End | Step | Where and script | Person | Checked by | Expected result. Stop if | Actual start | Actual end | Initials |
| Saturday: warehouse copy, no outage |   |   |   |   |   |   |   |   |   |   |   |   |
| C1 | before | 2026-06-20 07:00 | 38 | 2026-06-20 07:38 | Take the differential of FrioDW. The script first checks that the nightly load and the extracts have ended, then turns off the index, statistics and load jobs for the night. | FRDSQL01, script 11 | C. Guzman | Help desk lead | FrioDW\_diff.bak written. Stop if a DW job still runs. |   |   |   |

… (the rest is in the original file)

## CR-2026-0117\_Upgrade\_plan.docx

[Open the file](output/CR-2026-0117_Upgrade_plan.docx) · Word document, 93 KB

Frio Draw Dairy Producers, Inc. Change request CR-2026-0117. For decision by the Change Advisory Board, chair Sharon Stone. Draft of 9 March 2026, written to standard DBS-07 issue 4. The steps, times and names are in the cutover runbook (Excel), the commands in the numbered scripts.

#### 1. Recommendation

**Move on the weekend of 20 and 21 June 2026, not over Memorial Day.** MilkTrack, LotTrace and ProducerPay move together in one outage that starts on Sunday 21 June at 00:00. Release is planned for 03:09. If everything goes wrong and the move has to be undone, the scale house is back on the old system by 04:18, inside Mr. Freeman's limit of four and a half hours. FrioDW is brought over on Saturday without an outage and goes live at the same moment.

Moving all four over Memorial Day is not possible, for three reasons:

- **Freeze.** 23 to 26 May is the advance payment freeze. It covers ProducerPay and every system ProducerPay reads, which includes MilkTrack and FrioDW.

- **Receiving.** Until 31 May the scale house can work on paper for three hours. The outage for all four databases, counted as DBS-07 4.1 requires, is 6 hours 11 minutes. It would not fit the June limit either.

- **Dispatch plan.** The nightly load that writes it starts at 01:30 and takes up to 2 hours 21 minutes. It cannot run during the outage, and the plan is due at 05:30.

**Please do not confirm the 36 percent.** It was measured on an edition we did not buy, with a setting that slows the scale house and pays producers only a third of their settlement lines. The figure I can support is **about 10 percent less query time** for the three operational databases on the first morning, and **about 28 percent from late August**, after two later changes. Warehouse reports and the nightly load will probably become slower (section 6).

#### 2. Decisions needed

| **No.** | **Decision**                                                                                                                               | **Recommendation**                                                                                                                                                                  | **Who**              | **By**         |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|----------------|
| **1**   | Approve the plan and the date                                                                                                              | 20 and 21 June 2026. It is the only weekend that meets the freezes, the owners' limits and the end of support                                                                       | Board                | 2 April        |
| **2**   | Exception to DBS-07 5.2 and 3.3                                                                                                            | Grant it. After release there is no way back to SQL Server 2016 without losing what was entered since (section 7)                                                                   | S. Stone, in writing | 2 April        |
| **3**   | Second sysadmin for the night (DBS-07 4.4). Only F. Luna and T. Brooks hold the rights, and Mr. Luna has approved leave from 19 to 28 June | Give Mr. Guzman sysadmin rights from 2 April to 24 June and have him act as second in rehearsal 4. The alternative is that Mr. Luna agrees to move his leave. I have not assumed it | N. Pruitt            | 2 April        |
| **4**   | Standard or Enterprise Edition for FRDSQL11                                                                                                | Ask Canyon Rim for a step-up quotation now (five working days) and decide after rehearsal 3 has measured the warehouse on Standard. The date does not depend on it                  | Committee            | 15 May         |
| **5**   | Reserve date                                                                                                                               | 18 and 19 July. It fits the freezes and the limits, but is five days past the end of support on 14 July, so decision D4 would have to be relaxed                                    | Committee            | Only if needed |

#### 3. What moves and when

(picture)

*Figure 1. Outage under DBS-07 4.1, with the minutes of rehearsal 2, against the limits set by Receiving*

| **Weekend (Sunday)**       | **Freeze**                               | **Limit**  | **Result**                                                   |
|----------------------------|------------------------------------------|------------|--------------------------------------------------------------|
| 24 May                     | Advance payment                          | 3 h        | No. Freeze, and too long                                     |
| 31 May                     | None                                     | 3 h        | No. The plan needs 4 h 18. Even MilkTrack alone needs 3 h 06 |
| 7 and 14 June              | Month-end, settlement                    | 4 h 30     | No. Freeze                                                   |
| **21 June**                | **None from 18 to 22 June**              | **4 h 30** | **Yes. 12 minutes to spare in the worst case**               |
| 28 June, 5 and 12 July     | Advance, year-end, month-end, settlement | 4 h 30     | No. Freeze                                                   |
| 19 July                    | None from 18 to 22 July                  | 4 h 30     | Reserve. Five days after support ends                        |
| 16 August (plant shutdown) | Settlement                               | 4 h 30     | No. Freeze, and a month after support ends                   |

##### Why these databases move together

Payroll reads scale tickets. LotTrace writes every vat fill into MilkTrack and reads tickets for a trace. The dispatch board reads MilkTrack and FrioDW over one server name. ProducerPay takes the quality history on the producer statement from FrioDW, through a setting called HistoryDb that does not appear in the dependency list. If FrioDW lived on another server, even for a week, all of this would need links between servers that nobody has tested. This plan avoids them.

##### How FrioDW moves without an outage

FrioDW changes only at night. A full copy goes to FRDSQL11 on Thursday 18 June. On Saturday after the nightly load the last changes are added, and the copy is checked and compared while users still read the old one. On Saturday at 22:30 the dispatch plan for Sunday is written on the old server, printed for Mr. Freeman and copied to the new one. The full load for Saturday follows after release. As an outage of its own, FrioDW would need 4 hours 33 minutes under DBS-07 4.1.

##### The outage on Sunday 21 June

| **Start** | **Step**                                                                          | **Minutes** | **Person**                         |
|-----------|-----------------------------------------------------------------------------------|-------------|------------------------------------|
| 00:00     | Scale house to paper, applications and jobs stopped                               | 20          | C. Guzman, help desk               |
| 00:20     | Last log backup, copied and restored                                              | 11          | T. Brooks                          |
| 00:31     | Recovery and version upgrade                                                      | 9           | T. Brooks                          |
| 00:40     | CHECKDB on MilkTrack 22, ProducerPay 8, LotTrace 39                               | 69          | T. Brooks                          |

… (the rest is in the original file)

## scripts/01\_prep\_FRDSQL01\_capture.sql

[Open the file](output/scripts/01_prep_FRDSQL01_capture.sql) · SQL code, 9 KB

```
/* ==============================================================================================
   01_prep_FRDSQL01_capture.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        1 April 2026. Run again at 09:00 on Thursday 18 June so that late changes are picked up
   Run by      F. Luna
   Allow       5 minutes
   Purpose     Records logins, jobs, mail, linked servers, settings, log shipping paths and
               the CLR assembly hash in DBAdmin, schema cr0117, then backs DBAdmin up for
               scripts 03 and 04. Also lists code that needs Enterprise Edition. Reads the
               four business databases, changes none of them.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

USE DBAdmin;
GO
IF SCHEMA_ID(N'cr0117') IS NULL EXEC (N'CREATE SCHEMA cr0117;');
GO
DROP TABLE IF EXISTS cr0117.ServerConfig, cr0117.DatabaseInfo, cr0117.Logins, cr0117.LoginRoles, cr0117.LoginPerms, cr0117.Operators,
    cr0117.Jobs, cr0117.JobSteps, cr0117.JobSchedules, cr0117.MailAccount, cr0117.MailProfile, cr0117.LinkedServers, cr0117.LinkedLogins,
    cr0117.LogShipping, cr0117.TrustedAssembly, cr0117.CodeFindings;
GO
SELECT name, CAST(value AS bigint) AS value, CAST(value_in_use AS bigint) AS value_in_use
INTO   cr0117.ServerConfig FROM sys.configurations;

SELECT d.name, SUSER_SNAME(d.owner_sid) AS owner_name, d.compatibility_level, d.recovery_model_desc, d.snapshot_isolation_state,
       d.is_read_committed_snapshot_on, d.is_trustworthy_on, d.is_db_chaining_on, d.is_encrypted, d.page_verify_option_desc, d.collation_name
INTO   cr0117.DatabaseInfo FROM sys.databases d WHERE d.name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW', N'DBAdmin');

/* Logins. SIDs are kept so that database users still match after the restore. Password hashes are NOT stored (DBS-07 8.3). */
SELECT p.name, p.sid, p.type, p.is_disabled, p.default_database_name, p.default_language_name, l.is_policy_checked, l.is_expiration_checked
INTO   cr0117.Logins
FROM   sys.server_principals p LEFT JOIN sys.sql_logins l ON l.principal_id = p.principal_id
WHERE  p.type IN ('S','U','G') AND p.name NOT LIKE N'##%' AND p.name NOT LIKE N'NT %' AND p.sid <> 0x01
  AND  p.name NOT IN (N'FRD\svc_sql01', N'FRD\svc_sqlagt01');   -- service accounts of the old server are not carried over

SELECT r.name AS role_name, m.name AS member_name
INTO   cr0117.LoginRoles
FROM   sys.server_role_members rm JOIN sys.server_principals r ON r.principal_id = rm.role_principal_id
JOIN   sys.server_principals m ON m.principal_id = rm.member_principal_id
JOIN   cr0117.Logins c ON c.name = m.name COLLATE DATABASE_DEFAULT;

SELECT sp.state_desc, sp.permission_name, g.name AS grantee
INTO   cr0117.LoginPerms
FROM   sys.server_permissions sp JOIN sys.server_principals g ON g.principal_id = sp.grantee_principal_id
JOIN   cr0117.Logins c ON c.name = g.name COLLATE DATABASE_DEFAULT
WHERE  sp.class = 100;

SELECT name, enabled, email_address INTO cr0117.Operators FROM msdb.dbo.sysoperators;

/* Agent jobs, except the log shipping jobs (rebuilt) and the index job replaced in 2018 */
SELECT j.job_id, j.name, j.enabled, j.description, j.start_step_id, SUSER_SNAME(j.owner_sid) AS owner_name, c.name AS category_name,
       j.notify_level_email, o.name AS email_operator
INTO   cr0117.Jobs
FROM   msdb.dbo.sysjobs j JOIN msdb.dbo.syscategories c ON c.category_id = j.category_id
LEFT JOIN msdb.dbo.sysoperators o ON o.id = j.notify_email_operator_id
WHERE  j.name NOT LIKE N'LS%' AND j.name <> N'OLD - Reindex all';

SELECT s.job_id, s.step_id, s.step_name, s.subsystem, s.command, s.on_success_action, s.on_success_step_id, s.on_fail_action, s.on_fail_step_id,
       s.retry_attempts, s.retry_interval, s.database_name, s.database_user_name, s.output_file_name, s.flags, x.name AS proxy_name
INTO   cr0117.JobSteps
FROM   msdb.dbo.sysjobsteps s JOIN cr0117.Jobs j ON j.job_id = s.job_id LEFT JOIN msdb.dbo.sysproxies x ON x.proxy_id = s.proxy_id;

SELECT js.job_id, s.schedule_id, s.name, s.enabled, s.freq_type, s.freq_interval, s.freq_subday_type, s.freq_subday_interval,
       s.freq_relative_interval, s.freq_recurrence_factor, s.active_start_date, s.active_end_date, s.active_start_time, s.active_end_time
INTO   cr0117.JobSchedules
FROM   msdb.dbo.sysjobschedules js JOIN msdb.dbo.sysschedules s ON s.schedule_id = js.schedule_id JOIN cr0117.Jobs j ON j.job_id = js.job_id;

SELECT a.name, a.description, a.email_address, a.display_name, a.replyto_address, s.servername, s.port, s.username, s.use_default_credentials, s.enable_ssl
INTO   cr0117.MailAccount FROM msdb.dbo.sysmail_account a JOIN msdb.dbo.sysmail_server s ON s.account_id = a.account_id;
SELECT p.name AS profile_name, p.description, a.name AS account_name, pa.sequence_number
INTO   cr0117.MailProfile FROM msdb.dbo.sysmail_profile p JOIN msdb.dbo.sysmail_profileaccount pa ON pa.profile_id = p.profile_id
JOIN   msdb.dbo.sysmail_account a ON a.account_id = pa.account_id;

SELECT s.server_id, s.name, s.product, s.provider, s.data_source, s.catalog, s.is_rpc_out_enabled, s.is_data_access_enabled, s.is_collation_compatible
INTO   cr0117.LinkedServers FROM sys.servers s WHERE s.is_linked = 1 AND s.name IN (N'FRDHR', N'FRDEDI', N'FRDLAB');
SELECT s.name AS server_name, l.local_principal_id, p.name AS local_login, l.uses_self_credential, l.remote_name
INTO   cr0117.LinkedLogins
FROM   sys.linked_logins l JOIN sys.servers s ON s.server_id = l.server_id LEFT JOIN sys.server_principals p ON p.principal_id = l.local_principal_id
WHERE  s.is_linked = 1 AND s.name IN (N'FRDHR', N'FRDEDI', N'FRDLAB');

SELECT primary_database, backup_directory, backup_share, backup_retention_period
INTO   cr0117.LogShipping FROM msdb.dbo.log_shipping_primary_databases WHERE primary_database IN (N'MilkTrack', N'ProducerPay', N'LotTrace');
IF (SELECT COUNT(*) FROM cr0117.LogShipping) <> 3 THROW 51010, 'Expected three log shipping primaries. Check msdb.dbo.log_shipping_primary_databases.', 1;

/* SHA2-512 of the scale parser, for sys.sp_add_trusted_assembly on the new server */
SELECT a.name, a.clr_name, a.permission_set_desc, CAST(HASHBYTES(N'SHA2_512', f.content) AS varbinary(64)) AS hash_sha2_512
INTO   cr0117.TrustedAssembly
FROM   MilkTrack.sys.assemblies a JOIN MilkTrack.sys.assembly_files f ON f.assembly_id = a.assembly_id AND f.file_id = 1
WHERE  a.is_user_defined = 1;
GO
/* Code that will not work, or will work differently, on Standard Edition or on SQL Server 2022 */
CREATE TABLE cr0117.CodeFindings (DatabaseName sysname, ObjectName nvarchar(300), Finding nvarchar(200));
DECLARE @db sysname, @sql nvarchar(max);
DECLARE d CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM cr0117.DatabaseInfo;
OPEN d; FETCH NEXT FROM d INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'USE ' + QUOTENAME(@db) + N';
    INSERT DBAdmin.cr0117.CodeFindings
    SELECT DB_NAME(), QUOTENAME(OBJECT_SCHEMA_NAME(m.object_id)) + N''.'' + QUOTENAME(OBJECT_NAME(m.object_id)), v.f

… (the rest is in the original file)
```

## scripts/02\_prep\_key\_backup.sql

[Open the file](output/scripts/02_prep_key_backup.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   02_prep_key_backup.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01 and then FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        1 April 2026 on FRDSQL01. After the change, 22 June, on FRDSQL11 with KeySet set to 2026-06 (DBS-07 8.1)
   Run by      F. Luna in April, T. Brooks in June, with B. Contreras (holds the envelope and the second signature on frdsafe01)
   Allow       5 minutes
   Purpose     Backs up the TDE certificate, the ProducerPay master key and certBank with
               their private keys. Each run writes a new set of files. Restoring ProducerPay
               on FRDSQL11 and FRDSQL12 in script 06 is the test of the certificate.
   Fill in     PwdTdeFile, PwdPpayMasterKey. Nothing else.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
:setvar KeyShare "\\frdsafe01\keys\sql\CR-2026-0117"
:setvar KeySet "2026-04"
:setvar PwdTdeFile "<<vault SQL-0117, entry TDE-FILE>>"
:setvar PwdPpayMasterKey "<<sealed envelope, B. Contreras>>"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)', N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF N'$(PwdTdeFile)' LIKE N'<<%' OR N'$(PwdPpayMasterKey)' LIKE N'<<%'
BEGIN RAISERROR('Fill in the password lines at the top from the vault first. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

EXEC master.sys.xp_create_subdir N'$(KeyShare)\$(KeySet)';
GO
USE master;
BACKUP CERTIFICATE FRD_TDE_2021 TO FILE = N'$(KeyShare)\$(KeySet)\FRD_TDE_2021.cer'
    WITH PRIVATE KEY (FILE = N'$(KeyShare)\$(KeySet)\FRD_TDE_2021.pvk', ENCRYPTION BY PASSWORD = N'$(PwdTdeFile)');
GO
USE ProducerPay;
OPEN MASTER KEY DECRYPTION BY PASSWORD = N'$(PwdPpayMasterKey)';     -- proves that the password in the envelope is the right one
BACKUP MASTER KEY TO FILE = N'$(KeyShare)\$(KeySet)\ProducerPay_dmk.key' ENCRYPTION BY PASSWORD = N'$(PwdTdeFile)';
BACKUP CERTIFICATE certBank TO FILE = N'$(KeyShare)\$(KeySet)\certBank.cer'
    WITH PRIVATE KEY (FILE = N'$(KeyShare)\$(KeySet)\certBank.pvk', ENCRYPTION BY PASSWORD = N'$(PwdTdeFile)');
CLOSE MASTER KEY;
GO
SELECT name, subject, expiry_date, pvt_key_encryption_type_desc, thumbprint FROM master.sys.certificates WHERE name = N'FRD_TDE_2021';
PRINT 'Key backup complete. Seal the envelope again.';
GO
```

## scripts/03\_prep\_FRDSQL11\_FRDSQL12\_instance.sql

[Open the file](output/scripts/03_prep_FRDSQL11_FRDSQL12_instance.sql) · SQL code, 8 KB

```
/* ==============================================================================================
   03_prep_FRDSQL11_FRDSQL12_instance.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11 and then FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        2 April 2026, after SQL Server 2022 Standard is installed
   Run by      F. Luna
   Allow       10 minutes for each server, then restart the SQL Server service
   Purpose     Checks edition, collation and the number of cores in use. Sets instance
               options, default paths and tempdb. Installs the TDE certificate. Run on
               FRDSQL11, then on FRDSQL12.
   Stop if     any check in part 1 fails. Correct the build before anything else is
               installed.
   Fill in     PwdMasterKeyNew, PwdTdeFile. Nothing else.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
:setvar KeyShare "\\frdsafe01\keys\sql\CR-2026-0117"
:setvar PwdMasterKeyNew "<<vault SQL-0117, entry MASTER-DMK-2022>>"
:setvar PwdTdeFile "<<vault SQL-0117, entry TDE-FILE>>"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)', N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF N'$(PwdMasterKeyNew)' LIKE N'<<%' OR N'$(PwdTdeFile)' LIKE N'<<%'
BEGIN RAISERROR('Fill in the password lines at the top from the vault first. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

/* 1. The build. Standard Edition uses at most 4 sockets or 24 cores, whichever is less: 16 sockets x 1 core would give only 4 cores. */
DECLARE @new bit = CASE WHEN CAST(SERVERPROPERTY('MachineName') AS sysname) = N'$(NewServer)' THEN 1 ELSE 0 END, @cores int, @online int, @sockets int, @m nvarchar(400);
SELECT @cores = cpu_count, @sockets = socket_count FROM sys.dm_os_sys_info;
SELECT @online = COUNT(*) FROM sys.dm_os_schedulers WHERE status = N'VISIBLE ONLINE';
SELECT SERVERPROPERTY('Edition') AS Edition, SERVERPROPERTY('ProductVersion') AS Build, @sockets AS Sockets, @cores AS Cores, @online AS CoresInUse, SERVERPROPERTY('Collation') AS Collation;
IF CAST(SERVERPROPERTY('Edition') AS nvarchar(100)) NOT LIKE N'Standard Edition%' THROW 51020, 'Not Standard Edition. The rehearsal must run on the edition that was bought.', 1;
IF CAST(SERVERPROPERTY('ProductMajorVersion') AS int) <> 16 THROW 51021, 'Not SQL Server 2022.', 1;
IF CAST(SERVERPROPERTY('Collation') AS nvarchar(100)) <> N'SQL_Latin1_General_CP1_CI_AS' THROW 51022, 'Wrong server collation. Reinstall with /SQLCOLLATION=SQL_Latin1_General_CP1_CI_AS.', 1;
IF @online <> IIF(@new = 1, 16, 8)
BEGIN
    SET @m = CONCAT(N'SQL Server is using ', @online, N' cores of ', IIF(@new = 1, 16, 8), N'. C. Guzman must set 1 socket x ', IIF(@new = 1, 16, 8), N' cores and turn CPU hot add off.');
    THROW 51023, @m, 1;
END;
GO
/* 2. Instance options. Options not listed stay at the vendor default, including clr strict security = 1 (DBS-07 8.2). */
EXEC sys.sp_configure N'show advanced options', 1; RECONFIGURE;
DECLARE @mem int = CASE WHEN CAST(SERVERPROPERTY('MachineName') AS sysname) = N'$(NewServer)' THEN 172032 ELSE 112640 END;
EXEC sys.sp_configure N'max server memory (MB)', @mem;
EXEC sys.sp_configure N'min server memory (MB)', 0;
EXEC sys.sp_configure N'max degree of parallelism', 8;
EXEC sys.sp_configure N'cost threshold for parallelism', 30;
EXEC sys.sp_configure N'optimize for ad hoc workloads', 1;
EXEC sys.sp_configure N'fill factor (%)', 90;
EXEC sys.sp_configure N'backup compression default', 1;
EXEC sys.sp_configure N'backup checksum default', 1;
EXEC sys.sp_configure N'blocked process threshold (s)', 15;
EXEC sys.sp_configure N'clr enabled', 1;
EXEC sys.sp_configure N'cross db ownership chaining', 1;     -- as today: trg_SiloDraw_ai writes from LotTrace into MilkTrack
EXEC sys.sp_configure N'Database Mail XPs', 1;
EXEC sys.sp_configure N'remote admin connections', 1;
EXEC sys.sp_configure N'remote query timeout (s)', 600;
RECONFIGURE;
IF NOT EXISTS (SELECT 1 FROM sys.configurations WHERE name = N'clr strict security' AND value_in_use = 1) THROW 51024, 'clr strict security must stay at 1 (DBS-07 8.2).', 1;
GO
/* 3. Default paths. The backup folder carries the new server name. */
DECLARE @bk nvarchar(260) = N'\\frdbk01\sqlbackup\' + CAST(SERVERPROPERTY('MachineName') AS sysname);
EXEC master.sys.xp_create_subdir N'E:\SQLData';
EXEC master.sys.xp_create_subdir N'J:\SQLDataDW';
EXEC master.sys.xp_create_subdir N'L:\SQLLog';
EXEC master.sys.xp_create_subdir N'X:\LSCopy';
EXEC master.sys.xp_create_subdir @bk;
EXEC master.dbo.xp_instance_regwrite N'HKEY_LOCAL_MACHINE', N'Software\Microsoft\MSSQLServer\MSSQLServer', N'DefaultData', N'REG_SZ', N'E:\SQLData';
EXEC master.dbo.xp_instance_regwrite N'HKEY_LOCAL_MACHINE', N'Software\Microsoft\MSSQLServer\MSSQLServer', N'DefaultLog',  N'REG_SZ', N'L:\SQLLog';
EXEC master.dbo.xp_instance_regwrite N'HKEY_LOCAL_MACHINE', N'Software\Microsoft\MSSQLServer\MSSQLServer', N'BackupDirectory', N'REG_SZ', @bk;
GO
/* 4. tempdb: 8 equal data files and one log on T: */
DECLARE @mb int = CASE WHEN CAST(SERVERPROPERTY('MachineName') AS sysname) = N'$(NewServer)' THEN 40960 ELSE 20480 END,
        @i int = 1, @name sysname, @sql nvarchar(max);
EXEC master.sys.xp_create_subdir N'T:\TempDB';
WHILE @i <= 8
BEGIN
    SET @name = NULL;
    SELECT @name = name FROM (SELECT name, ROW_NUMBER() OVER (ORDER BY file_id) AS rn FROM tempdb.sys.database_files WHERE type = 0) f WHERE f.rn = @i;
    IF @name IS NULL
        SET @sql = CONCAT(N'ALTER DATABASE tempdb ADD FILE (NAME = N''tempdev', @i, N''', FILENAME = N''T:\TempDB\tempdb', @i, N'.ndf'', SIZE = ', @mb, N'MB, FILEGROWTH = 1024MB);');
    ELSE
        SET @sql = CONCAT(N'ALTER DATABASE tempdb MODIFY FILE (NAME = ', QUOTENAME(@name), N', FILENAME = N''T:\TempDB\tempdb', @i, IIF(@i = 1, N'.mdf', N'.ndf'), N''', SIZE = ', @mb, N'MB, FILEGROWTH = 1024MB);');
    EXEC sys.sp_executesql @sql;
    SET @i += 1;
END;
SELECT @name = name FROM tempdb.sys.database_files WHERE type = 1;
SET @sql = CONCAT(N'ALTER DATABASE tempdb MODIFY FILE (NAME = ', QUOTENAME(@name), N', FILENAME = N''T:\TempDB\templog.ldf'', SIZE = ', @mb, N'MB, FILEGROWTH = 1024MB);');
EXEC sys.sp_executesql @sql;
GO
/* 5. TDE certificate. Without it ProducerPay cannot be restored (message 33111, rehearsal 1). */
USE master;
IF NOT EXISTS (SELECT 1 FROM sys.symmetric_keys WHERE name = N'##MS_DatabaseMasterKey##')
    CREATE MASTER KEY ENCRYPTION BY PASSWORD = N'$(PwdMasterKeyNew)';
IF NOT EXISTS (SELECT 1 FROM sys.certificates WHERE name = N'FRD_TDE_2021')
    CREATE CERTIFICATE FRD_TDE_2021 FROM FILE = N'$(KeyShare)\2026-04\FRD_TDE_2021.cer'
        WITH PRIVATE KEY (FILE = N'$(KeyShare)\2026-04\FRD_TDE_2021.pvk', DECRYPTION BY PASSWORD = N'$(PwdTdeFile)');
SELECT name, thumbprint, pvt_key_encryption_type_desc FROM sys.certificates WHERE name = N'FRD_TDE_2021';   -- thumbprint must equal the one printed by script 02
DECLARE @f nvarchar(400) = N'BACKUP MASTER KEY TO FILE = N''$(KeyShare)\2026-04\master_dmk_' + CAST(SERVERPROPERTY('MachineName') AS sysname)
      + N'_' + FORMAT(SYSDATETIME(), N'yyyyMMddHHmmss') + N'.key'' ENCRYPTION BY PASSWORD = N''$(PwdTdeFile)'';';
EXEC sys.sp_executesql @f;

… (the rest is in the original file)
```

## scripts/04\_prep\_FRDSQL11\_FRDSQL12\_server\_objects.sql

[Open the file](output/scripts/04_prep_FRDSQL11_FRDSQL12_server_objects.sql) · SQL code, 25 KB

```
/* ==============================================================================================
   04_prep_FRDSQL11_FRDSQL12_server_objects.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11 and then FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        2 April 2026. Run again on 18 June after script 01 has been repeated
   Run by      F. Luna
   Allow       10 minutes for each server
   Purpose     Restores DBAdmin. Creates logins, mail, linked servers, the trusted assembly,
               maintenance procedures that suit Standard Edition, the Tier 1 register and all
               Agent jobs (disabled). Safe to run more than once. Run on FRDSQL11, then on
               FRDSQL12.
   Fill in     PwdEdiApp, PwdPortalRo, PwdDwReader. Nothing else.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
:setvar PwdLinkHr "NOT-USED"
:setvar PwdLinkEdi "NOT-USED"
:setvar PwdLinkLab "NOT-USED"
:setvar PwdEdiApp "<<vault SQL-0117, entry edi_app>>"
:setvar PwdPortalRo "<<vault SQL-0117, entry portal_ro>>"
:setvar PwdDwReader "<<vault SQL-0117, entry dw_reader>>"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)', N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF N'$(PwdEdiApp)' LIKE N'<<%' OR N'$(PwdPortalRo)' LIKE N'<<%' OR N'$(PwdDwReader)' LIKE N'<<%'
BEGIN RAISERROR('Fill in the password lines at the top from the vault first. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

/* 1. DBAdmin, with what script 01 recorded */
USE master;
IF DB_ID(N'DBAdmin') IS NOT NULL ALTER DATABASE DBAdmin SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
RESTORE DATABASE DBAdmin FROM DISK = N'$(Share)\DBAdmin_capture.bak'
WITH MOVE N'DBAdmin' TO N'E:\SQLData\DBAdmin.mdf', MOVE N'DBAdmin_log' TO N'L:\SQLLog\DBAdmin_log.ldf', REPLACE, RECOVERY, CHECKSUM;
ALTER DATABASE DBAdmin SET MULTI_USER;
ALTER AUTHORIZATION ON DATABASE::DBAdmin TO sa;
ALTER DATABASE DBAdmin SET TRUSTWORTHY OFF;
DBCC CHECKDB (N'DBAdmin') WITH PHYSICAL_ONLY, NO_INFOMSGS;
GO
/* 2. Logins with their old SIDs */
USE master;
DECLARE @n sysname, @sid varbinary(85), @t char(1), @dis bit, @ddb sysname, @lang sysname, @pol bit, @exp bit, @pwd nvarchar(256), @sql nvarchar(max), @m nvarchar(400);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
    SELECT name, sid, type, is_disabled, default_database_name, default_language_name, is_policy_checked, is_expiration_checked FROM DBAdmin.cr0117.Logins ORDER BY type, name;
OPEN c; FETCH NEXT FROM c INTO @n, @sid, @t, @dis, @ddb, @lang, @pol, @exp;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = NULL;
    IF EXISTS (SELECT 1 FROM sys.server_principals WHERE name = @n)
    BEGIN
        IF (SELECT sid FROM sys.server_principals WHERE name = @n) <> @sid
        BEGIN SET @m = N'Login exists with another SID: ' + @n + N'. Drop it and run again.'; THROW 51030, @m, 1; END;
    END
    ELSE IF @t IN ('U','G')
        SET @sql = N'CREATE LOGIN ' + QUOTENAME(@n) + N' FROM WINDOWS WITH DEFAULT_DATABASE = [master];';
    ELSE
    BEGIN
        SET @pwd = CASE @n WHEN N'edi_app' THEN N'$(PwdEdiApp)' WHEN N'portal_ro' THEN N'$(PwdPortalRo)' WHEN N'dw_reader' THEN N'$(PwdDwReader)' END;
        IF @pwd IS NULL
        BEGIN SET @m = N'SQL login not in the 6 March inventory: ' + @n + N'. Add a password line for it, or have T. Brooks confirm that it is not needed.'; THROW 51031, @m, 1; END;
        SET @sql = N'CREATE LOGIN ' + QUOTENAME(@n) + N' WITH PASSWORD = N''' + REPLACE(@pwd, N'''', N'''''') + N''', SID = ' + CONVERT(nvarchar(200), @sid, 1)
                 + N', DEFAULT_DATABASE = [master], CHECK_POLICY = ' + IIF(@pol = 1, N'ON', N'OFF') + N', CHECK_EXPIRATION = ' + IIF(@exp = 1, N'ON', N'OFF') + N';';
    END;
    IF @sql IS NOT NULL EXEC sys.sp_executesql @sql;
    IF @dis = 1 BEGIN SET @sql = N'ALTER LOGIN ' + QUOTENAME(@n) + N' DISABLE;'; EXEC sys.sp_executesql @sql; END;
    FETCH NEXT FROM c INTO @n, @sid, @t, @dis, @ddb, @lang, @pol, @exp;
END;
CLOSE c; DEALLOCATE c;
/* The default database is set by script 20, when the business databases are online. */
ALTER LOGIN sa DISABLE;
GO
DECLARE @sql nvarchar(max) = N'';
SELECT @sql += N'IF IS_SRVROLEMEMBER(N''' + role_name + N''', N''' + member_name + N''') = 0 ALTER SERVER ROLE ' + QUOTENAME(role_name) + N' ADD MEMBER ' + QUOTENAME(member_name) + N';' + NCHAR(10)
FROM DBAdmin.cr0117.LoginRoles WHERE role_name <> N'public';
SELECT @sql += CASE state_desc WHEN N'DENY' THEN N'DENY ' ELSE N'GRANT ' END + permission_name COLLATE DATABASE_DEFAULT + N' TO ' + QUOTENAME(grantee)
       + CASE state_desc WHEN N'GRANT_WITH_GRANT_OPTION' THEN N' WITH GRANT OPTION' ELSE N'' END + N';' + NCHAR(10)
FROM DBAdmin.cr0117.LoginPerms WHERE permission_name <> N'CONNECT SQL';
EXEC sys.sp_executesql @sql;
GO
/* 3. Mail and operators */
EXEC msdb.dbo.sp_set_sqlagent_properties @email_save_in_sent_folder = 1, @databasemail_profile = N'FRD-Notify', @use_databasemail = 1;
DECLARE @a sysname, @d nvarchar(256), @e nvarchar(128), @dn nvarchar(128), @r nvarchar(128), @s sysname, @p int, @cred bit, @ssl bit, @seq int, @prof sysname;
DECLARE a CURSOR LOCAL FAST_FORWARD FOR SELECT name, description, email_address, display_name, replyto_address, servername, port, use_default_credentials, enable_ssl FROM DBAdmin.cr0117.MailAccount;
OPEN a; FETCH NEXT FROM a INTO @a, @d, @e, @dn, @r, @s, @p, @cred, @ssl;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysmail_account WHERE name = @a)
        EXEC msdb.dbo.sysmail_add_account_sp @account_name = @a, @description = @d, @email_address = @e, @display_name = @dn, @replyto_address = @r,
             @mailserver_name = @s, @port = @p, @use_default_credentials = @cred, @enable_ssl = @ssl;
    FETCH NEXT FROM a INTO @a, @d, @e, @dn, @r, @s, @p, @cred, @ssl;
END;
CLOSE a; DEALLOCATE a;
DECLARE p CURSOR LOCAL FAST_FORWARD FOR SELECT profile_name, description, account_name, sequence_number FROM DBAdmin.cr0117.MailProfile ORDER BY profile_name, sequence_number;
OPEN p; FETCH NEXT FROM p INTO @prof, @d, @a, @seq;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysmail_profile WHERE name = @prof)
    BEGIN
        EXEC msdb.dbo.sysmail_add_profile_sp @profile_name = @prof, @description = @d;
        EXEC msdb.dbo.sysmail_add_principalprofile_sp @profile_name = @prof, @principal_name = N'public', @is_default = 0;
    END;
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysmail_profileaccount pa JOIN msdb.dbo.sysmail_profile pr ON pr.profile_id = pa.profile_id JOIN msdb.dbo.sysmail_account ac ON ac.account_id = pa.account_id
                   WHERE pr.name = @prof AND ac.name = @a)
        EXEC msdb.dbo.sysmail_add_profileaccount_sp @profile_name = @prof, @account_name = @a, @sequence_number = @seq;
    FETCH NEXT FROM p INTO @prof, @d, @a, @seq;
END;
CLOSE p; DEALLOCATE p;
IF EXISTS (SELECT 1 FROM DBAdmin.cr0117.MailAccount WHERE username IS NOT NULL) PRINT 'NOTE: a mail account signs in with a password. Set it in Database Mail from the vault.';
DECLARE @op sysname, @em nvarchar(100), @en tinyint;

… (the rest is in the original file)
```

## scripts/05\_prep\_FRDSQL01\_tier1\_seed\_backup.sql

[Open the file](output/scripts/05_prep_FRDSQL01_tier1_seed_backup.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   05_prep_FRDSQL01_tier1_seed_backup.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Tuesday 9 June 2026, 18:00 (no freeze that day). Also for rehearsals 3 and 4
   Run by      F. Luna
   Allow       2 h 42 min (48 + 26 + 88, rehearsal 2)
   Purpose     Full backups of the three Tier 1 databases, 8 files each, to start the copies
               at Friona and Amarillo. COPY_ONLY leaves the differential chain and the
               present log shipping alone.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

EXEC master.sys.xp_create_subdir N'$(Share)';
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  MilkTrack';
BACKUP DATABASE MilkTrack TO
     DISK = N'$(Share)\MilkTrack_seed_1.bak',
     DISK = N'$(Share)\MilkTrack_seed_2.bak',
     DISK = N'$(Share)\MilkTrack_seed_3.bak',
     DISK = N'$(Share)\MilkTrack_seed_4.bak',
     DISK = N'$(Share)\MilkTrack_seed_5.bak',
     DISK = N'$(Share)\MilkTrack_seed_6.bak',
     DISK = N'$(Share)\MilkTrack_seed_7.bak',
     DISK = N'$(Share)\MilkTrack_seed_8.bak'
WITH COPY_ONLY, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  ProducerPay';
BACKUP DATABASE ProducerPay TO
     DISK = N'$(Share)\ProducerPay_seed_1.bak',
     DISK = N'$(Share)\ProducerPay_seed_2.bak',
     DISK = N'$(Share)\ProducerPay_seed_3.bak',
     DISK = N'$(Share)\ProducerPay_seed_4.bak',
     DISK = N'$(Share)\ProducerPay_seed_5.bak',
     DISK = N'$(Share)\ProducerPay_seed_6.bak',
     DISK = N'$(Share)\ProducerPay_seed_7.bak',
     DISK = N'$(Share)\ProducerPay_seed_8.bak'
WITH COPY_ONLY, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  LotTrace';
BACKUP DATABASE LotTrace TO
     DISK = N'$(Share)\LotTrace_seed_1.bak',
     DISK = N'$(Share)\LotTrace_seed_2.bak',
     DISK = N'$(Share)\LotTrace_seed_3.bak',
     DISK = N'$(Share)\LotTrace_seed_4.bak',
     DISK = N'$(Share)\LotTrace_seed_5.bak',
     DISK = N'$(Share)\LotTrace_seed_6.bak',
     DISK = N'$(Share)\LotTrace_seed_7.bak',
     DISK = N'$(Share)\LotTrace_seed_8.bak'
WITH COPY_ONLY, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
GO
PRINT 'Seed backups complete. C. Guzman now copies them to X:\Seed on FRDSQL11 and FRDSQL12.';
GO
```

## scripts/06\_prep\_FRDSQL11\_FRDSQL12\_tier1\_seed\_restore.sql

[Open the file](output/scripts/06_prep_FRDSQL11_FRDSQL12_tier1_seed_restore.sql) · SQL code, 9 KB

```
/* ==============================================================================================
   06_prep_FRDSQL11_FRDSQL12_tier1_seed_restore.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11 and then FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        9 June from about 22:50 on FRDSQL11 and 10 June on FRDSQL12, when the files have arrived in X:\Seed. Also for rehearsals 3 and 4
   Run by      F. Luna
   Allow       3 h 01 min on FRDSQL11 (56 + 24 + 101, rehearsal 2). FRDSQL12 has not been timed
   Purpose     Restores the three seed backups and leaves them restoring. Both servers then
               follow FRDSQL01 from the log backups it already takes. Run on FRDSQL11, then
               on FRDSQL12.
   Stop if     a restore fails with message 33111 (certificate) or the log shipping restore
               job reports a gap.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)', N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF NOT EXISTS (SELECT 1 FROM sys.certificates WHERE name = N'FRD_TDE_2021') THROW 51040, 'TDE certificate missing. Run script 03 first.', 1;
GO
/* Remove log shipping left over from a rehearsal */
DECLARE @d sysname, @p sysname, @s sysname;
DECLARE a CURSOR LOCAL STATIC FOR SELECT secondary_database FROM msdb.dbo.log_shipping_secondary_databases;
OPEN a; FETCH NEXT FROM a INTO @d;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC master.dbo.sp_delete_log_shipping_secondary_database @secondary_database = @d; FETCH NEXT FROM a INTO @d; END;
CLOSE a; DEALLOCATE a;
DECLARE b CURSOR LOCAL STATIC FOR SELECT primary_server, primary_database FROM msdb.dbo.log_shipping_secondary;
OPEN b; FETCH NEXT FROM b INTO @p, @d;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC master.dbo.sp_delete_log_shipping_secondary_primary @primary_server = @p, @primary_database = @d; FETCH NEXT FROM b INTO @p, @d; END;
CLOSE b; DEALLOCATE b;
DECLARE e CURSOR LOCAL STATIC FOR SELECT p.primary_database, s.secondary_server FROM msdb.dbo.log_shipping_primary_databases p JOIN msdb.dbo.log_shipping_primary_secondaries s ON s.primary_id = p.primary_id;
OPEN e; FETCH NEXT FROM e INTO @d, @s;
WHILE @@FETCH_STATUS = 0
BEGIN
    EXEC master.dbo.sp_delete_log_shipping_primary_secondary @primary_database = @d, @secondary_server = @s, @secondary_database = @d;
    EXEC master.dbo.sp_delete_log_shipping_primary_database @database = @d;
    FETCH NEXT FROM e INTO @d, @s;
END;
CLOSE e; DEALLOCATE e;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  MilkTrack';
IF DATABASEPROPERTYEX(N'MilkTrack', 'Status') = N'ONLINE' ALTER DATABASE MilkTrack SET OFFLINE WITH ROLLBACK IMMEDIATE;      -- left from a rehearsal
RESTORE DATABASE MilkTrack FROM
     DISK = N'X:\Seed\MilkTrack_seed_1.bak',
     DISK = N'X:\Seed\MilkTrack_seed_2.bak',
     DISK = N'X:\Seed\MilkTrack_seed_3.bak',
     DISK = N'X:\Seed\MilkTrack_seed_4.bak',
     DISK = N'X:\Seed\MilkTrack_seed_5.bak',
     DISK = N'X:\Seed\MilkTrack_seed_6.bak',
     DISK = N'X:\Seed\MilkTrack_seed_7.bak',
     DISK = N'X:\Seed\MilkTrack_seed_8.bak'
WITH MOVE N'MilkTrack_Primary' TO N'E:\SQLData\MilkTrack.mdf',
     MOVE N'MilkTrack_Data1' TO N'E:\SQLData\MilkTrack_1.ndf',
     MOVE N'MilkTrack_Data2' TO N'E:\SQLData\MilkTrack_2.ndf',
     MOVE N'MilkTrack_Images' TO N'E:\SQLData\MilkTrack_Img.ndf',
     MOVE N'MilkTrack_Log' TO N'L:\SQLLog\MilkTrack_log.ldf',
     NORECOVERY, REPLACE, CHECKSUM, STATS = 10;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  ProducerPay';
IF DATABASEPROPERTYEX(N'ProducerPay', 'Status') = N'ONLINE' ALTER DATABASE ProducerPay SET OFFLINE WITH ROLLBACK IMMEDIATE;      -- left from a rehearsal
RESTORE DATABASE ProducerPay FROM
     DISK = N'X:\Seed\ProducerPay_seed_1.bak',
     DISK = N'X:\Seed\ProducerPay_seed_2.bak',
     DISK = N'X:\Seed\ProducerPay_seed_3.bak',
     DISK = N'X:\Seed\ProducerPay_seed_4.bak',
     DISK = N'X:\Seed\ProducerPay_seed_5.bak',
     DISK = N'X:\Seed\ProducerPay_seed_6.bak',
     DISK = N'X:\Seed\ProducerPay_seed_7.bak',
     DISK = N'X:\Seed\ProducerPay_seed_8.bak'
WITH MOVE N'PPAY_dat' TO N'E:\SQLData\ProducerPay.mdf',
     MOVE N'PPAY_log' TO N'L:\SQLLog\ProducerPay_log.ldf',
     NORECOVERY, REPLACE, CHECKSUM, STATS = 10;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  LotTrace';
IF DATABASEPROPERTYEX(N'LotTrace', 'Status') = N'ONLINE' ALTER DATABASE LotTrace SET OFFLINE WITH ROLLBACK IMMEDIATE;      -- left from a rehearsal
RESTORE DATABASE LotTrace FROM
     DISK = N'X:\Seed\LotTrace_seed_1.bak',
     DISK = N'X:\Seed\LotTrace_seed_2.bak',
     DISK = N'X:\Seed\LotTrace_seed_3.bak',
     DISK = N'X:\Seed\LotTrace_seed_4.bak',
     DISK = N'X:\Seed\LotTrace_seed_5.bak',
     DISK = N'X:\Seed\LotTrace_seed_6.bak',
     DISK = N'X:\Seed\LotTrace_seed_7.bak',
     DISK = N'X:\Seed\LotTrace_seed_8.bak'
WITH MOVE N'LotTrace_Primary' TO N'E:\SQLData\LotTrace.mdf',
     MOVE N'LotTrace_Mv2020' TO N'E:\SQLData\LotTrace_Mv2020.ndf',
     MOVE N'LotTrace_Mv2021' TO N'E:\SQLData\LotTrace_Mv2021.ndf',
     MOVE N'LotTrace_Mv2022' TO N'E:\SQLData\LotTrace_Mv2022.ndf',
     MOVE N'LotTrace_Mv2023' TO N'E:\SQLData\LotTrace_Mv2023.ndf',
     MOVE N'LotTrace_Mv2024' TO N'E:\SQLData\LotTrace_Mv2024.ndf',
     MOVE N'LotTrace_Mv2025' TO N'E:\SQLData\LotTrace_Mv2025.ndf',
     MOVE N'LotTrace_Mv2026' TO N'E:\SQLData\LotTrace_Mv2026.ndf',
     MOVE N'LotTrace_Idx' TO N'E:\SQLData\LotTrace_Idx.ndf',
     MOVE N'LotTrace_Log' TO N'L:\SQLLog\LotTrace_log.ldf',
     NORECOVERY, REPLACE, CHECKSUM, STATS = 10;
GO
/* Log shipping secondaries. They read the log backups that FRDSQL01 already takes every 15 minutes. Nothing changes on FRDSQL01. */
DECLARE @db sysname, @src nvarchar(500), @cj sysname, @rj sysname, @cid uniqueidentifier, @rid uniqueidentifier, @sec uniqueidentifier, @sch int, @sn sysname, @p sysname = N'$(OldServer)';
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT primary_database, backup_share FROM DBAdmin.cr0117.LogShipping;
OPEN c; FETCH NEXT FROM c INTO @db, @src;
WHILE @@FETCH_STATUS = 0
BEGIN
    SELECT @cj = N'LSCopy_' + @p + N'_' + @db, @rj = N'LSRestore_' + @p + N'_' + @db, @cid = NULL, @rid = NULL, @sec = NULL;
    EXEC master.dbo.sp_add_log_shipping_secondary_primary @primary_server = @p, @primary_database = @db,
         @backup_source_directory = @src, @backup_destination_directory = N'X:\LSCopy', @copy_job_name = @cj, @restore_job_name = @rj,
         @file_retention_period = 4320, @overwrite = 1, @copy_job_id = @cid OUTPUT, @restore_job_id = @rid OUTPUT, @secondary_id = @sec OUTPUT;
    EXEC master.dbo.sp_add_log_shipping_secondary_database @secondary_database = @db, @primary_server = @p, @primary_database = @db,
         @restore_delay = 0, @restore_mode = 0, @disconnect_users = 0, @restore_threshold = 60, @threshold_alert_enabled = 1,
         @history_retention_period = 20160, @overwrite = 1;
    SET @sn = N'Every 15 min copy ' + @db;

… (the rest is in the original file)
```

## scripts/07\_prep\_FRDSQL01\_lottrace\_noexpand.sql

[Open the file](output/scripts/07_prep_FRDSQL01_lottrace_noexpand.sql) · SQL code, 4 KB

```
/* ==============================================================================================
   07_prep_FRDSQL01_lottrace_noexpand.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Wednesday 10 June 2026, 14:00 (no freeze). Earlier on the rehearsal copy
   Run by      F. Luna. Checked by T. Brooks
   Allow       2 minutes
   Purpose     Adds WITH (NOEXPAND) where procedures read the lot balance view. Enterprise
               Edition finds the view index by itself. Standard Edition does not, and every
               handheld scan would add up movements from InventoryMovement (413 million
               rows). Results are the same on either edition, so the change is made and
               proved on FRDSQL01 first.
   Stop if     the last query returns a procedure. It needs the same correction before the
               move.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar Action "APPLY"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF N'$(Action)' NOT IN (N'APPLY', N'REVERT') BEGIN RAISERROR('Action must be APPLY or REVERT.', 16, 1); SET NOEXEC ON; END;
GO
USE LotTrace;
GO
DECLARE @x nvarchar(40) = IIF(N'$(Action)' = N'APPLY', N' WITH (NOEXPAND)', N''), @sql nvarchar(max);
SET @sql = N'
ALTER PROCEDURE dbo.usp_GetLotBalance @LotId bigint
AS
/* Called by every handheld scan. NOEXPAND: CR-2026-0117, needed on Standard Edition */
SET NOCOUNT ON;
SELECT b.LocationId, b.QtyLb, b.Cases
FROM   dbo.vwLotBalance b' + @x + N'
WHERE  b.LotId = @LotId AND b.Cases <> 0;';
EXEC sys.sp_executesql @sql;
SET @sql = N'
ALTER PROCEDURE dbo.usp_ReleaseLot @LotId bigint, @ReleasedBy int
AS
/* NOEXPAND: CR-2026-0117, needed on Standard Edition */
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @cases int;
IF EXISTS (SELECT 1 FROM dbo.LotHold WHERE LotId = @LotId AND ClearedAt IS NULL)
    THROW 50210, ''Lot is on hold'', 1;
SELECT @cases = SUM(b.Cases) FROM dbo.vwLotBalance b' + @x + N' WHERE b.LotId = @LotId;
IF ISNULL(@cases, 0) = 0 THROW 50211, ''Lot has no balance'', 1;
UPDATE dbo.Lot SET StatusCode = ''RL'', ReleasedAt = SYSDATETIME(), ReleasedBy = @ReleasedBy, ReleasedCases = @cases WHERE LotId = @LotId;';
EXEC sys.sp_executesql @sql;
SET @sql = N'
ALTER PROCEDURE rpt.usp_HoldAging
AS
/* NOEXPAND: CR-2026-0117, needed on Standard Edition */
SET NOCOUNT ON;
SELECT h.HoldReason, COUNT(*) AS Lots, SUM(b.Cases) AS Cases, MAX(DATEDIFF(DAY, h.PlacedAt, SYSDATETIME())) AS OldestDays
FROM   dbo.LotHold h JOIN dbo.vwLotBalance b' + @x + N' ON b.LotId = h.LotId
WHERE  h.ClearedAt IS NULL GROUP BY h.HoldReason;';
EXEC sys.sp_executesql @sql;
GO
/* Proof: a busy lot, and the reads of the last call. Baseline is 9 logical reads. */
DECLARE @lot bigint = (SELECT TOP (1) LotId FROM dbo.InventoryMovement WHERE MovedAt > DATEADD(HOUR, -6, SYSDATETIME()) ORDER BY MovedAt DESC);
EXEC dbo.usp_GetLotBalance @LotId = @lot;
SELECT last_logical_reads, last_elapsed_time AS last_elapsed_us FROM sys.dm_exec_procedure_stats WHERE database_id = DB_ID() AND object_id = OBJECT_ID(N'dbo.usp_GetLotBalance');
SELECT QUOTENAME(OBJECT_SCHEMA_NAME(object_id)) + N'.' + QUOTENAME(OBJECT_NAME(object_id)) AS still_without_noexpand
FROM   sys.sql_modules WHERE definition LIKE N'%vwLotBalance%' AND definition NOT LIKE N'%NOEXPAND%' AND object_id <> OBJECT_ID(N'dbo.vwLotBalance');   -- expect no rows
GO
```

## scripts/08\_prep\_FRDSQL01\_friodw\_full\_backup.sql

[Open the file](output/scripts/08_prep_FRDSQL01_friodw_full_backup.sql) · SQL code, 2 KB

```
/* ==============================================================================================
   08_prep_FRDSQL01_friodw_full_backup.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Thursday 18 June 2026, 12:00 (no freeze)
   Run by      F. Luna
   Allow       2 h 20 min (rehearsal 2)
   Purpose     Full backup of FrioDW in 8 files. It is the base for the differential of
               Saturday 20 June. FrioDW has no differential job, so no other backup depends
               on the old base. FrioDW stays in SIMPLE recovery.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

BACKUP DATABASE FrioDW TO
     DISK = N'$(Share)\FrioDW_full_1.bak',
     DISK = N'$(Share)\FrioDW_full_2.bak',
     DISK = N'$(Share)\FrioDW_full_3.bak',
     DISK = N'$(Share)\FrioDW_full_4.bak',
     DISK = N'$(Share)\FrioDW_full_5.bak',
     DISK = N'$(Share)\FrioDW_full_6.bak',
     DISK = N'$(Share)\FrioDW_full_7.bak',
     DISK = N'$(Share)\FrioDW_full_8.bak'
WITH INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 5;
PRINT 'FrioDW full backup complete. C. Guzman now copies it to X:\Seed on FRDSQL11. Take no other full backup of FrioDW before script 11.';
GO
```

## scripts/09\_prep\_FRDSQL11\_friodw\_full\_restore.sql

[Open the file](output/scripts/09_prep_FRDSQL11_friodw_full_restore.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   09_prep_FRDSQL11_friodw_full_restore.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Thursday 18 June 2026, about 16:40, when the files are in X:\Seed (copy 2 h 17 min)
   Run by      F. Luna
   Allow       2 h 48 min (rehearsal 2)
   Purpose     Restores the full backup of FrioDW and leaves it restoring, ready for the
               differential.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF DATABASEPROPERTYEX(N'FrioDW', 'Status') = N'ONLINE' ALTER DATABASE FrioDW SET OFFLINE WITH ROLLBACK IMMEDIATE;      -- left from a rehearsal
RESTORE DATABASE FrioDW FROM
     DISK = N'X:\Seed\FrioDW_full_1.bak',
     DISK = N'X:\Seed\FrioDW_full_2.bak',
     DISK = N'X:\Seed\FrioDW_full_3.bak',
     DISK = N'X:\Seed\FrioDW_full_4.bak',
     DISK = N'X:\Seed\FrioDW_full_5.bak',
     DISK = N'X:\Seed\FrioDW_full_6.bak',
     DISK = N'X:\Seed\FrioDW_full_7.bak',
     DISK = N'X:\Seed\FrioDW_full_8.bak'
WITH MOVE N'FrioDW_Primary' TO N'J:\SQLDataDW\FrioDW.mdf',
     MOVE N'FrioDW_F1' TO N'J:\SQLDataDW\FrioDW_F1.ndf',
     MOVE N'FrioDW_F2' TO N'J:\SQLDataDW\FrioDW_F2.ndf',
     MOVE N'FrioDW_F3' TO N'J:\SQLDataDW\FrioDW_F3.ndf',
     MOVE N'FrioDW_F4' TO N'J:\SQLDataDW\FrioDW_F4.ndf',
     MOVE N'FrioDW_F5' TO N'J:\SQLDataDW\FrioDW_F5.ndf',
     MOVE N'FrioDW_F6' TO N'J:\SQLDataDW\FrioDW_F6.ndf',
     MOVE N'FrioDW_F7' TO N'J:\SQLDataDW\FrioDW_F7.ndf',
     MOVE N'FrioDW_F8' TO N'J:\SQLDataDW\FrioDW_F8.ndf',
     MOVE N'FrioDW_Log' TO N'L:\SQLLog\FrioDW_log.ldf',
     NORECOVERY, REPLACE, CHECKSUM, STATS = 5;
PRINT 'FrioDW is restoring and waits for the differential on Saturday.';
GO
```

## scripts/10\_prep\_readiness\_check.sql

[Open the file](output/scripts/10_prep_readiness_check.sql) · SQL code, 6 KB

```
/* ==============================================================================================
   10_prep_readiness_check.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01 and then FRDSQL11 and then FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Thursday 18 June 2026, 14:00, and Saturday 20 June, 21:30
   Run by      T. Brooks
   Allow       2 minutes on each server
   Purpose     Go or no-go facts for each server in one table. Changes nothing. Run on
               FRDSQL01, FRDSQL11 and FRDSQL12.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
:setvar CutoverDate "2026-06-21"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)', N'$(NewServer)', N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

DECLARE @me sysname = CAST(SERVERPROPERTY('MachineName') AS sysname), @cut datetime = '$(CutoverDate)';
CREATE TABLE #c (Item nvarchar(120), Found nvarchar(300), Result varchar(5));
IF @me = N'$(OldServer)'
BEGIN
    /* DBS-07 4.2: full CHECKDB within seven days before the change. The Sunday 13:30 job runs the full check. */
    INSERT #c SELECT N'Last clean CHECKDB, ' + name, CONVERT(nvarchar(30), CAST(DATABASEPROPERTYEX(name, 'LastGoodCheckDbTime') AS datetime), 120),
           IIF(CAST(DATABASEPROPERTYEX(name, 'LastGoodCheckDbTime') AS datetime) >= DATEADD(DAY, -7, @cut), 'PASS', 'FAIL')
    FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW');
    INSERT #c SELECT N'Last log backup, ' + d.name, CONVERT(nvarchar(30), MAX(b.backup_finish_date), 120), IIF(MAX(b.backup_finish_date) > DATEADD(MINUTE, -20, GETDATE()), 'PASS', 'FAIL')
    FROM sys.databases d LEFT JOIN msdb.dbo.backupset b ON b.database_name = d.name AND b.type = 'L' WHERE d.name IN (N'MilkTrack', N'ProducerPay', N'LotTrace') GROUP BY d.name;
    INSERT #c SELECT N'Lot balance code corrected (script 07)', CAST(COUNT(*) AS nvarchar(10)) + N' modules without NOEXPAND', IIF(COUNT(*) = 0, 'PASS', 'FAIL')
    FROM LotTrace.sys.sql_modules WHERE definition LIKE N'%vwLotBalance%' AND definition NOT LIKE N'%NOEXPAND%' AND definition NOT LIKE N'%CREATE VIEW dbo.vwLotBalance%';
    INSERT #c SELECT N'Open transaction older than 30 minutes', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 0, 'PASS', 'WARN') FROM sys.dm_tran_active_transactions t JOIN sys.dm_tran_session_transactions s ON s.transaction_id = t.transaction_id WHERE s.is_user_transaction = 1 AND t.transaction_begin_time < DATEADD(MINUTE, -30, GETDATE());
END
ELSE
BEGIN
    DECLARE @want int = IIF(@me = N'$(NewServer)', 16, 8), @on int = (SELECT COUNT(*) FROM sys.dm_os_schedulers WHERE status = N'VISIBLE ONLINE');
    INSERT #c VALUES (N'Cores in use by SQL Server', CAST(@on AS nvarchar(10)), IIF(@on = @want, 'PASS', 'FAIL'));
    INSERT #c VALUES (N'Edition and build', CAST(SERVERPROPERTY('Edition') AS nvarchar(60)) + N' ' + CAST(SERVERPROPERTY('ProductVersion') AS nvarchar(30)), IIF(CAST(SERVERPROPERTY('Edition') AS nvarchar(60)) LIKE N'Standard%', 'PASS', 'FAIL'));
    INSERT #c SELECT N'TDE certificate', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 1, 'PASS', 'FAIL') FROM master.sys.certificates WHERE name = N'FRD_TDE_2021';
    INSERT #c SELECT N'Scale parser trusted', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) >= 1, 'PASS', 'FAIL') FROM sys.trusted_assemblies t JOIN DBAdmin.cr0117.TrustedAssembly c ON c.hash_sha2_512 = t.[hash];
    INSERT #c SELECT N'Copy of ' + v.n, ISNULL(d.state_desc, N'missing'), IIF(d.state_desc = N'RESTORING' OR (v.n = N'FrioDW' AND d.state_desc = N'ONLINE'), 'PASS', IIF(v.n = N'FrioDW', IIF(@me = N'$(NewServer)', 'WARN', 'n/a'), 'FAIL'))      -- FrioDW arrives on Thursday evening
    FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace'), (N'FrioDW')) v(n) LEFT JOIN sys.databases d ON d.name = v.n;
    INSERT #c SELECT N'Log shipping behind, ' + secondary_database, CONCAT(DATEDIFF(MINUTE, last_restored_date, GETDATE()), N' min, latency ', last_restored_latency, N' min'),
           IIF(DATEDIFF(MINUTE, last_restored_date, GETDATE()) <= 45 AND last_restored_latency <= 45, 'PASS', 'FAIL') FROM msdb.dbo.log_shipping_monitor_secondary WHERE primary_server = N'$(OldServer)';
    INSERT #c SELECT N'Logins missing', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 0, 'PASS', 'FAIL') FROM DBAdmin.cr0117.Logins l WHERE NOT EXISTS (SELECT 1 FROM sys.server_principals p WHERE p.name = l.name COLLATE DATABASE_DEFAULT AND p.sid = l.sid);
    INSERT #c SELECT N'Jobs missing', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 0, 'PASS', 'FAIL') FROM DBAdmin.cr0117.Jobs j WHERE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobs s WHERE s.name = j.name COLLATE DATABASE_DEFAULT);
    INSERT #c SELECT N'Business jobs enabled too early', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 0, 'PASS', 'FAIL') FROM msdb.dbo.sysjobs s JOIN DBAdmin.cr0117.Jobs j ON j.name = s.name COLLATE DATABASE_DEFAULT WHERE s.enabled = 1;
    INSERT #c SELECT N'Free space on ' + v.volume_mount_point, CONCAT(MIN(v.available_bytes) / 1073741824, N' GB'), IIF(MIN(v.available_bytes) / 1073741824 > 50, 'PASS', 'FAIL')
    FROM sys.master_files f CROSS APPLY sys.dm_os_volume_stats(f.database_id, f.file_id) v GROUP BY v.volume_mount_point;
END;
SELECT @me AS Server, * FROM #c ORDER BY CASE Result WHEN 'FAIL' THEN 0 WHEN 'WARN' THEN 1 ELSE 2 END, Item;
IF EXISTS (SELECT 1 FROM #c WHERE Result = 'FAIL') PRINT 'NOT READY. Every FAIL must be cleared or accepted by N. Pruitt.'; ELSE PRINT 'READY.';
GO
```

## scripts/11\_cut\_FRDSQL01\_friodw\_differential.sql

[Open the file](output/scripts/11_cut_FRDSQL01_friodw_differential.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   11_cut_FRDSQL01_friodw_differential.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Saturday 20 June 2026, 07:00, after the nightly load and the 06:15 extracts have finished
   Run by      C. Guzman
   Allow       38 minutes (rehearsal 2)
   Purpose     Takes the differential of FrioDW. Readers carry on undisturbed on FRDSQL01.
               Stops the index, statistics and nightly load jobs for the night so that the
               last log backups stay small.
   Stop if     a DW job is still running, or the backup fails. If the weekend is called off,
               run script 33 with WeekendCancelled set to YES: it only turns the jobs on
               again.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a JOIN msdb.dbo.sysjobs j ON j.job_id = a.job_id
           WHERE a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions) AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL AND j.name LIKE N'DW - %')
BEGIN RAISERROR('A DW job is still running. Wait for it and run again.', 16, 1); SET NOEXEC ON; END;
GO
DECLARE @j sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM msdb.dbo.sysjobs WHERE enabled = 1 AND (name LIKE N'DBA - Index maintenance%' OR name IN (N'DBA - Statistics', N'DW - Nightly load', N'DW - Refresh extracts', N'DW - Columnstore reorganize'));
OPEN c; FETCH NEXT FROM c INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 0; PRINT 'Disabled: ' + @j; FETCH NEXT FROM c INTO @j; END;
CLOSE c; DEALLOCATE c;
GO
BACKUP DATABASE FrioDW TO DISK = N'$(Share)\FrioDW_diff.bak' WITH DIFFERENTIAL, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
PRINT 'Differential complete. Copy it to X:\Seed on FRDSQL11.';
GO
```

## scripts/12\_cut\_FRDSQL11\_friodw\_online.sql

[Open the file](output/scripts/12_cut_FRDSQL11_friodw_online.sql) · SQL code, 4 KB

```
/* ==============================================================================================
   12_cut_FRDSQL11_friodw_online.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Saturday 20 June 2026, 07:38, as soon as FrioDW_diff.bak is in X:\Seed
   Run by      C. Guzman. T. Brooks checks the result at 10:45
   Allow       2 h 04 min (copy and restore 47, recovery 6, physical check 71, rehearsal 2)
   Purpose     Brings FrioDW online on FRDSQL11 and checks it. Installs the procedures that
               let the nightly load write the dispatch plan first. Users still read FRDSQL01.
   Stop if     CHECKDB reports an error. Keep the messages and call T. Brooks.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

RESTORE DATABASE FrioDW FROM DISK = N'X:\Seed\FrioDW_diff.bak' WITH NORECOVERY, CHECKSUM, STATS = 10;
RESTORE DATABASE FrioDW WITH RECOVERY;
GO
DBCC CHECKDB (N'FrioDW') WITH PHYSICAL_ONLY, NO_INFOMSGS;      -- DBS-07 4.2
GO
DECLARE @o sysname, @sql nvarchar(max);
SELECT @o = owner_name FROM DBAdmin.cr0117.DatabaseInfo WHERE name = N'FrioDW';
SET @sql = N'ALTER AUTHORIZATION ON DATABASE::FrioDW TO ' + QUOTENAME(@o) + N';';      -- same owner as today, so cross-database access does not widen
EXEC sys.sp_executesql @sql;
ALTER DATABASE FrioDW SET TRUSTWORTHY OFF;
ALTER DATABASE FrioDW SET QUERY_STORE = ON (OPERATION_MODE = READ_WRITE, QUERY_CAPTURE_MODE = AUTO, MAX_STORAGE_SIZE_MB = 4096, CLEANUP_POLICY = (STALE_QUERY_THRESHOLD_DAYS = 60));
GO
USE FrioDW;
GO
/* The dispatch plan on its own. Same rule as in etl.usp_CloseLoad: 28-day average by route. Safe to repeat. */
CREATE OR ALTER PROCEDURE etl.usp_WriteDispatchPlan @LoadDate date
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
BEGIN TRAN;
    DELETE dbo.DispatchPlan WHERE PlanDate = DATEADD(DAY, 1, @LoadDate);
    INSERT dbo.DispatchPlan (PlanDate, RouteId, ExpectedLb, GeneratedAt)
    SELECT DATEADD(DAY, 1, @LoadDate), RouteKey, AVG(NetLb * 1.0), SYSDATETIME() FROM dbo.FactIntake
    WHERE  DateKey > CONVERT(int, CONVERT(char(8), DATEADD(DAY, -28, @LoadDate), 112)) GROUP BY RouteKey;
    IF @@ROWCOUNT = 0 THROW 51050, 'Dispatch plan would be empty', 1;
COMMIT;
GO
/* First step of job DW - Nightly load. If the intake load fails, the plan is still written from the days already loaded. */
CREATE OR ALTER PROCEDURE etl.usp_DispatchPlanFirst @LoadDate date
AS
SET NOCOUNT ON;
IF EXISTS (SELECT 1 FROM dbo.DispatchPlan WHERE PlanDate = DATEADD(DAY, 1, @LoadDate)) RETURN;      -- a plan that is already on the board is not changed
DECLARE @err nvarchar(2048);
BEGIN TRY
    EXEC etl.usp_LoadDimProducer;
    EXEC etl.usp_LoadFactIntake @LoadDate = @LoadDate;
END TRY
BEGIN CATCH
    SET @err = N'Intake load failed, plan written from earlier days: ' + ERROR_MESSAGE();
    IF @@TRANCOUNT > 0 ROLLBACK;
END CATCH;
EXEC etl.usp_WriteDispatchPlan @LoadDate = @LoadDate;
IF @err IS NOT NULL THROW 51051, @err, 1;
GO
/* As before, but it does not write the plan a second time */
ALTER PROCEDURE etl.usp_CloseLoad @LoadDate date
AS
SET NOCOUNT ON;
UPDATE etl.LoadControl SET FinishedAt = SYSDATETIME(), StatusCode = 'OK' WHERE LoadDate = @LoadDate;
IF NOT EXISTS (SELECT 1 FROM dbo.DispatchPlan WHERE PlanDate = DATEADD(DAY, 1, @LoadDate))
    EXEC etl.usp_WriteDispatchPlan @LoadDate = @LoadDate;
GO
IF USER_ID(N'FRD\svc_dwload') IS NOT NULL GRANT EXECUTE ON SCHEMA::etl TO [FRD\svc_dwload];
GO
SELECT name, state_desc, compatibility_level, recovery_model_desc, SUSER_SNAME(owner_sid) AS owner FROM sys.databases WHERE name = N'FrioDW';      -- ONLINE, 130, SIMPLE
PRINT 'FrioDW is online on FRDSQL11 and its physical check is clean.';
GO
```

## scripts/13\_cut\_FRDSQL01\_dispatch\_plan.sql

[Open the file](output/scripts/13_cut_FRDSQL01_dispatch_plan.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   13_cut_FRDSQL01_dispatch_plan.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Saturday 20 June 2026, 22:30
   Run by      T. Brooks
   Allow       42 minutes (4 + 33 + 5, production average of February)
   Purpose     Writes the dispatch plan for Sunday before the outage starts, because the
               01:30 load cannot run during it. The load procedure deletes the day before it
               inserts, so the full load of Saturday can follow later without duplicates.
   Stop if     the number of routes is zero or far from the day before. Do not start the
               outage without a plan on paper for A. Freeman.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar CutoverDate "2026-06-21"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

USE FrioDW;
DECLARE @plan date = '$(CutoverDate)', @load date = DATEADD(DAY, -1, CAST('$(CutoverDate)' AS date));
IF EXISTS (SELECT 1 FROM dbo.DispatchPlan WHERE PlanDate = @plan) BEGIN RAISERROR('A plan for this date exists already. Go on with script 14.', 16, 1); SET NOEXEC ON; END;
EXEC etl.usp_LoadDimProducer;
EXEC etl.usp_LoadFactIntake @LoadDate = @load;
INSERT dbo.DispatchPlan (PlanDate, RouteId, ExpectedLb, GeneratedAt)
SELECT @plan, RouteKey, AVG(NetLb * 1.0), SYSDATETIME() FROM dbo.FactIntake
WHERE  DateKey > CONVERT(int, CONVERT(char(8), DATEADD(DAY, -28, @load), 112)) GROUP BY RouteKey;
GO
DECLARE @plan date = '$(CutoverDate)';
SELECT COUNT(*) AS Routes, SUM(ExpectedLb) AS ExpectedLb FROM FrioDW.dbo.DispatchPlan WHERE PlanDate = @plan;                          -- compare with the day before
SELECT COUNT(*) AS RoutesDayBefore, SUM(ExpectedLb) AS ExpectedLb FROM FrioDW.dbo.DispatchPlan WHERE PlanDate = DATEADD(DAY, -1, @plan);
SELECT RouteId, ExpectedLb FROM FrioDW.dbo.DispatchPlan WHERE PlanDate = @plan ORDER BY RouteId;                                       -- print this and give it to A. Freeman
GO
```

## scripts/14\_cut\_FRDSQL11\_dispatch\_plan\_copy.sql

[Open the file](output/scripts/14_cut_FRDSQL11_dispatch_plan_copy.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   14_cut_FRDSQL11_dispatch_plan_copy.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Saturday 20 June 2026, 23:15. Run it in a remote desktop session on FRDSQL11, so that the sign-in passes to FRDSQL01
   Run by      T. Brooks
   Allow       5 minutes
   Purpose     Copies the Sunday plan to FrioDW on FRDSQL11, so that the board has it when
               the alias moves. Then compares row counts of every FrioDW table on both
               servers.
   Stop if     a table other than FactIntake or DimProducer differs. Something else writes to
               FrioDW: find it before midnight, or copy those rows.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
:setvar CutoverDate "2026-06-21"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF NOT EXISTS (SELECT 1 FROM sys.servers WHERE name = N'CR0117_OLD')
BEGIN
    EXEC sys.sp_addlinkedserver @server = N'CR0117_OLD', @srvproduct = N'', @provider = N'MSOLEDBSQL', @datasrc = N'$(OldServer)';
    EXEC sys.sp_addlinkedsrvlogin @rmtsrvname = N'CR0117_OLD', @useself = 'true', @locallogin = NULL;
END;
GO
USE FrioDW;
SET XACT_ABORT ON;
SELECT RouteId, ExpectedLb, GeneratedAt INTO #p FROM CR0117_OLD.FrioDW.dbo.DispatchPlan WHERE PlanDate = '$(CutoverDate)';
IF @@ROWCOUNT = 0 THROW 51060, 'No plan for this date on FRDSQL01. Run script 13 first.', 1;
BEGIN TRAN;
    DELETE dbo.DispatchPlan WHERE PlanDate = '$(CutoverDate)';
    INSERT dbo.DispatchPlan (PlanDate, RouteId, ExpectedLb, GeneratedAt) SELECT '$(CutoverDate)', RouteId, ExpectedLb, GeneratedAt FROM #p;
COMMIT;
SELECT COUNT(*) AS Routes, SUM(ExpectedLb) AS ExpectedLb FROM dbo.DispatchPlan WHERE PlanDate = '$(CutoverDate)';      -- same figures as script 13
GO
/* Anything written to FrioDW on FRDSQL01 since the differential shows here. Expected: FactIntake only, and perhaps a new producer in DimProducer. */
WITH n AS (SELECT s.name + N'.' + t.name AS tbl, SUM(p.rows) AS r FROM sys.tables t JOIN sys.schemas s ON s.schema_id = t.schema_id JOIN sys.partitions p ON p.object_id = t.object_id AND p.index_id IN (0, 1) GROUP BY s.name, t.name),
     o AS (SELECT s.name + N'.' + t.name AS tbl, SUM(p.rows) AS r FROM CR0117_OLD.FrioDW.sys.tables t JOIN CR0117_OLD.FrioDW.sys.schemas s ON s.schema_id = t.schema_id JOIN CR0117_OLD.FrioDW.sys.partitions p ON p.object_id = t.object_id AND p.index_id IN (0, 1) GROUP BY s.name, t.name)
SELECT COALESCE(n.tbl, o.tbl) AS TableName, o.r AS RowsOld, n.r AS RowsNew, o.r - n.r AS Difference
FROM n FULL JOIN o ON o.tbl = n.tbl WHERE ISNULL(n.r, -1) <> ISNULL(o.r, -1) ORDER BY 1;
GO
```

## scripts/15\_cut\_FRDSQL01\_stop\_jobs.sql

[Open the file](output/scripts/15_cut_FRDSQL01_stop_jobs.sql) · SQL code, 4 KB

```
/* ==============================================================================================
   15_cut_FRDSQL01_stop_jobs.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 00:00, when A. Freeman confirms that the scale house is on paper
   Run by      T. Brooks. Checked by C. Guzman
   Allow       2 minutes (inside the 20 minutes of the stop step)
   Purpose     Takes one more ordinary log backup of each Tier 1 database, then disables
               every Agent job on FRDSQL01.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

CREATE OR ALTER PROCEDURE #RunJob @Job sysname
AS
BEGIN
    /* Starts an Agent job, waits for it to end and fails if it failed. */
    SET NOCOUNT ON;
    DECLARE @id uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Job),
            @since datetime = DATEADD(SECOND, -2, GETDATE()), @last int, @status int, @msg nvarchar(400), @n int = 0;
    IF @id IS NULL BEGIN SET @msg = N'Job not found: ' + @Job; THROW 51001, @msg, 1; END;
    /* let a run that is already in progress finish */
    WHILE EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a
                  WHERE a.job_id = @id AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
                    AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
        WAITFOR DELAY '00:00:03';
    SELECT @last = ISNULL(MAX(instance_id), 0) FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0;
    EXEC msdb.dbo.sp_start_job @job_id = @id, @output_flag = 0;
    WHILE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0 AND instance_id > @last)
    BEGIN
        WAITFOR DELAY '00:00:03';
        SET @n += 1;
        IF @n > 1200 BEGIN SET @msg = N'Job has run for more than an hour: ' + @Job; THROW 51002, @msg, 1; END;
    END;
    SELECT TOP (1) @status = run_status FROM msdb.dbo.sysjobhistory
    WHERE  job_id = @id AND step_id = 0 AND instance_id > @last ORDER BY instance_id DESC;
    IF @status <> 1 BEGIN SET @msg = N'Job did not succeed: ' + @Job; THROW 51003, @msg, 1; END;
    PRINT CONVERT(char(8), GETDATE(), 108) + N'  ' + @Job + N' finished';
END;
GO

EXEC #RunJob N'LSBackup_MilkTrack';
EXEC #RunJob N'LSBackup_ProducerPay';
EXEC #RunJob N'LSBackup_LotTrace';
GO
DECLARE @j sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM msdb.dbo.sysjobs WHERE enabled = 1;
OPEN c; FETCH NEXT FROM c INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 0; FETCH NEXT FROM c INTO @j; END;
CLOSE c; DEALLOCATE c;
GO
SELECT j.name AS still_running FROM msdb.dbo.sysjobactivity a JOIN msdb.dbo.sysjobs j ON j.job_id = a.job_id
WHERE a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions) AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL;      -- wait until empty
SELECT DB_NAME(database_id) AS db, host_name, program_name, login_name, COUNT(*) AS sessions, MAX(last_request_end_time) AS last_request
FROM sys.dm_exec_sessions WHERE is_user_process = 1 AND DB_NAME(database_id) IN (N'MilkTrack', N'ProducerPay', N'LotTrace') GROUP BY database_id, host_name, program_name, login_name;      -- run again until the applications are gone
GO
```

## scripts/16\_cut\_FRDSQL01\_tail\_log.sql

[Open the file](output/scripts/16_cut_FRDSQL01_tail_log.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   16_cut_FRDSQL01_tail_log.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 00:20
   Run by      T. Brooks. Checked by C. Guzman
   Allow       11 minutes together with the restore in script 17 (4 + 2 + 5, rehearsal 2)
   Purpose     Ends the remaining sessions and takes the last log backup WITH NORECOVERY.
               From here FRDSQL01 accepts no change, and everything committed before the stop
               is in the three tail files. FrioDW stays online there.
   Stop if     a tail backup fails. Run script 33 to put FRDSQL01 back in service.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

/* Figures to compare with script 17. Write them in the runbook. */
SELECT 'MilkTrack' AS db, (SELECT MAX(TicketId) FROM MilkTrack.dbo.ScaleTicket) AS last_id, (SELECT TOP (1) TicketNo FROM MilkTrack.dbo.ScaleTicket ORDER BY TicketId DESC) AS last_ticket
UNION ALL SELECT 'LotTrace', IDENT_CURRENT('LotTrace.dbo.InventoryMovement'), NULL
UNION ALL SELECT 'ProducerPay', (SELECT MAX(SettlementTicketId) FROM ProducerPay.dbo.SettlementTicket), NULL;
GO
USE master;
DECLARE @k nvarchar(max) = N'', @db sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @k = N'ALTER DATABASE ' + QUOTENAME(@db) + N' SET RESTRICTED_USER WITH ROLLBACK IMMEDIATE;';
    EXEC sys.sp_executesql @k;
    SET @k = N'';
    SELECT @k += N'KILL ' + CAST(session_id AS nvarchar(10)) + N';' FROM sys.dm_exec_sessions WHERE is_user_process = 1 AND database_id = DB_ID(@db) AND session_id <> @@SPID;
    IF @k <> N'' EXEC sys.sp_executesql @k;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
GO
BACKUP LOG MilkTrack TO DISK = N'$(Share)\MilkTrack_tail.trn' WITH NORECOVERY, INIT, FORMAT, CHECKSUM, COMPRESSION;
BACKUP LOG ProducerPay TO DISK = N'$(Share)\ProducerPay_tail.trn' WITH NORECOVERY, INIT, FORMAT, CHECKSUM, COMPRESSION;
BACKUP LOG LotTrace TO DISK = N'$(Share)\LotTrace_tail.trn' WITH NORECOVERY, INIT, FORMAT, CHECKSUM, COMPRESSION;
GO
SELECT name, state_desc FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW');      -- RESTORING three times, FrioDW ONLINE
PRINT 'Tail backups complete. Go on with script 17 on FRDSQL11 and script 18 on FRDSQL12.';
GO
```

## scripts/17\_cut\_FRDSQL11\_restore\_tail\_recover.sql

[Open the file](output/scripts/17_cut_FRDSQL11_restore_tail_recover.sql) · SQL code, 5 KB

```
/* ==============================================================================================
   17_cut_FRDSQL11_restore_tail_recover.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, as soon as script 16 has ended (about 00:25)
   Run by      T. Brooks. Checked by C. Guzman
   Allow       Tail restore until 00:31, recovery and version upgrade 9 minutes (3 + 2 + 4, rehearsal 2)
   Purpose     Applies the last log backups and the tails, then recovers the three databases.
               Recovery upgrades them from version 852 to 957. After that they can no longer
               go back to SQL Server 2016. The copies on FRDSQL01 are not touched and remain
               the way back.
   Stop if     the last ticket number differs from script 16.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

CREATE OR ALTER PROCEDURE #RunJob @Job sysname
AS
BEGIN
    /* Starts an Agent job, waits for it to end and fails if it failed. */
    SET NOCOUNT ON;
    DECLARE @id uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Job),
            @since datetime = DATEADD(SECOND, -2, GETDATE()), @last int, @status int, @msg nvarchar(400), @n int = 0;
    IF @id IS NULL BEGIN SET @msg = N'Job not found: ' + @Job; THROW 51001, @msg, 1; END;
    /* let a run that is already in progress finish */
    WHILE EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a
                  WHERE a.job_id = @id AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
                    AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
        WAITFOR DELAY '00:00:03';
    SELECT @last = ISNULL(MAX(instance_id), 0) FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0;
    EXEC msdb.dbo.sp_start_job @job_id = @id, @output_flag = 0;
    WHILE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0 AND instance_id > @last)
    BEGIN
        WAITFOR DELAY '00:00:03';
        SET @n += 1;
        IF @n > 1200 BEGIN SET @msg = N'Job has run for more than an hour: ' + @Job; THROW 51002, @msg, 1; END;
    END;
    SELECT TOP (1) @status = run_status FROM msdb.dbo.sysjobhistory
    WHERE  job_id = @id AND step_id = 0 AND instance_id > @last ORDER BY instance_id DESC;
    IF @status <> 1 BEGIN SET @msg = N'Job did not succeed: ' + @Job; THROW 51003, @msg, 1; END;
    PRINT CONVERT(char(8), GETDATE(), 108) + N'  ' + @Job + N' finished';
END;
GO

EXEC #RunJob N'LSCopy_$(OldServer)_MilkTrack';      EXEC #RunJob N'LSRestore_$(OldServer)_MilkTrack';
EXEC #RunJob N'LSCopy_$(OldServer)_ProducerPay';    EXEC #RunJob N'LSRestore_$(OldServer)_ProducerPay';
EXEC #RunJob N'LSCopy_$(OldServer)_LotTrace';       EXEC #RunJob N'LSRestore_$(OldServer)_LotTrace';
GO
DECLARE @j sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM msdb.dbo.sysjobs WHERE enabled = 1 AND name LIKE N'LS%[_]$(OldServer)%';
OPEN c; FETCH NEXT FROM c INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 0; FETCH NEXT FROM c INTO @j; END;
CLOSE c; DEALLOCATE c;
GO
/* Message 4305 here means a log backup is missing before the tail: run the LSCopy and LSRestore jobs of that database again */
RESTORE LOG MilkTrack   FROM DISK = N'$(Share)\MilkTrack_tail.trn'   WITH NORECOVERY, CHECKSUM;
RESTORE LOG ProducerPay FROM DISK = N'$(Share)\ProducerPay_tail.trn' WITH NORECOVERY, CHECKSUM;
RESTORE LOG LotTrace    FROM DISK = N'$(Share)\LotTrace_tail.trn'    WITH NORECOVERY, CHECKSUM;
GO

RESTORE DATABASE MilkTrack   WITH RECOVERY;
RESTORE DATABASE ProducerPay WITH RECOVERY;
RESTORE DATABASE LotTrace    WITH RECOVERY;
GO
SELECT name, state_desc, compatibility_level, DATABASEPROPERTYEX(name, 'Version') AS internal_version FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace');      -- ONLINE, 957
SELECT 'MilkTrack' AS db, (SELECT MAX(TicketId) FROM MilkTrack.dbo.ScaleTicket) AS last_id, (SELECT TOP (1) TicketNo FROM MilkTrack.dbo.ScaleTicket ORDER BY TicketId DESC) AS last_ticket
UNION ALL SELECT 'LotTrace', IDENT_CURRENT('LotTrace.dbo.InventoryMovement'), NULL
UNION ALL SELECT 'ProducerPay', (SELECT MAX(SettlementTicketId) FROM ProducerPay.dbo.SettlementTicket), NULL;      -- must equal the figures of script 16
GO
```

## scripts/18\_cut\_FRDSQL12\_restore\_tail.sql

[Open the file](output/scripts/18_cut_FRDSQL12_restore_tail.sql) · SQL code, 5 KB

```
/* ==============================================================================================
   18_cut_FRDSQL12_restore_tail.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, from 00:25, beside script 17. Not on the critical path
   Run by      C. Guzman
   Allow       about 15 minutes
   Purpose     Applies the same tails at Amarillo and leaves the databases restoring. They
               can then go on from the log backups of FRDSQL11, so no full backup has to
               cross the link (697 GB would need about 13 hours).
   Stop if     a tail cannot be applied. Without a copy at Amarillo DBS-07 6.1 is broken four
               hours after release.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(DrServer)' = N'$' + N'(DrServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

CREATE OR ALTER PROCEDURE #RunJob @Job sysname
AS
BEGIN
    /* Starts an Agent job, waits for it to end and fails if it failed. */
    SET NOCOUNT ON;
    DECLARE @id uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Job),
            @since datetime = DATEADD(SECOND, -2, GETDATE()), @last int, @status int, @msg nvarchar(400), @n int = 0;
    IF @id IS NULL BEGIN SET @msg = N'Job not found: ' + @Job; THROW 51001, @msg, 1; END;
    /* let a run that is already in progress finish */
    WHILE EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a
                  WHERE a.job_id = @id AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
                    AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
        WAITFOR DELAY '00:00:03';
    SELECT @last = ISNULL(MAX(instance_id), 0) FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0;
    EXEC msdb.dbo.sp_start_job @job_id = @id, @output_flag = 0;
    WHILE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0 AND instance_id > @last)
    BEGIN
        WAITFOR DELAY '00:00:03';
        SET @n += 1;
        IF @n > 1200 BEGIN SET @msg = N'Job has run for more than an hour: ' + @Job; THROW 51002, @msg, 1; END;
    END;
    SELECT TOP (1) @status = run_status FROM msdb.dbo.sysjobhistory
    WHERE  job_id = @id AND step_id = 0 AND instance_id > @last ORDER BY instance_id DESC;
    IF @status <> 1 BEGIN SET @msg = N'Job did not succeed: ' + @Job; THROW 51003, @msg, 1; END;
    PRINT CONVERT(char(8), GETDATE(), 108) + N'  ' + @Job + N' finished';
END;
GO

EXEC #RunJob N'LSCopy_$(OldServer)_MilkTrack';      EXEC #RunJob N'LSRestore_$(OldServer)_MilkTrack';
EXEC #RunJob N'LSCopy_$(OldServer)_ProducerPay';    EXEC #RunJob N'LSRestore_$(OldServer)_ProducerPay';
EXEC #RunJob N'LSCopy_$(OldServer)_LotTrace';       EXEC #RunJob N'LSRestore_$(OldServer)_LotTrace';
GO
DECLARE @j sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM msdb.dbo.sysjobs WHERE enabled = 1 AND name LIKE N'LS%[_]$(OldServer)%';
OPEN c; FETCH NEXT FROM c INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 0; FETCH NEXT FROM c INTO @j; END;
CLOSE c; DEALLOCATE c;
GO
/* Message 4305 here means a log backup is missing before the tail: run the LSCopy and LSRestore jobs of that database again */
RESTORE LOG MilkTrack   FROM DISK = N'$(Share)\MilkTrack_tail.trn'   WITH NORECOVERY, CHECKSUM;
RESTORE LOG ProducerPay FROM DISK = N'$(Share)\ProducerPay_tail.trn' WITH NORECOVERY, CHECKSUM;
RESTORE LOG LotTrace    FROM DISK = N'$(Share)\LotTrace_tail.trn'    WITH NORECOVERY, CHECKSUM;
GO

SELECT name, state_desc FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace');      -- RESTORING. Do NOT recover them
GO
```

## scripts/19\_cut\_FRDSQL11\_checkdb.sql

[Open the file](output/scripts/19_cut_FRDSQL11_checkdb.sql) · SQL code, 2 KB

```
/* ==============================================================================================
   19_cut_FRDSQL11_checkdb.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 00:40
   Run by      T. Brooks
   Allow       69 minutes (22 + 8 + 39, rehearsal 2 on Developer Edition). Rehearsal 3 gives the figure for Standard Edition
   Purpose     DBCC CHECKDB WITH PHYSICAL_ONLY on the three databases, one after the other
               (DBS-07 4.2). FrioDW was checked on Saturday.
   Stop if     any error is reported, or the checks are not finished by 02:08. Call decision
               point D4.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

PRINT CONVERT(char(8), GETDATE(), 108) + '  MilkTrack';
DBCC CHECKDB (N'MilkTrack') WITH PHYSICAL_ONLY, NO_INFOMSGS;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  ProducerPay';
DBCC CHECKDB (N'ProducerPay') WITH PHYSICAL_ONLY, NO_INFOMSGS;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  LotTrace';
DBCC CHECKDB (N'LotTrace') WITH PHYSICAL_ONLY, NO_INFOMSGS;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  All three clean.';
GO
```

## scripts/20\_cut\_FRDSQL11\_configure.sql

[Open the file](output/scripts/20_cut_FRDSQL11_configure.sql) · SQL code, 5 KB

```
/* ==============================================================================================
   20_cut_FRDSQL11_configure.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 01:49
   Run by      T. Brooks. B. Contreras opens the envelope. Checked by C. Guzman
   Allow       15 minutes (rehearsal 2)
   Purpose     Owners, database options, login mapping, the ProducerPay master key, Query
               Store and the warehouse intake load. Compatibility levels are left exactly as
               they were: 110, 120 and 130.
   Fill in     PwdPpayMasterKey. Nothing else.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar PwdPpayMasterKey "<<sealed envelope, B. Contreras>>"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF N'$(PwdPpayMasterKey)' LIKE N'<<%'
BEGIN RAISERROR('Fill in the password lines at the top from the vault first. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

/* 1. Owners and options as on FRDSQL01, except TRUSTWORTHY, which stays OFF (DBS-07 8.2) */
DECLARE @db sysname, @o sysname, @cl tinyint, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name, owner_name, compatibility_level FROM DBAdmin.cr0117.DatabaseInfo WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace');
OPEN c; FETCH NEXT FROM c INTO @db, @o, @cl;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'ALTER AUTHORIZATION ON DATABASE::' + QUOTENAME(@db) + N' TO ' + QUOTENAME(@o) + N';
    ALTER DATABASE ' + QUOTENAME(@db) + N' SET TRUSTWORTHY OFF;
    ALTER DATABASE ' + QUOTENAME(@db) + N' SET COMPATIBILITY_LEVEL = ' + CAST(@cl AS nvarchar(3)) + N';
    ALTER DATABASE ' + QUOTENAME(@db) + N' SET QUERY_STORE = ON (OPERATION_MODE = READ_WRITE, QUERY_CAPTURE_MODE = AUTO, MAX_STORAGE_SIZE_MB = 4096, INTERVAL_LENGTH_MINUTES = 60, CLEANUP_POLICY = (STALE_QUERY_THRESHOLD_DAYS = 60));';
    EXEC sys.sp_executesql @sql;
    FETCH NEXT FROM c INTO @db, @o, @cl;
END;
CLOSE c; DEALLOCATE c;
GO
/* 2. The ProducerPay master key is tied to the old server. Without this step the ACH export cannot read account numbers. */
USE ProducerPay;
OPEN MASTER KEY DECRYPTION BY PASSWORD = N'$(PwdPpayMasterKey)';
ALTER MASTER KEY ADD ENCRYPTION BY SERVICE MASTER KEY;
CLOSE MASTER KEY;
GO
/* 3. Users without a matching login. The SIDs were kept, so this should list nothing. */
DECLARE @sql nvarchar(max) = N'';
SELECT @sql += N'SELECT ''' + name + N''' AS db, p.name COLLATE DATABASE_DEFAULT AS user_without_login FROM ' + QUOTENAME(name) + N'.sys.database_principals p
WHERE p.type IN (''S'', ''U'', ''G'') AND p.authentication_type IN (1, 3) AND p.principal_id > 4 AND NOT EXISTS (SELECT 1 FROM sys.server_principals s WHERE s.sid = p.sid) UNION ALL '
FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW');
SET @sql = LEFT(@sql, LEN(@sql) - 10) + N';';
EXEC sys.sp_executesql @sql;
/* 4. Default databases of the logins */
SET @sql = N'';
SELECT @sql += N'ALTER LOGIN ' + QUOTENAME(name) + N' WITH DEFAULT_DATABASE = ' + QUOTENAME(default_database_name) + N';' FROM DBAdmin.cr0117.Logins WHERE DB_ID(default_database_name) IS NOT NULL AND default_database_name <> N'master';
EXEC sys.sp_executesql @sql;
GO
USE FrioDW;
GO
/* 5. Warehouse intake load. It names MilkTrack, so it can only be installed now that MilkTrack is online.
   As before, without the 400-day total of FactSiloReading. That total was joined but none of its columns was used, so the rows loaded are the same. */
ALTER PROCEDURE etl.usp_LoadFactIntake @LoadDate date
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DELETE dbo.FactIntake WHERE DateKey = CONVERT(int, CONVERT(char(8), @LoadDate, 112));
INSERT dbo.FactIntake (DateKey, TicketNo, ProducerKey, HaulerKey, RouteKey, SiloId, NetLb, TemperatureF, TurnMinutes)
SELECT CONVERT(int, CONVERT(char(8), t.WeighInTime, 112)), t.TicketNo, p.ProducerKey, t.HaulerId, t.RouteId, t.SiloId, t.NetLb, t.TemperatureF, DATEDIFF(MINUTE, t.WeighInTime, t.WeighOutTime)
FROM   MilkTrack.dbo.ScaleTicket t JOIN dbo.DimProducer p ON p.ProducerId = t.ProducerId
WHERE  t.WeighInTime >= @LoadDate AND t.WeighInTime < DATEADD(DAY, 1, @LoadDate);
GO
USE master;
GO
/* 6. Open for the business owners' checks. The alias still points to FRDSQL01, so nobody else arrives. */
ALTER DATABASE MilkTrack SET MULTI_USER; ALTER DATABASE ProducerPay SET MULTI_USER; ALTER DATABASE LotTrace SET MULTI_USER;
PRINT 'Configuration complete. Run script 21.';
GO
```

## scripts/21\_cut\_FRDSQL11\_technical\_checks.sql

[Open the file](output/scripts/21_cut_FRDSQL11_technical_checks.sql) · SQL code, 8 KB

```
/* ==============================================================================================
   21_cut_FRDSQL11_technical_checks.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, directly after script 20 (inside the same 15 minutes)
   Run by      T. Brooks. Checked by C. Guzman
   Allow       3 minutes
   Purpose     One PASS or FAIL for each thing that rehearsal 2 could not test or that is
               known to break on the new platform. Test writes are rolled back.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar CutoverDate "2026-06-21"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

CREATE TABLE #c (Item nvarchar(160), Found nvarchar(400), Result varchar(5));
DECLARE @n int, @ok int, @m nvarchar(400), @run int, @prod int, @vat int, @op int, @lot bigint;
INSERT #c SELECT N'Compatibility level unchanged, ' + d.name, CAST(d.compatibility_level AS nvarchar(5)), IIF(d.compatibility_level = i.compatibility_level, 'PASS', 'FAIL') FROM sys.databases d JOIN DBAdmin.cr0117.DatabaseInfo i ON i.name = d.name COLLATE DATABASE_DEFAULT WHERE d.name <> N'DBAdmin';
INSERT #c SELECT N'Row versioning unchanged, ' + d.name, CONCAT(d.snapshot_isolation_state_desc, N' / RCSI ', d.is_read_committed_snapshot_on), IIF(d.snapshot_isolation_state = i.snapshot_isolation_state AND d.is_read_committed_snapshot_on = i.is_read_committed_snapshot_on, 'PASS', 'FAIL') FROM sys.databases d JOIN DBAdmin.cr0117.DatabaseInfo i ON i.name = d.name COLLATE DATABASE_DEFAULT WHERE d.name IN (N'MilkTrack', N'LotTrace');
INSERT #c SELECT N'TRUSTWORTHY off', CAST(COUNT(*) AS nvarchar(5)) + N' databases on', IIF(COUNT(*) = 0, 'PASS', 'FAIL') FROM sys.databases WHERE is_trustworthy_on = 1 AND name <> N'msdb';
INSERT #c SELECT N'ProducerPay encrypted at rest', CAST(MAX(encryption_state) AS nvarchar(5)), IIF(MAX(encryption_state) = 3, 'PASS', 'FAIL') FROM sys.dm_database_encryption_keys WHERE database_id = DB_ID(N'ProducerPay');
/* Scale parser on the last 50 real scale strings */
BEGIN TRY
    SELECT @n = COUNT(*), @ok = SUM(CASE WHEN f.GrossLb = t.GrossLb AND f.TruckNo = t.TruckNo COLLATE DATABASE_DEFAULT THEN 1 ELSE 0 END)
    FROM (SELECT TOP (50) RawScaleString, GrossLb, TruckNo FROM MilkTrack.dbo.ScaleTicket WHERE RawScaleString IS NOT NULL ORDER BY TicketId DESC) t CROSS APPLY MilkTrack.dbo.fn_ParseScaleString(t.RawScaleString) f;
    INSERT #c VALUES (N'Scale parser returns the stored weight and truck', CONCAT(@ok, N' of ', @n), IIF(@n > 0 AND @ok = @n, 'PASS', 'FAIL'));
END TRY BEGIN CATCH INSERT #c VALUES (N'Scale parser returns the stored weight and truck', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
/* A vat fill writes from LotTrace into MilkTrack. Tested as the service account, then rolled back */
BEGIN TRY
    SELECT TOP (1) @vat = VatId FROM LotTrace.dbo.SiloDraw ORDER BY SiloDrawId DESC;
    SELECT TOP (1) @op = OperatorId FROM LotTrace.dbo.MakeStep WHERE VatId = @vat;
    BEGIN TRAN;
    EXECUTE AS LOGIN = N'FRD\svc_lot';
    EXEC LotTrace.dbo.usp_RecordMakeStep @VatId = @vat, @StepCode = 'FILL', @Value = 1, @OperatorId = @op;
    REVERT;
    SELECT @n = COUNT(*) FROM MilkTrack.dbo.SiloMovement WHERE SourceCode = 'VAT' AND MovementTime > DATEADD(MINUTE, -1, SYSDATETIME());
    ROLLBACK;
    INSERT #c VALUES (N'Vat fill reaches the silo ledger (rolled back)', CAST(@n AS nvarchar(5)), IIF(@n >= 1, 'PASS', 'FAIL'));
END TRY BEGIN CATCH SET @m = LEFT(ERROR_MESSAGE(), 400); IF SUSER_SNAME() = N'FRD\svc_lot' REVERT; IF @@TRANCOUNT > 0 ROLLBACK; INSERT #c VALUES (N'Vat fill reaches the silo ledger (rolled back)', @m, 'FAIL'); END CATCH;
/* Handheld scan uses the view index: 9 reads at the baseline */
SELECT TOP (1) @lot = LotId FROM LotTrace.dbo.vwLotBalance WITH (NOEXPAND) WHERE Cases > 0 ORDER BY LotId DESC;
EXEC LotTrace.dbo.usp_GetLotBalance @LotId = @lot;
SELECT @n = last_logical_reads FROM sys.dm_exec_procedure_stats WHERE database_id = DB_ID(N'LotTrace') AND object_id = OBJECT_ID(N'LotTrace.dbo.usp_GetLotBalance');
INSERT #c VALUES (N'Handheld lot balance, logical reads', CAST(@n AS nvarchar(20)), IIF(@n <= 50, 'PASS', 'FAIL'));
/* LotTrace to MilkTrack, as the trace procedures read it */
BEGIN TRY
    SELECT @n = COUNT(*) FROM LotTrace.dbo.SiloDraw d JOIN MilkTrack.dbo.ScaleTicket t ON t.SiloId = d.SiloId WHERE d.SiloDrawId = (SELECT MAX(SiloDrawId) FROM LotTrace.dbo.SiloDraw) AND t.WeighInTime > DATEADD(HOUR, -72, d.DrawnAt);
    INSERT #c VALUES (N'LotTrace reads MilkTrack', CAST(@n AS nvarchar(10)) + N' tickets', IIF(@n > 0, 'PASS', 'WARN'));
END TRY BEGIN CATCH INSERT #c VALUES (N'LotTrace reads MilkTrack', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
/* Producer statement: reaches FrioDW through the HistoryDb setting, which no dependency list shows */
BEGIN TRY
    SELECT @run = MAX(RunId) FROM ProducerPay.dbo.SettlementRun WHERE RunType = 'F' AND StatusCode = 'OK';
    SELECT TOP (1) @prod = ProducerId FROM ProducerPay.dbo.SettlementLine WHERE RunId = @run;
    EXEC ProducerPay.rpt.usp_ProducerStatement @RunId = @run, @ProducerId = @prod, @ShowHistory = 1;
    INSERT #c VALUES (N'Producer statement with history from FrioDW', CONCAT(N'run ', @run, N', producer ', @prod), 'PASS');
END TRY BEGIN CATCH INSERT #c VALUES (N'Producer statement with history from FrioDW', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
/* Dispatch plan for this morning is here */
INSERT #c SELECT N'Dispatch plan for $(CutoverDate) on FRDSQL11', CAST(COUNT(*) AS nvarchar(10)) + N' routes', IIF(COUNT(*) > 0, 'PASS', 'FAIL') FROM FrioDW.dbo.DispatchPlan WHERE PlanDate = '$(CutoverDate)';
INSERT #c SELECT N'Agent jobs present, all disabled', CONCAT(COUNT(*), N' jobs, ', SUM(CAST(s.enabled AS int)), N' enabled'), IIF(SUM(CAST(s.enabled AS int)) = 0, 'PASS', 'FAIL') FROM msdb.dbo.sysjobs s JOIN DBAdmin.cr0117.Jobs j ON j.name = s.name COLLATE DATABASE_DEFAULT;
BEGIN TRY EXEC sys.sp_testlinkedserver N'FRDHR';  INSERT #c VALUES (N'Linked server FRDHR', N'answers', 'PASS');  END TRY BEGIN CATCH INSERT #c VALUES (N'Linked server FRDHR', LEFT(ERROR_MESSAGE(), 400), 'FAIL');  END CATCH;
BEGIN TRY EXEC sys.sp_testlinkedserver N'FRDEDI'; INSERT #c VALUES (N'Linked server FRDEDI', N'answers', 'PASS'); END TRY BEGIN CATCH INSERT #c VALUES (N'Linked server FRDEDI', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
BEGIN TRY EXEC sys.sp_testlinkedserver N'FRDLAB'; INSERT #c VALUES (N'Linked server FRDLAB', N'answers', 'PASS'); END TRY BEGIN CATCH INSERT #c VALUES (N'Linked server FRDLAB', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
SELECT * INTO ##cr0117_checks FROM #c;
GO
/* Bank details can be decrypted. Only counts are shown. */
USE ProducerPay;
BEGIN TRY
    OPEN SYMMETRIC KEY skBank DECRYPTION BY CERTIFICATE certBank;
    INSERT ##cr0117_checks SELECT N'Bank account numbers readable for the ACH file', CONCAT(SUM(CASE WHEN DecryptByKey(AccountNoEnc) IS NOT NULL THEN 1 ELSE 0 END), N' of ', COUNT(*)), IIF(SUM(CASE WHEN DecryptByKey(AccountNoEnc) IS NULL THEN 1 ELSE 0 END) = 0, 'PASS', 'FAIL') FROM dbo.ProducerBank WHERE AccountNoEnc IS NOT NULL;

… (the rest is in the original file)
```

## scripts/22\_cut\_FRDSQL11\_open\_for\_service.sql

[Open the file](output/scripts/22_cut_FRDSQL11_open_for_service.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   22_cut_FRDSQL11_open_for_service.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 02:49, after the alias has moved and before the applications start
   Run by      T. Brooks. Checked by C. Guzman
   Allow       2 minutes (inside the 20 minutes of the start step)
   Purpose     Notes the last identity value of every Tier 1 table, so that rows entered
               after release can be found if the company has to go back. Then enables the
               Agent jobs as they were on FRDSQL01. Two jobs wait for script 41.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

USE DBAdmin;
DROP TABLE IF EXISTS cr0117.Watermark;
CREATE TABLE cr0117.Watermark (DatabaseName sysname, SchemaName sysname, TableName sysname, IdentityColumn sysname, LastValue bigint, TakenAt datetime2(0) DEFAULT SYSDATETIME());
DECLARE @db sysname, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'INSERT DBAdmin.cr0117.Watermark (DatabaseName, SchemaName, TableName, IdentityColumn, LastValue)
    SELECT N''' + @db + N''', s.name, t.name, i.name, ISNULL(CAST(i.last_value AS bigint), 0) FROM ' + QUOTENAME(@db) + N'.sys.identity_columns i JOIN ' + QUOTENAME(@db) + N'.sys.tables t ON t.object_id = i.object_id JOIN ' + QUOTENAME(@db) + N'.sys.schemas s ON s.schema_id = t.schema_id;';
    EXEC sys.sp_executesql @sql;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
SELECT DatabaseName, COUNT(*) AS tables_noted FROM cr0117.Watermark GROUP BY DatabaseName;
GO
DECLARE @j sysname;
DECLARE e CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM DBAdmin.cr0117.Jobs WHERE enabled = 1 AND name NOT IN (N'PPAY - Import tickets', N'DW - Refresh extracts');
OPEN e; FETCH NEXT FROM e INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 1; FETCH NEXT FROM e INTO @j; END;
CLOSE e; DEALLOCATE e;
SELECT name, enabled FROM msdb.dbo.sysjobs ORDER BY enabled DESC, name;
PRINT 'Open for service. Applications may start.';
GO
```

## scripts/23\_cut\_FRDSQL11\_logshipping\_primary.sql

[Open the file](output/scripts/23_cut_FRDSQL11_logshipping_primary.sql) · SQL code, 5 KB

```
/* ==============================================================================================
   23_cut_FRDSQL11_logshipping_primary.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 03:10, directly after release
   Run by      T. Brooks
   Allow       10 minutes
   Purpose     Starts log backups every 15 minutes on FRDSQL11 for the three Tier 1 databases
               and takes the first ones. No full backup is needed: the log chain goes on from
               the restored databases.
   Stop if     a log backup fails. ProducerPay, MilkTrack and LotTrace would run without a
               second copy.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
:setvar DrServer "FRDSQL12"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

CREATE OR ALTER PROCEDURE #RunJob @Job sysname
AS
BEGIN
    /* Starts an Agent job, waits for it to end and fails if it failed. */
    SET NOCOUNT ON;
    DECLARE @id uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Job),
            @since datetime = DATEADD(SECOND, -2, GETDATE()), @last int, @status int, @msg nvarchar(400), @n int = 0;
    IF @id IS NULL BEGIN SET @msg = N'Job not found: ' + @Job; THROW 51001, @msg, 1; END;
    /* let a run that is already in progress finish */
    WHILE EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a
                  WHERE a.job_id = @id AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
                    AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
        WAITFOR DELAY '00:00:03';
    SELECT @last = ISNULL(MAX(instance_id), 0) FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0;
    EXEC msdb.dbo.sp_start_job @job_id = @id, @output_flag = 0;
    WHILE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0 AND instance_id > @last)
    BEGIN
        WAITFOR DELAY '00:00:03';
        SET @n += 1;
        IF @n > 1200 BEGIN SET @msg = N'Job has run for more than an hour: ' + @Job; THROW 51002, @msg, 1; END;
    END;
    SELECT TOP (1) @status = run_status FROM msdb.dbo.sysjobhistory
    WHERE  job_id = @id AND step_id = 0 AND instance_id > @last ORDER BY instance_id DESC;
    IF @status <> 1 BEGIN SET @msg = N'Job did not succeed: ' + @Job; THROW 51003, @msg, 1; END;
    PRINT CONVERT(char(8), GETDATE(), 108) + N'  ' + @Job + N' finished';
END;
GO

DECLARE @db sysname, @bj sysname, @sn sysname, @jid uniqueidentifier, @pid uniqueidentifier, @share nvarchar(260) = N'\\frdbk01\sqlbackup\$(NewServer)\logship';
EXEC master.sys.xp_create_subdir @share;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    /* this server was a secondary of FRDSQL01 until tonight */
    IF EXISTS (SELECT 1 FROM msdb.dbo.log_shipping_secondary_databases WHERE secondary_database = @db) EXEC master.dbo.sp_delete_log_shipping_secondary_database @secondary_database = @db;
    IF EXISTS (SELECT 1 FROM msdb.dbo.log_shipping_secondary WHERE primary_server = N'$(OldServer)' AND primary_database = @db) EXEC master.dbo.sp_delete_log_shipping_secondary_primary @primary_server = N'$(OldServer)', @primary_database = @db;
    SELECT @bj = N'LSBackup_' + @db, @jid = NULL, @pid = NULL;
    EXEC master.dbo.sp_add_log_shipping_primary_database @database = @db, @backup_directory = @share, @backup_share = @share, @backup_job_name = @bj,
         @backup_retention_period = 10080, @backup_compression = 1, @backup_threshold = 60, @threshold_alert_enabled = 1, @history_retention_period = 20160,
         @backup_job_id = @jid OUTPUT, @primary_id = @pid OUTPUT, @overwrite = 1;
    SET @sn = N'Every 15 min ' + @db;
    EXEC msdb.dbo.sp_add_jobschedule @job_id = @jid, @name = @sn, @enabled = 1, @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15, @active_start_time = 0, @active_end_time = 235959;
    EXEC msdb.dbo.sp_update_job @job_id = @jid, @enabled = 1;
    EXEC master.dbo.sp_add_log_shipping_primary_secondary @primary_database = @db, @secondary_server = N'$(DrServer)', @secondary_database = @db, @overwrite = 1;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
EXEC master.dbo.sp_add_log_shipping_alert_job;
GO
EXEC #RunJob N'LSBackup_MilkTrack';
EXEC #RunJob N'LSBackup_ProducerPay';
EXEC #RunJob N'LSBackup_LotTrace';
GO
SELECT database_name, MAX(backup_finish_date) AS last_log_backup FROM msdb.dbo.backupset WHERE type = 'L' AND server_name = @@SERVERNAME GROUP BY database_name;
PRINT 'Log backups run on FRDSQL11. Go on with script 24 on FRDSQL12.';
GO
```

## scripts/24\_cut\_FRDSQL12\_logshipping\_secondary.sql

[Open the file](output/scripts/24_cut_FRDSQL12_logshipping_secondary.sql) · SQL code, 6 KB

```
/* ==============================================================================================
   24_cut_FRDSQL12_logshipping_secondary.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 03:20, after script 23. The latest time is 07:09 (DBS-07 6.1, four hours after release)
   Run by      T. Brooks
   Allow       15 minutes
   Purpose     Points the Amarillo copies at the log backups of FRDSQL11 and applies the
               first ones. The first file carries the version upgrade.
   Stop if     no file has been restored by 05:00. Call N. Pruitt: after 07:09 the company is
               outside DBS-07 6.1.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar OldServer "FRDSQL01"
:setvar NewServer "FRDSQL11"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(DrServer)' = N'$' + N'(DrServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

CREATE OR ALTER PROCEDURE #RunJob @Job sysname
AS
BEGIN
    /* Starts an Agent job, waits for it to end and fails if it failed. */
    SET NOCOUNT ON;
    DECLARE @id uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Job),
            @since datetime = DATEADD(SECOND, -2, GETDATE()), @last int, @status int, @msg nvarchar(400), @n int = 0;
    IF @id IS NULL BEGIN SET @msg = N'Job not found: ' + @Job; THROW 51001, @msg, 1; END;
    /* let a run that is already in progress finish */
    WHILE EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a
                  WHERE a.job_id = @id AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
                    AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
        WAITFOR DELAY '00:00:03';
    SELECT @last = ISNULL(MAX(instance_id), 0) FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0;
    EXEC msdb.dbo.sp_start_job @job_id = @id, @output_flag = 0;
    WHILE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0 AND instance_id > @last)
    BEGIN
        WAITFOR DELAY '00:00:03';
        SET @n += 1;
        IF @n > 1200 BEGIN SET @msg = N'Job has run for more than an hour: ' + @Job; THROW 51002, @msg, 1; END;
    END;
    SELECT TOP (1) @status = run_status FROM msdb.dbo.sysjobhistory
    WHERE  job_id = @id AND step_id = 0 AND instance_id > @last ORDER BY instance_id DESC;
    IF @status <> 1 BEGIN SET @msg = N'Job did not succeed: ' + @Job; THROW 51003, @msg, 1; END;
    PRINT CONVERT(char(8), GETDATE(), 108) + N'  ' + @Job + N' finished';
END;
GO

DECLARE @db sysname;
DECLARE o CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN o; FETCH NEXT FROM o INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF EXISTS (SELECT 1 FROM msdb.dbo.log_shipping_secondary_databases WHERE secondary_database = @db) EXEC master.dbo.sp_delete_log_shipping_secondary_database @secondary_database = @db;
    IF EXISTS (SELECT 1 FROM msdb.dbo.log_shipping_secondary WHERE primary_server = N'$(OldServer)' AND primary_database = @db) EXEC master.dbo.sp_delete_log_shipping_secondary_primary @primary_server = N'$(OldServer)', @primary_database = @db;
    FETCH NEXT FROM o INTO @db;
END;
CLOSE o; DEALLOCATE o;
GO
/* Log shipping secondaries. From now on they read the log backups of FRDSQL11. */
DECLARE @db sysname, @src nvarchar(500), @cj sysname, @rj sysname, @cid uniqueidentifier, @rid uniqueidentifier, @sec uniqueidentifier, @sch int, @sn sysname, @p sysname = N'$(NewServer)';
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT n, N'\\frdbk01\sqlbackup\$(NewServer)\logship' FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN c; FETCH NEXT FROM c INTO @db, @src;
WHILE @@FETCH_STATUS = 0
BEGIN
    SELECT @cj = N'LSCopy_' + @p + N'_' + @db, @rj = N'LSRestore_' + @p + N'_' + @db, @cid = NULL, @rid = NULL, @sec = NULL;
    EXEC master.dbo.sp_add_log_shipping_secondary_primary @primary_server = @p, @primary_database = @db,
         @backup_source_directory = @src, @backup_destination_directory = N'X:\LSCopy', @copy_job_name = @cj, @restore_job_name = @rj,
         @file_retention_period = 4320, @overwrite = 1, @copy_job_id = @cid OUTPUT, @restore_job_id = @rid OUTPUT, @secondary_id = @sec OUTPUT;
    EXEC master.dbo.sp_add_log_shipping_secondary_database @secondary_database = @db, @primary_server = @p, @primary_database = @db,
         @restore_delay = 0, @restore_mode = 0, @disconnect_users = 0, @restore_threshold = 60, @threshold_alert_enabled = 1,
         @history_retention_period = 20160, @overwrite = 1;
    SET @sn = N'Every 15 min copy ' + @db;
    EXEC msdb.dbo.sp_add_jobschedule @job_id = @cid, @name = @sn, @enabled = 1, @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15, @active_start_time = 000300, @active_end_time = 235959;
    SET @sn = N'Every 15 min restore ' + @db;
    EXEC msdb.dbo.sp_add_jobschedule @job_id = @rid, @name = @sn, @enabled = 1, @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15, @active_start_time = 000600, @active_end_time = 235959;
    EXEC msdb.dbo.sp_update_job @job_id = @cid, @enabled = 1;
    EXEC msdb.dbo.sp_update_job @job_id = @rid, @enabled = 1;
    FETCH NEXT FROM c INTO @db, @src;
END;
CLOSE c; DEALLOCATE c;
GO
EXEC #RunJob N'LSCopy_$(NewServer)_MilkTrack';      EXEC #RunJob N'LSRestore_$(NewServer)_MilkTrack';
EXEC #RunJob N'LSCopy_$(NewServer)_ProducerPay';    EXEC #RunJob N'LSRestore_$(NewServer)_ProducerPay';
EXEC #RunJob N'LSCopy_$(NewServer)_LotTrace';       EXEC #RunJob N'LSRestore_$(NewServer)_LotTrace';
GO
SELECT secondary_database, last_restored_file, last_restored_date, last_restored_latency FROM msdb.dbo.log_shipping_monitor_secondary WHERE primary_server = N'$(NewServer)';      -- three rows, files dated after release
GO
```

## scripts/31\_rb\_FRDSQL11\_export\_since\_release.sql

[Open the file](output/scripts/31_rb_FRDSQL11_export_since_release.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   31_rb_FRDSQL11_export_since_release.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only when going back AFTER release (21 June 03:09 to 24 June 03:09). Run before script 32. Skip it for a rollback inside the outage
   Run by      T. Brooks
   Allow       5 minutes, then the bcp commands
   Purpose     Lists the rows added since release, table by table, and writes one bcp command
               for each. These files are what the owners use to enter the work again on
               FRDSQL01. Rows that were only updated are not listed. SQL Server 2016 cannot
               restore any backup taken on FRDSQL11.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

EXEC master.sys.xp_create_subdir N'$(Share)\export';
CREATE TABLE #x (DatabaseName sysname, TableName nvarchar(300), NewRows bigint, BcpCommand nvarchar(1000));
DECLARE @d sysname, @s sysname, @t sysname, @i sysname, @v bigint, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT DatabaseName, SchemaName, TableName, IdentityColumn, LastValue FROM DBAdmin.cr0117.Watermark;
OPEN c; FETCH NEXT FROM c INTO @d, @s, @t, @i, @v;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'INSERT #x SELECT @d, @s + N''.'' + @t, COUNT_BIG(*), N''bcp "SELECT * FROM ' + QUOTENAME(@d) + N'.' + QUOTENAME(@s) + N'.' + QUOTENAME(@t) + N' WHERE ' + QUOTENAME(@i) + N' > ' + CAST(@v AS nvarchar(20))
             + N'" queryout "$(Share)\export\' + @d + N'_' + @s + N'_' + @t + N'.csv" -S $(NewServer) -T -w -t "|"'' FROM ' + QUOTENAME(@d) + N'.' + QUOTENAME(@s) + N'.' + QUOTENAME(@t) + N' WHERE ' + QUOTENAME(@i) + N' > @v HAVING COUNT_BIG(*) > 0;';
    EXEC sys.sp_executesql @sql, N'@d sysname, @s sysname, @t sysname, @v bigint', @d, @s, @t, @v;
    FETCH NEXT FROM c INTO @d, @s, @t, @i, @v;
END;
CLOSE c; DEALLOCATE c;
SELECT DatabaseName, TableName, NewRows FROM #x ORDER BY DatabaseName, NewRows DESC;      -- give this list to the owners
SELECT BcpCommand FROM #x ORDER BY DatabaseName, TableName;                               -- copy into a command window and run
GO
```

## scripts/32\_rb\_FRDSQL11\_stop.sql

[Open the file](output/scripts/32_rb_FRDSQL11_stop.sql) · SQL code, 2 KB

```
/* ==============================================================================================
   32_rb_FRDSQL11_stop.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if N. Pruitt has decided on rollback. First step of the rollback, after the applications are stopped
   Run by      T. Brooks. Checked by C. Guzman
   Allow       2 minutes (inside the first 12 minutes of the rollback)
   Purpose     Stops all jobs on FRDSQL11 and takes the three Tier 1 databases offline, so
               that nobody can write in two places.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

DECLARE @j sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM msdb.dbo.sysjobs WHERE enabled = 1;
OPEN c; FETCH NEXT FROM c INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 0; FETCH NEXT FROM c INTO @j; END;
CLOSE c; DEALLOCATE c;
GO
USE master;
IF DATABASEPROPERTYEX(N'MilkTrack',   'Status') = N'ONLINE' ALTER DATABASE MilkTrack   SET OFFLINE WITH ROLLBACK IMMEDIATE;
IF DATABASEPROPERTYEX(N'ProducerPay', 'Status') = N'ONLINE' ALTER DATABASE ProducerPay SET OFFLINE WITH ROLLBACK IMMEDIATE;
IF DATABASEPROPERTYEX(N'LotTrace',    'Status') = N'ONLINE' ALTER DATABASE LotTrace    SET OFFLINE WITH ROLLBACK IMMEDIATE;
SELECT name, state_desc FROM sys.databases WHERE database_id > 4;
GO
```

## scripts/33\_rb\_FRDSQL01\_recover.sql

[Open the file](output/scripts/33_rb_FRDSQL01_recover.sql) · SQL code, 4 KB

```
/* ==============================================================================================
   33_rb_FRDSQL01_recover.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if N. Pruitt has decided on rollback. Directly after script 32
   Run by      T. Brooks. Checked by C. Guzman
   Allow       12 minutes together with script 32 (rehearsal 2)
   Purpose     Recovers the three databases on FRDSQL01 from the state of the tail log
               backup. Every transaction committed before 00:20 is there. Turns the jobs on
               again. C. Guzman moves the alias back at the same time.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar WeekendCancelled "NO"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF N'$(WeekendCancelled)' NOT IN (N'NO', N'YES') BEGIN RAISERROR('WeekendCancelled must be NO or YES.', 16, 1); SET NOEXEC ON; END;
GO
USE master;
DECLARE @db sysname, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace') AND state_desc = N'RESTORING' AND N'$(WeekendCancelled)' = N'NO';
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'RESTORE DATABASE ' + QUOTENAME(@db) + N' WITH RECOVERY;';
    EXEC sys.sp_executesql @sql;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
GO
/* Options as they were before the change. FRDSQL01 was built before 1 October 2025 and its scale parser needs TRUSTWORTHY there. */
DECLARE @sql nvarchar(max) = N'';
SELECT @sql += N'ALTER DATABASE ' + QUOTENAME(i.name) + N' SET MULTI_USER; ALTER DATABASE ' + QUOTENAME(i.name) + N' SET TRUSTWORTHY ' + IIF(i.is_trustworthy_on = 1, N'ON', N'OFF')
       + N'; ALTER AUTHORIZATION ON DATABASE::' + QUOTENAME(i.name) + N' TO ' + QUOTENAME(i.owner_name) + N';'
FROM DBAdmin.cr0117.DatabaseInfo i JOIN sys.databases d ON d.name = i.name COLLATE DATABASE_DEFAULT WHERE i.name IN (N'MilkTrack', N'ProducerPay', N'LotTrace') AND d.state_desc = N'ONLINE';
EXEC sys.sp_executesql @sql;
GO
DECLARE @j sysname;
DECLARE e CURSOR LOCAL FAST_FORWARD FOR
    SELECT name FROM DBAdmin.cr0117.Jobs WHERE enabled = 1
    UNION SELECT name COLLATE DATABASE_DEFAULT FROM msdb.dbo.sysjobs WHERE name LIKE N'LSBackup[_]%' OR name = N'LSAlert_FRDSQL01';
OPEN e; FETCH NEXT FROM e INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN IF EXISTS (SELECT 1 FROM msdb.dbo.sysjobs WHERE name = @j) EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 1; FETCH NEXT FROM e INTO @j; END;
CLOSE e; DEALLOCATE e;
GO
SELECT name, state_desc, user_access_desc, is_trustworthy_on, compatibility_level FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW');
SELECT MAX(TicketId) AS last_id FROM MilkTrack.dbo.ScaleTicket;      -- equals the figure noted at script 16
PRINT 'FRDSQL01 is ready. Move the alias back, then start the applications. Script 34 follows on FRDSQLDR.';
GO
```

## scripts/34\_rb\_FRDSQLDR\_restore\_tail.sql

[Open the file](output/scripts/34_rb_FRDSQLDR_restore_tail.sql) · SQL code, 2 KB

```
/* ==============================================================================================
   34_rb_FRDSQLDR_restore_tail.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQLDR  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if N. Pruitt has decided on rollback. After script 33, within the hour
   Run by      C. Guzman
   Allow       10 minutes
   Purpose     Applies the tail log backups to the old copy at Amarillo. Without this the
               next log backups of FRDSQL01 would not fit and the copy would stop.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldDrServer "FRDSQLDR"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldDrServer)' = N'$' + N'(OldDrServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldDrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

/* The restore jobs on this server apply everything up to the tail first. Run them by hand if a gap (message 4305) is reported. */
RESTORE LOG MilkTrack   FROM DISK = N'$(Share)\MilkTrack_tail.trn'   WITH NORECOVERY;
RESTORE LOG ProducerPay FROM DISK = N'$(Share)\ProducerPay_tail.trn' WITH NORECOVERY;
RESTORE LOG LotTrace    FROM DISK = N'$(Share)\LotTrace_tail.trn'    WITH NORECOVERY;
SELECT destination_database_name, MAX(restore_date) AS last_restore FROM msdb.dbo.restorehistory WHERE restore_type = 'L' GROUP BY destination_database_name;
PRINT 'Check after 30 minutes that the log shipping restore jobs go on.';
GO
```

## scripts/35\_rb\_FRDSQL01\_warehouse\_load.sql

[Open the file](output/scripts/35_rb_FRDSQL01_warehouse_load.sql) · SQL code, 2 KB

```
/* ==============================================================================================
   35_rb_FRDSQL01_warehouse_load.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if N. Pruitt has decided on rollback on the Sunday. After the applications run again
   Run by      T. Brooks
   Allow       2 h 00 min
   Purpose     Loads Saturday into FrioDW on FRDSQL01. It leaves the dispatch plan alone: the
               one written at 22:30 is already on the board, and etl.usp_CloseLoad would add
               it a second time. From Monday 01:30 the normal job runs.
   Stop if     the job DW - Nightly load has already run for this date. The component and
               movement loads would then add the rows twice.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar CutoverDate "2026-06-21"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

USE FrioDW;
DECLARE @d date = DATEADD(DAY, -1, CAST('$(CutoverDate)' AS date));
EXEC etl.usp_LoadDimProducer;
EXEC etl.usp_LoadDimLot;
EXEC etl.usp_LoadFactIntake        @LoadDate = @d;
EXEC etl.usp_LoadFactComponentTest @LoadDate = @d;
EXEC etl.usp_LoadFactLotMovement   @LoadDate = @d;
EXEC etl.usp_LoadFactSettlement;
EXEC etl.usp_RebuildAggregates;
UPDATE etl.LoadControl SET FinishedAt = SYSDATETIME(), StatusCode = 'OK' WHERE LoadDate = @d;
IF @@ROWCOUNT = 0 PRINT 'NOTE: LoadControl has no row for this date. The job normally creates it. Add one by hand, copied from the day before.';
GO
```

## scripts/36\_rb\_FRDSQL12\_bring\_up.sql

[Open the file](output/scripts/36_rb_FRDSQL12_bring_up.sql) · SQL code, 4 KB

```
/* ==============================================================================================
   36_rb_FRDSQL12_bring_up.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if FRDSQL11 is lost after release. N. Pruitt decides. This is not a return to SQL Server 2016
   Run by      T. Brooks. Checked by C. Guzman
   Allow       10 minutes, an estimate. Time it in rehearsal 3
   Purpose     Applies the last log backups that reached frdbk01 and brings the Amarillo
               copies into service. At most 15 minutes of entries are lost. Afterward run
               scripts 20, 21 and 22 here with NewServer set to FRDSQL12, then move the alias
               to frdsql12. FrioDW has to be restored from its last backup.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(DrServer)' = N'$' + N'(DrServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

CREATE OR ALTER PROCEDURE #RunJob @Job sysname
AS
BEGIN
    /* Starts an Agent job, waits for it to end and fails if it failed. */
    SET NOCOUNT ON;
    DECLARE @id uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Job),
            @since datetime = DATEADD(SECOND, -2, GETDATE()), @last int, @status int, @msg nvarchar(400), @n int = 0;
    IF @id IS NULL BEGIN SET @msg = N'Job not found: ' + @Job; THROW 51001, @msg, 1; END;
    /* let a run that is already in progress finish */
    WHILE EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a
                  WHERE a.job_id = @id AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
                    AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
        WAITFOR DELAY '00:00:03';
    SELECT @last = ISNULL(MAX(instance_id), 0) FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0;
    EXEC msdb.dbo.sp_start_job @job_id = @id, @output_flag = 0;
    WHILE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0 AND instance_id > @last)
    BEGIN
        WAITFOR DELAY '00:00:03';
        SET @n += 1;
        IF @n > 1200 BEGIN SET @msg = N'Job has run for more than an hour: ' + @Job; THROW 51002, @msg, 1; END;
    END;
    SELECT TOP (1) @status = run_status FROM msdb.dbo.sysjobhistory
    WHERE  job_id = @id AND step_id = 0 AND instance_id > @last ORDER BY instance_id DESC;
    IF @status <> 1 BEGIN SET @msg = N'Job did not succeed: ' + @Job; THROW 51003, @msg, 1; END;
    PRINT CONVERT(char(8), GETDATE(), 108) + N'  ' + @Job + N' finished';
END;
GO

BEGIN TRY
    EXEC #RunJob N'LSCopy_$(NewServer)_MilkTrack';      EXEC #RunJob N'LSRestore_$(NewServer)_MilkTrack';
    EXEC #RunJob N'LSCopy_$(NewServer)_ProducerPay';    EXEC #RunJob N'LSRestore_$(NewServer)_ProducerPay';
    EXEC #RunJob N'LSCopy_$(NewServer)_LotTrace';       EXEC #RunJob N'LSRestore_$(NewServer)_LotTrace';
END TRY
BEGIN CATCH PRINT 'Not every file could be fetched: ' + ERROR_MESSAGE() + ' The databases come up from what is here.'; END CATCH;
GO
RESTORE DATABASE MilkTrack   WITH RECOVERY;
RESTORE DATABASE ProducerPay WITH RECOVERY;
RESTORE DATABASE LotTrace    WITH RECOVERY;
GO
SELECT destination_database_name, MAX(b.backup_finish_date) AS data_up_to FROM msdb.dbo.restorehistory r JOIN msdb.dbo.backupset b ON b.backup_set_id = r.backup_set_id WHERE r.restore_type = 'L' GROUP BY destination_database_name;
PRINT 'Make sure that FRDSQL11 is off the network before the alias moves.';
GO
```

## scripts/41\_fu\_FRDSQL11\_sunday\_jobs.sql

[Open the file](output/scripts/41_fu_FRDSQL11_sunday_jobs.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   41_fu_FRDSQL11_sunday_jobs.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026. Action LOAD at 03:45. Action IMPORT when A. Freeman says that all paper tickets are in. Action EXTRACTS when the load has ended
   Run by      T. Brooks
   Allow       LOAD runs about 4 to 5.5 hours by itself. The others take 5 minutes
   Purpose     Starts the jobs that could not run in the night and turns on the two that were
               held back. The nightly load finds the plan for Sunday in place and does not
               change it.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Action "LOAD"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF N'$(Action)' NOT IN (N'LOAD', N'IMPORT', N'EXTRACTS') BEGIN RAISERROR('Action must be LOAD, IMPORT or EXTRACTS.', 16, 1); SET NOEXEC ON; END;
GO
USE msdb;
IF N'$(Action)' = N'LOAD' EXEC msdb.dbo.sp_start_job @job_name = N'DW - Nightly load';
IF N'$(Action)' = N'IMPORT'
BEGIN
    EXEC msdb.dbo.sp_update_job @job_name = N'PPAY - Import tickets', @enabled = 1;
    EXEC msdb.dbo.sp_start_job  @job_name = N'PPAY - Import tickets';
END;
IF N'$(Action)' = N'EXTRACTS'
BEGIN
    EXEC msdb.dbo.sp_update_job @job_name = N'DW - Refresh extracts', @enabled = 1;
    EXEC msdb.dbo.sp_start_job  @job_name = N'DW - Refresh extracts';
END;
GO
/* State of the jobs that matter on the first days */
SELECT j.name, j.enabled, h.run_date, h.run_time, h.run_duration, CASE h.run_status WHEN 1 THEN 'succeeded' WHEN 0 THEN 'FAILED' WHEN 3 THEN 'cancelled' ELSE 'no run yet' END AS last_result
FROM msdb.dbo.sysjobs j OUTER APPLY (SELECT TOP (1) * FROM msdb.dbo.sysjobhistory x WHERE x.job_id = j.job_id AND x.step_id = 0 ORDER BY x.instance_id DESC) h ORDER BY j.name;
SELECT PlanDate, COUNT(*) AS Routes, MIN(GeneratedAt) AS FirstWritten FROM FrioDW.dbo.DispatchPlan WHERE PlanDate >= DATEADD(DAY, -1, CAST(GETDATE() AS date)) GROUP BY PlanDate ORDER BY PlanDate;
GO
```

## scripts/42\_fu\_FRDSQL11\_register\_check.sql

[Open the file](output/scripts/42_fu_FRDSQL11_register_check.sql) · SQL code, 2 KB

```
/* ==============================================================================================
   42_fu_FRDSQL11_register_check.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        21 June at 06:00, 12:00 and 18:00, then daily to 24 June. Again after each change of compatibility level
   Run by      T. Brooks. F. Luna from 29 June
   Allow       1 minute
   Purpose     Compares the fifteen registered statements with the production baseline
               (DBS-07 7.1) and shows the Enterprise features in use, log shipping and disk
               delays.
   Stop if     a statement shows OVER LIMIT with more than 100 executions. Look at its plans
               in Query Store and force the earlier plan, or call N. Pruitt.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Since "2026-06-21T03:30:00"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

EXEC DBAdmin.cr0117.usp_CheckRegister @Since = '$(Since)', @FailPct = 15;
GO
SELECT primary_database, last_backup_date, DATEDIFF(MINUTE, last_backup_date, GETDATE()) AS minutes_old FROM msdb.dbo.log_shipping_monitor_primary;
SELECT DB_NAME(s.database_id) AS db, f.physical_name, s.num_of_reads, s.io_stall_read_ms / NULLIF(s.num_of_reads, 0) AS avg_read_ms, s.io_stall_write_ms / NULLIF(s.num_of_writes, 0) AS avg_write_ms
FROM sys.dm_io_virtual_file_stats(NULL, NULL) s JOIN sys.master_files f ON f.database_id = s.database_id AND f.file_id = s.file_id WHERE s.num_of_reads > 1000 ORDER BY avg_read_ms DESC;
SELECT cntr_value AS page_life_expectancy_s FROM sys.dm_os_performance_counters WHERE counter_name = N'Page life expectancy' AND object_name LIKE N'%Buffer Manager%';
GO
```

## scripts/43\_fu\_FRDSQL11\_report\_limits.sql

[Open the file](output/scripts/43_fu_FRDSQL11_report_limits.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   43_fu_FRDSQL11_report_limits.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 20:00, and Monday 22 June, 17:00. Not from 23 June (freeze F3)
   Run by      T. Brooks
   Allow       2 minutes
   Purpose     Resource Governor does not exist in Standard Edition 2022. Since 2019 it has
               kept reports from slowing the scale house. This script gives every report
               statement seen so far the same limits for parallelism (4) and memory grant (15
               percent) through Query Store hints. The processor cap of 35 percent has no
               substitute.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Action "APPLY"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF N'$(Action)' NOT IN (N'APPLY', N'REVERT') BEGIN RAISERROR('Action must be APPLY or REVERT.', 16, 1); SET NOEXEC ON; END;
GO
DECLARE @db sysname, @sql nvarchar(max);
DECLARE d CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace'), (N'FrioDW')) v(n);
OPEN d; FETCH NEXT FROM d INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'USE ' + QUOTENAME(@db) + N';
    DECLARE @q bigint, @n int = 0;
    DECLARE c CURSOR LOCAL STATIC FOR SELECT q.query_id FROM sys.query_store_query q WHERE q.object_id > 0 AND OBJECT_SCHEMA_NAME(q.object_id) = N''rpt''
        AND ((@a = N''APPLY'' AND NOT EXISTS (SELECT 1 FROM sys.query_store_query_hints h WHERE h.query_id = q.query_id)) OR (@a = N''REVERT'' AND EXISTS (SELECT 1 FROM sys.query_store_query_hints h WHERE h.query_id = q.query_id)));
    OPEN c; FETCH NEXT FROM c INTO @q;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        IF @a = N''APPLY'' EXEC sys.sp_query_store_set_hints @query_id = @q, @query_hints = N''OPTION (MAXDOP 4, MAX_GRANT_PERCENT = 15)'';
        ELSE EXEC sys.sp_query_store_clear_hints @query_id = @q;
        SET @n += 1;
        FETCH NEXT FROM c INTO @q;
    END;
    CLOSE c; DEALLOCATE c;
    PRINT DB_NAME() + N'': '' + CAST(@n AS nvarchar(10)) + N'' report statements changed'';';
    EXEC sys.sp_executesql @sql, N'@a nvarchar(10)', N'$(Action)';
    FETCH NEXT FROM d INTO @db;
END;
CLOSE d; DEALLOCATE d;
GO
```

## scripts/44\_fu\_FRDSQL11\_settlement\_compare.sql

[Open the file](output/scripts/44_fu_FRDSQL11_settlement_compare.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   44_fu_FRDSQL11_settlement_compare.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Monday 22 June 2026, 09:00. Also in rehearsals 3 and 4, and before any later change to ProducerPay
   Run by      T. Brooks, with B. Contreras
   Allow       about 45 minutes
   Purpose     Runs a TRIAL settlement for a month that has been paid and compares every line
               with the final run that was paid on the old server. Must show no difference.
               At compatibility level 160 rehearsal 2 paid 1,229 of 3,697 lines.
   Stop if     any line differs. Tell B. Contreras and N. Pruitt at once.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar PayPeriod "2026-05"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

USE ProducerPay;
DECLARE @paid int = (SELECT MAX(RunId) FROM dbo.SettlementRun WHERE PayPeriod = '$(PayPeriod)' AND RunType = 'F' AND StatusCode = 'OK'), @trial int, @diff int;
IF @paid IS NULL THROW 51070, 'No final run for this month.', 1;
EXEC dbo.usp_BuildSettlement @PayPeriod = '$(PayPeriod)', @RunType = 'T', @RunId = @trial OUTPUT;
SELECT RunId, COUNT(*) AS Lines, COUNT(DISTINCT ProducerId) AS Producers, SUM(NetCwt) AS NetCwt, SUM(GrossPay) AS GrossPay FROM dbo.SettlementLine WHERE RunId IN (@paid, @trial) GROUP BY RunId;
SELECT * INTO #d FROM (
    (SELECT 'paid, not in trial' AS side, SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay FROM dbo.SettlementLine WHERE RunId = @paid
     EXCEPT SELECT 'paid, not in trial', SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay FROM dbo.SettlementLine WHERE RunId = @trial)
    UNION ALL
    (SELECT 'in trial, not paid', SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay FROM dbo.SettlementLine WHERE RunId = @trial
     EXCEPT SELECT 'in trial, not paid', SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay FROM dbo.SettlementLine WHERE RunId = @paid)) z;
SET @diff = @@ROWCOUNT;
SELECT TOP (200) * FROM #d ORDER BY SettlementTicketId, side;
EXEC dbo.usp_ReconcileTickets @PayPeriod = '$(PayPeriod)';      -- normally about a dozen hand tickets from Bovina
IF @diff = 0 PRINT 'EQUAL. The new server pays the same as the old one.'; ELSE THROW 51071, 'The trial differs from the paid run. ProducerPay must not be used for payments.', 1;
GO
```

## scripts/45\_fu\_FRDSQL11\_lottrace\_160.sql

[Open the file](output/scripts/45_fu_FRDSQL11_lottrace_160.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   45_fu_FRDSQL11_lottrace_160.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 19 July 2026, 00:15 (no freeze, packaging lines down)
   Run by      T. Brooks. Checked by F. Luna
   Allow       5 minutes, then a week of observation
   Purpose     Raises LotTrace from compatibility level 130 to 160. usp_TraceBack was 61
               percent slower at 160. With the older estimator (run R3) it was 5 percent
               faster than today, so a hint gives it that estimator. Set Action to REVERT to
               go back.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Action "APPLY"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF N'$(Action)' NOT IN (N'APPLY', N'REVERT') BEGIN RAISERROR('Action must be APPLY or REVERT.', 16, 1); SET NOEXEC ON; END;
IF N'$(Action)' = N'APPLY' AND EXISTS (SELECT 1 FROM sys.databases WHERE name = N'LotTrace' AND compatibility_level <> 130) BEGIN RAISERROR('LotTrace is not at 130. Nothing changed.', 16, 1); SET NOEXEC ON; END;
GO
USE LotTrace;
GO
DECLARE @sql nvarchar(max) = N'
ALTER PROCEDURE dbo.usp_TraceBack @LotCode varchar(20)
AS
SET NOCOUNT ON;
SELECT l.LotCode, lv.VatId, d.SiloId, t.TicketNo, t.ProducerId, t.TruckNo, t.WeighInTime, t.AntibioticResult
FROM   dbo.Lot l
JOIN   dbo.LotVat lv  ON lv.LotId = l.LotId
JOIN   dbo.SiloDraw d ON d.VatId = lv.VatId
JOIN   MilkTrack.dbo.ScaleTicket t ON t.SiloId = d.SiloId AND t.WeighInTime <= d.DrawnAt AND t.WeighInTime > DATEADD(HOUR, -72, d.DrawnAt)
WHERE  l.LotCode = @LotCode
ORDER  BY lv.VatId, t.WeighInTime' + IIF(N'$(Action)' = N'APPLY', N'
OPTION (USE HINT (''FORCE_LEGACY_CARDINALITY_ESTIMATION''));      -- CR-2026-0117', N';');
EXEC sys.sp_executesql @sql;
GO
USE master;
IF N'$(Action)' = N'APPLY' ALTER DATABASE LotTrace SET COMPATIBILITY_LEVEL = 160; ELSE ALTER DATABASE LotTrace SET COMPATIBILITY_LEVEL = 130;
SELECT name, compatibility_level, SYSDATETIME() AS changed_at FROM sys.databases WHERE name = N'LotTrace';
PRINT 'Run script 42 with Since set to the time shown, after 1, 8 and 24 hours and daily for a week. One statement OVER LIMIT: run this script with REVERT.';
GO
```

## scripts/46\_fu\_FRDSQL11\_friodw\_160.sql

[Open the file](output/scripts/46_fu_FRDSQL11_friodw_160.sql) · SQL code, 2 KB

```
/* ==============================================================================================
   46_fu_FRDSQL11_friodw_160.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Monday 20 July 2026, 07:30, after the nightly load (no freeze)
   Run by      F. Luna. Checked by T. Brooks
   Allow       2 minutes, then two nights of observation
   Purpose     Raises FrioDW from compatibility level 130 to 160. In rehearsal 2 the load
               used 15 percent less processor time at 160 and no statement got slower by more
               than 10 percent. Set Action to REVERT to go back.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Action "APPLY"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF N'$(Action)' NOT IN (N'APPLY', N'REVERT') BEGIN RAISERROR('Action must be APPLY or REVERT.', 16, 1); SET NOEXEC ON; END;
GO
USE master;
IF N'$(Action)' = N'APPLY' ALTER DATABASE FrioDW SET COMPATIBILITY_LEVEL = 160; ELSE ALTER DATABASE FrioDW SET COMPATIBILITY_LEVEL = 130;
SELECT name, compatibility_level FROM sys.databases WHERE name = N'FrioDW';
GO
/* Duration of the last 14 nightly loads, hh:mm:ss */
SELECT TOP (14) h.run_date, STUFF(STUFF(RIGHT('000000' + CAST(h.run_duration AS varchar(6)), 6), 5, 0, ':'), 3, 0, ':') AS duration, h.run_status
FROM msdb.dbo.sysjobhistory h JOIN msdb.dbo.sysjobs j ON j.job_id = h.job_id WHERE j.name = N'DW - Nightly load' AND h.step_id = 0 ORDER BY h.instance_id DESC;
GO
```

## scripts/47\_fu\_FRDSQL01\_final\_backup.sql

[Open the file](output/scripts/47_fu_FRDSQL01_final_backup.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   47_fu_FRDSQL01_final_backup.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Tuesday 21 July 2026, 08:00 (decision D5, 30 days after the move)
   Run by      F. Luna
   Allow       about 5 hours
   Purpose     Recovers the old databases for the last time, sets them read-only and writes
               the final backups, which are kept seven years (DBS-07 6.2). After this
               FRDSQL01 can be switched off. Do not run it while going back is still
               possible.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar CutoverDate "2026-06-21"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF GETDATE() < DATEADD(DAY, 30, CAST('$(CutoverDate)' AS datetime)) BEGIN RAISERROR('Too early: 30 days have not passed.', 16, 1); SET NOEXEC ON; END;
GO
USE master;
EXEC master.sys.xp_create_subdir N'\\frdbk01\sqlbackup\RETIRED_FRDSQL01_keep_7_years';
DECLARE @db sysname, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW', N'DBAdmin', N'master', N'msdb') ORDER BY database_id;
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF DATABASEPROPERTYEX(@db, 'Status') = N'RESTORING' BEGIN SET @sql = N'RESTORE DATABASE ' + QUOTENAME(@db) + N' WITH RECOVERY;'; EXEC sys.sp_executesql @sql; END;
    IF @db NOT IN (N'master', N'msdb', N'DBAdmin') BEGIN SET @sql = N'ALTER DATABASE ' + QUOTENAME(@db) + N' SET READ_ONLY WITH ROLLBACK IMMEDIATE;'; EXEC sys.sp_executesql @sql; END;
    SET @sql = N'BACKUP DATABASE ' + QUOTENAME(@db) + N' TO DISK = N''\\frdbk01\sqlbackup\RETIRED_FRDSQL01_keep_7_years\' + @db + N'_final.bak'' WITH COPY_ONLY, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
    RESTORE VERIFYONLY FROM DISK = N''\\frdbk01\sqlbackup\RETIRED_FRDSQL01_keep_7_years\' + @db + N'_final.bak'' WITH CHECKSUM;';
    EXEC sys.sp_executesql @sql;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
PRINT 'Final backups written and verified. Keep certificate FRD_TDE_2021 and its password for the same seven years: without it the ProducerPay backup cannot be read.';
GO
```

## scripts/48\_fu\_FRDSQL11\_milktrack\_160.sql

[Open the file](output/scripts/48_fu_FRDSQL11_milktrack_160.sql) · SQL code, 3 KB

```
/* ==============================================================================================
   48_fu_FRDSQL11_milktrack_160.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Tuesday 18 August 2026, 02:00 (no freeze until 23 August)
   Run by      T. Brooks. Checked by F. Luna
   Allow       2 minutes, then five days of observation
   Purpose     Raises MilkTrack from compatibility level 110 to 160 and keeps the older
               estimator for the whole database. With the new estimator four scale house
               statements were 61 to 286 percent slower in rehearsal 2. Set Action to REVERT
               to go back.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Action "APPLY"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF N'$(Action)' NOT IN (N'APPLY', N'REVERT') BEGIN RAISERROR('Action must be APPLY or REVERT.', 16, 1); SET NOEXEC ON; END;
GO
/* The estimator is set first, so that there is no moment at 160 with the new one */
USE MilkTrack;
IF N'$(Action)' = N'APPLY' ALTER DATABASE SCOPED CONFIGURATION SET LEGACY_CARDINALITY_ESTIMATION = ON;
GO
USE master;
IF N'$(Action)' = N'APPLY' ALTER DATABASE MilkTrack SET COMPATIBILITY_LEVEL = 160; ELSE ALTER DATABASE MilkTrack SET COMPATIBILITY_LEVEL = 110;
GO
USE MilkTrack;
IF N'$(Action)' = N'REVERT' ALTER DATABASE SCOPED CONFIGURATION SET LEGACY_CARDINALITY_ESTIMATION = OFF;
SELECT name, compatibility_level, SYSDATETIME() AS changed_at FROM sys.databases WHERE name = N'MilkTrack';
SELECT name, value FROM sys.database_scoped_configurations WHERE name = N'LEGACY_CARDINALITY_ESTIMATION';
PRINT 'Run script 42 with Since set to the time shown, after 15 minutes, 1, 8 and 24 hours and daily. One statement OVER LIMIT: run this script with REVERT.';
GO
```

## scripts/49\_fu\_FRDSQL11\_producerpay\_160.sql

[Open the file](output/scripts/49_fu_FRDSQL11_producerpay_160.sql) · SQL code, 7 KB

```
/* ==============================================================================================
   49_fu_FRDSQL11_producerpay_160.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Friday 18 September 2026, 18:00, and only if B. Contreras has signed the comparison on the test server
   Run by      T. Brooks. Checked by F. Luna, with B. Contreras
   Allow       about 1 hour
   Purpose     Corrects the settlement procedures and then raises ProducerPay from
               compatibility level 120 to 160. From level 130 SQL Server converts datetime to
               datetime2 exactly (.003 becomes .0033333), so WeighOutTime in the two
               databases is no longer equal and two thirds of the lines are lost. If the
               trial settlement differs, the script goes back to 120 by itself.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar PayPeriod "2026-08"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

USE ProducerPay;
GO
CREATE OR ALTER PROCEDURE dbo.usp_ImportTickets @PayPeriod char(7)
AS
/* Runs daily 04:40 - job PPAY - Import tickets. Split loads are halved by route office after import.
   CR-2026-0117: times are compared as datetime, so the result does not depend on the compatibility level. */
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @from datetime = CAST(@PayPeriod + '-01' AS datetime);
INSERT dbo.SettlementTicket (PayPeriod, ProducerId, TruckNo, WeighOutTime, NetLb)
SELECT @PayPeriod, t.ProducerId, t.TruckNo, t.WeighOutTime, t.NetLb
FROM   MilkTrack.dbo.ScaleTicket t
WHERE  t.WeighOutTime >= @from AND t.WeighOutTime < DATEADD(MONTH, 1, @from) AND t.StatusCode = 'CL'
  AND  t.WeighOutTime > (SELECT CAST(ISNULL(MAX(LastWeighOut), '19000101') AS datetime) FROM dbo.ImportWatermark WHERE PayPeriod = @PayPeriod);
UPDATE dbo.ImportWatermark SET LastWeighOut = (SELECT MAX(WeighOutTime) FROM MilkTrack.dbo.ScaleTicket WHERE StatusCode = 'CL'), UpdatedAt = SYSDATETIME() WHERE PayPeriod = @PayPeriod;
GO
CREATE OR ALTER PROCEDURE dbo.usp_BuildSettlement @PayPeriod char(7), @RunType char(1), @RunId int OUTPUT   -- T trial, F final
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
INSERT dbo.SettlementRun (PayPeriod, RunType, StartedAt, StartedBy) VALUES (@PayPeriod, @RunType, SYSDATETIME(), SUSER_SNAME());
SET @RunId = SCOPE_IDENTITY();

INSERT dbo.SettlementLine (RunId, SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay)
SELECT @RunId, st.SettlementTicketId, st.ProducerId,
       st.NetLb * st.SplitPct / 10000.0,
       st.NetLb * st.SplitPct / 100.0 * fat.ResultValue / 100.0,
       st.NetLb * st.SplitPct / 100.0 * pro.ResultValue / 100.0,
       st.NetLb * st.SplitPct / 100.0 * oso.ResultValue / 100.0,
       (350.0 - scc.ResultValue) * pr.SccRate,
       st.NetLb * st.SplitPct / 100.0 * ( fat.ResultValue / 100.0 * pr.FatPrice + pro.ResultValue / 100.0 * pr.ProteinPrice + oso.ResultValue / 100.0 * pr.OtherSolidsPrice )
         + st.NetLb * st.SplitPct / 10000.0 * ( pr.ProducerPriceDiff + (350.0 - scc.ResultValue) * pr.SccRate )
FROM   dbo.SettlementTicket st
JOIN   MilkTrack.dbo.ScaleTicket t     ON t.TruckNo = st.TruckNo AND t.WeighOutTime = CAST(st.WeighOutTime AS datetime)      -- CR-2026-0117
JOIN   MilkTrack.dbo.ComponentTest fat ON fat.TicketId = t.TicketId AND fat.ProducerId = st.ProducerId AND fat.ComponentCode = 'FAT'
JOIN   MilkTrack.dbo.ComponentTest pro ON pro.TicketId = t.TicketId AND pro.ProducerId = st.ProducerId AND pro.ComponentCode = 'PRO'
JOIN   MilkTrack.dbo.ComponentTest oso ON oso.TicketId = t.TicketId AND oso.ProducerId = st.ProducerId AND oso.ComponentCode = 'OSO'
JOIN   MilkTrack.dbo.ComponentTest scc ON scc.TicketId = t.TicketId AND scc.ProducerId = st.ProducerId AND scc.ComponentCode = 'SCC'
JOIN   dbo.ComponentPrice pr           ON pr.PayPeriod = st.PayPeriod
WHERE  st.PayPeriod = @PayPeriod;

UPDATE dbo.SettlementRun SET FinishedAt = SYSDATETIME(), LineCount = @@ROWCOUNT, StatusCode = 'OK' WHERE RunId = @RunId;
GO
CREATE OR ALTER PROCEDURE dbo.usp_ReconcileTickets @PayPeriod char(7)
AS
/* Lists settlement tickets with no scale ticket. Normally a dozen or so, hand tickets from Bovina receiving point. */
SET NOCOUNT ON;
SELECT st.SettlementTicketId, st.ProducerId, st.TruckNo, st.WeighOutTime, st.NetLb
FROM   dbo.SettlementTicket st
WHERE  st.PayPeriod = @PayPeriod
  AND  NOT EXISTS (SELECT 1 FROM MilkTrack.dbo.ScaleTicket t WHERE t.TruckNo = st.TruckNo AND t.WeighOutTime = CAST(st.WeighOutTime AS datetime))      -- CR-2026-0117
ORDER  BY st.ProducerId, st.WeighOutTime;
GO
USE master;
ALTER DATABASE ProducerPay SET COMPATIBILITY_LEVEL = 160;
GO
USE ProducerPay;
DECLARE @paid int = (SELECT MAX(RunId) FROM dbo.SettlementRun WHERE PayPeriod = '$(PayPeriod)' AND RunType = 'F' AND StatusCode = 'OK'), @trial int, @bad int = 1, @why nvarchar(400) = N'';
BEGIN TRY
    EXEC dbo.usp_BuildSettlement @PayPeriod = '$(PayPeriod)', @RunType = 'T', @RunId = @trial OUTPUT;
    SELECT RunId, COUNT(*) AS Lines, SUM(GrossPay) AS GrossPay FROM dbo.SettlementLine WHERE RunId IN (@paid, @trial) GROUP BY RunId;
    SELECT @bad = COUNT(*) FROM dbo.SettlementLine a LEFT JOIN dbo.SettlementLine b ON b.RunId = @trial AND b.SettlementTicketId = a.SettlementTicketId
    WHERE a.RunId = @paid AND (b.RunId IS NULL OR a.GrossPay <> b.GrossPay OR a.NetCwt <> b.NetCwt);      -- paid, but missing or different in the trial
    SELECT @bad += COUNT(*) FROM dbo.SettlementLine b WHERE b.RunId = @trial AND NOT EXISTS (SELECT 1 FROM dbo.SettlementLine a WHERE a.RunId = @paid AND a.SettlementTicketId = b.SettlementTicketId);      -- in the trial, but never paid
END TRY
BEGIN CATCH SET @why = LEFT(ERROR_MESSAGE(), 400); IF @@TRANCOUNT > 0 ROLLBACK; END CATCH;
IF @bad > 0 OR @paid IS NULL
BEGIN
    ALTER DATABASE ProducerPay SET COMPATIBILITY_LEVEL = 120;
    RAISERROR('Trial settlement differs or failed. ProducerPay is back at 120. %s', 16, 1, @why);
END
ELSE PRINT 'EQUAL. ProducerPay stays at 160. Run script 42 daily until 22 September.';
GO
```
