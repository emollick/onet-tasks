# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-014\_Configuration\_Schedules.xlsx

[Open the file](output/26-014_Configuration_Schedules.xlsx) · Excel workbook, 70 KB

**Sheet: Read first**

| Configuration schedules, Fishing River telemetry and SCADA host |   |
|---|---|
| Contract FR-2026-02, project 26-014. Issued 13 July 2026 for District approval, with the Design Specification and Installation and Cutover Procedure. |   |
| All values are final. Shaded yellow = the value to type in. The reason for each value is in the specification. |   |
| Sheet | What it holds |
| Addresses | Fixed address, mask and gateway of every device; VLANs; server direct cable; time source |
| Switch and firewall | SW1 ports, FW1 ports and firewall rules |
| Radio settings | Every field of all 11 radios |
| Signal levels | Expected RSSI in both directions, fade margin, power limit check, and space to record the readings |
| HydroView devices | Channels, final device settings, and the parked settings used until a site is moved |
| HydroView blocks, pair | Read blocks, level relays, server pair, history |
| HydroView tags | All 292 tags with the protocol address to enter |
| Controllers | Communication settings before and after the move; pump behaviour on loss of the host |
| Existing host | Which sites are enabled on the existing host, and when |
| Point check | Check sheet for the site-by-site point check, one page or more per site |
| Panel cards | Text for the laminated card in each panel |
| Seven things to have in mind when entering |   |
| 1.  HydroView counts registers from zero. Enter the protocol address, not the 4xxxx number: 40133 is entered as 132. |   |
| 2.  Word order is LH at S03, S04, S08, S09 and S10 (M12 controllers) and HL at all others. The HydroView default is HL. |   |
| 3.  The controller at S10 answers to Unit ID 12, not 10. |   |
| 4.  First connection of every site: OutputEnable = 0, read, Tools &gt; Adopt Device Values, compare, and only then OutputEnable = 1. With the default of 1, HydroView writes zeros over the pump set points. |   |
| 5.  S01 is read as two blocks. One block of 148 registers is longer than Modbus allows (125) and would not be answered. |   |
| 6.  All radios run at 250 kbps. A radio left at the factory 500 kbps does not link. |   |
| 7.  A site that has not yet been moved stays on the parked settings, so that it does not slow the others. |   |

**Sheet: Addresses**

| Network addresses |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Mask for every address below is 255.255.255.0 except the direct cable between the servers. No DHCP on any VLAN. |   |   |   |   |   |   |
| VLANs |   |   |   |   |   |   |
| VLAN | Use | Network | Mask | Gateway (FW1) | DHCP | Remark |
| 10 | Servers | 10.47.10.0 | 255.255.255.0 | 10.47.10.1 | Off |   |
| 20 | Telemetry (radios and controllers) | 10.47.20.0 | 255.255.255.0 | 10.47.20.1 | Off | No path to or from the Internet |
| 30 | Operator PCs | 10.47.30.0 | 255.255.255.0 | 10.47.30.1 | Off |   |
| 99 | Management of SW1, UPS1, FW1 | 10.47.99.0 | 255.255.255.0 | 10.47.99.1 | Off |   |
| Devices |   |   |   |   |   |   |
| Device | Description | Address | Mask | Gateway | VLAN | Remark |
| HV-A | Server, network port 1 | 10.47.10.11 | 255.255.255.0 | 10.47.10.1 | 10 | USB license key stays in this server |
| HV-B | Server, network port 1 | 10.47.10.12 | 255.255.255.0 | 10.47.10.1 | 10 |   |
| HV-A | Server, network port 2 (direct cable) | 172.31.255.1 | 255.255.255.252 | none | - | Cable straight to HV-B port 2 |
| HV-B | Server, network port 2 (direct cable) | 172.31.255.2 | 255.255.255.252 | none | - | Cable straight to HV-A port 2 |
| OP1 | Operator PC, control room | 10.47.30.21 | 255.255.255.0 | 10.47.30.1 | 30 |   |
| OP2 | Operator PC, plant lab | 10.47.30.22 | 255.255.255.0 | 10.47.30.1 | 30 | District office reaches this PC only, by VPN |
| SW1 | Managed switch | 10.47.99.2 | 255.255.255.0 | 10.47.99.1 | 99 |   |
| UPS1 | Rack UPS network card | 10.47.99.3 | 255.255.255.0 | 10.47.99.1 | 99 |   |
| FW1 | Firewall | .1 on VLANs 10, 20, 30, 99 | 255.255.255.0 | - | all | Address toward the District office: as given by the District |
| R01 | S01 WTP High Service: radio | 10.47.20.10 | 255.255.255.0 | 10.47.20.1 | 20 |   |
| S01 PLC | S01 WTP High Service: C30 controller | 10.47.20.11 | 255.255.255.0 | 10.47.20.1 | 20 | Wired to SW1 port 6, not through the radio |
| R02 | S02 Ridge Tower: radio | 10.47.20.20 | 255.255.255.0 | 10.47.20.1 | 20 | Access Point |
| S02 PLC | S02 Ridge Tower: C30 controller | 10.47.20.21 | 255.255.255.0 | 10.47.20.1 | 20 | Wired to an Ethernet port of the radio |
| R03 | S03 Elm Grove Booster: radio | 10.47.20.30 | 255.255.255.0 | 10.47.20.1 | 20 | Also the address of the M12 controller, through the Modbus gateway |
| R04 | S04 Elm Grove Standpipe: radio | 10.47.20.40 | 255.255.255.0 | 10.47.20.1 | 20 | Also the address of the M12 controller, through the Modbus gateway |
| R05 | S05 Foxtail Booster: radio | 10.47.20.50 | 255.255.255.0 | 10.47.20.1 | 20 |   |
| S05 PLC | S05 Foxtail Booster: C30 controller | 10.47.20.51 | 255.255.255.0 | 10.47.20.1 | 20 | Wired to an Ethernet port of the radio |
| R06 | S06 Foxtail Tower: radio | 10.47.20.60 | 255.255.255.0 | 10.47.20.1 | 20 |   |
| S06 PLC | S06 Foxtail Tower: C30 controller | 10.47.20.61 | 255.255.255.0 | 10.47.20.1 | 20 | Wired to an Ethernet port of the radio |
| R07 | S07 Well Field: radio | 10.47.20.70 | 255.255.255.0 | 10.47.20.1 | 20 |   |
| S07 PLC | S07 Well Field: C30 controller | 10.47.20.71 | 255.255.255.0 | 10.47.20.1 | 20 | Wired to an Ethernet port of the radio |
| R08 | S08 City Interconnect Vault: radio | 10.47.20.80 | 255.255.255.0 | 10.47.20.1 | 20 | Also the address of the M12 controller, through the Modbus gateway |
| R09 | S09 Cedar Lane PRV Vault: radio | 10.47.20.90 | 255.255.255.0 | 10.47.20.1 | 20 | Also the address of the M12 controller, through the Modbus gateway |
| R10 | S10 Route C Pressure Station: radio | 10.47.20.100 | 255.255.255.0 | 10.47.20.1 | 20 | Also the address of the M12 controller, through the Modbus gateway |
| R11 | S11 Highway N In-line Booster: radio | 10.47.20.110 | 255.255.255.0 | 10.47.20.1 | 20 |   |
| S11 PLC | S11 Highway N In-line Booster: C30 controller | 10.47.20.111 | 255.255.255.0 | 10.47.20.1 | 20 | Wired to an Ethernet port of the radio |
| The gateway must be entered in every radio and controller. The servers are on VLAN 10; without the gateway a device on VLAN 20 receives a request but its reply does not come back. |   |   |   |   |   |   |
| Two values come from the District office: the address of FW1 toward the office, and the address of its time source. They do not affect telemetry or pump control. |   |   |   |   |   |   |
| Time: FW1 takes time from the District office and serves NTP at the gateway address of each VLAN. Time zone on servers and PCs: (UTC-06:00) Central Time (US &amp; Canada), daylight saving on. |   |   |   |   |   |   |

**Sheet: Switch and firewall**

| Switch SW1, firewall FW1 |   |   |   |   |   |
|---|---|---|---|---|---|
| Unused ports are shut down. Any port changed later is to be recorded here. |   |   |   |   |   |
| SW1 ports |   |   |   |   |   |
| Port | Connected to | VLAN | Mode | State |   |
| 1 | HV-A port 1 | 10 | untagged | on |   |
| 2 | HV-B port 1 | 10 | untagged | on |   |
| 3 | OP1 | 30 | untagged | on |   |
| 4 | OP2 | 30 | untagged | on |   |
| 5 | R01 (radio at S01) | 20 | untagged | on |   |
| 6 | S01 controller | 20 | untagged | on from 3 August |   |
| 7 | UPS1 | 99 | untagged | on |   |
| 8 to 22 | Not used | none | - | shut down |   |
| 23 | Service laptop | 99 | untagged | shut down when not in use |   |
| 24 | FW1 port 1 | 10, 20, 30, 99 | tagged | on |   |
| FW1 ports |   |   |   |   |   |
| Port | Connected to | VLAN | Mode | State |   |
| 1 | SW1 port 24 | 10, 20, 30, 99 | tagged | on |   |
| 2 | District office | outside | - | on |   |
| 3 to 5 | Not used | none | - | shut down |   |
| Firewall rules, in this order |   |   |   |   |   |
| Rule | From | To | Service | Action | Purpose |
| 1 | 10.47.10.11, 10.47.10.12 | 10.47.20.0/24 | TCP 502 | Allow | HydroView reads and writes the controllers |
| 2 | 10.47.10.11, 10.47.10.12 | Radios 10.47.20.10, .20 ... .110 (steps of 10) | TCP 443, UDP 161 | Allow | Radio web pages and SNMP |
| 3 | 10.47.10.11, 10.47.10.12 | 10.47.20.0/24 | ICMP echo | Allow | Link test traffic. Added to the design notes |
| 4 | 10.47.30.21, 10.47.30.22 | 10.47.10.11, 10.47.10.12 | TCP 5410 | Allow | HydroView client |
| 5 | District office VPN, named users | 10.47.30.22 (OP2) | TCP 3389 | Allow | Remote desktop to OP2 only |
| 6 | VLANs 10, 20, 30, 99 | FW1 | UDP 123 | Allow | Time |
| 7 | FW1 | District office time source | UDP 123 | Allow | Time. Address given by the District |
| 8 | Any | Any | Any | Deny and log | Everything else |

**Sheet: Radio settings**

