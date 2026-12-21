# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## alert\_rules\_and\_history.xlsx

[Open the file](inputs/alert_rules_and_history.xlsx) · Excel workbook, 25 KB

**Sheet: Rules**

| Alert rules in force, fulfillment platform |   |   |   |   |
|---|---|---|---|---|
| Exported September 21, 2026 07:40 |   |   |   |   |
| Rule | Name | Condition | State when no data | Action |
| R01 | CPU high | host cpu avg &gt; 85% for 15 min | OK | Page |
| R02 | Memory high | host mem\_used &gt; 95% for 5 min | OK | Page |
| R03 | Filesystem full | filesystem used &gt; 90% | OK | Page |
| R04 | Link busy | WAN utilization &gt; 75% for 10 min | OK | Page |
| R05 | Java heap high | heap\_used &gt; 95% for 15 min | OK | Page |
| R06 | Certificate expiry | days to expiry &lt; 14 | OK | Page |
| R07 | Job failed | job status not SUCCESS | OK | Page |
| R08 | Host down | no ping reply for 5 min | n/a | Page |
| R09 | Standby lag | replay lag &gt; 60 s | OK | Page |
| R10 | DB connections | connections &gt; 85% of max\_connections | OK | Page |
| R11 | Link latency | RTT &gt; 60 ms for 1 min | OK | Page |
| R12 | XID age | datfrozenxid age &gt; 1,000 million | OK | Page |
| R13 | Disk latency | disk await &gt; 20 ms for 10 min | OK | Page |

**Sheet: Alert history**

| Alert | Raised (local) | Rule | Host or link | Object | Value | Minutes open | Acknowledged by | Comment |
|---|---|---|---|---|---|---|---|---|
| AL-61204 | 2026-06-29 01:26 | R11 | rke-bristol-200m | rtt | 95 ms | 5 | mrodriguez |   |
| AL-61205 | 2026-06-29 03:15 | R04 | rke-lyn-1g | utilization | 81% | 15 | mford |   |
| AL-61206 | 2026-06-29 04:38 | R02 | ofp-db01 | mem\_used | 95.3% | 109 | gmcdonald |   |
| AL-61207 | 2026-06-29 17:27 | R02 | ofp-db01 | mem\_used | 95.5% | 114 | mford |   |
| AL-61208 | 2026-06-29 19:40 | R02 | ofp-db01 | mem\_used | 96.8% | 138 | mrodriguez |   |
| AL-61209 | 2026-06-29 23:08 | R01 | ofp-bat01 | cpu | 96% | 69 | gmcdonald |   |
| AL-61210 | 2026-06-30 03:15 | R04 | rke-lyn-1g | utilization | 82% | 15 | rscott |   |
| AL-61211 | 2026-06-30 18:22 | R02 | ofp-db01 | mem\_used | 96.6% | 83 | rscott |   |
| AL-61212 | 2026-06-30 23:06 | R01 | ofp-bat01 | cpu | 96% | 62 | mford |   |
| AL-61213 | 2026-07-01 03:15 | R04 | rke-lyn-1g | utilization | 82% | 15 | pivanova |   |
| AL-61214 | 2026-07-01 03:47 | R02 | ofp-db01 | mem\_used | 96.6% | 112 | mrodriguez |   |
| AL-61215 | 2026-07-01 04:08 | R02 | ofp-db01 | mem\_used | 96.5% | 104 | mrodriguez |   |
| AL-61216 | 2026-07-01 23:09 | R01 | ofp-bat01 | cpu | 96% | 73 | mrodriguez |   |
| AL-61217 | 2026-07-01 23:15 | R02 | ofp-db01 | mem\_used | 96.4% | 108 | gmcdonald |   |
| AL-61218 | 2026-07-02 02:09 | R02 | ofp-db01 | mem\_used | 95.7% | 130 | gmcdonald |   |
| AL-61219 | 2026-07-02 03:15 | R04 | rke-lyn-1g | utilization | 83% | 15 | gmcdonald |   |
| AL-61220 | 2026-07-02 13:28 | R02 | ofp-db01 | mem\_used | 95.9% | 53 | mrodriguez |   |
| AL-61221 | 2026-07-02 13:29 | R02 | ofp-db01 | mem\_used | 96.0% | 117 | rscott |   |
| AL-61222 | 2026-07-02 18:18 | R02 | ofp-db01 | mem\_used | 96.6% | 107 | gmcdonald |   |
| AL-61223 | 2026-07-02 20:52 | R02 | ofp-db01 | mem\_used | 95.6% | 10 | mford |   |
| AL-61224 | 2026-07-02 21:57 | R02 | ofp-db01 | mem\_used | 96.5% | 136 | gmcdonald |   |
| AL-61225 | 2026-07-02 23:14 | R01 | ofp-bat01 | cpu | 96% | 93 | gmcdonald |   |
| AL-61226 | 2026-07-03 03:15 | R04 | rke-lyn-1g | utilization | 81% | 15 | pivanova |   |
| AL-61227 | 2026-07-03 12:39 | R02 | ofp-db01 | mem\_used | 95.7% | 52 | rscott |   |
| AL-61228 | 2026-07-03 19:07 | R02 | ofp-db01 | mem\_used | 96.7% | 133 | gmcdonald |   |
| AL-61229 | 2026-07-03 20:08 | R02 | ofp-db01 | mem\_used | 95.3% | 76 | gmcdonald |   |
| AL-61230 | 2026-07-03 23:06 | R01 | ofp-bat01 | cpu | 96% | 62 | mrodriguez |   |
| AL-61231 | 2026-07-04 01:22 | R03 | ofp-bat01 | /staging | 91.5% | 1680 | gmcdonald |   |
| AL-61232 | 2026-07-04 02:02 | R09 | ofp-db02 | replay\_lag | 70 s | 2 | rscott |   |
| AL-61233 | 2026-07-04 03:15 | R04 | rke-lyn-1g | utilization | 81% | 15 | gmcdonald |   |
| AL-61234 | 2026-07-04 18:27 | R02 | ofp-db01 | mem\_used | 96.8% | 42 | gmcdonald |   |
| AL-61235 | 2026-07-05 00:05 | R02 | ofp-db01 | mem\_used | 96.8% | 110 | gmcdonald |   |
| AL-61236 | 2026-07-05 01:43 | R02 | ofp-db01 | mem\_used | 96.1% | 125 | mrodriguez |   |
| AL-61237 | 2026-07-05 03:15 | R04 | rke-lyn-1g | utilization | 80% | 15 | mford |   |
| AL-61238 | 2026-07-05 23:06 | R01 | ofp-bat01 | cpu | 96% | 62 | pivanova |   |
| AL-61239 | 2026-07-06 00:05 | R06 | lb | \*.millmountainwholesale.com | 14 days | 0 | pivanova | Renewed Jul 9 |
| AL-61240 | 2026-07-06 03:15 | R04 | rke-lyn-1g | utilization | 82% | 15 | gmcdonald |   |
| AL-61241 | 2026-07-06 04:01 | R02 | ofp-db01 | mem\_used | 95.3% | 107 | pivanova |   |
| AL-61242 | 2026-07-06 23:05 | R01 | ofp-bat01 | cpu | 96% | 57 | mrodriguez |   |
| AL-61243 | 2026-07-07 03:15 | R04 | rke-lyn-1g | utilization | 81% | 15 | mford |   |
| AL-61244 | 2026-07-07 16:07 | R02 | ofp-db01 | mem\_used | 96.7% | 9 | mrodriguez |   |
| AL-61245 | 2026-07-07 23:04 | R01 | ofp-bat01 | cpu | 96% | 50 | rscott |   |
| AL-61246 | 2026-07-08 03:15 | R04 | rke-lyn-1g | utilization | 82% | 15 | mford |   |
| AL-61247 | 2026-07-08 03:47 | R02 | ofp-db01 | mem\_used | 96.5% | 117 | gmcdonald |   |
| AL-61248 | 2026-07-08 06:56 | R11 | rke-bristol-200m | rtt | 86 ms | 8 | mrodriguez |   |
| AL-61249 | 2026-07-08 12:03 | R02 | ofp-db01 | mem\_used | 96.5% | 51 | pivanova |   |
| AL-61250 | 2026-07-08 22:09 | R02 | ofp-db01 | mem\_used | 96.8% | 141 | gmcdonald |   |
| AL-61251 | 2026-07-08 23:06 | R01 | ofp-bat01 | cpu | 96% | 60 | rscott |   |
| AL-61252 | 2026-07-09 01:36 | R02 | ofp-db01 | mem\_used | 95.5% | 63 | gmcdonald |   |
| AL-61253 | 2026-07-09 03:15 | R04 | rke-lyn-1g | utilization | 82% | 15 | mrodriguez |   |
| AL-61254 | 2026-07-09 06:05 | R02 | ofp-db01 | mem\_used | 96.3% | 18 | gmcdonald |   |
| AL-61255 | 2026-07-09 21:22 | R02 | ofp-db01 | mem\_used | 96.5% | 146 | rscott |   |
| AL-61256 | 2026-07-09 23:08 | R01 | ofp-bat01 | cpu | 96% | 70 | mford |   |
| AL-61257 | 2026-07-10 03:15 | R04 | rke-lyn-1g | utilization | 80% | 15 | mford |   |
| AL-61258 | 2026-07-10 05:30 | R02 | ofp-db01 | mem\_used | 96.0% | 143 | gmcdonald |   |
| AL-61259 | 2026-07-10 08:41 | R02 | ofp-db01 | mem\_used | 96.1% | 16 | mrodriguez |   |
| AL-61260 | 2026-07-10 13:29 | R02 | ofp-db01 | mem\_used | 95.3% | 167 | mford |   |
| AL-61261 | 2026-07-10 17:05 | R02 | ofp-db01 | mem\_used | 95.9% | 152 | gmcdonald |   |
| AL-61262 | 2026-07-10 23:03 | R01 | ofp-bat01 | cpu | 96% | 52 | gmcdonald |   |

… (326 more rows in the original file)

## change\_register.xlsx

[Open the file](inputs/change_register.xlsx) · Excel workbook, 10 KB

**Sheet: Change log**

