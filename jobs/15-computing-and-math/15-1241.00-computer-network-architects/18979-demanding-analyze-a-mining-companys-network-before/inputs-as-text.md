# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-04\_Baker\_renewal\_proposal.eml

[Open the file](inputs/2026-03-04_Baker_renewal_proposal.eml) · email, 2 KB

```
From: Dakota Baker <dakota.baker@laurentianpl.com>
To: Leilani Carroll <leilani.carroll@birchnarrowsmining.com>
Cc: Susan Lynch <susan.lynch@birchnarrowsmining.com>, Lars Moretti <lars.moretti@laurentianpl.com>
Date: Wed, 04 Mar 2026 15:42:11 -0600
Subject: Renewal LFS-Q-26-0417, what we changed and why

Leilani,

Order form is attached. Same 36 months as last time, installation waived. I went line by line with the NOC and the portal. Short version:

- Pit to 500M. Portal shows room, but Lars tested the line on Sunday and got 36 Mbps on a single copy. The crew has been patient long enough.
- Chicago to 1000M. Replication has been running past 06:00 most nights. Twice the circuit should roughly halve the time.
- Lab to 300M. The circuit sat at 95% for most of February.
- Rail shop to 200M. The portal does not show a full line, but Jacqueline has had the same complaint open since September and this is an inexpensive way to take it off the table.
- Dock diverse line comes out. It has carried nothing for two years apart from 17 February, and that day the dock ran on it for nine hours without a single complaint, so you also know 100M is plenty if you would rather keep it. I would drop it and put the money toward the pit.
- Hub stays at 2 x 1G. Both links together ran at 57% in February.
- Plant stays at 300M. It is at 11%. Lars thinks the HMI trouble is the server.
- Everything else renews as is.

Monthly goes from $16,270 to $18,630. The pricing holds until 31 March. After that I have to requote on the new rate card, which is higher.

Dakota

Dakota Baker
Senior Account Manager, Laurentian Fiber Services
Laurentian Power & Light, Duluth
```

## BNM-NET-STD-07\_rev4\_WAN\_capacity\_standard.docx

[Open the file](inputs/BNM-NET-STD-07_rev4_WAN_capacity_standard.docx) · Word document, 39 KB

| **Document** | **BNM-NET-STD-07**                          |
|--------------|---------------------------------------------|
| Revision     | 4, effective 12 January 2026                |
| Owner        | Susan Lynch, Network Engineering            |
| Approved     | Leilani Carroll, Director of Infrastructure |

#### 1. Scope

Every carrier circuit and carrier port that BNM pays for. LAN, the plant microwave and the pit radio network are covered by STD-05 and STD-09.

#### 2. How load is measured

2.1 Load is the 95th percentile of 5-minute average rates, 24 hours a day, every day, in the direction with the higher figure.

2.2 Load for sizing is taken from the busiest calendar month in the most recent 24 months, not from the month in which the review happens to fall.

2.3 Utilization is load divided by the committed rate we pay for.

#### 3. Growth

3.1 Organic growth is the change in load between the busiest month and the same month one year earlier, compounded yearly.

3.2 Committed projects (status Approved or In progress in Appendix A) are added on top, at full rate, from their go-live date. Deferred and unfunded projects are not counted.

3.3 The sizing point for a contract is the last autumn peak (October or November) that falls inside its term.

#### 4. Limits

4.1 Normal operation: load at the sizing point does not exceed 80% of committed rate.

4.2 Single failure: with any one circuit, or any one link of a bundle, out of service, what remains carries the load at the sizing point at no more than 100% of committed rate. Bulk and Video may be left out of this test. Operations, Business and Voice may not.

4.3 We buy the smallest rate-card tier that meets 4.1 and 4.2. A circuit that could meet both on a smaller tier is reduced at the next renewal.

4.4 Circuits serving a closed location are disconnected at the next renewal.

#### 5. Traffic classes

| **Class**  | **What is in it**                                               |
|------------|-----------------------------------------------------------------|
| Voice      | Desk phones, dispatch radio gateway                             |
| Operations | HMI, historian, MES, ship loader control, fleet dispatch, pumps |
| Business   | Email, web, Teams, file shares, work orders                     |
| Video      | Fixed cameras. Recorders at the camera hold 72 h and backfill   |
| Bulk       | Array replication, backups, one-off migrations                  |

#### 6. Data protection jobs on the WAN

6.1 Array replication, Embarrass plant server room (10.42.20.15) to Elk Grove (10.46.8.15). Nightly, starts 20:00, must finish by 06:00 so that the DR copy is never more than one shift old at morning handover. Owner Christina Nunez. One job, one connection, all volumes in sequence.

6.2 Nightly changed data has been growing about 18% a year. C. Nunez expects that to hold through 2029. Use 18% for this job in place of section 3.1.

6.3 Plant night crews run the same control systems as the day crews. Nothing scheduled overnight may push the plant circuit past the limit in 4.1.

#### 7. Records

The carrier portal is the record of load. BNM keeps its own copy of monthly figures.

#### Appendix A. Project register, WAN column (extract, 6 March 2026)

| **No.** | **Project**                                                                          | **Site**   | **WAN effect**                               | **Go-live**       | **Status**  |
|---------|--------------------------------------------------------------------------------------|------------|----------------------------------------------|-------------------|-------------|
| P-211   | Coleraine archive to Duluth NAS. One-time copy of core scans, rsync                  | Lab        | about 15 TB once, as fast as the line allows | 10 to 26 Feb 2026 | Complete    |
| P-198   | Aurora warehouse consolidation into Embarrass                                        | Aurora     | Site vacated                                 | 29 Aug 2025       | Complete    |
| P-223   | Ore dock cameras, 36 fixed H.265 units at 4 Mbps constant each, recorded at Lake Ave | Ore Dock 7 | to hub, continuous                           | Aug 2026          | Approved    |
| P-224   | Ore dock cameras phase 2, 48 more units                                              | Ore Dock 7 | to hub, continuous                           | 2028              | Unfunded    |
| P-230   | Haul truck health telemetry, 14 trucks at 1.5 Mbps each                              | North Pit  | to hub, continuous                           | Q2 2027           | Approved    |
| P-231   | Autonomous drill pilot, 60 Mbps                                                      | North Pit  | to hub, shifts                               | to be set         | Deferred    |
| P-207   | Desk phone replacement                                                               | HQ, Lab    | None, same codec                             | May 2026          | In progress |
| P-215   | Badge system refresh                                                                 | All        | Under 0.1 Mbps per site                      | Jun 2026          | In progress |
| P-219   | Tailings piezometer radios                                                           | Tailings   | Under 0.2 Mbps                               | Sep 2026          | Approved    |
| P-226   | MES upgrade                                                                          | Plant      | Vendor says none                             | Feb 2027          | Approved    |
| P-233   | Move DR out of Elk Grove                                                             | DR colo    | Not studied                                  | to be set         | Deferred    |
| P-236   | Third HQ floor sublet                                                                | HQ         | Fewer staff, not estimated                   | Oct 2026          | In progress |

#### Revision history

| **Rev** | **Date**    | **Change**                                               |
|---------|-------------|----------------------------------------------------------|
| 4       | 12 Jan 2026 | Section 6 added after audit finding 25-11. 4.3 reworded. |
| 3       | 9 Feb 2024  | Appendix A moved here from PMO site                      |
| 2       | 17 Nov 2021 | Video allowed to drop in failure test                    |

## BNM\_ticket\_log\_2026.xlsx

[Open the file](inputs/BNM_ticket_log_2026.xlsx) · Excel workbook, 9 KB

**Sheet: Tickets**

| Ticket | BNM complaint ref | Opened (CST) | Site | Reported by | Description | LFS response | Status |
|---|---|---|---|---|---|---|---|
| TT-260117 | C-2 | 2026-01-14 06:58 | Pit | R. Saari | Survey upload from drone pickup 5.8 GB took 24 min to the file server. Used to think it was the laptop, three laptops now. | BNM-03 at 8%. NTF. | Open |
| TT-260131 | C-1 | 2026-01-20 10:41 | Plant | Control room | Historian trends blank for 5 to 20 s at a time. Started after 9. | BNM-02 at 11%. NTF. | Open |
| TT-260147 | C-3 | 2026-01-22 07:30 | Plant / DR | C. Nunez | Array replication finished 06:52, window ends 06:00. | BNM-06 at 15%. Suggested larger circuit, passed to sales. | Open |
| TT-260158 | C-4 | 2026-01-27 12:10 | Rail shop | J. Martin | Work order system crawls from about ten until three, every weekday. Fine on nights. | BNM-10 at 4%, no errors. NTF. | Open |
| TT-260171 |   | 2026-02-03 08:15 | HQ | Reception | Badge printer offline. | Not LFS. Returned to BNM desk. | Closed |
| TT-260186 | C-2 | 2026-02-09 18:52 | Pit | R. Saari | Shift-end scan upload, two machines at once, each slower than one alone. | BNM-03 at 8%. | Open |
| TT-260196 | C-5 | 2026-02-10 10:22 | Lab | Lab front desk | Everything is slow since this morning. Email, LIMS, web. | BNM-09 at 95%. Circuit is full. Passed to sales. | Open |
| TT-260208 | C-3 | 2026-02-11 08:05 | Plant / DR | C. Nunez | Finished 07:31. DR copy of the MES volume was 11 h stale. | BNM-06 no errors. | Open |
| TT-260222 | C-5 | 2026-02-12 09:10 | Lab | Lab front desk | Same as Tuesday. | BNM-09 still 95%. | Open |
| TT-260238 | C-4 | 2026-02-12 11:20 | HQ | Finance | Web sites and Teams video freeze, internal shares are fine. | BNM-08 at 10%, BNM-07 at 55%. NTF. | Open |
| TT-260249 | C-1 | 2026-02-12 13:05 | Plant | Control room | HMI screens slow to repaint, operators on radio to the field for tank levels. | BNM-02 at 11%. Asked customer to check the HMI server. | Open |
| TT-260262 | C-3 | 2026-02-13 07:45 | Plant / DR | C. Nunez | Wednesday night finished 07:32. Thursday night made it, 05:47. | Noted. | Open |
| TT-260277 |   | 2026-02-17 06:24 | Dock | LFS alarm | BNM-04 down, fiber cut by utility contractor at 27th Ave W. Traffic moved to BNM-05 in 4 s. | Spliced, restored 15:45. BNM-05 carried the dock all day with no drops. | Closed |
| TT-260287 | C-3 | 2026-02-17 08:30 | Plant / DR | C. Nunez | Worst yet. 08:00 finish. | Escalated to sales. | Open |
| TT-260299 |   | 2026-02-17 16:10 | Dock | N. Hughes | For the record: nobody at the dock noticed. Maintenance crew of nine on site. | Thank you. | Closed |
| TT-260313 | C-4 | 2026-02-18 10:55 | Rail shop | J. Martin | Parts lookup times out. My foreman stands at the terminal with a stopwatch: 40 s at 11:00 yesterday, 2 s at 17:30. | BNM-10 at 4%. Asked whether the application server is busy. Customer says CPU under 20%. | Open |
| TT-260329 | C-1 | 2026-02-18 14:22 | Plant | Control room | Historian gaps again, 13:30 to 14:15. | BNM-02 at 11%. | Open |
| TT-260340 | C-2 | 2026-02-19 06:49 | Pit | R. Saari | 7.1 GB in 29 min. I timed the same copy on the old 50 meg line in 2022 at 20 min. | Added to renewal discussion. | Open |
| TT-260353 | C-4 | 2026-02-19 13:40 | HQ | Finance | Bank portal and Teams bad again. Same as last week. | BNM-07 at 55%, room to spare. | Open |
| TT-260368 |   | 2026-02-20 09:33 | Tailings | S. Lynch | Request: read-only portal login for new analyst. | Done. | Closed |
| TT-260378 | C-5 | 2026-02-20 15:15 | Lab | Lab front desk | Is there any date for the bigger circuit? | In proposal. | Open |
| TT-260390 | C-1 | 2026-02-24 11:02 | Plant | Control room | Slow repaint, shift lead wants it in writing that the network is fine. | BNM-02 at 11%. Sent portal graph. | Open |
| TT-260404 | C-4 | 2026-02-24 12:31 | Plant | Purchasing | Supplier web sites time out around noon. | See other C-4 entries. | Open |
| TT-260420 | C-3 | 2026-02-26 08:01 | Plant / DR | C. Nunez | 07:31 finish. Audit wants an explanation for every night past 06:00. | Waiting on renewal. | Open |
| TT-260431 |   | 2026-02-26 13:20 | Aurora | LFS alarm review | BNM-13 port still down, no customer contact on file answers. | Left open with account team. | Closed |
| TT-260444 | C-5 | 2026-02-27 11:40 | Lab | Lab front desk | Better today. | Noted. Left open for renewal. | Open |
| TT-260459 | C-4 | 2026-03-03 11:15 | Rail shop | J. Martin | Still the same. Please do not ask me to reboot. | BNM-10 at 4%. | Open |
| TT-260469 | C-2 | 2026-03-04 18:44 | Pit | R. Saari | Scan upload abandoned at 60%, drove the drive to the plant. | LM tested 1 Mar, see throughput file. Recommends larger circuit. | Open |
| TT-260481 | C-1 | 2026-03-05 10:12 | Plant | Control room | Historian gaps, 5 so far this morning. | BNM-02 at 11%. | Open |
| TT-260495 | C-3 | 2026-03-06 08:10 | Plant / DR | C. Nunez | 07:44. | Waiting on renewal. | Open |

**Sheet: Complaint refs**

| Ref | BNM title | BNM owner | First raised | Status at 9 Mar 2026 |
|---|---|---|---|---|
| C-1 | Plant control room: historian gaps and slow HMI | S. Lynch | 2025-11-18 | Open |
| C-2 | Pit: survey and scan uploads slow | S. Lynch | 2024-10-02 | Open |
| C-3 | DR replication runs past 06:00 | C. Nunez | 2025-03-04 | Open |
| C-4 | Midday slowness, rail shop and web/Teams at several sites | J. Martin | 2025-09-30 | Open |
| C-5 | Lab: everything slow | S. Lynch | 2026-02-10 | Open |

## LFS-Q-26-0417\_renewal\_order\_form.pdf

