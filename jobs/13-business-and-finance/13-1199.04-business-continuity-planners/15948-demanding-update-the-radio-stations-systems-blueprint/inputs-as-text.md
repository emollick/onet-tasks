# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HDB-Blueprint\_RevC.xlsx

[Open the file](inputs/HDB-Blueprint_RevC.xlsx) · Excel workbook, 23 KB

**Sheet: Cover**

| Hackberry Draw Broadcasting LLC |   |   |   |
|---|---|---|---|
| Applications and network blueprint |   |   |   |
| Document | HDB-BP-01 |   |   |
| Revision | C |   |   |
| Date | 2026-03-13 |   |   |
| By | Ethan Burke |   |   |
| Drawings | HDB-BP-01 drawings, sheets N-1 to N-5, same revision |   |   |
| Rev | Date | By | What changed |
| A | 2023-08-14 | E. Burke | First one |
| B | 2024-11-20 | E. Burke | Airlink added as backup internet, studio and tower. FW1/FW2 replaced. |
| C | 2026-03-13 | E. Burke | Ports relabeled and checked. UPS-B battery. Full redo of Ports tab. |
| Status letters used on every tab and sheet |   |   |   |
| E | Exists, in service |   |   |
| P | Planned, not in yet |   |   |
| R | Removed this revision (stays listed one revision, then drops off) |   |   |
| ? | Seen but not confirmed. Say what would settle it |   |   |
| Admin logins | Sealed envelope, Luz's safe. Includes stationadmin (switches) and HV1 root. |   |   |
| Rack laptop | Rack A drawer. PuTTY and browser shortcuts on it. |   |   |
| Copies | Inside rack A door (N-1 and Power-up tab), Luz's office, shared drive |   |   |

**Sheet: Devices**

| ID | Name | What it is | Make / model | Site | Where | IP | VLAN | Power from | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| D-01 | FW1 | Studio firewall / router | FortiGate 60F | Studio | Rack A U1 | 10.20.20.1 | trunk | UPS-A | E | Routes between all VLANs. wan1 203.0.113.66, wan2 198.51.100.34 |
| D-02 | SW1 | Core switch | Cisco WS-C2960X-48FPS-L | Studio | Rack A U3 | 10.20.20.2 | 20 | UPS-A | E | s/n FOC2042S1KQ |
| D-03 | SW2 | Newsroom switch | Cisco WS-C2960X-24PS-L | Studio | Newsroom closet | 10.20.20.3 | 20 | wall, EM | E | s/n FOC1938X0TD |
| D-04 | HV1 | VM host | Dell R440, ESXi 7.0.3 | Studio | Rack A U10 | 10.20.20.5 | 20 | UPS-A + UPS-B | E | DC1 on its own disk, others on NAS1 |
| D-05 | NAS1 | File server: audio, news, VM disks | TrueNAS, 4 x 4 TB | Studio | Rack A U14 | 10.20.20.6 | 20 | UPS-A | E | 2 power supplies |
| D-06 | NAS2 | Backup file server | TrueNAS, 4 x 4 TB | Studio | Rack B U14 | 10.20.20.7 | 20 | UPS-B | E | BKP1 jobs land here |
| D-07 | DC1 | Logins, DNS, DHCP, RADIUS, time | VM, Server 2019 | Studio | on HV1 | 10.20.20.10 | 20 | HV1 | E | Domain hackberry.lan |
| D-08 | LIC1 | AirCart license server | VM, Server 2019 | Studio | on HV1 | 10.20.20.11 | 20 | HV1 | E |   |
| D-09 | TRAF1 | SpotLedger traffic and billing + SQL | VM, Server 2019 | Studio | on HV1 | 10.20.20.12 | 20 | HV1 | E |   |
| D-10 | BKP1 | Backup server | VM, Server 2019 | Studio | on HV1 | 10.20.20.13 | 20 | HV1 | E |   |
| D-11 | TXMON1 | Transmitter readings page | VM, Ubuntu | Studio | on HV1 | 10.20.20.14 | 20 | HV1 | E |   |
| D-12 | PLAY-A | AirCart main playout | Dell Precision 3650 | Studio | Rack A U20 | 10.20.30.11 | 30 | UPS-A | E | Second jack (audio) 10.20.30.111 |
| D-13 | PLAY-B | AirCart standby playout | Dell Precision 3650 | Studio | Rack B U20 | 10.20.30.12 | 30 | UPS-B | E | Full copy of library on D:, synced nightly |
| D-14 | ENG-A | Studio A mix engine | Tallgrass AX-2 | Studio | Rack A U24 | 10.20.30.15 | 30 | UPS-A | E |   |
| D-15 | ENG-B | Studio B mix engine | Tallgrass AX-2 | Studio | Newsroom closet | 10.20.30.16 | 30 | wall, EM | E |   |
| D-16 | SURF-A | Studio A control surface | Tallgrass S12 | Studio | Studio A | 10.20.30.17 | 30 | UPS-A | E |   |
| D-17 | SURF-B | Studio B control surface | Tallgrass S8 | Studio | Studio B | 10.20.30.18 | 30 | PoE SW2 | E |   |
| D-18 | CODEC-S1 | FM feed, studio end | Corvid IPC-200 | Studio | Rack A U27 | 10.20.30.21 | 30 | UPS-A | E | To CODEC-T1 |
| D-19 | CODEC-S2 | AM feed, studio end | Corvid IPC-200 | Studio | Rack A U28 | 10.20.30.22 | 30 | UPS-A | E | To CODEC-T2 |
| D-20 | LOGGER | Air check recorder | Dell OptiPlex | Studio | Rack B U22 | 10.20.30.25 | 30 | UPS-B | E |   |
| D-21 | STREAM1 | Web stream encoder | Dell OptiPlex | Studio | Rack B U23 | 10.20.30.26 | 30 | UPS-B | E | To Bluestem Streams |
| D-22 | ENDEC1 | EAS box, both stations | Sentry EAS-3 | Studio | Rack A U30 | 10.20.30.31 | 30 | UPS-A | E | In line between ENG-A and both codecs |
| D-23 | PBX1 | Phone system | Redwood K-TEL 40 | Studio | Phone closet | 10.20.50.5 | 50 | battery box | E | 2 copper lines 806-555-0131, -0132 |
| D-24 | UPS-A | Rack A UPS | Smart-UPS 1500 RM | Studio | Rack A U40 | 10.20.20.21 | 20 | EM-7, R-RK1 | E | Battery 08/2021 |
| D-25 | UPS-B | Rack B UPS | Smart-UPS 1500 RM | Studio | Rack B U40 | 10.20.20.22 | 20 | EM-9, R-RK2 | E | Battery 03/2025 |
| D-26 | STL-1 | STL radio, studio end | Ridgeback RB-11 | Studio | Roof | 10.20.70.3 | 70 | UPS-B | E | Aimed at FM tower |
| D-27 | STL-2 | STL radio, tower end | Ridgeback RB-11 | FM tower | Leg, 80 ft | 10.20.70.6 | 70 | tower UPS | E | Aimed at studio |
| D-28 | PTP-AM1 | AM link radio, studio end | Ubiquiti airFiber 5XHD | Studio | Roof | 10.22.30.3 | 80 | UPS-B | E |   |
| D-29 | PTP-AM2 | AM link radio, AM end | Ubiquiti airFiber 5XHD | AM site | Building wall | 10.22.30.4 | 80 | AM UPS | E |   |
| D-30 | AP-LOBBY | Wifi, front | UniFi U6 Lite | Studio | Lobby | 10.20.10.8 | 10/60 | PoE SW1 | E |   |
| D-31 | AP-NEWS | Wifi, back | UniFi AC Lite | Studio | Newsroom | 10.20.10.9 | 10/60 | PoE SW2 | E |   |
| D-32 | PC-LUZ | Desk PC | Dell OptiPlex | Studio | Luz office | DHCP | 10 | EM-6 | E |   |
| D-33 | PC-LORI | Desk PC | Dell OptiPlex 5060 | Studio | Front desk | DHCP | 10 | EM-6 | E | f8bc.1233.019b |
| D-34 | PC-VIK | Desk PC | Dell OptiPlex | Studio | Sales | DHCP | 10 | wall | E |   |
| D-35 | PC-PROD | Production PC | Dell OptiPlex | Studio | Production room | DHCP | 10 | wall | E |   |
| D-36 | PC-STA | Studio A desk PC | Dell OptiPlex | Studio | Studio A | DHCP | 10 | EM-2 | E |   |
| D-37 | PC-NEWS1 | Desk PC | Dell OptiPlex | Studio | Newsroom | DHCP | 10 | wall | E | Ngozi |
| D-38 | PC-NEWS2 | Desk PC | Dell OptiPlex | Studio | Newsroom | DHCP | 10 | wall | E |   |
| D-39 | PC-CHRIS | Desk PC | HP ProDesk | Studio | Newsroom side | DHCP | 10 | wall | E | Christian |
| D-40 | PC-WEI | Sports desk PC | Dell OptiPlex | Studio | Newsroom side | DHCP | 10 | wall | E |   |
| D-41 | PRN-FRONT | Printer | HP LaserJet M404 | Studio | Front desk | 10.20.10.20 | 10 | EM-6 | E |   |
| D-42 | PRN-NEWS | Printer / copier | HP M528 | Studio | Newsroom | 10.20.10.21 | 10 | wall | E |   |
| D-43 | FW2 | Tower firewall / router | FortiGate 40F | FM tower | Tower rack | 10.21.30.1 | - | tower UPS | E | wan 198.51.100.130 |
| D-44 | SW3 | Tower switch | Cisco WS-C2960CX-8PC-L | FM tower | Tower rack | 10.21.30.2 | - | tower UPS | E |   |
| D-45 | CODEC-T1 | FM feed, tower end | Corvid IPC-200 | FM tower | Tower rack | 10.21.30.21 | - | tower UPS | E | Contact 1 starts EMRG-T on silence |
| D-46 | PROC-FM | FM audio processor | Tallgrass P5 | FM tower | Tower rack | 10.21.30.41 | - | tower panel | E |   |
| D-47 | TX-FM | FM transmitter, 104.3 | Harlan HF-5, 5 kW | FM tower | Tower bldg | 10.21.30.40 | - | tower panel | E |   |
| D-48 | RC-FMT | FM transmitter remote control | Lookout RC-8 | FM tower | Tower rack | 10.21.30.31 | - | tower UPS | E | Dial in 806-555-0148 |
| D-49 | EMRG-T | Emergency audio player | Tallgrass M1 | FM tower | Tower rack | - | - | tower panel | E | USB stick, loops |
| D-50 | CODEC-T2 | AM feed, AM end | Corvid IPC-200 | AM site | AM rack | 10.22.30.21 | 80 | AM UPS | E |   |
| D-51 | RC-AMT | AM transmitter remote control | Lookout RC-8 | AM site | AM rack | 10.22.30.31 | 80 | AM UPS | E | IP only |
| D-52 | TX-AM | AM transmitter, 1310 | Harlan HA-1, 1 kW | AM site | AM bldg | 10.22.30.40 | 80 | wall | E |   |

**Sheet: Ports**

| Switch | Port | Connected to | Mode | VLAN(s) | Notes |
|---|---|---|---|---|---|
| SW1 | 1 | FW1 internal1 | trunk | 10,20,30,50,60,70,80 |   |
| SW1 | 2 | - | access | 10 | spare |
| SW1 | 3 | HV1 vmnic0 | access | 20 |   |
| SW1 | 4 | HV1 vmnic1 | access | 20 |   |
| SW1 | 5 | NAS1 | access | 20 |   |
| SW1 | 6 | NAS2 | access | 20 |   |
| SW1 | 7 | STL-1 radio | access | 70 |   |
| SW1 | 8 | PTP-AM1 radio | access | 80 |   |
| SW1 | 9 | PLAY-A control | access | 30 |   |
| SW1 | 10 | PLAY-A audio | access | 30 |   |
| SW1 | 11 | ENG-A | access | 30 |   |
| SW1 | 12 | CODEC-S1 | access | 30 |   |
| SW1 | 13 | CODEC-S2 | access | 30 |   |
| SW1 | 14 | PLAY-B | access | 30 |   |
| SW1 | 15 | ENDEC1 | access | 30 |   |
| SW1 | 16 | SURF-A | access | 30 |   |
| SW1 | 17 | LOGGER | access | 30 |   |
| SW1 | 18 | STREAM1 | access | 30 |   |
| SW1 | 19 | PBX1 | access | 50 |   |
| SW1 | 20 | UPS-A | access | 20 |   |
| SW1 | 21 | UPS-B | access | 20 |   |
| SW1 | 22 | - | access | 10 | spare |
| SW1 | 23 | - | access | 10 | spare |
| SW1 | 24 | AP-LOBBY | trunk | 10,60 | native 10 |
| SW1 | 25 | PC-LUZ | access | 10 |   |
| SW1 | 26 | PC-LORI | access | 10 |   |
| SW1 | 27 | PC-VIK | access | 10 |   |
| SW1 | 28 | PC-PROD | access | 10 |   |
| SW1 | 29 | - | access | 10 | conference room |
| SW1 | 30 | PC-STA | access | 10 |   |
| SW1 | 31 | PRN-FRONT | access | 10 |   |
| SW1 | 32-46 | - | access | 10 | spare |
| SW1 | 47 | SW2 port 23 | trunk Po1 | 10,20,30,50,60 | LACP |
| SW1 | 48 | SW2 port 24 | trunk Po1 | 10,20,30,50,60 | LACP |
| SW2 | 1 | PC-NEWS1 | access | 10 |   |
| SW2 | 3 | PC-CHRIS | access | 10 |   |
| SW2 | 5 | PC-NEWS2 | access | 10 |   |
| SW2 | 6 | PC-WEI | access | 10 |   |
| SW2 | 7 | ENG-B | access | 30 |   |
| SW2 | 8 | SURF-B | access | 30 |   |
| SW2 | 10 | AP-NEWS | trunk | 10,60 | native 10 |
| SW2 | 12 | PRN-NEWS | access | 10 |   |
| SW2 | 2, 4, 9, 11, 13-22 | - | access | 10 | spare |
| SW2 | 23 | SW1 port 47 | trunk Po1 | 10,20,30,50,60 | LACP |
| SW2 | 24 | SW1 port 48 | trunk Po1 | 10,20,30,50,60 | LACP |
| SW3 | 1 | FW2 lan1 | access | 1 |   |
| SW3 | 2 | CODEC-T1 | access | 1 |   |
| SW3 | 3 | PROC-FM | access | 1 |   |
| SW3 | 4 | TX-FM | access | 1 |   |
| SW3 | 5 | RC-FMT | access | 1 |   |
| SW3 | 6-8 | - | access | 1 | spare |