| Radio settings, TR-900E |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Output power is lower than the factory 30 dBm at every radio. See Signal levels for the limit check. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Radio name | Site | Device mode | Network name | Data rate (kbps) | Output power (dBm) | Uplink Select | Address (mask 255.255.255.0) | Gateway | Antenna | Serial Mode | Serial port | Response Timeout (ms) | Controller on port |
| R01 | S01 WTP High Service | Remote | FRW-TLM | 250 | 25 | R02 | 10.47.20.10 | 10.47.20.1 | YA-910 | Off | - | - | none (switch) |
| R02 | S02 Ridge Tower | Access Point | FRW-TLM | 250 | 28 | none (AP) | 10.47.20.20 | 10.47.20.1 | OM-908 | Off | - | - | Ethernet |
| R03 | S03 Elm Grove Booster | Remote | FRW-TLM | 250 | 28 | R02 | 10.47.20.30 | 10.47.20.1 | YA-906 | Modbus Gateway | 9600-N-8-1 | 1000 | RS-232 |
| R04 | S04 Elm Grove Standpipe | Repeater | FRW-TLM | 250 | 29 | R02 | 10.47.20.40 | 10.47.20.1 | OM-906 | Modbus Gateway | 9600-N-8-1 | 1000 | RS-232 |
| R05 | S05 Foxtail Booster | Remote | FRW-TLM | 250 | 25 | R02 | 10.47.20.50 | 10.47.20.1 | YA-910 | Off | - | - | Ethernet |
| R06 | S06 Foxtail Tower | Remote | FRW-TLM | 250 | 25 | R04 | 10.47.20.60 | 10.47.20.1 | YA-910 | Off | - | - | Ethernet |
| R07 | S07 Well Field | Remote | FRW-TLM | 250 | 28 | R02 | 10.47.20.70 | 10.47.20.1 | YA-906 | Off | - | - | Ethernet |
| R08 | S08 City Interconnect Vault | Remote | FRW-TLM | 250 | 28 | R02 | 10.47.20.80 | 10.47.20.1 | YA-906 | Modbus Gateway | 9600-N-8-1 | 1000 | RS-232 |
| R09 | S09 Cedar Lane PRV Vault | Remote | FRW-TLM | 250 | 24 | R02 | 10.47.20.90 | 10.47.20.1 | YA-910 | Modbus Gateway | 9600-N-8-1 | 1000 | RS-232 |
| R10 | S10 Route C Pressure Station | Remote | FRW-TLM | 250 | 28 | R02 | 10.47.20.100 | 10.47.20.1 | YA-906 | Modbus Gateway | 9600-N-8-1 | 1000 | RS-232 |
| R11 | S11 Highway N In-line Booster | Remote | FRW-TLM | 250 | 24 | R02 | 10.47.20.110 | 10.47.20.1 | YA-910 | Off | - | - | Ethernet |
| R06 is the only radio that links to R04. Its antenna points at Elm Grove Standpipe, not at Ridge Tower. All others point at Ridge Tower; R04 has an omni antenna. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Uplink Select is set at every Remote. If it is left blank a radio may link through R04 and add traffic to it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hop pattern: leave the factory value at R02. It is set at the Access Point only; the other radios take it from there. Record it on the Ridge Tower card. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change the factory password of every radio and of SW1, FW1 and UPS1. Passwords are handed to the District separately and are not written here. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spare radios (2): keep at factory settings. To replace a radio, load every setting of the failed one from this sheet, then connect it. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Signal levels**

| Expected signal levels and power limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Path losses, antenna types and cable losses are from path study PA-2231. Antenna gain in dBi = catalog dBd + 2.15. Levels are for 250 kbps (receiver sensitivity -104 dBm). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RSSI "at the site" is read on the radio front panel or web page. RSSI "at the parent" is read in the Remote Table of R02 (for R06: of R04). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power limit: output power - cable loss + antenna gain must not exceed 36 dBm (47 CFR 15.247: 30 dBm and a 6 dBi antenna) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Radio | Site | Antenna | Gain (dBd) | Gain (dBi) | Cable loss (dB) | Output power (dBm) | Radiated EIRP (dBm) | Limit (dBm) | Room left (dB) | EIRP at factory 30 dBm |   |   |   |   |   |
| R01 | S01 WTP High Service | YA-910 | 10 | 12.15 | 1.5 | 25 | 35.65 | 36 | 0.35 | 40.65 |   |   |   |   |   |
| R02 | S02 Ridge Tower | OM-908 | 8 | 10.15 | 2.3 | 28 | 35.85 | 36 | 0.15 | 37.85 |   |   |   |   |   |
| R03 | S03 Elm Grove Booster | YA-906 | 6 | 8.15 | 0.9 | 28 | 35.25 | 36 | 0.75 | 37.25 |   |   |   |   |   |
| R04 | S04 Elm Grove Standpipe | OM-906 | 6 | 8.15 | 1.9 | 29 | 35.25 | 36 | 0.75 | 36.25 |   |   |   |   |   |
| R05 | S05 Foxtail Booster | YA-910 | 10 | 12.15 | 1.2 | 25 | 35.95 | 36 | 0.05 | 40.95 |   |   |   |   |   |
| R06 | S06 Foxtail Tower | YA-910 | 10 | 12.15 | 2 | 25 | 35.15 | 36 | 0.85 | 40.15 |   |   |   |   |   |
| R07 | S07 Well Field | YA-906 | 6 | 8.15 | 0.8 | 28 | 35.35 | 36 | 0.65 | 37.35 |   |   |   |   |   |
| R08 | S08 City Interconnect Vault | YA-906 | 6 | 8.15 | 0.7 | 28 | 35.45 | 36 | 0.55 | 37.45 |   |   |   |   |   |
| R09 | S09 Cedar Lane PRV Vault | YA-910 | 10 | 12.15 | 1 | 24 | 35.15 | 36 | 0.85 | 41.15 |   |   |   |   |   |
| R10 | S10 Route C Pressure Station | YA-906 | 6 | 8.15 | 0.9 | 28 | 35.25 | 36 | 0.75 | 37.25 |   |   |   |   |   |
| R11 | S11 Highway N In-line Booster | YA-910 | 10 | 12.15 | 1.1 | 24 | 35.05 | 36 | 0.95 | 41.05 |   |   |   |   |   |
| Signal levels |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Radio | Site | Parent | Path loss (dB) | RSSI at the site (dBm) | RSSI at the parent (dBm) | Fade margin at the site (dB) | Fade margin at the parent (dB) | Required (dB) | Accept at or above, at the site | Accept at or above, at the parent | Reading at install, site | Reading at install, parent | Reading on changeover day, site | Reading on changeover day, parent | Date |
| R01 | S01 WTP High Service | R02 | 112.3 | -65.8 | -68.8 | 38.2 | 35.2 | 20 | -70.8 | -73.8 |   |   |   |   |   |
| R03 | S03 Elm Grove Booster | R02 | 115.3 | -72.2 | -72.2 | 31.8 | 31.8 | 20 | -77.2 | -77.2 |   |   |   |   |   |
| R04 | S04 Elm Grove Standpipe | R02 | 115.7 | -73.6 | -72.6 | 30.4 | 31.4 | 20 | -78.6 | -77.6 |   |   |   |   |   |
| R05 | S05 Foxtail Booster | R02 | 124.9 | -78.1 | -81.1 | 25.9 | 22.9 | 20 | -83.1 | -86.1 |   |   |   |   |   |
| R06 | S06 Foxtail Tower | R04 | 118.9 | -73.5 | -77.5 | 30.5 | 26.5 | 20 | -78.5 | -82.5 |   |   |   |   |   |
| R07 | S07 Well Field | R02 | 110.6 | -67.4 | -67.4 | 36.6 | 36.6 | 20 | -72.4 | -72.4 |   |   |   |   |   |
| R08 | S08 City Interconnect Vault | R02 | 114.3 | -71 | -71 | 33 | 33 | 20 | -76 | -76 |   |   |   |   |   |
| R09 | S09 Cedar Lane PRV Vault | R02 | 122.1 | -75.1 | -79.1 | 28.9 | 24.9 | 20 | -80.1 | -84.1 |   |   |   |   |   |
| R10 | S10 Route C Pressure Station | R02 | 111.8 | -68.7 | -68.7 | 35.3 | 35.3 | 20 | -73.7 | -73.7 |   |   |   |   |   |
| R11 | S11 Highway N In-line Booster | R02 | 126.1 | -79.2 | -83.2 | 24.8 | 20.8 | 20 | -84.2 | -88.2 |   |   |   |   |   |
| If a reading is below the "accept" value: check connectors and aim, then re-aim once for the best reading. The smallest calculated margin is 20.8 dB, at the parent end of R11 (S11), and the contract asks for 20 dB in each direction. There is no room to lower the power there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: HydroView devices**

| HydroView 9 channels and devices |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Enter devices in the order shown: the sites that measure a tank level come before the sites that use it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Channels |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Devices |   |   |   |   |   |   |   |   |   |   |   |   |
| PLANT | S01 (by cable) |   |   |   |   |   |   |   |   |   |   |   |   |
| RADIO | S02 to S11 (by radio) |   |   |   |   |   |   |   |   |   |   |   |   |
| Final settings, in force from the moment the site is moved |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Name | Site | Channel | Host | Port | UnitID | PollInterval (s) | Timeout (ms) | Retries | DemoteAfter | WordOrder | OutputEnable (set last) | Set on | Remark |
| S02 | Ridge Tower | RADIO | 10.47.20.21 | 502 | 2 | 10 | 2000 | 1 | 0 | HL | 1 | Mon 3 Aug night | Address of the controller |
| S04 | Elm Grove Standpipe | RADIO | 10.47.20.40 | 502 | 4 | 10 | 2000 | 1 | 0 | LH | 1 | Sun 26 Jul night | Address of the radio (gateway to M12) |
| S06 | Foxtail Tower | RADIO | 10.47.20.61 | 502 | 6 | 10 | 2000 | 1 | 0 | HL | 1 | Thu 30 Jul night | Address of the controller |
| S01 | WTP High Service | PLANT | 10.47.20.11 | 502 | 1 | 10 | 2000 | 1 | 0 | HL | 1 | Mon 3 Aug night | Address of the controller |
| S03 | Elm Grove Booster | RADIO | 10.47.20.30 | 502 | 3 | 10 | 2000 | 1 | 0 | LH | 1 | Sun 26 Jul night | Address of the radio (gateway to M12) |
| S05 | Foxtail Booster | RADIO | 10.47.20.51 | 502 | 5 | 10 | 2000 | 1 | 0 | HL | 1 | Thu 30 Jul night | Address of the controller |
| S07 | Well Field | RADIO | 10.47.20.71 | 502 | 7 | 10 | 2000 | 1 | 0 | HL | 1 | Mon 3 Aug night | Address of the controller |
| S08 | City Interconnect Vault | RADIO | 10.47.20.80 | 502 | 8 | 10 | 2000 | 1 | 3 | LH | 1 | Fri 24 Jul day | Address of the radio (gateway to M12) |
| S09 | Cedar Lane PRV Vault | RADIO | 10.47.20.90 | 502 | 9 | 10 | 2000 | 1 | 3 | LH | 1 | Fri 24 Jul day | Address of the radio (gateway to M12) |
| S10 | Route C Pressure Station | RADIO | 10.47.20.100 | 502 | 12 | 10 | 2000 | 1 | 3 | LH | 1 | Fri 24 Jul day | S10 controller is set to address 12 |
| S11 | Highway N In-line Booster | RADIO | 10.47.20.111 | 502 | 11 | 10 | 2000 | 1 | 3 | HL | 1 | Fri 24 Jul day | Address of the controller |
| Parked settings, for a site that is not (or no longer) on the new system |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Name | Use for | Channel | Host | Port | UnitID | PollInterval (s) | Timeout (ms) | Retries | DemoteAfter | WordOrder | OutputEnable |   |   |
| Any | A site before its move, or after it has gone back to the existing system | as above | as above | as above | as above | 300 | 2000 | 0 | 0 | as above | 0 |   |   |
| First connection of a site |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.  Parked settings are in force. OutputEnable is 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.  When the field man reports the controller connected, set PollInterval 10, Retries 1 and DemoteAfter from the table. Leave OutputEnable at 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.  Wait for good readings on all tags. Compare with the printout taken from the existing host. Wrong size or nonsense values point to WordOrder or to an address one too high. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.  Tools &gt; Adopt Device Values. Compare every R/W tag with the printout: set points, commands, PMP\_INHIBIT, FORCE\_FILL. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.  Only when they agree, set OutputEnable = 1. The level relay to this site starts now. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6.  Check that the same values are still in the controller. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: HydroView blocks, pair**

