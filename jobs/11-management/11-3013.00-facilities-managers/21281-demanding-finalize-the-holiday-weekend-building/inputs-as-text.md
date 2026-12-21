# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AA-24-06\_line2\_outage\_after\_action.docx

[Open the file](inputs/AA-24-06_line2_outage_after_action.docx) · Word document, 38 KB

#### Loss of utility Line 2, Saturday November 16, 2024

Prepared by Dwight Webb, Chief Engineer, November 21, 2024. Distribution: J. Ortiz, F. Bowman, P. Jacobs.

##### What happened

A cable fault in the street took out Line 2 at 02:10. Bus B was dead for six hours. Line 1 and Bus A were not affected. EG-1 started and picked up ATS-CR and ATS-LAB in 9 seconds. Outdoor temperature was about 38F all morning. B-2 was the boiler in service; B-1 was laid up cold for tube work.

##### Log

| **Time** | **Event**                                                                                                                 |
|----------|---------------------------------------------------------------------------------------------------------------------------|
| 02:10    | Line 2 lost. Bus B dead. B-2 trips. EG-1 running 02:10:09.                                                                |
| 02:18    | Operator at the 480V gear. Attempts to close tie 52-T to feed Bus B from Bus A. No close.                                 |
| 02:24    | WIF-2 high head pressure, locked out. WIF-1 and WIF-3 follow by 02:31.                                                    |
| 02:26    | WIC-1, WIC-3 high head pressure, locked out.                                                                              |
| 02:40    | Second and third attempts on 52-T, local handle. Spring charged, breaker does not latch. Left open, tagged.               |
| 03:05    | WIC-3 at 5.4C and rising. Distribution called.                                                                            |
| 03:20    | Operator starts PCWP-1 in hand. WIC and WIF alarms clear between 03:26 and 03:40.                                         |
| 04:00    | Testing lab calls off the rest of the Friday night run, no air on 4. Last two racks, 88 samples, repeated Saturday night. |
| 08:10    | Line 2 back. 52-MB closed. B-2 relit.                                                                                     |
| 10:10    | B-2 back on the header at pressure.                                                                                       |
| 10:40    | EG-1 off. About 310 gal used.                                                                                             |

##### Findings

- Refrigeration contractor checked WIF-1 to 3 and WIC-1 to 3 on November 18. No fault found on any unit. Closed.

- 52-T: cycled three times with Kedzie on the phone December 4, both buses live, breaker in test position. Closed and tripped each time. Tag removed. Will look at it on the next 3-year PM.

- BAS trends for the morning are saved with this report.

- No product was lost. Building temperatures held up well with the heat off.

## E-001\_one\_line.pdf

[Open the file](inputs/E-001_one_line.pdf) · PDF, 5 KB

```
UTILITY LINE 1
12.47 kV, 3 ph
Utility disconnect (pole)
TX-A
2000 kVA, 12.47kV-480Y/277
52-MA  2500 A
UTILITY LINE 2
12.47 kV, 3 ph
Utility disconnect (pole)
TX-B
2000 kVA, 12.47kV-480Y/277
52-MB  2500 A
SWGR BUS A  480 V, 3000 A
SWGR BUS B  480 V, 3000 A
52-T  2000 A
N.O., manual
FP CTLR
M
FP-1  100 HP
tap, see note 3
F-A1
MCC-A
see schedule
F-A2
DP-1A, 2A, 3A
(1st to 3rd fl)
F-A3
EL-1, EL-2
CH-1
F-B1
MCC-B
see schedule
F-B2
DP-2B thru 6B
(2nd to 6th fl)
F-B3
EL-3
freight
ATS-LS
N          E
LS-1
Life safety, FACP, egress ltg
ATS-CR
N          E
CR-1 thru CR-4
Cold storage, data room
ATS-LAB
N          E
LAB-1, LAB-2
Testing lab 4th fl
F-A4
F-B4
G
EG-1
800 kW / 1000 kVA
480Y/277, standby
Belly tank 2,000 gal
1200 A
EDP-1  480 V, 1200 A
SPARE
100A/3P
pos. 7
Pos. 1  ATS-LS  400A      Pos. 3  ATS-CR  800A      Pos. 5  ATS-LAB  600A
NOTES
1. Equipment fed from each MCC and panel: see equipment power source schedule, rev 7.
2. ATS-LS, ATS-CR and ATS-LAB: open transition, automatic, no bypass-isolation.
3. FP-1 service tap is on TX-A secondary, line side of 52-MA. Single source.
4. Tie 52-T is manual. Key interlock with 52-MA and 52-MB, only two of the three closed at once.
5. Either transformer carries the full winter load (peak 1,240 kW, Jan 2025).
MARQUETTE BLOOD & TISSUE ALLIANCE
DAMEN CENTER, CHICAGO, IL
ELECTRICAL ONE-LINE DIAGRAM
Field verified 2025-12-11   Drawn KPT   Scale none
E-001
REV 5
```

## FS-07\_planned\_shutdowns\_rev4.docx

[Open the file](inputs/FS-07_planned_shutdowns_rev4.docx) · Word document, 38 KB

#### FS-07 Planned shutdowns and utility outages

Owner: Director of Facilities & Engineering. Applies to all owned buildings. The Facilities Manager on the job issues the schedule and is the single point of release for every isolation.

##### 1. Window

1.1 No building system is isolated before the start of the published window, and every system is back in service by its end. Work that does not isolate a building system may be done outside the window.

1.2 The generator may be serviced outside the window on a day when both utility lines are in.

##### 2. People

2.1 No one, employee or contractor, works more than 12 hours in a shift, counted from first task to last. At least 10 hours off between shifts. No exceptions by waiver on planned work.

2.2 A person is on one job at a time. In-house trades on a shutdown weekend: 2 electricians and 2 mechanics. Operating engineers are on their own 24-hour rotation and are not available for work orders, except boiler tests.

##### 3. Electrical

3.1 Dead-bus work is tested dead, grounded, tagged by owner and contractor. Switching is done from a written sequence.

3.2 Elevators are parked and locked at the lobby before a bus is opened.

3.3 Temporary feeds are installed by our electricians, who stay on site while the feed is in use. Cable and panel may be the contractor's.

##### 4. Generator

4.1 EG-1 is not loaded above 80 percent of nameplate, temporary loads included. Continuous load on any breaker stays at or below 80 percent of its rating.

4.2 Fuel in the tank never drops below 8 hours at full load, over and above what the pickup cannot reach.

##### 5. Heat

5.1 From November 1 to March 31, time without a boiler delivering heat is held to 10 hours in total over a shutdown. Time is counted until the returning boiler is back on the header at pressure.

##### 6. Fire protection

6.1 Impairments are tagged, and reported to the fire department, the insurer and the alarm monitoring company before and after. Fire watch per the adopted NFPA standards. Watch is by contract guards, not by trades on the job.

6.2 Hot work is by permit, per NFPA 51B.

##### 7. Schedules

7.1 Every open work order flagged to a shutdown is on the schedule, or is listed as not going with the reason and what happens to it next.

7.2 Priority in the CMMS is set by the PM template or by whoever opens the ticket. It is an input.

7.3 Each outage carries a go/no-go time, a named decision maker and the latest time to turn back.

## QA-26-011\_storage\_conditions.docx

[Open the file](inputs/QA-26-011_storage_conditions.docx) · Word document, 37 KB

#### Storage conditions for the Presidents' Day shutdown

To: Julia Ortiz, Facilities & Engineering  
From: Fatima Bowman, Director of Quality Assurance  
Date: January 16, 2026

You asked what each storage area will take. Times below are from validation studies on file, doors shut and full load, starting from set point. They run from the moment the compressors stop, whatever the cause. I will not sign a deviation in advance for planned work.

| **Area**                        | **Range**            | **Longest without refrigeration** | **Study**  |
|---------------------------------|----------------------|-----------------------------------|------------|
| Walk-in coolers WIC-1 to WIC-4  | 1 to 6 C             | 2.0 hours                         | VAL-23-104 |
| Walk-in freezers WIF-1 to WIF-3 | -18 C or colder      | 4.0 hours                         | VAL-23-105 |
| -80C uprights ULT-01 to 14      | -65 C or colder      | 6.0 hours                         | VAL-22-081 |
| Platelet incubators PI-01 to 09 | 20 to 24 C, agitated | 1.0 hour                          | VAL-24-019 |

