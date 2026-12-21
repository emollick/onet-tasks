# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BAS\_device\_register\_2026-07-08.xlsx

[Open the file](inputs/BAS_device_register_2026-07-08.xlsx) · Excel workbook, 26 KB

**Sheet: IP devices**

| Stavig Institute BAS - device register, as found |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-0418. Survey 22 Jun to 8 Jul 2026, crews 1 and 2. All IP devices are in BACnet/IP network 2001, VLAN 40, 10.40.0.0/20. Chain position 1 is the device patched to the switch. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Bldg | Location | Serves | Mfr | Model | Firmware | MAC | IP | Device instance | Switch | Port | Pos in chain | Status | Notes |
| ADM-SRV-01 | ADM | Basement data ctr | BAS server sdc-bas01 (VM) | Corvane | M5 Server | 5.1.3 | 00:50:56:9C:41:0A | 10.40.0.10 | 200101 | adm-b1-sw1 | Gi1/0/1 | 1 | Active | Virtual machine, Institute cluster. Institute IT patches and reboots, 3rd Wed each month |
| ADM-MX-01 | ADM | Basement elec rm B104 | Supervisor; MS/TP trunks 2101, 2102 | Corvane | MX-220 | 4.9.8 | 00:1E:C9:2A:10:26 | 10.40.1.1 | 200102 | adm-b1-sw1 | Gi1/0/2 | 1 | Active | BBMD on, foreign device registration on (added 2021 for remote support) |
| ADM-VAV-001 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 158 | Corvane | VC-20 | 3.7.1 | 00:1E:C9:2A:10:44 | 10.40.1.20 | 200103 | adm-01-sw1 | Gi1/0/7 | 1 | Active |   |
| ADM-VAV-002 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 175 | Corvane | VC-20 | 3.7.1 | 00:1E:C9:2A:10:60 | 10.40.1.21 | 200104 | adm-01-sw1 | Gi1/0/7 | 2 | Active |   |
| ADM-VAV-003 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 175 | Corvane | VC-20 | 3.7.1 | 00:1E:C9:2A:10:61 | 10.40.1.22 | 200105 | adm-01-sw1 | Gi1/0/7 | 3 | Active |   |
| ADM-VAV-004 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 172 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:10:69 | 10.40.1.23 | 200106 | adm-01-sw1 | Gi1/0/7 | 4 | Active |   |
| ADM-VAV-005 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 178 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:10:79 | 10.40.1.24 | 200111 | adm-01-sw1 | Gi1/0/7 | 5 | Active |   |
| ADM-VAV-006 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 128 | Corvane | VC-40 | 5.0.4 | 00:1E:C9:2A:10:9D | 10.40.1.25 | 200112 | adm-01-sw1 | Gi1/0/7 | 6 | Active |   |
| ADM-VAV-007 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 126 | Corvane | VC-40 | 5.0.4 | 00:1E:C9:2A:10:B8 | 10.40.1.26 | 200113 | adm-01-sw1 | Gi1/0/9 | 1 | Active |   |
| ADM-VAV-008 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 121 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:10:C6 | 10.40.1.27 | 200114 | adm-01-sw1 | Gi1/0/9 | 2 | Active |   |
| ADM-VAV-009 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 111 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:10:D3 | 10.40.1.28 | 200115 | adm-01-sw1 | Gi1/0/9 | 3 | Active |   |
| ADM-VAV-010 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 159 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:10:E6 | 10.40.1.29 | 200116 | adm-01-sw1 | Gi1/0/9 | 4 | Active |   |
| ADM-VAV-011 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 131 | Corvane | VC-40 | 5.1.3 | 00:1E:C9:2A:10:F2 | 10.40.1.30 | 200117 | adm-01-sw1 | Gi1/0/9 | 5 | Active |   |
| ADM-VAV-012 | ADM | Flr 1 ceiling | VAV w/ reheat, rm 126 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:10:F7 | 10.40.1.31 | 200122 | adm-01-sw1 | Gi1/0/9 | 6 | Active |   |
| ADM-AHC-001 | ADM | Flr 1 mech rm | AHU-1 lobby and auditorium | Corvane | AC-80 | 4.9.6 | 00:1E:C9:2A:10:FE | 10.40.1.32 | 200124 | adm-01-sw1 | Gi1/0/11 | 1 | Active |   |
| ADM-VAV-013 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 251 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:11:0A | 10.40.1.33 | 200129 | adm-02-sw1 | Gi1/0/5 | 1 | Active |   |
| ADM-VAV-014 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 253 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:11:24 | 10.40.1.34 | 200130 | adm-02-sw1 | Gi1/0/5 | 2 | Active |   |
| ADM-VAV-015 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 219 | Corvane | VC-20 | 3.7.1 | 00:1E:C9:2A:11:35 | 10.40.1.35 | 200135 | adm-02-sw1 | Gi1/0/5 | 3 | Active |   |
| ADM-VAV-016 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 263 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:11:3A | 10.40.1.36 | 200136 | adm-02-sw1 | Gi1/0/5 | 4 | Active |   |
| ADM-VAV-017 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 215 | Corvane | VC-20 | 3.7.1 | 00:1E:C9:2A:11:5B | 10.40.1.37 | 200141 | adm-02-sw1 | Gi1/0/5 | 5 | Active |   |
| ADM-VAV-018 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 265 | Corvane | VC-40 | 5.1.3 | 00:1E:C9:2A:11:66 | 10.40.1.38 | 200143 | adm-02-sw1 | Gi1/0/5 | 6 | Active |   |
| ADM-VAV-019 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 257 | Corvane | VC-40 | 5.0.4 | 00:1E:C9:2A:11:7F | 10.40.1.39 | 200144 | adm-02-sw1 | Gi1/0/6 | 1 | Active |   |
| ADM-VAV-020 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 272 | Corvane | VC-40 | 5.1.3 | 00:1E:C9:2A:11:9B | 10.40.1.40 | 200145 | adm-02-sw1 | Gi1/0/6 | 2 | Active |   |
| ADM-VAV-021 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 257 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:11:AD | 10.40.1.41 | 200150 | adm-02-sw1 | Gi1/0/6 | 3 | Active |   |
| ADM-VAV-022 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 220 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:11:C8 | 10.40.1.42 | 200151 | adm-02-sw1 | Gi1/0/6 | 4 | Active |   |
| ADM-VAV-023 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 242 | Corvane | VC-40 | 5.1.3 | 00:1E:C9:2A:11:CE | 10.40.1.43 | 200152 | adm-02-sw1 | Gi1/0/6 | 5 | Active |   |
| ADM-VAV-024 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 220 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:11:EA | 10.40.1.44 | 200157 | adm-02-sw1 | Gi1/0/6 | 6 | Active |   |
| ADM-VAV-025 | ADM | Flr 2 ceiling | VAV w/ reheat, rm 230 | Corvane | VC-40 | 5.0.4 | 00:1E:C9:2A:11:FA | 10.40.1.45 | 200158 | adm-02-sw1 | Gi1/0/6 | 7 | Active |   |
| ADM-AHC-002 | ADM | Flr 2 mech rm | AHU-2 offices | Corvane | AC-80 | 4.9.6 | 00:1E:C9:2A:11:FB | 10.40.1.46 | 200159 | adm-02-sw1 | Gi1/0/8 | 1 | Active |   |
| ADM-VAV-026 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 374 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:12:02 | 10.40.1.47 | 200160 | adm-03-sw1 | Gi1/0/5 | 1 | Active |   |
| ADM-VAV-027 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 357 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:12:1E | 10.40.1.48 | 200162 | adm-03-sw1 | Gi1/0/5 | 2 | Active |   |
| ADM-VAV-028 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 332 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:12:3B | 10.40.1.49 | 200167 | adm-03-sw1 | Gi1/0/5 | 3 | Active |   |
| ADM-VAV-029 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 377 | Corvane | VC-40 | 5.1.3 | 00:1E:C9:2A:12:4C | 10.40.1.50 | 200172 | adm-03-sw1 | Gi1/0/5 | 4 | Active |   |
| ADM-VAV-030 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 364 | Corvane | VC-40 | 5.1.3 | 00:1E:C9:2A:12:52 | 10.40.1.51 | 200173 | adm-03-sw1 | Gi1/0/5 | 5 | Active |   |
| ADM-VAV-031 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 347 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:12:59 | 10.40.1.52 | 200175 | adm-03-sw1 | Gi1/0/5 | 6 | Active |   |
| ADM-VAV-032 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 322 | Corvane | VC-40 | 5.0.4 | 00:1E:C9:2A:12:6A | 10.40.1.53 | 200180 | adm-03-sw1 | Gi1/0/5 | 7 | Active |   |
| ADM-VAV-033 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 311 | Corvane | VC-40 | 5.1.3 | 00:1E:C9:2A:12:6B | 10.40.1.54 | 200182 | adm-03-sw1 | Gi1/0/6 | 1 | Active |   |
| ADM-VAV-034 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 353 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:12:80 | 10.40.1.55 | 200183 | adm-03-sw1 | Gi1/0/6 | 2 | Active |   |
| ADM-VAV-035 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 372 | Corvane | VC-40 | 5.1.3 | 00:1E:C9:2A:12:A2 | 10.40.1.56 | 200188 | adm-03-sw1 | Gi1/0/6 | 3 | Active |   |
| ADM-VAV-036 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 373 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:12:C3 | 10.40.1.57 | 200189 | adm-03-sw1 | Gi1/0/6 | 4 | Active |   |
| ADM-VAV-037 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 337 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:12:C9 | 10.40.1.58 | 200194 | adm-03-sw1 | Gi1/0/6 | 5 | Active |   |
| ADM-VAV-038 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 334 | Corvane | VC-40 | 5.0.4 | 00:1E:C9:2A:12:E9 | 10.40.1.59 | 200196 | adm-03-sw1 | Gi1/0/6 | 6 | Active |   |
| ADM-VAV-039 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 358 | Corvane | VC-40 | 5.1.3 | 00:1E:C9:2A:12:F7 | 10.40.1.60 | 200197 | adm-03-sw1 | Gi1/0/6 | 7 | Active |   |
| ADM-VAV-040 | ADM | Flr 3 ceiling | VAV w/ reheat, rm 340 | Corvane | VC-20 | 3.7.1 | 00:1E:C9:2A:13:17 | 10.40.1.61 | 200198 | adm-03-sw1 | Gi1/0/8 | 1 | Active |   |
| ADM-AHC-003 | ADM | Flr 3 mech rm | AHU-3 dry labs | Corvane | AC-80 | 5.0.4 | 00:1E:C9:2A:13:27 | 10.40.1.62 | 200199 | adm-03-sw1 | Gi1/0/10 | 1 | Active |   |
| LTW-MX-01 | LTW | Flr 1 fire control rm | Supervisor, smoke control | Corvane | MX-460/SM | 4.8.3 | 00:1E:C9:2A:13:32 | 10.40.2.1 | 200200 | ltw-01-sw1 | Gi1/0/1 | 1 | Active |   |
| LTW-FSCS-01 | LTW | Flr 1 fire control rm | Firefighters' smoke control station gateway | Corvane | FP-12 | 2.6.0 | 00:1E:C9:2A:13:56 | 10.40.2.2 | 200201 | ltw-01-sw1 | Gi1/0/2 | 1 | Active |   |
| LTW-MX-02 | LTW | Flr 1 elec rm 108 | Supervisor; MS/TP trunks 2111, 2112, 2113 | Corvane | MX-220 | 5.0.4 | 00:1E:C9:2A:13:77 | 10.40.2.3 | 200203 | ltw-01-sw1 | Gi1/0/3 | 1 | Active |   |
| LTW-VAV-001 | LTW | Flr 1 ceiling | VAV w/ reheat, rm 152 | Corvane | VC-40 | 5.0.4 | 00:1E:C9:2A:13:81 | 10.40.2.20 | 200204 | ltw-01-sw1 | Gi1/0/7 | 1 | Active |   |
| LTW-VAV-002 | LTW | Flr 1 ceiling | VAV w/ reheat, rm 172 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:13:95 | 10.40.2.21 | 200206 | ltw-01-sw1 | Gi1/0/7 | 2 | Active |   |
| LTW-VAV-003 | LTW | Flr 1 ceiling | VAV w/ reheat, rm 161 | Corvane | VC-40 | 5.0.4 | 00:1E:C9:2A:13:AC | 10.40.2.22 | 200208 | ltw-01-sw1 | Gi1/0/7 | 3 | Active |   |
| LTW-VAV-004 | LTW | Flr 1 ceiling | VAV w/ reheat, rm 154 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:13:C7 | 10.40.2.23 | 200210 | ltw-01-sw1 | Gi1/0/7 | 4 | Active |   |
| LTW-VAV-005 | LTW | Flr 1 ceiling | VAV w/ reheat, rm 138 | Corvane | VC-40 | 4.9.6 | 00:1E:C9:2A:13:D4 | 10.40.2.24 | 200211 | ltw-01-sw1 | Gi1/0/7 | 5 | Active |   |
| LTW-AHC-001 | LTW | Flr 1 mech rm | AHU-11 lobby | Corvane | AC-80 | 5.0.4 | 00:1E:C9:2A:13:D9 | 10.40.2.25 | 200216 | ltw-01-sw1 | Gi1/0/9 | 1 | Active |   |
| LTW-AHC-002 | LTW | Flr 1 mech rm | EF-11 loading dock | Corvane | AC-80 | 4.9.6 | 00:1E:C9:2A:13:F4 | 10.40.2.26 | 200217 | ltw-01-sw1 | Gi1/0/9 | 2 | Active |   |
| LTW-SMK-001 | LTW | Flr 3 mech rm | Flr 1-4 zone smoke dampers, east | Corvane | AC-80/SM | 4.8.3 | 00:1E:C9:2A:13:F9 | 10.40.2.27 | 200218 | ltw-03-sw1 | Gi1/0/5 | 1 | Active |   |
| LTW-SMK-002 | LTW | Flr 3 mech rm | Flr 1-4 zone smoke dampers, west | Corvane | AC-80/SM | 4.8.3 | 00:1E:C9:2A:14:0B | 10.40.2.28 | 200219 | ltw-03-sw1 | Gi1/0/5 | 2 | Active |   |

