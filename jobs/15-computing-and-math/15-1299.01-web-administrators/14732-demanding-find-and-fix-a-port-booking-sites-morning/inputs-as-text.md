# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GatePass\_7.2\_Administrator\_Guide.pdf

[Open the file](inputs/GatePass_7.2_Administrator_Guide.pdf) · PDF, 14 KB

```
--- page 1 of 6 ---
GatePass 7.2
Administrator Guide
Slipway Systems, Inc.
Document GP-AG-72, revision C
August 2026
For release 7.2.0. Licensed customers only. Section 9 lists what changed since 7.1.

--- page 2 of 6 ---
GatePass 7.2 Administrator Guide   GP-AG-72 rev C
2
1. How GatePass is put together
GatePass is a truck appointment application for marine terminals. Dispatchers use it to see open gate windows
(the slot board), book an appointment for a container or booking number, and change or cancel it. Gate staff
read the same appointments from the lane.
A GatePass node is one Linux server running a web server (nginx is the one we test with) and a group of
GatePass worker processes. The web server hands out static files from /var/www/gatepass and passes
everything under /api/ to the workers. All state is in PostgreSQL. Nodes do not talk to each other and any
node can answer any request, so the load balancer does not need to keep a user on one node.
Part
Version shipped or tested
Worker runtime
Node.js 22.11, included in the package
Web server
nginx 1.22 to 1.26
Database
PostgreSQL 14 to 16
Load balancer
Any HTTP load balancer. HAProxy 2.6 or later tested
Operating system
Ubuntu 22.04 or 24.04, RHEL 9
Before you install
Each node needs 2 vCPU and 4 GB of memory for four workers, outbound SMTP, a route to the database, and
a working time service. All nodes must have the same AUTH_SECRET.
2. Worker processes
gpctl starts GP_WORKERS processes. The first listens on 127.0.0.1:GP_PORT_BASE, the next on the port
above it, and so on. Each worker is a separate process with its own memory and its own pool of database
connections.
Command
What it does
gpctl status
Lists workers, ports, uptime and release
gpctl check
Reads app.env and reports settings it cannot use. Changes nothing
gpctl reload
Reads app.env again and replaces the workers one at a time
gpctl restart
Stops all workers, then starts them. The node answers nothing for 5 to 10 seconds
gpctl logs
Follows the application log
During gpctl reload the replacement worker starts first and takes over the port. The old worker finishes the
requests it already has and then exits, which can take up to 60 seconds. For that time the node is running
GP_WORKERS + 1 processes. A reload of four workers normally takes two to three minutes. Every setting in
section 3 is picked up by a reload.
3. Settings
Settings are read from /etc/gatepass/app.env. A setting that is absent takes the default. Times ending in
_MS are milliseconds.

--- page 3 of 6 ---
GatePass 7.2 Administrator Guide   GP-AG-72 rev C
3
Setting
Default
Meaning
NODE_ENV
production
Leave as it is
GP_WORKERS
4
Worker processes on this node
GP_PORT_BASE
3001
Port of the first worker
GP_PUBLIC_URL
none
Address customers use. Goes into emails
GP_TERMINALS
none
Terminal codes, comma separated
GP_RELEASE_TIME
06:00
Local time at which a new day of slots opens
GP_RELEASE_DAYS
7
How many days ahead that new day is
GP_LOG_LEVEL
info
error, warn, info or debug
GP_CANCEL_CUTOFF
18:00
Latest time to cancel for the next day
DB_HOST, DB_PORT, DB_NAME,
DB_USER, DB_PASSWORD
none
Database connection
DB_POOL_MAX
10
Most database connections one worker will open
DB_IDLE_TIMEOUT_MS
10000
Unused connection is closed after this long
DB_ACQUIRE_TIMEOUT_MS
30000
How long a request waits for a free connection from the pool
before it fails with status 500. Nothing has been written at that
point
DB_STATEMENT_TIMEOUT_MS
0
Longest one SQL statement may run. The statement is
cancelled and its transaction rolled back. 0 is no limit
DB_SSL
off
on or off
AUTH_SECRET
none
Signs access tokens
AUTH_TOKEN_HOURS
12
Life of an access token
AUTH_CLOCK_TOLERANCE_S
0
Passed to the token library as clockTolerance
SESSION_IDLE_MIN
20
Signed out after this long without a request
HTTP_KEEPALIVE_MS
runtime default
Passed to the Node.js HTTP server as keepAliveTimeout
HTTP_HEADERS_MS
runtime default
Passed to the Node.js HTTP server as headersTimeout
HTTP_COMPRESS
on
gzip on JSON answers, if the client accepts it
HTTP_BODY_LIMIT_KB
256
Largest request body
SMTP_HOST, SMTP_FROM
none
Outgoing mail
MAIL_RETRY_MIN
5
Wait before a failed email is sent again
NOSHOW_GRACE_MIN
45
Minutes after the window closes before an appointment
becomes a no-show
EXPORT_DIR
/var/lib/gatepas
s/export
Nightly CSV files
4. Requests
These are the requests the GatePass web pages make. All answers are JSON.
Request
Sign-in
Notes
POST /api/login
no
User name and password. Sets gp_at and gp_rt

--- page 4 of 6 ---
GatePass 7.2 Administrator Guide   GP-AG-72 rev C
4
Request
Sign-in
Notes
GET /api/session
yes
Who is signed in. Asked for straight after sign-in and whenever a page
is opened
POST /api/session/ping
yes
Sent by the open page every 5 minutes
GET /api/slots
no
Slot board: open windows and number of places left. Also shown on
the public availability page, so it carries nothing about any company.
Parameters below
GET /api/slots/held
yes
Windows the signed-in company has on hold or has booked
POST /api/appointments
yes
Books. Each request that is accepted creates one appointment.
Answers 201 with the appointment number
PATCH /api/appointments/{no}
yes
Change window or truck
DELETE /api/appointments/{no}
yes
Cancel
GET /api/notices
no
Banner text
GET /health, GET /health/full
no
See section 6
Slot board parameters
Parameter
Values
Required
terminal
Code from GP_TERMINALS
yes
date
YYYY-MM-DD
yes
move
IMP import pick-up, EXP export drop-off, MTI empty return, MTO empty pick-up
yes
size
20, 40, 45
yes
chassis
pool: count only windows that still have a pool chassis
no
The page asks for the slot board every 5 seconds while it is open. Any other parameter is ignored. One
company may hold several appointments under one booking number, one for each truck, and an import box may
have a second appointment for its empty return. GatePass does not compare a new appointment with those
already on file.
5. Sign-in and cookies
Cookie
Contents
gp_at
Access token. A signed JWT (HS256) with the claims sub, co, nbf and exp. nbf is the time of sign-in, exp is
nbf plus AUTH_TOKEN_HOURS. Created at sign-in by the node that handled it, and checked by whichever
node gets the next request
gp_rt
Session marker, a random value that stands for one signed-in user. The server moves the idle clock forward
each time it sees one, and replaces it as described in section 9. A marker that has been replaced still works
until its own idle time runs out
Both cookies are HttpOnly, Secure and SameSite=Lax. A request that needs sign-in and fails the check gets
status 401. The page then returns the user to the sign-in form.

--- page 5 of 6 ---
GatePass 7.2 Administrator Guide   GP-AG-72 rev C
5
6. Health requests
Request
What it tells you
/health
Answers 200 if the worker that received it is running. Does not use the database
/health/full
Takes a connection from the pool, runs a short query and answers 200 with the time it took. Answers
503 if that fails or takes more than 2.5 seconds
A load balancer or a monitoring tool can call either one.
7. Application log
One JSON object per line. Times are UTC from the clock of the node. rid is the X-Request-ID header if the web
server sends one.
{"t":"2026-07-14T13:20:07.412Z","host":"node1","lvl":"info","rid":"...",
 "msg":"appointment created","appt":1000482,"scac":"ABCD"}
msg
Meaning
login ok
User signed in on this node
auth rejected
Token check failed. err is the text from the token library
appointment created
The booking has been committed to the database
db error
The database driver reported an error. err is its text. The request is answered with status 500
pool
Once a minute: connections open, idle, and requests waiting, all workers on the node added up
A worker carries on with a request after the web server has closed the connection. It logs the result in the usual
way.
8. Adding capacity
GatePass scales by adding nodes. Install the package, copy app.env and the web server configuration from a
working node, run gpctl check, and add the node to the load balancer. Slipway Professional Services can
size and install nodes for you.
9. Release notes
7.2.0, August 2026
•  Slot board redrawn. Columns can be moved and are remembered for each user.
•  Slot board shows pool chassis count by window.
•  Slot board requests carry a timestamp (_) so that a browser or office proxy does not show an old board.
•  Sessions now roll. Every API answer to a signed-in user renews gp_rt, so nobody is signed out while working.
•  Email confirmations show the gate lane group.
•  No-show report can be filtered by steamship line.
•  Booking form accepts container numbers with spaces or a hyphen.
•  Daylight saving change no longer shifts the 01:00 window by a day.
•  Nightly export runs 20 minutes later to stay clear of backups.
•  Fixed: cancelling from the list view left the row grey until refresh.

--- page 6 of 6 ---
GatePass 7.2 Administrator Guide   GP-AG-72 rev C
6
•  Fixed: a 45-foot box could be booked into a window limited to 40.
•  Fixed: French characters in driver names on printed tickets.
•  Database schema 72. The upgrade is one way. Going back to 7.1 needs Slipway.
7.1.4, May 2026
•  Node.js runtime moved to 22.11.
•  Public availability page can show both terminals.
•  Fixed: mail retry ignored MAIL_RETRY_MIN.
Planned for 7.3, first quarter 2027
•  Idempotency-Key header on POST /api/appointments.
•  Warning when the same container is booked twice.
•  Single sign-on.
```