Room 118, supply storage. Collection sets and anticoagulant are labeled for controlled room temperature, 59 to 77F. There are about 41,000 sets in there. Any reading outside that range puts the stock on hold and we do not have a second supply.

Moving the coolers' contents is not an option that weekend. The rental trailers we qualified in 2024 went back, and a new one takes about three weeks to qualify.

Please send me the final schedule. I need to see when each area is on the generator and when it is on nothing.

## bas\_trend\_2024-11-16.csv

[Open the file](inputs/bas_trend_2024-11-16.csv) · CSV table, 17 KB

| timestamp | OAT\_F | RM118\_SUPPLY\_STOR\_F | DOCK\_101\_F | LOBBY\_100\_F | RM214\_COMPONENT\_F | RM330\_DATA\_F | RM402\_LAB\_F | RM610\_OFFICE\_N\_F | STAIR\_N\_TOP\_F | PH601\_MECH\_F | STEAM\_HDR\_PSIG | PCW\_SUPPLY\_F | BUS\_B\_KW |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11/16/2024 00:00 | 38.0 | 69.8 | 58.1 | 69.4 | 71.2 | 68.3 | 70.6 | 69.7 | 66.0 | 62.3 | 62.0 | 52.2 | 440 |
| 11/16/2024 00:05 | 38.0 | 70.1 | 58.0 | 69.5 | 71.2 | 68.3 | 70.6 | 69.7 | 66.2 | 62.0 | 62.3 | 52.0 | 418 |
| 11/16/2024 00:10 | 38.0 | 70.1 | 58.0 | 69.6 | 71.2 | 68.4 | 70.5 | 69.9 | 66.0 | 62.1 | 61.8 | 52.1 | 439 |
| 11/16/2024 00:15 | 38.2 | 70.0 | 58.0 | 69.4 | 71.1 | 68.4 | 70.6 | 70.0 | 66.1 | 62.1 | 62.3 | 52.1 | 435 |
| 11/16/2024 00:20 | 38.3 | 70.1 | 57.9 | 69.4 | 71.3 | 68.4 | 70.7 | 69.9 | 65.9 | 62.2 | 62.7 | 52.0 | 432 |
| 11/16/2024 00:25 | 38.2 | 69.9 | 58.0 | 69.5 | 71.3 | 68.4 | 70.6 | 69.9 | 65.9 | 62.1 | 62.4 | 51.9 | 437 |
| 11/16/2024 00:30 | 38.2 | 70.0 | 58.1 | 69.7 | 71.1 | 68.4 | 70.6 | 69.8 | 65.8 | 62.1 | 62.9 | 52.2 | 414 |
| 11/16/2024 00:35 | 38.2 | 70.0 | 58.4 | 69.6 | 71.2 | 68.5 | 70.6 | 70.0 | 65.9 | 62.0 | 62.3 | 52.3 | 422 |
| 11/16/2024 00:40 | 38.4 | 69.8 | 57.9 | 69.4 | 71.2 | 68.4 | 70.6 | 69.9 | 66.0 | 62.0 | 62.0 | 52.1 | 436 |
| 11/16/2024 00:45 | 38.3 | 70.0 | 57.8 | 69.7 | 71.3 | 68.4 | 70.6 | 69.7 | 66.0 | 62.0 | 62.9 | 52.0 | 438 |
| 11/16/2024 00:50 | 38.1 | 70.1 | 58.0 | 69.3 | 71.2 | 68.3 | 70.8 | 69.9 | 66.0 | 62.0 | 61.1 | 52.0 | 423 |
| 11/16/2024 00:55 | 38.5 | 69.8 | 57.8 | 69.6 | 71.3 | 68.3 | 70.5 | 69.9 | 66.1 | 61.9 | 61.7 | 51.9 | 416 |
| 11/16/2024 01:00 | 38.4 | 70.1 | 58.1 | 69.7 | 71.2 | 68.4 | 70.5 | 69.8 | 65.9 | 61.9 | 62.3 | 52.3 | 419 |
| 11/16/2024 01:05 | 38.6 | 70.0 | 57.9 | 69.5 | 71.2 | 68.3 | 70.5 | 69.6 | 66.0 | 62.0 | 61.8 | 52.3 | 438 |
| 11/16/2024 01:10 | 38.5 | 70.1 | 57.9 | 69.3 | 71.3 | 68.4 | 70.7 | 69.8 | 66.1 | 62.1 | 61.2 | 52.1 | 432 |
| 11/16/2024 01:15 | 38.4 | 70.0 | 58.1 | 69.6 | 71.3 | 68.3 | 70.6 | 69.6 | 66.0 | 62.1 | 61.7 | 52.0 | 424 |
| 11/16/2024 01:20 | 38.6 | 69.9 | 57.9 | 69.4 | 71.3 | 68.5 | 70.6 | 69.8 | 66.0 | 62.0 | 61.9 | 51.9 | 432 |
| 11/16/2024 01:25 | 38.4 | 70.1 | 58.1 | 69.5 | 71.2 | 68.4 | 70.6 | 69.7 | 66.0 | 62.0 | 61.7 | 51.8 | 419 |
| 11/16/2024 01:30 | 38.4 | 70.1 | 57.6 | 69.5 | 71.2 | 68.4 | 70.6 | 69.9 | 66.0 | 62.0 | 61.8 | 52.0 | 421 |
| 11/16/2024 01:35 | 38.4 | 69.9 | 57.8 | 69.4 | 71.1 | 68.5 | 70.6 | 69.8 | 66.1 | 61.9 | 62.3 | 52.2 | 438 |
| 11/16/2024 01:40 | 38.3 | 69.9 | 58.2 | 69.6 | 71.1 | 68.5 | 70.6 | 69.8 | 66.0 | 62.0 | 61.3 | 51.8 | 416 |
| 11/16/2024 01:45 | 38.5 | 70.2 | 58.5 | 69.5 | 71.1 | 68.4 | 70.5 | 70.0 | 66.0 | 61.9 | 62.4 | 52.1 | 419 |
| 11/16/2024 01:50 | 38.4 | 70.0 | 58.0 | 69.5 | 71.2 | 68.4 | 70.6 | 69.7 | 66.1 | 62.0 | 62.2 | 51.7 | 415 |
| 11/16/2024 01:55 | 38.5 | 69.9 | 58.2 | 69.5 | 71.2 | 68.4 | 70.6 | 69.9 | 66.0 | 62.1 | 61.7 | 51.8 | 429 |
| 11/16/2024 02:00 | 38.3 | 70.0 | 58.2 | 69.6 | 71.1 | 68.4 | 70.7 | 69.9 | 66.0 | 61.9 | 61.9 | 51.8 | 436 |
| 11/16/2024 02:05 | 38.4 | 70.0 | 58.2 | 69.5 | 71.1 | 68.5 | 70.5 | 69.8 | 66.0 | 62.0 | 61.6 | 52.0 | 428 |
| 11/16/2024 02:10 | 38.3 | 70.0 | 58.2 | 69.6 | 71.3 | 68.5 | 70.5 | 69.7 | 66.0 | 62.0 | 62.5 | 52.1 | 450 |
| 11/16/2024 02:15 | 38.3 | 69.9 | 57.8 | 69.4 | 71.2 | 68.3 | 70.5 | 69.6 | 66.0 | 62.0 | 55.6 | 58.4 | 0 |
| 11/16/2024 02:20 | 38.4 | 69.9 | 57.8 | 69.2 | 71.1 | 68.3 | 70.5 | 69.5 | 65.8 | 61.8 | 49.7 | 63.3 | 0 |
| 11/16/2024 02:25 | 38.1 | 69.9 | 57.4 | 69.3 | 71.0 | 68.3 | 70.3 | 69.6 | 65.6 | 61.5 | 44.5 | 68.0 | 0 |
| 11/16/2024 02:30 | 38.6 | 69.8 | 57.4 | 69.2 | 71.1 | 68.3 | 70.4 | 69.5 | 65.5 | 61.5 | 38.7 | 71.3 | 0 |
| 11/16/2024 02:35 | 38.3 | 69.7 | 57.3 | 69.0 | 70.8 | 68.3 | 70.3 | 69.1 | 65.5 | 61.2 | 34.6 | 74.7 | 0 |
| 11/16/2024 02:40 | 38.1 | 69.6 | 57.2 | 68.9 | 70.8 | 68.2 | 70.2 | 69.2 | 65.4 | 61.3 | 29.8 | 77.4 | 0 |
| 11/16/2024 02:45 | 38.0 | 69.7 | 57.2 | 68.7 | 70.8 | 68.2 | 70.2 | 69.0 | 65.3 | 61.0 | 27.4 | 79.4 | 0 |
| 11/16/2024 02:50 | 37.8 | 69.5 | 57.1 | 68.8 | 70.7 | 68.2 | 70.1 | 69.0 | 65.2 | 61.0 | 24.0 | 81.2 | 0 |
| 11/16/2024 02:55 | 37.7 | 69.3 | 56.7 | 68.6 | 70.6 | 68.3 | 70.0 | 68.9 | 65.3 | 60.8 | 21.0 | 83.0 | 0 |
| 11/16/2024 03:00 | 37.8 | 69.5 | 56.4 | 68.6 | 70.5 | 68.1 | 69.9 | 68.8 | 64.9 | 60.6 | 19.7 | 84.4 | 0 |
| 11/16/2024 03:05 | 37.9 | 69.2 | 56.3 | 68.6 | 70.7 | 68.1 | 69.8 | 68.7 | 64.8 | 60.4 | 17.1 | 85.6 | 0 |
| 11/16/2024 03:10 | 37.8 | 69.2 | 56.1 | 68.5 | 70.5 | 68.0 | 69.8 | 68.6 | 64.8 | 60.4 | 15.4 | 86.1 | 0 |
| 11/16/2024 03:15 | 37.8 | 69.1 | 56.7 | 68.3 | 70.4 | 68.1 | 69.8 | 68.7 | 64.7 | 60.2 | 13.5 | 86.7 | 0 |
| 11/16/2024 03:20 | 37.6 | 69.3 | 56.3 | 68.4 | 70.4 | 68.0 | 69.8 | 68.4 | 64.5 | 60.2 | 12.0 | 87.3 | 0 |
| 11/16/2024 03:25 | 37.7 | 69.0 | 56.1 | 68.1 | 70.2 | 68.0 | 69.8 | 68.4 | 64.5 | 60.0 | 10.9 | 83.5 | 0 |
| 11/16/2024 03:30 | 37.8 | 68.8 | 56.1 | 68.1 | 70.2 | 68.1 | 69.6 | 68.5 | 64.4 | 59.7 | 9.8 | 79.7 | 0 |
| 11/16/2024 03:35 | 37.6 | 68.7 | 55.7 | 68.0 | 70.1 | 68.1 | 69.5 | 68.1 | 64.2 | 59.6 | 8.2 | 76.3 | 0 |
| 11/16/2024 03:40 | 37.6 | 68.8 | 55.6 | 67.8 | 70.2 | 67.8 | 69.5 | 68.0 | 64.1 | 59.6 | 7.1 | 73.8 | 0 |
| 11/16/2024 03:45 | 37.6 | 68.7 | 55.4 | 68.0 | 70.2 | 67.9 | 69.3 | 67.9 | 64.1 | 59.4 | 6.3 | 70.6 | 0 |
| 11/16/2024 03:50 | 37.5 | 68.7 | 55.3 | 67.8 | 70.2 | 68.0 | 69.3 | 67.9 | 64.0 | 59.3 | 6.4 | 68.5 | 0 |
| 11/16/2024 03:55 | 37.5 | 68.6 | 55.3 | 67.8 | 70.0 | 67.7 | 69.2 | 67.7 | 63.9 | 59.2 | 5.7 | 66.5 | 0 |
| 11/16/2024 04:00 | 37.3 | 68.6 | 55.2 | 67.7 | 69.8 | 67.8 | 69.2 | 67.6 | 63.8 | 59.1 | 4.4 | 64.5 | 0 |
| 11/16/2024 04:05 | 37.2 | 68.4 | 55.2 | 67.5 | 69.7 | 67.7 | 69.2 | 67.8 | 63.7 | 58.9 | 4.3 | 63.1 | 0 |
| 11/16/2024 04:10 | 37.4 | 68.4 | 54.8 | 67.5 | 69.8 | 67.8 | 69.2 | 67.6 | 63.6 | 58.8 | 3.2 | 61.9 | 0 |
| 11/16/2024 04:15 | 37.6 | 68.3 | 55.0 | 67.3 | 69.7 | 67.7 | 68.9 | 67.6 | 63.4 | 58.7 | 3.1 | 60.8 | 0 |
| 11/16/2024 04:20 | 37.4 | 68.3 | 54.8 | 67.5 | 69.6 | 67.7 | 69.0 | 67.3 | 63.4 | 58.5 | 3.2 | 59.8 | 0 |
| 11/16/2024 04:25 | 37.7 | 68.3 | 54.3 | 67.3 | 69.5 | 67.7 | 69.0 | 67.3 | 63.2 | 58.5 | 2.7 | 58.5 | 0 |
| 11/16/2024 04:30 | 37.5 | 68.3 | 54.4 | 67.1 | 69.5 | 67.5 | 68.8 | 67.2 | 63.2 | 58.3 | 1.5 | 58.2 | 0 |
| 11/16/2024 04:35 | 37.6 | 68.2 | 54.5 | 67.0 | 69.4 | 67.6 | 68.9 | 66.9 | 63.0 | 58.1 | 2.3 | 57.5 | 0 |
| 11/16/2024 04:40 | 37.5 | 67.9 | 54.2 | 66.9 | 69.3 | 67.6 | 68.7 | 67.0 | 62.9 | 58.1 | 1.3 | 56.8 | 0 |
| 11/16/2024 04:45 | 37.3 | 68.1 | 54.0 | 66.7 | 69.4 | 67.6 | 68.6 | 66.8 | 62.9 | 57.9 | 0.4 | 56.0 | 0 |
| 11/16/2024 04:50 | 37.6 | 67.9 | 54.1 | 66.7 | 69.5 | 67.6 | 68.6 | 66.9 | 62.9 | 57.8 | 1.2 | 55.8 | 0 |