**Sheet: Networks**

| VLAN | Name | Subnet | Gateway | Addresses from | Who is on it | Way out to the internet |
|---|---|---|---|---|---|---|
| 10 | OFFICE | 10.20.10.0/24 | 10.20.10.1 FW1 | DC1 (relay) | PCs, printers, wifi | WAN1, then WAN2 |
| 20 | SERVERS | 10.20.20.0/24 | 10.20.20.1 FW1 | static | HV1, NAS1, NAS2, VMs, UPS cards, switches | WAN1, then WAN2 |
| 30 | AIR | 10.20.30.0/24 | 10.20.30.1 FW1 | static | Playout, mix engines, codecs, EAS, logger, stream | WAN1, then WAN2 |
| 50 | VOICE | 10.20.50.0/24 | 10.20.50.1 FW1 | static | PBX1 | none |
| 60 | GUEST | 10.20.60.0/24 | 10.20.60.1 FW1 | FW1 | Visitor wifi | WAN1 only |
| 70 | STL-FM | 10.20.70.0/29 | 10.20.70.1 FW1 / 10.20.70.2 FW2 | static | STL radios | - |
| 80 | STL-AM | 10.22.30.0/24 | 10.22.30.1 FW1 | static | AM link and everything at the AM site | - |
| (tower) | FMT LAN | 10.21.30.0/24 | 10.21.30.1 FW2 | static | FM tower gear | Airlink |
| (vpn) | Remote staff | 10.20.99.10-20 | FW1 | FW1 | SSL VPN, login checked by DC1 | - |

**Sheet: Links**

| ID | From | To | Type | Provider / circuit | Speed | Notes |
|---|---|---|---|---|---|---|
| L-01 | Studio FW1 wan1 | CPTC Spearman | Fiber internet | CPTC CPTC-FB-20417 | 200/200 | Primary internet. 203.0.113.64/29 |
| L-02 | Studio FW1 wan2 | NorthPlains Airlink | Fixed wireless internet | NPA-2291 loc A | 50/10 | Backup internet. 198.51.100.32/30 |
| L-03 | SW1 47-48 | SW2 23-24 | 2 x Cat6, LACP | own | 2 x 1G | Either cable can carry it |
| L-04 | Studio STL-1 | FM tower STL-2 | 11 GHz microwave, one hop, 11 mi | own (STL-A) | 150M | Main FM feed |
| L-05 | FW1 to-fmt | FW2 to-studio | IPsec VPN over internet | own (STL-B) | - | Backup FM feed |
| L-06 | FM tower FW2 wan | NorthPlains Airlink | Fixed wireless internet | NPA-2291 loc B | 25/10 | 198.51.100.128/30 |
| L-07 | Studio PTP-AM1 | AM site PTP-AM2 | 5 GHz radio, one hop, 2 mi | own | 100M | AM feed. No backup |
| L-08 | PBX1 | CPTC Spearman | 2 copper lines | 806-555-0131, -0132 | - | Phones |
| L-09 | RC-FMT | CPTC Spearman | 1 copper line | 806-555-0148 | - | Dial in to FM remote control |

**Sheet: Applications**

| ID | Application | What it does for us | Runs on | Data lives | Owner | Support | Needs internet? |
|---|---|---|---|---|---|---|---|
| A-01 | AirCart playout | Puts both stations on the air | PLAY-A, PLAY-B | NAS1 \\audio | Christian | AirCart support | No |
| A-02 | Studio mixing | Boards and mix engines | ENG-A/B, SURF-A/B | in the boxes | Christian | Tallgrass dealer | No |
| A-03 | FM program feed | Studio to FM tower | CODEC-S1 &gt; CODEC-T1 | - | Ethan | Ethan | No (backup path does) |
| A-04 | AM program feed | Studio to AM site | CODEC-S2 &gt; CODEC-T2 | - | Ethan | Ethan | No |
| A-05 | EAS | Emergency alerts, both stations | ENDEC1 | - | Homer | Ethan | For CAP alerts only |
| A-06 | Web stream | 104.3 online | STREAM1, Bluestem Streams | cloud | Christian | Bluestem | Yes |
| A-07 | SpotLedger | Traffic logs and billing | TRAF1 | TRAF1 SQL | Lori | SpotLedger support | No |
| A-08 | Transmitter control | Readings, on/off, power | TXMON1, RC-FMT, RC-AMT | - | Homer | Ethan | No |
| A-09 | Phones | Office and request line | PBX1 | - | Lori | Ethan | No |
| A-10 | News files | N: drive, scripts and cuts | NAS1 \\news | NAS1 | Ngozi | Ethan | No |
| A-11 | Email and office apps | Microsoft 365 | cloud | cloud | Luz | Ethan | Yes |
| A-12 | Logins and names | Domain, DNS, DHCP, RADIUS, time | DC1 | DC1 | Ethan | Ethan | No |
| A-13 | Backups | Nightly and weekly copies | BKP1 | NAS2 + cloud | Ethan | Ethan | For cloud copy |
| A-14 | Air check logger | Records both stations | LOGGER | LOGGER | Christian | Ethan | No |
| A-15 | Remote access | SSL VPN from home or road | FW1 + DC1 | - | Ethan | Ethan | Yes |
| A-16 | Wire service | News wire, browser | cloud | cloud | Ngozi | wire vendor | Yes |

**Sheet: Depends on**

| App | Needs | Why |
|---|---|---|
| A-01 | NAS1 | Library |
| A-01 | LIC1 | License check |
| A-01 | ENG-A | Audio goes to the board |
| A-01 | SW1 | Network |
| A-02 | SW1, SW2 | Network audio |
| A-03 | ENG-A, ENDEC1, CODEC-S1 | Air chain |
| A-03 | SW1, FW1, STL-A or STL-B | Path to tower |
| A-03 | FW2, SW3, CODEC-T1, PROC-FM, TX-FM | Tower end |
| A-04 | ENG-A, ENDEC1, CODEC-S2, SW1, FW1, AM link | Path to AM |
| A-04 | CODEC-T2, TX-AM | AM end |
| A-05 | Internet | CAP polling |
| A-06 | STREAM1, internet | Feed to stream host |
| A-07 | TRAF1, HV1, NAS1 | Server and disks |
| A-07 | DC1 | Login |
| A-08 | TXMON1, STL-A or STL-B | FM readings |
| A-08 | AM link | AM readings |
| A-09 | PBX1, copper lines | Phones |
| A-10 | NAS1, DC1 | Files and login |
| A-11 | Internet | Cloud |
| A-12 | HV1 | DC1 runs there |
| A-13 | BKP1, NAS2, internet | Backups |
| A-14 | LOGGER, SW1 | Recording |
| A-15 | FW1, DC1, internet | VPN login |
| A-16 | Internet | Cloud |

**Sheet: What backs up what**

| Thing | Normal | Backup | How it switches | What the backup does NOT cover | Last tested |
|---|---|---|---|---|---|
| Studio internet | CPTC fiber, WAN1 | NorthPlains Airlink, WAN2 | FW1 switches by itself |   | 2024-11 |
| FM program feed | STL-A microwave | STL-B, codec over VPN | FW1 and FW2 switch by themselves, about 12 sec |   | 2026-02-10 |
| FM dead air | Studio program | EMRG-T player at tower | CODEC-T1 closes contact 1 after 10 sec |   | 2025-12-22 |
| AM program feed | AM link | none | - | All of it |   |
| AirCart | PLAY-A | PLAY-B | AirCart takeover, automatic |   | 2026-01-15 |
| Music and spot library | NAS1 | Copy on PLAY-B, copy on NAS2, cloud | PLAY-B uses its own |   | 2026-01-15 |
| Servers (VM disks) | NAS1 / HV1 disk | NAS2, weekly | Restore by hand |   | 2025-09 |
| SW1 to SW2 | Port 47 | Port 48 | LACP, automatic |   | 2025-09 |
| Studio power | Xcel | Generator | Transfer switch, about 12 sec. UPS-A and UPS-B both on panel EM |   | 2026-02-28 |
| FM transmitter control | TXMON / RC-FMT over STL | Dial in 806-555-0148 | By hand |   | 2024-08 |
| Phones | PBX1 on battery box | Plain phone on either copper line | By hand |   | 2025-06 |

**Sheet: Power**

| Breaker / source | Outlet | UPS | Feeds | On generator? | Runtime on battery |
|---|---|---|---|---|---|
| MDP-10 &gt; transfer switch &gt; EM | - | - | Panel EM | Yes |   |
| EM-7 | R-RK1 | UPS-A | SW1, FW1, HV1 (1 of 2), NAS1, PLAY-A, ENG-A, SURF-A, CODEC-S1, CODEC-S2, ENDEC1 | Yes | 14 min |
| EM-9 | R-RK2 | UPS-B | HV1 (2 of 2), NAS2, PLAY-B, STL-1, PTP-AM1, LOGGER, STREAM1 | Yes | 26 min |
| EM-5 | phone closet C4 | PBX battery box for PBX1 only | CPTC ONT, Airlink brick, PBX1 | Yes | PBX 2 hr |
| EM-11 | newsroom closet N3 | none | SW2, ENG-B | Yes | 0 |
| EM-13, 15 | - | none | Rack room AC | Yes | 0 |
| FM tower panel | - | tower UPS | FM tower rack | Yes, propane | 10 min |
| AM site panel | - | AM UPS | RC-AMT, CODEC-T2, PTP-AM2 | No | 15 min |

**Sheet: Power-up**

| Step | Turn on / check | Wait for | Who |
|---|---|---|---|
| 1 | Power is steady, UPS-A and UPS-B on | Green lights on both | Homer |
| 2 | SW1, then SW2 | About 4 min, port lights | Homer |
| 3 | FW1 | About 3 min | Homer |
| 4 | HV1. DC1 starts by itself off HV1's own disk | About 8 min. DC1 answers ping 10.20.20.10 | Ethan |
| 5 | NAS1 and NAS2 | About 5 min | Ethan |
| 6 | LIC1, TRAF1, BKP1, TXMON1 start by themselves once NAS1 is up | About 10 min | Ethan |
| 7 | ENG-A, SURF-A, then ENG-B, SURF-B | Meters move | Christian |
| 8 | PLAY-A, then PLAY-B | AirCart opens, library shows | Christian |
| 9 | ENDEC1, CODEC-S1, CODEC-S2, STREAM1, LOGGER | Codecs show green | Ethan |
| 10 | Check FM and AM off the air on a real radio | Audio on both | Christian |
| 11 | PBX1, desk PCs, printers |   | Lori |

## HDB-Drawings\_RevC.pdf

[Open the file](inputs/HDB-Drawings_RevC.pdf) · PDF, 18 KB

