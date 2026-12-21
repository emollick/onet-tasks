# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BE-014\_Trellis\_300\_Procedure\_Rev1.docx

[Open the file](output/BE-014_Trellis_300_Procedure_Rev1.docx) · Word document, 395 KB

#### BE-014 Trellis 300 Ambulatory Infusion Pump: Cleaning, Inspection, Maintenance and Repair

|             | **Name and title**                                       | **Signature** | **Date** |
|-------------|----------------------------------------------------------|---------------|----------|
| Prepared by | Charlotte Wright, Biomedical Engineer                    |               |          |
| Approved by | Dwight Patel, Manager, Biomedical and Equipment Services |               |          |
| Approved by | Madison Grant, RN, Director of Quality                   |               |          |
| Approved by | Aisha Kennedy, PharmD, Director of Pharmacy              |               |          |

##### 1. Purpose

This procedure takes a Trellis 300 pump from pickup at the patient's home to the ready shelf. It makes sure every pump on that shelf is clean, accurate, in date and set the same way.

##### 2. Scope

It covers all 72 Halden Medical Systems Trellis 300 pumps that Bayhaven owns, running software 2.4:

- the 12 trial pumps, BH-3101 to BH-3112, with serial numbers between T3-25-3907 and T3-25-3946

- the 60 new pumps, serial numbers T3-26-0210 to T3-26-0269

It does not cover patient programs (Pharmacy enters and checks them), patient teaching, or repairs inside the sealed case (Halden only).

If a pump shows a software version other than 2.4, tag it red and tell the Biomedical Engineer. Some test limits depend on the version.

**Table 1.** What to read

| **If you are a**                   | **Read**                                                                        |
|------------------------------------|---------------------------------------------------------------------------------|
| **Delivery driver**                | Section 6, 8.1 and 8.2. Section 10.3 when you take a pump from the ready shelf. |
| **Equipment cleaning staff**       | Section 6, 8.1 and 8.3                                                          |
| **Biomedical technician (BMET)**   | All of it                                                                       |
| **Pharmacy staff who issue pumps** | Section 10.3                                                                    |

(picture: Flow diagram: home, soiled room, turnaround bench, ready shelf, with yellow, white and green tags; blue tag for patient events; red tag for failures.)

**Figure 1.** The route of a returned pump, and the tag it carries.

##### 3. Responsibilities

| **Role**                                       | **Does**                                                                                                                                                                        |
|------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Delivery driver**                            | Collects, bags and tags the pump. Keeps the pickup ticket with it.                                                                                                              |
| **Equipment cleaning staff**                   | Receive, clean and disinfect the pump. Pass it and its ticket to Biomed.                                                                                                        |
| **BMET**                                       | Tests, sets up, maintains and repairs pumps. Puts the green tag on. Runs the monthly due list.                                                                                  |
| **Biomedical Engineer**                        | Keeps this procedure current. Reviews bulletins, failures and any pump with 3 or more repairs in 12 months.                                                                     |
| **Manager, Biomedical and Equipment Services** | Approves every return to Halden and every retirement.                                                                                                                           |
| **Nursing**                                    | Makes sure the line is disconnected and the set thrown away before pickup. Puts an orange sticker on the ticket for contact precautions. Writes any pump problem on the ticket. |
| **Pharmacy**                                   | Enters and checks the patient program. Changes occlusion or air limit if the order calls for it. Biomed never enters a patient program.                                         |
| **Director of Quality, or her designee**       | Logs every patient event. Decides who examines the pump and when it is released. Only the Director of Quality removes a blue tag.                                               |

##### 4. Definitions

**Table 2.** Status tags

| **Tag**                 | **Meaning**                  | **Where the pump is kept**    | **Who removes it**                  |
|-------------------------|------------------------------|-------------------------------|-------------------------------------|
| **Yellow, SOILED**      | Used, not yet cleaned        | Soiled room                   | Cleaning staff, after cleaning      |
| **White, CLEANED**      | Cleaned, waiting for Biomed  | Biomed intake rack            | BMET                                |
| **Red, OUT OF SERVICE** | Failed, or past its due date | Biomed repair shelf           | BMET, after the required tests pass |
| **Blue, QUALITY HOLD**  | Patient event                | Locked cabinet, Biomed office | Director of Quality only            |
| **Green, READY**        | Passed, may be issued        | Ready shelf, on the charger   | Pharmacy or driver, at issue        |

