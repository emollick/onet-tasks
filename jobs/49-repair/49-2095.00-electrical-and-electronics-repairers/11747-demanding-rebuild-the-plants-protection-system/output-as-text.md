# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_to\_Priya\_Hughes\_Maintenance\_Record.docx

[Open the file](output/Memo_to_Priya_Hughes_Maintenance_Record.docx) · Word document, 39 KB

**COLDWATER DRAW COGENERATION, LP**

Sunray, Texas

**To:** Priya Hughes

**From:** Relay & Electrical Technician

**Cc:** Karen Grant, Plant Manager

**Date:** August 17, 2026

**Re:** Protection System maintenance record: where we stand

#### Where we stand

The record is rebuilt, but it does not show a clean program and I would not sign it as if it did. Five components are overdue, and the tracker showed all five as OK. Three others carry known faults with no open work order. Of the 119 activity lines, 76 are supported and in date. Another 27 run out by December 31, and each has a slot in the October plan or before it.

| **Overdue**                               | **Last supported** | **Was due**  | **Why the tracker was wrong**                      | **Clears** |
|-------------------------------------------|--------------------|--------------|----------------------------------------------------|------------|
| **R-201, CTG-2 generator primary relay**  | 04/17/2014         | 05/20/2021\* | Credited with a test sheet that is R-101's         | 10/05†     |
| **R-204, T2 neutral overcurrent relay**   | 04/10/2018         | 12/31/2024   | Twelve years used, six applies                     | 10/06      |
| **86B, 115 kV bus lockout**               | 10/20/2016         | 12/31/2022   | Work order closed, test sheet says NOT DONE        | 10/07      |
| **52-H1 TC2, Unit 1 breaker trip coil 2** | 10/17/2018         | 12/31/2024   | Credited from a trip that fired both coils at once | 10/07      |
| **52-H2 TC2, Unit 2 breaker trip coil 2** | 04/11/2018         | 12/31/2024   | Work order closed, breaker never opened            | 10/08      |

\* The day its alarm was lost. † In-service readings follow once Unit 2 is back on load.

Three battery intervals were also missed and later made good: the BAT-1 station check (9 days late, December 2024), BAT-1 connection resistance (542 days, March 2025) and the first BAT-2 internal resistance readings (255 days, February 2026). The new yard house battery is sealed and needs those readings every six months, but it was kept on the old battery's schedule.

**The Unit 2 relay problem traces to one card.** On May 20, 2021 the DCS card carrying the Unit 2 relay and trip-circuit alarms was moved to another slot. Its replacement was cancelled in January 2022. Since then no Unit 2 relay failure or open trip path alarms anywhere, so those relays and circuits are unmonitored and the longer intervals do not apply.

#### Open deficiencies

- **R-103, T1 differential.** Still on settings Rev 3. Rev 4 was issued in June 2022 and the work order closed without loading it. Engineering should confirm Rev 4 still fits, then we load it.

- **R-402, line backup.** Input IN104 failed on October 20, 2022. Nobody raised the work order Llano asked for.

- **Unit 2 alarm card.** 44-week lead. Ordered today, it arrives about June 2027.

#### What I am relying on where the paper is thin

- **LR-20-1014** is headed R-201, but the serial number, relay ID, CTs and control room log are all R-101. I used it for R-101 and gave R-201 nothing.

- **The control room log alone** supports 86G2 and 52-G2 TC2 on April 14, 2022. It names the coil and the isolation for 52-G2, but not how 86G2 was picked up.

- **DCS openings** support TC1 on 52-G1, 52-H1, 52-G2, 52-H2 and 52-G3. The trip matrix says DCS OPEN uses TC1 only.

- **Real trips**, from relay and log records, support 86T1, 86G3, 52-L1 TC2 and DC-4B.

- **Three yard house rounds** in the log cover the BAT-2 ground checks the 2023 short form left out.

- **Duane's statement** is not used by itself for any date. The log backs him on 86G2 and 52-G2. It contradicts him on 52-H2 and the October 2024 R-204 test, and shows no 86T2 operation. Test sheet RT-22-49 contradicts him on the bus lockout.

- **PRC-005-6 was not in the folder.** Activities and intervals are from my knowledge of its tables. Please check them against your controlled copy before you sign.

#### What you have to decide

1.  **Whether and how to report the eight missed intervals.** Five are still open. October fixes the equipment but not the miss, so I would not wait for it. Dates and evidence are on the Missed intervals sheet.

2.  **Whether Unit 2 is unmonitored from May 20, 2021.** I have treated it so. That makes R-201 and R-204 overdue and brings R-203, DC-2A and DC-2B due this year. PSMP section 5 still says monitored and needs an exception or a revision.

3.  **Whether LR-20-1014 stands for R-101** once Llano corrects it. If not, R-101 needs its inputs, outputs and readings redone by December 31, and October has no eight-hour slot with CTG-1 off.

4.  **Whether the log is enough for 86G2 and 52-G2 TC2.** PSMP section 6 allows it. If you say no, both have been overdue since December 31, 2024. October re-proves them either way.

5.  **How to prove BAT-2 can perform.** I recommend internal resistance against baseline every six months, since those readings are required anyway. The alternative is a capacity test by December 31, 2027.

#### October, and what cannot wait for it

Ronald's list was built from the tracker and had no Unit 2 relay or trip work in a Unit 2 outage. The corrected plan takes 48 of the 52 crew hours and clears all five overdue components, R-201 once its readings are taken after start-up. Two things come first. BAT-2 station check and internal resistance run out **August 31**. The BAT-1 18-month inspection runs out **September 30**; it was penciled for outage week.

The Wednesday bus outage on October 7 is the only chance to test 86B and DC-4C before October 2027. In 2022 the line was called back early and that work was lost, so we need the window agreed in writing.

## Protection\_System\_Maintenance\_Record.xlsx

[Open the file](output/Protection_System_Maintenance_Record.xlsx) · Excel workbook, 76 KB

**Sheet: Summary**

| Protection System maintenance record |   |   |   |   |   |
|---|---|---|---|---|---|
| Coldwater Draw Cogeneration, LP. Replaces the Protection System Tracker last saved 02/27/2026. PSMP CDC-PSMP-01 Rev 5, time-based program, PRC-005-6. |   |   |   |   |   |
| As of | 2026-08-17 | Change this date and every status recalculates. |   |   |   |
| Where we stand |   |   |   |   |   |
| Status | Lines | Components | Which |   | Meaning |
| OVERDUE | 9 | 5 | R-201, R-204, 86B, 52-H1 TC2, 52-H2 TC2 |   | Past its maximum interval. |
| DEFICIENT | 3 | 3 | R-103, R-402, ALM-2 |   | Known fault, not corrected. Listed on the Deficiencies sheet. |
| DUE IN 60 DAYS | 10 | 2 | BAT-1, BAT-2 |   | Runs out by 10/16/2026 if not done. |
| DUE THIS YEAR | 17 | 10 | R-203, R-403, 63SPR-T2, 86T2, CT-21, CT-B, DC-2A, DC-2B, DC-4C, BAT-1 |   | Runs out by 12/31/2026. |
| CURRENT | 76 | 51 | All other components |   | Supported and in date. |
| NO PERIODIC TEST | 4 | 4 | DC-1A, DC-1B, DC-3A, DC-3B |   | Monitored trip circuit. Table 1-5 sets no test while the alarm works. |
| Total | 119 | 71 | A component can appear under more than one status |   | 71 components in the program today, chargers carried with their batteries. |
| Overdue today |   |   |   |   |   |
| Component | Was due | Last support | Document | Clears on | What stands in the way |
| R-201 (3 lines) | 12/31/2020\* | 2014-04-17 | CR-2014 | Mon 10/05, J1, and readings after start-up | CTG-2 has to be off. |
| R-204 (3 lines) | 2024-12-31 | 2018-04-10 | RT-18-09 | Mon 10/05 to Tue 10/06, J3 | T2 has to be out. |
| 86B | 2022-12-31 | 2016-10-20 | RT-16-25 | Wed 10/07, J8 | Dead bus. |
| 52-H1 TC2 | 2024-12-31 | 2018-10-17 | RT-18-32 | Wed 10/07, J9 | CTG-1 off. Wednesday only. |
| 52-H2 TC2 | 2024-12-31 | 2018-04-11 | RT-18-10 | Thu 10/08, J6 | CTG-2 off. |
| \* Six calendar years from 2014. R-201 was monitored, and inside its twelve years, until the alarm card was pulled on 05/20/2021. It has been past due from that day. |   |   |   |   |   |
| How dates are worked out |   |   |   |   |   |
| Calendar years run to 12/31 of the last year, whatever the day of the test. Calendar months run to the end of the month. The tracker used the anniversary. |   |   |   |   |   |
| Activities and intervals are PRC-005-6 Tables 1-1 to 1-5, 2 and 5, paraphrased. The standard itself was not in the folder, so check them against the controlled copy before signing. |   |   |   |   |   |
| Last done is the latest date a test sheet, relay record, operating log or battery log shows the activity. A closed work order or a recollection alone was not enough. |   |   |   |   |   |
| A breaker opened from the DCS counts for TC1 only, and never for TC2 or a lockout (CDC-E-101 sheet 2, note 1). A trip through 86T does not show which 52-H coil worked (note 2). |   |   |   |   |   |
| Unit 2 relays and trip circuits are classed unmonitored from 05/20/2021, because their alarms do not reach the control room. Six-year relay and twelve-year trip circuit intervals apply. |   |   |   |   |   |
| No claim is made for the battery alarms. PSMP section 5 does not use them for longer intervals. |   |   |   |   |   |
| Sheets |   |   |   |   |   |
| PRC-005 Record | 119 lines: every component and activity, last date, document, interval, next due, status |   |   |   |   |
| October 2026 | What to do before, during and after outage week, hours by day, and what comes off Ronald's list |   |   |   |   |
| Deficiencies | Three open deficiencies and seven problems in the paperwork |   |   |   |   |
| Missed intervals | Eight intervals missed since 01/01/2021 |   |   |   |   |
| Battery 4-month | Every station check since October 2020 |   |   |   |   |
| Battery tests | 18-month inspections, internal resistance, capacity tests |   |   |   |   |
| Tracker differences | All 81 tracker entries against this record, with the reason |   |   |   |   |
| Sources | Each document, what it was used for and its limits |   |   |   |   |

**Sheet: PRC-005 Record**