| HydroView 9 read blocks, level relays, server pair, history |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Start addresses are protocol addresses (first register = 0). Reading is function 03, writing is function 16. |   |   |   |   |   |   |
| Read blocks |   |   |   |   |   |   |
| Device | Block name | Start (enter) | Length (enter) | Registers covered | Channel |   |
| S02 | S02\_A | 0 | 39 | 40001 to 40039 | RADIO |   |
| S04 | S04\_A | 0 | 22 | 40001 to 40022 | RADIO |   |
| S06 | S06\_A | 0 | 24 | 40001 to 40024 | RADIO |   |
| S01 | S01\_A | 0 | 100 | 40001 to 40100 | PLANT |   |
| S01 | S01\_B | 100 | 48 | 40101 to 40148 | PLANT |   |
| S03 | S03\_A | 0 | 40 | 40001 to 40040 | RADIO |   |
| S05 | S05\_A | 0 | 50 | 40001 to 40050 | RADIO |   |
| S07 | S07\_A | 0 | 76 | 40001 to 40076 | RADIO |   |
| S08 | S08\_A | 0 | 26 | 40001 to 40026 | RADIO |   |
| S09 | S09\_A | 0 | 15 | 40001 to 40015 | RADIO |   |
| S10 | S10\_A | 0 | 13 | 40001 to 40013 | RADIO |   |
| S11 | S11\_A | 0 | 41 | 40001 to 40041 | RADIO |   |
| S01\_B (40101 to 40148) holds the clearwell level, the level from the host, pump call and all set points, so these carry one time stamp. |   |   |   |   |   |   |
| Level relays |   |   |   |   |   |   |
| Source device | Source tag | Source address (enter) | Receiving device | Receiving tag | Receiving address (enter) | Controls |
| S02 | S02\_TANK\_LVL | 2 | S01 | S01\_HOST\_LVL\_IN | 132 | High service pumps |
| S04 | S04\_TANK\_LVL | 2 | S03 | S03\_HOST\_LVL\_IN | 27 | Elm Grove booster pumps |
| S06 | S06\_TANK\_LVL | 2 | S05 | S05\_HOST\_LVL\_IN | 37 | Foxtail booster pumps |
| S01 | S01\_CLW\_LVL | 124 | S07 | S07\_HOST\_LVL\_IN | 62 | Well pumps |
| Server pair |   |   |   |   |   |   |
| Setting | Value | Default | Remark |   |   |   |
| HeartbeatInterval (s) | 2 | 10 | Lowest value the maker advises |   |   |   |
| MissedBeats | 3 | 3 | Maker advises at least 3 |   |   |   |
| AutoReturn | 0 | 0 | After a takeover the second server stays active |   |   |   |
| SyncPort | 5413 | 5413 | Between HV-A and HV-B on VLAN 10 |   |   |   |
| License key | HV-A |   | Installed first. One license covers both |   |   |   |
| History |   |   |   |   |   |   |
| Setting | Value |   |   |   |   |   |
| Tools &gt; Import Archive, source | Copy of D:\\HV4\\ARCH from the existing host (6,140 MB on 19 May) |   |   |   |   |   |
| Time zone chosen at import | US Central, with daylight saving (archive is in local time) |   |   |   |   |   |
| Time to allow | 155 min at 40 MB per minute, plus the copying |   |   |   |   |   |
| Second import | Files written since the first copy, after the Ridge changeover on 4 August |   |   |   |   |   |
| Must reach back to | 1 January 2021 |   |   |   |   |   |

**Sheet: HydroView tags**

| HydroView 9 tags |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Enter the protocol address. Tag names are those of the District point list. UINT32 and REAL32 use two registers in the word order of the device. |   |   |   |   |   |   |   |   |   |   |
| Device | Tag | Description | Register in controller list | Protocol address (enter) | Type | Registers used | Access | Units | Block | WordOrder |
| S01 | S01\_STAT\_WD | Status word 1 (power, HOA, doors) | 40001 | 0 | UINT16 | 1 | R | bits | S01\_A | HL |
| S01 | S01\_STAT\_WD2 | Status word 2 (valves) | 40002 | 1 | UINT16 | 1 | R | bits | S01\_A | HL |
| S01 | S01\_ALM\_WD | Alarm word 1 | 40003 | 2 | UINT16 | 1 | R | bits | S01\_A | HL |
| S01 | S01\_ALM\_WD2 | Alarm word 2 | 40004 | 3 | UINT16 | 1 | R | bits | S01\_A | HL |
| S01 | S01\_HSP1\_AMPS | High service pump 1 motor current | 40005 | 4 | REAL32 | 2 | R | A | S01\_A | HL |
| S01 | S01\_HSP1\_SPD\_FB | High service pump 1 speed feedback | 40007 | 6 | REAL32 | 2 | R | % | S01\_A | HL |
| S01 | S01\_HSP1\_BRG\_T\_DE | High service pump 1 bearing temp, drive end | 40009 | 8 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_HSP1\_BRG\_T\_NDE | High service pump 1 bearing temp, non-drive end | 40011 | 10 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_HSP1\_WDG\_T | High service pump 1 winding temp | 40013 | 12 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_HSP1\_VIB | High service pump 1 vibration | 40015 | 14 | REAL32 | 2 | R | in/s | S01\_A | HL |
| S01 | S01\_HSP1\_DISCH\_P | High service pump 1 discharge pressure | 40017 | 16 | REAL32 | 2 | R | psi | S01\_A | HL |
| S01 | S01\_HSP1\_KW | High service pump 1 power | 40019 | 18 | REAL32 | 2 | R | kW | S01\_A | HL |
| S01 | S01\_HSP2\_AMPS | High service pump 2 motor current | 40021 | 20 | REAL32 | 2 | R | A | S01\_A | HL |
| S01 | S01\_HSP2\_SPD\_FB | High service pump 2 speed feedback | 40023 | 22 | REAL32 | 2 | R | % | S01\_A | HL |
| S01 | S01\_HSP2\_BRG\_T\_DE | High service pump 2 bearing temp, drive end | 40025 | 24 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_HSP2\_BRG\_T\_NDE | High service pump 2 bearing temp, non-drive end | 40027 | 26 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_HSP2\_WDG\_T | High service pump 2 winding temp | 40029 | 28 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_HSP2\_VIB | High service pump 2 vibration | 40031 | 30 | REAL32 | 2 | R | in/s | S01\_A | HL |
| S01 | S01\_HSP2\_DISCH\_P | High service pump 2 discharge pressure | 40033 | 32 | REAL32 | 2 | R | psi | S01\_A | HL |
| S01 | S01\_HSP2\_KW | High service pump 2 power | 40035 | 34 | REAL32 | 2 | R | kW | S01\_A | HL |
| S01 | S01\_HSP3\_AMPS | High service pump 3 motor current | 40037 | 36 | REAL32 | 2 | R | A | S01\_A | HL |
| S01 | S01\_HSP3\_SPD\_FB | High service pump 3 speed feedback | 40039 | 38 | REAL32 | 2 | R | % | S01\_A | HL |
| S01 | S01\_HSP3\_BRG\_T\_DE | High service pump 3 bearing temp, drive end | 40041 | 40 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_HSP3\_BRG\_T\_NDE | High service pump 3 bearing temp, non-drive end | 40043 | 42 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_HSP3\_WDG\_T | High service pump 3 winding temp | 40045 | 44 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_HSP3\_VIB | High service pump 3 vibration | 40047 | 46 | REAL32 | 2 | R | in/s | S01\_A | HL |
| S01 | S01\_HSP3\_DISCH\_P | High service pump 3 discharge pressure | 40049 | 48 | REAL32 | 2 | R | psi | S01\_A | HL |
| S01 | S01\_HSP3\_KW | High service pump 3 power | 40051 | 50 | REAL32 | 2 | R | kW | S01\_A | HL |
| S01 | S01\_FLT1\_EFF\_FLOW | Filter 1 effluent flow | 40053 | 52 | REAL32 | 2 | R | gpm | S01\_A | HL |
| S01 | S01\_FLT1\_EFF\_TURB | Filter 1 effluent turbidity | 40055 | 54 | REAL32 | 2 | R | NTU | S01\_A | HL |
| S01 | S01\_FLT1\_HEADLOSS | Filter 1 head loss | 40057 | 56 | REAL32 | 2 | R | ft | S01\_A | HL |
| S01 | S01\_FLT1\_LVL | Filter 1 level | 40059 | 58 | REAL32 | 2 | R | ft | S01\_A | HL |
| S01 | S01\_FLT1\_RUN\_HRS | Filter 1 run time since backwash | 40061 | 60 | REAL32 | 2 | R | h | S01\_A | HL |
| S01 | S01\_FLT2\_EFF\_FLOW | Filter 2 effluent flow | 40063 | 62 | REAL32 | 2 | R | gpm | S01\_A | HL |
| S01 | S01\_FLT2\_EFF\_TURB | Filter 2 effluent turbidity | 40065 | 64 | REAL32 | 2 | R | NTU | S01\_A | HL |
| S01 | S01\_FLT2\_HEADLOSS | Filter 2 head loss | 40067 | 66 | REAL32 | 2 | R | ft | S01\_A | HL |
| S01 | S01\_FLT2\_LVL | Filter 2 level | 40069 | 68 | REAL32 | 2 | R | ft | S01\_A | HL |
| S01 | S01\_FLT2\_RUN\_HRS | Filter 2 run time since backwash | 40071 | 70 | REAL32 | 2 | R | h | S01\_A | HL |
| S01 | S01\_FLT3\_EFF\_FLOW | Filter 3 effluent flow | 40073 | 72 | REAL32 | 2 | R | gpm | S01\_A | HL |
| S01 | S01\_FLT3\_EFF\_TURB | Filter 3 effluent turbidity | 40075 | 74 | REAL32 | 2 | R | NTU | S01\_A | HL |
| S01 | S01\_FLT3\_HEADLOSS | Filter 3 head loss | 40077 | 76 | REAL32 | 2 | R | ft | S01\_A | HL |
| S01 | S01\_FLT3\_LVL | Filter 3 level | 40079 | 78 | REAL32 | 2 | R | ft | S01\_A | HL |
| S01 | S01\_FLT3\_RUN\_HRS | Filter 3 run time since backwash | 40081 | 80 | REAL32 | 2 | R | h | S01\_A | HL |
| S01 | S01\_CFE\_TURB | Combined filter effluent turbidity | 40083 | 82 | REAL32 | 2 | R | NTU | S01\_A | HL |
| S01 | S01\_CL2\_FREE | Finished water free chlorine | 40085 | 84 | REAL32 | 2 | R | mg/L | S01\_A | HL |
| S01 | S01\_CL2\_TOT | Finished water total chlorine | 40087 | 86 | REAL32 | 2 | R | mg/L | S01\_A | HL |
| S01 | S01\_PH\_FIN | Finished water pH | 40089 | 88 | REAL32 | 2 | R | SU | S01\_A | HL |
| S01 | S01\_TEMP\_FIN | Finished water temperature | 40091 | 90 | REAL32 | 2 | R | degF | S01\_A | HL |
| S01 | S01\_FL\_FIN | Finished water fluoride | 40093 | 92 | REAL32 | 2 | R | mg/L | S01\_A | HL |
| S01 | S01\_HYPO\_FLOW | Hypochlorite feed rate | 40095 | 94 | REAL32 | 2 | R | gph | S01\_A | HL |
| S01 | S01\_HYPO\_TK | Hypochlorite day tank level | 40097 | 96 | REAL32 | 2 | R | in | S01\_A | HL |
| S01 | S01\_PHOS\_FLOW | Phosphate feed rate | 40099 | 98 | REAL32 | 2 | R | gph | S01\_A | HL |
| S01 | S01\_PHOS\_TK | Phosphate day tank level | 40101 | 100 | REAL32 | 2 | R | in | S01\_B | HL |
| S01 | S01\_LIME\_FEED | Lime feed rate | 40103 | 102 | REAL32 | 2 | R | lb/h | S01\_B | HL |
| S01 | S01\_CO2\_FEED | Carbon dioxide feed rate | 40105 | 104 | REAL32 | 2 | R | lb/h | S01\_B | HL |
| S01 | S01\_RAW\_FLOW | Raw water flow to plant | 40107 | 106 | REAL32 | 2 | R | gpm | S01\_B | HL |
| S01 | S01\_RAW\_PH | Raw water pH | 40109 | 108 | REAL32 | 2 | R | SU | S01\_B | HL |

