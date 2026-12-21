# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SFC\_Network\_Diagram\_Rev15.pdf

[Open the file](output/SFC_Network_Diagram_Rev15.pdf) · PDF, 43 KB

```
Stonycreek Folding Carton Co. - Johnstown Plant Network
Primary internet (ISP)
Fiber, 500/500 Mb
Backup internet (ISP)
Cable, 200/20 Mb
JST-MDF-FW01
Internet firewall
FortiGate 100F
10.20.99.2
JST-MDF-CORE01
Core switch: everything connects through it
Cisco C9300-48T, stack of 2
10.20.99.1
Routes all VLANs except guest internet
JST-MDF-WLC01
Wi-Fi controller
Cisco C9800-L
10.20.99.5
Servers (MDF)
HV01, HV02, RIP01, NAS01, BKUP01
VLAN 5
NVR01 camera recorder
VLAN 60, 10.20.60.10
JST-IDFA-ASW01
IDF-A, pressroom mezzanine
Cisco C9200L-48P-4X
10.20.99.20
31 of 48 ports assigned
Wi-Fi APs: 3    Cameras: 2
JST-MDF-ASW01
MDF, 2nd floor front office
Cisco C9200L-48P-4X
10.20.99.12
39 of 48 ports assigned
Wi-Fi APs: 3    Cameras: 0
JST-IDFB-ASW01
IDF-B, finishing, by the shipping office
Cisco C9200L-48P-4X, stack of 2
10.20.99.21
87 of 96 ports assigned
Wi-Fi APs: 7    Cameras: 10
JST-IDFC-ASW01
IDF-C, warehouse office
Cisco C9200L-24P-4G
10.20.99.23
13 of 24 ports assigned
Wi-Fi APs: 2    Cameras: 0
L-01, L-02
2 x 1G
L-03, L-04
Po5, 2 x 1G
1G copper
L-05, L-06    Po1, 2 x 10G-SR
CORE Te1/1/1 to Te1/1/1
CORE Te2/1/1 to Te1/1/2
L-07, L-12    Po2, 2 x 10G-SR
CORE Te1/1/2 to Te1/1/1
CORE Te2/1/2 to Te2/1/1
L-09    1 x 1G-SX
CORE Te1/1/3 to Gi1/1/1
L-10, L-11    Po4, 2 x 10G DAC
CORE Te1/1/4 to Te1/1/1
CORE Te2/1/4 to Te1/1/2
VLANs (separate networks on the same wiring)
5
SERVERS
Servers
10.20.5.0/24
10
OFFICE
PCs, kiosks
10.20.10.0/24
20
VOICE
Phones
10.20.20.0/24
30
PRODUCTION
Machines, IDF-A cameras
10.20.30.0/24
40
WLAN-CORP
Company Wi-Fi
10.20.40.0/23
45
WLAN-GUEST
Guest Wi-Fi
10.20.45.0/24
50
PRINTERS
Printers
10.20.50.0/24
60
CCTV
Recorder, IDF-B cameras
10.20.60.0/24
99
NET-MGMT
Network gear
10.20.99.0/24
999
PARKED
Unused ports
Legend
10G link (thick)
1G link (thin)
Internet, primary
Internet, backup
Reading this drawing
Each numbered line is one cable link. L- numbers match the Uplinks tab of the documentation workbook.
Po = two links working as one. If one fails the other carries on, but IDF-A and IDF-B each have both links in one fiber cable.
MDF = server room, 2nd floor front office. IDF-A, B and C = wiring closets. Each closet box is its switch.
Closet fiber runs are 12-strand OM3: IDF-A 74 m, IDF-B 118 m, IDF-C 191 m. The MDF switch is in the same rack as the core.
Rev 15: IDF-B switches replaced by one stack, IDF-B uplink now 2 x 10G, IDF-B cameras and the recorder moved to VLAN 60.
Network Diagram - Johnstown Plant
Stonycreek Folding Carton Co., IT Department
Rev 15
2026-03-16
By W. Herrera
```

## SFC\_Network\_Documentation\_Rev15.xlsx

[Open the file](output/SFC_Network_Documentation_Rev15.xlsx) · Excel workbook, 62 KB

**Sheet: Read Me**

| Stonycreek Folding Carton Co. - Network Documentation |   |
|---|---|
| Johnstown plant    Rev 15    2026-03-16    Maintained by IT |   |
| How we keep this book |   |
| 1 | Document what is live, not what was planned. If a plan and the switch disagree, the switch wins. |
| 2 | Whole-number revisions only. New revision = new file name, new rev and date on this tab and in the footers, and entries on Revision History (one line per change, not "misc updates"). |
| 3 | Yellow = changed in this revision. Clear the previous revision's yellow before you start. If a whole tab is redone, put a note under its title instead of coloring every cell. |
| 4 | Dates are yyyy-mm-dd. MACs are upper case with colons (AA:BB:CC:DD:EE:FF), whatever the switch prints. |
| 5 | Port maps: one row for every physical port, used or not, in port order. Type is Access or Uplink (Uplink = SFP/SFP+ ports). |
| 6 | Port map Status: In use = link up. Patched = cable and device belong there but no link when checked (say why if known). Spare = nothing patched, port shut and parked in VLAN 999. Fault = do not use. Uplink ports that are empty are Spare. |
| 7 | Port map Jack is the faceplate / patch panel number. Blank when nothing is patched. "direct" = patched straight to gear in the rack. Speed is what the port negotiated (10G, 1G, 100M); blank when there is no link. |
| 8 | VLAN is the access VLAN; Voice is filled in only where a phone is on the port. Uplinks say Trunk. |
| 9 | IP Register lists static addresses and DHCP reservations only. When an address is released keep the row, set Status to Available, clear Hostname, Device, MAC, Assignment and Closet, and put "was &lt;hostname&gt;, released &lt;date&gt;" in Notes. |
| 10 | Device Inventory is network gear only (switches, firewall, controller, APs, UPS). One row per chassis, so a two-switch stack is two rows. Cameras, printers and machines live in the IP Register and port maps. |
| 11 | Anything pulled moves off Device Inventory to Retired Equipment, even if we keep it as a cold spare. Say where it went. |
| 12 | Link IDs on Uplinks are never reused. A link that goes away keeps its row with Status = Removed and the date. One row per physical link, so a two-link port-channel is two rows. |
| 13 | Closet Summary counts Access ports only and reads the port maps by formula. PoE figures are typed in from "show power inline". |
| 14 | The network diagram is a separate one-page PDF and carries the same rev and date as this book. |
| Naming |   |
|   | Switches, firewall, controller: JST-&lt;closet&gt;-&lt;role&gt;&lt;nn&gt;. A stack has one hostname; members are told apart by port number (Gi1/0/x, Gi2/0/x). |
|   | Jacks: &lt;panel&gt;-&lt;nn&gt;. A1 = IDF-A, B1 to B3 = IDF-B, C1 = IDF-C, M1 = MDF. |
|   | APs: AP-&lt;area&gt;-&lt;nn&gt;.  Printers: PRN-.  Cameras: CAM-.  Time clocks: CLK-.  Scales: SCL-. |
|   | Closets: MDF = server room, 2nd floor front office.  IDF-A = pressroom mezzanine.  IDF-B = finishing, by the shipping office.  IDF-C = warehouse office. |