| PRC-005 record, one line per component and activity |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Next due and status are calculated from the last supported date and the as-of date on the Summary sheet. Filter on Comp. ID or Status. To record new work, change the last done date and the document. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Comp. ID | Unit | Component | Make / model | Serial no. | PRC-005-6 table | Class | Activity PRC-005 asks for | Last done (supported) | Document | Where to find it | What it shows | Kind of evidence | Interval | Counted in |
| 1 | R-101 | CTG-1 | CTG-1 generator primary (87G, 40, 46, 32, 24, 64G) | SEL SEL-300G | 2014108417 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2020-10-13 | LR-20-1013 | Test reports PDF, p. 16 | Seven elements tested at Rev 2, the revision on the settings log. All pass. | Test sheet | 12 | cal. years |
| 2 | R-101 | CTG-1 | CTG-1 generator primary (87G, 40, 46, 32, 24, 64G) | SEL SEL-300G | 2014108417 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2020-10-14 | LR-20-1014 | Test reports PDF, p. 18 | OUT101 to 103, IN101, IN102 and alarm operated OK. Sheet is headed "R-201" in error, see note. | Test sheet | 12 | cal. years |
| 3 | R-101 | CTG-1 | CTG-1 generator primary (87G, 40, 46, 32, 24, 64G) | SEL SEL-300G | 2014108417 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2020-10-19 | LR-20-1014 | Test reports PDF, p. 18 | Part 3: CT-11, CT-12 and VT-1 readings within 1% of DCS. Sheet is headed "R-201" in error. | Test sheet | 12 | cal. years |
| 4 | R-102 | CTG-1 | CTG-1 generator backup (21, 51V, 40, 32, 59N) | Beckwith M-3425A | BE14-20773 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2018-10-16 | RT-18-31 | Test reports PDF, p. 11 | Rev 3 loaded and read back, compare clean. Six elements pass. | Test sheet | 12 | cal. years |
| 5 | R-102 | CTG-1 | CTG-1 generator backup (21, 51V, 40, 32, 59N) | Beckwith M-3425A | BE14-20773 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2018-10-16 | RT-18-31 | Test reports PDF, p. 11 | OUT1, OUT2, OUT5, IN1 and alarm YA-102 OK. | Test sheet | 12 | cal. years |
| 6 | R-102 | CTG-1 | CTG-1 generator backup (21, 51V, 40, 32, 59N) | Beckwith M-3425A | BE14-20773 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2018-10-22 | RT-18-31 | Test reports PDF, p. 11 | Part 3: CT-12 and VT-1 readings within 1% of DCS. | Test sheet | 12 | cal. years |
| 7 | R-103 | CTG-1 | T1 GSU differential (87T1) | SEL SEL-387E | 2014112206 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2014-10-28 | CR-2014 | Test reports PDF, p. 1 | Rev 3 read back OK, and Rev 3 was then the specified revision. | Test sheet | 12 | cal. years |
| 8 | R-103 | CTG-1 | T1 GSU differential (87T1) | SEL SEL-387E | 2014112206 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2022-10-11 | RT-22-44 | Test reports PDF, p. 20 | OUT101, OUT102, IN101, IN102 and alarm YA-103 OK. | Test sheet | 12 | cal. years |
| 9 | R-103 | CTG-1 | T1 GSU differential (87T1) | SEL SEL-387E | 2014112206 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2022-10-18 | RT-22-44 | Test reports PDF, p. 20 | Part 3: CT-13 and CT-12 within 1% of DCS, operate current 0.03 pu. | Test sheet | 12 | cal. years |
| 10 | R-104 | CTG-1 | T1 HV neutral overcurrent (51TN1) | SEL SEL-551 | 2014097731 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2020-10-13 | LR-20-1015 | Test reports PDF, p. 17 | Three elements tested at Rev 1. All pass. | Test sheet | 12 | cal. years |
| 11 | R-104 | CTG-1 | T1 HV neutral overcurrent (51TN1) | SEL SEL-551 | 2014097731 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2020-10-13 | LR-20-1015 | Test reports PDF, p. 17 | OUT1, OUT4, IN1 and alarm YA-104 OK. | Test sheet | 12 | cal. years |
| 12 | R-104 | CTG-1 | T1 HV neutral overcurrent (51TN1) | SEL SEL-551 | 2014097731 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2020-10-13 | LR-20-1015 | Test reports PDF, p. 17 | 100 A primary injected at T1 H0 bushing, relay read 2.50 A on 200:5. | Test sheet | 12 | cal. years |
| 13 | R-201 | CTG-2 | CTG-2 generator primary (87G, 40, 46, 32, 24, 64G) | SEL SEL-300G | 2014015362 | 1-1 | Unmonitored microprocessor | Verify settings are as specified | 2014-04-17 | CR-2014 | Test reports PDF, p. 1 | Rev 2 read back OK. | Test sheet | 6 | cal. years |
| 14 | R-201 | CTG-2 | CTG-2 generator primary (87G, 40, 46, 32, 24, 64G) | SEL SEL-300G | 2014015362 | 1-1 | Unmonitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2014-04-17 | CR-2014 | Test reports PDF, p. 1 | Inputs and outputs OK. | Test sheet | 6 | cal. years |
| 15 | R-201 | CTG-2 | CTG-2 generator primary (87G, 40, 46, 32, 24, 64G) | SEL SEL-300G | 2014015362 | 1-1 | Unmonitored microprocessor | Verify acceptable measurement of power system input values | 2014-04-17 | CR-2014 | Test reports PDF, p. 1 | In-service metering OK. | Test sheet | 6 | cal. years |
| 16 | R-202 | CTG-2 | CTG-2 generator backup (21, 51V, 40, 32, 59N) | Beckwith M-3425A | BE14-20419 | 1-1 | Unmonitored microprocessor | Verify settings are as specified | 2022-04-12 | RT-22-12 | Test reports PDF, p. 19 | Six elements tested at Rev 3. All pass. | Test sheet | 6 | cal. years |
| 17 | R-202 | CTG-2 | CTG-2 generator backup (21, 51V, 40, 32, 59N) | Beckwith M-3425A | BE14-20419 | 1-1 | Unmonitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2022-04-12 | RT-22-12 | Test reports PDF, p. 19 | OUT1, OUT2, OUT5 and IN1 OK. Self-test contact closed at TB7-11/12, "Nothing in control room (HS)". | Test sheet | 6 | cal. years |
| 18 | R-202 | CTG-2 | CTG-2 generator backup (21, 51V, 40, 32, 59N) | Beckwith M-3425A | BE14-20419 | 1-1 | Unmonitored microprocessor | Verify acceptable measurement of power system input values | 2022-04-18 | RT-22-12 | Test reports PDF, p. 19 | Part 3: CT-22 and VT-2 within 1% of DCS. | Test sheet | 6 | cal. years |
| 19 | R-203 | CTG-2 | T2 GSU differential (87T2) | SEL SEL-387E | 2014021190 | 1-1 | Unmonitored microprocessor | Verify settings are as specified | 2020-04-15 | RT-20-07 | Test reports PDF, p. 14 | Seven elements tested at Rev 3. All pass. | Test sheet | 6 | cal. years |
| 20 | R-203 | CTG-2 | T2 GSU differential (87T2) | SEL SEL-387E | 2014021190 | 1-1 | Unmonitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2020-04-15 | RT-20-07 | Test reports PDF, p. 14 | OUT101, OUT102, IN101, IN102 and alarm OK (before the DCS change). | Test sheet | 6 | cal. years |
| 21 | R-203 | CTG-2 | T2 GSU differential (87T2) | SEL SEL-387E | 2014021190 | 1-1 | Unmonitored microprocessor | Verify acceptable measurement of power system input values | 2020-04-20 | RT-20-07 | Test reports PDF, p. 14 | Part 3: CT-23 and CT-22 within 1% of DCS. | Test sheet | 6 | cal. years |
| 22 | R-204 | CTG-2 | T2 HV neutral overcurrent (51TN2) | SEL SEL-551 | 2014018845 | 1-1 | Unmonitored microprocessor | Verify settings are as specified | 2018-04-10 | RT-18-09 | Test reports PDF, p. 8 | Three elements tested at Rev 1. All pass. | Test sheet | 6 | cal. years |
| 23 | R-204 | CTG-2 | T2 HV neutral overcurrent (51TN2) | SEL SEL-551 | 2014018845 | 1-1 | Unmonitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2018-04-10 | RT-18-09 | Test reports PDF, p. 8 | OUT1, OUT4, IN1 and alarm OK (before the DCS change). | Test sheet | 6 | cal. years |
| 24 | R-204 | CTG-2 | T2 HV neutral overcurrent (51TN2) | SEL SEL-551 | 2014018845 | 1-1 | Unmonitored microprocessor | Verify acceptable measurement of power system input values | 2018-04-10 | RT-18-09 | Test reports PDF, p. 8 | 100 A primary injected at T2 H0 bushing, relay read 2.51 A on 200:5. | Test sheet | 6 | cal. years |
| 25 | R-301 | STG-3 | STG-3 generator multifunction (87G, 40, 46, 32, 51V, 59N) | SEL SEL-700G | 3221450096 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2022-10-18 | LR-22-1018 | Test reports PDF, p. 22 | New relay, seven elements tested at Rev 1. All pass. | Test sheet | 12 | cal. years |
| 26 | R-301 | STG-3 | STG-3 generator multifunction (87G, 40, 46, 32, 51V, 59N) | SEL SEL-700G | 3221450096 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2022-10-18 | LR-22-1018 | Test reports PDF, p. 22 | OUT101 to 103, IN101, IN102 and alarm YA-301 OK. | Test sheet | 12 | cal. years |
| 27 | R-301 | STG-3 | STG-3 generator multifunction (87G, 40, 46, 32, 51V, 59N) | SEL SEL-700G | 3221450096 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2022-11-23 | LR-22-1018 | Test reports PDF, p. 22 | Part 3: CT-31, CT-32 and VT-3 within 1% of DCS. | Test sheet | 12 | cal. years |
| 28 | R-303 | STG-3 | T3 GSU differential (87T3) | SEL SEL-387E | 2014112213 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2016-10-18 | RT-16-21 | Test reports PDF, p. 3 (scan) | Seven elements tested at Rev 3. All pass. | Test sheet | 12 | cal. years |
| 29 | R-303 | STG-3 | T3 GSU differential (87T3) | SEL SEL-387E | 2014112213 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2016-10-18 | RT-16-21 | Test reports PDF, p. 3 (scan) | OUT101, OUT102, IN101, IN102 and alarm YA-303 OK. | Test sheet | 12 | cal. years |
| 30 | R-303 | STG-3 | T3 GSU differential (87T3) | SEL SEL-387E | 2014112213 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2016-10-24 | RT-16-21 | Test reports PDF, p. 3 (scan) | Part 3: CT-33 and CT-32 within 1% of DCS. | Test sheet | 12 | cal. years |
| 31 | R-304 | STG-3 | T3 HV neutral overcurrent (51TN3) | SEL SEL-551 | 2014097740 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2016-10-18 | RT-16-22 | Test reports PDF, p. 4 (scan) | Three elements tested at Rev 1. All pass. | Test sheet | 12 | cal. years |
| 32 | R-304 | STG-3 | T3 HV neutral overcurrent (51TN3) | SEL SEL-551 | 2014097740 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2016-10-18 | RT-16-22 | Test reports PDF, p. 4 (scan) | OUT1, OUT4, IN1 and alarm YA-304 OK. | Test sheet | 12 | cal. years |
| 33 | R-304 | STG-3 | T3 HV neutral overcurrent (51TN3) | SEL SEL-551 | 2014097740 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2016-10-18 | RT-16-22 | Test reports PDF, p. 4 (scan) | 100 A primary injected at T3 H0 bushing, relay read 2.49 A on 200:5. | Test sheet | 12 | cal. years |
| 34 | R-401 | YARD | 115 kV line primary (87L, 21) | SEL SEL-311L | 2014120558 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2022-10-20 | LR-22-1020 | Test reports PDF, p. 24 | Five elements tested at Rev 3. All pass. | Test sheet | 12 | cal. years |
| 35 | R-401 | YARD | 115 kV line primary (87L, 21) | SEL SEL-311L | 2014120558 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2022-10-20 | LR-22-1020 | Test reports PDF, p. 24 | OUT101, OUT102, IN101, IN102 and alarm YA-401 OK. | Test sheet | 12 | cal. years |
| 36 | R-401 | YARD | 115 kV line primary (87L, 21) | SEL SEL-311L | 2014120558 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2022-10-22 | LR-22-1020 | Test reports PDF, p. 24 | Part 3: CT-L and VT-L within 1% of revenue meter M-1. | Test sheet | 12 | cal. years |
| 37 | R-402 | YARD | 115 kV line backup (21, 67N) | SEL SEL-421 | 2014120671 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2023-09-13 | RT-23-15 | Test reports PDF, p. 27 | Rev 3 loaded and read back, file compare clean. | Test sheet | 12 | cal. years |
| 38 | R-402 | YARD | 115 kV line backup (21, 67N) | SEL SEL-421 | 2014120671 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System (all except IN104) | 2022-10-20 | LR-22-1021 | Test reports PDF, p. 25 | OUT101, OUT104, IN101 and alarm YA-402 OK. | Test sheet | 12 | cal. years |
| 39 | R-402 | YARD | 115 kV line backup (21, 67N) | SEL SEL-421 | 2014120671 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System: IN104, loss-of-potential supervision | 2014-11-06 | CR-2014 | Test reports PDF, p. 1 | Last time every input was recorded good. | Test sheet | 12 | cal. years |
| 40 | R-402 | YARD | 115 kV line backup (21, 67N) | SEL SEL-421 | 2014120671 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2022-10-22 | LR-22-1021 | Test reports PDF, p. 25 | Part 3: CT-L and VT-L within 1% of revenue meter M-1. | Test sheet | 12 | cal. years |
| 41 | R-403 | YARD | 115 kV bus differential (87B) | SEL SEL-587Z | 2014119902 | 1-1 | Monitored microprocessor | Verify settings are as specified | 2014-11-06 | CR-2014 | Test reports PDF, p. 1 | Rev 1 read back OK. | Test sheet | 12 | cal. years |
| 42 | R-403 | YARD | 115 kV bus differential (87B) | SEL SEL-587Z | 2014119902 | 1-1 | Monitored microprocessor | Verify the relay inputs and outputs essential to the Protection System | 2014-11-06 | CR-2014 | Test reports PDF, p. 1 | Inputs and outputs OK. | Test sheet | 12 | cal. years |
| 43 | R-403 | YARD | 115 kV bus differential (87B) | SEL SEL-587Z | 2014119902 | 1-1 | Monitored microprocessor | Verify acceptable measurement of power system input values | 2014-11-06 | CR-2014 | Test reports PDF, p. 1 | In-service metering OK. | Test sheet | 12 | cal. years |
| 44 | 63SPR-T1 | CTG-1 | T1 sudden pressure relay | Qualitrol 900 |   | 5 | Fault pressure relay | Verify the pressure sensing mechanism operates | 2022-10-12 | RT-22-45 | Test reports PDF, p. 21 | Pulse from test kit, contact made at terminal block with 86T1 coil lead lifted. | Test sheet | 6 | cal. years |
| 45 | 63SPR-T2 | CTG-2 | T2 sudden pressure relay | Qualitrol 900 |   | 5 | Fault pressure relay | Verify the pressure sensing mechanism operates | 2020-04-16 | RT-20-08 | Test reports PDF, p. 15 | Pulse from test kit, contact made, 86T2 picked up. | Test sheet | 6 | cal. years |
| 46 | 63SPR-T3 | STG-3 | T3 sudden pressure relay | Qualitrol 900 |   | 5 | Fault pressure relay | Verify the pressure sensing mechanism operates | 2022-10-19 | LR-22-1019 | Test reports PDF, p. 23 | Pulse from test kit, contact made, 86T3 picked up. | Test sheet | 6 | cal. years |
| 47 | 86G1 | CTG-1 | Lockout relay | GE HEA63 |   | 1-5 | Electromechanical lockout | Verify electrical operation of the lockout relay | 2022-10-12 | RT-22-45 | Test reports PDF, p. 21 | Rolled from R-101 OUT101, reset. 52-G1 TC1 tripped from its contact. | Test sheet | 6 | cal. years |
| 48 | 86T1 | CTG-1 | Lockout relay | GE HEA63 |   | 1-5 and 5 | Electromechanical lockout | Verify electrical operation of the lockout relay | 2023-06-17 | SER download 1; control room log | SER file, download 1 (R-103); log 06/17/2023 18:42 | R-103 OUT101 asserted 18:42:11.306, 86T1 operated 18:42:11.319. Operator logged 86T1 operated. | Relay event record | 6 | cal. years |
| 49 | 86G2 | CTG-2 | Lockout relay | GE HEA63 |   | 1-5 | Electromechanical lockout | Verify electrical operation of the lockout relay | 2022-04-14 | Control room log | Control room log, 04/14/2022 09:34 | "D. Garcia rolled 86G2. 52-G2 tripped in TEST on TC1, TC2 knife open. 86G2 reset." | Operating log | 6 | cal. years |
| 50 | 86T2 | CTG-2 | Lockout relay | GE HEA63 |   | 1-5 and 5 | Electromechanical lockout | Verify electrical operation of the lockout relay | 2020-04-16 | RT-20-08 | Test reports PDF, p. 15 | Rolled from 63SPR-T2, reset. | Test sheet | 6 | cal. years |
| 51 | 86G3 | STG-3 | Lockout relay | GE HEA63 |   | 1-5 | Electromechanical lockout | Verify electrical operation of the lockout relay | 2025-07-22 | SER download 4; control room log | SER file, download 4 (R-301); log 07/22/2025 20:17 | R-301 OUT101 asserted 20:17:08.121, 86G3 operated 20:17:08.135. Operator logged 86G3 operated. | Relay event record | 6 | cal. years |
| 52 | 86T3 | STG-3 | Lockout relay | GE HEA63 |   | 1-5 and 5 | Electromechanical lockout | Verify electrical operation of the lockout relay | 2022-10-19 | LR-22-1019 | Test reports PDF, p. 23 | Rolled twice, from R-303 OUT101 and R-304 OUT1, reset. | Test sheet | 6 | cal. years |
| 53 | 86B | YARD | Lockout relay | GE HEA63 |   | 1-5 | Electromechanical lockout | Verify electrical operation of the lockout relay | 2016-10-20 | RT-16-25 | Test reports PDF, p. 7 (scan) | Jumper at 86 coil, rolled, all decks checked with meter, reset. | Test sheet | 6 | cal. years |
| 54 | 52-G1 TC1 | CTG-1 | 13.8 kV vacuum breaker trip coil | ABB ADVAC |   | 1-5 | Trip coil (monitoring gives no relief) | Verify the trip coil can operate the breaker | 2025-03-08 | Control room log | Control room log, 03/08/2025 05:20 | "52-G1 opened from DCS." | Operating log | 6 | cal. years |
| 55 | 52-G1 TC2 | CTG-1 | 13.8 kV vacuum breaker trip coil | ABB ADVAC |   | 1-5 | Trip coil (monitoring gives no relief) | Verify the trip coil can operate the breaker | 2022-10-12 | RT-22-45 | Test reports PDF, p. 21 | Tripped from R-102 OUT1, TC1 open, 43 ms. | Test sheet | 6 | cal. years |
| 56 | 52-H1 TC1 | CTG-1 | 115 kV SF6 breaker trip coil | Siemens SPS2-121 |   | 1-5 | Trip coil (monitoring gives no relief) | Verify the trip coil can operate the breaker | 2025-03-08 | Control room log | Control room log, 03/08/2025 05:20 | "52-H1 opened from DCS 05:33." | Operating log | 6 | cal. years |
| 57 | 52-H1 TC2 | CTG-1 | 115 kV SF6 breaker trip coil | Siemens SPS2-121 |   | 1-5 | Trip coil (monitoring gives no relief) | Verify the trip coil can operate the breaker | 2018-10-17 | RT-18-32 | Test reports PDF, p. 12 | Jumper, TC1 open, 31 ms. | Test sheet | 6 | cal. years |

