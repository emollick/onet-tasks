# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OIP-REQ-014\_Capacity\_Requirements\_v3.2.docx

[Open the file](inputs/OIP-REQ-014_Capacity_Requirements_v3.2.docx) · Word document, 38 KB

Rouge Valley Power & Light \| OIP-REQ-014, version 3.2 \| Approved 12 May 2026

| **Version** | **Date**    | **Author**    | **Change**                                                                                                                           |
|-------------|-------------|---------------|--------------------------------------------------------------------------------------------------------------------------------------|
| 3.0         | 3 Nov 2025  | Keith Hussain | Rewritten for OIP. Storm Desk requirements withdrawn.                                                                                |
| 3.1         | 16 Feb 2026 | Keith Hussain | Storm of record changed from RV-2023-0825 to RV-2025-0723 after go-live.                                                             |
| 3.2         | 12 May 2026 | Keith Hussain | CAP-06 (order) and CAP-08 (recovery) added at the request of Distribution Operations. Lookup growth factor raised from 1.30 to 1.50. |

#### 1. Purpose

This document sets how much storm traffic the Outage Intake Platform (OIP) must carry in production. OIP takes outage reports from customers and power-loss messages from smart meters, turns them into outage tickets for the control room, and answers customers who ask for the status of an outage. It replaced Storm Desk on 9 February 2026. It has not yet been through a major storm.

#### 2. The three streams

- **Customer reports.** App, web and phone. The gateway accepts a report, gives it a place on the customer-reports topic and answers the customer at once. A consumer then matches the premise, traces the feeder and makes or joins a ticket. The control room can do nothing with a report until it has a ticket.

- **Status lookups.** App, web and phone. Answered while the customer waits, from the outage status view.

- **Last gasp.** Messages smart meters send as they lose power. Correlated into probable device outages.

#### 3. The design storm

The design storm is the storm of record, RV-2025-0723, replayed. It keeps the timing and geography of the original: each 5-minute interval, each district and each feeder has the share it had on the day. Demand is multiplied by the growth expected by 2029:

| **Stream**       | **Growth factor** | **Basis**                                                    |
|------------------|-------------------|--------------------------------------------------------------|
| Customer reports | 1.20              | Electrification, and more reports per outage through the app |
| Status lookups   | 1.50              | App adoption forecast, Customer Digital, April 2026          |
| Last gasp        | 1.05              | Meter count forecast                                         |

Demand means what customers and meters tried to send, not what the intake took in. Busiest 15 minutes and busiest 60 minutes mean the highest consecutive 5-minute intervals adding up to that length.

#### 4. Requirements

All requirements apply to production. All must hold during the design storm, with the three streams running together.

| **No.** | **Requirement**                                                                                                                                           |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| CAP-01  | Accept every customer report in the busiest 15 minutes for customer reports. None may be turned away by rate limiting.                                    |
| CAP-02  | Of the customer reports received in their busiest 60 minutes, 95 percent have a ticket within 60 seconds of receipt at the gateway.                       |
| CAP-03  | In the busiest 15 minutes for status lookups, 95 percent are answered within 2.0 seconds.                                                                 |
| CAP-04  | In the busiest 15 minutes for last gasp, 95 percent of messages are correlated within 300 seconds.                                                        |
| CAP-05  | Every accepted customer report reaches a ticket. This holds when an application node fails.                                                               |
| CAP-06  | Reports for the same feeder are ticketed in the order the gateway received them.                                                                          |
| CAP-07  | CPU on the application tier, and on the database primary, averages no more than 70 percent over any 15 minutes, with one application node out of service. |
| CAP-08  | From 30 minutes after the end of the busiest 60 minutes for customer reports, no report waits more than 60 seconds for a ticket.                          |
| CAP-09  | No more than 0.5 percent of status lookups fail with a server error.                                                                                      |

#### 5. Why order matters

The ticketing logic infers which device has failed from the sequence of reports along a feeder. Distribution Operations found in the February parallel run that reports handled out of order can open a second ticket for a fault that already has one, and a crew is sent twice. Order between different feeders has no effect.

#### 6. Dates

Production must meet these requirements by 1 March 2027, ahead of the spring storm season.

#### 7. Approval

| **Name**      | **Role**                                | **Date**    |
|---------------|-----------------------------------------|-------------|
| Hannah Larson | Vice President, Distribution Operations | 12 May 2026 |
| Keith Hussain | Product Owner, Outage Systems           | 11 May 2026 |
| Deepa Andrews | Lead Database Administrator             | 11 May 2026 |

## PE-2026-31\_July\_capacity\_runs\_summary.pdf

[Open the file](inputs/PE-2026-31_July_capacity_runs_summary.pdf) · PDF, 42 KB