A pump with no tag is treated as soiled.

**Table 3.** Terms

| **Term**                  | **Meaning**                                                                                                                   |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **Between-patient check** | The short set of tests done on every returned pump. Form BE-014-F1.                                                           |
| **Contact precautions**   | The patient has an infection spread by touch, such as C. diff. Shown by an orange sticker on the pickup ticket.               |
| **Contact time**          | How long a surface must stay wet for the disinfectant to work.                                                                |
| **Downstream, upstream**  | Downstream is the line from pump to patient. Upstream is the line from bag to pump.                                           |
| **E-code**                | An alarm number on the pump display, such as E-11.                                                                            |
| **EquipTrack**            | Our equipment record system.                                                                                                  |
| **Full test**             | All 11 performance tests, T1 to T11. Form BE-014-F2.                                                                          |
| **KVO**                   | Keep vein open. The slow rate the pump runs at when the dose is finished.                                                     |
| **Occlusion**             | A blockage in the line.                                                                                                       |
| **PCA**                   | Patient-controlled analgesia. The patient presses a button on the dose cord to get a dose.                                    |
| **PM**                    | Scheduled (preventive) maintenance.                                                                                           |
| **Pump hours**            | Total running hours, shown under MENU \> SERVICE \> INFO. They cannot be reset.                                               |
| **Test set**              | Halden administration set 300-9102, used only for testing.                                                                    |
| **TPN**                   | Total parenteral nutrition: liquid food given into a vein. It contains sugar and fat and leaves a sticky film on the sensors. |

##### 5. Equipment, supplies and parts

###### 5.1 Test equipment

Check the calibration sticker before each use. Do not use anything that is past its date. Write the BE-T number on the form.

| **No.**    | **Item**                                                | **Where**        | **Used for**                     |
|------------|---------------------------------------------------------|------------------|----------------------------------|
| **BE-T01** | Infusion device analyzer, Fluvex FA-2, reads mL and psi | Biomed room      | T4 and T6 in the full test       |
| **BE-T04** | Bench scale, reads to 0.01 g                            | Turnaround bench | T4A in the between-patient check |
| **BE-T05** | Check weight, 100 g                                     | Turnaround bench | Daily scale check                |
| **BE-T07** | Electrical safety analyzer                              | Biomed room      | T11                              |
| **BE-T08** | Digital multimeter                                      | Biomed room      | T11                              |
| **BE-T10** | Sound level meter                                       | Biomed room      | T3 in the full test              |
| **BE-T11** | Torque screwdriver, reads in-lb                         | Biomed room      | Battery door latch               |
| **BE-T12** | Stopwatch                                               | Turnaround bench | T6 quick check, T9               |
| **BE-T13** | Stopwatch                                               | Biomed room      | T7, T8, T9                       |
| **BE-T15** | Thermometer, °F                                         | Biomed room      | Test water                       |

Do not use BE-T02, the old analyzer in storage. It is retired and out of calibration.

###### 5.2 Test supplies

- Test set 300-9102. Write the date of first use on it and count the pumps. Replace it after 25 pumps or 7 days, whichever comes first. Never use it on a patient.

- Distilled water at 68 to 77 °F, in a bag. Covered cup.

- 1 mL syringe, stopcock, metal foil about 4 x 8 in, tape measure, Phillips \#0 bit.

###### 5.3 Cleaning supplies

**Table 4.** Which wipe to use

| **Product**                          | **Use on the Trellis 300**                                                                                                                        | **Keep wet**      |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| **CleraWipe Plus**                   | **Yes. The normal wipe** for every pump without an orange sticker.                                                                                | 2 minutes         |
| **HypoTex (bleach)**                 | **Yes, when the ticket has an orange sticker.** Wipe off with a water-dampened cloth afterward. Bleach left behind corrodes the battery contacts. | 3 minutes         |
| **PeroxaGuard**                      | **NEVER.** It contains 1.4% hydrogen peroxide, and Halden's limit is 0.5%. It hazes the display and makes the pump door hinge brittle.            | Do not use        |
| **70% alcohol swab, lint-free foam** | Yes, for the air sensor, the pressure sensor window and the battery contacts.                                                                     | One swab for each |