… (62 more rows and more columns in the original file)

**Sheet: October 2026**

| October 2026 outage, 10/05 to 10/09 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One relay crew (L. Soto plus Llano), one job at a time. Job numbers and hours are from the standard job list in the outage file. The next outage is October 2027, so anything due 12/31/2026 that needs an outage has to be done this week. |   |   |   |   |   |   |   |
| 1. Cannot wait for the outage |   |   |   |   |   |   |   |
| Do by | When | Job | Work | Hours | Why | Who / crew | Notes |
| 2026-08-31 | This week or next | J16 | BAT-2 station check (volts, grounds) and internal resistance of all 10 units against the 11/14/2024 baseline | 4 | Both run out 08/31/2026. The resistance readings were already missed once in 2025. | One tech, no outage | One visit covers both. Next station check is then due 12/31/2026, next readings 02/28/2027. |
| 2026-09-30 | Mid September | J16 | BAT-1 18-month inspection, terminal and intercell resistance included. Do the station check on the same visit | 4 | The 18-month lines run out 09/30/2026. Ronald has this in outage week, five days late. | One tech, no outage | Confirm now that the micro-ohmmeter is here and in calibration. That is what broke the 2023 inspection. |
| Now | August | - | Order the DI card for DCS slot N12-S07 |   | Unit 2 relay and trip-circuit alarms have been dead since 05/20/2021. 44-week lead, so about 06/21/2027 if ordered today. | Ronald / Astrid Carpenter | WO 21-0388 was cancelled 01/18/2022 and never re-entered. Ask Astrid whether the six points could go on spare channels meanwhile: slot N11-S07 lists 8 points where the other cards list 16. |
| Now | August | - | Raise a work order for R-402 input IN104 and order the input board |   | Failed 10/20/2022. No work order exists. | Relay tech |   |
| When the board is here | September | J13 | Replace the R-402 input board channel and prove IN104 | 3 | Needs no outage, only R-401 in service. It does not fit in the week as planned. | Relay crew | Prove it by 12/31/2026, twelve years from the last time it was recorded good. If R-103 is loaded early, Wednesday afternoon opens up for this. |
| Now | August | J12 | R-103: have engineering confirm Rev 4 is still right for T1, then load and read back | 2 | T1 differential has run on the old settings since October 2022. | Relay crew, engineering, Karen | Can be loaded on line with R-103 trips cut out and Karen's OK. If not done by then, the Wednesday slot below is the backstop, before T1 is energized again at 18:00. |
| Before 10/05 | September | - | Written agreement from the TOP that the bus and line stay out until 18:00 on 10/07 |   | On 10/21/2022 the line was called back at 11:40 and 86B, R-403 and DC-4C were not done. | Control room / Karen | DC-4C cannot be done without a dead bus. Lose Wednesday and it is overdue after 12/31/2026, with no outage until October 2027. |
| Before 10/05 | September | - | Book the rental battery string for BAT-1 |   | Needed for the capacity test. | Electricians |   |
| 2. The week |   |   |   |   |   |   |   |
| Days and start times are my proposal within the window rules. Relay tests come first on Unit 2 so the trip path tests prove the wiring as left. |   |   |   |   |   |   |   |
| Day | Time | Job | Work | Crew hours | Why this week | Next due once done | Needs / notes |
| Mon 10/05 | 06:00-14:00 | J1 | R-201 generator primary relay test | 8 | OVERDUE. Last supported 04/17/2014. | 12/31/2032 | CTG-2 off. Not on Ronald's list. |
| Mon 10/05 | 14:00-16:00 | J3 | R-204 neutral overcurrent relay test, start | 2 | OVERDUE since 12/31/2024. |   | T2 out of service. Not on Ronald's list. |
| Monday total |   |   |   | 10 |   |   |   |
| Tue 10/06 | 06:00-08:00 | J3 | R-204, finish. Repeat the 100 A primary injection through CT-24 | 2 | As above. | 12/31/2032 | The injection closes the R-204 measurement line. |
| Tue 10/06 | 08:00-14:00 | J2 | R-203 transformer differential relay test | 6 | Due 12/31/2026. | 12/31/2032 | T2 out of service. Not on Ronald's list. Two hours spare after this, use them for J1 to J3 overrun. |
| Tuesday total |   |   |   | 8 |   |   |   |
| Wed 10/07 | 06:00-12:00 | J8 | DC-4C bus trip path: R-403 output through 86B to TC1 on 52-H1, 52-H2, 52-H3 and 52-L1 | 6 | 86B OVERDUE since 12/31/2022. DC-4C due 12/31/2026. | 86B 12/31/2032<br>DC-4C 12/31/2038 | Dead bus. Do it first in case the line is called back. |
| Wed 10/07 | 12:00-14:00 | J9 | 52-H1 TC2, with TC1 knife switch open | 2 | OVERDUE since 12/31/2024. | 12/31/2032 | The only day CTG-1 is off. Not on Ronald's list. |
| Wed 10/07 | 14:00-16:00 | J12 | R-103: load settings Rev 4 and read back | 2 | Open deficiency D-1. | 12/31/2038 | Only if not already done on line. Two hours spare before the bus goes back at 18:00. |
| Wednesday total |   |   |   | 10 |   |   |   |
| Thu 10/08 | 06:00-09:00 | J10 | 63SPR-T2 pulse test through to 86T2 | 3 | Due 12/31/2026. | 12/31/2032 | T2 dead and grounded. Not on Ronald's list. |
| Thu 10/08 | 09:00-15:00 | J6 | DC-2A trip path A: R-201, R-203, R-204 through 86G2, 86T2 and auxiliaries to 52-G2 TC1, 52-H2 TC1 and TC2, coils one at a time | 6 | 52-H2 TC2 OVERDUE since 12/31/2024. DC-2A and 86T2 due 12/31/2026. | DC-2A 12/31/2038<br>Coils, lockouts 12/31/2032 | Not on Ronald's list. 52-H2 must be isolated from the live bus before it is closed for test. T2 is grounded. |
| Thu 10/08 | 15:00-16:00 | J7 | DC-2B trip path B, start | 1 | Due 12/31/2026. |   | Not on Ronald's list. |
| Thursday total |   |   |   | 10 |   |   |   |
| Fri 10/09 | 06:00-10:00 | J7 | DC-2B: R-202 through 94B-2 to 52-G2 TC2 and 52-H2 TC2, finish | 4 | As above. | DC-2B 12/31/2038<br>Coils 12/31/2032 | Same isolation for 52-H2. |
| Fri 10/09 | 10:00-16:00 | J4 | R-403 bus differential relay test | 6 | Due 12/31/2026. | 12/31/2038 | Bus may be hot, R-403 cut out, line relays cover. Put last on purpose: if Unit 2 work runs over, this can move to the next week. |
| Friday total |   |   |   | 10 |   |   |   |
| Week total |   |   |   | 48 | of 52 crew hours in the window (10 + 10 + 12 + 10 + 10) |   |   |
| 3. Alongside and after |   |   |   |   |   |   |   |
| When | Window | Job | Work | Crew hours | Why | Next due once done | Notes |
| Mon 10/05 | 06:00-20:00 | J15 | BAT-1 capacity test |   | Due 12/31/2026. | 12/31/2032 | 14 hours, electricians, no relay crew. Any day but Wednesday. Monday keeps it off the trip-test days and leaves room to slip. |
| From Sat 10/10 | CTG-2 loaded | J11 | CT-21 and R-201: in-service readings (CT-21, CT-22, VT-2) against DCS | 1 | CT-21 due 12/31/2026. Closes the R-201 measurement line, OVERDUE. | CT-21 12/31/2038<br>R-201 12/31/2032 | Do it the first day Unit 2 is loaded. |
| From Sat 10/10 | CTG-2 loaded | J11 | R-203: in-service readings (CT-23, CT-22, operate current) | 1 | R-203 measurement line due 12/31/2026. | 12/31/2032 | Part 3 of the test form. |
| From Sat 10/10 | All units loaded | J11 | CT-B and R-403: CT secondary current at each of the four 115 kV breakers against line and unit metering | 1 | CT-B and the R-403 measurement line due 12/31/2026. | 12/31/2038 | R-403 is high-impedance and reads near zero in service, so a relay display reading alone is not enough. |
| 4. Ronald's penciled list, line by line |   |   |   |   |   |   |   |
| Item | Verdict | Job | Reason | His hours | Evidence | Hours released | Notes |
| R-301A to F | COMES OFF | J14 | Retired October 2022. The relays were removed and tagged for disposal. | 12 | LR-22-1018; WO 22-0405; CDC-E-101 rev 7 note 5 | 12 |   |
| 86T1 | COMES OFF | J9 | Operated by R-103 on the 06/17/2023 trip. Next due 12/31/2029. | 2 | SER download 1; log 06/17/2023 18:42 | 2 |   |
| 52-L1 TC2 | COMES OFF | J9 | Opened by R-402 on the 05/26/2024 line fault, R-401 cut out. Next due 12/31/2030. | 2 | SER downloads 2 and 3; log 05/26/2024 16:08 | 2 |   |
| 52-G3 TC1 | COMES OFF | J9 | Tripped through 86G3 07/22/2025, opened from DCS 03/07/2026. Next due 12/31/2032. | 2 | SER download 4; log 07/22/2025 and 03/07/2026 | 2 |   |
| CT/VT, 18 sets | 16 COME OFF, 2 STAY | J11 | Sixteen sets are proven by later relay tests. CT-21 and CT-B are not. Both are read after start-up, not in the week. | 18 | See CT and VT lines of the record | 16 | CT-21 and CT-B are in section 3. |
| R-403 | STAYS | J4 | Last tested 11/06/2014. Due 12/31/2026. | 6 | CR-2014 | 0 | Friday. |
| DC-4C | STAYS | J8 | Last tested 11/06/2014. Due 12/31/2026. Also clears 86B, which the tracker showed as done. | 6 | CR-2014; RT-22-49 | 0 | Wednesday, first job. |
| BAT-1 capacity test | STAYS | J15 | Due 12/31/2026. |   | Battery log, 10/20/2020 |   | Monday. Electricians. |
| BAT-1 18-month | MOVES UP | J16 | Due 09/30/2026, before the outage. |   | Battery log, 03/25/2025 |   | September. |
| Total |   |   |   | 48 |   | 34 | Of his 48 hours, 34 come off, 12 stay in the week (R-403, DC-4C) and 2 move to after start-up. 36 hours he did not have go in. |
| 5. After this October |   |   |   |   |   |   |   |
| If everything above is done, nothing outage-dependent falls due in 2027. The next group is due 12/31/2028: 86G1, 52-G1 TC2 and 63SPR-T1 on Unit 1; R-202 on Unit 2; 86T3, 63SPR-T3, 52-H3 TC1 and TC2, R-303, R-304, CT-33 and CT-34 on Unit 3; and 52-L1 TC1. Unless an October 2028 outage is certain, … |   |   |   |   |   |   |   |

