# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## After-Action\_A-2504\_Bryant\_Fork.docx

[Open the file](inputs/After-Action_A-2504_Bryant_Fork.docx) · Word document, 39 KB

Activation A-2504 \| Report date 30 October 2025 \| Author: Chidi Payne \| Reviewed with Danielle Wilson, IT manager, Bryant Fork Electric Cooperative

Distribution: Ruth Papadakis, Aaron Montgomery, Danielle Wilson. Not for release outside the membership.

#### 1. What happened

An intruder signed in to Bryant Fork's VPN on 19 August 2025 with a contractor's password. The account had no second factor. They stayed 23 days, became a domain administrator, copied 412 GB to a cloud storage provider, and on 11 September encrypted the virtual machines. Billing, outage management and the file server were down for six days. Electric service was not interrupted.

#### 2. Timeline

| **When**               | **What**                                                                               | **How we know**                                                                                         |
|------------------------|----------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| 19 Aug, 21:14          | First VPN sign-in with the contractor account                                          | Contractor's own mail alert. VPN log already gone                                                       |
| 20 to 27 Aug           | Remote desktop to four workstations. Scheduled task on BFE-SRV-03                      | Event logs on the four workstations                                                                     |
| 28 Aug, 22:40          | Password hashes read from memory on BFE-SRV-03                                         | Crash dump left in a temp folder                                                                        |
| 29 Aug                 | New account "svc-bkupadm" added to Domain Admins                                       | Domain controller log, recovered from backup                                                            |
| 4 to 6 Sep, nights     | 412 GB sent to one cloud storage provider with rclone. All of it over TCP 443, TLS 1.3 | Firewall session records (the last nine days were still there). rclone configuration file on BFE-SRV-03 |
| 9 Sep, 23:20           | Backup jobs deleted                                                                    | Backup server console                                                                                   |
| 11 Sep, 01:52          | Sign-in to BFE-VC1 (vCenter) as svc-bkupadm. vCenter trusts the Windows domain         | Screenshot by the intruder, left on a jump host                                                         |
| 11 Sep, 01:58 to 02:06 | SSH switched on at BFE-ESX1, ESX2 and ESX3. Sign-in as root                            | Inferred. Host logs were in memory and were lost at restart                                             |
| 11 Sep, 02:11          | All guests powered off. Datastore files encrypted by a program run in the ESXi shell   | File times on the datastores                                                                            |
| 11 Sep, 03:05          | Page to on-call: outage management not answering                                       | Page P-21                                                                                               |
| 11 Sep, 03:58          | Page acknowledged. Danielle Wilson pulls the internet circuit at 04:10                 | Phone record                                                                                            |
| 11 Sep, 07:40          | Team arrives with Kit 1                                                                | Visitor log                                                                                             |
| 13 Sep, 20:40          | Last image of the reference drives verified                                            | Kit log                                                                                                 |
| 17 Sep                 | Control network declared clean                                                         | Section 3.4                                                                                             |
| 23 Sep                 | Kit leaves site                                                                        |                                                                                                         |
| 26 Sep                 | Incident closed                                                                        |                                                                                                         |

#### 3. What slowed us down

##### 3.1 Imaging took 61 hours

We imaged sixteen drives: six laptops, two desktops, two HMIs pulled as a precaution, and the six drives from BFE-ESX2. Kit 1 has one two-lane imager from 2019 with no SAS connection. The SAS drives went one at a time through a borrowed server.

We also ran out of destination drives. The eight 4 TB drives in the kit were meant to hold two copies of a full job. They filled on the second day. Lauren drove to Springfield for more on the 12th.

##### 3.2 We could not open four of the laptops for three days

Their BitLocker recovery keys were stored in Active Directory. Both domain controllers were virtual machines on the encrypted hosts. We got the keys when the directory was rebuilt on the 16th.

##### 3.3 Logs were missing

The firewall keeps nine days. VPN records had rolled over. The ESXi hosts kept their logs in memory only. A syslog server existed, but it was a domain member and the intruder cleared it on 10 September.

##### 3.4 We could not prove the control network was clean

Nothing records traffic between the business and control networks. On the 12th we set up a capture on a mirror port of the business core switch. The switch reported 31% of mirrored packets dropped. We ended up checking eleven control-system hosts by hand, at the machine, with the dispatcher beside us. Dispatch ran on manual procedures for four days, until the 17th. Danielle Wilson's estimate of the extra crew cost is \$46,000.

##### 3.5 Nobody saw the alert until it was over

The first page was for an outage, not a security event. The antivirus on the guests logged nothing.

#### 4. Recommendations

These are the author's, for the 2026 tool purchase. They have not been costed.

| **No.** | **Recommendation**                                                            | **Reason given**                                                                                                                                                    |
|---------|-------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Full packet capture at every member's internet edge, before any other capture | We know how much left Bryant Fork but not what. Edge capture would have told us what left the building, and the members will have to notify customers on that basis |
| 2       | Endpoint protection with ransomware rollback on every server                  | Rollback would have undone the encryption at Bryant Fork in minutes and saved six days                                                                              |
| 3       | Thirty days of capture at every IT/OT boundary                                | Four days of manual dispatch while we proved a negative                                                                                                             |
| 4       | A log store the intruder cannot reach                                         | Section 3.3                                                                                                                                                         |
| 5       | Replace the imager and increase destination storage                           | 61 hours                                                                                                                                                            |
| 6       | Watch alerts around the clock                                                 | 53 minutes to acknowledge, and the host was already lost                                                                                                            |

## Board\_Resolution\_2025-31.pdf

[Open the file](inputs/Board_Resolution_2025-31.pdf) · PDF, 3 KB

```
Sequiota Shared Services Cooperative   |   Minutes book, Resolution 2025-31
Page 1
Board Resolution 2025-31
Sequiota Shared Services Cooperative
Regular meeting, Thursday 18 December 2025, Springfield, Missouri
Funding of incident response tools, 2026 to 2028
WHEREAS the members adopted Revision 3 of the Incident Response Service Commitments on 20 November 2025; and
WHEREAS the Bryant Fork incident showed that present tools cannot meet them; therefore be it
RESOLVED, that:
1. Up to $330,000 is authorized for tools and services for the incident desk. The amount covers all costs for the 36 months
from award, including subscriptions, support and one-time charges.
2. Ten percent of the authorized amount is held by the Treasurer against price and quantity changes. It is not to be committed
in the award.
3. Subscriptions, maintenance and support falling due in the second year, and again in the third, shall not exceed $62,000 in
either year.
4. This resolution adds no positions. The incident desk remains three analysts.
5. Any amount not committed at award stays in the capital fund. The Board will not consider a further request for this purpose
before the 2029 budget.
6. Sequiota is exempt from Missouri sales tax on these purchases. The certificate is on file with the Secretary.
7. The Finance Committee shall review the proposed award on 22 January 2026 and bring it to the Board on 29 January 2026.
Moved by the Treasurer, seconded, and carried by voice vote. Seven members present.
Attest
Jacqueline Dixon, Secretary
Jorge Padilla, Treasurer and Finance Committee chair
signed 18 December 2025
signed 18 December 2025
```

## Halvane\_Quote\_HQ-48817.pdf

