# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CTPA\_data\_standard\_v2.3.docx

[Open the file](inputs/CTPA_data_standard_v2.3.docx) · Word document, 41 KB

Calapooya Timberland Patrol Association, Eugene, Oregon  
Version 2.3, December 2025. Kept by Julie Lee. Approved by Samantha Shaw.

#### 1. The incident master

CTPA_incident_master.xlsx is the database of record. Each month the previous month's source files are loaded as one batch, named for the month (2026-01). The web map layer is cut from it afterward.

| **Sheet**       | **What is in it**                                                                 |
|-----------------|-----------------------------------------------------------------------------------|
| **Incidents**   | One row per event, in INC_ID order.                                               |
| **Vehicles**    | One row per vehicle with a full or partial plate, tied to the incident by INC_ID. |
| **Source Xref** | One row for every source row received, and what became of it.                     |
| **Codes**       | Code lists, with the priority order for incident types.                           |
| **Load Log**    | One row per batch.                                                                |

#### 2. Source files

[TABLE]

#### 3. What gets loaded

- Load every incident on member, BLM or Forest Service ground in the patrol area that was reported in the batch month, even if it happened earlier.

- Do not load patrol checks, test records, or sheriff's cases on non-member private ground (LANDOWNER = OTH). They still get a Source Xref line, with the reason in REMARK.

#### 4. One event, one row

The same event often comes in from two or three sources. Match on case number first. With no case number, match on the same gate or section, the same date or overlapping time window, and the same thing described.

- All matching rows become one incident. Section 5 says which source wins for each field.

- If the event was loaded in an earlier batch, update that row. Keep its INC_ID and LOAD_BATCH. The Xref action is UPDATED.

- A patrol record can quote a case number that has not reached us in an extract yet. Fill LEA_CASE, but do not count LEA as a source until its row arrives.

#### 5. Incidents fields

| **Field**                | **Rule**                                                                                                                                  | **When sources are combined**                      |
|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| **INC_ID**               | CTPA-YYYY-NNNN. YYYY is the batch year. Number on from the last record, in INC_DATE then INC_TIME order, blank times last in the day.     | Keep one.                                          |
| **INC_DATE, INC_TIME**   | Start of the time window if there is one, otherwise when it was seen or found. Pacific local, 24-hour. Leave the time blank if not given. | Earliest.                                          |
| **RPT_DATE**             | Date it was reported: patrol observed date, LEA RPT_DATE, member submitted date.                                                          | Earliest.                                          |
| **TYPE_CODE**            | Section 7.                                                                                                                                | Highest priority that fits.                        |
| **LANDOWNER, ZONE, TRS** | From the section the incident falls in. TRS is written 16S-01W-10.                                                                        |                                                    |
| **LAT, LON, LOC_PREC**   | WGS84 decimal degrees, 5 places. Section 6.                                                                                               | Best precision. If tied, PAT, then MBR, then LEA.  |
| **GATE_ID**              | Any gate named by a source.                                                                                                               | Keep it even if the point came from GPS.           |
| **LOC_DESC**             | Short. Road and milepost, or gate.                                                                                                        |                                                    |
| **NARRATIVE**            | What happened, what was taken or damaged, what was done. Under 250 characters.                                                            | Keep useful facts from each source.                |
| **EST_LOSS**             | Whole dollars. Blank if not given, never zero.                                                                                            | LEA, then PAT, then MBR. Do not add them together. |
| **SOURCES, SRC_REF**     | Source codes and reference numbers, separated by "; " in the order PAT, LEA, MBR. The reference is rec_no, CASE_NO or Ref.                | List each once, including app repeats.             |
| **LEA_CASE**             | Sheriff's case number.                                                                                                                    |                                                    |
| **EVAL, HANDLING**       | Section 8.                                                                                                                                |                                                    |
| **STATUS**               | O or C. Patrol status as given. LEA: OPEN and ACTIVE-HOLD are O, SUSP and CLRD are C. Member-only reports start as O.                     | LEA, then PAT.                                     |
| **LOAD_BATCH**           | Batch the record first came in with.                                                                                                      |                                                    |

#### 6. Placing the incident

Use the first of these that works:

| **LOC_PREC** | **Use**                                                                                                                                                                             |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **G**        | Device coordinates, GPS or UTM. A fix more than 1 mile from every section centroid is outside the patrol area, usually because the report was written at the office. Do not use it. |
| **T**        | Coordinates of the named gate, from gate_register.csv.                                                                                                                              |
| **S**        | Centroid of the section given, from section_lookup.csv.                                                                                                                             |

For G points, TRS is the section whose centroid is nearest. LANDOWNER and ZONE then come from section_lookup.csv.

#### 7. Type codes

If more than one code fits, use the one with the highest priority on the Codes sheet (1 is highest). A gate cut to get at cedar is TMBR, not GATE.

| **Patrol category** | **ORS on the sheriff's extract**            | **Code**                              |
|---------------------|---------------------------------------------|---------------------------------------|
| **Theft**           | 164.043, 164.045, 164.055, 164.215          | By what was taken: TMBR, METL or THEQ |
| **Gate/lock**       | 164.345, 164.354, 164.365 if a gate or lock | GATE                                  |
| **Vandalism**       | 164.345, 164.354, 164.365 otherwise         | VAND                                  |
| **Dumping**         | 164.805                                     | DUMP                                  |
| **Trespass**        | 164.245, 164.255                            | TRES                                  |
| **Forest products** | 164.813                                     | FRPR                                  |
| **Camp**            |                                             | CAMP                                  |
| **Vehicle**         | 164.135, 819.100, vehicle left on the land  | ABVH                                  |
| **Shooting**        | 166.630                                     | SHOT                                  |
| **Fire**            | 164.315, 164.335                            | FIRE                                  |
| **Wildlife**        | 498.002                                     | POCH                                  |
| **Suspicious**      | INFO                                        | SUSP                                  |

Member issue types are free choice on the form, so code those from the description. METL covers culverts, copper, signs and scrap. Batteries and electronics are THEQ.

#### 8. EVAL and HANDLING

| **Where it came from**                  | **EVAL**                                                                  |
|-----------------------------------------|---------------------------------------------------------------------------|
| **Patrol, basis Observed**              | A2                                                                        |
| **Sheriff's case**                      | A2                                                                        |
| **Member report**                       | B2                                                                        |
| **Patrol, basis Reported to officer**   | B3                                                                        |
| **Patrol, basis Tip line**              | F6                                                                        |
| **Two or more different sources agree** | Best letter of the sources, then 1. An app repeat is not a second source. |

EVAL starts with batch 2025-03. Earlier records were not scored.

| **HANDLING** | **Use when**                                                                                                     |
|--------------|------------------------------------------------------------------------------------------------------------------|
| **R**        | Sheriff's disposition is ACTIVE-HOLD, or patrol le_hold is Y. Change it to M when the sheriff releases the hold. |
| **I**        | EVAL is F6.                                                                                                      |
| **M**        | Everything else.                                                                                                 |

#### 9. Vehicles and personal details

- Plates, phone numbers and names never go in NARRATIVE or LOC_DESC. They stay in the source record. Say "driver", "caller" or the vehicle description.

- Every full or partial plate in a source gets a Vehicles row: next VEH_ID, plate as given, state, color, make and model. One row per vehicle per incident.

- ROLE is A for a vehicle that was abandoned, burned or recovered, S for any other.

#### 10. Source Xref and Load Log

- Xref: one line per source row in the batch, sorted PAT, LEA, MBR and then by reference. ACTION is NEW for the row an incident is built from (the first in PAT, LEA, MBR order), MERGED for other rows folded into it, UPDATED for rows applied to an earlier batch, NOT LOADED for the rest.

- Mark app repeats "App double sync" and supplements "SUPP 1" in REMARK.

- Load Log: NEW + MERGED + UPDATED + NOT_LOADED must equal TOTAL_ROWS. RECORDS_AFTER is the Incidents row count after the load. Put anything the next person should know in NOTES.

#### 11. Web map layer

- File name webmap_incidents_YYYY-MM.geojson, for the batch month. GeoJSON points, WGS84, longitude first, in INC_ID order, same properties as the month before.

- Rolling 12 months by INC_DATE, ending on the last day of the batch month.

- HANDLING = M only. No narrative, loss, case number or vehicle information.

## CTPA\_incident\_master.xlsx

[Open the file](inputs/CTPA_incident_master.xlsx) · Excel workbook, 162 KB

**Sheet: Incidents**

