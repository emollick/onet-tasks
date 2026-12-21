# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Stavig\_26-0418\_Implementation\_Workbook.xlsx

[Open the file](output/Stavig_26-0418_Implementation_Workbook.xlsx) · Excel workbook, 84 KB

**Sheet: Summary**

| Stavig Institute BAS network: implementation workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0418. Interbay Mechanical &amp; Controls. 17 July 2026. Goes with the secure implementation guide and the memo to Terrence Warren. |   |   |   |   |   |   |
| Active devices, counted from the Devices sheet | ADM | LTW | CUP | CMB | CTW | Total |
| Convert to BACnet/SC in 2026 | 38 | 61 | 14 | 30 | 21 | 164 |
| Primary hub (CUP-MX-01) | 0 | 0 | 1 | 0 | 0 | 1 |
| Server and failover hub (ADM-SRV-01) | 1 | 0 | 0 | 0 | 0 | 1 |
| BACnet/SC in April 2027 (CMB-LAB-007 to -011) | 0 | 0 | 0 | 5 | 0 | 5 |
| On BACnet/SC when finished | 39 | 61 | 15 | 35 | 21 | 171 |
| Smoke control, stays | 0 | 10 | 0 | 0 | 0 | 10 |
| VC-20, stays | 6 | 0 | 3 | 0 | 0 | 9 |
| Other makes at CUP, stay | 0 | 0 | 8 | 0 | 0 | 8 |
| Stay in OT-LEGACY | 6 | 10 | 11 | 0 | 0 | 27 |
| Ethernet devices | 45 | 71 | 26 | 35 | 21 | 198 |
| MS/TP devices, on trunks | 14 | 24 | 8 | 9 | 9 | 64 |
| All active devices | 59 | 95 | 34 | 44 | 30 | 262 |
| Nodes on the hub at the end of 2026 |   |   |   |   |   | 166 |
| Hub limit to plan to (80% of 250, MX-460) |   |   |   |   |   | 200 |
| Departures from Exhibit F (details in the memo) | Devices | Requirement | Ends |   |   |   |
| D-01  Smoke control stays as listed | 10 | F-3.1 and others | 23 Jul 2027 |   |   |   |
| D-02  VC-20s stay on BACnet/IP | 9 | F-3.1 and others | 23 Jul 2027 |   |   |   |
| D-03  Other makes at CUP stay as they are | 8 | F-3.1 and others | 23 Jul 2027 |   |   |   |
| D-04  CMB-LAB-007 to -011 stay on BACnet/IP until April 2027 | 5 | F-3.1 | 18 Apr 2027 |   |   |   |
| D-05  MS/TP trunks cannot be encrypted | 64 | F-3.1 | 23 Jul 2027 |   |   |   |
| D-06  CUP-MX-01 has a port in two zones | 1 | F-2.1, F-2.2 | 23 Jul 2027 |   |   |   |
| D-07  460-day certificates in CTW | 21 | F-5.2 | 23 Jul 2027 |   |   |   |
| D-08  More than one MAC on a port with a run | 177 | F-4.2 | 23 Jul 2027 |   |   |   |
| D-09  Block list in place of revocation checking; none for the hubs | 2 | F-5.5 | 23 Jul 2027 |   |   |   |
| D-10  Security fixes wait for the restart window: CMB, CTW, CUP | 70 | F-7.2 | 23 Jul 2027 |   |   |   |
| A device can be under more than one departure, so these do not add up to 262. D-08 covers 40 switch ports. |   |   |   |   |   |   |
| Other totals | Count |   |   |   |   |   |
| New cables | 10 |   |   |   |   |   |
| BAS switch ports set | 62 |   |   |   |   |   |
| Ports carrying more than one controller | 40 |   |   |   |   |   |
| Unused switch ports shut | 50 |   |   |   |   |   |
| Firewall rules | 50 |   |   |   |   |   |
| of which permanent | 37 |   |   |   |   |   |
| of which with an end date | 13 |   |   |   |   |   |
| Certificates to issue in 2026 (166 nodes and 4 spares) | 170 |   |   |   |   |   |
| Certificates to issue in 2027 | 210 |   |   |   |   |   |
| What we assumed |   |   |   |   |   |   |
| Gateways are the first address in each subnet: 10.41.0.1 and 10.42.0.1. Exhibit F does not give them. Institute network group to confirm by Mon 3 Aug. |   |   |   |   |   |   |
| The firewall starts denying traffic to and from VLAN 40 on Mon 3 Aug, when the zones go live. |   |   |   |   |   |   |
| Business days are counted from the day after a request arrives, and Labor Day (Mon 7 Sep 2026) and Mon 5 Jul 2027 are holidays. |   |   |   |   |   |   |
| Addresses after .20 run in register order. CMB starts at 10.41.2.50 so CUP has room to grow. |   |   |   |   |   |   |

**Sheet: Devices**

| Every active device: what happens, where it ends up, when |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the register dated 8 July 2026. 198 devices on Ethernet and 64 on MS/TP trunks. Blue: the two hubs. Amber: stays in OT-LEGACY, or on a trunk. "In final place" is the night the device joins BACnet/SC or, if it stays, the night its run and password are finished. CMB-LAB-007 to -011 stay in … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Bldg | Link | Location | Serves | Make | Model | Group | What happens to it | Firmware now | Firmware after | Round 1 (firmware) | In final place | Talks by, at the end | Zone at the end | VLAN |
| ADM-SRV-01 | ADM | IP | Basement data ctr | BAS server sdc-bas01 (VM) | Corvane | M5 Server | Server and failover hub | Upgrade to 5.2.4. Moves to OT-SERVERS. Becomes the failover hub | 5.1.3 | 5.2.4 | 2026-08-20 | 2026-08-20 | BACnet/SC | OT-SERVERS | 42 |
| ADM-MX-01 | ADM | IP | Basement elec rm B104 | Supervisor; MS/TP trunks 2101, 2102 | Corvane | MX-220 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.8 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-001 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 158 | Corvane | VC-20 | VC-20 | Stay on BACnet/IP. New password, on a run of VC-20s only. Cannot be upgraded | 3.7.1 | 3.7.1 |   | 2026-08-24 | BACnet/IP | OT-LEGACY | 40 |
| ADM-VAV-002 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 175 | Corvane | VC-20 | VC-20 | Stay on BACnet/IP. New password, on a run of VC-20s only. Cannot be upgraded | 3.7.1 | 3.7.1 |   | 2026-08-24 | BACnet/IP | OT-LEGACY | 40 |
| ADM-VAV-003 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 175 | Corvane | VC-20 | VC-20 | Stay on BACnet/IP. New password, on a run of VC-20s only. Cannot be upgraded | 3.7.1 | 3.7.1 |   | 2026-08-24 | BACnet/IP | OT-LEGACY | 40 |
| ADM-VAV-004 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 172 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-005 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 178 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-006 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 128 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-007 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 126 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-008 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 121 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-009 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 111 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-010 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 159 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-011 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 131 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.1.3 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-012 | ADM | IP | Flr 1 ceiling | VAV w/ reheat, rm 126 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-AHC-001 | ADM | IP | Flr 1 mech rm | AHU-1 lobby and auditorium | Corvane | AC-80 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-26 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-013 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 251 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-014 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 253 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-015 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 219 | Corvane | VC-20 | VC-20 | Stay on BACnet/IP. New password, on a run of VC-20s only. Cannot be upgraded | 3.7.1 | 3.7.1 |   | 2026-08-24 | BACnet/IP | OT-LEGACY | 40 |
| ADM-VAV-016 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 263 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-017 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 215 | Corvane | VC-20 | VC-20 | Stay on BACnet/IP. New password, on a run of VC-20s only. Cannot be upgraded | 3.7.1 | 3.7.1 |   | 2026-08-24 | BACnet/IP | OT-LEGACY | 40 |
| ADM-VAV-018 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 265 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.1.3 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-019 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 257 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-020 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 272 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.1.3 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-021 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 257 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-022 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 220 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-023 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 242 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.1.3 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-024 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 220 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-025 | ADM | IP | Flr 2 ceiling | VAV w/ reheat, rm 230 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-AHC-002 | ADM | IP | Flr 2 mech rm | AHU-2 offices | Corvane | AC-80 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-13 | 2026-08-25 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-026 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 374 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-027 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 357 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-028 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 332 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-029 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 377 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.1.3 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-030 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 364 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.1.3 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-031 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 347 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-032 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 322 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-033 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 311 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.1.3 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-034 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 353 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-035 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 372 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.1.3 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-036 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 373 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-037 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 337 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-038 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 334 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-039 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 358 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.1.3 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| ADM-VAV-040 | ADM | IP | Flr 3 ceiling | VAV w/ reheat, rm 340 | Corvane | VC-20 | VC-20 | Stay on BACnet/IP. New password, on a run of VC-20s only. Cannot be upgraded | 3.7.1 | 3.7.1 |   | 2026-08-24 | BACnet/IP | OT-LEGACY | 40 |
| ADM-AHC-003 | ADM | IP | Flr 3 mech rm | AHU-3 dry labs | Corvane | AC-80 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-08-12 | 2026-08-24 | BACnet/SC | OT-SECURE | 41 |
| LTW-MX-01 | LTW | IP | Flr 1 fire control rm | Supervisor, smoke control | Corvane | MX-460/SM | Smoke control | Leave at listed firmware and settings. New password only | 4.8.3 | 4.8.3 |   | 2026-09-14 | BACnet/IP | OT-LEGACY | 40 |
| LTW-FSCS-01 | LTW | IP | Flr 1 fire control rm | Firefighters' smoke control station gateway | Corvane | FP-12 | Smoke control | Leave at listed firmware and settings. New password only | 2.6.0 | 2.6.0 |   | 2026-09-14 | BACnet/IP | OT-LEGACY | 40 |
| LTW-MX-02 | LTW | IP | Flr 1 elec rm 108 | Supervisor; MS/TP trunks 2111, 2112, 2113 | Corvane | MX-220 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-09-15 | 2026-09-21 | BACnet/SC | OT-SECURE | 41 |
| LTW-VAV-001 | LTW | IP | Flr 1 ceiling | VAV w/ reheat, rm 152 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-09-15 | 2026-09-23 | BACnet/SC | OT-SECURE | 41 |
| LTW-VAV-002 | LTW | IP | Flr 1 ceiling | VAV w/ reheat, rm 172 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-09-15 | 2026-09-23 | BACnet/SC | OT-SECURE | 41 |
| LTW-VAV-003 | LTW | IP | Flr 1 ceiling | VAV w/ reheat, rm 161 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-09-15 | 2026-09-23 | BACnet/SC | OT-SECURE | 41 |
| LTW-VAV-004 | LTW | IP | Flr 1 ceiling | VAV w/ reheat, rm 154 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-09-15 | 2026-09-23 | BACnet/SC | OT-SECURE | 41 |
| LTW-VAV-005 | LTW | IP | Flr 1 ceiling | VAV w/ reheat, rm 138 | Corvane | VC-40 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-09-15 | 2026-09-23 | BACnet/SC | OT-SECURE | 41 |
| LTW-AHC-001 | LTW | IP | Flr 1 mech rm | AHU-11 lobby | Corvane | AC-80 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 5.0.4 | 5.2.4 | 2026-09-15 | 2026-09-23 | BACnet/SC | OT-SECURE | 41 |
| LTW-AHC-002 | LTW | IP | Flr 1 mech rm | EF-11 loading dock | Corvane | AC-80 | Convert to SC | Upgrade to 5.2.4, convert to BACnet/SC, turn BACnet/IP off | 4.9.6 | 5.2.4 | 2026-09-15 | 2026-09-23 | BACnet/SC | OT-SECURE | 41 |
| LTW-SMK-001 | LTW | IP | Flr 3 mech rm | Flr 1-4 zone smoke dampers, east | Corvane | AC-80/SM | Smoke control | Leave at listed firmware and settings. New password only | 4.8.3 | 4.8.3 |   | 2026-09-14 | BACnet/IP | OT-LEGACY | 40 |
| LTW-SMK-002 | LTW | IP | Flr 3 mech rm | Flr 1-4 zone smoke dampers, west | Corvane | AC-80/SM | Smoke control | Leave at listed firmware and settings. New password only | 4.8.3 | 4.8.3 |   | 2026-09-14 | BACnet/IP | OT-LEGACY | 40 |

