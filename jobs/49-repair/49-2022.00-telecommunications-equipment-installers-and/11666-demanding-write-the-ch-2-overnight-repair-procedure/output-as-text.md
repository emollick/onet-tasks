# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CH-2\_Maintenance\_Procedure\_WO\_26-118407.docx

[Open the file](output/CH-2_Maintenance_Procedure_WO_26-118407.docx) · Word document, 436 KB

San Jacinto Bay Port District \| Telecommunications Division

Maintenance procedure: CH-2, Cedar Slip Communications Hub

Work order 26-118407. Class A site. Crew: Bobby Begay and Emeka Rahman. Written to TS-214 Rev. 6.

[TABLE]

##### What is done and what is not

[TABLE]

##### Five rules for the night

1.  **Do not restart, reset or load software into the NC-3 plant controller, at any time, until K1 has been replaced.** K1's auxiliary contact reads OPEN. On a restart K1 would open and drop all of Bus A: police dispatch, marine radio, elevator and dock phones, and the only working supply to MUX-2. (NB48-OMM-07 section 3.5)

2.  **From 01:00 to 02:15 keep hands off the RAD-2 radio and the whole DC plant (Bay 3).** A gas carrier is passing Redfish Point and needs the radar. Work at MUX-2 is allowed.

3.  **K1 has first claim on the time.** It must not start after 02:40. If an earlier job runs late, drop that job and not this one.

4.  **Do one step at a time.** Read it aloud, do it, check the result, initial it. If the result is different, stop and go to the back-out table for that job.

5.  **Do nothing that is not in this document.** Leave R4, transmitter B and String B alone on Sunday.

##### Approval

| Prepared by (Senior Telecommunications Technician)                        |     | Date       |     |
|---------------------------------------------------------------------------|-----|------------|-----|
| Approved, Sunday work: Kelly Wang, Network Services Manager               |     | Date       |     |
| Job 0 approved by telephone (K. Wang, TS-214 section 3.4). Call taken by: |     | Date, time |     |

#### 1. Order of work

(picture: Bar chart of the night: Job 1 00:00 to 00:15, Job 2 00:15 to 00:40, Job 3 00:40 to 01:55 with a 45 minute unattended load, Job 4 02:15 to 03:45, closing checks 03:45 to 04:05, with latest start times)

Figure 1. The night. Red lines are latest start times.

| **Start** | **End** | **Work**                                                                                                   | **Latest start** | **If you miss the latest start**                                                                     |
|-----------|---------|------------------------------------------------------------------------------------------------------------|------------------|------------------------------------------------------------------------------------------------------|
| 22:45     | 00:00   | Preparation: lay out parts, readings, database backup, calls, go or no-go                                  |                  |                                                                                                      |
| **00:00** | 00:15   | **Job 1** Fan tray (15 min)                                                                                | **00:10**        | Go to Job 2. Do the fan tray after Job 4, if it can start by 04:15.                                  |
| **00:15** | 00:40   | **Job 2** Power module B (25 min)                                                                          | **00:25**        | Skip Job 3. Use section 8B to bring the K1 load down. Do Job 2 after Job 4 if it can start by 04:05. |
| **00:40** | 01:55   | **Job 3** Controller (15 min, 5 min to start the load, 45 min unattended, 10 min)                          | **00:50**        | Do not start it. The ticket stays open until 6 December.                                             |
| 01:00     | 02:15   | **Hands off RAD-2 and Bay 3.** Software load runs. Lay out tools for Job 4. Call Police Dispatch at 01:45. |                  |                                                                                                      |
| **02:15** | 03:45   | **Job 4** Contactor K1 (90 min)                                                                            | **02:40**        | Do not start it. Telephone Doris Kim at once. The manufacturer's time limit ends on 20 November.     |
| **03:45** | 04:05   | **Closing checks** (20 min)                                                                                | **04:40**        | Any back-out must be finished by 04:40.                                                              |
| 04:05     | 05:00   | Reserve. Use it only for late finish, back-out, or Job 1 or 2 if missed (fan tray first).                  |                  |                                                                                                      |

Job times are the manufacturers'. Latest starts allow for the job failing at its last step, the back-out, and 20 minutes of closing checks before 05:00 (TS-214 section 4.3). For Jobs 1 to 3 they also protect the 01:00 hold and the K1 start. The workings are in Appendix B.