## RE\_db01\_connections.eml

[Open the file](inputs/RE_db01_connections.eml) · email, 2 KB

```
From: Ebony Nakamura <enakamura@hobcawterminals.com>
To: Andre Payne <apayne@hobcawterminals.com>
Cc: Christian Foster <cfoster@hobcawterminals.com>, Web Administration <webadmin@hobcawterminals.com>
Date: Fri, 18 Sep 2026 15:42:10 -0400
Subject: RE: db01 connections

Andre,

max_connections is 200 and superuser_reserved_connections is 3. Changing
either one needs a restart. Next restart is Sunday 4 October, 01:00, not before.

GatePass is not alone on this server. What the others are set up to use at
their busiest:

  role          most it can open   what it is
  kiosk_gate    24                 lane kiosks, two servers, 12 each
  edi_loader    12                 ship line messages
  bi_ro         10                 reports
  zabbix         2                 monitoring
  dba            4                 me and the on-call, keep these free

The kiosks come first. They lost the database on Thursday around six because
there was nothing left to connect to, and Cheryl had trucks back to the road.

pg_stat_replication also shows the two standbys (walsender), as always.

On going above 200: the server is 8 cores and 64 GB, and work_mem is sized for
200 sessions. At six on Thursday all 8 cores were flat out from about 05:58 to
06:07. More sessions will not give you more cores.

The slot board query: about 0.9 seconds of CPU each time, same plan and same
timing as in August. It counts holds against capacity live, so there is no
index that fixes it. I tried.

Ebony

-----Original Message-----
From: Andre Payne
Sent: Friday, September 18, 2026 1:14 PM
To: Ebony Nakamura
Subject: db01 connections

Slipway want max_connections at 500 before they add another node. Can you do
it this week? And what else is on there?

Andre
```

## appointments\_created\_17sep.csv

[Open the file](inputs/appointments_created_17sep.csv) · CSV table, 40 KB