```
--- page 1 of 5 ---
Sites and outside lines
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: E. Burke     2026-03-13
Not to scale. Checked against ports 3/12.
SHEET
N-1
REV
C
STUDIO, 318 Main St
FM TOWER, CR 22 (11 mi NW)
AM SITE, FM 760 (2 mi)
FW1
FortiGate 60F
10.20.x.1
SW1
core switch
STL-1
roof
10.20.70.3
PTP-AM1
roof
10.22.30.3
CODEC-S1 / S2
FM feed, AM feed
PBX1
phones
STL-2
10.20.70.6
FW2
FortiGate 40F
10.21.30.1
RC-FMT
remote control
CODEC-T1
TX-FM 104.3
EMRG-T backup
PTP-AM2
10.22.30.4
CODEC-T2
TX-AM 1310
RC-AMT
CPTC
fiber internet, Spearman
NorthPlains Airlink
wireless internet
L-01  WAN1 fiber, CPTC-FB-20417
L-02  WAN2 backup
L-04  STL-A microwave, 11 GHz, one hop
L-06  tower internet
L-07  AM link, 5 GHz, one hop
CPTC copper
3 lines
L-09  dial-in -0148
L-08
L-05  STL-B, VPN over internet, backup FM feed
What backs up what
Internet: WAN1 fiber, then WAN2 Airlink. FW1 switches by itself.
FM feed: STL-A microwave, then STL-B over the internet. Switches by itself, 12 sec.
FM dead air: EMRG-T player at the tower.
AM feed: no backup.
Phones: PBX1 on battery, plain phone on copper.
Lines: solid = main, dashed = backup or internet, dotted = copper

--- page 2 of 5 ---
Studio racks and switch ports
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: E. Burke     2026-03-13
Not to scale. Checked against ports 3/12.
SHEET
N-2
REV
C
RACK A
FW1
U1
SW1
U3
HV1
U10
NAS1
U14
PLAY-A
U20
ENG-A
U24
CODEC-S1
U27
CODEC-S2
U28
ENDEC1
U30
UPS-A
U40
RACK B
NAS2
U14
PLAY-B
U20
LOGGER
U22
STREAM1
U23
UPS-B
U40
SW1, rack A
Port
Connected to
VLAN(s)
1
FW1 internal1
10,20,30,50,60,70,80 trunk
2
-
10
3
HV1 vmnic0
20
4
HV1 vmnic1
20
5
NAS1
20
6
NAS2
20
7
STL-1 radio
70
8
PTP-AM1 radio
80
9
PLAY-A control
30
10
PLAY-A audio
30
11
ENG-A
30
12
CODEC-S1
30
13
CODEC-S2
30
14
PLAY-B
30
15
ENDEC1
30
16
SURF-A
30
17
LOGGER
30
18
STREAM1
30
19
PBX1
50
20
UPS-A
20
21
UPS-B
20
22
-
10
23
-
10
24
AP-LOBBY
10,60 trunk
25
PC-LUZ
10
26
PC-LORI
10
27
PC-VIK
10
28
PC-PROD
10
29
-
10
30
PC-STA
10
31
PRN-FRONT
10
32-46
-
10
47
SW2 port 23
10,20,30,50,60 trunk
48
SW2 port 24
10,20,30,50,60 trunk
SW2, newsroom closet
Port
Connected to
VLAN(s)
1
PC-NEWS1
10
3
PC-CHRIS
10
5
PC-NEWS2
10
6
PC-WEI
10
7
ENG-B
30
8
SURF-B
30
10
AP-NEWS
10,60 trunk
12
PRN-NEWS
10
2, 4, 9, 11, 13-22
-
10
23
SW1 port 47
10,20,30,50,60 trunk
24
SW1 port 48
10,20,30,50,60 trunk
SW3, FM tower
Port
Connected to
VLAN(s)
1
FW2 lan1
1
2
CODEC-T1
1
3
PROC-FM
1
4
TX-FM
1
5
RC-FMT
1
6-8
-
1
SW1 to SW2: two Cat6 cables, ports 47/48 to 23/24, LACP. Either one carries it all.

--- page 3 of 5 ---
VLANs and addresses
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: E. Burke     2026-03-13
Not to scale. Checked against ports 3/12.
SHEET
N-3
REV
C
FW1
wan1 203.0.113.66   wan2 198.51.100.34
gateway .1 on every VLAN
CPTC fiber
gw 203.0.113.65
Airlink
gw 198.51.100.33
VLAN 10 OFFICE
10.20.10.0/24
PCs (DHCP)
PRN-FRONT .20
PRN-NEWS .21
AP-LOBBY .8
AP-NEWS .9
VLAN 20 SERVERS
10.20.20.0/24
SW1 .2   SW2 .3
HV1 .5
NAS1 .6   NAS2 .7
DC1 .10
LIC1 .11
TRAF1 .12
BKP1 .13
TXMON1 .14
UPS-A .21  UPS-B .22
VLAN 30 AIR
10.20.30.0/24
PLAY-A .11   PLAY-B .12
ENG-A .15   ENG-B .16
SURF-A .17   SURF-B .18
CODEC-S1 .21
CODEC-S2 .22
LOGGER .25
STREAM1 .26
ENDEC1 .31
VLAN 50 VOICE
10.20.50.0/24
PBX1 .5
VLAN 60 GUEST
10.20.60.0/24
Visitor wifi .50-.199
VLAN 70 STL-FM
10.20.70.0/29
FW1 .1   FW2 .2
STL-1 .3
STL-2 .6
VLAN 80 STL-AM
10.22.30.0/24
PTP-AM1 .3  PTP-AM2 .4
CODEC-T2 .21
RC-AMT .31
TX-AM .40
FW2, FM tower
FMT LAN 10.21.30.0/24
CODEC-T1 .21  RC-FMT .31
TX-FM .40  PROC-FM .41
STL-A
VPN to-fmt (STL-B)
Way out to the internet
VLANs 10, 20, 30: WAN1, then WAN2 if WAN1 is down.
VLAN 60 guests: WAN1 only.
VLANs 50, 70, 80: none.
Remote staff come in on the SSL VPN and are checked against DC1.

--- page 4 of 5 ---
Applications and what they lean on
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: E. Burke     2026-03-13
Not to scale. Checked against ports 3/12.
SHEET
N-4
REV
C
APPLICATIONS
APPLICATIONS
RUNS ON
LEANS ON
A-01 AirCart playout
A-02 Studio mixing
A-03 FM program feed
A-04 AM program feed
A-05 EAS
A-06 Web stream
A-07 SpotLedger
A-08 Transmitter control
A-09 Phones
A-10 News files
A-11 Email and office
A-12 Logins and names
A-13 Backups
A-14 Logger
A-15 Remote access
PLAY-A / PLAY-B
ENG-A/B, SURF-A/B
CODEC-S1 > T1
CODEC-S2 > T2
ENDEC1
STREAM1
TRAF1
TXMON1, RC-FMT, RC-AMT
PBX1
NAS1 \news
DC1
BKP1
LOGGER
NAS1
NAS2
HV1
LIC1
SW1 / FW1
STL-A / STL-B
Internet (WAN1, WAN2)
Copper lines
Microsoft 365
VM on HV1

--- page 5 of 5 ---
Studio power
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: E. Burke     2026-03-13
Not to scale. Checked against ports 3/12.
SHEET
N-5
REV
C
Xcel
transformer
Generator
22 kW natural gas
MDP
200 A
Transfer switch
about 12 sec
Panel EM
on generator
MDP-10
UPS-A
R-RK1
14 min
EM-7
SW1, FW1, HV1 (1 of 2), NAS1, PLAY-A, ENG-A, SURF-A,
CODEC-S1, CODEC-S2, ENDEC1
UPS-B
R-RK2
26 min
EM-9
HV1 (2 of 2), NAS2, PLAY-B, STL-1, PTP-AM1,
LOGGER, STREAM1
Phone closet C4
battery box, PBX only
EM-5
CPTC ONT, Airlink brick, PBX1
Newsroom closet N3
no UPS
EM-11
SW2, ENG-B
Rack room AC
no UPS
EM-13/15
30 A
Everything in the racks is on the generator.
FM tower: own propane generator. AM site: no generator, 15 min UPS.
Both UPS units are network managed, 10.20.20.21 and .22.
```

## changes\_2026.csv

[Open the file](inputs/changes_2026.csv) · CSV table, 6 KB

| Ticket | Opened | Done | Status | Asked by | Done by | What | Notes |
|---|---|---|---|---|---|---|---|
| HDB-26-001 | 2026-01-06 | 2026-01-06 | Closed | Lori | Ethan | Front desk PC won't print | Reinstalled driver for PRN-FRONT. |
| HDB-26-002 | 2026-01-14 | 2026-01-15 | Closed | Christian | Ethan | Studio A mouse/keyboard dead | Replaced USB extender in Studio A. |
| HDB-26-003 | 2026-02-04 | 2026-02-10 | Closed | Luz | Ethan | Yearly backup STL check | Pulled the STL radio at the studio. Tower switched to the VPN in about 12 seconds, audio ok, left it 10 min, plugged radio back in. Good. |
| HDB-26-004 | 2026-02-20 | 2026-02-21 | Closed | Homer | Ethan | Ice storm, everything down Friday night | Power off at the studio most of the night, gen froze up. Brought rack up from dead Saturday 6:30 am following the power-up sheet. No trouble. Gen line since heat taped. |
| HDB-26-005 | 2026-03-02 | 2026-03-02 | Closed | Ngozi | Ethan | News PC2 slow | More RAM. |
| HDB-26-006 | 2026-03-10 | 2026-03-12 | Closed | Ethan | Ethan | Label and clean up SW1/SW2 ports | Relabeled, removed dead patch cords, saved both. Redoing blueprint from this, Rev C. |
| HDB-26-007 | 2026-03-13 | 2026-03-13 | Closed | Luz | Ethan | Blueprint Rev C | Issued. |
| HDB-26-008 | 2026-03-30 | 2026-03-31 | Closed | Christian | Ethan | New stream host | Moved web stream from Bluestem Streams to Headwater Streaming. New ingest address 192.0.2.200. Bluestem cancelled. |
| HDB-26-009 | 2026-04-06 | 2026-04-14 | Closed | Lori | Ethan | New phones | Hosted phones from Red River Voice in. 10 desk sets, VLAN 50. Numbers ported 4/14. PBX1 unplugged and on the shelf. Port 19 shut. |
| HDB-26-010 | 2026-04-20 | 2026-04-22 | Closed | Homer | Homer | Rack room + phone closet electrical | Electrician put in the new panel (LP-2) for the remodel and moved some outlets around. Passed inspection 4/22. Rack stayed up the whole time on the UPSs. |
| HDB-26-011 | 2026-04-28 | 2026-04-28 | Closed | Ngozi | Ethan | Newsroom desks moved | PC-NEWS2 went from SW2 port 5 to port 9. |
| HDB-26-012 | 2026-05-11 | 2026-05-19 | Closed | Christian | Ethan | PLAY-B bad motherboard | Converted the old PLAY-B PC to a VM on HV1 5/19, lives on HV1's own disk. Set HV1 ports 3 and 4 to trunk so it can reach the air VLAN, ESXi tagged to match. Port 14 shut. Tried a takeover, worked. |
| HDB-26-013 | 2026-05-26 | 2026-05-27 | Closed | Vikram | Ethan | Wifi bad in lobby | Moved AP-LOBBY to ceiling. No port change. |
| HDB-26-014 | 2026-06-01 | 2026-06-09 | Closed | Christian | Ethan | FM STL dropping out every evening | New 120 ft bins at Overland Grain are right in the path. Hung a relay on top of the Overland elevator 6/9, so now studio &gt; elevator &gt; tower. Two new radios up there (A2/B1), re-aimed the old ones. NorthPlains let us use their cabinet. Signal is better than it ever was. |
| HDB-26-015 | 2026-06-09 | 2026-06-09 | Closed | Homer | Ethan | Camera at FM tower | While up there: CAM-FMT on SW3 port 6, 10.21.30.50. |
| HDB-26-016 | 2026-06-22 | 2026-06-22 | Closed | Lori | Ethan | Reset SpotLedger password |   |
| HDB-26-017 | 2026-07-08 | 2026-07-14 | Closed | Ethan | Ethan | NAS2 dead | Two drives went in the same week. Not worth fixing. Pointed all BKP1 jobs at NAS1 for now, plenty of room. Port 6 shut. NAS2 to recycling. |
| HDB-26-018 | 2026-07-15 | 2026-07-21 | Closed | Lori | Ethan | Front desk PC replaced | New PC-LORI, same port. |
| HDB-26-019 | 2026-07-20 | 2026-07-31 | Closed | Lori | Lori | Phone bill | Found three old CPTC copper lines still on the bill, \$141 a month. Nobody knew what they were for so I cancelled them. Off as of 7/31. |
| HDB-26-020 | 2026-08-03 | 2026-08-11 | Closed | Christian | Ethan | HV1 disk full, PLAY-B complaining | Moved DC1 off HV1's own disk over to the NAS with the other VMs to give PLAY-B some room. 15 min downtime Tuesday night 8/11. No more warnings. |
| HDB-26-021 | 2026-08-18 | 2026-08-18 | Closed | Luz | Ethan | Internet out about 1:50 to 3:40 pm | CPTC had a card go bad at their Spearman office. FW1 never switched over so I pulled the fiber to force it. Airlink had no internet either. Both came back around 3:40. FM and AM fine. Phones and stream down the whole time. |
| HDB-26-022 | 2026-08-24 | 2026-08-25 | Closed | Ngozi | Ethan | Newsroom wifi | New AP-NEWS (old one died). SW2 port 10. |
| HDB-26-023 | 2026-08-24 | 2026-08-27 | Closed | Wei | Ethan | Football field kit | CODEC-RX in rack A, SW1 port 22. Field unit calls us at 203.0.113.66 port 9000. Tested from the stadium. |
| HDB-26-024 | 2026-09-01 | 2026-09-02 | Closed | Homer | Homer | AC in rack room | Filter. 74 degrees. |
| HDB-26-025 | 2026-09-08 | 2026-09-15 | Closed | Ethan | Ethan | Split studio audio onto its own VLAN | VLAN 40 AUDIO, 10.20.40.0/24. Last octet stays the same on everything. SW1 ports 10-13, 16-18, 22, trunks to FW1 / SW2 / HV1, multicast querier on SW1. SW2 ports 7-8. FW1 rules. PLAY-B audio card too. Done 9/15 after the 4 pm break, both studios good, clicks are gone. |
| HDB-26-026 | 2026-09-08 | 2026-09-15 | Closed | Ethan | Ethan | EAS box to VLAN 40 | With the rest of it, see 025. |
| HDB-26-027 | 2026-09-17 | 2026-09-17 | Closed | Vikram | Ethan | Vikram's monitor |   |
| HDB-26-028 | 2026-09-21 |   | Approved | Luz | Ethan | Satellite internet to replace Airlink at the studio | Luz approved. Kit came in, box is in Luz's office. Goes on WAN2 in place of Airlink. Target week of 11/16. |
| HDB-26-029 | 2026-09-24 | 2026-09-24 | Closed | Christian | Ethan | Logger missing Tuesday hours | Logger clock was off. Fixed NTP. |
| HDB-26-030 | 2026-10-01 |   | Scheduled | Homer | Homer | UPS-A batteries | UPS-A failed its self test. New packs are here. Sat 10/24 6:00 am, Homer. Shut HV1 and NAS1 down clean, kill both UPSs so it's all dark, swap packs, then bring the rack back up by the power-up sheet. Should be 20 min. Christian to run the FM off the tower player while it's down. |
| HDB-26-031 | 2026-10-02 |   | Open | Christian | Ethan | Would like PLAY-B back on real hardware | Quote requested. Nothing ordered. |
| HDB-26-032 | 2026-10-05 | 2026-10-08 | Closed | Luz | Ethan | Pull configs, walk the racks | For blueprint Rev D. Switches, firewalls, HV1/NAS1 by Ethan. Power and sites by Homer. |

