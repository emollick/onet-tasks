# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fwd\_three\_bidders\_and\_network\_test.eml

[Open the file](inputs/Fwd_three_bidders_and_network_test.eml) · email, 3 KB

```
From: Ebony Hoffman <ebony@bidblackland.com>
To: Judith Spencer <judith@bidblackland.com>
Cc: Gerald White <gerald@bidblackland.com>
Date: Thu, 22 Jan 2026 11:26:08 -0600
Subject: Fwd: the three bidders + Ravi's network test

Hi Judith,

Here are the three who wrote in, plus the test Ravi sent. I said we would get back to all of them by Monday.

I am holding lot 2261 at the warehouse until somebody tells me who won it. Paddle 1311 called this morning and says it is his at $1,400.

Ebony
Auction Coordinator, Blackland Kitchen & Fixture Auctions


---------- Forwarded message ----------
From: Emma Hunt <emma@huntandhoneycafe.com>
Date: Tue, Jan 20, 2026 at 9:03 PM
Subject: lot 2261 mixer

I was bidding on the 60 qt Hobart tonight, lot 2261, paddle 1187. I put in $1,450 at about quarter past seven and it spun forever and then said something went wrong. I tried to reload and the page would not come up until it was over. I assume that means I lost it? I am pretty upset, I had money set aside for that mixer.

Emma Hunt


---------- Forwarded message ----------
From: Terry Russell <trussell@russellsdiner.net>
Date: Wed, Jan 14, 2026 at 4:40 PM
Subject: bid

Paddle 1043. Bid 425 on the reach in cooler lot 2096 around 2:30 this afternoon. Got an error page. Did it take or not

Terry


---------- Forwarded message ----------
From: Jacqueline Wilson <jwilson@wilsonsupperclub.com>
Date: Fri, Jan 16, 2026 at 11:15 AM
Subject: Error when bidding this morning

Good morning. I bid $375 on lot 2204 (the bar stools) a little after 10:40 today and got a plain white page that said 502. It was instant, no waiting. Everything else on the site was working and quick. I did not try again because I did not want to bid against myself. Could you confirm my bid is in? My paddle is 1262.

Thank you,
Jacqueline Wilson


---------- Forwarded message ----------
From: Ravi Castro <ravi@castroitservices.com>
Date: Wed, Jan 21, 2026 at 10:31 AM
Subject: Re: Error when bidding this morning

Hi Ebony, I do the computers for Jacqueline. I ran a trace to your bidding site this morning. Look at hop 6, almost 70% packet loss! That router is your problem. Your hosting company needs to fix it or route around it.

Start: 2026-01-21T10:18:44-0600
HOST: supperclub-office              Loss%   Snt   Last   Avg  Best  Wrst StDev
  1.|-- 192.168.1.1                   0.0%   200    0.6   0.7   0.4   3.1   0.3
  2.|-- 10.61.0.1                     0.0%   200    8.1   8.8   6.9  19.4   1.8
  3.|-- 100.64.14.9                   0.0%   200    9.0   9.3   7.4  22.7   2.0
  4.|-- 198.51.100.41                 0.0%   200   10.2  10.6   8.8  24.0   2.1
  5.|-- 198.51.100.130                0.5%   200   11.9  12.0  10.1  31.6   2.6
  6.|-- 203.0.113.17                 68.5%   200   12.7  14.9  11.0  58.3   7.2
  7.|-- 203.0.113.66                  0.0%   200   12.5  12.8  11.1  25.9   1.9
  8.|-- edge-dal-1.llanoridgehost     0.0%   200   12.9  13.1  11.4  26.2   1.9

Ravi Castro
Castro IT Services
```

## LlanoRidge\_Managed\_Virtual\_Service\_Guide\_v5.2.pdf

