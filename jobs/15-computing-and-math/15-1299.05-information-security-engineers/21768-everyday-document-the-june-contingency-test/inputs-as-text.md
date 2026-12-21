# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-06-06\_carrier\_calls.csv

[Open the file](inputs/2026-06-06_carrier_calls.csv) · CSV table, 1 KB

| call\_id | start\_utc | answer\_utc | end\_utc | from\_number | from\_type | to\_number | route\_plan | destination | disposition | sip\_code | talk\_seconds | recording\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CK741180 | 2026-06-06T14:41:12Z | 2026-06-06T14:41:20Z | 2026-06-06T14:41:58Z | +12065550129 | mobile | +12065550177 | BALLARD-MAIN | sip:duty-desk@sea | ANSWERED | 200 | 38 | REC-60612 |
| CK741217 | 2026-06-06T15:55:04Z | 2026-06-06T15:55:12Z | 2026-06-06T15:56:21Z | +12065550129 | mobile | +12065550177 | SPOKANE-DUTY | sip:duty-desk@geg | ANSWERED | 200 | 69 | REC-60619 |
| CK741254 | 2026-06-06T15:57:20Z | 2026-06-06T15:57:27Z | 2026-06-06T15:58:30Z | +12065550146 | landline | +12065550177 | SPOKANE-DUTY | sip:duty-desk@geg | ANSWERED | 200 | 63 | REC-60620 |
| CK741291 | 2026-06-06T15:59:31Z |   | 2026-06-06T15:59:33Z | +881631555012 | satellite | +12065550177 | SPOKANE-DUTY |   | REJECTED: INBOUND INTL BLOCK | 403 | 0 |   |
| CK741328 | 2026-06-06T16:02:40Z |   | 2026-06-06T16:02:42Z | +881631555012 | satellite | +12065550177 | SPOKANE-DUTY |   | REJECTED: INBOUND INTL BLOCK | 403 | 0 |   |
| CK741365 | 2026-06-06T16:13:51Z | 2026-06-06T16:14:09Z | 2026-06-06T16:15:47Z | +881631555012 | satellite | +12065550177 | SPOKANE-DUTY | sip:duty-desk@geg | ANSWERED | 200 | 98 | REC-60623 |
| CK741402 | 2026-06-06T16:25:33Z | 2026-06-06T16:25:41Z | 2026-06-06T16:31:08Z | +12065550146 | landline | +12065550177 | SPOKANE-DUTY | sip:duty-desk@geg | ANSWERED | 200 | 327 | REC-60624 |

## 2026-06-06\_geg-db01\_session.txt

[Open the file](inputs/2026-06-06_geg-db01_session.txt) · text, 33 KB

