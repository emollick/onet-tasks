# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RFB\_codebook\_v2.3.docx

[Open the file](inputs/RFB_codebook_v2.3.docx) · Word document, 39 KB

#### Residential Follow-Back (RFB) Codebook, version 2.3

Central Florida Residential Stability Study (CFRSS), Wave 2. Ferncreek Social Research, Orlando. In force from January 5, 2026. Replaces version 2.2. Owner: Dana Howard.

##### 1. What governs

Where two sources of instruction differ, the higher one on this list decides:

1.  Federal definitions as they stand: 24 CFR 578.3 for "homeless" and "chronically homeless," section 401(9) of the McKinney-Vento Act for disability, and section 725(2) of the same Act for MV.

2.  This codebook.

3.  The coding decision log.

4.  The coder's judgment, written down.

The federal text is not repeated here. Coders are expected to know it. Interviewers' notes are not coding instructions.

##### 2. The window

The window is the 180 nights that end with the night before the interview. WSTART is the interview date minus 180 days. Every night in the window belongs to one spell and only one. Nothing outside the window goes on the SPELLS sheet.

##### 3. Nights

- A night carries the date of its evening. The night of October 4 runs into the morning of October 5.

- Code a night to the place the person was at 3:00 a.m.

- The day somebody leaves one place is the first night at the next, unless they say otherwise.

##### 4. Dates

- Records outrank recall on dates. Recall fills in where there is no record.

- A named holiday means that date. A weekend starts on its Friday night.

- "Early" in a month is the 5th, "middle" is the 15th, "late" or "end" is the 25th, but only when nothing better is available.

- Linked participants (see face sheet) lived together for part of the period. A date one of them gives may be used for the other when both describe the same stay.

##### 5. Spells

- A new spell starts when RES changes, or when the person moves to a different address with the same RES. All back-to-back unsheltered nights are one spell, however many spots.

- The shortest spell is one night. Do not round away short stays.

- Up to 7 nights away from a home the participant holds the lease or deed to, on a visit or trip of their own choosing, is not a spell.

- Number spells 1, 2, 3 within PID, oldest first. NIGHTS counts both START and END.

##### 6. RES codes

| **RES** | **Label**                                                                                       |
|---------|-------------------------------------------------------------------------------------------------|
| 11      | Place not meant for people to sleep in (street, camp, vehicle, bus station, abandoned building) |
| 12      | Emergency shelter                                                                               |
| 13      | Hotel or motel stay that meets paragraph (1)(ii) of "homeless"                                  |
| 14      | Safe Haven                                                                                      |
| 15      | Transitional housing for homeless people                                                        |
| 21      | Jail or prison                                                                                  |
| 22      | Hospital, medical                                                                               |
| 23      | Hospital, psychiatric                                                                           |
| 24      | Detox or residential substance use treatment                                                    |
| 25      | Nursing or rehabilitation facility                                                              |
| 31      | Any other hotel or motel stay                                                                   |
| 32      | Home of a relative or partner                                                                   |
| 33      | Home of a friend or other person                                                                |
| 34      | Recovery residence or halfway house                                                             |
| 41      | Own rental, no ongoing subsidy                                                                  |
| 42      | Own rental with ongoing subsidy (voucher, rapid re-housing, permanent supportive)               |
| 43      | Own home, owned                                                                                 |
| 97      | Participant does not know                                                                       |
| 98      | Participant refused                                                                             |

Use 97 and 98 for the nights concerned and leave them. Do not fill in a likely place. A suggestion from the interviewer is not an answer.

##### 7. LIT, on each spell

1 if the place meets paragraph (1)(i) or (1)(ii) of "homeless." 0 if not. 9 if RES is 97 or 98. Time in an institution is LIT 0.

##### 8. PERSONS sheet

| **Field**          | **Rule**                                                                                                                                                                                               |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| NLIT, NINST, NMISS | Nights in the window with LIT 1, with RES 21 to 25, and with RES 97 or 98.                                                                                                                             |
| MOVES              | Spell boundaries inside the window at which the person physically changed places. A boundary where only RES changed is not a move. Skip any boundary that has missing nights on either side.           |
| DISAB              | 1 if the participant, as adult head of household, has a disability as section 401(9) defines it for an individual. 0 if not.                                                                           |
| OCC36              | Separate occasions of homelessness, of the kind that count toward chronic homelessness, in the 36 calendar months that end with the interview month. 99 if the interview and records cannot settle it. |
| MOS36              | Calendar months in the same 36 with at least one night that counts toward the 12-month total for chronic homelessness. Count only months that are known to qualify.                                    |
| CHRONIC            | 1 if chronically homeless on the interview date, 0 if not, 9 if the missing nights leave it open either way.                                                                                           |
| HUDCAT             | Paragraph of "homeless" met on the interview date, 1 to 4. Treat the interview date as the date of application. If more than one is met, enter the lowest. 0 if none.                                  |
| MV                 | Section 725(2), for households with a child aged 5 to 17 living with the participant. 1 yes, 0 no. 7 if there is no such child.                                                                        |

##### 9. Form

Dates are YYYY-MM-DD. No blanks, no text in code fields, no extra columns. Sort by PID, then SPELL. Keying is by double entry from the sheets as delivered, so whatever is on them goes into the file.

##### Changes since 2.2

3:00 a.m. rule replaces "most of the night." RES 14 added. OCC36 and MOS36 moved here from the baseline form. Nothing else.

## batch4\_coding\_shell.xlsx

[Open the file](inputs/batch4_coding_shell.xlsx) · Excel workbook, 7 KB

**Sheet: SPELLS**

| PID | SPELL | START | END | NIGHTS | RES | LIT |
|---|---|---|---|---|---|---|

**Sheet: PERSONS**

| PID | INTDATE | WSTART | NLIT | NINST | NMISS | MOVES | DISAB | OCC36 | MOS36 | CHRONIC | HUDCAT | MV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1103 | 2026-01-12 |   |   |   |   |   |   |   |   |   |   |   |
| 1106 | 2026-01-13 |   |   |   |   |   |   |   |   |   |   |   |
| 1109 | 2026-01-13 |   |   |   |   |   |   |   |   |   |   |   |
| 1112 | 2026-01-14 |   |   |   |   |   |   |   |   |   |   |   |
| 1115 | 2026-01-14 |   |   |   |   |   |   |   |   |   |   |   |
| 1118 | 2026-01-15 |   |   |   |   |   |   |   |   |   |   |   |
| 1121 | 2026-01-15 |   |   |   |   |   |   |   |   |   |   |   |
| 1122 | 2026-01-22 |   |   |   |   |   |   |   |   |   |   |   |
| 1124 | 2026-01-16 |   |   |   |   |   |   |   |   |   |   |   |
| 1125 | 2026-01-16 |   |   |   |   |   |   |   |   |   |   |   |
| 1127 | 2026-01-20 |   |   |   |   |   |   |   |   |   |   |   |
| 1129 | 2026-01-20 |   |   |   |   |   |   |   |   |   |   |   |
| 1130 | 2026-01-20 |   |   |   |   |   |   |   |   |   |   |   |
| 1133 | 2026-01-21 |   |   |   |   |   |   |   |   |   |   |   |
| 1134 | 2026-01-21 |   |   |   |   |   |   |   |   |   |   |   |
| 1135 | 2026-01-22 |   |   |   |   |   |   |   |   |   |   |   |
| 1136 | 2026-01-23 |   |   |   |   |   |   |   |   |   |   |   |
| 1138 | 2026-01-23 |   |   |   |   |   |   |   |   |   |   |   |
| 1140 | 2026-01-26 |   |   |   |   |   |   |   |   |   |   |   |
| 1141 | 2026-01-26 |   |   |   |   |   |   |   |   |   |   |   |
| 1144 | 2026-01-27 |   |   |   |   |   |   |   |   |   |   |   |
| 1146 | 2026-01-28 |   |   |   |   |   |   |   |   |   |   |   |
| 1147 | 2026-01-29 |   |   |   |   |   |   |   |   |   |   |   |
| 1150 | 2026-02-03 |   |   |   |   |   |   |   |   |   |   |   |
| 1151 | 2026-01-30 |   |   |   |   |   |   |   |   |   |   |   |
| 1152 | 2026-01-30 |   |   |   |   |   |   |   |   |   |   |   |

