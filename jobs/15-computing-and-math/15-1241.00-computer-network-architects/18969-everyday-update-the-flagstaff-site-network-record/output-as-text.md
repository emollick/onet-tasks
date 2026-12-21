# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NR-FLG-DC\_rev7.xlsx

[Open the file](output/NR-FLG-DC_rev7.xlsx) · Excel workbook, 47 KB

**Sheet: Cover**

| Elden Ridge Foodservice Distributors |   |   |   |   |   |
|---|---|---|---|---|---|
| Site Network Record: Flagstaff Distribution Center (FLG-DC) |   |   |   |   |   |
| Document no. | NR-FLG-DC |   |   |   |   |
| Revision | 7 |   |   |   |   |
| Revision date | 2026-06-12 |   |   |   |   |
| Prepared by | Christine Martin |   |   |   |   |
| Approved by | Pending |   |   |   |   |
| Format | NET-STD-004 |   |   |   |   |
| Companion drawing | NR-FLG-DC diagram, rev 7 |   |   |   |   |
| Revision history |   |   |   |   |   |
| Rev | Date | Prepared by | Approved by | What changed |   |
| 1 | 2018-09-14 | J. Evans | H. Harper | First issue, after the move from the Butler Ave warehouse |   |
| 2 | 2020-03-06 | J. Evans | H. Harper | Cooler 1 and dock jacks added; IDF-C built |   |
| 3 | 2021-10-22 | J. Evans | H. Harper | Cameras moved to VLAN 80; NVR01 replaced |   |
| 4 | 2023-05-12 | J. Evans | H. Harper | Firewall pair and Kendrick backup circuit |   |
| 5 | 2024-08-30 | J. Evans | H. Harper | Wireless controller and AP replacement (18 APs) |   |
| 6 | 2026-02-20 | J. Evans | H. Harper | Sales 205 desks rearranged; signage TV; ESX hosts replaced; Link IDs added |   |
| 7 | 2026-06-12 | C. Martin | Pending | CHG-2641: all switches replaced and repatched, 2026-06-06 and 06-07. Two 10G uplinks to each closet (second one to IDF-C, L-28, is down until the 2026-06-23 repair); hosts and NAS on 10G. Management now VLAN 10, refrigeration VLAN 70, unused ports VLAN 999. Added jacks B1-45, B1-46, C1-21, C1-22, … |   |
| Port summary |   |   |   |   |   |
| Switch | Total ports | ACTIVE | PATCHED | SPARE | FAULTY |
| FLG-MDF-CS01 | 64 | 51 | 2 | 11 | 0 |
| FLG-IDFA-AS01 | 52 | 40 | 4 | 8 | 0 |
| FLG-IDFB-AS01 | 52 | 44 | 2 | 5 | 1 |
| FLG-IDFC-AS01 | 28 | 22 | 2 | 4 | 0 |
| Site total | 196 | 157 | 10 | 28 | 1 |

**Sheet: Devices**

| Hostname | Role | Make / model | Serial | Asset tag | Software | Mgmt IP | Mgmt VLAN | Closet | Rack / U | Power | Support ends | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FLG-MDF-CS01 | Core, stack member 1 | Cisco C9300-24P | FOC2948Y0QT | ERF-IT-0871 | IOS XE 17.12.4 | 10.20.10.1 | 10 | MDF | R1 U30 | UPS-MDF outlets 20, 21 | 2031-05-31 | Stack active. Support contract 205118834 |
| FLG-MDF-CS01 | Core, stack member 2 | Cisco C9300-24P | FOC2948Y17B | ERF-IT-0872 | IOS XE 17.12.4 | 10.20.10.1 | 10 | MDF | R1 U29 | UPS-MDF outlets 22, 23 | 2031-05-31 | Stack standby. Support contract 205118834 |
| FLG-IDFA-AS01 | Access, 2nd floor office | Cisco C9200L-48P-4X | FOC2951L4WN | ERF-IT-0873 | IOS XE 17.12.4 | 10.20.10.11 | 10 | IDF-A | Cab A U8 | UPS-IDFA outlet 1 | 2031-05-31 | Support contract 205118834 |
| FLG-IDFB-AS01 | Access, dry warehouse | Cisco C9200L-48P-4X | FOC2951L4ZK | ERF-IT-0874 | IOS XE 17.12.4 | 10.20.10.12 | 10 | IDF-B | Cab B U7 | UPS-IDFB outlet 2 | 2031-05-31 | Support contract 205118834 |
| FLG-IDFC-AS01 | Access, cooler, freezer and dock | Cisco C9200L-24P-4X | FOC2950L2HC | ERF-IT-0875 | IOS XE 17.12.4 | 10.20.10.13 | 10 | IDF-C | Cab C U6 | UPS-IDFC outlet 1 | 2031-05-31 | Running on one 10G uplink, see L-28. Support contract 205118834 |
| FLG-MDF-FW01 | Firewall, HA primary | Fortinet FortiGate 100F | FG100FTK22014873 | ERF-IT-0702 | FortiOS 7.2.11 | 10.20.10.5 | 10 | MDF | R1 U35 | UPS-MDF outlets 5, 6 | 2028-04-30 | Priority 200 |
| FLG-MDF-FW02 | Firewall, HA secondary | Fortinet FortiGate 100F | FG100FTK22014902 | ERF-IT-0703 | FortiOS 7.2.11 | 10.20.10.6 | 10 | MDF | R1 U34 | UPS-MDF outlets 7, 8 | 2028-04-30 | Priority 100 |
| FLG-MDF-WLC01 | Wireless controller | Cisco C9800-L-C-K9 | FCL2731M0SW | ERF-IT-0766 | IOS XE 17.12.4 | 10.20.45.5 | 45 | MDF | R1 U32 | UPS-MDF outlet 9 | 2027-08-31 | All SSIDs are switched centrally |

**Sheet: VLANs**