##### Why the order is fixed

- Job 2 comes before Job 4. The bypass kit may be used only up to 80 A, and K1 carries about 84 A today because the dead module has put the whole of MUX-2 on Bus A. Job 2 should bring K1 down to about 73 A.

- Jobs 1 and 2 come before Job 3. While the controller is loading, nobody may touch any module, the fan tray or either power feed, and both feeds must be good.

- Job 3 is finished before Job 4 starts. K1 supplies power module A. Cutting the power during the load would destroy the new controller.

##### Who does what

**BB** is Bobby Begay and **ER** is Emeka Rahman. ER does the hands-on work at MUX-2 and BB works the breaker and reads the steps. At K1, BB works and ER watches and does nothing else while live metal is exposed (two people are required: NB48-OMM-07 section 2). They may swap roles before the night, not during a job.

#### 2. Know the equipment

(picture: Single line diagram of the CH-2 DC plant: rectifiers R1 to R6 on the charge bus, battery disconnects BD-A and BD-B, contactors K1 and K2, and the breakers on Bus A and Bus B)

Figure 2. DC plant, Norvane PowerBay NB-48, Bay 3, as it should be at 00:00 on Sunday (from NB48-OMM-07 Figure 3-1 and drawing CH2-PWR-004 rev 11).

(picture: Front view of MUX-2 with slots 1 to 16 and the fan tray; slot 8, slot 16 and the fan tray are marked for work; slots 7 and 15 must not be pulled)

Figure 3. MUX-2, Corvanta TX-1200, Bay 5, shelf 1, front view. Yellow is worked on. Grey carries the shelf and must not be pulled.

##### State on 10 November, 06:22

| **Equipment** | **Alarms to expect before you start**                                                        | **Why it matters**                                                                                                              |
|---------------|----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| DC plant NC-3 | E-14 (R4), E-27 (K1), E-29 (String B isolated by Job 0). E-31 may stay until String B cools. | R1, R2, R3 and R5 carry the load of about 124 A. Three are needed, so there is one spare. String A alone gives about 3.6 hours. |
| MUX-2         | PWR-FAIL-B, FAN-FAIL, CTRL-FAIL                                                              | Slot 15 supplies the whole shelf and slot 7 is the only controller. All CH-2 circuits to Wharf Street cross this shelf.         |
| RAD-2         | TXB-PA                                                                                       | Transmitter A is on the antenna. This is the only path to Redfish Point.                                                        |

#### 3. Parts and tools

##### 3A. Stores: pull on Friday 13 November (Cage 4, Wharf Street)

| **Bin** | **Part number** | **Description**                          | **Qty** | **For**   | **Check before it leaves the cage**                               | **✓** |
|---------|-----------------|------------------------------------------|---------|-----------|-------------------------------------------------------------------|-------|
| 4-B-03  | 1200-FT-02      | Fan tray FT-2                            | 1       | Job 1     | Undamaged, all three fans turn freely                             |       |
| 4-B-01  | 1200-PW-40      | Power module PWR-40                      | 1       | Job 2     | Label reads PWR-40                                                |       |
| 4-B-02  | 1200-CT-02      | Controller CTRL-2                        | 1       | Job 3     | ESD bag sealed. Label R7.0.2 is expected and Job 3 allows for it. |       |
| 4-A-04  | NB-K200         | Contactor 200 A                          | 1       | Job 4     | Box sealed                                                        |       |
| 4-A-05  | NB-BYP-100      | Bypass kit 100 A                         | 1       | Job 4     | Two cables with boots, fused switch, blankets, 100 A fuse good    |       |
| 4-D-01  | Tool            | DC clamp meter, 600 A                    | 2       | Job 4     | One is a spare. Cal due Mar 2027.                                 |       |
| 4-D-02  | Tool            | Insulated torque wrench set, 1 to 50 N·m | 1       | Job 4     | Covers 12 and 27 N·m. Cal due Feb 2027.                           |       |
| 4-D-03  | Tool            | Infrared thermometer                     | 1       | Jobs 0, 4 | Needed on the day of Job 0                                        |       |
| 4-D-05  | Tool            | Lock and tag kit                         | 2       | Jobs 0, 2 | One kit is needed on the day of Job 0 and stays on BD-B           |       |

