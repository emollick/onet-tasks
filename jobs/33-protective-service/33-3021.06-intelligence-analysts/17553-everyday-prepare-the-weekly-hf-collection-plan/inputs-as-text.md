# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Deck\_Changes\_10\_Jun.eml

[Open the file](inputs/Deck_Changes_10_Jun.eml) · email, 1 KB

```
From: Carmen Bailey <carmen.bailey@arkomamission.com>
To: Brittany Nichols <brittany.nichols@arkomamission.com>
Cc: Lori Kealoha <lori.kealoha@arkomamission.com>, Judy Rahman <judy.rahman@arkomamission.com>
Date: Wed, 10 Jun 2026 15:47:00 -0500
Subject: Changes to Deck 26-23 for week 25

Brittany,

Three changes from the customer program office since the deck went out Monday. They apply to week 25.

1. CR-26-038, exercise coordination net. Goes from Priority 3 to Priority 1, and from 6 hours to 18. They want every window on all three days, 17 to 19 June. VIOLET put out the navigation warning for the exercise area yesterday and the dates match.

2. CR-26-024, ocean patrol group. The requester is not renewing. Authority ends at 2400Z Thursday 18 June as the deck shows. The 14 hours stays on the books for the week, so report against 14.

3. CR-26-040, interior logistics data. Down from 42 hours to 35.

Everything else in the deck stands. Judy has the authority paperwork for all active CRs and has signed off on 038 at the higher priority.

Carmen

Carmen Bailey
Customer Requirements Manager, HF Collection Services
Arkoma Mission Systems, Tulsa
```

## HFC-P-07\_Weekly\_Collection\_Plan\_Rev4.docx

[Open the file](inputs/HFC-P-07_Weekly_Collection_Plan_Rev4.docx) · Word document, 38 KB

#### HFC-P-07: Weekly HF Collection Plan

Rev 4, 2 March 2026. Owner: Lori Kealoha, Program Manager, HF Collection Services. Reviewed: Judy Rahman, Oversight and Compliance; Ruth Little, Spectrum Engineering.

##### 1. What the plan is

The plan tells the Tulsa floor which receiver goes on which frequency, when, for which requirement, and who copies it. It also tells the customer program office what it will get for the week and what it will not. The program manager approves it and the customer concurs before the week opens.

A planning week runs from 0000Z Monday to 2400Z Sunday. Everything in the plan is in Zulu and is scheduled in whole hours.

##### 2. Authority

Plan only against collection requirements (CRs) that are Active in the current deck, and only on days inside the CR authority dates. Both dates are inclusive. Changes the requirements manager sends after the deck is issued replace what the deck says.

All targets are foreign stations outside the United States. Each daily schedule carries this note: "If a U.S. person or U.S. station is heard, stop copy, stop recording, log the time and frequency, and call the Oversight duty officer."

##### 3. Order of work

Fill Priority 1 first, then 2, 3 and 4. Inside a priority the lower CR number goes first. Meet the weekly hours of a CR before giving a contested receiver or operator to one further down the order.

Once a CR has its weekly hours, its other windows are extra. Schedule them if a receiver is open and nothing below still needs it. Leave the rest of the receiver time open for the watch supervisor.

##### 4. Propagation

Use the monthly prediction file. hour_z 05 covers 0500Z to 0600Z. Compare the target frequency with the figures for that site, zone and hour.

- Workable: at or above the LUF and at or below the FOT. These hours count.

- Marginal: above the FOT and at or below the MUF. May be scheduled on an open receiver and marked MARG. These hours do not count.

- Closed: below the LUF or above the MUF. Do not schedule.

Where both sites are workable, prefer the one whose FOT sits closer above the target frequency, unless its receivers are needed elsewhere. The antenna used must cover both the frequency and the bearing.

##### 5. Receivers and operators

- One receiver works one frequency at a time.

- A live task takes one operator with the right skill for the whole hour. An operator works one live task at a time, and no more than 6 hours of live copy in a shift.

- Recorded tasks need no operator.

- Keep a window on one receiver and one operator where possible. Change operators at the shift change.

- If a live window has no operator but a receiver is open and the path is workable, record it unattended and mark it BACKUP. Processing will scan it when it can. Backup hours do not count.

For each Priority 1 task, name an alternate receiver at the other site, for use if the primary fades. The alternate path must be workable and the receiver in service. It may be carrying a lower-priority task, which the watch supervisor will drop. It may not be carrying another Priority 1 task. Where there is no alternate, write NONE.

