# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Failover\_Exercise\_Report\_SB-26-118.docx

[Open the file](inputs/Failover_Exercise_Report_SB-26-118.docx) · Word document, 39 KB

#### Failover exercise, 8 November 2026

Client: Raven Strait Seafoods, Inc.  
Written by: Sven Wagner, 11 November 2026  
Issued to: Svetlana Valdez, Deborah Novak, Tuan Crabtree

##### What was done

Sunday, all plants idle, B season closed. At 07:00 Commodore Way was treated as lost. The tunnels on SEA-HUB1 were shut and the company ran from Spokane until the evening, when it was moved back. Sven Wagner worked from Spokane, Svetlana Valdez from Harbor Island. The steps were done one after another in the order of the 2023 checklist, which is all we had.

##### Step log

| **Step** | **Action**                                                                                                   | **Who**   | **Start** | **End** | **Min** | **After step**  | **Remarks**                                                                                                                       |
|----------|--------------------------------------------------------------------------------------------------------------|-----------|-----------|---------|---------|-----------------|-----------------------------------------------------------------------------------------------------------------------------------|
| 1        | Alarm received. Loss confirmed by a second path (SEA-OOB1 and a call to the building).                       | S. Wagner | 07:00     | 07:15   | 15      | \-              | SEA-OOB1 answered over LTE.                                                                                                       |
| 2        | Conference call and decision to declare                                                                      | S. Valdez | 07:15     | 08:10   | 55      | 1               | C. Little was in the air. Nobody else then had authority. Rule since changed, see Ground rules in the client priorities workbook. |
| 3        | Fence Commodore Way: SEA-HUB1 tunnels 10 and 11 shut through SEA-OOB1, replicated servers at SEA powered off | S. Wagner | 08:10     | 08:20   | 10      | 2               | Must come before step 4. While SEA-HUB1 is up the sites prefer it.                                                                |
| 4        | Bring up 10.20.10.0/24 on SPO-HUB1 (Gi0/0/1.210), check the route at all four sites                          | S. Wagner | 08:20     | 08:35   | 15      | 3               | VLAN 210 was missing from the trunk on SPO-SW1 port 1/0/1. Added and saved, time includes this.                                   |
| 5        | Directory, DNS, DHCP: SPO-DC2 answering, DHCP set to partner down                                            | S. Valdez | 08:35     | 08:45   | 10      | 3               | AD roles were left alone. Seize them only if SEA-DC1 is not coming back.                                                          |
| 6        | ERP database: apply last logs, bring online                                                                  | S. Valdez | 08:45     | 10:15   | 90      | 4, 5            | Consistency check is 55 min of this.                                                                                              |
| 7        | ERP application, test order                                                                                  | S. Valdez | 10:15     | 10:50   | 35      | 6               |                                                                                                                                   |
| 8        | Production database started from replica and checked                                                         | S. Wagner | 10:50     | 11:20   | 30      | 4, 5            |                                                                                                                                   |
| 9        | Production application, test label at Bellingham                                                             | S. Wagner | 11:20     | 11:50   | 30      | 8               | Stations resent their held records without trouble.                                                                               |
| 10       | Refrigeration monitoring started, all four sites polled, test alarm text received                            | S. Wagner | 11:50     | 12:10   | 20      | 4, 5            |                                                                                                                                   |
| 11       | Olympic Voice asked to point the SIP trunk at Spokane                                                        | S. Valdez | 12:10     | 12:55   | 45      | 2               | All but 5 min is waiting. Their commitment is 60 min.                                                                             |
| 12       | Phones registered to SPO-UC2, test calls in and out                                                          | S. Valdez | 12:55     | 13:10   | 15      | 5, 11           |                                                                                                                                   |
| 13       | DNS records for VPN and EDI pointed at Spokane, VPN sign-in tested                                           | S. Valdez | 13:10     | 14:25   | 75      | 2, test needs 5 | 15 min of work, then 60 min for old DNS answers to run out.                                                                       |
| 14       | EDI started, test files with Westlake and Pacific Larder                                                     | S. Valdez | 14:25     | 15:10   | 45      | 7, 13           |                                                                                                                                   |
| 15       | Time clock server started, punches collected                                                                 | S. Wagner | 15:10     | 15:45   | 35      | 4, 5            |                                                                                                                                   |
| 16       | Shared files: sample restore from SPO-BKP1 to a new SEA-FS1                                                  | S. Wagner | 15:45     | 17:00   | 75      | 4, 5            | 500 GB only, stopped there. 400 GB an hour. Runs unattended once started.                                                         |

##### Moving back

| **Action**                                                                                                                                                          | **Start** | **End** | **Min** | **Remarks**                                                       |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|---------|---------|-------------------------------------------------------------------|
| Take 10.20.10.0/24 out of SEA-HUB1 (BGP network line and static route), open its tunnels, copy changes from Spokane to Commodore Way while still running at Spokane | 17:00     | 20:30   | 210     | One day of off-season changes. A week in season will take longer. |
| Stop servers at Spokane, last copy, shut Gi0/0/1.210 on SPO-HUB1, put 10.20.10.0/24 back on SEA-HUB1, start servers at Commodore Way, check routes and sign-in      | 20:30     | 21:20   | 50      | Company down for this part.                                       |
| DNS records and SIP trunk put back, DHCP partner returned to normal, replication direction restored and checked                                                     | 21:20     | 21:50   | 30      |                                                                   |

##### Also tried that day

- Dutch Harbor fiber pulled at DUT-FW1: tunnels back over satellite in 70 seconds. Kodiak: 65 seconds.