## coding\_decision\_log\_wave1.xlsx

[Open the file](inputs/coding_decision_log_wave1.xlsx) · Excel workbook, 6 KB

**Sheet: Wave 1 rulings**

| Wave 1 coding decision log (138 cases). "W1 cases" is the number of cases the ruling was applied to. |   |   |   |   |   |
|---|---|---|---|---|---|
| Ruling | Date | Question | Ruling text | W1 cases | By |
| W1-01 | 2024-03-11 | Sat up in an ER waiting room, never admitted | RES 11. Not a patient, so not 22. | 3 | D. Lucas |
| W1-02 | 2024-03-11 | Rode LYNX all night, or stayed in a 24-hour laundromat or restaurant | RES 11. | 9 | D. Lucas |
| W1-03 | 2024-03-14 | Storage unit, or garage with no bathroom | RES 11. | 4 | D. Lucas |
| W1-04 | 2024-03-19 | Harbor Gate residents | RES 15, LIT 0. They have a bed, a key and a case manager, so not literally homeless. | 11 | D. Lucas |
| W1-05 | 2024-03-19 | Shelter or program holds the bed while the person is in hospital or jail | Code where the person was, not where the bed was. | 6 | D. Lucas |
| W1-06 | 2024-03-26 | Participant moves between camps | One RES 11 spell. | 14 | D. Lucas |
| W1-07 | 2024-04-02 | In a hospital, jail or treatment place for 7 nights or more, then back outside | Stay ends the occasion. Start a new occasion on release for OCC36, and do not count the stay in MOS36. | 7 | D. Lucas |
| W1-08 | 2024-04-02 | Uses a day center | Not a residence. Find out where they slept. | 12 | D. Lucas |
| W1-09 | 2024-04-09 | Lives at partner's home, partner holds lease | RES 32. | 8 | D. Lucas |
| W1-10 | 2024-04-16 | Roommate situation, participant's name is on the lease | RES 41. | 5 | D. Lucas |
| W1-11 | 2024-04-23 | LIT on a missing night | LIT 9. | 4 | D. Lucas |
| W1-12 | 2024-05-07 | Participant and interviewer disagree about what to call a stay | Neither decides. Code what the place was. | 10 | D. Lucas |

## hmis\_bednights\_batch4.csv

[Open the file](inputs/hmis_bednights_batch4.csv) · CSV table, 5 KB

| ServiceID | EnrollmentID | StudyPID | ProjectID | RecordType | DateProvided |
|---|---|---|---|---|---|
| 881040 | 40211 | 1103 | P-011 | 200 | 2025-06-30 |
| 881053 | 40211 | 1103 | P-011 | 200 | 2025-07-01 |
| 881066 | 40211 | 1103 | P-011 | 200 | 2025-07-02 |
| 881079 | 40211 | 1103 | P-011 | 200 | 2025-07-03 |
| 881092 | 40211 | 1103 | P-011 | 200 | 2025-07-04 |
| 881105 | 40211 | 1103 | P-011 | 200 | 2025-07-05 |
| 881118 | 40211 | 1103 | P-011 | 200 | 2025-07-06 |
| 881131 | 40211 | 1103 | P-011 | 200 | 2025-07-07 |
| 881144 | 40211 | 1103 | P-011 | 200 | 2025-07-08 |
| 881157 | 40211 | 1103 | P-011 | 200 | 2025-07-09 |
| 881170 | 40211 | 1103 | P-011 | 200 | 2025-07-10 |
| 881183 | 40211 | 1103 | P-011 | 200 | 2025-07-11 |
| 881196 | 40211 | 1103 | P-011 | 200 | 2025-07-12 |
| 881209 | 40211 | 1103 | P-011 | 200 | 2025-07-13 |
| 881222 | 40211 | 1103 | P-011 | 200 | 2025-07-14 |
| 881235 | 40211 | 1103 | P-011 | 200 | 2025-07-15 |
| 881248 | 40211 | 1103 | P-011 | 200 | 2025-07-16 |
| 881261 | 40211 | 1103 | P-011 | 200 | 2025-07-17 |
| 881274 | 40211 | 1103 | P-011 | 200 | 2025-07-18 |
| 881287 | 40211 | 1103 | P-011 | 200 | 2025-07-19 |
| 881300 | 40211 | 1103 | P-011 | 200 | 2025-07-20 |
| 881313 | 40211 | 1103 | P-011 | 200 | 2025-07-21 |
| 881326 | 40211 | 1103 | P-011 | 200 | 2025-07-22 |
| 881339 | 40211 | 1103 | P-011 | 200 | 2025-07-23 |
| 881352 | 40211 | 1103 | P-011 | 200 | 2025-07-24 |
| 881365 | 40211 | 1103 | P-011 | 200 | 2025-07-25 |
| 881378 | 40211 | 1103 | P-011 | 200 | 2025-07-26 |
| 881391 | 40211 | 1103 | P-011 | 200 | 2025-07-27 |
| 881404 | 40211 | 1103 | P-011 | 200 | 2025-07-28 |
| 881417 | 40211 | 1103 | P-011 | 200 | 2025-07-29 |
| 881430 | 40211 | 1103 | P-011 | 200 | 2025-07-30 |
| 881443 | 40211 | 1103 | P-011 | 200 | 2025-07-31 |
| 881456 | 40211 | 1103 | P-011 | 200 | 2025-08-01 |
| 881469 | 40211 | 1103 | P-011 | 200 | 2025-08-02 |
| 881482 | 40211 | 1103 | P-011 | 200 | 2025-08-03 |
| 881495 | 40211 | 1103 | P-011 | 200 | 2025-08-04 |
| 881508 | 40211 | 1103 | P-011 | 200 | 2025-08-05 |
| 881521 | 40211 | 1103 | P-011 | 200 | 2025-08-06 |
| 881534 | 40211 | 1103 | P-011 | 200 | 2025-08-07 |
| 881547 | 40211 | 1103 | P-011 | 200 | 2025-08-08 |
| 881560 | 40211 | 1103 | P-011 | 200 | 2025-08-09 |
| 881573 | 40211 | 1103 | P-011 | 200 | 2025-08-10 |
| 881586 | 40211 | 1103 | P-011 | 200 | 2025-08-11 |
| 881599 | 40211 | 1103 | P-011 | 200 | 2025-08-12 |
| 881612 | 40211 | 1103 | P-011 | 200 | 2025-08-13 |
| 881625 | 40211 | 1103 | P-011 | 200 | 2025-08-14 |
| 881638 | 40211 | 1103 | P-011 | 200 | 2025-08-15 |
| 881651 | 40211 | 1103 | P-011 | 200 | 2025-08-16 |
| 881664 | 40211 | 1103 | P-011 | 200 | 2025-08-17 |
| 881677 | 40211 | 1103 | P-011 | 200 | 2025-08-18 |
| 881690 | 40211 | 1103 | P-011 | 200 | 2025-08-23 |
| 881703 | 40211 | 1103 | P-011 | 200 | 2025-08-24 |
| 881716 | 40211 | 1103 | P-011 | 200 | 2025-08-25 |
| 881729 | 40211 | 1103 | P-011 | 200 | 2025-08-26 |
| 881742 | 40211 | 1103 | P-011 | 200 | 2025-08-27 |
| 881755 | 40211 | 1103 | P-011 | 200 | 2025-08-28 |
| 881768 | 40211 | 1103 | P-011 | 200 | 2025-08-29 |
| 881781 | 40211 | 1103 | P-011 | 200 | 2025-08-30 |
| 881794 | 40211 | 1103 | P-011 | 200 | 2025-08-31 |