… (158 more rows in the original file)

## cermak\_fire\_inspection\_2025-11.pdf

[Open the file](inputs/cermak_fire_inspection_2025-11.pdf) · PDF, 4 KB

```
Cermak Fire Protection
Annual inspection, testing and maintenance report
Report CFP-25-1187  Damen Center
Page 1
Property: Damen Center, 6 stories and basement, 286,000 sq ft
Inspected: November 11 and 12, 2025
Owner contact: Dwight Webb
1. Systems
System
Type
Covers
Result
Riser 1
Wet
Basement, 1st to 6th fl, penthouse mechanical room
See 4
Riser 2
Wet
Stairs N and S, standpipes, 2nd to 6th fl hose valves
Pass
Riser 3
Dry pipe
Loading dock and canopy
Pass. Trip 38 sec
Data room
Pre-action
Rm 330
Pass
All four are fed through control valve V-1 at the base of the risers.
2. Water supply
City main at the test hydrant: 44 psi static, 31 psi residual at 1,010 gpm. Highest demand at the base of riser, 1st
floor supply storage and dock: 78 psi at 690 gpm. Basement boiler room: 52 psi at 410 gpm. The city supply by itself
does not meet the demand of any of the design areas. The fire pump has to be available for the sprinklers to
perform as designed.
3. Fire pump FP-1, 750 gpm at 60 psi, electric, 100 HP
Flow
Suction, psi
Discharge, psi
Net, psi
Amps
0 (churn)
45
113
68
52
750 gpm
37
97
60
112
1,125 gpm
29
71
42
121
Pass, within 3% of the 2024 curve. Starts automatically at 95 psi.
4. Deficiencies
No.
Item
Class
Action
1
V-1 OS&Y valve: stem bent, gate will not seat, 14
turns to bind. Riser check valve clapper leaking by.
Critical
Replace both. All systems drained. 8 hours.
Reported to insurer, rec 25-11, complete by
February 28, 2026
2
Two painted heads, 5th floor corridor
Non-critical
Replaced during visit
3
Penthouse: 60 ft of 2-1/2 in. wet pipe along louver
wall, insulation missing in two places
Non-critical
Owner to repair. Open
5. Impairments
None left at the end of the visit. Fire department connection clear. Alarm monitoring company notified on and off
both days.
```