… (235 more rows in the original file)

**Sheet: Controllers**

| Controller communication settings |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Only the communication settings change. Program, constants and set points are not touched. A change of CommMode or address in a C30 takes effect after a power cycle; outputs drop for about 8 s. |   |   |   |   |   |   |   |
| Site | Name | Type | Existing setting | New setting | Work at the move | Work to return | When the host stops writing (as read May 2026) |
| S01 | WTP High Service | C30 | ENET, 192.168.1.20, 255.255.255.0, on old plant switch | ENET, 10.47.20.11, 255.255.255.0, gateway 10.47.20.1 | Change address, move cable to SW1 port 6, power cycle | ENET 192.168.1.20, cable to old plant switch, power cycle | 120 s. Pump call holds 30 min, then pumps off |
| S02 | Ridge Tower | C30 | SERIAL, 9600-N-8-1, address 2. RELAY = ON, table 3 4 5 6 9 11 | ENET, 10.47.20.21, 255.255.255.0, gateway 10.47.20.1 | Change CommMode, plug Ethernet cable to new radio, power cycle. CB-3 only; never CB-7. Leave the RS-232 cable in place | CommMode = SERIAL, power cycle | No pumps, no watchdog |
| S03 | Elm Grove Booster | M12 | RS-232, 9600-N-8-1, address 3 | RS-232, 9600-N-8-1, address 3 (no change) | Move the RS-232 plug from the old radio to the new radio | Move the RS-232 plug back to the old radio | 120 s. Pump call HOLDS with no time limit |
| S04 | Elm Grove Standpipe | M12 | RS-232, 9600-N-8-1, address 4 | RS-232, 9600-N-8-1, address 4 (no change) | Move the RS-232 plug from the old radio to the new radio | Move the RS-232 plug back to the old radio | No pumps, no watchdog |
| S05 | Foxtail Booster | C30 | SERIAL, 9600-N-8-1, address 5 | ENET, 10.47.20.51, 255.255.255.0, gateway 10.47.20.1 | Change CommMode, plug Ethernet cable to new radio, power cycle. Leave the RS-232 cable in place | CommMode = SERIAL, power cycle | 90 s. Pumps off; start again when a level arrives |
| S06 | Foxtail Tower | C30 | SERIAL, 9600-N-8-1, address 6 | ENET, 10.47.20.61, 255.255.255.0, gateway 10.47.20.1 | Change CommMode, plug Ethernet cable to new radio, power cycle. Leave the RS-232 cable in place | CommMode = SERIAL, power cycle | No pumps, no watchdog |
| S07 | Well Field | C30 | SERIAL, 9600-N-8-1, address 7 | ENET, 10.47.20.71, 255.255.255.0, gateway 10.47.20.1 | Change CommMode, plug Ethernet cable to new radio, power cycle. Leave the RS-232 cable in place | CommMode = SERIAL, power cycle | 300 s. Wells off |
| S08 | City Interconnect Vault | M12 | RS-232, 9600-N-8-1, address 8 | RS-232, 9600-N-8-1, address 8 (no change) | Move the RS-232 plug from the old radio to the new radio | Move the RS-232 plug back to the old radio | Valve stays where it is |
| S09 | Cedar Lane PRV Vault | M12 | RS-232, 9600-N-8-1, address 9 | RS-232, 9600-N-8-1, address 9 (no change) | Move the RS-232 plug from the old radio to the new radio | Move the RS-232 plug back to the old radio | None |
| S10 | Route C Pressure Station | M12 | RS-232, 9600-N-8-1, address 12 | RS-232, 9600-N-8-1, address 12 (no change) | Move the RS-232 plug from the old radio to the new radio | Move the RS-232 plug back to the old radio | None |
| S11 | Highway N In-line Booster | C30 | SERIAL, 9600-N-8-1, address 11 | ENET, 10.47.20.111, 255.255.255.0, gateway 10.47.20.1 | Change CommMode, plug Ethernet cable to new radio, power cycle. Leave the RS-232 cable in place | CommMode = SERIAL, power cycle | None. Pressure loop is local |
| Pump set points to find in the controllers (compare; do not change) |   |   |   |   |   |   |   |
| Site | Level used | Set points |   |   |   |   |   |
| S01 | Tower | Lead ON 25.0, lag ON 23.0, OFF 30.0 ft; clearwell lockout 4.0 ft |   |   |   |   |   |
| S03 | Standpipe | Lead ON 50.0, lag ON 48.0, OFF 57.0 ft |   |   |   |   |   |
| S05 | Tower | Lead ON 19.0, lag ON 17.5, OFF 23.5 ft |   |   |   |   |   |
| S07 | Clearwell | ON 8.0, OFF 10.5 ft |   |   |   |   |   |
| S11 | Discharge | 62 psi |   |   |   |   |   |

**Sheet: Existing host**

| Existing host FR-SCADA1 (HydroView 4.7), Comms screen |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A site is set to Enable = 0 before it is unplugged. If it is left enabled, the host waits for it on every cycle. With three sites silent on 21 and 22 June the cycle grew from 44 s to 95 s, and the Foxtail pumps (90 s watchdog) dropped out again and again. |   |   |   |   |   |   |   |
| Site | Name | Until 24 July | From 24 July | From 26 July night | From 30 July night | From 3 August night | Path on the existing system |
| S01 | WTP High Service | 1 | 1 | 1 | 1 | 0 | Plant cable, 192.168.1.20 |
| S02 | Ridge Tower | 1 | 1 | 1 | 1 | 0 | Direct |
| S03 | Elm Grove Booster | 1 | 1 | 0 | 0 | 0 | Through Ridge Tower S02 |
| S04 | Elm Grove Standpipe | 1 | 1 | 0 | 0 | 0 | Through Ridge Tower S02 |
| S05 | Foxtail Booster | 1 | 1 | 1 | 0 | 0 | Through Ridge Tower S02 |
| S06 | Foxtail Tower | 1 | 1 | 1 | 0 | 0 | Through Ridge Tower S02 |
| S07 | Well Field | 1 | 1 | 1 | 1 | 0 | Direct |
| S08 | City Interconnect Vault | 1 | 0 | 0 | 0 | 0 | Direct |
| S09 | Cedar Lane PRV Vault | 1 | 0 | 0 | 0 | 0 | Through Ridge Tower S02 |
| S10 | Route C Pressure Station | 1 | 0 | 0 | 0 | 0 | Direct |
| S11 | Highway N In-line Booster | 1 | 0 | 0 | 0 | 0 | Through Ridge Tower S02 |
| 1 = the existing host polls the site. 0 = it does not. |   |   |   |   |   |   |   |
| The existing host stays powered, with its radio, for 30 days after Final Completion. |   |   |   |   |   |   |   |
| After 3 August S02 no longer passes messages on. S03, S04, S05, S06, S09 and S11 can then go back to the existing system only after S01, S02 and S07 have gone back. |   |   |   |   |   |   |   |

**Sheet: Point check**