… (79 more rows in the original file)

## hmis\_enrollments\_batch4.csv

[Open the file](inputs/hmis_enrollments_batch4.csv) · CSV table, 2 KB

| EnrollmentID | StudyPID | YearOfBirth | ProjectID | ProjectName | ProjectType | EntryDate | ExitDate | MoveInDate | Destination | DateUpdated |
|---|---|---|---|---|---|---|---|---|---|---|
| 40211 | 1103 | 1971 | P-011 | Gore Street Mission | 1 | 2025-06-30 | 2025-12-10 |   | 30 | 2025-12-10 |
| 43127 | 1103 | 1971 | P-051 | Compass Day Center | 11 | 2025-09-15 |   |   |   | 2026-02-05 |
| 41040 | 1106 | 1984 | P-042 | Orange Blossom Street Outreach | 4 | 2025-09-03 |   |   |   | 2026-02-05 |
| 43956 | 1109 | 1986 | P-042 | Orange Blossom Street Outreach | 4 | 2025-07-02 |   |   |   | 2026-02-05 |
| 41869 | 1112 | 1990 | P-017 | Second Mile Motel Placement | 0 | 2025-08-26 | 2025-09-09 |   | 99 | 2025-09-09 |
| 44785 | 1115 | 1977 | P-031 | Harbor Gate | 2 | 2025-06-02 | 2025-11-01 |   | 435 | 2025-11-01 |
| 42698 | 1115 | 1977 | P-058 | Central Pathways Rapid Re-Housing | 13 | 2025-10-06 |   | 2025-11-01 |   | 2026-02-05 |
| 40611 | 1118 | 1998 | P-014 | Magnolia House Family Shelter | 0 | 2025-08-04 | 2025-11-01 |   | 116 | 2025-11-01 |
| 43527 | 1118 | 1998 | P-058 | Central Pathways Rapid Re-Housing | 13 | 2025-09-15 |   |   |   | 2026-02-05 |
| 41440 | 1121 | 1979 | P-022 | Orange County Veterans Hotel Placement | 0 | 2025-11-11 | 2025-12-10 |   | 116 | 2025-12-10 |
| 44356 | 1122 | 1983 | P-014 | Magnolia House Family Shelter | 0 | 2025-11-29 |   |   |   | 2026-02-05 |
| 42269 | 1124 | 1966 | P-045 | The Landing at Parramore | 8 | 2025-12-15 |   |   |   | 2026-02-05 |
| 45185 | 1125 | 1981 | P-011 | Gore Street Mission | 1 | 2025-11-10 |   |   |   | 2026-02-05 |
| 43098 | 1127 | 1968 | P-051 | Compass Day Center | 11 | 2025-06-11 |   |   |   | 2026-02-05 |
| 41011 | 1129 | 1975 | P-031 | Harbor Gate | 2 | 2023-08-14 | 2024-03-01 |   | 116 | 2024-03-01 |
| 43927 | 1135 | 1990 | P-011 | Gore Street Mission | 1 | 2026-01-02 |   |   |   | 2026-02-05 |
| 41840 | 1138 | 1972 | P-042 | Orange Blossom Street Outreach | 4 | 2025-11-12 |   |   |   | 2026-02-05 |
| 44756 | 1141 | 1987 | P-014 | Magnolia House Family Shelter | 0 | 2025-02-10 | 2025-08-29 |   | 116 | 2025-08-29 |
| 42669 | 1141 | 1987 | P-017 | Second Mile Motel Placement | 0 | 2025-09-07 | 2025-11-06 |   | 99 | 2025-11-06 |
| 40582 | 1141 | 1987 | P-014 | Magnolia House Family Shelter | 0 | 2025-12-01 |   |   |   | 2026-02-05 |
| 43498 | 1144 | 1961 | P-036 | Keystone Commons | 3 | 2023-04-03 |   | 2023-05-02 |   | 2026-02-05 |
| 41411 | 1146 | 1999 | P-042 | Orange Blossom Street Outreach | 4 | 2025-11-03 |   |   |   | 2026-02-05 |
| 44327 | 1146 | 1999 | P-045 | The Landing at Parramore | 8 | 2025-11-28 |   |   |   | 2026-02-05 |
| 42240 | 1147 | 1962 | P-011 | Gore Street Mission | 1 | 2025-09-08 | 2025-12-19 |   | 30 | 2025-12-19 |
| 45156 | 1150 | 1958 | P-011 | Gore Street Mission | 1 | 2025-09-02 | 2025-12-04 |   | 30 | 2025-12-04 |
| 43069 | 1152 | 1973 | P-011 | Gore Street Mission | 1 | 2025-12-08 |   |   |   | 2026-02-05 |

## institutional\_records\_log.xlsx

[Open the file](inputs/institutional_records_log.xlsx) · Excel workbook, 6 KB

**Sheet: Batch 4**

| Institutional records log. CFRSS Wave 2, batch 4. One request for each stay that touches the 180-night window. All answered as of 2/4/2026. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Log no. | PID | Facility | Type of facility | In | Out | Out to | How verified |
| IR-401 | 1103 | St. Brendan's Medical Center | Acute care hospital | 2025-11-20 22:15 | 2025-11-26 11:00 | Self | Letter 1/28 |
| IR-402 | 1106 | Orange County Jail, 33rd Street | Jail | 2025-05-06 14:20 | 2025-08-08 10:05 | Released | Booking search 1/27 |
| IR-403 | 1109 | Orange County Jail, 33rd Street | Jail | 2025-08-30 23:35 | 2025-11-09 01:40 | Released | Booking search 1/27 |
| IR-404 | 1122 | St. Brendan's Medical Center | Acute care hospital | 2025-12-17 19:20 | 2025-12-19 14:00 | Shelter | Letter 1/30 |
| IR-405 | 1124 | Lakeside Detox and Stabilization | Detox and residential treatment | 2025-10-27 15:00 | 2025-11-06 10:00 | Self | Fax 1/29 |
| IR-406 | 1127 | Orange County Jail, 33rd Street | Jail | 2025-11-08 04:15 | 2025-11-09 16:30 | Released | Booking search 1/27 |
| IR-407 | 1135 | Lakeside Detox and Stabilization | Detox and residential treatment | 2025-08-18 16:40 | 2025-10-02 09:30 | Recovery residence | Fax 1/29 |
| IR-408 | 1138 | St. Brendan's Medical Center | Emergency department only | 2025-10-02 14:00 | 2025-10-02 19:45 | Self | Letter 1/30 |
| IR-409 | 1144 | St. Brendan's Medical Center | Acute care hospital | 2025-09-08 10:40 | 2025-09-11 13:30 | Facility | Letter 1/30 |
| IR-410 | 1144 | Winter Oaks Nursing and Rehabilitation | Skilled nursing facility | 2025-09-11 15:10 | 2025-12-18 12:00 | Home | Phone, then fax 2/2 |
| IR-411 | 1146 | Cypress Point Behavioral Hospital | Psychiatric hospital | 2025-09-22 02:10 | 2025-09-25 13:00 | Self | Letter 2/3 |
| IR-412 | 1150 | St. Brendan's Medical Center | Acute care hospital | 2025-11-12 17:50 | 2026-02-03 11:00 | Self | Letter 2/4 |
| IR-413 | 1151 | St. Brendan's Medical Center | Acute care hospital | 2025-10-04 09:10 | 2025-10-13 14:00 | Self | Letter 2/4 |

## interviews\_batch4\_Austin.docx

[Open the file](inputs/interviews_batch4_Austin.docx) · Word document, 42 KB

#### Residential follow-back interview, PID 1103

| PID           | 1103        | Interview date      | Monday, January 12, 2026             |
|---------------|-------------|---------------------|--------------------------------------|
| Interviewer   | Lori Austin | Place               | Bench outside the Compass Day Center |
| Year of birth | 1971        | Linked PID          | none                                 |
| Household     | Lives alone | HMIS release signed | Yes                                  |