… (205 more rows and more columns in the original file)

**Sheet: Spares and removed**

| Register lines that are not active: 4 spares and 3 removed |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| These 7 lines are not counted in the 262 active devices. 205 lines on the register's IP sheet less these 7 leaves 198. |   |   |   |   |   |   |   |   |
| Tag | Bldg | Model | Firmware | MAC | Status | Register note | What happens | Date |
| ADM-VAV-016X | ADM | VC-20 | 3.7.1 | 00:1E:C9:2A:1E:5C | Removed | Replaced by VC-40 Feb 2025 | Gone. No action. Remove from the as-left register |   |
| ADM-VAV-022X | ADM | VC-20 | 3.7.1 | 00:1E:C9:2A:1E:64 | Removed | Replaced by VC-40 Feb 2025 | Gone. No action. Remove from the as-left register |   |
| CMB-LAB-009X | CMB | LC-24 | 5.0.4 | 00:1E:C9:2A:1E:68 | Removed | Failed output card, swapped 12 Mar 2026. Sent to shop, no return record | Missing. It never held a certificate, so there is none to revoke. It does hold the shared service password, which is why every password on site changes. If it turns up, factory reset it before anything else |   |
| SPARE-VC40-1 | CUP | VC-40 | 4.9.6 | 00:1E:C9:2A:1E:7B | Spare | New in box, plant cage | Upgrade to 5.2.4 and make a key on the practice day. Gets its own certificate (batch 3), then back to the locked cage as a ready replacement | 2026-08-11 |
| SPARE-VC40-2 | CUP | VC-40 | 4.9.6 | 00:1E:C9:2A:1E:8B | Spare | New in box, plant cage | Upgrade to 5.2.4 and make a key on the practice day. Gets its own certificate (batch 3), then back to the locked cage as a ready replacement | 2026-08-11 |
| SPARE-VC40-3 | CUP | VC-40 | 4.9.6 | 00:1E:C9:2A:1E:95 | Spare | New in box, plant cage | Upgrade to 5.2.4 and make a key on the practice day. Gets its own certificate (batch 3), then back to the locked cage as a ready replacement | 2026-08-11 |
| SPARE-AC80-1 | CUP | AC-80 | 4.9.6 | 00:1E:C9:2A:1E:9E | Spare | New in box, plant cage | Upgrade to 5.2.4 and make a key on the practice day. Gets its own certificate (batch 3), then back to the locked cage as a ready replacement | 2026-08-11 |

**Sheet: Cabling**

| Cabling changes: 10 new cables, 2 removals |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Pull and label new cables by day before the date shown, and leave them unconnected. Connect on the date, inside the restart hours for the building. Cables named under "Unplug" come out completely; do not leave them hanging in a second port. Ports at the new ends are already in VLAN 40, so each … |   |   |   |   |   |   |   |   |
| No. | Bldg | Work | From | To | Why | Unplug | Date | How you know it worked |
| C1 | ADM | New cable | adm-01-sw1 Gi1/0/1 | ADM-VAV-004 | Takes the three VC-40s off the VC-20 run | Cable ADM-VAV-003 to ADM-VAV-004 | 2026-08-24 | All controllers on both runs answer at their old addresses |
| C2 | ADM | New cable | adm-02-sw1 Gi1/0/16 | ADM-VAV-015 | New VC-20 run, stays in VLAN 40 | Cable ADM-VAV-014 to ADM-VAV-015 | 2026-08-24 | All controllers on both runs answer at their old addresses |
| C3 | ADM | New cable | ADM-VAV-014 | ADM-VAV-016 | VC-40 run goes round the VC-20 | Cable ADM-VAV-015 to ADM-VAV-016 | 2026-08-24 | All controllers on both runs answer at their old addresses |
| C4 | ADM | New cable | ADM-VAV-015 | ADM-VAV-017 | Second VC-20 on the new VC-20 run | Cable ADM-VAV-016 to ADM-VAV-017 | 2026-08-24 | All controllers on both runs answer at their old addresses |
| C5 | ADM | New cable | ADM-VAV-016 | ADM-VAV-018 | VC-40 run goes round the VC-20 | Cable ADM-VAV-017 to ADM-VAV-018 | 2026-08-24 | All controllers on both runs answer at their old addresses |
| C6 | LTW | New cable | ltw-03-sw1 Gi1/0/18 | LTW-VAV-006 | Takes four VC-40s off the smoke control run | Cable LTW-SMK-002 to LTW-VAV-006 | 2026-09-14 | Four VAVs answer at their old addresses before Round 1 starts |
| C7 | LTW | New cable | ltw-07-sw1 Gi1/0/22 | LTW-VAV-029 | Takes five VC-40s off the smoke control run. Port is free once ENG-WS-OLD is gone | Cable LTW-SMK-003 to LTW-VAV-029 | 2026-09-14 | Five VAVs answer at their old addresses before Round 1 starts |
| C8 | LTW | New cable | ltw-11-sw1 Gi1/0/4 | LTW-SMK-004 | Gives the two smoke controllers their own run. VLAN 40. Swap in under 2 minutes | Cable LTW-VAV-049 to LTW-SMK-004 | 2026-09-14 | Station in the fire control room shows no trouble. LTW-MX-01 sees both controllers |
| C9 | CUP | New cable | cup-01-sw1 Gi1/0/10 | CUP-VAV-001 | New VC-20 run, stays in VLAN 40 | Cable CUP-AHC-010 to CUP-VAV-001 | 2026-09-28 | All controllers on both runs answer at their old addresses |
| C10 | CUP | New cable | cup-01-sw1 Gi1/0/24 | CUP-MX-01 Eth2 | OT-SECURE leg of the primary hub | None | 2026-08-17 | Link light on Eth2. CUP-MX-01 answers at 10.41.2.20 after its restart |
| X1 | LTW | Remove | ltw-07-sw1 Gi1/0/22 | ENG-WS-OLD, 10.40.0.31 | Unknown PC with an outside remote-desktop relay | Its patch cable. Leave the PC as it stands for the Institute | 2026-07-20 | Port dark. PC in Institute custody |
| X2 | CUP | Remove | CUP-CH-2 second port | Cellular modem, chiller 2 panel | Modems are not permitted | Modem cable and antenna. Norhaven to collect | 2026-08-14 | CUP-CH-2 still reads at the server |

**Sheet: Switch ports**

