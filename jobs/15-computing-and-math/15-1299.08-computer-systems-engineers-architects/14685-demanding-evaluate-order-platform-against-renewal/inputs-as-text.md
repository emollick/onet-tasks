# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Schedule\_C\_Service\_Requirements\_DRAFT.pdf

[Open the file](inputs/01_Schedule_C_Service_Requirements_DRAFT.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
BVM-MSA-2021-0447  Schedule C  Draft 3, 5 February 2026
Page 1
Schedule C: Service Requirements
Master Services Agreement BVM-MSA-2021-0447 between Brazos & Vine Markets, Inc. (the Client) and
Anzalduas Cold Chain Logistics, LP (the Provider). Draft 3 for the renewal term beginning 1 June 2026.
1. Definitions
Order Service means the portal, the API and the EDI exchange by which the Client places and follows
warehouse orders, as reached by the Client from its own network.
Downtime means any minute in which the Provider's synthetic order transaction fails, from the start of
service impact to restoration. Minutes covered by more than one incident are counted once.
Planned Maintenance means work between 00:00 and 04:00 Central on a Sunday of which the Client has
had at least five business days' notice. It is not Downtime. Work outside those hours, or without that notice, is
Downtime to the extent that it stops the Order Service.
2. Requirements
No.
Requirement
Level
Measurement
C1
Availability of the Order
Service
At least 99.90% in each calendar
month
Minutes in the month less Downtime,
divided by minutes in the month
C2
API response
At least 95.0% of calls completed in
2.0 seconds or less in each calendar
month
All API calls received between 05:00 and
21:00 Central. A timeout or 5xx reply counts
as a call not completed in time
C3
EDI acknowledgement
At least 99.0% of the Client's 940
documents in each calendar month
From receipt of the 940 to dispatch of the
997, 15 minutes or less
C4
Data loss if the McAllen site
is lost
No more than 15 minutes of
committed transactions
At whatever hour the loss occurs
C5
Recovery if the McAllen site
is lost
No more than 4 hours
From the loss of the site to the Client's use
of the Order Service from its own network
C6
Recovery from data
corruption or malicious
encryption
The database can be restored to any
point in the preceding 14 days, to
within 15 minutes
At least one backup copy is held that no
administrative account of the Provider's
production domain can alter or delete
C7
Growth
C1, C2 and C3 continue to be met
from 1 October 2026
The Client's volumes at 1.6 times those of
January 2026, in the same daily pattern.
The Buda distribution center joins the
service on that date
3. Effective date
C1 to C6 apply from 1 June 2026 and C7 from 1 October 2026. Where the Provider expects that a
requirement will not be met on its date, the parties will record the exception, the interim level and the date of
compliance in Annex C-1 before signature.
4. Platform Improvement Allowance
The Client will bear the cost of agreed improvements to the platform up to US$96,000. The allowance covers
all first-year costs: purchase, installation, labor charged under the Provider's rate sheet and the first twelve
months of recurring charges. It is open-book. Improvements are agreed by the Client's Vendor Continuity
Committee as a single package. Any cost above the allowance needs the separate written agreement of both

--- page 2 of 2 ---
BVM-MSA-2021-0447  Schedule C  Draft 3, 5 February 2026
Page 2
parties.
5. Seasonal freeze
From 2 February to 19 April 2026 the Provider will make no change to the production database server, the
storage arrays, or network routing, and no change of any kind that interrupts the Order Service. The following
may proceed: monitoring, documentation, the lifetime (TTL) values of DNS records, orders for equipment
and services, and work confined to the Dallas site. The Client's Vice President, Supply Chain Systems, may
consent in writing to an exception.
6. Reporting
The Provider will report C1 to C3 monthly by the measurements in section 2, and C4 to C6 twice a year on
the evidence of tests.
```

## 02\_Order\_Platform\_System\_Description.docx

[Open the file](inputs/02_Order_Platform_System_Description.docx) · Word document, 154 KB

Document SYS-DESC-014, revision 6, 30 January 2026. Owner: Maria Tesfaye, Infrastructure Operations. Reviewed: Mark Murray, Director of Information Technology.

#### 1. What the platform does

The order platform takes warehouse shipping orders from clients, releases them to the floor of our McAllen, Pharr and Edinburg cold stores, and returns acknowledgements, shipment notices and stock figures. Seven client companies use it. Brazos & Vine Markets (BVM) is the largest. About 1,650 employees work at sites that depend on it, around the clock, with the heaviest traffic from October to April when Mexican produce is crossing.

Clients reach it three ways: a web portal, an API used by their own ordering and transport systems, and EDI over AS2 (940 orders in; 997, 945 and 944 out). Handheld terminals and label printers on the floor use the same database.

#### 2. Layout

(picture)

Figure 1. Order platform, both sites. Domain controllers, load balancers and backup shown for completeness.

| Layer       | Components                                   | Remarks                                                                                     |
|-------------|----------------------------------------------|---------------------------------------------------------------------------------------------|
| Edge        | MCA-FW01; CKT-A internet; CKT-B private line | Two circuits from different carriers                                                        |
| Application | MCA-APP01 to 03 behind MCA-LB01/02           | Stateless. Any two nodes carry the peak load                                                |
| Database    | MCA-SQL01, database WMS_PROD                 | SQL Server 2019 Standard                                                                    |
| EDI         | MCA-EDI01                                    | AS2 listener and translator. Documents are translated one after another in order of arrival |
| Identity    | MCA-DC01, MCA-DC02                           | Service accounts, server logon and internal DNS for both sites                              |
| Storage     | MCA-SAN01, DAL-SAN01                         | Asynchronous replication                                                                    |
| Recovery    | Dallas colocation, cage 14                   | Warm standby                                                                                |

#### 3. Database server

Until July 2025 WMS_PROD ran on a physical server with two 8-core processors and 256 GB of memory, attached to MCA-SAN01. On the weekend of 19 and 20 July 2025 it was converted to a virtual machine, MCA-SQL01, on the McAllen cluster. Memory, core count, edition, database settings and storage volumes were carried over unchanged. The old server has been retired.

MCA-SQL01 was built from our standard template. Under the VM build standard (STD-VM-03, 2019) Windows virtual machines are given their vCPUs as one core per socket.

Load has grown modestly. The API took 18.7 million calls in January 2025 and 20.0 million in January 2026.

Since late October 2025 order transactions have timed out on some weekday afternoons. Processor use on MCA-SQL01 stands near 26% on those occasions, and the working view in the team is that storage is the limit. The storage vendor agrees. Priya Hussain, Database Administration, has an open case.

#### 4. EDI

Documents from all clients share one queue. Orders arrive in drops, the largest from BVM at about 14:00 and 18:30. The translator posts the order to WMS_PROD and then sends the 997. Average translator use over the month is low, below 5% of the time.

#### 5. Storage, replication and recovery site

MCA-SAN01 takes a snapshot of the replication group every 15 minutes and sends the changed blocks to DAL-SAN01 over CKT-B. A snapshot can be used in Dallas only when its transfer has finished. We state the recovery point as 15 minutes on that basis. If McAllen is lost, Dallas promotes the last complete snapshot and the standby servers are started under plan DRP-07.

Public names are changed by hand in DNS to the Dallas addresses at the end of the recovery. Both name servers stay in our control if McAllen is lost (ns2 is in Dallas).

#### 6. Backup

The backup server takes a full database backup on Saturday, differentials on other nights and log backups every 15 minutes. Files go to MCA-BKP01 and are copied to DAL-BKP01. Retention and job results are in the platform inventory. A restore of the latest full backup is tested each month.

#### 7. Monitoring and reporting

MCA-MON01 polls the public address of the portal each minute and collects the counters used in the monthly KPI summary. A synthetic order transaction, which logs in, places and cancels a test order, was added in July 2025. Its results are noted in the incident register but are not used in the KPI summary.

#### 8. Change control

Production changes are made on Sundays between 00:00 and 04:00 Central with notice to clients. Emergency changes need the approval of the Director of Information Technology and, during a seasonal freeze, the written consent of the affected client.

## 03\_Platform\_Inventory.xlsx

[Open the file](inputs/03_Platform_Inventory.xlsx) · Excel workbook, 15 KB

**Sheet: Hosts**

| Virtual hosts - extract 2 February 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Host | Site | Model | Sockets | Cores per socket | Hyperthreading | RAM GB | CPU avg % (Jan) | CPU peak % (Jan) | Cluster |
| MCA-ESX01 | McAllen | 2U rack server, 2023 | 2 | 16 | On | 768 | 21 | 38 | MCA-CL1 |
| MCA-ESX02 | McAllen | 2U rack server, 2023 | 2 | 16 | On | 768 | 19 | 34 | MCA-CL1 |
| MCA-ESX03 | McAllen | 2U rack server, 2023 | 2 | 16 | On | 768 | 17 | 33 | MCA-CL1 |
| DAL-ESX01 | Dallas | 2U rack server, 2023 | 2 | 16 | On | 768 | 3 | 9 | DAL-CL1 |
| DAL-ESX02 | Dallas | 2U rack server, 2023 | 2 | 16 | On | 768 | 3 | 8 | DAL-CL1 |
| MCA-CL1: high availability on, one-host-failure admission control. Failover of one host tested 2025-06-22. |   |   |   |   |   |   |   |   |   |

**Sheet: Virtual machines**

| Virtual machines - extract 2 February 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| VM | Site | Role | vCPU | Virtual sockets | Cores per socket | RAM GB | Disk GB | Operating system | Domain | Note |
| MCA-SQL01 | McAllen | Database server, WMS\_PROD | 16 | 16 | 1 | 256 | 2400 | Windows Server 2022 | ANZ | Converted from physical 2025-07-19/20. VM CPU and memory hot-add off. |
| MCA-APP01 | McAllen | Order application / API node 1 | 8 | 8 | 1 | 32 | 200 | Windows Server 2022 | ANZ |   |
| MCA-APP02 | McAllen | Order application / API node 2 | 8 | 8 | 1 | 32 | 200 | Windows Server 2022 | ANZ |   |
| MCA-APP03 | McAllen | Order application / API node 3 | 8 | 8 | 1 | 32 | 200 | Windows Server 2022 | ANZ |   |
| MCA-LB01 | McAllen | Load balancer (active) | 2 | 2 | 1 | 8 | 40 | Appliance | - |   |
| MCA-LB02 | McAllen | Load balancer (standby) | 2 | 2 | 1 | 8 | 40 | Appliance | - |   |
| MCA-EDI01 | McAllen | EDI gateway: AS2 and translator | 4 | 4 | 1 | 16 | 300 | Windows Server 2022 | ANZ | Translator licensed for 1 processing engine |
| MCA-RF01 | McAllen | Handheld terminal services | 4 | 4 | 1 | 24 | 120 | Windows Server 2019 | ANZ |   |
| MCA-RF02 | McAllen | Handheld terminal services | 4 | 4 | 1 | 24 | 120 | Windows Server 2019 | ANZ |   |
| MCA-LBL01 | McAllen | Label and document printing | 4 | 4 | 1 | 16 | 250 | Windows Server 2019 | ANZ |   |
| MCA-DC01 | McAllen | Domain controller, DNS, all FSMO roles | 2 | 2 | 1 | 12 | 140 | Windows Server 2022 | ANZ |   |
| MCA-DC02 | McAllen | Domain controller, DNS | 2 | 2 | 1 | 12 | 140 | Windows Server 2022 | ANZ |   |
| MCA-FS01 | McAllen | File shares | 4 | 4 | 1 | 16 | 4200 | Windows Server 2022 | ANZ |   |
| MCA-BKP01 | McAllen | Backup server and repository | 8 | 8 | 1 | 32 | 48000 | Windows Server 2022 | ANZ | Repository volume local to server |
| MCA-MON01 | McAllen | Monitoring | 4 | 1 | 4 | 16 | 400 | Linux | - |   |
| MCA-TEMP01 | McAllen | Cold-room temperature historian | 4 | 4 | 1 | 32 | 900 | Windows Server 2019 | ANZ |   |
| MCA-YMS01 | McAllen | Yard and dock scheduling | 4 | 4 | 1 | 16 | 180 | Windows Server 2019 | ANZ |   |
| MCA-RPT01 | McAllen | Reporting server | 4 | 4 | 1 | 32 | 600 | Windows Server 2022 | ANZ |   |
| MCA-FIN01 | McAllen | Finance application | 4 | 4 | 1 | 32 | 350 | Windows Server 2019 | ANZ |   |
| MCA-SQL02 | McAllen | Database server, finance and HR | 4 | 4 | 1 | 48 | 700 | Windows Server 2022 | ANZ |   |
| MCA-PRX01 | McAllen | Outbound proxy | 2 | 1 | 2 | 8 | 60 | Linux | - |   |
| MCA-TST01 | McAllen | Test: application | 4 | 4 | 1 | 16 | 200 | Windows Server 2022 | ANZ |   |
| MCA-TST02 | McAllen | Test: database | 4 | 4 | 1 | 32 | 900 | Windows Server 2022 | ANZ |   |
| DAL-SQL01 | Dallas | Standby database server (powered off until failover) | 16 | 16 | 1 | 256 | 2400 | Windows Server 2022 | ANZ | Boots from replicated volumes |
| DAL-APP01 | Dallas | Standby application / API node | 8 | 8 | 1 | 32 | 200 | Windows Server 2022 | ANZ |   |
| DAL-APP02 | Dallas | Standby application / API node | 8 | 8 | 1 | 32 | 200 | Windows Server 2022 | ANZ |   |
| DAL-EDI01 | Dallas | Standby EDI gateway | 4 | 4 | 1 | 16 | 300 | Windows Server 2022 | ANZ |   |
| DAL-LB01 | Dallas | Load balancer | 2 | 2 | 1 | 8 | 40 | Appliance | - |   |
| DAL-BKP01 | Dallas | Backup copy repository | 8 | 8 | 1 | 32 | 48000 | Windows Server 2022 | ANZ |   |

**Sheet: SQL instance**

| MCA-SQL01 - instance properties and settings, 2 February 2026 |   |
|---|---|
| Property | Value |
| Product | Microsoft SQL Server 2019 |
| Edition | Standard Edition: Core-based Licensing (64-bit) |
| ProductVersion | 15.0.4415.2 |
| Database | WMS\_PROD, 1,960 GB allocated; FULL recovery model; compatibility level 150 |
| max server memory (MB) | 241664 |
| max degree of parallelism | 4 |
| cost threshold for parallelism | 50 |
| affinity mask / affinity64 mask | 0 / 0 (default) |
| Resource Governor | Not in use |
| tempdb | 8 data files, volume T: (not replicated) |
| Read committed snapshot | On |
| Service account | ANZ\\gmsa\_sql01\$ (group managed service account) |
| Authentication | Windows authentication only |
| Last instance restart | 2025-12-09 03:52 |

**Sheet: SQL Agent jobs**

| MCA-SQL01 - SQL Agent job list |   |   |   |   |
|---|---|---|---|---|
| Job | Schedule | Usual duration | Owner | Description |
| WMS\_IndexOptimize\_Nightly | Daily 00:30 | 22 min | ANZ\\svc\_sqlagent | Rebuilds all nonclustered indexes in WMS\_PROD, 4 threads. Set up at go-live. |
| WMS\_UpdateStats | Daily 01:30 | 12 min | ANZ\\svc\_sqlagent | Statistics, sampled |
| WMS\_LogSpace\_Housekeeping | Daily 02:40 | under 1 min | ANZ\\svc\_sqlagent | Keeps the log file from growing. Added by the conversion project, July 2025. |
| WMS\_CheckDB | Sunday 04:30 | 96 min | ANZ\\svc\_sqlagent | Integrity check |
| WMS\_ArchiveOrders | Daily 22:45 | 35 min | ANZ\\svc\_sqlagent | Moves orders closed more than 400 days |
| WMS\_InterfacePurge | Daily 03:15 | 4 min | ANZ\\svc\_sqlagent | Clears interface staging tables |
| syspolicy\_purge\_history | Daily 02:00 | under 1 min | sa | Default |
| All jobs reported success on every run in January 2026. Database backups are run by the backup server, not by SQL Agent. |   |   |   |   |

**Sheet: Storage and replication**

| Storage arrays and replication settings |   |   |
|---|---|---|
| Item | McAllen array (MCA-SAN01) | Dallas array (DAL-SAN01) |
| Type | Hybrid flash, dual controller, 2022 | Hybrid flash, dual controller, 2022 |
| Rated performance (70/30, 16 KB) | 62,000 IOPS | 62,000 IOPS |
| Used / usable | 31 TB / 58 TB | 28 TB / 58 TB |
| Maintenance contract | To 30 November 2027 | To 30 November 2027 |
| Replication mode | Asynchronous, snapshot based | Target |
| Replication group | RG-WMS-PROD: volumes D:, L: and system volumes of MCA-SQL01, MCA-APP01-03, MCA-EDI01 | - |
| Schedule | Every 15 minutes (permitted range 5 to 60). A cycle is skipped while the previous transfer is active. | - |
| Snapshots kept | 2 | 2 |
| Transport | TCP over CKT-B; 1 session per replication group (fixed) | - |
| TCP window | 256 KB (permitted 64 KB to 8 MB) | 256 KB (permitted 64 KB to 8 MB) |
| Change control | Schedule and window changes need no outage; raise as a production change | Same |

**Sheet: Backup**

| Backup jobs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job | Source | Target | Schedule | Retention | Last result | Note |
| BK-SQL-FULL | WMS\_PROD | MCA-BKP01 | Saturday 21:30 | 5 weeks | Success |   |
| BK-SQL-DIFF | WMS\_PROD | MCA-BKP01 | Sunday to Friday 21:30 | 3 weeks | Success |   |
| BK-SQL-LOG | WMS\_PROD | MCA-BKP01 | Every 15 minutes | 3 weeks | Success | 100% success in January 2026 |
| BK-VM-DAILY | All McAllen virtual machines except MCA-SQL01 | MCA-BKP01 | Daily 19:00 | 30 days | Success |   |
| BK-COPY-DAL | MCA-BKP01 repository | DAL-BKP01 | Continuous | 30 days | Success | Copies over CKT-B |
| BK-RESTORE-TEST | WMS\_PROD latest Saturday full, to MCA-TST02 | - | First Monday of month | - | Success | 5 January 2026: database online, row counts agreed |
| Backup service account ANZ\\svc\_backup is a member of Domain Admins and local administrator on MCA-BKP01 and DAL-BKP01. Repositories are standard NTFS/ReFS volumes. |   |   |   |   |   |   |

**Sheet: Network devices**

| Network devices and circuits |   |   |   |   |
|---|---|---|---|---|
| Item | Site | Description | In service | Note |
| MCA-FW01 | McAllen | Edge firewall, single unit | 2021 | Vendor support to December 2027. No standby unit. |
| MCA-CSW01/02 | McAllen | Core switches, stacked pair | 2023 |   |
| DAL-FW01 | Dallas | Edge firewall, single unit | 2022 |   |
| CKT-A | McAllen | Internet, 1 Gbps, Valley Lightwave | 2020 | Carries the order service. Term to June 2027. |
| CKT-B | McAllen-Dallas | Private Ethernet, 1 Gbps, Tejas Metro Ethernet | 2022 | Carries replication and backup copies. Order service traffic moves here and out through Dallas if CKT-A fails. Term to August 2027. |
| CKT-D | Dallas | Internet, 1 Gbps, colocation provider | 2022 |   |

**Sheet: Licenses**

| Server software licenses held |   |   |   |
|---|---|---|---|
| Product | Quantity | Assigned to | Note |
| SQL Server 2019 Standard, core | 16 | MCA-SQL01 | With Software Assurance; covers the passive Dallas standby |
| SQL Server 2022 Standard, core | 4 | MCA-SQL02 | With Software Assurance |
| Windows Server Datacenter | 160 cores | All five hosts | Covers guests on these hosts |
| EDI translator, processing engine | 1 | MCA-EDI01 | Standby copy permitted in Dallas while primary is down |

## 04\_KPI\_Report\_and\_Incident\_Register.xlsx

[Open the file](inputs/04_KPI_Report_and_Incident_Register.xlsx) · Excel workbook, 10 KB

**Sheet: KPI summary**

| Order platform - monthly KPI summary as reported to clients |   |   |   |   |   |
|---|---|---|---|---|---|
| Month | Availability % | API response P95 (s) | EDI acknowledgements in 15 min % | Replication jobs successful % | Backup jobs successful % |
| August 2025 | 99.78 | 0.71 | 100 | 100 | 100 |
| September 2025 | 99.9 | 0.74 | 100 | 100 | 100 |
| October 2025 | 99.95 | 0.98 | 100 | 100 | 99.9 |
| November 2025 | 100 | 1.42 | 100 | 100 | 100 |
| December 2025 | 99.74 | 1.63 | 100 | 100 | 100 |
| January 2026 | 100 | 1.88 | 100 | 100 | 100 |
| Availability: ICMP reply from the public address of the portal, polled every 60 seconds; planned maintenance excluded. |   |   |   |   |   |
| API response P95: mean of the hourly 95th percentiles, all hours of the month. |   |   |   |   |   |
| Replication and backup: completed jobs as a share of jobs started. |   |   |   |   |   |
| Prepared by A. Vargas, Service Desk Manager |   |   |   |   |   |

**Sheet: Incident register**

| Incident register, 1 August 2025 to 31 January 2026 (all times Central) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ref | Severity | Service impact start | Service restored | Synthetic order transaction | Category | Maintenance notice | Notes |
| INC-25081 | 3 | 2025-08-05 09:12 | 2025-08-05 10:40 | OK | Printing |   | Label queue stopped at Dock 4. Print spooler restarted on MCA-LBL01. |
| INC-25094 | 1 | 2025-08-14 13:07 | 2025-08-14 14:43 | FAILED | Network - carrier |   | CKT-A and CKT-B both lost at 13:07. Portal, API and AS2 unreachable from outside. Contractor for city drainage work pulled up conduit at 23rd St and Nolana. Valley Lightwave spliced and restored; CKT-B came back the same minute. Declined to fail over to Dallas: ETA from carrier was under two hours. |
| INC-25103 | 4 | 2025-08-24 | 2025-08-24 02:10 | FAILED | Planned maintenance | Notice sent 2025-08-12 | Windows updates, application nodes and MCA-SQL01. |
| INC-25111 | 3 | 2025-08-28 16:20 | 2025-08-28 17:05 | OK | Handhelds |   | Wireless access point failed in Cooler 7. Replaced from stock. |
| INC-25118 | 1 | 2025-09-09 10:26 | 2025-09-09 11:05 | FAILED | Network - firewall |   | MCA-FW01 stopped passing traffic. Management session hung; power cycled after vendor support asked for diagnostics. Memory leak in this release, fixed in the version applied 2025-10-12. |
| INC-25126 | 2 | 2025-09-22 15:41 | 2025-09-22 15:44 | FAILED | Network - carrier |   | CKT-A lost, optic failure at Valley Lightwave point of presence. Traffic moved to CKT-B in three minutes. CKT-A returned 19:20; moved back outside hours with no interruption. |
| INC-25133 | 3 | 2025-09-30 07:15 | 2025-09-30 08:30 | OK | Partner - other client |   | LCG reported AS2 certificate mismatch at their end. No fault found here. |
| INC-25140 | 4 | 2025-10-12 | 2025-10-12 04:22 | FAILED | Planned maintenance | Notice sent 2025-10-01 | Firewall software upgrade, then core switch firmware. Second switch took longer than planned to rejoin the stack. |
| INC-25144 | 4 | 2025-10-18 09:00 | 2025-10-18 12:05 | OK | DR test |   | Annual Dallas recovery test. Isolated copy. No effect on production. |
| INC-25151 | 2 | 2025-10-28 14:18 | 2025-10-28 14:37 | FAILED | Storage latency (suspected) |   | Order transactions timing out. MCA-SQL01 CPU 26%, so not CPU. Cleared by itself. First time seen. |
| INC-25158 | 3 | 2025-11-05 11:00 | 2025-11-05 12:15 | OK | Application |   | BVM users saw old stock count on portal page. Cache cleared. |
| INC-25163 | 1 | 2025-11-12 | 2025-11-12 00:41 | FAILED | Certificate |   | Public TLS certificate for api and as2 expired at midnight. Renewal reminder went to a former employee. New certificate installed 00:41. |
| INC-25166 | 4 | 2025-11-16 00:15 | 2025-11-16 02:20 | FAILED | Planned maintenance | Notice sent 2025-11-05 | Monthly Windows updates. |
| INC-25171 | 2 | 2025-11-19 14:22 | 2025-11-19 14:49 | FAILED | Storage latency (suspected) |   | Same pattern as INC-25151. Application pools recycled, no improvement. CPU 26%. |
| INC-25175 | 2 | 2025-11-24 14:05 | 2025-11-24 14:39 | FAILED | Storage latency (suspected) |   | Pre-Thanksgiving volume. API timeouts, handhelds slow. Array shows 2 to 3 ms. Opened case with storage vendor. |
| INC-25176 | 2 | 2025-11-25 14:05 | 2025-11-25 14:28 | FAILED | Storage latency (suspected) |   | API timeouts at order drop. |
| INC-25177 | 2 | 2025-11-25 14:16 | 2025-11-25 14:33 | FAILED | Application |   | Opened separately by service desk: portal login and order entry failing. Same time as INC-25176. |
| INC-25182 | 1 | 2025-12-04 10:12 | 2025-12-04 12:10 | FAILED | Network - carrier |   | CKT-A down 10:12. CKT-B down 10:12. Separate tickets with both carriers. Boring crew for gas line, Nolana east of 23rd. Both restored 12:10 when Valley Lightwave finished the splice. Discussed declaring for Dallas at 11:05; decided to wait. |
| INC-25185 | 1 | 2025-12-09 03:47 | 2025-12-09 03:58 | FAILED | Server hardware |   | MCA-ESX02 memory fault. MCA-SQL01 restarted on MCA-ESX03 by high availability. DIMM replaced. |
| INC-25189 | 2 | 2025-12-16 14:10 | 2025-12-16 14:41 | FAILED | Storage latency (suspected) |   | API timeouts. Storage vendor on call, nothing seen at array. CPU 26%. |
| INC-25190 | 2 | 2025-12-17 14:25 | 2025-12-17 14:49 | FAILED | Storage latency (suspected) |   | As INC-25189. |
| INC-25194 | 2 | 2025-12-22 13:58 | 2025-12-22 14:34 | FAILED | Storage latency (suspected) |   | As INC-25189. Holiday orders. |
| INC-25197 | 3 | 2025-12-29 08:40 | 2025-12-29 09:30 | OK | Printing |   | Labels misaligned after ribbon change. |
| INC-26004 | 2 | 2026-01-06 14:11 | 2026-01-06 14:38 | FAILED | Storage latency (suspected) |   | API timeouts at afternoon order drop. CPU 26%. |
| INC-26009 | 2 | 2026-01-13 14:24 | 2026-01-13 14:46 | FAILED | Storage latency (suspected) |   | API timeouts. |
| INC-26011 | 2 | 2026-01-14 14:07 | 2026-01-14 14:41 | FAILED | Storage latency (suspected) |   | API timeouts. Heavy order drop from BVM for weekend promotion. |
| INC-26013 | 3 | 2026-01-15 13:20 | 2026-01-15 15:05 | OK | Performance |   | Portal pages slow, four to six seconds. Orders going through. |
| INC-26015 | 4 | 2026-01-18 00:10 | 2026-01-18 01:20 | FAILED | Planned maintenance | Notice sent 2026-01-15 | Out-of-band update to application nodes. |
| INC-26018 | 2 | 2026-01-21 15:02 | 2026-01-21 15:20 | FAILED | Storage latency (suspected) |   | API timeouts. |
| INC-26021 | 4 | 2026-01-25 | 2026-01-25 02:35 | FAILED | Planned maintenance | Notice sent 2026-01-14 | Monthly Windows updates. |
| INC-26023 | 2 | 2026-01-28 14:16 | 2026-01-28 14:47 | FAILED | Storage latency (suspected) |   | API timeouts. Max server memory raised to 236 GB on 2026-01-22 made no difference. |
| INC-26025 | 2 | 2026-01-29 14:33 | 2026-01-29 14:58 | FAILED | Storage latency (suspected) |   | API timeouts. Storage vendor recommends all-flash. |

## 05\_API\_Response\_Histogram\_2026-01.csv

[Open the file](inputs/05_API_Response_Histogram_2026-01.csv) · CSV table, 46 KB

| date | hour\_ct | calls\_total | calls\_bvm | calls\_other\_clients | le\_0\_25s | gt\_0\_25\_le\_0\_5s | gt\_0\_5\_le\_1s | gt\_1\_le\_2s | gt\_2\_le\_4s | gt\_4\_le\_8s | gt\_8\_le\_16s | gt\_16\_le\_30s | timeout\_or\_5xx |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-01 | 0 | 2057 | 1086 | 971 | 832 | 716 | 412 | 84 | 10 | 2 | 0 | 0 | 1 |
| 2026-01-01 | 1 | 1759 | 922 | 837 | 726 | 624 | 344 | 55 | 8 | 0 | 0 | 0 | 2 |
| 2026-01-01 | 2 | 1625 | 834 | 791 | 629 | 594 | 323 | 73 | 6 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 3 | 1939 | 994 | 945 | 770 | 708 | 381 | 74 | 6 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 4 | 3424 | 1750 | 1674 | 1354 | 1239 | 670 | 149 | 11 | 1 | 0 | 0 | 0 |
| 2026-01-01 | 5 | 6414 | 3989 | 2425 | 2515 | 2394 | 1201 | 281 | 22 | 0 | 0 | 0 | 1 |
| 2026-01-01 | 6 | 9753 | 5948 | 3805 | 3953 | 3477 | 1831 | 437 | 49 | 2 | 0 | 0 | 4 |
| 2026-01-01 | 7 | 12368 | 7724 | 4644 | 4942 | 4423 | 2399 | 544 | 50 | 2 | 0 | 0 | 8 |
| 2026-01-01 | 8 | 14802 | 9264 | 5538 | 5835 | 5309 | 2961 | 635 | 52 | 1 | 0 | 0 | 9 |
| 2026-01-01 | 9 | 16531 | 10176 | 6355 | 6596 | 6020 | 3178 | 666 | 62 | 5 | 0 | 0 | 4 |
| 2026-01-01 | 10 | 17530 | 10846 | 6684 | 6923 | 6459 | 3295 | 774 | 66 | 5 | 0 | 0 | 8 |
| 2026-01-01 | 11 | 17072 | 10698 | 6374 | 6724 | 6153 | 3355 | 748 | 80 | 4 | 0 | 0 | 8 |
| 2026-01-01 | 12 | 16512 | 10236 | 6276 | 6565 | 5973 | 3184 | 712 | 70 | 1 | 0 | 0 | 7 |
| 2026-01-01 | 13 | 17565 | 10948 | 6617 | 6981 | 6281 | 3435 | 780 | 73 | 2 | 0 | 0 | 13 |
| 2026-01-01 | 14 | 20292 | 12849 | 7443 | 7905 | 7390 | 3991 | 913 | 79 | 7 | 0 | 0 | 7 |
| 2026-01-01 | 15 | 19887 | 12246 | 7641 | 7761 | 7331 | 3860 | 848 | 76 | 5 | 0 | 0 | 6 |
| 2026-01-01 | 16 | 17806 | 11176 | 6630 | 6973 | 6460 | 3471 | 799 | 91 | 1 | 0 | 0 | 11 |
| 2026-01-01 | 17 | 16093 | 9879 | 6214 | 6408 | 5758 | 3149 | 699 | 70 | 2 | 0 | 0 | 7 |
| 2026-01-01 | 18 | 14230 | 8604 | 5626 | 5634 | 5120 | 2791 | 630 | 50 | 1 | 0 | 0 | 4 |
| 2026-01-01 | 19 | 12024 | 7490 | 4534 | 4715 | 4366 | 2399 | 499 | 44 | 1 | 0 | 0 | 0 |
| 2026-01-01 | 20 | 9257 | 5810 | 3447 | 3683 | 3331 | 1795 | 412 | 34 | 1 | 0 | 0 | 1 |
| 2026-01-01 | 21 | 6257 | 3187 | 3070 | 2516 | 2243 | 1212 | 253 | 31 | 0 | 0 | 0 | 2 |
| 2026-01-01 | 22 | 4034 | 2118 | 1916 | 1589 | 1464 | 788 | 175 | 16 | 1 | 0 | 0 | 1 |
| 2026-01-01 | 23 | 2801 | 1412 | 1389 | 1146 | 982 | 527 | 132 | 13 | 0 | 0 | 0 | 1 |
| 2026-01-02 | 0 | 5836 | 2969 | 2867 | 2325 | 2098 | 1132 | 253 | 26 | 1 | 0 | 0 | 1 |
| 2026-01-02 | 1 | 5161 | 2654 | 2507 | 2086 | 1862 | 962 | 228 | 18 | 1 | 0 | 0 | 4 |
| 2026-01-02 | 2 | 4664 | 2417 | 2247 | 1813 | 1731 | 883 | 219 | 16 | 1 | 0 | 0 | 1 |
| 2026-01-02 | 3 | 5728 | 2919 | 2809 | 2319 | 2033 | 1119 | 232 | 22 | 1 | 0 | 0 | 2 |
| 2026-01-02 | 4 | 9304 | 4874 | 4430 | 3645 | 3388 | 1777 | 448 | 40 | 0 | 1 | 0 | 5 |
| 2026-01-02 | 5 | 17856 | 11127 | 6729 | 6947 | 6500 | 3505 | 809 | 84 | 1 | 0 | 0 | 10 |
| 2026-01-02 | 6 | 27756 | 17096 | 10660 | 10515 | 10089 | 5695 | 1300 | 137 | 7 | 0 | 0 | 13 |
| 2026-01-02 | 7 | 34501 | 21278 | 13223 | 12300 | 12794 | 7376 | 1858 | 148 | 9 | 0 | 0 | 16 |
| 2026-01-02 | 8 | 41780 | 26068 | 15712 | 12901 | 15521 | 10225 | 2770 | 322 | 24 | 0 | 0 | 17 |
| 2026-01-02 | 9 | 46276 | 28413 | 17863 | 12291 | 16985 | 12515 | 3913 | 526 | 29 | 0 | 0 | 17 |
| 2026-01-02 | 10 | 48588 | 30350 | 18238 | 11520 | 17572 | 13999 | 4761 | 665 | 41 | 0 | 0 | 30 |
| 2026-01-02 | 11 | 47604 | 29736 | 17868 | 11566 | 17171 | 13492 | 4656 | 668 | 34 | 2 | 0 | 15 |
| 2026-01-02 | 12 | 47011 | 28997 | 18014 | 11983 | 17035 | 13154 | 4188 | 597 | 36 | 0 | 0 | 18 |
| 2026-01-02 | 13 | 51170 | 31929 | 19241 | 9525 | 16893 | 16175 | 7029 | 1399 | 125 | 6 | 0 | 18 |
| 2026-01-02 | 14 | 55132 | 34776 | 20356 | 5580 | 13871 | 18832 | 12155 | 3956 | 601 | 48 | 1 | 88 |
| 2026-01-02 | 15 | 55949 | 34474 | 21475 | 4975 | 13771 | 19977 | 12938 | 3738 | 500 | 32 | 0 | 18 |
| 2026-01-02 | 16 | 50558 | 31587 | 18971 | 9899 | 16854 | 15883 | 6600 | 1216 | 90 | 2 | 0 | 14 |
| 2026-01-02 | 17 | 44265 | 27555 | 16710 | 12816 | 16327 | 11377 | 3265 | 435 | 23 | 0 | 0 | 22 |
| 2026-01-02 | 18 | 39225 | 24117 | 15108 | 13116 | 14667 | 8837 | 2323 | 262 | 10 | 0 | 0 | 10 |
| 2026-01-02 | 19 | 34425 | 21679 | 12746 | 12381 | 12434 | 7518 | 1902 | 169 | 5 | 0 | 0 | 16 |
| 2026-01-02 | 20 | 25408 | 15622 | 9786 | 9702 | 9165 | 5175 | 1231 | 123 | 5 | 0 | 0 | 7 |
| 2026-01-02 | 21 | 16802 | 8740 | 8062 | 6603 | 6211 | 3175 | 715 | 86 | 1 | 0 | 0 | 11 |
| 2026-01-02 | 22 | 11467 | 6050 | 5417 | 4647 | 4089 | 2183 | 490 | 53 | 0 | 0 | 0 | 5 |
| 2026-01-02 | 23 | 8149 | 4217 | 3932 | 3274 | 2991 | 1487 | 348 | 43 | 1 | 0 | 0 | 5 |
| 2026-01-03 | 0 | 3559 | 1869 | 1690 | 1425 | 1230 | 706 | 183 | 14 | 0 | 0 | 0 | 1 |
| 2026-01-03 | 1 | 3020 | 1572 | 1448 | 1215 | 1124 | 548 | 116 | 15 | 0 | 0 | 0 | 2 |
| 2026-01-03 | 2 | 2802 | 1460 | 1342 | 1118 | 995 | 567 | 112 | 10 | 0 | 0 | 0 | 0 |
| 2026-01-03 | 3 | 3361 | 1715 | 1646 | 1318 | 1232 | 664 | 130 | 14 | 1 | 0 | 0 | 2 |
| 2026-01-03 | 4 | 5697 | 2948 | 2749 | 2308 | 2078 | 1064 | 218 | 25 | 1 | 0 | 0 | 3 |
| 2026-01-03 | 5 | 10445 | 6495 | 3950 | 4161 | 3713 | 2079 | 437 | 48 | 3 | 0 | 0 | 4 |
| 2026-01-03 | 6 | 16681 | 10362 | 6319 | 6560 | 6091 | 3171 | 789 | 64 | 3 | 1 | 0 | 2 |
| 2026-01-03 | 7 | 21001 | 13239 | 7762 | 8269 | 7538 | 4126 | 968 | 86 | 3 | 0 | 0 | 11 |
| 2026-01-03 | 8 | 23782 | 14922 | 8860 | 9279 | 8566 | 4694 | 1132 | 99 | 4 | 0 | 0 | 8 |
| 2026-01-03 | 9 | 26938 | 16656 | 10282 | 10431 | 9768 | 5346 | 1249 | 130 | 6 | 0 | 0 | 8 |
| 2026-01-03 | 10 | 28375 | 17401 | 10974 | 10713 | 10240 | 5858 | 1405 | 144 | 5 | 0 | 0 | 10 |

… (685 more rows in the original file)

## 06\_MCA-SQL01\_Performance\_2026-01.csv

[Open the file](inputs/06_MCA-SQL01_Performance_2026-01.csv) · CSV table, 422 KB

| sample\_start\_ct | cpu\_total\_pct | cpu00\_pct | cpu01\_pct | cpu02\_pct | cpu03\_pct | cpu04\_pct | cpu05\_pct | cpu06\_pct | cpu07\_pct | cpu08\_pct | cpu09\_pct | cpu10\_pct | cpu11\_pct | cpu12\_pct | cpu13\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-01 00:00 | 3.8 | 11.0 | 10.4 | 10.7 | 11.0 | 1.8 | 1.6 | 1.5 | 1.6 | 1.4 | 1.1 | 1.2 | 0.7 | 1.7 | 2.1 |
| 2026-01-01 00:15 | 3.7 | 10.4 | 10.4 | 10.7 | 10.6 | 1.3 | 1.5 | 0.5 | 1.4 | 2.1 | 2.2 | 1.6 | 1.4 | 1.5 | 1.0 |
| 2026-01-01 00:30 | 11.2 | 41.7 | 38.8 | 39.3 | 38.4 | 1.1 | 2.1 | 2.1 | 1.5 | 1.9 | 1.8 | 2.8 | 1.4 | 1.4 | 1.4 |
| 2026-01-01 00:45 | 11.0 | 38.7 | 39.3 | 38.3 | 40.7 | 1.0 | 0.7 | 1.5 | 1.4 | 1.4 | 1.5 | 1.7 | 2.0 | 2.1 | 1.6 |
| 2026-01-01 01:00 | 3.9 | 10.4 | 10.7 | 10.4 | 9.9 | 1.6 | 1.3 | 1.2 | 1.8 | 1.8 | 2.4 | 1.6 | 2.0 | 1.3 | 2.4 |
| 2026-01-01 01:15 | 3.7 | 10.3 | 10.1 | 10.5 | 10.0 | 1.4 | 1.0 | 1.2 | 1.5 | 1.3 | 1.1 | 2.0 | 1.9 | 1.6 | 1.9 |
| 2026-01-01 01:30 | 3.7 | 9.8 | 9.8 | 10.7 | 10.1 | 1.7 | 0.4 | 2.2 | 2.2 | 1.8 | 1.2 | 1.3 | 1.4 | 1.2 | 1.6 |
| 2026-01-01 01:45 | 3.7 | 9.7 | 10.3 | 9.8 | 10.4 | 1.8 | 1.4 | 1.9 | 1.1 | 2.4 | 1.9 | 0.8 | 0.9 | 1.9 | 1.5 |
| 2026-01-01 02:00 | 3.5 | 10.2 | 10.1 | 10.0 | 9.6 | 1.5 | 1.8 | 1.6 | 1.8 | 1.5 | 1.0 | 2.2 | 0.7 | 1.5 | 0.3 |
| 2026-01-01 02:15 | 3.7 | 9.9 | 9.8 | 9.7 | 10.2 | 1.1 | 1.5 | 1.8 | 1.5 | 1.7 | 2.6 | 1.0 | 1.5 | 2.0 | 1.6 |
| 2026-01-01 02:30 | 3.9 | 10.1 | 9.9 | 9.8 | 9.8 | 1.8 | 1.5 | 2.3 | 1.5 | 2.6 | 2.0 | 2.2 | 1.9 | 1.2 | 1.9 |
| 2026-01-01 02:45 | 3.7 | 10.3 | 10.2 | 9.6 | 10.1 | 1.8 | 1.3 | 2.0 | 2.5 | 1.5 | 2.0 | 1.4 | 0.9 | 1.3 | 1.9 |
| 2026-01-01 03:00 | 4.0 | 10.4 | 10.2 | 9.9 | 10.3 | 2.0 | 1.3 | 2.2 | 1.8 | 1.9 | 1.1 | 2.1 | 2.1 | 2.1 | 1.1 |
| 2026-01-01 03:15 | 3.7 | 10.5 | 10.4 | 10.1 | 10.2 | 1.9 | 1.6 | 1.9 | 0.7 | 1.8 | 0.5 | 0.8 | 1.3 | 1.0 | 1.7 |
| 2026-01-01 03:30 | 3.8 | 10.3 | 10.1 | 10.3 | 10.6 | 1.6 | 1.4 | 1.8 | 1.0 | 1.3 | 1.2 | 1.6 | 1.8 | 1.6 | 1.0 |
| 2026-01-01 03:45 | 3.8 | 10.2 | 11.7 | 11.2 | 10.9 | 1.5 | 1.6 | 0.7 | 1.2 | 2.0 | 1.3 | 1.9 | 1.2 | 1.3 | 1.9 |
| 2026-01-01 04:00 | 4.1 | 11.5 | 12.0 | 11.3 | 11.9 | 1.8 | 2.0 | 2.1 | 0.5 | 1.3 | 1.3 | 2.2 | 1.4 | 2.4 | 1.7 |
| 2026-01-01 04:15 | 4.3 | 11.7 | 12.0 | 12.4 | 12.3 | 1.8 | 1.3 | 1.5 | 2.5 | 1.4 | 1.9 | 2.1 | 1.3 | 2.1 | 2.0 |
| 2026-01-01 04:30 | 4.4 | 12.9 | 12.4 | 12.5 | 12.8 | 2.0 | 1.5 | 1.6 | 0.5 | 1.8 | 1.3 | 1.6 | 1.3 | 1.8 | 1.7 |
| 2026-01-01 04:45 | 4.8 | 14.9 | 14.1 | 13.7 | 13.7 | 1.2 | 2.3 | 1.3 | 2.0 | 1.8 | 1.3 | 1.7 | 1.8 | 1.5 | 1.8 |
| 2026-01-01 05:00 | 5.1 | 14.9 | 14.9 | 15.7 | 14.7 | 1.9 | 1.7 | 3.2 | 1.9 | 2.5 | 1.3 | 2.8 | 1.2 | 1.6 | 1.4 |
| 2026-01-01 05:15 | 5.4 | 16.8 | 15.8 | 16.5 | 17.2 | 1.7 | 1.6 | 1.8 | 1.5 | 1.6 | 1.9 | 1.1 | 1.3 | 1.9 | 2.3 |
| 2026-01-01 05:30 | 5.6 | 17.5 | 18.2 | 17.1 | 17.2 | 2.1 | 1.2 | 1.8 | 2.5 | 0.9 | 1.0 | 1.6 | 2.0 | 1.7 | 2.0 |
| 2026-01-01 05:45 | 6.0 | 18.0 | 20.1 | 18.5 | 19.4 | 0.9 | 1.4 | 1.7 | 1.5 | 2.4 | 1.6 | 1.0 | 2.3 | 1.8 | 1.3 |
| 2026-01-01 06:00 | 6.4 | 21.3 | 20.2 | 20.8 | 20.3 | 2.6 | 0.9 | 1.5 | 2.3 | 1.9 | 1.1 | 1.5 | 0.8 | 1.8 | 2.3 |
| 2026-01-01 06:15 | 6.6 | 21.3 | 20.5 | 22.5 | 22.4 | 1.6 | 2.5 | 0.9 | 1.3 | 1.0 | 1.4 | 1.7 | 1.4 | 1.9 | 1.0 |
| 2026-01-01 06:30 | 6.8 | 22.4 | 22.4 | 22.7 | 22.9 | 2.1 | 1.2 | 2.2 | 0.9 | 1.5 | 1.5 | 2.2 | 1.8 | 1.8 | 1.5 |
| 2026-01-01 06:45 | 7.3 | 24.1 | 23.9 | 24.2 | 23.4 | 2.7 | 1.1 | 1.5 | 2.3 | 1.6 | 2.3 | 1.2 | 1.1 | 2.0 | 1.1 |
| 2026-01-01 07:00 | 7.3 | 23.7 | 24.4 | 25.2 | 24.6 | 1.8 | 1.3 | 1.9 | 2.0 | 1.8 | 0.3 | 2.1 | 2.3 | 1.7 | 0.8 |
| 2026-01-01 07:15 | 7.7 | 25.1 | 25.7 | 26.2 | 26.5 | 2.0 | 1.2 | 2.1 | 2.0 | 2.2 | 1.6 | 1.9 | 0.7 | 1.9 | 1.1 |
| 2026-01-01 07:30 | 8.1 | 28.3 | 26.4 | 25.8 | 26.1 | 1.8 | 0.7 | 1.2 | 2.0 | 1.7 | 1.6 | 2.7 | 2.5 | 2.5 | 1.7 |
| 2026-01-01 07:45 | 7.9 | 26.3 | 27.9 | 27.7 | 25.4 | 1.0 | 1.6 | 0.7 | 1.6 | 1.9 | 2.1 | 1.3 | 2.1 | 2.3 | 1.3 |
| 2026-01-01 08:00 | 8.4 | 27.2 | 30.4 | 29.5 | 26.9 | 1.2 | 1.7 | 2.0 | 1.1 | 0.8 | 2.5 | 2.5 | 1.3 | 1.6 | 1.3 |
| 2026-01-01 08:15 | 8.4 | 28.1 | 28.1 | 31.3 | 28.1 | 1.8 | 2.9 | 1.8 | 1.9 | 1.6 | 1.3 | 1.8 | 2.0 | 1.0 | 1.1 |
| 2026-01-01 08:30 | 8.9 | 29.9 | 30.2 | 30.2 | 31.6 | 1.7 | 1.7 | 1.9 | 1.8 | 2.2 | 1.3 | 2.1 | 1.2 | 1.3 | 2.6 |
| 2026-01-01 08:45 | 9.0 | 29.8 | 30.5 | 30.0 | 31.1 | 2.1 | 2.4 | 1.4 | 2.5 | 1.4 | 1.6 | 1.8 | 2.2 | 1.7 | 2.4 |
| 2026-01-01 09:00 | 8.8 | 32.1 | 29.7 | 30.0 | 32.2 | 1.8 | 1.3 | 1.9 | 1.2 | 0.8 | 1.3 | 1.1 | 1.5 | 1.5 | 1.1 |
| 2026-01-01 09:15 | 9.0 | 29.6 | 33.8 | 32.1 | 29.5 | 1.3 | 2.0 | 1.2 | 1.4 | 2.8 | 1.9 | 1.1 | 1.5 | 1.7 | 1.6 |
| 2026-01-01 09:30 | 9.2 | 32.8 | 31.8 | 31.2 | 32.4 | 1.3 | 1.1 | 1.6 | 1.5 | 1.7 | 1.6 | 1.9 | 1.7 | 2.3 | 1.6 |
| 2026-01-01 09:45 | 9.8 | 34.0 | 33.2 | 33.1 | 33.1 | 1.5 | 2.1 | 2.4 | 1.6 | 2.5 | 1.9 | 2.1 | 1.2 | 2.3 | 2.6 |
| 2026-01-01 10:00 | 9.6 | 32.7 | 32.2 | 34.2 | 35.1 | 1.0 | 1.9 | 1.6 | 1.2 | 1.8 | 1.7 | 1.5 | 2.0 | 1.9 | 1.2 |
| 2026-01-01 10:15 | 9.4 | 32.4 | 32.9 | 32.0 | 33.8 | 0.8 | 1.7 | 1.2 | 1.4 | 1.7 | 1.1 | 1.9 | 2.4 | 1.3 | 1.5 |
| 2026-01-01 10:30 | 9.6 | 31.9 | 33.5 | 35.0 | 34.1 | 0.9 | 1.8 | 0.8 | 1.8 | 0.8 | 1.6 | 1.9 | 2.4 | 2.0 | 1.0 |
| 2026-01-01 10:45 | 9.5 | 32.3 | 34.0 | 32.4 | 34.9 | 1.7 | 1.5 | 1.7 | 1.4 | 1.9 | 0.9 | 1.9 | 2.6 | 1.4 | 1.1 |
| 2026-01-01 11:00 | 9.4 | 34.1 | 31.5 | 32.4 | 33.9 | 1.1 | 2.6 | 1.2 | 2.0 | 1.8 | 0.9 | 1.1 | 1.6 | 1.3 | 0.4 |
| 2026-01-01 11:15 | 9.6 | 33.2 | 33.2 | 34.9 | 34.4 | 1.8 | 1.4 | 2.4 | 1.0 | 1.9 | 0.6 | 1.6 | 1.4 | 1.0 | 1.1 |
| 2026-01-01 11:30 | 9.4 | 33.9 | 32.8 | 33.7 | 34.1 | 1.3 | 1.7 | 1.7 | 0.7 | 1.8 | 1.0 | 1.3 | 1.7 | 1.6 | 1.3 |
| 2026-01-01 11:45 | 9.3 | 33.3 | 30.2 | 30.9 | 33.2 | 1.5 | 1.5 | 1.6 | 1.6 | 2.9 | 1.2 | 1.8 | 1.3 | 1.4 | 1.8 |
| 2026-01-01 12:00 | 9.3 | 32.7 | 32.9 | 32.7 | 31.7 | 1.7 | 1.7 | 1.6 | 1.4 | 1.4 | 2.4 | 1.6 | 1.6 | 0.9 | 1.0 |
| 2026-01-01 12:15 | 9.1 | 31.4 | 31.5 | 32.3 | 30.4 | 1.1 | 2.6 | 1.1 | 1.3 | 2.0 | 1.6 | 0.4 | 1.9 | 2.1 | 2.2 |
| 2026-01-01 12:30 | 9.2 | 33.2 | 31.8 | 32.6 | 32.6 | 1.5 | 1.3 | 2.3 | 1.5 | 1.5 | 0.8 | 1.0 | 1.6 | 1.0 | 0.6 |
| 2026-01-01 12:45 | 8.9 | 31.1 | 31.6 | 31.9 | 33.7 | 0.9 | 1.1 | 0.4 | 1.3 | 1.3 | 1.1 | 1.6 | 1.9 | 1.0 | 1.4 |
| 2026-01-01 13:00 | 9.6 | 32.5 | 33.0 | 33.6 | 33.9 | 2.0 | 1.9 | 1.9 | 1.6 | 1.7 | 1.8 | 1.2 | 1.9 | 1.7 | 1.2 |
| 2026-01-01 13:15 | 9.7 | 33.7 | 34.5 | 34.5 | 35.0 | 1.9 | 1.4 | 1.3 | 0.7 | 1.2 | 1.4 | 1.5 | 2.6 | 1.6 | 1.0 |
| 2026-01-01 13:30 | 9.9 | 32.9 | 36.2 | 33.6 | 34.6 | 1.2 | 1.5 | 2.0 | 1.5 | 1.3 | 2.2 | 2.3 | 1.4 | 1.7 | 2.3 |
| 2026-01-01 13:45 | 9.6 | 33.7 | 34.6 | 33.5 | 33.2 | 2.0 | 1.7 | 2.2 | 0.5 | 2.0 | 0.8 | 1.7 | 1.7 | 1.1 | 2.6 |
| 2026-01-01 14:00 | 10.5 | 36.7 | 37.3 | 36.8 | 39.3 | 0.3 | 1.3 | 1.5 | 2.0 | 2.0 | 1.7 | 1.4 | 1.8 | 0.6 | 1.2 |
| 2026-01-01 14:15 | 10.2 | 36.4 | 35.9 | 38.2 | 37.7 | 0.3 | 1.6 | 1.8 | 1.6 | 0.9 | 2.0 | 1.8 | 1.3 | 1.1 | 1.1 |
| 2026-01-01 14:30 | 10.3 | 37.3 | 37.9 | 37.1 | 36.1 | 1.4 | 2.1 | 1.2 | 1.8 | 1.0 | 1.2 | 0.8 | 1.5 | 1.5 | 1.0 |

… (2,917 more rows and more columns in the original file)

## 07\_Replication\_Cycle\_Log\_2026-01.csv

[Open the file](inputs/07_Replication_Cycle_Log_2026-01.csv) · CSV table, 264 KB

| cycle\_id | replication\_group | snapshot\_at\_ct | transfer\_start\_ct | transfer\_end\_ct | changed\_gb | avg\_mbps | result |
|---|---|---|---|---|---|---|---|
| 418208 | RG-WMS-PROD | 2026-01-01 00:00:00 | 2026-01-01 00:00:07 | 2026-01-01 00:01:49 | 1.2 | 94.4 | Completed |
| 418209 | RG-WMS-PROD | 2026-01-01 00:15:00 | 2026-01-01 00:15:07 | 2026-01-01 00:16:32 | 1.0 | 94.2 | Completed |
| 418210 | RG-WMS-PROD | 2026-01-01 00:30:00 | 2026-01-01 00:30:05 | 2026-01-01 00:31:27 | 0.97 | 94.6 | Completed |
| 418211 | RG-WMS-PROD | 2026-01-01 00:45:00 | 2026-01-01 00:45:04 | 2026-01-01 03:27:41 | 115.37 | 94.6 | Completed |
| 418212 | RG-WMS-PROD | 2026-01-01 01:00:00 |   |   |   |   | Skipped - transfer active |
| 418213 | RG-WMS-PROD | 2026-01-01 01:15:00 |   |   |   |   | Skipped - transfer active |
| 418214 | RG-WMS-PROD | 2026-01-01 01:30:00 |   |   |   |   | Skipped - transfer active |
| 418215 | RG-WMS-PROD | 2026-01-01 01:45:00 |   |   |   |   | Skipped - transfer active |
| 418216 | RG-WMS-PROD | 2026-01-01 02:00:00 |   |   |   |   | Skipped - transfer active |
| 418217 | RG-WMS-PROD | 2026-01-01 02:15:00 |   |   |   |   | Skipped - transfer active |
| 418218 | RG-WMS-PROD | 2026-01-01 02:30:00 |   |   |   |   | Skipped - transfer active |
| 418219 | RG-WMS-PROD | 2026-01-01 02:45:00 |   |   |   |   | Skipped - transfer active |
| 418220 | RG-WMS-PROD | 2026-01-01 03:00:00 |   |   |   |   | Skipped - transfer active |
| 418221 | RG-WMS-PROD | 2026-01-01 03:15:00 |   |   |   |   | Skipped - transfer active |
| 418222 | RG-WMS-PROD | 2026-01-01 03:30:00 | 2026-01-01 03:30:06 | 2026-01-01 05:00:22 | 63.72 | 94.1 | Completed |
| 418223 | RG-WMS-PROD | 2026-01-01 03:45:00 |   |   |   |   | Skipped - transfer active |
| 418224 | RG-WMS-PROD | 2026-01-01 04:00:00 |   |   |   |   | Skipped - transfer active |
| 418225 | RG-WMS-PROD | 2026-01-01 04:15:00 |   |   |   |   | Skipped - transfer active |
| 418226 | RG-WMS-PROD | 2026-01-01 04:30:00 |   |   |   |   | Skipped - transfer active |
| 418227 | RG-WMS-PROD | 2026-01-01 04:45:00 |   |   |   |   | Skipped - transfer active |
| 418228 | RG-WMS-PROD | 2026-01-01 05:00:00 |   |   |   |   | Skipped - transfer active |
| 418229 | RG-WMS-PROD | 2026-01-01 05:15:00 | 2026-01-01 05:15:05 | 2026-01-01 05:26:40 | 8.22 | 94.7 | Completed |
| 418230 | RG-WMS-PROD | 2026-01-01 05:30:00 | 2026-01-01 05:30:05 | 2026-01-01 05:32:21 | 1.61 | 94.3 | Completed |
| 418231 | RG-WMS-PROD | 2026-01-01 05:45:00 | 2026-01-01 05:45:07 | 2026-01-01 05:47:30 | 1.7 | 94.6 | Completed |
| 418232 | RG-WMS-PROD | 2026-01-01 06:00:00 | 2026-01-01 06:00:08 | 2026-01-01 06:02:46 | 1.85 | 94.1 | Completed |
| 418233 | RG-WMS-PROD | 2026-01-01 06:15:00 | 2026-01-01 06:15:06 | 2026-01-01 06:17:52 | 1.97 | 94.8 | Completed |
| 418234 | RG-WMS-PROD | 2026-01-01 06:30:00 | 2026-01-01 06:30:04 | 2026-01-01 06:33:06 | 2.14 | 94.2 | Completed |
| 418235 | RG-WMS-PROD | 2026-01-01 06:45:00 | 2026-01-01 06:45:08 | 2026-01-01 06:48:15 | 2.21 | 94.4 | Completed |
| 418236 | RG-WMS-PROD | 2026-01-01 07:00:00 | 2026-01-01 07:00:08 | 2026-01-01 07:03:25 | 2.33 | 94.3 | Completed |
| 418237 | RG-WMS-PROD | 2026-01-01 07:15:00 | 2026-01-01 07:15:05 | 2026-01-01 07:18:27 | 2.38 | 94.1 | Completed |
| 418238 | RG-WMS-PROD | 2026-01-01 07:30:00 | 2026-01-01 07:30:07 | 2026-01-01 07:33:44 | 2.57 | 94.8 | Completed |
| 418239 | RG-WMS-PROD | 2026-01-01 07:45:00 | 2026-01-01 07:45:03 | 2026-01-01 07:48:41 | 2.58 | 94.7 | Completed |
| 418240 | RG-WMS-PROD | 2026-01-01 08:00:00 | 2026-01-01 08:00:06 | 2026-01-01 08:03:53 | 2.66 | 93.7 | Completed |
| 418241 | RG-WMS-PROD | 2026-01-01 08:15:00 | 2026-01-01 08:15:04 | 2026-01-01 08:18:59 | 2.77 | 94.2 | Completed |
| 418242 | RG-WMS-PROD | 2026-01-01 08:30:00 | 2026-01-01 08:30:03 | 2026-01-01 08:34:06 | 2.86 | 94.3 | Completed |
| 418243 | RG-WMS-PROD | 2026-01-01 08:45:00 | 2026-01-01 08:45:05 | 2026-01-01 08:49:26 | 3.07 | 94.3 | Completed |
| 418244 | RG-WMS-PROD | 2026-01-01 09:00:00 | 2026-01-01 09:00:06 | 2026-01-01 09:04:26 | 3.06 | 94.0 | Completed |
| 418245 | RG-WMS-PROD | 2026-01-01 09:15:00 | 2026-01-01 09:15:07 | 2026-01-01 09:19:27 | 3.06 | 94.4 | Completed |
| 418246 | RG-WMS-PROD | 2026-01-01 09:30:00 | 2026-01-01 09:30:04 | 2026-01-01 09:34:21 | 3.03 | 94.3 | Completed |
| 418247 | RG-WMS-PROD | 2026-01-01 09:45:00 | 2026-01-01 09:45:06 | 2026-01-01 09:49:38 | 3.19 | 93.9 | Completed |
| 418248 | RG-WMS-PROD | 2026-01-01 10:00:00 | 2026-01-01 10:00:03 | 2026-01-01 10:04:43 | 3.31 | 94.6 | Completed |
| 418249 | RG-WMS-PROD | 2026-01-01 10:15:00 | 2026-01-01 10:15:05 | 2026-01-01 10:19:52 | 3.36 | 93.7 | Completed |
| 418250 | RG-WMS-PROD | 2026-01-01 10:30:00 | 2026-01-01 10:30:06 | 2026-01-01 10:34:42 | 3.26 | 94.5 | Completed |
| 418251 | RG-WMS-PROD | 2026-01-01 10:45:00 | 2026-01-01 10:45:03 | 2026-01-01 10:49:50 | 3.37 | 93.9 | Completed |
| 418252 | RG-WMS-PROD | 2026-01-01 11:00:00 | 2026-01-01 11:00:06 | 2026-01-01 11:04:49 | 3.33 | 94.2 | Completed |
| 418253 | RG-WMS-PROD | 2026-01-01 11:15:00 | 2026-01-01 11:15:05 | 2026-01-01 11:19:43 | 3.3 | 95.0 | Completed |
| 418254 | RG-WMS-PROD | 2026-01-01 11:30:00 | 2026-01-01 11:30:04 | 2026-01-01 11:34:52 | 3.4 | 94.5 | Completed |
| 418255 | RG-WMS-PROD | 2026-01-01 11:45:00 | 2026-01-01 11:45:04 | 2026-01-01 11:49:55 | 3.43 | 94.3 | Completed |
| 418256 | RG-WMS-PROD | 2026-01-01 12:00:00 | 2026-01-01 12:00:07 | 2026-01-01 12:04:29 | 3.09 | 94.3 | Completed |
| 418257 | RG-WMS-PROD | 2026-01-01 12:15:00 | 2026-01-01 12:15:03 | 2026-01-01 12:19:32 | 3.16 | 94.1 | Completed |
| 418258 | RG-WMS-PROD | 2026-01-01 12:30:00 | 2026-01-01 12:30:03 | 2026-01-01 12:34:33 | 3.17 | 94.1 | Completed |
| 418259 | RG-WMS-PROD | 2026-01-01 12:45:00 | 2026-01-01 12:45:05 | 2026-01-01 12:49:41 | 3.25 | 94.3 | Completed |
| 418260 | RG-WMS-PROD | 2026-01-01 13:00:00 | 2026-01-01 13:00:05 | 2026-01-01 13:04:35 | 3.19 | 94.6 | Completed |
| 418261 | RG-WMS-PROD | 2026-01-01 13:15:00 | 2026-01-01 13:15:06 | 2026-01-01 13:19:47 | 3.31 | 94.0 | Completed |
| 418262 | RG-WMS-PROD | 2026-01-01 13:30:00 | 2026-01-01 13:30:08 | 2026-01-01 13:35:04 | 3.49 | 94.3 | Completed |
| 418263 | RG-WMS-PROD | 2026-01-01 13:45:00 | 2026-01-01 13:45:05 | 2026-01-01 13:49:48 | 3.35 | 94.7 | Completed |
| 418264 | RG-WMS-PROD | 2026-01-01 14:00:00 | 2026-01-01 14:00:08 | 2026-01-01 14:04:49 | 3.3 | 94.1 | Completed |
| 418265 | RG-WMS-PROD | 2026-01-01 14:15:00 | 2026-01-01 14:15:08 | 2026-01-01 14:20:21 | 3.68 | 93.9 | Completed |
| 418266 | RG-WMS-PROD | 2026-01-01 14:30:00 | 2026-01-01 14:30:03 | 2026-01-01 14:35:15 | 3.69 | 94.7 | Completed |

… (2,917 more rows in the original file)

## 08\_msdb\_backupset\_MCA-SQL01.csv

[Open the file](inputs/08_msdb_backupset_MCA-SQL01.csv) · CSV table, 695 KB

| backup\_set\_id | database\_name | type | backup\_start\_date | backup\_finish\_date | first\_lsn | last\_lsn | database\_backup\_lsn | is\_copy\_only | backup\_size\_mb | compressed\_size\_mb | physical\_device\_name | user\_name |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 90418 | master | D | 2025-12-27 21:20:00 | 2025-12-27 21:20:03 |   |   |   | 0 | 6.1 | 1.3 | \\\\MCA-BKP01\\sql\\master\\master\_20251227\_212000.bak | ANZ\\svc\_backup |
| 90419 | msdb | D | 2025-12-27 21:20:12 | 2025-12-27 21:20:15 |   |   |   | 0 | 412.4 | 86.6 | \\\\MCA-BKP01\\sql\\msdb\\msdb\_20251227\_212012.bak | ANZ\\svc\_backup |
| 90420 | WMS\_PROD | D | 2025-12-27 21:30:00 | 2025-12-27 22:17:08 | 4821100000137300001 | 4821100000204000001 | 4821100000137300001 | 0 | 611413.3 | 189538.1 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_FULL\_20251227\_213000.bak | ANZ\\svc\_backup |
| 90421 | WMS\_PROD | L | 2025-12-27 21:45:20 | 2025-12-27 21:45:25 | 4821100000000000001 | 4821100000650300001 | 4821100000137300001 | 0 | 488.2 | 166.0 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251227\_214520.trn | ANZ\\svc\_backup |
| 90422 | WMS\_PROD | L | 2025-12-27 22:00:20 | 2025-12-27 22:00:25 | 4821100000650300001 | 4821100001049300001 | 4821100000137300001 | 0 | 428.9 | 145.8 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251227\_220020.trn | ANZ\\svc\_backup |
| 90423 | WMS\_PROD | L | 2025-12-27 22:15:20 | 2025-12-27 22:15:25 | 4821100001049300001 | 4821100001434700001 | 4821100000137300001 | 0 | 411.8 | 140.0 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251227\_221520.trn | ANZ\\svc\_backup |
| 90424 | WMS\_PROD | L | 2025-12-27 22:30:20 | 2025-12-27 22:30:25 | 4821100001434700001 | 4821100001793300001 | 4821100000137300001 | 0 | 383.0 | 130.2 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251227\_223020.trn | ANZ\\svc\_backup |
| 90425 | WMS\_PROD | L | 2025-12-27 22:45:20 | 2025-12-27 22:45:24 | 4821100001793300001 | 4821100002115600001 | 4821100000137300001 | 0 | 353.7 | 120.3 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251227\_224520.trn | ANZ\\svc\_backup |
| 90426 | WMS\_PROD | L | 2025-12-27 23:00:20 | 2025-12-27 23:00:24 | 4821100002115600001 | 4821100002426800001 | 4821100000137300001 | 0 | 334.7 | 113.8 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251227\_230020.trn | ANZ\\svc\_backup |
| 90427 | WMS\_PROD | L | 2025-12-27 23:15:20 | 2025-12-27 23:15:24 | 4821100002426800001 | 4821100002712500001 | 4821100000137300001 | 0 | 311.8 | 106.0 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251227\_231520.trn | ANZ\\svc\_backup |
| 90428 | WMS\_PROD | L | 2025-12-27 23:30:20 | 2025-12-27 23:30:24 | 4821100002712500001 | 4821100003000100001 | 4821100000137300001 | 0 | 314.9 | 107.1 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251227\_233020.trn | ANZ\\svc\_backup |
| 90429 | WMS\_PROD | L | 2025-12-27 23:45:20 | 2025-12-27 23:45:24 | 4821100003000100001 | 4821100003272800001 | 4821100000137300001 | 0 | 298.4 | 101.4 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251227\_234520.trn | ANZ\\svc\_backup |
| 90430 | WMS\_PROD | L | 2025-12-28 00:00:20 | 2025-12-28 00:00:24 | 4821100003272800001 | 4821100003553200001 | 4821100000137300001 | 0 | 304.5 | 103.5 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_000020.trn | ANZ\\svc\_backup |
| 90431 | WMS\_PROD | L | 2025-12-28 00:15:20 | 2025-12-28 00:15:24 | 4821100003553200001 | 4821100003766300001 | 4821100000137300001 | 0 | 222.6 | 75.7 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_001520.trn | ANZ\\svc\_backup |
| 90432 | WMS\_PROD | L | 2025-12-28 00:30:20 | 2025-12-28 00:30:27 | 4821100003766300001 | 4821100004500800001 | 4821100000137300001 | 0 | 795.8 | 270.6 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_003020.trn | ANZ\\svc\_backup |
| 90433 | WMS\_PROD | L | 2025-12-28 00:45:20 | 2025-12-28 00:47:48 | 4821100004500800001 | 4821100028013900001 | 4821100000137300001 | 0 | 26120.4 | 8880.9 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_004520.trn | ANZ\\svc\_backup |
| 90434 | WMS\_PROD | L | 2025-12-28 01:00:20 | 2025-12-28 01:01:28 | 4821100028013900001 | 4821100038576600001 | 4821100000137300001 | 0 | 11728.6 | 3987.7 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_010020.trn | ANZ\\svc\_backup |
| 90435 | WMS\_PROD | L | 2025-12-28 01:15:20 | 2025-12-28 01:15:24 | 4821100038576600001 | 4821100038777600001 | 4821100000137300001 | 0 | 218.3 | 74.2 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_011520.trn | ANZ\\svc\_backup |
| 90436 | WMS\_PROD | L | 2025-12-28 01:30:20 | 2025-12-28 01:30:24 | 4821100038777600001 | 4821100038976900001 | 4821100000137300001 | 0 | 213.4 | 72.6 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_013020.trn | ANZ\\svc\_backup |
| 90437 | WMS\_PROD | L | 2025-12-28 01:45:20 | 2025-12-28 01:45:24 | 4821100038976900001 | 4821100039177700001 | 4821100000137300001 | 0 | 209.4 | 71.2 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_014520.trn | ANZ\\svc\_backup |
| 90438 | WMS\_PROD | L | 2025-12-28 02:00:20 | 2025-12-28 02:00:24 | 4821100039177700001 | 4821100039376300001 | 4821100000137300001 | 0 | 208.4 | 70.9 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_020020.trn | ANZ\\svc\_backup |
| 90439 | WMS\_PROD | L | 2025-12-28 02:15:20 | 2025-12-28 02:15:24 | 4821100039376300001 | 4821100039576400001 | 4821100000137300001 | 0 | 209.8 | 71.3 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_021520.trn | ANZ\\svc\_backup |
| 90440 | WMS\_PROD | L | 2025-12-28 02:30:20 | 2025-12-28 02:30:24 | 4821100039576400001 | 4821100039771800001 | 4821100000137300001 | 0 | 202.2 | 68.7 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_023020.trn | ANZ\\svc\_backup |
| 90441 | WMS\_PROD | L | 2025-12-28 02:40:07 | 2025-12-28 02:40:09 | 4821100039771800001 | 4821100039894900001 | 4821100000137300001 | 0 | 131.6 | 131.6 | NUL | ANZ\\svc\_sqlagent |
| 90442 | WMS\_PROD | L | 2025-12-28 02:45:20 | 2025-12-28 02:45:23 | 4821100039894900001 | 4821100039966300001 | 4821100000137300001 | 0 | 74.5 | 25.3 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_024520.trn | ANZ\\svc\_backup |
| 90443 | WMS\_PROD | L | 2025-12-28 03:00:20 | 2025-12-28 03:00:24 | 4821100039966300001 | 4821100040162700001 | 4821100000137300001 | 0 | 201.7 | 68.6 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_030020.trn | ANZ\\svc\_backup |
| 90444 | WMS\_PROD | L | 2025-12-28 03:15:20 | 2025-12-28 03:15:24 | 4821100040162700001 | 4821100040354000001 | 4821100000137300001 | 0 | 202.4 | 68.8 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_031520.trn | ANZ\\svc\_backup |
| 90445 | WMS\_PROD | L | 2025-12-28 03:30:20 | 2025-12-28 03:30:24 | 4821100040354000001 | 4821100040554600001 | 4821100000137300001 | 0 | 217.9 | 74.1 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_033020.trn | ANZ\\svc\_backup |
| 90446 | WMS\_PROD | L | 2025-12-28 03:45:20 | 2025-12-28 03:45:24 | 4821100040554600001 | 4821100040749000001 | 4821100000137300001 | 0 | 210.5 | 71.6 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_034520.trn | ANZ\\svc\_backup |
| 90447 | WMS\_PROD | L | 2025-12-28 04:00:20 | 2025-12-28 04:00:24 | 4821100040749000001 | 4821100040969100001 | 4821100000137300001 | 0 | 227.6 | 77.4 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_040020.trn | ANZ\\svc\_backup |
| 90448 | WMS\_PROD | L | 2025-12-28 04:15:20 | 2025-12-28 04:15:24 | 4821100040969100001 | 4821100041201500001 | 4821100000137300001 | 0 | 244.8 | 83.2 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_041520.trn | ANZ\\svc\_backup |
| 90449 | WMS\_PROD | L | 2025-12-28 04:30:20 | 2025-12-28 04:30:24 | 4821100041201500001 | 4821100041442300001 | 4821100000137300001 | 0 | 262.0 | 89.1 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_043020.trn | ANZ\\svc\_backup |
| 90450 | WMS\_PROD | L | 2025-12-28 04:45:20 | 2025-12-28 04:45:24 | 4821100041442300001 | 4821100041705300001 | 4821100000137300001 | 0 | 272.0 | 92.5 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_044520.trn | ANZ\\svc\_backup |
| 90451 | WMS\_PROD | L | 2025-12-28 05:00:20 | 2025-12-28 05:00:24 | 4821100041705300001 | 4821100041977500001 | 4821100000137300001 | 0 | 295.5 | 100.5 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_050020.trn | ANZ\\svc\_backup |
| 90452 | WMS\_PROD | L | 2025-12-28 05:15:20 | 2025-12-28 05:15:24 | 4821100041977500001 | 4821100042274500001 | 4821100000137300001 | 0 | 323.6 | 110.0 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_051520.trn | ANZ\\svc\_backup |
| 90453 | WMS\_PROD | L | 2025-12-28 05:30:20 | 2025-12-28 05:30:24 | 4821100042274500001 | 4821100042604000001 | 4821100000137300001 | 0 | 359.0 | 122.0 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_053020.trn | ANZ\\svc\_backup |
| 90454 | WMS\_PROD | L | 2025-12-28 05:45:20 | 2025-12-28 05:45:25 | 4821100042604000001 | 4821100042956200001 | 4821100000137300001 | 0 | 373.4 | 127.0 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_054520.trn | ANZ\\svc\_backup |
| 90455 | WMS\_PROD | L | 2025-12-28 06:00:20 | 2025-12-28 06:00:25 | 4821100042956200001 | 4821100043329700001 | 4821100000137300001 | 0 | 402.5 | 136.9 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_060020.trn | ANZ\\svc\_backup |
| 90456 | WMS\_PROD | L | 2025-12-28 06:15:20 | 2025-12-28 06:15:25 | 4821100043329700001 | 4821100043734200001 | 4821100000137300001 | 0 | 436.2 | 148.3 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_061520.trn | ANZ\\svc\_backup |
| 90457 | WMS\_PROD | L | 2025-12-28 06:30:20 | 2025-12-28 06:30:25 | 4821100043734200001 | 4821100044171500001 | 4821100000137300001 | 0 | 477.1 | 162.2 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_063020.trn | ANZ\\svc\_backup |
| 90458 | WMS\_PROD | L | 2025-12-28 06:45:20 | 2025-12-28 06:45:25 | 4821100044171500001 | 4821100044642100001 | 4821100000137300001 | 0 | 517.4 | 175.9 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_064520.trn | ANZ\\svc\_backup |
| 90459 | WMS\_PROD | L | 2025-12-28 07:00:20 | 2025-12-28 07:00:25 | 4821100044642100001 | 4821100045120700001 | 4821100000137300001 | 0 | 517.3 | 175.9 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_070020.trn | ANZ\\svc\_backup |
| 90460 | WMS\_PROD | L | 2025-12-28 07:15:20 | 2025-12-28 07:15:26 | 4821100045120700001 | 4821100045648100001 | 4821100000137300001 | 0 | 565.6 | 192.3 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_071520.trn | ANZ\\svc\_backup |
| 90461 | WMS\_PROD | L | 2025-12-28 07:30:20 | 2025-12-28 07:30:26 | 4821100045648100001 | 4821100046171100001 | 4821100000137300001 | 0 | 572.5 | 194.6 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_073020.trn | ANZ\\svc\_backup |
| 90462 | WMS\_PROD | L | 2025-12-28 07:45:20 | 2025-12-28 07:45:26 | 4821100046171100001 | 4821100046717200001 | 4821100000137300001 | 0 | 594.7 | 202.2 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_074520.trn | ANZ\\svc\_backup |
| 90463 | WMS\_PROD | L | 2025-12-28 08:00:20 | 2025-12-28 08:00:26 | 4821100046717200001 | 4821100047274700001 | 4821100000137300001 | 0 | 605.1 | 205.7 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_080020.trn | ANZ\\svc\_backup |
| 90464 | WMS\_PROD | L | 2025-12-28 08:15:20 | 2025-12-28 08:15:26 | 4821100047274700001 | 4821100047847700001 | 4821100000137300001 | 0 | 616.5 | 209.6 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_081520.trn | ANZ\\svc\_backup |
| 90465 | WMS\_PROD | L | 2025-12-28 08:30:20 | 2025-12-28 08:30:26 | 4821100047847700001 | 4821100048443800001 | 4821100000137300001 | 0 | 651.2 | 221.4 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_083020.trn | ANZ\\svc\_backup |
| 90466 | WMS\_PROD | L | 2025-12-28 08:45:20 | 2025-12-28 08:45:26 | 4821100048443800001 | 4821100049057000001 | 4821100000137300001 | 0 | 676.3 | 229.9 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_084520.trn | ANZ\\svc\_backup |
| 90467 | WMS\_PROD | L | 2025-12-28 09:00:20 | 2025-12-28 09:00:26 | 4821100049057000001 | 4821100049663500001 | 4821100000137300001 | 0 | 659.6 | 224.3 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_090020.trn | ANZ\\svc\_backup |
| 90468 | WMS\_PROD | L | 2025-12-28 09:15:20 | 2025-12-28 09:15:26 | 4821100049663500001 | 4821100050311600001 | 4821100000137300001 | 0 | 706.0 | 240.1 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_091520.trn | ANZ\\svc\_backup |
| 90469 | WMS\_PROD | L | 2025-12-28 09:30:20 | 2025-12-28 09:30:26 | 4821100050311600001 | 4821100050964000001 | 4821100000137300001 | 0 | 713.6 | 242.6 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_093020.trn | ANZ\\svc\_backup |
| 90470 | WMS\_PROD | L | 2025-12-28 09:45:20 | 2025-12-28 09:45:26 | 4821100050964000001 | 4821100051601700001 | 4821100000137300001 | 0 | 691.4 | 235.1 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_094520.trn | ANZ\\svc\_backup |
| 90471 | WMS\_PROD | L | 2025-12-28 10:00:20 | 2025-12-28 10:00:27 | 4821100051601700001 | 4821100052264000001 | 4821100000137300001 | 0 | 730.5 | 248.4 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_100020.trn | ANZ\\svc\_backup |
| 90472 | WMS\_PROD | L | 2025-12-28 10:15:20 | 2025-12-28 10:15:27 | 4821100052264000001 | 4821100052931700001 | 4821100000137300001 | 0 | 730.7 | 248.5 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_101520.trn | ANZ\\svc\_backup |
| 90473 | WMS\_PROD | L | 2025-12-28 10:30:20 | 2025-12-28 10:30:27 | 4821100052931700001 | 4821100053600600001 | 4821100000137300001 | 0 | 737.7 | 250.8 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_103020.trn | ANZ\\svc\_backup |
| 90474 | WMS\_PROD | L | 2025-12-28 10:45:20 | 2025-12-28 10:45:27 | 4821100053600600001 | 4821100054286700001 | 4821100000137300001 | 0 | 755.5 | 256.9 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_104520.trn | ANZ\\svc\_backup |
| 90475 | WMS\_PROD | L | 2025-12-28 11:00:20 | 2025-12-28 11:00:27 | 4821100054286700001 | 4821100054965500001 | 4821100000137300001 | 0 | 734.7 | 249.8 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_110020.trn | ANZ\\svc\_backup |
| 90476 | WMS\_PROD | L | 2025-12-28 11:15:20 | 2025-12-28 11:15:27 | 4821100054965500001 | 4821100055639000001 | 4821100000137300001 | 0 | 727.8 | 247.5 | \\\\MCA-BKP01\\sql\\WMS\_PROD\\WMS\_PROD\_LOG\_20251228\_111520.trn | ANZ\\svc\_backup |

… (3,453 more rows in the original file)

## 09\_EDI\_940\_Processing\_Log\_2026-01.csv

[Open the file](inputs/09_EDI_940_Processing_Log_2026-01.csv) · CSV table, 1.4 MB

| doc\_ref | partner | isa\_control\_no | received\_ct | translate\_start\_ct | translate\_end\_ct | ack\_997\_sent\_ct | order\_lines | status |
|---|---|---|---|---|---|---|---|---|
| 940-7714200 | LCG | 480000000 | 2026-01-01 04:26:39 | 2026-01-01 04:26:41 | 2026-01-01 04:26:45 | 2026-01-01 04:26:47 | 25 | POSTED |
| 940-7714201 | TXM | 480000005 | 2026-01-01 05:37:02 | 2026-01-01 05:37:04 | 2026-01-01 05:37:13 | 2026-01-01 05:37:15 | 61 | POSTED |
| 940-7714202 | BVM | 480000008 | 2026-01-01 06:00:00 | 2026-01-01 06:00:02 | 2026-01-01 06:00:07 | 2026-01-01 06:00:09 | 30 | POSTED |
| 940-7714203 | BVM | 480000010 | 2026-01-01 06:00:55 | 2026-01-01 06:00:57 | 2026-01-01 06:01:04 | 2026-01-01 06:01:06 | 45 | POSTED |
| 940-7714204 | BVM | 480000012 | 2026-01-01 06:01:14 | 2026-01-01 06:01:16 | 2026-01-01 06:01:20 | 2026-01-01 06:01:22 | 20 | POSTED |
| 940-7714205 | BVM | 480000015 | 2026-01-01 06:01:17 | 2026-01-01 06:01:20 | 2026-01-01 06:01:26 | 2026-01-01 06:01:28 | 36 | POSTED |
| 940-7714206 | BVM | 480000018 | 2026-01-01 06:01:20 | 2026-01-01 06:01:26 | 2026-01-01 06:01:35 | 2026-01-01 06:01:37 | 65 | POSTED |
| 940-7714207 | BVM | 480000021 | 2026-01-01 06:01:25 | 2026-01-01 06:01:35 | 2026-01-01 06:01:39 | 2026-01-01 06:01:41 | 19 | POSTED |
| 940-7714208 | BVM | 480000026 | 2026-01-01 06:01:56 | 2026-01-01 06:01:58 | 2026-01-01 06:02:11 | 2026-01-01 06:02:13 | 98 | POSTED |
| 940-7714209 | BVM | 480000029 | 2026-01-01 06:02:02 | 2026-01-01 06:02:11 | 2026-01-01 06:02:15 | 2026-01-01 06:02:17 | 22 | POSTED |
| 940-7714210 | BVM | 480000030 | 2026-01-01 06:02:16 | 2026-01-01 06:02:18 | 2026-01-01 06:02:23 | 2026-01-01 06:02:25 | 28 | POSTED |
| 940-7714211 | BVM | 480000035 | 2026-01-01 06:02:27 | 2026-01-01 06:02:29 | 2026-01-01 06:02:36 | 2026-01-01 06:02:38 | 44 | POSTED |
| 940-7714212 | BVM | 480000036 | 2026-01-01 06:02:42 | 2026-01-01 06:02:44 | 2026-01-01 06:02:53 | 2026-01-01 06:02:55 | 62 | POSTED |
| 940-7714213 | BVM | 480000039 | 2026-01-01 06:02:57 | 2026-01-01 06:02:59 | 2026-01-01 06:03:05 | 2026-01-01 06:03:07 | 39 | POSTED |
| 940-7714214 | BVM | 480000044 | 2026-01-01 06:02:59 | 2026-01-01 06:03:05 | 2026-01-01 06:03:09 | 2026-01-01 06:03:11 | 28 | POSTED |
| 940-7714215 | SDP | 480000045 | 2026-01-01 07:11:53 | 2026-01-01 07:11:55 | 2026-01-01 07:12:02 | 2026-01-01 07:12:04 | 47 | POSTED |
| 940-7714216 | SDP | 480000048 | 2026-01-01 07:13:20 | 2026-01-01 07:13:22 | 2026-01-01 07:13:26 | 2026-01-01 07:13:28 | 24 | POSTED |
| 940-7714217 | SDP | 480000052 | 2026-01-01 07:31:35 | 2026-01-01 07:31:37 | 2026-01-01 07:31:40 | 2026-01-01 07:31:42 | 10 | POSTED |
| 940-7714218 | LCG | 480000054 | 2026-01-01 07:33:10 | 2026-01-01 07:33:12 | 2026-01-01 07:33:15 | 2026-01-01 07:33:17 | 14 | POSTED |
| 940-7714219 | HBF | 480000058 | 2026-01-01 08:08:55 | 2026-01-01 08:08:57 | 2026-01-01 08:09:14 | 2026-01-01 08:09:16 | 132 | POSTED |
| 940-7714220 | HBF | 480000060 | 2026-01-01 08:26:26 | 2026-01-01 08:26:28 | 2026-01-01 08:26:35 | 2026-01-01 08:26:37 | 46 | POSTED |
| 940-7714221 | NPD | 480000064 | 2026-01-01 08:28:05 | 2026-01-01 08:28:07 | 2026-01-01 08:28:21 | 2026-01-01 08:28:23 | 111 | POSTED |
| 940-7714222 | HBF | 480000068 | 2026-01-01 09:13:54 | 2026-01-01 09:13:56 | 2026-01-01 09:14:03 | 2026-01-01 09:14:05 | 46 | POSTED |
| 940-7714223 | RVF | 480000069 | 2026-01-01 09:17:59 | 2026-01-01 09:18:01 | 2026-01-01 09:18:07 | 2026-01-01 09:18:09 | 35 | POSTED |
| 940-7714224 | SDP | 480000072 | 2026-01-01 09:44:09 | 2026-01-01 09:44:11 | 2026-01-01 09:44:16 | 2026-01-01 09:44:18 | 28 | POSTED |
| 940-7714225 | HBF | 480000075 | 2026-01-01 09:49:12 | 2026-01-01 09:49:14 | 2026-01-01 09:49:28 | 2026-01-01 09:49:30 | 110 | POSTED |
| 940-7714226 | HBF | 480000079 | 2026-01-01 10:20:49 | 2026-01-01 10:20:51 | 2026-01-01 10:20:57 | 2026-01-01 10:20:59 | 36 | POSTED |
| 940-7714227 | BVM | 480000081 | 2026-01-01 10:30:24 | 2026-01-01 10:30:26 | 2026-01-01 10:30:30 | 2026-01-01 10:30:32 | 23 | POSTED |
| 940-7714228 | BVM | 480000086 | 2026-01-01 10:30:29 | 2026-01-01 10:30:31 | 2026-01-01 10:30:37 | 2026-01-01 10:30:39 | 32 | POSTED |
| 940-7714229 | BVM | 480000089 | 2026-01-01 10:30:36 | 2026-01-01 10:30:38 | 2026-01-01 10:30:46 | 2026-01-01 10:30:48 | 56 | POSTED |
| 940-7714230 | BVM | 480000092 | 2026-01-01 10:30:40 | 2026-01-01 10:30:46 | 2026-01-01 10:30:51 | 2026-01-01 10:30:53 | 32 | POSTED |
| 940-7714231 | BVM | 480000093 | 2026-01-01 10:31:14 | 2026-01-01 10:31:16 | 2026-01-01 10:31:21 | 2026-01-01 10:31:23 | 31 | POSTED |
| 940-7714232 | BVM | 480000097 | 2026-01-01 10:31:40 | 2026-01-01 10:31:42 | 2026-01-01 10:31:49 | 2026-01-01 10:31:51 | 46 | POSTED |
| 940-7714233 | BVM | 480000099 | 2026-01-01 10:31:46 | 2026-01-01 10:31:49 | 2026-01-01 10:31:53 | 2026-01-01 10:31:55 | 20 | POSTED |
| 940-7714234 | BVM | 480000102 | 2026-01-01 10:31:47 | 2026-01-01 10:31:53 | 2026-01-01 10:32:02 | 2026-01-01 10:32:04 | 68 | POSTED |
| 940-7714235 | BVM | 480000107 | 2026-01-01 10:31:55 | 2026-01-01 10:32:02 | 2026-01-01 10:32:04 | 2026-01-01 10:32:06 | 10 | POSTED |
| 940-7714236 | BVM | 480000110 | 2026-01-01 10:32:01 | 2026-01-01 10:32:04 | 2026-01-01 10:32:11 | 2026-01-01 10:32:13 | 44 | POSTED |
| 940-7714237 | BVM | 480000111 | 2026-01-01 10:32:23 | 2026-01-01 10:32:25 | 2026-01-01 10:32:30 | 2026-01-01 10:32:32 | 27 | POSTED |
| 940-7714238 | BVM | 480000114 | 2026-01-01 10:32:23 | 2026-01-01 10:32:30 | 2026-01-01 10:32:34 | 2026-01-01 10:32:36 | 19 | POSTED |
| 940-7714239 | BVM | 480000118 | 2026-01-01 10:32:46 | 2026-01-01 10:32:48 | 2026-01-01 10:32:54 | 2026-01-01 10:32:56 | 42 | POSTED |
| 940-7714240 | BVM | 480000121 | 2026-01-01 10:32:56 | 2026-01-01 10:32:58 | 2026-01-01 10:33:06 | 2026-01-01 10:33:08 | 57 | POSTED |
| 940-7714241 | TXM | 480000123 | 2026-01-01 10:37:16 | 2026-01-01 10:37:18 | 2026-01-01 10:37:24 | 2026-01-01 10:37:26 | 36 | POSTED |
| 940-7714242 | NPD | 480000127 | 2026-01-01 10:49:59 | 2026-01-01 10:50:01 | 2026-01-01 10:50:05 | 2026-01-01 10:50:07 | 22 | POSTED |
| 940-7714243 | HBF | 480000129 | 2026-01-01 10:54:15 | 2026-01-01 10:54:17 | 2026-01-01 10:54:23 | 2026-01-01 10:54:25 | 37 | POSTED |
| 940-7714244 | HBF | 480000133 | 2026-01-01 11:02:02 | 2026-01-01 11:02:04 | 2026-01-01 11:02:13 | 2026-01-01 11:02:15 | 59 | POSTED |
| 940-7714245 | RVF | 480000136 | 2026-01-01 11:14:28 | 2026-01-01 11:14:30 | 2026-01-01 11:14:37 | 2026-01-01 11:14:39 | 43 | POSTED |
| 940-7714246 | SDP | 480000140 | 2026-01-01 11:25:57 | 2026-01-01 11:25:59 | 2026-01-01 11:26:10 | 2026-01-01 11:26:12 | 80 | POSTED |
| 940-7714247 | LCG | 480000142 | 2026-01-01 11:26:02 | 2026-01-01 11:26:10 | 2026-01-01 11:26:15 | 2026-01-01 11:26:17 | 30 | POSTED |
| 940-7714248 | SDP | 480000144 | 2026-01-01 11:26:57 | 2026-01-01 11:26:59 | 2026-01-01 11:27:05 | 2026-01-01 11:27:07 | 40 | POSTED |
| 940-7714249 | LCG | 480000149 | 2026-01-01 11:36:31 | 2026-01-01 11:36:33 | 2026-01-01 11:36:41 | 2026-01-01 11:36:43 | 52 | POSTED |
| 940-7714250 | HBF | 480000152 | 2026-01-01 11:44:08 | 2026-01-01 11:44:10 | 2026-01-01 11:44:16 | 2026-01-01 11:44:18 | 39 | POSTED |
| 940-7714251 | RVF | 480000155 | 2026-01-01 11:50:37 | 2026-01-01 11:50:39 | 2026-01-01 11:50:43 | 2026-01-01 11:50:45 | 20 | POSTED |
| 940-7714252 | TXM | 480000158 | 2026-01-01 11:53:38 | 2026-01-01 11:53:40 | 2026-01-01 11:53:44 | 2026-01-01 11:53:46 | 22 | POSTED |
| 940-7714253 | RVF | 480000160 | 2026-01-01 11:55:52 | 2026-01-01 11:55:54 | 2026-01-01 11:55:59 | 2026-01-01 11:56:01 | 33 | POSTED |
| 940-7714254 | RVF | 480000164 | 2026-01-01 12:15:16 | 2026-01-01 12:15:18 | 2026-01-01 12:15:22 | 2026-01-01 12:15:24 | 21 | POSTED |
| 940-7714255 | RVF | 480000166 | 2026-01-01 12:21:40 | 2026-01-01 12:21:42 | 2026-01-01 12:21:50 | 2026-01-01 12:21:52 | 55 | POSTED |
| 940-7714256 | RVF | 480000170 | 2026-01-01 12:26:52 | 2026-01-01 12:26:54 | 2026-01-01 12:27:00 | 2026-01-01 12:27:02 | 36 | POSTED |
| 940-7714257 | SDP | 480000171 | 2026-01-01 12:32:23 | 2026-01-01 12:32:25 | 2026-01-01 12:32:34 | 2026-01-01 12:32:36 | 67 | POSTED |
| 940-7714258 | LCG | 480000175 | 2026-01-01 13:17:01 | 2026-01-01 13:17:03 | 2026-01-01 13:17:10 | 2026-01-01 13:17:12 | 47 | POSTED |

… (12,883 more rows in the original file)

## 10\_DR\_Test\_Report\_2025-10-18.pdf

[Open the file](inputs/10_DR_Test_Report_2025-10-18.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
DRP-07 annual test  Report DRT-2025-01  Issued 29 October 2025
Page 1
Dallas Recovery Test, 18 October 2025
Report DRT-2025-01. Test lead: Maria Tesfaye. Present: Bryan Simpson, Priya Hussain, Abigail Vargas.
Plan tested: DRP-07, Recovery of the Order Platform at Dallas.
1. Result
Passed. The order platform was brought up at Dallas in 3 hours 5 minutes against a target of 4 hours.
2. How the test was run
The test began at 09:00 on a Saturday with the team already on the bridge. McAllen stayed in service
throughout and CKT-B stayed up. Dallas servers were started from a clone of the last complete snapshot, on
an isolated network with access to the McAllen management VLAN. Four testers worked from laptops at the
Dallas cage.
3. Steps and times
Step
Action
Follows
Plan,
min
Test,
min
Remark
1
Assess the loss, convene the
bridge, declare
-
60
-
Director of IT declares. Plan allows up to 60
minutes. Not timed; test opened at step 2
2
Promote replicated volumes and
present to Dallas hosts
1
30
30
09:00 to 09:30
3
Bring up identity services: restore
MCA-DC01 from the Dallas
backup copy, seize roles, check
logon and DNS
1
95
-
Not needed. Dallas servers logged on
against MCA-DC01
4
Start database server, crash
recovery, integrity checks
2, 3
45
55
09:30 to 10:25. SQL Server needs domain
logon to start
5
Start application and API nodes,
load balancer
4
40
40
10:25 to 11:05. Includes configuration edits
6
Start EDI gateway
4
20
20
11:05 to 11:25
7
Functional test script
5, 6
30
30
11:25 to 11:55
8
Change public DNS records to
Dallas addresses
7
10
10
11:55 to 12:05. Rehearsed on a staging copy
of the zone. Testers had Dallas addresses in
their local hosts files
The steps were done one at a time by one pair of engineers, with the second pair observing.
4. Observations
4.1 Application configuration files hold McAllen addresses in eleven places. A script has since been written; it
has not changed the time for step 5, most of which is service start-up and cache load.
4.2 The snapshot used was from 08:45.
4.3 Orders placed by testers were posted and acknowledged correctly. EDI was tested with a loopback
partner.
4.4 No clients took part.

--- page 2 of 2 ---
DRP-07 annual test  Report DRT-2025-01  Issued 29 October 2025
Page 2
5. Actions
No.
Action
Owner
Status at 30 January 2026
1
Script the address changes
M. Tesfaye
Closed
2
Label spare network cables in cage 14
B. Simpson
Closed
3
Invite a client to the 2026 test
B. Rogers
Open
6. Next test
October 2026, or earlier if the platform changes.
```

## 11\_Network\_Extract.txt

[Open the file](inputs/11_Network_Extract.txt) · text, 5 KB

```
ANZALDUAS COLD CHAIN LOGISTICS - NETWORK EXTRACT
Prepared by B. Simpson, Network Engineering          2026-02-04
Order platform only. Addresses as published.

==================================================================
1. CIRCUIT RECORDS
==================================================================
CKT-A   Valley Lightwave          ID VLW/1GE/088214/MCA
        Service   Dedicated internet, 1 Gbps / 1 Gbps
        A end     Anzalduas HQ, N 23rd St, McAllen, MDF Rm 108
        Path      MDF 108 > bldg conduit C1 > HH-2207 > Nolana Ave
                  duct bank > VLW McAllen POP
        Order     2020-05-11   Status  in service

CKT-B   Tejas Metro Ethernet      ID TME.EPL.440917.MCADAL
        Service   Ethernet private line, 1 Gbps, to Dallas colo cage 14
        A end     Anzalduas HQ, N 23rd St, McAllen, MDF Rm 108
        Local     Type II loop, underlying VLW/LOOP/091730
        Path      MDF 108 > bldg conduit C1 > HH-2207 > Nolana Ave
                  duct bank > VLW McAllen POP > TME long haul > Dallas
        Order     2022-03-02   Status  in service
        Remark    Ordered as diverse carrier to CKT-A.

Peak use, January 2026 (5-min averages)
        CKT-A     in  41 Mbps    out  66 Mbps
        CKT-B     in   7 Mbps    out 168 Mbps   (replication + backup copy)

==================================================================
2. QOS POLICY ON CKT-B (both ends)
==================================================================
class REPLICATION     ceiling 700 Mbps     tcp 3260-3261, array addresses
class BACKUP-COPY     ceiling 150 Mbps
class ORDER-FAILOVER  guaranteed 100 Mbps
class DEFAULT         remainder
No drops in any class, January 2026.

==================================================================
3. TESTS FROM CARRIER TICKET TME-118842 (replication "running slow")
==================================================================
2026-01-27 22:14  MCA-NETPROBE > DAL-NETPROBE over CKT-B
$ ping -c 200 -i 0.2 10.40.8.15
--- 10.40.8.15 ping statistics ---
200 packets transmitted, 200 received, 0% packet loss, time 39822ms
rtt min/avg/max/mdev = 21.8/22.0/22.6/0.1 ms

$ iperf3 -c 10.40.8.15 -t 30 -w 256K            (probe port, no QoS class)
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-30.00  sec   338 MBytes  94.6 Mbits/sec    0   sender
[  5]   0.00-30.02  sec   338 MBytes  94.4 Mbits/sec        receiver

$ iperf3 -c 10.40.8.15 -t 30 -w 256K -P 8
[SUM]   0.00-30.00  sec  2.64 GBytes   755 Mbits/sec    0   sender
[SUM]   0.00-30.02  sec  2.63 GBytes   753 Mbits/sec        receiver

Carrier reply 2026-01-28: circuit tests clean end to end at 1 Gbps. Ticket
closed, no fault found. Account manager suggests 2 Gbps service.

==================================================================
4. PUBLIC DNS ZONE  anzalduascoldchain.com   (serial 2025071904)
==================================================================
$ORIGIN anzalduascoldchain.com.
$TTL 86400
@          IN SOA   ns1.anzalduascoldchain.com. noc.anzalduascoldchain.com. (
                    2025071904 7200 900 1209600 3600 )
           IN NS    ns1.anzalduascoldchain.com.
           IN NS    ns2.anzalduascoldchain.com.
           IN MX 10 mx1.anzalduascoldchain.com.
ns1        IN A     198.51.100.11
ns2        IN A     192.0.2.11            ; Dallas
mx1        IN A     198.51.100.25
www  3600  IN A     203.0.113.80          ; outside web host
portal     IN A     198.51.100.40
api        IN A     198.51.100.41
as2        IN A     198.51.100.42
sftp       IN A     198.51.100.43
vpn  3600  IN A     198.51.100.50
status 300 IN A     203.0.113.81          ; outside web host

Failover addresses held for Dallas (not published)
           portal   192.0.2.40
           api      192.0.2.41
           as2      192.0.2.42
198.51.100.0/24 is announced from McAllen. 192.0.2.0/24 belongs to the Dallas
colocation provider. Addresses do not move between the two sites.

==================================================================
5. PARTNER CONNECTION PROFILE - BVM (Brazos & Vine Markets)
==================================================================
AS2 ID            BVMKTS-PROD          Our AS2 ID   ANZCOLD-PROD
Documents         940 in; 997, 945, 944 out
Connects to       as2 and api by host name, tcp 443
BVM outbound      BVM firewall permits 198.51.100.40-43 only, tcp 443
                  (confirmed by A. Dunn, EDI Manager, BVM, 2024-06-11)
BVM resolver      honors published record lifetimes
Drop times        about 06:00, 10:30, 14:00 and 18:30 Central, smaller on weekends
Contact           through Client Services (B. Rogers)

End of extract
```

## 12\_Improvement\_Options\_and\_Change\_Calendar.xlsx

[Open the file](inputs/12_Improvement_Options_and_Change_Calendar.xlsx) · Excel workbook, 9 KB

**Sheet: Options**

| Order platform - improvement options collected to 6 February 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Option | Description | First-year cost US\$ | Lead time from order | Put forward by | Case made for it |
| OPT-01 | All-flash upgrade, MCA-SAN01 | 142000 | 8 weeks | Storage vendor | Database CPU has never passed 27%, so the processor has ample headroom and the timeouts point to storage. Guarantees under 1 ms. |
| OPT-02 | SQL Server Enterprise Edition, 16 cores | 118400 | 2 weeks | Software reseller | Removes all edition limits. Online index operations and full availability groups. |
| OPT-03 | Enlarge MCA-SQL01 to 24 vCPU and 384 GB RAM | 21600 | 3 weeks | Infrastructure team | More room for peak season. Includes eight further SQL Standard core licenses. Built to the same VM standard as today. |
| OPT-04 | Raise CKT-B from 1 to 2 Gbps | 27000 | 6 weeks | Tejas Metro Ethernet | Replication is running behind; the larger circuit doubles capacity. |
| OPT-05 | New fiber lateral into the north side of the building, separate route to a second point of presence | 71500 | 22 weeks | Valley Lightwave | Construction, permits and first-year service. No part of the route shared with CKT-A. |
| OPT-06 | Licensed fixed wireless internet, 200 Mbps, from the roof of Building 2 | 19800 | 6 weeks | RGV Microwave | Includes radio, routing so that our public addresses move to it automatically, cutover labor and first-year service. Internet access only; it is not a private line to Dallas. |
| OPT-07 | Second firewall at McAllen, high-availability pair | 34700 | 7 weeks | Infrastructure team | MCA-FW01 is a single unit. Includes cutover labor. |
| OPT-08 | Hardened backup repository in Dallas, 60 TB | 26900 | 5 weeks | Backup vendor | Own credentials outside the domain, retention lock of 14 to 30 days. Includes installation. |
| OPT-09 | Domain controller and DNS server in Dallas | 4800 | 2 weeks | Infrastructure team | Runs on existing Dallas hosts. Small charge for build and monitoring agent. |
| OPT-10 | Second translator processing engine, MCA-EDI01 | 9600 | 3 weeks | EDI vendor | Two documents in process at once. Includes 15-minute restart and labor. |
| OPT-11 | Continuous replication software for the order platform | 58000 | 9 weeks | Software reseller | Journal-based; recovery point of seconds. Replaces array replication. |
| OPT-12 | Recovery orchestration software | 22500 | 8 weeks | Software reseller | Runs the Dallas start-up steps without hand work. Vendor expects 30 minutes off the recovery time. |
| OPT-13 | Move order platform to public cloud | 410000 | 9 to 12 months | Cloud partner | Estimate only, first year. |
| OPT-14 | Third carrier internet circuit, 500 Mbps, standard installation | 14400 | 4 weeks | Border Broadband | Third carrier on our list. Enters by the existing building conduit, handhole HH-2207. |
| First-year cost covers purchase, installation and the first twelve months of any recurring charge or subscription. Quotations are firm to 30 April 2026 except OPT-13. |   |   |   |   |   |

**Sheet: Labor and rates**

| Labor charged to the Platform Improvement Allowance |   |   |
|---|---|---|
| Item | US\$ | Basis |
| Configuration change made in a Sunday maintenance window | 1850 | Per change. Not charged where the option price already includes labor. |
| Configuration change made in business hours by our own staff | 0 | Not charged |
| Dallas recovery test, full | 3600 | Per test |
| Replacement of VM hardware settings (power-off needed) | - | Treat as a change in a Sunday window. Allow 30 to 45 minutes. |

**Sheet: Change calendar**

| Change calendar, February to June 2026 |   |   |
|---|---|---|
| Period or date | Status | Remark |
| 2 February to 19 April | Seasonal freeze | See Schedule C, section 5 |
| Sunday 26 April, 00:00-04:00 | Open |   |
| Sunday 3 May, 00:00-04:00 | Open |   |
| Sunday 10 May | Closed | Mother's Day |
| Sunday 17 May, 00:00-04:00 | Open |   |
| Sunday 24 May | Closed | Memorial Day weekend |
| Sunday 31 May, 00:00-04:00 | Open | Last window before renewal date |
| Sundays from 7 June, 00:00-04:00 | Open |   |
| Earliest date for orders: Monday 16 March 2026, after the Client committee meeting of 12 March. |   |   |
