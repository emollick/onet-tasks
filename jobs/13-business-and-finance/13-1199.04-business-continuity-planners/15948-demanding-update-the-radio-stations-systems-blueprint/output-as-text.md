# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HDB-Blueprint\_RevD.xlsx

[Open the file](output/HDB-Blueprint_RevD.xlsx) · Excel workbook, 39 KB

**Sheet: Cover**

| Hackberry Draw Broadcasting LLC |   |   |   |
|---|---|---|---|
| Applications and network blueprint |   |   |   |
| Document | HDB-BP-01 |   |   |
| Revision | D |   |   |
| Date | 2026-10-12 | As found: settings pulled 10/6 and 10/7, power and sites walked 10/8 |   |
| By | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |
| Drawings | HDB-BP-01 drawings, sheets N-1 to N-5, same revision |   |   |
| Rev | Date | By | What changed |
| A | 2023-08-14 | E. Burke | First one |
| B | 2024-11-20 | E. Burke | Airlink added as backup internet, studio and tower. FW1/FW2 replaced. |
| C | 2026-03-13 | E. Burke | Ports relabeled and checked. UPS-B battery. Full redo of Ports tab. |
| D | 2026-10-12 | \_\_\_\_\_\_\_\_ | Phones hosted, PBX1 out. Panel LP-2 added. PLAY-B now a VM. FM microwave relayed at the Overland elevator. NAS2 out, backups moved to NAS1. Copper lines cancelled. DC1 moved to NAS1. Audio on its own VLAN 40. Football kit, tower camera, new stream host. "What backs up what" redone from what is … |
| Status letters used on every tab and sheet |   |   |   |
| E | Exists, in service |   |   |
| P | Planned, not in yet |   |   |
| R | Removed this revision (stays listed one revision, then drops off) |   |   |
| ? | Seen but not confirmed. Says what would settle it |   |   |
| Yellow cell | Different from Rev C (not marked on this tab or Power-up) |   |   |
| Admin logins | Sealed envelope, Luz's safe. Includes stationadmin (switches) and HV1 root. |   |   |
| Rack laptop | Rack A drawer. PuTTY and browser shortcuts on it. With DC1 down it needs its address set by hand, see Power-up tab. |   |   |
| Copies | Inside rack A door (N-1 and Power-up tab), Luz's office, shared drive. The shared drive is on NAS1, so keep the paper ones current. Take the Rev C sheets down. |   |   |
| Still open: marked ? in the tabs |   |   |   |
| Item | What we do not know | Who | What would settle it |
| 1 | Unknown box behind the newsroom TV, SW2 port 19 (D-58). No ticket, no tag, and it sits on the office network, which can reach the servers. | Homer | Unplug its network cable and see if the radar picture stops. If it does, label it and ask Ethan who set it up. If nobody claims it, leave it unplugged. |
| 2 | Whether our two relay radios at the elevator are on the battery side of the NorthPlains strip. Both restarted together about 6 pm June 10, the day after they went in. | Luz or Homer | Ask NorthPlains. If not on the battery, STL-A drops the second the elevator loses power. |
| 3 | What powers the NorthPlains radio at the FM tower. The walk does not list it. If it is not on the UPS, STL-B drops until the propane generator starts. | Homer | Follow the cord, next trip out. |
| 4 | Whether STL-B still carries the FM the way things are wired now. Tunnel is up, but the last real test was before the relay and before the audio move. | Ethan | After SW1 is saved: unplug the studio STL radio 10 min with someone listening, same as February. |
| 5 | Whether the generator carries the studio the way it is wired now. Not tested since 4/22. | Homer | Planned test after UPS-A has its battery: throw the main, time what stays up. |
| 6 | Whether PLAY-A comes up from dark with no servers on. Its settings say yes. | Christian, Ethan | Try it at the next planned shutdown. |
| 7 | ENDEC1 VLAN. Ticket 026 says moved to 40. Switch, firewall and its own page all say 30. | Ethan | Ask if he left it on purpose. It works, so nobody should touch it before then. |
| 8 | Request line is set to ring Studio A, then Studio B. No phone shows on a Studio B jack. | Lori | Call 806-555-0143, let Studio A ring out, see which phone rings next. |
| 9 | Whether the cloud backup login is in the envelope. Without it the cloud copies are no use if NAS1 dies. | Luz | Look in the envelope. If not there, get it from Ethan on 10/28. |
| 10 | Exact UPS-A model, and whether its battery can be changed without shutting it off. Many rack models of this kind allow it. | Homer | Read the model number off the label, check the manual or call APC. |
| 11 | How the 4 pm log gets from SpotLedger to AirCart (which folder). | Lori, Christian | Watch one go over and write down the folder. |
| 12 | Labels: CODEC-RX rack slot; PC-LORI, AP-NEWS, CAM-FMT, field kit and satellite kit models; CAM-FMT spot and power. | Homer | Read them off and write them in. |

**Sheet: Devices**