Also needed: clean cloths, water, mild detergent, gloves. Do not use phenolic cleaners, acetone or abrasive cleaners.

###### 5.4 Van supplies

Gloves, clear bags, clear biohazard bags, yellow tags, blue tags, gray SOILED tote, blue totes for clean deliveries only.

###### 5.5 Parts we may replace

| **Part number** | **Part**                                                                                                                 |
|-----------------|--------------------------------------------------------------------------------------------------------------------------|
| 300-2200        | Battery pack, lithium-ion, 7.2 V, 2,600 mAh                                                                              |
| 300-4400        | Battery door                                                                                                             |
| **300-4410-B**  | Battery door latch kit, **gray** (latch and 2 coated screws). Never fit the black kit, 300-4410-A. Discard any you find. |
| 300-2310        | AC adapter, 12 V DC                                                                                                      |
| 300-3105        | Dose cord, 6 ft                                                                                                          |
| 300-4520        | Pole clamp                                                                                                               |
| 300-4601        | Accessory port cover                                                                                                     |
| 300-4615        | Label set, outside labels only                                                                                           |

Use Halden parts only. Order from Halden Technical Support, 800-555-0168. Latch kits are free for pumps under warranty.

##### 6. Safety

- **Infection.** Every returned pump is soiled until it has been cleaned. Wear gloves for pickup and cleaning, and clean your hands after. After an orange-sticker pump, wash with soap and water, because alcohol hand rub does not kill C. diff spores.

- **Needles, lines and drug.** Drivers and cleaning staff do not touch needles or leftover drug, and do not disconnect lines. If any are still there, call Nursing.

- **Fluid inside the pump** can stop delivery without an alarm. Never soak a pump or hold it under running water. Never sterilize it with steam or gas. If you see fluid behind the display or in the accessory port, do not switch the pump on.

- **Electric shock.** Unplug the AC adapter before cleaning. Keep power off until the pump has dried for 10 minutes.

- **Battery.** Do not use a swollen, leaking or cracked pack. Recycle old packs as lithium-ion waste.

- **Sealed case.** Never open it or break the case seal label over the rear screw. That voids the warranty and loses the factory calibration.

- **The next patient.** CLEAR PATIENT changes our settings back to factory defaults, including a much larger air limit. Always put our settings back in afterward (section 8.5, Clear the last patient).

- **Service access code.** It is in the Biomed key cabinet. Do not write it on a form, a tag or a pump.

##### 7. Maintenance schedule

**Table 5.** What is done, and when

[TABLE]

**How due dates work**

- These intervals may not be extended. Work may be done early.

- A 12-month full test is due by the last day of the same month, one year after the last full test. Any complete full test that passes, for any reason, resets that month.

- The battery has its own date. It does not move with the full test, so it can fall due between two full tests. The trial pump batteries were installed on January 12, 2026, so change them by January 12, 2028. Their next full tests are due in May 2027 and then May 2028.

- Count the 36 months from the ship date until Halden has done a mechanism service. After that, count months and hours from that service. Write the pump hours at that service in EquipTrack, because the pump does not reset them.

- Hours can run out before 36 months. The busiest TPN pumps in the trial averaged about 13 hours a day. At that rate, 10,000 hours comes after about 2 years.

##### 8. Procedure

###### 8.1 Everyone: check for a patient event first

[TABLE]

A false alarm, a loose battery door or a dead dose button that caused no harm and could not have caused any is an ordinary problem. Leave the note on the ticket and go on to the next section.

**If it is, or may be, an event:**

1.  At the patient's home, call Nursing so the patient is made safe and gets another pump.

2.  Leave the pump as you found it. Do not clean it, clear it, change its settings, run it, plug it in, or switch it on or off.

3.  Put on gloves.

4.  Leave the set and drug container connected to the pump if they still are. If the line is still in the patient or there is an open needle, do not touch it. Call Nursing.

5.  If the set is already off the pump, ask the patient or nurse to put it and the drug container in the bag. If they were thrown away, write "set discarded" on the ticket.