```
# Session capture, host geg-db01 (Spokane), user igor. Host clock and all times below are UTC.
# SEC-PRO-014 contingency test, Saturday 6 June 2026. Pacific time is UTC minus 7 hours.

[15:24:52 igor@geg-db01 ~]$ date; hostname
Sat Jun  6 15:24:52 UTC 2026
geg-db01
[15:26:08 igor@geg-db01 ~]$ pgbackrest --stanza=casebook --repo1-path=/backup/pgbackrest-test info
stanza: casebook
    status: ok
    cipher: aes-256-cbc

    db (current)
        wal archive min/max (15): 0000000300000A2E000000C4/0000000300000A410000007D

        full backup: 20260531-060003F
            timestamp start/stop: 2026-05-31 06:00:03+00 / 2026-05-31 06:41:27+00
            wal start/stop: 0000000300000A2E000000C4 / 0000000300000A2E000000CB
            database size: 61.1GB, database backup size: 61.1GB
            repo1: backup set size: 17.9GB, backup size: 17.9GB

        diff backup: 20260531-060003F_20260606-060004D
            timestamp start/stop: 2026-06-06 06:00:04+00 / 2026-06-06 06:07:39+00
            wal start/stop: 0000000300000A4100000007 / 0000000300000A4100000008
            database size: 61.4GB, database backup size: 2.3GB
            repo1: backup set size: 18.0GB, backup size: 702.6MB
            backup reference list: 20260531-060003F
[15:29:14 igor@geg-db01 ~]$ sudo systemctl stop postgresql@12-main
[15:33:02 igor@geg-db01 ~]$ sudo -u postgres pgbackrest --stanza=casebook --delta --type=time --target="2026-06-06 15:00:00+00" --target-action=promote --archive-mode=off --repo1-path=/backup/pgbackrest-test restore
2026-06-06 15:33:02.611 P00   INFO: restore command begin 2.54.2: --archive-mode=off --delta --exec-id=18102-5c1e7a3f --log-level-console=info --pg1-path=/var/lib/postgresql/15/main --process-max=4 --repo1-path=/backup/pgbackrest-test --stanza=casebook --target="2026-06-06 15:00:00+00" --target-action=promote --type=time
2026-06-06 15:33:02.688 P00  ERROR: [038]: unable to restore while PostgreSQL is running
                                    HINT: presence of 'postmaster.pid' in '/var/lib/postgresql/15/main' indicates PostgreSQL is running.
                                    HINT: remove 'postmaster.pid' only if PostgreSQL is not running.
2026-06-06 15:33:02.690 P00   INFO: restore command end: aborted with exception [038]
[15:34:20 igor@geg-db01 ~]$ pg_lsclusters
Ver Cluster Port Status Owner    Data directory              Log file
15  main    5432 online postgres /var/lib/postgresql/15/main /var/log/postgresql/postgresql-15-main.log
[15:35:06 igor@geg-db01 ~]$ sudo systemctl stop postgresql@15-main
[15:35:31 igor@geg-db01 ~]$ pg_lsclusters
Ver Cluster Port Status Owner    Data directory              Log file
15  main    5432 down   postgres /var/lib/postgresql/15/main /var/log/postgresql/postgresql-15-main.log
[15:36:11 igor@geg-db01 ~]$ sudo -u postgres pgbackrest --stanza=casebook --delta --type=time --target="2026-06-06 15:00:00+00" --target-action=promote --archive-mode=off --repo1-path=/backup/pgbackrest-test restore
2026-06-06 15:36:11.590 P00   INFO: restore command begin 2.54.2: --archive-mode=off --delta --exec-id=18377-0e94bb12 --log-level-console=info --pg1-path=/var/lib/postgresql/15/main --process-max=4 --repo1-path=/backup/pgbackrest-test --stanza=casebook --target="2026-06-06 15:00:00+00" --target-action=promote --type=time
2026-06-06 15:36:11.992 P00   INFO: repo1: restore backup set 20260531-060003F_20260606-060004D, recovery will start at 2026-06-06 06:00:04
2026-06-06 15:36:12.028 P00   INFO: remove invalid files/links/paths from '/var/lib/postgresql/15/main'
2026-06-06 16:09:13.667 P00   INFO: write updated /var/lib/postgresql/15/main/postgresql.auto.conf
2026-06-06 16:09:13.717 P00   INFO: restore global/pg_control (performed last to ensure aborted restores cannot be started)
2026-06-06 16:09:14.947 P00   INFO: restore size = 61.4GB, file total = 4127
2026-06-06 16:09:15.007 P00   INFO: restore command end: completed successfully (1983417ms)
[16:11:02 igor@geg-db01 ~]$ sudo systemctl start postgresql@15-main
[16:11:08 igor@geg-db01 ~]$ sudo tail -n +1 -f /var/log/postgresql/postgresql-15-main.log
2026-06-06 16:11:02.350 UTC [19204] LOG:  starting PostgreSQL 15.12 (Ubuntu 15.12-1.pgdg22.04+1) on x86_64-pc-linux-gnu, compiled by gcc (Ubuntu 11.4.0-1ubuntu1~22.04) 11.4.0, 64-bit
2026-06-06 16:11:02.352 UTC [19204] LOG:  listening on IPv4 address "0.0.0.0", port 5432
2026-06-06 16:11:02.391 UTC [19208] LOG:  database system was interrupted; last known up at 2026-06-06 06:00:04 UTC
2026-06-06 16:11:02.711 UTC [19208] LOG:  starting point-in-time recovery to 2026-06-06 15:00:00+00
2026-06-06 16:11:04.429 UTC [19208] LOG:  restored log file "0000000300000A4100000007" from archive
2026-06-06 16:11:04.487 UTC [19208] LOG:  redo starts at A41/7000028
2026-06-06 16:11:07.248 UTC [19208] LOG:  restored log file "0000000300000A4100000008" from archive
2026-06-06 16:11:07.269 UTC [19208] LOG:  consistent recovery state reached at A41/8A3F1E8
2026-06-06 16:11:07.270 UTC [19204] LOG:  database system is ready to accept read-only connections
2026-06-06 16:11:10.104 UTC [19208] LOG:  restored log file "0000000300000A4100000009" from archive
2026-06-06 16:11:12.683 UTC [19208] LOG:  restored log file "0000000300000A410000000A" from archive
2026-06-06 16:11:14.688 UTC [19208] LOG:  restored log file "0000000300000A410000000B" from archive
2026-06-06 16:11:16.743 UTC [19208] LOG:  restored log file "0000000300000A410000000C" from archive
2026-06-06 16:11:18.766 UTC [19208] LOG:  restored log file "0000000300000A410000000D" from archive
2026-06-06 16:11:20.862 UTC [19208] LOG:  restored log file "0000000300000A410000000E" from archive
2026-06-06 16:11:22.510 UTC [19208] LOG:  restored log file "0000000300000A410000000F" from archive
2026-06-06 16:11:25.358 UTC [19208] LOG:  restored log file "0000000300000A4100000010" from archive
2026-06-06 16:11:27.779 UTC [19208] LOG:  restored log file "0000000300000A4100000011" from archive
2026-06-06 16:11:29.899 UTC [19208] LOG:  restored log file "0000000300000A4100000012" from archive
2026-06-06 16:11:32.354 UTC [19208] LOG:  restored log file "0000000300000A4100000013" from archive
2026-06-06 16:11:34.666 UTC [19208] LOG:  restored log file "0000000300000A4100000014" from archive
2026-06-06 16:11:36.972 UTC [19208] LOG:  restored log file "0000000300000A4100000015" from archive
2026-06-06 16:11:38.714 UTC [19208] LOG:  restored log file "0000000300000A4100000016" from archive
2026-06-06 16:11:40.753 UTC [19208] LOG:  restored log file "0000000300000A4100000017" from archive
2026-06-06 16:11:42.710 UTC [19208] LOG:  restored log file "0000000300000A4100000018" from archive
2026-06-06 16:11:44.856 UTC [19208] LOG:  restored log file "0000000300000A4100000019" from archive
2026-06-06 16:11:47.089 UTC [19208] LOG:  restored log file "0000000300000A410000001A" from archive
2026-06-06 16:11:49.122 UTC [19208] LOG:  restored log file "0000000300000A410000001B" from archive
2026-06-06 16:11:51.360 UTC [19208] LOG:  restored log file "0000000300000A410000001C" from archive
2026-06-06 16:11:54.155 UTC [19208] LOG:  restored log file "0000000300000A410000001D" from archive
2026-06-06 16:11:56.948 UTC [19208] LOG:  restored log file "0000000300000A410000001E" from archive
2026-06-06 16:11:59.505 UTC [19208] LOG:  restored log file "0000000300000A410000001F" from archive
2026-06-06 16:12:01.311 UTC [19208] LOG:  restored log file "0000000300000A4100000020" from archive
2026-06-06 16:12:03.140 UTC [19208] LOG:  restored log file "0000000300000A4100000021" from archive
2026-06-06 16:12:05.769 UTC [19208] LOG:  restored log file "0000000300000A4100000022" from archive
2026-06-06 16:12:08.631 UTC [19208] LOG:  restored log file "0000000300000A4100000023" from archive
2026-06-06 16:12:11.490 UTC [19208] LOG:  restored log file "0000000300000A4100000024" from archive
2026-06-06 16:12:13.553 UTC [19208] LOG:  restored log file "0000000300000A4100000025" from archive
2026-06-06 16:12:15.390 UTC [19208] LOG:  restored log file "0000000300000A4100000026" from archive
2026-06-06 16:12:16.911 UTC [19208] LOG:  restored log file "0000000300000A4100000027" from archive
2026-06-06 16:12:19.745 UTC [19208] LOG:  restored log file "0000000300000A4100000028" from archive
2026-06-06 16:12:21.388 UTC [19208] LOG:  restored log file "0000000300000A4100000029" from archive
2026-06-06 16:12:23.139 UTC [19208] LOG:  restored log file "0000000300000A410000002A" from archive
2026-06-06 16:12:25.857 UTC [19208] LOG:  restored log file "0000000300000A410000002B" from archive
2026-06-06 16:12:28.047 UTC [19208] LOG:  restored log file "0000000300000A410000002C" from archive
2026-06-06 16:12:29.603 UTC [19208] LOG:  restored log file "0000000300000A410000002D" from archive
2026-06-06 16:12:31.273 UTC [19208] LOG:  restored log file "0000000300000A410000002E" from archive
2026-06-06 16:12:33.334 UTC [19208] LOG:  restored log file "0000000300000A410000002F" from archive
2026-06-06 16:12:35.252 UTC [19208] LOG:  restored log file "0000000300000A4100000030" from archive
2026-06-06 16:12:37.534 UTC [19208] LOG:  restored log file "0000000300000A4100000031" from archive
2026-06-06 16:12:39.860 UTC [19208] LOG:  restored log file "0000000300000A4100000032" from archive
2026-06-06 16:12:42.554 UTC [19208] LOG:  restored log file "0000000300000A4100000033" from archive
2026-06-06 16:12:44.952 UTC [19208] LOG:  restored log file "0000000300000A4100000034" from archive
2026-06-06 16:12:47.696 UTC [19208] LOG:  restored log file "0000000300000A4100000035" from archive
2026-06-06 16:12:49.389 UTC [19208] LOG:  restored log file "0000000300000A4100000036" from archive
2026-06-06 16:12:52.201 UTC [19208] LOG:  restored log file "0000000300000A4100000037" from archive
2026-06-06 16:12:53.929 UTC [19208] LOG:  restored log file "0000000300000A4100000038" from archive
2026-06-06 16:12:56.614 UTC [19208] LOG:  restored log file "0000000300000A4100000039" from archive
2026-06-06 16:12:59.320 UTC [19208] LOG:  restored log file "0000000300000A410000003A" from archive
2026-06-06 16:13:02.125 UTC [19208] LOG:  restored log file "0000000300000A410000003B" from archive
2026-06-06 16:13:04.922 UTC [19208] LOG:  restored log file "0000000300000A410000003C" from archive
2026-06-06 16:13:07.167 UTC [19208] LOG:  restored log file "0000000300000A410000003D" from archive
2026-06-06 16:13:09.038 UTC [19208] LOG:  restored log file "0000000300000A410000003E" from archive
2026-06-06 16:13:10.731 UTC [19208] LOG:  restored log file "0000000300000A410000003F" from archive
2026-06-06 16:13:13.227 UTC [19208] LOG:  restored log file "0000000300000A4100000040" from archive
2026-06-06 16:13:15.779 UTC [19208] LOG:  restored log file "0000000300000A4100000041" from archive
2026-06-06 16:13:18.655 UTC [19208] LOG:  restored log file "0000000300000A4100000042" from archive
2026-06-06 16:13:20.551 UTC [19208] LOG:  restored log file "0000000300000A4100000043" from archive
2026-06-06 16:13:22.605 UTC [19208] LOG:  restored log file "0000000300000A4100000044" from archive
2026-06-06 16:13:25.031 UTC [19208] LOG:  restored log file "0000000300000A4100000045" from archive
2026-06-06 16:13:27.809 UTC [19208] LOG:  restored log file "0000000300000A4100000046" from archive
2026-06-06 16:13:29.755 UTC [19208] LOG:  restored log file "0000000300000A4100000047" from archive
2026-06-06 16:13:32.247 UTC [19208] LOG:  restored log file "0000000300000A4100000048" from archive
2026-06-06 16:13:34.323 UTC [19208] LOG:  restored log file "0000000300000A4100000049" from archive
2026-06-06 16:13:36.847 UTC [19208] LOG:  restored log file "0000000300000A410000004A" from archive
2026-06-06 16:13:38.868 UTC [19208] LOG:  restored log file "0000000300000A410000004B" from archive
2026-06-06 16:13:40.577 UTC [19208] LOG:  restored log file "0000000300000A410000004C" from archive
2026-06-06 16:13:42.325 UTC [19208] LOG:  restored log file "0000000300000A410000004D" from archive
2026-06-06 16:13:44.008 UTC [19208] LOG:  restored log file "0000000300000A410000004E" from archive
2026-06-06 16:13:46.078 UTC [19208] LOG:  restored log file "0000000300000A410000004F" from archive
2026-06-06 16:13:48.152 UTC [19208] LOG:  restored log file "0000000300000A4100000050" from archive
2026-06-06 16:13:49.894 UTC [19208] LOG:  restored log file "0000000300000A4100000051" from archive
2026-06-06 16:13:51.451 UTC [19208] LOG:  restored log file "0000000300000A4100000052" from archive
2026-06-06 16:13:53.282 UTC [19208] LOG:  restored log file "0000000300000A4100000053" from archive
2026-06-06 16:13:55.625 UTC [19208] LOG:  restored log file "0000000300000A4100000054" from archive
2026-06-06 16:13:57.358 UTC [19208] LOG:  restored log file "0000000300000A4100000055" from archive
2026-06-06 16:13:59.934 UTC [19208] LOG:  restored log file "0000000300000A4100000056" from archive
2026-06-06 16:14:02.634 UTC [19208] LOG:  restored log file "0000000300000A4100000057" from archive
2026-06-06 16:14:04.324 UTC [19208] LOG:  restored log file "0000000300000A4100000058" from archive
2026-06-06 16:14:06.694 UTC [19208] LOG:  restored log file "0000000300000A4100000059" from archive
2026-06-06 16:14:09.177 UTC [19208] LOG:  restored log file "0000000300000A410000005A" from archive
2026-06-06 16:14:11.021 UTC [19208] LOG:  restored log file "0000000300000A410000005B" from archive
2026-06-06 16:14:13.616 UTC [19208] LOG:  restored log file "0000000300000A410000005C" from archive
2026-06-06 16:14:15.907 UTC [19208] LOG:  restored log file "0000000300000A410000005D" from archive
2026-06-06 16:14:18.339 UTC [19208] LOG:  restored log file "0000000300000A410000005E" from archive
2026-06-06 16:14:20.472 UTC [19208] LOG:  restored log file "0000000300000A410000005F" from archive
2026-06-06 16:14:22.965 UTC [19208] LOG:  restored log file "0000000300000A4100000060" from archive
2026-06-06 16:14:25.406 UTC [19208] LOG:  restored log file "0000000300000A4100000061" from archive
2026-06-06 16:14:27.801 UTC [19208] LOG:  restored log file "0000000300000A4100000062" from archive
2026-06-06 16:14:30.156 UTC [19208] LOG:  restored log file "0000000300000A4100000063" from archive
2026-06-06 16:14:32.875 UTC [19208] LOG:  restored log file "0000000300000A4100000064" from archive
2026-06-06 16:14:34.569 UTC [19208] LOG:  restored log file "0000000300000A4100000065" from archive
2026-06-06 16:14:36.594 UTC [19208] LOG:  restored log file "0000000300000A4100000066" from archive
2026-06-06 16:14:39.065 UTC [19208] LOG:  restored log file "0000000300000A4100000067" from archive
2026-06-06 16:14:41.372 UTC [19208] LOG:  restored log file "0000000300000A4100000068" from archive
2026-06-06 16:14:43.355 UTC [19208] LOG:  restored log file "0000000300000A4100000069" from archive
2026-06-06 16:14:45.775 UTC [19208] LOG:  restored log file "0000000300000A410000006A" from archive
2026-06-06 16:14:48.535 UTC [19208] LOG:  restored log file "0000000300000A410000006B" from archive
2026-06-06 16:14:51.036 UTC [19208] LOG:  restored log file "0000000300000A410000006C" from archive
2026-06-06 16:14:52.672 UTC [19208] LOG:  restored log file "0000000300000A410000006D" from archive
2026-06-06 16:14:55.337 UTC [19208] LOG:  restored log file "0000000300000A410000006E" from archive
2026-06-06 16:14:57.130 UTC [19208] LOG:  restored log file "0000000300000A410000006F" from archive
2026-06-06 16:14:59.631 UTC [19208] LOG:  restored log file "0000000300000A4100000070" from archive
2026-06-06 16:15:01.677 UTC [19208] LOG:  restored log file "0000000300000A4100000071" from archive
2026-06-06 16:15:04.347 UTC [19208] LOG:  restored log file "0000000300000A4100000072" from archive
2026-06-06 16:15:06.750 UTC [19208] LOG:  restored log file "0000000300000A4100000073" from archive
2026-06-06 16:15:08.289 UTC [19208] LOG:  restored log file "0000000300000A4100000074" from archive
2026-06-06 16:15:10.619 UTC [19208] LOG:  restored log file "0000000300000A4100000075" from archive
2026-06-06 16:15:12.985 UTC [19208] LOG:  restored log file "0000000300000A4100000076" from archive
2026-06-06 16:15:14.527 UTC [19208] LOG:  restored log file "0000000300000A4100000077" from archive
2026-06-06 16:15:16.738 UTC [19208] LOG:  restored log file "0000000300000A4100000078" from archive
2026-06-06 16:15:19.404 UTC [19208] LOG:  restored log file "0000000300000A4100000079" from archive
2026-06-06 16:15:21.657 UTC [19208] LOG:  restored log file "0000000300000A410000007A" from archive
2026-06-06 16:15:24.121 UTC [19208] LOG:  restored log file "0000000300000A410000007B" from archive
2026-06-06 16:15:26.160 UTC [19208] LOG:  restored log file "0000000300000A410000007C" from archive
2026-06-06 16:15:28.388 UTC [19208] LOG:  restored log file "0000000300000A410000007D" from archive
2026-06-06 16:15:30.218 UTC [19208] LOG:  redo done at A41/7DD4A7C8 system usage: CPU: user: 55.80 s, system: 23.92 s, elapsed: 265.73 s
2026-06-06 16:15:30.219 UTC [19208] LOG:  last completed transaction was at log time 2026-06-06 14:55:21.318+00
2026-06-06 16:15:30.221 UTC [19208] FATAL:  recovery ended before configured recovery target was reached
2026-06-06 16:15:30.265 UTC [19204] LOG:  startup process (PID 19208) exited with exit code 1
2026-06-06 16:15:30.266 UTC [19204] LOG:  terminating any other active server processes
2026-06-06 16:15:30.327 UTC [19204] LOG:  shutting down due to startup process failure
2026-06-06 16:15:30.358 UTC [19204] LOG:  database system is shut down
^C
[16:34:05 igor@geg-db01 ~]$ sudo -u postgres pgbackrest --stanza=casebook --delta --type=default --archive-mode=off --repo1-path=/backup/pgbackrest-test restore
2026-06-06 16:34:05.590 P00   INFO: restore command begin 2.54.2: --archive-mode=off --delta --exec-id=19960-b7d2041c --log-level-console=info --pg1-path=/var/lib/postgresql/15/main --process-max=4 --repo1-path=/backup/pgbackrest-test --stanza=casebook --type=default
2026-06-06 16:34:05.992 P00   INFO: repo1: restore backup set 20260531-060003F_20260606-060004D, recovery will start at 2026-06-06 06:00:04
2026-06-06 16:34:06.028 P00   INFO: remove invalid files/links/paths from '/var/lib/postgresql/15/main'
2026-06-06 16:46:41.458 P00   INFO: write updated /var/lib/postgresql/15/main/postgresql.auto.conf
2026-06-06 16:46:41.508 P00   INFO: restore global/pg_control (performed last to ensure aborted restores cannot be started)
2026-06-06 16:46:42.738 P00   INFO: restore size = 61.4GB, file total = 4127
2026-06-06 16:46:42.798 P00   INFO: restore command end: completed successfully (757208ms)
[16:48:36 igor@geg-db01 ~]$ sudo systemctl start postgresql@15-main
[16:48:42 igor@geg-db01 ~]$ sudo tail -n +1 -f /var/log/postgresql/postgresql-15-main.log
2026-06-06 16:48:36.350 UTC [20611] LOG:  starting PostgreSQL 15.12 (Ubuntu 15.12-1.pgdg22.04+1) on x86_64-pc-linux-gnu, compiled by gcc (Ubuntu 11.4.0-1ubuntu1~22.04) 11.4.0, 64-bit
2026-06-06 16:48:36.352 UTC [20611] LOG:  listening on IPv4 address "0.0.0.0", port 5432
2026-06-06 16:48:36.391 UTC [20615] LOG:  database system was interrupted; last known up at 2026-06-06 06:00:04 UTC
2026-06-06 16:48:36.711 UTC [20615] LOG:  starting archive recovery
2026-06-06 16:48:38.830 UTC [20615] LOG:  restored log file "0000000300000A4100000007" from archive
2026-06-06 16:48:38.888 UTC [20615] LOG:  redo starts at A41/7000028
2026-06-06 16:48:41.473 UTC [20615] LOG:  restored log file "0000000300000A4100000008" from archive
2026-06-06 16:48:41.494 UTC [20615] LOG:  consistent recovery state reached at A41/8A3F1E8
2026-06-06 16:48:41.495 UTC [20611] LOG:  database system is ready to accept read-only connections
2026-06-06 16:48:43.380 UTC [20615] LOG:  restored log file "0000000300000A4100000009" from archive
2026-06-06 16:48:44.967 UTC [20615] LOG:  restored log file "0000000300000A410000000A" from archive
2026-06-06 16:48:47.753 UTC [20615] LOG:  restored log file "0000000300000A410000000B" from archive
2026-06-06 16:48:50.399 UTC [20615] LOG:  restored log file "0000000300000A410000000C" from archive

… (the rest is in the original file)
```

