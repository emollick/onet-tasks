# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MOP-2026-031\_DC1\_three\_alarms.docx

[Open the file](output/MOP-2026-031_DC1_three_alarms.docx) · Word document, 326 KB

Queensgate Exchange LLC. Required for any work on live power, cooling or meet-me room equipment.

#### 1. Job

[TABLE]

#### 2. Faults to be cleared

| **Alarm** | **Where**                                     | **Fault found**                                                                                                                                               | **Repair**                                                                                                               |
|-----------|-----------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **D-03**  | Panel B, position B-07: OVRN B feed           | Main fuse open since Sept 10, 14:22. 0.0 V at test point L. OVRN’s B power tray shorted. They changed it on Friday; their B input breaker is open and tagged. | **Job 1.** Prove the cable is clear, then fit a new 30 A main fuse and a new alarm fuse.                                 |
| **R-14**  | Rectifier G3, shelf 1. Serial RM50-2119-00473 | Fan stopped. Command 100%, speed 0 rpm. Output off since Sept 12, 03:11.                                                                                      | **Job 2.** Fit fan kit 848-2216 and move jumper JP4 from A to B, as the bulletin requires for this serial number.        |
| **B-21**  | Battery String 2, block 3. Serial FT2401-1129 | Block 3 at 12.42 V on float (limits 13.10 to 13.90 V). Blocks 1, 2 and 4 are inside. Midpoint deviation 0.71 V.                                               | **Job 3.** Replace block 3 only. One block is out and the string has under 36 months’ service (in service Mar 19, 2024). |

#### 3. Effect on customers

*Which loads lose power or a feed, for how long, and what protection is reduced while the work goes on.*

| **Customer or load**                                                                                                                                                                                                                                          | **Effect**                                                                                                                                                                                              | **When**                                    |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| Ohio Valley Radiology Network (OVRN)                                                                                                                                                                                                                          | No loss of power. Stays on the A feed only (fuse A-07, 20.6 A) until B-07 is back. If A-07 opened in that time, OVRN would go down.                                                                     | Until Job 1 is done, planned 00:50          |
| All loads on DC1, panels A and B: QX core router 1, QX meet-me room optical shelf, Tri-River Fiber, Kenton Wireless Backhaul, Spring Grove Broadband, Hopple Street Voice, OVRN, Basin City Schools Network, QX NOC and alarm panel, Licking Valley Telephone | No loss of power or feed. Less battery protection: with String 2 open, the other two strings carry the 168 A load for about **1.4 hours** if AC fails, against about 2.4 hours with three good strings. | While CB-S2 is open, planned 01:50 to 02:35 |
| Same loads                                                                                                                                                                                                                                                    | Five rectifiers, not six. No change: it has been so since Sept 12. 250 A available for a 168 A load.                                                                                                    | Until Job 2 is done, planned 01:35          |
| Same loads                                                                                                                                                                                                                                                    | Friday’s automatic battery test (Sept 18, 02:00) will not run.                                                                                                                                          | Test inhibited for 72 hours after Job 3     |

#### 4. People

[TABLE]

#### 5. Parts and test gear

*This list goes to stores. Give the maker’s part number, quantity and bin.*