… (148 more rows in the original file)

**Sheet: MSTP devices**

| Tag | Bldg | MS/TP network | Trunk on | MAC addr | Mfr | Model | Baud | Device instance |
|---|---|---|---|---|---|---|---|---|
| ADM-MT-2101-01 | ADM | 2101 | ADM-MX-01 | 4 | Corvane | TS-5 room sensor hub | 38400 | 201901 |
| ADM-MT-2101-02 | ADM | 2101 | ADM-MX-01 | 5 | Danvik | VL-2 valve actuator | 38400 | 201902 |
| ADM-MT-2101-03 | ADM | 2101 | ADM-MX-01 | 6 | Corvane | FC-12 fan coil ctlr | 38400 | 201903 |
| ADM-MT-2101-04 | ADM | 2101 | ADM-MX-01 | 7 | Elmore | Q3 flow meter | 38400 | 201904 |
| ADM-MT-2101-05 | ADM | 2101 | ADM-MX-01 | 8 | Elmore | Q3 flow meter | 38400 | 201905 |
| ADM-MT-2101-06 | ADM | 2101 | ADM-MX-01 | 9 | Corvane | TS-5 room sensor hub | 38400 | 201906 |
| ADM-MT-2101-07 | ADM | 2101 | ADM-MX-01 | 10 | Corvane | FC-12 fan coil ctlr | 38400 | 201907 |
| ADM-MT-2101-08 | ADM | 2101 | ADM-MX-01 | 11 | Elmore | Q3 flow meter | 38400 | 201908 |
| ADM-MT-2102-01 | ADM | 2102 | ADM-MX-01 | 4 | Corvane | FC-12 fan coil ctlr | 38400 | 201909 |
| ADM-MT-2102-02 | ADM | 2102 | ADM-MX-01 | 5 | Corvane | TS-5 room sensor hub | 38400 | 201910 |
| ADM-MT-2102-03 | ADM | 2102 | ADM-MX-01 | 6 | Danvik | VL-2 valve actuator | 38400 | 201911 |
| ADM-MT-2102-04 | ADM | 2102 | ADM-MX-01 | 7 | Corvane | FC-12 fan coil ctlr | 38400 | 201912 |
| ADM-MT-2102-05 | ADM | 2102 | ADM-MX-01 | 8 | Corvane | FC-12 fan coil ctlr | 38400 | 201913 |
| ADM-MT-2102-06 | ADM | 2102 | ADM-MX-01 | 9 | Corvane | TS-5 room sensor hub | 38400 | 201914 |
| LTW-MT-2111-01 | LTW | 2111 | LTW-MX-02 | 4 | Corvane | FC-12 fan coil ctlr | 38400 | 201915 |
| LTW-MT-2111-02 | LTW | 2111 | LTW-MX-02 | 5 | Danvik | VL-2 valve actuator | 38400 | 201916 |
| LTW-MT-2111-03 | LTW | 2111 | LTW-MX-02 | 6 | Danvik | VL-2 valve actuator | 38400 | 201917 |
| LTW-MT-2111-04 | LTW | 2111 | LTW-MX-02 | 7 | Corvane | TS-5 room sensor hub | 38400 | 201918 |
| LTW-MT-2111-05 | LTW | 2111 | LTW-MX-02 | 8 | Danvik | VL-2 valve actuator | 38400 | 201919 |
| LTW-MT-2111-06 | LTW | 2111 | LTW-MX-02 | 9 | Danvik | VL-2 valve actuator | 38400 | 201920 |
| LTW-MT-2111-07 | LTW | 2111 | LTW-MX-02 | 10 | Corvane | TS-5 room sensor hub | 38400 | 201921 |
| LTW-MT-2111-08 | LTW | 2111 | LTW-MX-02 | 11 | Corvane | FC-12 fan coil ctlr | 38400 | 201922 |
| LTW-MT-2111-09 | LTW | 2111 | LTW-MX-02 | 12 | Elmore | Q3 flow meter | 38400 | 201923 |
| LTW-MT-2112-01 | LTW | 2112 | LTW-MX-02 | 4 | Danvik | VL-2 valve actuator | 38400 | 201924 |
| LTW-MT-2112-02 | LTW | 2112 | LTW-MX-02 | 5 | Corvane | TS-5 room sensor hub | 38400 | 201925 |
| LTW-MT-2112-03 | LTW | 2112 | LTW-MX-02 | 6 | Elmore | Q3 flow meter | 38400 | 201926 |
| LTW-MT-2112-04 | LTW | 2112 | LTW-MX-02 | 7 | Danvik | VL-2 valve actuator | 38400 | 201927 |
| LTW-MT-2112-05 | LTW | 2112 | LTW-MX-02 | 8 | Corvane | FC-12 fan coil ctlr | 38400 | 201928 |
| LTW-MT-2112-06 | LTW | 2112 | LTW-MX-02 | 9 | Corvane | TS-5 room sensor hub | 38400 | 201929 |
| LTW-MT-2112-07 | LTW | 2112 | LTW-MX-02 | 10 | Danvik | VL-2 valve actuator | 38400 | 201930 |
| LTW-MT-2112-08 | LTW | 2112 | LTW-MX-02 | 11 | Corvane | TS-5 room sensor hub | 38400 | 201931 |
| LTW-MT-2113-01 | LTW | 2113 | LTW-MX-02 | 4 | Elmore | Q3 flow meter | 76800 | 201932 |
| LTW-MT-2113-02 | LTW | 2113 | LTW-MX-02 | 5 | Elmore | Q3 flow meter | 76800 | 201933 |
| LTW-MT-2113-03 | LTW | 2113 | LTW-MX-02 | 6 | Corvane | TS-5 room sensor hub | 76800 | 201934 |
| LTW-MT-2113-04 | LTW | 2113 | LTW-MX-02 | 7 | Danvik | VL-2 valve actuator | 76800 | 201935 |
| LTW-MT-2113-05 | LTW | 2113 | LTW-MX-02 | 8 | Corvane | TS-5 room sensor hub | 76800 | 201936 |
| LTW-MT-2113-06 | LTW | 2113 | LTW-MX-02 | 9 | Elmore | Q3 flow meter | 76800 | 201937 |
| LTW-MT-2113-07 | LTW | 2113 | LTW-MX-02 | 10 | Corvane | FC-12 fan coil ctlr | 76800 | 201938 |
| CUP-MT-2121-01 | CUP | 2121 | CUP-MX-01 | 4 | Elmore | Q3 flow meter | 38400 | 201939 |
| CUP-MT-2121-02 | CUP | 2121 | CUP-MX-01 | 5 | Corvane | FC-12 fan coil ctlr | 38400 | 201940 |
| CUP-MT-2121-03 | CUP | 2121 | CUP-MX-01 | 6 | Corvane | FC-12 fan coil ctlr | 38400 | 201941 |
| CUP-MT-2121-04 | CUP | 2121 | CUP-MX-01 | 7 | Danvik | VL-2 valve actuator | 38400 | 201942 |
| CUP-MT-2121-05 | CUP | 2121 | CUP-MX-01 | 8 | Elmore | Q3 flow meter | 38400 | 201943 |
| CUP-MT-2121-06 | CUP | 2121 | CUP-MX-01 | 9 | Corvane | FC-12 fan coil ctlr | 38400 | 201944 |
| CUP-MT-2121-07 | CUP | 2121 | CUP-MX-01 | 10 | Danvik | VL-2 valve actuator | 38400 | 201945 |
| CUP-MT-2121-08 | CUP | 2121 | CUP-MX-01 | 11 | Corvane | TS-5 room sensor hub | 38400 | 201946 |
| CMB-MT-2131-01 | CMB | 2131 | CMB-MX-01 | 4 | Corvane | TS-5 room sensor hub | 38400 | 201947 |
| CMB-MT-2131-02 | CMB | 2131 | CMB-MX-01 | 5 | Elmore | Q3 flow meter | 38400 | 201948 |
| CMB-MT-2131-03 | CMB | 2131 | CMB-MX-01 | 6 | Corvane | TS-5 room sensor hub | 38400 | 201949 |
| CMB-MT-2131-04 | CMB | 2131 | CMB-MX-01 | 7 | Danvik | VL-2 valve actuator | 38400 | 201950 |
| CMB-MT-2131-05 | CMB | 2131 | CMB-MX-01 | 8 | Corvane | FC-12 fan coil ctlr | 38400 | 201951 |
| CMB-MT-2131-06 | CMB | 2131 | CMB-MX-01 | 9 | Corvane | TS-5 room sensor hub | 38400 | 201952 |
| CMB-MT-2131-07 | CMB | 2131 | CMB-MX-01 | 10 | Corvane | FC-12 fan coil ctlr | 38400 | 201953 |
| CMB-MT-2131-08 | CMB | 2131 | CMB-MX-01 | 11 | Danvik | VL-2 valve actuator | 38400 | 201954 |
| CMB-MT-2131-09 | CMB | 2131 | CMB-MX-01 | 12 | Danvik | VL-2 valve actuator | 38400 | 201955 |
| CTW-MT-2141-01 | CTW | 2141 | CTW-MX-01 | 4 | Corvane | TS-5 room sensor hub | 38400 | 201956 |
| CTW-MT-2141-02 | CTW | 2141 | CTW-MX-01 | 5 | Corvane | TS-5 room sensor hub | 38400 | 201957 |
| CTW-MT-2141-03 | CTW | 2141 | CTW-MX-01 | 6 | Corvane | FC-12 fan coil ctlr | 38400 | 201958 |
| CTW-MT-2141-04 | CTW | 2141 | CTW-MX-01 | 7 | Danvik | VL-2 valve actuator | 38400 | 201959 |