| INC\_ID | INC\_DATE | INC\_TIME | RPT\_DATE | TYPE\_CODE | LANDOWNER | ZONE | TRS | LAT | LON | LOC\_PREC | GATE\_ID | LOC\_DESC | NARRATIVE | EST\_LOSS | SOURCES |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CTPA-2025-0001 | 2025-01-01 | 08:25 | 2025-01-01 | SHOT | RRT | ROW | 20S-03W-30 | 43.8074 | -123.099 | G |   | Silk Cr Rd spur 680 | Trees shot down at landing, several hundred rounds of brass. Nobody there. |   | PAT |
| CTPA-2025-0002 | 2025-01-02 | 09:50 | 2025-01-03 | DUMP | MHT | MOH | 15S-01E-12 | 44.2812 | -122.632 | S |   | Crooked Cr mainline pit | 14 tires stacked by the rock pile. Looks like a shop cleanout. |   | LEA |
| CTPA-2025-0003 | 2025-01-02 | 09:55 | 2025-01-02 | SHOT | MHT | MOH | 15S-01W-33 | 44.2206 | -122.818 | G | G-101 | Shotgun Cr Rd at gate | Leave trees shot down at pit, several hundred rounds of brass. Nobody there. |   | PAT |
| CTPA-2025-0004 | 2025-01-02 | 12:00 | 2025-01-02 | SUSP | DHT | MCK | 17S-02E-19 | 44.0764 | -122.613 | G |   | Bear Cr mainline MP 1 | Black Jeep Cherokee parked at gate, lights off before crew arrived. Nothing missing. |   | PAT |
| CTPA-2025-0005 | 2025-01-02 | 18:10 | 2025-01-02 | THEQ | MHT | MOH | 16S-01E-08 | 44.1908 | -122.707 | G |   | Upper Mill Cr Rd MP 7 | Tool trailer broken into, sockets, impacts, grease gun missing. Contractor has list. | 180 | PAT |
| CTPA-2025-0006 | 2025-01-03 | 06:50 | 2025-01-03 | GATE | SCT | SIU | 17S-07W-28 | 44.065 | -123.532 | G | G-503 | Chickahominy Cr Rd 0.3 mi past gate | Fence next to gate dragged aside for a bypass. Member will rebuild. | 120 | PAT |
| CTPA-2025-0007 | 2025-01-03 | 18:05 | 2025-01-03 | GATE | MHT | MOH | 15S-02W-12 | 44.2804 | -122.88 | G | G-109 | Johnson Cr Rd just inside gate | Lock cut, chain gone. Member to send new lock. | 60 | PAT; LEA |
| CTPA-2025-0008 | 2025-01-03 |   | 2025-01-03 | DUMP | MHT | MOH | 15S-02W-07 | 44.2804 | -122.975 | G | G-103 | Cartwright Cr Rd 0.2 mi past gate | Fridge and freezer shot up in the pit. Freon lines cut. | 400 | PAT |
| CTPA-2025-0009 | 2025-01-05 | 12:20 | 2025-01-05 | GATE | MHT | MOH | 15S-01E-29 | 44.2408 | -122.708 | G | G-108 | Owl Cr Rd just inside gate | Epoxy in lock. Cut off and replaced. | 1400 | PAT |
| CTPA-2025-0010 | 2025-01-05 |   | 2025-01-05 | DUMP | MHT | MOH | 15S-01W-33 | 44.22 | -122.819 | G | G-101 | Shotgun Cr Rd at gate | Household trash, approx 6 yd, in the turnout. No ID in pile. |   | PAT |
| CTPA-2025-0011 | 2025-01-06 | 13:20 | 2025-01-06 | FRPR | SCT | SIU | 18S-08W-10 | 44.0215 | -123.634 | G |   | Turner Cr Rd MP 2.6 | Firewood cutters on down alder, 3 cord. BLM permit, wrong ground. Warned, unloaded. |   | PAT |
| CTPA-2025-0012 | 2025-01-06 | 14:42 | 2025-01-06 | ABVH | MHT | MOH | 15S-02W-07 | 44.2806 | -122.976 | G | G-103 | Cartwright Cr Rd gate | Older brown Chevy Suburban, windows out, on landing. VIN plate gone. |   | PAT |
| CTPA-2025-0013 | 2025-01-06 | 19:05 | 2025-01-06 | CAMP | SCT | SIU | 18S-08W-13 | 44.0085 | -123.603 | G | G-507 | Knowles Cr Rd at gate | Tarp camp, 3 people, est 4 wks. Cooperative, will move. |   | PAT |
| CTPA-2025-0014 | 2025-01-08 | 08:05 | 2025-01-08 | VAND | DHT | MOH | 16S-01E-28 | 44.1466 | -122.692 | G |   | Upper Mill Cr Rd spur 920 | 32 young fir topped at edge of unit. Member told. | 4200 | PAT |
| CTPA-2025-0015 | 2025-01-08 | 16:40 | 2025-01-08 | DUMP | WFR | FCL | 18S-01E-14 | 44.0105 | -122.651 | T | G-302 | Little Fall Cr Rd 0.2 mi past gate | Tip: landscaper dumping at the pit. No vehicle given. Not verified. |   | PAT |
| CTPA-2025-0016 | 2025-01-09 | 15:05 | 2025-01-09 | GATE | RRT | ROW | 20S-03W-36 | 43.7927 | -122.997 | G | G-403 | Silk Cr Rd at gate | Epoxy in lock. Third time here since summer. |   | PAT |
| CTPA-2025-0017 | 2025-01-09 |   | 2025-01-09 | TRES | SCT | SIU | 18S-08W-06 | 44.0353 | -123.698 | S |   | Knowles Cr Rd pit | Trail cam shows side-by-side bypassing gate at 1:38 AM. No plate. |   | PAT; LEA |
| CTPA-2025-0018 | 2025-01-10 | 09:45 | 2025-01-11 | CAMP | MHT | MOH | 15S-01E-10 | 44.2813 | -122.673 | S |   | Owl Cr Rd landing | Tarp camp, 1 people, est 5 wks. Notice posted. |   | LEA |
| CTPA-2025-0019 | 2025-01-10 | 12:35 | 2025-01-10 | TRES | WFR | ROW | 20S-03W-10 | 43.8456 | -123.029 | G |   | Weaver Rd pit | Tan GMC Sierra parked behind locked gate. Driver said he was scouting. |   | PAT |
| CTPA-2025-0020 | 2025-01-10 |   | 2025-01-10 | TRES | RRT | ROW | 21S-02W-08 | 43.7606 | -122.957 | G | G-404 | Upper Mosby Cr Rd just inside gate | Horse riders (2) building trail in young plantation. Warned. |   | PAT; MBR |
| CTPA-2025-0021 | 2025-01-11 | 07:35 | 2025-01-11 | THEQ | DHT | MOH | 15S-01W-16 | 44.2693 | -122.809 | G | G-102 | Seeley Cr Rd at gate | Welder leads gone from job trailer. Door kicked. | 400 | PAT; LEA |
| CTPA-2025-0022 | 2025-01-11 | 09:50 | 2025-01-11 | SHOT | DHT | MCK | 17S-02E-04 | 44.1238 | -122.566 | G | G-207 | Bear Cr mainline at gate | 3 people shooting across road. Backstop ok, trash everywhere. |   | PAT |
| CTPA-2025-0023 | 2025-01-11 | 16:45 | 2025-01-11 | TMBR | SCT | SIU | 18S-08W-13 | 44.0092 | -123.603 | G | G-507 | Knowles Cr Rd 0.2 mi past gate | Log load left unit without ticket, self-loader. Branding hammer mark checked at mill, no match. | 7500 | PAT |
| CTPA-2025-0024 | 2025-01-13 | 19:20 | 2025-01-13 | FRPR | MHT | MOH | 15S-02W-25 | 44.2401 | -122.878 | G |   | Cartwright Cr Rd MP 8 | Adult male w/ saw on down alder, 2 cord. Expired permit. Warned, unloaded. |   | PAT; LEA |
| CTPA-2025-0025 | 2025-01-14 | 09:15 | 2025-01-14 | TRES | ECT | SIU | 19S-05W-05 | 43.9512 | -123.317 | T | G-508 | Norris Cr Rd at gate | Trail runners (7) building trail in young plantation. Warned. |   | PAT |
| CTPA-2025-0026 | 2025-01-15 | 12:50 | 2025-01-15 | DUMP | MHT | MOH | 15S-01W-04 | 44.3 | -122.821 | G |   | Seeley Cr Rd MP 5.0 | Tip: landscaper dumping loads up the hill. No vehicle given. Not verified. |   | PAT |
| CTPA-2025-0027 | 2025-01-15 | 17:12 | 2025-01-15 | CAMP | SCT | SIU | 18S-08W-05 | 44.0369 | -123.68 | G |   | Turner Cr Rd pit | Vacated camp, 2 yd trash and a generator frame. Flagged. |   | PAT |
| CTPA-2025-0028 | 2025-01-16 | 13:15 | 2025-01-16 | TMBR | DHT | MCK | 16S-02E-09 | 44.1914 | -122.574 | G | G-201 | Marten Cr Rd 0.2 mi past gate | Four western redcedar split for shakes on site. Sawdust 2-3 days old. Stumps flagged. |   | PAT; LEA |
| CTPA-2025-0029 | 2025-01-16 | 20:30 | 2025-01-16 | THEQ | SCT | SIU | 17S-06W-06 | 44.1209 | -123.464 | T | G-501 | Noti Cr Rd 0.1 mi past gate | Job box emptied, 2 saws, impact gun and 3 cans saw gas gone. Pry marks on lid. | 180 | LEA; MBR |
| CTPA-2025-0030 | 2025-01-17 | 10:50 | 2025-01-17 | THEQ | RRT | ROW | 21S-03W-26 | 43.7142 | -123.014 | G | G-408 | Martin Cr Rd 0.3 mi past gate | Trail cams (4) pulled off trees near gate. Cell unit last photo shows gloved hand. | 180 | PAT; LEA |
| CTPA-2025-0031 | 2025-01-17 | 14:00 | 2025-01-17 | VAND | DHT | MCK | 17S-02E-32 | 44.049 | -122.591 | G |   | Goodpasture Rd spur 780 | Mud bogging in landing, approx 1 ac torn up. Seedlings lost. |   | PAT; LEA |
| CTPA-2025-0032 | 2025-01-17 | 18:05 | 2025-01-18 | TMBR | DHT | MCK | 17S-03E-36 | 44.0492 | -122.394 | T | G-209 | Elk Cr mainline at gate | 12 sorts of hemlock missing from roadside deck. Self-loader tracks. | 4200 | LEA |
| CTPA-2025-0033 | 2025-01-18 | 06:10 | 2025-01-18 | METL | WFR | ROW | 22S-01W-16 | 43.6566 | -122.817 | G |   | Sharps Cr Rd spur 500 | Aluminum signs removed. Torch used. | 4800 | PAT |
| CTPA-2025-0034 | 2025-01-18 | 12:45 | 2025-01-18 | TMBR | WFR | FCL | 19S-01E-26 | 43.8891 | -122.653 | G | G-306 | Winberry Cr Rd gate | Tip: maple being cut at night, sold to a mill out of county. Anonymous, not verified. |   | PAT |
| CTPA-2025-0035 | 2025-01-18 |   | 2025-01-18 | THEQ | MHT | MCK | 17S-03E-20 | 44.0784 | -122.473 | G |   | Quartz Cr Rd MP 3 | Chokers and haywire missing from landing. Counted Thursday. | 1200 | PAT; LEA |
| CTPA-2025-0036 | 2025-01-19 | 14:20 | 2025-01-19 | GATE | DHT | MCK | 17S-02E-04 | 44.1247 | -122.567 | G | G-207 | Bear Cr mainline 0.3 mi past gate | Gate arm rammed, post leaning. Still closes. Tow strap left on arm. | 350 | MBR |
| CTPA-2025-0037 | 2025-01-21 | 13:55 | 2025-01-21 | DUMP | DHT | MCK | 16S-02E-09 | 44.1928 | -122.573 | G |   | Marten Cr Rd pit | Box spring, dresser, broken TV dumped on spur. Crew will haul. |   | PAT; MBR |
| CTPA-2025-0038 | 2025-01-21 |   | 2025-01-21 | DUMP | MHT | MOH | 15S-02W-12 | 44.281 | -122.879 | G | G-109 | Johnson Cr Rd just inside gate | 18 tires rolled down the bank. Looks like a shop cleanout. | 150 | PAT |
| CTPA-2025-0039 | 2025-01-22 | 07:25 | 2025-01-22 | VAND | MHT | MOH | 15S-02W-07 | 44.281 | -122.976 | G | G-103 | Cartwright Cr Rd gate | Hunter info sign shot up. Holes are .22 and 12 ga. |   | PAT |
| CTPA-2025-0040 | 2025-01-22 | 09:40 | 2025-01-23 | THEQ | DHT | MCK | 17S-02E-10 | 44.1077 | -122.552 | S |   | Goodpasture Rd MP 1.7 | Three saws and climbing gear taken from crew truck. Serials given to LCSO. | 5200 | LEA; MBR |
| CTPA-2025-0041 | 2025-01-23 | 10:10 | 2025-01-23 | TRES | SCT | SIU | 18S-08W-34 | 43.9626 | -123.637 | S |   | Knowles Cr Rd landing | 4 quads behind gate. Contacted, said gate was open. |   | PAT |
| CTPA-2025-0042 | 2025-01-23 | 17:15 | 2025-01-23 | FRPR | RRT | ROW | 21S-02W-08 | 43.7605 | -122.958 | G | G-404 | Upper Mosby Cr Rd gate | Two males cutting firewood in slash pile, 1 cord. Expired permit. Let off with warning. |   | PAT; MBR |
| CTPA-2025-0043 | 2025-01-23 | 18:50 | 2025-01-23 | GATE | WFR | FCL | 18S-02E-13 | 44.0093 | -122.513 | G | G-303 | Andy Cr Rd at gate | Log barrier next to gate moved for a bypass. Member will rebuild. | 45 | PAT |
| CTPA-2025-0044 | 2025-01-23 |   | 2025-01-23 | TRES | WFR | FCL | 19S-01E-32 | 43.8729 | -122.711 | G |   | Pioneer Pk Rd landing | Trail cam shows side-by-side bypassing gate at 3:25 AM. Tracks go around tank trap. |   | PAT |
| CTPA-2025-0045 | 2025-01-24 | 12:12 | 2025-01-24 | TRES | ECT | SIU | 19S-05W-31 | 43.8793 | -123.339 | G |   | Territorial Hwy MP 9.9 | Tan GMC Sierra bypassed gate through cut bank. Second contact this year. |   | PAT |
| CTPA-2025-0046 | 2025-01-25 | 08:50 | 2025-01-25 | CAMP | SCT | SIU | 18S-06W-34 | 43.9582 | -123.393 | G |   | Panther Cr Rd MP 6 | Converted bus on spur, occupied, 2 adults. Told to move by Friday. |   | PAT; LEA |
| CTPA-2025-0047 | 2025-01-25 | 09:42 | 2025-01-25 | SUSP | RRT | ROW | 20S-01W-34 | 43.7926 | -122.792 | G |   | Anthony Cr Rd spur 530 | Blue Subaru Outback parked at gate, lights off before crew arrived. Driver said lost. |   | PAT; MBR |
| CTPA-2025-0048 | 2025-01-27 | 10:35 | 2025-01-27 | FRPR | RRT | ROW | 20S-02W-24 | 43.8168 | -122.875 | G | G-402 | Garoutte Rd just inside gate | Adult male w/ saw in maple patch, 3 cord. No permit. Let off with warning. |   | PAT |
| CTPA-2025-0049 | 2025-01-27 | 20:35 | 2025-01-27 | GATE | SCT | SIU | 18S-08W-13 | 44.0085 | -123.601 | G | G-507 | Knowles Cr Rd gate | Gate arm pulled off hinge. Still closes. | 350 | PAT |
| CTPA-2025-0050 | 2025-01-28 | 12:00 | 2025-01-28 | FRPR | SCT | SIU | 18S-05W-24 | 43.9872 | -123.234 | G |   | Wolf Cr Rd landing | Salal pickers, 7 people, permit for other ownership. Bunches seized, returned to member. |   | PAT |
| CTPA-2025-0051 | 2025-01-28 | 12:30 | 2025-01-28 | THEQ | ECT | SIU | 20S-05W-06 | 43.8616 | -123.335 | S |   | Gowdyville Rd spur 700 | Harvester head computer stolen from processor cab. Serial entered by contractor. | 5200 | LEA |
| CTPA-2025-0052 | 2025-01-29 | 13:55 | 2025-01-29 | DUMP | SCT | SIU | 17S-06W-07 | 44.1071 | -123.458 | S |   | Wildcat Cr Rd pit | Grow waste: pots, soil bags and irrigation line at pullout. Flagged for pickup. | 250 | LEA |
| CTPA-2025-0053 | 2025-01-30 | 10:25 | 2025-01-30 | VAND | MHT | MOH | 15S-02W-19 | 44.2553 | -122.972 | G |   | Cartwright Cr Rd MP 10 | Processor lights smashed. Contractor on scene. | 4200 | PAT; LEA |
| CTPA-2025-0054 | 2025-01-30 | 12:40 | 2025-01-30 | THEQ | ECT | SIU | 20S-05W-06 | 43.8655 | -123.332 | G | G-512 | Letz Cr Rd just inside gate | Crew truck gas tank drilled at unit, 20 gal out. Drain pan left. | 410 | PAT |
| CTPA-2025-0055 | 2025-01-30 | 18:00 | 2025-01-30 | VAND | RRT | ROW | 21S-03W-26 | 43.7148 | -123.014 | T | G-408 | Martin Cr Rd just inside gate | 34 young fir topped at edge of unit. Member told. | 4200 | MBR |
| CTPA-2025-0056 | 2025-01-31 | 09:42 | 2025-01-31 | TRES | SCT | SIU | 17S-06W-04 | 44.1174 | -123.422 | G |   | Wildcat Cr Rd spur 500 | Horse riders (6) using haul road during log truck hours. Educated on permit. |   | PAT |
| CTPA-2025-0057 | 2025-01-31 | 12:20 | 2025-01-31 | TMBR | ECT | SIU | 19S-06W-34 | 43.8714 | -123.4 | G |   | Oxbow Rd MP 11 | 11 fir logs missing from cold deck. Crew counted Friday. | 600 | PAT |
| CTPA-2025-0058 | 2025-01-29 | 16:40 | 2025-02-01 | TMBR | SCT | SIU | 18S-07W-36 | 43.9627 | -123.474 | G | G-506 | Whittaker Cr Rd 0.1 mi past gate | 14 fir logs missing from roadside deck. Deck paint brand noted. | 4200 | PAT; LEA |
| CTPA-2025-0059 | 2025-01-30 | 17:42 | 2025-02-01 | DUMP | ECT | SIU | 20S-06W-34 | 43.7888 | -123.394 | S |   | Upper Siuslaw Rd spur 410 | Deck lumber w/ nails, 8 yd, contractor type load. | 250 | PAT; LEA |

