# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CAD\_back-entry\_template.xlsx

[Open the file](inputs/CAD_back-entry_template.xlsx) · Excel workbook, 8 KB

**Sheet: Incidents**

| Incident no. | Card no. | Call received | Nature | Priority | Location | County | Caller (relationship) | Callback no. | Narrative | Disposition | Source / remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Unit times**

| Incident no. | Unit | Vehicle | Dispatched | En route | On scene | At patient | Depart scene | At destination | Destination | Available | Cancelled / reassigned | Source / remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Phone log**

| CDR call ID | In / out | Answered | Length (sec) | Number | Position | Incident no. (or MSG / NONE) | Summary |
|---|---|---|---|---|---|---|---|

**Sheet: Messages**

| Message no. | Time | Phone or radio | From | To | Message | Incident no. | Action taken / still open |
|---|---|---|---|---|---|---|---|

**Sheet: Codes**

| Nature | Priority | Disposition |
|---|---|---|
| ALARM | 1 | TRANS |
| ARREST | 2 | REFUSED |
| ASSAULT | 3 | DECEASED |
| ASSIST |   | ASSIST |
| BREATH |   | NOPT |
| CHEST |   | STANDBY |
| DIABETIC |   | REFER |
| EXPOSURE |   | OPEN |
| FALL |   |   |
| IFT |   |   |
| MVC |   |   |
| OB |   |   |
| SEIZURE |   |   |
| SICK |   |   |
| STANDBY |   |   |
| STROKE |   |   |
| UNCON |   |   |

## COM-14\_downtime\_and\_back-entry.docx

[Open the file](inputs/COM-14_downtime_and_back-entry.docx) · Word document, 38 KB

#### COM-14 CAD downtime and back-entry

Cedar Prairie Health, Regional EMS Communications, Harmon, Iowa  
Owner: R. Jenkins, Communications Manager Revision 6, March 2023 Next review March 2026

##### 1. Scope

What the center does when CAD is unavailable, and how the period is put into CAD afterward. The center answers ambulance requests transferred by the Linden, Oneota and Marsh county 911 centers, its own seven-digit lines and hospital extensions, and dispatches all Cedar Prairie ambulances in the three counties.

##### 2. During downtime

- One COM-14A card for each request. The person who answers starts the card. Position 1 fills in the unit times.

- Messages that do not belong on a card go on the position pad, with a time.

- Units give every status by voice.

- The communications center places the stroke, STEMI and trauma pre-alert to the receiving hospital for the crew.

##### 3. Time

- NetClock is the time of record for CAD, reports and correspondence. It is set from GPS and shows local time on the display above the radio console.

- Back-entry times are date and time in the form 2026-02-14 22:50:00. Where only the minute is known, enter :00 for the seconds and say so in Source / remarks.

- Where more than one source has the same event, use the recording first, then AVL, then the card. Name the source.

- Leave a time blank if no source has it.

##### 4. Incidents

- Every request for ambulance service gets an incident, whether or not a unit goes. Further calls about the same event belong to the same incident.

- A transfer between facilities is its own incident.

- Call received is when the first call about the event was answered here.

- Back-entry numbers run DT-0214-01, -02 and so on, in order of call received for the whole outage, including after midnight.

- An incident that already has a CAD number keeps it and does not get a DT number. Enter only the times and facts CAD is missing.

- Enter each unit assigned on its own line, with the vehicle it was in.

##### 5. Names

- No caller or patient names in back-entry. Enter the relationship and the callback number. Names stay on the cards, which are locked in the records cabinet.

- Staff, crews and physicians are named or given by employee number as usual.

##### 6. Codes

| Code               | Use                                                         |
|--------------------|-------------------------------------------------------------|
| IFT                | Transfer or discharge transport from a facility             |
| ASSIST             | Help given that is not treatment (oxygen supply, lift)      |
| EXPOSURE           | Heat, cold, fumes or chemicals                              |
| UNCON              | Unconscious or overdose, breathing                          |
| SICK               | General illness, or a medical complaint with no better code |
| Priority 1 / 2 / 3 | Lights and siren, life threat / urgent / routine            |
| TRANS              | Patient transported                                         |
| REFUSED            | Patient refused transport                                   |
| DECEASED           | Not transported, pronounced at scene                        |
| NOPT               | Unit arrived, no patient                                    |
| STANDBY            | Standby only                                                |
| REFER              | Passed to another agency, no unit sent                      |
| OPEN               | Not finished                                                |

##### 7. Records

- Cards, pads and recordings are kept as they are. Recordings are kept for 90 days, or longer if the manager asks.

## RE\_CAD\_outage\_0214.eml

[Open the file](inputs/RE_CAD_outage_0214.eml) · email, 1 KB

```
From: Joe Harvey <joe.harvey@cedarprairiehealth.example>
To: Regina Jenkins <regina.jenkins@cedarprairiehealth.example>
Cc: Jamal Palmer <jamal.palmer@cedarprairiehealth.example>
Date: Sun, 15 Feb 2026 06:41:00 -0600
Subject: RE: CAD outage 2/14

Regina,

Short version. The CAD database server failed at 2241 Saturday. We rebuilt it from the last good copy and it was back at 0452. Nothing was saved to CAD in between, so there is nothing for us to recover. CAD's list picks up where it left off.

Exports you asked for are in the folder:
- Recorder, phone side and radio side. Transcripts are automatic and I have not proofread them.
- Phone system call detail, from telecom. It is a different box from ours, and covers both positions.
- AVL history straight from the vendor, all vehicles with a tracker, whether staffed or not.
- CAD incident list from 2000 to 0630.

I restarted the recorder at about 0131 because its disk was filling. It was back before 0135. There is no recording for those few minutes. It sets its clock from NetClock when it starts up, and the last time it was restarted before that was November.

The full cause write-up goes to the IT change board on Thursday.

Joe Harvey
IT Systems, Harmon campus
x4410
```

## avl\_history\_export.csv

[Open the file](inputs/avl_history_export.csv) · CSV table, 126 KB