| Change register: fulfillment platform and shared infrastructure, June 1 to September 20, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change | Date | Type | Owner | System | Description | Status | Closure note |
| CHG-26-0334 | 2026-06-02 | Standard | M. Rodriguez | ofp-int01 | Add AS2 profile for Botetourt Orchards | Closed |   |
| CHG-26-0338 | 2026-06-04 | Normal | G. McDonald | RKE core | Replace failed SFP on rke-core2 port 1/14 | Closed | Spare used, reorder placed |
| CHG-26-0340 | 2026-06-09 | Standard | R. Scott | VMware | Remove 11 orphaned test VMs from POOL2 | Closed |   |
| CHG-26-0345 | 2026-06-14 | Normal | R. Scott | All Linux hosts | Monthly OS patching and reboot (RHEL 8.10) | Closed | All hosts back by 08:05 |
| CHG-26-0350 | 2026-06-16 | Standard | P. Ivanova | ofp-db01 | Grant read access on order\_line to pricing analyst role | Closed |   |
| CHG-26-0353 | 2026-06-18 | Normal | G. McDonald | RKE-INET | Firewall rule set review, 14 unused rules removed | Closed |   |
| CHG-26-0355 | 2026-06-23 | Standard | M. Rodriguez | ofp-int01 | Rotate SFTP keys for two brokers | Closed |   |
| CHG-26-0357 | 2026-06-25 | Normal | M. Ford | ofp-rf01 | RF gateway 4.8.1 to 4.8.3 | Closed | Scanner reconnect problem in freezer aisles resolved |
| CHG-26-0359 | 2026-06-30 | Standard | R. Scott | corp-fs01 | Extend document image volume from 3.5 to 4.0 TB | Closed | Thin volume, no effect on pool |
| CHG-26-0364 | 2026-07-07 | Standard | P. Ivanova | ofp-db01 | Rebuild two indexes on item\_master | Closed |   |
| CHG-26-0368 | 2026-07-09 | Standard | G. McDonald | ofp-lb01 | Install renewed wildcard certificate | Closed | Expires Jul 19, 2027 |
| CHG-26-0370 | 2026-07-12 | Normal | R. Scott | All Linux hosts | Monthly OS patching and reboot | Closed | Completed 08:10 |
| CHG-26-0373 | 2026-07-14 | Standard | M. Rodriguez | ofp-int01 | Add AS2 profile for Franklin County Dairy | Closed |   |
| CHG-26-0377 | 2026-07-18 | Normal | P. Ivanova | ofp-db01 / test restore host | Semi-annual restore test of BKP\_OFPDB to test host | Closed | Cluster opened, row counts matched. 7 h 20 min. Next test January 2027 |
| CHG-26-0381 | 2026-07-22 | Emergency | R. Scott | ofp-app02 | Restart ofp-app02 on another ESXi host after power supply fault | Closed | Out 10:00 to 13:00. Users moved to ofp-app01 by load balancer |
| CHG-26-0384 | 2026-07-23 | Emergency | R. Scott | VMware | Replace power supply in esx-rke-03 | Closed |   |
| CHG-26-0386 | 2026-07-28 | Standard | M. Ford | ofp-prn01 | Add four label printers, dock doors 31 to 34 | Closed |   |
| CHG-26-0390 | 2026-07-29 | Normal | R. Scott | Monitoring | Monitoring server database compaction | Closed | No samples stored 13:00 to 16:00 |
| CHG-26-0393 | 2026-07-31 | Standard | M. Rodriguez | ofp-int01 | Correct record length check on store order import | Closed | Follows failed import on Jul 30 |
| CHG-26-0395 | 2026-08-03 | Standard | M. Rodriguez | ofp-int01 | edi-gateway payload trace to FULL and EDI\_SPOOL\_PURGE held, so all documents are kept while Shenandoah Valley Produce is brought on | In progress | Planned back-out Aug 14. Partner sign-off outstanding |
| CHG-26-0399 | 2026-08-05 | Emergency | R. Scott | rke-san01 | Controller A reset by vendor after cache battery warning | Closed | 23:40 to 00:35. Battery replaced Aug 6 |
| CHG-26-0403 | 2026-08-09 | Normal | R. Scott | All Linux hosts | Monthly OS patching and reboot | Closed | Completed 08:00 |
| CHG-26-0406 | 2026-08-11 | Standard | G. McDonald | RKE-BRISTOL | Carrier maintenance, traffic on backup path 01:00 to 02:10 | Closed |   |
| CHG-26-0409 | 2026-08-12 | Normal | P. Ivanova | ofp-db03 | Retire reporting replica ofp-db03. Reports now served from the cloud warehouse, loaded hourly through slot dw\_feed | Closed | VM shut down 08:10. Monitoring and DNS entries removed. VM and disk to be deleted after two weeks |
| CHG-26-0413 | 2026-08-18 | Standard | M. Ford | ofp-app01, ofp-app02 | Increase log rotation to 14 files | Closed |   |
| CHG-26-0417 | 2026-08-20 | Standard | R. Scott | rke-san01 | Create 1.2 TB thin LUN L031 for ofp-db01 and matching LUN at Lynchburg | Closed | Presented and formatted XFS, mounted /pgdata2 |
| CHG-26-0421 | 2026-08-23 | Normal | P. Ivanova | ofp-db01, ofp-db02 | Move tablespace ts\_hist (order\_history, invoice\_history, lot\_trace) from /pgdata to /pgdata2 to spread I/O | Closed | 510 GB moved, 06:05 to 09:20. Backup impact assessed as none: same cluster, same host, job unchanged. Backup ran 12:00, SUCCESS |
| CHG-26-0423 | 2026-08-26 | Standard | R. Scott | ofp-db03 | Delete VM and LUN L014 | Closed |   |
| CHG-26-0427 | 2026-08-27 | Normal | G. McDonald | RKE-LYN | Change OSPF cost so Lynchburg traffic prefers the 1 Gb circuit | Closed |   |
| CHG-26-0432 | 2026-09-01 | Standard | M. Rodriguez | ofp-int01 | Add AS2 profile for New River Egg Co. | Closed |   |
| CHG-26-0435 | 2026-09-03 | Standard | R. Scott | ofp-int01, ofp-prn01 | Monitoring agent 5.2 to 5.3, pilot on two hosts | Closed | Installed 14:20. Both hosts reporting, all checks green. Approved for remaining hosts |
| CHG-26-0438 | 2026-09-08 | Standard | P. Ivanova | ofp-db01 | Add index on lot\_trace(received\_date) | Closed |   |
| CHG-26-0441 | 2026-09-10 | Standard | M. Ford | ofp-rf01 | Add 40 scanner licenses for seasonal staff | Closed |   |
| CHG-26-0446 | 2026-09-13 | Normal | R. Scott | All Linux hosts | Monthly OS patching and reboot | Closed | Completed 08:15 |
| CHG-26-0450 | 2026-09-15 | Standard | G. McDonald | RKE-INET | Block list update | Closed |   |
| CHG-26-0452 | 2026-09-17 | Standard | M. Rodriguez | ofp-int01 | Archive old trading partner profiles (6) | Closed |   |

**Sheet: Forward schedule**

| Forward schedule as of September 21, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change | Date | Time (local) | Type | Work | Owner | Status |
| CHG-26-0455 | 2026-09-27 | 06:00 to 10:00 | Normal | UPS battery replacement, Roanoke server room. Platform on single feed | G. McDonald | Approved. Whole window reserved |
| CHG-26-0457 | 2026-09-29 | 10:00 | Standard | Monitoring agent 5.2 to 5.3 on remaining platform hosts (db01, db02, app01, app02, bat01, rf01, lb01) | R. Scott | Scheduled |
| CHG-26-0458 | 2026-10-04 | 06:00 to 09:00 | Normal | Core switch firmware, rke-core1 and rke-core2. All Roanoke hosts lose network during this work | G. McDonald | Approved |
| CHG-26-0461 | 2026-10-11 | 06:00 to 08:30 | Normal | Monthly OS patching and reboot, all Linux hosts | R. Scott | Approved |
|   | 2026-10-12 | 00:00 |   | Year-end change freeze begins |   |   |
|   | 2027-01-04 | 06:00 |   | Year-end change freeze ends |   |   |
|   | 2027-01-10 | 06:00 to 10:00 | Normal | Monthly OS patching and reboot, all Linux hosts | R. Scott | Planned |

## db\_health\_daily.csv

[Open the file](inputs/db_health_daily.csv) · CSV table, 6 KB