[Open the file](inputs/LFS-Q-26-0417_renewal_order_form.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
LFS-Q-26-0417 | Laurentian Fiber Services, a division of Laurentian Power & Light, 1,380 employees, Duluth, Minnesota
Page 1
Service Renewal Order Form LFS-Q-26-0417
Customer: Birch Narrows Mining Company, Duluth, Minnesota. Customer contact: Leilani Carroll. Account manager: Dakota Baker. Issued 4 March 2026. Open for signature until 31
March 2026. Term: 36 months, 1 May 2026 to 30 April 2029.
Schedule A. Services and monthly charges (US dollars)
Circuit
Service
Now
Proposed
MRC now
MRC proposed
Portal utilization, Feb 2026 p95
BNM-01
Hub port group, Lake Ave
2 x 1G
2 x 1G
450
450
56.7%
BNM-02
Plant
300M
300M
1,240
1,240
11.3%
BNM-03
Pit
200M
500M
980
1,690
8.0%
BNM-04
Dock primary
200M
200M
980
980
6.1%
BNM-05
Dock diverse
100M
Remove
690
-
0.1%
BNM-06
Chicago DR
500M
1000M
3,100
4,600
15.0%
BNM-07
Internet
1000M
1000M
3,900
3,900
55.6%
BNM-08
Headquarters
500M
500M
1,690
1,690
9.5%
BNM-09
Lab
100M
300M
690
1,240
95.0%
BNM-10
Rail shop
100M
200M
690
980
3.8%
BNM-11
Tailings
50M
50M
480
480
4.4%
BNM-12
Core shed
100M
100M
690
690
13.6%
BNM-13
Aurora
100M
100M
690
690
0.0%
Total
16,270
18,630

--- page 2 of 2 ---
LFS-Q-26-0417 | Laurentian Fiber Services, a division of Laurentian Power & Light, 1,380 employees, Duluth, Minnesota
Page 2
Schedule B. Rate card for this term (monthly, US dollars)
Committed rate
Regional Ethernet (all MN sites)
Chicago DR (long-haul)
Internet
50M
480
not offered
not offered
100M
690
1,500
not offered
200M
980
2,050
not offered
300M
1,240
2,450
not offered
500M
1,690
3,100
2,600
1000M
2,450
4,600
3,900
2000M
3,700
7,400
5,800
Hub port group at Lake Ave
Monthly
2 x 1G
450
2 x 10G
1,500
Port groups are sold in these two sizes only. Committed rates of 2000M need a 10G port at both ends. Installation charges waived on a 36-month term.
Schedule C. Terms that affect ordering
1. Committed rate is enforced by policing at the ingress of the LFS port. Traffic above it is dropped, not marked.
2. Rate changes on an existing port are made remotely within 5 business days of a signed order. New 10G ports: 45 business days.
3. During the term the customer may raise a committed rate or port group at any time at Schedule B prices. The customer may not lower a rate or remove a circuit until the term ends.
4. Circuits removed or lowered at renewal stop billing at the old rate on 30 April 2026. A removed diverse entrance is reinstated only as a new build, quoted per case.
5. Configuration changes to LFS equipment that do not alter a committed rate are made at no charge on request, in the Tuesday or Thursday maintenance window (00:00 to 04:00), with
two business days of notice.
6. Utilization figures are from the LFS customer portal.
Customer signature ______________________________ Date ____________     LFS signature ______________________________ Date ____________
```

## PE\_captures\_2026-03-09.txt

[Open the file](inputs/PE_captures_2026-03-09.txt) · text, 21 KB

```
! ---------------------------------------------------------------
! Laurentian Fiber NOC - read-only capture for BNM renewal review
! Collected by: L. Moretti   Mon 09 Mar 2026 11:38-11:52 CST
! (device clocks are UTC-6, no DST, same as the portal)
! Counters on all BNM ports last cleared 08 Feb 2026 00:00
! BNM-side routers (CE) are customer managed; nothing from them here
! ---------------------------------------------------------------


DUL-PE2#show running-config interface Port-channel1
Building configuration...
!
interface Port-channel1
 description BNM-01 | Birch Narrows hub | Lake Ave DC cage 14 | LAG 2x1G
 mtu 9000
 no ip address
 load-interval 300
 service instance 2 ethernet EVC-BNM-02
  encapsulation dot1q 1102
 service instance 3 ethernet EVC-BNM-03
  encapsulation dot1q 1103
 service instance 4 ethernet EVC-BNM-04
  encapsulation dot1q 1104
 service instance 5 ethernet EVC-BNM-05
  encapsulation dot1q 1105
 ! ... instances 6-13 follow the same pattern (1106-1113) ...
end

DUL-PE2#show etherchannel 1 summary
Flags:  D - down        P - bundled in port-channel
        U - in use      R - Layer3      S - Layer2
Group  Port-channel  Protocol    Ports
------+-------------+-----------+-----------------------------------
1      Po1(SU)       LACP        Gi0/0/1(P)     Gi0/0/2(P)

DUL-PE2#show etherchannel load-balance
EtherChannel Load-Balancing Configuration:
        src-dst-mac

EtherChannel Load-Balancing Addresses Used Per-Protocol:
Non-IP: Source XOR Destination MAC address
  IPv4: Source XOR Destination MAC address
  IPv6: Source XOR Destination MAC address

DUL-PE2#show interfaces GigabitEthernet0/0/1
GigabitEthernet0/0/1 is up, line protocol is up (connected)
  Hardware is 1000BASE-LX SFP, address is 2c5a.0f11.7e01
  Description: BNM-01 member 1 of Po1
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 238/255, rxload 72/255
  Full-duplex, 1000Mb/s, link type is auto, media type is LX
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 318442907
  Queueing strategy: fifo
  5 minute input rate 283509876 bits/sec, 58096 packets/sec
  5 minute output rate 935041625 bits/sec, 129149 packets/sec
     85775510113 packets input, 52323061169189 bytes, 0 no buffer
     0 runts, 0 giants, 0 throttles
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     158963838804 packets output, 143862274118518 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets

DUL-PE2#show interfaces GigabitEthernet0/0/2
GigabitEthernet0/0/2 is up, line protocol is up (connected)
  Hardware is 1000BASE-LX SFP, address is 2c5a.0f11.7e02
  Description: BNM-01 member 2 of Po1
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 42/255, rxload 29/255
  Full-duplex, 1000Mb/s, link type is auto, media type is LX
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  Queueing strategy: fifo
  5 minute input rate 115799808 bits/sec, 23729 packets/sec
  5 minute output rate 166527016 bits/sec, 28053 packets/sec
     35035067511 packets input, 21371391181781 bytes, 0 no buffer
     0 runts, 0 giants, 0 throttles
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     53577021832 packets output, 39754150199615 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets

! Which member does each site's traffic take toward the hub?  (src = site CE WAN MAC, dst = BNM hub CE)
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac 6c31.0e90.4e12 6c31.0e88.2000
Would select Gi0/0/1 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac 00a7.42d8.0a47 6c31.0e88.2000
Would select Gi0/0/2 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac f4bd.9e0a.31c4 6c31.0e88.2000
Would select Gi0/0/1 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac 00a7.42b6.7f09 6c31.0e88.2000
Would select Gi0/0/2 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac 00a7.42c1.1b30 6c31.0e88.2000
Would select Gi0/0/1 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac f4bd.9e07.5583 6c31.0e88.2000
Would select Gi0/0/2 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac 00a7.42c1.22d6 6c31.0e88.2000
Would select Gi0/0/1 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac 00a7.42b6.8153 6c31.0e88.2000
Would select Gi0/0/2 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac f4bd.9e14.0c25 6c31.0e88.2000
Would select Gi0/0/2 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac 00a7.42b6.6ac7 6c31.0e88.2000
Would select Gi0/0/2 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac f4bd.9e07.5511 6c31.0e88.2000
Would select Gi0/0/2 of Po1
DUL-PE2#test etherchannel load-balance interface port-channel 1 mac 00a7.42b6.90e1 6c31.0e88.2000
Would select Gi0/0/2 of Po1

! --------------------------------------------------------------
EMB-PE1#show interfaces GigabitEthernet0/0/4
GigabitEthernet0/0/4 is up, line protocol is up (connected)
  Description: BNM-02 | Embarrass Pellet Plant | UNI
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 16/255, rxload 66/255
  Full-duplex, 1000Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 261049000 bits/sec, 40186 packets/sec
  5 minute output rate 64004000 bits/sec, 14286 packets/sec
     79245464248 packets input, 64347316969600 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     19641582684 packets output, 10999286303128 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
EMB-PE1#show policy-map interface GigabitEthernet0/0/4 input
 GigabitEthernet0/0/4
  Service-policy input: BNM-02-ING
    Class-map: class-default (match-any)
      79245464248 packets, 64347316969600 bytes
      5 minute offered rate 261049000 bps, drop rate 61000 bps
      police:
          cir 300000000 bps, bc 3750000 bytes
        conformed 79199501879 packets, 64303277665866 bytes; actions:
          transmit
        exceeded 45962369 packets, 44039303734 bytes; actions:
          drop

! --------------------------------------------------------------
BAB-PE1#show interfaces GigabitEthernet0/0/2
GigabitEthernet0/0/2 is up, line protocol is up (connected)
  Description: BNM-03 | North Pit | UNI
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 6/255, rxload 20/255
  Full-duplex, 1000Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 78570000 bits/sec, 8896 packets/sec
  5 minute output rate 24452000 bits/sec, 5458 packets/sec
     12017187083 packets input, 13266974540665 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     8926291943 packets output, 4998723488518 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
BAB-PE1#show policy-map interface GigabitEthernet0/0/2 input
 GigabitEthernet0/0/2
  Service-policy input: BNM-03-ING
    Class-map: class-default (match-any)
      12017187083 packets, 13266974540665 bytes
      5 minute offered rate 78570000 bps, drop rate 518000 bps
      police:
          cir 200000000 bps, bc 62500 bytes
        conformed 11967676273 packets, 13202475817238 bytes; actions:
          transmit
        exceeded 49510810 packets, 64498723427 bytes; actions:
          drop

! --------------------------------------------------------------
DUL-PE4#show interfaces GigabitEthernet0/0/7
GigabitEthernet0/0/7 is up, line protocol is up (connected)
  Description: BNM-04 | Ore Dock primary | UNI
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 2/255, rxload 19/255
  Full-duplex, 1000Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 77394000 bits/sec, 13741 packets/sec
  5 minute output rate 8845000 bits/sec, 1974 packets/sec
     19316282452 packets input, 13598662846645 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     3532020886 packets output, 1977931696218 bytes, 0 underruns
     0 output errors, 0 collisions, 2 interface resets
DUL-PE4#show policy-map interface GigabitEthernet0/0/7 input
 GigabitEthernet0/0/7
  Service-policy input: BNM-04-ING
    Class-map: class-default (match-any)
      19316282452 packets, 13598662846645 bytes
      5 minute offered rate 77394000 bps, drop rate 0 bps
      police:
          cir 200000000 bps, bc 2500000 bytes
        conformed 19316282452 packets, 13598662846645 bytes; actions:
          transmit
        exceeded 0 packets, 0 bytes; actions:
          drop

! --------------------------------------------------------------
DUL-PE7#show interfaces GigabitEthernet0/0/3
GigabitEthernet0/0/3 is up, line protocol is up (connected)
  Description: BNM-05 | Ore Dock diverse | UNI
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 1/255, rxload 1/255
  Full-duplex, 1000Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 570000 bits/sec, 116 packets/sec
  5 minute output rate 600000 bits/sec, 133 packets/sec
     735541550 packets input, 449415887349 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     410201868 packets output, 229713046349 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
DUL-PE7#show policy-map interface GigabitEthernet0/0/3 input
 GigabitEthernet0/0/3
  Service-policy input: BNM-05-ING
    Class-map: class-default (match-any)
      735541550 packets, 449415887349 bytes
      5 minute offered rate 570000 bps, drop rate 0 bps
      police:
          cir 100000000 bps, bc 1250000 bytes
        conformed 735541550 packets, 449415887349 bytes; actions:
          transmit
        exceeded 0 packets, 0 bytes; actions:
          drop

! --------------------------------------------------------------
ELK-PE1#show interfaces GigabitEthernet0/0/11
GigabitEthernet0/0/11 is up, line protocol is up (connected)
  Description: BNM-06 | Elk Grove DR colo | UNI
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 10/255, rxload 5/255
  Full-duplex, 1000Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 21603000 bits/sec, 6717 packets/sec
  5 minute output rate 39238000 bits/sec, 8758 packets/sec
     9342338432 packets input, 3755620049695 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     45919790908 packets output, 25715082908849 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
ELK-PE1#show policy-map interface GigabitEthernet0/0/11 input
 GigabitEthernet0/0/11
  Service-policy input: BNM-06-ING
    Class-map: class-default (match-any)
      9342338432 packets, 3755620049695 bytes
      5 minute offered rate 21603000 bps, drop rate 0 bps
      police:
          cir 500000000 bps, bc 6250000 bytes
        conformed 9342338432 packets, 3755620049695 bytes; actions:
          transmit
        exceeded 0 packets, 0 bytes; actions:
          drop

! --------------------------------------------------------------
DUL-PE1#show interfaces GigabitEthernet0/0/9
GigabitEthernet0/0/9 is up, line protocol is up (connected)
  Description: BNM-07 | Internet edge | UNI
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 29/255, rxload 141/255
  Full-duplex, 1000Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 556444000 bits/sec, 68730 packets/sec
  5 minute output rate 115302000 bits/sec, 25737 packets/sec
     60579858000 packets input, 61306816296768 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     26434864948 packets output, 14803524370977 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
DUL-PE1#show policy-map interface GigabitEthernet0/0/9 input
 GigabitEthernet0/0/9
  Service-policy input: BNM-07-ING
    Class-map: class-default (match-any)
      60579858000 packets, 61306816296768 bytes
      5 minute offered rate 556444000 bps, drop rate 0 bps
      police:
          cir 1000000000 bps, bc 12500000 bytes
        conformed 60579858000 packets, 61306816296768 bytes; actions:
          transmit
        exceeded 0 packets, 0 bytes; actions:
          drop

! --------------------------------------------------------------
DUL-PE3#show interfaces GigabitEthernet0/0/5
GigabitEthernet0/0/5 is up, line protocol is up (connected)
  Description: BNM-08 | Headquarters | UNI
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 25/255, rxload 6/255
  Full-duplex, 1000Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 24507000 bits/sec, 7895 packets/sec
  5 minute output rate 101722000 bits/sec, 22705 packets/sec
     7098828826 packets input, 2754345584828 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     16295959483 packets output, 9125737310559 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
DUL-PE3#show policy-map interface GigabitEthernet0/0/5 input
 GigabitEthernet0/0/5
  Service-policy input: BNM-08-ING
    Class-map: class-default (match-any)
      7098828826 packets, 2754345584828 bytes
      5 minute offered rate 24507000 bps, drop rate 0 bps
      police:
          cir 500000000 bps, bc 6250000 bytes
        conformed 7098828826 packets, 2754345584828 bytes; actions:
          transmit
        exceeded 0 packets, 0 bytes; actions:
          drop

! --------------------------------------------------------------
CLR-PE1#show interfaces FastEthernet0/1/3
FastEthernet0/1/3 is up, line protocol is up (connected)
  Description: BNM-09 | Coleraine Lab | UNI
  MTU 9000 bytes, BW 100000 Kbit/sec, DLY 100 usec,
     reliability 255/255, txload 37/255, rxload 86/255
  Full-duplex, 100Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 33837000 bits/sec, 3286 packets/sec
  5 minute output rate 14584000 bits/sec, 3255 packets/sec
     13660461564 packets input, 17581014033220 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     2957149661 packets output, 1656003810405 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
CLR-PE1#show policy-map interface FastEthernet0/1/3 input
 FastEthernet0/1/3
  Service-policy input: BNM-09-ING
    Class-map: class-default (match-any)
      13660461564 packets, 17581014033220 bytes
      5 minute offered rate 33837000 bps, drop rate 4000 bps
      police:
          cir 100000000 bps, bc 1250000 bytes
        conformed 13656226821 packets, 17574582898286 bytes; actions:
          transmit
        exceeded 4234743 packets, 6431134934 bytes; actions:
          drop

! --------------------------------------------------------------
PRO-PE1#show interfaces GigabitEthernet0/0/6
GigabitEthernet0/0/6 is up, line protocol is up (connected)
  Description: BNM-10 | Proctor Rail Shop | UNI
  MTU 9000 bytes, BW 1000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 4/255, rxload 9/255
  Full-duplex, 1000Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 38977000 bits/sec, 7061 packets/sec
  5 minute output rate 17388000 bits/sec, 3881 packets/sec
     7177228710 packets input, 4952287810376 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     4425017188 packets output, 2478009625505 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
PRO-PE1#show policy-map interface GigabitEthernet0/0/6 input
 GigabitEthernet0/0/6
  Service-policy input: BNM-10-ING
    Class-map: class-default (match-any)
      7177228710 packets, 4952287810376 bytes
      5 minute offered rate 38977000 bps, drop rate 0 bps
      police:
          cir 100000000 bps, bc 1250000 bytes
        conformed 7177200001 packets, 4952264435577 bytes; actions:
          transmit
        exceeded 28708 packets, 23374799 bytes; actions:
          drop

! --------------------------------------------------------------
HOY-PE1#show interfaces FastEthernet0/1/1
FastEthernet0/1/1 is up, line protocol is up (connected)
  Description: BNM-11 | Tailings Basin | UNI
  MTU 9000 bytes, BW 100000 Kbit/sec, DLY 100 usec,
     reliability 255/255, txload 3/255, rxload 10/255
  Full-duplex, 100Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 4073000 bits/sec, 1480 packets/sec
  5 minute output rate 1455000 bits/sec, 324 packets/sec
     3134739086 packets input, 1078350245875 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     706531673 packets output, 395657737427 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
HOY-PE1#show policy-map interface FastEthernet0/1/1 input
 FastEthernet0/1/1
  Service-policy input: BNM-11-ING
    Class-map: class-default (match-any)
      3134739086 packets, 1078350245875 bytes
      5 minute offered rate 4073000 bps, drop rate 0 bps
      police:
          cir 50000000 bps, bc 625000 bytes
        conformed 3134739086 packets, 1078350245875 bytes; actions:
          transmit
        exceeded 0 packets, 0 bytes; actions:
          drop

! --------------------------------------------------------------
BAB-PE1#show interfaces FastEthernet0/1/5
FastEthernet0/1/5 is up, line protocol is up (connected)
  Description: BNM-12 | Babbitt Core Shed | UNI
  MTU 9000 bytes, BW 100000 Kbit/sec, DLY 100 usec,
     reliability 255/255, txload 29/255, rxload 11/255
  Full-duplex, 100Mb/s
  Last input 00:00:00, output 00:00:00, output hang never
  Last clearing of "show interface" counters 4w1d
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 4543000 bits/sec, 1352 packets/sec
  5 minute output rate 11683000 bits/sec, 2607 packets/sec
     1277956076 packets input, 536741551999 bytes, 0 no buffer
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     2347227958 packets output, 1314447656814 bytes, 0 underruns
     0 output errors, 0 collisions, 0 interface resets
BAB-PE1#show policy-map interface FastEthernet0/1/5 input
 FastEthernet0/1/5
  Service-policy input: BNM-12-ING
    Class-map: class-default (match-any)
      1277956076 packets, 536741551999 bytes
      5 minute offered rate 4543000 bps, drop rate 0 bps
      police:

… (the rest is in the original file)
```

## circuit\_inventory\_BNM\_2026-03-09.xlsx

[Open the file](inputs/circuit_inventory_BNM_2026-03-09.xlsx) · Excel workbook, 9 KB

**Sheet: Circuits**

| Laurentian Fiber Services - circuit inventory extract, customer BNM (Birch Narrows Mining Company) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Extracted 2026-03-09 from OSS. Direction convention everywhere: "in" = entering our port from that location, "out" = leaving our port toward that location. For BNM-01, "out" is toward the BNM hub router. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Short name | A end | Z end | PE / port | Port speed Mbps | CIR Mbps | Portal poll OID, in | Portal poll OID, out | Poll interval s | In service | Last change | CE WAN MAC | Notes |
| BNM-01 | Hub port group (all EVCs land here) | Lake Ave Data Center, cage 14 | - | DUL-PE2 Po1 (Gi0/0/1, Gi0/0/2) | 2 x 1000 | 2000 | 1.3.6.1.2.1.31.1.1.1.6 | 1.3.6.1.2.1.31.1.1.1.10 | 300 | 2021-04-20 |   | 6c31.0e88.2000 |   |
| BNM-02 | Plant | Embarrass Pellet Plant | Hub | EMB-PE1 Gi0/0/4 | 1000 | 300 | 1.3.6.1.2.1.2.2.1.10 | 1.3.6.1.2.1.2.2.1.16 | 300 | 2019-08-12 | 2023-05-17 CIR 100 to 300, media converter replaced with 1G optic | 00a7.42c1.1b30 | Single-homed on our side. Customer has own licensed microwave as alternate. |
| BNM-03 | Pit | North Pit dispatch, Babbitt | Hub | BAB-PE1 Gi0/0/2 | 1000 | 200 | 1.3.6.1.2.1.31.1.1.1.6 | 1.3.6.1.2.1.31.1.1.1.10 | 300 | 2020-06-02 | 2023-10-03 CIR 50 to 200 (rate change only, remote) | 00a7.42c1.22d6 |   |
| BNM-04 | Dock primary | Ore Dock 7, Duluth | Hub | DUL-PE4 Gi0/0/7 | 1000 | 200 | 1.3.6.1.2.1.31.1.1.1.6 | 1.3.6.1.2.1.31.1.1.1.10 | 300 | 2021-04-20 | 2022-03-08 CIR 100 to 200 | f4bd.9e07.5511 | Primary of diverse pair with BNM-05 |
| BNM-05 | Dock diverse | Ore Dock 7, Duluth | Hub | DUL-PE7 Gi0/0/3 | 1000 | 100 | 1.3.6.1.2.1.31.1.1.1.6 | 1.3.6.1.2.1.31.1.1.1.10 | 300 | 2021-05-11 |   | f4bd.9e07.5583 | Alternate of diverse pair with BNM-04. Separate entrance and route. |
| BNM-06 | Chicago DR | Elk Grove Village colo, IL | Hub | ELK-PE1 Gi0/0/11 | 1000 | 500 | 1.3.6.1.2.1.31.1.1.1.6 | 1.3.6.1.2.1.31.1.1.1.10 | 300 | 2022-09-14 |   | 00a7.42d8.0a47 | Long-haul, off-net tail |
| BNM-07 | Internet | LFS Internet edge, Duluth | Hub | DUL-PE1 Gi0/0/9 | 1000 | 1000 | 1.3.6.1.2.1.31.1.1.1.6 | 1.3.6.1.2.1.31.1.1.1.10 | 300 | 2021-04-20 | 2023-07-11 CIR 500 to 1000 | 6c31.0e90.4e12 | "in" = from the Internet toward BNM |
| BNM-08 | Headquarters | W Superior St, Duluth | Hub | DUL-PE3 Gi0/0/5 | 1000 | 500 | 1.3.6.1.2.1.31.1.1.1.6 | 1.3.6.1.2.1.31.1.1.1.10 | 300 | 2021-04-20 |   | f4bd.9e14.0c25 | Ordered pre-2022 for 310 staff, 2 floors since sublet |
| BNM-09 | Lab | Coleraine Research Lab | Hub | CLR-PE1 Fa0/1/3 | 100 | 100 | 1.3.6.1.2.1.31.1.1.1.6 | 1.3.6.1.2.1.31.1.1.1.10 | 300 | 2018-11-05 |   | 00a7.42b6.7f09 |   |
| BNM-10 | Rail shop | Proctor Rail Shop | Hub | PRO-PE1 Gi0/0/6 | 1000 | 100 | 1.3.6.1.2.1.31.1.1.1.6 | 1.3.6.1.2.1.31.1.1.1.10 | 300 | 2021-08-30 |   | f4bd.9e0a.31c4 |   |
| BNM-11 | Tailings | Tailings Basin, Hoyt Lakes | Hub | HOY-PE1 Fa0/1/1 | 100 | 50 | 1.3.6.1.2.1.2.2.1.10 | 1.3.6.1.2.1.2.2.1.16 | 300 | 2017-03-22 |   | 00a7.42b6.8153 |   |
| BNM-12 | Core shed | Babbitt Core Shed | Hub | BAB-PE1 Fa0/1/5 | 100 | 100 | 1.3.6.1.2.1.2.2.1.10 | 1.3.6.1.2.1.2.2.1.16 | 300 | 2018-05-09 |   | 00a7.42b6.90e1 |   |
| BNM-13 | Aurora | Aurora Parts Warehouse | Hub | HOY-PE1 Fa0/1/4 | 100 | 100 | 1.3.6.1.2.1.2.2.1.10 | 1.3.6.1.2.1.2.2.1.16 | 300 | 2018-05-09 |   | 00a7.42b6.6ac7 |   |

**Sheet: CE as declared**

| Circuit | CE router (customer managed) | LAN | CE egress toward LFS, as declared by customer | Declared on | Contact |
|---|---|---|---|---|---|
| BNM-01 | bnm-dul-hub1 | 10.41.0.0/16 | port rate, LACP, hash not declared | 2024-02-14 | S. Lynch |
| BNM-02 | bnm-emb-ce1 | 10.42.0.0/16 | shape average 300M, FIFO | 2024-02-14 | S. Lynch |
| BNM-03 | bnm-pit-ce1 | 10.43.0.0/16 | none, port rate 1G | 2024-02-14 | S. Lynch |
| BNM-04 | bnm-dock-ce1 | 10.44.0.0/16 | shape average 200M, FIFO | 2024-02-14 | N. Hughes |
| BNM-05 | bnm-dock-ce2 | 10.44.0.0/16 (standby) | shape average 100M, FIFO | 2024-02-14 | N. Hughes |
| BNM-06 | bnm-dr-ce1 | 10.46.0.0/16 | shape average 500M, FIFO | 2024-02-14 | C. Nunez |
| BNM-07 | LFS edge | public | n/a |   |   |
| BNM-08 | bnm-hq-ce1 | 10.45.0.0/16 | shape average 500M, FIFO | 2024-02-14 | S. Lynch |
| BNM-09 | bnm-lab-ce1 | 10.48.0.0/16 | shape average 100M, FIFO | 2024-02-14 | S. Lynch |
| BNM-10 | bnm-shop-ce1 | 10.47.0.0/16 | shape average 100M, FIFO | 2024-02-14 | J. Martin |
| BNM-11 | bnm-tail-ce1 | 10.49.0.0/16 | shape average 50M, FIFO | 2024-02-14 | S. Lynch |
| BNM-12 | bnm-core-ce1 | 10.50.0.0/16 | shape average 100M, FIFO | 2024-02-14 | S. Lynch |
| BNM-13 | bnm-aur-ce1 | 10.51.0.0/16 | shape average 100M, FIFO | 2024-02-14 | S. Lynch |

**Sheet: Data notes**

| Portal 5-minute file | One row per 5-minute poll. Rate = octet counter difference / interval. Blank = poll missed. CST (UTC-6) all year. |
|---|---|
| Portal monthly roll-up | Computed at month close from the 5-minute samples, not from averages. p95 is the plain 95th percentile over all samples, 24x7. p95\_util\_pct is p95 over port speed, per direction. |
| NetFlow | Exported by the LFS edge routers, 1:1000 sampled, scaled to full volume. GB are decimal. Class from DSCP and port map agreed with BNM in 2023. Video is zero at all sites to date and is not listed. |
| Top conversations | Single TCP connections over about 0.5 GB. Byte counts are scaled. avg\_mbps = bytes x 8 / duration. |
| Path probe | LFS probe, 64-byte packets, hub router to each site CE and back, one every second, summarised by hour. |
| Retention | 5-minute data is kept for 28 days, then only the monthly figures. |

## netflow\_monthly\_volume\_by\_class.csv

[Open the file](inputs/netflow_monthly_volume_by_class.csv) · CSV table, 33 KB

| month | circuit\_id | traffic\_class | gb\_in | gb\_out |
|---|---|---|---|---|
| 2024-01 | BNM-02 | Voice | 1638.4 | 399.3 |
| 2024-01 | BNM-02 | Operations | 29520.5 | 7124.1 |
| 2024-01 | BNM-02 | Business | 9756.8 | 2388.3 |
| 2024-01 | BNM-02 | Bulk | 13174.7 | 52.5 |
| 2024-01 | BNM-03 | Voice | 339.7 | 137.4 |
| 2024-01 | BNM-03 | Operations | 6894.9 | 2784.9 |
| 2024-01 | BNM-03 | Business | 4127.5 | 1652.4 |
| 2024-01 | BNM-04 | Voice | 865.9 | 133.6 |
| 2024-01 | BNM-04 | Operations | 12664.0 | 1944.0 |
| 2024-01 | BNM-04 | Business | 3786.5 | 591.5 |
| 2024-01 | BNM-05 | Operations | 210.4 | 201.1 |
| 2024-01 | BNM-06 | Voice | 70.4 | 154.0 |
| 2024-01 | BNM-06 | Operations | 641.9 | 1388.8 |
| 2024-01 | BNM-06 | Business | 2840.4 | 6176.0 |
| 2024-01 | BNM-06 | Bulk | 0.0 | 13129.9 |
| 2024-01 | BNM-07 | Voice | 3297.7 | 792.3 |
| 2024-01 | BNM-07 | Operations | 2197.0 | 531.6 |
| 2024-01 | BNM-07 | Business | 49566.9 | 11926.8 |
| 2024-01 | BNM-08 | Voice | 241.3 | 806.1 |
| 2024-01 | BNM-08 | Operations | 215.5 | 722.9 |
| 2024-01 | BNM-08 | Business | 2229.0 | 7428.4 |
| 2024-01 | BNM-09 | Voice | 144.6 | 62.8 |
| 2024-01 | BNM-09 | Operations | 434.7 | 186.8 |
| 2024-01 | BNM-09 | Business | 3050.1 | 1303.5 |
| 2024-01 | BNM-10 | Voice | 234.6 | 120.0 |
| 2024-01 | BNM-10 | Operations | 2119.2 | 1068.3 |
| 2024-01 | BNM-10 | Business | 2351.9 | 1186.6 |
| 2024-01 | BNM-11 | Voice | 21.3 | 7.8 |
| 2024-01 | BNM-11 | Operations | 959.7 | 350.0 |
| 2024-01 | BNM-11 | Business | 84.8 | 31.3 |
| 2024-01 | BNM-12 | Voice | 62.8 | 153.9 |
| 2024-01 | BNM-12 | Operations | 67.9 | 167.1 |
| 2024-01 | BNM-12 | Business | 393.6 | 964.1 |
| 2024-01 | BNM-13 | Voice | 54.2 | 116.9 |
| 2024-01 | BNM-13 | Operations | 148.3 | 322.8 |
| 2024-01 | BNM-13 | Business | 474.9 | 1026.4 |
| 2024-02 | BNM-02 | Voice | 1558.5 | 381.9 |
| 2024-02 | BNM-02 | Operations | 27649.0 | 6820.4 |
| 2024-02 | BNM-02 | Business | 9303.9 | 2297.2 |
| 2024-02 | BNM-02 | Bulk | 12497.0 | 49.7 |
| 2024-02 | BNM-03 | Voice | 319.5 | 129.2 |
| 2024-02 | BNM-03 | Operations | 6558.3 | 2637.8 |
| 2024-02 | BNM-03 | Business | 3867.0 | 1554.2 |
| 2024-02 | BNM-04 | Voice | 547.6 | 83.9 |
| 2024-02 | BNM-04 | Operations | 8017.1 | 1217.0 |
| 2024-02 | BNM-04 | Business | 2410.0 | 368.9 |
| 2024-02 | BNM-05 | Operations | 196.0 | 189.6 |
| 2024-02 | BNM-06 | Voice | 67.4 | 149.3 |
| 2024-02 | BNM-06 | Operations | 605.4 | 1334.8 |
| 2024-02 | BNM-06 | Business | 2696.9 | 5940.5 |
| 2024-02 | BNM-06 | Bulk | 0.0 | 12433.0 |
| 2024-02 | BNM-07 | Voice | 3159.4 | 764.6 |
| 2024-02 | BNM-07 | Operations | 2110.5 | 508.0 |
| 2024-02 | BNM-07 | Business | 47539.1 | 11432.1 |
| 2024-02 | BNM-08 | Voice | 232.7 | 766.1 |
| 2024-02 | BNM-08 | Operations | 206.7 | 677.7 |
| 2024-02 | BNM-08 | Business | 2131.4 | 7116.8 |
| 2024-02 | BNM-09 | Voice | 138.8 | 59.9 |
| 2024-02 | BNM-09 | Operations | 416.3 | 179.3 |

… (878 more rows in the original file)

## netflow\_top\_conversations\_2026-02-08\_to\_2026-03-07.csv

[Open the file](inputs/netflow_top_conversations_2026-02-08_to_2026-03-07.csv) · CSV table, 35 KB

| start\_cst | end\_cst | duration\_s | src\_ip | src\_port | dst\_ip | dst\_port | proto | bytes | avg\_mbps | app\_label |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-08 06:52:57 | 2026-02-08 07:26:31 | 2014 | 10.43.31.61 | 62651 | 10.41.5.40 | 445 | TCP | 7496588385 | 29.8 | smb |
| 2026-02-08 20:00:19 | 2026-02-09 04:56:48 | 32189 | 10.42.20.15 | 63143 | 10.46.8.15 | 10566 | TCP | 499569844950 | 124.2 | array-repl |
| 2026-02-09 06:44:36 | 2026-02-09 07:15:31 | 1855 | 10.43.31.62 | 55244 | 10.41.5.40 | 445 | TCP | 7992359398 | 34.5 | smb |
| 2026-02-09 08:19:41 | 2026-02-09 08:32:48 | 787 | 10.42.10.22 | 61904 | 10.41.5.19 | 1433 | TCP | 5515656314 | 56.0 | historian |
| 2026-02-09 08:31:52 | 2026-02-09 08:51:13 | 1161 | 23.216.80.14 | 443 | 10.42.26.149 | 51082 | TCP | 3977257772 | 27.4 | https |
| 2026-02-09 08:43:15 | 2026-02-09 08:48:51 | 336 | 142.250.190.78 | 443 | 10.42.24.134 | 55970 | TCP | 2438097485 | 58.0 | https |
| 2026-02-09 09:11:15 | 2026-02-09 09:17:45 | 390 | 52.96.88.40 | 443 | 10.44.21.120 | 50771 | TCP | 2445064546 | 50.1 | https |
| 2026-02-09 09:53:00 | 2026-02-09 10:13:10 | 1210 | 10.47.12.58 | 57280 | 10.41.5.44 | 443 | TCP | 1341683422 | 8.9 | shop-mes |
| 2026-02-09 11:21:12 | 2026-02-09 11:27:41 | 389 | 142.250.190.78 | 443 | 10.44.18.114 | 51365 | TCP | 4142855107 | 85.0 | https |
| 2026-02-09 12:46:19 | 2026-02-09 13:00:31 | 852 | 10.42.10.24 | 51509 | 10.41.5.19 | 1433 | TCP | 2960008069 | 27.8 | historian |
| 2026-02-09 13:14:23 | 2026-02-09 13:26:19 | 716 | 10.42.10.22 | 59113 | 10.41.5.19 | 1433 | TCP | 4481180503 | 50.0 | historian |
| 2026-02-09 14:48:49 | 2026-02-09 15:04:50 | 961 | 151.101.2.133 | 443 | 10.42.10.218 | 57591 | TCP | 6333438830 | 52.7 | https |
| 2026-02-09 14:55:57 | 2026-02-09 15:04:29 | 512 | 23.216.80.14 | 443 | 10.44.36.104 | 54309 | TCP | 3935975546 | 61.4 | https |
| 2026-02-09 18:32:31 | 2026-02-09 18:53:59 | 1288 | 10.43.31.61 | 64532 | 10.41.5.40 | 445 | TCP | 5955407470 | 37.0 | smb |
| 2026-02-09 18:33:25 | 2026-02-09 18:53:42 | 1217 | 10.43.31.64 | 63077 | 10.41.5.40 | 445 | TCP | 5920674738 | 38.9 | smb |
| 2026-02-09 20:00:36 | 2026-02-10 06:52:33 | 39117 | 10.42.20.15 | 49437 | 10.46.8.15 | 10566 | TCP | 607139131280 | 124.2 | array-repl |
| 2026-02-10 06:39:25 | 2026-02-10 07:08:21 | 1736 | 10.43.31.64 | 60915 | 10.41.5.40 | 445 | TCP | 8562576658 | 39.5 | smb |
| 2026-02-10 06:39:41 | 2026-02-10 06:56:05 | 984 | 10.43.31.64 | 60337 | 10.41.5.40 | 445 | TCP | 3695117937 | 30.0 | smb |
| 2026-02-10 09:20:07 | 2026-02-10 23:59:58 | 52791 | 10.48.6.30 | 60941 | 10.41.5.72 | 873 | TCP | 483053992987 | 73.2 | rsync |
| 2026-02-10 09:47:07 | 2026-02-10 09:56:32 | 565 | 23.216.80.14 | 443 | 10.42.13.154 | 64909 | TCP | 5861171153 | 82.9 | https |
| 2026-02-10 10:07:24 | 2026-02-10 10:17:17 | 593 | 13.107.42.12 | 443 | 10.42.25.21 | 60252 | TCP | 5536813326 | 74.6 | https |
| 2026-02-10 10:16:57 | 2026-02-10 10:21:30 | 273 | 52.96.88.40 | 443 | 10.44.22.174 | 61491 | TCP | 1928011197 | 56.5 | https |
| 2026-02-10 10:20:37 | 2026-02-10 10:44:53 | 1456 | 10.42.10.24 | 60912 | 10.41.5.18 | 5450 | TCP | 4792129679 | 26.3 | historian |
| 2026-02-10 10:23:12 | 2026-02-10 10:31:46 | 514 | 151.101.2.133 | 443 | 10.45.26.196 | 63247 | TCP | 5756311195 | 89.4 | https |
| 2026-02-10 12:05:57 | 2026-02-10 12:24:16 | 1099 | 10.47.12.36 | 60286 | 10.41.5.44 | 443 | TCP | 1720043285 | 12.5 | shop-mes |
| 2026-02-10 12:08:59 | 2026-02-10 12:17:27 | 508 | 151.101.2.133 | 443 | 10.44.26.40 | 52338 | TCP | 2006312446 | 31.6 | https |
| 2026-02-10 12:27:55 | 2026-02-10 12:36:30 | 515 | 13.107.42.12 | 443 | 10.45.19.44 | 63425 | TCP | 4088344327 | 63.4 | https |
| 2026-02-10 12:59:00 | 2026-02-10 13:09:18 | 618 | 10.42.10.21 | 57024 | 10.41.5.19 | 1433 | TCP | 2311052385 | 29.9 | historian |
| 2026-02-10 13:34:14 | 2026-02-10 13:37:56 | 222 | 151.101.2.133 | 443 | 10.45.13.179 | 59253 | TCP | 2017917734 | 72.6 | https |
| 2026-02-10 14:51:29 | 2026-02-10 15:01:39 | 610 | 52.96.88.40 | 443 | 10.43.21.94 | 51229 | TCP | 2135139027 | 28.0 | https |
| 2026-02-10 18:34:40 | 2026-02-10 19:08:21 | 2021 | 10.43.31.61 | 57193 | 10.41.5.40 | 445 | TCP | 9165618222 | 36.3 | smb |
| 2026-02-10 20:00:18 | 2026-02-11 07:31:41 | 41483 | 10.42.20.15 | 49423 | 10.46.8.15 | 10566 | TCP | 645974955817 | 124.6 | array-repl |
| 2026-02-11 00:00:07 | 2026-02-11 23:59:58 | 86391 | 10.48.6.30 | 57455 | 10.41.5.72 | 873 | TCP | 828351398351 | 76.7 | rsync |
| 2026-02-11 06:33:11 | 2026-02-11 06:58:57 | 1546 | 10.43.31.62 | 61241 | 10.41.5.40 | 445 | TCP | 6204941449 | 32.1 | smb |
| 2026-02-11 06:50:20 | 2026-02-11 07:26:15 | 2155 | 10.43.31.61 | 64083 | 10.41.5.40 | 445 | TCP | 8414422664 | 31.2 | smb |
| 2026-02-11 08:17:50 | 2026-02-11 08:25:49 | 479 | 151.101.2.133 | 443 | 10.44.30.206 | 52158 | TCP | 1404553761 | 23.4 | https |
| 2026-02-11 10:02:01 | 2026-02-11 10:07:26 | 325 | 142.250.190.78 | 443 | 10.45.36.29 | 60945 | TCP | 1774139643 | 43.6 | https |
| 2026-02-11 10:30:56 | 2026-02-11 10:36:06 | 310 | 52.96.88.40 | 443 | 10.45.39.144 | 61129 | TCP | 3247682390 | 83.8 | https |
| 2026-02-11 10:40:44 | 2026-02-11 10:58:52 | 1088 | 20.60.40.4 | 443 | 10.44.12.51 | 60229 | TCP | 5426243993 | 39.9 | https |
| 2026-02-11 10:59:15 | 2026-02-11 11:13:50 | 875 | 10.42.10.24 | 60437 | 10.41.5.19 | 1433 | TCP | 4940728855 | 45.2 | historian |
| 2026-02-11 12:22:03 | 2026-02-11 12:27:37 | 334 | 10.42.10.24 | 50198 | 10.41.5.19 | 5450 | TCP | 1966956376 | 47.1 | historian |
| 2026-02-11 12:45:58 | 2026-02-11 12:57:05 | 667 | 52.96.88.40 | 443 | 10.42.29.97 | 50411 | TCP | 5121080370 | 61.4 | https |
| 2026-02-11 12:55:10 | 2026-02-11 13:06:56 | 706 | 10.47.12.27 | 61712 | 10.41.5.44 | 443 | TCP | 835299527 | 9.5 | shop-mes |
| 2026-02-11 13:22:17 | 2026-02-11 13:29:41 | 444 | 142.250.190.78 | 443 | 10.43.31.42 | 58720 | TCP | 1744500167 | 31.4 | https |
| 2026-02-11 13:50:06 | 2026-02-11 14:01:36 | 690 | 52.96.88.40 | 443 | 10.45.17.78 | 60100 | TCP | 2354845886 | 27.3 | https |
| 2026-02-11 14:37:09 | 2026-02-11 15:06:16 | 1747 | 20.60.40.4 | 443 | 10.42.35.198 | 62949 | TCP | 3982636126 | 18.2 | https |
| 2026-02-11 14:41:45 | 2026-02-11 14:52:05 | 620 | 13.107.42.12 | 443 | 10.45.11.24 | 64494 | TCP | 3322761710 | 42.8 | https |
| 2026-02-11 18:30:20 | 2026-02-11 18:43:29 | 789 | 10.43.31.62 | 61080 | 10.41.5.40 | 445 | TCP | 3154193659 | 32.0 | smb |
| 2026-02-11 18:43:03 | 2026-02-11 18:57:51 | 888 | 10.43.31.62 | 56565 | 10.41.5.40 | 445 | TCP | 4256055132 | 38.3 | smb |
| 2026-02-11 20:00:14 | 2026-02-12 07:32:20 | 41526 | 10.42.20.15 | 50577 | 10.46.8.15 | 10566 | TCP | 645941173889 | 124.4 | array-repl |
| 2026-02-12 00:00:07 | 2026-02-12 23:59:58 | 86391 | 10.48.6.30 | 59382 | 10.41.5.72 | 873 | TCP | 834381105735 | 77.3 | rsync |
| 2026-02-12 06:42:07 | 2026-02-12 06:59:06 | 1019 | 10.43.31.61 | 61866 | 10.41.5.40 | 445 | TCP | 4471732725 | 35.1 | smb |
| 2026-02-12 06:53:40 | 2026-02-12 07:07:38 | 838 | 10.43.31.61 | 60018 | 10.41.5.40 | 445 | TCP | 3568100347 | 34.0 | smb |
| 2026-02-12 09:01:12 | 2026-02-12 09:19:41 | 1109 | 13.107.42.12 | 443 | 10.43.10.205 | 63366 | TCP | 3092044143 | 22.3 | https |
| 2026-02-12 09:06:58 | 2026-02-12 09:15:50 | 532 | 20.60.40.4 | 443 | 10.43.28.192 | 62875 | TCP | 2158445074 | 32.4 | https |
| 2026-02-12 11:12:12 | 2026-02-12 11:19:14 | 422 | 10.42.10.24 | 62004 | 10.41.5.19 | 1433 | TCP | 2540381809 | 48.1 | historian |
| 2026-02-12 11:28:48 | 2026-02-12 11:44:17 | 929 | 20.60.40.4 | 443 | 10.45.30.136 | 57858 | TCP | 5488460655 | 47.3 | https |
| 2026-02-12 12:04:13 | 2026-02-12 12:37:13 | 1980 | 10.47.12.27 | 64667 | 10.41.5.44 | 443 | TCP | 1584736822 | 6.4 | shop-mes |
| 2026-02-12 12:18:36 | 2026-02-12 12:21:29 | 173 | 23.216.80.14 | 443 | 10.45.38.55 | 51667 | TCP | 1473057558 | 68.0 | https |

… (277 more rows in the original file)

## path\_probe\_hourly\_2026-02-08\_to\_2026-03-07.csv

[Open the file](inputs/path_probe_hourly_2026-02-08_to_2026-03-07.csv) · CSV table, 314 KB

| hour\_cst | circuit\_id | rtt\_avg\_ms | rtt\_max\_ms | jitter\_ms | loss\_pct |
|---|---|---|---|---|---|
| 2026-02-08 00:00 | BNM-02 | 4.0 | 4.6 | 0.2 | 0.0 |
| 2026-02-08 00:00 | BNM-03 | 6.2 | 7.4 | 0.2 | 0.0 |
| 2026-02-08 00:00 | BNM-04 | 1.6 | 2.4 | 0.3 | 0.0 |
| 2026-02-08 00:00 | BNM-05 | 3.0 | 3.5 | 0.2 | 0.0 |
| 2026-02-08 00:00 | BNM-06 | 13.0 | 14.3 | 0.3 | 0.0 |
| 2026-02-08 00:00 | BNM-07 | 1.2 | 1.9 | 0.3 | 0.0 |
| 2026-02-08 00:00 | BNM-08 | 1.1 | 2.8 | 0.3 | 0.0 |
| 2026-02-08 00:00 | BNM-09 | 4.5 | 5.1 | 0.2 | 0.0 |
| 2026-02-08 00:00 | BNM-10 | 1.5 | 2.6 | 0.3 | 0.0 |
| 2026-02-08 00:00 | BNM-11 | 4.2 | 5.0 | 0.2 | 0.0 |
| 2026-02-08 00:00 | BNM-12 | 5.7 | 6.8 | 0.2 | 0.0 |
| 2026-02-08 00:00 | BNM-13 |   |   |   | 100.0 |
| 2026-02-08 01:00 | BNM-02 | 3.9 | 4.8 | 0.2 | 0.0 |
| 2026-02-08 01:00 | BNM-03 | 6.2 | 7.0 | 0.2 | 0.0 |
| 2026-02-08 01:00 | BNM-04 | 1.6 | 2.9 | 0.2 | 0.0 |
| 2026-02-08 01:00 | BNM-05 | 3.1 | 4.9 | 0.2 | 0.0 |
| 2026-02-08 01:00 | BNM-06 | 12.9 | 14.3 | 0.2 | 0.0 |
| 2026-02-08 01:00 | BNM-07 | 1.2 | 2.5 | 0.3 | 0.0 |
| 2026-02-08 01:00 | BNM-08 | 1.0 | 1.7 | 0.3 | 0.0 |
| 2026-02-08 01:00 | BNM-09 | 4.5 | 5.7 | 0.2 | 0.0 |
| 2026-02-08 01:00 | BNM-10 | 1.5 | 2.3 | 0.2 | 0.0 |
| 2026-02-08 01:00 | BNM-11 | 4.2 | 5.2 | 0.2 | 0.0 |
| 2026-02-08 01:00 | BNM-12 | 5.8 | 6.8 | 0.2 | 0.0 |
| 2026-02-08 01:00 | BNM-13 |   |   |   | 100.0 |
| 2026-02-08 02:00 | BNM-02 | 3.9 | 5.2 | 0.2 | 0.0 |
| 2026-02-08 02:00 | BNM-03 | 6.2 | 7.0 | 0.3 | 0.07 |
| 2026-02-08 02:00 | BNM-04 | 1.8 | 3.6 | 0.3 | 0.0 |
| 2026-02-08 02:00 | BNM-05 | 3.1 | 4.6 | 0.2 | 0.0 |
| 2026-02-08 02:00 | BNM-06 | 12.9 | 13.9 | 0.2 | 0.0 |
| 2026-02-08 02:00 | BNM-07 | 1.2 | 2.4 | 0.3 | 0.0 |
| 2026-02-08 02:00 | BNM-08 | 1.0 | 2.6 | 0.2 | 0.0 |
| 2026-02-08 02:00 | BNM-09 | 4.4 | 5.0 | 0.3 | 0.0 |
| 2026-02-08 02:00 | BNM-10 | 1.4 | 2.9 | 0.3 | 0.0 |
| 2026-02-08 02:00 | BNM-11 | 4.3 | 5.6 | 0.2 | 0.0 |
| 2026-02-08 02:00 | BNM-12 | 5.8 | 7.3 | 0.2 | 0.0 |
| 2026-02-08 02:00 | BNM-13 |   |   |   | 100.0 |
| 2026-02-08 03:00 | BNM-02 | 4.0 | 5.6 | 0.3 | 0.0 |
| 2026-02-08 03:00 | BNM-03 | 6.2 | 6.6 | 0.2 | 0.07 |
| 2026-02-08 03:00 | BNM-04 | 1.6 | 3.0 | 0.2 | 0.0 |
| 2026-02-08 03:00 | BNM-05 | 3.0 | 4.3 | 0.2 | 0.0 |
| 2026-02-08 03:00 | BNM-06 | 13.1 | 14.0 | 0.2 | 0.03 |
| 2026-02-08 03:00 | BNM-07 | 1.1 | 2.9 | 0.3 | 0.0 |
| 2026-02-08 03:00 | BNM-08 | 1.0 | 2.2 | 0.2 | 0.0 |
| 2026-02-08 03:00 | BNM-09 | 4.6 | 5.0 | 0.2 | 0.0 |
| 2026-02-08 03:00 | BNM-10 | 1.4 | 2.5 | 0.2 | 0.0 |
| 2026-02-08 03:00 | BNM-11 | 4.3 | 5.1 | 0.2 | 0.0 |
| 2026-02-08 03:00 | BNM-12 | 5.6 | 7.3 | 0.3 | 0.0 |
| 2026-02-08 03:00 | BNM-13 |   |   |   | 100.0 |
| 2026-02-08 04:00 | BNM-02 | 3.9 | 4.5 | 0.2 | 0.0 |
| 2026-02-08 04:00 | BNM-03 | 6.3 | 7.0 | 0.2 | 0.07 |
| 2026-02-08 04:00 | BNM-04 | 1.6 | 2.8 | 0.2 | 0.0 |
| 2026-02-08 04:00 | BNM-05 | 2.9 | 4.0 | 0.3 | 0.0 |
| 2026-02-08 04:00 | BNM-06 | 13.0 | 14.5 | 0.2 | 0.0 |
| 2026-02-08 04:00 | BNM-07 | 1.2 | 1.7 | 0.3 | 0.0 |
| 2026-02-08 04:00 | BNM-08 | 1.0 | 2.0 | 0.3 | 0.0 |
| 2026-02-08 04:00 | BNM-09 | 4.5 | 5.7 | 0.2 | 0.0 |
| 2026-02-08 04:00 | BNM-10 | 1.4 | 3.0 | 0.3 | 0.0 |
| 2026-02-08 04:00 | BNM-11 | 4.3 | 5.7 | 0.3 | 0.0 |
| 2026-02-08 04:00 | BNM-12 | 5.7 | 6.2 | 0.2 | 0.0 |

… (8,005 more rows in the original file)

## portal\_monthly\_rollup\_2024-01\_to\_2026-02.csv

[Open the file](inputs/portal_monthly_rollup_2024-01_to_2026-02.csv) · CSV table, 32 KB

| month | circuit\_id | direction | p95\_mbps | avg\_mbps | max\_mbps | p95\_util\_pct | samples | samples\_expected |
|---|---|---|---|---|---|---|---|---|
| 2024-01 | BNM-01 | in | 350.4 | 201.5 | 374.2 | 17.5 | 8921 | 8928 |
| 2024-01 | BNM-01 | out | 939.5 | 461.8 | 1026.7 | 47.0 | 8921 | 8928 |
| 2024-01 | BNM-02 | in | 107.6 | 84.8 | 114.5 | 10.8 | 8923 | 8928 |
| 2024-01 | BNM-02 | out | 48.5 | 29.7 | 57.2 | 4.9 | 8923 | 8928 |
| 2024-01 | BNM-03 | in | 64.5 | 33.9 | 83.3 | 6.4 | 8918 | 8928 |
| 2024-01 | BNM-03 | out | 22.4 | 13.7 | 25.8 | 2.2 | 8918 | 8928 |
| 2024-01 | BNM-04 | in | 89.1 | 51.6 | 119.4 | 8.9 | 8919 | 8928 |
| 2024-01 | BNM-04 | out | 14.3 | 8.0 | 17.0 | 1.4 | 8919 | 8928 |
| 2024-01 | BNM-05 | in | 0.8 | 0.6 | 1.2 | 0.1 | 8917 | 8928 |
| 2024-01 | BNM-05 | out | 0.8 | 0.6 | 1.1 | 0.1 | 8917 | 8928 |
| 2024-01 | BNM-06 | in | 19.7 | 10.6 | 22.3 | 2.0 | 8921 | 8928 |
| 2024-01 | BNM-06 | out | 147.2 | 62.2 | 150.0 | 14.7 | 8921 | 8928 |
| 2024-01 | BNM-07 | in | 465.2 | 164.4 | 533.6 | 46.5 | 8922 | 8928 |
| 2024-01 | BNM-07 | out | 98.5 | 39.4 | 115.3 | 9.9 | 8922 | 8928 |
| 2024-01 | BNM-08 | in | 24.9 | 8.1 | 28.2 | 2.5 | 8920 | 8928 |
| 2024-01 | BNM-08 | out | 88.0 | 26.8 | 112.1 | 8.8 | 8920 | 8928 |
| 2024-01 | BNM-09 | in | 31.0 | 10.9 | 39.0 | 31.0 | 8915 | 8928 |
| 2024-01 | BNM-09 | out | 13.0 | 4.7 | 15.2 | 13.0 | 8915 | 8928 |
| 2024-01 | BNM-10 | in | 33.9 | 14.1 | 42.4 | 3.4 | 8922 | 8928 |
| 2024-01 | BNM-10 | out | 17.3 | 7.1 | 21.4 | 1.7 | 8922 | 8928 |
| 2024-01 | BNM-11 | in | 4.1 | 3.2 | 5.7 | 4.1 | 8924 | 8928 |
| 2024-01 | BNM-11 | out | 1.5 | 1.2 | 1.9 | 1.5 | 8924 | 8928 |
| 2024-01 | BNM-12 | in | 5.0 | 1.6 | 7.1 | 5.0 | 8923 | 8928 |
| 2024-01 | BNM-12 | out | 12.3 | 3.8 | 17.7 | 12.3 | 8923 | 8928 |
| 2024-01 | BNM-13 | in | 5.8 | 2.0 | 9.2 | 5.8 | 8922 | 8928 |
| 2024-01 | BNM-13 | out | 12.8 | 4.4 | 17.3 | 12.8 | 8922 | 8928 |
| 2024-02 | BNM-01 | in | 351.1 | 202.7 | 378.0 | 17.6 | 8347 | 8352 |
| 2024-02 | BNM-01 | out | 924.6 | 453.3 | 998.2 | 46.2 | 8347 | 8352 |
| 2024-02 | BNM-02 | in | 109.2 | 85.3 | 114.5 | 10.9 | 8345 | 8352 |
| 2024-02 | BNM-02 | out | 50.3 | 30.5 | 58.4 | 5.0 | 8345 | 8352 |
| 2024-02 | BNM-03 | in | 65.5 | 34.3 | 83.3 | 6.5 | 8339 | 8352 |
| 2024-02 | BNM-03 | out | 22.7 | 13.8 | 26.4 | 2.3 | 8339 | 8352 |
| 2024-02 | BNM-04 | in | 49.9 | 34.9 | 64.0 | 5.0 | 8349 | 8352 |
| 2024-02 | BNM-04 | out | 7.7 | 5.3 | 8.9 | 0.8 | 8349 | 8352 |
| 2024-02 | BNM-05 | in | 0.8 | 0.6 | 1.1 | 0.1 | 8346 | 8352 |
| 2024-02 | BNM-05 | out | 0.8 | 0.6 | 1.0 | 0.1 | 8346 | 8352 |
| 2024-02 | BNM-06 | in | 19.8 | 10.7 | 23.6 | 2.0 | 8345 | 8352 |
| 2024-02 | BNM-06 | out | 147.6 | 63.3 | 152.4 | 14.8 | 8345 | 8352 |
| 2024-02 | BNM-07 | in | 472.3 | 168.7 | 524.6 | 47.2 | 8342 | 8352 |
| 2024-02 | BNM-07 | out | 100.8 | 40.6 | 115.1 | 10.1 | 8342 | 8352 |
| 2024-02 | BNM-08 | in | 24.9 | 8.2 | 29.0 | 2.5 | 8348 | 8352 |
| 2024-02 | BNM-08 | out | 87.4 | 27.2 | 105.3 | 8.7 | 8348 | 8352 |
| 2024-02 | BNM-09 | in | 31.4 | 11.1 | 38.9 | 31.4 | 8341 | 8352 |
| 2024-02 | BNM-09 | out | 13.2 | 4.8 | 15.4 | 13.2 | 8341 | 8352 |
| 2024-02 | BNM-10 | in | 34.0 | 14.2 | 44.6 | 3.4 | 8349 | 8352 |
| 2024-02 | BNM-10 | out | 17.1 | 7.1 | 23.0 | 1.7 | 8349 | 8352 |
| 2024-02 | BNM-11 | in | 4.2 | 3.2 | 5.7 | 4.2 | 8345 | 8352 |
| 2024-02 | BNM-11 | out | 1.5 | 1.2 | 2.0 | 1.5 | 8345 | 8352 |
| 2024-02 | BNM-12 | in | 5.3 | 1.6 | 7.1 | 5.3 | 8348 | 8352 |
| 2024-02 | BNM-12 | out | 12.6 | 4.0 | 18.8 | 12.6 | 8348 | 8352 |
| 2024-02 | BNM-13 | in | 6.0 | 2.1 | 8.1 | 6.0 | 8347 | 8352 |
| 2024-02 | BNM-13 | out | 12.6 | 4.4 | 17.3 | 12.6 | 8347 | 8352 |
| 2024-03 | BNM-01 | in | 350.9 | 200.7 | 377.4 | 17.5 | 8878 | 8928 |
| 2024-03 | BNM-01 | out | 940.5 | 454.3 | 1025.3 | 47.0 | 8878 | 8928 |
| 2024-03 | BNM-02 | in | 110.0 | 83.6 | 114.5 | 11.0 | 8880 | 8928 |
| 2024-03 | BNM-02 | out | 50.1 | 30.3 | 58.8 | 5.0 | 8880 | 8928 |
| 2024-03 | BNM-03 | in | 65.1 | 34.1 | 90.0 | 6.5 | 8878 | 8928 |
| 2024-03 | BNM-03 | out | 22.6 | 13.7 | 26.4 | 2.3 | 8878 | 8928 |
| 2024-03 | BNM-04 | in | 67.2 | 40.2 | 93.6 | 6.7 | 8880 | 8928 |

… (617 more rows in the original file)

## portal\_util\_5min\_2026-02-08\_to\_2026-03-07.csv

[Open the file](inputs/portal_util_5min_2026-02-08_to_2026-03-07.csv) · CSV table, 1.1 MB

| timestamp\_cst | BNM-01\_in\_mbps | BNM-01\_out\_mbps | BNM-02\_in\_mbps | BNM-02\_out\_mbps | BNM-03\_in\_mbps | BNM-03\_out\_mbps | BNM-04\_in\_mbps | BNM-04\_out\_mbps | BNM-05\_in\_mbps | BNM-05\_out\_mbps | BNM-06\_in\_mbps | BNM-06\_out\_mbps | BNM-07\_in\_mbps | BNM-07\_out\_mbps | BNM-08\_in\_mbps |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-08 00:00 | 235.9 | 401.7 | 8.6 | 29.7 | 25.4 | 11.1 | 38.1 | 5.9 | 0.58 | 0.59 | 8.4 | 148.7 | 71.5 | 22.8 | 2.5 |
| 2026-02-08 00:05 | 236.9 | 400.1 | 4.7 | 29.8 | 25.8 | 12.0 | 39.1 | 6.1 | 0.6 | 0.64 | 8.3 | 147.7 | 72.0 | 23.7 | 2.6 |
| 2026-02-08 00:10 | 238.3 | 404.3 | 7.7 | 30.4 | 26.9 | 12.0 | 38.2 | 6.1 | 0.57 | 0.61 | 8.7 | 149.4 | 72.3 | 22.9 | 2.6 |
| 2026-02-08 00:15 | 237.3 | 397.0 | 3.6 | 29.8 | 26.3 | 12.1 | 36.6 | 5.7 | 0.6 | 0.59 | 8.3 | 149.8 | 72.8 | 22.9 | 2.6 |
| 2026-02-08 00:20 | 236.8 | 395.1 | 3.4 | 30.1 | 26.0 | 12.2 | 35.3 | 5.8 | 0.77 | 0.5 | 8.9 | 150.2 | 71.8 | 21.6 | 2.6 |
| 2026-02-08 00:25 | 238.5 | 400.9 | 6.1 | 31.6 | 28.0 | 12.4 | 37.9 | 6.0 | 0.56 | 0.55 | 8.5 | 149.4 | 71.9 | 22.4 | 2.5 |
| 2026-02-08 00:30 | 234.8 | 404.0 | 4.9 | 28.8 | 31.1 | 12.2 | 37.5 | 6.1 | 0.61 | 0.54 | 8.7 | 150.7 | 73.4 | 20.9 | 2.5 |
| 2026-02-08 00:35 | 234.2 | 406.1 | 6.3 | 28.3 | 30.7 | 12.0 | 36.7 | 6.0 | 0.66 | 0.44 | 8.3 | 149.1 | 74.7 | 22.0 | 2.5 |
| 2026-02-08 00:40 | 232.0 | 407.0 | 6.7 | 27.5 | 33.3 | 12.2 | 37.1 | 5.9 | 0.65 | 0.57 | 8.5 | 149.8 | 72.8 | 20.6 | 2.6 |
| 2026-02-08 00:45 | 233.4 | 404.3 | 5.4 | 27.0 | 30.3 | 12.8 | 35.3 | 5.7 | 0.64 | 0.6 | 8.6 | 150.1 | 75.2 | 22.1 | 2.7 |
| 2026-02-08 00:50 | 232.6 | 402.6 | 4.6 | 27.9 | 31.6 | 12.5 | 35.7 | 5.5 | 0.67 | 0.57 | 8.7 | 148.7 | 73.5 | 22.1 | 2.7 |
| 2026-02-08 00:55 | 234.0 | 399.1 | 4.5 | 28.5 | 28.5 | 13.3 | 35.0 | 5.7 | 0.62 | 0.48 | 8.8 | 148.3 | 72.3 | 22.4 | 2.6 |
| 2026-02-08 01:00 | 231.1 | 403.0 | 6.3 | 27.4 | 29.1 | 13.0 | 35.1 | 5.4 | 0.66 | 0.6 | 8.6 | 147.4 | 74.3 | 22.0 | 2.6 |
| 2026-02-08 01:05 | 234.5 | 410.7 | 7.9 | 28.1 | 31.3 | 13.1 | 36.6 | 5.7 | 0.67 | 0.63 | 9.2 | 147.6 | 75.5 | 23.7 | 2.9 |
| 2026-02-08 01:10 | 233.6 | 407.9 | 5.5 | 29.4 | 32.0 | 13.2 | 36.8 | 5.5 | 0.59 | 0.51 | 9.3 | 147.4 | 74.1 | 21.6 | 2.6 |
| 2026-02-08 01:15 | 234.8 | 407.4 | 10.0 | 28.4 | 28.2 | 13.2 | 36.5 | 5.7 | 0.58 | 0.56 | 8.9 | 148.5 | 73.8 | 23.0 | 2.7 |
| 2026-02-08 01:20 | 234.2 | 410.2 | 8.5 | 28.1 | 31.1 | 12.6 | 37.0 | 5.5 | 0.63 | 0.55 | 9.4 | 148.9 | 75.0 | 22.4 | 2.7 |
| 2026-02-08 01:25 | 235.9 | 403.6 | 6.3 | 29.0 | 29.0 | 13.0 | 36.5 | 5.7 | 0.54 | 0.66 | 9.0 | 149.0 | 72.5 | 23.4 | 2.6 |
| 2026-02-08 01:30 | 235.5 | 407.9 | 6.0 | 28.4 | 30.8 | 13.0 | 40.4 | 5.9 | 0.59 | 0.7 | 8.8 | 149.6 | 71.9 | 22.0 | 2.7 |
| 2026-02-08 01:35 | 233.8 | 409.9 | 8.3 | 27.6 | 31.8 | 12.7 | 36.7 | 6.0 | 0.6 | 0.62 | 8.9 | 148.6 | 74.9 | 22.3 | 2.7 |
| 2026-02-08 01:40 | 234.2 | 402.7 | 1.1 | 29.0 | 34.2 | 12.9 | 36.3 | 5.9 | 0.49 | 0.64 | 8.7 | 147.6 | 73.4 | 22.7 | 2.6 |
| 2026-02-08 01:45 | 238.4 | 414.6 | 4.6 | 29.6 | 32.8 | 12.1 | 41.7 | 6.0 | 0.53 | 0.53 | 8.7 | 150.5 | 75.7 | 24.4 | 2.8 |
| 2026-02-08 01:50 | 239.5 | 412.6 | 4.7 | 29.9 | 31.2 | 13.0 | 40.5 | 5.8 | 0.47 | 0.61 | 8.1 | 149.7 | 78.8 | 25.5 | 2.7 |
| 2026-02-08 01:55 | 240.4 | 403.4 | 113.5 | 30.1 | 31.7 | 12.9 | 39.0 | 6.0 | 0.7 | 0.62 | 8.1 | 150.5 | 75.8 | 24.4 | 2.7 |
| 2026-02-08 02:00 | 237.0 | 404.6 | 113.5 | 28.4 | 32.5 | 13.0 | 39.3 | 5.8 | 0.59 | 0.67 | 7.9 | 149.3 | 76.5 | 24.1 | 2.7 |
| 2026-02-08 02:05 | 240.1 | 411.7 | 1.8 | 30.1 | 32.9 | 12.7 | 42.2 | 5.7 | 0.59 | 0.58 | 8.3 | 150.2 | 75.8 | 24.2 | 2.9 |
| 2026-02-08 02:10 | 236.5 | 407.8 | 114.1 | 28.3 | 32.8 | 12.3 | 39.7 | 5.6 | 0.67 | 0.65 | 8.3 | 149.5 | 76.6 | 23.8 | 2.7 |
| 2026-02-08 02:15 | 235.2 | 405.3 | 113.1 | 27.6 | 31.0 | 12.8 | 40.7 | 5.5 | 0.7 | 0.54 | 8.3 | 149.2 | 75.7 | 22.7 | 2.5 |
| 2026-02-08 02:20 | 236.6 | 404.3 | 112.1 | 28.7 | 32.7 | 12.5 | 42.0 | 5.4 | 0.61 | 0.51 | 8.3 | 149.5 | 74.2 | 23.6 | 2.6 |
| 2026-02-08 02:25 | 239.3 | 404.1 | 113.4 | 28.9 | 29.8 | 12.3 | 41.5 | 5.6 | 0.65 | 0.53 | 8.3 | 150.4 | 74.9 | 24.9 | 2.7 |
| 2026-02-08 02:30 | 239.4 | 406.0 | 0.3 | 28.4 | 30.6 | 12.3 | 41.1 | 5.2 | 0.74 | 0.59 | 8.5 | 149.8 | 73.9 | 25.9 | 2.6 |
| 2026-02-08 02:35 | 239.2 | 402.0 | 112.5 | 28.7 | 31.3 | 12.6 | 40.8 | 5.1 | 0.59 | 0.57 | 8.6 | 150.6 | 73.8 | 24.1 | 2.5 |
| 2026-02-08 02:40 | 239.1 | 407.6 | 1.0 | 29.2 | 31.9 | 13.2 | 41.4 | 5.3 | 0.76 | 0.7 | 8.8 | 149.7 | 73.7 | 23.7 | 2.5 |
| 2026-02-08 02:45 | 236.4 | 405.2 | 1.6 | 27.7 | 30.2 | 12.6 | 39.7 | 5.4 | 0.64 | 0.68 | 8.6 | 149.4 | 74.5 | 23.2 | 2.5 |
| 2026-02-08 02:50 | 237.4 | 403.2 | 5.2 | 28.1 | 29.3 | 12.7 | 37.3 | 5.3 | 0.52 | 0.58 | 8.6 | 149.3 | 73.1 | 23.3 | 2.5 |
| 2026-02-08 02:55 | 240.2 | 402.3 | 2.5 | 30.8 | 30.5 | 12.5 | 39.1 | 5.3 | 0.62 | 0.71 | 9.0 | 149.1 | 71.8 | 23.9 | 2.4 |
| 2026-02-08 03:00 | 238.9 | 399.1 | 4.2 | 30.2 | 27.6 | 12.5 | 39.1 | 5.5 | 0.62 | 0.69 | 8.5 | 148.4 | 70.1 | 23.7 | 2.5 |
| 2026-02-08 03:05 | 238.4 | 396.7 | 1.5 | 29.1 | 26.0 | 12.9 | 38.0 | 5.7 | 0.61 | 0.6 | 8.7 | 148.5 | 71.8 | 23.9 | 2.5 |
| 2026-02-08 03:10 | 238.2 | 397.3 | 0.4 | 28.2 | 26.1 | 12.5 | 40.9 | 5.4 | 0.72 | 0.64 | 8.7 | 148.0 | 70.3 | 25.8 | 2.7 |
| 2026-02-08 03:15 | 236.6 | 395.5 | 2.7 | 27.3 | 25.8 | 12.4 | 39.9 | 5.7 | 0.82 | 0.74 | 8.9 | 148.5 | 67.8 | 24.1 | 2.5 |
| 2026-02-08 03:20 | 236.2 | 394.4 | 112.5 | 29.4 | 29.9 | 12.7 | 37.4 | 5.5 | 0.68 | 0.55 | 8.8 | 148.0 | 69.3 | 22.5 | 2.4 |
| 2026-02-08 03:25 | 235.3 | 393.7 | 110.7 | 28.2 | 30.9 | 12.5 | 39.1 | 5.4 | 0.59 | 0.65 | 8.7 | 147.6 | 68.7 | 23.0 | 2.4 |
| 2026-02-08 03:30 | 235.5 | 395.9 | 111.2 | 28.5 | 28.4 | 12.6 | 38.9 | 5.2 | 0.74 | 0.65 | 8.4 | 148.9 | 72.8 | 21.8 | 2.5 |
| 2026-02-08 03:35 | 234.1 | 393.5 | 112.0 | 27.3 | 27.5 | 12.7 | 40.5 | 5.4 | 0.72 | 0.66 | 8.7 | 148.3 | 69.0 | 22.2 | 2.5 |
| 2026-02-08 03:40 | 233.9 | 391.5 | 110.3 | 26.2 | 27.6 | 12.6 | 41.2 | 5.4 | 0.6 | 0.6 | 8.4 | 148.4 | 70.2 | 22.8 | 2.4 |
| 2026-02-08 03:45 | 233.5 | 388.9 | 109.2 | 27.2 | 27.0 | 12.0 | 40.9 | 5.6 | 0.74 | 0.66 | 8.5 | 148.9 | 68.5 | 22.5 | 2.3 |
| 2026-02-08 03:50 | 234.6 | 393.7 | 112.3 | 27.0 | 27.6 | 12.8 | 41.0 | 5.7 | 0.71 | 0.58 | 8.5 | 148.1 | 69.0 | 22.5 | 2.4 |
| 2026-02-08 03:55 | 235.6 | 385.4 | 107.8 | 27.3 | 27.4 | 12.8 | 38.8 | 5.8 | 0.68 | 0.5 | 8.2 | 147.7 | 68.7 | 23.3 | 2.3 |
| 2026-02-08 04:00 | 232.8 | 394.1 | 112.8 | 26.7 | 29.9 | 12.4 | 41.2 | 5.6 | 0.52 | 0.53 | 8.5 | 147.7 | 68.3 | 21.9 | 2.4 |
| 2026-02-08 04:05 | 237.4 | 390.0 | 112.8 | 28.0 | 29.2 | 12.7 | 38.8 | 5.6 | 0.6 | 0.56 | 8.2 | 149.5 | 66.8 | 21.9 | 2.3 |
| 2026-02-08 04:10 | 237.5 | 390.3 | 2.2 | 27.3 | 27.8 | 12.4 | 37.2 | 5.6 | 0.67 | 0.66 | 8.4 | 149.4 | 67.0 | 23.0 | 2.3 |
| 2026-02-08 04:15 | 234.9 | 391.1 | 1.9 | 27.2 | 28.8 | 12.1 | 37.2 | 5.4 | 0.54 | 0.72 | 8.2 | 149.6 | 66.7 | 21.5 | 2.5 |
| 2026-02-08 04:20 | 232.9 | 393.6 | 2.6 | 27.5 | 27.0 | 11.5 | 38.6 | 5.6 | 0.58 | 0.62 | 9.0 | 148.4 | 68.3 | 21.3 | 2.4 |
| 2026-02-08 04:25 | 234.4 | 390.2 | 0.8 | 27.4 | 28.4 | 12.5 | 39.2 | 5.8 | 0.63 | 0.68 | 8.2 | 148.4 | 65.7 | 22.1 | 2.3 |
| 2026-02-08 04:30 | 236.3 | 392.2 | 110.8 | 29.1 | 29.8 | 13.4 | 42.3 | 5.5 | 0.67 | 0.62 | 8.8 | 147.8 | 66.5 | 21.9 | 2.3 |
| 2026-02-08 04:35 | 236.9 | 392.1 | 111.8 | 27.4 | 27.5 | 12.1 | 41.1 | 5.7 | 0.62 | 0.67 | 8.7 | 150.1 | 69.1 | 22.0 | 2.5 |
| 2026-02-08 04:40 | 234.7 | 400.2 | 6.6 | 27.3 | 27.6 | 12.6 | 38.6 | 5.2 | 0.67 | 0.61 | 8.5 | 148.7 | 69.1 | 22.3 | 2.5 |
| 2026-02-08 04:45 | 235.8 | 393.4 | 114.3 | 28.7 | 27.3 | 12.4 | 40.1 | 5.5 | 0.78 | 0.66 | 8.5 | 147.7 | 69.0 | 22.9 | 2.5 |
| 2026-02-08 04:50 | 235.3 | 392.9 | 2.3 | 28.2 | 28.6 | 13.0 | 37.7 | 5.4 | 0.72 | 0.62 | 8.0 | 148.6 | 66.6 | 21.7 | 2.5 |

… (8,005 more rows and more columns in the original file)

## throughput\_tests\_2026-03-01.txt

[Open the file](inputs/throughput_tests_2026-03-01.txt) · text, 17 KB

```
Throughput tests for BNM, Sunday 1 March 2026, L. Moretti / LFS NOC
Laptops: PLANT (10.42.9.200, plant server room), PIT (10.43.9.200), HUB (10.41.9.200,
Lake Ave cage), DR (10.46.9.200, Elk Grove). All on 1G switch ports, iperf 3.16, all
tests 60 s. Run early so as not to bother anybody. Nightly array job had already
finished. Window left at the OS setting on the laptops unless -w is shown
(sysctl shows 262144 max, same build the customer uses on their servers).

### ping plant -> DR, 50 x 64 B
50 packets transmitted, 50 received, 0% packet loss
rtt min/avg/max/mdev = 16.6/16.8/17.3/0.1 ms

### ping hub -> DR
50 packets transmitted, 50 received, 0% packet loss
rtt min/avg/max/mdev = 12.8/12.9/13.2/0.1 ms

### A1  06:40  plant -> DR, one stream
$ iperf3 -c 10.46.9.200 -t 60 -i 10
Connecting to host 10.46.9.200, port 5201
[  5] local 10.42.9.200 port 50112 connected to 10.46.9.200 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]  0.00-10.00  sec   145.3 MBytes  121.8 Mbits/sec     0   256 KBytes
[  5] 10.00-20.00  sec   147.2 MBytes  123.4 Mbits/sec     0   256 KBytes
[  5] 20.00-30.00  sec   147.8 MBytes  124.0 Mbits/sec     0   256 KBytes
[  5] 30.00-40.00  sec   148.2 MBytes  124.3 Mbits/sec     0   256 KBytes
[  5] 40.00-50.00  sec   148.6 MBytes  124.7 Mbits/sec     0   256 KBytes
[  5] 50.00-60.00  sec   148.0 MBytes  124.2 Mbits/sec     0   256 KBytes
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
[  5]  0.00-60.00  sec   0.86 GBytes  123.7 Mbits/sec     0   sender

