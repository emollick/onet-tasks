# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Telecom\_DR\_Plan\_Rev2\_2023.docx

[Open the file](inputs/01_Telecom_DR_Plan_Rev2_2023.docx) · Word document, 113 KB

#### Telecommunications Disaster Recovery Plan

Revision 2, 12 June 2023. Owner: Telecommunications Engineering. Copies: Operations Center, Quincy AOC, shared drive T:\Telecom\DR.

| **Rev** | **Date** | **Change**                                                                            | **By** |
|---------|----------|---------------------------------------------------------------------------------------|--------|
| 0       | 05/2019  | First issue after Hurricane Michael                                                   | NF     |
| 1       | 04/2021  | Quincy AOC added. Red Hills internet circuit added                                    | ZW     |
| 2       | 06/2023  | Portable link, VSAT trailer and towable generator added. Call answering service added | ZW     |

#### 1. Purpose and scope

This plan sets out how OREC restores voice, radio and data services after a disaster. It covers the microwave network, the dispatch radio system, SCADA communications, the telephone system and carrier circuits. Desktop computers, billing and the website are covered by the Information Technology plan.

#### 2. Assumptions

- HQ may be lost in part or in full.

- The microwave ring protects every tower site against any one failure.

- The Quincy AOC has two diverse fiber circuits from separate carriers. Both remain in service if HQ is lost.

- Generator sites run for the rated time in Table 3.

- Telecommunications staff are available within two hours.

#### 3. Network summary

Nine towers and HQ carry the dispatch repeaters and SCADA radio. Eight of the ten form a microwave ring. Greensboro and Wacissa are spurs. Quincy connects to HQ on a leased private line.

(picture)

Figure 1. Microwave network and Quincy connection.

#### 4. Alternate Operations Center

The AOC is on the second floor of the Quincy warehouse. It has four console positions, a standby SCADA master, a standby telephone server and 14 desks. If HQ is lost, the duty engineer opens the AOC and moves the Operations Center functions there.

##### 4.1 Activation steps

Start when HQ is reported lost. Steps are done in order.

| **Step** | **Action**                                                       | **Who**                  | **Minutes** |
|----------|------------------------------------------------------------------|--------------------------|-------------|
| 1        | Declare HQ lost. Notify the Vice President and call the team in  | Duty engineer            | 15          |
| 2        | Start domain, name and license servers at Quincy                 | Network engineer         | 10          |
| 3        | Change the Quincy router so tower traffic no longer points at HQ | Network engineer         | 10          |
| 4        | Promote the Quincy SCADA master. Check polling                   | Control systems engineer | 20          |
| 5        | Register the Quincy consoles to the repeaters                    | Radio technician         | 20          |
|          | Total                                                            |                          | 75          |

Table 1. AOC activation.

##### 4.2 Connection to the towers

If the private line to HQ is down, set up the portable 5.8 GHz link between Quincy and Greensboro. This is the closest tower at 14.8 km. Raise the 18 m trailer mast in the Quincy yard, and mount the far-end dish at 48 m at Greensboro. Desktop profile with ground data from the national elevation model shows the path clear with more than 60 percent of the first Fresnel zone. Set the radio to 64QAM. Allow two hours.

#### 5. Restoration targets

| **Service**             | **Target** | **How**                                               |
|-------------------------|------------|-------------------------------------------------------|
| Dispatch radio          | 1 h        | Quincy consoles over the network                      |
| SCADA                   | 2 h        | Standby master at Quincy                              |
| Public-safety line      | 30 min     | Telephone system at Quincy over the Red Hills circuit |
| Member outage reporting | 1 h        | Call answering service, section 7                     |
| Outage management       | 4 h        | Hosted, reached over the Red Hills circuit            |
| Office telephones       | 8 h        | Standby telephone server at Quincy                    |
| E-mail and internet     | 24 h       | Red Hills circuit                                     |
| Meter reading           | 48 h       | Hosted, reached over the Red Hills circuit            |

Table 2. Targets.

#### 6. Power and fuel

Runtimes are tank size divided by the maker's half-load burn rate.

| **Site**      | **Tank (gal)** | **Rated runtime** |
|---------------|----------------|-------------------|
| Bloxham       | 200 diesel     | 222 h             |
| Hosford       | 50 diesel      | 42 h              |
| Greensboro    | Battery        | 9 h               |
| Sumatra       | 250 propane    | 132 h             |
| Carrabelle    | 1,000 propane  | 417 h             |
| Sopchoppy     | 120 diesel     | 100 h             |
| Crawfordville | 250 diesel     | 86 h              |
| Woodville     | 100 diesel     | 77 h              |
| Wacissa       | 500 propane    | 294 h             |
| Quincy        | 1,000 diesel   | 145 h             |

Table 3. Rated runtime.

After the storm, refuel in order of the number of RTUs on each tower: Crawfordville, Woodville, Carrabelle, Greensboro, Hosford, Sopchoppy, Bloxham, Wacissa, Sumatra. The towable generator stays at HQ and goes to the first site that reports a failure.

#### 7. Telephone service

- Once HQ is lost, the Member Services Manager calls the answering service and activates storm call answering for the member outage line.

- The telecommunications duty engineer asks Gulf Plains to forward 850-555-0142 to the service.

- The public-safety line, 850-555-0150, is answered at Quincy.

- If a carrier circuit fails, call the carrier's repair desk and ask for priority.

#### 8. Satellite trailer

The VSAT trailer is kept at HQ. After the storm, take it to the Crawfordville district office so that the lobby can serve members. The vendor states that it supports 24 simultaneous calls. Setup takes 90 minutes.

#### 9. Contacts

| **Function**                       | **Number**   |
|------------------------------------|--------------|
| HQ network control desk (24 h)     | 850-555-0110 |
| Gulf Plains business repair        | 850-555-0160 |
| Red Hills Fiber NOC                | 850-555-0166 |
| Storm answering service activation | 800-555-0177 |
| Propane dealer, Coastal Plains Gas | 850-555-0181 |

#### 10. Testing and upkeep

Exercise the AOC once a year before 1 November. Review this plan each spring.

## 02\_Board\_Policy\_ES-12.pdf

[Open the file](inputs/02_Board_Policy_ES-12.pdf) · PDF, 4 KB

```
OREC Board Policy ES-12, adopted 9 December 2025
Page 1
Ochlockonee River Electric Cooperative, Inc.
Board Policy ES-12: Recovery Objectives for Communications
Adopted 9 December 2025, Resolution 2025-41. Replaces ES-12 of May 2019. Review due December 2027.
1. Intent
After the loss of any major facility the Cooperative will keep the public and its crews safe first, restore members
second, and resume office work third. This policy says how fast each communications service must be back, and at
what level.
2. Objectives
No.
Service
Tier
Back within
Minimum level
O-1
Dispatch voice radio
1
1 hour
Dispatchers can talk through at least 8 of the 10
repeater sites from the operations room in use
O-2
SCADA
1
2 hours
At least 90 percent of remote terminal units
answering the master
O-3
Public-safety line, 850-555-0150.
Used by the six county 911 centers
and emergency offices
1
30 minutes
A live dispatcher answers
O-4
Member outage reporting,
850-555-0142 and 800-555-0142
2
1 hour
No more than 2 percent of calls meet a busy signal in
the busiest hour of a storm like Helene
O-5
Outage management system for
dispatch
2
4 hours
Live at all four console positions
O-6
Telephone calls between offices
2
8 hours
All three district offices and the operations room in
use
O-7
E-mail and web for operations staff
3
24 hours
Normal use for 40 staff
O-8
Meter reading head-end
3
48 hours
One full read of all collectors in every 24 hours
3. How time is counted
3.1 Time runs from the moment the service stops for its users to the moment it is back at the minimum level. A
service moved without a break beyond the time allowed meets the objective.
3.2 An objective is met only if the minimum level is then held until headquarters is back in use, or for ten days,
whichever comes first.
4. Priority
Where services compete for equipment, capacity, fuel or money, a Tier 1 objective comes before any Tier 2 or Tier 3
objective. Number of members inconvenienced is considered only within a tier.
5. Objectives that cannot be met
Management will tell the Operations Committee before 1 June each year which objectives it cannot meet, the time it
will commit to instead, and what will be done in the meantime. A target in a plan that has not been shown to be
achievable is to be reported as not met.
6. Workforce safety
No objective in this policy justifies travel, climbing or outdoor work outside the limits set by Safety and Emergency
Preparedness.
Approved by the Board of Trustees. Policy owner: Vice President, Engineering and Operations.
```

## 03\_Telecom\_Site\_Register.xlsx

[Open the file](inputs/03_Telecom_Site_Register.xlsx) · Excel workbook, 20 KB

**Sheet: Sites**

