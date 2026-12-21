# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SCP-07\_SCADA\_Recovery\_Procedure\_Rev3.docx

[Open the file](output/SCP-07_SCADA_Recovery_Procedure_Rev3.docx) · Word document, 55 KB

| **Document** | **Revision** | **Effective** | **Owner**                                 | **Prepared by**                  | **Approved by**                                         |
|--------------|--------------|---------------|-------------------------------------------|----------------------------------|---------------------------------------------------------|
| SCP-07       | 3            | 06/01/2026    | Deepa Franklin, Operations Superintendent | A. Jordan, Rice's Point Controls | Randy Kaplan, General Manager (signature in section 13) |

[TABLE]

#### 1. Purpose, scope and when to use it

**Purpose.** To keep safe water going out, and to bring SCADA back, when the SCADA server is lost for any reason, including hardware failure and computer attack.

**Scope.** The SCADA server at the Water Treatment Plant (WTP), the operator screens, alarm texting and the historian (the stored record of readings). The controllers at the plant and in the field keep their own programs when the server is lost. The start and stop calls between the tank, the high service pumps and the wells go through the server, so **pumps must be run by hand until it is back**. Alarm texts also come from the server, so **no alarm texts go out while it is down**.

**When to use it.** Use it when the operator screens are blank, frozen or showing old values and the server does not come back, or when anything on the server or a screen looks like an attack. If in doubt, declare.