| VLAN | Name | Subnet | Gateway | Gateway on | DHCP | Carried on | Purpose | Notes |
|---|---|---|---|---|---|---|---|---|
| 10 | MGMT-NET | 10.20.10.0/24 | 10.20.10.1 | FLG-MDF-CS01 | None, static only | FLG-MDF-CS01, FLG-IDFA-AS01, FLG-IDFB-AS01, FLG-IDFC-AS01 | Switch, firewall, virtual host, storage and UPS management |   |
| 20 | OFFICE-DATA | 10.20.20.0/23 | 10.20.20.1 | FLG-MDF-CS01 | DC01, 10.20.20.50 - 10.20.21.250 | FLG-MDF-CS01, FLG-IDFA-AS01, FLG-IDFB-AS01, FLG-IDFC-AS01 | Office and dock PCs, office SSID |   |
| 30 | VOICE | 10.20.30.0/24 | 10.20.30.1 | FLG-MDF-CS01 | DC01, 10.20.30.50 - .250 | FLG-MDF-CS01, FLG-IDFA-AS01, FLG-IDFB-AS01, FLG-IDFC-AS01 | Desk and wall phones, VG01 |   |
| 40 | WMS-HANDHELD | 10.20.40.0/23 | 10.20.40.1 | FLG-MDF-CS01 | DC01, 10.20.40.20 - 10.20.41.250 | FLG-MDF-CS01 | Warehouse handhelds and voice-pick headsets, WMS SSID | Wireless only |
| 45 | WLAN-AP | 10.20.45.0/24 | 10.20.45.1 | FLG-MDF-CS01 | DC01, 10.20.45.100 - .200, APs on reservations | FLG-MDF-CS01, FLG-IDFA-AS01, FLG-IDFB-AS01, FLG-IDFC-AS01 | Access points and controller |   |
| 50 | PRINT-DEVICE | 10.20.50.0/24 | 10.20.50.1 | FLG-MDF-CS01 | DC01, reservations only | FLG-MDF-CS01, FLG-IDFA-AS01, FLG-IDFB-AS01, FLG-IDFC-AS01 | Printers, label printers, time clocks, floor devices |   |
| 60 | SERVERS | 10.20.60.0/24 | 10.20.60.1 | FLG-MDF-CS01 | None, static only | FLG-MDF-CS01 | Virtual servers and storage |   |
| 70 | REFRIG-CTRL | 10.20.70.0/25 | 10.20.70.1 | FLG-MDF-CS01 | None, static only | FLG-MDF-CS01, FLG-IDFC-AS01 | Refrigeration supervisor and controllers, ammonia leak panel | Mask is 255.255.255.128 |
| 80 | CCTV-ACS | 10.20.80.0/24 | 10.20.80.1 | FLG-MDF-CS01 | None, static only | FLG-MDF-CS01, FLG-IDFA-AS01, FLG-IDFB-AS01, FLG-IDFC-AS01 | Cameras, NVR, door access |   |
| 90 | GUEST | 10.20.90.0/24 | 10.20.90.1 | FLG-MDF-FW01/02 | Firewall, 10.20.90.10 - .250 | FLG-MDF-CS01 | Guest SSID | No address on the core. Internet only |
| 255 | FW-TRANSIT | 10.20.255.0/29 | 10.20.255.1 | FLG-MDF-FW01/02 | None, static only | FLG-MDF-CS01 | Core to firewall. Core side is 10.20.255.2 | Default route from the core points here |
| 901 | WAN-A-OUTSIDE | n/a | n/a | n/a | n/a | FLG-MDF-CS01 | Splits the Summit Mesa handoff to both firewalls | Layer 2 only |
| 902 | WAN-B-OUTSIDE | n/a | n/a | n/a | n/a | FLG-MDF-CS01 | Splits the Kendrick handoff to both firewalls | Layer 2 only |
| 998 | NATIVE-UNUSED | n/a | n/a | n/a | n/a | FLG-MDF-CS01, FLG-IDFA-AS01, FLG-IDFB-AS01, FLG-IDFC-AS01 | Untagged VLAN on trunks. Carries nothing | Reserved. No address |
| 999 | PARKED | n/a | n/a | n/a | n/a | FLG-MDF-CS01, FLG-IDFA-AS01, FLG-IDFB-AS01, FLG-IDFC-AS01 | Where unused ports are parked, shut down | Reserved. No address |

**Sheet: Links**

| Link ID | A device | A port | Z device | Z port | Port-channel | Speed | Media | Strands | VLANs | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L-01 | FLG-MDF-CS01 | Te1/1/1 | FLG-IDFA-AS01 | Te1/1/1 | Po11 / Po1 | 10G | OM4 fiber, SFP-10G-SR-S | FT-A 1-2 | 10,20,30,45,50,80 | UP |   |
| L-02 | FLG-MDF-CS01 | Te1/1/2 | FLG-IDFB-AS01 | Te1/1/1 | Po12 / Po1 | 10G | OS2 fiber, SFP-10G-LR-S | FT-B 1-2 | 10,20,30,45,50,80 | UP |   |
| L-03 | FLG-MDF-CS01 | Te1/1/3 | FLG-IDFC-AS01 | Te1/1/1 | Po13 / Po1 | 10G | OS2 fiber, SFP-10G-LR-S | FT-C 1-2 | 10,20,30,45,50,70,80 | UP | The only working leg to IDF-C until L-28 is repaired |
| L-04 | FLG-MDF-CS01 | Gi1/0/1 | FLG-MDF-FW01 | port1 | Po21 | 1G | Cat6 patch |   | 90,255 | UP | Inside trunk |
| L-05 | FLG-MDF-CS01 | Gi2/0/1 | FLG-MDF-FW01 | port2 | Po21 | 1G | Cat6 patch |   | 90,255 | UP | Inside trunk |
| L-06 | FLG-MDF-CS01 | Gi1/0/2 | FLG-MDF-FW02 | port1 | Po22 | 1G | Cat6 patch |   | 90,255 | UP | Inside trunk |
| L-07 | FLG-MDF-CS01 | Gi2/0/2 | FLG-MDF-FW02 | port2 | Po22 | 1G | Cat6 patch |   | 90,255 | UP | Inside trunk |
| L-08 | FLG-MDF-FW01 | ha1 | FLG-MDF-FW02 | ha1 | none | 1G | Cat6 patch |   | n/a | UP | HA heartbeat |
| L-09 | FLG-MDF-FW01 | ha2 | FLG-MDF-FW02 | ha2 | none | 1G | Cat6 patch |   | n/a | UP | HA heartbeat |
| L-10 | FLG-MDF-CS01 | Gi1/0/7 | FLG-MDF-WLC01 | Tw0/0/0 | Po23 | 1G | Cat6 patch |   | 20,40,45,90 | UP |   |
| L-11 | FLG-MDF-CS01 | Gi2/0/7 | FLG-MDF-WLC01 | Tw0/0/1 | Po23 | 1G | Cat6 patch |   | 20,40,45,90 | UP |   |
| L-12 | FLG-MDF-CS01 | Te1/1/5 | ESX01 | vmnic0 | none | 10G | Twinax 3 m, SFP-H10GB-CU3M |   | 10,60 | UP |   |
| L-13 | FLG-MDF-CS01 | Te2/1/5 | ESX01 | vmnic1 | none | 10G | Twinax 3 m, SFP-H10GB-CU3M |   | 10,60 | UP |   |
| L-14 | FLG-MDF-CS01 | Te1/1/6 | ESX02 | vmnic0 | none | 10G | Twinax 3 m, SFP-H10GB-CU3M |   | 10,60 | UP |   |
| L-15 | FLG-MDF-CS01 | Te2/1/6 | ESX02 | vmnic1 | none | 10G | Twinax 3 m, SFP-H10GB-CU3M |   | 10,60 | UP |   |
| L-16 | FLG-MDF-CS01 | Te1/1/7 | NAS01 | LAN5 | Po20 | 10G | Twinax 3 m, SFP-H10GB-CU3M |   | 60 | UP |   |
| L-17 | FLG-MDF-CS01 | Te2/1/7 | NAS01 | LAN6 | Po20 | 10G | Twinax 3 m, SFP-H10GB-CU3M |   | 60 | UP |   |
| L-18 | FLG-MDF-CS01 sw1 | Stack 1 | FLG-MDF-CS01 sw2 | Stack 2 | none | StackWise-480 | STACK-T1-50CM |   | n/a | UP | Stack ring is full |
| L-19 | FLG-MDF-CS01 sw1 | Stack 2 | FLG-MDF-CS01 sw2 | Stack 1 | none | StackWise-480 | STACK-T1-50CM |   | n/a | UP | Stack ring is full |
| L-20 | FLG-MDF-CS01 | Gi1/0/3 | Summit Mesa Fiber NID | Port 1 | none | 1G | Cat6 patch |   | 901 | UP | WAN-A handoff |
| L-21 | FLG-MDF-CS01 | Gi1/0/4 | FLG-MDF-FW01 | wan1 | none | 1G | Cat6 patch |   | 901 | UP |   |
| L-22 | FLG-MDF-CS01 | Gi2/0/4 | FLG-MDF-FW02 | wan1 | none | 1G | Cat6 patch |   | 901 | UP |   |
| L-23 | FLG-MDF-CS01 | Gi2/0/3 | Kendrick Wireless PoE injector | LAN | none | 1G | Cat6 patch |   | 902 | UP | WAN-B handoff |
| L-24 | FLG-MDF-CS01 | Gi1/0/5 | FLG-MDF-FW01 | wan2 | none | 1G | Cat6 patch |   | 902 | UP |   |
| L-25 | FLG-MDF-CS01 | Gi2/0/5 | FLG-MDF-FW02 | wan2 | none | 1G | Cat6 patch |   | 902 | UP |   |
| L-26 | FLG-MDF-CS01 | Te2/1/1 | FLG-IDFA-AS01 | Te1/1/2 | Po11 / Po1 | 10G | OM4 fiber, SFP-10G-SR-S | FT-A 3-4 | 10,20,30,45,50,80 | UP |   |
| L-27 | FLG-MDF-CS01 | Te2/1/2 | FLG-IDFB-AS01 | Te1/1/2 | Po12 / Po1 | 10G | OS2 fiber, SFP-10G-LR-S | FT-B 3-4 | 10,20,30,45,50,80 | UP |   |
| L-28 | FLG-MDF-CS01 | Te2/1/3 | FLG-IDFC-AS01 | Te1/1/2 | Po13 / Po1 | 10G | OS2 fiber, SFP-10G-LR-S | FT-C 3-4 | 10,20,30,45,50,70,80 | DOWN | No light. Strands 3-4 read 11 dB loss at the IDF-C end. Both ends are patched and configured, so it should come up by itself once the fiber is fixed. Repair booked 2026-06-23 |