- Dutch Harbor spare router swapped in by the plant electrician, 50 minutes, with Sven Wagner on the satellite phone.

- Carrier A pulled at Commodore Way before the exercise began: site tunnels moved to Carrier B within the 30 second BGP timer, calls kept coming in. VPN and EDI stayed down until their DNS records were changed.

- Carrier B pulled: no effect on anyone.

- One server host at Spokane carried everything we started. Reporting, cameras and the ERP test copy were left off.

## RavenStrait\_Network\_Register\_r31.xlsx

[Open the file](inputs/RavenStrait_Network_Register_r31.xlsx) · Excel workbook, 14 KB

**Sheet: Sites**

| Raven Strait Seafoods network register - Sites |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Kept by Salmon Bay Marine Networks. Rev 31, 4 Dec 2026. |   |   |   |   |   |   |
| Code | Site | Location | Users | Power | Local contact | Remarks |
| SEA | Commodore Way head office | W Commodore Way, Seattle | 58 | UPS only, about 35 min at present load. No generator. | Svetlana Valdez | Everything in one ground-floor server room, two racks: hub router, firewalls, core switches, hosts, voice. |
| HIC | Harbor Island Cold Storage | Harbor Island, Seattle | 14 | Generator, 48 h fuel | Jesse Price | Built on fill. Training room has 16 desks on the site LAN. |
| BLI | Bellingham plant | Bellingham Cold Storage area, Bellingham | 22 | Generator, 24 h fuel | Plant office | About 2 h by road from Seattle. |
| DUT | Dutch Harbor plant | Unalaska, AK | 31 | Plant powerhouse | Wanda Wong | Air freight from Seattle 2 to 4 days in winter, weather permitting. |
| KDK | Kodiak plant | Kodiak, AK | 19 | Generator, 72 h fuel | Plant office | Air freight from Seattle 1 to 2 days. |
| SPO | Recovery rack, Palouse Data Center | Spokane Valley | 0 | Two feeds, generator, 72 h fuel | Data center desk | Half rack 14-B. Recovery site since April 2024. Lit and monitored all the time. |

**Sheet: Equipment**

| Equipment |   |   |   |   |   |
|---|---|---|---|---|---|
| Name | Site | Role | Model | Management address | Remarks |
| SEA-HUB1 | SEA | WAN hub router | Cisco C8300-1N1S-6T | 10.20.99.1 | Primary hub, tunnels 10 and 11 |
| SEA-FW1 / FW2 | SEA | Firewall pair | FortiGate 100F | 10.20.99.254 | Internet edge, remote access VPN |
| SEA-CORE1 / CORE2 | SEA | Core switch stack | Cisco C9300-48P | 10.20.99.2 | Gateways for VLANs 210, 220, 230 |
| SEA-HV1 | SEA | Virtual host | Dell R760, 512 GB | 10.20.99.21 |   |
| SEA-HV2 | SEA | Virtual host | Dell R760, 512 GB | 10.20.99.22 |   |
| SEA-SAN1 | SEA | Storage | 24 TB usable | 10.20.99.25 |   |
| SEA-SBC1 | SEA | Session border controller | Virtual | 10.20.10.35 | SIP trunk, normal end |
| SEA-OOB1 | SEA | Out-of-band console server | Opengear OM1208, LTE | LTE, private APN | Consoles: HUB1, FW1, FW2, CORE1. On the rack UPS. |
| HIC-FW1 | HIC | Site firewall | FortiGate 60F | 10.31.99.254 | Holds both internet links |
| HIC-RTR1 | HIC | Site router and voice gateway | Cisco C8200L-1N-4T | 10.31.99.1 |   |
| BLI-FW1 | BLI | Site firewall | FortiGate 60F | 10.32.99.254 | Holds both internet links |
| BLI-RTR1 | BLI | Site router and voice gateway | Cisco C8200L-1N-4T | 10.32.99.1 |   |
| DUT-FW1 | DUT | Site firewall | FortiGate 60F | 10.33.99.254 | Holds both internet links |
| DUT-RTR1 | DUT | Site router and voice gateway | Cisco C8200L-1N-4T | 10.33.99.1 |   |
| KDK-FW1 | KDK | Site firewall | FortiGate 60F | 10.34.99.254 | Holds both internet links |
| KDK-RTR1 | KDK | Site router and voice gateway | Cisco C8200L-1N-4T | 10.34.99.1 |   |
| SPO-HUB1 | SPO | WAN hub router | Cisco C8300-1N1S-6T | 10.60.99.1 | Second hub, tunnel 20. Gateway for Spokane VLANs and for VLAN 210 when activated. |
| SPO-FW1 | SPO | Firewall, single | FortiGate 100F | 10.60.99.254 | VPN portal built and idle, 100 sessions. Policy DR-SERVERS for 10.20.10.0/24 is loaded and enabled. |
| SPO-SW1 | SPO | Switch, single | Cisco C9300-24T | 10.60.99.2 | VLANs 210, 610, 620, 699 |
| SPO-HV1 | SPO | Virtual host, single | Dell R760, 384 GB | 10.60.99.21 | 16 TB usable. 32 GB of memory kept for the hypervisor. Always running: SPO-DC2 8 GB, SPO-UC2 12 GB, SPO-BKP1 24 GB. |
| SPO-SBC1 | SPO | Session border controller | Appliance | 10.60.10.35 | SIP trunk, standby end |
| SPO-OOB1 | SPO | Out-of-band console server | Opengear OM1204, LTE | LTE, private APN | Consoles: HUB1, FW1, SW1 |