… (5 more rows in the original file)

## CS-112\_rev\_C\_controller\_startup.docx

[Open the file](inputs/CS-112_rev_C_controller_startup.docx) · Word document, 37 KB

#### Field Standard CS-112, revision C

Controller start-up and network connection  
Interbay Mechanical & Controls, Controls Engineering. Effective 16 September 2019.

##### 1. Before you go

1.  Get the job folder and the current register from the office.

2.  Load Workbench and the job database on your laptop.

3.  Check firmware in the box against the job sheet.

##### 2. Start-up

4.  Power the controller. Wait for a steady green STATUS light.

5.  Plug into the second Ethernet port and open Workbench.

6.  Sign in as service. Set the password to the company standard (ask your lead). Write it on a label inside the cover so the next tech can get in.

7.  Set the address, device instance and network number from the register.

8.  Upgrade firmware to the job sheet version. Do this last so the trend history is kept.

9.  Check every point against the point list. Initial the sheet.

##### 3. Network

10. Chain controllers port to port. Keep to eight in a run.

11. One BBMD per building.

12. Turn on foreign device registration on one supervisor so the office can connect for support.

13. If the customer wants certificates, the office will make them and email you the PFX file and its password. Load it and delete the email.

14. If a controller will not come on line, turn off the customer firewall rule and try again.

##### 4. Leaving site

15. Back up the job database to the company share.

16. Leave a copy of the register in the main panel.

17. Have the customer sign the start-up sheet.

| **Rev** | **Date** | **By**     | **Change**           |
|---------|----------|------------|----------------------|
| A       | Mar 2011 | A. Elliott | First issue          |
| B       | Jan 2015 | A. Elliott | Remote support added |
| C       | Sep 2019 | A. Elliott | Certificates added   |

## Coordination\_meeting\_4\_minutes\_2026-07-07.docx

[Open the file](inputs/Coordination_meeting_4_minutes_2026-07-07.docx) · Word document, 38 KB

#### Coordination meeting 4: minutes

Job 26-0418, Stavig Institute building automation network renewal  
Tuesday 7 July 2026, 10:00 to 11:40, plant conference room, CUP  
Minutes by Amy Crawford, Interbay Mechanical & Controls

Present, Interbay: Amy Crawford (project manager), Keoni Hill (crew 1 lead), Randy Dominguez (crew 2 lead).  
Present, Institute: Terrence Warren (OT security), Anita Wilson (identity services), Abigail Gutierrez (comparative medicine facilities), Stephen Lucas (biosafety), Katherine Santiago (fire and life safety).

##### 1. Cutover dates

Dates below are agreed with each building. The order between buildings is fixed by their calendars. The sequence for the server and the hubs is still open and will come from the implementation guide.

| **Building** | **Cutover**                  | **When Corvane equipment may be restarted**                                                                                                                                                                                                                                          |
|--------------|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ADM          | Mon 24 to Fri 28 Aug 2026    | Any weeknight after 19:00, any time at weekends. All year.                                                                                                                                                                                                                           |
| LTW          | Mon 14 to Fri 25 Sep 2026    | Sunday to Thursday nights, 22:00 to 04:00. 48 hours notice to lab managers. All year.                                                                                                                                                                                                |
| CUP          | Mon 28 Sep to Fri 2 Oct 2026 | No controller restarts 15 June to 18 September, any year (cooling season). Outside that, any night with an operator in the plant. The MX supervisor is separate: it does not run the plant, and it can be restarted on any Tuesday, 02:00 to 04:00, all year, with five days notice. |
| CMB          | Sat 24 and Sun 25 Oct 2026   | Filter-change weekends only. The ones on the calendar are 24-25 Oct 2026, 17-18 Apr 2027 and 23-24 Oct 2027.                                                                                                                                                                         |
| CTW          | Sat 14 to Sun 22 Nov 2026    | During the annual decontamination and recertification shutdown only. This year 14-22 Nov. Next year 4-12 Dec 2027.                                                                                                                                                                   |

