# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DR\_plan\_v3.2\_network\_sections.docx

[Open the file](inputs/DR_plan_v3.2_network_sections.docx) · Word document, 37 KB

#### Corriente Cold Storage Co.

##### IT Disaster Recovery Plan v3.2: network and data sections

Owner: Sharon Crawford, Risk and Compliance. Technical owner: Kavita Daniels. Approved December 4, 2025. Sections 1, 3, 6 (facilities, people, communications tree) are in the full plan.

##### 2. Design scenario

Scenario A, loss of the Vernon data room. Fire, sprinkler discharge, cooling or power failure puts the servers, storage and core switch out of use for days or weeks. The freezer, dock and office floors at Vernon stay open. The Westline and backup circuits enter at the MPOE, which is a separate room on separate power, and the spare router and floor switches held there keep the floors connected.

All server workloads in the Vernon data room are restarted on the standby servers in Dallas: warehouse management (WMS), ERP, files, print, label images and voice. Nothing runs at Vernon. Every user and scanner, at Vernon, Wilmington, Commerce and Ontario, then works against Dallas across the Westline network. The company is expected to work at full volume, including in peak weeks.

While the data room is down, replication from Vernon to Dallas stops.

##### 4. Objectives

| Measure                            | Objective                                                                                                                                                                                    |
|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Recovery time (RTO), all workloads | 4 hours                                                                                                                                                                                      |
| Recovery point (RPO), WMS and ERP  | 15 minutes: no more than the last 15 minutes of committed transactions may be lost, at whatever hour the loss occurs                                                                         |
| Failback                           | Full reseed of the protected volumes from Dallas to the rebuilt Vernon storage, complete within 5 days, while the company keeps working from Dallas. Protected volumes: 6.8 TB at 12/01/2025 |

##### 5. Network basis

Dallas connects to the Westline network at 200 Mbps. The rate was set in 2023 from the sum of the busiest five-minute readings at Wilmington, Commerce and Ontario (about 120 Mbps) plus two thirds for growth.

Vernon has two circuits, Westline and Palo Verde Broadband, from different providers, so that loss of one leaves the other.

##### 7. Test record

| Item                           | Result                                                                                             |
|--------------------------------|----------------------------------------------------------------------------------------------------|
| Date                           | Sunday, November 16, 2025, 09:00 to 13:30                                                          |
| Scope                          | WMS, ERP and files started in Dallas. 22 testers at Commerce signed on and ran the standard script |
| Time to services up            | 2 h 50 min                                                                                         |
| Replication at time of cutover | Last transaction applied in Dallas was 2 minutes old                                               |
| Dallas circuit during test     | Peak 14 Mbps                                                                                       |
| Outcome                        | PASS                                                                                               |

##### 8. Insurer statement (renewal due April 30, 2026)

To be signed by Risk and Compliance on advice from IT. Wording supplied by the underwriter:

"Following loss of the primary data room at any time, including at peak operating load, the insured can (1) resume critical systems for all sites within 4 hours, and (2) do so with loss of no more than 15 minutes of transaction data. (3) The primary site is served by two physically separate communications paths."

## WAN\_circuit\_inventory.xlsx

[Open the file](inputs/WAN_circuit_inventory.xlsx) · Excel workbook, 9 KB

**Sheet: Circuits**

| WAN circuit inventory, last edited 04/09/2026 (E. Scott) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Circuit ID | Site code | Provider | Service | Rate (Mbps) | Physical | MRC (\$) | Term ends | Role | Path / entrance | Baseline RTT from Vernon (ms) | Notes |
| WL-ETH-20418 | VER | Westline | Switched Ethernet WAN | 500 | 1G fiber | 2950 | 05/31/2028 | Primary, hub | 26th St entrance, NTE in MPOE | n/a | MPOE is a separate room from the data room, own UPS + generator leg |
| PV-DIA-77120 | VER | Palo Verde Broadband | Internet (DIA) + IPsec Tunnel90 to Dallas | 200 | 1G fiber | 980 | 11/30/2027 | Backup | Diverse = Y (per PV sales order 2022-11) | via Dallas | Spokes reach Vernon through Dallas when Westline VER is down |
| WL-ETH-20422 | WIL | Westline | Switched Ethernet WAN | 100 | 1G copper | 1180 | 05/31/2027 | Primary |   | 2.1 | No backup |
| WL-ETH-20425 | COM | Westline | Switched Ethernet WAN | 100 | 1G copper | 1140 | 05/31/2027 | Primary |   | 1.4 | No backup |
| WL-ETH-20431 | ONT | Westline | Switched Ethernet WAN | 100 | 1G fiber | 1260 | 05/31/2027 | Primary |   | 3.2 | RF scanners, 44 handhelds + 14 truck mounts |
| CBL-ONT-03 | ONT | Inland Cable Business | Cable broadband + IPsec Tunnel90 | 50 | coax | 189 | month to month | Backup | aerial, rear lot | 27 | In service 3/2/2026, fails over automatically |
| WL-ETH-31807 | DAL | Westline | Switched Ethernet WAN | 200 | 1G fiber | 2240 | 08/31/2027 | DR site | colo meet-me room | 35.8 | Receives replication; carries nothing else of note in normal running |
| COLO-NET-DAL | DAL | Colo blended internet | Internet + IPsec Tunnel90 | 200 | 1G copper | 310 | co-term with colo | VPN end for Vernon backup |   | 51 |   |

**Sheet: Sites**

| Code | Site | LAN | Headcount | Shift pattern (local) | Time zone | What it uses the Vernon servers for |
|---|---|---|---|---|---|---|
| VER | Vernon HQ/DC. Data room (servers, storage, core switch) plus freezer and dock floors | 10.10.0.0/16 | 142 | 24x6, heaviest 04:00-09:00 | Pacific | WMS, ERP, files, print, label images, voice. Floor clients reach the servers over the building LAN |
| WIL | Wilmington cross-dock | 10.20.0.0/16 | 46 | 04:00-20:00 | Pacific | WMS, voice, print |
| COM | Commerce office and dispatch | 10.30.0.0/16 | 58 | 06:00-18:00 | Pacific | ERP, files, voice |
| ONT | Ontario DC | 10.40.0.0/16 | 71 | 04:00-22:00 | Pacific | WMS, print, label images, voice |
| DAL | Dallas colocation (unstaffed) | 10.50.0.0/16 | 0 | - | Central | Standby servers and replica storage |

**Sheet: Other Q2 options**

| Non-Westline options priced for Q2 (Westline prices are on Q-88213) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ref | Provider | What | Added monthly (\$) | One-time (\$) | Term | Detail from provider |
| HP-2608 | Highpoint Microwave Networks | Licensed point-to-point microwave internet, Vernon roof, 200 Mbps symmetric | 690 | 2400 | 36 mo | Roof to Highpoint's own downtown Los Angeles tower site, then Highpoint fiber from there. Roof survey passed 3/30. Path availability design 99.99%. 20 business days. Runs IPsec to Dallas the same way as Palo Verde. |
| PV-5531 | Palo Verde Broadband | Vernon DIA 200 to 500 Mbps | 410 | 0 | 36 mo | Same fiber pair, rate change only. 10 business days. |
| KWX-400 | Kestrel Networks (lease via reseller) | WAN optimizer pair, Vernon + Dallas | 780 | 0 | 36 mo | "Up to 4x replication throughput" per datasheet. Trial units available. |

## Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf

[Open the file](inputs/Westline_MSA_WCS-2291_Schedule_ETH-4.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
MSA WCS-2291 / Schedule ETH-4 rev. 2023-05
Page 1
Service Schedule ETH-4
Switched Ethernet WAN Service
This Service Schedule is entered under Master Services Agreement WCS-2291 (the "MSA") between Westline
Carrier Services, LLC ("Westline") and Corriente Cold Storage Co. ("Customer"), effective June 1, 2023.
Capitalized terms not defined here have the meaning given in the MSA.
1. Service description
1.1 Westline will provide a private, any-to-any routed Ethernet wide area network connecting the Ports listed in
Exhibit A. The service demarcation at each site is the customer-facing interface of the Westline network termination
equipment ("NTE").
1.2 Each Port is delivered on a 1000BASE-X or 1000BASE-T physical handoff irrespective of the Committed
Information Rate ("CIR") purchased.
1.3 Traffic management. Westline meters traffic in each direction at the CIR of the Port to which it is delivered or
from which it is received. The committed burst size is twenty-five milliseconds at CIR (312,500 bytes at 100 Mbps;
625,000 bytes at 200 Mbps; 937,500 bytes at 300 Mbps; 1,562,500 bytes at 500 Mbps). Traffic above CIR and
committed burst is not queued and may be discarded without notice. Management of traffic offered to the service,
including by other Ports of the same Customer, is the responsibility of Customer.
1.4 Customer is responsible for all equipment, wiring, conditioned space and electrical power on its side of the
demarcation, and for electrical power to the NTE.
2. Definitions
2.1 "Outage" means a continuous period during which a Port is unable to pass traffic to and from the Westline
network, for which a trouble ticket was opened by Customer or by Westline while the Port was down. A Port that is
able to pass traffic to the Westline network is not in Outage because a Port at another Customer site is unavailable.
2.2 "Excluded Minutes" means minutes of an Outage attributable to: (a) Scheduled Maintenance as defined in
Section 3; (b) loss of power, equipment or wiring on the Customer side of the demarcation, or power to the NTE; (c)
acts or omissions of Customer; (d) suspension for non-payment. Damage to outside plant by third parties is not
excluded.
2.3 "Measured Month" means a calendar month. Total minutes in a Measured Month are the number of days in the
month multiplied by 1,440.
2.4 "MRC" means the monthly recurring charge for the affected Port in Exhibit A, excluding taxes and surcharges.
3. Scheduled maintenance
3.1 Westline may perform maintenance between 12:00 a.m. and 6:00 a.m., local time at the affected Port, on not less
than ten (10) calendar days' written notice stating the start and end of the maintenance window.
3.2 Scheduled Maintenance means only those minutes falling within the window stated in a notice that complies with
Section 3.1. Work performed outside the stated window, or under a notice that does not comply with Section 3.1, is
not Scheduled Maintenance.
4. Availability commitment
4.1 Westline commits that each Port will be available 99.95% of each Measured Month. Availability is calculated per
Port as: (Total minutes − (Outage minutes − Excluded Minutes)) ÷ Total minutes.
4.2 Measurement of an Outage. An Outage is measured from the opening to the closing of the trouble ticket, unless
Customer submits with its credit request time-stamped logs from the router connected to the Port, in which case the

--- page 2 of 3 ---
MSA WCS-2291 / Schedule ETH-4 rev. 2023-05
Page 2
loss and restoration of the routing adjacency with Westline recorded in those logs determine the start and end of the
Outage. Reachability tests from a Customer network management station are not evidence of Port status.
4.3 Credits for failure to meet the commitment in 4.1:
Port availability in Measured Month
Credit (% of MRC for that Port)
99.95% or higher
None
99.90% to less than 99.95%
5%
99.50% to less than 99.90%
10%
99.00% to less than 99.50%
25%
Less than 99.00%
50%
5. Performance commitments
5.1 Monthly average round-trip latency between Westline provider-edge routers: Los Angeles metro, 6 ms; Los
Angeles to Dallas, 42 ms.
5.2 Monthly average packet loss between Westline provider-edge routers: 0.10%. Packet loss is measured by
Westline active probes between provider-edge routers and does not include traffic discarded under Section 1.3.
5.3 Restoration objective: four hours for a Port down. This is an objective; no credit is due for missing it.
5.4 Credit for failure to meet 5.1 or 5.2 is 5% of MRC for each affected Port in the Measured Month.
6. Credit requests
6.1 A credit request must be in writing, identify the Port, the date, the start and end time and the trouble ticket number
of each Outage, and be received by Westline no later than sixty (60) days after the last day of the Measured Month in
which the Outage occurred. Credits not requested within that period are waived.
6.2 Total credits for a Port in a Measured Month will not exceed 50% of its MRC. Credits are applied to the second
invoice following approval.
6.3 Except for Section 7, credits are Customer's sole remedy for failure to meet the commitments in this Schedule.
7. Chronic outage
7.1 If a Port has three (3) or more Outages within any period of ninety (90) consecutive days, each having more than
sixty (60) minutes that are not Excluded Minutes, Customer may terminate service at that Port without early
termination charges.
7.2 The right in 7.1 must be exercised by written notice given within forty-five (45) days after the date of the third
such Outage, and lapses otherwise. The right does not depend on a credit having been requested or paid.
8. Term
8.1 The initial term of each Port is stated in Exhibit A. Early termination charge is 60% of MRC for the months
remaining in term.
8.2 Upgrades to CIR require a signed Order Form and may carry a new term for the affected Port.

--- page 3 of 3 ---
MSA WCS-2291 / Schedule ETH-4 rev. 2023-05
Page 3
Exhibit A: Ports
Port ID
Site
CIR
Handoff
MRC
Term ends
WL-ETH-20418
Vernon HQ/DC, 3180 E. 26th St,
Vernon CA
500 Mbps
1000BASE-LX
$2,950.00
05/31/2028
WL-ETH-20422
Wilmington cross-dock, 911 E.
Colon St, Wilmington CA
100 Mbps
1000BASE-T
$1,180.00
05/31/2027
WL-ETH-20425
Commerce office, 5600 E. Slauson
Ave, Commerce CA
100 Mbps
1000BASE-T
$1,140.00
05/31/2027
WL-ETH-20431
Ontario DC, 1740 S. Carlos Ave,
Ontario CA
100 Mbps
1000BASE-LX
$1,260.00
05/31/2027
WL-ETH-31807
Dallas colocation, 1950 N.
Stemmons Fwy, Dallas TX
200 Mbps
1000BASE-LX
$2,240.00
08/31/2027
Signed for Westline: M. Ross, Account Director, 05/18/2023
Signed for Customer: K. Daniels, Director of Information Technology, 05/19/2023
```

## Westline\_Quote\_Q-88213.pdf

[Open the file](inputs/Westline_Quote_Q-88213.pdf) · PDF, 3 KB

```
Q-88213 / Corriente Cold Storage Co.
Page 1
Quotation and Order Form Q-88213
Westline Carrier Services, LLC
Prepared for: Corriente Cold Storage Co., attn. Kavita Daniels
Prepared by: Michelle Ross, Account Director
Quote date: April 7, 2026    Valid until 5:00 p.m. Pacific, Friday, April 17, 2026
1. Services quoted
Item
Port
Change
Added MRC
One-time
Initial / sign to order
A
WL-ETH-20431 Ontario
100 to 300 Mbps
+ $640.00
$450.00
B1
WL-ETH-31807 Dallas
200 to 300 Mbps
+ $560.00
$450.00
B2
WL-ETH-31807 Dallas
200 to 500 Mbps
+ $1,150.00
$750.00
Bundle
A and B1 together
as above
+ $1,080.00
waived
Items may be ordered separately. B1 and B2 are alternatives. Added MRC is in addition to the MRC in Exhibit A of
Schedule ETH-4. Prices exclude taxes and surcharges.
2. Delivery
Target activation is 30 business days from acceptance. No change of NTE is needed for any item.
3. Term
Each Port ordered on this form carries a new 36-month term from activation.
4. Order terms
4.1 This Order Form is governed by MSA WCS-2291 and Schedule ETH-4.
4.2 Charges begin on activation.
4.3 In consideration of the pricing above, Customer releases Westline from all credits and other remedies under the
MSA that accrued before the Order Date and have not been posted to an invoice, whether or not requested. For
purposes of Section 7 of Schedule ETH-4, Outages before the Order Date are disregarded for all Ports.
4.4 Changes to this form are not effective unless initialed by both parties.
5. Acceptance
For Corriente Cold Storage Co.
For Westline Carrier Services, LLC
Name / title:
Signature:
Order Date:
Name / title:
Signature:
Date:
```

## Westline\_tickets\_and\_notices\_Q1.xlsx

[Open the file](inputs/Westline_tickets_and_notices_Q1.xlsx) · Excel workbook, 8 KB

**Sheet: Tickets**

| Westline customer portal: tickets, account WCS-2291, 01/01/2026 to 03/31/2026. All times US Central |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ticket | Port ID | Opened (CT) | Closed (CT) | Opened by | Type | Summary | Resolution | Westline chargeable minutes |
| TT-604118 | WL-ETH-20418 | 2026-01-06 10:14 | 2026-01-07 09:30 | Customer | Request | Copy of December invoice | Sent |   |
| TT-604771 | WL-ETH-20431 | 2026-01-14 11:20 | 2026-01-14 13:44 | Westline NOC | Outage | ONT Port down, LOS alarm | Failed line card at Ontario aggregation replaced | 144 |
| TT-605390 | WL-ETH-20425 | 2026-01-22 02:21 | 2026-01-22 05:06 | Westline NOC | Planned | COM Port down, CHG-11802 | Planned work complete | 0 |
| TT-605702 | WL-ETH-20418 | 2026-01-28 15:22 | 2026-01-28 16:20 | Customer | Trouble | Customer NMS reports all sites down | All five Ports up and passing traffic throughout. Customer found power fault on own access switch. Closed, no trouble found | 0 |
| TT-606233 | WL-ETH-20422 | 2026-02-05 03:06 | 2026-02-05 06:20 | Westline NOC | Planned | WIL Port down, CHG-11861 | Planned work complete | 0 |
| TT-606910 | WL-ETH-20431 | 2026-02-12 12:48 | 2026-02-13 15:10 | Customer | Performance | ONT intermittent packet loss, scanners freezing | Port clean. No errors. Closed, no trouble found | 0 |
| TT-607254 | WL-ETH-20418 | 2026-02-19 12:31 | 2026-02-19 16:10 | Westline NOC | Outage | VER Port down, LOS, multiple customers | Third-party dig damage to 144-ct cable, E. 26th St. Spliced. See RFO | 219 |
| TT-607588 | WL-ETH-20431 | 2026-02-24 04:46 | 2026-02-24 06:09 | Westline NOC | Outage | ONT Port down | Ontario aggregation node software fault, reloaded | 83 |
| TT-608011 | WL-ETH-31807 | 2026-03-02 14:05 | 2026-03-03 10:00 | Customer | Request | Confirm CHG-11920 window | Confirmed |   |
| TT-608349 | WL-ETH-31807 | 2026-03-08 00:31 | 2026-03-08 06:12 | Westline NOC | Planned | DAL Port down, CHG-11920 | Core router upgrade at Dallas, planned work complete. Rollback of first image added time | 0 |
| TT-608640 | WL-ETH-20431 | 2026-03-12 10:05 | 2026-03-12 12:15 | Westline NOC | Outage | ONT Port down, optical level alarm | Optic swapped at Ontario aggregation. Alarm clear on Westline side. No answer at customer contact, closed under 2-hour no-response policy | 130 |
| TT-608702 | WL-ETH-20431 | 2026-03-12 18:24 | 2026-03-12 19:09 | Westline NOC | Trouble | Follow-up to TT-608640, found at shift change | Westline interface had been left shut after optic swap. Enabled. Linked to TT-608640 | 45 |
| TT-608955 | WL-ETH-20431 | 2026-03-17 09:40 | 2026-03-20 16:02 | Customer | Performance | ONT packet loss, reopened by E. Scott | No fault on Port. See NOC e-mail 3/20 | 0 |
| TT-609014 | WL-ETH-20422 | 2026-03-19 13:20 | 2026-03-19 15:25 | Westline NOC | Outage | WIL NTE dying gasp | Loss of AC power at customer premises. Restored by customer | 0 |
| TT-609467 | WL-ETH-20425 | 2026-03-26 17:08 | 2026-03-26 17:44 | Westline NOC | Outage | COM Port down | Protection switch failed to complete, forced manually | 36 |
| TT-609720 | WL-ETH-20418 | 2026-03-31 09:00 | 2026-04-01 11:15 | Customer | Request | Add R. Esposito to portal (view only) | Done |   |

**Sheet: Maintenance notices**

| Maintenance notices e-mailed to noc@corrientecold.com |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change no. | Port ID | Notice sent | Window start (local time at Port) | Window end (local time at Port) | Work | Status |
| CHG-11802 | WL-ETH-20425 | 2026-01-08 14:00 | 2026-01-22 | 2026-01-22 04:00 | Commerce node power shelf replacement | Completed |
| CHG-11861 | WL-ETH-20422 | 2026-01-30 16:35 | 2026-02-05 01:00 | 2026-02-05 05:00 | Wilmington fiber re-route | Completed |
| CHG-11920 | WL-ETH-31807 | 2026-02-24 11:10 | 2026-03-08 | 2026-03-08 04:00 | Dallas core router software upgrade | Completed |
| CHG-11977 | WL-ETH-20431 | 2026-03-16 09:20 | 2026-03-29 | 2026-03-29 04:00 | Ontario aggregation optics audit | Cancelled 3/27 |

## device\_captures\_2026-03-25.txt

[Open the file](inputs/device_captures_2026-03-25.txt) · text, 4 KB

```
### captures taken 2026-03-25 by escott, device clocks UTC, pasted from session log
### ------------------------------------------------------------------ ver-core-sw1
ver-core-sw1#show clock
13:14:06.112 UTC Wed Mar 25 2026
ver-core-sw1#show interface Port-channel1
Port-channel1 is up, line protocol is up (connected)
  Hardware is EtherChannel, address is 70db.98aa.1c01
  Description: svr-farm (all data room servers + storage)
  MTU 9198 bytes, BW 20000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 1/255, rxload 4/255
  Full-duplex, 10Gb/s, media type is SFP-10GBase-SR
  Members in this channel: Te1/1/1 Te1/1/2
  Last clearing of "show interface" counters never
  Input queue: 0/2000/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 306914000 bits/sec, 47048 packets/sec
  5 minute output rate 70377000 bits/sec, 21455 packets/sec
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     0 output errors, 0 collisions, 1 interface resets

### ------------------------------------------------------------------ ver-wan-rtr1
ver-wan-rtr1#show interface GigabitEthernet0/0/0 | include rate|drops|error|duplex|Desc
  Description: westline WL-ETH-20418
  Full Duplex, 1000Mbps, link type is force-up, media type is LX
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 22031000 bits/sec, 5292 packets/sec
  5 minute output rate 107644000 bits/sec, 17039 packets/sec
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     0 output errors, 0 collisions, 2 interface resets
ver-wan-rtr1#show policy-map interface GigabitEthernet0/0/0 output
 GigabitEthernet0/0/0
  Service-policy output: WAN-OUT
    Class-map: class-default (match-any)
      21904417730 packets, 17304489216034 bytes
      Match: any
      Queueing
      queue limit 2048 packets
      (queue depth/total drops/no-buffer drops) 0/0/0
      shape (average) cir 475000000, bc 1900000, be 1900000
      target shape rate 475000000
      Service-policy : WAN-CHILD
        Class-map: VOICE (match-any)
          Match: dscp ef (46)
          Priority: 20000 kbps, (total drops) 0
        Class-map: class-default (match-any)
          Match: any
          Fair-queue: per-flow queue limit 512 packets
          (queue depth/total drops/no-buffer drops) 0/0/0
ver-wan-rtr1#show class-map | include Class|dscp
 Class Map match-any VOICE (id 1)
   Match dscp ef (46)
 Class Map match-any class-default (id 0)
ver-wan-rtr1#ping 10.50.1.1 source 10.10.0.1 repeat 100
Success rate is 100 percent (100/100), round-trip min/avg/max = 35/36/37 ms
ver-wan-rtr1#ping 10.50.1.1 source Tunnel90 repeat 100
Success rate is 100 percent (100/100), round-trip min/avg/max = 50/51/54 ms

### ------------------------------------------------------------------ ont-rtr1
ont-rtr1#show interface GigabitEthernet0/0/0 | include rate|drops|error|duplex|Desc|runts
  Description: westline WL-ETH-20431
  Full Duplex, 1000Mbps, link type is force-up, media type is LX
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 37027000 bits/sec, 5859 packets/sec
  5 minute output rate 8146000 bits/sec, 2829 packets/sec
     Received 0 broadcasts (0 IP multicasts)
     0 runts, 0 giants, 0 throttles
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     0 output errors, 0 collisions, 3 interface resets
ont-rtr1#show ip sla statistics 12 details | include Loss|loss|probes
  (udp-jitter ONT -> VER, 50 pps x 600 s)  PacketLossSD: 0   PacketLossDS: 291
  Number of probes: 30000

### ------------------------------------------------------------------ replication appliance, ver-repl-a
repl> show pair VER-DAL-01 config
  mode                async-journal
  protected volumes   WMS-DB, ERP-DB, FILE01, IMG01   (6.8 TB)
  transport           tcp/10566
  sessions            1            (1-8)
  tcp_window_kb       256          (64-4096)
  bandwidth_limit     none
  compression         at source (journal already compressed)
repl> show pair VER-DAL-01 status
  state ACTIVE   backlog 0 MB   retransmits 0.00%   2026-03-25 13:16 UTC
```

## mail\_export\_WAN\_review.mbox

[Open the file](inputs/mail_export_WAN_review.mbox) · MBOX file, 7 KB

```
From jspencer@paloverdebb.com Mon Feb 23 09:12:00 2026
From: Jeremy Spencer <jspencer@paloverdebb.com>
To: Emeka Scott <escott@corrientecold.com>
Date: Mon, 23 Feb 2026 09:12:00 -0800
Subject: PV-DIA-77120 reason for outage 2/19
Message-ID: <202602230912.2670@paloverdebb.com>
Content-Type: text/plain; charset=utf-8

Emeka,

RFO for the Vernon circuit as asked.

Circuit: PV-DIA-77120, 3180 E. 26th St, Vernon
Down: 2/19 10:26 PST   Up: 2/19 16:31 PST
Cause: physical damage to the leased last mile. Palo Verde rents a fiber pair from our ring hut on Soto to your building. The facility owner told us a boring crew went through their 144-count cable just west of manhole MH-4417 on E. 26th. Their own services were spliced first and our pair was done in the second pass, which is why we came back later than some others on the street.
Our ring and the Soto hut were up throughout.

A credit of one day ($32.67) will be on the March invoice.

Jeremy Spencer
Palo Verde Broadband

From noc@westlinecarrier.com Thu Feb 26 15:40:00 2026
From: Westline NOC <noc@westlinecarrier.com>
To: noc@corrientecold.com
Date: Thu, 26 Feb 2026 15:40:00 -0800
Subject: RFO TT-607254 WL-ETH-20418
Message-ID: <202602261540.1553@westlinecarrier.com>
Content-Type: text/plain; charset=utf-8

Reason for outage, TT-607254
Port: WL-ETH-20418 Vernon
Event: loss of signal 02/19/2026, multiple customers on E. 26th St between Soto and Downey
Root cause: directional boring contractor (not engaged by Westline) severed Westline 144-count cable approx. 60 ft west of MH-4417.
Repair: 144 fibers re-spliced. Westline-lit services restored in first pass, leased fibers in second pass.
Preventive action: dig-ticket review with contractor.

From noc@westlinecarrier.com Fri Mar 20 14:02:00 2026
From: Westline NOC <noc@westlinecarrier.com>
To: Emeka Scott <escott@corrientecold.com>
Date: Fri, 20 Mar 2026 14:02:00 -0700
Subject: TT-608955 Ontario packet loss
Message-ID: <202603201402.2443@westlinecarrier.com>
Content-Type: text/plain; charset=utf-8

Emeka,

We ran 72 hours of probes between our Los Angeles and Ontario edge routers, 64-byte, one per second: 0.00% loss, 2.8 ms. The Port is clean, light levels are good, no errors either side.

We do see traffic toward Ontario being discarded at the Port rate from time to time, 04:00 to 18:00 your time, Monday to Saturday. That means the site is exceeding what you bought. 100 Mbps is no longer enough for Ontario and the fix is a larger Port. I have copied Michelle for pricing on 300.

Closing TT-608955, no trouble found.

Westline NOC, desk 4

From jflores@corrientecold.com Thu Apr 02 13:26:00 2026
From: Jerry Flores <jflores@corrientecold.com>
To: Kavita Daniels <kdaniels@corrientecold.com>
Date: Thu, 02 Apr 2026 13:26:00 -0700
Subject: Scanner freezes ONT, list you asked for
Message-ID: <202604021326.3587@corrientecold.com>
Content-Type: text/plain; charset=utf-8

Kavita,

Here is what the leads wrote down. "Freeze" means the scanner hangs a second or two up to maybe 20 and then catches up or drops the session. Times are wall clock here.

 1  Tue 2/10  6:35a   dock 4, three guns
 2  Wed 2/11  7:10a   dock 2
 3  Thu 2/12  9:20a   cooler B, most of the crew
 4  Tue 2/17  5:50a   dock 4
 5  Fri 2/20  8:15a   dock 1 and 2
 6  Wed 2/25  10:40a  cooler B
 7  Wed 2/25  8:20p   freezer 3, aisles 40 to 46
 8  Sat 2/28  5:30a   dock 4
 9  Thu 3/5   1:15p   dock 2, label printer slow too
10  Tue 3/10  12:30p  cooler B
11  Wed 3/11  9:40p   freezer 3, aisle 44
12  Thu 3/12  8am on  whole building sluggish all day, not freezing, just slow. Fine by the end of day shift
13  Mon 3/16  11:45a  dock 1
14  Wed 3/18  4:25a   dock 4
15  Tue 3/24  7:30p   freezer 3, aisles 41 to 45
16  Wed 3/25  6:12a   dock 4, dock 2
17  Fri 3/27  5:20p   cooler A
18  Mon 3/30  3:05p   dock 1

It started around the second week of February. Before that we might get one a month. If they lose a pallet scan they have to re-count the bay, so it is about 25 minutes a time.

Jerry Flores
Ontario DC

From npruitt@corrientecold.com Tue Apr 07 10:48:00 2026
From: Nathan Pruitt <npruitt@corrientecold.com>
To: Kavita Daniels <kdaniels@corrientecold.com>
Date: Tue, 07 Apr 2026 10:48:00 -0700
Subject: Re: replication numbers for the WAN review
Message-ID: <202604071048.3911@corrientecold.com>
Content-Type: text/plain; charset=utf-8

Kavita,

Replication is healthy. The pair has shown ACTIVE all quarter apart from the 2/19 fiber cut, and lag averaged 4.1 minutes across Q1, so we are well inside the 15. Journal export is in the folder: 15-minute intervals, MB are decimal, backlog is what had not been sent at the end of the interval.

It does run long on weeknights when the ERP end-of-day posting and index jobs go, from about 8 p.m. If the budget allows, I would take the Kestrel optimizers or more bandwidth to Dallas for that.

On Ontario: it isn't the servers filling that line. The only thing that has changed on our side is the pallet-label images. Since 2/9 slotting copies the new ones to ONT-FS02 every 30 seconds during shifts (4 a.m. to 6 p.m., Monday to Saturday), about 12 MB a pass, which is nothing.

Nathan

From mross@westlinecarrier.com Wed Apr 08 16:20:00 2026
From: Michelle Ross <mross@westlinecarrier.com>
To: Kavita Daniels <kdaniels@corrientecold.com>
Date: Wed, 08 Apr 2026 16:20:00 -0700
Subject: Q1 review and quote Q-88213
Message-ID: <202604081620.2169@westlinecarrier.com>
Content-Type: text/plain; charset=utf-8

Hi Kavita,

Quote Q-88213 is attached as promised. Highlights from our side:

- Q1 availability across your five Ports was 99.90% on our chargeable minutes, with one significant event, the 2/19 dig-up.
- Ontario has outgrown 100 Mbps. 300 clears the discards.
- For Dallas, 300 gives you 50% more than today, and it fits the bundle.

The bundle (Ontario 300 + Dallas 300) is $1,080 a month with one-time charges waived. I can hold it until 5 p.m. Friday the 17th. A signature on the order form is all I need.

Michelle Ross
Account Director, Westline Carrier Services

From escott@corrientecold.com Mon Apr 13 17:35:00 2026
From: Emeka Scott <escott@corrientecold.com>
To: Kavita Daniels <kdaniels@corrientecold.com>
Date: Mon, 13 Apr 2026 17:35:00 -0700
Subject: Handover, WAN review folder
Message-ID: <202604131735.2487@corrientecold.com>
Content-Type: text/plain; charset=utf-8

Kavita,

Everything I pulled is in the folder. Things to know:

- NMS pings the loopback of each site router and the two provider gateways at Vernon every 15 seconds, hence 240 an hour. The NMS server hangs off ver-acc-sw3.
- The syslog export is all routers plus the core switch, UTC. BFD is on for every Westline session, so the down and up times are good to the second.
- SNMP counters are the raw five-minute polls for the week of March 23, the pre-Easter week, our busiest until Thanksgiving. The NMS only keeps raw polls for three weeks so I saved that one. The WAN routers are on the v3 template. The core switch is still on the old v1 template, I never got round to moving it.
- For Dallas sizing I used the server uplink on the core switch (Port-channel1, "in" is from the servers) since that is everything the servers put out. The NMS graph for that week tops out at 115 Mbps and averages about 60, so 200 at Dallas looks comfortable.
- The Ontario capture is ten minutes from the Vernon WAN port on 3/25, filtered to Ontario. I ran out of time to do anything with it. Average looked low. The device captures were the same morning.
- Vernon backup has been quiet. Palo Verde is a separate provider and the sales order says diverse.

I am on leave from tomorrow and will not have signal until May 4.

Emeka
```

## nms\_reachability\_hourly\_Q1.csv

[Open the file](inputs/nms_reachability_hourly_Q1.csv) · CSV table, 610 KB

| hour\_start\_utc | target | probes\_sent | probes\_lost | loss\_pct | rtt\_avg\_ms | rtt\_max\_ms |
|---|---|---|---|---|---|---|
| 2026-01-01T08:00:00Z | VER-PE | 240 | 0 | 0.0 | 1.0 | 1.5 |
| 2026-01-01T08:00:00Z | VER-PV-GW | 240 | 0 | 0.0 | 2.2 | 5.4 |
| 2026-01-01T08:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.1 | 4.6 |
| 2026-01-01T08:00:00Z | COM-RTR1 | 240 | 0 | 0.0 | 1.6 | 6.8 |
| 2026-01-01T08:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.3 | 5.2 |
| 2026-01-01T08:00:00Z | DAL-RTR1 | 240 | 0 | 0.0 | 35.9 | 37.9 |
| 2026-01-01T09:00:00Z | VER-PE | 240 | 0 | 0.0 | 1.0 | 3.2 |
| 2026-01-01T09:00:00Z | VER-PV-GW | 240 | 0 | 0.0 | 1.9 | 2.9 |
| 2026-01-01T09:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.1 | 3.8 |
| 2026-01-01T09:00:00Z | COM-RTR1 | 240 | 0 | 0.0 | 1.5 | 3.8 |
| 2026-01-01T09:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.3 | 5.0 |
| 2026-01-01T09:00:00Z | DAL-RTR1 | 240 | 0 | 0.0 | 35.8 | 36.5 |
| 2026-01-01T10:00:00Z | VER-PE | 240 | 0 | 0.0 | 0.9 | 4.4 |
| 2026-01-01T10:00:00Z | VER-PV-GW | 240 | 0 | 0.0 | 2.0 | 5.5 |
| 2026-01-01T10:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.2 | 3.1 |
| 2026-01-01T10:00:00Z | COM-RTR1 | 240 | 0 | 0.0 | 1.4 | 2.0 |
| 2026-01-01T10:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.3 | 7.9 |
| 2026-01-01T10:00:00Z | DAL-RTR1 | 240 | 0 | 0.0 | 36.3 | 38.7 |
| 2026-01-01T11:00:00Z | VER-PE | 240 | 0 | 0.0 | 1.0 | 2.9 |
| 2026-01-01T11:00:00Z | VER-PV-GW | 240 | 0 | 0.0 | 2.0 | 2.7 |
| 2026-01-01T11:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.4 | 5.1 |
| 2026-01-01T11:00:00Z | COM-RTR1 | 240 | 0 | 0.0 | 1.5 | 4.5 |
| 2026-01-01T11:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.3 | 5.5 |
| 2026-01-01T11:00:00Z | DAL-RTR1 | 240 | 0 | 0.0 | 36.0 | 37.2 |
| 2026-01-01T12:00:00Z | VER-PE | 240 | 0 | 0.0 | 1.0 | 7.8 |
| 2026-01-01T12:00:00Z | VER-PV-GW | 240 | 0 | 0.0 | 2.1 | 3.5 |
| 2026-01-01T12:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.5 | 4.9 |
| 2026-01-01T12:00:00Z | COM-RTR1 | 240 | 0 | 0.0 | 1.6 | 9.6 |
| 2026-01-01T12:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.5 | 10.5 |
| 2026-01-01T12:00:00Z | DAL-RTR1 | 240 | 0 | 0.0 | 36.4 | 37.1 |
| 2026-01-01T13:00:00Z | VER-PE | 240 | 0 | 0.0 | 1.2 | 3.3 |
| 2026-01-01T13:00:00Z | VER-PV-GW | 240 | 0 | 0.0 | 2.1 | 3.9 |
| 2026-01-01T13:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.4 | 4.9 |
| 2026-01-01T13:00:00Z | COM-RTR1 | 240 | 0 | 0.0 | 1.6 | 7.2 |
| 2026-01-01T13:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.8 | 8.2 |
| 2026-01-01T13:00:00Z | DAL-RTR1 | 240 | 0 | 0.0 | 36.3 | 38.9 |
| 2026-01-01T14:00:00Z | VER-PE | 240 | 0 | 0.0 | 1.1 | 7.5 |
| 2026-01-01T14:00:00Z | VER-PV-GW | 240 | 0 | 0.0 | 2.1 | 4.1 |
| 2026-01-01T14:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.4 | 3.0 |
| 2026-01-01T14:00:00Z | COM-RTR1 | 240 | 0 | 0.0 | 1.6 | 3.4 |
| 2026-01-01T14:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.6 | 5.9 |
| 2026-01-01T14:00:00Z | DAL-RTR1 | 240 | 0 | 0.0 | 36.5 | 40.6 |
| 2026-01-01T15:00:00Z | VER-PE | 240 | 0 | 0.0 | 1.1 | 2.3 |
| 2026-01-01T15:00:00Z | VER-PV-GW | 240 | 0 | 0.0 | 2.1 | 6.8 |
| 2026-01-01T15:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.3 | 4.3 |
| 2026-01-01T15:00:00Z | COM-RTR1 | 240 | 1 | 0.42 | 1.7 | 3.7 |
| 2026-01-01T15:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.8 | 12.8 |
| 2026-01-01T15:00:00Z | DAL-RTR1 | 240 | 0 | 0.0 | 36.4 | 38.9 |
| 2026-01-01T16:00:00Z | VER-PE | 240 | 0 | 0.0 | 1.1 | 3.1 |
| 2026-01-01T16:00:00Z | VER-PV-GW | 240 | 1 | 0.42 | 2.2 | 4.1 |
| 2026-01-01T16:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.4 | 4.3 |
| 2026-01-01T16:00:00Z | COM-RTR1 | 240 | 0 | 0.0 | 1.7 | 5.3 |
| 2026-01-01T16:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.4 | 8.6 |
| 2026-01-01T16:00:00Z | DAL-RTR1 | 240 | 0 | 0.0 | 36.3 | 39.3 |
| 2026-01-01T17:00:00Z | VER-PE | 240 | 0 | 0.0 | 1.2 | 1.4 |
| 2026-01-01T17:00:00Z | VER-PV-GW | 240 | 0 | 0.0 | 2.4 | 3.8 |
| 2026-01-01T17:00:00Z | WIL-RTR1 | 240 | 0 | 0.0 | 2.4 | 3.3 |
| 2026-01-01T17:00:00Z | COM-RTR1 | 240 | 0 | 0.0 | 1.7 | 3.8 |
| 2026-01-01T17:00:00Z | ONT-RTR1 | 240 | 0 | 0.0 | 3.5 | 8.5 |

… (12,895 more rows in the original file)

## replication\_journal\_Q1.csv

[Open the file](inputs/replication_journal_Q1.csv) · CSV table, 461 KB

| interval\_start\_utc | journal\_written\_MB | journal\_sent\_MB | backlog\_end\_MB | path | pair\_state |
|---|---|---|---|---|---|
| 2026-01-01T08:00:00Z | 456.7 | 456.7 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T08:15:00Z | 442.3 | 442.3 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T08:30:00Z | 433.1 | 433.1 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T08:45:00Z | 446.2 | 446.2 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T09:00:00Z | 447.2 | 447.2 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T09:15:00Z | 446.1 | 446.1 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T09:30:00Z | 442.4 | 442.4 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T09:45:00Z | 443.3 | 443.3 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T10:00:00Z | 443.7 | 443.7 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T10:15:00Z | 442.4 | 442.4 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T10:30:00Z | 447.4 | 447.4 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T10:45:00Z | 454.2 | 454.2 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T11:00:00Z | 448.6 | 448.6 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T11:15:00Z | 436.6 | 436.6 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T11:30:00Z | 445.0 | 445.0 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T11:45:00Z | 446.9 | 446.9 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T12:00:00Z | 452.5 | 452.5 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T12:15:00Z | 450.8 | 450.8 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T12:30:00Z | 450.5 | 450.5 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T12:45:00Z | 449.2 | 449.2 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T13:00:00Z | 782.0 | 782.0 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T13:15:00Z | 801.3 | 801.3 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T13:30:00Z | 784.3 | 784.3 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T13:45:00Z | 776.1 | 776.1 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T14:00:00Z | 771.9 | 771.9 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T14:15:00Z | 790.2 | 790.2 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T14:30:00Z | 789.1 | 789.1 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T14:45:00Z | 791.1 | 791.1 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T15:00:00Z | 766.6 | 766.6 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T15:15:00Z | 778.6 | 778.6 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T15:30:00Z | 796.5 | 796.5 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T15:45:00Z | 807.0 | 807.0 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T16:00:00Z | 785.9 | 785.9 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T16:15:00Z | 775.8 | 775.8 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T16:30:00Z | 765.4 | 765.4 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T16:45:00Z | 783.3 | 783.3 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T17:00:00Z | 767.0 | 767.0 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T17:15:00Z | 774.7 | 774.7 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T17:30:00Z | 755.5 | 755.5 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T17:45:00Z | 774.6 | 774.6 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T18:00:00Z | 793.4 | 793.4 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T18:15:00Z | 792.0 | 792.0 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T18:30:00Z | 772.7 | 772.7 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T18:45:00Z | 766.4 | 766.4 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T19:00:00Z | 793.9 | 793.9 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T19:15:00Z | 756.1 | 756.1 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T19:30:00Z | 792.1 | 792.1 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T19:45:00Z | 775.9 | 775.9 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T20:00:00Z | 758.3 | 758.3 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T20:15:00Z | 792.1 | 792.1 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T20:30:00Z | 797.8 | 797.8 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T20:45:00Z | 778.3 | 778.3 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T21:00:00Z | 776.2 | 776.2 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T21:15:00Z | 790.3 | 790.3 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T21:30:00Z | 778.4 | 778.4 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T21:45:00Z | 801.0 | 801.0 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T22:00:00Z | 552.9 | 552.9 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T22:15:00Z | 550.7 | 550.7 | 0.0 | WESTLINE | ACTIVE |
| 2026-01-01T22:30:00Z | 561.3 | 561.3 | 0.0 | WESTLINE | ACTIVE |

… (8,577 more rows in the original file)

## router\_syslog\_Q1.log

[Open the file](inputs/router_syslog_Q1.log) · log, 307 KB

```
# export from syslog host 10.10.1.40  2026-04-10  facility local7  timestamps UTC
2026-01-01T08:01:55Z ont-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-01T08:07:25Z ont-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.21] [localport: 22]
2026-01-01T08:19:25Z ver-core-sw1 %ENVMON-6-TEMP_OK: Inlet temperature 30 C within range
2026-01-01T08:49:33Z wil-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.22] [localport: 22]
2026-01-01T10:25:45Z ont-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.21] [localport: 22]
2026-01-01T11:01:49Z ver-wan-rtr1 %CRYPTO-6-IKMP_REKEY: IKE SA rekey completed for peer on Tunnel90
2026-01-01T11:13:03Z ver-core-sw1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-01T11:22:54Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/44, changed state to down
2026-01-01T11:23:04Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/44, changed state to up
2026-01-01T13:24:25Z ver-wan-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 23 C within range
2026-01-01T14:35:31Z dal-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-01T14:50:10Z ver-wan-rtr1 %CRYPTO-6-IKMP_REKEY: IKE SA rekey completed for peer on Tunnel90
2026-01-01T18:27:31Z dal-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 27 C within range
2026-01-01T18:30:02Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/20, changed state to down
2026-01-01T18:30:23Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/20, changed state to up
2026-01-01T19:53:19Z com-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.10.9.58
2026-01-01T20:00:59Z ver-core-sw1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-01T20:42:05Z dal-rtr1 %CRYPTO-6-IPSEC_REKEY: IPsec SA lifetime 3600 expired, rekey ok Tunnel90
2026-01-01T21:21:37Z dal-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.20.9.78
2026-01-01T22:09:44Z dal-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.22] [localport: 22]
2026-01-01T23:17:58Z ver-core-sw1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.21] [localport: 22]
2026-01-01T23:52:14Z dal-rtr1 %SYS-5-CONFIG_I: Configured from console by escott on vty0 (10.10.5.21)
2026-01-02T00:20:34Z dal-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-02T01:36:13Z com-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 32 C within range
2026-01-02T02:35:02Z ver-wan-rtr1 %CRYPTO-6-IPSEC_REKEY: IPsec SA lifetime 3600 expired, rekey ok Tunnel90
2026-01-02T03:08:11Z ver-core-sw1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-02T03:11:25Z ont-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.10.9.70
2026-01-02T03:12:02Z ver-core-sw1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-02T03:32:23Z wil-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.22] [localport: 22]
2026-01-02T04:08:26Z dal-rtr1 %CRYPTO-6-IKMP_REKEY: IKE SA rekey completed for peer on Tunnel90
2026-01-02T05:05:38Z ont-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-02T06:16:02Z ver-wan-rtr1 %CRYPTO-6-IPSEC_REKEY: IPsec SA lifetime 3600 expired, rekey ok Tunnel90
2026-01-02T06:33:36Z com-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 29 C within range
2026-01-02T08:28:12Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-01-02T08:29:36Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-01-02T08:40:28Z ont-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 30 C within range
2026-01-02T09:35:21Z ver-wan-rtr1 %CRYPTO-6-IPSEC_REKEY: IPsec SA lifetime 3600 expired, rekey ok Tunnel90
2026-01-02T09:54:21Z ver-core-sw1 %ENVMON-6-TEMP_OK: Inlet temperature 29 C within range
2026-01-02T10:11:46Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-01-02T10:12:59Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-01-02T11:35:00Z wil-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.30.9.33
2026-01-02T12:28:49Z dal-rtr1 %CRYPTO-6-IKMP_REKEY: IKE SA rekey completed for peer on Tunnel90
2026-01-02T12:57:35Z ont-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 27 C within range
2026-01-02T16:51:56Z ver-core-sw1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-02T17:04:43Z ver-core-sw1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-02T17:59:03Z com-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-02T18:44:32Z ont-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.21] [localport: 22]
2026-01-02T18:57:53Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to down
2026-01-02T18:59:05Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to up
2026-01-02T20:09:18Z com-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.21] [localport: 22]
2026-01-02T20:46:01Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/36, changed state to down
2026-01-02T20:47:22Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/36, changed state to up
2026-01-02T21:32:01Z ver-wan-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-02T22:09:30Z ont-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-03T00:36:45Z wil-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 29 C within range
2026-01-03T01:22:39Z wil-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-03T01:40:19Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/15, changed state to down
2026-01-03T01:41:38Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/15, changed state to up
2026-01-03T01:45:46Z dal-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-03T02:58:22Z ver-wan-rtr1 %CRYPTO-6-IPSEC_REKEY: IPsec SA lifetime 3600 expired, rekey ok Tunnel90
2026-01-03T03:38:50Z ver-wan-rtr1 %SYS-5-CONFIG_I: Configured from console by escott on vty0 (10.10.5.21)
2026-01-03T03:50:34Z wil-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 31 C within range
2026-01-03T03:53:42Z com-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-03T05:27:19Z ont-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-03T05:32:10Z dal-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.22] [localport: 22]
2026-01-03T05:42:07Z ver-core-sw1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.40.9.45
2026-01-03T06:15:02Z wil-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 21 C within range
2026-01-03T06:19:47Z com-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.22] [localport: 22]
2026-01-03T06:25:53Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/45, changed state to down
2026-01-03T06:26:18Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/45, changed state to up
2026-01-03T06:46:16Z wil-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-03T06:52:46Z ont-rtr1 %SYS-6-LOGGINGHOST_STARTSTOP: Logging to host 10.10.1.40 port 514 started
2026-01-03T09:09:24Z ver-core-sw1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.30.9.70
2026-01-03T09:17:23Z dal-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.40.9.27
2026-01-03T09:20:36Z wil-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.40.9.41
2026-01-03T09:43:21Z com-rtr1 %SYS-6-LOGGINGHOST_STARTSTOP: Logging to host 10.10.1.40 port 514 started
2026-01-03T09:59:12Z ver-wan-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 23 C within range
2026-01-03T10:29:08Z ver-core-sw1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-03T12:55:25Z ont-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-03T13:41:51Z dal-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-03T13:57:20Z ont-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.40.9.43
2026-01-03T14:03:09Z dal-rtr1 %CRYPTO-6-IPSEC_REKEY: IPsec SA lifetime 3600 expired, rekey ok Tunnel90
2026-01-03T14:14:36Z ont-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.10.9.53
2026-01-03T14:24:19Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/17, changed state to down
2026-01-03T14:25:22Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet2/0/17, changed state to up
2026-01-03T14:55:23Z ver-wan-rtr1 %CRYPTO-6-IKMP_REKEY: IKE SA rekey completed for peer on Tunnel90
2026-01-03T16:08:39Z ver-core-sw1 %ENVMON-6-TEMP_OK: Inlet temperature 23 C within range
2026-01-03T18:27:19Z wil-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.20.9.60
2026-01-03T18:31:51Z ver-core-sw1 %ENVMON-6-TEMP_OK: Inlet temperature 30 C within range
2026-01-03T18:43:26Z wil-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-03T20:53:21Z ont-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-03T22:06:28Z wil-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 22 C within range
2026-01-03T23:46:58Z com-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-04T00:00:48Z ver-core-sw1 %ENVMON-6-TEMP_OK: Inlet temperature 33 C within range
2026-01-04T00:06:58Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to down
2026-01-04T00:07:33Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up
2026-01-04T00:27:42Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/19, changed state to down
2026-01-04T00:28:19Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/19, changed state to up
2026-01-04T00:39:48Z ont-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-04T01:19:48Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to down
2026-01-04T01:20:44Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to up
2026-01-04T02:25:27Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/46, changed state to down
2026-01-04T02:26:28Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/46, changed state to up
2026-01-04T04:19:42Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to down
2026-01-04T04:20:08Z wil-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-04T04:20:24Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to up
2026-01-04T05:13:25Z ver-core-sw1 %SYS-6-LOGGINGHOST_STARTSTOP: Logging to host 10.10.1.40 port 514 started
2026-01-04T07:12:48Z com-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-04T07:35:43Z wil-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-04T07:38:24Z com-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.22] [localport: 22]
2026-01-04T09:33:46Z ver-core-sw1 %ENVMON-6-TEMP_OK: Inlet temperature 27 C within range
2026-01-04T09:47:20Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to down
2026-01-04T09:48:00Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to up
2026-01-04T10:33:08Z com-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.10.9.82
2026-01-04T10:34:52Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/29, changed state to down
2026-01-04T10:36:17Z ver-core-sw1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/29, changed state to up
2026-01-04T11:22:13Z ver-wan-rtr1 %CRYPTO-6-IPSEC_REKEY: IPsec SA lifetime 3600 expired, rekey ok Tunnel90
2026-01-04T11:50:14Z dal-rtr1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: escott] [Source: 10.10.5.21] [localport: 22]
2026-01-04T12:33:47Z ver-wan-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7
2026-01-04T12:37:40Z wil-rtr1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.8
2026-01-04T13:45:30Z com-rtr1 %SNMP-3-AUTHFAIL: Authentication failure for SNMP req from host 10.30.9.20
2026-01-04T13:55:02Z ver-wan-rtr1 %ENVMON-6-TEMP_OK: Inlet temperature 23 C within range
2026-01-04T17:46:04Z ver-core-sw1 %NTP-5-PEERSYNC: NTP synced to peer 10.10.1.7