**Sheet: Revision History**

| Revision History |   |   |   |
|---|---|---|---|
| Rev | Date | By | Change |
| 9 | 2022-08-16 | R. Harper | Book restarted in Excel from the old binder |
| 10 | 2023-04-04 | O. Hawkins | Core replaced: JST-MDF-CORE01 is now a 9300 stack. IDF-A uplink moved to 2 x 10G |
| 11 | 2023-10-17 | O. Hawkins | IDF-A and MDF access switches replaced with 9200L |
| 11 | 2023-10-17 | O. Hawkins | Wi-Fi controller replaced (9800-L); VLAN 45 guest added |
| 12 | 2024-05-21 | O. Hawkins | IDF-C switch replaced. Forklift charger monitor (CHG-01) and baler added |
| 13 | 2025-06-24 | O. Hawkins | Driver check-in kiosk and phone added at shipping |
| 13 | 2025-06-24 | O. Hawkins | HV02 added; VMs listed in IP Register |
| 14 | 2025-11-18 | O. Hawkins | AP-OFC-03 added, conference room (M1-38, MDF ASW01 Gi1/0/38) |
| 15 | 2026-03-16 | W. Herrera | IDF-B switches replaced 2026-03-07: JST-IDFB-ASW01 is now a stack of two 9200L, same name and address |
| 15 | 2026-03-16 | W. Herrera | Port Map IDF-B redone: B1-nn is on Gi1/0/nn and B2-nn on Gi2/0/nn, except B1-36 and B2-16 |
| 15 | 2026-03-16 | W. Herrera | Port Map IDF-B set to print on 11x17, two sheets, one per switch |
| 15 | 2026-03-16 | W. Herrera | IDF-B uplink is now 2 x 10G (Po2): L-07 moved to the new stack at 10G, L-12 added on FC-B strands 3-4 |
| 15 | 2026-03-16 | W. Herrera | L-08, the daisy chain between the two old IDF-B switches, removed |
| 15 | 2026-03-16 | W. Herrera | VLAN 60 CCTV added, 10.20.60.0/24, carried on Po2 only |
| 15 | 2026-03-16 | W. Herrera | NVR01 and the six IDF-B cameras moved from VLAN 30 to VLAN 60; their VLAN 30 addresses released |
| 15 | 2026-03-16 | W. Herrera | Four cameras added: CAM-FIN-03, CAM-FIN-04, CAM-DOCK-04, CAM-DOCK-05 |
| 15 | 2026-03-16 | W. Herrera | Three APs added: AP-FIN-03, AP-DOCK-02, AP-SHP-02 |
| 15 | 2026-03-16 | W. Herrera | Patch panel B3 added at IDF-B; jacks B3-01 to B3-12 are terminated, 13 to 24 are empty |
| 15 | 2026-03-16 | W. Herrera | Packing station 4 added: SFC-PC-0188 (B3-08) and PRN-LBL-05 (B3-09) |
| 15 | 2026-03-16 | W. Herrera | Stitcher sold: ST1-PLC removed and 10.20.30.58 released; jack B1-24 is dead |
| 15 | 2026-03-16 | W. Herrera | Carrier-owned PC removed from the parcel bench; jack B2-35 no longer patched |
| 15 | 2026-03-16 | W. Herrera | SIGN-BRK-01, break room TV player on B1-39, added; it was live but not in the book |
| 15 | 2026-03-16 | W. Herrera | IDF-B port Gi2/0/16 marked Fault (bent pin); PAL-HMI is on Gi2/0/43 instead |
| 15 | 2026-03-16 | W. Herrera | Old JST-IDFB-ASW01, JST-IDFB-ASW02 and the media converter moved to Retired Equipment |
| 15 | 2026-03-16 | W. Herrera | 10.20.99.22 (old JST-IDFB-ASW02) released |
| 15 | 2026-03-16 | W. Herrera | IDF-B rack elevation updated: switches at U19 and U18, panel B3 at U13, shelf at U5 empty |
| 15 | 2026-03-16 | W. Herrera | UPS-IDFB battery replaced 2026-03-07 |
| 15 | 2026-03-16 | W. Herrera | Closet Summary: IDF-B switches, uplink and PoE updated; PoE read 2026-03-10 |
| 15 | 2026-03-16 | W. Herrera | Revision date added to the footers |

**Sheet: Closet Summary**

| Closet Summary |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Closet | Where | Access switches | Access ports | In use | Patched | Spare | Fault | % ports assigned | PoE budget (W) | PoE used (W) | PoE read on | Uplink to core |
| MDF | Server room, 2nd floor | CORE01 stack (2) + ASW01 | 144 | 52 | 0 | 92 | 0 | 0.3611 | 740 | 211.6 | 2025-11-18 | n/a (core is here) |
| IDF-A | Pressroom mezzanine | ASW01 | 48 | 31 | 0 | 17 | 0 | 0.6458 | 740 | 151.2 | 2025-11-18 | 2 x 10G (Po1) |
| IDF-B | Finishing, by shipping office | ASW01 stack (2) | 96 | 83 | 4 | 8 | 1 | 0.9062 | 1480 | 440.2 | 2026-03-10 | 2 x 10G (Po2) |
| IDF-C | Warehouse office | ASW01 | 24 | 13 | 0 | 11 | 0 | 0.5417 | 370 | 71.4 | 2025-11-18 | 1 x 1G |
| Total |   |   | 312 | 179 | 4 | 128 | 1 | 0.5865 |   |   |   |   |

**Sheet: Device Inventory**