**Sheet: Deficiencies**

| Open deficiencies and record problems |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| As of 08/17/2026. None of the three deficiencies has an open work order, which PSMP section 7 requires. |   |   |   |   |   |   |
| 1. Open deficiencies (unresolved maintenance issues) |   |   |   |   |   |   |
| No. | Component | What is wrong | How we know | Open since | What happened to it | What is needed |
| D-1 | R-103, T1 GSU differential | The relay is running Rev 3. Rev 4, issued 06/20/2022 for the T1 review (DETC to tap 4, inrush restraint), was never loaded. Differences: O87P 0.3 to 0.25 pu, SLP2 50 to 60 %, PCT2 15 to 12 %. | Settings log, R-103 Rev 4. RT-22-44 (10/11/2022) used Rev 3 and compared with file R-103\_R3.rdb. SER download 1 (06/17/2023) lists Rev 3 in effect. Nothing later shows a load. | 2022-10-14 | WO 22-0417 "Load settings Rev 4" was closed 10/14/2022 with "Closed with relay test". | New work order. Engineering confirms Rev 4 still fits T1 and its tap. Load and read back (J12, 2 h), on line with Karen's OK or Wed 10/07 at the latest. |
| D-2 | R-402, input IN104 | CCVT fuse-fail / 89-L1a input is intermittent and drops out at 105 V dc. It feeds loss-of-potential supervision. | LR-22-1021 part 2 and remarks. RT-23-15: "IN104 still flickering". SER download 2 shows it dropping out three times on 05/26/2024. | 2022-10-20 | Llano left it in service and asked the plant to raise a work order. None is in the CMMS. | New work order, input board, repair (J13, 3 h) with R-401 in service. No outage needed. |
| D-3 | Unit 2 alarm path ALM-2: R-201, R-202, R-203, R-204, DC-2A, DC-2B | A relay failure or an open trip path on Unit 2 raises no alarm. DCS slot N12-S07 has no card and its points are off scan. | SAT May 2021: NOT TESTED, "No card in slot". Alarm point list 08/12/2026: scan OFF. ECN-21-07 still open. RT-22-12: "Nothing in control room (HS)". | 2021-05-20 | The card was moved to N12-S03 for lube oil permissives. Replacement WO 21-0388 cancelled 01/18/2022, "Re-enter in new year". The ECN still says "Card on order". | New purchase (44 weeks), fit, put on scan, prove all six points and record it. Until then have operators look at the Unit 2 relay status lights and TPS flags every shift. That helps reliability but does not earn back the monitored interval. |
| 2. Problems in the paperwork |   |   |   |   |   |   |
| No. | Document | What is wrong | How we know | Dated | Effect | What is needed |
| P-1 | LR-20-1014 (Llano) | Headed R-201. It is R-101's second-day sheet. | Serial 2014108417, ID string CTG-1 GEN PRI, CT-11, CT-12, VT-1, DCS II-1101A. LR-20-1013 points to it. Log 10/14/2020: CTG-1 out, CTG-2 at 44 MW. | 2020-10-14 | R-201 has no test since 2014. R-101 is only complete if the sheet is read as R-101. | Llano to issue a corrected report. Keep both. |
| P-2 | WO 22-0163, Unit 2 trip checks | Closed "Trip checks done per DG, paperwork to follow". It never did, and only part was done. | Log 04/14/2022 08:55 to 18:00 and 04/16/2022 07:10. | 2022-05-31 | Supports nothing by itself. 86G2 and both 52-G2 coils stand on the log. 86T2 and both 52-H2 coils were not done that day. | Annotate the work order. |
| P-3 | WO 22-0431, 86B trip test | Closed "Complete". The test was not done. | RT-22-49: 86B, R-403 and DC-4C NOT DONE. Log 10/21/2022 11:40. | 2022-10-24 | 86B has been overdue since 12/31/2022 and looked current. | Annotate the work order. |
| P-4 | WO 24-0391, BAT-1 station check | Closed with no check done, 0 hours. | Closing comment "Closed to clear month end". Battery log has no entry between 07/18 and 12/09/2024. | 2024-11-26 | The November 2024 check was missed. | Annotate the work order. |
| P-5 | Statement of D. Garcia | Only part of point 1 holds up. | (1) Log backs 86G2 and both 52-G2 coils, not 86T2 or 52-H2. (2) No Unit 2 relay work in October 2024: log 10/08/2024, WO 24-0352. (3) 86B: RT-22-49. (4) Right that there is no water to check, but sealed batteries need resistance readings every six months: Table 1-4(b). | 2026-08-11 | Not used on its own for any date. | Move the signed copy from Ronald's drawer to the compliance file. |
| P-6 | PSMP Rev 5, section 5 | Says every microprocessor relay and unit trip circuit is monitored. Not true for Unit 2 since 05/20/2021. | See D-3. | 2017-04-03 | The program and the plant disagree. | Priya and Ronald to decide on an exception or a revision. |
| P-7 | Tracker, DC supply sheet | BAT-2 still described as flooded lead-acid, 60 cells. | WO 24-0377: 10 x 12 V sealed AGM units. | 2024-11-14 | Wrong table was being followed, so the six-month readings were missed. | Corrected in this record. Change the PM in the CMMS. |
| Also open in the CMMS: WO 26-0307, cover gaskets for the HEA lockout relays (opened 06/10/2026). Not a deficiency, but worth having in hand before 86B, 86G2 and 86T2 are worked in October. |   |   |   |   |   |   |

**Sheet: Missed intervals**