| Point check sheets |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One minute per point. Field man reads the controller, Mr. Ivanova reads the HydroView screen. R/W points are compared only; nothing is written for the check. |   |   |   |   |   |   |   |   |
| S01 WTP High Service: 80 points, Mon 3 Aug night |   |   |   |   |   |   |   |   |
| Date and start time: |   | Checked at controller by: |   |   | Checked at host by: |   |   |   |
| Tag | Description | Register | Units | Access | Controller value | Host value | Agree | Initials |
| S01\_STAT\_WD | Status word 1 (power, HOA, doors) | 40001 | bits | R |   |   |   |   |
| S01\_STAT\_WD2 | Status word 2 (valves) | 40002 | bits | R |   |   |   |   |
| S01\_ALM\_WD | Alarm word 1 | 40003 | bits | R |   |   |   |   |
| S01\_ALM\_WD2 | Alarm word 2 | 40004 | bits | R |   |   |   |   |
| S01\_HSP1\_AMPS | High service pump 1 motor current | 40005 | A | R |   |   |   |   |
| S01\_HSP1\_SPD\_FB | High service pump 1 speed feedback | 40007 | % | R |   |   |   |   |
| S01\_HSP1\_BRG\_T\_DE | High service pump 1 bearing temp, drive end | 40009 | degF | R |   |   |   |   |
| S01\_HSP1\_BRG\_T\_NDE | High service pump 1 bearing temp, non-drive end | 40011 | degF | R |   |   |   |   |
| S01\_HSP1\_WDG\_T | High service pump 1 winding temp | 40013 | degF | R |   |   |   |   |
| S01\_HSP1\_VIB | High service pump 1 vibration | 40015 | in/s | R |   |   |   |   |
| S01\_HSP1\_DISCH\_P | High service pump 1 discharge pressure | 40017 | psi | R |   |   |   |   |
| S01\_HSP1\_KW | High service pump 1 power | 40019 | kW | R |   |   |   |   |
| S01\_HSP2\_AMPS | High service pump 2 motor current | 40021 | A | R |   |   |   |   |
| S01\_HSP2\_SPD\_FB | High service pump 2 speed feedback | 40023 | % | R |   |   |   |   |
| S01\_HSP2\_BRG\_T\_DE | High service pump 2 bearing temp, drive end | 40025 | degF | R |   |   |   |   |
| S01\_HSP2\_BRG\_T\_NDE | High service pump 2 bearing temp, non-drive end | 40027 | degF | R |   |   |   |   |
| S01\_HSP2\_WDG\_T | High service pump 2 winding temp | 40029 | degF | R |   |   |   |   |
| S01\_HSP2\_VIB | High service pump 2 vibration | 40031 | in/s | R |   |   |   |   |
| S01\_HSP2\_DISCH\_P | High service pump 2 discharge pressure | 40033 | psi | R |   |   |   |   |
| S01\_HSP2\_KW | High service pump 2 power | 40035 | kW | R |   |   |   |   |
| S01\_HSP3\_AMPS | High service pump 3 motor current | 40037 | A | R |   |   |   |   |
| S01\_HSP3\_SPD\_FB | High service pump 3 speed feedback | 40039 | % | R |   |   |   |   |
| S01\_HSP3\_BRG\_T\_DE | High service pump 3 bearing temp, drive end | 40041 | degF | R |   |   |   |   |
| S01\_HSP3\_BRG\_T\_NDE | High service pump 3 bearing temp, non-drive end | 40043 | degF | R |   |   |   |   |
| S01\_HSP3\_WDG\_T | High service pump 3 winding temp | 40045 | degF | R |   |   |   |   |
| S01\_HSP3\_VIB | High service pump 3 vibration | 40047 | in/s | R |   |   |   |   |
| S01\_HSP3\_DISCH\_P | High service pump 3 discharge pressure | 40049 | psi | R |   |   |   |   |
| S01\_HSP3\_KW | High service pump 3 power | 40051 | kW | R |   |   |   |   |
| S01\_FLT1\_EFF\_FLOW | Filter 1 effluent flow | 40053 | gpm | R |   |   |   |   |
| S01\_FLT1\_EFF\_TURB | Filter 1 effluent turbidity | 40055 | NTU | R |   |   |   |   |
| S01\_FLT1\_HEADLOSS | Filter 1 head loss | 40057 | ft | R |   |   |   |   |
| S01\_FLT1\_LVL | Filter 1 level | 40059 | ft | R |   |   |   |   |
| S01\_FLT1\_RUN\_HRS | Filter 1 run time since backwash | 40061 | h | R |   |   |   |   |
| S01\_FLT2\_EFF\_FLOW | Filter 2 effluent flow | 40063 | gpm | R |   |   |   |   |
| S01\_FLT2\_EFF\_TURB | Filter 2 effluent turbidity | 40065 | NTU | R |   |   |   |   |
| S01\_FLT2\_HEADLOSS | Filter 2 head loss | 40067 | ft | R |   |   |   |   |
| S01\_FLT2\_LVL | Filter 2 level | 40069 | ft | R |   |   |   |   |
| S01\_FLT2\_RUN\_HRS | Filter 2 run time since backwash | 40071 | h | R |   |   |   |   |
| S01\_FLT3\_EFF\_FLOW | Filter 3 effluent flow | 40073 | gpm | R |   |   |   |   |
| S01\_FLT3\_EFF\_TURB | Filter 3 effluent turbidity | 40075 | NTU | R |   |   |   |   |
| S01\_FLT3\_HEADLOSS | Filter 3 head loss | 40077 | ft | R |   |   |   |   |
| S01\_FLT3\_LVL | Filter 3 level | 40079 | ft | R |   |   |   |   |
| S01\_FLT3\_RUN\_HRS | Filter 3 run time since backwash | 40081 | h | R |   |   |   |   |
| S01\_CFE\_TURB | Combined filter effluent turbidity | 40083 | NTU | R |   |   |   |   |
| S01\_CL2\_FREE | Finished water free chlorine | 40085 | mg/L | R |   |   |   |   |
| S01\_CL2\_TOT | Finished water total chlorine | 40087 | mg/L | R |   |   |   |   |
| S01\_PH\_FIN | Finished water pH | 40089 | SU | R |   |   |   |   |
| S01\_TEMP\_FIN | Finished water temperature | 40091 | degF | R |   |   |   |   |
| S01\_FL\_FIN | Finished water fluoride | 40093 | mg/L | R |   |   |   |   |
| S01\_HYPO\_FLOW | Hypochlorite feed rate | 40095 | gph | R |   |   |   |   |
| S01\_HYPO\_TK | Hypochlorite day tank level | 40097 | in | R |   |   |   |   |
| S01\_PHOS\_FLOW | Phosphate feed rate | 40099 | gph | R |   |   |   |   |
| S01\_PHOS\_TK | Phosphate day tank level | 40101 | in | R |   |   |   |   |
| S01\_LIME\_FEED | Lime feed rate | 40103 | lb/h | R |   |   |   |   |
| S01\_CO2\_FEED | Carbon dioxide feed rate | 40105 | lb/h | R |   |   |   |   |

… (286 more rows in the original file)

**Sheet: Panel cards**

| Panel cards, to be laminated and left in each panel |   |   |   |
|---|---|---|---|
| Cut along the frames. Write in the levels read on the changeover day before laminating. |   |   |   |
| S01 WTP High Service |   | S02 Ridge Tower |   |
| Radio | R01, Remote | Radio | R02, Access Point |
| Radio address | 10.47.20.10 | Radio address | 10.47.20.20 |
| Controller | C30, 10.47.20.11, Unit ID 1 | Controller | C30, 10.47.20.21, Unit ID 2 |
| Mask, gateway | 255.255.255.0, 10.47.20.1 | Mask, gateway | 255.255.255.0, 10.47.20.1 |
| Network, data rate | FRW-TLM, 250 kbps | Network, data rate | FRW-TLM, 250 kbps |
| Output power, antenna | 25 dBm, YA-910. Do not raise | Output power, antenna | 28 dBm, OM-908. Do not raise |
| Links to | R02 | Links to | all sites |
| Expected RSSI | -65.8 dBm here, -68.8 dBm at R02 | Expected RSSI | see other cards |
| RSSI on (date) | here            at parent | RSSI on (date) | here            at parent |
| To return to old radio | Ask plant first. See procedure, Ridge group | To return to old radio | Ask plant first. See procedure, Ridge group |
| S03 Elm Grove Booster |   | S04 Elm Grove Standpipe |   |
| Radio | R03, Remote | Radio | R04, Repeater |
| Radio address | 10.47.20.30 | Radio address | 10.47.20.40 |
| Controller | M12, on RS-232 of the radio, Unit ID 3 | Controller | M12, on RS-232 of the radio, Unit ID 4 |
| Mask, gateway | 255.255.255.0, 10.47.20.1 | Mask, gateway | 255.255.255.0, 10.47.20.1 |
| Network, data rate | FRW-TLM, 250 kbps | Network, data rate | FRW-TLM, 250 kbps |
| Output power, antenna | 28 dBm, YA-906. Do not raise | Output power, antenna | 29 dBm, OM-906. Do not raise |
| Links to | R02 | Links to | R02 |
| Expected RSSI | -72.2 dBm here, -72.2 dBm at R02 | Expected RSSI | -73.6 dBm here, -72.6 dBm at R02 |
| RSSI on (date) | here            at parent | RSSI on (date) | here            at parent |
| To return to old radio | Ask plant first. RS-232 plug to old radio | To return to old radio | Ask plant first. RS-232 plug to old radio |
| S05 Foxtail Booster |   | S06 Foxtail Tower |   |
| Radio | R05, Remote | Radio | R06, Remote |
| Radio address | 10.47.20.50 | Radio address | 10.47.20.60 |
| Controller | C30, 10.47.20.51, Unit ID 5 | Controller | C30, 10.47.20.61, Unit ID 6 |
| Mask, gateway | 255.255.255.0, 10.47.20.1 | Mask, gateway | 255.255.255.0, 10.47.20.1 |
| Network, data rate | FRW-TLM, 250 kbps | Network, data rate | FRW-TLM, 250 kbps |
| Output power, antenna | 25 dBm, YA-910. Do not raise | Output power, antenna | 25 dBm, YA-910. Do not raise |
| Links to | R02 | Links to | R04 |
| Expected RSSI | -78.1 dBm here, -81.1 dBm at R02 | Expected RSSI | -73.5 dBm here, -77.5 dBm at R04 |
| RSSI on (date) | here            at parent | RSSI on (date) | here            at parent |
| To return to old radio | Ask plant first. CommMode = SERIAL, power cycle | To return to old radio | Ask plant first. CommMode = SERIAL, power cycle |
| S07 Well Field |   | S08 City Interconnect Vault |   |
| Radio | R07, Remote | Radio | R08, Remote |
| Radio address | 10.47.20.70 | Radio address | 10.47.20.80 |
| Controller | C30, 10.47.20.71, Unit ID 7 | Controller | M12, on RS-232 of the radio, Unit ID 8 |
| Mask, gateway | 255.255.255.0, 10.47.20.1 | Mask, gateway | 255.255.255.0, 10.47.20.1 |
| Network, data rate | FRW-TLM, 250 kbps | Network, data rate | FRW-TLM, 250 kbps |
| Output power, antenna | 28 dBm, YA-906. Do not raise | Output power, antenna | 28 dBm, YA-906. Do not raise |
| Links to | R02 | Links to | R02 |
| Expected RSSI | -67.4 dBm here, -67.4 dBm at R02 | Expected RSSI | -71.0 dBm here, -71.0 dBm at R02 |
| RSSI on (date) | here            at parent | RSSI on (date) | here            at parent |
| To return to old radio | Ask plant first. See procedure, Ridge group | To return to old radio | Ask plant first. RS-232 plug to old radio |
| S09 Cedar Lane PRV Vault |   | S10 Route C Pressure Station |   |
| Radio | R09, Remote | Radio | R10, Remote |
| Radio address | 10.47.20.90 | Radio address | 10.47.20.100 |
| Controller | M12, on RS-232 of the radio, Unit ID 9 | Controller | M12, on RS-232 of the radio, Unit ID 12 |
| Mask, gateway | 255.255.255.0, 10.47.20.1 | Mask, gateway | 255.255.255.0, 10.47.20.1 |
| Network, data rate | FRW-TLM, 250 kbps | Network, data rate | FRW-TLM, 250 kbps |
| Output power, antenna | 24 dBm, YA-910. Do not raise | Output power, antenna | 28 dBm, YA-906. Do not raise |
| Links to | R02 | Links to | R02 |
| Expected RSSI | -75.1 dBm here, -79.1 dBm at R02 | Expected RSSI | -68.7 dBm here, -68.7 dBm at R02 |
| RSSI on (date) | here            at parent | RSSI on (date) | here            at parent |
| To return to old radio | Ask plant first. RS-232 plug to old radio | To return to old radio | Ask plant first. RS-232 plug to old radio |
| S11 Highway N In-line Booster |   |   |   |
| Radio | R11, Remote |   |   |
| Radio address | 10.47.20.110 |   |   |

… (8 more rows in the original file)

## 26-014\_Design\_Specification\_and\_Cutover\_Procedure.docx

[Open the file](output/26-014_Design_Specification_and_Cutover_Procedure.docx) · Word document, 593 KB