| OREC telecommunications sites |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Code | Name | Location | County | Lat | Lon | Ground (m) | Tower (m) | Dispatch repeater | Remarks |
| HQ | Headquarters | 2875 Hartsfield Crossing, Tallahassee 32303 | Leon | 30.4631 | -84.361 | 55 | 61 | Yes | Building A: Operations Center, server room, telephone system. Building B (Equipment Annex): microwave shelter plus leased rack space. Both buildings on one utility service and one 350 kW generator. |
| AOC | Quincy Alternate Operations Center | 1290 Cooper Farm Rd, Quincy 32351 | Gadsden | 30.58 | -84.59 | 78 | 24 | No (control stations only) | Second-floor operations room, 4 console positions, 14 desks. Warehouse on ground floor. |
| BLX | Bloxham | Off SR 20, 1.1 mi W of Bloxham | Leon | 30.385 | -84.64 | 29 | 91 | Yes |   |
| HSF | Hosford | SR 65 S of Hosford | Liberty | 30.3862 | -84.8035 | 37 | 79 | Yes | Belly tank only, no room on slab for a bigger one. Bristol district office reaches the network here by 11 GHz spur. |
| GRN | Greensboro | Dolan Rd, Greensboro | Gadsden | 30.5712 | -84.7443 | 84 | 55 | Yes | No generator. Manual transfer switch with generator inlet fitted 2021 (towable unit plugs straight in). |
| SUM | Sumatra | Forest Rd 22, Apalachicola NF | Liberty | 30.0231 | -84.9812 | 8 | 91 | Yes | One road in. Single-port transfer switch, no generator inlet. Tenant: regional wireless carrier, ground cabinet and 3 radios, energized 18-Jun-2025. Lease s.7: OREC supplies backup power, tenant load may not be shed. |
| CAR | Carrabelle | Off US 98, Carrabelle | Franklin | 29.8641 | -84.6702 | 5 | 91 | Yes | Eastpoint district office reaches the network here by 11 GHz spur. |
| SOP | Sopchoppy | Off US 319, Sopchoppy | Wakulla | 30.0672 | -84.4928 | 9 | 79 | Yes |   |
| CRW | Crawfordville District Office | 3061 Arran Rd, Crawfordville | Wakulla | 30.1793 | -84.3741 | 14 | 76 | Yes | Tower is in the district office yard. Generator carries office and shelter. |
| WDV | Woodville | Natural Bridge Rd, Woodville | Leon | 30.3142 | -84.2483 | 16 | 76 | Yes |   |
| WAC | Wacissa | Off SR 59, Wacissa | Jefferson | 30.3587 | -83.9879 | 17 | 61 | Yes |   |
| Ten repeater sites in all. Each repeater has its own frequency pair and keeps working locally if it loses the network. |   |   |   |   |   |   |   |   |   |

**Sheet: Microwave**

| Licensed microwave hops |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hop | A | B | Path (km) | Band | Capacity (Mbps) | Config | Remarks |
| HQ-BLX | HQ | BLX | 28.1 | 6 GHz | 180 | 1+0 | Ring |
| BLX-HSF | BLX | HSF | 15.7 | 11 GHz | 180 | 1+0 | Ring |
| HSF-SUM | HSF | SUM | 43.8 | 6 GHz | 155 | 1+0 | Ring |
| SUM-CAR | SUM | CAR | 34.8 | 6 GHz | 155 | 1+0 | Ring |
| CAR-SOP | CAR | SOP | 28.3 | 6 GHz | 155 | 1+0 | Ring |
| SOP-CRW | SOP | CRW | 16.9 | 11 GHz | 180 | 1+0 | Ring |
| CRW-WDV | CRW | WDV | 19.3 | 11 GHz | 180 | 1+0 | Ring |
| WDV-HQ | WDV | HQ | 19.8 | 11 GHz | 180 | 1+0 | Ring |
| HSF-GRN | HSF | GRN | 21.3 | 11 GHz | 120 | 1+0 | Spur |
| WDV-WAC | WDV | WAC | 25.5 | 6 GHz | 120 | 1+0 | Spur |
| AOC | AOC | - |   | none |   | - | No microwave at Quincy. Reaches HQ on the Gulf Plains private line. |
| Ring reroutes by itself round any one break. Routers at the towers run OSPF. Quincy router has static routes pointing at HQ. |   |   |   |   |   |   |   |

**Sheet: RTUs**

| SCADA remote terminal units and the tower each one polls through |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| RTU | Substation / device | County | DNP3 addr | Home tower | Last mile | Peak load (MW) | Critical members |
| RTU-001 | Alligator Point | Franklin | 101 | CAR | VHF data | 11.5 |   |
| RTU-002 | Apalachicola North | Franklin | 102 | CAR | 900 MHz multipoint | 15 | Hospital (Weems) |
| RTU-003 | Arran | Wakulla | 103 | CRW | 900 MHz multipoint | 18.5 |   |
| RTU-004 | Bloxham | Leon | 104 | BLX | VHF data | 25 |   |
| RTU-005 | Bristol | Liberty | 105 | HSF | 900 MHz multipoint | 24 | County EOC, jail |
| RTU-006 | Buckhorn | Wakulla | 106 | SOP | VHF data | 14 |   |
| RTU-007 | Capital Circle NW | Leon | 107 | HQ | 900 MHz multipoint | 9 |   |
| RTU-008 | Capps | Jefferson | 108 | WAC | 900 MHz multipoint | 5.5 |   |
| RTU-009 | Carrabelle | Franklin | 109 | CAR | VHF data | 5 | Prison water plant |
| RTU-010 | Chaires | Leon | 110 | WDV | 900 MHz multipoint | 24 |   |
| RTU-011 | Coe's Landing | Leon | 111 | BLX | 900 MHz multipoint | 16.5 |   |
| RTU-012 | Commonwealth | Leon | 112 | HQ | 900 MHz multipoint | 24.5 | Regional dialysis center |
| RTU-013 | Corey | Leon | 113 | WDV | 900 MHz multipoint | 20.5 |   |
| RTU-014 | Crawfordville North | Wakulla | 114 | CRW | 900 MHz multipoint | 25 | County EOC, high school shelter |
| RTU-015 | Crawfordville South | Wakulla | 115 | CRW | Direct fiber on site | 20 |   |
| RTU-016 | Curtis Mill | Wakulla | 116 | SOP | 900 MHz multipoint | 15.5 |   |
| RTU-017 | Eastpoint | Franklin | 117 | CAR | VHF data | 18.5 | County shelter |
| RTU-018 | Estiffanulga | Liberty | 118 | HSF | 900 MHz multipoint | 23 |   |
| RTU-019 | Fort Braden | Leon | 119 | BLX | 900 MHz multipoint | 24.5 |   |
| RTU-020 | Greensboro | Gadsden | 120 | GRN | 900 MHz multipoint | 14.5 |   |
| RTU-021 | Gretna | Gadsden | 121 | GRN | 900 MHz multipoint | 6.5 | Water plant |
| RTU-022 | Hartsfield | Leon | 122 | HQ | Direct fiber on site | 10.5 |   |
| RTU-023 | Hosford | Liberty | 123 | HSF | 900 MHz multipoint | 14 | School shelter |
| RTU-024 | Hyde Park | Wakulla | 124 | CRW | 900 MHz multipoint | 15.5 |   |
| RTU-025 | Ivan | Wakulla | 125 | CRW | 900 MHz multipoint | 19 |   |
| RTU-026 | Jackson Bluff | Leon | 126 | BLX | 900 MHz multipoint | 24.5 |   |
| RTU-027 | Juniper | Gadsden | 127 | GRN | 900 MHz multipoint | 15 |   |
| RTU-028 | Lake Jackson | Leon | 128 | HQ | 900 MHz multipoint | 27 |   |
| RTU-029 | Lake Munson | Leon | 129 | WDV | 900 MHz multipoint | 5.5 | Wastewater plant |
| RTU-030 | Lake Talquin State Forest | Leon | 130 | BLX | 900 MHz multipoint | 16.5 |   |
| RTU-031 | Lamont | Jefferson | 131 | WAC | VHF data | 14 |   |
| RTU-032 | Lanark | Franklin | 132 | CAR | VHF data | 14 |   |
| RTU-033 | Linzy Mill | Wakulla | 133 | CRW | 900 MHz multipoint | 12.5 |   |
| RTU-034 | Lloyd | Jefferson | 134 | WAC | VHF data | 25.5 |   |
| RTU-035 | Lutterloh | Leon | 135 | WDV | 900 MHz multipoint | 8.5 |   |
| RTU-036 | Magnolia Bluff | Franklin | 136 | CAR | 900 MHz multipoint | 8 |   |
| RTU-037 | Medart | Wakulla | 137 | SOP | 900 MHz multipoint | 22 |   |
| RTU-038 | Mt Pleasant | Gadsden | 138 | GRN | 900 MHz multipoint | 27.5 |   |
| RTU-039 | Natural Bridge | Leon | 139 | WDV | 900 MHz multipoint | 10 |   |
| RTU-040 | Newport | Wakulla | 140 | CRW | 900 MHz multipoint | 10 |   |
| RTU-041 | Oak Ridge | Leon | 141 | WDV | 900 MHz multipoint | 20 |   |
| RTU-042 | Ochlockonee Bay | Wakulla | 142 | SOP | 900 MHz multipoint | 13.5 |   |
| RTU-043 | Ox Bottom | Leon | 143 | HQ | 900 MHz multipoint | 10.5 | Nursing home |
| RTU-044 | Panacea | Wakulla | 144 | SOP | VHF data | 23.5 | Wastewater lift |
| RTU-045 | Plank Road | Leon | 145 | WDV | 900 MHz multipoint | 24.5 |   |
| RTU-046 | Quincy South | Gadsden | 146 | GRN | 900 MHz multipoint | 17.5 | Hospital |
| RTU-047 | Robinson Road | Leon | 147 | WDV | 900 MHz multipoint | 11.5 |   |
| RTU-048 | Rock Bluff | Liberty | 148 | HSF | VHF data | 25 |   |
| RTU-049 | Rose | Leon | 149 | WDV | 900 MHz multipoint | 19.5 |   |
| RTU-050 | Sanborn | Wakulla | 150 | SOP | 900 MHz multipoint | 24 |   |
| RTU-051 | Shadeville | Wakulla | 151 | CRW | 900 MHz multipoint | 7.5 |   |
| RTU-052 | Shell Point | Wakulla | 152 | CRW | VHF data | 7 |   |
| RTU-053 | Silver Lake | Leon | 153 | BLX | 900 MHz multipoint | 16.5 |   |
| RTU-054 | Songbird | Wakulla | 154 | CRW | 900 MHz multipoint | 20.5 |   |
| RTU-055 | Sopchoppy | Wakulla | 155 | SOP | 900 MHz multipoint | 16.5 |   |
| RTU-056 | Spring Creek | Wakulla | 156 | CRW | 900 MHz multipoint | 15 |   |
| RTU-057 | St George Island | Franklin | 157 | CAR | 900 MHz multipoint | 14.5 | Bridge water main pumps |
| RTU-058 | St James | Franklin | 158 | CAR | 900 MHz multipoint | 3 |   |