### A2  06:45  plant -> DR, four streams
$ iperf3 -c 10.46.9.200 -t 60 -i 10 -P 4
Connecting to host 10.46.9.200, port 5201
[  5] local 10.42.9.200 port 50112 connected to 10.46.9.200 port 5201
[  7] local 10.42.9.200 port 50114 connected to 10.46.9.200 port 5201
[  9] local 10.42.9.200 port 50116 connected to 10.46.9.200 port 5201
[ 11] local 10.42.9.200 port 50118 connected to 10.46.9.200 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]  0.00-10.00  sec    53.4 MBytes   44.8 Mbits/sec    49   105 KBytes
[  7]  0.00-10.00  sec    56.4 MBytes   47.3 Mbits/sec    85   111 KBytes
[  9]  0.00-10.00  sec    51.8 MBytes   43.5 Mbits/sec    42   102 KBytes
[ 11]  0.00-10.00  sec    54.0 MBytes   45.3 Mbits/sec    85   106 KBytes
[SUM]  0.00-10.00  sec   215.7 MBytes  181.0 Mbits/sec   261
[  5] 10.00-20.00  sec    54.4 MBytes   45.6 Mbits/sec    34   107 KBytes
[  7] 10.00-20.00  sec    57.1 MBytes   47.9 Mbits/sec    43   112 KBytes
[  9] 10.00-20.00  sec    52.4 MBytes   44.0 Mbits/sec    53   103 KBytes
[ 11] 10.00-20.00  sec    54.9 MBytes   46.1 Mbits/sec    69   108 KBytes
[SUM] 10.00-20.00  sec   218.8 MBytes  183.6 Mbits/sec   199
[  5] 20.00-30.00  sec    54.3 MBytes   45.6 Mbits/sec    52   107 KBytes
[  7] 20.00-30.00  sec    57.2 MBytes   48.0 Mbits/sec    73   113 KBytes
[  9] 20.00-30.00  sec    52.2 MBytes   43.8 Mbits/sec    57   103 KBytes
[ 11] 20.00-30.00  sec    54.9 MBytes   46.0 Mbits/sec    58   108 KBytes
[SUM] 20.00-30.00  sec   218.6 MBytes  183.4 Mbits/sec   240
[  5] 30.00-40.00  sec    54.1 MBytes   45.4 Mbits/sec    61   106 KBytes
[  7] 30.00-40.00  sec    57.1 MBytes   47.9 Mbits/sec    56   112 KBytes
[  9] 30.00-40.00  sec    52.4 MBytes   43.9 Mbits/sec    54   103 KBytes
[ 11] 30.00-40.00  sec    54.8 MBytes   46.0 Mbits/sec    40   108 KBytes
[SUM] 30.00-40.00  sec   218.4 MBytes  183.2 Mbits/sec   211
[  5] 40.00-50.00  sec    54.4 MBytes   45.6 Mbits/sec    44   107 KBytes
[  7] 40.00-50.00  sec    57.4 MBytes   48.1 Mbits/sec    71   113 KBytes
[  9] 40.00-50.00  sec    52.2 MBytes   43.7 Mbits/sec    65   103 KBytes
[ 11] 40.00-50.00  sec    54.8 MBytes   46.0 Mbits/sec    61   108 KBytes
[SUM] 40.00-50.00  sec   218.8 MBytes  183.5 Mbits/sec   241
[  5] 50.00-60.00  sec    54.4 MBytes   45.6 Mbits/sec    30   107 KBytes
[  7] 50.00-60.00  sec    57.0 MBytes   47.9 Mbits/sec    57   112 KBytes
[  9] 50.00-60.00  sec    52.8 MBytes   44.3 Mbits/sec    42   104 KBytes
[ 11] 50.00-60.00  sec    55.2 MBytes   46.3 Mbits/sec    44   109 KBytes
[SUM] 50.00-60.00  sec   219.4 MBytes  184.1 Mbits/sec   173
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
[  5]  0.00-60.00  sec   0.32 GBytes   45.4 Mbits/sec   270   sender
[  7]  0.00-60.00  sec   0.33 GBytes   47.8 Mbits/sec   385   sender
[  9]  0.00-60.00  sec   0.31 GBytes   43.9 Mbits/sec   313   sender
[ 11]  0.00-60.00  sec   0.32 GBytes   46.0 Mbits/sec   357   sender
[SUM]  0.00-60.00  sec   1.28 GBytes  183.1 Mbits/sec  1325   sender