```
--- page 1 of 2 ---
OIP capacity runs, July 2026: summary
Piotr Montgomery, Performance Engineering. 31 July 2026. Reference PE-2026-31.
We ran OIP in the performance environment on four days in July. Three runs took one stream each and
stepped it up. The fourth, R-104, ran all three streams together for 40 minutes and took out an application
node at 22 minutes. OIP met all nine requirements in OIP-REQ-014.
Environments
Performance
Production
Application nodes
4 of 8 vCPU
10 of 8 vCPU
Database primary
24 vCPU
32 vCPU
Customer-reports partitions
24
24
Build
2026.07
2026.07
Rates
Storm Desk accepted 9.0 customer reports a second at the height of the storm of record. With the 1.20
growth factor that makes 10.8, and R-104 ran at 10.8. Lookups and last gasp ran at about half their design
rates, 75 and 450 a second, because of the injectors we had. R-102 and R-103 took each of those streams
to its full design rate alone.
Customer reports alone, R-101
Throughput levelled off at 15 a second. That is 39 percent above the design rate. CPU never passed 50
percent on either tier, so we expect more application nodes would take it higher.
Results against requirements
No.
Result
Finding
CAP-01
25,812 sent. 25,767 accepted. The other 45 were malformed on purpose. None rate
limited.
Met
CAP-02
95th percentile from receipt to ticket 12.4 seconds in R-104, node loss included.
Met
CAP-03
95th percentile 0.63 seconds in R-104 (injector 3).
Met

--- page 2 of 2 ---
No.
Result
Finding
CAP-04
Worst minute at 900 a second in R-103: 21.9 seconds at the 95th percentile. R-104:
18.5 seconds.
Met
CAP-05
25,718 tickets from 25,767 accepted. The remaining 49 were in the queue when
logging stopped.
Met
CAP-06
Each partition is read by one thread, in order.
Met
CAP-07
Database averaged 58 percent in R-104. Production has a third more CPU, so about 44
percent there. Application tier averaged 67 percent with three nodes up. Production has
nine after losing one.
Met
CAP-08
After the node loss the queue was back to its usual depth in under ten minutes.
Met
CAP-09
0.20 percent server errors in R-104, all injectors.
Met
Raw logs are with Kayla Murphy in data services.
```

## T\_Hill\_capacity\_options.eml

[Open the file](inputs/T_Hill_capacity_options.eml) · email, 2 KB

```
From: Terry Hill <terry.hill@rougevalleypl.com>
To: Linh Lopez <linh.lopez@rougevalleypl.com>
Cc: Kimberly Contreras <kimberly.contreras@rougevalleypl.com>, Deepa Andrews <deepa.andrews@rougevalleypl.com>
Date: Thu, 10 Sep 2026 16:42:09 -0400
Subject: OIP capacity options, prices and dates

Linh,

Kimberly asked me to send you what we could do to OIP before spring. Prices are first-year cost, all in. Weeks are working time from the day the committee says go, which I'm assuming is Monday 28 September.

A. Four more application nodes, 10 to 14. $164,000. 6 weeks. Platform team.
B. Customer-reports topic from 24 to 48 partitions, with the consumer threads to match. $18,000. 3 weeks. Intake team.
C. Change the message key on customer reports from district to feeder. $64,000, most of it regression testing. 8 weeks. Intake team.
D. Read replica for the database, 16 vCPU, physical streaming, same Postgres version as the primary. Status lookups would read from it. $112,000. 10 weeks. DBA team.
E. Database primary from 32 to 48 vCPU. $395,000 with the licence step-up on the support contract. 24 weeks, hardware lead time. DBA team.
F. Switch the status view refresh to REFRESH ... CONCURRENTLY. $22,000. Needs a unique index and a rewrite of the view. It works harder than the plain refresh: Deepa measured about 1.2 vCPU more on the primary, averaged over time. 4 weeks. DBA team.
G. Drop repeat last gasps at the meter head-end before they reach us. Cuts last-gasp volume 35 percent, fairly evenly through a storm. $88,000. 16 weeks, vendor work.
H. Raise the gateway limit on customer reports from 12 to 18 a second. No cost, same-day change.

Each team does one item at a time, so anything for the same team runs back to back. Different teams can overlap. Nothing goes into production from 23 November to 3 January (holiday freeze), but build and test carry on through it.

If you want something that isn't on here, say so, and I'll get it priced.

Terry

Terry Hill
Director, Platform Engineering
Rouge Valley Power & Light
```

## data\_notes.txt

[Open the file](inputs/data_notes.txt) · text, 2 KB

```
OIP JULY 2026 CAPACITY RUNS - WHAT IS IN THE EXTRACTS
Kayla Murphy, data services, 28 Aug 2026 (DATA-2291, DATA-2304)

All run times are UTC. All hosts are on the same time source, worst offset 4 ms.

r104_gateway.csv.gz     one row per customer report request sent in run R-104
  report_id             assigned by the load generator
  received_utc          when the gateway got it
  channel, feeder_id    as sent
  http_status           202 accepted, 400 malformed (load generator sends a few on purpose)
  partition, offset     where it was written on the customer-reports topic; blank if not accepted
                        offsets count up from 0 within each partition

r104_worker.csv.gz      one row per ticket made in R-104, written when the ticket is made
  polled_utc            when the consumer picked the report up (up to 5 at a time)
  started_utc           when work on that report began
  ticketed_utc          when the ticket was made
  node                  application node that did the work

r104_lookups_inj3.csv.gz  status lookups from injector 3 of 5. The other four injectors' request
                        logs were overwritten by R-105 (a smoke run, not part of this). Their counts
                        are in the per-minute file.
  start_utc             when the thread sent the request
  elapsed_ms            from send to last byte

perf_metrics_1min.csv   one row per minute for R-101 (customer reports only), R-102 (lookups only),
                        R-103 (last gasp only), R-104 (all three). Lookups and last gasp are for
                        all injectors together.
  step                  rate the load generator was set to
  report_queue_depth    accepted and not yet ticketed, at the end of the minute
  last_gasp_lag_p95_s   95th percentile for that minute, message received to outage correlated
  app_cpu_pct           average over application nodes that were up
  db_cpu_pct            database primary

prod_topic_partitions.csv  production customer-reports topic, 30 days to 9 Sep 2026. No storms in
                        that window.
prod_config_export.json production settings, 9 Sep 2026
storm_RV-2025-0723_intake.xlsx  see its Notes sheet
```

