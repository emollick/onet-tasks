# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TideGate\_Build\_Note.docx

[Open the file](output/TideGate_Build_Note.docx) · Word document, 43 KB

For Luis Gardner and Glenda Miller to read before Tyler Haddad loads the files on Monday, July 20, 2026. Prepared by: \[to be entered\] July 15, 2026

The zip has a whole set of files for all nine servers, and meets TG-FS-014 with the three limits below. Each is built as described, so nothing waits on a reply, but please say before Monday if you would have chosen otherwise.

#### 1. Three limits to know about

1.  **If gw-db02 and Phoenix are both away, gate transactions stop** until one is back or the duty engineer gives one command (section 4). With one away they carry on (FS-13, FS-15). FS-15 says never, and read strictly this falls short of it. PostgreSQL cannot drop to one copy by itself, and I did not want a script of mine making that choice at night. The same happens if gw-db01 fails while Phoenix is cut off.

2.  **On the first Sunday of the month the WAL disk cannot hold 12 hours for Phoenix.** Index maintenance writes 310 GiB in 12 hours, 419 GiB with growth; DB-3 leaves 345 GiB, about 7½ hours. After a longer cut gw-db03 catches up from the backup archive instead, without a new copy (FS-18). Every other day in June fits: the worst is 271 GiB with growth.

3.  **Reports and dashboards can still collide, and then dashboards win.** FS-21 and FS-22 conflict only when a job locks a table that a report is reading. The daily partition job did that at 03:15, during the night pack, so I moved it to 05:35. If something else takes such a lock, the report has 45 seconds, then is cancelled and must be rerun. Setting max_standby_streaming_delay to -1 would reverse that.

#### 2. How the sizes were reached

Everything is June as measured plus 35 percent, with one application server out. The working is also beside each setting.

| **Setting**                                 | **Value**                            | **Working**                                                                                                                                                                                              |
|---------------------------------------------|--------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lanes                                       | 44 on each server                    | 38 + 6 at Gate 4, as Glenda agreed on July 7; the spec still says 38. Every server accepts all 44, because after a load balancer failure it may still be counting 22 dead lanes when 22 new ones arrive. |
| tg-web                                      | 16 workers x 64 threads              | 1,900 requests / 2 servers = 950; this gives 1,024. Memory for the whole server: 28.6 of 64 GB.                                                                                                          |
| Pools per server: web, ingest, dash         | 30, 14, 7                            | Busiest 15 minutes: 1,850/s x 14.0 ms; 3,100/s x 4.0 ms; 260/s x 22.0 ms. Times 1.35, / 0.60 = 59, 28, 13 in all, shared over two servers.                                                               |
| Pools per server: lanes, scheduler, reports | 44, 2, 6                             | One connection each. 12 reports / 2 servers = 6, so with all three servers up, 18 can run. Memory and connections allow for 18.                                                                          |
| max_connections                             | 340, all three                       | (30 + 14 + 7 + 44 + 2 + 6) x 3 = 309, + 20 + 5 = 334.                                                                                                                                                    |
| shared_buffers; 2 MB pages                  | 64 GB, 34,200; gw-db03 32 GB, 17,120 | 25 percent of memory. PostgreSQL 16 reports a need of 33,523 and 16,779 pages with these files; 2 percent added.                                                                                         |
| work_mem                                    | 64 MB; gw-db03 40 MB                 | 340 x 2 x 64 MB = 42.5 GB, limit 64. gw-db03: 26.6 GB, limit 32. Reports get 256 MB on their role.                                                                                                       |
| max_wal_size                                | 32 GB                                | Busiest 15 minutes 8.66 GiB (Sunday, June 7) x 1.35 x 1.9 = 22.2 GiB before a checkpoint would start early.                                                                                              |
| WAL kept for standbys                       | 345 GB; gw-db03 155 GB               | 32 + 345 = 377, limit 379 GiB (85 percent of 446). gw-db03: 187, limit 190.                                                                                                                              |
| HAProxy connections                         | 8,000                                | 6,500 + 44 lanes + room for reconnecting. The old pair had 4,000.                                                                                                                                        |
| Backup times (Los Angeles)                  | Full Sun 00:30; diff Mon-Sat 05:30   | Full 176 min x 1.35, ends 04:28. Diff 46 x 1.35, ends 06:32. Night pack 78 x 1.35, ends 04:51, due 05:30. Kept 14 days or more, about 9 TB of 23 free.                                                   |