| Device Inventory (network gear in service) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Asset tag | Hostname | Type | Make / model | Serial | Mgmt IP | Software | Closet | Rack U | In service | Support / warranty end | Notes |
| SFC-N-040 | JST-MDF-FW01 | Firewall | FortiGate 100F | FG100FTK22019384 | 10.20.99.2 | FortiOS 7.4.8 | MDF | 38 | 2022-09-10 | 2027-09-09 |   |
| SFC-N-041 | JST-MDF-CORE01 | Core switch, member 1 | Cisco C9300-48T-E + C9300-NM-8X | FOC2648L0ZK | 10.20.99.1 | IOS XE 17.12.4 | MDF | 36 | 2023-04-01 | 2028-03-31 | Stack active |
| SFC-N-042 | JST-MDF-CORE01 | Core switch, member 2 | Cisco C9300-48T-E + C9300-NM-8X | FOC2648L14B | 10.20.99.1 | IOS XE 17.12.4 | MDF | 35 | 2023-04-01 | 2028-03-31 | Stack standby |
| SFC-N-043 | JST-MDF-ASW01 | Access switch | Cisco C9200L-48P-4X-E | JAE27220H5C | 10.20.99.12 | IOS XE 17.12.4 | MDF | 33 | 2023-10-14 | 2028-10-13 |   |
| SFC-N-044 | JST-IDFA-ASW01 | Access switch | Cisco C9200L-48P-4X-E | JAE27220H8R | 10.20.99.20 | IOS XE 17.12.4 | IDF-A | 19 | 2023-10-14 | 2028-10-13 |   |
| SFC-N-045 | JST-MDF-WLC01 | Wi-Fi controller | Cisco C9800-L-C-K9 | FCL273300QW | 10.20.99.5 | IOS XE 17.12.4 | MDF | 31 | 2023-10-14 | 2028-10-13 |   |
| SFC-N-061 | JST-IDFB-ASW01 | Access switch, member 1 | Cisco C9200L-48P-4X-E | JAE29410Q7M | 10.20.99.21 | IOS XE 17.12.4 | IDF-B | 19 | 2026-03-07 | 2029-02-28 | Stack active |
| SFC-N-062 | JST-IDFB-ASW01 | Access switch, member 2 | Cisco C9200L-48P-4X-E | JAE29410QBX | 10.20.99.21 | IOS XE 17.12.4 | IDF-B | 18 | 2026-03-07 | 2029-02-28 | Stack standby |
| SFC-N-050 | JST-IDFC-ASW01 | Access switch | Cisco C9200L-24P-4G-E | JAE28110K2D | 10.20.99.23 | IOS XE 17.12.4 | IDF-C | 9 | 2024-05-18 | 2029-05-17 |   |
| SFC-N-016 | UPS-MDF | UPS | APC SMT3000RM2U + AP9641 | AS1921142233 | 10.20.99.41 |   | MDF | 1-2 | 2019-08-03 | None | Battery 2024-03 |
| SFC-N-017 | UPS-IDFA | UPS | APC SMT1500RM2U + AP9641 | AS1921250187 | 10.20.99.42 |   | IDF-A | 1-2 | 2019-08-03 | None | Battery 2024-03 |
| SFC-N-018 | UPS-IDFB | UPS | APC SMT1500RM2U + AP9641 | AS1921250192 | 10.20.99.43 |   | IDF-B | 1-2 | 2019-08-03 | None | Battery 2026-03 |
| SFC-N-019 | UPS-IDFC | UPS | APC SMT1500RM2U + AP9641 | AS1921250201 | 10.20.99.44 |   | IDF-C | 1-2 | 2019-08-03 | None | Battery 2024-03 |
| SFC-N-024 | AP-FIN-01 | Access point | Cisco C9115AXI-B | FGL2436SYPL | 10.20.99.51 | From controller | IDF-B |   | 2021-02-20 | Ltd lifetime | Finishing north, col. F4 |
| SFC-N-025 | AP-FIN-02 | Access point | Cisco C9115AXI-B | FGL2436GH60 | 10.20.99.52 | From controller | IDF-B |   | 2021-02-20 | Ltd lifetime | Finishing south, col. F10 |
| SFC-N-026 | AP-SHP-01 | Access point | Cisco C9115AXI-B | FGL2436ANVS | 10.20.99.53 | From controller | IDF-B |   | 2021-02-20 | Ltd lifetime | Shipping office, hallway |
| SFC-N-027 | AP-DOCK-01 | Access point | Cisco C9115AXI-B | FGL24367YCN | 10.20.99.54 | From controller | IDF-B |   | 2021-02-20 | Ltd lifetime | Dock, col. D3 |
| SFC-N-063 | AP-FIN-03 | Access point | Cisco C9120AXI-B | FGL2938LJ4T | 10.20.99.55 | From controller | IDF-B |   | 2026-03-07 | Ltd lifetime | Finishing center, col. F7 |
| SFC-N-064 | AP-DOCK-02 | Access point | Cisco C9120AXI-B | FGL2938LJ6A | 10.20.99.56 | From controller | IDF-B |   | 2026-03-07 | Ltd lifetime | Dock, col. D8 |
| SFC-N-065 | AP-SHP-02 | Access point | Cisco C9120AXI-B | FGL2938LJ91 | 10.20.99.57 | From controller | IDF-B |   | 2026-03-07 | Ltd lifetime | Packing stations, col. E5 |
| SFC-N-028 | AP-PRE-01 | Access point | Cisco C9115AXI-B | FGL2436W8Y1 | 10.20.99.58 | From controller | IDF-A |   | 2021-02-20 | Ltd lifetime | Prepress |
| SFC-N-029 | AP-PRS-01 | Access point | Cisco C9115AXI-B | FGL2436B2QH | 10.20.99.59 | From controller | IDF-A |   | 2021-02-20 | Ltd lifetime | Pressroom east |
| SFC-N-030 | AP-PRS-02 | Access point | Cisco C9115AXI-B | FGL243619S9 | 10.20.99.60 | From controller | IDF-A |   | 2021-02-20 | Ltd lifetime | Pressroom west |
| SFC-N-031 | AP-WHS-01 | Access point | Cisco C9115AXI-B | FGL24362RHH | 10.20.99.61 | From controller | IDF-C |   | 2021-02-20 | Ltd lifetime | Warehouse aisle 2 |
| SFC-N-032 | AP-WHS-02 | Access point | Cisco C9115AXI-B | FGL2436KBDG | 10.20.99.62 | From controller | IDF-C |   | 2021-02-20 | Ltd lifetime | Warehouse aisle 7 |
| SFC-N-033 | AP-OFC-01 | Access point | Cisco C9115AXI-B | FGL2436V68X | 10.20.99.63 | From controller | MDF |   | 2021-02-20 | Ltd lifetime | Front office hallway |
| SFC-N-034 | AP-OFC-02 | Access point | Cisco C9115AXI-B | FGL2436C31Q | 10.20.99.64 | From controller | MDF |   | 2021-02-20 | Ltd lifetime | Design studio |
| SFC-N-060 | AP-OFC-03 | Access point | Cisco C9120AXI-B | FGL2931427D | 10.20.99.65 | From controller | MDF |   | 2025-11-12 | Ltd lifetime | Conference room |

**Sheet: Retired Equipment**