## perf\_metrics\_1min.csv

[Open the file](inputs/perf_metrics_1min.csv) · CSV table, 14 KB

| run\_id | minute\_utc | step | reports\_ticketed\_per\_s | report\_queue\_depth | lookups\_completed\_per\_s | lookup\_errors | last\_gasp\_per\_s | last\_gasp\_lag\_p95\_s | app\_nodes\_up | app\_cpu\_pct | db\_cpu\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-101 | 2026-07-14T14:55:00Z | idle | 0.0 | 0 | 0.0 | 0 | 0.0 |   | 4 | 3.6 | 2.7 |
| R-101 | 2026-07-14T14:56:00Z | idle | 0.0 | 0 | 0.0 | 0 | 0.0 |   | 4 | 3.3 | 2.1 |
| R-101 | 2026-07-14T14:57:00Z | idle | 0.0 | 0 | 0.0 | 0 | 0.0 |   | 4 | 3.5 | 3.4 |
| R-101 | 2026-07-14T14:58:00Z | idle | 0.0 | 0 | 0.0 | 0 | 0.0 |   | 4 | 2.7 | 2.9 |
| R-101 | 2026-07-14T14:59:00Z | idle | 0.0 | 0 | 0.0 | 0 | 0.0 |   | 4 | 3.2 | 3.1 |
| R-101 | 2026-07-14T15:00:00Z | reports 6/s | 5.73 | 14 | 0.0 | 0 | 0.0 |   | 4 | 19.4 | 15.7 |
| R-101 | 2026-07-14T15:01:00Z | reports 6/s | 6.47 | 8 | 0.0 | 0 | 0.0 |   | 4 | 21.7 | 17.6 |
| R-101 | 2026-07-14T15:02:00Z | reports 6/s | 6.08 | 11 | 0.0 | 0 | 0.0 |   | 4 | 20.7 | 17.1 |
| R-101 | 2026-07-14T15:03:00Z | reports 6/s | 6.02 | 8 | 0.0 | 0 | 0.0 |   | 4 | 19.7 | 16.5 |
| R-101 | 2026-07-14T15:04:00Z | reports 6/s | 5.65 | 14 | 0.0 | 0 | 0.0 |   | 4 | 19.0 | 16.8 |
| R-101 | 2026-07-14T15:05:00Z | reports 6/s | 6.5 | 20 | 0.0 | 0 | 0.0 |   | 4 | 21.0 | 18.5 |
| R-101 | 2026-07-14T15:06:00Z | reports 6/s | 6.1 | 12 | 0.0 | 0 | 0.0 |   | 4 | 20.0 | 17.3 |
| R-101 | 2026-07-14T15:07:00Z | reports 6/s | 5.42 | 16 | 0.0 | 0 | 0.0 |   | 4 | 18.1 | 16.6 |
| R-101 | 2026-07-14T15:08:00Z | reports 6/s | 6.42 | 13 | 0.0 | 0 | 0.0 |   | 4 | 21.0 | 18.0 |
| R-101 | 2026-07-14T15:09:00Z | reports 6/s | 6.47 | 18 | 0.0 | 0 | 0.0 |   | 4 | 20.9 | 17.4 |
| R-101 | 2026-07-14T15:10:00Z | reports 6/s | 5.82 | 6 | 0.0 | 0 | 0.0 |   | 4 | 19.0 | 16.2 |
| R-101 | 2026-07-14T15:11:00Z | reports 6/s | 5.98 | 10 | 0.0 | 0 | 0.0 |   | 4 | 19.3 | 16.8 |
| R-101 | 2026-07-14T15:12:00Z | reports 6/s | 6.12 | 16 | 0.0 | 0 | 0.0 |   | 4 | 20.3 | 16.6 |
| R-101 | 2026-07-14T15:13:00Z | reports 6/s | 6.48 | 9 | 0.0 | 0 | 0.0 |   | 4 | 20.7 | 18.6 |
| R-101 | 2026-07-14T15:14:00Z | reports 6/s | 6.33 | 12 | 0.0 | 0 | 0.0 |   | 4 | 21.9 | 17.6 |
| R-101 | 2026-07-14T15:15:00Z | reports 10/s | 9.33 | 31 | 0.0 | 0 | 0.0 |   | 4 | 29.3 | 25.5 |
| R-101 | 2026-07-14T15:16:00Z | reports 10/s | 9.72 | 37 | 0.0 | 0 | 0.0 |   | 4 | 30.7 | 26.1 |
| R-101 | 2026-07-14T15:17:00Z | reports 10/s | 9.88 | 21 | 0.0 | 0 | 0.0 |   | 4 | 30.7 | 26.7 |
| R-101 | 2026-07-14T15:18:00Z | reports 10/s | 9.82 | 39 | 0.0 | 0 | 0.0 |   | 4 | 31.0 | 26.3 |
| R-101 | 2026-07-14T15:19:00Z | reports 10/s | 10.68 | 48 | 0.0 | 0 | 0.0 |   | 4 | 33.9 | 28.3 |
| R-101 | 2026-07-14T15:20:00Z | reports 10/s | 9.6 | 25 | 0.0 | 0 | 0.0 |   | 4 | 30.2 | 25.4 |
| R-101 | 2026-07-14T15:21:00Z | reports 10/s | 9.9 | 42 | 0.0 | 0 | 0.0 |   | 4 | 31.3 | 26.5 |
| R-101 | 2026-07-14T15:22:00Z | reports 10/s | 10.82 | 37 | 0.0 | 0 | 0.0 |   | 4 | 33.2 | 28.7 |
| R-101 | 2026-07-14T15:23:00Z | reports 10/s | 9.58 | 30 | 0.0 | 0 | 0.0 |   | 4 | 30.4 | 25.5 |
| R-101 | 2026-07-14T15:24:00Z | reports 10/s | 9.83 | 39 | 0.0 | 0 | 0.0 |   | 4 | 31.8 | 25.9 |
| R-101 | 2026-07-14T15:25:00Z | reports 10/s | 9.58 | 20 | 0.0 | 0 | 0.0 |   | 4 | 30.6 | 25.3 |
| R-101 | 2026-07-14T15:26:00Z | reports 10/s | 9.57 | 22 | 0.0 | 0 | 0.0 |   | 4 | 31.1 | 25.7 |
| R-101 | 2026-07-14T15:27:00Z | reports 10/s | 10.02 | 40 | 0.0 | 0 | 0.0 |   | 4 | 30.7 | 27.0 |
| R-101 | 2026-07-14T15:28:00Z | reports 10/s | 10.45 | 31 | 0.0 | 0 | 0.0 |   | 4 | 31.4 | 27.1 |
| R-101 | 2026-07-14T15:29:00Z | reports 10/s | 9.62 | 30 | 0.0 | 0 | 0.0 |   | 4 | 30.1 | 25.5 |
| R-101 | 2026-07-14T15:30:00Z | reports 14/s | 13.0 | 115 | 0.0 | 0 | 0.0 |   | 4 | 39.9 | 33.5 |
| R-101 | 2026-07-14T15:31:00Z | reports 14/s | 13.58 | 156 | 0.0 | 0 | 0.0 |   | 4 | 41.7 | 35.0 |
| R-101 | 2026-07-14T15:32:00Z | reports 14/s | 13.85 | 148 | 0.0 | 0 | 0.0 |   | 4 | 43.1 | 35.7 |
| R-101 | 2026-07-14T15:33:00Z | reports 14/s | 13.6 | 137 | 0.0 | 0 | 0.0 |   | 4 | 41.5 | 35.2 |
| R-101 | 2026-07-14T15:34:00Z | reports 14/s | 14.02 | 190 | 0.0 | 0 | 0.0 |   | 4 | 42.9 | 36.8 |
| R-101 | 2026-07-14T15:35:00Z | reports 14/s | 13.83 | 199 | 0.0 | 0 | 0.0 |   | 4 | 42.1 | 36.0 |
| R-101 | 2026-07-14T15:36:00Z | reports 14/s | 13.83 | 167 | 0.0 | 0 | 0.0 |   | 4 | 41.1 | 35.9 |
| R-101 | 2026-07-14T15:37:00Z | reports 14/s | 13.67 | 188 | 0.0 | 0 | 0.0 |   | 4 | 41.2 | 35.5 |
| R-101 | 2026-07-14T15:38:00Z | reports 14/s | 13.85 | 214 | 0.0 | 0 | 0.0 |   | 4 | 41.5 | 36.2 |
| R-101 | 2026-07-14T15:39:00Z | reports 14/s | 13.95 | 193 | 0.0 | 0 | 0.0 |   | 4 | 42.8 | 35.9 |
| R-101 | 2026-07-14T15:40:00Z | reports 14/s | 14.38 | 178 | 0.0 | 0 | 0.0 |   | 4 | 43.3 | 38.5 |
| R-101 | 2026-07-14T15:41:00Z | reports 14/s | 14.52 | 185 | 0.0 | 0 | 0.0 |   | 4 | 44.0 | 36.9 |
| R-101 | 2026-07-14T15:42:00Z | reports 14/s | 13.98 | 209 | 0.0 | 0 | 0.0 |   | 4 | 41.7 | 36.1 |
| R-101 | 2026-07-14T15:43:00Z | reports 14/s | 14.07 | 174 | 0.0 | 0 | 0.0 |   | 4 | 43.2 | 36.6 |
| R-101 | 2026-07-14T15:44:00Z | reports 14/s | 13.53 | 172 | 0.0 | 0 | 0.0 |   | 4 | 40.7 | 34.7 |
| R-101 | 2026-07-14T15:45:00Z | reports 16/s | 14.5 | 275 | 0.0 | 0 | 0.0 |   | 4 | 44.2 | 37.5 |
| R-101 | 2026-07-14T15:46:00Z | reports 16/s | 14.7 | 327 | 0.0 | 0 | 0.0 |   | 4 | 43.4 | 38.0 |
| R-101 | 2026-07-14T15:47:00Z | reports 16/s | 14.75 | 427 | 0.0 | 0 | 0.0 |   | 4 | 44.7 | 38.2 |
| R-101 | 2026-07-14T15:48:00Z | reports 16/s | 15.07 | 456 | 0.0 | 0 | 0.0 |   | 4 | 45.4 | 39.1 |
| R-101 | 2026-07-14T15:49:00Z | reports 16/s | 14.75 | 556 | 0.0 | 0 | 0.0 |   | 4 | 44.4 | 37.8 |
| R-101 | 2026-07-14T15:50:00Z | reports 16/s | 14.72 | 656 | 0.0 | 0 | 0.0 |   | 4 | 43.9 | 38.3 |
| R-101 | 2026-07-14T15:51:00Z | reports 16/s | 15.13 | 693 | 0.0 | 0 | 0.0 |   | 4 | 46.0 | 39.5 |
| R-101 | 2026-07-14T15:52:00Z | reports 16/s | 14.82 | 736 | 0.0 | 0 | 0.0 |   | 4 | 44.7 | 39.0 |
| R-101 | 2026-07-14T15:53:00Z | reports 16/s | 15.02 | 815 | 0.0 | 0 | 0.0 |   | 4 | 45.1 | 39.7 |