… (the rest is in the original file)
```

## snmp\_counters\_week\_2026-03-23.csv

[Open the file](inputs/snmp_counters_week_2026-03-23.csv) · CSV table, 1.6 MB

| poll\_time\_utc | device | if\_name | if\_alias | octet\_oids | in\_octets | out\_octets | in\_ucast\_pkts | out\_ucast\_pkts |
|---|---|---|---|---|---|---|---|---|
| 2026-03-23T07:00:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1407600295 | 1493195211 | 1189808139 | 1473003132 |
| 2026-03-23T07:05:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2786963908 | 2006361569 | 1191496970 | 1474262867 |
| 2026-03-23T07:10:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 4182178677 | 2525106670 | 1193190603 | 1475547179 |
| 2026-03-23T07:15:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1265018914 | 3039446252 | 1194879756 | 1476814824 |
| 2026-03-23T07:20:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2617314395 | 3549178303 | 1196536062 | 1478066229 |
| 2026-03-23T07:25:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3985086060 | 4061410352 | 1198185518 | 1479316587 |
| 2026-03-23T07:30:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1071631820 | 280060797 | 1199909928 | 1480557313 |
| 2026-03-23T07:35:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2451221466 | 795524622 | 1201604400 | 1481825544 |
| 2026-03-23T07:40:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3848894532 | 1314035965 | 1203341995 | 1483102937 |
| 2026-03-23T07:45:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 979374777 | 1839129948 | 1205105765 | 1484371389 |
| 2026-03-23T07:50:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2385628619 | 2358693254 | 1206836845 | 1485643298 |
| 2026-03-23T07:55:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3814462301 | 2882998327 | 1208638574 | 1486930034 |
| 2026-03-23T08:00:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1014954241 | 3422794766 | 1210455058 | 1488255447 |
| 2026-03-23T08:05:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2499473347 | 3959543778 | 1212265138 | 1489562201 |
| 2026-03-23T08:10:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3936265729 | 190552882 | 1214028080 | 1490837936 |
| 2026-03-23T08:15:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1054711379 | 712369600 | 1215786624 | 1492119754 |
| 2026-03-23T08:20:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2497440980 | 1241842816 | 1217571259 | 1493373181 |
| 2026-03-23T08:25:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3928926822 | 1766704842 | 1219320115 | 1494668001 |
| 2026-03-23T08:30:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1100006210 | 2299574645 | 1221077799 | 1495982156 |
| 2026-03-23T08:35:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2588533495 | 2837915375 | 1222893768 | 1497302824 |
| 2026-03-23T08:40:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 4056968781 | 3369786785 | 1224687092 | 1498611113 |
| 2026-03-23T08:45:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1286381311 | 3915656548 | 1226552585 | 1499957294 |
| 2026-03-23T08:50:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2795845918 | 161926819 | 1228389914 | 1501258971 |
| 2026-03-23T08:55:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 29034629 | 708589580 | 1230269226 | 1502577735 |
| 2026-03-23T09:00:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1587132826 | 1260040201 | 1232164741 | 1503928497 |
| 2026-03-23T09:05:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3128310802 | 1810187576 | 1234057322 | 1505266771 |
| 2026-03-23T09:10:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 432913188 | 2370347209 | 1236019312 | 1506618406 |
| 2026-03-23T09:15:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2060539074 | 2937898645 | 1238050322 | 1508015812 |
| 2026-03-23T09:20:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3642561730 | 3494373402 | 1239963825 | 1509357865 |
| 2026-03-23T09:25:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1052522873 | 4077408374 | 1242033334 | 1510764759 |
| 2026-03-23T09:30:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2753317912 | 364608036 | 1244117798 | 1512178027 |
| 2026-03-23T09:35:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 140535323 | 943616824 | 1246171567 | 1513597774 |
| 2026-03-23T09:40:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1908049870 | 1538294878 | 1248344740 | 1515047106 |
| 2026-03-23T09:45:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3729608282 | 2146572144 | 1250582894 | 1516536188 |
| 2026-03-23T09:50:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1222125020 | 2747693791 | 1252809290 | 1518003311 |
| 2026-03-23T09:55:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3112149780 | 3368848990 | 1255129681 | 1519538214 |
| 2026-03-23T10:00:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 749851341 | 4000459449 | 1257498361 | 1521081302 |
| 2026-03-23T10:05:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2844690317 | 370408338 | 1260056022 | 1522685167 |
| 2026-03-23T10:10:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 551965687 | 1014379297 | 1262480525 | 1524250327 |
| 2026-03-23T10:15:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2724644773 | 1695641905 | 1265170138 | 1525922043 |
| 2026-03-23T10:20:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 705618204 | 2400089457 | 1267993765 | 1527611681 |
| 2026-03-23T10:25:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2981288245 | 3102230165 | 1270851759 | 1529328601 |
| 2026-03-23T10:30:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1155819458 | 3845824851 | 1273867575 | 1531111112 |
| 2026-03-23T10:35:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 45036750 | 445286318 | 1277815730 | 1533303020 |
| 2026-03-23T10:40:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3343733400 | 1363012614 | 1281872550 | 1535496334 |
| 2026-03-23T10:45:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2527890428 | 2317878722 | 1286128702 | 1537859359 |
| 2026-03-23T10:50:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1923877402 | 3318729118 | 1290625867 | 1540336360 |
| 2026-03-23T10:55:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1550367926 | 71517964 | 1295447835 | 1542868683 |
| 2026-03-23T11:00:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1516028590 | 1191999835 | 1300704145 | 1545623927 |
| 2026-03-23T11:05:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1530946494 | 2321325727 | 1306009036 | 1548347657 |
| 2026-03-23T11:10:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 1727871939 | 3490373202 | 1311667921 | 1551194305 |
| 2026-03-23T11:15:02Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2194697880 | 420382485 | 1317476281 | 1554150441 |
| 2026-03-23T11:20:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2812664354 | 1676348576 | 1323480984 | 1557207293 |
| 2026-03-23T11:25:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 3749273367 | 2999229601 | 1329905678 | 1560448217 |
| 2026-03-23T11:30:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 506777828 | 52224506 | 1336525044 | 1563751842 |
| 2026-03-23T11:35:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2048307322 | 1503638832 | 1343582112 | 1567338751 |
| 2026-03-23T11:40:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 4048380915 | 3050597418 | 1351365089 | 1571135001 |
| 2026-03-23T11:45:01Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 2049226771 | 364694016 | 1359441165 | 1575082167 |
| 2026-03-23T11:50:00Z | ver-core-sw1 | Port-channel1 | svr-farm | ifInOctets/ifOutOctets | 115371839 | 1986720744 | 1367568916 | 1579066600 |

… (12,040 more rows in the original file)

## ver\_wan\_egress\_to\_ONT\_iograph.csv

[Open the file](inputs/ver_wan_egress_to_ONT_iograph.csv) · CSV table, 99 KB

| # SPAN of ver-wan-rtr1 Gi0/0/0 egress; display filter ip.dst==10.40.0.0/16 (ONT); start 2026-03-25T13:10:00Z; interval 100 ms; 600 s |   |   |
|---|---|---|
| offset\_s | bytes | frames |
| 0.0 | 409834 | 408 |
| 0.1 | 461790 | 462 |
| 0.2 | 474964 | 514 |
| 0.3 | 404343 | 448 |
| 0.4 | 306294 | 323 |
| 0.5 | 405014 | 432 |
| 0.6 | 367663 | 379 |
| 0.7 | 307522 | 320 |
| 0.8 | 456216 | 487 |
| 0.9 | 524905 | 559 |
| 1.0 | 266830 | 296 |
| 1.1 | 298116 | 328 |
| 1.2 | 395814 | 398 |
| 1.3 | 368393 | 387 |
| 1.4 | 307763 | 325 |
| 1.5 | 364335 | 411 |
| 1.6 | 445727 | 481 |
| 1.7 | 325006 | 350 |
| 1.8 | 580826 | 645 |
| 1.9 | 469397 | 494 |
| 2.0 | 454240 | 485 |
| 2.1 | 433017 | 467 |
| 2.2 | 522172 | 614 |
| 2.3 | 388353 | 424 |
| 2.4 | 459715 | 498 |
| 2.5 | 437311 | 457 |
| 2.6 | 412241 | 422 |
| 2.7 | 336298 | 343 |
| 2.8 | 314195 | 366 |
| 2.9 | 290951 | 322 |
| 3.0 | 566884 | 632 |
| 3.1 | 542298 | 585 |
| 3.2 | 510109 | 540 |
| 3.3 | 331900 | 362 |
| 3.4 | 379782 | 396 |
| 3.5 | 329943 | 364 |
| 3.6 | 459784 | 532 |
| 3.7 | 411081 | 416 |
| 3.8 | 343510 | 399 |
| 3.9 | 379525 | 422 |
| 4.0 | 432921 | 443 |
| 4.1 | 386255 | 422 |
| 4.2 | 321691 | 332 |
| 4.3 | 393501 | 430 |
| 4.4 | 352239 | 400 |
| 4.5 | 465142 | 485 |
| 4.6 | 291990 | 301 |
| 4.7 | 383434 | 413 |
| 4.8 | 396725 | 437 |
| 4.9 | 395232 | 428 |
| 5.0 | 441035 | 538 |
| 5.1 | 428506 | 465 |
| 5.2 | 437549 | 439 |
| 5.3 | 373491 | 405 |
| 5.4 | 293909 | 329 |
| 5.5 | 340698 | 369 |
| 5.6 | 294479 | 295 |
| 5.7 | 472062 | 507 |

… (5,942 more rows in the original file)