##### 6. Contents of the plan

One Excel workbook containing:

- A schedule for each day, in a form the floor can print and work from. Each line gives start, stop, receiver, antenna, frequency in kHz, emission, CR number and priority, live / record / backup, operator sign, and the alternate for Priority 1 tasks.

- A coverage table with one line per active CR: priority, hours wanted, counted hours planned, and shortfall.

- A shortfall list for the customer: each CR that will not get its hours, how many it is short, which windows are lost, why, and what we recommend.

- Outages and other limits that shape the week.

## HF\_Propagation\_2026-06.csv

[Open the file](inputs/HF_Propagation_2026-06.csv) · CSV table, 9 KB

| month | ssn | site | zone | hour\_z | luf\_mhz | fot\_mhz | muf\_mhz |
|---|---|---|---|---|---|---|---|
| 2026-06 | 88 | KDK | V-1 | 00 | 7.9 | 15.9 | 18.7 |
| 2026-06 | 88 | KDK | V-1 | 01 | 7.9 | 16.6 | 19.5 |
| 2026-06 | 88 | KDK | V-1 | 02 | 7.8 | 17.1 | 20.1 |
| 2026-06 | 88 | KDK | V-1 | 03 | 7.7 | 17.3 | 20.4 |
| 2026-06 | 88 | KDK | V-1 | 04 | 7.4 | 17.1 | 20.1 |
| 2026-06 | 88 | KDK | V-1 | 05 | 7.1 | 16.7 | 19.6 |
| 2026-06 | 88 | KDK | V-1 | 06 | 6.7 | 16.1 | 18.9 |
| 2026-06 | 88 | KDK | V-1 | 07 | 6.1 | 15.4 | 18.1 |
| 2026-06 | 88 | KDK | V-1 | 08 | 5.6 | 14.4 | 16.9 |
| 2026-06 | 88 | KDK | V-1 | 09 | 4.7 | 13.1 | 15.4 |
| 2026-06 | 88 | KDK | V-1 | 10 | 3.6 | 12.2 | 14.3 |
| 2026-06 | 88 | KDK | V-1 | 11 | 3.1 | 11.5 | 13.5 |
| 2026-06 | 88 | KDK | V-1 | 12 | 3.1 | 11.0 | 12.9 |
| 2026-06 | 88 | KDK | V-1 | 13 | 3.1 | 10.6 | 12.5 |
| 2026-06 | 88 | KDK | V-1 | 14 | 4.1 | 10.3 | 12.2 |
| 2026-06 | 88 | KDK | V-1 | 15 | 4.5 | 10.6 | 12.5 |
| 2026-06 | 88 | KDK | V-1 | 16 | 5.1 | 10.4 | 12.2 |
| 2026-06 | 88 | KDK | V-1 | 17 | 5.7 | 10.2 | 11.9 |
| 2026-06 | 88 | KDK | V-1 | 18 | 6.1 | 10.3 | 12.1 |
| 2026-06 | 88 | KDK | V-1 | 19 | 6.6 | 11.1 | 13.0 |
| 2026-06 | 88 | KDK | V-1 | 20 | 7.1 | 12.1 | 14.2 |
| 2026-06 | 88 | KDK | V-1 | 21 | 7.4 | 13.1 | 15.4 |
| 2026-06 | 88 | KDK | V-1 | 22 | 7.7 | 14.1 | 16.6 |
| 2026-06 | 88 | KDK | V-1 | 23 | 7.8 | 15.0 | 17.7 |
| 2026-06 | 88 | KDK | V-2 | 00 | 6.2 | 18.7 | 22.0 |
| 2026-06 | 88 | KDK | V-2 | 01 | 6.2 | 19.0 | 22.4 |
| 2026-06 | 88 | KDK | V-2 | 02 | 6.1 | 19.2 | 22.5 |
| 2026-06 | 88 | KDK | V-2 | 03 | 5.9 | 19.2 | 22.5 |
| 2026-06 | 88 | KDK | V-2 | 04 | 5.7 | 19.0 | 22.3 |
| 2026-06 | 88 | KDK | V-2 | 05 | 5.5 | 18.6 | 21.9 |
| 2026-06 | 88 | KDK | V-2 | 06 | 5.1 | 18.1 | 21.3 |
| 2026-06 | 88 | KDK | V-2 | 07 | 4.7 | 17.4 | 20.5 |
| 2026-06 | 88 | KDK | V-2 | 08 | 4.3 | 16.5 | 19.4 |
| 2026-06 | 88 | KDK | V-2 | 09 | 3.9 | 15.3 | 18.0 |
| 2026-06 | 88 | KDK | V-2 | 10 | 2.9 | 14.1 | 16.5 |
| 2026-06 | 88 | KDK | V-2 | 11 | 2.9 | 13.1 | 15.5 |
| 2026-06 | 88 | KDK | V-2 | 12 | 2.9 | 12.5 | 14.7 |
| 2026-06 | 88 | KDK | V-2 | 13 | 2.9 | 12.0 | 14.1 |
| 2026-06 | 88 | KDK | V-2 | 14 | 3.9 | 11.6 | 13.7 |
| 2026-06 | 88 | KDK | V-2 | 15 | 4.3 | 11.8 | 13.8 |
| 2026-06 | 88 | KDK | V-2 | 16 | 4.6 | 12.4 | 14.6 |
| 2026-06 | 88 | KDK | V-2 | 17 | 5.1 | 13.3 | 15.6 |
| 2026-06 | 88 | KDK | V-2 | 18 | 5.4 | 14.2 | 16.7 |
| 2026-06 | 88 | KDK | V-2 | 19 | 5.7 | 15.1 | 17.8 |
| 2026-06 | 88 | KDK | V-2 | 20 | 5.9 | 16.0 | 18.9 |
| 2026-06 | 88 | KDK | V-2 | 21 | 6.0 | 16.9 | 19.9 |
| 2026-06 | 88 | KDK | V-2 | 22 | 6.1 | 17.6 | 20.7 |
| 2026-06 | 88 | KDK | V-2 | 23 | 6.2 | 18.2 | 21.4 |
| 2026-06 | 88 | KDK | V-3 | 00 | 6.2 | 18.4 | 21.7 |
| 2026-06 | 88 | KDK | V-3 | 01 | 6.2 | 18.7 | 22.0 |
| 2026-06 | 88 | KDK | V-3 | 02 | 6.1 | 18.9 | 22.2 |
| 2026-06 | 88 | KDK | V-3 | 03 | 5.9 | 18.8 | 22.2 |
| 2026-06 | 88 | KDK | V-3 | 04 | 5.7 | 18.6 | 21.9 |
| 2026-06 | 88 | KDK | V-3 | 05 | 5.4 | 18.2 | 21.4 |
| 2026-06 | 88 | KDK | V-3 | 06 | 5.0 | 17.6 | 20.7 |
| 2026-06 | 88 | KDK | V-3 | 07 | 4.5 | 16.8 | 19.7 |
| 2026-06 | 88 | KDK | V-3 | 08 | 4.0 | 15.7 | 18.5 |
| 2026-06 | 88 | KDK | V-3 | 09 | 2.9 | 14.3 | 16.8 |
| 2026-06 | 88 | KDK | V-3 | 10 | 2.9 | 13.2 | 15.6 |