| ID | Name | What it is | Make / model | Site | Where | IP | VLAN | Power from | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| D-01 | FW1 | Studio firewall / router | FortiGate 60F | Studio | Rack A U1 | 10.20.20.1 | trunk | UPS-A | E | Routes between all VLANs. wan1 203.0.113.66 (CPTC), wan2 198.51.100.34 (Airlink). Only one, no spare in the folder. Both FM and AM feeds go through it |
| D-02 | SW1 | Core switch | Cisco WS-C2960X-48FPS-L | Studio | Rack A U3 | 10.20.20.2 | 20 | UPS-A | E | s/n FOC2042S1KQ. SETTINGS NOT SAVED SINCE 2026-03-12. If it loses power it comes back on the March settings and both stations go quiet. Save it first: Power-up tab, box A |
| D-03 | SW2 | Newsroom switch | Cisco WS-C2960X-24PS-L | Studio | Newsroom closet | 10.20.20.3 | 20 | LP2-8 (N3), wall | E | s/n FOC1938X0TD. No UPS, not on generator. Settings saved 2026-09-15 |
| D-04 | HV1 | VM host | Dell R440, ESXi 7.0.3 | Studio | Rack A U10 | 10.20.20.5 | 20 | UPS-A + UPS-B | E | On NAS1: DC1, LIC1, TRAF1, BKP1. On its own disk: TXMON1, PLAY-B (disk 94% full). Finds NAS1 by name and only DC1 knows the names, so from a cold start it needs a hand. See Power-up tab, step 10 |
| D-05 | NAS1 | File server: audio, news, VM disks | TrueNAS, 4 x 4 TB | Studio | Rack A U14 | 10.20.20.6 | 20 | UPS-A | E | 2 power supplies, both on UPS-A. Holds the originals AND the on-site backups. Can lose one drive, not two (RAIDZ1) |
| D-06 | NAS2 | Backup file server | TrueNAS, 4 x 4 TB | Studio | Rack B U14 | - | - | - | R | Two drives died. Out 2026-07-14, to recycling. SW1 port 6 shut. Backup jobs now land on NAS1 |
| D-07 | DC1 | Logins, DNS, DHCP, RADIUS, time | VM, Server 2019 | Studio | on HV1 | 10.20.20.10 | 20 | HV1 | E | Domain hackberry.lan. Moved off HV1 disk onto NAS1 2026-08-11. NOT in the auto-start list: start it by hand |
| D-08 | LIC1 | AirCart license server | VM, Server 2019 | Studio | on HV1 | 10.20.20.11 | 20 | HV1 | E | AirCart keeps running 72 hr without it. Disk on NAS1 |
| D-09 | TRAF1 | SpotLedger traffic and billing + SQL | VM, Server 2019 | Studio | on HV1 | 10.20.20.12 | 20 | HV1 | E | Disk on NAS1. Sends the log to AirCart every day at 4 pm |
| D-10 | BKP1 | Backup server | VM, Server 2019 | Studio | on HV1 | 10.20.20.13 | 20 | HV1 | E | Disk on NAS1. Backup jobs land on NAS1 |
| D-11 | TXMON1 | Transmitter readings page | VM, Ubuntu | Studio | on HV1 | 10.20.20.14 | 20 | HV1 | E | Disk on HV1's own disk, not NAS1 |
| D-12 | PLAY-A | AirCart main playout | Dell Precision 3650 | Studio | Rack A U20 | 10.20.30.11 | 30 | UPS-A | E | Second jack (audio) 10.20.40.11, VLAN 40. Keeps about 48 hr of audio on its own D: drive. Starts without DC1 (local login) |
| D-13 | PLAY-B | AirCart standby playout | VM on HV1 (was a Precision 3650) | Studio | on HV1 | 10.20.30.12 | 30 | HV1 | E | Became a VM 2026-05-19, old PC out of rack B U20. Audio side 10.20.40.12, VLAN 40. NO music library of its own: plays straight off NAS1. Needs DC1 to sign on. Not in any backup job |
| D-14 | ENG-A | Studio A mix engine | Tallgrass AX-2 | Studio | Rack A U24 | 10.20.40.15 | 40 | UPS-A | E | The only engine wired to ENDEC1 and the FM and AM codecs |
| D-15 | ENG-B | Studio B mix engine | Tallgrass AX-2 | Studio | Newsroom closet | 10.20.40.16 | 40 | LP2-8 (N3), wall | E | No UPS, not on generator |
| D-16 | SURF-A | Studio A control surface | Tallgrass S12 | Studio | Studio A | 10.20.40.17 | 40 | UPS-A | E |   |
| D-17 | SURF-B | Studio B control surface | Tallgrass S8 | Studio | Studio B | 10.20.40.18 | 40 | PoE SW2 | E | PoE from SW2, so it quits when SW2 quits |
| D-18 | CODEC-S1 | FM feed, studio end | Corvid IPC-200 | Studio | Rack A U27 | 10.20.40.21 | 40 | UPS-A | E | To CODEC-T1. Settings live in the box, survive a power pull |
| D-19 | CODEC-S2 | AM feed, studio end | Corvid IPC-200 | Studio | Rack A U28 | 10.20.40.22 | 40 | UPS-A | E | To CODEC-T2. Settings live in the box, survive a power pull |
| D-20 | LOGGER | Air check recorder | Dell OptiPlex | Studio | Rack B U22 | 10.20.40.25 | 40 | UPS-B | E | Recordings live on it only. Not in any backup job |
| D-21 | STREAM1 | Web stream encoder | Dell OptiPlex | Studio | Rack B U23 | 10.20.40.26 | 40 | UPS-B | E | To Headwater Streaming, 192.0.2.200 (since 2026-03-31). Fiber only |
| D-22 | ENDEC1 | EAS box, both stations | Sentry EAS-3 | Studio | Rack A U30 | 10.20.30.31 | 30 | UPS-A | E | In line between ENG-A and both codecs. Relay passes audio if it loses power. Still on VLAN 30: ticket HDB-26-026 says it moved to 40 but it did not. Works fine, leave it |
| D-23 | PBX1 | Phone system | Redwood K-TEL 40 | Studio | on the shelf | - | - | - | R | Unplugged 2026-04-14. Hosted phones replaced it (D-57). Its two copper lines were cancelled 2026-07-31 |
| D-24 | UPS-A | Rack A UPS | Smart-UPS 1500 RM | Studio | Rack A U40 | 10.20.20.21 | 20 | EM-7, R-RK1 (generator) | E | Battery 08/2021, FAILED self test 2026-10-01. Load 61%. Card says 9 min, do not count on it |
| D-25 | UPS-B | Rack B UPS | Smart-UPS 1500 RM | Studio | Rack B U40 | 10.20.20.22 | 20 | LP2-14, R-RK2 (NOT on generator) | E | Battery 03/2025, passed self test 2026-10-01. Load 27%, 38 min |
| D-26 | STL-1 | STL radio, studio end | Ridgeback RB-11 | Studio | Roof | 10.20.70.3 | 70 | UPS-B | E | Aimed at the Overland elevator (RELAY-A2) since 2026-06-09. Its own web page calls it A1 |
| D-27 | STL-2 | STL radio, tower end | Ridgeback RB-11 | FM tower | Leg, 80 ft | 10.20.70.6 | 70 | tower UPS | E | Aimed at the Overland elevator (RELAY-B1) since 2026-06-09. Its own web page calls it B2 |
| D-28 | PTP-AM1 | AM link radio, studio end | Ubiquiti airFiber 5XHD | Studio | Roof | 10.22.30.3 | 80 | UPS-B | E | Power brick on UPS-B |
| D-29 | PTP-AM2 | AM link radio, AM end | Ubiquiti airFiber 5XHD | AM site | Building wall | 10.22.30.4 | 80 | AM UPS | E |   |
| D-30 | AP-LOBBY | Wifi, front | UniFi U6 Lite | Studio | Lobby ceiling | 10.20.10.8 | 10/60 | PoE SW1 | E |   |
| D-31 | AP-NEWS | Wifi, back | ? model not in folder (Ubiquiti) | Studio | Newsroom | 10.20.10.9 | 10/60 | PoE SW2 | E | New 2026-08-25, old one died. ? Model: read the label |
| D-32 | PC-LUZ | Desk PC | Dell OptiPlex | Studio | Luz office | DHCP | 10 | EM-6 | E |   |
| D-33 | PC-LORI | Desk PC | ? model not in folder | Studio | Front desk | DHCP | 10 | EM-6 | E | New PC 2026-07-21. e4b9.7ae0.724d. ? Model: read the sticker |
| D-34 | PC-VIK | Desk PC | Dell OptiPlex | Studio | Sales | DHCP | 10 | LP2-6, wall | E |   |
| D-35 | PC-PROD | Production PC | Dell OptiPlex | Studio | Production room | DHCP | 10 | LP2-10, wall | E |   |
| D-36 | PC-STA | Studio A desk PC | Dell OptiPlex | Studio | Studio A | DHCP | 10 | EM-2 | E |   |
| D-37 | PC-NEWS1 | Desk PC | Dell OptiPlex | Studio | Newsroom | DHCP | 10 | LP2-2, wall | E | Ngozi |
| D-38 | PC-NEWS2 | Desk PC | Dell OptiPlex | Studio | Newsroom | DHCP | 10 | LP2-2, wall | E | Moved to SW2 port 9 2026-04-28 |
| D-39 | PC-CHRIS | Desk PC | HP ProDesk | Studio | Newsroom side | DHCP | 10 | LP2-2, wall | E | Christian |
| D-40 | PC-WEI | Sports desk PC | Dell OptiPlex | Studio | Newsroom side | DHCP | 10 | LP2-2, wall | E |   |
| D-41 | PRN-FRONT | Printer | HP LaserJet M404 | Studio | Front desk | 10.20.10.20 | 10 | EM-6 | E |   |
| D-42 | PRN-NEWS | Printer / copier | HP M528 | Studio | Newsroom | 10.20.10.21 | 10 | LP2-20, wall | E |   |
| D-43 | FW2 | Tower firewall / router | FortiGate 40F | FM tower | Tower rack | 10.21.30.1 | - | tower UPS | E | wan 198.51.100.130. Its backup path looks for the studio on the CPTC fiber only |
| D-44 | SW3 | Tower switch | Cisco WS-C2960CX-8PC-L | FM tower | Tower rack | 10.21.30.2 | - | tower UPS | E |   |
| D-45 | CODEC-T1 | FM feed, tower end | Corvid IPC-200 | FM tower | Tower rack | 10.21.30.21 | - | tower UPS | E | Contact 1 starts EMRG-T on silence |
| D-46 | PROC-FM | FM audio processor | Tallgrass P5 | FM tower | Tower rack | 10.21.30.41 | - | tower panel | E |   |
| D-47 | TX-FM | FM transmitter, 104.3 | Harlan HF-5, 5 kW | FM tower | Tower bldg | 10.21.30.40 | - | tower panel | E |   |
| D-48 | RC-FMT | FM transmitter remote control | Lookout RC-8 | FM tower | Tower rack | 10.21.30.31 | - | tower UPS | E | Reached over the network only. Dial-in 806-555-0148 has been dead since 2026-08-01 (line cancelled) |
| D-49 | EMRG-T | Emergency audio player | Tallgrass M1 | FM tower | Tower rack | - | - | tower panel | E | USB stick MISSING, screen says NO MEDIA (2026-10-08). Plays nothing until a stick is in it |
| D-50 | CODEC-T2 | AM feed, AM end | Corvid IPC-200 | AM site | AM rack | 10.22.30.21 | 80 | AM UPS | E |   |
| D-51 | RC-AMT | AM transmitter remote control | Lookout RC-8 | AM site | AM rack | 10.22.30.31 | 80 | AM UPS | E | IP only. If the AM link is down, drive out |
| D-52 | TX-AM | AM transmitter, 1310 | Harlan HA-1, 1 kW | AM site | AM bldg | 10.22.30.40 | 80 | wall | E | Straight Xcel, no generator, no UPS |
| D-53 | RELAY-A2 | STL-A relay radio, faces studio | Ridgeback RB-11 | Overland elevator | Headhouse mast, south side | 10.20.70.4 | 70 | NorthPlains cabinet strip | E | New 2026-06-09. ? Is our strip on the battery side: ask NorthPlains |
| D-54 | RELAY-B1 | STL-A relay radio, faces tower | Ridgeback RB-11 | Overland elevator | Headhouse mast, north side | 10.20.70.5 | 70 | NorthPlains cabinet strip | E | New 2026-06-09. Part of STL-A. Not the same thing as STL-B, which is the VPN |
| D-55 | CODEC-RX | Football / remote receiver | Corvid IPC-200 | Studio | Rack A, ? slot | 10.20.40.23 | 40 | UPS-A | E | New 2026-08-27. Field unit calls 203.0.113.66 port 9000. ? Slot not written down: look in rack A |
| D-56 | CAM-FMT | Camera at FM tower | ? model not in folder | FM tower | ? spot not in folder | 10.21.30.50 | - | ? probably SW3 (PoE) | E | New 2026-06-09. SW3 port 6. ? Model, spot, power: look at it next trip |
| D-57 | PHONES (10) | Desk phones, Red River Voice | T46 | Studio | 10 desks, see Ports tab | DHCP .101-.110 | 50 | PoE SW1 (6), PoE SW2 (4) | E | New 2026-04-14. Main 806-555-0120, request line 806-555-0143. Need fiber to work |
| D-58 | ? UNKNOWN BOX | Small black box behind the newsroom TV | ? address code is Raspberry Pi | Studio | Newsroom TV | 10.20.10.77 | 10 | ? not looked at | ? | SW2 port 19. dca6.327e.19c5. Ngozi thinks it runs the radar picture. To settle: Homer unplugs the network cable and sees if the radar stops. Then ask Ethan 10/28 |
| D-59 | FIELD KIT | Football field unit | ? not in folder | Goes with Wei | - | hotspot | - | battery / wall | E | New 2026-08-27. One button, STATION. Last used Fri 10/2 |