| Retired Equipment |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Asset tag | Hostname | Make / model | Serial | Closet | In service | Retired | Reason | Where it went |
| SFC-N-003 | JST-MDF-CORE01 (old) | Cisco WS-C3750X-48T-S | FDO1612P0QH | MDF | 2012-06-16 | 2023-04-01 | Replaced by 9300 stack | Recycled, e-waste pickup 2023-04 |
| SFC-N-011 | JST-IDFA-ASW01 (old) | Cisco WS-C2960S-48LPS-L | FOC1704W2LN | IDF-A | 2013-03-09 | 2023-10-14 | Replaced by 9200L | Recycled, e-waste pickup 2024-04 |
| SFC-N-012 | JST-MDF-ASW01 (old) | Cisco WS-C2960S-48LPS-L | FOC1704W2M8 | MDF | 2013-03-09 | 2023-10-14 | Replaced by 9200L | Recycled, e-waste pickup 2024-04 |
| SFC-N-020 | JST-MDF-WLC01 (old) | Cisco AIR-CT2504-K9 | PSZ19291C7E | MDF | 2015-10-24 | 2023-10-14 | Replaced by 9800-L | Recycled, e-waste pickup 2024-04 |
| SFC-N-013 | JST-IDFC-ASW01 (old) | Cisco WS-C2960S-24PS-L | FOC1709X1TR | IDF-C | 2013-03-09 | 2024-05-18 | Replaced by 9200L | Cold spare until 2025-04, then recycled |
| SFC-N-014 | JST-IDFB-ASW01 (old) | Cisco WS-C2960X-48LPS-L | FOC1938S1KT | IDF-B | 2015-10-24 | 2026-03-07 | Replaced by 9200L stack | Cold spare, wiped, on the shelf in the MDF cage |
| SFC-N-015 | JST-IDFB-ASW02 | Cisco WS-C2960X-48LPS-L | FOC1938S2D7 | IDF-B | 2015-10-24 | 2026-03-07 | Replaced by 9200L stack | E-waste bin, wiped, for pickup 2026-04 |
| SFC-N-022 | (none), media converter | StarTech MCM1110MMLC | SMC1638024417 | IDF-B | 2016-11-05 | 2026-03-07 | Not in use | E-waste bin, for pickup 2026-04 |

**Sheet: VLANs**

| VLANs and Subnets |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| VLAN | Name | Subnet | Gateway (core SVI) | DHCP range | Used for | Carried on |
| 5 | SERVERS | 10.20.5.0/24 | 10.20.5.1 | None | Servers and VMs | MDF only |
| 10 | OFFICE | 10.20.10.0/24 | 10.20.10.1 | .50 - .250 | PCs, kiosks | Po1, Po2, Po4, IDF-C uplink |
| 20 | VOICE | 10.20.20.0/24 | 10.20.20.1 | .50 - .230 | Desk and wall phones | Po1, Po2, Po4, IDF-C uplink |
| 30 | PRODUCTION | 10.20.30.0/24 | 10.20.30.1 | .100 - .199 | Machine controls, job terminals, scales, clocks, IDF-A cameras | Po1, Po2, IDF-C uplink |
| 40 | WLAN-CORP | 10.20.40.0/23 | 10.20.40.1 | .40.50 - .41.250 | Company Wi-Fi (tunneled to controller) | Po5 |
| 45 | WLAN-GUEST | 10.20.45.0/24 | 10.20.45.1 | .20 - .250 | Guest Wi-Fi, internet only | Po5 |
| 50 | PRINTERS | 10.20.50.0/24 | 10.20.50.1 | Reservations only | Printers and label printers | Po1, Po2, Po4, IDF-C uplink |
| 60 | CCTV | 10.20.60.0/24 | 10.20.60.1 | None | Camera recorder and IDF-B cameras (all static) | Po2 |
| 99 | NET-MGMT | 10.20.99.0/24 | 10.20.99.1 | Reservations only | Switches, APs, UPS cards | Po1, Po2, Po4, Po5, IDF-C uplink |
| 999 | PARKED | None | None | None | Unused ports; also trunk native VLAN | Native on all trunks |

**Sheet: IP Register**

