# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ISFSI-OP-07\_Rev12\_Storage\_Cask\_Heat\_Removal\_System\_Surveillance.docx

[Open the file](output/ISFSI-OP-07_Rev12_Storage_Cask_Heat_Removal_System_Surveillance.docx) · Word document, 261 KB

Willamette Northern Electric Company  
Halvorsen Point ISFSI

ISFSI-OP-07

**Storage Cask Heat Removal System Surveillance**

| **Revision**       | 12            |
|--------------------|---------------|
| **Level of use**   | Reference use |
| **Effective date** |               |

|                             | **Name**  | **Signature** | **Date** |
|-----------------------------|-----------|---------------|----------|
| **Prepared**                | N. Mendez |               |          |
| **Reviewed**                |           |               |          |
| **Approved, ISFSI Manager** |           |               |          |

**Revision summary.** Full rewrite. Change bars are not used.

| **Main change**                                                                                                  | **Reason**                                                                                                    |
|------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Daily surveillance is by CTMS temperature reading (8.1). Visual inspection (8.2) is the backup.                  | Amendment 9 allows method b of SR 3.1.2.1. CTMS commissioned August 2026.                                     |
| Attachment 1 gives a LIMIT and two alert values for each fuel cask.                                              | HP-M-041 Rev 1. Values are read directly, with uncertainty already allowed for.                               |
| SC-27 and SC-28 are out of the daily surveillance. They stay in the snow and severe event inspections.           | GTCC casks are not subject to LCO 3.1.2. C-1999-03 and C-2009-02 cover all casks.                             |
| New sections for an alert (8.3) and a reading over the LIMIT (8.4). Rules added for restoring OPERABILITY (8.6). | Amendment 9 Bases and HP-M-041 section 8. After a high reading, clear vents alone do not restore OPERABILITY. |
| The RP Technician is called first for blocked vents. Work at the vents is on RWP 26-007.                         | Up to 60 minutes to arrive off hours. RWP 26-003 does not cover vent clearing.                                |
| The visual data sheet is in walking order. A new LCO 3.1.2 record holds the clock times.                         | Crew requests, September 2026.                                                                                |
| C-1999-03, C-2009-02 and C-2014-06 are kept.                                                                     | No commitment is changed or removed.                                                                          |

#### Purpose

This procedure verifies that the Heat Removal System of each fuel cask is OPERABLE, as required by Technical Specification SR 3.1.2.1 (Amendment 9). It also gives the actions for alerts, high readings, blocked vents, snow and severe natural events.

#### Scope

**Covered.** The daily surveillance of the 26 fuel casks, SC-01 to SC-26, and the LCO 3.1.2 actions. Snow and severe event inspections cover all 28 casks.

**Not covered.** SC-27 and SC-28 hold GTCC waste. They are not subject to LCO 3.1.2 and are not in the daily surveillance. Their monthly walkdown, and the monthly walkdown of cask concrete, lids and coatings, is in ISFSI-OP-09. Supplemental cooling is in ISFSI-MP-03.

#### References

**Implementing references**

- Technical Specifications, Amendment 9: LCO 3.1.2, SR 3.0.2, SR 3.0.3

- ISFSI-OP-01, Shift Operations and Notifications (all phone numbers)

- ISFSI-OP-09, Monthly ISFSI Walkdown. ISFSI-MP-03, Supplemental Cooling of a Storage Cask

- AP-110, Quality Records. AP-115, Condition Reports

- RWP 26-003, ISFSI routine inspection and rounds. RWP 26-007, Cask vent clearing

**Developmental references**

- HP-M-041 Rev 1, Surveillance Limits and Alert Levels for the Cask Temperature Monitoring System

- HP-REG-01 Rev 14, Storage Cask Register. HP-N-017 Rev 3, decay heats

- VM-CTMS-01 Rev 0, CTMS Operator Guide. Survey HPS-26-118

- ISFSI Safety Analysis Report, sections 4.4 and 8.2. 10 CFR 72.75

**Commitments**

| **Number** | **Commitment**                                                                                                                                             | **Steps**             |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| C-1999-03  | Inspect the vents of all casks within 24 hours after a severe natural event (SAR 8.2)                                                                      | 8.9.2                 |
| C-2009-02  | Inspect inlet vents every 8 hours while snow or ice on the pad is 4 in. or deeper (response to 12/2008 storm)                                              | 8.8.2, 8.8.4, 8.8.6   |
| C-2014-06  | The ISFSI Shift Supervisor reviews the completed data sheet before the end of the shift in which the surveillance was done (response to violation 2014-01) | 8.1.22, 8.2.9, 8.6.11 |