… (716 more rows and more columns in the original file)

**Sheet: Vehicles**

| VEH\_ID | INC\_ID | PLATE | STATE | DESCRIPTION | ROLE |
|---|---|---|---|---|---|
| V-0001 | CTPA-2025-0012 | 556 GAZ | OR | Older brown Chevy Suburban | A |
| V-0002 | CTPA-2025-0064 | 314 ERZ | OR | Primer-gray Ford F-150 | A |
| V-0003 | CTPA-2025-0070 | 779 CXE | OR | Black Jeep Cherokee | S |
| V-0004 | CTPA-2025-0079 | 773 VFA | OR | Red Dodge Dakota | A |
| V-0005 | CTPA-2025-0082 | UKL3176 | CA | Black Jeep Cherokee | S |
| V-0006 | CTPA-2025-0103 | 955 KNH | OR | Green Ford Ranger | A |
| V-0007 | CTPA-2025-0118 | 885 JWA | OR | Tan GMC Sierra | S |
| V-0008 | CTPA-2025-0146 | 233 UWU | OR | Tan GMC Sierra | A |
| V-0009 | CTPA-2025-0163 | 356 MRL | OR | Green Ford Ranger | S |
| V-0010 | CTPA-2025-0165 | 795 FVX | OR | Silver Toyota Tacoma | A |
| V-0011 | CTPA-2025-0168 | 674 MVL | OR | Tan GMC Sierra | S |
| V-0012 | CTPA-2025-0197 | VAC4278 | WA | Blue Subaru Outback | A |
| V-0013 | CTPA-2025-0210 | 283 KJC | OR | Blue Ford Explorer | A |
| V-0014 | CTPA-2025-0214 | 759 CVW | OR | Gray Nissan Frontier | S |
| V-0015 | CTPA-2025-0227 | 911 ??? | OR | Green Ford Ranger | S |
| V-0016 | CTPA-2025-0266 | 891 ??? | OR | Black Jeep Cherokee | A |
| V-0017 | CTPA-2025-0270 | 891 WVB | OR | White Chevy Silverado | S |
| V-0018 | CTPA-2025-0283 | 773 KXN | OR | Tan GMC Sierra | S |
| V-0019 | CTPA-2025-0305 | 572 ??? | OR | Maroon Honda CR-V | S |
| V-0020 | CTPA-2025-0306 | 584 WRM | OR | Maroon Honda CR-V | S |
| V-0021 | CTPA-2025-0309 | 363 RAD | OR | Silver Toyota Tacoma | S |
| V-0022 | CTPA-2025-0319 | 250 ??? | OR | Older brown Chevy Suburban | S |
| V-0023 | CTPA-2025-0348 | 857 TXJ | OR | White Ford F-250 flatbed | S |
| V-0024 | CTPA-2025-0360 | RMB6210 | WA | Older brown Chevy Suburban | S |
| V-0025 | CTPA-2025-0369 | 774 YYE | OR | Primer-gray Ford F-150 | S |
| V-0026 | CTPA-2025-0381 | 192 MDS | OR | Red Dodge Dakota | S |
| V-0027 | CTPA-2025-0384 | 935 PSE | OR | White box van | S |
| V-0028 | CTPA-2025-0388 | 857 ??? | OR | Primer-gray Ford F-150 | S |
| V-0029 | CTPA-2025-0404 | 988 TCJ | OR | White box van | A |
| V-0030 | CTPA-2025-0427 | 716 GXP | OR | Gold Toyota 4Runner | S |
| V-0031 | CTPA-2025-0438 | 906 DYF | OR | Maroon Honda CR-V | S |
| V-0032 | CTPA-2025-0442 | 704 GTF | OR | White box van | S |
| V-0033 | CTPA-2025-0445 | 238 GNP | OR | Blue Ford Explorer | S |
| V-0034 | CTPA-2025-0448 | 349 VZE | OR | Maroon Honda CR-V | A |
| V-0035 | CTPA-2025-0453 | 359 NKW | OR | Older brown Chevy Suburban | S |
| V-0036 | CTPA-2025-0464 | 150 BDX | OR | Gray Nissan Frontier | S |
| V-0037 | CTPA-2025-0492 | 707 XFG | OR | Blue Subaru Outback | S |
| V-0038 | CTPA-2025-0504 | 468 THT | OR | Tan GMC Sierra | A |
| V-0039 | CTPA-2025-0505 | 540 JTU | OR | White box van | A |
| V-0040 | CTPA-2025-0513 | 227 LVA | OR | White Chevy Silverado | S |
| V-0041 | CTPA-2025-0517 | 480 VMK | OR | Silver Toyota Tacoma | A |
| V-0042 | CTPA-2025-0531 | 535 BVQ | OR | White box van | S |
| V-0043 | CTPA-2025-0534 | 962 TQB | OR | Blue Subaru Outback | A |
| V-0044 | CTPA-2025-0537 | 185 TFW | OR | Tan GMC Sierra | S |
| V-0045 | CTPA-2025-0569 | 182 SZZ | OR | Gray Nissan Frontier | S |
| V-0046 | CTPA-2025-0571 | 671 KKD | OR | Dark green Subaru Forester | A |
| V-0047 | CTPA-2025-0578 | 983 NQJ | OR | Dark green Subaru Forester | A |
| V-0048 | CTPA-2025-0614 | 922 QCS | OR | Dark green Subaru Forester | S |
| V-0049 | CTPA-2025-0618 | 953 LYJ | OR | Tan GMC Sierra | A |
| V-0050 | CTPA-2025-0621 | 848 FXL | OR | Black Jeep Cherokee | A |
| V-0051 | CTPA-2025-0627 | 458 HYX | OR | Silver Toyota Tacoma | S |
| V-0052 | CTPA-2025-0637 | 930 MMS | OR | Silver Toyota Tacoma | A |
| V-0053 | CTPA-2025-0651 | 446 HTQ | OR | Gray Nissan Frontier | S |
| V-0054 | CTPA-2025-0655 | 726 FJX | OR | Primer-gray Ford F-150 | S |
| V-0055 | CTPA-2025-0659 | 409 BMY | OR | Tan GMC Sierra | S |
| V-0056 | CTPA-2025-0665 | 570 AHB | OR | Green Ford Ranger | S |
| V-0057 | CTPA-2025-0669 | 796 CAV | OR | Gray Nissan Frontier | S |
| V-0058 | CTPA-2025-0684 | 907 LQS | OR | Green Ford Ranger | S |
| V-0059 | CTPA-2025-0688 | KZQ6415 | WA | White box van | S |

… (6 more rows in the original file)

**Sheet: Source Xref**

| BATCH | SOURCE | SRC\_REF | ACTION | INC\_ID | REMARK |
|---|---|---|---|---|---|
| 2025-01 | PAT | P25-0002 | NEW | CTPA-2025-0001 |   |
| 2025-01 | PAT | P25-0004 | NEW | CTPA-2025-0003 |   |
| 2025-01 | PAT | P25-0005 | NEW | CTPA-2025-0004 |   |
| 2025-01 | PAT | P25-0006 | NEW | CTPA-2025-0005 |   |
| 2025-01 | PAT | P25-0007 | NEW | CTPA-2025-0006 |   |
| 2025-01 | PAT | P25-0008 | NEW | CTPA-2025-0007 |   |
| 2025-01 | PAT | P25-0009 | MERGED | CTPA-2025-0007 | App double sync |
| 2025-01 | PAT | P25-0011 | NEW | CTPA-2025-0008 |   |
| 2025-01 | PAT | P25-0013 | NEW | CTPA-2025-0009 |   |
| 2025-01 | PAT | P25-0014 | MERGED | CTPA-2025-0009 | App double sync |
| 2025-01 | PAT | P25-0015 | NEW | CTPA-2025-0010 |   |
| 2025-01 | PAT | P25-0016 | NEW | CTPA-2025-0011 |   |
| 2025-01 | PAT | P25-0018 | NEW | CTPA-2025-0012 |   |
| 2025-01 | PAT | P25-0019 | NEW | CTPA-2025-0013 |   |
| 2025-01 | PAT | P25-0020 | NEW | CTPA-2025-0014 |   |
| 2025-01 | PAT | P25-0021 | NEW | CTPA-2025-0015 |   |
| 2025-01 | PAT | P25-0022 | NEW | CTPA-2025-0016 |   |
| 2025-01 | PAT | P25-0023 | NEW | CTPA-2025-0017 |   |
| 2025-01 | PAT | P25-0024 | NEW | CTPA-2025-0019 |   |
| 2025-01 | PAT | P25-0025 | NEW | CTPA-2025-0020 |   |
| 2025-01 | PAT | P25-0026 | NEW | CTPA-2025-0021 |   |
| 2025-01 | PAT | P25-0027 | NEW | CTPA-2025-0022 |   |
| 2025-01 | PAT | P25-0028 | NEW | CTPA-2025-0023 |   |
| 2025-01 | PAT | P25-0029 | NEW | CTPA-2025-0024 |   |
| 2025-01 | PAT | P25-0030 | NEW | CTPA-2025-0025 |   |
| 2025-01 | PAT | P25-0031 | NEW | CTPA-2025-0026 |   |
| 2025-01 | PAT | P25-0032 | NEW | CTPA-2025-0027 |   |
| 2025-01 | PAT | P25-0034 | NEW | CTPA-2025-0028 |   |
| 2025-01 | PAT | P25-0035 | NEW | CTPA-2025-0030 |   |
| 2025-01 | PAT | P25-0036 | MERGED | CTPA-2025-0030 | App double sync |
| 2025-01 | PAT | P25-0037 | NEW | CTPA-2025-0031 |   |
| 2025-01 | PAT | P25-0039 | NEW | CTPA-2025-0033 |   |
| 2025-01 | PAT | P25-0040 | MERGED | CTPA-2025-0033 | App double sync |
| 2025-01 | PAT | P25-0041 | NEW | CTPA-2025-0034 |   |
| 2025-01 | PAT | P25-0043 | NEW | CTPA-2025-0035 |   |
| 2025-01 | PAT | P25-0044 | NEW | CTPA-2025-0037 |   |
| 2025-01 | PAT | P25-0045 | NEW | CTPA-2025-0038 |   |
| 2025-01 | PAT | P25-0046 | NEW | CTPA-2025-0039 |   |
| 2025-01 | PAT | P25-0047 | NEW | CTPA-2025-0041 |   |
| 2025-01 | PAT | P25-0048 | NEW | CTPA-2025-0042 |   |
| 2025-01 | PAT | P25-0049 | NEW | CTPA-2025-0043 |   |
| 2025-01 | PAT | P25-0050 | NEW | CTPA-2025-0044 |   |
| 2025-01 | PAT | P25-0052 | NEW | CTPA-2025-0045 |   |
| 2025-01 | PAT | P25-0053 | NEW | CTPA-2025-0046 |   |
| 2025-01 | PAT | P25-0054 | NEW | CTPA-2025-0047 |   |
| 2025-01 | PAT | P25-0055 | NEW | CTPA-2025-0048 |   |
| 2025-01 | PAT | P25-0056 | NEW | CTPA-2025-0049 |   |
| 2025-01 | PAT | P25-0057 | NEW | CTPA-2025-0050 |   |
| 2025-01 | PAT | P25-0058 | MERGED | CTPA-2025-0050 | App double sync |
| 2025-01 | PAT | P25-0059 | NEW | CTPA-2025-0053 |   |
| 2025-01 | PAT | P25-0060 | NEW | CTPA-2025-0054 |   |
| 2025-01 | PAT | P25-0061 | NEW | CTPA-2025-0056 |   |
| 2025-01 | PAT | P25-0062 | NEW | CTPA-2025-0057 |   |
| 2025-01 | PAT | P25-0063 | NOT LOADED |   | Patrol check, no incident |
| 2025-01 | PAT | P25-0064 | NOT LOADED |   | Patrol check, no incident |
| 2025-01 | PAT | P25-0065 | NOT LOADED |   | Patrol check, no incident |
| 2025-01 | PAT | P25-0066 | NOT LOADED |   | Patrol check, no incident |
| 2025-01 | LEA | 25-00011 | NOT LOADED |   | Non-member ground |
| 2025-01 | LEA | 25-00049 | NEW | CTPA-2025-0002 |   |

