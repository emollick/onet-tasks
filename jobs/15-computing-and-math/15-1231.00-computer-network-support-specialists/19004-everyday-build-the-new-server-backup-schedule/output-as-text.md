# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RCW\_Backup\_Schedule\_from\_2026-08-29.xlsx

[Open the file](output/RCW_Backup_Schedule_from_2026-08-29.xlsx) · Excel workbook, 95 KB

**Sheet: Job schedule**

| Backup job schedule |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Russell Creek Window &amp; Door Company, IT Department. Effective Saturday 29 August 2026. Standard IT-014 rev. 6. All times Central. |   |   |   |   |   |   |   |   |   |   |   |   |
| All jobs: backup server RCW-BKP01, encrypted with the site key, servers processed one after another in the order shown. |   |   |   |   |   |   |   |   |   |   |   |   |
| Start days are the calendar days on which the job starts. Weeknight jobs that start after midnight belong to the night before, so they run Monday to Saturday, not Sunday to Friday. |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter the First run date with each job. Without it the new incrementals would start on the night of Friday 28 August, before any full is on RCW-REPO02 and while the present jobs are still running. |   |   |   |   |   |   |   |   |   |   |   |   |
| Approved by Kathryn Wilson: |   |   |   |   | Date: |   |   |   |   |   |   |   |
| Job | Run | Tier | Servers, in processing order | Start days | Start time | Planned duration | Planned finish | Finish day | Destination | Retention | First run | Note |
| Columbia |   |   |   |   |   |   |   |   |   |   |   |   |
| CLB-T1-ERPDB | Full | 1 | RCW-ERPDB01 | Saturday | 23:15 | 04:34 | 03:49 | Sunday | RCW-REPO02 | 35 days | 2026-08-29 |   |
| CLB-T1-ERPDB | Incremental | 1 | RCW-ERPDB01 | Sunday to Friday | 21:00 | 00:41 | 21:41 | Same day | RCW-REPO02 | 35 days | 2026-08-30 | Finished before MRP starts at 00:30 |
| CLB-T1-ERPAPP | Full | 1 | RCW-ERPAPP01, RCW-ERPAPP02<br>RCW-EDI01 | Saturday | 17:45 | 01:13 | 18:58 | Saturday | RCW-REPO02 | 35 days | 2026-08-29 |   |
| CLB-T1-ERPAPP | Incremental | 1 | RCW-ERPAPP01, RCW-ERPAPP02<br>RCW-EDI01 | Sunday to Friday | 22:00 | 00:05 | 22:05 | Same day | RCW-REPO02 | 35 days | 2026-08-30 | Finished before MRP starts at 00:30 |
| CLB-T1-CFG | Full | 1 | RCW-CFG01 | Sunday | 08:00 | 01:25 | 09:25 | Sunday | RCW-REPO02 | 35 days | 2026-08-30 | Clear of price file publication, 22:00 to 22:30 |
| CLB-T1-CFG | Incremental | 1 | RCW-CFG01 | Sunday to Friday | 21:00 | 00:10 | 21:10 | Same day | RCW-REPO02 | 35 days | 2026-08-30 | Finished before price file publication at 22:00 |
| CLB-T1-HRPAY | Full | 1 | RCW-HRPAY01 | Sunday | 03:30 | 00:26 | 03:56 | Sunday | RCW-REPO02 | 35 days | 2026-08-30 |   |
| CLB-T1-HRPAY | Incremental | 1 | RCW-HRPAY01 | Sunday to Friday | 22:15 | 00:03 | 22:18 | Same day | RCW-REPO02 | 35 days | 2026-08-30 | Clear of the Thursday payroll run, 20:00 to 22:00 |
| CLB-T1-DC | Full | 1 | RCW-DC01, RCW-DC02 | Sunday | 03:00 | 00:23 | 03:23 | Sunday | RCW-REPO02 | 35 days | 2026-08-30 |   |
| CLB-T1-DC | Incremental | 1 | RCW-DC01, RCW-DC02 | Sunday to Friday | 22:15 | 00:02 | 22:17 | Same day | RCW-REPO02 | 35 days | 2026-08-30 |   |
| CLB-T2-FS01 | Full | 2 | RCW-FS01 | Saturday | 18:15 | 09:37 | 03:52 | Sunday | RCW-REPO02 | 28 days | 2026-08-29 |   |
| CLB-T2-FS01 | Incremental | 2 | RCW-FS01 | Sunday to Friday | 21:00 | 00:37 | 21:37 | Same day | RCW-REPO02 | 28 days | 2026-08-30 |   |
| CLB-T2-FS02 | Full | 2 | RCW-FS02 | Saturday | 16:00 | 11:51 | 03:51 | Sunday | RCW-REPO02 | 28 days | 2026-08-29 | Physical server on 1 GbE, planned at 110 MB/s |
| CLB-T2-FS02 | Incremental | 2 | RCW-FS02 | Sunday to Friday | 21:45 | 00:29 | 22:14 | Same day | RCW-REPO02 | 28 days | 2026-08-30 |   |
| CLB-T2-IMAGING | Full | 2 | RCW-DOC01 | Saturday | 20:15 | 05:17 | 01:32 | Sunday | RCW-REPO02 | 28 days | 2026-08-29 |   |
| CLB-T2-IMAGING | Incremental | 2 | RCW-DOC01 | Sunday to Friday | 22:30 | 00:07 | 22:37 | Same day | RCW-REPO02 | 28 days | 2026-08-30 |   |
| CLB-T2-BI | Full | 2 | RCW-BI01 | Sunday | 09:30 | 01:51 | 11:21 | Sunday | RCW-REPO02 | 28 days | 2026-08-30 | New. Clear of the warehouse load, 03:15 to 04:15 |
| CLB-T2-BI | Incremental | 2 | RCW-BI01 | Sunday to Friday | 22:30 | 00:14 | 22:44 | Same day | RCW-REPO02 | 28 days | 2026-08-30 | New. Clear of the warehouse load, 03:15 to 04:15. Simple recovery model, so no log job |
| CLB-T2-SUPPORT | Full | 2 | RCW-NMS01, RCW-VCTR01<br>RCW-VOIP01, RCW-LBL01 | Sunday | 01:45 | 01:10 | 02:55 | Sunday | RCW-REPO02 | 28 days | 2026-08-30 | After the network configuration collection, 21:00 to 21:40. RCW-NMS01 runs first |
| CLB-T2-SUPPORT | Incremental | 2 | RCW-NMS01, RCW-VCTR01<br>RCW-VOIP01, RCW-LBL01 | Sunday to Friday | 21:45 | 00:05 | 21:50 | Same day | RCW-REPO02 | 28 days | 2026-08-30 | After the network configuration collection, 21:00 to 21:40. RCW-NMS01 runs first |
| CLB-T3-GENERAL | Full | 3 | RCW-PRT01, RCW-RLY01<br>RCW-WSUS01, RCW-RDS01<br>RCW-RDS02 | Sunday | 10:30 | 02:15 | 12:45 | Sunday | RCW-REPO02 | 14 days | 2026-08-30 |   |
| Plant 2, Greensburg |   |   |   |   |   |   |   |   |   |   |   |   |
| P2-T1-DC | Full | 1 | P2-DC01 | Saturday | 08:00 | 00:40 | 08:40 | Saturday | RCW-REPO02 | 35 days | 2026-08-29 |   |
| P2-T1-DC | Incremental | 1 | P2-DC01 | Monday to Saturday | 01:45 | 00:04 | 01:49 | Same day | RCW-REPO02 | 35 days | 2026-08-31 |   |
| P2-T1-MESDB | Full | 1 | P2-MESDB01 | Sunday | 08:00 | 02:41 | 10:41 | Sunday | RCW-REPO02 | 35 days | 2026-08-30 |   |
| P2-T1-MESDB | Incremental | 1 | P2-MESDB01 | Monday to Saturday | 01:00 | 00:39 | 01:39 | Same day | RCW-REPO02 | 35 days | 2026-08-31 |   |
| P2-T2-FILES | Full | 2 | P2-FS01, P2-CUT01 | Saturday | 08:45 | 09:11 | 17:56 | Saturday | RCW-REPO02 | 28 days | 2026-08-29 | P2-CUT01 is new |
| P2-T2-FILES | Incremental | 2 | P2-FS01, P2-CUT01 | Monday to Saturday | 02:00 | 00:59 | 02:59 | Same day | RCW-REPO02 | 28 days | 2026-08-31 | P2-CUT01 is new |
| P2-T3-PRINT | Full | 3 | P2-PRT01 | Sunday | 11:30 | 00:28 | 11:58 | Sunday | RCW-REPO02 | 14 days | 2026-08-30 |   |
| Plant 3, Burkesville |   |   |   |   |   |   |   |   |   |   |   |   |
| P3-T1-DC | Full | 1 | P3-DC01 | Saturday | 12:00 | 01:41 | 13:41 | Saturday | RCW-REPO02 | 35 days | 2026-08-29 |   |
| P3-T1-DC | Incremental | 1 | P3-DC01 | Sunday to Friday | 22:45 | 00:07 | 22:52 | Same day | RCW-REPO02 | 35 days | 2026-08-30 |   |
| P3-T1-OVNDB | Full | 1 | P3-OVN01 | Sunday | 08:00 | 02:14 | 10:14 | Sunday | RCW-REPO02 | 35 days | 2026-08-30 |   |
| P3-T1-OVNDB | Incremental | 1 | P3-OVN01 | Sunday to Friday | 22:00 | 00:27 | 22:27 | Same day | RCW-REPO02 | 35 days | 2026-08-30 |   |
| P3-T2-FILES | Full | 2 | P3-FS01 | Saturday | 14:00 | 06:10 | 20:10 | Saturday | RCW-REPO02 | 28 days | 2026-08-29 |   |
| P3-T2-FILES | Incremental | 2 | P3-FS01 | Sunday to Friday | 23:00 | 00:35 | 23:35 | Same day | RCW-REPO02 | 28 days | 2026-08-30 |   |
| P3-T3-PRINT | Full | 3 | P3-PRT01 | Sunday | 10:30 | 00:43 | 11:13 | Sunday | RCW-REPO02 | 14 days | 2026-08-30 |   |
| Russell Springs distribution center |   |   |   |   |   |   |   |   |   |   |   |   |
| RS-T1-DC | Full | 1 | RS-DC01 | Sunday | 08:00 | 02:20 | 10:20 | Sunday | RCW-REPO02 | 35 days | 2026-08-30 |   |
| RS-T1-DC | Incremental | 1 | RS-DC01 | Monday to Saturday | 00:45 | 00:14 | 00:59 | Same day | RCW-REPO02 | 35 days | 2026-08-31 |   |
| RS-T1-WMSDB | Full | 1 | RS-WMS01 | Saturday | 19:00 | 04:03 | 23:03 | Saturday | RCW-REPO02 | 35 days | 2026-08-29 |   |
| RS-T1-WMSDB | Incremental | 1 | RS-WMS01 | Sunday to Friday | 23:30 | 01:00 | 00:30 | Next day | RCW-REPO02 | 35 days | 2026-08-30 |   |
| RS-T2-FILES | Full | 2 | RS-FS01 | Saturday | 14:00 | 03:35 | 17:35 | Saturday | RCW-REPO02 | 28 days | 2026-08-29 | New |
| RS-T2-FILES | Incremental | 2 | RS-FS01 | Monday to Saturday | 01:15 | 00:22 | 01:37 | Same day | RCW-REPO02 | 28 days | 2026-08-31 | New |
| Transaction logs, databases in the full recovery model. Small, so no duration is planned (IT-014 section 4): they do not count as streams and may run at any time. Start time is that of the first run; each then repeats every 60 minutes, day and night. |   |   |   |   |   |   |   |   |   |   |   |   |
| CLB-LOG-ERPDB | Transaction log | 1 | RCW-ERPDB01 | Every day, hourly | 01:00 | Small | Before the next hourly run |   | RCW-REPO02 | 35 days | 2026-08-29 | Disable SQLLOG-ALL before the six log jobs first run. The last Friday night run normally ends by 00:50 |
| CLB-LOG-CFG | Transaction log | 1 | RCW-CFG01 | Every day, hourly | 01:30 | Small | Before the next hourly run |   | RCW-REPO02 | 35 days | 2026-08-29 |   |
| CLB-LOG-HRPAY | Transaction log | 1 | RCW-HRPAY01 | Every day, hourly | 01:45 | Small | Before the next hourly run |   | RCW-REPO02 | 35 days | 2026-08-29 |   |
| P2-LOG-MESDB | Transaction log | 1 | P2-MESDB01 | Every day, hourly | 01:15 | Small | Before the next hourly run |   | RCW-REPO02 | 35 days | 2026-08-29 | At :15 to fall only twice in the 22:30 to 00:30 cut file period |
| P3-LOG-OVNDB | Transaction log | 1 | P3-OVN01 | Every day, hourly | 01:30 | Small | Before the next hourly run |   | RCW-REPO02 | 35 days | 2026-08-29 |   |
| RS-LOG-WMSDB | Transaction log | 1 | RS-WMS01 | Every day, hourly | 01:45 | Small | Before the next hourly run |   | RCW-REPO02 | 35 days | 2026-08-29 |   |
| Tape |   |   |   |   |   |   |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Week view**