## fw1\_studio\_2026-10-06.txt

[Open the file](inputs/fw1_studio_2026-10-06.txt) · text, 17 KB

```
FW1-STUDIO # show full-configuration is too long, sections only - EB

#config-version=FGT60F-7.2.8-FW-build1639-240313:opmode=0:vdom=0:user=eburke
#saved 2026-10-06 11:02

config system global
    set hostname "FW1-STUDIO"
    set timezone "US/Central"
end

config system interface
    edit "wan1"
        set ip 203.0.113.66 255.255.255.248
        set allowaccess ping
        set alias "CPTC fiber"
    next
    edit "wan2"
        set ip 198.51.100.34 255.255.255.252
        set allowaccess ping
        set alias "NorthPlains Airlink"
    next
    edit "internal1"
        set alias "SW1 trunk"
    next
    edit "vlan10"
        set ip 10.20.10.1 255.255.255.0
        set allowaccess ping
        set alias "OFFICE"
        set dhcp-relay-service enable
        set dhcp-relay-ip "10.20.20.10"
        set interface "internal1"
        set vlanid 10
    next
    edit "vlan20"
        set ip 10.20.20.1 255.255.255.0
        set allowaccess ping https ssh
        set alias "SERVERS"
        set interface "internal1"
        set vlanid 20
    next
    edit "vlan30"
        set ip 10.20.30.1 255.255.255.0
        set allowaccess ping
        set alias "AIR"
        set interface "internal1"
        set vlanid 30
    next
    edit "vlan40"
        set ip 10.20.40.1 255.255.255.0
        set allowaccess ping
        set alias "AUDIO"
        set interface "internal1"
        set vlanid 40
    next
    edit "vlan50"
        set ip 10.20.50.1 255.255.255.0
        set allowaccess ping
        set alias "VOICE"
        set dhcp-relay-service enable
        set dhcp-relay-ip "10.20.20.10"
        set interface "internal1"
        set vlanid 50
    next
    edit "vlan60"
        set ip 10.20.60.1 255.255.255.0
        set allowaccess ping
        set alias "GUEST"
        set interface "internal1"
        set vlanid 60
    next
    edit "vlan70"
        set ip 10.20.70.1 255.255.255.248
        set allowaccess ping
        set alias "STL-FM"
        set interface "internal1"
        set vlanid 70
    next
    edit "vlan80"
        set ip 10.22.30.1 255.255.255.0
        set allowaccess ping
        set alias "STL-AM"
        set interface "internal1"
        set vlanid 80
    next
    edit "to-fmt"
        set type tunnel
        set interface "wan1"
    next
end

config system dns
    set primary 10.20.20.10
    set secondary 9.9.9.9
end

config system dhcp server
    edit 1
        set interface "vlan60"
        set default-gateway 10.20.60.1
        set netmask 255.255.255.0
        config ip-range
            edit 1
                set start-ip 10.20.60.50
                set end-ip 10.20.60.199
            next
        end
    next
end

config system link-monitor
    edit "wan1-mon"
        set srcintf "wan1"
        set server "203.0.113.65"
        set gateway-ip 203.0.113.65
        set failtime 5
        set recoverytime 5
        set update-static-route enable
    next
    edit "stl-mon"
        set srcintf "vlan70"
        set server "10.20.70.2"
        set gateway-ip 10.20.70.2
        set failtime 5
        set recoverytime 10
        set update-static-route enable
    next
end

config user radius
    edit "DC1-RADIUS"
        set server "10.20.20.10"
        set secret ENC <removed>
    next
end

config user group
    edit "remote-staff"
        set member "DC1-RADIUS"
    next
end

config vpn ssl settings
    set servercert "hdb-vpn"
    set tunnel-ip-pools "SSLVPN_10.20.99.0"
    set port 10443
    set source-interface "wan1"
    set default-portal "staff"
end

config vpn ipsec phase1-interface
    edit "to-fmt"
        set interface "wan1"
        set ike-version 2
        set peertype any
        set proposal aes256-sha256
        set dhgrp 14
        set remote-gw 198.51.100.130
        set psksecret ENC <removed>
    next
end

config vpn ipsec phase2-interface
    edit "to-fmt-p2"
        set phase1name "to-fmt"
        set proposal aes256-sha256
        set auto-negotiate enable
        set src-subnet 10.20.0.0 255.255.0.0
        set dst-subnet 10.21.30.0 255.255.255.0
    next
end

config firewall address
    edit "FMT-LAN"
        set subnet 10.21.30.0 255.255.255.0
    next
    edit "RC-FMT-BOX"
        set comment "FM remote control only"
        set subnet 10.21.30.31 255.255.255.255
    next
    edit "SSLVPN_10.20.99.0"
        set type iprange
        set start-ip 10.20.99.10
        set end-ip 10.20.99.20
    next
end

config firewall vip
    edit "FIELD-KIT"
        set comment "football, added 8/27, re-pointed 9/15"
        set extip 203.0.113.66
        set mappedip "10.20.40.23"
        set extintf "wan1"
        set portforward enable
        set protocol udp
        set extport 9000-9001
        set mappedport 9000-9001
    next
end

config firewall policy
    edit 1
        set name "office-out"
        set srcintf "vlan10"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 2
        set name "office-out-bk"
        set srcintf "vlan10"
        set dstintf "wan2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 3
        set name "servers-out"
        set srcintf "vlan20"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 4
        set name "servers-out-bk"
        set srcintf "vlan20"
        set dstintf "wan2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 5
        set name "air-out"
        set srcintf "vlan30"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 6
        set name "air-out-bk"
        set srcintf "vlan30"
        set dstintf "wan2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 7
        set name "guest-out"
        set srcintf "vlan60"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 12
        set name "voice-out"
        set srcintf "vlan50"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 14
        set name "office-to-servers"
        set srcintf "vlan10"
        set dstintf "vlan20"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 15
        set name "office-to-air"
        set srcintf "vlan10"
        set dstintf "vlan30"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 16
        set name "air-to-servers"
        set srcintf "vlan30"
        set dstintf "vlan20"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 17
        set name "servers-to-air"
        set srcintf "vlan20"
        set dstintf "vlan30"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 18
        set name "voice-dhcp"
        set srcintf "vlan50"
        set dstintf "vlan20"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "DHCP"
    next
    edit 20
        set name "txmon-fm"
        set srcintf "vlan20"
        set dstintf "vlan70"
        set action accept
        set srcaddr "all"
        set dstaddr "FMT-LAN"
        set schedule "always"
        set service "ALL"
    next
    edit 21
        set name "txmon-fm-bk"
        set srcintf "vlan20"
        set dstintf "to-fmt"
        set action accept
        set srcaddr "all"
        set dstaddr "FMT-LAN"
        set schedule "always"
        set service "ALL"
    next
    edit 22
        set name "txmon-am"
        set srcintf "vlan20"
        set dstintf "vlan80"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 23
        set name "fm-back"
        set srcintf "vlan70"
        set dstintf "vlan20"
        set action accept
        set srcaddr "FMT-LAN"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 24
        set name "fm-back-bk"
        set srcintf "to-fmt"
        set dstintf "vlan20"
        set action accept
        set srcaddr "FMT-LAN"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 30
        set name "field-kit-in"
        set srcintf "wan1"
        set dstintf "vlan40"
        set action accept
        set srcaddr "all"
        set dstaddr "FIELD-KIT"
        set schedule "always"
        set service "ALL"
    next
    edit 31
        set name "audio-out"
        set srcintf "vlan40"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 32
        set name "audio-to-fm"
        set srcintf "vlan40"
        set dstintf "vlan70"
        set action accept
        set srcaddr "all"
        set dstaddr "FMT-LAN"
        set schedule "always"
        set service "ALL"
    next
    edit 33
        set name "audio-to-fm-bk"
        set srcintf "vlan40"
        set dstintf "to-fmt"
        set action accept
        set srcaddr "all"
        set dstaddr "FMT-LAN"
        set schedule "always"
        set service "ALL"
    next
    edit 34
        set name "audio-to-am"
        set srcintf "vlan40"
        set dstintf "vlan80"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 35
        set name "audio-to-servers"
        set srcintf "vlan40"
        set dstintf "vlan20"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 36
        set name "office-to-audio"
        set srcintf "vlan10"
        set dstintf "vlan40"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 40
        set name "remote-staff"
        set srcintf "ssl.root"
        set dstintf "vlan20"
        set action accept
        set srcaddr "SSLVPN_10.20.99.0"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set groups "remote-staff"
    next
    edit 41
        set name "remote-tx"
        set srcintf "ssl.root"
        set dstintf "vlan70"
        set action accept
        set srcaddr "SSLVPN_10.20.99.0"
        set dstaddr "RC-FMT-BOX"
        set schedule "always"
        set service "HTTPS"
        set groups "remote-staff"
    next
end

config router static
    edit 1
        set gateway 203.0.113.65
        set device "wan1"
    next
    edit 2
        set gateway 198.51.100.33
        set distance 20
        set device "wan2"
    next
    edit 3
        set dst 10.21.30.0 255.255.255.0
        set gateway 10.20.70.2
        set device "vlan70"
    next
    edit 4
        set dst 10.21.30.0 255.255.255.0
        set distance 20
        set device "to-fmt"
    next
    edit 5
        set dst 10.21.30.0 255.255.255.0
        set distance 254
        set blackhole enable
    next
end

FW1-STUDIO # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       * - candidate default

Routing table for VRF=0
S*      0.0.0.0/0 [10/0] via 203.0.113.65, wan1, [1/0]
C       10.20.10.0/24 is directly connected, vlan10
C       10.20.20.0/24 is directly connected, vlan20
C       10.20.30.0/24 is directly connected, vlan30
C       10.20.40.0/24 is directly connected, vlan40
C       10.20.50.0/24 is directly connected, vlan50
C       10.20.60.0/24 is directly connected, vlan60
C       10.20.70.0/29 is directly connected, vlan70
C       10.22.30.0/24 is directly connected, vlan80
S       10.21.30.0/24 [10/0] via 10.20.70.2, vlan70, [1/0]
C       198.51.100.32/30 is directly connected, wan2
C       203.0.113.64/29 is directly connected, wan1

FW1-STUDIO # diagnose sys link-monitor status
Link Monitor: wan1-mon, Status: alive, Server num(1), HA state: local(alive), shared(alive)
Flags=0x1 init, Create time: Sat Feb 21 06:41:08 2026
Source interface: wan1 (5)
Gateway: 203.0.113.65
Interval: 500 ms
  Peer: 203.0.113.65(203.0.113.65)
        Source IP(203.0.113.66)
        Route: 203.0.113.66->203.0.113.65/32, gwy(203.0.113.65)
        protocol: ping, state: alive
              Latency(Min/Max/Avg): 0.611/1.902/0.874 ms
              Number of out-of-sequence packets: 0
              Fail Times(0/5)

Link Monitor: stl-mon, Status: alive, Server num(1), HA state: local(alive), shared(alive)
Flags=0x1 init, Create time: Sat Feb 21 06:41:08 2026
Source interface: vlan70 (17)
Gateway: 10.20.70.2
Interval: 500 ms
  Peer: 10.20.70.2(10.20.70.2)
        Source IP(10.20.70.1)
        Route: 10.20.70.1->10.20.70.2/32, gwy(10.20.70.2)
        protocol: ping, state: alive
              Latency(Min/Max/Avg): 2.904/7.310/3.655 ms
              Number of out-of-sequence packets: 0
              Fail Times(0/5)

FW1-STUDIO # get vpn ipsec tunnel summary
'to-fmt' 198.51.100.130:0  selectors(total,up): 1/1  rx(pkt,err): 41207/0  tx(pkt,err): 41355/2

FW1-STUDIO # get system arp
Address           Age(min)   Hardware Addr      Interface
203.0.113.65      0          00:1f:45:8a:20:01  wan1
198.51.100.33     1          dc:2c:6e:41:0b:77  wan2
10.20.10.20       3          3c:d9:2b:a1:7e:05  vlan10
10.20.10.21       12         3c:d9:2b:c4:40:1b  vlan10
10.20.10.8        0          78:8a:20:5c:0e:44  vlan10
10.20.10.9        0          24:5a:4c:1a:d2:f8  vlan10
10.20.10.77       0          dc:a6:32:7e:19:c5  vlan10
10.20.10.101      0          f8:bc:12:33:01:a8  vlan10
10.20.10.104      1          f8:bc:12:33:01:c2  vlan10
10.20.10.107      0          f8:bc:12:33:02:f1  vlan10
10.20.10.109      2          f8:bc:12:33:03:17  vlan10
10.20.10.112      0          e4:b9:7a:11:7a:90  vlan10
10.20.10.113      4          f8:bc:12:33:03:42  vlan10
10.20.10.115      0          f8:bc:12:8d:04:11  vlan10
10.20.10.116      0          f8:bc:12:33:02:de  vlan10
10.20.10.122      0          e4:b9:7a:e0:72:4d  vlan10
10.20.20.2        0          00:c8:8b:4f:9a:00  vlan20
10.20.20.3        0          00:c8:8b:52:d4:17  vlan20
10.20.20.5        0          e4:43:4b:7a:1c:20  vlan20
10.20.20.6        0          3c:ec:ef:41:a5:d8  vlan20
10.20.20.10       0          00:0c:29:3b:77:e1  vlan20
10.20.20.11       0          00:0c:29:81:d0:4c  vlan20
10.20.20.12       0          00:0c:29:5e:a9:13  vlan20
10.20.20.13       0          00:0c:29:c2:0f:58  vlan20
10.20.20.14       0          00:0c:29:0a:64:b7  vlan20
10.20.20.21       0          00:c0:b7:d6:12:7a  vlan20
10.20.20.22       0          00:c0:b7:d6:13:91  vlan20
10.20.30.11       0          f8:bc:12:66:20:e1  vlan30
10.20.30.12       0          00:0c:29:f4:1b:92  vlan30
10.20.30.31       0          00:90:c2:27:e3:09  vlan30
10.20.40.11       0          a0:36:9f:0c:57:d2  vlan40
10.20.40.12       0          00:0c:29:f4:1b:9c  vlan40
10.20.40.15       0          00:50:c2:9e:10:14  vlan40
10.20.40.16       0          00:50:c2:9e:10:17  vlan40
10.20.40.17       0          00:50:c2:9e:22:31  vlan40
10.20.40.18       0          00:50:c2:9e:22:38  vlan40
10.20.40.21       0          00:30:de:44:0a:61  vlan40
10.20.40.22       0          00:30:de:44:0a:75  vlan40
10.20.40.23       0          00:30:de:45:c1:12  vlan40
10.20.40.25       0          f8:bc:12:51:aa:07  vlan40
10.20.40.26       0          f8:bc:12:8d:03:be  vlan40
10.20.50.101      0          80:5e:c0:2b:40:e1  vlan50
10.20.50.102      1          80:5e:c0:2b:41:06  vlan50
10.20.50.103      2          80:5e:c0:2b:41:2b  vlan50
10.20.50.104      3          80:5e:c0:2b:41:50  vlan50
10.20.50.105      0          80:5e:c0:2b:41:75  vlan50
10.20.50.106      1          80:5e:c0:2b:41:9a  vlan50
10.20.50.107      2          80:5e:c0:2b:41:bf  vlan50
10.20.50.108      3          80:5e:c0:2b:41:e4  vlan50
10.20.50.109      0          80:5e:c0:2b:42:09  vlan50
10.20.50.110      1          80:5e:c0:2b:42:2e  vlan50
10.20.70.2        0          74:78:a6:30:c1:0f  vlan70
10.20.70.3        0          00:04:f2:11:70:c3  vlan70
10.20.70.4        1          00:04:f2:11:70:c8  vlan70
10.20.70.5        1          00:04:f2:11:70:d1  vlan70
10.20.70.6        0          00:04:f2:11:70:da  vlan70
10.22.30.3        0          68:d7:9a:90:b2:1f  vlan80
10.22.30.4        0          68:d7:9a:90:b2:33  vlan80
10.22.30.21       0          00:30:de:44:0a:90  vlan80
10.22.30.31       0          00:60:e9:08:55:14  vlan80
10.22.30.40       2          00:60:e9:0b:10:a2  vlan80

FW1-STUDIO # exit
```