| **Part number or ID**                                                             | **Description**                                                                                                                                      | **Qty** | **Bin**      | **For job** |
|-----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|---------|--------------|-------------|
| **Parts from stores**                                                             |                                                                                                                                                      |         |              |             |
| 848-4130                                                                          | Fuse, 30 A                                                                                                                                           | 1       | C-4          | 1: B-07     |
| 848-4100                                                                          | Alarm fuse, 0.18 A, from the open pack (1 to fit, 1 spare)                                                                                           | 2       | C-4          | 1: B-07     |
| 848-2216                                                                          | Fan kit, RM50 (fan, 4 screws, label). **Not 848-2210, which is in the same bin.** 848-2210 is withdrawn and must not be fitted                       | 1       | C-2          | 2: G3       |
| 848-1150                                                                          | Blank plate, rectifier position. Goes back to stores after                                                                                           | 1       | C-1          | 2: G3       |
| 848-3170                                                                          | Battery block 12V170FT, **serial FT2503-0418**. 52 kg (115 lb). **Not FT2503-0421, which stands next to it:** last charged Nov 2025 and only 12.71 V | 1       | Floor, bay 1 | 3: String 2 |
| 848-3305                                                                          | Terminal hardware kit, M8, one block                                                                                                                 | 1       | C-3          | 3: String 2 |
| 848-3390                                                                          | Terminal grease, 60 ml                                                                                                                               | 1       | C-3          | 3: String 2 |
| **Test gear and tools, power room cabinet**                                       |                                                                                                                                                      |         |              |             |
| TG-02                                                                             | DC/AC multimeter (volts and ohms)                                                                                                                    | 1       | Cabinet      | All         |
| TG-05                                                                             | DC clamp meter, 0 to 400 A                                                                                                                           | 1       | Cabinet      | 3           |
| TG-07                                                                             | Torque wrench, insulated, 2 to 20 N·m. Set to 8.0 N·m                                                                                                | 1       | Cabinet      | 3           |
| TG-08                                                                             | Torque driver, 0.3 to 1.2 N·m, with T10 and Phillips bits. Set to 0.6 N·m                                                                            | 1       | Cabinet      | 2           |
| TL-01                                                                             | Insulated tool set, 1000 V                                                                                                                           | 1       | Cabinet      | All         |
| TL-03                                                                             | ESD strap and bench mat                                                                                                                              | 1       | Cabinet      | 2           |
| TL-04                                                                             | Battery lift cart, 150 kg                                                                                                                            | 1       | Cabinet      | 3           |
| TL-06                                                                             | Battery gloves (2 pairs), face shields (2), insulating blanket, post caps                                                                            | 1 set   | Cabinet      | 3           |
| TL-07                                                                             | Breaker lock-off clip and tag (4 sets held)                                                                                                          | 1 set   | Cabinet      | 3           |
| TL-09                                                                             | Portable battery charger, 48 V 10 A. Only needed if step 3.42 fails                                                                                  | 1       | Cabinet      | 3           |
| TL-10                                                                             | Brass brush, bicarbonate of soda, vacuum                                                                                                             | 1 set   | Cabinet      | 3           |
| **Needed, but not listed in the plant record. Find these before Wednesday night** |                                                                                                                                                      |         |              |             |
| –                                                                                 | USB stick for the SC3 configuration                                                                                                                  | 1       | –            | Setting up  |
| –                                                                                 | Insulated tweezers for jumper JP4 (check whether TL-01 has them)                                                                                     | 1       | –            | 2           |
| –                                                                                 | Clean water by the battery trays                                                                                                                     | 1       | –            | 3           |
| –                                                                                 | Safety glasses, pairs                                                                                                                                | 2       | –            | All         |
| –                                                                                 | Paint marker for the battery bolts; labels for the old fan and old block                                                                             | 1       | –            | 2, 3        |

#### 6. Go / no-go checks

*Show the limit and the figure from the latest readings. The lead measures again on the night. Any “no” stops the job it applies to.*

[TABLE]

#### 7. Order and times

*All work must be finished 30 minutes before the window closes. Give the latest time each job may start. If that time has passed, the job does not start.*

[TABLE]

**Why this order.** Job 1 is first because Cheyenne has to be gone by 01:30. Job 2 comes before Job 3 because no battery string may be opened while a rectifier alarm is active. One job is finished and proved before the next one starts.

**If time slips.** There are 20 minutes to spare. Job times are Tessaro’s (Table 3-1) and include waiting. If Job 1 starts after 00:50, or Job 2 after 01:10, Job 3 will not fit and is left for another night. Do not skip Job 1 or Job 2 to save Job 3.

#### 8. Steps

