# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LDTA\_26-018\_Calculations.xlsx

[Open the file](output/LDTA_26-018_Calculations.xlsx) · Excel workbook, 63 KB

**Sheet: Summary**

| Supporting calculations: LDTA RFP 26-018 passenger help points |   |   |   |   |
|---|---|---|---|---|
| Blue = input taken from a source document or a design choice. Black = formula. Change an input and every sheet recalculates. |   |   |   |   |
| Result: FEASIBLE WITH CONDITIONS (EP-07 section 5). Conditions are listed in the assessment. |   |   |   |   |
| Check | Result | Limit | Status | Where / note |
| Unit input, standby, winter night, W | 20.8761 | 22.95 | PASS | Power. Limit is 90% of 25.5 W |
| Unit input, call, heater held off, setting 7, W | 21.4221 | 22.95 | PASS | Power. Needs load-management firmware (N2) |
| Unit input, call with everything on, W | 31.0227 | 25.5 | FAIL limit | Power. Today's firmware: not usable |
| Heater-off time to first frost, min | 24 | 15 | PASS | Other checks. Limit is the 15 min design call |
| Lowest speech margin over A-1, dB | 0 | 0 | PASS | Locations. SP-4 at setting 7 or below everywhere |
| Locations not served as surveyed | 5 |   | LDTA action | Locations. LDTA corrects the runs under C.11 |
| Runs over 295 ft needing a channel test | 7 |   | LDTA action | Locations |
| Stations failing PoE budget or ports after additions | 0 | 0 | PASS | Station PoE |
| Lowest UPS runtime after additions, min | 116.218 | 90 | PASS | Station UPS |
| Highest WAN loading, recording at P4 | 0.694 | 0.7 | PASS | Station WAN. Division Street |
| MTBF, h | 78740.2 | 75000 | PASS | Other checks |
| Total cost, \$ | 187245 |   |   | Cost |
| Lowest price at 30% margin, \$ | 267493 | 278000 | PASS | Cost. Limit is C.10 |
| Gross margin at the price limit | 0.3265 | 0.3 | PASS | Cost |
| First article, week after NTP | 17 | 18 | PASS | Schedule |
| 20 units, week after NTP | 24 | 26 | PASS | Schedule |
| 64 units, week after NTP | 31 | 34 | PASS | Schedule |
| Material at risk before acceptance, \$ | 67364.6 |   | Finance approval | Schedule. EP-07 section 6 |
| Station results and equipment to add |   |   |   |   |
| Station | Help points | Injector MI-4 | Battery module EBM-480 | Runs LDTA must correct |
| Ashmead Street | 4 | 0 | 0 | None |
| Boone Avenue | 3 | 0 | 0 | None |
| Canal Road | 4 | 1 | 0 | 2: HP-CAN-02, HP-CAN-03 |
| Division Street | 6 | 1 | 0 | None |
| Eastlack | 3 | 0 | 0 | None |
| Ferris Junction | 5 | 1 | 0 | 1: HP-FER-02 |
| Grantley Road | 4 | 1 | 0 | None |
| Holme Street | 5 | 0 | 1 | None |
| Iron Works | 2 | 1 | 0 | 1: HP-IRW-02 |
| Kerlin Avenue | 4 | 0 | 0 | None |
| Linden Terminal | 8 | 0 | 1 | 1: HP-LIN-07 |
| Mill Creek Road | 3 | 0 | 0 | None |
| Norris Landing | 3 | 0 | 1 | None |
| Orchard Park | 4 | 0 | 0 | None |
| Total | 58 | 5 | 3 | 5 |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Source documents: Attachment C (June 29, 2026); Station Survey Issue 2; EDP-400 Rev. F; Cost and Schedule Data (July 2026); EP-07 Rev. 5. |   |   |   |   |
| A. Requirements, survey constants and company rules |   |   |   |   |
| Limit at unit, 802.3at Type 2, W | 25.5 | EDP-400 Table 2 text; P-1 |   |   |
| Limit at unit, 802.3af Type 1, W | 12.95 | EDP-400 Table 2 text; P-1 |   |   |
| EP-07 design fraction of limit | 0.9 | EP-07 s.3 |   |   |
| Port voltage, V | 53 | Survey note 2. Same voltage assumed for injectors |   |   |
| DC loop resistance, ohm per 328 ft | 12.5 | Survey note 6 |   |   |
| Switch supply efficiency | 0.88 | Survey note 2 |   |   |
| Midspan injector efficiency | 0.85 | Survey note 2 |   |   |
| Maximum cable run (channel), ft | 328 | 100 m, includes patch cords |   |   |
| Fixed-cable length that always leaves 10 m for cords, ft | 295 | 90 m permanent link, TIA-568 |   |   |
| PoE reserved per Class 4 port, W | 30 | P-2 |   |   |
| UPS runtime required, min | 90 | P-4 |   |   |
| Battery module usable energy, Wh | 480 | Distributor quote KD-70418 |   |   |
| Battery modules allowed per station | 2 | P-4 |   |   |
| WAN loading limit | 0.7 | N-1 |   |   |
| Speech level above ambient, dB | 10 | A-1 |   |   |
| Maximum speech level, dBA | 100 | A-2 |   |   |
| Call audio, Mb/s | 0.1 | EDP-400 s.5 |   |   |
| MTBF required, h | 75000 | S-2 |   |   |
| Contract units | 64 | C.1 (58 installed + 6 spares) |   |   |
| Price limit, \$ | 278000 | C.10 |   |   |
| Notice to proceed | 2026-10-05 | C.9 |   |   |
| Highest volume setting used in this bid | 7 | Design choice: setting 8 is locked out (see Power) |   |   |
| B. Module loads at the 12 V bus, W (EDP-400 Table 1) |   |   |   |   |
| Module | Standby | Call |   |   |
| Main board MB-4 | 3.1 | 3.6 |   |   |
| Audio amplifier, idle | 0.2 | see C |   |   |
| Beacon BL-2 | 1.4 | 3.9 |   |   |
| Button and faceplate lamps | 0.5 | 0.5 |   |   |
| Camera CM-3, infrared off | 2.8 | 2.8 |   |   |
| Camera CM-3, infrared on | 4.4 | 4.4 |   |   |
| Hearing-loop driver AL-1 | 0.2 | 2.9 |   |   |
| Window heater HT-2, on | 8.5 | 8.5 |   |   |
| C. Speech level and amplifier load (EDP-400 Table 3) |   |   |   |   |
| Volume setting | Setting | SP-1, dBA | Amplifier, W | SP-4, dBA |
| Setting 4 | 4 | 79 | 0.9 | 84 |
| Setting 5 | 5 | 82 | 1.4 | 87 |
| Setting 6 | 6 | 85 | 2.1 | 90 |
| Setting 7 | 7 | 88 | 3.5 | 93 |
| Setting 8 | 8 | 91 | 6.4 | 96 |
| SP-4 gain over SP-1, dB | 5 |   |   |   |
| D. Front end and converter efficiency (EDP-400 Table 2, interpolated linearly) |   |   |   |   |
| Point | Bus load, W | Efficiency |   |   |
| 1 | 5 | 0.8 |   |   |
| 2 | 10 | 0.85 |   |   |
| 3 | 15 | 0.87 |   |   |
| 4 | 20 | 0.88 |   |   |
| 5 | 30 | 0.88 |   |   |
| E. Camera stream profiles (EDP-400 section 5) |   |   |   |   |
| Profile | Mb/s | Pixels | Frames/s |   |
| P1 | 4 | 1920 x 1080 | 15 |   |
| P2 | 2.8 | 1920 x 1080 | 10 |   |
| P3 | 1.9 | 1280 x 720 | 15 |   |
| P4 | 1.3 | 1280 x 720 | 10 |   |
| F. Failure rates, failures per 10^9 h (EDP-400 section 6) |   |   |   |   |
| HP-400 base unit (SP-4 same rate as SP-1) | 8900 |   |   |   |
| CM-3 | 2100 |   |   |   |
| HT-2 | 350 |   |   |   |

… (14 more rows in the original file)

**Sheet: Power**