… (181 more rows in the original file)

## Requirements\_Deck\_26-23.xlsx

[Open the file](inputs/Requirements_Deck_26-23.xlsx) · Excel workbook, 11 KB

**Sheet: Requirements**

| HF Collection Requirements Deck |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arkoma Mission Systems, HF Collection Services. Issued 8 June 2026 by C. Bailey. Deck 26-23. Target country written VIOLET throughout. |   |   |   |   |   |   |   |   |   |   |   |   |
| CR no. | Status | Priority | Target (VIOLET) | Zone | Emission | Collect | Operator skill | Hours per week | Authority from | Authority through | Requester | Remarks |
| CR-26-003 | Closed | 3 | Coastal radar picket voice | V-2 | USB voice (J3E) | Live | VL | 7 | 2026-01-05 | 2026-04-30 | FLT-N2 | Closed at requester request 4 May. |
| CR-26-005 | Active | 4 | Naval signal school training circuit | V-1 | Morse (A1A) | Live | MC | 20 | 2026-01-05 | 2026-12-31 | FLT-N2 | Weekdays only. Hand-sent, 14-18 wpm. Serials change monthly. |
| CR-26-008 | Active | 2 | Surface ship daily position reporting | V-2 | USB voice (J3E) | Live | VL | 10 | 2026-01-12 | 2026-09-30 | FLT-N2 | Any five days of the seven will do. |
| CR-26-009 | Closed | 4 | Pilotage voice, northern harbor | V-2 | USB voice (J3E) | Live | VL | 4 | 2026-01-12 | 2026-03-31 | FLT-N2 | No reportable traffic. Closed. |
| CR-26-011 | Active | 3 | Naval auxiliaries data net | V-4 | FSK data (F1B) | Record | - | 20 | 2026-01-19 | 2026-09-30 | J2-MAR | 50 Bd / 200 Hz shift. Recordings go to Processing as is. |
| CR-26-012 | Active | 4 | Fisheries patrol cutters, voice | V-2 | USB voice (J3E) | Live | VL | 14 | 2026-02-02 | 2026-12-31 | J2-MAR | Low power. Weak at best; note signal strength in the log. |
| CR-26-014 | Active | 1 | Fleet headquarters command net | V-1 | USB voice (J3E) | Live | VL | 28 | 2026-02-02 | 2026-12-31 | J2-CUR | Every window, every day. |
| CR-26-017 | Active | 1 | Submarine broadcast, manual Morse | V-1 | Morse (A1A) | Live | MC | 28 | 2026-02-09 | 2026-12-31 | J2-CUR | Every window, every day. Copy by hand. |
| CR-26-019 | Active | 3 | Weather and ice chart facsimile | V-3 | HF fax (F3C) | Record | - | 14 | 2026-02-09 | 2026-12-31 | J2-MET | 120 rpm / IOC 576. |
| CR-26-021 | Active | 2 | Fleet data broadcast | V-1 | FSK data (F1B) | Record | - | 35 | 2026-02-16 | 2026-09-30 | J2-CUR | 75 Bd / 250 Hz shift. |
| CR-26-024 | Active | 3 | Ocean patrol group tactical voice | V-4 | USB voice (J3E) | Live | VL | 14 | 2026-03-02 | 2026-06-18 | FLT-N2 | Authority ends 18 Jun. Renewal was with requester as of 8 Jun. |
| CR-26-026 | Active | 2 | Border guard coastal stations | V-3 | USB voice (J3E) | Live | VL | 14 | 2026-03-09 | 2026-09-30 | J2-MAR |   |
| CR-26-027 | Suspended | 2 | Naval infantry brigade voice | V-1 | USB voice (J3E) | Live | VL | 14 | 2026-03-09 | 2026-09-30 | J2-CUR | Suspended 22 May, unit back in garrison. Do not task. |
| CR-26-029 | Active | 1 | Long-range aviation air-ground | V-5 | USB voice (J3E) | Live | VL | 12 | 2026-03-16 | 2026-09-30 | J2-AIR | Flying days Tue-Wed-Thu. Window crosses the 0400Z shift change. |
| CR-26-030 | Closed | 3 | Airfield weather voice (VOLMET type) | V-5 | USB voice (J3E) | Record | - | 7 | 2026-03-16 | 2026-05-31 | J2-MET | Expired, not renewed. |
| CR-26-033 | Active | 2 | Air defense reporting net | V-5 | Morse (A1A) | Live | MC | 20 | 2026-04-06 | 2026-12-31 | J2-AIR | Weekdays only. |
| CR-26-036 | Active | 3 | Northern coastal data relay | V-2 | FSK data (F1B) | Record | - | 21 | 2026-05-04 | 2026-10-31 | J2-MAR | New in May. Short-range link, low in frequency round the clock. |
| CR-26-038 | Active | 3 | Exercise coordination net | V-4 | USB voice (J3E) | Live | VL | 6 | 2026-06-17 | 2026-06-19 | J2-CUR | Exercise dates per target navigation warning. |
| CR-26-040 | Active | 4 | Interior logistics data net | V-5 | FSK data (F1B) | Record | - | 42 | 2026-05-11 | 2026-12-31 | J2-AIR | 100 Bd / 500 Hz shift. |
| CR-26-042 | Active | 4 | Replenishment ships, voice | V-4 | USB voice (J3E) | Live | VL | 8 | 2026-05-18 | 2026-09-30 | FLT-N2 |   |