##### 2. Comparative Medicine

Abigail: the restriction covers every Corvane device in the building, supervisor included. Animals are moved out of the affected rooms for those weekends and cannot be moved at other times. "Not one restart outside them, for any reason short of a failed controller." Two days is all there is. Access from 06:00 Saturday, rooms back by 18:00 Sunday.

##### 3. Containment Wing

Stephen: same rule, every device in the building. Room pressure excursions while the wing is in use are reportable. The wing is tested and released by the certifier on the last day of the shutdown. Nothing on the controls side may change after release. The December 2027 dates are set by the certifier and could move later by a week or two. They will not move earlier.

##### 4. Laboratory Tower

Katherine: smoke control had its annual acceptance test on 12 May 2026, witnessed by Seattle Fire. Next is due May 2027. Faults show at the station in the fire control room and ring through to campus security.  
Amy: the register has every Corvane controller going to 5.2.4 in our price. Keoni and Randy to confirm hours.

##### 5. Certificates

Terrence: the Institute will issue the certificates. Anita to write up what identity services can offer. Any request to identity services for something new has to come from Terrence's office with his signature. He can sign the same day if he has it in writing with the reason.

##### 6. Network

New zones go live 3 August. Institute network group will load firewall rules from our list and will not write them for us. They need the list seven calendar days before the first device moves. SC network number 4100 is reserved for the new network. Existing BACnet/IP stays 2001. Institute network group will patch and re-assign ports on the night if a crew lead calls it in.

##### 7. Other business

The energy analytics feed from the BAS server to Bellwether Energy (203.0.113.40, HTTPS) is approved by the Institute and stays. Contract runs to December 2027.  
Abigail asked who her staff call after handover when a controller fails at night. Amy to make sure the guide covers it.  
One of the energy group at the Institute reads trend data off the BAS from his own laptop. Terrence did not know. To be looked at.

Next meeting: Tuesday 21 July 2026, 10:00.

## Corvane\_MN5-SEC-REF\_5.2.4.pdf