*One table for each job, with one for setting up and one for closing down. One action for each step. Give the reading or sign that shows the step worked, and the maker’s document and step it comes from.*

| **Plant is live**     | It cannot be made dead. Each battery block stays live with its breaker open. Use insulated tools only. No rings, watches, badges or chains. |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| **Do not touch A-07** | It is the only thing feeding OVRN until Job 1 is done. It sits directly above B-07.                                                         |
| **Menus**             | Key the number: 4, then 2, opens menu 4-2. ESC goes back. Changes ask for the maintenance PIN.                                              |
| **Meter sign**        | Voltages are given without a sign. With the black lead on the return bar, the hot bus reads minus.                                          |
| **Temperature**       | Float is 54.0 V at 25 °C. It rises by 0.07 V for each degree colder and falls by the same for each degree warmer.                           |
| **Help at night**     | Tessaro support is closed (weekdays 7:00 to 18:00 Central). If a step does not give its expected result, stop there and use section 10.     |
| **Reference column**  | A bare number is a section of manual 790-4800 Issue 5. “TSB” is bulletin TSB-24-07. “QX” is our own added check, not from Tessaro.          |

##### Job: Setting up, 00:00 to 00:30

Where things are on the bay. The dark positions are the ones worked on tonight. Drawing is not to scale.

(picture: Front view of the bay showing G3, B-07, CB-S2 and String 2, and fuse A-07 marked do not touch)

| **No.** | **Step**                                                                                                                   | **Expected result**                                                                      | **Reference**   | **Time / initials** |
|---------|----------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|-----------------|---------------------|
| S1      | Take off rings, watches, badges and neck chains. Put on safety glasses. Both people.                                       | Nothing metal on hands, wrists or neck                                                   | 1.1             |                     |
| S2      | Check every part and tool against section 5. Read the part number on the fan kit and the serial number on the block.       | Fan kit **848-2216**. Block **FT2503-0418**. Fuse 30 A, **848-4130**                     | QX              |                     |
| S3      | Phone the NOC desk. Tell Ama that DC1 work is starting and which alarms she will see (section 9). Get the maintenance PIN. | Ama confirms. PIN received                                                               | 3.1 step 3      |                     |
| S4      | At menu 5-1 read the active alarms. Write them down: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_              | Three only: D-03 panel B pos 07, R-14 G3, B-21 String 2. **Anything else: do not start** | 3.1 step 1      |                     |
| S5      | At menu 1-1 read the plant figures.                                                                                        | Bus about 54.0 V. Load about 168 A. Battery current about +0.5 A. AC supply NORMAL       | Table 4-1       |                     |
| S6      | Put the USB stick in the SC3. At menu 6-2 save the configuration.                                                          | “Configuration saved to USB” is the newest line at menu 5-2                              | 3.1 step 2      |                     |
| S7      | Measure the bus at the plant test jacks with TG-02. Compare it with the display.                                           | About 54.0 V (53.98 V on Sept 14). Within 0.2 V of the display. \_\_\_\_\_\_\_\_ V       | 3.1 step 4      |                     |
| S8      | At menu 5-3 turn maintenance mode ON. Write the time.                                                                      | M-01 shows. It ends by itself after 4 hours. On at \_\_\_\_\_\_\_\_                      | 3.1 step 3, 4.3 |                     |
| S9      | Fill in “On the night” in section 6 for All jobs, Job 1 and Job 2. Leave the 10 kΩ check until step 1.8.                   | Every figure inside its limit. A “no” stops that job                                     | 3.1, 3.2        |                     |

##### Job: 1 of 3. D-03, replace fuse B-07. Planned 00:30 to 00:50, latest start 01:10

One person, one checking. Have ready: TG-02, insulated tools, fuses 848-4130 and 848-4100, phone.