##### R1. Where the participant slept, nights in the 180-night window

He came into the Gore Street Mission at the end of June and talks about the summer as one long stretch there: "same bunk by the fan, every night, until about Labor Day." He was written up in August for missing curfew and lost his bed for a few nights. He sat up at Lake Eola until they let him back in. He left the Mission for good after somebody took his medication, and went to the camp under the 408 near Crystal Lake.

He was at the camp all fall. On a Thursday night in November he could not get his breath, and somebody called an ambulance. St. Brendan's kept him "most of a week." The day they let him go he went back to the same camp, and he slept there last night.

##### R2. Before the window, back 36 months

Six years in a rented apartment off Curry Ford Road. "They put me out on January 10 of last year." He slept outside every night from then until the Mission had a bed for him on June 30, mostly behind a church on Michigan Street. No couches, no motels. "I don't have that kind of people."

##### R3. Right now and the next two weeks

Staying at the camp. Nothing lined up.

##### R4. Health

Schizophrenia, diagnosed at 24. COPD. On SSDI since 2009. Says he manages inside and goes downhill outside.

##### Interviewer note

*Good historian on places, less so on dates. Happy to be called back, phone is off more than on.*

#### Residential follow-back interview, PID 1106

| PID           | 1106        | Interview date      | Tuesday, January 13, 2026                  |
|---------------|-------------|---------------------|--------------------------------------------|
| Interviewer   | Lori Austin | Place               | Methadone clinic waiting area, W. Colonial |
| Year of birth | 1984        | Linked PID          | none                                       |
| Household     | Lives alone | HMIS release signed | Yes                                        |

##### R1. Where the participant slept, nights in the 180-night window

He got out of 33rd Street on August 8, a Friday, after what he reckons was "eighty-some days" on a probation violation. He was inside at the start of our window. From the jail he walked back to the woods behind the storage units on Old Winter Garden Road, and that is where he has been since, with one exception. A friend from the clinic let him sleep on the floor for the cold snap, the nights of December 29, 30 and 31. He went back out on New Year's Day.

The outreach van knows him there and comes by on Wednesdays.

##### R2. Before the window, back 36 months

From 2019 he rented a room in a house in Orlovista. The house was sold and he lost the room in the middle of August 2024. He went to the woods then and was there every night until the arrest. No other indoor stay that he can think of.

##### R3. Right now and the next two weeks

Staying put. No family he would ask.

##### R4. Health

Opioid use disorder, eleven years, on methadone since 2022. Two overdoses. Has not held a job longer than a month since 2021, and his counselor has written to Social Security that this will not change soon.

##### Interviewer note

*Out about 17 months now. Outreach worker told him he is going on the supportive housing list as chronic.*

#### Residential follow-back interview, PID 1112

| PID           | 1112                                                                  | Interview date      | Wednesday, January 14, 2026 |
|---------------|-----------------------------------------------------------------------|---------------------|-----------------------------|
| Interviewer   | Lori Austin                                                           | Place               | Aunt's kitchen, Pine Hills  |
| Year of birth | 1990                                                                  | Linked PID          | none                        |
| Household     | Two children with her, ages 9 and 6, both at Rolling Hills Elementary | HMIS release signed | Yes                         |

##### R1. Where the participant slept, nights in the 180-night window

She had her own lease on an apartment off Semoran until Tuesday, August 26, when the deputies came with the writ. They went straight to the Palm Vista Inn that night. "Room 114, the whole time, me and the kids and a microwave." They were there until the Monday before Thanksgiving.

The church helped at the beginning. After that she paid by the week, \$329, out of her housekeeping checks from the convention hotel. When her hours were cut in November she could not keep it up, and on that Monday the three of them moved into her aunt's back bedroom. They have been there since.

##### R2. Before the window, back 36 months

On the Semoran lease from March 2021 until the eviction. Before that, also renting. Never without a place before last summer.

##### R3. Right now and the next two weeks

Her aunt has said they can stay through the school year, and means it. She has \$400 saved toward a deposit. She would not be here if she could have kept the apartment.

##### R4. Health

Low iron, takes a tablet for it. Nothing else.

##### Interviewer note

*Children present for part of the interview. She is not sure how long the church paid. She thought "a month, maybe less."*

#### Residential follow-back interview, PID 1121

| PID           | 1121                                                        | Interview date      | Thursday, January 15, 2026  |
|---------------|-------------------------------------------------------------|---------------------|-----------------------------|
| Interviewer   | Lori Austin                                                 | Place               | His truck, Turkey Lake Road |
| Year of birth | 1979                                                        | Linked PID          | 1122                        |
| Household     | Lives alone at present. Was with his partner until November | HMIS release signed | Yes                         |

##### R1. Where the participant slept, nights in the 180-night window

He keeps everything in his phone calendar and read it to me. At the start of the window he and his partner were at Sunfare Suites, paying the weekly rate out of his wages. On Friday, September 5 they were short and slept in the truck, and they were in the truck every night after that until Columbus Day, when a man from his job gave them a spare room.

On Veterans Day the county veterans office checked him into the Golden Key Motor Lodge and paid the motel directly. The room was for him only, so he and his partner split up that day. The county's month ran out. He checked out on December 10 and has been in the truck since.

##### R2. Before the window, back 36 months

He and his partner rented a house in Conway until June 30, 2025, and moved into Sunfare Suites on July 1. Housed the whole time before that.

##### R3. Right now and the next two weeks

In the truck. He has a VA housing appointment in March.

##### R4. Health

Rated 70 percent by the VA for PTSD. Was let go in November after an episode at work. His VA doctor does not expect him back at full-time work.

##### Interviewer note

*Most exact dates of anyone I have interviewed. His former partner is booked with Carol on the 22nd.*

#### Residential follow-back interview, PID 1127

| PID           | 1127        | Interview date      | Tuesday, January 20, 2026     |
|---------------|-------------|---------------------|-------------------------------|
| Interviewer   | Lori Austin | Place               | Compass Day Center, side room |
| Year of birth | 1968        | Linked PID          | none                          |
| Household     | Lives alone | HMIS release signed | Yes                           |

##### R1. Where the participant slept, nights in the 180-night window

At the start of the window he was in the woods off Apopka-Vineland Road. His niece took him in on Monday, September 15. Her landlord found out, and he was out again on Sunday the 21st and back in the same woods that night.

In November he was arrested for trespassing at a closed car wash. He calls it "Friday night, the 7th," though he says it was about half past three in the morning when they picked him up. They let him out on the Sunday and he went back to the woods. He signs in at Compass every morning for a shower and lunch. They close at five.

##### R2. Before the window, back 36 months

Three years ago he was renting a lot and trailer in Bithlo. He lost it on March 4, 2024 and was outside until July 20, 2024, when he rented a room in Union Park. He lost the room on December 2, 2024 and lived in his van. The van was towed on March 31, 2025, and a cousin in Kissimmee took him in that same day. He left the cousin's for the woods on June 9, 2025.

##### R3. Right now and the next two weeks

The woods. He has asked Compass about a housing list.

##### R4. Health

COPD, on portable oxygen when he can charge it. Head injury in 2016, trouble with memory since, on SSI.

##### Interviewer note

*By his own count this is the fourth time he has been out in three years: March 2024, December 2024, June, and again in September after his niece's.*

#### Residential follow-back interview, PID 1133

| PID           | 1133                                                                        | Interview date      | Wednesday, January 21, 2026 |
|---------------|-----------------------------------------------------------------------------|---------------------|-----------------------------|
| Interviewer   | Lori Austin                                                                 | Place               | Her workplace break room    |
| Year of birth | 1995                                                                        | Linked PID          | none                        |
| Household     | Two children with her, ages 7 and 4. The older is at Azalea Park Elementary | HMIS release signed | Yes                         |

##### R1. Where the participant slept, nights in the 180-night window