**Sheet: Circuits**

| Circuits |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| At the four outlying sites the site firewall picks the link. Site internet and Microsoft 365 traffic leaves locally, only company traffic uses the tunnels. |   |   |   |   |   |   |
| Site | Use | Carrier | Type | Speed down / up (Mbps) | Circuit ID | Path and remarks |
| SEA | Carrier A | Cascade Metro Fiber | Dedicated fiber | 1000 / 1000 | CMF-WA-204417 | Enters from W Commodore Way, buried. Public block 198.51.100.0/27. |
| SEA | Carrier B | Interbay Fixed Wireless | Rooftop microwave | 300 / 300 | IFW-00871 | Dish on roof, tower on Queen Anne. Public block 192.0.2.64/28. |
| HIC | Primary | Cascade Metro Fiber | Dedicated fiber | 200 / 200 | CMF-WA-204420 |   |
| HIC | Backup | Pacific Cellular Business | 5G | 100 / 20 | PCB-55120 |   |
| BLI | Primary | Whatcom Lightwave | Dedicated fiber | 200 / 200 | WLW-3319 | Carried south to Seattle for handoff. |
| BLI | Backup | Pacific Cellular Business | 5G | 100 / 20 | PCB-55121 |   |
| DUT | Primary | Aleutian Cable Company | Subsea fiber | 50 / 50 | ACC-UNA-0093 | Handoff to the internet is at the carrier hotel in downtown Seattle. |
| DUT | Backup | Polar LEO Business | Low-orbit satellite | 150 / 20 | PLB-77204 | Own ground stations in Alaska and Montana. Link change by DUT-FW1, tunnels back in 70 s when last tried (8 Nov 2026). |
| KDK | Primary | Aleutian Cable Company | Subsea fiber | 100 / 100 | ACC-KOD-0041 | Handoff to the internet is at the carrier hotel in downtown Seattle. |
| KDK | Backup | Polar LEO Business | Low-orbit satellite | 150 / 20 | PLB-77205 | As Dutch Harbor. 65 s when last tried (8 Nov 2026). |
| SPO | Only circuit | Inland Northwest Fiber | Dedicated fiber | 500 / 500 | INF-SPK-1180 | Carrier has two ways out, Seattle and Boise. Either one carries full load. Public block 203.0.113.0/27. |

**Sheet: Addressing**

| VLANs and addressing |   |   |   |   |
|---|---|---|---|---|
| DNS and DHCP relay at every site list both SEA-DC1 (10.20.10.11) and SPO-DC2 (10.60.10.11). Phones list SEA-UC1 (10.20.10.30) first, SPO-UC2 (10.60.10.30) second. |   |   |   |   |
| Site | VLAN | Subnet | Gateway | Use |
| SEA | 210 | 10.20.10.0/24 | 10.20.10.1 (SEA-CORE) | Servers. The same subnet comes up at Spokane on SPO-HUB1 in a failover, so servers keep their addresses. |
| SEA | 220 | 10.20.20.0/23 | 10.20.20.1 (SEA-CORE) | Office users |
| SEA | 230 | 10.20.30.0/24 | 10.20.30.1 (SEA-CORE) | Phones |
| SEA | 299 | 10.20.99.0/24 | 10.20.99.1 (SEA-HUB1) | Management |
| HIC | 10 / 20 / 30 / 99 | 10.31.{10,20,30,99}.0/24 | .1 (HIC-RTR1) | Users / refrigeration / phones / management |
| BLI | 10 / 20 / 30 / 99 | 10.32.{10,20,30,99}.0/24 | .1 (BLI-RTR1) | Users / plant floor and refrigeration / phones / management |
| DUT | 10 / 20 / 30 / 99 | 10.33.{10,20,30,99}.0/24 | .1 (DUT-RTR1) | Users / plant floor and refrigeration / phones / management |
| KDK | 10 / 20 / 30 / 99 | 10.34.{10,20,30,99}.0/24 | .1 (KDK-RTR1) | Users / plant floor and refrigeration / phones / management |
| SPO | 210 | 10.20.10.0/24 | 10.20.10.1 (SPO-HUB1) | Recovery servers. SHUT in normal running. |
| SPO | 610 | 10.60.10.0/24 | 10.60.10.1 (SPO-HUB1) | Always-on servers: SPO-DC2 .11, SPO-UC2 .30, SPO-SBC1 .35, SPO-BKP1 .40 |
| SPO | 620 | 10.60.20.0/24 | 10.60.20.1 (SPO-HUB1) | Replication |
| SPO | 699 | 10.60.99.0/24 | 10.60.99.1 (SPO-HUB1) | Management |
| WAN | Tunnel 10 | 172.20.10.0/24 | 172.20.10.1 (SEA-HUB1) | All sites to Commodore Way over Carrier A |
| WAN | Tunnel 11 | 172.20.11.0/24 | 172.20.11.1 (SEA-HUB1) | All sites to Commodore Way over Carrier B |
| WAN | Tunnel 20 | 172.20.20.0/24 | 172.20.20.1 (SPO-HUB1) | All sites to Spokane |

**Sheet: Public addresses**