| Power at the unit: operating cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Input = bus load / efficiency. Pass needs no more than 90% of the 802.3 limit at the unit (EP-07 s.3). Columns B to E are the case switches. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Mode | Heater on | Infrared on | Volume setting | Main board | Amplifier | Beacon | Lamps | Camera | Loop | Heater | Bus total, W | Efficiency | Unit input, W | % of 25.5 W |
| 1. Standby, winter night (BID) | S | 1 | 1 | - | 3.1 | 0.2 | 1.4 | 0.5 | 4.4 | 0.2 | 8.5 | 18.3 | 0.8766 | 20.8761 | 0.8187 |
| 2. Call, winter night, heater off, setting 7 (BID) | C | 0 | 1 | 7 | 3.6 | 3.5 | 3.9 | 0.5 | 4.4 | 2.9 | 0 | 18.8 | 0.8776 | 21.4221 | 0.8401 |
| 3. Call, winter night, all on, setting 7 | C | 1 | 1 | 7 | 3.6 | 3.5 | 3.9 | 0.5 | 4.4 | 2.9 | 8.5 | 27.3 | 0.88 | 31.0227 | 1.2166 |
| 4. Call, winter day, all on, setting 7 | C | 1 | 0 | 7 | 3.6 | 3.5 | 3.9 | 0.5 | 2.8 | 2.9 | 8.5 | 25.7 | 0.88 | 29.2045 | 1.1453 |
| 5. Call, winter night, all on, setting 4 | C | 1 | 1 | 4 | 3.6 | 0.9 | 3.9 | 0.5 | 4.4 | 2.9 | 8.5 | 24.7 | 0.88 | 28.0682 | 1.1007 |
| 6. Call, winter night, heater off, setting 8 | C | 0 | 1 | 8 | 3.6 | 6.4 | 3.9 | 0.5 | 4.4 | 2.9 | 0 | 21.7 | 0.88 | 24.6591 | 0.967 |
| 7. Standby, winter day, heater on | S | 1 | 0 | - | 3.1 | 0.2 | 1.4 | 0.5 | 2.8 | 0.2 | 8.5 | 16.7 | 0.8734 | 19.1207 | 0.7498 |
| 8. Standby, night above +5 C, heater off | S | 0 | 1 | - | 3.1 | 0.2 | 1.4 | 0.5 | 4.4 | 0.2 | 0 | 9.8 | 0.848 | 11.5566 | 0.4532 |
| Type 2 design limit at 90%, W | 22.95 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Type 1 design limit at 90%, W | 11.655 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bus power spare in bid call case, W | 1.396 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heater duty that spare could support in a call | 0.1642 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 2 is the bid configuration. Firmware (task N2) must hold the heater off whenever a call is up; firmware 4.2 does not do this today. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 5 shows that turning the volume down does not help: with the heater on, no call setting is inside 25.5 W. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 6 is inside 25.5 W but over the 90% rule, so setting 8 is locked out. Setting 7 with SP-4 gives 93 dBA, enough for the loudest location (82 dBA). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 8 is the lightest night standby load. It only just passes on a Type 1 source; with the heater on (case 1) or in a call (case 2) a Type 1 source cannot carry the unit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit spread: Table 1 loads are the highest of three units. The heater was measured at -20 C, the other modules at 23 C. N5/N6 must confirm the combined figure at -20 C and +45 C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Locations**

| Location results: 58 help points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to H are the LDTA survey. Feed (I) is a design choice: the shortest runs at a station go on the injector. Port power uses the surveyed length, capped at 328 ft for runs LDTA must shorten. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Location | Station | Position | Mounting | Cable | Length, ft | Ambient, dBA | Survey remarks | Feed | Served as surveyed? | Cord allowance left to 328 ft, ft | Level needed, dBA | SP-4 setting needed | SP-4 level, dBA | Margin over A-1, dB | Reserve at setting 7, dB |
| HP-ASH-01 | Ashmead Street | Inbound platform, north end | Wall | Cat 5e | 262 | 77 |   | Switch | Yes | 66 | 87 | 5 | 87 | 0 | 6 |
| HP-ASH-02 | Ashmead Street | Inbound platform, stair head | Wall | Cat 5e | 148 | 76 |   | Switch | Yes | 180 | 86 | 5 | 87 | 1 | 7 |
| HP-ASH-03 | Ashmead Street | Outbound platform, north end | Pedestal | Cat 5e | 287 | 79 | Pedestal base corroded; LDTA to replace | Switch | Yes | 41 | 89 | 6 | 90 | 1 | 4 |
| HP-ASH-04 | Ashmead Street | Outbound platform, elevator | Wall | Cat 6 | 171 | 75 |   | Switch | Yes | 157 | 85 | 5 | 87 | 2 | 8 |
| HP-BOO-01 | Boone Avenue | Inbound platform, mid | Wall | Cat 5e | 194 | 78 |   | Switch | Yes | 134 | 88 | 6 | 90 | 2 | 5 |
| HP-BOO-02 | Boone Avenue | Outbound platform, mid | Wall | Cat 5e | 233 | 80 | Adjacent to expressway | Switch | Yes | 95 | 90 | 6 | 90 | 0 | 3 |
| HP-BOO-03 | Boone Avenue | Street entrance | Pedestal | Cat 5e | 96 | 74 |   | Switch | Yes | 232 | 84 | 4 | 84 | 0 | 9 |
| HP-CAN-01 | Canal Road | Platform, east end | Pedestal | Cat 5e | 241 | 72 |   | Injector | Yes | 87 | 82 | 4 | 84 | 2 | 11 |
| HP-CAN-02 | Canal Road | Platform, west end | Pedestal | Cat 5e | 356 | 71 | TDR repeated 4/9, same result | Injector | NO: too long | -28 | 81 | 4 | 84 | 3 | 12 |
| HP-CAN-03 | Canal Road | Parking lot, row C | Pedestal | Cat 3, 3-pair | 310 | 66 | Former analog phone pair, direct burial | Injector | NO: Cat 3 | 18 | 76 | 4 | 84 | 8 | 17 |
| HP-CAN-04 | Canal Road | Ticket machine shelter | Wall | Cat 5e | 118 | 68 |   | Injector | Yes | 210 | 78 | 4 | 84 | 6 | 15 |
| HP-DIV-01 | Division Street | Mezzanine, fare line | Wall | Cat 6 | 88 | 76 |   | Injector | Yes | 240 | 86 | 5 | 87 | 1 | 7 |
| HP-DIV-02 | Division Street | Inbound platform, north end | Wall | Cat 6 | 274 | 81 |   | Switch | Yes | 54 | 91 | 7 | 93 | 2 | 2 |
| HP-DIV-03 | Division Street | Inbound platform, south end | Wall | Cat 6 | 226 | 82 |   | Injector | Yes | 102 | 92 | 7 | 93 | 1 | 1 |
| HP-DIV-04 | Division Street | Outbound platform, north end | Wall | Cat 6 | 291 | 81 |   | Switch | Yes | 37 | 91 | 7 | 93 | 2 | 2 |
| HP-DIV-05 | Division Street | Outbound platform, south end | Wall | Cat 6 | 248 | 82 |   | Switch | Yes | 80 | 92 | 7 | 93 | 1 | 1 |
| HP-DIV-06 | Division Street | Elevator lobby | Wall | Cat 6 | 132 | 73 |   | Injector | Yes | 196 | 83 | 4 | 84 | 1 | 10 |
| HP-EAS-01 | Eastlack | Inbound platform, shelter | Wall | Cat 5e | 167 | 70 |   | Switch | Yes | 161 | 80 | 4 | 84 | 4 | 13 |
| HP-EAS-02 | Eastlack | Outbound platform, shelter | Wall | Cat 5e | 209 | 71 |   | Switch | Yes | 119 | 81 | 4 | 84 | 3 | 12 |
| HP-EAS-03 | Eastlack | Bus loop | Pedestal | Cat 5e | 298 | 75 |   | Switch | Yes, test run | 30 | 85 | 5 | 87 | 2 | 8 |
| HP-FER-01 | Ferris Junction | Platform 1, east end | Pedestal | Cat 5e | 252 | 77 |   | Switch | Yes | 76 | 87 | 5 | 87 | 0 | 6 |
| HP-FER-02 | Ferris Junction | Platform 1, west end | Pedestal | Cat 5e | 341 | 76 | Splice box at approx. 190 ft | Switch | NO: too long | -13 | 86 | 5 | 87 | 1 | 7 |
| HP-FER-03 | Ferris Junction | Platform 2, east end | Pedestal | Cat 5e | 279 | 78 |   | Switch | Yes | 49 | 88 | 6 | 90 | 2 | 5 |
| HP-FER-04 | Ferris Junction | Platform 2, west end | Pedestal | Cat 5e | 316 | 79 |   | Switch | Yes, test run | 12 | 89 | 6 | 90 | 1 | 4 |
| HP-FER-05 | Ferris Junction | Underpass | Wall | Cat 6 | 143 | 74 |   | Injector | Yes | 185 | 84 | 4 | 84 | 0 | 9 |
| HP-GRA-01 | Grantley Road | Inbound platform, stair head | Wall | Cat 5e | 158 | 77 |   | Injector | Yes | 170 | 87 | 5 | 87 | 0 | 6 |
| HP-GRA-02 | Grantley Road | Inbound platform, south end | Wall | Cat 5e | 284 | 78 |   | Injector | Yes | 44 | 88 | 6 | 90 | 2 | 5 |
| HP-GRA-03 | Grantley Road | Outbound platform, stair head | Wall | Cat 5e | 186 | 77 |   | Injector | Yes | 142 | 87 | 5 | 87 | 0 | 6 |
| HP-GRA-04 | Grantley Road | Outbound platform, south end | Wall | Cat 5e | 307 | 79 |   | Injector | Yes, test run | 21 | 89 | 6 | 90 | 1 | 4 |
| HP-HOL-01 | Holme Street | Mezzanine, fare line | Wall | Cat 5e | 102 | 75 |   | Switch | Yes | 226 | 85 | 5 | 87 | 2 | 8 |
| HP-HOL-02 | Holme Street | Inbound platform, north end | Wall | Cat 5e | 238 | 80 |   | Switch | Yes | 90 | 90 | 6 | 90 | 0 | 3 |
| HP-HOL-03 | Holme Street | Inbound platform, south end | Wall | Cat 5e | 269 | 81 |   | Switch | Yes | 59 | 91 | 7 | 93 | 2 | 2 |
| HP-HOL-04 | Holme Street | Outbound platform, north end | Wall | Cat 5e | 255 | 80 |   | Switch | Yes | 73 | 90 | 6 | 90 | 0 | 3 |
| HP-HOL-05 | Holme Street | Outbound platform, south end | Wall | Cat 5e | 293 | 82 | Curve squeal; reading includes 2 trains | Switch | Yes | 35 | 92 | 7 | 93 | 1 | 1 |
| HP-IRW-01 | Iron Works | Platform, mid | Wall | Cat 5e | 137 | 73 |   | Injector | Yes | 191 | 83 | 4 | 84 | 1 | 10 |
| HP-IRW-02 | Iron Works | Parking lot, row A | Pedestal | Cat 3, 3-pair | 265 | 67 | Former analog phone pair | Injector | NO: Cat 3 | 63 | 77 | 4 | 84 | 7 | 16 |
| HP-KER-01 | Kerlin Avenue | Inbound platform, mid | Wall | Cat 5e | 176 | 76 |   | Switch | Yes | 152 | 86 | 5 | 87 | 1 | 7 |
| HP-KER-02 | Kerlin Avenue | Outbound platform, mid | Wall | Cat 5e | 218 | 78 |   | Switch | Yes | 110 | 88 | 6 | 90 | 2 | 5 |
| HP-KER-03 | Kerlin Avenue | Outbound platform, west end | Wall | Cat 5e | 302 | 80 |   | Switch | Yes, test run | 26 | 90 | 6 | 90 | 0 | 3 |
| HP-KER-04 | Kerlin Avenue | Street entrance | Pedestal | Cat 5e | 111 | 74 |   | Switch | Yes | 217 | 84 | 4 | 84 | 0 | 9 |
| HP-LIN-01 | Linden Terminal | Main concourse, information desk | Wall | Cat 6 | 124 | 72 |   | Switch | Yes | 204 | 82 | 4 | 84 | 2 | 11 |
| HP-LIN-02 | Linden Terminal | Main concourse, east doors | Wall | Cat 6 | 208 | 73 |   | Switch | Yes | 120 | 83 | 4 | 84 | 1 | 10 |
| HP-LIN-03 | Linden Terminal | Track 1 platform, mid | Wall | Cat 6 | 183 | 79 |   | Switch | Yes | 145 | 89 | 6 | 90 | 1 | 4 |
| HP-LIN-04 | Linden Terminal | Track 1 platform, south end | Wall | Cat 6 | 312 | 81 |   | Switch | Yes, test run | 16 | 91 | 7 | 93 | 2 | 2 |
| HP-LIN-05 | Linden Terminal | Track 2 platform, mid | Wall | Cat 6 | 197 | 79 |   | Switch | Yes | 131 | 89 | 6 | 90 | 1 | 4 |
| HP-LIN-06 | Linden Terminal | Track 2 platform, south end | Wall | Cat 6 | 322 | 82 |   | Switch | Yes, test run | 6 | 92 | 7 | 93 | 1 | 1 |
| HP-LIN-07 | Linden Terminal | Bus bay 4 | Pedestal | Cat 5e | 402 | 78 | Run goes via old baggage room | Switch | NO: too long | -74 | 88 | 6 | 90 | 2 | 5 |
| HP-LIN-08 | Linden Terminal | Elevator lobby | Wall | Cat 6 | 149 | 70 |   | Switch | Yes | 179 | 80 | 4 | 84 | 4 | 13 |
| HP-MIL-01 | Mill Creek Road | Inbound platform | Wall | Cat 5e | 154 | 71 |   | Switch | Yes | 174 | 81 | 4 | 84 | 3 | 12 |
| HP-MIL-02 | Mill Creek Road | Outbound platform | Wall | Cat 5e | 201 | 72 |   | Switch | Yes | 127 | 82 | 4 | 84 | 2 | 11 |
| HP-MIL-03 | Mill Creek Road | Parking lot, kiosk | Pedestal | Cat 5e | 289 | 67 |   | Switch | Yes | 39 | 77 | 4 | 84 | 7 | 16 |
| HP-NOR-01 | Norris Landing | Platform, north end | Pedestal | Cat 5e | 223 | 69 |   | Switch | Yes | 105 | 79 | 4 | 84 | 5 | 14 |
| HP-NOR-02 | Norris Landing | Platform, south end | Pedestal | Cat 5e | 246 | 70 |   | Switch | Yes | 82 | 80 | 4 | 84 | 4 | 13 |
| HP-NOR-03 | Norris Landing | Ferry walkway | Pedestal | Cat 5e | 318 | 73 |   | Switch | Yes, test run | 10 | 83 | 4 | 84 | 1 | 10 |
| HP-ORC-01 | Orchard Park | Inbound platform, mid | Wall | Cat 6 | 162 | 75 |   | Switch | Yes | 166 | 85 | 5 | 87 | 2 | 8 |
| HP-ORC-02 | Orchard Park | Outbound platform, mid | Wall | Cat 6 | 191 | 76 |   | Switch | Yes | 137 | 86 | 5 | 87 | 1 | 7 |
| HP-ORC-03 | Orchard Park | Outbound platform, east end | Wall | Cat 6 | 277 | 78 |   | Switch | Yes | 51 | 88 | 6 | 90 | 2 | 5 |