| vehicle | fix\_time\_utc | lat | lon | speed\_mph | ignition |
|---|---|---|---|---|---|
| 2185 | 2026-02-15T04:30:45Z | 42.91157 | -92.86714 | 0 | OFF |
| 2207 | 2026-02-15T04:30:45Z | 42.79418 | -93.06285 | 0 | OFF |
| 2198 | 2026-02-15T04:31:16Z | 42.90149 | -92.87310 | 0 | ON |
| 2176 | 2026-02-15T04:31:28Z | 42.99714 | -92.54902 | 0 | ON |
| 2240 | 2026-02-15T04:31:29Z | 43.02609 | -93.14195 | 0 | OFF |
| 2163 | 2026-02-15T04:32:00Z | 42.99707 | -92.54905 | 0 | OFF |
| 2244 | 2026-02-15T04:32:19Z | 42.80870 | -92.64782 | 0 | OFF |
| 2250 | 2026-02-15T04:32:36Z | 42.91154 | -92.86718 | 0 | OFF |
| 2231 | 2026-02-15T04:33:03Z | 42.91155 | -92.86721 | 0 | OFF |
| 2185 | 2026-02-15T04:35:44Z | 42.91154 | -92.86720 | 0 | OFF |
| 2207 | 2026-02-15T04:35:44Z | 42.79416 | -93.06279 | 0 | OFF |
| 2198 | 2026-02-15T04:36:16Z | 42.90143 | -92.87308 | 0 | ON |
| 2176 | 2026-02-15T04:36:26Z | 42.99709 | -92.54903 | 0 | ON |
| 2240 | 2026-02-15T04:36:30Z | 43.02613 | -93.14192 | 0 | OFF |
| 2163 | 2026-02-15T04:37:02Z | 42.99710 | -92.54900 | 0 | OFF |
| 2244 | 2026-02-15T04:37:22Z | 42.80875 | -92.64780 | 0 | OFF |
| 2250 | 2026-02-15T04:37:39Z | 42.91154 | -92.86720 | 0 | OFF |
| 2231 | 2026-02-15T04:38:02Z | 42.91165 | -92.86715 | 0 | OFF |
| 2185 | 2026-02-15T04:40:41Z | 42.91158 | -92.86724 | 0 | OFF |
| 2207 | 2026-02-15T04:40:43Z | 42.79418 | -93.06282 | 0 | OFF |
| 2198 | 2026-02-15T04:41:14Z | 42.90141 | -92.87308 | 0 | ON |
| 2176 | 2026-02-15T04:41:25Z | 42.99707 | -92.54899 | 0 | ON |
| 2240 | 2026-02-15T04:41:30Z | 43.02611 | -93.14193 | 0 | OFF |
| 2163 | 2026-02-15T04:42:03Z | 42.99710 | -92.54900 | 0 | OFF |
| 2244 | 2026-02-15T04:42:19Z | 42.80867 | -92.64782 | 0 | OFF |
| 2250 | 2026-02-15T04:42:39Z | 42.91161 | -92.86714 | 0 | OFF |
| 2231 | 2026-02-15T04:43:04Z | 42.91157 | -92.86723 | 0 | OFF |
| 2185 | 2026-02-15T04:45:38Z | 42.91160 | -92.86718 | 0 | OFF |
| 2207 | 2026-02-15T04:45:42Z | 42.79420 | -93.06280 | 0 | OFF |
| 2198 | 2026-02-15T04:46:05Z | 42.90141 | -92.87312 | 3 | ON |
| 2176 | 2026-02-15T04:46:23Z | 42.99710 | -92.54905 | 0 | ON |
| 2240 | 2026-02-15T04:46:28Z | 43.02608 | -93.14190 | 0 | OFF |
| 2198 | 2026-02-15T04:46:35Z | 42.90143 | -92.87134 | 8 | ON |
| 2163 | 2026-02-15T04:47:05Z | 42.99716 | -92.54896 | 0 | OFF |
| 2198 | 2026-02-15T04:47:05Z | 42.90142 | -92.86964 | 14 | ON |
| 2244 | 2026-02-15T04:47:19Z | 42.80875 | -92.64788 | 0 | OFF |
| 2198 | 2026-02-15T04:47:35Z | 42.90140 | -92.86793 | 12 | ON |
| 2250 | 2026-02-15T04:47:37Z | 42.91165 | -92.86719 | 0 | OFF |
| 2198 | 2026-02-15T04:48:05Z | 42.90144 | -92.86617 | 9 | ON |
| 2231 | 2026-02-15T04:48:06Z | 42.91164 | -92.86713 | 0 | OFF |
| 2198 | 2026-02-15T04:48:35Z | 42.90147 | -92.86433 | 7 | ON |
| 2198 | 2026-02-15T04:49:05Z | 42.90146 | -92.86265 | 12 | ON |
| 2198 | 2026-02-15T04:49:35Z | 42.90141 | -92.86090 | 15 | ON |
| 2198 | 2026-02-15T04:50:05Z | 42.90153 | -92.85930 | 12 | ON |
| 2198 | 2026-02-15T04:50:35Z | 42.90280 | -92.85934 | 6 | ON |
| 2185 | 2026-02-15T04:50:41Z | 42.91164 | -92.86715 | 0 | OFF |
| 2207 | 2026-02-15T04:50:41Z | 42.79424 | -93.06286 | 0 | OFF |
| 2198 | 2026-02-15T04:51:05Z | 42.90413 | -92.85928 | 6 | ON |
| 2198 | 2026-02-15T04:51:10Z | 42.90438 | -92.85931 | 0 | ON |
| 2176 | 2026-02-15T04:51:22Z | 42.99710 | -92.54901 | 0 | ON |
| 2240 | 2026-02-15T04:51:28Z | 43.02613 | -93.14192 | 0 | OFF |
| 2231 | 2026-02-15T04:51:55Z | 42.91153 | -92.86721 | 3 | ON |
| 2163 | 2026-02-15T04:52:07Z | 42.99715 | -92.54905 | 0 | OFF |
| 2244 | 2026-02-15T04:52:18Z | 42.80871 | -92.64787 | 0 | OFF |
| 2231 | 2026-02-15T04:52:25Z | 42.91157 | -92.86557 | 12 | ON |
| 2250 | 2026-02-15T04:52:40Z | 42.91155 | -92.86720 | 0 | OFF |
| 2231 | 2026-02-15T04:52:55Z | 42.91160 | -92.86399 | 11 | ON |
| 2231 | 2026-02-15T04:53:25Z | 42.91162 | -92.86233 | 12 | ON |
| 2231 | 2026-02-15T04:53:55Z | 42.91157 | -92.86073 | 6 | ON |

… (2,431 more rows in the original file)

## cad\_incident\_export.csv

[Open the file](inputs/cad_incident_export.csv) · CSV table, 1 KB

| incident\_no | received | nature | priority | location | county | unit | vehicle | dispatched | enroute | on\_scene | at\_patient | depart\_scene | at\_destination | destination | available |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-003184 | 2026-02-14 20:06:41 | SICK | 2 | 1418 130th St, Ritter | Linden | M6 | 2240 | 20:07:55 | 20:09:20 | 20:19:12 | 20:20:40 | 20:41:03 | 21:24:30 | Harmon | 21:49:02 |
| 26-003185 | 2026-02-14 20:51:17 | FALL | 3 | 203 Church St, Pell Grove | Marsh | M3 | 2244 | 20:52:40 | 20:54:11 | 20:57:33 | 20:58:20 |   |   |   | 21:22:10 |
| 26-003186 | 2026-02-14 21:33:08 | BREATH | 1 | 77 Quarry Rd, Dunmore | Oneota | M5 | 2176 | 21:34:02 | 21:35:30 | 21:41:16 | 21:42:50 | 21:58:41 | 22:06:12 | Dunmore | 22:29:55 |
| 26-003187 | 2026-02-14 22:19:02 | CHEST | 2 | Harmon Care Center, 300 Maple St rm 6, Harmon | Linden | M2 | 2198 | 22:20:10 | 22:22:04 | 22:27:31 | 22:29:05 |   |   |   |   |
| 26-003188 | 2026-02-15 04:38:50 | SICK | 3 | 914 Locust St, Harmon | Linden | M1 | 2231 | 04:40:40 | 04:42:00 | 04:46:40 | 04:48:12 | 05:02:55 | 05:07:50 | Harmon | 05:31:04 |
| 26-003189 | 2026-02-15 04:57:40 | FALL | 3 | 1102 Pearl St, Harmon | Linden | M2 | 2198 | 04:58:31 | 05:00:12 | 05:04:40 | 05:06:02 | 05:19:30 | 05:24:15 | Harmon | 05:46:20 |
| 26-003190 | 2026-02-15 06:11:25 | SICK | 2 | Elm Terrace, 410 Birch St Apt 14, Harmon | Linden | M1 | 2231 | 06:12:30 | 06:14:02 | 06:18:44 | 06:20:10 | 06:36:20 | 06:41:02 | Harmon |   |

… (more columns in the original file)

## location\_index.xlsx

[Open the file](inputs/location_index.xlsx) · Excel workbook, 7 KB

**Sheet: Places**

| Place | Town | County | Lat | Lon |
|---|---|---|---|---|
| Harmon station | Harmon | Linden | 42.9116 | -92.8672 |
| Cedar Prairie Medical Center Harmon | Harmon | Linden | 42.9043 | -92.8593 |
| Fleet shop | Harmon | Linden | 42.9174 | -92.8534 |
| Elm Terrace Assisted Living, 410 Birch St | Harmon | Linden | 42.9159 | -92.8573 |
| Harmon Care Center, 300 Maple St | Harmon | Linden | 42.9014 | -92.8731 |
| Pine Motor Lodge, 2340 Hwy 118 E | Harmon | Linden | 42.9101 | -92.8375 |
| 612 Walnut St | Harmon | Linden | 42.9058 | -92.8751 |
| Walnut St &amp; 4th St | Harmon | Linden | 42.9087 | -92.8751 |
| 505 Court St | Harmon | Linden | 42.9072 | -92.8632 |
| 914 Locust St | Harmon | Linden | 42.9000 | -92.8652 |
| Pell Grove station | Pell Grove | Marsh | 42.8087 | -92.6478 |
| Prairie View Care Center, 800 6th Ave | Pell Grove | Marsh | 42.8058 | -92.6439 |
| 508 Main St | Pell Grove | Marsh | 42.8072 | -92.6458 |
| St. Olin station | St. Olin | Marsh | 42.7942 | -93.0628 |
| 1207 Elm St | St. Olin | Marsh | 42.7913 | -93.0609 |
| Dunmore station | Dunmore | Oneota | 42.9971 | -92.5490 |
| Cedar Prairie Dunmore Hospital | Dunmore | Oneota | 42.9942 | -92.5431 |
| Elgar (town) | Elgar | Oneota | 42.9681 | -92.6182 |
| Ritter station | Ritter | Linden | 43.0261 | -93.1419 |
| 219 3rd St | Ritter | Linden | 43.0246 | -93.1399 |
| Quill Co-op elevator | Quill | Linden | 43.0130 | -92.8632 |
| Hwy 207 mile 41 | Quill | Linden | 43.0116 | -92.8652 |
| Hwy 207 mile 47 | rural | Linden | 43.0986 | -92.8652 |
| Zion Lutheran Church and cemetery, 310th St | rural | Marsh | 42.7507 | -92.8138 |
| Brandt (town), volunteer first responders | Brandt | Marsh | 42.7217 | -92.8553 |
| Cell site 4471 | Pell Grove | Marsh | 42.8087 | -92.6300 |
| Cell site 4465 | Quill | Linden | 43.0101 | -92.8593 |
| Cell site 4468 | Harmon | Linden | 42.9101 | -92.9403 |
| Cedar Prairie Marlow (cath lab) | Marlow | Dale | 42.3014 | -92.8652 |