| appt\_no | created\_utc | scac | company | booked\_by | terminal | move | ref\_type | ref | size | slot\_date | slot\_start | status | cancelled\_utc | cancelled\_by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4429535 | 2026-09-17 09:34:22 | SHLO | Shipyard Logistics | shlo.dispatch | DCT | IMP | CONTAINER | TGRU5311208 | 40 | 2026-09-24 | 09:00 | BOOKED |   |   |
| 4429536 | 2026-09-17 09:34:36 | SHLO | Shipyard Logistics | shlo.dispatch | DCT | IMP | CONTAINER | OWPU0660300 | 40 | 2026-09-24 | 07:00 | BOOKED |   |   |
| 4429537 | 2026-09-17 09:36:36 | OTIN | Otranto Intermodal | otin.cmoore2 | DCT | IMP | CONTAINER | LNGU7673149 | 20 | 2026-09-24 | 09:00 | BOOKED |   |   |
| 4429538 | 2026-09-17 09:37:04 | OTIN | Otranto Intermodal | otin.cmoore2 | DCT | MTI | CONTAINER | LNGU7673149 | 20 | 2026-09-24 | 10:00 | BOOKED |   |   |
| 4429539 | 2026-09-17 09:38:33 | BLTR | Blackwater Transport | bltr.luis | SFT | IMP | CONTAINER | OWPU4684168 | 40 | 2026-09-24 | 09:00 | BOOKED |   |   |
| 4429540 | 2026-09-17 09:39:01 | BLTR | Blackwater Transport | bltr.luis | SFT | IMP | CONTAINER | HXLU5522161 | 40 | 2026-09-24 | 09:00 | BOOKED |   |   |
| 4429541 | 2026-09-17 09:40:24 | WACS | Wadboo Container Service | wacs.deb | DCT | IMP | CONTAINER | HXLU4167437 | 20 | 2026-09-24 | 13:00 | BOOKED |   |   |
| 4429542 | 2026-09-17 09:42:28 | STCC | Strawberry Chapel Cartage | stcc.cmoore2 | DCT | IMP | CONTAINER | CRLU4865092 | 40 | 2026-09-24 | 16:00 | BOOKED |   |   |
| 4429543 | 2026-09-17 09:42:43 | STCC | Strawberry Chapel Cartage | stcc.cmoore2 | DCT | IMP | CONTAINER | MBCU8105491 | 40 | 2026-09-24 | 13:00 | BOOKED |   |   |
| 4429544 | 2026-09-17 09:42:43 | SHCH | Shem Creek Hauling | shch.dispatch | DCT | MTI | CONTAINER | OWPU3342659 | 40 | 2026-09-19 | 10:00 | COMPLETED |   |   |
| 4429545 | 2026-09-17 09:42:54 | SHCH | Shem Creek Hauling | shch.dispatch | DCT | MTI | CONTAINER | CRLU3977040 | 40 | 2026-09-19 | 13:00 | COMPLETED |   |   |
| 4429546 | 2026-09-17 09:43:17 | SHCH | Shem Creek Hauling | shch.dispatch | DCT | MTI | CONTAINER | LNGU4218305 | 40 | 2026-09-19 | 11:00 | COMPLETED |   |   |
| 4429547 | 2026-09-17 09:44:51 | KIDR | Kiawah Drayage | kidr.nightdesk | SFT | IMP | CONTAINER | CRLU6082389 | 45 | 2026-09-24 | 07:00 | BOOKED |   |   |
| 4429548 | 2026-09-17 09:47:10 | INDR | Intracoastal Drayage | indr.cmoore2 | DCT | IMP | CONTAINER | BXKU9031625 | 40 | 2026-09-24 | 08:00 | BOOKED |   |   |
| 4429549 | 2026-09-17 09:48:09 | PIPC | Pitch Pine Cartage | pipc.bsmalls | DCT | MTI | CONTAINER | SEWU7945723 | 40 | 2026-09-24 | 10:00 | BOOKED |   |   |
| 4429550 | 2026-09-17 09:48:59 | FEDR | Fenwick Drayage | fedr.tjw | DCT | IMP | CONTAINER | LNGU9121257 | 40 | 2026-09-24 | 06:00 | BOOKED |   |   |
| 4429551 | 2026-09-17 09:49:19 | FEDR | Fenwick Drayage | fedr.tjw | DCT | IMP | CONTAINER | LNGU0026222 | 40 | 2026-09-24 | 07:00 | BOOKED |   |   |
| 4429552 | 2026-09-17 09:49:37 | FEDR | Fenwick Drayage | fedr.tjw | DCT | IMP | CONTAINER | HXLU6623393 | 40 | 2026-09-24 | 09:00 | BOOKED |   |   |
| 4429553 | 2026-09-17 10:00:12 | BLTR | Blackwater Transport | bltr.nightdesk | DCT | MTI | CONTAINER | OWPU4684168 | 40 | 2026-09-24 | 10:00 | BOOKED |   |   |
| 4429554 | 2026-09-17 10:00:12 | RITR | Ridgeville Transport | ritr.jtaylor | DCT | IMP | CONTAINER | TGRU7619150 | 40 | 2026-09-24 | 12:00 | BOOKED |   |   |
| 4429555 | 2026-09-17 10:00:13 | KIDR | Kiawah Drayage | kidr.gwen | DCT | IMP | CONTAINER | HXLU6518150 | 40 | 2026-09-24 | 10:00 | BOOKED |   |   |
| 4429556 | 2026-09-17 10:00:18 | PEDR | Pepperhill Drayage | pedr.rhonda | DCT | IMP | CONTAINER | TGRU0694594 | 40 | 2026-09-24 | 08:00 | BOOKED |   |   |
| 4429557 | 2026-09-17 10:00:23 | SACA | Santee Cartage | saca.office | SFT | IMP | CONTAINER | MBCU2102999 | 40 | 2026-09-23 | 13:00 | BOOKED |   |   |
| 4429558 | 2026-09-17 10:00:25 | PABC | Palmetto Box Container Service | pabc.dispatch | DCT | IMP | CONTAINER | OWPU8676366 | 40 | 2026-09-24 | 14:00 | BOOKED |   |   |
| 4429559 | 2026-09-17 10:00:27 | RECA | Remount Cartage | reca.terri | DCT | IMP | CONTAINER | MBCU7021890 | 40 | 2026-09-24 | 10:00 | BOOKED |   |   |
| 4429560 | 2026-09-17 10:00:29 | DEML | Dewees Motor Lines | deml.wes | SFT | IMP | CONTAINER | BXKU0720048 | 40 | 2026-09-24 | 07:00 | BOOKED |   |   |
| 4429561 | 2026-09-17 10:00:30 | LIOT | Live Oak Transport | liot.office | DCT | IMP | CONTAINER | OWPU8751984 | 40 | 2026-09-24 | 08:00 | CANCELLED | 2026-09-19 13:51:02 | liot.office |
| 4429562 | 2026-09-17 10:00:30 | RADR | Rantowles Drayage | radr.dispatch2 | DCT | MTI | CONTAINER | SEWU3239734 | 40 | 2026-09-24 | 06:00 | BOOKED |   |   |
| 4429563 | 2026-09-17 10:00:31 | HAPH | Harbor Pilot Hauling | haph.oscar | DCT | MTO | BOOKING | HLX42323353 | 45 | 2026-09-21 | 06:00 | COMPLETED |   |   |
| 4429564 | 2026-09-17 10:00:33 | STCC | Strawberry Chapel Cartage | stcc.jtaylor | DCT | MTI | CONTAINER | CRLU4865092 | 40 | 2026-09-24 | 07:00 | BOOKED |   |   |
| 4429565 | 2026-09-17 10:00:36 | FORC | Folly Road Container Service | forc.jtaylor | DCT | MTI | CONTAINER | OWPU7312713 | 40 | 2026-09-24 | 06:00 | BOOKED |   |   |
| 4429566 | 2026-09-17 10:00:39 | FEDR | Fenwick Drayage | fedr.marcus | DCT | IMP | CONTAINER | SEWU2743205 | 40 | 2026-09-24 | 12:00 | BOOKED |   |   |
| 4429567 | 2026-09-17 10:00:39 | PEDR | Pepperhill Drayage | pedr.bsmalls | DCT | EXP | BOOKING | SEW44069782 | 40 | 2026-09-24 | 13:00 | BOOKED |   |   |
| 4429568 | 2026-09-17 10:00:39 | OATH | Oak Terrace Hauling | oath.terri | DCT | IMP | CONTAINER | TGRU3488956 | 40 | 2026-09-18 | 09:00 | BOOKED |   |   |
| 4429569 | 2026-09-17 10:00:45 | NIMI | Nine Mile Intermodal | nimi.dispatch | DCT | IMP | CONTAINER | CRLU0034064 | 40 | 2026-09-24 | 14:00 | BOOKED |   |   |
| 4429570 | 2026-09-17 10:00:45 | BUBH | Bulls Bay Hauling | bubh.rhonda | DCT | IMP | CONTAINER | HXLU1464257 | 40 | 2026-09-24 | 11:00 | BOOKED |   |   |
| 4429571 | 2026-09-17 10:00:45 | DEML | Dewees Motor Lines | deml.wes | SFT | IMP | CONTAINER | BXKU0720048 | 40 | 2026-09-24 | 07:00 | BOOKED |   |   |
| 4429572 | 2026-09-17 10:00:46 | TIHA | Tidewater Hauling | tiha.dispatch1 | DCT | EXP | BOOKING | HLX45583736 | 40 | 2026-09-23 | 06:00 | BOOKED |   |   |
| 4429573 | 2026-09-17 10:00:47 | NIMI | Nine Mile Intermodal | nimi.dana | DCT | IMP | CONTAINER | MBCU0995681 | 40 | 2026-09-24 | 06:00 | BOOKED |   |   |
| 4429574 | 2026-09-17 10:00:47 | SACA | Santee Cartage | saca.office | SFT | IMP | CONTAINER | HXLU2670226 | 40 | 2026-09-23 | 15:00 | BOOKED |   |   |
| 4429575 | 2026-09-17 10:00:49 | GOLT | Goose Landing Transport | golt.dispatch | DCT | IMP | CONTAINER | TGRU8053426 | 40 | 2026-09-24 | 12:00 | BOOKED |   |   |
| 4429576 | 2026-09-17 10:00:50 | CALO | Cainhoy Logistics | calo.rhonda | DCT | MTI | CONTAINER | SEWU5361572 | 40 | 2026-09-24 | 11:00 | BOOKED |   |   |
| 4429577 | 2026-09-17 10:00:50 | WERC | Westvaco Road Container Service | werc.marcus | SFT | MTI | CONTAINER | BXKU3831209 | 40 | 2026-09-24 | 06:00 | BOOKED |   |   |
| 4429578 | 2026-09-17 10:00:51 | PICA | Pinopolis Carriers | pica.amy | DCT | IMP | CONTAINER | MBCU2687369 | 40 | 2026-09-24 | 09:00 | BOOKED |   |   |
| 4429579 | 2026-09-17 10:00:51 | HACS | Hanahan Container Service | hacs.kev | DCT | IMP | CONTAINER | TGRU9379320 | 40 | 2026-09-24 | 09:00 | BOOKED |   |   |
| 4429580 | 2026-09-17 10:00:52 | RITR | Ridgeville Transport | ritr.jtaylor | DCT | IMP | CONTAINER | LNGU9941132 | 40 | 2026-09-24 | 12:00 | BOOKED |   |   |
| 4429581 | 2026-09-17 10:00:52 | RECA | Remount Cartage | reca.terri | DCT | IMP | CONTAINER | LNGU5991198 | 40 | 2026-09-24 | 15:00 | CANCELLED | 2026-09-18 12:15:43 | reca.terri |
| 4429582 | 2026-09-17 10:00:53 | SHLO | Shipyard Logistics | shlo.office | DCT | EXP | BOOKING | SEW49108867 | 40 | 2026-09-24 | 08:00 | BOOKED |   |   |
| 4429583 | 2026-09-17 10:00:54 | CLCC | Clements Creek Cartage | clcc.nightdesk | DCT | IMP | CONTAINER | MBCU1349834 | 40 | 2026-09-24 | 06:00 | BOOKED |   |   |
| 4429584 | 2026-09-17 10:00:54 | CACL | Carolina Crescent Logistics | cacl.oscar | DCT | IMP | CONTAINER | OWPU2048486 | 40 | 2026-09-24 | 07:00 | BOOKED |   |   |
| 4429585 | 2026-09-17 10:00:54 | RADR | Rantowles Drayage | radr.dispatch2 | DCT | IMP | CONTAINER | HXLU1402229 | 40 | 2026-09-24 | 08:00 | BOOKED |   |   |
| 4429586 | 2026-09-17 10:00:55 | HAPH | Harbor Pilot Hauling | haph.oscar | DCT | MTO | BOOKING | HLX42323353 | 45 | 2026-09-21 | 08:00 | COMPLETED |   |   |
| 4429587 | 2026-09-17 10:00:56 | WACC | Wassamassaw Container Service | wacc.kev | DCT | EXP | BOOKING | OWP49879891 | 40 | 2026-09-20 | 16:00 | COMPLETED |   |   |
| 4429588 | 2026-09-17 10:00:57 | STCC | Strawberry Chapel Cartage | stcc.terri | DCT | MTI | CONTAINER | CRLU9066150 | 40 | 2026-09-24 | 11:00 | CANCELLED | 2026-09-21 18:07:14 | stcc.terri |
| 4429589 | 2026-09-17 10:00:57 | STLO | Stono Logistics | stlo.gwen | DCT | EXP | BOOKING | OWP48610139 | 40 | 2026-09-24 | 14:00 | BOOKED |   |   |
| 4429590 | 2026-09-17 10:00:58 | BUBH | Bulls Bay Hauling | bubh.rhonda | DCT | IMP | CONTAINER | LNGU9217765 | 40 | 2026-09-24 | 06:00 | BOOKED |   |   |
| 4429591 | 2026-09-17 10:00:59 | KIDR | Kiawah Drayage | kidr.gwen | DCT | IMP | CONTAINER | SEWU9994157 | 40 | 2026-09-24 | 09:00 | BOOKED |   |   |
| 4429592 | 2026-09-17 10:01:00 | SADM | Sand Dollar Motor Lines | sadm.rhonda | DCT | EXP | BOOKING | SEW45716847 | 40 | 2026-09-24 | 14:00 | BOOKED |   |   |
| 4429593 | 2026-09-17 10:01:03 | CALO | Cainhoy Logistics | calo.rhonda | DCT | MTI | CONTAINER | OWPU0316764 | 40 | 2026-09-24 | 10:00 | BOOKED |   |   |