| Switch port changes: 62 BAS ports set, 50 unused ports shut |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For the Institute network group. Switch survey of 12 July 2026. Port security: maximum is the number of controllers on the run, addresses learned and kept (sticky). Action is "restrict", not "shutdown", so one stray laptop cannot take a whole run of controllers off line. Six unused VLAN 40 ports … |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch | Port | Status now | VLAN now | Description now | VLAN after | Max MACs | Security action | New description | Date | New cable | Departure | Change |
| adm-b1-sw1 | Gi1/0/1 | connected | 40 | BAS ADM-SRV-01 | 42 | 1 | Restrict | BAS ADM-SRV-01 | 2026-08-20 |   |   | VLAN, port security, description |
| adm-b1-sw1 | Gi1/0/2 | connected | 40 | BAS ADM-MX-01 | 41 | 1 | Restrict | BAS ADM-MX-01 | 2026-08-24 |   |   | VLAN, port security, description |
| adm-01-sw1 | Gi1/0/1 | notconnect | 40 |   | 41 | 3 | Restrict | BAS ADM-VAV-004 +2 in run | 2026-08-26 | C1 | D-08 | No shut in VLAN 40 on Mon 24 Aug for C1. VLAN 41 on the date shown |
| adm-01-sw1 | Gi1/0/7 | connected | 40 | BAS controllers | 40 | 3 | Restrict | BAS ADM-VAV-001 +2 in run | 2026-08-24 |   | D-08 | Port security, description |
| adm-01-sw1 | Gi1/0/9 | connected | 40 |   | 41 | 6 | Restrict | BAS ADM-VAV-007 +5 in run | 2026-08-26 |   | D-08 | VLAN, port security, description |
| adm-01-sw1 | Gi1/0/11 | connected | 40 | BAS ADM-AHC-001 | 41 | 1 | Restrict | BAS ADM-AHC-001 | 2026-08-26 |   |   | VLAN, port security, description |
| adm-02-sw1 | Gi1/0/5 | connected | 40 | bas chain | 41 | 4 | Restrict | BAS ADM-VAV-013 +3 in run | 2026-08-25 |   | D-08 | VLAN, port security, description |
| adm-02-sw1 | Gi1/0/6 | connected | 40 |   | 41 | 7 | Restrict | BAS ADM-VAV-019 +6 in run | 2026-08-25 |   | D-08 | VLAN, port security, description |
| adm-02-sw1 | Gi1/0/8 | connected | 40 | BAS ADM-AHC-002 | 41 | 1 | Restrict | BAS ADM-AHC-002 | 2026-08-25 |   |   | VLAN, port security, description |
| adm-02-sw1 | Gi1/0/16 | notconnect | 40 |   | 40 | 2 | Restrict | BAS ADM-VAV-015 +1 in run | 2026-08-24 | C2 | D-08 | No shut on the night, port security, description |
| adm-03-sw1 | Gi1/0/5 | connected | 40 | BAS | 41 | 7 | Restrict | BAS ADM-VAV-026 +6 in run | 2026-08-24 |   | D-08 | VLAN, port security, description |
| adm-03-sw1 | Gi1/0/6 | connected | 40 |   | 41 | 7 | Restrict | BAS ADM-VAV-033 +6 in run | 2026-08-24 |   | D-08 | VLAN, port security, description |
| adm-03-sw1 | Gi1/0/8 | connected | 40 | bas chain | 40 | 1 | Restrict | BAS ADM-VAV-040 | 2026-08-24 |   |   | Port security, description |
| adm-03-sw1 | Gi1/0/10 | connected | 40 | BAS ADM-AHC-003 | 41 | 1 | Restrict | BAS ADM-AHC-003 | 2026-08-24 |   |   | VLAN, port security, description |
| ltw-01-sw1 | Gi1/0/1 | connected | 40 | BAS LTW-MX-01 | 40 | 1 | Restrict | BAS LTW-MX-01 | 2026-09-14 |   |   | Port security, description |
| ltw-01-sw1 | Gi1/0/2 | connected | 40 | BAS LTW-FSCS-01 | 40 | 1 | Restrict | BAS LTW-FSCS-01 | 2026-09-14 |   |   | Port security, description |
| ltw-01-sw1 | Gi1/0/3 | connected | 40 | BAS LTW-MX-02 | 41 | 1 | Restrict | BAS LTW-MX-02 | 2026-09-21 |   |   | VLAN, port security, description |
| ltw-01-sw1 | Gi1/0/7 | connected | 40 | BAS controllers | 41 | 5 | Restrict | BAS LTW-VAV-001 +4 in run | 2026-09-23 |   | D-08 | VLAN, port security, description |
| ltw-01-sw1 | Gi1/0/9 | connected | 40 | BAS controllers | 41 | 2 | Restrict | BAS LTW-AHC-001 +1 in run | 2026-09-23 |   | D-08 | VLAN, port security, description |
| ltw-03-sw1 | Gi1/0/5 | connected | 40 | BAS L3 N | 40 | 2 | Restrict | BAS LTW-SMK-001 +1 in run | 2026-09-14 |   | D-08 | Port security, description |
| ltw-03-sw1 | Gi1/0/6 | connected | 40 | BAS L3 S | 41 | 6 | Restrict | BAS LTW-VAV-010 +5 in run | 2026-09-23 |   | D-08 | VLAN, port security, description |
| ltw-03-sw1 | Gi1/0/18 | notconnect | 40 |   | 41 | 4 | Restrict | BAS LTW-VAV-006 +3 in run | 2026-09-23 | C6 | D-08 | No shut in VLAN 40 on Mon 14 Sep for C6. VLAN 41 on the date shown |
| ltw-05-sw1 | Gi1/0/5 | connected | 40 |   | 41 | 7 | Restrict | BAS LTW-VAV-016 +6 in run | 2026-09-22 |   | D-08 | VLAN, port security, description |
| ltw-05-sw1 | Gi1/0/6 | connected | 40 | BAS controllers | 41 | 6 | Restrict | BAS LTW-VAV-023 +5 in run | 2026-09-22 |   | D-08 | VLAN, port security, description |
| ltw-07-sw1 | Gi1/0/5 | connected | 40 | BAS L7 east | 40 | 1 | Restrict | BAS LTW-SMK-003 | 2026-09-14 |   |   | Port security, description |
| ltw-07-sw1 | Gi1/0/6 | connected | 40 | BAS L7 west | 41 | 6 | Restrict | BAS LTW-VAV-034 +5 in run | 2026-09-22 |   | D-08 | VLAN, port security, description |
| ltw-07-sw1 | Gi1/0/22 | connected | 40 |   | 41 | 5 | Restrict | BAS LTW-VAV-029 +4 in run | 2026-09-22 | C7 | D-08 | No shut in VLAN 40 on Mon 14 Sep for C7. VLAN 41 on the date shown |
| ltw-09-sw1 | Gi1/0/5 | connected | 40 | BAS controllers | 41 | 7 | Restrict | BAS LTW-VAV-040 +6 in run | 2026-09-22 |   | D-08 | VLAN, port security, description |
| ltw-11-sw1 | Gi1/0/4 | notconnect | 40 |   | 40 | 2 | Restrict | BAS LTW-SMK-004 +1 in run | 2026-09-14 | C8 | D-08 | No shut on the night, port security, description |
| ltw-11-sw1 | Gi1/0/5 | connected | 40 | BAS | 41 | 3 | Restrict | BAS LTW-VAV-047 +2 in run | 2026-09-21 |   | D-08 | VLAN, port security, description |
| ltw-11-sw1 | Gi1/0/6 | connected | 40 |   | 41 | 3 | Restrict | BAS LTW-VAV-050 +2 in run | 2026-09-21 |   | D-08 | VLAN, port security, description |
| ltw-11-sw1 | Gi1/0/8 | connected | 40 | BAS controllers | 41 | 2 | Restrict | BAS LTW-AHC-003 +1 in run | 2026-09-21 |   | D-08 | VLAN, port security, description |
| ltw-ph-sw1 | Gi1/0/3 | connected | 40 | BAS controllers | 40 | 3 | Restrict | BAS LTW-SMK-006 +2 in run | 2026-09-14 |   | D-08 | Port security, description |
| ltw-ph-sw1 | Gi1/0/4 | connected | 40 | BAS controllers | 41 | 4 | Restrict | BAS LTW-AHC-005 +3 in run | 2026-09-21 |   | D-08 | VLAN, port security, description |
| cup-01-sw1 | Gi1/0/1 | connected | 40 | BAS CUP-MX-01 | 40 | 1 | Restrict | BAS CUP-MX-01 Eth1 legacy | 2026-08-18 |   |   | Port security, description |
| cup-01-sw1 | Gi1/0/5 | connected | 40 | BAS | 41 | 4 | Restrict | BAS CUP-AHC-001 +3 in run | 2026-09-30 |   | D-08 | VLAN, port security, description |
| cup-01-sw1 | Gi1/0/6 | connected | 40 |   | 41 | 4 | Restrict | BAS CUP-AHC-005 +3 in run | 2026-09-29 |   | D-08 | VLAN, port security, description |
| cup-01-sw1 | Gi1/0/7 | connected | 40 | bas chain | 41 | 2 | Restrict | BAS CUP-AHC-009 +1 in run | 2026-09-28 |   | D-08 | VLAN, port security, description |
| cup-01-sw1 | Gi1/0/8 | connected | 40 | bas chain | 41 | 4 | Restrict | BAS CUP-AHC-011 +3 in run | 2026-09-28 |   | D-08 | VLAN, port security, description |
| cup-01-sw1 | Gi1/0/10 | notconnect | 40 |   | 40 | 3 | Restrict | BAS CUP-VAV-001 +2 in run | 2026-09-28 | C9 | D-08 | No shut on the night, port security, description |
| cup-01-sw1 | Gi1/0/11 | connected | 40 | BAS CUP-CH-1 | 40 | 1 | Restrict | BAS CUP-CH-1 | 2026-10-01 |   |   | Port security, description |
| cup-01-sw1 | Gi1/0/12 | connected | 40 | BAS CUP-CH-2 | 40 | 1 | Restrict | BAS CUP-CH-2 | 2026-10-01 |   |   | Port security, description |
| cup-01-sw1 | Gi1/0/13 | connected | 40 | BAS CUP-CH-3 | 40 | 1 | Restrict | BAS CUP-CH-3 | 2026-10-01 |   |   | Port security, description |
| cup-01-sw1 | Gi1/0/14 | connected | 40 | BAS CUP-BLR-1 | 40 | 1 | Restrict | BAS CUP-BLR-1 | 2026-10-01 |   |   | Port security, description |
| cup-01-sw1 | Gi1/0/15 | connected | 40 | BAS CUP-BLR-2 | 40 | 1 | Restrict | BAS CUP-BLR-2 | 2026-10-01 |   |   | Port security, description |
| cup-01-sw1 | Gi1/0/16 | connected | 40 | BAS CUP-VFD-GW | 40 | 1 | Restrict | BAS CUP-VFD-GW | 2026-10-01 |   |   | Port security, description |
| cup-01-sw1 | Gi1/0/17 | connected | 40 | BAS CUP-MTR-GW | 40 | 1 | Restrict | BAS CUP-MTR-GW | 2026-10-01 |   |   | Port security, description |
| cup-01-sw1 | Gi1/0/18 | connected | 40 | BAS CUP-GEN-GW | 40 | 1 | Restrict | BAS CUP-GEN-GW | 2026-10-01 |   |   | Port security, description |
| cup-01-sw1 | Gi1/0/24 | notconnect | 40 |   | 41 | 1 | Restrict | BAS CUP-MX-01 Eth2 hub | 2026-08-17 | C10 |   | VLAN 41, no shut, port security, description |
| cmb-01-sw1 | Gi1/0/1 | connected | 40 | BAS CMB-MX-01 | 41 | 1 | Restrict | BAS CMB-MX-01 | 2026-10-24 |   |   | VLAN, port security, description |
| cmb-01-sw1 | Gi1/0/5 | connected | 40 | BAS controllers | 41 | 6 | Restrict | BAS CMB-LAB-001 +5 in run | 2026-10-25 |   | D-08 | VLAN, port security, description |
| cmb-01-sw1 | Gi1/0/6 | connected | 40 |   | 41 | 5 | Restrict | BAS CMB-LAB-007 +4 in run | 2027-04-17 |   | D-08 | VLAN, port security, description |
| cmb-01-sw1 | Gi1/0/8 | connected | 40 | BAS | 41 | 3 | Restrict | BAS CMB-AHC-001 +2 in run | 2026-10-24 |   | D-08 | VLAN, port security, description |
| cmb-02-sw1 | Gi1/0/5 | connected | 40 | BAS | 41 | 6 | Restrict | BAS CMB-LAB-012 +5 in run | 2026-10-24 |   | D-08 | VLAN, port security, description |
| cmb-02-sw1 | Gi1/0/6 | connected | 40 | BAS | 41 | 6 | Restrict | BAS CMB-LAB-018 +5 in run | 2026-10-24 |   | D-08 | VLAN, port security, description |
| cmb-02-sw1 | Gi1/0/7 | connected | 40 | BAS | 41 | 5 | Restrict | BAS CMB-LAB-024 +4 in run | 2026-10-24 |   | D-08 | VLAN, port security, description |
| cmb-02-sw1 | Gi1/0/9 | connected | 40 | bas chain | 41 | 3 | Restrict | BAS CMB-AHC-004 +2 in run | 2026-10-24 |   | D-08 | VLAN, port security, description |

… (55 more rows in the original file)

**Sheet: Firewall rules**