**Line Creek Telemetry, LLC**

2216 Guinotte Avenue, Kansas City, MO 64120

**Design Specification and Installation and Cutover Procedure**

Telemetry and SCADA host replacement

Fishing River Consolidated Public Water Supply District  
Contract FR-2026-02, section 1.6, items A and B  
Project 26-014

**13 July 2026. Issued for District approval.**

|                                           | **Name**                                 | **Signature** | **Date** |
|-------------------------------------------|------------------------------------------|---------------|----------|
| **Prepared by**                           |                                          |               |          |
| **Submitted for the Contractor**          | Carol Armstrong, Principal               |               |          |
| **Approved for the District, operations** | Carl McDonald, Operations Superintendent |               |          |

#### Summary for the District

The old SCADA computer and its UHF radio are replaced by two servers and a new radio network. The controllers, pump set points and tag names stay the same. The eleven sites move in four steps, and the old system stays ready behind each one:

| **When**                     | **Sites**            | **What you will notice**                                                                                                     |
|------------------------------|----------------------|------------------------------------------------------------------------------------------------------------------------------|
| **Fri 24 July, 8:00 a.m.**   | S08, S10, S11, S09   | S11 pumps drop once for about 8 seconds                                                                                      |
| **Sun 26 July, 10:00 p.m.**  | Elm Grove: S03, S04  | Elm Grove pumps off for about 75 minutes. Foxtail pumps held off for the same time                                           |
| **Thu 30 July, 10:00 p.m.**  | Foxtail: S05, S06    | Foxtail pumps off for about 85 minutes                                                                                       |
| **Mon 3 August, 10:00 p.m.** | Ridge: S01, S02, S07 | All pumps off for about 85 minutes. Wells and filters off for about 95 minutes, then wells run by hand until about 1:00 a.m. |

Tanks are filled beforehand. By calculation, with the highest demand of 15 June to 5 July, no tank goes below your limits, even if we have to go back. If a tank falls to a set level or the clock reaches a set time, we return to the old system without further discussion. Each night is followed by 72 hours of observation. The last ends on Friday 7 August at 5:00 a.m., twelve hours before Final Completion is due. There is no spare night.

Ridge Tower comes last because the old system reaches six other sites through it. Once its controller is switched over, those sites can no longer be read by the old computer.

**What we ask of the District**

| **No.** | **Action or decision**                                                                                                                                                    | **By whom**  | **By when**                          |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|--------------------------------------|
| **1**   | Approve this document, with the configuration schedules. The first site is changed over on 24 July                                                                        | Mr. McDonald | Wed 22 July                          |
| **2**   | File the renewal of radio license WQTX418 with the FCC. It ends on 22 August; the old system must stay usable until 6 September                                           | Ms. Wright   | Fri 31 July. FCC limit: 22 August    |
| **3**   | Provide a supply for the new radio at each panel and access to all sites. Give us the address for the firewall and of the time source at the District office              | Mr. McDonald | Wed 15 July (addresses: Tue 14 July) |
| **4**   | Confirm the three nights: Ms. Lee on duty, an operator from 7:00 p.m., you reachable by telephone. No flushing on 26 and 30 July and 3 August                             | Mr. McDonald | Wed 22 July                          |
| **5**   | Decide: if a night ends with a return to the old system, must 72 hours pass before the next attempt? If yes, completion moves to 13 August; if no, to 8 or 10 August (B2) | Mr. McDonald | Wed 22 July                          |
| **6**   | Agree that the pumps of the next zones are held off while a zone is moved (S05 on 26 July; S03 and S05 on 3 August)                                                       | Mr. McDonald | With the approval                    |

**Two facts about the pumps that differ from the 2014 O&M manual.** If telemetry is lost, the Elm Grove pumps do not stop: a running pump goes on until someone stops it, and the standpipe can overflow. The high service pumps run on for 30 minutes. Please tell the operators. We hold the pumps off before we unplug anything, so this does not arise during the changeover.

**Contents**

**Summary for the District 2**

**Part A. Design Specification 4**

> A1. Scope and words used 4
>
> A2. How the system works 4
>
> A3. Equipment 5
>
> A4. Network 5
>
> A5. Radio network 6
>
> A6. Controllers 7
>
> A7. HydroView settings 8
>
> A8. Calculations: polling and takeover 9
>
> A9. Storage and demand 9
>
> A10. What the District should know about the system 10
>
> A11. Departures from the design notes of 26 June 2026 10
>
> A12. Where each contract requirement is met 11

**Part B. Installation and Cutover Procedure 12**

> B1. Rules for all work 12
>
> B2. Calendar and time limits 12
>
> B3. Installation, 14 to 23 July 13
>
> B4. Period 6. Friday 24 July, 8:00 a.m. Day sites S08, S10, S11, S09 17
>
> B5. Period 7. Sunday 26 July, 10:00 p.m. Elm Grove: S03 and S04 19
>
> B6. Period 9. Thursday 30 July, 10:00 p.m. Foxtail: S05 and S06 22
>
> B7. Period 11. Monday 3 August, 10:00 p.m. Ridge: S01, S02 and S07 25
>
> B8. Return to the existing system 29
>
> B9. The 30 days after Final Completion 31
>
> B10. If something is not as expected 31
>
> B11. Record of hold points 32
>
> B12. Assumptions 32

#### Part A. Design Specification

##### A1. Scope and words used

This part describes the system as it is to be installed, the value of every setting that affects communications, pump control or redundancy, and the calculations behind those values. The configuration schedules (Excel workbook, same date) hold the same values in the form in which they are entered, with all 292 points. If the two ever differ, stop and compare with the reasons given here.

| **Word**                           | **Meaning in this document**                                                                                                                                                          |
|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Existing host**                  | The present SCADA computer, HydroView 4.7, with its UHF radio. It stays powered and ready.                                                                                            |
| **HydroView**                      | The new host software, HydroView 9.2, on two servers, HV-A and HV-B. One is active and does the work. The other is on standby.                                                        |
| **Takeover**                       | The standby server becomes active because the active one has failed.                                                                                                                  |
| **Controller**                     | The existing Kestrel C30 or M12 unit in each panel. It stays, with its program.                                                                                                       |
| **Level relay**                    | The host reads a level at one site and writes it to the controller that runs the pumps at another site.                                                                               |
| **Watchdog**                       | A timer in a pump controller. It is reset each time the host writes the level. If it runs out, the controller acts by itself.                                                         |
| **Access Point, Repeater, Remote** | The three roles of the new radios. All traffic passes the Access Point on Ridge Tower. The Repeater at Elm Grove Standpipe passes on traffic for Foxtail Tower.                       |
| **VLAN**                           | A separate network inside the same switch. Only the firewall connects them.                                                                                                           |
| **PMP_INHIBIT, FORCE_FILL**        | Two commands on the host screen. PMP_INHIBIT = 1 holds the pumps off until it is set to 0. FORCE_FILL = 1 starts the lead pump and clears itself when the tank reaches its OFF level. |

##### A2. How the system works

(picture: Block diagram of servers, switch, firewall, radios and controllers)

Figure 1. The new system

The active server reads every site once in 10 seconds. A request leaves the server, passes the firewall and the switch, and goes by radio from the plant (R01) to Ridge Tower (R02) and on to the site. S01 is in the plant and is read by cable.

The controllers still do not talk to one another. The four level relays below carry on exactly as today, on the new host. The pumps depend on them.

| **Level measured at**   | **Written to** | **Controls**            | **Set points, unchanged**              |
|-------------------------|----------------|-------------------------|----------------------------------------|
| S02 Ridge Tower         | S01            | High service pumps      | Lead ON 25.0, lag ON 23.0, OFF 30.0 ft |
| S04 Elm Grove Standpipe | S03            | Elm Grove booster pumps | Lead ON 50.0, lag ON 48.0, OFF 57.0 ft |
| S06 Foxtail Tower       | S05            | Foxtail booster pumps   | Lead ON 19.0, lag ON 17.5, OFF 23.5 ft |
| S01 clearwell           | S07            | Well pumps              | ON 8.0, OFF 10.5 ft                    |

##### A3. Equipment

| **Tag**        | **Item**                                                                                                                                       | **Qty**             | **Location**                              |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|-------------------------------------------|
| **HV-A, HV-B** | Server, 1U, 2 x 960 GB SSD mirrored, 32 GB RAM, 2 network ports, Windows Server 2022, HydroView 9.2. One license (USB key in HV-A) covers both | 2                   | Host room rack, U18 and U20               |
| **SW1**        | Managed switch, 24 port, 802.1Q                                                                                                                | 1                   | Rack, U24                                 |
| **FW1**        | Firewall, 5 port                                                                                                                               | 1                   | Rack, U26                                 |
| **UPS1**       | Rack UPS, 1500 VA, network card. Feeds both servers, SW1, FW1 and plant radio R01. Ran 41 minutes at the factory test; contract asks for 30    | 1                   | Rack, U1 and U2                           |
| **OP1, OP2**   | Operator PC, HydroView client                                                                                                                  | 2                   | Control room; plant lab                   |
| **R01 to R11** | Plainsman TR-900E radio                                                                                                                        | 11 + 2 spares       | One at each site, same number as the site |
| **Antennas**   | OM-908: S02. OM-906: S04. YA-910: S01, S05, S06, S09, S11. YA-906: S03, S07, S08, S10                                                          | 11 + 1 spare YA-906 | As listed                                 |

##### A4. Network

| **VLAN** | **Use**                           | **Network**    | **Gateway (FW1)** |
|----------|-----------------------------------|----------------|-------------------|
| 10       | Servers                           | 10.47.10.0 /24 | 10.47.10.1        |
| 20       | Telemetry: radios and controllers | 10.47.20.0 /24 | 10.47.20.1        |
| 30       | Operator PCs                      | 10.47.30.0 /24 | 10.47.30.1        |
| 99       | Management of SW1, UPS1, FW1      | 10.47.99.0 /24 | 10.47.99.1        |

| **Device**     | **Address** | **SW1 port** | **Device**                | **Address**             | **SW1 port**                  |
|----------------|-------------|--------------|---------------------------|-------------------------|-------------------------------|
| HV-A           | 10.47.10.11 | 1, VLAN 10   | UPS1                      | 10.47.99.3              | 7, VLAN 99                    |
| HV-B           | 10.47.10.12 | 2, VLAN 10   | Ports 8 to 22             | not used                | shut down                     |
| OP1            | 10.47.30.21 | 3, VLAN 30   | Service laptop            | VLAN 99                 | 23, shut down when not in use |
| OP2            | 10.47.30.22 | 4, VLAN 30   | FW1 port 1                | .1 on each VLAN         | 24, tagged 10, 20, 30, 99     |
| R01            | 10.47.20.10 | 5, VLAN 20   | SW1                       | 10.47.99.2              | \-                            |
| S01 controller | 10.47.20.11 | 6, VLAN 20   | Direct cable HV-A to HV-B | 172.31.255.1 and .2 /30 | second server ports           |