[Open the file](inputs/Corvane_MN5-SEC-REF_5.2.4.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Corvane Controls  MN5-SEC-REF  5.2.4
Page 1
Meridian 5 Network Security Reference
Corvane Controls. Document MN5-SEC-REF, release 5.2.4, May 2026.
For M5 Server, MX supervisors and VC, LC and AC controllers.
1 Products and limits
Model
Type
BACnet/SC
Ethernet
Hub rating
(connections)
Max local
password
M5 Server
Windows server software
From 5.0
Host
1,000
Directory or 64
MX-460
Supervisor, 3 MS/TP ports
From 5.0
2 separate ports
250
32
MX-460/SM
Supervisor, smoke control
See 1.2
2 separate ports
n/a
32
MX-220
Supervisor, 3 MS/TP ports
From 5.0
1 port
100
32
AC-80
Air handler and plant
controller
From 5.0
2-port
pass-through
n/a
32
AC-80/SM
Smoke control controller
See 1.2
2-port
pass-through
n/a
32
VC-40
VAV controller
From 5.0
2-port
pass-through
n/a
32
LC-24
Laboratory controller
From 5.0
2-port
pass-through
n/a
32
VC-20
VAV controller, discontinued
2018
None
2-port
pass-through
n/a
8
1.1 The hub rating is a hard limit. Further connections are refused. Corvane recommends planning to no more
than 80 percent of it.
1.2 /SM models are sold in a listed smoke control configuration. Firmware 4.8.3 is the release for that
configuration. It remains supported. It does not include BACnet/SC. See the listing data sheet SM-LDS-07.
1.3 VC-20 last firmware is 3.7.1. There is no upgrade path. VC-20 has no BACnet/SC, and its Telnet service
cannot be turned off.
1.4 Pass-through controllers carry traffic for the devices wired after them. No more than 8 controllers should be
wired in one chain. The second port can be disabled in Workbench. While a controller is restarting or without
power, nothing passes through it.
1.5 The two Ethernet ports on an MX-460 have separate addresses. The MX-460 does not forward IP traffic
between them.

--- page 2 of 4 ---
Corvane Controls  MN5-SEC-REF  5.2.4
Page 2
2 Ports and services
Port
Service
Where
Notes
UDP 47808
BACnet/IP
All models
Can be disabled per port on 5.x
TCP 47808
BACnet/SC (WebSocket over TLS
1.3)
Hub only, unless direct
connections are on
Nodes always connect outward to the
hub
TCP 443
Web pages and Workbench
All 4.x and 5.x models, M5 Server
From 5.2, MX supervisors also push
nightly archives to the server on this
port
TCP 80
Web redirect
All 4.x and 5.x models
Can be disabled
TCP 21
Nightly archive, MX to server
4.x to 5.1
Removed in 5.2
TCP 23
Telnet
VC-20
Cannot be disabled
UDP 123
NTP client
5.x models, 4.9
Off when shipped
TCP 6514
Syslog over TLS, client
MX and M5 Server from 5.2
Controllers report events through their
supervisor
3 BACnet/SC operation
3.1 A BACnet/SC network has one primary hub and one failover hub. Every node holds one connection, to the
primary if it can be reached and otherwise to the failover. A node tries the failover after 10 seconds and returns
to the primary by itself. Each supervisor and the M5 Server count as nodes.
3.2 Any MX on 5.x, and the M5 Server, can be configured as a hub. A hub needs a valid certificate like any
other node. A supervisor or server acting as a hub makes its own connection as a node as well.
3.3 When a connection is opened, each side checks the other's certificate. The certificate is accepted if the
current time is between its Not Before and Not After dates and it chains to a certificate held in one of the two
issuer slots. Intermediate certificates sent by the peer are used to complete the chain. The subject name and
serial number are not compared with any list, except as in 3.5. An open connection is not checked again until it
is closed and reopened.
3.4 Issuer slots. Each node has two. Either or both may be filled. Contents can be changed without a restart.
3.5 Hub block list. A hub can hold up to 64 certificate serial numbers that it will refuse. The list is local to that
hub. Corvane devices do not read certificate revocation lists and do not use OCSP.
3.6 Direct connections between nodes are off when shipped. They are not needed for normal operation.
3.7 If a node has no hub connection, its own control loops keep running. Values it receives from other
controllers are held for 60 seconds and then go to the default set in the application.
4 Keys and certificates
4.1 From 5.0, a controller can generate an ECDSA P-256 key pair and a signing request. This is done from
Workbench with the controller in service. It does not interrupt control.
4.2 The private key cannot be exported. It is kept through upgrades from one 5.x release to another and
through restarts. A factory reset erases it.
4.3 Workbench can also import a key and certificate as a PKCS#12 file.
4.4 A signed certificate is loaded with the controller in service. It takes effect at the next restart. BACnet/SC
settings also take effect at the next restart. A firmware upgrade, a loaded certificate and changed settings can
all be applied in one restart.

--- page 3 of 4 ---
Corvane Controls  MN5-SEC-REF  5.2.4
Page 3
4.5 Workbench shows the serial number and expiry date of the certificate in use and of any certificate waiting
for a restart. The M5 Server raises an alarm 60 days before a certificate on its site list expires.
4.6 Configuration backups do not contain private keys. A replacement controller needs its own key and
certificate.
5 Time
5.1 As shipped, controllers and supervisors take their time from the BACnet time synchronization message the
M5 Server sends to all devices at five minutes past each hour.
5.2 From 4.9, each model also has an NTP client. It is off when shipped. It accepts two server entries, as IPv4
addresses only. It polls at start-up and every 15 minutes.
5.3 An MX supervisor can answer NTP requests from other devices. Off when shipped.
Model
Clock without power
MX-460, MX-220
Battery, about 5 years
AC-80
Capacitor, about 72 hours
VC-40, LC-24
None. Clock starts at 2000-01-01 00:00 when power returns. A restart by command
keeps the time
6 Routing
6.1 Each MX can run BACnet/IP, BACnet/SC and MS/TP together, and can route between them. On an
MX-220, BACnet/IP and BACnet/SC can both run on its one Ethernet port. Each network is given a network
number.
6.2 The Route setting is made for each pair of networks on the MX. It is Enabled for every pair when shipped.
6.3 The M5 Server runs BACnet/IP or BACnet/SC or both. It does not route.
6.4 An MX can act as a BACnet/IP Broadcast Management Device (BBMD) and can accept foreign device
registrations. Both are off when shipped. Foreign device registration has no password.
7 Accounts
7.1 Every device ships with one account, service, with a published password. It can be disabled once another
administrator account exists. Five failed sign-ins lock an account for 15 minutes. VC-20 has only the service
account and does not lock.
7.2 The M5 Server can use a directory over LDAP or LDAPS and map directory groups to roles.
8 Upgrading to 5.2.4
8.1 5.2.4 is the current security release. It corrects a fault that let a user without an account read and change
settings over TCP 443 (Corvane advisory CV-2026-03, rated high). Releases 4.9 to 5.2.3 are affected.
From
Path
Time per device
Restart
4.9.x
Direct to 5.2.4
VC-40, LC-24 12 min; AC-80 18 min; MX 30 min
One
5.0.x, 5.1.x
Direct to 5.2.4
VC-40, LC-24 9 min; AC-80 14 min; MX 25 min
One
4.8.x (/SM)
See 1.2
n/a
n/a

--- page 4 of 4 ---
Corvane Controls  MN5-SEC-REF  5.2.4
Page 4
8.2 The last 4 minutes of each upgrade are the restart. Outputs go to their configured fail position for up to 40
seconds of it. Workbench can upgrade up to 12 devices at once from one station.
8.3 An upgrade from 4.x to 5.x keeps the application, addresses and schedules. It returns these settings to the
shipped value: service account (enabled), Route (Enabled, all pairs), web redirect on TCP 80 (on), second
Ethernet port (enabled), NTP client (off). An upgrade from 5.x changes none of them.
8.4 A controller upgraded to 5.x stays on BACnet/IP until BACnet/SC is turned on.
9 BACnet/SC set-up in Workbench
9.1 For each node: Network > Secure Connect > set Network number, Primary hub (wss://address:47808),
Failover hub (wss://address:47808). Security > Certificates > Issuer 1, Issuer 2, Operational.
9.2 For each hub: also Secure Connect > Hub function > On. Status > Hub shows the list of connected nodes
with serial number and time of connection.
9.3 For each node, Status > Secure Connect shows Connected to primary, Connected to failover, or Not
connected with a reason code: 21 cannot reach hub, 34 peer certificate not trusted, 35 peer certificate outside
dates, 36 own certificate missing, 40 refused by hub limit, 41 refused by block list.
9.4 When Secure Connect shows Connected to primary, turn BACnet/IP off on that node if it is not needed:
Network > BACnet/IP > Off. This change does not need a restart.
10 Document history
Issue
Date
Change
5.0
Feb 2024
First issue with BACnet/SC
5.1
Jan 2025
Hub block list added
5.2
Feb 2026
FTP archive removed. Syslog over TLS added
5.2.4
May 2026
Section 8 revised for CV-2026-03
```

## Corvane\_SM-LDS-07\_smoke\_control\_listing.pdf

[Open the file](inputs/Corvane_SM-LDS-07_smoke_control_listing.pdf) · PDF, 3 KB

```
Corvane Controls  SM-LDS-07
Page 1
Listing Data Sheet SM-LDS-07
Corvane Controls. Meridian smoke control system. Sheet 1 of 1, revised October 2023.
The equipment below, in the combination shown, is listed to UL 864, Control Units and Accessories for Fire
Alarm Systems, product category UUKL (smoke control system equipment).
Equipment
Hardware
Firmware
Function
MX-460/SM
Rev C
4.8.3
Supervisor, smoke control sequences
AC-80/SM
Rev C, D
4.8.3
Fan and damper control with end-switch proof
FP-12
Rev B
2.6.0
Gateway to firefighters' smoke control station
Communication
BACnet/IP, UDP 47808, over the building Ethernet network. All equipment in the table is to be in the same IP
subnet. Loss of communication with any AC-80/SM for more than 200 seconds is reported as a trouble at the
smoke control station.
Self-test
Dedicated smoke control equipment is exercised automatically once a week. The supervisor records the result.
Notes
1. Equipment, hardware revisions and firmware not in the table are not part of the listed configuration.
2. Other Meridian equipment may be connected to the same Ethernet network.
3. Installation wiring is to follow drawing SM-WD-11 and the approved project drawings.
```

## Exhibit\_F\_OT\_Security\_Requirements\_r2.pdf

[Open the file](inputs/Exhibit_F_OT_Security_Requirements_r2.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
SI-C-2026-118  Exhibit F rev 2
Page 1
Stavig Institute for Infectious Disease Research
Contract SI-C-2026-118, Building Automation Network Renewal
Exhibit F: Operational Technology Security
Requirements
Issued 4 March 2026, revision 2. Owner: Terrence Warren, OT Security Manager.
F-1 Application
These requirements apply to every networked device, server, workstation and tool the Contractor installs, upgrades,
reconnects or leaves in service under this Contract, in all five buildings: Administration (ADM), Laboratory Tower
(LTW), Central Utility Plant (CUP), Comparative Medicine (CMB) and Containment Wing (CTW). "Shall" is mandatory.
Anything that departs from a "shall" is a deviation and is handled under F-10.
F-2 Zones
F-2.1
OT devices shall sit in the zones listed in Appendix A. Zones are separate VLANs. All traffic between zones, and
between any zone and the rest of the Institute network, passes through the OT firewall.
F-2.2
Devices that cannot meet F-3.1 shall not share a zone with devices that do.
F-2.3
The BAS server moves to OT-SERVERS as part of this work. The Institute will re-address it; its new address is
in Appendix A.
F-3 Communications
F-3.1
All BACnet traffic shall be encrypted and mutually authenticated using BACnet Secure Connect (BACnet/SC).
F-3.2
The OT firewall denies by default. Each permitted flow shall be requested as a separate rule giving source,
destination, protocol, port, direction, purpose and an owner. Rules using "any" for source, destination or port will
be returned.
F-3.3
No OT device shall reach the internet, except a named server to a named destination for a purpose the Institute
has approved.
F-3.4
Remote support shall use the Institute jump host with multi-factor authentication. Modems, cellular gateways,
remote-desktop relays and vendor appliances are not permitted.
F-3.5
Telnet, FTP, plain HTTP and unencrypted LDAP shall not be used.
F-4 Network access
F-4.1
Unused switch ports shall be shut and placed in VLAN 999. Unused Ethernet ports on controllers shall be
disabled.
F-4.2
Access ports in OT zones shall have port security enabled with a maximum of one MAC address.
F-4.3
No wireless access points or wireless bridges shall be connected to OT zones.
F-5 Certificates and keys
F-5.1
Device certificates shall be issued by a certification authority operated by Institute Identity Services. Self-signed
certificates and contractor-operated authorities are not permitted.
F-5.2
Device certificates shall be valid for no more than 397 calendar days.

--- page 2 of 3 ---
SI-C-2026-118  Exhibit F rev 2
Page 2
F-5.3
Device certificates shall be renewed, and the new certificate in use, no later than 30 calendar days before the old
one expires.
F-5.4
Private keys shall be generated on the device that uses them and shall never leave it.
F-5.5
When a device is lost, stolen or retired its certificate shall be revoked within 24 hours and shall no longer be
accepted by any OT device.
F-5.6
Keys shall be ECDSA P-256 or stronger.
F-6 Accounts
F-6.1
Manufacturer default accounts shall be disabled. Where that is not possible the password shall be changed.
F-6.2
Local passwords shall be unique to each device, at least 14 characters, and stored only in the Institute password
vault. Passwords shall not be written in documents, on labels or in configuration file names.
F-6.3
Operators shall sign in to the BAS server with their own Institute account. Shared operator accounts are not
permitted.
F-7 Software
F-7.1
Every device shall be at the manufacturer's current security release at handover.
F-7.2
After handover, security fixes the manufacturer rates high or critical shall be applied within 30 days of release.
F-8 Time and logging
F-8.1
OT devices shall keep time within 5 seconds of the Institute time servers.
F-8.2
Supervisors and servers shall send security events to the Institute log collector over TLS.
F-9 Handover
F-9.1
The Contractor shall hand over, for each device: as-left configuration backup, firmware version, address,
certificate serial number and expiry date, and the results of acceptance tests.
F-10 Deviations
F-10.1 A deviation shall be requested in writing to the OT Security Manager. The request shall state the requirement, the
devices affected, the reason, the compensating measures and an end date. No deviation is granted for more than
12 months at a time; it may be renewed.
F-10.2 Requests are decided within 5 business days. Work that depends on a deviation shall not start until it is approved.

--- page 3 of 3 ---
SI-C-2026-118  Exhibit F rev 2
Page 3
Appendix A: Zones and addresses
VLAN
Zone
Subnet
Use
40
OT-LEGACY
10.40.0.0/20
Existing BAS network. Stays in service for devices that cannot meet F-3.1
41
OT-SECURE
10.41.0.0/22
BACnet/SC controllers and supervisors. Third octet by building: ADM .0,
LTW .1, CUP and CMB .2, CTW .3
42
OT-SERVERS
10.42.0.0/27
BAS server sdc-bas01, new address 10.42.0.10
43
OT-ACCESS
10.43.0.0/28
Jump host sdc-ot-jump01, 10.43.0.10
999
Unused
none
Parking VLAN for shut ports
Addresses within each subnet are assigned by the Contractor from .20 upward and returned in the handover record. The
zones will be live on the firewall and all building switches by 3 August 2026.
Appendix B: Institute services available to OT
Service
Address
Protocol and port
Time, primary and secondary
10.10.0.21, 10.10.0.22
NTP, UDP 123
Directory
10.10.0.11, 10.10.0.12
LDAP TCP 389, LDAPS TCP 636
Mail relay
10.10.0.35
SMTP submission with TLS, TCP 587
Backup share
10.10.0.60
SMB 3, TCP 445
Windows updates
10.10.0.70
TCP 8531
Log collector
10.10.0.80
Syslog over TLS, TCP 6514
After-hours call-out
10.10.5.20
HTTPS, TCP 8443
Operator workstations
10.10.22.0/27
Facilities control desk. Reached from the Institute
desktop network
Support staff entry to jump host
VPN pool 10.10.200.0/24
RDP TCP 3389 with MFA at the VPN
Institute desktops are in 10.10.0.0/16. Guest wireless is 172.20.0.0/16.
```

## FW\_Stavig\_certificates\_for\_BAS\_controllers.eml

[Open the file](inputs/FW_Stavig_certificates_for_BAS_controllers.eml) · email, 3 KB

```
From: Amy Crawford <amy.crawford@interbay-mc.com>
To: Astrid Elliott <astrid.elliott@interbay-mc.com>
Cc: Keoni Hill <keoni.hill@interbay-mc.com>, Randy Dominguez <randy.dominguez@interbay-mc.com>
Date: Fri, 10 Jul 2026 14:26:08 -0700
Subject: FW: Stavig - certificates for the BAS controllers

Astrid,

Anita's write-up on certificates, below. Her CA certificate details are saved in the job folder as Stavig_Device_Issuing_CA_02.txt. She would like a yes so she can plan for the volume.

Amy

Amy Crawford
Project Manager, Interbay Mechanical & Controls


-------- Forwarded --------
From: Anita Wilson, Identity Services, Stavig Institute
Sent: Friday, July 10, 2026 11:52 AM
To: Amy Crawford
Subject: Stavig - certificates for the BAS controllers

Amy,

Following up from Tuesday.

What I suggest is that you use our Device Issuing CA 02. It is already running, it is already approved under Exhibit F, and there is nothing to set up. It has about 6,400 live certificates on it today: staff laptops, phones, printers, badge readers. A couple of hundred controllers is no trouble.

How it works:

- Your crews send us the signing requests in a batch, we check them against a list of devices you give us, and we send back the signed certificates.
- Turnaround is 3 business days. Requests that reach us by 10:00 on a Monday come back on Thursday.
- Signing takes two people in the room. We do it Monday to Friday, 8:00 to 5:00. We have no weekend or evening cover and I cannot get it.
- A certificate is valid from the moment we sign it. We cannot post-date one.

The template we would use is SI-Device-Auth:

    Key algorithm          ECDSA P-256
    Validity               397 days
    Subject                taken from the request
    Key usage              Digital Signature
    Extended key usage     Client Authentication (1.3.6.1.5.5.7.3.2)
    Publish to directory   No

I will send the Root CA G2 certificate and the CA 02 certificate together, so your crews can fill both of the issuer slots that Corvane describes.

The other thing we could do is stand up a separate issuing CA under Root CA G2 just for the building system. It would have its own template, a copy of the one above with whatever settings you need changed. We would give it five years. That takes 15 business days from the day a signed request reaches us, because of the key ceremony, and nothing can be signed until it is done. I do not see that you need it, but it is there.

Let me know which.

Anita
```

## N-101\_BAS\_network\_riser\_existing.png

[Open the file](inputs/N-101_BAS_network_riser_existing.png) · picture, 161 KB

Picture, 1537 x 886 pixels (161 KB).

## Site\_walk\_notes\_2026-07-09.docx

[Open the file](inputs/Site_walk_notes_2026-07-09.docx) · Word document, 37 KB

#### Stavig site walk notes, both crews

Keoni Hill, 9 July 2026. Goes with the register. Things that did not fit in a column.

##### ADM

- MX-220 is in B104 on house power. No UPS. Building is not on the generator.

- Server is a VM in the Institute data center next door. UPS and generator.

- Service password is on a label inside most of the VAV covers. Same one everywhere, same one as our other jobs.

- AHU-2 panel door does not close. Told facilities.

##### LTW

- MX-460/SM and the FP-12 are in the fire control room behind the fire alarm panel. Key from campus security.

- MX-220 in 108, house power, generator picks it up in about 10 seconds. No UPS, so it drops and comes back.

- L3, L7 and L11: the smoke damper controllers are daisy-chained with the VAVs. Chain order in the register is right, we traced it. At L11 the VAVs are first, then the two smoke controllers.

- L7 closet: switch is full. Port 22 goes to an old desktop on the floor behind the rack, powered on, login screen says ENG-WS-OLD. 10.40.0.31. Nobody on site claims it.

- Last VAV on L1 is above the public corridor outside the cafe. Second Ethernet port is open and you can reach it off a chair.

##### CUP

- MX-460 is in the control room, on UPS, and the plant is on the generator.

- Chiller 2 panel has a cellular modem with an antenna stuck to the side, wired to the chiller gateway's second port. Plant operator says Norhaven put it in for the service contract.

- VC-20s serve the operator offices and the break room. They are after the two AC-80s on the same run.

- Four spares in the cage, all still at 4.9.6.

##### CMB

- MX-460 in 121, UPS and generator.

- All the LC-24s in one run on floor 1 (cmb-01-sw1 port 6) are still 4.9.6. The last upgrade visit ran out of time. Everything else in the building is on 5.

- One LC-24 was swapped in March. The old one went to a shop for repair and nobody can tell me which shop.

- Asked Corvane for spare LC-24s. They quote 16 weeks.

##### CTW

- MX-220 in the interstitial, UPS and generator. Everything in the wing is 4.9.6, MX is 4.9.8.

- Escort needed even in shutdown. No phones past the second door, so the guide has to work on paper.

##### Crews

Eight techs across two crews. All good on BACnet and MS/TP. Nobody has set up Secure Connect or handled a certificate before, me included. Two are second-year apprentices.

## Stavig\_Device\_Issuing\_CA\_02.txt

[Open the file](inputs/Stavig_Device_Issuing_CA_02.txt) · text, 3 KB

```
Certificate:
    Data:
        Version: 3 (0x2)
        Serial Number:
            5b:21:c0:e7:74:3a:9d:18:f0:b6
        Signature Algorithm: ecdsa-with-SHA384
        Issuer: C = US, ST = Washington, L = Seattle, O = Stavig Institute for Infectious Disease Research, CN = Stavig Root CA G2
        Validity
            Not Before: Jun 30 17:04:11 2022 GMT
            Not After : Jun 30 17:04:11 2027 GMT
        Subject: C = US, ST = Washington, L = Seattle, O = Stavig Institute for Infectious Disease Research, CN = Stavig Device Issuing CA 02
        Subject Public Key Info:
            Public Key Algorithm: id-ecPublicKey
                Public-Key: (384 bit)
                pub:
                    04:d9:f4:81:af:dd:05:36:7a:5b:d4:03:91:21:8b:
                    30:eb:05:49:a2:b7:d4:91:d6:de:ed:c2:56:43:14:
                    11:5e:1c:a8:bd:f2:5c:b3:6a:51:e3:61:2d:17:64:
                    0e:0d:d0:19:f8:28:72:12:cc:eb:c4:ca:c4:47:fb:
                    1b:a3:f8:cd:95:07:95:5e:d3:ec:88:a8:a0:b5:40:
                    66:78:2e:ec:93:85:73:f2:55:d1:c6:b6:88:41:45:
                    72:d8:ee:11:cd:0e:db
                ASN1 OID: secp384r1
                NIST CURVE: P-384
        X509v3 extensions:
            X509v3 Basic Constraints: critical
                CA:TRUE, pathlen:0
            X509v3 Key Usage: critical
                Certificate Sign, CRL Sign
            X509v3 Subject Key Identifier: 
                E4:56:0C:83:39:B7:DA:64:7E:0C:52:6B:66:48:98:E6:3C:BD:00:DF
            X509v3 Authority Key Identifier: 
                90:83:65:72:4E:7B:58:52:06:07:27:C2:15:70:90:65:09:9D:D2:AD
            X509v3 CRL Distribution Points: 
                Full Name:
                  URI:http://pki.stavig.internal/g2/root.crl
    Signature Algorithm: ecdsa-with-SHA384
    Signature Value:
        30:66:02:31:00:aa:48:a8:f2:b7:5d:6a:4c:97:08:10:ca:9b:
        b6:2a:29:0e:6c:9e:02:10:fe:fa:70:cb:8e:df:27:36:2e:39:
        6b:83:07:4a:d5:17:b8:23:36:45:7b:57:a2:94:37:8a:41:02:
        31:00:a7:1e:e7:c4:1d:88:88:a0:7e:b3:92:08:b4:8a:d8:dd:
        cd:7b:7f:42:56:5d:7a:a4:6b:a0:b2:07:fc:65:8b:ea:f4:e0:
        e6:e5:77:16:de:b2:90:46:bd:8d:5c:be:e6:9f
-----BEGIN CERTIFICATE-----
MIIC+TCCAn6gAwIBAgIKWyHA53Q6nRjwtjAKBggqhkjOPQQDAzCBizELMAkGA1UE
BhMCVVMxEzARBgNVBAgMCldhc2hpbmd0b24xEDAOBgNVBAcMB1NlYXR0bGUxOTA3
BgNVBAoMMFN0YXZpZyBJbnN0aXR1dGUgZm9yIEluZmVjdGlvdXMgRGlzZWFzZSBS
ZXNlYXJjaDEaMBgGA1UEAwwRU3RhdmlnIFJvb3QgQ0EgRzIwHhcNMjIwNjMwMTcw
NDExWhcNMjcwNjMwMTcwNDExWjCBlTELMAkGA1UEBhMCVVMxEzARBgNVBAgMCldh
c2hpbmd0b24xEDAOBgNVBAcMB1NlYXR0bGUxOTA3BgNVBAoMMFN0YXZpZyBJbnN0
aXR1dGUgZm9yIEluZmVjdGlvdXMgRGlzZWFzZSBSZXNlYXJjaDEkMCIGA1UEAwwb
U3RhdmlnIERldmljZSBJc3N1aW5nIENBIDAyMHYwEAYHKoZIzj0CAQYFK4EEACID
YgAE2fSBr90FNnpb1AORIYsw6wVJorfUkdbe7cJWQxQRXhyovfJcs2pR42EtF2QO
DdAZ+ChyEszrxMrER/sbo/jNlQeVXtPsiKigtUBmeC7sk4Vz8lXRxraIQUVy2O4R
zQ7bo4GgMIGdMBIGA1UdEwEB/wQIMAYBAf8CAQAwDgYDVR0PAQH/BAQDAgEGMB0G
A1UdDgQWBBTkVgyDObfaZH4MUmtmSJjmPL0A3zAfBgNVHSMEGDAWgBSQg2VyTntY
UgYHJ8IVcJBlCZ3SrTA3BgNVHR8EMDAuMCygKqAohiZodHRwOi8vcGtpLnN0YXZp
Zy5pbnRlcm5hbC9nMi9yb290LmNybDAKBggqhkjOPQQDAwNpADBmAjEAqkio8rdd
akyXCBDKm7YqKQ5sngIQ/vpwy47fJzYuOWuDB0rVF7gjNkV7V6KUN4pBAjEApx7n
xB2IiKB+s5IItIrY3c17f0JWXXqka6CyB/xli+r04ObldxbespBGvY1cvuaf
-----END CERTIFICATE-----
```

## bas\_flow\_rollup\_2026-06-08\_to\_2026-07-12.csv

[Open the file](inputs/bas_flow_rollup_2026-06-08_to_2026-07-12.csv) · CSV table, 765 KB

| date | first\_seen | last\_seen | src\_ip | dst\_ip | proto | dst\_port | sessions | packets | bytes | action |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-08 | 00:00:00 | 23:59:30 | 10.40.0.10 | 10.40.7.30 | UDP | 47808 | 1 | 1384 | 123176 | permit |
| 2026-06-08 | 00:00:01 | 23:59:46 | 10.40.0.10 | 10.40.1.48 | UDP | 47808 | 1 | 1313 | 128674 | permit |
| 2026-06-08 | 00:00:01 | 23:59:00 | 10.40.0.10 | 10.40.2.33 | UDP | 47808 | 1 | 1392 | 148944 | permit |
| 2026-06-08 | 00:00:01 | 23:59:16 | 10.40.0.10 | 10.40.2.43 | UDP | 47808 | 1 | 1467 | 151101 | permit |
| 2026-06-08 | 00:00:01 | 23:59:07 | 10.40.5.24 | 10.40.5.31 | UDP | 47808 | 1 | 2868 | 226572 | permit |
| 2026-06-08 | 00:00:01 | 23:59:29 | 10.40.5.30 | 10.40.5.31 | UDP | 47808 | 1 | 2892 | 202440 | permit |
| 2026-06-08 | 00:00:01 | 23:59:20 | 10.40.5.45 | 10.40.5.31 | UDP | 47808 | 1 | 2838 | 198660 | permit |
| 2026-06-08 | 00:00:02 | 23:59:37 | 10.40.0.10 | 10.40.1.38 | UDP | 47808 | 1 | 1326 | 156468 | permit |
| 2026-06-08 | 00:00:03 | 23:59:47 | 10.40.0.10 | 10.40.2.52 | UDP | 47808 | 1 | 5812 | 581200 | permit |
| 2026-06-08 | 00:00:03 | 23:59:11 | 10.40.0.10 | 10.40.5.30 | UDP | 47808 | 1 | 1355 | 161245 | permit |
| 2026-06-08 | 00:00:03 | 23:59:09 | 10.40.2.1 | 10.40.2.74 | UDP | 47808 | 1 | 2880 | 213120 | permit |
| 2026-06-08 | 00:00:03 | 23:59:32 | 10.40.7.33 | 10.40.7.37 | UDP | 47808 | 1 | 2841 | 213075 | permit |
| 2026-06-08 | 00:00:04 | 23:59:31 | 10.40.0.10 | 10.40.1.58 | UDP | 47808 | 1 | 1482 | 176358 | permit |
| 2026-06-08 | 00:00:04 | 23:59:18 | 10.40.0.10 | 10.40.2.78 | UDP | 47808 | 1 | 1487 | 165057 | permit |
| 2026-06-08 | 00:00:04 | 23:59:25 | 10.40.2.2 | 10.40.2.1 | UDP | 47808 | 1 | 8640 | 622080 | permit |
| 2026-06-08 | 00:00:05 | 23:59:07 | 10.40.0.10 | 10.40.1.44 | UDP | 47808 | 1 | 1322 | 141454 | permit |
| 2026-06-08 | 00:00:05 | 23:59:46 | 10.40.0.10 | 10.40.2.63 | UDP | 47808 | 1 | 1331 | 134431 | permit |
| 2026-06-08 | 00:00:06 | 23:59:30 | 10.40.0.10 | 10.40.2.59 | UDP | 47808 | 1 | 1456 | 152880 | permit |
| 2026-06-08 | 00:00:06 | 23:59:58 | 10.40.0.10 | 10.40.5.20 | UDP | 47808 | 1 | 1430 | 154440 | permit |
| 2026-06-08 | 00:00:07 | 23:59:44 | 10.40.0.10 | 10.40.2.2 | UDP | 47808 | 1 | 5600 | 599200 | permit |
| 2026-06-08 | 00:00:07 | 23:59:16 | 10.40.0.10 | 10.40.5.21 | UDP | 47808 | 1 | 1360 | 145520 | permit |
| 2026-06-08 | 00:00:08 | 23:59:50 | 10.40.0.10 | 10.40.1.32 | UDP | 47808 | 1 | 5640 | 513240 | permit |
| 2026-06-08 | 00:00:08 | 23:59:52 | 10.40.0.10 | 10.40.2.86 | UDP | 47808 | 1 | 5584 | 513728 | permit |
| 2026-06-08 | 00:00:08 | 23:59:03 | 10.40.7.30 | 10.40.7.36 | UDP | 47808 | 1 | 2821 | 217217 | permit |
| 2026-06-08 | 00:00:09 | 23:59:58 | 10.40.0.10 | 10.40.2.29 | UDP | 47808 | 1 | 1406 | 137788 | permit |
| 2026-06-08 | 00:00:09 | 23:59:45 | 10.40.0.10 | 10.40.2.69 | UDP | 47808 | 1 | 1391 | 132145 | permit |
| 2026-06-08 | 00:00:09 | 23:59:37 | 10.40.0.10 | 10.40.4.22 | UDP | 47808 | 1 | 5832 | 694008 | permit |
| 2026-06-08 | 00:00:09 | 23:59:34 | 10.40.0.10 | 10.40.7.27 | UDP | 47808 | 1 | 1402 | 138798 | permit |
| 2026-06-08 | 00:00:10 | 23:59:30 | 10.40.0.10 | 10.40.1.29 | UDP | 47808 | 1 | 1411 | 158032 | permit |
| 2026-06-08 | 00:00:10 | 23:59:07 | 10.40.0.10 | 10.40.2.32 | UDP | 47808 | 1 | 1311 | 153387 | permit |
| 2026-06-08 | 00:00:10 | 23:59:00 | 10.40.0.10 | 10.40.5.37 | UDP | 47808 | 1 | 1332 | 122544 | permit |
| 2026-06-08 | 00:00:10 | 23:59:46 | 10.40.7.35 | 10.40.7.37 | UDP | 47808 | 1 | 2800 | 196000 | permit |
| 2026-06-08 | 00:00:11 | 23:59:24 | 10.40.0.10 | 10.40.1.54 | UDP | 47808 | 1 | 1471 | 164752 | permit |
| 2026-06-08 | 00:00:11 | 23:59:20 | 10.40.0.10 | 10.40.2.80 | UDP | 47808 | 1 | 5356 | 637364 | permit |
| 2026-06-08 | 00:00:11 | 23:59:20 | 10.40.0.10 | 10.40.4.24 | UDP | 47808 | 1 | 5712 | 536928 | permit |
| 2026-06-08 | 00:00:11 | 23:59:51 | 10.40.5.46 | 10.40.5.32 | UDP | 47808 | 1 | 2886 | 230880 | permit |
| 2026-06-08 | 00:00:12 | 23:59:16 | 10.40.0.10 | 10.40.1.62 | UDP | 47808 | 1 | 5380 | 527240 | permit |
| 2026-06-08 | 00:00:12 | 23:59:18 | 10.40.0.10 | 10.40.2.36 | UDP | 47808 | 1 | 1472 | 131008 | permit |
| 2026-06-08 | 00:00:13 | 23:59:26 | 10.40.0.10 | 10.40.1.61 | UDP | 47808 | 1 | 1386 | 144144 | permit |
| 2026-06-08 | 00:00:13 | 23:59:43 | 10.40.0.10 | 10.40.2.49 | UDP | 47808 | 1 | 1399 | 130107 | permit |
| 2026-06-08 | 00:00:13 | 23:59:32 | 10.40.0.10 | 10.40.5.44 | UDP | 47808 | 1 | 1356 | 155940 | permit |
| 2026-06-08 | 00:00:13 | 23:59:05 | 10.40.0.10 | 10.40.7.39 | UDP | 47808 | 1 | 5784 | 607320 | permit |
| 2026-06-08 | 00:00:13 | 23:59:42 | 10.40.5.23 | 10.40.5.32 | UDP | 47808 | 1 | 2826 | 214776 | permit |
| 2026-06-08 | 00:00:14 | 23:59:11 | 10.40.0.10 | 10.40.1.47 | UDP | 47808 | 1 | 1481 | 137733 | permit |
| 2026-06-08 | 00:00:14 | 23:59:50 | 10.40.0.10 | 10.40.2.24 | UDP | 47808 | 1 | 1383 | 156279 | permit |
| 2026-06-08 | 00:00:14 | 23:59:15 | 10.40.0.10 | 10.40.2.35 | UDP | 47808 | 1 | 1464 | 144936 | permit |
| 2026-06-08 | 00:00:14 | 23:59:26 | 10.40.0.10 | 10.40.4.34 | UDP | 47808 | 1 | 5836 | 519404 | permit |
| 2026-06-08 | 00:00:14 | 23:59:32 | 10.40.0.10 | 10.40.7.22 | UDP | 47808 | 1 | 1414 | 124432 | permit |
| 2026-06-08 | 00:00:14 | 23:59:40 | 10.40.7.31 | 10.40.7.37 | UDP | 47808 | 1 | 2833 | 226640 | permit |
| 2026-06-08 | 00:00:15 | 23:59:18 | 10.40.0.10 | 10.40.2.71 | UDP | 47808 | 1 | 1488 | 162192 | permit |
| 2026-06-08 | 00:00:15 | 23:59:43 | 10.40.0.10 | 10.40.2.85 | UDP | 47808 | 1 | 5232 | 460416 | permit |
| 2026-06-08 | 00:00:15 | 23:59:28 | 10.40.0.10 | 10.40.5.38 | UDP | 47808 | 1 | 1357 | 153341 | permit |
| 2026-06-08 | 00:00:15 | 23:59:34 | 10.40.0.10 | 10.40.7.24 | UDP | 47808 | 1 | 1466 | 131940 | permit |
| 2026-06-08 | 00:00:15 | 23:59:37 | 10.40.5.49 | 10.40.5.31 | UDP | 47808 | 1 | 2864 | 211936 | permit |
| 2026-06-08 | 00:00:16 | 23:59:06 | 10.40.0.10 | 10.40.1.46 | UDP | 47808 | 1 | 5368 | 601216 | permit |
| 2026-06-08 | 00:00:16 | 23:59:15 | 10.40.0.10 | 10.40.4.21 | UDP | 47808 | 1 | 5404 | 626864 | permit |
| 2026-06-08 | 00:00:16 | 23:59:48 | 10.40.0.10 | 10.40.5.36 | UDP | 47808 | 1 | 1333 | 123969 | permit |
| 2026-06-08 | 00:00:16 | 23:59:54 | 10.40.0.10 | 10.40.5.49 | UDP | 47808 | 1 | 1331 | 139755 | permit |
| 2026-06-08 | 00:00:16 | 23:59:59 | 10.40.0.10 | 10.40.7.28 | UDP | 47808 | 1 | 1434 | 144834 | permit |

… (9,387 more rows in the original file)

## switch\_ports\_2026-07-12.csv

[Open the file](inputs/switch_ports_2026-07-12.csv) · CSV table, 23 KB

| switch | port | status | access\_vlan | speed | mac\_count | description | last\_input |
|---|---|---|---|---|---|---|---|
| adm-b1-sw1 | Gi1/0/1 | connected | 40 | a-1000 | 1 | BAS ADM-SRV-01 | 2026-07-12 20:00 |
| adm-b1-sw1 | Gi1/0/2 | connected | 40 | a-1000 | 1 | BAS ADM-MX-01 | 2026-07-12 16:49 |
| adm-b1-sw1 | Gi1/0/3 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 10:43 |
| adm-b1-sw1 | Gi1/0/4 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 04:14 |
| adm-b1-sw1 | Gi1/0/5 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 22:08 |
| adm-b1-sw1 | Gi1/0/6 | connected | 62 | a-1000 | 1 | AP uplink | 2026-07-12 05:28 |
| adm-b1-sw1 | Gi1/0/7 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 10:42 |
| adm-b1-sw1 | Gi1/0/8 | notconnect | 40 | auto | 0 |   | never |
| adm-b1-sw1 | Gi1/0/9 | notconnect | 40 | auto | 0 |   | 2025-06-02 09:57 |
| adm-b1-sw1 | Gi1/0/10 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 14:56 |
| adm-b1-sw1 | Gi1/0/11 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 07:11 |
| adm-b1-sw1 | Gi1/0/12 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 07:41 |
| adm-b1-sw1 | Gi1/0/13 | notconnect | 1 | auto | 0 |   | never |
| adm-b1-sw1 | Gi1/0/14 | connected | 62 | a-1000 | 1 | AP uplink | 2026-07-12 00:52 |
| adm-b1-sw1 | Gi1/0/15 | notconnect | 40 | auto | 0 |   | never |
| adm-b1-sw1 | Gi1/0/16 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 15:32 |
| adm-b1-sw1 | Gi1/0/17 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 15:09 |
| adm-b1-sw1 | Gi1/0/18 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 00:08 |
| adm-b1-sw1 | Gi1/0/19 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 13:56 |
| adm-b1-sw1 | Gi1/0/20 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 22:54 |
| adm-b1-sw1 | Gi1/0/21 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 04:06 |
| adm-b1-sw1 | Gi1/0/22 | connected | 62 | a-1000 | 1 | AP uplink | 2026-07-12 16:05 |
| adm-b1-sw1 | Gi1/0/23 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 09:21 |
| adm-b1-sw1 | Gi1/0/24 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 13:23 |
| adm-01-sw1 | Gi1/0/1 | notconnect | 40 | auto | 0 |   | 2025-06-14 14:02 |
| adm-01-sw1 | Gi1/0/2 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 13:51 |
| adm-01-sw1 | Gi1/0/3 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 13:52 |
| adm-01-sw1 | Gi1/0/4 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 01:03 |
| adm-01-sw1 | Gi1/0/5 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 07:32 |
| adm-01-sw1 | Gi1/0/6 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 22:49 |
| adm-01-sw1 | Gi1/0/7 | connected | 40 | a-100 | 6 | BAS controllers | 2026-07-12 18:20 |
| adm-01-sw1 | Gi1/0/8 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 02:35 |
| adm-01-sw1 | Gi1/0/9 | connected | 40 | a-100 | 6 |   | 2026-07-12 05:22 |
| adm-01-sw1 | Gi1/0/10 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 23:19 |
| adm-01-sw1 | Gi1/0/11 | connected | 40 | a-100 | 1 | BAS ADM-AHC-001 | 2026-07-12 09:43 |
| adm-01-sw1 | Gi1/0/12 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 01:22 |
| adm-01-sw1 | Gi1/0/13 | connected | 62 | a-1000 | 1 | AP uplink | 2026-07-12 06:59 |
| adm-01-sw1 | Gi1/0/14 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 23:01 |
| adm-01-sw1 | Gi1/0/15 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 15:58 |
| adm-01-sw1 | Gi1/0/16 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 20:24 |
| adm-01-sw1 | Gi1/0/17 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 23:32 |
| adm-01-sw1 | Gi1/0/18 | notconnect | 1 | auto | 0 |   | never |
| adm-01-sw1 | Gi1/0/19 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 09:43 |
| adm-01-sw1 | Gi1/0/20 | notconnect | 1 | auto | 0 |   | never |
| adm-01-sw1 | Gi1/0/21 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 16:56 |
| adm-01-sw1 | Gi1/0/22 | connected | 62 | a-1000 | 1 | AP uplink | 2026-07-12 14:12 |
| adm-01-sw1 | Gi1/0/23 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 23:00 |
| adm-01-sw1 | Gi1/0/24 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 10:10 |
| adm-02-sw1 | Gi1/0/1 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 21:55 |
| adm-02-sw1 | Gi1/0/2 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 09:58 |
| adm-02-sw1 | Gi1/0/3 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 10:56 |
| adm-02-sw1 | Gi1/0/4 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 11:23 |
| adm-02-sw1 | Gi1/0/5 | connected | 40 | a-100 | 6 | bas chain | 2026-07-12 15:33 |
| adm-02-sw1 | Gi1/0/6 | connected | 40 | a-100 | 7 |   | 2026-07-12 18:44 |
| adm-02-sw1 | Gi1/0/7 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 12:44 |
| adm-02-sw1 | Gi1/0/8 | connected | 40 | a-100 | 1 | BAS ADM-AHC-002 | 2026-07-12 22:24 |
| adm-02-sw1 | Gi1/0/9 | connected | 61 | a-1000 | 1 | badge ctlr | 2026-07-12 17:21 |
| adm-02-sw1 | Gi1/0/10 | notconnect | 1 | auto | 0 |   | never |
| adm-02-sw1 | Gi1/0/11 | connected | 60 | a-1000 | 1 | camera | 2026-07-12 11:54 |

… (301 more rows in the original file)