6.  Put the pump, its set and its container in one clear **biohazard** bag.

7.  Fasten a **BLUE tag** and the pickup ticket to the outside of the bag.

8.  Driver: carry it in the gray SOILED tote. A blue tag never goes in a blue tote.

9.  Take it straight to the Biomed office and lock it in the cabinet. Do not leave it in the soiled room.

10. Tell the Director of Quality, Madison Grant, or her designee the same day. **After hours, call the on-call line: 814-555-0142.**

You are done. Quality logs the event and decides what happens next. Nobody tests or cleans the pump until Quality says so.

**When the Director of Quality has removed the blue tag:** tag the pump yellow and send it to the soiled room. It is cleaned (8.3), then gets the between-patient check (8.5) and a full test (8.7). Skip the full test only if it already passed one during the Quality review.

###### 8.2 Drivers: pickup at the patient's home

1.  Read the pickup ticket. Look for an orange sticker and any note from the nurse.

2.  Ask the patient or caregiver: "Did anything go wrong with the pump? Was it dropped, or did it get wet?"

3.  Write the answer on the ticket.

4.  Do the patient event check in 8.1.

5.  Check that the line is disconnected and the set has been thrown away. If not, do not touch it. Call Nursing.

6.  Put on gloves.

7.  Put the pump, AC adapter, dose cord (if there is one) and pole clamp in one clear bag.

8.  Write anything missing on the ticket.

9.  Fasten a **YELLOW tag** and the pickup ticket to the **outside** of the bag, with any orange sticker showing. A ticket inside the bag gets thrown away with it.

10. Put the bag in the gray SOILED tote. Never put it in a blue tote.

11. Take off your gloves and clean your hands. Use soap and water after an orange sticker.

12. At the dock, take the gray tote to the soiled room. If no one is there, leave the pump in the tote. Cleaning staff work Monday to Friday, 7:00 to 3:30.

###### 8.3 Cleaning staff: clean and disinfect

(picture: Front and side view of the pump with eight numbered parts.)

**Figure 2.** Parts of the pump. The numbers are used in the steps below.

###### Before you start

1.  Read the ticket before you open the bag. Do the patient event check in 8.1.

2.  Put on gloves.

3.  Take the pump and its parts out of the bag. Keep the ticket.

4.  If a set is still on the pump, stop and call Nursing.

5.  Look for fluid behind the display (1) and in the accessory port (3). If you see any, do not switch the pump on and do not clean it. Leave the yellow tag on and call a BMET (9.8).

6.  Choose the wipe. No orange sticker: **CleraWipe Plus**. Orange sticker: **HypoTex**. Never PeroxaGuard.

###### Clean

| **WARNING** Unplug the AC adapter first. Squeeze extra liquid out of every wipe and cloth. Do not let liquid run into the accessory port (3) or the speaker holes. Do not scrape. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

7.  Power the pump off.

8.  Unplug the AC adapter from the wall and from the pump.

9.  Take off the dose cord and the pole clamp.

10. Close the battery door (7) and the accessory port cover (3). If the battery door will not stay shut, keep liquid away from it and write "battery door" on the ticket.

11. Wipe off visible soil with a cloth dampened with water and mild detergent. On dried TPN or sugar, hold the damp cloth for about a minute first.

###### Disinfect

12. Wipe all outside surfaces of the pump.

13. Wipe the dose cord, the AC adapter and its cord, and the pole clamp.

14. Open the pump door (8).

15. Wipe the pumping fingers (5) and the inside of the door.

16. Clean the **air sensor (4)** with a new 70% alcohol swab. Turn the swab. Do not rub hard. Do this every time, even if it looks clean.

17. Clean the **pressure sensor window (6)** the same way, with a second new swab.

18. Keep the wiped surfaces wet for the full time: **CleraWipe Plus 2 minutes, HypoTex 3 minutes**. Wipe again if they dry early.

19. HypoTex only: wipe everything you wiped with a water-dampened cloth.

20. Let the pump air dry with the door open for at least 10 minutes. Do not connect power.

21. Look at the air sensor and the pressure sensor window. If you see any film, go back to step 16.

###### Hand over

22. Put on clean gloves.

23. Take off the yellow tag.