| Intervals missed since 01/01/2021 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each one is a possible PRC-005 noncompliance for Priya to assess. Days late run to the date done, or to the as-of date if still open. |   |   |   |   |   |   |   |   |
| No. | Component | Activity | Was due | Done | Days late | State | Evidence | How it happened |
| M-1 | R-201 | Settings, inputs/outputs, measurement | 2021-05-20 | Not done | 1915 | STILL OPEN | CR-2014; LR-20-1014 is R-101; DCS SAT and ECN-21-07 | Monitoring was lost 05/20/2021 with the last test seven years old and a six-year interval. The tracker showed a 2020 test that belongs to R-101. Date shown is the day monitoring was lost. |
| M-2 | R-204 | Settings, inputs/outputs, measurement | 2024-12-31 | Not done | 594 | STILL OPEN | RT-18-09; log 10/08/2024; WO 24-0352 | Carried at twelve years after monitoring was lost. CTG-2 was out in October 2024 and the test was not done. |
| M-3 | 86B | Lockout electrical operation | 2022-12-31 | Not done | 1325 | STILL OPEN | RT-16-25; RT-22-49; WO 22-0431 | Bus was handed back early 10/21/2022. The work order was closed anyway, so nobody rescheduled. |
| M-4 | 52-H1 TC2 | Trip coil | 2024-12-31 | Not done | 594 | STILL OPEN | RT-18-32; RT-22-45; CDC-E-101 note 2 | Left for another time in 2022, then credited from the 2023 trip, which cannot tell the coils apart. |
| M-5 | 52-H2 TC2 | Trip coil | 2024-12-31 | Not done | 594 | STILL OPEN | RT-18-10; log 04/14 and 04/16/2022 | Recorded as done 04/14/2022. 52-H2 never opened that outage. |
| M-6 | BAT-1 | Four-month checks: volts, electrolyte, grounds | 2024-11-30 | 2024-12-09 | 9 | CLOSED LATE | Battery log; WO 24-0391; log 11/26/2024 | Crew on the HRSG B leak. The work order was closed without the check. |
| M-7 | BAT-1 | 18-month: terminal and intercell connection resistance | 2023-09-30 | 2025-03-25 | 542 | CLOSED LATE | Battery log; WO 23-0363 | Micro-ohmmeter out for calibration on 09/26/2023. The rest of that inspection was done in time. |
| M-8 | BAT-2 | Six-month internal resistance of each unit | 2025-05-31 | 2026-02-10 | 255 | CLOSED LATE | Battery log, sheet "BAT-2 ohmic"; WO 24-0377 | New sealed battery kept on the old flooded-battery schedule. |
| Checked and found in time: every other line of the record whose interval ended between 01/01/2021 and today, using the last and earlier performances shown there. BAT-2 ground checks looked missing from February to December 2023 because the short form had no space for them; the yard house rounds in … |   |   |   |   |   |   |   |   |

**Sheet: Battery 4-month**

| Station battery checks, every four calendar months |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| October 2020 (the last check before the audit period) to today. A check in one month is due again by the end of the fourth month after it. Due dates and lateness are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BAT-1, plant 125 V, C&amp;D KCR-13 vented lead-acid, 60 cells: volts, electrolyte level, grounds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery | Date | By | Volts dc | Charger amps | Electrolyte level | Bus to ground (+ / -) | Work order | Source | Volts and level due by | Days late | Grounds due by | Days late | Remarks |
| BAT-1 | 2020-10-27 | D. Garcia | 133.9 | 5.6 | All between lines | +65 / -68 | 20-0427 | Battery log, BC-1 rev B |   |   |   |   |   |
| BAT-1 | 2021-01-19 | D. Garcia | 133.6 | 7.7 | 3 low, topped up | +64 / -66 | 21-0004 | Battery log, BC-1 rev B | 2021-02-28 | 0 | 2021-02-28 | 0 |   |
| BAT-1 | 2021-04-20 | D. Garcia | 134.2 | 5.4 | 3 low, topped up | +64 / -68 | 21-0159 | Battery log, BC-1 rev B | 2021-05-31 | 0 | 2021-05-31 | 0 |   |
| BAT-1 | 2021-07-13 | D. Garcia | 134.3 | 9.8 | All between lines | +68 / -65 | 21-0410 | Battery log, BC-1 rev B | 2021-08-31 | 0 | 2021-08-31 | 0 |   |
| BAT-1 | 2021-10-12 | D. Garcia | 134.4 | 8.6 | 3 low, topped up | +65 / -65 | 21-0473 | Battery log, BC-1 rev B | 2021-11-30 | 0 | 2021-11-30 | 0 |   |
| BAT-1 | 2022-01-04 | D. Garcia | 134.4 | 7.3 | All between lines | +66 / -64 | 21-0522 | Battery log, BC-1 rev B | 2022-02-28 | 0 | 2022-02-28 | 0 |   |
| BAT-1 | 2022-05-27 | D. Garcia | 133.9 | 7 | All between lines | +66 / -68 | 22-0314 | Battery log, BC-1 rev B | 2022-05-31 | 0 | 2022-05-31 | 0 | Held up by outage close-out |
| BAT-1 | 2022-08-16 | D. Garcia | 134.6 | 7.6 | 3 low, topped up | +68 / -64 | 22-0436 | Battery log, BC-1 rev B | 2022-09-30 | 0 | 2022-09-30 | 0 |   |
| BAT-1 | 2022-11-08 | L. Soto | 134.1 | 5.5 | All between lines | +64 / -66 | 22-0453 | Battery log, BC-1 rev B | 2022-12-31 | 0 | 2022-12-31 | 0 |   |
| BAT-1 | 2023-02-14 | L. Soto | 134.3 | 10.6 | All between lines | +67 / -68 | 23-0061 | Battery log, BC-1 rev B | 2023-03-31 | 0 | 2023-03-31 | 0 |   |
| BAT-1 | 2023-05-09 | L. Soto | 133.4 | 8.8 | 3 low, topped up | +64 / -65 | 23-0186 | Battery log, BC-1 rev B | 2023-06-30 | 0 | 2023-06-30 | 0 |   |
| BAT-1 | 2023-08-22 | D. Garcia | 133.5 | 6.2 | All between lines | +67 / -64 | 23-0319 | Battery log, BC-1 rev B | 2023-09-30 | 0 | 2023-09-30 | 0 |   |
| BAT-1 | 2023-12-19 | L. Soto | 133.9 | 5.4 | 3 low, topped up | +65 / -68 | 23-0451 | Battery log, BC-1 rev B | 2023-12-31 | 0 | 2023-12-31 | 0 |   |
| BAT-1 | 2024-03-12 | L. Soto | 134.2 | 9.8 | 3 low, topped up | +67 / -66 | 24-0091 | Battery log, BC-1 rev B | 2024-04-30 | 0 | 2024-04-30 | 0 |   |
| BAT-1 | 2024-07-18 | L. Soto | 133.8 | 9.2 | All between lines | +67 / -64 | 24-0286 | Battery log, BC-1 rev B | 2024-07-31 | 0 | 2024-07-31 | 0 |   |
| BAT-1 | 2024-12-09 | L. Soto | 134.1 | 4.8 | All between lines | +67 / -64 | None | Battery log, BC-1 rev B | 2024-11-30 | 9 | 2024-11-30 | 9 | MISSED 11/30/2024. WO 24-0391 was closed 11/26 without a check. Control room rounds of 10/25 and 11/08/2024 give no voltage. |
| BAT-1 | 2025-03-25 | D. Garcia | 133.6 | 10.5 | All between lines | +65 / -67 | 25-0100 | Battery log, BC-1 rev B | 2025-04-30 | 0 | 2025-04-30 | 0 |   |
| BAT-1 | 2025-06-17 | D. Garcia | 134.3 | 10 | All between lines | +65 / -66 | 25-0216 | Battery log, BC-1 rev B | 2025-07-31 | 0 | 2025-07-31 | 0 |   |
| BAT-1 | 2025-09-16 | D. Garcia | 133.6 | 4.1 | All between lines | +64 / -68 | 25-0345 | Battery log, BC-1 rev B | 2025-10-31 | 0 | 2025-10-31 | 0 |   |
| BAT-1 | 2025-12-11 | L. Soto | 133.8 | 9.8 | All between lines | +67 / -67 | 25-0457 | Battery log, BC-1 rev B | 2026-01-31 | 0 | 2026-01-31 | 0 |   |
| BAT-1 | 2026-03-10 | L. Soto | 133.9 | 5.3 | All between lines | +67 / -66 | 26-0115 | Battery log, BC-1 rev B | 2026-04-30 | 0 | 2026-04-30 | 0 |   |
| BAT-1 | 2026-06-11 | L. Soto | 133.4 | 5.6 | 3 low, topped up | +66 / -67 | 26-0295 | Battery log, BC-1 rev B | 2026-07-31 | 0 | 2026-07-31 | 0 |   |
| BAT-1 | Next |   |   |   |   |   |   |   | 2026-10-31 |   | 2026-10-31 |   | Next check due. Do it with the 18-month inspection in September. |
| BAT-2, yard house 125 V: volts and grounds (and electrolyte level until the KCR-7 set was replaced in 11/2024) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery | Date | By | Volts dc | Charger amps | Electrolyte level | Bus to ground (+ / -) | Work order | Source | Volts and level due by | Days late | Grounds due by | Days late | Remarks |
| BAT-2 | 2020-10-28 | D. Garcia | 134.4 | 10.1 | All between lines | +65 / -66 | 20-0425 | Battery log, BC-2 rev B |   |   |   |   |   |
| BAT-2 | 2021-01-20 | D. Garcia | 134.3 | 6.1 | 3 low, topped up | +65 / -65 | 21-0006 | Battery log, BC-2 rev B | 2021-02-28 | 0 | 2021-02-28 | 0 |   |
| BAT-2 | 2021-04-21 | D. Garcia | 134.3 | 10.7 | 3 low, topped up | +64 / -67 | 21-0166 | Battery log, BC-2 rev B | 2021-05-31 | 0 | 2021-05-31 | 0 |   |
| BAT-2 | 2021-07-14 | D. Garcia | 133.7 | 9.5 | All between lines | +68 / -66 | 21-0412 | Battery log, BC-2 rev B | 2021-08-31 | 0 | 2021-08-31 | 0 |   |
| BAT-2 | 2021-11-09 | D. Garcia | 134 | 6.9 | All between lines | +66 / -67 | 21-0491 | Battery log, BC-2 rev B | 2021-11-30 | 0 | 2021-11-30 | 0 |   |
| BAT-2 | 2022-02-15 | D. Garcia | 134.2 | 6.7 | All between lines | +68 / -65 | 22-0050 | Battery log, BC-2 rev B | 2022-03-31 | 0 | 2022-03-31 | 0 |   |
| BAT-2 | 2022-05-26 | D. Garcia | 134.2 | 6.7 | All between lines | +68 / -67 | 22-0278 | Battery log, BC-2 rev B | 2022-06-30 | 0 | 2022-06-30 | 0 |   |
| BAT-2 | 2022-08-17 | D. Garcia | 134.5 | 8.9 | All between lines | +66 / -64 | 22-0435 | Battery log, BC-2 rev B | 2022-09-30 | 0 | 2022-09-30 | 0 |   |
| BAT-2 | 2022-11-09 | D. Garcia | 134.6 | 8.6 | All between lines | +65 / -65 | 22-0461 | Battery log, BC-2 rev B | 2022-12-31 | 0 | 2022-12-31 | 0 |   |
| BAT-2 | 2023-02-15 | D. Garcia | 134.3 | 6.9 | All between lines | Not recorded | 23-0051 | Battery log, BC-2 rev C | 2023-03-31 | 0 |   |   | New short form BC-2 rev C |
| BAT-2 | 2023-03-19 | L. Graham | 134 | 6 |   | +66 / -67 | - | Control room log |   |   | 2023-03-31 | 0 | Log 02:10. "no grounds". Closes the gap left by the short form. |
| BAT-2 | 2023-05-10 | D. Garcia | 134.4 | 4 | 3 low, topped up | Not recorded | 23-0191 | Battery log, BC-2 rev C | 2023-06-30 | 0 |   |   |   |
| BAT-2 | 2023-07-08 | L. Graham | 133.8 | 5 |   | +67 / -66 | - | Control room log |   |   | 2023-07-31 | 0 | Log 03:25. "no grounds". Closes the gap left by the short form. |
| BAT-2 | 2023-08-23 | L. Soto | 133.4 | 10.6 | All between lines | Not recorded | 23-0322 | Battery log, BC-2 rev C | 2023-09-30 | 0 |   |   |   |
| BAT-2 | 2023-11-21 | L. Graham | 134.1 | 7 |   | +65 / -68 | - | Control room log |   |   | 2023-11-30 | 0 | Log 01:50. "no grounds". Closes the gap left by the short form. |
| BAT-2 | 2023-12-20 | L. Soto | 134 | 10.5 | 3 low, topped up | Not recorded | 23-0455 | Battery log, BC-2 rev C | 2023-12-31 | 0 |   |   |   |
| BAT-2 | 2024-03-13 | D. Garcia | 134.3 | 5.4 | All between lines | +67 / -67 | 24-0086 | Battery log, BC-2 rev D | 2024-04-30 | 0 | 2024-03-31 | 0 | Form back to the old layout |
| BAT-2 | 2024-06-12 | L. Soto | 134.6 | 10.7 | All between lines | +66 / -64 | 24-0223 | Battery log, BC-2 rev D | 2024-07-31 | 0 | 2024-07-31 | 0 |   |
| BAT-2 | 2024-09-10 | D. Garcia | 133.8 | 5.4 | All between lines | +68 / -68 | 24-0379 | Battery log, BC-2 rev D | 2024-10-31 | 0 | 2024-10-31 | 0 |   |
| BAT-2 | 2024-11-14 | L. Soto | 136.2 | 9.5 | n/a | +67 / -67 | 24-0377 | Battery log, BC-2 rev D | 2025-01-31 | 0 | 2025-01-31 | 0 | New sealed battery, first check. Rental string carried the bus during the swap. Electrolyte level no longer applies. |
| BAT-2 | 2025-02-19 | D. Garcia | 135.7 | 10.3 | n/a | +65 / -65 | 25-0046 | Battery log, BC-2 rev D | 2025-03-31 | 0 | 2025-03-31 | 0 |   |
| BAT-2 | 2025-06-18 | D. Garcia | 135.6 | 5.8 | n/a | +65 / -66 | 25-0210 | Battery log, BC-2 rev D | 2025-06-30 | 0 | 2025-06-30 | 0 |   |
| BAT-2 | 2025-09-17 | D. Garcia | 135.7 | 9.8 | n/a | +67 / -65 | 25-0347 | Battery log, BC-2 rev D | 2025-10-31 | 0 | 2025-10-31 | 0 |   |
| BAT-2 | 2025-12-12 | D. Garcia | 135.8 | 10.9 | n/a | +67 / -65 | 25-0453 | Battery log, BC-2 rev D | 2026-01-31 | 0 | 2026-01-31 | 0 |   |
| BAT-2 | 2026-04-22 | L. Soto | 135.7 | 4.1 | n/a | +67 / -68 | 26-0180 | Battery log, BC-2 rev D | 2026-04-30 | 0 | 2026-04-30 | 0 |   |
| BAT-2 | Next |   |   |   |   |   |   |   | 2026-08-31 |   | 2026-08-31 |   | Next check due. Before the October outage. |