## hv1\_nas1\_2026-10-07.txt

[Open the file](inputs/hv1_nas1_2026-10-07.txt) · text, 7 KB

```
-- HV1, then NAS1, then the odds and ends off BKP1 and the AirCart boxes. Wed 10/7 EB --

login as: root
[root@hv1:~] vmware -vl
VMware ESXi 7.0.3 build-21930508
VMware ESXi 7.0 Update 3

[root@hv1:~] uptime
 14:02:11 up 228 days, 07:11:38, load average: 0.11, 0.12, 0.12

[root@hv1:~] esxcli network ip interface ipv4 get
Name  IPv4 Address  IPv4 Netmask   IPv4 Broadcast  Address Type  Gateway     DHCP DNS
----  ------------  -------------  --------------  ------------  ----------  --------
vmk0  10.20.20.5    255.255.255.0  10.20.20.255    STATIC        10.20.20.1     false

[root@hv1:~] esxcli network ip dns server list
   DNSServers: 10.20.20.10

[root@hv1:~] cat /etc/hosts
# Do not remove the following line, or various programs
# that require network functionality will fail.
127.0.0.1	localhost.localdomain localhost
::1		localhost.localdomain localhost
10.20.20.5	hv1.hackberry.lan hv1

[root@hv1:~] esxcfg-vswitch -l
Switch Name      Num Ports   Used Ports  Configured Ports  MTU     Uplinks
vSwitch0         2560        14          128               1500    vmnic0,vmnic1

  PortGroup Name        VLAN ID  Used Ports  Uplinks
  AUDIO                 40       1           vmnic0,vmnic1
  AIR                   30       1           vmnic0,vmnic1
  SERVERS               20       5           vmnic0,vmnic1
  Management Network    20       1           vmnic0,vmnic1

[root@hv1:~] esxcli storage nfs list
Volume Name  Host                Share              Accessible  Mounted  Read-Only   isPE  Hardware Acceleration
-----------  ------------------  -----------------  ----------  -------  ---------  -----  ---------------------
nas-vmstore  nas1.hackberry.lan  /mnt/tank/vmstore        true     true      false  false  Not Supported

[root@hv1:~] df -h
Filesystem   Size   Used Available Use% Mounted on
NFS          3.6T 260.6G      3.3T   7% /vmfs/volumes/nas-vmstore
VMFS-6     458.5G 430.4G     28.1G  94% /vmfs/volumes/datastore1
VMFSOS     119.8G   3.9G    115.9G   3% /vmfs/volumes/OSDATA-64b1f0aa-9d20c1e4-77d2-e4434b7a1c20

[root@hv1:~] vim-cmd vmsvc/getallvms
Vmid   Name     File                                   Guest OS                  Version   Annotation
3      LIC1     [nas-vmstore] LIC1/LIC1.vmx            windows2019srv_64Guest    vmx-17
4      TRAF1    [nas-vmstore] TRAF1/TRAF1.vmx          windows2019srv_64Guest    vmx-17
5      BKP1     [nas-vmstore] BKP1/BKP1.vmx            windows2019srv_64Guest    vmx-17
7      TXMON1   [datastore1] TXMON1/TXMON1.vmx         ubuntu64Guest             vmx-17
11     PLAY-B   [datastore1] PLAY-B/PLAY-B.vmx         windows9_64Guest          vmx-17    P2V 5/19
14     DC1      [nas-vmstore] DC1/DC1.vmx              windows2019srv_64Guest    vmx-17

[root@hv1:~] du -h -s /vmfs/volumes/nas-vmstore/* /vmfs/volumes/datastore1/*
34.2G   /vmfs/volumes/nas-vmstore/DC1
41.8G   /vmfs/volumes/nas-vmstore/LIC1
118.5G  /vmfs/volumes/nas-vmstore/TRAF1
66.0G   /vmfs/volumes/nas-vmstore/BKP1
18.7G   /vmfs/volumes/datastore1/TXMON1
409.9G  /vmfs/volumes/datastore1/PLAY-B

[root@hv1:~] vim-cmd hostsvc/autostartmanager/get_autostartseq | grep -E "key|startOrder|startDelay|startAction"
      key = 'vim.VirtualMachine:3',
      startOrder = 1,
      startDelay = 120,
      startAction = "PowerOn",
      key = 'vim.VirtualMachine:4',
      startOrder = 2,
      startDelay = 60,
      startAction = "PowerOn",
      key = 'vim.VirtualMachine:5',
      startOrder = 3,
      startDelay = 60,
      startAction = "PowerOn",
      key = 'vim.VirtualMachine:7',
      startOrder = 4,
      startDelay = 30,
      startAction = "PowerOn",
      key = 'vim.VirtualMachine:11',
      startOrder = 5,
      startDelay = 30,
      startAction = "PowerOn",

[root@hv1:~] exit

===============================================================
admin@nas1[~]$ cat /etc/version
TrueNAS-SCALE-22.12.4.2

admin@nas1[~]$ zpool status tank
  pool: tank
 state: ONLINE
  scan: scrub repaired 0B in 03:41:17 with 0 errors on Sun Sep 27 03:41:19 2026
config:

        NAME        STATE     READ WRITE CKSUM
        tank        ONLINE       0     0     0
          raidz1-0  ONLINE       0     0     0
            sda2    ONLINE       0     0     0
            sdb2    ONLINE       0     0     0
            sdc2    ONLINE       0     0     0
            sdd2    ONLINE       0     0     0

errors: No known data errors

admin@nas1[~]$ zfs list -o name,used,avail,mountpoint
NAME            USED  AVAIL  MOUNTPOINT
tank           6.92T  3.31T  /mnt/tank
tank/audio     2.91T  3.31T  /mnt/tank/audio
tank/backup    3.41T  3.31T  /mnt/tank/backup
tank/news       361G  3.31T  /mnt/tank/news
tank/vmstore    261G  3.31T  /mnt/tank/vmstore

admin@nas1[~]$ cat /etc/exports
"/mnt/tank/vmstore"\
        10.20.20.5(sec=sys,rw,no_root_squash,no_subtree_check)

admin@nas1[~]$ testparm -s 2>/dev/null | grep -E "^\[|security|realm|path|valid"
[global]
        realm = HACKBERRY.LAN
        security = ADS
[audio]
        path = /mnt/tank/audio
        valid users = "HACKBERRY\air-staff"
[backup]
        path = /mnt/tank/backup
        valid users = "HACKBERRY\svc-backup"
[news]
        path = /mnt/tank/news
        valid users = "HACKBERRY\news-staff"

===============================================================
BKP1, job list copied out of the console 10/7

Job           What                         Goes to                      Runs            Cloud copy     Last result
------------  ---------------------------  ---------------------------  --------------  -------------  --------------------
TRAFFIC-DB    TRAF1 SQL (SpotLedger)       \\nas1\backup\traffic        nightly 23:30   yes, nightly   10/6 Success
VM-IMAGES     DC1 LIC1 TRAF1 BKP1 TXMON1   \\nas1\backup\vm             Sun 02:00       no             10/4 Success
AUDIO-LIB     \\nas1\audio                \\nas1\backup\audio          Sun 04:00       yes, weekly    10/4 Success
NEWS          \\nas1\news                 \\nas1\backup\news           nightly 01:00   yes, nightly   10/7 Success
PLAY-B        (not in any job)
Cloud bucket: hdb-offsite, versioned, 60 day

===============================================================
PLAY-A   C:\AirCart\aircart.ini  (PLAY-A, the desk PC under the Studio A counter... er, rack A now)
[Station]
Name=PLAY-A
Role=MAIN
RunAs=.\playsvc
[Library]
Path=\\nas1.hackberry.lan\audio
LocalCache=D:\CartCache
CacheHours=48
[License]
Server=lic1.hackberry.lan
GraceHours=72
[AudioNIC]
IP=10.20.40.11
Sources=multicast
[Partner]
Host=10.20.30.12
Takeover=auto

PLAY-B   C:\AirCart\aircart.ini
[Station]
Name=PLAY-B
Role=STANDBY
RunAs=HACKBERRY\playsvc
[Library]
Path=\\nas1.hackberry.lan\audio
LocalCache=
CacheHours=0
[License]
Server=lic1.hackberry.lan
GraceHours=72
[AudioNIC]
IP=10.20.40.12
Sources=multicast
[Partner]
Host=10.20.30.11
Takeover=auto
```