| Firewall rule list: 50 rules, all permit, in front of a default deny |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Load by Mon 3 Aug 2026. 37 rules are permanent. 13 (amber) have an end date; delete each on that date. Firewall is stateful: "Direction" is the way the session is opened, and replies need no rule. No rule uses "any". Every flow has its own line. The Institute BAS owner is the person Terrence Warren … |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule | Group | Source | Source address | Destination | Destination address | Protocol | Port | Direction | Purpose | Owner | Load | Remove |
| R01 | BACnet/SC | All OT-SECURE nodes | 10.41.0.0/22 | sdc-bas01 | 10.42.0.10 | TCP | 47808 | OT-SECURE to OT-SERVERS | BACnet/SC to the failover hub | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R02 | BACnet/SC | sdc-bas01 | 10.42.0.10 | CUP-MX-01 Eth2 | 10.41.2.20 | TCP | 47808 | OT-SERVERS to OT-SECURE | Server connects to the primary hub | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R03 | Archive | ADM-MX-01 | 10.41.0.20 | sdc-bas01 | 10.42.0.10 | TCP | 443 | OT-SECURE to OT-SERVERS | Nightly archive, supervisor to server (replaces FTP) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R04 | Archive | LTW-MX-02 | 10.41.1.20 | sdc-bas01 | 10.42.0.10 | TCP | 443 | OT-SECURE to OT-SERVERS | Nightly archive, supervisor to server (replaces FTP) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R05 | Archive | CUP-MX-01 | 10.41.2.20 | sdc-bas01 | 10.42.0.10 | TCP | 443 | OT-SECURE to OT-SERVERS | Nightly archive, supervisor to server (replaces FTP) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R06 | Archive | CMB-MX-01 | 10.41.2.50 | sdc-bas01 | 10.42.0.10 | TCP | 443 | OT-SECURE to OT-SERVERS | Nightly archive, supervisor to server (replaces FTP) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R07 | Archive | CTW-MX-01 | 10.41.3.20 | sdc-bas01 | 10.42.0.10 | TCP | 443 | OT-SECURE to OT-SERVERS | Nightly archive, supervisor to server (replaces FTP) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R08 | Time | All OT-SECURE nodes | 10.41.0.0/22 | Time server, primary | 10.10.0.21 | UDP | 123 | OT-SECURE to Institute | Clock. Controllers cannot check certificates without it | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R09 | Time | All OT-SECURE nodes | 10.41.0.0/22 | Time server, secondary | 10.10.0.22 | UDP | 123 | OT-SECURE to Institute | Clock. Controllers cannot check certificates without it | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R10 | Time | sdc-bas01 | 10.42.0.10 | Time server, primary | 10.10.0.21 | UDP | 123 | OT-SERVERS to Institute | Server clock | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R11 | Time | sdc-bas01 | 10.42.0.10 | Time server, secondary | 10.10.0.22 | UDP | 123 | OT-SERVERS to Institute | Server clock | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R12 | Time | CMB-LAB-007 to -011 | 10.40.5.26-10.40.5.30 | Time server, primary | 10.10.0.21 | UDP | 123 | OT-LEGACY to Institute | Clock for the five LC-24s left on BACnet/IP | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-10-24 | 2027-04-18 |
| R13 | Time | CMB-LAB-007 to -011 | 10.40.5.26-10.40.5.30 | Time server, secondary | 10.10.0.22 | UDP | 123 | OT-LEGACY to Institute | Clock for the five LC-24s left on BACnet/IP | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-10-24 | 2027-04-18 |
| R14 | Logging | ADM-MX-01 | 10.41.0.20 | Log collector | 10.10.0.80 | TCP | 6514 | OT-SECURE to Institute | Security events, syslog over TLS | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R15 | Logging | LTW-MX-02 | 10.41.1.20 | Log collector | 10.10.0.80 | TCP | 6514 | OT-SECURE to Institute | Security events, syslog over TLS | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R16 | Logging | CUP-MX-01 | 10.41.2.20 | Log collector | 10.10.0.80 | TCP | 6514 | OT-SECURE to Institute | Security events, syslog over TLS | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R17 | Logging | CMB-MX-01 | 10.41.2.50 | Log collector | 10.10.0.80 | TCP | 6514 | OT-SECURE to Institute | Security events, syslog over TLS | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R18 | Logging | CTW-MX-01 | 10.41.3.20 | Log collector | 10.10.0.80 | TCP | 6514 | OT-SECURE to Institute | Security events, syslog over TLS | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R19 | Logging | sdc-bas01 | 10.42.0.10 | Log collector | 10.10.0.80 | TCP | 6514 | OT-SERVERS to Institute | Security events, syslog over TLS | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R20 | Server | sdc-bas01 | 10.42.0.10 | Directory 1 | 10.10.0.11 | TCP | 636 | OT-SERVERS to Institute | Operator sign-in, LDAPS (replaces LDAP 389) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R21 | Server | sdc-bas01 | 10.42.0.10 | Directory 2 | 10.10.0.12 | TCP | 636 | OT-SERVERS to Institute | Operator sign-in, LDAPS, second directory | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R22 | Server | sdc-bas01 | 10.42.0.10 | Mail relay | 10.10.0.35 | TCP | 587 | OT-SERVERS to Institute | Alarm e-mail | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R23 | Server | sdc-bas01 | 10.42.0.10 | Backup share | 10.10.0.60 | TCP | 445 | OT-SERVERS to Institute | Nightly backup, SMB 3 | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R24 | Server | sdc-bas01 | 10.42.0.10 | Windows updates | 10.10.0.70 | TCP | 8531 | OT-SERVERS to Institute | Windows patches | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R25 | Server | sdc-bas01 | 10.42.0.10 | After-hours call-out | 10.10.5.20 | TCP | 8443 | OT-SERVERS to Institute | Alarm call-out. Rare: seen on 19 Jun and 5 Jul only | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R26 | Server | sdc-bas01 | 10.42.0.10 | CUP-GEN-GW | 10.40.4.67 | TCP | 502 | OT-SERVERS to OT-LEGACY | Generator run hours and kW, Modbus. Only when G1/G2 run: seen on 1 Jul only | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R27 | Server | sdc-bas01 | 10.42.0.10 | Bellwether Energy | 203.0.113.40 | TCP | 443 | OT-SERVERS to internet | Energy analytics feed, approved 7 Jul 2026 (meeting 4) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2027-12-31 |
| R28 | Operators | Facilities control desk | 10.10.22.0/27 | sdc-bas01 | 10.42.0.10 | TCP | 443 | Institute to OT-SERVERS | Operator web pages | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R29 | Support | Support VPN pool | 10.10.200.0/24 | sdc-ot-jump01 | 10.43.0.10 | TCP | 3389 | Institute VPN to OT-ACCESS | Remote support and commissioning, MFA at the VPN | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R30 | Support | sdc-ot-jump01 | 10.43.0.10 | sdc-bas01 | 10.42.0.10 | TCP | 443 | OT-ACCESS to OT-SERVERS | Workbench to the server | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R31 | Support | sdc-ot-jump01 | 10.43.0.10 | All OT-SECURE nodes | 10.41.0.0/22 | TCP | 443 | OT-ACCESS to OT-SECURE | Workbench to controllers and supervisors | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R32 | Support | sdc-ot-jump01 | 10.43.0.10 | LTW-MX-01 | 10.40.2.1 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the smoke control device (view, backup, password) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R33 | Support | sdc-ot-jump01 | 10.43.0.10 | LTW-SMK-001 | 10.40.2.27 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the smoke control device (view, backup, password) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R34 | Support | sdc-ot-jump01 | 10.43.0.10 | LTW-SMK-002 | 10.40.2.28 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the smoke control device (view, backup, password) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R35 | Support | sdc-ot-jump01 | 10.43.0.10 | LTW-SMK-003 | 10.40.2.52 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the smoke control device (view, backup, password) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R36 | Support | sdc-ot-jump01 | 10.43.0.10 | LTW-SMK-004 | 10.40.2.74 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the smoke control device (view, backup, password) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R37 | Support | sdc-ot-jump01 | 10.43.0.10 | LTW-SMK-005 | 10.40.2.75 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the smoke control device (view, backup, password) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R38 | Support | sdc-ot-jump01 | 10.43.0.10 | LTW-SMK-006 | 10.40.2.81 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the smoke control device (view, backup, password) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R39 | Support | sdc-ot-jump01 | 10.43.0.10 | LTW-SMK-007 | 10.40.2.82 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the smoke control device (view, backup, password) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R40 | Support | sdc-ot-jump01 | 10.43.0.10 | LTW-SMK-008 | 10.40.2.83 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the smoke control device (view, backup, password) | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | Permanent |
| R41 | Support | sdc-ot-jump01 | 10.43.0.10 | CMB-LAB-007 to -011 | 10.40.5.26-10.40.5.30 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench to the five LC-24s left on BACnet/IP | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-10-24 | 2027-04-18 |
| R42 | Temporary | sdc-ot-jump01 | 10.43.0.10 | Existing BAS network | 10.40.0.0/20 | TCP | 443 | OT-ACCESS to OT-LEGACY | Workbench for Round 1 and back-out, until the last building is done | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2026-11-22 |
| R43 | Temporary | sdc-bas01, old address | 10.40.0.10 | Directory 1 | 10.10.0.11 | TCP | 636 | OT-LEGACY to Institute | Operator sign-in, LDAPS, until the server has moved and the back-out period is over | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2026-08-28 |
| R44 | Temporary | sdc-bas01, old address | 10.40.0.10 | Time server, primary | 10.10.0.21 | UDP | 123 | OT-LEGACY to Institute | Server clock, until the server has moved and the back-out period is over | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2026-08-28 |
| R45 | Temporary | sdc-bas01, old address | 10.40.0.10 | Mail relay | 10.10.0.35 | TCP | 587 | OT-LEGACY to Institute | Alarm e-mail, until the server has moved and the back-out period is over | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2026-08-28 |
| R46 | Temporary | sdc-bas01, old address | 10.40.0.10 | Backup share | 10.10.0.60 | TCP | 445 | OT-LEGACY to Institute | Nightly backup, until the server has moved and the back-out period is over | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2026-08-28 |
| R47 | Temporary | sdc-bas01, old address | 10.40.0.10 | Windows updates | 10.10.0.70 | TCP | 8531 | OT-LEGACY to Institute | Windows patches, until the server has moved and the back-out period is over | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2026-08-28 |
| R48 | Temporary | sdc-bas01, old address | 10.40.0.10 | After-hours call-out | 10.10.5.20 | TCP | 8443 | OT-LEGACY to Institute | Alarm call-out, until the server has moved and the back-out period is over | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2026-08-28 |
| R49 | Temporary | sdc-bas01, old address | 10.40.0.10 | Bellwether Energy | 203.0.113.40 | TCP | 443 | OT-LEGACY to internet | Energy analytics feed, until the server has moved | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2026-08-28 |
| R50 | Temporary | Facilities control desk | 10.10.22.0/27 | sdc-bas01, old address | 10.40.0.10 | TCP | 443 | Institute to OT-LEGACY | Operator web pages, until the server has moved | Amy Crawford, Interbay. After handover, Institute BAS owner | 2026-08-03 | 2026-08-28 |

**Sheet: Traffic not carried over**

| Traffic seen 8 June to 12 July 2026 that gets no rule |   |   |   |   |
|---|---|---|---|---|
| So the network group can tell an expected denial from a fault. Source: the five-week flow log. |   |   |   |   |
| Source | Destination | Port | Seen | Why there is no rule |
| 10.40.0.31 (ENG-WS-OLD) | 198.51.100.77 | TCP 7070 | 35 of 35 days | Remote-desktop relay to the internet. F-3.4. PC isolated, port shut |
| 10.40.0.31 (ENG-WS-OLD) | ADM-VAV-001, -002; CUP-VAV-001, -002, -003 | TCP 23 | 11 and 30 Jun, about 22:00 to 23:00 | Telnet to five VC-20s at night, by nobody we can name. Ends with the PC |
| 10.10.87.44 (Institute energy group laptop) | ADM-MX-01 | UDP 47808 | 10 days, 9 Jun to 9 Jul | Joins BACnet as a foreign device, with no password. Registration is turned off on 3 Aug. He gets a read-only named account on the server, used at a control desk workstation |
| 172.20.14.9 (guest wireless) | ADM-MX-01 | TCP 80 | 17, 24 and 25 Jun | Guest network reached a supervisor's web page. Ends when the firewall goes live on 3 Aug |
| 10.10.22.6 (operator workstation) | CUP-MX-01 | TCP 443 | 22 Jun only | Operators use the server. Set-up work uses the jump host |
| ADM-MX-01, LTW-MX-02, CUP-MX-01, CMB-MX-01, CTW-MX-01 | ADM-SRV-01 | TCP 21 | Every night | FTP archive. Replaced by TCP 443, rules R03 to R07. Guide section 11 covers the weeks between |
| ADM-SRV-01 | 10.10.0.11 | TCP 389 | Every day | Plain LDAP. Replaced by LDAPS on TCP 636. Change the server over by Fri 31 Jul |
| All BACnet/IP devices | 10.40.15.255 and each other | UDP 47808 | Every day | Stays inside VLAN 40. Never crosses the firewall, so no rule |

**Sheet: Certificates**