… (1 more rows in the original file)

**Sheet: Ports**

| Switch | Port | Connected to | Mode | VLAN(s) | Notes |
|---|---|---|---|---|---|
| SW1 | 1 | FW1 internal1 | trunk | 10,20,30,40,50,60,70,80 |   |
| SW1 | 2 | - | access | 10 | spare. Good one for the rack laptop |
| SW1 | 3 | HV1 vmnic0 | trunk | 20,30,40 | trunk since 2026-05-19 |
| SW1 | 4 | HV1 vmnic1 | trunk | 20,30,40 | trunk since 2026-05-19 |
| SW1 | 5 | NAS1 | access | 20 |   |
| SW1 | 6 | - | access | 20 | SHUT. Was NAS2 |
| SW1 | 7 | STL-1 radio | access | 70 |   |
| SW1 | 8 | PTP-AM1 radio | access | 80 |   |
| SW1 | 9 | PLAY-A control | access | 30 |   |
| SW1 | 10 | PLAY-A audio | access | 40 |   |
| SW1 | 11 | ENG-A | access | 40 |   |
| SW1 | 12 | CODEC-S1 | access | 40 |   |
| SW1 | 13 | CODEC-S2 | access | 40 |   |
| SW1 | 14 | - | access | 30 | SHUT. Was PLAY-B, now a VM on ports 3/4 |
| SW1 | 15 | ENDEC1 | access | 30 | Really on 30. Ticket 026 says 40 |
| SW1 | 16 | SURF-A | access | 40 |   |
| SW1 | 17 | LOGGER | access | 40 |   |
| SW1 | 18 | STREAM1 | access | 40 |   |
| SW1 | 19 | - | access | 50 | SHUT. Was PBX1 |
| SW1 | 20 | UPS-A | access | 20 |   |
| SW1 | 21 | UPS-B | access | 20 |   |
| SW1 | 22 | CODEC-RX | access | 40 | Football receiver |
| SW1 | 23 | - | access | 10 | spare |
| SW1 | 24 | AP-LOBBY | trunk | 10,60 | native 10 |
| SW1 | 25 | PC-LUZ + phone | access + phone | 10, phone 50 |   |
| SW1 | 26 | PC-LORI + phone | access + phone | 10, phone 50 |   |
| SW1 | 27 | PC-VIK + phone | access + phone | 10, phone 50 |   |
| SW1 | 28 | PC-PROD + phone | access + phone | 10, phone 50 |   |
| SW1 | 29 | Conference room phone | access + phone | 10, phone 50 | phone only, no PC on it |
| SW1 | 30 | PC-STA + phone | access + phone | 10, phone 50 | Studio A desk |
| SW1 | 31 | PRN-FRONT | access | 10 |   |
| SW1 | 32-46 | - | access | 10 | spare |
| SW1 | 47 | SW2 port 23 | trunk Po1 | 10,20,40,50,60 | LACP. The only working cable to SW2 |
| SW1 | 48 | DEAD CABLE | trunk Po1 | 10,20,40,50,60 | Cable goes up into the ceiling and stops where the wall came out. No link |
| SW1 | 49-52 | - | - | - | uplink slots, empty |
| SW2 | 1 | PC-NEWS1 + phone | access + phone | 10, phone 50 |   |
| SW2 | 2 | - | access + phone | 10, phone 50 | spare |
| SW2 | 3 | PC-CHRIS + phone | access + phone | 10, phone 50 |   |
| SW2 | 4 | Break room phone | access + phone | 10, phone 50 | phone only |
| SW2 | 5 | - | access | 10 | spare. PC-NEWS2 moved to port 9 |
| SW2 | 6 | PC-WEI + phone | access + phone | 10, phone 50 |   |
| SW2 | 7 | ENG-B | access | 40 |   |
| SW2 | 8 | SURF-B | access | 40 |   |
| SW2 | 9 | PC-NEWS2 | access + phone | 10, phone 50 | set up for a phone, none on it |
| SW2 | 10 | AP-NEWS | trunk | 10,60 | native 10. New unit 2026-08-25 |
| SW2 | 11 | - | access | 10 | spare |
| SW2 | 12 | PRN-NEWS | access | 10 |   |
| SW2 | 13-18 | - | access | 10 | spare |
| SW2 | 19 | ? UNKNOWN BOX | access | 10 | ? Behind the newsroom TV, 10.20.10.77. See D-58 |
| SW2 | 20-22 | - | access | 10 | spare |
| SW2 | 23 | SW1 port 47 | trunk Po1 | 10,20,40,50,60 | LACP. The only working cable to SW1 |
| SW2 | 24 | nothing | trunk Po1 | 10,20,40,50,60 | Was SW1 port 48. No link |
| SW2 | 25-28 | - | - | - | uplink slots, empty |
| SW3 | 1 | FW2 lan1 | access | 1 |   |
| SW3 | 2 | CODEC-T1 | access | 1 |   |
| SW3 | 3 | PROC-FM | access | 1 |   |
| SW3 | 4 | TX-FM | access | 1 |   |
| SW3 | 5 | RC-FMT | access | 1 |   |
| SW3 | 6 | CAM-FMT | access | 1 | New 2026-06-09 |

… (2 more rows in the original file)

**Sheet: Networks**

| VLAN | Name | Subnet | Gateway | Addresses from | Who is on it | Way out to the internet |
|---|---|---|---|---|---|---|
| 10 | OFFICE | 10.20.10.0/24 | 10.20.10.1 FW1 | DC1 (relay) | PCs, printers, wifi, unknown box at .77 | WAN1, then WAN2 |
| 20 | SERVERS | 10.20.20.0/24 | 10.20.20.1 FW1 | static | HV1, NAS1, VMs, UPS cards, switches | WAN1, then WAN2 |
| 30 | AIR | 10.20.30.0/24 | 10.20.30.1 FW1 | static | PLAY-A, PLAY-B (control side), ENDEC1 | WAN1, then WAN2 |
| 40 | AUDIO | 10.20.40.0/24 | 10.20.40.1 FW1 | static | Playout audio side, mix engines, surfaces, studio codecs, CODEC-RX, LOGGER, STREAM1. New 2026-09-15. Last number of each address stayed the same | WAN1 only. No rule for WAN2, so the web stream stops with the fiber |
| 50 | VOICE | 10.20.50.0/24 | 10.20.50.1 FW1 | DC1 (relay) | 10 desk phones | WAN1 only. No rule for WAN2, so phones stop with the fiber |
| 60 | GUEST | 10.20.60.0/24 | 10.20.60.1 FW1 | FW1 | Visitor wifi | WAN1 only |
| 70 | STL-FM | 10.20.70.0/29 | 10.20.70.1 FW1 / 10.20.70.2 FW2 | static | Four STL-A radios: .3 studio, .4 and .5 elevator, .6 tower | - |
| 80 | STL-AM | 10.22.30.0/24 | 10.22.30.1 FW1 | static | AM link and everything at the AM site | - |
| (tower) | FMT LAN | 10.21.30.0/24 | 10.21.30.1 FW2 | static | FM tower gear, CAM-FMT | Airlink |
| (vpn) | Remote staff | 10.20.99.10-20 | FW1 | FW1 | SSL VPN, login checked by DC1. Comes in on WAN1 (fiber) only, port 10443 | - |
| (in) | Field kit | 203.0.113.66 udp 9000-9001 | FW1 to CODEC-RX 10.20.40.23 | - | Football field unit calling in, from any address | comes in on WAN1 only |

**Sheet: Links**