## path-tests\_2026-10-07.txt

[Open the file](inputs/path-tests_2026-10-07.txt) · text, 4 KB

```
PATH TESTS + DEVICE PAGES     Ethan Burke   Wed 10/7/2026
(typed up quick before I hit the road. numbers are straight off the screens)

---------------------------------------------------------------
1. TRACES.  Target is our stream host ingest, 192.0.2.200

from TRAF1 at the studio, normal path (fiber):
C:\>tracert 192.0.2.200
  1    <1 ms    <1 ms    <1 ms  10.20.20.1
  2     1 ms     1 ms     1 ms  203.0.113.65
  3     2 ms     1 ms     2 ms  xe-0-0-2.spr-co1.capplainstel.net [192.0.2.17]
  4     7 ms     7 ms     8 ms  ae1.ama-edge1.capplainstel.net [192.0.2.21]
  5    14 ms    14 ms    15 ms  192.0.2.94
  6    22 ms    21 ms    22 ms  192.0.2.200
Trace complete.

from FW1 sourced out wan2 (Airlink):
FW1-STUDIO # execute traceroute-options source 198.51.100.34
FW1-STUDIO # execute traceroute 192.0.2.200
traceroute to 192.0.2.200 (192.0.2.200), 32 hops max, 3 probe packets per hop, 84 byte packets
 1  198.51.100.33 <elev-rtr1.npairlink.net>  4.112 ms  3.870 ms  5.204 ms
 2  10.254.8.1  4.655 ms  4.590 ms  4.871 ms
 3  192.0.2.18 <ge-0-1-4.spr-co1.capplainstel.net>  6.020 ms  5.744 ms  6.318 ms
 4  192.0.2.21 <ae1.ama-edge1.capplainstel.net>  11.902 ms  12.044 ms  11.730 ms
 5  192.0.2.94  18.377 ms  18.201 ms  19.015 ms
 6  192.0.2.200  26.140 ms  25.866 ms  26.009 ms

from FW2 at the tower:
FW2-FMT # execute traceroute 192.0.2.200
traceroute to 192.0.2.200 (192.0.2.200), 32 hops max, 3 probe packets per hop, 84 byte packets
 1  198.51.100.129 <elev-rtr1.npairlink.net>  5.480 ms  5.102 ms  5.377 ms
 2  10.254.8.1  5.913 ms  5.870 ms  6.004 ms
 3  192.0.2.18 <ge-0-1-4.spr-co1.capplainstel.net>  7.341 ms  7.120 ms  7.288 ms
 4  192.0.2.21 <ae1.ama-edge1.capplainstel.net>  13.011 ms  12.871 ms  13.240 ms
 5  192.0.2.94  19.520 ms  19.337 ms  19.804 ms
 6  192.0.2.200  27.032 ms  26.911 ms  27.415 ms

---------------------------------------------------------------
2. STL-A RADIO PAGES (Ridgeback RB-11, all four on one page now)

unit   ip           where              far end   RSL dBm   uptime     supply
A1     10.20.70.3   studio roof        A2        -44.1     228d 6h    PoE
A2     10.20.70.4   relay, south side  A1        -43.8     118d 20h   PoE
B1     10.20.70.5   relay, north side  B2        -51.6     118d 20h   PoE
B2     10.20.70.6   FM tower           B1        -52.0     119d 23h   PoE

AM PTP pair: studio roof 10.22.30.3 <-> AM site 10.22.30.4, -55 / -56, link fine

---------------------------------------------------------------
3. UPS CARDS

UPS-A  10.20.20.21  Smart-UPS 1500 rackmount
   Status: On Line      Load: 61.0 %     Runtime remaining: 00:09:00
   Self test 10/01/2026: FAILED    Battery: REPLACE BATTERY (installed 08/2021)

UPS-B  10.20.20.22  Smart-UPS 1500 rackmount
   Status: On Line      Load: 27.0 %     Runtime remaining: 00:38:00
   Self test 10/01/2026: Passed    Battery: OK (installed 03/2025)

---------------------------------------------------------------
4. CODECS AND FRIENDS (Corvid IPC-200 web pages, IP setup screen)

unit        ip            gateway       sending to / getting from     state
CODEC-S1    10.20.40.21   10.20.40.1    -> 10.21.30.21 udp 5004       streaming, 100% packets
CODEC-S2    10.20.40.22   10.20.40.1    -> 10.22.30.21 udp 5004       streaming, 100% packets
CODEC-RX    10.20.40.23   10.20.40.1    listening 9000                idle (last call Fri 10/2 22:14)
CODEC-T1    10.21.30.21   10.21.30.1    <- 10.20.40.21                locked; on loss >10s: CLOSE CONTACT 1
CODEC-T2    10.22.30.21   10.22.30.1    <- 10.20.40.22                locked
each one has a single network jack.  config lives in the box, survives a power pull

ENDEC1      10.20.30.31   10.20.30.1    dns 10.20.20.10
   CAP poll: OK, last 10/07 13:51, via internet
   Receivers: RX1 LP-1 88.9 ok   RX2 LP-2 1440 ok   RX3 NOAA 162.550 ok
   Wiring: ENG-A AES out -> ENDEC1 -> CODEC-S1 / CODEC-S2 AES in, relay bypass if it loses power

STREAM1     10.20.40.26   10.20.40.1    -> 192.0.2.200 (Headwater Streaming)   connected

---------------------------------------------------------------
5. TRANSMITTER REMOTE CONTROLS (Lookout RC-8)

RC-FMT  10.21.30.31   Comm 1 IP: OK    Comm 2 MODEM: NO DIAL TONE  (since 08/01/2026 00:14)
RC-AMT  10.22.30.31   Comm 1 IP: OK    Comm 2 MODEM: not fitted
```

## power\_and\_site\_walk\_2026-10-08.docx

[Open the file](inputs/power_and_site_walk_2026-10-08.docx) · Word document, 38 KB

#### Power and site walk

Thursday 10/8/2026, Homer Murphy. For the blueprint. I opened every panel and followed every cord.

##### Panels at the studio

Main panel is MDP, 200A, off the Xcel transformer out back. MDP-10 goes to the transfer switch and that feeds panel EM. Generator is the 22 kW natural gas one on the pad. It picks up in about 12 seconds. MDP-12 goes to LP-2, the new one.

Panel EM (copied from the door)

| Breaker   | Amps | Label                      | What I found                                                                      |
|-----------|------|----------------------------|-----------------------------------------------------------------------------------|
| EM-1      | 20   | Studio A lights            | ok                                                                                |
| EM-2      | 20   | Studio A counter plugs     | Studio A desk PC, monitors                                                        |
| EM-4      | 20   | Hall + exit lights         | ok                                                                                |
| EM-5      | 20   | Phone closet               | Old label. C4 is not on this one any more. SPARE.                                 |
| EM-6      | 20   | Front desk                 | Lori PC, PRN-FRONT, Luz PC                                                        |
| EM-7      | 20   | Rack R-RK1                 | UPS-A plugs in here                                                               |
| EM-8      | 20   | Furnace / water heater ctl | ok                                                                                |
| EM-9      | 20   | Rack R-RK2                 | Label is old. Breaker is on but nothing is on it, checked with the tester. SPARE. |
| EM-10     | 20   | Studio B lights            | ok                                                                                |
| EM-11     | 20   | Newsroom closet            | Old label, nothing on it. SPARE.                                                  |
| EM-12     |      | blank                      |                                                                                   |
| EM-13, 15 | 30/2 | Rack room AC               | ok                                                                                |

Panel LP-2 (typed card, dated 4/22/26)

| Breaker | Amps | Label                 | What I found                        |
|---------|------|-----------------------|-------------------------------------|
| LP2-2   | 20   | Newsroom plugs N1, N2 | News PCs, TV, Christian, Wei        |
| LP2-4   | 20   | Break room            | fridge, coffee                      |
| LP2-6   | 20   | Sales / conference    | Vikram, conf room                   |
| LP2-8   | 20   | Newsroom closet N3    | SW2 and ENG-B, straight to the wall |
| LP2-10  | 20   | Production room       | Prod PC                             |
| LP2-12  | 20   | Outside plugs + sign  | sign is on a timer                  |
| LP2-14  | 20   | Rack room R-RK2       | UPS-B plugs in here                 |
| LP2-16  | 30/2 | Newsroom minisplit    | also LP2-18                         |
| LP2-20  | 20   | Copier, PRN-NEWS      | ok                                  |
| LP2-22  | 20   | Phone closet C4       | power strip on the board, see below |
| LP2-24  | 20   | spare                 |                                     |

##### What is plugged into what

| Plugged into                 | Stuff                                                                                                                                                |
|------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| UPS-A                        | SW1 (one cord), FW1, NAS1 (two cords, both here), HV1 left cord, PLAY-A, ENG-A, SURF-A, CODEC-S1, CODEC-S2, CODEC-RX, ENDEC1                         |
| UPS-B                        | HV1 right cord, power brick for the STL radio on the roof, power brick for the AM radio on the roof, LOGGER, STREAM1                                 |
| C4 strip, phone closet       | CPTC fiber box (the ONT), NorthPlains power brick for their dish. No UPS in there. The old battery box on the wall belonged to the PBX and is empty. |
| N3, newsroom closet          | SW2, ENG-B. No UPS.                                                                                                                                  |
| Power over the network cable | All the desk phones, both wifi units, SURF-B (off SW2)                                                                                               |

Second gray patch cable between SW1 and SW2: it comes out of SW1 port 48, goes up in the ceiling, and stops about where they took the wall out. Nobody has the other end.

Behind the newsroom TV: little black box about like a deck of cards, network cable to the wall, goes to SW2 port 19. No label, no tag. I left it alone.

##### Overland Grain elevator, 10/8 morning

Rode up with their guy. One gray cabinet on the headhouse roof, NorthPlains sticker on it. In it is their router, their switch, a battery unit, and our two power bricks for the relay radios, plugged in the same strip as their stuff. Dishes for all of it on the one mast. Elevator has no generator, the house power is whatever Xcel gives them. Their guy says they kill the headhouse power to work on the leg motor once or twice a year, usually after milo harvest, and they call NorthPlains when they do. They do not have our number.

##### FM tower, CR 22

Own propane generator, starts itself, ran it 10 min. 80% in the tank. Small UPS on the rack carries SW3, FW2, CODEC-T1, RC-FMT and the radio across the start. NorthPlains dish on the leg at 60 ft, pointed back at the elevator. Our STL dish right above it, same direction.

Emergency player (EMRG-T) is powered up, wired to contact 1 on the codec like always. Screen says NO MEDIA. Nothing in the USB slot. Carol stick was not in the drawer either.

Picked up the phone jack by the remote control with my test set. Dead.

##### AM site, FM 760

No generator. Little UPS, says 15 minutes, carries RC-AMT, CODEC-T2 and the radio. Transmitter is on straight Xcel. Dish looks right at the studio, two miles, nothing in the way.

## provider\_paperwork.pdf

[Open the file](inputs/provider_paperwork.pdf) · PDF, 9 KB