| IP Register (static addresses and DHCP reservations) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| VLAN | IP address | Hostname | Device | MAC | Assignment | Closet | Status | Notes |
| 5 | 10.20.5.8 | HV01 | Hypervisor host | F4:03:43:6B:B7:72 | Static | MDF | In use |   |
| 5 | 10.20.5.9 | HV02 | Hypervisor host | F4:03:43:70:FE:9F | Static | MDF | In use |   |
| 5 | 10.20.5.11 | SFC-DC01 | Domain controller / DHCP / DNS (VM) | 00:50:56:93:0D:F0 | Static | MDF | In use | On HV01/HV02 |
| 5 | 10.20.5.12 | SFC-DC02 | Domain controller / DNS (VM) | 00:50:56:47:A9:23 | Static | MDF | In use | On HV01/HV02 |
| 5 | 10.20.5.15 | SFC-FILE01 | File server (VM) | 00:50:56:51:92:6F | Static | MDF | In use | On HV01/HV02 |
| 5 | 10.20.5.20 | SFC-ERP01 | ERP server (VM) | 00:50:56:D6:17:4C | Static | MDF | In use | On HV01/HV02 |
| 5 | 10.20.5.25 | RIP01 | Prepress RIP server | F4:03:43:80:5B:6B | Static | MDF | In use |   |
| 5 | 10.20.5.26 | NAS01 | Artwork storage | F4:03:43:64:21:FB | Static | MDF | In use |   |
| 5 | 10.20.5.30 | BKUP01 | Backup server | F4:03:43:A5:BF:F8 | Static | MDF | In use |   |
| 5 | 10.20.5.40 | SFC-VOIP01 | Call manager (VM) | 00:50:56:A2:8E:5F | Static | MDF | In use | On HV01/HV02 |
| 5 | 10.20.5.41 | SFC-VOIP02 | Voicemail (VM) | 00:50:56:34:35:D3 | Static | MDF | In use | On HV01/HV02 |
| 20 | 10.20.20.240 | ATA-SHP-01 | Fax adapter (ATA) | 70:6D:15:2F:F1:85 | Static | IDF-B | In use |   |
| 30 | 10.20.30.20 |   |   |   |   |   | Available | was NVR01, released 2026-03-07 |
| 30 | 10.20.30.21 | CTP-01 | Platesetter controller | 00:90:E8:75:44:65 | Static | IDF-A | In use |   |
| 30 | 10.20.30.22 | CTP-PROC | Plate processor | 00:90:E8:9E:BA:F6 | Static | IDF-A | In use |   |
| 30 | 10.20.30.31 | PR1-CON | Press console | 28:63:36:74:7F:50 | Static | IDF-A | In use |   |
| 30 | 10.20.30.32 | PR1-CLR | Color scanner | 00:90:E8:FD:DA:B2 | Static | IDF-A | In use |   |
| 30 | 10.20.30.33 | PR2-CON | Press console | 28:63:36:C5:90:05 | Static | IDF-A | In use |   |
| 30 | 10.20.30.34 | PR2-CLR | Color scanner | 00:90:E8:2C:6C:C4 | Static | IDF-A | In use |   |
| 30 | 10.20.30.35 | PR3-CON | Press console | 28:63:36:79:35:65 | Static | IDF-A | In use |   |
| 30 | 10.20.30.36 | INK-01 | Ink dispenser | 00:90:E8:15:27:AA | Static | IDF-A | In use |   |
| 30 | 10.20.30.37 | SHT-HMI | Sheeter HMI | 28:63:36:7D:C6:37 | Static | IDF-A | In use |   |
| 30 | 10.20.30.41 | DC1-HMI | Die cutter HMI | 28:63:36:42:F9:54 | Static | IDF-B | In use |   |
| 30 | 10.20.30.42 | DC2-HMI | Die cutter HMI | 28:63:36:84:1C:C2 | Static | IDF-B | In use |   |
| 30 | 10.20.30.43 | DC3-HMI | Die cutter HMI | 28:63:36:71:D2:F7 | Static | IDF-B | In use |   |
| 30 | 10.20.30.51 | FG1-HMI | Folder-gluer HMI | 28:63:36:CE:51:4F | Static | IDF-B | In use |   |
| 30 | 10.20.30.52 | FG1-GLUE | Glue inspection controller | 00:90:E8:1E:A6:84 | Static | IDF-B | In use |   |
| 30 | 10.20.30.53 | FG2-HMI | Folder-gluer HMI | 28:63:36:2F:E3:63 | Static | IDF-B | In use |   |
| 30 | 10.20.30.54 | FG2-GLUE | Glue inspection controller | 00:90:E8:1F:0D:F2 | Static | IDF-B | In use |   |
| 30 | 10.20.30.55 | FG3-HMI | Folder-gluer HMI | 28:63:36:92:F5:F4 | Static | IDF-B | In use |   |
| 30 | 10.20.30.56 |   |   |   |   |   | Available | was FG3-GLUE, released 2024-05-21 |
| 30 | 10.20.30.57 | WP1-HMI | Window patcher HMI | 28:63:36:D5:0D:1E | Static | IDF-B | In use |   |
| 30 | 10.20.30.58 |   |   |   |   |   | Available | was ST1-PLC, released 2026-03-07 |
| 30 | 10.20.30.61 | QA-BCT-01 | Box compression tester | 00:90:E8:10:CC:28 | Static | IDF-B | In use |   |
| 30 | 10.20.30.62 | SCL-ADH-01 | Drum scale indicator | 00:90:E8:27:58:AA | Static | IDF-B | In use |   |
| 30 | 10.20.30.63 | CMP-01 | Air compressor controller | 00:90:E8:33:3D:6E | Static | IDF-B | In use |   |
| 30 | 10.20.30.64 | RTU-GW-01 | Rooftop unit gateway | 00:90:E8:1F:8A:79 | Static | IDF-B | In use |   |
| 30 | 10.20.30.65 | SW1-PLC | Stretch wrapper PLC | 28:63:36:D5:63:9C | Static | IDF-B | In use |   |
| 30 | 10.20.30.66 | PAL-HMI | Palletizer HMI | 28:63:36:5D:AA:F8 | Static | IDF-B | In use |   |
| 30 | 10.20.30.67 | PAL-ROB | Robot controller | 00:90:E8:00:F3:06 | Static | IDF-B | In use |   |
| 30 | 10.20.30.68 | SCL-DOCK-01 | Scale indicator | 00:90:E8:AD:A5:C9 | Static | IDF-B | In use |   |
| 30 | 10.20.30.69 | SCL-DOCK-02 | Scale indicator | 00:90:E8:F7:5D:64 | Static | IDF-B | In use |   |
| 30 | 10.20.30.70 | CHG-01 | Charger monitor | 00:90:E8:74:52:FD | Static | IDF-B | In use |   |
| 30 | 10.20.30.71 | CLK-FIN-01 | Time clock | 00:07:26:01:9A:5C | Static | IDF-B | In use |   |
| 30 | 10.20.30.72 | CLK-SHP-01 | Time clock | 00:07:26:8C:C8:00 | Static | IDF-B | In use |   |
| 30 | 10.20.30.73 | DOOR-SHP-01 | Door controller | B8:A4:4F:6B:C0:D0 | Static | IDF-B | In use |   |
| 30 | 10.20.30.74 | CLK-PRS-01 | Time clock | 00:07:26:21:5B:D6 | Static | IDF-A | In use |   |
| 30 | 10.20.30.75 | BAL-PLC | Baler PLC | 28:63:36:30:45:60 | Static | IDF-C | In use |   |
| 30 | 10.20.30.76 | SCL-RCV-01 | Scale indicator | 00:90:E8:F9:3B:F1 | Static | IDF-C | In use |   |
| 30 | 10.20.30.77 | CLK-WHS-01 | Time clock | 00:07:26:59:EC:E4 | Static | IDF-C | In use |   |
| 30 | 10.20.30.81 |   |   |   |   |   | Available | was CAM-FIN-01, released 2026-03-07 |
| 30 | 10.20.30.82 |   |   |   |   |   | Available | was CAM-FIN-02, released 2026-03-07 |
| 30 | 10.20.30.83 |   |   |   |   |   | Available | was CAM-DOCK-01, released 2026-03-07 |
| 30 | 10.20.30.84 |   |   |   |   |   | Available | was CAM-DOCK-02, released 2026-03-07 |
| 30 | 10.20.30.85 |   |   |   |   |   | Available | was CAM-DOCK-03, released 2026-03-07 |
| 30 | 10.20.30.86 |   |   |   |   |   | Available | was CAM-LOT-01, released 2026-03-07 |
| 30 | 10.20.30.87 | CAM-PRS-01 | IP camera | B8:A4:4F:96:17:A7 | Static | IDF-A | In use |   |
| 30 | 10.20.30.88 | CAM-PRS-02 | IP camera | B8:A4:4F:DB:B9:31 | Static | IDF-A | In use |   |

… (56 more rows in the original file)

**Sheet: Uplinks**

| Uplinks and Trunks |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Link ID | A end | A port | B end | B port | Media | Fiber strands | Speed | Port-channel | VLANs allowed | Status | Notes |
| L-01 | JST-MDF-CORE01 | Gi1/0/1 | JST-MDF-FW01 | port1 | Cat6 |   | 1G |   | All (routed at core) | Active |   |
| L-02 | JST-MDF-CORE01 | Gi2/0/1 | JST-MDF-FW01 | port2 | Cat6 |   | 1G |   | All (routed at core) | Active |   |
| L-03 | JST-MDF-CORE01 | Gi1/0/11 | JST-MDF-WLC01 | Te0/1/0 | Cat6 |   | 1G | Po5 | 40,45,99 | Active |   |
| L-04 | JST-MDF-CORE01 | Gi2/0/11 | JST-MDF-WLC01 | Te0/1/1 | Cat6 |   | 1G | Po5 | 40,45,99 | Active |   |
| L-05 | JST-MDF-CORE01 | Te1/1/1 | JST-IDFA-ASW01 | Te1/1/1 | OM3 fiber, 10G-SR | FC-A 1-2 | 10G | Po1 | 10,20,30,50,99 | Active |   |
| L-06 | JST-MDF-CORE01 | Te2/1/1 | JST-IDFA-ASW01 | Te1/1/2 | OM3 fiber, 10G-SR | FC-A 3-4 | 10G | Po1 | 10,20,30,50,99 | Active |   |
| L-07 | JST-MDF-CORE01 | Te1/1/2 | JST-IDFB-ASW01 | Te1/1/1 | OM3 fiber, 10G-SR | FC-B 1-2 | 10G | Po2 | 10,20,30,50,60,99 | Active |   |
| L-08 | JST-IDFB-ASW01 | Gi1/0/50 | JST-IDFB-ASW02 | Gi1/0/49 | LC jumper in rack, 1000-SX |   | 1G |   | 10,20,30,50,99 | Removed | Removed 2026-03-07 with the old switches |
| L-09 | JST-MDF-CORE01 | Te1/1/3 | JST-IDFC-ASW01 | Gi1/1/1 | OM3 fiber, 1000-SX | FC-C 1-2 | 1G |   | 10,20,30,50,99 | Active |   |
| L-10 | JST-MDF-CORE01 | Te1/1/4 | JST-MDF-ASW01 | Te1/1/1 | DAC, 1 m |   | 10G | Po4 | 10,20,50,99 | Active |   |
| L-11 | JST-MDF-CORE01 | Te2/1/4 | JST-MDF-ASW01 | Te1/1/2 | DAC, 1 m |   | 10G | Po4 | 10,20,50,99 | Active |   |
| L-12 | JST-MDF-CORE01 | Te2/1/2 | JST-IDFB-ASW01 | Te2/1/1 | OM3 fiber, 10G-SR | FC-B 3-4 | 10G | Po2 | 10,20,30,50,60,99 | Active |   |