… (266 more rows in the original file)

## change\_register\_aug-sep.xlsx

[Open the file](inputs/change_register_aug-sep.xlsx) · Excel workbook, 8 KB

**Sheet: Changes**

| Change no. | Type | Raised by | Implemented by | Start | End | System | Summary | Reason | Backout | Status | Closing note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CHG0041102 | Standard | Andre Payne | Andre Payne | 2026-08-18 22:00 | 2026-08-18 22:30 | lb01 | Renew GatePass certificate | Expires 2 Sep | Put old certificate back | Closed | OK |
| CHG0041119 | Normal | Ebony Nakamura | Ebony Nakamura | 2026-08-23 01:00 | 2026-08-23 03:10 | db01 | PostgreSQL 15.4 to 15.6, restart | Minor release | Restore packages | Closed | Yard system down 40 min as planned |
| CHG0041131 | Standard | Astrid Petrov | Astrid Petrov | 2026-08-25 20:00 | 2026-08-25 20:20 | fw-edge-1 | Retire unused NAT rules | Housekeeping | Reload saved rules | Closed | OK |
| CHG0041144 | Normal | Astrid Petrov | Astrid Petrov | 2026-08-28 19:00 | 2026-08-28 20:00 | ntp | Switch off old time server 10.40.2.11. Replaced by ntp1 and ntp2 (10.40.2.21, 10.40.2.22) | Hardware end of life | Power it back on | Closed | Ansible pushed new servers to everything in group linux\_prod. Old box gone to recycling 31 Aug |
| CHG0041150 | Standard | Andre Payne | Andre Payne | 2026-08-31 21:00 | 2026-08-31 21:30 | web01, web02 | Log disk from 20 to 40 GB | 80% full | None needed | Closed | OK |
| CHG0041163 | Normal | Christian Foster | Slipway / Andre Payne | 2026-09-08 22:00 | 2026-09-08 22:40 | web01, web02 | GatePass 7.1.4 to 7.2.0 | Vendor release, rolling session and new slot board | Redeploy 7.1.4 package (schema is one-way, needs Slipway) | Closed | Smoke test passed 22:35: sign in, view board, book, cancel |
| CHG0041170 | Standard | Linda Munoz | Andre Payne | 2026-09-09 12:00 | 2026-09-09 12:15 | intranet | Holiday calendar page | HR request | None needed | Closed | OK |
| CHG0041188 | Normal | Astrid Petrov | Astrid Petrov | 2026-09-10 20:00 | 2026-09-10 20:25 | fw-edge-1 | TCP idle timeout on 443 from 15 to 60 min | Ruling out firewall for the 6am trouble | Set back to 15 | Closed | No change seen Friday. Left in |
| CHG0041196 | Emergency | Andre Payne | Andre Payne | 2026-09-11 10:30 | 2026-09-11 10:35 | lb01 | GatePass: let the load balancer retry failed requests | 6am errors and the odd 502 | Remove two lines from backend | Closed | 502 calls have stopped. 6am still bad |
| CHG0041201 | Standard | Jacqueline Greene | Andre Payne | 2026-09-11 15:00 | 2026-09-11 15:10 | service desk | Add GatePass category | Call volume | None needed | Closed | OK |
| CHG0041215 | Standard | Ebony Nakamura | Ebony Nakamura | 2026-09-13 02:00 | 2026-09-13 02:50 | db01 | Analyze and reindex gatepass tables, no restart | Ruling out stale statistics | None needed | Closed | Same plan and same timing before and after |
| CHG0041230 | Normal | Andre Payne | Andre Payne | 2026-09-14 20:00 | 2026-09-14 21:00 | vm cluster | Build web03 from base image 2026-03 | Extra GatePass capacity | Delete VM | Closed | Config copied from web01 |
| CHG0041259 | Normal | Christian Foster | Andre Payne | 2026-09-15 22:00 | 2026-09-15 22:45 | lb01, web01-03 | Put web03 in service. DB\_POOL\_MAX 10 to 20 on all three | Slipway advice | Take web03 out, set pool to 10 | Closed | Smoke test passed on all three |
| CHG0041262 | Standard | Andre Payne | Andre Payne | 2026-09-17 14:00 | 2026-09-17 14:20 | web01-03 | Ship logs to loghost | Easier to search | Stop shipper | Closed | Lines kept as each server wrote them |
| CHG0041274 | Normal | Tammy Warren | Andre Payne | 2026-09-24 02:00 | 2026-09-24 02:45 | lb01, web01-03 | GatePass corrective configuration | 6am outages | TBA | Approved, run sheet awaited |   |