## cmms\_wo\_export\_2026-01-21.csv

[Open the file](inputs/cmms_wo_export_2026-01-21.csv) · CSV table, 8 KB

| wo\_number | status | priority | wo\_type | asset | location | description | est\_hours | assigned\_crew | crew\_size | requested\_by | due\_date | isolation\_required | notes | created\_on | created\_by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-0412 | APPR | P2 | PM-3YR | SWGR-A | B-12 Main Elec | 480V switchgear Bus A: clean, torque, insulation test, primary injection on mains and feeders. Install new trip unit on 52-MA (part on site). | 8 | Kedzie Power Testing | 4 | Facilities | 2026-02-28 | Utility Line 1 open; Bus A dead and grounded | Includes line side of 52-MA. 1 hr to open/test/ground ahead of the 8, 1 hr to unground/megger/close after. Insurer rec 25-07, closes with test report. | 2026-01-08 | auto-PM |
| 26-0413 | APPR | P2 | PM-3YR | SWGR-B | B-12 Main Elec | 480V switchgear Bus B: clean, torque, insulation test, primary injection on mains and feeders. | 8 | Kedzie Power Testing | 4 | Facilities | 2026-02-28 | Utility Line 2 open; Bus B dead and grounded | Includes line side of 52-MB. Same 1 hr each end as Bus A. Insurer rec 25-07. | 2026-01-13 | auto-PM |
| 26-0414 | APPR | P3 | PM-3YR | 52-T | B-12 Main Elec | Tie breaker 52-T and tie cubicle: routine service per 3-yr cycle. | 4 | Kedzie Power Testing | 4 | Facilities | 2026-12-31 | Bus A and Bus B both dead | Open and lock 52-MA and 52-MB. 1 hr in, 1 hr out on top of the 4. Utility not needed. | 2026-01-09 | auto-PM |
| 26-0415 | APPR | P2 | PM-3YR | TX-A | Vault A | Unit sub transformer TX-A: TTR, winding resistance, power factor, bushing clean. | 4 | Kedzie Power Testing | 2 | Facilities | 2026-02-28 | Utility Line 1 open | Runs alongside 26-0412. | 2026-01-13 | auto-PM |
| 26-0416 | APPR | P2 | PM-3YR | TX-B | Vault B | Unit sub transformer TX-B: TTR, winding resistance, power factor, bushing clean. | 4 | Kedzie Power Testing | 2 | Facilities | 2026-02-28 | Utility Line 2 open | Runs alongside 26-0413. | 2026-01-13 | auto-PM |
| 26-0417 | APPR | P2 | PM-1YR | ATS-LAB | B-14 Emerg Elec | ATS-LAB: contact inspection, torque, timing test. | 3 | Kedzie Power Testing | 2 | Facilities | 2026-03-31 | Normal and emergency sources both locked out | No bypass on this switch. Everything downstream is off for the full 3 hrs. | 2026-01-08 | auto-PM |
| 26-0418 | APPR | P2 | PM-1YR | ATS-CR | B-14 Emerg Elec | ATS-CR: contact inspection, torque, timing test. | 3 | Kedzie Power Testing | 2 | Facilities | 2026-03-31 | Normal and emergency sources both locked out | No bypass on this switch. Everything downstream is off for the full 3 hrs, cannot be broken up once contacts are pulled. | 2026-01-08 | auto-PM |
| 26-0419 | APPR | P2 | PM-1YR | SWGR/MCC/DP | Various | Infrared scan of switchgear, MCC-A, MCC-B and distribution panels, with written report. | 6 | Kedzie Power Testing | 2 | Risk / insurer | 2026-02-28 | Covers off | Insurer wants report on file with the shutdown package. | 2026-01-09 | auto-PM |
| 26-0420 | APPR | P2 | PM-1YR | EG-1 | Gen Yard | Generator annual service and load bank test. | 4 | Tri-County Engine &amp; Power | 2 | Facilities | 2026-03-15 | EG-1 in OFF for approx. 2 of the 4 hrs | Load bank is on their trailer. Budget 80 gal for the run. | 2026-01-13 | auto-PM |
| 26-0431 | APPR | P1 | REG | B-1 | B-03 Boiler Rm | Boiler B-1 annual internal: take off line, cool down, open, clean fireside and waterside. | 23 | Halsted Boiler &amp; Welding | 3 | Facilities | 2026-02-28 | B-1 off line and isolated | 18 hr natural cooldown before opening, no forced cooling. Then 5 hr open and clean. | 2026-01-09 | dwebb |
| 26-0432 | APPR | P1 | REG | B-1 | B-03 Boiler Rm | Boiler B-1 internal inspection by authorized inspector. | 2 | Authorized inspector | 1 | Facilities | 2026-02-28 | B-1 open, cool, lit | Operating certificate expires 2026-02-28. | 2026-01-06 | jortiz |
| 26-0433 | APPR | P1 | REG | B-1 | B-03 Boiler Rm | Boiler B-1 close up, fill and hydro, warm up, return to header. | 13 | Halsted Boiler &amp; Welding | 2 | Facilities | 2026-02-28 | B-1 off line until complete | 3 hr close/fill/hydro (city water needed), then 10 hr warm-up at the maker's rate on MCC-A power. Do not shorten. | 2026-01-08 | jortiz |
| 26-0434 | APPR | P2 | CM | HV-101 | B-03 Boiler Rm | Replace leaking B-1 steam header stop valve. Cut out, fit, weld in place. | 8 | Halsted Boiler &amp; Welding | 2 | Operations | 2026-02-28 | B-1 cold, header isolated at HV-103 | Field weld, hot work permit. Has to be finished before the inspector looks at the boiler. Welding machine and exhaust run off house power. | 2026-01-09 | dwebb |
| 26-0435 | APPR | P3 | PM-1YR | B-2 | B-03 Boiler Rm | Boiler B-2 flame safeguard and low-water cutoff test. | 2 | Operations | 1 | Facilities | 2026-03-31 | B-2 off line for the test | B-1 must be carrying the building. Needs MCC-B live. | 2026-01-05 | auto-PM |
| 26-0441 | APPR | P1 | CM | V-1 / Riser | B-02 Fire Pump Rm | Replace main sprinkler control valve V-1 and check valve at riser base. Drain down, replace, refill, main drain and flow test. | 8 | Cermak Fire Protection | 3 | Risk / insurer | 2026-02-28 | All sprinkler systems out for the 8 hrs | Finish test is run on the fire pump. Insurer rec 25-11, date is firm. | 2026-01-08 | opsdesk |
| 26-0442 | APPR | P2 | CAP | FACP-1 | 1st fl Security | Fire alarm panel cutover to new FACP, retest of all inputs and outputs. | 6 | Norwood Signal | 3 | Facilities | 2026-03-31 | Fire alarm out for the 6 hrs | Retest drops AHU-1 thru AHU-4 and sends all three elevators to recall, so both buses have to be live. Not during a lab run. | 2026-01-06 | dwebb |
| 26-0443 | APPR | P2 | CM | DCW-PRV | B-01 Water Rm | Replace domestic water main PRV station and house backflow preventer. Test and tag, flush. | 5 | Ashland Mechanical | 3 | Operations | 2026-04-30 | City water off to whole building | Fire service is separate tap, not affected. | 2026-01-09 | jortiz |
| 26-0451 | APPR | P2 | CM | PCWP-1 | B-05 Pump Rm | PCWP-1 mechanical seal replacement. | 4 | In-house mechanics | 2 | Operations | 2026-02-27 | PCWP-1 locked out |   | 2026-01-12 | dwebb |
| 26-0452 | APPR | P3 | CM | PCWP-2 | B-05 Pump Rm | PCWP-2 coupling replacement and laser alignment. | 3 | In-house mechanics | 2 | Operations | 2026-03-31 | PCWP-2 locked out |   | 2026-01-09 | opsdesk |
| 26-0453 | APPR | P2 | CM | AHU-1 | PH Mech | AHU-1 supply fan bearing replacement. | 5 | In-house mechanics | 2 | Operations | 2026-02-27 | AHU-1 locked out | Takes down air to Donor Center, lobby and 1st fl. Check vibration after restart. | 2026-01-08 | jortiz |
| 26-0454 | APPR | P2 | PM-6MO | AHU-4 | PH Mech | AHU-4 (lab) belts, prefilters, final filters. | 4 | In-house mechanics | 2 | Operations | 2026-02-27 | AHU-4 locked out | Lab air off. | 2026-01-12 | auto-PM |
| 26-0455 | APPR | P2 | PM-1YR | EL-1, EL-2 | Elevators | Passenger elevators: annual no-load test incl. Phase I recall from the fire alarm panel. | 4 | Wacker Elevator | 2 | Facilities | 2026-02-28 | One car at a time | Recall has to be proven off the panel that will be in service. | 2026-01-09 | auto-PM |
| 26-0461 | APPR | P2 | PM-4YR | UPS-1 | 3rd fl Data Rm | UPS-1 battery string replacement. UPS in maintenance bypass for duration. | 4 | IT / battery vendor | 2 | IT | 2026-02-28 | UPS-1 in bypass | No ride-through while in bypass, so utility power on ATS-CR and both buses live. | 2026-01-12 | auto-PM |
| 26-0462 | APPR | P3 | CM | BAS | Server | BAS server and controller firmware. No trends or alarms for duration. | 2 | BAS vendor (remote) | 1 | Operations | 2026-03-31 | None | Not during a lab run, with either bus out, or while a boiler is being brought up. | 2026-01-06 | jortiz |
| 26-0463 | APPR | P2 | PM-6MO | RO-1 | 4th fl | Lab RO system sanitize and rinse. | 3 | Water vendor | 1 | Testing Lab | 2026-02-28 | RO-1 off line | Needs city water and MCC-B. | 2026-01-05 | auto-PM |
| 26-0464 | WSCH | P3 | CAP | 1st fl corridor | 1st fl | Epoxy floor coating, dock-to-cold-storage corridor. | 6 | Ravenswood Floors | 3 | Distribution | 2026-06-30 | Corridor closed | No foot or cart traffic for 24 hrs after coating. 60F minimum. | 2026-01-13 | jortiz |
| 26-0465 | APPR | P1 | CAP | DP-4B | 4th fl | 4th floor lighting retrofit to LED. | 16 | In-house electricians | 2 | COO office | 2026-03-31 | DP-4B lighting circuits off | Two 8-hr shifts. Floor dark in work area. Not during a lab run. | 2026-01-05 | dwebb |
| 26-0471 | APPR | P2 | PM-3YR | MCC-A | B-12 Main Elec | MCC-A clean, torque, starter inspection. | 5 | In-house electricians | 2 | Facilities | 2026-02-28 | Bus A dead |   | 2026-01-05 | auto-PM |
| 26-0472 | APPR | P2 | PM-3YR | MCC-B | B-12 Main Elec | MCC-B clean, torque, starter inspection. | 5 | In-house electricians | 2 | Facilities | 2026-02-28 | Bus B dead |   | 2026-01-06 | auto-PM |
| 26-0473 | APPR | P3 | PM-3YR | DP-1A/2A/3A | Elec closets | Torque and clean distribution panels on Bus A. | 3 | In-house electricians | 2 | Facilities | 2026-03-31 | Bus A dead |   | 2026-01-06 | auto-PM |
| 26-0474 | APPR | P3 | PM-3YR | DP-2B thru 6B | Elec closets | Torque and clean distribution panels on Bus B. | 3 | In-house electricians | 2 | Facilities | 2026-03-31 | Bus B dead |   | 2026-01-09 | auto-PM |

