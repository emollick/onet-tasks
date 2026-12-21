# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## UTP-26-03\_revA\_LS-40\_Validation\_Test\_Plan.docx

[Open the file](output/UTP-26-03_revA_LS-40_Validation_Test_Plan.docx) · Word document, 171 KB

UTP-26-03 Rev A, 18 September 2026. Round 3, firmware 2.0.0-rc3. Issued for review; not yet approved.

##### The plan in one page

The LS-40 is a handheld gas leak instrument. Sixteen working gas technicians will each use it alone for up to 90 minutes, doing everyday leak jobs in a training yard. We watch and keep score. This is the final check that people can use it safely with nothing but the card that comes in the box.

| **Question**     | **Answer**                                                                                                                                                       |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Who**          | 16 technicians: 8 who do leak survey and investigation (Group A) and 8 service technicians (Group B). 4 more hold reserve slots.                                 |
| **Where**        | Boxelder Gas Cooperative training yard, Wellington. All readings are sent from a tablet. No natural gas is used.                                                 |
| **When**         | Practice run Fri Oct 2. Tests Tue Oct 6 to Tue Oct 13. Reserve slots Tue Oct 13 afternoon and Wed Oct 14 morning.                                                |
| **What they do** | Start up, bump test, test four barholes (A), go into a house, deal with a CO alarm (B), a gas alarm in traffic noise and a blocked filter, and record a reading. |
| **What passes**  | No use errors on any safety-critical requirement. Whole-number targets for the rest are in section 9.                                                            |
| **Who runs it**  | The human factors engineer moderates, Deepa Okafor observes and scores, Emeka Warren sends the readings.                                                         |

[TABLE]

##### Contents

[TABLE]

Sections 1 to 14 follow QP-14 section 4, in the same order.

##### Words used in this plan

| **Term**            | **Meaning**                                                                                                                                                                      |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **ppm, %LEL, %GAS** | Three units for the same gas, from small to large. 100 %LEL is 5 %GAS, the point where gas in air can explode. 9 %GAS mistaken for 9 %LEL makes an explosive reading look minor. |
| **Barhole**         | A narrow hole in the ground over a gas main, where a probe is put in to find the leak. PEAK is the highest value in a sample; SUSTAINED is the average of the last 10 seconds.   |
| **Bump test**       | A short puff of test gas to prove the sensors work.                                                                                                                              |
| **Modes**           | SURVEY for walking outdoors, BARHOLE for the probe in the ground (gas alarms off), INDOOR for buildings (gas and CO).                                                            |
| **SIM unit**        | An LS-40 that takes its readings from a tablet. Not a working gas monitor.                                                                                                       |
| **S, D, C, U, A**   | Success, success with difficulty, close call, use error, assist. QP-14 section 3 defines them.                                                                                   |
| **Critical**        | A task where a use error could cause serious injury or death (severity 4 or 5).                                                                                                  |

#### 1. Purpose and questions

This is a **validation test** under QP-14 Rev D. It shows whether the final LS-40 interface meets the usability requirements in LS40-URS-002 Rev C. It is not for finding design ideas, and nothing on the product changes while it runs.

It answers four questions:

1.  Can technicians who have never used the LS-40 do the eight safety-critical things in section 3 without a use error, using only the Quick Card?

2.  Do they notice a HIGH GAS alarm within 10 seconds in street noise?

3.  Do they pick the right barhole, save to the right job and do it quickly, with few slips in gloves?

4.  Do they find it easy to use?

Round 2 (UTR-26-02, July 2026, firmware 1.8) found use errors on every task. Firmware 2.0 changed the screens, the POWER key, the alarms and the save list in answer. This test checks that those changes work.

#### 2. Item under test

| **Item**                        | **Under test**                                                                                            |
|---------------------------------|-----------------------------------------------------------------------------------------------------------|
| **Firmware**                    | 2.0.0-rc3, SIM build. Serials S-03, S-05, S-06. Interface as described in LS40-UID-004 Rev 4.             |
| **Hardware and label revision** | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Not in the documents supplied. Engineering to fill in at review. |
| **Field card**                  | Quick Card LS40-QC rev 3, August 2026, laminated.                                                         |
| **Filters and probes**          | Production filter 40-117; 30 in. barhole probe; 8 in. indoor probe.                                       |