She and her husband were on the lease together at their apartment in Azalea Park for nearly all of the window. On Saturday, December 13 he choked her in front of the children. She drove off with them that night and they slept in the car outside a Publix. The next day a coworker took them in, and they have been in the coworker's living room since.

##### R2. Before the window, back 36 months

Same apartment with her husband since 2020.

##### R3. Right now and the next two weeks

The coworker has not set an end date and has told her not to worry about one. She has no family in Florida and nobody else to ask. He has the bank card. She had \$60 on the day we met. She will not go back to the apartment: he has texted that he will kill her if she does, and the hearing on her injunction is January 28.

##### R4. Health

No conditions. Not sleeping well since December.

##### Interviewer note

*Not homeless at present, staying with a friend. She asked that nobody phone her after 5.*

#### Residential follow-back interview, PID 1138

| PID           | 1138        | Interview date      | Friday, January 23, 2026 |
|---------------|-------------|---------------------|--------------------------|
| Interviewer   | Lori Austin | Place               | Her car, Goldenrod Road  |
| Year of birth | 1972        | Linked PID          | none                     |
| Household     | Lives alone | HMIS release signed | Yes                      |

##### R1. Where the participant slept, nights in the 180-night window

At the start of the window she was sleeping in her car, mostly in the Walmart lot on Goldenrod. Starting Monday, September 8 her sister let her sleep at her apartment during the week. The sister's boyfriend was home on weekends and did not want her there, so every Friday and Saturday night she slept in the car, and every Sunday night she was back on the couch. "Regular as clockwork." She is sure no week was different.

It ended when the boyfriend lost his job. She left for the car on Friday, October 24 as usual, and on the Sunday her sister called and told her not to come. She has been in the car every night since. She had one trip to the emergency room in early October for her foot and was sent home the same evening.

##### R2. Before the window, back 36 months

She rented a mobile home in Chickasaw until December 2, 2024. From that day until September she slept in the car every night.

##### R3. Right now and the next two weeks

In the car. Registration runs out in April.

##### R4. Health

Diabetes with nerve damage, two toes amputated in 2023. Walks with a stick. On SSI.

##### Interviewer note

*Doubled up with her sister for about seven weeks in the fall.*

#### Residential follow-back interview, PID 1144

| PID           | 1144        | Interview date      | Tuesday, January 27, 2026       |
|---------------|-------------|---------------------|---------------------------------|
| Interviewer   | Lori Austin | Place               | Her apartment, Keystone Commons |
| Year of birth | 1961        | Linked PID          | none                            |
| Household     | Lives alone | HMIS release signed | Yes                             |

##### R1. Where the participant slept, nights in the 180-night window

She has her own apartment at Keystone Commons and pays \$212 of the rent. On September 8 she fell in the shower. She went to St. Brendan's and from there to a rehab place, Winter Oaks, for "about three months." She came home a week before Christmas.

She went up to her daughter's in Ocala on December 23 for the holiday and was back in her own bed on the night of the 28th. The apartment was hers throughout, and the program kept paying its part.

##### R2. Before the window, back 36 months

On the street from some time in 2021 until she got her keys on May 2, 2023, every night, mostly on Orange Blossom Trail. "I signed up in April and I carried those papers around for a month."

##### R3. Right now and the next two weeks

Staying. Her lease renews in May.

##### R4. Health

Hip replacement after the fall. Rheumatoid arthritis and major depression, on SSDI since 2017.

##### Interviewer note

*Walker in the apartment. Very proud of the place.*

#### Residential follow-back interview, PID 1151

| PID           | 1151        | Interview date      | Friday, January 30, 2026                      |
|---------------|-------------|---------------------|-----------------------------------------------|
| Interviewer   | Lori Austin | Place               | His truck, outside a tire shop on W. Colonial |
| Year of birth | 1989        | Linked PID          | none                                          |
| Household     | Lives alone | HMIS release signed | Yes                                           |

##### R1. Where the participant slept, nights in the 180-night window

At the start of the window he was roofing, and the contractor had the crew in rooms at Sunfare Suites on the company's account. On Saturday, October 4 he came off a ladder and broke his leg in two places. St. Brendan's operated and kept him until the 13th. By then the contractor had given his room to somebody else.

The hospital social worker got him ten nights at the Golden Key from the St. Brendan's Foundation, "their charity money for people with no income." He went there straight from the ward. When the ten nights were up he kept the room for one more week with the last of his own cash. On October 30 he had to leave, and he has slept in his truck every night since.

##### R2. Before the window, back 36 months

He rented a room near the airport for three years, until he joined the crew on May 12, 2025 and moved into Sunfare with them. Never without a place before last fall.

##### R3. Right now and the next two weeks

In the truck. The contractor has told him to call in April.

##### R4. Health

The leg. He is out of the cast, walking with a boot. The surgeon expects him to be back on roofs by April with no lasting trouble. Nothing else.

##### Interviewer note

*Calls it "the motel" for all 17 nights. Had the Foundation's letter in the glove box: October 13, ten nights.*

## interviews\_batch4\_Flores.pdf

[Open the file](inputs/interviews_batch4_Flores.pdf) · PDF, 15 KB