**Sheet: Battery tests**

| Battery 18-month inspections, internal resistance and capacity tests |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the last performance before 01/01/2021 to today. Calculated the same way as the record: 18 or 6 calendar months to month end, calendar years to 12/31. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BAT-1 18-month inspection (Table 1-4(a)) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery | Date | By | Float volts | Continuity | Terminal, worst (micro-ohm) | Intercell / unit, worst (micro-ohm) | Cells / cases | Rack | Inspection due by | Days late | Resistance due by | Days late | Remarks |
| BAT-1 | 2020-09-29 | D. Garcia | 133.8 | OK | 28 | 26 | Plates and jars OK | OK |   |   |   |   | WO 20-0386. |
| BAT-1 | 2022-03-22 | D. Garcia | 133.8 | OK | 32 | 24 | Plates and jars OK | OK | 2022-03-31 | 0 | 2022-03-31 | 0 | WO 22-0124. |
| BAT-1 | 2023-09-26 | L. Soto | 134.1 | OK | Not measured | Not measured | Plates and jars OK | OK | 2023-09-30 | 0 |   |   | WO 23-0363. Micro-ohmmeter out for cal, will catch the straps later. Resistance due 09/30/2023 not measured. |
| BAT-1 | 2025-03-25 | L. Soto | 134 | OK | 31 | 24 | Plates and jars OK | OK | 2025-03-31 | 0 | 2023-09-30 | 542 | WO 25-0101.  Straps first measured again here: MISSED INTERVAL. |
| BAT-1 | Next |   |   |   |   |   |   |   | 2026-09-30 |   | 2026-09-30 |   | Next inspection due. Before the October outage. |
| BAT-2 18-month inspection (Table 1-4(a) to 11/2024, then Table 1-4(b)) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery | Date | By | Float volts | Continuity | Terminal, worst (micro-ohm) | Intercell / unit, worst (micro-ohm) | Cells / cases | Rack | Inspection due by | Days late | Resistance due by | Days late | Remarks |
| BAT-2 | 2020-11-17 | D. Garcia | 134.1 | OK | 27 | 32 | Plates and jars OK | OK |   |   |   |   | WO 20-0457. |
| BAT-2 | 2022-05-26 | D. Garcia | 133.7 | OK | 30 | 25 | Plates and jars OK | OK | 2022-05-31 | 0 | 2022-05-31 | 0 | WO 22-0301. |
| BAT-2 | 2023-11-15 | L. Soto | 133.9 | OK | 21 | 34 | Plates and jars OK | OK | 2023-11-30 | 0 | 2023-11-30 | 0 | WO 23-0418. |
| BAT-2 | 2024-11-14 | L. Soto | 135.7 | OK | 29 | 33 | Sealed, cases OK | OK | 2025-05-31 | 0 | 2025-05-31 | 0 | WO 24-0377. Acceptance at installation. |
| BAT-2 | 2026-02-10 | L. Soto | 135.4 | OK | 28 | 25 | Sealed, cases OK | OK | 2026-05-31 | 0 | 2026-05-31 | 0 | WO 26-0071. |
| BAT-2 | Next |   |   |   |   |   |   |   | 2027-08-31 |   | 2027-08-31 |   | Next inspection due. |
| BAT-2 internal resistance, every six calendar months (Table 1-4(b)) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Midtronics CAD-5200. Baseline 11/14/2024 by A. Patel. 02/10/2026 by L. Soto, WO 26-0071. Readings in milliohm. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Serial | Baseline 11/14/2024 | 02/10/2026 | Change |   |   |   |   |   |   |   |   |   |
| 1 | EPX-2409110 | 3.15 | 3.28 | 0.0413 |   |   |   |   |   |   |   |   |   |
| 2 | EPX-2409113 | 3.1 | 3.22 | 0.0387 |   |   |   |   |   |   |   |   |   |
| 3 | EPX-2409116 | 3.16 | 3.31 | 0.0475 |   |   |   |   |   |   |   |   |   |
| 4 | EPX-2409119 | 3.04 | 3.05 | 0.0033 |   |   |   |   |   |   |   |   |   |
| 5 | EPX-2409122 | 3.05 | 3.17 | 0.0393 |   |   |   |   |   |   |   |   |   |
| 6 | EPX-2409125 | 3.07 | 3.2 | 0.0423 |   |   |   |   |   |   |   |   |   |
| 7 | EPX-2409128 | 3.09 | 3.24 | 0.0485 |   |   |   |   |   |   |   |   |   |
| 8 | EPX-2409131 | 3.12 | 3.15 | 0.0096 |   |   |   |   |   |   |   |   |   |
| 9 | EPX-2409134 | 3.06 | 3.08 | 0.0065 |   |   |   |   |   |   |   |   |   |
| 10 | EPX-2409137 | 3.12 | 3.26 | 0.0449 |   |   |   |   |   |   |   |   |   |
| Worst |   |   |   | 0.0485 |   |   |   |   |   |   |   |   |   |
| Round | Due by | Done | Days late | Remarks |   |   |   |   |   |   |   |   |   |
| Baseline |   | 2024-11-14 |   | New battery |   |   |   |   |   |   |   |   |   |
| 1 | 2025-05-31 | 2026-02-10 | 255 | MISSED INTERVAL |   |   |   |   |   |   |   |   |   |
| Next | 2026-08-31 |   |   | Cannot wait |   |   |   |   |   |   |   |   |   |
| Capacity tests |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery | Date | By | Type | Rate | End volts | Capacity | Table / interval | Next due | Remarks |   |   |   |   |
| BAT-1 | 2020-10-20 | A. Patel, Llano | Performance | 8 h | 1.75 V/cell | 97% | 1-4(a), 6 cal. years | 2026-12-31 | WO 20-0391. Rental string carried the bus. No ohmic readings taken, so no baseline exists for this battery. |   |   |   |   |
| BAT-2 | 2019-11-20 | A. Patel, Llano | Performance | 8 h | 1.75 V/cell | 94% | 1-4(a), 6 cal. years | Closed | Old KCR-7 set, removed 11/2024, inside its interval. Says nothing about the sealed battery there now. |   |   |   |   |

**Sheet: Tracker differences**