**Sheet: Windows and freezes**

| Window or freeze | From | To | Applies to | Rule |
|---|---|---|---|---|
| GatePass window | 2026-09-24 02:00 | 2026-09-24 02:45 | lb01, web01-03 | Portal stays up throughout. DCT night gate runs until 03:00 and trucks check bookings from the lane |
| Peak freeze, vessel double call | 2026-09-24 03:00 | 2026-10-01 20:00 | All gate and yard systems | Backout only. Anything else needs Linda Munoz |
| db01 restart window | 2026-10-04 01:00 | 2026-10-04 04:00 | db01 | Only slot before November. No restart of db01 outside it, the yard system runs there |
| GatePass release hour | Daily 05:30 | Daily 07:00 | lb01, web01-03, db01 | No changes |

## db01\_postgresql.log.gz

[Open the file](inputs/db01_postgresql.log.gz) · GZ file, 115 KB

GZ file (115 KB).

## gatepass\_app.log.gz

[Open the file](inputs/gatepass_app.log.gz) · GZ file, 72 KB

GZ file (72 KB).

## gatepass\_config\_snapshot\_2026-09-21.zip

[Open the file](inputs/gatepass_config_snapshot_2026-09-21.zip) · ZIP archive, 7 KB

```
SNAPSHOT.txt  (631 bytes)
lb01/etc/haproxy/haproxy.cfg  (1,640 bytes)
web01/etc/chrony/chrony.conf  (260 bytes)
web01/etc/gatepass/app.env  (578 bytes)
web01/etc/nginx/nginx.conf  (1,056 bytes)
web01/etc/nginx/conf.d/gatepass.conf  (1,207 bytes)
web02/etc/chrony/chrony.conf  (260 bytes)
web02/etc/gatepass/app.env  (578 bytes)
web02/etc/nginx/nginx.conf  (1,056 bytes)
web02/etc/nginx/conf.d/gatepass.conf  (1,207 bytes)
web03/etc/chrony/chrony.conf  (195 bytes)
web03/etc/gatepass/app.env  (578 bytes)
web03/etc/nginx/nginx.conf  (1,056 bytes)
web03/etc/nginx/conf.d/gatepass.conf  (1,207 bytes)
```

## lb01\_haproxy.log.gz

[Open the file](inputs/lb01_haproxy.log.gz) · GZ file, 673 KB

GZ file (673 KB).

## response\_headers.txt

[Open the file](inputs/response_headers.txt) · text, 3 KB