| ID | From | To | Type | Provider / circuit | Speed | Notes | Status |
|---|---|---|---|---|---|---|---|
| L-01 | Studio FW1 wan1 | CPTC Spearman | Fiber internet | CPTC CPTC-FB-20417 | 200/200 | Primary internet. 203.0.113.64/29. Fiber box (ONT) is in phone closet C4: no battery, not on generator. CPTC repair target is next business day | E |
| L-02 | Studio FW1 wan2 | NorthPlains Airlink, at the Overland elevator | Fixed wireless internet | NPA-2291 loc A | 50/10 | Backup internet. 198.51.100.32/30. Served from SPR-ELEV-2, then back through the same CPTC Spearman office as L-01 (circuit CPTC-EV-10088) | E |
| L-03 | SW1 47 | SW2 23 | 1 x Cat6 | own | 1G | Only one cable works. The second (SW1 48 to SW2 24) was cut off in the remodel | E |
| L-04A | Studio STL-1 | Overland elevator RELAY-A2 | 11 GHz microwave, hop 1 of 2 | own (STL-A) | 150M | Main FM feed. Since 2026-06-09. Signal -44. Speed is the Rev C figure | E |
| L-04B | Overland elevator RELAY-B1 | FM tower STL-2 | 11 GHz microwave, hop 2 of 2 | own (STL-A) | 150M | Main FM feed. Signal -52. Relay sits in the NorthPlains cabinet under Amendment 1: no promise of power, 60 days notice to move out | E |
| L-05 | FW1 to-fmt | FW2 to-studio | IPsec VPN over internet | own (STL-B) | - | Backup FM feed. Runs over L-01 (fiber only), CPTC Spearman, the elevator, then L-06. Will not run over L-02. Tunnel was up 10/6 | E |
| L-06 | FM tower FW2 wan | NorthPlains Airlink, at the Overland elevator | Fixed wireless internet | NPA-2291 loc B | 25/10 | 198.51.100.128/30. Served from SPR-ELEV-N, same cabinet as our relay. ? What powers their radio at the tower: look next trip | E |
| L-07 | Studio PTP-AM1 | AM site PTP-AM2 | 5 GHz radio, one hop, 2 mi | own | 100M | AM feed and AM remote control. No backup | E |
| L-08 | PBX1 | CPTC Spearman | 2 copper lines | 806-555-0131, -0132 | - | Cancelled 2026-07-31, order 118824. Can be had back until 2026-10-29, \$35 each | R |
| L-09 | RC-FMT | CPTC Spearman | 1 copper line | 806-555-0148 | - | Cancelled 2026-07-31, order 118824. Was the dial-in to the FM remote control. Can be had back until 2026-10-29, \$35 | R |
| L-10 | Studio FW1 wan2 | Satellite provider | Satellite internet | ?  not in folder | ? | HDB-26-028, target week of 11/16. Takes the place of L-02. Not in yet | P |

**Sheet: Applications**

| ID | Application | What it does for us | Runs on | Data lives | Owner | Support | Needs internet? | Status |
|---|---|---|---|---|---|---|---|---|
| A-01 | AirCart playout | Puts both stations on the air | PLAY-A, PLAY-B (VM on HV1) | NAS1 \\audio. PLAY-A keeps about 48 hr | Christian | AirCart support | No | E |
| A-02 | Studio mixing | Boards and mix engines. A is on air, B is production and noon news | ENG-A/B, SURF-A/B | in the boxes | Christian | Tallgrass dealer | No | E |
| A-03 | FM program feed | Studio to FM tower | CODEC-S1 &gt; CODEC-T1 | - | Ethan | Ethan | No (backup path does, fiber only) | E |
| A-04 | AM program feed | Studio to AM site | CODEC-S2 &gt; CODEC-T2 | - | Ethan | Ethan | No | E |
| A-05 | EAS | Emergency alerts, both stations | ENDEC1 | - | Homer | Ethan | For CAP alerts only | E |
| A-06 | Web stream | 104.3 online | STREAM1, Headwater Streaming | cloud | Christian | Headwater | Yes, fiber only | E |
| A-07 | SpotLedger | Traffic logs and billing. Log to AirCart daily at 4 pm. Billing 1st and 15th | TRAF1 | TRAF1 SQL | Lori | SpotLedger support | No (from the road, yes) | E |
| A-08 | Transmitter control | Readings, on/off, power | TXMON1, RC-FMT, RC-AMT | - | Homer | Ethan | No | E |
| A-09 | Phones | Office and request line. 10 desk phones, hosted | Red River Voice (cloud) | cloud | Lori | Red River Voice | Yes, fiber only | E |
| A-10 | News files | N: drive, scripts and cuts | NAS1 \\news | NAS1 | Ngozi | Ethan | No | E |
| A-11 | Email and office apps | Microsoft 365 | cloud | cloud | Luz | Ethan | Yes | E |
| A-12 | Logins and names | Domain, DNS, DHCP, RADIUS, time | DC1 | DC1 (disk on NAS1) | Ethan | Ethan | No | E |
| A-13 | Backups | Nightly and weekly copies | BKP1 | NAS1 \\backup + cloud | Ethan | Ethan | For cloud copy | E |
| A-14 | Air check logger | Records both stations | LOGGER | LOGGER | Christian | Ethan | No | E |
| A-15 | Remote access | SSL VPN from home or road. Vikram uses it for SpotLedger | FW1 + DC1 | - | Ethan | Ethan | Yes, fiber only | E |
| A-16 | Wire service | News wire, browser | cloud | cloud | Ngozi | wire vendor | Yes | E |
| A-17 | Football / remotes | Games Fridays at 7. Field kit calls in | FIELD KIT &gt; CODEC-RX | - | Wei | Ethan | Yes, fiber only | E |
| A-18 | Newsroom radar picture | Weather radar on the newsroom TV | ? unknown box, D-58 | ? | ? Ngozi | ? | ? probably | ? |

**Sheet: Depends on**

| App | Needs | Why |
|---|---|---|
| A-01 | NAS1 | Library. Without it PLAY-A runs about 48 hr off its own copy. PLAY-B has nothing to play |
| A-01 | DC1 | Finds NAS1 and LIC1 by name, checks the library login. PLAY-B cannot sign on without it. PLAY-A can |
| A-01 | HV1 | PLAY-B, LIC1 and DC1 all live on it |
| A-01 | LIC1 | License check. Good for 72 hr without it |
| A-01 | ENG-A | Audio goes to the board |
| A-01 | SW1, FW1 | Network. FW1 passes traffic between the air, audio and server sides |
| A-01 | TRAF1 | Tomorrow's log at 4 pm. If it fails, Christian loads it off a thumb drive |
| A-02 | SW1, SW2 | Network audio, VLAN 40. SW1 runs it for both studios. Studio B is all on SW2 |
| A-03 | ENG-A, ENDEC1, CODEC-S1 | Air chain |
| A-03 | SW1, FW1, STL-A or STL-B | Path to tower |
| A-03 | Overland elevator cabinet | Both STL-A and STL-B go through it |
| A-03 | FW2, SW3, CODEC-T1, PROC-FM, TX-FM | Tower end |
| A-04 | ENG-A, ENDEC1, CODEC-S2, SW1, FW1, AM link | Path to AM |
| A-04 | CODEC-T2, TX-AM | AM end |
| A-05 | Internet (WAN1, then WAN2) | CAP polling |
| A-05 | DC1 | Looks up the CAP server name. The three off-air receivers do not need it |
| A-06 | STREAM1, SW1, FW1, fiber (WAN1) | Feed to stream host. No WAN2 |
| A-07 | TRAF1, HV1, NAS1 | Server and disks |
| A-07 | DC1 | Login |
| A-07 | SW1, FW1 | Desks reach the servers through FW1 |
| A-08 | TXMON1, STL-A or STL-B | FM readings |
| A-08 | AM link | AM readings |
| A-08 | HV1, SW1, FW1 | TXMON1 runs on HV1. No dial-in any more |
| A-09 | Fiber (WAN1), FW1, SW1, SW2 | Phones reach Red River over the fiber. Power comes from the switches |
| A-09 | DC1 | Gives phones their addresses when they restart |
| A-10 | NAS1, DC1 | Files and login |
| A-10 | SW1, SW2, FW1 | Newsroom desks reach the server through all three |
| A-11 | Internet (WAN1, then WAN2) | Cloud |
| A-12 | HV1 | DC1 runs there |
| A-12 | NAS1 | DC1's disk is there since 2026-08-11. HV1 needs DC1 to find NAS1, and DC1 needs NAS1 to start. That loop is why a cold start needs a hand |
| A-12 | SW1, FW1 | Everything off the server side reaches DC1 through FW1 |
| A-13 | BKP1, HV1, NAS1, internet (WAN1, then WAN2) | Backups. The first copy sits on the same box as the original |
| A-14 | LOGGER, SW1 | Recording |
| A-15 | FW1, DC1, fiber (WAN1) | VPN login |
| A-16 | Internet (WAN1, then WAN2) | Cloud |
| A-17 | CODEC-RX, SW1, FW1, fiber (WAN1) | Field kit calls the fiber address |
| A-18 | ? SW2 port 19, internet | ? See D-58 |

**Sheet: What backs up what**