| Every tracker entry against this record |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Components sheet and DC supply sheet of the tracker last saved 02/27/2026. Entries where evidence, class or interval changed come first, then those where only the due date moved, then those that agree. Tracker status is as it showed on 02/27/2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Comp. ID | Tracker row | What differs | Tracker: class | Interval | Last done | Source | Next due | Status | Record: class | Interval | Last supported | Document | Next due | Status | Why |
| R-201 | 10 | Class, interval, last done, source, due date | Monitored | 12 yr | 10/14/2020 | LR-20-1014 | 10/14/2032 | OK | Unmonitored | 6 yr | 04/17/2014 | CR-2014 | 12/31/2020 | OVERDUE | LR-20-1014 is R-101's sheet (serial, ID string, CT-11, log). Nothing after CR-2014 supports R-201. Also unmonitored since 05/20/2021, so six years. |
| R-204 | 13 | Class, interval, due date | Monitored | 12 yr | 04/10/2018 | RT-18-09 | 04/10/2030 | OK | Unmonitored | 6 yr | 04/10/2018 | RT-18-09 | 12/31/2024 | OVERDUE | Unmonitored since 05/20/2021, so six years, not twelve. The recalled October 2024 test is contradicted by the log and WO 24-0352. |
| 86B | 35 | Last done, source, due date | Electromechanical | 6 yr | 10/21/2022 | WO 22-0431 | 10/21/2028 | OK | Lockout | 6 yr | 10/20/2016 | RT-16-25 | 12/31/2022 | OVERDUE | RT-22-49 says NOT DONE on 10/21/2022. WO 22-0431 was closed without the work. Last proof is RT-16-25. |
| 52-H1 TC2 | 39 | Last done, source, due date | Trip coil | 6 yr | 06/17/2023 | T1 trip | 06/17/2029 | OK | Trip coil | 6 yr | 10/17/2018 | RT-18-32 | 12/31/2024 | OVERDUE | The 2023 trip energized both coils at once and cannot show TC2 worked. Last proof is RT-18-32. |
| 52-H2 TC2 | 43 | Last done, source, due date | Trip coil | 6 yr | 04/14/2022 | WO 22-0163 | 04/14/2028 | OK | Trip coil | 6 yr | 04/11/2018 | RT-18-10 | 12/31/2024 | OVERDUE | Not done 04/14/2022. Trip cut-outs open, 52-H2 closed all outage. Last proof is RT-18-10. |
| R-103 | 8 | Last done, source, due date | Monitored | 12 yr | 10/11/2022 | RT-22-44 | 10/11/2034 | OK | Monitored | 12 yr | 10/28/2014<br>10/11/2022<br>10/18/2022 | CR-2014<br>RT-22-44 | 12/31/2026 | DEFICIENT (settings) | Test was done at Rev 3 after Rev 4 had been issued. Inputs, outputs and metering stand at 10/2022. Settings do not, and the last support for them is CR-2014. |
| R-402 | 24 | Last done, source, due date | Monitored | 12 yr | 10/20/2022 | LR-22-1021 | 10/20/2034 | OK | Monitored | 12 yr | 09/13/2023<br>10/20/2022<br>11/06/2014<br>10/22/2022 | RT-23-15<br>LR-22-1021<br>CR-2014 | 12/31/2026 | DEFICIENT (IN104) | Rev 3 was loaded and read back 09/13/2023, so the settings line moves up. IN104 failed the 2022 test and is carried as a deficiency. |
| ALM-2 | 78 | Evidence, due date | Alarm path | 12 yr | 05/20/2021 | DCS SAT | 05/20/2033 | OK | Alarm path | - | 04/17/2014 | CR-2014 | Before Unit 2 is called monitored again | DEFICIENT | The SAT says NOT TESTED, no card in slot. The path has been dead since 05/20/2021. |
| BAT-2 | DC 8 | Battery type, last done, due date | Flooded | 4 mo | 12/12/2025 | Batt. log | 04/12/2026 | OK | Sealed (VRLA) | 4 cal. mo | 04/22/2026 | Battery log | 08/31/2026 | DUE IN 60 DAYS | Sealed AGM battery since 11/14/2024 (WO 24-0377). Check of 04/22/2026 was not carried over. No electrolyte check applies. |
| BAT-2 | DC 10 | Battery type, activity, interval | Flooded | 6 yr | 11/20/2019 | New battery Nov 24, skip | 11/20/2025 | OK | Sealed (VRLA) | 6 cal. mo | 02/10/2026 | Battery log | 08/31/2026 | DUE IN 60 DAYS | The 2019 test was on the old set. A sealed battery needs ohmic values against baseline every 6 months, or a capacity test every 3 calendar years. |
| BAT-2 | Not there | Missing from tracker | - | - | - | - | - | - | Sealed (VRLA) | 6 cal. mo | 02/10/2026 | Battery log | 08/31/2026 | DUE IN 60 DAYS | Internal resistance of every unit, every 6 months, is required for sealed batteries whichever performance route is chosen. |
| R-203 | 12 | Class, interval, last done, due date | Monitored | 12 yr | 04/15/2020 | RT-20-07 | 04/15/2032 | OK | Unmonitored | 6 yr | 04/15/2020<br>04/20/2020 | RT-20-07 | 12/31/2026 | DUE THIS YEAR | Unmonitored since 05/20/2021, so six years, not twelve. Due this year instead of 2032. |
| 63SPR-T2 | 27 | Interval, due date | Unmonitored | 12 yr | 04/16/2020 | RT-20-08 | 04/16/2032 | OK | Fault pressure relay | 6 yr | 04/16/2020 | RT-20-08 | 12/31/2026 | DUE THIS YEAR | Table 5 gives fault pressure relays six calendar years, not twelve. Due this year instead of 2032. |
| 86T2 | 32 | Last done, source, due date | Electromechanical | 6 yr | 04/14/2022 | WO 22-0163 | 04/14/2028 | OK | Lockout | 6 yr | 04/16/2020 | RT-20-08 | 12/31/2026 | DUE THIS YEAR | Not done 04/14/2022. The log shows 86G2 and 52-G2 only. Last proof is RT-20-08. |
| DC-2A | 69 | Class, interval, due date | Monitored | N/A | 04/17/2014 | CR-2014 | N/A | OK | Unmonitored | 12 yr | 04/17/2014 | CR-2014 | 12/31/2026 | DUE THIS YEAR | Trip path supervision has not alarmed since 05/20/2021. Unmonitored, twelve years from 04/17/2014. |
| DC-2B | 70 | Class, interval, due date | Monitored | N/A | 04/17/2014 | CR-2014 | N/A | OK | Unmonitored | 12 yr | 04/17/2014 | CR-2014 | 12/31/2026 | DUE THIS YEAR | Trip path supervision has not alarmed since 05/20/2021. Unmonitored, twelve years from 04/17/2014. |
| BAT-1 | DC 5 | Last done, due date | Flooded | 4 mo | 12/11/2025 | Batt. log | 04/11/2026 | OK | Vented (VLA) | 4 cal. mo | 06/11/2026 | Battery log | 10/31/2026 | DUE THIS YEAR | Checks of 03/10 and 06/11/2026 were not carried over. Months run to month end. |
| R-101 | 6 | Last done, source, due date | Monitored | 12 yr | 10/13/2020 | LR-20-1013 | 10/13/2032 | OK | Monitored | 12 yr | 10/13/2020<br>10/14/2020<br>10/19/2020 | LR-20-1013<br>LR-20-1014 | 12/31/2032 | CURRENT | Elements were 10/13/2020, but inputs/outputs, alarm and metering were done 10/14 and 10/19/2020 on LR-20-1014, which the tracker gave to R-201. |
| R-202 | 11 | Class, interval, last done, due date | Monitored | 12 yr | 04/12/2022 | RT-22-12 | 04/12/2034 | OK | Unmonitored | 6 yr | 04/12/2022<br>04/18/2022 | RT-22-12 | 12/31/2028 | CURRENT | Unmonitored since 05/20/2021 (no alarm card), so six years, not twelve. Test date stands. |
| 63SPR-T1 | 26 | Interval, due date | Unmonitored | 12 yr | 10/12/2022 | RT-22-45 | 10/12/2034 | OK | Fault pressure relay | 6 yr | 10/12/2022 | RT-22-45 | 12/31/2028 | CURRENT | Table 5 gives fault pressure relays six calendar years, not twelve. |
| 63SPR-T3 | 28 | Interval, due date | Unmonitored | 12 yr | 10/19/2022 | LR-22-1019 | 10/19/2034 | OK | Fault pressure relay | 6 yr | 10/19/2022 | LR-22-1019 | 12/31/2028 | CURRENT | Table 5 gives fault pressure relays six calendar years, not twelve. |
| 86T1 | 30 | Last done, source, due date | Electromechanical | 6 yr | 10/17/2018 | RT-18-32 | 10/17/2024 | OVERDUE | Lockout | 6 yr | 06/17/2023 | SER download 1; control room log | 12/31/2029 | CURRENT | Real trip 06/17/2023: R-103 rolled 86T1, recorded by the relay and the log. The tracker used that trip for the 52-H1 coils but not for 86T1. |
| 86G2 | 31 | Source, due date | Electromechanical | 6 yr | 04/14/2022 | WO 22-0163 | 04/14/2028 | OK | Lockout | 6 yr | 04/14/2022 | Control room log | 12/31/2028 | CURRENT | Date stands, source changes. WO 22-0163 has no sheet behind it; the control room log records the operation. |
| 86G3 | 33 | Last done, source, due date | Electromechanical | 6 yr | 10/19/2022 | LR-22-1019 | 10/19/2028 | OK | Lockout | 6 yr | 07/22/2025 | SER download 4; control room log | 12/31/2031 | CURRENT | Real trip 07/22/2025: R-301 rolled 86G3, recorded by the relay and the log. |
| 52-G1 TC1 | 36 | Last done, source, due date | Trip coil | 6 yr | 10/12/2022 | RT-22-45 | 10/12/2028 | OK | Trip coil | 6 yr | 03/08/2025 | Control room log | 12/31/2031 | CURRENT | Opened from DCS 03/08/2025, which uses TC1. |
| 52-H1 TC1 | 38 | Last done, source, due date | Trip coil | 6 yr | 06/17/2023 | T1 trip | 06/17/2029 | OK | Trip coil | 6 yr | 03/08/2025 | Control room log | 12/31/2031 | CURRENT | The 2023 trip energized both coils at once and proves neither alone. The 03/08/2025 DCS opening proves TC1. |
| 52-G2 TC1 | 40 | Last done, source, due date | Trip coil | 6 yr | 04/14/2022 | WO 22-0163 | 04/14/2028 | OK | Trip coil | 6 yr | 02/14/2026 | Control room log | 12/31/2032 | CURRENT | Opened from DCS 02/14/2026, which uses TC1. WO 22-0163 has no sheet behind it. |
| 52-G2 TC2 | 41 | Source, due date | Trip coil | 6 yr | 04/14/2022 | WO 22-0163 | 04/14/2028 | OK | Trip coil | 6 yr | 04/14/2022 | Control room log | 12/31/2028 | CURRENT | Date stands, source changes to the log entry of 04/14/2022 09:51. |
| 52-H2 TC1 | 42 | Last done, source, due date | Trip coil | 6 yr | 04/14/2022 | WO 22-0163 | 04/14/2028 | OK | Trip coil | 6 yr | 10/05/2024 | Control room log | 12/31/2030 | CURRENT | Not done 04/14/2022, 52-H2 stayed closed. DCS opening 10/05/2024 proves TC1. |
| 52-G3 TC1 | 44 | Last done, source, due date | Trip coil | 6 yr | 10/19/2016 | RT-16-24 | 10/19/2022 | OVERDUE | Trip coil | 6 yr | 03/07/2026 | Control room log | 12/31/2032 | CURRENT | Tripped through 86G3 07/22/2025 and opened from DCS 03/07/2026, both on its only coil. |
| 52-L1 TC2 | 48 | Last done, source, due date | Trip coil | 6 yr | 10/18/2018 | RT-18-33 | 10/18/2024 | OVERDUE | Trip coil | 6 yr | 05/26/2024 | SER downloads 2 and 3; control room log | 12/31/2030 | CURRENT | Line fault 05/26/2024: R-402 tripped TC2 alone, with R-401 cut out. |
| CT-11 | 49 | Last done, source, due date | CT/VT | 12 yr | 10/28/2014 | CR-2014 | 10/28/2026 | DUE 2026 | Unmonitored | 12 yr | 10/19/2020 | LR-20-1014 | 12/31/2032 | CURRENT | R-101 metering 10/19/2020 (LR-20-1014, which the tracker gave to R-201) proves this set. |
| CT-12 | 50 | Last done, source, due date | CT/VT | 12 yr | 10/28/2014 | CR-2014 | 10/28/2026 | DUE 2026 | Unmonitored | 12 yr | 10/18/2022 | RT-22-44 | 12/31/2034 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| CT-13 | 51 | Last done, source, due date | CT/VT | 12 yr | 10/28/2014 | CR-2014 | 10/28/2026 | DUE 2026 | Unmonitored | 12 yr | 10/18/2022 | RT-22-44 | 12/31/2034 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| CT-14 | 52 | Last done, source, due date | CT/VT | 12 yr | 10/28/2014 | CR-2014 | 10/28/2026 | DUE 2026 | Unmonitored | 12 yr | 10/13/2020 | LR-20-1015 | 12/31/2032 | CURRENT | Primary injection with the R-104 test proves this CT. The tracker stayed at 2014. |
| VT-1 | 53 | Last done, source, due date | CT/VT | 12 yr | 10/28/2014 | CR-2014 | 10/28/2026 | DUE 2026 | Unmonitored | 12 yr | 10/19/2020 | LR-20-1014 | 12/31/2032 | CURRENT | R-101 metering 10/19/2020 proves this set. |
| CT-22 | 55 | Last done, source, due date | CT/VT | 12 yr | 04/17/2014 | CR-2014 | 04/17/2026 | DUE 2026 | Unmonitored | 12 yr | 04/18/2022 | RT-22-12 | 12/31/2034 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| CT-23 | 56 | Last done, source, due date | CT/VT | 12 yr | 04/17/2014 | CR-2014 | 04/17/2026 | DUE 2026 | Unmonitored | 12 yr | 04/20/2020 | RT-20-07 | 12/31/2032 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| CT-24 | 57 | Last done, source, due date | CT/VT | 12 yr | 04/17/2014 | CR-2014 | 04/17/2026 | DUE 2026 | Unmonitored | 12 yr | 04/10/2018 | RT-18-09 | 12/31/2030 | CURRENT | Primary injection with the R-204 test proves this CT. The tracker stayed at 2014. |
| VT-2 | 58 | Last done, source, due date | CT/VT | 12 yr | 04/17/2014 | CR-2014 | 04/17/2026 | DUE 2026 | Unmonitored | 12 yr | 04/18/2022 | RT-22-12 | 12/31/2034 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| CT-31 | 59 | Last done, source, due date | CT/VT | 12 yr | 11/12/2014 | CR-2014 | 11/12/2026 | DUE 2026 | Unmonitored | 12 yr | 11/23/2022 | LR-22-1018 | 12/31/2034 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| CT-32 | 60 | Last done, source, due date | CT/VT | 12 yr | 11/12/2014 | CR-2014 | 11/12/2026 | DUE 2026 | Unmonitored | 12 yr | 11/23/2022 | LR-22-1018 | 12/31/2034 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| CT-33 | 61 | Last done, source, due date | CT/VT | 12 yr | 11/12/2014 | CR-2014 | 11/12/2026 | DUE 2026 | Unmonitored | 12 yr | 10/24/2016 | RT-16-21 | 12/31/2028 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| CT-34 | 62 | Last done, source, due date | CT/VT | 12 yr | 11/12/2014 | CR-2014 | 11/12/2026 | DUE 2026 | Unmonitored | 12 yr | 10/18/2016 | RT-16-22 | 12/31/2028 | CURRENT | Primary injection with the R-304 test proves this CT. The tracker stayed at 2014. |
| VT-3 | 63 | Last done, source, due date | CT/VT | 12 yr | 11/12/2014 | CR-2014 | 11/12/2026 | DUE 2026 | Unmonitored | 12 yr | 11/23/2022 | LR-22-1018 | 12/31/2034 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| CT-L | 64 | Last done, source, due date | CT/VT | 12 yr | 11/06/2014 | CR-2014 | 11/06/2026 | DUE 2026 | Unmonitored | 12 yr | 10/22/2022 | LR-22-1020, LR-22-1021 | 12/31/2034 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| VT-L | 65 | Last done, source, due date | CT/VT | 12 yr | 11/06/2014 | CR-2014 | 11/06/2026 | DUE 2026 | Unmonitored | 12 yr | 10/22/2022 | LR-22-1020, LR-22-1021 | 12/31/2034 | CURRENT | Relay in-service readings on later test sheets prove this set. The tracker stayed at 2014. |
| DC-4A | 73 | Last done, source, due date | Unmonitored | 12 yr | 10/18/2018 | RT-18-33 | 10/18/2030 | OK | Unmonitored | 12 yr | 10/21/2022 | RT-22-49 | 12/31/2034 | CURRENT | RT-22-49 tripped 52-L1 TC1 from R-401 OUT101 on 10/21/2022. |
| DC-4B | 74 | Last done, source, due date | Unmonitored | 12 yr | 10/18/2018 | RT-18-33 | 10/18/2030 | OK | Unmonitored | 12 yr | 05/26/2024 | SER downloads 2 and 3; control room log | 12/31/2036 | CURRENT | Line fault 05/26/2024 proved R-402 through 94L-2 to TC2. |
| ALM-3 | 79 | Last done, source, due date | Alarm path | 12 yr | 05/20/2021 | DCS SAT | 05/20/2033 | OK | Alarm path | 12 yr | 05/20/2021<br>10/18/2022 | DCS SAT<br>LR-22-1018; ECN-22-06 | 12/31/2033 | CURRENT | YA-301 and the two supervision points were re-terminated and proven 10/18/2022. YA-303 and YA-304 stand at the SAT. |
| BAT-2 | DC 9 | Battery type, due date | Flooded | 18 mo | 02/10/2026 | Batt. log | 08/10/2027 | OK | Sealed (VRLA) | 18 cal. mo | 02/10/2026 | Battery log | 08/31/2027 | CURRENT | Table 1-4(b) applies. Months run to month end. |
| R-301A | 14 | Retired, removed | Unmonitored | 6 yr | 10/19/2016 | RT-16-23 | 10/19/2022 | OVERDUE | Retired | - | 10/2022 | LR-22-1018; WO 22-0405 | None | Removed | Relay was taken out and replaced by R-301 in October 2022. It was inside its interval (to 12/31/2022), so its last record is RT-16-23. |
| R-301B | 15 | Retired, removed | Unmonitored | 6 yr | 10/19/2016 | RT-16-23 | 10/19/2022 | OVERDUE | Retired | - | 10/2022 | LR-22-1018; WO 22-0405 | None | Removed | Relay was taken out and replaced by R-301 in October 2022. It was inside its interval (to 12/31/2022), so its last record is RT-16-23. |
| R-301C | 16 | Retired, removed | Unmonitored | 6 yr | 10/19/2016 | RT-16-23 | 10/19/2022 | OVERDUE | Retired | - | 10/2022 | LR-22-1018; WO 22-0405 | None | Removed | Relay was taken out and replaced by R-301 in October 2022. It was inside its interval (to 12/31/2022), so its last record is RT-16-23. |
| R-301D | 17 | Retired, removed | Unmonitored | 6 yr | 10/19/2016 | RT-16-23 | 10/19/2022 | OVERDUE | Retired | - | 10/2022 | LR-22-1018; WO 22-0405 | None | Removed | Relay was taken out and replaced by R-301 in October 2022. It was inside its interval (to 12/31/2022), so its last record is RT-16-23. |
| R-301E | 18 | Retired, removed | Unmonitored | 6 yr | 10/19/2016 | RT-16-23 | 10/19/2022 | OVERDUE | Retired | - | 10/2022 | LR-22-1018; WO 22-0405 | None | Removed | Relay was taken out and replaced by R-301 in October 2022. It was inside its interval (to 12/31/2022), so its last record is RT-16-23. |
| R-301F | 19 | Retired, removed | Unmonitored | 6 yr | 10/19/2016 | RT-16-23 | 10/19/2022 | OVERDUE | Retired | - | 10/2022 | LR-22-1018; WO 22-0405 | None | Removed | Relay was taken out and replaced by R-301 in October 2022. It was inside its interval (to 12/31/2022), so its last record is RT-16-23. |