**Sheet: Port Map**

| Switch | Port | Status | Mode | VLAN(s) | Voice VLAN | Port-channel | Speed | PoE (W) | Jack | Location | Connected device | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FLG-MDF-CS01 | Gi1/0/1 | ACTIVE | trunk | 90,255 |   | Po21 | 1G |   | direct | MDF R1 | FLG-MDF-FW01 port1 | Link L-04 |
| FLG-MDF-CS01 | Gi1/0/2 | ACTIVE | trunk | 90,255 |   | Po22 | 1G |   | direct | MDF R1 | FLG-MDF-FW02 port1 | Link L-06 |
| FLG-MDF-CS01 | Gi1/0/3 | ACTIVE | access | 901 |   |   | 1G |   | direct | MDF R1 | Summit Mesa Fiber NID | Link L-20 |
| FLG-MDF-CS01 | Gi1/0/4 | ACTIVE | access | 901 |   |   | 1G |   | direct | MDF R1 | FLG-MDF-FW01 wan1 | Link L-21 |
| FLG-MDF-CS01 | Gi1/0/5 | ACTIVE | access | 902 |   |   | 1G |   | direct | MDF R1 | FLG-MDF-FW01 wan2 | Link L-24 |
| FLG-MDF-CS01 | Gi1/0/6 | ACTIVE | access | 10 |   |   | 1G |   | direct | MDF R1 | FLG-MDF-FW01 mgmt |   |
| FLG-MDF-CS01 | Gi1/0/7 | ACTIVE | trunk | 20,40,45,90 |   | Po23 | 1G |   | direct | MDF R1 | FLG-MDF-WLC01 Tw0/0/0 | Link L-10 |
| FLG-MDF-CS01 | Gi1/0/8 | ACTIVE | access | 10 |   |   | 1G |   | direct | MDF R1 | ESX01-IDRAC |   |
| FLG-MDF-CS01 | Gi1/0/9 | ACTIVE | access | 10 |   |   | 1G |   | direct | MDF R1 | NAS01-MGMT |   |
| FLG-MDF-CS01 | Gi1/0/10 | ACTIVE | access | 80 |   |   | 1G |   | direct | MDF R1 | NVR01 |   |
| FLG-MDF-CS01 | Gi1/0/11 | ACTIVE | access | 30 |   |   | 1G |   | direct | MDF R1 | VG01 |   |
| FLG-MDF-CS01 | Gi1/0/12 | SPARE | access | 999 |   |   |   |   |   |   |   |   |
| FLG-MDF-CS01 | Gi1/0/13 | ACTIVE | access | 20 | 30 |   | 1G | 6.4 | M1-01 | Dispatch, desk 1 | SEP2C3124160F44 + PC |   |
| FLG-MDF-CS01 | Gi1/0/14 | ACTIVE | access | 20 | 30 |   | 1G | 6.4 | M1-02 | Dispatch, desk 2 | SEP2C31245580B6 + PC |   |
| FLG-MDF-CS01 | Gi1/0/15 | ACTIVE | access | 20 | 30 |   | 1G | 6.4 | M1-03 | Dispatch, desk 3 | SEP2C312487BC2B + PC |   |
| FLG-MDF-CS01 | Gi1/0/16 | ACTIVE | access | 20 | 30 |   | 1G | 6.4 | M1-04 | Dispatch, desk 4 | SEP2C31246395CF + PC |   |
| FLG-MDF-CS01 | Gi1/0/17 | ACTIVE | access | 50 |   |   | 1G |   | M1-05 | Dispatch, printer stand | PRN-01 |   |
| FLG-MDF-CS01 | Gi1/0/18 | ACTIVE | access | 20 | 30 |   | 1G | 3.8 | M1-07 | Driver lounge, wall phone | SEP2C3124C4F96A |   |
| FLG-MDF-CS01 | Gi1/0/19 | ACTIVE | access | 45 |   |   | 1G | 30 | M1-08 | Driver lounge, ceiling | AP-FLG-01 |   |
| FLG-MDF-CS01 | Gi1/0/20 | ACTIVE | access | 20 | 30 |   | 1G | 6.4 | M1-09 | Will-call counter, pos. 1 | SEP2C3124750203 + PC |   |
| FLG-MDF-CS01 | Gi1/0/21 | ACTIVE | access | 50 |   |   | 100M |   | M1-11 | Will-call counter, receipt printer | PRN-02 |   |
| FLG-MDF-CS01 | Gi1/0/22 | ACTIVE | access | 20 | 30 |   | 1G | 3.8 | M1-12 | Lobby, courtesy phone | SEP2C3124F9350D |   |
| FLG-MDF-CS01 | Gi1/0/23 | SPARE | access | 999 |   |   |   |   |   |   |   |   |
| FLG-MDF-CS01 | Gi1/0/24 | SPARE | access | 999 |   |   |   |   |   |   |   |   |
| FLG-MDF-CS01 | Gi2/0/1 | ACTIVE | trunk | 90,255 |   | Po21 | 1G |   | direct | MDF R1 | FLG-MDF-FW01 port2 | Link L-05 |
| FLG-MDF-CS01 | Gi2/0/2 | ACTIVE | trunk | 90,255 |   | Po22 | 1G |   | direct | MDF R1 | FLG-MDF-FW02 port2 | Link L-07 |
| FLG-MDF-CS01 | Gi2/0/3 | ACTIVE | access | 902 |   |   | 1G |   | direct | MDF R1 | Kendrick Wireless PoE injector / ODU | Link L-23 |
| FLG-MDF-CS01 | Gi2/0/4 | ACTIVE | access | 901 |   |   | 1G |   | direct | MDF R1 | FLG-MDF-FW02 wan1 | Link L-22 |
| FLG-MDF-CS01 | Gi2/0/5 | ACTIVE | access | 902 |   |   | 1G |   | direct | MDF R1 | FLG-MDF-FW02 wan2 | Link L-25 |
| FLG-MDF-CS01 | Gi2/0/6 | ACTIVE | access | 10 |   |   | 1G |   | direct | MDF R1 | FLG-MDF-FW02 mgmt |   |
| FLG-MDF-CS01 | Gi2/0/7 | ACTIVE | trunk | 20,40,45,90 |   | Po23 | 1G |   | direct | MDF R1 | FLG-MDF-WLC01 Tw0/0/1 | Link L-11 |
| FLG-MDF-CS01 | Gi2/0/8 | ACTIVE | access | 10 |   |   | 1G |   | direct | MDF R1 | ESX02-IDRAC |   |
| FLG-MDF-CS01 | Gi2/0/9 | ACTIVE | access | 10 |   |   | 100M |   | direct | MDF R1 | UPS-MDF |   |
| FLG-MDF-CS01 | Gi2/0/10 | ACTIVE | access | 80 |   |   | 100M |   | direct | MDF, wall | ACS-01 |   |
| FLG-MDF-CS01 | Gi2/0/11 | ACTIVE | access | 70 |   |   | 100M |   | direct | MDF, wall | REF-SUP |   |
| FLG-MDF-CS01 | Gi2/0/12 | SPARE | access | 999 |   |   |   |   |   |   |   |   |
| FLG-MDF-CS01 | Gi2/0/13 | ACTIVE | access | 45 |   |   | 1G | 30 | M1-13 | Lobby, ceiling | AP-FLG-02 |   |
| FLG-MDF-CS01 | Gi2/0/14 | ACTIVE | access | 80 |   |   | 100M | 15.4 | M1-14 | Lobby, over front door | CAM-01 |   |
| FLG-MDF-CS01 | Gi2/0/15 | ACTIVE | access | 80 |   |   | 100M |   | M1-15 | Lobby, door panel closet | ACS-02 |   |
| FLG-MDF-CS01 | Gi2/0/16 | ACTIVE | access | 20 | 30 |   | 1G | 6.4 | M1-16 | Transportation mgr office 108 | SEP2C312482354E + PC |   |
| FLG-MDF-CS01 | Gi2/0/17 | PATCHED | access | 20 | 30 |   |   |   | M1-17 | Routing office 110, N wall |   | Routing PC not back from the lease swap yet |
| FLG-MDF-CS01 | Gi2/0/18 | ACTIVE | access | 50 |   |   | 100M |   | M1-19 | Break room, time clock | CLK-01 |   |
| FLG-MDF-CS01 | Gi2/0/19 | ACTIVE | access | 20 |   |   | 1G |   | M1-20 | Break room, signage TV | MEDIA-01 | Added 2025-02 |
| FLG-MDF-CS01 | Gi2/0/20 | ACTIVE | access | 80 |   |   | 100M | 15.4 | M1-21 | Cashier cage, ceiling | CAM-02 |   |
| FLG-MDF-CS01 | Gi2/0/21 | ACTIVE | access | 20 | 30 |   | 1G | 6.4 | M1-22 | Cashier cage, desk | SEP2C312451321E + PC |   |
| FLG-MDF-CS01 | Gi2/0/22 | SPARE | access | 999 |   |   |   |   |   |   |   |   |
| FLG-MDF-CS01 | Gi2/0/23 | SPARE | access | 999 |   |   |   |   |   |   |   |   |
| FLG-MDF-CS01 | Gi2/0/24 | SPARE | access | 999 |   |   |   |   |   |   |   |   |
| FLG-MDF-CS01 | Te1/1/1 | ACTIVE | trunk | 10,20,30,45,50,80 |   | Po11 | 10G |   | fiber | MDF R1 | FLG-IDFA-AS01 Te1/1/1 | Link L-01 |
| FLG-MDF-CS01 | Te1/1/2 | ACTIVE | trunk | 10,20,30,45,50,80 |   | Po12 | 10G |   | fiber | MDF R1 | FLG-IDFB-AS01 Te1/1/1 | Link L-02 |
| FLG-MDF-CS01 | Te1/1/3 | ACTIVE | trunk | 10,20,30,45,50,70,80 |   | Po13 | 10G |   | fiber | MDF R1 | FLG-IDFC-AS01 Te1/1/1 | Link L-03 |
| FLG-MDF-CS01 | Te1/1/4 | SPARE | access | 999 |   |   |   |   |   |   |   |   |
| FLG-MDF-CS01 | Te1/1/5 | ACTIVE | trunk | 10,60 |   |   | 10G |   | direct | MDF R1 | ESX01 vmnic0 | Link L-12 |
| FLG-MDF-CS01 | Te1/1/6 | ACTIVE | trunk | 10,60 |   |   | 10G |   | direct | MDF R1 | ESX02 vmnic0 | Link L-14 |
| FLG-MDF-CS01 | Te1/1/7 | ACTIVE | access | 60 |   | Po20 | 10G |   | direct | MDF R1 | NAS01 LAN5 | Link L-16 |
| FLG-MDF-CS01 | Te1/1/8 | SPARE | access | 999 |   |   |   |   |   |   |   |   |
| FLG-MDF-CS01 | Te2/1/1 | ACTIVE | trunk | 10,20,30,45,50,80 |   | Po11 | 10G |   | fiber | MDF R1 | FLG-IDFA-AS01 Te1/1/2 | Link L-26 |
| FLG-MDF-CS01 | Te2/1/2 | ACTIVE | trunk | 10,20,30,45,50,80 |   | Po12 | 10G |   | fiber | MDF R1 | FLG-IDFB-AS01 Te1/1/2 | Link L-27 |
| FLG-MDF-CS01 | Te2/1/3 | PATCHED | trunk | 10,20,30,45,50,70,80 |   | Po13 |   |   | fiber | MDF R1 | FLG-IDFC-AS01 Te1/1/2 | Link L-28 is DOWN, no light. Fiber repair booked 2026-06-23 |