… (139 more rows in the original file)

## prod\_config\_export.json

[Open the file](inputs/prod_config_export.json) · JSON data, 3 KB

```
{
  "export": {
    "system": "oip-prod",
    "exported_at": "2026-09-09T08:14:22-04:00",
    "exported_by": "tprice",
    "change_ref": "CHG-118204"
  },
  "gateway": {
    "replicas": 4,
    "routes": {
      "POST /v2/reports": {
        "rate_limit_per_s": 12,
        "burst": 60,
        "on_limit": "429",
        "mode": "async_202"
      },
      "GET /v2/status": {
        "rate_limit_per_s": 400,
        "burst": 800,
        "on_limit": "429",
        "mode": "sync"
      }
    },
    "client_resend_on_429": 2
  },
  "app_tier": {
    "nodes": 10,
    "vcpu_per_node": 8,
    "memory_gb_per_node": 32,
    "autoscaling": false,
    "instance_family": "c7"
  },
  "messaging": {
    "topics": {
      "customer-reports": {
        "partitions": 24,
        "replication": 3,
        "message_key": "district_code",
        "partitioner": "murmur2 (default)",
        "retention_h": 72
      },
      "ami-last-gasp": {
        "partitions": 16,
        "replication": 3,
        "message_key": "meter_collector_id",
        "partitioner": "murmur2 (default)",
        "retention_h": 24
      }
    },
    "consumers": {
      "report-ticketer": {
        "topic": "customer-reports",
        "threads_per_partition": 1,
        "max_poll_records": 5,
        "offset_commit": "on_poll",
        "session_timeout_ms": 45000
      },
      "last-gasp-correlator": {
        "topic": "ami-last-gasp",
        "threads_per_partition": 1,
        "max_poll_records": 2000,
        "offset_commit": "after_process",
        "session_timeout_ms": 45000
      }
    }
  },
  "database": {
    "engine": "PostgreSQL 15.6",
    "primary": {
      "host": "oip-prod-db-01",
      "vcpu": 32,
      "memory_gb": 256,
      "instance_family": "m7"
    },
    "standbys": [],
    "schemas": [
      {
        "name": "oip",
        "owner": "outage intake"
      },
      {
        "name": "crew_dispatch",
        "owner": "field operations",
        "cpu_vcpu_avg_bluesky": 1.1,
        "cpu_vcpu_avg_storm": 4.8,
        "source": "DBA capacity note 2026-06, storm-mode drill"
      }
    ],
    "settings": {
      "max_connections": 600,
      "checkpoint_timeout": "15min",
      "shared_buffers": "64GB"
    },
    "scheduled_jobs": [
      {
        "name": "refresh_outage_status",
        "every_s": 300,
        "sql": "REFRESH MATERIALIZED VIEW oip.outage_status_mv",
        "read_by": [
          "GET /v2/status"
        ]
      },
      {
        "name": "purge_old_lookups",
        "cron": "15 3 * * *",
        "sql": "CALL oip.purge_lookup_log(90)"
      },
      {
        "name": "vacuum_tickets",
        "cron": "40 2 * * *",
        "sql": "VACUUM (ANALYZE) oip.ticket"
      }
    ]
  }
}
```

