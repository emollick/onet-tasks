# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AEC\_servers\_and\_changes.xlsx

[Open the file](inputs/AEC_servers_and_changes.xlsx) · Excel workbook, 7 KB

**Sheet: Servers**

| Host | What it does | Where | vCPU | RAM GB | Disk (used / size) | OS | Main software | Java heap | Notes |
|---|---|---|---|---|---|---|---|---|---|
| aec-web01 | nginx, front door for member site, map, dispatch, IVR callbacks | San Manuel HQ, DMZ | 2 | 4 | 11 / 40 GB | Rocky 8.9 | nginx 1.24.0 |   |   |
| aec-app01 | LineWatch app, node 1 | San Manuel HQ | 8 | 24 | 19 / 80 GB | Rocky 8.9 | LineWatch 6.3.2, Java 17 | -Xms12g -Xmx12g |   |
| aec-app02 | LineWatch app, node 2 | San Manuel HQ | 8 | 24 | 18 / 80 GB | Rocky 8.9 | LineWatch 6.3.2, Java 17 | -Xms12g -Xmx12g | same as app01, both live |
| aec-ing01 | AMI ingest + RabbitMQ | San Manuel HQ | 4 | 8 | 22 / 60 GB | Rocky 8.9 | linewatch-ingest 6.3.2, RabbitMQ 3.12.12 | -Xmx3g | head-end (the meter vendor box) pushes into the queue here |
| aec-db01 | PostgreSQL primary | San Manuel HQ | 12 | 64 | 241 / 600 GB on the SAN | Rocky 8.9 | PostgreSQL 15.6 |   | Raymond Ray looks after this one |
| aec-db02 | PostgreSQL standby | Oracle, backup control room | 12 | 64 | 238 / 600 GB local array | Rocky 8.9 | PostgreSQL 15.6 |   | nobody logs in here, no apps pointed at it. For if HQ burns down |
| aec-mon01 | Grafana, Prometheus, log tool | San Manuel HQ | 4 | 16 | 210 / 500 GB | Rocky 8.9 | Grafana 10.2 |   | where the July exports came from. Graphs set to Arizona time |
| aec-cis01 | Billing / CIS | hosted by billing vendor |   |   |   |   |   | nightly member file only, 3:15 am |   |

**Sheet: Changes**

| Date | System | What | Who |
|---|---|---|---|
| 2025-05-12 | LineWatch | Upgraded to 6.3.2 (app01, app02, ing01) | Pantano / K. Burns |
| 2025-06-02 | db01, db02 | db02 moved from HQ rack to Oracle. Replication re-done so a lost site cannot lose outage records (audit finding 24-07). Stats reset after | R. Ray |
| 2025-07-14 | - | STORM. 69 kV tap out 17:41, see rollout workbook second tab | - |
| 2025-09-09 | web01 | New certificate | K. Burns |
| 2025-11-18 | AMI | Crew back on meter change-outs after summer break | G. Scott |
| 2026-01-22 | db01 | Tuning: work\_mem 16 to 24 MB, max\_wal\_size 4 to 8 GB, effective\_cache\_size 32 to 44 GB, shared\_buffers 8 to 16 GB. ALTER SYSTEM + reload | R. Ray |
| 2026-02-24 | web01 | Scanner finding closed, TLS 1.1 off | K. Burns |
| 2026-04-18 | all | PLANNED Saturday 5 am: OS patches, reboot everything, LineWatch 6.4.0 | Pantano / K. Burns / R. Ray |
| 2026-06-26 | AMI | PLANNED last meters in | G. Scott |

## AMI\_rollout\_and\_July\_storm.xlsx

[Open the file](inputs/AMI_rollout_and_July_storm.xlsx) · Excel workbook, 7 KB

**Sheet: Rollout**

| Aravaipa Electric Cooperative - AMI meter change-out by substation |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Updated 3/6/26 GS |   |   |   |   |   |   |   |
| Sub | Name | Services (meters total) | Opted out, keep old meter | AMI in service 7/1/25 | AMI in service 3/1/26 | AMI planned in service 6/30/26 | Crew note |
| SMN | San Manuel | 8940 | 44 | 8705 | 8861 | 8896 | gate codes for the mine housing, see Keith |
| MAM | Mammoth | 5120 | 27 | 4610 | 5012 | 5093 |   |
| ORJ | Oracle Junction | 11420 | 58 | 7780 | 8190 | 11362 |   |
| DUD | Dudleyville | 3460 | 19 | 1412 | 2207 | 3441 |   |
| WKN | Winkelman | 4015 | 22 | 702 | 1986 | 3993 |   |
| RED | Redington | 1790 | 14 | 236 | 612 | 1776 | road washed out in Jan |
| CAS | Cascabel | 2475 | 16 | 318 | 318 | 2459 | starts 4/6 |
| KLO | Klondyke | 1160 | 12 | 0 | 0 | 1148 | single phase, long drives, doing this one last |
| SPD | San Pedro | 2800 | 15 | 849 | 2204 | 2785 |   |
|   | Total | 41180 | 227 | 24612 | 29390 | 40953 |   |

**Sheet: 7-14-25 storm**

| Storm recap for the board packet, 14 July 2025 (times are Arizona) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sub | Name | Members out, peak | of which had AMI meters | First out | Mostly back | What happened |
| SMN | San Manuel | 4291 | 4178 | 17:45 | 18:38 | feeders 2 and 4, poles down by the school |
| MAM | Mammoth | 1792 | 1614 | 17:45 | 18:31 | feeder 1 recloser, then lockout |
| ORJ | Oracle Junction | 343 | 233 | 17:52 | 18:22 | one lateral |
| DUD | Dudleyville | 3356 | 1370 | 17:41 | 19:04 | same tap |
| WKN | Winkelman | 3854 | 674 | 17:41 | 19:09 | 69 kV tap from Kearny line locked out |
| RED | Redington | 1575 | 208 | 17:54 | 19:21 | tree on the line, same tie |
| CAS | Cascabel | 2252 | 289 | 17:53 | 19:24 | tree on the line |
| KLO | Klondyke | 1021 | 0 | 17:41 | 19:12 | same tap. No AMI out there so this all came from phone calls |
| SPD | San Pedro | 56 | 17 | 17:52 | 18:20 | one lateral |
|   | Total | 18540 | 8583 |   |   |   |
| Dispatch had 14 consoles up all evening, 22 trucks out. Janice says the board ran 3 to 4 minutes behind around ten to six and two crews got sent to the wrong lateral. |   |   |   |   |   |   |

## Lab\_sheet\_mesquite\_palo.docx

[Open the file](inputs/Lab_sheet_mesquite_palo.docx) · Word document, 38 KB

#### Lab sheet: mesquite and palo

Pantano Grid Systems, back room rack. Kept by Tyler Le (tyler.le@pantanogridsystems.com). Last touched 6 March 2026.

##### The two boxes

|              | **mesquite**                                       | **palo**                                                                   |
|--------------|----------------------------------------------------|----------------------------------------------------------------------------|
| For          | the system being tested                            | whatever pushes load at it, and anything pretending to be an outside party |
| CPU          | AMD EPYC 7443P, 24 cores, SMT off, so 24 CPUs      | Intel i7-9700, 8 cores                                                     |
| RAM          | 128 GB                                             | 32 GB                                                                      |
| Disk         | 1.92 TB NVMe, LVM group vg_lab, 410 GB unallocated | 500 GB SATA SSD, 380 GB free                                               |
| OS           | Debian 12, stock 6.1 kernel, cgroup v2             | Debian 12, same                                                            |
| Docker       | Engine 26.1, Compose v2.27                         | same                                                                       |
| Address      | 10.20.4.11                                         | 10.20.4.12                                                                 |
| Between them | 10 GbE, one switch, 0.1 ms                         |                                                                            |

You have sudo on both. Both can get out to the internet through the office firewall. Docker data lives on its own volume, not in the 410 GB.

##### Who is on what

| **Box**  | **Who**        | **What**                                    | **Until**            |
|----------|----------------|---------------------------------------------|----------------------|
| mesquite | Priya Castillo | Pima Bend soak test: CPUs 0-7, 40 GB RAM    | 24 April             |
| mesquite | Aravaipa job   | the rest, less 8 GB RAM for the host itself | 30 March to 10 April |
| palo     | Aravaipa job   | all of it                                   | 30 March to 10 April |

##### Images already in the lab registry (registry.lab.pantanogridsystems.com)

| **Image**                        | **Tags**                                | **Notes**                                                                                                                                                                                                                  |
|----------------------------------|-----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| pantano/linewatch-app            | 6.2.9, 6.3.2, 6.4.0-rc3                 | Reads /etc/linewatch/application.yml. Env: JAVA_OPTS, LW_NODE. Port 8080, GET /healthz. Non-root, uid 1001. 6.4.0 migrates the schema on first start, 6.3.2 expects it there. Accepts any URL in the config, http or https |
| pantano/linewatch-ingest         | 6.2.9, 6.3.2, 6.4.0-rc3                 | Reads /etc/linewatch/ingest.yml. Env: JAVA_OPTS. Port 8081, GET /healthz. Does not create the exchange or the queue. Keep app and ingest on the same version                                                               |
| postgres                         | 15.6-bookworm, 15-alpine, 16.2-bookworm | stock                                                                                                                                                                                                                      |
| rabbitmq                         | 3.12.12-management, 3.13-management     | stock                                                                                                                                                                                                                      |
| nginx                            | 1.24.0, 1.25-alpine                     | stock, with the realip module                                                                                                                                                                                              |
| grafana/k6                       | 0.49.0                                  | stock, no extensions                                                                                                                                                                                                       |
| lab/python                       | 3.11                                    | python:3.11-slim plus numpy, pandas, psycopg2, pika, aiohttp, pyyaml                                                                                                                                                       |
| lab/nettools                     | 1.4                                     | iproute2, iperf3, ping, tcpdump, curl                                                                                                                                                                                      |
| prom/prometheus, grafana/grafana | 2.51, 10.4                              | if you want graphs. postgres_exporter 0.15 is there too                                                                                                                                                                    |

##### How I like a package handed over

- One folder, zipped. Compose files plus whatever they mount. Pin the tags.

- One script to bring it up on each box, one to tear it down. It should come up on a box that has never seen it.

- No customer passwords, keys or member data in the folder. Make the data.

- A README I can follow without ringing you. If you could not try something before handing it over, say which bits.

- Stay inside your CPUs and memory. Priya will notice.

##### Box numbers

Taken on mesquite in January with nothing else running. Raymond Ray at Aravaipa ran the same two on his side.

**mesquite: 7z b -mmt1**

Compressing \| Decompressing  
Dict Speed Usage R/U Rating \| Speed Usage R/U Rating  
KiB/s % MIPS MIPS \| KiB/s % MIPS MIPS  
...  
Avr: 100 5301 5301 \| 100 5543 5543  
Tot: 100 5422 5422

**mesquite: 7z b -mmt12**

Compressing \| Decompressing  
Dict Speed Usage R/U Rating \| Speed Usage R/U Rating  
KiB/s % MIPS MIPS \| KiB/s % MIPS MIPS  
...  
Avr: 1190 5187 61730 \| 1190 5454 64910  
Tot: 1190 5321 63320

**mesquite: pg_test_fsync, scratch volume in vg_lab**

5 seconds per test  
O_DIRECT supported on this platform for open_datasync and open_sync.  
  