## 2026-06-06\_scribe\_log.xlsx

[Open the file](inputs/2026-06-06_scribe_log.xlsx) · Excel workbook, 10 KB

**Sheet: Log**

| Scribe log: contingency test, SEC-PRO-014 v2.3 |   |   |   |
|---|---|---|---|
| Saturday 6 June 2026. Scribe: Tammy Novak. Times are Pacific, from the duty room wall clock. |   |   |   |
| Time | Step | Who | What happened |
| 07:30 |   | Layla | Agnieszka to be reached by phone as if off duty, everyone else here or on the line. Scope: server room and network at Ballard taken as lost, building open and safe. Live service stays up. Live duty shift is working from the physicians' room today and is not part of this. |
| 07:36 |   | Layla | Part G not being run today. The morning is not long enough for it. |
| 07:41 | E | Homer | Test number called on the normal Ballard route. Rings in duty room, fine. |
| 07:50 |   | Marisol | Duty room switch port for the test desks pulled. Test laptops on phone hotspots. |
| 08:00 |   | Igor | Test backup copy frozen at 08:00:00. This is the start of the outage. |
| 08:01 | A1 | Marisol | Trying CaseBook and the line from her hotspot and from home VPN. |
| 08:10 | A1 | Marisol | Confirmed, nothing reachable from either. 10 min done. |
| 08:12 | A2 | Jean | "I declare a contingency." DECLARED 08:12. |
| 08:14 | A3 | Layla | Bridge open on first number. Jean, Igor, Marisol, Homer, Emily on. |
| 08:15 | A4 | Layla | Agnieszka called twice on the list number. Not in service recording. |
| 08:17 | B1 | Emily | Box open. DF-1, DF-2, chest lists all there. Formulary is the 2026 edition, put in when it came out in March. |
| 08:19 | B2 | Emily | Call card 1 (chest pain, deckhand, F/V Norna Geir). DT-001 started on paper. |
| 08:20 | A4 | Emily | Has Agnieszka's newer mobile in her own phone. Rang it. |
| 08:21 | A4 | Agnieszka | On the bridge. Everyone now on. |
| 08:22 | C1 | Igor | Connecting to Spokane. |
| 08:22 | E1 | Homer | Into the carrier site. User name and password fine. Now it wants a code. |
| 08:24 | A5 | Agnieszka | N-1 sent to test list, TEST in subject. 6 received. |
| 08:25 | C1 | Igor | On GEG-DB01. |
| 08:25 | E1 | Homer | Code is phoned to the duty room desk phone. Desk phone is dead with the network down. Calling carrier support. |
| 08:27 | C2 | Igor | Backup healthy. Last night's set is there. |
| 08:28 | B3 | Emily | Laptop on, 9% battery. Borrowed Tammy's charger. No D drive on it. |
| 08:29 | C3 | Igor | PostgreSQL stopped, he says. No message. |
| 08:33 | C4 | Igor | Restore refused. Says PostgreSQL is still running. |
| 08:34 | B3 | Emily | Found the export at C:\\Downtime\\Active. Last night's is there. Printed, 11 pages. |
| 08:35 | C3 | Igor | It is version 15 on there now, not 12. Stopped the right one. |
| 08:36 | C4 | Igor | Restore running. Says about half an hour. |
| 08:38 | B4 | Emily | DF-2 up to date, 1 line. |
| 08:46 | B2 | Emily | Call card 2 (hand laceration). DT-002. |
| 08:47 | E1 | Homer | Carrier took 22 min to check who he was. In the portal. |
| 08:50 | E2 | Homer | Test number moved to SPOKANE-DUTY. |
| 08:53 | E3 | Emily | Softphone signed in, laptop and mobile. |
| 08:55 | E4 | Homer | Mobile call answered, clear. |
| 08:58 | E4 | Homer | Landline call answered, clear. |
| 09:00 | E4 | Homer | Satellite handset from the parking lot. Rejected straight away. |
| 09:03 | E4 | Homer | Satellite again, same. Not the handset, he says. Looking at the route plan. |
| 09:10 | C4 | Igor | Restore finished. |
| 09:11 | C5 | Igor | Starting PostgreSQL. Using 15 in the names. |
| 09:12 | E4 | Homer | Spokane plan blocks all calls from outside the US. Satellite numbers count as foreign. Added a rule to let them in. |
| 09:15 | E4 | Homer | Satellite call answered. Clear both ways, a bit of delay. All three done. |
| 09:16 | C5 | Igor | PostgreSQL shut itself down. "Recovery ended before configured recovery target was reached." |
| 09:18 | E5 | Homer | Three recordings in the portal. |
| 09:20 | C5 | Igor | Reading up. Thinks it did not stop like this on the old version. |
| 09:26 | B2 | Emily | Call card 3 by phone on the test number, with Layla as the mate. DT-003. Line good. |
| 09:31 | C4 | Igor | Says it was told to reach 08:00 and the copy ends a few minutes before that. Will run it again with no target, so it takes everything there is. |
| 09:34 | C4 | Igor | Second restore running. |
| 09:47 | C4 | Igor | Done. Much quicker the second time. |
| 09:54 | C5 | Igor | "Ready to accept connections." |
| 09:56 | C6 | Igor | Recovery point 14:55:21 UTC, so 07:55:21 here. |
| 10:04 | C7 | Igor | Check script PASS. One case note short and some log rows, all from the last few minutes. |
| 10:06 | D1 | Marisol | Starting CaseBook in Spokane. |
| 10:11 | D1 | Marisol | Won't start. Spokane has CaseBook 6.2.1, the database is from 6.3.0. |
| 10:13 | D1 | Marisol | Copying 6.3.0 from the release folder on GEG-FS01. |
| 10:31 | D1 | Marisol | 6.3.0 installed and running. Health page OK. |
| 10:34 | D2 | Marisol | DB\_HOST right. |
| 10:37 | D3 | Marisol | casebook-test changed to Spokane. |
| 10:42 | D3 | Marisol | Name resolves from two hotspots. |
| 10:45 | D4 | Emily | Staff VPN says access denied. |