| **No.** | **Step**                                                                                                                                            | **Expected result**                                                                                                           | **Reference**         | **Time / initials** |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|-----------------------|---------------------|
| 1.1     | Phone Cheyenne at the OVRN cabinet. Ask: is the B tray fault cleared, and is the B input breaker **open and tagged**? It stays open until you call. | She says: tray changed, breaker open, tag on. **Not there, or not open: do not pull the fuse.** Section 10, row D             | 7.2 step 3            |                     |
| 1.2     | At menu 3-1 read A-07.                                                                                                                              | About 20.6 A, fuse OK, and no more than 24 A. This is all of OVRN                                                             | 7.1                   |                     |
| 1.3     | At menu 3-2 read B-07.                                                                                                                              | 0.0 A, OPEN. All other fuses in use OK                                                                                        | 7.2 step 1            |                     |
| 1.4     | Find B-07 on panel B, the **lower** panel. Put a finger on the label. Layla reads it out loud.                                                      | Label says **B-07**. Red lamp on, flag up on its alarm fuse. Wrong lamp or label: stop and look again                         | 7.2 step 1, 7.1       |                     |
| 1.5     | With TG-02 on DC volts, measure from test point L of B-07 to the return bar.                                                                        | Near **0 V** (0.0 V on Sept 14). If it reads about 54 V, the main fuse is good: take out the alarm fuse and go to step 1.16   | 7.2 step 2            |                     |
| 1.6     | Read the label again: B-07. Pull the main fuse carrier straight out.                                                                                | Carrier out. At menu 3-1, A-07 still carries about 20.6 A                                                                     | 7.2 step 4, 7.1       |                     |
| 1.7     | Ask Cheyenne: is her breaker still open?                                                                                                            | Open                                                                                                                          | 7.2 step 4            |                     |
| 1.8     | With TG-02 on ohms, measure from test point L to the return bar.                                                                                    | **Above 10 kΩ.** \_\_\_\_\_\_\_\_ kΩ. Lower: the cable or load is still faulted. **Leave the carrier out.** Section 10, row E | 7.2 step 4            |                     |
| 1.9     | Take the main fuse out of the carrier. Measure across it with TG-02 on ohms.                                                                        | Open circuit. Marked 30 A                                                                                                     | 7.2 step 5            |                     |
| 1.10    | Look at the fuse clips.                                                                                                                             | Clean, no discoloration. Discolored: leave the carrier out. Section 10, row E                                                 | 7.2 step 5            |                     |
| 1.11    | Fit the new main fuse, 848-4130, in the carrier.                                                                                                    | Marked **30 A**, same type as the old one. Never larger (8 AWG cable, correct for 30 A)                                       | 7.2 step 6, Table 7-1 |                     |
| 1.12    | Take out the blown alarm fuse.                                                                                                                      | **Holder left empty** for now                                                                                                 | 7.2 step 7            |                     |
| 1.13    | Ask Cheyenne if the B feed may go live as far as her open breaker.                                                                                  | She says yes                                                                                                                  | 7.1                   |                     |
| 1.14    | Push the carrier fully home.                                                                                                                        | Carrier flush and firm                                                                                                        | 7.2 step 8            |                     |
| 1.15    | With TG-02 on DC volts, measure from test point L to the return bar.                                                                                | Within 0.3 V of the bus: **53.7 to 54.3 V** with the bus at 54.0 V. \_\_\_\_\_\_\_\_ V                                        | 7.2 step 8            |                     |
| 1.16    | Now fit the new alarm fuse, 848-4100.                                                                                                               | 0.18 A, flag down. Fitted before the main fuse, it would blow                                                                 | 7.2 step 9            |                     |
| 1.17    | Watch the lamp, then look at menu 5-1.                                                                                                              | Lamp out. **D-03 clears by itself within 30 seconds**                                                                         | 7.2 step 10           |                     |
| 1.18    | Ask Cheyenne to take off her tag and close the B input breaker. Write the time.                                                                     | She confirms that the B input is up. Closed at \_\_\_\_\_\_\_\_                                                               | 7.2 step 11           |                     |
| 1.19    | Wait 5 minutes. At menu 3-2 read B-07.                                                                                                              | About **10 A** (10.2 A at the July audit). No more than 24 A. \_\_\_\_\_\_\_\_ A                                              | 7.2 step 11           |                     |
| 1.20    | At menu 3-1 read A-07.                                                                                                                              | Down from 20.6 A to about **10 A**. Both feeds carry current. \_\_\_\_\_\_\_\_ A                                              | 7.2 step 11           |                     |
| 1.21    | Tell Cheyenne both feeds carry load and she can go. Tell Ama D-03 is clear.                                                                         | Both confirm. **Job 1 done**                                                                                                  | QX                    |                     |