| Public addresses |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Name | What | Normal (Carrier A) | If only Carrier A is down | At Spokane | DNS lifetime (s) | How it is moved |
| vpn.ravenstraitseafoods.com | Remote access VPN | 198.51.100.10 | 192.0.2.74 | 203.0.113.10 | 3600 | DNS record changed by hand in the DNS host portal. S. Valdez and the Salmon Bay on-call engineer have accounts. |
| edi.ravenstraitseafoods.com | AS2 with trading partners | 198.51.100.12 | 192.0.2.76 | 203.0.113.12 | 3600 | DNS record changed by hand, same portal. |
| (no name) | SIP trunk | 198.51.100.20 | 192.0.2.78 | 203.0.113.20 | - | A to B is automatic at Olympic Voice. Spokane only by telephone request to Olympic Voice. |
| (no name) | WAN hub | 198.51.100.2 and 192.0.2.66 | 192.0.2.66 | 203.0.113.2 | - | Automatic. Sites hold tunnels to all three all the time. |

**Sheet: Spares**

| Spares on the shelf |   |   |   |
|---|---|---|---|
| Device configurations are copied nightly to SPO-BKP1 and to Salmon Bay cloud storage. |   |   |   |
| Item | Qty | Where | Remarks |
| Site router C8200L-1N-4T | 1 | DUT, plant office cabinet | Loaded with DUT-RTR1 configuration 4 Dec 2026. Swapped in 50 min at the November exercise by the plant electrician with us on the phone. |
| Site router C8200L-1N-4T | 1 | Salmon Bay shop, Ballard | Blank. For HIC, BLI or KDK. |
| FortiGate 60F | 1 | Salmon Bay shop, Ballard | Blank. Any outlying site. |
| Satellite terminal, Polar LEO | 1 | SEA, server room shelf | Fits DUT or KDK. Activated by phone with the carrier, about 1 h. |
| Satellite phone | 1 | DUT, plant office | Charged monthly by the plant office. |
| Satellite phone | 1 | KDK, plant office | Charged monthly by the plant office. |
| Satellite phone | 1 | SEA, S. Valdez desk | Charged monthly. |

## RavenStrait\_Service\_Priorities\_2026.xlsx

[Open the file](inputs/RavenStrait_Service_Priorities_2026.xlsx) · Excel workbook, 10 KB

**Sheet: Services**

| Raven Strait Seafoods - Service Priorities 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| No. | Service | Runs on | Business owner | Back within (in season) | Back within (off season) | Most data we can lose | Who uses it | What people do until it is back | Remarks |
| 1 | Refrigeration monitoring and ammonia alarm texts | SEA-REF1 | Jesse Price | 2 h | 2 h | 15 min | Harbor Island, Bellingham, Dutch Harbor, Kodiak engine rooms | Engine room walks rounds every 30 min and logs suction pressure, ammonia ppm and room temperature on the paper sheet. Local panel horn and strobe do not need the network. | Polls the refrigeration PLCs at each site. Same target all year, there is always product in the freezers. |
| 2 | Telephones (main numbers, site to site, plant to vessel) | SEA-UC1 / SPO-UC2, SIP trunks | Deborah Novak | 2 h | 4 h | n/a | All sites | Cell phones. Dutch Harbor and Kodiak also have a satellite phone in the plant office. | 911 from the four outlying sites goes out the local line on the site gateway, not through Commodore Way. At Commodore Way, 911 is by cell phone when the desk phones are down. |
| 3 | Sign-in, name lookup, address assignment (AD / DNS / DHCP) | SEA-DC1 / SPO-DC2 | Svetlana Valdez | 2 h | 4 h | 15 min | Everyone | Machines already signed in keep working. |   |
| 4 | Production, catch weight and case labels | SEA-PRD1 (database), SEA-PRD2 (application) | Wanda Wong | 4 h | 24 h | 15 min | Bellingham, Dutch Harbor, Kodiak | Label stations keep printing on their own and hold up to 72 h of case records. Records are sent again from the station menu once the server is back. | Past 72 h, cases are hand-marked and lot traceability is done on paper. We have done this once, in 2021. Never again. |
| 5 | Remote access VPN | SEA-FW1/FW2 | Svetlana Valdez | 4 h | 24 h | n/a | Office staff, buyers, port captain | Cell phone and webmail. | Commodore Way staff need this if they cannot use the building. |
| 6 | Email and Microsoft 365 | Microsoft cloud | Svetlana Valdez | 4 h | 4 h | n/a | All office staff | Cell phones. | Password sync is in the cloud. Works from any internet connection, does not need Commodore Way. |
| 7 | ERP: inventory, sales orders, landings settlement | SEA-ERP1 (database), SEA-ERP2 (application) | Samantha Ellis | 8 h | 24 h | 1 h | Accounting, sales, plant offices | Sales holds orders on the paper order pad. No bills of lading from the system. | Wanted by end of the same shift in season. |
| 8 | EDI with trading partners | SEA-EDI1 | Samantha Ellis | 24 h | 48 h | 4 h | Sales | Orders by email or phone to the sales desk. | Needs the ERP. See Trading partners sheet. |
| 9 | Shared files | SEA-FS1 | Samantha Ellis | 24 h | 48 h | 24 h | Office and plant offices | Work from email copies. | HACCP and observer paperwork is also kept on paper at the plants. |
| 10 | Time clocks and payroll export | SEA-TIM1 | Samantha Ellis | 48 h | 72 h | 24 h | Plants and cold storage | Clocks store punches for 7 days. |   |
| 11 | Management reporting | SEA-RPT1 | Charlotte Little | 10 working days | 10 working days | Rebuilt from ERP | Management | Do without. | Not wanted at Spokane. Rebuild after we are back. |
| 12 | Cameras and footage | SEA-NVR1 | Jesse Price | 5 working days | 5 working days | Loss of footage accepted | Security | Guard walks the gate at Harbor Island. | Not wanted at Spokane. |
| 13 | ERP test copy | SEA-TST1 | Samantha Ellis | Not recovered | Not recovered | n/a | Accounting | Do without. |   |