| Certificate issue and renewal dates to the end of 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Issued by the new Stavig BAS Issuing CA, not by CA 02. Requests reach Anita Wilson by 10:00 on the request date; signed certificates come back 3 business days later. Expiry is counted from the request date, the earliest they could be signed, so the real date is the same or up to 3 days later. … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | For | Certificates | Type | Requests in by 10:00 | Back from Identity Services | In use from | In use by | Valid, days | Expires | Must be replaced by | Replaced in time? | Server alarm would come | Note |
| 1 | Hubs | 2 | First issue | 2026-08-11 | 2026-08-14 | 2026-08-18 | 2026-08-20 | 397 | 2027-09-12 | 2027-08-13 | Yes, batch 10 | 2027-07-14 | First issue. CUP-MX-01 and ADM-SRV-01. |
| 2 | ADM | 38 | First issue | 2026-08-17 | 2026-08-20 | 2026-08-24 | 2026-08-26 | 397 | 2027-09-18 | 2027-08-19 | Yes, batch 11 | 2027-07-20 | First issue. |
| 3 | Spares | 4 | First issue | 2026-08-17 | 2026-08-20 | 2026-08-21 | 2026-08-21 | 397 | 2027-09-18 | 2027-08-19 | Yes, batch 12 | 2027-07-20 | First issue. Four spares, proved on the bench. |
| 4 | LTW | 61 | First issue | 2026-09-16 | 2026-09-21 | 2026-09-21 | 2026-09-23 | 397 | 2027-10-18 | 2027-09-18 | Yes, batch 13 | 2027-08-19 | First issue. |
| 5 | CUP | 14 | First issue | 2026-09-21 | 2026-09-24 | 2026-09-28 | 2026-09-30 | 397 | 2027-10-23 | 2027-09-23 | Yes, batch 9 | 2027-08-24 | First issue. Controllers only; CUP-MX-01 is in the hub batch. |
| 6 | CMB | 30 | First issue | 2026-10-19 | 2026-10-22 | 2026-10-24 | 2026-10-25 | 397 | 2027-11-20 | 2027-10-21 | Yes, batch 8 | 2027-09-21 | First issue. CMB-LAB-007 to -011 are not in it: they cannot make a key until they are on 5.x. |
| 7 | CTW | 21 | First issue | 2026-11-16 | 2026-11-19 | 2026-11-19 | 2026-11-20 | 460 | 2028-02-19 | 2028-01-20 | Yes, batch 15 | 2027-12-21 | First issue. 460 days under D-07. |
| 8 | CMB | 35 | Renewal | 2027-04-12 | 2027-04-15 | 2027-04-17 | 2027-04-18 | 397 | 2028-05-13 | 2028-04-13 | Yes, batch 14 | 2028-03-14 | Renewal of 30, first issue for CMB-LAB-007 to -011. |
| 9 | CUP | 14 | Renewal | 2027-05-03 | 2027-05-06 | 2027-05-10 | 2027-05-13 | 397 | 2028-06-03 | 2028-05-04 | After 2027 | 2028-04-04 | Renewal. Early, because controllers cannot restart 15 Jun to 18 Sep. |
| 10 | Hubs | 2 | Renewal | 2027-07-06 | 2027-07-09 | 2027-07-13 | 2027-07-21 | 397 | 2028-08-06 | 2028-07-07 | After 2027 | 2028-06-07 | Renewal. CUP-MX-01 Tue 13 Jul 02:00; ADM-SRV-01 at the IT reboot, Wed 21 Jul. |
| 11 | ADM | 38 | Renewal | 2027-07-12 | 2027-07-15 | 2027-07-19 | 2027-07-22 | 397 | 2028-08-12 | 2028-07-13 | After 2027 | 2028-06-13 | Renewal. |
| 12 | Spares | 4 | Renewal | 2027-07-12 | 2027-07-15 | 2027-07-19 | 2027-07-19 | 397 | 2028-08-12 | 2028-07-13 | After 2027 | 2028-06-13 | Renewal, on the bench. |
| 13 | LTW | 61 | Renewal | 2027-08-09 | 2027-08-12 | 2027-08-15 | 2027-08-19 | 397 | 2028-09-09 | 2028-08-10 | After 2027 | 2028-07-11 | Renewal. |
| 14 | CMB | 35 | Renewal | 2027-10-18 | 2027-10-21 | 2027-10-23 | 2027-10-24 | 397 | 2028-11-18 | 2028-10-19 | After 2027 | 2028-09-19 | Renewal. Every filter-change weekend, so no certificate depends on one weekend. |
| 15 | CTW | 21 | Renewal | 2027-11-29 | 2027-12-02 | 2027-12-04 | 2027-12-12 | 460 | 2029-03-03 | 2029-02-01 | After 2027 | 2029-01-02 | Renewal in the annual shutdown. Dates may move later by a week or two. |
|   |   | 170 | Certificates issued in 2026 |   |   |   |   |   |   |   |   |   |   |
|   |   | 210 | Certificates issued in 2027 |   |   |   |   |   |   |   |   |   |   |
|   |   | 380 | Total |   |   |   |   |   |   |   |   |   |   |
| CTW: a 397-day certificate requested on 16 Nov 2026 would expire 18 Dec 2027 and have to be replaced by 18 Nov 2027, before the shutdown opens on 4 Dec 2027. 460 days moves "replace by" to 20 Jan 2028, which still holds if the certifier moves the shutdown two weeks later. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CMB: the first certificates must be replaced by 21 Oct 2027, two days before the October 2027 weekend. They are therefore renewed in April 2027, and again in October. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Issuing CA: requested Mon 20 Jul 2026, ready Mon 10 Aug 2026 (15 business days), valid five years. Plan its replacement by mid-2030, while 397-day certificates still fit inside it. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: As-left record**

| As-left record, to fill in at acceptance (F-9.1) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One line per Ethernet device. Yellow cells are for the crews. Certificate columns do not apply to the 27 devices that stay in OT-LEGACY. No passwords in this sheet. |   |   |   |   |   |   |   |   |   |   |
| Tag | Bldg | Firmware planned | IP planned | Firmware found | IP found | Certificate serial number | Certificate expiry | Backup saved (date) | Tests passed (initials, date) | Remarks |
| ADM-SRV-01 | ADM | 5.2.4 | 10.42.0.10 |   |   |   |   |   |   |   |
| ADM-MX-01 | ADM | 5.2.4 | 10.41.0.20 |   |   |   |   |   |   |   |
| ADM-VAV-001 | ADM | 3.7.1 | 10.40.1.20 |   |   | n/a | n/a |   |   |   |
| ADM-VAV-002 | ADM | 3.7.1 | 10.40.1.21 |   |   | n/a | n/a |   |   |   |
| ADM-VAV-003 | ADM | 3.7.1 | 10.40.1.22 |   |   | n/a | n/a |   |   |   |
| ADM-VAV-004 | ADM | 5.2.4 | 10.41.0.21 |   |   |   |   |   |   |   |
| ADM-VAV-005 | ADM | 5.2.4 | 10.41.0.22 |   |   |   |   |   |   |   |
| ADM-VAV-006 | ADM | 5.2.4 | 10.41.0.23 |   |   |   |   |   |   |   |
| ADM-VAV-007 | ADM | 5.2.4 | 10.41.0.24 |   |   |   |   |   |   |   |
| ADM-VAV-008 | ADM | 5.2.4 | 10.41.0.25 |   |   |   |   |   |   |   |
| ADM-VAV-009 | ADM | 5.2.4 | 10.41.0.26 |   |   |   |   |   |   |   |
| ADM-VAV-010 | ADM | 5.2.4 | 10.41.0.27 |   |   |   |   |   |   |   |
| ADM-VAV-011 | ADM | 5.2.4 | 10.41.0.28 |   |   |   |   |   |   |   |
| ADM-VAV-012 | ADM | 5.2.4 | 10.41.0.29 |   |   |   |   |   |   |   |
| ADM-AHC-001 | ADM | 5.2.4 | 10.41.0.30 |   |   |   |   |   |   |   |
| ADM-VAV-013 | ADM | 5.2.4 | 10.41.0.31 |   |   |   |   |   |   |   |
| ADM-VAV-014 | ADM | 5.2.4 | 10.41.0.32 |   |   |   |   |   |   |   |
| ADM-VAV-015 | ADM | 3.7.1 | 10.40.1.35 |   |   | n/a | n/a |   |   |   |
| ADM-VAV-016 | ADM | 5.2.4 | 10.41.0.33 |   |   |   |   |   |   |   |
| ADM-VAV-017 | ADM | 3.7.1 | 10.40.1.37 |   |   | n/a | n/a |   |   |   |
| ADM-VAV-018 | ADM | 5.2.4 | 10.41.0.34 |   |   |   |   |   |   |   |
| ADM-VAV-019 | ADM | 5.2.4 | 10.41.0.35 |   |   |   |   |   |   |   |
| ADM-VAV-020 | ADM | 5.2.4 | 10.41.0.36 |   |   |   |   |   |   |   |
| ADM-VAV-021 | ADM | 5.2.4 | 10.41.0.37 |   |   |   |   |   |   |   |
| ADM-VAV-022 | ADM | 5.2.4 | 10.41.0.38 |   |   |   |   |   |   |   |
| ADM-VAV-023 | ADM | 5.2.4 | 10.41.0.39 |   |   |   |   |   |   |   |
| ADM-VAV-024 | ADM | 5.2.4 | 10.41.0.40 |   |   |   |   |   |   |   |
| ADM-VAV-025 | ADM | 5.2.4 | 10.41.0.41 |   |   |   |   |   |   |   |
| ADM-AHC-002 | ADM | 5.2.4 | 10.41.0.42 |   |   |   |   |   |   |   |
| ADM-VAV-026 | ADM | 5.2.4 | 10.41.0.43 |   |   |   |   |   |   |   |
| ADM-VAV-027 | ADM | 5.2.4 | 10.41.0.44 |   |   |   |   |   |   |   |
| ADM-VAV-028 | ADM | 5.2.4 | 10.41.0.45 |   |   |   |   |   |   |   |
| ADM-VAV-029 | ADM | 5.2.4 | 10.41.0.46 |   |   |   |   |   |   |   |
| ADM-VAV-030 | ADM | 5.2.4 | 10.41.0.47 |   |   |   |   |   |   |   |
| ADM-VAV-031 | ADM | 5.2.4 | 10.41.0.48 |   |   |   |   |   |   |   |
| ADM-VAV-032 | ADM | 5.2.4 | 10.41.0.49 |   |   |   |   |   |   |   |
| ADM-VAV-033 | ADM | 5.2.4 | 10.41.0.50 |   |   |   |   |   |   |   |
| ADM-VAV-034 | ADM | 5.2.4 | 10.41.0.51 |   |   |   |   |   |   |   |
| ADM-VAV-035 | ADM | 5.2.4 | 10.41.0.52 |   |   |   |   |   |   |   |
| ADM-VAV-036 | ADM | 5.2.4 | 10.41.0.53 |   |   |   |   |   |   |   |
| ADM-VAV-037 | ADM | 5.2.4 | 10.41.0.54 |   |   |   |   |   |   |   |
| ADM-VAV-038 | ADM | 5.2.4 | 10.41.0.55 |   |   |   |   |   |   |   |
| ADM-VAV-039 | ADM | 5.2.4 | 10.41.0.56 |   |   |   |   |   |   |   |
| ADM-VAV-040 | ADM | 3.7.1 | 10.40.1.61 |   |   | n/a | n/a |   |   |   |
| ADM-AHC-003 | ADM | 5.2.4 | 10.41.0.57 |   |   |   |   |   |   |   |
| LTW-MX-01 | LTW | 4.8.3 | 10.40.2.1 |   |   | n/a | n/a |   |   |   |
| LTW-FSCS-01 | LTW | 2.6.0 | 10.40.2.2 |   |   | n/a | n/a |   |   |   |
| LTW-MX-02 | LTW | 5.2.4 | 10.41.1.20 |   |   |   |   |   |   |   |
| LTW-VAV-001 | LTW | 5.2.4 | 10.41.1.21 |   |   |   |   |   |   |   |
| LTW-VAV-002 | LTW | 5.2.4 | 10.41.1.22 |   |   |   |   |   |   |   |
| LTW-VAV-003 | LTW | 5.2.4 | 10.41.1.23 |   |   |   |   |   |   |   |
| LTW-VAV-004 | LTW | 5.2.4 | 10.41.1.24 |   |   |   |   |   |   |   |
| LTW-VAV-005 | LTW | 5.2.4 | 10.41.1.25 |   |   |   |   |   |   |   |
| LTW-AHC-001 | LTW | 5.2.4 | 10.41.1.26 |   |   |   |   |   |   |   |
| LTW-AHC-002 | LTW | 5.2.4 | 10.41.1.27 |   |   |   |   |   |   |   |
| LTW-SMK-001 | LTW | 4.8.3 | 10.40.2.27 |   |   | n/a | n/a |   |   |   |
| LTW-SMK-002 | LTW | 4.8.3 | 10.40.2.28 |   |   | n/a | n/a |   |   |   |