| Week view by time of day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| When each system is being backed up, every week from Saturday 29 August 2026. All times Central. Dates shown are those of the first week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Transaction logs of the six full recovery databases also run every hour of every day. They are small and not drawn. |   |   |   |   |   |   |   | Weekend full |   |   |   |   |   |   |   |
| Saturday 08:00 to Sunday 08:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| System | Job | Run | Start | Finish | 2026-08-29 08:00 |   |   |   | 2026-08-29 09:00 |   |   |   | 2026-08-29 10:00 |   |   |
|   |   |   |   |   | 2026-08-29 08:00 | 2026-08-29 08:15 | 2026-08-29 08:30 | 2026-08-29 08:45 | 2026-08-29 09:00 | 2026-08-29 09:15 | 2026-08-29 09:30 | 2026-08-29 09:45 | 2026-08-29 10:00 | 2026-08-29 10:15 | 2026-08-29 10:30 |
| Columbia |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Engineering file server, CAD and CNC (RCW-FS02) | CLB-T2-FS02 | Full | 2026-08-29 16:00 | 2026-08-30 03:51 |   |   |   |   |   |   |   |   |   |   |   |
| ERP application servers and EDI gateway (RCW-ERPAPP01, RCW-ERPAPP02, RCW-EDI01) | CLB-T1-ERPAPP | Full | 2026-08-29 17:45 | 2026-08-29 18:58 |   |   |   |   |   |   |   |   |   |   |   |
| Corporate file server (RCW-FS01) | CLB-T2-FS01 | Full | 2026-08-29 18:15 | 2026-08-30 03:52 |   |   |   |   |   |   |   |   |   |   |   |
| Document imaging (RCW-DOC01) | CLB-T2-IMAGING | Full | 2026-08-29 20:15 | 2026-08-30 01:32 |   |   |   |   |   |   |   |   |   |   |   |
| ERP database (RCW-ERPDB01) | CLB-T1-ERPDB | Full | 2026-08-29 23:15 | 2026-08-30 03:49 |   |   |   |   |   |   |   |   |   |   |   |
| Network management, virtualization manager, telephones, label printing (RCW-NMS01, RCW-VCTR01, RCW-VOIP01, RCW-LBL01) | CLB-T2-SUPPORT | Full | 2026-08-30 01:45 | 2026-08-30 02:55 |   |   |   |   |   |   |   |   |   |   |   |
| Domain controllers (RCW-DC01, RCW-DC02) | CLB-T1-DC | Full | 2026-08-30 03:00 | 2026-08-30 03:23 |   |   |   |   |   |   |   |   |   |   |   |
| HR and payroll (RCW-HRPAY01) | CLB-T1-HRPAY | Full | 2026-08-30 03:30 | 2026-08-30 03:56 |   |   |   |   |   |   |   |   |   |   |   |
| Plant 2, Greensburg |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Domain controller (P2-DC01) | P2-T1-DC | Full | 2026-08-29 08:00 | 2026-08-29 08:40 | F | F | F |   |   |   |   |   |   |   |   |
| Plant file server, cut optimization (P2-FS01, P2-CUT01) | P2-T2-FILES | Full | 2026-08-29 08:45 | 2026-08-29 17:56 |   |   |   | F | F | F | F | F | F | F | F |
| Plant 3, Burkesville |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Domain controller (P3-DC01) | P3-T1-DC | Full | 2026-08-29 12:00 | 2026-08-29 13:41 |   |   |   |   |   |   |   |   |   |   |   |
| Plant file server (P3-FS01) | P3-T2-FILES | Full | 2026-08-29 14:00 | 2026-08-29 20:10 |   |   |   |   |   |   |   |   |   |   |   |
| Russell Springs distribution center |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Distribution file server (RS-FS01) | RS-T2-FILES | Full | 2026-08-29 14:00 | 2026-08-29 17:35 |   |   |   |   |   |   |   |   |   |   |   |
| Warehouse management (RS-WMS01) | RS-T1-WMSDB | Full | 2026-08-29 19:00 | 2026-08-29 23:03 |   |   |   |   |   |   |   |   |   |   |   |
| Streams in use on the backup server (limit 4) |   |   |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Sunday 08:00 to Monday 08:00, with the Sunday night run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| System | Job | Run | Start | Finish | 2026-08-30 08:00 |   |   |   | 2026-08-30 09:00 |   |   |   | 2026-08-30 10:00 |   |   |
|   |   |   |   |   | 2026-08-30 08:00 | 2026-08-30 08:15 | 2026-08-30 08:30 | 2026-08-30 08:45 | 2026-08-30 09:00 | 2026-08-30 09:15 | 2026-08-30 09:30 | 2026-08-30 09:45 | 2026-08-30 10:00 | 2026-08-30 10:15 | 2026-08-30 10:30 |
| Columbia |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dealer configurator and quotes (RCW-CFG01) | CLB-T1-CFG | Full | 2026-08-30 08:00 | 2026-08-30 09:25 | F | F | F | F | F | F |   |   |   |   |   |
| Reporting warehouse (RCW-BI01) | CLB-T2-BI | Full | 2026-08-30 09:30 | 2026-08-30 11:21 |   |   |   |   |   |   | F | F | F | F | F |
| Print, mail relay, updates, remote desktops (RCW-PRT01, RCW-RLY01, RCW-WSUS01, RCW-RDS01, RCW-RDS02) | CLB-T3-GENERAL | Full | 2026-08-30 10:30 | 2026-08-30 12:45 |   |   |   |   |   |   |   |   |   |   | F |
| ERP database (RCW-ERPDB01) | CLB-T1-ERPDB | Incremental | 2026-08-30 21:00 | 2026-08-30 21:41 |   |   |   |   |   |   |   |   |   |   |   |
| Dealer configurator and quotes (RCW-CFG01) | CLB-T1-CFG | Incremental | 2026-08-30 21:00 | 2026-08-30 21:10 |   |   |   |   |   |   |   |   |   |   |   |
| Corporate file server (RCW-FS01) | CLB-T2-FS01 | Incremental | 2026-08-30 21:00 | 2026-08-30 21:37 |   |   |   |   |   |   |   |   |   |   |   |
| Network management, virtualization manager, telephones, label printing (RCW-NMS01, RCW-VCTR01, RCW-VOIP01, RCW-LBL01) | CLB-T2-SUPPORT | Incremental | 2026-08-30 21:45 | 2026-08-30 21:50 |   |   |   |   |   |   |   |   |   |   |   |
| Engineering file server, CAD and CNC (RCW-FS02) | CLB-T2-FS02 | Incremental | 2026-08-30 21:45 | 2026-08-30 22:14 |   |   |   |   |   |   |   |   |   |   |   |
| ERP application servers and EDI gateway (RCW-ERPAPP01, RCW-ERPAPP02, RCW-EDI01) | CLB-T1-ERPAPP | Incremental | 2026-08-30 22:00 | 2026-08-30 22:05 |   |   |   |   |   |   |   |   |   |   |   |
| HR and payroll (RCW-HRPAY01) | CLB-T1-HRPAY | Incremental | 2026-08-30 22:15 | 2026-08-30 22:18 |   |   |   |   |   |   |   |   |   |   |   |
| Domain controllers (RCW-DC01, RCW-DC02) | CLB-T1-DC | Incremental | 2026-08-30 22:15 | 2026-08-30 22:17 |   |   |   |   |   |   |   |   |   |   |   |
| Document imaging (RCW-DOC01) | CLB-T2-IMAGING | Incremental | 2026-08-30 22:30 | 2026-08-30 22:37 |   |   |   |   |   |   |   |   |   |   |   |
| Reporting warehouse (RCW-BI01) | CLB-T2-BI | Incremental | 2026-08-30 22:30 | 2026-08-30 22:44 |   |   |   |   |   |   |   |   |   |   |   |
| Plant 2, Greensburg |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shop floor tracking (P2-MESDB01) | P2-T1-MESDB | Full | 2026-08-30 08:00 | 2026-08-30 10:41 | F | F | F | F | F | F | F | F | F | F | F |
| Print server (P2-PRT01) | P2-T3-PRINT | Full | 2026-08-30 11:30 | 2026-08-30 11:58 |   |   |   |   |   |   |   |   |   |   |   |
| Shop floor tracking (P2-MESDB01) | P2-T1-MESDB | Incremental | 2026-08-31 01:00 | 2026-08-31 01:39 |   |   |   |   |   |   |   |   |   |   |   |
| Domain controller (P2-DC01) | P2-T1-DC | Incremental | 2026-08-31 01:45 | 2026-08-31 01:49 |   |   |   |   |   |   |   |   |   |   |   |
| Plant file server, cut optimization (P2-FS01, P2-CUT01) | P2-T2-FILES | Incremental | 2026-08-31 02:00 | 2026-08-31 02:59 |   |   |   |   |   |   |   |   |   |   |   |
| Plant 3, Burkesville |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tempering furnace historian (P3-OVN01) | P3-T1-OVNDB | Full | 2026-08-30 08:00 | 2026-08-30 10:14 | F | F | F | F | F | F | F | F | F |   |   |
| Print server (P3-PRT01) | P3-T3-PRINT | Full | 2026-08-30 10:30 | 2026-08-30 11:13 |   |   |   |   |   |   |   |   |   |   | F |
| Tempering furnace historian (P3-OVN01) | P3-T1-OVNDB | Incremental | 2026-08-30 22:00 | 2026-08-30 22:27 |   |   |   |   |   |   |   |   |   |   |   |
| Domain controller (P3-DC01) | P3-T1-DC | Incremental | 2026-08-30 22:45 | 2026-08-30 22:52 |   |   |   |   |   |   |   |   |   |   |   |
| Plant file server (P3-FS01) | P3-T2-FILES | Incremental | 2026-08-30 23:00 | 2026-08-30 23:35 |   |   |   |   |   |   |   |   |   |   |   |
| Russell Springs distribution center |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Domain controller (RS-DC01) | RS-T1-DC | Full | 2026-08-30 08:00 | 2026-08-30 10:20 | F | F | F | F | F | F | F | F | F | F |   |
| Warehouse management (RS-WMS01) | RS-T1-WMSDB | Incremental | 2026-08-30 23:30 | 2026-08-31 00:30 |   |   |   |   |   |   |   |   |   |   |   |
| Domain controller (RS-DC01) | RS-T1-DC | Incremental | 2026-08-31 00:45 | 2026-08-31 00:59 |   |   |   |   |   |   |   |   |   |   |   |
| Distribution file server (RS-FS01) | RS-T2-FILES | Incremental | 2026-08-31 01:15 | 2026-08-31 01:37 |   |   |   |   |   |   |   |   |   |   |   |
| Tape library |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (33 more rows and more columns in the original file)