**Sheet: Fiber Plant**

| Fiber Plant (all home runs from the MDF) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Cable | To closet | Type | Length | Strands | MDF end | Closet end | Link | Status | Notes |
| FC-A | IDF-A | 12-strand OM3, LC | 74 m | 1-2 | LIU-1 ports 1-12 | FIB-A1 | L-05 | In use |   |
| FC-A | IDF-A | 12-strand OM3, LC | 74 m | 3-4 | LIU-1 ports 1-12 | FIB-A1 | L-06 | In use |   |
| FC-A | IDF-A | 12-strand OM3, LC | 74 m | 5-6 | LIU-1 ports 1-12 | FIB-A1 |   | Spare |   |
| FC-A | IDF-A | 12-strand OM3, LC | 74 m | 7-8 | LIU-1 ports 1-12 | FIB-A1 |   | Spare |   |
| FC-A | IDF-A | 12-strand OM3, LC | 74 m | 9-10 | LIU-1 ports 1-12 | FIB-A1 |   | Spare |   |
| FC-A | IDF-A | 12-strand OM3, LC | 74 m | 11-12 | LIU-1 ports 1-12 | FIB-A1 |   | Spare |   |
| FC-B | IDF-B | 12-strand OM3, LC | 118 m | 1-2 | LIU-1 ports 13-24 | FIB-B1 | L-07 | In use |   |
| FC-B | IDF-B | 12-strand OM3, LC | 118 m | 3-4 | LIU-1 ports 13-24 | FIB-B1 | L-12 | In use | Tested good 2023-04 |
| FC-B | IDF-B | 12-strand OM3, LC | 118 m | 5-6 | LIU-1 ports 13-24 | FIB-B1 |   | Spare |   |
| FC-B | IDF-B | 12-strand OM3, LC | 118 m | 7-8 | LIU-1 ports 13-24 | FIB-B1 |   | Spare |   |
| FC-B | IDF-B | 12-strand OM3, LC | 118 m | 9-10 | LIU-1 ports 13-24 | FIB-B1 |   | Spare |   |
| FC-B | IDF-B | 12-strand OM3, LC | 118 m | 11-12 | LIU-1 ports 13-24 | FIB-B1 |   | Fault | Strand 12 broken at the MDF end; do not use |
| FC-C | IDF-C | 12-strand OM3, LC | 191 m | 1-2 | LIU-2 ports 1-12 | FIB-C1 | L-09 | In use |   |
| FC-C | IDF-C | 12-strand OM3, LC | 191 m | 3-4 | LIU-2 ports 1-12 | FIB-C1 |   | Spare |   |
| FC-C | IDF-C | 12-strand OM3, LC | 191 m | 5-6 | LIU-2 ports 1-12 | FIB-C1 |   | Spare |   |
| FC-C | IDF-C | 12-strand OM3, LC | 191 m | 7-8 | LIU-2 ports 1-12 | FIB-C1 |   | Spare |   |
| FC-C | IDF-C | 12-strand OM3, LC | 191 m | 9-10 | LIU-2 ports 1-12 | FIB-C1 |   | Spare |   |
| FC-C | IDF-C | 12-strand OM3, LC | 191 m | 11-12 | LIU-2 ports 1-12 | FIB-C1 |   | Spare |   |

**Sheet: Port Map MDF**

| Port Map - MDF (core stack, then ASW01) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Switch | Port | Type | Jack | Location | Device | Hostname | VLAN | Voice | Speed | PoE (Y/N) | Status | Notes |
| JST-MDF-CORE01 | Gi1/0/1 | Access | direct | MDF rack | Firewall, LAN side | JST-MDF-FW01 | Trunk |   | 1G | N | In use | Link L-01 |
| JST-MDF-CORE01 | Gi1/0/2 | Access | direct | MDF rack | Hypervisor host | HV01 | 5 |   | 1G | N | In use | Second NIC on Gi2/0/2 |
| JST-MDF-CORE01 | Gi1/0/3 | Access | direct | MDF rack | Hypervisor host | HV02 | 5 |   | 1G | N | In use | Second NIC on Gi2/0/3 |
| JST-MDF-CORE01 | Gi1/0/4 | Access | direct | MDF rack | Backup server | BKUP01 | 5 |   | 1G | N | In use |   |
| JST-MDF-CORE01 | Gi1/0/5 | Access | direct | MDF rack | Prepress RIP server | RIP01 | 5 |   | 1G | N | In use |   |
| JST-MDF-CORE01 | Gi1/0/6 | Access | direct | MDF rack | Artwork storage | NAS01 | 5 |   | 1G | N | In use | Second NIC on Gi2/0/6 |
| JST-MDF-CORE01 | Gi1/0/7 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/8 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/9 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/10 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/11 | Access | direct | MDF rack | Wi-Fi controller | JST-MDF-WLC01 | Trunk |   | 1G | N | In use | Po5, link L-03 |
| JST-MDF-CORE01 | Gi1/0/12 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/13 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/14 | Access | direct | MDF rack | Camera recorder | NVR01 | 60 |   | 1G | N | In use |   |
| JST-MDF-CORE01 | Gi1/0/15 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/16 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/17 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/18 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/19 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/20 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/21 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/22 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/23 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/24 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/25 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/26 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/27 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/28 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/29 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/30 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/31 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/32 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/33 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/34 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/35 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/36 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/37 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/38 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/39 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/40 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/41 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/42 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/43 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/44 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/45 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/46 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/47 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi1/0/48 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-MDF-CORE01 | Te1/1/1 | Uplink |   |   | JST-IDFA-ASW01 Te1/1/1 |   | Trunk |   | 10G | N | In use | Po1, link L-05 |
| JST-MDF-CORE01 | Te1/1/2 | Uplink |   |   | JST-IDFB-ASW01 Te1/1/1 |   | Trunk |   | 10G | N | In use | Po2, link L-07 |
| JST-MDF-CORE01 | Te1/1/3 | Uplink |   |   | JST-IDFC-ASW01 Gi1/1/1 |   | Trunk |   | 1G | N | In use | Link L-09 |
| JST-MDF-CORE01 | Te1/1/4 | Uplink |   |   | JST-MDF-ASW01 Te1/1/1 |   | Trunk |   | 10G | N | In use | Po4, link L-10 |
| JST-MDF-CORE01 | Te1/1/5 | Uplink |   |   |   |   |   |   |   | N | Spare |   |
| JST-MDF-CORE01 | Te1/1/6 | Uplink |   |   |   |   |   |   |   | N | Spare |   |
| JST-MDF-CORE01 | Te1/1/7 | Uplink |   |   |   |   |   |   |   | N | Spare |   |
| JST-MDF-CORE01 | Te1/1/8 | Uplink |   |   |   |   |   |   |   | N | Spare |   |
| JST-MDF-CORE01 | Gi2/0/1 | Access | direct | MDF rack | Firewall, LAN side | JST-MDF-FW01 | Trunk |   | 1G | N | In use | Link L-02 |
| JST-MDF-CORE01 | Gi2/0/2 | Access | direct | MDF rack | Hypervisor host | HV01 | 5 |   | 1G | N | In use | Second NIC |