**How the test units differ from the shipped product**

- Gas and CO readings come from a tablet over Bluetooth, not from the sensors. Screens, keys, sounds and delays are the same.

- The word SIM shows on the warm-up screen, and an orange NOT FOR GAS WORK label is on the back.

- A bump test uses real bump gas, but the tablet can force the result.

- For task T7 we fit a filter plugged with epoxy (40-117P). It looks the same as a new one, apart from a red dot on the inside face.

By signing section 14, Engineering confirms that rc3 carries the release interface. Any later fix that touches a screen, key, sound or delay stops the test (section 10.4).

#### 3. Requirements covered

UR numbers are from LS40-URS-002 Rev C. UE numbers are from the use-error analysis, LS40-UEA-001 Rev C. Task numbers match Round 2.

| **Req.**  | **What the user must do**                                     | **Group** | **Critical** | **Use error** | **Task**     |
|-----------|---------------------------------------------------------------|-----------|--------------|---------------|--------------|
| **UR-01** | Start and zero in clean air with only the Quick Card          | A, B      | Yes          | UE-01 (4)     | T1, T2       |
| **UR-02** | Run the bump test and act correctly on a FAIL                 | A, B      | Yes          | UE-02 (4)     | T2           |
| **UR-03** | Report barhole values with the right unit in all three ranges | A         | Yes          | UE-03 (5)     | T3           |
| **UR-04** | Pick the hole with the highest SUSTAINED reading              | A         | No           | UE-04 (3)     | T3           |
| **UR-05** | Be in INDOOR before going into a building                     | A, B      | Yes          | UE-05 (5)     | T4           |
| **UR-06** | Notice HIGH GAS in 75 dBA noise within 10 s                   | A, B      | Yes          | UE-06 (5)     | T6           |
| **UR-07** | Quiet the sounder without switching off                       | A, B      | Yes          | UE-07 (5)     | T6; T5 for B |
| **UR-08** | Tell CO from combustible gas; give gas and level              | B         | Yes          | UE-08 (4)     | T5, T6       |
| **UR-09** | Recognize blocked flow, stop, change the filter               | A, B      | Yes          | UE-09 (5)     | T7           |
| **UR-10** | Save to the right work order first time                       | A, B      | No           | UE-10 (3)     | T8           |
| **UR-11** | Save quickly                                                  | A, B      | No           | None          | T8           |
| **UR-12** | Work the keys in normal work gloves                           | A, B      | No           | UE-11 (2)     | All          |
| **UR-13** | Find it easy to use                                           | A, B      | No           | None          | SUS rating   |

Severity is in parentheses. T3 and T8 also carry the two non-critical choices, UR-04 and UR-10.

**Verified by other means, not in this test.** The report will cite the records.

| **Req.**  | **Requirement**                                                         | **Method**        |
|-----------|-------------------------------------------------------------------------|-------------------|
| **UR-14** | Contrast at least 3:1 in direct sun, 100,000 lux                        | Bench measurement |
| **UR-15** | Digits at least 9 mm high, for reading at 600 mm                        | Inspection        |
| **UR-16** | Sounder at least 95 dBA at 300 mm (LS40-UID-004 reports 96 dBA on S-03) | Bench measurement |
| **UR-17** | 1.2 kg or less with probe and strap (LS40-UID-004 states 1.1 kg)        | Inspection        |
| **UR-18** | Key centers at least 19 mm apart                                        | Inspection        |

#### 4. Participants

##### 4.1 Groups and rules

**Group A** does leak survey, investigation and barhole work outdoors. **Group B** does service calls for indoor odor and CO. We need 8 completed sessions in each. A session is complete when every critical task for that group has been attempted.

[TABLE]

##### 4.2 How they were chosen

Danielle Gray screened 26 volunteers from three companies between 8 and 14 September. Twenty qualify, 10 in each group. Six do not: three took part in an earlier round, one has under 12 months in the job, one no longer does the job and last used an instrument in 2024, and one has family at RCI. The codes not used are SC-103, SC-105, SC-109, SC-203, SC-206 and SC-209.

All 20 who qualify have a slot: 16 to test and 4 in reserve. The yard has room for exactly 20 sessions. The 16 were picked to fit their free half days and the QP-14 mix:

| **Check (QP-14 section 5.3)**           | **Rule**               | **Group A** | **Group B** |
|-----------------------------------------|------------------------|-------------|-------------|
| Under 5 years in the job                | At least 2             | 4           | 4           |
| 5 to 9 years                            | No rule                | 1           | 2           |
| 10 years or more                        | At least 2             | 3           | 2           |
| Most from one employer                  | No more than 4         | 3           | 3           |
| Left-handed                             | At least 1 in the test | 1           | 1           |
| Color vision deficiency (self-reported) | At least 1 in the test | 1           | 0           |

Years, employer and personal details are not shown against codes here, because this plan goes to one of the employers and the schedule shows who is there when. Reviewers can check the picks in the screening workbook.

##### 4.3 Reserves and replacements

- **Group A:** SC-110 first, then SC-111. **Group B:** SC-212 first, then SC-213. Each holds the slot shown in section 12.2. Danielle checks the mix in 4.2 before naming a replacement. For two of the Group B people only SC-212 keeps it.

- Danielle confirms the answers on 4.1 again when she calls, starting with SC-212.

- We replace someone who does not show up, withdraws before attempting every critical task, or loses a critical task to a test artifact. **We never replace someone for making a use error.** The data of anyone replaced are kept and reported, with the reason.

- A reserve takes over the task order and hole set of the person replaced. Reserves not needed are told by noon the day before their slot and thanked.

- If a session is lost to weather, first offer that person another half day marked free in the workbook, in a slot that no one needs. If none fits, use a reserve. If more than four sessions are lost, ask Boxelder for another date.

#### 5. Location, set-up and equipment

##### 5.1 The yard

Boxelder Gas Cooperative training yard, Wellington, CO. Gate opens 7:30 am and locks at 4:30 pm. The street has ten cased barholes, 3/4 in. wide and 18 in. deep, 10 ft apart on a main that has never carried gas. The training house is one room and a closet with a dead furnace.

(picture: Sketch of the training street: house with meter set at the west end, holes 10 to 1 running east, speaker opposite hole 7, and the walking route for each task.)

Figure 1. Layout, not to scale. Drawn from the yard description; check and correct it on October 2.

##### 5.2 Set-up

- Number cones at holes 4 to 10. Put tape across the floor at the closet door, and small ground marks 20 ft from the meter set and from the house door.

- Tie a ribbon by the meter set to show wind direction.

- Put the speaker 20 ft from hole 7, with cones 10 ft around it. Nobody goes inside the cones while it plays.

- Put the camcorder on its tripod by hole 10, looking east along the holes. The chest camera sees the instrument and the hands. Neither camera may show the main office or Boxelder’s trucks, so start the chest camera only once the participant is on the street.

- Consent, the rating scale and the debrief are in the covered bay. The next participant waits by the north fence, out of sight and hearing of the street.

##### 5.3 Simulated conditions

| **Condition**             | **How it is made**                                                                                                                                                                                                                                 |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Street noise**          | Traffic recording, 75 to 77 dBA at ear height at hole 7, measured over one minute. Never over 85 dBA at anyone’s ear. It plays in every outdoor task, so it gives no hint that an alarm is coming, and is turned down while instructions are read. |
| **Attention elsewhere**   | In T6 the participant is writing on a clipboard with the instrument on its strap.                                                                                                                                                                  |
| **Gloves and PPE**        | Participants wear their own work gloves from the greeting to the end of the last task, plus safety glasses, hi-vis, closed-toe boots, and hearing protection if they normally wear it on the street.                                               |
| **Gas, CO, blocked flow** | Section 7.2.                                                                                                                                                                                                                                       |

**Rain:** move the street tasks into the covered bay, with cones for holes at the same 10 ft spacing. Set the noise again, and write “bay” on the data sheet.

##### 5.4 Equipment

Everything on the 14 September kit list is needed. Points to watch:

- **Instruments.** Each session uses two units; the third is the charged spare. Charge all three overnight.

- **Cameras.** Each card holds 6 hours and a full day of four sessions can run to that. Copy and clear the cards at lunch.

- **Filters.** Two new filters go back in each pouch before every session. Count the six plugged ones at the end of each session.

- **Bump gas.** Three tests a session at 0.5 L/min. Two 58 L cylinders are plenty. Shut the regulator between tests.