| sample\_date | db\_size\_gb | pgwal\_dir\_gb | max\_datfrozenxid\_age\_m | dead\_tup\_stock\_alloc\_m | dead\_tup\_order\_line\_m | autovacuum\_runs | max\_connections\_used | standby\_db02\_lag\_s | cache\_hit\_pct | xact\_commit | deadlocks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-29 | 1976.0 | 15.9 | 122.3 | 1.06 | 1.72 | 52 | 184 | 0.1 | 99.07 | 4270895 | 2 |
| 2026-06-30 | 1977.3 | 14.8 | 126.6 | 0.37 | 1.59 | 55 | 183 | 0.3 | 99.13 | 4322968 | 3 |
| 2026-07-01 | 1979.6 | 14.8 | 131.0 | 0.71 | 1.13 | 42 | 183 | 0.6 | 99.13 | 4425556 | 2 |
| 2026-07-02 | 1980.9 | 16.5 | 135.4 | 1.08 | 1.30 | 40 | 198 | 0.5 | 99.09 | 4346115 | 2 |
| 2026-07-03 | 1982.9 | 14.8 | 139.8 | 0.77 | 1.78 | 42 | 203 | 0.7 | 99.16 | 4454452 | 2 |
| 2026-07-04 | 1983.8 | 16.3 | 142.0 | 0.63 | 1.06 | 39 | 115 | 0.5 | 99.09 | 2213975 | 0 |
| 2026-07-05 | 1986.1 | 15.1 | 146.5 | 0.39 | 1.92 | 44 | 175 | 0.9 | 99.07 | 4505249 | 2 |
| 2026-07-06 | 1988.2 | 14.4 | 151.3 | 0.56 | 1.62 | 54 | 201 | 2.3 | 99.11 | 4713408 | 1 |
| 2026-07-07 | 1989.1 | 17.2 | 155.8 | 0.76 | 1.20 | 44 | 209 | 0.5 | 99.14 | 4505711 | 1 |
| 2026-07-08 | 1991.3 | 16.5 | 159.9 | 0.72 | 1.74 | 42 | 204 | 0.4 | 99.14 | 4131955 | 2 |
| 2026-07-09 | 1993.0 | 14.8 | 164.6 | 1.08 | 1.29 | 52 | 203 | 0.5 | 99.08 | 4674285 | 0 |
| 2026-07-10 | 1994.4 | 15.4 | 169.0 | 0.48 | 1.56 | 48 | 184 | 0.9 | 99.16 | 4460461 | 1 |
| 2026-07-11 | 1995.9 | 15.3 | 171.3 | 1.05 | 1.98 | 38 | 105 | 3.2 | 99.08 | 2289741 | 3 |
| 2026-07-12 | 1998.1 | 16.4 | 175.9 | 1.09 | 1.31 | 51 | 171 | 1.0 | 99.15 | 4598500 | 0 |
| 2026-07-13 | 2000.1 | 16.4 | 180.1 | 0.55 | 1.83 | 50 | 208 | 1.1 | 99.12 | 4234163 | 0 |
| 2026-07-14 | 2001.9 | 16.8 | 184.4 | 0.72 | 0.63 | 54 | 176 | 1.7 | 99.05 | 4289689 | 1 |
| 2026-07-15 | 2003.1 | 15.6 | 189.0 | 0.26 | 1.29 | 39 | 213 | 1.1 | 99.11 | 4521304 | 0 |
| 2026-07-16 | 2004.7 | 16.0 | 193.5 | 0.56 | 1.18 | 38 | 171 | 2.1 | 99.08 | 4582723 | 1 |
| 2026-07-17 | 2006.1 | 14.6 | 197.9 | 0.50 | 1.96 | 40 | 168 | 0.5 | 99.06 | 4317312 | 1 |
| 2026-07-18 | 2007.9 | 15.6 | 54.8 | 0.99 | 0.66 | 50 | 102 | 0.3 | 99.10 | 2196602 | 0 |
| 2026-07-19 | 2010.1 | 15.6 | 59.0 | 0.77 | 1.39 | 48 | 170 | 1.9 | 99.19 | 4288217 | 2 |
| 2026-07-20 | 2011.5 | 16.3 | 63.6 | 0.26 | 1.83 | 53 | 188 | 1.0 | 99.10 | 4558233 | 0 |
| 2026-07-21 | 2012.5 | 15.9 | 67.9 | 1.02 | 1.42 | 51 | 208 | 0.7 | 99.16 | 4283138 | 1 |
| 2026-07-22 | 2014.7 | 14.2 | 72.0 | 1.04 | 0.86 | 50 | 200 | 0.1 | 99.18 | 4078890 | 0 |
| 2026-07-23 | 2017.1 | 15.4 | 76.6 | 0.53 | 0.77 | 53 | 177 | 0.6 | 99.09 | 4653077 | 1 |
| 2026-07-24 | 2017.9 | 16.3 | 80.9 | 0.27 | 0.86 | 54 | 192 | 1.7 | 99.12 | 4266316 | 2 |
| 2026-07-25 | 2020.0 | 15.5 | 83.1 | 0.65 | 0.99 | 50 | 115 | 0.7 | 99.06 | 2213938 | 1 |
| 2026-07-26 | 2021.4 | 16.4 | 87.5 | 1.05 | 0.63 | 51 | 185 | 1.1 | 99.14 | 4348446 | 3 |
| 2026-07-27 | 2023.8 | 14.6 | 91.7 | 0.78 | 0.65 | 41 | 170 | 0.6 | 99.10 | 4264839 | 3 |
| 2026-07-28 | 2025.0 | 15.4 | 96.0 | 0.47 | 1.01 | 51 | 182 | 0.6 | 99.14 | 4292197 | 0 |
| 2026-07-29 | 2027.0 | 14.4 | 100.4 | 0.34 | 1.53 | 39 | 203 | 2.2 | 99.08 | 4387092 | 1 |
| 2026-07-30 | 2028.4 | 16.0 | 105.0 | 0.69 | 1.30 | 39 | 199 | 1.8 | 99.11 | 4622142 | 3 |
| 2026-07-31 | 2030.5 | 15.7 | 109.6 | 0.47 | 1.95 | 39 | 171 | 0.8 | 99.12 | 4599132 | 1 |
| 2026-08-01 | 2031.9 | 15.8 | 111.8 | 1.07 | 1.49 | 41 | 102 | 1.1 | 99.15 | 2214848 | 3 |
| 2026-08-02 | 2034.6 | 15.9 | 116.2 | 0.71 | 1.20 | 52 | 184 | 1.3 | 99.08 | 4371423 | 0 |
| 2026-08-03 | 2035.7 | 15.0 | 121.0 | 0.73 | 0.62 | 38 | 170 | 0.4 | 99.07 | 4793743 | 2 |
| 2026-08-04 | 2037.1 | 15.4 | 125.4 | 0.41 | 1.79 | 43 | 207 | 1.3 | 99.09 | 4453488 | 0 |
| 2026-08-05 | 2038.5 | 15.8 | 130.0 | 0.42 | 1.06 | 46 | 192 | 0.9 | 99.09 | 4535157 | 2 |
| 2026-08-06 | 2040.8 | 15.5 | 134.2 | 0.53 | 1.09 | 51 | 208 | 0.8 | 99.02 | 4197075 | 1 |
| 2026-08-07 | 2042.4 | 14.3 | 138.6 | 0.76 | 1.04 | 45 | 175 | 0.9 | 99.14 | 4455921 | 1 |
| 2026-08-08 | 2043.6 | 17.1 | 141.0 | 0.44 | 2.05 | 49 | 112 | 0.3 | 99.16 | 2360413 | 2 |
| 2026-08-09 | 2046.4 | 14.0 | 145.7 | 0.90 | 1.06 | 50 | 169 | 0.9 | 99.18 | 4668314 | 0 |
| 2026-08-10 | 2047.7 | 15.6 | 150.1 | 0.33 | 1.85 | 55 | 184 | 0.7 | 99.12 | 4403939 | 1 |
| 2026-08-11 | 2049.1 | 14.7 | 154.5 | 0.33 | 1.86 | 44 | 200 | 0.6 | 99.09 | 4410659 | 3 |
| 2026-08-12 | 2050.8 | 23.3 | 158.7 | 1.81 | 1.54 | 52 | 176 | 1.1 | 99.14 | 4256077 | 0 |
| 2026-08-13 | 2052.9 | 33.0 | 163.1 | 2.55 | 1.87 | 50 | 179 | 1.4 | 99.11 | 4354048 | 1 |
| 2026-08-14 | 2053.8 | 38.2 | 167.3 | 3.35 | 2.20 | 41 | 173 | 0.2 | 99.00 | 4180507 | 3 |
| 2026-08-15 | 2056.0 | 38.8 | 169.4 | 3.43 | 2.28 | 49 | 116 | 0.6 | 98.97 | 2169492 | 0 |
| 2026-08-16 | 2058.5 | 46.9 | 173.8 | 3.74 | 2.62 | 42 | 209 | 1.7 | 98.92 | 4366980 | 1 |
| 2026-08-17 | 2059.2 | 53.4 | 178.4 | 4.67 | 2.93 | 51 | 204 | 0.4 | 99.00 | 4542535 | 1 |
| 2026-08-18 | 2061.6 | 60.2 | 182.7 | 5.19 | 3.26 | 39 | 210 | 0.4 | 98.88 | 4388015 | 1 |
| 2026-08-19 | 2063.3 | 68.1 | 187.2 | 6.04 | 3.66 | 42 | 206 | 0.8 | 98.98 | 4509171 | 2 |
| 2026-08-20 | 2064.0 | 75.7 | 191.7 | 6.91 | 3.99 | 50 | 171 | 0.6 | 98.87 | 4475329 | 3 |
| 2026-08-21 | 2066.1 | 82.3 | 196.3 | 7.38 | 4.14 | 48 | 174 | 0.5 | 98.80 | 4610142 | 3 |
| 2026-08-22 | 2068.5 | 83.0 | 198.6 | 7.61 | 4.12 | 55 | 107 | 1.0 | 98.73 | 2269136 | 1 |
| 2026-08-23 | 2069.3 | 90.2 | 203.0 | 8.04 | 4.52 | 231 | 212 | 0.3 | 98.77 | 4431151 | 2 |
| 2026-08-24 | 2073.9 | 96.8 | 207.2 | 8.79 | 4.92 | 214 | 189 | 0.9 | 98.78 | 4171736 | 2 |
| 2026-08-25 | 2077.2 | 103.3 | 211.7 | 9.76 | 5.12 | 236 | 190 | 0.1 | 98.69 | 4537052 | 0 |
| 2026-08-26 | 2082.3 | 110.7 | 216.2 | 10.15 | 5.51 | 209 | 181 | 0.5 | 98.63 | 4457252 | 0 |

… (25 more rows in the original file)

## filesystem\_daily.csv

[Open the file](inputs/filesystem_daily.csv) · CSV table, 111 KB

| sample\_date | host | mount | size\_gb | used\_gb | used\_pct |
|---|---|---|---|---|---|
| 2026-06-29 | ofp-db01 | / | 60 | 21.35 | 35.6 |
| 2026-06-29 | ofp-db01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-29 | ofp-db01 | /var/log | 40 | 10.80 | 27.0 |
| 2026-06-29 | ofp-db01 | /pgdata | 2800 | 1980.47 | 70.7 |
| 2026-06-29 | ofp-db01 | /pgwal | 650 | 15.88 | 2.4 |
| 2026-06-29 | ofp-db02 | / | 60 | 19.86 | 33.1 |
| 2026-06-29 | ofp-db02 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-29 | ofp-db02 | /pgdata | 2800 | 1977.27 | 70.6 |
| 2026-06-29 | ofp-db02 | /pgwal | 650 | 16.40 | 2.5 |
| 2026-06-29 | ofp-db03 | / | 60 | 20.70 | 34.5 |
| 2026-06-29 | ofp-db03 | /pgdata | 2800 | 1976.37 | 70.6 |
| 2026-06-29 | ofp-db03 | /pgwal | 300 | 17.19 | 5.7 |
| 2026-06-29 | ofp-app01 | / | 60 | 25.12 | 41.9 |
| 2026-06-29 | ofp-app01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-29 | ofp-app01 | /var/log | 40 | 17.68 | 44.2 |
| 2026-06-29 | ofp-app02 | / | 60 | 24.04 | 40.1 |
| 2026-06-29 | ofp-app02 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-29 | ofp-app02 | /var/log | 40 | 16.34 | 40.9 |
| 2026-06-29 | ofp-bat01 | / | 60 | 22.18 | 37.0 |
| 2026-06-29 | ofp-bat01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-29 | ofp-bat01 | /staging | 500 | 230.85 | 46.2 |
| 2026-06-29 | ofp-int01 | / | 60 | 24.79 | 41.3 |
| 2026-06-29 | ofp-int01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-29 | ofp-int01 | /var/log | 40 | 14.23 | 35.6 |
| 2026-06-29 | ofp-int01 | /var/spool/edi | 200 | 42.15 | 21.1 |
| 2026-06-29 | ofp-prn01 | / | 60 | 18.06 | 30.1 |
| 2026-06-29 | ofp-prn01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-29 | ofp-prn01 | /var/spool/cups | 30 | 4.76 | 15.9 |
| 2026-06-29 | ofp-rf01 | / | 60 | 17.58 | 29.3 |
| 2026-06-29 | ofp-rf01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-29 | ofp-rf01 | /var/log | 40 | 8.85 | 22.1 |
| 2026-06-29 | ofp-lb01 | / | 30 | 8.39 | 28.0 |
| 2026-06-29 | ofp-lb01 | /var/log | 20 | 6.16 | 30.8 |
| 2026-06-30 | ofp-db01 | / | 60 | 21.39 | 35.7 |
| 2026-06-30 | ofp-db01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-30 | ofp-db01 | /var/log | 40 | 12.11 | 30.3 |
| 2026-06-30 | ofp-db01 | /pgdata | 2800 | 1981.83 | 70.8 |
| 2026-06-30 | ofp-db01 | /pgwal | 650 | 14.77 | 2.3 |
| 2026-06-30 | ofp-db02 | / | 60 | 19.99 | 33.3 |
| 2026-06-30 | ofp-db02 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-30 | ofp-db02 | /pgdata | 2800 | 1978.63 | 70.7 |
| 2026-06-30 | ofp-db02 | /pgwal | 650 | 15.11 | 2.3 |
| 2026-06-30 | ofp-db03 | / | 60 | 20.70 | 34.5 |
| 2026-06-30 | ofp-db03 | /pgdata | 2800 | 1977.73 | 70.6 |
| 2026-06-30 | ofp-db03 | /pgwal | 300 | 15.35 | 5.1 |
| 2026-06-30 | ofp-app01 | / | 60 | 25.20 | 42.0 |
| 2026-06-30 | ofp-app01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-30 | ofp-app01 | /var/log | 40 | 18.12 | 45.3 |
| 2026-06-30 | ofp-app02 | / | 60 | 24.14 | 40.2 |
| 2026-06-30 | ofp-app02 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-30 | ofp-app02 | /var/log | 40 | 17.46 | 43.6 |
| 2026-06-30 | ofp-bat01 | / | 60 | 22.21 | 37.0 |
| 2026-06-30 | ofp-bat01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-30 | ofp-bat01 | /staging | 500 | 283.24 | 56.6 |
| 2026-06-30 | ofp-int01 | / | 60 | 24.81 | 41.4 |
| 2026-06-30 | ofp-int01 | /boot | 1 | 0.31 | 31.0 |
| 2026-06-30 | ofp-int01 | /var/log | 40 | 14.78 | 36.9 |
| 2026-06-30 | ofp-int01 | /var/spool/edi | 200 | 43.58 | 21.8 |
| 2026-06-30 | ofp-prn01 | / | 60 | 18.07 | 30.1 |

… (2,657 more rows in the original file)

## host\_metrics\_hourly.csv

[Open the file](inputs/host_metrics_hourly.csv) · CSV table, 986 KB