24. Attach a **WHITE tag** with the date, your initials and the name of the wipe you used.

25. Fasten the pickup ticket to the white tag. Do not throw the ticket away.

26. Pass the pump and all its parts through the window to the Biomed intake rack.

27. Take off your gloves and clean your hands. Use soap and water after an orange sticker.

###### 8.4 BMET: intake

1.  Read the ticket. Do the patient event check in 8.1.

2.  Start form BE-014-F1. Copy the nurse's note to it. Leave out the patient's name.

3.  Open the pump's record in EquipTrack. Find its repairs in the last 12 months, its due dates and its latch color.

4.  Follow every line of the table that applies, from the top down.

| **If**                                                                                                                    | **Then**                                                        |
|---------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| The ticket describes a problem with the pump                                                                              | Go to 9.1 first. Come back here after the repair and its tests. |
| The latch is black. At June 5, 2026 these were BH-3101, 3103, 3104, 3107 and 3111.                                        | Change it now (9.4). Do not wait for it to crack.               |
| It is an ordinary return, or the lines above are finished                                                                 | Do the between-patient check (8.5).                             |
| The pump was dropped, struck or wet                                                                                       | After the between-patient check, do a full test (8.7).          |
| A full test, battery change or mechanism service is due within 60 days, or before the end of therapy if the date is known | After the between-patient check, do that work now (8.8).        |

###### 8.5 BMET: between-patient check (form BE-014-F1)

Work at the turnaround bench and do the steps in order. Write each reading on the form. If a check fails, stop, tag the pump red and go to 9.1. After the repair and its tests, start a new F1 from T1.

###### Set up

1.  First pump of the day: put the 100 g weight (BE-T05) on the scale (BE-T04). It must read **99.95 to 100.05 g**. Write it on the scale log. If it does not pass, do not use the scale.

2.  Measure the test water with BE-T15. It must be **68 to 77 °F**.

3.  Check the test set. It must have tested fewer than 25 pumps and be no more than 7 days old. Add this pump to its count.

###### T1 Visual inspection

4.  Look for fluid behind the display and in the accessory port. If you see any, do not power on. Go to 9.8.

5.  Case, display window and keypad: no cracks, gaps, peeling or missing labels. Light haze is acceptable if you can read every character.

6.  Pump door: opens and closes freely and latches with a click. The hinge is not cracked.

7.  Battery door: the latch holds the door flat against the case.

8.  Battery contacts: clean, not bent, not green. If they have a film or are green, go to 9.3.

9.  Pumping fingers, air sensor and pressure sensor window: clean and dry. If you see any film, clean the sensor again with a new 70% alcohol swab.

10. Dose cord, AC adapter and cords: no cuts, bent pins or bare wire.

11. Case seal label over the rear screw: whole.

###### T2 Power-on self-test

12. Install a charged battery pack.

13. Press and hold ON for 2 seconds.

14. Every display segment must light. Then the software version must read **2.4**.

15. The red, yellow and green lights must each flash once, and two beeps must sound.

16. The display must read **SELF-TEST OK**, with no E-code.

17. Check the date and time. They must be Eastern and correct to the minute. If not, correct them.

###### Clear the last patient and enter our settings

18. Select MENU \> SERVICE and enter the access code.

19. Select INFO. Write the pump hours on the form.

| **WARNING** CLEAR PATIENT puts every setting back to the factory default. Clear first, then enter the settings, then test. If you clear again later, enter the settings again and repeat the T6 quick check. |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

20. Select MENU \> SERVICE \> CLEAR PATIENT. This erases the patient name, program and dose history. The event log stays in the pump.

21. Enter each setting in the table. Change every one, because none of the factory values match ours.

**Table 6.** Settings for every pump on the ready shelf

| **Setting**                  | **Set to**                         | **Factory default (wrong for us)** |
|------------------------------|------------------------------------|------------------------------------|
| **Downstream occlusion**     | **MEDIUM**                         | HIGH                               |
| **Air limit**                | **100 microliters (µL)**           | 250 µL                             |
| **Alarm volume**             | **HIGH**                           | MEDIUM                             |
| **Keypad lock level**        | **2**                              | 1                                  |
| **KVO rate**                 | **1.0 mL/h**                       | 0.5 mL/h                           |
| **Date and time**            | **Eastern, correct to the minute** | Check every time                   |
| **Patient name and program** | **Blank**                          |                                    |