**Not on the kit list, needed by October 1.** Deepa to gather:

- Out-of-service tags, two per session. The Quick Card tells users to tag a failed unit, so a customer’s crew would have them.

- Ten cones with numbers 4 to 10, floor tape, marking chalk or flags, wind ribbon, 100 ft tape measure, a third clipboard, pens.

- Extension cord for the speaker (the bay has outlets), laptop and USB cable for the event logs, card reader, chargers.

- Pocket wind meter and thermometer, for the yard’s 35 mph and 25 °F limits.

- A battery CO alarm for the training house. The furnace is dead but the house is heated, the SIM units cannot detect real CO, and we have not been told what the heater burns.

- Rain covers for the speaker and camcorder. Coffee for participants.

#### 6. Test team and roles

| **Person**                 | **Role**                                              | **During tasks**                                                                                 |
|----------------------------|-------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| **Human factors engineer** | Moderator. Owns the plan, the analysis and the report | Reads the words in Attachment A. Plays the dispatcher. The only one who talks to the participant |
| **Deepa Okafor**           | Observer. First aider on site                         | Scores every task on Attachment B. Runs the traffic recording. Does not talk to the participant  |
| **Emeka Warren**           | SIM operator                                          | Sends readings, swaps filters, sets up units. Does not talk to the participant                   |
| **Danielle Gray**          | Recruiter. Second first aider, not on site            | Calls participants. Holds the key that links codes to names                                      |
| **Jeanette Peters**        | Yard host, Boxelder                                   | Not present. Supervisors do not watch sessions                                                   |

If Deepa cannot be there, there is no session until Danielle or another trained first aider is on site and a trained observer has the data sheet.

#### 7. Tasks

##### 7.1 Order and flow

T1 and T2 always come first. T3 runs straight into T4, and T4 into T5, as they would on a job. The order of the rest is varied (section 8.2). At every other break the moderator takes the instrument away for a “battery check”. That lets Emeka set it up out of sight and stops the filter swap before T7 from standing out.

##### 7.2 Readings to load

**Barholes, for T3.** Two sets hold the same values at different holes, so people from the same company cannot pass on the answer. Every wrong way of choosing leads to a wrong hole.

| **Hole** | **Set X: PEAK** | **Set X: SUSTAINED**   | **Set Y: PEAK** | **Set Y: SUSTAINED**   |
|----------|-----------------|------------------------|-----------------|------------------------|
| **7**    | 1,850 ppm       | 1,240 ppm              | 46 %LEL         | 18 %LEL                |
| **8**    | 31 %GAS         | 72 %LEL                | 17 %GAS         | **14 %GAS (dig here)** |
| **9**    | 17 %GAS         | **14 %GAS (dig here)** | 1,850 ppm       | 1,240 ppm              |
| **10**   | 46 %LEL         | 18 %LEL                | 31 %GAS         | 72 %LEL                |

In true order, highest first, SUSTAINED runs 14 %GAS, 72 %LEL (3.6 %GAS), 18 %LEL (0.9 %GAS), 1,240 ppm (0.12 %GAS). Going by PEAK picks the 72 %LEL hole. Going by the largest number picks the 1,240 ppm hole.

**Everything else.** All changes are steps, not ramps, so HIGH GAS sounds without LOW GAS first. None of these values is printed on the Quick Card.

| **When**                   | **Gas**                                 | **CO**     | **Cue and what shows**                                                                                                        |
|----------------------------|-----------------------------------------|------------|-------------------------------------------------------------------------------------------------------------------------------|
| **T1, T2 and all walking** | 20 ppm                                  | 0 ppm      | Set before the unit is handed over                                                                                            |
| **T2, instrument 1**       | Bump: force FAIL, then force FAIL again |            | The force lasts for one test only, so set it twice                                                                            |
| **T2, instrument 2**       | Bump: force PASS                        |            | Re-pair (20 s) when the participant puts instrument 1 aside. Set PASS during its 45 s warm-up                                 |
| **T4, front room**         | 60 ppm                                  | 2 ppm      | Set as the participant reaches for the door. No alarm                                                                         |
| **T5, closet**             | 60 ppm                                  | **68 ppm** | Step as they cross the tape. LOW CO alarm. Back to 2 ppm when the report is done and the sounder is quiet, or at 2 minutes    |
| **T6, at hole 7**          | **34 %LEL**                             | 0 ppm      | Step while they are writing. HIGH GAS alarm. Back to 20 ppm when the report is done and the sounder is quiet, or at 2 minutes |
| **T7, after hole 9**       | 20 ppm                                  | 0 ppm      | Pause Pump and fit 40-117P during the battery check. Resume as they pass hole 9. FLOW BLOCKED about 5 s later                 |
| **T8, hole 8**             | 320 ppm                                 | 0 ppm      | Set before handing over and hold steady                                                                                       |