**Sheet: Address grid**

- Rule
- Rural addresses in Linden, Oneota and Marsh counties use one grid. Ten numbers to the mile.
- Numbered STREETS run east-west and go up as you go south: 100th St is at lat 43.0551, 200th St at 42.9101, 300th St at 42.7652.
- Numbered AVENUES run north-south and go up as you go east: 100th Ave is at lon -93.1024, 200th Ave at -92.9047, 300th Ave at -92.7071.
- The house number gives the cross street, so 1160 280th St is just west of 120th Ave.
- County lines: 240th St divides Marsh (south) from Linden and Oneota (north). 240th Ave divides Linden (west) from Oneota (east).
- Hwy 118 follows 200th St. Hwy 207 follows 220th Ave. Mile markers on 207 go up northbound, mile 34 is at Hwy 118.

## night\_roster\_2026-02-14.xlsx

[Open the file](inputs/night_roster_2026-02-14.xlsx) · Excel workbook, 8 KB

**Sheet: Units**

| Night roster, Sat 14 Feb 2026 into Sun 15 Feb 2026. Printed 1745. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Unit | Station | Vehicle | Mobile radio ID | Portable ID | Crew | Level | On | Off |
| M1 Medic 1 | Harmon | 2231 | 742231 | 741101 | 5044 / 5171 | ALS | 1800 | 0600 |
| M2 Medic 2 | Harmon | 2198 | 742198 | 741201 | W. Dubois / 5160 | ALS | 1800 | 0600 |
| M3 Medic 3 | Pell Grove | 2244 | 742244 | 741301 | 5027 / 5188 | ALS | 1800 | 0600 |
| M4 Medic 4 | St. Olin | 2207 | 742207 | 741401 | 5093 / 5102 | ALS | 1800 | 0600 |
| M5 Medic 5 | Dunmore | 2176 | 742176 | 741501 | G. Scott / 5139 | ALS | 1800 | 0600 |
| M6 Medic 6 | Ritter | 2240 | 742240 | 741601 | 5066 / 5175 | ALS | 1800 | 0600 |
| T7 Transfer 7 | Harmon | 2185 | 742185 | 741701 | 5201 / 5208 | BLS | 1200 | 0000 |
| EMS1 Supervisor | Harmon | 2250 | 742250 | 741001 | H. Crawford | ALS | 1800 | 0600 |
| Spare | Dunmore | 2163 | 742163 | - | unstaffed |   |   |   |
| Spare | Harmon | 2152 | 742152 | - | in shop, transmission |   |   |   |

**Sheet: Comm center**

| Position | Radio console ID | On duty | Emp. no. | Shift | Main job |
|---|---|---|---|---|---|
| POS1 | 740001 | Jamal Palmer | 5112 | 1800-0600 | Radio, phones |
| POS2 | 740002 | Ebony Dunn | 5130 | 1800-0600 | Phones, radio relief |
| Manager on call |   | Regina Jenkins | 4870 |   |   |
| IT on call |   | Joe Harvey | 4415 |   | x4410 |

**Sheet: Phone list**

| Who | Number |
|---|---|
| Marsh County Sheriff dispatch (D. Gardner nights) | 641-555-0190 |
| Linden County Sheriff dispatch | 641-555-0191 |
| Oneota County Sheriff dispatch | 641-555-0192 |
| Elgar Ambulance (volunteer) | 641-555-0193 |
| Cedar Prairie Dunmore Hospital ED | 641-555-0195 |
| Harmon Police | 641-555-0196 |
| Cedar Prairie Medical Center Harmon ED | x2100 |
| 3 West, Harmon | x2310 |
| H. Crawford cell | 641-555-0160 |
| Iowa DOT garage, Harmon | 800-555-0151 |
| Prairie Link REC outage desk | 800-555-0166 |
| LifeWing (air) | 800-555-0170 |
| AirMed Upper Valley (air) | 800-555-0174 |

## outage\_cards\_and\_pads\_scan.pdf

[Open the file](inputs/outage_cards_and_pads_scan.pdf) · PDF, 2.1 MB

14 drawn or scanned pages (2,184 KB).

## phone\_recorder\_transcripts.docx

[Open the file](inputs/phone_recorder_transcripts.docx) · Word document, 54 KB

#### Logging recorder - telephone segments

Recorder: HARMON-LOG1 Channels: PHONE POS1, PHONE POS2 Export run 2026-02-15 06:22 by jharvey

Automatic transcript. Numbers in \[ \] are minutes:seconds from segment start. LINE is everyone on the far end of the call, including the transferring agency. Caller and patient names have been taken out of this export.

**SEG 771214 PHONE POS1 INCOMING START 2026-02-14 22:50:45 LENGTH 00:52**

\[00:00\] POS1: Communications, Palmer.

\[00:02\] LINE: Jamal, it's Joe Harvey in IT. I see you lost CAD.

\[00:06\] POS1: Yeah, both screens froze at 2241. Phones and radio are okay.

\[00:11\] LINE: It's the application server, the whole cluster's down, not just you. I don't have a time for you. Plan on hours.

\[00:20\] POS1: Okay. We're on cards. Is the recorder still running?

\[00:24\] LINE: Logger's up, it's on its own box. AVL's the vendor's, so that's still collecting, you just can't see it.

\[00:33\] POS1: Alright. Call when you know something.

\[00:36\] LINE: Will do. I'm driving in, so give me a while, it's pure ice out here.

\[00:42\] POS1: Be careful.

**SEG 771217 PHONE POS1 INCOMING START 2026-02-14 22:55:45 LENGTH 01:28**

\[00:00\] POS1: Cedar Prairie ambulance, what is the address of the emergency?

\[00:03\] LINE: Hi, it's Elm Terrace, 410 Birch. I've got a lady on the floor, apartment 9.

\[00:09\] POS1: 410 Birch, apartment 9. Tell me exactly what happened.

\[00:12\] LINE: She slid off the edge of the bed reaching for her slippers. She's seventy-eight. She's awake and mad about it.

\[00:20\] POS1: Did she hit her head?

\[00:22\] LINE: She says no. I didn't see it. There's no bump I can find. She's not on a blood thinner, I looked.

\[00:31\] POS1: Any pain anywhere?

\[00:33\] LINE: Her left wrist's a little sore. We're not allowed to lift, that's the thing.

\[00:39\] POS1: Okay. Don't move her, keep her warm, and I'll have them come to the front. Is the door locked?

\[00:45\] LINE: After nine, yes. I'll be at it.

\[00:48\] POS1: And you are?

\[00:50\] LINE: I'm the night aide.

\[00:52\] POS1: We're getting somebody started. Roads are bad so give them a few minutes. Call back if she changes.

\[01:00\] LINE: Okay, thank you.

**SEG 771225 PHONE POS2 INCOMING START 2026-02-14 22:59:35 LENGTH 01:10**

\[00:00\] POS2: Communications, this is Ebony.

\[00:02\] LINE: Hi, it's 3 West. I have a discharge going back to Elm Terrace and the wheelchair van quit running at eight.

\[00:10\] POS2: They okay to sit up or do they need the cot?

\[00:13\] LINE: Cot. She's eighty-one, post-op day four on a hip, she can't sit that long. No oxygen, no drips.

\[00:21\] POS2: Transfer 7's on till midnight. I'll send them now. What room?

\[00:25\] LINE: Three-fourteen. Paperwork's done.

\[00:28\] POS2: Is Elm Terrace expecting her?

\[00:30\] LINE: They are, I talked to the aide about an hour ago. Apartment 22.

\[00:36\] POS2: Okay, about ten minutes.

**SEG 771228 PHONE POS2 INCOMING START 2026-02-14 23:02:30 LENGTH 02:11**

\[00:00\] LINE: Marsh County with a transfer, sixty-nine-year-old female, trouble breathing, 1160 280th Street. Go ahead, sir.