… (18 more rows in the original file)

**Sheet: Power**

| Standby power |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Site | Generator | Fuel | Tank (US gal, water capacity) | Maker's burn at half load (gal/h) | Battery | Battery installed | Capacity test Nov 2025 | DC load (A) Nov 2025 | Rated runtime (tank/battery) |
| HQ | Diesel 350 kW | Diesel | 2000 | 14 | 48 V, 2 x 600 Ah | 2019 |   | 190 | 143 h |
| AOC | Diesel 125 kW | Diesel | 1000 | 6.9 | UPS 20 kVA, 25 min | 2022 |   |   | 145 h |
| BLX | Diesel 15 kW | Diesel | 200 | 0.9 | 48 V, 1 x 190 Ah | 2021 | 97% | 31 | 222 h |
| HSF | Diesel 20 kW | Diesel | 50 | 1.2 | 48 V, 1 x 190 Ah | 2020 | 94% | 38 | 42 h |
| GRN | None | - |   |   | 48 V, 2 x 190 Ah | 2016 | 68% | 41 | 9 h |
| SUM | Propane 15 kW | Propane | 250 | 1.9 | 48 V, 1 x 100 Ah | 2021 | 95% | 49 | 132 h |
| CAR | Propane 20 kW | Propane | 1000 | 2.4 | 48 V, 1 x 190 Ah | 2022 | 99% | 36 | 417 h |
| SOP | Diesel 20 kW | Diesel | 120 | 1.2 | 48 V, 1 x 190 Ah | 2020 | 93% | 30 | 100 h |
| CRW | Diesel 45 kW | Diesel | 250 | 2.9 | 48 V, 2 x 190 Ah | 2021 | 96% | 44 | 86 h |
| WDV | Diesel 20 kW | Diesel | 100 | 1.3 | 48 V, 1 x 190 Ah | 2018 | 88% | 34 | 77 h |
| WAC | Propane 15 kW | Propane | 500 | 1.7 | 48 V, 1 x 190 Ah | 2022 | 98% | 27 | 294 h |
| Batteries are valve-regulated lead-acid, Ah at the 8-hour rate to 1.75 V per cell. |   |   |   |   |   |   |   |   |   |
| Refuel history and gauge readings are in the generator run log. All generators start and transfer by themselves. |   |   |   |   |   |   |   |   |   |

**Sheet: Carrier circuits**

| Leased circuits |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Circuit ID | Carrier | Service | A end | Z end | Use | Diverse? | Monthly (\$) |
| 45/KRGS/502217//GPT | Gulf Plains Telephone | Private line 1 Gbps | HQ | AOC | Primary Quincy link | - | 2140 |
| RHFN/DIA/008841 | Red Hills Fiber | Internet 200 Mbps | AOC | Internet | Quincy second path | Yes, separate carrier | 1385 |
| 45/KQGN/530448//GPT | Gulf Plains Telephone | SIP trunks, 92 calls | HQ | PSTN | All company numbers 850-555-0100 to 0339 | - | 2960 |
| RHFN/DIA/007102 | Red Hills Fiber | Internet 1 Gbps | HQ | Internet | HQ internet | Yes, separate carrier | 2250 |
| 850-555-0187 | Gulf Plains Telephone | Business line (1FB) | AOC | PSTN | Warehouse fax, Quincy | - | 61 |
| Carrier layout records are filed in Design\_Layout\_Records.txt. |   |   |   |   |   |   |   |

**Sheet: Tower mounts**

| Mounting positions surveyed 2025 |   |   |   |
|---|---|---|---|
| Site | Height (m above ground) | Status | Remarks |
| AOC | 22 | Open | North leg |
| AOC | 12 | VHF control station | Remove only with Radio Shop OK |
| GRN | 48 | Open | Reserved 2023 for portable link |
| GRN | 30 | Open |   |
| GRN | 54 | VHF repeater |   |
| BLX | 78 | Open | Vacated by former paging tenant, 2024 |
| BLX | 35 | Open |   |
| BLX | 88 | VHF repeater |   |
| HSF | 60 | Open |   |
| CRW | 45 | Open |   |
| Open positions are cleared by the structural reviewer for one 0.6 m dish each, to the design wind. |   |   |   |

**Sheet: Vegetation heights**

| Canopy and clutter heights, Right-of-Way Forestry, lidar sample Nov 2025 |   |   |   |
|---|---|---|---|
| Cover class | Description | Mean height (m) | 95th percentile (m) |
| 22 | Developed, low intensity | 6 | 9 |
| 42 | Evergreen forest (slash and longleaf pine) | 19.5 | 23.1 |
| 43 | Mixed forest | 18 | 21.5 |
| 71 | Grassland, scrub | 2.5 | 4 |
| 81 | Pasture, hay | 0 | 0.5 |
| 90 | Woody wetland | 21 | 24.4 |
| 11 | Open water | 0 | 0 |

**Sheet: Portable assets**

| Portable and spare equipment |   |   |   |
|---|---|---|---|
| Item | Qty | Stored at | Remarks |
| VSAT trailer | 1 | HQ yard, bay 4 | Geostationary. Service active year-round. |
| Portable 5.8 GHz link, 2 ends | 1 kit | HQ yard, storeroom | 0.6 m dishes, tower clamps for both ends, plus 18 m trailer mast |
| Towable generator 10 kW | 1 | HQ yard, bay 5 | 60 gal diesel, hitch serviced Jan 2026 |
| Diesel fuel tender 400 gal | 1 | Quincy warehouse yard | Fills from the 4,000 gal bulk tank there. Any CDL driver. |
| VHF portables, spare | 22 | Quincy warehouse cage | Programmed for all ten repeaters |
| Satellite phones | 0 | - | Contract lapsed 2022 |
| Cellular routers | 3 | HQ storeroom |   |

**Sheet: People**

| Storm assignments, 2026 season |   |   |   |
|---|---|---|---|
| Name | Role | Desk | Storm assignment |
| Natalie Ferguson | Telecommunications Manager | 850-555-0112 | Quincy |
| Zachary Warren | Network Engineer | 850-555-0118 | Quincy |
| Tunde Hansen | Control Systems Engineer (SCADA) | 850-555-0121 | Quincy |
| John Hawkins | Senior Telecommunications Technician | 850-555-0124 | Crawfordville. Climb certified to Dec 2027 |
| Bonnie Baker | Radio Technician | 850-555-0125 | Quincy. Climb certified to Aug 2027 |
| Ingrid Henry | Member Services Manager | 850-555-0131 | Home, on call |
| Diana Ellis | District Manager, Crawfordville | 850-555-0170 | Crawfordville |
| Jamal Thomas | Safety and Emergency Preparedness Director | 850-555-0115 | Leon County EOC |
| Pamela Stone | Vice President, Engineering and Operations | 850-555-0102 | Quincy |
| Desk numbers all ring on the HQ telephone system. Standby telephone server at Quincy holds a copy of every extension, including the Crawfordville, Bristol and Eastpoint offices. |   |   |   |

## 04\_Design\_Layout\_Records.txt

[Open the file](inputs/04_Design_Layout_Records.txt) · text, 5 KB