```
--- page 1 of 8 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
1
RFB interview record   PID 1122
PID
1122
Interview date
Thursday, January 22, 2026
Interviewer
Carol Flores
Place
Magnolia House
Year of birth
1983
Linked PID
1121
Household
Lives alone
HMIS release
signed
Yes
R1. Where the participant slept, nights in the 180-night window
- start of window: Sunfare Suites w/ partner (PID 1121). He paid weekly.
- money ran out, slept in his truck. Can't give date. "Fall. Still hot."
- then spare room at a man's from his job, both of them. No date. "He writes it all down,
ask him."
- county put HIM in a motel, not her. Same day she went to her sister's, Altamonte.
- sister's until Sat after Thanksgiving. Magnolia House that night.
- gallbladder out in December, St. Brendan's, "a couple of nights." Magnolia held her
bed.
- Magnolia since. There now.
R2. Before the window, back 36 months
- rented house in Conway w/ partner to 6/30/25. Sunfare from 7/1/25. Housed before that,
all 3 yrs.
R3. Right now and the next two weeks
- Magnolia says 90 days. Nothing after.
R4. Health
- gallbladder, healed. Cleared to work 1/12. Nothing long-term.
Note (CF)
Doesn't want 1121 told where she is.

--- page 2 of 8 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
2
RFB interview record   PID 1125
PID
1125
Interview date
Friday, January 16, 2026
Interviewer
Carol Flores
Place
Bus shelter, Rosalind Ave
Year of birth
1981
Linked PID
none
Household
Lives alone
HMIS release
signed
Yes
R1. Where the participant slept, nights in the 180-night window
- camp by the rail yard from before window start thru September, every night.
- Oct 1 up to Oct 13: won't say. "That's mine." Asked again at end, same answer. REF.
- 10/13 back at camp. Camp since.
- Mission "when it's cold or wet. Few nights here and there." No dates.
- slept at camp last night.
R2. Before the window, back 36 months
- apt w/ brother, both on lease, 6 yrs. Out 12/9/2024. Camp every night from then to this
window.
R3. Right now and the next two weeks
- camp.
R4. Health
- epilepsy since childhood, 3-4 seizures/month. SSDI. Depression.
Note (CF)
Prob. at brother's those nights. CF guess, she didn't say it.

--- page 3 of 8 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
3
RFB interview record   PID 1129
PID
1129
Interview date
Tuesday, January 20, 2026
Interviewer
Carol Flores
Place
Laundromat, S. Orange
Blossom Trail
Year of birth
1975
Linked PID
none
Household
Lives alone
HMIS release
signed
Yes
R1. Where the participant slept, nights in the 180-night window
- friend's place in Oak Ridge at window start. Left 8/1.
- since 8/1 outside, behind the laundromat or the tire shop.
- check comes on the 3rd. Oct, Nov, Dec, Jan: gets a room at Golden Key on the 3rd, three
nights, "then it's gone." Pays cash. Didn't do it Aug or Sept, owed people.
- outside last night.
R2. Before the window, back 36 months
- 36 mo. back (Feb 2023): renting, Pine Castle. Out 4/8/2023.
- 4/8/23 outside. 8/14/23 into Harbor Gate. Left there 3/1/24, outside again same day.
- outside to 6/15/24, then sister in Sanford.
- sister's to 3/1/25. Outside from that night.
- 4/10/25 friend in Oak Ridge took her in, there to 8/1/25.
R3. Right now and the next two weeks
- outside. Check on the 3rd.
R4. Health
- bipolar I, dx 2001. SSDI. Hospitalized 5x lifetime, none in window.
Note (CF)
Says she was "homeless straight through" 4/2023 to 6/2024, program included. Clear on
all dates, has them in a notebook.

--- page 4 of 8 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
4
RFB interview record   PID 1134
PID
1134
Interview date
Wednesday, January 21, 2026
Interviewer
Carol Flores
Place
By phone, number on file
Year of birth
1988
Linked PID
none
Household
Lives alone. No children
HMIS release
signed
Yes
R1. Where the participant slept, nights in the 180-night window
- boyfriend's apt, Winter Park, at window start. His lease, never hers.
- left 10/3. Casa Amparo that night.
- "They give you 60 days." Out 12/2.
- friend from church, Deltona, 12/2 to 12/22. He found out where.
- back to Casa Amparo 12/22. There now.
R2. Before the window, back 36 months
- w/ boyfriend since 2021. Before that own apt. Never homeless before 10/3.
R3. Right now and the next two weeks
- 60 days again. Nothing after that yet.
R4. Health
- PTSD and panic disorder, dx 2019, weekly therapy. Hasn't been able to work since 2023.
SSDI approved last spring.
Note (CF)
No HMIS match came back for her. Shelter stays rest on her word.

--- page 5 of 8 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
5
RFB interview record   PID 1136
PID
1136
Interview date
Friday, January 23, 2026
Interviewer
Carol Flores
Place
Her duplex, Azalea Park
Year of birth
1969
Linked PID
none
Household
Grandson with her, age 15, at
Colonial High
HMIS release
signed
No
R1. Where the participant slept, nights in the 180-night window
- apt on Lake Margaret to end of August, own lease.
- 9/1 moved to this duplex. Own lease. No help w/ rent either place.
- Thanksgiving at daughter's in Tampa, Wed 11/26, home Mon 12/1.
- all other nights here at the duplex.
R2. Before the window, back 36 months
- Lake Margaret apt since 2016.
R3. Right now and the next two weeks
- owner is selling. Notice: out by noon 1/31.
- signed lease 1/16 for a 2-BR at Tivoli Gardens, gets keys 1/31 in the morning. County
paid deposit. Saw lease.
R4. Health
- MS, dx 2011. Wheelchair outdoors. SSDI.
Note (CF)
Loses her housing in 8 days. Imminent risk?

--- page 6 of 8 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
6
RFB interview record   PID 1140
PID
1140
Interview date
Monday, January 26, 2026
Interviewer
Carol Flores
Place
Cousin's apt, Oak Ridge
Year of birth
1993
Linked PID
none
Household
Three children with her, ages
8, 5, 1. Older two at Sadler
Elementary
HMIS release
signed
No
R1. Where the participant slept, nights in the 180-night window
- friend's in Pine Castle at window start. To 9/15.
- 9/15 aunt, Apopka. To Sunday after Thanksgiving. Aunt's landlord.
- that Sunday to Golden Key. Paid herself, two weeks. Tax money gone.
- 12/14 a woman from her cleaning job. One room, five people.
- 1/5 here, cousin's. Living room.
R2. Before the window, back 36 months
- evicted 6/17/2024, Lake Holden. Friend in Pine Castle from that day. No lease in her
name since.
R3. Right now and the next two weeks
- cousin OK w/ it til summer. Nothing else.
R4. Health
- self: nothing now. Saw someone for depression at 19.
- 5 y.o. has autism, in ESE class.
- left school in 10th. Did 14 mo. in county and state on a felony, 2019. Hired/let go 6x
since 2023.
Note (CF)
Never slept outside or in a shelter w/ kids. "I would not do that to them."

--- page 7 of 8 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
7
RFB interview record   PID 1146
PID
1146
Interview date
Wednesday, January 28, 2026
Interviewer
Carol Flores
Place
The Landing at Parramore
Year of birth
1999
Linked PID
none
Household
Lives alone
HMIS release
signed
Yes
R1. Where the participant slept, nights in the 180-night window
- own apt w/ 2 roommates, name on lease, to September. Baker Acted. "Monday the 22nd."
Police came after midnight.
- Cypress Point, "three, four days."
- roommates had changed the lock and he didn't fight it. To a friend's the day he got
out.
- friend's til Halloween. Slept that night at Lake Eola. Outside from there.
- outreach van found him in Nov. Got into the Landing right around Thanksgiving. "That
night or the next."
- Landing since.
R2. Before the window, back 36 months
- that apt since Jan 2022. Never homeless before.
R3. Right now and the next two weeks
- Landing, no end date.
R4. Health
- schizoaffective disorder, dx 2020. Off work since Sept. SSI pending, psychiatrist's
letter says long-term.
Note (CF)
Lost the lease 10/31 by mail, he says. Never slept there again once the police came.

--- page 8 of 8 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
8
RFB interview record   PID 1150
PID
1150
Interview date
Tuesday, February 3, 2026
Interviewer
Carol Flores
Place
St. Brendan's, ward 6 West
Year of birth
1958
Linked PID
none
Household
Lives alone
HMIS release
signed
Yes
R1. Where the participant slept, nights in the 180-night window
- camp by the lake off John Young Pkwy at window start.
- Mission "a few nights" round Labor Day, storms. Back to camp.
- stroke in November. Ambulance from camp. Here ever since.
- discharge papers signed for 11:00 today. Interview done 9:15-9:50.
R2. Before the window, back 36 months
- rented in Holden Heights. Out the Friday after MLK Day last year. Camp from that
night. No time indoors til the Mission in Sept.
R3. Right now and the next two weeks
- no place to go. Social worker gave him bus pass and shelter phone list. Says he'll try
the camp.
R4. Health
- stroke, left side weak, speech slow. Cane. Doctor says permanent. Diabetes.
Note (CF)
12 weeks in hospital, so housed? Tired, kept it short.
```

## interviews\_batch4\_Marquez.pdf

[Open the file](inputs/interviews_batch4_Marquez.pdf) · PDF, 21 KB