#### Definitions

**Blockage:** snow, ice, leaves, nests, sheeting, ash, standing water or other material that covers any part of a vent opening.

**Confirming reading:** a DELTA-T reading taken at least 2 hours after the last vent is cleared, with a reading time between 2000 and 1000.

**CTMS:** Cask Temperature Monitoring System. Its workstation is WS-1 at the Operations Desk.

**DELTA-T:** average outlet air temperature minus average ambient temperature, in °F, as shown on the CTMS screen.

**Fuel cask:** any of SC-01 to SC-26. **GTCC cask:** SC-27 or SC-28 (greater-than-class-C waste).

**LIMIT, LOW ALERT, HIGH ALERT:** the values printed for each fuel cask on Attachment 1.

**Reading time:** the LAST SCAN time on the DAILY REPORT.

**VALID, INVALID:** the cask status shown by the CTMS. VALID needs at least three outlet channels and one ambient channel with flag G.

#### Responsibilities

**ISFSI Specialist:** takes readings, inspects and clears vents, and completes the data sheets. Performs every step that does not name someone else.

**ISFSI Shift Supervisor:** authorizes the work, declares LCO entry and exit, keeps the LCO clocks, makes notifications and reviews the data sheets.

**ISFSI Duty Engineer:** evaluates alerts and high readings, and advises on OPERABILITY.

**RP Technician:** covers all work at the vents and surveys debris.

**Licensing:** determines whether an event is reportable under 10 CFR 72.75.

**Instrument group:** corrects CTMS faults and keeps the CTMS calibrated.

#### Precautions and Limitations

1.  SR 3.1.2.1 is due every 24 hours for each fuel cask, measured from its previous surveillance by either method. The extension to 30 hours (SR 3.0.2) is for occasional use and not for routine scheduling. **\[TS\]**

2.  A reading taken between 1000 and 2000 shall not be used to meet SR 3.1.2.1. The outlet temperature lags the ambient temperature, so the reading is low. A reading over the LIMIT in those hours still counts as over the LIMIT. **\[TS\]**

3.  The alert values apply only to readings taken between 0300 and 0600.

4.  The LIMIT values are good up to October 1, 2028, and shall be recalculated before that date.

5.  LCO 3.1.2 Completion Times start when the reading was taken or the blockage was seen, not when it was confirmed or reported. Each cask has its own clock. On the day local time changes, count elapsed hours. **\[TS\]**

6.  The area within 1 m of the inlet vents is a Radiation Area. The September 2026 survey found up to 8.9 mrem/h at 30 cm from an inlet vent.

7.  Nobody climbs on a cask. Work at an outlet vent is done from man-lift ML-2.

8.  WS-1 runs on battery for about 2 hours after site power is lost.

#### Prerequisites

9.  The ISFSI Shift Supervisor has authorized the surveillance.

10. **Temperature reading:** the CTMS calibration is in date. The due date is on the sticker on the data logger cabinet. The installed calibration is due February 12, 2028.

11. **Visual inspection:** binoculars, spotlight, flashlight and Attachment 2 are at hand.

12. **On the pad:** each person is signed in on the RWP and wears a TLD and an electronic dosimeter.

|                      | **RWP 26-003**                                           | **RWP 26-007**                                                         |
|----------------------|----------------------------------------------------------|------------------------------------------------------------------------|
| **Use for**          | Walking the aisles and visual inspection from the ground | Removing debris or snow from vents or screens, and work from the lift  |
| **RP coverage**      | None. Sign in on the RWP                                 | RP Technician present for the whole job                                |
| **Dosimeter alarms** | 5 mrem dose, 15 mrem/h dose rate                         | 10 mrem dose, 40 mrem/h dose rate                                      |
| **Distance**         | In the aisle, no closer than 1 m to an inlet vent        | At the side of the vent, hands outside the opening, long-handled tools |
| **Gloves**           | None                                                     | Leather or work gloves                                                 |

13. **Work from ML-2:** two qualified people are present, one in the basket with a harness and one on the ground. The wind is 25 mph or less. The pad is free of snow and ice.

#### Instructions