##### Job: 2 of 3. R-14, replace the fan in G3. Planned 00:50 to 01:35, latest start 02:30

To leave time for Job 3, start by 01:10. One person, with the second checking. Have ready: fan kit 848-2216, blank plate, TG-02, TG-08 set to 0.6 N·m, ESD strap and mat, insulated tweezers. There is no spare rectifier on site.

(picture: RM50 with the cover off showing J3, JP4, TP1 and TP2, and jumper JP4 in positions A and B)

[TABLE]

##### Job: 3 of 3. B-21, replace block 3 in String 2. Planned 01:35 to 02:55, latest start 01:55

**Two people throughout, with face shields and gloves.** Have ready: block FT2503-0418 within reach of the lift cart, kit 848-3305, grease, brass brush, TG-02, TG-05, TG-07 set to 8.0 N·m, lock and tag, caps and blanket. CB-S2 should be open by about 01:50 and closed again by about 02:35.

(picture: String 2 diagram showing block 3 to be replaced and the order for removing and fitting the links)

[TABLE]

##### Job: Closing down, 02:55 to 03:10, finished by 03:30

| **No.** | **Step**                                                                                                             | **Expected result**                                                                                                         | **Reference**    | **Time / initials** |
|---------|----------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|------------------|---------------------|
| C1      | At menu 5-1 read the active alarms.                                                                                  | Only M-01. If a job was not finished, its own alarm is still there: tell Ama now, because its relay will operate at step C6 | 4.3              |                     |
| C2      | At menu 1-1 read the plant figures.                                                                                  | Bus 53.7 to 54.3 V. Load about 168 A. AC supply NORMAL                                                                      | Table 4-1        |                     |
| C3      | At menus 3-1 and 3-2 look down both panels.                                                                          | Every fuse in use OK. A-07 and B-07 about 10 A each                                                                         | 7.2 step 11      |                     |
| C4      | At menu 4-3 check the automatic battery test. **Do not enable it tonight.**                                          | INHIBIT, if CB-S2 was opened. ENABLED, if it was not                                                                        | 8.3 step 18      |                     |
| C5      | Count tools, caps and locks. Close the bay.                                                                          | Nothing left in the bay. Blank plates on G7 and G8                                                                          | QX               |                     |
| C6      | At menu 5-3 turn maintenance mode OFF.                                                                               | M-01 clears. Menu 5-1 is empty                                                                                              | 4.3              |                     |
| C7      | Phone Ama: work finished, plant normal, test inhibited, B-21 may come back until Sunday (section 9). Return the PIN. | She confirms no DC1 alarm on her desk. Told at \_\_\_\_\_\_\_\_                                                             | 3.1, 8.3 step 17 |                     |
| C8      | Sign section 12.                                                                                                     | Signed by 03:30                                                                                                             | QX               |                     |

#### 9. Alarms the NOC will see

