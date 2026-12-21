**#db-changes** · Monday 16 November 2026

**Maxine Brown** 9:04 AM
@Minh Delgado CR-2611-07 is yours. Lordship Fuel & Burner goes on ACFS-SQL03 as BR_LORDSHIP, the first dealer on that server. I need the production build scripts and the monitoring that goes in with them.

**Maxine Brown** 9:06 AM
Three files, plain T-SQL, run in this order around Dmitri's schema script:
- `01_create_BR_LORDSHIP.sql`: the database, filegroups, files, options and first backup. Sized from the trial load per DB-07. Show the sizing.
- `02_monitoring_SQL03.sql`: everything on watch list rev 3, all ten items, collecting and alerting.
- `03_check_BR_LORDSHIP.sql`: proves the build and the monitoring match the standard, the 8.4.2 requirements and the watch list. One row per item, PASS or FAIL.

**Dmitri Johnson** 9:11 AM
Mine runs between 01 and 02. It wants an empty database with the four filegroups in place and stops if they aren't. I've attached it so you can see what sits where. Please don't edit it.

**Maxine Brown** 9:15 AM
Theresa runs all of it Thursday the 19th at 6 PM, from sqlcmd, without you there. So no placeholders and no "adjust as needed". If a number isn't from the standard, the requirements or the watch list, put a comment beside it saying why you chose it.

**Maxine Brown** 9:17 AM
Not in this change: logins, roles, and the backup, CheckDB and index jobs. Theresa has those running. Server settings stay as they are in her inventory.

**Maxine Brown** 9:18 AM
Scripts by end of day Tuesday so I can read them Wednesday. Files are attached.