… (137 more rows in the original file)

**Sheet: Endpoints**

| Name | Type | Make / model | MAC address | VLAN | IP address | Addressing | Jack | Location | Notes |
|---|---|---|---|---|---|---|---|---|---|
| ESX01 | Virtual host | Dell PowerEdge R660 | 3C:EC:EF:A6:39:D9 | 10 | 10.20.10.21 | Static | direct | MDF R1 |   |
| ESX02 | Virtual host | Dell PowerEdge R660 | 3C:EC:EF:7A:CC:3D | 10 | 10.20.10.22 | Static | direct | MDF R1 |   |
| ESX01-IDRAC | Host mgmt card | iDRAC9 | 4C:D9:8F:9B:20:C1 | 10 | 10.20.10.31 | Static | direct | MDF R1 |   |
| ESX02-IDRAC | Host mgmt card | iDRAC9 | 4C:D9:8F:1B:F4:1E | 10 | 10.20.10.32 | Static | direct | MDF R1 |   |
| NAS01-MGMT | Storage mgmt | Synology RS3621xs+ | 00:11:32:15:FE:48 | 10 | 10.20.10.33 | Static | direct | MDF R1 |   |
| UPS-MDF | UPS network card | APC AP9641 | 28:29:86:F5:7B:F1 | 10 | 10.20.10.20 | Static | direct | MDF R1 |   |
| NAS01 | Storage | Synology RS3621xs+ | 00:11:32:83:F8:D1 | 60 | 10.20.60.50 | Static | direct | MDF R1 |   |
| DC01 | Virtual server | AD / DNS / DHCP | 00:50:56:DF:96:AE | 60 | 10.20.60.10 | Static | n/a | ESX cluster |   |
| DC02 | Virtual server | AD / DNS | 00:50:56:33:77:7D | 60 | 10.20.60.11 | Static | n/a | ESX cluster |   |
| WMS01 | Virtual server | Warehouse mgmt app | 00:50:56:18:6F:92 | 60 | 10.20.60.20 | Static | n/a | ESX cluster |   |
| WMSDB01 | Virtual server | Warehouse mgmt database | 00:50:56:49:9C:EF | 60 | 10.20.60.21 | Static | n/a | ESX cluster |   |
| PBX01 | Virtual server | Call manager | 00:50:56:A7:9D:F9 | 60 | 10.20.60.30 | Static | n/a | ESX cluster |   |
| FILE01 | Virtual server | File server | 00:50:56:32:FF:42 | 60 | 10.20.60.40 | Static | n/a | ESX cluster |   |
| PRINT01 | Virtual server | Print server | 00:50:56:1E:85:43 | 60 | 10.20.60.41 | Static | n/a | ESX cluster |   |
| NMS01 | Virtual server | Monitoring / syslog | 00:50:56:4A:85:47 | 60 | 10.20.60.42 | Static | n/a | ESX cluster |   |
| VG01 | Analog voice gateway | Cisco VG310 | 7C:21:0E:30:41:6E | 30 | 10.20.30.5 | Static | direct | MDF R1 |   |
| MEDIA-01 | Signage player | BrightSign HD225 | 94:C6:91:04:D4:12 | 20 | 10.20.20.15 | DHCP reservation | M1-20 | Break room, signage TV |   |
| PRN-01 | Printer | HP LaserJet M507dn | D0:BF:9C:1C:76:BE | 50 | 10.20.50.11 | DHCP reservation | M1-05 | Dispatch, printer stand |   |
| PRN-02 | Printer | Epson TM-T88VI | 64:EB:8C:67:FC:EE | 50 | 10.20.50.12 | DHCP reservation | M1-11 | Will-call counter, receipt printer |   |
| PRN-03 | Printer | HP LaserJet M507dn | D0:BF:9C:C8:28:E1 | 50 | 10.20.50.13 | DHCP reservation | B1-31 | Shipping office, BOL printer |   |
| MFP-01 | Printer | HP Color MFP E78630 | D0:BF:9C:77:1E:9D | 50 | 10.20.50.14 | DHCP reservation | A1-38 | 2nd floor hall, copier alcove |   |
| MFP-02 | Printer | HP Color MFP E78630 | D0:BF:9C:07:BB:9E | 50 | 10.20.50.15 | DHCP reservation | A1-39 | Accounting 207, copier |   |
| LBL-01 | Label printer | Zebra ZT411 | 00:07:4D:3F:62:E8 | 50 | 10.20.50.21 | DHCP reservation | B1-27 | Receiving, label printer W |   |
| LBL-02 | Label printer | Zebra ZT411 | 00:07:4D:D7:38:87 | 50 | 10.20.50.22 | DHCP reservation | B1-28 | Receiving, label printer E |   |
| LBL-03 | Label printer | Zebra ZT411 | 00:07:4D:D9:2C:D2 | 50 | 10.20.50.23 | DHCP reservation | B1-29 | Shipping, label printer 1 |   |
| LBL-04 | Label printer | Zebra ZT411 | 00:07:4D:D4:F7:13 | 50 | 10.20.50.24 | DHCP reservation | B1-30 | Shipping, label printer 2 |   |
| LBL-05 | Label printer | Zebra ZT411 | 00:07:4D:E6:08:9F | 50 | 10.20.50.25 | DHCP reservation | B1-40 | Repack room, label printer |   |
| LBL-06 | Label printer | Zebra ZT411 | 00:07:4D:6D:C5:A7 | 50 | 10.20.50.26 | DHCP reservation | C1-18 | Dock, label printer N |   |
| LBL-07 | Label printer | Zebra ZT411 | 00:07:4D:7F:32:C8 | 50 | 10.20.50.27 | DHCP reservation | C1-19 | Dock, label printer S |   |
| CLK-01 | Time clock | ADP InTouch DX | 00:1D:FA:75:D5:09 | 50 | 10.20.50.41 | DHCP reservation | M1-19 | Break room, time clock |   |
| CLK-02 | Time clock | ADP InTouch DX | 00:1D:FA:AB:89:86 | 50 | 10.20.50.42 | DHCP reservation | B1-32 | Battery room, time clock |   |
| VPICK-01 | Voice-pick cabinet | Honeywell Talkman charger | 70:B3:D5:1E:17:44 | 50 | 10.20.50.45 | DHCP reservation | B1-36 | Battery room, voice-pick cabinet |   |
| SCALE-01 | Floor scale indicator | Rice Lake 920i | 70:B3:D5:1D:40:C7 | 50 | 10.20.50.46 | Static | B1-38 | Receiving, floor scale |   |
| REF-SUP | Refrigeration supervisor | Danfoss AK-SM 880A | 00:90:0B:28:B9:DA | 70 | 10.20.70.10 | Static | direct | MDF, wall |   |
| REF-RACKA | Refrigeration controller | Danfoss AK-PC 782B | 00:90:0B:51:5F:23 | 70 | 10.20.70.11 | Static | C1-10 | Engine room, rack A panel |   |
| REF-RACKB | Refrigeration controller | Danfoss AK-PC 782B | 00:90:0B:32:3C:BF | 70 | 10.20.70.12 | Static | C1-11 | Engine room, rack B panel |   |
| REF-COOL1 | Refrigeration controller | Danfoss AK-CC 550A | 00:90:0B:E0:7B:80 | 70 | 10.20.70.13 | Static | C1-12 | Cooler 1, evap panel |   |
| REF-FRZ1 | Refrigeration controller | Danfoss AK-CC 550A | 00:90:0B:88:CF:7D | 70 | 10.20.70.14 | Static | C1-13 | Freezer 1, evap panel |   |
| REF-NH3 | Ammonia leak panel | Honeywell 301C | 00:90:0B:F1:02:52 | 70 | 10.20.70.15 | Static | C1-22 | Engine room, NH3 leak panel | Vendor owned, has its own power supply |
| NVR01 | Video recorder | Axis S1264 | AC:CC:8E:59:A6:2B | 80 | 10.20.80.10 | Static | direct | MDF R1 |   |
| ACS-01 | Door access controller | Mercury LP4502 | 00:0F:E5:88:81:A3 | 80 | 10.20.80.11 | Static | direct | MDF, wall |   |
| ACS-02 | Door panel | Mercury LP1502 | 00:0F:E5:8B:68:27 | 80 | 10.20.80.12 | Static | M1-15 | Lobby, door panel closet |   |
| ACS-03 | Door panel | Mercury LP1502 | 00:0F:E5:68:DB:40 | 80 | 10.20.80.13 | Static | B1-43 | East stair, door panel |   |
| ACS-04 | Door panel | Mercury LP1502 | 00:0F:E5:BF:18:23 | 80 | 10.20.80.14 | Static | C1-20 | Dock, door panel |   |
| CAM-01 | Camera | Axis P3265-V | AC:CC:8E:60:24:86 | 80 | 10.20.80.101 | Static | M1-14 | Lobby, over front door |   |
| CAM-02 | Camera | Axis P3265-V | AC:CC:8E:4A:60:F9 | 80 | 10.20.80.102 | Static | M1-21 | Cashier cage, ceiling |   |
| CAM-03 | Camera | Axis P3265-V | AC:CC:8E:CE:D9:2A | 80 | 10.20.80.103 | Static | A1-48 | Stair 2, landing |   |
| CAM-04 | Camera | Axis P3265-V | AC:CC:8E:0A:47:35 | 80 | 10.20.80.104 | Static | B1-09 | Aisle 01 W end |   |
| CAM-05 | Camera | Axis P3265-V | AC:CC:8E:E5:38:AB | 80 | 10.20.80.105 | Static | B1-10 | Aisle 01 E end |   |
| CAM-06 | Camera | Axis P3265-V | AC:CC:8E:86:6D:68 | 80 | 10.20.80.106 | Static | B1-11 | Aisle 10 W end |   |
| CAM-07 | Camera | Axis P3265-V | AC:CC:8E:3E:CD:E9 | 80 | 10.20.80.107 | Static | B1-12 | Aisle 10 E end |   |
| CAM-08 | Camera | Axis P3265-V | AC:CC:8E:17:33:39 | 80 | 10.20.80.108 | Static | B1-13 | Aisle 20 W end |   |
| CAM-09 | Camera | Axis P3265-V | AC:CC:8E:6C:FD:71 | 80 | 10.20.80.109 | Static | B1-14 | Aisle 20 E end | Unit replaced at 2026-06 cutover. Asset ERF-IT-0648 |
| CAM-10 | Camera | Axis P3265-V | AC:CC:8E:70:0A:A8 | 80 | 10.20.80.110 | Static | B1-15 | Receiving, over doors 13-16 |   |
| CAM-11 | Camera | Axis P3265-V | AC:CC:8E:63:8F:72 | 80 | 10.20.80.111 | Static | B1-16 | Shipping cage |   |
| CAM-12 | Camera | Axis P3265-LVE | AC:CC:8E:57:26:2E | 80 | 10.20.80.112 | Static | B1-44 | Roof, yard NE corner |   |
| CAM-13 | Camera | Axis P3265-V | AC:CC:8E:13:9C:55 | 80 | 10.20.80.113 | Static | C1-06 | Freezer 1, over door |   |
| CAM-14 | Camera | Axis P3265-V | AC:CC:8E:F3:7F:73 | 80 | 10.20.80.114 | Static | C1-07 | Cooler 1, over door |   |
| CAM-15 | Camera | Axis P3265-V | AC:CC:8E:1D:A7:CE | 80 | 10.20.80.115 | Static | C1-08 | Dock, N end |   |

