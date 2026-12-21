# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBT-STD-022\_Linux\_Server\_Standard\_v3.2.pdf

[Open the file](inputs/CBT-STD-022_Linux_Server_Standard_v3.2.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
CBT-STD-022 v3.2   Linux Server Standard
1
CBT-STD-022 Linux Server Standard
Cabrillo Basin Terminals, Infrastructure. Version 3.2, effective March 2, 2026. Owner: Maxine Carroll.
Database sections: Luis Gardner.
1. Using this standard
It applies to every Linux server we run. Where a rule cannot be followed for a technical reason, do what
works, put a comment beside the setting, and list the exception by rule number in the build note. No separate
approval is needed for that.
2. What the base image already does
Image 2026.06 sets the UTC time zone, chrony, accounts and sudo, SELinux enforcing with labels for the
paths below, firewalld, log forwarding, transparent huge pages off, and the monitoring agents. A build does
not repeat these.
3. Where configuration lives
Item
Path on the server
Kernel settings
/etc/sysctl.d/90-tidegate.conf (the name of the application)
systemd units, timers, and drop-ins
/etc/systemd/system/
HAProxy
/etc/haproxy/haproxy.cfg
keepalived
/etc/keepalived/keepalived.conf
PgBouncer
/etc/pgbouncer/pgbouncer.ini
PostgreSQL 16
/pgdata/16/data/postgresql.conf and pg_hba.conf. Write postgresql.conf out
whole; do not use ALTER SYSTEM
PostgreSQL WAL
/pgwal/16/pg_wal, linked from the data directory
pgBackRest
/etc/pgbackrest/pgbackrest.conf on database servers;
/etc/pgbackrest/conf.d/<stanza>.conf on gw-bk01
SQL to be run once at build
sql/ beside the server's etc/ directory, numbered in running order
4. General rules
Rule
Text
G-1
A configuration bundle has one directory per server, named for the server, holding each file at its full path.
G-2
Each file starts with a comment giving server, purpose, author, and date. A value that was calculated has a
comment showing how.
G-3
No passwords, keys, or hashes in a bundle. Write __VAULT:name__ where one belongs; the loader fills it in.
G-4
Servers run in UTC. A job tied to terminal hours must keep to the Los Angeles clock in summer and winter.
G-5
Timed jobs are systemd timers, not cron.
G-6
Traffic between VLANs is encrypted and the server's certificate is checked against its name. Traffic inside a
VLAN may be clear.
G-7
VRRP router IDs are unique within a VLAN. Take a free one from the hosts and network workbook.

--- page 2 of 2 ---
CBT-STD-022 v3.2   Linux Server Standard
2
5. PostgreSQL rules
Rule
Text
DB-1
shared_buffers is 25 percent of installed memory. huge_pages is on, not try. The server reserves enough 2
MB pages at boot for PostgreSQL's whole shared memory on that server and no more than 10 percent
beyond it.
DB-2
checkpoint_timeout is 15 minutes and checkpoint_completion_target 0.9. Checkpoints start on time, not
because WAL has filled max_wal_size, including at the busiest hour of the month.
DB-3
max_wal_size plus the most WAL that can be held back for standbys is at most 85 percent of the WAL
filesystem.
DB-4
max_connections covers the sum of every pool limit that could be pointed at the server at one time, plus 20 for
administration, backup, and monitoring, plus superuser_reserved_connections, which is 5. Count the limits as
configured, not the use expected.
DB-5
work_mem for the server as a whole is low enough that max_connections x 2 x work_mem is within 25
percent of installed memory.
DB-6
max_worker_processes equals the number of physical CPU cores in the server. max_parallel_workers is half
of it and max_parallel_workers_per_gather is 4.
DB-7
Every replication connection gives the server's short host name, exactly as in the hosts workbook, as
application_name. Monitoring depends on it.
DB-8
Remote sign-in is by TLS with scram-sha-256. pg_hba.conf names each role and address; no catch-all lines.
DB-9
Each standby has its own replication slot. The limit on WAL kept for a slot is always set.
DB-10
WAL is archived by pgBackRest from whichever server is primary.
6. Roles that exist on every database
replicator for streaming replication, pgbackrest (local only), pgmon for the monitoring agent (local only),
and dba. Application roles are created by the application's installer with no settings attached.
7. Revisions
Version
Date
Change
3.2
03/02/2026
DB-4 rewritten after the billing outage in January. DB-9 added.
3.1
10/14/2025
Timers replace cron.
3.0
06/09/2025
RHEL 9.
```

## RE\_Lane\_count\_and\_Monday\_mornings.eml

[Open the file](inputs/RE_Lane_count_and_Monday_mornings.eml) · email, 2 KB

```
From: Glenda Miller <gmiller@cabrillobasinterminals.com>
To: Joshua Boudreaux <jboudreaux@cabrillobasinterminals.com>, Maxine Carroll <mcarroll@cabrillobasinterminals.com>
Cc: Luis Gardner <lgardner@cabrillobasinterminals.com>, Tyler Haddad <thaddad@cabrillobasinterminals.com>, Gloria Larson <glarson@cabrillobasinterminals.com>
Date: Tue, 07 Jul 2026 15:48:22 -0700
Subject: RE: Lane count and Monday mornings

Josh, yes, agreed. Please build for all the lanes from day one, Gate 4
included. I will fix the number in the functional spec the next time I
reissue it, no need to hold anything for that.

On the deaf lanes, Gloria's crew logged it again this week. I have no
objection to anything that makes it stop. Merrow support closed our ticket
as "not reproduced".

Glenda Miller
Application Owner, Gate and Yard Systems

-----Original Message-----
From: Joshua Boudreaux
Sent: Tuesday, July 7, 2026 11:20 AM
To: Glenda Miller; Maxine Carroll
Cc: Luis Gardner; Tyler Haddad; Gloria Larson
Subject: Lane count and Monday mornings

Hi both,

Two things while the new servers are being set up.

1. The spec says 38 lanes. Gate 4 opens Monday, August 17 with six more
(four in, two out), and I would hate to be touching servers again three
weeks after cutover. Can we set it up for all of them now?

2. On the pilot, some lanes go deaf after a slow stretch. It is nearly
always Monday at the 6:00 queue, sometimes after a holiday. The lane shows
green, the truck pulls up, OCR reads the plate, and the arm never gets the
word. Tyler restarts the lane service and it is fine for the rest of the
week. It was lanes 31, 32, and 36 this Monday. The busy lanes have never
done it. Twelve trucks backed onto the street before anyone noticed.

Everything else on the pilot has been a pleasure, honestly. The crew likes it.

Thanks,
Josh

Joshua Boudreaux
Gate Operations Manager, Cabrillo Basin Terminals
```

## TG-FS-014\_Server\_Functional\_Spec\_v1.4.docx

[Open the file](inputs/TG-FS-014_Server_Functional_Spec_v1.4.docx) · Word document, 41 KB

#### TideGate Production Servers: Functional Specification

| **Document** | **TG-FS-014**                                                                                                           |
|--------------|-------------------------------------------------------------------------------------------------------------------------|
| Version      | 1.4, issued June 26, 2026                                                                                               |
| Owner        | Glenda Miller, Gate and Yard Systems                                                                                    |
| Reviewed by  | Maxine Carroll (Infrastructure), Luis Gardner (Databases), Joshua Boudreaux (Gate Operations), Priya Ivanova (Networks) |
| Build window | July 20 to 24, 2026. Cutover Sunday, July 26, 2026                                                                      |
| Related      | Merrow TideGate 7.4 Server Configuration Guide; CBT-STD-022 Linux Server Standard; hosts and network workbook           |

##### 1. Purpose

TideGate replaces the old gate system (GTOS) at our San Pedro terminal. It decides whether a truck may enter, tells the lane arm to lift, records the interchange, and feeds the yard dashboards. When it is down, trucks stop on the street and the labor we have ordered stands idle. This document says what the production servers must do. It does not say how to set them up.

TideGate has run as a pilot on two borrowed GTOS servers since May. Measurements quoted here were taken on that pilot in June 2026.

##### 2. The servers

The design was settled in May and the hosts are racked. Two load balancers (gw-lb01, gw-lb02) share one address for the gate. Three application servers (gw-app01, gw-app02, gw-app03) each run every TideGate service and their own PgBouncer. PostgreSQL 16 runs on gw-db01, gw-db02, and gw-db03 with streaming replication. gw-bk01 is the existing backup repository. Users and lane equipment reach the load balancers; only the application servers reach the databases.

##### 3. Terms

| **Term**         | **Meaning here**                                                                                                                                  |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| Gate transaction | A change written by the web, lane, or scheduler services. It is acknowledged when the truck, clerk, or lane equipment has been told it succeeded. |
| Sighting         | A row written by the ingest service: an OCR image index entry or an equipment position. Another arrives a few seconds later.                      |
| Duty engineer    | The Infrastructure on-call person, who follows the dbswitch runbook to promote a database server and move the two database addresses.             |
| San Pedro        | The terminal, including the Admin Building, Gate 2, and the Berth 206 warehouse.                                                                  |
| Phoenix          | The leased cage where gw-db03 stands, and the circuit to it.                                                                                      |

##### 4. Requirements

All times are Los Angeles wall-clock times and hold all year.

##### 4.1 Gate address and application servers

| **No.**   | **Requirement**                                                                                                                                                                  | **Owner**       |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **FS-01** | Everything is reached at https://gate.cabrillobasinterminals.com on port 443, TLS 1.2 or later. Plain HTTP is not offered.                                                       | Infrastructure  |
| **FS-02** | Carry 1,900 web requests in progress at once and up to 6,500 open client connections. These figures already include growth.                                                      | Gate Systems    |
| **FS-03** | Any one application server may be out at the busiest hour. The other two carry the whole load, all lanes included, without turning work away.                                    | Gate Systems    |
| **FS-04** | An application server that stops answering gets no new work after 10 seconds. Lanes attached to it are attached to another server within 20 seconds.                             | Gate Operations |
| **FS-05** | If the load balancer holding the gate address fails, the other holds it within 5 seconds. A load balancer whose HAProxy is not running counts as failed.                         | Infrastructure  |
| **FS-06** | Once the gate address has moved it stays where it is until a person moves it or that load balancer fails in turn. Lanes drop for a moment at every move, and one move is enough. | Gate Operations |
| **FS-07** | 38 lanes: 24 in, 14 out.                                                                                                                                                         | Gate Operations |
| **FS-08** | A lane that has had no trucks for up to 72 hours works for the first truck that arrives.                                                                                         | Gate Operations |

##### 4.2 Database service

| **No.**   | **Requirement**                                                                                                                                   | **Owner**      |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| **FS-10** | gw-db01 is the primary in normal running. gw-db02 is its standby in San Pedro and gw-db03 its standby in Phoenix.                                 | Databases      |
| **FS-11** | Promotion is done by the duty engineer. Nothing promotes itself. If gw-db01 fails, gw-db02 is promoted.                                           | Databases      |
| **FS-12** | When gw-db01 fails, every gate transaction already acknowledged is present on gw-db02.                                                            | Databases      |
| **FS-13** | Losing gw-db02, or losing Phoenix, delays gate transactions by no more than 20 seconds, once. They then carry on, still held on two servers.      | Databases      |
| **FS-14** | Sightings never wait for another database server. Up to 5 seconds of them may be lost.                                                            | Gate Systems   |
| **FS-15** | The primary never stops, and never stops taking writes, because a standby or the circuit to Phoenix is away.                                      | Databases      |
| **FS-16** | FS-12 to FS-15 apply in the same way while gw-db02 is the primary. The duty engineer does not edit configuration files during a promotion.        | Databases      |
| **FS-17** | If San Pedro is lost altogether, gw-db03 is promoted and runs alone.                                                                              | Infrastructure |
| **FS-18** | Phoenix may be cut off for up to 12 hours on any day of the month. When it returns, gw-db03 catches up without being copied again from the start. | Databases      |

##### 4.3 Dashboards and reports

| **No.**   | **Requirement**                                                                                                                                                                     | **Owner**       |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **FS-20** | Dashboards (tg_dash) and reports (tg_report) use the read-only address, which is normally on gw-db02. If only one San Pedro database server is in service, it holds both addresses. | Databases       |
| **FS-21** | Dashboards are never more than 60 seconds behind the primary, including while reports run.                                                                                          | Gate Operations |
| **FS-22** | Reports finish; they are not cancelled by the database. Up to 12 run at once.                                                                                                       | Gate Operations |
| **FS-23** | The night report pack starts at 03:05, after the night gate, and is in mailboxes by 05:30.                                                                                          | Gate Operations |

##### 4.4 Load and growth

| **No.**   | **Requirement**                                                                                                                                                                                           | **Owner**    |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| **FS-25** | Size for June 2026 as measured plus 35 percent. This applies to transaction rates, WAL, and the run times of nightly jobs. It does not apply to the number of lanes or to the figures in FS-02 and FS-22. | Gate Systems |
| **FS-26** | Connection pools are sized by the method in section 4 of the vendor guide.                                                                                                                                | Databases    |

##### 4.5 Backup and nightly work

| **No.**   | **Requirement**                                                                                                                                                      | **Owner**       |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **FS-30** | Backups go to gw-bk01: a full each week, a differential on the other days, WAL continuously.                                                                         | Databases       |
| **FS-31** | On any day, the database can be restored to any moment in the 14 days before.                                                                                        | Databases       |
| **FS-32** | Backups are read from a standby while one is available. The daily backup does not overlap the night report pack and has finished before the day gate opens at 07:00. | Databases       |
| **FS-33** | Jobs that need the gates closed are finished before the truck queue forms at 06:00.                                                                                  | Gate Operations |

##### 5. Out of scope

Network and host firewall rules, operating system hardening, certificates, the dbswitch runbook itself, monitoring, data migration from the pilot, and an application tier in Phoenix.

##### 6. Version history

| **Version** | **Date**   | **Change**                                                                                       |
|-------------|------------|--------------------------------------------------------------------------------------------------|
| 1.4         | 06/26/2026 | FS-14 added after pilot review. FS-18 raised from 4 hours to 12 after the May 29 circuit outage. |
| 1.3         | 06/12/2026 | Third application server. FS-03 reworded.                                                        |
| 1.2         | 05/29/2026 | FS-06 added at Gate Operations' request.                                                         |
| 1.1         | 05/15/2026 | Phoenix standby confirmed.                                                                       |
| 1.0         | 05/04/2026 | First issue.                                                                                     |

## TideGate\_7.4\_Server\_Configuration\_Guide.pdf

[Open the file](inputs/TideGate_7.4_Server_Configuration_Guide.pdf) · PDF, 12 KB

```
--- page 1 of 5 ---
TideGate 7.4
Server Configuration Guide
Document 74-210, revision C, April 2026
For system administrators installing TideGate on their own servers.
Merrow Marine Systems, Tacoma, Washington

--- page 2 of 5 ---
Merrow Marine Systems   TideGate 7.4 Server Configuration Guide   Document 74-210 rev C
2
1. The services
TideGate 7.4 is seven services that share one PostgreSQL database. Every application server runs all seven.
Each service signs in to the database with its own role, always through the PgBouncer on the same host, at
127.0.0.1 port 6432.
Service
Role
What it does
Listens on
tg-web
tg_web
Clerk screens, trucker kiosks, handheld API, and the
administration pages
8080, HTTP
tg-lane
tg_lane
Holds one WebSocket to each lane controller and tells the
arm what to do
8090, WebSocket at
/ws/lane/
tg-ingest
tg_ingest
Receives OCR image index rows and equipment positions
8091, HTTP at /ingest/
tg-sched
tg_sched
Runs timed jobs on one server at a time
none
tg-report
tg_report
Builds and mails reports in the background. Reads only
none
tg-dash
tg_dash
Yard dashboards. Reads only
8092, HTTP at /dash/
tg-health
none
Says whether this server is fit to take work
8099, HTTP at
/healthz/ready
The load balancer must send /ws/lane/, /ingest/, and /dash/ to the ports above and everything else to tg-web.
/healthz/ready returns 200 when every service on the server is fit, and 503 when one is not or when the
server is draining. It answers within 1 second when the server is healthy.
2. Supported software
Component
Supported
Notes
Operating system
RHEL 9 and rebuilds
SELinux enforcing is supported
PostgreSQL
15, 16
Physical streaming replication only. Logical replication is not
supported
PgBouncer
1.21 to 1.23
One per application server
HAProxy
2.6 or later
Other load balancers work if they pass WebSockets
3. How each service behaves
3.1 tg-web
tg-web runs a number of worker processes, each with a fixed number of threads. A thread serves one request
at a time and opens its own database connection when the service starts. A request that finds every thread
busy waits in the worker. Most transactions are short and stand alone.
Kiosks use a long request: the server holds it open until there is something to say, for as long as
long_poll_max seconds, and then answers with an empty body. The browser asks again at once. These
requests count as requests in progress.
3.2 tg-lane
When a lane controller connects, tg-lane opens one database connection for that lane. On it the service
issues LISTEN lane_evt_<lane>, then uses the same connection both to run the lane's transactions and
to wait for notifications, until the controller disconnects. tg-web and tg-ingest wake a lane with NOTIFY.

--- page 3 of 5 ---
Merrow Marine Systems   TideGate 7.4 Server Configuration Guide   Document 74-210 rev C
3
The service sends a WebSocket ping every ws_ping seconds and the controller answers. Between trucks
nothing else passes. A controller that loses its WebSocket reconnects within 5 seconds through the load
balancer. It does not notice that the server behind a WebSocket has died until a ping goes unanswered.
A server accepts at most max_lanes lanes and answers 503 to any more.
3.3 tg-sched
tg-sched runs on every server, but only one does the work. At start each one calls
pg_try_advisory_lock(7401). The one that gets the lock is active for as long as the connection that
took it stays open; the others try again every 15 seconds. The service opens two connections, one for the
lock and one for the jobs, and the jobs use temporary tables that last from one statement to the next.
3.4 tg-ingest
Every transaction inserts a small batch of sightings. The senders keep nothing, so a slow database shows up
as dropped sightings within seconds.
3.5 tg-report and tg-dash
Both read from whatever database address they are given and work against a hot standby. tg-report opens
one connection per worker and runs one report on each. A report is a single long query. Reports read
lane_event, position, and ocr_image_index by way of the parent tables, and sort heavily: with less than 256
MB of work_mem they spill to disk and take about twice as long. Set that for the role, not for the server.
3.6 What all of them do
Every service runs the statement in session_init once, when it opens a database connection. Leave the
key blank if the role already carries the setting. TideGate tables live in the schemas tg, ref, and public, and
are named without a schema in the code.
The driver uses the protocol's named prepared statements, roughly 140 different ones per service.
prepared = off turns them off at a cost of 15 to 20 percent more database CPU.
4. Sizing
4.1 Application server
Run no more tg-web workers than the server has CPUs, and between 8 and 64 threads per worker, in steps
of 4. A worker takes about 420 MB plus 9 MB for each thread. Four ingest workers of 16 threads suit every
customer to date. Allow 1.5 GB for each report worker and 4 GB for everything else.
4.2 Database connections for tg-web, tg-ingest, and tg-dash
These services hold a server connection only while a transaction runs. Work out how many the whole
platform needs from the busiest 15 minutes, meaning the interval with the highest rate multiplied by hold time:
connections = transactions per second x mean hold in seconds / 0.60
              rounded up to a whole connection
The 0.60 keeps pools at 60 percent busy, where waiting stays negligible. This is a platform total. Share it over
the application servers that will be carrying the load.

--- page 4 of 5 ---
Merrow Marine Systems   TideGate 7.4 Server Configuration Guide   Document 74-210 rev C
4
4.3 Database connections for the others
Service
Connections
tg-lane
One for each attached lane
tg-sched
Two on each application server
tg-report
One for each report worker
4.4 Connections from TideGate to PgBouncer
Services open these when they start and keep them. Per server: web workers x threads, ingest workers x
threads, one per attached lane, two for tg-sched, one per report worker, and the number in the dash section.
5. tidegate.conf
One file, /etc/tidegate/tidegate.conf, on every application server. Passwords come from /etc/tidegate/pgpass
and are never in this file. Keys not listed here should be left as shipped.
Section and key
Shipped
Meaning
db / session_init
SET search_path TO tg, ref,
public
Statement run on every new database connection. May
be blank
db / prepared
on
Named prepared statements
web / workers, threads
4, 32
See 4.1
web / long_poll_max
90
Longest a kiosk request is held, in seconds. Kiosks
expect 90; do not change it
lane / max_lanes
16
Most lanes this server will accept
lane / ws_ping
240
Seconds between pings. Fixed in lane controller
firmware 3.x; do not change it
sched / timezone
host
Time zone for every time in this file. A zone name such
as America/Chicago, or host
sched / partition_roll_at
03:15
Start of the daily partition job, section 8
sched / partition_keep_days
120
Days of detail kept
report / workers
4
Reports this server runs at once. Reports are shared
among servers
report / night_pack_at
03:05
Start of the night pack
dash / connections
12
Connections tg-dash opens to PgBouncer
<service> / db_url
tidegate on 127.0.0.1:6432
Role, address, and PgBouncer database name
6. PgBouncer
A sample file ships with the product (pgbouncer.ini.sample). It suits a single evaluation server. You may
define as many PgBouncer databases as you like, all leading to the one TideGate database, and point each
service at its own by changing the name at the end of db_url.

--- page 5 of 5 ---
Merrow Marine Systems   TideGate 7.4 Server Configuration Guide   Document 74-210 rev C
5
7. PostgreSQL
TideGate expects the following. Anything not mentioned is yours to decide.
Setting
Value
Why
max_locks_per_transaction
256
Daily partitions: one report touches several
hundred tables and indexes
jit
off
Compilation costs more than it saves
random_page_cost
1.1
Solid-state storage
idle_in_transaction_session_timeout
60s for tg_web and tg_ingest
Clears transactions left open by a crashed
worker
timezone
UTC
TideGate converts for display
shared_preload_libraries
pg_stat_statements
Used by Merrow support
8. Timed jobs
Partition job. Once a day tg-sched creates the partitions for the coming week, then runs ALTER TABLE ...
DETACH PARTITION and DROP TABLE on the ones older than partition_keep_days, for lane_event,
position, and ocr_image_index. It takes less than a minute. Gates must be closed, with at least 15 minutes
allowed after closing for the last trucks to clear. It is safe to run while vessel work and dashboards continue.
Night report pack. tg-report starts the pack at the set time and works through it with every report worker on
every server.
Housekeeping. Small deletions from session and audit tables, every 10 minutes, at any hour. Autovacuum
keeps up with it at default settings.
9. Support
Merrow Marine Systems, Tacoma, WA. Support line open 24 hours. Please have the output of tgctl
support-bundle ready.
```

## gtos-db1\_wal\_lsn\_june2026.csv

[Open the file](inputs/gtos-db1_wal_lsn_june2026.csv) · CSV table, 113 KB

| sampled\_at\_utc | server | pg\_current\_wal\_lsn |
|---|---|---|
| 2026-06-01 00:00:01 | gtos-db1 | 5A3/1C40A2F8 |
| 2026-06-01 00:15:03 | gtos-db1 | 5A3/304EFC28 |
| 2026-06-01 00:30:03 | gtos-db1 | 5A3/4375BAC0 |
| 2026-06-01 00:45:02 | gtos-db1 | 5A3/587DCB20 |
| 2026-06-01 01:00:01 | gtos-db1 | 5A3/6E48EB58 |
| 2026-06-01 01:15:02 | gtos-db1 | 5A3/82587388 |
| 2026-06-01 01:30:02 | gtos-db1 | 5A3/95687D60 |
| 2026-06-01 01:45:03 | gtos-db1 | 5A3/A9F6AD08 |
| 2026-06-01 02:00:01 | gtos-db1 | 5A3/BD4A91B0 |
| 2026-06-01 02:15:02 | gtos-db1 | 5A3/D2AEEEB0 |
| 2026-06-01 02:30:02 | gtos-db1 | 5A3/E608AB78 |
| 2026-06-01 02:45:03 | gtos-db1 | 5A3/FA372368 |
| 2026-06-01 03:00:02 | gtos-db1 | 5A4/EDF2CE0 |
| 2026-06-01 03:15:01 | gtos-db1 | 5A4/241376F0 |
| 2026-06-01 03:30:03 | gtos-db1 | 5A4/3856BC10 |
| 2026-06-01 03:45:03 | gtos-db1 | 5A4/4D194668 |
| 2026-06-01 04:00:01 | gtos-db1 | 5A4/613F4D10 |
| 2026-06-01 04:15:03 | gtos-db1 | 5A4/75889748 |
| 2026-06-01 04:30:02 | gtos-db1 | 5A4/8ACBA790 |
| 2026-06-01 04:45:02 | gtos-db1 | 5A4/9FB38210 |
| 2026-06-01 05:00:01 | gtos-db1 | 5A4/B463F448 |
| 2026-06-01 05:15:01 | gtos-db1 | 5A4/C7B99708 |
| 2026-06-01 05:30:03 | gtos-db1 | 5A4/DBAB0278 |
| 2026-06-01 05:45:02 | gtos-db1 | 5A4/EF7B22C8 |
| 2026-06-01 06:00:01 | gtos-db1 | 5A5/3E7CF28 |
| 2026-06-01 06:15:02 | gtos-db1 | 5A5/18A5A6C0 |
| 2026-06-01 06:30:01 | gtos-db1 | 5A5/2C3A8738 |
| 2026-06-01 06:45:01 | gtos-db1 | 5A5/41C60088 |
| 2026-06-01 07:00:02 | gtos-db1 | 5A5/565132C0 |
| 2026-06-01 07:30:03 | gtos-db1 | 5A5/B5E5E488 |
| 2026-06-01 07:45:03 | gtos-db1 | 5A5/E3E24BD0 |
| 2026-06-01 08:00:02 | gtos-db1 | 5A6/15CBBFC8 |
| 2026-06-01 08:15:02 | gtos-db1 | 5A6/465A32E0 |
| 2026-06-01 08:30:02 | gtos-db1 | 5A6/739A9918 |
| 2026-06-01 08:45:01 | gtos-db1 | 5A6/A3C1CBF8 |
| 2026-06-01 09:00:01 | gtos-db1 | 5A6/D2C0E9F0 |
| 2026-06-01 09:15:01 | gtos-db1 | 5A7/158F840 |
| 2026-06-01 09:30:02 | gtos-db1 | 5A7/3341A498 |
| 2026-06-01 09:45:02 | gtos-db1 | 5A7/62929660 |
| 2026-06-01 10:00:02 | gtos-db1 | 5A7/951B18B8 |
| 2026-06-01 10:15:01 | gtos-db1 | 5A7/D4A42200 |
| 2026-06-01 10:30:01 | gtos-db1 | 5A8/15F40BD8 |
| 2026-06-01 10:45:01 | gtos-db1 | 5A8/5BE974C8 |
| 2026-06-01 11:00:01 | gtos-db1 | 5A8/A24D74F8 |
| 2026-06-01 11:15:02 | gtos-db1 | 5A8/E1621630 |
| 2026-06-01 11:30:01 | gtos-db1 | 5A9/22B71888 |
| 2026-06-01 11:45:02 | gtos-db1 | 5A9/5408FC68 |
| 2026-06-01 12:00:03 | gtos-db1 | 5A9/81E12C68 |
| 2026-06-01 12:15:03 | gtos-db1 | 5A9/B1971A70 |
| 2026-06-01 12:30:02 | gtos-db1 | 5A9/E2C58220 |
| 2026-06-01 12:45:03 | gtos-db1 | 5AA/13EBCD70 |
| 2026-06-01 13:00:02 | gtos-db1 | 5AA/46605C88 |
| 2026-06-01 13:15:02 | gtos-db1 | 5AA/BB9E7C60 |
| 2026-06-01 13:30:01 | gtos-db1 | 5AB/357BA588 |
| 2026-06-01 13:45:01 | gtos-db1 | 5AB/B3A73398 |
| 2026-06-01 14:00:03 | gtos-db1 | 5AC/2D0F4FC8 |
| 2026-06-01 14:15:01 | gtos-db1 | 5AD/58DAD278 |
| 2026-06-01 14:30:02 | gtos-db1 | 5AE/86E267F8 |
| 2026-06-01 14:45:02 | gtos-db1 | 5AF/A7018DD8 |

… (2,641 more rows in the original file)

## gtos-lb1\_current\_configs.txt

[Open the file](inputs/gtos-lb1_current_configs.txt) · text, 2 KB

```
# Pulled from gtos-lb1 by thaddad, 2026-07-02 16:12 PDT
# Old gate pair, VLAN 110. Same files on gtos-lb2 except where marked.

===== /etc/keepalived/keepalived.conf =====
global_defs {
    router_id gtos-lb1                 # gtos-lb2 on the other
    script_user root
    enable_script_security
}

vrrp_script chk_haproxy {
    script "/usr/bin/systemctl is-active --quiet haproxy"
    interval 5
    fall 2
    rise 2
    weight -60
}

vrrp_instance GATE {
    state MASTER                       # BACKUP on gtos-lb2
    interface ens160
    virtual_router_id 51
    priority 150                       # 100 on gtos-lb2
    advert_int 1
    authentication {
        auth_type PASS
        auth_pass ********
    }
    virtual_ipaddress {
        10.11.10.5/24 dev ens160
    }
    track_script {
        chk_haproxy
    }
}

===== /etc/haproxy/haproxy.cfg =====
global
    log /dev/log local0
    chroot /var/lib/haproxy
    stats socket /var/lib/haproxy/stats mode 660 level admin
    user haproxy
    group haproxy
    daemon
    maxconn 4000
    ssl-default-bind-options ssl-min-ver TLSv1.2

defaults
    log global
    mode http
    option httplog
    option dontlognull
    option forwardfor
    option redispatch
    retries 2
    timeout connect 5s
    timeout client 50s
    timeout server 50s

frontend gate_https
    bind 10.11.10.5:443 ssl crt /etc/pki/tls/haproxy/gate.pem
    http-request set-header X-Forwarded-Proto https
    default_backend gtos_web

backend gtos_web
    balance roundrobin
    option httpchk GET /status
    http-check expect status 200
    default-server inter 10s fall 3 rise 2
    server gtos-app1 10.11.10.21:8080 check
    server gtos-app2 10.11.10.22:8080 check

listen stats
    bind 10.11.10.11:8404
    stats enable
    stats uri /
    http-request use-service prometheus-exporter if { path /metrics }

===== /etc/sysctl.d/90-gtos.conf =====
net.ipv4.ip_nonlocal_bind = 1
net.core.somaxconn = 4096
```

## hostfacts\_2026-07-08.txt

[Open the file](inputs/hostfacts_2026-07-08.txt) · text, 11 KB

```
Host facts for the TideGate build
Collected by T. Haddad, Wednesday, July 8, 2026, base image 2026.06, nothing TideGate-specific applied yet.
Clocks: chrony in sync on all hosts, time zone UTC per CBT-STD-022.
Service software is installed, with package default files, and disabled.

################ gw-lb01 ################
$ hostnamectl --static; nproc; free -h | sed -n 2p; df -h / /var | tail -2
gw-lb01
4
Mem:            7.5Gi       1.1Gi       6.0Gi       9.0Mi       0.6Gi       6.4Gi
/dev/mapper/rhel-root   50G  5.2G   45G  11% /
/dev/mapper/rhel-var    60G  2.2G   58G   4% /var

$ rpm -q haproxy keepalived
haproxy28-2.8.18-1.el9.x86_64
keepalived-2.2.8-6.el9.x86_64

$ systemctl show haproxy -p LimitNOFILESoft -p LimitNOFILE
LimitNOFILE=524288
LimitNOFILESoft=1024

$ sysctl net.core.somaxconn net.ipv4.ip_nonlocal_bind net.ipv4.ip_local_port_range net.ipv4.tcp_keepalive_time
net.core.somaxconn = 4096
net.ipv4.ip_nonlocal_bind = 0
net.ipv4.ip_local_port_range = 32768	60999
net.ipv4.tcp_keepalive_time = 7200

################ gw-lb02 ################
$ hostnamectl --static; nproc; free -h | sed -n 2p; df -h / /var | tail -2
gw-lb02
4
Mem:            7.5Gi       1.1Gi       6.0Gi       9.0Mi       0.6Gi       6.4Gi
/dev/mapper/rhel-root   50G  5.2G   45G  11% /
/dev/mapper/rhel-var    60G  2.2G   58G   4% /var

$ rpm -q haproxy keepalived
haproxy28-2.8.18-1.el9.x86_64
keepalived-2.2.8-6.el9.x86_64

$ systemctl show haproxy -p LimitNOFILESoft -p LimitNOFILE
LimitNOFILE=524288
LimitNOFILESoft=1024

$ sysctl net.core.somaxconn net.ipv4.ip_nonlocal_bind net.ipv4.ip_local_port_range net.ipv4.tcp_keepalive_time
net.core.somaxconn = 4096
net.ipv4.ip_nonlocal_bind = 0
net.ipv4.ip_local_port_range = 32768	60999
net.ipv4.tcp_keepalive_time = 7200

################ gw-app01 ################
$ hostnamectl --static; nproc; free -h | sed -n 2p; df -h / /var | tail -2
gw-app01
16
Mem:             62Gi       1.4Gi        59Gi       9.0Mi       1.8Gi        60Gi
/dev/mapper/rhel-root   50G  5.2G   45G  11% /
/dev/mapper/rhel-var    60G  2.2G   58G   4% /var

$ rpm -q pgbouncer tidegate
pgbouncer-1.22.1-42PGDG.rhel9.x86_64
tidegate-7.4.2-1.el9.x86_64

$ systemctl show pgbouncer -p LimitNOFILESoft -p LimitNOFILE
LimitNOFILE=524288
LimitNOFILESoft=1024

$ sysctl net.core.somaxconn net.ipv4.ip_nonlocal_bind net.ipv4.ip_local_port_range net.ipv4.tcp_keepalive_time
net.core.somaxconn = 4096
net.ipv4.ip_nonlocal_bind = 0
net.ipv4.ip_local_port_range = 32768	60999
net.ipv4.tcp_keepalive_time = 7200

################ gw-app02 ################
$ hostnamectl --static; nproc; free -h | sed -n 2p; df -h / /var | tail -2
gw-app02
16
Mem:             62Gi       1.4Gi        59Gi       9.0Mi       1.8Gi        60Gi
/dev/mapper/rhel-root   50G  5.2G   45G  11% /
/dev/mapper/rhel-var    60G  2.2G   58G   4% /var

$ rpm -q pgbouncer tidegate
pgbouncer-1.22.1-42PGDG.rhel9.x86_64
tidegate-7.4.2-1.el9.x86_64

$ systemctl show pgbouncer -p LimitNOFILESoft -p LimitNOFILE
LimitNOFILE=524288
LimitNOFILESoft=1024

$ sysctl net.core.somaxconn net.ipv4.ip_nonlocal_bind net.ipv4.ip_local_port_range net.ipv4.tcp_keepalive_time
net.core.somaxconn = 4096
net.ipv4.ip_nonlocal_bind = 0
net.ipv4.ip_local_port_range = 32768	60999
net.ipv4.tcp_keepalive_time = 7200

################ gw-app03 ################
$ hostnamectl --static; nproc; free -h | sed -n 2p; df -h / /var | tail -2
gw-app03
16
Mem:             62Gi       1.4Gi        59Gi       9.0Mi       1.8Gi        60Gi
/dev/mapper/rhel-root   50G  5.2G   45G  11% /
/dev/mapper/rhel-var    60G  2.2G   58G   4% /var

$ rpm -q pgbouncer tidegate
pgbouncer-1.22.1-42PGDG.rhel9.x86_64
tidegate-7.4.2-1.el9.x86_64

$ systemctl show pgbouncer -p LimitNOFILESoft -p LimitNOFILE
LimitNOFILE=524288
LimitNOFILESoft=1024

$ sysctl net.core.somaxconn net.ipv4.ip_nonlocal_bind net.ipv4.ip_local_port_range net.ipv4.tcp_keepalive_time
net.core.somaxconn = 4096
net.ipv4.ip_nonlocal_bind = 0
net.ipv4.ip_local_port_range = 32768	60999
net.ipv4.tcp_keepalive_time = 7200

################ gw-db01 ################
$ hostnamectl --static; date; uptime -p
gw-db01
Wed Jul  8 17:21:09 UTC 2026
up 5 days, 2 hours, 21 minutes

$ lscpu | egrep 'Model name|^CPU\(s\)|Thread|Core|Socket|NUMA'
CPU(s):                             64
Model name:                         Intel(R) Xeon(R) Gold 6526Y
Thread(s) per core:                 2
Core(s) per socket:                 16
Socket(s):                          2
NUMA node(s):                       2
NUMA node0 CPU(s):                  0-15,32-47
NUMA node1 CPU(s):                  16-31,48-63

$ free -h
               total        used        free      shared  buff/cache   available
Mem:           251Gi       2.6Gi       246Gi        12Mi       3.1Gi       249Gi
Swap:          8.0Gi          0B       8.0Gi

$ df -hT -x tmpfs -x devtmpfs
Filesystem                 Type  Size  Used Avail Use% Mounted on
/dev/mapper/rhel-root      xfs    70G  6.1G   64G   9% /
/dev/nvme4n1p2                  xfs   1.0G  412M  613M  41% /boot
/dev/mapper/rhel-var       xfs   100G  3.9G   97G   4% /var
/dev/mapper/vgdata-pgdata  xfs   7.0T   50G  6.9T   1% /pgdata
/dev/md127                   xfs   446G  3.2G  443G   2% /pgwal

$ ls -ld /pgdata/16 /pgwal/16; ls /pgdata/16
drwx------. 2 postgres postgres 6 Jul  3 15:40 /pgdata/16
drwx------. 2 postgres postgres 6 Jul  3 15:40 /pgwal/16

$ rpm -q postgresql16-server pgbackrest
postgresql16-server-16.13-1PGDG.rhel9.x86_64
pgbackrest-2.54.2-1PGDG.rhel9.x86_64

$ grep -i huge /proc/meminfo; cat /sys/kernel/mm/transparent_hugepage/enabled
AnonHugePages:         0 kB
HugePages_Total:       0
HugePages_Free:        0
HugePages_Rsvd:        0
Hugepagesize:       2048 kB
always madvise [never]

$ sysctl vm.overcommit_memory vm.overcommit_ratio vm.swappiness vm.dirty_background_ratio vm.dirty_ratio net.ipv4.tcp_keepalive_time
vm.overcommit_memory = 0
vm.overcommit_ratio = 50
vm.swappiness = 60
vm.dirty_background_ratio = 10
vm.dirty_ratio = 20
net.ipv4.tcp_keepalive_time = 7200

################ gw-db02 ################
$ hostnamectl --static; date; uptime -p
gw-db02
Wed Jul  8 17:23:09 UTC 2026
up 5 days, 2 hours, 23 minutes

$ lscpu | egrep 'Model name|^CPU\(s\)|Thread|Core|Socket|NUMA'
CPU(s):                             64
Model name:                         Intel(R) Xeon(R) Gold 6526Y
Thread(s) per core:                 2
Core(s) per socket:                 16
Socket(s):                          2
NUMA node(s):                       2
NUMA node0 CPU(s):                  0-15,32-47
NUMA node1 CPU(s):                  16-31,48-63

$ free -h
               total        used        free      shared  buff/cache   available
Mem:           251Gi       2.6Gi       246Gi        12Mi       3.1Gi       249Gi
Swap:          8.0Gi          0B       8.0Gi

$ df -hT -x tmpfs -x devtmpfs
Filesystem                 Type  Size  Used Avail Use% Mounted on
/dev/mapper/rhel-root      xfs    70G  6.1G   64G   9% /
/dev/nvme4n1p2                  xfs   1.0G  412M  613M  41% /boot
/dev/mapper/rhel-var       xfs   100G  3.9G   97G   4% /var
/dev/mapper/vgdata-pgdata  xfs   7.0T   50G  6.9T   1% /pgdata
/dev/md127                   xfs   446G  3.2G  443G   2% /pgwal

$ ls -ld /pgdata/16 /pgwal/16; ls /pgdata/16
drwx------. 2 postgres postgres 6 Jul  3 15:40 /pgdata/16
drwx------. 2 postgres postgres 6 Jul  3 15:40 /pgwal/16

$ rpm -q postgresql16-server pgbackrest
postgresql16-server-16.13-1PGDG.rhel9.x86_64
pgbackrest-2.54.2-1PGDG.rhel9.x86_64

$ grep -i huge /proc/meminfo; cat /sys/kernel/mm/transparent_hugepage/enabled
AnonHugePages:         0 kB
HugePages_Total:       0
HugePages_Free:        0
HugePages_Rsvd:        0
Hugepagesize:       2048 kB
always madvise [never]

$ sysctl vm.overcommit_memory vm.overcommit_ratio vm.swappiness vm.dirty_background_ratio vm.dirty_ratio net.ipv4.tcp_keepalive_time
vm.overcommit_memory = 0
vm.overcommit_ratio = 50
vm.swappiness = 60
vm.dirty_background_ratio = 10
vm.dirty_ratio = 20
net.ipv4.tcp_keepalive_time = 7200

################ gw-db03 ################
$ hostnamectl --static; date; uptime -p
gw-db03
Wed Jul  8 17:26:09 UTC 2026
up 5 days, 2 hours, 26 minutes

$ lscpu | egrep 'Model name|^CPU\(s\)|Thread|Core|Socket|NUMA'
CPU(s):                             32
Model name:                         Intel(R) Xeon(R) Gold 6234 CPU @ 3.30GHz
Thread(s) per core:                 2
Core(s) per socket:                 8
Socket(s):                          2
NUMA node(s):                       2
NUMA node0 CPU(s):                  0-7,16-23
NUMA node1 CPU(s):                  8-15,24-31

$ free -h
               total        used        free      shared  buff/cache   available
Mem:           125Gi       2.6Gi       120Gi        12Mi       3.1Gi       122Gi
Swap:          8.0Gi          0B       8.0Gi

$ df -hT -x tmpfs -x devtmpfs
Filesystem                 Type  Size  Used Avail Use% Mounted on
/dev/mapper/rhel-root      xfs    70G  6.1G   64G   9% /
/dev/nvme2n1p2                  xfs   1.0G  412M  613M  41% /boot
/dev/mapper/rhel-var       xfs   100G  3.9G   97G   4% /var
/dev/mapper/vgdata-pgdata  xfs   3.5T   50G  3.5T   1% /pgdata
/dev/md126                   xfs   223G  1.6G  222G   2% /pgwal

$ ls -ld /pgdata/16 /pgwal/16; ls /pgdata/16
drwx------. 2 postgres postgres 6 Jul  3 15:40 /pgdata/16
drwx------. 2 postgres postgres 6 Jul  3 15:40 /pgwal/16

$ rpm -q postgresql16-server pgbackrest
postgresql16-server-16.13-1PGDG.rhel9.x86_64
pgbackrest-2.54.2-1PGDG.rhel9.x86_64

$ grep -i huge /proc/meminfo; cat /sys/kernel/mm/transparent_hugepage/enabled
AnonHugePages:         0 kB
HugePages_Total:       0
HugePages_Free:        0
HugePages_Rsvd:        0
Hugepagesize:       2048 kB
always madvise [never]

$ sysctl vm.overcommit_memory vm.overcommit_ratio vm.swappiness vm.dirty_background_ratio vm.dirty_ratio net.ipv4.tcp_keepalive_time
vm.overcommit_memory = 0
vm.overcommit_ratio = 50
vm.swappiness = 60
vm.dirty_background_ratio = 10
vm.dirty_ratio = 20
net.ipv4.tcp_keepalive_time = 7200

################ gw-bk01 ################
$ df -h /backup; rpm -q pgbackrest; ls /etc/pgbackrest/conf.d
Filesystem      Size  Used Avail Use% Mounted on
/dev/md0         44T   21T   23T  48% /backup
pgbackrest-2.54.2-1PGDG.rhel9.x86_64
billing.conf  gtos.conf  hrpay.conf
$ cat /etc/pgbackrest/pgbackrest.conf
[global]
repo1-path=/backup/pgbackrest
repo1-cipher-type=aes-256-cbc
repo1-cipher-pass=********
log-level-console=warn
log-level-file=detail
process-max=6
compress-type=zst
start-fast=y
$ systemctl list-timers --all | grep -i pgb
(none; the old stanzas run from cron)

################ network ################
$ ping -c 200 -i 0.2 -q 10.41.20.12        (from gw-db01)
rtt min/avg/max/mdev = 0.118/0.164/0.391/0.031 ms
$ ping -c 200 -i 0.2 -q 10.91.20.13        (from gw-db01)
rtt min/avg/max/mdev = 12.412/12.873/14.960/0.342 ms
SSH keys exchanged both ways: postgres on gw-db01/02/03 with pgbackrest on gw-bk01.
```

## pgbouncer.ini.sample

[Open the file](inputs/pgbouncer.ini.sample) · SAMPLE file, 1 KB

```
;; pgbouncer.ini - sample shipped with TideGate 7.4.2
;; Single-server evaluation install. Adjust for production.

[databases]
tidegate = host=127.0.0.1 port=5432 dbname=tidegate

[pgbouncer]
listen_addr = 127.0.0.1
listen_port = 6432
unix_socket_dir = /run/pgbouncer
auth_type = scram-sha-256
auth_file = /etc/pgbouncer/userlist.txt
admin_users = pgb_admin
stats_users = pgb_stats

pool_mode = transaction
default_pool_size = 20
reserve_pool_size = 5
max_client_conn = 400
ignore_startup_parameters = extra_float_digits

server_tls_sslmode = prefer
server_reset_query = DISCARD ALL

logfile = /var/log/pgbouncer/pgbouncer.log
pidfile = /run/pgbouncer/pgbouncer.pid
```

## tidegate.conf.sample

[Open the file](inputs/tidegate.conf.sample) · SAMPLE file, 1 KB

```
; tidegate.conf - sample shipped with TideGate 7.4.2
; Install as /etc/tidegate/tidegate.conf, owner root:tidegate, mode 0640.
; Keys are described in section 5 of the Server Configuration Guide.

[db]
ca_file       = /etc/tidegate/ca.pem
session_init  = SET search_path TO tg, ref, public
prepared      = on

[web]
listen        = 0.0.0.0:8080
workers       = 4
threads       = 32
long_poll_max = 90
db_url        = postgresql://tg_web@127.0.0.1:6432/tidegate

[lane]
listen        = 0.0.0.0:8090
max_lanes     = 16
ws_ping       = 240
db_url        = postgresql://tg_lane@127.0.0.1:6432/tidegate

[ingest]
listen        = 0.0.0.0:8091
workers       = 4
threads       = 16
db_url        = postgresql://tg_ingest@127.0.0.1:6432/tidegate

[sched]
enabled             = yes
timezone            = host
partition_roll_at   = 03:15
partition_keep_days = 120
db_url              = postgresql://tg_sched@127.0.0.1:6432/tidegate

[report]
workers       = 4
night_pack_at = 03:05
db_url        = postgresql://tg_report@127.0.0.1:6432/tidegate

[dash]
listen        = 0.0.0.0:8092
connections   = 12
db_url        = postgresql://tg_dash@127.0.0.1:6432/tidegate

[log]
level         = info
target        = journald
```

## tidegate\_hosts\_and\_network\_r6.xlsx

[Open the file](inputs/tidegate_hosts_and_network_r6.xlsx) · Excel workbook, 12 KB

**Sheet: Hosts**

| TideGate production build: hosts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Infrastructure, revision 6, 07/06/2026. All hosts Red Hat Enterprise Linux 9, base image 2026.06. |   |   |   |   |   |   |   |
| Host | Role | Location | Type | CPU | RAM installed (GB) | Software | Asset tag |
| gw-lb01 | Load balancer | San Pedro, Admin Bldg MDF, rack A4 | VM | 4 vCPU | 8 | HAProxy 2.8, keepalived 2.2.8 | A-11872 |
| gw-lb02 | Load balancer | San Pedro, Gate 2 comms room, rack G1 | VM | 4 vCPU | 8 | HAProxy 2.8, keepalived 2.2.8 | A-11873 |
| gw-app01 | TideGate application | San Pedro, Admin Bldg MDF, rack A4 | VM | 16 vCPU | 64 | TideGate 7.4, PgBouncer 1.22.1 | A-11874 |
| gw-app02 | TideGate application | San Pedro, Gate 2 comms room, rack G1 | VM | 16 vCPU | 64 | TideGate 7.4, PgBouncer 1.22.1 | A-11875 |
| gw-app03 | TideGate application | San Pedro, Admin Bldg MDF, rack A5 | VM | 16 vCPU | 64 | TideGate 7.4, PgBouncer 1.22.1 | A-11876 |
| gw-db01 | Database | San Pedro, Admin Bldg MDF, rack A6 | Physical, bought 03/2026 | 2 x 16 cores | 256 | PostgreSQL 16, pgBackRest | A-11860 |
| gw-db02 | Database | San Pedro, Gate 2 comms room, rack G2 | Physical, bought 03/2026 | 2 x 16 cores | 256 | PostgreSQL 16, pgBackRest | A-11861 |
| gw-db03 | Database | Phoenix colocation, cage 14 | Physical, reused from yard planning 2021 | 2 x 8 cores | 128 | PostgreSQL 16, pgBackRest | A-09417 |
| gw-bk01 | Backup repository (existing) | San Pedro, Berth 206 warehouse, rack W1 | Physical | 1 x 12 cores | 64 | pgBackRest repository host | A-10655 |

**Sheet: Addresses**

| Address plan |   |   |   |   |   |
|---|---|---|---|---|---|
| Name | DNS name | Address | VLAN | Interface | Notes |
| gw-lb01 | gw-lb01.cbt.lan | 10.41.10.11/24 | 410 | ens192 |   |
| gw-lb02 | gw-lb02.cbt.lan | 10.41.10.12/24 | 410 | ens192 |   |
| gate (floating) | gate.cabrillobasinterminals.com | 10.41.10.10/24 | 410 | ens192 | Held by whichever load balancer is in service |
| gw-app01 | gw-app01.cbt.lan | 10.41.10.21/24 | 410 | ens192 |   |
| gw-app02 | gw-app02.cbt.lan | 10.41.10.22/24 | 410 | ens192 |   |
| gw-app03 | gw-app03.cbt.lan | 10.41.10.23/24 | 410 | ens192 |   |
| gw-db01 | gw-db01.cbt.lan | 10.41.20.11/24 | 420 | bond0 |   |
| gw-db02 | gw-db02.cbt.lan | 10.41.20.12/24 | 420 | bond0 |   |
| gwdb-rw (floating) | gwdb-rw.cbt.lan | 10.41.20.10/24 | 420 | bond0 | Primary. Moved by the dbswitch runbook, not by keepalived. Reachable from Phoenix |
| gwdb-ro (floating) | gwdb-ro.cbt.lan | 10.41.20.15/24 | 420 | bond0 | Read-only. Moved by the dbswitch runbook |
| gw-bk01 | gw-bk01.cbt.lan | 10.41.30.11/24 | 430 | bond0 |   |
| gw-db03 | gw-db03.cbt.lan | 10.91.20.13/24 | 920 | bond0 | Phoenix |

**Sheet: VLANs**

| VLANs used by TideGate |   |   |   |   |   |
|---|---|---|---|---|---|
| VLAN | Name | Subnet | Site | Multicast | Notes |
| 410 | GATE-APP | 10.41.10.0/24 | San Pedro | Blocked between access ports (NP-11) |   |
| 420 | GATE-DB | 10.41.20.0/24 | San Pedro | Blocked between access ports (NP-11) |   |
| 430 | BACKUP | 10.41.30.0/24 | San Pedro | Blocked between access ports (NP-11) |   |
| 640 | YARD-WIFI | 10.41.64.0/20 | San Pedro | Permitted | Handhelds, RTG cab tablets |
| 660 | GATEHOUSE | 10.41.80.0/22 | San Pedro | Permitted | Lane controllers, kiosks, OCR portals |
| 100 | OFFICE | 10.40.0.0/16 | San Pedro | Permitted |   |
| 920 | PHX-DB | 10.91.20.0/24 | Phoenix | Blocked between access ports (NP-11) | Reached over a leased 1 Gb/s circuit |

**Sheet: VRRP IDs**

| VRRP router IDs in use |   |   |   |
|---|---|---|---|
| One ID may be used once per VLAN. |   |   |   |
| VLAN | VRID | Used by | Purpose |
| 410 | 10 | Core routers | Default gateway |
| 410 | 41 | mdm-px01/02 | Handheld management proxy |
| 410 | 51 | gate-ocr01/02 | OCR portal relay, unicast |
| 420 | 20 | Core routers | Default gateway |
| 430 | 30 | Core routers | Default gateway |
| 110 | 51 | gtos-lb1/2 | Old gate load balancers, retire after cutover |

**Sheet: Zone firewall**

| Zone firewall policy for TideGate |   |   |   |   |   |
|---|---|---|---|---|---|
| Network Engineering, P. Ivanova, 06/30/2026. Traffic inside one VLAN does not cross the firewall. Idle sessions are removed without a reset to either end. |   |   |   |   |   |
| From zone | To zone | Service | Action | Idle session removed after (min) | Rule |
| USER (OFFICE, YARD-WIFI, GATEHOUSE) | GATE-APP | TCP 443 | Allow | 15 | TG-01 |
| GATE-APP | GATE-DB | TCP 5432 | Allow | 15 | TG-02 |
| GATE-DB | PHX-DB | TCP 5432 | Allow, both directions | 60 | TG-03 |
| GATE-DB | BACKUP | TCP 22 | Allow, both directions | 60 | TG-04 |
| PHX-DB | BACKUP | TCP 22 | Allow, both directions | 60 | TG-05 |
| MGMT | All TideGate zones | TCP 22, 9100, 9187, 8404 | Allow | 15 | TG-06 |

**Sheet: Certificates**

| Certificates already installed |   |   |   |   |
|---|---|---|---|---|
| Names on certificate | Key | Installed at | On | Expires |
| gate.cabrillobasinterminals.com | RSA 2048 | /etc/pki/tls/haproxy/gate.pem | gw-lb01, gw-lb02 | 05/18/2027 |
| gw-db01.cbt.lan, gwdb-rw.cbt.lan, gwdb-ro.cbt.lan | RSA 3072 | /etc/pki/tls/pg/server.crt and server.key | gw-db01 | 06/02/2027 |
| gw-db02.cbt.lan, gwdb-rw.cbt.lan, gwdb-ro.cbt.lan | RSA 3072 | /etc/pki/tls/pg/server.crt and server.key | gw-db02 | 06/02/2027 |
| gw-db03.cbt.lan, gwdb-rw.cbt.lan | RSA 3072 | /etc/pki/tls/pg/server.crt and server.key | gw-db03 | 06/02/2027 |
| CBT Internal Issuing CA 2 | - | /etc/pki/ca-trust/source/anchors/cbt-ca2.pem | All hosts | 01/14/2034 |

**Sheet: Revisions**

| Date | Rev | By | Change |
|---|---|---|---|
| 07/06/2026 | 6 | T. Haddad | gw-db03 SSDs replaced, WAL pair now 240 GB |
| 06/30/2026 | 5 | P. Ivanova | Zone firewall rules TG-01 to TG-06 live; VRRP list checked |
| 06/18/2026 | 4 | T. Haddad | gw-app03 added |
| 06/02/2026 | 3 | T. Haddad | Certificates issued and installed |
| 05/21/2026 | 2 | M. Carroll | Second load balancer moved to Gate 2 comms room |
| 05/11/2026 | 1 | T. Haddad | First issue |

## tidegate\_load\_and\_calendar\_june2026.xlsx

[Open the file](inputs/tidegate_load_and_calendar_june2026.xlsx) · Excel workbook, 13 KB

**Sheet: DB load by service**

| Database load by service role, GTOS pilot of TideGate 7.4, June 2026 working days |   |   |   |   |   |
|---|---|---|---|---|---|
| For each role, the 15-minute interval with the highest rate x hold that day. Source: PgBouncer SHOW STATS on gtos-app1/2. As measured, no growth added. |   |   |   |   |   |
| Date | Service role | Busiest 15 min starts (local) | Transactions per second | Mean connection hold (ms) | Writes (% of transactions) |
| 2026-06-01 | tg\_web | 07:30 | 1556 | 13.6 | 21 |
| 2026-06-01 | tg\_ingest | 07:30 | 2569 | 3.8 | 100 |
| 2026-06-01 | tg\_dash | 07:15 | 212 | 20.1 | 0 |
| 2026-06-01 | tg\_lane | 13:15 | 26 | 11.5 | 72 |
| 2026-06-01 | tg\_sched | 03:15 | 2 | 37.6 | 40 |
| 2026-06-02 | tg\_web | 13:15 | 1488 | 12.7 | 22 |
| 2026-06-02 | tg\_ingest | 13:30 | 2729 | 3.9 | 100 |
| 2026-06-02 | tg\_dash | 07:45 | 238 | 20.2 | 0 |
| 2026-06-02 | tg\_lane | 07:30 | 26 | 11 | 72 |
| 2026-06-02 | tg\_sched | 03:15 | 3 | 37.2 | 38 |
| 2026-06-03 | tg\_web | 13:15 | 1703 | 13.3 | 21 |
| 2026-06-03 | tg\_ingest | 13:15 | 2699 | 3.9 | 100 |
| 2026-06-03 | tg\_dash | 13:15 | 246 | 21.1 | 0 |
| 2026-06-03 | tg\_lane | 07:30 | 27 | 11 | 72 |
| 2026-06-03 | tg\_sched | 03:15 | 2 | 37.9 | 41 |
| 2026-06-04 | tg\_web | 13:30 | 1696 | 12.7 | 22 |
| 2026-06-04 | tg\_ingest | 07:15 | 2861 | 3.9 | 100 |
| 2026-06-04 | tg\_dash | 07:30 | 229 | 21.8 | 0 |
| 2026-06-04 | tg\_lane | 07:45 | 25 | 11.1 | 76 |
| 2026-06-04 | tg\_sched | 03:15 | 3 | 34.6 | 42 |
| 2026-06-05 | tg\_web | 07:15 | 1685 | 12.7 | 24 |
| 2026-06-05 | tg\_ingest | 07:30 | 2667 | 3.7 | 100 |
| 2026-06-05 | tg\_dash | 13:30 | 246 | 20 | 0 |
| 2026-06-05 | tg\_lane | 13:15 | 26 | 11 | 74 |
| 2026-06-05 | tg\_sched | 03:15 | 3 | 36.5 | 40 |
| 2026-06-08 | tg\_web | 07:15 | 1617 | 13.8 | 22 |
| 2026-06-08 | tg\_ingest | 13:30 | 2874 | 4.2 | 100 |
| 2026-06-08 | tg\_dash | 07:15 | 244 | 22 | 0 |
| 2026-06-08 | tg\_lane | 13:30 | 25 | 11.1 | 74 |
| 2026-06-08 | tg\_sched | 03:15 | 3 | 36.4 | 40 |
| 2026-06-09 | tg\_web | 13:15 | 1512 | 13.2 | 23 |
| 2026-06-09 | tg\_ingest | 07:30 | 2631 | 3.8 | 100 |
| 2026-06-09 | tg\_dash | 13:30 | 238 | 21.5 | 0 |
| 2026-06-09 | tg\_lane | 07:30 | 28 | 11.4 | 72 |
| 2026-06-09 | tg\_sched | 03:15 | 3 | 35.5 | 40 |
| 2026-06-10 | tg\_web | 13:15 | 1648 | 13 | 22 |
| 2026-06-10 | tg\_ingest | 13:30 | 2658 | 3.7 | 100 |
| 2026-06-10 | tg\_dash | 07:30 | 212 | 20.7 | 0 |
| 2026-06-10 | tg\_lane | 07:30 | 29 | 10.8 | 74 |
| 2026-06-10 | tg\_sched | 03:15 | 3 | 37.2 | 39 |
| 2026-06-11 | tg\_web | 13:30 | 1686 | 13.3 | 22 |
| 2026-06-11 | tg\_ingest | 07:15 | 2694 | 3.9 | 100 |
| 2026-06-11 | tg\_dash | 07:30 | 219 | 21.3 | 0 |
| 2026-06-11 | tg\_lane | 07:15 | 29 | 10.7 | 74 |
| 2026-06-11 | tg\_sched | 03:15 | 3 | 37.8 | 42 |
| 2026-06-12 | tg\_web | 07:15 | 1713 | 13.2 | 22 |
| 2026-06-12 | tg\_ingest | 13:15 | 2589 | 3.7 | 100 |
| 2026-06-12 | tg\_dash | 13:15 | 243 | 21.5 | 0 |
| 2026-06-12 | tg\_lane | 07:30 | 28 | 11.3 | 75 |
| 2026-06-12 | tg\_sched | 03:15 | 3 | 35.6 | 40 |
| 2026-06-15 | tg\_web | 13:30 | 1630 | 13.5 | 22 |
| 2026-06-15 | tg\_ingest | 13:30 | 3100 | 4 | 100 |
| 2026-06-15 | tg\_dash | 13:15 | 260 | 22 | 0 |
| 2026-06-15 | tg\_lane | 13:15 | 31 | 11.5 | 74 |
| 2026-06-15 | tg\_sched | 03:15 | 3 | 36.7 | 38 |
| 2026-06-16 | tg\_web | 07:15 | 1618 | 13 | 21 |
| 2026-06-16 | tg\_ingest | 07:30 | 2711 | 3.9 | 100 |

… (55 more rows in the original file)

**Sheet: Terminal calendar**

| Terminal calendar and recurring jobs |   |   |   |   |
|---|---|---|---|---|
| Gate Operations, revised 06/24/2026. Times are wall-clock Los Angeles. |   |   |   |   |
| Activity | Days | Start (local) | End (local) | Notes |
| Day gate | Mon-Fri | 07:00 | 17:00 | Truck queue forms and lane arms go live at 06:00 |
| Night gate | Mon-Thu | 18:00 | 03:00 next day | Last truck is usually off the scale by 03:10 |
| Saturday gate | Saturdays by notice | 07:00 | 16:00 | June: 6th, 13th, 27th |
| Sunday | - | - | - | No gates. Vessel work only if a ship is alongside |
| Night report pack | Tue-Fri mornings, plus Mon for weekend recap | 03:05 | see 'Night pack runs' | Foremen, billing, and the labor desk. Must be in mailboxes by 05:30 |
| Monthly index and statistics maintenance | First Sunday of every month | 06:00 | about 15:30 | Stays with TideGate; lane\_event, position, and ocr\_image\_index rebuilt concurrently. Started by Luis by hand |
| Vessel operations | Any day | - | - | Uses TideGate dashboards only; tolerates gate services being down |

**Sheet: Night pack runs**

| Night report pack run times, June 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Run on gtos-db2 (standby), 12 at a time. As measured, no growth added. |   |   |   |   |   |   |
| Date | Started (local) | Finished (local) | Whole pack (min) | Reports in pack | Longest single report (min) | Note |
| 2026-06-02 | 03:05 | 03:50 | 45 | 65 | 20 |   |
| 2026-06-03 | 03:05 | 04:06 | 61 | 65 | 17 |   |
| 2026-06-04 | 03:05 | 04:00 | 55 | 64 | 20 |   |
| 2026-06-05 | 03:05 | 04:08 | 63 | 68 | 20 |   |
| 2026-06-08 | 03:05 | 03:58 | 53 | 67 | 18 |   |
| 2026-06-09 | 03:05 | 04:10 | 65 | 70 | 20 | Reefer plug report rerun once |
| 2026-06-10 | 03:05 | 03:58 | 53 | 70 | 20 | Labor desk summary late to join |
| 2026-06-11 | 03:05 | 04:10 | 65 | 66 | 20 | Labor desk summary late to join |
| 2026-06-12 | 03:05 | 04:04 | 59 | 68 | 20 | Reefer plug report rerun once |
| 2026-06-15 | 03:05 | 04:01 | 56 | 64 | 20 |   |
| 2026-06-16 | 03:05 | 04:23 | 78 | 65 | 22 |   |
| 2026-06-17 | 03:05 | 03:54 | 49 | 65 | 19 | Reefer plug report rerun once |
| 2026-06-18 | 03:05 | 03:58 | 53 | 67 | 18 |   |
| 2026-06-19 | 03:05 | 04:07 | 62 | 69 | 20 |   |
| 2026-06-22 | 03:05 | 04:09 | 64 | 69 | 18 | Reefer plug report rerun once |
| 2026-06-23 | 03:05 | 04:19 | 74 | 69 | 18 |   |
| 2026-06-24 | 03:05 | 04:08 | 63 | 65 | 17 |   |
| 2026-06-25 | 03:05 | 04:10 | 65 | 66 | 19 | Labor desk summary late to join |
| 2026-06-26 | 03:05 | 03:54 | 49 | 68 | 19 |   |
| 2026-06-29 | 03:05 | 04:03 | 58 | 69 | 21 |   |
| 2026-06-30 | 03:05 | 04:08 | 63 | 67 | 19 |   |

**Sheet: Backup history**

| pgBackRest backups of gtos, June 2026 |   |   |   |
|---|---|---|---|
| Database 1.9 TB. WAL in the archive compresses to about 38% of its raw size. As measured, no growth added. |   |   |   |
| Date | Type | Duration (min) | Size in repository (GB, compressed) |
| 2026-06-01 | diff | 29 | 26 |
| 2026-06-02 | diff | 34 | 42 |
| 2026-06-03 | diff | 36 | 60 |
| 2026-06-04 | diff | 41 | 80 |
| 2026-06-05 | diff | 41 | 99 |
| 2026-06-06 | diff | 45 | 109 |
| 2026-06-07 | full | 171 | 633 |
| 2026-06-08 | diff | 30 | 20 |
| 2026-06-09 | diff | 33 | 45 |
| 2026-06-10 | diff | 36 | 60 |
| 2026-06-11 | diff | 38 | 73 |
| 2026-06-12 | diff | 44 | 98 |
| 2026-06-13 | diff | 46 | 115 |
| 2026-06-14 | full | 168 | 637 |
| 2026-06-15 | diff | 29 | 22 |
| 2026-06-16 | diff | 33 | 36 |
| 2026-06-17 | diff | 38 | 63 |
| 2026-06-18 | diff | 39 | 77 |
| 2026-06-19 | diff | 41 | 97 |
| 2026-06-20 | diff | 46 | 109 |
| 2026-06-21 | full | 173 | 639 |
| 2026-06-22 | diff | 30 | 20 |
| 2026-06-23 | diff | 33 | 40 |
| 2026-06-24 | diff | 36 | 62 |
| 2026-06-25 | diff | 38 | 74 |
| 2026-06-26 | diff | 43 | 92 |
| 2026-06-27 | diff | 46 | 117 |
| 2026-06-28 | full | 176 | 644 |
| 2026-06-29 | diff | 30 | 21 |
| 2026-06-30 | diff | 34 | 37 |