**Sheet: Activity windows**

| Observed activity windows and frequencies |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All times and days Zulu. Carrier or assigned frequency in kHz. From the last 30 days of copy. |   |   |   |   |   |   |
| CR no. | Zone | Days (Z) | Start (Z) | Stop (Z) | Frequency (kHz) | Emission |
| CR-26-005 | V-1 | Mon-Fri | 0100 | 0300 | 9118 | Morse (A1A) |
| CR-26-005 | V-1 | Mon-Fri | 0500 | 0700 | 7526 | Morse (A1A) |
| CR-26-008 | V-2 | Daily | 0600 | 0800 | 8243 | USB voice (J3E) |
| CR-26-011 | V-4 | Daily | 0500 | 0900 | 8476.5 | FSK data (F1B) |
| CR-26-012 | V-2 | Daily | 2200 | 2400 | 6508 | USB voice (J3E) |
| CR-26-014 | V-1 | Daily | 0900 | 1100 | 8312 | USB voice (J3E) |
| CR-26-014 | V-1 | Daily | 2200 | 2400 | 12318 | USB voice (J3E) |
| CR-26-017 | V-1 | Daily | 0000 | 0200 | 14462 | Morse (A1A) |
| CR-26-017 | V-1 | Daily | 1200 | 1400 | 6836 | Morse (A1A) |
| CR-26-019 | V-3 | Daily | 0300 | 0400 | 13538 | HF fax (F3C) |
| CR-26-019 | V-3 | Daily | 1500 | 1600 | 7798 | HF fax (F3C) |
| CR-26-021 | V-1 | Daily | 0000 | 0400 | 13912 | FSK data (F1B) |
| CR-26-021 | V-1 | Daily | 1600 | 1800 | 6934.5 | FSK data (F1B) |
| CR-26-024 | V-4 | Daily | 1000 | 1200 | 6274 | USB voice (J3E) |
| CR-26-026 | V-3 | Daily | 1900 | 2100 | 6897 | USB voice (J3E) |
| CR-26-027 | V-1 | Daily | 0200 | 0400 | 10274 | USB voice (J3E) |
| CR-26-029 | V-5 | Tue Wed Thu | 0200 | 0600 | 11217 | USB voice (J3E) |
| CR-26-033 | V-5 | Mon-Fri | 0200 | 0400 | 10346 | Morse (A1A) |
| CR-26-033 | V-5 | Mon-Fri | 1400 | 1600 | 5322 | Morse (A1A) |
| CR-26-036 | V-2 | Daily | 0000 | 0200 | 5164.5 | FSK data (F1B) |
| CR-26-036 | V-2 | Daily | 1200 | 1300 | 5164.5 | FSK data (F1B) |
| CR-26-038 | V-4 | Wed Thu Fri | 1000 | 1300 | 6452 | USB voice (J3E) |
| CR-26-038 | V-4 | Wed Thu Fri | 2000 | 2300 | 12156 | USB voice (J3E) |
| CR-26-040 | V-5 | Daily | 0800 | 1200 | 9214.5 | FSK data (F1B) |
| CR-26-040 | V-5 | Daily | 1800 | 2000 | 10238.5 | FSK data (F1B) |
| CR-26-042 | V-4 | Mon Wed Fri Sun | 1300 | 1500 | 6391 | USB voice (J3E) |