| **What you have**                                              | **Go to** |
|----------------------------------------------------------------|-----------|
| Daily reading, 0400                                            | 8.1       |
| CTMS not usable, or a cask marked INV                          | 8.2       |
| A cask marked LOW or HIGH                                      | 8.3       |
| A cask marked OVER                                             | 8.4       |
| A blocked vent                                                 | 8.5       |
| A cask in Condition A, vents cleared or found clear            | 8.6       |
| The 8-hour clock is running out                                | 8.7       |
| Snow or ice on the pad, 4 in. or deeper                        | 8.8       |
| Earthquake, ash, high wind, flood, tornado or lightning strike | 8.9       |

##### Daily Temperature Reading

1.  Log on to WS-1 with the station account.

2.  Record the date and the CTMS calibration due date on Attachment 1.

3.  **\[TS\]** **IF** the calibration due date has passed, **THEN** write "CTMS not usable" under Remarks on Attachment 1, sign it, and GO TO 8.2 for all 26 fuel casks.

4.  **WHEN** it is 0400, **THEN** press **F3** and wait about 10 seconds for the DAILY REPORT.

**NOTE:** DEGRADED means that a junction box is not responding. Casks that still show VALID can be used.

5.  Check that the report can be used:

    1.  SYSTEM STATUS is NORMAL or DEGRADED.

    2.  LAST SCAN is within 15 minutes of the present time.

6.  **IF** the screen is frozen **OR** a check in 8.1.5 fails, **THEN** restart the CTMS program once:

    1.  Close the CTMS program.

    2.  Wait 1 minute.

    3.  Open it again from the desktop.

    4.  Repeat 8.1.4 and 8.1.5.

    5.  Record the restart under Remarks on Attachment 1.

**NOTE:** If the data logger itself has been restarted, its averages take 35 minutes to fill. A restart of the CTMS program does not affect them.

7.  **IF** one restart does not give a usable report, **THEN** leave the system as it is and call the instrument group (ISFSI-OP-01).

**CAUTION:** The walk of the 26 fuel casks takes about 50 minutes. A start after 0500 runs past turnover at 0600.

8.  **\[TS\]** **IF** there is no usable report by 0500, **THEN** write "CTMS not usable" under Remarks on Attachment 1, sign it, and GO TO 8.2 for all 26 fuel casks.

9.  Press **F9** to print the report.

10. **IF** printer P-1 is not available, **THEN** read the values from the DAILY REPORT screen.

11. Record on Attachment 1:

    1.  SYSTEM STATUS

    2.  LAST SCAN time, as the reading time

    3.  temperature and flag of TE-AMB-1 and TE-AMB-2

12. **\[TS\]** Mark the box on Attachment 1 that matches the reading time.

13. **\[TS\]** **IF** the reading time is between 1000 and 2000, **THEN** tell the ISFSI Shift Supervisor that SR 3.1.2.1 is still due.

**CAUTION:** The CTMS does not compare the two ambient channels with each other. Casks can show VALID while the ambient channels disagree and every DELTA-T is wrong.

14. **\[TS\]** **IF** both ambient channels have flag G, **THEN** subtract the lower temperature from the higher and record the difference on Attachment 1.

15. **IF** only one or neither ambient channel has flag G, **THEN** write N/A for the difference on Attachment 1.

16. **\[TS\]** **IF** the difference is more than 5.0 °F, **THEN**:

    1.  Circle INV for all 26 fuel casks on Attachment 1 and sign it.

    2.  Call the instrument group (ISFSI-OP-01).

    3.  GO TO 8.2 for all 26 fuel casks.

17. **\[TS\]** Record the DELTA-T of each fuel cask on Attachment 1. Write ---- for a cask that shows INVALID.

**NOTE:** The LIMIT on Attachment 1 already allows for measurement uncertainty. DELTA-T is compared exactly as the CTMS shows it. HIGH and LOW are used only for a reading time between 0300 and 0600.

18. **\[TS\]** Compare each DELTA-T with the values in its row, and circle the result on Attachment 1:

    1.  **INV:** the cask shows INVALID.

    2.  **OVER:** DELTA-T is above the LIMIT.

    3.  **HIGH:** DELTA-T is at or above the HIGH ALERT, but not above the LIMIT.

    4.  **LOW:** DELTA-T is at or below the LOW ALERT.

    5.  **OK:** none of these.

19. **IF** any cask is OVER, **THEN** tell the ISFSI Shift Supervisor at once the cask number, DELTA-T and reading time.

20. **IF** any cask is LOW **OR** HIGH, **THEN** add 4 hours to the reading time and record it on Attachment 1 as the "inspect by" time.

21. Sign Attachment 1. Give it to the ISFSI Shift Supervisor with the printed report.

**NOTE:** The review does not hold up 8.1.23.