### A3  06:50  plant -> DR, one stream, bigger window
$ iperf3 -c 10.46.9.200 -t 60 -i 10 -w 4M
Connecting to host 10.46.9.200, port 5201
[  5] local 10.42.9.200 port 50112 connected to 10.46.9.200 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]  0.00-10.00  sec   214.1 MBytes  179.6 Mbits/sec    93   423 KBytes
[  5] 10.00-20.00  sec   218.9 MBytes  183.7 Mbits/sec   134   433 KBytes
[  5] 20.00-30.00  sec   219.8 MBytes  184.4 Mbits/sec   136   434 KBytes
[  5] 30.00-40.00  sec   218.4 MBytes  183.2 Mbits/sec   142   432 KBytes
[  5] 40.00-50.00  sec   217.1 MBytes  182.2 Mbits/sec   115   429 KBytes
[  5] 50.00-60.00  sec   218.9 MBytes  183.6 Mbits/sec   106   432 KBytes
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
[  5]  0.00-60.00  sec   1.28 GBytes  182.8 Mbits/sec   726   sender

### B1  07:05  hub -> DR, one stream
$ iperf3 -c 10.46.9.200 -t 60 -i 10
Connecting to host 10.46.9.200, port 5201
[  5] local 10.41.9.200 port 50112 connected to 10.46.9.200 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]  0.00-10.00  sec   190.0 MBytes  159.4 Mbits/sec     0   256 KBytes
[  5] 10.00-20.00  sec   192.7 MBytes  161.7 Mbits/sec     0   256 KBytes
[  5] 20.00-30.00  sec   193.2 MBytes  162.1 Mbits/sec     0   256 KBytes
[  5] 30.00-40.00  sec   192.5 MBytes  161.5 Mbits/sec     0   256 KBytes
[  5] 40.00-50.00  sec   192.6 MBytes  161.6 Mbits/sec     0   256 KBytes
[  5] 50.00-60.00  sec   192.9 MBytes  161.9 Mbits/sec     0   256 KBytes
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
[  5]  0.00-60.00  sec   1.13 GBytes  161.3 Mbits/sec     0   sender