```
GatePass response headers
Andre Payne, from the ops jump host, signed in as test user hmt.apayne

### 26 Aug 2026, release 7.1.4 (kept from the certificate check)

$ curl -s --compressed -o /dev/null -D - -b cookies.txt 'https://gatepass.hobcawterminals.com/api/slots?terminal=DCT&date=2026-08-31&move=IMP&size=40'
HTTP/2 200
server: nginx
date: Wed, 26 Aug 2026 14:02:31 GMT
content-type: application/json; charset=utf-8
content-length: 1184
cache-control: public, max-age=10
vary: Accept-Encoding
content-encoding: gzip

$ curl -s --compressed -o /dev/null -D - -b cookies.txt 'https://gatepass.hobcawterminals.com/api/slots/held'
HTTP/2 200
server: nginx
date: Wed, 26 Aug 2026 14:02:38 GMT
content-type: application/json; charset=utf-8
content-length: 212
cache-control: private, no-store
vary: Accept-Encoding
content-encoding: gzip

### 18 Sep 2026, release 7.2.0

$ curl -s --compressed -o /dev/null -D - -b cookies.txt 'https://gatepass.hobcawterminals.com/api/slots?terminal=DCT&date=2026-09-25&move=IMP&size=40&_=1789741322706'
HTTP/2 200
server: nginx
date: Fri, 18 Sep 2026 14:22:03 GMT
content-type: application/json; charset=utf-8
content-length: 1201
cache-control: public, max-age=10
set-cookie: gp_rt=r8Vd0mQyKx3TzN1c; Path=/; HttpOnly; Secure; SameSite=Lax
vary: Accept-Encoding, Cookie
content-encoding: gzip

$ curl -s --compressed -o /dev/null -D - -b cookies.txt 'https://gatepass.hobcawterminals.com/api/slots?terminal=DCT&date=2026-09-25&move=IMP&size=40&_=1789741322706'     # same again
HTTP/2 200
server: nginx
date: Fri, 18 Sep 2026 14:22:07 GMT
content-type: application/json; charset=utf-8
content-length: 1201
cache-control: public, max-age=10
set-cookie: gp_rt=Jp2sWb7uLe9AhG4f; Path=/; HttpOnly; Secure; SameSite=Lax
vary: Accept-Encoding, Cookie
content-encoding: gzip

$ curl -s --compressed -o /dev/null -D - -b cookies.txt 'https://gatepass.hobcawterminals.com/api/slots/held'
HTTP/2 200
server: nginx
date: Fri, 18 Sep 2026 14:22:19 GMT
content-type: application/json; charset=utf-8
content-length: 236
cache-control: private, no-store
set-cookie: gp_rt=c5XnRk1oTq8ZvY6m; Path=/; HttpOnly; Secure; SameSite=Lax
vary: Accept-Encoding, Cookie
content-encoding: gzip

$ curl -s --compressed -o /dev/null -D - -b cookies.txt 'https://gatepass.hobcawterminals.com/api/session'
HTTP/2 200
server: nginx
date: Fri, 18 Sep 2026 14:22:31 GMT
content-type: application/json; charset=utf-8
content-length: 297
cache-control: no-store
set-cookie: gp_rt=Uf3HgM0iBw7DsE2a; Path=/; HttpOnly; Secure; SameSite=Lax
vary: Accept-Encoding, Cookie
content-encoding: gzip
```

## service\_desk\_gatepass\_sep.csv

[Open the file](inputs/service_desk_gatepass_sep.csv) · CSV table, 10 KB