22. **\[C-2014-06\]** **ISFSI Shift Supervisor:** Review and sign Attachment 1 before the end of the shift.

23. Take each cask that is not OK to its section, in this order:

    1.  OVER: GO TO 8.4.

    2.  INV: GO TO 8.2 for that cask only.

    3.  LOW or HIGH: GO TO 8.3.

##### Visual Inspection

24. On a new copy of Attachment 2, record the date and mark the reason and the casks to inspect:

    1.  **CTMS not usable:** all eight vents of the 26 fuel casks.

    2.  **INV, LOW, HIGH or OVER:** all eight vents of that cask only.

    3.  **Snow or ice:** the four inlet vents of all 28 casks. Record the depth, and the next inspection time (now plus 8 hours).

    4.  **Severe event:** all eight vents of all 28 casks. Record the type, date and time of the event.

25. Sign in on RWP 26-003. Check that the dosimeter alarms are 5 mrem and 15 mrem/h.

26. Record the start time on Attachment 2 and enter the pad through Gate 1.

**NOTE:** Outlet vents can be inspected at night from the aisle with the spotlight and binoculars. Usual finds are maple leaves in October and November, cottonwood fluff in late May and June, and wasp nests in the outlets in summer. Attachment 4 shows the route and how to judge blocked area.

**CAUTION:** The area within 1 m of an inlet vent is a Radiation Area. RWP 26-003 does not allow anyone closer than 1 m.

27. **\[TS\]** Look at each vent called for in 8.2.1, cask by cask in the order on Attachment 2. Record on Attachment 2:

    1.  INLET area blocked, as a percentage of the total. Write 0 for clear.

    2.  OUTLET area blocked, as a percentage of the total. Write N/A in an inlet-only inspection.

    3.  the time seen, and your initials

28. Call the ISFSI Shift Supervisor from the pad at once, with the cask number, the vents and the time seen:

    1.  **Snow or ice inspection:** for each cask with more than 50% of the inlet area blocked

    2.  **Any other inspection:** for each blocked vent

**NOTE:** The ISFSI Shift Supervisor starts 8.5 on this call. The RP Technician is called out while the walk goes on.

29. Continue until every cask marked in 8.2.1 is done.

30. Record the finish time and sign Attachment 2. Give it to the ISFSI Shift Supervisor.

**NOTE:** A CTMS reading with a reading time up to 1000 can still meet SR 3.1.2.1 if bad weather stops the walk and the CTMS is back in service.

31. **\[TS\]** **ISFSI Shift Supervisor:** **IF** any fuel cask will have no completed surveillance 30 hours after its previous one, **THEN** apply SR 3.0.3:

    1.  Have the surveillance done within 24 hours of finding that it was missed.

    2.  **IF** it is not done in that time **OR** the result is not acceptable, **THEN** declare LCO 3.1.2 not met and enter Condition A at once.

**NOTE:** The review does not hold up the steps after it.

32. **\[C-2014-06\]** **ISFSI Shift Supervisor:** Review and sign Attachment 2, and any Attachment 1 that led to it, before the end of the shift.

33. **IF** another section sent you here, **THEN** RETURN TO the step it named.

34. **IF** any vent is blocked, **THEN** GO TO 8.5.

##### Alert on a Cask (LOW or HIGH)

**NOTE:** An alert does not mean that SR 3.1.2.1 is not met. HIGH suggests a partly blocked vent. LOW suggests a failed or displaced sensor, or a blocked outlet that leaves the sensor in still air.

35. Tell the ISFSI Shift Supervisor the cask number and the "inspect by" time.

36. **ISFSI Shift Supervisor:** Notify the ISFSI Duty Engineer (ISFSI-OP-01).

37. PERFORM 8.2 for that cask before the "inspect by" time and RETURN TO 8.3.4.

38. **IF** any vent is blocked, **THEN** GO TO 8.5.

39. **IF** all eight vents are clear, **THEN**:

    1.  At WS-1, press **F2**, type the cask number and press ENTER.

    2.  Press **F9** to print the CASK DETAIL screen. Attach it to Attachment 1.

    3.  Give the ISFSI Duty Engineer the inspection result and the four outlet temperatures.

40. **ISFSI Duty Engineer:** Evaluate the alert. Tell the ISFSI Shift Supervisor whether the CTMS reading of that cask can still be used.

41. **\[TS\]** **IF** the reading cannot be used, **THEN** treat the cask as INV each day until the instrument group has corrected it.

42. **IF** no open Condition Report covers this alert, **THEN** write one (AP-115).

##### Reading Over the LIMIT

