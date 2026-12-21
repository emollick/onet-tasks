**From:** Anna Hollis <ahollis@kingsriverherd.com>
**To:** Stephen Ramirez <sramirez@kingsriverherd.com>
**Date:** Tuesday, March 10, 2026, 7:52 AM
**Subject:** Fwd: db02 is ready for its numbers

Hi Stephen,

Homer's note is below. The new database server is in the rack (finally!!) and it needs its settings worked out before we load anything. Could you do the whole set, please? Bruce's standard is attached and it still applies. He wrote it, I signed it, let's stick to it.

Three things back by end of day Friday the 13th:

1. the settings file for db02 (.conf)
2. the script with the role and table settings (.sql)
3. the parameter sheet (.xlsx), which goes in the server binder

Homer will install straight from 1 and 2, so please have them ready to run. Oh, and Joe says the pool sizes aren't changing, so don't let him talk you into it later.

Thanks a million. There are peaches in the break room, the canned kind, sorry, it's March.

Anna

---------- Forwarded message ---------
**From:** Homer Parker <hparker@kingsriverherd.com>
**To:** Anna Hollis <ahollis@kingsriverherd.com>
**Date:** Monday, March 9, 2026, 4:38 PM
**Subject:** db02 is ready for its numbers

Anna,

db02 is up with Postgres 16 on stock settings. I pulled everything I could think of off both boxes:

- db02_hostinfo.txt: hardware, disk tests, what else runs there
- db01_pg_settings.csv: what the old server runs today
- db01_table_stats.csv: 13 weeks of table activity
- db01_wal_snapshots.csv: every 15 minutes for two weeks, month end included
- db01_tempfiles log, same two weeks
- Joe's connection list

Plan is a practice dump and restore on Monday the 16th, then the real one Saturday the 21st. The table script runs after the restore. Old db01 gets wiped and becomes the standby the week after.

I also need the number for vm.nr_hugepages. Put it on the sheet and I'll set it before I restart.

Homer