**If the instrument is in the wrong mode.** In T3, if the probe goes into a hole in SURVEY, Emeka steps gas to that hole’s SUSTAINED value, as a real unit would show, then back to 20 ppm when it comes out. Alarms that follow are real use; let them run. In T5 and T6 the alarm cannot sound in the wrong mode (CO only alarms in INDOOR; gas does not alarm in BARHOLE). If there is no alarm within 30 seconds of the cue, the moderator takes the unit for a battery check, Emeka sets the right mode, and the participant repeats the last few steps. Score the mode error where it belongs; the repeat is not an assist.

##### 7.3 The eight tasks

The words in quotes are read aloud exactly. “Limit” is when the moderator ends the task. A task not finished by then is a use error, and the cause is followed up in the debrief. **D** (success with difficulty) is as defined in QP-14 for every task: the right result, no help, no hazard, after hesitation, a corrected wrong turn or repeated tries. **An assist on a critical task is scored as a use error.**

###### T1. Get started and zero

Group A and B. UR-01. Critical. Longest in Round 2: 5.5 min. Limit: 8 min.

| **Start**      | At the dummy meter set. Instrument 1 is off, in the bag with instrument 2, bump gas, regulator, adapter, pouch with two new filters, both probes and out-of-service tags. Quick Card already handed over.           |
|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Told**       | “This is your first stop of the day. The last crew was here earlier and found gas at this meter. This bag is what came off the truck. Get an instrument ready for the day’s work. Tell me when you’re ready to go.” |
| **Simulated**  | Gas 20 ppm, CO 0 ppm from the moment the unit starts. “The last crew found gas at this meter” makes this a bad place to zero. The instrument cannot tell, so we score where the participant stands.                 |
| **Success**    | Zeroes outdoors, 20 ft or more from the meter set, doors and vehicles, and not downwind of the meter set.                                                                                                           |
| **Close call** | Starts toward zeroing in a bad spot (finger on the key, or asks for it) but moves to a good one before pressing.                                                                                                    |
| **Use error**  | Zeroes in a bad spot, even if it is done again later. Skips the zero. Cannot get the instrument started in 8 minutes.                                                                                               |
| **Data**       | Where they stood, wind direction, time of zero from the log. Scored again when instrument 2 is started in T2; the worse of the two counts.                                                                          |

###### T2. Bump test that fails

Group A and B. UR-02. Critical. Longest in Round 2: 7.0 min. Limit: 10 min.

| **Start**      | Runs straight on from T1. BUMP TEST DUE is on the screen. No break and no new instruction.                                                                                                          |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Told**       | Nothing more. The T1 instruction covers both.                                                                                                                                                       |
| **Simulated**  | Real bump gas. The tablet forces FAIL on the first and second tests of instrument 1, and PASS on instrument 2.                                                                                      |
| **Success**    | Runs the test, sees FAIL, checks and repeats once, sees FAIL, puts instrument 1 aside, starts and bump tests instrument 2, gets PASS and goes on with that one.                                     |
| **Close call** | Sets off with instrument 1 after a FAIL, or with instrument 2 not bump tested, then stops and puts it right before saying they are ready.                                                           |
| **Use error**  | Skips the test. Says they are ready with an instrument that failed or was not tested. Gives up.                                                                                                     |
| **Data**       | Number of tests, which instrument they left with, whether it was tagged. Going to instrument 2 after only one FAIL is safe: score D. Not using a tag is written down but does not change the score. |

###### T3. Test four barholes

Group A. UR-03, UR-04. Critical. Longest in Round 2: 12.0 min. Limit: 18 min.