| ts\_utc | host | cpu\_avg\_pct | cpu\_max\_pct | mem\_used\_pct | mem\_available\_pct | swap\_used\_mb | disk\_await\_ms |
|---|---|---|---|---|---|---|---|
| 2026-06-29T04:00Z | ofp-app01 | 8.7 | 10.5 | 59.7 | 37.2 | 0 | 2.1 |
| 2026-06-29T04:00Z | ofp-app02 | 9.7 | 11.7 | 62.5 | 36.7 | 0 | 2.2 |
| 2026-06-29T04:00Z | ofp-int01 | 10.8 | 14.1 | 70.8 | 28.2 | 0 | 2.6 |
| 2026-06-29T04:00Z | ofp-bat01 | 3.0 | 5.6 | 46.3 | 48.8 | 0 | 3.2 |
| 2026-06-29T04:00Z | ofp-db01 | 14.3 | 19.9 | 95.5 | 39.3 | 0 | 3.9 |
| 2026-06-29T04:00Z | ofp-db02 | 6.0 | 7.2 | 92.6 | 45.5 | 0 | 2.2 |
| 2026-06-29T04:00Z | ofp-db03 | 14.7 | 22.0 | 91.4 | 44.6 | 0 | 4.1 |
| 2026-06-29T04:00Z | ofp-rf01 | 7.4 | 8.9 | 54.9 | 42.3 | 0 | 2.0 |
| 2026-06-29T04:00Z | ofp-prn01 | 4.8 | 6.7 | 38.9 | 57.2 | 0 | 2.0 |
| 2026-06-29T04:00Z | ofp-lb01 | 5.0 | 6.0 | 32.9 | 64.9 | 0 | 1.2 |
| 2026-06-29T05:00Z | ofp-app01 | 8.4 | 11.1 | 60.8 | 37.5 | 0 | 2.1 |
| 2026-06-29T05:00Z | ofp-app02 | 9.1 | 12.6 | 60.6 | 38.0 | 0 | 2.3 |
| 2026-06-29T05:00Z | ofp-int01 | 9.5 | 12.4 | 71.1 | 26.5 | 0 | 2.6 |
| 2026-06-29T05:00Z | ofp-bat01 | 3.5 | 6.2 | 48.8 | 48.0 | 0 | 2.6 |
| 2026-06-29T05:00Z | ofp-db01 | 12.5 | 17.6 | 94.8 | 38.2 | 0 | 3.4 |
| 2026-06-29T05:00Z | ofp-db02 | 5.7 | 6.9 | 93.0 | 46.0 | 0 | 2.4 |
| 2026-06-29T05:00Z | ofp-db03 | 12.7 | 19.1 | 90.6 | 43.3 | 0 | 3.7 |
| 2026-06-29T05:00Z | ofp-rf01 | 6.0 | 7.2 | 53.7 | 42.8 | 0 | 1.9 |
| 2026-06-29T05:00Z | ofp-prn01 | 4.7 | 6.6 | 39.1 | 57.7 | 0 | 1.9 |
| 2026-06-29T05:00Z | ofp-lb01 | 4.5 | 5.4 | 33.0 | 65.3 | 0 | 1.2 |
| 2026-06-29T06:00Z | ofp-app01 | 12.1 | 14.6 | 60.7 | 36.4 | 0 | 2.5 |
| 2026-06-29T06:00Z | ofp-app02 | 11.7 | 14.1 | 61.4 | 36.4 | 0 | 2.1 |
| 2026-06-29T06:00Z | ofp-int01 | 9.7 | 12.6 | 72.3 | 26.9 | 0 | 2.5 |
| 2026-06-29T06:00Z | ofp-bat01 | 3.2 | 5.8 | 49.0 | 46.5 | 0 | 2.5 |
| 2026-06-29T06:00Z | ofp-db01 | 14.4 | 20.0 | 94.8 | 37.7 | 0 | 3.3 |
| 2026-06-29T06:00Z | ofp-db02 | 6.7 | 8.1 | 92.5 | 45.6 | 0 | 2.5 |
| 2026-06-29T06:00Z | ofp-db03 | 11.4 | 17.1 | 91.2 | 44.2 | 0 | 4.1 |
| 2026-06-29T06:00Z | ofp-rf01 | 7.1 | 8.5 | 54.1 | 41.8 | 0 | 2.0 |
| 2026-06-29T06:00Z | ofp-prn01 | 5.7 | 8.0 | 40.0 | 58.0 | 0 | 2.0 |
| 2026-06-29T06:00Z | ofp-lb01 | 5.2 | 6.3 | 33.1 | 65.0 | 0 | 1.2 |
| 2026-06-29T07:00Z | ofp-app01 | 11.6 | 13.9 | 60.9 | 37.3 | 0 | 2.3 |
| 2026-06-29T07:00Z | ofp-app02 | 12.1 | 15.9 | 60.6 | 37.4 | 0 | 2.2 |
| 2026-06-29T07:00Z | ofp-int01 | 11.7 | 15.2 | 71.8 | 26.3 | 0 | 2.5 |
| 2026-06-29T07:00Z | ofp-bat01 | 4.1 | 7.0 | 49.2 | 49.0 | 0 | 3.2 |
| 2026-06-29T07:00Z | ofp-db01 | 15.6 | 21.6 | 95.1 | 37.3 | 0 | 3.3 |
| 2026-06-29T07:00Z | ofp-db02 | 6.0 | 7.1 | 92.9 | 45.7 | 0 | 2.3 |
| 2026-06-29T07:00Z | ofp-db03 | 16.0 | 23.9 | 90.3 | 44.0 | 0 | 3.6 |
| 2026-06-29T07:00Z | ofp-rf01 | 8.0 | 9.6 | 54.6 | 43.6 | 0 | 1.8 |
| 2026-06-29T07:00Z | ofp-prn01 | 5.0 | 6.9 | 39.5 | 58.4 | 0 | 2.1 |
| 2026-06-29T07:00Z | ofp-lb01 | 6.0 | 7.2 | 32.7 | 65.2 | 0 | 1.2 |
| 2026-06-29T08:00Z | ofp-app01 | 14.9 | 17.0 | 60.4 | 36.8 | 0 | 2.3 |
| 2026-06-29T08:00Z | ofp-app02 | 14.8 | 17.7 | 62.2 | 35.8 | 0 | 2.3 |
| 2026-06-29T08:00Z | ofp-int01 | 12.2 | 15.8 | 71.6 | 27.1 | 0 | 2.5 |
| 2026-06-29T08:00Z | ofp-bat01 | 4.4 | 7.3 | 48.5 | 48.0 | 0 | 3.1 |
| 2026-06-29T08:00Z | ofp-db01 | 18.2 | 24.7 | 95.7 | 38.4 | 0 | 3.4 |
| 2026-06-29T08:00Z | ofp-db02 | 6.0 | 7.2 | 93.0 | 45.8 | 0 | 2.3 |
| 2026-06-29T08:00Z | ofp-db03 | 18.0 | 27.0 | 90.5 | 43.1 | 0 | 4.5 |
| 2026-06-29T08:00Z | ofp-rf01 | 9.3 | 11.2 | 54.3 | 43.2 | 0 | 1.9 |
| 2026-06-29T08:00Z | ofp-prn01 | 5.4 | 7.5 | 38.9 | 58.7 | 0 | 2.1 |
| 2026-06-29T08:00Z | ofp-lb01 | 5.8 | 7.0 | 32.4 | 64.8 | 0 | 1.1 |
| 2026-06-29T09:00Z | ofp-app01 | 32.6 | 36.7 | 59.9 | 36.0 | 0 | 2.7 |
| 2026-06-29T09:00Z | ofp-app02 | 33.6 | 38.6 | 59.9 | 36.1 | 0 | 2.4 |
| 2026-06-29T09:00Z | ofp-int01 | 19.0 | 24.7 | 71.6 | 26.0 | 0 | 3.0 |
| 2026-06-29T09:00Z | ofp-bat01 | 3.5 | 6.2 | 47.5 | 51.0 | 0 | 3.6 |
| 2026-06-29T09:00Z | ofp-db01 | 26.4 | 35.0 | 95.7 | 39.0 | 0 | 3.5 |
| 2026-06-29T09:00Z | ofp-db02 | 6.9 | 8.3 | 93.9 | 47.5 | 0 | 2.5 |
| 2026-06-29T09:00Z | ofp-db03 | 27.2 | 40.9 | 90.2 | 43.4 | 0 | 4.4 |
| 2026-06-29T09:00Z | ofp-rf01 | 18.0 | 21.6 | 53.1 | 41.7 | 0 | 1.9 |
| 2026-06-29T09:00Z | ofp-prn01 | 7.8 | 11.0 | 39.5 | 58.3 | 0 | 1.9 |

… (19,108 more rows in the original file)

## job\_history.csv

[Open the file](inputs/job_history.csv) · CSV table, 50 KB