```
--- page 1 of 5 ---
1 of 5
Caprock Plains Telephone Cooperative
Spearman, Texas  |  Business Services
SERVICE SUMMARY
Account
Hackberry Draw Broadcasting LLC, 4471-0092
Service address
318 Main St, Spearman TX 79081
Statement date
September 1, 2026
Service
Circuit / number
Detail
Monthly
Business Fiber
200/200
CPTC-FB-20417
Serving office: Spearman CO (SPR-CO1).
Handoff: copper Ethernet at ONT, phone
closet.
$189.00
Static IP block
203.0.113.64/29
Gateway 203.0.113.65. Usable .66 to .70
$15.00
Copper lines
(none)
3 lines disconnected 07/31/2026, see order
118824
$0.00
Contract term 36 months from 11/01/2024. Repair target for business fiber: next business day. ONT requires customer-provided power. CPTC
does not supply a battery for data-only service.
Trouble: 611 from a CPTC line or the number on your bill.

--- page 2 of 5 ---
2 of 5
Caprock Plains Telephone Cooperative
DISCONNECT ORDER 118824
Requested by
Lori Anderson, Hackberry Draw Broadcasting
Date requested
07/20/2026
Effective
07/31/2026, 11:59 pm
Reason
Customer says not in use
Telephone number
Service address
Type
Monthly
806-555-0131
318 Main St, Spearman
Business line
$47.00
806-555-0132
318 Main St, Spearman
Business line
$47.00
806-555-0148
County Road 22, 11 mi NW of Spearman
Business line
$47.00
Numbers are held 90 days from the effective date and may be restored to the same address in that time with a
$35.00 reconnect charge per line. After 90 days numbers go back in the pool.
Order complete 08/01/2026 00:10.

--- page 3 of 5 ---
3 of 5
NorthPlains Airlink
Fixed wireless for farm, ranch and town
SERVICE AGREEMENT NPA-2291   (with Amendment 1, June 2026)
Customer
Hackberry Draw Broadcasting LLC
Agreement date
11/18/2024. Amendment 1 signed 06/05/2026
Term
24 months, then month to month
1. Service locations
Loc
Address
Plan
Served from
Static IP
Monthly
A
318 Main St, Spearman
(studio)
Biz 50/10
SPR-ELEV-2
198.51.100.34/30, gw
.33
$95
B
County Road 22 (FM tower)
Biz 25/10
SPR-ELEV-N
198.51.100.130/30, gw
.129
$79
2. Equipment
NorthPlains owns the subscriber radio and power injector at each location. Customer supplies a 120 V outlet.
Customer is responsible for power protection at the outlet.
3. Service level
Best effort. Credit of one day for each full day out after notice. Scheduled maintenance is normally Tuesday,
midnight to 5:00 am, with email notice to the billing contact.
4. Amendment 1, shared cabinet
NorthPlains allows Customer to place two (2) power injectors in its cabinet on the headhouse of the Overland
Grain elevator, Highway 207, for Customer's own microwave link, at no charge, as available. No guarantee of
power or access. Access is by arrangement with Overland Grain during business hours. NorthPlains may ask
Customer to remove the equipment on 60 days notice.

--- page 4 of 5 ---
4 of 5
NorthPlains Airlink
NPA-2291 Exhibit B: network and site facts
For customers who need this for audits or insurance. Subject to change.
Site
Structure
Sectors
Power
Feeds from
Spearman
Overland Grain
headhouse, 168 ft
SPR-ELEV-1,
SPR-ELEV-2,
SPR-ELEV-N
Elevator house power,
battery about 4 hours,
no generator
Leased Ethernet
transport 500 Mb,
ckt CPTC-EV-10088
Gruver
Water tower, 140 ft
GRU-WT-1,
GRU-WT-2
City power, battery
about 8 hours
Microwave from
Spearman
Morse
Self-support, 190 ft
MOR-1
Rural electric, generator
Microwave from
Gruver
Waka
Grain leg, 130 ft
WAK-1, WAK-N
Elevator house power,
battery about 4 hours
Microwave from
Spearman
Network operations watch the sites 7 am to 7 pm. After-hours calls go to the technician on duty.
Frequencies are unlicensed. Interference may occur. Weather may occur. Customer agrees that service is not a substitute for an emergency
communications system. Customer equipment in NorthPlains cabinets is at Customer's risk. NorthPlains does not monitor Customer
equipment.

--- page 5 of 5 ---
5 of 5
Red River Voice
HOSTED PHONE ORDER RRV-60318
Customer
Hackberry Draw Broadcasting LLC
Go-live
04/14/2026
Contact
Lori Anderson
Item
Qty
Setting
Desk sets T46
10
VLAN 50, registers over customer internet
Main number 806-555-0120
1
Ring group: Front, Sales, Luz
Request line 806-555-0143
1
Ring: Studio A desk, then Studio B
Auto attendant
1
After hours greeting on
If phones are offline, forward to
not set
Mobile app seats
0 of 10
available, not turned on
E911 address
1
318 Main St, Spearman
Service needs a working internet connection and power at the customer site. If the site is offline, callers hear
voicemail unless a forward number is set in the portal.
```

## replies\_whats\_changed.eml

[Open the file](inputs/replies_whats_changed.eml) · email, 3 KB

```
From: Luz Stone <luz@hackberrydrawradio.com>
To: Continuity <continuity@hackberrydrawradio.com>
Date: Mon, 12 Oct 2026 08:47:13 -0500
Subject: Fwd: RE: what's changed since March? (all replies)

Pasted everybody's answers into one so you don't have to dig. - L

---------- original ----------
From: Luz Stone
Sent: Mon 10/5/2026 9:02 AM
To: everybody
Subject: what's changed since March?

Y'all, we're redoing the systems blueprint. Two minutes: what computer stuff do you use, what do you lean on if it breaks, and what's changed since March? Thanks.

---------- Lori Anderson, Mon 10/5 9:31 AM ----------
SpotLedger all day, email, and the new phones which I like. The log goes from SpotLedger over to AirCart every afternoon at 4 so they know what spots to run tomorrow. If AirCart can't get it, Christian can load it off a thumb drive. Billing runs on the 1st and 15th.
If the new phones ever quit we still have the old copper lines to fall back on, I think there's two in the closet.
I got a new computer in July.

---------- Christian Hughes, Mon 10/5 10:15 AM ----------
AirCart, the boards in A and B, the stream, the logger. If PLAY-A dies, B takes over by itself. B has its own copy of all the music so we're covered if the server goes. We tried it back in the spring and it was slick.
If the tower ever loses us the little player out there kicks on with the canned hour. I made that stick last Christmas with the carols on it, somebody should probably put regular music on.
We run the whole thing out of Studio A. B is for production and for when A is being worked on.

---------- Ngozi Begay, Mon 10/5 11:40 AM ----------
News folder on the server (N: drive), wire service in the browser, email, Studio B for the noon news. Wire is all web. The N: drive needs my login to work.
Also the weather radar picture on the newsroom TV, I don't know what that runs off of. There's a little box velcroed to the back of the TV. It was there when I came back from leave in June. Is that one ours?

---------- Wei Perkins, Mon 10/5 1:22 PM ----------
Just football and the Saturday swap shop. Field kit has been great. It's set up with one button that says STATION and it dials in over the hotspot. Last game at home is 11/6, then playoffs if we're lucky. Games are Fridays at 7.

---------- Vikram Berry, Mon 10/5 2:08 PM ----------
Email, SpotLedger for avails, phone. I work from the road a lot, I get into SpotLedger over the VPN with my regular login. Nothing's changed that I know of.

---------- Homer Murphy, Tue 10/6 7:55 AM ----------
Transmitter readings on the TXMON page, and I can dial the FM remote control on the regular phone if the network's out, number's on the card in my wallet. Haven't needed to in a couple years. AM I have to drive to.
I'll walk the power Thursday.

---------- Ethan Burke, Fri 10/9 4:40 PM ----------
Everything I pulled is in the folder. Gone as of tonight, back on the 28th. No signal up there, don't try. Admin logins are in the envelope in the safe same as always, stationadmin works on the switches, and the HV1 root one is in there too. Homer's used the rack laptop before.
```

## sw1\_2026-10-06.log

[Open the file](inputs/sw1_2026-10-06.log) · log, 20 KB

```
=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.10.06 10:14:22 =~=~=~=~=~=~=~=~=~=~=~=
login as: eburke
Keyboard-interactive authentication prompts from server:
| Password:
End of keyboard-interactive prompts from server

SW1#terminal length 0
SW1#show version | include uptime|restarted|returned|image|Model number|System serial
SW1 uptime is 32 weeks, 3 days, 2 hours, 43 minutes
System returned to ROM by power-on
System restarted at 06:30:12 CST Sat Feb 21 2026
System image file is "flash:/c2960x-universalk9-mz.152-7.E8/c2960x-universalk9-mz.152-7.E8.bin"
Model number                    : WS-C2960X-48FPS-L
System serial number            : FOC2042S1KQ

SW1#show running-config
Building configuration...

Current configuration : 9386 bytes
!
! Last configuration change at 16:52:37 CDT Tue Sep 15 2026 by eburke
! NVRAM config last updated at 09:48:20 CDT Thu Mar 12 2026 by eburke
!
version 15.2
no service pad
service timestamps debug datetime msec
service timestamps log datetime msec localtime
service password-encryption
!
hostname SW1
!
boot-start-marker
boot-end-marker
!
enable secret 5 <removed>
!
username eburke privilege 15 secret 5 <removed>
username stationadmin privilege 15 secret 5 <removed>
no aaa new-model
clock timezone CST -6 0
clock summer-time CDT recurring
switch 1 provision ws-c2960x-48fps-l
!
ip domain-name hackberry.lan
ip name-server 10.20.20.10
ip igmp snooping querier address 10.20.20.2
ip igmp snooping querier
vtp domain HDB
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
vlan 10
 name OFFICE
!
vlan 20
 name SERVERS
!
vlan 30
 name AIR
!
vlan 40
 name AUDIO
!
vlan 50
 name VOICE
!
vlan 60
 name GUEST
!
vlan 70
 name STL-FM
!
vlan 80
 name STL-AM
!
interface Port-channel1
 description SW2 UPLINK
 switchport trunk allowed vlan 10,20,40,50,60
 switchport mode trunk
!
interface FastEthernet0
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description FW1-TRUNK
 switchport trunk allowed vlan 10,20,30,40,50,60,70,80
 switchport mode trunk
!
interface GigabitEthernet1/0/2
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/3
 description HV1-VMNIC0
 switchport trunk allowed vlan 20,30,40
 switchport mode trunk
 spanning-tree portfast edge trunk
!
interface GigabitEthernet1/0/4
 description HV1-VMNIC1
 switchport trunk allowed vlan 20,30,40
 switchport mode trunk
 spanning-tree portfast edge trunk
!
interface GigabitEthernet1/0/5
 description NAS1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/6
 description SPARE
 switchport access vlan 20
 switchport mode access
 shutdown
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/7
 description STL-A RADIO
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/8
 description AM PTP RADIO
 switchport access vlan 80
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/9
 description PLAY-A CTRL
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/10
 description PLAY-A AUDIO
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/11
 description ENG-A
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/12
 description CODEC FM
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/13
 description CODEC AM
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/14
 description SPARE
 switchport access vlan 30
 switchport mode access
 shutdown
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/15
 description EAS
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/16
 description SURF-A
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/17
 description LOGGER
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/18
 description STREAM1
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/19
 description SPARE
 switchport access vlan 50
 switchport mode access
 shutdown
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/20
 description UPS-A
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/21
 description UPS-B
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/22
 description REMOTE RX
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/23
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/24
 description AP-LOBBY
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,60
 switchport mode trunk
!
interface GigabitEthernet1/0/25
 description LUZ
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/26
 description FRONT
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/27
 description SALES
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/28
 description PROD ROOM
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/29
 description CONF
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/30
 description STUDIO A DESK
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/31
 description PRN FRONT
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/32
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/33
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/34
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/35
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/36
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/37
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/38
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/39
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/40
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/41
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/42
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/43
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/44
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/45
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/46
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/47
 description SW2-UPLINK-1
 switchport trunk allowed vlan 10,20,40,50,60
 switchport mode trunk
 channel-group 1 mode active
!
interface GigabitEthernet1/0/48
 description SW2-UPLINK-2
 switchport trunk allowed vlan 10,20,40,50,60
 switchport mode trunk
 channel-group 1 mode active
!
interface GigabitEthernet1/0/49
!
interface GigabitEthernet1/0/50
!
interface GigabitEthernet1/0/51
!
interface GigabitEthernet1/0/52
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan20
 ip address 10.20.20.2 255.255.255.0
!
ip default-gateway 10.20.20.1
no ip http server
no ip http secure-server
!
snmp-server community <removed> RO
!
line con 0
 logging synchronous
line vty 0 4
 login local
 transport input ssh
line vty 5 15
 login local
 transport input ssh
!
ntp server 10.20.20.10
end

SW1#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      FW1-TRUNK          connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/2                         notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/3      HV1-VMNIC0         connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/4      HV1-VMNIC1         connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/5      NAS1               connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      SPARE              disabled     20           auto   auto 10/100/1000BaseTX
Gi1/0/7      STL-A RADIO        connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      AM PTP RADIO       connected    80         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      PLAY-A CTRL        connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/10     PLAY-A AUDIO       connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     ENG-A              connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     CODEC FM           connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/13     CODEC AM           connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/14     SPARE              disabled     30           auto   auto 10/100/1000BaseTX
Gi1/0/15     EAS                connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/16     SURF-A             connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/17     LOGGER             connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/18     STREAM1            connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/19     SPARE              disabled     50           auto   auto 10/100/1000BaseTX
Gi1/0/20     UPS-A              connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/21     UPS-B              connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/22     REMOTE RX          connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/23                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/24     AP-LOBBY           connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/25     LUZ                connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/26     FRONT              connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/27     SALES              connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/28     PROD ROOM          connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/29     CONF               connected    10         a-full  a-100 10/100/1000BaseTX
Gi1/0/30     STUDIO A DESK      connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/31     PRN FRONT          connected    10         a-full  a-100 10/100/1000BaseTX
Gi1/0/32                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/33                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/34                        notconnect   10           auto   auto 10/100/1000BaseTX

… (the rest is in the original file)
```

## sw2\_2026-10-06.log

[Open the file](inputs/sw2_2026-10-06.log) · log, 13 KB

