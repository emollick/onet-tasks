Anna,

The settings file, the script and the parameter sheet for db02 are done, following Bruce's standard as written. **Homer needs to sort out pgBackRest before Monday's practice load.** There is also one memory question for you before the 21st.

Homer's number is **vm.nr_hugepages = 15800**. It has to be set before he restarts, or PostgreSQL will refuse to start. The install steps are on the Notes tab.

| Setting | db01 | db02 |
|---|---|---|
| max_connections | 400 | 140 |
| shared_buffers | 4GB | 30GB |
| work_mem, everyday logins | 4MB | 16MB |
| work_mem, the two reporting logins | 4MB | 256MB |
| max_wal_size | 1GB | 16GB |
| WAL held for the standby | no limit | 48GB |

**For Homer**
- **pgBackRest before Monday's load:** archiving carries over from db01 and starts at the first restart. If pgBackRest isn't working on db02, WAL piles up on /pgwal. Two full loads could fill that volume and stop the server. db02 can't share db01's backup stanza while db01 is live, so it needs its own, or archiving turned off for the practice.
- **db01 as standby:** don't copy this settings file to it. 30GB of shared_buffers won't fit in a 32 GB machine, so it needs its own file.

**What I tested:** I loaded the settings file on PostgreSQL 16.15 (db02 has 16.11), and every line was accepted. I ran the script twice on an empty copy of the tables, with the same result both times. I couldn't test with real huge pages, so Homer should do the page count check in step 3 of the install order.

I added one setting the standard doesn't cover, max_worker_processes = 10. Without it, only 7 of the 8 parallel workers could run. "Prepared by" and "Approved by" on the sheet are blank for you to fill in.

**Question for you**
- Should Jasper's memory be counted separately? The standard sets aside 4 GB for the system and everything else on the server, but Jasper alone can use 8 GB there. I kept the 4 GB, and it is safe: at worst the file cache dips about 1.4 GB below the standard's floor. Counting Jasper in full changes three numbers: shared_buffers 28GB, effective_cache_size 72GB and vm.nr_hugepages 14800. Changing them later means another restart.

Files are in output/:
- 20-krh-params.conf
- db02_role_table_settings.sql
- db02_parameter_sheet.xlsx