**Sheet: Ground rules**

| Ground rules |   |   |
|---|---|---|
| Subject | Rule | Agreed |
| When the clock starts | All "back within" times run from the moment the service stopped, not from the moment somebody declares. | 2026-11-19 |
| In season | A season 20 January to 10 June. B season 10 June to 1 November. In-season times apply from one week before each opening. | 2026-11-19 |
| Who may declare | 1. Charlotte Little. 2. Deborah Novak. 3. Svetlana Valdez. First one reached decides, no need to wait for the others. | 2026-11-19 |
| Time allowed to decide | 30 minutes from the first call. If none of the three has been reached by then, the Salmon Bay on-call engineer may declare and tell us afterwards. | 2026-11-19 |
| Office space | If Commodore Way cannot be used: 16 desks in the Harbor Island training room, accounting and sales first. Everyone else works from home. | 2026-11-19 |
| Going back to Commodore Way | Only in a planned window, Sunday 00:00 to 08:00 or a day with no landings at any plant. Deborah Novak and Samantha Ellis both agree to the date. Commodore Way power, cooling and both carriers must have been steady for 24 h first. | 2026-11-19 |
| Word to staff | Deborah Novak for the plants and cold storage, Samantha Ellis for the office. Nobody else speaks to customers or the insurer. | 2026-11-19 |
| Exercises | One full failover a year, after B season closes. One tabletop a year, before A season opens. Contact numbers checked every quarter. | 2026-11-19 |

**Sheet: Trading partners**

| EDI trading partners (AS2) |   |   |   |   |
|---|---|---|---|---|
| Partner | Documents | Accepts Commodore Way addresses (A and B) | Accepts Spokane address 203.0.113.12 | How they change it |
| Pacific Larder Grocery | 850, 856, 810 | Yes | Yes | - |
| Westlake Club Stores | 850, 856, 810 | Yes | Yes | - |
| Norquist Foodservice | 850, 855, 856, 810 | Yes | No | Partner change form, one full business day, Mon to Fri |
| Harbor Reefer Lines | 940, 945 | Yes | Yes | - |
| Tanabe Surimi Trading | 850, 856 | Yes | No | Partner change form, one full business day, Mon to Fri |
| Columbia Freight Brokers | 204, 214 | Yes | Yes | - |

## Support\_and\_Contact\_Schedule\_issue9.pdf