**CAUTION:** The 8-hour clock started at the reading time on Attachment 1. A second reading or a phone call does not move the start.

43. **\[TS\]** **ISFSI Shift Supervisor:** Declare the Heat Removal System of the cask inoperable and enter LCO 3.1.2 Condition A.

44. **\[TS\]** **ISFSI Shift Supervisor:** Start Attachment 3 for the cask. Record:

    1.  part 1: cask number, pad position, the DELTA-T box, DELTA-T and LIMIT

    2.  line A, discovery: the reading time

    3.  line B, 8 hours runs out: line A plus 8 hours

45. **ISFSI Shift Supervisor:** Make these calls now (ISFSI-OP-01) and record the times on Attachment 3:

    1.  RP Technician, to come to the pad

    2.  two people qualified on ML-2

    3.  ISFSI Duty Engineer

    4.  Licensing

46. PERFORM 8.2 for that cask now and RETURN TO 8.4.5.

47. **IF** any vent is blocked, **THEN** GO TO 8.5.

**CAUTION:** Clear vents do not restore OPERABILITY after a reading over the LIMIT. The annulus inside the cask may be obstructed.

48. **ISFSI Duty Engineer:** **IF** all eight vents are clear, **THEN** evaluate the cause of the high reading.

49. GO TO 8.6. The cask stays in Condition A.

##### Blocked Vents

**NOTE:** An RP Technician is on site 0600 to 1800, Monday to Friday. At other times the on-call RP Technician takes up to 60 minutes to arrive.

50. **ISFSI Shift Supervisor:** **IF** the RP Technician has **NOT** been called, **THEN** call now, before tools are collected (ISFSI-OP-01).

51. **ISFSI Shift Supervisor:** **IF** an outlet vent is blocked, **THEN** call two people qualified on ML-2.

**NOTE:** LCO 3.1.2 does not apply to SC-27 and SC-28. For a fuel cask, a DELTA-T within the LIMIT does not change the result of 8.5.3.

52. **\[TS\]** **ISFSI Shift Supervisor:** **IF** one of these is true for a fuel cask, **THEN** declare its Heat Removal System inoperable and enter LCO 3.1.2 Condition A:

    1.  More than 50% of the total inlet vent area is blocked.

    2.  More than 50% of the total outlet vent area is blocked.

**CAUTION:** The 8-hour clock starts at the time the blockage was seen. If the cask is already in Condition A for a reading over the LIMIT, the earlier time stands.

53. **\[TS\]** **ISFSI Shift Supervisor:** **IF** Condition A was entered in 8.5.3 **AND** the cask has no open Attachment 3, **THEN** start one. Record:

    1.  part 1: cask number, pad position, the blockage box, and INLET and OUTLET percentages

    2.  line A, discovery: the time seen on Attachment 2

    3.  line B, 8 hours runs out: line A plus 8 hours

    4.  the times of the calls to the RP Technician and the ML-2 crew

54. **ISFSI Shift Supervisor:** **IF** Condition A was entered in 8.5.3, **THEN** notify the ISFSI Duty Engineer and Licensing. Record the times on Attachment 3.

55. Sign in on RWP 26-007. Check that the dosimeter alarms are 10 mrem and 40 mrem/h.

56. Bring gloves, long-handled tools and debris bags to the cask. Bring ML-2 and a harness for an outlet vent.

**CAUTION:** ML-2 is not used with wind above 25 mph or with snow or ice on the pad. Outlet vents are centered 16 ft above the pad.

57. **IF** an outlet vent is blocked **AND** ML-2 cannot be used, **THEN** tell the ISFSI Shift Supervisor and the ISFSI Duty Engineer. The 8-hour clock keeps running.

**CAUTION:** Hands stay outside the vent opening. Tools go no more than 12 in. past the screen, because a dropped tool can fall into the annulus.

58. **WHEN** the RP Technician is at the cask, **THEN** remove the blockage, casks in Condition A first:

    1.  Work from the side of the vent.

    2.  Put the debris in bags.

    3.  Leave the bags on the pad until the RP Technician has surveyed them.

59. **IF** Attachment 2 has already been reviewed, **THEN** start a new copy and mark the reason "After clearing".

60. Record the time the last vent was cleared on Attachment 2.

61. **\[TS\]** Inspect all eight vents of the cask again. Record both "after clearing" percentages and your initials on Attachment 2.

62. **IF** a vent is still blocked **AND** it can be cleared, **THEN** GO TO 8.5.9.