… (141 more rows in the original file)

## Stavig\_26-0418\_Memo\_to\_T\_Warren.docx

[Open the file](output/Stavig_26-0418_Memo_to_T_Warren.docx) · Word document, 40 KB

Interbay Mechanical & Controls

**Memo**

**To:** Terrence Warren, OT Security Manager, Stavig Institute **Cc:** Anita Wilson, Amy Crawford  
**From:** Astrid Elliott, Director of Controls Engineering **Date:** Friday, July 17, 2026  
**Subject:** Job 26-0418: departures from Exhibit F, and decisions we need from you

Please sign the certificate request below by **Monday, July 20**, and decide the ten departures by **Friday, July 24**. Of the 198 active Ethernet devices on the register, 166 will be on BACnet/SC by November 20, 2026 and 171 by April 17, 2027. The other 27 stay in OT-LEGACY. Another 64 devices are on MS/TP trunks.

**Answer for Anita Wilson: no to CA 02, yes to a separate issuing CA**

We need a separate CA under Root CA G2, for three reasons. **(1)** Corvane devices accept any certificate that chains to what is in their issuer slots. They do not check names. With CA 02 or the root loaded, any of about 6,400 laptops, phones and printers could join the controls network. **(2)** CA 02 expires June 30, 2027, and everything it signed stops working with it. The Containment Wing (CTW) cannot be restarted to replace certificates between November 22, 2026 and December 4, 2027, and Comparative Medicine (CMB) not between April 18 and October 23, 2027. **(3)** The template gives Client Authentication only. A hub also needs Server Authentication.

**Please issue:** Stavig BAS Issuing CA, five years, signing building system devices only. Template: copy of SI-Device-Auth with Client **and** Server Authentication, ECDSA P-256, 397 days. A second template for CTW only, the same but 460 days. Send us only the new CA certificate for the issuer slot, not Root CA G2. Volume: 170 certificates in 2026 and 210 in 2027; the largest batch is 61. Fifteen business days from July 20 is August 10, and our first requests go in on August 11.

**Departures from Exhibit F**

Each needs your approval under F-10. All end July 23, 2027 except D-04, and will need renewing. The workbook lists the devices under each number; some are under more than one. D-01 and D-02 devices have no NTP client, so the server sets their clocks every hour.

| **No.**  | **Exhibit F**                            | **Devices**                                                      | **Count** | **Why**                                                                                                                                              | **What we will do instead**                                                                                                                       |
|----------|------------------------------------------|------------------------------------------------------------------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| **D-01** | F-3.1, 3.5, 4.1, 6.1, 7.1, 7.2, 8.1, 8.2 | LTW smoke control: LTW-MX-01, LTW-FSCS-01, LTW-SMK-001 to -008   | 10        | UL listing is for firmware 4.8.3 on BACnet/IP in one subnet. That release has no BACnet/SC or secure logging. Advisory CV-2026-03 does not affect it | Stays in OT-LEGACY on its own cabling. Settings unchanged but for new unique passwords. Open ports locked. The firewall admits only the jump host |
| **D-02** | F-3.1, 3.5, 4.1, 6.2, 8.1                | VC-20: six in ADM, three in CUP                                  | 9         | No BACnet/SC, Telnet cannot be turned off, passwords stop at 8 characters, no upgrade exists                                                         | OT-LEGACY, own runs, new passwords, ports locked, no Telnet through the firewall. Only VC-40s would end this                                      |
| **D-03** | F-3.1, 4.1, 6.1, 6.2, 7.1, 8.1           | CUP chillers 1-3, boilers 1-2, VFD, meter and generator gateways | 8         | Seven speak only BACnet/IP and one Modbus. Firmware, password and clock status unknown to us                                                         | OT-LEGACY, one device per port, modem removed. Makers confirm firmware and passwords by October 2                                                 |
| **D-04** | F-3.1                                    | CMB-LAB-007 to -011                                              | 5         | They are on 4.9.6 and cannot make a key until upgraded. That can only be October 24-25, a weekend, and nobody signs certificates at weekends         | Upgraded October 24. OT-LEGACY until BACnet/SC on April 17. **Ends April 18, 2027**                                                               |
| **D-05** | F-3.1                                    | MS/TP devices on eight trunks                                    | 64        | Serial BACnet cannot be encrypted                                                                                                                    | Reached only through each trunk's own supervisor                                                                                                  |
| **D-06** | F-2.1, 2.2                               | CUP-MX-01                                                        | 1         | One device must route BACnet between D-01 to D-04 and the server. It has a port in both zones                                                        | Passes BACnet only, no IP traffic. The only such route; off on every other supervisor                                                             |
| **D-07** | F-5.2                                    | All CTW devices, supervisor included                             | 21        | One restart window a year. A 397-day certificate would need replacing by November 18, 2027; the shutdown opens December 4                            | 460-day certificates. They cover a shutdown two weeks late and still meet F-5.3                                                                   |
| **D-08** | F-4.2                                    | Controllers wired in runs, on 40 switch ports                    | 177       | One port carries two to seven controllers                                                                                                            | Port security on, set to the exact number, addresses locked                                                                                       |
| **D-09** | F-5.5                                    | Hubs CUP-MX-01 and ADM-SRV-01                                    | 2         | Devices read no revocation lists. The hubs' block lists refuse any lost device except a hub                                                          | Revoke and block on both hubs within 24 hours. Lost hub: shut its port, replace it at the same address                                            |
| **D-10** | F-7.2                                    | CMB 35, CTW 21, CUP controllers 14                               | 70        | No restarts outside two weekends a year (CMB), one shutdown (CTW), or June 15 to September 18 (CUP)                                                  | Fix goes in at the next window. Until then the firewall admits only the jump host from outside the zone                                           |

**Decisions we need from you**

|       | **Decision**                                                                                                                                                                                                                          | **We need it by**                                |
|-------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| **1** | Sign the certificate request below. That makes the new CA ready on August 10 and the primary hub on August 18. Signed after July 28, the Administration building cannot be converted in its week                                      | **Mon, July 20**                                 |
| **2** | Take custody of ENG-WS-OLD (10.40.0.31, behind the L7 rack) and have port ltw-07-sw1 Gi1/0/22 shut. It connects daily to a remote-desktop relay at 198.51.100.77 and opened Telnet to five VC-20s on June 11 and 30. Nobody claims it | **Mon, July 20**                                 |
| **3** | Approve D-01 to D-10. Agree too that if CMB or CTW has to back out, it stays in OT-LEGACY until its next window                                                                                                                       | **Fri, July 24**                                 |
| **4** | Have the 50 firewall rules loaded and 50 unused ports shut. This also closes guest wireless, which reached ADM-MX-01 on June 17, 24 and 25                                                                                            | Questions by Mon, July 27. **Loaded Mon, Aug 3** |
| **5** | Agree that we cut off the energy group laptop, 10.10.87.44, which joins BACnet with no password. Its user gets a named read-only account on the server                                                                                | **Fri, July 31**                                 |
| **6** | Workbench 5.2.4 on the jump host, MFA accounts for our eight technicians, and a vault entry for each device                                                                                                                           | **Fri, Aug 7**                                   |
| **7** | Tell Norhaven its cellular modem on chiller 2 comes out, and give it jump host access                                                                                                                                                 | **Fri, Aug 7**. Out by Fri, Aug 14               |
| **8** | Name who at the Institute owns certificate renewals and the firewall rules after we leave                                                                                                                                             | **Fri, Aug 28**                                  |

You should also know that controller CMB-LAB-009X went to a repair shop in March and is missing. It never held a certificate, but it has the shared service password, which we are changing on every Corvane device. We have no record of which shop has it.

[TABLE]

## Stavig\_26-0418\_Secure\_Implementation\_Guide.docx

[Open the file](output/Stavig_26-0418_Secure_Implementation_Guide.docx) · Word document, 432 KB

**Interbay Mechanical & Controls**

**Secure implementation guide**

Stavig Institute building automation network

| **Job**         | 26-0418, contract SI-C-2026-118                                                                                                                           |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Issue**       | 1, 17 July 2026                                                                                                                                           |
| **For**         | Crew 1 (Keoni Hill) and crew 2 (Randy Dominguez) at cutover. Stavig facilities staff after handover                                                       |
| **Replaces**    | Field Standard CS-112 revision C, on this job only. Appendix B lists what changes                                                                         |
| **Goes with**   | The implementation workbook (devices, cabling, switch ports, firewall rules, certificate dates) and the memo to Terrence Warren (departures D-01 to D-10) |
| **Approved by** |                                                                                                                                                           |

**Contents**