| ticket | opened\_local | scac | caller | channel | category | short\_description | notes | status | assigned\_to |
|---|---|---|---|---|---|---|---|---|---|
| SD088232 | 2026-09-01 08:12 | KIDR | Kiawah Drayage | Phone | Website error | 502 when booking | Pressed Book, got white page "502 Bad Gateway" straight away. Pressed it again and it went through. | Resolved | jgreene |
| SD088248 | 2026-09-01 09:10 | TOML | Toogoodoo Motor Lines | Phone | Account | Password reset | Reset done. | Resolved | jgreene |
| SD088256 | 2026-09-01 13:22 | BABC | Bacons Bridge Carriers | Email | Account | New dispatcher login | Created. | Resolved | jgreene |
| SD088269 | 2026-09-02 10:05 | BLTR | Blackwater Transport | Phone | How to | How to change slot hour | Walked through it. | Resolved | jgreene |
| SD088282 | 2026-09-02 12:39 | FORC | Folly Road Container Service | Phone | Website error | 502 when booking | Says site "blinked" a 502 when booking one box. Second try fine. Asked if she was charged twice. No, only one on file. | Resolved | jgreene |
| SD088294 | 2026-09-02 15:48 | SUCA | Summerville Carriers | Email | Booking | Wrong size on appointment | Customer picked 20, meant 40. Cancelled and rebooked. | Resolved | jgreene |
| SD088298 | 2026-09-03 11:30 | ASFL | Ashley Ferry Logistics | Phone | How to | Where is pool chassis filter | Shown the tick box. | Resolved | jgreene |
| SD088304 | 2026-09-04 08:12 | HAPH | Harbor Pilot Hauling | Phone | Account | Password reset | Reset done. | Resolved | jgreene |
| SD088321 | 2026-09-04 14:02 | CACL | Carolina Crescent Logistics | Web form | Printing | Gate ticket prints half size | Printer scaling, customer side. | Resolved | jgreene |
| SD088356 | 2026-09-04 17:54 | PABC | Palmetto Box Container Service | Phone | Website error | 502 when booking | 502 on Book. Immediate, no waiting. Worked second time. Third one of these he has had since August. | Resolved | jgreene |
| SD088383 | 2026-09-06 15:56 | RECA | Remount Cartage | Phone | Website error | 502 when booking | Got Bad Gateway booking an empty return. Retried OK. Wants to know if it is her browser. Told her to clear cache. | Resolved | jgreene |
| SD088422 | 2026-09-08 09:25 | STLO | Stono Logistics | Phone | Booking | No slots showing for Labor Day | Terminal closed that day. | Resolved | jgreene |
| SD088451 | 2026-09-09 06:29 | KIDR | Kiawah Drayage | Phone | Website error | Slot board down at 6am | "504 Gateway Time-out" at 6 sharp when new day opened. | Resolved | jgreene |
| SD088485 | 2026-09-09 06:40 | WICA | Windjammer Carriers | Web form | Website error | Slot board down at 6am | Slot board would not load from just before 6 until about 6:10. Spinning, then an error. | Resolved | jgreene |
| SD088520 | 2026-09-09 10:32 | BLTR | Blackwater Transport | Email | Website error | 502 when booking | 502 error page on Book, middle of a quiet morning. Retried, fine. | Resolved | jgreene |
| SD088540 | 2026-09-09 11:14 | GICA | Givhans Carriers | Email | Account | Remove former employee | Login disabled. | Resolved | jgreene |
| SD088549 | 2026-09-09 13:36 | OTIN | Otranto Intermodal | Phone | Display | Looks different today | New version went in last night. Columns moved. | Resolved | jgreene |
| SD088582 | 2026-09-09 15:35 | WACA | Wappoo Carriers | Phone | Website error | 502 when booking | Single 502 on Book. Went through on retry. | Resolved | jgreene |
| SD088611 | 2026-09-10 06:13 | YETR | Yemassee Transport | Phone | Website error | Slot board down at 6am | All four of our dispatchers locked out at release time. | Resolved | apayne |
| SD088632 | 2026-09-10 06:21 | GOLT | Goose Landing Transport | Phone | Website error | Slot board down at 6am | 503 Service Unavailable, refreshing every few seconds, 6:00 to 6:06. | Resolved | jgreene |
| SD088669 | 2026-09-10 06:43 | WACS | Wadboo Container Service | Email | Website error | Slot board down at 6am | Same as yesterday, board dead at 6. Missed the early slots. | Resolved | apayne |
| SD088689 | 2026-09-10 10:50 | COCA | Coosaw Carriers | Phone | Account | Password reset | Reset done. | Resolved | jgreene |
| SD088710 | 2026-09-10 14:19 | YOBH | York Bridge Hauling | Email | Booking | Reefer plugs not listed | Reefers are still booked by phone. | Resolved | jgreene |
| SD088742 | 2026-09-11 06:46 | SWTR | Sweetgrass Transport | Phone | Website error | Slot board down at 6am | Third day running. Who do I talk to about this? | Resolved | jgreene |
| SD088757 | 2026-09-11 09:40 | MACA | Marshside Cartage | Phone | How to | TWIC rules for helpers | Sent to Gate Operations. | Resolved | jgreene |
| SD088761 | 2026-09-14 06:53 | TIHA | Tidewater Hauling | Phone | Website error | Slot board down at 6am | 6am again. Pages come and go, up for a minute then gone for a minute. | Resolved | apayne |
| SD088795 | 2026-09-14 08:15 | WACA | Wappoo Carriers | Phone | Booking | Duplicate appointment | Double booked an import. Only one confirmation email. | Open | cfox |
| SD088802 | 2026-09-14 10:22 | PABC | Palmetto Box Container Service | Email | Account | Two companies, one login | Second login created. | Resolved | jgreene |
| SD088807 | 2026-09-15 06:13 | CLCC | Clements Creek Cartage | Web form | Website error | Slot board down at 6am | Board froze at 5:59. Back by 6:07. | Resolved | jgreene |
| SD088811 | 2026-09-15 08:20 | BUBH | Bulls Bay Hauling | Phone | Booking | Duplicate appointment | Two appointments on file for one container, created seconds apart this morning, customer swears one click. | Open | cfox |
| SD088823 | 2026-09-15 11:11 | CLCC | Clements Creek Cartage | Phone | Printing | Barcode will not scan | Low toner, customer side. | Resolved | jgreene |
| SD088826 | 2026-09-15 23:12 | SHLO | Shipyard Logistics | Email | Sign-in | Sent back to sign-in page | Signs in, page flashes, straight back to sign-in. Did it twice, then OK. | Resolved | jgreene |
| SD088834 | 2026-09-16 05:41 | WERC | Westvaco Road Container Service | Web form | Sign-in | Sent back to sign-in page | Has to sign in two or three times, then it sticks for the day. | Resolved | jgreene |
| SD088843 | 2026-09-16 06:20 |   | Gate Operations | Internal | Gate kiosk | Kiosks 3 and 4 "database error" | DCT lanes 3 and 4 showed database error 6:01 to 6:05, cleared by itself. | Resolved | apayne |
| SD088878 | 2026-09-16 06:42 | CLCC | Clements Creek Cartage | Email | Website error | Slot board down at 6am | Worse today. Errors come back instantly now instead of after a wait. | Resolved | apayne |
| SD088894 | 2026-09-16 06:48 | WACS | Wadboo Container Service | Phone | Website error | Slot board down at 6am | Slot board 500 error at 6:01, 6:02, 6:03. Gave up and phoned gate. | Resolved | apayne |
| SD088902 | 2026-09-16 07:20 | SHLO | Shipyard Logistics | Phone | Sign-in | Sent back to sign-in page | Bounced to login right after password accepted. Reset password, no change. Waited a couple of minutes and it worked. | Resolved | jgreene |
| SD088932 | 2026-09-16 09:48 | PABC | Palmetto Box Container Service | Phone | Booking | Duplicate appointment | Two on file for one box. No-show fee on the spare one from yesterday, wants it reversed. | Open | cfox |
| SD088945 | 2026-09-16 11:58 | ZIRT | Zion Road Transport | Web form | Account | Change of email | Updated. | Resolved | jgreene |
| SD088954 | 2026-09-16 13:05 | DEML | Dewees Motor Lines | Email | Sign-in | Sent back to sign-in page | "Keeps throwing me out." Fine once she is in. | Resolved | jgreene |
| SD088981 | 2026-09-16 16:10 | DEML | Dewees Motor Lines | Phone | Booking | Duplicate appointment | Duplicate, one click, one confirmation. | Open | cfox |
| SD089002 | 2026-09-17 05:55 | PIPC | Pitch Pine Cartage | Phone | Sign-in | Sent back to sign-in page | Two sign-ins needed this morning. Same for both dispatchers in the office. | Resolved | jgreene |
| SD089034 | 2026-09-17 06:14 |   | Gate Operations | Internal | Gate kiosk | Kiosks 3 to 6 down at 6am | Lanes 3 to 6 at DCT, "cannot connect to database", about six minutes. Trucks backed up to the road. | Open | apayne |
| SD089068 | 2026-09-17 06:16 | WACS | Wadboo Container Service | Web form | Website error | Slot board down at 6am | Wants something in writing about the 06:00 slots they missed. Passed to C Fox. | Open | jgreene |
| SD089105 | 2026-09-17 06:22 | RITR | Ridgeville Transport | Web form | Website error | Slot board down at 6am | Took nine tries to get four boxes booked. | Open | apayne |
| SD089133 | 2026-09-17 06:41 | BUBH | Bulls Bay Hauling | Web form | Website error | Slot board down at 6am | Could not book until after 6:06. 500 and 503 errors. | Open | jgreene |
| SD089148 | 2026-09-17 09:32 | BLTR | Blackwater Transport | Email | Sign-in | Sent back to sign-in page | Login loop. Tried Chrome and Edge, same on both. | Resolved | jgreene |
| SD089178 | 2026-09-17 10:12 | LAML | Ladson Motor Lines | Phone | Booking | Duplicate appointment | We show 4429666, 4429674 for one box, HXLU7693271. Only booked it once, got one confirmation. | Open | cfox |
| SD089197 | 2026-09-17 13:15 | YETR | Yemassee Transport | Phone | Booking | Wants slot moved to SFT | Cancelled and rebooked by customer. | Resolved | jgreene |
| SD089218 | 2026-09-17 14:40 | INDR | Intracoastal Drayage | Phone | Booking | Duplicate appointment | Three appointments (4429710, 4429723, 4429729) on file for empty TGRU4821845. She pressed Book once. | Open | cfox |
| SD089226 | 2026-09-18 05:50 | FOHC | Four Holes Container Service | Email | Sign-in | Sent back to sign-in page | Login loop again, third try worked. | Open | jgreene |
| SD089262 | 2026-09-18 06:10 | BUBH | Bulls Bay Hauling | Web form | Website error | Slot board down at 6am | 6am outage again. | Open | jgreene |
| SD089285 | 2026-09-18 06:19 |   | Gate Operations | Internal | Gate kiosk | Kiosk lanes down at 6am again | Same as yesterday. | Open | apayne |
| SD089308 | 2026-09-18 08:33 | TOML | Toogoodoo Motor Lines | Phone | Booking | Duplicate appointment | Two for one box again from this morning. | Open | cfox |
| SD089323 | 2026-09-18 09:02 | BODR | Bohicket Drayage | Phone | Booking | Duplicate appointment | Saw 4429678, 4429696 for SEWU6571130, cancelled one himself. Please make sure he still has an appointment. | Open | cfox |
| SD089343 | 2026-09-18 10:16 | GICA | Givhans Carriers | Email | Sign-in | Sent back to sign-in page | Tried on phone and desktop. Kicked back to sign-in on both, then fine. | Open | jgreene |
| SD089369 | 2026-09-18 11:25 | PABC | Palmetto Box Container Service | Phone | Booking | Duplicate appointment | 4429692, 4429720, 4429742, 4429749 on booking HLX42715258. Got errors, kept trying, has one truck going. | Open | cfox |
| SD089402 | 2026-09-18 13:44 | YOBH | York Bridge Hauling | Email | Booking | Duplicate appointment? | Gate clerk flagged 4429676, 4429721, 4429735, 4429760 as duplicates, all on booking HLX42614522. Customer says no, four trucks, four boxes, leave them alone. | Resolved | cfox |
| SD089438 | 2026-09-18 15:27 | DACT | Daniel Creek Transport | Phone | Account | Password reset | Reset done. | Resolved | jgreene |