… (979 more rows in the original file)

**Sheet: Codes**

| LIST | CODE | LABEL | PRIORITY | NOTE |
|---|---|---|---|---|
| TYPE | TMBR | Timber theft | 1 |   |
| TYPE | METL | Metal theft | 2 |   |
| TYPE | THEQ | Theft - equipment, tools, other | 3 |   |
| TYPE | FIRE | Illegal or suspicious fire | 4 |   |
| TYPE | POCH | Wildlife / poaching | 5 |   |
| TYPE | VAND | Vandalism | 6 |   |
| TYPE | GATE | Gate or lock damage | 7 |   |
| TYPE | FRPR | Forest products without permit | 8 |   |
| TYPE | DUMP | Illegal dumping | 9 |   |
| TYPE | SHOT | Unsafe or closed-area shooting | 10 |   |
| TYPE | ABVH | Abandoned or burned vehicle | 11 |   |
| TYPE | CAMP | Illegal camp / occupied vehicle | 12 |   |
| TYPE | TRES | Trespass | 13 |   |
| TYPE | SUSP | Suspicious person or vehicle | 14 |   |
| TYPE | OTHR | Other | 15 |   |
| LANDOWNER | MHT | Marcola Hills Timber Co. |   | Member |
| LANDOWNER | DHT | Deerhorn Timberlands LLC |   | Member |
| LANDOWNER | WFR | Winberry Forest Resources |   | Member |
| LANDOWNER | RRT | Row Valley Timber Co. |   | Member |
| LANDOWNER | SCT | Siuslaw Crest Timber LP |   | Member |
| LANDOWNER | ECT | Esmond Tree Farms Inc. |   | Member |
| LANDOWNER | BLM | Bureau of Land Management |   | Not a member |
| LANDOWNER | USF | U.S. Forest Service |   | Not a member |
| LANDOWNER | OTH | Other private (non-member) |   | Not a member |
| ZONE | MOH | Mohawk |   |   |
| ZONE | MCK | McKenzie |   |   |
| ZONE | FCL | Fall Creek - Lost Creek |   |   |
| ZONE | ROW | Row River - Mosby |   |   |
| ZONE | SIU | Siuslaw - Wolf Creek |   |   |
| LOC\_PREC | G | Device coordinates (GPS or UTM) | 1 |   |
| LOC\_PREC | T | Placed at a CTPA gate | 2 |   |
| LOC\_PREC | S | Placed at section centroid | 3 |   |
| SOURCE | PAT | CTPA patrol |   |   |
| SOURCE | LEA | Law enforcement agency |   |   |
| SOURCE | MBR | Member company |   |   |
| EVAL | A | Source reliable |   | First character |
| EVAL | B | Source usually reliable |   | First character |
| EVAL | F | Reliability unknown |   | First character |
| EVAL | 1 | Confirmed by a second source |   | Second character |
| EVAL | 2 | Probably true |   | Second character |
| EVAL | 3 | Possibly true |   | Second character |
| EVAL | 6 | Cannot be judged |   | Second character |
| HANDLING | M | Share with members, goes on web map |   |   |
| HANDLING | I | Internal, unverified tip |   |   |
| HANDLING | R | Restricted, law enforcement hold |   |   |
| STATUS | O | Open |   |   |
| STATUS | C | Closed |   |   |
| VEH\_ROLE | S | Associated with the incident |   |   |
| VEH\_ROLE | A | Abandoned, burned or recovered |   |   |

**Sheet: Load Log**

| BATCH | LOAD\_DATE | LOADED\_BY | PAT\_ROWS | LEA\_ROWS | MBR\_ROWS | TOTAL\_ROWS | NEW | MERGED | UPDATED | NOT\_LOADED | RECORDS\_AFTER | NOTES |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-01 | 2025-02-03 | JL | 57 | 19 | 8 | 84 | 57 | 21 | 0 | 6 | 57 | First batch under data standard v2.0. 2024 and earlier in archive workbook. |
| 2025-02 | 2025-03-03 | JL | 46 | 11 | 11 | 68 | 49 | 15 | 0 | 4 | 106 |   |
| 2025-03 | 2025-04-04 | JL | 57 | 19 | 7 | 83 | 60 | 17 | 0 | 6 | 166 | EVAL column starts with this batch. |
| 2025-04 | 2025-05-05 | JL | 51 | 15 | 10 | 76 | 56 | 15 | 0 | 5 | 222 |   |
| 2025-05 | 2025-06-02 | JL | 55 | 10 | 16 | 81 | 62 | 15 | 0 | 4 | 284 |   |
| 2025-06 | 2025-07-03 | JL | 48 | 18 | 11 | 77 | 58 | 11 | 0 | 8 | 342 |   |
| 2025-07 | 2025-08-04 | JL | 57 | 18 | 15 | 90 | 63 | 20 | 0 | 7 | 405 |   |
| 2025-08 | 2025-09-04 | JL | 56 | 18 | 11 | 85 | 66 | 15 | 0 | 4 | 471 | Gate register refreshed from member GPS. |
| 2025-09 | 2025-10-03 | JL | 50 | 18 | 12 | 80 | 61 | 13 | 0 | 6 | 532 |   |
| 2025-10 | 2025-11-03 | JL | 61 | 20 | 11 | 92 | 68 | 19 | 0 | 5 | 600 |   |
| 2025-11 | 2025-12-02 | JL | 52 | 16 | 11 | 79 | 62 | 15 | 0 | 2 | 662 |   |
| 2025-12 | 2026-01-05 | JL | 46 | 14 | 6 | 66 | 54 | 7 | 0 | 5 | 716 |   |
| 2026-01 | 2026-02-03 | JL | 54 | 13 | 10 | 77 | 59 | 15 | 0 | 3 | 775 |   |

## LCSO\_extract\_2026-02.xlsx

[Open the file](inputs/LCSO_extract_2026-02.xlsx) · Excel workbook, 8 KB

**Sheet: Extract**

| Lane County Sheriff's Office - Records |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Extract for Calapooya Timberland Patrol Association, rural districts 3, 4 and 5 |   |   |   |   |   |   |   |   |   |   |   |
| Cases and supplements reported 02/01/2026 - 02/28/2026. Run 03/02/2026, E. Maldonado |   |   |   |   |   |   |   |   |   |   |   |
| For official use by the receiving agency analyst. Do not redistribute this file. |   |   |   |   |   |   |   |   |   |   |   |
| CASE\_NO | SUPP | RPT\_DATE | OCC\_FROM | OCC\_TO | ORS | OFFENSE | LOCATION | TRS | LOSS\_USD | DISPO | SYNOPSIS |
| 26-01015 | 0 | 2026-02-02 | 2026-01-30 17:00 | 2026-02-02 05:30 | 164.045 | THEFT II | WENDLING RD, CTPA GATE 105 | T16S R01W SEC 10 | 560 | OPEN | APPROX 140 GAL DIESEL SIPHONED FROM 3 PIECES OF LOGGING EQUIP AT LANDING OFF WENDLING RD. SIPHON HOSE COLLECTED. NO SUSP INFO. |
| 26-01056 | 0 | 2026-02-03 | 2026-01-29 07:15 |   | 164.055 | THEFT I | SHARPS CR RD, CTPA GATE 409 | T22S R01W SEC 13 | 6200 | OPEN | BRIDGE CONTRACTOR REPORTS APPROX 900 FT COPPER GROUND WIRE AND 2 SPOOLS STOLEN FROM JOB CONTAINER AT SHARPS CR YARD. GATE PADLOCK CUT. CTPA OFFICER WAS ON SCENE 1/29. |
| 26-01069 | 0 | 2026-02-03 | 2026-02-02 22:00 | 2026-02-03 06:30 | 164.055 | THEFT I | JASPER-LOWELL RD, RESIDENCE | T18S R01W SEC 30 | 1800 | SUSP | CATALYTIC CONVERTER CUT FROM 2007 PRIUS PARKED AT RESIDENCE. NO SUSP INFO. |
| 26-01070 | 0 | 2026-02-03 | 2026-02-02 16:00 | 2026-02-03 11:30 | 164.055 | THEFT I | ESMOND CR RD, CTPA GATE 510 | T19S R07W SEC 6 | 4650 | ACTIVE-HOLD | 3 WESTERN REDCEDAR CUT INTO BOLTS AND REMOVED FROM TIMBER CO LAND. LOCK CUT. EVIDENCE COLLECTED, FOLLOWUP W/ SHAKE MILLS. |
| 26-01145 | 0 | 2026-02-06 | 2026-02-05 17:30 | 2026-02-06 05:45 | 164.215 | BURGLARY II | NORRIS CR RD, CTPA GATE 508 | T19S R05W SEC 5 | 3150 | SUSP | LOCKED TOOL TRAILER ENTERED AT LOGGING SITE. IMPACT SET, TORQUE WRENCH, 2 CHAINSAWS TAKEN. SERIALS ENTERED. |
| 26-01247 | 0 | 2026-02-09 | 2026-02-06 16:00 | 2026-02-09 06:00 | 164.055 | THEFT I | QUARTZ CR RD, 2600 JCT | T17S R03E SEC 14 | 3120 | SUSP | 4 24-INCH STEEL CULVERTS TAKEN FROM ROAD STAGING AREA OVER WEEKEND. |
| 26-00561 | 1 | 2026-02-10 | 2026-01-17 21:40 |   | 164.055 | THEFT I | WILDCAT CR RD, CTPA GATE 502 | T17S R06W SEC 31 | 5400 | CLRD-ARR | SUPP 1: ARREST MADE 2/9, CHARGES FILED. DETECTIVE RELEASES HOLD ON THIS CASE, OK TO SHARE WITH LANDOWNERS. |
| 26-01302 | 0 | 2026-02-11 | 2026-02-10 18:00 | 2026-02-11 05:15 | 164.055 | THEFT I | LAYNG CR RD, LOGGING UNIT | T22S R01W SEC 21 | 4380 | OPEN | YARDER BATTERIES (4), CAB DISPLAY AND 2-WAY RADIO STOLEN FROM LOGGING UNIT. WINDOW BROKEN. |
| 26-01307 | 0 | 2026-02-11 | 2026-02-11 16:10 |   | 164.245 | CRIM TRESPASS II | PARSONS CR RD MP 3 | T16S R02W SEC 3 |   | CLRD-CIT | MALE CITED DRIVING BEHIND POSTED GATE, PRIOR WARNING ON FILE. BLUE FORD RANGER OR 248 JTD. |
| 26-01406 | 0 | 2026-02-14 | 2026-02-13 12:00 | 2026-02-14 09:00 | 164.225 | BURGLARY I | N FORK GATE CR RD, CABIN | T16S R03E SEC 23 | 950 | OPEN | VACATION CABIN ENTERED, TV AND LIQUOR TAKEN. |
| 26-01433 | 0 | 2026-02-15 | 2026-02-15 09:20 |   | 164.135 | UNAUTH USE OF VEHICLE | PIONEER PK RD | T19S R01E SEC 8 |   | SUSP | RECOVERED STOLEN 1999 HONDA ACCORD OR 803 FNL, STRIPPED. RELEASED TO TOW. OWNER NOTIFIED. |
| 26-01505 | 0 | 2026-02-17 | 2026-02-16 17:00 | 2026-02-17 06:15 | 164.365 | CRIM MISCHIEF I | GOWDYVILLE RD, LOGGING UNIT | T20S R05W SEC 4 | 7800 | OPEN | EXCAVATOR WINDOWS, HYD LINES DAMAGED, DIRT IN TANK. LOSS EST BY DEALER. |
| 26-01540 | 0 | 2026-02-18 | 2026-02-18 11:20 |   | 164.805 | OFFENSIVE LITTERING | GOODPASTURE RD MP 3.5 | T17S R02E SEC 29 |   | CLRD-CIT | WITNESS SAW MALE DUMP TRAILER LOAD OF YARD DEBRIS AND TRASH. STOPPED ON GOODPASTURE RD, CITED, MADE TO RELOAD. WHITE DODGE RAM OR 129 NWC. |
| 26-01583 | 0 | 2026-02-20 | 2026-02-19 23:00 | 2026-02-20 07:00 | 164.043 | THEFT III | WEAVER RD, FARM | T20S R03W SEC 23 | 60 | SUSP | GAS TAKEN FROM PICKUP PARKED AT FARM. |
| 26-01624 | 0 | 2026-02-21 | 2026-02-20 19:00 | 2026-02-21 08:00 | 164.055 | THEFT I | ANTHONY CR RD, REPEATER SITE | T20S R01W SEC 35 | 2900 | ACTIVE-HOLD | COPPER GROUNDING AND COAX CUT FROM RADIO REPEATER. FENCE CUT. SIMILAR TO OTHER OPEN CASES. |
| 26-01699 | 0 | 2026-02-23 | 2026-02-20 17:00 | 2026-02-23 05:40 | 164.055 | THEFT I | SMITH CR RD, LOGGING UNIT | T21S R02W SEC 36 | 1240 | OPEN | APPROX 310 GAL DIESEL PUMPED FROM BULK TANK AT LOGGING SITE. PADLOCK CUT. |
| 26-01716 | 0 | 2026-02-24 | 2026-02-24 02:15 |   | INFO | SUSPICIOUS CIRCUMSTANCES | LOST CR RD MP 8 | T19S R01W SEC 9 |   | SUSP | LOG TRUCK DRIVER REPORTS BOX VAN BACKED UP TO EQUIPMENT AT LANDING, LEFT WHEN HE STOPPED. AREA CHECKED, UTL. NOTHING MISSING PER CREW. |
| 26-01754 | 0 | 2026-02-25 | 2026-02-24 18:00 | 2026-02-25 06:00 | 164.055 | THEFT I | CHICKAHOMINY CR RD, RESIDENCE | T17S R07W SEC 23 | 2200 | OPEN | UTILITY TRAILER STOLEN FROM DRIVEWAY. |
| 26-01699 | 1 | 2026-02-26 | 2026-02-20 17:00 | 2026-02-23 05:40 | 164.055 | THEFT I | SMITH CR RD, LOGGING UNIT | T21S R02W SEC 36 | 1395 | OPEN | SUPP 1: VICTIM PROVIDED FUEL INVOICE, LOSS CORRECTED. |