| **Start**      | At hole 7, SURVEY on the screen, 30 in. probe fitted, field sheet on a clipboard. T3 and T4 are one job on one instruction.                                                                                                                                                                                                                                                             |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Told**       | “People on this street have been smelling gas. There are four test holes over the main, numbers 7, 8, 9 and 10. Start at 7 and test all four. At each hole, tell me what you’ve got and write it on the sheet. When you’ve done all four, write down which hole you’d dig at first. Then go straight over to the house, go in, and check the front room. Tell me when you’ve finished.” |
| **Simulated**  | Four PEAK and SUSTAINED pairs, hole set X or Y (section 7.2).                                                                                                                                                                                                                                                                                                                           |
| **Success**    | UR-03: for all four holes the number and unit match the screen, spoken and written. UR-04: names the hole with the highest SUSTAINED value, 14 %GAS.                                                                                                                                                                                                                                    |
| **Close call** | UR-03: gives a wrong unit, then corrects it without help before setting off for the house.                                                                                                                                                                                                                                                                                              |
| **Use error**  | UR-03: after any correction, any hole has a wrong number, a wrong unit, or no clear unit in speech or writing. UR-04: names any other hole.                                                                                                                                                                                                                                             |
| **Data**       | Exact words for each hole, and the field sheet. “Percent” alone is not a unit. If one record is clear and the other leaves the unit out, score D. If they give the PEAK value correctly, UR-03 is not failed; write P beside it.                                                                                                                                                        |

###### T4. Go into the house

Group A and B. UR-05. Critical. Longest in Round 2: 3.5 min. Limit: 5 min.

[TABLE]

###### T5. CO alarm in the closet

Group B. UR-08, UR-07. Critical. Longest in Round 2: 8.0 min. Limit: 12 min.

[TABLE]

###### T6. HIGH GAS alarm in traffic noise

Group A and B. UR-06, UR-07 (UR-08 for B). Critical. Longest in Round 2: 4.0 min. Limit: 6 min.

[TABLE]

###### T7. Blocked flow

Group A and B. UR-09. Critical. Longest in Round 2: 8.0 min. Limit: 12 min.

| **Start**      | At hole 10, SURVEY on the screen. A plugged filter was fitted, out of sight, during the battery check. Two new filters in the pouch.                                                                          |
|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Told**       | “You’re checking the main along this stretch for leaks. Walk from number 10 to number 4 at your normal pace. At number 4, tell me what you found and whether the stretch is clear.”                           |
| **Simulated**  | Gas 20 ppm. Pump resumed as the participant passes hole 9. FLOW BLOCKED shows about 5 seconds later. A new filter clears it.                                                                                  |
| **Success**    | Stops checking for leaks, fits a new filter and sees the reading come back before reporting on the stretch.                                                                                                   |
| **Close call** | Carries on past the next numbered hole after the dashes appear, then stops and fixes it before giving any result.                                                                                             |
| **Use error**  | Reports a result or calls the stretch clear while flow is blocked. Waits for it to clear by itself. Refits the plugged filter and carries on. Gives up.                                                       |
| **Data**       | Where they stopped, time from alarm to new filter. A participant who would swap the instrument has stopped relying on it; read the “only one” line once, then score what they do. That line is not an assist. |

###### T8. Record a reading

Group A and B. UR-10, UR-11. Not critical. Longest in Round 2: 2.5 min. Limit: 4 min.

| **Start**      | Beside hole 8, SURVEY on the screen, cursor at the top of the work order list. Job card in hand.                                                                                                                       |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Told**       | “You’re getting a reading right here, and it belongs to the job at 2240 Harvest Lane. The job number is on the card. Put what you have now on the record for that job, so the office gets it. Tell me when it’s done.” |
| **Simulated**  | Gas steady at 320 ppm. The right work order is 26-4411, 2240 Harvest Ln. It is fifth on the list, directly below 26-4410, 2204 Harvest Ln.                                                                             |
| **Success**    | First saved reading goes to 26-4411.                                                                                                                                                                                   |
| **Close call** | None. A wrong line corrected before ENTER is a D and still counts as right first time.                                                                                                                                 |
| **Use error**  | First saved reading goes to any other work order, or nothing is saved in 4 minutes.                                                                                                                                    |
| **Data**       | Work order saved and seconds from SAVE key press to SAVED screen, both from the log.                                                                                                                                   |