… (21 more rows in the original file)

**Sheet: Cabling**

| Jack | Closet | Panel port | Location | Cable | Installed | Test | Patched to switch | Patched to port | Notes |
|---|---|---|---|---|---|---|---|---|---|
| M1-01 | MDF | 1 | Dispatch, desk 1 | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/13 |   |
| M1-02 | MDF | 2 | Dispatch, desk 2 | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/14 |   |
| M1-03 | MDF | 3 | Dispatch, desk 3 | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/15 |   |
| M1-04 | MDF | 4 | Dispatch, desk 4 | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/16 |   |
| M1-05 | MDF | 5 | Dispatch, printer stand | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/17 |   |
| M1-06 | MDF | 6 | Driver check-in, kiosk | Cat6 | 2018-08-22 | Pass |   |   | Kiosk removed at the cutover, jack is open |
| M1-07 | MDF | 7 | Driver lounge, wall phone | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/18 |   |
| M1-08 | MDF | 8 | Driver lounge, ceiling | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/19 |   |
| M1-09 | MDF | 9 | Will-call counter, pos. 1 | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/20 |   |
| M1-10 | MDF | 10 | Will-call counter, pos. 2 | Cat6 | 2018-08-22 | Pass |   |   |   |
| M1-11 | MDF | 11 | Will-call counter, receipt printer | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/21 |   |
| M1-12 | MDF | 12 | Lobby, courtesy phone | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi1/0/22 |   |
| M1-13 | MDF | 13 | Lobby, ceiling | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi2/0/13 |   |
| M1-14 | MDF | 14 | Lobby, over front door | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi2/0/14 |   |
| M1-15 | MDF | 15 | Lobby, door panel closet | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi2/0/15 |   |
| M1-16 | MDF | 16 | Transportation mgr office 108 | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi2/0/16 |   |
| M1-17 | MDF | 17 | Routing office 110, N wall | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi2/0/17 |   |
| M1-18 | MDF | 18 | Routing office 110, S wall | Cat6 | 2018-08-22 | Pass |   |   |   |
| M1-19 | MDF | 19 | Break room, time clock | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi2/0/18 |   |
| M1-20 | MDF | 20 | Break room, signage TV | Cat6A | 2025-02-11 | Pass | FLG-MDF-CS01 | Gi2/0/19 |   |
| M1-21 | MDF | 21 | Cashier cage, ceiling | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi2/0/20 |   |
| M1-22 | MDF | 22 | Cashier cage, desk | Cat6 | 2018-08-22 | Pass | FLG-MDF-CS01 | Gi2/0/21 |   |
| M1-23 | MDF | 23 | Training room 114, N wall | Cat6 | 2018-08-22 | Pass |   |   |   |
| M1-24 | MDF | 24 | Training room 114, S wall | Cat6 | 2018-08-22 | Pass |   |   |   |
| A1-01 | IDF-A | 1 | Reception 201, desk L | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/1 |   |
| A1-02 | IDF-A | 2 | Reception 201, desk R | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/2 |   |
| A1-03 | IDF-A | 3 | Purchasing 203, desk 1 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/3 |   |
| A1-04 | IDF-A | 4 | Purchasing 203, desk 2 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/4 |   |
| A1-05 | IDF-A | 5 | Purchasing 203, desk 3 | Cat6 | 2018-08-24 | Pass |   |   |   |
| A1-06 | IDF-A | 6 | Purchasing 203, desk 4 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/5 |   |
| A1-07 | IDF-A | 7 | Purchasing 203, desk 5 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/6 |   |
| A1-08 | IDF-A | 8 | Purchasing 203, desk 6 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/7 |   |
| A1-09 | IDF-A | 9 | Sales 205, desk 1 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/8 |   |
| A1-10 | IDF-A | 10 | Sales 205, desk 2 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/9 |   |
| A1-11 | IDF-A | 11 | Sales 205, desk 3 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/10 |   |
| A1-12 | IDF-A | 12 | Sales 205, desk 4 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/11 |   |
| A1-13 | IDF-A | 13 | Sales 205, desk 5 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/12 |   |
| A1-14 | IDF-A | 14 | Sales 205, desk 6 | Cat6 | 2018-08-24 | Pass |   |   |   |
| A1-15 | IDF-A | 15 | Sales 205, desk 7 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/13 |   |
| A1-16 | IDF-A | 16 | Sales 205, desk 8 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/14 |   |
| A1-17 | IDF-A | 17 | Sales 205, desk 9 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/15 |   |
| A1-18 | IDF-A | 18 | Sales 205, desk 10 | Cat6 | 2018-08-24 | Pass |   |   |   |
| A1-19 | IDF-A | 19 | Accounting 207, desk 1 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/16 |   |
| A1-20 | IDF-A | 20 | Accounting 207, desk 2 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/17 |   |
| A1-21 | IDF-A | 21 | Accounting 207, desk 3 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/18 |   |
| A1-22 | IDF-A | 22 | Accounting 207, desk 4 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/19 |   |
| A1-23 | IDF-A | 23 | Accounting 207, desk 5 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/20 |   |
| A1-24 | IDF-A | 24 | Accounting 207, desk 6 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/21 |   |
| A1-25 | IDF-A | 25 | Accounting 207, desk 7 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/22 |   |
| A1-26 | IDF-A | 26 | Accounting 207, desk 8 | Cat6 | 2018-08-24 | Pass |   |   |   |
| A1-27 | IDF-A | 27 | HR 209, desk 1 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/23 |   |
| A1-28 | IDF-A | 28 | HR 209, desk 2 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/24 |   |
| A1-29 | IDF-A | 29 | GM office 211 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/25 |   |
| A1-30 | IDF-A | 30 | CFO office 212 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/26 |   |
| A1-31 | IDF-A | 31 | Conf Rm Ponderosa 214, table | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/27 |   |
| A1-32 | IDF-A | 32 | Conf Rm Ponderosa 214, display wall | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/28 |   |
| A1-33 | IDF-A | 33 | Conf Rm Ponderosa 214, ceiling | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/29 |   |
| A1-34 | IDF-A | 34 | IT office 216, desk 1 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/30 |   |
| A1-35 | IDF-A | 35 | IT office 216, desk 2 | Cat6 | 2018-08-24 | Pass | FLG-IDFA-AS01 | Gi1/0/31 |   |