## prod\_topic\_partitions.csv

[Open the file](inputs/prod_topic_partitions.csv) · CSV table, 1 KB

| partition | consumer\_node | keys\_seen\_30d | messages\_30d | current\_lag |
|---|---|---|---|---|
| 0 | oip-prod-01 | DET MTC SCS | 604 | 0 |
| 1 | oip-prod-02 | WAR | 214 | 0 |
| 2 | oip-prod-03 |   | 0 | 0 |
| 3 | oip-prod-04 |   | 0 | 0 |
| 4 | oip-prod-05 |   | 0 | 0 |
| 5 | oip-prod-06 | DTC | 311 | 0 |
| 6 | oip-prod-07 |   | 0 | 0 |
| 7 | oip-prod-08 | DRB TRY | 966 | 0 |
| 8 | oip-prod-09 | MON | 222 | 0 |
| 9 | oip-prod-10 | PHR | 88 | 0 |
| 10 | oip-prod-01 |   | 0 | 0 |
| 11 | oip-prod-02 | CAN PTC SFD | 1075 | 0 |
| 12 | oip-prod-03 |   | 0 | 0 |
| 13 | oip-prod-04 | FRM YPS | 807 | 0 |
| 14 | oip-prod-05 | WST | 564 | 0 |
| 15 | oip-prod-06 |   | 0 | 0 |
| 16 | oip-prod-07 | LAP NOV RDF | 1027 | 0 |
| 17 | oip-prod-08 | DNR DTW | 1264 | 0 |
| 18 | oip-prod-09 | HWL | 150 | 0 |
| 19 | oip-prod-10 | RMO RYO | 365 | 0 |
| 20 | oip-prod-01 |   | 0 | 0 |
| 21 | oip-prod-02 | LIV | 551 | 0 |
| 22 | oip-prod-03 | ANN TAY | 915 | 0 |
| 23 | oip-prod-04 |   | 0 | 0 |

## r104\_gateway.csv.gz