63. **ISFSI Shift Supervisor:** **IF** a vent cannot be cleared, **THEN** get advice from the ISFSI Duty Engineer.

64. Write a Condition Report (AP-115). Record its number under Remarks on Attachment 2, and on any Attachment 3 for the cask.

65. **IF** the cask is in Condition A, **THEN** GO TO 8.6.

66. **IF** the cask is a fuel cask **NOT** in Condition A, **THEN** check its DELTA-T at least 2 hours after the last vent was cleared. The next daily reading under 8.1 meets this step.

##### Restoring a Cask in Condition A

**NOTE:** 8.7 runs by the clock alongside this section.

**NOTE: Example.** A reading at 0400 is over the LIMIT. The 8 hours run out at 1200. The last confirming reading that can be used is at 1000, so the last vent has to be clear before 0800.

67. **ISFSI Shift Supervisor:** Copy the time the last vent was cleared to Attachment 3. Add 2 hours and record it as the earliest confirming reading.

68. **ISFSI Shift Supervisor:** **IF** no vent was blocked, **THEN** write N/A for both times on Attachment 3. Ask the ISFSI Duty Engineer when to take the next reading.

69. **ISFSI Shift Supervisor:** **IF** supplemental cooling is running, **THEN** get instructions from the ISFSI Duty Engineer before a reading is taken, and record them under Remarks on Attachment 3. Blowers change the outlet temperature.

70. **WHEN** the time set in 8.6.1 or 8.6.2 is reached **AND** the time is between 2000 and 1000, **THEN** take the confirming reading:

    1.  Press **F3**, then **F9**.

    2.  Make the checks in 8.1.5 and 8.1.14.

    3.  Record the reading time, ambient difference, status, DELTA-T, LIMIT and your initials on Attachment 3.

    4.  Tell the ISFSI Shift Supervisor the result.

71. **\[TS\]** **ISFSI Shift Supervisor:** **IF** all of these are true, **THEN** declare the cask OPERABLE, exit LCO 3.1.2 and GO TO 8.6.8:

    1.  The cask shows VALID, and the ambient difference is 5.0 °F or less (or N/A).

    2.  DELTA-T is at or below the LIMIT.

    3.  No more than 50% of the inlet area and no more than 50% of the outlet area is blocked.

72. **\[TS\]** **ISFSI Shift Supervisor:** **IF** all of these are true, **THEN** declare the cask OPERABLE on the visual inspection, exit LCO 3.1.2 and GO TO 8.6.8:

    1.  Condition A was entered only because of blockage seen. No reading was over the LIMIT.

    2.  The inspection in 8.5.12 found no more than 50% of the inlet area and no more than 50% of the outlet area blocked.

    3.  A confirming reading is not possible, because its earliest time falls between 1000 and 2000, or because the CTMS or that cask reading is not usable.

73. **\[TS\]** **ISFSI Shift Supervisor:** **IF** 8.6.5 and 8.6.6 do not apply, **THEN** keep the cask in Condition A or B. Declare it OPERABLE only on an evaluation by the ISFSI Duty Engineer.

74. **ISFSI Shift Supervisor:** Record the basis, any evaluation number, the date and the time in part 5 of Attachment 3, and sign it.

75. **ISFSI Shift Supervisor:** **IF** there is no Condition Report for this entry, **THEN** write one (AP-115).

76. Record the Condition Report number on Attachment 3.

77. **\[C-2014-06\]** **ISFSI Shift Supervisor:** Review and sign Attachment 3 before the end of each shift while it is open, and when it is complete.

##### Completion Times and Condition B

78. **ISFSI Shift Supervisor:** **WHEN** 2 hours are left before line B on Attachment 3, **THEN** have the ISFSI-MP-03 equipment brought to the cask.

79. **\[TS\]** **ISFSI Shift Supervisor:** **IF** the cask is **NOT** OPERABLE at line B, **THEN**:

    1.  Enter LCO 3.1.2 Condition B.

    2.  Start supplemental cooling under ISFSI-MP-03 **immediately**.

    3.  Record line C, Condition B entered, on Attachment 3.

    4.  Add 48 hours to line C and record it as line D.

80. **\[TS\]** Continue with 8.5 and 8.6 to make the cask OPERABLE before line D.

81. **ISFSI Shift Supervisor:** **IF** the cask will **NOT** be OPERABLE by line D, **THEN** tell the ISFSI Duty Engineer and Licensing before line D is reached.

##### Snow and Ice

**NOTE:** An inlet opening is 10 in. high and starts at pad level. Snow 5 in. deep against all four inlets blocks 50% of the inlet area. Deeper snow blocks more than 50%.