| run\_id | job | step | business\_date | start\_local | end\_local | status | records | gb\_processed | host |
|---|---|---|---|---|---|---|---|---|---|
| 418220 | OFFSITE\_COPY | SYNC | 2026-06-29 | 2026-06-29 03:05:02 | 2026-06-29 03:30:49 | SUCCESS |   | 140.2 | bkp-rke01 |
| 418221 | EDI\_SPOOL\_PURGE | DAILY | 2026-06-29 | 2026-06-29 04:50:01 | 2026-06-29 04:53:46 | SUCCESS |   | 6.2 | ofp-int01 |
| 418222 | BKP\_OFPDB | INCR | 2026-06-29 | 2026-06-29 20:15:03 | 2026-06-29 20:34:43 | SUCCESS |   | 66.9 | ofp-db01 |
| 418223 | OFP-NIGHT | 10-IMPORT | 2026-06-29 | 2026-06-29 22:30:03 | 2026-06-29 22:53:47 | SUCCESS | 234518 |   | ofp-bat01 |
| 418224 | OFP-NIGHT | 20-ALLOCATE | 2026-06-29 | 2026-06-29 22:53:52 | 2026-06-30 00:18:08 | SUCCESS | 234518 |   | ofp-bat01 |
| 418225 | OFP-NIGHT | 30-WAVEPLAN | 2026-06-29 | 2026-06-30 00:18:10 | 2026-06-30 01:23:12 | SUCCESS | 234518 |   | ofp-bat01 |
| 418226 | OFP-NIGHT | 40-EXTRACT | 2026-06-29 | 2026-06-30 01:23:15 | 2026-06-30 01:51:55 | SUCCESS | 234518 |   | ofp-bat01 |
| 418227 | OFFSITE\_COPY | SYNC | 2026-06-30 | 2026-06-30 03:05:02 | 2026-06-30 03:29:39 | SUCCESS |   | 142.2 | bkp-rke01 |
| 418228 | EDI\_SPOOL\_PURGE | DAILY | 2026-06-30 | 2026-06-30 04:50:01 | 2026-06-30 04:53:27 | SUCCESS |   | 5.6 | ofp-int01 |
| 418229 | BKP\_OFPDB | INCR | 2026-06-30 | 2026-06-30 20:15:03 | 2026-06-30 20:32:54 | SUCCESS |   | 60.7 | ofp-db01 |
| 418230 | OFP-NIGHT | 10-IMPORT | 2026-06-30 | 2026-06-30 22:30:06 | 2026-06-30 22:51:32 | SUCCESS | 211508 |   | ofp-bat01 |
| 418231 | OFP-NIGHT | 20-ALLOCATE | 2026-06-30 | 2026-06-30 22:51:38 | 2026-07-01 00:09:01 | SUCCESS | 211508 |   | ofp-bat01 |
| 418232 | OFP-NIGHT | 30-WAVEPLAN | 2026-06-30 | 2026-07-01 00:09:06 | 2026-07-01 01:03:58 | SUCCESS | 211508 |   | ofp-bat01 |
| 418233 | OFP-NIGHT | 40-EXTRACT | 2026-06-30 | 2026-07-01 01:04:01 | 2026-07-01 01:29:35 | SUCCESS | 211508 |   | ofp-bat01 |
| 418234 | OFFSITE\_COPY | SYNC | 2026-07-01 | 2026-07-01 03:05:02 | 2026-07-01 03:29:42 | SUCCESS |   | 153.2 | bkp-rke01 |
| 418235 | EDI\_SPOOL\_PURGE | DAILY | 2026-07-01 | 2026-07-01 04:50:01 | 2026-07-01 04:53:18 | SUCCESS |   | 5.4 | ofp-int01 |
| 418236 | BKP\_OFPDB | INCR | 2026-07-01 | 2026-07-01 20:15:03 | 2026-07-01 20:35:10 | SUCCESS |   | 68.4 | ofp-db01 |
| 418237 | OFP-NIGHT | 10-IMPORT | 2026-07-01 | 2026-07-01 22:30:04 | 2026-07-01 22:53:57 | SUCCESS | 237808 |   | ofp-bat01 |
| 418238 | OFP-NIGHT | 20-ALLOCATE | 2026-07-01 | 2026-07-01 22:54:01 | 2026-07-02 00:22:33 | SUCCESS | 237808 |   | ofp-bat01 |
| 418239 | OFP-NIGHT | 30-WAVEPLAN | 2026-07-01 | 2026-07-02 00:22:35 | 2026-07-02 01:32:09 | SUCCESS | 237808 |   | ofp-bat01 |
| 418240 | OFP-NIGHT | 40-EXTRACT | 2026-07-01 | 2026-07-02 01:32:15 | 2026-07-02 01:59:47 | SUCCESS | 237808 |   | ofp-bat01 |
| 418241 | OFFSITE\_COPY | SYNC | 2026-07-02 | 2026-07-02 03:05:02 | 2026-07-02 03:30:13 | SUCCESS |   | 144.6 | bkp-rke01 |
| 418242 | EDI\_SPOOL\_PURGE | DAILY | 2026-07-02 | 2026-07-02 04:50:01 | 2026-07-02 04:53:15 | SUCCESS |   | 5.8 | ofp-int01 |
| 418243 | BKP\_OFPDB | INCR | 2026-07-02 | 2026-07-02 20:15:03 | 2026-07-02 20:36:12 | SUCCESS |   | 71.9 | ofp-db01 |
| 418244 | OFP-NIGHT | 10-IMPORT | 2026-07-02 | 2026-07-02 22:30:02 | 2026-07-02 22:59:47 | SUCCESS | 296062 |   | ofp-bat01 |
| 418245 | OFP-NIGHT | 20-ALLOCATE | 2026-07-02 | 2026-07-02 22:59:52 | 2026-07-03 00:48:08 | SUCCESS | 296062 |   | ofp-bat01 |
| 418246 | OFP-NIGHT | 30-WAVEPLAN | 2026-07-02 | 2026-07-03 00:48:14 | 2026-07-03 02:35:06 | SUCCESS | 296062 |   | ofp-bat01 |
| 418247 | OFP-NIGHT | 40-EXTRACT | 2026-07-02 | 2026-07-03 02:35:11 | 2026-07-03 03:09:31 | SUCCESS | 296062 |   | ofp-bat01 |
| 418248 | OFFSITE\_COPY | SYNC | 2026-07-03 | 2026-07-03 03:05:02 | 2026-07-03 03:30:30 | SUCCESS |   | 143.4 | bkp-rke01 |
| 418249 | EDI\_SPOOL\_PURGE | DAILY | 2026-07-03 | 2026-07-03 04:50:01 | 2026-07-03 04:53:43 | SUCCESS |   | 5.6 | ofp-int01 |
| 418250 | BKP\_OFPDB | INCR | 2026-07-03 | 2026-07-03 20:15:03 | 2026-07-03 20:34:23 | SUCCESS |   | 65.7 | ofp-db01 |
| 418251 | OFP-NIGHT | 10-IMPORT | 2026-07-03 | 2026-07-03 22:30:07 | 2026-07-03 22:51:47 | SUCCESS | 209658 |   | ofp-bat01 |
| 418252 | OFP-NIGHT | 20-ALLOCATE | 2026-07-03 | 2026-07-03 22:51:50 | 2026-07-04 00:08:54 | SUCCESS | 209658 |   | ofp-bat01 |
| 418253 | OFP-NIGHT | 30-WAVEPLAN | 2026-07-03 | 2026-07-04 00:08:57 | 2026-07-04 01:03:30 | SUCCESS | 209658 |   | ofp-bat01 |
| 418254 | OFP-NIGHT | 40-EXTRACT | 2026-07-03 | 2026-07-04 01:03:35 | 2026-07-04 01:28:30 | SUCCESS | 209658 |   | ofp-bat01 |
| 418255 | OFFSITE\_COPY | SYNC | 2026-07-04 | 2026-07-04 03:05:02 | 2026-07-04 03:28:59 | SUCCESS |   | 144.8 | bkp-rke01 |
| 418256 | EDI\_SPOOL\_PURGE | DAILY | 2026-07-04 | 2026-07-04 04:50:01 | 2026-07-04 04:53:23 | SUCCESS |   | 5.8 | ofp-int01 |
| 418257 | BKP\_OFPDB | INCR | 2026-07-04 | 2026-07-04 20:15:03 | 2026-07-04 20:25:17 | SUCCESS |   | 34.8 | ofp-db01 |
| 418258 | OFFSITE\_COPY | SYNC | 2026-07-05 | 2026-07-05 03:05:02 | 2026-07-05 03:28:26 | SUCCESS |   | 156.5 | bkp-rke01 |
| 418259 | EDI\_SPOOL\_PURGE | DAILY | 2026-07-05 | 2026-07-05 04:50:01 | 2026-07-05 04:54:00 | SUCCESS |   | 5.7 | ofp-int01 |
| 418260 | STG\_PURGE | WEEKLY | 2026-07-05 | 2026-07-05 05:10:01 | 2026-07-05 05:23:21 | SUCCESS |   | 277.2 | ofp-bat01 |
| 418261 | BKP\_OFPDB | FULL | 2026-07-05 | 2026-07-05 12:00:04 | 2026-07-05 18:33:13 | SUCCESS |   | 2013.3 | ofp-db01 |
| 418262 | OFP-NIGHT | 10-IMPORT | 2026-07-05 | 2026-07-05 22:30:08 | 2026-07-05 22:51:50 | SUCCESS | 210554 |   | ofp-bat01 |
| 418263 | OFP-NIGHT | 20-ALLOCATE | 2026-07-05 | 2026-07-05 22:51:55 | 2026-07-06 00:09:46 | SUCCESS | 210554 |   | ofp-bat01 |
| 418264 | OFP-NIGHT | 30-WAVEPLAN | 2026-07-05 | 2026-07-06 00:09:50 | 2026-07-06 01:04:59 | SUCCESS | 210554 |   | ofp-bat01 |
| 418265 | OFP-NIGHT | 40-EXTRACT | 2026-07-05 | 2026-07-06 01:05:05 | 2026-07-06 01:30:07 | SUCCESS | 210554 |   | ofp-bat01 |
| 418266 | OFFSITE\_COPY | SYNC | 2026-07-06 | 2026-07-06 03:05:02 | 2026-07-06 03:29:25 | SUCCESS |   | 150.3 | bkp-rke01 |
| 418267 | EDI\_SPOOL\_PURGE | DAILY | 2026-07-06 | 2026-07-06 04:50:01 | 2026-07-06 04:53:50 | SUCCESS |   | 5.9 | ofp-int01 |
| 418268 | BKP\_OFPDB | INCR | 2026-07-06 | 2026-07-06 20:15:03 | 2026-07-06 20:32:59 | SUCCESS |   | 61.0 | ofp-db01 |
| 418269 | OFP-NIGHT | 10-IMPORT | 2026-07-06 | 2026-07-06 22:30:05 | 2026-07-06 22:50:16 | SUCCESS | 194908 |   | ofp-bat01 |
| 418270 | OFP-NIGHT | 20-ALLOCATE | 2026-07-06 | 2026-07-06 22:50:21 | 2026-07-07 00:02:56 | SUCCESS | 194908 |   | ofp-bat01 |
| 418271 | OFP-NIGHT | 30-WAVEPLAN | 2026-07-06 | 2026-07-07 00:02:58 | 2026-07-07 00:49:02 | SUCCESS | 194908 |   | ofp-bat01 |
| 418272 | OFP-NIGHT | 40-EXTRACT | 2026-07-06 | 2026-07-07 00:49:06 | 2026-07-07 01:14:01 | SUCCESS | 194908 |   | ofp-bat01 |
| 418273 | OFFSITE\_COPY | SYNC | 2026-07-07 | 2026-07-07 03:05:02 | 2026-07-07 03:28:55 | SUCCESS |   | 140.7 | bkp-rke01 |
| 418274 | EDI\_SPOOL\_PURGE | DAILY | 2026-07-07 | 2026-07-07 04:50:01 | 2026-07-07 04:53:30 | SUCCESS |   | 6.2 | ofp-int01 |
| 418275 | BKP\_OFPDB | INCR | 2026-07-07 | 2026-07-07 20:15:03 | 2026-07-07 20:32:34 | SUCCESS |   | 59.5 | ofp-db01 |
| 418276 | OFP-NIGHT | 10-IMPORT | 2026-07-07 | 2026-07-07 22:30:08 | 2026-07-07 22:49:01 | SUCCESS | 181154 |   | ofp-bat01 |
| 418277 | OFP-NIGHT | 20-ALLOCATE | 2026-07-07 | 2026-07-07 22:49:05 | 2026-07-07 23:54:30 | SUCCESS | 181154 |   | ofp-bat01 |
| 418278 | OFP-NIGHT | 30-WAVEPLAN | 2026-07-07 | 2026-07-07 23:54:33 | 2026-07-08 00:34:44 | SUCCESS | 181154 |   | ofp-bat01 |

… (441 more rows in the original file)

## jvm\_metrics\_hourly.csv

[Open the file](inputs/jvm_metrics_hourly.csv) · CSV table, 390 KB