[Open the file](inputs/r104_gateway.csv.gz) · GZ file, 316 KB

GZ file (316 KB).

## r104\_loadtest.yaml

[Open the file](inputs/r104_loadtest.yaml) · YAML, 1 KB

```
# Run R-104, combined mix. Owner: P. Montgomery. Repo tag perf-2026.07.3
run_id: R-104
environment: oip-perf
window_utc: {start: "2026-07-21T14:00:00Z", end: "2026-07-21T14:40:00Z"}
logging: {gateway: full, worker: full, lookups: per_injector, stop_at: window_end}

target:
  app_nodes: 4            # 8 vCPU each, c7, same build as prod 2026.07
  db_primary_vcpu: 24     # m7, PostgreSQL 15.6, OIP schema only
  topics:
    customer-reports: {partitions: 24}
    ami-last-gasp: {partitions: 16}
  consumers:
    report-ticketer: {threads_per_partition: 1, max_poll_records: 5, offset_commit: on_poll}
  scheduled_jobs: as_prod

scenarios:
  customer_reports:
    executor: arrival_rate
    distribution: poisson
    rate_per_s: 10.8
    feeder_pool: feeders_2026.csv     # 657 feeders, picked evenly
    message_key: "${__UUID()}"
    channels: {APP: 0.46, IVR: 0.33, WEB: 0.21}
  status_lookups:
    executor: looping_threads
    injectors: 5
    threads_per_injector: 45
    pacing_s: 3.0                     # start to start
    on_overrun: start_next_immediately # schedule moves with it
    client_timeout_s: 60
    target_rate_per_s: 75
  last_gasp:
    executor: arrival_rate
    rate_per_s: 450
    batch: 50

events:
  - {at: "00:22:07", action: kill_node, node: PERF-APP-03, restore: never}
```

## r104\_lookups\_inj3.csv.gz

[Open the file](inputs/r104_lookups_inj3.csv.gz) · GZ file, 203 KB

GZ file (203 KB).

## r104\_worker.csv.gz

[Open the file](inputs/r104_worker.csv.gz) · GZ file, 464 KB

GZ file (464 KB).

## storm\_RV-2025-0723\_intake.xlsx

[Open the file](inputs/storm_RV-2025-0723_intake.xlsx) · Excel workbook, 145 KB

**Sheet: Reports\_5min**

| interval\_start\_local | district\_code | received | accepted | rejected\_429 | resends |
|---|---|---|---|---|---|
| 2025-07-23 13:00 | DRB | 4 | 4 | 0 | 0 |
| 2025-07-23 13:00 | DNR | 8 | 8 | 0 | 0 |
| 2025-07-23 13:00 | RDF | 4 | 4 | 0 | 0 |
| 2025-07-23 13:00 | LIV | 5 | 5 | 0 | 0 |
| 2025-07-23 13:00 | WST | 5 | 5 | 0 | 0 |
| 2025-07-23 13:00 | CAN | 1 | 1 | 0 | 0 |
| 2025-07-23 13:00 | TAY | 2 | 2 | 0 | 0 |
| 2025-07-23 13:00 | YPS | 3 | 3 | 0 | 0 |
| 2025-07-23 13:00 | ANN | 2 | 2 | 0 | 0 |
| 2025-07-23 13:00 | NOV | 0 | 0 | 0 | 0 |
| 2025-07-23 13:00 | FRM | 4 | 4 | 0 | 0 |
| 2025-07-23 13:00 | SFD | 2 | 2 | 0 | 0 |
| 2025-07-23 13:00 | DTW | 0 | 0 | 0 | 0 |
| 2025-07-23 13:00 | DET | 1 | 1 | 0 | 0 |
| 2025-07-23 13:00 | DTC | 0 | 0 | 0 | 0 |
| 2025-07-23 13:00 | RYO | 1 | 1 | 0 | 0 |
| 2025-07-23 13:00 | TRY | 2 | 2 | 0 | 0 |
| 2025-07-23 13:00 | WAR | 0 | 0 | 0 | 0 |
| 2025-07-23 13:00 | SCS | 3 | 3 | 0 | 0 |
| 2025-07-23 13:00 | MTC | 1 | 1 | 0 | 0 |
| 2025-07-23 13:00 | PTC | 0 | 0 | 0 | 0 |
| 2025-07-23 13:00 | HWL | 2 | 2 | 0 | 0 |
| 2025-07-23 13:00 | MON | 3 | 3 | 0 | 0 |
| 2025-07-23 13:00 | PHR | 0 | 0 | 0 | 0 |
| 2025-07-23 13:00 | LAP | 0 | 0 | 0 | 0 |
| 2025-07-23 13:00 | RMO | 0 | 0 | 0 | 0 |
| 2025-07-23 13:05 | DRB | 4 | 4 | 0 | 0 |
| 2025-07-23 13:05 | DNR | 3 | 3 | 0 | 0 |
| 2025-07-23 13:05 | RDF | 3 | 3 | 0 | 0 |
| 2025-07-23 13:05 | LIV | 6 | 6 | 0 | 0 |
| 2025-07-23 13:05 | WST | 2 | 2 | 0 | 0 |
| 2025-07-23 13:05 | CAN | 1 | 1 | 0 | 0 |
| 2025-07-23 13:05 | TAY | 5 | 5 | 0 | 0 |
| 2025-07-23 13:05 | YPS | 3 | 3 | 0 | 0 |
| 2025-07-23 13:05 | ANN | 2 | 2 | 0 | 0 |
| 2025-07-23 13:05 | NOV | 2 | 2 | 0 | 0 |
| 2025-07-23 13:05 | FRM | 1 | 1 | 0 | 0 |
| 2025-07-23 13:05 | SFD | 0 | 0 | 0 | 0 |
| 2025-07-23 13:05 | DTW | 3 | 3 | 0 | 0 |
| 2025-07-23 13:05 | DET | 1 | 1 | 0 | 0 |
| 2025-07-23 13:05 | DTC | 2 | 2 | 0 | 0 |
| 2025-07-23 13:05 | RYO | 5 | 5 | 0 | 0 |
| 2025-07-23 13:05 | TRY | 0 | 0 | 0 | 0 |
| 2025-07-23 13:05 | WAR | 0 | 0 | 0 | 0 |
| 2025-07-23 13:05 | SCS | 0 | 0 | 0 | 0 |
| 2025-07-23 13:05 | MTC | 1 | 1 | 0 | 0 |
| 2025-07-23 13:05 | PTC | 0 | 0 | 0 | 0 |
| 2025-07-23 13:05 | HWL | 1 | 1 | 0 | 0 |
| 2025-07-23 13:05 | MON | 0 | 0 | 0 | 0 |
| 2025-07-23 13:05 | PHR | 1 | 1 | 0 | 0 |
| 2025-07-23 13:05 | LAP | 0 | 0 | 0 | 0 |
| 2025-07-23 13:05 | RMO | 0 | 0 | 0 | 0 |
| 2025-07-23 13:10 | DRB | 5 | 5 | 0 | 0 |
| 2025-07-23 13:10 | DNR | 5 | 5 | 0 | 0 |
| 2025-07-23 13:10 | RDF | 1 | 1 | 0 | 0 |
| 2025-07-23 13:10 | LIV | 4 | 4 | 0 | 0 |
| 2025-07-23 13:10 | WST | 4 | 4 | 0 | 0 |
| 2025-07-23 13:10 | CAN | 2 | 2 | 0 | 0 |
| 2025-07-23 13:10 | TAY | 1 | 1 | 0 | 0 |