22. Read all the settings back against the table.

###### T3 Keypad and alarm

23. Select SERVICE \> KEYPAD. Press each of the 9 keys. Each must beep once and show its name.

24. Check that the alarm volume is HIGH.

25. Select SERVICE \> ALARM. The alarm must sound without breaking up, and the red light must flash.

###### T4A Flow check on the scale, 125 mL/h

(picture: Water bag to pump to covered cup on scale BE-T04. Outlet level with pump mechanism. Pass 18.97 to 20.95 g.)

**Figure 3.** Flow check on the bench scale.

26. Hang the water bag and load the test set.

27. Prime the set until no air is left.

28. Put the outlet level with the pump mechanism, within 2 in above or below.

29. Run the pump at 125 mL/h for 2 minutes. Let this water run to waste.

30. Stop the pump.

31. Stand the covered cup on the scale and put the outlet in it. The line must not pull or press on the cup.

32. Set the scale to zero.

33. Enter rate **125 mL/h** and volume **20 mL**. Press RUN. This takes about 10 minutes.

34. When the display reads VOLUME COMPLETE, wait 10 seconds for the last drop.

35. Read the weight. Pass: **18.97 to 20.95 g**. There is nothing to calculate.

36. If it is outside the limits, fit a new test set and repeat once from step 27. Write both weights on the form. If it fails again, the pump has failed. The flow cannot be adjusted here.

###### T6 Quick check for a blocked line

37. Check that downstream occlusion is MEDIUM.

38. Run the pump at 125 mL/h.

39. Close the clamp at the end of the set and start the stopwatch (BE-T12).

40. Alarm **E-14** must sound within **60 seconds**.

41. Open the clamp to release the pressure before you remove the set.

###### T9 Dose cord and lockout

Do T9 if the pump came back from PCA use or is going out for PCA use. A dose cord in the bag means PCA. If you skip it, write NO PCA on the green tag.

42. Connect the dose cord. Use the one that will go out with the pump.

43. Select SERVICE \> PCA TEST. This sets no continuous rate, a 1.0 mL dose and a 5-minute lockout.

44. Press the dose button once and start the stopwatch. The pump must beep and deliver one dose.

45. Press it again within 1 minute. No dose may be delivered.

46. Open the dose counter. It must read **2 attempted, 1 given**.

47. Wait until 5 minutes have passed since the first press. Press again. One dose must be delivered.

###### T10 Battery

48. Select SERVICE \> BATTERY.

49. Read the charge. It must be **90 to 100%**. If it is lower, leave the white tag on, finish the other checks, charge the pump and read it again.

50. Look at the battery pack. If it is swollen, leaking or cracked, replace it (9.5).

51. Read the install date. Write the date the pack will be 24 months old on the form.

###### Finish

52. Read all the settings back against the settings table once more. The patient name and program must be blank.

53. Remove the test set.

54. Go to 10.1.

###### 8.6 BMET: new pumps before first use

1.  Check the carton and pump for damage. If you find any, tag the pump red and tell the Manager.

2.  Check the serial number against the packing list.

3.  Attach a BH asset tag and a white tag. Do not cover the case seal label.

4.  Make the EquipTrack record: model, serial number, software version, ship date and warranty end (24 months after the ship date).

5.  Check that the latch is gray. Record the color.

6.  Fit the battery pack and charge the pump.

7.  Do the full test in 8.7 on form BE-014-F2. Tick "New pump". New pumps arrive with factory settings, so enter ours.

8.  If any test fails, do not repair the pump. Tag it red and tell the Biomedical Engineer. For T4 only, first repeat with a new test set.

9.  When it passes, add the first PM due month (12 months after the full test), the battery due date and the mechanism service due month to the EquipTrack record.

10. Go to 10.1.

Keep some of the original cartons for pumps that have to go back to Halden.

###### 8.7 BMET: full test, T1 to T11 (form BE-014-F2)

Work in the Biomed room, on a clean pump. Do the tests in order and write each reading on the form. Stop at the first failure, tag the pump red and go to 9.1. After a repair, do only the tests listed in 9.7. Allow about 1.5 hours for a full test.