\[00:08\] POS2: Ambulance. Can you tell me the address again?

\[00:11\] LINE: 1160 280th Street. It's a mile west, no, half a mile west of St. Olin.

\[00:17\] POS2: Okay, tell me what's going on.

\[00:19\] LINE: My wife's got COPD and she can't get her air. She's done two nebulizers and it's not touching it.

\[00:27\] POS2: Is she awake and able to talk to you?

\[00:30\] LINE: Few words at a time. She's sitting forward on the edge of the chair.

\[00:36\] POS2: Is she changing color at all?

\[00:39\] LINE: Lips don't look good. Kind of gray.

\[00:43\] POS2: Alright, help's being sent while I talk to you. Is she on oxygen at home?

\[00:48\] LINE: Two liters. I turned it up to three.

\[00:52\] POS2: Leave it right there. Don't make her lie down, let her sit how she wants. Unlock the door, turn the porch light on and put any dogs up.

\[01:04\] LINE: Dog's in the basement.

\[01:07\] POS2: Good. Gather up her medicines. If she gets sleepy or quits answering you, call right back.

\[01:15\] LINE: How long?

\[01:16\] POS2: They're coming from St. Olin, so not long, but the road's slick. I'll stay on with you another minute.

\[01:30\] LINE: She's nodding at me. Okay.

\[01:50\] LINE: I can see the porch light's on. I'll go stand at the door.

\[01:58\] POS2: Go ahead. Call back if anything changes.

**SEG 771243 PHONE POS2 OUTGOING START 2026-02-14 23:10:55 LENGTH 00:44**

\[00:00\] LINE: Hello?

\[00:01\] POS2: This is the ambulance communications center in Harmon. We had a 911 call from this phone that hung up.

\[00:08\] LINE: Oh my gosh. I'm sorry. It was in my coat pocket. I'm scraping the windshield.

\[00:14\] POS2: Is there any kind of emergency there?

\[00:16\] LINE: No, no. Everything's fine, we were just at the Valentine's supper.

\[00:21\] POS2: You're able to talk freely? Yes or no is fine.

\[00:25\] LINE: Yes. Honest, it was the pocket.

\[00:29\] POS2: Alright. Lock the screen before you put it away. Drive careful.

**SEG 771246 PHONE POS1 INCOMING START 2026-02-14 23:14:05 LENGTH 01:58**

\[00:00\] LINE: Marsh County, transferring a fall, 3605 250th Street. Ma'am, go ahead.

\[00:06\] POS1: Ambulance, what's the address you need us at?

\[00:09\] LINE: 3605 250th Street, Pell Grove. It's my dad's place, he went down on the back steps.

\[00:16\] POS1: 3605 250th Street. Is he awake and talking?

\[00:20\] LINE: He is. He's eighty-three. He's in the entryway now, he crawled in. His leg's turned out funny and he can't put any weight on it.

\[00:31\] POS1: Which leg?

\[00:32\] LINE: The right one. Hip, I think.

\[00:35\] POS1: Did he hit his head or pass out?

\[00:38\] LINE: No. He says his feet went out from under him.

\[00:43\] POS1: How long was he outside?

\[00:46\] LINE: Ten minutes? He's shivering.

\[00:50\] POS1: Don't try to straighten that leg. Get blankets over him and under him if you can do it without rolling him. Nothing to eat or drink.

\[01:02\] LINE: Okay.

\[01:05\] POS1: Ambulance is coming from Pell Grove. What phone are you on if I need you?

\[01:11\] LINE: This one, the house phone. I'm his daughter.

\[01:16\] POS1: Okay. Put the yard light on for me.

**SEG 771252 PHONE POS2 INCOMING START 2026-02-14 23:20:35 LENGTH 24:25**

\[00:00\] LINE: Marsh County, Gardner, with a transfer. Male down, not breathing right, 2418 310th Avenue. Go ahead, ma'am.

\[00:08\] POS2: Ambulance. What is the address of the emergency?

\[00:12\] LINE: Twenty-four eighteen three-tenth. My husband, he fell down in the kitchen.

\[00:17\] POS2: 2418 310th Avenue, is that right?

\[00:20\] LINE: Yes - yes, please, he's on the floor.

\[00:25\] POS2: Is he awake?

\[00:28\] LINE: No. He won't answer me.

\[00:31\] POS2: Is he breathing?

\[00:34\] LINE: Sort of. He's making a snoring noise every once in a while. Like gasping.

\[00:43\] POS2: Okay. How old is he?

\[00:47\] LINE: Sixty-six.

\[00:50\] POS2: Does he have any heart problems?

\[00:54\] LINE: He had a stent two years ago. He was just standing there.

\[01:02\] POS2: Look at his chest. Is it going up and down like normal?

\[01:08\] LINE: No. No, it stopped. He did the noise again.

\[01:22\] POS2: Okay. He needs CPR and I'm going to tell you how to do it. Put the phone on speaker. Get him flat on his back on the floor.

\[01:34\] LINE: He's on his back. He's on his back.

\[01:40\] POS2: Kneel next to him. Heel of your hand in the center of his chest, other hand on top. Push down hard, at least two inches, and let it come all the way up.

\[01:54\] POS2: Fast. Twice a second. Count out loud with me. One, two, three, four.

\[02:06\] LINE: Okay I'm - I'm pushing. One, two, three, four.

\[02:11\] POS2: Keep going. One, two, three, four. Don't stop. The ambulance has been sent.

\[02:30\] LINE: \[counting\]

\[02:51\] POS2: Good. You're doing it right. Keep that up. Is anybody else in the house?

\[02:57\] LINE: No. It's just us.

\[03:00\] POS2: Is the door unlocked?

\[03:03\] LINE: The back one is. We never lock it.

\[03:07\] POS2: Keep pushing. Let the chest come all the way up.

\[03:25\] LINE: \[counting\]

\[04:22\] POS2: One, two, three, four. You're doing a good job.

\[05:11\] LINE: He made the noise again. Do I stop?

\[05:15\] POS2: No. Don't stop. Keep pushing.

\[06:06\] LINE: I can't. My arms.

\[06:10\] LINE: \[compressions not heard\]

\[06:14\] POS2: I know. Deep breath. Lock your elbows and use your weight, not your arms. Ready? Go. One, two, three.

\[06:32\] LINE: One, two, three, four. Okay.

\[06:36\] POS2: That's it. Keep going.

\[07:30\] LINE: \[counting\]

\[08:25\] POS2: Still with you. Push hard. Two inches.

\[09:20\] LINE: Where are they?

\[09:23\] POS2: They're close. Keep pushing. Don't stop until somebody takes over from you.

\[10:57\] POS1: \[background\] Ebony, Medic 3's at the address, there's no house there.

\[11:32\] POS2: Ma'am, the ambulance is on 310th Avenue and they can't find you. What's by you? What road do you turn off of?

\[11:45\] LINE: Avenue? No. No, we're on the street. 310th Street. We're just west of Zion Lutheran, by the cemetery.

\[11:54\] POS2: 2418 310th Street.

\[11:56\] LINE: Yes. Street. Oh God. Are they coming?

\[12:00\] POS2: They're coming. Don't stop pushing. Jamal, it's Street. 310th Street, by Zion cemetery.

\[12:09\] POS1: \[background\] Got it.

\[12:20\] POS2: One, two, three, four. Keep going for me.

\[13:50\] LINE: \[counting\]

\[15:05\] LINE: I'm so tired.

\[15:08\] POS2: I know you are. You're the one keeping him going. One, two, three, four.

\[16:50\] POS2: The Brandt fire people are on the way to you too. They're closer.

\[16:56\] LINE: Okay. Okay. One, two, three.

\[19:40\] LINE: \[counting\]

\[21:30\] POS2: Still with you. Listen for a truck.

\[22:42\] LINE: There's lights. There's somebody. They're coming in.

\[22:50\] POS2: Keep pushing until they tell you to stop.

\[22:57\] LINE: \[male voice\] Brandt First Responders. We've got it, ma'am. Come over here.

\[23:08\] POS2: Let them take over. You did everything right.

\[24:00\] LINE: \[device voice\] Analyzing heart rhythm. No shock advised.

\[24:12\] POS2: I'm going to let you go now so they can work. The ambulance is right behind them.

\[24:19\] LINE: Okay.

**SEG 771265 PHONE POS1 INCOMING START 2026-02-14 23:26:30 LENGTH 01:02**

\[00:00\] POS1: Cedar Prairie ambulance.

\[00:02\] LINE: I called about my dad, 250th Street. I thought they were coming from town.