… (81 more rows in the original file)

**Sheet: Fiber**

| Trunk | Strands | Type | From | To | Length (m) | Strands in use | Last test | Notes |
|---|---|---|---|---|---|---|---|---|
| FT-A | 12 | OM4 | MDF FP-M1 1-12 | IDF-A FP-A1 1-12 | 85 | 1-4 | 2026-06-07 | Strands 1-4 tested good. 5-12 not in use and not in this test |
| FT-B | 12 | OS2 | MDF FP-M1 13-24 | IDF-B FP-B1 1-12 | 140 | 1-4 | 2026-06-07 | Strands 1-4 tested good. 5-12 not in use and not in this test |
| FT-C | 12 | OS2 | MDF FP-M1 25-36 | IDF-C FP-C1 1-12 | 265 | 1-2 | 2026-06-07 | FAULT on strands 3-4: 11 dB loss at the IDF-C end (2026-06-06), no light. Jumpers are hung both ends for L-28. Canyon Fiber &amp; Cable booked 2026-06-23 to re-terminate. Strands 1-2 tested good, 5-12 not in use and not in this test. Runs above the freezer 1 ceiling |

**Sheet: Racks**

| Rack | U | Height | Device | Asset tag | Power |
|---|---|---|---|---|---|
| MDF R1 | U42 | 1 | Fiber panel FP-M1 |   |   |
| MDF R1 | U41 | 1 | Cable manager |   |   |
| MDF R1 | U40 | 1 | Patch panel M1 |   |   |
| MDF R1 | U39 | 1 | Cable manager |   |   |
| MDF R1 | U36-U38 | 3 | Empty |   |   |
| MDF R1 | U35 | 1 | FLG-MDF-FW01 | ERF-IT-0702 | UPS-MDF outlets 5, 6 |
| MDF R1 | U34 | 1 | FLG-MDF-FW02 | ERF-IT-0703 | UPS-MDF outlets 7, 8 |
| MDF R1 | U33 | 1 | Empty |   |   |
| MDF R1 | U32 | 1 | FLG-MDF-WLC01 | ERF-IT-0766 | UPS-MDF outlet 9 |
| MDF R1 | U31 | 1 | VG01 | ERF-IT-0455 | UPS-MDF outlet 10 |
| MDF R1 | U30 | 1 | FLG-MDF-CS01 member 1 | ERF-IT-0871 | UPS-MDF outlets 20, 21 |
| MDF R1 | U29 | 1 | FLG-MDF-CS01 member 2 | ERF-IT-0872 | UPS-MDF outlets 22, 23 |
| MDF R1 | U27-U28 | 2 | Carrier shelf: Summit Mesa NID, Kendrick injector | Carrier owned | UPS-MDF outlets 11, 12 |
| MDF R1 | U25-U26 | 2 | Empty |   |   |
| MDF R1 | U24 | 1 | NVR01 | ERF-IT-0611 | UPS-MDF outlet 13 |
| MDF R1 | U23 | 1 | Empty |   |   |
| MDF R1 | U22 | 1 | ESX01 | ERF-IT-0840 | UPS-MDF outlets 14, 15 |
| MDF R1 | U21 | 1 | ESX02 | ERF-IT-0841 | UPS-MDF outlets 16, 17 |
| MDF R1 | U19-U20 | 2 | Empty |   |   |
| MDF R1 | U17-U18 | 2 | NAS01 | ERF-IT-0790 | UPS-MDF outlets 18, 19 |
| MDF R1 | U4-U16 | 13 | Empty |   |   |
| MDF R1 | U1-U3 | 3 | UPS-MDF | ERF-IT-0698 | Wall, L5-30 circuit MDF-3 |
| Cab A | U12 | 1 | Fiber panel FP-A1 |   |   |
| Cab A | U10-U11 | 2 | Patch panel A1 |   |   |
| Cab A | U9 | 1 | Cable manager |   |   |
| Cab A | U8 | 1 | FLG-IDFA-AS01 | ERF-IT-0873 | UPS-IDFA outlet 1 |
| Cab A | U3-U7 | 5 | Empty |   |   |
| Cab A | U1-U2 | 2 | UPS-IDFA (no network card) | ERF-IT-0699 | Wall |
| Cab B | U12 | 1 | Fiber panel FP-B1 |   |   |
| Cab B | U10-U11 | 2 | Patch panel B1 |   |   |
| Cab B | U9 | 1 | Cable manager |   |   |
| Cab B | U8 | 1 | Empty |   |   |
| Cab B | U7 | 1 | FLG-IDFB-AS01 | ERF-IT-0874 | UPS-IDFB outlet 2 |
| Cab B | U3-U6 | 4 | Empty |   |   |
| Cab B | U1-U2 | 2 | UPS-IDFB (no network card) | ERF-IT-0700 | Wall |
| Cab C | U9 | 1 | Fiber panel FP-C1 |   |   |
| Cab C | U8 | 1 | Patch panel C1 |   |   |
| Cab C | U7 | 1 | Cable manager |   |   |
| Cab C | U6 | 1 | FLG-IDFC-AS01 | ERF-IT-0875 | UPS-IDFC outlet 1 |
| Cab C | U3-U5 | 3 | Empty |   |   |
| Cab C | U1-U2 | 2 | UPS-IDFC (no network card) | ERF-IT-0701 | Wall |

