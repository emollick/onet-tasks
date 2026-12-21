# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BCF-NET-001\_Network\_As-Built\_Record\_Rev4.docx

[Open the file](output/BCF-NET-001_Network_As-Built_Record_Rev4.docx) · Word document, 1.2 MB

Buttermilk Channel Ferry Company

**Network As-Built Record**

| **Document no.** | BCF-NET-001                                                        |
|------------------|--------------------------------------------------------------------|
| **Revision**     | 4\. Replaces Revision 3 (November 14, 2023), which is withdrawn    |
| **Date**         | August 2026. Describes the network as collected on August 12, 2026 |
| **Work order**   | REQ-26-0814                                                        |
| **Prepared by**  | Network Architecture                                               |
| **Approved by**  | Sharon Scott, Director of Technology Date:                         |
| **Distribution** | Technology Department; Corlears Managed Networks                   |

| **Rev** | **Date**          | **Change**                                                                                                                                  |
|---------|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | January 11, 2021  | First issue after core replacement                                                                                                          |
| 2       | October 20, 2022  | Erie Basin equipment and microwave added                                                                                                    |
| 3       | November 14, 2023 | Cortlandt wavelength, Varick Street router and LTE tunnels added                                                                            |
| 4       | August 2026       | Rewritten from the device collection of August 12, 2026. Service routes, effect of each circuit loss, and open points added. See section 14 |

**Contents**

