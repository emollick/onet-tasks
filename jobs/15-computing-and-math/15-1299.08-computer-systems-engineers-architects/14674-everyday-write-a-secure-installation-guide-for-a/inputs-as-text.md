# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EGC-OT-SEC-004\_Rev3\_Contractor\_Security\_Requirements.pdf

[Open the file](inputs/EGC-OT-SEC-004_Rev3_Contractor_Security_Requirements.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
Eastline Generation Cooperative
EGC-OT-SEC-004
Rev 3   Effective 2 March 2026   Approved: D. Hollis, OT Security Supervisor
Page 1
Cyber Security Requirements for Contractors Installing Control
Systems
EGC-OT-SEC-004, Rev 3. Applies to all Eastline generating stations. Attached to contract EGC-2025-188 (Frenchman Creek
controls replacement).
1 Scope
1.1  Frenchman Creek Units 1 and 2 are 48 MW each and share one 115 kV connection. Their control systems are low impact
BES Cyber Systems under NERC CIP-002. Eastline is the Responsible Entity and stays responsible for compliance.
The contractor does the work in this document and hands over the records.
1.2  CIP-003-9 takes effect on 1 April 2026. It adds Attachment 1, Section 6, on vendor electronic remote access: Eastline
must be able to tell when a vendor is connected, cut that access off, and detect known or suspected malicious traffic on
it. Section 4 of this document is how we do that.
1.3  Eastline-owned devices stay Eastline's job. The contractor does not log on to them or change them. Eastline files its own
exceptions for them.
2 Hold points
2.1  Hold A. Before anything the contractor supplies is connected to Eastline's network or to an Eastline-owned device,
Eastline OT Security checks and signs that Sections 3 to 6 are in place, and has approved or refused each exception.
2.2  Hold B. Before the first unit is synchronized to the grid, the records in clause 8.1 are delivered and Eastline OT Security
signs.
2.3  Hold C. At handover, contractor access is removed (clause 3.8) and both parties sign.
3 Devices and accounts
3.1  Turn off or uninstall every service, port and feature the station does not use. Turn off wireless radios.
3.2  Change every factory password. Delete factory accounts where the device allows it, otherwise disable them. Where a
device has one fixed account, change its password.
3.3  Passwords are at least 15 characters. Where a device cannot take 15, use the longest it allows and file an exception (clause
7). Skid panel PINs are outside this clause: use 8 digits, not a repeated or counting pattern, no exception needed.
3.4  Administrators use named accounts where the device supports them. Accounts for this job are in Table 1.
3.5  Lock out after 5 failed tries for 30 minutes where supported. The shared operator account on control room operator
stations is exempt, so that operators are never locked out of a running unit.
3.6  Lock the screen after 15 minutes idle. Control room operator stations are exempt. Skid panels return to view-only after 10
minutes.
3.7  Eastline makes the passwords and PINs in its vault and gives the contractor's site lead a sealed list. Passwords are not
written in guides, checklists, emails, photos or labels. The list comes back to Eastline at Hold C.
3.8  Contractor accounts are for the job only. They are deleted at Hold C.
3.9  Encrypt the system drive on engineering workstations and jump hosts. Recovery keys go to Eastline, not on the machine.
3.10  Run only approved programs (allow listing, blocking mode) and Eastline's endpoint agent on every Windows host.
Blocking mode may wait until loop checks are done, but has to be on before Hold B.
3.11  Show this notice at logon where the device can: "Eastline Generation Cooperative. Authorized users only. Activity on
this system is monitored and recorded."

--- page 2 of 3 ---
Eastline Generation Cooperative
EGC-OT-SEC-004
Rev 3   Effective 2 March 2026   Approved: D. Hollis, OT Security Supervisor
Page 2
Table 1. Accounts, contract EGC-2025-188
Account
Person or use
Type
Where
At
handover
dhollis-a
Deepa Hollis, OT Security
Named admin
Every device that supports named
accounts
Stays
omoretti-a
Oscar Moretti, Network
Named admin
Switches and firewalls
Stays
afriedman-a
Alejandra Friedman, Station I&C
Named admin
Controllers, all Windows hosts,
historian software
Stays
cw-oberry
Otis Berry, Corwith
Named admin, temporary
Every device that supports named
accounts
Delete
cw-pfuller
Patrick Fuller, Corwith
Named admin, temporary
Every device that supports named
accounts
Delete
egc-emerg
Emergency use, sealed in plant safe
Admin
Every device that supports named
accounts
Stays
fcoper
Control room operators
Shared, standard user, auto
logon
FC-OPS-1, FC-OPS-2
Stays
svc-hmi, svc-hist
Operator display and historian
software
Service, no interactive
logon
OPS-1, OPS-2 / HIS-1, HISR-1
Stays
4 Network and remote access
4.1  Firewalls block everything in both directions except listed connections. Each rule names its source, destination and port,
carries the data flow number in its comment, and is logged. The last rule blocks and logs everything else. No
connection runs directly between the business network and a control VLAN.
4.2  Shut unused switch ports and put them in a VLAN that goes nowhere. Lock each access port to the device on it. If a
different device appears, block it and log it, but do not turn the port off, so that a fault does not take down a running
unit. Ports to Eastline's firewall and between switches and firewalls are exempt from the lock.
4.3  Manage devices only over encrypted connections (HTTPS, SSH, SNMPv3) or a direct cable. Clear-text control protocols
(Modbus TCP, DNP3) are accepted between the listed end points, and need no exception.
4.4  All remote access goes through Eastline's remote access gateway with multi-factor logon. No modems, cell routers,
hotspots, VPN clients or cloud portals on contractor equipment. The cell modem on the Frenchman Creek fuel gas
compressor skid belongs to the compressor vendor. Eastline will disconnect and remove it by 17 April 2026. The
contractor confirms it is gone before plugging in the compressor PLC.
4.5  Remote access is off unless Eastline has an approved work request open. The control room turns it on for the work and off
again after. The control room must be able to cut it at any time.
4.6  Turn on malicious traffic inspection on the remote access path at each firewall rule it uses. Detect mode, with alerts in the
logs. Do not use blocking mode on control traffic.
5 Laptops and removable media
5.1  Register every contractor laptop on form EGC-SEC-08 before it comes on site: full disk encryption, patches no more than
30 days old, definitions no more than 7 days old on the day it is connected, Wi-Fi and Bluetooth off while connected.
5.2  Use only company-owned encrypted USB drives with serial numbers on the same form. Scan each one at the kiosk in the
control building lobby every time it comes into the plant.
5.3  No phones or personal devices are plugged into anything, including for charging.
6 Logs, time and physical access
6.1  Every device that can send logs sends them to the station relay: logons, failed logons, setting changes, and firewall denies.
6.2  Send logs over TLS. Where a device can only send plain syslog, use it and file an exception (clause 7).

--- page 3 of 3 ---
Eastline Generation Cooperative
EGC-OT-SEC-004
Rev 3   Effective 2 March 2026   Approved: D. Hollis, OT Security Supervisor
Page 3
6.3  All devices take time from the station clock, directly or through the controller. Device clocks and logs run in UTC.
Operator displays may show local time.
6.4  Cabinets with control or network equipment stay locked when nobody is working in them. Keys go to the control room at
the end of each shift. Front service ports get a port lock.
7 Exceptions
7.1  Use form EGC-SEC-12, one line per device per clause. Give the device, the clause, what it can't do, and what protects it
instead. Send it to OT Security at least 5 working days before Hold A.
8 Records
8.1  Delivered before Hold B: signed checklist; firmware and software versions as left; firewall rule export; switch
configuration files; open port check for each contractor device; account list (names only); certificate list with expiry
dates; approved exceptions; backup record.
8.2  Back up every device after its settings are final. Two copies: one on the station historian share, one on an encrypted drive
handed to Eastline. Prove that one controller backup and one Windows backup can be restored.
8.3  Open port checks are made only with both units shut down.
Revision history
Rev
Date
Change
1
June 2021
First issue
2
September 2023
Laptop and media rules added
3
2 March 2026
Section 4 rewritten for CIP-003-9. Hold points added.
```

## NL-26-0417\_Network\_and\_IP\_List\_Rev2.xlsx

[Open the file](inputs/NL-26-0417_Network_and_IP_List_Rev2.xlsx) · Excel workbook, 15 KB

**Sheet: Rev**

| Corwith Controls, Inc. |   |
|---|---|
| Job | FS-26-0417  Eastline Generation Cooperative, Frenchman Creek Station, Units 1 and 2 |
| Document | Network and IP list, NL-26-0417 |
| Rev | 2, frozen 2026-03-06 |
| By | L. Ryan, Network Design |
| Drawing | NW-26-0417 Rev 2 |
| Rev 0 | 2026-01-16  Issued for design review |
| Rev 1 | 2026-02-09  OPC server FC-OPC-1 (10.62.30.25) deleted, historian reads the controllers direct. Address not reused. |
| Rev 2 | 2026-03-06  DMZ split from BOP. Eastline comments from 2/20 review in. Frozen for build. |
| Notes |   |
| 1 | All IPs are static. No DHCP anywhere on this job. No wireless. |
| 2 | Gateway for every VLAN is the EG-2 firewall pair (.1 is the shared address). Anything going from one VLAN to another goes through it. |
| 3 | Versions on the Devices sheet are as received from the factory. |
| 4 | Switches have 24 copper ports (1-24) and 4 SFP ports (25-28). Anything not on the Switch ports sheet is unused. |
| 5 | The old cell modem on the fuel gas compressor skid (compressor vendor's, call it FC-FGC-MDM) is not on this network and has no address here. Eastline is pulling it, see EGC-OT-SEC-004 clause 4.4. |
| 6 | 'Normal' on the Data flows sheet is how the flow is left once the station is running. Eastline turns the 'Off' ones on when they need them. |
| 7 | REMOTE ACCESS key switch and lamp are on the control room desk, wired to switch input DI1 on both firewalls. DF-12 and DF-13 follow it. Cable is W-118 on the electrical drawings. |

**Sheet: VLANs**

| VLANs |   |   |   |   |
|---|---|---|---|---|
| VLAN | Name | Subnet | Gateway | Use |
| 10 | U1-CTRL | 10.62.10.0/24 | 10.62.10.1 | Unit 1 turbine control |
| 20 | U2-CTRL | 10.62.20.0/24 | 10.62.20.1 | Unit 2 turbine control |
| 30 | SUPV | 10.62.30.0/24 | 10.62.30.1 | Operator / engineering stations, historian, clock |
| 40 | DMZ | 10.62.40.0/24 | 10.62.40.1 | Jump host, historian replica, relay |
| 50 | BOP | 10.62.50.0/24 | 10.62.50.1 | Eastline-owned plant devices |
| 90 | MGMT | 10.62.90.0/24 | 10.62.90.1 | Switch, firewall, UPS and server management |
| 99 | EGC-XFER | 10.62.99.0/29 | 10.62.99.1 | Handoff to Eastline plant firewall (Eastline side = .6) |
| 998 | NATIVE | none | none | Native VLAN on trunks. No devices. |
| 999 | PARK | none | none | Unused ports. No routing, not on any trunk. |

**Sheet: Devices**

| Devices |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Host | Description | Make / model | Version as received | IP | VLAN | Switch | Port | Location | Owner | Set up by | Notes |
| FC1-TC-A | Unit 1 turbine controller, channel A | Corwith TC-400 | 5.3.1 | 10.62.10.11 | 10 | FC-SW-1 | 1 | Unit 1 control panel | Corwith | Corwith |   |
| FC1-TC-B | Unit 1 turbine controller, channel B | Corwith TC-400 | 5.3.1 | 10.62.10.12 | 10 | FC-SW-1 | 2 | Unit 1 control panel | Corwith | Corwith | Redundant pair with A, direct fiber for sync |
| FC1-PNL | Unit 1 skid touch panel | Corwith TP-15 | 3.0.4 | 10.62.10.21 | 10 | FC-SW-1 | 3 | Unit 1 skid, turbine bldg | Corwith | Corwith | Turbine bldg is not locked on day shift |
| FC1-VIB | Unit 1 vibration monitor | Norrland VM-16 | 2.11 | 10.62.10.31 | 10 | FC-SW-1 | 4 | Unit 1 control panel | Corwith | Corwith | Setup by USB cable |
| FC2-TC-A | Unit 2 turbine controller, channel A | Corwith TC-400 | 5.3.1 | 10.62.20.11 | 20 | FC-SW-2 | 1 | Unit 2 control panel | Corwith | Corwith |   |
| FC2-TC-B | Unit 2 turbine controller, channel B | Corwith TC-400 | 5.3.1 | 10.62.20.12 | 20 | FC-SW-2 | 2 | Unit 2 control panel | Corwith | Corwith | Redundant pair with A, direct fiber for sync |
| FC2-PNL | Unit 2 skid touch panel | Corwith TP-15 | 3.0.4 | 10.62.20.21 | 20 | FC-SW-2 | 3 | Unit 2 skid, turbine bldg | Corwith | Corwith | Turbine bldg is not locked on day shift |
| FC2-VIB | Unit 2 vibration monitor | Norrland VM-16 | 2.11 | 10.62.20.31 | 20 | FC-SW-2 | 4 | Unit 2 control panel | Corwith | Corwith | Setup by USB cable |
| FC-CLK-1 | GPS clock / NTP server | Tessera GC-2 | 1.9.0 | 10.62.30.5 | 30 | FC-SW-3 | 5 | Control room rack 1 | Corwith | Corwith | Antenna cable by electricians |
| FC-OPS-1 | Operator station 1 | Box PC, Win 11 IoT Ent LTSC 2024 | image 2026.02 | 10.62.30.11 | 30 | FC-SW-3 | 1 | Control room desk | Corwith | Corwith | Manned 24/7 |
| FC-OPS-2 | Operator station 2 | Box PC, Win 11 IoT Ent LTSC 2024 | image 2026.02 | 10.62.30.12 | 30 | FC-SW-3 | 2 | Control room desk | Corwith | Corwith | Manned 24/7 |
| FC-EWS-1 | Engineering workstation | Workstation, Win 11 IoT Ent LTSC 2024 | image 2026.02 | 10.62.30.15 | 30 | FC-SW-3 | 3 | Control room rack 1 | Corwith | Corwith | Job CA lives here until handover |
| FC-HIS-1 | Historian | Rack server, Win Server 2022 | image 2026.02 | 10.62.30.20 | 30 | FC-SW-3 | 4 | Control room rack 1 | Corwith | Corwith | Also holds backup share |
| FC-JMP-1 | Jump host for remote sessions | Box PC, Win 11 IoT Ent LTSC 2024 | image 2026.02 | 10.62.40.11 | 40 | FC-SW-4 | 1 | Control room rack 2 | Corwith | Corwith |   |
| FC-HISR-1 | Historian replica (read only) | Rack server, Win Server 2022 | image 2026.02 | 10.62.40.20 | 40 | FC-SW-4 | 2 | Control room rack 2 | Corwith | Corwith | Business users look here, not at HIS-1 |
| FC-RLY-1 | Update, endpoint agent and log relay | Box PC, Win Server 2022 | image 2026.02 | 10.62.40.30 | 40 | FC-SW-4 | 3 | Control room rack 2 | Corwith | Corwith |   |
| FC-FGC-1 | Fuel gas compressor PLC | Existing skid PLC, 2009 | n/a | 10.62.50.11 | 50 | FC-SW-4 | 9 | Gas yard | Eastline | Eastline | Re-addressed by Eastline before tie-in. Modbus TCP only, no login. |
| FC-CEMS-1 | Emissions (CEMS) data logger | Existing | n/a | 10.62.50.15 | 50 | FC-SW-4 | 10 | CEMS shelter | Eastline | Eastline | We read it, nothing else |
| FC-RTU-1 | Station RTU to Eastline dispatch | Existing | n/a | 10.62.50.21 | 50 | FC-SW-4 | 11 | Relay room | Eastline | Eastline | DNP3 master to our controllers. No secure authentication. |
| FC-SW-1 | Managed switch | Corwith NS-24 | 4.6.2 | 10.62.90.11 | 90 | FC-SW-1 | internal | Unit 1 control panel | Corwith | Corwith |   |
| FC-SW-2 | Managed switch | Corwith NS-24 | 4.6.2 | 10.62.90.12 | 90 | FC-SW-2 | internal | Unit 2 control panel | Corwith | Corwith |   |
| FC-SW-3 | Managed switch | Corwith NS-24 | 4.6.2 | 10.62.90.13 | 90 | FC-SW-3 | internal | Control room rack 1 | Corwith | Corwith |   |
| FC-SW-4 | Managed switch | Corwith NS-24 | 4.6.2 | 10.62.90.14 | 90 | FC-SW-4 | internal | Control room rack 2 | Corwith | Corwith |   |
| FC-FW-A | Plant control firewall, primary | Corwith EG-2 | 7.2.4 | 10.62.90.2 | 90 | FC-SW-3 | 24 | Control room rack 1 | Corwith | Corwith | HA pair. Routes between all VLANs. |
| FC-FW-B | Plant control firewall, standby | Corwith EG-2 | 7.2.4 | 10.62.90.3 | 90 | FC-SW-4 | 24 | Control room rack 2 | Corwith | Corwith | Copies config from A |
| FC-UPS-1 | UPS, rack 1 | Kestrel 3 kVA with network card | 6.8 | 10.62.90.31 | 90 | FC-SW-3 | 7 | Control room rack 1 | Corwith | Corwith |   |
| FC-UPS-2 | UPS, rack 2 | Kestrel 3 kVA with network card | 6.8 | 10.62.90.32 | 90 | FC-SW-4 | 5 | Control room rack 2 | Corwith | Corwith |   |
| FC-HIS-1-BMC | Server management port, historian | Rack server BMC | 3.40 | 10.62.90.41 | 90 | FC-SW-3 | 6 | Control room rack 1 | Corwith | Corwith |   |
| FC-HISR-1-BMC | Server management port, replica | Rack server BMC | 3.40 | 10.62.90.42 | 90 | FC-SW-4 | 4 | Control room rack 2 | Corwith | Corwith |   |

**Sheet: Switch ports**

| Switch ports in use |   |   |   |   |   |
|---|---|---|---|---|---|
| Switch | Port | Connected to | Mode | VLAN(s) | Notes |
| FC-SW-1 | 1 | FC1-TC-A | access | 10 |   |
| FC-SW-1 | 2 | FC1-TC-B | access | 10 |   |
| FC-SW-1 | 3 | FC1-PNL | access | 10 |   |
| FC-SW-1 | 4 | FC1-VIB | access | 10 |   |
| FC-SW-1 | 25 | Uplink to FC-SW-3 port 25 | trunk | 10, 90 | Fiber |
| FC-SW-2 | 1 | FC2-TC-A | access | 20 |   |
| FC-SW-2 | 2 | FC2-TC-B | access | 20 |   |
| FC-SW-2 | 3 | FC2-PNL | access | 20 |   |
| FC-SW-2 | 4 | FC2-VIB | access | 20 |   |
| FC-SW-2 | 25 | Uplink to FC-SW-3 port 26 | trunk | 20, 90 | Fiber |
| FC-SW-3 | 1 | FC-OPS-1 | access | 30 |   |
| FC-SW-3 | 2 | FC-OPS-2 | access | 30 |   |
| FC-SW-3 | 3 | FC-EWS-1 | access | 30 |   |
| FC-SW-3 | 4 | FC-HIS-1 | access | 30 |   |
| FC-SW-3 | 5 | FC-CLK-1 | access | 30 |   |
| FC-SW-3 | 6 | FC-HIS-1-BMC | access | 90 |   |
| FC-SW-3 | 7 | FC-UPS-1 | access | 90 |   |
| FC-SW-3 | 24 | FC-FW-A inside | trunk | 10, 20, 30, 40, 50, 90 |   |
| FC-SW-3 | 25 | FC-SW-1 port 25 | trunk | 10, 90 | Fiber |
| FC-SW-3 | 26 | FC-SW-2 port 25 | trunk | 20, 90 | Fiber |
| FC-SW-3 | 27 | FC-SW-4 port 25 | trunk | 10, 20, 30, 40, 50, 90 | Fiber |
| FC-SW-4 | 1 | FC-JMP-1 | access | 40 |   |
| FC-SW-4 | 2 | FC-HISR-1 | access | 40 |   |
| FC-SW-4 | 3 | FC-RLY-1 | access | 40 |   |
| FC-SW-4 | 4 | FC-HISR-1-BMC | access | 90 |   |
| FC-SW-4 | 5 | FC-UPS-2 | access | 90 |   |
| FC-SW-4 | 9 | FC-FGC-1 | access | 50 |   |
| FC-SW-4 | 10 | FC-CEMS-1 | access | 50 |   |
| FC-SW-4 | 11 | FC-RTU-1 | access | 50 |   |
| FC-SW-4 | 21 | Eastline plant firewall drop | access | 99 | Eastline turns on their end (O. Moretti) |
| FC-SW-4 | 22 | FC-FW-A outside | access | 99 |   |
| FC-SW-4 | 23 | FC-FW-B outside | access | 99 |   |
| FC-SW-4 | 24 | FC-FW-B inside | trunk | 10, 20, 30, 40, 50, 90 |   |
| FC-SW-4 | 25 | FC-SW-3 port 27 | trunk | 10, 20, 30, 40, 50, 90 | Fiber |

**Sheet: Data flows**

| Data flows. 'From' is the end that opens the connection. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| ID | From | To | Port | Protocol | What for | Normal | Notes |
| DF-01 | FC-OPS-1, FC-OPS-2 | FC1-TC-A, FC1-TC-B, FC2-TC-A, FC2-TC-B | tcp 4840 | OPC UA | Operator displays, start/stop and setpoints | On |   |
| DF-02 | FC-HIS-1 | FC1-TC-A, FC1-TC-B, FC2-TC-A, FC2-TC-B | tcp 4840 | OPC UA | Historian collection | On |   |
| DF-03 | FC-EWS-1 | FC1-TC-A, FC1-TC-B, FC2-TC-A, FC2-TC-B | tcp 44310 | ToolLink Secure | Controller programming and backup | Off | Turn on for approved work only |
| DF-04 | FC1-PNL; FC2-PNL | own unit's TC-A, TC-B | tcp 4840 | OPC UA | Skid panel displays | On | Panel talks to its own unit only |
| DF-05 | FCx-TC-A | FCx-TC-B | direct fiber | TC sync | Redundancy sync, both ways | On | Point to point, not on the switches |
| DF-06 | FC1-TC-A/B; FC2-TC-A/B | own unit's VIB | tcp 502 | Modbus TCP | Vibration readings. Controller is the master. | On | Also sets the VIB clock hourly |
| DF-07 | FC1-TC-A, FC1-TC-B, FC2-TC-A, FC2-TC-B | FC-FGC-1 | tcp 502 | Modbus TCP | Gas pressure, compressor status, run request. Controller is the master. | On | Clear text, PLC can't do better |
| DF-08 | FC-RTU-1 | FC1-TC-A, FC1-TC-B, FC2-TC-A, FC2-TC-B | tcp 20000 | DNP3 | Dispatch MW setpoint and unit status. RTU is the master. | On | Clear text |
| DF-09 | FC-HIS-1 | FC-CEMS-1 | tcp 502 | Modbus TCP | Read NOx / CO / O2 values | On | Read only |
| DF-10 | FC-HIS-1 | FC-HISR-1 | tcp 5461 | Historian replication (TLS) | Push data to replica | On | HIS-1 always starts it |
| DF-11 | Eastline business network 172.20.0.0/16 | FC-HISR-1 | tcp 443 | HTTPS | Reports and trends | On |   |
| DF-12 | Eastline remote access gateway 172.20.8.15 | FC-JMP-1 | tcp 3389 | RDP | Remote support, first hop | Off | Follows the REMOTE ACCESS key switch. Logon and MFA happen on the gateway. |
| DF-13 | FC-JMP-1 | FC-EWS-1 | tcp 3389 | RDP | Remote support, second hop | Off | Follows the REMOTE ACCESS key switch |
| DF-14 | TCs, PNLs, JMP-1, HISR-1, RLY-1, switches, UPSs, BMCs (and SUPV hosts, same VLAN) | FC-CLK-1 | udp 123 | NTP | Time | On | VIB has no NTP, see DF-06. Firewalls use it too, as their own traffic. |
| DF-15 | TCs, OPS-1, OPS-2, EWS-1, HIS-1, switches, BMCs (and JMP-1, HISR-1, same VLAN) | FC-RLY-1 | tcp 6514 | Syslog over TLS | Logs | On | Firewalls use it too, as their own traffic |
| DF-16 | PNLs, VIBs, CLK-1, UPSs | FC-RLY-1 | udp 514 | Syslog | Logs from devices with no TLS | On |   |
| DF-17 | FC-OPS-1, FC-OPS-2, FC-EWS-1, FC-HIS-1 (and JMP-1, HISR-1, same VLAN) | FC-RLY-1 | tcp 8531 | WSUS over HTTPS | Windows updates | On |   |
| DF-18 | FC-OPS-1, FC-OPS-2, FC-EWS-1, FC-HIS-1 (and JMP-1, HISR-1, same VLAN) | FC-RLY-1 | tcp 8443 | HTTPS | Endpoint agent policy and definitions | On |   |
| DF-19 | FC-RLY-1 | Eastline update server 172.20.8.30 | tcp 8531, tcp 8443 | HTTPS | Pull updates and definitions | On |   |
| DF-20 | FC-RLY-1 | Eastline SIEM 172.20.8.40 | tcp 6514 | Syslog over TLS | Forward logs | On |   |
| DF-21 | FC-EWS-1 | FC-SW-1 to -4, FC-FW-A/B, FC-UPS-1/2, both BMCs | tcp 443, tcp 22 | HTTPS, SSH | Device management | On | SSH only on switches and firewalls |
| DF-22 | FC-HIS-1 | FC-SW-1 to -4, FC-UPS-1/2 | udp 161 | SNMPv3 | Health alarms to the operator display | On | Read only |
| DF-23 | FC-EWS-1 | FC1-PNL, FC2-PNL | tcp 443 | HTTPS | Panel project download and web admin | Off | Turn on for approved work only |
| DF-24 | FC-OPS-1, FC-OPS-2, FC-EWS-1 | FC-HIS-1 | tcp 445 | SMB 3 (encrypted) | Backup share | On |   |
| DF-25 | FC-EWS-1 | FC-CLK-1 | tcp 443 | HTTPS | Clock web page | On |   |

## NW-26-0417\_Network\_Drawing\_Rev2.pdf

[Open the file](inputs/NW-26-0417_Network_Drawing_Rev2.pdf) · PDF, 6 KB

```
VLAN 10  U1-CTRL  10.62.10.0/24
VLAN 20  U2-CTRL  10.62.20.0/24
VLAN 30  SUPV  10.62.30.0/24
VLAN 40  DMZ  10.62.40.0/24
VLAN 50  BOP  10.62.50.0/24  (Eastline devices, grey)
EASTLINE NETWORK (by Eastline)
FC-SW-1
Corwith NS-24
10.62.90.11
FC-SW-2
Corwith NS-24
10.62.90.12
FC-SW-3
Corwith NS-24
10.62.90.13
FC-SW-4
Corwith NS-24
10.62.90.14
FC1-TC-A
Corwith TC-400
10.62.10.11
FC1-TC-B
Corwith TC-400
10.62.10.12
FC1-PNL
Corwith TP-15
10.62.10.21
FC1-VIB
Norrland VM-16
10.62.10.31
p1
p2
p3
p4
sync fiber (DF-05)
FC2-TC-A
Corwith TC-400
10.62.20.11
FC2-TC-B
Corwith TC-400
10.62.20.12
FC2-PNL
Corwith TP-15
10.62.20.21
FC2-VIB
Norrland VM-16
10.62.20.31
p1
p2
p3
p4
sync fiber (DF-05)
FC-OPS-1
Box PC
10.62.30.11
FC-OPS-2
Box PC
10.62.30.12
FC-EWS-1
Workstation
10.62.30.15
FC-HIS-1
Rack server
10.62.30.20
FC-CLK-1
Tessera GC-2
10.62.30.5
p1
p2
p3
p4
p5
FC-JMP-1
Box PC
10.62.40.11
FC-HISR-1
Rack server
10.62.40.20
FC-RLY-1
Box PC
10.62.40.30
p1
p2
p3
FC-FGC-1
Existing skid PLC
10.62.50.11
FC-CEMS-1
Existing
10.62.50.15
FC-RTU-1
Existing
10.62.50.21
p9
p10
p11
p25
p25
p25
p26
p27
p25
FC-FW-A
Corwith EG-2
10.62.90.2
FC-FW-B
Corwith EG-2
10.62.90.3
HA
p24 inside A
p24 inside B
p22
p23
p21  VLAN 99 handoff 10.62.99.0/29
Remote access gateway
MFA for all remote users
172.20.8.15
Update server
WSUS and endpoint agent
172.20.8.30
SIEM
Log collector
172.20.8.40
Eastline plant firewall
O. Moretti
10.62.99.6  /  172.20.0.0/16
VLAN 90  MGMT  10.62.90.0/24  (not drawn as lines)
FC-FW pair shared gateway
.1
FC-FW-A
.2
FC-FW-B
.3
FC-SW-1 to -4
.11 to .14
FC-UPS-1  (SW-3 p7)
.31
FC-UPS-2  (SW-4 p5)
.32
FC-HIS-1-BMC  (SW-3 p6)
.41
FC-HISR-1-BMC  (SW-4 p4)
.42
The EG-2 pair is the gateway for every VLAN. Traffic between VLANs passes the firewall.
Blue = trunk.  Black = access.  Red = Eastline side, VLAN 99.  Orange dash = direct link, not switched.
p = switch port.  Grey box = Eastline owned.  Remote access key switch (desk) wires to DI1, both firewalls.
CORWITH CONTROLS, INC.   Fort Collins, CO
Eastline Generation Cooperative
Frenchman Creek Station, Units 1 and 2, Holyoke, CO
TC-400 control network, one-line
Job FS-26-0417      Drawn: L. Ryan      Not to scale
Dwg NW-26-0417
Sheet 1 of 1
Rev 2
2026-03-06
Rev 2  2026-03-06  DMZ split from BOP, 2/20 review comments in, frozen for build   LR
Rev 1  2026-02-09  FC-OPC-1 deleted   LR
Rev 0  2026-01-16  Issued for design review   LR
Addresses, ports and data flows are in NL-26-0417.
```

## Otis\_Berry\_Frenchman\_Creek\_crew\_notes.eml

[Open the file](inputs/Otis_Berry_Frenchman_Creek_crew_notes.eml) · email, 3 KB

```
From: Otis Berry <oberry@corwith-controls.com>
To: Priya Rogers <progers@corwith-controls.com>
Cc: Patrick Fuller <pfuller@corwith-controls.com>, Mei White <mwhite@corwith-controls.com>
Date: Tue, 10 Mar 2026 16:52:11 -0600
Subject: Frenchman Creek - what my crew needs out of the security guide

Priya,

You asked what we want from the security guide for FS-26-0417. Here it is.

WHO
- Me, site lead. Laptop FS-LT-118.
- Patrick Fuller, controls tech. He'll do most of the settings. Laptop FS-LT-131. Good with controllers and panels, OK with switches, hasn't done an EG-2 before.
- Bruce Pruitt and three electricians from Sagebrush Electric. They set cabinets, pull and land cable, no logons, no laptops.

WHEN
- Mon Mar 23 to Fri Apr 3   Staging in bay 6 here. Everything powered and wired together like the drawing, except the Eastline devices. The shop bench is not on our office network.
- Wed Apr 8                 Truck leaves.
- Mon Apr 13 to Wed Apr 15  Cabinets in, cable pulled and landed. Both units are down from Apr 10, locked out.
- Thu Apr 16, Fri Apr 17    Power up, check nothing moved in shipping.
- Mon Apr 20                Deepa Hollis walks it and signs (their Hold A). Oscar Moretti turns on the Eastline drop after that.
- Tue Apr 21 to Fri Apr 24  Tie in fuel gas compressor, CEMS and RTU. Loop checks.
- Mon Apr 27                Unit 1 first fire and sync, if Deepa has signed Hold B.
- Tue Apr 28                Unit 2 same.
- Thu Apr 30                Handover, Hold C. Home.

I want as much of the settings as possible done in bay 6. At site there's no internet for us and the cell signal is poor, so if it isn't in the guide or on the kit drive we don't have it. Kit drive has firmware, the Windows baseline, CwCert, the image tool and Eastline's endpoint agent installer (Deepa sent that Mar 6). Sealed password list is coming to me by Mar 20.

WHAT WENT WRONG WITH THE LAST ONE
The Kiowa guide was 41 pages and half of it was about why security matters. It said "harden the switches per best practice" and "disable unnecessary services". Patrick had to call in to find out which ones. We also did the security pages on four controllers and THEN did the firmware, and did it all over again.

WHAT I'D LIKE
1. In the order we do the work, start to finish. Who does it, what to set, what we should see when it's right.
2. Actual values. Port numbers, addresses, which box to untick.
3. Where we have to stop and wait for somebody.
4. A sign-off sheet that goes device by device, since that's how we walk the job. Letter paper, room for initials and date. Deepa signs the same sheet.
5. One page I can hand to Bruce for his guys. Just what they need. They don't get the rest of it.
6. What to do when it stops working after we lock it down. At Kiowa somebody put in an allow-everything rule at 9 pm to get the HMI back and it was still there at handover.
7. What we say when somebody wants to plug in a laptop or have a port opened. It happens every job.

If the part we work from is over 15 pages or so, not counting the tables at the back, they'll quit reading it.

Otis

Otis Berry
Field Service Lead, Turbine Controls
Corwith Controls, Inc., Fort Collins
```

## PSB-2026-03\_TC-400\_TP-15\_Bulletin.pdf

[Open the file](inputs/PSB-2026-03_TC-400_TP-15_Bulletin.pdf) · PDF, 4 KB

```
Corwith Controls, Inc.   PSB-2026-03
Product Security Bulletin
Issued 17 Feb 2026   Contact: M. White, Product Security
Page 1
Product Security Bulletin PSB-2026-03
ToolLink logon bypass in TC-400, and VNC without password in TP-15
Issued 17 February 2026. Severity: Critical for TC-400, High for TP-15.
What is wrong
TC-400. Firmware 5.0.0 to 5.4.1. Someone who can reach the ToolLink legacy port (tcp 44300) can open a
programming session without a valid logon and change control logic. Turning ToolLink legacy off removes the way
in, but the fault stays in the firmware and comes back if the port is ever turned on again.
TP-15. Firmware 3.0.0 to 3.1.0. The VNC service accepts a connection with a blank password when one has been
set on the panel. It allows view and touch.
What to do
Product
Affected
Fixed in
File
TC-400
5.0.0 to 5.4.1
5.4.2
tc400_5.4.2.cwf
TP-15
3.0.0 to 3.1.0
3.1.1
tp15_3.1.1.cwp
Update before the equipment goes on any network outside the build shop. NS-24 and EG-2 are not affected.
Check the file first
SHA-256 from Get-FileHash on the kit laptop has to match. The controller and panel also refuse an unsigned
file.
tc400_5.4.2.cwf
  662208cd76bfac02885c6f536375aecae499bb9e40bd61021220a9a5607e3114
tp15_3.1.1.cwp
  dc22a38e3d70aa82fb12aa7f84666731d8c10671d03714507130f06a0d94e80a
Installing on a redundant pair
1. Unit shut down. Front key to PROG on both channels. Take a ToolLink backup of each channel.
2. Update channel B through its SVC port: System > Firmware > Upload. About 12 minutes. Wait for steady
green.
3. Update channel A the same way. The two channels will show SYNC MISMATCH until both are on the same
version. That is expected.
4. Check System > About shows 5.4.2 on both, and the SYNC light is green on both.
5. Update the panel after the controllers: gear icon > System > Firmware, from the kit USB drive. About 8 minutes.
A 3.0.x panel cannot use the encrypted OPC UA policies on a 5.4 controller.
An update from 5.3.x returns the Security, Comms and System pages to factory settings. Do the update before any
security setup, or the setup will be lost. The same is true for the Network and Access pages on a panel coming
from 3.0.x.
Once updated, a TC-400 will not accept firmware older than 5.4.0.
Revision
Rev A, 17 Feb 2026. First issue.
```

## PSR-400\_RevF\_Ports\_Services\_Accounts.pdf

[Open the file](inputs/PSR-400_RevF_Ports_Services_Accounts.pdf) · PDF, 21 KB

```
--- page 1 of 6 ---
Corwith Controls, Inc.   PSR-400 Rev F
Ports, Services and Accounts
24 Feb 2026   Owner: M. White, Product Security   Confidential, customers under NDA
Page 1
TC-400 Platform: Ports, Services, Accounts and Security
Settings
PSR-400 Rev F, 24 February 2026. Covers TC-400 firmware 5.4.x, TP-15 firmware 3.1.x, NS-24 4.6.x, EG-2 7.2.x,
Windows image 2026.02 and baseline package WB-2026.1.
This sheet says what each product does out of the box and what it can be set to. It does not say what a given job
needs. Take that from the job's data flow list and the customer's requirements.
1 TC-400 controller
1.1 Getting in
Plug the laptop into the front service port, marked SVC. Set the laptop to 192.168.250.10 / 255.255.255.0 and
browse to https://192.168.250.1. The SVC port is not connected to the two network ports inside the controller. The
security pages (HTTPS, tcp 443) answer on SVC only and cannot be turned off there. Fit the port lock from the
accessory bag when finished.
The front key has two positions. PROG allows downloads and changes on the security pages. RUN refuses both,
over any connection. The key comes out in either position.
Security settings, certificates and accounts are not copied between channel A and channel B. Set each one.
Saving a page under Security restarts that channel, so the unit has to be shut down. The one exception is Security
> Accounts, which can be saved with the unit running, key in PROG.
Table 1. TC-400 services on the network ports
Service
Port
From factory
What it is for
Where to set it
Web diagnostics
tcp 80
On
Read-only status pages, no logon. Nothing
else in the platform uses it.
Security > Services >
Web
FTP server
tcp 21
On
Trend file pickup. ToolLink has done this
since 5.2.
Security > Services >
FTP
Telnet
tcp 23
On
Boot messages
Security > Services >
Telnet
SSH
tcp 22
Off
Factory repair only
Security > Services >
SSH
Modbus TCP
server
tcp 502
On
Lets outside Modbus masters read and write
controller tags. The controller does not need
this to be a master itself and poll other
devices.
Security > Services >
Modbus server
OPC UA server
tcp 4840
On, all policies
allowed,
anonymous allowed
TP-15, operator stations, historian
Security > OPC UA
DNP3 outstation
tcp 20000
Off
Dispatch RTU. Has an allowed-master list, 4
addresses. Empty list means any master.
Comms > DNP3
ToolLink (legacy)
tcp 44300
On
Programming, clear text
Security > ToolLink >
Legacy
ToolLink Secure
tcp 44310
Off until a certificate
is loaded
Programming and backup, TLS
Security > ToolLink >
Secure
SNMP v1/v2c
udp 161
On, community
'public'
Status polling. No v3 on this product.
Security > Services >
SNMP
Discovery (mDNS)
udp 5353
On
Lets ToolLink find controllers on its own
subnet. ToolLink also takes a typed IP
address.
Security > Services >
Discovery
NTP client
none open
Off
Time
System > Time
Syslog client
none open
Off
Sends security events. TLS or plain.
System > Logging

--- page 2 of 6 ---
Corwith Controls, Inc.   PSR-400 Rev F
Ports, Services and Accounts
24 Feb 2026   Owner: M. White, Product Security   Confidential, customers under NDA
Page 2
1.2 Order that works
1. Firmware. Going from 5.3.x to 5.4.x puts every page under Security, Comms and System back to factory.
Addresses and control logic are kept.
2. Time. A certificate is refused if the controller's clock is earlier than the certificate's start date.
3. Device certificate and the job CA certificate (section 7).
4. ToolLink Secure on, test it from the engineering workstation, then ToolLink legacy off. If it is done the other way
round, the only way back is the SVC port.
5. Accounts, then the remaining services.
6. OPC UA policies last, once the panel, operator stations and historian have certificates.
1.3 OPC UA
Four endpoint policies can be ticked: None, Basic256Sha256 Sign, Basic256Sha256 Sign and Encrypt,
Aes256-Sha256-RsaPss Sign and Encrypt. The TP-15, the operator station software and the historian all use
Basic256Sha256 Sign and Encrypt. Clear 'Allow anonymous'. The first time each client connects, its certificate
lands in Security > OPC UA > Rejected. Check the name, then move it to Trusted. The client reconnects within a
minute and the padlock shows closed on the client's status bar.
2 TP-15 touch panel
Settings are under the gear icon, supervisor PIN. Web admin is at https://(panel address).
Table 2. TP-15 services
Service
Port
From factory
What it is for
Where to set it
HTTPS
tcp 443
On
Project download and web admin
Cannot be turned off
HTTP
tcp 80
On
Sends the browser to HTTPS
Network > Services
VNC
tcp 5900
On
Viewing the panel screen from another PC
Network > Services
FTP
tcp 21
On
Project download, TP-12 and older
Network > Services
USB host port
n/a
On
Project load from USB drive
System > USB
NTP client
none open
Off
Time
System > Time
Syslog client
none open
Off
Logs, udp 514 only
System > Logging
Return to view-only
n/a
Never
Drops the panel back to view-only after a set
time
Access > Timeout
OPC UA client policy
n/a
None
Must match what the controller allows
Data source > Security
The emergency stop is hardwired. Panel access settings do not affect it.
3 NS-24 managed switch
24 copper ports (1 to 24) and 4 SFP ports (25 to 28). As shipped, every port is on and in VLAN 1. Set up by web
page or by SSH command line.

--- page 3 of 6 ---
Corwith Controls, Inc.   PSR-400 Rev F
Ports, Services and Accounts
24 Feb 2026   Owner: M. White, Product Security   Confidential, customers under NDA
Page 3
Table 3. NS-24 services
Service
Port
From factory
Where to set it (web)
HTTP / Telnet
tcp 80 / tcp 23
On
Admin > Access
HTTPS / SSH
tcp 443 / tcp 22
On
Admin > Access. Can be limited to a list of
source addresses.
SNMP v1/v2c
udp 161
On, 'public' and 'private'
Admin > SNMP
SNMPv3
udp 161
Off
Admin > SNMP. SHA-256 with AES-128 or
AES-256.
DHCP server
udp 67
On, VLAN 1
Admin > DHCP
LLDP
layer 2
On, all ports
Ports > LLDP
NTP and TLS syslog clients
none open
Off
Admin > Time, Admin > Logging
Port commands follow the usual style. Example for an access port locked to the one device plugged into it, and for
a range of unused ports:
interface 1
  description FCx-TC-A
  switchport mode access
  switchport access vlan 10
  port-security maximum 1
  port-security mac-address sticky
  port-security violation restrict     (drops and logs; 'shutdown' turns the port off)
  bpduguard enable
interface range 5-24
  switchport access vlan 999
  shutdown
write memory
Trunks: switchport mode trunk, switchport trunk native vlan 998, switchport trunk
allowed vlan 10,90. Check with show interfaces status, show port-security and show
interfaces trunk. If a device is swapped, clear the old address with clear port-security sticky
interface N or the new one will not talk.
4 EG-2 firewall
Set up at https://(address) on the MGMT network, or at the front SVC port at 192.168.251.1. Firewall A copies its
settings to B over the HA link within about 30 seconds.
• Rule fields: number, name, source zone, source address, destination zone, destination address, service,
action, log, inspection, on/off, comment. One rule can hold several zones, addresses and services. Each VLAN
is a zone.
• Rules are read from the top and the first match wins. Replies to an allowed connection are let back automatically
and need no rule.
• Factory rules: rule 1 'LAN-to-any allow' and rule 2 'EG Cloud allow' (outbound tcp 443 to Corwith's cloud
portal). EG Cloud also has its own switch under System > Cloud, on from the factory.
• The built-in deny at the bottom does not log. Add your own deny-all with logging on as the last rule.
• Traffic the firewall starts itself (its own NTP and syslog) does not go through the rule table.
• To reach the firewall's own web page or SSH from another zone takes a rule and an entry in System > Trusted
hosts.
• Switch input DI1. Tick 'Follow DI1' on a rule and it is on only while the contact is closed. Opening the contact
also drops sessions already running on that rule. Output DO1 lights a lamp while any of those rules is on. Set it
under System > Switch input. Both firewalls have to be wired, since only the setting is copied.

--- page 4 of 6 ---
Corwith Controls, Inc.   PSR-400 Rev F
Ports, Services and Accounts
24 Feb 2026   Owner: M. White, Product Security   Confidential, customers under NDA
Page 4
• Ping between zones is dropped unless there is a rule for it. A failed ping across zones is normal and does not
mean the path is bad. Use Monitor > Sessions and Monitor > Denied instead.
• Inspection (industrial signature set) is off from the factory and is picked per rule: Off, Detect, Prevent. Detect
logs and lets traffic through. Prevent can drop it.
Table 4. EG-2 services on its own addresses
Service
Port
From factory
Where to set it
HTTPS / SSH
tcp 443 / tcp 22
On, every address
System > Admin access. Tick which
of the firewall's addresses answer.
HTTP
tcp 80
On, every address
System > Admin access
SNMP
udp 161
Off
System > SNMP
NTP and TLS syslog clients
none open
Off
System > Time, Log > Remote
5 Windows hosts and baseline WB-2026.1
All hosts are in a workgroup, no domain. Run as administrator from the kit drive, then restart:
Set-CwBaseline.ps1 -Role OPS | EWS | HIS | HISR | JMP | RLY
Test-CwBaseline.ps1 -Report C:\CwBaseline\report.html
Table 5. What the script does and leaves for you
Done by the script
Left for you
Windows Firewall on, inbound blocked except the role's own
ports (Table 6)
Remote Desktop is left on for every role, with network level
authentication. Turn it off where the job does not use it: Settings
> System > Remote Desktop
SMB 1, LLMNR, NetBIOS and Print Spooler off. SMB encryption
on.
Accounts. The script makes none and removes none.
Password length 15, lockout 5 tries / 30 minutes
Lockout exemption for an auto-logon operator account: add it to
local group CwNoLockout
Screen lock 15 minutes. Switch -NoScreenLock skips it.
BitLocker: manage-bde -on C: -RecoveryPassword
USB storage blocked. -AllowUsbSerial lets listed drives in.
UEFI password, boot from USB off, Wi-Fi and Bluetooth off (box
PCs and the workstation ship with a radio card)
Application allow list loaded in audit mode: logs, does not block
Switch to blocking with Set-CwBaseline.ps1
-EnforceAllowList after the software has been exercised.
Read C:\CwBaseline\audit.csv first and add any program that
belongs.
Security audit policy, 1 GB security log
Logon banner text, NTP server, TLS log agent target, update
server address, endpoint agent install
Table 6. Ports the script opens, by role
Role
Inbound ports opened
OPS
none, apart from Remote Desktop
EWS
none, apart from Remote Desktop
HIS
tcp 445
HISR
tcp 443, tcp 5461
JMP
none, apart from Remote Desktop
RLY
tcp 6514, udp 514, tcp 8531, tcp 8443

--- page 5 of 6 ---
Corwith Controls, Inc.   PSR-400 Rev F
Ports, Services and Accounts
24 Feb 2026   Owner: M. White, Product Security   Confidential, customers under NDA
Page 5
6 Other devices we supply
Table 7. Vibration monitor, clock, UPS card, BMC
Device
From factory
Notes
Norrland VM-16 vibration
monitor
HTTP tcp 80 on. Modbus TCP 502 on,
any master.
Set up with VM-Config over the USB cable: Network > Web
server, Network > Modbus masters (list of 4), Network >
Syslog (udp). The web page has no HTTPS. Relay trips to
the controller are hardwired and do not depend on the
network.
Tessera GC-2 GPS clock
HTTP 80, HTTPS 443, Telnet 23,
SNMP v2c on 161, NTP 123 all on
Services page. HTTPS and NTP can stay while the rest go
off. In the shop with no antenna, type the time in and clients
will accept it.
Kestrel UPS network card
HTTP 80, HTTPS 443, Telnet 23,
SNMP v1 on 161 all on. SNMPv3 off.
Configuration > Network. SNMPv3 SHA / AES-128.
Server BMC
HTTPS 443, SSH 22, IPMI udp 623,
SNMP v2c on 161 all on
iSettings > Services. HTTPS can stay while the rest go off.
Table 8. Factory accounts
Device
Accounts as shipped
What can be done with them
TC-400
admin, operator, fieldsvc
admin and operator can be deleted once another admin
exists. fieldsvc cannot be deleted, but it can be disabled.
TP-15
webadmin; supervisor PIN 1111;
operator PIN 0000
Password and PINs can be changed. Names are fixed.
NS-24
admin
Can be deleted once another admin exists
EG-2
admin, cloudsvc
admin can be deleted once another admin exists.
cloudsvc goes when EG Cloud is off.
Windows hosts
CwAdmin, CwOper
Can be deleted. Built-in Administrator and Guest are
already disabled.
Historian software (HIS-1,
HISR-1)
histadmin
Can be disabled once a named admin exists
VM-16
ADMIN
Password can be changed. One account only.
GC-2
admin
Password can be changed. One account only.
UPS card
device
Can be deleted once another admin exists
Server BMC
root
Can be disabled once another admin exists
Factory passwords are on the card in each crate and in the public manuals. Treat them as known to everyone.
Table 9. Limits
Device
Longest password
Named
accounts
Logs over TLS
NTP client
Logon
banner
TC-400
32
Yes
Yes
Yes
Yes
TP-15
Web 32, PIN 8 digits
No
No, udp 514
Yes
No
NS-24
64
Yes
Yes
Yes
Yes
EG-2
64
Yes
Yes
Yes
Yes
Windows hosts
over 64
Yes
Yes, with log agent
Yes
Yes
VM-16
8
No
No, udp 514
No, set hourly by the
TC-400
No
GC-2
12
No
No, udp 514
It is the source
No
UPS card
16
Yes
No, udp 514
Yes
No
Server BMC
20
Yes
Yes
Yes
Yes

--- page 6 of 6 ---
Corwith Controls, Inc.   PSR-400 Rev F
Ports, Services and Accounts
24 Feb 2026   Owner: M. White, Product Security   Confidential, customers under NDA
Page 6
7 Certificates
Each job has its own certificate authority (CA), made on the engineering workstation with CwCert. Certificates are
RSA 3072 and last 3 years unless told otherwise. Use the host name and IP address as the subject names.
CwCert new-ca -job FS-26-0417
CwCert issue -host FCx-TC-A -ip 10.62.x.11 -out E:\certs
CwCert list -expiry
These need one: each TC-400 channel, TP-15, NS-24, EG-2, operator stations, engineering workstation, historian,
replica and relay. UPS cards, BMCs and the clock keep their own self-made certificate. All devices that check
certificates need the CA certificate loaded, never the CA key.
After the last certificate is issued, run CwCert export-ca to an encrypted drive for the customer, then CwCert
remove-ca-key on the workstation.
8 Checking what is open
Use the kit laptop (nmap 7.95) on a temporary access port in the same VLAN as the target, so the firewall is not in
the way. Put the switch port back to VLAN 999 and shut it when done.
nmap -sT -p 1-65535 --max-rate 200 10.62.x.11
nmap -sU -p 67,69,123,161,514,623,5353 --max-rate 50 10.62.x.11
About 6 minutes per address for the first line. Never scan with a unit running or on turning gear under
controller control. A scan can load a TC-400 enough to force a switchover. Both channels have been known to
drop out when scanned together. Scan one channel at a time.
For backups: ToolLink > Backup for controllers (about 4 minutes each), web admin > Export for panels, switches
and firewalls, and the Windows image tool on the kit drive for hosts (about 25 minutes each).
9 Things that look like faults after hardening
You see
Usual reason
Put it right
Panel or operator station shows
BadSecurityPolicyRejected
Client is still set to policy None
Set the client to Basic256Sha256 Sign and
Encrypt
BadSecurityChecksFailed
Client certificate is sitting in Rejected
Check the name, move it to Trusted
BadCertificateTimeInvalid
Clock wrong on one end
Fix time, then retry
Device dead after a swap, link light on
Switch port is locked to the old MAC
address
Clear the sticky address on that port
Ping fails between VLANs
Firewall drops ping
Normal. Look in Monitor > Denied for the
real traffic.
ToolLink finds no controllers
Discovery is off, or the rule is off
Type in the address. Check the rule is on.
Application will not start after allow list is
enforced
Not on the list
Look in audit.csv, add it, do not turn the list
off
```

## SIG\_Template\_Rev4.docx

[Open the file](inputs/SIG_Template_Rev4.docx) · Word document, 38 KB

\[Customer, station and units\]

| **Document**   | **Job**        | **Product**           | **Customer contact for security** |
|----------------|----------------|-----------------------|-----------------------------------|
| SIG-\[number\] | \[job number\] | \[product and units\] | \[name, title\]                   |

| **Rev** | **Date** | **By** | **Checked** | **Change** |
|---------|----------|--------|-------------|------------|
|         |          |        |             |            |
|         |          |        |             |            |

#### Scope and who does what

What is covered, what is not, and the people on the job. Half a page.

#### Before you start

Kit, files, documents and paperwork that have to be in hand.

#### \[Work stage\]

One heading for each stage of the job, in the order it is done. Use the step table.

| **Step** | **Do this** | **Set to** | **You should see** | **By** |
|----------|-------------|------------|--------------------|--------|
| 1.1      |             |            |                    |        |
| 1.2      |             |            |                    |        |

WARNING Someone could be hurt.

CAUTION Equipment could trip, be damaged or lose its settings.

HOLD POINT Stop. Name who releases it and what they need to see.

#### If something stops working

What to check and what not to do.

#### Appendices

Tables and forms. Start each one on a new page.