#### 3. What I decided, and why

- **Deaf lanes.** The likely cause is a firewall, not the lane. TG-02 removes a session after 15 idle minutes and tells neither end. A quiet lane says nothing on its database connection, so its wake-up is lost while the WebSocket stays green. PgBouncer and PostgreSQL now probe idle connections every 30 and 60 seconds. I have not seen the pilot’s firewall, so please run the lane test in section 5.

- **Pooling.** Web, ingest, and dashboards share connections. Lanes, scheduler, and reports each keep their own, because LISTEN, the scheduler lock, and temporary tables break otherwise. session_init is blank and the search path is set on the roles, because a setting made once per connection gets lost when connections are shared.

- **Who waits for what.** Web, lane, and scheduler transactions wait for gw-db02’s disk. If gw-db02 is away they wait for gw-db03’s, which adds about 13 ms to each. Sightings never wait; at most about 0.6 seconds of them are lost in a crash. gw-db03 waits for nobody once promoted.

- **If gw-bk01 is away, the gate comes first.** Once 345 GiB of WAL is waiting (155 on gw-db03), pgBackRest discards it so the disk cannot fill. That is about 21 hours on a weekday, 7½ on the first Sunday. The gate runs on, but the 14-day restore window then has a gap.

- **The old load balancer files are not carried over.** Router ID 51 is taken in VLAN 410, so I used 52 (please add it to the workbook). Multicast is blocked there, the health check took 10 seconds, its weight setting would have stopped a takeover, and 50-second timeouts would cut kiosks and lanes.

- **HAProxy statistics on port 8404 are now HTTPS** (G-6). Monitoring must check the certificate against the gate name.

- **Old primaries can be rewound, not recopied** (wal_log_hints, checksums). This can write more WAL than the pilot did; compression should offset it. If “checkpoint starting: wal” shows in the log, raise max_wal_size and lower the standby limit equally.

**Exceptions to CBT-STD-022.** DB-6: max_worker_processes is 32 on gw-db03, not 16, because a standby will not start with less than its primary. G-2: userlist.txt has its header at the end of line 1, because I could not confirm that PgBouncer 1.22 accepts a comment line there. G-2: Author reads “\[to be entered\]” in every file; please fill it in before loading.

#### 4. On a bad night

To see who is holding copies, on the primary: sudo -u postgres psql -c "SELECT application_name, state, sync_state FROM pg_stat_replication". One line should say sync. A promotion needs no file edited.

| **What happened**                                | **What to do**                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|--------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| gw-db01 fails                                    | Make sure it is off and stays off; if it restarts by itself there are two primaries. Promote gw-db02 with dbswitch; it then holds both addresses. gw-db03 should show sync within a minute. If it does not, gate transactions are waiting: use the next row. Check that all lanes are back, and restart the lane service for any that is not. Once the gate is quiet, run systemctl start pgbackrest-tidegate-diff on gw-bk01, because the archive may miss the last moments of gw-db01. |
| Gate transactions hang, no standby shows sync    | On the primary: systemctl start tidegate-run-alone. Waiting transactions finish at once. There is now one copy only. When a standby shows streaming: systemctl stop tidegate-run-alone. A reboot also ends it.                                                                                                                                                                                                                                                                           |
| Gate transactions hang, gw-db02 still shows sync | Its disk or system is stuck. Stop PostgreSQL on gw-db02 or power it off. gw-db03 takes over within about 10 seconds.                                                                                                                                                                                                                                                                                                                                                                     |
| Only gw-db02, or only Phoenix, is lost           | Gate transactions pause once, about 10 seconds, or not at all for Phoenix. If it is gw-db02, move the read-only address to gw-db01.                                                                                                                                                                                                                                                                                                                                                      |
| Phoenix returns after a long cut                 | It catches up by itself. Then look at wal_status in pg_replication_slots on the primary. If it is lost or unreserved, run the replication slots SQL again on that server (02_replication_slots.sql on gw-db01, 01_replication_slots.sql on gw-db02).                                                                                                                                                                                                                                     |
| The gate address moved                           | Leave it. A quiet lane may need up to 4 minutes to notice (its ping is every 240 seconds). To move it on purpose: systemctl restart keepalived on the load balancer that holds it.                                                                                                                                                                                                                                                                                                       |
| San Pedro is lost                                | Promote gw-db03. It runs alone, with no backups, so arrange one early. TideGate itself needs application servers and firewall rules that do not exist in Phoenix.                                                                                                                                                                                                                                                                                                                        |
| Next day: the old primary comes back             | pg_rewind and pg_basebackup both bring the **other** server’s configuration with them. Put this server’s own files back, add an empty standby.signal owned by postgres, start it, and run its replication slots SQL.                                                                                                                                                                                                                                                                     |