### B2  07:10  hub -> DR, four streams
$ iperf3 -c 10.46.9.200 -t 60 -i 10 -P 4
Connecting to host 10.46.9.200, port 5201
[  5] local 10.41.9.200 port 50112 connected to 10.46.9.200 port 5201
[  7] local 10.41.9.200 port 50114 connected to 10.46.9.200 port 5201
[  9] local 10.41.9.200 port 50116 connected to 10.46.9.200 port 5201
[ 11] local 10.41.9.200 port 50118 connected to 10.46.9.200 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]  0.00-10.00  sec   133.0 MBytes  111.5 Mbits/sec    17   202 KBytes
[  7]  0.00-10.00  sec   136.5 MBytes  114.5 Mbits/sec    14   207 KBytes
[  9]  0.00-10.00  sec   131.3 MBytes  110.2 Mbits/sec    14   199 KBytes
[ 11]  0.00-10.00  sec   136.9 MBytes  114.8 Mbits/sec    20   207 KBytes
[SUM]  0.00-10.00  sec   537.6 MBytes  451.0 Mbits/sec    65
[  5] 10.00-20.00  sec   134.4 MBytes  112.8 Mbits/sec    15   204 KBytes
[  7] 10.00-20.00  sec   138.3 MBytes  116.0 Mbits/sec    16   210 KBytes
[  9] 10.00-20.00  sec   133.3 MBytes  111.8 Mbits/sec    25   202 KBytes
[ 11] 10.00-20.00  sec   137.7 MBytes  115.5 Mbits/sec    20   209 KBytes
[SUM] 10.00-20.00  sec   543.7 MBytes  456.1 Mbits/sec    76
[  5] 20.00-30.00  sec   134.9 MBytes  113.2 Mbits/sec    19   204 KBytes
[  7] 20.00-30.00  sec   138.0 MBytes  115.8 Mbits/sec    29   209 KBytes
[  9] 20.00-30.00  sec   133.7 MBytes  112.2 Mbits/sec    15   203 KBytes
[ 11] 20.00-30.00  sec   137.4 MBytes  115.2 Mbits/sec    20   208 KBytes
[SUM] 20.00-30.00  sec   544.1 MBytes  456.4 Mbits/sec    83
[  5] 30.00-40.00  sec   134.8 MBytes  113.0 Mbits/sec    23   204 KBytes
[  7] 30.00-40.00  sec   137.8 MBytes  115.6 Mbits/sec    19   209 KBytes
[  9] 30.00-40.00  sec   133.6 MBytes  112.1 Mbits/sec    19   202 KBytes
[ 11] 30.00-40.00  sec   138.5 MBytes  116.2 Mbits/sec    19   210 KBytes
[SUM] 30.00-40.00  sec   544.6 MBytes  456.9 Mbits/sec    80
[  5] 40.00-50.00  sec   135.0 MBytes  113.2 Mbits/sec    32   205 KBytes
[  7] 40.00-50.00  sec   138.3 MBytes  116.0 Mbits/sec    13   210 KBytes
[  9] 40.00-50.00  sec   134.9 MBytes  113.2 Mbits/sec    23   204 KBytes
[ 11] 40.00-50.00  sec   137.9 MBytes  115.7 Mbits/sec    26   209 KBytes
[SUM] 40.00-50.00  sec   546.1 MBytes  458.1 Mbits/sec    94
[  5] 50.00-60.00  sec   135.0 MBytes  113.2 Mbits/sec    18   205 KBytes
[  7] 50.00-60.00  sec   137.7 MBytes  115.5 Mbits/sec    16   209 KBytes
[  9] 50.00-60.00  sec   134.0 MBytes  112.4 Mbits/sec    27   203 KBytes
[ 11] 50.00-60.00  sec   138.2 MBytes  115.9 Mbits/sec    24   209 KBytes
[SUM] 50.00-60.00  sec   544.9 MBytes  457.1 Mbits/sec    85
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
[  5]  0.00-60.00  sec   0.79 GBytes  112.8 Mbits/sec   124   sender
[  7]  0.00-60.00  sec   0.81 GBytes  115.6 Mbits/sec   107   sender
[  9]  0.00-60.00  sec   0.78 GBytes  112.0 Mbits/sec   123   sender
[ 11]  0.00-60.00  sec   0.81 GBytes  115.6 Mbits/sec   129   sender
[SUM]  0.00-60.00  sec   3.18 GBytes  455.9 Mbits/sec   483   sender