[Open the file](inputs/Support_and_Contact_Schedule_issue9.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
SB-MSA-2024-07 Schedule 3, issue 9
Page 1
Support and Contact Schedule
Raven Strait Seafoods, Inc.   Agreement SB-MSA-2024-07, Schedule 3   Issue 9, 1 December 2026
Salmon Bay Marine Networks, Seattle. Numbers last checked 30 November 2026.
1. Raven Strait people
Name
Position
Cell
Email
Home area
Charlotte Little
President
206-555-0112
clittle@ravenstraitseafoods.com
Seattle
Deborah Novak
Vice President, Operations
206-555-0118
dnovak@ravenstraitseafoods.com
Edmonds
Svetlana Valdez
IT Manager
206-555-0131
svaldez@ravenstraitseafoods.com
West Seattle
Samantha Ellis
Controller
206-555-0126
sellis@ravenstraitseafoods.com
Shoreline
Jesse Price
Manager, Harbor Island
Cold Storage
206-555-0144
jprice@ravenstraitseafoods.com
Burien
Wanda Wong
Plant Manager, Dutch
Harbor
907-555-0167
sat
8816-555-0141
wwong@ravenstraitseafoods.com
Unalaska
Kodiak plant office
Shift lead, 24 h in season
907-555-0173
sat
8816-555-0142
kodiak@ravenstraitseafoods.com
Kodiak
Bellingham plant
office
Shift lead, 24 h in season
360-555-0155
bellingham@ravenstraitseafoods.com
Bellingham
2. Salmon Bay people
Name
Position
Cell
Email
Works from
On-call line
24 h, answered in 15 min
206-555-0190
oncall@salmonbaymarinenetworks.com
Follows the
on-call
engineer
Sven Wagner
Field Engineer, on-call first
509-555-0136
swagner@salmonbaymarinenetworks.com
Spokane
Valley
Tuan Crabtree
Network Architect, on-call
second
206-555-0183
tcrabtree@salmonbaymarinenetworks.com
Ballard shop
Lorraine Harrison
Service Director,
escalation
206-555-0180
lharrison@salmonbaymarinenetworks.com
Ballard shop
Our monitoring runs in a cloud region in Iowa and does not depend on the Ballard shop. Conference bridge, any time:
509-555-0100, room 4417.
3. Carriers and suppliers
Company
For
24 h number
Quote
What they commit to
Cascade Metro Fiber
SEA Carrier A, HIC
primary
800-555-0121
Circuit ID
Answer 30 min, repair target 8 h
Interbay Fixed Wireless
SEA Carrier B
206-555-0165
IFW-00871
Answer 60 min, repair target next
business day
Whatcom Lightwave
BLI primary
800-555-0134
WLW-3319
Repair target 8 h
Aleutian Cable
Company
DUT and KDK primary
800-555-0147
Circuit ID
Shore plant repair target 24 h. Subsea
repair needs a cable ship, no time
given.
Polar LEO Business
DUT and KDK backup
800-555-0152
PLB-77204 / 77205
Support 24 h. No repair time.
Replacement terminal shipped next
business day.

--- page 2 of 2 ---
SB-MSA-2024-07 Schedule 3, issue 9
Page 2
Company
For
24 h number
Quote
What they commit to
Pacific Cellular
Business
HIC and BLI backup,
console LTE
800-555-0169
Account 338-1042
Best effort
Inland Northwest Fiber
SPO circuit
800-555-0174
INF-SPK-1180
Answer 15 min, repair target 4 h
Olympic Voice
SIP trunks and main
numbers
800-555-0188
Account RSS-7731
and the spoken
passcode
Trunk redirect in 60 min from the call,
any hour. Desk is in Denver. Will only
act for S. Valdez or L. Harrison.
Palouse Data Center
Recovery rack 14-B
509-555-0102
Customer 2290
Remote hands 24 h, on the rack in 30
min. Access list: S. Wagner, T.
Crabtree, S. Valdez.
4. Where the keys are
Passwords, the Olympic Voice passcode and recovery keys are in the shared password vault (cloud), vault name
RSS-Recovery. S. Valdez, S. Wagner, T. Crabtree and L. Harrison can open it. A sealed copy is in the safe at Palouse Data
Center, released to anyone on the access list. They are not written in any document.
5. What we do under this agreement
Monitor all sites around the clock. Call Raven Strait within 15 minutes of an alarm that takes a site or the server room off the
air. Supply the engineer for a failover at any hour. Take part in the yearly exercise and the yearly tabletop. Keep the
recovery plan current: full review each December and after any exercise, failover or change of site, carrier or recovery
equipment.
```

## WAN\_Diagram\_SB-RSS-001\_r12.pdf

[Open the file](inputs/WAN_Diagram_SB-RSS-001_r12.pdf) · PDF, 42 KB

```
Tunnel 10
Tunnel 11
Replication SEA to SPO
runs over these two
Tunnel 10, to SEA over Carrier A (local preference 200)
Tunnel 11, to SEA over Carrier B (150)
Tunnel 20, to SPO (100, longer path)
Salmon Bay Marine Networks   Drawing SB-RSS-001 rev 12   4 Dec 2026
All tunnels are up all the time. Details: network register r31.
Raven Strait Seafoods  -  Wide area network, normal running
SEA  Commodore Way (primary)
SEA-HUB1  AS 65010
   Carrier A 198.51.100.2     Carrier B 192.0.2.66
SEA-FW1/FW2   SEA-CORE1/CORE2   SEA-OOB1 (LTE)
SEA-HV1, SEA-HV2, SEA-SAN1
VLAN 210 servers  10.20.10.0/24
VLAN 220 users    10.20.20.0/23
VLAN 230 phones   10.20.30.0/24
SIP trunk normal end: SEA-SBC1
SPO  Palouse Data Center, Spokane Valley (recovery)
SPO-HUB1  AS 65020     203.0.113.2
SPO-FW1   SPO-SW1   SPO-OOB1 (LTE)
SPO-HV1 (single host)   SPO-BKP1
VLAN 610 always on  10.60.10.0/24
   SPO-DC2 .11   SPO-UC2 .30   SPO-SBC1 .35
VLAN 210 recovery servers  10.20.10.0/24   [SHUT]
VLAN 620 replication  10.60.20.0/24
SIP trunk standby end: SPO-SBC1
HIC  Harbor Island
AS 65101
HIC-FW1, HIC-RTR1
10.31.0.0/16
Fiber 200
5G backup
BLI  Bellingham
AS 65102
BLI-FW1, BLI-RTR1
10.32.0.0/16
Fiber 200
5G backup
DUT  Dutch Harbor
AS 65103
DUT-FW1, DUT-RTR1
10.33.0.0/16
Subsea fiber 50
Satellite backup
KDK  Kodiak
AS 65104
KDK-FW1, KDK-RTR1
10.34.0.0/16
Subsea fiber 100
Satellite backup
```

## replication\_report\_2026-12-07.csv

[Open the file](inputs/replication_report_2026-12-07.csv) · CSV table, 2 KB

| vm | service | host | ram\_gb | data\_gb | ip | method | interval | last\_good\_copy | oldest\_copy\_age\_90d\_max\_min | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SEA-DC1 | AD DNS DHCP | SEA-HV1 | 8 | 120 | 10.20.10.11 | Live partner SPO-DC2 | continuous | 2026-12-07 05:58 | 5 | OK |   |
| SEA-REF1 | Refrigeration monitoring | SEA-HV1 | 8 | 200 | 10.20.10.20 | VM replication | 5 min | 2026-12-07 05:57 | 9 | OK |   |
| SEA-UC1 | Voice publisher | SEA-HV1 | 12 | 160 | 10.20.10.30 | Live partner SPO-UC2 | continuous | 2026-12-07 05:59 | 2 | OK |   |
| SEA-SBC1 | SIP trunk | SEA-HV2 | 4 | 40 | 10.20.10.35 | None - standby SPO-SBC1 | - |   |   | N/A | separate unit at Spokane |
| SEA-PRD1 | Production database | SEA-HV2 | 64 | 900 | 10.20.10.41 | VM replication | 30 min | 2026-12-07 05:34 | 34 | OK |   |
| SEA-PRD2 | Production application | SEA-HV2 | 32 | 250 | 10.20.10.42 | VM replication | 240 min | 2026-12-07 04:08 | 251 | OK | no case records held here |
| SEA-ERP1 | ERP database | SEA-HV1 | 96 | 1400 | 10.20.10.51 | SQL log shipping | 15 min | 2026-12-07 05:49 | 22 | OK |   |
| SEA-ERP2 | ERP application | SEA-HV1 | 48 | 300 | 10.20.10.52 | VM replication | 240 min | 2026-12-07 04:11 | 254 | OK | no transactions held here |
| SEA-EDI1 | EDI | SEA-HV2 | 16 | 180 | 10.20.10.55 | VM replication | 60 min | 2026-12-07 05:06 | 71 | OK |   |
| SEA-TIM1 | Time clocks | SEA-HV2 | 16 | 150 | 10.20.10.58 | VM replication | 240 min | 2026-12-07 04:13 | 256 | OK |   |
| SEA-FS1 | Shared files | SEA-HV2 | 16 | 3800 | 10.20.10.60 | Nightly backup copy to SPO-BKP1 | 1440 min (starts 01:00) | 2026-12-07 04:36 | 1660 | OK | restore needed - not a standby copy |
| SEA-RPT1 | Management reporting | SEA-HV1 | 64 | 700 | 10.20.10.65 | Local backup only | weekly | 2026-12-06 02:10 |   | OK | not sent to Spokane |
| SEA-NVR1 | Cameras | SEA-HV2 | 32 | 9000 | 10.20.10.70 | None | - |   |   | N/A |   |
| SEA-TST1 | ERP test | SEA-HV1 | 96 | 1400 | 10.20.10.80 | None | - |   |   | N/A |   |

## wan\_router\_extracts\_2026-12-04.txt

[Open the file](inputs/wan_router_extracts_2026-12-04.txt) · text, 8 KB

```
! Raven Strait Seafoods - WAN router extracts
! Pulled 2026-12-04 from nightly configuration copies. Keys, users, logging and AAA lines removed.
! HIC-RTR1, BLI-RTR1 and KDK-RTR1 follow DUT-RTR1. Differences are listed at the end.

! ======================================================================
! SEA-HUB1   C8300-1N1S-6T   IOS XE 17.12
! ======================================================================
hostname SEA-HUB1
!
vrf definition CARRIER-A
 address-family ipv4
 exit-address-family
vrf definition CARRIER-B
 address-family ipv4
 exit-address-family
!
crypto ipsec transform-set TS-GCM esp-gcm 256
 mode transport
crypto ipsec profile DMVPN-A
 set transform-set TS-GCM
 set ikev2-profile IKE-A
crypto ipsec profile DMVPN-B
 set transform-set TS-GCM
 set ikev2-profile IKE-B
!
interface Tunnel10
 description Sites and Spokane over Carrier A
 bandwidth 1000000
 ip address 172.20.10.1 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip nhrp network-id 10
 ip nhrp map multicast dynamic
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 10
 tunnel vrf CARRIER-A
 tunnel protection ipsec profile DMVPN-A
!
interface Tunnel11
 description Sites and Spokane over Carrier B
 bandwidth 300000
 ip address 172.20.11.1 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip nhrp network-id 11
 ip nhrp map multicast dynamic
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/0/2
 tunnel mode gre multipoint
 tunnel key 11
 tunnel vrf CARRIER-B
 tunnel protection ipsec profile DMVPN-B
!
interface GigabitEthernet0/0/0
 description Carrier A CMF-WA-204417
 vrf forwarding CARRIER-A
 ip address 198.51.100.2 255.255.255.224
!
interface GigabitEthernet0/0/1
 description Inside to SEA-CORE
 ip address 10.20.99.1 255.255.255.0
!
interface GigabitEthernet0/0/2
 description Carrier B IFW-00871
 vrf forwarding CARRIER-B
 ip address 192.0.2.66 255.255.255.240
!
router bgp 65010
 bgp router-id 10.20.99.1
 bgp log-neighbor-changes
 bgp listen range 172.20.10.0/24 peer-group VIA-A
 bgp listen range 172.20.11.0/24 peer-group VIA-B
 neighbor VIA-A peer-group
 neighbor VIA-A remote-as 65020 alternate-as 65101 65102 65103 65104
 neighbor VIA-A timers 10 30
 neighbor VIA-B peer-group
 neighbor VIA-B remote-as 65020 alternate-as 65101 65102 65103 65104
 neighbor VIA-B timers 10 30
 !
 address-family ipv4
  network 10.20.10.0 mask 255.255.255.0
  network 10.20.20.0 mask 255.255.254.0
  network 10.20.30.0 mask 255.255.255.0
  network 10.20.99.0 mask 255.255.255.0
  neighbor VIA-A activate
  neighbor VIA-B activate
 exit-address-family
!
ip route 0.0.0.0 0.0.0.0 10.20.99.254
ip route 10.20.10.0 255.255.255.0 10.20.99.2
ip route 10.20.20.0 255.255.254.0 10.20.99.2
ip route 10.20.30.0 255.255.255.0 10.20.99.2
ip route vrf CARRIER-A 0.0.0.0 0.0.0.0 198.51.100.1
ip route vrf CARRIER-B 0.0.0.0 0.0.0.0 192.0.2.65

! ======================================================================
! SPO-HUB1   C8300-1N1S-6T   IOS XE 17.12
! ======================================================================
hostname SPO-HUB1
!
vrf definition INET
 address-family ipv4
 exit-address-family
!
crypto ipsec transform-set TS-GCM esp-gcm 256
 mode transport
crypto ipsec profile DMVPN
 set transform-set TS-GCM
 set ikev2-profile IKE-INET
!
interface Tunnel10
 description To SEA-HUB1 over its Carrier A
 ip address 172.20.10.20 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip nhrp network-id 10
 ip nhrp nhs 172.20.10.1 nbma 198.51.100.2 multicast
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 10
 tunnel vrf INET
 tunnel protection ipsec profile DMVPN shared
!
interface Tunnel11
 description To SEA-HUB1 over its Carrier B
 ip address 172.20.11.20 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip nhrp network-id 11
 ip nhrp nhs 172.20.11.1 nbma 192.0.2.66 multicast
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 11
 tunnel vrf INET
 tunnel protection ipsec profile DMVPN shared
!
interface Tunnel20
 description Hub for all sites
 ip address 172.20.20.1 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip nhrp network-id 20
 ip nhrp map multicast dynamic
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 20
 tunnel vrf INET
 tunnel protection ipsec profile DMVPN shared
!
interface GigabitEthernet0/0/0
 description Inland Northwest Fiber INF-SPK-1180
 vrf forwarding INET
 ip address 203.0.113.2 255.255.255.224
!
interface GigabitEthernet0/0/1
 description Trunk to SPO-SW1 port 1/0/1
 no ip address
!
interface GigabitEthernet0/0/1.210
 description RECOVERY SERVERS - same subnet as SEA VLAN 210 - KEEP SHUT UNTIL SEA IS FENCED
 encapsulation dot1Q 210
 ip address 10.20.10.1 255.255.255.0
 shutdown
!
interface GigabitEthernet0/0/1.610
 encapsulation dot1Q 610
 ip address 10.60.10.1 255.255.255.0
!
interface GigabitEthernet0/0/1.620
 encapsulation dot1Q 620
 ip address 10.60.20.1 255.255.255.0
!
interface GigabitEthernet0/0/1.699
 encapsulation dot1Q 699
 ip address 10.60.99.1 255.255.255.0
!
router bgp 65020
 bgp router-id 10.60.99.1
 bgp log-neighbor-changes
 bgp listen range 172.20.20.0/24 peer-group SITES
 neighbor SITES peer-group
 neighbor SITES remote-as 65101 alternate-as 65102 65103 65104
 neighbor SITES timers 10 30
 neighbor 172.20.10.1 remote-as 65010
 neighbor 172.20.10.1 description SEA-HUB1 Carrier A
 neighbor 172.20.10.1 timers 10 30
 neighbor 172.20.11.1 remote-as 65010
 neighbor 172.20.11.1 description SEA-HUB1 Carrier B
 neighbor 172.20.11.1 timers 10 30
 !
 address-family ipv4
  network 10.20.10.0 mask 255.255.255.0
  network 10.60.10.0 mask 255.255.255.0
  network 10.60.20.0 mask 255.255.255.0
  network 10.60.99.0 mask 255.255.255.0
  neighbor SITES activate
  neighbor SITES route-map LONGER-PATH out
  neighbor 172.20.10.1 activate
  neighbor 172.20.11.1 activate
 exit-address-family
!
route-map LONGER-PATH permit 10
 set as-path prepend 65020 65020
!
ip route 0.0.0.0 0.0.0.0 10.60.99.254
ip route vrf INET 0.0.0.0 0.0.0.0 203.0.113.1

! ======================================================================
! DUT-RTR1   C8200L-1N-4T   IOS XE 17.12
! ======================================================================
hostname DUT-RTR1
!
! Sits behind DUT-FW1, which holds both internet links and translates the
! tunnel traffic. A change of link needs nothing done on this router.
!
interface Tunnel10
 description SEA-HUB1 over Carrier A
 ip address 172.20.10.33 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip nhrp network-id 10
 ip nhrp nhs 172.20.10.1 nbma 198.51.100.2 multicast
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 10
 tunnel protection ipsec profile DMVPN shared
!
interface Tunnel11
 description SEA-HUB1 over Carrier B
 ip address 172.20.11.33 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip nhrp network-id 11
 ip nhrp nhs 172.20.11.1 nbma 192.0.2.66 multicast
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 11
 tunnel protection ipsec profile DMVPN shared
!
interface Tunnel20
 description SPO-HUB1
 ip address 172.20.20.33 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip nhrp network-id 20
 ip nhrp nhs 172.20.20.1 nbma 203.0.113.2 multicast
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 20
 tunnel protection ipsec profile DMVPN shared
!
router bgp 65103
 bgp router-id 10.33.99.1
 bgp log-neighbor-changes
 neighbor 172.20.10.1 remote-as 65010
 neighbor 172.20.10.1 timers 10 30
 neighbor 172.20.11.1 remote-as 65010
 neighbor 172.20.11.1 timers 10 30
 neighbor 172.20.20.1 remote-as 65020
 neighbor 172.20.20.1 timers 10 30
 !
 address-family ipv4
  network 10.33.10.0 mask 255.255.255.0
  network 10.33.20.0 mask 255.255.255.0
  network 10.33.30.0 mask 255.255.255.0
  network 10.33.99.0 mask 255.255.255.0
  neighbor 172.20.10.1 activate
  neighbor 172.20.10.1 route-map FROM-SEA-A in
  neighbor 172.20.11.1 activate
  neighbor 172.20.11.1 route-map FROM-SEA-B in
  neighbor 172.20.20.1 activate
 exit-address-family
!
route-map FROM-SEA-A permit 10
 set local-preference 200
route-map FROM-SEA-B permit 10
 set local-preference 150
!
! ----------------------------------------------------------------------
! Other sites, same build:
!   HIC-RTR1   AS 65101   10.31.x.0   tunnel addresses end .31
!   BLI-RTR1   AS 65102   10.32.x.0   tunnel addresses end .32
!   KDK-RTR1   AS 65104   10.34.x.0   tunnel addresses end .34
! ----------------------------------------------------------------------
```