###### T1, T2 and settings

1.  Measure the test water with BE-T15. It must be **68 to 77 °F**.

2.  Check the test set: fewer than 25 pumps, and no more than 7 days old.

3.  Do T1, every step, as written in 8.5.

4.  Do T2, every step, as written in 8.5.

5.  Clear the last patient and enter our settings, as written in 8.5.

###### T3 Keypad and alarm

6.  Select SERVICE \> KEYPAD. Press each of the 9 keys. Each must beep once and show its name.

7.  Place the sound level meter (BE-T10) 1 m in front of the pump.

8.  Read the background noise. It must be at least 10 dBA below the alarm reading. A background of **52 dBA or less** is always low enough.

9.  Check that the alarm volume is HIGH.

10. Select SERVICE \> ALARM. The alarm must sound without breaking up, and the red light must flash.

11. Read the meter. Pass: **62 dBA or more**.

###### T4 Flow accuracy on the analyzer

(picture: Two setups. T4: water bag, pump, analyzer flow inlet. T6: water bag, pump, stopcock, analyzer in pressure mode, 60 inches of set at most.)

**Figure 4.** Analyzer setups for T4 and T6.

12. Load the test set and prime it until no air is left.

13. Put the outlet level with the pump mechanism, within 2 in above or below.

14. Run the pump at 125 mL/h for 2 minutes. Let this water run to waste.

15. Stop the pump.

16. Connect the outlet to the analyzer (BE-T01) inlet and start a new measurement.

17. **T4A:** enter rate **125 mL/h** and volume **20 mL**. Press RUN. This takes about 10 minutes.

18. When the display reads VOLUME COMPLETE, wait 10 seconds. Read the volume. Pass: **19.00 to 21.00 mL**.

19. Start a new measurement on the analyzer.

20. **T4B:** enter rate **10 mL/h** and volume **5 mL**. Press RUN. This takes 30 minutes.

21. When the display reads VOLUME COMPLETE, wait 10 seconds. Read the volume. Pass: **4.75 to 5.25 mL**.

22. If a point is outside its limits, fit a new test set, go back to step 12 and repeat that point once. If it fails again, the pump has failed.

###### T5 Air sensor

23. Check that the air limit is 100 µL.

24. Run the primed test set at 125 mL/h.

25. With the 1 mL syringe, inject **0.05 mL** of air at the port above the pump. It must pass with **no alarm**.

26. Inject **0.15 mL** of air. Alarm **E-11** must sound, and the pump must stop before the bubble leaves the pump door.

27. Prime out the air.

###### T6 Downstream occlusion on the analyzer

28. Connect the set as in Figure 4, with the stopcock between the pump and the analyzer. Use no more than 60 in of set. Leave no trapped air.

29. Set the analyzer to pressure mode and zero it.

30. Select SERVICE \> OCCLUSION and choose LOW.

31. Run at 125 mL/h with the stopcock open to the analyzer, until alarm E-14 sounds and the pump stops.

32. Write down the highest pressure and compare it with the table.

33. Open the stopcock to release the pressure.

34. Repeat from step 31 at MEDIUM, then at HIGH.

| **Setting** | **Pass, highest pressure at alarm (software 2.4)** |
|-------------|----------------------------------------------------|
| **LOW**     | **5 to 11 psi**                                    |
| **MEDIUM**  | **11 to 19 psi**                                   |
| **HIGH**    | **20 to 30 psi**                                   |

35. Set downstream occlusion back to **MEDIUM**.

###### T7 Upstream occlusion

36. Run at 125 mL/h with the set primed.

37. Close the clamp between the bag and the pump and start the stopwatch (BE-T13).

38. Alarm **E-15** must sound and the pump must stop within **60 seconds**.

39. Open the clamp.

###### T8 Free-flow protection

40. Stop the pump.

41. Hang the bag so the water level is 24 in above the outlet.

42. Open all clamps.

43. Open the pump door and take out the cassette.

44. Hold the outlet over a cup for 60 seconds and count the drops. Pass: **0 to 2 drops** (0.1 mL).

###### T9 Dose cord and lockout