Compare file sync methods using one 8kB write:  
(in wal_sync_method preference order, except fdatasync is Linux's default)  
open_datasync 20408.163 ops/sec 49 usecs/op  
fdatasync 22727.273 ops/sec 44 usecs/op  
fsync 17241.379 ops/sec 58 usecs/op  
fsync_writethrough n/a  
open_sync 19230.769 ops/sec 52 usecs/op  
  
Non-sync'ed 8kB writes:  
write 454545.455 ops/sec 2 usecs/op

## ami\_queue\_2025-07-14\_10s.csv

[Open the file](inputs/ami_queue_2025-07-14_10s.csv) · CSV table, 45 KB

| # Grafana export  panel: RabbitMQ / ami.events.ingest   tz: America/Phoenix   bucket: 10s (counts per bucket; messages\_ready = value at end of bucket) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time\_local | pub\_sub.SMN | pub\_sub.MAM | pub\_sub.ORJ | pub\_sub.DUD | pub\_sub.WKN | pub\_sub.RED | pub\_sub.CAS | pub\_sub.KLO | pub\_sub.SPD | publish\_total | ack\_total | messages\_ready | consumers |
| 2025-07-14 17:00:00 | 3 | 4 | 6 | 3 | 1 | 1 | 0 | 0 | 1 | 19 | 19 | 0 | 4 |
| 2025-07-14 17:00:10 | 2 | 1 | 4 | 1 | 0 | 0 | 0 | 0 | 2 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:00:20 | 2 | 3 | 5 | 0 | 0 | 0 | 1 | 0 | 0 | 11 | 11 | 0 | 4 |
| 2025-07-14 17:00:30 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 5 | 0 | 4 |
| 2025-07-14 17:00:40 | 7 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 13 | 0 | 4 |
| 2025-07-14 17:00:50 | 4 | 2 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 11 | 0 | 4 |
| 2025-07-14 17:01:00 | 2 | 8 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 15 | 15 | 0 | 4 |
| 2025-07-14 17:01:10 | 3 | 6 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 12 | 12 | 0 | 4 |
| 2025-07-14 17:01:20 | 5 | 2 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 12 | 12 | 0 | 4 |
| 2025-07-14 17:01:30 | 5 | 0 | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:01:40 | 5 | 1 | 8 | 1 | 0 | 0 | 0 | 0 | 1 | 16 | 16 | 0 | 4 |
| 2025-07-14 17:01:50 | 5 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:02:00 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 5 | 0 | 4 |
| 2025-07-14 17:02:10 | 5 | 4 | 7 | 1 | 1 | 0 | 0 | 0 | 1 | 19 | 19 | 0 | 4 |
| 2025-07-14 17:02:20 | 3 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 8 | 0 | 4 |
| 2025-07-14 17:02:30 | 6 | 1 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 13 | 0 | 4 |
| 2025-07-14 17:02:40 | 8 | 3 | 4 | 1 | 0 | 1 | 0 | 0 | 1 | 18 | 18 | 0 | 4 |
| 2025-07-14 17:02:50 | 4 | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 11 | 11 | 0 | 4 |
| 2025-07-14 17:03:00 | 4 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:03:10 | 3 | 3 | 6 | 2 | 0 | 0 | 1 | 0 | 0 | 15 | 15 | 0 | 4 |
| 2025-07-14 17:03:20 | 6 | 2 | 4 | 0 | 0 | 0 | 1 | 0 | 0 | 13 | 13 | 0 | 4 |
| 2025-07-14 17:03:30 | 9 | 1 | 3 | 1 | 0 | 0 | 0 | 0 | 1 | 15 | 15 | 0 | 4 |
| 2025-07-14 17:03:40 | 6 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 9 | 9 | 0 | 4 |
| 2025-07-14 17:03:50 | 4 | 0 | 4 | 1 | 1 | 0 | 1 | 0 | 0 | 11 | 11 | 0 | 4 |
| 2025-07-14 17:04:00 | 5 | 3 | 3 | 2 | 0 | 1 | 0 | 0 | 1 | 15 | 15 | 0 | 4 |
| 2025-07-14 17:04:10 | 8 | 5 | 7 | 1 | 1 | 0 | 0 | 0 | 3 | 25 | 25 | 0 | 4 |
| 2025-07-14 17:04:20 | 6 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:04:30 | 2 | 4 | 1 | 2 | 0 | 0 | 1 | 0 | 1 | 11 | 11 | 0 | 4 |
| 2025-07-14 17:04:40 | 3 | 2 | 4 | 1 | 0 | 1 | 1 | 0 | 0 | 12 | 12 | 0 | 4 |
| 2025-07-14 17:04:50 | 4 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 9 | 0 | 4 |
| 2025-07-14 17:05:00 | 1 | 1 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 8 | 0 | 4 |
| 2025-07-14 17:05:10 | 5 | 2 | 3 | 0 | 1 | 1 | 0 | 0 | 0 | 12 | 12 | 0 | 4 |
| 2025-07-14 17:05:20 | 3 | 2 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 11 | 11 | 0 | 4 |
| 2025-07-14 17:05:30 | 4 | 1 | 6 | 0 | 2 | 1 | 0 | 0 | 0 | 14 | 14 | 0 | 4 |
| 2025-07-14 17:05:40 | 3 | 1 | 8 | 2 | 0 | 0 | 0 | 0 | 0 | 14 | 14 | 0 | 4 |
| 2025-07-14 17:05:50 | 2 | 3 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:06:00 | 5 | 2 | 5 | 0 | 1 | 0 | 0 | 0 | 0 | 13 | 13 | 0 | 4 |
| 2025-07-14 17:06:10 | 3 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:06:20 | 4 | 2 | 4 | 0 | 0 | 1 | 1 | 0 | 0 | 12 | 12 | 0 | 4 |
| 2025-07-14 17:06:30 | 6 | 3 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 16 | 0 | 4 |
| 2025-07-14 17:06:40 | 5 | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 12 | 12 | 0 | 4 |
| 2025-07-14 17:06:50 | 9 | 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 14 | 0 | 4 |
| 2025-07-14 17:07:00 | 1 | 2 | 5 | 1 | 0 | 0 | 1 | 0 | 0 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:07:10 | 4 | 0 | 6 | 0 | 1 | 0 | 0 | 0 | 0 | 11 | 11 | 0 | 4 |
| 2025-07-14 17:07:20 | 4 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 8 | 8 | 0 | 4 |
| 2025-07-14 17:07:30 | 5 | 2 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 13 | 13 | 0 | 4 |
| 2025-07-14 17:07:40 | 6 | 3 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 15 | 0 | 4 |
| 2025-07-14 17:07:50 | 1 | 2 | 4 | 0 | 0 | 0 | 0 | 0 | 1 | 8 | 8 | 0 | 4 |
| 2025-07-14 17:08:00 | 4 | 1 | 5 | 1 | 0 | 1 | 0 | 0 | 0 | 12 | 12 | 0 | 4 |
| 2025-07-14 17:08:10 | 1 | 5 | 4 | 1 | 2 | 0 | 0 | 0 | 1 | 14 | 14 | 0 | 4 |
| 2025-07-14 17:08:20 | 3 | 1 | 3 | 0 | 1 | 0 | 1 | 0 | 1 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:08:30 | 5 | 1 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 12 | 12 | 0 | 4 |
| 2025-07-14 17:08:40 | 5 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 11 | 0 | 4 |
| 2025-07-14 17:08:50 | 3 | 1 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 9 | 9 | 0 | 4 |
| 2025-07-14 17:09:00 | 6 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 10 | 0 | 4 |
| 2025-07-14 17:09:10 | 1 | 7 | 4 | 0 | 1 | 0 | 1 | 0 | 0 | 14 | 14 | 0 | 4 |
| 2025-07-14 17:09:20 | 3 | 4 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 13 | 13 | 0 | 4 |
| 2025-07-14 17:09:30 | 4 | 1 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 9 | 9 | 0 | 4 |

… (872 more rows in the original file)

## app\_web\_ingest\_config\_2026-03-04.txt

[Open the file](inputs/app_web_ingest_config_2026-03-04.txt) · text, 6 KB

```
==============================================================================
aec config pull   K. Burns   2026-03-04    web01, app01, ing01
(app02 is the same as app01 except LW_NODE=app02, I diffed them)
==============================================================================

------------------------------------------------------------------ aec-web01: /etc/nginx/nginx.conf
user nginx;
worker_processes 2;
events { worker_connections 4096; }

http {
    include       /etc/nginx/mime.types;
    sendfile      on;
    gzip          on;
    gzip_types    application/json text/css application/javascript;
    keepalive_timeout 65;
    server_tokens off;

    log_format lw '$remote_addr [$time_iso8601] "$request" $status $body_bytes_sent '
                  '$request_time $upstream_addr $upstream_response_time';
    access_log /var/log/nginx/lw_access.log lw;

    limit_req_zone  $binary_remote_addr zone=member:10m rate=5r/s;
    limit_conn_zone $binary_remote_addr zone=perip:10m;

    upstream linewatch {
        least_conn;
        server 10.60.8.11:8080 max_fails=3 fail_timeout=10s;
        server 10.60.8.12:8080 max_fails=3 fail_timeout=10s;
        keepalive 64;
    }

    server { listen 80; server_name outages.aravaipaelectric.coop; return 301 https://$host$request_uri; }

    server {
        listen 443 ssl http2;
        server_name outages.aravaipaelectric.coop;
        ssl_certificate     /etc/pki/tls/certs/outages.crt;
        ssl_certificate_key /etc/pki/tls/private/outages.key;
        ssl_protocols       TLSv1.2 TLSv1.3;

        proxy_http_version 1.1;
        proxy_set_header Connection "";
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $remote_addr;
        proxy_read_timeout 60s;

        location /portal/ {
            limit_req  zone=member burst=20 nodelay;
            limit_conn perip 12;
            proxy_pass http://linewatch;
        }
        location /api/map/ {
            limit_req  zone=member burst=20 nodelay;
            limit_conn perip 12;
            proxy_pass http://linewatch;
        }
        location /api/outage/ {
            limit_req  zone=member burst=20 nodelay;
            proxy_pass http://linewatch;
        }
        location /ivr/ {                      # call-center vendor, two addresses
            allow 198.51.100.40; allow 198.51.100.41; deny all;
            proxy_pass http://linewatch;
        }
        location /api/dispatch/ {
            allow 10.60.0.0/16; allow 10.61.0.0/16; deny all;
            proxy_pass http://linewatch;
        }
        location /api/crew/ {                 # trucks come in over the VPN
            allow 10.62.0.0/16; deny all;
            proxy_pass http://linewatch;
        }
    }
}

------------------------------------------------------------------ aec-app01: /etc/linewatch/application.yml
linewatch:
  site: aravaipa
  node: ${LW_NODE}
  timezone: America/Phoenix
server:
  port: 8080
  tomcat:
    threads: { max: 200, min-spare: 20 }
    accept-count: 100
spring:
  datasource:
    url: jdbc:postgresql://10.60.8.21:5432/linewatch?ApplicationName=lw_app&prepareThreshold=5
    username: lw_app
    password: "Saguaro-7714-Bloom"
    hikari:
      maximum-pool-size: 40
      minimum-idle: 10
      connection-timeout: 10000
map:
  cache-ttl-seconds: 20          # per node
  client-poll-seconds: 30        # what we tell the browsers
dispatch:
  board-refresh-seconds: 5       # not cached, dispatch wants it live
crew:
  position-seconds: 10
notify:
  enabled: true
  worker-threads: 24
  max-per-second: 40             # both nodes share a lock, so this is the total
  retry: { attempts: 4, backoff-seconds: 5 }
  gateway:
    base-url: https://api.copperlinetext.com/v2
    account: AEC-4471
    api-key: "clt_live_9fK2mWq7TzB41xNvR8sd"
    connect-timeout-ms: 2000
    read-timeout-ms: 10000
mail:
  host: smtp.aravaipaelectric.coop
  from: outages@aravaipaelectric.coop
heartbeat:
  url: https://status.pantanogridsystems.com/ping/aec-prod
  every-seconds: 60

------------------------------------------------------------------ aec-app01: /etc/sysconfig/linewatch
JAVA_OPTS="-Xms12g -Xmx12g -XX:+UseG1GC -XX:MaxGCPauseMillis=200 -Xlog:gc*:file=/var/log/linewatch/gc.log"
LW_NODE=app01

------------------------------------------------------------------ aec-ing01: /etc/linewatch/ingest.yml
ingest:
  amqp:
    uri: amqp://lw_ingest:Ocotillo-2290-Wash@127.0.0.1:5672/%2F
    exchange: ami.events          # topic, durable
    queue: ami.events.ingest      # durable, bound to sub.*
    consumers: 4
    prefetch: 50
  db:
    url: jdbc:postgresql://10.60.8.21:5432/linewatch?ApplicationName=lw_ingest
    username: lw_ingest
    password: "Ocotillo-2290-Wash"
    pool-size: 8
  transaction: per-message        # look up meter, insert ami_event, update meter_status, commit, then ack
  unknown-meter: ack-and-drop     # serials not in lw.meter
  predictor:
    interval-seconds: 10
  interval-load:
    cron: "0 0/15 * * * *"        # file from head-end, one row per AMI meter
    path: /var/spool/linewatch/interval

JAVA_OPTS="-Xms3g -Xmx3g -XX:+UseG1GC"

------------------------------------------------------------------ aec-ing01: rabbitmq
/etc/rabbitmq/rabbitmq.conf
    vm_memory_high_watermark.relative = 0.4
    disk_free_limit.absolute = 5GB
    collect_statistics_interval = 10000
classic queue, durable, messages published persistent. no TTL, no max-length.

one message off the queue, routing key sub.SMN :
    {"serial":"L3A0417720","type":"LAST_GASP","ts":"2025-07-15T00:45:22.418Z","volts":0.0,"rssi":-91,"seq":3}

------------------------------------------------------------------ sample request bodies (from the browser)
POST /api/outage/report   {"phone":"5205550142","comment":"whole street is dark"}
POST /ivr/report          {"from":"5205550142","menu":"1","callId":"b7e1-40c2"}
POST /api/crew/position   {"crewId":14,"lat":32.609812,"lon":-110.631207}
POST /portal/login        form: member_no, pin
text gateway, what we send:     POST /v2/messages  {"to":"+15205550142","body":"...","clientRef":"N88120344"}
text gateway, what comes back:  202 {"id":"...","status":"queued"}     or 429 {"error":"rate"}  with Retry-After: 5
end
```

## db01\_collect\_2026-03-03.txt

[Open the file](inputs/db01_collect_2026-03-03.txt) · text, 9 KB

```
collect.sh v0.4   aec-db01   run by rray   Tue Mar  3 17:38:07 UTC 2026
(root output, one after another. standby and ping bits at the bottom)

######## uname -r ; cat /etc/rocky-release ; nproc ; free -g
4.18.0-513.24.1.el8_9.x86_64
Rocky Linux release 8.9 (Green Obsidian)
12
              total        used        free      shared  buff/cache   available
Mem:             62           3           1           8          57          50
Swap:             3           0           3

######## lscpu | egrep 'Model name|Thread|MHz|Hypervisor'
Thread(s) per core:  1
Model name:          Intel(R) Xeon(R) Silver 4114 CPU @ 2.20GHz
CPU MHz:             2194.843
Hypervisor vendor:   VMware

######## timedatectl
               Local time: Tue 2026-03-03 17:38:08 UTC
           Universal time: Tue 2026-03-03 17:38:08 UTC
                 RTC time: Tue 2026-03-03 17:38:08
                Time zone: UTC (UTC, +0000)
System clock synchronized: yes
              NTP service: active

######## df -hT -x tmpfs
Filesystem                  Type      Size  Used Avail Use% Mounted on
/dev/mapper/rl-root         xfs        36G  9.1G   27G  26% /
/dev/mapper/vgdata-pgdata   xfs       600G  241G  359G  41% /var/lib/pgsql
     (pgdata is the MSA 2050 at HQ, iSCSI, 12 x 10k. pg_wal is on it too, not split out)

######## uptime ; systemctl show postgresql-15 -p ActiveEnterTimestamp
 17:38:11 up 273 days, 21:06,  2 users,  load average: 3.12, 3.04, 2.98
ActiveEnterTimestamp=Mon 2025-06-02 20:33:40 UTC

######## crontab -l -u postgres
# m h dom mon dow command
20 10 * * *   /var/lib/pgsql/bin/pgbackrest_diff.sh        # diff backup
0  12 * * 0   /var/lib/pgsql/bin/pgbackrest_full.sh        # sunday full
0  1  * * *   /opt/linewatch/bin/nightly_usage_rollup.sh   # feeder_usage_daily, last 35 days
15 10 * * *   /opt/linewatch/bin/cis_member_import.sh
5  11 1 * *   /opt/linewatch/bin/roll_interval_partitions.sh

######## cat /opt/linewatch/bin/nightly_usage_rollup.sh
#!/bin/bash
# Pantano Grid Systems. Estimates get revised late so re-do the trailing 35 days.
set -euo pipefail
psql -h localhost -U lw_reports -d linewatch -v ON_ERROR_STOP=1 <<'SQL'
INSERT INTO lw.feeder_usage_daily (feeder_id, usage_date, kwh_total, kw_peak, meters_reporting)
SELECT d.feeder_id, (r.read_ts AT TIME ZONE 'America/Phoenix')::date,
       sum(r.kwh), max(r.kwh) * 4, count(DISTINCT r.meter_id)
FROM   lw.interval_read r
JOIN   lw.meter m USING (meter_id)
JOIN   lw.service_point sp USING (service_id)
JOIN   lw.device d USING (device_id)
WHERE  r.read_ts >= date_trunc('day', now()) - interval '35 days'
GROUP  BY 1, 2
ON CONFLICT (feeder_id, usage_date) DO UPDATE
   SET kwh_total = excluded.kwh_total, kw_peak = excluded.kw_peak, meters_reporting = excluded.meters_reporting;
SQL

######## grep -v '^#' postgresql.conf   (line numbers are from the real file)
10:  listen_addresses = '*'
11:  port = 5432
12:  max_connections = 200
13:  superuser_reserved_connections = 5
14:  unix_socket_directories = '/var/run/postgresql, /tmp'
16:  password_encryption = scram-sha-256
26:  shared_buffers = 8GB
27:  dynamic_shared_memory_type = posix
28:  work_mem = 16MB
29:  maintenance_work_mem = 1GB
30:  effective_cache_size = 32GB
31:  shared_preload_libraries = 'pg_stat_statements'
33:  max_worker_processes = 12
34:  max_parallel_workers = 6
35:  max_parallel_workers_per_gather = 0
38:  wal_level = replica
39:  synchronous_commit = off                # 2023-10 migration, speeds up the load
42:  checkpoint_timeout = 15min
43:  max_wal_size = 4GB
44:  min_wal_size = 1GB
45:  checkpoint_completion_target = 0.9
52:  max_wal_senders = 6
53:  wal_keep_size = 4GB
54:  hot_standby = on
58:  logging_collector = on
59:  log_directory = 'log'
60:  log_min_duration_statement = 2000
61:  log_line_prefix = '%m [%p] %q%u@%d '
62:  log_timezone = 'Etc/UTC'
63:  timezone = 'Etc/UTC'
64:  idle_in_transaction_session_timeout = 10min
70:  autovacuum_vacuum_scale_factor = 0.05
71:  autovacuum_vacuum_cost_limit = 1000
72:  log_autovacuum_min_duration = 5s
80:  lc_messages = 'en_US.UTF-8'
81:  lc_monetary = 'en_US.UTF-8'
82:  lc_numeric = 'en_US.UTF-8'
83:  lc_time = 'en_US.UTF-8'
84:  datestyle = 'iso, mdy'
85:  default_text_search_config = 'pg_catalog.english'

######## cat postgresql.auto.conf
# Do not edit this file manually!
# It will be overwritten by the ALTER SYSTEM command.
shared_buffers = '16GB'
work_mem = '24MB'
max_wal_size = '8GB'
effective_cache_size = '44GB'
synchronous_commit = 'on'
synchronous_standby_names = 'FIRST 1 (aec_db02)'

######## \l+ linewatch   (trimmed)
   Name    | Owner | Encoding |   Collate   |    Ctype    |  Size
-----------+-------+----------+-------------+-------------+--------
 linewatch | lw    | UTF8     | en_US.UTF-8 | en_US.UTF-8 | 211 GB

pg_settings is in its own csv (taken from psql -U postgres -d postgres). Table and statement stats are in the xlsx.

######## pg_test_fsync -f /var/lib/pgsql/15/data/pg_wal/t.out      (ran at 5 am so it would not bother anyone)
5 seconds per test
O_DIRECT supported on this platform for open_datasync and open_sync.

Compare file sync methods using one 8kB write:
(in wal_sync_method preference order, except fdatasync is Linux's default)
        open_datasync                      215.936 ops/sec     4631 usecs/op
        fdatasync                          218.055 ops/sec     4586 usecs/op
        fsync                              191.939 ops/sec     5210 usecs/op
        fsync_writethrough                                     n/a
        open_sync                          212.675 ops/sec     4702 usecs/op

Non-sync'ed 8kB writes:
        write                           243902.439 ops/sec        4 usecs/op

######## 7z b -mmt1
                       Compressing  |                  Decompressing
Dict     Speed Usage    R/U Rating  |      Speed Usage    R/U Rating
         KiB/s     %   MIPS   MIPS  |      KiB/s     %   MIPS   MIPS
...
Avr:              100   2848   2848  |              100   2964   2964
Tot:              100   2906   2906

######## 7z b -mmt12
                       Compressing  |                  Decompressing
Dict     Speed Usage    R/U Rating  |      Speed Usage    R/U Rating
         KiB/s     %   MIPS   MIPS  |      KiB/s     %   MIPS   MIPS
...
Avr:             1190   2774  33020  |             1190   2921  34760
Tot:             1190   2847  33890

######## ping -c 20 aec-db02
PING aec-db02 (10.61.8.21) 56(84) bytes of data.
64 bytes from aec-db02 (10.61.8.21): icmp_seq=1 ttl=61 time=23.3 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=2 ttl=61 time=23.0 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=3 ttl=61 time=23.6 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=4 ttl=61 time=23.9 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=5 ttl=61 time=24.3 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=6 ttl=61 time=23.8 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=7 ttl=61 time=23.4 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=8 ttl=61 time=23.3 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=9 ttl=61 time=24.1 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=10 ttl=61 time=24.6 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=11 ttl=61 time=23.9 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=12 ttl=61 time=23.0 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=13 ttl=61 time=23.2 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=14 ttl=61 time=24.6 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=15 ttl=61 time=23.8 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=16 ttl=61 time=22.8 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=17 ttl=61 time=23.7 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=18 ttl=61 time=23.1 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=19 ttl=61 time=23.4 ms
64 bytes from aec-db02 (10.61.8.21): icmp_seq=20 ttl=61 time=23.2 ms

--- aec-db02 ping statistics ---
20 packets transmitted, 20 received, 0% packet loss, time 19028ms
rtt min/avg/max/mdev = 22.800/23.600/24.600/0.510 ms
     (it is 31 miles but the carrier hauls it through Phoenix. Keith has a ticket in)

######## ping -c 20 -q aec-app01
20 packets transmitted, 20 received, 0% packet loss, time 19451ms
rtt min/avg/max/mdev = 0.162/0.204/0.311/0.031 ms

######## ssh aec-db02 pg_test_fsync -f /var/lib/pgsql/15/data/pg_wal/t.out
5 seconds per test
O_DIRECT supported on this platform for open_datasync and open_sync.

Compare file sync methods using one 8kB write:
(in wal_sync_method preference order, except fdatasync is Linux's default)
        open_datasync                      193.573 ops/sec     5166 usecs/op
        fdatasync                          196.002 ops/sec     5102 usecs/op
        fsync                              174.429 ops/sec     5733 usecs/op
        fsync_writethrough                                     n/a
        open_sync                          190.840 ops/sec     5240 usecs/op

Non-sync'ed 8kB writes:
        write                           232558.140 ops/sec        4 usecs/op

######## ssh aec-db02 'grep primary_conninfo /var/lib/pgsql/15/data/postgresql.auto.conf'
primary_conninfo = 'host=10.60.8.21 port=5432 user=repl application_name=aec_db02 sslmode=prefer'

end of collect
```

## db01\_pg\_settings\_2026-03-03.csv

[Open the file](inputs/db01_pg_settings_2026-03-03.csv) · CSV table, 24 KB

| name | setting | unit | context | vartype | source | sourcefile | sourceline | boot\_val | reset\_val | pending\_restart |
|---|---|---|---|---|---|---|---|---|---|---|
| allow\_in\_place\_tablespaces | off |   | superuser | bool | default |   |   | off | off | f |
| allow\_system\_table\_mods | off |   | superuser | bool | default |   |   | off | off | f |
| archive\_cleanup\_command |   |   | sighup | string | default |   |   |   |   | f |
| archive\_command | (disabled) |   | sighup | string | default |   |   |   |   | f |
| archive\_library |   |   | sighup | string | default |   |   |   |   | f |
| archive\_mode | off |   | postmaster | enum | default |   |   | off | off | f |
| archive\_timeout | 0 | s | sighup | integer | default |   |   | 0 | 0 | f |
| array\_nulls | on |   | user | bool | default |   |   | on | on | f |
| authentication\_timeout | 60 | s | sighup | integer | default |   |   | 60 | 60 | f |
| autovacuum | on |   | sighup | bool | default |   |   | on | on | f |
| autovacuum\_analyze\_scale\_factor | 0.1 |   | sighup | real | default |   |   | 0.1 | 0.1 | f |
| autovacuum\_analyze\_threshold | 50 |   | sighup | integer | default |   |   | 50 | 50 | f |
| autovacuum\_freeze\_max\_age | 200000000 |   | postmaster | integer | default |   |   | 200000000 | 200000000 | f |
| autovacuum\_max\_workers | 3 |   | postmaster | integer | default |   |   | 3 | 3 | f |
| autovacuum\_multixact\_freeze\_max\_age | 400000000 |   | postmaster | integer | default |   |   | 400000000 | 400000000 | f |
| autovacuum\_naptime | 60 | s | sighup | integer | default |   |   | 60 | 60 | f |
| autovacuum\_vacuum\_cost\_delay | 2 | ms | sighup | real | default |   |   | 2 | 2 | f |
| autovacuum\_vacuum\_cost\_limit | 1000 |   | sighup | integer | configuration file | /var/lib/pgsql/15/data/postgresql.conf | 71 | -1 | 1000 | f |
| autovacuum\_vacuum\_insert\_scale\_factor | 0.2 |   | sighup | real | default |   |   | 0.2 | 0.2 | f |
| autovacuum\_vacuum\_insert\_threshold | 1000 |   | sighup | integer | default |   |   | 1000 | 1000 | f |
| autovacuum\_vacuum\_scale\_factor | 0.05 |   | sighup | real | configuration file | /var/lib/pgsql/15/data/postgresql.conf | 70 | 0.2 | 0.05 | f |
| autovacuum\_vacuum\_threshold | 50 |   | sighup | integer | default |   |   | 50 | 50 | f |
| autovacuum\_work\_mem | -1 | kB | sighup | integer | default |   |   | -1 | -1 | f |
| backend\_flush\_after | 0 | 8kB | user | integer | default |   |   | 0 | 0 | f |
| backslash\_quote | safe\_encoding |   | user | enum | default |   |   | safe\_encoding | safe\_encoding | f |
| backtrace\_functions |   |   | superuser | string | default |   |   |   |   | f |
| bgwriter\_delay | 200 | ms | sighup | integer | default |   |   | 200 | 200 | f |
| bgwriter\_flush\_after | 64 | 8kB | sighup | integer | default |   |   | 64 | 64 | f |
| bgwriter\_lru\_maxpages | 100 |   | sighup | integer | default |   |   | 100 | 100 | f |
| bgwriter\_lru\_multiplier | 2 |   | sighup | real | default |   |   | 2 | 2 | f |
| block\_size | 8192 |   | internal | integer | default |   |   | 8192 | 8192 | f |
| bonjour | off |   | postmaster | bool | default |   |   | off | off | f |
| bonjour\_name |   |   | postmaster | string | default |   |   |   |   | f |
| bytea\_output | hex |   | user | enum | default |   |   | hex | hex | f |
| check\_function\_bodies | on |   | user | bool | default |   |   | on | on | f |
| checkpoint\_completion\_target | 0.9 |   | sighup | real | configuration file | /var/lib/pgsql/15/data/postgresql.conf | 45 | 0.9 | 0.9 | f |
| checkpoint\_flush\_after | 32 | 8kB | sighup | integer | default |   |   | 32 | 32 | f |
| checkpoint\_timeout | 900 | s | sighup | integer | configuration file | /var/lib/pgsql/15/data/postgresql.conf | 42 | 300 | 900 | f |
| checkpoint\_warning | 30 | s | sighup | integer | default |   |   | 30 | 30 | f |
| client\_connection\_check\_interval | 0 | ms | user | integer | default |   |   | 0 | 0 | f |
| client\_encoding | UTF8 |   | user | string | default |   |   | SQL\_ASCII | UTF8 | f |
| client\_min\_messages | notice |   | user | enum | default |   |   | notice | notice | f |
| cluster\_name |   |   | postmaster | string | default |   |   |   |   | f |
| commit\_delay | 0 |   | superuser | integer | default |   |   | 0 | 0 | f |
| commit\_siblings | 5 |   | user | integer | default |   |   | 5 | 5 | f |
| compute\_query\_id | auto |   | superuser | enum | default |   |   | auto | auto | f |
| config\_file | /var/lib/pgsql/15/data/postgresql.conf |   | postmaster | string | override |   |   |   | /var/lib/pgsql/15/data/postgresql.conf | f |
| constraint\_exclusion | partition |   | user | enum | default |   |   | partition | partition | f |
| cpu\_index\_tuple\_cost | 0.005 |   | user | real | default |   |   | 0.005 | 0.005 | f |
| cpu\_operator\_cost | 0.0025 |   | user | real | default |   |   | 0.0025 | 0.0025 | f |
| cpu\_tuple\_cost | 0.01 |   | user | real | default |   |   | 0.01 | 0.01 | f |
| cursor\_tuple\_fraction | 0.1 |   | user | real | default |   |   | 0.1 | 0.1 | f |
| data\_checksums | on |   | internal | bool | default |   |   | off | on | f |
| data\_directory | /var/lib/pgsql/15/data |   | postmaster | string | override |   |   |   | /var/lib/pgsql/15/data | f |
| data\_directory\_mode | 0700 |   | internal | integer | default |   |   | 448 | 448 | f |
| data\_sync\_retry | off |   | postmaster | bool | default |   |   | off | off | f |
| DateStyle | ISO, MDY |   | user | string | configuration file | /var/lib/pgsql/15/data/postgresql.conf | 84 | ISO, MDY | ISO, MDY | f |
| db\_user\_namespace | off |   | sighup | bool | default |   |   | off | off | f |
| deadlock\_timeout | 1000 | ms | superuser | integer | default |   |   | 1000 | 1000 | f |

… (293 more rows in the original file)

## db01\_stats\_2026-03-03.xlsx

[Open the file](inputs/db01_stats_2026-03-03.xlsx) · Excel workbook, 13 KB

**Sheet: tables**

| schemaname | relname | heap\_bytes | index\_bytes | toast\_bytes | n\_live\_tup | avg\_row\_width\_bytes | n\_dead\_tup | seq\_scan | idx\_scan | n\_tup\_ins | n\_tup\_upd | n\_tup\_hot\_upd | n\_tup\_del | last\_autovacuum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lw | ami\_event | 4411023360 | 1901182976 | 0 | 21604318 | 168 | 0 | 0 | 611204 | 8871442 | 0 | 0 | 0 | 2026-02-27 02:41:09+00 |
| lw | audit\_log | 19794395136 | 2032779264 | 3221225472 | 44190772 | 402 | 0 | 12 | 88112 | 9904118 | 0 | 0 | 0 | 2026-02-11 22:08:51+00 |
| lw | call\_report | 41140224 | 14016512 | 0 | 318442 | 96 | 0 | 41 | 20218 | 61377 | 0 | 0 | 0 | 2026-03-02 09:14:33+00 |
| lw | crew\_position | 368812032 | 256385024 | 0 | 6104227 | 30 | 0 | 3 | 48118093 | 6104227 | 0 | 0 | 5880311 | 2026-03-02 09:14:33+00 |
| lw | device | 1368064 | 1392640 | 0 | 19884 | 38 | 0 | 1188 | 90122746 | 212 | 1906 | 1777 | 0 | 2026-03-02 09:14:33+00 |
| lw | feeder | 8192 | 24576 | 0 | 47 | 32 | 0 | 3021144 | 18822 | 0 | 0 | 0 | 0 | 2026-03-02 09:14:33+00 |
| lw | feeder\_usage\_daily | 3358720 | 1949696 | 0 | 48739 | 38 | 0 | 902 | 14420 | 12878 | 0 | 0 | 0 | 2026-03-02 09:14:33+00 |
| lw | interval\_read\_202304 | 1584029696 | 1154547712 | 0 | 28159655 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202305 | 1729085440 | 1260273664 | 0 | 30738278 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202306 | 1762746368 | 1284808704 | 0 | 31336656 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202307 | 1913921536 | 1394991104 | 0 | 34024145 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202308 | 2006171648 | 1462231040 | 0 | 35664113 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202309 | 2030895104 | 1480253440 | 0 | 36103593 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202310 | 2191007744 | 1596956672 | 0 | 38949980 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202311 | 2209603584 | 1610506240 | 0 | 39280595 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202312 | 2375680000 | 1731551232 | 0 | 42232881 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202401 | 2468093952 | 1798914048 | 0 | 43875815 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202402 | 2395160576 | 1745756160 | 0 | 42579281 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202403 | 2652766208 | 1933508608 | 0 | 47158716 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202404 | 2656624640 | 1936326656 | 0 | 47227403 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202405 | 2837430272 | 2068111360 | 0 | 50441618 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202406 | 2835341312 | 2066587648 | 0 | 50404404 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202407 | 3022266368 | 2202828800 | 0 | 53727485 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202408 | 3114516480 | 2270068736 | 0 | 55367453 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202409 | 3103490048 | 2262032384 | 0 | 55171342 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202410 | 3299352576 | 2404786176 | 0 | 58653320 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202411 | 3282198528 | 2392285184 | 0 | 58348343 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202412 | 3484024832 | 2539388928 | 0 | 61936221 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202501 | 3576438784 | 2606751744 | 0 | 63579155 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202502 | 3313655808 | 2415214592 | 0 | 58907595 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202503 | 3761111040 | 2741346304 | 0 | 66862056 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202504 | 3729219584 | 2718105600 | 0 | 66295152 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| lw | interval\_read\_202505 | 3937607680 | 2869993472 | 0 | 69999644 | 26 | 0 | 3 | 1768 | 0 | 0 | 0 | 0 | 2025-05-27 07:12:23+00 |
| lw | interval\_read\_202506 | 3891953664 | 2836709376 | 0 | 69188031 | 26 | 0 | 3 | 1167 | 69188031 | 0 | 0 | 0 | 2025-06-27 07:17:28+00 |
| lw | interval\_read\_202507 | 4105756672 | 2992553984 | 0 | 72988953 | 26 | 0 | 3 | 1680 | 72988953 | 0 | 0 | 0 | 2025-07-27 07:12:29+00 |
| lw | interval\_read\_202508 | 4205346816 | 3065143296 | 0 | 74759407 | 26 | 0 | 3 | 1630 | 74759407 | 0 | 0 | 0 | 2025-08-27 07:15:28+00 |
| lw | interval\_read\_202509 | 4166074368 | 3036512256 | 0 | 74061155 | 26 | 0 | 3 | 1585 | 74061155 | 0 | 0 | 0 | 2025-09-27 07:17:24+00 |
| lw | interval\_read\_202510 | 4404535296 | 3210313728 | 0 | 78300314 | 26 | 0 | 3 | 1978 | 78300314 | 0 | 0 | 0 | 2025-10-27 07:11:24+00 |
| lw | interval\_read\_202511 | 4358987776 | 3177119744 | 0 | 77490709 | 26 | 0 | 3 | 1447 | 77490709 | 0 | 0 | 0 | 2025-11-27 07:14:28+00 |
| lw | interval\_read\_202512 | 4603879424 | 3355615232 | 0 | 81844187 | 26 | 0 | 3 | 1616 | 81844187 | 0 | 0 | 0 | 2025-12-27 07:10:29+00 |
| lw | interval\_read\_202601 | 4703469568 | 3428204544 | 0 | 83614640 | 26 | 0 | 6 | 1986 | 83614640 | 0 | 0 | 0 | 2026-01-27 07:16:24+00 |
| lw | interval\_read\_202602 | 4338253824 | 3162005504 | 0 | 77122020 | 26 | 0 | 6 | 41468 | 77122020 | 0 | 0 | 0 | 2026-02-27 07:18:23+00 |
| lw | interval\_read\_202603 | 385900544 | 281272320 | 0 | 6860218 | 26 | 0 | 6 | 34842 | 6860218 | 0 | 0 | 0 | 2026-03-03 07:10:25+00 |
| lw | meter | 3096576 | 5357568 | 0 | 41180 | 44 | 0 | 204 | 29114205 | 1422 | 4778 | 402 | 0 | 2026-03-02 09:14:33+00 |
| lw | meter\_status | 1465909248 | 3227648 | 0 | 41180 | 72 | 1316 | 33611902 | 38112640 | 0 | 8871442 | 8868019 | 0 | 2026-03-03 05:52:17+00 |
| lw | notification\_log | 1112178688 | 326475776 | 0 | 4411806 | 214 | 0 | 0 | 371992 | 812204 | 820117 | 3110 | 0 | 2026-03-02 09:14:33+00 |
| lw | outage | 7077888 | 3211264 | 0 | 61733 | 82 | 0 | 5510 | 2206118 | 7218 | 31444 | 22817 | 0 | 2026-03-02 09:14:33+00 |
| lw | outage\_service | 126967808 | 135217152 | 0 | 1904417 | 36 | 0 | 0 | 812277 | 288160 | 274006 | 11802 | 0 | 2026-03-02 09:14:33+00 |
| lw | service\_point | 9273344 | 8650752 | 0 | 41180 | 188 | 0 | 6604 | 41880227 | 611 | 12202 | 10119 | 0 | 2026-03-02 09:14:33+00 |
| lw | substation | 8192 | 24576 | 0 | 9 | 46 | 0 | 3021190 | 0 | 0 | 0 | 0 | 0 | 2026-03-02 09:14:33+00 |
|   | pg\_database\_size(linewatch) | 226197247602 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: statements**

| query | calls | mean\_exec\_time\_ms | stddev\_exec\_time\_ms | rows\_per\_call | shared\_blks\_hit\_per\_call | shared\_blks\_read\_per\_call | role |
|---|---|---|---|---|---|---|---|
| SELECT f.feeder\_id, f.feeder\_name, s.state, count(\*), max(s.state\_since) FROM lw.meter\_status s JOIN lw.meter m USING (meter\_id) JOIN lw.service\_point sp USING (service\_id) JOIN lw.device d USING (device\_id) JOIN lw.feeder f USING (feeder\_id) GROUP BY f.feeder\_id, f.feeder\_name, s.state  /\* … | 31204118 | 872.4 | 71.2 | 63 | 180511 | 0.2 | lw\_app |
| SELECT d.device\_id, d.pole\_tag, count(\*) FILTER (WHERE s.state = \$1) ... FROM lw.meter\_status s JOIN lw.meter m USING (meter\_id) ...  /\* map refresh, cached in app \*/ | 2366941 | 904.8 | 80.6 | 412 | 181902 | 0.3 | lw\_app |
| INSERT INTO lw.feeder\_usage\_daily (feeder\_id, usage\_date, kwh\_total, kw\_peak, meters\_reporting) SELECT ... FROM lw.interval\_read r JOIN lw.meter m ... WHERE r.read\_ts &gt;= date\_trunc(\$1, now()) - interval \$2 GROUP BY ... ON CONFLICT DO UPDATE | 274 | 564121 | 40118.3 | 1645 | 80233 | 902114 | lw\_reports |
| INSERT INTO lw.interval\_read SELECT \* FROM tmp\_interval\_load | 26304 | 9214.6 | 1603.1 | 26880 | 188201 | 3110 | lw\_ingest |
| WITH RECURSIVE up AS (...) SELECT ... /\* outage predictor \*/ | 2367302 | 96.3 | 22.8 | 4 | 3116 | 0.1 | lw\_ingest |
| SELECT \* FROM lw.outage WHERE restored\_at IS NULL ORDER BY started\_at | 33571222 | 1.91 | 0.7 | 6 | 38 | 0 | lw\_app |
| SELECT s.\*, m.meter\_id FROM lw.service\_point s JOIN lw.meter m USING (service\_id) WHERE s.phone = \$1 | 2204871 | 0.08 | 0.04 | 1 | 8 | 0 | lw\_app |
| INSERT INTO lw.crew\_position VALUES (\$1,now(),\$2,\$3) | 6104227 | 0.11 | 0.05 | 1 | 5 | 0 | lw\_app |
| INSERT INTO lw.ami\_event (meter\_id, event\_type, event\_ts, voltage, raw) VALUES (\$1,\$2,\$3,\$4,\$5) | 8871442 | 0.14 | 0.08 | 1 | 9 | 0.1 | lw\_ingest |
| UPDATE lw.meter\_status SET state=\$2, state\_since=\$3, last\_event\_type=\$4, last\_event\_ts=\$5, last\_voltage=\$6, event\_seq=event\_seq+1 WHERE meter\_id=\$1 | 8871442 | 0.21 | 0.11 | 1 | 7 | 0 | lw\_ingest |
| SELECT meter\_id, service\_id FROM lw.meter WHERE meter\_serial = \$1 | 8904410 | 0.05 | 0.02 | 1 | 4 | 0 | lw\_ingest |
| INSERT INTO lw.audit\_log (actor, action, entity, entity\_id, before, after) VALUES (\$1,...) | 9904118 | 0.16 | 0.09 | 1 | 6 | 0.1 | lw\_app |
| SELECT ... FROM lw.notification\_log WHERE sent\_at IS NULL ORDER BY queued\_at LIMIT \$1 | 11837711 | 0.12 | 0.06 | 0.07 | 3 | 0 | lw\_app |
| UPDATE lw.notification\_log SET sent\_at=\$2, gateway\_status=\$3, attempts=attempts+1 WHERE notification\_id=\$1 | 820117 | 0.19 | 0.12 | 1 | 9 | 0 | lw\_app |
| INSERT INTO lw.call\_report (service\_id, channel, phone, comment) VALUES (\$1,\$2,\$3,\$4) | 61377 | 0.22 | 0.1 | 1 | 11 | 0 | lw\_app |
| SELECT ... FROM lw.interval\_read WHERE meter\_id=\$1 AND read\_ts BETWEEN \$2 AND \$3  /\* member usage chart \*/ | 84109 | 38.7 | 61 | 2688 | 212 | 41 | lw\_app |

**Sheet: db\_role\_setting**

| database | role | setconfig |
|---|---|---|
| linewatch | (all) | random\_page\_cost=1.1 |
| linewatch | (all) | jit=off |
| (all) | lw\_app | work\_mem=48MB |
| (all) | lw\_app | statement\_timeout=30s |
| (all) | lw\_ingest | lock\_timeout=5s |
| (all) | lw\_reports | work\_mem=256MB |
| (all) | lw\_reports | synchronous\_commit=off |
| (all) | lw\_reports | max\_parallel\_workers\_per\_gather=4 |

**Sheet: about**

| Taken from | aec-db01, database linewatch, 2026-03-03 10:40 MST |
|---|---|
| Taken by | R. Ray |
| Counters since | 2025-06-02 (pg\_stat\_reset / pg\_stat\_statements\_reset after the standby work) |
| tables | pg\_stat\_user\_tables + pg\_relation\_size / pg\_indexes\_size; avg\_row\_width\_bytes = sum(avg\_width) from pg\_stats |
| statements | pg\_stat\_statements, top by total time, plus the ones Guadalupe asked about |
| db\_role\_setting | select from pg\_db\_role\_setting (\\drds) |

## host\_metrics\_2025-07-14\_1min.csv

[Open the file](inputs/host_metrics_2025-07-14_1min.csv) · CSV table, 11 KB

| time\_local | web01\_cpu\_pct | app01\_cpu\_pct | app01\_heap\_after\_gc\_mb | app02\_cpu\_pct | app02\_heap\_after\_gc\_mb | ing01\_cpu\_pct | db01\_cpu\_pct | db01\_mem\_used\_incl\_cache\_gb | db01\_disk\_read\_mbps | db01\_disk\_write\_mbps | db01\_wal\_write\_await\_ms | db02\_cpu\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-07-14 17:00 | 3.4 | 3.6 | 1162 | 3.4 | 1209 | 12.1 | 25.6 | 57.9 | 2.0 | 12.1 | 5.2 | 3.3 |
| 2025-07-14 17:01 | 4.8 | 3.7 | 1251 | 3.3 | 1222 | 10.8 | 24.4 | 57.8 | 1.4 | 12.1 | 6.0 | 3.0 |
| 2025-07-14 17:02 | 4.1 | 2.4 | 1180 | 3.1 | 1168 | 5.2 | 22.6 | 57.9 | 1.2 | 1.2 | 4.5 | 2.6 |
| 2025-07-14 17:03 | 3.7 | 2.3 | 1181 | 3.8 | 1216 | 6.0 | 24.5 | 57.8 | 1.8 | 1.0 | 4.6 | 3.1 |
| 2025-07-14 17:04 | 4.5 | 3.9 | 1195 | 4.0 | 1126 | 4.4 | 21.4 | 57.9 | 2.0 | 1.3 | 4.5 | 3.1 |
| 2025-07-14 17:05 | 4.5 | 3.4 | 1206 | 3.8 | 1153 | 5.6 | 22.6 | 57.8 | 1.3 | 1.0 | 4.5 | 2.8 |
| 2025-07-14 17:06 | 4.1 | 3.1 | 1189 | 3.3 | 1186 | 4.3 | 22.7 | 57.9 | 1.9 | 1.3 | 4.4 | 2.6 |
| 2025-07-14 17:07 | 3.9 | 4.1 | 1143 | 3.1 | 1171 | 5.6 | 22.9 | 57.8 | 1.4 | 1.1 | 5.0 | 3.0 |
| 2025-07-14 17:08 | 4.6 | 3.4 | 1179 | 2.7 | 1198 | 5.0 | 23.2 | 58.2 | 1.6 | 1.0 | 4.6 | 2.7 |
| 2025-07-14 17:09 | 4.9 | 3.1 | 1192 | 3.5 | 1138 | 4.8 | 22.3 | 58.0 | 1.3 | 1.2 | 4.7 | 3.1 |
| 2025-07-14 17:10 | 5.0 | 4.1 | 1228 | 3.8 | 1204 | 4.9 | 22.8 | 58.0 | 1.8 | 1.0 | 4.5 | 2.9 |
| 2025-07-14 17:11 | 4.4 | 3.4 | 1176 | 3.0 | 1180 | 4.5 | 22.7 | 57.9 | 1.8 | 1.5 | 4.8 | 3.1 |
| 2025-07-14 17:12 | 4.6 | 3.0 | 1176 | 3.0 | 1213 | 5.3 | 22.7 | 58.1 | 1.5 | 1.1 | 4.4 | 3.0 |
| 2025-07-14 17:13 | 4.8 | 3.5 | 1166 | 3.4 | 1130 | 4.9 | 21.8 | 58.0 | 1.5 | 1.2 | 4.7 | 3.0 |
| 2025-07-14 17:14 | 2.8 | 3.2 | 1207 | 2.9 | 1182 | 5.8 | 23.2 | 57.8 | 1.4 | 1.2 | 4.5 | 2.8 |
| 2025-07-14 17:15 | 5.3 | 4.6 | 1116 | 2.2 | 1185 | 11.0 | 24.9 | 58.0 | 1.2 | 12.2 | 5.7 | 3.2 |
| 2025-07-14 17:16 | 3.7 | 3.6 | 1162 | 2.6 | 1093 | 11.7 | 23.7 | 57.8 | 1.8 | 12.0 | 5.9 | 2.8 |
| 2025-07-14 17:17 | 3.2 | 3.3 | 1163 | 3.4 | 1223 | 4.7 | 22.7 | 57.9 | 1.5 | 1.0 | 4.4 | 2.8 |
| 2025-07-14 17:18 | 4.9 | 2.8 | 1250 | 3.0 | 1186 | 3.9 | 23.7 | 57.9 | 2.3 | 1.1 | 4.6 | 3.1 |
| 2025-07-14 17:19 | 4.4 | 3.7 | 1183 | 4.5 | 1147 | 5.1 | 22.1 | 57.8 | 1.3 | 1.2 | 4.4 | 3.0 |
| 2025-07-14 17:20 | 3.0 | 3.1 | 1233 | 3.1 | 1172 | 4.9 | 22.9 | 58.0 | 1.8 | 1.2 | 4.7 | 3.2 |
| 2025-07-14 17:21 | 4.6 | 2.8 | 1226 | 2.4 | 1221 | 4.3 | 22.6 | 57.9 | 1.2 | 1.0 | 4.5 | 2.6 |
| 2025-07-14 17:22 | 4.9 | 3.7 | 1204 | 3.9 | 1133 | 5.6 | 22.9 | 57.9 | 1.3 | 1.0 | 4.4 | 3.3 |
| 2025-07-14 17:23 | 4.1 | 4.5 | 1262 | 3.1 | 1222 | 5.8 | 22.3 | 57.9 | 1.5 | 1.2 | 4.7 | 2.9 |
| 2025-07-14 17:24 | 3.6 | 3.3 | 1194 | 3.1 | 1197 | 5.8 | 23.3 | 58.0 | 1.2 | 1.2 | 4.8 | 2.7 |
| 2025-07-14 17:25 | 5.1 | 4.2 | 1257 | 3.0 | 1134 | 5.1 | 22.1 | 57.9 | 1.4 | 1.0 | 4.5 | 2.8 |
| 2025-07-14 17:26 | 4.9 | 4.3 | 1224 | 3.7 | 1200 | 4.8 | 21.7 | 57.8 | 1.3 | 1.1 | 4.6 | 3.6 |
| 2025-07-14 17:27 | 4.3 | 3.3 | 1198 | 3.2 | 1148 | 5.4 | 23.6 | 58.0 | 1.5 | 1.1 | 4.5 | 2.7 |
| 2025-07-14 17:28 | 4.4 | 3.4 | 1270 | 2.4 | 1122 | 5.5 | 23.1 | 58.0 | 1.6 | 1.0 | 4.6 | 2.9 |
| 2025-07-14 17:29 | 3.2 | 3.8 | 1224 | 3.4 | 1217 | 4.5 | 22.4 | 57.9 | 2.1 | 1.2 | 4.5 | 2.9 |
| 2025-07-14 17:30 | 4.5 | 3.8 | 1211 | 3.7 | 1205 | 11.7 | 23.8 | 58.1 | 1.3 | 12.1 | 5.7 | 2.9 |
| 2025-07-14 17:31 | 3.3 | 3.1 | 1204 | 3.1 | 1126 | 11.2 | 25.3 | 57.8 | 1.7 | 12.0 | 5.4 | 2.9 |
| 2025-07-14 17:32 | 2.7 | 3.2 | 1222 | 2.9 | 1170 | 6.0 | 22.3 | 58.0 | 1.7 | 1.0 | 4.6 | 3.1 |
| 2025-07-14 17:33 | 4.5 | 3.5 | 1130 | 4.1 | 1238 | 5.3 | 22.2 | 57.9 | 1.4 | 1.1 | 4.8 | 2.9 |
| 2025-07-14 17:34 | 4.8 | 3.1 | 1208 | 2.9 | 1216 | 4.8 | 21.7 | 58.0 | 2.0 | 1.1 | 4.7 | 2.5 |
| 2025-07-14 17:35 | 3.9 | 4.4 | 1298 | 3.4 | 1217 | 4.0 | 23.4 | 57.9 | 1.2 | 1.3 | 4.8 | 2.5 |
| 2025-07-14 17:36 | 3.9 | 3.5 | 1178 | 2.8 | 1227 | 3.8 | 22.3 | 57.9 | 1.2 | 1.3 | 4.6 | 3.5 |
| 2025-07-14 17:37 | 4.3 | 3.5 | 1177 | 3.3 | 1247 | 5.2 | 23.1 | 57.7 | 1.3 | 1.2 | 4.8 | 3.1 |
| 2025-07-14 17:38 | 4.6 | 2.2 | 1156 | 4.4 | 1192 | 6.0 | 22.5 | 57.8 | 1.1 | 1.0 | 4.5 | 3.9 |
| 2025-07-14 17:39 | 3.2 | 3.0 | 1245 | 3.3 | 1186 | 4.0 | 23.0 | 57.7 | 1.4 | 1.1 | 4.2 | 3.1 |
| 2025-07-14 17:40 | 5.3 | 4.3 | 1190 | 3.5 | 1205 | 6.2 | 23.8 | 57.8 | 1.3 | 1.0 | 4.3 | 3.2 |
| 2025-07-14 17:41 | 3.7 | 4.2 | 1155 | 3.0 | 1173 | 8.8 | 23.9 | 58.0 | 2.0 | 3.4 | 4.5 | 3.5 |
| 2025-07-14 17:42 | 4.6 | 4.1 | 1230 | 3.2 | 1247 | 14.3 | 26.4 | 57.8 | 2.2 | 6.3 | 4.7 | 5.0 |
| 2025-07-14 17:43 | 3.4 | 3.2 | 1184 | 2.9 | 1232 | 11.4 | 24.5 | 58.0 | 2.3 | 4.5 | 4.7 | 3.8 |
| 2025-07-14 17:44 | 5.0 | 4.8 | 1289 | 3.7 | 1220 | 7.3 | 23.7 | 58.0 | 1.4 | 2.6 | 4.4 | 4.2 |
| 2025-07-14 17:45 | 6.3 | 5.8 | 1314 | 6.3 | 1321 | 16.6 | 27.2 | 58.1 | 1.2 | 15.3 | 5.7 | 4.0 |
| 2025-07-14 17:46 | 7.1 | 7.6 | 1308 | 7.2 | 1331 | 18.9 | 28.4 | 58.1 | 1.5 | 17.7 | 5.8 | 4.9 |
| 2025-07-14 17:47 | 8.5 | 8.4 | 1325 | 7.9 | 1409 | 13.8 | 27.6 | 58.0 | 1.3 | 6.5 | 4.5 | 4.9 |
| 2025-07-14 17:48 | 8.9 | 9.5 | 1415 | 9.5 | 1414 | 14.7 | 27.7 | 58.0 | 1.5 | 6.7 | 4.4 | 4.6 |
| 2025-07-14 17:49 | 10.5 | 10.3 | 1476 | 11.4 | 1443 | 14.0 | 26.8 | 57.9 | 1.1 | 6.9 | 4.4 | 4.8 |
| 2025-07-14 17:50 | 11.5 | 10.9 | 1459 | 10.3 | 1420 | 12.4 | 26.8 | 57.7 | 1.5 | 7.0 | 4.5 | 5.1 |
| 2025-07-14 17:51 | 10.8 | 10.9 | 1474 | 11.0 | 1437 | 13.7 | 26.4 | 57.9 | 1.6 | 7.3 | 4.6 | 4.8 |
| 2025-07-14 17:52 | 10.9 | 11.9 | 1498 | 12.8 | 1455 | 12.9 | 27.9 | 57.8 | 1.1 | 6.4 | 4.6 | 4.5 |
| 2025-07-14 17:53 | 12.1 | 13.1 | 1562 | 11.8 | 1514 | 7.0 | 25.8 | 57.9 | 1.3 | 3.2 | 4.5 | 3.2 |
| 2025-07-14 17:54 | 11.9 | 13.4 | 1468 | 12.7 | 1549 | 7.5 | 25.6 | 58.0 | 1.2 | 3.2 | 4.7 | 3.6 |
| 2025-07-14 17:55 | 12.9 | 13.5 | 1607 | 13.6 | 1550 | 6.1 | 24.7 | 57.8 | 2.0 | 2.6 | 4.7 | 3.3 |
| 2025-07-14 17:56 | 13.1 | 14.1 | 1588 | 12.9 | 1514 | 7.1 | 24.7 | 57.8 | 1.6 | 2.4 | 4.5 | 3.2 |
| 2025-07-14 17:57 | 13.3 | 15.2 | 1578 | 15.0 | 1591 | 5.1 | 24.7 | 58.1 | 1.3 | 2.2 | 4.7 | 3.3 |
| 2025-07-14 17:58 | 14.5 | 15.5 | 1617 | 14.9 | 1637 | 4.9 | 25.7 | 57.9 | 1.5 | 2.4 | 4.6 | 3.1 |

… (96 more rows in the original file)

## linewatch\_schema\_2026-03-03.sql

[Open the file](inputs/linewatch_schema_2026-03-03.sql) · SQL code, 7 KB

```
--
-- PostgreSQL database dump  (schema only, owners/ACLs stripped)
-- Dumped from database version 15.6
-- aec-db01  linewatch   2026-03-03 10:41
--
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;

CREATE SCHEMA lw;

CREATE TYPE lw.meter_state AS ENUM ('ON','OFF','MOMENTARY','UNKNOWN');
CREATE TYPE lw.outage_state AS ENUM ('PREDICTED','CONFIRMED','ASSIGNED','PARTIAL','RESTORED','CANCELLED');

CREATE TABLE lw.substation (
    substation_code  char(3)      PRIMARY KEY,
    name             varchar(40)  NOT NULL,
    kv_high          numeric(5,1) NOT NULL,
    lat              numeric(9,6) NOT NULL,
    lon              numeric(9,6) NOT NULL
);

CREATE TABLE lw.feeder (
    feeder_id        integer      PRIMARY KEY,
    substation_code  char(3)      NOT NULL REFERENCES lw.substation,
    feeder_name      varchar(24)  NOT NULL,
    breaker_no       varchar(12)  NOT NULL,
    phase_config     char(3)      NOT NULL DEFAULT 'ABC'
);

CREATE TABLE lw.device (
    device_id        integer      PRIMARY KEY,
    feeder_id        integer      NOT NULL REFERENCES lw.feeder,
    parent_device_id integer      REFERENCES lw.device,
    device_type      varchar(12)  NOT NULL,   -- BREAKER RECLOSER FUSE XFMR
    pole_tag         varchar(16)  NOT NULL
);
CREATE INDEX device_parent_ix ON lw.device (parent_device_id);
CREATE INDEX device_feeder_ix ON lw.device (feeder_id);

CREATE TABLE lw.service_point (
    service_id       integer      PRIMARY KEY,
    device_id        integer      NOT NULL REFERENCES lw.device,   -- serving transformer
    member_no        varchar(10)  NOT NULL,
    member_name      varchar(60)  NOT NULL,
    service_addr     varchar(90)  NOT NULL,
    phone            varchar(14),
    email            varchar(80),
    text_opt_in      boolean      NOT NULL DEFAULT false,
    medical_flag     boolean      NOT NULL DEFAULT false,
    lat              numeric(9,6) NOT NULL,
    lon              numeric(9,6) NOT NULL
);
CREATE INDEX service_device_ix ON lw.service_point (device_id);
CREATE INDEX service_phone_ix  ON lw.service_point (phone);
CREATE UNIQUE INDEX service_member_ix ON lw.service_point (member_no, service_id);

CREATE TABLE lw.meter (
    meter_id         bigint       PRIMARY KEY,
    service_id       integer      NOT NULL UNIQUE REFERENCES lw.service_point,
    meter_serial     varchar(16)  NOT NULL UNIQUE,   -- what the head-end sends
    is_ami           boolean      NOT NULL,
    installed_on     date         NOT NULL
);

CREATE TABLE lw.meter_status (
    meter_id         bigint       PRIMARY KEY REFERENCES lw.meter,
    state            lw.meter_state NOT NULL DEFAULT 'UNKNOWN',
    state_since      timestamptz  NOT NULL,
    last_event_type  varchar(20),
    last_event_ts    timestamptz,
    last_voltage     real,
    rssi_dbm         smallint,
    event_seq        bigint       NOT NULL DEFAULT 0,
    outage_id        bigint,
    note             varchar(80)
);

CREATE TABLE lw.ami_event (
    event_id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    meter_id         bigint       NOT NULL,
    event_type       varchar(20)  NOT NULL,   -- LAST_GASP POWER_UP MOMENTARY TAMPER HEARTBEAT
    event_ts         timestamptz  NOT NULL,
    received_ts      timestamptz  NOT NULL DEFAULT now(),
    voltage          real,
    raw              jsonb
);
CREATE INDEX ami_event_meter_ts_ix ON lw.ami_event (meter_id, event_ts DESC);
CREATE INDEX ami_event_received_ix ON lw.ami_event (received_ts);

CREATE TABLE lw.outage (
    outage_id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    device_id        integer      NOT NULL REFERENCES lw.device,
    state            lw.outage_state NOT NULL,
    started_at       timestamptz  NOT NULL,
    restored_at      timestamptz,
    cause_code       varchar(8),
    members_out      integer      NOT NULL DEFAULT 0,
    crew_id          smallint
);
CREATE INDEX outage_open_ix ON lw.outage (started_at) WHERE restored_at IS NULL;

CREATE TABLE lw.outage_service (
    outage_id        bigint       NOT NULL REFERENCES lw.outage,
    service_id       integer      NOT NULL REFERENCES lw.service_point,
    off_at           timestamptz  NOT NULL,
    on_at            timestamptz,
    PRIMARY KEY (outage_id, service_id)
);
CREATE INDEX outage_service_svc_ix ON lw.outage_service (service_id);

CREATE TABLE lw.call_report (
    call_id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    service_id       integer      REFERENCES lw.service_point,
    channel          varchar(8)   NOT NULL,   -- IVR PORTAL AGENT
    phone            varchar(14),
    reported_at      timestamptz  NOT NULL DEFAULT now(),
    comment          text
);
CREATE INDEX call_report_time_ix ON lw.call_report (reported_at);

CREATE TABLE lw.notification_log (
    notification_id  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    service_id       integer      NOT NULL,
    outage_id        bigint,
    phone            varchar(14)  NOT NULL,
    body             varchar(320) NOT NULL,
    queued_at        timestamptz  NOT NULL DEFAULT now(),
    sent_at          timestamptz,
    gateway_status   smallint,
    attempts         smallint     NOT NULL DEFAULT 0
);
CREATE INDEX notification_unsent_ix ON lw.notification_log (queued_at) WHERE sent_at IS NULL;
CREATE INDEX notification_service_ix ON lw.notification_log (service_id, queued_at DESC);

CREATE TABLE lw.crew_position (
    crew_id          smallint     NOT NULL,
    reported_at      timestamptz  NOT NULL,
    lat              numeric(9,6) NOT NULL,
    lon              numeric(9,6) NOT NULL,
    PRIMARY KEY (crew_id, reported_at)
);

CREATE TABLE lw.audit_log (
    audit_id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    at               timestamptz  NOT NULL DEFAULT now(),
    actor            varchar(40)  NOT NULL,
    action           varchar(40)  NOT NULL,
    entity           varchar(40),
    entity_id        bigint,
    before           jsonb,
    after            jsonb
);
CREATE INDEX audit_log_at_ix ON lw.audit_log (at);

CREATE TABLE lw.interval_read (
    meter_id         bigint       NOT NULL,
    read_ts          timestamptz  NOT NULL,
    kwh              real         NOT NULL,
    volts            real,
    quality          smallint     NOT NULL DEFAULT 0,
    PRIMARY KEY (meter_id, read_ts)
) PARTITION BY RANGE (read_ts);

-- partitions: one per calendar month, named lw.interval_read_YYYYMM, 36 kept.
-- (pg_dump wrote all 36 out; trimmed here to two, the rest are identical apart from the dates)
CREATE TABLE lw.interval_read_202602 PARTITION OF lw.interval_read
    FOR VALUES FROM ('2026-02-01 00:00:00-07') TO ('2026-03-01 00:00:00-07');
CREATE TABLE lw.interval_read_202603 PARTITION OF lw.interval_read
    FOR VALUES FROM ('2026-03-01 00:00:00-07') TO ('2026-04-01 00:00:00-07');

CREATE TABLE lw.feeder_usage_daily (
    feeder_id        integer      NOT NULL,
    usage_date       date         NOT NULL,
    kwh_total        numeric(14,2) NOT NULL,
    kw_peak          numeric(12,2),
    meters_reporting integer      NOT NULL,
    PRIMARY KEY (feeder_id, usage_date)
);
--
-- end of dump
--
```

## textgw\_log\_2025-07-15.csv

[Open the file](inputs/textgw_log_2025-07-15.csv) · CSV table, 429 KB

| sent\_at\_utc | client\_ref | http\_status | latency\_ms | attempt |
|---|---|---|---|---|
| 2025-07-15T00:47:30.041Z | N88120346 | 202 | 295 | 1 |
| 2025-07-15T00:47:30.102Z | N88120347 | 202 | 168 | 1 |
| 2025-07-15T00:47:30.106Z | N88120348 | 202 | 163 | 1 |
| 2025-07-15T00:47:30.204Z | N88120349 | 202 | 275 | 1 |
| 2025-07-15T00:47:30.211Z | N88120351 | 202 | 208 | 1 |
| 2025-07-15T00:47:30.246Z | N88120352 | 202 | 220 | 1 |
| 2025-07-15T00:47:30.266Z | N88120355 | 202 | 493 | 1 |
| 2025-07-15T00:47:30.305Z | N88120358 | 202 | 122 | 1 |
| 2025-07-15T00:47:30.312Z | N88120360 | 202 | 169 | 1 |
| 2025-07-15T00:47:30.348Z | N88120363 | 202 | 237 | 1 |
| 2025-07-15T00:47:30.350Z | N88120364 | 202 | 439 | 1 |
| 2025-07-15T00:47:30.384Z | N88120365 | 202 | 113 | 1 |
| 2025-07-15T00:47:30.400Z | N88120367 | 202 | 626 | 1 |
| 2025-07-15T00:47:30.509Z | N88120370 | 202 | 232 | 1 |
| 2025-07-15T00:47:30.640Z | N88120372 | 202 | 222 | 1 |
| 2025-07-15T00:47:30.653Z | N88120373 | 202 | 224 | 1 |
| 2025-07-15T00:47:30.662Z | N88120374 | 202 | 148 | 1 |
| 2025-07-15T00:47:30.675Z | N88120376 | 202 | 168 | 1 |
| 2025-07-15T00:47:30.744Z | N88120378 | 202 | 329 | 1 |
| 2025-07-15T00:47:30.759Z | N88120381 | 202 | 167 | 1 |
| 2025-07-15T00:47:30.791Z | N88120384 | 202 | 193 | 1 |
| 2025-07-15T00:47:30.808Z | N88120387 | 202 | 180 | 1 |
| 2025-07-15T00:47:30.863Z | N88120390 | 202 | 266 | 1 |
| 2025-07-15T00:47:30.906Z | N88120391 | 202 | 254 | 1 |
| 2025-07-15T00:47:30.941Z | N88120394 | 202 | 178 | 1 |
| 2025-07-15T00:47:31.004Z | N88120395 | 202 | 146 | 1 |
| 2025-07-15T00:47:31.011Z | N88120396 | 202 | 296 | 1 |
| 2025-07-15T00:47:31.096Z | N88120398 | 202 | 314 | 1 |
| 2025-07-15T00:47:31.114Z | N88120400 | 202 | 297 | 1 |
| 2025-07-15T00:47:31.164Z | N88120402 | 202 | 106 | 1 |
| 2025-07-15T00:47:31.197Z | N88120403 | 202 | 257 | 1 |
| 2025-07-15T00:47:31.226Z | N88120405 | 202 | 248 | 1 |
| 2025-07-15T00:47:31.251Z | N88120406 | 202 | 241 | 1 |
| 2025-07-15T00:47:31.284Z | N88120408 | 202 | 99 | 1 |
| 2025-07-15T00:47:31.306Z | N88120410 | 202 | 133 | 1 |
| 2025-07-15T00:47:31.346Z | N88120411 | 202 | 156 | 1 |
| 2025-07-15T00:47:31.347Z | N88120412 | 202 | 466 | 1 |
| 2025-07-15T00:47:31.423Z | N88120413 | 202 | 66 | 1 |
| 2025-07-15T00:47:31.477Z | N88120415 | 202 | 308 | 1 |
| 2025-07-15T00:47:31.567Z | N88120417 | 202 | 205 | 1 |
| 2025-07-15T00:47:31.578Z | N88120419 | 202 | 146 | 1 |
| 2025-07-15T00:47:31.585Z | N88120421 | 202 | 175 | 1 |
| 2025-07-15T00:47:31.653Z | N88120423 | 202 | 288 | 1 |
| 2025-07-15T00:47:31.678Z | N88120424 | 202 | 254 | 1 |
| 2025-07-15T00:47:31.871Z | N88120426 | 202 | 397 | 1 |
| 2025-07-15T00:47:31.943Z | N88120427 | 202 | 290 | 1 |
| 2025-07-15T00:47:31.968Z | N88120430 | 202 | 587 | 1 |
| 2025-07-15T00:47:32.110Z | N88120432 | 202 | 132 | 1 |
| 2025-07-15T00:47:32.137Z | N88120434 | 202 | 168 | 1 |
| 2025-07-15T00:47:32.160Z | N88120435 | 202 | 249 | 1 |
| 2025-07-15T00:47:32.316Z | N88120437 | 202 | 152 | 1 |
| 2025-07-15T00:47:32.327Z | N88120440 | 202 | 59 | 1 |
| 2025-07-15T00:47:32.332Z | N88120442 | 202 | 444 | 1 |
| 2025-07-15T00:47:32.332Z | N88120444 | 202 | 393 | 1 |
| 2025-07-15T00:47:32.471Z | N88120445 | 202 | 361 | 1 |
| 2025-07-15T00:47:32.481Z | N88120446 | 202 | 360 | 1 |
| 2025-07-15T00:47:32.542Z | N88120447 | 202 | 400 | 1 |
| 2025-07-15T00:47:32.700Z | N88120448 | 202 | 131 | 1 |
| 2025-07-15T00:47:32.701Z | N88120449 | 202 | 131 | 1 |

… (9,674 more rows in the original file)

## web\_requests\_2025-07-15\_utc\_1min.csv

[Open the file](inputs/web_requests_2025-07-15_utc_1min.csv) · CSV table, 78 KB

| minute\_utc | method | route | requests | status\_503 | status\_504 | p50\_ms | p95\_ms | kbytes\_out |
|---|---|---|---|---|---|---|---|---|
| 2025-07-15T00:00Z | GET | /api/crew/assignments | 25 | 0 | 0 | 41 | 112 | 220.9 |
| 2025-07-15T00:00Z | POST | /api/crew/position | 132 | 0 | 0 | 9 | 27 | 26.2 |
| 2025-07-15T00:00Z | GET | /api/dispatch/board | 167 | 0 | 0 | 890 | 1127 | 7565.1 |
| 2025-07-15T00:00Z | GET | /api/map/outages | 124 | 0 | 0 | 13 | 58 | 4731.4 |
| 2025-07-15T00:00Z | POST | /api/outage/report | 3 | 0 | 0 | 32 | 93 | 1.7 |
| 2025-07-15T00:00Z | POST | /ivr/report | 2 | 0 | 0 | 37 | 108 | 0.8 |
| 2025-07-15T00:00Z | GET | /portal/ | 43 | 0 | 0 | 22 | 81 | 514.8 |
| 2025-07-15T00:00Z | POST | /portal/login | 8 | 0 | 0 | 192 | 294 | 8.5 |
| 2025-07-15T00:00Z | GET | /portal/static/\* | 178 | 0 | 0 | 2 | 5 | 3898.9 |
| 2025-07-15T00:01Z | GET | /api/crew/assignments | 21 | 0 | 0 | 41 | 119 | 187.9 |
| 2025-07-15T00:01Z | POST | /api/crew/position | 130 | 0 | 0 | 8 | 24 | 27.1 |
| 2025-07-15T00:01Z | GET | /api/dispatch/board | 167 | 0 | 0 | 793 | 1016 | 7397.0 |
| 2025-07-15T00:01Z | GET | /api/map/outages | 119 | 0 | 0 | 14 | 66 | 4735.3 |
| 2025-07-15T00:01Z | POST | /api/outage/report | 1 | 0 | 0 | 28 | 85 | 0.6 |
| 2025-07-15T00:01Z | POST | /ivr/report | 2 | 0 | 0 | 36 | 99 | 0.8 |
| 2025-07-15T00:01Z | GET | /portal/ | 38 | 0 | 0 | 22 | 73 | 464.6 |
| 2025-07-15T00:01Z | POST | /portal/login | 7 | 0 | 0 | 173 | 271 | 8.0 |
| 2025-07-15T00:01Z | GET | /portal/static/\* | 202 | 0 | 0 | 2 | 6 | 4513.8 |
| 2025-07-15T00:02Z | GET | /api/crew/assignments | 25 | 0 | 0 | 42 | 136 | 225.3 |
| 2025-07-15T00:02Z | POST | /api/crew/position | 132 | 0 | 0 | 9 | 27 | 25.5 |
| 2025-07-15T00:02Z | GET | /api/dispatch/board | 167 | 0 | 0 | 948 | 1164 | 7860.1 |
| 2025-07-15T00:02Z | GET | /api/map/outages | 121 | 0 | 0 | 14 | 64 | 4471.1 |
| 2025-07-15T00:02Z | POST | /api/outage/report | 1 | 0 | 0 | 28 | 83 | 0.6 |
| 2025-07-15T00:02Z | GET | /portal/ | 51 | 0 | 0 | 23 | 77 | 638.2 |
| 2025-07-15T00:02Z | POST | /portal/login | 8 | 0 | 0 | 160 | 257 | 8.4 |
| 2025-07-15T00:02Z | GET | /portal/static/\* | 172 | 0 | 0 | 2 | 6 | 3520.7 |
| 2025-07-15T00:03Z | GET | /api/crew/assignments | 19 | 0 | 0 | 40 | 121 | 167.4 |
| 2025-07-15T00:03Z | POST | /api/crew/position | 132 | 0 | 0 | 9 | 29 | 25.3 |
| 2025-07-15T00:03Z | GET | /api/dispatch/board | 168 | 0 | 0 | 1003 | 1279 | 7949.9 |
| 2025-07-15T00:03Z | GET | /api/map/outages | 109 | 0 | 0 | 14 | 60 | 3969.0 |
| 2025-07-15T00:03Z | POST | /api/outage/report | 1 | 0 | 0 | 30 | 94 | 0.6 |
| 2025-07-15T00:03Z | POST | /ivr/report | 2 | 0 | 0 | 36 | 107 | 0.7 |
| 2025-07-15T00:03Z | GET | /portal/ | 36 | 0 | 0 | 24 | 81 | 417.0 |
| 2025-07-15T00:03Z | POST | /portal/login | 6 | 0 | 0 | 171 | 252 | 6.8 |
| 2025-07-15T00:03Z | GET | /portal/static/\* | 188 | 0 | 0 | 2 | 6 | 3624.6 |
| 2025-07-15T00:04Z | GET | /api/crew/assignments | 23 | 0 | 0 | 40 | 116 | 217.3 |
| 2025-07-15T00:04Z | POST | /api/crew/position | 132 | 0 | 0 | 9 | 27 | 25.7 |
| 2025-07-15T00:04Z | GET | /api/dispatch/board | 168 | 0 | 0 | 938 | 1162 | 7662.5 |
| 2025-07-15T00:04Z | GET | /api/map/outages | 134 | 0 | 0 | 15 | 70 | 5179.1 |
| 2025-07-15T00:04Z | POST | /api/outage/report | 4 | 0 | 0 | 34 | 94 | 2.5 |
| 2025-07-15T00:04Z | GET | /portal/ | 36 | 0 | 0 | 22 | 79 | 410.9 |
| 2025-07-15T00:04Z | POST | /portal/login | 6 | 0 | 0 | 167 | 256 | 6.4 |
| 2025-07-15T00:04Z | GET | /portal/static/\* | 169 | 0 | 0 | 2 | 6 | 3394.1 |
| 2025-07-15T00:05Z | GET | /api/crew/assignments | 23 | 0 | 0 | 45 | 121 | 205.6 |
| 2025-07-15T00:05Z | POST | /api/crew/position | 132 | 0 | 0 | 9 | 25 | 26.8 |
| 2025-07-15T00:05Z | GET | /api/dispatch/board | 168 | 0 | 0 | 930 | 1163 | 7342.2 |
| 2025-07-15T00:05Z | GET | /api/map/outages | 120 | 0 | 0 | 14 | 58 | 4530.7 |
| 2025-07-15T00:05Z | POST | /api/outage/report | 1 | 0 | 0 | 31 | 87 | 0.6 |
| 2025-07-15T00:05Z | GET | /portal/ | 37 | 0 | 0 | 22 | 81 | 447.5 |
| 2025-07-15T00:05Z | POST | /portal/login | 4 | 0 | 0 | 183 | 282 | 4.3 |
| 2025-07-15T00:05Z | GET | /portal/static/\* | 181 | 0 | 0 | 2 | 6 | 3861.7 |
| 2025-07-15T00:06Z | GET | /api/crew/assignments | 23 | 0 | 0 | 39 | 117 | 213.8 |
| 2025-07-15T00:06Z | POST | /api/crew/position | 132 | 0 | 0 | 9 | 26 | 26.9 |
| 2025-07-15T00:06Z | GET | /api/dispatch/board | 167 | 0 | 0 | 965 | 1218 | 7910.7 |
| 2025-07-15T00:06Z | GET | /api/map/outages | 101 | 0 | 0 | 14 | 60 | 3802.3 |
| 2025-07-15T00:06Z | POST | /api/outage/report | 2 | 0 | 0 | 30 | 92 | 1.2 |
| 2025-07-15T00:06Z | POST | /ivr/report | 1 | 0 | 0 | 33 | 88 | 0.4 |
| 2025-07-15T00:06Z | GET | /portal/ | 37 | 0 | 0 | 22 | 73 | 460.3 |
| 2025-07-15T00:06Z | POST | /portal/login | 8 | 0 | 0 | 158 | 248 | 9.0 |

… (1,287 more rows in the original file)