… (more columns in the original file)

## equipment\_power\_sources\_rev7.xlsx

[Open the file](inputs/equipment_power_sources_rev7.xlsx) · Excel workbook, 10 KB

**Sheet: Equipment**

| Damen Center - Equipment power source schedule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rev 7, 2026-01-09. Read with one-line E-001. "Emergency" column is blank where the load is dropped on loss of normal. |   |   |   |   |   |   |   |
| Tag | Description | Location | Rating / load | Fed from | Emergency via | Serves | Remarks |
| TX-A | Unit substation transformer | Vault A | 2000 kVA | Utility Line 1 | - | Bus A | 12.47kV-480Y/277 |
| TX-B | Unit substation transformer | Vault B | 2000 kVA | Utility Line 2 | - | Bus B | 12.47kV-480Y/277 |
| FP-1 | Fire pump, electric | B-02 | 100 HP | TX-A secondary, ahead of 52-MA | - | All sprinkler and standpipe | Listed controller, no transfer switch |
| JP-1 | Jockey pump | B-02 | 3 HP | MCC-A | - | Fire main pressure |   |
| MCC-A | Motor control center | B-12 | - | Bus A | - | see below |   |
| MCC-B | Motor control center | B-12 | - | Bus B | - | see below |   |
| ATS-LS | Transfer switch, life safety | B-14 | 400 A | Bus A | EDP-1 | LS-1, FACP, egress lighting, security, dock doors | 90 kW measured peak (Jan 2026) |
| ATS-CR | Transfer switch, cold storage and critical | B-14 | 800 A | Bus B | EDP-1 | CR-1 thru CR-4 | 300 kW measured peak (Jan 2026) |
| ATS-LAB | Transfer switch, testing lab | B-14 | 600 A | Bus B | EDP-1 | LAB-1, LAB-2 | 190 kW measured peak (Jan 2026) |
| EG-1 | Diesel generator | Gen Yard | 800 kW | - | - | EDP-1 | See EG-1 tab |
| EDP-1 | Emergency distribution panel | B-14 | 1200 A | EG-1 | - | ATS-LS, ATS-CR, ATS-LAB | One spare 100A/3P breaker, position 7 |
| B-1 | Steam boiler, 350 BHP | B-03 | 75 HP aux total | MCC-A | - | Building heat, humidification | Aux: FD fan, burner, B1-FWP, controls |
| B-2 | Steam boiler, 350 BHP | B-03 | 75 HP aux total | MCC-B | - | Building heat, humidification | Aux: FD fan, burner, B2-FWP, controls |
| FWT-1 | Feedwater tank, common | B-03 | 1,900 gal | - | - | B-1, B-2 | City makeup. Holds about 3 hrs of winter firing with makeup shut |
| HWP-1 | Heating water pump | B-05 | 25 HP | MCC-A | - | Perimeter and reheat | 1 of 2 runs |
| HWP-2 | Heating water pump | B-05 | 25 HP | MCC-B | - | Perimeter and reheat | 1 of 2 runs |
| CND-1 | Condensate return unit | B-03 | 5 HP | MCC-A | - | Condensate | Duplex with CND-2 |
| CND-2 | Condensate return unit | B-03 | 5 HP | MCC-B | - | Condensate | Duplex with CND-1 |
| PCWP-1 | Process cooling water pump | B-05 | 40 HP, 52 FLA | MCC-A | - | PCW loop | 1 of 2 runs. 30 kW running |
| PCWP-2 | Process cooling water pump | B-05 | 40 HP, 52 FLA | MCC-B | - | PCW loop | 1 of 2 runs. 30 kW running. Lead pump |
| DC-1 | Dry cooler, 6 fans | Roof | 12 HP | CR-4 | ATS-CR | PCW loop |   |
| AHU-1 | Air handler | PH Mech | 40 HP | MCC-A | - | 1st fl: Donor Center, lobby, dock corridor, Rm 118 |   |
| AHU-2 | Air handler | PH Mech | 40 HP | MCC-B | - | 2nd fl: component lab, platelet room |   |
| AHU-3 | Air handler | PH Mech | 30 HP | MCC-A | - | 3rd, 5th, 6th fl offices |   |
| AHU-4 | Air handler, 100% OA | PH Mech | 50 HP | MCC-B | - | 4th fl: testing lab |   |
| EF-4 | Lab exhaust fans (2) | Roof | 20 HP | MCC-B | - | 4th fl | Interlocked with AHU-4 |
| CH-1 | Chiller | B-04 | 220 ton | Bus A | - | Summer cooling | Laid up Oct thru Apr |
| CT-1 | Cooling tower | Roof | 15 HP | MCC-A | - | CH-1 | Drained for winter |
| UH-PH1 thru 4 | Steam unit heaters | PH Mech | 1/4 HP ea | DP-6B | - | Penthouse |   |
| EL-1 | Passenger elevator | - | 30 HP | Bus A | - | B-6 |   |
| EL-2 | Passenger elevator | - | 30 HP | Bus A | - | B-6 |   |
| EL-3 | Freight elevator | - | 40 HP | Bus B | - | B-6 |   |
| WIF-1 | Walk-in plasma freezer, -30C | 1st fl cold | 24 kW | CR-1 | ATS-CR | Plasma | Condensing units water-cooled |
| WIF-2 | Walk-in plasma freezer, -30C | 1st fl cold | 24 kW | CR-1 | ATS-CR | Plasma | Condensing units water-cooled |
| WIF-3 | Walk-in plasma freezer, -30C | 1st fl cold | 18 kW | CR-2 | ATS-CR | Recovered plasma | Condensing units water-cooled |
| WIC-1 | Walk-in cooler, 1-6C | 1st fl cold | 9 kW | CR-1 | ATS-CR | Red cells, O | Condensing unit water-cooled |
| WIC-2 | Walk-in cooler, 1-6C | 1st fl cold | 9 kW | CR-1 | ATS-CR | Red cells, A/B/AB | Condensing unit water-cooled |
| WIC-3 | Walk-in cooler, 1-6C | 1st fl cold | 9 kW | CR-2 | ATS-CR | Quarantine | Condensing unit water-cooled |
| WIC-4 | Walk-in cooler, 1-6C | 1st fl cold | 7 kW | CR-2 | ATS-CR | Reagents | Condensing unit water-cooled |
| ULT-01 thru 14 | -80C upright freezers | Rm 226 | 1.1 kW ea | CR-3 | ATS-CR | Rare donor units, tissue | Air-cooled |
| PI-01 thru 09 | Platelet incubators/agitators | Rm 218 | 0.9 kW ea | CR-3 | ATS-CR | Platelets, 20-24C | Self-contained, air-cooled |
| CRAC-1 | Data room cooling | Rm 330 | 18 kW | CR-4 | ATS-CR | Data room | 100% duty |
| CRAC-2 | Data room cooling | Rm 330 | 18 kW, 35 A | DP-3A | - | Data room | Standby |
| UPS-1 | UPS 80 kVA | Rm 330 | 52 kW load | CR-4 | ATS-CR | Data room incl. blood inventory servers | 22 min at present load (Dec 2025) |
| CENT-01 thru 12 | Refrigerated centrifuges | Rm 214 | 4 kW ea | DP-2B | - | Component lab |   |
| ANL-01 thru 08 | Testing analyzers | Rm 402 | 6 kW ea | LAB-1 | ATS-LAB | Testing lab |   |
| RO-1 | Reagent water system | Rm 408 | 8 kW | MCC-B | - | Analyzers |   |
| DP-1A | Distribution panel | 1st fl | 96 A measured | Bus A | - | Donor Center, lobby, Rm 118 lights |   |
| DP-2A | Distribution panel | 2nd fl | 70 A measured | Bus A | - | 2nd fl offices, corridors |   |
| DP-3A | Distribution panel | 3rd fl | 140 A measured | Bus A | - | 3rd fl, CRAC-2 |   |
| DP-2B | Distribution panel | 2nd fl | 165 A measured | Bus B | - | Component lab |   |
| DP-3B | Distribution panel | 3rd fl | 38 A measured | Bus B | - | 3rd fl north |   |
| DP-4B | Distribution panel | 4th fl | 120 A measured | Bus B | - | 4th fl lighting and receptacles |   |
| DP-5B | Distribution panel | 5th fl | 88 A measured | Bus B | - | 5th fl |   |
| DP-6B | Distribution panel | 6th fl | 92 A measured | Bus B | - | 6th fl, penthouse |   |
| FACP-1 | Fire alarm panel | 1st fl Security | - | LS-1 | ATS-LS | Whole building | 24 hr battery |
| BAS | Building automation server and panels | Rm 330 | - | CR-4 | ATS-CR | - |   |