… (106 more rows in the original file)

**Sheet: Port Map IDF-A**

| Port Map - IDF-A, pressroom mezzanine |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Switch | Port | Type | Jack | Location | Device | Hostname | VLAN | Voice | Speed | PoE (Y/N) | Status | Notes |
| JST-IDFA-ASW01 | Gi1/0/1 | Access | A1-01 | Prepress, station 1 | PC + desk phone | SFC-PC-0110 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/2 | Access | A1-02 | Prepress, station 2 | PC + desk phone | SFC-PC-0111 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/3 | Access | A1-03 | Prepress, station 3 | PC + desk phone | SFC-PC-0112 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/4 | Access | A1-04 | Prepress, station 4 | PC + desk phone | SFC-PC-0113 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/5 | Access | A1-05 | Prepress | Proofer, Epson P9570 | PRN-PRF-01 | 50 |   | 1G | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/6 | Access | A1-06 | Prepress | Laser printer, HP M507 | PRN-PRE-01 | 50 |   | 1G | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/7 | Access | A1-07 | Plate room | Platesetter controller | CTP-01 | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/8 | Access | A1-08 | Plate room | Plate processor | CTP-PROC | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/9 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/10 | Access | A1-10 | Press 1 | Press console | PR1-CON | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/11 | Access | A1-11 | Press 1 | Job terminal (thin client) | SFC-TC-011 | 30 |   | 1G | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/12 | Access | A1-12 | Press 1 | Color scanner | PR1-CLR | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/13 | Access | A1-13 | Press 2 | Press console | PR2-CON | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/14 | Access | A1-14 | Press 2 | Job terminal (thin client) | SFC-TC-012 | 30 |   | 1G | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/15 | Access | A1-15 | Press 2 | Color scanner | PR2-CLR | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/16 | Access | A1-16 | Press 3 | Press console | PR3-CON | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/17 | Access | A1-17 | Press 3 | Job terminal (thin client) | SFC-TC-013 | 30 |   | 1G | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/18 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/19 | Access | A1-19 | Pressroom office, desk 1 | PC + desk phone | SFC-PC-0120 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/20 | Access | A1-20 | Pressroom office, desk 2 | PC + desk phone | SFC-PC-0121 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/21 | Access | A1-21 | Pressroom office | Laser printer, HP M507 | PRN-PRS-01 | 50 |   | 1G | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/22 | Access | A1-22 | Ink room | Ink dispenser | INK-01 | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/23 | Access | A1-23 | Ink room | Wall phone |   | 10 | 20 | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/24 | Access | A1-24 | Pressroom, time clock | Time clock | CLK-PRS-01 | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/25 | Access | A1-25 | Pressroom, east | IP camera | CAM-PRS-01 | 30 |   | 100M | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/26 | Access | A1-26 | Pressroom, west | IP camera | CAM-PRS-02 | 30 |   | 100M | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/27 | Access | A1-27 | Prepress | Wireless AP | AP-PRE-01 | 99 |   | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/28 | Access | A1-28 | Pressroom east | Wireless AP | AP-PRS-01 | 99 |   | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/29 | Access | A1-29 | Pressroom west | Wireless AP | AP-PRS-02 | 99 |   | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/30 | Access | A1-30 | Pressroom floor, col. B4 | Wall phone |   | 10 | 20 | 1G | Y | In use |   |
| JST-IDFA-ASW01 | Gi1/0/31 | Access | A1-31 | Sheeter | Job terminal (thin client) | SFC-TC-014 | 30 |   | 1G | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/32 | Access | A1-32 | Sheeter | Sheeter HMI | SHT-HMI | 30 |   | 100M | N | In use |   |
| JST-IDFA-ASW01 | Gi1/0/33 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/34 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/35 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/36 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/37 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/38 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/39 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/40 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/41 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/42 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/43 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/44 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/45 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/46 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Gi1/0/47 | Access | direct | IDF-A rack | UPS management card | UPS-IDFA | 99 |   | 100M | N | In use | Patched straight to the switch, no jack |
| JST-IDFA-ASW01 | Gi1/0/48 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Te1/1/1 | Uplink |   |   | JST-MDF-CORE01 Te1/1/1 |   | Trunk |   | 10G | N | In use | Po1, link L-05 |
| JST-IDFA-ASW01 | Te1/1/2 | Uplink |   |   | JST-MDF-CORE01 Te2/1/1 |   | Trunk |   | 10G | N | In use | Po1, link L-06 |
| JST-IDFA-ASW01 | Te1/1/3 | Uplink |   |   |   |   |   |   |   | N | Spare |   |
| JST-IDFA-ASW01 | Te1/1/4 | Uplink |   |   |   |   |   |   |   | N | Spare |   |

**Sheet: Port Map IDF-B**