```
--- page 1 of 9 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
1
RFB interview transcript (edited)   PID 1109
PID
1109
Interview date
Tuesday, January 13, 2026
Interviewer
Jesse Marquez
Place
Library, study room 3
Year of birth
1986
Linked PID
none
Household
Lives alone
HMIS release signed
Yes
R1. Where the participant slept, nights in the 180-night window
JM:  Back in the middle of July, where were you sleeping?
P:    In my car. Over by the fairgrounds.
JM:  Until when?
P:    Until I got locked up. Labor Day weekend. Saturday.
JM:  The 30th of August. What time of day?
P:    Night. Late. They had me processed before midnight, I know that, because of the paperwork.
JM:  How long were you in?
P:    Ten weeks. They let me go in the middle of the night, who does that. I sat at the bus station on Garland until it
got light.
JM:  And after that?
P:    My brother came and got me. I was at his place five nights. His wife wasn't having it.
JM:  So the next place?
P:    I sold the car to get a tent. Same area, behind the fairgrounds. That was the 14th of November and I've been
there every night since.
JM:  Any night inside since the 14th?
P:    Not one.
R2. Before the window, back 36 months
JM:  When did you first not have a place?
P:    The weekend before Thanksgiving. Not this last one, the one before. I left the apartment and I was in the car
that Friday.
JM:  And every night after that in the car, until August?
P:    Every night in the car.
JM:  Where were you before?
P:    Renting. Same apartment five years, off Lee Road.
R3. Right now and the next two weeks
JM:  Where do you expect to be in two weeks?
P:    Same tent.
R4. Health
JM:  Any health conditions that have gone on a long time?
P:    PTSD, from the service. The VA has me at 100 percent. I can't be in buildings with a lot of people.
Interviewer note
Sure about the five nights at the brother's, counted them off on his fingers.

--- page 2 of 9 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
2
RFB interview transcript (edited)   PID 1115
PID
1115
Interview date
Wednesday, January 14, 2026
Interviewer
Jesse Marquez
Place
Her apartment, Harbor Gate building,
unit 2B
Year of birth
1977
Linked PID
none
Household
Lives alone
HMIS release signed
Yes
R1. Where the participant slept, nights in the 180-night window
JM:  Where were you sleeping in the middle of July?
P:    Here. Right here, 2B.
JM:  And since then?
P:    Here. I never moved. That's the kicker, everything changed and I never moved a chair.
JM:  What changed?
P:    It used to be the Harbor Gate program. You have a case manager, you have rules, you can be here up to two
years. Then in November the lease went into my name and rapid rehousing started paying part of the rent.
Same couch.
JM:  Do you remember the day?
P:    I signed on the first. November first.
JM:  Any nights away since July?
P:    No.
R2. Before the window, back 36 months
JM:  When did you come to Harbor Gate?
P:    June 2. Of last year.
JM:  And before that?
P:    On the street. Downtown, then by the tracks in Parramore.
JM:  Since when?
P:    Early November, the year before. It was right at the time change.
JM:  Anywhere inside in between, shelter, friends?
P:    No. Every night outside until they called me for this.
JM:  And before that November?
P:    I had an apartment in Maitland. Years.
R3. Right now and the next two weeks
JM:  Anything that might make you leave in the next couple of weeks?
P:    No, I'm good here through October.
R4. Health
JM:  Any long-term conditions?
P:    Bipolar. And my back, I've had three surgeries. I'm on disability for both.
Interviewer note
Lease and the rapid rehousing letter were on the table. Both say 11/1/2025.

--- page 3 of 9 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
3
RFB interview transcript (edited)   PID 1118
PID
1118
Interview date
Thursday, January 15, 2026
Interviewer
Jesse Marquez
Place
McDonald's, S. Orange Ave
Year of birth
1998
Linked PID
none
Household
One child with her, age 2
HMIS release signed
Yes
R1. Where the participant slept, nights in the 180-night window
JM:  Let's start in July. Where were you and your daughter?
P:    At my mom's. Until the start of August. Then we got in at Magnolia House.
JM:  How long were you at Magnolia House?
P:    They give you 90 days. We got all of it, pretty much, until the first of November.
JM:  Where did you go that day?
P:    The car.
JM:  Until?
P:    The 15th. November 15th. Then a friend let us have her kids' room. A month. Until December 15th.
JM:  And then?
P:    My dad put us in the Golden Key for a week. He paid for it. We had to be out on the 22nd and he couldn't do
another week.
JM:  So from the 22nd?
P:    The car again. Still.
JM:  You mentioned rapid rehousing before we started.
P:    Yeah, I've been in rapid rehousing since September. They said I'm enrolled. I've looked at nine apartments with
the lady and nobody takes it.
R2. Before the window, back 36 months
JM:  Before July, had you been at your mother's a while?
P:    My whole life. I never lived anywhere else.
R3. Right now and the next two weeks
JM:  What about the next two weeks?
P:    Unless somebody takes the voucher, same thing.
R4. Health
JM:  Any health conditions for you?
P:    No. I'm just tired.
Interviewer note
Program staff list her as housed through rapid rehousing as of September, according to her.

--- page 4 of 9 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
4
RFB interview transcript (edited)   PID 1124
PID
1124
Interview date
Friday, January 16, 2026
Interviewer
Jesse Marquez
Place
The Landing at Parramore
Year of birth
1966
Linked PID
none
Household
Lives alone
HMIS release signed
Yes
R1. Where the participant slept, nights in the 180-night window
JM:  In July, where were you?
P:    The camp at the end of Kaley.
JM:  Every night?
P:    Every night up to October. Then I had a bad week.
JM:  Tell me about that.
P:    I was drinking. The last thing I know is Friday the 17th, I was at the camp, I went to sleep there. Next thing I
know it's morning, Thursday the 23rd, and I'm on a bench at the bus station.
JM:  So the nights in between. Could you have been at your cousin's?
P:    I could have been. No. I don't know. I can't tell you, I don't know.
JM:  And the night of the 23rd?
P:    Back at the camp. I was sick. I was there until I went to Lakeside that Monday.
JM:  Lakeside Detox. How long?
P:    A week and a half. Then the camp again.
JM:  And when did you come here to the Landing?
P:    December 15. I have my own room. They don't make you do anything.
JM:  Every night since?
P:    Every night.
R2. Before the window, back 36 months
JM:  How long have you been without a place?
P:    Since Milton. I owned my trailer, and it took four feet of water that night. I was outside from the next day.
JM:  And between then and July, any time indoors?
P:    No. Outside every night.
R3. Right now and the next two weeks
JM:  Do you know how long you can stay at the Landing?
P:    As long as I want, they said.
R4. Health
JM:  Long-term health conditions?
P:    Cirrhosis. And the drinking, thirty years of it. I'm not going to be working again.
Interviewer note
I should not have offered the cousin. He had not brought him up.

--- page 5 of 9 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
5
RFB interview transcript (edited)   PID 1130
PID
1130
Interview date
Tuesday, January 20, 2026
Interviewer
Jesse Marquez
Place
Grandmother's building, Conway,
lobby
Year of birth
1992
Linked PID
none
Household
One child with him, age 11, at Conway
Middle
HMIS release signed
No
R1. Where the participant slept, nights in the 180-night window
JM:  Where were you staying in July?
P:    Our apartment. My name on the lease. They wouldn't renew, so we were there to the end, and I turned in the
keys on the morning of October 1.
JM:  Where did you sleep that night?
P:    A friend of mine from school. He had a pull-out.
JM:  How long?
P:    Until the middle of November. Sunday the 16th. Then the Golden Key.
JM:  Who paid for the Golden Key?
P:    Me. Who else? I was doing deliveries. New Year's Eve was the last night I could pay for.
JM:  And New Year's Day?
P:    My grandmother's. It's a 55-plus building.
R2. Before the window, back 36 months
JM:  How long had you been in that apartment?
P:    Four years. Before that I rented in Casselberry.
R3. Right now and the next two weeks
JM:  How long can you stay at your grandmother's?
P:    We can't. The manager gave her a letter. Any guest has to be out by January 31 or she loses her lease.
JM:  Do you have a place to go?
P:    No. I've asked everybody. My friend has his brother there now.
JM:  Money for another motel?
P:    I have a hundred and forty dollars.
R4. Health
JM:  Any long-term health conditions, you or your son?
P:    No, sir.
Interviewer note
Saw the manager's letter. It is dated January 14 and says what he says it does.

--- page 6 of 9 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
6
RFB interview transcript (edited)   PID 1135
PID
1135
Interview date
Thursday, January 22, 2026
Interviewer
Jesse Marquez
Place
Gore Street Mission, dining room
Year of birth
1990
Linked PID
none
Household
Lives alone
HMIS release signed
Yes
R1. Where the participant slept, nights in the 180-night window
JM:  Where were you at the end of July?
P:    My parents' house, in Winter Garden. Until August, when my mom Marchman Acted me.
JM:  Where did they take you?
P:    Lakeside. I did about six weeks.
JM:  And from there?
P:    New Leaf, on the 2nd of October. It's like a transitional place. You're transitioning. You pay $190 a week and
you pee in a cup.
JM:  How long were you at New Leaf?
P:    Until I used. They put me out the same day, the 20th of December. I slept behind the Publix on Edgewater, that
whole stretch. Christmas, all of it.
JM:  When did you come in here?
P:    I've been at the Mission since New Year's.
JM:  Every night?
P:    There was one night I had chest pains and went to the ER. They never took me back. I sat in the waiting room
until five in the morning and came back here for breakfast.
R2. Before the window, back 36 months
JM:  Before July, always at your parents'?
P:    Since I was about 30. Never been out before this.
R3. Right now and the next two weeks
JM:  Do you have anywhere to go from here?
P:    No. My parents are done.
R4. Health
JM:  Long-term conditions?
P:    Opioid use disorder. Nine years. I've lost every job I had to it, and the doctor at Lakeside says I'm looking at
years of treatment.
Interviewer note
He is not sure which night was the ER. "A week or so after I got here."

--- page 7 of 9 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
7
RFB interview transcript (edited)   PID 1141
PID
1141
Interview date
Monday, January 26, 2026
Interviewer
Jesse Marquez
Place
Magnolia House, family room
Year of birth
1987
Linked PID
none
Household
Two children with her, ages 12 and 3.
The older is at Howard Middle
HMIS release signed
Yes
R1. Where the participant slept, nights in the 180-night window
JM:  Where were you and the kids at the end of July?
P:    Here, at Magnolia. First time around.
JM:  Until when?
P:    End of August. We ran out our extension. Then we were in the van, about a week, until after Labor Day, when
Second Mile put us in Sunfare Suites.
JM:  How long at Sunfare?
P:    Two months on Second Mile. I got four more nights out of my own pocket, same room, hoping something would
come through. It didn't.
JM:  And then?
P:    The van. Until Magnolia took us back. Around the start of December.
JM:  And here every night since?
P:    Every night.
R2. Before the window, back 36 months
JM:  When did you lose your own place?
P:    October 21, 2024. We were in the van until Magnolia the first time.
JM:  And when was that?
P:    February. The 10th.
JM:  No friends, no family in between?
P:    Nobody with room for a 12-year-old who screams at night.
R3. Right now and the next two weeks
JM:  How long can you stay here?
P:    They gave us to the end of March.
R4. Health
JM:  Any long-term conditions for you yourself?
P:    No. My back gets sore. I work full time, I'm fine. It's my oldest. He has autism, he's on SSI for it.
Interviewer note
She says her case manager told her the family counts as chronic now: over a year homeless and a disabled
household member.

--- page 8 of 9 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
8
RFB interview transcript (edited)   PID 1147
PID
1147
Interview date
Thursday, January 29, 2026
Interviewer
Jesse Marquez
Place
Break room, distribution center, Taft
Year of birth
1995
Linked PID
none
Household
Lives alone
HMIS release signed
Yes
R1. Where the participant slept, nights in the 180-night window
JM:  Back at the start of August, where were you living?
P:    With my girlfriend. Her place, her lease, out by Valencia.
JM:  Until?
P:    We broke up. I left on the 3rd of November, a Monday.
JM:  Where did you go?
P:    A guy on my shift. I had his couch until I got my room.
JM:  When was that?
P:    December 1. I rent it from a lady in Taft. I have a key and a paper with my name on it, month to month.
JM:  Any nights in a shelter, or outside, or in a car?
P:    No. I've never been in a shelter in my life. I was at my girlfriend's every night until I left.
R2. Before the window, back 36 months
JM:  And before August?
P:    At hers, about four years. My parents' before that.
R3. Right now and the next two weeks
JM:  Planning to stay in the room?
P:    Yes. It's good. It's quiet.
R4. Health
JM:  Any long-term health conditions?
P:    I broke my wrist in December. The cast is off in two weeks.
Interviewer note
Pay stubs on the table, steady since 2022. Nothing to add.

--- page 9 of 9 ---
CFRSS Wave 2, batch 4. Confidential. PIDs only, no names.
9
RFB interview transcript (edited)   PID 1152
PID
1152
Interview date
Friday, January 30, 2026
Interviewer
Jesse Marquez
Place
Public library, second floor
Year of birth
1973
Linked PID
none
Household
Lives alone
HMIS release signed
Yes
R1. Where the participant slept, nights in the 180-night window
JM:  Where were you sleeping at the start of August?
P:    In the park, Lake Davis. I'd been out since the first of July.
JM:  How long did that last?
P:    Until a lady I know from church let me have her son's old bedroom. August 20.
JM:  And how long were you at her house?
P:    Until the first of December. Her son was moving back.
JM:  So December 1, where did you go?
P:    Back to Lake Davis.
JM:  Every night since then?
P:    I had one week in the Mission. Second week of December. Other than that, the park.
R2. Before the window, back 36 months
JM:  Let's go back three years. February 2023.
P:    I was renting a room in Azalea Park. I lost that May 5 of '23 and I was outside until I got another room, July 10.
JM:  How long did you keep that one?
P:    Until the next February. The 12th. Then outside again until I got arrested, April 21.
JM:  How long were you in?
P:    Until August 25. I have the release paper right here. My sister picked me up and I lived with her in Sanford until
this past July 1.
JM:  And you'd count all of that as homeless?
P:    Everything but the rooms and my sister's. Jail's not a home.
R3. Right now and the next two weeks
JM:  Where do you expect to be in two weeks?
P:    The park.
R4. Health
JM:  Any long-term health conditions?
P:    Schizoaffective. Since I was nineteen. I get a shot every month and I get SSI.
Interviewer note
Release paper: booked 4/21/2024, released 8/25/2024. He counts four times out in three years and more than a
year all told.
```