… (14 more rows in the original file)

**Sheet: Sign-in**

| Sign-in, 6 June 2026 |   |   |   |   |
|---|---|---|---|---|
| Name | Role today | Where | In | Out |
| Jean Hill | Declaring authority | Home, by phone | 07:30 | 08:45 |
| Layla Cunningham | Recovery coordinator and test lead | Ballard, duty room | 07:15 | 12:10 |
| Agnieszka Arnold | Medical operations lead | Home, then Ballard duty room from 08:50 | 08:21 | 12:05 |
| Emily Burke | Duty desk lead | Ballard, duty room | 07:20 | 12:05 |
| Igor Vasquez | Database lead | Home | 07:30 | 12:26 |
| Marisol Mason | Systems lead | Ballard, duty room | 07:20 | 12:10 |
| Homer Kim | Phone and network lead | Ballard, duty room | 07:25 | 12:00 |
| Tammy Novak | Scribe | Ballard, duty room | 07:10 | 12:15 |

## 2026-06-09\_debrief\_notes.docx

[Open the file](inputs/2026-06-09_debrief_notes.docx) · Word document, 40 KB

Tuesday 9 June 2026, 10:00 to 11:05, duty room. Notes by Tammy Novak.

**Present:** Layla Cunningham (chair), Agnieszka Arnold, Emily Burke, Marisol Mason, Homer Kim, Igor Vasquez, Tammy Novak. **Away:** Jean Hill, Laura Watkins (on leave, back on the 10th).