| **Alarm**                                               | **When**                                                                     | **Expected or call the lead?**                                               |
|---------------------------------------------------------|------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| **Expected. Log it, no call**                           |                                                                              |                                                                              |
| **D-03** Fuse open, B-07                                | Already up. Clears in Job 1, about 00:45                                     | Expected                                                                     |
| **R-14** Fan failure, G3                                | Already up. Clears in Job 2, about 01:25                                     | Expected. **Call if it comes back after it has cleared**                     |
| **B-21** Midpoint, String 2                             | Already up. Clears in Job 3, about 02:55                                     | Expected                                                                     |
| **M-01** Maintenance mode                               | About 00:20 to 03:10                                                         | Expected                                                                     |
| **R-02** No response, G3                                | Job 2, about 00:55 to 01:20, while G3 is out                                 | Expected for G3 only                                                         |
| **B-24** String breaker open, String 2                  | Job 3, about 01:50 to 02:35                                                  | Expected. **Call if it is still up at 03:00**                                |
| **B-21** Midpoint, String 2, again                      | Any time up to 72 hours after CB-S2 is closed (Sunday, Sept 20, about 02:35) | Expected while the new block settles. Log it and tell Ruben in working hours |
| **Call Ruben at once**                                  |                                                                              |                                                                              |
| **P-01, P-02, P-03, P-04**                              | Any time                                                                     | **Call.** AC failed, bus low, bus high, or load above capacity               |
| **Any R alarm on G1, G2, G4, G5 or G6**                 | Any time                                                                     | **Call.** The job stops                                                      |
| **D-05, D-07, D-08,** or **D-03** on any other position | Any time                                                                     | **Call**                                                                     |
| **B-33, B-30, B-27,** or **B-24** on String 1 or 3      | Any time                                                                     | **Call.** B-33 is a hot battery                                              |
| **Any C alarm,** or any not on this list                | Any time                                                                     | **Call**                                                                     |

Maintenance mode holds the major and minor relays only. Critical alarms still operate their relay, and every alarm still reaches the NOC over the network.

#### 10. Stop and back-out

*When to stop, and how to leave the plant safe at each stage.*

| **If this happens**                                                                                                              | **Do this**                                                                                                                                                                                                                                                    | **Plant is left as**                                                                                                                                |
|----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Any time**                                                                                                                     |                                                                                                                                                                                                                                                                |                                                                                                                                                     |
| **A.** A check in section 6 is “no”, or an alarm nobody can explain is up                                                        | Do not start that job. Unexplained alarm: start nothing. If Job 2 is not done, Job 3 does not start. Tell Ama.                                                                                                                                                 | As found                                                                                                                                            |
| **B.** Alarm P-01; bus below 52.0 V with AC on; or a new R alarm on G1, G2, G4, G5 or G6                                         | Stop. Start nothing new. Put back what can be put back: the B-07 carrier if step 1.8 passed, G3 if it is closed up and JP4 is at B, String 2 by row J or K. Tell Ama.                                                                                          | Every rectifier and string that can be in service is in service. With two strings, about 1.4 hours of battery                                       |
| **C.** Smoke, burning smell, hissing vent, B-33, or a block too hot to keep a hand on                                            | Do not open covers or undo links. Open that string’s breaker if you can do it safely. Leave the room and ventilate. Fire or smoke: call 911, then Ama.                                                                                                         | That string isolated until it is within 5 °C of the room. The whole string must then be replaced                                                    |
| **Job 1**                                                                                                                        |                                                                                                                                                                                                                                                                |                                                                                                                                                     |
| **D.** Cheyenne is not there by 01:10, or her breaker is not open                                                                | Leave B-07 alone. Go to Job 2. Ama tells OVRN that a new time is needed.                                                                                                                                                                                       | OVRN on A only. D-03 up                                                                                                                             |
| **E.** Step 1.8 reads 10 kΩ or less, or the clips are discolored                                                                 | Leave the carrier out and tag B-07 “do not refit”. Cheyenne keeps her breaker open. Go to Job 2.                                                                                                                                                               | OVRN on A only. D-03 up                                                                                                                             |
| **F.** The new fuse blows, or B-07 reads over 24 A, or only one feed carries current                                             | Cheyenne opens her B input breaker. If the fuse blew, pull the B-07 carrier and leave it out. **Do not fit a second fuse.** Do not touch A-07.                                                                                                                 | OVRN on A only                                                                                                                                      |

… (the rest is in the original file)