[TABLE]

##### 3B. Crew to bring (not on the Stores list: confirm by Friday noon)

| **Item**                                                                                                                           | **For**      | **✓** |
|------------------------------------------------------------------------------------------------------------------------------------|--------------|-------|
| True-RMS multimeter that reads to 1 mV DC, with insulated leads                                                                    | Jobs 0, 2, 4 |       |
| **Torque screwdriver set to 0.8 N·m (7 lb-in).** Stores has none: 4-D-02 starts at 1 N·m and 4-D-04 is fixed at 0.9 N·m            | Job 2        |       |
| Hand tools insulated to 1000 V, with sockets for the M8 and M10 hardware at K1 (the manual does not give the hex size)             | Job 4        |       |
| Laptop with serial lead for the MUX-2 CRAFT port (9600, 8, N, 1), charged, with remote access tested and logins for MUX-2 and NC-3 | Jobs 1 to 3  |       |
| Wrist straps (2) and strap tester. Shielded bags for the old modules                                                               | Jobs 1 to 3  |       |
| TX-1200 blank panels: one for a controller slot, one for a power slot                                                              | Jobs 2, 3    |       |
| Safety glasses and insulated gloves for both. Face shields and acid-resistant gloves for both (Job 0)                              | Jobs 0, 4    |       |
| Watch or timer, flashlights, labels, marker, red tags, pens, two printed copies of this document                                   | All          |       |

#### 4. Calls