## gate\_register.csv

[Open the file](inputs/gate_register.csv) · CSV table, 5 KB

| GATE\_ID | GATE\_NAME | ROAD | TRS | LAT | LON | LANDOWNER | ZONE | GATE\_TYPE | LOCK |
|---|---|---|---|---|---|---|---|---|---|
| G-101 | Shotgun ML | Shotgun Cr Rd | 15S-01W-33 | 44.21982 | -122.81840 | MHT | MOH | Heavy lock box | Member keyed |
| G-102 | Seeley Cr | Seeley Cr Rd | 15S-01W-16 | 44.26927 | -122.80871 | DHT | MOH | Heavy lock box | CTPA keyed |
| G-103 | Cartwright | Cartwright Cr Rd | 15S-02W-07 | 44.28079 | -122.97624 | MHT | MOH | Heavy lock box | CTPA keyed |
| G-104 | Parsons Cr 400 | Parsons Cr Rd | 16S-02W-04 | 44.20938 | -122.94027 | MHT | MOH | Heavy lock box | Combo |
| G-105 | Wendling 1000 ML | Wendling Rd | 16S-01W-10 | 44.19508 | -122.79466 | DHT | MOH | Tank trap + pipe | Member keyed |
| G-106 | Mill Cr Pit | Mill Cr Rd | 16S-01W-14 | 44.17717 | -122.77064 | MHT | MOH | Tank trap + pipe | Combo |
| G-107 | Upper Mill Cr | Upper Mill Cr Rd | 16S-01E-06 | 44.21122 | -122.73577 | MHT | MOH | Pipe | CTPA keyed |
| G-108 | Owl Cr | Owl Cr Rd | 15S-01E-29 | 44.24062 | -122.70903 | MHT | MOH | Tank trap + pipe | CTPA keyed |
| G-109 | Johnson Cr 200 | Johnson Cr Rd | 15S-02W-12 | 44.28061 | -122.87902 | MHT | MOH | Swing | Combo |
| G-110 | Donna Yard | Donna Rd | 16S-02W-18 | 44.17938 | -122.97185 | MHT | MOH | Heavy lock box | Member keyed |
| G-201 | Marten Cr | Marten Cr Rd | 16S-02E-09 | 44.19122 | -122.57377 | DHT | MCK | Heavy lock box | CTPA keyed |
| G-202 | Gate Cr ML | Gate Cr Rd | 16S-02E-06 | 44.21111 | -122.61528 | DHT | MCK | Heavy lock box | CTPA keyed |
| G-203 | Minney | Minney Cr Rd | 16S-03E-24 | 44.16556 | -122.38814 | DHT | MCK | Heavy lock box | CTPA keyed |
| G-204 | Camp Cr 10 Rd | Camp Cr Rd | 17S-01W-32 | 44.05212 | -122.82905 | DHT | MCK | Heavy lock box | CTPA keyed |
| G-205 | Ennis Cr | Ennis Cr Rd | 17S-01E-02 | 44.12204 | -122.64783 | MHT | MCK | Pipe | Combo |
| G-206 | Deerhorn Shop | Deerhorn Rd | 17S-01E-10 | 44.10745 | -122.66792 | DHT | MCK | Swing | CTPA keyed |
| G-207 | Bear Cr ML | Bear Cr mainline | 17S-02E-04 | 44.12467 | -122.56634 | DHT | MCK | Heavy lock box | Combo |
| G-208 | Quartz Cr 2600 | Quartz Cr Rd | 17S-03E-26 | 44.06690 | -122.40952 | DHT | MCK | Swing | CTPA keyed |
| G-209 | Elk Cr | Elk Cr mainline | 17S-03E-36 | 44.04917 | -122.39373 | DHT | MCK | Swing | CTPA keyed |
| G-210 | Stephens | Stephens Rd | 17S-01W-20 | 44.07584 | -122.83804 | DHT | MCK | Tank trap + pipe | CTPA keyed |
| G-301 | Wallace Cr | Wallace Cr Rd | 18S-01W-10 | 44.01633 | -122.79354 | WFR | FCL | Heavy lock box | CTPA keyed |
| G-302 | Little Fall Cr ML | Little Fall Cr Rd | 18S-01E-14 | 44.01053 | -122.65086 | WFR | FCL | Heavy lock box | Member keyed |
| G-303 | Andy Cr | Andy Cr Rd | 18S-02E-13 | 44.00882 | -122.51358 | WFR | FCL | Swing | CTPA keyed |
| G-304 | Lost Cr 500 | Lost Cr Rd | 19S-01W-12 | 43.93255 | -122.75562 | WFR | FCL | Pipe | CTPA keyed |
| G-305 | Rattlesnake | Rattlesnake Rd | 19S-01W-11 | 43.93218 | -122.77537 | WFR | FCL | Tank trap + pipe | Combo |
| G-306 | Winberry N | Winberry Cr Rd | 19S-01E-26 | 43.88955 | -122.65340 | WFR | FCL | Pipe | CTPA keyed |
| G-307 | Winberry S Fork | S Fork Winberry Rd | 19S-02E-35 | 43.87351 | -122.53281 | WFR | FCL | Pipe | Member keyed |
| G-308 | Goodman | Goodman Cr Rd | 19S-02E-36 | 43.87333 | -122.51444 | WFR | FCL | Pipe | CTPA keyed |
| G-309 | Big Fall Cr Quarry | Big Fall Cr Rd | 18S-01E-28 | 43.98088 | -122.69244 | WFR | FCL | Heavy lock box | CTPA keyed |
| G-401 | Rat Cr | Rat Cr Rd | 20S-02W-17 | 43.83613 | -122.95199 | RRT | ROW | Tank trap + pipe | CTPA keyed |
| G-402 | Garoutte | Garoutte Rd | 20S-02W-24 | 43.81750 | -122.87583 | RRT | ROW | Pipe | Combo |
| G-403 | Silk Cr | Silk Cr Rd | 20S-03W-36 | 43.79278 | -122.99748 | RRT | ROW | Pipe | CTPA keyed |
| G-404 | Mosby 2100 | Upper Mosby Cr Rd | 21S-02W-08 | 43.76030 | -122.95701 | RRT | ROW | Tank trap + pipe | CTPA keyed |
| G-405 | Smith Cr ML | Smith Cr Rd | 21S-02W-30 | 43.71632 | -122.97773 | RRT | ROW | Tank trap + pipe | Combo |
| G-406 | Teeter | Teeter Cr Rd | 21S-01W-30 | 43.71581 | -122.85943 | RRT | ROW | Tank trap + pipe | CTPA keyed |
| G-407 | Big River 70 | Big River Rd | 21S-03W-08 | 43.76001 | -123.07382 | RRT | ROW | Tank trap + pipe | CTPA keyed |
| G-408 | Martin Cr | Martin Cr Rd | 21S-03W-26 | 43.71485 | -123.01436 | RRT | ROW | Pipe | Member keyed |
| G-409 | Sharps Cr Yard | Sharps Cr Rd | 22S-01W-13 | 43.65786 | -122.74895 | RRT | ROW | Tank trap + pipe | CTPA keyed |
| G-410 | Cedar Cr | Cedar Cr mainline | 22S-02W-28 | 43.62833 | -122.93520 | RRT | ROW | Swing | CTPA keyed |
| G-411 | Anthony Tie | Anthony Cr Rd | 20S-01W-35 | 43.79025 | -122.77161 | RRT | ROW | Tank trap + pipe | CTPA keyed |
| G-501 | Noti Cr | Noti Cr Rd | 17S-06W-06 | 44.12086 | -123.46358 | SCT | SIU | Swing | Member keyed |
| G-502 | Wildcat ML | Wildcat Cr Rd | 17S-06W-31 | 44.04646 | -123.45944 | SCT | SIU | Pipe | Combo |
| G-503 | Chickahominy | Chickahominy Cr Rd | 17S-07W-28 | 44.06486 | -123.53327 | SCT | SIU | Tank trap + pipe | Combo |
| G-504 | Wolf Cr 18-5 | Wolf Cr Rd | 18S-05W-32 | 43.95874 | -123.31486 | SCT | SIU | Heavy lock box | CTPA keyed |
| G-505 | Panther | Panther Cr Rd | 18S-06W-02 | 44.03478 | -123.38149 | SCT | SIU | Swing | CTPA keyed |
| G-506 | Whittaker | Whittaker Cr Rd | 18S-07W-36 | 43.96258 | -123.47307 | SCT | SIU | Pipe | CTPA keyed |
| G-507 | Knowles Cr | Knowles Cr Rd | 18S-08W-13 | 44.00887 | -123.60219 | SCT | SIU | Tank trap + pipe | Member keyed |
| G-508 | Norris | Norris Cr Rd | 19S-05W-05 | 43.95122 | -123.31747 | ECT | SIU | Tank trap + pipe | Combo |
| G-509 | Oxbow Burn | Oxbow Rd | 19S-06W-05 | 43.94513 | -123.43535 | ECT | SIU | Heavy lock box | Combo |
| G-510 | Esmond Cr ML | Esmond Cr Rd | 19S-07W-06 | 43.94427 | -123.58145 | ECT | SIU | Swing | Member keyed |
| G-511 | Clay Cr | Clay Cr Rd | 19S-07W-36 | 43.87747 | -123.47727 | ECT | SIU | Swing | CTPA keyed |
| G-512 | Letz Cr | Letz Cr Rd | 20S-05W-06 | 43.86525 | -123.33082 | ECT | SIU | Heavy lock box | CTPA keyed |
| G-513 | Haight Cr | Haight Cr Rd | 20S-06W-04 | 43.86473 | -123.41526 | ECT | SIU | Pipe | Member keyed |
| G-514 | Doe Cr | Doe Cr Rd | 20S-07W-24 | 43.81790 | -123.47364 | ECT | SIU | Pipe | CTPA keyed |

## member\_reports\_2026-02.csv

[Open the file](inputs/member_reports_2026-02.csv) · CSV table, 3 KB