… (5 more rows in the original file)

## web\_nginx\_access.log.gz

[Open the file](inputs/web_nginx_access.log.gz) · GZ file, 554 KB

GZ file (554 KB).

## web\_nginx\_error.log

[Open the file](inputs/web_nginx_error.log) · log, 226 KB

```
web01 2026/09/01 04:24:19 [error] 1187#1187: *1015866 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-02&move=EXP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3004/api/slots?terminal=DCT&date=2026-09-02&move=EXP&size=40", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 05:14:59 [error] 1187#1187: *8168732 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-08&move=IMP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3003/api/slots?terminal=DCT&date=2026-09-08&move=IMP&size=40", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 05:54:14 [error] 1187#1187: *4806006 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots/held HTTP/1.1", upstream: "http://127.0.0.1:3002/api/slots/held", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 07:13:36 [error] 1187#1187: *5824127 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "POST /api/login HTTP/1.1", upstream: "http://127.0.0.1:3001/api/login", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 07:14:02 [error] 1203#1203: *1635636 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-08&move=IMP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3004/api/slots?terminal=DCT&date=2026-09-08&move=IMP&size=40", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 07:56:51 [error] 1203#1203: *2655420 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=SFT&date=2026-09-03&move=IMP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3003/api/slots?terminal=SFT&date=2026-09-03&move=IMP&size=40", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 07:59:47 [error] 1203#1203: *5302774 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-04&move=IMP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3004/api/slots?terminal=DCT&date=2026-09-04&move=IMP&size=40", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 08:00:54 [error] 1187#1187: *2470298 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "POST /api/appointments HTTP/1.1", upstream: "http://127.0.0.1:3002/api/appointments", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 08:05:55 [error] 1203#1203: *157995 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-04&move=EXP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3004/api/slots?terminal=DCT&date=2026-09-04&move=EXP&size=40", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 08:15:31 [error] 1187#1187: *9721559 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "POST /api/appointments HTTP/1.1", upstream: "http://127.0.0.1:3002/api/appointments", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 08:47:44 [error] 1187#1187: *7381307 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots/held HTTP/1.1", upstream: "http://127.0.0.1:3001/api/slots/held", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 09:17:46 [error] 1187#1187: *4592772 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "POST /api/session/ping HTTP/1.1", upstream: "http://127.0.0.1:3003/api/session/ping", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 10:55:00 [error] 1187#1187: *1302743 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots/held HTTP/1.1", upstream: "http://127.0.0.1:3001/api/slots/held", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 10:59:47 [error] 1187#1187: *9052778 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "POST /api/login HTTP/1.1", upstream: "http://127.0.0.1:3001/api/login", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 11:16:17 [error] 1203#1203: *4075451 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-02&move=EXP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3004/api/slots?terminal=DCT&date=2026-09-02&move=EXP&size=40", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 11:24:15 [error] 1203#1203: *966756 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-03&move=IMP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3004/api/slots?terminal=DCT&date=2026-09-03&move=IMP&size=40", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 11:28:36 [error] 1187#1187: *9725182 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-02&move=IMP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3001/api/slots?terminal=DCT&date=2026-09-02&move=IMP&size=40", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 11:37:45 [error] 1203#1203: *3529899 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-08&move=IMP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3001/api/slots?terminal=DCT&date=2026-09-08&move=IMP&size=40", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 11:40:49 [error] 1187#1187: *596654 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "POST /api/appointments HTTP/1.1", upstream: "http://127.0.0.1:3003/api/appointments", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 11:48:17 [error] 1187#1187: *7654769 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-03&move=EXP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3003/api/slots?terminal=DCT&date=2026-09-03&move=EXP&size=40", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 11:50:01 [error] 1203#1203: *6640541 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "POST /api/session/ping HTTP/1.1", upstream: "http://127.0.0.1:3001/api/session/ping", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 12:05:22 [error] 1187#1187: *3920419 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-08&move=EXP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3002/api/slots?terminal=DCT&date=2026-09-08&move=EXP&size=40", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 12:19:05 [error] 1187#1187: *632343 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=SFT&date=2026-09-03&move=MTO&size=20 HTTP/1.1", upstream: "http://127.0.0.1:3002/api/slots?terminal=SFT&date=2026-09-03&move=MTO&size=20", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 12:21:08 [error] 1203#1203: *8521264 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-03&move=EXP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3002/api/slots?terminal=DCT&date=2026-09-03&move=EXP&size=40", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 12:35:49 [error] 1187#1187: *4263117 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-04&move=EXP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3001/api/slots?terminal=DCT&date=2026-09-04&move=EXP&size=40", host: "gatepass.hobcawterminals.com"
web01 2026/09/01 12:53:03 [error] 1187#1187: *4737282 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/session HTTP/1.1", upstream: "http://127.0.0.1:3003/api/session", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 13:32:39 [error] 1203#1203: *5154934 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-02&move=IMP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3001/api/slots?terminal=DCT&date=2026-09-02&move=IMP&size=40", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 14:14:10 [error] 1203#1203: *2997575 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "POST /api/appointments HTTP/1.1", upstream: "http://127.0.0.1:3004/api/appointments", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 15:07:00 [error] 1203#1203: *9007325 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-03&move=IMP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3001/api/slots?terminal=DCT&date=2026-09-03&move=IMP&size=40", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 15:12:22 [error] 1203#1203: *7291563 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-03&move=EXP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3002/api/slots?terminal=DCT&date=2026-09-03&move=EXP&size=40", host: "gatepass.hobcawterminals.com"
web02 2026/09/01 15:46:29 [error] 1203#1203: *5093452 recv() failed (104: Connection reset by peer) while reading response header from upstream, client: 10.40.8.10, server: gatepass.hobcawterminals.com, request: "GET /api/slots?terminal=DCT&date=2026-09-04&move=EXP&size=40 HTTP/1.1", upstream: "http://127.0.0.1:3002/api/slots?terminal=DCT&date=2026-09-04&move=EXP&size=40", host: "gatepass.hobcawterminals.com"

… (the rest is in the original file)
```