| Thing | Working backup today? | Normal | Backup | How it switches | What the backup does NOT cover | Last tested |
|---|---|---|---|---|---|---|
| Studio internet | PARTLY | CPTC fiber, WAN1 | NorthPlains Airlink, WAN2 | FW1 switches by itself only if it loses CPTC's first box. For trouble farther out, do it by hand: pull the cable out of FW1 wan1 | Trouble at the CPTC Spearman office: both go through it. Phones, web stream, football kit, remote login, guest wifi and STL-B never move to WAN2. Power cut: both boxes are on one strip with no battery and no generator | FAILED for real 2026-08-18: did not switch, and Airlink was out too. Last good test 2024-11 |
| FM program feed | PARTLY | STL-A microwave, two hops by way of the Overland elevator | STL-B, codec over VPN: studio fiber &gt; CPTC &gt; elevator &gt; tower | FW1 and FW2 switch by themselves, about 12 sec in the February test | Elevator power or cabinet trouble: both feeds go through that one cabinet. Fiber out: STL-B is gone, it cannot use Airlink from the studio. Studio power cut longer than UPS-B. Also one each of SW1, FW1, FW2, SW3 and the codecs | 2026-02-10, before the relay (6/9) and the audio move (9/15). Not tested the way it is now |
| FM dead air | NO | Studio program | None today. EMRG-T player is powered and wired but has no USB stick | CODEC-T1 closes contact 1 after 10 sec | All of it until a stick is in | 2025-12-22, with a stick that is now missing. NO MEDIA 2026-10-08 |
| AM program feed | NO | AM link | none | - | All of it. No dead-air player at the AM site | - |
| AirCart | PARTLY | PLAY-A | PLAY-B, a VM on HV1 | AirCart takeover, automatic | NAS1 down: PLAY-B has no music of its own. HV1 down: PLAY-B goes with it. DC1 down: PLAY-B cannot sign on after a restart. NAS1 or HV1 down, PLAY-A should run about 48 hr by itself | 2026-05-19, with NAS1 up and before the 9/15 audio move |
| Studio A | PARTLY | Studio A, ENG-A | Studio B for the room and the board | By hand | ENG-A itself. Only ENG-A is wired to ENDEC1 and the codecs. Studio B also needs SW2 and the one cable to it, and has no UPS or generator | No test in folder |
| Music and spot library | PARTLY | NAS1 \\audio | Copy on NAS1 \\backup, Sundays. Cloud, weekly. PLAY-A keeps about 48 hr. (PLAY-B copy and NAS2 are gone) | PLAY-A uses its own. Cloud is by hand | NAS1 dying: original and first copy go together. Cloud can be a week behind and takes about a day and a half to pull down at full fiber speed | No restore test since NAS2 went. PLAY-B copy tested 2026-01-15, gone 5/19 |
| News files | PARTLY | NAS1 \\news | Copy on NAS1 \\backup and cloud, nightly | By hand | NAS1 dying leaves only the cloud copy, up to a day behind | No test in folder |
| SpotLedger data | PARTLY | TRAF1 SQL | Copy on NAS1 \\backup and cloud, nightly 11:30 pm | By hand | Up to a day of entries. The data is in the cloud but the TRAF1 server is not, so it would need a new server first | No test in folder |
| Servers (VM disks) | PARTLY | DC1, LIC1, TRAF1, BKP1 on NAS1. TXMON1, PLAY-B on HV1 disk | Copy on NAS1 \\backup, Sundays. No cloud copy. PLAY-B has no copy at all | Restore by hand | NAS1 dying: DC1, LIC1, TRAF1 and BKP1 and their copies all go together. Those would be built over from scratch. HV1 dying: nothing else here to run them on | 2025-09, from NAS2, which is gone. Not tested since |
| SW1, FW1 | NO | One of each | none | - | Either one down takes both stations, phones and internet. SW1 also has months of unsaved settings | - |
| SW1 to SW2 | NO | Port 47 | None. Port 48 cable was cut off in the remodel | - | Newsroom, Studio B, 4 phones, back wifi | 2025-09, with two cables. Does not count now |
| Studio power | PARTLY | Xcel | Generator, for panel EM only | Transfer switch, about 12 sec. UPS-A covers the gap | NOT on the generator: UPS-B (both roof radios, logger, stream), closet C4 (both internets), newsroom closet (SW2, ENG-B) and the rest of panel LP-2. UPS-A may not cover the gap: its battery failed the self test | 2026-02-28, before the 4/22 rewiring. Not tested since. Generator froze up in the 2/20 ice storm, gas line since heat taped |
| Elevator power (both FM feeds) | PARTLY | Elevator house power, Xcel | NorthPlains battery, about 4 hr | By itself | Anything over about 4 hr. No generator. They also cut this power once or twice a year for leg motor work, usually after milo harvest. ? Our radios may not be on the battery | No test in folder |
| FM tower power | YES | Tower panel | Propane generator, starts itself. Small UPS for the rack | By itself | TX-FM, PROC-FM and EMRG-T drop until the generator picks up | Generator run 10 min 2026-10-08, 80% propane |
| AM site power | NO | Xcel | UPS, 15 min, for RC-AMT, CODEC-T2 and the radio only | By itself | TX-AM is off the second Xcel is off | No test in folder |
| FM transmitter control | NO | TXMON1 / RC-FMT over STL-A or STL-B | None. Dial-in 806-555-0148 dead since 2026-08-01 | Drive to the tower | Any time both STL paths are down. From the road by VPN, the remote control answers over STL-A only | 2024-08. Line cancelled since |
| AM transmitter control | NO | TXMON1 / RC-AMT over AM link | none | Drive to the AM site | All of it | - |
| Phones | NO | Red River Voice over the fiber | None. No copper lines. No forward number set. Mobile app not turned on | Callers get voicemail | All of it | Down the whole time 2026-08-18 |
| Web stream | NO | STREAM1 over the fiber | none | - | All of it. Not set up to use WAN2 | Down the whole time 2026-08-18 |
| EAS alerts | YES | CAP over the internet, plus 3 off-air receivers | Each covers the other | By itself | ENDEC1 itself. If it loses power, programs still pass but alerts do not | Internet poll and all 3 receivers OK 2026-10-07 |
| Logins and names (DC1) | NO | DC1 | No second one. Copy on NAS1 \\backup, Sundays | Restore by hand | NAS1 or HV1 down. New logins, file shares, addresses and remote login all stop | - |
| Remote access | NO | SSL VPN on the fiber | none | - | Fiber out or DC1 out | - |
| Football / remotes | NO | Field kit over the fiber to CODEC-RX | none | - | Fiber out at the studio during a game | - |
| Air check recordings | NO | LOGGER | none | - | Not in any backup job | - |

**Sheet: Power**

| Breaker / source | Outlet | UPS | Feeds | On generator? | Runtime on battery |
|---|---|---|---|---|---|
| MDP (200 A, Xcel) &gt; MDP-10 &gt; transfer switch &gt; EM | - | - | Panel EM | Yes (22 kW natural gas, about 12 sec) |   |
| MDP &gt; MDP-12 &gt; LP-2 | - | - | Panel LP-2, new 2026-04-22. Not the same as "LP-2" on the EAS box, which is a radio station | NO |   |
| EM-7 | R-RK1 | UPS-A | SW1, FW1, HV1 (left cord), NAS1 (both cords), PLAY-A, ENG-A, SURF-A, CODEC-S1, CODEC-S2, CODEC-RX, ENDEC1 | Yes | 9 min on the card. Battery FAILED self test, do not count on it |
| LP2-14 | R-RK2 | UPS-B | HV1 (right cord), STL-1 radio, PTP-AM1 radio, LOGGER, STREAM1 | NO | 38 min |
| LP2-22 | phone closet C4 | none | Power strip: CPTC fiber box (ONT), NorthPlains brick. Old battery box on the wall is empty | NO | 0 |
| LP2-8 | newsroom closet N3 | none | SW2 (and through it SURF-B, AP-NEWS, 4 phones), ENG-B | NO | 0 |
| EM-13, 15 | - | none | Rack room AC | Yes | 0 |
| EM-2 | Studio A counter | none | PC-STA, monitors | Yes | 0 |
| EM-6 | front desk | none | PC-LORI, PRN-FRONT, PC-LUZ | Yes | 0 |
| EM-1, 4, 8, 10 | - | none | Studio A lights, hall and exit lights, furnace / water heater controls, Studio B lights | Yes | 0 |
| EM-5, EM-9, EM-11 | - | - | SPARE. Nothing on them. Door labels are old and wrong (phone closet, rack R-RK2, newsroom closet) | Yes |   |
| EM-12 | - | - | blank | - |   |
| LP2-2 | newsroom N1, N2 | none | PC-NEWS1, PC-NEWS2, PC-CHRIS, PC-WEI, newsroom TV | NO | 0 |
| LP2-6 | sales / conference | none | PC-VIK, conference room | NO | 0 |
| LP2-10 | production room | none | PC-PROD | NO | 0 |
| LP2-20 | copier | none | PRN-NEWS | NO | 0 |
| LP2-4, 12, 16/18, 24 | - | none | Break room, outside plugs and sign, newsroom minisplit, spare (24) | NO | 0 |
| SW1, SW2 (power over the network cable) | - | as the switch | SW1: AP-LOBBY, 6 phones. SW2: AP-NEWS, 4 phones, SURF-B | SW1 yes, SW2 NO | as the switch |
| FM tower panel | - | tower UPS | On the UPS: SW3, FW2, CODEC-T1, RC-FMT, STL-2. Not on it: TX-FM, PROC-FM, EMRG-T. ? NorthPlains radio and CAM-FMT: look next trip | Yes, propane | 10 min (Rev C figure) |
| Overland elevator house power | NorthPlains cabinet strip | NorthPlains battery | RELAY-A2, RELAY-B1, NorthPlains router and switch. ? Whether our two bricks are on the battery side: ask NorthPlains | NO | about 4 hr |
| AM site panel | - | AM UPS | RC-AMT, CODEC-T2, PTP-AM2. TX-AM is straight Xcel, no UPS | No | 15 min |

**Sheet: Power-up**