… (3 more rows in the original file)

**Sheet: EG-1**

| EG-1 data |   |
|---|---|
| 800 kW standby, 1000 kVA, 480Y/277. Belly tank. Reading by operations 2026-01-19 07:00. |   |
| Item | Value |
| Tank, gross | 2,000 gal |
| Gauge 2026-01-19 | 46% |
| Not usable, below pickup | 10% of gross |
| Maximum fill | 90% of gross |
| Hour meter | 611.4 |
| Last fill | 2025-06-11 |
| Load, % of 800 kW | Fuel, gal/hr |
| 10 | 12 |
| 25 | 18.6 |
| 50 | 30.9 |
| 75 | 44 |
| 100 | 58.2 |

## kedzie\_proposal\_KPT-26-0038.pdf

[Open the file](inputs/kedzie_proposal_KPT-26-0038.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Kedzie Power Testing
3318 S. Kedzie Ave., Chicago, IL 60623
KPT-26-0038  Damen Center
Page 1
January 19, 2026
Julia Ortiz, Director of Facilities & Engineering
Marquette Blood & Tissue Alliance, Damen Center
Re: Presidents' Day weekend electrical maintenance, scope and dates
Julia, below is what we are bringing, how long each piece takes and the dates we can work with. Dwight has had
these numbers since last week and his draft is built on them.
1. Crew
One crew of six, on your site as needed from Saturday, February 14 at 06:00 to Monday, February 16 at 18:00. It is
the only crew we have that weekend. The six can split, so a four-person job and a two-person job can run at the
same time. Our next open long weekend is Memorial Day, May 23 to 25.
2. Scope and durations
Item
Work
People
Hours
Needs
A
Bus A switchgear, incl. new trip unit for 52-MA
4
8
Line 1 open, Bus A dead
B
Bus B switchgear
4
8
Line 2 open, Bus B dead
C
Transformer TX-A
2
4
Line 1 open. With item A
D
Transformer TX-B
2
4
Line 2 open. With item B
E
Tie breaker 52-T and tie cubicle: new close coil
and latch assembly, contacts, cubicle stabs
4
4
Both buses dead. 52-MA and 52-MB
locked open is enough, the utility is not
involved
F
ATS-LAB
2
3
Both sources out
G
ATS-CR
2
3
Both sources out
H
Infrared scan and report
2
6
Covers off. Scan crew is with you that
weekend, or free Jan 27, 28, 29 and Feb
3, 4, 5, 07:00 to 15:00
For A, B and E add one hour ahead for opening, testing dead and grounding, and one hour after for removing
grounds, meggering and closing. For A and B the hour after is the hour of the utility's return visit. The four-person
group is tied up for those hours too. Items F and G can be done inside any of the outages.
Item E is in our price and the parts are on our shelf. It is not in the draft schedule.
3. Utility switching appointments
The utility opens and closes Line 1 and Line 2 at the pole. They offered these appointments, each one hour, one line
per appointment, four appointments in all. The line is off from the start of the first appointment to the end of the
second.
Sat Feb 14
Sun Feb 15
Mon Feb 16
06:00
06:00
04:00
16:00
16:00
14:00
Held now in your name: Line 1 Sunday 06:00 and 16:00, Line 2 Monday 04:00 and 14:00. Nobody else has asked
for the Saturday times yet. Changes have to reach their outage desk by 16:00 on Friday, January 30. After that
what is held is what you get.

--- page 2 of 3 ---
Kedzie Power Testing
3318 S. Kedzie Ave., Chicago, IL 60623
KPT-26-0038  Damen Center
Page 2
4. Temporary power
We will lend one portable panel and 200 feet of 100 A, 480 V three-phase cable at no charge. It would come off the
spare breaker in EDP-1. Your electricians make the connections.
Keoni Barnes
Project Manager

--- page 3 of 3 ---
Kedzie Power Testing
3318 S. Kedzie Ave., Chicago, IL 60623
KPT-26-0038  Damen Center
Page 3
Attachment 1. Breaker test results, October 2023 (our report KPT-23-0612)
As left. 480 V drawout power circuit breakers, 125 Vdc control.
Breaker
Contact resistance A /
B / C, micro-ohm
Insulation,
megohm,
lowest
Close coil
minimum
pickup, Vdc
Trip unit
Result
52-MA
41 / 43 / 42
4,100
88
Long-time slow,
14% over band
Serviceable. Replace
trip unit
52-MB
44 / 42 / 45
3,800
86
In band
Pass
52-T
58 / 61 / 139
2,200
119
In band
Fail. Limits: 100 Vdc
pickup, 50% spread
between poles
F-A1
38 / 39 / 38
5,000
n/a
In band
Pass
F-A2
40 / 38 / 39
4,700
n/a
In band
Pass
F-A3
37 / 39 / 41
5,200
n/a
In band
Pass
F-A4
42 / 40 / 41
4,900
n/a
In band
Pass
F-B1
39 / 40 / 38
5,100
n/a
In band
Pass
F-B2
41 / 43 / 40
4,400
n/a
In band
Pass
F-B3
38 / 38 / 40
5,000
n/a
In band
Pass
F-B4
45 / 41 / 43
4,200
n/a
In band
Pass
Remarks, October 2023. Transformer oil tests normal on both units. 52-MA will trip late on overload, replace within
the next cycle. 52-T tested with the breaker withdrawn; it should not be counted on to close under load until the
close coil, latch and C-pole contacts are replaced and the cubicle stabs are checked, which cannot be done with
either bus alive.
```

## shutdown\_schedule\_DRAFT\_rev2.xlsx

[Open the file](inputs/shutdown_schedule_DRAFT_rev2.xlsx) · Excel workbook, 11 KB

**Sheet: Schedule**

| Damen Center - Presidents' Day shutdown schedule - DRAFT Rev 2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| D. Webb 2026-01-20. Window Fri 2/13 18:00 to Tue 2/17 05:00 |   |   |   |   |   |   |   |
| WO | Work | Start | End | Hrs | Pri | Crew | Remarks |
| 26-0431 | B-1 off line, cool down, open and clean | 2026-02-13 18:00 | 2026-02-14 17:00 | 23 | P1 | Halsted |   |
| 26-0443 | Domestic water PRV and backflow | 2026-02-14 06:00 | 2026-02-14 11:00 | 5 | P2 | Ashland | Nobody in but Donor Center, they can use bottled |
| 26-0452 | PCWP-2 coupling | 2026-02-14 08:00 | 2026-02-14 11:00 | 3 | P3 | In-house mech |   |
| 26-0434 | B-1 header valve weld | 2026-02-15 02:00 | 2026-02-15 10:00 | 8 | P2 | Halsted | After lab crew is clear of the dock |
| 26-0412 | Bus A | 2026-02-15 06:00 | 2026-02-15 17:00 | 11 | P2 | Kedzie | Line 1 slots held Sun 06:00 / Sun 16:00. Donor Center is done by then |
| 26-0415 | TX-A | 2026-02-15 07:00 | 2026-02-15 11:00 | 4 | P2 | Kedzie |   |
| 26-0441 | Sprinkler valve V-1 | 2026-02-15 06:00 | 2026-02-15 14:00 | 8 | P1 | Cermak | 8 hrs, under 10, no fire watch |
| 26-0442 | Fire alarm cutover | 2026-02-15 08:00 | 2026-02-15 14:00 | 6 | P2 | Norwood | Same day as sprinkler so it is one impairment notice |
| 26-0471 | MCC-A | 2026-02-15 07:00 | 2026-02-15 12:00 | 5 | P2 | In-house elec |   |
| 26-0473 | DP-1A/2A/3A | 2026-02-15 12:00 | 2026-02-15 15:00 | 3 | P3 | In-house elec |   |
| 26-0453 | AHU-1 bearings | 2026-02-15 07:00 | 2026-02-15 12:00 | 5 | P2 | In-house mech |   |
| 26-0419 | Infrared scan | 2026-02-15 09:00 | 2026-02-15 15:00 | 6 | P2 | Kedzie | Covers are off anyway, saves a trip |
| 26-0461 | UPS-1 batteries | 2026-02-15 12:00 | 2026-02-15 16:00 | 4 | P2 | IT |   |
| 26-0464 | Epoxy corridor | 2026-02-15 10:00 | 2026-02-15 16:00 | 6 | P3 | Ravenswood | Cures over the holiday |
| 26-0432 | B-1 inspection | 2026-02-15 11:00 | 2026-02-15 13:00 | 2 | P1 | Inspector | Confirmed |
| 26-0433 | B-1 close, fill, warm up | 2026-02-15 13:00 | 2026-02-16 02:00 | 13 | P1 | Halsted | On line before Bus B goes |
| 26-0463 | RO sanitize | 2026-02-15 14:00 | 2026-02-15 17:00 | 3 | P2 | Water vendor |   |
| 26-0462 | BAS firmware | 2026-02-15 17:00 | 2026-02-15 19:00 | 2 | P3 | BAS vendor |   |
| 26-0413 | Bus B | 2026-02-16 04:00 | 2026-02-16 15:00 | 11 | P2 | Kedzie | Line 2 slots held Mon 04:00 / Mon 14:00 |
| 26-0416 | TX-B | 2026-02-16 05:00 | 2026-02-16 09:00 | 4 | P2 | Kedzie |   |
| 26-0417 | ATS-LAB | 2026-02-16 09:00 | 2026-02-16 12:00 | 3 | P2 | Kedzie |   |
| 26-0418 | ATS-CR | 2026-02-16 12:00 | 2026-02-16 15:00 | 3 | P2 | Kedzie | Doors stay shut |
| 26-0451 | PCWP-1 seal | 2026-02-16 05:00 | 2026-02-16 09:00 | 4 | P2 | In-house mech |   |
| 26-0454 | AHU-4 belts and filters | 2026-02-16 09:00 | 2026-02-16 13:00 | 4 | P2 | In-house mech |   |
| 26-0472 | MCC-B | 2026-02-16 05:00 | 2026-02-16 10:00 | 5 | P2 | In-house elec |   |
| 26-0474 | DP-2B thru 6B | 2026-02-16 10:00 | 2026-02-16 13:00 | 3 | P3 | In-house elec |   |
| 26-0465 | 4th fl LED, first shift | 2026-02-16 05:00 | 2026-02-16 13:00 | 8 | P1 | In-house elec | P1. Second shift the following weekend |
| 26-0455 | EL-1, EL-2 | 2026-02-16 08:00 | 2026-02-16 12:00 | 4 | P2 | Wacker |   |
| 26-0420 | EG-1 service and load bank | 2026-02-16 15:00 | 2026-02-16 19:00 | 4 | P2 | Tri-County | Last, so we are not down a generator while we need it |
| 26-0435 | B-2 safeguards | 2026-02-16 15:00 | 2026-02-16 17:00 | 2 | P3 | Operations |   |
| 26-0414 | Tie breaker 52-T |   |   |   | P3 | Kedzie | NOT IN. P3, due Dec. No room once Donor Center stays Sat. Roll to next long weekend |

**Sheet: Bars**

| Draft Rev 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   | Fri 02/13 |   |   |   |   |   | Sat 02/14 |   |   |   |   |   |   |   |
|   |   | 18 | 19 | 20 | 21 | 22 | 23 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 26-0431 | B-1 off line, cool down, open and clean |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0443 | Domestic water PRV and backflow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0452 | PCWP-2 coupling |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0434 | B-1 header valve weld |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0412 | Bus A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0415 | TX-A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0441 | Sprinkler valve V-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0442 | Fire alarm cutover |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0471 | MCC-A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0473 | DP-1A/2A/3A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0453 | AHU-1 bearings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0419 | Infrared scan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0461 | UPS-1 batteries |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0464 | Epoxy corridor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0432 | B-1 inspection |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0433 | B-1 close, fill, warm up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0463 | RO sanitize |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0462 | BAS firmware |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0413 | Bus B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0416 | TX-B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0417 | ATS-LAB |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0418 | ATS-CR |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0451 | PCWP-1 seal |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0454 | AHU-4 belts and filters |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0472 | MCC-B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0474 | DP-2B thru 6B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0465 | 4th fl LED, first shift |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0455 | EL-1, EL-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0420 | EG-1 service and load bank |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0435 | B-2 safeguards |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0414 | Tie breaker 52-T |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Notes**

- Notes, DW
- Everything is clear by Mon 19:00, ten hours in hand.
- Donor Center keeps its Saturday.
- Heat: B-2 carries while B-1 is open. B-1 is back before Bus B goes, so we are never without a boiler.
- Cold storage is on the generator the whole time. No issue.
- Generator: tank was at 46% Monday. We burned about 310 gal in the Nov 2024 outage so there is plenty.
- Weather: we had the heat off 8 hours in Nov 2024 and nothing got near freezing. Will monitor the forecast.
- Insurer items all in: 25-07, 25-11.
- Utility slots are held, not confirmed. Can still be moved, see Kedzie letter.

## trades\_dates\_and\_power\_requests.eml

[Open the file](inputs/trades_dates_and_power_requests.eml) · email, 3 KB

```
From: Dwight Webb <dwebb@marquetteblood.org>
To: Julia Ortiz <jortiz@marquetteblood.org>
Date: Wed, 21 Jan 2026 16:52:10 -0600
Subject: Fwd: Presidents' Day - everybody's dates, and the asks for power

Julia,

Here is everything I have from the trades pasted into one, so whoever takes
this over has it. The asks for temporary power are at the bottom. I have not
answered any of those.

Dwight

-------- Halsted Boiler & Welding, Tue 1/20 --------
Cleaning crew and the welding crew are separate people. Both are yours from
Sat 2/14 10:00 right through Monday. Cleaning crew does the close-up and
warm-up, we swap a man in overnight for the warm-up so nobody goes over.
The inspector has given us Sunday 2/15, 11:00 to 13:00. That is his only
opening until March 9. He wants to see the new header weld done when he is
there, and he wants house lights on in the boiler room. We hydro after he
leaves. Cleaning can go on next to the welders or not, no matter to us.

-------- Cermak Fire Protection, Mon 1/19 --------
V-1 and the check valve are in our shop. We can do Sunday 2/15 any time
from 06:00, must be off site by 23:00. Saturday and Monday crews are
committed elsewhere. If it is not that Sunday we are into March.
Need the pump for the flow test at the end.

-------- Norwood Signal, Tue 1/20 --------
Good for Sunday 2/15 08:00 through Monday 2/16 06:00, pick your six hours.

-------- Wacker Elevator, Fri 1/16 --------
Monday 2/16 between 08:00 and 16:00. City witness not required for the
no-load test.

-------- Ashland Mechanical, Fri 1/16 --------
Saturday or Sunday, any hour, we have two crews.

-------- Tri-County Engine & Power, Tue 1/20 --------
For EG-1 we have Wed 2/4 08:00-14:00, Fri 2/13 18:00-23:00, or
Mon 2/16 15:00-21:00. Let us know by the 30th.

-------- Lakefront Fuel, Tue 1/20 --------
Deliveries Monday to Friday, before 14:00, three business days' notice.
Closed Sat/Sun and Presidents' Day. Earliest after the holiday is Tue 2/17.

-------- Water vendor (RO) --------
Sunday 2/15, 08:00 to 20:00.

-------- UPS battery vendor, via Isabella --------
Sat 2/14 16:00 through Sun 2/15 20:00.

-------- Ravenswood Floors --------
Any day. Product sheet says 24 hours no traffic, 60F and up.

======== ASKS FOR GENERATOR POWER ========

From: Bobby Carroll, Fleet
When Bus A is down the South lot pedestals are dead. I have coaches out
there in February with block heaters and water tanks. 48 amps for all eight.
I need that whenever the lot is off, all weekend. Last time the fleet got
forgotten.

From: Isabella Bryant, IT
CRAC-2 has no generator behind it. 35 amps. I would like it on temp power
any time the building is on generator. If the data room overheats it takes
the blood inventory system with it.

From: Barbara Gibson, Donor Services
Can't you just run the Donor Center off the generator on Saturday if you
need the power off? We have 62 people booked for Give From the Heart and I
am not calling 62 people to cancel on Valentine's Day. Please leave my
Saturday alone.
```

## weekend\_ops\_calendar.xlsx

[Open the file](inputs/weekend_ops_calendar.xlsx) · Excel workbook, 8 KB

**Sheet: Departments**

| Presidents' Day weekend operations calendar, Fri Feb 13 - Tue Feb 17, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Collected by Facilities from department heads, last update 2026-01-20 |   |   |   |   |   |   |
| Department | Contact | Fri Feb 13 | Sat Feb 14 | Sun Feb 15 | Mon Feb 16 | Needs / remarks |
| Testing Lab (4th fl) | P. Jacobs | Run 20:00 - 04:00 Sat | Run 20:00 - 04:00 Sun | No run | Run 20:00 - 04:00 Tue | 4th fl air, lab power, RO, city water and lights must be up for the run. After any loss of air or lab power the room has to be stable and analyzers requalified, 4 hrs, before a run can start. RO and city water also needed for those 4 hrs. Partner lab in Milwaukee will take one night of samples if … |
| Component Lab (2nd fl) | P. Jacobs | 14:00 - 22:00 | 14:00 - 22:00 | Closed | 16:00 - 24:00 | Centrifuges and 2nd fl air. Whole blood from mobiles has to be spun same shift. |
| Distribution (1st fl, dock) | Distribution desk | 24 hr | 24 hr | 24 hr | 24 hr | Hospital orders around the clock. Only route from cold storage to the dock is the 1st fl corridor. |
| Donor Center (1st fl) | B. Gibson | Closes 16:00 | Open 09:00 - 15:00, set-up from 08:00. "Give From the Heart" drive. 62 booked, whole blood only | Closed | Closed | Phones and registration back Tue 07:00. |
| Mobile collections | B. Gibson | 3 sites | 4 sites | 1 site | 4 sites | See Mobile units tab |
| Cold storage | Distribution desk | 24 hr | 24 hr | 24 hr | 24 hr | See QA conditions |
| IT / data room (3rd fl) | I. Bryant | Normal | Normal | Backup job 22:00 - 02:00 Mon, no power work on UPS | Normal | Blood inventory system runs 24/7. Hospitals order through it. |
| Offices (3, 5, 6) | - | Normal to 18:00 | Empty | Empty | Holiday, closed | Back Tue 07:00 |

**Sheet: Mobile units**

| Bloodmobile assignments, Feb 13 - 16 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Unit | Beds | Donors/hr | Fri | Sat | Sun | Mon | Status | Remarks |
| BM-1 | 6 | 6 | Oak Park | Naperville 08:00-14:00 | Off | Aurora | Ready |   |
| BM-2 | 6 | 6 | Out | Out | Out | Out | In shop | Reefer compressor, parts mid-March |
| BM-3 | 6 | 6 | Joliet | Evanston 09:00-15:00 | Cicero 08:00-13:00 | Joliet | Ready |   |
| BM-4 | 6 | 6 | Off | - | Off | Off | Ready | Generator serviced 2026-01-08 |
| BM-5 | 6 | 6 | Off | Spare for Naperville / Evanston | Off | Waukegan | Ready |   |
| BM-6 | 4 | 4 | Skokie | Berwyn 10:00-15:00 | Off | Off | Ready | Short coach |
| BM-7 | 6 | 6 | Off | - | Off | Elgin | Ready | Back from annual 2026-01-16 |
| BM-8 | 6 | 6 | Off | Hammond 09:00-14:00 | Off | Off | Ready |   |
| Units are self-contained on their own generators and heat. Donor Center staff are cross-trained on the coaches. Drivers on call Sat: 3. |   |   |   |   |   |   |   |   |

**Sheet: Sat bookings**

| Donor Center bookings, Sat Feb 14 (as of 2026-01-20) |   |
|---|---|
| Start | Booked |
| 09:00 | 6 |
| 09:30 | 5 |
| 10:00 | 6 |
| 10:30 | 6 |
| 11:00 | 5 |
| 11:30 | 4 |
| 12:00 | 5 |
| 12:30 | 5 |
| 13:00 | 6 |
| 13:30 | 5 |
| 14:00 | 5 |
| 14:30 | 4 |
| Total | 62 |