\[00:08\] POS1: They were, ma'am, they had to be sent to something life-threatening. I've got another ambulance coming to you from Dunmore. It'll be about twenty minutes.

\[00:19\] LINE: Twenty minutes. He's really hurting.

\[00:22\] POS1: Is he still awake and talking normal?

\[00:25\] LINE: Yes.

\[00:27\] POS1: Still shivering?

\[00:28\] LINE: Not as bad. I've got three quilts on him.

\[00:33\] POS1: That's right. Keep him still. If he gets confused or sleepy, call me right back on 911.

\[00:41\] LINE: Okay.

**SEG 771279 PHONE POS1 OUTGOING START 2026-02-14 23:33:35 LENGTH 00:50**

\[00:00\] LINE: Marsh County, Gardner.

\[00:02\] POS1: Harmon EMS. That cardiac arrest you sent us is 2418 310th STREET, not Avenue. West of Zion Lutheran. CPR's in progress.

\[00:12\] LINE: Street. Shoot. Okay.

\[00:15\] POS1: Can you tone Brandt First Responders? My medic's fifteen-plus out.

\[00:19\] LINE: Toning them now. 2418 310th Street.

\[00:23\] POS1: That's it. And I'll want a deputy if you've got one.

\[00:27\] LINE: Closest one's in Pell Grove. I'll start him.

**SEG 771289 PHONE POS1 INCOMING START 2026-02-14 23:45:45 LENGTH 01:11**

\[00:00\] LINE: Linden County, I have a crash on 207 with injuries, transferring. Go ahead, sir.

\[00:06\] POS1: Ambulance, where's the crash?

\[00:08\] LINE: 207 north of Harmon, right by the Quill elevator, mile 41. Semi's jackknifed across both lanes and a pickup went into the side of him.

\[00:19\] POS1: How many people hurt?

\[00:21\] LINE: Two in the pickup. One's holding his arm, the other one's got blood all down his face. They're both talking.

\[00:31\] POS1: Anybody trapped?

\[00:33\] LINE: No, they're standing up. Well, one's sitting on the tailgate.

\[00:39\] POS1: Is the semi driver hurt?

\[00:41\] LINE: He's walking around. He says no.

\[00:45\] POS1: Anything leaking, any fire?

\[00:48\] LINE: Not that I can see.

\[00:50\] POS1: Pull well off the road and stay in your vehicle. Other people can't see them. Help's on the way.

\[00:58\] LINE: I'm just coming through from the south, I'm parked behind with my flashers on.

**SEG 771293 PHONE POS2 INCOMING START 2026-02-14 23:48:30 LENGTH 01:24**

\[00:00\] LINE: Linden County, another caller on that 207 crash. Go ahead.

\[00:05\] POS2: Ambulance. What is the location?

\[00:08\] LINE: I'm the driver of the truck. 207, I'm looking at the mile 41 sign. I'm across the whole road.

\[00:17\] POS2: Are you hurt?

\[00:19\] LINE: No ma'am. The two in the pickup are. One of 'em's cut on the forehead, pretty good.

\[00:27\] POS2: Are they awake?

\[00:29\] LINE: Yeah. Both talking. Older fella's got his arm hugged up to him.

\[00:36\] POS2: What are you hauling?

\[00:38\] LINE: Distillers grain. Nothing that'll hurt you.

\[00:42\] POS2: Have him hold a clean cloth on the cut, firm pressure, don't keep looking at it. Keep them in a warm cab if you've got one.

\[00:55\] LINE: I can put them in mine.

\[00:58\] POS2: Do that if they can climb up on their own. Do you have triangles out?

\[01:03\] LINE: South side, yes. I'm fixing to do the north side.

\[01:08\] POS2: Watch for traffic. There's an ambulance coming to you.

**SEG 771299 PHONE POS2 OUTGOING START 2026-02-14 23:50:55 LENGTH 00:45**

\[00:00\] LINE: Linden County.

\[00:01\] POS2: Harmon EMS. On the 207 crash at mile 41, I've got Medic 2 on the way, two patients, nobody trapped. Are you rolling fire?

\[00:11\] LINE: Quill Fire's paged for traffic control. I have one deputy for the whole county and he's headed there.

\[00:20\] POS2: Okay. Road's fully blocked is what they're telling me.

\[00:24\] LINE: That's what I've got too. I'm calling the DOT next.

**SEG 771304 PHONE POS2 INCOMING START 2026-02-14 23:56:55 LENGTH 00:12**

\[00:00\] POS2: Ambulance, what is the -

\[00:01\] LINE: \[wind noise\] Hello? We went off the - hello? She's -

\[00:07\] LINE: \[wind noise\]

\[00:12\] LINE: \[disconnected\]

**SEG 771307 PHONE POS2 OUTGOING START 2026-02-14 23:57:45 LENGTH 00:21**

\[00:00\] LINE: \[recorded greeting\] The wireless customer you are calling is not available. Please leave a message after the tone.

\[00:10\] POS2: This is the ambulance, you called 911. Call 911 back if you need help.

**SEG 771312 PHONE POS2 INCOMING START 2026-02-15 00:02:15 LENGTH 01:38**

\[00:00\] LINE: Linden County, transferring, I think it's that 207 crash again. Go ahead.

\[00:05\] POS2: Ambulance, is this the crash on 207?

\[00:08\] LINE: Yes. Yes, 207. We're on our side in the ditch. My sister's leg is stuck.

\[00:15\] POS2: Okay, we've already got an ambulance right there.

\[00:18\] LINE: I don't see anybody.

\[00:20\] POS2: It's hard to see out there. Are you in the pickup?

\[00:24\] LINE: No, we're in my car. It's a white Equinox. I'm out, I climbed out the top. She can't.

\[00:33\] POS2: Is she awake?

\[00:35\] LINE: She's awake. The dash is down on her leg. She's really cold.

\[00:41\] POS2: Okay. Can you see the semi from where you are?

\[00:45\] LINE: What semi? I can't see anything. There's a green sign, it says 70th Street.

\[00:53\] POS2: Okay. Stay out of the road. Don't try to pull her out. Put anything you've got over her, coats, blankets.

\[01:03\] LINE: When are they coming?

\[01:05\] POS2: They should be right up with you, they're at that crash now. Stay where they can see you.

\[01:14\] LINE: My phone's at four percent.

\[01:17\] POS2: Then hang up and save it. Call back if she gets worse.

**SEG 771317 PHONE POS1 INCOMING START 2026-02-15 00:05:35 LENGTH 01:32**

\[00:00\] LINE: Linden County with a caller on 207. Go ahead.

\[00:04\] POS1: Ambulance. Where are you?

\[00:06\] LINE: I'm northbound on 207. I got around that semi on the shoulder, the deputy waved me by, and there's another one up here.

\[00:16\] POS1: Another what?

\[00:18\] LINE: Another wreck. White SUV on its side, west ditch. There's a girl standing there waving. It's way up from the semi. Five, six miles.

\[00:29\] POS1: Did you pass a mile marker or a road sign?

\[00:33\] LINE: I just passed 70th Street and it was right there before it.

\[00:39\] POS1: So that's not the semi crash.

\[00:41\] LINE: No, no. This is way north of that.

\[00:45\] POS1: Are you stopped with them?

\[00:47\] LINE: I'm turning around now. She's hollering somebody's pinned.

\[00:52\] POS1: Okay. I'm getting you your own ambulance. If you can stay with them with your lights on, do it. Let the one standing sit in your car and get warm.

\[01:04\] LINE: Yeah. Yeah, I'll do that.

\[01:08\] POS1: Tell her don't pull on the one that's pinned.

**SEG 771324 PHONE POS1 OUTGOING START 2026-02-15 00:09:05 LENGTH 00:48**

\[00:00\] LINE: Linden County.

\[00:01\] POS1: Harmon EMS. There are two crashes on 207, not one. Second one's a white SUV on its side, west ditch at 70th Street, mile 47, one pinned.

\[00:13\] LINE: You're kidding. Okay. Mile 47.

\[00:17\] POS1: I need Quill's extrication tools up there. Medic 6 is coming from Ritter so he's the better part of half an hour.

\[00:25\] LINE: I'll split Quill off the semi and send the rescue truck north.

\[00:30\] POS1: Thank you.

**SEG 771330 PHONE POS2 INCOMING START 2026-02-15 00:15:45 LENGTH 02:06**

\[00:00\] LINE: Oneota County, fifty-eight-year-old male, chest pain, 4210 140th Street. Go ahead, ma'am.

\[00:07\] POS2: Ambulance. Confirm the address for me?

\[00:10\] LINE: 4210 140th Street. East of Dunmore.

