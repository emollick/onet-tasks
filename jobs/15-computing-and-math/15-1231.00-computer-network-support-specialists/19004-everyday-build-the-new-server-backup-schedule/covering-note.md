Mr. Petrov,

The backup schedule is ready for Ms. Wilson's approval and for you to enter on Friday, 28 August. It is one Excel workbook, and its first sheet is the job schedule. I checked every run over five weeks, and all fall inside the site windows, clear of the reserved periods and within four streams.

**The plan**
- **Coverage:** All 33 servers that need backup are in, including RCW-BI01, P2-CUT01 and RS-FS01. RCW-FS03 and P2-LEG01 are out.
- **Plant 2:** The weeknight run is now 01:00 to 02:59.
- **Weekend:** The Tier 1 and Tier 2 fulls finish by Sunday 11:21. The tape copy runs from Sunday 12:00 to Monday 03:08, against the 08:00 limit.
- **Disk:** RCW-REPO02 peaks at 121.7 TB, or 76.1% of usable space, against the 80% limit.
- **Tape:** Each set takes two tapes.

| Set | Tapes | Courier | Return |
|---|---|---|---|
| 29 August | RCW031L8, RCW032L8 | 31 August | 28 September |
| 5 September (monthly) | RCW003L8, RCW004L8 | Tuesday, 8 September | 13 September 2027 |
| 12 September | RCW007L8, RCW008L8 | 14 September | 12 October |
| 19 September | RCW035L8, RCW036L8 | 21 September | 19 October |
| 26 September | RCW001L8, RCW002L8 | 28 September | 26 October |

**When you enter the jobs**
1. Enter the "First run" date with each job. Without it, the new incrementals would start on Friday night, before any full is on the new repository.
2. Weeknight jobs that start after midnight run Monday to Saturday, not Sunday to Friday. This applies to all three Plant 2 jobs and two at Russell Springs.
3. Disable SQLLOG-ALL before 01:00 on Saturday, 29 August, when the new hourly log jobs begin.

**For you and Ms. Wilson to know**
- **Disk growth:** The fulls are growing about 0.4% a week. At that rate, planned use reaches the 80% limit in late December.
- **Plant 2 link:** Two small log backups, at 23:15 and 00:15, fall in the period kept clear for cut files. IT-014 requires hourly logs and allows them at any time. Mr. Graham should be told.
- **Log jobs:** These show no planned finish, because IT-014 gives no size to plan from.
- **New servers:** The three new servers are planned from inventory figures. Please compare them with the first weekend's results.

The week view prints on 11 x 17 paper. I also added a sheet of rule checks and one of the planning figures behind the times.

The workbook is `output/RCW_Backup_Schedule_from_2026-08-29.xlsx`.