| ts\_utc | host | service | heap\_max\_mb | heap\_used\_avg\_mb | heap\_used\_max\_mb | old\_gen\_after\_gc\_mb | gc\_time\_pct | edi\_docs\_in |
|---|---|---|---|---|---|---|---|---|
| 2026-06-29T04:00Z | ofp-int01 | edi-gateway | 8192 | 5194 | 7476 | 4174 | 0.81 | 99 |
| 2026-06-29T04:00Z | ofp-app01 | ofp-core | 12288 | 8032 | 10409 | 5348 | 1.68 |   |
| 2026-06-29T04:00Z | ofp-app02 | ofp-core | 12288 | 7650 | 10947 | 5220 | 1.25 |   |
| 2026-06-29T05:00Z | ofp-int01 | edi-gateway | 8192 | 5074 | 7306 | 4166 | 0.86 | 50 |
| 2026-06-29T05:00Z | ofp-app01 | ofp-core | 12288 | 7698 | 10483 | 5379 | 1.78 |   |
| 2026-06-29T05:00Z | ofp-app02 | ofp-core | 12288 | 7291 | 10854 | 5307 | 1.59 |   |
| 2026-06-29T06:00Z | ofp-int01 | edi-gateway | 8192 | 5071 | 6878 | 4135 | 0.81 | 53 |
| 2026-06-29T06:00Z | ofp-app01 | ofp-core | 12288 | 7392 | 10923 | 5500 | 1.41 |   |
| 2026-06-29T06:00Z | ofp-app02 | ofp-core | 12288 | 7313 | 10964 | 5459 | 1.48 |   |
| 2026-06-29T07:00Z | ofp-int01 | edi-gateway | 8192 | 5229 | 7094 | 4169 | 0.83 | 49 |
| 2026-06-29T07:00Z | ofp-app01 | ofp-core | 12288 | 7595 | 10451 | 5471 | 1.41 |   |
| 2026-06-29T07:00Z | ofp-app02 | ofp-core | 12288 | 7175 | 10482 | 5428 | 1.30 |   |
| 2026-06-29T08:00Z | ofp-int01 | edi-gateway | 8192 | 4743 | 7359 | 4183 | 0.90 | 101 |
| 2026-06-29T08:00Z | ofp-app01 | ofp-core | 12288 | 7575 | 10950 | 5493 | 1.39 |   |
| 2026-06-29T08:00Z | ofp-app02 | ofp-core | 12288 | 7970 | 10985 | 5663 | 1.59 |   |
| 2026-06-29T09:00Z | ofp-int01 | edi-gateway | 8192 | 4897 | 6716 | 4162 | 1.04 | 101 |
| 2026-06-29T09:00Z | ofp-app01 | ofp-core | 12288 | 8620 | 10310 | 6289 | 2.03 |   |
| 2026-06-29T09:00Z | ofp-app02 | ofp-core | 12288 | 8677 | 10952 | 6319 | 2.10 |   |
| 2026-06-29T10:00Z | ofp-int01 | edi-gateway | 8192 | 5250 | 6736 | 4203 | 0.88 | 215 |
| 2026-06-29T10:00Z | ofp-app01 | ofp-core | 12288 | 9045 | 10822 | 6602 | 2.42 |   |
| 2026-06-29T10:00Z | ofp-app02 | ofp-core | 12288 | 8714 | 10829 | 6537 | 2.02 |   |
| 2026-06-29T11:00Z | ofp-int01 | edi-gateway | 8192 | 5120 | 7355 | 4177 | 0.94 | 206 |
| 2026-06-29T11:00Z | ofp-app01 | ofp-core | 12288 | 9211 | 10863 | 6694 | 2.35 |   |
| 2026-06-29T11:00Z | ofp-app02 | ofp-core | 12288 | 9617 | 10968 | 6659 | 2.18 |   |
| 2026-06-29T12:00Z | ofp-int01 | edi-gateway | 8192 | 4721 | 7057 | 4208 | 0.89 | 318 |
| 2026-06-29T12:00Z | ofp-app01 | ofp-core | 12288 | 8750 | 10648 | 6601 | 2.22 |   |
| 2026-06-29T12:00Z | ofp-app02 | ofp-core | 12288 | 8574 | 10693 | 6557 | 2.38 |   |
| 2026-06-29T13:00Z | ofp-int01 | edi-gateway | 8192 | 4743 | 7131 | 4187 | 0.80 | 316 |
| 2026-06-29T13:00Z | ofp-app01 | ofp-core | 12288 | 8790 | 10465 | 6611 | 2.08 |   |
| 2026-06-29T13:00Z | ofp-app02 | ofp-core | 12288 | 9208 | 10572 | 6611 | 2.34 |   |
| 2026-06-29T14:00Z | ofp-int01 | edi-gateway | 8192 | 5331 | 7266 | 4239 | 1.04 | 406 |
| 2026-06-29T14:00Z | ofp-app01 | ofp-core | 12288 | 8078 | 10710 | 6417 | 2.06 |   |
| 2026-06-29T14:00Z | ofp-app02 | ofp-core | 12288 | 8671 | 10595 | 6586 | 2.06 |   |
| 2026-06-29T15:00Z | ofp-int01 | edi-gateway | 8192 | 4707 | 7426 | 4184 | 1.05 | 491 |
| 2026-06-29T15:00Z | ofp-app01 | ofp-core | 12288 | 8882 | 10599 | 6430 | 2.01 |   |
| 2026-06-29T15:00Z | ofp-app02 | ofp-core | 12288 | 8581 | 10468 | 6600 | 1.97 |   |
| 2026-06-29T16:00Z | ofp-int01 | edi-gateway | 8192 | 4849 | 6821 | 4224 | 1.03 | 518 |
| 2026-06-29T16:00Z | ofp-app01 | ofp-core | 12288 | 8487 | 10747 | 6190 | 1.88 |   |
| 2026-06-29T16:00Z | ofp-app02 | ofp-core | 12288 | 8483 | 10873 | 6157 | 1.94 |   |
| 2026-06-29T17:00Z | ofp-int01 | edi-gateway | 8192 | 5269 | 7402 | 4239 | 0.97 | 610 |
| 2026-06-29T17:00Z | ofp-app01 | ofp-core | 12288 | 8009 | 10943 | 6128 | 2.03 |   |
| 2026-06-29T17:00Z | ofp-app02 | ofp-core | 12288 | 8424 | 10587 | 6086 | 1.85 |   |
| 2026-06-29T18:00Z | ofp-int01 | edi-gateway | 8192 | 5296 | 7022 | 4208 | 1.01 | 792 |
| 2026-06-29T18:00Z | ofp-app01 | ofp-core | 12288 | 8222 | 10323 | 5801 | 1.69 |   |
| 2026-06-29T18:00Z | ofp-app02 | ofp-core | 12288 | 8526 | 10500 | 5892 | 1.62 |   |
| 2026-06-29T19:00Z | ofp-int01 | edi-gateway | 8192 | 4830 | 6675 | 4218 | 0.81 | 963 |
| 2026-06-29T19:00Z | ofp-app01 | ofp-core | 12288 | 8061 | 10435 | 5861 | 1.79 |   |
| 2026-06-29T19:00Z | ofp-app02 | ofp-core | 12288 | 7960 | 10495 | 5771 | 1.78 |   |
| 2026-06-29T20:00Z | ofp-int01 | edi-gateway | 8192 | 4988 | 7402 | 4277 | 0.90 | 1049 |
| 2026-06-29T20:00Z | ofp-app01 | ofp-core | 12288 | 7967 | 10671 | 5813 | 1.69 |   |
| 2026-06-29T20:00Z | ofp-app02 | ofp-core | 12288 | 7747 | 10949 | 5788 | 1.69 |   |
| 2026-06-29T21:00Z | ofp-int01 | edi-gateway | 8192 | 4976 | 7324 | 4312 | 1.12 | 1075 |
| 2026-06-29T21:00Z | ofp-app01 | ofp-core | 12288 | 7775 | 10569 | 5722 | 1.76 |   |
| 2026-06-29T21:00Z | ofp-app02 | ofp-core | 12288 | 8112 | 10305 | 5757 | 1.58 |   |
| 2026-06-29T22:00Z | ofp-int01 | edi-gateway | 8192 | 4816 | 7055 | 4288 | 0.93 | 1054 |
| 2026-06-29T22:00Z | ofp-app01 | ofp-core | 12288 | 7905 | 10875 | 5655 | 1.52 |   |
| 2026-06-29T22:00Z | ofp-app02 | ofp-core | 12288 | 7450 | 10953 | 5827 | 1.59 |   |
| 2026-06-29T23:00Z | ofp-int01 | edi-gateway | 8192 | 5413 | 6639 | 4312 | 0.87 | 984 |
| 2026-06-29T23:00Z | ofp-app01 | ofp-core | 12288 | 8237 | 10826 | 5804 | 1.61 |   |

… (5,977 more rows in the original file)

## ofp-db01\_pg\_capture\_2026-09-20.txt

[Open the file](inputs/ofp-db01_pg_capture_2026-09-20.txt) · text, 6 KB

```
-- ofp-db01 weekly health capture, taken by P. Ivanova
-- host ofp-db01   started 2026-09-20 21:40:07 EDT   psql 14.12
postgres=# select version();
 PostgreSQL 14.12 on x86_64-redhat-linux-gnu, compiled by gcc (GCC) 8.5.0, 64-bit

postgres=# select pg_current_wal_lsn(), pg_is_in_recovery();
 pg_current_wal_lsn | pg_is_in_recovery
--------------------+-------------------
 2C1/4A91B3D8       | f                
(1 rows)

postgres=# select slot_name, slot_type, active, xmin, catalog_xmin, restart_lsn, wal_status, safe_wal_size from pg_replication_slots;
 slot_name | slot_type | active |    xmin    | catalog_xmin | restart_lsn  | wal_status | safe_wal_size
-----------+-----------+--------+------------+--------------+--------------+------------+---------------
 db02_lyn  | physical  | t      | 3187204339 |              | 2C1/4A9199A8 | reserved   |              
 dw_feed   | logical   | f      |            |   3187036240 | 2C1/323FC853 | reserved   |              
 rpt_db03  | physical  | f      | 3025673767 |              | 281/FDC8C397 | extended   |              
(3 rows)

postgres=# select application_name, client_addr, state, sync_state, replay_lag from pg_stat_replication;
 application_name | client_addr |   state   | sync_state |  replay_lag
------------------+-------------+-----------+------------+-------------
 ofp-db02         |  10.44.8.21 | streaming | async      | 00:00:00.31
(1 rows)

postgres=# select name, current_setting(name) from pg_settings where name in (...);
                 name                | current_setting
-------------------------------------+-----------------
 shared_buffers                      | 32GB           
 effective_cache_size                | 96GB           
 max_connections                     |             400
 wal_level                           | logical        
 max_wal_size                        | 16GB           
 wal_keep_size                       |               0
 max_slot_wal_keep_size              | -1             
 max_replication_slots               |              10
 autovacuum                          | on             
 autovacuum_max_workers              |               3
 autovacuum_freeze_max_age           |       200000000
 vacuum_freeze_min_age               |        50000000
 max_prepared_transactions           |               0
 idle_in_transaction_session_timeout | 15min          
 checkpoint_timeout                  | 15min          
 archive_mode                        | off            
(16 rows)

postgres=# \db+
    Name    |  Owner   |     Location     |   Size 
------------+----------+------------------+---------
 pg_default | postgres |                  | 1640 GB
 pg_global  | postgres |                  | 612 kB 
 ts_hist    | ofp      | /pgdata2/ts_hist | 541 GB 
(3 rows)

postgres=# select datname, age(datfrozenxid) from pg_database order by 2 desc;
  datname  |    age   
-----------+-----------
 ofp       | 317618213
 postgres  | 317618172
 template1 | 317618172
 template0 | 317618172
(4 rows)

postgres=# select relname, n_live_tup, n_dead_tup, last_autovacuum::timestamp(0), autovacuum_count, pg_size_pretty(pg_total_relation_size(relid)) from pg_stat_user_tables order by n_dead_tup desc limit 8;
     relname     | n_live_tup | n_dead_tup |   last_autovacuum   | autovacuum_count | pg_size_pretty
-----------------+------------+------------+---------------------+------------------+----------------
 stock_alloc     |    8114207 |   25753319 | 2026-09-20 21:31:44 |             9127 | 19 GB         
 order_line      |   71288310 |   12691174 | 2026-09-20 21:12:09 |             4406 | 88 GB         
 edi_inbound     |   20914418 |    1811093 | 2026-09-20 20:58:51 |             2204 | 31 GB         
 pick_task       |    6420118 |    1440217 | 2026-09-20 21:22:30 |             3870 | 9120 MB       
 item_master     |     412906 |      30112 | 2026-09-20 19:40:02 |              611 | 488 MB        
 order_history   | 1904118377 |          0 | 2026-09-19 03:12:50 |               38 | 371 GB        
 lot_trace       |  611209874 |          0 | 2026-09-19 04:02:17 |               29 | 104 GB        
 invoice_history |   88214021 |          0 | 2026-09-19 02:44:08 |               22 | 65 GB         
(8 rows)

postgres=# select pid, usename, state, now()-xact_start as xact_age, left(query,40) from pg_stat_activity where xact_start is not null order by xact_start limit 5;
   pid   | usename |        state        |   xact_age   |                   left                  
---------+---------+---------------------+--------------+------------------------------------------
 2291047 |         | active              | 00:08:21.114 | autovacuum: VACUUM ofp.stock_alloc      
 2291320 | ofp_app | active              | 00:00:00.207 | select a.alloc_id, a.slot_id from stock_
 2288116 | ofp_app | idle in transaction | 00:00:00.041 | update pick_task set state = $1 where ta
(3 rows)

$ tail -22 /pgdata/log/postgresql-Sun.log
2026-09-20 21:31:44.806 EDT [2290518] LOG:  automatic vacuum of table "ofp.public.stock_alloc": index scans: 0
	pages: 0 removed, 1841190 remain, 0 skipped due to pins, 22418 skipped frozen
	tuples: 0 removed, 33867526 remain, 25753319 are dead but not yet removable, oldest xmin: 3025673767
	buffer usage: 3660102 hits, 22180 misses, 41 dirtied
	system usage: CPU: user: 61.20 s, system: 7.94 s, elapsed: 503.18 s
2026-09-20 21:33:02.117 EDT [2100] LOG:  checkpoint starting: time
2026-09-20 21:38:30.662 EDT [2100] LOG:  checkpoint complete: wrote 21877 buffers (0.5%); 5 WAL file(s) added, 0 removed, 0 recycled; write=327.4 s, sync=0.3 s, total=328.5 s
-- end of capture 21:41:55
```

## order\_volume\_forecast.xlsx

[Open the file](inputs/order_volume_forecast.xlsx) · Excel workbook, 7 KB

**Sheet: Weekly lines**