#### 5. Loading order and checks

1.  The vault needs gate_vrrp_pass (8 characters at most), replicator_password, pgb_admin_password, pgb_stats_password, and \_password for tg_web, tg_lane, tg_ingest, tg_sched, tg_report, and tg_dash. Use letters and digits only. Give the TideGate installer the same six.

2.  Load everything outside /pgdata, then reboot the database servers so that the 2 MB pages are reserved. Put both database addresses on: gwdb-rw on gw-db01, gwdb-ro on gw-db02. Keep the sql folders on gw-db01 and gw-db02 for later use.

3.  gw-db01, as postgres, with the pilot’s locale. Then load the /pgdata files, start, and run SQL 01 and 02.

> /usr/pgsql-16/bin/initdb -D /pgdata/16/data --waldir=/pgwal/16/pg_wal \\  
> --data-checksums --encoding=UTF8 --locale=\<as on the pilot\>

4.  gw-db02 and gw-db03, as postgres, changing the slot to gw_db03 on the second. Do not add -R. Load their /pgdata files, including standby.signal, **before** starting; without it they start as separate primaries. Then run the SQL on gw-db02.

> export PGPASSFILE=/var/lib/pgsql/replication.pgpass PGSSLMODE=verify-full  
> export PGSSLROOTCERT=/etc/pki/ca-trust/source/anchors/cbt-ca2.pem  
> /usr/pgsql-16/bin/pg_basebackup -h gwdb-rw.cbt.lan -U replicator -D /pgdata/16/data \\  
> --waldir=/pgwal/16/pg_wal --checkpoint=fast --slot=gw_db02

5.  gw-bk01, as pgbackrest. Then enable both timers.

> pgbackrest --stanza=tidegate stanza-create  
> pgbackrest --stanza=tidegate check  
> pgbackrest --stanza=tidegate --type=full backup

6.  Run the TideGate installer on gw-db01, because pg_hba.conf admits nobody else. Both standbys must be attached, or it will hang. Then run SQL 03 on gw-db01.

7.  Start PgBouncer, TideGate, HAProxy, and keepalived, in that order, and enable all services except tidegate-run-alone.

**Tested:** on PostgreSQL 16.15, three servers on one machine with smaller memory: the SQL, copying, TLS, loss of one standby (10 seconds’ pause), loss of both, catching up from a stand-in archive, promotion of gw-db02 and gw-db03, and rewinding gw-db01. **Not tested:** HAProxy, keepalived, PgBouncer, pgBackRest, and TideGate were not available to me. Please run haproxy -c -f /etc/haproxy/haproxy.cfg and keepalived -t before starting them, and confirm that pgBackRest 2.54.2 accepts backup-standby=prefer.

**Before cutover:** leave a lane quiet for 30 minutes, then send it a truck. Check that SELinux lets HAProxy reach ports 8090 to 8092 and 8099, that the hosts’ firewalls pass VRRP, and that the monitoring agent runs as Linux account pgmon; if not, change one line in pg_ident.conf. /etc/tidegate/pgpass assumes a Linux account named tidegate.

## TideGate\_Server\_Config\_Bundle.zip

[Open the file](output/TideGate_Server_Config_Bundle.zip) · ZIP archive, 48 KB

