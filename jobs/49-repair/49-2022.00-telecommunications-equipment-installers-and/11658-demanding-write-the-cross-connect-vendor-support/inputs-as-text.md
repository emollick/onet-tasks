# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OCC-DCS-01\_site\_workbook.xlsx

[Open the file](inputs/OCC-DCS-01_site_workbook.xlsx) · Excel workbook, 15 KB

**Sheet: T1 ports**

| OCC-DCS-01 T1 assignments, rev 2026-11-10 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| DCS port | Far end | Circuit ID | Framing / code | Far-end clock source | DS0s in use | Notes |
| 1-1 | Sound &amp; Cascade Telephone (SCT), private line hub | 71/HCGS/104482//SCT | ESF / B8ZS | SCT network | 17 | Fire/PD/PSAP ringdowns, elevator monitoring, OMF FX. Smartjack SJ-4 in room 114. |
| 1-2 | SCT, bus bases South and East | 71/HCGS/104517//SCT | ESF / B8ZS | SCT network | 17 | Also REF-2 for the DCS. Smartjack SJ-5 in room 114. |
| 2-1 | Kelwood gateway GW-OCC, T1 0/1 | house cable | ESF / B8ZS | Own SCT PRI (23/PRI/220917//SCT) | 24 | OCC PBX |
| 2-2 | Kelwood gateway GW-OMF, T1 0/1 | agency fiber, mux 2 | ESF / B8ZS | Own SCT PRI (23/PRI/220944//SCT) | 23 | OMF PBX and SCADA master |
| 3-1 | Station channel bank, north cluster | agency fiber, mux 1 | ESF / B8ZS | Loop (follows the DCS) | 19 | Elliott Bay, Interbay, Harbor Steps |
| 3-2 | Station channel bank, south cluster | agency fiber, mux 1 | ESF / B8ZS | Loop (follows the DCS) | 16 | Georgetown, Marginal Way, Rainier Vista |
| 4-1 | Traction power RTU channel bank | agency fiber, mux 3 | ESF / B8ZS | Loop (follows the DCS) | 14 | TPSS 01 to 12 |
| 4-2 | Radio system mux, service T1-2 | house cable | ESF / B8ZS | Pellworth output 5 | 8 | Radio shop equipment |

**Sheet: DS0 cross-connects**

| OCC-DCS-01 DS0 cross-connects, two-way, rev 2026-11-10 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # | Circuit | A port | A ch | B port | B ch | Service | Type |
| 1 | OPX-BB-01 | 1-2 | 1 | 2-1 | 1 | South Bus Base dispatch phone, OPX off OCC PBX | FXS/FXO voice |
| 2 | OPX-BB-02 | 1-2 | 2 | 2-1 | 2 | South Bus Base yard phone, OPX off OCC PBX | FXS/FXO voice |
| 3 | OPX-BB-03 | 1-2 | 3 | 2-1 | 3 | South Bus Base maint phone, OPX off OCC PBX | FXS/FXO voice |
| 4 | OPX-BB-04 | 1-2 | 4 | 2-1 | 4 | East Bus Base dispatch phone, OPX off OCC PBX | FXS/FXO voice |
| 5 | OPX-BB-05 | 1-2 | 5 | 2-1 | 5 | East Bus Base yard phone, OPX off OCC PBX | FXS/FXO voice |
| 6 | OPX-BB-06 | 1-2 | 6 | 2-1 | 6 | East Bus Base maint phone, OPX off OCC PBX | FXS/FXO voice |
| 7 | OPX-BB-07 | 1-2 | 7 | 2-1 | 7 | South Bus Base fuel island phone, OPX off OCC PBX | FXS/FXO voice |
| 8 | OPX-BB-08 | 1-2 | 8 | 2-1 | 8 | East Bus Base tower phone, OPX off OCC PBX | FXS/FXO voice |
| 9 | PET-01 | 3-1 | 1 | 2-1 | 9 | Elliott Bay PB platform emergency telephone | FXS/FXO voice |
| 10 | PET-02 | 3-1 | 2 | 2-1 | 10 | Elliott Bay NB platform emergency telephone | FXS/FXO voice |
| 11 | PET-03 | 3-1 | 3 | 2-1 | 11 | Interbay PB platform emergency telephone | FXS/FXO voice |
| 12 | PET-04 | 3-1 | 4 | 2-1 | 12 | Interbay SB platform emergency telephone | FXS/FXO voice |
| 13 | PET-05 | 3-1 | 5 | 2-1 | 13 | Harbor Steps NB platform emergency telephone | FXS/FXO voice |
| 14 | PET-06 | 3-1 | 6 | 2-1 | 14 | Harbor Steps SB platform emergency telephone | FXS/FXO voice |
| 15 | PET-07 | 3-2 | 1 | 2-1 | 15 | Georgetown NB platform emergency telephone | FXS/FXO voice |
| 16 | PET-08 | 3-2 | 2 | 2-1 | 16 | Georgetown SB platform emergency telephone | FXS/FXO voice |
| 17 | PET-09 | 3-2 | 3 | 2-1 | 17 | Marginal Way NB platform emergency telephone | FXS/FXO voice |
| 18 | PET-10 | 3-2 | 4 | 2-1 | 18 | Rainier Vista NB platform emergency telephone | FXS/FXO voice |
| 19 | PET-11 | 3-2 | 5 | 2-1 | 19 | Rainier Vista SB platform emergency telephone | FXS/FXO voice |
| 20 | RD-01 | 1-1 | 1 | 2-1 | 20 | OCC console, Seattle Fire dispatch ringdown | ARD voice |
| 21 | RD-02 | 1-1 | 2 | 2-1 | 21 | OCC console, Transit police ringdown | ARD voice |
| 22 | RD-03 | 1-1 | 3 | 2-1 | 22 | OCC console, King Co PSAP ringdown | ARD voice |
| 23 | RAD-TIE-01 | 4-2 | 1 | 2-1 | 23 | Radio console to PBX patch 1 | 4W E&amp;M |
| 24 | RAD-TIE-02 | 4-2 | 2 | 2-1 | 24 | Radio console to PBX patch 2 | 4W E&amp;M |
| 25 | SCADA-TPSS-01 | 4-1 | 1 | 2-2 | 1 | Traction power substation 01 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 26 | SCADA-TPSS-02 | 4-1 | 2 | 2-2 | 2 | Traction power substation 02 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 27 | SCADA-TPSS-03 | 4-1 | 3 | 2-2 | 3 | Traction power substation 03 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 28 | SCADA-TPSS-04 | 4-1 | 4 | 2-2 | 4 | Traction power substation 04 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 29 | SCADA-TPSS-05 | 4-1 | 5 | 2-2 | 5 | Traction power substation 05 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 30 | SCADA-TPSS-06 | 4-1 | 6 | 2-2 | 6 | Traction power substation 06 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 31 | SCADA-TPSS-07 | 4-1 | 7 | 2-2 | 7 | Traction power substation 07 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 32 | SCADA-TPSS-08 | 4-1 | 8 | 2-2 | 8 | Traction power substation 08 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 33 | SCADA-TPSS-09 | 4-1 | 9 | 2-2 | 9 | Traction power substation 09 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 34 | SCADA-TPSS-10 | 4-1 | 10 | 2-2 | 10 | Traction power substation 10 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 35 | SCADA-TPSS-11 | 4-1 | 11 | 2-2 | 11 | Traction power substation 11 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 36 | SCADA-TPSS-12 | 4-1 | 12 | 2-2 | 12 | Traction power substation 12 RTU to SCADA master, OMF | DS0 data 9.6k/V.24 |
| 37 | FX-OMF-01 | 1-1 | 4 | 2-2 | 13 | OMF Stores fax | FX voiceband |
| 38 | FX-OMF-02 | 1-1 | 5 | 2-2 | 14 | OMF Safety fax | FX voiceband |
| 39 | FX-OMF-03 | 1-1 | 6 | 2-2 | 15 | OMF Payroll fax/modem | FX voiceband |
| 40 | FX-OMF-04 | 1-1 | 7 | 2-2 | 16 | OMF rail yard FX | FX voiceband |
| 41 | TIE-BB-01 | 1-2 | 9 | 2-2 | 17 | South Bus Base to OMF tow desk | FXS/FXO voice |
| 42 | TIE-BB-02 | 1-2 | 10 | 2-2 | 18 | East Bus Base to OMF stores | FXS/FXO voice |
| 43 | TIE-BB-03 | 1-2 | 11 | 2-2 | 19 | East Bus Base to OMF tow desk | FXS/FXO voice |
| 44 | OPX-ST-01 | 3-1 | 7 | 2-2 | 20 | Elliott Bay station supervisor phone | FXS/FXO voice |
| 45 | OPX-ST-02 | 3-1 | 8 | 2-2 | 21 | Interbay station supervisor phone | FXS/FXO voice |
| 46 | OPX-ST-03 | 3-2 | 6 | 2-2 | 22 | Georgetown station supervisor phone | FXS/FXO voice |
| 47 | OPX-ST-04 | 3-2 | 7 | 2-2 | 23 | Rainier Vista station supervisor phone | FXS/FXO voice |
| 48 | ELEV-01 | 1-1 | 8 | 3-1 | 9 | Elliott Bay elev 1 car phone to monitoring center (auto test nightly by modem) | FXS/FXO voice |
| 49 | ELEV-02 | 1-1 | 9 | 3-1 | 10 | Elliott Bay elev 2 car phone to monitoring center (auto test nightly by modem) | FXS/FXO voice |
| 50 | ELEV-03 | 1-1 | 10 | 3-1 | 11 | Interbay elev 1 car phone to monitoring center (auto test nightly by modem) | FXS/FXO voice |
| 51 | ELEV-04 | 1-1 | 11 | 3-1 | 12 | Harbor Steps elev 1 car phone to monitoring center (auto test nightly by modem) | FXS/FXO voice |
| 52 | ELEV-05 | 1-1 | 12 | 3-1 | 13 | Harbor Steps elev 2 car phone to monitoring center (auto test nightly by modem) | FXS/FXO voice |
| 53 | ELEV-06 | 1-1 | 13 | 3-2 | 8 | Georgetown elev 1 car phone to monitoring center (auto test nightly by modem) | FXS/FXO voice |
| 54 | ELEV-07 | 1-1 | 14 | 3-2 | 9 | Marginal Way elev 1 car phone to monitoring center (auto test nightly by modem) | FXS/FXO voice |
| 55 | ELEV-08 | 1-1 | 15 | 3-2 | 10 | Rainier Vista elev 1 car phone to monitoring center (auto test nightly by modem) | FXS/FXO voice |
| 56 | DIAL-01 | 1-1 | 16 | 3-2 | 11 | Georgetown comm room fire/intrusion dialer | FXS/FXO voiceband |
| 57 | DIAL-02 | 1-1 | 17 | 3-2 | 12 | Rainier Vista comm room fire/intrusion dialer | FXS/FXO voiceband |
| 58 | HOT-01 | 3-1 | 14 | 3-2 | 13 | Elliott Bay-Georgetown station agent hotline | ARD voice |

… (11 more rows in the original file)

**Sheet: Equipment**

| Item | Make / part | Serial | In service | Notes |
|---|---|---|---|---|
| DCS shelf | Tessaline TX-3310, 3310-SHF rev D | TX33-1025-0088 | 2025-08-22 | Replaced under RMA 4471902 after backplane fault. Old shelf TX33-0616-2291 went back. |
| DCS software | R7.4.2 |   | 2026-11-08 | From R7.2.5. CHG-26-1098. Post-check Nov 9: pulled BITS, went to REF-2 and back, 24 h PM clean. BJ |
| Clock module A | 3310-CLK3 | CK3E-21440 | 2025-08-22 | Out 2026-12-04, see site log |
| Clock module B | 3310-CLK3 | CK3E-21457 | 2025-08-22 |   |
| Timing supply | Pellworth HT-220 | HT2-60418 | 2023-03-14 | GPS antenna on OCC roof. Looked after by Radio Shop. |
| Gateway GW-OCC | Kelwood MG-450 | KW450-71182 | 2022-06-01 |   |
| Gateway GW-OMF | Kelwood MG-450 | KW450-71190 | 2022-06-08 |   |

**Sheet: Spares cage**

| Part | Description | Serial | Rev | FW | Source | Qty |
|---|---|---|---|---|---|---|
| 3310-CLK3 | Clock module | CK3C-08812 | C | 2.6 | Pulled from Tukwila shelf when it was retired, 2024 | 1 |
| 3310-DS1Q | Quad DS1 card | DQF-120455 | F |   | Bought 2025 | 1 |
| 3310-DS1Q | Quad DS1 card | DQF-120461 | F |   | Bought 2025 | 1 |
| 3310-PWR48 | Power module | P48-30988 | B |   | Bought 2025 | 1 |
| MG450-T1V2 | Gateway T1 card | KT1-55021 | 2 |   | Bought 2022 | 2 |

**Sheet: Support contracts**

| Vendor | Covers | Contract no. | Covered serials | Coverage | Ends | How to reach | Notes |
|---|---|---|---|---|---|---|---|
| Tessaline Networks, Technical Assistance Center | TX-3310 cross-connect | TSC-204418 | TX33-0616-2291 | 24x7 phone, advance parts | 2026-12-31 | 800-555-0142, cases@tessaline-tac.com | Handbook in this folder |
| Pellworth Timing, Customer Support | HT-220 timing supply | PW-88120 | HT2-60418 | 8x5 | 2027-03-13 | 800-555-0163, support@pellworthtiming.com |   |
| Kelwood Voice Systems, Support Center | MG-450 gateways, PBX | KVS-7730-21 | KW450-71182, KW450-71190 | 24x7 | 2027-05-31 | 800-555-0129, help@kelwoodvoice.com |   |
| Sound &amp; Cascade Telephone, Business Repair | All SCT circuits | Acct 206-T01-4471 | by circuit ID | 24x7 | month to month | 800-555-0177 | They want the circuit ID and a tester on site for intrusive tests |

**Sheet: Contacts**

| OCC comm room 114, 2100 Occidental Yard Way S, Seattle, WA 98134 |   |   |   |   |
|---|---|---|---|---|
| Name | Role | Desk | Email | Availability |
| Roy Choi | Telecom Maintenance Supervisor | 206-555-0110 | roy.choi@salishregionaltransit.org | M-F 06:30 to 15:30 |
| Jennifer Harper | Senior Telecom Technician | 206-555-0114 | jennifer.harper@salishregionaltransit.org | M-F 07:00 to 15:30 |
| Vikram Silva | Telecom Technician, days | 206-555-0116 | vikram.silva@salishregionaltransit.org | Days. Leave Dec 14 to Dec 23 |
| Benjamin Jordan | Telecom Technician, swing | 206-555-0117 | benjamin.jordan@salishregionaltransit.org | M-F 13:00 to 21:30 |
| Isabella Thompson | Network Engineering Manager | 206-555-0131 | isabella.thompson@salishregionaltransit.org | M-F |
| Sanjay Pruitt | Radio Shop Lead | 206-555-0145 | sanjay.pruitt@salishregionaltransit.org | M-F |
| Wei Green | Traction Power SCADA Engineer | 206-555-0152 | wei.green@salishregionaltransit.org | M-F |
| Hassan Fernandez | Manager, Operations Control Center | 206-555-0160 | hassan.fernandez@salishregionaltransit.org | M-F |
| Madison Walker | Technology Contracts Analyst | 206-555-0188 | madison.walker@salishregionaltransit.org | M-Th |

## RE\_OCC-DCS-01\_reload.eml

[Open the file](inputs/RE_OCC-DCS-01_reload.eml) · email, 3 KB

```
From: Isabella Thompson <isabella.thompson@salishregionaltransit.org>
To: Roy Choi <roy.choi@salishregionaltransit.org>
Cc: Benjamin Jordan <benjamin.jordan@salishregionaltransit.org>, Sanjay Pruitt <sanjay.pruitt@salishregionaltransit.org>, Wei Green <wei.green@salishregionaltransit.org>, Madison Walker <madison.walker@salishregionaltransit.org>
Date: Fri, 11 Dec 2026 13:42:10 -0800
Subject: RE: OCC-DCS-01 reload

Roy,

CHG-26-1187 is approved: cold restart of OCC-DCS-01, Sunday Dec 13, 01:00 to 03:00. Benjamin is on site. Plan is one INIT-SYS, check the sync screen, go home. Most boxes get better after a restart, and if this one does we can skip the vendor case altogether. If your group would rather do something else with the window, tell me by Saturday 17:00 and I will change or pull the CHG.

Isabella Thompson
Network Engineering Manager


From: Madison Walker
Sent: Thursday, December 10, 2026 4:18 PM
To: Roy Choi
Subject: RE: OCC-DCS-01 reload

Roy, the Tessaline agreement TSC-204418 runs through December 31. The renewal is with Legal and I do not expect it signed before the second week of January. If you are going to use them, use them now. The serial list on the Support contracts tab is straight from their current schedule. I am out Friday, back Monday at 8.

Madison


From: Wei Green
Sent: Thursday, December 10, 2026 10:05 AM
To: Roy Choi
Cc: Hassan Fernandez
Subject: RE: OCC-DCS-01 reload

Counts of RTU comm fail alarms at the master, all 12 substations, since you asked. Normal is 0 or 1 a day, and that held through November 17. By Thanksgiving it was 3 to 5 a day. December 3 was 47. Since December 5 it has been 24 to 30 a day. Every one of them recovers on the next poll or the one after. We have not lost control of a substation, but the desk is ignoring the alarm now and that is a bad habit to build.

Wei


From: Sanjay Pruitt
Sent: Wednesday, December 9, 2026 3:31 PM
To: Benjamin Jordan
Cc: Roy Choi
Subject: RE: OCC-DCS-01 reload

Benjamin, on your question. Yes, that was us on November 17. We changed output module 1 in the Pellworth, mid morning, outputs off for nine or ten minutes. I thought the DCS would ride on its other reference. The Pellworth has been on GPS the whole time. I attached nothing because Vikram is getting the status report from my guys Friday.

Our mux takes timing from output 5. It has two T1s. T1-1 goes straight out to SCT for the Tiger Mountain site and has zero slips since we cleared counters in October. T1-2 goes to your DCS port 4-2 and is slipping like everything else of yours.

Sanjay


From: Benjamin Jordan
Sent: Wednesday, December 9, 2026 2:12 PM
To: Isabella Thompson; Sanjay Pruitt
Cc: Roy Choi
Subject: OCC-DCS-01 reload

Isabella, can we get a window to restart the cross-connect? It is the only TAP step left that I have not done that might do anything. Sanjay, was your group in the Pellworth last month?

Benjamin
```

## dcs\_diag\_collect\_2026-12-01.txt

[Open the file](inputs/dcs_diag_collect_2026-12-01.txt) · text, 31 KB

```
##### TX-3310 DIAG COLLECT #####
NODE OCC-DCS-01   REL R7.4.2   COLLECTED 2026-12-01 18:06:44 UTC   BY srtmaint
SECTIONS: 1 INVENTORY  2 CONFIG  3 XCONN  4 CLOCK  5 CTLR  6 ENV  7 TASKS

=== 1 INVENTORY ===
SHELF   3310-SHF    TX33-1025-0088  REV D
CTLR-A  3310-CTL2   CT2H-07719  REV H  SW R7.4.2  STBY-HOT
CTLR-B  3310-CTL2   CT2H-07754  REV H  SW R7.4.2  ACT
CLK-A   3310-CLK3   CK3E-21440  REV E  FW 3.2  ACT
CLK-B   3310-CLK3   CK3E-21457  REV E  FW 3.2  STBY
DS1-1   3310-DS1Q   DQF-118802  REV F
DS1-2   3310-DS1Q   DQF-118816  REV F
DS1-3   3310-DS1Q   DQF-118809  REV F
DS1-4   3310-DS1Q   DQF-118811  REV F
PWR-A   3310-PWR48  P48-30917   REV B   -53.8 V
PWR-B   3310-PWR48  P48-30922   REV B   -53.7 V
FAN-1   3310-FAN    F33-5521    REV A   2980 RPM
FAN-2   3310-FAN    F33-5526    REV A   3410 RPM

=== 2 CONFIG ===
SET-SID OCC-DCS-01
SET-LOC "SRT OCC COMM RM 114 RR 03"
ENT-IP ETH-0 10.61.4.33 255.255.255.0 GW 10.61.4.1
ENT-NTP SRV-1 10.61.4.20 KEYID 7 KEY tideflat88
ENT-SNMP COMM srt-ro-public RO
ENT-SNMP COMM Duwamish-rw7 RW HOST 10.61.4.50
ENT-RADIUS SRV-1 10.61.4.25 PORT 1812 SECRET m0nor@ilK3y
ENT-USER srtmaint PRIV SUPER PWD Rainier#2019
ENT-USER noc_ro PRIV RETRIEVE PWD ViewOnly1
ENT-USER tessaline PRIV SUPER PWD Tx3310!svc
SET-SYNCN REF-1 BITS-1 ESF B8ZS PRI 1
SET-SYNCN REF-2 DS1-1-2 PRI 2
SET-SYNCN RVRTV Y WTR 5
SET-SYNCN HOLDOVER AUTO
SET-TH-T1 ALL T-CSS-P 15-MIN 4
SET-TH-T1 ALL T-CSS-P 1-DAY 0
SET-TH-T1 ALL T-ES-P 15-MIN 0
SET-TH-T1 ALL T-SES-P 15-MIN 10
ENT-T1 DS1-1-1 FMT ESF LNCDE B8ZS LBO 0-133 DESC "SCT 71/HCGS/104482//SCT"
ENT-T1 DS1-1-2 FMT ESF LNCDE B8ZS LBO 0-133 DESC "SCT 71/HCGS/104517//SCT"
ENT-T1 DS1-2-1 FMT ESF LNCDE B8ZS LBO 0-133 DESC "GW-OCC T1 0/1"
ENT-T1 DS1-2-2 FMT ESF LNCDE B8ZS LBO 0-133 DESC "GW-OMF T1 0/1"
ENT-T1 DS1-3-1 FMT ESF LNCDE B8ZS LBO 0-133 DESC "STA CLUSTER NORTH CHBK"
ENT-T1 DS1-3-2 FMT ESF LNCDE B8ZS LBO 0-133 DESC "STA CLUSTER SOUTH CHBK"
ENT-T1 DS1-4-1 FMT ESF LNCDE B8ZS LBO 0-133 DESC "TPSS RTU CHBK"
ENT-T1 DS1-4-2 FMT ESF LNCDE B8ZS LBO 0-133 DESC "RADIO MUX SVC T1-2"

=== 3 XCONN ===
IDX  FROM        TO          TYPE   CKTID           STATE
001  DS1-1-2-01  DS1-2-1-01  2WAY   OPX-BB-01       IS-NR
002  DS1-1-2-02  DS1-2-1-02  2WAY   OPX-BB-02       IS-NR
003  DS1-1-2-03  DS1-2-1-03  2WAY   OPX-BB-03       IS-NR
004  DS1-1-2-04  DS1-2-1-04  2WAY   OPX-BB-04       IS-NR
005  DS1-1-2-05  DS1-2-1-05  2WAY   OPX-BB-05       IS-NR
006  DS1-1-2-06  DS1-2-1-06  2WAY   OPX-BB-06       IS-NR
007  DS1-1-2-07  DS1-2-1-07  2WAY   OPX-BB-07       IS-NR
008  DS1-1-2-08  DS1-2-1-08  2WAY   OPX-BB-08       IS-NR
009  DS1-3-1-01  DS1-2-1-09  2WAY   PET-01          IS-NR
010  DS1-3-1-02  DS1-2-1-10  2WAY   PET-02          IS-NR
011  DS1-3-1-03  DS1-2-1-11  2WAY   PET-03          IS-NR
012  DS1-3-1-04  DS1-2-1-12  2WAY   PET-04          IS-NR
013  DS1-3-1-05  DS1-2-1-13  2WAY   PET-05          IS-NR
014  DS1-3-1-06  DS1-2-1-14  2WAY   PET-06          IS-NR
015  DS1-3-2-01  DS1-2-1-15  2WAY   PET-07          IS-NR
016  DS1-3-2-02  DS1-2-1-16  2WAY   PET-08          IS-NR
017  DS1-3-2-03  DS1-2-1-17  2WAY   PET-09          IS-NR
018  DS1-3-2-04  DS1-2-1-18  2WAY   PET-10          IS-NR
019  DS1-3-2-05  DS1-2-1-19  2WAY   PET-11          IS-NR
020  DS1-1-1-01  DS1-2-1-20  2WAY   RD-01           IS-NR
021  DS1-1-1-02  DS1-2-1-21  2WAY   RD-02           IS-NR
022  DS1-1-1-03  DS1-2-1-22  2WAY   RD-03           IS-NR
023  DS1-4-2-01  DS1-2-1-23  2WAY   RAD-TIE-01      IS-NR
024  DS1-4-2-02  DS1-2-1-24  2WAY   RAD-TIE-02      IS-NR
025  DS1-4-1-01  DS1-2-2-01  2WAY   SCADA-TPSS-01   IS-NR
026  DS1-4-1-02  DS1-2-2-02  2WAY   SCADA-TPSS-02   IS-NR
027  DS1-4-1-03  DS1-2-2-03  2WAY   SCADA-TPSS-03   IS-NR
028  DS1-4-1-04  DS1-2-2-04  2WAY   SCADA-TPSS-04   IS-NR
029  DS1-4-1-05  DS1-2-2-05  2WAY   SCADA-TPSS-05   IS-NR
030  DS1-4-1-06  DS1-2-2-06  2WAY   SCADA-TPSS-06   IS-NR
031  DS1-4-1-07  DS1-2-2-07  2WAY   SCADA-TPSS-07   IS-NR
032  DS1-4-1-08  DS1-2-2-08  2WAY   SCADA-TPSS-08   IS-NR
033  DS1-4-1-09  DS1-2-2-09  2WAY   SCADA-TPSS-09   IS-NR
034  DS1-4-1-10  DS1-2-2-10  2WAY   SCADA-TPSS-10   IS-NR
035  DS1-4-1-11  DS1-2-2-11  2WAY   SCADA-TPSS-11   IS-NR
036  DS1-4-1-12  DS1-2-2-12  2WAY   SCADA-TPSS-12   IS-NR
037  DS1-1-1-04  DS1-2-2-13  2WAY   FX-OMF-01       IS-NR
038  DS1-1-1-05  DS1-2-2-14  2WAY   FX-OMF-02       IS-NR
039  DS1-1-1-06  DS1-2-2-15  2WAY   FX-OMF-03       IS-NR
040  DS1-1-1-07  DS1-2-2-16  2WAY   FX-OMF-04       IS-NR
041  DS1-1-2-09  DS1-2-2-17  2WAY   TIE-BB-01       IS-NR
042  DS1-1-2-10  DS1-2-2-18  2WAY   TIE-BB-02       IS-NR
043  DS1-1-2-11  DS1-2-2-19  2WAY   TIE-BB-03       IS-NR
044  DS1-3-1-07  DS1-2-2-20  2WAY   OPX-ST-01       IS-NR
045  DS1-3-1-08  DS1-2-2-21  2WAY   OPX-ST-02       IS-NR
046  DS1-3-2-06  DS1-2-2-22  2WAY   OPX-ST-03       IS-NR
047  DS1-3-2-07  DS1-2-2-23  2WAY   OPX-ST-04       IS-NR
048  DS1-1-1-08  DS1-3-1-09  2WAY   ELEV-01         IS-NR
049  DS1-1-1-09  DS1-3-1-10  2WAY   ELEV-02         IS-NR
050  DS1-1-1-10  DS1-3-1-11  2WAY   ELEV-03         IS-NR
051  DS1-1-1-11  DS1-3-1-12  2WAY   ELEV-04         IS-NR
052  DS1-1-1-12  DS1-3-1-13  2WAY   ELEV-05         IS-NR
053  DS1-1-1-13  DS1-3-2-08  2WAY   ELEV-06         IS-NR
054  DS1-1-1-14  DS1-3-2-09  2WAY   ELEV-07         IS-NR
055  DS1-1-1-15  DS1-3-2-10  2WAY   ELEV-08         IS-NR
056  DS1-1-1-16  DS1-3-2-11  2WAY   DIAL-01         IS-NR
057  DS1-1-1-17  DS1-3-2-12  2WAY   DIAL-02         IS-NR
058  DS1-3-1-14  DS1-3-2-13  2WAY   HOT-01          IS-NR
059  DS1-3-1-15  DS1-3-2-14  2WAY   HOT-02          IS-NR
060  DS1-3-1-16  DS1-3-2-15  2WAY   HOT-03          IS-NR
061  DS1-3-1-17  DS1-3-2-16  2WAY   HOT-04          IS-NR
062  DS1-4-1-13  DS1-3-1-18  2WAY   PWR-PH-01       IS-NR
063  DS1-4-1-14  DS1-3-1-19  2WAY   PWR-PH-02       IS-NR
064  DS1-1-2-12  DS1-4-2-03  2WAY   RAD-BB-01       IS-NR
065  DS1-1-2-13  DS1-4-2-04  2WAY   RAD-BB-02       IS-NR
066  DS1-1-2-14  DS1-4-2-05  2WAY   RAD-BB-03       IS-NR
067  DS1-1-2-15  DS1-4-2-06  2WAY   RAD-BB-04       IS-NR
068  DS1-1-2-16  DS1-4-2-07  2WAY   RAD-BB-05       IS-NR
069  DS1-1-2-17  DS1-4-2-08  2WAY   RAD-BB-06       IS-NR

=== 4 CLOCK ===
ACTIVE CLK-A   STBY CLK-B
SELECTED REF-1 (BITS-1)   MODE NORM
REF-1 BITS-1   SIG OK  FMT ESF  SSM PRS  QUAL   LAST CHG 2026-11-17 18:56:33
REF-2 DS1-1-2  SIG OK  FMT ESF  SSM STU  QUAL   LAST CHG 2026-11-23 14:51:20
CLK-A OVEN 71.8C  OSC OK  WARMUP DONE  SELFTEST PASS
CLK-B OVEN 71.5C  OSC OK  WARMUP DONE  SELFTEST PASS

CLK-A OSC CORR WORD, HOURLY, LAST 500   (UTC, HEX, DEC)
2026-11-10 23:00  0x7E86  32390
2026-11-11 00:00  0x7E87  32391
2026-11-11 01:00  0x7E85  32389
2026-11-11 02:00  0x7E84  32388
2026-11-11 03:00  0x7E87  32391
2026-11-11 04:00  0x7E7D  32381
2026-11-11 05:00  0x7E80  32384
2026-11-11 06:00  0x7E7F  32383
2026-11-11 07:00  0x7E85  32389
2026-11-11 08:00  0x7E8B  32395
2026-11-11 09:00  0x7E8A  32394
2026-11-11 10:00  0x7E8E  32398
2026-11-11 11:00  0x7E88  32392
2026-11-11 12:00  0x7E91  32401
2026-11-11 13:00  0x7E8F  32399
2026-11-11 14:00  0x7E99  32409
2026-11-11 15:00  0x7E96  32406
2026-11-11 16:00  0x7E96  32406
2026-11-11 17:00  0x7E92  32402
2026-11-11 18:00  0x7E92  32402
2026-11-11 19:00  0x7E91  32401
2026-11-11 20:00  0x7E8B  32395
2026-11-11 21:00  0x7E88  32392
2026-11-11 22:00  0x7E87  32391
2026-11-11 23:00  0x7E83  32387
2026-11-12 00:00  0x7E82  32386
2026-11-12 01:00  0x7E81  32385
2026-11-12 02:00  0x7E7F  32383
2026-11-12 03:00  0x7E84  32388
2026-11-12 04:00  0x7E7C  32380
2026-11-12 05:00  0x7E85  32389
2026-11-12 06:00  0x7E82  32386
2026-11-12 07:00  0x7E84  32388
2026-11-12 08:00  0x7E83  32387
2026-11-12 09:00  0x7E8A  32394
2026-11-12 10:00  0x7E8B  32395
2026-11-12 11:00  0x7E8F  32399
2026-11-12 12:00  0x7E8F  32399
2026-11-12 13:00  0x7E92  32402
2026-11-12 14:00  0x7E99  32409
2026-11-12 15:00  0x7E94  32404
2026-11-12 16:00  0x7E91  32401
2026-11-12 17:00  0x7E95  32405
2026-11-12 18:00  0x7E90  32400
2026-11-12 19:00  0x7E90  32400
2026-11-12 20:00  0x7E8E  32398
2026-11-12 21:00  0x7E89  32393
2026-11-12 22:00  0x7E81  32385
2026-11-12 23:00  0x7E84  32388
2026-11-13 00:00  0x7E85  32389
2026-11-13 01:00  0x7E81  32385
2026-11-13 02:00  0x7E83  32387
2026-11-13 03:00  0x7E84  32388
2026-11-13 04:00  0x7E7F  32383
2026-11-13 05:00  0x7E86  32390
2026-11-13 06:00  0x7E89  32393
2026-11-13 07:00  0x7E89  32393
2026-11-13 08:00  0x7E8B  32395
2026-11-13 09:00  0x7E8E  32398
2026-11-13 10:00  0x7E94  32404
2026-11-13 11:00  0x7E8F  32399
2026-11-13 12:00  0x7E90  32400
2026-11-13 13:00  0x7E94  32404
2026-11-13 14:00  0x7E8F  32399
2026-11-13 15:00  0x7E8E  32398
2026-11-13 16:00  0x7E90  32400
2026-11-13 17:00  0x7E93  32403
2026-11-13 18:00  0x7E92  32402
2026-11-13 19:00  0x7E89  32393
2026-11-13 20:00  0x7E86  32390
2026-11-13 21:00  0x7E89  32393
2026-11-13 22:00  0x7E87  32391
2026-11-13 23:00  0x7E85  32389
2026-11-14 00:00  0x7E86  32390
2026-11-14 01:00  0x7E86  32390
2026-11-14 02:00  0x7E82  32386
2026-11-14 03:00  0x7E83  32387
2026-11-14 04:00  0x7E7D  32381
2026-11-14 05:00  0x7E7E  32382
2026-11-14 06:00  0x7E84  32388
2026-11-14 07:00  0x7E87  32391
2026-11-14 08:00  0x7E8A  32394
2026-11-14 09:00  0x7E8C  32396
2026-11-14 10:00  0x7E8F  32399
2026-11-14 11:00  0x7E91  32401
2026-11-14 12:00  0x7E8A  32394
2026-11-14 13:00  0x7E8F  32399
2026-11-14 14:00  0x7E94  32404
2026-11-14 15:00  0x7E95  32405
2026-11-14 16:00  0x7E8D  32397
2026-11-14 17:00  0x7E95  32405
2026-11-14 18:00  0x7E8E  32398
2026-11-14 19:00  0x7E8D  32397
2026-11-14 20:00  0x7E8D  32397
2026-11-14 21:00  0x7E8C  32396
2026-11-14 22:00  0x7E82  32386
2026-11-14 23:00  0x7E88  32392
2026-11-15 00:00  0x7E83  32387
2026-11-15 01:00  0x7E7F  32383
2026-11-15 02:00  0x7E80  32384
2026-11-15 03:00  0x7E79  32377
2026-11-15 04:00  0x7E7F  32383
2026-11-15 05:00  0x7E82  32386
2026-11-15 06:00  0x7E81  32385
2026-11-15 07:00  0x7E84  32388
2026-11-15 08:00  0x7E87  32391
2026-11-15 09:00  0x7E8A  32394
2026-11-15 10:00  0x7E8F  32399
2026-11-15 11:00  0x7E8E  32398
2026-11-15 12:00  0x7E8F  32399
2026-11-15 13:00  0x7E93  32403
2026-11-15 14:00  0x7E99  32409
2026-11-15 15:00  0x7E91  32401
2026-11-15 16:00  0x7E94  32404
2026-11-15 17:00  0x7E8C  32396
2026-11-15 18:00  0x7E94  32404
2026-11-15 19:00  0x7E90  32400
2026-11-15 20:00  0x7E90  32400
2026-11-15 21:00  0x7E89  32393
2026-11-15 22:00  0x7E84  32388
2026-11-15 23:00  0x7E88  32392
2026-11-16 00:00  0x7E86  32390
2026-11-16 01:00  0x7E7F  32383
2026-11-16 02:00  0x7E7C  32380
2026-11-16 03:00  0x7E82  32386
2026-11-16 04:00  0x7E80  32384
2026-11-16 05:00  0x7E8A  32394
2026-11-16 06:00  0x7E81  32385
2026-11-16 07:00  0x7E83  32387
2026-11-16 08:00  0x7E87  32391
2026-11-16 09:00  0x7E84  32388
2026-11-16 10:00  0x7E89  32393
2026-11-16 11:00  0x7E93  32403
2026-11-16 12:00  0x7E8F  32399
2026-11-16 13:00  0x7E8F  32399
2026-11-16 14:00  0x7E8E  32398
2026-11-16 15:00  0x7E94  32404
2026-11-16 16:00  0x7E94  32404
2026-11-16 17:00  0x7E92  32402
2026-11-16 18:00  0x7E8E  32398
2026-11-16 19:00  0x7E8F  32399
2026-11-16 20:00  0x7E8D  32397
2026-11-16 21:00  0x7E87  32391
2026-11-16 22:00  0x7E89  32393
2026-11-16 23:00  0x7E7E  32382
2026-11-17 00:00  0x7E7F  32383
2026-11-17 01:00  0x7E80  32384
2026-11-17 02:00  0x7E80  32384
2026-11-17 03:00  0x7E7C  32380
2026-11-17 04:00  0x7E82  32386
2026-11-17 05:00  0x7E85  32389
2026-11-17 06:00  0x7E84  32388
2026-11-17 07:00  0x7E86  32390
2026-11-17 08:00  0x7E8A  32394
2026-11-17 09:00  0x7E8B  32395
2026-11-17 10:00  0x7E88  32392
2026-11-17 11:00  0x7E8D  32397
2026-11-17 12:00  0x7E94  32404
2026-11-17 13:00  0x7E8D  32397
2026-11-17 14:00  0x7E92  32402
2026-11-17 15:00  0x7E91  32401
2026-11-17 16:00  0x7E8F  32399
2026-11-17 17:00  0x7E8E  32398
2026-11-17 18:00  0x7E90  32400
2026-11-17 19:00  0x7E90  32400
2026-11-17 20:00  0x7E90  32400
2026-11-17 21:00  0x7E90  32400
2026-11-17 22:00  0x7E90  32400
2026-11-17 23:00  0x7E90  32400
2026-11-18 00:00  0x7E90  32400
2026-11-18 01:00  0x7E90  32400
2026-11-18 02:00  0x7E90  32400
2026-11-18 03:00  0x7E90  32400
2026-11-18 04:00  0x7E90  32400
2026-11-18 05:00  0x7E90  32400
2026-11-18 06:00  0x7E90  32400
2026-11-18 07:00  0x7E90  32400
2026-11-18 08:00  0x7E90  32400
2026-11-18 09:00  0x7E90  32400
2026-11-18 10:00  0x7E90  32400
2026-11-18 11:00  0x7E90  32400
2026-11-18 12:00  0x7E90  32400
2026-11-18 13:00  0x7E90  32400
2026-11-18 14:00  0x7E90  32400
2026-11-18 15:00  0x7E90  32400
2026-11-18 16:00  0x7E90  32400
2026-11-18 17:00  0x7E90  32400
2026-11-18 18:00  0x7E90  32400
2026-11-18 19:00  0x7E90  32400
2026-11-18 20:00  0x7E90  32400
2026-11-18 21:00  0x7E90  32400
2026-11-18 22:00  0x7E90  32400
2026-11-18 23:00  0x7E90  32400
2026-11-19 00:00  0x7E90  32400
2026-11-19 01:00  0x7E90  32400
2026-11-19 02:00  0x7E90  32400
2026-11-19 03:00  0x7E90  32400
2026-11-19 04:00  0x7E90  32400
2026-11-19 05:00  0x7E90  32400
2026-11-19 06:00  0x7E90  32400
2026-11-19 07:00  0x7E90  32400
2026-11-19 08:00  0x7E90  32400
2026-11-19 09:00  0x7E90  32400
2026-11-19 10:00  0x7E90  32400
2026-11-19 11:00  0x7E90  32400
2026-11-19 12:00  0x7E90  32400
2026-11-19 13:00  0x7E90  32400
2026-11-19 14:00  0x7E90  32400
2026-11-19 15:00  0x7E90  32400
2026-11-19 16:00  0x7E90  32400
2026-11-19 17:00  0x7E90  32400
2026-11-19 18:00  0x7E90  32400
2026-11-19 19:00  0x7E90  32400
2026-11-19 20:00  0x7E90  32400
2026-11-19 21:00  0x7E90  32400
2026-11-19 22:00  0x7E90  32400
2026-11-19 23:00  0x7E90  32400
2026-11-20 00:00  0x7E90  32400
2026-11-20 01:00  0x7E90  32400
2026-11-20 02:00  0x7E90  32400
2026-11-20 03:00  0x7E90  32400
2026-11-20 04:00  0x7E90  32400
2026-11-20 05:00  0x7E90  32400
2026-11-20 06:00  0x7E90  32400
2026-11-20 07:00  0x7E90  32400
2026-11-20 08:00  0x7E90  32400
2026-11-20 09:00  0x7E90  32400
2026-11-20 10:00  0x7E90  32400
2026-11-20 11:00  0x7E90  32400
2026-11-20 12:00  0x7E90  32400
2026-11-20 13:00  0x7E90  32400
2026-11-20 14:00  0x7E90  32400
2026-11-20 15:00  0x7E90  32400
2026-11-20 16:00  0x7E90  32400
2026-11-20 17:00  0x7E90  32400
2026-11-20 18:00  0x7E90  32400
2026-11-20 19:00  0x7E90  32400
2026-11-20 20:00  0x7E90  32400
2026-11-20 21:00  0x7E90  32400
2026-11-20 22:00  0x7E90  32400
2026-11-20 23:00  0x7E90  32400
2026-11-21 00:00  0x7E90  32400
2026-11-21 01:00  0x7E90  32400
2026-11-21 02:00  0x7E90  32400
2026-11-21 03:00  0x7E90  32400
2026-11-21 04:00  0x7E90  32400
2026-11-21 05:00  0x7E90  32400
2026-11-21 06:00  0x7E90  32400
2026-11-21 07:00  0x7E90  32400
2026-11-21 08:00  0x7E90  32400
2026-11-21 09:00  0x7E90  32400
2026-11-21 10:00  0x7E90  32400
2026-11-21 11:00  0x7E90  32400
2026-11-21 12:00  0x7E90  32400
2026-11-21 13:00  0x7E90  32400
2026-11-21 14:00  0x7E90  32400
2026-11-21 15:00  0x7E90  32400
2026-11-21 16:00  0x7E90  32400
2026-11-21 17:00  0x7E90  32400
2026-11-21 18:00  0x7E90  32400
2026-11-21 19:00  0x7E90  32400
2026-11-21 20:00  0x7E90  32400
2026-11-21 21:00  0x7E90  32400
2026-11-21 22:00  0x7E90  32400
2026-11-21 23:00  0x7E90  32400
2026-11-22 00:00  0x7E90  32400
2026-11-22 01:00  0x7E90  32400
2026-11-22 02:00  0x7E90  32400
2026-11-22 03:00  0x7E90  32400
2026-11-22 04:00  0x7E90  32400
2026-11-22 05:00  0x7E90  32400
2026-11-22 06:00  0x7E90  32400
2026-11-22 07:00  0x7E90  32400
2026-11-22 08:00  0x7E90  32400
2026-11-22 09:00  0x7E90  32400
2026-11-22 10:00  0x7E90  32400
2026-11-22 11:00  0x7E90  32400
2026-11-22 12:00  0x7E90  32400
2026-11-22 13:00  0x7E90  32400
2026-11-22 14:00  0x7E90  32400
2026-11-22 15:00  0x7E90  32400
2026-11-22 16:00  0x7E90  32400
2026-11-22 17:00  0x7E90  32400
2026-11-22 18:00  0x7E90  32400
2026-11-22 19:00  0x7E90  32400
2026-11-22 20:00  0x7E90  32400
2026-11-22 21:00  0x7E90  32400
2026-11-22 22:00  0x7E90  32400
2026-11-22 23:00  0x7E90  32400
2026-11-23 00:00  0x7E90  32400
2026-11-23 01:00  0x7E90  32400
2026-11-23 02:00  0x7E90  32400
2026-11-23 03:00  0x7E90  32400
2026-11-23 04:00  0x7E90  32400
2026-11-23 05:00  0x7E90  32400
2026-11-23 06:00  0x7E90  32400
2026-11-23 07:00  0x7E90  32400
2026-11-23 08:00  0x7E90  32400
2026-11-23 09:00  0x7E90  32400
2026-11-23 10:00  0x7E90  32400
2026-11-23 11:00  0x7E90  32400
2026-11-23 12:00  0x7E90  32400
2026-11-23 13:00  0x7E90  32400
2026-11-23 14:00  0x7E90  32400
2026-11-23 15:00  0x7E90  32400
2026-11-23 16:00  0x7E90  32400
2026-11-23 17:00  0x7E90  32400
2026-11-23 18:00  0x7E90  32400
2026-11-23 19:00  0x7E90  32400
2026-11-23 20:00  0x7E90  32400
2026-11-23 21:00  0x7E90  32400
2026-11-23 22:00  0x7E90  32400
2026-11-23 23:00  0x7E90  32400
2026-11-24 00:00  0x7E90  32400
2026-11-24 01:00  0x7E90  32400
2026-11-24 02:00  0x7E90  32400
2026-11-24 03:00  0x7E90  32400
2026-11-24 04:00  0x7E90  32400
2026-11-24 05:00  0x7E90  32400
2026-11-24 06:00  0x7E90  32400
2026-11-24 07:00  0x7E90  32400
2026-11-24 08:00  0x7E90  32400
2026-11-24 09:00  0x7E90  32400
2026-11-24 10:00  0x7E90  32400
2026-11-24 11:00  0x7E90  32400
2026-11-24 12:00  0x7E90  32400
2026-11-24 13:00  0x7E90  32400
2026-11-24 14:00  0x7E90  32400
2026-11-24 15:00  0x7E90  32400
2026-11-24 16:00  0x7E90  32400
2026-11-24 17:00  0x7E90  32400
2026-11-24 18:00  0x7E90  32400
2026-11-24 19:00  0x7E90  32400
2026-11-24 20:00  0x7E90  32400
2026-11-24 21:00  0x7E90  32400
2026-11-24 22:00  0x7E90  32400
2026-11-24 23:00  0x7E90  32400
2026-11-25 00:00  0x7E90  32400
2026-11-25 01:00  0x7E90  32400
2026-11-25 02:00  0x7E90  32400
2026-11-25 03:00  0x7E90  32400
2026-11-25 04:00  0x7E90  32400
2026-11-25 05:00  0x7E90  32400
2026-11-25 06:00  0x7E90  32400
2026-11-25 07:00  0x7E90  32400
2026-11-25 08:00  0x7E90  32400
2026-11-25 09:00  0x7E90  32400
2026-11-25 10:00  0x7E90  32400
2026-11-25 11:00  0x7E90  32400
2026-11-25 12:00  0x7E90  32400
2026-11-25 13:00  0x7E90  32400
2026-11-25 14:00  0x7E90  32400
2026-11-25 15:00  0x7E90  32400
2026-11-25 16:00  0x7E90  32400
2026-11-25 17:00  0x7E90  32400
2026-11-25 18:00  0x7E90  32400
2026-11-25 19:00  0x7E90  32400
2026-11-25 20:00  0x7E90  32400
2026-11-25 21:00  0x7E90  32400
2026-11-25 22:00  0x7E90  32400
2026-11-25 23:00  0x7E90  32400
2026-11-26 00:00  0x7E90  32400
2026-11-26 01:00  0x7E90  32400
2026-11-26 02:00  0x7E90  32400
2026-11-26 03:00  0x7E90  32400
2026-11-26 04:00  0x7E90  32400
2026-11-26 05:00  0x7E90  32400
2026-11-26 06:00  0x7E90  32400
2026-11-26 07:00  0x7E90  32400
2026-11-26 08:00  0x7E90  32400
2026-11-26 09:00  0x7E90  32400
2026-11-26 10:00  0x7E90  32400
2026-11-26 11:00  0x7E90  32400
2026-11-26 12:00  0x7E90  32400
2026-11-26 13:00  0x7E90  32400
2026-11-26 14:00  0x7E90  32400
2026-11-26 15:00  0x7E90  32400
2026-11-26 16:00  0x7E90  32400
2026-11-26 17:00  0x7E90  32400
2026-11-26 18:00  0x7E90  32400
2026-11-26 19:00  0x7E90  32400
2026-11-26 20:00  0x7E90  32400
2026-11-26 21:00  0x7E90  32400
2026-11-26 22:00  0x7E90  32400
2026-11-26 23:00  0x7E90  32400
2026-11-27 00:00  0x7E90  32400
2026-11-27 01:00  0x7E90  32400
2026-11-27 02:00  0x7E90  32400
2026-11-27 03:00  0x7E90  32400
2026-11-27 04:00  0x7E90  32400
2026-11-27 05:00  0x7E90  32400
2026-11-27 06:00  0x7E90  32400
2026-11-27 07:00  0x7E90  32400
2026-11-27 08:00  0x7E90  32400
2026-11-27 09:00  0x7E90  32400
2026-11-27 10:00  0x7E90  32400
2026-11-27 11:00  0x7E90  32400
2026-11-27 12:00  0x7E90  32400
2026-11-27 13:00  0x7E90  32400
2026-11-27 14:00  0x7E90  32400
2026-11-27 15:00  0x7E90  32400
2026-11-27 16:00  0x7E90  32400
2026-11-27 17:00  0x7E90  32400
2026-11-27 18:00  0x7E90  32400

… (the rest is in the original file)
```

## dcs\_event\_log.txt

[Open the file](inputs/dcs_event_log.txt) · text, 343 KB

```
NODE OCC-DCS-01   TX-3310   RTRV-LOG ALL   EXPORTED 2026-12-11 17:04 UTC   TIMES UTC
OLDEST ENTRY 2026-11-08 (LOG CLEARED AT R7.4.2 LOAD)

SEQ     DATE       TIME      SV  CLASS  AID       EVENT
000001  2026-11-08 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000002  2026-11-08 08:15:00  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000003  2026-11-08 08:58:12  --  LOGIN  CRAFT     SESSION 0311 OPEN user=srtmaint
000004  2026-11-08 09:04:40  --  SYS    NE        SW LOAD R7.4.2 APPLIED TO STANDBY CTLR-B
000005  2026-11-08 09:31:02  MN  SYS    NE        CTLR SWITCH A->B, RELEASE R7.4.2 ACTIVE
000006  2026-11-08 09:58:47  --  SYS    NE        SW LOAD R7.4.2 APPLIED TO STANDBY CTLR-A
000007  2026-11-08 10:24:19  --  SYS    NE        CTLR-A STANDBY HOT, DATABASE IN SYNC
000008  2026-11-08 10:40:33  --  LOGIN  CRAFT     SESSION 0311 CLOSED
000009  2026-11-09 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000010  2026-11-09 08:15:06  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000011  2026-11-09 11:01:20  --  LOGIN  CRAFT     SESSION 0318 OPEN user=srtmaint
000012  2026-11-09 11:05:08  MJ  SYNCN  BITS-1    LOS SET
000013  2026-11-09 11:05:10  MN  SYNCN  NE        SYNCSW REF-1 -> REF-2 (DS1-1-2), CLK-A MODE NORM
000014  2026-11-09 11:17:31  CL  SYNCN  BITS-1    LOS CLEAR, WTR 5 MIN STARTED
000015  2026-11-09 11:22:31  MN  SYNCN  NE        SYNCSW REF-2 -> REF-1 (BITS-1), CLK-A MODE NORM
000016  2026-11-09 11:26:02  --  LOGIN  CRAFT     SESSION 0318 CLOSED
000017  2026-11-10 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000018  2026-11-10 04:27:48  MN  ENV    FAN-2     SPEED HIGH, INLET 31C
000019  2026-11-10 08:15:05  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000020  2026-11-11 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000021  2026-11-11 06:01:31  --  SYS    NTP       SERVER 10.61.4.20 REACHABLE, OFFSET -5 MS
000022  2026-11-11 08:15:08  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000023  2026-11-12 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000024  2026-11-12 08:15:06  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000025  2026-11-13 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000026  2026-11-13 08:15:19  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000027  2026-11-13 19:37:45  --  SYS    NTP       SERVER 10.61.4.20 REACHABLE, OFFSET +5 MS
000028  2026-11-14 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000029  2026-11-14 08:15:06  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000030  2026-11-15 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000031  2026-11-15 08:15:03  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000032  2026-11-16 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000033  2026-11-16 08:15:17  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000034  2026-11-17 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000035  2026-11-17 08:15:20  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000036  2026-11-17 18:20:21  --  TCA    DS1-1-2   T-SES-P 15-MIN NEND RCV TH=10
000037  2026-11-17 18:22:41  MN  SYNCN  REF-2     DS1-1-2 DSQ, SES THRESHOLD
000038  2026-11-17 18:30:57  --  TCA    DS1-1-2   T-SES-P 15-MIN NEND RCV TH=10
000039  2026-11-17 18:42:06  MJ  SYNCN  BITS-1    LOS SET
000040  2026-11-17 18:42:08  MJ  SYNCN  NE        NO QUALIFIED REFERENCE, CLK-A MODE HOLDOVER
000041  2026-11-17 18:46:06  --  TCA    DS1-1-2   T-SES-P 15-MIN NEND RCV TH=10
000042  2026-11-17 18:51:33  CL  SYNCN  BITS-1    LOS CLEAR, WTR 5 MIN STARTED
000043  2026-11-17 18:56:33  CL  SYNCN  NE        REF-1 (BITS-1) SELECTED, CLK-A MODE NORM
000044  2026-11-17 19:00:50  --  TCA    DS1-1-2   T-SES-P 15-MIN NEND RCV TH=10
000045  2026-11-17 19:14:20  CL  SYNCN  REF-2     DS1-1-2 QUALIFIED
000046  2026-11-18 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000047  2026-11-18 08:15:03  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000048  2026-11-19 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000049  2026-11-19 08:15:12  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000050  2026-11-20 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000051  2026-11-20 08:15:16  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000052  2026-11-20 14:01:33  MN  ENV    FAN-2     SPEED HIGH, INLET 31C
000053  2026-11-21 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000054  2026-11-21 08:15:04  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000055  2026-11-22 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000056  2026-11-22 08:15:01  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000057  2026-11-22 15:16:54  MN  ENV    FAN-2     SPEED HIGH, INLET 31C
000058  2026-11-23 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000059  2026-11-23 08:15:13  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000060  2026-11-23 13:32:45  --  TCA    DS1-1-2   T-SES-P 15-MIN NEND RCV TH=10
000061  2026-11-23 13:35:37  MN  SYNCN  REF-2     DS1-1-2 DSQ, SES THRESHOLD
000062  2026-11-23 13:45:49  --  TCA    DS1-1-2   T-SES-P 15-MIN NEND RCV TH=10
000063  2026-11-23 14:00:39  --  TCA    DS1-1-2   T-SES-P 15-MIN NEND RCV TH=10
000064  2026-11-23 14:16:02  --  TCA    DS1-1-2   T-SES-P 15-MIN NEND RCV TH=10
000065  2026-11-23 14:31:25  --  TCA    DS1-1-2   T-SES-P 15-MIN NEND RCV TH=10
000066  2026-11-23 14:51:20  CL  SYNCN  REF-2     DS1-1-2 QUALIFIED
000067  2026-11-23 22:41:53  MN  ENV    FAN-2     SPEED HIGH, INLET 31C
000068  2026-11-24 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000069  2026-11-24 08:15:15  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000070  2026-11-24 11:54:06  MN  ENV    FAN-2     SPEED HIGH, INLET 31C
000071  2026-11-25 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000072  2026-11-25 08:15:03  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000073  2026-11-25 12:11:45  --  SYS    NTP       SERVER 10.61.4.20 REACHABLE, OFFSET -1 MS
000074  2026-11-25 13:09:16  MN  ENV    FAN-2     SPEED HIGH, INLET 31C
000075  2026-11-26 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000076  2026-11-26 08:15:13  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000077  2026-11-26 12:06:35  --  SYS    NTP       SERVER 10.61.4.20 REACHABLE, OFFSET +6 MS
000078  2026-11-27 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000079  2026-11-27 08:15:00  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000080  2026-11-27 15:59:51  --  SYS    NTP       SERVER 10.61.4.20 REACHABLE, OFFSET +1 MS
000081  2026-11-28 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000082  2026-11-28 08:15:03  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000083  2026-11-29 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000084  2026-11-29 07:29:31  --  SYS    NTP       SERVER 10.61.4.20 REACHABLE, OFFSET +6 MS
000085  2026-11-29 08:15:03  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000086  2026-11-30 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000087  2026-11-30 05:07:56  MN  ENV    FAN-2     SPEED HIGH, INLET 31C
000088  2026-11-30 08:15:02  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000089  2026-11-30 20:12:44  --  SYS    NTP       SERVER 10.61.4.20 REACHABLE, OFFSET +4 MS
000090  2026-12-01 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000091  2026-12-01 08:15:16  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000092  2026-12-01 18:01:10  --  LOGIN  CRAFT     SESSION 0342 OPEN user=srtmaint
000093  2026-12-01 19:12:25  MJ  SYNCN  BITS-1    LOS SET
000094  2026-12-01 19:12:27  MN  SYNCN  NE        SYNCSW REF-1 -> REF-2 (DS1-1-2), CLK-A MODE NORM
000095  2026-12-01 19:15:52  CL  SYNCN  BITS-1    LOS CLEAR, WTR 5 MIN STARTED
000096  2026-12-01 19:20:52  MN  SYNCN  NE        SYNCSW REF-2 -> REF-1 (BITS-1), CLK-A MODE NORM
000097  2026-12-01 19:34:07  MJ  SYNCN  BITS-1    LOS SET
000098  2026-12-01 19:34:09  MN  SYNCN  NE        SYNCSW REF-1 -> REF-2 (DS1-1-2), CLK-A MODE NORM
000099  2026-12-01 19:35:19  CL  SYNCN  BITS-1    LOS CLEAR, WTR 5 MIN STARTED
000100  2026-12-01 19:40:19  MN  SYNCN  NE        SYNCSW REF-2 -> REF-1 (BITS-1), CLK-A MODE NORM
000101  2026-12-01 20:22:44  MJ  SYNCN  BITS-1    LOS SET
000102  2026-12-01 20:22:46  MN  SYNCN  NE        SYNCSW REF-1 -> REF-2 (DS1-1-2), CLK-A MODE NORM
000103  2026-12-01 20:23:30  CL  SYNCN  BITS-1    LOS CLEAR, WTR 5 MIN STARTED
000104  2026-12-01 20:28:30  MN  SYNCN  NE        SYNCSW REF-2 -> REF-1 (BITS-1), CLK-A MODE NORM
000105  2026-12-01 20:41:00  --  LOGIN  CRAFT     SESSION 0342 CLOSED
000106  2026-12-02 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000107  2026-12-02 08:15:18  --  SYS    NE        DAILY DB BACKUP TO CTLR STANDBY OK
000108  2026-12-02 22:02:33  --  LOGIN  CRAFT     SESSION 0347 OPEN user=srtmaint
000109  2026-12-02 22:10:14  MN  EQPT   CLK-B     OPERATOR SWITCH, CLK-B ACTIVE, MODE NORM REF-1 (BITS-1)
000110  2026-12-02 22:10:15  --  EQPT   CLK-A     STANDBY
000111  2026-12-02 22:11:57  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000112  2026-12-02 22:12:04  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000113  2026-12-02 22:12:14  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000114  2026-12-02 22:12:23  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000115  2026-12-02 22:12:27  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000116  2026-12-02 22:18:19  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000117  2026-12-02 22:18:26  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000118  2026-12-02 22:18:37  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000119  2026-12-02 22:18:46  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000120  2026-12-02 22:18:49  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000121  2026-12-02 22:33:12  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000122  2026-12-02 22:33:19  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000123  2026-12-02 22:33:30  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000124  2026-12-02 22:33:39  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000125  2026-12-02 22:33:42  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000126  2026-12-02 22:48:11  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000127  2026-12-02 22:48:22  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000128  2026-12-02 22:48:31  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000129  2026-12-02 22:48:34  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000130  2026-12-02 22:49:08  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000131  2026-12-02 23:03:15  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000132  2026-12-02 23:03:24  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000133  2026-12-02 23:03:27  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000134  2026-12-02 23:04:01  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000135  2026-12-02 23:04:08  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000136  2026-12-02 23:18:16  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000137  2026-12-02 23:18:19  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000138  2026-12-02 23:18:53  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000139  2026-12-02 23:19:00  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000140  2026-12-02 23:19:11  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000141  2026-12-02 23:33:11  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000142  2026-12-02 23:33:45  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000143  2026-12-02 23:33:52  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000144  2026-12-02 23:34:03  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000145  2026-12-02 23:34:11  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000146  2026-12-02 23:48:37  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000147  2026-12-02 23:48:44  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000148  2026-12-02 23:48:54  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000149  2026-12-02 23:49:03  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000150  2026-12-02 23:49:07  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000151  2026-12-03 00:00:02  --  PM     NE        1-DAY REGISTERS ROLLED
000152  2026-12-03 00:03:28  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000153  2026-12-03 00:03:35  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000154  2026-12-03 00:03:46  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000155  2026-12-03 00:03:55  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000156  2026-12-03 00:03:58  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000157  2026-12-03 00:18:20  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000158  2026-12-03 00:18:27  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000159  2026-12-03 00:18:38  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000160  2026-12-03 00:18:47  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000161  2026-12-03 00:18:50  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000162  2026-12-03 00:33:12  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000163  2026-12-03 00:33:19  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000164  2026-12-03 00:33:30  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000165  2026-12-03 00:33:39  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000166  2026-12-03 00:33:42  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000167  2026-12-03 00:48:21  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000168  2026-12-03 00:48:30  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000169  2026-12-03 00:48:33  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000170  2026-12-03 00:49:07  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000171  2026-12-03 00:49:14  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000172  2026-12-03 01:03:13  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000173  2026-12-03 01:03:22  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000174  2026-12-03 01:03:25  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000175  2026-12-03 01:03:59  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000176  2026-12-03 01:04:06  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000177  2026-12-03 01:18:13  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000178  2026-12-03 01:18:17  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000179  2026-12-03 01:18:50  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000180  2026-12-03 01:18:57  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000181  2026-12-03 01:19:08  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000182  2026-12-03 01:33:42  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000183  2026-12-03 01:33:49  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000184  2026-12-03 01:34:00  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000185  2026-12-03 01:34:09  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000186  2026-12-03 01:34:12  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000187  2026-12-03 01:48:34  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000188  2026-12-03 01:48:41  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000189  2026-12-03 01:48:52  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000190  2026-12-03 01:49:00  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000191  2026-12-03 01:49:04  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000192  2026-12-03 02:03:25  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000193  2026-12-03 02:03:32  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000194  2026-12-03 02:03:43  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000195  2026-12-03 02:03:52  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000196  2026-12-03 02:03:55  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000197  2026-12-03 02:18:17  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000198  2026-12-03 02:18:24  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000199  2026-12-03 02:18:35  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000200  2026-12-03 02:18:44  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000201  2026-12-03 02:18:47  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000202  2026-12-03 02:33:16  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000203  2026-12-03 02:33:27  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000204  2026-12-03 02:33:36  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000205  2026-12-03 02:33:39  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000206  2026-12-03 02:34:13  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000207  2026-12-03 02:48:19  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000208  2026-12-03 02:48:28  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000209  2026-12-03 02:48:31  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000210  2026-12-03 02:49:05  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000211  2026-12-03 02:49:12  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000212  2026-12-03 03:03:11  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000213  2026-12-03 03:03:20  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000214  2026-12-03 03:03:23  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000215  2026-12-03 03:03:57  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000216  2026-12-03 03:04:04  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000217  2026-12-03 03:18:13  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000218  2026-12-03 03:18:16  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000219  2026-12-03 03:18:50  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000220  2026-12-03 03:18:57  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000221  2026-12-03 03:19:07  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000222  2026-12-03 03:33:42  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000223  2026-12-03 03:33:49  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000224  2026-12-03 03:34:00  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000225  2026-12-03 03:34:09  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000226  2026-12-03 03:34:12  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000227  2026-12-03 03:48:35  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000228  2026-12-03 03:48:42  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000229  2026-12-03 03:48:53  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000230  2026-12-03 03:49:02  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000231  2026-12-03 03:49:05  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000232  2026-12-03 04:03:28  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000233  2026-12-03 04:03:35  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000234  2026-12-03 04:03:46  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000235  2026-12-03 04:03:55  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000236  2026-12-03 04:03:58  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000237  2026-12-03 04:18:21  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000238  2026-12-03 04:18:28  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000239  2026-12-03 04:18:39  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000240  2026-12-03 04:18:48  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4
000241  2026-12-03 04:18:51  --  TCA    DS1-4-2   T-CSS-P 15-MIN NEND RCV TH=4
000242  2026-12-03 04:33:15  --  TCA    DS1-2-2   T-CSS-P 15-MIN NEND RCV TH=4
000243  2026-12-03 04:33:22  --  TCA    DS1-1-1   T-CSS-P 15-MIN NEND RCV TH=4
000244  2026-12-03 04:33:33  --  TCA    DS1-2-1   T-CSS-P 15-MIN NEND RCV TH=4
000245  2026-12-03 04:33:42  --  TCA    DS1-1-2   T-CSS-P 15-MIN NEND RCV TH=4

… (the rest is in the original file)
```

## dcs\_pm\_15min.csv

[Open the file](inputs/dcs_pm_15min.csv) · CSV table, 549 KB

| # OCC-DCS-01  RTRV-PM-T1 NEND RCV 15-MIN  node keeps 672 bins (7 days). Two pulls joined: A = 2026-12-04 17:00 UTC (B. Jordan) | B = 2026-12-11 17:00 UTC (V. Silva) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # INTERVAL\_START is UTC |   |   |   |   |   |   |   |   |   |   |   |   |
| PULL | INTERVAL\_START | AID | CV-L | ES-L | CV-P | ES-P | SES-P | UAS-P | CSS-P | SLIP-OVF | SLIP-UNF | VLDTY |
| A | 2026-11-27 17:00 | DS1-1-1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 17:00 | DS1-1-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:00 | DS1-2-1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 17:00 | DS1-2-2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 17:00 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:00 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:00 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:00 | DS1-4-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:15 | DS1-1-1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:15 | DS1-1-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:15 | DS1-2-1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:15 | DS1-2-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:15 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:15 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:15 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:15 | DS1-4-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:30 | DS1-1-1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 17:30 | DS1-1-2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 17:30 | DS1-2-1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 17:30 | DS1-2-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:30 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:30 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:30 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:30 | DS1-4-2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 17:45 | DS1-1-1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:45 | DS1-1-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:45 | DS1-2-1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 17:45 | DS1-2-2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 17:45 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:45 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:45 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 17:45 | DS1-4-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 18:00 | DS1-1-1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 18:00 | DS1-1-2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 18:00 | DS1-2-1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 18:00 | DS1-2-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 18:00 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 18:00 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 18:00 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 18:00 | DS1-4-2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 18:15 | DS1-1-1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 18:15 | DS1-1-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 18:15 | DS1-2-1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 18:15 | DS1-2-2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 18:15 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 18:15 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 18:15 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 18:15 | DS1-4-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 18:30 | DS1-1-1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 18:30 | DS1-1-2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 18:30 | DS1-2-1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 18:30 | DS1-2-2 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| A | 2026-11-27 18:30 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 18:30 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 18:30 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| A | 2026-11-27 18:30 | DS1-4-2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |
| A | 2026-11-27 18:45 | DS1-1-1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | COMPL |

… (10,695 more rows in the original file)

## dcs\_pm\_daily.csv

[Open the file](inputs/dcs_pm_daily.csv) · CSV table, 11 KB

| # OCC-DCS-01  RTRV-PM-T1 NEND RCV 1-DAY  exported 2026-12-11 17:06 UTC  bins are UTC days |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DATE\_UTC | AID | CV-L | ES-L | CV-P | ES-P | SES-P | UAS-P | CSS-P | SLIP-OVF | SLIP-UNF | VLDTY |
| 2026-11-10 | DS1-1-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-10 | DS1-1-2 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-10 | DS1-2-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-10 | DS1-2-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-10 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-10 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-10 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-10 | DS1-4-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-11 | DS1-1-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-11 | DS1-1-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-11 | DS1-2-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-11 | DS1-2-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-11 | DS1-3-1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-11 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-11 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-11 | DS1-4-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-12 | DS1-1-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-12 | DS1-1-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-12 | DS1-2-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-12 | DS1-2-2 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-12 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-12 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-12 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-12 | DS1-4-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-13 | DS1-1-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-13 | DS1-1-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-13 | DS1-2-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-13 | DS1-2-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-13 | DS1-3-1 | 0 | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-13 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-13 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-13 | DS1-4-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-14 | DS1-1-1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-14 | DS1-1-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-14 | DS1-2-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-14 | DS1-2-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-14 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-14 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-14 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-14 | DS1-4-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-15 | DS1-1-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-15 | DS1-1-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-15 | DS1-2-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-15 | DS1-2-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-15 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-15 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-15 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-15 | DS1-4-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-16 | DS1-1-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-16 | DS1-1-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-16 | DS1-2-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-16 | DS1-2-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-16 | DS1-3-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-16 | DS1-3-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-16 | DS1-4-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-16 | DS1-4-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | COMPL |
| 2026-11-17 | DS1-1-1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | COMPL |
| 2026-11-17 | DS1-1-2 | 0 | 0 | 234948 | 1373 | 520 | 58 | 2 | 2 | 0 | COMPL |

… (190 more rows in the original file)

## dcs\_tl1\_session.log

[Open the file](inputs/dcs_tl1_session.log) · log, 6 KB

```
===== putty capture 2026-12-03 10:49 PST  BJordan/VSilva  OCC comm rm 114 =====
< ACT-USER:OCC-DCS-01:srtmaint:201::Rainier#2019;

   OCC-DCS-01 26-12-03 18:50:07
M  201 COMPLD
   "srtmaint:LASTLOGIN,SUCCESS"
;
< RTRV-EQPT::ALL:202;

   OCC-DCS-01 26-12-03 18:51:30
M  202 COMPLD
   "CHASSIS:PN=3310-SHF,SN=TX33-1025-0088,REV=D"
   "CTLR-A:PN=3310-CTL2,SN=CT2H-07719,REV=H,SW=R7.4.2,ROLE=STBY"
   "CTLR-B:PN=3310-CTL2,SN=CT2H-07754,REV=H,SW=R7.4.2,ROLE=ACT"
   "CLK-A:PN=3310-CLK3,SN=CK3E-21440,REV=E,FW=3.2,ROLE=STBY"
   "CLK-B:PN=3310-CLK3,SN=CK3E-21457,REV=E,FW=3.2,ROLE=ACT"
   "DS1-1:PN=3310-DS1Q,SN=DQF-118802,REV=F"
   "DS1-2:PN=3310-DS1Q,SN=DQF-118816,REV=F"
   "DS1-3:PN=3310-DS1Q,SN=DQF-118809,REV=F"
   "DS1-4:PN=3310-DS1Q,SN=DQF-118811,REV=F"
   "PWR-A:PN=3310-PWR48,SN=P48-30917,REV=B"
   "PWR-B:PN=3310-PWR48,SN=P48-30922,REV=B"
;
< RTRV-SYNCN::ALL:203;

   OCC-DCS-01 26-12-03 18:52:11
M  203 COMPLD
   "NE:ACTCLK=CLK-B,MODE=NORM,CURREF=REF-1,SWMODE=AUTO,RVRTV=Y,WTR=5"
   "REF-1:SRC=BITS-1,FMT=ESF,LNCDE=B8ZS,SSM=PRS,STATE=QUAL,PRI=1"
   "REF-2:SRC=DS1-1-2,FMT=ESF,LNCDE=B8ZS,SSM=STU,STATE=QUAL,PRI=2"
;

-- slot 2 DS1 card change here, see site log --

< RTRV-PM-T1::ALL:204::CSS-P,4,NEND,RCV,15-MIN,12-03,20-30;

   OCC-DCS-01 26-12-03 20:46:02
M  204 COMPLD
   "DS1-1-1:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,20-30"
   "DS1-1-2:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,20-30"
   "DS1-2-1:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,20-30"
   "DS1-2-2:CSS-P,13,COMPL,NEND,RCV,15-MIN,12-03,20-30"
   "DS1-3-1:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-03,20-30"
   "DS1-3-2:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-03,20-30"
   "DS1-4-1:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-03,20-30"
   "DS1-4-2:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,20-30"
;
< OPR-SYNCNSW::NE:205::REF-2,FRCD;

   OCC-DCS-01 26-12-03 22:45:20
M  205 COMPLD
   "NE:SWITCH COMPLETE"
;
< RTRV-SYNCN::ALL:206;

   OCC-DCS-01 26-12-03 22:46:12
M  206 COMPLD
   "NE:ACTCLK=CLK-B,MODE=NORM,CURREF=REF-2,SWMODE=FORCED,RVRTV=Y,WTR=5"
   "REF-1:SRC=BITS-1,FMT=ESF,LNCDE=B8ZS,SSM=PRS,STATE=QUAL,PRI=1"
   "REF-2:SRC=DS1-1-2,FMT=ESF,LNCDE=B8ZS,SSM=STU,STATE=QUAL,PRI=2"
;
< RTRV-PM-T1::ALL:207::CSS-P,4,NEND,RCV,15-MIN,12-03,23-00;

   OCC-DCS-01 26-12-03 23:16:40
M  207 COMPLD
   "DS1-1-1:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,23-00"
   "DS1-1-2:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,23-00"
   "DS1-2-1:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,23-00"
   "DS1-2-2:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,23-00"
   "DS1-3-1:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-03,23-00"
   "DS1-3-2:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-03,23-00"
   "DS1-4-1:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-03,23-00"
   "DS1-4-2:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,23-00"
;
< RTRV-SYNCN::ALL:208;

   OCC-DCS-01 26-12-03 23:17:08
M  208 COMPLD
   "NE:ACTCLK=CLK-B,MODE=NORM,CURREF=REF-2,SWMODE=FORCED,RVRTV=Y,WTR=5"
   "REF-1:SRC=BITS-1,FMT=ESF,LNCDE=B8ZS,SSM=PRS,STATE=QUAL,PRI=1"
   "REF-2:SRC=DS1-1-2,FMT=ESF,LNCDE=B8ZS,SSM=STU,STATE=QUAL,PRI=2"
;
< RTRV-PM-T1::ALL:209::CSS-P,4,NEND,RCV,15-MIN,12-03,23-15;

   OCC-DCS-01 26-12-03 23:31:10
M  209 COMPLD
   "DS1-1-1:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,23-15"
   "DS1-1-2:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,23-15"
   "DS1-2-1:CSS-P,15,COMPL,NEND,RCV,15-MIN,12-03,23-15"
   "DS1-2-2:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,23-15"
   "DS1-3-1:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-03,23-15"
   "DS1-3-2:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-03,23-15"
   "DS1-4-1:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-03,23-15"
   "DS1-4-2:CSS-P,14,COMPL,NEND,RCV,15-MIN,12-03,23-15"
;
< RLS-SYNCNSW::NE:210;

   OCC-DCS-01 26-12-03 23:36:02
M  210 COMPLD
   "NE:SWITCH RELEASED"
;
< RTRV-SYNCN::ALL:211;

   OCC-DCS-01 26-12-03 23:37:00
M  211 COMPLD
   "NE:ACTCLK=CLK-B,MODE=NORM,CURREF=REF-1,SWMODE=AUTO,RVRTV=Y,WTR=5"
   "REF-1:SRC=BITS-1,FMT=ESF,LNCDE=B8ZS,SSM=PRS,STATE=QUAL,PRI=1"
   "REF-2:SRC=DS1-1-2,FMT=ESF,LNCDE=B8ZS,SSM=STU,STATE=QUAL,PRI=2"
;
< CANC-USER::srtmaint:212;

   OCC-DCS-01 26-12-03 23:41:40
M  212 COMPLD
   "srtmaint:LOGGED OFF"
;

===== putty capture 2026-12-11 08:52 PST  VSilva  OCC comm rm 114 =====
< ACT-USER:OCC-DCS-01:srtmaint:301::Rainier#2019;

   OCC-DCS-01 26-12-11 16:52:30
M  301 COMPLD
   "srtmaint:LASTLOGIN,SUCCESS"
;
< RTRV-HDR:::302;

   OCC-DCS-01 26-12-11 16:52:50
M  302 COMPLD
   "SID=OCC-DCS-01,TYPE=TX-3310,REL=R7.4.2,UPTIME=33D07H21M"
;
< RTRV-EQPT::ALL:303;

   OCC-DCS-01 26-12-11 16:53:31
M  303 COMPLD
   "CHASSIS:PN=3310-SHF,SN=TX33-1025-0088,REV=D"
   "CTLR-A:PN=3310-CTL2,SN=CT2H-07719,REV=H,SW=R7.4.2,ROLE=STBY"
   "CTLR-B:PN=3310-CTL2,SN=CT2H-07754,REV=H,SW=R7.4.2,ROLE=ACT"
   "CLK-A:PN=3310-CLK3,SN=CK3C-08812,REV=C,FW=2.6,ROLE=ACT"
   "CLK-B:PN=3310-CLK3,SN=CK3E-21457,REV=E,FW=3.2,ROLE=STBY"
   "DS1-1:PN=3310-DS1Q,SN=DQF-118802,REV=F"
   "DS1-2:PN=3310-DS1Q,SN=DQF-120455,REV=F"
   "DS1-3:PN=3310-DS1Q,SN=DQF-118809,REV=F"
   "DS1-4:PN=3310-DS1Q,SN=DQF-118811,REV=F"
   "PWR-A:PN=3310-PWR48,SN=P48-30917,REV=B"
   "PWR-B:PN=3310-PWR48,SN=P48-30922,REV=B"
;
< RTRV-SYNCN::ALL:304;

   OCC-DCS-01 26-12-11 16:54:02
M  304 COMPLD
   "NE:ACTCLK=CLK-A,MODE=NORM,CURREF=REF-1,SWMODE=AUTO,RVRTV=Y,WTR=5"
   "REF-1:SRC=BITS-1,FMT=ESF,LNCDE=B8ZS,SSM=PRS,STATE=QUAL,PRI=1"
   "REF-2:SRC=DS1-1-2,FMT=ESF,LNCDE=B8ZS,SSM=STU,STATE=QUAL,PRI=2"
;
< RTRV-ALM-ALL:::305;

   OCC-DCS-01 26-12-11 16:54:40
M  305 COMPLD
   "NO STANDING ALARMS"
;
< RTRV-PM-T1::ALL:306::CSS-P,4,NEND,RCV,15-MIN,12-11,16-30;

   OCC-DCS-01 26-12-11 16:55:15
M  306 COMPLD
   "DS1-1-1:CSS-P,8,COMPL,NEND,RCV,15-MIN,12-11,16-30"
   "DS1-1-2:CSS-P,8,COMPL,NEND,RCV,15-MIN,12-11,16-30"
   "DS1-2-1:CSS-P,8,COMPL,NEND,RCV,15-MIN,12-11,16-30"
   "DS1-2-2:CSS-P,8,COMPL,NEND,RCV,15-MIN,12-11,16-30"
   "DS1-3-1:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-11,16-30"
   "DS1-3-2:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-11,16-30"
   "DS1-4-1:CSS-P,0,COMPL,NEND,RCV,15-MIN,12-11,16-30"
   "DS1-4-2:CSS-P,8,COMPL,NEND,RCV,15-MIN,12-11,16-30"
;
< RTRV-TH-T1::ALL:307;

   OCC-DCS-01 26-12-11 16:56:01
M  307 COMPLD
   "ALL:T-CSS-P,15-MIN,4"
   "ALL:T-CSS-P,1-DAY,0 (DISABLED)"
   "ALL:T-ES-P,15-MIN,0 (DISABLED)"
   "ALL:T-SES-P,15-MIN,10"
;
```

## gateway\_t1\_captures.txt

[Open the file](inputs/gateway_t1_captures.txt) · text, 5 KB

```
! Kelwood MG-450 captures, both gateways. Gateway clocks are local time.

!---- GW-OCC  Dec 3 (B. Jordan) ----
GW-OCC#show clock
10:40:22 PST Thu Dec 3 2026
GW-OCC#show controllers t1
T1 0/0 is up.  Description: SCT PRI 23/PRI/220917//SCT
  Framing ESF, Line Code B8ZS, Clock Source Line Primary
  No alarms detected.
  Data in current interval (622 seconds elapsed):
     0 Line Code Violations, 0 Path Code Violations
     0 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 0 Errored Secs
  Total Data (last 24 hours)
     0 Line Code Violations, 0 Path Code Violations
     0 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 0 Errored Secs, 0 Severely Err Secs, 0 Unavail Secs
T1 0/1 is up.  Description: TIE TO OCC-DCS-01 DS1-2-1
  Framing ESF, Line Code B8ZS, Clock Source Internal (system clock, from T1 0/0)
  No alarms detected.
  Data in current interval (622 seconds elapsed):
     0 Line Code Violations, 0 Path Code Violations
     9 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 9 Errored Secs
  Total Data (last 24 hours)
     0 Line Code Violations, 0 Path Code Violations
     1174 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 1174 Errored Secs, 0 Severely Err Secs, 0 Unavail Secs
     Elastic store last 24 hours: frames repeated 1174, frames deleted 0
GW-OCC#show network-clocks
  Priority 1  T1 0/0   GOOD   <- current source
  Priority 2  Internal GOOD

!---- GW-OCC  Dec 11 (V. Silva) ----
GW-OCC#show clock
08:20:41 PST Fri Dec 11 2026
GW-OCC#show controllers t1
T1 0/0 is up.  Description: SCT PRI 23/PRI/220917//SCT
  Framing ESF, Line Code B8ZS, Clock Source Line Primary
  No alarms detected.
  Data in current interval (341 seconds elapsed):
     0 Line Code Violations, 0 Path Code Violations
     0 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 0 Errored Secs
  Total Data (last 24 hours)
     0 Line Code Violations, 0 Path Code Violations
     0 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 0 Errored Secs, 0 Severely Err Secs, 0 Unavail Secs
T1 0/1 is up.  Description: TIE TO OCC-DCS-01 DS1-2-1
  Framing ESF, Line Code B8ZS, Clock Source Internal (system clock, from T1 0/0)
  No alarms detected.
  Data in current interval (341 seconds elapsed):
     0 Line Code Violations, 0 Path Code Violations
     3 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 3 Errored Secs
  Total Data (last 24 hours)
     0 Line Code Violations, 0 Path Code Violations
     773 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 773 Errored Secs, 0 Severely Err Secs, 0 Unavail Secs
     Elastic store last 24 hours: frames repeated 0, frames deleted 773
GW-OCC#show network-clocks
  Priority 1  T1 0/0   GOOD   <- current source
  Priority 2  Internal GOOD
GW-OCC#show running-config | include clock|controller|snmp|secret|hostname|version
version 12.8(3)K
hostname GW-OCC
enable secret 5 $1$kW8e$1oYp0cQw7rTzN4sVbXhLm/
network-clock-select 1 T1 0/0
controller T1 0/0
controller T1 0/1
snmp-server community salishRW-9931 RW
snmp-server location OCC comm rm 114

!---- GW-OMF  Dec 11 (V. Silva, remote) ----
GW-OMF#show clock
08:31:05 PST Fri Dec 11 2026
GW-OMF#show controllers t1
T1 0/0 is up.  Description: SCT PRI 23/PRI/220944//SCT
  Framing ESF, Line Code B8ZS, Clock Source Line Primary
  No alarms detected.
  Data in current interval (65 seconds elapsed):
     0 Line Code Violations, 0 Path Code Violations
     0 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 0 Errored Secs
  Total Data (last 24 hours)
     0 Line Code Violations, 0 Path Code Violations
     0 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 0 Errored Secs, 0 Severely Err Secs, 0 Unavail Secs
T1 0/1 is up.  Description: TIE TO OCC-DCS-01 DS1-2-2
  Framing ESF, Line Code B8ZS, Clock Source Internal (system clock, from T1 0/0)
  No alarms detected.
  Data in current interval (65 seconds elapsed):
     0 Line Code Violations, 0 Path Code Violations
     1 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 1 Errored Secs
  Total Data (last 24 hours)
     0 Line Code Violations, 0 Path Code Violations
     773 Slip Secs, 0 Fr Loss Secs, 0 Line Err Secs, 773 Errored Secs, 0 Severely Err Secs, 0 Unavail Secs
     Elastic store last 24 hours: frames repeated 0, frames deleted 773
GW-OMF#show network-clocks
  Priority 1  T1 0/0   GOOD   <- current source
  Priority 2  Internal GOOD
GW-OMF#show running-config | include clock|controller|snmp|secret|hostname|version
version 12.8(3)K
hostname GW-OMF
enable secret 5 $1$mT2a$Zq5uHd8eKf3vJw9xRpLs0.
network-clock-select 1 T1 0/0
controller T1 0/0
controller T1 0/1
snmp-server community salishRW-9931 RW
snmp-server location OMF bldg B telecom closet

! note BJ: did not capture GW-OMF on Dec 3. The slot 2 card change dropped 0/1 on both for about 4 min that morning.
```

## pellworth\_status\_report.pdf

[Open the file](inputs/pellworth_status_report.pdf) · PDF, 3 KB

```
Pellworth HT-220  HT2-60418
Page 1
Pellworth HT-220 status report
Unit HT2-60418, SRT-OCC-TIMING. Generated 2026-12-11 17:31:20 UTC by radio shop. All times UTC.
Receiver and oscillator
Item
Value
Mode
LOCKED TO GPS
Satellites
9 tracked, 8 used
Antenna
OK, 4.9 V 31 mA
Oscillator
Rubidium, warm, 1,366 days
Frequency against GPS, 24 h average
+2.1E-13
Time in holdover, last 90 days
0 min
Standing alarms
None
Outputs
Output
Module
Format
SSM
State
Phase against unit
reference
Assigned
1
1
DS1 ESF/B8ZS
PRS
ON
+6 ns
OCC-DCS-01 BITS-1
2
1
DS1 ESF/B8ZS
PRS
ON
+5 ns
spare
3
1
DS1 ESF/B8ZS
PRS
ON
+6 ns
spare
4
1
DS1 ESF/B8ZS
PRS
ON
+7 ns
spare
5
2
DS1 ESF/B8ZS
PRS
ON
-3 ns
Radio mux
6
2
DS1 ESF/B8ZS
PRS
ON
-2 ns
Radio simulcast controller
7
2
DS1 ESF/B8ZS
PRS
ON
-3 ns
spare
8
2
DS1 ESF/B8ZS
PRS
ON
-4 ns
spare
Event log, last 45 days
2026-11-03 17:20:11  GPS    10 SV TRACKED, SURVEY OK
2026-11-17 18:31:02  ACCESS FRONT PANEL UNLOCKED user=radio
2026-11-17 18:42:05  OUTPUT MODULE 1 REMOVED, OUT 1 TO 4 OFF
2026-11-17 18:51:31  OUTPUT MODULE 1 INSERTED, OUT 1 TO 4 ON, CONFIG RESTORED
2026-11-17 18:58:40  ACCESS FRONT PANEL LOCKED
2026-12-01 19:12:24  OUT 1  LOAD OPEN
2026-12-01 19:15:51  OUT 1  LOAD OK
2026-12-01 19:34:06  OUT 1  LOAD OPEN
2026-12-01 19:35:18  OUT 2  LOAD OK
2026-12-01 20:22:43  OUT 2  LOAD OPEN
2026-12-01 20:23:29  OUT 1  LOAD OK
2026-12-03 22:15:08  TEST JACK 1 IN USE
2026-12-03 22:24:50  TEST JACK 1 RELEASED
```

## site\_log\_OCC-DCS-01.docx

[Open the file](inputs/site_log_OCC-DCS-01.docx) · Word document, 38 KB

#### Site log: OCC-DCS-01, OCC comm room 114, rack 03

Telecom Maintenance, Salish Regional Transit. VS = Vikram Silva, BJ = Benjamin Jordan. All times are Pacific. Master ticket TT-26-08871.

##### Mon Nov 30, 13:20 to 16:00. VS

OMF Stores says the fax is dropping pages. First report of this that I know of, so calling today the start. The R7.4 upgrade was three weeks ago (Nov 8) and I would bet on that.

- Fax line is FX-OMF-01, goes 1-1 to 2-2 through the cross-connect. Dial tone fine, voice fine. Fax fails about every second or third long page run.

- Looked at PM on the craft screen. Slips on 1-1, 1-2, 2-1, 2-2 and 4-2. Nothing on 3-1, 3-2, 4-1. ES-P is up on the same five, and it looks like line errors to me.

- No alarms standing. Sync screen says NORM on REF-1.

- Five out of eight, so not the whole box. Cards 1, 2 and 4 are suspect, or the spans on them.

##### Tue Dec 1, 10:00 to 12:45. VS

- Ran the Tessaline diag collect first thing, saved it to the share (10:06).

- Replaced the BITS cable between the Pellworth shelf and the DCS (11:12). New 22 ga shielded, terminations checked with the meter. No change.

- Moved it from Pellworth output 1 to output 2 (11:34). No change after 45 min. Moved it back to output 1 (12:22).

- T1 test on 2-1: opened it at the DSX, put the handheld on toward the DCS with a line loopback up at the DCS port. QRSS, ESF/B8ZS, 30 min. Printout below.

| **Item**   | **Reading**                          |
|------------|--------------------------------------|
| Test       | BER QRSS, loopback at DS1-2-1, 30:00 |
| Timing     | TX CLK INTERNAL                      |
| Bit errors | 0                                    |
| CRC errors | 0                                    |
| Slips      | 0                                    |
| Result     | PASS                                 |

Clean test, zero slips. So the DCS port and the cable to it are good and the DCS is not what is slipping. Points at the Kelwood gateways or the carrier.

##### Wed Dec 2, 13:55 to 15:10. VS

- Tessaline TAP-114 step 6. Switched clock module A to B at 14:10. Screen said NORM on REF-1 right away.

- Slips went way up, about 14 in a quarter hour against 2 before. Same five T1s. Left it on B overnight to watch.

- OMF called at 17:05, the SCADA alarm screen is flooding. Wei Green is not happy.

##### Thu Dec 3, 10:40 to 15:45. BJ and VS

- New DS1 card in slot 2 (11:06), since both gateways land there. The ties were down 4 min. Same slip count after. Old card is back on the shelf, probably fine.

- Gateway GW-OCC checked. It clocks from its own SCT PRI, zero slips on the PRI. Slips on the tie T1 only.

- Frequency check with the handheld, step 8, 14:05 to 14:30, everything bridged at the DSX or the clock shelf test jack:

| **Time** | **Point measured**                       | **Frequency (Hz)** | **Test set reference** |
|----------|------------------------------------------|--------------------|------------------------|
| 14:06    | 1-1, incoming from SCT (71/HCGS/104482)  | 1,544,003.1        | INT                    |
| 14:15    | Pellworth output 1, BITS feed to the DCS | 1,544,003.1        | INT                    |
| 14:27    | 3-1, outgoing from the DCS               | 1,544,000.1        | INT                    |

VS: carrier is 3 Hz high, clock shelf is 3 Hz high, and the DCS is the only one sitting on 1.544. The DCS is the good one. I think the Pellworth has been off since the radio shop was in it.

BJ: I think SCT is off and the rest is a coincidence. We see trouble on 1-2 from them anyway.

- Step 5, forced the DCS onto REF-2 from 14:45 to 15:36. REF-2 is the SCT T1 on 1-2. Screen said NORM on REF-2. Slips the same on all five. So both references are bad, or we are wrong about what we are looking at. Released it back to auto.

##### Fri Dec 4, 13:10 to 14:00. BJ

- Step 7. Pulled clock module A (S/N CK3E-21440) and put in the spare from the cage, same part number, S/N CK3C-08812. Switched to it at 13:31.

- Slips went from 14 down to about 8 or 9 in a quarter hour and held there. Calling that a partial fix. The old module is likely going bad. Tagged it DEFECTIVE and put it in the outgoing Tessaline repair bin with B next in line if we get another spare.

- Did not get to step 9. Step 10 is a restart and drops everything, so not without a window.

##### Fri Dec 11, 08:15 to 09:30. VS

- Nothing changed since the 4th. Pulled the event log, both PM files, gateway captures, and a short TL1 session for whoever writes this up.

- Did not run a new diag collect, the one from the 1st should do.

- Craft login is still srtmaint / Rainier#2019 if anybody needs in.

## telecom\_tickets\_2026-11-09\_to\_12-11.xlsx

[Open the file](inputs/telecom_tickets_2026-11-09_to_12-11.xlsx) · Excel workbook, 8 KB

**Sheet: Export**

| Ticket | Opened (Pacific) | Reported by | Location | Circuit(s) | Reported trouble | Work notes | Status |
|---|---|---|---|---|---|---|---|
| TT-26-08760 | 2026-11-10 09:14 | OCC admin | PBX |   | Voicemail light stays on, ext 4410 | Reset MWI from the PBX console. | Closed |
| TT-26-08769 | 2026-11-12 06:48 | Traction power desk | TPSS 02 | SCADA-TPSS-02 | RTU comm fail, solid, not coming back | 48 V converter at the substation dead. Replaced, RTU back 09:30. | Closed |
| TT-26-08795 | 2026-11-17 10:31 | South Bus Base dispatch | South Bus Base | OPX-BB-01, OPX-BB-02, OPX-BB-03 | Phones garbled, then dead, all three at once | Cleared by itself around 11:05 before anyone rolled. | Closed |
| TT-26-08817 | 2026-11-20 07:40 | Facilities alarm desk | Rainier Vista comm room | DIAL-02 | Fire/intrusion dialer missed overnight check-in twice, then got through | Tested line, dial tone and level good. No trouble found. | Closed |
| TT-26-08836 | 2026-11-23 05:52 | East Bus Base tower | East Bus Base | OPX-BB-04, OPX-BB-08, RAD-BB-04 | Radio position and phones cutting in and out since about 05:35 | OK on arrival 07:20. No trouble found. | Closed |
| TT-26-08846 | 2026-11-25 13:05 | OCC supervisor | OCC floor |   | Cordless handsets drop when walking to the break room | Wi-Fi coverage. Sent to the network group. | Closed |
| TT-26-08871 | 2026-11-30 11:56 | OMF Stores | OMF Stores | FX-OMF-01 | Fax to the parts supplier stops partway, lost pages on 3 of 8 sends | Master ticket. See site log. | Open |
| TT-26-08880 | 2026-12-01 08:22 | Traction power desk | TPSS 07 | SCADA-TPSS-07 | RTU drops and comes right back, 5 times since midnight | Level and loopback good at the substation. Linked to 08871. | Open |
| TT-26-08884 | 2026-12-01 14:10 | OCC floor | OCC console 3 | RD-01 | Clicking on the Fire ringdown during a long call. Call stayed up. | Could not repeat it on a short call. | Open |
| TT-26-08890 | 2026-12-02 09:33 | Station ops | Interbay SB platform | PET-04 | Emergency telephone no dial tone | Handset cord cut. Replaced and tested 11:50. | Closed |
| TT-26-08893 | 2026-12-02 17:05 | Traction power desk | OMF | SCADA-TPSS-03, SCADA-TPSS-05, SCADA-TPSS-07, SCADA-TPSS-11 | Comm fail alarms on many RTUs, in and out, alarm screen hard to use | Linked to 08871. | Open |
| TT-26-08899 | 2026-12-03 09:20 | Radio Shop | OCC | RAD-TIE-01 | Pops on radio to phone patch | Linked to 08871. | Open |
| TT-26-08902 | 2026-12-03 09:48 | Elevator contracts | Harbor Steps | ELEV-04, ELEV-05 | Nightly phone auto test failed, modem handshake. Voice test by hand is good. | Asked them to test by voice each day until fixed. | Open |
| TT-26-08905 | 2026-12-03 10:15 | OMF training | OMF room 210 |   | Conference phone dead | Unplugged by cleaners. | Closed |
| TT-26-08908 | 2026-12-03 11:09 | OCC floor | OCC, OMF |   | Calls between OCC and OMF dropped, back in a few minutes | We were changing a card. BJ | Closed |
| TT-26-08911 | 2026-12-04 07:15 | Station ops | Elliott Bay NB platform | PET-02 | Clicks on the emergency telephone during the weekly test, talk is fine |   | Open |
| TT-26-08917 | 2026-12-05 08:06 | South Bus Base dispatch | South Bus Base | OPX-BB-01, RAD-BB-01, RAD-BB-02 | Phones and radio positions garbled, dropping | Cleared about 09:10. BJ thinks SCT. | Open |
| TT-26-08919 | 2026-12-06 15:27 | Station ops | Interbay | HOT-02 | Loud hum on the hotline to Marginal Way, all the time | Not worked yet. | Open |
| TT-26-08926 | 2026-12-07 06:55 | Facilities alarm desk | Georgetown comm room | DIAL-01 | Dialer fails check-in most nights, fire panel trouble light on | Linked to 08871. Facilities has it on hourly checks. | Open |
| TT-26-08929 | 2026-12-07 10:02 | Planning | OCC 3rd floor |   | Move two desk phones | Done 12-08. | Closed |
| TT-26-08934 | 2026-12-08 08:30 | OMF Payroll | OMF | FX-OMF-03 | Modem to the time clock service will not stay up |   | Open |
| TT-26-08938 | 2026-12-08 14:44 | Customer information | OCC |   | Outbound caller ID shows the old main number | PBX change request. | Open |
| TT-26-08941 | 2026-12-09 05:12 | East Bus Base dispatch | East Bus Base | OPX-BB-04, OPX-BB-05, TIE-BB-02 | Phones garbled, same as last time | Cleared about 05:55. | Open |

## tessaline\_support\_handbook\_extract.pdf

[Open the file](inputs/tessaline_support_handbook_extract.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Tessaline Networks  CSH-3310 issue 14
Page 1
Customer Support Handbook, TX-3310 family
Tessaline Networks Technical Assistance Center (TAC). Document CSH-3310, issue 14, September 2026.
Extract for contract customers: sections 2 to 6 and Field Notice FN-26-031.
2. Opening a service request
Severity 1 and 2 requests are opened by phone at 800-555-0142, any hour. The agent gives you a case
number. Send your written request and files to cases@tessaline-tac.com with the case number in the
subject line. Requests that arrive by email or the web portal without a call are logged at Severity 3 and
read on the next business day.
The agent checks the shelf serial number against your contract before the call goes to an engineer. A shelf
that is not listed is handled as billable time until your contract record is corrected, which your contract
contact can do by email to entitlement@tessaline-tac.com. Allow four business hours.
3. Severity
Severity
Meaning
What Tessaline does
What we need from you
1 Critical
Shelf down, or more than half of the
DS1s in service not carrying traffic, or
shelf cannot be managed and traffic is
at risk
Engineer on the line within 30
minutes, works without a break
until traffic is back
A qualified person at
the shelf and on the
bridge for the whole
time
2 Major
Traffic is carried but impaired, or a
common function (control, clock,
power) is failed or cannot be trusted
Engineer calls back within 4
hours, daily work until there is a
fix or workaround
A contact reachable by
phone during their
working hours, and an
agreed window for work
that affects service
3 Minor
Little or no effect on traffic
Next business day
Email contact
4 Question
Information, documentation, feature
requests
Three business days
Email contact
4. What to include in the request
•
Company, site address, contract number, shelf serial number, software release.
•
Site contact and a second contact, with phone numbers and hours.
•
A description of the trouble, when it was first seen, and whether it is present now.
•
What changed at the site in the 30 days before it was first seen.
•
TAP steps completed, with the result of each, and any step not done.
•
Clock and controller modules now in the shelf, with serial, revision and firmware.
•
A diagnostic collect (DIAG COLLECT) taken with the modules now in the shelf, no more than 72 hours
old. It does not affect service and takes about ten minutes.
•
Event log and PM exports as text or CSV. Please do not send screenshots.
Files up to 25 MB per message. Case files are kept for seven years and may be shared with our
engineering partners.

--- page 2 of 3 ---
Tessaline Networks  CSH-3310 issue 14
Page 2
5. TAP-114, DS1 controlled slips or synchronization trouble
Work the steps in order. Stop when the trouble clears. If it has not cleared, open a service request.
Step
Action
Affects service
1
Check the status of the office timing supply and of the output that feeds BITS-1.
No
2
Retrieve synchronization status, standing alarms and DS1 PM.
No
3
Check the BITS cable, its shield ground and its termination. Replace the cable if in doubt.
No
4
Move the BITS feed to another output of the timing supply.
No
5
Force the shelf to its other reference (OPR-SYNCNSW) for at least 30 minutes. Retrieve
synchronization status and PM for each full interval. Release.
No
6
Switch to the standby clock module. Retrieve PM for at least two full intervals.
No
7
Replace the active clock module with a spare. Allow 6 minutes for warm-up, then switch
to it.
No
8
Measure DS1 output frequency.
No
9
Switch to the standby controller (SW-DX CTLR). Retrieve synchronization status after 10
minutes.
No
10
Restart the shelf (INIT-SYS, cold). All cross-connects drop for 6 to 9 minutes. Clock
module history and any log or PM data not exported are erased.
Yes
6. Returning modules
Use an RMA number from TAC on every return. Modules sent to the repair depot are erased and reloaded
on arrival, before test. Units under warranty or an advance parts contract are exchanged, not returned to
you.

--- page 3 of 3 ---
Tessaline Networks  CSH-3310 issue 14
Page 3
Field Notice FN-26-031
Item
Detail
Title
3310-CLK3 revision A to C may not acquire a reference under R7.4
Issued
October 6, 2026
Product
TX-3310 shelf running R7.4.0 or later
Affected modules
3310-CLK3 revision A, B or C with module firmware below 3.0
Not affected
3310-CLK3 revision D and later (all ship with firmware 3.0 or above). Any revision under R7.2
and earlier.
Symptom. After an affected module is made active, synchronization status shows MODE=NORM and a
selected reference, but the module does not lock to that reference. Controlled slips may be counted on
DS1 ports.
Cause. R7.4 starts reference acquisition with a message that module firmware below 3.0 does not answer.
The controller does not check for the answer.
Action. Do not use affected modules in shelves running R7.4. Replace with revision D or later. Firmware
on revision A to C modules cannot be updated in the field. Contract customers may ask TAC for an
exchange under this notice.
Status. Closed. No software change is planned.
```