| **Site** | **Radio**   | **Controller**    | **Site** | **Radio**    | **Controller**    |
|----------|-------------|-------------------|----------|--------------|-------------------|
| S01      | 10.47.20.10 | 10.47.20.11       | S07      | 10.47.20.70  | 10.47.20.71       |
| S02      | 10.47.20.20 | 10.47.20.21       | S08      | 10.47.20.80  | through the radio |
| S03      | 10.47.20.30 | through the radio | S09      | 10.47.20.90  | through the radio |
| S04      | 10.47.20.40 | through the radio | S10      | 10.47.20.100 | through the radio |
| S05      | 10.47.20.50 | 10.47.20.51       | S11      | 10.47.20.110 | 10.47.20.111      |
| S06      | 10.47.20.60 | 10.47.20.61       |          |              |                   |

Rule: the radio at site n is 10.47.20.(10 x n) and an Ethernet controller is the next number. The M12 controllers have no Ethernet port; HydroView calls the radio address and the radio passes the request to the serial port. All addresses are fixed and DHCP is off. **Every radio and controller has gateway 10.47.20.1**, because the servers are on another VLAN and replies must pass the firewall.

Firewall rules, in order. Everything not listed is denied and logged.

| **From**                         | **To**                      | **Service**                                                 |
|----------------------------------|-----------------------------|-------------------------------------------------------------|
| HV-A, HV-B                       | VLAN 20                     | TCP 502 (read and write controllers); ICMP echo (link test) |
| HV-A, HV-B                       | Radios only                 | TCP 443 and UDP 161 (radio web pages, SNMP)                 |
| OP1, OP2                         | HV-A, HV-B                  | TCP 5410 (HydroView client)                                 |
| District office VPN, named users | OP2                         | TCP 3389 (remote desktop)                                   |
| VLANs 10, 20, 30, 99             | FW1                         | UDP 123 (time)                                              |
| FW1                              | District office time source | UDP 123 (time)                                              |

There is no rule from the District office or the Internet to the telemetry VLAN. The web page of each radio is on the telemetry VLAN, because the radio has one address only. It can be opened from the two servers and from nowhere else.

##### A5. Radio network

All radios: network name FRW-TLM, data rate **250 kbps**, mask 255.255.255.0, gateway 10.47.20.1. Serial Mode is Modbus Gateway, 9600-N-8-1, Response Timeout 1000 ms at S03, S04, S08, S09 and S10, and off at the others. Hop pattern stays at the factory value of R02.

**Output power.** The factory setting of 30 dBm is not allowed with these antennas. FCC Part 15 (47 CFR 15.247) limits the radio, cable and antenna together to 36 dBm (30 dBm into a 6 dBi antenna). Antenna gain in dBi is the catalog figure in dBd plus 2.15. At 30 dBm every one of the eleven sites would be over the limit, the YA-910 sites by 4 to 5 dB. The power in the table below is the highest whole number that keeps each site within it: power - cable loss + gain, not above 36 dBm.

**Data rate.** With the lower power, 500 kbps leaves 16.8 dB at S11 and 18.9 dB at S05 in the direction toward Ridge Tower. The contract asks for 20 dB in each direction. At 250 kbps the receiver is 4 dB more sensitive (-104 dBm) and the smallest margin is 20.8 dB (S11 toward Ridge Tower). The rate belongs to the whole network, so all radios use 250 kbps.

**Foxtail Tower.** The direct path to Ridge Tower would have a margin of about 12 dB. R06 therefore links through R04 at Elm Grove Standpipe. Every other Remote is told to use R02. If Uplink Select were left blank, a radio could attach to R04 instead.

| **Radio**                     | **Mode**     | **Uplink Select** | **Antenna** | **Gain dBi** | **Cable loss dB** | **Power dBm** | **EIRP dBm** | **Level at site dBm** | **Level at parent dBm** | **Margin dB site / parent** |
|-------------------------------|--------------|-------------------|-------------|--------------|-------------------|---------------|--------------|-----------------------|-------------------------|-----------------------------|
| R01 WTP High Service          | Remote       | R02               | YA-910      | 12.15        | 1.5               | **25**        | 35.65        | -65.8                 | -68.8                   | 38.2 / 35.2                 |
| R02 Ridge Tower               | Access Point | none              | OM-908      | 10.15        | 2.3               | **28**        | 35.85        | \-                    | \-                      | \-                          |
| R03 Elm Grove Booster         | Remote       | R02               | YA-906      | 8.15         | 0.9               | **28**        | 35.25        | -72.2                 | -72.2                   | 31.8 / 31.8                 |
| R04 Elm Grove Standpipe       | Repeater     | R02               | OM-906      | 8.15         | 1.9               | **29**        | 35.25        | -73.6                 | -72.6                   | 30.4 / 31.4                 |
| R05 Foxtail Booster           | Remote       | R02               | YA-910      | 12.15        | 1.2               | **25**        | 35.95        | -78.1                 | -81.1                   | 25.9 / 22.9                 |
| R06 Foxtail Tower             | Remote       | R04               | YA-910      | 12.15        | 2.0               | **25**        | 35.15        | -73.5                 | -77.5                   | 30.5 / 26.5                 |
| R07 Well Field                | Remote       | R02               | YA-906      | 8.15         | 0.8               | **28**        | 35.35        | -67.4                 | -67.4                   | 36.6 / 36.6                 |
| R08 City Interconnect Vault   | Remote       | R02               | YA-906      | 8.15         | 0.7               | **28**        | 35.45        | -71.0                 | -71.0                   | 33.0 / 33.0                 |
| R09 Cedar Lane PRV Vault      | Remote       | R02               | YA-910      | 12.15        | 1.0               | **24**        | 35.15        | -75.1                 | -79.1                   | 28.9 / 24.9                 |
| R10 Route C Pressure Station  | Remote       | R02               | YA-906      | 8.15         | 0.9               | **28**        | 35.25        | -68.7                 | -68.7                   | 35.3 / 35.3                 |
| R11 Highway N In-line Booster | Remote       | R02               | YA-910      | 12.15        | 1.1               | **24**        | 35.05        | -79.2                 | -83.2                   | 24.8 / 20.8                 |

##### A6. Controllers

Programs, constants, set points and register numbers are not changed. The C30 units at S02, S05, S06, S07 and S11 change from the serial port to the Ethernet port; S01 changes address. A C30 takes the change only after a power cycle, and its outputs drop for about 8 seconds. The M12 units keep their settings and only their cable is moved. S10 answers to address 12, not 10.

What the pumps do when the level stops arriving was read from the programs in May. **It is not what the 2014 O&M manual says** ("pumps stop" at every station):

| **Station**          | **Watchdog** | **What happens then**                                                                                                        |
|----------------------|--------------|------------------------------------------------------------------------------------------------------------------------------|
| **S01 High service** | 120 s        | Pump call holds for 30 minutes, then pumps off                                                                               |
| **S03 Elm Grove**    | 120 s        | **Pump call holds with no time limit.** A running pump keeps running. The standpipe has no altitude valve and would overflow |
| **S05 Foxtail**      | 90 s         | Pumps off. They start again when a level arrives and the tank is below OFF                                                   |
| **S07 Wells**        | 300 s        | Wells off                                                                                                                    |
| **S11 Highway N**    | none         | Runs on its own discharge pressure                                                                                           |

For this reason the pumps at S01, S03 and S05 are held off with PMP_INHIBIT before anything is unplugged. The controller remembers PMP_INHIBIT through a power cycle and through loss of communication.

##### A7. HydroView settings

| **Device** | **Channel** | **Host**     | **Unit ID** | **Poll s** | **Timeout ms** | **Retries** | **Demote After** | **Word order** | **Blocks: start, length** |
|------------|-------------|--------------|-------------|------------|----------------|-------------|------------------|----------------|---------------------------|
| S02        | RADIO       | 10.47.20.21  | 2           | 10         | 2000           | 1           | 0                | HL             | 0, 39                     |
| S04        | RADIO       | 10.47.20.40  | 4           | 10         | 2000           | 1           | 0                | LH             | 0, 22                     |
| S06        | RADIO       | 10.47.20.61  | 6           | 10         | 2000           | 1           | 0                | HL             | 0, 24                     |
| S01        | PLANT       | 10.47.20.11  | 1           | 10         | 2000           | 1           | 0                | HL             | 0, 100; 100, 48           |
| S03        | RADIO       | 10.47.20.30  | 3           | 10         | 2000           | 1           | 0                | LH             | 0, 40                     |
| S05        | RADIO       | 10.47.20.51  | 5           | 10         | 2000           | 1           | 0                | HL             | 0, 50                     |
| S07        | RADIO       | 10.47.20.71  | 7           | 10         | 2000           | 1           | 0                | HL             | 0, 76                     |
| S08        | RADIO       | 10.47.20.80  | 8           | 10         | 2000           | 1           | 3                | LH             | 0, 26                     |
| S09        | RADIO       | 10.47.20.90  | 9           | 10         | 2000           | 1           | 3                | LH             | 0, 15                     |
| S10        | RADIO       | 10.47.20.100 | 12          | 10         | 2000           | 1           | 3                | LH             | 0, 13                     |
| S11        | RADIO       | 10.47.20.111 | 11          | 10         | 2000           | 1           | 3                | HL             | 0, 41                     |

Port is 502. OutputEnable is 1 in service and **0 at first connection** (see below). Addresses are protocol addresses, which start at zero: register 40133 is entered as 132.

- **Word order.** The C30 puts the high word first (HL, the default). The M12 puts the low word first (LH). With the wrong setting a tank level would be nonsense, and the host would pass it on to the pumps.

- **S01 in two blocks.** One Modbus request can carry 125 registers. S01 has 148. The blocks are 0 to 99 and 100 to 147. All pump control values are in the second block and share one time stamp.

- **First connection.** With OutputEnable = 1 HydroView writes its own values to the site before it reads. In a new project they are zero: pump set points, the valve request at S08 and the well commands would all be set to zero. Each site is therefore connected with OutputEnable = 0, read, adopted (Tools \> Adopt Device Values) and compared. Then OutputEnable is set to 1.

- **DemoteAfter = 0 at S01 to S07.** The default would try a site only once a minute after three missed scans. After a short radio fade that could keep the level from S05 for longer than its 90 seconds. S08 to S11 keep the default of 3.

- **Parked settings** for a site not yet moved, or gone back: PollInterval 300, Retries 0, DemoteAfter 0, OutputEnable 0. It then costs the others at most 2 seconds every 5 minutes.

| **Level relay: source** | **Address** | **Receiving register** | **Address** |
|-------------------------|-------------|------------------------|-------------|
| S02_TANK_LVL            | 2           | S01_HOST_LVL_IN        | 132         |
| S04_TANK_LVL            | 2           | S03_HOST_LVL_IN        | 27          |
| S06_TANK_LVL            | 2           | S05_HOST_LVL_IN        | 37          |
| S01_CLW_LVL             | 124         | S07_HOST_LVL_IN        | 62          |

| **Server pair setting** | **Value** | **Default** | **Reason**                                                    |
|-------------------------|-----------|-------------|---------------------------------------------------------------|
| HeartbeatInterval       | **2 s**   | 10 s        | Earlier detection; see A8. The maker advises no less than 2 s |
| MissedBeats             | 3         | 3           | The maker advises at least 3                                  |
| AutoReturn              | 0         | 0           | No second changeover when the first server recovers           |
| SyncPort                | 5413      | 5413        | Database copy between the servers                             |