[Open the file](inputs/Halvane_Quote_HQ-48817.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Halvane Security   |   HQ-48817
Page 1
Halvane Security
Quotation HQ-48817   22 December 2025   Valid to 27 February 2026
For: Sequiota Shared Services Cooperative, 2140 E. Chestnut Expressway, Springfield, MO 65802
Part
Description
Qty
Unit, per
year
Year
HV-SENTRY-C
Halvane Sentry Complete. Any workstation or server
640
$54
$34,560
HV-WATCH-247
Halvane Watch, managed response, 24 hours a day. Same
quantity as Sentry
640
$36
$23,040
Total per year
$57,600
Total, 36 months
$172,800
Billed yearly in advance. Price held 36 months. Quantity may be changed before order at the same unit price.
Minimum 500 endpoints. No setup charge.
What is included
Prevention, detection and response, file and memory collection, host isolation, 180 days of searchable telemetry,
and one-click ransomware rollback, which restores files changed by an encryptor on a protected Windows host.
Halvane Watch analysts confirm each high-severity alert and isolate the host for you. Median time from alert to
isolation across all customers in 2025 was 7 minutes.

--- page 2 of 2 ---
Halvane Security   |   HQ-48817
Page 2
Halvane Sentry: platform guide
Sensor release 11.2, December 2025
Operating systems
System
Sensor
What it does
Windows 11; Windows 10 22H2, LTSC 2021,
LTSC 2019
Full
Everything
Windows Server 2025, 2022, 2019, 2016
Full
Everything
Windows Server 2012 R2
Heritage sensor
Telemetry and alerts. Isolation, rollback and remote
collection need the full sensor
Windows 10 LTSB 2016, Windows 7, Server
2008 R2
Heritage sensor
Telemetry and alerts
macOS 13 and later
Full
Everything except rollback
Ubuntu 20.04 and later, RHEL 8 and 9
Full
Everything except rollback
VMware ESXi, vCenter appliance
None
Install the sensor in each guest
Connection
The sensor makes one outbound connection to the Halvane cloud on TCP 443. No inbound port is ever opened.
Isolated networks. Hosts with no internet route are supported through your own HTTP proxy. Give the sensor the
proxy address at install. It sends an HTTP CONNECT request and then runs its normal certificate-pinned TLS 1.3
session with the Halvane cloud. Exempt Halvane addresses from inspection on the proxy, or sensors will not
enroll.
With no route at all, the full sensor goes on blocking with its last policy. Telemetry is held on the host for 24 hours.
Managed response on sensitive hosts
Put hosts in an Advisory group and Halvane Watch will telephone instead of acting.
```

## IR\_Service\_Commitments\_Rev3.pdf

[Open the file](inputs/IR_Service_Commitments_Rev3.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Sequiota Shared Services Cooperative   |   IR Service Commitments, Revision 3
Page 1
Incident Response Service Commitments
Revision 3. Adopted by the member utilities 20 November 2025. In force from 1 January 2026.
1. Purpose
Sequiota Shared Services Cooperative ("Sequiota") keeps an incident desk for its seven member utilities. This document says
what the desk promises each of them before, during and after a cyber incident. Members planned their own controls around
these promises, so each one is to be read literally.
2. Mandatory and target commitments
A commitment marked M is mandatory. It may be changed only by a vote of the members at an annual meeting. The next is in
October 2026. A commitment marked T is a target. The General Manager may waive a target for up to twelve months, in
writing, giving the reason and what the members are left without.
A mandatory commitment is met when equipment, service and people together can perform it. Owning a tool that could do the
work under other conditions does not meet it.
3. The commitments
No.
Class
Commitment
SC-1
M
Business endpoints. Every workstation and server in service on a member's business network sends endpoint telemetry
to the desk, and the desk can collect files from it remotely, and memory too on Windows and Linux. Virtualization
hosts, vCenter appliances and network appliances are covered by SC-6 instead.
SC-2
M
Containment. Any endpoint covered by SC-1 can be isolated from the network, and will be isolated within 30 minutes
of a confirmed high-severity alert, at any hour on any day.
SC-3
M
Control-system endpoints. Every host in zones OT-L3 and OT-DMZ sends endpoint telemetry to the desk. Connection
and action on these hosts follow Appendix C.
SC-4
M
Boundary capture. Every packet crossing each link between a business network and a control network is recorded,
both directions, continuously, and kept 30 days. Recorded video may be left out where the camera recorder itself holds
the same footage for the same 30 days, and the exclusion is written into that site's capture plan.
SC-5
T
Edge capture. Every packet crossing each member's internet edge is recorded, both directions, continuously, and kept
14 days.
SC-6
M
Log retention. Firewall, VPN, authentication, hypervisor and vCenter logs from every member are kept 400 days in a
store that no administrator of a member's domain can alter or delete.
SC-7
M
On-site acquisition. Within 24 hours of arriving, one team makes a forensic image of each physical drive in the
reference load (Appendix B), in two copies, both verified by hash.
SC-8
T
Second site. The desk can meet SC-7 at two members at the same time.
4. Using and paying for tools
The desk selects tools. Members provide rack space, power, mirror ports on business switches and one virtual machine or
physical host in each OT-DMZ. Purchases follow the Board's funding resolution then in force.
5. Reporting
Each January the Director of Security Operations reports to the Finance Committee which commitments are met, which are
not, and what it would take to meet them.

--- page 2 of 3 ---
Sequiota Shared Services Cooperative   |   IR Service Commitments, Revision 3
Page 2
Appendix A. Terms
Term
Meaning
In service
On the network and used. Spare and retired machines are not in service.
Business network
Zone IT in the asset register.
Isolated
Cut off from every other host except the desk's own console or service.
Arriving
The minute the first team member signs in at the member's site.
Confirmed alert
An alert a person has looked at and judged to be real.
Appendix B. Reference load and field kit
The reference load is drawn from the Bryant Fork response in September 2025. It is the work one field kit must be able to do
in the time given in SC-7.
Machines
Drives in each
Drives
Capacity per drive
Total
6 business laptops
One M.2 NVMe SSD
6
1.0 TB
6.0 TB
2 business desktops
One SATA SSD
2
1.0 TB
2.0 TB
1 virtualization host
Six 10K SAS hard drives, 2.5 inch
6
2.4 TB
14.4 TB
2 operator HMIs
One SATA hard drive
2
0.5 TB
1.0 TB
Total
16
23.4 TB
A field kit is complete when it has: an imaging unit; adapters or cables for every drive interface in the reference load;
destination drives enough for both copies of the reference load; a field examination laptop with a collector that runs from
removable media; and a transit case. The two copies of any one source are never on the same destination drive.
Appendix C. Connecting to control networks
Agreed with the members' control-system integrators and dispatch supervisors.
Rule
Text
C-1
No host in OT-L3 or OT-L2 may hold a session with any system outside its own control network, except a host in its own
OT-DMZ.
C-2
A host in an OT-DMZ may open its own outbound session to a named business or vendor address on TCP 443. Nothing outside
may open a session inward.
C-3
Boundary links are monitored with network taps. Mirror sessions on control-system switches belong to the integrators, including
any that look free.
C-4
No third-party software is installed on OT-L2 hosts. Evidence from them is collected at the machine, with the field kit.
C-5
No tool, service or person outside the member may isolate, shut down, stop a process on or change a host in OT-DMZ, OT-L3 or
OT-L2 unless the dispatcher or plant operator on duty has agreed at the time.
C-6
Each control network is treated as separate. Gasconade Ridge has two.

--- page 3 of 3 ---
Sequiota Shared Services Cooperative   |   IR Service Commitments, Revision 3
Page 3
Appendix D. Revisions
Revision
Date
Change
1
March 2022
First issue
2
November 2023
400-day log retention. Appendix C added
3
20 November 2025
SC-2 from 4 hours to 30 minutes. SC-4 from 7 to 30 days. SC-5 and SC-8 added as targets.
Reference load replaced
```

## Incident\_Desk\_Records\_2024-2025.xlsx

[Open the file](inputs/Incident_Desk_Records_2024-2025.xlsx) · Excel workbook, 13 KB

**Sheet: Activations**

| Incident activations, 2024 and 2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every time a member declared an incident. Times are local. |   |   |   |   |   |   |   |
| Number | Member | Declared | Closed | On site | What it was | Kit used | Remarks |
| A-2401 | OCT | 2024-02-06 09:20 | 2024-02-08 17:00 | Yes | Business email compromise, two mailboxes | Kit 1 |   |
| A-2402 | UJW | 2024-03-19 13:05 | 2024-03-19 18:30 | No | Adware on lab PC | - | Handled by phone |
| A-2403 | NPE | 2024-05-13 07:45 | 2024-05-18 15:00 | Yes | Remote access tool on accounting laptop, spread to four hosts | Kit 1 | Chidi and Lauren on site |
| A-2404 | TCW | 2024-05-15 10:10 | 2024-05-20 12:00 | Yes | Payroll redirect, suspected keylogger | None | Kit at NPE until Saturday. Two laptops couriered to Springfield on the 18th. Member had already wiped a third and put it back in use. |
| A-2405 | FFE | 2024-08-27 15:30 | 2024-08-29 16:10 | Yes | Former employee, files copied to USB | Kit 1 |   |
| A-2406 | GRE | 2024-11-04 08:00 | 2024-11-06 19:00 | Yes | VPN account used from overseas | Kit 1 | No boundary capture. Control network cleared by hand, two days. |
| A-2501 | OCT | 2025-01-21 11:25 | 2025-01-21 16:00 | No | Phishing, credentials reset | - |   |
| A-2502 | BFE | 2025-04-08 14:50 | 2025-04-09 17:45 | Yes | Infostealer on field laptop | Kit 1 |   |
| A-2503 | NPE | 2025-06-17 09:05 | 2025-06-18 18:20 | Yes | Vendor remote session outside its window | Kit 1 | Drives SAS, read through the server itself, slow |
| A-2504 | BFE | 2025-09-11 03:05 | 2025-09-26 17:00 | Yes | Ransomware, see after-action report | Kit 1 | Kit on site to the 23rd |
| A-2505 | UJW | 2025-09-16 08:40 | 2025-09-22 16:00 | Yes | Billing server web shell | None | Kit at BFE. Arrived with a laptop and a USB drive. Server rebooted and patched by the hosting vendor on the 17th, before any image. |
| A-2506 | FFE | 2025-11-12 10:15 | 2025-11-12 15:40 | No | Lost phone | - |   |
| A-2507 | GRE | 2025-12-02 13:30 | 2025-12-04 17:00 | Yes | Contractor account misuse | Borrowed | Kit 1 imager retired 3 November after its bridge failed. Loan unit from Keelhaven. |

**Sheet: Alert pages 2025**

| High-severity alert pages, 2025 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One analyst on call at a time, one week in three (Drummond, Payne, Flores). Business hours are 08:00 to 17:00, Monday to Friday. |   |   |   |   |   |   |   |   |
| Page | Paged | Day | Hours | Acknowledged | Host isolated | Minutes to acknowledge | Minutes to isolate | Remarks |
| P-01 | 2025-01-09 10:14 | Thu | Business | 2025-01-09 10:20 | 2025-01-09 10:33 | 6 | 19 |   |
| P-02 | 2025-01-25 23:41 | Sat | After hours | 2025-01-26 00:19 | 2025-01-26 00:52 | 38 | 71 |   |
| P-03 | 2025-02-11 14:02 | Tue | Business | 2025-02-11 14:06 | 2025-02-11 14:18 | 4 | 16 |   |
| P-04 | 2025-02-19 02:16 | Wed | After hours | 2025-02-19 03:17 | 2025-02-19 03:50 | 61 | 94 |   |
| P-05 | 2025-03-02 16:35 | Sun | After hours | 2025-03-02 16:57 | 2025-03-02 17:16 | 22 | 41 |   |
| P-06 | 2025-03-13 09:48 | Thu | Business | 2025-03-13 09:51 | 2025-03-13 10:02 | 3 | 14 |   |
| P-07 | 2025-03-28 19:22 | Fri | After hours | 2025-03-28 19:33 | 2025-03-28 19:49 | 11 | 27 |   |
| P-08 | 2025-04-08 14:38 | Tue | Business | 2025-04-08 14:43 | 2025-04-08 15:00 | 5 | 22 |   |
| P-09 | 2025-04-20 04:07 | Sun | After hours | 2025-04-20 05:21 | 2025-04-20 06:05 | 74 | 118 |   |
| P-10 | 2025-05-06 21:55 | Tue | After hours | 2025-05-06 22:21 | 2025-05-06 22:44 | 26 | 49 |   |
| P-11 | 2025-05-14 11:30 | Wed | Business | 2025-05-14 11:37 | 2025-05-14 11:54 | 7 | 24 |   |
| P-12 | 2025-05-31 13:12 | Sat | After hours | 2025-05-31 13:45 | 2025-05-31 14:10 | 33 | 58 |   |
| P-13 | 2025-06-10 00:48 | Tue | After hours | 2025-06-10 01:40 | 2025-06-10 02:11 | 52 | 83 |   |
| P-14 | 2025-06-24 15:21 | Tue | Business | 2025-06-24 15:29 | 2025-06-24 15:46 | 8 | 25 |   |
| P-15 | 2025-07-04 18:09 | Fri | After hours | 2025-07-04 18:56 | 2025-07-04 19:39 | 47 | 90 |   |
| P-16 | 2025-07-16 10:57 | Wed | Business | 2025-07-16 11:01 | 2025-07-16 11:15 | 4 | 18 |   |
| P-17 | 2025-07-19 03:33 | Sat | After hours | 2025-07-19 04:31 | 2025-07-19 05:10 | 58 | 97 |   |
| P-18 | 2025-08-05 20:17 | Tue | After hours | 2025-08-05 20:26 | 2025-08-05 20:43 | 9 | 26 |   |
| P-19 | 2025-08-17 12:44 | Sun | After hours | 2025-08-17 13:13 | 2025-08-17 13:36 | 29 | 52 |   |
| P-20 | 2025-08-28 08:51 | Thu | Business | 2025-08-28 08:56 | 2025-08-28 09:11 | 5 | 20 |   |
| P-21 | 2025-09-11 03:05 | Thu | After hours | 2025-09-11 03:58 |   | 53 |   | Hosts already encrypted at acknowledgment |
| P-22 | 2025-09-28 22:26 | Sun | After hours | 2025-09-28 22:43 | 2025-09-28 22:55 | 17 | 29 |   |
| P-23 | 2025-10-07 13:40 | Tue | Business | 2025-10-07 13:46 | 2025-10-07 13:57 | 6 | 17 |   |
| P-24 | 2025-10-18 01:12 | Sat | After hours | 2025-10-18 01:56 | 2025-10-18 02:28 | 44 | 76 |   |
| P-25 | 2025-10-30 17:58 | Thu | After hours | 2025-10-30 18:11 | 2025-10-30 18:26 | 13 | 28 |   |
| P-26 | 2025-11-15 05:25 | Sat | After hours | 2025-11-15 06:31 | 2025-11-15 07:08 | 66 | 103 |   |
| P-27 | 2025-11-20 09:36 | Thu | Business | 2025-11-20 09:40 | 2025-11-20 09:51 | 4 | 15 |   |
| P-28 | 2025-12-06 23:03 | Sat | After hours | 2025-12-06 23:34 | 2025-12-07 | 31 | 57 |   |

**Sheet: Endpoint pilot**

| Endpoint product pilot, 1 to 19 December 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| Run by C. Payne. Same 20 steps against each product in the Springfield lab: Windows 11, Windows Server 2019 and 2022, Ubuntu 22.04, one ESXi 8.0 host. Lab network has open internet access. |   |   |   |   |   |
| Step | What was done | Technique | Halvane Sentry | Merrowin Endpoint Response | Ridgeback OnPrem |
| 1 | Valid VPN account, new device | T1078 | Alert | Alert | Telemetry only |
| 2 | PowerShell download cradle | T1059.001 | Alert | Alert | Alert |
| 3 | Run key persistence | T1547.001 | Alert | Alert | Alert |
| 4 | Scheduled task persistence | T1053.005 | Alert | Alert | Alert |
| 5 | LSASS memory read | T1003.001 | Alert | Alert | Alert |
| 6 | Kerberoasting | T1558.003 | Alert | Alert | Missed |
| 7 | Domain account discovery | T1087.002 | Alert | Telemetry only | Telemetry only |
| 8 | Browser credential theft | T1555.003 | Alert | Missed | Missed |
| 9 | DLL side-loading, signed binary | T1574.001 | Alert | Telemetry only | Missed |
| 10 | Rundll32 proxy execution | T1218.011 | Alert | Alert | Alert |
| 11 | Remote desktop, host to host | T1021.001 | Alert | Alert | Alert |
| 12 | PsExec service execution | T1569.002 | Alert | Alert | Alert |
| 13 | Remote support tool installed | T1219 | Alert | Alert | Alert |
| 14 | Security service stopped | T1562.001 | Alert | Alert | Alert |
| 15 | New domain administrator | T1136.002 | Alert | Alert | Alert |
| 16 | rclone to cloud storage | T1567.002 | Alert | Alert | Alert |
| 17 | Shadow copies deleted | T1490 | Alert | Alert | Alert |
| 18 | File encryption on a Windows server | T1486 | Telemetry only | Alert | Alert |
| 19 | SSH enabled on ESXi host, root login | T1021.004 | No agent | No agent | No agent |
| 20 | Guests powered off and datastore encrypted from the ESXi shell | T1486 | No agent | No agent | No agent |
| Function checks |   |   |   |   |   |
|   | Isolate host from console, Windows 11 |   | 12 seconds | 19 seconds | 15 seconds |
|   | Collect memory from a remote host (16 GB) |   | 9 min | 11 min | 14 min |
|   | Collect a chosen folder from a remote host |   | Yes | Yes | Yes |
|   | Processor load at idle, Windows Server 2019 |   | 1.8% | 1.1% | 0.9% |
|   | Not tried: older Windows releases, networks with no internet route, managed service response |   |   |   |   |

**Sheet: Imaging bench**

| Imaging bench, 8 to 18 December 2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Run by C. Payne on loan units. Rates are whole-drive averages per lane, in MB per second (1 MB = 1,000,000 bytes). |   |   |   |   |   |   |   |
| Unit | Source | Connection | Destination | Lanes running | Acquire (MB/s) | Verify (MB/s) | Remarks |
| KF-2 | 1 TB laptop NVMe | M.2 PCIe adapter | 8 TB HDD | 1 | 205 | 205 |   |
| KF-2 | 1 TB laptop NVMe | M.2 PCIe adapter | 7.68 TB SSD | 1 | 455 | 500 |   |
| KF-2 | 1 TB desktop SSD | SATA | 8 TB HDD | 1 | 205 | 205 |   |
| KF-2 | 1 TB desktop SSD | SATA | 7.68 TB SSD | 1 | 440 | 500 |   |
| KF-2 with SAS module | 2.4 TB 10K SAS | SAS | 8 TB HDD | 1 | 178 | 205 | Module fills bay 2 and bay 1 drops to verify only while it runs |
| KF-2 with SAS module | 2.4 TB 10K SAS | SAS | 7.68 TB SSD | 1 | 178 | 500 | Same |
| KF-4S | 1 TB laptop NVMe | M.2 PCIe adapter | 8 TB HDD | 4 | 205 | 205 | Four at once, each lane with its own pair of destination drives |
| KF-4S | 1 TB desktop SSD | SATA | 8 TB HDD | 4 | 205 | 205 |   |
| KF-4S | 2.4 TB 10K SAS | SAS | 8 TB HDD | 4 | 178 | 205 |   |
| KF-4S | 2.4 TB 10K SAS | SAS | 7.68 TB SSD | 4 | 178 | 500 |   |
| KF-4S | 500 GB HMI hard drive | SATA | 8 TB HDD | 2 | 112 | 205 |   |
| KF-4S | 1 TB laptop NVMe | M.2 PCIe adapter | 8 TB HDD, two lanes sharing one pair | 2 | 74 | 96 | Do not share destination drives between lanes |
| Every run wrote two copies at once, one to each drive of the pair, with compression off. Two copies did not slow either unit. |   |   |   |   |   |   |   |
| Verify is a separate pass after acquisition. Both copies are read back together and hashed. |   |   |   |   |   |   |   |
| Allow 20 minutes of hands-on time per source drive: photograph, label, pull, connect, start, paperwork. |   |   |   |   |   |   |   |
| Test drives were wiped lab drives loaded with sample office files. |   |   |   |   |   |   |   |

## Keelhaven\_Quote\_KQ-7730.pdf

[Open the file](inputs/Keelhaven_Quote_KQ-7730.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Keelhaven Forensics   |   KQ-7730
Page 1
Keelhaven Forensics
Quote KQ-7730   22 December 2025   Valid to 27 February 2026
Customer: Sequiota Shared Services Cooperative, 2140 E. Chestnut Expressway, Springfield, MO 65802
Suggested field kit
Part
Description
Qty
Unit
Amount
KF-2
Forensic imaging unit, two lanes
1
$3,980
$3,980
KF-2-SAS
SAS module for KF-2
1
$680
$680
KD-8H
Destination drive, 8 TB SATA hard drive
4
$215
$860
KA-M2
M.2 NVMe adapter
1
$145
$145
KL-36
Field laptop with Keelhaven Examine and Collector, licensed 36
months
1
$6,900
$6,900
KC-1
Transit case, foam cut to order
1
$480
$480
One kit
$13,045
Sized to your reference load of 23.4 TB in two copies, at the 2:1 image compression our customers usually see.
Estimated time for the load: 19 hours.
Other parts
Part
Description
Unit
KF-4S
Forensic imaging unit, four lanes, SATA and SAS on every lane
$9,850
KA-SAS
SAS cable for KF-4S, one per lane in use
$85
KD-7S
Destination drive, 7.68 TB SATA SSD
$690
KA-M2
M.2 NVMe adapter, one per lane in use
$145
All units carry a three-year warranty with firmware. No yearly charges. Freight included.

--- page 2 of 2 ---
Keelhaven Forensics   |   KQ-7730
Page 2
KF series imaging units: data sheet
KF-2
KF-4S
Source lanes
2
4
Source interfaces
SATA, USB 3.2. M.2 NVMe with KA-M2. SAS
with KF-2-SAS
SATA, SAS, USB 3.2. M.2 NVMe with KA-M2
Destination bays
4 SATA
8 SATA
Copies per source
1 or 2, written together
1 or 2, written together
Top speed per lane
Up to 550 MB/s
Up to 550 MB/s
Image formats
E01, Ex01, raw
E01, Ex01, raw
Hashes
MD5, SHA-1, SHA-256
MD5, SHA-1, SHA-256
Write blocking
All source lanes, in hardware
All source lanes, in hardware
KF-2-SAS fills source bay 2 and images one SAS drive at a time.
Not supported
Storage soldered to the main board. This includes tablets with eMMC and Apple computers with Apple silicon. Use
the Collector on the running machine, with the user's or administrator's password.
Collector
Runs from a USB drive with nothing installed. Takes memory, event logs, registry, file listings and chosen files.
Windows 7 and later, macOS 13 and later.
```

## Member\_Asset\_Inventory\_2026-01-07.xlsx

[Open the file](inputs/Member_Asset_Inventory_2026-01-07.xlsx) · Excel workbook, 73 KB

**Sheet: Inventory**

| Member asset inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 7 January 2026 from the asset register. Seven members. Read the Notes sheet before counting. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset tag | Member | Site | Hostname | Role | Type | Zone | Operating system | Release | Form | Storage | Disk GB | Drive interface | Encryption | Recovery key held in | Status |
| SQ-10401 | FFE | Headquarters | FFE-D015A | Accounting | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10402 | FFE | East district | FFE-D054A | Field crew | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10404 | FFE | Headquarters | FFE-DT-010 | Board room | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10407 | FFE | Headquarters | FFE-DT-011 | Management | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10408 | FFE | Headquarters | FFE-DT-013 | Board room | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10410 | FFE | Headquarters | FFE-DT-014 | Member services | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10413 | FFE | Headquarters | FFE-DT-015 | Accounting | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10414 | FFE | Headquarters | FFE-DT-018 | Member services | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10416 | FFE | Headquarters | FFE-DT-020 | Engineering | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10419 | FFE | East district | FFE-DT-021 | Accounting | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10420 | FFE | Headquarters | FFE-DT-022 | Board room | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10422 | FFE | East district | FFE-DT-023 | Dispatch office | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | None recorded | In service |
| SQ-10425 | FFE | East district | FFE-DT-025 | Meter shop | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10426 | FFE | East district | FFE-DT-026 | Accounting | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10428 | FFE | Headquarters | FFE-DT-027 | Warehouse | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10431 | FFE | Headquarters | FFE-DT-028 | Engineering | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10432 | FFE | East district | FFE-DT-029 | Accounting | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | None recorded | In service |
| SQ-10434 | FFE | East district | FFE-DT-030 | Field crew | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10437 | FFE | East district | FFE-DT-031 | Dispatch office | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10438 | FFE | Headquarters | FFE-DT-032 | Warehouse | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | None recorded | In service |
| SQ-10440 | FFE | Headquarters | FFE-DT-033 | Training room | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10443 | FFE | Headquarters | FFE-DT-035 | Engineering | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10444 | FFE | East district | FFE-DT-036 | Accounting | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10446 | FFE | East district | FFE-DT-038 | Meter shop | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | None | - | In service |
| SQ-10449 | FFE | East district | FFE-DT-039 | Field crew | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | None | - | In service |
| SQ-10450 | FFE | East district | FFE-DT-041 | Engineering | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | SATA SSD | 512 | SATA 2.5 | None | - | In service |
| SQ-10452 | FFE | Headquarters | FFE-DT-042 | Field crew | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10455 | FFE | East district | FFE-DT-043 | Engineering | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10456 | FFE | East district | FFE-DT-046 | Warehouse | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10458 | FFE | East district | FFE-DT-047 | Training room | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10461 | FFE | Headquarters | FFE-DT-048 | Meter shop | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10462 | FFE | East district | FFE-DT-050 | Meter shop | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | None recorded | In service |
| SQ-10464 | FFE | East district | FFE-DT-051 | Engineering | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | None recorded | In service |
| SQ-10467 | FFE | East district | FFE-DT-053 | Training room | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10468 | FFE | East district | FFE-DT-054 | Field crew | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10470 | FFE | East district | FFE-DT-057 | Field crew | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10473 | FFE | East district | FFE-DT-058 | Engineering | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10474 | FFE | Headquarters | FFE-DT-059 | Board room | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10476 | FFE | East district | FFE-DT-061 | Engineering | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | None recorded | In service |
| SQ-10479 | FFE | Headquarters | FFE-DT-063 | Accounting | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10480 | FFE | East district | FFE-DT-064 | Dispatch office | Workstation | IT | Windows 10 Pro | 22H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10482 | FFE | Headquarters | FFE-DT-066 | Engineering | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10485 | FFE | Headquarters | FFE-DT-068 | Engineering | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10486 | FFE | Headquarters | FFE-DT-069 | Engineering | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10488 | FFE | East district | FFE-DT-071 | Dispatch office | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10491 | FFE | Headquarters | FFE-DT-073 | Training room | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10492 | FFE | East district | FFE-DT-075 | Warehouse | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10494 | FFE | East district | FFE-DT-076 | Member services | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10497 | FFE | East district | FFE-DT-077 | Accounting | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | NVMe SSD | 512 | M.2 PCIe | BitLocker | Active Directory | In service |
| SQ-10498 | FFE | East district | FFE-DT-078 | Engineering | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10500 | FFE | Headquarters | FFE-DT-080 | Warehouse | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | BitLocker | None recorded | In service |
| SQ-10503 | FFE | East district | FFE-DT-082 | Dispatch office | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10504 | FFE | East district | FFE-DT-083 | Training room | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | NVMe SSD | 1000 | M.2 PCIe | None | - | In service |
| SQ-10506 | FFE | East district | FFE-DT-084 | Warehouse | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10509 | FFE | East district | FFE-DT-086 | Field crew | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10510 | FFE | Headquarters | FFE-DT-087 | Dispatch office | Workstation | IT | Windows 11 Pro | 23H2 | Desktop | SATA SSD | 512 | SATA 2.5 | BitLocker | Active Directory | In service |
| SQ-10512 | FFE | East district | FFE-DT-088 | Training room | Workstation | IT | Windows 11 Pro | 24H2 | Desktop | SATA SSD | 1000 | SATA 2.5 | BitLocker | Active Directory | In service |

… (641 more rows and more columns in the original file)

**Sheet: Notes**

- Asset register notes (L. Flores, 7 January 2026)
- Each line is a record, not always a machine. When a computer is re-imaged under a new name the old record stays until the quarterly clean-up. The serial number identifies the machine.
- Status: "In service" = on the network and used. "Spare" = powered off in a cabinet. "Retired" = out of use, waiting for disposal.
- Zone: IT = business network. OT-DMZ = level 3.5, between the business and control networks. OT-L3 = control-system servers and engineering workstations. OT-L2 = operator panels and HMIs.
- Virtual machines have their own line. The host they run on has its own line too.
- Disk GB is the usable volume for array-backed machines, except virtualization hosts, where it is the total of the physical drives (six 2.4 TB 10K SAS drives in every host we have).
- "Recovery key held in" is what the member could show us. "Active Directory" means the key is stored in that member's own domain and nowhere else.
- Network switches, radios, RTUs and PLCs are kept in a different register and are not listed here.
- Last count passed to vendors for quoting was 640, taken from the March 2025 register.

**Sheet: Members**

| Members served |   |   |   |
|---|---|---|---|
| Codes used in all desk records |   |   |   |
| Code | Member | Contact for the desk | Drive time from Springfield (min) |
| FFE | Finley Fork Electric Cooperative | IT help line | 35 |
| NPE | Niangua Prairie Electric Cooperative | IT help line | 70 |
| GRE | Gasconade Ridge Electric Cooperative | IT help line | 95 |
| TCW | Turnback Creek Public Water Supply District | Keisha Munoz, operations | 45 |
| BFE | Bryant Fork Electric Cooperative | Danielle Wilson, IT manager | 110 |
| UJW | Upper James Regional Water District | Plant duty phone | 30 |
| OCT | Osage Crossing Telephone Cooperative | Network operations | 80 |

## Member\_Link\_Survey\_Dec2025.xlsx

[Open the file](inputs/Member_Link_Survey_Dec2025.xlsx) · Excel workbook, 11 KB

**Sheet: OT boundaries**

| IT/OT boundary links |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per link between a member's business network and its control network. Averages are 28 days, 10 November to 7 December 2025, from firewall counters. |   |   |   |   |   |   |   |   |   |   |   |   |
| Link | Member | Site | Where | Link speed | Media as found | Connector | Average into OT (Mbps) | Average out of OT (Mbps) | Busiest minute, both ways (Mbps) | Mirror (SPAN) sessions | Visited | Remarks |
| B1 | FFE | Headquarters | FFE-FW2 to SCADA core switch | 1 Gbps | Copper, Cat 6 | RJ45 | 3.1 | 10.9 | 118 | 2 of 2 in use (integrator) | 2025-12-09 | Tap shelf space in rack 3 |
| B2 | NPE | Headquarters | NPE-FW2 to SCADA core switch | 1 Gbps | Fiber, OS2 9/125 (yellow jacket) | LC duplex | 4.4 | 52.6 | 164 | 1 of 2 in use | 2025-12-11 | Camera backhaul shares this link, see Traffic make-up |
| B3 | GRE | Headquarters | GRE-FW2 to SCADA core switch | 1 Gbps | Fiber, OS2 9/125 (yellow jacket) | LC duplex | 6.2 | 15.8 | 141 | 2 of 2 in use (integrator) | 2025-12-16 | Run between buildings, 340 m |
| B4 | GRE | Backup control center | GRE-FW3 to backup SCADA switch | 1 Gbps | Fiber, OM3 50/125 (aqua jacket) | LC duplex | 2.3 | 3.7 | 52 | None, unmanaged switch | 2025-12-16 | Own control network. Reaches headquarters only through the business WAN |
| B5 | TCW | Plant and office | TCW-FW2 to plant switch | 1 Gbps | Copper, Cat 6 | RJ45 | 2.6 | 6.4 | 77 | None, unmanaged switch | 2025-12-08 |   |
| B6 | BFE | Headquarters | BFE-FW2 to SCADA core switch | 1 Gbps | Fiber, OM3 50/125 (aqua jacket) | LC duplex | 5.5 | 82.5 | 207 | 1 of 2 in use | 2025-12-10 | Camera backhaul shares this link, see Traffic make-up |
| B7 | UJW | Plant and office | UJW-FW2 to plant switch | 1 Gbps | Fiber, OS2 9/125 (yellow jacket) | LC duplex | 3 | 8 | 83 | 1 of 2 in use | 2025-12-08 | Plant building is across the road |
| OCT has no control network and no boundary link. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Traffic make-up**

| Traffic make-up at each boundary link |   |   |   |   |
|---|---|---|---|---|
| Same 28 days. Both directions added together. |   |   |   |   |
| Link | Member | Class | Average (Mbps) | Remarks |
| B1 | FFE | DNP3 polling and control | 4.6 |   |
| B1 | FFE | Historian replication | 6.9 |   |
| B1 | FFE | Patch, time and file transfer | 1.6 |   |
| B1 | FFE | Remote access sessions | 0.9 |   |
| B2 | NPE | DNP3 polling and control | 5.2 |   |
| B2 | NPE | Historian replication | 9.8 |   |
| B2 | NPE | Patch, time and file transfer | 2.9 |   |
| B2 | NPE | Remote access sessions | 1.1 |   |
| B2 | NPE | Video, VLAN 61 | 38 | 11 substation cameras (H.265) to recorder NPE-NVR1 on the business side. On the 11 December visit the oldest footage on the recorder was from 27 November. |
| B3 | GRE | DNP3 polling and control | 7.7 |   |
| B3 | GRE | Historian replication | 10.4 |   |
| B3 | GRE | Patch, time and file transfer | 2.5 |   |
| B3 | GRE | Remote access sessions | 1.4 |   |
| B4 | GRE | DNP3 polling and control | 3.1 |   |
| B4 | GRE | Historian replication | 2.2 |   |
| B4 | GRE | Patch, time and file transfer | 0.7 |   |
| B5 | TCW | Modbus TCP | 2.8 |   |
| B5 | TCW | Historian replication | 4.4 |   |
| B5 | TCW | Patch, time and file transfer | 1.2 |   |
| B5 | TCW | Remote access sessions | 0.6 |   |
| B6 | BFE | DNP3 polling and control | 5.6 |   |
| B6 | BFE | Historian replication | 8.3 |   |
| B6 | BFE | Patch, time and file transfer | 2 |   |
| B6 | BFE | Remote access sessions | 1.1 |   |
| B6 | BFE | Video, VLAN 240 | 71 | 18 substation cameras (H.265) to recorder BFE-NVR1 on the business side. On the 10 December visit the oldest footage on the recorder was from 26 October. |
| B7 | UJW | Modbus TCP | 3.3 |   |
| B7 | UJW | Historian replication | 5.6 |   |
| B7 | UJW | Patch, time and file transfer | 1.5 |   |
| B7 | UJW | Remote access sessions | 0.6 |   |

**Sheet: Internet edges**

| Internet edge links |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Averages are the same 28 days. Encrypted share is TLS, QUIC and VPN as a percentage of bytes. |   |   |   |   |   |   |   |   |
| Member | Site | Circuit | Average in (Mbps) | Average out (Mbps) | Busiest minute, both ways (Mbps) | Encrypted share | Mirror port free | Remarks |
| FFE | Headquarters | 500 Mbps fiber | 196 | 44 | 540 | 89% | Yes |   |
| NPE | Headquarters | 500 Mbps fiber | 171 | 39 | 498 | 88% | Yes |   |
| GRE | Headquarters | 1 Gbps fiber | 268 | 62 | 810 | 91% | Yes | Both districts and the backup center leave through here |
| TCW | Plant and office | 200 Mbps cable | 49 | 11 | 186 | 86% | Yes |   |
| BFE | Headquarters | 500 Mbps fiber | 152 | 38 | 473 | 90% | Yes |   |
| UJW | Plant and office | 200 Mbps cable | 57 | 13 | 192 | 87% | Yes |   |
| OCT | Central office | 2 x 1 Gbps fiber | 505 | 135 | 1490 | 92% | Yes | Company traffic only. Subscriber traffic does not pass here |

**Sheet: Log volume**

| Log volume, uncompressed |   |   |   |   |   |
|---|---|---|---|---|---|
| Average GB per day over the same 28 days, counted at each member's syslog relay. |   |   |   |   |   |
| Member | Firewall | Authentication (domain controllers) | VPN | Hypervisor and vCenter | Kept now |
| FFE | 4.6 | 1.6 | 0.2 | Not forwarded today, not measured | 30 days on the firewall |
| NPE | 3.7 | 1.3 | 0.2 | Not forwarded today, not measured | 14 days on the firewall |
| GRE | 5.7 | 2.1 | 0.3 | Not forwarded today, not measured | 60 days on a member server |
| TCW | 1.4 | 0.4 | 0.1 | Not forwarded today, not measured | 7 days on the firewall |
| BFE | 3.5 | 1.3 | 0.2 | Not forwarded today, not measured | 9 days on the firewall |
| UJW | 1.5 | 0.5 | 0.1 | Not forwarded today, not measured | 7 days on the firewall |
| OCT | 7.4 | 2.1 | 0.3 | Not forwarded today, not measured | 90 days on a member server |

## Merrowin\_Quote\_MQ-20931-B.pdf

[Open the file](inputs/Merrowin_Quote_MQ-20931-B.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Merrowin, Inc.   |   MQ-20931-B
Page 1
Merrowin, Inc.
Quote MQ-20931-B   6 January 2026   Good through 28 February 2026
Customer: Sequiota Shared Services Cooperative, 2140 E. Chestnut Expressway, Springfield, MO 65802
SKU
Description
Qty
Unit
Extended
MER-WS-1Y
Merrowin Endpoint Response, workstation, per year
500
$46
$23,000
MER-SV-1Y
Merrowin Endpoint Response, server operating system, per year
140
$92
$12,880
MER-MR-1Y
Managed Response, 24 x 7, per endpoint of either kind, per year
640
$31
$19,840
Yearly total
$55,720
MER-ONB
Managed Response setup, once
1
$3,200
$3,200
Options, not in the totals above
SKU
Description
Unit
MER-RLY
Merrowin Relay, software, once, per relay. Support included while endpoint licenses are
current
$1,450
MER-LL-1Y
Merrowin Log Lake. Third-party log storage, 365 days, per GB per day taken in, per year.
365 days is the longest period offered
$395
Terms: billed at the start of each year. Unit prices fixed for 36 months. Quantities may be adjusted before
signature. Minimum 250 endpoints. License each operating system instance, physical or virtual.

--- page 2 of 2 ---
Merrowin, Inc.   |   MQ-20931-B
Page 2
Merrowin Endpoint Response: technical summary
Supported systems
System
Agent
Isolation
Remote files and memory
Windows 11; Windows 10 22H2, LTSC 2019, LTSC
2021
8.4
Yes
Yes
Windows Server 2016, 2019, 2022, 2025
8.4
Yes
Yes
Windows Server 2012 R2; Windows 10 LTSB 2016
7.9 Long Life
Yes
Yes
Windows 7 SP1, with SHA-2 updates
7.9 Long Life
Yes
Files only
macOS 13 and later
8.4
Yes
Files only
RHEL 8 and 9; Ubuntu 20.04 and later
8.4
Yes
Yes
VMware ESXi; vCenter appliance
No agent
-
-
Agent 7.9 Long Life receives updates and detection content until 30 June 2027. It stops reporting on that date.
Merrowin Relay
For networks that may not reach the internet. The relay runs on a Windows Server 2016 or later host that you
provide. Agents connect to the relay on TCP 8443 and to nothing else. The relay ends those connections, writes
the telemetry to disk, and sends it on over a separate connection that it opens itself on TCP 443. Instructions from
the console are fetched by the relay and handed to agents when they next check in. A relay holds 72 hours of
telemetry for 200 agents. One relay serves one network.
Managed Response
Merrowin analysts watch your tenant at all hours. Median time from alert to isolation in 2025 was 11 minutes. What
they may do is set for each group of hosts:
Authority
Meaning
Full
Analysts isolate, stop processes and quarantine files, then tell you. New groups start at this setting
Ask First
Analysts call your contact. With no answer in 15 minutes they isolate
Notify Only
Analysts call your contact and take no action
Collection
From the console: single files, folders, event logs, a triage set, or full memory. Full-disk images are not offered.
```

## Ridgeback\_Proposal\_RB-1162.pdf

[Open the file](inputs/Ridgeback_Proposal_RB-1162.pdf) · PDF, 3 KB

```
Ridgeback Software   |   RB-1162
Page 1
Ridgeback Software
Proposal RB-1162   19 December 2025   Open until 28 February 2026
Prepared for: Sequiota Shared Services Cooperative, 2140 E. Chestnut Expressway, Springfield, MO 65802
Ridgeback OnPrem is endpoint detection and response that stays inside your walls. You own the licenses. Nothing
is sent to a cloud.
Item
Description
Qty
Unit
Amount
RB-AG-P
Ridgeback agent, perpetual license, any operating system
listed below
640
$62
$39,680
RB-CON-P
Ridgeback console, perpetual license, runs on your server
1
$3,900
$3,900
RB-MNT
Maintenance, years 2 and 3, each year, 20% of license price
2 years
$8,716
$17,432
36-month total
$61,012
First-year maintenance is included. Quantities may be revised before order.
Coverage
Windows 7 SP1 and later. Windows Server 2008 R2 and later. Ubuntu 18.04 and later, RHEL 7 and later. macOS
13 and later. No agent is offered for VMware ESXi or the vCenter appliance. All Windows and Linux systems get
the same functions: telemetry, alerts, isolation, and file and memory collection. On macOS, all but memory
collection.
Architecture
Each agent needs a direct network path to its console. A network that cannot reach the console needs a console
of its own. Consoles do not exchange data. Alerts leave a console by email or syslog.
Response
Isolation takes one click, or can be tied to a rule. Your analysts review alerts and decide. Ridgeback support is
open 07:00 to 19:00 Central, Monday to Friday, for product questions. We do not offer a monitoring service.
Automatic isolation rules are off by default. Customers who turned them on in 2025 reported that about 1 isolation
in 6 was a false alarm.
```

## Tarnfield\_Quote\_TQ-2291\_r2.pdf

[Open the file](inputs/Tarnfield_Quote_TQ-2291_r2.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Tarnfield Networks   |   TQ-2291 r2
Page 1
Tarnfield Networks
Quotation TQ-2291, revision 2   5 January 2026   Valid to 28 February 2026
For: Sequiota Shared Services Cooperative, 2140 E. Chestnut Expressway, Springfield, MO 65802
Base quotation
Part
Description
Qty
Unit
Amount
PC-210
Packet capture appliance, 10.8 TB
7
$6,450
$45,150
TP-M50
Optical tap, 1G, multimode 50/125, LC
7
$420
$2,940
LK-24
LogKeep retention-locked log store, 24 TB
1
$13,800
$13,800
Equipment
$61,890
SUP-14
Support, years 2 and 3, each year, 14% of appliance, shelf and
LogKeep price
2 years
$8,253
$16,506
Base total, 36 months
$78,396
Option B: internet edge capture
Adds 14 days of full capture at all seven internet edges, fed from free mirror ports. Sized with our retention planner
from the averages Sequiota supplied.
Part
Description
Qty
Unit
Amount
EX-24
Expansion shelf, 24 TB. FFE, NPE, GRE, BFE, OCT
5
$3,400
$17,000
PC-210
Packet capture appliance for OCT
1
$6,450
$6,450
SUP-14
Support, years 2 and 3
2 years
$3,283
$6,566
Option B total, 36 months
$30,016
Other parts at the same terms
Part
Description
Unit
PC-420
Packet capture appliance, 36 TB, 10G ports
$14,900
EX-24
Expansion shelf, 24 TB usable. Up to four on a PC-210 or PC-420
$3,400
TP-C1
Copper tap, 1G, RJ45. Link stays up if tap power fails
$390
TP-M50
Optical tap, 1G, multimode 50/125, LC. Needs no power
$420
TP-S09
Optical tap, 1G, single-mode 9/125, LC. Needs no power
$420
SFP-T
1000BASE-T module, RJ45
$42
SFP-SX
1000BASE-SX module, multimode
$38
SFP-LX
1000BASE-LX module, single-mode
$48
First-year support and freight are included. Taps and modules carry a three-year warranty and no support charge.
Quantities and parts may be changed before order.

--- page 2 of 2 ---
Tarnfield Networks   |   TQ-2291 r2
Page 2
PC series capture appliances: data sheet
PC-210
PC-420
Usable capacity, after RAID and index
10.8 TB
36 TB
Capture ports
Four 1G SFP cages
Four 1G SFP and two 10G SFP+
cages
Sustained write to disk
1 Gbps
5 Gbps
Expansion
Up to four EX-24
Up to four EX-24
Modules supplied
None. Order to suit the link
None. Order to suit the link
Filters
By VLAN, address, port or protocol,
per capture port
Same
1 TB = 1,000,000,000,000 bytes. When a disk set fills, the oldest packets are overwritten.
Retention planner: PC-210, days kept
Average, both directions
PC-210
PC-210 with one EX-24
15 Mbps
200 days
644 days
30 Mbps
100 days
322 days
60 Mbps
50 days
161 days
90 Mbps
33 days
107 days
250 Mbps
12 days
39 days
650 Mbps
5 days
15 days
Planner figures use our standard 3:1 in-line compression.
Taps
Every Tarnfield tap has two monitor outputs, one for each direction of the link. Each output goes to its own capture
port. The appliance joins the two directions by time stamp. Output connectors match the tap: RJ45 on TP-C1, LC
on TP-M50 and TP-S09.
LogKeep LK-24
Takes syslog over TLS and Windows event forwarding from any number of sources. 24 TB usable, measured on
logs as received, before compression. Retention is set per source, and once set it cannot be shortened by any
account, including ours. Accounts are local to the appliance and use hardware tokens. It cannot be joined to a
domain. Up to 50 alert rules, sent by email or text message.
For planning where logs are not yet collected, allow 0.4 GB per day for each ESXi host and 0.6 GB per day for
each vCenter.
```

## Vendor\_Answers\_2026-01-09.eml

[Open the file](inputs/Vendor_Answers_2026-01-09.eml) · email, 3 KB

```
From: Lauren Flores <lflores@sequiotashared.coop>
To: Ethan Drummond <edrummond@sequiotashared.coop>
Cc: Chidi Payne <cpayne@sequiotashared.coop>
Date: Fri, 09 Jan 2026 16:47:12 -0600
Subject: Vendor answers, all in one place

Ethan,

Every vendor has now answered the questions we sent on the 5th. I pasted the answers as they came and added nothing. Quotes are in the folder.

Lauren


--- Halvane Security, sales engineering, 7 January ---

Q. Our control networks have no internet access. Can you cover them?
A. Yes, fully supported, and you need buy nothing extra. Put any standard HTTP proxy in the DMZ and point the sensors at it. Traffic is outbound only on 443, so the control network is never exposed. We have utilities running this way today.

Q. Do you cover Windows Server 2012 R2?
A. Yes, with the Heritage sensor, at the same price.

Q. Would you have stopped what happened at Bryant Fork?
A. Sentry detects and rolls back all the major ransomware families on protected Windows hosts. In the summary you sent, the file server, billing server and domain controllers were all Windows.


--- Merrowin, presales, 8 January ---

Q. Can we buy Managed Response for the business machines only, and leave the control-system hosts out of it?
A. No. It is switched on for the whole tenant and every license in the tenant carries it. You could open a second tenant for the control systems without it, but the 250 minimum applies to each tenant.

Q. Is there a limit on groups with different authority settings?
A. No limit.

Q. Will Managed Response act on logs from other products, such as firewalls or vCenter?
A. Only if they are in Log Lake.

Q. Any discount for a three-year prepayment?
A. Not this quarter.


--- Ridgeback Software, 6 January ---

Q. Who watches the alerts at night?
A. You do. Most customers our size of deal have an on-call rotation.

Q. Can one console cover a business network and an isolated control network?
A. Only if the agents can reach it. Otherwise put a console in each. The price is the same for each console.


--- Tarnfield Networks, 8 January ---

Q. Where does the 3:1 in the retention planner come from?
A. It is the average from our test lab, replaying file server, database, print and web traffic between office machines. Your mileage will vary but it has been a good planning number for us.

Q. Is Option B sized with the same 3:1?
A. Yes, using the edge averages in your survey and sharing each PC-210 with the boundary link.

Q. Does the base quotation assume anything about the boundary links?
A. One PC-210 and one tap each. We had the averages but not the cable types, so we put multimode throughout. Swap them as needed.

Q. Can we filter out traffic before it is written?
A. Yes, by VLAN, per port. Filtered packets are gone for good.


--- Keelhaven Forensics, 7 January ---

Q. Where do the 2:1 and the 19 hours come from?
A. 2:1 is the median of images our customers sent in for a 2023 survey, mostly office desktops. The 19 hours takes data sheet speed on both lanes.

Q. If we use the KF-2 with the SAS module, can the other bay image at the same time?
A. No. While the module is imaging, bay 1 can only verify.

Q. Do you take back or exchange used destination drives?
A. No.
```