**Sheet: Disk use**

| Planned disk use on RCW-REPO02 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| At the weekly peak: the new full is written and the expired chain is still present (IT-014 section 6). 1 TB is 1,000 GB. |   |   |   |   |   |   |   |   |
| Tier | One full, GB | Fulls on disk | Fulls, TB | One incremental, GB | Incrementals on disk | Incrementals, TB | Total, TB | Share of use |
| Tier 1, kept 35 days | 2508.8 | 7 | 17.5616 | 285.2 | 36 | 10.2672 | 27.8288 | 0.2287 |
| Tier 2, kept 28 days | 11698 | 6 | 70.188 | 573.62 | 30 | 17.2086 | 87.3966 | 0.7181 |
| Tier 3, kept 14 days | 1120.8 | 4 | 4.4832 | 0 | 0 | 0 | 4.4832 | 0.0368 |
| Transaction logs, all six databases |   |   |   |   |   |   | 2 | 0.0164 |
| Planned use at the weekly peak |   |   | 92.2328 |   |   | 27.4758 | 121.709 | 1 |
| Against capacity |   |   |   |   |   |   |   |   |
| Usable capacity, TB | 160 |   |   |   |   |   |   |   |
| Planned use, TB | 121.709 |   |   |   |   |   |   |   |
| Planned use, share of usable | 0.7607 |   |   |   |   |   |   |   |
| Limit, share of usable | 0.8 |   |   |   |   |   |   |   |
| Limit, TB | 128 |   |   |   |   |   |   |   |
| Room left below the limit, TB | 6.2914 |   |   |   |   |   |   |   |
| Growth |   |   |   |   |   |   |   |   |
| In the four weeks of history every full grew by about 0.4 percent a week. At that rate the planned peak rises by about 0.34 TB a week and reaches the 80 percent limit in about 18 weeks, in late December 2026. The plan should be recalculated before then. |   |   |   |   |   |   |   |   |
| The repository starts empty. The full number of Tier 1 chains is first on disk after the fulls of Saturday 10 October, the seventh weekend. |   |   |   |   |   |   |   |   |
| Largest jobs at the weekly peak |   |   |   |   |   |   |   |   |
| Job | One full, GB | One incremental, GB | At peak, TB | Share of use |   |   |   |   |
| CLB-T2-FS01 | 3656.4 | 230.9 | 28.8654 | 0.2372 |   |   |   |   |
| CLB-T2-IMAGING | 3047.8 | 63.4 | 20.1888 | 0.1659 |   |   |   |   |
| CLB-T2-FS02 | 2795.9 | 109.7 | 20.0664 | 0.1649 |   |   |   |   |
| CLB-T1-ERPDB | 1096.9 | 162.2 | 13.5175 | 0.1111 |   |   |   |   |
| CLB-T2-BI | 690 | 82.8 | 6.624 | 0.0544 |   |   |   |   |