```
=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.10.06 10:41:05 =~=~=~=~=~=~=~=~=~=~=~=
login as: eburke
Keyboard-interactive authentication prompts from server:
| Password:
End of keyboard-interactive prompts from server

SW2#terminal length 0
SW2#show version | include uptime|restarted|returned|image|Model number|System serial
SW2 uptime is 32 weeks, 3 days, 3 hours, 10 minutes
System returned to ROM by power-on
System restarted at 06:30:21 CST Sat Feb 21 2026
System image file is "flash:/c2960x-universalk9-mz.152-7.E8/c2960x-universalk9-mz.152-7.E8.bin"
Model number                    : WS-C2960X-24PS-L
System serial number            : FOC1938X0TD

SW2#show running-config
Building configuration...

Current configuration : 5102 bytes
!
! Last configuration change at 17:20:08 CDT Tue Sep 15 2026 by eburke
! NVRAM config last updated at 17:21:55 CDT Tue Sep 15 2026 by eburke
!
version 15.2
no service pad
service timestamps debug datetime msec
service timestamps log datetime msec localtime
service password-encryption
!
hostname SW2
!
boot-start-marker
boot-end-marker
!
enable secret 5 <removed>
!
username eburke privilege 15 secret 5 <removed>
username stationadmin privilege 15 secret 5 <removed>
no aaa new-model
clock timezone CST -6 0
clock summer-time CDT recurring
switch 1 provision ws-c2960x-24ps-l
!
ip domain-name hackberry.lan
ip name-server 10.20.20.10
vtp domain HDB
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
vlan 10
 name OFFICE
!
vlan 20
 name SERVERS
!
vlan 40
 name AUDIO
!
vlan 50
 name VOICE
!
vlan 60
 name GUEST
!
interface Port-channel1
 description SW1 UPLINK
 switchport trunk allowed vlan 10,20,40,50,60
 switchport mode trunk
!
interface FastEthernet0
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description NEWS1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/3
 description CHRISTIAN
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/4
 description BREAK RM PHONE
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/5
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/6
 description SPORTS DESK
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/7
 description ENG-B
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/8
 description SURF-B
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/9
 description NEWS2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 50
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/10
 description AP-NEWS
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,60
 switchport mode trunk
!
interface GigabitEthernet1/0/11
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/12
 description PRN NEWS
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/13
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/14
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/15
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/16
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/17
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/18
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/19
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/20
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/21
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/22
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/23
 description SW1-UPLINK-1
 switchport trunk allowed vlan 10,20,40,50,60
 switchport mode trunk
 channel-group 1 mode active
!
interface GigabitEthernet1/0/24
 description SW1-UPLINK-2
 switchport trunk allowed vlan 10,20,40,50,60
 switchport mode trunk
 channel-group 1 mode active
!
interface GigabitEthernet1/0/25
!
interface GigabitEthernet1/0/26
!
interface GigabitEthernet1/0/27
!
interface GigabitEthernet1/0/28
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan20
 ip address 10.20.20.3 255.255.255.0
!
ip default-gateway 10.20.20.1
no ip http server
no ip http secure-server
!
snmp-server community <removed> RO
!
line con 0
 logging synchronous
line vty 0 4
 login local
 transport input ssh
line vty 5 15
 login local
 transport input ssh
!
ntp server 10.20.20.10
end

SW2#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      NEWS1              connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/2                         notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/3      CHRISTIAN          connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      BREAK RM PHONE     connected    10         a-full  a-100 10/100/1000BaseTX
Gi1/0/5                         notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/6      SPORTS DESK        connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      ENG-B              connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      SURF-B             connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/9      NEWS2              connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/10     AP-NEWS            connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/11                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/12     PRN NEWS           connected    10         a-full  a-100 10/100/1000BaseTX
Gi1/0/13                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/14                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/15                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/16                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/17                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/18                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/19                        connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/20                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/21                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/22                        notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/23     SW1-UPLINK-1       connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/24     SW1-UPLINK-2       notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/25                        notconnect   1            auto   auto Not Present
Gi1/0/26                        notconnect   1            auto   auto Not Present
Gi1/0/27                        notconnect   1            auto   auto Not Present
Gi1/0/28                        notconnect   1            auto   auto Not Present
Po1          SW1 UPLINK         connected    trunk      a-full a-1000 

SW2#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi1/0/25, Gi1/0/26, Gi1/0/27, Gi1/0/28
10   OFFICE                           active    Gi1/0/1, Gi1/0/2, Gi1/0/3, Gi1/0/4
                                                Gi1/0/5, Gi1/0/6, Gi1/0/9, Gi1/0/11
                                                Gi1/0/12, Gi1/0/13, Gi1/0/14, Gi1/0/15
                                                Gi1/0/16, Gi1/0/17, Gi1/0/18, Gi1/0/19
                                                Gi1/0/20, Gi1/0/21, Gi1/0/22
20   SERVERS                          active
40   AUDIO                            active    Gi1/0/7, Gi1/0/8
50   VOICE                            active    Gi1/0/1, Gi1/0/2, Gi1/0/3, Gi1/0/4
                                                Gi1/0/6, Gi1/0/9
60   GUEST                            active
1002 fddi-default                     act/unsup 
1003 token-ring-default               act/unsup 
1004 fddinet-default                  act/unsup 
1005 trnet-default                    act/unsup 

SW2#show interfaces trunk

Port        Mode             Encapsulation  Status        Native vlan
Gi1/0/10    on               802.1q         trunking      10
Po1         on               802.1q         trunking      1

Port        Vlans allowed on trunk
Gi1/0/10    10,60
Po1         10,20,40,50,60

Port        Vlans allowed and active in management domain
Gi1/0/10    10,60
Po1         10,20,40,50,60

Port        Vlans in spanning tree forwarding state and not pruned
Gi1/0/10    10,60
Po1         10,20,40,50,60

SW2#show etherchannel summary
Flags:  D - down        P - bundled in port-channel
        I - stand-alone s - suspended
        H - Hot-standby (LACP only)
        R - Layer3      S - Layer2
        U - in use      f - failed to allocate aggregator

        M - not in use, minimum links not met
        u - unsuitable for bundling
        w - waiting to be aggregated
        d - default port


Number of channel-groups in use: 1
Number of aggregators:           1

Group  Port-channel  Protocol    Ports
------+-------------+-----------+-----------------------------------------------
1      Po1(SU)         LACP      Gi1/0/23(P)  Gi1/0/24(D)  

SW2#show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    245a.4c1a.d2f8    DYNAMIC     Gi1/0/10
  10    3cd9.2ba1.7e05    DYNAMIC     Po1
  10    3cd9.2bc4.401b    DYNAMIC     Gi1/0/12
  10    704c.a51b.3e02    DYNAMIC     Po1
  10    788a.205c.0e44    DYNAMIC     Po1
  10    dca6.327e.19c5    DYNAMIC     Gi1/0/19
  10    e4b9.7a11.7a90    DYNAMIC     Gi1/0/3
  10    e4b9.7ae0.724d    DYNAMIC     Po1
  10    f8bc.1233.01a8    DYNAMIC     Po1
  10    f8bc.1233.01c2    DYNAMIC     Po1
  10    f8bc.1233.02de    DYNAMIC     Po1
  10    f8bc.1233.02f1    DYNAMIC     Gi1/0/1
  10    f8bc.1233.0317    DYNAMIC     Gi1/0/9
  10    f8bc.1233.0342    DYNAMIC     Gi1/0/6
  10    f8bc.128d.0411    DYNAMIC     Po1
  20    000c.290a.64b7    DYNAMIC     Po1
  20    000c.293b.77e1    DYNAMIC     Po1
  20    000c.295e.a913    DYNAMIC     Po1
  20    000c.2981.d04c    DYNAMIC     Po1
  20    000c.29c2.0f58    DYNAMIC     Po1
  20    00c0.b7d6.127a    DYNAMIC     Po1
  20    00c0.b7d6.1391    DYNAMIC     Po1
  20    00c8.8b4f.9a00    DYNAMIC     Po1
  20    3cec.ef41.a5d8    DYNAMIC     Po1
  20    704c.a51b.3e02    DYNAMIC     Po1
  20    e443.4b7a.1c20    DYNAMIC     Po1
  40    000c.29f4.1b9c    DYNAMIC     Po1
  40    0030.de44.0a61    DYNAMIC     Po1
  40    0030.de44.0a75    DYNAMIC     Po1
  40    0030.de45.c112    DYNAMIC     Po1
  40    0050.c29e.1014    DYNAMIC     Po1
  40    0050.c29e.1017    DYNAMIC     Gi1/0/7
  40    0050.c29e.2231    DYNAMIC     Po1

… (the rest is in the original file)
```

## tower\_fw2\_sw3\_2026-10-06.txt

[Open the file](inputs/tower_fw2_sw3_2026-10-06.txt) · text, 6 KB

```
FW2-FMT # (tower box, sections only. pulled over the STL, SW3 at the bottom - EB)

#config-version=FGT40F-7.2.8-FW-build1639-240313:opmode=0:vdom=0:user=eburke
#saved 2026-10-06 13:26

config system global
    set hostname "FW2-FMT"
end

config system interface
    edit "wan"
        set ip 198.51.100.130 255.255.255.252
        set allowaccess ping
        set alias "NorthPlains Airlink"
    next
    edit "lan2"
        set ip 10.20.70.2 255.255.255.248
        set allowaccess ping
        set alias "STL-A"
    next
    edit "lan1"
        set ip 10.21.30.1 255.255.255.0
        set allowaccess ping https ssh
        set alias "FMT LAN to SW3"
    next
    edit "to-studio"
        set type tunnel
        set interface "wan"
    next
end

config system dns
    set primary 10.20.20.10
    set secondary 9.9.9.9
end

config system link-monitor
    edit "stl-mon"
        set srcintf "lan2"
        set server "10.20.70.1"
        set gateway-ip 10.20.70.1
        set failtime 5
        set recoverytime 10
        set update-static-route enable
    next
end

config vpn ipsec phase1-interface
    edit "to-studio"
        set interface "wan"
        set ike-version 2
        set peertype any
        set proposal aes256-sha256
        set dhgrp 14
        set remote-gw 203.0.113.66
        set psksecret ENC <removed>
    next
end

config vpn ipsec phase2-interface
    edit "to-studio-p2"
        set phase1name "to-studio"
        set proposal aes256-sha256
        set auto-negotiate enable
        set src-subnet 10.21.30.0 255.255.255.0
        set dst-subnet 10.20.0.0 255.255.0.0
    next
end

config firewall policy
    edit 1
        set name "lan-to-stl"
        set srcintf "lan1"
        set dstintf "lan2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "stl-to-lan"
        set srcintf "lan2"
        set dstintf "lan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 3
        set name "lan-to-vpn"
        set srcintf "lan1"
        set dstintf "to-studio"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 4
        set name "vpn-to-lan"
        set srcintf "to-studio"
        set dstintf "lan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 5
        set name "lan-out"
        set srcintf "lan1"
        set dstintf "wan"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "NTP" "DNS" "HTTPS"
        set nat enable
    next
end

config router static
    edit 1
        set gateway 198.51.100.129
        set device "wan"
    next
    edit 2
        set dst 10.20.0.0 255.255.0.0
        set gateway 10.20.70.1
        set device "lan2"
    next
    edit 3
        set dst 10.20.0.0 255.255.0.0
        set distance 20
        set device "to-studio"
    next
    edit 4
        set dst 10.20.0.0 255.255.0.0
        set distance 254
        set blackhole enable
    next
end

FW2-FMT # get system arp
Address           Age(min)   Hardware Addr      Interface
198.51.100.129    0          dc:2c:6e:41:0c:02  wan
10.20.70.1        0          70:4c:a5:1b:3e:02  lan2
10.20.70.3        1          00:04:f2:11:70:c3  lan2
10.20.70.6        0          00:04:f2:11:70:da  lan2
10.21.30.2        0          00:c8:8b:60:7e:c1  lan1
10.21.30.21       0          00:30:de:44:0a:88  lan1
10.21.30.31       0          00:60:e9:08:55:02  lan1
10.21.30.40       1          00:60:e9:0b:11:17  lan1
10.21.30.41       0          00:50:c2:a0:34:6c  lan1
10.21.30.50       0          78:8a:20:e1:09:3d  lan1

FW2-FMT # exit

---------------------------------------------------------------
SW3#show running-config | include Last|NVRAM
! Last configuration change at 15:08:44 CDT Tue Jun 9 2026 by eburke
! NVRAM config last updated at 15:10:02 CDT Tue Jun 9 2026 by eburke

SW3#show interfaces status

Port      Name               Status       Vlan       Duplex  Speed Type
Gi0/1     FW2 LAN1           connected    1          a-full a-1000 10/100/1000BaseTX
Gi0/2     CODEC-T1           connected    1          a-full  a-100 10/100/1000BaseTX
Gi0/3     PROC-FM            connected    1          a-full  a-100 10/100/1000BaseTX
Gi0/4     TX-FM              connected    1          a-full  a-100 10/100/1000BaseTX
Gi0/5     RC-FMT             connected    1          a-full  a-100 10/100/1000BaseTX
Gi0/6     CAM-FMT            connected    1          a-full  a-100 10/100/1000BaseTX
Gi0/7                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi0/8                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi0/9                        notconnect   1            auto   auto Not Present
Gi0/10                       notconnect   1            auto   auto Not Present

SW3#show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
   1    0030.de44.0a88    DYNAMIC     Gi0/2
   1    0050.c2a0.346c    DYNAMIC     Gi0/3
   1    0060.e90b.1117    DYNAMIC     Gi0/4
   1    0060.e908.5502    DYNAMIC     Gi0/5
   1    788a.20e1.093d    DYNAMIC     Gi0/6
   1    7478.a630.c10e    DYNAMIC     Gi0/1
Total Mac Addresses for this criterion: 6
SW3#exit
```