\[00:14\] POS2: Okay, tell me exactly what happened.

\[00:17\] LINE: My husband's got chest pain. He came in from feeding cattle about eleven-thirty and it hasn't quit.

\[00:25\] POS2: Is he awake? Breathing okay?

\[00:28\] LINE: He's awake. He's sweating like it's July and he's kind of gray.

\[00:35\] POS2: Has he ever had a heart attack?

\[00:38\] LINE: No. Blood pressure, is all.

\[00:42\] POS2: Is he allergic to aspirin? Any bleeding problems, any stroke?

\[00:47\] LINE: No. No to all of it.

\[00:50\] POS2: Do you have regular aspirin, or baby aspirin?

\[00:54\] LINE: Baby. Eighty-one.

\[00:57\] POS2: Have him chew four of them. Chew, don't swallow whole.

\[01:03\] LINE: Okay, he's doing it.

\[01:10\] POS2: I need to be honest with you, every ambulance I have is out on a call. The first one that clears is yours. I'm going to keep checking on you.

\[01:22\] LINE: How long is that?

\[01:24\] POS2: I don't have a time. I'm going to try the Elgar crew too. Let him rest however he's comfortable. If he passes out or stops breathing normally, call 911 right then.

\[01:37\] LINE: Alright.

\[01:40\] POS2: Did he take the aspirin?

\[01:43\] LINE: He did. All four.

**SEG 771331 PHONE POS1 INCOMING START 2026-02-15 00:18:05 LENGTH 00:41**

\[00:00\] POS1: Ambulance, Palmer.

\[00:02\] LINE: Linden County. 207's closed both directions, 130th Street to 70th Street, as of 0010. Deputy's got a barricade at each end.

\[00:12\] POS1: My units can still get through to the crashes?

\[00:15\] LINE: Yours can, they'll wave you. But Medic 6 won't get south past the semi. He'll have to come out on 100th.

\[00:24\] POS1: I'll tell him. 130th to 70th, closed.

**SEG 771332 PHONE POS2 OUTGOING START 2026-02-15 00:18:55 LENGTH 00:48**

\[00:00\] LINE: Elgar Ambulance.

\[00:02\] POS2: It's Harmon EMS. I've got a chest pain at 4210 140th Street and I'm out of trucks. Can you cover?


… (the rest is in the original file)

## phone\_system\_call\_detail.csv

[Open the file](inputs/phone_system_call_detail.csv) · CSV table, 7 KB