**Sheet: Circuits**

| Circuit | Carrier | Circuit ID | Service | Bandwidth | Handoff | Lands on | Firewall interface | Public block | Carrier NOC | Term ends | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| WAN-A | Summit Mesa Fiber | SMF-DIA-30418 | Dedicated internet | 500/500 Mbps | 1000BASE-T from NID, MDF R1 U28 | FLG-MDF-CS01 Gi1/0/3 | wan1 on both firewalls | 203.0.113.40/29 | 928-555-0142 | 2028-09-30 | Primary. VPNs to Page, Show Low and Prescott Valley |
| WAN-B | Kendrick Wireless | KW-FW-2207 | Fixed wireless internet | 200/50 Mbps | 1000BASE-T from PoE injector, MDF R1 U27 | FLG-MDF-CS01 Gi2/0/3 | wan2 on both firewalls | 198.51.100.16/30 | 928-555-0187 | 2027-04-30 | Backup. VPNs fail over to this circuit |

## NR-FLG-DC\_rev7\_diagram.pdf

[Open the file](output/NR-FLG-DC_rev7_diagram.pdf) · PDF, 8 KB

```
MDF, room 112
WAN-A
Summit Mesa Fiber
SMF-DIA-30418
500/500 Mbps
WAN-B
Kendrick Wireless
KW-FW-2207
200/50 Mbps
WAN-A handoff
L-20   1G
Gi1/0/3
VLAN 901
WAN-B handoff
L-23   1G
Gi2/0/3
VLAN 902
FLG-MDF-FW01
FortiGate 100F, HA primary
mgmt 10.20.10.5
wan1
L-21
Gi1/0/4
VLAN 901
wan2
L-24
Gi1/0/5
VLAN 902
Po21  2 x 1G
port1 L-04
Gi1/0/1
port2 L-05
Gi2/0/1
VLAN 90, 255
mgmt
Gi1/0/6
VLAN 10
FLG-MDF-FW02
FortiGate 100F, HA secondary
mgmt 10.20.10.6
wan1
L-22
Gi2/0/4
VLAN 901
wan2
L-25
Gi2/0/5
VLAN 902
Po22  2 x 1G
port1 L-06
Gi1/0/2
port2 L-07
Gi2/0/2
VLAN 90, 255
mgmt
Gi2/0/6
VLAN 10
ha1  L-08
ha2  L-09
FLG-MDF-CS01
2 x C9300-24P, one stack     mgmt 10.20.10.1     gateway for VLANs 10 to 80
Member 1: ports Gi1/0/x and Te1/1/x, R1 U30          Member 2: ports Gi2/0/x and Te2/1/x, R1 U29
Stack cables L-18, L-19 (ring is full)
FLG-MDF-WLC01
C9800-L-C
mgmt 10.20.45.5
ESX01
PowerEdge R660
mgmt 10.20.10.21
iDRAC 10.20.10.31
iDRAC port Gi1/0/8
ESX02
PowerEdge R660
mgmt 10.20.10.22
iDRAC 10.20.10.32
iDRAC port Gi2/0/8
NAS01
Synology RS3621xs+
data 10.20.60.50
mgmt 10.20.10.33
mgmt port Gi1/0/9
Po23  2 x 1G
Tw0/0/0  L-10  Gi1/0/7
Tw0/0/1  L-11  Gi2/0/7
VLAN 20, 40, 45, 90
vmnic0
L-12  10G
Te1/1/5
VLAN 10, 60
vmnic1
L-13  10G
Te2/1/5
VLAN 10, 60
vmnic0
L-14  10G
Te1/1/6
VLAN 10, 60
vmnic1
L-15  10G
Te2/1/6
VLAN 10, 60
Po20  2 x 10G
LAN5  L-16  Te1/1/7
LAN6  L-17  Te2/1/7
VLAN 60
IDF-A, room 219 (2nd floor)
FLG-IDFA-AS01
C9200L-48P-4X
mgmt 10.20.10.11
Cab A U8
3 access points
L-01  10G
core Te1/1/1
IDF-A Te1/1/1
FT-A strands 1-2
L-26  10G
core Te2/1/1
IDF-A Te1/1/2
FT-A strands 3-4
Po11
Po1
IDF-B, dry warehouse mezzanine
FLG-IDFB-AS01
C9200L-48P-4X
mgmt 10.20.10.12
Cab B U7
9 access points
L-02  10G
core Te1/1/2
IDF-B Te1/1/1
FT-B strands 1-2
L-27  10G
core Te2/1/2
IDF-B Te1/1/2
FT-B strands 3-4
Po12
Po1
IDF-C, engine room corridor
FLG-IDFC-AS01
C9200L-24P-4X
mgmt 10.20.10.13
Cab C U6
6 access points
L-03  10G
core Te1/1/3
IDF-C Te1/1/1
FT-C strands 1-2
L-28  10G  DOWN
core Te2/1/3
IDF-C Te1/1/2
FT-C strands 3-4
No light, repair
booked 2026-06-23
Po13
Po1
VLANs
VLAN
Name
Subnet
Gateway
10
MGMT-NET
10.20.10.0/24
10.20.10.1
20
OFFICE-DATA
10.20.20.0/23
10.20.20.1
30
VOICE
10.20.30.0/24
10.20.30.1
40
WMS-HANDHELD
10.20.40.0/23
10.20.40.1
45
WLAN-AP
10.20.45.0/24
10.20.45.1
50
PRINT-DEVICE
10.20.50.0/24
10.20.50.1
60
SERVERS
10.20.60.0/24
10.20.60.1
70
REFRIG-CTRL
10.20.70.0/25
10.20.70.1
80
CCTV-ACS
10.20.80.0/24
10.20.80.1
90
GUEST
10.20.90.0/24
10.20.90.1 (firewall)
255
FW-TRANSIT
10.20.255.0/29
10.20.255.1 (firewall)
901
WAN-A-OUTSIDE
n/a
n/a
902
WAN-B-OUTSIDE
n/a
n/a
998
NATIVE-UNUSED
n/a
n/a
999
PARKED
n/a
n/a
Key
Fiber between closets, up
Fiber between closets, DOWN
Copper port-channel, 2 cables
10G twinax port-channel, 2 cables
10G twinax, single cable
Outside the firewall, single copper cable
Firewall management, single copper cable
Firewall HA heartbeat
Both legs are one port-channel
Notes
1. IDF-C is on one 10G leg (L-03) until L-28 is repaired. If L-03
    fails, everything on FLG-IDFC-AS01 is off the network.
2. All closets are fed from the MDF. There is no link between closets.
3. VLAN 998 is untagged on every trunk. VLAN 999 is unused ports.
4. VPNs to Page, Show Low and Prescott Valley end on the firewalls.
5. Access points in the MDF area: 2. Site total: 20.
6. Port and jack detail is in the workbook, NR-FLG-DC_rev7.xlsx.
Elden Ridge Foodservice Distributors
Flagstaff Distribution Center, network diagram
Document: NR-FLG-DC
Revision: 7
Date: 2026-06-12
Sheet: 1 of 1
Prepared by: Christine Martin
Approved by: Pending
```