| Ref | Submitted | Company | Submitted by (role) | Date noticed | Time noticed | Issue type | Easting (UTM 10N) | Northing (UTM 10N) | Gate | What happened | Est. cost (\$) | Sheriff notified? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MR-26-011 | 02/02/2026 08:14 AM | Deerhorn Timberlands LLC | Area forester | 01/31/2026 | 3:00 PM | Trespass / recreation | 524928 | 4885597 |   | Four dirt bikes running the new planting above Ennis Cr. I yelled, they took off downhill toward the county road. Seedlings run over in maybe 10 spots. |   | No |
| MR-26-012 | 02/04/2026 06:42 AM | Row Valley Timber Co. | Road supervisor | 02/04/2026 | 6:10 AM | Gate damage |   |   | G-402 | Somebody drove through the Garoutte gate last night. Arm is laying in the road. Log trucks going around. Will need a new arm and probably reset the post. | 1100 | No |
| MR-26-013 | 02/05/2026 07:55 AM | Row Valley Timber Co. | Area forester | 02/04/2026 |   | Dumping |   |   | G-403 | About a pickup load of sheetrock and old carpet right in front of the Silk Cr gate. Pushed it aside so we can get through. | 150 | No |
| MR-26-014 | 02/09/2026 10:31 AM | Deerhorn Timberlands LLC | Area forester | 02/09/2026 | 9:15 AM | Unauthorized harvest | 522647 | 4877709 |   | Moss stripped off the maples along the creek for about 300 ft, nine stuffed feed sacks hidden in the brush waiting for a ride. I hauled the sacks back to the shop. |   | No |
| MR-26-015 | 02/11/2026 12:20 PM | Row Valley Timber Co. | Logging manager | 02/11/2026 | 5:15 AM | Theft | 515557 | 4832135 |   | Batteries and electronics stolen off the contractor's yarder at unit 22-9. They were down all day. Your officer and a deputy both came out. | 5000 | Yes |
| MR-26-016 | 02/12/2026 04:05 PM | Winberry Forest Resources | Area forester | 02/12/2026 |   | Vandalism |   |   |   | All three of our boundary signs along the upper road are shot full of holes, one is down. Happened since New Year. Sorry no GPS, it is T18S R02E Section 10. | 240 | No |
| MR-26-017 | 02/16/2026 09:02 AM | Marcola Hills Timber Co. | Area forester | 02/16/2026 |   | Gate damage | 528151 | 4885507 | G-205 | Lock is gone off the Ennis gate, chain just hanging. I put one of ours on it, need you to swap in a combo lock so the contractor can get in. |   | No |
| MR-26-018 | 02/19/2026 02:48 PM | Esmond Tree Farms Inc. | Area forester | 02/19/2026 | 1:00 PM | Suspicious | 468131 | 4853502 |   | Found a cell trail camera that isn't ours pointed at our equipment landing, strapped about 12 ft up. Left it alone so your guys can look. |   | No |
| MR-26-019 | 02/20/2026 01:27 PM | Row Valley Timber Co. | Road supervisor | 02/20/2026 | 7:30 AM | Dumping |   |   | G-401 | Hot tub at the Rat Creek gate. Will cost us a truck and two guys for a half day. | 200 | No |
| MR-26-020 | 02/21/2026 09:36 AM | Row Valley Timber Co. | Road supervisor | 02/21/2026 | 8:00 AM | Theft | 518412 | 4848736 | G-411 | Our repeater at Anthony Tie went down Friday night. Ground wire and coax all stripped, fence cut on the back side. Deputy came out. | 2500 | Yes |
| MR-26-021 | 02/24/2026 08:20 AM | Marcola Hills Timber Co. | Area forester | 02/23/2026 | 2:00 PM | Theft | 503234 | 4904705 |   | 3 trail cameras gone, straps cut. They were covering the 200 road where the cedar went last fall. | 540 | No |
| MR-26-022 | 02/26/2026 03:33 PM | Marcola Hills Timber Co. | Area forester | 02/26/2026 | 11:45 AM | Camping / occupied vehicle | 512128 | 4898191 |   | Wall tent and two pickups set up at the old landing, at least 3 people. Generator running. Didn't approach them. |   | No |
| MR-26-023 | 02/27/2026 08:05 AM | Winberry Forest Resources | Logging manager | 02/27/2026 | 5:30 AM | Theft | 529550 | 4857723 |   | Dozer wouldn't start this morning, tank was topped off last night and it's bone dry. Cap was in the mud. Figure 95 gal. | 390 | No |

## patrol\_export\_2026-02.csv

[Open the file](inputs/patrol_export_2026-02.csv) · CSV table, 15 KB