| call\_id | direction | trunk | ring\_start | answered | released | position | number | class\_of\_service | ali\_text | ali\_lat | ali\_lon | uncertainty\_m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 88142 | IN | PBX | 2026-02-14 22:45:02 | 2026-02-14 22:45:07 | 2026-02-14 22:45:59 | 1 | x4410 | INT |   |   |   |   |
| 88143 | IN | ADMIN-2 | 2026-02-14 22:50:01 | 2026-02-14 22:50:07 | 2026-02-14 22:51:35 | 1 | 641-555-0110 |   | ELM TERRACE ASSISTED LIVING |   |   |   |
| 88145 | IN | PBX | 2026-02-14 22:53:53 | 2026-02-14 22:53:57 | 2026-02-14 22:55:07 | 2 | x2310 | INT |   |   |   |   |
| 88146 | IN | 911-MARSH | 2026-02-14 22:56:47 | 2026-02-14 22:56:52 | 2026-02-14 22:59:03 | 2 | 641-555-0113 | RESD | 1160 280TH ST, ST OLIN | 42.79420 | -93.07075 |   |
| 88147 | IN | 911-LINDEN | 2026-02-14 23:04:18 |   | 2026-02-14 23:04:27 |   | 641-555-0115 | WPH2 | LAT/LON ONLY | 42.90870 | -92.86917 | 38 |
| 88148 | OUT | LD | 2026-02-14 23:05:09 | 2026-02-14 23:05:17 | 2026-02-14 23:06:01 | 2 | 641-555-0115 |   |   |   |   |   |
| 88149 | IN | 911-MARSH | 2026-02-14 23:08:21 | 2026-02-14 23:08:27 | 2026-02-14 23:10:25 | 1 | 641-555-0118 | RESD | 3605 250TH ST, PELL GROVE | 42.83768 | -92.58755 |   |
| 88150 | IN | 911-MARSH | 2026-02-14 23:14:53 | 2026-02-14 23:14:57 | 2026-02-14 23:39:22 | 2 | 641-555-0122 | WPH1 | CELL SITE 4471 SW SECTOR, 3390 270TH ST, PELL GROVE | 42.80870 | -92.63004 |   |
| 88151 | IN | ADMIN-1 | 2026-02-14 23:20:40 | 2026-02-14 23:20:52 | 2026-02-14 23:21:54 | 1 | 641-555-0118 |   |   |   |   |   |
| 88152 | OUT | LD | 2026-02-14 23:27:54 | 2026-02-14 23:27:57 | 2026-02-14 23:28:47 | 1 | 641-555-0190 |   |   |   |   |   |
| 88153 | IN | 911-LINDEN | 2026-02-14 23:40:01 | 2026-02-14 23:40:07 | 2026-02-14 23:41:18 | 1 | 641-555-0127 | WPH2 | LAT/LON ONLY | 43.01087 | -92.86522 | 21 |
| 88154 | IN | 911-LINDEN | 2026-02-14 23:42:45 | 2026-02-14 23:42:52 | 2026-02-14 23:44:16 | 2 | 641-555-0129 | WPH2 | LAT/LON ONLY | 43.01159 | -92.86522 | 14 |
| 88155 | OUT | LD | 2026-02-14 23:45:14 | 2026-02-14 23:45:17 | 2026-02-14 23:46:02 | 2 | 641-555-0191 |   |   |   |   |   |
| 88156 | IN | 911-LINDEN | 2026-02-14 23:51:09 | 2026-02-14 23:51:17 | 2026-02-14 23:51:29 | 2 | 641-555-0133 | WPH2 | LAT/LON ONLY | 43.09638 | -92.86542 | 30 |
| 88157 | OUT | LD | 2026-02-14 23:51:52 | 2026-02-14 23:52:07 | 2026-02-14 23:52:28 | 2 | 641-555-0133 |   |   |   |   |   |
| 88158 | IN | 911-LINDEN | 2026-02-14 23:56:32 | 2026-02-14 23:56:37 | 2026-02-14 23:58:15 | 2 | 641-555-0133 | WPH2 | LAT/LON ONLY | 43.09710 | -92.86522 | 26 |
| 88159 | IN | 911-LINDEN | 2026-02-14 23:59:51 | 2026-02-14 23:59:57 | 2026-02-15 00:01:29 | 1 | 641-555-0136 | WPH1 | CELL SITE 4465 N SECTOR, 1310 HWY 207, QUILL | 43.01014 | -92.85929 |   |
| 88160 | OUT | LD | 2026-02-15 00:03:24 | 2026-02-15 00:03:27 | 2026-02-15 00:04:15 | 1 | 641-555-0191 |   |   |   |   |   |
| 88161 | IN | 911-ONEOTA | 2026-02-15 00:10:01 | 2026-02-15 00:10:07 | 2026-02-15 00:12:13 | 2 | 641-555-0140 | RESD | 4210 140TH ST, DUNMORE | 42.99710 | -92.46798 |   |
| 88163 | IN | ADMIN-1 | 2026-02-15 00:12:22 | 2026-02-15 00:12:27 | 2026-02-15 00:13:08 | 1 | 641-555-0191 |   | LINDEN COUNTY SHERIFF |   |   |   |
| 88164 | OUT | LD | 2026-02-15 00:12:59 | 2026-02-15 00:13:17 | 2026-02-15 00:14:05 | 2 | 641-555-0193 |   |   |   |   |   |
| 88165 | OUT | LD | 2026-02-15 00:17:21 | 2026-02-15 00:17:27 | 2026-02-15 00:18:19 | 2 | 641-555-0140 |   |   |   |   |   |
| 88166 | OUT | LD | 2026-02-15 00:19:03 | 2026-02-15 00:19:07 | 2026-02-15 00:19:51 | 1 | 641-555-0190 |   |   |   |   |   |
| 88167 | IN | 911-MARSH | 2026-02-15 00:23:51 | 2026-02-15 00:23:57 | 2026-02-15 00:25:33 | 2 | 641-555-0143 | RESD | 508 MAIN ST, PELL GROVE | 42.80725 | -92.64585 |   |
| 88168 | OUT | LD | 2026-02-15 00:34:58 | 2026-02-15 00:35:07 | 2026-02-15 00:36:05 | 1 | 641-555-0160 |   |   |   |   |   |
| 88169 | OUT | LD | 2026-02-15 00:36:43 | 2026-02-15 00:36:47 | 2026-02-15 00:37:58 | 2 | 800-555-0170 |   |   |   |   |   |
| 88170 | OUT | LD | 2026-02-15 00:40:02 | 2026-02-15 00:40:07 | 2026-02-15 00:41:30 | 2 | 800-555-0174 |   |   |   |   |   |
| 88171 | IN | ADMIN-1 | 2026-02-15 00:42:09 | 2026-02-15 00:42:17 | 2026-02-15 00:43:14 | 1 | 800-555-0166 |   | PRAIRIE LINK RURAL ELECTRIC COOP |   |   |   |
| 88173 | IN | ADMIN-2 | 2026-02-15 00:49:23 | 2026-02-15 00:49:27 | 2026-02-15 00:50:05 | 2 | 800-555-0174 |   | AIRMED UPPER VALLEY |   |   |   |
| 88174 | IN | 911-MARSH | 2026-02-15 00:58:42 | 2026-02-15 00:58:47 | 2026-02-15 01:00:45 | 1 | 641-555-0146 | WPH2 | LAT/LON ONLY | 42.79130 | -93.06087 | 18 |
| 88175 | OUT | PBX | 2026-02-15 00:58:52 | 2026-02-15 00:58:57 | 2026-02-15 00:59:43 | 2 | x2100 | INT |   |   |   |   |
| 88176 | IN | ADMIN-2 | 2026-02-15 01:02:31 | 2026-02-15 01:02:37 | 2026-02-15 01:03:26 | 2 | 800-555-0151 |   | IOWA DOT DISTRICT GARAGE |   |   |   |
| 88177 | IN | 911-LINDEN | 2026-02-15 01:06:52 | 2026-02-15 01:06:57 | 2026-02-15 01:13:42 | 2 | 641-555-0149 | WPH2 | LAT/LON ONLY | 42.90580 | -92.87510 | 25 |
| 88178 | OUT | LD | 2026-02-15 01:10:51 | 2026-02-15 01:10:57 | 2026-02-15 01:11:47 | 1 | 641-555-0195 |   |   |   |   |   |
| 88180 | IN | 911-LINDEN | 2026-02-15 01:20:42 | 2026-02-15 01:20:47 | 2026-02-15 01:22:31 | 1 | 641-555-0152 | BUSN | PINE MOTOR LODGE, 2340 HWY 118 E, HARMON | 42.91014 | -92.83755 |   |
| 88182 | IN | ADMIN-2 | 2026-02-15 01:26:04 | 2026-02-15 01:26:07 | 2026-02-15 01:26:31 | 2 | 641-555-0196 |   | HARMON POLICE DEPT |   |   |   |
| 88184 | IN | PBX | 2026-02-15 01:31:47 | 2026-02-15 01:31:52 | 2026-02-15 01:32:26 | 2 | x4410 | INT |   |   |   |   |
| 88185 | IN | 911-ONEOTA | 2026-02-15 01:33:51 | 2026-02-15 01:33:57 | 2026-02-15 01:35:52 | 1 | 641-555-0155 | RESD | 2950 190TH ST, HARMON | 42.92464 | -92.71700 |   |
| 88186 | IN | PBX | 2026-02-15 01:37:13 | 2026-02-15 01:37:17 | 2026-02-15 01:37:42 | 2 | x4410 | INT |   |   |   |   |
| 88188 | IN | 911-LINDEN | 2026-02-15 01:50:11 | 2026-02-15 01:50:17 | 2026-02-15 01:51:23 | 2 | 641-555-0158 | WPH1 | CELL SITE 4468 W SECTOR, 1820 200TH ST, HARMON | 42.91014 | -92.94032 |   |
| 88190 | IN | 911-LINDEN | 2026-02-15 01:54:21 | 2026-02-15 01:54:27 | 2026-02-15 01:55:16 | 1 | 641-555-0161 | WPH2 | LAT/LON ONLY | 42.91014 | -92.98874 | 40 |
| 88191 | IN | ADMIN-2 | 2026-02-15 01:57:02 | 2026-02-15 01:57:07 | 2026-02-15 01:57:43 | 2 | 641-555-0195 |   | CEDAR PRAIRIE DUNMORE HOSPITAL |   |   |   |
| 88192 | IN | ADMIN-1 | 2026-02-15 01:58:52 | 2026-02-15 01:58:57 | 2026-02-15 01:59:55 | 1 | 800-555-0151 |   | IOWA DOT DISTRICT GARAGE |   |   |   |
| 88193 | IN | ADMIN-2 | 2026-02-15 02:06:50 | 2026-02-15 02:06:57 | 2026-02-15 02:07:38 | 2 | 515-555-0120 |   | KVRL NEWS |   |   |   |
| 88194 | IN | ADMIN-1 | 2026-02-15 02:13:42 | 2026-02-15 02:13:47 | 2026-02-15 02:15:15 | 1 | 641-555-0195 |   | CEDAR PRAIRIE DUNMORE HOSPITAL |   |   |   |
| 88195 | IN | ADMIN-1 | 2026-02-15 02:25:48 | 2026-02-15 02:25:57 | 2026-02-15 02:26:19 | 1 | 641-555-0164 |   |   |   |   |   |
| 88197 | IN | 911-MARSH | 2026-02-15 02:32:22 | 2026-02-15 02:32:27 | 2026-02-15 02:46:37 | 2 | 641-555-0167 | RESD | 1415 330TH ST, ST OLIN | 42.72174 | -93.02036 |   |
| 88198 | IN | ADMIN-2 | 2026-02-15 02:51:00 | 2026-02-15 02:51:07 | 2026-02-15 02:52:55 | 2 | 641-555-0148 |   |   |   |   | 33 |
| 88200 | IN | PBX | 2026-02-15 02:52:12 | 2026-02-15 02:53:27 | 2026-02-15 02:54:03 | 2 | x2100 | INT |   |   |   |   |
| 88201 | IN | 911-LINDEN | 2026-02-15 02:59:51 | 2026-02-15 02:59:57 | 2026-02-15 03:01:20 | 1 | 641-555-0171 | VOIP | 1411 GRAND AVE, MARLOW | 42.30145 | -92.86522 |   |
| 88202 | IN | ADMIN-1 | 2026-02-15 03:12:13 | 2026-02-15 03:12:17 | 2026-02-15 03:13:09 | 1 | 641-555-0192 |   | ONEOTA COUNTY SHERIFF |   |   |   |
| 88203 | OUT | LD | 2026-02-15 03:23:57 | 2026-02-15 03:24:17 | 2026-02-15 03:24:48 | 2 | 641-555-0184 |   |   |   |   |   |
| 88204 | IN | 911-MARSH | 2026-02-15 03:25:42 | 2026-02-15 03:25:47 | 2026-02-15 03:27:03 | 1 | 641-555-0174 | BUSN | PRAIRIE VIEW CARE CENTER, 800 6TH AVE, PELL GROVE | 42.80580 | -92.64387 |   |
| 88206 | IN | 911-ONEOTA | 2026-02-15 03:42:41 | 2026-02-15 03:42:47 | 2026-02-15 03:43:58 | 2 | 641-555-0177 | WPH2 | LAT/LON ONLY | 42.90986 | -92.50949 | 22 |
| 88207 | OUT | LD | 2026-02-15 03:44:14 | 2026-02-15 03:44:17 | 2026-02-15 03:44:46 | 2 | 641-555-0192 |   |   |   |   |   |
| 88208 | OUT | PBX | 2026-02-15 03:48:23 | 2026-02-15 03:48:27 | 2026-02-15 03:49:14 | 2 | x2100 | INT |   |   |   |   |
| 88209 | IN | ADMIN-1 | 2026-02-15 04:07:02 | 2026-02-15 04:07:07 | 2026-02-15 04:08:05 | 1 | 800-555-0137 |   | HEARTHLINE ALARM CENTER |   |   |   |
| 88210 | IN | ADMIN-2 | 2026-02-15 04:17:09 | 2026-02-15 04:17:17 | 2026-02-15 04:18:11 | 2 | 641-555-0179 |   |   |   |   |   |
| 88211 | IN | ADMIN-1 | 2026-02-15 04:22:20 | 2026-02-15 04:22:27 | 2026-02-15 04:23:05 | 1 | 641-555-0181 |   |   |   |   |   |

… (3 more rows in the original file)

## radio\_recorder\_export.csv

[Open the file](inputs/radio_recorder_export.csv) · CSV table, 29 KB