| POWER-UP: from a dark rack to on the air        HDB-BP-01 Rev D   2026-10-12 |   |   |   |   |
|---|---|---|---|---|
| PLANNED SHUTDOWN?  Do these while it is all still running:  1) Save SW1, box A below.   2) Check the tower player (EMRG-T) has a USB stick and does not say NO MEDIA.   3) Shut down HV1, then NAS1, then the UPS. AM has no backup and will be silent. |   |   |   |   |
| GET FIRST:  logins envelope from Luz's safe (stationadmin for SW1, root for HV1).  Rack laptop, Rack A drawer.  Heavy extension cord.  Flashlight. |   |   |   |   |
| LAPTOP:  plug it into SW1 port 2. On a normal day that is all. From a dark rack, the box that hands out addresses (DC1) is off, so set them by hand: IP 10.20.10.240, mask 255.255.255.0, gateway 10.20.10.1. Use the numbers below, names will not work yet. To "ping", open Command Prompt and type  ping … |   |   |   |   |
| A lot of this comes on by itself when the UPS comes on. That is fine. Go down the list in order and check each one before you lean on it. |   |   |   |   |
| Step | Turn on / check | Wait for | If it does not | Who |
| 1 | UPS-A (bottom of rack A) and UPS-B (bottom of rack B) on. Then look at the power strip in phone closet C4. | Green lights on both. Lights on the fiber box and the NorthPlains brick. | Generator running but UPS-B and C4 dead? They are NOT on the generator. Unplug them from the wall and run the cord to them from a Studio A counter plug. | Homer |
| 2 | SW1 (rack A, U3), then SW2 (newsroom closet). | About 4 min, port lights. | SW2 is on newsroom power, not the generator. Both stations can go on without it. | Homer |
| 3 | FW1 (rack A, U1). | About 3 min. | Nothing gets past the studio without it. Check its cord to UPS-A. | Homer |
| 4 | CHECK SW1. PuTTY to 10.20.20.2, log in stationadmin, type:<br>show vlan brief | The "40  AUDIO" line lists Gi1/0/10, 11, 12, 13, 16, 17, 18 and 22. | No 40 AUDIO line? SW1 woke up on its March settings and nothing will reach the air. Do box B now. Do not save first. | Homer |
| 5 | NAS1 (rack A, U14). | About 5 min. ping 10.20.20.6 answers. Go on to step 6 while it starts. | Do not do step 9 until it answers. | Homer |
| 6 | ENG-A (U24) and SURF-A. Then PLAY-A (U20). | Meters move. AirCart opens and plays. | PLAY-A should run about 48 hr off its own copy with no servers. Never tried from dark. If it will not open, keep going and come back after step 10. | Christian |
| 7 | ENDEC1 (U30), CODEC-S1 (U27), CODEC-S2 (U28). | Codecs show green. | Codecs dark or red with ENG-A up: go back to step 4. | Homer |
| 8 | LISTEN to 104.3 and 1310 on a real radio. | Audio on both. | AM fine, FM quiet: the trouble is at the elevator or the tower. See N-1.   Both quiet: UPS-B (roof radios), SW1 or FW1. | Christian |
| 9 | HV1 (rack A, U10). Already on? Leave it on. | About 8 min. ping 10.20.20.5 answers. | Both its cords, one on each UPS. | Homer |
| 10 | START DC1 BY HAND. It will not start by itself. Do box C. | About 5 min after the last line. ping 10.20.20.10 answers. | Nothing else on HV1 is right until this is. Stop here and do not skip it. | Homer |
| 11 | LIC1, TRAF1, BKP1: start each by hand, box C. TXMON1 and PLAY-B start by themselves. | About 10 min. ping 10.20.20.11, then .12 and .13. TXMON page shows readings. | PLAY-B needs DC1 to sign on. If AirCart is not open on PLAY-B, restart it, last line of box C. | Homer |
| 12 | ENG-B, SURF-B, STREAM1, LOGGER, CODEC-RX. | Studio B meters move. Stream plays on your cell phone. | Stream needs the fiber. It will not use Airlink. | Christian |
| 13 | Desk phones, PCs, printers. Call 806-555-0120 from a cell. | Desk phones ring. | Unplug a phone's network cable and plug it back in. No fiber, no phones. There are no copper lines. | Lori |
| BOX B: SW1 CAME BACK ON ITS MARCH SETTINGS.<br>PuTTY to 10.20.20.2, log in stationadmin. Type these in order, Enter after each. Then do step 4 again. |   | BOX A: SAVE SW1.  Only while it is working right.<br>PuTTY to 10.20.20.2, log in stationadmin. Type the line, press Enter, then Enter again. Wait for \[OK\]. |   |   |
| configure terminal<br>vlan 40<br>name AUDIO<br>interface range gi1/0/10 - 13 , gi1/0/16 - 18<br>switchport access vlan 40<br>interface gi1/0/22<br>switchport access vlan 40<br>interface gi1/0/1<br>switchport trunk allowed vlan 10,20,30,40,50,60,70,80<br>interface range gi1/0/3 - 4<br>switchport … |   | copy running-config startup-config |   |   |
|   |   | BOX C: START THE SERVERS.  NAS1 must answer first (step 5).<br>PuTTY to 10.20.20.5, log in root. Type each line, press Enter. (PuTTY refused? Browser to https://10.20.20.5, log in root, Host &gt; Actions &gt; Services &gt; Enable SSH.) |   |   |
|   |   | echo "10.20.20.6 nas1.hackberry.lan nas1" &gt;&gt; /etc/hosts<br>esxcfg-nas -r<br>esxcli storage nfs list<br>(want: nas-vmstore ... Accessible  true)<br>vim-cmd vmsvc/getallvms<br>(find DC1's number. It was 14 on 10/7)<br>(DC1 shows as invalid? vim-cmd vmsvc/reload 14)<br>vim-cmd vmsvc/power.on … |   |   |
| Boxes B and C were worked out from the 10/6 and 10/7 settings. Nobody has run this page from a dark rack since the changes. The last cold start was 2026-02-21. Ethan is back 10/28.   Luz: \_\_\_\_\_\_\_\_\_\_\_\_\_\_   Christian: \_\_\_\_\_\_\_\_\_\_\_\_\_\_   Ethan: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |

## HDB-Drawings\_RevD.pdf

[Open the file](output/HDB-Drawings_RevD.pdf) · PDF, 34 KB

```
--- page 1 of 5 ---
Sites and outside lines
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: ______________     2026-10-12
Not to scale. As found: settings 10/6-10/7, power walk 10/8.
SHEET
N-1
REV
D
STUDIO, 318 Main St
FW1
rack A U1
UPS-A
SW1
rack A U3
UPS-A
CODEC-S1 / S2
FM feed / AM feed
UPS-A
Fiber box (ONT)
closet C4, no battery
NOT on generator
Airlink dish
power brick in C4
NOT on generator
STL-1
roof radio  10.20.70.3
UPS-B, NOT on generator
PTP-AM1
roof radio  10.22.30.3
UPS-B, NOT on generator
Satellite kit
P: in the box, Luz's office
wan1
wan2
CPTC Spearman office
BOTH internets go through here
OVERLAND GRAIN ELEVATOR
Hwy 207. One cabinet, one strip, one mast.
Battery about 4 hr. No generator.
NorthPlains router
SPR-ELEV-2 (studio)  SPR-ELEV-N (tower)
RELAY-A2
10.20.70.4
faces studio
RELAY-B1
10.20.70.5
faces tower
? Our two power bricks on the battery side: ask NorthPlains
L-01 fiber
L-02
CPTC-EV-10088
L-04A
FM TOWER, CR 22 (11 mi NW)
Own propane generator, starts itself
Airlink dish
leg, 60 ft
? power
STL-2
leg, 80 ft
10.20.70.6, UPS
FW2
FortiGate 40F
10.21.30.1, UPS
SW3
10.21.30.2, UPS
EMRG-T player
NO USB STICK 10/8
plays nothing
CODEC-T1
FM feed, tower end
contact 1 > EMRG-T
PROC-FM, TX-FM
104.3
RC-FMT
remote control
dial-in is DEAD
CAM-FMT
10.21.30.50
L-06
L-04B
L-05
L-05
L-05
AM SITE, FM 760 (2 mi)
No generator
PTP-AM2
10.22.30.4, UPS
CODEC-T2
UPS
TX-AM 1310
straight Xcel
RC-AMT remote control on UPS
L-07 AM link, 5 GHz, one hop. NO BACKUP
WHAT BACKS UP WHAT TODAY
Internet: Airlink, partly. Only office PCs, servers and EAS move
over. CPTC office trouble takes both.
FM feed: STL-A microwave, then STL-B (L-05), by itself, 12 sec.
Both go through the elevator. STL-B needs the fiber.
FM dead air: NOTHING until a USB stick is in EMRG-T.
AM feed: nothing.
Phones: nothing. Copper lines are gone (L-08, L-09 removed
7/31).
FM remote control: network only. Otherwise drive out.
Studio power: generator runs UPS-A only. UPS-B, both internets
and the newsroom are NOT on it.
IF THIS HAPPENS
FM quiet, AM fine: elevator or tower. Call Overland and NorthPlains:
is the headhouse power off?
Both quiet: at the studio. Check UPS-B (roof radios), SW1, FW1,
ENG-A.
Power out, generator running: you have about 38 min. Run a cord
from a Studio A counter plug to UPS-B and the strip in closet C4, or
both stations go quiet.
Internet dead, fiber box lit: FW1 may not switch by itself. Pull the
cable from FW1 wan1. Put it back when CPTC is up. Phones and
stream will not move.
Rack went dark: use the Power-up page. SW1 and DC1 both need a
hand.
Before anybody cuts power to SW1: save it first. Power-up page,
box A.
WHO TO CALL (write them in)
Luz
NorthPlains Airlink
Overland Grain elevator
CPTC repair
Electrician
Ethan (back 10/28)
Solid = main   Dashed = internet or backup   Orange = STL-B   P = planned

--- page 2 of 5 ---
Studio racks and switch ports
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: ______________     2026-10-12
Not to scale. As found: settings 10/6-10/7, power walk 10/8.
SHEET
N-2
REV
D
RACK A
RACK B
U1
FW1
U3
SW1
SETTINGS NOT SAVED since 3/12
U10
HV1
runs DC1, PLAY-B + 4 more
U14
NAS1
both cords on UPS-A
U20
PLAY-A
U24
ENG-A
U27
CODEC-S1
U28
CODEC-S2
U30
ENDEC1
VLAN 30
U ?
CODEC-RX
new 8/27. ? slot: look in rack
U40
UPS-A
EM-7, generator. BAD BATTERY
U14
NAS2
R: removed 7/14
U20
PLAY-B (old PC)
R: now a VM on HV1
U22
LOGGER
U23
STREAM1
U40
UPS-B
LP2-14, NOT on generator
SW1, rack A
Port
Connected to
VLAN(s)
1
FW1 internal1
10,20,30,40,50,60,70,80 trunk
2
-
10
3
HV1 vmnic0
20,30,40 trunk
4
HV1 vmnic1
20,30,40 trunk
5
NAS1
20
6
- (was NAS2)
20 shut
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
40
11
ENG-A
40
12
CODEC-S1
40
13
CODEC-S2
40
14
- (was PLAY-B)
30 shut
15
ENDEC1
30
16
SURF-A
40
17
LOGGER
40
18
STREAM1
40
19
- (was PBX1)
50 shut
20
UPS-A
20
21
UPS-B
20
22
CODEC-RX
40
23
-
10
24
AP-LOBBY
10,60 trunk
25
PC-LUZ + phone
10 + 50
26
PC-LORI + phone
10 + 50
27
PC-VIK + phone
10 + 50
28
PC-PROD + phone
10 + 50
29
Conference room phone
10 + 50
30
PC-STA + phone
10 + 50
31
PRN-FRONT
10
32-46
-
10
47
SW2 port 23
10,20,40,50,60 trunk
48
DEAD CABLE
10,20,40,50,60 trunk
49-52
-
-
SW2, newsroom closet
Port
Connected to
VLAN(s)
1
PC-NEWS1 + phone
10 + 50
2
-
10 + 50
3
PC-CHRIS + phone
10 + 50
4
Break room phone
10 + 50
5
-
10
6
PC-WEI + phone
10 + 50
7
ENG-B
40
8
SURF-B
40
9
PC-NEWS2
10 + 50
10
AP-NEWS
10,60 trunk
11
-
10
12
PRN-NEWS
10
13-18
-
10
19
? UNKNOWN BOX
10
20-22
-
10
23
SW1 port 47
10,20,40,50,60 trunk
24
nothing
10,20,40,50,60 trunk
25-28
-
-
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
6
CAM-FMT
1
7-8
-
1
9-10
-
-
SW1 to SW2: One cable only, SW1 47 to SW2 23. Port 48's cable was
cut off in the remodel. If 47 goes, so do Studio B, the newsroom, 4
phones and the back wifi.
10 + 50: computer on VLAN 10, desk phone on VLAN 50, same jack.
? SW2-19: Raspberry Pi address code, behind the newsroom TV.
Unplug it and see if the radar picture stops.
Dashed box = removed this revision. Not shown: PBX1, on the shelf.

--- page 3 of 5 ---
VLANs and addresses
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: ______________     2026-10-12
Not to scale. As found: settings 10/6-10/7, power walk 10/8.
SHEET
N-3
REV
D
CPTC fiber (WAN1)
gw 203.0.113.65
Airlink (WAN2)
gw 198.51.100.33
FW1
wan1 203.0.113.66   wan2 198.51.100.34
gateway .1 on every VLAN
VLAN 10 OFFICE
10.20.10.0/24
PCs and laptops (DHCP)
AP-LOBBY .8
AP-NEWS .9
PRN-FRONT .20
PRN-NEWS .21
? unknown box .77
WAN1, then WAN2
VLAN 20 SERVERS
10.20.20.0/24
SW1 .2   SW2 .3
HV1 .5   NAS1 .6
DC1 .10
LIC1 .11
TRAF1 .12
BKP1 .13
TXMON1 .14
UPS-A .21  UPS-B .22
WAN1, then WAN2
VLAN 30 AIR
10.20.30.0/24
PLAY-A .11
PLAY-B .12
ENDEC1 .31
WAN1, then WAN2
VLAN 40 AUDIO
10.20.40.0/24
New 9/15
PLAY-A .11  PLAY-B .12
ENG-A .15   ENG-B .16
SURF-A .17  SURF-B .18
CODEC-S1 .21
CODEC-S2 .22
CODEC-RX .23
LOGGER .25
STREAM1 .26
WAN1 ONLY
VLAN 50 VOICE
10.20.50.0/24
10 desk phones
.101-.110 (DHCP)
WAN1 ONLY
VLAN 60 GUEST
10.20.60.0/24
Visitor wifi
.50-.199
WAN1 ONLY
VLAN 70 STL-FM
10.20.70.0/29
FW1 .1   FW2 .2
STL-1 .3
RELAY-A2 .4
RELAY-B1 .5
STL-2 .6
no internet
VLAN 80 STL-AM
10.22.30.0/24
PTP-AM1 .3
PTP-AM2 .4
CODEC-T2 .21
RC-AMT .31
TX-AM .40
no internet
FW2, FM tower
FMT LAN 10.21.30.0/24   SW3 .2
CODEC-T1 .21   RC-FMT .31   TX-FM .40
PROC-FM .41   CAM-FMT .50
wan 198.51.100.130 (Airlink)
STL-A, by way of the elevator
VPN to-fmt (STL-B), over WAN1 only
Way out to the internet
VLANs 10, 20, 30: WAN1, then WAN2 if WAN1 is down.
VLANs 40, 50, 60: WAN1 only. There is no rule to send them out WAN2. That is the web stream, the desk phones and visitor wifi.
When FW1 switches: only if it cannot reach 203.0.113.65, CPTC's first box. Trouble past there (8/18) does not trip it.
Coming in, all on WAN1: remote staff on the SSL VPN (checked by DC1), field kit on udp 9000-9001 to CODEC-RX, and the tower VPN.
Addresses: DC1 hands them out on 10 and 50. FW1 does 60. The rest are set by hand.
ENDEC1: still on 30. Ticket HDB-26-026 says 40. It works, leave it alone.
P: satellite goes on WAN2 in place of Airlink, week of 11/16. Not in yet.

--- page 4 of 5 ---
Applications and what they lean on
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: ______________     2026-10-12
Not to scale. As found: settings 10/6-10/7, power walk 10/8.
SHEET
N-4
REV
D
APPLICATIONS
RUNS ON
LEANS ON
NAS1
HV1
DC1
LIC1
SW1
SW2
FW1
Fiber
(WAN1)
Airlink
(WAN2)
STL-A /
STL-B
AM
link
ENG-A
ENDEC1
A-01 AirCart playout
PLAY-A, PLAY-B
A-02 Studio mixing
ENG-A/B, SURF-A/B
A-03 FM program feed
CODEC-S1 > CODEC-T1
A-04 AM program feed
CODEC-S2 > CODEC-T2
A-05 EAS
ENDEC1
A-06 Web stream
STREAM1 > Headwater
A-07 SpotLedger
TRAF1
A-08 Transmitter control
TXMON1, RC-FMT, RC-AMT
A-09 Phones
Red River Voice (cloud)
A-10 News files
NAS1 \news
A-11 Email and office apps
Microsoft 365 (cloud)
A-12 Logins and names
DC1
A-13 Backups
BKP1 > NAS1 + cloud
A-14 Air check logger
LOGGER
A-15 Remote access
FW1 + DC1
A-16 Wire service
cloud
A-17 Football / remotes
FIELD KIT > CODEC-RX
A-18 Newsroom radar picture
? unknown box, SW2-19
stops without it
part of it stops, or something else covers for a while
The start-up loop. HV1 finds NAS1 by name. Only DC1 knows the names.
DC1's disk is on NAS1. So after a dark start HV1 cannot find NAS1 and DC1
cannot start. Somebody has to do it by hand: Power-up page, box C.
Disks on NAS1: DC1, LIC1, TRAF1, BKP1. On HV1's own disk: TXMON1,
PLAY-B.
Anything that needs DC1 also needs HV1 and NAS1, because DC1 runs on
one and lives on the other.
HV1
DC1
NAS1
names
disk
HV1 has to find NAS1 before it can start DC1
PLAY-A alone: about 48 hr of music on its own drive, 72 hr on the license.
PLAY-B keeps none and is gone if HV1 or NAS1 is gone.
STL-A / STL-B: both FM paths go through the Overland elevator
cabinet. STL-B also needs the fiber and CPTC.
4 pm: TRAF1 sends AirCart the log every day at 4 pm. If it fails,
Christian loads it off a thumb drive.

--- page 5 of 5 ---
Studio power
Hackberry Draw Broadcasting LLC, Spearman, Texas
HDB-BP-01     Drawn: ______________     2026-10-12
Not to scale. As found: settings 10/6-10/7, power walk 10/8.
SHEET
N-5
REV
D
Xcel
transformer
MDP
200 A
Generator
22 kW natural gas
Transfer switch
about 12 sec
Panel EM
ON GENERATOR
MDP-10
Panel LP-2
new 4/22/26
NO GENERATOR
MDP-12
ON THE GENERATOR
NOT ON THE GENERATOR
UPS-A, R-RK1
card says 9 min
BATTERY FAILED 10/1
SW1, FW1, HV1 (left cord), NAS1 (both cords), PLAY-A, ENG-A, SURF-A,
CODEC-S1, CODEC-S2, CODEC-RX, ENDEC1
Rack room AC
no UPS
30 A
Plugs and lights
no UPS
EM-2 Studio A counter. EM-6 front desk: PC-LORI, PC-LUZ, PRN-FRONT. EM-1, 4, 8,
10 lights and heat controls
SPARE
door labels are wrong
EM-5, EM-9 and EM-11 have nothing on them. They used to feed closet C4, UPS-B
and the newsroom closet
EM-7
EM-13/15
see list
EM-5, 9, 11
UPS-B, R-RK2
38 min
HV1 (right cord), both roof radios (STL-1 and PTP-AM1), LOGGER, STREAM1. When
it runs down, both stations lose the studio
Phone closet C4
no UPS. Off at once
CPTC fiber box (ONT) and NorthPlains brick. Takes phones, stream and STL-B with it
Newsroom closet N3
no UPS. Off at once
SW2 (SURF-B, AP-NEWS, 4 phones) and ENG-B
Everything else
no UPS
LP2-2 news PCs and TV. LP2-4 break room. LP2-6 sales, conference. LP2-10
production. LP2-12 outside, sign. LP2-16/18 minisplit. LP2-20 copier. LP2-24 spare
LP2-14
LP2-22
LP2-8
see list
When Xcel goes out at the studio, as wired today
Right away: both internets, phones, web stream, SW2, Studio B, news PCs. STL-B is gone,
so FM is down to STL-A.
First 12 sec: UPS-A has to carry the main rack. With its battery bad, it may drop.
At about 38 min: UPS-B quits. Roof radios go dark. FM and AM both go quiet. No USB stick
at the tower, so nothing plays there.
If the elevator is out too: its battery is about 4 hr. ? Ours may not be on it.
If the AM site is out too: TX-AM is off right away.
Stopgap
Unplug UPS-B and the C4 strip from the wall. Run a heavy cord to each from a Studio A
counter plug (EM-2).
Other sites
FM tower: own propane generator. UPS (10 min) has SW3,
FW2, CODEC-T1, RC-FMT, STL-2. TX-FM, PROC-FM,
EMRG-T on the panel.
Elevator: house power, NorthPlains battery about 4 hr, no
generator.
AM site: no generator. UPS 15 min has RC-AMT, CODEC-T2,
PTP-AM2. Not TX-AM.
UPS cards: UPS-A 10.20.20.21, UPS-B 10.20.20.22
Generator last tested 2/28, before the 4/22 rewiring. It froze up in the 2/20 ice
storm. Gas line has been heat taped since.
Panel "LP-2" is not the "LP-2" on the EAS box. That one is a radio station.
```

## HDB-RevD\_Note.docx

[Open the file](output/HDB-RevD_Note.docx) · Word document, 39 KB

**To:** Luz Stone, Benjamin Thibodeaux **From:** Continuity **Date:** October 12, 2026

**Subject:** Systems blueprint Rev D, and what we found bringing it up to date

Benjamin, the March blueprint is not good any more. Please do not send it. Rev D is ready, and it matches what Ethan and Homer found October 6 to 8.

Several backups the March copy counts on are no longer there. The biggest one: **if the studio loses power for more than about 38 minutes, both stations go quiet, even with the generator running.** The radios on our roof were moved off the generator in April.

Two things cannot wait: saving the main switch (1) and the October 24 battery job (2).

##### What we need from you

|     | **What**                                                                                                                                                                                                                                                               | **Who**             | **By when**          | **Cost**                |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|----------------------|-------------------------|
| 1   | **Save the main network switch (SW1).** It has not saved its settings since March 12. If it loses power at all, it wakes up on the March settings and both stations go quiet. Steps are in box A on the Power-up page.                                                 | Homer               | Today                | Free                    |
| 2   | **Put off the October 24 battery job.** We suggest Saturday, October 31, with Ethan back and 1 and 3 done. Reasons are below.                                                                                                                                          | Luz decides         | This week            | Free                    |
| 3   | **Put a USB stick in the emergency player at the FM tower.** The Christmas one is gone and the player has nothing to play. Use regular music and station IDs, then test it.                                                                                            | Christian, Homer    | This week            | A stick                 |
| 4   | **Get the tower dial-in line back, 806-555-0148.** It was one of the three old lines cancelled in July. It was the only way to run the FM transmitter with the network down. CPTC gives the number away after October 29.                                              | Luz OKs, Lori calls | Oct 29 at the latest | \$35, then \$47 a month |
| 5   | **Set a forward number on the new phones**, to somebody's cell. Today, if the fiber or the power goes, callers only get voicemail. There are no copper lines to fall back on.                                                                                          | Lori                | This week            | Ask Red River           |
| 6   | **Call Overland Grain and NorthPlains.** Both FM feeds now run through one cabinet on the elevator. Overland cuts that power once or twice a year, usually after milo harvest, and does not have our number. Ask NorthPlains if our radios there are on their battery. | Luz                 | This week            | Free                    |
| 7   | **Have the electrician move three circuits back to the generator panel:** rack B battery (UPS-B), phone closet, newsroom closet. Their old breakers are sitting empty. Add a small battery in the phone closet. Until then Homer can run a cord in an outage, see N-1. | Luz, Homer          | Get a quote now      | Quote                   |
| 8   | **Decide on a second box for backups.** Since July the copies sit on the same machine as the originals.                                                                                                                                                                | Luz, Ethan          | After Oct 28         | Quote                   |

##### Why not October 24

The plan is to turn everything off, change the UPS-A battery and be back in 20 minutes, with FM on the tower player. As things stand:

- The tower player is empty, so FM would be dead air. AM has no backup of any kind.

- Turning off UPS-A restarts SW1, which brings back the March settings unless it has been saved.

- The servers no longer start by themselves. Since August, two of them each wait on the other. The new Power-up page gets around it by hand, but nobody has tried it yet.

- The waits on the March sheet add up to about 30 minutes before the first audio. And Ethan is out of reach until the 28th.

The battery does need changing. It failed its test October 1, and until it is replaced a short power blip could drop the main rack. Homer, please read the model number off UPS-A. Many like it let you change the battery with everything running. If this one does, no shutdown is needed.

##### What the March copy says, and what is true today

| **March says**                              | **Today**                                                                                                                                                     |
|---------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Everything in the racks is on the generator | Only rack A is. The roof radios for both stations, both internet boxes and the newsroom are not. The generator has not been tested since the April 22 wiring. |
| Airlink backs up the fiber                  | Only for trouble on our own fiber line. Both go through the same CPTC office, and on August 18 both went down. Phones and the web stream never switch over.   |
| FM has two separate ways to the tower       | Two ways, but both go through the elevator cabinet. AM still has one way and no backup.                                                                       |
| The tower player covers dead air            | It is empty.                                                                                                                                                  |
| PLAY-B has its own copy of the music        | Not since May. If the file server (NAS1) dies, PLAY-A can run about 48 hours alone and PLAY-B has nothing.                                                    |
| Backups go to a separate box                | They go to the same box as the originals. Music (weekly), news and SpotLedger (nightly) also go off site. The servers themselves do not.                      |
| Plain phones and tower dial-in on copper    | Cancelled July 31.                                                                                                                                            |

**Also new in Rev D:** hosted phones, a new stream company, studio audio on its own network, the football kit, the tower camera, and one working cable to the newsroom instead of two. The satellite kit is shown as planned. It is not a backup yet.

##### Benjamin

Rev D shows things as they were found, including what is broken. If any of the fixes get done before the 23rd, tell us and we will reissue it, so the underwriter never holds a paper that claims something we do not have. If they already have Rev C, tell them it is replaced. Both files show network addresses, and the workbook says where the passwords are kept. Ask if sheets N-1 and N-5 and the "What backs up what" tab are enough, and send them privately.

##### When Ethan is back, before the satellite goes in (week of 11/16)

He needs to make the servers start by themselves, let the phones, stream and backup FM feed use the second internet, and fix when it switches over. Without that the satellite will not help them. **When it goes in, drop only the studio half of the NorthPlains agreement.** The tower's internet and our spot on the elevator are on the same agreement.

##### What we could not pin down

There is a small box behind the newsroom TV that nobody can account for. Homer, unplug its network cable and see if the radar picture stops. If nobody claims it, leave it unplugged. The other open items, and who can settle each, are on the Cover tab. The "By" and "Drawn" lines are blank for you to fill in.