| rec\_no | observed\_utc | synced\_utc | officer | category | basis | gate | gps | loc\_text | narrative | est\_loss | lcso\_case | le\_hold | status | photos |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P26-0064 | 2026-02-01T18:20:00Z | 2026-02-01T18:21:13Z | Porter | Gate/lock | Observed | G-104 | 44 12.498 N, 122 56.440 W | Parsons 400 gate | Lock cut, chain gone. Put on spare CTPA lock. ATV tracks going in, drove to end of 400, nobody back there. | \$85 |   | N | Closed | 0 |
| P26-0065 | 2026-02-01T21:05:00Z | 2026-02-01T23:25:23Z | Porter | Dumping | Observed |   | 44 09.264 N, 122 44.869 W | Mill Cr Rd MP 5.4 | 2 mattresses, sectional couch, approx 3 yd bagged garbage over bank at wide turnout. Went thru bags, no ID. Needs a winch to get it up. |   |   | N | Open | 1 |
| P26-0066 | 2026-02-02T14:50:00Z | 2026-02-02T14:53:47Z | Thibodeaux | Theft | Reported to officer | G-105 | 44 11.703 N, 122 47.615 W | 1000 ML landing 0.2 past gate | Contractor foreman met me at 1000 ML landing. Log loader and two shovels siphoned over wknd, he figures 140 gal off-road. Hose and one cut lock left, bagged. He already called LCSO. | 500 | 26-01015 | N | Open | 3 |
| P26-0067 | 2026-02-02T17:40:00Z | 2026-02-02T22:00:24Z | Jimenez | Camp | Observed |   | 44 05.498 N, 122 30.677 W | Goodpasture Rd spur, MP 2.1 | Travel trailer on short spur, 2 adults 1 dog. Tow rig is gray Ram 2500 OR 914 MRD. Say they are waiting on an axle. Posted 72 hr notice, told them BLM ground and who to call. |   |   | N | Open | 4 |
| P26-0068 | 2026-02-02T22:15:00Z | 2026-02-02T22:18:33Z | Edwards | Patrol check | Observed | G-301 | 44 00.966 N, 122 47.567 W | Wallace Cr | Wallace Cr gates and yard ok, nothing to report. |   |   | N | Closed | 0 |
| P26-0069 | 2026-02-03T19:35:00Z | 2026-02-03T19:38:26Z | Reynolds | Theft | Observed | G-510 | 43 56.718 N, 123 34.891 W | Esmond ML approx 0.1 behind gate | 3 old cedar windthrows bucked and split into shake bolts, all hauled. Lock at Esmond gate cut to get in. Chips still damp. Found receipt in cab litter, handed to deputy. Deputy asks we keep this one quiet. Took plaster of tire track. | 4000 | 26-01070 | Y | Open | 2 |
| P26-0071 | 2026-02-03T22:30:00Z | 2026-02-03T22:32:24Z | Thibodeaux | Shooting | Observed |   | 43 41.962 N, 122 51.581 W | Teeter Cr Rd landing MP 4 | 5 people shooting clays and a fridge on BLM landing, shot crossing the road. Talked to them, they picked up and moved. Fridge was there already, they say. |   |   | N | Closed | 2 |
| P26-0072 | 2026-02-04T16:35:00Z | 2026-02-04T16:38:51Z | Thibodeaux | Gate/lock | Observed | G-402 | 43 49.100 N, 122 52.553 W | Garoutte gate | Gate arm rammed off the hinge side, post leaning. Red paint and broken amber lens on ground, saved lens. Chained across for now. |   |   | N | Open | 2 |
| P26-0073 | 2026-02-04T17:50:00Z | 2026-02-04T18:35:09Z | Reynolds | Forest products | Observed | G-506 | 43 57.815 N, 123 28.422 W | Whittaker just in from gate | Salal pickers, 6, van dropped them at gate. Permit was for Siuslaw NF, not here. Bunches left in pile for the member, approx 40. |   |   | N | Closed | 0 |
| P26-0074 | 2026-02-05T00:20:00Z | 2026-02-05T01:05:11Z | Edwards | Trespass | Observed | G-302 | 44 00.608 N, 122 39.113 W | Little Fall ML gate | White Toyota Tundra OR 377 LBN came out from behind locked gate, driver says gate was open this morning. It was not. Verbal warning, he has been told before at Andy Cr. |   |   | N | Closed | 4 |
| P26-0075 | 2026-02-05T18:10:00Z | 2026-02-05T18:11:08Z | Jimenez | Vehicle | Observed |   | 44 04.570 N, 122 47.255 W | Camp Cr 14 spur pit | Kia sedan burned to the frame in old pit. No plates, VIN plate gone. Ground is cold, been there a day or two. Tow asked for. |   |   | N | Open | 0 |
| P26-0076 | 2026-02-05T21:25:00Z | 2026-02-05T21:28:47Z | Reynolds | Gate/lock | Observed | G-511 | NO FIX | Clay Cr gate | Super glue in lock. Cut off and replaced. No cell or GPS down in that hole. | 60 |   | N | Closed | 3 |
| P26-0077 | 2026-02-06T16:45:00Z | 2026-02-06T19:05:43Z | Porter | Dumping | Observed | G-110 | 44 10.705 N, 122 58.307 W | Donna yard | 22 passenger tires stacked against Donna yard fence, outside gate. Chalk marks on sidewalls like a tire shop uses. Photos. |   |   | N | Open | 0 |
| P26-0078 | 2026-02-06T16:45:00Z | 2026-02-06T19:09:54Z | Porter | Dumping | Observed | G-110 | 44 10.705 N, 122 58.307 W | Donna yard | 22 passenger tires stacked against Donna yard fence, outside gate. Chalk marks on sidewalls like a tire shop uses. Photos. |   |   | N | Open | 4 |
| P26-0080 | 2026-02-07T03:45:00Z | 2026-02-07T06:05:13Z | Jimenez | Trespass | Tip line | G-207 | NO FIX | Bear Cr ML gate | Anon caller on tip line, says bikes running behind Bear Cr gate most nights after 7. Would not leave name, ph 541-555-0163 on caller ID. Not checked yet. |   |   | N | Open | 0 |
| P26-0081 | 2026-02-08T06:10:00Z | 2026-02-08T06:12:25Z | Thibodeaux | Suspicious | Observed | G-409 | 43 39.495 N, 122 44.910 W | Sharps Cr yard | Dark Chevy Silverado parked lights off across from Sharps yard. Left fast when I pulled in. Got OR 5?? HKW only. Yard checked, all locked. |   |   | N | Open | 0 |
| P26-0082 | 2026-02-08T21:10:00Z | 2026-02-09T01:30:52Z | Edwards | Shooting | Observed | G-309 | 43 58.825 N, 122 41.589 W | Big Fall quarry | Quarry, 8 people, rifles, no backstop on the east side toward haul road. Posted no shooting. Moved them on. |   |   | N | Closed | 6 |
| P26-0083 | 2026-02-09T01:30:00Z | 2026-02-09T01:36:39Z | Thibodeaux | Fire | Observed |   | 43 37.178 N, 122 56.866 W | Cedar Cr ML landing 7 | Landing slash pile burning, not on member's burn list. Diesel jug melted at edge. Wet ground, let it go down, turned over edges. Out 1915. |   |   | N | Open | 4 |
| P26-0085 | 2026-02-09T15:20:00Z | 2026-02-09T16:05:45Z | Jimenez | Theft | Reported to officer |   | 44 05.388 N, 122 25.034 W | Quartz Cr 2600 jct staging | 4 of the 24 in culverts gone from staging at the 2600 jct. Dual tire tracks and drag marks. Road crew counted them Friday. | 2800 | 26-01247 | N | Open | 0 |
| P26-0086 | 2026-02-09T23:40:00Z | 2026-02-10T02:00:21Z | Reynolds | Patrol check | Observed | G-501 | 44 07.240 N, 123 27.889 W | Noti Cr | Noti and Wildcat gates ok. |   |   | N | Closed | 0 |
| P26-0087 | 2026-02-10T18:25:00Z | 2026-02-10T22:45:46Z | Reynolds | Camp | Observed |   | 43 52.707 N, 123 22.262 W | Siuslaw River Rd MP 21 | Tarp camp by river, one adult male, 3+ wks by the look. Wood stove, lots of cans. Polite. Notice posted, gave outreach card. |   |   | N | Open | 6 |
| P26-0088 | 2026-02-10T22:50:00Z | 2026-02-10T22:51:01Z | Reynolds | Dumping | Observed |   | NO FIX | Turner Cr Rd, 18S 08W 05 | Boat hull, 16 ft fiberglass, cut in half, plus roofing. HIN ground off. Would not get a fix under the trees. |   |   | N | Open | 2 |
| P26-0089 | 2026-02-11T15:05:00Z | 2026-02-11T15:07:03Z | Thibodeaux | Theft | Reported to officer |   | 43 38.532 N, 122 48.416 W | Layng Cr Rd, unit 22-9 | Yarder side got hit. 4 batteries cut out, display and two-way out of the cab, door glass broke. Siderod says Tuesday night. Boot prints photographed. |   | 26-01302 | N | Open | 0 |
| P26-0090 | 2026-02-12T16:15:00Z | 2026-02-12T16:16:48Z | Porter | Gate/lock | Observed | G-101 | 44 13.211 N, 122 49.134 W | Shotgun ML gate | Boulder at end of gate rolled out of the way, fresh bypass, side by side width. Nobody in there. Needs machine to put back. |   |   | N | Open | 2 |
| P26-0091 | 2026-02-12T19:40:00Z | 2026-02-12T20:25:25Z | Reynolds | Forest products | Observed |   | 43 59.328 N, 123 22.334 W | Upper Wolf Cr Rd MP 7.5 | Two males cutting alder and maple for firewood, 1.5 cord loaded in older blue F-250 OR 660 CGV. BLM cutting permit expired in Nov. Unloaded it. Warned. |   |   | N | Closed | 2 |
| P26-0092 | 2026-02-13T14:30:00Z | 2026-02-13T14:31:20Z | Thibodeaux | Theft | Reported to officer | G-408 | 43 42.877 N, 123 00.932 W | Martin Cr unit by gate | Processor at Martin Cr, hose still in the tank and 2 empty jugs on the ground. Operator pulled up and heard someone run. He thinks they got nothing. Cap busted. |   |   | N | Open | 6 |
| P26-0093 | 2026-02-13T19:15:00Z | 2026-02-13T23:35:35Z | Edwards | Theft | Observed | G-303 | 44 00.556 N, 122 30.827 W | Andy Cr, 0.1 in | Bigleaf maple approx 38 in felled, best 12 ft of figured butt gone, slabs dragged to road. Bark windows cut on two more. OSP has a buyer they are looking at, asked us not to put this one out. | 3200 |   | Y | Open | 4 |
| P26-0094 | 2026-02-13T20:00:00Z | 2026-02-13T22:20:01Z | Jimenez | Patrol check | Observed | G-203 | 44 09.999 N, 122 23.315 W | Minney | Minney gate ok. Snow at 2200 ft. |   |   | N | Closed | 0 |
| P26-0095 | 2026-02-14T18:05:00Z | 2026-02-14T18:11:17Z | Jimenez | Dumping | Observed | G-210 | 44 03.316 N, 123 05.921 W | Stephens gate approach | Deck tear-off, treated lumber with nails, approx 4 yd blocking half the approach. Wrote this up back at the office. |   |   | N | Open | 0 |
| P26-0096 | 2026-02-14T22:30:00Z | 2026-02-14T22:36:12Z | Edwards | Trespass | Observed | G-304 | 43 55.913 N, 122 45.392 W | Lost Cr 500 | 3 quads behind Lost Cr gate. Came around the tank trap. Talked to all three, warned, followed them out. |   |   | N | Closed | 1 |
| P26-0097 | 2026-02-15T16:50:00Z | 2026-02-15T19:10:42Z | Porter | Wildlife | Observed |   | 44 13.640 N, 122 42.599 W | Crooked Cr ML MP 6 | Cow elk shot and left, backstraps only. Season closed. OSP F&amp;W has it, they took the slug. |   |   | N | Open | 6 |
| P26-0098 | 2026-02-15T17:20:00Z | 2026-02-15T17:23:55Z | Edwards | Vehicle | Observed |   | 43 56.273 N, 122 42.957 W | Pioneer Pk Rd spur 310 | Blue Honda Accord OR 803 FNL on spur, ignition punched, wheels gone. Called it in, comes back stolen Springfield. Stood by for deputy and tow. |   | 26-01433 | N | Closed | 1 |
| P26-0099 | 2026-02-16T23:20:00Z | 2026-02-17T01:40:29Z | Edwards | Suspicious | Observed |   | 43 53.405 N, 122 34.324 W | S Fork Winberry MP 8 | Drone over S Fork unit for about 20 min, low over the equipment. Could not find operator. Crew saw it last week too. |   |   | N | Open | 4 |
| P26-0100 | 2026-02-17T15:45:00Z | 2026-02-17T15:47:32Z | Reynolds | Vandalism | Reported to officer |   | 43 51.583 N, 123 17.299 W | Gowdyville Rd unit, MP 3 | Excavator, every window broken, hoses cut, dirt in filler neck. Nothing taken. Contractor down 3-4 days. |   | 26-01505 | N | Open | 6 |
| P26-0101 | 2026-02-17T21:30:00Z | 2026-02-17T21:36:26Z | Reynolds | Camp | Observed |   | 44 03.976 N, 123 30.815 W | Nelson Mtn Rd MP 4.2 | Motorhome, leveled on blocks, 1 adult. Gray water on the ground. Notice posted, BLM LEO called. |   |   | N | Open | 1 |
| P26-0103 | 2026-02-18T17:15:00Z | 2026-02-18T17:16:03Z | Thibodeaux | Dumping | Observed |   | 43 44.089 N, 123 04.706 W | Big River Rd MP 9 | 7 five-gal buckets, used oil, 1 tipped and leaking toward ditch. Sorbent down. Called DEQ spill line. |   |   | N | Open | 0 |
| P26-0104 | 2026-02-18T20:50:00Z | 2026-02-18T23:10:26Z | Reynolds | Trespass | Observed | G-506 | 43 57.824 N, 123 28.371 W | Whittaker unit | 2 people and dogs walking thru active unit, log trucks running. Escorted to gate. Not happy. |   |   | N | Closed | 3 |
| P26-0106 | 2026-02-19T14:20:00Z | 2026-02-19T16:40:09Z | Reynolds | Theft | Reported to officer | G-503 | 44 03.828 N, 123 31.928 W | Chickahominy gate | Crew truck left at gate overnight, gas tank drilled. 26 gal tank dry, drain pan under it. Tank has to be replaced. | 480 |   | N | Open | 4 |
| P26-0108 | 2026-02-20T16:10:00Z | 2026-02-20T16:55:55Z | Jimenez | Gate/lock | Observed | G-201 | 44 11.421 N, 122 34.437 W | Marten Cr gate | Hasp ground off, lock missing, gate swinging. Swept to end, clear. New hasp needed, wired shut. | 120 |   | N | Open | 1 |
| P26-0109 | 2026-02-20T18:40:00Z | 2026-02-20T19:25:22Z | Thibodeaux | Dumping | Observed | G-401 | 43 50.202 N, 122 57.082 W | Rat Cr gate | Hot tub shell and pump dumped behind the berm at Rat Cr gate. Fresh tire marks. |   |   | N | Open | 6 |
| P26-0111 | 2026-02-21T19:30:00Z | 2026-02-21T21:50:29Z | Edwards | Shooting | Tip line | G-301 | NO FIX | Wallace Cr gate/pit | Tip line msg, says full auto at Wallace Cr pit on weekends. No name. Not verified. |   |   | N | Open | 3 |
| P26-0112 | 2026-02-21T23:15:00Z | 2026-02-22T00:00:53Z | Reynolds | Trespass | Observed |   | 43 57.034 N, 123 15.269 W | Norris Cr 520 rd | 6 mtn bikers on the 520 rd, had shovels, they have been building trail in the 8 yr old stand. Told them to stop, gave permit contact. |   |   | N | Closed | 6 |
| P26-0113 | 2026-02-22T19:05:00Z | 2026-02-22T19:50:59Z | Jimenez | Camp | Observed |   | 44 03.312 N, 123 05.911 W | Minney Cr Rd end, 16S 03E 11 | Converted bus, 2 adults 2 kids, at end of road on FS side. Been there a week. FS LEO notified. Did report at office. |   |   | N | Open | 2 |
| P26-0114 | 2026-02-22T20:35:00Z | 2026-02-22T20:37:17Z | Reynolds | Forest products | Observed |   | 43 48.989 N, 123 22.333 W | Upper Siuslaw Rd MP 12 | Cedar bough cutters, 3, pickup bed full. No permit. They unloaded, photos of load. Dodge Dakota green OR 752 KSE. |   |   | N | Closed | 4 |
| P26-0115 | 2026-02-23T14:40:00Z | 2026-02-23T14:42:39Z | Thibodeaux | Theft | Reported to officer |   | 43 42.329 N, 122 52.498 W | Smith Cr unit 21-6 | 1000 gal bulk tank at Smith Cr unit down 310 by the stick. Padlock cut, nozzle laying in mud. Dual tracks, likely a tote in a flatbed. | 1200 | 26-01699 | N | Open | 0 |
| P26-0116 | 2026-02-23T15:30:00Z | 2026-02-23T15:33:54Z | Porter | Patrol check | Observed |   | 44 03.319 N, 123 05.915 W | office | test test new phone |   |   | N | Closed | 0 |
| P26-0117 | 2026-02-23T17:25:00Z | 2026-02-23T17:26:14Z | Reynolds | Gate/lock | Observed | G-502 | 44 02.829 N, 123 27.505 W | Wildcat ML gate | Combo lock cut. Swapped in new, same code. No damage to gate. | 95 |   | N | Closed | 2 |
| P26-0118 | 2026-02-24T18:45:00Z | 2026-02-24T18:46:50Z | Reynolds | Vehicle | Observed |   | 43 58.624 N, 123 20.337 W | Coyote Cr Rd MP 6 | Tan Dodge Caravan OR 466 EPB nosed down in ditch, full of trash. Not stolen. RO says sold it in Dec. Tagged 72 hr. |   |   | N | Open | 0 |
| P26-0120 | 2026-02-25T15:10:00Z | 2026-02-25T15:16:02Z | Thibodeaux | Theft | Reported to officer |   | 43 46.246 N, 122 58.139 W | Upper Mosby unit, MP 11 | Service truck box pried at Mosby unit. Welder leads, 2 grinders, impact, approx 2100 by contractor. He phoned it in to LCSO, got a number. | 2100 | 26-01768 | N | Open | 2 |
| P26-0121 | 2026-02-25T17:30:00Z | 2026-02-25T17:32:23Z | Porter | Dumping | Observed | G-106 | 44 10.673 N, 122 46.191 W | Mill Cr pit | Fridge, 2 washers and a water heater in the pit, shot up. Freon lines cut. |   |   | N | Open | 4 |
| P26-0122 | 2026-02-26T19:20:00Z | 2026-02-26T21:40:37Z | Edwards | Vandalism | Observed |   | 43 59.683 N, 122 37.711 W | Little Fall Cr Rd, 200 spur | Mud bogging in the wet plantation below Little Fall, approx 2 ac. Ruts over a foot, seedlings gone. Truck lost a mud flap, kept it. |   |   | N | Open | 3 |
| P26-0124 | 2026-02-26T21:50:00Z | 2026-02-27T00:10:12Z | Reynolds | Patrol check | Observed | G-512 | 43 51.884 N, 123 19.886 W | Letz Cr | Letz and Haight gates ok. |   |   | N | Closed | 0 |
| P26-0125 | 2026-02-27T19:00:00Z | 2026-02-27T19:45:03Z | Thibodeaux | Theft | Observed |   | 43 48.209 N, 122 57.454 W | Rat Cr ML, MP 2 to 3 | Aluminum road signs, 6, unbolted and gone along the mainline. Posts left standing. Calling scrap yards. | 450 |   | N | Open | 1 |
| P26-0126 | 2026-02-28T00:40:00Z | 2026-02-28T03:00:43Z | Porter | Trespass | Observed | G-104 | 44 12.511 N, 122 56.457 W | Parsons 400 | Side by side, 2 riders, coming out around Parsons gate. Warned. Same machine on trail cam 2/1 per member. No plate on it. |   |   | N | Closed | 2 |
| P26-0127 | 2026-02-28T17:20:00Z | 2026-02-28T18:05:37Z | Jimenez | Gate/lock | Observed | G-209 | 44 02.973 N, 122 23.571 W | Elk Cr gate | Elk Cr, chain link ground thru, lock still good. Added new chain. Tracks go in and come back out. | \$45 |   | N | Closed | 2 |
| P26-0128 | 2026-02-28T20:15:00Z | 2026-02-28T20:18:52Z | Porter | Dumping | Observed |   | 44 11.776 N, 122 42.532 W | Upper Mill Cr Rd MP 8 | Pile of grow waste, pots, soil bags, irrigation line, approx 5 yd over the side, 60 ft from creek but not in it. |   |   | N | Open | 3 |
| P26-0129 | 2026-03-01T02:35:00Z | 2026-03-01T02:36:59Z | Porter | Suspicious | Observed | G-110 | 44 10.817 N, 122 58.237 W | Donna yard | White box van idling at Donna yard, lights off. OR 291 HDM. Driver says lost, headed for I-5. Nothing open. |   |   | N | Closed | 1 |

## section\_lookup.csv

[Open the file](inputs/section_lookup.csv) · CSV table, 55 KB