```
OCHLOCKONEE RIVER ELECTRIC COOPERATIVE - CIRCUIT RECORDS
Design layout records received from carriers, filed by order number
Last filed 11/19/2025  ZW
================================================================================

GULF PLAINS TELEPHONE COMPANY                      DESIGN LAYOUT RECORD   PAGE 1
ORD  C7GP448120    PON OREC-TEL-19-044    DLR ISS 02     DLR DATE 08-14-2019
--------------------------------------------------------------------------------
ECCKT   45/KRGS/502217//GPT           SVC  ETHERNET PRIVATE LINE  1000M
NC  KRGS   NCI 02LNF.A04   SECNCI 02LNF.A04            TSC  TL 1187
CUST  OCHLOCKONEE RIVER ELEC COOP
ALOC  TLHSFLHX   2875 HARTSFIELD XING   BLDG A  RM 104 TELCO   TALLAHASSEE FL
ZLOC  QNCYFLCF   1290 COOPER FARM RD    RM 12 COMM             QUINCY FL
LCON  Z WARREN  850-555-0118
--------------------------------------------------------------------------------
SEQ LOCATION      FACILITY / EQUIPMENT                        CFA / ASSIGNMENT
001 TLHSFLHX      NID  ETH 1G LX                              PT 1/1/3
002 TLHSFLHX-     CA FB221  (BURIED)                          F 3-4
    TLHSFLXA
003 TLHSFLXA      AGG SW 02                                   SLOT 7 PT 11
004 TLHSFLXA-     101 /ROADM/TLHSFLXA/QNCYFLXA                LAMBDA 22
    QNCYFLXA
005 QNCYFLXA      AGG SW 01                                   SLOT 3 PT 02
006 QNCYFLXA-     CA FQ014  (BURIED)                          F 7-8
    QNCYFLCF
007 QNCYFLCF      NID  ETH 1G LX                              PT 1/1/1
REMARKS  UNPROTECTED. CUST EQUIP BOTH ENDS.
--------------------------------------------------------------------------------


RED HILLS FIBER NETWORKS LLC                         CIRCUIT DESIGN & LAYOUT
Order  RH-21-30377       Customer PO  OREC-TEL-21-012      Completed  03/30/2021
--------------------------------------------------------------------------------
Circuit ID     RHFN/DIA/008841                 Dedicated Internet, 200 Mbps
Customer       Ochlockonee River Electric Cooperative
Service addr   1290 COOPER FARM RD, QUINCY FL     Demarc RM 12 rack 2 U31
Customer IP    203.0.113.40/29                    BGP  n/a (static)
NOC            850-555-0166   24x7
--------------------------------------------------------------------------------
Hop  Location     Element                                   Assignment
 1   QNCYFLCF     Customer demarc, NID                      ge-0/0/1
 2   QNCYFLCF-    Access: OFFNET, T2 LEASED                 LEC CKT 45/KRGS/611930//GPT
     QNCYFLXA                                               CA FQ014 F 9-10
 3   QNCYFLXA-    OFFNET, T2 LEASED                         LAMBDA 31
     TLHSFLXA
 4   TLHSFLXA-    OFFNET, T2 LEASED                         CA FB221 F 7-8
     TLHSFLHXH01
 5   TLHSFLHXH01  RHFN POP TLH-2  AGG ROUTER tlh2-agr1      xe-2/0/14
                  2875 HARTSFIELD XING  BLDG B
 6   TLHSFLHXH01- RHFN BACKBONE  jax1-cr1 (WAVE, ONNET)     et-0/1/0
     JCVLFLCL
Remarks    Single-homed. POP TLH-2 power: -48V from site host.
           Off-net segments billed pass-through, see schedule C.
--------------------------------------------------------------------------------


GULF PLAINS TELEPHONE COMPANY                      DESIGN LAYOUT RECORD   PAGE 1
ORD  C7GP519903    PON OREC-TEL-22-031    DLR ISS 01     DLR DATE 05-02-2022
--------------------------------------------------------------------------------
ECCKT   45/KQGN/530448//GPT           SVC  SIP TRUNKING OVER ETH  100M
CUST  OCHLOCKONEE RIVER ELEC COOP     TRUNK GROUP  OREC-TLH-01
ALOC  TLHSFLHX   2875 HARTSFIELD XING   BLDG A  RM 104 TELCO   TALLAHASSEE FL
ZLOC  TLHSFLXA   GPT VOICE CORE
CHAN  92 CONCURRENT CALLS
--------------------------------------------------------------------------------
SEQ LOCATION      FACILITY / EQUIPMENT                        CFA / ASSIGNMENT
001 TLHSFLHX      NID  ETH 1G LX                              PT 1/1/4
002 TLHSFLHX-     CA FB221  (BURIED)                          F 5-6
    TLHSFLXA
003 TLHSFLXA      AGG SW 02                                   SLOT 7 PT 14
004 TLHSFLXA      SBC PAIR TLH-SBC-A/B                        PEER 0448
REMARKS  DIDS 850-555-0100 THRU 0339 ON THIS GROUP. ALSO TERMINATES 800-555-0142.
--------------------------------------------------------------------------------


GULF PLAINS TELEPHONE COMPANY                          SERVICE RECORD (POTS)
ORD  N1QY02266     DATE 10-03-2006                   DLR NOT REQUIRED
--------------------------------------------------------------------------------
TN   850-555-0187      CLS SVC  1FB       USOC 1FB, TTB
SA   1290 COOPER FARM RD   WHSE OFC       QUINCY FL
WC   QNCYFLXA          LEN  004-1-12-07
F1   CA 22  PR 318     F2  CA 2207 PR 41   (BURIED)
LIST NL                BILL  WITH SUMMARY ACCT 850-555-0100
--------------------------------------------------------------------------------
                                                                  END OF FILE
```

## 05\_Planning\_Storm\_2026.xlsx

[Open the file](inputs/05_Planning_Storm_2026.xlsx) · Excel workbook, 19 KB

**Sheet: Assumptions**

| 2026 planning storm, Safety and Emergency Preparedness, issued 11 February 2026 |   |   |
|---|---|---|
| No. | Subject | Planning assumption |
| P1 | Storm | Category 3 at landfall, St Marks to Alligator Point, moving NNE. |
| P2 | T0 | Landfall and loss of HQ. 02:00 local time. All times below are hours from T0. |
| P3 | HQ | Whole campus unusable from T0: Buildings A and B, tower, shelter, generator. No entry for at least 10 days (T+240). |
| P4 | Other towers | Structures and fixed antennas at the other nine towers and at Quincy ride out the storm. |
| P5 | Carriers | Gulf Plains central offices at Tallahassee and Quincy stay in service on their own power. Buried plant in Leon and Gadsden survives. Aerial plant does not. |
| P6 | Cellular | No usable cellular service in our counties from T-1 to T+40. All carriers. |
| P7 | Utility power | Out from the times on the Site effects sheet until after T+240. |
| P8 | Road travel | No OREC vehicle moves while sustained wind is 35 mph or more. |
| P9 | Climbing | Daylight only (06:30 to 19:30). Not above 25 mph sustained or 30 mph gust. Two certified climbers on site. |
| P10 | HQ evacuation | HQ is empty and locked by T-9. |
| P11 | Refueling | One tender, one crew, 1.5 h on site per fill. Crew works round the clock in two shifts. Propane comes by the dealer's truck: 48 h notice before a storm, and same day after it once the road is open. |
| P12 | Start of storm | All tanks topped off at T-72. Crews hold at Quincy and Crawfordville. |

**Sheet: Site effects**

| Effects by site |   |   |   |
|---|---|---|---|
| Site | Utility power lost (h from T0) | First reachable by road (h from T0) | Road |
| HQ | -5 | - | Closed |
| AOC | -2 | 0 | On site |
| BLX | -4 | 18 | SR 20 cleared from the west |
| HSF | -6 | 26 | SR 65, heavy timber down, one lane |
| GRN | -3 | 20 | County crew clears first |
| SUM | -7 | 96 | Forest Rd 22 under water at New River. Michael 2018: 5 days. Helene 2024: 4 days. |
| CAR | -8 | 72 | US 98 washouts |
| SOP | -7 | 40 | US 319 one lane |
| CRW | -6 | 24 | US 319 from Tallahassee |
| WDV | -4 | 18 | SR 363 |
| WAC | -3 | 30 | SR 59 |

**Sheet: Drive times**

| Post-storm drive times in hours, tender, to T+72 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From \\ to | AOC | BLX | GRN | HSF | WDV | CRW | SOP |
| AOC | 0 | 2 | 1.5 | 2.5 | 3.5 | 4.5 | 5.5 |
| BLX | 2 | 0 | 2.5 | 1.5 | 3.5 | 4.5 | 5.5 |
| GRN | 1.5 | 2.5 | 0 | 2 | 4.5 | 5.5 | 6 |
| HSF | 2.5 | 1.5 | 2 | 0 | 6.5 | 6.5 | 7 |
| WDV | 3.5 | 3.5 | 4.5 | 6.5 | 0 | 1.5 | 2.5 |
| CRW | 4.5 | 4.5 | 5.5 | 6.5 | 1.5 | 0 | 1.5 |
| SOP | 5.5 | 5.5 | 6 | 7 | 2.5 | 1.5 | 0 |
| Crew may set out before a site opens so as to arrive when it does, once wind at the start point is below 35 mph. |   |   |   |   |   |   |   |

**Sheet: Hourly wind**