**NOTE:** This inspection covers inlets only, so it does not meet SR 3.1.2.1. The daily reading is still due. If the CTMS is not usable, one walk can serve both when both reasons are marked and the outlets of the fuel casks are inspected too.

82. **ISFSI Shift Supervisor:** **WHEN** snow or ice on the pad is 4 in. or deeper, **THEN** call the RP Technician to the pad for snow clearing (ISFSI-OP-01).

83. **\[C-2009-02\]** **WHEN** snow or ice on the pad is 4 in. or deeper, **THEN** PERFORM 8.2 for the four inlet vents of all 28 casks and RETURN TO 8.8.3.

84. **\[TS\]** **IF** more than 50% of the inlet area of a fuel cask is blocked, **THEN** GO TO 8.5 for that cask.

85. **\[C-2009-02\]** Clear snow and ice away from the inlet vents of all other casks, on RWP 26-007 with the RP Technician present.

86. Record the "after clearing" INLET percentage and the time for each cask on Attachment 2.

87. **\[C-2009-02\]** Repeat from 8.8.2 every 8 hours, on a new copy of Attachment 2, until snow and ice on the pad are less than 4 in. deep.

88. **IF** any vent was blocked, **THEN** write one Condition Report for the storm (AP-115). Record its number under Remarks on Attachment 2.

##### Severe Natural Events

89. **ISFSI Shift Supervisor:** **WHEN** any of these occurs, **THEN** decide when the pad is safe to enter:

    1.  earthquake felt on site, or seismic trigger alarm

    2.  volcanic ash visible on the pad

    3.  wind gust of 70 mph or more at the site tower

    4.  standing water on the pad that reaches any inlet vent

    5.  tornado or lightning strike within the Protected Area

90. **\[C-1999-03\]** **WHEN** the pad is safe to enter, **THEN** PERFORM 8.2 at once for all eight vents of all 28 casks and RETURN TO 8.9.3. This is due within 24 hours after the event.

91. **IF** any vent is blocked, **THEN** GO TO 8.5.

#### Acceptance Criteria

| **Criterion, for each fuel cask**                                                                                                                                                                                                        | **Checked at**      | **Recorded on** |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|-----------------|
| **Temperature method (SR 3.1.2.1.b).** DELTA-T is at or below the LIMIT on Attachment 1. The cask shows VALID, the ambient difference is 5.0 °F or less when both ambient channels are G, and the reading time is between 2000 and 1000. | 8.1.18              | Attachment 1    |
| **Visual method (SR 3.1.2.1.a).** No more than 50% of the total inlet vent area and no more than 50% of the total outlet vent area is blocked.                                                                                           | 8.2.4               | Attachment 2    |
| **Return to OPERABLE after Condition A.** One of the bases in 8.6 is met.                                                                                                                                                                | 8.6.5, 8.6.6, 8.6.7 | Attachment 3    |

A LOW or HIGH alert is not a failure of these criteria.

#### Records

These are QA records. They are sent to Document Control within 5 working days and kept until the ISFSI license is terminated (AP-110).

- Attachment 1, with the printed DAILY REPORT and any CASK DETAIL prints

- Attachment 2 and Attachment 3, each copy

Attachment 1, Daily Temperature Data Sheet

ISFSI-OP-07 Revision 12 Data sheet Sheet 1 of 1

[TABLE]

[TABLE]

[TABLE]

[TABLE]

Uncertainty is already in the LIMIT. SC-27 and SC-28 are not read here. **Not valid after October 1, 2028.**

| Remarks: |
|----------|

| ISFSI Specialist:                                                 | Date: | Time: |
|-------------------------------------------------------------------|-------|-------|
| ISFSI Shift Supervisor review, before end of shift \[C-2014-06\]: | Date: | Time: |

Attachment 2, Visual Inspection Data Sheet

ISFSI-OP-07 Revision 12 Data sheet Sheet 1 of 1

[TABLE]

[TABLE]