#### Part A

- Agnieszka changed her mobile in April and did not tell anyone who keeps the list. New number is 206-555-0188. Correct the call list. She has checked the other seven with their owners and they are right.

- Homer: the second dial-in for the bridge has been live since 22 January, 206-555-0141, same PIN. It was never written into the procedure. Agreed to put it in A3, to be used when the first number is busy or down.

- Emily asked whether we should use a Teams meeting in place of the phone bridge. Layla: no. The bridge must not depend on our own accounts or network. Not going in.

#### Part B

- Emily: the formulary gets replaced every spring, so the step should not name a year. Say the current edition. The edition that should be there is written on the box list inside the lid. The 2025 edition went in on 9 December and the 2026 one replaced it in March.

- The case export has been in C:\Downtime\Active since the laptop was rebuilt in January. Correct B3.

- The charging dock for the laptop is still not fitted. The first one did not fit the cabinet. Emily has the right one on order and will have it in by 26 June.

#### Part C

- Igor: both database servers went from PostgreSQL 12 to 15 over the weekend of 21 February. The procedure still says 12 in the service name, the log file name and the data folder. Change it everywhere it appears. The trap at C3 is that stopping the old service name gives no error, so you think it has stopped. He wants a check added to C3: pg_lsclusters should show 15 main as down before you go on.

- Igor on the failed start: up to version 12, if you gave a target time and the log ran out before it, PostgreSQL opened with whatever it had. From 13 it stops with a fatal error instead. When Ballard is lost the log always ends before the outage, so the command in C4 will fail every time. For a lost site use this, with no target:  
  sudo -u postgres pgbackrest --stanza=casebook --delta --type=default restore

- Keep the old form of the command as well, for when the data is damaged and the site is still up (third bullet of section 5). There the target is a time just before the damage, in UTC, and it has to be earlier than the last transaction in the log. Igor wants both in C4, with one line saying which is for which. G4 brings the database back after a clean stop, so it takes the first form.

- C5 should say what to do if it stops with “recovery ended before configured recovery target was reached”: go back to C4 and use the first form.

- Nobody looked at this procedure when the databases were upgraded. Igor will add a line to the change checklist, SEC-FRM-004: check SEC-PRO-014 for any change to a host or version named in it. By 30 June.

#### Part D

- Marisol: the Ballard server went to CaseBook 6.3.0 on 18 April and Spokane was not done. D1 has to begin with a version check. The version running in Ballard is written in /releases/CURRENT on GEG-FS01, which is updated with each release. Compare it with casebook --version on GEG-APP01. If they differ, run sudo /opt/casebook/bin/deploy.sh \<version\>, which takes the package from the same folder, then start CaseBook. Allow 20 minutes more if it has to be installed.

- She will also add Spokane to the release checklist, SEC-FRM-006, so that it is done on the same day as Ballard. By 30 June.

- Duty accounts: she compared the Spokane VPN group geg-duty with the duty roster yesterday. 5 of the 14 were missing, Emily among them. Staff VPN accounts were reissued in January and the group was not filled again in full. All five are in now. D4 gets a check that everyone on shift is in the group before the desk is told to connect. She will compare the two on the first working day of each month, starting 1 July.

#### Part E

- Homer: the carrier made a sign-in code compulsory in March. It was set to phone the duty room desk phone, which is the one phone sure to be dead. Yesterday he changed it to an app code. The code now shows in the same vault entry as the password. He tried it from home with the Ballard VPN off and was in within 4 minutes. Change E1. Also put in the carrier’s support line, 800-555-0119, for when sign-in fails.

- The SPOKANE-DUTY plan blocked all calls from outside the US. Our satellite callers come in on +8816 and +8817 (Iridium) and +870 (Inmarsat). He added a rule called Satellite allow on the day, and it stays on. Add a step after E2 to check that the rule is on before any test call, 2 minutes. At E4 make the satellite call first. It is the one that matters most and the one that failed.

- Homer asked for O2 to go up to 60 minutes. Layla: no. Most of the overrun was the code and the blocked calls, and both are fixed. The 30 minutes stands.

- Part E to be run again by itself against the 30 minutes, from a declared start, with all three calls. Homer, Thursday 16 July.

- Homer would like a second carrier. Layla will take it to the 2027 budget. It does not go in the procedure or on the test record.

#### Part F

- F3 only checks the application server. GEG-DB01 was still sending its logs to a collector address we gave up last autumn. Marisol fixed it in the test and put the fix in the saved server configuration on Monday, so it will survive a rebuild. F3 to check both servers, same command.

- No other changes to F.

#### Part G and the next test

- Not run on the 6th and has only ever been read through. It will be run in the November test, Saturday 7 November. Layla to have the plan for it out by 2 October.

- Expected times in the step tables stay as they are except where said above.

## SEC-FRM-009\_test\_record\_form.docx

[Open the file](inputs/SEC-FRM-009_test_record_form.docx) · Word document, 39 KB

| **Record number**                |     |
|----------------------------------|-----|
| **Procedure and version tested** |     |
| **Date of test**                 |     |
| **Start and close of test**      |     |
| **Kind of test**                 |     |
| **Test lead**                    |     |
| **Prepared by**                  |     |
| **Date prepared**                |     |

#### 1. Scope and method

*What was simulated, how the live service was protected, which parts of the procedure were run and which were not.*

#### 2. People

*Everyone present, with the role taken in the test and where they worked from.*

| **Name** | **Role in the test** | **Location** |
|----------|----------------------|--------------|
|          |                      |              |
|          |                      |              |
|          |                      |              |
|          |                      |              |
|          |                      |              |
|          |                      |              |
|          |                      |              |
|          |                      |              |

#### 3. Results against objectives

*Objectives as they stand in section 3 of the procedure. Give the start and end time used for each.*