**Sheet: Key**

| Key |   |
|---|---|
| Term | Meaning |
| Priority | 1 highest to 4 lowest, set by the customer program office |
| Hours per week | Minimum hours of counted coverage wanted in a planning week, 0000Z Monday to 2400Z Sunday |
| Live | Operator copies in real time |
| Record | Receiver records unattended; Processing works the file later |
| VL | VIOLET-language voice operator |
| MC | Morse operator |
| V-1 | Main fleet base and headquarters area |
| V-2 | Northern sea area |
| V-3 | Peninsula coast |
| V-4 | Open-ocean patrol area |
| V-5 | Interior air district |
| FLT-N2 | Fleet intelligence staff |
| J2-CUR / J2-MAR / J2-AIR / J2-MET | Joint staff intelligence desks: current, maritime, air, weather |

## Site\_Status\_Notice\_26-31.pdf

[Open the file](inputs/Site_Status_Notice_26-31.pdf) · PDF, 4 KB

```
ARKOMA MISSION SYSTEMS | HF Collection Services, Field Site Engineering
Site Status Notice 26-31
Covers Monday 15 June to Sunday 21 June 2026. Issued 10 June 2026 by Elijah Price. All times Zulu.
1. Receivers
Site
Receiver
Status
KDK, Kodiak, Alaska
K-1
In service
KDK
K-2
In service
KDK
K-3
In service
GUM, Guam
G-1
In service
GUM
G-2
In service
GUM
G-3
Down, preselector board. Part lands 17 June. Back in service 1200Z
Thursday 18 June.
Every receiver tunes 100 kHz to 30 MHz and takes one frequency at a time. All six can do voice, Morse, data and
fax, live or recorded, from the Tulsa floor.
2. Antennas
Site
Antenna
Type
Frequency range
Azimuth covered
KDK
LP-1
Log-periodic
4 to 30 MHz
255 to 315 deg
KDK
BV-1
Beverage array
2 to 10 MHz
240 to 320 deg
GUM
LP-2
Log-periodic
4 to 30 MHz
330 through 030 deg
GUM
LA-2
Active loop array
2 to 12 MHz
All round
Multicouplers feed every receiver at a site from either antenna, so any number of receivers can share one. Use the
log-periodic where both will do; it has the gain.
3. Bearing and distance from each site to the target zones
Zone
From KDK
From GUM
V-1
286 deg, 5,150 km
345 deg, 3,480 km
V-2
294 deg, 3,360 km
004 deg, 4,850 km
V-3
280 deg, 3,110 km
013 deg, 4,450 km
V-4
263 deg, 4,010 km
021 deg, 3,200 km
V-5
298 deg, 4,970 km
343 deg, 4,460 km
4. Planned outages
Work order
What is down
From
To
Work
WO-4471
KDK antenna LP-1 only. Receivers
and BV-1 stay up.
1600Z Wed 17
June
0400Z Thu 18 June
Feedline and balun
replacement, crew on
tower
WO-4476
GUM, whole site: all receivers, both
antennas
2200Z Sat 20 June
0600Z Sun 21 June
Generator load test and
switchgear inspection
Dates are firm. The Kodiak crew flies out Thursday and the Guam utility window cannot move. Nothing else is
planned for the week.
Elijah Price, Field Site Engineering Lead
```