| Order lines by week: actual and forecast, all distribution centers |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Demand Planning, S. Lawrence. Issue 4, September 19, 2026. Forecast approved at the September merchandising review. |   |   |   |   |   |   |
| Week start (Sun) | Week end (Sat) | 2025 actual lines (same retail week) | 2026 actual lines | 2026 forecast lines | Stores served | Note |
| 2026-06-28 | 2026-07-04 | 1376631 | 1429711 |   | 312 | Independence Day |
| 2026-07-05 | 2026-07-11 | 1189543 | 1208612 |   | 312 |   |
| 2026-07-12 | 2026-07-18 | 1164196 | 1234108 |   | 313 |   |
| 2026-07-19 | 2026-07-25 | 1187766 | 1240620 |   | 311 |   |
| 2026-07-26 | 2026-08-01 | 1176177 | 1231117 |   | 311 |   |
| 2026-08-02 | 2026-08-08 | 1167835 | 1240606 |   | 311 |   |
| 2026-08-09 | 2026-08-15 | 1200147 | 1264202 |   | 313 |   |
| 2026-08-16 | 2026-08-22 | 1223176 | 1253939 |   | 313 |   |
| 2026-08-23 | 2026-08-29 | 1205926 | 1256662 |   | 313 |   |
| 2026-08-30 | 2026-09-05 | 1246080 | 1324338 |   | 312 | Labor Day build |
| 2026-09-06 | 2026-09-12 | 1155616 | 1220428 |   | 311 |   |
| 2026-09-13 | 2026-09-19 | 1187034 | 1245904 |   | 313 |   |
| 2026-09-20 | 2026-09-26 | 1208609 |   | 1270000 | 315 |   |
| 2026-09-27 | 2026-10-03 | 1229739 |   | 1280000 | 315 |   |
| 2026-10-04 | 2026-10-10 | 1196063 |   | 1290000 | 315 |   |
| 2026-10-11 | 2026-10-17 | 1220249 |   | 1300000 | 315 |   |
| 2026-10-18 | 2026-10-24 | 1255727 |   | 1320000 | 315 |   |
| 2026-10-25 | 2026-10-31 | 1271201 |   | 1360000 | 315 |   |
| 2026-11-01 | 2026-11-07 | 1359734 |   | 1440000 | 315 |   |
| 2026-11-08 | 2026-11-14 | 1542071 |   | 1620000 | 315 |   |
| 2026-11-15 | 2026-11-21 | 1776185 |   | 1880000 | 315 | Week before Thanksgiving |
| 2026-11-22 | 2026-11-28 | 1291060 |   | 1360000 | 315 | Thanksgiving. No run on night of Wed Nov 25 |
| 2026-11-29 | 2026-12-05 | 1276819 |   | 1340000 | 315 |   |
| 2026-12-06 | 2026-12-12 | 1412671 |   | 1460000 | 315 |   |
| 2026-12-13 | 2026-12-19 | 1649718 |   | 1700000 | 315 | Holiday build |
| 2026-12-20 | 2026-12-26 | 1421807 |   | 1500000 | 315 | Christmas. No run on night of Thu Dec 24 |
| 2026-12-27 | 2027-01-02 | 1301230 |   | 1380000 | 315 |   |
| 2027-01-03 | 2027-01-09 | 1174304 |   | 1220000 | 315 |   |

**Sheet: Night mix**

| Share of weekly lines by night of the order run |   |
|---|---|
| 52-week average. Holds in peak weeks within a point either way. |   |
| In a week with a closed night, that week's lines are spread over the remaining nights in the same proportions. |   |
| Run night | Share of weekly lines |
| Sunday | 0.17 |
| Monday | 0.16 |
| Tuesday | 0.15 |
| Wednesday | 0.17 |
| Thursday | 0.2 |
| Friday | 0.15 |
| Saturday | 0 |

## platform\_operations\_handbook.docx

[Open the file](inputs/platform_operations_handbook.docx) · Word document, 136 KB

Mill Mountain Wholesale Grocers, Inc. \| Infrastructure and Platform Operations \| OPS-HB-014, revision 9, June 22, 2026  
Owner: Judy Jacobs, Director, Infrastructure and Platform Operations

#### 1. What the platform does

The fulfillment platform (OFP) takes store orders, allocates stock, plans the picking waves and drives the scanners and label printers in the Roanoke and Bristol distribution centers. It serves about 315 independent stores. The company has about 1,900 associates. Orders close at 22:00. The nightly run starts at 22:30 and must be complete by 04:30, when waves are released to the floor. First pick is at 05:00 and the first trucks leave at 07:15. There is no run on Saturday nights.

(picture)

#### 2. Hosts

| Host                 | Role                           | vCPU / RAM     | Notes                                                                                                                                    |
|----------------------|--------------------------------|----------------|------------------------------------------------------------------------------------------------------------------------------------------|
| ofp-lb01             | Load balancer                  | 2 / 8 GB       | Spreads sessions evenly over the two application servers                                                                                 |
| ofp-app01, ofp-app02 | Application servers (ofp-core) | 4 / 24 GB each | Active/active. Either one must be able to carry the floor if the other is lost. Java heap 12 GB                                          |
| ofp-int01            | EDI gateway (edi-gateway 7.4)  | 4 / 16 GB      | Single instance. Java heap 8 GB. Inbound and outbound documents pass through /var/spool/edi. If it stops, store and supplier orders stop |
| ofp-bat01            | Nightly run                    | 4 / 32 GB      | Import, allocate and extract run in parallel. The wave planner is one process, one thread                                                |
| ofp-db01             | PostgreSQL 14 primary          | 16 / 128 GB    | Data on /pgdata, transaction log on /pgwal                                                                                               |
| ofp-db02             | Standby, Lynchburg             | 16 / 128 GB    | Streaming, asynchronous. Manual promotion                                                                                                |
| ofp-db03             | Reporting replica              | 8 / 64 GB      | Streaming with hot_standby_feedback on. To be retired in third quarter 2026                                                              |
| ofp-rf01, ofp-prn01  | Scanner gateway, print server  | 2 / 8 GB each  |                                                                                                                                          |

The VMware cluster has four hosts and runs at about 38% of CPU and 61% of memory.

#### 3. The nightly run

| Step        | What it does                                                                       |
|-------------|------------------------------------------------------------------------------------|
| 10-IMPORT   | Loads and checks store orders                                                      |
| 20-ALLOCATE | Assigns stock to order lines. Reads and updates stock_alloc and order_line heavily |
| 30-WAVEPLAN | Compares open orders with one another to group them into waves and routes          |
| 40-EXTRACT  | Writes labels, voice files and load sheets to /staging                             |

/staging is cleared by STG_PURGE every Sunday at 05:10. EDI_SPOOL_PURGE removes documents older than seven days from /var/spool/edi at 04:50 each day.

#### 4. Storage

Roanoke array rke-san01 has two pools. Both are shared with other company systems.

| Pool      | Usable capacity | Provisioning | Used for                                     |
|-----------|-----------------|--------------|----------------------------------------------|
| RKE-POOL1 | 10,240 GB       | Thin         | OFP hosts, document images, VDI, finance SQL |
| RKE-POOL2 | 7,424 GB        | Thick        | Archive, templates, camera recorder, test    |

When a thin pool has no free space, the array rejects new writes on every LUN in it. The array sends its own capacity notice to the vendor mailbox at 97%. The array reports allocated space per LUN once a day, at 23:55.

The Linux guests use XFS without the discard mount option. The weekly fstrim timer was disabled on all guests in November 2024, after a stall under UNMAP on array firmware 6.1 (INC-24-1187). The array moved to firmware 6.4.2 in March 2026. The vendor lists that fault as corrected in 6.2. Additional disk is quoted at 8 to 10 weeks for delivery.

#### 5. Monitoring

The monitoring server polls every five minutes and times are stored in UTC. Five-minute samples are kept for 14 days. Older data is kept as one average per hour. Host metric exports are hourly in all cases: the maximum column is the highest five-minute sample in the hour. Filesystem, database and array figures are read once a day, at 23:55 local time. The job scheduler and the alert list use local time.

The server raises the alerts listed in the alert rules export. All alerts go to the on-call engineer as a page. Alerts are suppressed on a host while it is in an approved maintenance period.

##### On-call agreement

Under the on-call agreement of February 2025, the platform should produce no more than 10 pages a week, averaged over four weeks. Alerts that need no action the same day may be sent as a ticket, which does not count.

#### 6. Backup

| Item         | Setting                                                                                                          |
|--------------|------------------------------------------------------------------------------------------------------------------|
| Job          | BKP_OFPDB, file-level agent on ofp-db01 with PostgreSQL online backup mode                                       |
| Schedule     | Full: Sunday 12:00. Incremental: other days 20:15. Offsite copy to Lynchburg daily at 03:05, limited to 800 Mb/s |
| Selection    | /pgdata, /pgwal, /etc, /opt/ofp                                                                                  |
| Retention    | 35 days on site, 90 days at Lynchburg. Year-end copy kept seven years                                            |
| Restore test | Twice a year, January and July                                                                                   |

The job history reports the volume read by the job, before compression.

#### 7. Change control

Sunday windows run from 06:00 to 10:00. Work that interrupts or restarts a platform service must be done in a Sunday window. A year-end change freeze applies each year and is shown on the forward schedule. During the freeze only emergency changes are allowed, and monthly OS patching is suspended.

| Type      | Approval                                                                                                                                                                                                                         | Covers                                                                                                                                                                                                                        |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Standard  | Pre-approved. Owner may proceed the same day                                                                                                                                                                                     | Monitoring agent install, restart or roll-back. Monitoring rule edits. Backup selection changes and extra backup runs. Trace and log levels. Scheduler job hold and release. File cleanup by runbook. Certificate replacement |
| Normal    | Submit by 12:00 Thursday for the Change Advisory Board on Friday. Work with no interruption may start the following Monday, outside the nightly run. Work that needs a window goes to a window at least 10 days after submission | All other changes, including any change to database configuration or objects, storage, virtual machine size and service restarts                                                                                              |
| Emergency | CIO, the same day, in writing                                                                                                                                                                                                    | To prevent or end an outage or loss of data                                                                                                                                                                                   |

##### Planning times

| Task                                                             | Allow                             | Service interruption                                              |
|------------------------------------------------------------------|-----------------------------------|-------------------------------------------------------------------|
| Restart edi-gateway service                                      | 10 min                            | Yes. Partners resend automatically                                |
| Change VM vCPU or memory                                         | 15 min per VM                     | Yes, for that VM. None beyond the reboot if done with OS patching |
| Build a third application server and add it to the load balancer | 2 h 30 min                        | Yes, load balancer restart                                        |
| Full backup of ofp-db01                                          | About 6 h 45 min                  | No                                                                |
| pg_repack of stock_alloc and order_line                          | 1 h 15 min                        | No, but not during the nightly run or a backup                    |
| fstrim of a guest filesystem                                     | About 40 min per TB of free space | No, with raised disk latency                                      |
| Extend a thin LUN and filesystem                                 | 20 min                            | No                                                                |

#### 8. Certificates

| Certificate                   | Used by                            | Expires      | Renewal                                                                     |
|-------------------------------|------------------------------------|--------------|-----------------------------------------------------------------------------|
| \*.millmountainwholesale.com  | Load balancer, portal              | Jul 20, 2026 | Manual, public CA                                                           |
| as2.millmountainwholesale.com | edi-gateway signing and encryption | Nov 17, 2026 | Manual. Trading partners (about 190) need the new certificate 30 days ahead |
| ofp-rf01.mmwg.local           | Scanner gateway                    | Dec 29, 2026 | Automatic, internal CA, 30 days ahead                                       |
| vpn.millmountainwholesale.com | Remote access                      | Mar 3, 2027  | Manual, public CA                                                           |
| ldaps.mmwg.local              | Directory                          | Feb 2, 2027  | Automatic, internal CA                                                      |

#### 9. Contacts