… (25 more rows in the original file)

**Sheet: Sources**

| Documents and how each was used |   |   |   |   |
|---|---|---|---|---|
| Page numbers are pages of Relay\_and\_Breaker\_Test\_Reports\_2014-2023.pdf unless another file is named. |   |   |   |   |
| Document | Dated | Where | Used for | Limits |
| CR-2014 | 04/17 to 11/12/2014 | p. 1-2 | 2014 commissioning of all relays (except STG-3), CTs, VTs, trip circuits, lockouts, alarms. Still the last support for R-201, R-403, CT-21, CT-B, DC-2A, DC-2B, DC-4C. |   |
| RT-16-21, RT-16-22 | 10/18/2016 | p. 3-4, scans | R-303, R-304, CT-33, CT-34 |   |
| RT-16-23, RT-16-24 | 10/19/2016 | p. 5-6, scans | Retired STG-3 relays; earlier Unit 3 trip checks |   |
| RT-16-25 | 10/20/2016 | p. 7, scan | 86B | Breakers not operated from 86B, so no credit to DC-4C. Not on the tracker. |
| RT-18-09, RT-18-08 | 04/10/2018 | p. 8-9 | R-204, CT-24; earlier R-202 |   |
| RT-18-10 | 04/11/2018 | p. 10 | 52-H2 TC2; earlier Unit 2 lockouts and coils | Jumpers at the coils. Relay outputs and auxiliaries not proven, so no credit to DC-2A or DC-2B. |
| RT-18-31, RT-18-32 | 10/16 and 10/17/2018 | p. 11-12 | R-102; 52-H1 TC2; earlier Unit 1 checks | RT-18-32 used jumpers. |
| RT-18-33 | 10/18/2018 | p. 13, scan | Earlier full path tests of DC-4A and DC-4B |   |
| RT-20-07, RT-20-08 | 04/15 and 04/16/2020 | p. 14-15 | R-203, CT-23; 63SPR-T2, 86T2 |   |
| LR-20-1013, 1015 | 10/13/2020 | p. 16-17 | R-101 elements; R-104, CT-14 | 1013 is elements only and points to 1014 for the rest. |
| LR-20-1014 | 10/14/2020 | p. 18 | R-101 inputs, outputs, alarm, metering; CT-11, VT-1 | Headed R-201 in error. Used as R-101, not used for R-201. See Deficiencies P-1. |
| RT-22-12 | 04/12/2022 | p. 19 | R-202, CT-22, VT-2 | Says nothing about the trip checks that week. |
| RT-22-44 | 10/11/2022 | p. 20 | R-103 inputs, outputs, metering; CT-12, CT-13 | Tested at superseded Rev 3, so not used for R-103 settings. |
| RT-22-45 | 10/12/2022 | p. 21 | 86G1, 52-G1 TC2, 63SPR-T1 | 86T1 and both 52-H1 coils NOT DONE. |
| LR-22-1018, 1019 | 10/18 and 10/19/2022 | p. 22-23 | R-301, CT-31, CT-32, VT-3, DC-3A, DC-3B; 86T3, 63SPR-T3, 52-H3 coils | 52-G3 TC1 not done. |
| LR-22-1020, 1021 | 10/20/2022 | p. 24-25 | R-401, COM-1; R-402, CT-L, VT-L | R-402 IN104 NOT OK. |
| RT-22-49 | 10/21/2022 | p. 26, scan | 52-L1 TC1, DC-4A | 52-L1 TC2, 86B, R-403 and DC-4C NOT DONE. |
| RT-23-15 | 09/13/2023 | p. 27 | R-402 settings Rev 3 | Settings only. |
| SER downloads 1 to 4 | 2023 to 2025 | Relay\_SER\_Downloads.txt | 86T1 (1), 52-L1 TC2 and DC-4B (2, 3), 86G3 (4). Also shows R-103 at Rev 3 (1) and IN104 dropping out (2) | Download 1 does not separate the two 52-H1 coils. |
| Control room log | 10/01/2020 to 08/12/2026 | Control\_Room\_Log\_Extract.txt | 86G2, 52-G2 TC2; TC1 coils by DCS opening; BAT-2 grounds in 2023; backs up each relay event | An extract, not the full log. PSMP section 6 allows operating logs as records. "Battery room 1 round" entries have no readings and are not used. |
| CDC-E-101 rev 7 | 11/14/2022 | CDC-E-101\_One-Line\_and\_Trip\_Matrix.pdf | Which device trips which coil. Note 1: DCS OPEN uses TC1 only. Note 2: 86T closes both 52-H coils together |   |
| Battery log | 2019 to 06/11/2026 | Battery\_Log\_2020-2026.xlsx | All battery lines | BAT-2 2023 checks on form rev C have no ground reading. |
| DCS workbook | 05/2021 to 08/12/2026 | DCS\_Alarm\_Points\_and\_SAT.xlsx | Alarm paths, monitored status of every relay and unit trip circuit | Unit 2 protection points NOT TESTED and scan OFF. |
| CMMS work orders | 10/2020 to 08/2026 | CMMS\_Work\_Orders\_Oct2020-Aug2026.csv | Cross-check only | A closed work order is not used as proof by itself. Three were closed without the work: 22-0417, 22-0431, 24-0391. 22-0163 was only partly done. |
| Settings issue log | 2014 to 2023 | Relay\_Settings\_Issue\_Log.xlsx | Specified revision for each relay | Key elements only. |
| Statement of D. Garcia | 08/11/2026 | Garcia\_Statement\_2026-08-11.eml | Supporting comment for 86G2 and 52-G2 TC2 only | Not used on its own for any date. See Deficiencies P-5. |
| PSMP CDC-PSMP-01 Rev 5 | 04/03/2017 | PSMP\_CDC-PSMP-01\_Rev5.docx | Program basis, what counts as a record | Points to the PRC-005-6 tables without copying them. |
| PRC-005-6 | - | Not in the folder | Activities and intervals: Tables 1-1 to 1-5, 2 and 5 | Entered from knowledge of the standard and paraphrased. Check against the controlled copy before signing. |
