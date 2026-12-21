# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_SEC-STD-04\_Security\_Risk\_Analysis\_Standard.pdf

[Open the file](inputs/01_SEC-STD-04_Security_Risk_Analysis_Standard.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
SEC-STD-04 rev 3    Security Sensitive
Page 1
Security Risk Analysis Standard
Manzano Sterile Manufacturing, Corporate Security
SEC-STD-04, revision 3. Effective January 12, 2026. Owner: Vikram Ramirez, Director, Corporate Security
1. Purpose and scope
This standard sets the way Manzano expresses and compares security risk. It applies to every risk analysis
done for a Manzano building, for our own use or for a customer. It sets the measures and the limits. The
choice and use of analytical technique is left to the analyst, who must be competent in it.
A risk analysis describes the risk and what drives it, and states the performance that protection would need
to reach. Selecting, designing and pricing measures is later work, done by others from the analysis.
2. Terms
Term
Meaning
Attack frequency, F
Attacks expected per year at the building, whether or not they succeed.
Interruption, PI
Probability that the response stops the adversary's progress before the loss event is complete.
Neutralization, PN
Probability that the response, having interrupted, defeats the adversary.
Effectiveness, PE
PI multiplied by PN.
Success frequency
F multiplied by (1 - PE). Successful losses expected per year.
Loss event
The event named in the Asset Register, as described in the Threat Statement.
3. Analysis
3.1 Scenarios are those in the current Threat Statement for the building.
3.2 Attack frequency is drawn from loss data for comparable operations, related to a suitable measure of
exposure, or from evidence at the site where that is the better guide. The source and the reasoning are
recorded.
3.3 Effectiveness against intrusion is found by timely-detection path analysis, using EASI or an equivalent
method, for the building as it is actually operated. Where path analysis does not fit a scenario, the analyst
says so and states the measure used in its place.
3.4 The following values are adopted and need no further support. Probability of communication to the
responding police, PC: 0.95 for each alarm. Probability of neutralization, PN: 0.90 for Albuquerque Police
Department officers against the adversaries in the Threat Statement. No value is adopted for any other
responder.
3.5 The analyst states which inputs the conclusions are most sensitive to and how confident the reader can be
in them.
4. Consequence classes and tolerable frequency
The Enterprise Risk Committee assigns each loss event to a class. A risk is within tolerance when its success
frequency is no higher than the limit for its class.

--- page 2 of 2 ---
SEC-STD-04 rev 3    Security Sensitive
Page 2
Class
Description
Limit, successful events
per year
A
Death or serious injury to patients, employees or the public as a direct result
0.0001
B
Loss above $10 million, or more than 100,000 dosage units of Schedule II
product
0.001
C
Loss of $1 million to $10 million, or any reportable loss of controlled
substances
0.02
D
Loss below $1 million with no harm to people
0.2
5. Priority
Scenarios are ranked by the ratio of success frequency to the limit for the class. A ratio of 1 is at the limit.
Expected annual loss in dollars is reported beside the ratio for information. The analyst may depart from the
ranking and explains why when doing so.
6. Records and release
The analysis is recorded in a written report and a calculation workbook. The workbook shows the source of
every input and can be recalculated. Reports are marked Security Sensitive. The Director, Corporate
Security approves release outside the company.
Revision history
Rev
Date
Change
1
04/2018
First issue
2
02/2022
Five-by-five matrix withdrawn
3
01/12/2026
Frequency limits adopted. Classes assigned by Enterprise Risk Committee
```

## 02\_Threat\_Statement\_B4\_2026.docx

[Open the file](inputs/02_Threat_Statement_B4_2026.docx) · Word document, 38 KB

Manzano Sterile Manufacturing, Albuquerque. Issued September 14, 2026 by Vikram Ramirez, Director, Corporate Security. Valid for twelve months.

#### Building and setting

Building 4 is dedicated to Larkmoor Hospital Products. It fills, packs, stores and ships Schedule II injectables and a refrigerated oncology biologic. Manzano employs about 1,240 people on the campus, 212 of them in Building 4. Production runs in two shifts from 05:00 Monday to 22:00 Friday. The building is closed from 22:00 to 05:00 on weeknights, and from 22:00 Friday to 05:00 Monday. It is also closed on company holidays.

The vault is closed and alarmed whenever Building 4 is closed. The truck yard is in use from 06:00 to 22:00 on production days. Sealed trailers may stand in the yard at any hour.

#### Scenarios

| **No.** | **Loss event**                                                     | **Adversary**                             | **How it is expected to happen**                                                                                                                                                                                                            |
|---------|--------------------------------------------------------------------|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S1      | Bulk theft of Schedule II product from the vault, 4-118 and 4-118A | Crew of three, outsiders                  | Intrusion while the building is closed. Crew arrives by van on the service road, crosses the fence on foot, breaches the building and vault, loads duffels and leaves the same way. The theft is complete when product is off the property. |
| S2      | Repeated diversion of Schedule II product in small quantities      | One employee with authorized vault access | Removal in the course of normal work, over weeks or months, with records adjusted or left to explain themselves.                                                                                                                            |
| S3      | Theft of a loaded trailer from the yard                            | Crew of two with a road tractor           | Entry through G-2 outside dock hours. Crew couples to a staged trailer and drives out through G-2. The theft is complete when the trailer is off the property.                                                                              |
| S4      | Tampering with the oncology biologic in cold room 4-131            | Lone intruder                             | Covert entry through the dock side while the building is closed. Intruder opens cases, adulterates or substitutes product, recloses the cases and leaves. The aim is that nobody notices.                                                   |

#### Capability

| **Tool set** | **Contents**                                                                            |
|--------------|-----------------------------------------------------------------------------------------|
| T1           | Hand tools that fit in a small bag: pry bar, bolt cutter, screwdrivers, knife           |
| T2           | Everything in T1, and battery grinder, hydraulic spreader, sledge and demolition hammer |

The S1 crew carries T2. The S3 crew carries bolt cutters and a battery grinder. The S4 intruder carries T1. None is expected to be armed or to seek a confrontation.

All outside adversaries should be assumed to have watched the site and to have a fair working knowledge of the building. The layout is known to many former contractors, and permit drawings for the 2019 work are public record.

#### Regional picture

Pharmaceutical burglary crews operating between Phoenix, Albuquerque and El Paso favor weekends and holidays. Two Bernalillo County distributors outside the pharmaceutical trade reported trailer thefts in the first half of 2026. Law enforcement liaison has reported no specific threat against Manzano or Larkmoor.

Corporate Security has no record of product tampering by an intruder at a manufacturer or distributor in the United States reported through the loss exchange. The scenario is retained because of its consequence.

#### Outside this statement

- Tampering by employees with routine access to 4-131, which is covered by the quality risk program, PQ-07.

- Loss in transit after the trailer leaves the property, which is the carrier's responsibility.

- Armed robbery during production hours, which is covered by the campus violence prevention plan.

- Cyber attack.

## 03\_B4-SEC-101\_Security\_Plan.pdf

[Open the file](inputs/03_B4-SEC-101_Security_Plan.pdf) · PDF, 12 KB

```
SERVICE ROAD (UNLIT)
PUBLIC ROAD
G-2  20' SLIDE GATE
W1
W1
W1
W1
W4
W5
W5
W4
W4
W2
W2
W2
W3
W4
W4
4-140
SHIPPING DOCK
4-130
COLD STAGING
4-131
COLD ROOM 2-8 C
4-117
MECHANICAL
4-118A
VAULT EXT. (2019)
4-118
CII VAULT (2011)
4-120
PACKAGING HALL
4-110
FILLING SUITE
4-101
LOBBY / GOWNING
CORRIDOR C1
STOR
SHAFT
D-12
D-07
D-01
D-21
D-18
D-30
D-31
DK-1
DK-2
DK-3
DC-12
DC-07
DC-01
DC-21 (OOS)
DC-18
SV-1
SV-2
VM-2
VM-1
PM-1
PM-2
TC-31 (BAS)
F
FZ-1
F
FZ-2
F
FZ-3
F
FZ-4
GC-2
C-11
C-12
C-13
C-14
C-15
C-16
C-17
C-01
C-07
C-18
C-19
C-20
C-21
C-22
T1
T2
T3
T4
T5
LOADED TRAILER ROW
TRUCK YARD
LANDSCAPE
FIRE LANE
80'-0"
240'-0"
90'-0"
140'-0"
480'-0"
60'-0"
150'-0"
WALL TYPES
W1
6" precast tilt-up panel
W2
8" reinforced concrete, #4 @ 6" o.c. each way
W3
8" CMU, hollow, ungrouted. Existing, retained
under PR-19-044
W4
5/8" GWB both sides, 3-5/8" metal stud
W5
Insulated metal panel, 4"
SYMBOLS
Door or gate contact
Passive infrared
Seismic
F
Fence vibration zone
Fixed camera
(OOS) out of service    (BAS) building automation
NOTES
1. Dimensions are to face of wall. Do not scale rooms.
2. Roof over 4-118 and 4-118A is 8" reinforced concrete slab.
3. 4-118A was built out from former parts store 4-119
    under PR-19-044 (2019). Opening between 4-118 and
    4-118A is 4'-0" wide with wire gate.
4. Equipment in 4-117 is 3'-6" clear of all walls.
5. Intercoms, card readers and lighting are on B4-SEC-102.
6. SOC is in Building 1. Campus Gate 1 is 1,900 ft east.
7. Service road is outside the property line.
8. Sensor details: see B4 sensor schedule.
REVISIONS
A
03/14/2011
Record drawing
B
11/22/2019
Vault extension, PR-19-044
C
06/30/2022
Cold room 4-131, TC-31
D
02/11/2025
Camera renumbering
E
08/19/2025
DC-21 noted out of service
N
0
20
40
60
80
SCALE IN FEET     1" = 20'-0"  (34 x 22)
MANZANO STERILE MANUFACTURING
Albuquerque, New Mexico
BUILDING 4, GROUND FLOOR SECURITY PLAN
Drawn: B4 Facilities Engineering      Checked: D. Esposito
Sheet
B4-SEC-101
Rev
E
Date
08/19/2025
SECURITY SENSITIVE. Release outside the company requires approval of the Director, Corporate Security.
```

## 04\_B4\_Barrier\_and\_Sensor\_Schedule.xlsx

[Open the file](inputs/04_B4_Barrier_and_Sensor_Schedule.xlsx) · Excel workbook, 18 KB

**Sheet: Openings**

| Building 4 - openings schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev 11, 09/08/2026. Maintained by B4 Facilities Engineering. Read with drawing B4-SEC-101. |   |   |   |   |   |   |
| Tag | Location | From / To | Construction | Lock / hardware | Security points | Remarks |
| D-01 | South wall, lobby | Exterior / 4-101 | Aluminum storefront, laminated glass | Card reader R-01, maglock | DC-01 |   |
| D-07 | East wall, corridor C1 | Exterior / C1 | 18 ga hollow metal, 16 ga frame | Card reader R-07, mortise | DC-07 |   |
| D-12 | North wall, mechanical | Exterior / 4-117 | 18 ga hollow metal, 16 ga frame | Key, mortise, latch guard | DC-12 | In service. Closer replaced 05/2026 |
| D-18 | Corridor C1 | C1 / 4-118 | Vault door and frame unit, Group 1R lock | Combination + card reader R-18; day gate | DC-18, SV-1 | Mfr label and 2011 inspection letter: 30 man-minutes surreptitious entry, 10 man-minutes forced entry |
| D-21 | West wall, dock | Exterior / 4-140 | 18 ga hollow metal, 16 ga frame | Card reader R-21, mortise | (DC-21) | DC-21 out of service since 07/2025, WO 25-1187 open |
| D-30 | Dock / staging | 4-140 / 4-130 | Insulated traffic door | None |   |   |
| D-31 | Cold staging | 4-130 / 4-131 | Insulated sliding cold-room door | Card reader R-31, magnetic | (TC-31) | TC-31 door switch reports to building automation for temperature only |
| DK-1 to DK-3 | West wall, dock | Exterior / 4-140 | 24 ga insulated roll-up | Slide bolts, inside | DK-1, DK-2, DK-3 |   |
| G-2 | South fence line | Public road / truck yard | 20 ft chain-link slide gate | Chain and padlock nights and weekends | GC-2 | Unstaffed outside dock hours |

**Sheet: Delay Library**

| Barrier delay and task times, B4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Means only. No spread was recorded in the trials; use a standard deviation of 30% of the mean. Tool sets are defined in the Threat Statement. |   |   |   |   |   |
| D-18 has not been timed. See its rating on the Openings sheet. |   |   |   |   |   |
| Ref | Element or task | Crew | Tool set | Mean time (s) | Basis |
| BT-01 | Chain-link fence, 8 ft with outriggers: cut and pass through | 1-3 | T1 or T2 | 10 | Field trial 2022 |
| BT-02 | 18 ga hollow metal door, keyed or reader-controlled mortise lock | 1 | T1 | 45 | Field trial 2022 |
| BT-03 | 18 ga hollow metal door with mortise lock and latch guard (D-12) | 3 | T2 | 30 | Field trial 2022 |
| BT-04 | 18 ga hollow metal door, reader-controlled mortise (D-07) | 3 | T2 | 40 | Field trial 2022 |
| BT-05 | 18 ga hollow metal door, reader-controlled mortise (D-21) | 3 | T2 | 30 | Field trial 2022 |
| BT-06 | 24 ga roll-up door from outside | 3 | T2 | 45 | Engineering estimate |
| BT-07 | Laminated storefront | 3 | T2 | 35 | Engineering estimate |
| BT-08 | 6 in. precast tilt-up panel, crawl-through opening | 3 | T2 | 420 | Published data, adjusted |
| BT-09 | 8 in. reinforced concrete, #4 at 6 in. each way, crawl-through opening | 3 | T2 | 900 | Published data, adjusted |
| BT-10 | 8 in. hollow CMU, ungrouted, crawl-through opening | 3 | T2 | 150 | Wall panel trial 03/2023 |
| BT-11 | 5/8 in. gypsum board on metal stud | 3 | T2 | 25 | Engineering estimate |
| BT-12 | Insulated metal cold-room panel | 1 | T1 | 90 | Engineering estimate |
| BT-13 | Cold-room sliding door, magnetic lock (D-31) | 1 | T1 | 20 | Field trial 2022 |
| BT-14 | Chain and padlock, G-2, then roll gate | 2 | T2 | 15 | Field trial 2022 |
| TT-01 | Movement on foot, tools in hand |   |   |   | 8 ft per second |
| TT-02 | Vault: open wire cages, load duffels | 3 | T2 | 300 | Tabletop with CS staff 2025 |
| TT-03 | Withdraw from vault with load, to vehicle and off the property | 3 |   | 90 | Tabletop 2025 |
| TT-04 | Cold room: select pallet, open cases, tamper with product, reclose | 1 | T1 | 180 | Tabletop with QA 2025 |
| TT-05 | Couple tractor to staged trailer, raise landing gear, connect air | 2 |   | 150 | Timed, yard staff 2025 |
| TT-06 | Drive from G-2 to trailer row | 2 |   | 20 | Timed 2025 |
| TT-07 | Drive from trailer row out through G-2 | 2 |   | 30 | Timed 2025 |

**Sheet: Sensors**

| B4 sensor schedule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Contacts alarm when the leaf moves. PIR and seismic alarm on entry to, or attack on, the covered space. |   |   |   |   |   |   |   |
| Point | Type | Location | Coverage | Reports to | Armed | Camera | Status |
| FZ-1 | Fence vibration | North fence | Full run | SOC | 24 h | C-11, C-12 | In service |
| FZ-2 | Fence vibration | East fence | Full run | SOC | 24 h | C-13 | In service |
| FZ-3 | Fence vibration | South fence | Full run except G-2 | SOC | 24 h | C-14, C-15 | In service |
| FZ-4 | Fence vibration | West fence | Full run | SOC | 24 h | C-16, C-17 | In service |
| GC-2 | Magnetic contact | Gate G-2 | Gate leaf | SOC | Outside dock hours | C-15 | In service |
| DC-01 | Magnetic contact | D-01 | Door leaf | SOC | 24 h | C-01 | In service |
| DC-07 | Balanced magnetic contact | D-07 | Door leaf | SOC | 24 h | C-07 | In service |
| DC-12 | Balanced magnetic contact | D-12 | Door leaf | SOC | 24 h | C-12 | In service |
| DC-18 | Balanced magnetic contact | D-18 | Door leaf | SOC | When vault closed | C-18 | In service |
| DC-21 | Magnetic contact | D-21 | Door leaf | SOC | - | C-21 | Out of service |
| DK-1 to DK-3 | Magnetic contact | Dock doors | Door leaf | SOC | Outside dock hours | C-21, C-22 | In service |
| PM-1 | Passive infrared | 4-140 dock | Dock floor, D-21 to D-30 | SOC | When B4 closed | C-22 | In service |
| PM-2 | Passive infrared | Corridor C1 | Full length | SOC | When B4 closed | C-07, C-18 | In service |
| VM-1 | Passive infrared | 4-118 | Room interior | SOC | When vault closed | C-19 | In service |
| VM-2 | Passive infrared | 4-118A | Room interior | SOC | When vault closed | C-20 | In service |
| SV-1 | Seismic | D-18 | Door and frame | SOC | When vault closed | C-18 | In service |
| SV-2 | Seismic | 4-118 | East, west and south walls of 4-118 (2011 shell) | SOC | When vault closed | C-19 | In service |
| TC-31 | Door switch | D-31 | Door leaf | Building automation | - | none | In service |

**Sheet: Perf Tests 2026Q3**

| Sensor performance tests, July to September 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Conducted by Corporate Security under program SEC-PT-02. SOC not told in advance of unannounced tests. |   |   |   |   |   |
| Test no. | Start | Point | Method | Sensor result | Remark |
| PT-26-301 | 2026-07-01 09:11 | DC-12 | Door opening, unannounced | PASS | Alarm at head end |
| PT-26-302 | 2026-07-01 10:49 | DC-12 | Door opening, unannounced | PASS | Alarm at head end |
| PT-26-303 | 2026-07-01 13:05 | DC-12 | Door opening, unannounced | PASS | Alarm at head end |
| PT-26-304 | 2026-07-02 01:15 | VM-1 | Remote heat target in room, no entry | FAIL | No alarm received |
| PT-26-305 | 2026-07-04 03:01 | GC-2 | Gate opening, unannounced | PASS | Alarm at head end |
| PT-26-306 | 2026-07-04 08:48 | DC-07 | Door opening, unannounced | PASS | Alarm at head end |
| PT-26-307 | 2026-07-04 13:16 | PM-1 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-308 | 2026-07-04 15:48 | GC-2 | Gate opening, unannounced | PASS | Alarm at head end |
| PT-26-309 | 2026-07-04 19:43 | PM-1 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-310 | 2026-07-05 01:46 | VM-1 | Remote heat target in room, no entry | PASS | Alarm at head end |
| PT-26-311 | 2026-07-05 03:21 | FZ-1 | Climb / cut simulation, unannounced | PASS | Alarm at head end |
| PT-26-312 | 2026-07-05 04:47 | VM-1 | Remote heat target in room, no entry | PASS | Alarm at head end |
| PT-26-313 | 2026-07-05 05:50 | GC-2 | Gate opening, unannounced | PASS | Alarm at head end |
| PT-26-314 | 2026-07-05 09:34 | FZ-3 | Climb / cut simulation, unannounced | PASS | Alarm at head end |
| PT-26-315 | 2026-07-05 12:36 | FZ-3 | Climb / cut simulation, unannounced | PASS | Alarm at head end |
| PT-26-316 | 2026-07-05 15:39 | PM-1 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-317 | 2026-07-05 20:16 | DC-07 | Door opening, unannounced | PASS | Alarm at head end |
| PT-26-318 | 2026-07-05 22:04 | VM-1 | Remote heat target in room, no entry | PASS | Alarm at head end |
| PT-26-319 | 2026-07-07 04:40 | VM-2 | Remote heat target in room, no entry | PASS | Alarm at head end |
| PT-26-320 | 2026-07-08 02:26 | PM-1 | Walk test, unannounced | FAIL | No alarm received |
| PT-26-321 | 2026-07-08 04:30 | VM-1 | Remote heat target in room, no entry | PASS | Alarm at head end |
| PT-26-322 | 2026-07-08 04:53 | FZ-4 | Climb / cut simulation, unannounced | PASS | Alarm at head end |
| PT-26-323 | 2026-07-09 00:25 | PM-1 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-324 | 2026-07-09 01:31 | SV-1 | Impact tool on outer door face | PASS | Alarm at head end |
| PT-26-325 | 2026-07-09 03:09 | FZ-2 | Climb / cut simulation, unannounced | PASS | Alarm at head end |
| PT-26-326 | 2026-07-10 23:38 | PM-2 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-327 | 2026-07-11 00:02 | FZ-2 | Climb / cut simulation, unannounced | PASS | Alarm at head end |
| PT-26-328 | 2026-07-11 04:48 | VM-1 | Remote heat target in room, no entry | PASS | Alarm at head end |
| PT-26-329 | 2026-07-11 10:37 | DC-07 | Door opening, unannounced | PASS | Alarm at head end |
| PT-26-330 | 2026-07-11 17:50 | GC-2 | Gate opening, unannounced | PASS | Alarm at head end |
| PT-26-331 | 2026-07-11 17:50 | VM-2 | Remote heat target in room, no entry | FAIL | No alarm received |
| PT-26-332 | 2026-07-11 23:54 | FZ-1 | Climb / cut simulation, unannounced | PASS | Alarm at head end |
| PT-26-333 | 2026-07-12 02:14 | GC-2 | Gate opening, unannounced | PASS | Alarm at head end |
| PT-26-334 | 2026-07-12 04:10 | PM-1 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-335 | 2026-07-13 01:17 | SV-1 | Impact tool on outer door face | PASS | Alarm at head end |
| PT-26-336 | 2026-07-13 01:29 | VM-2 | Remote heat target in room, no entry | PASS | Alarm at head end |
| PT-26-337 | 2026-07-13 03:42 | PM-2 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-338 | 2026-07-14 00:46 | DC-07 | Door opening, unannounced | PASS | Alarm at head end |
| PT-26-339 | 2026-07-14 23:03 | PM-2 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-340 | 2026-07-15 03:04 | PM-1 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-341 | 2026-07-15 12:31 | DC-12 | Door opening, unannounced | PASS | Alarm at head end |
| PT-26-342 | 2026-07-15 13:10 | DC-12 | Door opening, unannounced | PASS | Alarm at head end |
| PT-26-343 | 2026-07-16 04:40 | VM-2 | Remote heat target in room, no entry | PASS | Alarm at head end |
| PT-26-344 | 2026-07-16 23:01 | VM-1 | Remote heat target in room, no entry | PASS | Alarm at head end |
| PT-26-345 | 2026-07-18 07:36 | DC-07 | Door opening, unannounced | FAIL | No alarm received |
| PT-26-346 | 2026-07-18 07:51 | PM-2 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-347 | 2026-07-18 10:08 | PM-2 | Walk test, unannounced | FAIL | No alarm received |
| PT-26-348 | 2026-07-18 12:45 | SV-1 | Impact tool on outer door face | PASS | Alarm at head end |
| PT-26-349 | 2026-07-18 13:45 | GC-2 | Gate opening, unannounced | FAIL | No alarm received |
| PT-26-350 | 2026-07-18 19:56 | PM-2 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-351 | 2026-07-19 00:15 | FZ-3 | Climb / cut simulation, unannounced | PASS | Alarm at head end |
| PT-26-352 | 2026-07-19 05:41 | SV-1 | Impact tool on outer door face | PASS | Alarm at head end |
| PT-26-353 | 2026-07-19 20:38 | SV-1 | Impact tool on outer door face | PASS | Alarm at head end |
| PT-26-354 | 2026-07-22 23:31 | PM-1 | Walk test, unannounced | PASS | Alarm at head end |
| PT-26-355 | 2026-07-23 01:21 | FZ-2 | Climb / cut simulation, unannounced | FAIL | No alarm received |
| PT-26-356 | 2026-07-23 23:50 | PM-1 | Walk test, unannounced | FAIL | No alarm received |
| PT-26-357 | 2026-07-25 02:12 | PM-2 | Walk test, unannounced | PASS | Alarm at head end |

… (148 more rows in the original file)

## 05\_SOC\_Alarm\_Export\_B4\_2026Q3.csv

[Open the file](inputs/05_SOC_Alarm_Export_B4_2026Q3.csv) · CSV table, 640 KB

| EventID | EventTime | Point | PointDescription | EventType | AckTime | Operator | VideoCallUp | Disposition | DispositionTime | Comment |
|---|---|---|---|---|---|---|---|---|---|---|
| 8841207 | 07/01/2026 00:30:06 | FZ-4 | Fence vib zone 4 - west | ALARM | 07/01/2026 00:30:37 | OP-07 | Y | Fabric rattle | 07/01/2026 00:31:06 |   |
| 8841210 | 07/01/2026 01:30:00 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 01:30:04 | OP-03 | N | BULK ACK | 07/01/2026 01:30:04 |   |
| 8841213 | 07/01/2026 01:47:18 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 01:47:40 | OP-03 | Y | Wind/debris | 07/01/2026 01:47:56 |   |
| 8841216 | 07/01/2026 04:36:08 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 04:36:14 | OP-07 | N | BULK ACK | 07/01/2026 04:36:14 |   |
| 8841219 | 07/01/2026 05:57:11 | DC-12 | Contact D-12 mech rm ext door | ALARM | 07/01/2026 05:57:25 | OP-02 | Y | No cause seen | 07/01/2026 05:57:43 |   |
| 8841222 | 07/01/2026 06:28:10 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 06:28:16 | OP-02 | N | BULK ACK | 07/01/2026 06:28:16 |   |
| 8841225 | 07/01/2026 06:37:25 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 06:37:28 | OP-02 | N | BULK ACK | 07/01/2026 06:37:28 |   |
| 8841228 | 07/01/2026 07:02:00 | FZ-3 | Fence vib zone 3 - south | ALARM | 07/01/2026 07:02:04 | OP-04 | N | BULK ACK | 07/01/2026 07:02:04 |   |
| 8841231 | 07/01/2026 07:24:12 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 07:24:39 | OP-01 | Y | No cause seen | 07/01/2026 07:24:57 |   |
| 8841234 | 07/01/2026 07:27:43 | DC-12 | Contact D-12 mech rm ext door | ALARM | 07/01/2026 07:28:30 | OP-01 | Y | No cause seen | 07/01/2026 07:28:56 |   |
| 8841237 | 07/01/2026 08:35:33 | FZ-4 | Fence vib zone 4 - west | ALARM | 07/01/2026 08:35:57 | OP-02 | Y | Wind/debris | 07/01/2026 08:36:25 |   |
| 8841240 | 07/01/2026 08:56:16 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 08:56:34 | OP-01 | Y | Fabric rattle | 07/01/2026 08:56:45 |   |
| 8841243 | 07/01/2026 09:11:17 | DC-12 | Contact D-12 mech rm ext door | ALARM | 07/01/2026 09:11:43 | OP-01 | Y | Person seen - escalated | 07/01/2026 09:11:58 | Closed, SEC drill |
| 8841246 | 07/01/2026 09:26:01 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 09:26:25 | OP-02 | Y | Animal | 07/01/2026 09:26:34 |   |
| 8841249 | 07/01/2026 10:23:30 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 10:23:32 | OP-02 | N | BULK ACK | 07/01/2026 10:23:32 |   |
| 8841252 | 07/01/2026 10:25:49 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 10:25:53 | OP-01 | N | BULK ACK | 07/01/2026 10:25:53 |   |
| 8841255 | 07/01/2026 10:27:31 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 10:28:01 | OP-02 | Y | Animal | 07/01/2026 10:28:18 |   |
| 8841258 | 07/01/2026 10:49:54 | DC-12 | Contact D-12 mech rm ext door | ALARM | 07/01/2026 10:50:28 | OP-02 | Y | Person seen - escalated | 07/01/2026 10:51:10 | Closed, SEC drill |
| 8841261 | 07/01/2026 11:13:31 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 11:13:37 | OP-01 | N | BULK ACK | 07/01/2026 11:13:37 |   |
| 8841264 | 07/01/2026 11:50:14 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 11:50:19 | OP-04 | N | BULK ACK | 07/01/2026 11:50:19 |   |
| 8841267 | 07/01/2026 13:05:46 | DC-12 | Contact D-12 mech rm ext door | ALARM | 07/01/2026 13:06:08 | OP-04 | Y | Person seen - escalated | 07/01/2026 13:06:15 | Closed, SEC drill |
| 8841270 | 07/01/2026 13:35:59 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 13:36:04 | OP-04 | N | BULK ACK | 07/01/2026 13:36:04 |   |
| 8841273 | 07/01/2026 13:57:42 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 13:57:47 | OP-01 | N | BULK ACK | 07/01/2026 13:57:47 |   |
| 8841276 | 07/01/2026 14:02:26 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 14:02:29 | OP-02 | N | BULK ACK | 07/01/2026 14:02:29 |   |
| 8841279 | 07/01/2026 14:22:56 | GC-2 | Contact Gate G-2 | ALARM | 07/01/2026 14:23:19 | OP-02 | Y | Door not latched | 07/01/2026 14:23:32 |   |
| 8841282 | 07/01/2026 15:15:30 | FZ-4 | Fence vib zone 4 - west | ALARM | 07/01/2026 15:15:54 | OP-02 | Y | No cause seen | 07/01/2026 15:16:10 |   |
| 8841285 | 07/01/2026 15:28:14 | DC-01 | Contact D-01 lobby | ALARM | 07/01/2026 15:28:37 | OP-01 | Y | Cleaning crew | 07/01/2026 15:28:52 |   |
| 8841288 | 07/01/2026 15:48:05 | FZ-3 | Fence vib zone 3 - south | ALARM | 07/01/2026 15:48:11 | OP-01 | N | BULK ACK | 07/01/2026 15:48:11 |   |
| 8841291 | 07/01/2026 16:09:29 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 16:09:33 | OP-04 | Y | No cause seen | 07/01/2026 16:09:39 |   |
| 8841294 | 07/01/2026 16:24:25 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 16:24:44 | OP-02 | Y | No cause seen | 07/01/2026 16:25:07 |   |
| 8841297 | 07/01/2026 17:23:16 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 17:23:19 | OP-01 | N | BULK ACK | 07/01/2026 17:23:19 |   |
| 8841300 | 07/01/2026 17:26:55 | FZ-3 | Fence vib zone 3 - south | ALARM | 07/01/2026 17:27:15 | OP-04 | Y | Animal | 07/01/2026 17:27:27 |   |
| 8841303 | 07/01/2026 18:12:46 | FZ-4 | Fence vib zone 4 - west | ALARM | 07/01/2026 18:12:48 | OP-02 | N | BULK ACK | 07/01/2026 18:12:48 |   |
| 8841306 | 07/01/2026 18:48:05 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 18:48:31 | OP-02 | Y | Animal | 07/01/2026 18:49:01 |   |
| 8841309 | 07/01/2026 18:56:31 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 18:56:37 | OP-01 | N | BULK ACK | 07/01/2026 18:56:37 |   |
| 8841312 | 07/01/2026 20:01:06 | FZ-3 | Fence vib zone 3 - south | ALARM | 07/01/2026 20:01:11 | OP-01 | N | BULK ACK | 07/01/2026 20:01:11 |   |
| 8841315 | 07/01/2026 20:01:26 | FZ-3 | Fence vib zone 3 - south | ALARM | 07/01/2026 20:01:32 | OP-04 | N | BULK ACK | 07/01/2026 20:01:32 |   |
| 8841318 | 07/01/2026 20:22:37 | DC-12 | Contact D-12 mech rm ext door | ALARM | 07/01/2026 20:23:06 | OP-02 | Y | Door not latched | 07/01/2026 20:23:29 |   |
| 8841321 | 07/01/2026 20:55:07 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 20:55:12 | OP-04 | N | BULK ACK | 07/01/2026 20:55:12 |   |
| 8841324 | 07/01/2026 20:56:06 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 20:56:12 | OP-01 | N | BULK ACK | 07/01/2026 20:56:12 |   |
| 8841327 | 07/01/2026 21:13:45 | FZ-3 | Fence vib zone 3 - south | ALARM | 07/01/2026 21:14:16 | OP-02 | Y | Wind/debris | 07/01/2026 21:14:40 |   |
| 8841330 | 07/01/2026 21:53:34 | FZ-4 | Fence vib zone 4 - west | ALARM | 07/01/2026 21:53:57 | OP-04 | Y | Fabric rattle | 07/01/2026 21:54:23 |   |
| 8841333 | 07/01/2026 21:59:14 | FZ-3 | Fence vib zone 3 - south | ALARM | 07/01/2026 21:59:44 | OP-02 | Y | Wind/debris | 07/01/2026 21:59:55 |   |
| 8841336 | 07/01/2026 22:07:52 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 22:07:57 | OP-03 | N | BULK ACK | 07/01/2026 22:07:57 |   |
| 8841339 | 07/01/2026 22:43:52 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/01/2026 22:44:11 | OP-03 | Y | Wind/debris | 07/01/2026 22:44:23 |   |
| 8841342 | 07/01/2026 22:44:41 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/01/2026 22:45:25 | OP-07 | Y | Animal | 07/01/2026 22:45:42 |   |
| 8841345 | 07/02/2026 00:11:01 | PM-2 | PIR corridor C1 | ALARM | 07/02/2026 00:11:34 | OP-07 | Y | No cause seen | 07/02/2026 00:11:49 |   |
| 8841348 | 07/02/2026 01:37:55 | FZ-3 | Fence vib zone 3 - south | ALARM | 07/02/2026 01:38:01 | OP-03 | N | BULK ACK | 07/02/2026 01:38:01 |   |
| 8841351 | 07/02/2026 02:16:21 | FZ-3 | Fence vib zone 3 - south | ALARM | 07/02/2026 02:16:27 | OP-03 | N | BULK ACK | 07/02/2026 02:16:27 |   |
| 8841354 | 07/02/2026 03:34:35 | DC-12 | Contact D-12 mech rm ext door | ALARM | 07/02/2026 03:34:41 | OP-03 | N | Ack - no action | 07/02/2026 03:34:41 |   |
| 8841357 | 07/02/2026 05:01:38 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/02/2026 05:01:42 | OP-02 | N | BULK ACK | 07/02/2026 05:01:42 |   |
| 8841360 | 07/02/2026 05:14:51 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/02/2026 05:15:14 | OP-04 | Y | Fabric rattle | 07/02/2026 05:15:30 |   |
| 8841363 | 07/02/2026 06:04:51 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/02/2026 06:05:12 | OP-04 | Y | No cause seen | 07/02/2026 06:05:30 |   |
| 8841366 | 07/02/2026 06:36:15 | DK-2 | Contact dock door DK-2 | TROUBLE |   | SYSTEM |   | Comm restored |   |   |
| 8841369 | 07/02/2026 07:11:04 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/02/2026 07:11:28 | OP-01 | Y | Animal | 07/02/2026 07:11:38 |   |
| 8841372 | 07/02/2026 08:28:31 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/02/2026 08:28:33 | OP-01 | N | BULK ACK | 07/02/2026 08:28:33 |   |
| 8841375 | 07/02/2026 08:44:43 | FZ-2 | Fence vib zone 2 - east | ALARM | 07/02/2026 08:44:49 | OP-04 | N | BULK ACK | 07/02/2026 08:44:49 |   |
| 8841378 | 07/02/2026 08:54:23 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/02/2026 08:54:47 | OP-04 | Y | Animal | 07/02/2026 08:55:03 |   |
| 8841381 | 07/02/2026 09:25:28 | FZ-1 | Fence vib zone 1 - north | ALARM | 07/02/2026 09:25:33 | OP-04 | N | BULK ACK | 07/02/2026 09:25:33 |   |

… (5,217 more rows in the original file)

## 06\_Response\_Data\_B4.xlsx

[Open the file](inputs/06_Response_Data_B4.xlsx) · Excel workbook, 14 KB

**Sheet: SOC Officer Drills**

| Contract officer response drills, Building 4 |   |   |   |   |
|---|---|---|---|---|
| Volcano Vista Protective Services, site 114 |   |   |   |   |
| Drill | Date and time | Start point | Elapsed, dispatch to B4 (s) | Officer arrived at |
| GD-01 | 2025-10-09 03:26 | SOC | 233 | D-01 |
| GD-02 | 2025-10-17 00:03 | Gate 1 post | 176 | D-21 |
| GD-03 | 2025-10-23 13:44 | SOC | 207 | D-12 |
| GD-04 | 2025-11-01 05:34 | SOC | 232 | D-12 |
| GD-05 | 2025-11-11 22:35 | Bldg 2 patrol | 178 | D-12 |
| GD-06 | 2026-01-03 06:41 | Gate 1 post | 240 | D-21 |
| GD-07 | 2026-01-09 22:14 | SOC | 254 | D-21 |
| GD-08 | 2026-01-17 14:25 | Bldg 2 patrol | 221 | D-21 |
| GD-09 | 2026-03-11 13:06 | SOC | 202 | D-07 |
| GD-10 | 2026-03-12 21:52 | Bldg 2 patrol | 297 | D-07 |
| GD-11 | 2026-03-18 23:21 | SOC | 221 | D-01 |
| GD-12 | 2026-03-21 05:01 | SOC | 219 | D-21 |
| GD-13 | 2026-03-24 16:21 | Gate 1 post | 175 | D-07 |
| GD-14 | 2026-03-27 13:09 | Bldg 2 patrol | 234 | D-21 |
| GD-15 | 2026-04-25 21:50 | Gate 1 post | 176 | D-12 |
| GD-16 | 2026-05-03 05:45 | Gate 1 post | 156 | D-21 |
| GD-17 | 2026-05-06 19:05 | SOC | 224 | D-12 |
| GD-18 | 2026-07-10 20:51 | Gate 1 post | 149 | D-12 |
| GD-19 | 2026-07-21 15:22 | Gate 1 post | 143 | D-12 |
| GD-20 | 2026-08-15 19:32 | SOC | 151 | D-21 |
| GD-21 | 2026-08-18 19:11 | SOC | 271 | D-07 |
| GD-22 | 2026-09-06 12:28 | Bldg 2 patrol | 185 | D-07 |
| GD-23 | 2026-09-23 05:12 | Bldg 2 patrol | 201 | D-01 |
| GD-24 | 2026-09-25 00:15 | SOC | 176 | D-21 |

**Sheet: Notification Tests**

| SOC notification tests, operator disposition to police dispatch answering |   |   |
|---|---|---|
| Run with Emergency Communications on the test line |   |   |
| Test | Date and time | Disposition to call answered by APD dispatch (s) |
| NT-01 | 2026-02-01 03:24 | 35 |
| NT-02 | 2026-02-01 20:24 | 27 |
| NT-03 | 2026-02-10 01:43 | 42 |
| NT-04 | 2026-02-12 00:35 | 44 |
| NT-05 | 2026-02-17 01:49 | 38 |
| NT-06 | 2026-03-21 05:40 | 45 |
| NT-07 | 2026-04-18 23:08 | 21 |
| NT-08 | 2026-07-05 21:55 | 41 |
| NT-09 | 2026-08-08 00:32 | 32 |
| NT-10 | 2026-08-16 17:23 | 32 |
| NT-11 | 2026-09-05 12:28 | 23 |
| NT-12 | 2026-09-16 02:50 | 41 |

**Sheet: Joint Exercises**

| APD joint exercises, Building 4 |   |   |   |   |
|---|---|---|---|---|
| Responding units are met at Gate 1 by the escort vehicle |   |   |   |   |
| Exercise | Date and time | APD units | Gate 1 to B4 point of entry, with escort (s) | Entry used |
| JX-1 | 2025-03-15 23:10 | 2 | 98 | D-07 |
| JX-2 | 2025-06-21 01:30 | 2 | 70 | D-12 |
| JX-3 | 2025-11-08 22:45 | 3 | 73 | D-21 |
| JX-4 | 2026-02-21 02:05 | 2 | 75 | D-12 |
| JX-5 | 2026-05-16 23:20 | 2 | 107 | D-07 |
| JX-6 | 2026-08-22 00:50 | 2 | 87 | D-12 |

**Sheet: APD Calls**

| Police calls for service, Manzano campus, 10/2024 to 09/2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Supplied by APD records on request IPRA 26-4471. On-scene time is the unit button at campus Gate 1. |   |   |   |   |   |   |
| CAD ref | Call received | Nature | Pri | First unit dispatched | First unit on scene | Disposition |
| P241003-2673 | 2024-10-03 23:53 | INTRUSION - VISUAL VERIF | 1 | 2024-10-03 23:54 | 2024-10-03 23:58 | GOA |
| P241012-1644 | 2024-10-12 05:15 | INTRUSION - VISUAL VERIF | 1 | 2024-10-12 05:15 | 2024-10-12 05:23 | GOA |
| P241104-2097 | 2024-11-04 03:11 | INTRUSION - VISUAL VERIF | 1 | 2024-11-04 03:11 | 2024-11-04 03:19 | Trespass advised |
| P241114-2783 | 2024-11-14 05:09 | DISTURBANCE | 2 | 2024-11-14 05:18 | 2024-11-14 05:23 | No report |
| P241117-2539 | 2024-11-17 14:19 | INTRUSION - VISUAL VERIF | 1 | 2024-11-17 14:20 | 2024-11-17 14:25 | Trespass advised |
| P241120-2244 | 2024-11-20 22:17 | INTRUSION - VISUAL VERIF | 1 | 2024-11-20 22:17 | 2024-11-20 22:22 | GOA |
| P241124-2035 | 2024-11-24 13:48 | ALARM - UNVERIFIED | 3 | 2024-11-24 14:24 | 2024-11-24 14:40 | Secure on arrival |
| P241130-0663 | 2024-11-30 14:27 | ALARM - UNVERIFIED | 3 | 2024-11-30 14:49 | 2024-11-30 14:59 | GOA |
| P241204-2096 | 2024-12-04 13:08 | ALARM - UNVERIFIED | 3 | 2024-12-04 13:36 | 2024-12-04 13:49 | False alarm |
| P241206-1389 | 2024-12-06 17:38 | THEFT REPORT | 4 | 2024-12-06 18:35 | 2024-12-06 19:13 | Advised |
| P241222-1201 | 2024-12-22 21:57 | DISTURBANCE | 2 | 2024-12-22 22:08 | 2024-12-22 22:15 | Advised |
| P250104-1047 | 2025-01-04 09:26 | INTRUSION - VISUAL VERIF | 1 | 2025-01-04 09:27 |   | Cancelled by RP |
| P250107-2516 | 2025-01-07 02:28 | ALARM - UNVERIFIED | 3 | 2025-01-07 02:55 | 2025-01-07 03:06 | Secure on arrival |
| P250108-0728 | 2025-01-08 09:28 | SUSP VEHICLE | 3 | 2025-01-08 09:52 | 2025-01-08 10:07 | No report |
| P250117-1980 | 2025-01-17 20:11 | ALARM - UNVERIFIED | 3 | 2025-01-17 20:46 | 2025-01-17 21:01 | Secure on arrival |
| P250122-0341 | 2025-01-22 21:08 | ALARM - UNVERIFIED | 3 | 2025-01-22 21:23 | 2025-01-22 21:29 | False alarm |
| P250130-0226 | 2025-01-30 16:06 | TRAFFIC - PRIV PROP | 4 | 2025-01-30 16:51 | 2025-01-30 17:21 | Report |
| P250222-1497 | 2025-02-22 17:07 | ALARM - UNVERIFIED | 3 | 2025-02-22 17:26 | 2025-02-22 17:35 | GOA |
| P250222-0946 | 2025-02-22 20:12 | INTRUSION - VISUAL VERIF | 1 | 2025-02-22 20:13 | 2025-02-22 20:21 | Trespass advised |
| P250301-0721 | 2025-03-01 17:12 | SUSP VEHICLE | 3 | 2025-03-01 17:37 | 2025-03-01 17:54 | No report |
| P250303-0631 | 2025-03-03 23:53 | INTRUSION - VISUAL VERIF | 1 | 2025-03-03 23:54 | 2025-03-03 23:58 | GOA |
| P250309-0171 | 2025-03-09 02:12 | INTRUSION - VISUAL VERIF | 1 | 2025-03-09 02:13 | 2025-03-09 02:17 | GOA |
| P250317-0797 | 2025-03-17 05:44 | DISTURBANCE | 2 | 2025-03-17 05:54 | 2025-03-17 06:02 | Advised |
| P250322-2511 | 2025-03-22 23:35 | SUSP VEHICLE | 3 | 2025-03-22 23:50 | 2025-03-22 23:59 | Report |
| P250324-2188 | 2025-03-24 00:04 | INTRUSION - VISUAL VERIF | 1 | 2025-03-24 00:05 | 2025-03-24 00:11 | GOA |
| P250405-1064 | 2025-04-05 15:59 | THEFT REPORT | 4 | 2025-04-05 16:52 | 2025-04-05 17:28 | Advised |
| P250417-0357 | 2025-04-17 11:27 | TRAFFIC - PRIV PROP | 4 | 2025-04-17 12:13 | 2025-04-17 12:43 | No report |
| P250420-0863 | 2025-04-20 08:26 | INTRUSION - VISUAL VERIF | 1 | 2025-04-20 08:28 | 2025-04-20 08:33 | GOA |
| P250421-0400 | 2025-04-21 02:39 | SUSP VEHICLE | 3 | 2025-04-21 03:07 | 2025-04-21 03:25 | Advised |
| P250428-2023 | 2025-04-28 18:10 | DISTURBANCE | 2 | 2025-04-28 18:19 | 2025-04-28 18:26 | Advised |
| P250509-0418 | 2025-05-09 04:58 | ALARM - UNVERIFIED | 3 | 2025-05-09 05:38 | 2025-05-09 05:54 | GOA |
| P250511-2192 | 2025-05-11 18:48 | INTRUSION - VISUAL VERIF | 1 | 2025-05-11 18:50 | 2025-05-11 18:56 | GOA |
| P250516-2239 | 2025-05-16 02:08 | ALARM - UNVERIFIED | 3 | 2025-05-16 02:40 | 2025-05-16 02:54 | GOA |
| P250620-0813 | 2025-06-20 01:59 | INTRUSION - VISUAL VERIF | 1 | 2025-06-20 02:00 | 2025-06-20 02:07 | Report |
| P250622-2636 | 2025-06-22 13:04 | THEFT REPORT | 4 | 2025-06-22 13:53 | 2025-06-22 14:25 | Report |
| P250701-2256 | 2025-07-01 10:45 | ALARM - UNVERIFIED | 3 | 2025-07-01 11:15 | 2025-07-01 11:28 | Secure on arrival |
| P250703-1890 | 2025-07-03 00:28 | INTRUSION - VISUAL VERIF | 1 | 2025-07-03 00:30 | 2025-07-03 00:35 | GOA |
| P250712-1144 | 2025-07-12 07:03 | INTRUSION - VISUAL VERIF | 1 | 2025-07-12 07:05 | 2025-07-12 07:10 | GOA |
| P250717-0372 | 2025-07-17 00:43 | ALARM - UNVERIFIED | 3 | 2025-07-17 01:08 | 2025-07-17 01:18 | GOA |
| P250721-2347 | 2025-07-21 02:35 | ALARM - UNVERIFIED | 3 | 2025-07-21 02:49 | 2025-07-21 02:54 | GOA |
| P250723-2395 | 2025-07-23 02:59 | ALARM - UNVERIFIED | 3 | 2025-07-23 03:23 | 2025-07-23 03:33 | Secure on arrival |
| P250806-2602 | 2025-08-06 02:23 | INTRUSION - VISUAL VERIF | 1 | 2025-08-06 02:24 | 2025-08-06 02:27 | GOA |
| P250809-1581 | 2025-08-09 06:41 | THEFT REPORT | 4 | 2025-08-09 07:20 | 2025-08-09 07:47 | Report |
| P250815-2529 | 2025-08-15 20:47 | ALARM - UNVERIFIED | 3 | 2025-08-15 20:58 | 2025-08-15 21:03 | GOA |
| P250831-2727 | 2025-08-31 19:33 | ALARM - UNVERIFIED | 3 | 2025-08-31 20:10 | 2025-08-31 20:26 | False alarm |
| P250924-0296 | 2025-09-24 06:25 | ALARM - UNVERIFIED | 3 | 2025-09-24 06:59 | 2025-09-24 07:14 | Secure on arrival |
| P250925-1147 | 2025-09-25 07:08 | ALARM - UNVERIFIED | 3 | 2025-09-25 08:07 | 2025-09-25 08:32 | GOA |
| P251006-1430 | 2025-10-06 13:27 | SUSP VEHICLE | 3 | 2025-10-06 13:52 | 2025-10-06 14:09 | Advised |
| P251007-1659 | 2025-10-07 05:12 | TRAFFIC - PRIV PROP | 4 | 2025-10-07 05:52 | 2025-10-07 06:19 | Report |
| P251010-0862 | 2025-10-10 06:20 | THEFT REPORT | 4 | 2025-10-10 07:00 | 2025-10-10 07:27 | Report |
| P251014-1702 | 2025-10-14 07:42 | SUSP VEHICLE | 3 | 2025-10-14 08:04 | 2025-10-14 08:19 | Report |
| P251117-0644 | 2025-11-17 04:45 | ALARM - UNVERIFIED | 3 | 2025-11-17 05:09 | 2025-11-17 05:20 | Secure on arrival |
| P251202-2874 | 2025-12-02 01:34 | ALARM - UNVERIFIED | 3 | 2025-12-02 02:05 | 2025-12-02 02:18 | Secure on arrival |
| P251206-1366 | 2025-12-06 00:08 | INTRUSION - VISUAL VERIF | 1 | 2025-12-06 00:09 | 2025-12-06 00:16 | GOA |
| P251207-2147 | 2025-12-07 11:02 | INTRUSION - VISUAL VERIF | 1 | 2025-12-07 11:02 | 2025-12-07 11:08 | Arrest - misd |
| P251214-2223 | 2025-12-14 12:51 | INTRUSION - VISUAL VERIF | 1 | 2025-12-14 12:52 | 2025-12-14 13:00 | Report |
| P251229-2243 | 2025-12-29 21:33 | ALARM - UNVERIFIED | 3 | 2025-12-29 21:52 | 2025-12-29 22:00 | GOA |

… (31 more rows in the original file)

## 07\_SOC\_Post\_Orders\_B4.docx

[Open the file](inputs/07_SOC_Post_Orders_B4.docx) · Word document, 38 KB

Site 114. Issue 9, June 1, 2026. Approved by Thomas Harrison, Security Operations Center Supervisor. Contract staff supplied by Volcano Vista Protective Services.

#### 1. Staffing

| **Period**                                                        | **Console**   | **Other posts**                                                                                                                 |
|-------------------------------------------------------------------|---------------|---------------------------------------------------------------------------------------------------------------------------------|
| Production hours, 05:00 Monday to 22:00 Friday, except weeknights | Two operators | Gate 1 officer, dock officer 06:00 to 22:00, one patrol officer                                                                 |
| Weeknights, 22:00 to 05:00                                        | Two operators | Gate 1 officer, who also patrols                                                                                                |
| Weekends and holidays                                             | One officer   | None. The console officer also makes the hourly Building 1 and 2 tour, admits visitors at Gate 1, and carries the alarm handset |

#### 2. Officers

All posts are filled by New Mexico Level One security guards. Officers do not carry weapons. An officer who finds an intruder keeps at a safe distance, reports what is seen and guides police in. Officers do not approach, block, pursue or detain anyone.

#### 3. Alarm handling

1.  Acknowledge the alarm at the console or on the handset.

2.  Call up the assigned camera and look at the live picture and the 20 seconds before the alarm.

3.  Record a disposition. If nobody is seen, close the alarm.

4.  If a person is seen who should not be there, record the disposition and call APD dispatch at once. Say that the intrusion is verified by video. Verified calls are dispatched as Priority 1.

5.  If no picture is available for an interior alarm, send an officer to look from outside. Call APD and say that the alarm is unverified.

6.  Meet APD units at Gate 1 and lead them to the point of entry.

Fence alarms and the dock motion detector may be acknowledged in bulk when several are standing and the cause is known to be weather or curtain movement. Vault points are never acknowledged in bulk.

#### 4. Building 4 points

The vault points arm when the vault is closed on the schedule at 22:00. Changes to point schedules are made by the system administrator at the request of the point owner. The console shows a point that is off schedule in gray.

Trailers standing in the yard are checked by camera C-16 at the start of each shift and noted in the log.

#### 5. Vault access

The vault opens by card at reader R-18. Controlled Substances holds the combination. Every entry is made by two authorized persons, each using their own card. The SOC does not monitor R-18 entries while the vault is open for work. Questions go to Thuy Rice, Controlled Substances Manager.

#### 6. After an intrusion

After any confirmed unauthorized entry to Building 4, notify the duty manager, Controlled Substances, and Deborah Mejia in Quality Assurance, who decides on product holds under QA-SOP-118. Preserve video and the alarm record.

## 08\_Vault\_R18\_Access\_2026Q3.csv

[Open the file](inputs/08_Vault_R18_Access_2026Q3.csv) · CSV table, 98 KB

| TransactionID | DateTime | Reader | Badge | Result |
|---|---|---|---|---|
| 55120344 | 07/01/2026 06:39:03 | R-18 VAULT IN | 40388 | Granted |
| 55120345 | 07/01/2026 06:39:42 | R-18 VAULT IN | 40231 | Granted |
| 55120346 | 07/01/2026 07:46:11 | R-18 VAULT IN | 40801 | Granted |
| 55120347 | 07/01/2026 07:46:51 | R-18 VAULT IN | 40229 | Granted |
| 55120348 | 07/01/2026 09:54:21 | R-18 VAULT IN | 40705 | Granted |
| 55120349 | 07/01/2026 09:55:00 | R-18 VAULT IN | 40229 | Granted |
| 55120350 | 07/01/2026 11:10:36 | R-18 VAULT IN | 40644 | Granted |
| 55120351 | 07/01/2026 11:11:14 | R-18 VAULT IN | 40931 | Granted |
| 55120352 | 07/01/2026 11:59:30 | R-18 VAULT IN | 40644 | Granted |
| 55120353 | 07/01/2026 12:00:12 | R-18 VAULT IN | 40920 | Granted |
| 55120354 | 07/01/2026 12:15:55 | R-18 VAULT IN | 40915 | Granted |
| 55120355 | 07/01/2026 12:16:29 | R-18 VAULT IN | 40644 | Granted |
| 55120356 | 07/01/2026 12:59:14 | R-18 VAULT IN | 40801 | Granted |
| 55120357 | 07/01/2026 12:59:50 | R-18 VAULT IN | 40229 | Granted |
| 55120358 | 07/01/2026 15:16:08 | R-18 VAULT IN | 40733 | Granted |
| 55120359 | 07/01/2026 15:16:30 | R-18 VAULT IN | 40522 | Granted |
| 55120360 | 07/01/2026 15:25:11 | R-18 VAULT IN | 40517 | Granted |
| 55120361 | 07/01/2026 15:25:51 | R-18 VAULT IN | 40711 | Granted |
| 55120362 | 07/01/2026 16:25:17 | R-18 VAULT IN | 40718 | Granted |
| 55120363 | 07/01/2026 16:25:59 | R-18 VAULT IN | 40530 | Granted |
| 55120364 | 07/01/2026 17:15:16 | R-18 VAULT IN | 40517 | Granted |
| 55120365 | 07/01/2026 17:15:38 | R-18 VAULT IN | 40611 | Granted |
| 55120366 | 07/01/2026 21:43:04 | R-18 VAULT IN | 40718 | Granted |
| 55120367 | 07/02/2026 07:21:57 | R-18 VAULT IN | 40705 | Granted |
| 55120368 | 07/02/2026 07:22:13 | R-18 VAULT IN | 40915 | Granted |
| 55120369 | 07/02/2026 07:36:28 | R-18 VAULT IN | 40920 | Granted |
| 55120370 | 07/02/2026 07:36:59 | R-18 VAULT IN | 40388 | Granted |
| 55120371 | 07/02/2026 07:58:42 | R-18 VAULT IN | 40388 | Granted |
| 55120372 | 07/02/2026 07:59:19 | R-18 VAULT IN | 40112 | Granted |
| 55120373 | 07/02/2026 08:41:20 | R-18 VAULT IN | 40231 | Granted |
| 55120374 | 07/02/2026 08:41:51 | R-18 VAULT IN | 40402 | Granted |
| 55120375 | 07/02/2026 10:01:07 | R-18 VAULT IN | 40388 | Granted |
| 55120376 | 07/02/2026 10:01:43 | R-18 VAULT IN | 40112 | Granted |
| 55120377 | 07/02/2026 11:57:45 | R-18 VAULT IN | 40702 | Granted |
| 55120378 | 07/02/2026 11:58:04 | R-18 VAULT IN | 40402 | Granted |
| 55120379 | 07/02/2026 12:37:22 | R-18 VAULT IN | 40305 | Granted |
| 55120380 | 07/02/2026 12:37:32 | R-18 VAULT IN | 40920 | Granted |
| 55120381 | 07/02/2026 13:05:24 | R-18 VAULT IN | 40915 | Granted |
| 55120382 | 07/02/2026 13:05:47 | R-18 VAULT IN | 40931 | Granted |
| 55120383 | 07/02/2026 15:16:52 | R-18 VAULT IN | 40517 | Granted |
| 55120384 | 07/02/2026 15:17:06 | R-18 VAULT IN | 40530 | Granted |
| 55120385 | 07/02/2026 16:13:17 | R-18 VAULT IN | 40733 | Granted |
| 55120386 | 07/02/2026 16:13:39 | R-18 VAULT IN | 40650 | Granted |
| 55120387 | 07/02/2026 16:46:07 | R-18 VAULT IN | 40806 | Granted |
| 55120388 | 07/02/2026 16:46:17 | R-18 VAULT IN | 40522 | Granted |
| 55120389 | 07/02/2026 17:50:03 | R-18 VAULT IN | 40517 | Granted |
| 55120390 | 07/02/2026 17:50:24 | R-18 VAULT IN | 40530 | Granted |
| 55120391 | 07/02/2026 19:14:36 | R-18 VAULT IN | 40517 | Granted |
| 55120392 | 07/02/2026 19:15:12 | R-18 VAULT IN | 40522 | Granted |
| 55120393 | 07/02/2026 19:37:26 | R-18 VAULT IN | 40718 | Granted |
| 55120394 | 07/02/2026 19:38:02 | R-18 VAULT IN | 40806 | Granted |
| 55120395 | 07/02/2026 19:59:15 | R-18 VAULT IN | 40733 | Granted |
| 55120396 | 07/02/2026 19:59:26 | R-18 VAULT IN | 40650 | Granted |
| 55120397 | 07/06/2026 07:41:02 | R-18 VAULT IN | 40920 | Granted |
| 55120398 | 07/06/2026 07:41:12 | R-18 VAULT IN | 40229 | Granted |
| 55120399 | 07/06/2026 08:14:04 | R-18 VAULT IN | 40112 | Granted |
| 55120400 | 07/06/2026 08:14:43 | R-18 VAULT IN | 40702 | Granted |
| 55120401 | 07/06/2026 09:05:11 | R-18 VAULT IN | 40920 | Granted |
| 55120402 | 07/06/2026 09:05:49 | R-18 VAULT IN | 40915 | Granted |

… (1,679 more rows in the original file)

## 09\_CII\_Cycle\_Counts\_2026Q3.xlsx

[Open the file](inputs/09_CII_Cycle_Counts_2026Q3.xlsx) · Excel workbook, 14 KB

**Sheet: Cycle Counts**

| Vault 4-118 / 4-118A weekly cycle counts, 2026 Q3 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SOP CS-022: two authorized persons badge in within 60 seconds of each other for every entry. Variances of 10 units or more per line are investigated; smaller variances are adjusted at the count. |   |   |   |   |   |   |   |   |   |
| Breakage (BRK) is witnessed and cross-referenced to a destruction record. |   |   |   |   |   |   |   |   |   |
| Count date | SKU | Description | Book (units) | Counted (units) | Variance | Adjustment reason | Adjusted by (badge) | Witness (badge) | Destruction record |
| 2026-07-02 20:00 | HYD-1-PFS | Hydromorphone HCl inj 1 mg/mL, 1 mL syringe | 30723 | 30723 | 0 |   |   |   |   |
| 2026-07-02 20:00 | HYD-2-1 | Hydromorphone HCl inj 2 mg/mL, 1 mL vial | 36446 | 36446 | 0 |   |   |   |   |
| 2026-07-02 20:00 | HYD-10-1 | Hydromorphone HCl inj 10 mg/mL, 1 mL vial | 23949 | 23943 | -6 | BRK - breakage | 40718 |   |   |
| 2026-07-02 20:00 | HYD-10-5 | Hydromorphone HCl inj 10 mg/mL, 5 mL vial | 8612 | 8612 | 0 |   |   |   |   |
| 2026-07-02 20:00 | HYD-10-50 | Hydromorphone HCl inj 10 mg/mL, 50 mL vial | 1736 | 1736 | 0 |   |   |   |   |
| 2026-07-02 20:00 | MOR-4-1 | Morphine sulfate inj 4 mg/mL, 1 mL vial | 26616 | 26616 | 0 |   |   |   |   |
| 2026-07-02 20:00 | MOR-10-1 | Morphine sulfate inj 10 mg/mL, 1 mL vial | 21832 | 21831 | -1 | CNT - recount | 40112 | 40229 |   |
| 2026-07-02 20:00 | FEN-50-2 | Fentanyl citrate inj 50 mcg/mL, 2 mL vial | 31857 | 31857 | 0 |   |   |   |   |
| 2026-07-02 20:00 | FEN-50-5 | Fentanyl citrate inj 50 mcg/mL, 5 mL vial | 12601 | 12601 | 0 |   |   |   |   |
| 2026-07-02 20:00 | FEN-50-20 | Fentanyl citrate inj 50 mcg/mL, 20 mL vial | 3612 | 3612 | 0 |   |   |   |   |
| 2026-07-02 20:00 | MEP-50-1 | Meperidine HCl inj 50 mg/mL, 1 mL vial | 7203 | 7203 | 0 |   |   |   |   |
| 2026-07-10 20:00 | HYD-1-PFS | Hydromorphone HCl inj 1 mg/mL, 1 mL syringe | 33619 | 33619 | 0 |   |   |   |   |
| 2026-07-10 20:00 | HYD-2-1 | Hydromorphone HCl inj 2 mg/mL, 1 mL vial | 39037 | 39036 | -1 | BRK - breakage | 40718 | 40229 | CS41-26-358 |
| 2026-07-10 20:00 | HYD-10-1 | Hydromorphone HCl inj 10 mg/mL, 1 mL vial | 23538 | 23530 | -8 | BRK - breakage | 40718 |   |   |
| 2026-07-10 20:00 | HYD-10-5 | Hydromorphone HCl inj 10 mg/mL, 5 mL vial | 9554 | 9555 | 1 | CNT - recount | 40718 | 40231 |   |
| 2026-07-10 20:00 | HYD-10-50 | Hydromorphone HCl inj 10 mg/mL, 50 mL vial | 1943 | 1944 | 1 | CNT - recount | 40718 | 40231 |   |
| 2026-07-10 20:00 | MOR-4-1 | Morphine sulfate inj 4 mg/mL, 1 mL vial | 28967 | 28967 | 0 |   |   |   |   |
| 2026-07-10 20:00 | MOR-10-1 | Morphine sulfate inj 10 mg/mL, 1 mL vial | 22596 | 22594 | -2 | CNT - recount | 40112 | 40517 |   |
| 2026-07-10 20:00 | FEN-50-2 | Fentanyl citrate inj 50 mcg/mL, 2 mL vial | 34901 | 34901 | 0 |   |   |   |   |
| 2026-07-10 20:00 | FEN-50-5 | Fentanyl citrate inj 50 mcg/mL, 5 mL vial | 12948 | 12948 | 0 |   |   |   |   |
| 2026-07-10 20:00 | FEN-50-20 | Fentanyl citrate inj 50 mcg/mL, 20 mL vial | 3843 | 3843 | 0 |   |   |   |   |
| 2026-07-10 20:00 | MEP-50-1 | Meperidine HCl inj 50 mg/mL, 1 mL vial | 7348 | 7348 | 0 |   |   |   |   |
| 2026-07-17 20:00 | HYD-1-PFS | Hydromorphone HCl inj 1 mg/mL, 1 mL syringe | 33130 | 33130 | 0 |   |   |   |   |
| 2026-07-17 20:00 | HYD-2-1 | Hydromorphone HCl inj 2 mg/mL, 1 mL vial | 39376 | 39378 | 2 | CNT - recount | 40305 | 40517 |   |
| 2026-07-17 20:00 | HYD-10-1 | Hydromorphone HCl inj 10 mg/mL, 1 mL vial | 26186 | 26179 | -7 | BRK - breakage | 40718 |   |   |
| 2026-07-17 20:00 | HYD-10-5 | Hydromorphone HCl inj 10 mg/mL, 5 mL vial | 8903 | 8903 | 0 |   |   |   |   |
| 2026-07-17 20:00 | HYD-10-50 | Hydromorphone HCl inj 10 mg/mL, 50 mL vial | 1900 | 1900 | 0 |   |   |   |   |
| 2026-07-17 20:00 | MOR-4-1 | Morphine sulfate inj 4 mg/mL, 1 mL vial | 25326 | 25326 | 0 |   |   |   |   |
| 2026-07-17 20:00 | MOR-10-1 | Morphine sulfate inj 10 mg/mL, 1 mL vial | 22349 | 22349 | 0 |   |   |   |   |
| 2026-07-17 20:00 | FEN-50-2 | Fentanyl citrate inj 50 mcg/mL, 2 mL vial | 30511 | 30511 | 0 |   |   |   |   |
| 2026-07-17 20:00 | FEN-50-5 | Fentanyl citrate inj 50 mcg/mL, 5 mL vial | 13212 | 13212 | 0 |   |   |   |   |
| 2026-07-17 20:00 | FEN-50-20 | Fentanyl citrate inj 50 mcg/mL, 20 mL vial | 3901 | 3901 | 0 |   |   |   |   |
| 2026-07-17 20:00 | MEP-50-1 | Meperidine HCl inj 50 mg/mL, 1 mL vial | 7866 | 7866 | 0 |   |   |   |   |
| 2026-07-24 20:00 | HYD-1-PFS | Hydromorphone HCl inj 1 mg/mL, 1 mL syringe | 31465 | 31465 | 0 |   |   |   |   |
| 2026-07-24 20:00 | HYD-2-1 | Hydromorphone HCl inj 2 mg/mL, 1 mL vial | 37794 | 37794 | 0 |   |   |   |   |
| 2026-07-24 20:00 | HYD-10-1 | Hydromorphone HCl inj 10 mg/mL, 1 mL vial | 25485 | 25476 | -9 | BRK - breakage | 40718 |   |   |
| 2026-07-24 20:00 | HYD-10-5 | Hydromorphone HCl inj 10 mg/mL, 5 mL vial | 8986 | 8986 | 0 |   |   |   |   |
| 2026-07-24 20:00 | HYD-10-50 | Hydromorphone HCl inj 10 mg/mL, 50 mL vial | 1833 | 1834 | 1 | CNT - recount | 40112 | 40231 |   |
| 2026-07-24 20:00 | MOR-4-1 | Morphine sulfate inj 4 mg/mL, 1 mL vial | 29027 | 29027 | 0 |   |   |   |   |
| 2026-07-24 20:00 | MOR-10-1 | Morphine sulfate inj 10 mg/mL, 1 mL vial | 23781 | 23781 | 0 |   |   |   |   |
| 2026-07-24 20:00 | FEN-50-2 | Fentanyl citrate inj 50 mcg/mL, 2 mL vial | 31668 | 31668 | 0 |   |   |   |   |
| 2026-07-24 20:00 | FEN-50-5 | Fentanyl citrate inj 50 mcg/mL, 5 mL vial | 11537 | 11537 | 0 |   |   |   |   |
| 2026-07-24 20:00 | FEN-50-20 | Fentanyl citrate inj 50 mcg/mL, 20 mL vial | 4166 | 4166 | 0 |   |   |   |   |
| 2026-07-24 20:00 | MEP-50-1 | Meperidine HCl inj 50 mg/mL, 1 mL vial | 7351 | 7351 | 0 |   |   |   |   |
| 2026-07-31 20:00 | HYD-1-PFS | Hydromorphone HCl inj 1 mg/mL, 1 mL syringe | 31426 | 31426 | 0 |   |   |   |   |
| 2026-07-31 20:00 | HYD-2-1 | Hydromorphone HCl inj 2 mg/mL, 1 mL vial | 39757 | 39757 | 0 |   |   |   |   |
| 2026-07-31 20:00 | HYD-10-1 | Hydromorphone HCl inj 10 mg/mL, 1 mL vial | 22873 | 22868 | -5 | BRK - breakage | 40718 |   |   |
| 2026-07-31 20:00 | HYD-10-5 | Hydromorphone HCl inj 10 mg/mL, 5 mL vial | 8469 | 8469 | 0 |   |   |   |   |
| 2026-07-31 20:00 | HYD-10-50 | Hydromorphone HCl inj 10 mg/mL, 50 mL vial | 1865 | 1865 | 0 |   |   |   |   |
| 2026-07-31 20:00 | MOR-4-1 | Morphine sulfate inj 4 mg/mL, 1 mL vial | 25942 | 25942 | 0 |   |   |   |   |
| 2026-07-31 20:00 | MOR-10-1 | Morphine sulfate inj 10 mg/mL, 1 mL vial | 22947 | 22947 | 0 |   |   |   |   |
| 2026-07-31 20:00 | FEN-50-2 | Fentanyl citrate inj 50 mcg/mL, 2 mL vial | 31511 | 31511 | 0 |   |   |   |   |
| 2026-07-31 20:00 | FEN-50-5 | Fentanyl citrate inj 50 mcg/mL, 5 mL vial | 13141 | 13141 | 0 |   |   |   |   |
| 2026-07-31 20:00 | FEN-50-20 | Fentanyl citrate inj 50 mcg/mL, 20 mL vial | 4016 | 4016 | 0 |   |   |   |   |
| 2026-07-31 20:00 | MEP-50-1 | Meperidine HCl inj 50 mg/mL, 1 mL vial | 7764 | 7764 | 0 |   |   |   |   |
| 2026-08-07 20:00 | HYD-1-PFS | Hydromorphone HCl inj 1 mg/mL, 1 mL syringe | 29111 | 29111 | 0 |   |   |   |   |

… (87 more rows in the original file)

**Sheet: Vault Authorized Badges**

| Badges enabled on reader R-18 as of 09/30/2026 |   |   |   |
|---|---|---|---|
| Badge | Job title | Shift | WMS inventory role |
| 40112 | Controlled Substances Manager | Day | Post and approve adjustments |
| 40718 | Inventory Control Lead | Second | Post and approve adjustments |
| 40305 | Inventory Control Lead | Day | Post and approve adjustments |
| 40229 | Vault Technician | Day | Count entry |
| 40231 | Vault Technician | Day | Count entry |
| 40388 | Vault Technician | Day | Count entry |
| 40402 | Vault Technician | Day | Count entry |
| 40517 | Vault Technician | Second | Count entry |
| 40522 | Vault Technician | Second | Count entry |
| 40530 | Vault Technician | Second | Count entry |
| 40611 | Vault Technician | Second | Count entry |
| 40644 | Packaging Supervisor | Day | View |
| 40650 | Packaging Supervisor | Second | View |
| 40702 | Material Handler, CS | Day | Move |
| 40705 | Material Handler, CS | Day | Move |
| 40711 | Material Handler, CS | Second | Move |
| 40733 | Material Handler, CS | Second | Move |
| 40801 | QA Specialist | Day | View |
| 40806 | QA Specialist | Second | View |
| 40915 | CS Compliance Analyst | Day | View |
| 40920 | Facilities Engineer | Day | None |
| 40931 | Validation Engineer | Day | None |

**Sheet: Absence Calendar**

| Planned absences, vault-authorized staff, 2026 Q3 |   |   |   |
|---|---|---|---|
| Badge | From | To | Type |
| 40229 | 2026-07-13 | 2026-07-17 | PTO |
| 40305 | 2026-08-24 | 2026-08-28 | PTO |
| 40522 | 2026-07-20 | 2026-07-24 | PTO |
| 40718 | 2026-08-03 | 2026-08-14 | PTO |
| 40801 | 2026-09-14 | 2026-09-18 | PTO |
| 40112 | 2026-09-21 | 2026-09-23 | Conference |

## 10\_PLDX\_Incidents\_2021-2025.xlsx

[Open the file](inputs/10_PLDX_Incidents_2021-2025.xlsx) · Excel workbook, 26 KB

**Sheet: Incidents**

| Pharma Loss Data Exchange (PLDX): member incident reports, 2021 to 2025 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Members file independently, so shippers, carriers and sites may each report. Linked reports are marked by the Exchange. |   |   |   |   |   |   |   |   |   |   |
| Report no. | Occurred | Category | Facility type | Target | Where | State | Outcome | Reported value (\$) | Method or discovery | Linked report |
| PLDX-21-1000 | 2021-01-05 01:40 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | OH | Loss | 11000 | Glass break |   |
| PLDX-21-1007 | 2021-01-10 10:35 | Facility burglary | Manufacturer / CDMO, CII vault | General stock | On premises | KY | Attempt, no loss | 0 | Door forced |   |
| PLDX-21-1014 | 2021-01-20 13:35 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | UT | Loss | 218000 | Count variance |   |
| PLDX-21-1021 | 2021-02-10 12:35 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | NM | Loss | 50000 | Door forced |   |
| PLDX-21-1028 | 2021-02-13 05:25 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | Member yard, uncoupled | UT | Loss | 1725000 | Gate left open |   |
| PLDX-21-1035 | 2021-02-16 15:40 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | UT | Loss | 13000 | Wall breach |   |
| PLDX-21-1042 | 2021-02-17 06:30 | Cargo theft | Manufacturer / CDMO, CII vault | Loaded trailer | In transit, truck stop | IL | Loss | 3360000 | Fictitious pickup |   |
| PLDX-21-1049 | 2021-02-19 13:15 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | OH | Loss | 224000 | Count variance |   |
| PLDX-21-1056 | 2021-02-22 14:10 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | TN | Attempt, no loss | 0 | Door forced |   |
| PLDX-21-1063 | 2021-02-27 00:45 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | In transit, drop lot | CO | Loss | 261000 | Pilferage |   |
| PLDX-21-1070 | 2021-02-27 04:15 | Cargo theft | Manufacturer / CDMO, CII vault | Loaded trailer | Carrier terminal | CO | Attempt, no loss | 0 | Fictitious pickup |   |
| PLDX-21-1077 | 2021-03-06 05:15 | Cargo theft | Manufacturer / CDMO, CII vault | Loaded trailer | In transit, drop lot | UT | Loss | 3999000 | Tractor and trailer taken |   |
| PLDX-21-1084 | 2021-03-09 23:50 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | TN | Attempt, no loss | 0 | Door forced |   |
| PLDX-21-1091 | 2021-03-20 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NC | Loss | 40000 | Found at audit |   |
| PLDX-21-1098 | 2021-03-23 11:45 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | PA | Attempt, no loss | 0 | Wall breach |   |
| PLDX-21-1105 | 2021-03-26 14:15 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | In transit, truck stop | NV | Attempt, no loss | 0 | Pilferage |   |
| PLDX-21-1112 | 2021-04-05 02:40 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | AZ | Loss | 194000 | Count variance |   |
| PLDX-21-1119 | 2021-04-08 10:50 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NV | Loss | 50000 | Law enforcement tip |   |
| PLDX-21-1126 | 2021-04-11 10:00 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NJ | Loss | 202000 | Law enforcement tip |   |
| PLDX-21-1133 | 2021-04-16 09:10 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NM | Loss | 82000 | Coworker report |   |
| PLDX-21-1140 | 2021-04-30 18:05 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | OK | Loss | 153000 | Coworker report |   |
| PLDX-21-1147 | 2021-05-06 10:00 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | OH | Loss | 195000 | Found at audit |   |
| PLDX-21-1154 | 2021-05-07 21:55 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | TX | Loss | 128000 | Law enforcement tip |   |
| PLDX-21-1161 | 2021-05-09 18:30 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | In transit, drop lot | FL | Loss | 5530000 | Fictitious pickup |   |
| PLDX-21-1168 | 2021-05-16 18:55 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | CA | Loss | 57000 | Coworker report |   |
| PLDX-21-1175 | 2021-05-17 19:40 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | NJ | Loss | 234000 | Law enforcement tip |   |
| PLDX-21-1182 | 2021-05-18 15:40 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | In transit, truck stop | OH | Loss | 7006000 | Fictitious pickup |   |
| PLDX-21-1189 | 2021-05-23 19:50 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | In transit, drop lot | PA | Loss | 1571000 | Pilferage |   |
| PLDX-21-1196 | 2021-05-24 15:55 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | OK | Loss | 66000 | Law enforcement tip |   |
| PLDX-21-1203 | 2021-05-25 17:00 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | CO | Loss | 206000 | Coworker report |   |
| PLDX-21-1210 | 2021-05-27 20:10 | Cargo theft | Manufacturer / CDMO, CII vault | Loaded trailer | In transit, truck stop | OK | Attempt, no loss | 0 | Pilferage |   |
| PLDX-21-1217 | 2021-05-30 09:00 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | NV | Loss | 16000 | Wall breach |   |
| PLDX-21-1224 | 2021-06-05 16:35 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | IL | Loss | 30000 | Coworker report |   |
| PLDX-21-1231 | 2021-06-09 18:05 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | UT | Loss | 173000 | Coworker report |   |
| PLDX-21-1238 | 2021-06-12 13:30 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | Member yard, uncoupled | IL | Loss | 3571000 | Tractor coupled |   |
| PLDX-21-1245 | 2021-07-05 13:45 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | TX | Attempt, no loss | 0 | Door forced |   |
| PLDX-21-1252 | 2021-07-15 22:10 | Cargo theft | Manufacturer / CDMO, CII vault | Loaded trailer | In transit, truck stop | NV | Loss | 7238000 | Tractor and trailer taken |   |
| PLDX-21-1259 | 2021-07-19 02:40 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | IN | Loss | 19000 | Door forced |   |
| PLDX-21-1266 | 2021-07-28 18:05 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | KY | Loss | 8000 | Wall breach |   |
| PLDX-21-1273 | 2021-08-18 08:20 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | NM | Loss | 55000 | Glass break |   |
| PLDX-21-1280 | 2021-08-22 11:00 | Facility burglary | Wholesale distributor, CII vault | Copper / scrap | On premises | IN | Loss | 3000 | Door forced |   |
| PLDX-21-1287 | 2021-08-25 14:35 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | Member yard, uncoupled | AZ | Loss | 2259000 | Tractor coupled, gate cut |   |
| PLDX-21-1294 | 2021-08-26 05:45 | Facility burglary | Manufacturer / CDMO, CII vault | Copper / scrap | On premises | OK | Loss | 73000 | Door forced |   |
| PLDX-21-1301 | 2021-08-28 09:25 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | AZ | Loss | 45000 | Glass break |   |
| PLDX-21-1308 | 2021-08-31 03:55 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | OK | Loss | 43000 | Wall breach |   |
| PLDX-21-1315 | 2021-09-05 14:55 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | Member yard, uncoupled | PA | Loss | 5122000 | Gate left open |   |
| PLDX-21-1322 | 2021-09-05 15:25 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | Member yard, uncoupled | PA | Loss | 5122000 | Gate left open | Same event as PLDX-21-1315 |
| PLDX-21-1329 | 2021-09-16 11:10 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | KY | Loss | 103000 | Coworker report |   |
| PLDX-21-1336 | 2021-09-20 03:10 | Cargo theft | Wholesale distributor, CII vault | Loaded trailer | In transit, truck stop | CO | Loss | 5608000 | Pilferage |   |
| PLDX-21-1343 | 2021-09-29 14:35 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | NM | Loss | 1046000 | Door forced |   |
| PLDX-21-1350 | 2021-10-01 14:15 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | IN | Loss | 158000 | Law enforcement tip |   |
| PLDX-21-1357 | 2021-10-06 08:15 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | UT | Loss | 6000 | Door forced |   |
| PLDX-21-1364 | 2021-10-14 09:55 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | NV | Loss | 120000 | Coworker report |   |
| PLDX-21-1371 | 2021-10-21 14:05 | Product tampering | Hospital pharmacy | CII stock | On premises | NC | Loss | 16000 | Employee substitution |   |
| PLDX-21-1378 | 2021-10-27 04:05 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | IL | Loss | 3000 | Door forced |   |
| PLDX-21-1385 | 2021-10-31 14:00 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | NM | Attempt, no loss | 0 | Door forced |   |
| PLDX-21-1392 | 2021-11-01 07:15 | Facility burglary | Retail pharmacy | CII safe or cabinet | On premises | OH | Loss | 13000 | Door forced |   |

… (276 more rows in the original file)

**Sheet: Exposure**

| Reporting population |   |   |   |
|---|---|---|---|
| Exposure is for the same members that file incident reports. |   |   |   |
| Measure | Population | 2021 to 2025 total | Unit |
| Facility-years | Manufacturer / CDMO, CII vault | 690 | facility-years |
| Facility-years | Wholesale distributor, CII vault | 810 | facility-years |
| Facility-years | Retail pharmacy | 61200 | facility-years |
| Facility-years | Hospital pharmacy | 9400 | facility-years |
| Loaded trailer standing time, uncoupled | Member yards (manufacturer and distributor) | 6200000 | trailer-hours |
| Loaded trailer movements | All members | 1410000 | trips |

## 11\_Yard\_and\_Asset\_Data\_B4.xlsx

[Open the file](inputs/11_Yard_and_Asset_Data_B4.xlsx) · Excel workbook, 13 KB

**Sheet: Trailer Log 2026Q3**

| B4 truck yard, loaded trailer log, July 1 to September 30, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Times from yard management system. Sealed trailers stand uncoupled in the trailer row until the linehaul tractor collects. No controlled substances ship by trailer. |   |   |   |   |   |   |
| Load no. | Loaded and sealed | Departed | Trailer | Contents | Pallets | Invoice value (\$) |
| LH-26070 | 2026-07-01 08:39 | 2026-07-01 12:28 | RT5340 | Ophthalmic injectables, CRT | 16 | 2228000 |
| LH-26071 | 2026-07-01 10:07 | 2026-07-01 13:28 | RT5316 | Onc biologic, 2-8 C | 17 | 1966000 |
| LH-26072 | 2026-07-01 10:43 | 2026-07-01 14:12 | RT5383 | Anti-infective vials, CRT | 21 | 1920000 |
| LH-26073 | 2026-07-01 11:37 | 2026-07-01 19:42 | RT5343 | Ophthalmic injectables, CRT | 16 | 2739000 |
| LH-26074 | 2026-07-02 15:10 | 2026-07-06 10:37 | RT5348 | Ophthalmic injectables, CRT | 24 | 2230000 |
| LH-26075 | 2026-07-02 15:21 | 2026-07-06 07:43 | RT5333 | Anti-infective vials, CRT | 19 | 2440000 |
| LH-26076 | 2026-07-02 17:18 | 2026-07-06 09:12 | RT5362 | Onc biologic, 2-8 C | 15 | 2539000 |
| LH-26077 | 2026-07-06 10:57 | 2026-07-06 19:18 | RT5390 | Ophthalmic injectables, CRT | 20 | 3020000 |
| LH-26078 | 2026-07-07 10:40 | 2026-07-07 18:05 | RT5377 | Onc biologic, 2-8 C | 23 | 2843000 |
| LH-26079 | 2026-07-08 08:57 | 2026-07-08 15:22 | RT5386 | Onc biologic, 2-8 C | 14 | 1133000 |
| LH-26080 | 2026-07-08 12:35 | 2026-07-08 20:15 | RT5378 | Onc biologic, 2-8 C | 26 | 2040000 |
| LH-26081 | 2026-07-09 06:34 | 2026-07-09 15:07 | RT5357 | Onc biologic, 2-8 C | 18 | 1391000 |
| LH-26082 | 2026-07-09 08:32 | 2026-07-09 13:36 | RT5337 | Onc biologic, 2-8 C | 21 | 944000 |
| LH-26083 | 2026-07-09 08:55 | 2026-07-09 14:48 | RT5341 | Anti-infective vials, CRT | 23 | 1572000 |
| LH-26084 | 2026-07-09 12:20 | 2026-07-09 20:14 | RT5369 | Onc biologic, 2-8 C | 24 | 6905000 |
| LH-26085 | 2026-07-10 17:20 | 2026-07-13 10:16 | RT5388 | Ophthalmic injectables, CRT | 19 | 3564000 |
| LH-26086 | 2026-07-10 17:55 | 2026-07-13 10:38 | RT5343 | Ophthalmic injectables, CRT | 18 | 3790000 |
| LH-26087 | 2026-07-10 18:07 | 2026-07-13 09:54 | RT5381 | Ophthalmic injectables, CRT | 15 | 2019000 |
| LH-26088 | 2026-07-14 06:51 | 2026-07-14 12:11 | RT5357 | Anti-infective vials, CRT | 22 | 1767000 |
| LH-26089 | 2026-07-14 10:24 | 2026-07-14 17:01 | RT5318 | Ophthalmic injectables, CRT | 19 | 2118000 |
| LH-26090 | 2026-07-14 12:06 | 2026-07-14 18:32 | RT5312 | Anti-infective vials, CRT | 25 | 3704000 |
| LH-26091 | 2026-07-14 12:17 | 2026-07-14 19:25 | RT5380 | Ophthalmic injectables, CRT | 20 | 3568000 |
| LH-26092 | 2026-07-15 06:51 | 2026-07-15 13:44 | RT5350 | Anti-infective vials, CRT | 26 | 619000 |
| LH-26093 | 2026-07-15 08:40 | 2026-07-15 13:25 | RT5311 | Onc biologic, 2-8 C | 18 | 1935000 |
| LH-26094 | 2026-07-16 07:32 | 2026-07-16 14:29 | RT5392 | Anti-infective vials, CRT | 20 | 5024000 |
| LH-26095 | 2026-07-16 10:42 | 2026-07-16 17:17 | RT5357 | Onc biologic, 2-8 C | 24 | 2259000 |
| LH-26096 | 2026-07-17 16:24 | 2026-07-20 08:11 | RT5353 | Onc biologic, 2-8 C | 26 | 2491000 |
| LH-26097 | 2026-07-17 18:09 | 2026-07-20 10:11 | RT5380 | Onc biologic, 2-8 C | 25 | 3824000 |
| LH-26098 | 2026-07-17 18:18 | 2026-07-20 07:51 | RT5333 | Ophthalmic injectables, CRT | 18 | 1162000 |
| LH-26099 | 2026-07-20 12:36 | 2026-07-20 15:57 | RT5323 | Ophthalmic injectables, CRT | 14 | 1715000 |
| LH-26100 | 2026-07-21 07:15 | 2026-07-21 14:34 | RT5334 | Anti-infective vials, CRT | 22 | 3327000 |
| LH-26101 | 2026-07-21 07:48 | 2026-07-21 13:18 | RT5330 | Ophthalmic injectables, CRT | 14 | 3396000 |
| LH-26102 | 2026-07-21 10:40 | 2026-07-21 19:02 | RT5382 | Onc biologic, 2-8 C | 25 | 1727000 |
| LH-26103 | 2026-07-22 06:24 | 2026-07-22 13:08 | RT5364 | Ophthalmic injectables, CRT | 24 | 2905000 |
| LH-26104 | 2026-07-22 08:40 | 2026-07-22 13:23 | RT5368 | Anti-infective vials, CRT | 23 | 3152000 |
| LH-26105 | 2026-07-23 09:40 | 2026-07-23 18:03 | RT5337 | Onc biologic, 2-8 C | 16 | 2468000 |
| LH-26106 | 2026-07-23 10:23 | 2026-07-23 13:48 | RT5394 | Onc biologic, 2-8 C | 26 | 3571000 |
| LH-26107 | 2026-07-24 17:23 | 2026-07-27 08:22 | RT5372 | Onc biologic, 2-8 C | 24 | 2369000 |
| LH-26108 | 2026-07-24 17:35 | 2026-07-27 09:30 | RT5322 | Onc biologic, 2-8 C | 24 | 1657000 |
| LH-26109 | 2026-07-24 18:12 | 2026-07-27 10:30 | RT5394 | Ophthalmic injectables, CRT | 21 | 2184000 |
| LH-26110 | 2026-07-27 10:22 | 2026-07-27 18:33 | RT5326 | Onc biologic, 2-8 C | 25 | 4233000 |
| LH-26111 | 2026-07-27 12:24 | 2026-07-27 20:54 | RT5396 | Onc biologic, 2-8 C | 17 | 3547000 |
| LH-26112 | 2026-07-27 12:27 | 2026-07-27 18:32 | RT5322 | Ophthalmic injectables, CRT | 18 | 3528000 |
| LH-26113 | 2026-07-28 06:45 | 2026-07-28 11:37 | RT5357 | Ophthalmic injectables, CRT | 26 | 1860000 |
| LH-26114 | 2026-07-28 10:46 | 2026-07-28 15:55 | RT5347 | Ophthalmic injectables, CRT | 15 | 1552000 |
| LH-26115 | 2026-07-29 07:53 | 2026-07-29 15:37 | RT5397 | Onc biologic, 2-8 C | 18 | 1929000 |
| LH-26116 | 2026-07-29 09:04 | 2026-07-29 14:51 | RT5327 | Onc biologic, 2-8 C | 15 | 1877000 |
| LH-26117 | 2026-07-29 12:44 | 2026-07-29 20:56 | RT5348 | Anti-infective vials, CRT | 19 | 2869000 |
| LH-26118 | 2026-07-30 12:05 | 2026-07-30 19:43 | RT5349 | Onc biologic, 2-8 C | 24 | 2164000 |
| LH-26119 | 2026-07-31 15:36 | 2026-08-03 10:25 | RT5356 | Ophthalmic injectables, CRT | 26 | 2171000 |
| LH-26120 | 2026-07-31 18:19 | 2026-08-03 10:13 | RT5324 | Anti-infective vials, CRT | 25 | 1660000 |
| LH-26121 | 2026-07-31 18:23 | 2026-08-03 09:05 | RT5325 | Onc biologic, 2-8 C | 14 | 1504000 |
| LH-26122 | 2026-08-03 07:46 | 2026-08-03 15:21 | RT5346 | Onc biologic, 2-8 C | 25 | 1412000 |
| LH-26123 | 2026-08-03 08:28 | 2026-08-03 14:53 | RT5396 | Onc biologic, 2-8 C | 26 | 1364000 |
| LH-26124 | 2026-08-03 10:18 | 2026-08-03 15:52 | RT5374 | Anti-infective vials, CRT | 14 | 2111000 |
| LH-26125 | 2026-08-03 11:04 | 2026-08-03 17:54 | RT5388 | Anti-infective vials, CRT | 19 | 3772000 |
| LH-26126 | 2026-08-03 11:22 | 2026-08-03 14:48 | RT5339 | Ophthalmic injectables, CRT | 19 | 2223000 |

… (73 more rows in the original file)

**Sheet: Asset Register**

| Asset register, Building 4 (extract) |   |   |   |   |   |
|---|---|---|---|---|---|
| Consequence classes assigned by the Enterprise Risk Committee, 06/18/2026. Classes are defined in SEC-STD-04. |   |   |   |   |   |
| Asset | Location | Loss event | Consequence class | Basis | Financial loss if it happens (\$) |
| Schedule II finished product | 4-118 / 4-118A | Bulk theft by burglary | B | About 212,000 units at average holding, public harm from diversion, replacement and supply interruption | 11800000 |
| Schedule II finished product | 4-118 / 4-118A | Repeated diversion in small quantities | C | Registration exposure, patient and employee harm, investigation cost | 1600000 |
| Loaded trailer | Truck yard | Theft of one trailer | C | Average invoice value Q3; largest load noted in log | 2400000 |
| Oncology biologic, finished | 4-131 | Tampering, product reaches patients | A | Up to 9,000 doses exposed | not estimated |
| Oncology biologic, finished | 4-131 | Tampering or intrusion, lots held and destroyed before release | B | QA-SOP-118: a confirmed unauthorized entry to B4 places all lots in 4-131 on hold for inspection. Normal release is 14 days after receipt into 4-131. | 10400000 |

## 12\_2024\_Security\_Review\_Summary.pdf

[Open the file](inputs/12_2024_Security_Review_Summary.pdf) · PDF, 4 KB

```
PCP-24-038    Confidential to client
Page 1
Security Review, Building 4: Summary
Prepared for Manzano Sterile Manufacturing by Pinon Crest Protection Associates
Reviewer: Nicole Spencer, CPP. May 17, 2024. Reference PCP-24-038
Overall finding
Building 4 is well protected for its use. The Schedule II vault in particular benefits from layered detection, a
rated vault door and a fast on-site response. We rate one item Medium and three Low.
Asset and concern
Rating
Basis
Vault 4-118, burglary
Low
Probability of interruption 0.95. See next table.
Vault 4-118, employee diversion
Low
Two-person entry rule and weekly counts are in place. Not tested.
Truck yard, trailer theft
Low
Fenced yard, gate alarm, cameras and an officer response
averaging under four minutes.
Cold room 4-131, tampering
Medium
Card access and dock motion detection are in place. Consequence
to patients would be high.
Vault burglary: values used
Input
Value
Source
Fence detection
0.92
2023 sensor commissioning tests
Door D-07 detection
0.95
2023 sensor commissioning tests
Corridor motion detection
0.92
2023 sensor commissioning tests
Vault door detection
0.90
2023 sensor commissioning tests
Vault interior detection
0.95
2023 sensor commissioning tests
Probability of communication
0.95
Usual value
Delay, vault door D-18
600 s
10-minute rating, manufacturer label
Delay, open cages and load
300 s
Estimate agreed with site
Delay, withdrawal from site
90 s
Estimate agreed with site
Response time
205 s, standard deviation 30%
Average of contract officer drills, 2023
The path modeled runs from the east fence through D-07 and corridor C1 to vault door D-18. The vault shell
is 8-inch reinforced concrete with seismic detection, so the door is the point of entry considered.
Method
Two-day site visit in April 2024, interviews with security, facilities and controlled substances staff, review
of commissioning records, and a single-path interruption estimate for the vault. Ratings for the other three
items were assigned by reviewer judgment on a High, Medium and Low scale. The review reflects
conditions in April 2024. Alarm records were not requested. Attack frequency was not estimated.
```