| Wind by hour, mph at 10 m, one-minute sustained and peak gust |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hour | Local time | HQ sust | HQ gust | AOC sust | AOC gust | BLX sust | BLX gust | HSF sust | HSF gust | GRN sust | GRN gust | SUM sust | SUM gust | CAR sust | CAR gust |
| -60 | Day -3 14:00 | 8 | 11 | 8 | 11 | 7 | 9 | 8 | 11 | 7 | 9 | 7 | 9 | 7 | 10 |
| -59 | Day -3 15:00 | 6 | 7 | 7 | 10 | 7 | 9 | 8 | 11 | 7 | 9 | 7 | 9 | 8 | 11 |
| -58 | Day -3 16:00 | 7 | 10 | 6 | 8 | 6 | 9 | 7 | 9 | 6 | 8 | 7 | 9 | 7 | 9 |
| -57 | Day -3 17:00 | 6 | 8 | 7 | 10 | 6 | 8 | 8 | 10 | 7 | 10 | 7 | 10 | 7 | 9 |
| -56 | Day -3 18:00 | 7 | 9 | 6 | 8 | 6 | 8 | 6 | 8 | 7 | 10 | 8 | 11 | 8 | 10 |
| -55 | Day -3 19:00 | 7 | 8 | 7 | 9 | 6 | 8 | 7 | 10 | 8 | 10 | 6 | 9 | 7 | 9 |
| -54 | Day -3 20:00 | 7 | 9 | 7 | 9 | 7 | 9 | 7 | 10 | 7 | 9 | 6 | 8 | 8 | 11 |
| -53 | Day -3 21:00 | 7 | 10 | 7 | 10 | 7 | 9 | 7 | 10 | 7 | 9 | 7 | 9 | 8 | 10 |
| -52 | Day -3 22:00 | 8 | 11 | 8 | 10 | 8 | 10 | 8 | 11 | 7 | 10 | 8 | 11 | 8 | 11 |
| -51 | Day -3 23:00 | 7 | 9 | 7 | 9 | 8 | 11 | 9 | 12 | 8 | 11 | 10 | 13 | 8 | 11 |
| -50 | Day -2 00:00 | 8 | 10 | 8 | 11 | 9 | 12 | 8 | 11 | 8 | 11 | 9 | 12 | 8 | 11 |
| -49 | Day -2 01:00 | 9 | 12 | 8 | 10 | 8 | 11 | 9 | 13 | 8 | 11 | 10 | 13 | 9 | 11 |
| -48 | Day -2 02:00 | 11 | 14 | 9 | 12 | 9 | 12 | 10 | 13 | 9 | 13 | 9 | 12 | 9 | 11 |
| -47 | Day -2 03:00 | 10 | 13 | 9 | 12 | 9 | 12 | 9 | 12 | 10 | 13 | 11 | 15 | 9 | 12 |
| -46 | Day -2 04:00 | 9 | 12 | 10 | 13 | 9 | 12 | 10 | 13 | 9 | 12 | 10 | 13 | 9 | 13 |
| -45 | Day -2 05:00 | 9 | 13 | 8 | 11 | 9 | 12 | 11 | 14 | 10 | 13 | 10 | 13 | 9 | 12 |
| -44 | Day -2 06:00 | 10 | 13 | 10 | 13 | 11 | 14 | 9 | 12 | 10 | 14 | 11 | 14 | 11 | 14 |
| -43 | Day -2 07:00 | 11 | 14 | 10 | 13 | 10 | 14 | 11 | 14 | 10 | 13 | 11 | 14 | 12 | 16 |
| -42 | Day -2 08:00 | 10 | 13 | 10 | 13 | 9 | 12 | 10 | 13 | 9 | 12 | 11 | 14 | 10 | 14 |
| -41 | Day -2 09:00 | 10 | 13 | 9 | 12 | 11 | 14 | 9 | 12 | 9 | 12 | 11 | 14 | 12 | 15 |
| -40 | Day -2 10:00 | 9 | 12 | 10 | 13 | 9 | 12 | 9 | 12 | 9 | 12 | 10 | 14 | 10 | 13 |
| -39 | Day -2 11:00 | 9 | 11 | 9 | 12 | 8 | 11 | 8 | 11 | 7 | 9 | 9 | 13 | 11 | 15 |
| -38 | Day -2 12:00 | 10 | 13 | 8 | 11 | 10 | 13 | 9 | 12 | 8 | 11 | 8 | 11 | 11 | 15 |
| -37 | Day -2 13:00 | 9 | 11 | 9 | 12 | 10 | 13 | 9 | 13 | 9 | 12 | 9 | 12 | 10 | 14 |
| -36 | Day -2 14:00 | 7 | 9 | 8 | 11 | 8 | 10 | 10 | 13 | 8 | 10 | 8 | 11 | 10 | 13 |
| -35 | Day -2 15:00 | 8 | 11 | 9 | 12 | 8 | 10 | 8 | 10 | 7 | 10 | 8 | 12 | 10 | 13 |
| -34 | Day -2 16:00 | 9 | 12 | 7 | 9 | 9 | 12 | 8 | 10 | 8 | 11 | 9 | 12 | 12 | 16 |
| -33 | Day -2 17:00 | 8 | 11 | 7 | 9 | 9 | 12 | 7 | 10 | 7 | 9 | 9 | 12 | 10 | 13 |
| -32 | Day -2 18:00 | 9 | 11 | 6 | 9 | 8 | 11 | 10 | 13 | 7 | 10 | 9 | 11 | 11 | 14 |
| -31 | Day -2 19:00 | 10 | 13 | 7 | 10 | 8 | 10 | 9 | 12 | 8 | 11 | 9 | 12 | 9 | 12 |
| -30 | Day -2 20:00 | 9 | 12 | 8 | 11 | 9 | 12 | 10 | 13 | 9 | 12 | 10 | 13 | 12 | 17 |
| -29 | Day -2 21:00 | 9 | 12 | 9 | 11 | 10 | 13 | 9 | 13 | 8 | 11 | 11 | 15 | 13 | 17 |
| -28 | Day -2 22:00 | 10 | 13 | 11 | 14 | 10 | 14 | 10 | 13 | 7 | 10 | 12 | 16 | 14 | 19 |
| -27 | Day -2 23:00 | 12 | 16 | 11 | 15 | 12 | 16 | 10 | 14 | 9 | 12 | 14 | 19 | 14 | 18 |
| -26 | Day -1 00:00 | 11 | 15 | 10 | 14 | 11 | 15 | 13 | 17 | 11 | 15 | 12 | 16 | 16 | 21 |
| -25 | Day -1 01:00 | 15 | 19 | 11 | 14 | 12 | 17 | 12 | 16 | 11 | 15 | 13 | 18 | 16 | 21 |
| -24 | Day -1 02:00 | 13 | 17 | 11 | 15 | 13 | 17 | 12 | 16 | 13 | 17 | 14 | 19 | 18 | 24 |
| -23 | Day -1 03:00 | 14 | 19 | 14 | 18 | 15 | 20 | 15 | 19 | 13 | 17 | 15 | 20 | 19 | 25 |
| -22 | Day -1 04:00 | 16 | 20 | 14 | 18 | 14 | 19 | 14 | 19 | 13 | 17 | 15 | 20 | 20 | 27 |
| -21 | Day -1 05:00 | 15 | 20 | 14 | 18 | 16 | 21 | 16 | 21 | 13 | 18 | 17 | 22 | 19 | 26 |
| -20 | Day -1 06:00 | 17 | 22 | 15 | 20 | 16 | 22 | 15 | 20 | 13 | 17 | 18 | 24 | 23 | 31 |
| -19 | Day -1 07:00 | 18 | 24 | 15 | 20 | 16 | 22 | 16 | 21 | 16 | 21 | 20 | 26 | 24 | 32 |
| -18 | Day -1 08:00 | 18 | 24 | 16 | 21 | 17 | 23 | 17 | 22 | 15 | 20 | 20 | 26 | 26 | 34 |
| -17 | Day -1 09:00 | 19 | 26 | 16 | 22 | 18 | 23 | 18 | 24 | 17 | 22 | 20 | 27 | 27 | 36 |
| -16 | Day -1 10:00 | 20 | 26 | 18 | 25 | 19 | 25 | 20 | 26 | 17 | 23 | 23 | 31 | 29 | 39 |
| -15 | Day -1 11:00 | 22 | 30 | 18 | 23 | 20 | 27 | 21 | 28 | 18 | 25 | 24 | 32 | 31 | 42 |
| -14 | Day -1 12:00 | 22 | 30 | 19 | 25 | 22 | 30 | 21 | 29 | 17 | 23 | 25 | 34 | 32 | 44 |
| -13 | Day -1 13:00 | 26 | 34 | 21 | 28 | 25 | 33 | 22 | 29 | 19 | 26 | 26 | 34 | 34 | 46 |
| -12 | Day -1 14:00 | 28 | 37 | 23 | 30 | 25 | 33 | 23 | 31 | 21 | 28 | 29 | 38 | 38 | 50 |
| -11 | Day -1 15:00 | 29 | 40 | 23 | 31 | 26 | 35 | 27 | 35 | 23 | 31 | 31 | 41 | 41 | 55 |
| -10 | Day -1 16:00 | 33 | 44 | 25 | 34 | 28 | 37 | 26 | 34 | 25 | 34 | 34 | 44 | 43 | 56 |
| -9 | Day -1 17:00 | 35 | 46 | 27 | 35 | 32 | 41 | 31 | 41 | 25 | 32 | 34 | 45 | 47 | 62 |
| -8 | Day -1 18:00 | 37 | 50 | 30 | 39 | 35 | 46 | 33 | 44 | 29 | 38 | 39 | 52 | 52 | 69 |
| -7 | Day -1 19:00 | 44 | 58 | 35 | 46 | 38 | 51 | 36 | 49 | 31 | 43 | 41 | 55 | 55 | 73 |
| -6 | Day -1 20:00 | 47 | 62 | 37 | 51 | 41 | 56 | 40 | 53 | 36 | 47 | 48 | 63 | 60 | 79 |
| -5 | Day -1 21:00 | 52 | 71 | 42 | 55 | 45 | 61 | 45 | 59 | 39 | 52 | 51 | 69 | 67 | 92 |
| -4 | Day -1 22:00 | 59 | 79 | 46 | 61 | 51 | 66 | 49 | 65 | 43 | 57 | 57 | 76 | 74 | 100 |
| -3 | Day -1 23:00 | 64 | 85 | 52 | 69 | 56 | 74 | 53 | 73 | 49 | 67 | 62 | 83 | 80 | 109 |

… (51 more rows and more columns in the original file)

## 06\_Generator\_Run\_Log.csv

[Open the file](inputs/06_Generator_Run_Log.csv) · CSV table, 14 KB