[Open the file](inputs/LlanoRidge_Managed_Virtual_Service_Guide_v5.2.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
Llano Ridge Hosting | Managed Virtual Service Guide v5.2
Page 1
Llano Ridge Hosting
Managed Virtual Service Guide
Version 5.2, effective September 1, 2025. Applies to all Managed Virtual (MV) servers in the DAL data center.
1. Who looks after what
Managed Virtual is a shared-responsibility service. We run everything from the rack up to the operating system.
You run what makes your site yours.
Area
Llano Ridge
Customer
Hypervisors, block storage, network, edge
Yes
Operating system patches, root access
Yes
Image backups
Runs them, sets the schedule
May hold, start and restore from
the panel
nginx, PHP-FPM and MariaDB configuration
files
Installs defaults; advises on
request
Owns and edits (sudo group
webops)
Application code, cron jobs, data, database
dumps
Yes
DNS for your domain
On request
Yes
2. Plans
All MV plans use the same block storage pools, edge and backup service. The plan sets vCPU, memory and
the ceiling on the server's data volume. Volumes are held at the ceiling and do not burst above it.
Plan
vCPU
Memory
Volume ceiling, read + write
Throughput ceiling
Monthly
MV-4
4
8 GB
1,500 IOPS
60 MB/s
$368
MV-8
8
16 GB
3,000 IOPS
125 MB/s
$689
MV-16
16
32 GB
6,000 IOPS
250 MB/s
$1,148
MV-32
32
64 GB
12,000 IOPS
400 MB/s
$2,095
Plan changes take one restart of about four minutes. The server stays on its current hypervisor when there is
room on it, and keeps its volume ID and its backup group.
3. Block storage
Each server has a system volume (vda) and a data volume (vdb). Data volumes live on replicated NVMe pools.
Ceilings are enforced at the hypervisor. The node agent on each server reports volume statistics every 5
minutes; customers can export them from the panel for up to 18 days.
Platform Engineering keeps per-volume latency records at the hypervisor for 60 days. These are not shown in
the panel. Support can request them for a named volume and time range.

--- page 2 of 4 ---
Llano Ridge Hosting | Managed Virtual Service Guide v5.2
Page 2
4. Edge
All web traffic enters through two edge nodes in DAL, edge-dal-1 and edge-dal-2. The edge terminates TLS,
caches static files and passes everything else to your server. These settings are platform-wide and cannot be
changed for one customer.
Setting
Value
TLS
1.2 and 1.3, certificates renewed automatically
Connect timeout to origin
5 s
Read timeout from origin
30 s, then 504 to the visitor
Connection reuse to origin
On. Idle connections kept up to 75 s
Retry to origin
GET and HEAD, once. Other methods are not retried
Max request body
64 MB
HTTP to origin
HTTP/1.1, port 8080, private network
Edge request exports can be provided on a ticket. Each request carries an ID, passed to your server in the
X-Request-Id header. In the export, ut is time spent waiting on the origin, uconn shows whether the origin
connection was new or reused, and uidle is how long a reused connection had been sitting idle.
5. Monitoring
We check every customer site once a minute from two places by requesting the home page through the edge.
A site is down when both checks fail three times in a row. We also watch hypervisor CPU, memory and the
average latency of each storage pool. Pool figures on the status page are 24-hour averages.
6. Panel access and tickets
Anyone listed as a technical contact on the account can open tickets, reply to them and export data. Ticket
replies and attachments can be read by every contact on the account, by Llano Ridge staff and by our on-call
contractors. Attachments may be up to 20 MB: .xlsx, .csv, .pdf, .docx, .txt, .log, .png.
7. Image backups
Image backups are included with the Image Backup add-on. The hypervisor takes a live image of the server's
volumes every night while the server stays up. Images are kept for 14 days in a separate datastore.
7.1 Backup groups
Every server belongs to a backup group, which sets when its run starts. Groups belong to hypervisors, so a
change of group means a live migration to a hypervisor in the new group. The server pauses for under five
seconds during a live migration and keeps its addresses.

--- page 3 of 4 ---
Llano Ridge Hosting | Managed Virtual Service Guide v5.2
Page 3
Group
Start (UTC)
Hypervisors
A
21:00
hv-dal-02, 03
B
23:00
hv-dal-05, 06, 07
C
01:00
hv-dal-10, 11, 12
D
03:00
hv-dal-14, 15
E
05:00
hv-dal-16, 17, 18
F
07:00
hv-dal-20, 21
G
09:00
hv-dal-22, 23, 24
H
11:00
hv-dal-26, 27
A run takes as long as the server's data requires. Most MV-8 servers finish in under an hour. If a datastore is
busy a run may start late or be skipped, and the job report shows it.
7.2 Changing group
Ask on a ticket, naming the server, the group you want and a second choice. Requests received by 5:00 PM
Central count from that business day; later ones count from the next. The move is made in the first 06:00 to
08:00 UTC change window after three further full business days have passed. There is no charge for one
change a year.
7.3 Holding a run
We can hold a single run. Ask on a ticket at least 24 hours before it is due to start and give the start date and
time of the run in UTC. A held run is not made up later. Limit: two holds per server per calendar month.
7.4 On-demand images
You can start an image yourself from the panel at any time (Backups > Run now). It works the same way as the
nightly run and takes about as long. Switching off the add-on deletes stored images after 72 hours.
8. Maintenance and change windows
Planned platform maintenance happens on Sundays between 06:00 and 08:00 UTC, and is announced by
email to technical contacts at least five days ahead. Other changes to single servers, including live migrations,
use the daily 06:00 to 08:00 UTC change window.
9. Support hours and priority
Priority
Use it for
First reply
P1
Site down for all visitors
15 minutes, 24 x 7
P2
Site degraded, or a business deadline at risk within seven days
2 hours, 24 x 7
P3
Questions, advice, single-feature faults
1 business day
P4
Requests with no time pressure
3 business days
Business hours are 8:00 AM to 5:00 PM Central, Monday to Friday, except federal holidays.

--- page 4 of 4 ---
Llano Ridge Hosting | Managed Virtual Service Guide v5.2
Page 4
10. Asking for Platform Engineering
First-line support can see the panel, the edge and the status page. Hypervisor, storage and backup questions
go to Platform Engineering. They work from the ticket alone and do not call customers, so a request needs to
stand by itself. Please give: server and volume IDs; what visitors see, and how many; exact times in UTC; a
few request IDs; what you have already ruled out; what you want done and by when; and one named contact
with a phone number or email.
11. Contacts
Support portal: panel.llanoridgehosting.com  |  support@llanoridgehosting.com  | 
accounts@llanoridgehosting.com
```

## LlanoRidge\_Service\_Order\_and\_SLA\_MSA-4471.pdf

[Open the file](inputs/LlanoRidge_Service_Order_and_SLA_MSA-4471.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Llano Ridge Hosting, LLC | LR-SO-25-0317-2 | MSA-4471
Page 1
Llano Ridge Hosting, LLC
Service Order and Service Level Schedule
Order LR-SO-25-0317-2  |  Master Services Agreement MSA-4471  |  Account 20417
Part 1. Service Order
Customer
Blackland Kitchen & Fixture Auctions, LLC, 2914 Commonwealth Dr, Dallas, TX 75247
Signed for customer
Judith Spencer, Owner, March 17, 2025
Signed for provider
Jacob Henderson, Account Manager, March 18, 2025
In service
March 24, 2025
Term
24 months from in-service date, then month to month
Technical contacts
Gerald White; second contact to be named by customer
Item
Detail
Monthly
Virtual Server MV-8
ID MV8-DAL-20417, hypervisor hv-dal-11
$689.00
Data volume
vol-7c41e, 400 GB, 3,000 IOPS ceiling
included
Image Backup add-on
Nightly, 14 days, backup group C
$48.00
Managed Edge
bid.bidblackland.com, bidblackland.com
$75.00
Total before tax
$812.00
The customer may move to a larger plan at any time at the then-current price. A move to a larger plan starts a
new 24-month term. A move to a smaller plan is allowed at the end of the term.
Part 2. Service Level Schedule
2.1 Availability
The Virtual Server and Managed Edge will be available 99.95% of each calendar month. The service is
available when the provider's monitoring, described in the Service Guide, can reach it.
2.2 Volume performance
The average write latency of each data volume will stay below 20 milliseconds in every 5-minute interval. An
interval that does not meet this is a Degraded Interval. Intervals are measured by the node agent or at the
hypervisor. If the two disagree, the hypervisor record is used.
2.3 What does not count
An interval or outage does not count when it results from: (a) planned maintenance announced under section 8
of the Service Guide; (b) a volume working at 90% or more of its IOPS or throughput ceiling; (c) the customer's
software, configuration or instructions; (d) suspension under the Master Services Agreement; or (e) events
outside the provider's reasonable control.
2.4 Service credits
Credits are a percentage of the monthly fee for the affected Virtual Server. Add-ons, edge and taxes are not
included.

--- page 2 of 2 ---
Llano Ridge Hosting, LLC | LR-SO-25-0317-2 | MSA-4471
Page 2
Availability in the month
Degraded time in the month
Credit
99.95% or more
Under 60 minutes
None
99.50% to 99.94%
60 to 179 minutes
10%
99.00% to 99.49%
180 to 359 minutes
20%
Under 99.00%
360 minutes or more
30%
Degraded time is the number of Degraded Intervals multiplied by five minutes. Only one column applies in any
month, whichever gives the larger credit. Credits are capped at 30% of the fee for that month.
2.5 Asking for a credit
The customer must ask on a support ticket within 30 days after the interval or outage, and state the dates and
times relied on. Intervals older than that are not eligible. Credits are applied to the next invoice. Credits are the
customer's only remedy for a missed service level.
2.6 Ending the agreement early
If the same service level is missed in three calendar months in any six, and a credit was requested in each of
them, the customer may end this order without charge on 30 days' written notice.
Part 3. General
Calendar months are measured in UTC. The Service Guide current on the date of the event applies. If this
order and the Service Guide disagree, this order applies. Notices go to the contacts named above.
Remainder of the Master Services Agreement held on file. Copy available from accounts@llanoridgehosting.com.
```

## Sale\_calendar\_and\_site\_changes.xlsx

[Open the file](inputs/Sale_calendar_and_site_changes.xlsx) · Excel workbook, 9 KB

**Sheet: Sales**

| Sale no. | Date | Day | Bidding closes (CT) | Last lot closes (CT) | Lots | Registered bidders | What | Notes |
|---|---|---|---|---|---|---|---|---|
| 413 | 2025-10-07 | Tue | 7:00 PM | 7:40 PM | 145 | 403 | Bakery &amp; coffee |   |
| 414 | 2025-10-09 | Thu | 7:00 PM | 7:40 PM | 111 | 551 | Pizzeria closeout |   |
| 415 | 2025-10-14 | Tue | 7:00 PM | 7:40 PM | 113 | 422 | Mixed consignment |   |
| 416 | 2025-10-16 | Thu | 7:00 PM | 7:40 PM | 119 | 510 | Taqueria closeout |   |
| 417 | 2025-10-21 | Tue | 7:00 PM | 7:40 PM | 132 | 523 | Hotel banquet surplus |   |
| 418 | 2025-10-23 | Thu | 7:00 PM | 7:40 PM | 133 | 526 | Catering company surplus |   |
| 419 | 2025-10-28 | Tue | 7:00 PM | 7:40 PM | 120 | 590 | Bar &amp; smallwares |   |
| 420 | 2025-10-30 | Thu | 7:00 PM | 7:40 PM | 147 | 419 | Mixed consignment |   |
| 421 | 2025-11-04 | Tue | 7:00 PM | 7:40 PM | 135 | 467 | School kitchen surplus |   |
| 422 | 2025-11-06 | Thu | 7:00 PM | 7:40 PM | 92 | 502 | Refrigeration |   |
| 423 | 2025-11-11 | Tue | 7:00 PM | 7:40 PM | 99 | 445 | Bakery &amp; coffee |   |
| 424 | 2025-11-13 | Thu | 7:00 PM | 7:40 PM | 131 | 523 | Pizzeria closeout |   |
| 425 | 2025-11-18 | Tue | 7:00 PM | 7:40 PM | 134 | 429 | Mixed consignment |   |
| 426 | 2025-11-20 | Thu | 7:00 PM | 7:40 PM | 131 | 462 | Taqueria closeout |   |
| 427 | 2025-11-25 | Tue | 7:00 PM | 7:40 PM | 157 | 415 | Hotel banquet surplus |   |
|   | 2025-11-27 | Thu | no sale |   |   |   |   | Holiday |
| 428 | 2025-12-02 | Tue | 7:00 PM | 7:40 PM | 127 | 567 | Catering company surplus |   |
| 429 | 2025-12-04 | Thu | 7:00 PM | 7:40 PM | 128 | 470 | Bar &amp; smallwares |   |
| 430 | 2025-12-09 | Tue | 7:00 PM | 7:40 PM | 110 | 412 | Mixed consignment |   |
| 431 | 2025-12-11 | Thu | 7:00 PM | 7:40 PM | 107 | 576 | School kitchen surplus |   |
| 432 | 2025-12-16 | Tue | 7:00 PM | 7:40 PM | 127 | 515 | Refrigeration |   |
| 433 | 2025-12-18 | Thu | 7:00 PM | 7:40 PM | 108 | 576 | Bakery &amp; coffee |   |
|   | 2025-12-23 | Tue | no sale |   |   |   |   | Holiday |
|   | 2025-12-25 | Thu | no sale |   |   |   |   | Holiday |
|   | 2025-12-30 | Tue | no sale |   |   |   |   | Holiday |
|   | 2026-01-01 | Thu | no sale |   |   |   |   | Holiday |
| 434 | 2026-01-06 | Tue | 7:00 PM | 7:40 PM | 138 | 487 | Pizzeria closeout |   |
| 435 | 2026-01-08 | Thu | 7:00 PM | 7:40 PM | 163 | 655 | Mixed consignment |   |
| 436 | 2026-01-10 | Sat | 1:00 PM | 1:40 PM | 78 | 702 | Lakewood steakhouse closeout | Saturday by request of the landlord |
| 437 | 2026-01-13 | Tue | 7:00 PM | 7:40 PM | 92 | 451 | Hotel banquet surplus |   |
| 438 | 2026-01-15 | Thu | 7:00 PM | 7:40 PM | 117 | 498 | Catering company surplus |   |
| 439 | 2026-01-20 | Tue | 7:00 PM | 7:40 PM | 129 | 522 | Bar &amp; smallwares |   |
| 440 | 2026-01-22 | Thu | 7:00 PM | 7:40 PM | 124 | 476 | Mixed consignment |   |
| 441 | 2026-01-27 | Tue | 7:00 PM | 7:40 PM | 119 |   | School kitchen surplus |   |
| 442 | 2026-01-29 | Thu | 7:00 PM | 9:40 PM | 612 | 1140 | Casa Linda Cafeterias, all five locations | Biggest sale we have ever had. 1,140 registered as of Jan 22 |
| 443 | 2026-02-03 | Tue | 7:00 PM | 7:40 PM |   |   | Bakery &amp; coffee |   |
| 444 | 2026-02-05 | Thu | 7:00 PM | 7:40 PM |   |   | Pizzeria closeout |   |
| 445 | 2026-02-10 | Tue | 7:00 PM | 7:40 PM |   |   | Mixed consignment |   |
| 446 | 2026-02-12 | Thu | 7:00 PM | 7:40 PM |   |   | Taqueria closeout |   |
| 447 | 2026-02-17 | Tue | 7:00 PM | 7:40 PM |   |   | Hotel banquet surplus |   |
| 448 | 2026-02-19 | Thu | 7:00 PM | 7:40 PM |   |   | Catering company surplus |   |
| 449 | 2026-02-24 | Tue | 7:00 PM | 7:40 PM |   |   | Bar &amp; smallwares |   |
| 450 | 2026-02-26 | Thu | 7:00 PM | 9:00 PM |   |   | Deep Ellum Beer Hall liquidation |   |
| 451 | 2026-03-03 | Tue | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 452 | 2026-03-05 | Thu | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 453 | 2026-03-10 | Tue | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 454 | 2026-03-12 | Thu | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 455 | 2026-03-17 | Tue | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 456 | 2026-03-19 | Thu | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 457 | 2026-03-24 | Tue | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 458 | 2026-03-26 | Thu | 7:00 PM | 9:00 PM |   |   | Richland Hills ISD kitchens |   |
| 459 | 2026-03-31 | Tue | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 460 | 2026-04-02 | Thu | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 461 | 2026-04-07 | Tue | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 462 | 2026-04-09 | Thu | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 463 | 2026-04-14 | Tue | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 464 | 2026-04-16 | Thu | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 465 | 2026-04-21 | Tue | 7:00 PM | 7:40 PM |   |   | TBD |   |
| 466 | 2026-04-23 | Thu | 7:00 PM | 7:40 PM |   |   | TBD |   |

… (2 more rows in the original file)

**Sheet: Site changes**

| Date | Time (CT) | Who | What | Why |
|---|---|---|---|---|
| 2025-09-22 | 10:30 AM | Gerald | New home page photos |   |
| 2025-10-21 | 9:15 AM | Gerald | Buyer's premium text updated to 15% | Judith asked |
| 2025-11-03 | 11:00 AM | Gerald | Bid history panel on lot pages | Bidders asked for it |
| 2025-11-14 | 4:20 PM | Gerald | nginx: keepalive\_timeout 90s to 20s, gzip on for JSON | Saw a couple hundred idle connections, looked wasteful |
| 2025-11-21 | 9:40 AM | Gerald | PHP workers 30 to 40 | Sale night lockups |
| 2025-11-24 | 8:30 AM | Gerald | Bid history panel switched off | Llano Ridge thought it might be the cause |
| 2025-12-09 | 1:10 PM | Gerald | PHP and library updates |   |
| 2025-12-16 | 10:00 AM | Gerald | Holiday closing banner |   |
| 2026-01-02 | 9:00 AM | Gerald | Holiday banner off |   |
| 2026-01-14 | 2:05 PM | Gerald | Renamed category Refrigeration to Coolers &amp; Freezers, ran reindex-lots --full | Finished 3:01 PM |
| 2026-01-19 | 11:20 AM | Gerald | Casa Linda landing page | Jan 29 sale |

## Ticket\_LRH-48213\_export.pdf

[Open the file](inputs/Ticket_LRH-48213_export.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Support Portal export | LRH-48213
Page 1
Llano Ridge Support Portal
Ticket LRH-48213
Bidding pages slow / erroring on sale nights
Server
MV8-DAL-20417 (bid.bidblackland.com)
Status
Waiting on customer
Priority
P3
Opened
Wed Nov 19, 2025 9:12 AM CT
Exported
Fri Jan 23, 2026 8:41 AM CT
#1   Gerald White, Blackland
Wed Nov 19, 2025 9:12 AM
Hi, our bidding site locked up last night around when the sale started closing, so a bit after 7. Spinning wheel,
then an error page on a lot of bids. It came back by itself maybe quarter to 8. I think the same thing happened
on the 4th and the 13th. We were fine all spring, summer and October. Is something going on over there?
#2   Jason Walsh, Llano Ridge Support
Wed Nov 19, 2025 2:47 PM
Hello Gerald, thanks for reaching out. I checked your server and everything looks healthy from our side. Uptime
for November is 100% and there are no open incidents in DAL. We have made no changes to your server or
the storage pool since October 5.
Did anything change on your site around that time?
#3   Gerald White, Blackland
Wed Nov 19, 2025 3:20 PM
We put out a new bid history panel on Nov 3, that is about it. I can turn it off.
#4   Jason Walsh, Llano Ridge Support
Wed Nov 19, 2025 3:58 PM
That does line up. New features often add database load that only shows when the site is busy. I would look
there first. I will close this for now, just reply to reopen.
#5   Gerald White, Blackland
Wed Jan 7, 2026 8:55 AM
Reopening. Same again last night, closing was a mess from about 7:00 to 7:40. Bid history panel has been off
since Nov 24 so it is not that. I also gave PHP more workers in November (30 to 40) and it made no difference I
can see. We also get the odd bid failing in the middle of a quiet day, which is new since the fall too.
#6   Jason Walsh, Llano Ridge Support
Wed Jan 7, 2026 11:31 AM
Hello Gerald, I have had another look. Uptime for December and January to date is 100%. Average write
latency on pool dal-nvme-03 is 1.8 ms over 24 hours, which is excellent, and your hypervisor is at 41% CPU
with no contention. If this was our hardware other customers on the pool would be calling too.
If it happens again please send the exact time. Also a reminder that planned hypervisor maintenance takes
place this Sunday, January 11, 06:00 to 08:00 UTC, as emailed to technical contacts on January 5.

--- page 2 of 2 ---
Support Portal export | LRH-48213
Page 2
#7   Gerald White, Blackland
Wed Jan 14, 2026 3:06 PM
It is happening right now, or was. Bidding very slow from a bit after 2 until 3 today. Last night 7 to 7:40 as well.
#8   Jason Walsh, Llano Ridge Support
Thu Jan 15, 2026 10:22 AM
Thank you, that was helpful. For Wednesday afternoon I can see your data volume sitting at its 3,000 IOPS
ceiling from 2:05 to 3:00 PM. That is the plan limit. Your server is asking for more disk than an MV-8 includes,
and that would explain the evenings too.
#9   Jason Walsh, Llano Ridge Support
Fri Jan 16, 2026 4:15 PM
Following up. I also looked at the PHP log on your server and found this on sale nights:
[15-Jan-2026 19:01:37] WARNING: [pool www] server reached pm.max_children
    setting (40), consider raising it
2026/01/15 19:05:02 [error] 1042#1042: *902214 connect() to
    unix:/run/php/php8.2-fpm.sock failed (11: Resource temporarily
    unavailable) while connecting to upstream
So the site runs out of PHP workers when bidding picks up. I recommend setting pm.max_children to 150.
Together with a larger plan that should take care of it. I have asked Jacob to send pricing.
#10   Jacob Henderson, Llano Ridge Accounts
Tue Jan 20, 2026 10:04 AM
Hi Gerald, hi Judith. Jason filled me in. MV-16 doubles your CPU, memory and disk ceiling for $1,148.00 a
month in place of $689.00. If you confirm by Wednesday Jan 28 we can do the changeover that night, before
your big sale on the 29th. Happy to help you grow!
#11   Gerald White, Blackland
Wed Jan 21, 2026 8:37 AM
Last night was as bad as any of them. Three customers have written in. Before we spend more money we
would like to understand this. Can you send us your own log of the bid requests? And could it be the network,
one of our bidders sent in a test that shows big packet loss on the way to you.
#12   Jason Walsh, Llano Ridge Support
Thu Jan 22, 2026 9:50 AM
Hello Gerald, the edge export for January 5 to 22 will be in your panel tomorrow morning. I do not see any
network fault on our side.
To be straightforward with you, if this was our platform you would see it every night and not only when you run
a sale. It follows your traffic. I do not think there is more first-line support can do here without the plan change.
If you still want Platform Engineering to look, please reply with the details listed in section 10 of the Service
Guide and I will pass it on. Otherwise I will close the ticket at end of day Monday, January 26.
Jason Walsh
Support Engineer, Llano Ridge Hosting
```

## accepted\_bids\_export.csv

[Open the file](inputs/accepted_bids_export.csv) · CSV table, 381 KB

| bid\_id | lot\_no | bidder\_no | amount\_usd | received\_ct | committed\_ct | request\_id |
|---|---|---|---|---|---|---|
| 418807 | 1644 | 1372 | 30 | 2026-01-05 08:02:50.773 | 2026-01-05 08:02:50.917 | 3315b89948b66ad9 |
| 418808 | 1688 | 1300 | 210 | 2026-01-05 08:21:50.799 | 2026-01-05 08:21:50.892 | 8198648eae4c3c30 |
| 418809 | 1708 | 1283 | 70 | 2026-01-05 08:26:09.606 | 2026-01-05 08:26:09.691 | c84174088788e991 |
| 418810 | 1882 | 1403 | 60 | 2026-01-05 08:32:37.646 | 2026-01-05 08:32:37.764 | ccb07b5bb34bae42 |
| 418812 | 1712 | 1015 | 300 | 2026-01-05 08:49:30.782 | 2026-01-05 08:49:30.880 | b2e042bd07bc36c5 |
| 418814 | 1831 | 1169 | 300 | 2026-01-05 08:52:25.162 | 2026-01-05 08:52:25.220 | 389fd599fc3e21d8 |
| 418816 | 1700 | 1306 | 110 | 2026-01-05 10:04:46.780 | 2026-01-05 10:04:46.863 | 4debc1c9b431d6f0 |
| 418818 | 1668 | 1448 | 275 | 2026-01-05 10:10:06.271 | 2026-01-05 10:10:06.397 | 5b1f2a1cd4f8feee |
| 418820 | 1682 | 1106 | 220 | 2026-01-05 10:31:17.682 | 2026-01-05 10:31:17.853 | 3f20674907281c02 |
| 418822 | 1635 | 1440 | 160 | 2026-01-05 11:00:42.089 | 2026-01-05 11:00:42.248 | c526c4e1c08309a5 |
| 418823 | 1858 | 1189 | 210 | 2026-01-05 11:05:11.531 | 2026-01-05 11:05:11.667 | 6a4d0a3c1b1242c0 |
| 418825 | 1624 | 1540 | 55 | 2026-01-05 11:51:28.888 | 2026-01-05 11:51:28.915 | c740f3018eabcc31 |
| 418827 | 1749 | 1517 | 110 | 2026-01-05 11:56:24.274 | 2026-01-05 11:56:24.520 | d5dae831974a0f4c |
| 418829 | 1604 | 1392 | 210 | 2026-01-05 12:06:33.971 | 2026-01-05 12:06:34.071 | 71996c8704b27f7d |
| 418830 | 1796 | 1519 | 55 | 2026-01-05 12:09:26.014 | 2026-01-05 12:09:26.085 | 89b93240bb5152b2 |
| 418832 | 1702 | 1025 | 275 | 2026-01-05 12:10:43.512 | 2026-01-05 12:10:43.570 | 857f311de3d0bb1c |
| 418834 | 1708 | 1013 | 75 | 2026-01-05 12:18:55.229 | 2026-01-05 12:18:55.323 | ac6b486effa460d0 |
| 418836 | 1618 | 1385 | 120 | 2026-01-05 12:22:20.759 | 2026-01-05 12:22:20.813 | c4a798a2f5847b92 |
| 418838 | 1662 | 1021 | 210 | 2026-01-05 12:26:16.559 | 2026-01-05 12:26:16.703 | b2cac8ec69c01a94 |
| 418840 | 1893 | 1069 | 45 | 2026-01-05 12:40:22.971 | 2026-01-05 12:40:23.036 | d8b145363e14be05 |
| 418841 | 1648 | 1352 | 80 | 2026-01-05 12:46:18.425 | 2026-01-05 12:46:18.561 | 20b2b98b0a0b9ed8 |
| 418843 | 1700 | 1256 | 130 | 2026-01-05 12:46:41.080 | 2026-01-05 12:46:41.117 | 4f847695c178ff10 |
| 418844 | 1618 | 1321 | 130 | 2026-01-05 12:53:37.436 | 2026-01-05 12:53:37.537 | f06d6f13a83f64ec |
| 418845 | 1605 | 1517 | 80 | 2026-01-05 14:07:42.889 | 2026-01-05 14:07:42.973 | a3ba251abc0531c7 |
| 418847 | 1895 | 1508 | 500 | 2026-01-05 14:10:42.163 | 2026-01-05 14:10:42.338 | 290c0d4e6cf862a0 |
| 418849 | 1737 | 1100 | 120 | 2026-01-05 14:13:06.790 | 2026-01-05 14:13:06.914 | 96ab3e24ea311c2c |
| 418850 | 1684 | 1508 | 160 | 2026-01-05 14:22:09.846 | 2026-01-05 14:22:09.971 | 2cae06973693d3f0 |
| 418851 | 1877 | 1009 | 275 | 2026-01-05 14:29:04.151 | 2026-01-05 14:29:04.247 | 0ef944d9dc59453a |
| 418853 | 1840 | 1173 | 55 | 2026-01-05 14:40:07.727 | 2026-01-05 14:40:07.834 | 3791757d57844367 |
| 418855 | 1682 | 1502 | 240 | 2026-01-05 14:55:06.361 | 2026-01-05 14:55:06.454 | ac5ae8d633df025e |
| 418857 | 1700 | 1025 | 140 | 2026-01-05 15:07:46.405 | 2026-01-05 15:07:46.508 | b936e15ac2522fe0 |
| 418859 | 1697 | 1377 | 55 | 2026-01-05 15:07:49.940 | 2026-01-05 15:07:50.096 | 1d62def330ca9cb5 |
| 418861 | 1656 | 1112 | 160 | 2026-01-05 15:08:28.769 | 2026-01-05 15:08:28.968 | 348bf34cbb6a349d |
| 418862 | 1735 | 1545 | 60 | 2026-01-05 16:08:28.580 | 2026-01-05 16:08:28.673 | 0c61231017b5567d |
| 418864 | 1722 | 1456 | 85 | 2026-01-05 16:11:20.025 | 2026-01-05 16:11:20.153 | 9de9effc175af6cf |
| 418865 | 1639 | 1372 | 85 | 2026-01-05 16:56:18.432 | 2026-01-05 16:56:18.547 | 4950e0e0505fd76a |
| 418866 | 1702 | 1200 | 375 | 2026-01-05 17:07:13.481 | 2026-01-05 17:07:13.559 | 87c9cd5dece553af |
| 418867 | 1694 | 1281 | 30 | 2026-01-05 17:16:37.652 | 2026-01-05 17:16:37.725 | bf4018f7f02ceb28 |
| 418868 | 1663 | 1142 | 220 | 2026-01-05 17:25:26.426 | 2026-01-05 17:25:26.547 | 0b28f151efaab468 |
| 418870 | 1709 | 1449 | 55 | 2026-01-05 17:49:35.113 | 2026-01-05 17:49:35.214 | 9419856f80e61845 |
| 418871 | 1664 | 1440 | 35 | 2026-01-05 17:50:22.092 | 2026-01-05 17:50:22.192 | f18f2ef5f444d5c6 |
| 418873 | 1694 | 1041 | 50 | 2026-01-05 17:55:22.817 | 2026-01-05 17:55:22.885 | ae38457d122361d2 |
| 418874 | 1860 | 1244 | 275 | 2026-01-05 18:18:46.190 | 2026-01-05 18:18:46.285 | 5f75364d5fc04061 |
| 418875 | 1729 | 1111 | 30 | 2026-01-05 18:53:24.781 | 2026-01-05 18:53:24.903 | 346c29a5e4b205b6 |
| 418877 | 1719 | 1397 | 80 | 2026-01-05 18:54:17.471 | 2026-01-05 18:54:17.589 | 729e82f1781e62ac |
| 418879 | 1650 | 1452 | 80 | 2026-01-05 18:58:26.526 | 2026-01-05 18:58:26.609 | 2af591eb0c95319c |
| 418880 | 1864 | 1358 | 220 | 2026-01-05 20:00:12.766 | 2026-01-05 20:00:12.869 | 8d1212d32ec62fdf |
| 418881 | 1637 | 1268 | 275 | 2026-01-05 20:42:19.768 | 2026-01-05 20:42:19.887 | 47f727efe410e06d |
| 418883 | 1736 | 1282 | 300 | 2026-01-05 21:32:21.026 | 2026-01-05 21:32:21.142 | fdd20dcb095798e3 |
| 418885 | 1723 | 1247 | 55 | 2026-01-05 21:53:00.650 | 2026-01-05 21:53:00.692 | e2ebf17fd423668b |
| 418887 | 1789 | 1264 | 160 | 2026-01-05 21:55:57.340 | 2026-01-05 21:55:57.389 | 1bde13f15e5b74a5 |
| 418889 | 1655 | 1538 | 425 | 2026-01-06 06:35:04.425 | 2026-01-06 06:35:04.501 | 2838c6e2fe007ad0 |
| 418890 | 1676 | 1290 | 30 | 2026-01-06 08:05:04.675 | 2026-01-06 08:05:04.747 | fc62bf620a4c31b4 |
| 418891 | 1621 | 1047 | 210 | 2026-01-06 08:23:17.181 | 2026-01-06 08:23:17.302 | e89c97ef8dc0288c |
| 418892 | 1706 | 1366 | 110 | 2026-01-06 08:40:44.271 | 2026-01-06 08:40:44.386 | 4637c3e493a74536 |
| 418894 | 1713 | 1486 | 55 | 2026-01-06 08:41:57.110 | 2026-01-06 08:41:57.210 | e0861d5463081013 |
| 418896 | 1772 | 1512 | 170 | 2026-01-06 08:42:58.062 | 2026-01-06 08:42:58.124 | 16a3fc1def7526a6 |
| 418898 | 1707 | 1071 | 110 | 2026-01-06 10:42:21.201 | 2026-01-06 10:42:21.312 | 1fde2a6372746934 |
| 418899 | 1747 | 1314 | 240 | 2026-01-06 11:02:04.840 | 2026-01-06 11:02:04.910 | b304f4aba0c58dd6 |

… (4,442 more rows in the original file)

## backup\_jobs\_MV8-DAL-20417.csv

[Open the file](inputs/backup_jobs_MV8-DAL-20417.csv) · CSV table, 11 KB

| job\_id | server\_id | volume\_id | backup\_group | scheduled\_utc | started\_utc | finished\_utc | gb\_read | result | note |
|---|---|---|---|---|---|---|---|---|---|
| 661423 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-07 01:00:00 | 2025-10-07 01:00:32 | 2025-10-07 01:44:37 | 226.0 | OK |   |
| 661642 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-08 01:00:00 | 2025-10-08 01:00:28 | 2025-10-08 01:43:38 | 214.3 | OK |   |
| 661855 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-09 01:00:00 | 2025-10-09 01:00:29 | 2025-10-09 01:46:48 | 232.2 | OK |   |
| 662082 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-10 01:00:00 | 2025-10-10 01:00:28 | 2025-10-10 01:41:27 | 207.6 | OK |   |
| 662263 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-11 01:00:00 | 2025-10-11 01:00:26 | 2025-10-11 01:46:36 | 231.9 | OK |   |
| 662487 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-12 01:00:00 | 2025-10-12 01:00:09 | 2025-10-12 01:41:35 | 212.9 | OK |   |
| 662705 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-13 01:00:00 | 2025-10-13 01:00:08 | 2025-10-13 01:45:06 | 233.8 | OK |   |
| 662924 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-14 01:00:00 | 2025-10-14 01:00:16 | 2025-10-14 01:38:39 | 200.7 | OK |   |
| 663120 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-15 01:00:00 | 2025-10-15 01:00:37 | 2025-10-15 01:45:18 | 224.3 | OK |   |
| 663352 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-16 01:00:00 | 2025-10-16 01:00:07 | 2025-10-16 01:40:01 | 206.2 | OK |   |
| 663539 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-17 01:00:00 | 2025-10-17 01:00:19 | 2025-10-17 01:38:57 | 197.6 | OK |   |
| 663720 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-18 01:00:00 | 2025-10-18 01:00:33 | 2025-10-18 01:41:06 | 201.0 | OK |   |
| 663952 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-19 01:00:00 | 2025-10-19 01:00:08 | 2025-10-19 01:42:41 | 216.0 | OK |   |
| 664163 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-20 01:00:00 | 2025-10-20 01:00:13 | 2025-10-20 01:40:09 | 201.9 | OK |   |
| 664365 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-21 01:00:00 | 2025-10-21 01:00:13 | 2025-10-21 01:41:51 | 219.2 | OK |   |
| 664558 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-22 01:00:00 | 2025-10-22 01:00:08 | 2025-10-22 01:40:42 | 201.1 | OK |   |
| 664764 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-23 01:00:00 | 2025-10-23 01:00:15 | 2025-10-23 01:44:00 | 231.8 | OK |   |
| 664984 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-24 01:00:00 | 2025-10-24 01:00:24 | 2025-10-24 01:44:08 | 219.3 | OK |   |
| 665204 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-25 01:00:00 | 2025-10-25 01:00:38 | 2025-10-25 01:43:10 | 213.6 | OK |   |
| 665400 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-26 01:00:00 | 2025-10-26 01:00:11 | 2025-10-26 01:44:58 | 233.6 | OK |   |
| 665571 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-27 01:00:00 | 2025-10-27 01:00:20 | 2025-10-27 01:44:27 | 219.2 | OK |   |
| 665748 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-28 01:00:00 | 2025-10-28 01:00:35 | 2025-10-28 01:42:39 | 214.8 | OK |   |
| 665965 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-29 01:00:00 | 2025-10-29 01:00:18 | 2025-10-29 01:39:33 | 202.3 | OK |   |
| 666162 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-30 01:00:00 | 2025-10-30 01:00:23 | 2025-10-30 01:41:49 | 214.5 | OK |   |
| 666379 | MV8-DAL-20417 | vol-7c41e | C | 2025-10-31 01:00:00 | 2025-10-31 01:00:26 | 2025-10-31 01:46:39 | 231.5 | OK |   |
| 666615 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-01 01:00:00 | 2025-11-01 01:00:28 | 2025-11-01 01:40:10 | 207.9 | OK |   |
| 666842 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-02 01:00:00 | 2025-11-02 01:00:13 | 2025-11-02 01:41:25 | 212.8 | OK |   |
| 667061 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-03 01:00:00 | 2025-11-03 01:00:20 | 2025-11-03 01:44:14 | 221.1 | OK |   |
| 667278 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-04 01:00:00 | 2025-11-04 01:00:07 | 2025-11-04 01:43:18 | 211.7 | OK |   |
| 667491 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-05 01:00:00 | 2025-11-05 01:00:14 | 2025-11-05 01:46:34 | 233.7 | OK |   |
| 667717 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-06 01:00:00 | 2025-11-06 01:00:31 | 2025-11-06 01:45:28 | 231.2 | OK |   |
| 667949 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-07 01:00:00 | 2025-11-07 01:00:25 | 2025-11-07 01:46:30 | 229.5 | OK |   |
| 668155 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-08 01:00:00 | 2025-11-08 01:00:08 | 2025-11-08 01:39:22 | 193.3 | OK |   |
| 668336 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-09 01:00:00 | 2025-11-09 01:00:16 | 2025-11-09 01:43:22 | 219.6 | OK |   |
| 668538 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-10 01:00:00 | 2025-11-10 01:00:30 | 2025-11-10 01:40:20 | 206.7 | OK |   |
| 668755 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-11 01:00:00 | 2025-11-11 01:00:36 | 2025-11-11 01:45:19 | 228.9 | OK |   |
| 668952 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-12 01:00:00 | 2025-11-12 01:00:11 | 2025-11-12 01:46:05 | 236.5 | OK |   |
| 669132 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-13 01:00:00 | 2025-11-13 01:00:38 | 2025-11-13 01:38:59 | 193.5 | OK |   |
| 669329 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-14 01:00:00 | 2025-11-14 01:00:13 | 2025-11-14 01:42:12 | 221.6 | OK |   |
| 669507 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-15 01:00:00 | 2025-11-15 01:00:17 | 2025-11-15 01:45:00 | 220.5 | OK |   |
| 669702 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-16 01:00:00 | 2025-11-16 01:00:33 | 2025-11-16 01:43:29 | 219.3 | OK |   |
| 669892 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-17 01:00:00 | 2025-11-17 01:00:06 | 2025-11-17 01:45:36 | 236.5 | OK |   |
| 670089 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-18 01:00:00 | 2025-11-18 01:00:30 | 2025-11-18 01:41:41 | 208.4 | OK |   |
| 670306 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-19 01:00:00 | 2025-11-19 01:00:11 | 2025-11-19 01:42:59 | 214.9 | OK |   |
| 670481 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-20 01:00:00 | 2025-11-20 01:00:25 | 2025-11-20 01:44:49 | 218.3 | OK |   |
| 670703 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-21 01:00:00 | 2025-11-21 01:00:30 | 2025-11-21 01:46:38 | 228.3 | OK |   |
| 670892 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-22 01:00:00 | 2025-11-22 01:00:05 | 2025-11-22 01:42:43 | 212.3 | OK |   |
| 671114 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-23 01:00:00 | 2025-11-23 01:00:07 | 2025-11-23 01:40:26 | 212.0 | OK |   |
| 671300 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-24 01:00:00 | 2025-11-24 01:00:37 | 2025-11-24 01:40:41 | 196.3 | OK |   |
| 671532 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-25 01:00:00 | 2025-11-25 01:00:16 | 2025-11-25 01:43:21 | 211.8 | OK |   |
| 671736 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-26 01:00:00 | 2025-11-26 01:00:36 | 2025-11-26 01:38:51 | 197.7 | OK |   |
| 671918 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-27 01:00:00 | 2025-11-27 02:04:19 | 2025-11-27 02:48:25 | 221.4 | OK | queued behind hv-dal-11 job 671915 |
| 672111 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-28 01:00:00 | 2025-11-28 01:00:27 | 2025-11-28 01:39:40 | 202.9 | OK |   |
| 672329 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-29 01:00:00 | 2025-11-29 01:00:14 | 2025-11-29 01:45:36 | 225.0 | OK |   |
| 672561 | MV8-DAL-20417 | vol-7c41e | C | 2025-11-30 01:00:00 | 2025-11-30 01:00:16 | 2025-11-30 01:45:02 | 232.6 | OK |   |
| 672754 | MV8-DAL-20417 | vol-7c41e | C | 2025-12-01 01:00:00 | 2025-12-01 01:00:36 | 2025-12-01 01:46:16 | 236.4 | OK |   |
| 672980 | MV8-DAL-20417 | vol-7c41e | C | 2025-12-02 01:00:00 | 2025-12-02 01:00:24 | 2025-12-02 01:43:34 | 215.9 | OK |   |
| 673193 | MV8-DAL-20417 | vol-7c41e | C | 2025-12-03 01:00:00 |   |   |   | SKIPPED | datastore pbs-dal-02 locked by prune |
| 673396 | MV8-DAL-20417 | vol-7c41e | C | 2025-12-04 01:00:00 | 2025-12-04 01:00:33 | 2025-12-04 01:39:39 | 195.4 | OK |   |

… (50 more rows in the original file)

## edge\_bid\_requests\_2026-01-05\_to\_01-22.log

[Open the file](inputs/edge_bid_requests_2026-01-05_to_01-22.log) · log, 669 KB

```
# Llano Ridge Edge - request export for bid.bidblackland.com, prepared for LRH-48213
# filter: POST /api/lots/*/bid   times: UTC, request received   ut/uidle: seconds
# fields: time node rid request status ut uconn uidle bytes
2026-01-05T14:02:50.773Z edge-dal-2 rid=3315b89948b66ad9 "POST /api/lots/1644/bid" status=200 ut=0.165 uconn=new uidle=- bytes=322
2026-01-05T14:21:50.799Z edge-dal-1 rid=8198648eae4c3c30 "POST /api/lots/1688/bid" status=200 ut=0.115 uconn=new uidle=- bytes=312
2026-01-05T14:26:09.606Z edge-dal-2 rid=c84174088788e991 "POST /api/lots/1708/bid" status=200 ut=0.107 uconn=reuse uidle=2.086 bytes=313
2026-01-05T14:32:37.646Z edge-dal-1 rid=ccb07b5bb34bae42 "POST /api/lots/1882/bid" status=200 ut=0.139 uconn=reuse uidle=7.907 bytes=329
2026-01-05T14:49:30.782Z edge-dal-1 rid=b2e042bd07bc36c5 "POST /api/lots/1712/bid" status=200 ut=0.120 uconn=new uidle=- bytes=329
2026-01-05T14:52:25.162Z edge-dal-2 rid=389fd599fc3e21d8 "POST /api/lots/1831/bid" status=200 ut=0.080 uconn=new uidle=- bytes=339
2026-01-05T16:04:46.780Z edge-dal-1 rid=4debc1c9b431d6f0 "POST /api/lots/1700/bid" status=200 ut=0.105 uconn=new uidle=- bytes=321
2026-01-05T16:10:06.271Z edge-dal-1 rid=5b1f2a1cd4f8feee "POST /api/lots/1668/bid" status=200 ut=0.148 uconn=new uidle=- bytes=315
2026-01-05T16:31:17.682Z edge-dal-2 rid=3f20674907281c02 "POST /api/lots/1682/bid" status=200 ut=0.193 uconn=reuse uidle=7.447 bytes=315
2026-01-05T16:34:14.997Z edge-dal-1 rid=52adaf02108d707b "POST /api/lots/1650/bid" status=422 ut=0.052 uconn=reuse uidle=7.276 bytes=181
2026-01-05T17:00:42.089Z edge-dal-2 rid=c526c4e1c08309a5 "POST /api/lots/1635/bid" status=200 ut=0.181 uconn=reuse uidle=2.630 bytes=333
2026-01-05T17:05:11.531Z edge-dal-1 rid=6a4d0a3c1b1242c0 "POST /api/lots/1858/bid" status=200 ut=0.159 uconn=new uidle=- bytes=332
2026-01-05T17:51:28.888Z edge-dal-2 rid=c740f3018eabcc31 "POST /api/lots/1624/bid" status=200 ut=0.049 uconn=new uidle=- bytes=325
2026-01-05T17:56:24.274Z edge-dal-2 rid=d5dae831974a0f4c "POST /api/lots/1749/bid" status=200 ut=0.267 uconn=reuse uidle=2.504 bytes=311
2026-01-05T18:06:33.971Z edge-dal-2 rid=71996c8704b27f7d "POST /api/lots/1604/bid" status=200 ut=0.122 uconn=new uidle=- bytes=343
2026-01-05T18:09:26.014Z edge-dal-2 rid=89b93240bb5152b2 "POST /api/lots/1796/bid" status=200 ut=0.093 uconn=new uidle=- bytes=311
2026-01-05T18:10:43.512Z edge-dal-1 rid=857f311de3d0bb1c "POST /api/lots/1702/bid" status=200 ut=0.080 uconn=reuse uidle=12.703 bytes=339
2026-01-05T18:18:55.229Z edge-dal-2 rid=ac6b486effa460d0 "POST /api/lots/1708/bid" status=200 ut=0.116 uconn=new uidle=- bytes=337
2026-01-05T18:22:20.759Z edge-dal-2 rid=c4a798a2f5847b92 "POST /api/lots/1618/bid" status=200 ut=0.077 uconn=reuse uidle=6.980 bytes=312
2026-01-05T18:26:16.559Z edge-dal-1 rid=b2cac8ec69c01a94 "POST /api/lots/1662/bid" status=200 ut=0.167 uconn=reuse uidle=6.017 bytes=329
2026-01-05T18:40:22.971Z edge-dal-1 rid=d8b145363e14be05 "POST /api/lots/1893/bid" status=200 ut=0.087 uconn=new uidle=- bytes=342
2026-01-05T18:46:18.425Z edge-dal-1 rid=20b2b98b0a0b9ed8 "POST /api/lots/1648/bid" status=200 ut=0.159 uconn=reuse uidle=10.957 bytes=319
2026-01-05T18:46:41.080Z edge-dal-2 rid=4f847695c178ff10 "POST /api/lots/1700/bid" status=200 ut=0.059 uconn=reuse uidle=14.925 bytes=326
2026-01-05T18:53:37.436Z edge-dal-1 rid=f06d6f13a83f64ec "POST /api/lots/1618/bid" status=200 ut=0.123 uconn=new uidle=- bytes=333
2026-01-05T19:05:49.383Z edge-dal-2 rid=f75f0e234a921f5e "POST /api/lots/1642/bid" status=502 ut=0.000 uconn=reuse uidle=20.002 bytes=552
2026-01-05T19:43:00.047Z edge-dal-1 rid=f66a754ef7259f5f "POST /api/lots/1854/bid" status=409 ut=0.075 uconn=new uidle=- bytes=199
2026-01-05T20:07:42.889Z edge-dal-2 rid=a3ba251abc0531c7 "POST /api/lots/1605/bid" status=200 ut=0.105 uconn=new uidle=- bytes=337
2026-01-05T20:10:42.163Z edge-dal-2 rid=290c0d4e6cf862a0 "POST /api/lots/1895/bid" status=200 ut=0.197 uconn=reuse uidle=16.488 bytes=337
2026-01-05T20:13:06.790Z edge-dal-1 rid=96ab3e24ea311c2c "POST /api/lots/1737/bid" status=200 ut=0.146 uconn=reuse uidle=4.379 bytes=343
2026-01-05T20:22:09.846Z edge-dal-1 rid=2cae06973693d3f0 "POST /api/lots/1684/bid" status=200 ut=0.148 uconn=new uidle=- bytes=328
2026-01-05T20:29:04.151Z edge-dal-2 rid=0ef944d9dc59453a "POST /api/lots/1877/bid" status=200 ut=0.118 uconn=reuse uidle=4.689 bytes=341
2026-01-05T20:40:07.727Z edge-dal-2 rid=3791757d57844367 "POST /api/lots/1840/bid" status=200 ut=0.129 uconn=new uidle=- bytes=340
2026-01-05T20:55:06.361Z edge-dal-1 rid=ac5ae8d633df025e "POST /api/lots/1682/bid" status=200 ut=0.115 uconn=new uidle=- bytes=326
2026-01-05T21:07:46.405Z edge-dal-1 rid=b936e15ac2522fe0 "POST /api/lots/1700/bid" status=200 ut=0.125 uconn=new uidle=- bytes=327
2026-01-05T21:07:49.940Z edge-dal-2 rid=1d62def330ca9cb5 "POST /api/lots/1697/bid" status=200 ut=0.178 uconn=new uidle=- bytes=328
2026-01-05T21:08:28.769Z edge-dal-2 rid=348bf34cbb6a349d "POST /api/lots/1656/bid" status=200 ut=0.221 uconn=reuse uidle=2.479 bytes=342
2026-01-05T22:08:28.580Z edge-dal-2 rid=0c61231017b5567d "POST /api/lots/1735/bid" status=200 ut=0.116 uconn=new uidle=- bytes=332
2026-01-05T22:11:20.025Z edge-dal-2 rid=9de9effc175af6cf "POST /api/lots/1722/bid" status=200 ut=0.149 uconn=reuse uidle=4.328 bytes=340
2026-01-05T22:56:18.432Z edge-dal-2 rid=4950e0e0505fd76a "POST /api/lots/1639/bid" status=200 ut=0.137 uconn=new uidle=- bytes=338
2026-01-05T23:07:13.481Z edge-dal-2 rid=87c9cd5dece553af "POST /api/lots/1702/bid" status=200 ut=0.100 uconn=new uidle=- bytes=313
2026-01-05T23:16:37.652Z edge-dal-2 rid=bf4018f7f02ceb28 "POST /api/lots/1694/bid" status=200 ut=0.095 uconn=reuse uidle=11.185 bytes=317
2026-01-05T23:25:26.426Z edge-dal-1 rid=0b28f151efaab468 "POST /api/lots/1663/bid" status=200 ut=0.143 uconn=new uidle=- bytes=322
2026-01-05T23:49:35.113Z edge-dal-1 rid=9419856f80e61845 "POST /api/lots/1709/bid" status=200 ut=0.124 uconn=new uidle=- bytes=311
2026-01-05T23:50:22.092Z edge-dal-1 rid=f18f2ef5f444d5c6 "POST /api/lots/1664/bid" status=200 ut=0.122 uconn=reuse uidle=6.860 bytes=335
2026-01-05T23:55:22.817Z edge-dal-2 rid=ae38457d122361d2 "POST /api/lots/1694/bid" status=200 ut=0.090 uconn=reuse uidle=5.408 bytes=314
2026-01-06T00:18:46.190Z edge-dal-1 rid=5f75364d5fc04061 "POST /api/lots/1860/bid" status=200 ut=0.117 uconn=new uidle=- bytes=325
2026-01-06T00:53:24.781Z edge-dal-1 rid=346c29a5e4b205b6 "POST /api/lots/1729/bid" status=200 ut=0.144 uconn=new uidle=- bytes=321
2026-01-06T00:54:17.471Z edge-dal-1 rid=729e82f1781e62ac "POST /api/lots/1719/bid" status=200 ut=0.140 uconn=new uidle=- bytes=323
2026-01-06T00:58:26.526Z edge-dal-2 rid=2af591eb0c95319c "POST /api/lots/1650/bid" status=200 ut=0.105 uconn=reuse uidle=18.813 bytes=322
2026-01-06T02:00:12.766Z edge-dal-1 rid=8d1212d32ec62fdf "POST /api/lots/1864/bid" status=200 ut=0.125 uconn=new uidle=- bytes=323
2026-01-06T02:40:27.806Z edge-dal-1 rid=b7e37dd5dd707074 "POST /api/lots/1704/bid" status=422 ut=0.055 uconn=reuse uidle=15.991 bytes=185
2026-01-06T02:42:19.768Z edge-dal-1 rid=47f727efe410e06d "POST /api/lots/1637/bid" status=200 ut=0.140 uconn=reuse uidle=5.659 bytes=335
2026-01-06T03:32:21.026Z edge-dal-1 rid=fdd20dcb095798e3 "POST /api/lots/1736/bid" status=200 ut=0.138 uconn=reuse uidle=18.548 bytes=341
2026-01-06T03:53:00.650Z edge-dal-2 rid=e2ebf17fd423668b "POST /api/lots/1723/bid" status=200 ut=0.064 uconn=new uidle=- bytes=321
2026-01-06T03:55:57.340Z edge-dal-2 rid=1bde13f15e5b74a5 "POST /api/lots/1789/bid" status=200 ut=0.071 uconn=reuse uidle=13.782 bytes=335
2026-01-06T12:35:04.425Z edge-dal-1 rid=2838c6e2fe007ad0 "POST /api/lots/1655/bid" status=200 ut=0.097 uconn=reuse uidle=3.256 bytes=329
2026-01-06T14:05:04.675Z edge-dal-1 rid=fc62bf620a4c31b4 "POST /api/lots/1676/bid" status=200 ut=0.094 uconn=reuse uidle=5.989 bytes=327
2026-01-06T14:23:17.181Z edge-dal-1 rid=e89c97ef8dc0288c "POST /api/lots/1621/bid" status=200 ut=0.143 uconn=reuse uidle=16.342 bytes=321
2026-01-06T14:40:44.271Z edge-dal-2 rid=4637c3e493a74536 "POST /api/lots/1706/bid" status=200 ut=0.136 uconn=reuse uidle=0.748 bytes=324
2026-01-06T14:41:57.110Z edge-dal-2 rid=e0861d5463081013 "POST /api/lots/1713/bid" status=200 ut=0.122 uconn=new uidle=- bytes=335
2026-01-06T14:42:58.062Z edge-dal-1 rid=16a3fc1def7526a6 "POST /api/lots/1772/bid" status=200 ut=0.085 uconn=new uidle=- bytes=312
2026-01-06T16:42:21.201Z edge-dal-2 rid=1fde2a6372746934 "POST /api/lots/1707/bid" status=200 ut=0.134 uconn=reuse uidle=14.182 bytes=330
2026-01-06T17:02:04.840Z edge-dal-2 rid=b304f4aba0c58dd6 "POST /api/lots/1747/bid" status=200 ut=0.092 uconn=new uidle=- bytes=344
2026-01-06T17:04:51.953Z edge-dal-2 rid=24a8a215c6ee21cb "POST /api/lots/1714/bid" status=200 ut=0.116 uconn=reuse uidle=14.893 bytes=312
2026-01-06T17:05:35.656Z edge-dal-2 rid=666a2c857bd23853 "POST /api/lots/1699/bid" status=200 ut=0.250 uconn=reuse uidle=5.496 bytes=314
2026-01-06T17:09:07.248Z edge-dal-2 rid=1746661349e0cf3a "POST /api/lots/1731/bid" status=200 ut=0.271 uconn=reuse uidle=1.286 bytes=326
2026-01-06T17:21:02.302Z edge-dal-1 rid=cd5951227ee3482d "POST /api/lots/1692/bid" status=200 ut=0.116 uconn=reuse uidle=9.143 bytes=341
2026-01-06T17:24:16.208Z edge-dal-1 rid=1890e19f46dce770 "POST /api/lots/1809/bid" status=200 ut=0.067 uconn=new uidle=- bytes=334
2026-01-06T17:41:12.574Z edge-dal-2 rid=d1d8ab2af09df848 "POST /api/lots/1673/bid" status=200 ut=0.136 uconn=reuse uidle=6.287 bytes=319
2026-01-06T17:54:26.003Z edge-dal-2 rid=344b0ca025aabfeb "POST /api/lots/1602/bid" status=200 ut=0.133 uconn=new uidle=- bytes=324
2026-01-06T17:55:26.000Z edge-dal-2 rid=4cbe41dce7926684 "POST /api/lots/1668/bid" status=200 ut=0.141 uconn=new uidle=- bytes=328
2026-01-06T18:07:59.013Z edge-dal-2 rid=75f7d3db884c3066 "POST /api/lots/1618/bid" status=200 ut=0.204 uconn=reuse uidle=12.239 bytes=329
2026-01-06T18:22:24.242Z edge-dal-2 rid=14b0d75f370c55da "POST /api/lots/1898/bid" status=200 ut=0.138 uconn=new uidle=- bytes=313
2026-01-06T18:39:14.444Z edge-dal-1 rid=554972fb31b451c3 "POST /api/lots/1700/bid" status=200 ut=0.246 uconn=reuse uidle=4.171 bytes=312
2026-01-06T18:46:44.562Z edge-dal-1 rid=c1790759f1748b45 "POST /api/lots/1729/bid" status=200 ut=0.116 uconn=reuse uidle=16.347 bytes=326
2026-01-06T18:48:08.769Z edge-dal-2 rid=0038fb44bd4202fc "POST /api/lots/1631/bid" status=200 ut=0.188 uconn=new uidle=- bytes=310
2026-01-06T19:24:52.132Z edge-dal-1 rid=05354750ecebf598 "POST /api/lots/1848/bid" status=200 ut=0.202 uconn=new uidle=- bytes=314
2026-01-06T19:32:01.907Z edge-dal-1 rid=ff32224e736cccaa "POST /api/lots/1840/bid" status=200 ut=0.134 uconn=reuse uidle=1.482 bytes=333
2026-01-06T19:49:21.357Z edge-dal-1 rid=357dbc7d27b53801 "POST /api/lots/1616/bid" status=409 ut=0.064 uconn=reuse uidle=4.065 bytes=190
2026-01-06T19:58:46.780Z edge-dal-1 rid=658dd29dd70a67ad "POST /api/lots/1614/bid" status=200 ut=0.162 uconn=reuse uidle=10.321 bytes=341
2026-01-06T20:22:30.883Z edge-dal-2 rid=5722dd76eb306ee6 "POST /api/lots/1896/bid" status=200 ut=0.113 uconn=reuse uidle=10.308 bytes=314
2026-01-06T20:28:30.530Z edge-dal-2 rid=d292c4c5332e6f68 "POST /api/lots/1761/bid" status=200 ut=0.105 uconn=new uidle=- bytes=313
2026-01-06T20:28:34.696Z edge-dal-2 rid=c6cb6b97dfdad1b0 "POST /api/lots/1850/bid" status=200 ut=0.170 uconn=reuse uidle=16.648 bytes=333
2026-01-06T20:29:34.669Z edge-dal-2 rid=5be4ae908b9be975 "POST /api/lots/1883/bid" status=409 ut=0.095 uconn=reuse uidle=1.484 bytes=196
2026-01-06T20:45:10.196Z edge-dal-1 rid=d123f42a5ad2b356 "POST /api/lots/1678/bid" status=200 ut=0.090 uconn=new uidle=- bytes=331
2026-01-06T21:02:56.770Z edge-dal-2 rid=c6142f84f50471d0 "POST /api/lots/1699/bid" status=200 ut=0.192 uconn=new uidle=- bytes=339
2026-01-06T21:07:21.316Z edge-dal-1 rid=02f10587d90e1a85 "POST /api/lots/1726/bid" status=200 ut=0.156 uconn=new uidle=- bytes=341

… (the rest is in the original file)
```

## origin\_access\_bids\_2026-01-05\_to\_01-22.log

[Open the file](inputs/origin_access_bids_2026-01-05_to_01-22.log) · log, 591 KB

```
10.20.0.12 - b1372 [05/Jan/2026:08:02:50 -0600] "POST /api/lots/1644/bid HTTP/1.1" 200 164 rt=0.163 rid=3315b89948b66ad9
10.20.0.11 - b1300 [05/Jan/2026:08:21:50 -0600] "POST /api/lots/1688/bid HTTP/1.1" 200 159 rt=0.113 rid=8198648eae4c3c30
10.20.0.12 - b1283 [05/Jan/2026:08:26:09 -0600] "POST /api/lots/1708/bid HTTP/1.1" 200 157 rt=0.105 rid=c84174088788e991
10.20.0.11 - b1403 [05/Jan/2026:08:32:37 -0600] "POST /api/lots/1882/bid HTTP/1.1" 200 158 rt=0.137 rid=ccb07b5bb34bae42
10.20.0.11 - b1015 [05/Jan/2026:08:49:30 -0600] "POST /api/lots/1712/bid HTTP/1.1" 200 168 rt=0.118 rid=b2e042bd07bc36c5
10.20.0.12 - b1169 [05/Jan/2026:08:52:25 -0600] "POST /api/lots/1831/bid HTTP/1.1" 200 157 rt=0.078 rid=389fd599fc3e21d8
10.20.0.11 - b1306 [05/Jan/2026:10:04:46 -0600] "POST /api/lots/1700/bid HTTP/1.1" 200 165 rt=0.103 rid=4debc1c9b431d6f0
10.20.0.11 - b1448 [05/Jan/2026:10:10:06 -0600] "POST /api/lots/1668/bid HTTP/1.1" 200 167 rt=0.146 rid=5b1f2a1cd4f8feee
10.20.0.12 - b1106 [05/Jan/2026:10:31:17 -0600] "POST /api/lots/1682/bid HTTP/1.1" 200 158 rt=0.191 rid=3f20674907281c02
10.20.0.11 - b1457 [05/Jan/2026:10:34:15 -0600] "POST /api/lots/1650/bid HTTP/1.1" 422 64 rt=0.050 rid=52adaf02108d707b
10.20.0.12 - b1440 [05/Jan/2026:11:00:42 -0600] "POST /api/lots/1635/bid HTTP/1.1" 200 160 rt=0.179 rid=c526c4e1c08309a5
10.20.0.11 - b1189 [05/Jan/2026:11:05:11 -0600] "POST /api/lots/1858/bid HTTP/1.1" 200 165 rt=0.157 rid=6a4d0a3c1b1242c0
10.20.0.12 - b1540 [05/Jan/2026:11:51:28 -0600] "POST /api/lots/1624/bid HTTP/1.1" 200 167 rt=0.047 rid=c740f3018eabcc31
10.20.0.12 - b1517 [05/Jan/2026:11:56:24 -0600] "POST /api/lots/1749/bid HTTP/1.1" 200 162 rt=0.265 rid=d5dae831974a0f4c
10.20.0.12 - b1392 [05/Jan/2026:12:06:34 -0600] "POST /api/lots/1604/bid HTTP/1.1" 200 166 rt=0.120 rid=71996c8704b27f7d
10.20.0.12 - b1519 [05/Jan/2026:12:09:26 -0600] "POST /api/lots/1796/bid HTTP/1.1" 200 158 rt=0.091 rid=89b93240bb5152b2
10.20.0.11 - b1025 [05/Jan/2026:12:10:43 -0600] "POST /api/lots/1702/bid HTTP/1.1" 200 151 rt=0.078 rid=857f311de3d0bb1c
10.20.0.12 - b1013 [05/Jan/2026:12:18:55 -0600] "POST /api/lots/1708/bid HTTP/1.1" 200 159 rt=0.114 rid=ac6b486effa460d0
10.20.0.12 - b1385 [05/Jan/2026:12:22:20 -0600] "POST /api/lots/1618/bid HTTP/1.1" 200 151 rt=0.075 rid=c4a798a2f5847b92
10.20.0.11 - b1021 [05/Jan/2026:12:26:16 -0600] "POST /api/lots/1662/bid HTTP/1.1" 200 158 rt=0.165 rid=b2cac8ec69c01a94
10.20.0.11 - b1069 [05/Jan/2026:12:40:23 -0600] "POST /api/lots/1893/bid HTTP/1.1" 200 162 rt=0.085 rid=d8b145363e14be05
10.20.0.11 - b1352 [05/Jan/2026:12:46:18 -0600] "POST /api/lots/1648/bid HTTP/1.1" 200 153 rt=0.157 rid=20b2b98b0a0b9ed8
10.20.0.12 - b1256 [05/Jan/2026:12:46:41 -0600] "POST /api/lots/1700/bid HTTP/1.1" 200 168 rt=0.057 rid=4f847695c178ff10
10.20.0.11 - b1321 [05/Jan/2026:12:53:37 -0600] "POST /api/lots/1618/bid HTTP/1.1" 200 166 rt=0.121 rid=f06d6f13a83f64ec
10.20.0.11 - b1264 [05/Jan/2026:13:43:00 -0600] "POST /api/lots/1854/bid HTTP/1.1" 409 71 rt=0.073 rid=f66a754ef7259f5f
10.20.0.12 - b1517 [05/Jan/2026:14:07:42 -0600] "POST /api/lots/1605/bid HTTP/1.1" 200 166 rt=0.103 rid=a3ba251abc0531c7
10.20.0.12 - b1508 [05/Jan/2026:14:10:42 -0600] "POST /api/lots/1895/bid HTTP/1.1" 200 163 rt=0.195 rid=290c0d4e6cf862a0
10.20.0.11 - b1100 [05/Jan/2026:14:13:06 -0600] "POST /api/lots/1737/bid HTTP/1.1" 200 168 rt=0.144 rid=96ab3e24ea311c2c
10.20.0.11 - b1508 [05/Jan/2026:14:22:09 -0600] "POST /api/lots/1684/bid HTTP/1.1" 200 159 rt=0.146 rid=2cae06973693d3f0
10.20.0.12 - b1009 [05/Jan/2026:14:29:04 -0600] "POST /api/lots/1877/bid HTTP/1.1" 200 154 rt=0.116 rid=0ef944d9dc59453a
10.20.0.12 - b1173 [05/Jan/2026:14:40:07 -0600] "POST /api/lots/1840/bid HTTP/1.1" 200 152 rt=0.127 rid=3791757d57844367
10.20.0.11 - b1502 [05/Jan/2026:14:55:06 -0600] "POST /api/lots/1682/bid HTTP/1.1" 200 157 rt=0.113 rid=ac5ae8d633df025e
10.20.0.11 - b1025 [05/Jan/2026:15:07:46 -0600] "POST /api/lots/1700/bid HTTP/1.1" 200 160 rt=0.123 rid=b936e15ac2522fe0
10.20.0.12 - b1377 [05/Jan/2026:15:07:50 -0600] "POST /api/lots/1697/bid HTTP/1.1" 200 156 rt=0.176 rid=1d62def330ca9cb5
10.20.0.12 - b1112 [05/Jan/2026:15:08:28 -0600] "POST /api/lots/1656/bid HTTP/1.1" 200 166 rt=0.219 rid=348bf34cbb6a349d
10.20.0.12 - b1545 [05/Jan/2026:16:08:28 -0600] "POST /api/lots/1735/bid HTTP/1.1" 200 168 rt=0.114 rid=0c61231017b5567d
10.20.0.12 - b1456 [05/Jan/2026:16:11:20 -0600] "POST /api/lots/1722/bid HTTP/1.1" 200 160 rt=0.147 rid=9de9effc175af6cf
10.20.0.12 - b1372 [05/Jan/2026:16:56:18 -0600] "POST /api/lots/1639/bid HTTP/1.1" 200 155 rt=0.135 rid=4950e0e0505fd76a
10.20.0.12 - b1200 [05/Jan/2026:17:07:13 -0600] "POST /api/lots/1702/bid HTTP/1.1" 200 153 rt=0.098 rid=87c9cd5dece553af
10.20.0.12 - b1281 [05/Jan/2026:17:16:37 -0600] "POST /api/lots/1694/bid HTTP/1.1" 200 162 rt=0.093 rid=bf4018f7f02ceb28
10.20.0.11 - b1142 [05/Jan/2026:17:25:26 -0600] "POST /api/lots/1663/bid HTTP/1.1" 200 164 rt=0.141 rid=0b28f151efaab468
10.20.0.11 - b1449 [05/Jan/2026:17:49:35 -0600] "POST /api/lots/1709/bid HTTP/1.1" 200 155 rt=0.122 rid=9419856f80e61845
10.20.0.11 - b1440 [05/Jan/2026:17:50:22 -0600] "POST /api/lots/1664/bid HTTP/1.1" 200 154 rt=0.120 rid=f18f2ef5f444d5c6
10.20.0.12 - b1041 [05/Jan/2026:17:55:22 -0600] "POST /api/lots/1694/bid HTTP/1.1" 200 170 rt=0.088 rid=ae38457d122361d2
10.20.0.11 - b1244 [05/Jan/2026:18:18:46 -0600] "POST /api/lots/1860/bid HTTP/1.1" 200 163 rt=0.115 rid=5f75364d5fc04061
10.20.0.11 - b1111 [05/Jan/2026:18:53:24 -0600] "POST /api/lots/1729/bid HTTP/1.1" 200 163 rt=0.142 rid=346c29a5e4b205b6
10.20.0.11 - b1397 [05/Jan/2026:18:54:17 -0600] "POST /api/lots/1719/bid HTTP/1.1" 200 154 rt=0.138 rid=729e82f1781e62ac
10.20.0.12 - b1452 [05/Jan/2026:18:58:26 -0600] "POST /api/lots/1650/bid HTTP/1.1" 200 162 rt=0.103 rid=2af591eb0c95319c
10.20.0.11 - b1358 [05/Jan/2026:20:00:12 -0600] "POST /api/lots/1864/bid HTTP/1.1" 200 150 rt=0.123 rid=8d1212d32ec62fdf
10.20.0.11 - b1137 [05/Jan/2026:20:40:27 -0600] "POST /api/lots/1704/bid HTTP/1.1" 422 64 rt=0.053 rid=b7e37dd5dd707074
10.20.0.11 - b1268 [05/Jan/2026:20:42:19 -0600] "POST /api/lots/1637/bid HTTP/1.1" 200 157 rt=0.138 rid=47f727efe410e06d
10.20.0.11 - b1282 [05/Jan/2026:21:32:21 -0600] "POST /api/lots/1736/bid HTTP/1.1" 200 169 rt=0.136 rid=fdd20dcb095798e3
10.20.0.12 - b1247 [05/Jan/2026:21:53:00 -0600] "POST /api/lots/1723/bid HTTP/1.1" 200 162 rt=0.062 rid=e2ebf17fd423668b
10.20.0.12 - b1264 [05/Jan/2026:21:55:57 -0600] "POST /api/lots/1789/bid HTTP/1.1" 200 160 rt=0.069 rid=1bde13f15e5b74a5
10.20.0.11 - b1538 [06/Jan/2026:06:35:04 -0600] "POST /api/lots/1655/bid HTTP/1.1" 200 166 rt=0.095 rid=2838c6e2fe007ad0
10.20.0.11 - b1290 [06/Jan/2026:08:05:04 -0600] "POST /api/lots/1676/bid HTTP/1.1" 200 170 rt=0.092 rid=fc62bf620a4c31b4
10.20.0.11 - b1047 [06/Jan/2026:08:23:17 -0600] "POST /api/lots/1621/bid HTTP/1.1" 200 150 rt=0.141 rid=e89c97ef8dc0288c
10.20.0.12 - b1366 [06/Jan/2026:08:40:44 -0600] "POST /api/lots/1706/bid HTTP/1.1" 200 161 rt=0.134 rid=4637c3e493a74536
10.20.0.12 - b1486 [06/Jan/2026:08:41:57 -0600] "POST /api/lots/1713/bid HTTP/1.1" 200 168 rt=0.120 rid=e0861d5463081013
10.20.0.11 - b1512 [06/Jan/2026:08:42:58 -0600] "POST /api/lots/1772/bid HTTP/1.1" 200 150 rt=0.083 rid=16a3fc1def7526a6
10.20.0.12 - b1071 [06/Jan/2026:10:42:21 -0600] "POST /api/lots/1707/bid HTTP/1.1" 200 167 rt=0.132 rid=1fde2a6372746934
10.20.0.12 - b1314 [06/Jan/2026:11:02:04 -0600] "POST /api/lots/1747/bid HTTP/1.1" 200 164 rt=0.090 rid=b304f4aba0c58dd6
10.20.0.12 - b1138 [06/Jan/2026:11:04:52 -0600] "POST /api/lots/1714/bid HTTP/1.1" 200 163 rt=0.114 rid=24a8a215c6ee21cb
10.20.0.12 - b1448 [06/Jan/2026:11:05:35 -0600] "POST /api/lots/1699/bid HTTP/1.1" 200 153 rt=0.248 rid=666a2c857bd23853
10.20.0.12 - b1247 [06/Jan/2026:11:09:07 -0600] "POST /api/lots/1731/bid HTTP/1.1" 200 150 rt=0.269 rid=1746661349e0cf3a
10.20.0.11 - b1359 [06/Jan/2026:11:21:02 -0600] "POST /api/lots/1692/bid HTTP/1.1" 200 153 rt=0.114 rid=cd5951227ee3482d
10.20.0.11 - b1280 [06/Jan/2026:11:24:16 -0600] "POST /api/lots/1809/bid HTTP/1.1" 200 159 rt=0.065 rid=1890e19f46dce770
10.20.0.12 - b1384 [06/Jan/2026:11:41:12 -0600] "POST /api/lots/1673/bid HTTP/1.1" 200 151 rt=0.134 rid=d1d8ab2af09df848
10.20.0.12 - b1241 [06/Jan/2026:11:54:26 -0600] "POST /api/lots/1602/bid HTTP/1.1" 200 154 rt=0.131 rid=344b0ca025aabfeb
10.20.0.12 - b1475 [06/Jan/2026:11:55:26 -0600] "POST /api/lots/1668/bid HTTP/1.1" 200 169 rt=0.139 rid=4cbe41dce7926684
10.20.0.12 - b1325 [06/Jan/2026:12:07:59 -0600] "POST /api/lots/1618/bid HTTP/1.1" 200 157 rt=0.202 rid=75f7d3db884c3066
10.20.0.12 - b1174 [06/Jan/2026:12:22:24 -0600] "POST /api/lots/1898/bid HTTP/1.1" 200 160 rt=0.136 rid=14b0d75f370c55da
10.20.0.11 - b1011 [06/Jan/2026:12:39:14 -0600] "POST /api/lots/1700/bid HTTP/1.1" 200 152 rt=0.244 rid=554972fb31b451c3
10.20.0.11 - b1426 [06/Jan/2026:12:46:44 -0600] "POST /api/lots/1729/bid HTTP/1.1" 200 169 rt=0.114 rid=c1790759f1748b45
10.20.0.12 - b1475 [06/Jan/2026:12:48:08 -0600] "POST /api/lots/1631/bid HTTP/1.1" 200 164 rt=0.186 rid=0038fb44bd4202fc
10.20.0.11 - b1218 [06/Jan/2026:13:24:52 -0600] "POST /api/lots/1848/bid HTTP/1.1" 200 160 rt=0.200 rid=05354750ecebf598
10.20.0.11 - b1161 [06/Jan/2026:13:32:02 -0600] "POST /api/lots/1840/bid HTTP/1.1" 200 150 rt=0.132 rid=ff32224e736cccaa
10.20.0.11 - b1445 [06/Jan/2026:13:49:21 -0600] "POST /api/lots/1616/bid HTTP/1.1" 409 71 rt=0.062 rid=357dbc7d27b53801
10.20.0.11 - b1342 [06/Jan/2026:13:58:46 -0600] "POST /api/lots/1614/bid HTTP/1.1" 200 150 rt=0.160 rid=658dd29dd70a67ad
10.20.0.12 - b1571 [06/Jan/2026:14:22:30 -0600] "POST /api/lots/1896/bid HTTP/1.1" 200 170 rt=0.111 rid=5722dd76eb306ee6
10.20.0.12 - b1124 [06/Jan/2026:14:28:30 -0600] "POST /api/lots/1761/bid HTTP/1.1" 200 154 rt=0.103 rid=d292c4c5332e6f68
10.20.0.12 - b1124 [06/Jan/2026:14:28:34 -0600] "POST /api/lots/1850/bid HTTP/1.1" 200 168 rt=0.168 rid=c6cb6b97dfdad1b0
10.20.0.12 - b1178 [06/Jan/2026:14:29:34 -0600] "POST /api/lots/1883/bid HTTP/1.1" 409 71 rt=0.093 rid=5be4ae908b9be975
10.20.0.11 - b1302 [06/Jan/2026:14:45:10 -0600] "POST /api/lots/1678/bid HTTP/1.1" 200 153 rt=0.088 rid=d123f42a5ad2b356
10.20.0.12 - b1025 [06/Jan/2026:15:02:56 -0600] "POST /api/lots/1699/bid HTTP/1.1" 200 168 rt=0.190 rid=c6142f84f50471d0
10.20.0.11 - b1465 [06/Jan/2026:15:07:21 -0600] "POST /api/lots/1726/bid HTTP/1.1" 200 169 rt=0.154 rid=02f10587d90e1a85
10.20.0.12 - b1363 [06/Jan/2026:15:18:05 -0600] "POST /api/lots/1731/bid HTTP/1.1" 200 156 rt=0.183 rid=bbe48de6565da672
10.20.0.11 - b1473 [06/Jan/2026:15:20:51 -0600] "POST /api/lots/1607/bid HTTP/1.1" 200 162 rt=0.142 rid=9f99b9811e7e1355
10.20.0.12 - b1485 [06/Jan/2026:15:21:33 -0600] "POST /api/lots/1716/bid HTTP/1.1" 200 160 rt=0.183 rid=f5fdc549849b8b27
10.20.0.11 - b1326 [06/Jan/2026:15:44:08 -0600] "POST /api/lots/1612/bid HTTP/1.1" 200 151 rt=0.145 rid=bb2a9e4f9c7dd483
10.20.0.12 - b1454 [06/Jan/2026:15:59:19 -0600] "POST /api/lots/1603/bid HTTP/1.1" 200 154 rt=0.141 rid=cb928ce1a443f055
10.20.0.12 - b1487 [06/Jan/2026:16:00:07 -0600] "POST /api/lots/1672/bid HTTP/1.1" 200 158 rt=0.111 rid=1a61853083c28d8b
10.20.0.11 - b1423 [06/Jan/2026:16:01:44 -0600] "POST /api/lots/1735/bid HTTP/1.1" 200 170 rt=0.060 rid=7a236344b445c38b
10.20.0.12 - b1247 [06/Jan/2026:16:06:40 -0600] "POST /api/lots/1688/bid HTTP/1.1" 200 165 rt=0.117 rid=b60404c673d5afcd
10.20.0.12 - b1183 [06/Jan/2026:16:07:44 -0600] "POST /api/lots/1663/bid HTTP/1.1" 200 162 rt=0.195 rid=0c54fbde886880ff
10.20.0.11 - b1394 [06/Jan/2026:16:09:25 -0600] "POST /api/lots/1623/bid HTTP/1.1" 200 169 rt=0.115 rid=3b3d7701db02579d
10.20.0.11 - b1067 [06/Jan/2026:16:10:16 -0600] "POST /api/lots/1699/bid HTTP/1.1" 422 64 rt=0.022 rid=89701231f96e5080
10.20.0.12 - b1543 [06/Jan/2026:16:17:33 -0600] "POST /api/lots/1713/bid HTTP/1.1" 200 169 rt=0.175 rid=762c855cd615b3e1
10.20.0.11 - b1077 [06/Jan/2026:16:18:13 -0600] "POST /api/lots/1700/bid HTTP/1.1" 200 167 rt=0.085 rid=12baa033a23bbcb7

… (the rest is in the original file)
```

## server\_config\_2026-01-22.txt

[Open the file](inputs/server_config_2026-01-22.txt) · text, 4 KB

```
# MV8-DAL-20417 / bid.bidblackland.com
# pulled Thu Jan 22 2026 16:20 CST by gerald, for the new developer
# (everything I could think of, sorry about the order. GW)

$ timedatectl | grep "Time zone"
                Time zone: America/Chicago (CST, -0600)

$ free -m
               total        used        free      shared  buff/cache   available
Mem:           15990       14206         388         212        1396        1291
Swap:           2047           0        2047

$ ps -C mariadbd -o pid,rss,cmd
    PID   RSS CMD
    871 9125104 /usr/sbin/mariadbd

$ ps -C php-fpm8.2 -o pid,s,rss      # rss in KB, pool master left out
1190 S 120632
1193 S 125697
1196 S 117110
1199 S 115582
1202 S 114169
1205 R 111796
1208 S 116960
1211 S 121555
1214 R 120044
1217 S 120421
1220 S 118666
1223 S 132185
1226 S 120950
1229 S 118796
1232 S 118195
1235 R 121740
1238 S 122749
1241 S 107744
1244 S 117555
1247 S 133668
1250 S 118482
1253 S 118460
1256 S 131568
1259 S 118503
1262 R 118785
1265 S 123198
1268 S 124840
1271 S 122552
1274 S 128625
1277 S 120966
1280 R 117265
1283 S 129733
1286 S 118406
1289 S 126255
1292 S 134035
1295 R 125753
1298 S 117486
1301 S 124927
1304 S 116241
1307 R 125893

$ df -h /srv
Filesystem      Size  Used Avail Use% Mounted on
/dev/vdb        394G  213G  161G  57% /srv        # mysql, uploads, sessions all live here

================ /etc/nginx/nginx.conf ================
user www-data;
worker_processes auto;
events { worker_connections 4096; }
http {
    include       mime.types;
    sendfile      on;
    tcp_nopush    on;
    server_tokens off;
    keepalive_timeout  20s;
    keepalive_requests 10000;
    client_max_body_size 64m;
    gzip on;
    gzip_types application/json text/css application/javascript;
    log_format bids '$remote_addr - $http_x_bidder [$time_local] "$request" '
                    '$status $body_bytes_sent rt=$request_time rid=$http_x_request_id';
    include /etc/nginx/conf.d/*.conf;
    include /etc/nginx/sites-enabled/*;
}

================ /etc/nginx/sites-enabled/bid.conf ================
server {
    listen 8080;
    server_name bid.bidblackland.com;
    root /srv/www/bid/public;
    index index.php;
    location / { try_files $uri /index.php?$query_string; }
    location ~ ^/api/lots/[0-9]+/bid$ {
        access_log /var/log/nginx/bids.log bids;
        try_files $uri /index.php?$query_string;
    }
    location ~ \.php$ {
        include fastcgi_params;
        fastcgi_pass unix:/run/php/php8.2-fpm.sock;
        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
        fastcgi_read_timeout 60s;
    }
}

================ /etc/php/8.2/fpm/pool.d/www.conf ================
[www]
user = www-data
group = www-data
listen = /run/php/php8.2-fpm.sock
listen.backlog = 128
pm = static
pm.max_children = 40
pm.max_requests = 2000
request_terminate_timeout = 75s

================ /etc/mysql/mariadb.conf.d/60-blackland.cnf ================
[mariadbd]
datadir                        = /srv/mysql
innodb_buffer_pool_size        = 8G
innodb_flush_log_at_trx_commit = 1
innodb_lock_wait_timeout       = 50
sync_binlog                    = 1
max_connections                = 100
log_bin                        = /srv/mysql/binlog/mysql-bin

================ crontab -l -u deploy ================
CRON_TZ=America/Chicago
# m  h  dom mon dow
15  23  *   *   2,4,6  /srv/www/bid/bin/invoice-run --capture-cards   # sale nights. 45-50 min. don't let anything slow this down, card batch shuts at 00:30
30   1  *   *   *      /srv/www/bid/bin/db-dump-offsite               # about 30 min, goes to the B2 bucket
15   2  *   *   *      /srv/www/bid/bin/reindex-lots --changed        # about 25 min
15   6  *   *   *      /srv/www/bid/bin/send-digest --closing-today   # about 25 min, people bid straight off this email

================ uptime check (my own account at CheckPost, not Llano Ridge) ================
# every 5 min:  GET https://bid.bidblackland.com/health/db
# writes a heartbeat row, reads it back, returns 200.  gives up after 10 s = "timeout"
# the export I put in the folder is in Central time, that is what the account is set to

================ /srv/www/bid/.env ================
APP_ENV=production
APP_URL=https://bid.bidblackland.com
DB_HOST=127.0.0.1
DB_DATABASE=blackland_bid
DB_USERNAME=bidapp
DB_PASSWORD=mEsquite-71-Trellis
DB_PERSISTENT=true          # one connection per PHP worker
SESSION_DRIVER=database
CARD_GATEWAY_KEY=tcg_prod_48c1e07ab2d94f6f
B2_APP_KEY=K004hTq9vWmZr3LxUe71
```

## uptime\_checks\_2025-10-06\_to\_2026-01-22.csv

[Open the file](inputs/uptime_checks_2025-10-06_to_2026-01-22.csv) · CSV table, 860 KB

| checked\_at | code | ms |
|---|---|---|
| 2025-10-06 00:02:41 | 200 | 178 |
| 2025-10-06 00:07:41 | 200 | 180 |
| 2025-10-06 00:12:41 | 200 | 226 |
| 2025-10-06 00:17:41 | 200 | 211 |
| 2025-10-06 00:22:41 | 200 | 203 |
| 2025-10-06 00:27:41 | 200 | 203 |
| 2025-10-06 00:32:41 | 200 | 215 |
| 2025-10-06 00:37:41 | 200 | 190 |
| 2025-10-06 00:42:41 | 200 | 176 |
| 2025-10-06 00:47:41 | 200 | 192 |
| 2025-10-06 00:52:41 | 200 | 172 |
| 2025-10-06 00:57:41 | 200 | 234 |
| 2025-10-06 01:02:41 | 200 | 238 |
| 2025-10-06 01:07:41 | 200 | 221 |
| 2025-10-06 01:12:41 | 200 | 189 |
| 2025-10-06 01:17:41 | 200 | 191 |
| 2025-10-06 01:22:41 | 200 | 168 |
| 2025-10-06 01:27:41 | 200 | 212 |
| 2025-10-06 01:32:41 | 200 | 241 |
| 2025-10-06 01:37:41 | 200 | 219 |
| 2025-10-06 01:42:41 | 200 | 249 |
| 2025-10-06 01:47:41 | 200 | 237 |
| 2025-10-06 01:52:41 | 200 | 256 |
| 2025-10-06 01:57:41 | 200 | 214 |
| 2025-10-06 02:02:41 | 200 | 196 |
| 2025-10-06 02:07:41 | 200 | 220 |
| 2025-10-06 02:12:41 | 200 | 174 |
| 2025-10-06 02:17:41 | 200 | 210 |
| 2025-10-06 02:22:41 | 200 | 177 |
| 2025-10-06 02:27:41 | 200 | 174 |
| 2025-10-06 02:32:41 | 200 | 211 |
| 2025-10-06 02:37:41 | 200 | 207 |
| 2025-10-06 02:42:41 | 200 | 178 |
| 2025-10-06 02:47:41 | 200 | 193 |
| 2025-10-06 02:52:41 | 200 | 181 |
| 2025-10-06 02:57:41 | 200 | 199 |
| 2025-10-06 03:02:41 | 200 | 190 |
| 2025-10-06 03:07:41 | 200 | 211 |
| 2025-10-06 03:12:41 | 200 | 239 |
| 2025-10-06 03:17:41 | 200 | 208 |
| 2025-10-06 03:22:41 | 200 | 173 |
| 2025-10-06 03:27:41 | 200 | 237 |
| 2025-10-06 03:32:41 | 200 | 209 |
| 2025-10-06 03:37:41 | 200 | 195 |
| 2025-10-06 03:42:41 | 200 | 202 |
| 2025-10-06 03:47:41 | 200 | 222 |
| 2025-10-06 03:52:41 | 200 | 167 |
| 2025-10-06 03:57:41 | 200 | 203 |
| 2025-10-06 04:02:41 | 200 | 216 |
| 2025-10-06 04:07:41 | 200 | 178 |
| 2025-10-06 04:12:41 | 200 | 185 |
| 2025-10-06 04:17:41 | 200 | 177 |
| 2025-10-06 04:22:41 | 200 | 189 |
| 2025-10-06 04:27:41 | 200 | 183 |
| 2025-10-06 04:32:41 | 200 | 161 |
| 2025-10-06 04:37:41 | 200 | 206 |
| 2025-10-06 04:42:41 | 200 | 223 |
| 2025-10-06 04:47:41 | 200 | 132 |
| 2025-10-06 04:52:41 | 200 | 162 |

… (31,345 more rows in the original file)

## vm\_metrics\_5min.csv

[Open the file](inputs/vm_metrics_5min.csv) · CSV table, 443 KB

| interval\_start\_utc | cpu\_user | cpu\_sys | cpu\_iowait | cpu\_steal | load1 | mem\_used\_mb | swap\_used\_mb | vdb\_r\_s | vdb\_w\_s | vdb\_rkB\_s | vdb\_wkB\_s | vdb\_r\_await\_ms | vdb\_w\_await\_ms | vdb\_aqu\_sz | vdb\_util |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-05T06:00:00Z | 2.8 | 1.7 | 0.7 | 0.2 | 0.58 | 14147 | 0 | 21 | 25 | 707 | 363 | 1.2 | 0.9 | 0.0 | 2 |
| 2026-01-05T06:05:00Z | 2.8 | 1.4 | 0.5 | 0.1 | 0.91 | 14228 | 0 | 28 | 28 | 668 | 440 | 0.5 | 1.3 | 0.1 | 2 |
| 2026-01-05T06:10:00Z | 3.6 | 1.6 | 0.5 | 0.1 | 0.80 | 14276 | 0 | 19 | 26 | 609 | 436 | 0.9 | 1.7 | 0.1 | 2 |
| 2026-01-05T06:15:00Z | 4.2 | 1.4 | 0.8 | 0.1 | 0.99 | 14168 | 0 | 21 | 23 | 697 | 315 | 0.5 | 0.9 | 0.0 | 2 |
| 2026-01-05T06:20:00Z | 3.5 | 1.5 | 0.8 | 0.0 | 0.71 | 14178 | 0 | 24 | 24 | 667 | 315 | 0.7 | 1.2 | 0.0 | 2 |
| 2026-01-05T06:25:00Z | 4.0 | 1.2 | 0.5 | 0.1 | 1.06 | 14172 | 0 | 20 | 25 | 661 | 408 | 1.0 | 1.3 | 0.1 | 2 |
| 2026-01-05T06:30:00Z | 4.2 | 1.2 | 0.4 | 0.0 | 1.03 | 14182 | 0 | 26 | 26 | 595 | 394 | 1.3 | 0.9 | 0.1 | 2 |
| 2026-01-05T06:35:00Z | 4.2 | 1.2 | 0.8 | 0.0 | 0.74 | 14151 | 0 | 24 | 24 | 696 | 275 | 1.1 | 1.4 | 0.1 | 2 |
| 2026-01-05T06:40:00Z | 3.9 | 1.5 | 0.6 | 0.1 | 0.83 | 14153 | 0 | 29 | 28 | 886 | 444 | 0.9 | 1.5 | 0.1 | 2 |
| 2026-01-05T06:45:00Z | 3.0 | 1.2 | 0.7 | 0.3 | 0.76 | 14216 | 0 | 29 | 24 | 648 | 324 | 0.6 | 1.0 | 0.0 | 2 |
| 2026-01-05T06:50:00Z | 4.3 | 1.6 | 0.4 | 0.3 | 0.74 | 14261 | 0 | 26 | 22 | 736 | 281 | 0.7 | 0.9 | 0.0 | 2 |
| 2026-01-05T06:55:00Z | 4.2 | 1.7 | 0.5 | 0.0 | 0.84 | 14151 | 0 | 22 | 28 | 703 | 474 | 0.9 | 1.8 | 0.1 | 2 |
| 2026-01-05T07:00:00Z | 4.4 | 1.1 | 0.4 | 0.1 | 1.07 | 14187 | 0 | 27 | 25 | 749 | 349 | 1.1 | 1.6 | 0.1 | 2 |
| 2026-01-05T07:05:00Z | 4.0 | 1.6 | 0.6 | 0.3 | 0.79 | 14167 | 0 | 28 | 20 | 835 | 229 | 0.7 | 1.2 | 0.0 | 2 |
| 2026-01-05T07:10:00Z | 2.9 | 1.2 | 0.5 | 0.0 | 0.82 | 14194 | 0 | 31 | 21 | 946 | 351 | 1.3 | 1.1 | 0.1 | 2 |
| 2026-01-05T07:15:00Z | 4.3 | 1.2 | 0.6 | 0.2 | 0.84 | 14241 | 0 | 22 | 25 | 666 | 344 | 0.8 | 1.9 | 0.1 | 2 |
| 2026-01-05T07:20:00Z | 3.2 | 1.5 | 0.8 | 0.3 | 0.77 | 14144 | 0 | 29 | 19 | 757 | 261 | 0.8 | 0.9 | 0.0 | 2 |
| 2026-01-05T07:25:00Z | 3.5 | 1.5 | 0.3 | 0.1 | 0.69 | 14258 | 0 | 28 | 24 | 771 | 330 | 0.8 | 1.0 | 0.0 | 2 |
| 2026-01-05T07:30:00Z | 11.9 | 1.3 | 4.6 | 0.3 | 1.19 | 14235 | 0 | 1336 | 22 | 74434 | 347 | 2.5 | 0.9 | 3.3 | 41 |
| 2026-01-05T07:35:00Z | 13.0 | 1.2 | 4.5 | 0.0 | 1.47 | 14145 | 0 | 1386 | 27 | 73315 | 318 | 1.7 | 1.1 | 2.5 | 43 |
| 2026-01-05T07:40:00Z | 12.5 | 1.3 | 4.4 | 0.3 | 1.44 | 14254 | 0 | 1294 | 24 | 72692 | 308 | 2.6 | 1.4 | 3.4 | 40 |
| 2026-01-05T07:45:00Z | 12.1 | 1.6 | 4.4 | 0.1 | 1.24 | 14153 | 0 | 1369 | 23 | 70821 | 315 | 2.2 | 0.9 | 3.0 | 42 |
| 2026-01-05T07:50:00Z | 12.2 | 1.4 | 4.8 | 0.3 | 1.12 | 14271 | 0 | 1390 | 27 | 79580 | 381 | 1.9 | 1.0 | 2.7 | 43 |
| 2026-01-05T07:55:00Z | 11.8 | 1.3 | 4.8 | 0.2 | 1.12 | 14262 | 0 | 1367 | 23 | 78554 | 361 | 2.3 | 1.0 | 3.1 | 42 |
| 2026-01-05T08:00:00Z | 3.0 | 1.2 | 0.6 | 0.2 | 0.81 | 14216 | 0 | 30 | 19 | 897 | 219 | 0.7 | 1.4 | 0.0 | 2 |
| 2026-01-05T08:05:00Z | 2.8 | 1.2 | 0.4 | 0.2 | 0.93 | 14209 | 0 | 30 | 27 | 912 | 364 | 1.3 | 1.3 | 0.1 | 2 |
| 2026-01-05T08:10:00Z | 3.8 | 1.3 | 0.7 | 0.2 | 0.80 | 14232 | 0 | 28 | 23 | 747 | 261 | 0.5 | 1.8 | 0.1 | 2 |
| 2026-01-05T08:15:00Z | 20.1 | 1.3 | 0.6 | 0.2 | 1.63 | 14250 | 0 | 527 | 302 | 13184 | 4224 | 1.0 | 1.0 | 0.9 | 25 |
| 2026-01-05T08:20:00Z | 18.8 | 1.3 | 0.4 | 0.0 | 1.55 | 14170 | 0 | 472 | 326 | 11809 | 4570 | 0.7 | 1.1 | 0.7 | 24 |
| 2026-01-05T08:25:00Z | 19.7 | 1.1 | 0.4 | 0.1 | 1.57 | 14237 | 0 | 486 | 332 | 12143 | 4648 | 1.0 | 1.7 | 1.0 | 25 |
| 2026-01-05T08:30:00Z | 19.1 | 1.2 | 0.8 | 0.2 | 1.42 | 14258 | 0 | 410 | 339 | 10258 | 4740 | 0.7 | 1.6 | 0.9 | 23 |
| 2026-01-05T08:35:00Z | 19.3 | 1.7 | 0.4 | 0.2 | 1.75 | 14174 | 0 | 493 | 252 | 12314 | 3533 | 0.7 | 1.4 | 0.7 | 23 |
| 2026-01-05T08:40:00Z | 18.9 | 1.3 | 0.8 | 0.1 | 1.57 | 14148 | 0 | 517 | 283 | 12916 | 3956 | 1.2 | 1.6 | 1.1 | 24 |
| 2026-01-05T08:45:00Z | 3.8 | 1.6 | 0.6 | 0.1 | 0.95 | 14219 | 0 | 23 | 24 | 505 | 282 | 0.6 | 1.6 | 0.1 | 2 |
| 2026-01-05T08:50:00Z | 4.0 | 1.3 | 0.7 | 0.3 | 0.83 | 14133 | 0 | 19 | 20 | 626 | 219 | 1.0 | 1.3 | 0.0 | 2 |
| 2026-01-05T08:55:00Z | 3.6 | 1.5 | 0.6 | 0.3 | 0.92 | 14147 | 0 | 27 | 24 | 778 | 282 | 1.3 | 1.7 | 0.1 | 2 |
| 2026-01-05T09:00:00Z | 3.9 | 1.7 | 0.6 | 0.3 | 0.91 | 14204 | 0 | 31 | 28 | 806 | 325 | 1.3 | 1.3 | 0.1 | 2 |
| 2026-01-05T09:05:00Z | 3.3 | 1.4 | 0.4 | 0.1 | 0.93 | 14217 | 0 | 31 | 19 | 922 | 297 | 0.9 | 1.2 | 0.1 | 2 |
| 2026-01-05T09:10:00Z | 2.8 | 1.1 | 0.8 | 0.1 | 0.78 | 14254 | 0 | 28 | 23 | 919 | 360 | 0.9 | 1.0 | 0.0 | 2 |
| 2026-01-05T09:15:00Z | 3.5 | 1.2 | 0.5 | 0.1 | 0.95 | 14210 | 0 | 31 | 27 | 923 | 446 | 1.1 | 0.8 | 0.1 | 2 |
| 2026-01-05T09:20:00Z | 3.5 | 1.4 | 0.6 | 0.2 | 0.88 | 14193 | 0 | 31 | 20 | 807 | 317 | 1.0 | 1.7 | 0.1 | 2 |
| 2026-01-05T09:25:00Z | 2.9 | 1.6 | 0.8 | 0.3 | 0.66 | 14154 | 0 | 28 | 25 | 736 | 414 | 0.8 | 1.1 | 0.0 | 2 |
| 2026-01-05T09:30:00Z | 3.1 | 1.2 | 0.7 | 0.0 | 0.90 | 14200 | 0 | 29 | 22 | 767 | 310 | 0.7 | 1.4 | 0.1 | 2 |
| 2026-01-05T09:35:00Z | 3.2 | 1.5 | 0.8 | 0.2 | 1.09 | 14227 | 0 | 30 | 27 | 948 | 324 | 1.1 | 1.0 | 0.1 | 2 |
| 2026-01-05T09:40:00Z | 3.2 | 1.6 | 0.4 | 0.3 | 0.61 | 14189 | 0 | 31 | 19 | 948 | 250 | 0.8 | 1.4 | 0.1 | 2 |
| 2026-01-05T09:45:00Z | 3.2 | 1.4 | 0.4 | 0.3 | 0.97 | 14139 | 0 | 26 | 20 | 640 | 279 | 0.7 | 1.2 | 0.0 | 2 |
| 2026-01-05T09:50:00Z | 2.9 | 1.2 | 0.5 | 0.3 | 0.94 | 14180 | 0 | 19 | 22 | 478 | 325 | 1.2 | 1.4 | 0.1 | 2 |
| 2026-01-05T09:55:00Z | 3.6 | 1.2 | 0.4 | 0.0 | 0.96 | 14206 | 0 | 22 | 20 | 502 | 273 | 1.1 | 1.8 | 0.1 | 2 |
| 2026-01-05T10:00:00Z | 4.1 | 1.4 | 0.8 | 0.2 | 0.74 | 14187 | 0 | 28 | 21 | 810 | 247 | 0.6 | 1.5 | 0.0 | 2 |
| 2026-01-05T10:05:00Z | 3.7 | 1.4 | 0.3 | 0.1 | 0.85 | 14155 | 0 | 19 | 25 | 435 | 306 | 0.9 | 1.4 | 0.1 | 2 |
| 2026-01-05T10:10:00Z | 4.1 | 1.5 | 0.4 | 0.3 | 0.98 | 14238 | 0 | 26 | 29 | 763 | 421 | 0.7 | 1.2 | 0.1 | 2 |
| 2026-01-05T10:15:00Z | 4.3 | 1.3 | 0.6 | 0.2 | 0.90 | 14171 | 0 | 32 | 23 | 964 | 325 | 0.8 | 1.3 | 0.1 | 2 |
| 2026-01-05T10:20:00Z | 3.0 | 1.4 | 0.5 | 0.0 | 0.80 | 14224 | 0 | 33 | 25 | 818 | 399 | 1.1 | 1.3 | 0.1 | 2 |
| 2026-01-05T10:25:00Z | 4.0 | 1.3 | 0.7 | 0.2 | 0.75 | 14205 | 0 | 25 | 24 | 541 | 396 | 0.9 | 1.6 | 0.1 | 2 |
| 2026-01-05T10:30:00Z | 2.9 | 1.7 | 0.6 | 0.1 | 0.97 | 14232 | 0 | 30 | 23 | 718 | 342 | 1.2 | 1.7 | 0.1 | 2 |
| 2026-01-05T10:35:00Z | 2.9 | 1.6 | 0.4 | 0.1 | 0.88 | 14130 | 0 | 31 | 25 | 1043 | 309 | 1.1 | 1.6 | 0.1 | 2 |
| 2026-01-05T10:40:00Z | 3.7 | 1.4 | 0.4 | 0.1 | 0.88 | 14212 | 0 | 24 | 20 | 641 | 233 | 0.8 | 1.0 | 0.0 | 2 |
| 2026-01-05T10:45:00Z | 3.5 | 1.3 | 0.3 | 0.1 | 0.84 | 14224 | 0 | 24 | 22 | 682 | 246 | 0.5 | 1.1 | 0.0 | 2 |
| 2026-01-05T10:50:00Z | 4.4 | 1.3 | 0.5 | 0.1 | 0.92 | 14179 | 0 | 32 | 27 | 709 | 300 | 0.8 | 0.9 | 0.0 | 2 |

… (5,120 more rows and more columns in the original file)
