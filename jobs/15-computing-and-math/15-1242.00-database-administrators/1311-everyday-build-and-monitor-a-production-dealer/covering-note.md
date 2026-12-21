@Maxine Brown The three scripts for CR-2611-07 are ready to read. **They have not been run on SQL Server; I had none here.** I checked them by reading and with a script that tests structure, variables, column counts, and 03's expected values against 01 and 02. Please have copies of all three run on a test instance before Thursday. The server name check in section 1 of 01 and 02 has to be changed in the copies.

**Sizing, month 36**

| Filegroup | Trial GB | Month-36 GB | Files |
|---|---|---|---|
| PRIMARY | – | – | 1 × 4 GB |
| FG_DATA | 4.05 | 5.56 | 1 × 7 GB |
| FG_INDEX | 1.29 | 1.81 | 1 × 3 GB |
| FG_HIST | 3.01 | 6.30 | 1 × 8 GB |
| FG_DOC | 71.84 | 130.77 | 3 × 55 GB |
| Log | – | – | 1 × 8 GB (the minimum) |

After the build, D: is 87.5% free, H: 56.5% and L: 81.7%. The table-by-table working is in the header of 01.

**Thursday, in this order**
```
sqlcmd -S ACFS-SQL03 -E -b -i 01_create_BR_LORDSHIP.sql
sqlcmd -S ACFS-SQL03 -E -b -v DbName="BR_LORDSHIP" -i BurnRate_8.4.2_schema.sql
sqlcmd -S ACFS-SQL03 -E -b -i 02_monitoring_SQL03.sql
sqlcmd -S ACFS-SQL03 -E -b -w 250 -i 03_check_BR_LORDSHIP.sql -o 03_check_BR_LORDSHIP.txt
```

**For Theresa**
- **If any script stops with an error,** don't go on to the next one.
- **01 may pause for up to three minutes.** It waits for the quarter-hour log backup, which would fail on a database with no full backup yet. At 6:00 sharp it will wait about a minute.
- **02 sends one test mail** to DBA Weekday.
- **03 gives 151 rows,** with a count of FAILs on the last line. Run it within 10 minutes of 02.

**How I read the watch list**
- **M05:** tempdb's files are recorded and can warn too, since every dealer shares them.
- **M07:** each condition must hold for three samples by itself; a mix of the two doesn't count.
- **M08:** queries are ranked by plan, so one that changed plan shows as two rows.

**Questions for you**
1. Should Theresa send a test page on Thursday? 02 doesn't page DBA OnCall, so that route stays untested until a real page.
2. Who is on call for the load on 21–22 November? Monitoring will be live, and about 80 GB goes through an 8 GB log. It pages if the log passes 80%.
3. Do you want B: and the system database backups on the next watch list? Rev 3 covers neither, so a full backup drive or a missed master or msdb backup raises no alert from this monitoring. I added nothing for them.

Files are in output/:
- 01_create_BR_LORDSHIP.sql
- 02_monitoring_SQL03.sql
- 03_check_BR_LORDSHIP.sql