| log\_no | start | site | reason | run\_hours | level\_start | level\_end | level\_unit | by | remarks |
|---|---|---|---|---|---|---|---|---|---|
| GR-1101 | 2024-07-03 08:20 | AOC | Monthly test | 0.5 | 930 | 927.0 | gal | BB |   |
| GR-1102 | 2024-07-03 12:05 | CAR | Monthly test | 0.5 | 80 | 80 | % gauge | BB |   |
| GR-1103 | 2024-07-04 09:05 | BLX | Monthly test | 0.5 | 186 | 186.0 | gal | JH |   |
| GR-1104 | 2024-07-05 10:20 | HSF | Monthly test | 0.5 | 48 | 47.4 | gal | JH |   |
| GR-1105 | 2024-07-06 11:40 | SUM | Monthly test | 0.5 | 79 | 79 | % gauge | JH |   |
| GR-1106 | 2024-07-10 09:40 | WAC | Monthly test | 0.5 | 78 | 78 | % gauge | BB |   |
| GR-1107 | 2024-07-11 13:05 | SOP | Monthly test | 0.5 | 112 | 111.4 | gal | JH |   |
| GR-1108 | 2024-07-12 14:40 | CRW | Monthly test | 0.5 | 235 | 234.0 | gal | JH |   |
| GR-1109 | 2024-07-13 08:40 | WDV | Monthly test | 0.5 | 93 | 92.4 | gal | JH |   |
| GR-1110 | 2024-08-03 08:05 | AOC | Monthly test | 0.5 | 930 | 927.0 | gal | JH |   |
| GR-1111 | 2024-08-03 12:05 | CAR | Monthly test | 0.5 | 79 | 79 | % gauge | BB |   |
| GR-1112 | 2024-08-04 09:40 | BLX | Monthly test | 0.5 | 186 | 186.0 | gal | BB |   |
| GR-1113 | 2024-08-05 10:35 | HSF | Monthly test | 0.5 | 46 | 45.4 | gal | JH |   |
| GR-1114 | 2024-08-06 11:40 | SUM | Monthly test | 0.5 | 80 | 80 | % gauge | JH |   |
| GR-1115 | 2024-08-10 09:20 | WAC | Monthly test | 0.5 | 80 | 80 | % gauge | BB |   |
| GR-1116 | 2024-08-11 13:05 | SOP | Monthly test | 0.5 | 114 | 113.4 | gal | JH |   |
| GR-1117 | 2024-08-12 14:40 | CRW | Monthly test | 0.5 | 232 | 231.0 | gal | JH |   |
| GR-1118 | 2024-08-13 08:35 | WDV | Monthly test | 0.5 | 95 | 94.4 | gal | BB |   |
| GR-1119 | 2024-09-03 08:20 | AOC | Monthly test | 0.5 | 940 | 937.0 | gal | JH |   |
| GR-1120 | 2024-09-03 12:35 | CAR | Monthly test | 0.5 | 80 | 80 | % gauge | JH |   |
| GR-1121 | 2024-09-04 09:10 | BLX | Monthly test | 0.5 | 190 | 190.0 | gal | JH |   |
| GR-1122 | 2024-09-05 10:05 | HSF | Monthly test | 0.5 | 48 | 47.4 | gal | BB |   |
| GR-1123 | 2024-09-06 11:40 | SUM | Monthly test | 0.5 | 80 | 80 | % gauge | BB |   |
| GR-1124 | 2024-09-10 09:05 | WAC | Monthly test | 0.5 | 80 | 80 | % gauge | BB |   |
| GR-1125 | 2024-09-11 13:05 | SOP | Monthly test | 0.5 | 114 | 113.4 | gal | BB |   |
| GR-1126 | 2024-09-12 14:10 | CRW | Monthly test | 0.5 | 235 | 234.0 | gal | JH |   |
| GR-1127 | 2024-09-13 08:35 | WDV | Monthly test | 0.5 | 94 | 93.4 | gal | JH |   |
| GR-1128 | 2024-09-26 19:09 | CRW | Utility outage (Helene) | 49 | 235 | 95.0 | gal | JH | Refuelled on restoration |
| GR-1129 | 2024-09-26 19:37 | AOC | Utility outage (Helene) | 33 | 950 | 722.0 | gal | BB | Refuelled on restoration |
| GR-1130 | 2024-09-26 19:41 | WAC | Utility outage (Helene) | 71 | 79 | 55 | % gauge | BB | Refuelled on restoration |
| GR-1131 | 2024-09-26 19:42 | HSF | Utility outage (Helene) | 31 | 48 | 11.7 | gal | JH | Refuelled on restoration |
| GR-1132 | 2024-09-26 19:46 | SOP | Utility outage (Helene) | 58 | 113 | 44.6 | gal | JH | Refuelled on restoration |
| GR-1133 | 2024-09-26 19:46 | WDV | Utility outage (Helene) | 44 | 95 | 38.7 | gal | BB | Refuelled on restoration |
| GR-1134 | 2024-09-26 19:48 | CAR | Utility outage (Helene) | 66 | 80 | 64 | % gauge | BB | Refuelled on restoration |
| GR-1135 | 2024-09-26 19:50 | SUM | Utility outage (Helene) | 47 | 80 | 45 | % gauge | JH | Refuelled on restoration |
| GR-1136 | 2024-09-26 19:54 | BLX | Utility outage (Helene) | 52 | 186 | 139.0 | gal | BB | Refuelled on restoration |
| GR-1137 | 2024-10-03 08:20 | AOC | Monthly test | 0.5 | 950 | 947.0 | gal | BB |   |
| GR-1138 | 2024-10-03 12:40 | CAR | Monthly test | 0.5 | 80 | 80 | % gauge | BB |   |
| GR-1139 | 2024-10-04 09:40 | BLX | Monthly test | 0.5 | 188 | 188.0 | gal | JH |   |
| GR-1140 | 2024-10-05 10:05 | HSF | Monthly test | 0.5 | 47 | 46.4 | gal | BB |   |
| GR-1141 | 2024-10-06 11:05 | SUM | Monthly test | 0.5 | 78 | 78 | % gauge | BB |   |
| GR-1142 | 2024-10-10 09:35 | WAC | Monthly test | 0.5 | 78 | 78 | % gauge | JH |   |
| GR-1143 | 2024-10-11 13:35 | SOP | Monthly test | 0.5 | 114 | 113.4 | gal | BB |   |
| GR-1144 | 2024-10-12 14:05 | CRW | Monthly test | 0.5 | 235 | 234.0 | gal | BB |   |
| GR-1145 | 2024-10-13 08:10 | WDV | Monthly test | 0.5 | 95 | 94.4 | gal | JH |   |
| GR-1146 | 2024-11-03 08:20 | AOC | Monthly test | 0.5 | 930 | 927.0 | gal | JH |   |
| GR-1147 | 2024-11-03 12:35 | CAR | Monthly test | 0.5 | 80 | 80 | % gauge | BB |   |
| GR-1148 | 2024-11-04 09:35 | BLX | Monthly test | 0.5 | 188 | 188.0 | gal | BB |   |
| GR-1149 | 2024-11-05 10:05 | HSF | Monthly test | 0.5 | 46 | 45.4 | gal | BB |   |
| GR-1150 | 2024-11-06 11:35 | SUM | Monthly test | 0.5 | 80 | 80 | % gauge | JH |   |
| GR-1151 | 2024-11-10 09:10 | WAC | Monthly test | 0.5 | 78 | 78 | % gauge | BB |   |
| GR-1152 | 2024-11-11 13:20 | SOP | Monthly test | 0.5 | 114 | 113.4 | gal | BB |   |
| GR-1153 | 2024-11-12 14:10 | CRW | Monthly test | 0.5 | 232 | 231.0 | gal | JH |   |
| GR-1154 | 2024-11-13 08:10 | WDV | Monthly test | 0.5 | 93 | 92.4 | gal | JH |   |
| GR-1155 | 2024-12-03 08:40 | AOC | Monthly test | 0.5 | 930 | 927.0 | gal | BB |   |
| GR-1156 | 2024-12-03 12:40 | CAR | Monthly test | 0.5 | 78 | 78 | % gauge | BB |   |
| GR-1157 | 2024-12-04 09:20 | BLX | Monthly test | 0.5 | 186 | 186.0 | gal | JH |   |
| GR-1158 | 2024-12-05 10:35 | HSF | Monthly test | 0.5 | 48 | 47.4 | gal | BB | Belly tank gauge sticks, dipped |
| GR-1159 | 2024-12-06 11:40 | SUM | Monthly test | 0.5 | 80 | 80 | % gauge | JH |   |

… (146 more rows in the original file)

## 07\_AAR\_Exercise\_Oct2025.docx

[Open the file](inputs/07_AAR_Exercise_Oct2025.docx) · Word document, 40 KB

#### After-Action Report: Quincy AOC Exercise

Held 21 October 2025, 08:00, to 22 October, 11:00. Report dated 7 November 2025. Prepared by Natalie Ferguson from notes by John Hawkins, Tunde Hansen, Bonnie Baker and Zachary Warren.

#### 1. What we did

We moved the Operations Center functions from HQ to Quincy, ran them there for 24 hours and moved them back. HQ stayed powered and staffed as a safety net. All tower generators were run for the same 24 hours. Weather was clear and calm on the first day, light rain on the second morning.

#### 2. Times

| **Step**                            | **Plan (min)** | **Actual (min)** | **Notes**                                                                                                           |
|-------------------------------------|----------------|------------------|---------------------------------------------------------------------------------------------------------------------|
| Declare and notify                  | 15             | 35               | Two people not reached on the first try                                                                             |
| Domain, name and license servers    | 10             | 45               | License server would not start until the domain server had finished                                                 |
| Change Quincy router                | 10             | 25               | Static routes typed by hand. Nothing at Quincy reaches a tower until this is done                                   |
| Promote SCADA master, check polling | 20             | 50               | All 76 RTUs answered. Only T. Hansen has rights to do this                                                          |
| Register consoles                   | 20             | 35               | Needs the license server and the router change                                                                      |
| Total, to both services working     | 75             | 190              | 3 h 10 min, one step after another                                                                                  |
| VSAT trailer, parked to online      | 90             | 200              | Leveling on the gravel, then a wrong satellite profile                                                              |
| Company calls over VSAT             | 15             | 195              | 155 min of this was waiting for Gulf Plains to add the trailer's public address to its allowed list. 40 min of work |
| Storm answering service             | 30             | 280              | Service needed 4 h after it had verified us. It called back on 0110 and the desk at HQ answered                     |
| Portable link to Greensboro         | 120            | Not completed    | See 3.4                                                                                                             |

#### 3. Observations

##### 3.1 SCADA and dispatch

During the move the HQ master kept polling until Tunde promoted Quincy. The gap in polling was 11 minutes. Dispatch had no gap, as the HQ consoles stayed on until Quincy had registered. For about four minutes both masters believed they were in charge and two breaker status points flickered. Tunde then shut the HQ master down by hand.

##### 3.2 Quincy circuits

Both Quincy circuits ran without a fault for the whole exercise. Internet speed tests on the Red Hills circuit gave 194 Mbps.

##### 3.3 Traffic out of Quincy

Zachary measured peak use on the internet side of the Quincy router. Rates are in the sending direction, which is the limiting one on the VSAT. Receiving was under 2.5 Mbps in total.

| **Service**              | **Day 05:00 to 22:00** | **Night 22:00 to 05:00** | **Notes**                                                                                                 |
|--------------------------|------------------------|--------------------------|-----------------------------------------------------------------------------------------------------------|
| Outside telephone calls  | 12 calls at once       | 3 calls at once          | Run at G.711 during the exercise                                                                          |
| Outage management        | 256 kbps               | 180 kbps                 | Live map for 4 positions                                                                                  |
| E-mail and web, 40 staff | 300 kbps               | 60 kbps                  |                                                                                                           |
| Meter reading head-end   | 380 kbps               | 380 kbps                 | Constant while a read is running. One full read of all collectors takes 5 h. Collectors are at the towers |

##### 3.4 Portable link

John and Bonnie put the near end on the 18 m trailer mast and the far end at 48 m at Greensboro. Receive level peaked at -79 dBm. The worksheet said to expect about -52. They re-peaked both dishes twice and swapped the radios end for end with the same result. The link held at the lowest rate for a few minutes at a time and dropped in the rain. We stopped at 17:30 for daylight. Working time with one crew was 5 h at the near end and 7 h at the far end, plus 2 h aligning. The clamps from the same kit were also test-fitted on the Quincy tower at 22 m and fit.