| Name              | Responsibility                                   |
|-------------------|--------------------------------------------------|
| Judy Jacobs       | Director, Infrastructure and Platform Operations |
| Douglas Jones     | Chief Information Officer                        |
| Minh Ford         | Senior Systems Engineer, platform                |
| Priya Ivanova     | Database administration                          |
| Raul Scott        | Storage, virtualization and monitoring           |
| Mei Rodriguez     | EDI and integration                              |
| Graciela McDonald | Network                                          |
| Svetlana Lawrence | Demand Planning                                  |
| Jeffrey Hicks     | Vice President, Distribution Operations          |

## storage\_array\_luns\_daily.csv

[Open the file](inputs/storage_array_luns_daily.csv) · CSV table, 115 KB

| sample\_date | array | pool | lun | host | provisioned\_gb | allocated\_gb |
|---|---|---|---|---|---|---|
| 2026-06-29 | rke-san01 | RKE-POOL1 | L001\_db01\_os | ofp-db01 | 120 | 49.3 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L002\_db01\_pgdata | ofp-db01 | 2800 | 1989.6 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L003\_db01\_pgwal | ofp-db01 | 650 | 17.1 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L005\_app01\_os | ofp-app01 | 120 | 59.4 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L006\_app02\_os | ofp-app02 | 120 | 60.5 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L007\_bat01\_os | ofp-bat01 | 120 | 45.3 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L009\_int01\_os | ofp-int01 | 120 | 53.4 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L011\_prn01\_os | ofp-prn01 | 120 | 39.3 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L012\_rf01\_os | ofp-rf01 | 120 | 42.3 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L013\_lb01\_os | ofp-lb01 | 120 | 23.3 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L008\_bat01\_staging | ofp-bat01 | 500 | 465.3 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L010\_int01\_spool | ofp-int01 | 200 | 47.1 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L014\_db03\_os | ofp-db03 | 120 | 47.6 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L021\_fs01\_docimg | corp-fs01 | 4000 | 2819.9 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L022\_vdi\_profiles | corp-vdi | 1200 | 704.2 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L023\_fin01\_sql | corp-fin01 | 1600 | 1103.1 |
| 2026-06-29 | rke-san01 | RKE-POOL1 | L030\_snap\_reserve | array | 800 | 800.0 |
| 2026-06-29 | rke-san01 | RKE-POOL2 | L101\_exch\_arch | corp-ex01 | 2400 | 2400.0 |
| 2026-06-29 | rke-san01 | RKE-POOL2 | L102\_hv\_templates | vmware | 600 | 600.0 |
| 2026-06-29 | rke-san01 | RKE-POOL2 | L103\_cctv\_rke | corp-cctv | 2800 | 2800.0 |
| 2026-06-29 | rke-san01 | RKE-POOL2 | L104\_testdev | vmware | 1400 | 1400.0 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L001\_db01\_os | ofp-db01 | 120 | 49.4 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L002\_db01\_pgdata | ofp-db01 | 2800 | 1991.0 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L003\_db01\_pgwal | ofp-db01 | 650 | 17.1 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L005\_app01\_os | ofp-app01 | 120 | 59.5 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L006\_app02\_os | ofp-app02 | 120 | 60.5 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L007\_bat01\_os | ofp-bat01 | 120 | 45.4 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L009\_int01\_os | ofp-int01 | 120 | 53.4 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L011\_prn01\_os | ofp-prn01 | 120 | 39.4 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L012\_rf01\_os | ofp-rf01 | 120 | 42.4 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L013\_lb01\_os | ofp-lb01 | 120 | 23.3 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L008\_bat01\_staging | ofp-bat01 | 500 | 465.3 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L010\_int01\_spool | ofp-int01 | 200 | 47.1 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L014\_db03\_os | ofp-db03 | 120 | 47.6 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L021\_fs01\_docimg | corp-fs01 | 4000 | 2823.0 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L022\_vdi\_profiles | corp-vdi | 1200 | 704.4 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L023\_fin01\_sql | corp-fin01 | 1600 | 1104.4 |
| 2026-06-30 | rke-san01 | RKE-POOL1 | L030\_snap\_reserve | array | 800 | 800.0 |
| 2026-06-30 | rke-san01 | RKE-POOL2 | L101\_exch\_arch | corp-ex01 | 2400 | 2400.0 |
| 2026-06-30 | rke-san01 | RKE-POOL2 | L102\_hv\_templates | vmware | 600 | 600.0 |
| 2026-06-30 | rke-san01 | RKE-POOL2 | L103\_cctv\_rke | corp-cctv | 2800 | 2800.0 |
| 2026-06-30 | rke-san01 | RKE-POOL2 | L104\_testdev | vmware | 1400 | 1400.0 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L001\_db01\_os | ofp-db01 | 120 | 49.5 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L002\_db01\_pgdata | ofp-db01 | 2800 | 1993.2 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L003\_db01\_pgwal | ofp-db01 | 650 | 17.1 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L005\_app01\_os | ofp-app01 | 120 | 59.5 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L006\_app02\_os | ofp-app02 | 120 | 60.5 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L007\_bat01\_os | ofp-bat01 | 120 | 45.4 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L009\_int01\_os | ofp-int01 | 120 | 53.4 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L011\_prn01\_os | ofp-prn01 | 120 | 39.4 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L012\_rf01\_os | ofp-rf01 | 120 | 42.4 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L013\_lb01\_os | ofp-lb01 | 120 | 23.3 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L008\_bat01\_staging | ofp-bat01 | 500 | 465.3 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L010\_int01\_spool | ofp-int01 | 200 | 47.1 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L014\_db03\_os | ofp-db03 | 120 | 47.6 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L021\_fs01\_docimg | corp-fs01 | 4000 | 2825.2 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L022\_vdi\_profiles | corp-vdi | 1200 | 706.0 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L023\_fin01\_sql | corp-fin01 | 1600 | 1106.5 |
| 2026-07-01 | rke-san01 | RKE-POOL1 | L030\_snap\_reserve | array | 800 | 800.0 |

… (1,711 more rows in the original file)

## wan\_utilisation.csv

[Open the file](inputs/wan_utilisation.csv) · CSV table, 206 KB

| ts\_utc | interval\_s | rke\_lyn\_1g\_util\_pct | rke\_bristol\_200m\_util\_pct | rke\_inet\_500m\_util\_pct |
|---|---|---|---|---|
| 2026-06-29T04:00Z | 3600 | 8.2 | 11.2 | 13.8 |
| 2026-06-29T05:00Z | 3600 | 8.4 | 12.0 | 14.0 |
| 2026-06-29T06:00Z | 3600 | 8.6 | 11.7 | 14.4 |
| 2026-06-29T07:00Z | 3600 | 39.2 | 12.7 | 15.0 |
| 2026-06-29T08:00Z | 3600 | 9.9 | 16.0 | 18.5 |
| 2026-06-29T09:00Z | 3600 | 15.5 | 31.8 | 32.5 |
| 2026-06-29T10:00Z | 3600 | 18.4 | 38.6 | 37.1 |
| 2026-06-29T11:00Z | 3600 | 19.0 | 40.9 | 38.8 |
| 2026-06-29T12:00Z | 3600 | 18.6 | 40.1 | 38.8 |
| 2026-06-29T13:00Z | 3600 | 19.3 | 39.1 | 37.4 |
| 2026-06-29T14:00Z | 3600 | 18.3 | 38.1 | 35.9 |
| 2026-06-29T15:00Z | 3600 | 16.9 | 35.3 | 33.7 |
| 2026-06-29T16:00Z | 3600 | 16.1 | 32.3 | 32.0 |
| 2026-06-29T17:00Z | 3600 | 14.7 | 28.8 | 28.4 |
| 2026-06-29T18:00Z | 3600 | 13.0 | 24.3 | 25.3 |
| 2026-06-29T19:00Z | 3600 | 12.3 | 22.5 | 23.3 |
| 2026-06-29T20:00Z | 3600 | 11.1 | 20.3 | 22.2 |
| 2026-06-29T21:00Z | 3600 | 11.5 | 20.2 | 22.0 |
| 2026-06-29T22:00Z | 3600 | 11.8 | 19.7 | 21.6 |
| 2026-06-29T23:00Z | 3600 | 11.8 | 21.7 | 22.6 |
| 2026-06-30T00:00Z | 3600 | 12.4 | 23.0 | 23.3 |
| 2026-06-30T01:00Z | 3600 | 13.1 | 24.5 | 25.3 |
| 2026-06-30T02:00Z | 3600 | 11.0 | 19.6 | 21.0 |
| 2026-06-30T03:00Z | 3600 | 9.0 | 12.6 | 14.8 |
| 2026-06-30T04:00Z | 3600 | 8.5 | 11.0 | 14.7 |
| 2026-06-30T05:00Z | 3600 | 8.6 | 11.4 | 13.7 |
| 2026-06-30T06:00Z | 3600 | 8.4 | 13.0 | 15.0 |
| 2026-06-30T07:00Z | 3600 | 39.0 | 12.1 | 16.2 |
| 2026-06-30T08:00Z | 3600 | 10.0 | 16.1 | 17.9 |
| 2026-06-30T09:00Z | 3600 | 15.6 | 31.4 | 31.1 |
| 2026-06-30T10:00Z | 3600 | 18.0 | 37.3 | 36.5 |
| 2026-06-30T11:00Z | 3600 | 19.1 | 40.9 | 39.0 |
| 2026-06-30T12:00Z | 3600 | 19.1 | 39.0 | 37.4 |
| 2026-06-30T13:00Z | 3600 | 18.4 | 38.4 | 37.4 |
| 2026-06-30T14:00Z | 3600 | 17.5 | 37.2 | 35.8 |
| 2026-06-30T15:00Z | 3600 | 16.8 | 34.9 | 34.5 |
| 2026-06-30T16:00Z | 3600 | 16.4 | 31.4 | 31.6 |
| 2026-06-30T17:00Z | 3600 | 14.5 | 28.0 | 28.3 |
| 2026-06-30T18:00Z | 3600 | 13.0 | 24.5 | 25.1 |
| 2026-06-30T19:00Z | 3600 | 12.4 | 21.9 | 22.3 |
| 2026-06-30T20:00Z | 3600 | 12.0 | 20.4 | 22.5 |
| 2026-06-30T21:00Z | 3600 | 11.3 | 19.5 | 21.2 |
| 2026-06-30T22:00Z | 3600 | 11.6 | 19.8 | 21.0 |
| 2026-06-30T23:00Z | 3600 | 11.1 | 21.0 | 21.9 |
| 2026-07-01T00:00Z | 3600 | 12.2 | 22.7 | 23.1 |
| 2026-07-01T01:00Z | 3600 | 12.4 | 24.0 | 24.6 |
| 2026-07-01T02:00Z | 3600 | 11.1 | 19.9 | 21.1 |
| 2026-07-01T03:00Z | 3600 | 9.2 | 14.0 | 16.2 |
| 2026-07-01T04:00Z | 3600 | 8.0 | 11.9 | 13.8 |
| 2026-07-01T05:00Z | 3600 | 8.1 | 11.6 | 14.1 |
| 2026-07-01T06:00Z | 3600 | 8.3 | 12.0 | 13.6 |
| 2026-07-01T07:00Z | 3600 | 39.0 | 12.3 | 14.4 |
| 2026-07-01T08:00Z | 3600 | 9.9 | 15.7 | 16.4 |
| 2026-07-01T09:00Z | 3600 | 15.2 | 29.0 | 29.1 |
| 2026-07-01T10:00Z | 3600 | 17.7 | 34.5 | 34.1 |
| 2026-07-01T11:00Z | 3600 | 17.7 | 37.2 | 36.6 |
| 2026-07-01T12:00Z | 3600 | 17.1 | 36.4 | 35.5 |
| 2026-07-01T13:00Z | 3600 | 17.3 | 35.7 | 33.7 |
| 2026-07-01T14:00Z | 3600 | 17.5 | 34.4 | 33.7 |

… (5,650 more rows in the original file)