[1. Fault guide: start here 2](#fault-guide-start-here)

[2. About this record 4](#about-this-record)

[3. Sites 5](#sites)

[4. Equipment 5](#equipment)

[5. Circuits 6](#circuits)

[6. Wide area connections 7](#wide-area-connections)

[7. Switching 7](#switching)

[8. VLANs and addresses 9](#vlans-and-addresses)

[9. Routing 11](#routing)

[10. Service routes in normal running 12](#service-routes-in-normal-running)

[11. Effect of losing each circuit 14](#effect-of-losing-each-circuit)

[12. One outside fault that takes more than one circuit 19](#one-outside-fault-that-takes-more-than-one-circuit)

[13. Open points and decisions 21](#open-points-and-decisions)

[14. What has changed since Revision 3 23](#what-has-changed-since-revision-3)

#### 1. Fault guide: start here

**1. Find the circuit** in section 1.2. **2. Read its row below.** **3. Turn to its card** in section 11 for what has taken over, what is at risk next, and whom to call.

##### 1.1 What each loss does

[TABLE]

**–** not affected. **secs** a few seconds. **30 s / 40 s** about that long, then it runs by another route. **pause** may stop for a few seconds. **LOST** stays down until the circuit is repaired. P11 Pier 11, E34 East 34th St, LIC Long Island City, BRG Bay Ridge; where a terminal is named, the others are not affected unless the cell says so.

Times run from the moment the carrier fails. “Lost” means the fault is in the carrier’s network or on the radio path and our own equipment is running. Times are calculated (OP-13).

##### 1.2 Which circuit has failed

**Do not trust a port that shows up.** Every carrier port except CF-02 stays up/up when the service behind it fails. The sign is a lost OSPF neighbor, about 40 seconds after the fault, or for Hudson a failed track. Read-only commands: show ip ospf neighbor, show ip interface brief, show track 1 (col-rt1).

| **What you see**                                                             | **Lost**              | **Remember**                                                    |
|------------------------------------------------------------------------------|-----------------------|-----------------------------------------------------------------|
| sst-cr2 Te1/0/1 and col-cr1 Te1/0/1 down/down                                | **CF-02**             | If sst-cr1 has also lost its neighbors on Te1/0/1: cable SS-144 |
| sst-cr1 loses all neighbors on Te1/0/1; col-rt1 keeps the others on Gi0/0/0  | **CF-01-1**           |                                                                 |
| col-rt1 loses all neighbors on Gi0/0/0; sst-cr1 keeps the others on Te1/0/1  | **CF-01-2**           | Card authorization and crew internet are lost                   |
| sst-cr1 and col-rt1 both lose all their E-LAN neighbors                      | **CF-01 whole**       | Long Island City is cut off                                     |
| Only 10.255.0.31 lost on the E-LAN                                           | **CF-01-3**           |                                                                 |
| Only 10.255.0.41, .42 or .44 lost on the E-LAN                               | **CF-01-4, -5 or -7** | Its tunnel neighbor stays FULL                                  |
| Only 10.255.0.43 lost on the E-LAN                                           | **CF-01-6**           | Cut off, although its tunnel still shows FULL                   |
| sst-cr2 and ebn-cr2 lose each other on the microwave                         | **CF-03**             |                                                                 |
| col-rt1 track 1 down and all four tunnels down                               | **CF-04**             | Card authorization and crew internet are lost                   |
| One tunnel down on col-rt1, its terminal still on the E-LAN                  | **CF-06 to 09**       | No service affected                                             |
| No alarm. 198.51.100.41 does not answer sst-cr1; office internet not working | **CF-05**             | Nothing switches over                                           |

##### 1.3 What is normal, and what misleads

| **What you see**                                              | **Meaning**       | **Why**                                                                                           |
|---------------------------------------------------------------|-------------------|---------------------------------------------------------------------------------------------------|
| sst-cr1 and sst-cr2 Te1/0/16 down; Po1 has one member         | Normal at present | Optic suspected faulty since July 2025 (CHG-25-033). Po1 runs on Te1/0/15.                        |
| ebn-cr2 Te1/1/6 down                                          | Normal            | Configured for the fuel dock, but no fiber was ever laid.                                         |
| Microwave ports described as STANDBY PATH                     | Misleading        | The link carries camera control and the nightly file copy. Its loss is felt.                      |
| Tunnel103 up and lic-rt1 FULL over it                         | Misleading        | It can carry no traffic. Long Island City has no working backup.                                  |
| ebn-cr2, not ebn-cr1, is active for every Erie Basin gateway  | Normal            | So since September 27, 2025 (CHG-25-041).                                                         |
| sst-cr2 is active for VLANs 30 and 35, sst-cr1 for the rest   | Normal            | Set on May 21, 2024 (CHG-24-031).                                                                 |
| sst-cr1 has a different default route from every other device | Normal            | sst-cr1 uses Battery. All others use Hudson.                                                      |
| A carrier port shows up/up                                    | Proves nothing    | Only CF-02 takes its port down when it fails. For all others look at the neighbors, not the port. |

##### 1.4 Whom to call

Carriers accept faults from the company’s Technology Department only. **Company contact at night: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_** (not in the papers supplied; OP-01). Give the carrier its own circuit ID, never our CF number.

| **Circuit** | **Call**                       | **Telephone**    | **Hours**                                 | **Quote**                                 |
|-------------|--------------------------------|------------------|-------------------------------------------|-------------------------------------------|
| CF-01       | Tidewater Metro Networks (TMN) | \(212\) 555-0144 | 24 hours                                  | TMN-ELAN-4471, and the port 4471-01 to 07 |
| CF-02       | Cortlandt Fiber Exchange (CFX) | \(646\) 555-0182 | 24 hours                                  | CFX-10GW-20887                            |
| CF-03       | Upper Bay Radio Services       | \(718\) 555-0126 | Weekdays 08:00 to 18:00. Next working day | 18 GHz link, 88 South St to Erie Basin    |
| CF-04       | Hudson Exchange Networks (HEN) | \(212\) 555-0117 | 24 hours                                  | HEN-IP-30716                              |
| CF-05       | Battery Broadband Business     | \(718\) 555-0160 | 24 hours                                  | BB-B-118204                               |
| CF-06 to 09 | Meridian Wireless Business     | \(800\) 555-0139 | 06:00 to 24:00                            | MW-88120-1 to -4                          |

#### 2. About this record

This record describes the company’s network as it runs today: the South Street office and Operations Control Center, the Varick Street cage, the Erie Basin home port and the four terminals. Telephones, desktop equipment and vessel systems are not covered. Individual desk and camera ports are not listed. The companion workbook, BCF-NET-001 Revision 4 Schedules, holds the same facts in full, with serial numbers and every route.

**Where papers disagreed, the device configurations were followed.** The other sources were the circuit file (August 6), the change log (August 13), the address and asset registers, the service register (July 30) and TMN’s notice PW-60218.

**The collection was taken during a fault.** It ran from 01:38 to 01:51 Eastern on August 12. TMN had South Street’s E-LAN port (CF-01-1) out from 00:14 to 03:52 that night. The routing tables collected therefore show the network with that port lost. Normal routes were calculated from the configurations. The same calculation, with CF-01-1 removed, reproduces all 258 OSPF routes in the six tables collected. A repeat on an ordinary night is still needed (OP-12).

The collection also shows how a real carrier fault behaves: sst-cr1 Te1/0/1 stayed up/up throughout, its gateways did not move, and routes changed about a minute after TMN’s stated start.

Device clocks run on UTC. Eastern Daylight Time is four hours behind. Times in this record are Eastern unless marked UTC. “OP” numbers refer to section 13.

###### Terms

| **E-LAN**             | The TMN Ethernet service. All seven ports share one network, 10.255.10.0/28.                                                                       |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| **OSPF**              | The routing protocol. Neighbors exchange hellos every 10 seconds and give up after 40. That is why most takeovers take about 40 seconds.           |
| **Neighbor FULL**     | The normal working state between two OSPF routers.                                                                                                 |
| **Gateway**           | The address a device sends to when leaving its own VLAN. At South Street and Erie Basin two switches share it (HSRP): one active, one standing by. |
| **Default route**     | Where a router sends internet traffic.                                                                                                             |
| **Translation (NAT)** | Replacing a private address with a public one on the way to the internet. Untranslated traffic is discarded by the internet carriers.              |

#### 3. Sites

| **Code** | **Site**         | **Address**                            | **Use**                                      | **Network equipment**                                                                 |
|----------|------------------|----------------------------------------|----------------------------------------------|---------------------------------------------------------------------------------------|
| SST      | South Street     | 88 South Street, 11th floor, Manhattan | Offices and Operations Control Center (OCC)  | Comms room racks R1 and R2. Microwave dish on roof                                    |
| COL      | Varick Street    | Varick Street, cage 4-117, Manhattan   | Colocation: ticketing and operations servers | Single rack in the cage                                                               |
| EBN      | Erie Basin       | Erie Basin, Red Hook, Brooklyn         | Home port, workshop, fuel dock, crew base    | Building 2 comms room, and a cabinet in the fuel dock office. Dish on Building 2 roof |
| P11      | Pier 11          | Pier 11, Manhattan                     | Terminal                                     | Kiosk B wall cabinet                                                                  |
| E34      | East 34th Street | East 34th Street, Manhattan            | Terminal and ticket office                   | Ticket office wall cabinet                                                            |
| LIC      | Long Island City | Long Island City, Queens               | Terminal                                     | Landing kiosk wall cabinet                                                            |
| BRG      | Bay Ridge        | Bay Ridge, Brooklyn                    | Terminal                                     | Landing kiosk wall cabinet                                                            |

#### 4. Equipment

Nineteen company devices. Serial numbers, rack positions, carrier equipment, radios, wireless access points and UPS units are in the Equipment schedule.

| **Device**  | **Model**       | **Site** | **Function**                                | **Management address** | **Software** |
|-------------|-----------------|----------|---------------------------------------------|------------------------|--------------|
| **sst-cr1** | C9500-16X       | SST      | Core 1. E-LAN, Battery internet             | 10.255.0.1             | 17.09.04a    |
| **sst-cr2** | C9500-16X       | SST      | Core 2. Wavelength, microwave               | 10.255.0.2             | 17.09.04a    |
| **sst-as1** | C9300-48P       | SST      | Access, desks and contact center            | 10.10.10.11            | 17.09.04a    |
| **sst-as2** | WS-C3850-48P    | SST      | Access, OCC, desks, contact center          | 10.10.10.12            | 16.12.10a    |
| **col-rt1** | C8300-1N1S-4T2X | COL      | Router. E-LAN, Hudson internet, LTE tunnels | 10.255.0.21            | 17.09.04a    |
| **col-cr1** | C9500-16X       | COL      | Core. Wavelength, gateways                  | 10.255.0.22            | 17.09.04a    |
| **col-as1** | C9300-24T       | COL      | Access, servers                             | 10.20.30.11            | 17.09.04a    |
| **ebn-cr1** | C9300-24UX      | EBN      | Core 1. E-LAN                               | 10.255.0.31            | 17.09.04a    |
| **ebn-cr2** | C9300-24UX      | EBN      | Core 2. Microwave, active gateways          | 10.255.0.32            | 17.09.04a    |
| **ebn-as1** | C9200L-24P-4X   | EBN      | Access, workshop, crew room, yard cameras   | 10.30.10.11            | 17.09.04a    |
| **ebn-as2** | C9200L-24P-4X   | EBN      | Access, fuel dock                           | 10.30.10.12            | 17.09.04a    |
| **p11-rt1** | C1111-8PLTEEA   | P11      | Router. E-LAN, LTE                          | 10.255.0.41            | 17.06.05     |
| **p11-as1** | C9200L-24P-4G   | P11      | Access, terminal                            | 10.41.10.11            | 17.09.04a    |
| **e34-rt1** | C1111-8PLTEEA   | E34      | Router. E-LAN, LTE                          | 10.255.0.42            | 17.06.05     |
| **e34-as1** | C9200L-24P-4G   | E34      | Access, terminal                            | 10.42.10.11            | 17.09.04a    |
| **lic-rt1** | C1111-8PLTEEA   | LIC      | Router. E-LAN, LTE                          | 10.255.0.43            | 17.06.05     |
| **lic-as1** | C9200L-24P-4G   | LIC      | Access, terminal                            | 10.43.10.11            | 17.09.04a    |
| **brg-rt1** | C1111-8PLTEEA   | BRG      | Router. E-LAN, LTE                          | 10.255.0.44            | 17.06.05     |
| **brg-as1** | C9200L-24P-4G   | BRG      | Access, terminal                            | 10.44.10.11            | 17.09.04a    |

Also connected: **barge-sw**, a WS-C2960C serving the contractor office on the maintenance barge, on ebn-as1 Gi1/0/24. It is not in the asset register and was due to be removed by June 30 (OP-09). No UPS is recorded for the terminals or the fuel dock office.

#### 5. Circuits

[TABLE]

- **E-LAN.** Multipoint, untagged, 1,600-byte frames. TMN discards CDP, LLDP and spanning tree, so devices do not see each other by CDP across it. Link loss forwarding was not ordered: that is why a port stays up when the service fails.

- **Wavelength.** Unprotected. CFX turns its laser off at both ends on a line failure, so both ports go down.

- **Microwave.** Company owned, 2.9 km roof to roof. Ethernet ports stay up on loss of signal.

- **Internet.** Hudson accepts only 203.0.113.16/29 and Battery only 198.51.100.40/29 from us.

- **LTE.** Four lines share 20 GB, then slow to 1 Mb/s. Each line carries an encrypted tunnel to col-rt1. The tunnels reach col-rt1 through Hudson, so they need CF-04 as well.

#### 6. Wide area connections

(picture: Drawing of the wide area connections between South Street, Varick Street, Erie Basin and the four terminals, with circuit references, ports and rates.)

Figure 1. Wide area connections

#### 7. Switching

All switches run Rapid PVST+. VLAN 99 is the native VLAN on trunks and carries nothing. Spanning tree keeps one path open for each VLAN and blocks the rest. Blocked and forwarding ports were worked out from the configured priorities and hardware addresses; port states were not in the collection.

##### 7.1 South Street

(picture: Drawing of South Street switching, with separate panels for VLANs 10 to 40 and for VLAN 70.)

Figure 2. South Street switching

- sst-cr1 is spanning-tree root for VLANs 10, 20, 30, 35 and 40, with sst-cr2 second.

- **VLAN 70 is different.** It has no priority set, so the lowest hardware address wins and sst-as2 is root. The trunk between the cores is blocked for VLAN 70, and its traffic between them crosses sst-as2 (OP-22).

- Port-channel 1 was built with two links. Te1/0/16 has been down since July 2025 (OP-20).

- VLANs 30 and 35 have their gateway on sst-cr2, but the access switches reach it through sst-cr1 and Port-channel 1.

##### 7.2 Erie Basin

(picture: Drawing of Erie Basin switching, showing the single uplink to the fuel dock switch and the second uplink that was never installed.)

Figure 3. Erie Basin switching

- ebn-cr1 is spanning-tree root for all four VLANs. ebn-cr2 holds all four gateways. Most traffic therefore crosses the trunk between them.

- **The fuel dock switch has one uplink**, to ebn-cr1 Te1/1/6. The second is configured at both ends but was never built (OP-21).

##### 7.3 Varick Street and the terminals

At Varick Street, col-as1 Te1/1/1 connects to col-cr1 Te1/0/5, and col-cr1 Te1/0/2 to col-rt1 Te0/0/4. Each terminal has one switch, uplinked by Gi1/1/1 to its router’s Gi0/0/1. There is one path and no loop at any of these sites. col-cr1 and each terminal switch are root for their own VLANs.

#### 8. VLANs and addresses

| **Site** | **VLAN** | **Name**    | **Subnet**    | **Gateway** | **Active on** | **Standby** | **Used for**                                           |
|----------|----------|-------------|---------------|-------------|---------------|-------------|--------------------------------------------------------|
| SST      | 10       | MGMT-SST    | 10.10.10.0/24 | 10.10.10.1  | sst-cr1       | sst-cr2     | Switch and UPS management                              |
| SST      | 20       | OFFICE      | 10.10.20.0/23 | 10.10.20.1  | sst-cr1       | sst-cr2     | Desks, printers, wireless. DHCP                        |
| SST      | 30       | OCC         | 10.10.30.0/24 | 10.10.30.1  | sst-cr2       | sst-cr1     | OCC consoles, camera wall decoders, sst-pid01. DHCP    |
| SST      | 35       | SST-SERVERS | 10.10.35.0/24 | 10.10.35.1  | sst-cr2       | sst-cr1     | sst-fs01, sst-vh01 servers, monitoring                 |
| SST      | 40       | VOICE       | 10.10.40.0/24 | 10.10.40.1  | sst-cr1       | sst-cr2     | Phones. DHCP                                           |
| SST      | 70       | CONTACT-CTR | 10.10.70.0/24 | 10.10.70.1  | sst-cr1       | sst-cr2     | Contact center, 16 positions. DHCP                     |
| COL      | 210      | TICKETING   | 10.20.10.0/24 | 10.20.10.1  | col-cr1       | None        | Ticketing servers                                      |
| COL      | 220      | OPS-APPS    | 10.20.20.0/24 | 10.20.20.1  | col-cr1       | None        | ops-avl01, ops-fuel01, ops-dc02                        |
| COL      | 230      | MGMT-COL    | 10.20.30.0/24 | 10.20.30.1  | col-cr1       | None        | Switch, PDU and server management                      |
| EBN      | 110      | MGMT-EBN    | 10.30.10.0/24 | 10.30.10.1  | ebn-cr2       | ebn-cr1     | Switch and UPS management, jump PC                     |
| EBN      | 120      | SHOP-CREW   | 10.30.20.0/24 | 10.30.20.1  | ebn-cr2       | ebn-cr1     | Shop, crew room, dock office, wireless, barge-sw. DHCP |
| EBN      | 130      | FUEL-TELEM  | 10.30.30.0/24 | 10.30.30.1  | ebn-cr2       | ebn-cr1     | PLC gateway and tank gauges                            |
| EBN      | 160      | CCTV-EBN    | 10.30.60.0/24 | 10.30.60.1  | ebn-cr2       | ebn-cr1     | Nine cameras and NVR-EBN-1                             |
| P11      | 10       | MGMT        | 10.41.10.0/24 | 10.41.10.1  | p11-rt1       | None        | Switch management                                      |
| P11      | 20       | TVM         | 10.41.20.0/24 | 10.41.20.1  | p11-rt1       | None        | Ticket machines. DHCP                                  |
| P11      | 30       | PIDS        | 10.41.30.0/24 | 10.41.30.1  | p11-rt1       | None        | Passenger displays. DHCP                               |
| P11      | 40       | CCTV        | 10.41.40.0/24 | 10.41.40.1  | p11-rt1       | None        | Cameras                                                |
| E34      | 10       | MGMT        | 10.42.10.0/24 | 10.42.10.1  | e34-rt1       | None        | Switch management                                      |
| E34      | 20       | TVM         | 10.42.20.0/24 | 10.42.20.1  | e34-rt1       | None        | Ticket machines. DHCP                                  |
| E34      | 30       | PIDS        | 10.42.30.0/24 | 10.42.30.1  | e34-rt1       | None        | Passenger displays. DHCP                               |
| E34      | 40       | CCTV        | 10.42.40.0/24 | 10.42.40.1  | e34-rt1       | None        | Cameras                                                |
| E34      | 50       | GUEST-WIFI  | 10.42.50.0/24 | 10.42.50.1  | e34-rt1       | None        | Waiting-room guest Wi-Fi. No DHCP source found         |
| LIC      | 10       | MGMT        | 10.43.10.0/24 | 10.43.10.1  | lic-rt1       | None        | Switch management                                      |
| LIC      | 20       | TVM         | 10.43.20.0/24 | 10.43.20.1  | lic-rt1       | None        | Ticket machines. DHCP                                  |
| LIC      | 30       | PIDS        | 10.43.30.0/24 | 10.43.30.1  | lic-rt1       | None        | Passenger displays. DHCP                               |
| LIC      | 40       | CCTV        | 10.43.40.0/24 | 10.43.40.1  | lic-rt1       | None        | Cameras                                                |
| BRG      | 10       | MGMT        | 10.44.10.0/24 | 10.44.10.1  | brg-rt1       | None        | Switch management                                      |
| BRG      | 20       | TVM         | 10.44.20.0/24 | 10.44.20.1  | brg-rt1       | None        | Ticket machines. DHCP                                  |
| BRG      | 30       | PIDS        | 10.44.30.0/24 | 10.44.30.1  | brg-rt1       | None        | Passenger displays. DHCP                               |
| BRG      | 40       | CCTV        | 10.44.40.0/24 | 10.44.40.1  | brg-rt1       | None        | Cameras                                                |

| **Transit and public network** | **Use**                              | **Addresses**                                                                          |
|--------------------------------|--------------------------------------|----------------------------------------------------------------------------------------|
| 10.255.10.0/28                 | TMN E-LAN (CF-01)                    | sst-cr1 .1, col-rt1 .2, ebn-cr1 .3, p11-rt1 .11, e34-rt1 .12, lic-rt1 .13, brg-rt1 .14 |
| 10.255.20.0/30                 | South Street core link               | sst-cr1 .1, sst-cr2 .2                                                                 |
| 10.255.20.4/30                 | Wavelength (CF-02)                   | sst-cr2 .5, col-cr1 .6                                                                 |
| 10.255.20.8/30                 | Varick Street core link              | col-cr1 .9, col-rt1 .10                                                                |
| 10.255.30.0/30                 | Microwave (CF-03)                    | sst-cr2 .1, ebn-cr2 .2                                                                 |
| 10.255.30.4/30                 | Erie Basin core link                 | ebn-cr1 .5, ebn-cr2 .6                                                                 |
| 10.255.40.0/30                 | LTE tunnel, Pier 11 (CF-06)          | col-rt1 Tunnel101 .1, p11-rt1 .2                                                       |
| 10.255.40.4/30                 | LTE tunnel, East 34th St (CF-07)     | col-rt1 Tunnel102 .5, e34-rt1 .6                                                       |
| 10.255.40.8/30                 | LTE tunnel, Long Island City (CF-08) | col-rt1 Tunnel103 .9, lic-rt1 .10                                                      |
| 10.255.40.12/30                | LTE tunnel, Bay Ridge (CF-09)        | col-rt1 Tunnel104 .13, brg-rt1 .14                                                     |
| 203.0.113.16/29                | Hudson internet (CF-04)              | Hudson gateway .17, col-rt1 .18                                                        |
| 198.51.100.40/29               | Battery internet (CF-05)             | Battery gateway .41, sst-cr1 .42                                                       |

Router addresses 10.255.0.x/32 are in section 4. VLANs 20, 120 and the others marked DHCP obtain addresses from 10.10.35.11 at South Street. Name and time servers are 10.10.35.11 and 10.20.20.11. Monitoring and logging go to 10.10.35.21 at South Street.

#### 9. Routing

(picture: Drawing of OSPF areas, link costs, gateways and default routes.)

Figure 4. Routing

##### 9.1 OSPF

OSPF process 1 runs on the ten routers and core switches. Erie Basin and the microwave are in area 10; everything else is in area 0. ebn-cr1 and sst-cr2 join the two areas. Lower cost is preferred: wavelength 20, links inside a site 10, E-LAN 100, microwave 1000, LTE 2000.

**Cost does not decide everything.** A router prefers a route inside an area it belongs to over any route from another area. sst-cr2 belongs to area 10 through the microwave, so it always sends Erie Basin traffic over the microwave, at cost 1100, and ignores the E-LAN route at 210. Traffic from Erie Basin to South Street goes the other way round, over the E-LAN. This is why the camera wall and the work packs use one circuit in each direction.

##### 9.2 Neighbors to expect in normal running

| **Device**           | **Interface**             | **Neighbors**                                                                                       |
|----------------------|---------------------------|-----------------------------------------------------------------------------------------------------|
| **sst-cr1**          | Te1/0/3                   | sst-cr2                                                                                             |
|                      | Te1/0/1 (E-LAN)           | col-rt1, ebn-cr1, p11-rt1, e34-rt1, lic-rt1, brg-rt1, all FULL. sst-cr1 is backup designated router |
| **sst-cr2**          | Te1/0/1, Te1/0/2, Te1/0/3 | col-cr1, ebn-cr2, sst-cr1                                                                           |
| **col-cr1**          | Te1/0/1, Te1/0/2          | sst-cr2, col-rt1                                                                                    |
| **col-rt1**          | Te0/0/4                   | col-cr1                                                                                             |
|                      | Gi0/0/0 (E-LAN)           | sst-cr1, ebn-cr1, p11-rt1, e34-rt1, lic-rt1, brg-rt1, all FULL. col-rt1 is designated router        |
|                      | Tunnel101, 102, 103, 104  | p11-rt1, e34-rt1, lic-rt1, brg-rt1                                                                  |
| **ebn-cr1**          | Te1/1/3                   | ebn-cr2                                                                                             |
|                      | Te1/1/1 (E-LAN)           | col-rt1 and sst-cr1 FULL. The four terminals show 2WAY, which is normal                             |
| **ebn-cr2**          | Te1/1/1, Te1/1/3          | sst-cr2, ebn-cr1                                                                                    |
| **Terminal routers** | Gi0/0/0, Tunnel100        | col-rt1 and sst-cr1 FULL, the rest 2WAY; col-rt1 over the tunnel                                    |

##### 9.3 Gateways

At South Street sst-cr1 is active for VLANs 10, 20, 40 and 70, and sst-cr2 for VLANs 30 and 35. Each watches its own Te1/0/1 and gives up its gateways only if that **port goes down**.

- CF-02 takes its port down, so VLANs 30 and 35 move to sst-cr1.

- CF-01-1 does not take its port down, so **the gateways on sst-cr1 do not move when the E-LAN fails.** Traffic still gets out, through sst-cr2.

At Erie Basin ebn-cr2 is active for every VLAN and watches nothing (OP-06).

##### 9.4 Internet access

|                                    | **Hudson (CF-04)**                                                                                                   | **Battery (CF-05)**                                          |
|------------------------------------|----------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| **Router**                         | col-rt1                                                                                                              | sst-cr1                                                      |
| **Used by**                        | Every device except sst-cr1: terminals, Erie Basin, Varick Street, and South Street VLANs 30 and 35                  | sst-cr1 only: South Street VLANs 10, 20, 40 and 70           |
| **How failure is noticed**         | col-rt1 pings 203.0.113.17 every 10 seconds. After about 30 seconds without an answer it withdraws the default route | **It is not noticed.** The default route stays               |
| **Addresses translated**           | All of 10.0.0.0/8                                                                                                    | **10.10.0.0/16 only (South Street)**                         |
| **Can it stand in for the other?** | Not automatically                                                                                                    | For VLANs 30 and 35. **Not for the terminals or Erie Basin** |

##### 9.5 LTE tunnels and Long Island City

Tunnel101 to 104 on col-rt1 run to Tunnel100 on each terminal router. They stay up at all times and are used only when the terminal’s E-LAN port is lost.

**The Long Island City tunnel does not work as a backup.** lic-rt1 has “ip ospf network broadcast” on its end; col-rt1 uses the point-to-point default. The two become neighbors and show FULL, but OSPF cannot use the link and installs no route over it. Pier 11, East 34th Street and Bay Ridge have matching ends (OP-02).

#### 10. Service routes in normal running

Routes show the circuits and the devices that route the traffic, in order. Switches on the way are left out except where it matters. Each terminal uses its own port: CF-01-4 Pier 11, CF-01-5 East 34th St, CF-01-6 Long Island City, CF-01-7 Bay Ridge.

[TABLE]

#### 11. Effect of losing each circuit

Each card gives the signs, the services affected and how they run meanwhile, the services not affected, and what to watch for. Unless a card says otherwise, traffic moves back by itself within about a minute of the repair and nothing need be done on our side.

##### 11.1 CF-01-1. E-LAN port, South Street

| **What you will see** | sst-cr1 loses every OSPF neighbor on Te1/0/1 but keeps sst-cr2 on Te1/0/3. Te1/0/1 still shows up/up. The other E-LAN routers lose only 10.255.0.1. The South Street gateways do not move. |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

| **Affected**                             | **Interrupted**  | **Meanwhile runs over**                                                                                               |
|------------------------------------------|------------------|-----------------------------------------------------------------------------------------------------------------------|
| **SV-02** Yard and fuel dock camera wall | About 40 seconds | Pictures: E-LAN to Varick Street, then wavelength CF-02 to South Street. Camera control stays on the microwave.       |
| **SV-03** Work packs and drawings sync   | About 40 seconds | Files stay on the microwave; the return direction moves to E-LAN, Varick Street and CF-02. The copy stalls meanwhile. |
| **SV-06** Passenger information displays | About 40 seconds | Wavelength CF-02 to Varick Street, then CF-01-2 and the E-LAN.                                                        |

| **Not affected**  | SV-01 Vessel dispatch and tracking; SV-04 Ticket sales; SV-05 Card authorization; SV-07 Office internet; SV-08 OCC weather, tide and AIS feeds; SV-09 Fuel dock telemetry; SV-10 Crew scheduling and crew-room internet; SV-11 Contact center ticket lookup. |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Taken over by** | The wavelength (CF-02). South Street reaches the E-LAN sites through Varick Street.                                                                                                                                                                          |
| **Watch for**     | Cable SS-144 also carries CF-02. If CF-02 goes down as well, use the card for cable SS-144 (section 12.1).                                                                                                                                                   |
| **Report to**     | TMN Service Desk, (212) 555-0144, 24 hours. Quote TMN-ELAN-4471 and port 4471-01.                                                                                                                                                                            |

##### 11.2 CF-01-2. E-LAN port, Varick Street

| **What you will see** | col-rt1 loses every neighbor on Gi0/0/0 but keeps col-cr1 and the four tunnels. Gi0/0/0 still shows up/up. sst-cr1 keeps Erie Basin and the four terminals on Te1/0/1; only 10.255.0.21 is gone. |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

| **Affected**                                     | **Interrupted**      | **Meanwhile runs over**                                                                                                                                 |
|--------------------------------------------------|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| **SV-02** Yard and fuel dock camera wall         | Brief pause possible | Route unchanged. May pause for a few seconds about 40 seconds after the fault, when sst-cr1 takes over as E-LAN designated router.                      |
| **SV-03** Work packs and drawings sync           | Brief pause possible | As SV-02.                                                                                                                                               |
| **SV-04** Ticket sales                           | About 40 seconds     | E-LAN to South Street (CF-01-1), then wavelength CF-02 to Varick Street. All four terminals.                                                            |
| **SV-05** Card authorization                     | Lost until repaired  | NOTHING. sst-cr1 sends this traffic to Battery without translating its address, and Battery discards it. LTE is up but is not used. All four terminals. |
| **SV-06** Passenger information displays         | Brief pause possible | As SV-02.                                                                                                                                               |
| **SV-09** Fuel dock telemetry                    | About 40 seconds     | Out: E-LAN to South Street, then CF-02. Back: CF-02, then the microwave.                                                                                |
| **SV-10** Crew scheduling and crew-room internet | Lost until repaired  | NOTHING. Same cause as SV-05.                                                                                                                           |

| **Not affected**  | SV-01 Vessel dispatch and tracking; SV-07 Office internet; SV-08 OCC weather, tide and AIS feeds; SV-11 Contact center ticket lookup.                                                                  |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Taken over by** | South Street and the wavelength (CF-02), for traffic to the Varick Street servers. Nothing takes over internet access for the terminals and Erie Basin, although the Hudson circuit itself is working. |
| **Watch for**     | If CF-02 also fails, Varick Street can be reached only over the terminals’ LTE.                                                                                                                        |

… (the rest is in the original file)

## BCF-NET-001\_Network\_Schedules\_Rev4.xlsx

[Open the file](output/BCF-NET-001_Network_Schedules_Rev4.xlsx) · Excel workbook, 52 KB

**Sheet: Read me**

| BCF-NET-001 Network As-Built Record, Revision 4: Schedules |   |
|---|---|
| August 2026. To be read with the record. Network as collected on August 12, 2026. |   |
| Sheet | What it holds |
| Equipment | Company network devices, carrier equipment, radios, access points and UPS units |
| Links | Every link between devices, with both ports and its state |
| Circuits | Circuits CF-01-1 to CF-09, port by port, with carrier IDs and physical routes |
| VLANs | VLANs, subnets and gateways |
| Addresses | Transit and public networks, router and switch addresses, shared servers |
| Service routes | The route of each service in normal running, in each direction |
| Effect summary | One row per circuit, one column per service |
| Effect of loss | One row for each circuit and service: interruption, and the route in each direction while the circuit is out |
| Open points | Points not settled and decisions needed, with proposed owners |
| Basis | Normal routes are calculated from the device configurations, because the collection was taken while CF-01-1 was out (OP-12). The same calculation with CF-01-1 removed reproduces all 258 OSPF routes collected. Interruption times are calculated (OP-13). |
| Meaning of “lost” | The service has failed in the carrier’s network or on the radio path, with our own equipment still running. |
| Interruption | About 40 seconds: a lost OSPF neighbor (40-second timer). About 30 seconds: the check on Hudson’s gateway. A few seconds: the port itself goes down (CF-02 only). Lost until repaired: nothing takes over. |
| Left out on purpose | Passwords, keys and SNMP strings; carrier account numbers and charges; individual desk and camera ports. |

**Sheet: Equipment**

| Equipment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Carrier equipment is the carrier’s property. Blank means not recorded in the papers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Name | Site | Class | Function | Model | Serial | Base MAC | Software | Management address | Location | Rack position | Installed | Asset no. | Owner | Notes |
| sst-cr1 | SST | Switch | Core 1. E-LAN, Battery internet | C9500-16X | FCW2431A0KD | 70:1f:53:a2:6c:00 | 17.09.04a | 10.255.0.1 | South St 11th fl comms room | R1 U38 | 2020-10-06 | BCF-N1043 | Company | Te1/0/16 down (OP-20) |
| sst-cr2 | SST | Switch | Core 2. Wavelength, microwave | C9500-16X | FCW2431A0M7 | 70:1f:53:a2:71:80 | 17.09.04a | 10.255.0.2 | South St 11th fl comms room | R2 U38 | 2020-10-06 | BCF-N1046 | Company |   |
| sst-as1 | SST | Switch | Access, desks and contact center | C9300-48P | FJC27221Q4X | 4c:e1:76:08:2b:00 | 17.09.04a | 10.10.10.11 | South St 11th fl comms room | R1 U34 | 2025-06-14 | BCF-N1049 (old unit) | Company | Replaced under CHG-25-027. The asset register still describes the scrapped unit (OP-23) |
| sst-as2 | SST | Switch | Access, OCC, desks, contact center | WS-C3850-48P | FCW2119D0TS | 00:5d:73:1c:4a:80 | 16.12.10a | 10.10.10.12 | South St 11th fl comms room | R2 U34 | 2017-06-21 | BCF-N1052 | Company |   |
| col-rt1 | COL | Router | Router. E-LAN, Hudson internet, LTE tunnels | C8300-1N1S-4T2X | FLM2650T08R |   | 17.09.04a | 10.255.0.21 | Varick St cage 4-117 | U40 | 2023-02-14 | BCF-N1055 | Company |   |
| col-cr1 | COL | Switch | Core. Wavelength, gateways | C9500-16X | FCW2431A0N2 | 70:1f:53:b0:14:00 | 17.09.04a | 10.255.0.22 | Varick St cage 4-117 | U38 | 2020-10-20 | BCF-N1058 | Company |   |
| col-as1 | COL | Switch | Access, servers | C9300-24T | FJC27010B7H | 4c:e1:76:31:90:80 | 17.09.04a | 10.20.30.11 | Varick St cage 4-117 | U36 | 2024-03-11 | BCF-N1061 | Company |   |
| ebn-cr1 | EBN | Switch | Core 1. E-LAN | C9300-24UX | FJC2905L3VW | 6c:13:d5:4e:20:00 | 17.09.04a | 10.255.0.31 | Erie Basin Bldg 2 comms | U20 | 2025-09-27 | BCF-N1064 | Company | Replaced September 27, 2025 (CHG-25-041) |
| ebn-cr2 | EBN | Switch | Core 2. Microwave, active gateways | C9300-24UX | FJC2639M1QA | 4c:e1:76:55:0c:80 | 17.09.04a | 10.255.0.32 | Erie Basin Bldg 2 comms | U18 | 2022-08-30 | BCF-N1067 | Company |   |
| ebn-as1 | EBN | Switch | Access, workshop, crew room, yard cameras | C9200L-24P-4X | JAE26411PLC | 34:73:2d:6a:88:00 | 17.09.04a | 10.30.10.11 | Erie Basin Bldg 2 comms | U16 | 2022-08-30 | BCF-N1070 | Company |   |
| ebn-as2 | EBN | Switch | Access, fuel dock | C9200L-24P-4X | JAE26411PNE | 34:73:2d:6b:03:80 | 17.09.04a | 10.30.10.12 | Erie Basin fuel dock office | Fuel dock office cab | 2022-08-31 | BCF-N1073 | Company |   |
| p11-rt1 | P11 | Router | Router. E-LAN, LTE | C1111-8PLTEEA | FGL2552LHQ3 |   | 17.06.05 | 10.255.0.41 | Pier 11 kiosk B | Wall cab | 2021-12-01 | BCF-N1076 | Company |   |
| p11-as1 | P11 | Switch | Access, terminal | C9200L-24P-4G | JAE26180XWF | 34:73:2d:90:11:00 | 17.09.04a | 10.41.10.11 | Pier 11 kiosk B | Wall cab | 2021-12-01 | BCF-N1088 | Company |   |
| e34-rt1 | E34 | Router | Router. E-LAN, LTE | C1111-8PLTEEA | FGL2552LHR9 |   | 17.06.05 | 10.255.0.42 | E 34th St ticket office | Wall cab | 2021-12-02 | BCF-N1079 | Company |   |
| e34-as1 | E34 | Switch | Access, terminal | C9200L-24P-4G | JAE26180XXN | 34:73:2d:90:2a:80 | 17.09.04a | 10.42.10.11 | E 34th St ticket office | Wall cab | 2021-12-02 | BCF-N1091 | Company |   |
| lic-rt1 | LIC | Router | Router. E-LAN, LTE | C1111-8PLTEEA | FGL2552LHSK |   | 17.06.05 | 10.255.0.43 | LIC landing kiosk | Wall cab | 2021-12-03 | BCF-N1082 | Company | LTE tunnel carries no traffic (OP-02) |
| lic-as1 | LIC | Switch | Access, terminal | C9200L-24P-4G | JAE26180Y0B | 34:73:2d:90:44:00 | 17.09.04a | 10.43.10.11 | LIC landing kiosk | Wall cab | 2021-12-03 | BCF-N1094 | Company |   |
| brg-rt1 | BRG | Router | Router. E-LAN, LTE | C1111-8PLTEEA | FGL2552LHT0 |   | 17.06.05 | 10.255.0.44 | Bay Ridge landing kiosk | Wall cab | 2021-12-04 | BCF-N1085 | Company |   |
| brg-as1 | BRG | Switch | Access, terminal | C9200L-24P-4G | JAE26180Y2T | 34:73:2d:90:57:80 | 17.09.04a | 10.44.10.11 | Bay Ridge landing kiosk | Wall cab | 2021-12-04 | BCF-N1097 | Company | Clock shown as unsynchronized (OP-24) |
| sst-ntu-tmn | SST | Carrier NTU | TMN E-LAN termination (CF-01-1) | TMN supplied | TMN-NT-8841 |   |   |   | South St basement MPOE-A, patched to 11th fl |   |   | BCF-N1100 | Carrier |   |
| col-ntu-tmn | COL | Carrier NTU | TMN E-LAN termination (CF-01-2) | TMN supplied | TMN-NT-8842 |   |   |   | Varick St MMR-1 |   |   | BCF-N1103 | Carrier |   |
| ebn-ntu-tmn | EBN | Carrier NTU | TMN E-LAN termination (CF-01-3) | TMN supplied | TMN-NT-8850 |   |   |   | Erie Basin Bldg 2 comms |   |   | BCF-N1106 | Carrier |   |
| sst-mux-cfx | SST | Carrier wave mux | CFX wavelength termination (CF-02) | CFX supplied | CFX-X-2201 |   |   |   | South St 11th fl comms room |   |   | BCF-N1109 | Carrier |   |
| col-mux-cfx | COL | Carrier wave mux | CFX wavelength termination (CF-02) | CFX supplied | CFX-X-2202 |   |   |   | Varick St cage 4-117 |   |   | BCF-N1112 | Carrier |   |
| sst-ont-bb | SST | Carrier ONT | Battery internet termination (CF-05) | Battery supplied | BB-118204 |   |   |   | South St 11th fl comms room |   |   | BCF-N1115 | Carrier |   |
| sst-mw1 | SST | 18 GHz radio | Microwave (CF-03) | Split-mount, 0.6 m dish | MW18-00713 |   |   |   | South St roof |   |   | BCF-N1118 | Company |   |
| ebn-mw1 | EBN | 18 GHz radio | Microwave (CF-03) | Split-mount, 0.6 m dish | MW18-00714 |   |   |   | Erie Basin Bldg 2 roof |   |   | BCF-N1121 | Company |   |
| UPS-SST-1 | SST | UPS | Standby power | 6 kVA rack | US2033-114 |   |   |   | South St 11th fl comms room |   |   | BCF-N1124 | Company |   |
| UPS-SST-2 | SST | UPS | Standby power | 6 kVA rack | US2033-115 |   |   |   | South St 11th fl comms room |   |   | BCF-N1127 | Company |   |
| UPS-EBN-1 | EBN | UPS | Standby power | 3 kVA rack | US2208-071 |   |   |   | Erie Basin Bldg 2 comms |   |   | BCF-N1130 | Company |   |
| sst-ap01 | SST | Wireless AP | Wireless | C9120AXI-B | FJC24131ABQ |   |   |   | South St 11E |   |   | BCF-N1133 | Company |   |
| sst-ap02 | SST | Wireless AP | Wireless | C9120AXI-B | FJC24131ABT |   |   |   | South St 11E |   |   | BCF-N1136 | Company |   |
| sst-ap03 | SST | Wireless AP | Wireless | C9120AXI-B | FJC24131AC0 |   |   |   | South St 11W |   |   | BCF-N1139 | Company |   |
| ebn-ap01 | EBN | Wireless AP | Wireless | C9120AXI-B | FJC25330K2M |   |   |   | Erie Basin crew room |   |   | BCF-N1142 | Company |   |
| e34-ap01 | E34 | Wireless AP | Wireless | C9120AXI-B | FJC29101P4D |   |   |   | E 34th St waiting room |   |   | BCF-N1145 | Company | Guest Wi-Fi, VLAN 50 (OP-08) |
| TMN NT-8851 | P11 | Carrier NTU | TMN E-LAN termination (CF-01-4) | TMN supplied | TMN-NT-8851 |   |   |   | Pier 11 |   |   |   | Carrier | From the circuit file. Not in the asset register (OP-23) |
| TMN NT-8852 | E34 | Carrier NTU | TMN E-LAN termination (CF-01-5) | TMN supplied | TMN-NT-8852 |   |   |   | East 34th St |   |   |   | Carrier | From the circuit file. Not in the asset register (OP-23) |
| TMN NT-8853 | LIC | Carrier NTU | TMN E-LAN termination (CF-01-6) | TMN supplied | TMN-NT-8853 |   |   |   | Long Island City |   |   |   | Carrier | From the circuit file. Not in the asset register (OP-23) |
| TMN NT-8854 | BRG | Carrier NTU | TMN E-LAN termination (CF-01-7) | TMN supplied | TMN-NT-8854 |   |   |   | Bay Ridge |   |   |   | Carrier | From the circuit file. Not in the asset register (OP-23) |
| barge-sw | EBN | Switch | Contractor office, maintenance barge. On ebn-as1 Gi1/0/24, VLAN 120 | WS-C2960C | Not known |   |   |   | Maintenance barge |   | 2026-05-04 |   | Contractor (to confirm) | Due out June 30, 2026 (CHG-26-019, OP-09) |

**Sheet: Links**

| Links between devices |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| State as collected on August 12, 2026. CF-01-1 was out at the time. |   |   |   |   |   |   |   |   |   |
| Site | From | Port | To | Port | Kind | VLANs | State | How known | Notes |
| SST | sst-cr1 | Te1/0/15 | sst-cr2 | Te1/0/15 | Trunk, Port-channel 1 | 10,20,30,35,40,70 | Up | CDP, both ends | Only working member |
| SST | sst-cr1 | Te1/0/16 | sst-cr2 | Te1/0/16 | Trunk, Port-channel 1 | 10,20,30,35,40,70 | DOWN | Interface state | Since July 2025, CHG-25-033 (OP-20) |
| SST | sst-cr1 | Te1/0/3 | sst-cr2 | Te1/0/3 | Routed, 10.255.20.0/30 |   | Up | CDP, both ends | OSPF cost 10 |
| SST | sst-as1 | Te1/1/1 | sst-cr1 | Te1/0/5 | Trunk | 10,20,30,35,40,70 | Up | CDP, both ends | Forwarding for all VLANs |
| SST | sst-as1 | Te1/1/2 | sst-cr2 | Te1/0/5 | Trunk | 10,20,30,35,40,70 | Up | CDP, both ends | Blocked by spanning tree for all VLANs (calculated) |
| SST | sst-as2 | Te1/1/1 | sst-cr1 | Te1/0/6 | Trunk | 10,20,30,35,40,70 | Up | CDP, both ends | Forwarding for all VLANs |
| SST | sst-as2 | Te1/1/2 | sst-cr2 | Te1/0/6 | Trunk | 10,20,30,35,40,70 | Up | CDP, both ends | Blocked for VLANs 10 to 40; forwarding for VLAN 70 (calculated, OP-22) |
| SST | sst-ap01 | Gi0 | sst-as1 | Gi1/0/44 | Access | 20 | Up | CDP, switch end |   |
| SST | sst-ap02 | Gi0 | sst-as1 | Gi1/0/45 | Access | 20 | Up | CDP, switch end |   |
| SST | sst-ap03 | Gi0 | sst-as2 | Gi1/0/46 | Access | 20 | Up | CDP, switch end |   |
| SST | sst-fs01 | NIC1 / NIC2 | sst-cr1 / sst-cr2 | Te1/0/9 on each | Access | 35 | Up | Description, interface state | File server |
| SST | sst-vh01 | NIC1 / NIC2 | sst-cr1 / sst-cr2 | Te1/0/10 on each | Trunk | 10,30,35 | Up | Description, interface state | Virtual server host |
| COL | col-cr1 | Te1/0/2 | col-rt1 | Te0/0/4 | Routed, 10.255.20.8/30 |   | Up | CDP, both ends | OSPF cost 10 |
| COL | col-as1 | Te1/1/1 | col-cr1 | Te1/0/5 | Trunk | 210,220,230 | Up | CDP, both ends | Only uplink |
| COL | col-vh01 | NIC1 | col-cr1 | Te1/0/9 | Trunk | 210,220,230 | Up | Description, interface state | Virtual server host |
| COL | col-vh02 | NIC1 | col-cr1 | Te1/0/10 | Trunk | 210,220,230 | Up | Description, interface state | Virtual server host |
| EBN | ebn-cr1 | Te1/1/2 | ebn-cr2 | Te1/1/2 | Trunk | 110,120,130,160 | Up | CDP, both ends | Forwarding |
| EBN | ebn-cr1 | Te1/1/3 | ebn-cr2 | Te1/1/3 | Routed, 10.255.30.4/30 |   | Up | CDP, both ends | OSPF cost 10, area 10 |
| EBN | ebn-as1 | Te1/1/1 | ebn-cr1 | Te1/1/5 | Trunk | 110,120,130,160 | Up | CDP, both ends | Forwarding |
| EBN | ebn-as1 | Te1/1/2 | ebn-cr2 | Te1/1/5 | Trunk | 110,120,130,160 | Up | CDP, both ends | Blocked by spanning tree (calculated) |
| EBN | ebn-as2 | Te1/1/1 | ebn-cr1 | Te1/1/6 | Trunk | 110,120,130,160 | Up | CDP, both ends | Only uplink to the fuel dock |
| EBN | ebn-as2 | Te1/1/2 | ebn-cr2 | Te1/1/6 | Trunk (configured) | 110,120,130,160 | NOT INSTALLED | Port down, no CDP, change log | No fiber. CHG-25-042 (OP-21) |
| EBN | ebn-ap01 | Gi0 | ebn-as1 | Gi1/0/14 | Access | 120 | Up | CDP, switch end |   |
| EBN | barge-sw | Gi0/9 | ebn-as1 | Gi1/0/24 | Access | 120 | Up | CDP, switch end | Temporary, due out June 30, 2026 (OP-09) |
| EBN | NVR-EBN-1 | NIC1 / NIC2 | ebn-cr1 / ebn-cr2 | Te1/0/1 on each | Access | 160 | Up | Description, interface state | Camera recorder |
| P11 | p11-as1 | Gi1/1/1 | p11-rt1 | Gi0/0/1 | Trunk | 10,20,30,40 | Up | CDP, both ends | Only uplink |
| E34 | e34-as1 | Gi1/1/1 | e34-rt1 | Gi0/0/1 | Trunk | 10,20,30,40,50 | Up | CDP, both ends | Only uplink |
| LIC | lic-as1 | Gi1/1/1 | lic-rt1 | Gi0/0/1 | Trunk | 10,20,30,40 | Up | CDP, both ends | Only uplink |
| BRG | brg-as1 | Gi1/1/1 | brg-rt1 | Gi0/0/1 | Trunk | 10,20,30,40 | Up | CDP, both ends | Only uplink |
| E34 | e34-ap01 | Gi0 | e34-as1 | Gi1/0/21 | Access | 50 | Up | CDP, switch end | Guest Wi-Fi |
| WAN | sst-cr1 | Te1/0/1 | TMN E-LAN | 4471-01 | Routed, 10.255.10.0/28 |   | Up; service out when collected | Interface state | CF-01-1. OSPF cost 100 |
| WAN | col-rt1 | Gi0/0/0 | TMN E-LAN | 4471-02 | Routed, 10.255.10.0/28 |   | Up | Interface state, OSPF | CF-01-2. OSPF cost 100 |
| WAN | ebn-cr1 | Te1/1/1 | TMN E-LAN | 4471-03 | Routed, 10.255.10.0/28 |   | Up | Interface state, OSPF | CF-01-3. OSPF cost 100 |
| WAN | p11-rt1 | Gi0/0/0 | TMN E-LAN | 4471-04 | Routed, 10.255.10.0/28 |   | Up | OSPF neighbor seen from col-rt1 | CF-01-4. OSPF cost 100 |
| WAN | e34-rt1 | Gi0/0/0 | TMN E-LAN | 4471-05 | Routed, 10.255.10.0/28 |   | Up | OSPF neighbor seen from col-rt1 | CF-01-5. OSPF cost 100 |
| WAN | lic-rt1 | Gi0/0/0 | TMN E-LAN | 4471-06 | Routed, 10.255.10.0/28 |   | Up | OSPF neighbor seen from col-rt1 | CF-01-6. OSPF cost 100 |
| WAN | brg-rt1 | Gi0/0/0 | TMN E-LAN | 4471-07 | Routed, 10.255.10.0/28 |   | Up | OSPF neighbor seen from col-rt1 | CF-01-7. OSPF cost 100 |
| WAN | sst-cr2 | Te1/0/1 | col-cr1 | Te1/0/1 | Routed, 10.255.20.4/30 |   | Up | CDP, both ends | CF-02. OSPF cost 20 |
| WAN | sst-cr2 | Te1/0/2 | ebn-cr2 | Te1/1/1 | Routed, 10.255.30.0/30 |   | Up | CDP, both ends | CF-03. OSPF cost 1000, area 10. In daily use in spite of its description |
| WAN | col-rt1 | Gi0/0/1 | Hudson gateway | 203.0.113.17 | Internet |   | Up | Interface state | CF-04 |
| WAN | sst-cr1 | Te1/0/2 | Battery gateway | 198.51.100.41 | Internet |   | Up | Interface state | CF-05 |
| WAN | col-rt1 | Tunnel101 | p11-rt1 | Tunnel100 | Encrypted tunnel, 10.255.40.0/30 |   | Up | OSPF, col-rt1 end | CF-06. OSPF cost 2000 |
| WAN | col-rt1 | Tunnel102 | e34-rt1 | Tunnel100 | Encrypted tunnel, 10.255.40.4/30 |   | Up | OSPF, col-rt1 end | CF-07. OSPF cost 2000 |
| WAN | col-rt1 | Tunnel103 | lic-rt1 | Tunnel100 | Encrypted tunnel, 10.255.40.8/30 |   | Up | OSPF, col-rt1 end | CF-08. OSPF cost 2000. CARRIES NO TRAFFIC: network types differ (OP-02) |
| WAN | col-rt1 | Tunnel104 | brg-rt1 | Tunnel100 | Encrypted tunnel, 10.255.40.12/30 |   | Up | OSPF, col-rt1 end | CF-09. OSPF cost 2000 |

**Sheet: Circuits**

| Circuits |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Report faults by carrier circuit ID, not by our CF reference. Faults are accepted from the Technology Department only (OP-01). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Carrier | Carrier circuit ID | Service | Rate | Site or ends | Our port | Our address | Our port when the service fails | Carrier equipment | Physical route | Shares a point of failure with | Fault line | Hours |
| CF-01-1 | Tidewater Metro Networks (TMN) | TMN-ELAN-4471 / 4471-01 | E-LAN port | 1 Gb/s | South Street | sst-cr1 Te1/0/1 | 10.255.10.1 | Stays up | NT-8841, basement MPOE-A | Lateral C-3 to manhole 2216, then TMN duct to node BS2, Broad St. Cable SS-144, fibers 11 and 12 | CF-02 (cable SS-144); CF-01-4 (node BS2) | (212) 555-0144 | 24 hours |
| CF-01-2 | Tidewater Metro Networks (TMN) | TMN-ELAN-4471 / 4471-02 | E-LAN port | 1 Gb/s | Varick Street | col-rt1 Gi0/0/0 | 10.255.10.2 | Stays up | NT-8842, MMR-1 | TMN duct to node VS1, Varick St. Cable VK-096, fibers 3 and 4 | None recorded | (212) 555-0144 | 24 hours |
| CF-01-3 | Tidewater Metro Networks (TMN) | TMN-ELAN-4471 / 4471-03 | E-LAN port | 500 Mb/s | Erie Basin | ebn-cr1 Te1/1/1 | 10.255.10.3 | Stays up | NT-8850, Building 2 | Pole line, Beard St, to node RH1, Van Brunt St. Cable RH-048, fibers 21 and 22 | None recorded | (212) 555-0144 | 24 hours |
| CF-01-4 | Tidewater Metro Networks (TMN) | TMN-ELAN-4471 / 4471-04 | E-LAN port | 100 Mb/s | Pier 11 | p11-rt1 Gi0/0/0 | 10.255.10.11 | Stays up | NT-8851 | TMN duct to node BS2, Broad St. Cable PE-024, fibers 5 and 6 | CF-01-1 (node BS2) | (212) 555-0144 | 24 hours |
| CF-01-5 | Tidewater Metro Networks (TMN) | TMN-ELAN-4471 / 4471-05 | E-LAN port | 100 Mb/s | East 34th St | e34-rt1 Gi0/0/0 | 10.255.10.12 | Stays up | NT-8852 | TMN duct to node MH4, Second Ave. Cable MT-072, fibers 9 and 10 | None recorded | (212) 555-0144 | 24 hours |
| CF-01-6 | Tidewater Metro Networks (TMN) | TMN-ELAN-4471 / 4471-06 | E-LAN port | 100 Mb/s | Long Island City | lic-rt1 Gi0/0/0 | 10.255.10.13 | Stays up | NT-8853 | Pole line, 54th Ave, to node LC1, Jackson Ave. Cable LC-048, fibers 1 and 2 | None recorded | (212) 555-0144 | 24 hours |
| CF-01-7 | Tidewater Metro Networks (TMN) | TMN-ELAN-4471 / 4471-07 | E-LAN port | 100 Mb/s | Bay Ridge | brg-rt1 Gi0/0/0 | 10.255.10.14 | Stays up | NT-8854 | TMN duct to node BR2, Third Ave. Cable BR-024, fibers 7 and 8 | None recorded | (212) 555-0144 | 24 hours |
| CF-02 | Cortlandt Fiber Exchange (CFX) | CFX-10GW-20887 | Wavelength, unprotected | 10 Gb/s | South St to Varick St | sst-cr2 Te1/0/1, col-cr1 Te1/0/1 | 10.255.20.5, .6 | GOES DOWN, both ends | CFX-X-2201 (South St), CFX-X-2202 (Varick St) | Riser 2; TMN cable SS-144, fibers 47 and 48, spliced at BS2 vestibule, to CFX hut, 60 Broad St; CFX-R7 to Hudson St hub; CFX-R9 to Varick St MMR-2 | CF-01-1 (cable SS-144, basement to Broad St) | (646) 555-0182 | 24 hours |
| CF-03 | Company owned; maintained by Upper Bay Radio Services | None (FCC license) | 18 GHz microwave, 2.9 km | 220 Mb/s | South St to Erie Basin | sst-cr2 Te1/0/2, ebn-cr2 Te1/1/1 | 10.255.30.1, .2 | Stays up | sst-mw1, ebn-mw1 | South St roof (roof riser 1) to Erie Basin Building 2 roof | None recorded | (718) 555-0126 | Weekdays 08:00 to 18:00. Next working day |
| CF-04 | Hudson Exchange Networks (HEN) | HEN-IP-30716 | Internet | 1 Gb/s | Varick Street | col-rt1 Gi0/0/1 | 203.0.113.18 | Stays up | Cross connect MMR-3 to cage 4-117 | Through HEN access switch to HEN router, Hudson St | LTE tunnels of CF-06 to 09 depend on it. CF-02 hub also at Hudson St (OP-18) | (212) 555-0117 | 24 hours |
| CF-05 | Battery Broadband Business | BB-B-118204 | Business internet | 500 Mb/s | South Street | sst-cr1 Te1/0/2 | 198.51.100.42 | Stays up | ONT, 11th floor comms room | John St side, MPOE-B. Battery’s own fiber to Front St; head end Maiden Lane | None recorded | (718) 555-0160 | 24 hours |
| CF-06 | Meridian Wireless Business | MW-88120-1 | LTE data | Best effort | Pier 11 | p11-rt1 Cellular0/2/0 | 192.0.2.11 | Tunnel goes down | Cellular modem in the router | Meridian LTE network | All four lines depend on Meridian, and on CF-04 | (800) 555-0139 | 06:00 to 24:00 |
| CF-07 | Meridian Wireless Business | MW-88120-2 | LTE data | Best effort | East 34th St | e34-rt1 Cellular0/2/0 | 192.0.2.12 | Tunnel goes down | Cellular modem in the router | Meridian LTE network | All four lines depend on Meridian, and on CF-04 | (800) 555-0139 | 06:00 to 24:00 |
| CF-08 | Meridian Wireless Business | MW-88120-3 | LTE data | Best effort | Long Island City | lic-rt1 Cellular0/2/0 | 192.0.2.13 | Tunnel goes down | Cellular modem in the router | Meridian LTE network | All four lines depend on Meridian, and on CF-04 | (800) 555-0139 | 06:00 to 24:00 |
| CF-09 | Meridian Wireless Business | MW-88120-4 | LTE data | Best effort | Bay Ridge | brg-rt1 Cellular0/2/0 | 192.0.2.14 | Tunnel goes down | Cellular modem in the router | Meridian LTE network | All four lines depend on Meridian, and on CF-04 | (800) 555-0139 | 06:00 to 24:00 |

**Sheet: VLANs**

| VLANs and subnets |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VLAN 99 is the unused native VLAN on every trunk. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | VLAN | Name | Subnet | Gateway address | Active gateway | Standby gateway | Active device address | Standby device address | DHCP server | Spanning-tree root (calculated) | Used for | Notes |
| SST | 10 | MGMT-SST | 10.10.10.0/24 | 10.10.10.1 | sst-cr1 | sst-cr2 | 10.10.10.2 | 10.10.10.3 | None configured | sst-cr1 | Switch and UPS management |   |
| SST | 20 | OFFICE | 10.10.20.0/23 | 10.10.20.1 | sst-cr1 | sst-cr2 | 10.10.20.2 | 10.10.20.3 | 10.10.35.11 | sst-cr1 | Desks, printers, wireless. DHCP | Address register still shows /24 |
| SST | 30 | OCC | 10.10.30.0/24 | 10.10.30.1 | sst-cr2 | sst-cr1 | 10.10.30.3 | 10.10.30.2 | 10.10.35.11 | sst-cr1 | OCC consoles, camera wall decoders, sst-pid01. DHCP | Address register also lists VLAN 60 (10.10.60.0/24) for wall decoders; it does not exist. They are on VLAN 30 |
| SST | 35 | SST-SERVERS | 10.10.35.0/24 | 10.10.35.1 | sst-cr2 | sst-cr1 | 10.10.35.3 | 10.10.35.2 | None configured | sst-cr1 | sst-fs01, sst-vh01 servers, monitoring |   |
| SST | 40 | VOICE | 10.10.40.0/24 | 10.10.40.1 | sst-cr1 | sst-cr2 | 10.10.40.2 | 10.10.40.3 | 10.10.35.11 | sst-cr1 | Phones. DHCP |   |
| SST | 70 | CONTACT-CTR | 10.10.70.0/24 | 10.10.70.1 | sst-cr1 | sst-cr2 | 10.10.70.2 | 10.10.70.3 | 10.10.35.11 | sst-as2 | Contact center, 16 positions. DHCP | Spanning-tree root is sst-as2 (OP-22) |
| COL | 210 | TICKETING | 10.20.10.0/24 | 10.20.10.1 | col-cr1 | None | 10.20.10.1 |   | None configured | col-cr1 | Ticketing servers |   |
| COL | 220 | OPS-APPS | 10.20.20.0/24 | 10.20.20.1 | col-cr1 | None | 10.20.20.1 |   | None configured | col-cr1 | ops-avl01, ops-fuel01, ops-dc02 |   |
| COL | 230 | MGMT-COL | 10.20.30.0/24 | 10.20.30.1 | col-cr1 | None | 10.20.30.1 |   | None configured | col-cr1 | Switch, PDU and server management |   |
| EBN | 110 | MGMT-EBN | 10.30.10.0/24 | 10.30.10.1 | ebn-cr2 | ebn-cr1 | 10.30.10.3 | 10.30.10.2 | None configured | ebn-cr1 | Switch and UPS management, jump PC |   |
| EBN | 120 | SHOP-CREW | 10.30.20.0/24 | 10.30.20.1 | ebn-cr2 | ebn-cr1 | 10.30.20.3 | 10.30.20.2 | 10.10.35.11 | ebn-cr1 | Shop, crew room, dock office, wireless, barge-sw. DHCP |   |
| EBN | 130 | FUEL-TELEM | 10.30.30.0/24 | 10.30.30.1 | ebn-cr2 | ebn-cr1 | 10.30.30.3 | 10.30.30.2 | None configured | ebn-cr1 | PLC gateway and tank gauges |   |
| EBN | 160 | CCTV-EBN | 10.30.60.0/24 | 10.30.60.1 | ebn-cr2 | ebn-cr1 | 10.30.60.3 | 10.30.60.2 | None configured | ebn-cr1 | Nine cameras and NVR-EBN-1 |   |
| P11 | 10 | MGMT | 10.41.10.0/24 | 10.41.10.1 | p11-rt1 | None | 10.41.10.1 |   | None configured | p11-as1 | Switch management |   |
| P11 | 20 | TVM | 10.41.20.0/24 | 10.41.20.1 | p11-rt1 | None | 10.41.20.1 |   | 10.10.35.11 | p11-as1 | Ticket machines. DHCP |   |
| P11 | 30 | PIDS | 10.41.30.0/24 | 10.41.30.1 | p11-rt1 | None | 10.41.30.1 |   | 10.10.35.11 | p11-as1 | Passenger displays. DHCP |   |
| P11 | 40 | CCTV | 10.41.40.0/24 | 10.41.40.1 | p11-rt1 | None | 10.41.40.1 |   | None configured | p11-as1 | Cameras |   |
| E34 | 10 | MGMT | 10.42.10.0/24 | 10.42.10.1 | e34-rt1 | None | 10.42.10.1 |   | None configured | e34-as1 | Switch management |   |
| E34 | 20 | TVM | 10.42.20.0/24 | 10.42.20.1 | e34-rt1 | None | 10.42.20.1 |   | 10.10.35.11 | e34-as1 | Ticket machines. DHCP |   |
| E34 | 30 | PIDS | 10.42.30.0/24 | 10.42.30.1 | e34-rt1 | None | 10.42.30.1 |   | 10.10.35.11 | e34-as1 | Passenger displays. DHCP |   |
| E34 | 40 | CCTV | 10.42.40.0/24 | 10.42.40.1 | e34-rt1 | None | 10.42.40.1 |   | None configured | e34-as1 | Cameras |   |
| E34 | 50 | GUEST-WIFI | 10.42.50.0/24 | 10.42.50.1 | e34-rt1 | None | 10.42.50.1 |   | Not found | e34-as1 | Waiting-room guest Wi-Fi. No DHCP source found | Not in the address register. No access list (OP-08) |
| LIC | 10 | MGMT | 10.43.10.0/24 | 10.43.10.1 | lic-rt1 | None | 10.43.10.1 |   | None configured | lic-as1 | Switch management |   |
| LIC | 20 | TVM | 10.43.20.0/24 | 10.43.20.1 | lic-rt1 | None | 10.43.20.1 |   | 10.10.35.11 | lic-as1 | Ticket machines. DHCP |   |
| LIC | 30 | PIDS | 10.43.30.0/24 | 10.43.30.1 | lic-rt1 | None | 10.43.30.1 |   | 10.10.35.11 | lic-as1 | Passenger displays. DHCP |   |
| LIC | 40 | CCTV | 10.43.40.0/24 | 10.43.40.1 | lic-rt1 | None | 10.43.40.1 |   | None configured | lic-as1 | Cameras |   |
| BRG | 10 | MGMT | 10.44.10.0/24 | 10.44.10.1 | brg-rt1 | None | 10.44.10.1 |   | None configured | brg-as1 | Switch management |   |
| BRG | 20 | TVM | 10.44.20.0/24 | 10.44.20.1 | brg-rt1 | None | 10.44.20.1 |   | 10.10.35.11 | brg-as1 | Ticket machines. DHCP |   |
| BRG | 30 | PIDS | 10.44.30.0/24 | 10.44.30.1 | brg-rt1 | None | 10.44.30.1 |   | 10.10.35.11 | brg-as1 | Passenger displays. DHCP |   |
| BRG | 40 | CCTV | 10.44.40.0/24 | 10.44.40.1 | brg-rt1 | None | 10.44.40.1 |   | None configured | brg-as1 | Cameras |   |

**Sheet: Addresses**

| Transit networks and device addresses |   |   |   |
|---|---|---|---|
| Kind | Address | Name or use | Detail |
| Transit or public network | 10.255.10.0/28 | TMN E-LAN (CF-01) | sst-cr1 .1, col-rt1 .2, ebn-cr1 .3, p11-rt1 .11, e34-rt1 .12, lic-rt1 .13, brg-rt1 .14 |
| Transit or public network | 10.255.20.0/30 | South Street core link | sst-cr1 .1, sst-cr2 .2 |
| Transit or public network | 10.255.20.4/30 | Wavelength (CF-02) | sst-cr2 .5, col-cr1 .6 |
| Transit or public network | 10.255.20.8/30 | Varick Street core link | col-cr1 .9, col-rt1 .10 |
| Transit or public network | 10.255.30.0/30 | Microwave (CF-03) | sst-cr2 .1, ebn-cr2 .2 |
| Transit or public network | 10.255.30.4/30 | Erie Basin core link | ebn-cr1 .5, ebn-cr2 .6 |
| Transit or public network | 10.255.40.0/30 | LTE tunnel, Pier 11 (CF-06) | col-rt1 Tunnel101 .1, p11-rt1 .2 |
| Transit or public network | 10.255.40.4/30 | LTE tunnel, East 34th St (CF-07) | col-rt1 Tunnel102 .5, e34-rt1 .6 |
| Transit or public network | 10.255.40.8/30 | LTE tunnel, Long Island City (CF-08) | col-rt1 Tunnel103 .9, lic-rt1 .10 |
| Transit or public network | 10.255.40.12/30 | LTE tunnel, Bay Ridge (CF-09) | col-rt1 Tunnel104 .13, brg-rt1 .14 |
| Transit or public network | 203.0.113.16/29 | Hudson internet (CF-04) | Hudson gateway .17, col-rt1 .18 |
| Transit or public network | 198.51.100.40/29 | Battery internet (CF-05) | Battery gateway .41, sst-cr1 .42 |
| Device, management | 10.255.0.1 | sst-cr1 | Loopback, router ID |
| Device, management | 10.255.0.2 | sst-cr2 | Loopback, router ID |
| Device, management | 10.10.10.11 | sst-as1 | Management VLAN |
| Device, management | 10.10.10.12 | sst-as2 | Management VLAN |
| Device, management | 10.255.0.21 | col-rt1 | Loopback, router ID |
| Device, management | 10.255.0.22 | col-cr1 | Loopback, router ID |
| Device, management | 10.20.30.11 | col-as1 | Management VLAN |
| Device, management | 10.255.0.31 | ebn-cr1 | Loopback, router ID |
| Device, management | 10.255.0.32 | ebn-cr2 | Loopback, router ID |
| Device, management | 10.30.10.11 | ebn-as1 | Management VLAN |
| Device, management | 10.30.10.12 | ebn-as2 | Management VLAN |
| Device, management | 10.255.0.41 | p11-rt1 | Loopback, router ID |
| Device, management | 10.41.10.11 | p11-as1 | Management VLAN |
| Device, management | 10.255.0.42 | e34-rt1 | Loopback, router ID |
| Device, management | 10.42.10.11 | e34-as1 | Management VLAN |
| Device, management | 10.255.0.43 | lic-rt1 | Loopback, router ID |
| Device, management | 10.43.10.11 | lic-as1 | Management VLAN |
| Device, management | 10.255.0.44 | brg-rt1 | Loopback, router ID |
| Device, management | 10.44.10.11 | brg-as1 | Management VLAN |
| LTE line | 192.0.2.11 | p11-rt1 | CF-06, fixed address |
| LTE line | 192.0.2.12 | e34-rt1 | CF-07, fixed address |
| LTE line | 192.0.2.13 | lic-rt1 | CF-08, fixed address |
| LTE line | 192.0.2.14 | brg-rt1 | CF-09, fixed address |
| Shared server | 10.10.35.11 | South Street | DHCP, name and time server |
| Shared server | 10.20.20.11 | ops-dc02, Varick Street | Name and time server |
| Shared server | 10.10.35.15 | South Street | Login server (TACACS+) |
| Shared server | 10.10.35.21 | South Street | Monitoring and logs |
| Login allowed from | 10.10.10.0/24 | South Street VLAN 10 | Access list on every device |
| Login allowed from | 10.10.35.0/27 | South Street VLAN 35, .0 to .31 | Access list on every device |

**Sheet: Service routes**

| Service routes in normal running |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Calculated (OP-12). Each terminal uses its own port: CF-01-4 Pier 11, CF-01-5 East 34th St, CF-01-6 Long Island City, CF-01-7 Bay Ridge. |   |   |   |   |   |   |   |   |
| Ref | Service | Owner | Hours | Direction | Route | Circuits used | Notes | If the service is lost |
| SV-01 | Vessel dispatch and tracking | Martha Banks | 24 x 7 | OCC to server | OCC consoles → sst-cr2 → CF-02 → col-cr1 → ops-avl01 | CF-02 |   | OCC falls back to VHF and paper plot |
| SV-01 | Vessel dispatch and tracking | Martha Banks | 24 x 7 | Server to OCC | ops-avl01 → col-cr1 → CF-02 → sst-cr2 → OCC consoles | CF-02 |   | OCC falls back to VHF and paper plot |
| SV-02 | Yard and fuel dock camera wall | Martha Banks | 24 x 7 | Pictures, EBN to SST | NVR-EBN-1 → ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-1 → sst-cr1 → wall decoders | CF-01-3, CF-01-1 | About 90 Mb/s, on the E-LAN | No remote sight of yard overnight |
| SV-02 | Yard and fuel dock camera wall | Martha Banks | 24 x 7 | Camera control, SST to EBN | Wall decoders → sst-cr2 → CF-03 → ebn-cr2 → NVR-EBN-1 | CF-03 | On the microwave | No remote sight of yard overnight |
| SV-03 | Work packs and drawings sync | Martha Banks | Nightly 22:00 to 02:00, ad hoc by day | Files, SST to EBN | sst-fs01 → sst-cr2 → CF-03 → ebn-cr2 → shop PCs | CF-03 | About 40 GB a night, on the microwave | Shop works from previous issue |
| SV-03 | Work packs and drawings sync | Martha Banks | Nightly 22:00 to 02:00, ad hoc by day | Acknowledgments, EBN to SST | Shop PCs → ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-1 → sst-cr1 → sst-fs01 | CF-01-3, CF-01-1 | On the E-LAN. The copy stops if either direction stops | Shop works from previous issue |
| SV-04 | Ticket sales | Christina Harris | 05:00 to 01:00 | Terminal to server | Ticket machines → terminal router → CF-01-4 to 7 → E-LAN → CF-01-2 → col-rt1 → col-cr1 → tkt-app01, 02 | CF-01-4 to 7, CF-01-2 | Does not pass through South Street | Machines stop selling |
| SV-04 | Ticket sales | Christina Harris | 05:00 to 01:00 | Server to terminal | tkt-app01, 02 → col-cr1 → col-rt1 → CF-01-2 → E-LAN → CF-01-4 to 7 → terminal router → ticket machines | CF-01-2, CF-01-4 to 7 |   | Machines stop selling |
| SV-05 | Card authorization | Christina Harris | 05:00 to 01:00 | Terminal to internet | Ticket machines → terminal router → CF-01-4 to 7 → E-LAN → CF-01-2 → col-rt1 → CF-04 → payment gateway | CF-01-4 to 7, CF-01-2, CF-04 | Leaves as 203.0.113.18 | Cash fares only, sold on board |
| SV-05 | Card authorization | Christina Harris | 05:00 to 01:00 | Internet to terminal | Payment gateway → CF-04 → col-rt1 → CF-01-2 → E-LAN → CF-01-4 to 7 → terminal router → ticket machines | CF-04, CF-01-2, CF-01-4 to 7 |   | Cash fares only, sold on board |
| SV-06 | Passenger information displays | Martha Banks | 05:00 to 01:00 | SST to terminal | sst-pid01 → sst-cr2 → sst-cr1 → CF-01-1 → E-LAN → CF-01-4 to 7 → terminal router → displays | CF-01-1, CF-01-4 to 7 | Does not pass through Varick Street | Displays freeze on last message |
| SV-06 | Passenger information displays | Martha Banks | 05:00 to 01:00 | Terminal to SST | Displays → terminal router → CF-01-4 to 7 → E-LAN → CF-01-1 → sst-cr1 → sst-pid01 | CF-01-4 to 7, CF-01-1 |   | Displays freeze on last message |
| SV-07 | Office internet | Sharon Scott | 07:00 to 19:00 | SST to internet | Desks → sst-cr1 → CF-05 → internet | CF-05 | Leaves as 198.51.100.42 | Email and hosted office software unavailable |
| SV-07 | Office internet | Sharon Scott | 07:00 to 19:00 | Internet to SST | Internet → CF-05 → sst-cr1 → desks | CF-05 |   | Email and hosted office software unavailable |
| SV-08 | OCC weather, tide and AIS feeds | Martha Banks | 24 x 7 | SST to internet | OCC consoles → sst-cr2 → CF-02 → col-cr1 → col-rt1 → CF-04 → internet | CF-02, CF-04 | Leaves from Varick Street as 203.0.113.18, not through Battery | OCC uses VHF weather |
| SV-08 | OCC weather, tide and AIS feeds | Martha Banks | 24 x 7 | Internet to SST | Internet → CF-04 → col-rt1 → col-cr1 → CF-02 → sst-cr2 → OCC consoles | CF-04, CF-02 |   | OCC uses VHF weather |
| SV-09 | Fuel dock telemetry | Monique Bishop | 24 x 7 | EBN to server | PLC gateway, gauges → ebn-as2 → ebn-cr1 (switched) → ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-2 → col-rt1 → col-cr1 → ops-fuel01 | CF-01-3, CF-01-2 | Crosses to ebn-cr2, its gateway, and back | Manual dips every 2 hours |
| SV-09 | Fuel dock telemetry | Monique Bishop | 24 x 7 | Server to EBN | ops-fuel01 → col-cr1 → col-rt1 → CF-01-2 → E-LAN → CF-01-3 → ebn-cr1 → PLC gateway, gauges | CF-01-2, CF-01-3 |   | Manual dips every 2 hours |
| SV-10 | Crew scheduling and crew-room internet | Monique Bishop | 24 x 7 | EBN to internet | Crew room, shop → ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-2 → col-rt1 → CF-04 → internet | CF-01-3, CF-01-2, CF-04 | Leaves as 203.0.113.18 | Crews call in to OCC |
| SV-10 | Crew scheduling and crew-room internet | Monique Bishop | 24 x 7 | Internet to EBN | Internet → CF-04 → col-rt1 → CF-01-2 → E-LAN → CF-01-3 → ebn-cr1 → crew room, shop | CF-04, CF-01-2, CF-01-3 |   | Crews call in to OCC |
| SV-11 | Contact center ticket lookup | Christina Harris | 06:00 to 22:00 | Agents to server | Agent positions → sst-cr1 → sst-cr2 → CF-02 → col-cr1 → tkt-app01, 02 | CF-02 |   | Agents cannot see or refund tickets |
| SV-11 | Contact center ticket lookup | Christina Harris | 06:00 to 22:00 | Server to agents | tkt-app01, 02 → col-cr1 → CF-02 → sst-cr2 → agent positions | CF-02 | Positions 1 to 8 are reached through sst-as2 and sst-cr1 (section 7.1) | Agents cannot see or refund tickets |

**Sheet: Effect summary**

| Effect of each loss: summary |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| – not affected; secs = a few seconds; 30 s, 40 s = about that long; pause = may stop for a few seconds; LOST = until repaired. P11, E34, LIC, BRG = that terminal only. |   |   |   |   |   |   |   |   |   |   |   |   |
| Lost | Circuit or fault | SV-01 Vessel dispatch and tracking | SV-02 Yard and fuel dock camera wall | SV-03 Work packs and drawings sync | SV-04 Ticket sales | SV-05 Card authorization | SV-06 Passenger information displays | SV-07 Office internet | SV-08 OCC weather, tide and AIS feeds | SV-09 Fuel dock telemetry | SV-10 Crew scheduling and crew-room internet | SV-11 Contact center ticket lookup |
| CF-01-1 | E-LAN port, South Street | – | 40 s | 40 s | – | – | 40 s | – | – | – | – | – |
| CF-01-2 | E-LAN port, Varick Street | – | pause | pause | 40 s | LOST | pause | – | – | 40 s | LOST | – |
| CF-01-3 | E-LAN port, Erie Basin | – | 40 s | 40 s | – | – | – | – | – | 40 s | 40 s | – |
| CF-01-4 | E-LAN port, Pier 11 | – | – | – | P11 40 s | P11 40 s | P11 40 s | – | – | – | – | – |
| CF-01-5 | E-LAN port, East 34th St | – | – | – | E34 40 s | E34 40 s | E34 40 s | – | – | – | – | – |
| CF-01-6 | E-LAN port, Long Island City | – | – | – | LIC LOST | LIC LOST | LIC LOST | – | – | – | – | – |
| CF-01-7 | E-LAN port, Bay Ridge | – | – | – | BRG 40 s | BRG 40 s | BRG 40 s | – | – | – | – | – |
| CF-01 | E-LAN as a whole, all 7 ports | – | 40 s | 40 s | LIC LOST<br>others 40 s | LIC LOST<br>others 40 s | LIC LOST<br>others 40 s | – | – | 40 s | 40 s | – |
| CF-02 | Cortlandt wavelength | secs | secs | secs | – | – | secs | – | secs | – | – | secs |
| CF-03 | Microwave | – | 40 s | 40 s | – | – | – | – | – | – | – | – |
| CF-04 | Hudson internet | – | – | – | – | LOST | – | – | 30 s | – | LOST | – |
| CF-05 | Battery internet | – | – | – | – | – | – | LOST | – | – | – | – |
| CF-06 | LTE, Pier 11 | – | – | – | – | – | – | – | – | – | – | – |
| CF-07 | LTE, East 34th St | – | – | – | – | – | – | – | – | – | – | – |
| CF-08 | LTE, Long Island City | – | – | – | – | – | – | – | – | – | – | – |
| CF-09 | LTE, Bay Ridge | – | – | – | – | – | – | – | – | – | – | – |
| Cable SS-144 | Cut between 88 South St and Broad St: CF-01-1 and CF-02 | LOST | 40 s | 40 s | – | – | LOST | – | secs | – | – | LOST |
| TMN node BS2 | Equipment failure: CF-01-1 and CF-01-4 | – | 40 s | 40 s | P11 40 s | P11 40 s | 40 s | – | – | – | – | – |
| BS2 premises | Building lost: CF-01-1, CF-01-4 and CF-02 | LOST | 40 s | 40 s | P11 40 s | P11 40 s | LOST | – | secs | – | – | LOST |
| Meridian | LTE network outage: CF-06 to CF-09 | – | – | – | – | – | – | – | – | – | – | – |

**Sheet: Effect of loss**

| Effect of each loss: every circuit and service |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| “From” and “to” are as in the service register. CF-01-x is the terminal’s own port. Filter on Lost or Service. |   |   |   |   |   |   |   |   |   |   |   |
| Lost | Circuit or fault | Carrier circuit ID | Service | Service name | Where | Service hours | Interruption | Route meanwhile, from → to | Route meanwhile, to → from | Remarks | Users fall back to |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-01 | Vessel dispatch and tracking |   | 24 x 7 | Not affected | sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-02 | Yard and fuel dock camera wall |   | 24 x 7 | About 40 seconds | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-2 → col-rt1 → col-cr1 → CF-02 → sst-cr2 | sst-cr2 → CF-03 → ebn-cr2 | Pictures: E-LAN to Varick Street, then wavelength CF-02 to South Street. Camera control stays on the microwave. |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-03 | Work packs and drawings sync |   | Nightly 22:00 to 02:00, ad hoc by day | About 40 seconds | sst-cr2 → CF-03 → ebn-cr2 | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-2 → col-rt1 → col-cr1 → CF-02 → sst-cr2 | Files stay on the microwave; the return direction moves to E-LAN, Varick Street and CF-02. The copy stalls meanwhile. |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-04 | Ticket sales | All four terminals | 05:00 to 01:00 | Not affected | terminal router → CF-01-x → E-LAN → CF-01-2 → col-rt1 → col-cr1 | col-cr1 → col-rt1 → CF-01-2 → E-LAN → CF-01-x → terminal router |   |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-05 | Card authorization | All four terminals | 05:00 to 01:00 | Not affected | terminal router → CF-01-x → E-LAN → CF-01-2 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → CF-01-2 → E-LAN → CF-01-x → terminal router |   |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-06 | Passenger information displays | All four terminals | 05:00 to 01:00 | About 40 seconds | sst-cr2 → CF-02 → col-cr1 → col-rt1 → CF-01-2 → E-LAN → CF-01-x → terminal router | terminal router → CF-01-x → E-LAN → CF-01-2 → col-rt1 → col-cr1 → CF-02 → sst-cr2 | Wavelength CF-02 to Varick Street, then CF-01-2 and the E-LAN. |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-07 | Office internet |   | 07:00 to 19:00 | Not affected | sst-cr1 → CF-05 → internet | internet → CF-05 → sst-cr1 |   |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-08 | OCC weather, tide and AIS feeds |   | 24 x 7 | Not affected | sst-cr2 → CF-02 → col-cr1 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-09 | Fuel dock telemetry |   | 24 x 7 | Not affected | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-2 → col-rt1 → col-cr1 | col-cr1 → col-rt1 → CF-01-2 → E-LAN → CF-01-3 → ebn-cr1 |   |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-10 | Crew scheduling and crew-room internet |   | 24 x 7 | Not affected | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-2 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → CF-01-2 → E-LAN → CF-01-3 → ebn-cr1 |   |   |
| CF-01-1 | E-LAN port, South Street | TMN-ELAN-4471 / 4471-01 | SV-11 | Contact center ticket lookup |   | 06:00 to 22:00 | Not affected | sst-cr1 → sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-01 | Vessel dispatch and tracking |   | 24 x 7 | Not affected | sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-02 | Yard and fuel dock camera wall |   | 24 x 7 | Brief pause possible | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-1 → sst-cr1 | sst-cr2 → CF-03 → ebn-cr2 | Route unchanged. May pause for a few seconds about 40 seconds after the fault, when sst-cr1 takes over as E-LAN designated router. |   |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-03 | Work packs and drawings sync |   | Nightly 22:00 to 02:00, ad hoc by day | Brief pause possible | sst-cr2 → CF-03 → ebn-cr2 | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-1 → sst-cr1 | As SV-02. |   |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-04 | Ticket sales | All four terminals | 05:00 to 01:00 | About 40 seconds | terminal router → CF-01-x → E-LAN → CF-01-1 → sst-cr1 → sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 → sst-cr1 → CF-01-1 → E-LAN → CF-01-x → terminal router | E-LAN to South Street (CF-01-1), then wavelength CF-02 to Varick Street. All four terminals. |   |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-05 | Card authorization | All four terminals | 05:00 to 01:00 | Lost until repaired | None. Sent to Battery without translation, and discarded | None | NOTHING. sst-cr1 sends this traffic to Battery without translating its address, and Battery discards it. LTE is up but is not used. All four terminals. | Cash fares only, sold on board |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-06 | Passenger information displays | All four terminals | 05:00 to 01:00 | Brief pause possible | sst-cr2 → sst-cr1 → CF-01-1 → E-LAN → CF-01-x → terminal router | terminal router → CF-01-x → E-LAN → CF-01-1 → sst-cr1 | As SV-02. |   |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-07 | Office internet |   | 07:00 to 19:00 | Not affected | sst-cr1 → CF-05 → internet | internet → CF-05 → sst-cr1 |   |   |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-08 | OCC weather, tide and AIS feeds |   | 24 x 7 | Not affected | sst-cr2 → CF-02 → col-cr1 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-09 | Fuel dock telemetry |   | 24 x 7 | About 40 seconds | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-1 → sst-cr1 → sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 → CF-03 → ebn-cr2 | Out: E-LAN to South Street, then CF-02. Back: CF-02, then the microwave. |   |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-10 | Crew scheduling and crew-room internet |   | 24 x 7 | Lost until repaired | None. Sent to Battery without translation, and discarded | None | NOTHING. Same cause as SV-05. | Crews call in to OCC |
| CF-01-2 | E-LAN port, Varick Street | TMN-ELAN-4471 / 4471-02 | SV-11 | Contact center ticket lookup |   | 06:00 to 22:00 | Not affected | sst-cr1 → sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-01 | Vessel dispatch and tracking |   | 24 x 7 | Not affected | sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-02 | Yard and fuel dock camera wall |   | 24 x 7 | About 40 seconds | ebn-cr2 → CF-03 → sst-cr2 | sst-cr2 → CF-03 → ebn-cr2 | Microwave in both directions. |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-03 | Work packs and drawings sync |   | Nightly 22:00 to 02:00, ad hoc by day | About 40 seconds | sst-cr2 → CF-03 → ebn-cr2 | ebn-cr2 → CF-03 → sst-cr2 | Microwave in both directions. Files were already there; the copy stalls until the return direction moves. |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-04 | Ticket sales | All four terminals | 05:00 to 01:00 | Not affected | terminal router → CF-01-x → E-LAN → CF-01-2 → col-rt1 → col-cr1 | col-cr1 → col-rt1 → CF-01-2 → E-LAN → CF-01-x → terminal router |   |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-05 | Card authorization | All four terminals | 05:00 to 01:00 | Not affected | terminal router → CF-01-x → E-LAN → CF-01-2 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → CF-01-2 → E-LAN → CF-01-x → terminal router |   |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-06 | Passenger information displays | All four terminals | 05:00 to 01:00 | Not affected | sst-cr2 → sst-cr1 → CF-01-1 → E-LAN → CF-01-x → terminal router | terminal router → CF-01-x → E-LAN → CF-01-1 → sst-cr1 |   |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-07 | Office internet |   | 07:00 to 19:00 | Not affected | sst-cr1 → CF-05 → internet | internet → CF-05 → sst-cr1 |   |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-08 | OCC weather, tide and AIS feeds |   | 24 x 7 | Not affected | sst-cr2 → CF-02 → col-cr1 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-09 | Fuel dock telemetry |   | 24 x 7 | About 40 seconds | ebn-cr2 → CF-03 → sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 → CF-03 → ebn-cr2 | Microwave to South Street, then CF-02 to Varick Street. |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-10 | Crew scheduling and crew-room internet |   | 24 x 7 | About 40 seconds | ebn-cr2 → CF-03 → sst-cr2 → CF-02 → col-cr1 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → col-cr1 → CF-02 → sst-cr2 → CF-03 → ebn-cr2 | Microwave to South Street, CF-02, then Hudson (CF-04). |   |
| CF-01-3 | E-LAN port, Erie Basin | TMN-ELAN-4471 / 4471-03 | SV-11 | Contact center ticket lookup |   | 06:00 to 22:00 | Not affected | sst-cr1 → sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-01 | Vessel dispatch and tracking |   | 24 x 7 | Not affected | sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-02 | Yard and fuel dock camera wall |   | 24 x 7 | Not affected | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-1 → sst-cr1 | sst-cr2 → CF-03 → ebn-cr2 |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-03 | Work packs and drawings sync |   | Nightly 22:00 to 02:00, ad hoc by day | Not affected | sst-cr2 → CF-03 → ebn-cr2 | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-1 → sst-cr1 |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-04 | Ticket sales | Pier 11 | 05:00 to 01:00 | About 40 seconds | p11-rt1 → CF-06 (LTE) → internet → CF-04 → col-rt1 → col-cr1 | col-cr1 → col-rt1 → CF-04 → internet → CF-06 (LTE) → p11-rt1 | LTE to Varick Street. At that terminal only. |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-04 | Ticket sales | East 34th St, Long Island City, Bay Ridge | 05:00 to 01:00 | Not affected | terminal router → CF-01-x → E-LAN → CF-01-2 → col-rt1 → col-cr1 | col-cr1 → col-rt1 → CF-01-2 → E-LAN → CF-01-x → terminal router |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-05 | Card authorization | Pier 11 | 05:00 to 01:00 | About 40 seconds | p11-rt1 → CF-06 (LTE) → internet → CF-04 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → CF-04 → internet → CF-06 (LTE) → p11-rt1 | LTE to Varick Street, then Hudson (CF-04). At that terminal only. |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-05 | Card authorization | East 34th St, Long Island City, Bay Ridge | 05:00 to 01:00 | Not affected | terminal router → CF-01-x → E-LAN → CF-01-2 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → CF-01-2 → E-LAN → CF-01-x → terminal router |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-06 | Passenger information displays | Pier 11 | 05:00 to 01:00 | About 40 seconds | sst-cr2 → CF-02 → col-cr1 → col-rt1 → CF-04 → internet → CF-06 (LTE) → p11-rt1 | p11-rt1 → CF-06 (LTE) → internet → CF-04 → col-rt1 → col-cr1 → CF-02 → sst-cr2 | CF-02 to Varick Street, then LTE. At that terminal only. |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-06 | Passenger information displays | East 34th St, Long Island City, Bay Ridge | 05:00 to 01:00 | Not affected | sst-cr2 → sst-cr1 → CF-01-1 → E-LAN → CF-01-x → terminal router | terminal router → CF-01-x → E-LAN → CF-01-1 → sst-cr1 |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-07 | Office internet |   | 07:00 to 19:00 | Not affected | sst-cr1 → CF-05 → internet | internet → CF-05 → sst-cr1 |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-08 | OCC weather, tide and AIS feeds |   | 24 x 7 | Not affected | sst-cr2 → CF-02 → col-cr1 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-09 | Fuel dock telemetry |   | 24 x 7 | Not affected | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-2 → col-rt1 → col-cr1 | col-cr1 → col-rt1 → CF-01-2 → E-LAN → CF-01-3 → ebn-cr1 |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-10 | Crew scheduling and crew-room internet |   | 24 x 7 | Not affected | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-2 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → CF-01-2 → E-LAN → CF-01-3 → ebn-cr1 |   |   |
| CF-01-4 | E-LAN port, Pier 11 | TMN-ELAN-4471 / 4471-04 | SV-11 | Contact center ticket lookup |   | 06:00 to 22:00 | Not affected | sst-cr1 → sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-01 | Vessel dispatch and tracking |   | 24 x 7 | Not affected | sst-cr2 → CF-02 → col-cr1 | col-cr1 → CF-02 → sst-cr2 |   |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-02 | Yard and fuel dock camera wall |   | 24 x 7 | Not affected | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-1 → sst-cr1 | sst-cr2 → CF-03 → ebn-cr2 |   |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-03 | Work packs and drawings sync |   | Nightly 22:00 to 02:00, ad hoc by day | Not affected | sst-cr2 → CF-03 → ebn-cr2 | ebn-cr2 → ebn-cr1 → CF-01-3 → E-LAN → CF-01-1 → sst-cr1 |   |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-04 | Ticket sales | East 34th St | 05:00 to 01:00 | About 40 seconds | e34-rt1 → CF-07 (LTE) → internet → CF-04 → col-rt1 → col-cr1 | col-cr1 → col-rt1 → CF-04 → internet → CF-07 (LTE) → e34-rt1 | LTE to Varick Street. At that terminal only. |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-04 | Ticket sales | Pier 11, Long Island City, Bay Ridge | 05:00 to 01:00 | Not affected | terminal router → CF-01-x → E-LAN → CF-01-2 → col-rt1 → col-cr1 | col-cr1 → col-rt1 → CF-01-2 → E-LAN → CF-01-x → terminal router |   |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-05 | Card authorization | East 34th St | 05:00 to 01:00 | About 40 seconds | e34-rt1 → CF-07 (LTE) → internet → CF-04 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → CF-04 → internet → CF-07 (LTE) → e34-rt1 | LTE to Varick Street, then Hudson (CF-04). At that terminal only. |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-05 | Card authorization | Pier 11, Long Island City, Bay Ridge | 05:00 to 01:00 | Not affected | terminal router → CF-01-x → E-LAN → CF-01-2 → col-rt1 → CF-04 → internet | internet → CF-04 → col-rt1 → CF-01-2 → E-LAN → CF-01-x → terminal router |   |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-06 | Passenger information displays | East 34th St | 05:00 to 01:00 | About 40 seconds | sst-cr2 → CF-02 → col-cr1 → col-rt1 → CF-04 → internet → CF-07 (LTE) → e34-rt1 | e34-rt1 → CF-07 (LTE) → internet → CF-04 → col-rt1 → col-cr1 → CF-02 → sst-cr2 | CF-02 to Varick Street, then LTE. At that terminal only. |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-06 | Passenger information displays | Pier 11, Long Island City, Bay Ridge | 05:00 to 01:00 | Not affected | sst-cr2 → sst-cr1 → CF-01-1 → E-LAN → CF-01-x → terminal router | terminal router → CF-01-x → E-LAN → CF-01-1 → sst-cr1 |   |   |
| CF-01-5 | E-LAN port, East 34th St | TMN-ELAN-4471 / 4471-05 | SV-07 | Office internet |   | 07:00 to 19:00 | Not affected | sst-cr1 → CF-05 → internet | internet → CF-05 → sst-cr1 |   |   |

… (183 more rows in the original file)

**Sheet: Open points**

| Open points and decisions |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Owners are proposed. Nothing is to be changed on the network before September 8. |   |   |   |   |   |   |   |
| No. | Kind | Point | What the papers show | Decision or fact needed | Proposed owner | Date closed | Outcome |
| OP-01 | Decision | Reporting faults at night | The circuit file says faults are reported by the Technology Department only. The papers name no out-of-hours contact for the company. | Who may open a ticket with each carrier at night, and whom Corlears should call. Section 1.4 has a space for it. | Sharon Scott, with Emma Soto |   |   |
| OP-02 | Decision | Long Island City has no working backup | The two ends of its LTE tunnel are set to different OSPF network types. The neighbor forms, but no route is installed. The February 2025 test recorded a pass from the neighbor state alone; the E-LAN was left in place (CHG-25-011). | Whether to accept this from September 8, and when it may be corrected and tested. | Sharon Scott; Brandon Kim for the work |   |   |
| OP-03 | Decision | Card authorization and crew internet have no fall-back | When CF-04 or CF-01-2 is lost, sst-cr1 receives this traffic but translates only 10.10.0.0/16, and Battery accepts only its own addresses. The November 2025 test was run with the landings closed, and its note speaks only of the route moving (CHG-25-056). | Whether the risk is accepted for now, and by whom. | Sharon Scott, with Christina Harris and Monique Bishop |   |   |
| OP-04 | Decision | Office internet has no fall-back | CHG-26-014 (April 22, 2026) is closed as having added tracking to the Battery default route. The running configuration of sst-cr1 has none. sst-cr1 also restarted at about that date, and the log does not mention it. | Whether CHG-26-014 is to be reopened, and how the entry came to be closed. | Sharon Scott; Brandon Kim to investigate |   |   |
| OP-05 | Decision | The wavelength is not separate from the E-LAN at South Street | CF-02 was ordered as “diverse from incumbent”. Its layout record (February 2023) puts it in TMN cable SS-144, the same cable as CF-01-1. CFX leaves the check to the customer. | Whether to raise this with CFX, and to confirm the present route with both carriers. | Sharon Scott; Brandon Kim to obtain the routes |   |   |
| OP-06 | Decision | Erie Basin gateways | They were to go back to ebn-cr1 “at a later window” (CHG-25-041, closed). This record describes them on ebn-cr2, where they are. If they were moved back as the network now stands, a cut of cable SS-144 would also stop SV-02 and SV-03. | Whether the move is withdrawn or still intended. If it is made, sections 9 to 12 must be revised. | Sharon Scott; Brandon Kim |   |   |
| OP-07 | Decision | Repair cover for the microwave | It carries live traffic every night. Upper Bay Radio works weekdays only, next working day. | Whether that cover is acceptable. | Sharon Scott, with Martha Banks |   |   |
| OP-08 | Decision | Guest Wi-Fi at East 34th Street | VLAN 50 (CHG-26-021) is not in the address register or the service register. No access list separates it from company networks. No source of guest addresses (DHCP) was found. | Whether guests are to be kept apart from company networks, and whether the service is to be registered. | Sharon Scott; Brandon Kim for the facts |   |   |
| OP-09 | Decision | Contractor switch at Erie Basin | barge-sw is still connected to ebn-as1 Gi1/0/24 on VLAN 120. It was to be removed by June 30 (CHG-26-019). It is not in the asset register. | Remove it or extend it. | Sharon Scott, with Monique Bishop |   |   |
| OP-10 | Decision | Changes due just after September 8 | CHG-26-025 touches every device and is set for after the Labor Day freeze (September 7). | A date, notified to Corlears. | Sharon Scott; Brandon Kim |   |   |
| OP-11 | Decision | Corlears’ access and alarms | Devices accept logins only from 10.10.10.0/24 and 10.10.35.0 to .31, both at South Street, and send alarms only to 10.10.35.21, also at South Street. If South Street is cut off, alarms from other sites are not received. CF-05 raises no alarm at all. | How Corlears will connect and receive alarms, and whether it will have the read-only commands in section 1.2. | Sharon Scott, with Brandon Kim and Emma Soto |   |   |
| OP-12 | To settle | Normal running was not seen directly | The collection ran from 01:38 to 01:51 Eastern on August 12, inside TMN’s work PW-60218 (CF-01-1 out from 00:14 to 03:52). Normal routes here are calculated. No paper shows that sst-cr1 has recovered its E-LAN neighbors since. | Repeat the read-only collection on an ordinary night and compare with sections 9 and 10. Before September 8. | Brandon Kim |   |   |
| OP-13 | To settle | Takeover times are calculated | Past terminal tests pulled the cable, which is detected at once. A real carrier fault leaves the port up and takes about 40 seconds. No such fault has been timed. | Compare with alarm logs after the first real event, or with the logs of August 12. | Brandon Kim |   |   |
| OP-14 | To settle | Traffic with no entry in the service register | Desk and OCC phones (VLAN 40), terminal cameras (VLAN 40 at each terminal) and office wireless. The papers do not show where calls leave the company or where the cameras are viewed, so their loss cannot be stated. | Owners, far ends and hours. | Martha Banks (OCC phones, cameras); Sharon Scott (office phones) |   |   |
| OP-15 | To settle | Address and name servers at South Street | Ticket machines, displays and Erie Basin PCs get their addresses from 10.10.35.11. If South Street is cut off they keep working only until their leases run out. Lease times were not supplied. | Lease times, and which name server the ticket machines use. | Brandon Kim |   |   |
| OP-16 | To settle | OCC feeds change public address | When CF-02, CF-04 or cable SS-144 is lost, the feeds leave from 198.51.100.42 in place of 203.0.113.18. A supplier that admits only one address would refuse them. | Ask each feed supplier. | Martha Banks |   |   |
| OP-17 | To settle | Hudson faults beyond the gateway | The check on CF-04 tests only Hudson’s own gateway. A fault further inside Hudson could leave the gateway answering. Nothing would then move, and SV-08 would be lost as well as SV-05 and SV-10. | Ask Hudson what its gateway does in such a fault. | Brandon Kim |   |   |
| OP-18 | To settle | Hudson Street | Hudson’s router and CFX’s hub are both recorded at “Hudson St”. If they share a building, one fault there could take CF-04 and CF-02. Also not recorded: the riser used by CF-01-1 from basement to 11th floor (CF-02 uses riser 2). | Street addresses from both carriers; a look at the risers. | Brandon Kim |   |   |
| OP-19 | To settle | LTE allowance | The four lines share 20 GB, then slow to 1 Mb/s. Nothing holds back cameras or guest Wi-Fi when a terminal is on LTE. The last test predates the guest Wi-Fi. | How long a terminal can run on LTE before it slows. | Brandon Kim, with Christina Harris |   |   |
| OP-20 | To settle | South Street core trunk | Port-channel 1 has run on one of its two links since July 2025 (CHG-25-033, optic on PO 60418). | Whether the optic has arrived, and a date. | Brandon Kim |   |   |
| OP-21 | To settle | Fuel dock second uplink | Never built; the duct has collapsed (CHG-25-042, deferred). | Repair cost and whether it will be built. | Monique Bishop |   |   |
| OP-22 | To settle | VLAN 70 switching | VLAN 70 was left out of the spanning-tree priorities (CHG-25-012). By hardware address sst-as2 becomes its root, and contact center traffic between the cores crosses sst-as2. Spanning-tree state was not in the collection. | Confirm with a read-only check. | Brandon Kim |   |   |
| OP-23 | To settle | Registers that disagree with the network | Address register: VLAN 20 is /23, not /24; VLAN 50 is missing; VLAN 60 (10.10.60.0/24) does not exist. Asset register: BCF-N1049 still describes the scrapped sst-as1; no entries for the four terminal TMN units or barge-sw. | Correct both registers. | Brandon Kim |   |   |
| OP-24 | To settle | Bay Ridge switch clock | brg-as1 showed an unsynchronized clock, so its log times may be wrong. | Confirm with a read-only check. | Brandon Kim |   |   |
| OP-25 | To settle | Drawings still to be made | Rack elevations for Varick Street and the cable schedule for the Pier 11 kiosk, outstanding since 2023. | A date for each. | Brandon Kim |   |   |