### B3  07:15  hub -> DR, one stream, bigger window
$ iperf3 -c 10.46.9.200 -t 60 -i 10 -w 4M
Connecting to host 10.46.9.200, port 5201
[  5] local 10.41.9.200 port 50112 connected to 10.46.9.200 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]  0.00-10.00  sec   543.4 MBytes  455.8 Mbits/sec    25   825 KBytes
[  5] 10.00-20.00  sec   548.1 MBytes  459.8 Mbits/sec    34   832 KBytes
[  5] 20.00-30.00  sec   545.2 MBytes  457.4 Mbits/sec    27   828 KBytes
[  5] 30.00-40.00  sec   547.5 MBytes  459.3 Mbits/sec    41   831 KBytes
[  5] 40.00-50.00  sec   546.4 MBytes  458.3 Mbits/sec    37   829 KBytes
[  5] 50.00-60.00  sec   549.1 MBytes  460.6 Mbits/sec    39   834 KBytes
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
[  5]  0.00-60.00  sec   3.20 GBytes  458.5 Mbits/sec   203   sender

### ping pit -> hub
50 packets transmitted, 50 received, 0% packet loss
rtt min/avg/max/mdev = 5.9/6.1/6.6/0.2 ms

### C1  07:30  pit -> hub, one stream
$ iperf3 -c 10.41.9.200 -t 60 -i 10
Connecting to host 10.41.9.200, port 5201
[  5] local 10.43.9.200 port 50112 connected to 10.41.9.200 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]  0.00-10.00  sec    47.8 MBytes   40.1 Mbits/sec   459   34 KBytes
[  5] 10.00-20.00  sec    45.6 MBytes   38.3 Mbits/sec   600   32 KBytes
[  5] 20.00-30.00  sec    46.4 MBytes   38.9 Mbits/sec   425   33 KBytes
[  5] 30.00-40.00  sec    46.9 MBytes   39.3 Mbits/sec   317   33 KBytes
[  5] 40.00-50.00  sec    41.0 MBytes   34.4 Mbits/sec   493   29 KBytes
[  5] 50.00-60.00  sec    46.4 MBytes   39.0 Mbits/sec   571   33 KBytes
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
[  5]  0.00-60.00  sec   0.27 GBytes   38.3 Mbits/sec  2865   sender