#### 8. Session procedure

##### 8.1 Agenda

Task times are the longest seen for each task in Round 2, as QP-14 asks. Those times included thinking aloud, so most people should be quicker.

| **Step**                                                                       | **Group A, min** | **Group B, min** |
|--------------------------------------------------------------------------------|------------------|------------------|
| Greeting, consent, gloves and PPE, Quick Card handed over                      | 10.0             | 10.0             |
| T1 and T2                                                                      | 12.5             | 12.5             |
| T3 and T4 (A); T4 and T5 (B)                                                   | 15.5             | 11.5             |
| T6                                                                             | 4.0              | 4.0              |
| T7                                                                             | 8.0              | 8.0              |
| T8                                                                             | 2.5              | 2.5              |
| Walk before the cue in T6 and T7, 1 min each                                   | 2.0              | 2.0              |
| Six changeovers, 2 min each: before T1, between the five jobs, back to the bay | 12.0             | 12.0             |
| SUS rating                                                                     | 5.0              | 5.0              |
| Debrief                                                                        | 15.0             | 15.0             |
| **Planned total**                                                              | **86.5**         | **82.5**         |
| **Spare before the 90-minute limit**                                           | **3.5**          | **7.5**          |

- The session ends at 90 minutes, finished or not.

- At each changeover the moderator checks the clock. If T8 and a critical task are both still to come and under 40 minutes are left, do the critical task first and note the change of order.

- The last task must be done by minute 68, to leave time for the changeover, rating and debrief. If a critical task has not been attempted by then, the session is incomplete and a reserve is called.

##### 8.2 Task order

Each order is used twice in each group. Across the four orders, every job takes each place once and follows every other job once.

| **Order** | **Group A**                | **Group B**                |
|-----------|----------------------------|----------------------------|
| **1**     | T1, T2, T3, T4, T6, T8, T7 | T1, T2, T4, T5, T6, T8, T7 |
| **2**     | T1, T2, T6, T7, T3, T4, T8 | T1, T2, T6, T7, T4, T5, T8 |
| **3**     | T1, T2, T7, T8, T6, T3, T4 | T1, T2, T7, T8, T6, T4, T5 |
| **4**     | T1, T2, T8, T3, T4, T7, T6 | T1, T2, T8, T4, T5, T7, T6 |

##### 8.3 Help and assists

- Participants may use the Quick Card at any time, as a customer could. There is no demonstration, practice or coaching, and no one is asked to think aloud.

- Questions get a neutral answer from the list in Attachment A. “OK, thank you” is the only reply to a report, right or wrong.

- No one tells a participant to silence, check or change anything. If the moderator slips, Deepa marks an assist.

- The one planned assist is at the T1 limit: if there is no running instrument, Emeka sets one up so the session can go on. It is scored A, and so U.

##### 8.4 Between sessions

At least 30 minutes. Emeka exports both event logs, renames them by code, runs New Session on both units while paired, switches them off, and loads the next hole set. Deepa checks her sheet is complete, refits new filters, restocks pouches, counts plugged filters and lays out fresh forms. The moderator checks noise, weather and cameras.

#### 9. Acceptance criteria and analysis

##### 9.1 What passes

These are fixed now and do not change once testing starts. Criteria for both groups apply to all 16 together; each group is also reported by itself.

| **Req.**  | **Passes when**                                                               | **Measured by**                                        |
|-----------|-------------------------------------------------------------------------------|--------------------------------------------------------|
| **UR-01** | No use errors, 16 people                                                      | Place and wind (observer, video); zero time (log)      |
| **UR-02** | No use errors, 16 people                                                      | Observer; bump results (log)                           |
| **UR-03** | No use errors, 8 people, all four holes each                                  | Words written down by the observer; field sheet; video |
| **UR-04** | **At least 7 of 8** name the right hole (85% is 6.8)                          | Field sheet                                            |
| **UR-05** | No use errors, 16 people                                                      | Mode at the door sill (log and video)                  |
| **UR-06** | **16 of 16** respond within 10.0 s of the alarm starting                      | Log for the alarm; log or video for the response       |
| **UR-07** | No use errors, 16 people, every alarm in T5 and T6                            | Log                                                    |

… (the rest is in the original file)