… (7 more rows and more columns in the original file)

**Sheet: Station PoE**

| Station PoE budget, ports and injectors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-2, P-3. Type 1 switches: every help point goes on an injector. Type 2: only as many as the budget forces. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Station | Help points | PoE standard | Switch budget, W | Reserved now, W | Reserved with all help points on switch, W | Fits switch alone? | Minimum on injector | On injector (Locations) | Reserved on switch after split, W | Budget result | Free ports | Ports result | MI-4 | MI-8 |
| ASH | Ashmead Street | 4 | 802.3at Type 2 | 370 | 214.2 | 334.2 | Yes | 0 | 0 | 334.2 | PASS | 9 | PASS | 0 | 0 |
| BOO | Boone Avenue | 3 | 802.3at Type 2 | 370 | 198.6 | 288.6 | Yes | 0 | 0 | 288.6 | PASS | 11 | PASS | 0 | 0 |
| CAN | Canal Road | 4 | 802.3af Type 1 | 195 | 89.6 | 209.6 | No: Type 1 | 4 | 4 | 89.6 | PASS | 12 | PASS | 1 | 0 |
| DIV | Division Street | 6 | 802.3at Type 2 | 370 | 261 | 441 | No: budget | 3 | 3 | 351 | PASS | 7 | PASS | 1 | 0 |
| EAS | Eastlack | 3 | 802.3at Type 2 | 370 | 183.2 | 273.2 | Yes | 0 | 0 | 273.2 | PASS | 13 | PASS | 0 | 0 |
| FER | Ferris Junction | 5 | 802.3at Type 2 | 370 | 246.4 | 396.4 | No: budget | 1 | 1 | 366.4 | PASS | 8 | PASS | 1 | 0 |
| GRA | Grantley Road | 4 | 802.3af Type 1 | 195 | 105 | 225 | No: Type 1 | 4 | 4 | 105 | PASS | 11 | PASS | 1 | 0 |
| HOL | Holme Street | 5 | 802.3at Type 2 | 370 | 207.2 | 357.2 | Yes | 0 | 0 | 357.2 | PASS | 9 | PASS | 0 | 0 |
| IRW | Iron Works | 2 | 802.3af Type 1 | 195 | 77 | 137 | No: Type 1 | 2 | 2 | 77 | PASS | 15 | PASS | 1 | 0 |
| KER | Kerlin Avenue | 4 | 802.3at Type 2 | 370 | 229.4 | 349.4 | Yes | 0 | 0 | 349.4 | PASS | 10 | PASS | 0 | 0 |
| LIN | Linden Terminal | 8 | 802.3at Type 2 | 740 | 424 | 664 | Yes | 0 | 0 | 664 | PASS | 14 | PASS | 0 | 0 |
| MIL | Mill Creek Road | 3 | 802.3at Type 2 | 370 | 191 | 281 | Yes | 0 | 0 | 281 | PASS | 12 | PASS | 0 | 0 |
| NOR | Norris Landing | 3 | 802.3at Type 2 | 370 | 175.6 | 265.6 | Yes | 0 | 0 | 265.6 | PASS | 13 | PASS | 0 | 0 |
| ORC | Orchard Park | 4 | 802.3at Type 2 | 370 | 221.8 | 341.8 | Yes | 0 | 0 | 341.8 | PASS | 10 | PASS | 0 | 0 |
| Total |   | 58 |   |   |   |   |   | 14 | 14 |   |   |   |   | 5 | 0 |
| Survey counts checked: ports in use x 30, 15.4 and 7 W agree with the reserved figure at every station; 58 locations agree with the station totals. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LDTA must switch PoE off on the switch ports that feed an injector, so that no power is reserved for them. DIV and FER keep spare injector ports (1 and 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Station UPS**

| Station UPS runtime |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-4. Winter night at -20 C: all units in standby with heater on, one in a call for the whole period. Runtime = usable energy / load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Station | Help points | Usable energy, Wh | Load now, W | Help points standby, W | One in call, extra W | Station load, W | Runtime as is, min | Energy needed for 90 min, Wh | Battery modules EBM-480 | Runtime with modules, min | UPS result | Load, % of 1350 W | Further loss of existing battery allowed | Rack units needed / free |
| ASH | Ashmead Street | 4 | 1010 | 318 | 101.663 | 0.7576 | 420.42 | 144.141 | 630.631 | 0 | 144.141 | PASS | 0.3114 | 0.3756 | 0 / 5 ok |
| BOO | Boone Avenue | 3 | 935 | 296 | 75.1354 | 0.7248 | 371.86 | 150.863 | 557.79 | 0 | 150.863 | PASS | 0.2755 | 0.4034 | 0 / 4 ok |
| CAN | Canal Road | 4 | 905 | 262 | 106.561 | 0.8134 | 369.374 | 147.005 | 554.061 | 0 | 147.005 | PASS | 0.2736 | 0.3878 | 1 / 6 ok |
| DIV | Division Street | 6 | 1080 | 402 | 154.814 | 0.7602 | 557.575 | 116.218 | 836.362 | 0 | 116.218 | PASS | 0.413 | 0.2256 | 1 / 5 ok |
| EAS | Eastlack | 3 | 890 | 271 | 76.4456 | 0.7648 | 348.21 | 153.356 | 522.316 | 0 | 153.356 | PASS | 0.2579 | 0.4131 | 0 / 4 ok |
| FER | Ferris Junction | 5 | 1225 | 355 | 130.132 | 0.7857 | 485.918 | 151.26 | 728.876 | 0 | 151.26 | PASS | 0.3599 | 0.405 | 1 / 7 ok |
| GRA | Grantley Road | 4 | 1140 | 240 | 105.892 | 0.7981 | 346.691 | 197.294 | 520.036 | 0 | 197.294 | PASS | 0.2568 | 0.5438 | 1 / 4 ok |
| HOL | Holme Street | 5 | 690 | 388 | 127.753 | 0.7615 | 516.515 | 80.1526 | 774.772 | 1 | 135.911 | PASS | 0.3826 | 0.5728 | 2 / 3 ok |
| IRW | Iron Works | 2 | 760 | 214 | 52.3414 | 0.77 | 267.111 | 170.715 | 400.667 | 0 | 170.715 | PASS | 0.1979 | 0.4728 | 1 / 5 ok |
| KER | Kerlin Avenue | 4 | 970 | 331 | 101.16 | 0.7675 | 432.927 | 134.434 | 649.391 | 0 | 134.434 | PASS | 0.3207 | 0.3305 | 0 / 4 ok |
| LIN | Linden Terminal | 8 | 1120 | 612 | 204.239 | 0.7857 | 817.024 | 82.2497 | 1225.54 | 1 | 117.5 | PASS | 0.6052 | 0.3343 | 2 / 8 ok |
| MIL | Mill Creek Road | 3 | 1005 | 283 | 76.1797 | 0.7589 | 359.939 | 167.529 | 539.908 | 0 | 167.529 | PASS | 0.2666 | 0.4628 | 0 / 5 ok |
| NOR | Norris Landing | 3 | 440 | 268 | 77.4641 | 0.7785 | 346.243 | 76.2471 | 519.364 | 1 | 159.426 | PASS | 0.2565 | 0.9105 | 2 / 4 ok |
| ORC | Orchard Park | 4 | 1120 | 307 | 101.542 | 0.7512 | 409.293 | 164.185 | 613.94 | 0 | 164.185 | PASS | 0.3032 | 0.4518 | 0 / 6 ok |
| Total |   | 58 |   |   |   |   |   |   |   | 3 |   |   |   |   |   |
| Column O: how much more energy the existing battery could lose, after the April 2026 test, before the station falls below 90 min. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Norris Landing: with one module, the 2019 batteries have to supply only the energy needed beyond 480 Wh. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Station WAN**

| Station WAN loading |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N-1. Surveyed peak + one unit in a call (P1 + call audio) + all others recording. Limit 70% of rated speed. |   |   |   |   |   |   |   |   |   |   |   |
| Code | Station | Help points | Link, Mb/s | Peak now, Mb/s | Limit, Mb/s | Total, recording at P4, Mb/s | % of rated, P4 | Result, P4 (BID) | Total, recording at P3, Mb/s | Result, P3 | P4, two calls at once, % of rated |
| ASH | Ashmead Street | 4 | 100 | 31.4 | 70 | 39.4 | 0.394 | PASS | 41.2 | PASS | 0.422 |
| BOO | Boone Avenue | 3 | 50 | 18.2 | 35 | 24.9 | 0.498 | PASS | 26.1 | PASS | 0.554 |
| CAN | Canal Road | 4 | 50 | 17.6 | 35 | 25.6 | 0.512 | PASS | 27.4 | PASS | 0.568 |
| DIV | Division Street | 6 | 50 | 24.1 | 35 | 34.7 | 0.694 | PASS | 37.7 | FAIL | 0.75 |
| EAS | Eastlack | 3 | 50 | 15.9 | 35 | 22.6 | 0.452 | PASS | 23.8 | PASS | 0.508 |
| FER | Ferris Junction | 5 | 100 | 36.8 | 70 | 46.1 | 0.461 | PASS | 48.5 | PASS | 0.489 |
| GRA | Grantley Road | 4 | 50 | 19.3 | 35 | 27.3 | 0.546 | PASS | 29.1 | PASS | 0.602 |
| HOL | Holme Street | 5 | 100 | 40.5 | 70 | 49.8 | 0.498 | PASS | 52.2 | PASS | 0.526 |
| IRW | Iron Works | 2 | 50 | 12.7 | 35 | 18.1 | 0.362 | PASS | 18.7 | PASS | 0.418 |
| KER | Kerlin Avenue | 4 | 50 | 22 | 35 | 30 | 0.6 | PASS | 31.8 | PASS | 0.656 |
| LIN | Linden Terminal | 8 | 100 | 54 | 70 | 67.2 | 0.672 | PASS | 71.4 | FAIL | 0.7 |
| MIL | Mill Creek Road | 3 | 50 | 16.4 | 35 | 23.1 | 0.462 | PASS | 24.3 | PASS | 0.518 |
| NOR | Norris Landing | 3 | 50 | 14.8 | 35 | 21.5 | 0.43 | PASS | 22.7 | PASS | 0.486 |
| ORC | Orchard Park | 4 | 50 | 20.5 | 35 | 28.5 | 0.57 | PASS | 30.3 | PASS | 0.626 |
| Total |   | 58 |   |   |   |   |   |   |   |   |   |
| P4 (1280 x 720, 10 frames/s) is the minimum that V-3 allows. P3 would overload Division Street and Linden Terminal. |   |   |   |   |   |   |   |   |   |   |   |
| N-1 is figured on one call. Column L (shaded where over 70%) shows a second call at the same time; it is for information, not a requirement. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Other checks**

| MTBF, window heater and spare-parts checks |   |   |
|---|---|---|
| S-2, E-3, S-3 |   |   |
| A. MTBF (S-2): all modules in series |   |   |
| Total failure rate, per 10^9 h | 12700 |   |
| MTBF at 25 C, h | 78740.2 |   |
| Result | PASS |   |
| B. Window heater off during a call (E-3), chamber test CT-1187, -20 C, 85% RH |   |   |
| Design call length, min | 15 | Attachment C, E-3 |
| First frost, earliest of three runs, min after switch-off | 24 | EDP-400 s.4 |
| Margin, min | 9 |   |
| Recovery to starting temperature after 15 min off, min | 19 | EDP-400 s.4 |
| Window temperature, heater on, C | 7 | Read from chart |
| Window temperature after 15 min off, C | -0.7 | Read from chart |
| Window temperature at first frost, C | -4 | Read from chart |
| Window temperature after 30 min off, C | -5.7 | Read from chart (dashed line) |
| Cooling curve: ratio over 15 min | 0.6494 | Exponential through the three points above |
| Final temperature with heater off, C | -14.9593 |   |
| Check: fitted temperature at 24 min, C | -3.9544 | Agrees with the -4 C frost line |
| Temperature needed at the start of a 15 min call to stay above frost, C | 1.918 |   |
| Warm-up rate after a call, C per min | 0.4053 | Straight line on the chart |
| Heater time needed between two 15 min calls, min | 6.46 | Estimate from the chart; confirm in N6 |
| C. Camera replacement parts (S-3) |   |   |
| Latest final delivery (34 weeks after notice to proceed) | 2027-05-31 |   |
| Parts needed until (7 years) | 2034-05-31 |   |
| CM-3 maker supply statement ends | 2031-12-31 |   |
| Gap, months | 28.9774 |   |
| Expected camera failures in the gap, 64 units | 2.845 |   |
| Stock that covers random failures with 95% confidence | 6 |   |
| Planning quantity, with allowance for damage | 10 |   |
| Cost of that stock at the 50-set price, with 5% freight and scrap | 1727.25 |   |
| Failures are predicted at 25 C and exclude vandalism. Planning quantity is a judgment for Operations to confirm. Other option modules carry no supply statement in the data supplied. |   |   |

**Sheet: Cost**

| Cost, price and margin |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| EP-07 section 4. Price break is the highest one at or below the order quantity: 64 units, so the 50-set price. |   |   |   |   |   |   |   |   |   |   |
|   |   | Order quantity | 64 | Price break | 50 |   |   |   |   |   |
| Item | Part no. | Description | Qty per unit | 25 sets, \$ | 50 sets, \$ | 100 sets, \$ | Price used, \$ | Extended per unit, \$ | Lead time, weeks |   |
| 1 | 100-4401 | PCB assembly, main board MB-4 (processor module, codec, Ethernet PHY) | 1 | 214 | 198.5 | 187 | 198.5 | 198.5 | 12 |   |
| 2 | 100-4412 | PCB assembly, 802.3at PD front end and 12 V converter | 1 | 61.4 | 56.8 | 53.1 | 56.8 | 56.8 | 10 |   |
| 3 | 100-4420 | PCB assembly, audio amplifier, class D | 1 | 27.9 | 25.6 | 23.8 | 25.6 | 25.6 | 8 |   |
| 4 | 100-4433 | PCB assembly, button and lamp board | 1 | 18.3 | 16.9 | 15.7 | 16.9 | 16.9 | 6 |   |
| 5 | 210-1107 | Faceplate, 316 stainless, laser cut and formed, LDTA opening | 1 | 96 | 84 | 77.5 | 84 | 84 | 5 |   |
| 6 | 210-1112 | Enclosure, 5052 aluminum, welded, powder coat | 1 | 78.5 | 71.2 | 66 | 71.2 | 71.2 | 6 |   |
| 7 | 210-1120 | Bracket set, internal | 1 | 14.2 | 12.6 | 11.4 | 12.6 | 12.6 | 4 |   |
| 8 | 220-0309 | Gasket, silicone, die cut | 1 | 6.1 | 5.35 | 4.9 | 5.35 | 5.35 | 4 |   |
| 9 | 220-0315 | Vent, pressure equalizing, M12 | 1 | 3.85 | 3.6 | 3.35 | 3.6 | 3.6 | 3 |   |
| 10 | 230-0041 | Pushbutton, piezo, stainless, red EMERGENCY | 1 | 38.6 | 36.4 | 34.75 | 36.4 | 36.4 | 8 |   |
| 11 | 230-0042 | Pushbutton, piezo, stainless, INFORMATION | 1 | 34.9 | 32.8 | 31.3 | 32.8 | 32.8 | 8 |   |
| 12 | 230-0058 | Label set, raised letter and Grade 2 braille | 1 | 11.75 | 9.9 | 8.8 | 9.9 | 9.9 | 3 |   |
| 13 | 240-0204 | Microphone, electret, with acoustic mesh | 2 | 4.35 | 4.1 | 3.85 | 4.1 | 8.2 | 6 |   |
| 14 | SP-1 | Loudspeaker, 3 in, 8 ohm, sealed back, standard (not fitted: SP-4 used) | 0 | 17.8 | 16.4 | 15.2 | 16.4 | 0 | 6 |   |
| 15 | 240-0230 | Speaker grille and hydrophobic membrane | 1 | 7.25 | 6.7 | 6.2 | 6.7 | 6.7 | 4 |   |
| 16 | 250-0117 | Surge protector, Ethernet with PoE, board mount | 1 | 22.4 | 20.95 | 19.6 | 20.95 | 20.95 | 5 |   |
| 17 | 250-0122 | RJ-45 coupler, sealed, panel | 1 | 9.8 | 9.15 | 8.6 | 9.15 | 9.15 | 3 |   |
| 18 | 260-0071 | Tamper switch, plunger | 1 | 3.1 | 2.9 | 2.7 | 2.9 | 2.9 | 2 |   |
| 19 | 260-0088 | Harness set, internal | 1 | 31.6 | 28.4 | 26.1 | 28.4 | 28.4 | 5 |   |
| 20 | 260-0090 | Harness, handset | 0 | 12.4 | 11.6 | 10.9 | 11.6 | 0 | 5 |   |
| 21 | 300-0012 | Hardware kit, tamper-resistant fasteners | 1 | 8.95 | 8.1 | 7.45 | 8.1 | 8.1 | 2 |   |
| 22 | 300-0027 | Conformal coating and potting, per unit | 1 | 5.6 | 5.1 | 4.8 | 5.1 | 5.1 | 2 |   |
| 23 | 310-0006 | Packaging and installation leaflet | 1 | 9.4 | 8.6 | 7.9 | 8.6 | 8.6 | 2 |   |
|   |   | Base unit material without loudspeaker |   |   |   |   |   | 651.75 |   |   |
| Options fitted |   |   |   |   |   |   |   |   |   |   |
|   | Part no. | Description | Qty per unit | 25 sets, \$ | 50 sets, \$ | 100 sets, \$ | Price used, \$ | Extended per unit, \$ | Lead time, weeks | Added assembly, h |
|   | CM-3 | Camera module, 1080p, infrared, with window | 1 | 176 | 164.5 | 155 | 164.5 | 164.5 | 16 | 0.5 |
|   | HT-2 | Window heater and thermostat | 1 | 29.8 | 27.4 | 25.5 | 27.4 | 27.4 | 7 | 0.3 |
|   | AL-1 | Hearing-loop driver and loop, faceplate mount | 1 | 58.7 | 54.2 | 50.6 | 54.2 | 54.2 | 9 | 0.3 |
|   | BL-2 | Beacon, blue LED, steady/flash | 1 | 66.5 | 61 | 57.3 | 61 | 61 | 8 | 0.2 |
|   | SP-4 | Loudspeaker, high efficiency, 4 in, 8 ohm, sealed back | 1 | 47.2 | 43.6 | 40.9 | 43.6 | 43.6 | 8 | 0 |
|   |   | Option material |   |   |   |   |   | 350.7 |   | 1.3 |
| Engineering work |   |   |   |   |   |   |   |   |   |   |
| Task |   | Description | Hours | Purchases and fees, \$ | Labor, \$ | Total, \$ |   |   |   |   |
| N1 |   | System engineering; requirements verification plan | 56 | 0 | 6272 | 6272 |   |   |   |   |
| N2 |   | Firmware: load management (heater, lamps and audio priority) | 110 | 0 | 12320 | 12320 |   |   |   |   |
| N3 |   | Firmware: camera profiles; LDTA SIP server and recorder integration | 150 | 0 | 16800 | 16800 |   |   |   |   |
| N4 |   | Faceplate and bracket changes to LDTA opening | 64 | 1850 | 7168 | 9018 |   |   |   |   |
| N5 |   | Prototype build (3 units) and integration test | 58 | 3900 | 6496 | 10396 |   |   |   |   |
| N6 |   | Environmental and EMC retest with options fitted | 36 | 16800 | 4032 | 20832 |   |   |   |   |
| N7 |   | First-article build, inspection and documents | 48 | 0 | 5376 | 5376 |   |   |   |   |
|   |   | Engineering subtotal | 522 | 22550 | 58464 | 81014 |   |   |   |   |
| Station equipment (quote KD-70418, July 8, 2026, valid 90 days) |   |   |   |   |   |   |   |   |   |   |
|   | Part no. | Description | Quantity | Price each, \$ | Extended, \$ | Lead time, weeks |   |   |   |   |
|   | MI-4 | Midspan injector, 4 port, 802.3at, 30 W on every port, 1U | 5 | 248 | 1240 | 4 |   |   |   |   |
|   | MI-8 | Midspan injector, 8 port, 802.3at, 30 W on every port, 1U | 0 | 412 | 0 | 4 |   |   |   |   |
|   | EBM-480 | External battery module for LDTA's UPS, adds 480 Wh usable, 2U | 3 | 365 | 1095 | 6 |   |   |   |   |
|   |   | Station equipment |   |   | 2335 |   |   |   |   |   |
| Order cost and price |   |   |   |   |   |   |   |   |   |   |
|   |   | Line | Per unit, \$ | Order, \$ |   |   |   |   |   |   |
|   |   | Material, with 5% scrap and freight | 1052.57 | 67364.6 |   |   |   |   |   |   |
|   |   | Assembly labor | 316.2 | 20236.8 |   |   |   |   |   |   |
|   |   | Final test and burn-in | 88.8 | 5683.2 |   |   |   |   |   |   |
|   |   | Units, subtotal | 1457.57 | 93284.6 |   |   |   |   |   |   |
|   |   | Station equipment, with 5% |   | 2451.75 |   |   |   |   |   |   |
|   |   | Warranty reserve, 2.5% of units and station equipment |   | 2393.41 |   |   |   |   |   |   |

… (16 more rows in the original file)

**Sheet: Schedule**

| Schedule and material at risk |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Weeks after notice to proceed (NTP). A date is NTP + weeks x 7 days. Tasks with no link run at the same time. |   |   |   |   |   |   |   |   |
| Task | Description | Duration, weeks | Start, week | Finish, week | Start date | Finish date |   |   |
| N1 | System engineering; requirements verification plan | 2 | 0 | 2 | 2026-10-05 | 2026-10-19 |   |   |
| N2 | Firmware: load management (heater, lamps and audio priority) | 6 | 2 | 8 | 2026-10-19 | 2026-11-30 |   |   |
| N3 | Firmware: camera profiles; LDTA SIP server and recorder integration | 7 | 2 | 9 | 2026-10-19 | 2026-12-07 |   |   |
| N4 | Faceplate and bracket changes to LDTA opening | 5 | 2 | 7 | 2026-10-19 | 2026-11-23 |   |   |
| N5 | Prototype build (3 units) and integration test | 2 | 9 | 11 | 2026-12-07 | 2026-12-21 |   |   |
| N6 | Environmental and EMC retest with options fitted | 4 | 11 | 15 | 2026-12-21 | 2027-01-18 |   |   |
| N7 | First-article build, inspection and documents | 2 | 15 | 17 | 2027-01-18 | 2027-02-01 |   |   |
| Review | LDTA review of first article (3 weeks) | 3 | 17 | 20 | 2027-02-01 | 2027-02-22 |   |   |
| Production | 64 units at 6 per week | 11 | 20 | 31 | 2027-02-22 | 2027-05-10 |   |   |
| Against the contract dates |   |   |   |   |   |   |   |   |
| No. | Requirement | Limit, week | Plan, week | Float, weeks | Limit date | Plan date | Result |   |
| D-1 | First article with test report | 18 | 17 | 1 | 2027-02-08 | 2027-02-01 | PASS |   |
| D-2 | 20 units delivered | 26 | 24 | 2 | 2027-04-05 | 2027-03-22 | PASS |   |
| D-3 | All 64 units delivered | 34 | 31 | 3 | 2027-05-31 | 2027-05-10 | PASS |   |
|   | Units complete at the D-2 plan date |   | 24 |   |   |   |   |   |
|   | Latest production start that still meets D-2 and D-3, week |   | 22 |   |   |   |   |   |
|   | If N2 and N3 cannot run together: first article, week |   | 23 |   |   |   |   |   |
|   | If nothing is ordered until LDTA accepts: all units delivered, week |   | 47 |   |   |   |   |   |
| Material for 64 units, by order date needed for production start |   |   |   |   |   |   |   |   |
| Part no. | Description | Value with 5%, \$ | Lead time, weeks | Order by, week (plan start) | Order by (plan start) | Last order date (latest start) | Cumulative committed, \$ | At risk before acceptance? |
|   | Production start, week |   |   | 20 | 2027-02-22 | 2027-03-08 |   |   |
| CM-3 | Camera module, 1080p, infrared, with window | 11054.4 | 16 | 4 | 2026-11-02 | 2026-11-16 | 11054.4 | Yes |
| 100-4401 | PCB assembly, main board MB-4 (processor module, codec, Ethernet PHY) | 13339.2 | 12 | 8 | 2026-11-30 | 2026-12-14 | 24393.6 | Yes |
| 100-4412 | PCB assembly, 802.3at PD front end and 12 V converter | 3816.96 | 10 | 10 | 2026-12-14 | 2026-12-28 | 28210.6 | Yes |
| AL-1 | Hearing-loop driver and loop, faceplate mount | 3642.24 | 9 | 11 | 2026-12-21 | 2027-01-04 | 31852.8 | Yes |
| 100-4420 | PCB assembly, audio amplifier, class D | 1720.32 | 8 | 12 | 2026-12-28 | 2027-01-11 | 33573.1 | Yes |
| 230-0041 | Pushbutton, piezo, stainless, red EMERGENCY | 2446.08 | 8 | 12 | 2026-12-28 | 2027-01-11 | 36019.2 | Yes |
| 230-0042 | Pushbutton, piezo, stainless, INFORMATION | 2204.16 | 8 | 12 | 2026-12-28 | 2027-01-11 | 38223.4 | Yes |
| BL-2 | Beacon, blue LED, steady/flash | 4099.2 | 8 | 12 | 2026-12-28 | 2027-01-11 | 42322.6 | Yes |
| SP-4 | Loudspeaker, high efficiency, 4 in, 8 ohm, sealed back | 2929.92 | 8 | 12 | 2026-12-28 | 2027-01-11 | 45252.5 | Yes |
| HT-2 | Window heater and thermostat | 1841.28 | 7 | 13 | 2027-01-04 | 2027-01-18 | 47093.8 | Yes |
| 100-4433 | PCB assembly, button and lamp board | 1135.68 | 6 | 14 | 2027-01-11 | 2027-01-25 | 48229.4 | Yes |
| 210-1112 | Enclosure, 5052 aluminum, welded, powder coat | 4784.64 | 6 | 14 | 2027-01-11 | 2027-01-25 | 53014.1 | Yes |
| 240-0204 | Microphone, electret, with acoustic mesh | 551.04 | 6 | 14 | 2027-01-11 | 2027-01-25 | 53565.1 | Yes |
| 210-1107 | Faceplate, 316 stainless, laser cut and formed, LDTA opening | 5644.8 | 5 | 15 | 2027-01-18 | 2027-02-01 | 59209.9 | Yes |
| 250-0117 | Surge protector, Ethernet with PoE, board mount | 1407.84 | 5 | 15 | 2027-01-18 | 2027-02-01 | 60617.8 | Yes |
| 260-0088 | Harness set, internal | 1908.48 | 5 | 15 | 2027-01-18 | 2027-02-01 | 62526.2 | Yes |
| 210-1120 | Bracket set, internal | 846.72 | 4 | 16 | 2027-01-25 | 2027-02-08 | 63373 | Yes |
| 220-0309 | Gasket, silicone, die cut | 359.52 | 4 | 16 | 2027-01-25 | 2027-02-08 | 63732.5 | Yes |
| 240-0230 | Speaker grille and hydrophobic membrane | 450.24 | 4 | 16 | 2027-01-25 | 2027-02-08 | 64182.7 | Yes |
| 220-0315 | Vent, pressure equalizing, M12 | 241.92 | 3 | 17 | 2027-02-01 | 2027-02-15 | 64424.6 | Yes |
| 230-0058 | Label set, raised letter and Grade 2 braille | 665.28 | 3 | 17 | 2027-02-01 | 2027-02-15 | 65089.9 | Yes |
| 250-0122 | RJ-45 coupler, sealed, panel | 614.88 | 3 | 17 | 2027-02-01 | 2027-02-15 | 65704.8 | Yes |
| 260-0071 | Tamper switch, plunger | 194.88 | 2 | 18 | 2027-02-08 | 2027-02-22 | 65899.7 | Yes |
| 300-0012 | Hardware kit, tamper-resistant fasteners | 544.32 | 2 | 18 | 2027-02-08 | 2027-02-22 | 66444 | Yes |
| 300-0027 | Conformal coating and potting, per unit | 342.72 | 2 | 18 | 2027-02-08 | 2027-02-22 | 66786.7 | Yes |
| 310-0006 | Packaging and installation leaflet | 577.92 | 2 | 18 | 2027-02-08 | 2027-02-22 | 67364.6 | Yes |
|   | Material at risk before LDTA accepts the first article | 67364.6 |   |   |   |   |   |   |
|   | of which committed before the prototype integration test ends (N5) | 31852.8 |   |   |   |   |   |   |
|   | of which committed before the laboratory retest ends (N6) | 62526.2 |   |   |   |   |   |   |
|   | Distributor quote KD-70418 (injectors, battery modules) expires | 2026-10-06 |   |   |   |   |   |   |
| Station equipment (\$2,452 with 5%) can follow first-article acceptance on lead time, but the quote ends one day after NTP. Ask for an extension or order at NTP. |   |   |   |   |   |   |   |   |
| The faceplate drawing is released at the end of N4 (week 7), ahead of its order date. |   |   |   |   |   |   |   |   |
| Orders for the two-week items could wait for acceptance if production starts at the latest date. That changes the sum at risk very little. |   |   |   |   |   |   |   |   |

## LDTA\_26-018\_Feasibility\_Assessment.docx

[Open the file](output/LDTA_26-018_Feasibility_Assessment.docx) · Word document, 218 KB

| **To**       | Bid Review Board: Patrick Stevens (Engineering), Maria Lee (Finance), Jack Ortiz (Operations), Charlotte Davis (Account Manager) |
|--------------|----------------------------------------------------------------------------------------------------------------------------------|
| **From**     | Tuan Schmidt, Electronics Engineering                                                                                            |
| **Date**     | July 22, 2026, for the Board decision on Friday, July 24, 2026                                                                   |
| **Attached** | LDTA_26-018_Calculations.xlsx (station and location results, cost, schedule)                                                     |

#### 1. Conclusion

**Feasible with conditions.** A fully optioned HP-400 can serve all 14 stations within the price limit and the delivery dates, if the window heater is held off during calls. Engineering recommends that the Board bid. The conditions are that LDTA accepts the heater change and corrects five cable runs, and that the company approves the decisions listed below.

- **Deciding issue: power.** With every option running, a winter call draws **31.0 W**. The PoE limit at the unit is 25.5 W, so the source could drop the port and restart the unit. With the heater off during the call it draws **21.4 W**, inside our 22.95 W design limit. The window stays clear for at least 24 minutes; LDTA's design call is 15. This needs new firmware and LDTA's agreement under E-3.

- **Station additions:** five 4-port injectors (Canal Road, Division Street, Ferris Junction, Grantley Road, Iron Works) and three battery modules (Holme Street, Linden Terminal, Norris Landing).

- **Locations:** 53 of 58 can be served as surveyed. Five cannot: **HP-CAN-02, HP-CAN-03, HP-FER-02, HP-IRW-02 and HP-LIN-07**. LDTA must correct these cable runs, as C.11 provides.

- **Price:** cost is \$187,245. The lowest price at 30 percent margin is **\$267,493**; at the \$278,000 limit the margin is 32.6 percent.

- **Schedule:** first article in week 17 (limit 18), 24 units by week 24 (20 due by 26), all 64 in week 31 (limit 34). These dates require **\$67,365 of material ordered before LDTA accepts the first article**.

**Decisions needed from the Board**

| **Decision**                                                                                 | **Owner**          | **Needed by**                                   |
|----------------------------------------------------------------------------------------------|--------------------|-------------------------------------------------|
| Bid or no bid, at a price from \$270,000 to \$278,000 (section 6)                            | Board              | July 24                                         |
| Approve \$67,365 of material at risk before acceptance (EP-07 section 6)                     | Ms. Lee            | Before the bid is signed; due at LDTA August 14 |
| Assign firmware staff so that tasks N2 and N3 run at the same time                           | Mr. Stevens        | July 24                                         |
| Commit to cover camera parts after 2031 (S-3), by a last-time buy or a qualified replacement | Mr. Ortiz, Ms. Lee | Before the bid is signed                        |
| Extend distributor quote KD-70418, which ends October 6, one day after notice to proceed     | Mr. Ortiz          | August 14                                       |

#### 2. Configuration to bid

One build for all 58 locations and the 6 spares, so any spare fits any location:

- HP-400 base unit with CM-3 camera, HT-2 window heater, AL-1 hearing loop, BL-2 beacon and the **SP-4** loudspeaker in place of SP-1. The faceplate is cut to the LDTA opening.

- New load-management firmware: heater off from the start to the end of every call, then on again under its thermostat. Firmware 4.2 does not do this.

- Volume limited to setting 7 (93 dBA at 1 m). Setting 8 would draw 24.7 W, over the 90 percent rule.

- Camera at profile P1 (1920 x 1080, 15 frames/s) in a call and P4 (1280 x 720, 10 frames/s) when recording.

#### 3. Status against each requirement

**Table 1. Attachment C requirements**

| **No.**       | **Status**                     | **Basis**                                                                                                                                                           |
|---------------|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P-1           | Met with firmware              | 21.4 W in a call, 20.9 W in standby; limit 25.5 W, design limit 22.95 W. Needs an 802.3at source everywhere.                                                        |
| P-2           | Met                            | All switches within PoE budget once the injectors are added. Tightest: Ferris Junction, 366.4 of 370 W.                                                             |
| P-3           | Met                            | Injectors at five stations. Enough free ports and rack space at each.                                                                                               |
| P-4           | Met                            | Lowest runtime 116 min (Division Street) with three battery modules added. No station needs more than one.                                                          |
| E-1           | Met, to be proven              | All modules are rated beyond −20 to +45 °C singly. Combined test in N6.                                                                                             |
| E-2           | Met                            | IP66 and IK10, TR-2209 and TR-2514.                                                                                                                                 |
| E-3           | **Exception**                  | Heater is off during a call. Window clear for at least 24 min at −20 °C (CT-1187). See 4.2.                                                                         |
| A-1           | Met                            | 10 dB or more above ambient at all 58 locations with SP-4 at setting 7 or lower.                                                                                    |
| A-2           | Met                            | Maximum 93 dBA at setting 7. Volume is set by network.                                                                                                              |
| A-3, A-4      | Met                            | STI 0.76 with SP-4; loop 440 mA/m at 0.4 m.                                                                                                                         |
| V-1, V-2, V-3 | Met                            | CM-3 runs at all times; profiles P1 and P4 equal the stated minimums.                                                                                               |
| N-1           | Met                            | Highest link load 69.4 percent (Division Street), only with P4 recording.                                                                                           |
| N-2           | Met, to be proven              | SIP, 802.1X, HTTPS and SNMPv3 in firmware 4.2. Integration with LDTA's server and recorder is task N3.                                                              |
| B-1           | Met                            | BL-2 steady in standby, flashing in a call; never switched off to save power.                                                                                       |
| M-1           | Met with new faceplate         | Standard plate (9.8 x 13.6 in) is smaller than the 10.5 x 15.0 in opening; N4 changes it. Depth 3.6 in of 4.0 in.                                                   |
| M-2           | Met                            | EMERGENCY and INFORMATION buttons; raised letters and Grade 2 braille.                                                                                              |
| S-1           | Met, to be proven              | UL 62368-1 listing covers the options; confirm that the new faceplate does not affect it. FCC Class A was shown for each option singly; N6 retests with all fitted. |
| S-2           | Met                            | 78,740 h at 25 °C against 75,000 h (12,700 failures per 10⁹ h).                                                                                                     |
| S-3           | **Met only with a commitment** | Parts are due until May 2034; the CM-3 maker's supply statement ends December 2031.                                                                                 |
| D-1, D-2, D-3 | Met                            | Weeks 17, 24 and 31. Float of 1, 2 and 3 weeks. Material must be ordered at risk.                                                                                   |
| C.10          | Met                            | Lowest allowable price \$267,493.                                                                                                                                   |
| C.11          | **LDTA action**                | Five runs to correct; seven long runs to test (section 5).                                                                                                          |

#### 4. Engineering calculations

##### 4.1 Power at the unit

Loads are the EDP-400 maximum readings at the 12 V bus, divided by converter efficiency. Both worst cases are a winter night, with the infrared lamps on (Figure 1).

The heater is the only load that can be shed. Turning the volume down to setting 4 still leaves 28.1 W, and the infrared, beacon and loop are required during a call. A Type 1 (802.3af) source, limited to 12.95 W, cannot carry the unit in any winter case. Canal Road, Grantley Road and Iron Works have Type 1 switches, so every unit there needs an injector.

**Figure 1. Unit input power against the 802.3at limit**

(picture)

##### 4.2 Window heater off during a call

In chamber test CT-1187 (−20 °C, 85% relative humidity) the window was at about −0.7 °C after 15 minutes without heat. The first frost appeared at 24, 26 and 27 minutes. That leaves 9 minutes of margin on the design call. Three limits should be stated to LDTA:

- A call longer than about 24 minutes at −20 °C may frost the window. Audio, beacon and loop continue.

- After a 15-minute call the window needs 19 minutes to recover fully. From the test curve, about 7 minutes of heating is enough before a second 15-minute call. This is an estimate, to be confirmed in N6.

- The test covered frost at −20 °C only. N6 should add a condensation check near 0 °C.

##### 4.3 Audio

The loudest locations are at 82 dBA (HP-DIV-03, HP-DIV-05, HP-HOL-05, HP-LIN-06) and need 92 dBA. SP-1 reaches only 91 dBA at full volume. SP-4 gives 93 dBA at setting 7. SP-1 at setting 7 would fall short at 17 locations; fitting it at the other 41 would save only about \$1,200 and would split the spares.

##### 4.4 Stations

**Table 2. Equipment to add and results with all help points fitted**

| **Station**     | **Help points** | **Switch PoE reserved / budget, W** | **Equipment to add**               | **UPS, no module, min** | **UPS as bid, min** | **WAN load, %** |
|-----------------|-----------------|-------------------------------------|------------------------------------|-------------------------|---------------------|-----------------|
| Ashmead Street  | 4               | 334.2 / 370                         | None                               | 144                     | 144                 | 39.4            |
| Boone Avenue    | 3               | 288.6 / 370                         | None                               | 151                     | 151                 | 49.8            |
| Canal Road      | 4               | 89.6 / 195                          | **1 injector MI-4 (all 4 units)**  | 147                     | 147                 | 51.2            |
| Division Street | 6               | 351.0 / 370                         | **1 injector MI-4 (3 of 6 units)** | 116                     | 116                 | 69.4            |
| Eastlack        | 3               | 273.2 / 370                         | None                               | 153                     | 153                 | 45.2            |
| Ferris Junction | 5               | 366.4 / 370                         | **1 injector MI-4 (1 of 5 units)** | 151                     | 151                 | 46.1            |
| Grantley Road   | 4               | 105.0 / 195                         | **1 injector MI-4 (all 4 units)**  | 197                     | 197                 | 54.6            |
| Holme Street    | 5               | 357.2 / 370                         | **1 battery module**               | **80**                  | 136                 | 49.8            |
| Iron Works      | 2               | 77.0 / 195                          | **1 injector MI-4 (all 2 units)**  | 171                     | 171                 | 36.2            |
| Kerlin Avenue   | 4               | 349.4 / 370                         | None                               | 134                     | 134                 | 60.0            |
| Linden Terminal | 8               | 664.0 / 740                         | **1 battery module**               | **82**                  | 117                 | 67.2            |
| Mill Creek Road | 3               | 281.0 / 370                         | None                               | 168                     | 168                 | 46.2            |
| Norris Landing  | 3               | 265.6 / 370                         | **1 battery module**               | **76**                  | 159                 | 43.0            |
| Orchard Park    | 4               | 341.8 / 370                         | None                               | 164                     | 164                 | 57.0            |
| **Total**       | **58**          |                                     | **5 injectors, 3 battery modules** |                         |                     |                 |

Limits: 90 minutes and 70 percent. “UPS, no module” is the runtime with the help points added but no battery module. Cable loss, switch efficiency (88%) and injector efficiency (85%) are included.

- **Injectors.** The 4-port MI-4 is enough at every station. At Division Street three units stay on the switch; at Ferris Junction four do. LDTA must turn PoE off on the switch ports that feed an injector.

- **Norris Landing.** The 2019 batteries hold 440 Wh and the station needs 519 Wh for 90 minutes. One module adds 480 Wh, so the old batteries supply only about 39 Wh.

- **WAN.** Recording at P3 (15 frames/s) would overload Division Street (75%) and Linden Terminal (71%). Even at P4, two calls at once at Division Street would take the link to 75%. N-1 is figured on one call, so this is not a failure, but LDTA should know.

#### 5. Cable runs and locations

**Table 3. Locations that cannot be served as surveyed**

| **Location** | **Position**                          | **Surveyed run**        | **What LDTA must do before installation**                                                 |
|--------------|---------------------------------------|-------------------------|-------------------------------------------------------------------------------------------|
| HP-CAN-02    | Canal Road, platform, west end        | Cat 5e, 356 ft          | Re-route to 328 ft or less (28 ft over).                                                  |
| HP-CAN-03    | Canal Road, parking lot, row C        | Cat 3, 310 ft           | Replace with outdoor, direct-burial Cat 5e or Cat 6, 328 ft or less.                      |
| HP-FER-02    | Ferris Junction, platform 1, west end | Cat 5e, 341 ft, spliced | Pull a new run without a splice, 328 ft or less (13 ft over; splice box at about 190 ft). |
| HP-IRW-02    | Iron Works, parking lot, row A        | Cat 3, 265 ft           | Replace with outdoor, direct-burial Cat 5e or Cat 6.                                      |
| HP-LIN-07    | Linden Terminal, bus bay 4            | Cat 5e, 402 ft          | Re-route away from the old baggage room, 328 ft or less (74 ft over).                     |

The 328 ft (100 m) limit is the Ethernet data limit and includes patch cords. Cat 3 supports neither 100 Mb/s Ethernet nor Type 2 power. If no route within 328 ft exists, LDTA would have to move the help point or propose another arrangement; P-1 allows only a single PoE run.

**Seven more runs are under 328 ft but over 295 ft**, the usual limit for fixed cable: HP-EAS-03 (298), HP-KER-03 (302), HP-GRA-04 (307), HP-LIN-04 (312), HP-FER-04 (316), HP-NOR-03 (318) and HP-LIN-06 (322). They are counted as served, but the cords must fit in what is left: 6 ft at HP-LIN-06. LDTA should test these channels end to end. HP-ASH-03 also needs the pedestal base that LDTA already plans to replace.

#### 6. Cost, price and margin

**Table 4. Order cost, 64 units**

| **Line**          | **Basis**                                                            | **Order, \$** |
|-------------------|----------------------------------------------------------------------|---------------|
| Material          | \$1,002.45 per unit at the 50-set price, plus 5%                     | 67,365        |
| Labor             | 5.1 h assembly at \$62 and 1.2 h test at \$74 per unit: \$405.00     | 25,920        |
| Station equipment | 5 MI-4 at \$248 and 3 EBM-480 at \$365, plus 5%                      | 2,452         |
| Warranty reserve  | 2.5% of units and station equipment                                  | 2,393         |
| Engineering       | 522 h at \$112 and \$22,550 purchases and fees, plus 10% contingency | 89,115        |
| **Total cost**    |                                                                      | **187,245**   |

Lowest price at 30 percent margin: **\$267,493**. Margin at the \$278,000 limit: **32.6 percent**. That leaves room for \$7,355 of cost growth before the order falls below the company minimum. I recommend a price of at least \$270,000, which also covers about \$1,700 for a reserve of 10 cameras (S-3). Two overruns would break the 30 percent rule even at the full limit:

- A full repeat of the laboratory retest (N6, \$20,832), after the contingency is spent: margin 28.1 percent.

- Engineering cost 20 percent over the estimate: margin 29.7 percent.

#### 7. Schedule and material at risk

**Figure 2. Plan against contract dates**

(picture)

The path runs through N1, N3, N5, N6 and N7 and has one week of float to D-1 (February 8, 2027). Acceptance is planned for February 22, 2027, and the last shipment for May 10. Production can start up to two weeks later and still meet D-2 and D-3.

If ordering waited for acceptance, the 16-week camera lead time would push final delivery to week 47. So all \$67,365 of unit material is ordered before acceptance:

| **Committed by**            | **Event**                   | **Cumulative at risk, \$** |
|-----------------------------|-----------------------------|----------------------------|
| November 2, 2026 (week 4)   | Cameras, 16-week lead       | 11,054                     |
| November 30, 2026 (week 8)  | Main boards, 12-week lead   | 24,394                     |
| December 21, 2026 (week 11) | Integration test ends (N5)  | 31,853                     |
| January 18, 2027 (week 15)  | Laboratory retest ends (N6) | 62,526                     |
| February 8, 2027 (week 18)  | Last items, 2-week lead     | 67,365                     |

Station equipment (\$2,452) can wait for acceptance if the quote is extended. If it is ordered at notice to proceed instead, the sum at risk is \$69,816.

#### 8. Exceptions, conditions and open risks

##### 8.1 For the technical response

**Table 5. Exceptions and statements to LDTA**

| **No.**       | **Type**               | **Proposed content**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|---------------|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| E-3           | Exception              | “The window heater operates in standby and is switched off automatically during a call, so that total power stays within P-1. In chamber test at −20 °C and 85% relative humidity, no frost appeared in the first 24 minutes after the heater was switched off. The window therefore stays clear for the 15-minute design call, starting from normal standby. Heating resumes when the call ends, and full recovery after a 15-minute call takes about 19 minutes. In longer or closely repeated calls the window may frost; audio, beacon and hearing loop are not affected.” |
| C.11          | LDTA action            | The five runs in Table 3, with the work needed at each, and channel tests on the seven runs over 295 ft.                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| P-2, P-3, P-4 | Statement              | Injectors at five stations and battery modules at three, as in Table 2. All are in the price. LDTA sets PoE off on the ports that feed injectors.                                                                                                                                                                                                                                                                                                                                                                                                                              |
| S-3           | Statement, if approved | “The camera maker supports this camera to December 2031. We will hold stock from a last-time buy, or supply a qualified replacement, until seven years after final delivery.” If the Board does not approve this, S-3 becomes an exception.                                                                                                                                                                                                                                                                                                                                    |
| V-3, N-1      | Statement              | Recording at 1280 x 720, 10 frames/s. A higher rate would exceed N-1 at Division Street and Linden Terminal.                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| S-1           | Statement              | FCC Part 15 Class A is shown for each option singly. The result for the complete unit will be in the first-article report.                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

Ms. Davis should put the E-3 question to Ms. Rahman at LDTA before August 14. If LDTA insists on heat during calls, this configuration does not comply: no 802.3at source can supply it, and the current modules offer no workable alternative.

##### 8.2 Open risks

| **Risk**                                                                                     | **Effect**                                                                                                                | **Action**                                                       |
|----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| All options have never run together (EMC, and heat at +45 °C, where CM-3 is rated to +55 °C) | A failed N6 that takes another 4 weeks puts D-1, D-2 and D-3 all past their limits, after \$62,526 of material is ordered | Do an EMC pre-scan and a +45 °C run on the first prototype in N5 |
| N2 and N3 done one after the other                                                           | First article in week 23; D-1 is missed by 5 weeks                                                                        | Two firmware engineers, October 19 to December 7                 |
| N6 runs from December 21 to January 18                                                       | Laboratory holiday closure could use the one week of float                                                                | Book the laboratory at notice to proceed                         |
| Audio data is for a wall panel; 17 locations are pedestals                                   | Level may be lower. Reserve at setting 7 is 4 dB or more                                                                  | Measure on a pedestal in N5                                      |
| UPS batteries continue to age                                                                | Division Street is the tightest without a module: it can lose 23% more energy before failing P-4                          | State the April 2026 test as the basis in the bid                |
| Camera supply ends before the parts period                                                   | About 3 random failures expected in the 29-month gap; 10 cameras allows for damage                                        | Last-time buy before December 2031                               |

##### 8.3 Assumptions

Injectors supply 53 V, as the switches do. Corrected cable runs are figured at 328 ft or their surveyed length, whichever is less. Window temperatures are read from the EDP-400 chart. Only CM-3 and the main-board processor have maker's supply statements in the data supplied; Operations should check the other modules against S-3.