Write the time and the name each time. All times are for Sunday unless shown. (TS-214 section 6; e-mail from Marine Operations, 9 November; Port Police request in Doris Kim's e-mail, 9 November)

[TABLE]

##### When to stop and telephone

Telephone Doris Kim if a job is backed out, a go or no-go check fails, or K1 cannot start by 02:40. If you cannot reach her, telephone Kelly Wang. Fill in the numbers before the night.

| **Doris Kim**       |     | **Kelly Wang**       |     |
|---------------------|-----|----------------------|-----|
| **Norvane support** |     | **Corvanta support** |     |

#### 5. Job 0. Isolate battery String B (before Sunday)

| **When**            | On the day Kelly Wang approves it by telephone. Target: Tuesday 10 November. Do not hold it for the Sunday window (TS-214 section 3.4). If she cannot be reached, the senior person on site acts and reports to her within one hour. |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Ticket, alarm**   | TT-61243, E-31                                                                                                                                                                                                                       |
| **Source**          | NB48-OMM-07 Issue 7, TAP-212 and DLP-305                                                                                                                                                                                             |
| **People, time**    | Two people, to be named by Doris Kim. Person 1 works, person 2 checks. 15 minutes after the calls.                                                                                                                                   |
| **Service effect**  | None. The plant runs on the rectifiers with String A connected.                                                                                                                                                                      |
| **Alarm to expect** | E-29, battery string disconnected. It stays on.                                                                                                                                                                                      |
| **Bring**           | Lock and tag kit, infrared thermometer, multimeter, safety glasses, insulated gloves, face shields, acid-resistant gloves, two flashlights                                                                                           |

**Why now.** The float voltage follows the String A probe only, so nothing turns it down for String B. At 06:00 on 10 November String B was at 52.5 °C in a 23 °C room and drawing 5.7 A. String A was at 24.1 °C and 0.4 A. String B gained about 7 °C in the last day and is gaining faster. On this trend it reaches 60 °C (alarm E-32) early on Wednesday 11 November.

[TABLE]

[TABLE]

##### Afterwards, and going back

- **Watch it cool.** The probe still reads with the string isolated. Ask the NOC to log String B temperature every hour. It should stop rising and then fall. If it is still rising two hours after isolation, keep people out and call the Safety Officer and Kelly Wang. (The two hours is a site limit set for this job, not Norvane's.)

- **Do not reclose BD-B**, even if the bus has moved by more than 0.3 V. Leave it open and telephone Doris Kim. The string goes back only by DLP-306, after repair, and needs five rectifiers in service.

- **The plant now has one string.** Reserve is about 3.6 hours at the present load, with EG-2 behind it.

#### 6. Preparation, Saturday 14 November, 22:45 to 24:00

Reading, backing up, staging and calling are not interventions and may be done before the window (TS-214 section 3.2). Change nothing before 00:00.

[TABLE]

##### Go or no-go, 23:50

| **Check**                                                      | **Limit**                                       | **Source**            | **Yes / No** |
|----------------------------------------------------------------|-------------------------------------------------|-----------------------|--------------|
| BD-B is open, locked and tagged. String B reads 0.0 A.         | All true                                        | Job 0                 |              |
| String A connected and on float                                | Closed, about +0.4 A, within 10 °C of the room  | DLP-322, E-31 limit   |              |
| R1, R2, R3, R5 ON and load not above 150 A                     | Four ON                                         | DLP-322 (N+1)         |              |
| E-01, E-02, E-11, E-12, E-15 not present                       | None                                            | DLP-322               |              |
| EG-2 in automatic. Last run on load 5 November                 | Within 30 days, so 2 hours of battery is enough | TS-214 4.5            |              |
| Room temperature                                               | 30 °C or lower                                  | DLP-411               |              |
| MUX-2 slot 15 IS, slot 7 ACT, no new alarms                    | All true                                        | DLP-410, DLP-420      |              |
| Database backup off the shelf, checksum written down           | Done                                            | CSB-1200-26-11 step 1 |              |
| Transit still 01:00 to 02:15. Both technicians on site and fit | All true                                        | Marine; TS-214 4.4    |              |

**Any No: start nothing. Telephone Doris Kim.**

#### 7. Jobs 1 to 3: MUX-2

##### Job 1. Replace the fan tray. 00:00 to 00:15. Latest start 00:10

| **Ticket, alarm**   | TT-61210, FAN-FAIL. FAN-2 is stopped. The manual allows 30 days on two fans, which ends on 3 December. |
|---------------------|--------------------------------------------------------------------------------------------------------|
| **Source**          | 1200-MT-61 Issue 3, TAP-550 and DLP-411                                                                |
| **People, time**    | One person plus a reader. 15 minutes. Back-out 10 minutes.                                             |
| **Part**            | 1200-FT-02                                                                                             |
| **Alarm to expect** | FAN-FAIL-MULT (critical) while the tray is out                                                         |
| **Service effect**  | None                                                                                                   |

| **CAUTION** | **The tray may be out for no more than 3 minutes.** Put on a tested wrist strap and plug it into the shelf ESD jack. |
|-------------|----------------------------------------------------------------------------------------------------------------------|

[TABLE]

| **Stop and go back if**                                 | **Do this**                                                                                                                                                   |
|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The new tray is not seated at 2 min 30 s                | Refit the old tray at once. Two fans are better than none.                                                                                                    |
| A fan is outside 2,800 to 3,600 rpm, or the alarm stays | Pull the new tray and refit the old one, 3 minutes at most. Allow 10 minutes (1200-MT-61 Appendix B). Tell Doris Kim: the 30 days end before the next window. |

#### Job 2. Replace power module B (slot 16)

**00:15 to 00:40. Latest start 00:25.**

| **Ticket, alarm**  | TT-61209, PWR-FAIL-B. The feed is good (-53.9 V at the module), so the module is at fault.  |
|--------------------|---------------------------------------------------------------------------------------------|
| **Source**         | 1200-MT-61 Issue 3, TAP-560 and DLP-410                                                     |
| **People, time**   | One at the shelf, one at the breaker. 25 minutes, with 10 of watching. Back-out 10 minutes. |
| **Part**           | 1200-PW-40 (PWR-40)                                                                         |
| **Alarm, service** | No new alarm. No effect on service: slot 15 carries the shelf.                              |

| **CAUTION** | **Never pull slot 15.** It is the only supply to the shelf until this job is done. Do not fit the new module with its breaker closed. |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------|

[TABLE]

| **Stop and go back if**                             | **Do this**                                                                                                                                                                                 |
|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lamp not green, modules not sharing, or alarm stays | Open B-01, take the new module out, refit the old one, close B-01. 10 minutes, finished by 01:00 (1200-MT-61 App. B). **Skip Job 3:** it needs two good feeds. Use section 8B before Job 4. |
| B-01 trips                                          | Leave it open and go back as above. Do not fit a bigger breaker: the cable is 10 AWG.                                                                                                       |

#### Job 3. Replace the standby controller (slot 8)

**00:40 to 01:55. Latest start 00:50.**

| **Ticket, alarm**   | TT-61216, CTRL-FAIL. It has been reseated once and failed again.                                                |
|---------------------|-----------------------------------------------------------------------------------------------------------------|
| **Source**          | Corvanta bulletin CSB-1200-26-11, used in place of DLP-420. Also 1200-MT-61 TAP-530 and the caution in DLP-470. |
| **People, time**    | 15 min to fit, 5 to start, 45 unattended, 10 to finish. Back-out 10 minutes.                                    |
| **Part**            | 1200-CT-02 (CTRL-2), shipped with Release 7.0.2. The shelf runs 6.1.4.                                          |
| **Alarm to expect** | CTRL-FAIL stays on until the end. DB-MISMATCH may appear.                                                       |
| **Service effect**  | None. Traffic does not pass through the controllers.                                                            |

[TABLE]

[TABLE]

| **Stop and go back if**                           | **Do this**                                                                                                                                                        |
|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Anything is wrong before LOAD-STBY (step 3.15)    | Take the new module out. Refit the old one in slot 8. Only then type **SET-SYNC-MODE::AUTO;** and **ALW-SWCTRL;**. Allow 10 minutes (1200-MT-61 Appendix B).       |
| Slot 8 shows ACT at any time                      | Type nothing more. Telephone Doris Kim and the NOC. Restoring the backup takes client ports down for about 20 minutes and is her decision.                         |
| The load is still running at 02:15                | Do not start Job 4. Telephone Doris Kim. K1 comes first: at 02:30 she decides whether to give up the new controller so that K1 can start by 02:40.                 |
| The load stops, or slot 8 does not reach STBY-HOT | Type **CPY-DB;** once more if slot 8 shows 6.1.4. If that fails, go back as in the first row. Finish by 02:15. Keep AUTO off while the new module is in the shelf. |

##### Hold, 01:00 to 02:15: gas carrier passing Redfish Point

- No hands on RAD-2. No hands on Bay 3: no breakers, covers, cables or NC-3 settings. Looking at the NC-3 screen is allowed.

- On a bench away from Bay 3, lay out the Job 4 parts. Set one torque wrench to 12 N·m and one to 27 N·m. Check that both clamp meters and the multimeter work.

- **01:45** Call Police Dispatch (4911). **01:50** Call Facilities (4450). Take a break.

#### 8. Job 4: replace contactor K1. 02:15 to 03:45. Latest start 02:40

| **Ticket, alarm**   | TT-61240, E-27. Contact voltage 186 mV on 10 November and rising about 9 mV a day. A good contactor shows less than 50 mV. Above 150 mV it must be replaced within 14 days of the alarm: by 20 November, 14:10. |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Source**          | NB48-OMM-07 Issue 7, TAP-207 and DLP-322. All torques also in its Appendix C.                                                                                                                                   |
| **People, time**    | **Two people**, 90 minutes. Back-out 30 minutes.                                                                                                                                                                |
| **Parts**           | NB-K200 and bypass kit NB-BYP-100                                                                                                                                                                               |
| **Alarm to expect** | E-27 stays on until the end. The screen shows LVD INHIBITED.                                                                                                                                                    |
| **Service effect**  | None expected. Bus A stays on through the bypass. If it is lost, police dispatch, marine radio, elevator and dock phones and site alarms go off.                                                                |

(picture: Diagram of K1 with the bypass kit connected from the M8 test stud on the charge bus to the M8 test stud on Bus A through a 100 A fused switch)

Figure 4. Bypass kit across K1. The manual shows no drawing of the studs: find them by label before you connect.

| **DANGER** | **The charge bus cannot be switched off. Every conductor here is live.** Both ends of the bypass cables are live as soon as the first one is connected. Keep the free end in its boot until you connect it. Rings, watches and metal clips off. Glasses and insulated gloves on. Use tools insulated to 1000 V. **ER watches and does nothing else while live metal is exposed.** Do not leave the plant unattended while the kit is in use. |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

[TABLE]

##### 8A. Back-out for Job 4 (allow 30 minutes; must be finished by 04:40)

[TABLE]

After any back-out: the old K1 stays at HOLD CLOSED, so Bus A has no low-voltage disconnect. Tell the NOC. Keep the NC-3 restart ban in force. Telephone Doris Kim that night, because the limit of 20 November, 14:10 still stands.

[TABLE]

##### 8B. Only if Job 2 failed or was missed: bring the K1 load below 80 A

K1 will read about 84 A. Moving SW-21 to its Bus B supply takes about 10 A off. Do not use A-02 for this: it feeds the radio transmitter on the antenna. Telephone Doris Kim before you start, because MUX-2 is still on one supply.

[TABLE]

#### 9. Closing checks. 03:45 to 04:05. Latest start 04:40

20 minutes (TS-214 section 4.3). Both work at the same time: this is reading, not intervention. Write the readings in section 10.

[TABLE]

##### Tickets

| **Ticket**                             | **On Sunday morning**                                                                                      | **Entry**                                                                  |
|----------------------------------------|------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| TT-61210, TT-61209, TT-61216, TT-61240 | Close each one **only if its alarm has cleared and the last check in its job passed** (TS-214 section 8.2) | Job number, readings before and after, serial numbers of old and new parts |
| TT-61243 String B                      | Open                                                                                                       | Isolated by DLP-305. Waiting for battery maker's manual and cells.         |
| TT-61214 transmitter B                 | Open                                                                                                       | No work done. Next window, 6 December.                                     |
| TT-61207 rectifier R4                  | Open                                                                                                       | No work done. Waiting for repaired RM50. Next window, 6 December.          |

Tag the old modules with the ticket number and return them to Cage 4 with the tools. Attach sections 4 to 10 and the MUX-2 log to the work order (TS-214 section 8.1).

#### 10. Readings sheet

Attach to WO 26-118407. The 10 November column is from the NOC session at 06:10 to 06:22 and the NC-3 log.

[TABLE]

| **Part**           | **Serial removed** | **Serial fitted** |
|--------------------|--------------------|-------------------|
| Fan tray FT-2      | FT2-20-01877       |                   |
| Power module B     | PW4-17-08127       |                   |
| Controller, slot 8 | CT2-18-33416       |                   |
| Contactor K1       | K200-13-0551       |                   |

#### Appendix A. Where each job comes from

| **Ticket** | **Alarm (how it was found)**                                                              | **Manual route**                                                                                                                       | **Action**                 |
|------------|-------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| TT-61210   | FAN-FAIL: 0 rpm, filter already changed                                                   | 1200-MT-61 TAP-550 step 3, DLP-411                                                                                                     | Replace tray, Job 1        |
| TT-61209   | PWR-FAIL-B: feed good at -53.9 V, lamp off                                                | 1200-MT-61 TAP-560 step 3, DLP-410                                                                                                     | Replace module, Job 2      |
| TT-61216   | CTRL-FAIL: reseated once, alarm back                                                      | 1200-MT-61 TAP-530 step 4, then CSB-1200-26-11 because the spare holds Release 7.0.2                                                   | Replace and load, Job 3    |
| TT-61240   | E-27 (software 4.x column): 186 mV, above 150 mV                                          | NB48-OMM-07 TAP-207 step 4. DLP-322, not DLP-321, because Bus A carries single-fed police and marine loads that have not been released | Replace with bypass, Job 4 |
| TT-61243   | E-31: probe and room correct, but the log shows current and temperature climbing together | NB48-OMM-07 TAP-212, DLP-305; TS-214 section 3.4                                                                                       | Isolate now, Job 0         |
| TT-61207   | E-14: red again after two reseats                                                         | NB48-OMM-07 TAP-202 step 4, DLP-302; FN-NB48-26-03                                                                                     | 6 December                 |
| TT-61214   | TXB-PA: 14.0 dBm against 24.0, muted once                                                 | SL11-IM-9 Pt 2 Rev. D, section 5.1 step 4, 603, 604                                                                                    | 6 December                 |

##### Not this night: why these two wait

- **Transmitter B.** The change, warm-up and test take 75 minutes (603, 604). They do not fit before 01:00, and after 02:15 they would push K1 past 02:40. Started early and left half done, they would leave the radio locked on one transmitter during the gas carrier's transit.

- **Rectifier R4.** The stock rectifiers are type RM50E, which needs NC-3 software 4.2. The plant has 4.1.2. An RM50E fitted now would raise the whole bus to -55.2 V (FN-NB48-26-03). Do not reseat R4: it has already been reset twice, and TAP-202 forbids a third time.

#### Appendix B. Planning figures

| **Item**                       | **Working**                                                                                                                    | **Result**                                                                       |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| Rectifiers needed              | 123.7 A ÷ 50 A = 2.5, so 3. Four are ON.                                                                                       | N+1 met                                                                          |
| Battery reserve, String A only | 123.7 A ÷ 0.91 measured capacity = 135.9 A. NB48-OMM-07 Appendix B at 1.80 V per cell (-43.2 V): 154 A for 3 h, 124 A for 4 h. | About 3.6 h. Limit is 2 h, because EG-2 ran on load on 5 November.               |
| K1 load after Job 2            | 84.1 A less half of MUX-2 (23 A ÷ 2 = 11.5 A)                                                                                  | 72.6 A. Limit 80 A. It was 72.6 A before 3 November.                             |
| K1 load in section 8B          | 84.1 A less SW-21 supply 1 (10.0 A)                                                                                            | 74.1 A. Limit 80 A.                                                              |
| Latest start, Job 4            | 05:00 less closing 20, back-out 30, job 90                                                                                     | 02:40. Back-out must start by 04:10.                                             |
| Latest start, Job 3            | 02:15 less back-out 10, job 75 (15 + 5 + 45 + 10)                                                                              | 00:50                                                                            |
| Latest start, Job 2            | 01:00 hands-off less back-out 10, job 25                                                                                       | 00:25                                                                            |
| Latest start, Job 1            | 00:25 less job 15                                                                                                              | 00:10                                                                            |
| Jobs 1 and 2 after Job 4       | 04:40 less back-out 10, less 15 or 25                                                                                          | 04:15 fan tray, 04:05 power module                                               |
| Next window                    | 22 and 29 November are in the freeze (20 to 30 November).                                                                      | 6 December. After the limits for K1 (20 November) and the fan tray (3 December). |

##### Assumed

- The Job 0 and Sunday plans use readings of 10 November, 06:22. The go or no-go check confirms them.

- Marine Operations asked for hands off "anything that powers" the link from 01:00 to 02:15. This is read as the whole of Bay 3, both buses.

- Guide times inside Job 4 are for pacing. Only the 90-minute total and the waits are Norvane's.

- TS-214 asks for calls to Police and Facilities for VG-2, RGW-2 and possible elevator or fire alarm faults. The calls are extended to MUX-2, because it carries those circuits.

## Memo\_to\_K\_Wang\_CH-2\_WO\_26-118407.docx

[Open the file](output/Memo_to_K_Wang_CH-2_WO_26-118407.docx) · Word document, 109 KB

[TABLE]

| **TODAY** | **Battery String B is heading into thermal runaway. Please approve by telephone today that two people isolate it (TS-214 section 3.4). It cannot wait for Sunday.** At 06:00 it was at 52.5 °C in a 23 °C room, gaining 7 °C a day and speeding up, with charge current up from 0.5 A to 5.7 A. On this trend it passes 60 °C early tomorrow. Hot cells can vent gas and acid or catch fire. The job takes 15 minutes, interrupts nothing, and is Job 0 in the procedure. |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

(picture: Line chart of String B, String A and room temperature from 1 to 10 November; String B climbs to 52.5 degrees while String A and the room stay near 24 and 23 degrees)

The ticket was set aside for "the next planned visit" because the probe and the room were normal. The plant log shows why that no longer holds. Norvane's instruction at 60 °C is to isolate the string. I recommend we do not wait for it.

##### What Sunday will and will not clear

Four of the seven tickets can be cleared on Sunday. Three will still be open. No service is planned to go down.

| **Ticket** | **Fault**                                                    | **Plan**                                                   | **Expected Sunday morning**          |
|------------|--------------------------------------------------------------|------------------------------------------------------------|--------------------------------------|
| TT-61240   | Plant contactor K1: worn contacts, 186 mV (good is below 50) | Replace with a bypass kit, 02:15 to 03:45. Bus A stays on. | **Cleared**                          |
| TT-61210   | MUX-2 fan tray                                               | Replace, 00:00                                             | **Cleared**                          |
| TT-61209   | MUX-2 power module B                                         | Replace, 00:15                                             | **Cleared**, but see feed B below    |
| TT-61216   | MUX-2 standby controller                                     | Replace and load the shelf's software, 00:40 to 01:55      | **Cleared**                          |
| TT-61243   | Battery String B                                             | Isolate today                                              | **Open.** Isolated, not repaired     |
| TT-61214   | Redfish Point radio, transmitter B                           | No work. It does not fit around the ship and K1.           | **Open.** Link runs on transmitter A |
| TT-61207   | Rectifier R4                                                 | No work. The stock units need newer plant software.        | **Open.** One spare rectifier left   |

**K1 sets the night.** Norvane's 14-day limit ends on 20 November at 14:10, and the freeze starts that day. The fan tray's 30-day limit ends on 3 December. The next window after this one is **6 December**. Marine Operations needs the Redfish Point link and its power left alone from 01:00 to 02:15 for a gas carrier, so K1 starts at 02:15. It must start by 02:40 to leave time to back out.

##### What happens to the three open tickets

- **Transmitter B, 6 December.** The part is in stock. The job takes 75 minutes, so it cannot finish before 01:00, and after 02:15 it would push K1 past its latest start. It could be split around the ship. I rejected that: the radar link would be locked to one transmitter for the whole transit, and K1 would be left almost no slack. Until then, if transmitter A fails, the standby is 10 dB weak. This link is Marine's only view of the bend.

- **Rectifier R4, 6 December.** Our own repaired RM50 is due back on 1 December and fits as it is. If it is late, we load plant software 4.2 and use an RM50E from stock. Without that software an RM50E would push the whole plant to -55.2 V. Loading it on Sunday is ruled out: it restarts the controller, so it must follow K1, and the time left after K1 does not cover the load, the rectifier and a back-out.

- **String B, after R4.** It needs replacement cells and the battery maker's manual, which is not on file. The three cells in stock have been off charge since 2023 and should not be used. Recharging needs five rectifiers, so R4 comes first. I cannot give a return date until the cells are quoted.

##### Site condition you should know before you sign

- **A restart of the plant controller would take down Bus A.** K1's position contact is faulty, so K1 would open. That drops police dispatch, marine radio, elevator and dock phones, and MUX-2 entirely, because its only good supply is on Bus A. MUX-2 carries almost every circuit at the site, radar included. The exposure lasts until K1 is replaced.

- **One battery string.** With String B out, reserve is about 3.6 hours. The standard asks for 2, because the generator ran on load on 5 November. That run is too old for 6 December (30 days ends on the 5th), and String A alone cannot meet the 8 hours that would then apply.

- **MUX-2 feed B is undersized.** It has a 25 A breaker and 10 AWG cable. Corvanta asks for 40 A and 6 AWG. It is fine while both feeds share. Alone it would carry about 23 A, and more than 25 A on battery. A bigger breaker on the present cable would be unsafe. I suggest a new ticket.

##### What I need from you

|     | **Please**                                                                                                       | **By**                   |
|-----|------------------------------------------------------------------------------------------------------------------|--------------------------|
| 1   | Approve the isolation of String B by telephone.                                                                  | **Today**, 10 November   |
| 2   | Instruct that nobody restarts, resets or loads software into the CH-2 plant controller until K1 is replaced.     | Today                    |
| 3   | Sign the procedure for Sunday. The plan assumes item 1 is done.                                                  | Noon, Friday 13 November |
| 4   | Agree to be reachable on Sunday. If K1 is not finished, I will ask you for another night before 20 November.     | Friday 13 November       |
| 5   | Approve a quotation for a full String B set (24 cells) and the maker's manual.                                   | Friday 13 November       |
| 6   | Hold 6 December for transmitter B and R4. Ask Facilities to run generator EG-2 on load between 1 and 4 December. | 20 November              |
| 7   | Ask the site engineer to design a 40 A, 6 AWG feed B for MUX-2.                                                  | 20 November              |