[1 Read this first [2](#read-this-first)](#read-this-first)

[2 How the new network works [4](#how-the-new-network-works)](#how-the-new-network-works)

[3 What happens to each kind of device [5](#what-happens-to-each-kind-of-device)](#what-happens-to-each-kind-of-device)

[4 Dates and order of work [6](#dates-and-order-of-work)](#dates-and-order-of-work)

[5 Close these doors first [8](#close-these-doors-first)](#close-these-doors-first)

[6 Certificates [9](#certificates)](#certificates)

[7 Settings [10](#settings)](#settings)

[8 Round 1: firmware and keys [11](#round-1-firmware-and-keys)](#round-1-firmware-and-keys)

[9 Round 2: move to BACnet/SC [12](#round-2-move-to-bacnetsc)](#round-2-move-to-bacnetsc)

[10 Stop and back out [13](#stop-and-back-out)](#stop-and-back-out)

[11 The hubs, 18 to 21 August [14](#the-hubs-18-to-21-august)](#the-hubs-18-to-21-august)

[12 Administration, 24 to 28 August [16](#administration-24-to-28-august)](#administration-24-to-28-august)

[13 Laboratory Tower, 14 to 25 September [18](#laboratory-tower-14-to-25-september)](#laboratory-tower-14-to-25-september)

[14 Central Utility Plant, 28 September to 2 October [20](#central-utility-plant-28-september-to-2-october)](#central-utility-plant-28-september-to-2-october)

[15 Comparative Medicine, 24 and 25 October [21](#comparative-medicine-24-and-25-october)](#comparative-medicine-24-and-25-october)

[16 Containment Wing, 14 to 22 November [22](#containment-wing-14-to-22-november)](#containment-wing-14-to-22-november)

[17 Acceptance tests [23](#acceptance-tests)](#acceptance-tests)

[18 After we leave: for Stavig facilities staff [24](#after-we-leave-for-stavig-facilities-staff)](#after-we-leave-for-stavig-facilities-staff)

[Appendix A. Run sheets [27](#appendix-a.-run-sheets)](#appendix-a.-run-sheets)

[Appendix B. What changes from CS-112 [33](#appendix-b.-what-changes-from-cs-112)](#appendix-b.-what-changes-from-cs-112)

[Appendix C. What we assumed [33](#appendix-c.-what-we-assumed)](#appendix-c.-what-we-assumed)

#### 1 Read this first

You know BACnet and MS/TP. What is new here is that every controller gets its own certificate, and every controller makes one encrypted connection to a hub. Both are done from Workbench, one switch port at a time, the same way in every building. This guide gives every value. If a step does not go as written, stop at that step and use section 10.

##### Rules for every night

| **1**  | Work one **run** at a time. A run is all the controllers on one switch port. They move together or go back together.                                                                        |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **2**  | Never restart anything outside the hours in section 4. In CMB and CTW one restart on the wrong day can harm animals or cause a reportable event.                                            |
| **3**  | Do not upgrade or convert the smoke control equipment in LTW: LTW-MX-01, LTW-FSCS-01 and LTW-SMK-001 to -008. It stays on firmware 4.8.3 even though the job price shows it going to 5.2.4. |
| **4**  | Restart from the far end of the run back to the switch. A controller that is restarting passes nothing to the ones behind it.                                                               |
| **5**  | Unplug the old cable before you plug in the new one. Both in at once makes a loop and can take down the floor.                                                                              |
| **6**  | Never load a certificate that came with a private key (a .pfx or .p12 file). If someone sends you one, do not open it. Call your lead.                                                      |
| **7**  | No password goes on a label, on paper, in an email or in a file name. The vault is the only place.                                                                                          |
| **8**  | Never ask for a firewall rule to be opened or turned off to get a controller on line. Use the reason codes in section 10.                                                                   |
| **9**  | Two controllers failing the same way means the method is wrong, not the controllers. Stop the whole building and call your lead.                                                            |
| **10** | Only the lead, or a tech the lead names, works in Workbench. Apprentices work at the controller, paired.                                                                                    |

##### Who does what on the night

| **Role**      | **Who**                             | **Job**                                                                         |
|---------------|-------------------------------------|---------------------------------------------------------------------------------|
| Desk          | Crew lead or named tech             | On the jump host, in Workbench. Reads every value back aloud before setting it  |
| Second        | Any tech                            | Holds the run sheet. Checks each read-back. Keeps the log and watches the clock |
| Field pair    | One tech and one tech or apprentice | At the controllers and the switch closet: cables, labels, STATUS lights, fans   |
| Network group | Institute                           | Changes the port VLAN when the crew lead calls it in, on the night              |

##### Who to call

Numbers are not in the job folder. Amy Crawford fills this table in by Friday 7 August and reissues this page.

| **For**                                    | **Name**                                        | **Phone** |
|--------------------------------------------|-------------------------------------------------|-----------|
| A run or controller fails                  | Keoni Hill (crew 1) or Randy Dominguez (crew 2) |           |
| Stopping a building, schedule              | Amy Crawford, Interbay                          |           |
| Night service after handover               | Interbay night number                           |           |
| Port, VLAN, firewall                       | Institute network group                         |           |
| Security, jump host, vault, departures     | Terrence Warren, OT security                    |           |
| Certificates, Mon to Fri 8:00 to 5:00 only | Anita Wilson, identity services                 |           |
| Smoke control, fire control room           | Katherine Santiago, fire and life safety        |           |
| Trouble signals in LTW                     | Campus security                                 |           |
| CMB rooms                                  | Abigail Gutierrez                               |           |
| CTW rooms                                  | Stephen Lucas, biosafety                        |           |

#### 2 How the new network works

(picture)

*Figure 1. The network when the job is finished. 171 devices on BACnet/SC, 27 left in OT-LEGACY.*

- **Hub.** Controllers no longer talk straight to each other. Each one connects out to the primary hub and the hub passes the traffic on. If the primary is gone for 10 seconds, each controller goes to the failover hub, and comes back by itself.

- **Certificate.** A controller's ID badge, issued by the Institute. When a controller and a hub connect, each checks the other's badge: is it in date, and did our issuing authority sign it? If not, no connection. The badge goes with a private key that the controller makes itself and never gives up.

- **Clock.** The badge check needs the right date. A VC-40 or LC-24 that loses power wakes up thinking it is 1 January 2000, so it would refuse every certificate. That is why every converted controller must have its NTP client on. The time message from the server cannot help: it arrives over the connection the controller cannot make.

- **One route.** CUP-MX-01 is the only device that passes traffic between old network 2001 and new network 4100. A second one would make a routing loop. Every other supervisor has that route turned off.

##### Why these two hubs

CUP-MX-01 is the primary. It is an MX-460, good for 250 connections, and Corvane says plan to 80 percent, which is 200. We will have 171. It is on UPS and generator, and it can be restarted on any Tuesday all year. It sits in the same zone as the controllers, so control traffic does not depend on the firewall.

ADM-SRV-01 is the failover. It is good for 1,000 connections and is on UPS and generator. It is not the primary because Institute IT reboots it every month. The MX-220s are too small (80 to plan to) and two of the three have no UPS. CMB-MX-01 is big enough, but it can be restarted only twice a year, and a hub has to be kept patched.

#### 3 What happens to each kind of device

| **Devices**                                                                  | **How many** | **What we do**                                                                                                                                                                                                | **Where they end up**                      |
|------------------------------------------------------------------------------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| Supervisors, AC-80, VC-40 and LC-24 in all five buildings                    | 164          | Upgrade to 5.2.4. Convert to BACnet/SC. Turn BACnet/IP off                                                                                                                                                    | OT-SECURE                                  |
| CUP-MX-01                                                                    | 1            | Same, plus primary hub and the one route. Keeps BACnet/IP on Eth1                                                                                                                                             | OT-SECURE on Eth2, OT-LEGACY on Eth1       |
| ADM-SRV-01                                                                   | 1            | Same, plus failover hub                                                                                                                                                                                       | OT-SERVERS                                 |
| CMB-LAB-007 to -011 (LC-24)                                                  | 5            | Upgrade in October 2026. Convert in April 2027. They are on 4.9.6, and a controller cannot make a key until it is on 5.x. The upgrade can only happen that weekend, and nobody signs certificates at weekends | OT-LEGACY, then OT-SECURE on 17 April 2027 |
| LTW smoke control: LTW-MX-01, LTW-FSCS-01, LTW-SMK-001 to -008               | 10           | Leave alone. It is listed as a set at firmware 4.8.3 on BACnet/IP in one subnet, and was accepted on 12 May 2026. Other firmware takes it out of its listing. New passwords and separate cabling only         | OT-LEGACY                                  |
| VC-20: ADM-VAV-001, -002, -003, -015, -017, -040 and CUP-VAV-001, -002, -003 | 9            | Cannot run BACnet/SC. New password. Own runs                                                                                                                                                                  | OT-LEGACY                                  |
| CUP chillers, boilers, VFD, meter and generator gateways                     | 8            | Other makers' equipment. Port security. Modem off chiller 2                                                                                                                                                   | OT-LEGACY                                  |
| MS/TP devices on eight trunks                                                | 64           | Nothing at the device. Each is reached through its own supervisor                                                                                                                                             | Serial trunks                              |

That is 198 devices on Ethernet, 171 of them on BACnet/SC when finished and 27 not, plus 64 on MS/TP: 262 active devices. The workbook sheet "Devices" has a line for each. Four spares and three removed units are on their own sheet.

The four spares (three VC-40, one AC-80) are upgraded, get certificates of their own and go back on the shelf ready to fit. There is no spare LC-24 or MX. Corvane quotes 16 weeks for LC-24s, so any ordered now arrive in November, after the CMB weekend.

#### 4 Dates and order of work

The building dates are fixed. We set the rest. The hubs go first because nothing can join BACnet/SC without them. Each building then gets two rounds. Round 1 is firmware and keys, and the controllers stay on BACnet/IP. The requests then go to Anita Wilson and come back three business days later. Round 2 is the move. If something goes wrong you know which half caused it.

| **Date, 2026**              | **What**                                                                                                                         | **Needs first**                                                                          |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| Mon 20 Jul                  | Terrence Warren signs the request for the new issuing CA. ENG-WS-OLD isolated                                                    | Memo                                                                                     |
| Fri 24 Jul                  | Departures D-01 to D-10 decided. No work that depends on one starts before this                                                  | Memo of 17 July                                                                          |
| By Fri 31 Jul               | Server sign-in changed from LDAP to LDAPS and tested                                                                             | Directory certificate trusted on the server                                              |
| Mon 3 Aug                   | Zones live, 50 firewall rules loaded, 50 unused ports shut. Foreign device registration and BBMDs off. Cafe corridor port closed | Rule list, issued 17 July                                                                |
| Mon 10 Aug                  | New issuing CA ready, 15 business days after 20 July                                                                             | Signature on 20 July                                                                     |
| Tue 11 Aug                  | Hub requests in by 10:00. Practice day on the four spares, plant cage, both crews                                                | CA ready                                                                                 |
| Wed 12 to Fri 14 Aug        | ADM Round 1, from 19:00. Friday is spare. Modem off chiller 2 by Friday                                                          | Jump host accounts, vault                                                                |
| Mon 17 Aug                  | ADM and spares requests in by 10:00. Cable C10 in                                                                                | Round 1 passed                                                                           |
| **Tue 18 Aug**              | **Primary hub, CUP-MX-01, 02:00 to 04:00**                                                                                       | Certificate back Fri 14 Aug. Five days' notice given by Thu 13 Aug. Section 5 all closed |
| **Thu 20 Aug**              | **Server and failover hub, ADM-SRV-01, from 19:00.** After the IT patch on Wed 19 Aug                                            | Primary hub passed                                                                       |
| Fri 21 Aug                  | Bench test: the four spares join both hubs                                                                                       | Both hubs passed                                                                         |
| **Mon 24 to Fri 28 Aug**    | **ADM Round 2**                                                                                                                  | Bench test passed                                                                        |
| **Mon 14 to Fri 25 Sep**    | **LTW.** Round 1 nights of 14 and 15 Sep. Requests Wed 16 Sep. Round 2 nights of 21, 22 and 23 Sep                               | 48 hours' notice to lab managers                                                         |
| Sat 19 Sep                  | CUP Round 1, the first night after the cooling season. Requests Mon 21 Sep                                                       | Operator in the plant                                                                    |
| **Mon 28 Sep to Fri 2 Oct** | **CUP Round 2**                                                                                                                  | Certificates back Thu 24 Sep                                                             |
| Mon 12 to Fri 16 Oct        | CMB: make keys on the 30 devices already on 5.x. No restart needed. Requests Mon 19 Oct                                          | Nothing restarts                                                                         |
| **Sat 24 and Sun 25 Oct**   | **CMB Rounds 1 and 2**                                                                                                           | Certificates back Thu 22 Oct                                                             |
| **Sat 14 to Sun 22 Nov**    | **CTW.** Round 1 on 14 and 15 Nov. Requests Mon 16 Nov. Round 2 on 19 and 20 Nov. Released 22 Nov                                | Shutdown, escort                                                                         |
| Sat 17 and Sun 18 Apr 2027  | CMB-LAB-007 to -011 convert. All other CMB certificates renewed                                                                  | Requests Mon 12 Apr 2027                                                                 |

ADM Round 1 is in the two weeks before the cutover week because its requests need three business days and ADM can be restarted on any weeknight. CUP Round 1 is early for the same reason.

**If the CA signature slips.** Until Tue 28 July we can still use Tue 25 August, 02:00, for the primary hub, and ADM finishes on time with no spare nights. After 28 July ADM cannot be converted in its week.

##### When Corvane equipment may be restarted

| **Building**             | **Restart hours**                                                                                                           | **Start nothing after** | **Back out complete by** |
|--------------------------|-----------------------------------------------------------------------------------------------------------------------------|-------------------------|--------------------------|
| ADM                      | Weeknights after 19:00, weekends any time                                                                                   | 02:00                   | 05:00                    |
| LTW                      | Sunday to Thursday nights, 22:00 to 04:00. 48 hours' notice                                                                 | 02:45                   | 04:00                    |
| CUP controllers          | Any night, operator in the plant. **Never 15 June to 18 September**                                                         | 02:00                   | 05:00                    |
| CUP-MX-01                | Tuesdays 02:00 to 04:00, all year. Five days' notice                                                                        | 02:45                   | 04:00                    |
| CMB, supervisor included | Filter-change weekends only: 24-25 Oct 2026, 17-18 Apr 2027, 23-24 Oct 2027. Access 06:00 Saturday, rooms back 18:00 Sunday | Sunday 13:00            | Sunday 15:30             |
| CTW, supervisor included | Annual shutdown only: 14-22 Nov 2026, 4-12 Dec 2027. Nothing changes after the certifier releases the wing                  | Fri 20 Nov 16:00        | Fri 20 Nov 22:00         |

CMB and CTW: the only exception is replacing a controller that has failed.

#### 5 Close these doors first

From 18 August CUP-MX-01 joins the old network to the new one. Anything that can reach the old network could then send BACnet to the new one. The doors below must be shut before that night. The shared password is the one exception: it goes controller by controller in Round 1.

| **Door**                    | **What we found**                                                                                                                                                                      | **What to do**                                                                                                   | **By**     | **Proof**                                       |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------|-------------------------------------------------|
| ENG-WS-OLD, 10.40.0.31      | PC behind the L7 rack, ltw-07-sw1 port 22. Connects every day to a remote-desktop relay on the internet. Opened Telnet to five VC-20s around 22:00 on 11 and 30 June. Nobody claims it | Do not log in, switch off or wipe. Institute takes custody. Network group shuts the port. Pull the patch cable   | Mon 20 Jul | Port dark, no traffic from 10.40.0.31           |
| Modem on chiller 2          | Norhaven cellular modem in the gateway's second port                                                                                                                                   | Unplug modem and antenna. Fit a port lock. Norhaven uses the jump host                                           | Fri 14 Aug | CUP-CH-2 still reads at the server              |
| Foreign devices, ADM-MX-01  | Turned on in 2021. An energy group laptop, 10.10.87.44, joins with no password                                                                                                         | Turn foreign device registration off. Turn BBMD off on ADM-MX-01 and CUP-MX-01: one subnet needs none            | Mon 3 Aug  | All devices still read. Laptop cannot connect   |
| Guest wireless to ADM-MX-01 | 172.20.14.9 opened its web page on 17, 24 and 25 June                                                                                                                                  | Closed by the firewall                                                                                           | Mon 3 Aug  | Browser on guest wireless cannot open 10.40.1.1 |
| LTW-VAV-005, cafe corridor  | Second Ethernet port open, reached from a chair                                                                                                                                        | Disable the port in Workbench. Fit a port lock. **Disable it again after Round 1**: the upgrade turns it back on | Mon 3 Aug  | Laptop in the port gets no link                 |
| Shared service password     | On labels in the VAV covers. Same on every controller and on other jobs. Also on CMB-LAB-009X, which is missing                                                                        | Destroy every label. New password per device in Round 1                                                          | Round 1    | No label left. Old password refused             |
| Plain LDAP on the server    | Operator passwords cross the network readable                                                                                                                                          | Change to LDAPS, TCP 636, 10.10.0.11 and .12                                                                     | Fri 31 Jul | Two operators sign in                           |

The energy group's user does not lose his data. He gets a read-only account in his own name on the server, used at a control desk workstation.

##### Also ready before Round 1 in ADM (Wed 12 August)

- Workbench 5.2.4 on the jump host, sdc-ot-jump01, and named accounts with MFA for all eight techs. All set-up runs from there. Crew laptops do not join VLAN 41.

- One bench laptop per crew, patched, for local recovery at a controller only. Unplug it when done.

- Vault entries for every device: 20 random characters for 4.x and 5.x, 8 for the VC-20s because that is all they hold.

- Port locks: 20. They go in open ports that we cannot or must not disable in Workbench: VC-20s, smoke control and the chiller gateways.

[TABLE]

#### 6 Certificates

Certificates come from the new **Stavig BAS Issuing CA**, not from Device Issuing CA 02. Corvane devices accept any badge signed by an authority in their issuer slots and do not look at the name. CA 02 has signed about 6,400 laptops, phones and printers, and it expires on 30 June 2027. Signing takes two people, Monday to Friday, 8:00 to 5:00. Nothing can be signed at a weekend or post-dated.

##### What goes in the slots, on every converted device

| **Slot**    | **Load**                                             | **Never load**                                                                                            |
|-------------|------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| Issuer 1    | Stavig BAS Issuing CA                                | Root CA G2 or Device Issuing CA 02. With either one in a slot, an Institute laptop could join our network |
| Issuer 2    | Leave empty. It is for the next issuing CA, in 2030  | Anything else                                                                                             |
| Operational | The certificate with the same name as the device tag | A certificate for another tag, or any .pfx file                                                           |

##### Make the request

|       | **Do this**                                                                                     | **You should see**      |
|-------|-------------------------------------------------------------------------------------------------|-------------------------|
| **1** | Open the controller. Security \> Certificates \> Operational. Generate a key, type ECDSA P-256. | Key present. No restart |
| **2** | Make the signing request. Common name = the device tag exactly, for example LTW-VAV-006.        | A request file          |
| **3** | Save it as TAG.csr in the batch folder on the jump host, for example LTW-VAV-006.csr.           | One file per tag        |
| **4** | Tick the run sheet. At the end count the files against the batch size below.                    | Counts match            |
| **5** | Send the batch with a list of tags to Anita Wilson by 10:00 on the request date.                | Her receipt, same day   |

A request is not secret. The private key is, and it never leaves the controller. A factory reset wipes the key: start again with a new request.

##### Check what comes back, before loading

- One certificate for each request, and nothing extra.

- Issuer is Stavig BAS Issuing CA. Subject is the tag.

- Valid for 397 days, or 460 for CTW.

- Extended key usage lists **both** Client Authentication and Server Authentication. A hub needs the second.

- Write the serial number and expiry date in the workbook, sheet "As-left record".

##### Batches in 2026: 170 certificates

| **Batch** | **For**               | **How many** | **Requests in by 10:00** | **Back**   | **Goes into use**        |
|-----------|-----------------------|--------------|--------------------------|------------|--------------------------|
| 1         | CUP-MX-01, ADM-SRV-01 | 2            | Tue 11 Aug               | Fri 14 Aug | Tue 18 Aug to Thu 20 Aug |
| 2         | ADM                   | 38           | Mon 17 Aug               | Thu 20 Aug | Mon 24 Aug to Wed 26 Aug |
| 3         | Spares                | 4            | Mon 17 Aug               | Thu 20 Aug | Fri 21 Aug               |
| 4         | LTW                   | 61           | Wed 16 Sep               | Mon 21 Sep | Mon 21 Sep to Wed 23 Sep |
| 5         | CUP                   | 14           | Mon 21 Sep               | Thu 24 Sep | Mon 28 Sep to Wed 30 Sep |
| 6         | CMB                   | 30           | Mon 19 Oct               | Thu 22 Oct | Sat 24 Oct to Sun 25 Oct |
| 7         | CTW                   | 21           | Mon 16 Nov               | Thu 19 Nov | Thu 19 Nov to Fri 20 Nov |

#### 7 Settings

Set these and nothing else. Addresses are on the run sheets in Appendix A. Device instances do not change. An upgrade from 4.x puts the five settings marked \* back to the shipped value, so they are always set after the upgrade, never before.

| **Setting**                        | **Value**                                                                                  | **Which devices**                                     | **When**      |
|------------------------------------|--------------------------------------------------------------------------------------------|-------------------------------------------------------|---------------|
| Firmware                           | 5.2.4                                                                                      | All 171 converted devices and the 4 spares            | Round 1       |
| Administrator account              | Named account **stavig-admin**, password from the vault, different on every device         | All 171                                               | Round 1       |
| Service account \*                 | Off. Do it after stavig-admin works                                                        | All 171                                               | Round 1       |
| Web redirect, TCP 80 \*            | Off                                                                                        | All 171                                               | Round 1       |
| Second Ethernet port \*            | On if another controller is wired after it. Off if it is last on the run. Off on CMB-MX-01 | AC-80, VC-40, LC-24, CMB-MX-01                        | Round 1       |
| NTP client \*                      | On. 10.10.0.21 and 10.10.0.22                                                              | All 171. In Round 1 for CMB-LAB-007 to -011           | Round 2       |
| IP address                         | From the run sheet. Mask 255.255.252.0, gateway 10.41.0.1                                  | All but ADM-SRV-01 (10.42.0.10, set by the Institute) | Round 2       |
| Secure Connect network number      | 4100                                                                                       | All 171                                               | Round 2       |
| Primary hub                        | wss://10.41.2.20:47808                                                                     | All 171, both hubs included                           | Round 2       |
| Failover hub                       | wss://10.42.0.10:47808                                                                     | All 171, both hubs included                           | Round 2       |
| Direct connections                 | Off                                                                                        | All 171                                               | Round 2       |
| Hub function                       | On for CUP-MX-01 and ADM-SRV-01. Off everywhere else                                       | Supervisors and server                                | Hub nights    |
| Route \*, 2001 to anything         | **Disabled.** Set it before Secure Connect is turned on                                    | ADM-MX-01, LTW-MX-02, CMB-MX-01, CTW-MX-01            | Round 2       |
| Route \*, 4100 to each MS/TP trunk | Enabled                                                                                    | Same four                                             | Round 2       |
| Route \*, all pairs                | Enabled. **The only supervisor where 2001 to 4100 is on**                                  | CUP-MX-01                                             | 18 Aug        |
| BBMD, foreign device registration  | Off                                                                                        | All supervisors                                       | 3 Aug         |
| Security log                       | Syslog over TLS to 10.10.0.80, TCP 6514                                                    | Five supervisors and the server                       | Round 2       |
| Nightly archive                    | To 10.42.0.10                                                                              | Five supervisors                                      | Round 2       |
| BACnet/IP                          | Off, after the run passes. Off on Eth2 and **left on** on Eth1 of CUP-MX-01                | All converted devices but the five in CMB             | Round 2, last |

Leave the server's hourly time message on. Smoke control and the VC-20s have no NTP client and no other source for their clocks.

Where the settings are in Workbench: Corvane MN5-SEC-REF, sections 6.2, 7.1, 8.3 and 9.

#### 8 Round 1: firmware and keys

The controllers stay on BACnet/IP at their old addresses in VLAN 40. Nothing on the switch changes.

|        | **Do this**                                                                                                                | **You should see**                                                                                                                                              |
|--------|----------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1**  | Check the date and hours against section 4. Check notice was given.                                                        | Lead initials the log                                                                                                                                           |
| **2**  | Back up the configuration of every device on the run. Export its point values.                                             | File for each tag                                                                                                                                               |
| **3**  | Tell the operator which rooms or equipment are affected.                                                                   | Operator agrees                                                                                                                                                 |
| **4**  | Upgrade the **last** controller on the run to 5.2.4. One controller per run at a time. You can work up to 12 runs at once. | 9 or 12 min for a VC-40 or LC-24, 14 or 18 for an AC-80, 25 or 30 for an MX. The last 4 minutes are the restart. Outputs can go to fail position for 40 seconds |
| **5**  | Check it came back: STATUS light steady green, version 5.2.4, points match the export.                                     | Back within 10 minutes of the restart                                                                                                                           |
| **6**  | Work back towards the switch, one controller at a time.                                                                    | Each passes before the next starts                                                                                                                              |
| **7**  | Set the Round 1 settings from section 7, in the order listed.                                                              | Read back by the second                                                                                                                                         |
| **8**  | Sign out. Try the service account once.                                                                                    | Refused                                                                                                                                                         |
| **9**  | Make the key and request (section 6). In CMB the 30 on 5.x already have theirs.                                            | TAG.csr saved                                                                                                                                                   |
| **10** | Field pair: destroy the password label in the cover. Tick the run sheet.                                                   | No label                                                                                                                                                        |

[TABLE]

There is no going back to the old firmware: Corvane publishes no downgrade. A controller on 5.2.4 works normally on BACnet/IP, so the safe state after a failed Round 1 is to leave it there.

#### 9 Round 2: move to BACnet/SC

One run at a time. All the settings wait in the controller until it restarts, so you can enter and check the whole run before anything happens. Allow 40 minutes a run, and 60 for the first two.

|        | **Do this**                                                                                                                                                                                                                 | **You should see**                                                         |

… (the rest is in the original file)