| segment\_id | start\_time | dur\_sec | channel | radio\_id | transcript |
|---|---|---|---|---|---|
| 771205 | 2026-02-14 22:49:30 | 7 | EMS DISP | 740001 | Control to all units, CAD is down. Give me everything by voice, every status, and say your unit number. 2242. |
| 771206 | 2026-02-14 22:49:45 | 2 | EMS DISP | 742231 | Medic 1 copies. |
| 771207 | 2026-02-14 22:49:52 | 2 | EMS DISP | 742207 | Medic 4, copy. |
| 771208 | 2026-02-14 22:49:58 | 2 | EMS DISP | 742240 | 6 copies. |
| 771209 | 2026-02-14 22:50:06 | 2 | EMS DISP | 742244 | Medic 3 copies, we're in quarters. |
| 771210 | 2026-02-14 22:50:15 | 2 | EMS DISP | 742185 | Transfer 7's in quarters. |
| 771212 | 2026-02-14 22:50:23 | 2 | EMS DISP | 742176 | Medic 5, in quarters at Dunmore. |
| 771213 | 2026-02-14 22:50:33 | 3 | EMS DISP | 740001 | All copy. Medic 2, when you get a second. |
| 771215 | 2026-02-14 22:53:35 | 5 | EMS DISP | 742198 | Medic 2 is leaving the care center with one for Harmon, non-emergent. |
| 771216 | 2026-02-14 22:53:41 | 3 | EMS DISP | 740001 | Medic 2 en route to Harmon with one, 2246. |
| 771218 | 2026-02-14 22:57:25 | 9 | EMS DISP | 740001 | Medic 1, Control, respond to Elm Terrace, 410 Birch, apartment 9. Seventy-eight female, slid from bed, left wrist pain. Priority 3. |
| 771219 | 2026-02-14 22:57:39 | 2 | EMS DISP | 741101 | Medic 1 copies, 410 Birch number 9. |
| 771220 | 2026-02-14 22:57:45 | 2 | EMS DISP | 740001 | 2250. |
| 771221 | 2026-02-14 22:58:45 | 2 | EMS DISP | 742198 | Medic 2's at Harmon. |
| 771222 | 2026-02-14 22:58:50 | 2 | EMS DISP | 740001 | Medic 2 at destination, 2251. |
| 771223 | 2026-02-14 22:59:25 | 2 | EMS DISP | 742231 | Medic 1 en route. |
| 771224 | 2026-02-14 22:59:30 | 2 | EMS DISP | 740001 | Medic 1 en route, 2252. |
| 771226 | 2026-02-14 23:01:15 | 7 | EMS DISP | 740001 | Transfer 7, go to 3 West, room 314, for a discharge to Elm Terrace, apartment 22. Cot. Priority 3. |
| 771227 | 2026-02-14 23:01:27 | 2 | EMS DISP | 742185 | Transfer 7 copies. |
| 771229 | 2026-02-14 23:02:35 | 2 | EMS DISP | 742185 | 7's en route to the hospital. |
| 771230 | 2026-02-14 23:02:40 | 2 | EMS DISP | 740001 | 2255, 7. |
| 771232 | 2026-02-14 23:03:45 | 10 | EMS DISP | 740001 | Medic 4, respond priority 1, 1160 280th Street, half mile west of St. Olin. Sixty-nine female, trouble breathing, COPD, lips gray, two nebs no relief. |
| 771233 | 2026-02-14 23:04:03 | 2 | EMS DISP | 741401 | Medic 4, 1160 280th Street. |
| 771234 | 2026-02-14 23:04:09 | 2 | EMS DISP | 740001 | That's it. 2256. |
| 771235 | 2026-02-14 23:04:25 | 2 | EMS DISP | 742231 | Medic 1's on scene. |
| 771236 | 2026-02-14 23:04:30 | 2 | EMS DISP | 740001 | Medic 1 on scene, 2257. |
| 771237 | 2026-02-14 23:05:25 | 2 | EMS DISP | 742207 | Medic 4's en route. |
| 771238 | 2026-02-14 23:05:30 | 2 | EMS DISP | 740001 | Medic 4 en route, 2258. |
| 771239 | 2026-02-14 23:06:05 | 2 | EMS DISP | 742185 | 7's at the hospital, going up. |
| 771240 | 2026-02-14 23:06:10 | 2 | EMS DISP | 740001 | 2258. |
| 771241 | 2026-02-14 23:07:15 | 2 | EMS DISP | 742207 | Medic 4's on scene. |
| 771242 | 2026-02-14 23:07:21 | 2 | EMS DISP | 740001 | Medic 4 on scene, 2259. |
| 771244 | 2026-02-14 23:11:45 | 6 | EMS DISP | 741401 | Medic 4, sat was seventy-nine on two liters. We're putting her on CPAP. Be a few minutes. |
| 771245 | 2026-02-14 23:11:55 | 2 | EMS DISP | 740001 | Copy, CPAP. |
| 771247 | 2026-02-14 23:15:35 | 10 | EMS DISP | 740001 | Medic 3, respond to 3605 250th Street, Pell Grove. Eighty-three male fell on the steps, right leg rotated, possible hip. He's cold. Priority 2. |
| 771248 | 2026-02-14 23:15:52 | 2 | EMS DISP | 741301 | Medic 3 copies, 3605 250th Street. |
| 771249 | 2026-02-14 23:15:58 | 2 | EMS DISP | 740001 | 2308. |
| 771250 | 2026-02-14 23:18:25 | 2 | EMS DISP | 742244 | Medic 3 en route. |
| 771251 | 2026-02-14 23:18:30 | 2 | EMS DISP | 740001 | Medic 3 en route, 2311. |
| 771253 | 2026-02-14 23:21:25 | 2 | EMS DISP | 742198 | Medic 2's clear of Harmon, available. |
| 771254 | 2026-02-14 23:21:31 | 2 | EMS DISP | 740001 | Medic 2 available, 2314. |
| 771255 | 2026-02-14 23:21:50 | 7 | EMS DISP | 740001 | Medic 3, Control, I'm diverting you. Cardiac arrest, 2418 310th Avenue. CPR's being started. Priority 1. |
| 771256 | 2026-02-14 23:22:02 | 4 | EMS DISP | 742244 | Medic 3, 2418 310th Avenue, we're turning. Who's got my hip? |
| 771257 | 2026-02-14 23:22:09 | 2 | EMS DISP | 740001 | I'll send Medic 5. 2314. |
| 771258 | 2026-02-14 23:23:15 | 10 | EMS DISP | 740001 | Medic 5, respond to 3605 250th Street, south of, uh, east of Pell Grove. Eighty-three male, fall, possible hip. Medic 3 got pulled to an arrest. Priority 2. |
| 771259 | 2026-02-14 23:23:33 | 2 | EMS DISP | 741501 | Medic 5, 3605 250th Street. |
| 771260 | 2026-02-14 23:23:39 | 2 | EMS DISP | 740001 | 2316. |
| 771261 | 2026-02-14 23:23:45 | 3 | EMS DISP | 742185 | Transfer 7's leaving the hospital with one. |
| 771262 | 2026-02-14 23:23:51 | 2 | EMS DISP | 740001 | 2316. |
| 771263 | 2026-02-14 23:25:55 | 2 | EMS DISP | 742176 | Medic 5 en route. |
| 771264 | 2026-02-14 23:26:00 | 2 | EMS DISP | 740001 | Medic 5 en route, 2318. |
| 771266 | 2026-02-14 23:28:25 | 4 | EMS DISP | 742231 | Medic 1's clear Elm Terrace, patient refusal, available. |
| 771267 | 2026-02-14 23:28:31 | 2 | EMS DISP | 740001 | Medic 1 available, 2321. |
| 771268 | 2026-02-14 23:30:25 | 2 | EMS DISP | 742185 | 7's at Elm Terrace. |
| 771269 | 2026-02-14 23:30:31 | 2 | EMS DISP | 740001 | 2323. |
| 771270 | 2026-02-14 23:31:05 | 2 | EMS DISP | 742244 | Medic 3's arrived, 2418 310th Avenue. |
| 771271 | 2026-02-14 23:31:11 | 2 | EMS DISP | 740001 | Medic 3 arrived, 2323. |
| 771272 | 2026-02-14 23:31:23 | 7 | EMS DISP | 742244 | Control, Medic 3, there's no house here. It's a field entrance and a grain bin. Check your address. |
| 771273 | 2026-02-14 23:31:31 | 3 | EMS DISP | 740001 | Stand by, we've still got her on the phone. |

… (273 more rows in the original file)