**History.** The archive of the existing host (6,140 MB on 19 May) takes about 155 minutes to import at 40 MB per minute. It is in local time; "US Central, with daylight saving" must be chosen at import. It must reach back to 1 January 2021. Files written after the first copy are imported on 4 August.

##### A8. Calculations: polling and takeover

**One full scan of the ten radio sites** at 250 kbps, all reads, the serial port time of the M12 units and the three level writes by radio:

| **Basis**                                                             | **Time** |
|-----------------------------------------------------------------------|----------|
| Radio manual, appendix B, as printed (S06 through the Repeater)       | 3.3 s    |
| Cautious: the hop from the plant radio to Ridge Tower counted as well | 5.6 s    |
| Cautious, with one site not answering (two attempts of 2 s)           | 9.6 s    |

All are within the PollInterval of 10 s. Every point is refreshed about every 10 s (contract: 30 s). One failed site delays the others by 4 s (contract: 45 s).

**Takeover.** The contract allows 120 s for takeover, and also says no pump may change state. The second condition is the harder one, because S05 drops its pumps after 90 s without a level. The factory test passed at 76 to 79 s, but that time starts at the failure and stops before the first scan. What counts at S05 is the time from the last level written before the failure to the first one written after it:

| **Part of the gap at S05**                                   | **Default settings** | **Settings of this specification** |
|--------------------------------------------------------------|----------------------|------------------------------------|
| Age of the last write when the server fails (PollInterval)   | 15 s                 | 10 s                               |
| Detection: 3 missed beats, plus 5 s seen at the factory test | 35 s                 | 11 s                               |
| Driver start-up, longest of five runs                        | 46 s                 | 46 s                               |
| First scan and write, cautious                               | 6 s                  | 6 s                                |
| One more PollInterval, in case S05 is scanned before S06     | 15 s                 | 10 s                               |
| **Total, against a limit of 90 s**                           | **117 s**            | **83 s**                           |
| With one other site not answering                            | 121 s                | 87 s                               |

With the default settings the Foxtail pumps would stop at a takeover. With the new ones they do not. The margin is small, so the takeover is timed again with the final settings before the first site is moved (limit: 60 s from power off to "Active") and then with real pumps running at each changeover.

##### A9. Storage and demand

Demand was worked out for each hour from the District historian, 15 June to 5 July 2026 (the two hours lost on 18 June are left out): pumped flow, less the change in the tank. The figures below are the **highest of the 21 nights for each hour**, and include the week of the Fourth. Elm Grove Standpipe holds 3,384 gal per foot (24 ft diameter); the others are from the site data.

| **Customers only, gpm** | **10-11 p.m.** | **11-12** | **12-1 a.m.** | **1-2** | **2-3** | **3-4** | **4-5** |
|-------------------------|----------------|-----------|---------------|---------|---------|---------|---------|
| **Elm Grove**           | 195            | 143       | 117           | 116     | 115     | 114     | 154     |
| **Foxtail**             | 134            | 99        | 86            | 78      | 73      | 77      | 100     |
| **Ridge**               | 388            | 294       | 254           | 232     | 218     | 210     | 309     |

A booster station also draws from the tank of the zone below it. One running S03 pump takes 750 gpm from Ridge Tower, twice the Ridge demand. On the nights concerned the stations that draw on the tank are held off: S05 on the Elm Grove night, S03 and S05 on the Ridge night. They stay on telemetry.

(picture: Three line charts of tank level against time with limit lines)

Figure 2. Tank level with no pump running, highest demand of the 21 nights, start at 10:00 p.m.

| **Zone**      | **Level at start, not less than**                       | **Storage carries for (start 10 p.m.)**                                                        | **Return takes**                     | **Return must begin by, for a start at 10:00 / 10:30 / 11:00 / 11:30 p.m.** |
|---------------|---------------------------------------------------------|------------------------------------------------------------------------------------------------|--------------------------------------|-----------------------------------------------------------------------------|
| **Elm Grove** | S04 55.0 ft, S06 22.0 ft                                | 4 h 25 min to 44 ft. If full: 5 h 24 min                                                       | 45 min                               | **1:30** / 2:30 / 3:15 / 3:45 a.m.                                          |
| **Foxtail**   | S06 22.0 ft                                             | 4 h 57 min to 15 ft. If full: 6 h 11 min                                                       | 45 min                               | **2:00** / 3:00 / 3:45 / 4:15 a.m.                                          |
| **Ridge**     | S02 28.0 ft, S04 55.0 ft, S06 22.0 ft, clearwell 6.0 ft | 4 h 23 min to 20 ft in S02. If all full: 5 h 24 min (S04 is then the first to reach its limit) | 75 min + 27 min driving = 1 h 45 min | **12:30** / 1:30 / 2:15 a.m. / no start after 11:00                         |

The last column is the time at which the tank would reach its limit, less the time to return, rounded down. Once pumps are proven on the new system, storage no longer sets the limit. What remains is the 5:00 a.m. rule: return must begin by 4:15 a.m. (Elm Grove, Foxtail) or 3:15 a.m. (Ridge).

**Clearwell, Ridge night.** The wells stop when S01 is moved and are proven again about three hours later. One high service pump takes 3.2 ft per hour from the clearwell. From 6.0 ft the lockout at 4.0 ft would be reached in 38 minutes of pumping. Mr. Kim therefore goes to S07 as soon as S01 is proven and keeps the clearwell near 8 ft by hand until they are back in automatic. By calculation the clearwell then stays above 5 ft.

##### A10. What the District should know about the system

- **Single points of failure.** SW1, FW1, R01, R02 and R04 have no double. If R02 fails, all radio sites are lost; if R04 fails, S04 and S06. The spare radios are for this. Mr. Kim is to confirm that breaker CB-7 (R02) and the supply of R04 are on the battery-backed side of their panels.

- **Both servers lost while an S03 pump runs.** The pump does not stop. From the OFF level the standpipe overflows in about 15 minutes. Someone must go to S03 and put the pump to OFF. This is so today as well. The contract does not let us change the program; the District may wish to do so later.

- **Network cable pulled at the active server.** The servers still see each other through the direct cable, so no takeover follows (factory test 5), although the active server can no longer reach the sites. If all sites fail at once while a server still shows "Active", switch that server off. The other takes over.

- **The existing radio license ends on 22 August 2026** (call sign WQTX418). The existing system must remain usable until 6 September. The District has to renew. See B9.

##### A11. Departures from the design notes of 26 June 2026

Mr. Wang's notes, revision C, were the starting point and were never issued. Everything not listed here follows them.

| **Subject**            | **In the notes**                                 | **In this specification**                                                                      | **Reason**                                                                                                                                                             |
|------------------------|--------------------------------------------------|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Order of work**      | Ridge Tower first, S08 to S11 last, in any order | S08 to S11, Elm Grove, Foxtail, Ridge last                                                     | S02 passes on the messages of the existing system for S03, S04, S05, S06, S09 and S11. When S02 changes to Ethernet those sites go dead on the existing host           |
| **Radio power**        | 30 dBm at all                                    | 24 to 29 dBm, by site                                                                          | FCC limit of 36 dBm with antenna; A5                                                                                                                                   |
| **Data rate**          | 500 kbps                                         | 250 kbps                                                                                       | Margin under 20 dB at S05 and S11 once the power is right                                                                                                              |
| **Uplink Select**      | R04 at S06 only                                  | Set at every Remote                                                                            | A blank field lets a radio choose R04                                                                                                                                  |
| **S01 block**          | One block of 148                                 | Two blocks, 100 + 48                                                                           | Modbus limit is 125                                                                                                                                                    |
| **Register addresses** | From 40001                                       | Protocol address, from 0                                                                       | HydroView counts from zero                                                                                                                                             |
| **Word order**         | Default HL                                       | LH at the five M12 sites                                                                       | M12 puts the low word first                                                                                                                                            |
| **Unit ID**            | Default 1                                        | Address of each controller; S10 = 12                                                           | An M12 answers only to its own address                                                                                                                                 |
| **PollInterval**       | 15 s                                             | 10 s                                                                                           | Takeover within the 90 s of S05; A8                                                                                                                                    |
| **HeartbeatInterval**  | 10 s                                             | 2 s                                                                                            | Same                                                                                                                                                                   |

… (the rest is in the original file)

## 26-014\_Transmittal\_Letter\_McDonald.docx

[Open the file](output/26-014_Transmittal_Letter_McDonald.docx) · Word document, 38 KB

**Line Creek Telemetry, LLC**

2216 Guinotte Avenue, Kansas City, MO 64120

July 13, 2026

Mr. Carl McDonald, Operations Superintendent  
Fishing River Consolidated Public Water Supply District  
P.O. Box 118, Ray County, Missouri

**Contract FR-2026-02: design specification and cutover procedure for approval**

Dear Mr. McDonald,

Enclosed for the District's approval under section 1.6 are the Design Specification and Installation and Cutover Procedure, and the configuration schedules in Excel. They follow your conditions of June 24.

The vaults, Route C and Highway N move by day on Friday, July 24. Elm Grove follows on the night of Sunday, July 26, Foxtail on Thursday, July 30, and Ridge on Monday, August 3. The last 72-hour observation ends at 5:00 a.m. on Friday, August 7, the day Final Completion is due. There is no spare night. We ask the District for the following:

|     | **Action or decision**                                                                                                                                                    | **By whom** | **By when**                            |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|----------------------------------------|
| 1   | Provide power for the new radio at each panel and access to the sites. Tell us the address for our firewall and that of the time source at the District office            | You         | Wed. July 15 (addresses: Tue. July 14) |
| 2   | Approve the two documents                                                                                                                                                 | You         | Wed. July 22                           |
| 3   | Confirm July 26, July 30 and August 3: Ms. Lee on duty, an operator at the plant from 7:00 p.m., you by telephone, no flushing on those nights                            | You         | Wed. July 22                           |
| 4   | Decide whether 72 hours must pass after a night that ends with a return to the old system. If yes, one lost night moves completion to August 13; if no, to August 8 or 10 | You         | Wed. July 22                           |
| 5   | **File the renewal of radio license WQTX418 with the FCC**                                                                                                                | Ms. Wright  | Fri. July 31; FCC limit August 22      |

Item 5 matters because the license ends on August 22, while the contract keeps the old radios available to you until September 6. Without renewal you could not go back to them after August 22. Only the District can file.

By approving, you also agree that we hold off the Foxtail pumps while Elm Grove is moved, and the Elm Grove and Foxtail pumps while Ridge is moved. On August 3 the wells and filters also stand for about an hour and a half. By our calculation, with the highest demand of June 15 to July 5, all tanks stay above your limits, including the time for a return.

Please also tell your operators that the pump programs do not match the 2014 O&M manual. If telemetry is lost, a running Elm Grove pump does not stop, and the standpipe can overflow. The contract does not permit us to change this.

Thank you for your attention. Please call me with any question.

Sincerely,

Carol Armstrong  
Principal

Enclosures: Design Specification and Installation and Cutover Procedure; configuration schedules  
cc: Victoria Wright, General Manager