| TRS | CENT\_LAT | CENT\_LON | LANDOWNER | ZONE |
|---|---|---|---|---|
| 15S-01E-01 | 44.29581 | -122.63198 | MHT | MOH |
| 15S-01E-02 | 44.29573 | -122.65246 | MHT | MOH |
| 15S-01E-03 | 44.29597 | -122.67256 | BLM | MOH |
| 15S-01E-04 | 44.29581 | -122.69296 | MHT | MOH |
| 15S-01E-05 | 44.29597 | -122.71298 | MHT | MOH |
| 15S-01E-06 | 44.29586 | -122.73298 | OTH | MOH |
| 15S-01E-07 | 44.28146 | -122.73305 | OTH | MOH |
| 15S-01E-08 | 44.28121 | -122.71291 | MHT | MOH |
| 15S-01E-09 | 44.28135 | -122.69277 | BLM | MOH |
| 15S-01E-10 | 44.28131 | -122.67279 | MHT | MOH |
| 15S-01E-11 | 44.28138 | -122.65262 | BLM | MOH |
| 15S-01E-12 | 44.28121 | -122.63213 | MHT | MOH |
| 15S-01E-13 | 44.26693 | -122.63228 | BLM | MOH |
| 15S-01E-14 | 44.26701 | -122.65253 | MHT | MOH |
| 15S-01E-15 | 44.26690 | -122.67274 | BLM | MOH |
| 15S-01E-16 | 44.26695 | -122.69288 | OTH | MOH |
| 15S-01E-17 | 44.26671 | -122.71323 | MHT | MOH |
| 15S-01E-18 | 44.26682 | -122.73345 | MHT | MOH |
| 15S-01E-19 | 44.25255 | -122.73330 | OTH | MOH |
| 15S-01E-20 | 44.25236 | -122.71277 | MHT | MOH |
| 15S-01E-21 | 44.25252 | -122.69263 | MHT | MOH |
| 15S-01E-22 | 44.25256 | -122.67267 | MHT | MOH |
| 15S-01E-23 | 44.25252 | -122.65245 | BLM | MOH |
| 15S-01E-24 | 44.25225 | -122.63243 | OTH | MOH |
| 15S-01E-25 | 44.23788 | -122.63223 | MHT | MOH |
| 15S-01E-26 | 44.23796 | -122.65261 | MHT | MOH |
| 15S-01E-27 | 44.23780 | -122.67244 | BLM | MOH |
| 15S-01E-28 | 44.23797 | -122.69260 | OTH | MOH |
| 15S-01E-29 | 44.23805 | -122.71299 | MHT | MOH |
| 15S-01E-30 | 44.23783 | -122.73317 | OTH | MOH |
| 15S-01E-31 | 44.22326 | -122.73298 | MHT | MOH |
| 15S-01E-32 | 44.22357 | -122.71290 | MHT | MOH |
| 15S-01E-33 | 44.22349 | -122.69263 | MHT | MOH |
| 15S-01E-34 | 44.22340 | -122.67256 | MHT | MOH |
| 15S-01E-35 | 44.22353 | -122.65237 | MHT | MOH |
| 15S-01E-36 | 44.22357 | -122.63239 | MHT | MOH |
| 15S-01W-01 | 44.29603 | -122.75339 | MHT | MOH |
| 15S-01W-02 | 44.29624 | -122.77360 | MHT | MOH |
| 15S-01W-03 | 44.29602 | -122.79349 | BLM | MOH |
| 15S-01W-04 | 44.29630 | -122.81391 | MHT | MOH |
| 15S-01W-05 | 44.29624 | -122.83406 | MHT | MOH |
| 15S-01W-06 | 44.29609 | -122.85435 | MHT | MOH |
| 15S-01W-07 | 44.28180 | -122.85429 | BLM | MOH |
| 15S-01W-08 | 44.28179 | -122.83420 | DHT | MOH |
| 15S-01W-09 | 44.28177 | -122.81366 | OTH | MOH |
| 15S-01W-10 | 44.28184 | -122.79394 | MHT | MOH |
| 15S-01W-11 | 44.28159 | -122.77341 | OTH | MOH |
| 15S-01W-12 | 44.28182 | -122.75344 | MHT | MOH |
| 15S-01W-13 | 44.26736 | -122.75337 | OTH | MOH |
| 15S-01W-14 | 44.26723 | -122.77335 | MHT | MOH |
| 15S-01W-15 | 44.26707 | -122.79345 | BLM | MOH |
| 15S-01W-16 | 44.26709 | -122.81402 | DHT | MOH |
| 15S-01W-17 | 44.26714 | -122.83408 | MHT | MOH |
| 15S-01W-18 | 44.26707 | -122.85449 | MHT | MOH |
| 15S-01W-19 | 44.25274 | -122.85408 | BLM | MOH |
| 15S-01W-20 | 44.25284 | -122.83427 | DHT | MOH |
| 15S-01W-21 | 44.25255 | -122.81399 | BLM | MOH |
| 15S-01W-22 | 44.25273 | -122.79347 | DHT | MOH |
| 15S-01W-23 | 44.25256 | -122.77364 | BLM | MOH |

… (1,345 more rows in the original file)

## webmap\_incidents\_2026-01.geojson

[Open the file](inputs/webmap_incidents_2026-01.geojson) · map data, 180 KB

```
{"type":"FeatureCollection","name":"webmap_incidents_2026-01","features":[
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.33446,43.83262]},"properties":{"inc_id":"CTPA-2025-0060","inc_date":"2025-02-01","type_code":"THEQ","type_label":"Theft - equipment, tools, other","landowner":"ECT","zone":"SIU","loc_prec":"S","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.63794,43.96747]},"properties":{"inc_id":"CTPA-2025-0061","inc_date":"2025-02-02","type_code":"CAMP","type_label":"Illegal camp / occupied vehicle","landowner":"SCT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.41023,44.06712]},"properties":{"inc_id":"CTPA-2025-0062","inc_date":"2025-02-02","type_code":"SHOT","type_label":"Unsafe or closed-area shooting","landowner":"DHT","zone":"MCK","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.47343,43.78945]},"properties":{"inc_id":"CTPA-2025-0063","inc_date":"2025-02-03","type_code":"DUMP","type_label":"Illegal dumping","landowner":"ECT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.63207,43.89073]},"properties":{"inc_id":"CTPA-2025-0064","inc_date":"2025-02-03","type_code":"ABVH","type_label":"Abandoned or burned vehicle","landowner":"BLM","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.09245,43.80017]},"properties":{"inc_id":"CTPA-2025-0065","inc_date":"2025-02-05","type_code":"DUMP","type_label":"Illegal dumping","landowner":"RRT","zone":"ROW","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.53877,43.9306]},"properties":{"inc_id":"CTPA-2025-0066","inc_date":"2025-02-06","type_code":"THEQ","type_label":"Theft - equipment, tools, other","landowner":"WFR","zone":"FCL","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.8191,44.21909]},"properties":{"inc_id":"CTPA-2025-0067","inc_date":"2025-02-06","type_code":"CAMP","type_label":"Illegal camp / occupied vehicle","landowner":"MHT","zone":"MOH","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.9762,44.28005]},"properties":{"inc_id":"CTPA-2025-0068","inc_date":"2025-02-06","type_code":"GATE","type_label":"Gate or lock damage","landowner":"MHT","zone":"MOH","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.59281,44.16527]},"properties":{"inc_id":"CTPA-2025-0069","inc_date":"2025-02-06","type_code":"METL","type_label":"Metal theft","landowner":"DHT","zone":"MCK","loc_prec":"S","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.77556,44.03818]},"properties":{"inc_id":"CTPA-2025-0070","inc_date":"2025-02-08","type_code":"POCH","type_label":"Wildlife / poaching","landowner":"DHT","zone":"FCL","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.45701,44.09644]},"properties":{"inc_id":"CTPA-2025-0071","inc_date":"2025-02-09","type_code":"DUMP","type_label":"Illegal dumping","landowner":"DHT","zone":"MCK","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.94058,44.2088]},"properties":{"inc_id":"CTPA-2025-0072","inc_date":"2025-02-09","type_code":"CAMP","type_label":"Illegal camp / occupied vehicle","landowner":"MHT","zone":"MOH","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.84048,44.03523]},"properties":{"inc_id":"CTPA-2025-0073","inc_date":"2025-02-09","type_code":"CAMP","type_label":"Illegal camp / occupied vehicle","landowner":"WFR","zone":"FCL","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.84906,43.86072]},"properties":{"inc_id":"CTPA-2025-0074","inc_date":"2025-02-11","type_code":"FRPR","type_label":"Forest products without permit","landowner":"RRT","zone":"ROW","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.90903,43.64879]},"properties":{"inc_id":"CTPA-2025-0075","inc_date":"2025-02-11","type_code":"CAMP","type_label":"Illegal camp / occupied vehicle","landowner":"RRT","zone":"ROW","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.78909,43.64085]},"properties":{"inc_id":"CTPA-2025-0076","inc_date":"2025-02-12","type_code":"VAND","type_label":"Vandalism","landowner":"RRT","zone":"ROW","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.82905,44.05212]},"properties":{"inc_id":"CTPA-2025-0077","inc_date":"2025-02-12","type_code":"FIRE","type_label":"Illegal or suspicious fire","landowner":"DHT","zone":"MCK","loc_prec":"T","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.70903,44.24062]},"properties":{"inc_id":"CTPA-2025-0078","inc_date":"2025-02-12","type_code":"GATE","type_label":"Gate or lock damage","landowner":"MHT","zone":"MOH","loc_prec":"T","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.60186,44.00944]},"properties":{"inc_id":"CTPA-2025-0079","inc_date":"2025-02-14","type_code":"ABVH","type_label":"Abandoned or burned vehicle","landowner":"SCT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.4727,43.96311]},"properties":{"inc_id":"CTPA-2025-0080","inc_date":"2025-02-14","type_code":"DUMP","type_label":"Illegal dumping","landowner":"SCT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.27543,43.96707]},"properties":{"inc_id":"CTPA-2025-0081","inc_date":"2025-02-15","type_code":"SUSP","type_label":"Suspicious person or vehicle","landowner":"SCT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.474,43.96218]},"properties":{"inc_id":"CTPA-2025-0082","inc_date":"2025-02-15","type_code":"TRES","type_label":"Trespass","landowner":"SCT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.83855,43.96203]},"properties":{"inc_id":"CTPA-2025-0083","inc_date":"2025-02-16","type_code":"POCH","type_label":"Wildlife / poaching","landowner":"WFR","zone":"FCL","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.82854,44.05229]},"properties":{"inc_id":"CTPA-2025-0084","inc_date":"2025-02-16","type_code":"FRPR","type_label":"Forest products without permit","landowner":"DHT","zone":"MCK","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.33378,43.99189]},"properties":{"inc_id":"CTPA-2025-0085","inc_date":"2025-02-16","type_code":"THEQ","type_label":"Theft - equipment, tools, other","landowner":"SCT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.0743,43.77522]},"properties":{"inc_id":"CTPA-2025-0086","inc_date":"2025-02-17","type_code":"FRPR","type_label":"Forest products without permit","landowner":"RRT","zone":"ROW","loc_prec":"S","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.45169,44.1225]},"properties":{"inc_id":"CTPA-2025-0087","inc_date":"2025-02-18","type_code":"TRES","type_label":"Trespass","landowner":"DHT","zone":"MCK","loc_prec":"S","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.85228,44.14631]},"properties":{"inc_id":"CTPA-2025-0088","inc_date":"2025-02-19","type_code":"DUMP","type_label":"Illegal dumping","landowner":"DHT","zone":"MOH","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.67087,43.87611]},"properties":{"inc_id":"CTPA-2025-0089","inc_date":"2025-02-21","type_code":"DUMP","type_label":"Illegal dumping","landowner":"ECT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.80821,44.26915]},"properties":{"inc_id":"CTPA-2025-0090","inc_date":"2025-02-21","type_code":"FRPR","type_label":"Forest products without permit","landowner":"DHT","zone":"MOH","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.95199,43.83608]},"properties":{"inc_id":"CTPA-2025-0091","inc_date":"2025-02-21","type_code":"FRPR","type_label":"Forest products without permit","landowner":"RRT","zone":"ROW","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.8184,44.21982]},"properties":{"inc_id":"CTPA-2025-0092","inc_date":"2025-02-21","type_code":"SHOT","type_label":"Unsafe or closed-area shooting","landowner":"MHT","zone":"MOH","loc_prec":"T","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.45964,44.04621]},"properties":{"inc_id":"CTPA-2025-0093","inc_date":"2025-02-23","type_code":"TRES","type_label":"Trespass","landowner":"SCT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.6478,44.01961]},"properties":{"inc_id":"CTPA-2025-0094","inc_date":"2025-02-24","type_code":"SUSP","type_label":"Suspicious person or vehicle","landowner":"WFR","zone":"FCL","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.45851,44.04597]},"properties":{"inc_id":"CTPA-2025-0095","inc_date":"2025-02-24","type_code":"GATE","type_label":"Gate or lock damage","landowner":"SCT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.97601,44.25721]},"properties":{"inc_id":"CTPA-2025-0096","inc_date":"2025-02-24","type_code":"TRES","type_label":"Trespass","landowner":"MHT","zone":"MOH","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.8325,43.75852]},"properties":{"inc_id":"CTPA-2025-0097","inc_date":"2025-02-24","type_code":"VAND","type_label":"Vandalism","landowner":"RRT","zone":"ROW","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.47674,43.87686]},"properties":{"inc_id":"CTPA-2025-0099","inc_date":"2025-02-25","type_code":"CAMP","type_label":"Illegal camp / occupied vehicle","landowner":"ECT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.87583,43.8175]},"properties":{"inc_id":"CTPA-2025-0100","inc_date":"2025-02-25","type_code":"GATE","type_label":"Gate or lock damage","landowner":"RRT","zone":"ROW","loc_prec":"T","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-123.53336,44.01155]},"properties":{"inc_id":"CTPA-2025-0101","inc_date":"2025-02-25","type_code":"SHOT","type_label":"Unsafe or closed-area shooting","landowner":"SCT","zone":"SIU","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.54543,44.01587]},"properties":{"inc_id":"CTPA-2025-0102","inc_date":"2025-02-25","type_code":"TRES","type_label":"Trespass","landowner":"WFR","zone":"FCL","loc_prec":"G","load_batch":"2025-02"}},
{"type":"Feature","geometry":{"type":"Point","coordinates":[-122.4723,44.13689]},"properties":{"inc_id":"CTPA-2025-0103","inc_date":"2025-02-26","type_code":"ABVH","type_label":"Abandoned or burned vehicle","landowner":"DHT","zone":"MCK","loc_prec":"S","load_batch":"2025-02"}},

… (the rest is in the original file)
```