| **Part**                            | **Who it is for**                                       | **Sections** | **Starts on page**                              |
|-------------------------------------|---------------------------------------------------------|--------------|-------------------------------------------------|
| A. Keep water going                 | Operators                                               | 3 to 6       | [3](#part-a.-operators-keep-water-going)        |
| B. Lead and report                  | Incident lead and General Manager                       | 7            | [6](#part-b.-incident-lead-and-general-manager) |
| C. Restore SCADA                    | Rice's Point Controls, with the operator for the checks | 8 and 9      | [7](#part-c.-rices-point-restore-scada)         |
| D. Go back to normal and stay ready | Everyone                                                | 10 and 11    | [11](#part-d.-go-back-to-normal-and-stay-ready) |

This revision replaces Rev 2 (09/18/2023). Remove and destroy both printed copies of Rev 2 on June 1, 2026.

#### 2. Who does what, and telephone numbers

| **Role in this procedure**  | **Who**                                           | **What they do**                                                                                                                                        |
|-----------------------------|---------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| **WTP operator**            | Roy Roberts, or the duty operator                 | Declares the loss, unplugs, makes the first calls, runs the plant pumps by hand, keeps the paper log. Roy signs the acceptance checks for the District. |
| **Field operator**          | Clyde Adams, or the other operator on call        | Runs Well 3, Well 4 and Ridge Booster by hand.                                                                                                          |
| **Incident lead**           | Deepa Franklin. If she is away, Randy Kaplan      | Leads the response, decides which backup is used (with Rice's Point), gets the safe opened, keeps the time.                                             |
| **General Manager**         | Randy Kaplan                                      | Calls the insurer and reports to the State if an attack is suspected.                                                                                   |
| **Office Manager**          | Abebe Davis                                       | Opens the fire safe and the storage room at the District office. Keeps the password sign-out sheet.                                                     |
| **Rice's Point technician** | Justin Yoshida, or whoever the service desk sends | The only person who restores the server.                                                                                                                |

**Contacts** (checked 05/14/2026)

| **Name**                               | **Job**                                   | **Phone**        | **When to call**                                                                    |
|----------------------------------------|-------------------------------------------|------------------|-------------------------------------------------------------------------------------|
| 1\. Rice's Point Controls service desk | SCADA contractor, 24-hour line            | **218-555-0190** | First outside call, day or night. On site within 2 hours.                           |
| 2\. Deepa Franklin                     | Operations Superintendent, incident lead  | **218-555-0117** | Right after Rice's Point.                                                           |
| Randy Kaplan                           | General Manager                           | **218-555-0110** | If Deepa does not answer. Also has the fire safe combination.                       |
| Roy Roberts                            | Lead Operator                             | **218-555-0121** | On-call rotation.                                                                   |
| Clyde Adams                            | Operator                                  | **218-555-0168** | On-call rotation. New number since 03/2026.                                         |
| Abebe Davis                            | Office Manager                            | **218-555-0133** | To open the fire safe and storage room, any hour.                                   |
| Reggie Grant                           | Rice's Point Service Manager              | **218-555-0181** | If the service desk does not answer in 15 minutes.                                  |
| Justin Yoshida                         | Rice's Point Controls Technician          | **218-555-0184** | Go through the service desk first.                                                  |
| Ashley Jordan                          | Rice's Point Information Security Analyst | **218-555-0187** | Malware questions and evidence.                                                     |
| Lakes Municipal Insurance Pool         | Cyber claims line, 24-hour                | **218-555-0155** | Same day, if an attack is suspected. Member number is on the card in the fire safe. |
| Minnesota Duty Officer                 | State 24-hour emergency line              | **800-422-0798** | At once, for loss of pressure or doubt about water safety.                          |

#### Part A. Operators: keep water going

##### 3. Declare, unplug and call

[TABLE]

[TABLE]

##### 4. Run the plant by hand

Pump switches are Hand-Off-Auto (H-O-A). HAND runs the pump. OFF stops it. A site is **under local control** when every pump switch is out of AUTO and each pump has been proved to run in HAND.

[TABLE]

| **Reading**                   | **Level** | **Gauge**            | **What to do**                                                                 |
|-------------------------------|-----------|----------------------|--------------------------------------------------------------------------------|
| North Tank, high              | 29 ft     | 50.6 psi             | Stop the high service pump                                                     |
| North Tank, low               | 22 ft     | 47.6 psi             | Start one high service pump                                                    |
| **North Tank, emergency low** | **18 ft** | **45.9 psi**         | **Start the second high service pump. Call the Superintendent, 218-555-0117**  |
| Clearwell, high               | 10 ft     | 10 ft on sight gauge | Stop the wells                                                                 |
| Clearwell, low                | 6 ft      | 6 ft on sight gauge  | Start the wells                                                                |
| Free chlorine, WTP tap        |           | 0.8 to 1.5 mg/L      | Outside this range: adjust CF-1, retest in 15 minutes, call the Superintendent |

The North Tank gauge is on the main in the WTP pump room. It reads a little high while a high service pump runs, so stop the pump for a true reading. To turn the gauge into tank level:

| **psi** | 45.5 | 46.0 | 46.5 | 47.0 | 47.5 | 48.0 | 48.5 | 49.0 | 49.5 | 50.0 | 50.5 |
|---------|------|------|------|------|------|------|------|------|------|------|------|
| **ft**  | 17.1 | 18.3 | 19.4 | 20.6 | 21.7 | 22.9 | 24.0 | 25.2 | 26.3 | 27.5 | 28.7 |

| **Loss of pressure, or any doubt that the water is safe:** call the Minnesota Duty Officer at once, **800-422-0798**, then the Superintendent. |
|------------------------------------------------------------------------------------------------------------------------------------------------|

##### 5. Run the wells and Ridge Booster by hand

**Field operator: take this page with you and bring it back.** The plant is waiting for your calls. Clock limit: 60 minutes from the declaration.

[TABLE]

**If a pump will not run, or a reading is well off:** turn it OFF, phone the WTP operator, and go on to the next site. The WTP operator calls the Superintendent.

##### 6. Put the pumps back in AUTO

**Do not start this until Rice's Point and the WTP operator have passed checks 1 to 11 in section 9.**

| **Step** | **Who**        | **What to do**                                                                                               | **Time** |
|----------|----------------|--------------------------------------------------------------------------------------------------------------|----------|
| **6.1**  | WTP operator   | Phone the field operator: checks 1 to 11 are passed, go to AUTO.                                             |          |
| **6.2**  | WTP operator   | WTP: **HSP-1, HSP-2 and CF-1** to AUTO. **Turn the fluoride pump back on.**                                  |          |
| **6.3**  | Field operator | **Well 3:** H-O-A to AUTO.                                                                                   |          |
| **6.4**  | Field operator | **Well 4: drive first, then switch.** Press LOC/REM so the display shows **REM**. Then H-O-A to AUTO.        |          |
| **6.5**  | Field operator | **Ridge Booster:** BP-1 and BP-2 to AUTO. Lock the panel. Phone the WTP operator.                            |          |
| **6.6**  | WTP operator   | Write the time every site is in AUTO. **Keep making 2-hour rounds until check 12 (alarm texts) has passed.** |          |

#### Part B. Incident lead and General Manager

##### 7. Lead, decide and report

[TABLE]

**Recovery targets (Policy 6.4.3).** Clock time from the declaration in step 3.1 to acceptance in section 9. Nothing is taken out for breaks or travel.

| **Service**                         | **Time to recover** | **Time accepted** | **Data loss allowed**         | **Start time of backup used** |
|-------------------------------------|---------------------|-------------------|-------------------------------|-------------------------------|
| **Hand operation, every pump site** | 60 minutes          |                   | Not applicable                | Not applicable                |
| **SCADA monitoring and control**    | 8 hours             |                   | 7 days (server image)         |                               |
| **Alarm texting**                   | 8 hours             |                   | Same server image             |                               |
| **Historian**                       | 24 hours            |                   | 48 hours (historian database) |                               |

Data loss runs from the start time of the backup that was restored to the declaration of loss.

#### Part C. Rice's Point: restore SCADA

##### 8. Restore the server

**Only Rice's Point does this section.** The operators should have hand operation finished before you arrive. Times in brackets are from the May 13, 2026 drill.

| **What you need**                                                                                                        | **Where it is kept**                                                                |
|--------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| Spare server, SCADA-SPARE (72 lb, use the cart)                                                                          | Storage room, District office. Same model as SCADA-SRV1, no operating system on it. |
| Recovery stick for the T350 servers, labeled with date and server model                                                  | Copy 1 taped inside the spare. Copy 2 in the fire safe.                             |
| Offline backup disk, A or B (encrypted)                                                                                  | Fire safe, District office. The other one is plugged into NAS-01.                   |
| Backup password                                                                                                          | Sealed envelope in the fire safe. Sign the sign-out sheet.                          |
| Ignition license key, and admin passwords for the servers, SW-01 and FW-01                                               | **Location to be filled in by Justin Yoshida before signature**                     |
| Laptop, USB write blocker, bench switch, one stick with a malware scanner and current definitions, one empty clean stick | Bring from Rice's Point.                                                            |

[TABLE]

**Steps**

[TABLE]

##### 9. Acceptance checks

A service goes back into use only when **all** of its checks have passed. Rice's Point and the WTP operator do them together. If a check fails, fix the cause, test again and write down both results.

[TABLE]

**Acceptance.** Roy Roberts signs for the District.

| **Service**                                       | **Date and time accepted** | **For the District (Roy Roberts)** | **For Rice's Point (technician)** |
|---------------------------------------------------|----------------------------|------------------------------------|-----------------------------------|
| **SCADA monitoring and control (checks 1 to 11)** |                            |                                    |                                   |
| **Alarm texting (check 12)**                      |                            |                                    |                                   |
| **Historian (checks 13 and 14)**                  |                            |                                    |                                   |

#### Part D. Go back to normal and stay ready

##### 10. Return to normal

The spare stays in service until SCADA-SRV1 has been wiped (or repaired), rebuilt and checked. Then there is one planned changeover, in daytime, with every pump in hand. **Both servers use the same address. Never have both on SW-01.**

[TABLE]

##### 11. Backups, tests and upkeep

**Every night**

| **Starts** | **Job**                                                 | **Goes to**                                   |
|------------|---------------------------------------------------------|-----------------------------------------------|
| **00:30**  | Ignition gateway backup                                 | NAS-01                                        |
| **01:30**  | SCADA-SRV1 system image (C: drive)                      | NAS-01                                        |
| **02:15**  | Historian database                                      | NAS-01                                        |
| **03:30**  | Offline copy of the latest set (takes up to 80 minutes) | Disk A or B, whichever is plugged into NAS-01 |

**Every morning, seven days a week**

| **Step** | **Who**       | **What to do**                                                                                                                                                                                |
|----------|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **11.1** | Duty operator | If anything looks wrong with SCADA, **do not swap**. Go to section 3.                                                                                                                         |
| **11.2** | Duty operator | On morning rounds, **by 07:30**, swap disks A and B on NAS-01. The one you plug in comes from the fire safe. Write today's date on the label of the disk you take out. That is the fresh one. |
| **11.3** | Duty operator | Take the fresh disk to the fire safe at the District office the same morning. Abebe Davis or Randy Kaplan opens the safe.                                                                     |
| **11.4** | Rice's Point  | If a nightly job fails, find the cause and run it again the same day. With one disk swap a day, a single missed historian backup can push the fire safe copy past the 48-hour limit.          |

**Tests and upkeep**

| **What**                                                    | **Who**                   | **When**                                                                                              |
|-------------------------------------------------------------|---------------------------|-------------------------------------------------------------------------------------------------------|
| Test text to every on-call phone, to check the alarm roster | Roy Roberts               | First Monday of each month, from 06/01/2026                                                           |
| Repeat of the hand operation part of the drill              | Deepa Franklin            | By 09/30/2026                                                                                         |
| Full recovery drill                                         | Deepa Franklin            | May 2027, then every year. At least every second test is a real restore. The other may be a tabletop. |
| Remake both recovery sticks                                 | Rice's Point              | After any server change                                                                               |
| Change the backup password and reseal the envelope          | Rice's Point, Abebe Davis | Whenever the envelope has been opened                                                                 |
| Check contacts, addresses and steps in this procedure       | Deepa Franklin            | At every test, and whenever staff, telephone numbers, servers, network or pump drives change          |

Work to separate NAS-01 further from the server is due 06/30/2026. It does not change the rule in step 8.6: if malware is suspected, NAS-01 is not used.

##### 12. Revision history

| **Rev** | **Date**   | **By**     | **What changed and why**                                                                                              |
|---------|------------|------------|-----------------------------------------------------------------------------------------------------------------------|
| 0       | 05/02/2017 | D. Coleman | First issue.                                                                                                          |
| 1       | 07/12/2021 | D. Coleman | Ignition replaces old HMI package. Recovery USB stick added.                                                          |
| 2       | 09/18/2023 | D. Coleman | Nightly historian backup and weekly USB disk added.                                                                   |
| 3       | 06/01/2026 | A. Jordan  | Full replacement after the May 13, 2026 drill (TR-2026-01), the May 14 debrief and changes since 2023. Details below. |

| **What changed in Rev 3**                                                                                                                                 | **Why**                                                                                                                    |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| First outside call is Rice's Point's 24-hour line. Contact list replaced.                                                                                 | D. Coleman left the District in 08/2025 and the number is out of service. Clyde Adams has a new number.                    |
| Suspected malware: unplug the server and leave it on, instead of powering it off. Also unplug HMI-01, NAS-01 and the internet line, and shut off the VPN. | Powering off wipes memory an investigator would want. Everything the server can reach has to be cut off.                   |
| Suspected malware: restore only from the fire safe disk. Hardware failure: restore from NAS-01.                                                           | NAS-01 can be reached from the server, so an attacker could reach it too. After a hardware failure it is safe and fresher. |
| Operators declare, unplug and run by hand. Only Rice's Point restores the server.                                                                         | Hand operation should be finished before the technician arrives.                                                           |
| Well 4: drive to LOC, 52 Hz, Start. Back to REM before AUTO.                                                                                              | Drive replaced in 10/2024. The pump did not start from the H-O-A switch.                                                   |
| Ridge Booster: where the keys are. BP-2 is proved, as well as BP-1.                                                                                       | The panel was locked and the key was not on the operator ring.                                                             |
| Backup password now in the fire safe. New recovery sticks, inside the spare and in the fire safe.                                                         | The envelope was not where staff looked. The old stick was made for the previous server and could not see the disks.       |
| New addresses. SW-01 port 5 accepts the spare, with the clearing command kept.                                                                            | Addresses changed in 02/2024. The port shut down when the spare was plugged in.                                            |
| Added: read-only disk and integrity check, malware scan on the bench switch, new passwords, license activation, scan of HMI-01.                           | Done on the day and agreed at the debrief.                                                                                 |
| 14 acceptance checks, signed by Roy Roberts for the District.                                                                                             | Rev 2 only said to check that values look right.                                                                           |
| New section on return to normal. Paper log readings go into the historian.                                                                                | Rev 2 had nothing on going back to the rebuilt server.                                                                     |
| Offline disk copied and swapped every day, not every Monday.                                                                                              | The disk used in the drill was 54 hours old. The limit for the historian is 48.                                            |
| Roles, insurer and State reporting, recovery targets and monthly alarm roster test added.                                                                 | Policy 6.4, adopted 01/22/2025, and the drill. One phone number in the alarm roster was out of date.                       |

##### 13. Approval

Approved for use from June 1, 2026.

| **Signature** |                               |
|---------------|-------------------------------|
| **Name**      | Randy Kaplan, General Manager |
| **Date**      |                               |

## TR-2026-01\_SCADA\_Recovery\_Drill\_Test\_Record.docx

[Open the file](output/TR-2026-01_SCADA_Recovery_Drill_Test_Record.docx) · Word document, 45 KB

| **Test record**      | TR-2026-01                                                                                                                                                          |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Date and place**   | Wednesday, May 13, 2026, 7:45 a.m. to 3:45 p.m., then return to normal until 5:05 p.m. Water Treatment Plant, District office, Wells 3 and 4, Ridge Booster Station |
| **Procedure tested** | SCP-07 SCADA Recovery Procedure, Revision 2 (September 18, 2023)                                                                                                    |
| **Type of test**     | Real restore. The system was rebuilt on the spare server from a backup, while staff ran the pumps by hand.                                                          |
| **Required by**      | Policy 6.4, Cybersecurity and Emergency Recovery                                                                                                                    |

#### 1. Summary

SCADA is the computer system that watches the District's water system, starts and stops the pumps, and texts staff when something is wrong. On May 13 the District practiced losing it to a computer attack. Staff ran the pumps by hand while the system was rebuilt from a backup.

**The system was brought back the same day, and tank level and chlorine stayed within safe limits throughout. Two of the seven targets were missed.**

- **Hand operation took 66 minutes. The target is 60.**

- **The history of readings came back with a 54-hour gap. The limit is 48 hours.**

- The other five targets were met. Monitoring and control was back in 5 hours 54 minutes, against a target of 8 hours.

The written procedure was out of date, and staff had to work around it several times. A new revision takes effect June 1, 2026. Eleven corrective actions are listed in section 9. The hand operation part of the drill will be repeated by September 30, 2026.

#### 2. Scenario, and what was and was not included

**Scenario.** At the start of the shift, staff find a ransom note on the SCADA server and old readings on the operator screen. No real attack took place.

**Included**

- Declaring the loss, and cutting the affected computers off from the network and the internet

- Running every pump site by hand

- Rebuilding the server on spare equipment from an offline backup (a copy kept disconnected from the network)

- Checking and accepting each service, and then going back to the regular server

**Not included**

- Calls to the insurer and the State, which a real attack would require

- Restoring from the everyday network backup, which would be used after a simple equipment failure

- A night or weekend event, or travel time for the contractor's technician, who was already at the plant. In a real event the technician may need up to 2 hours to arrive, and that time counts toward the targets.

- Wiping and rebuilding the regular server. It was only disconnected, and was put back in service the same afternoon.

**Safety limits.** The drill would have been called off if the North Tank had dropped below 20 feet, or if chlorine had left the range of 0.8 to 1.5 mg/L. Neither happened. The lowest tank level recorded was 24.4 feet, and chlorine read 1.1 mg/L each time it was checked.

#### 3. Who took part

| **Name**       | **Organization and job**                   | **Part in the drill**                                                             |
|----------------|--------------------------------------------|-----------------------------------------------------------------------------------|
| Deepa Franklin | District, Operations Superintendent        | Led the response                                                                  |
| Roy Roberts    | District, Lead Operator                    | Declared the loss, ran the treatment plant by hand, accepted the restored screens |
| Clyde Adams    | District, Operator                         | Ran the wells and booster station by hand                                         |
| Abebe Davis    | District, Office Manager                   | Released the spare server, backup and password                                    |
| Randy Kaplan   | District, General Manager                  | Observer, until 10:00 a.m.                                                        |
| Justin Yoshida | Rice's Point Controls, Controls Technician | Disconnected the affected computers and restored the server                       |
| Reggie Grant   | Rice's Point Controls, Service Manager     | Ran the drill and kept the log                                                    |

Rice's Point Controls is the District's SCADA contractor.

#### 4. Results against the recovery targets

The targets are set in Policy 6.4.3. The clock ran from the declaration of loss at 8:40 a.m. until each service was accepted, with nothing taken out for breaks or travel.

| **Time to recover**                        | **Target** | **Accepted** | **Result**         | **Met?**                  |
|--------------------------------------------|------------|--------------|--------------------|---------------------------|
| **Hand operation, every pump site**        | 60 minutes | 9:46 a.m.    | 66 minutes         | **NOT MET**, by 6 minutes |
| **SCADA monitoring and control**           | 8 hours    | 2:34 p.m.    | 5 hours 54 minutes | Met                       |
| **Alarm texting**                          | 8 hours    | 2:57 p.m.    | 6 hours 17 minutes | Met                       |
| **Historian (stored history of readings)** | 24 hours   | 3:41 p.m.    | 7 hours 1 minute   | Met                       |

| **Data loss**                    | **Limit**   | **Backup taken**  | **Result**                | **Met?**                           |
|----------------------------------|-------------|-------------------|---------------------------|------------------------------------|
| **SCADA monitoring and control** | 7 days      | May 11, 1:30 a.m. | 2 days 7 hours 10 minutes | Met                                |
| **Alarm texting**                | Same backup | May 11, 1:30 a.m. | 2 days 7 hours 10 minutes | Met                                |
| **Historian**                    | 48 hours    | May 11, 2:15 a.m. | 54 hours 25 minutes       | **NOT MET**, by 6 hours 25 minutes |

Data loss is the age of the backup when the loss was declared. Anything recorded after the backup was made would be gone.

**Why hand operation was late.** A pump drive at Well 4 needed an extra step that the procedure did not give (5 minutes). At Ridge Booster the operator did not have the key to the control panel (10 minutes waiting for it).

**Why the historian missed its limit.** In a suspected attack only the offline backup can be trusted, and it was made once a week. From June 1 it is made every day. If each night's backup succeeds, the gap should then be no more than about 30 hours.

**What was really lost.** The 54 hours measure what a real attack would have cost. The regular server kept its history and went back into service that afternoon. Its own record has a gap only for the hours it was disconnected for the drill, when staff kept readings on paper.

#### 5. Timeline of main events

| **Time**     | **Event**                                                                                                                                |
|--------------|------------------------------------------------------------------------------------------------------------------------------------------|
| 7:45 a.m.    | Briefing at the treatment plant. Limits for stopping the drill agreed at 8:20.                                                           |
| **8:40**     | **Loss of SCADA declared. Clock starts.**                                                                                                |
| 8:44 to 8:46 | Server and operator screen disconnected. Internet and outside access cut.                                                                |
| 8:53         | Contractor reached, after the first number in the procedure proved to be out of service.                                                 |
| 8:57         | Treatment plant pumps under hand control.                                                                                                |
| 9:02         | Decision to restore only from the offline backup.                                                                                        |
| 9:12 to 9:24 | Well 3 running by hand, then Well 4 after a 5-minute delay.                                                                              |
| 9:33         | Operator at Ridge Booster without the panel key. Key arrives at 9:43.                                                                    |
| **9:46**     | **Every pump site under hand control.**                                                                                                  |
| 9:47         | Backup password found, after a 16-minute search.                                                                                         |
| 10:04        | Spare server, backup and password at the treatment plant.                                                                                |
| 10:18        | Startup media for the spare server does not work. New media ready at 11:06.                                                              |
| 11:22        | Server restore starts. Complete at 12:31 p.m.                                                                                            |
| 1:08 p.m.    | Restored server scanned for malicious software. Clean.                                                                                   |
| 1:24         | Network does not accept the spare server at first. Fixed at 1:37.                                                                        |
| 2:16         | Software license activated on the spare server.                                                                                          |
| **2:34**     | **SCADA monitoring and control accepted.**                                                                                               |
| 2:41         | First test alarm reaches 2 of 3 phones.                                                                                                  |
| 2:52         | All pumps back in automatic.                                                                                                             |
| **2:57**     | **Second test alarm reaches all 3 phones. Alarm texting accepted.**                                                                      |
| **3:41**     | **Historian accepted.** Drill ends at 3:45.                                                                                              |
| 3:50 to 4:38 | Pumps in hand again while the regular server goes back in service. All pumps in automatic at 4:31. Outside connections restored at 4:38. |
| 5:05         | Backup and spare server returned to storage.                                                                                             |

#### 6. Departures from the procedure, and problems found

**Departures.** Staff chose to do these things differently from Revision 2.

| **What was done differently**                                                                                                                 | **Why**                                                                             | **Effect**                                                                       |
|-----------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| The affected server was disconnected but left on. The procedure said to power it off.                                                         | Powering off destroys evidence an investigator would need.                          | No delay. Now in the procedure.                                                  |
| The offline backup was used instead of the network backup.                                                                                    | In an attack, only a copy kept disconnected can be fully trusted.                   | Safer, but the backup was older. The historian limit was missed.                 |
| Added steps: integrity check of the backup, scan for malicious software, new passwords, license activation, scan of the operator workstation. | To be sure the restored system was clean and would keep running.                    | Added time, within the 8-hour target. Now in the procedure.                      |
| Pumps went back to automatic at 2:52 p.m., 5 minutes before alarm texting was accepted.                                                       | Monitoring and control had been accepted, and the alarm roster was being corrected. | No effect. In Revision 3, plant rounds continue until alarm texting is accepted. |

**Problems.** Most have one cause: equipment, staff and telephone numbers changed after 2023 and the procedure was not updated.

| **Problem**                                                                                                                            | **Effect**                                                       | **Fixed by** |
|----------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|--------------|
| The first person to call had left the District, and the number was out of service.                                                     | 4 minutes lost                                                   | Revision 3   |
| Well 4 pump did not start from its switch. The drive, replaced in 2024, needs an extra step.                                           | 5 minutes lost. Helped cause the missed 60-minute target         | Action 7     |
| The operator did not have the key to the Ridge Booster panel.                                                                          | 10 minutes lost. Helped cause the missed 60-minute target        | Action 3     |
| The backup password was not where staff expected it.                                                                                   | 16-minute search                                                 | Actions 4, 5 |
| The startup media had been made for an older server and did not work on the spare.                                                     | 48 minutes lost                                                  | Action 1     |
| The network settings in the procedure were out of date.                                                                                | Little time lost. Current settings were on file                  | Revision 3   |
| The network did not accept the spare server at first.                                                                                  | 13 minutes lost                                                  | Action 6     |
| The software license did not carry over to the spare server.                                                                           | 35 minutes to activate. Some other checks went on meanwhile      | Revision 3   |
| One operator's new telephone number was not in the alarm roster. He did not get the first test alarm, and would have missed real ones. | 16 minutes until all phones were reached. Corrected the same day | Action 9     |
| The offline backup was older than the historian limit allows.                                                                          | Historian limit missed by 6 hours 25 minutes                     | Action 2     |

#### 7. Results of the acceptance checks

A service is accepted when all of its checks have passed. Eleven of the 14 checks passed on the first try. The other three passed on a second try.

| **No.**                          | **Check**                                            | **First try**     | **Time**   | **Second try**           |
|----------------------------------|------------------------------------------------------|-------------------|------------|--------------------------|
| **SCADA monitoring and control** |                                                      |                   |            |                          |
| 1                                | Server starts and its clock is right                 | Pass (clock set)  | 12:38 p.m. |                          |
| 2                                | Network connection working                           | **Fail**          | 1:24 p.m.  | Pass, 1:37 p.m.          |
| 3                                | Restored server free of malicious software           | Pass              | 1:08 p.m.  |                          |
| 4                                | Passwords changed                                    | Pass              | 1:10 p.m.  |                          |
| 5                                | SCADA software running and licensed                  | **Fail**          | 1:41 p.m.  | Pass, 2:16 p.m.          |
| 6                                | All 4 site controllers connected                     | Pass              | 1:43 p.m.  |                          |
| 7                                | All 412 readings and signals good                    | Pass              | 1:52 p.m.  |                          |
| 8                                | Tank level on screen within 0.5 feet of the gauge    | Pass              | 2:20 p.m.  |                          |
| 9                                | Pump starts and stops from the screen                | Pass              | 2:22 p.m.  |                          |
| 10                               | Chlorine on screen within 0.1 mg/L of a water sample | Pass              | 2:27 p.m.  |                          |
| 11                               | Control settings match the approved sheet            | Pass              | 2:33 p.m.  |                          |
| **Alarm texting**                |                                                      |                   |            |                          |
| 12                               | Test alarm reaches every on-call phone               | **Fail** (2 of 3) | 2:41 p.m.  | Pass (3 of 3), 2:57 p.m. |
| **Historian**                    |                                                      |                   |            |                          |
| 13                               | Old readings available up to the time of the backup  | Pass              | 3:38 p.m.  |                          |
| 14                               | New readings being stored                            | Pass              | 3:40 p.m.  |                          |

#### 8. Backup results, April 13 to May 12, 2026

These are the 30 days ending the day before the drill.

| **Backup job**            | **Runs** | **Succeeded** | **Succeeded with a warning** | **Failed** |
|---------------------------|----------|---------------|------------------------------|------------|
| SCADA settings, nightly   | 30       | 29            | 0                            | 1          |
| Full server copy, nightly | 30       | 28            | 1                            | 1          |
| Historian, nightly        | 30       | 28            | 0                            | 2          |
| Offline copy, weekly      | 5        | 5             | 0                            | 0          |
| **Total**                 | **95**   | **90**        | **1**                        | **4**      |

- **April 19:** a power outage stopped all three nightly jobs.

- **April 30:** the historian backup failed because the backup storage was full. It succeeded again the next night.

- **May 7:** one step of the full server copy had to be retried. The backup was completed.

The backup used in the drill was made on May 11, when every job succeeded.

#### 9. Corrective actions

Agreed at the debrief on May 14, 2026. Status is as of that date. Some actions are described in general terms, because this record is public.

| **No.** | **Action**                                                                                  | **Owner**                   | **Due**                 |
|---------|---------------------------------------------------------------------------------------------|-----------------------------|-------------------------|
| 1       | Make new startup media that works with the spare server. Remake it after any server change. | Justin Yoshida              | Done May 14, 2026       |
| 2       | Make the offline backup every day instead of every week.                                    | Roy Roberts, Justin Yoshida | June 1, 2026            |
| 3       | Give operators their own keys to the Ridge Booster panel.                                   | Clyde Adams                 | May 22, 2026            |
| 4       | Improve how the backup password is stored and signed out.                                   | Abebe Davis                 | Done May 14, 2026       |
| 5       | Change the backup password, since it was used in the drill.                                 | Justin Yoshida              | May 22, 2026            |
| 6       | Set up the network ahead of time to accept the spare server.                                | Justin Yoshida              | May 29, 2026            |
| 7       | Label the Well 4 drive with the steps for hand operation.                                   | Clyde Adams                 | May 22, 2026            |
| 8       | Make a further security improvement to the backup system.                                   | Justin Yoshida              | June 30, 2026           |
| 9       | Send a test alarm to every on-call phone on the first Monday of each month.                 | Roy Roberts                 | First test June 1, 2026 |
| 10      | Repeat the hand operation part of the drill.                                                | Deepa Franklin              | By September 30, 2026   |
| 11      | Hold the next full recovery drill.                                                          | Deepa Franklin              | May 2027                |

#### 10. Conclusion

**The recovery method works. Revision 2 of the procedure, as written, did not.** The District can rebuild SCADA from its offline backup within a working day and keep water supplied by hand while it does so. On May 13 that depended on experienced people working around out-of-date instructions, and two targets were missed.

Revision 3 takes effect June 1, 2026. With the actions in section 9, it addresses each problem found. It has not yet been tested. Three points still have to be shown in practice:

- **Hand operation within 60 minutes.** Without the two delays it would have taken about 51 minutes. The repeat drill by September 30, 2026 will test this.

- **Operators disconnecting the affected computers themselves.** Revision 3 gives them this job. On May 13 the contractor's technician did it.

- **The 8-hour target when the contractor has to travel.** The drill met it with 2 hours 6 minutes to spare, and travel could use nearly all of that. Revision 3 should save about an hour by removing the startup media and network delays.

**Approved by the General Manager**

| **Signature** |                               |
|---------------|-------------------------------|
| **Name**      | Randy Kaplan, General Manager |
| **Date**      |                               |