##### 3.5 Outside contact

Between 10:20 and 14:05 Quincy had no outside telephone service while we were changing call routing. A co-op liaison sat with Leon County emergency management with one of our portable radios. That was the only outside contact that worked through the period.

##### 3.6 Generators

All generators carried their sites for 24 hours. Readings are in the run log. Greensboro was left on utility power because it has no generator.

#### 4. Actions

| **No.** | **Action**                                                       | **Owner**   | **Status at 27 Feb 2026**           |
|---------|------------------------------------------------------------------|-------------|-------------------------------------|
| 1       | Buy a dish alignment tool for the Greensboro link                | Z. Warren   | On improvement list                 |
| 2       | Fix call-out list                                                | N. Ferguson | Done                                |
| 3       | Write down VSAT satellite profile                                | B. Baker    | Done, card in trailer               |
| 4       | Put the trailer's public address on the Gulf Plains allowed list | Z. Warren   | Open. Carrier needs 3 business days |
| 5       | Work out Quincy router change that does not need typing          | Z. Warren   | Open                                |
| 6       | Train a second person to promote the SCADA master                | T. Hansen   | Open                                |

## 08\_Path\_Profiles.csv

[Open the file](inputs/08_Path_Profiles.csv) · CSV table, 8 KB

| # OREC Telecommunications Engineering - path profiles for the portable 5.8 GHz link |   |   |   |   |
|---|---|---|---|---|
| # Extracted 14-Nov-2025 ZW. Ground = USGS 1/3 arc-second DEM | metres NAVD88. Cover = NLCD 2021 class code. |   |   |   |
| # Station 0.0 is the Quincy AOC end in both paths. Station spacing 0.1 km. |   |   |   |   |
| path\_id | far\_end | station\_km | ground\_m | cover\_class |
| P1 | GRN | 0.0 | 78.0 | 22 |
| P1 | GRN | 0.1 | 77.9 | 22 |
| P1 | GRN | 0.2 | 77.6 | 22 |
| P1 | GRN | 0.3 | 77.3 | 22 |
| P1 | GRN | 0.4 | 76.3 | 22 |
| P1 | GRN | 0.5 | 75.3 | 22 |
| P1 | GRN | 0.6 | 74.2 | 22 |
| P1 | GRN | 0.7 | 73.4 | 22 |
| P1 | GRN | 0.8 | 72.6 | 22 |
| P1 | GRN | 0.9 | 71.6 | 22 |
| P1 | GRN | 1.0 | 71.2 | 22 |
| P1 | GRN | 1.1 | 70.6 | 81 |
| P1 | GRN | 1.2 | 70.8 | 81 |
| P1 | GRN | 1.3 | 70.5 | 81 |
| P1 | GRN | 1.4 | 70.4 | 81 |
| P1 | GRN | 1.5 | 70.2 | 81 |
| P1 | GRN | 1.6 | 69.7 | 81 |
| P1 | GRN | 1.7 | 68.9 | 81 |
| P1 | GRN | 1.8 | 68.2 | 81 |
| P1 | GRN | 1.9 | 67.4 | 81 |
| P1 | GRN | 2.0 | 67.3 | 81 |
| P1 | GRN | 2.1 | 67.0 | 42 |
| P1 | GRN | 2.2 | 67.0 | 42 |
| P1 | GRN | 2.3 | 66.6 | 42 |
| P1 | GRN | 2.4 | 66.5 | 42 |
| P1 | GRN | 2.5 | 66.4 | 42 |
| P1 | GRN | 2.6 | 67.0 | 42 |
| P1 | GRN | 2.7 | 67.7 | 42 |
| P1 | GRN | 2.8 | 69.4 | 42 |
| P1 | GRN | 2.9 | 71.2 | 42 |
| P1 | GRN | 3.0 | 73.1 | 42 |
| P1 | GRN | 3.1 | 74.9 | 42 |
| P1 | GRN | 3.2 | 75.9 | 42 |
| P1 | GRN | 3.3 | 76.5 | 42 |
| P1 | GRN | 3.4 | 77.9 | 42 |
| P1 | GRN | 3.5 | 78.7 | 42 |
| P1 | GRN | 3.6 | 78.8 | 42 |
| P1 | GRN | 3.7 | 78.7 | 42 |
| P1 | GRN | 3.8 | 79.4 | 42 |
| P1 | GRN | 3.9 | 80.5 | 42 |
| P1 | GRN | 4.0 | 81.3 | 42 |
| P1 | GRN | 4.1 | 81.8 | 42 |
| P1 | GRN | 4.2 | 83.0 | 42 |
| P1 | GRN | 4.3 | 84.2 | 42 |
| P1 | GRN | 4.4 | 84.8 | 42 |
| P1 | GRN | 4.5 | 86.0 | 42 |
| P1 | GRN | 4.6 | 86.7 | 42 |
| P1 | GRN | 4.7 | 87.6 | 42 |
| P1 | GRN | 4.8 | 88.5 | 42 |
| P1 | GRN | 4.9 | 89.1 | 42 |
| P1 | GRN | 5.0 | 89.0 | 42 |
| P1 | GRN | 5.1 | 89.4 | 42 |
| P1 | GRN | 5.2 | 89.0 | 42 |
| P1 | GRN | 5.3 | 89.1 | 42 |
| P1 | GRN | 5.4 | 88.5 | 42 |
| P1 | GRN | 5.5 | 88.2 | 42 |

… (315 more rows in the original file)

## 09\_Portable\_Equipment\_Data.pdf

[Open the file](inputs/09_Portable_Equipment_Data.pdf) · PDF, 4 KB

```
OREC Telecommunications, portable equipment data, collected 14 January 2026
Page 1
Portable equipment data
Figures copied from maker data sheets, vendor service orders and our own records. One of each item is owned.
A. Portable point-to-point link, 5.8 GHz
Item
Value
Band
5.725 to 5.850 GHz, unlicensed. Plan at 5.8 GHz
Channel
40 MHz
Dishes
0.6 m, 28.5 dBi each end
Cable and connector loss
1.5 dB total, both ends together
Wind
Operates to 90 mph, survives 125 mph, on tower clamps
Trailer mast
18 m, guyed. Do not raise or leave up above 30 mph sustained
Power
Less than 60 W per end
Modulation
Transmit power (dBm)
Receiver threshold (dBm)
Throughput each way (Mbps)
QPSK
26
-87
31
16QAM
24
-81
62
64QAM
21
-74
118
256QAM
18
-67
165
OREC design standard TS-07, section 4: a hop that carries SCADA or dispatch must have at least 60 percent of the
first Fresnel zone clear, and a flat fade margin of 25 dB or more. Tower traffic for SCADA, dispatch and office
telephones together peaks at 9 Mbps.
B. VSAT trailer
Item
Value
Orbit
Geostationary. Round trip about 620 ms
Committed rate
4 Mbps receive, 768 kbps send. No burst above the committed rate in a declared
disaster. Rates count whole Ethernet frames
Wind
Do not raise the reflector, and stow it if up, at 30 mph sustained or 40 mph gust. Raise
only once the forecast holds below both
Power
Own 3 kW generator, 24 h tank, filled by hand. Can run from a building outlet
Voice
SIP, any codec. Sales sheet: "supports up to 24 voice calls"
Public address
198.51.100.22, fixed
C. Towable generator
Item
Value
Output
10 kW, single phase
Tank
60 gal diesel
Burn
0.8 gal/h measured at a Greensboro-size load
Connection
50 A generator inlet. No automatic start
Wind
Chained down, rated for storm exposure
D. Telephone codecs available on our system
G.711 and G.729, both at 20 ms packets. Header compression is not supported. Voice activity detection is switched
off.
```

## 10\_Voice\_Continuity\_Terms.pdf

[Open the file](inputs/10_Voice_Continuity_Terms.pdf) · PDF, 4 KB

```
Extracts filed by Member Services, January 2026
Page 1
Voice continuity services: extracts from current agreements
Part 1. Gulf Plains Telephone, Business SIP Service Guide, issue 9
Customer: Ochlockonee River Electric Cooperative. Trunk group OREC-TLH-01. Agreement GP-SIP-22-0318.
6.1 Number redirect. The customer may redirect any number, or the whole group, to another telephone number
while the trunk group is down or at any other time. Redirect is made in the carrier network and does not need the
customer's circuit or equipment.
6.2 Redirect paths. Each redirected call uses one redirect path for as long as it lasts. Calls above the subscribed
number of paths receive a busy signal. The customer subscribes to 24 paths. Paths are sold in blocks of 24. Allow 10
business days for an increase.
6.3 Toll-free numbers. Gulf Plains is the responsible organization for 800-555-0142. The number can be pointed at
another carrier's termination in the toll-free database. Calls then bypass Gulf Plains and do not use redirect paths.
6.4 Requests. By telephone from an authorized contact. Carried out within 60 minutes, at any hour.
6.7 Alternate registration. The customer's standby equipment may register from another internet address.
Addresses must be on the allowed list. Allow 3 business days. Voice quality is not guaranteed on satellite access.
8.2 Emergency calls. 911 calls leave by the trunk group. Location sent for all numbers on the group:
Numbers
Location sent with 911 calls
Last updated
850-555-0100 to 0339
2875 HARTSFIELD XING BLDG A, TALLAHASSEE FL 32303
05/02/2022
11.4 Copper lines. No new copper business lines are sold after 30 June 2025. Existing lines stay in service until the
customer gives them up. A line given up cannot be put back.
Part 2. Storm call answering, Southeast Utility Contact Services, order 25-1140
2. Automated outage reporting for utilities. Takes the account or telephone number, records the outage and passes it
to the customer's hosted outage system. Two thousand calls at once. Does not depend on the customer's site.
4. Ways in: a toll-free number pointed at our termination, or calls redirected to 850-555-0190.
5. Activation. By telephone to 800-555-0177. The caller must be on the authorized list. We then call the verification
number on file and speak to the person who answers before doing anything. Service is live four hours after
verification. There is no charge for early activation within 72 hours of a named storm.
Authorized callers
Verification number
Ingrid Henry, Bonnie Baker
850-555-0110
6. Changes to the authorized list or the verification number: in writing, 5 business days.
9. Experience. Average time on line for outage reports handled in 2025, answer to release: 71 seconds. Our contact
center in the same storm season: 205 seconds with a live agent, queue time included.
```