| Port Map - IDF-B, finishing (one stack: member 1 = Gi1, top switch; member 2 = Gi2, below it) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev 15: whole tab redone, new switches 2026-03-07. Link, speed and PoE as read 2026-03-10. Jack B1-nn is on port Gi1/0/nn and B2-nn on Gi2/0/nn, except B1-36 and B2-16.<br>Drops with no port: B1-24 is dead in the wall plate. B2-35 is unpatched. B3-10, 11 and 12 are tested good with nothing on them. … |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch | Port | Type | Jack | Location | Device | Hostname | VLAN | Voice | Speed | PoE (Y/N) | Status | Notes |
| JST-IDFB-ASW01 | Gi1/0/1 | Access | B1-01 | Finishing office, desk 1 | PC + desk phone | SFC-PC-0141 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/2 | Access | B1-02 | Finishing office, desk 2 | PC + desk phone | SFC-PC-0142 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/3 | Access | B1-03 | Finishing office, desk 3 | PC + desk phone | SFC-PC-0167 | 10 | 20 | 1G | Y | In use | Second-shift lead |
| JST-IDFB-ASW01 | Gi1/0/4 | Access | B1-04 | Finishing office | Laser printer, HP M507 | PRN-FIN-01 | 50 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/5 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFB-ASW01 | Gi1/0/6 | Access | B1-06 | Die cutter 1 | Die cutter HMI | DC1-HMI | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/7 | Access | B1-07 | Die cutter 1 | Job terminal (thin client) | SFC-TC-021 | 30 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/8 | Access | B1-08 | Die cutter 2 | Die cutter HMI | DC2-HMI | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/9 | Access | B1-09 | Die cutter 2 | Job terminal (thin client) | SFC-TC-022 | 30 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/10 | Access | B1-10 | Die cutter 3 | Die cutter HMI | DC3-HMI | 30 |   | 100M | N | In use | Faceplate still labeled 1-10 |
| JST-IDFB-ASW01 | Gi1/0/11 | Access | B1-11 | Die cutter 3 | Job terminal (thin client) | SFC-TC-023 | 30 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/12 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFB-ASW01 | Gi1/0/13 | Access | B1-13 | Folder-gluer 1 | Folder-gluer HMI | FG1-HMI | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/14 | Access | B1-14 | Folder-gluer 1 | Job terminal (thin client) | SFC-TC-024 | 30 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/15 | Access | B1-15 | Folder-gluer 1 | Glue inspection controller | FG1-GLUE | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/16 | Access | B1-16 | Folder-gluer 2 | Folder-gluer HMI | FG2-HMI | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/17 | Access | B1-17 | Folder-gluer 2 | Job terminal (thin client) | SFC-TC-025 | 30 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/18 | Access | B1-18 | Folder-gluer 2 | Glue inspection controller | FG2-GLUE | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/19 | Access | B1-19 | Folder-gluer 3 | Folder-gluer HMI | FG3-HMI | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/20 | Access | B1-20 | Folder-gluer 3 | Job terminal (thin client) | SFC-TC-026 | 30 |   |   | N | Patched | No link 2026-03-10: terminal out for reimage |
| JST-IDFB-ASW01 | Gi1/0/21 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFB-ASW01 | Gi1/0/22 | Access | B1-22 | Window patcher | Window patcher HMI | WP1-HMI | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/23 | Access | B1-23 | Window patcher | Job terminal (thin client) | SFC-TC-027 | 30 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/24 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFB-ASW01 | Gi1/0/25 | Access | B1-25 | QA lab, bench 1 | PC | SFC-PC-0150 | 10 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/26 | Access | B1-26 | QA lab, bench 2 | PC | SFC-PC-0151 | 10 |   |   | N | Patched | No link 2026-03-10: PC is off, bench empty |
| JST-IDFB-ASW01 | Gi1/0/27 | Access | B1-27 | QA lab | Box compression tester | QA-BCT-01 | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/28 | Access | B1-28 | QA lab | Label printer, Zebra ZD421 | PRN-QA-01 | 50 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/29 | Access | B1-29 | QA lab | Wall phone |   | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/30 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFB-ASW01 | Gi1/0/31 | Access | B1-31 | Finishing, time clock | Time clock | CLK-FIN-01 | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/32 | Access | B1-32 | Finishing floor, col. F6 | Wall phone |   | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/33 | Access | B1-33 | Finishing, NE corner | IP camera | CAM-FIN-01 | 60 |   | 100M | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/34 | Access | B1-34 | Finishing, folder-gluer aisle | IP camera | CAM-FIN-02 | 60 |   | 100M | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/35 | Access | B1-35 | Finishing north, col. F4 | Wireless AP | AP-FIN-01 | 99 |   | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/36 | Access |   |   |   |   | 999 |   |   | N | Spare |   |
| JST-IDFB-ASW01 | Gi1/0/37 | Access | B1-37 | Adhesive room | Drum scale indicator | SCL-ADH-01 | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/38 | Access | B1-38 | Break room | Employee kiosk | SFC-KSK-03 | 10 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/39 | Access | B1-39 | Break room | Signage TV player | SIGN-BRK-01 | 10 |   | 1G | N | In use | HR signage, DHCP. Added to the book in Rev 15 |
| JST-IDFB-ASW01 | Gi1/0/40 | Access | B1-40 | Break room | Wall phone |   | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/41 | Access | B3-05 | Finishing center, col. F7 | Wireless AP | AP-FIN-03 | 99 |   | 1G | Y | In use | New drop, tested 2026-02-19 |
| JST-IDFB-ASW01 | Gi1/0/42 | Access | B1-42 | Maintenance shop, desk 1 | PC + desk phone | SFC-PC-0133 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/43 | Access | B1-43 | Maintenance shop, desk 2 | PC + desk phone | SFC-PC-0134 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi1/0/44 | Access | B1-44 | Maintenance shop | Laser printer, HP M507 | PRN-MNT-01 | 50 |   | 1G | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/45 | Access | B1-45 | Compressor room | Air compressor controller | CMP-01 | 30 |   | 100M | N | In use |   |
| JST-IDFB-ASW01 | Gi1/0/46 | Access | B1-46 | Roof access, stair 2 | Rooftop unit gateway | RTU-GW-01 | 30 |   | 100M | N | In use | HVAC contractor has the login |
| JST-IDFB-ASW01 | Gi1/0/47 | Access | B3-01 | Finishing, die cutter aisle | IP camera | CAM-FIN-03 | 60 |   | 100M | Y | In use | New drop, tested 2026-02-19 |
| JST-IDFB-ASW01 | Gi1/0/48 | Access | B3-03 | Dock, packing stations | IP camera | CAM-DOCK-04 | 60 |   | 100M | Y | In use | New drop, tested 2026-02-19 |
| JST-IDFB-ASW01 | Te1/1/1 | Uplink |   |   | JST-MDF-CORE01 Te1/1/2 |   | Trunk |   | 10G | N | In use | Po2, link L-07 |
| JST-IDFB-ASW01 | Te1/1/2 | Uplink |   |   |   |   |   |   |   | N | Spare |   |
| JST-IDFB-ASW01 | Te1/1/3 | Uplink |   |   |   |   |   |   |   | N | Spare |   |
| JST-IDFB-ASW01 | Te1/1/4 | Uplink |   |   |   |   |   |   |   | N | Spare |   |
| JST-IDFB-ASW01 | Gi2/0/1 | Access | B2-01 | Shipping office, desk 1 | PC + desk phone | SFC-PC-0152 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi2/0/2 | Access | B2-02 | Shipping office, desk 2 | PC + desk phone | SFC-PC-0153 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi2/0/3 | Access | B2-03 | Shipping office, desk 3 | PC + desk phone | SFC-PC-0154 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi2/0/4 | Access | B2-04 | Shipping office, desk 4 | PC + desk phone | SFC-PC-0155 | 10 | 20 | 1G | Y | In use |   |
| JST-IDFB-ASW01 | Gi2/0/5 | Access | B2-05 | Shipping office, desk 5 | PC | SFC-PC-0156 | 10 |   |   | N | Patched | No phone at this desk. PC off, no link 2026-03-10 |

… (47 more rows in the original file)

… (2 more sheets in the original file: Port Map IDF-C, Rack Elevations)