## Watch\_Roster\_14-21\_Jun.xlsx

[Open the file](inputs/Watch_Roster_14-21_Jun.xlsx) · Excel workbook, 6 KB

**Sheet: Roster 14-21 Jun**

| Watch Roster, Tulsa Operations Floor |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Sunday 14 June to Sunday 21 June 2026. Issued by H. Pruitt, 9 June 2026. Dates and times on this sheet are Tulsa local (CDT, Z minus 5). |   |   |   |   |   |   |   |   |   |
| Op sign | Skill | Sun 14 Jun | Mon 15 Jun | Tue 16 Jun | Wed 17 Jun | Thu 18 Jun | Fri 19 Jun | Sat 20 Jun | Sun 21 Jun |
| AH | MC | M | M | M | M | M | off | off | M |
| DK | VL | M | M | M | M | M | off | off | M |
| EB | VL / MC | off | off | TR | S | S | S | S | S |
| GW | MC | S | off | off | S | TR | D | D | D |
| JT | VL | off | D | D | D | D | D | off | off |
| LM | VL / MC | M | M | off | off | D | D | D | off |
| MB | VL | S | S | S | S | S | off | off | S |
| NV | MC | off | D | D | D | D | D | off | off |
| PC | VL | off | off | S | S | S | S | S | off |
| RO | VL | LV | LV | LV | LV | LV | LV | D | D |
| SL | VL | off | off | M | M | M | M | M | M |
| TF | MC | off | S | S | S | S | S | off | off |
| D | Days, 0700 to 1500 |   |   |   |   |   |   |   |   |
| S | Swings, 1500 to 2300 |   |   |   |   |   |   |   |   |
| M | Mids, 2300 to 0700. Listed under the date the shift starts. |   |   |   |   |   |   |   |   |
| LV | Leave |   |   |   |   |   |   |   |   |
| TR | Training, not available for copy |   |   |   |   |   |   |   |   |
| VL | VIOLET-language voice |   |   |   |   |   |   |   |   |
| MC | Morse |   |   |   |   |   |   |   |   |
| VL / MC | Qualified in both; one task at a time |   |   |   |   |   |   |   |   |
| Watch supervisors are rostered separately and do not stand copy. Friday 19 June is a holiday; the floor works as shown. |   |   |   |   |   |   |   |   |   |