**Sheet: Tape rotation**

| Tape rotation, weekend sets of 29 August to 26 September 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Courier: Lake Cumberland Records Storage, account RCW-2207, 10:00 at the Columbia receiving desk. Sets are named for the Saturday on which the fulls start. |   |   |   |   |   |   |   |   |
| Set (Saturday) | Type | Barcode 1 | Barcode 2 | Last written (set date) | Copy to tape starts | Collected by courier | Return date | Note |
| 2026-08-29 | Weekly | RCW031L8 | RCW032L8 | 2026-07-11 | 2026-08-30 | 2026-08-31 | 2026-09-28 |   |
| 2026-09-05 | Monthly, September 2026 | RCW003L8 | RCW004L8 | 2026-07-18 | 2026-09-06 | 2026-09-08 | 2027-09-13 | First Saturday of the month. No courier on Labor Day, 7 September, so collected Tuesday. Twelve months falls on Wednesday 8 September 2027; next run is Monday |
| 2026-09-12 | Weekly | RCW007L8 | RCW008L8 | 2025-09-06 | 2026-09-13 | 2026-09-14 | 2026-10-12 | September 2025 monthly set, back 8 September. Oldest on hand, so used before RCW035L8 and RCW036L8 |
| 2026-09-19 | Weekly | RCW035L8 | RCW036L8 | 2026-07-25 | 2026-09-20 | 2026-09-21 | 2026-10-19 |   |
| 2026-09-26 | Weekly | RCW001L8 | RCW002L8 | 2026-08-08 | 2026-09-27 | 2026-09-28 | 2026-10-26 |   |
| Each copy starts Sunday 12:00, is planned to finish Monday 03:08 and must finish by Monday 08:00. This includes Labor Day weekend, when the tapes are packed for Tuesday. |   |   |   |   |   |   |   |   |
| Tapes in each set |   |   |   |   |   |   |   |   |
| Tier 1 and Tier 2 fulls, GB written |   | 14206.8 |   |   |   |   |   |   |
| Cartridge capacity, GB |   | 12000 |   |   |   |   |   |   |
| Cartridges needed |   | 2 |   |   |   |   |   |   |
| Scratch tapes on hand at each copy, oldest last-written date first |   |   |   |   |   |   |   |   |
| Copy starts | Pair used | Last written (set date) |   | Also on hand, left for later (last written) |   |   |   |   |
| 2026-08-30 | RCW031L8, RCW032L8 | 2026-07-11 |   | RCW003L8, RCW004L8 (18 July 2026); RCW035L8, RCW036L8 (25 July 2026) |   |   |   |   |
| 2026-09-06 | RCW003L8, RCW004L8 | 2026-07-18 |   | RCW035L8, RCW036L8 (25 July 2026) |   |   |   |   |
| 2026-09-13 | RCW007L8, RCW008L8 | 2025-09-06 |   | RCW035L8, RCW036L8 (25 July 2026); RCW001L8, RCW002L8 (8 August 2026) |   |   |   |   |
| 2026-09-20 | RCW035L8, RCW036L8 | 2026-07-25 |   | RCW001L8, RCW002L8 (8 August 2026); RCW005L8, RCW006L8 (15 August 2026) |   |   |   |   |
| 2026-09-27 | RCW001L8, RCW002L8 | 2026-08-08 |   | RCW005L8, RCW006L8 (15 August 2026); RCW027L8, RCW028L8 (22 August 2026) |   |   |   |   |
| Receiving desk: courier runs |   |   |   |   |   |   |   |   |
| Courier run, 10:00 | Tapes out |   |   | Tapes due back, scratch on arrival |   |   |   |   |
| 2026-08-24 | RCW027L8, RCW028L8 (set of 22 August, already assigned) |   |   | RCW035L8, RCW036L8 |   |   |   |   |
| 2026-08-31 | RCW031L8, RCW032L8 |   |   | None due |   |   |   |   |
| 2026-09-08 | RCW003L8, RCW004L8 |   |   | RCW001L8, RCW002L8, RCW007L8, RCW008L8 |   |   |   |   |
| 2026-09-14 | RCW007L8, RCW008L8 |   |   | RCW005L8, RCW006L8 |   |   |   |   |
| 2026-09-21 | RCW035L8, RCW036L8 |   |   | RCW027L8, RCW028L8 |   |   |   |   |
| 2026-09-28 | RCW001L8, RCW002L8 |   |   | RCW031L8, RCW032L8 |   |   |   |   |
| The sets of 12, 19 and 26 September depend on tapes coming back on 8 September. If that run is missed, use RCW035L8 and RCW036L8 for the set of 12 September. RCW017L8 and RCW018L8 are withdrawn and are not used. |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks against IT-014 and the operating calendar |   |   |   |
|---|---|---|---|
| Planned figures are taken from the other sheets and follow any change made there. |   |   |   |
| Rule | Limit | Planned | Where the margin is smallest |
| Coverage |   |   |   |
| Servers in service and not exempt, each in one job | 33 | 33 | 26 Tier 1 and Tier 2, 7 Tier 3. Includes RCW-BI01, P2-CUT01 and RS-FS01 |
| Weekend |   |   |   |
| Saturday start fulls clear of Sunday maintenance | Sunday 05:00 | 2026-08-30 03:56 | CLB-T1-HRPAY finishes last |
| Columbia: last full inside the weekend window | Sunday 20:00 | 2026-08-30 12:45 | CLB-T3-GENERAL |
| Plant 2, Greensburg: last full inside the weekend window | Sunday 20:00 | 2026-08-30 11:58 | P2-T3-PRINT |
| Plant 3, Burkesville: last full inside the weekend window | Sunday 20:00 | 2026-08-30 11:13 | P3-T3-PRINT |
| Russell Springs distribution center: last full inside the weekend window | Sunday 20:00 | 2026-08-30 10:20 | RS-T1-DC |
| Last Tier 1 and Tier 2 full, before the tape copy | Sunday 12:00 | 2026-08-30 11:21 | CLB-T2-BI. The 40 minutes allow for an overrun |
| Tape copy finished | Monday 08:00 | 2026-08-31 03:08 | Also clear of Sunday maintenance |
| Weeknights |   |   |   |
| Columbia: last incremental inside the window | 21:00 to 05:00 | 22:44 | CLB-T2-BI |
| Plant 2, Greensburg: last incremental inside the window | 01:00 to 04:30 | 02:59 | P2-T2-FILES |
| Plant 3, Burkesville: last incremental inside the window | 21:30 to 04:30 | 23:35 | P3-T2-FILES |
| Russell Springs distribution center: last incremental inside the window | 23:30 to 04:30 | 01:37 | RS-T2-FILES |
| Reserved periods |   |   |   |
| RCW-ERPDB01 incremental, before MRP | Finished by 00:30 | 21:00 to 21:41 |   |
| RCW-ERPAPP01 and 02 incremental, clear of MRP | Not 00:30 to 03:00 | 22:00 to 22:05 | MRP runs Monday to Saturday mornings, so it does not touch the fulls |
| RCW-CFG01 incremental | Not 22:00 to 22:30 | 21:00 to 21:10 | The full is on Sunday from 08:00 |
| RCW-HRPAY01 incremental | Not Thursday 20:00 to 22:00 | 22:15 to 22:18 |   |
| RCW-NMS01 incremental, after the configuration collection | After 21:40 | 21:45 to 21:50 |   |
| RCW-NMS01 full, after the configuration collection | After Saturday 21:40 | 01:45 to 02:55 | Runs early Sunday |
| RCW-BI01 incremental | Not 03:15 to 04:15 | 22:30 to 22:44 |   |
| RCW-BI01 full | Not 03:15 to 04:15 | 09:30 to 11:21 |   |
| Capacity |   |   |   |
| Streams at once, Saturday and Sunday | 4 | 4 | Sunday night reaches 4 with the tape copy still running |
| Streams at once, Monday to Friday nights | 4 | 3 |   |
| Planned disk use | 80% of usable | 0.7607 |   |
| Cartridges in each tape set | Two assigned | 2 |   |
| Assumptions |   |   |   |
| IT-014 does not fix a name for the tape job. CLB-TAPE-WEEKLY follows the present TAPE-WEEKLY with the site code added. |   |   |   |
| The largest GB read and the largest GB written of each server are taken separately, even where they fall in different runs. |   |   |   |
| New servers are planned at the used GB in the inventory of 17 August. Compare with the first run and revise if needed. |   |   |   |
| Log backups from Plant 2 run through the 22:30 to 00:30 cut file period because IT-014 requires them at least hourly, day and night, and allows them at any time. |   |   |   |
| Until a database has its first full on RCW-REPO02, a restore uses its last backup on RCW-REPO01 and the new logs. |   |   |   |