| **No.** | **Objective and limit** | **Start** | **End** | **Result** | **Met or missed** |
|---------|-------------------------|-----------|---------|------------|-------------------|
| O1      |                         |           |         |            |                   |
| O2      |                         |           |         |            |                   |
| O3      |                         |           |         |            |                   |
| O4      |                         |           |         |            |                   |

#### 4. Results by step

*One row for every step. Codes: P, worked as written. D, completed, but only by departing from the written step. F, could not be completed. N, not tested. Time is the time the step was finished.*

| **Step** | **Code** | **Time** | **Note** |
|----------|----------|----------|----------|
|          |          |          |          |
|          |          |          |          |
|          |          |          |          |
|          |          |          |          |
|          |          |          |          |
|          |          |          |          |

#### 5. Principal events

*The main events in order, enough for a reader to follow the test without the log.*

| **Time** | **Event** |
|----------|-----------|
|          |           |
|          |           |
|          |           |
|          |           |
|          |           |
|          |           |

#### 6. Findings

*Number from 1. Give the step, what happened, the cause, the time it cost where known, and what follows: the procedure change, the action, or the reason for neither.*

| **No.** | **Step** | **What happened and why** | **What follows** |
|---------|----------|---------------------------|------------------|
|         |          |                           |                  |
|         |          |                           |                  |
|         |          |                           |                  |
|         |          |                           |                  |

#### 7. Actions from the last record

*Every action in the last record, with its status.*

| **Action** | **Description** | **Owner** | **Status** |
|------------|-----------------|-----------|------------|
|            |                 |           |            |
|            |                 |           |            |
|            |                 |           |            |

#### 8. New actions

*Number as the record number and A1, A2 and so on.*

| **Action** | **Description** | **Owner** | **Due** |
|------------|-----------------|-----------|---------|
|            |                 |           |         |
|            |                 |           |         |
|            |                 |           |         |
|            |                 |           |         |

#### 9. Conclusion

*A short paragraph: whether the procedure can be relied on as it stands, what was missed, and what must happen before the next test.*

#### 10. Sources

*The logs, exports and notes the record was written from.*

| **Source** | **Covers** | **Clock** |
|------------|------------|-----------|
|            |            |           |
|            |            |           |
|            |            |           |
|            |            |           |

#### 11. Signatures

|                  | **Name** | **Signature** | **Date** |
|------------------|----------|---------------|----------|
| Prepared by      |          |               |          |
| Security Officer |          |               |          |

## SEC-PRO-014\_v2.3.docx

[Open the file](inputs/SEC-PRO-014_v2.3.docx) · Word document, 44 KB

| **Document**    | SEC-PRO-014                        |
|-----------------|------------------------------------|
| **Version**     | 2.3                                |
| **Status**      | Issued                             |
| **Effective**   | 1 December 2025                    |
| **Next review** | 1 December 2026                    |
| **Owner**       | Layla Cunningham, Security Officer |
| **Approved by** | Layla Cunningham, 1 December 2025  |
| **Supersedes**  | v2.2, 23 June 2025                 |

#### 1. Purpose

Vessels call the duty line at any hour for medical advice. This procedure keeps the line answered and the case records available when the Ballard server room, its network or CaseBook itself is lost. It is the contingency procedure required by the HIPAA Security Rule, 45 CFR 164.308(a)(7).

#### 2. Scope

It covers the CaseBook application and database, the duty line, and the work of the duty desk while either is down. It does not cover email, payroll, or the website. A suspected intrusion is handled first under SEC-PRO-009; the Security Officer then says whether this procedure is also used.

#### 3. Objectives

All times run from the declaration at step A2, except the data loss objective.

| **No.** | **Objective**                          | **Limit**  | **How it is measured**                                             |
|---------|----------------------------------------|------------|--------------------------------------------------------------------|
| **O1**  | Duty desk working on paper             | 15 minutes | A2 to the first paper case form started at B2                      |
| **O2**  | Duty line answered through Spokane     | 30 minutes | A2 to the answer time of the last of the test calls required at E4 |
| **O3**  | Case records released to the duty desk | 4 hours    | A2 to the release at F4                                            |
| **O4**  | Data loss                              | 15 minutes | Last transaction recovered (C6) to the time the outage began       |

#### 4. Roles and call list

| **Role**                | **Primary**                                  | **Mobile**   | **Alternate**                |
|-------------------------|----------------------------------------------|--------------|------------------------------|
| Declaring authority     | Jean Hill, Managing Director                 | 206-555-0161 | Agnieszka Arnold             |
| Recovery coordinator    | Layla Cunningham, Security Officer           | 206-555-0162 | Marisol Mason                |
| Medical operations lead | Agnieszka Arnold, Medical Operations Manager | 206-555-0163 | Emily Burke                  |
| Duty desk lead          | Emily Burke, Senior Physician Assistant      | 206-555-0164 | Physician assistant on shift |
| Database lead           | Igor Vasquez, Database Administrator         | 206-555-0165 | Marisol Mason                |
| Systems lead            | Marisol Mason, Systems Administrator         | 206-555-0166 | Igor Vasquez                 |
| Phone and network lead  | Homer Kim, Network Engineer                  | 206-555-0129 | Marisol Mason                |
| Scribe                  | Tammy Novak, Office and Records Manager      | 206-555-0168 | Laura Watkins                |

#### 5. When to use it

- CaseBook or the duty line has been unreachable from two separate networks for 10 minutes and the cause is not a known short outage.

- The Ballard server room has lost power, cooling or network and will not be back within one hour.

- The case database is damaged and cannot be repaired in place.

#### 6. Steps

Parts B, C and E run at the same time once the role holders are on the bridge. Part D needs C7. Part F needs D4. “Time” is the expected working time in minutes. “Rev” is the version in which the step was last changed.

##### Part A. Declare and notify

| **Step** | **Action**                                                                                                                           | **Who**                 | **Time** | **Rev** |
|----------|--------------------------------------------------------------------------------------------------------------------------------------|-------------------------|----------|---------|
| **A1**   | Confirm the outage. Try CaseBook and the duty line from two separate networks, one of them cellular. Note the time the outage began. | Systems lead            | 10       | 2.0     |
| **A2**   | Declare. Say “I declare a contingency” to the recovery coordinator. The scribe records the time.                                     | Declaring authority     | 1        | 2.0     |
| **A3**   | Open the conference bridge on 206-555-0140. The PIN is on the card inside the downtime box lid and in the vault, folder Contingency. | Recovery coordinator    | 3        | 2.1     |
| **A4**   | Call each role holder in section 4 and bring them onto the bridge. If the primary does not answer twice, call the alternate.         | Recovery coordinator    | 10       | 2.0     |
| **A5**   | Send notice N-1 (Appendix 2) to the vessel contact list from the mail service’s web console.                                         | Medical operations lead | 5        | 2.2     |

##### Part B. Duty desk on paper

| **Step** | **Action**                                                                                                                                                                 | **Who**        | **Time** | **Rev** |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|----------|---------|
| **B1**   | Open the downtime box, cabinet 3, duty room. Check that it holds case forms DF-1, call log DF-2, the printed formulary (2025 edition) and the vessel medicine chest lists. | Duty desk lead | 3        | 2.2     |
| **B2**   | Start a DF-1 for each new call. Number them DT-001, DT-002 and so on.                                                                                                      | Duty desk lead | 2        | 2.0     |
| **B3**   | On the encrypted laptop DESK-LT2 open the folder D:\CaseExport and print the active case summary. The export is written nightly at 02:00.                                  | Duty desk lead | 5        | 2.1     |
| **B4**   | Log every call on DF-2, with the time, vessel, caller and DF-1 number.                                                                                                     | Duty desk lead | ongoing  | 2.0     |

##### Part C. Restore the database in Spokane

[TABLE]

##### Part D. Application and staff access

[TABLE]

##### Part E. Move the duty line