```
gw-app01/etc/pgbouncer/pgbouncer.ini  (3,962 bytes)
gw-app01/etc/pgbouncer/userlist.txt  (606 bytes)
gw-app01/etc/systemd/system/pgbouncer.service.d/tidegate.conf  (372 bytes)
gw-app01/etc/tidegate/pgpass  (714 bytes)
gw-app01/etc/tidegate/tidegate.conf  (2,320 bytes)
gw-app02/etc/pgbouncer/pgbouncer.ini  (3,962 bytes)
gw-app02/etc/pgbouncer/userlist.txt  (606 bytes)
gw-app02/etc/systemd/system/pgbouncer.service.d/tidegate.conf  (372 bytes)
gw-app02/etc/tidegate/pgpass  (714 bytes)
gw-app02/etc/tidegate/tidegate.conf  (2,320 bytes)
gw-app03/etc/pgbouncer/pgbouncer.ini  (3,962 bytes)
gw-app03/etc/pgbouncer/userlist.txt  (606 bytes)
gw-app03/etc/systemd/system/pgbouncer.service.d/tidegate.conf  (372 bytes)
gw-app03/etc/tidegate/pgpass  (714 bytes)
gw-app03/etc/tidegate/tidegate.conf  (2,320 bytes)
gw-bk01/etc/pgbackrest/conf.d/tidegate.conf  (1,619 bytes)
gw-bk01/etc/systemd/system/pgbackrest-tidegate-diff.service  (429 bytes)
gw-bk01/etc/systemd/system/pgbackrest-tidegate-diff.timer  (743 bytes)
gw-bk01/etc/systemd/system/pgbackrest-tidegate-full.service  (422 bytes)
gw-bk01/etc/systemd/system/pgbackrest-tidegate-full.timer  (746 bytes)
gw-db01/etc/pgbackrest/pgbackrest.conf  (972 bytes)
gw-db01/etc/sysctl.d/90-tidegate.conf  (1,347 bytes)
gw-db01/etc/systemd/system/postgresql-16.service.d/tidegate.conf  (315 bytes)
gw-db01/etc/systemd/system/tidegate-run-alone.service  (961 bytes)
gw-db01/pgdata/16/data/pg_hba.conf  (1,749 bytes)
gw-db01/pgdata/16/data/pg_ident.conf  (424 bytes)
gw-db01/pgdata/16/data/postgresql.conf  (6,911 bytes)
gw-db01/sql/01_site_roles.sql  (1,845 bytes)
gw-db01/sql/02_replication_slots.sql  (1,799 bytes)
gw-db01/sql/03_application_roles.sql  (1,588 bytes)
gw-db01/var/lib/pgsql/replication.pgpass  (270 bytes)
gw-db02/etc/pgbackrest/pgbackrest.conf  (972 bytes)
gw-db02/etc/sysctl.d/90-tidegate.conf  (1,347 bytes)
gw-db02/etc/systemd/system/postgresql-16.service.d/tidegate.conf  (315 bytes)
gw-db02/etc/systemd/system/tidegate-run-alone.service  (961 bytes)
gw-db02/pgdata/16/data/pg_hba.conf  (1,749 bytes)
gw-db02/pgdata/16/data/pg_ident.conf  (424 bytes)
gw-db02/pgdata/16/data/postgresql.conf  (6,940 bytes)
gw-db02/pgdata/16/data/standby.signal  (258 bytes)
gw-db02/sql/01_replication_slots.sql  (1,873 bytes)
gw-db02/var/lib/pgsql/replication.pgpass  (270 bytes)
gw-db03/etc/pgbackrest/pgbackrest.conf  (986 bytes)
gw-db03/etc/sysctl.d/90-tidegate.conf  (1,346 bytes)
gw-db03/etc/systemd/system/postgresql-16.service.d/tidegate.conf  (315 bytes)
gw-db03/pgdata/16/data/pg_hba.conf  (1,749 bytes)
gw-db03/pgdata/16/data/pg_ident.conf  (424 bytes)
gw-db03/pgdata/16/data/postgresql.conf  (6,179 bytes)
gw-db03/pgdata/16/data/standby.signal  (258 bytes)
gw-db03/var/lib/pgsql/replication.pgpass  (270 bytes)
gw-lb01/etc/haproxy/haproxy.cfg  (3,592 bytes)
gw-lb01/etc/keepalived/keepalived.conf  (1,713 bytes)
gw-lb01/etc/sysctl.d/90-tidegate.conf  (298 bytes)
gw-lb02/etc/haproxy/haproxy.cfg  (3,592 bytes)
gw-lb02/etc/keepalived/keepalived.conf  (1,713 bytes)
gw-lb02/etc/sysctl.d/90-tidegate.conf  (298 bytes)
```