**Sheet: Planning figures**

| Planning figures |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sizes from job history 20 July to 16 August 2026 and the server inventory of 17 August. Rates from the RCW-REPO02 acceptance sheet. Blue figures are inputs. |   |   |   |   |   |   |   |   |
| Rates and allowances |   |   |   |   |   |   |   |   |
| Source | Weekend MB/s | Weeknight MB/s | Basis |   |   |   |   |   |
| Columbia | 200 | 200 | Per stream |   |   |   |   |   |
| RCW-FS02 | 110 | 110 | Per stream, 1 GbE |   |   |   |   |   |
| Plant 2 | 50 | 25 | 400 / 200 Mbps, whole site |   |   |   |   |   |
| Plant 3 | 18.75 | 12.5 | 150 / 100 Mbps, whole site |   |   |   |   |   |
| Russell Springs DC | 12.5 | 6.25 | 100 / 50 Mbps, whole site |   |   |   |   |   |
| Disk to tape | 300 |   | One drive |   |   |   |   |   |
| Allowance added to duration | 0.15 |   |   |   |   |   |   |   |
| Written, new servers | 0.6 |   |   |   |   |   |   |   |
| Servers in the schedule |   |   |   |   |   |   |   |   |
| Server | Site | Tier | Job | Full, GB read | Full, GB written | Incremental, GB read | Incremental, GB written | Basis |
| RCW-ERPDB01 | Columbia | 1 | CLB-T1-ERPDB | 2849.7 | 1096.9 | 422.4 | 162.2 | Largest completed run in the job history |
| RCW-ERPAPP01 | Columbia | 1 | CLB-T1-ERPAPP | 312 | 156.5 | 15.5 | 7.8 | Largest completed run in the job history |
| RCW-ERPAPP02 | Columbia | 1 | CLB-T1-ERPAPP | 297.9 | 150.1 | 17.8 | 9 | Largest completed run in the job history |
| RCW-EDI01 | Columbia | 1 | CLB-T1-ERPAPP | 146 | 76.6 | 11.5 | 6 | Largest completed run in the job history |
| RCW-CFG01 | Columbia | 1 | CLB-T1-CFG | 883.7 | 368.6 | 97 | 41.1 | Largest completed run in the job history |
| RCW-HRPAY01 | Columbia | 1 | CLB-T1-HRPAY | 264 | 107.5 | 27.7 | 11.2 | Largest completed run in the job history |
| RCW-DC01 | Columbia | 1 | CLB-T1-DC | 120.9 | 58.5 | 6.5 | 3.1 | Largest completed run in the job history |
| RCW-DC02 | Columbia | 1 | CLB-T1-DC | 116.9 | 56.1 | 5.2 | 2.5 | Largest completed run in the job history |
| RCW-FS01 | Columbia | 2 | CLB-T2-FS01 | 6020.8 | 3656.4 | 382.2 | 230.9 | Largest completed run in the job history |
| RCW-FS02 | Columbia | 2 | CLB-T2-FS02 | 4080.1 | 2795.9 | 161.5 | 109.7 | Largest completed run in the job history |
| RCW-DOC01 | Columbia | 2 | CLB-T2-IMAGING | 3307.5 | 3047.8 | 68.4 | 63.4 | Largest completed run in the job history |
| RCW-BI01 | Columbia | 2 | CLB-T2-BI | 1150 | 690 | 138 | 82.8 | New server, no history: 1,150 GB used, 12% daily change (inventory) |
| RCW-NMS01 | Columbia | 2 | CLB-T2-SUPPORT | 238 | 120.7 | 20.5 | 10.4 | Largest completed run in the job history |
| RCW-VCTR01 | Columbia | 2 | CLB-T2-SUPPORT | 214 | 108 | 13 | 6.4 | Largest completed run in the job history |
| RCW-VOIP01 | Columbia | 2 | CLB-T2-SUPPORT | 161.9 | 88.6 | 8.6 | 4.8 | Largest completed run in the job history |
| RCW-LBL01 | Columbia | 2 | CLB-T2-SUPPORT | 108.9 | 54.6 | 5.2 | 2.6 | Largest completed run in the job history |
| RCW-PRT01 | Columbia | 3 | CLB-T3-GENERAL | 93.9 | 47.6 | None | None | Largest completed run in the job history |
| RCW-RLY01 | Columbia | 3 | CLB-T3-GENERAL | 58 | 29.2 | None | None | Largest completed run in the job history |
| RCW-WSUS01 | Columbia | 3 | CLB-T3-GENERAL | 775.6 | 746.9 | None | None | Largest completed run in the job history |
| RCW-RDS01 | Columbia | 3 | CLB-T3-GENERAL | 240.9 | 122 | None | None | Largest completed run in the job history |
| RCW-RDS02 | Columbia | 3 | CLB-T3-GENERAL | 236 | 118.1 | None | None | Largest completed run in the job history |
| P2-DC01 | Plant 2 | 1 | P2-T1-DC | 103.9 | 50.3 | 5.2 | 2.5 | Largest completed run in the job history |
| P2-MESDB01 | Plant 2 | 1 | P2-T1-MESDB | 417.8 | 177.1 | 49.9 | 20.7 | Largest completed run in the job history |
| P2-FS01 | Plant 2 | 2 | P2-T2-FILES | 1244.8 | 727.7 | 61.7 | 36.3 | Largest completed run in the job history |
| P2-CUT01 | Plant 2 | 2 | P2-T2-FILES | 190 | 114 | 15.2 | 9.12 | New server, no history: 190 GB used, 8% daily change (inventory) |
| P2-PRT01 | Plant 2 | 3 | P2-T3-PRINT | 71 | 35.9 | None | None | Largest completed run in the job history |
| P3-DC01 | Plant 3 | 1 | P3-T1-DC | 97.9 | 47.1 | 4.3 | 2 | Largest completed run in the job history |
| P3-OVN01 | Plant 3 | 1 | P3-T1-OVNDB | 131 | 52.8 | 17.1 | 6.8 | Largest completed run in the job history |
| P3-FS01 | Plant 3 | 2 | P3-T2-FILES | 361.9 | 210.3 | 22.5 | 13 | Largest completed run in the job history |
| P3-PRT01 | Plant 3 | 3 | P3-T3-PRINT | 42 | 21.1 | None | None | Largest completed run in the job history |
| RS-DC01 | Russell Springs DC | 1 | RS-T1-DC | 91 | 44 | 4.3 | 2.1 | Largest completed run in the job history |
| RS-WMS01 | Russell Springs DC | 1 | RS-T1-WMSDB | 158 | 66.7 | 19.5 | 8.2 | Largest completed run in the job history |
| RS-FS01 | Russell Springs DC | 2 | RS-T2-FILES | 140 | 84 | 7 | 4.2 | New server, no history: 140 GB used, 5% daily change (inventory) |
| Servers not in the schedule |   |   |   |   |   |   |   |   |
| Server | Site | Tier | Reason |   |   |   |   |   |
| RCW-TST01 | Columbia | – | Exempt. Test system, rebuilt |   |   |   |   |   |
| RCW-CAM01 | Columbia | – | Exempt. Recorder keeps its own 30 days |   |   |   |   |   |
| RCW-BKP01 | Columbia | – | Exempt. Exports its configuration to Plant 2 by a built-in task |   |   |   |   |   |
| RCW-VH01 | Columbia | – | Exempt. Virtualization host, rebuilt |   |   |   |   |   |
| RCW-VH02 | Columbia | – | Exempt. Virtualization host, rebuilt |   |   |   |   |   |
| RCW-VH03 | Columbia | – | Exempt. Virtualization host, rebuilt |   |   |   |   |   |
| RCW-FS03 | Columbia | 2 | Retired 12 June 2026. Data moved to RCW-FS01. Was still failing nightly in CLB-FILES |   |   |   |   |   |
| P2-LEG01 | Plant 2 | 2 | Retired 17 July 2026. Replaced by P2-CUT01. Was still failing nightly in P2-ALL |   |   |   |   |   |