## 11\_Helene\_Call\_Intervals.csv

[Open the file](inputs/11_Helene_Call_Intervals.csv) · CSV table, 18 KB

| interval\_start | dialed\_number | attempts | first\_attempts | connected | all\_trunks\_busy | avg\_hold\_s |
|---|---|---|---|---|---|---|
| 2024-09-26 12:00 | 850-555-0142 | 48 | 46 | 48 | 0 | 205 |
| 2024-09-26 12:00 | 800-555-0142 | 13 | 12 | 13 | 0 | 209 |
| 2024-09-26 12:15 | 850-555-0142 | 47 | 45 | 47 | 0 | 200 |
| 2024-09-26 12:15 | 800-555-0142 | 14 | 13 | 14 | 0 | 201 |
| 2024-09-26 12:30 | 850-555-0142 | 49 | 47 | 49 | 0 | 208 |
| 2024-09-26 12:30 | 800-555-0142 | 14 | 13 | 14 | 0 | 212 |
| 2024-09-26 12:45 | 850-555-0142 | 49 | 47 | 49 | 0 | 212 |
| 2024-09-26 12:45 | 800-555-0142 | 13 | 12 | 13 | 0 | 214 |
| 2024-09-26 13:00 | 850-555-0142 | 47 | 45 | 47 | 0 | 211 |
| 2024-09-26 13:00 | 800-555-0142 | 14 | 13 | 14 | 0 | 212 |
| 2024-09-26 13:15 | 850-555-0142 | 47 | 46 | 47 | 0 | 200 |
| 2024-09-26 13:15 | 800-555-0142 | 14 | 13 | 14 | 0 | 198 |
| 2024-09-26 13:30 | 850-555-0142 | 50 | 47 | 50 | 0 | 194 |
| 2024-09-26 13:30 | 800-555-0142 | 14 | 13 | 14 | 0 | 196 |
| 2024-09-26 13:45 | 850-555-0142 | 48 | 46 | 48 | 0 | 206 |
| 2024-09-26 13:45 | 800-555-0142 | 13 | 12 | 13 | 0 | 208 |
| 2024-09-26 14:00 | 850-555-0142 | 47 | 45 | 47 | 0 | 204 |
| 2024-09-26 14:00 | 800-555-0142 | 14 | 13 | 14 | 0 | 205 |
| 2024-09-26 14:15 | 850-555-0142 | 50 | 47 | 50 | 0 | 211 |
| 2024-09-26 14:15 | 800-555-0142 | 13 | 12 | 13 | 0 | 209 |
| 2024-09-26 14:30 | 850-555-0142 | 48 | 46 | 48 | 0 | 206 |
| 2024-09-26 14:30 | 800-555-0142 | 13 | 12 | 13 | 0 | 205 |
| 2024-09-26 14:45 | 850-555-0142 | 49 | 47 | 49 | 0 | 208 |
| 2024-09-26 14:45 | 800-555-0142 | 13 | 12 | 13 | 0 | 209 |
| 2024-09-26 15:00 | 850-555-0142 | 47 | 45 | 47 | 0 | 209 |
| 2024-09-26 15:00 | 800-555-0142 | 13 | 12 | 13 | 0 | 211 |
| 2024-09-26 15:15 | 850-555-0142 | 48 | 46 | 48 | 0 | 206 |
| 2024-09-26 15:15 | 800-555-0142 | 14 | 13 | 14 | 0 | 207 |
| 2024-09-26 15:30 | 850-555-0142 | 49 | 47 | 49 | 0 | 200 |
| 2024-09-26 15:30 | 800-555-0142 | 13 | 12 | 13 | 0 | 201 |
| 2024-09-26 15:45 | 850-555-0142 | 47 | 45 | 47 | 0 | 197 |
| 2024-09-26 15:45 | 800-555-0142 | 14 | 13 | 14 | 0 | 194 |
| 2024-09-26 16:00 | 850-555-0142 | 49 | 48 | 49 | 0 | 202 |
| 2024-09-26 16:00 | 800-555-0142 | 13 | 12 | 13 | 0 | 205 |
| 2024-09-26 16:15 | 850-555-0142 | 48 | 46 | 48 | 0 | 213 |
| 2024-09-26 16:15 | 800-555-0142 | 14 | 13 | 14 | 0 | 211 |
| 2024-09-26 16:30 | 850-555-0142 | 47 | 45 | 47 | 0 | 201 |
| 2024-09-26 16:30 | 800-555-0142 | 14 | 13 | 14 | 0 | 200 |
| 2024-09-26 16:45 | 850-555-0142 | 48 | 46 | 48 | 0 | 199 |
| 2024-09-26 16:45 | 800-555-0142 | 14 | 13 | 14 | 0 | 197 |
| 2024-09-26 17:00 | 850-555-0142 | 49 | 47 | 49 | 0 | 203 |
| 2024-09-26 17:00 | 800-555-0142 | 13 | 12 | 13 | 0 | 205 |
| 2024-09-26 17:15 | 850-555-0142 | 46 | 44 | 46 | 0 | 199 |
| 2024-09-26 17:15 | 800-555-0142 | 13 | 12 | 13 | 0 | 197 |
| 2024-09-26 17:30 | 850-555-0142 | 48 | 47 | 48 | 0 | 208 |
| 2024-09-26 17:30 | 800-555-0142 | 14 | 13 | 14 | 0 | 208 |
| 2024-09-26 17:45 | 850-555-0142 | 47 | 45 | 47 | 0 | 199 |
| 2024-09-26 17:45 | 800-555-0142 | 13 | 12 | 13 | 0 | 195 |
| 2024-09-26 18:00 | 850-555-0142 | 48 | 46 | 48 | 0 | 200 |
| 2024-09-26 18:00 | 800-555-0142 | 13 | 12 | 13 | 0 | 202 |
| 2024-09-26 18:15 | 850-555-0142 | 48 | 46 | 48 | 0 | 202 |
| 2024-09-26 18:15 | 800-555-0142 | 13 | 12 | 13 | 0 | 205 |
| 2024-09-26 18:30 | 850-555-0142 | 49 | 47 | 49 | 0 | 203 |
| 2024-09-26 18:30 | 800-555-0142 | 14 | 13 | 14 | 0 | 206 |
| 2024-09-26 18:45 | 850-555-0142 | 48 | 46 | 48 | 0 | 199 |
| 2024-09-26 18:45 | 800-555-0142 | 14 | 13 | 14 | 0 | 202 |
| 2024-09-26 19:00 | 850-555-0142 | 48 | 47 | 48 | 0 | 212 |
| 2024-09-26 19:00 | 800-555-0142 | 14 | 13 | 14 | 0 | 216 |
| 2024-09-26 19:15 | 850-555-0142 | 46 | 44 | 46 | 0 | 204 |

… (325 more rows in the original file)

## 12\_Improvement\_List\_and\_Crawfordville.eml

[Open the file](inputs/12_Improvement_List_and_Crawfordville.eml) · email, 2 KB

```
From: Zachary Warren <zwarren@ochriverelectric.coop>
To: Natalie Ferguson <nferguson@ochriverelectric.coop>
Cc: Pamela Stone <pstone@ochriverelectric.coop>
Date: Thu, 05 Mar 2026 16:47:00 -0500
Subject: RE: Improvement list for the Committee, and Crawfordville

Natalie,

List below. Lead times are quoted from the purchase order. Purchasing says
it can issue the order the business day after the Committee acts on 14
April. All prices are firm through 30 April.

A. Licensed 11 GHz hop, Quincy to Bloxham, permanent.   $88,400.  24 weeks
(coordination, license, mast work).
B. Low-orbit satellite terminal at Quincy, flat panel on a ground tripod.
Works to 50 mph sustained, stow above that. About 100 Mbps down, 15 up.
$6,800 plus service.  3 weeks.
C. Second propane tank at Sumatra, 500 gal, piped to the existing one.
$14,200 set and filled.  6 weeks.
D. Fixed 12 kW generator and transfer switch at Greensboro.   $41,000.  9
weeks.
E. New fiber entrance at Quincy from a third carrier, own route to
Jacksonville.   $126,000.  30 weeks.
F. Dish alignment tool.   $2,900.  2 weeks. This would sort out the
Greensboro link.

My pick is B. It is cheap, it is quick, and it improves more services than
anything else here. C buys a tank for a site with two RTUs on it, and
Sumatra is already good for 132 hours.

Housekeeping while I have you. I am clearing dead lines off the Gulf Plains
bill. Disconnect orders go in on 30 April for two modem lines at HQ and the
warehouse fax line at Quincy, 850-555-0187. Nobody has sent a fax from there
since 2022.

Diana's note is below. I told her I would pass it on.

Zachary


-----Original Message-----
From: Diana Ellis <dellis@ochriverelectric.coop>
Sent: Wednesday, March 4, 2026 8:12 AM
To: Zachary Warren <zwarren@ochriverelectric.coop>
Cc: Ingrid Henry <ihenry@ochriverelectric.coop>
Subject: Crawfordville this season

Zachary,

The 2023 plan gives us the satellite trailer after a storm and I want to be
sure that stays. In Helene we had 400 people through the lobby in two days
and no way to look up an account. I would like the towable generator here as
well. Our own generator is the only thing between us and a dark lobby, and
Crawfordville has more RTUs than any other tower.

I know others will ask. We are the largest district and I would like it in
writing this year.

Diana Ellis
District Manager, Crawfordville
```