| **Step** | **Action**                                                                                                                                                                          | **Who**                | **Time** | **Rev** |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|----------|---------|
| **E1**   | Sign in to the phone carrier’s portal with the shared contingency account. The user name and password are in the vault, folder Contingency, entry Carrier portal.                   | Phone and network lead | 5        | 2.1     |
| **E2**   | On the duty line number, change the route plan from BALLARD-MAIN to SPOKANE-DUTY.                                                                                                   | Phone and network lead | 3        | 2.1     |
| **E3**   | Have the duty desk sign in to the softphone on laptop or mobile.                                                                                                                    | Duty desk lead         | 5        | 2.0     |
| **E4**   | Place three test calls to the duty line: one from a mobile, one from a landline, one from the satellite handset. Each must be answered by the duty desk with clear sound both ways. | Phone and network lead | 10       | 2.3     |
| **E5**   | Check in the portal that the test calls were recorded.                                                                                                                              | Phone and network lead | 3        | 2.0     |

##### Part F. Check and release

| **Step** | **Action**                                                                                                                        | **Who**                 | **Time**  | **Rev** |
|----------|-----------------------------------------------------------------------------------------------------------------------------------|-------------------------|-----------|---------|
| **F1**   | Report the C7 result and the recovery point to the bridge.                                                                        | Database lead           | 2         | 2.0     |
| **F2**   | Open three recent cases in CaseBook and compare them with the active case summary from B3.                                        | Medical operations lead | 15        | 2.0     |
| **F3**   | On GEG-APP01 run logger -t contingency "SEC-PRO-014 check" and confirm that the entry reaches the log collector within 5 minutes. | Systems lead            | 5         | 2.3     |
| **F4**   | Release CaseBook to the duty desk. Say “released” on the bridge. The scribe records the time.                                     | Medical operations lead | 1         | 2.0     |
| **F5**   | Enter the paper cases in CaseBook within 24 hours of release. Write the CaseBook number on each DF-1.                             | Duty desk lead          | as needed | 2.2     |

##### Part G. Return to Ballard

[TABLE]

#### 7. Testing

The procedure is tested twice a year, in June and November. A test must not touch the live service. These substitutions are part of the procedure as written and are not departures from it.

| **Step**   | **In a test**                                                                                                                                                                                       |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A5**     | Send N-1 to the internal test list only, with TEST in the subject.                                                                                                                                  |
| **C2, C4** | Work from the test repository, a copy of the live one frozen at the start of the simulated outage. Add --repo1-path=/backup/pgbackrest-test to each command, and --archive-mode=off to the restore. |
| **D3**     | Use the name casebook-test.sbmaritimemed.com.                                                                                                                                                       |
| **E2, E4** | Use the test number, 206-555-0177, in place of the duty line.                                                                                                                                       |
| **Close**  | The database lead removes the restored data from GEG-DB01 the same day. The scribe records the time.                                                                                                |

Each test is recorded on form SEC-FRM-009. If an objective is missed, the part concerned is tested again within 45 days of the test.

#### 8. Related documents

| **Number**  | **Title**                            |
|-------------|--------------------------------------|
| SEC-STD-001 | Document Control Standard            |
| SEC-PRO-009 | Security Incident Response Procedure |
| SEC-PRO-011 | Backup Procedure                     |
| SEC-FRM-009 | Contingency Test Record (form)       |

#### 9. Revision history

| **Version** | **Effective**    | **Changes**                                                                                                   | **Source**                       |
|-------------|------------------|---------------------------------------------------------------------------------------------------------------|----------------------------------|
| 1.0         | 16 May 2022      | First issue.                                                                                                  |                                  |
| 2.0         | 12 February 2024 | Spokane standby site replaces the hosted copy. Parts C to G rewritten.                                        | Project                          |
| 2.1         | 1 July 2024      | A3 vault folder. B3 laptop name. C3 to C5, G3 and G4 service name and restore command. E1 and E2 new carrier. | SEC-TR-2024-01                   |
| 2.2         | 23 June 2025     | A5 web console. B1 box contents. C6 and C7 added. F5 time limit.                                              | SEC-TR-2025-01                   |
| 2.3         | 1 December 2025  | E4 satellite call added. F3 log check added.                                                                  | SEC-TR-2025-02, findings 2 and 4 |

#### Appendix 1. Systems and addresses

| **Host**  | **Site**          | **Use**                                | **Address**   | **Software**                                                     |
|-----------|-------------------|----------------------------------------|---------------|------------------------------------------------------------------|
| SEA-APP01 | Ballard           | CaseBook, live                         | 203.0.113.24  | CaseBook; Ubuntu 22.04                                           |
| SEA-DB01  | Ballard           | Case database, live                    | 10.20.4.11    | PostgreSQL 12; data in /var/lib/postgresql/12/main               |
| GEG-APP01 | Spokane           | CaseBook, standby                      | 198.51.100.24 | CaseBook; Ubuntu 22.04                                           |
| GEG-DB01  | Spokane           | Case database, standby                 | 10.60.4.11    | PostgreSQL 12; data in /var/lib/postgresql/12/main               |
| GEG-FS01  | Spokane           | Backup repository and release packages | 10.60.4.20    | pgBackRest repository in /backup/pgbackrest, mounted on GEG-DB01 |
| DESK-LT2  | Ballard duty room | Nightly case export                    | not fixed     | Windows 11, encrypted disk                                       |

The live database sends its transaction log to Spokane at least every 5 minutes. A full backup runs on Sunday and a differential backup on the other nights, at 23:00 Pacific.

#### Appendix 2. Notice N-1

**Subject:** Duty line and case records: temporary working arrangements

Our Ballard systems are out of service as of \[time\] Pacific on \[date\]. The duty line, 206-555-0150, is still the number to call. You may reach a recording for up to 30 minutes while calls are moved. If you have an emergency and cannot get through, call the U.S. Coast Guard on VHF channel 16 or your usual rescue center. When you call about an open case, please have the patient’s medicine list to hand. We will write again when normal service is back.

Duty desk, Salmon Bay Maritime Medicine

## SEC-STD-001\_document\_control.pdf

[Open the file](inputs/SEC-STD-001_document_control.pdf) · PDF, 69 KB

```
--- page 1 of 2 ---
Salmon Bay Maritime Medicine    |    SEC-STD-001 Document Control Standard    |    v1.4
Document Control Standard
Document
SEC-STD-001
Version
1.4
Effective
13 January 2025
Owner
Layla Cunningham, Security Officer
1. What this covers
Security policies, standards, procedures, forms and test records: every document with a number that begins SEC.
2. Numbers and file names
2.1
Standing documents are numbered SEC-POL, SEC-STD, SEC-PRO or SEC-FRM and three digits. Test records 
are numbered SEC-TR, the year, and a two-digit count within the year.
2.2
File names are the number and, for standing documents, the version: SEC-PRO-009_v3.1.docx. A draft 
adds _DRAFT: SEC-PRO-009_v3.2_DRAFT.docx. A test record is named by its number alone: SEC-TR-
2024-01.docx.
3. Versions
3.1
A major version (2.0, 3.0) is needed when the scope, an objective, or the person who may declare or 
approve is changed. The Managing Director and the Security Officer both approve it.
3.2
Every other correction is a minor version (2.1, 2.2). The Security Officer approves it.
4. Revising a document
4.1
Start from the current issued file and keep its layout. Issue the whole document, not a list of changes.
4.2
Step numbers do not change within a major version. A new step takes the number of the step before it and 
a letter (B2a). A step that is dropped keeps its number and is marked Withdrawn.
4.3
Where a step table has a Rev column, put the new version against each step that has changed, and only 
those.
4.4
Carry a correction through to every place it applies, appendices included.
4.5
Only changes agreed by the step’s owner go in. Other proposals stay out of the document.
4.6
The revision history lists each step, table or appendix changed and the source of the change, such as a test 
record and finding number.
4.7
A draft is marked “Draft for approval” on the first page. Effective date, next review date and approval are 
left open until it is signed. The next review falls one year after the effective date.
5. Test records
5.1
Use the current form and complete every section. Where there is nothing to report, say so. Remove the 
guidance text.
Internal.    Page 1 of 2

--- page 2 of 2 ---
Salmon Bay Maritime Medicine    |    SEC-STD-001 Document Control Standard    |    v1.4
5.2
The record is written by someone who did not carry out a step in the test.
5.3
Give times in Pacific time, 24-hour clock, to the minute. Drop the seconds; do not round up. Convert 
system logs kept in UTC. Work out intervals from the times as shown. Data loss is the exception and is 
given in minutes and seconds.
5.4
Where a system recorded an event, its time is used in place of the scribe’s.
5.5
List every step of the procedure with a result code, including steps that were not tested.
5.6
A missed objective is recorded as missed, with the amount.
5.7
Each finding leads to a change in the procedure, an action, or both. If neither, say why. An action has one 
owner and one due date. Actions from the last record are carried forward by their original number until 
closed.
5.8
Leave out patient names, vessel names, case numbers, passwords and PINs.
5.9
The record is signed within 10 business days of the test.
6. Keeping documents
6.1
Records and superseded versions are kept for six years from the date they were made or were last in 
effect, whichever is later (45 CFR 164.316(b)(2)).
7. Revision history
Version
Effective
Changes
1.0
2 May 2022
First issue.
1.2
12 February 2024
Test records added.
1.3
1 July 2024
Rev column rule added.
1.4
13 January 2025
Rule 5.4 added. Retention wording.
Internal.    Page 2 of 2
```