### C2  07:35  pit -> hub, eight streams
$ iperf3 -c 10.41.9.200 -t 60 -i 10 -P 8
Connecting to host 10.41.9.200, port 5201
[  5] local 10.43.9.200 port 50112 connected to 10.41.9.200 port 5201
[  7] local 10.43.9.200 port 50114 connected to 10.41.9.200 port 5201
[  9] local 10.43.9.200 port 50116 connected to 10.41.9.200 port 5201
[ 11] local 10.43.9.200 port 50118 connected to 10.41.9.200 port 5201
[ 13] local 10.43.9.200 port 50120 connected to 10.41.9.200 port 5201
[ 15] local 10.43.9.200 port 50122 connected to 10.41.9.200 port 5201
[ 17] local 10.43.9.200 port 50124 connected to 10.41.9.200 port 5201
[ 19] local 10.43.9.200 port 50126 connected to 10.41.9.200 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]  0.00-10.00  sec    14.7 MBytes   12.3 Mbits/sec   168   10 KBytes
[  7]  0.00-10.00  sec    17.6 MBytes   14.8 Mbits/sec   337   12 KBytes
[  9]  0.00-10.00  sec    13.3 MBytes   11.1 Mbits/sec   356   9 KBytes
[ 11]  0.00-10.00  sec    13.9 MBytes   11.6 Mbits/sec   144   9 KBytes
[ 13]  0.00-10.00  sec    14.0 MBytes   11.7 Mbits/sec   231   10 KBytes
[ 15]  0.00-10.00  sec    17.4 MBytes   14.6 Mbits/sec   212   12 KBytes
[ 17]  0.00-10.00  sec    12.9 MBytes   10.8 Mbits/sec   246   9 KBytes
[ 19]  0.00-10.00  sec    14.3 MBytes   12.0 Mbits/sec   204   10 KBytes
[SUM]  0.00-10.00  sec   118.0 MBytes   99.0 Mbits/sec  1898
[  5] 10.00-20.00  sec    15.1 MBytes   12.7 Mbits/sec   336   10 KBytes
[  7] 10.00-20.00  sec    15.2 MBytes   12.8 Mbits/sec   203   10 KBytes
[  9] 10.00-20.00  sec    13.1 MBytes   11.0 Mbits/sec   272   9 KBytes
[ 11] 10.00-20.00  sec    12.6 MBytes   10.5 Mbits/sec   223   9 KBytes
[ 13] 10.00-20.00  sec    11.6 MBytes    9.7 Mbits/sec   394   8 KBytes
[ 15] 10.00-20.00  sec    16.1 MBytes   13.5 Mbits/sec   200   11 KBytes
[ 17] 10.00-20.00  sec    14.9 MBytes   12.5 Mbits/sec   353   10 KBytes
[ 19] 10.00-20.00  sec    10.4 MBytes    8.7 Mbits/sec   228   7 KBytes
[SUM] 10.00-20.00  sec   108.9 MBytes   91.4 Mbits/sec  2209
[  5] 20.00-30.00  sec    13.9 MBytes   11.7 Mbits/sec   307   10 KBytes
[  7] 20.00-30.00  sec    13.8 MBytes   11.6 Mbits/sec   249   9 KBytes
[  9] 20.00-30.00  sec    15.3 MBytes   12.8 Mbits/sec   387   10 KBytes
[ 11] 20.00-30.00  sec    17.7 MBytes   14.9 Mbits/sec   230   12 KBytes
[ 13] 20.00-30.00  sec    13.0 MBytes   10.9 Mbits/sec   443   9 KBytes
[ 15] 20.00-30.00  sec    12.6 MBytes   10.6 Mbits/sec   227   9 KBytes
[ 17] 20.00-30.00  sec    13.4 MBytes   11.3 Mbits/sec   297   9 KBytes
[ 19] 20.00-30.00  sec    17.0 MBytes   14.3 Mbits/sec   290   12 KBytes
[SUM] 20.00-30.00  sec   116.8 MBytes   98.0 Mbits/sec  2430
[  5] 30.00-40.00  sec    13.0 MBytes   10.9 Mbits/sec   298   9 KBytes
[  7] 30.00-40.00  sec    14.5 MBytes   12.2 Mbits/sec   389   10 KBytes
[  9] 30.00-40.00  sec    15.3 MBytes   12.9 Mbits/sec   176   11 KBytes
[ 11] 30.00-40.00  sec    11.9 MBytes   10.0 Mbits/sec   361   8 KBytes
[ 13] 30.00-40.00  sec    13.7 MBytes   11.5 Mbits/sec   125   9 KBytes
[ 15] 30.00-40.00  sec    13.3 MBytes   11.2 Mbits/sec   265   9 KBytes
[ 17] 30.00-40.00  sec    15.4 MBytes   12.9 Mbits/sec   197   11 KBytes
[ 19] 30.00-40.00  sec    16.3 MBytes   13.7 Mbits/sec   317   11 KBytes
[SUM] 30.00-40.00  sec   113.6 MBytes   95.3 Mbits/sec  2128
[  5] 40.00-50.00  sec    13.3 MBytes   11.2 Mbits/sec   252   9 KBytes
[  7] 40.00-50.00  sec    17.3 MBytes   14.5 Mbits/sec   378   12 KBytes
[  9] 40.00-50.00  sec    17.1 MBytes   14.3 Mbits/sec   286   12 KBytes
[ 11] 40.00-50.00  sec    15.9 MBytes   13.3 Mbits/sec   255   11 KBytes
[ 13] 40.00-50.00  sec    14.6 MBytes   12.2 Mbits/sec   208   10 KBytes
[ 15] 40.00-50.00  sec    14.4 MBytes   12.1 Mbits/sec   259   10 KBytes
[ 17] 40.00-50.00  sec    18.2 MBytes   15.2 Mbits/sec   252   13 KBytes
[ 19] 40.00-50.00  sec    17.5 MBytes   14.7 Mbits/sec   352   12 KBytes
[SUM] 40.00-50.00  sec   128.3 MBytes  107.6 Mbits/sec  2242
[  5] 50.00-60.00  sec    14.3 MBytes   12.0 Mbits/sec   342   10 KBytes
[  7] 50.00-60.00  sec    10.1 MBytes    8.5 Mbits/sec   271   7 KBytes
[  9] 50.00-60.00  sec    17.1 MBytes   14.3 Mbits/sec   106   12 KBytes
[ 11] 50.00-60.00  sec    11.7 MBytes    9.9 Mbits/sec   334   8 KBytes
[ 13] 50.00-60.00  sec    14.3 MBytes   12.0 Mbits/sec   192   10 KBytes
[ 15] 50.00-60.00  sec    13.7 MBytes   11.5 Mbits/sec   229   9 KBytes
[ 17] 50.00-60.00  sec    14.6 MBytes   12.3 Mbits/sec   295   10 KBytes
[ 19] 50.00-60.00  sec    14.5 MBytes   12.1 Mbits/sec   220   10 KBytes
[SUM] 50.00-60.00  sec   110.3 MBytes   92.5 Mbits/sec  1989
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
[  5]  0.00-60.00  sec   0.08 GBytes   11.8 Mbits/sec  1703   sender
[  7]  0.00-60.00  sec   0.09 GBytes   12.4 Mbits/sec  1827   sender
[  9]  0.00-60.00  sec   0.09 GBytes   12.7 Mbits/sec  1583   sender
[ 11]  0.00-60.00  sec   0.08 GBytes   11.7 Mbits/sec  1547   sender
[ 13]  0.00-60.00  sec   0.08 GBytes   11.3 Mbits/sec  1593   sender
[ 15]  0.00-60.00  sec   0.09 GBytes   12.3 Mbits/sec  1392   sender
[ 17]  0.00-60.00  sec   0.09 GBytes   12.5 Mbits/sec  1640   sender
[ 19]  0.00-60.00  sec   0.09 GBytes   12.6 Mbits/sec  1611   sender
[SUM]  0.00-60.00  sec   0.68 GBytes   97.3 Mbits/sec  12896   sender

### C3  07:40  pit -> hub, UDP, 150 Mbit/s paced
$ iperf3 -c 10.41.9.200 -t 60 -u -b 150M --pacing-timer 100
[ ID] Interval           Transfer     Bitrate         Jitter    Lost/Total Datagrams
[  5]  0.00-60.00  sec  1.05 GBytes   150 Mbits/sec  0.000 ms  0/776940 (0%)  sender
[  5]  0.00-60.00  sec  1.05 GBytes   150 Mbits/sec  0.021 ms  9/776940 (0.0012%)  receiver

-- LM: plant A2/A3 came in under hub B2/B3, put it down to the laptop, did not chase it.
   Pit C1/C2 speak for themselves, they need a bigger pipe.
```