45. Put the cassette back and prime the set.

46. Do T9, every step, as written in 8.5. Do it on every full test.

###### T10 Battery

47. Select SERVICE \> BATTERY.

48. Read the charge. It must be **90 to 100%** before the pump is released.

49. Look at the pack. Replace it if it is swollen, leaking or cracked.

50. Read the full-charge capacity. Pass: **2,080 mAh or more**.

51. Read the cycle count. Pass: **299 or fewer**.

52. Read the install date. It must be **less than 24 months ago**. Write the date it reaches 24 months on the form.

53. If any of these fails except the charge, replace the pack (9.5).

###### T11 AC adapter and leakage current

The adapter is double insulated (Class II) and has a two-prong plug, so there is no ground resistance test.

54. Dry the pump, the adapter and the bench.

55. Plug the adapter into the safety analyzer (BE-T07).

56. Measure the adapter output with the multimeter (BE-T08). Pass: **11.40 to 12.60 V DC**.

57. Connect the adapter to the pump and turn the pump on. The plug symbol must show.

58. Wrap metal foil, about 4 x 8 in, around the pump case. Clip the analyzer lead to it.

59. Measure the leakage current at normal polarity. Pass: **0 to 100 µA**.

60. Measure it at reverse polarity. Pass: **0 to 100 µA**.

61. Open the neutral. Measure at normal polarity. Pass: **0 to 500 µA**.

62. Keep the neutral open. Measure at reverse polarity. Pass: **0 to 500 µA**.

63. Close the neutral, and remove the foil and the lead.

###### Finish

64. Read all the settings back against the settings table in 8.5. Make sure occlusion is back at MEDIUM. The patient name and program must be blank.

65. Go to 10.1.

###### 8.8 BMET: scheduled maintenance

###### On the first business day of each month

1.  Run the EquipTrack list of pumps due in the next 60 days: full test, battery and mechanism service.

2.  Estimate the hours of every pump out with a patient: last reading + 24 x days since that reading. Add any pump at **8,560 hours or more** to the list. It could reach 10,000 hours within 60 days.

3.  Give Nursing the list of affected patients.

4.  Arrange with the drivers to exchange those pumps on a routine delivery before the due date.

5.  Check the ready shelf. Tag any pump past its due date red. Take the green tag off any pump that has been there more than 90 days, and do T2 and T10 before it goes back.

###### When the pump is at the bench

6.  If the pump came from a patient, finish its cleaning and between-patient check first.

7.  If the latch is black, change it (9.4).

8.  If the battery is due, replace it (9.5).

9.  If the mechanism service is due, go to 9.9.

10. If the 12-month full test is due, do it (8.7). Tick "Scheduled" on the form.

11. Update the due dates in EquipTrack.

##### 9. Troubleshooting and repair

###### 9.1 Troubleshooting

In the trial, 12 pumps needed 23 repairs. Ten were dried solution on a sensor. Five were cracked black latches. No gray latch failed.

[TABLE]

1.  Find the code or symptom in the table.

2.  Do the actions in order.

3.  If it has not been done yet, clear the last patient and enter our settings, as written in 8.5. Skip this if the pump must not be powered on.

4.  Do the tests in the last column, and write them on form BE-014-F2. Tick "Repair".

5.  If a test fails, or the table says return, tag the pump red and go to 9.9.

6.  If the problem is not in the table, or you cannot make it happen again, ask the Biomedical Engineer before you release the pump.

**Table 7.** Problems seen in the trial, most common first

[TABLE]

**Table 8.** Other problems listed by Halden

| **Code or symptom**                                   | **Likely cause**                              | **What to do**                                                 | **Then test**           |
|-------------------------------------------------------|-----------------------------------------------|----------------------------------------------------------------|-------------------------|
| **E-15** Upstream occlusion                           | Clamp closed, bag empty, or spike not through | Correct the setup. If T7 fails, return the pump.               | T7                      |
| **E-21** Door open                                    | Cassette not seated. Pump door hinge cracked. | Reseat the cassette. If the hinge is cracked, return the pump. | T1, T2 if only reseated |
| **E-30** Motor stall                                  | Mechanism fault                               | Return the pump.                                               | None here               |

… (the rest is in the original file)