… (4,933 more rows in the original file)

**Sheet: Lookups\_LastGasp\_5min**

| interval\_start\_local | status\_lookups | last\_gasp\_messages |
|---|---|---|
| 2025-07-23 13:00 | 1273 | 2591 |
| 2025-07-23 13:05 | 1295 | 2680 |
| 2025-07-23 13:10 | 1328 | 2591 |
| 2025-07-23 13:15 | 1302 | 2645 |
| 2025-07-23 13:20 | 1568 | 2586 |
| 2025-07-23 13:25 | 1671 | 2532 |
| 2025-07-23 13:30 | 1630 | 2651 |
| 2025-07-23 13:35 | 1767 | 2655 |
| 2025-07-23 13:40 | 1820 | 2642 |
| 2025-07-23 13:45 | 2056 | 2660 |
| 2025-07-23 13:50 | 2223 | 2653 |
| 2025-07-23 13:55 | 2358 | 2643 |
| 2025-07-23 14:00 | 2500 | 2674 |
| 2025-07-23 14:05 | 2722 | 2741 |
| 2025-07-23 14:10 | 2800 | 2676 |
| 2025-07-23 14:15 | 3293 | 2772 |
| 2025-07-23 14:20 | 3358 | 2746 |
| 2025-07-23 14:25 | 3680 | 2984 |
| 2025-07-23 14:30 | 3771 | 3206 |
| 2025-07-23 14:35 | 4184 | 3432 |
| 2025-07-23 14:40 | 4657 | 3808 |
| 2025-07-23 14:45 | 4897 | 4396 |
| 2025-07-23 14:50 | 5147 | 5083 |
| 2025-07-23 14:55 | 5544 | 6746 |
| 2025-07-23 15:00 | 6001 | 8292 |
| 2025-07-23 15:05 | 6420 | 10393 |
| 2025-07-23 15:10 | 6915 | 14156 |
| 2025-07-23 15:15 | 7490 | 18587 |
| 2025-07-23 15:20 | 8373 | 22930 |
| 2025-07-23 15:25 | 8763 | 31501 |
| 2025-07-23 15:30 | 9110 | 39990 |
| 2025-07-23 15:35 | 9741 | 53223 |
| 2025-07-23 15:40 | 10295 | 70990 |
| 2025-07-23 15:45 | 11023 | 86497 |
| 2025-07-23 15:50 | 11689 | 107276 |
| 2025-07-23 15:55 | 12923 | 134292 |
| 2025-07-23 16:00 | 13684 | 158494 |
| 2025-07-23 16:05 | 14008 | 183463 |
| 2025-07-23 16:10 | 15656 | 230781 |
| 2025-07-23 16:15 | 16272 | 247232 |
| 2025-07-23 16:20 | 17232 | 273056 |
| 2025-07-23 16:25 | 17186 | 259050 |
| 2025-07-23 16:30 | 18903 | 250238 |
| 2025-07-23 16:35 | 20618 | 231931 |
| 2025-07-23 16:40 | 19373 | 230768 |
| 2025-07-23 16:45 | 21220 | 225585 |
| 2025-07-23 16:50 | 22835 | 210069 |
| 2025-07-23 16:55 | 23165 | 181743 |
| 2025-07-23 17:00 | 23797 | 163311 |
| 2025-07-23 17:05 | 25496 | 157250 |
| 2025-07-23 17:10 | 25026 | 157048 |
| 2025-07-23 17:15 | 26638 | 153051 |
| 2025-07-23 17:20 | 27866 | 135849 |
| 2025-07-23 17:25 | 26792 | 120383 |
| 2025-07-23 17:30 | 28547 | 107410 |
| 2025-07-23 17:35 | 29571 | 102771 |
| 2025-07-23 17:40 | 28281 | 97719 |
| 2025-07-23 17:45 | 29469 | 84344 |
| 2025-07-23 17:50 | 30309 | 81751 |