## SEC-TR-2025-02.pdf

[Open the file](inputs/SEC-TR-2025-02.pdf) · PDF, 153 KB

```
--- page 1 of 4 ---
Salmon Bay Maritime Medicine    |    SEC-TR-2025-02 Contingency Test Record    |    Form SEC-FRM-009 v1.3
Contingency Test Record
Record number
SEC-TR-2025-02
Procedure and version tested
SEC-PRO-014 v2.2, 23 June 2025
Date of test
Saturday, 8 November 2025
Start and close of test
08:00 to 12:06
Kind of test
Functional test of parts A to F, standby systems isolated from live
Test lead
Layla Cunningham
Prepared by
Laura Watkins
Date prepared
18 November 2025
1. Scope and method
The test simulated the loss of power to the Ballard server room at 08:00. The live service stayed up and was not 
touched. The database was restored in Spokane from a copy of the backup repository frozen at 08:00, and calls 
used the test number.
Parts A to F were run. Part G, the return to Ballard, was not run. It was read through with the role holders on 12 
November and no correction was needed.
2. People
Name
Role in the test
Location
Jean Hill
Declaring authority
Home
Layla Cunningham
Recovery coordinator, test lead
Ballard, duty room
Agnieszka Arnold
Medical operations lead
Ballard, duty room
Emily Burke
Duty desk lead
Ballard, duty room
Igor Vasquez
Database lead
Home
Marisol Mason
Systems lead
Home
Homer Kim
Phone and network lead
Ballard, duty room
Tammy Novak
Scribe
Ballard, duty room
3. Results against objectives
No.
Objective and limit
Start
End
Result
Met or missed
O1
Duty desk working on paper, 15 minutes
08:09
08:20
11 min
Met
O2
Duty line answered through Spokane, 30 
minutes
08:09
08:33
24 min
Met
O3
Case records released to the duty desk, 4 
hours
08:09
11:11
3 h 02 min
Met
O4
Data loss, 15 minutes
07:53:48
08:00:00
6 min 12 s
Met
Internal, restricted.    Page 1 of 4

--- page 2 of 4 ---
Salmon Bay Maritime Medicine    |    SEC-TR-2025-02 Contingency Test Record    |    Form SEC-FRM-009 v1.3
4. Results by step
Step
Code
Time
Note
A1
P
08:08
A2
P
08:09
A3
D
08:15
The bridge rang busy twice. Finding 1.
A4
P
08:21
A5
P
08:25
Sent to the test list.
B1
D
08:17
Formulary in the box was the 2023 edition. Finding 3.
B2
P
08:20
B3
D
08:34
Laptop battery was flat. Run from a borrowed charger. Finding 5.
B4
P
08:36
C1
P
08:19
C2
P
08:23
C3
P
08:25
C4
P
09:08
C5
P
09:19
C6
P
09:21
07:53:48
C7
P
09:30
PASS
D1
P
09:36
D2
P
09:38
D3
P
09:47
Test name used.
D4
P
09:55
E1
P
08:24
E2
P
08:26
Test number used.
E3
P
08:30
E4
P
08:33
Mobile and landline, as v2.2 requires. No satellite call. Finding 2.
E5
P
08:40
F1
P
09:57
F2
P
10:15
F3
D
11:08
The step in v2.2 does not say how to check that logs arrive. A method was worked out 
during the test. Finding 4.
F4
P
11:11
F5
P
11:46
Two paper cases.
G1 to G6
N
Read through on 12 November.
5. Principal events
Time
Event
08:00
Simulated loss of power at Ballard. Test repository frozen.
08:09
Contingency declared.
08:20
First paper case form started.
08:33
Second test call answered through Spokane.
Internal, restricted.    Page 2 of 4

--- page 3 of 4 ---
Salmon Bay Maritime Medicine    |    SEC-TR-2025-02 Contingency Test Record    |    Form SEC-FRM-009 v1.3
Time
Event
09:19
Database open in Spokane.
09:55
Duty desk signed in to CaseBook in Spokane.
11:08
Log delivery confirmed.
11:11
CaseBook released to the duty desk.
12:06
Test closed. Restored data removed from GEG-DB01.
6. Findings
No.
Step
What happened and why
What follows
1
A3
The conference bridge was busy on the first two attempts. The 
carrier had a fault on that number for about 5 minutes.
Action A2, a second number for the 
bridge.
2
E4
Version 2.2 asks for a mobile and a landline call only. Most 
vessels call by satellite.
Procedure change: satellite test call 
added at E4.
3
B1
The printed formulary was two years old.
Action A1.
4
F3
The step said “check logging” without a method. It took 53 
minutes to settle how to check it.
Procedure change: F3 rewritten with a 
command and a 5-minute limit.
5
B3
DESK-LT2 is stored without a charger and the battery was flat. 
It cost 10 minutes.
Action A3.
7. Actions from the last record
Action
Description
Owner
Status
2025-01-A1
Buy a satellite handset for the duty room.
Homer Kim
Closed 30 October 2025
2025-01-A2
Print the vessel medicine chest lists for the 
downtime box.
Emily Burke
Closed 3 July 2025
8. New actions
Action
Description
Owner
Due
2025-02-A1
Replace the formulary in the downtime box with the 2025 
edition.
Emily Burke
15 December 
2025
2025-02-A2
Arrange a second dial-in number for the conference 
bridge.
Homer Kim
31 January 2026
2025-02-A3
Fit a charging dock for DESK-LT2 in cabinet 3.
Emily Burke
31 January 2026
9. Conclusion
All four objectives were met. The procedure can be relied on for the loss of the Ballard server room, with two 
corrections to be issued as version 2.3. The duty line has not yet been tested with a satellite call. That must be 
done in the June 2026 test.
Internal, restricted.    Page 3 of 4

--- page 4 of 4 ---
Salmon Bay Maritime Medicine    |    SEC-TR-2025-02 Contingency Test Record    |    Form SEC-FRM-009 v1.3
10. Sources
Source
Covers
Clock
Scribe log, 8 November 2025
All parts
Pacific
GEG-DB01 session capture
C2 to C7
UTC
Carrier call export
E4, E5
UTC
Debrief notes, 12 November 2025
Findings and actions
11. Signatures
Name
Signature
Date
Prepared by
Laura Watkins
signed
18 November 2025
Security Officer
Layla Cunningham
signed
20 November 2025
Internal, restricted.    Page 4 of 4
```