## site\_roster.xlsx

[Open the file](inputs/site_roster.xlsx) · Excel workbook, 6 KB

**Sheet: Sites**

| Site | Operator | What it is | HMIS project type | Notes |
|---|---|---|---|---|
| Gore Street Mission | Gore Street Mission, Inc. | Single adults. 64 beds | 1 | Beds are given out nightly at 5 p.m. The system closes a record by itself after 90 days with no bed night. |
| Magnolia House Family Shelter | Magnolia House | Women and families. Own room | 0 | 90 days, extensions case by case. Will hold a bed for a short hospital stay. |
| Casa Amparo | Casa Amparo of Central Florida | Domestic violence shelter, confidential address | none | 60 days at a time. |
| Second Mile Motel Placement | Second Mile Ministries, 11 congregations | Puts families in motel rooms and pays the motel | 0 | Uses Palm Vista Inn and Sunfare Suites. |
| Orange County Veterans Hotel Placement | County veterans office | Motel room up to 30 days, county pays the motel | 0 | Golden Key Motor Lodge. |
| The Landing at Parramore | Parramore Community Partners | 20 private rooms, no conditions, no time limit | 8 | For adults coming straight from the street who have turned down other shelter. |
| Harbor Gate | Harbor Gate, Inc. | Shared and single apartments with case management | 2 | Up to 24 months. Must be homeless to enter. Some units were handed over to tenants on their own leases in fall 2025. |
| Keystone Commons | Keystone Homes | Own lease, rent set at 30 percent of income | 3 | Services on site. No time limit. |
| Central Pathways Rapid Re-Housing | Central Pathways | Rent help and housing search, private landlords | 13 | Typically 6 to 12 months of rent help. |
| Orange Blossom Street Outreach | Central Pathways | Outreach van | 4 |   |
| Compass Day Center | Compass | Showers, lunch, mail | 11 | Open 7 to 5. |
| New Leaf Recovery Residence | New Leaf Homes LLC | Sober living house, shared rooms | none | \$190 a week, residents pay. Open to anyone in recovery. |
| Palm Vista Inn | Commercial motel | 38 rooms, US 441 | none | \$329 weekly. |
| Sunfare Suites | Commercial motel | 112 rooms, Sand Lake Road | none | \$365 weekly. |
| Golden Key Motor Lodge | Commercial motel | 44 rooms, Orange Blossom Trail | none | \$61 nightly, \$340 weekly. |