|     | **Position** | **Cask**       | **INLET area blocked, %** | **OUTLET area blocked, %** | **Time seen** | **INLET after clearing, %** | **OUTLET after clearing, %** | **Last vent cleared, time** | **Initials** |
|-----|--------------|----------------|---------------------------|----------------------------|---------------|-----------------------------|------------------------------|-----------------------------|--------------|
| 1   | **A1**       | **SC-01**      |                           |                            |               |                             |                              |                             |              |
| 2   | **A2**       | **SC-02**      |                           |                            |               |                             |                              |                             |              |
| 3   | **A3**       | **SC-03**      |                           |                            |               |                             |                              |                             |              |
| 4   | **A4**       | **SC-04**      |                           |                            |               |                             |                              |                             |              |
| 5   | **A5**       | **SC-05**      |                           |                            |               |                             |                              |                             |              |
| 6   | **A6**       | **SC-06**      |                           |                            |               |                             |                              |                             |              |
| 7   | **A7**       | **SC-07**      |                           |                            |               |                             |                              |                             |              |
| 8   | **B7**       | **SC-14**      |                           |                            |               |                             |                              |                             |              |
| 9   | **B6**       | **SC-13**      |                           |                            |               |                             |                              |                             |              |
| 10  | **B5**       | **SC-12**      |                           |                            |               |                             |                              |                             |              |
| 11  | **B4**       | **SC-11**      |                           |                            |               |                             |                              |                             |              |
| 12  | **B3**       | **SC-10**      |                           |                            |               |                             |                              |                             |              |
| 13  | **B2**       | **SC-09**      |                           |                            |               |                             |                              |                             |              |
| 14  | **B1**       | **SC-08**      |                           |                            |               |                             |                              |                             |              |
| 15  | **C1**       | **SC-15**      |                           |                            |               |                             |                              |                             |              |
| 16  | **C2**       | **SC-16**      |                           |                            |               |                             |                              |                             |              |
| 17  | **C3**       | **SC-17**      |                           |                            |               |                             |                              |                             |              |
| 18  | **C4**       | **SC-18**      |                           |                            |               |                             |                              |                             |              |
| 19  | **C5**       | **SC-22**      |                           |                            |               |                             |                              |                             |              |
| 20  | **C6**       | **SC-20**      |                           |                            |               |                             |                              |                             |              |
| 21  | **C7**       | **SC-21**      |                           |                            |               |                             |                              |                             |              |
| 22  | **D7**       | **SC-28 GTCC** |                           |                            |               |                             |                              |                             |              |
| 23  | **D6**       | **SC-27 GTCC** |                           |                            |               |                             |                              |                             |              |
| 24  | **D5**       | **SC-26**      |                           |                            |               |                             |                              |                             |              |
| 25  | **D4**       | **SC-25**      |                           |                            |               |                             |                              |                             |              |
| 26  | **D3**       | **SC-24**      |                           |                            |               |                             |                              |                             |              |
| 27  | **D2**       | **SC-23**      |                           |                            |               |                             |                              |                             |              |
| 28  | **D1**       | **SC-19**      |                           |                            |               |                             |                              |                             |              |

| **Acceptance for each fuel cask: INLET 50% or less, and OUTLET 50% or less.** Each vent is 25% of its total. Write 0 for clear. Write N/A for outlets on a snow-only inspection. Above 0 (snow inspection: above 50): call the ISFSI Shift Supervisor from the pad, 8.2.5. LCO 3.1.2 does not apply to GTCC casks. |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

| Remarks: |
|----------|

| ISFSI Specialist:                                                 | Date: | Time: |
|-------------------------------------------------------------------|-------|-------|
| ISFSI Shift Supervisor review, before end of shift \[C-2014-06\]: | Date: | Time: |

Attachment 3, LCO 3.1.2 Record

ISFSI-OP-07 Revision 12 Data sheet Sheet 1 of 1

Use one sheet for each fuel cask in Condition A. Write dates as well as times, because the clocks can run past midnight.

| **1. Entry into Condition A** |
|-------------------------------|

| Cask: SC-\_\_\_\_\_\_\_\_ | Pad position: \_\_\_\_\_\_\_\_ | CR number: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
|---------------------------|--------------------------------|-----------------------------------------|

| ☐ DELTA-T over LIMIT    | DELTA-T \_\_\_\_\_\_\_\_ °F LIMIT \_\_\_\_\_\_\_\_ °F (from Attachment 1) |
|-------------------------|---------------------------------------------------------------------------|
| ☐ More than 50% blocked | INLET \_\_\_\_\_\_ % OUTLET \_\_\_\_\_\_ % (from Attachment 2)            |

| **2. Clock times** |
|--------------------|

| **Clock**                  | **How to fill it in**                                                                                      | **Date** | **Time** |
|----------------------------|------------------------------------------------------------------------------------------------------------|----------|----------|
| **A. Discovery**           | Reading time on Attachment 1, or time seen on Attachment 2. **Not** the time it was reported or confirmed. |          |          |

… (the rest is in the original file)