… (133 more rows in the original file)

**Sheet: Feeders\_1655\_1755**

| feeder\_id | district\_code | reports\_excl\_resends |
|---|---|---|
| DRB-1041 | DRB | 76 |
| DRB-1057 | DRB | 98 |
| DRB-1088 | DRB | 111 |
| DRB-1116 | DRB | 183 |
| DRB-1128 | DRB | 61 |
| DRB-1140 | DRB | 68 |
| DRB-1159 | DRB | 34 |
| DRB-1160 | DRB | 69 |
| DRB-1181 | DRB | 87 |
| DRB-1185 | DRB | 40 |
| DRB-1201 | DRB | 71 |
| DRB-1204 | DRB | 66 |
| DRB-1233 | DRB | 523 |
| DRB-1257 | DRB | 63 |
| DRB-1305 | DRB | 137 |
| DRB-1314 | DRB | 81 |
| DRB-1320 | DRB | 67 |
| DRB-1330 | DRB | 91 |
| DRB-1336 | DRB | 79 |
| DRB-1343 | DRB | 62 |
| DRB-1351 | DRB | 61 |
| DRB-1361 | DRB | 65 |
| DRB-1375 | DRB | 50 |
| DRB-1386 | DRB | 78 |
| DRB-1443 | DRB | 75 |
| DRB-1453 | DRB | 121 |
| DRB-1525 | DRB | 147 |
| DRB-1547 | DRB | 67 |
| DRB-1550 | DRB | 45 |
| DRB-1587 | DRB | 152 |
| DRB-1603 | DRB | 59 |
| DRB-1634 | DRB | 73 |
| DRB-1659 | DRB | 50 |
| DRB-1694 | DRB | 80 |
| DRB-1707 | DRB | 142 |
| DRB-1717 | DRB | 130 |
| DRB-1736 | DRB | 33 |
| DRB-1746 | DRB | 43 |
| DRB-1752 | DRB | 64 |
| DRB-1758 | DRB | 57 |
| DRB-1766 | DRB | 105 |
| DRB-1771 | DRB | 19 |
| DRB-1826 | DRB | 138 |
| DRB-1851 | DRB | 34 |
| DRB-1866 | DRB | 113 |
| DRB-1879 | DRB | 32 |
| DRB-1926 | DRB | 56 |
| DRB-1944 | DRB | 125 |
| DRB-1958 | DRB | 68 |
| DRB-1986 | DRB | 119 |
| DRB-1991 | DRB | 294 |
| DNR-1018 | DNR | 79 |
| DNR-1021 | DNR | 184 |
| DNR-1022 | DNR | 158 |
| DNR-1027 | DNR | 177 |
| DNR-1033 | DNR | 74 |
| DNR-1063 | DNR | 40 |
| DNR-1075 | DNR | 77 |
| DNR-1085 | DNR | 151 |

… (598 more rows in the original file)

**Sheet: Districts**

| district\_code | service\_district | feeders |
|---|---|---|
| DRB | Dearborn | 51 |
| DNR | Downriver | 56 |
| RDF | Redford | 41 |
| LIV | Livonia | 39 |
| WST | Westland | 36 |
| CAN | Canton | 30 |
| TAY | Taylor | 34 |
| YPS | Ypsilanti | 25 |
| ANN | Ann Arbor | 26 |
| NOV | Novi | 22 |
| FRM | Farmington Hills | 27 |
| SFD | Southfield | 25 |
| DTW | Detroit West | 33 |
| DET | Detroit East | 22 |
| DTC | Detroit Central | 21 |
| RYO | Royal Oak | 19 |
| TRY | Troy | 17 |
| WAR | Warren | 17 |
| SCS | St. Clair Shores | 15 |
| MTC | Mount Clemens | 14 |
| PTC | Pontiac | 16 |
| HWL | Howell | 15 |
| MON | Monroe | 17 |
| PHR | Port Huron | 13 |
| LAP | Lapeer | 13 |
| RMO | Romeo | 13 |

**Sheet: Notes**

| Event | RV-2025-0723, storm of record. 431,200 customers out at the worst point. |
|---|---|
| Source | Storm Desk gateway archive (retired February 2026), pulled 27 Aug 2026 by K. Murphy, ticket DATA-2291. |
| Times | Local (Eastern daylight). interval\_start\_local is the start of a 5-minute interval. 23 Jul 2025 13:00 to 24 Jul 05:00. |
| received | Every customer report request that reached the gateway: app, web and phone. |
| accepted | Requests taken in (HTTP 202). |
| rejected\_429 | Requests turned away by the rate limit (HTTP 429). Storm Desk was limited to 9 reports a second, all districts together. |
| resends | Requests in "received" that carried the resend header. App, web and phone all resend a report by themselves after a 429, up to twice, a few seconds apart. They do not resend for any other reason. |
| status\_lookups | Outage-status requests from app, web and phone. None were rate limited. |
| last\_gasp\_messages | Power-loss messages from smart meters, as delivered by the head-end. |
| Feeders\_1655\_1755 | Reports by feeder for 16:55 to 17:55 on 23 July only. Feeder-level counts were not kept for the rest of the event. |
