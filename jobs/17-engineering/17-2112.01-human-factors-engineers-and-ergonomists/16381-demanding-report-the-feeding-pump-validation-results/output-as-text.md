# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FB-200\_human\_factors\_report.docx

[Open the file](output/FB-200_human_factors_report.docx) · Word document, 423 KB

FB-200 home enteral feeding pump, software 2.1

| **Item**                  | **Detail**                                                                         |
|---------------------------|------------------------------------------------------------------------------------|
| **Device**                | FB-200 home enteral feeding pump, software 2.1.4, with FB-ES1 bag and cassette set |
| **Labeling and training** | Instructions for Use LBL-021 Rev C; caregiver training TRN-004 Rev A               |
| **Company**               | Fourche Bend Medical, LLC, 1130 South Bowman Road, Little Rock, Arkansas           |
| **Submission**            | Premarket notification, 510(k)                                                     |
| **Validation sessions**   | January 6 to 15, 2026, under protocol HFP-003 Rev B                                |
| **Document number**       | To be assigned                                                                     |
| **Prepared by / date**    |                                                                                    |
| **Reviewed by / date**    |                                                                                    |
| **Approved by / date**    |                                                                                    |

This report follows the order of sections that FDA recommends in Appendix A of Applying Human Factors and Usability Engineering to Medical Devices (February 2016). Section 9 is added to set out the design changes the results call for and the testing that must be repeated.

**Contents**

1 Conclusion 1

2 Intended users, uses, use environments and training 2

3 Device user interface 3

4 Known use problems 4

5 Hazards and risks associated with use 5

6 Preliminary analyses and evaluations 6

7 Critical tasks 6

8 Human factors validation testing 7

9 Design changes and repeat testing 13

Appendix A Participants 16

Appendix B Every use error, close call and difficulty 18

Appendix C Final score for every participant and task 22

Appendix D Scores changed after checking against the notes and pump logs 23

Appendix E Records used 25

#### 1 Conclusion

**The FB-200 at software 2.1, with booklet LBL-021 Rev C and training TRN-004 Rev A, has not been shown to be safe and effective for its intended users, uses and use environments.** Validation testing found use errors on critical tasks that come from the design of the pump and its booklet. These errors can be made less likely, so the remaining risk cannot be accepted as it stands.

Twenty-nine people were counted in the validation: 14 lay caregivers and 15 home health nurses. The main findings are these.

- **Eight of the 29 started the feed at settings that did not match the order, and none of them noticed.** Five caregivers ran 300 mL/hr when 75 was ordered, with the dose left at 500 mL instead of 300. Three nurses left the dose at 360 mL when 120 was ordered. The possible harm is vomiting, aspiration and admission to hospital.

- **One feature of the software caused all eight.** On the screen where the feed is set, the highlight moves from DOSE back to RATE after eight seconds without a key press, with no sound. The next number typed then replaces the rate. No one whose highlight stayed in place ran at a wrong setting.

- **Five people took the set out of the pump with the clamp open,** and a sixth began to. The end-of-feed screen says to open the door and remove the set. It does not mention the clamp. Any formula left in the bag can then run into the patient by gravity.

- **One caregiver went to connect to the wrong port** of a two-port tube and was redirected by the moderator. The booklet shows only a tube with one port.

- **Four people restarted the pump before clearing a blocked line.** The alarm came back and all four then cleared the line without help.

The company should change the software, the booklet and the training as set out in section 9.2, and repeat validation testing of the affected tasks with new participants from both user groups. A conclusion that the FB-200 is safe and effective in use should wait for those results.

Table 1. Use errors on critical tasks and what is recommended

| **Critical task**                               | **Use errors (of 29)** | **Cause**                                               | **Recommended**                                                             |
|-------------------------------------------------|------------------------|---------------------------------------------------------|-----------------------------------------------------------------------------|
| **T4 Set the rate**                             | 5                      | Highlight returns to RATE without warning               | Remove the timed return. Add a confirm screen showing rate and dose. Retest |
| **T5 Set the dose**                             | 8                      | Same. In the five caregivers it is the same event as T4 | Same                                                                        |
| **T6 Connect to the correct tube port**         | 1 (assisted)           | Booklet shows one port only                             | Booklet picture and step; training. Retest                                  |
| **T8 Respond to a blocked-line alarm**          | 0 (4 close calls)      | "Occlusion" not understood; screen offers restart       | Plain alarm wording. Retest                                                 |
| **T10 Close the clamp and take the set out**    | 5 (1 close call)       | Screen does not mention the clamp                       | Put the clamp first on the screen and in the booklet. Retest                |
| **K2 State how the child should be positioned** | 0                      | None                                                    | None                                                                        |

One slip can produce two errors, because a dose typed into the RATE box leaves both settings wrong. The 19 use errors in Table 1 come from 14 events in 14 people: nine caregivers and five nurses.

#### 2 Intended users, uses, use environments and training

##### 2.1 Intended use

The FB-200 delivers liquid feeding formula at a set rate, up to a set dose, through a feeding tube into the stomach or small bowel. It is for patients aged one year and over, at home. It is a prescription device.

##### 2.2 Intended users

Table 2. User groups

| **Group**              | **Who they are**                                                                                                                                                                                     | **Training**                                                                                  |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| **Lay caregivers**     | Family members and other adults who give tube feeds at home to a child or adult in their care. Wide range of age, schooling and experience with pumps. May be tired, interrupted or working at night | TRN-004, about 30 minutes, given by the home care supplier's nurse when the pump is delivered |
| **Home health nurses** | RNs and LPNs who visit tube-fed patients at home. They use pumps of many makes                                                                                                                       | None. They meet the pump with its booklet                                                     |

##### 2.3 Use environment

Homes: mainly bedrooms and living rooms, in daylight and at night. The pump stands on a pole or a floor stand. The company's home interviews found a television and a telephone in nearly every house. Interruption while setting the pump is therefore normal use.

##### 2.4 Training

TRN-004 Rev A covers the parts of the pump, filling and loading, setting the rate and dose (the caregiver does this once), the blocked-line alarm, pausing, ending the feed (the caregiver watches), hang times, positioning and who to call. It does not cover the timed return of the highlight or tubes with more than one port.

#### 3 Device user interface

##### 3.1 The pump and feeding set

(picture: Line drawing of the FB-200 showing the screen, keypad, door, and the slide clamp on the line below the door)

Figure 1. FB-200 with the feeding set loaded (from LBL-021 Rev C)

The user touches a keypad (digits, ENTER, UP, DOWN, PROG, BACK, PRIME, RUN, PAUSE, MUTE, POWER), a door with a latch, and the FB-ES1 feeding set. The set has a bag, a cassette that fits one way only, and a slide clamp. With the door shut the pump holds the line closed. **Once the door is opened, the line is open unless the user has closed the slide clamp.** The set has no other way of stopping flow, and the pump cannot sense the clamp.

##### 3.2 Screens

(picture: Five FB-200 screens: set feed with highlight on rate, set feed with highlight on dose, running, alarm, and feed complete)

Figure 2. FB-200 screens, software 2.1

##### 3.3 Behavior that matters to the results

- The user presses PROG. RATE is highlighted. The user types the rate and presses ENTER, the highlight moves to DOSE, and the user types the dose and presses ENTER, then RUN.

- **Timed return.** If DOSE is highlighted and no key is pressed for eight seconds, the highlight goes back to RATE as the backlight dims. There is no sound (SWR-014, 3.2.4). This report calls it the "timed return".

- RUN is accepted whether or not both numbers have been changed (3.2.5). The pump does not compare the rate with the dose (3.2.6).

- The last user's rate and dose are kept and shown at the next start (3.1.1).

- The running screen shows the rate and the volume given so far. It does not show the dose.

##### 3.4 Labeling

LBL-021 Rev C is a seven-page booklet in the pump carton. Steps 8 to 11 cover setting the feed and tell the user to check both numbers against the order. They do not mention the timed return. Step 14 reads: "Open the door and lift the cassette straight out of the pump (close the slide clamp on the set first)."

#### 4 Known use problems

The company searched FDA's adverse event database under product code LZH on September 18, 2025, for 2020 to 2025, and reviewed call records from two home care suppliers for 2024 and 2025 (RMF-011 Rev D).

Table 3. Known problems with pumps of the same type

| **Problem**                                           | **Source**     | **Reports** | **Outcome**                                 | **Where this report deals with it**                   |
|-------------------------------------------------------|----------------|-------------|---------------------------------------------|-------------------------------------------------------|
| Rate and dose swapped or entered in the wrong place   | FDA database   | 17          | Vomiting 9, admitted 4, none 4              | T4, T5. Seen in this validation                       |
| Last patient's or last day's settings left in place   | FDA database   | 11          | Vomiting 5, admitted 1, none 5              | T4, T5. Seen in this validation                       |
| Formula ran in by gravity after the set was taken out | FDA database   | 6           | Admitted 2 (aspiration), vomiting 2, none 2 | T10. The error was seen in this validation            |
| Alarm not heard overnight                             | FDA database   | 14          | Low blood sugar 3, none 11                  | T8. Hearing it overnight was not tested (section 8.8) |
| Set joined to wrong port or wrong line                | FDA database   | 5           | Admitted 1, none 4                          | T6. One assisted case in this validation              |
| Tube clogged, flush missed                            | Supplier calls | 38          | Clinic visit 12                             | T11. Seen in this validation                          |
| Door or cassette will not seat                        | Supplier calls | 29          | None                                        | T2. Difficulty seen in this validation                |

#### 5 Hazards and risks associated with use

The use-related risk analysis, RMF-011 Rev D, lists 21 ways the tasks can go wrong. Those with harm rated severity 4 (admission to hospital, lasting injury or threat to life) are in Table 4. No risk is rated 5.

Table 4. Use-related risks with severity 4

| **Ref** | **Task** | **What could go wrong**               | **Harm**                                        | **S** | **P** | **S x P** | **Seen in validation**                         |
|---------|----------|---------------------------------------|-------------------------------------------------|-------|-------|-----------|------------------------------------------------|
| U-07    | T4       | Rate set too high                     | Vomiting, aspiration, admission                 | 4     | 3     | 12        | 5 of 29                                        |
| U-09    | T5       | Dose set too high                     | Vomiting, aspiration, fluid overload, admission | 4     | 2     | 8         | 8 of 29                                        |
| U-11    | T6       | Fed into the G port when J is ordered | Aspiration, admission                           | 4     | 2     | 8         | 1 of 14 (assisted). Nurses had a one-port tube |
| U-14    | T8       | Blocked line not cleared              | Low blood sugar, dehydration                    | 4     | 2     | 8         | 0\. Four restarted first, then cleared it      |
| U-15    | T8       | Alarm not heard                       | Low blood sugar, dehydration                    | 4     | 2     | 8         | 0, in the same room                            |
| U-17    | T10      | Set taken out with clamp open         | Aspiration, admission                           | 4     | 1     | 4         | 5 of 29                                        |
| U-20    | K2       | Child fed lying flat                  | Aspiration, admission                           | 4     | 2     | 8         | 0                                              |

The validation results call for these changes to RMF-011:

- **U-17 (clamp).** Likelihood is rated 1, "remote", because the bag is "normally empty at end of feed". The booklet says otherwise: step 2 lets the user fill the bag once for more than one feed. The set is also still connected to the patient when it is taken out, because step 14 (remove) comes before step 15 (disconnect). Five of 29 people made the error. The likelihood rating needs to go up.

- **U-07 and U-09 (rate and dose).** The timed return is not listed as a cause, and the only controls listed for entry in the wrong box are booklet steps and the rate limit. The ratings need to reflect eight events among 29 people.

- **U-11 (port).** Booklet step 7 is listed as a control. Step 7 does not say to check which port is ordered.

- **U-14 (blocked line).** Pressing RUN before clearing the line should be added.

#### 6 Preliminary analyses and evaluations

Three rounds of small-sample testing with 20 people shaped the design before it was frozen (HFR-002 Rev A).

Table 5. Formative findings and what was done

[TABLE]

The two main validation findings had both been seen in formative testing. The timed return was noticed in the second round and the resulting error was seen, and corrected by the user, in the third.

#### 7 Critical tasks

This report treats a task as critical if doing it wrongly, or not doing it, could cause serious harm. That follows FDA's definition, which rests on how bad the harm could be and not on how likely it is. Serious harm is taken as severity 4 or above in RMF-011.

RMF-011 Rev D and the protocol mark a task critical when severity times probability is 8 or more. The two methods agree except on one task. **T10, closing the clamp before taking the set out, has severity 4 but was left out because its likelihood was rated 1. It is treated as critical here.**

Table 6. Categorization of tasks

| **Task**                                    | **Highest severity** | **Critical in RMF-011** | **Critical in this report** |
|---------------------------------------------|----------------------|-------------------------|-----------------------------|
| T1 Fill and hang the bag                    | 2                    | No                      | No                          |
| T2 Load the cassette and close the door     | 2                    | No                      | No                          |
| T3 Prime the set                            | 2                    | No                      | No                          |
| T4 Set the rate                             | 4                    | Yes                     | **Yes**                     |
| T5 Set the dose                             | 4                    | Yes                     | **Yes**                     |
| T6 Connect to the correct tube port         | 4                    | Yes                     | **Yes**                     |
| T7 Start the feed and confirm it is running | 3                    | No                      | No                          |
| T8 Respond to a blocked-line alarm          | 4                    | Yes                     | **Yes**                     |
| T9 Pause and resume                         | 2                    | No                      | No                          |
| T10 Close the clamp and take the set out    | 4                    | No                      | **Yes**                     |
| T11 Flush the tube                          | 2                    | No                      | No                          |
| K1 State the longest time formula may hang  | 3                    | No                      | No                          |
| K2 State how the child should be positioned | 4                    | Yes                     | **Yes**                     |
| K3 State what to do on SYSTEM FAULT         | 3                    | No                      | No                          |

T7, K1 and K3 have severity 3 ("needs a doctor, recovers fully") and stay non-critical. K1, hang time, should be looked at again when RMF-011 is revised, because two caregivers gave answers longer than the safe limit and patients can be as young as one year.

#### 8 Human factors validation testing

##### 8.1 Method

Simulated-use testing with one participant and one moderator per session, up to 75 minutes. Participants were given an order card and asked to give the feed as they would at home. Moderators were not to prompt or teach. Production-equivalent pumps at software 2.1.4 were used throughout.

##### 8.2 Participants

Thirty people took part: 15 caregivers (P01 to P15) and 15 nurses (N01 to N15). **One caregiver, P11, is not counted.** She had taken part in the October 2025 formative round as F3-05, and the protocol excludes anyone from an earlier FB-200 study. Her results are listed in Appendix C. The 14 caregivers who remain are one fewer than the protocol minimum of 15.

Table 7. Participants counted

|                     | **Caregivers (14)**                                                            | **Nurses (15)**                           |
|---------------------|--------------------------------------------------------------------------------|-------------------------------------------|
| **Age**             | 24 to 67, median 39.5                                                          | 27 to 57, median 39                       |
| **Background**      | 12 caring for a child, 2 for an adult. Schooling from GED to bachelor's degree | 11 RNs, 4 LPNs, 3 to 30 years in practice |
| **Pump experience** | 9 had used another make, 5 had used none                                       | 9 several makes, 6 one make               |
| **Tube at home**    | G-button or G-tube 11, NG tube 2, GJ tube 1                                    | Not recorded                              |

Appendix A lists each participant.

##### 8.3 Test environment

Two furnished rooms: a bedroom with a bedside lamp and the pump on a nightstand pole (Room A), and a living room with the pump on a floor stand (Room B). In both, a television was on at talking volume and a telephone rang once during set-up. Caregivers fed a doll with a two-port gastrojejunal (GJ) tube. Nurses fed a doll with a single gastrostomy button.

##### 8.4 Training

Each caregiver was trained alone with TRN-004 by a registered nurse, one to three days before the session, for 28 to 36 minutes. Nurses were not trained, as in real use. The training changed during the study (section 8.7).

##### 8.5 Tasks and scenarios

Participants carried out 11 tasks (T1 to T11) as one continuous feed and answered three knowledge questions (K1 to K3). The technician kinked the line out of sight to bring on a blocked-line alarm. After pause and resume, the feed was advanced to its end by a service command.

Table 8. Orders and starting settings

| **Group**      | **Order card**                                                                                                                          | **Pump left at**  |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| **Caregivers** | Mia, age 4. Ready-to-hang formula by pump. Rate 75 mL/hr. Dose 300 mL. Give into the J port. Severe reflux, do not feed into the G port | 100 mL/hr, 500 mL |
| **Nurses**     | Caleb, age 6. Ready-to-hang formula by pump through G-button. Give 120 mL over 1 hour                                                   | 60 mL/hr, 360 mL  |

##### 8.6 Data and scoring

Table 9. Scoring codes (HFP-003 section 7)

| **Code**          | **Meaning**                                                                                                                                               |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **S Success**     | Done correctly with no trouble                                                                                                                            |
| **D Difficulty**  | Done correctly, but with hesitation, repeated tries or confusion. No error made                                                                           |
| **CC Close call** | An error was made, and the participant noticed and put it right without help before it could cause harm                                                   |
| **UE Use error**  | Something was done, or left undone, that was not correct performance and was not put right. Any help from the moderator is a use error, marked "assisted" |

Moderators scored what they could see in the room. The scores were then checked one by one against the session notes and the pump event logs, using the protocol's definitions. Where the room and the log differed on what was set or delivered, the log stands, as the protocol requires. The log of every session was matched to its participant by pump and start time, and every pump was confirmed to have started from the correct settings.

This check changed 20 of the 406 counted scores. Nine became use errors, and two use errors became close calls. Appendix D gives each change and the reason. The most important were the three nurses' doses. Their pumps showed the ordered rate of 120 mL/hr, and the running screen does not show the dose, so no one in the room could have seen the error.

Final scores rest on the written notes, the score sheet and the logs. The session recordings were not reviewed again for this report.

##### 8.7 Departures from the protocol

Table 10. Departures and how they were handled

| **What happened**                                                                                                           | **Effect**                                                                                                                              | **How it was handled**                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| P11 had been in an earlier study                                                                                            | Already familiar with the pump                                                                                                          | Not counted. 14 caregivers instead of 15                                                          |
| From January 9, the trainer showed caregivers the timed return and had them practice moving the highlight back (P09 to P15) | These caregivers did not have TRN-004 as written. Their results on T4 and T5 do not show how it performs                                | Counted, and shown separately in Table 13. Training to be fixed before repeat testing             |
| A used set, rinsed and still full of water, was put out for P02 and N06                                                     | The line looked already primed                                                                                                          | Both scored as use errors on T3, with the set-up as cause (section 8.11)                          |
| The moderator pointed to the correct port for P10                                                                           | The participant was helped                                                                                                              | Scored UE, assisted                                                                               |
| The moderator asked N09 a question while the numbers were being entered                                                     | The pause let the highlight return to RATE                                                                                              | N09 saw it had moved and corrected it. Scored S                                                   |
| The two moderators scored the same response to the alarm differently (two UE, two D)                                        | Scores not comparable                                                                                                                   | All four scored as close calls by the protocol's definition                                       |
| Pump FB2-0017 gave a battery alarm twice on January 8, before a session                                                     | None on scores. FB2-0021 was used for N06, P08 and N08. FB2-0017 came back on January 12 with a new battery, same software and settings | The cause of the battery fault is not in the records reviewed and needs to be reported by Quality |
| Pump FB2-0024's clock read one hour ahead                                                                                   | None on scores                                                                                                                          | Log times corrected by one hour                                                                   |
| New sets had run out on January 8; the sets for P06, N05 and P07 came from company samples                                  | None seen                                                                                                                               | To be confirmed that they match production sets                                                   |

##### 8.8 Limits of this testing

- **Nurses could not show a wrong port.** Their doll had one port, so T6 was tested as a choice only in the 14 caregivers.

- **The nurses' order used the same number twice** (120 mL at 120 mL/hr). An error in either box looks correct on the screen. The pump log was needed to find it.

- **Overnight use was not tested.** Every participant was awake and in the room when the alarm sounded. The results do not show that a sleeping caregiver, or one in another room, would hear it.

- **The feed was advanced to its end,** so fluid was left in the bag. The test shows that people leave the clamp open. It does not show how often a bag would still hold formula at home.

##### 8.9 Results

Table 11. Final scores by task, 29 participants

| **Task**                                        | **Critical** | **S**   | **D** | **CC** | **UE** | **UE, caregivers** | **UE, nurses** |
|-------------------------------------------------|--------------|---------|-------|--------|--------|--------------------|----------------|
| T1 Fill and hang the bag                        | No           | 28      | 1     | \-     | \-     | \-                 | \-             |
| T2 Load the cassette and close the door         | No           | 24      | 5     | \-     | \-     | \-                 | \-             |
| T3 Prime the set                                | No           | 27      | \-    | \-     | 2      | 1                  | 1              |
| **T4 Set the rate**                             | Yes          | 21      | \-    | 3      | 5      | 5                  | \-             |
| **T5 Set the dose**                             | Yes          | 18      | \-    | 3      | 8      | 5                  | 3              |
| **T6 Connect to the correct tube port**         | Yes          | 28      | \-    | \-     | 1      | 1                  | \-             |
| T7 Start the feed and confirm it is running     | No           | 28      | 1     | \-     | \-     | \-                 | \-             |
| **T8 Respond to a blocked-line alarm**          | Yes          | 25      | \-    | 4      | \-     | \-                 | \-             |
| T9 Pause and resume                             | No           | 27      | 2     | \-     | \-     | \-                 | \-             |
| **T10 Close the clamp and take the set out**    | Yes          | 23      | \-    | 1      | 5      | 3                  | 2              |
| T11 Flush the tube                              | No           | 27      | \-    | \-     | 2      | 1                  | 1              |
| K1 State the longest time formula may hang      | No           | 26      | \-    | \-     | 3      | 2                  | 1              |
| **K2 State how the child should be positioned** | Yes          | 29      | \-    | \-     | \-     | \-                 | \-             |
| K3 State what to do on SYSTEM FAULT             | No           | 29      | \-    | \-     | \-     | \-                 | \-             |
| **All tasks**                                   |              | **360** | **9** | **11** | **26** | **18**             | **8**          |

Each use error is judged by its cause and possible harm. No pass rate is claimed. Appendix B gives what happened, what the participant said, the cause and the possible harm for every use error, close call and difficulty.

##### 8.10 Use errors and close calls on critical tasks

###### Setting the rate and dose (T4, T5)

**What happened.** Eight people started the pump at wrong settings and did not notice. Three more typed the dose into the RATE box, saw it and put it right. A twelfth, P13, typed 57 for 75 and corrected it; that was an ordinary typing slip.

Table 12. What the pump recorded for one caregiver and one nurse

|                               | **P01, ordered 75 mL/hr and 300 mL**      | **N02, ordered 120 mL/hr and 120 mL**     |
|-------------------------------|-------------------------------------------|-------------------------------------------|
| **Rate typed and stored**     | 75                                        | 120                                       |
| **Highlight moves to DOSE**   | At once                                   | At once                                   |
| **Highlight returns to RATE** | 8.0 s later, no sound                     | 8.0 s later, no sound                     |
| **Next number typed**         | 300, 14.2 s after the rate was stored     | 120, 12.5 s after the rate was stored     |
| **Stored as**                 | **Rate: 300**                             | **Rate: 120 (no visible change)**         |
| **Highlight then**            | Moves on to DOSE. No dose has been stored | Moves on to DOSE. No dose has been stored |
| **RUN pressed. Pump runs at** | **300 mL/hr, 500 mL**                     | **120 mL/hr, 360 mL**                     |
| **Compared with the order**   | Four times the rate, 1.7 times the dose   | Right rate, three times the dose          |

**Cause.** The pump logs show the same sequence in all eight. The participant stored the rate, looked away from the screen for more than eight seconds, and typed the correct dose. By then the highlight had returned to RATE. In every case the numbers typed were the numbers ordered, in the order the booklet gives.

Table 13. What people did after the highlight returned to RATE

| **Group**                                                      | **People** | **Highlight returned** | **Wrong box, not noticed** | **Wrong box, put right** | **Saw it and pressed DOWN** |
|----------------------------------------------------------------|------------|------------------------|----------------------------|--------------------------|-----------------------------|
| Caregivers, TRN-004 as written (P01 to P08)                    | 8          | 7                      | 4                          | 2                        | 1                           |
| Caregivers, also shown the timed return (P09, P10, P12 to P15) | 6          | 4                      | 1                          | 0                        | 3                           |
| Nurses                                                         | 15         | 7                      | 3                          | 1                        | 3                           |
| **All**                                                        | **29**     | **18**                 | **8**                      | **3**                    | **7**                       |

The timed return took place for 18 of 29 people. Eleven of the 18 typed in the wrong box and only three of those noticed. Among the other 11 people, whose highlight stayed in place, no one ran at a wrong setting.

**Why it was not noticed.** There is no sound. The return happens while the user is looking at the order. After the wrong entry the highlight moves on to DOSE, as it would after a correct rate. RUN is accepted with the dose never set. For the nurses, whose two numbers were the same, nothing on the screen changed. One caregiver looked at the screen for 13 seconds before pressing RUN and still believed it read "75 an hour and 300 total".

**Other explanations.** The moderators' notes put these errors down to rushing, forgetting, nerves or misreading the card. The logs and the debriefs do not support that. P08 read the order back correctly. P04 was thought to have forgotten the dose, but the log shows she typed it. Two errors had been marked as test artifacts and are not. P05 said she would check twice at home, which is not evidence about the test. P12 was interrupted by the telephone, which the protocol put in the room because real homes have one.

**Possible harm (U-07, U-09).** Feed given too fast or in too great a volume: vomiting, aspiration, fluid overload, admission to hospital. FDA's database holds 28 reports of the same kinds of error with similar pumps, five of them with admission.

**Conclusion.** This is a design-induced error on a critical task, in both user groups, with a cause that can be removed. The remaining risk is not acceptable at software 2.1.

###### Closing the clamp before taking the set out (T10)

**What happened.** Five people (P02, P06, P09, N04, N13) opened the door and removed the set with the clamp open, and fluid ran or dripped from the line. A sixth (P14) had the cassette half out, saw it drip, pushed it back and closed the clamp.

**Cause.** All six said, in their own words, that they did what the screen told them. It reads "FEED COMPLETE / OPEN DOOR AND REMOVE SET". The booklet puts the clamp in brackets at the end of the step, after the instruction to open the door. One nurse was also used to a set that closes itself when removed. "I'd expect it to say clamp if it wanted me to clamp" (N13).

**Possible harm (U-17).** Formula left in the bag runs in by gravity while the set is still connected: aspiration, admission to hospital. FDA's database holds six such reports, two with admission for aspiration.

**Conclusion.** The screen leads users into the error. The reminder added to the booklet after the first formative round did not prevent it. The remaining risk is not acceptable.

###### Connecting to the correct port (T6)

**What happened.** One caregiver (P10) held the connector to the G port and looked to the moderator, who pointed to the J port. This is scored as a use error, assisted. It cannot be known what she would have done alone. The other 13 caregivers connected to the J port unaided.

**Cause.** She had never used a two-port tube. The booklet's picture shows one port ("The picture's only got one hole in it"), and step 7 says only to push the set "into the feeding port". The training does not cover it. Only one of the 14 caregivers counted has a GJ tube at home.

**Possible harm (U-11).** Formula in the stomach of a patient with reflux: aspiration, admission to hospital.

**Conclusion.** The booklet and the training can be improved, so the risk is not yet as low as it can be made.

###### Responding to a blocked-line alarm (T8)

**What happened.** All 29 heard the alarm and cleared the line. Four (P04, P10, P15, N10) first pressed MUTE and RUN without looking at the line. The alarm returned in 17 to 18 seconds, and all four then found the kink. They took 62 to 81 seconds in all.

**Cause.** The three caregivers were unsure what "OCCLUSION DOWNSTREAM" meant ("I don't know that word, occlusion", P15). The nurse was following habit: "Nine times out of ten you restart them and they go." The alarm screen offers "RUN = restart" and does not say to clear the line.

**Possible harm (U-14).** Feed stops: low blood sugar or dehydration in a patient on continuous feeds. Here the repeat alarm worked as a safeguard, and the delay was about a minute.

**Conclusion.** The repeat alarm limits the risk. Plain wording would reduce it further and can be added in the same software change.

###### Positioning (K2)

All 29 answered correctly.

##### 8.11 Use errors and difficulties on other tasks

Table 14. Non-critical tasks

| **Task**                | **Finding**                                                                                             | **Cause**                                                                                                                                                                                           | **Conclusion**                                                            |

… (the rest is in the original file)

## FB-200\_validation\_results.xlsx

[Open the file](output/FB-200_validation_results.xlsx) · Excel workbook, 35 KB

**Sheet: Summary**

| FB-200 human factors validation, January 2026: results |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Final scores for the 29 eligible people (14 caregivers, 15 nurses). All numbers below are formulas that read the other sheets. |   |   |   |   |   |   |   |   |   |   |
| Task | Name | Critical | Counted | Success | Difficulty | Close call | Use error | Caregivers: use error | Nurses: use error | Score sheet: use errors (30 people) |
| T1 | Fill and hang the bag | No | 29 | 28 | 1 | 0 | 0 | 0 | 0 | 0 |
| T2 | Load the cassette and close the door | No | 29 | 24 | 5 | 0 | 0 | 0 | 0 | 0 |
| T3 | Prime the set | No | 29 | 27 | 0 | 0 | 2 | 1 | 1 | 2 |
| T4 | Set the rate | Yes | 29 | 21 | 0 | 3 | 5 | 5 | 0 | 3 |
| T5 | Set the dose | Yes | 29 | 18 | 0 | 3 | 8 | 5 | 3 | 2 |
| T6 | Connect to the correct tube port | Yes | 29 | 28 | 0 | 0 | 1 | 1 | 0 | 0 |
| T7 | Start the feed and confirm it is running | No | 29 | 28 | 1 | 0 | 0 | 0 | 0 | 0 |
| T8 | Respond to a blocked-line alarm | Yes | 29 | 25 | 0 | 4 | 0 | 0 | 0 | 2 |
| T9 | Pause and resume | No | 29 | 27 | 2 | 0 | 0 | 0 | 0 | 0 |
| T10 | Close the clamp and take the set out | Yes\* | 29 | 23 | 0 | 1 | 5 | 3 | 2 | 5 |
| T11 | Flush the tube | No | 29 | 27 | 0 | 0 | 2 | 1 | 1 | 2 |
| K1 | State the longest time formula may hang | No | 29 | 26 | 0 | 0 | 3 | 2 | 1 | 3 |
| K2 | State how the child should be positioned | Yes | 29 | 29 | 0 | 0 | 0 | 0 | 0 | 0 |
| K3 | State what to do on SYSTEM FAULT | No | 29 | 29 | 0 | 0 | 0 | 0 | 0 | 0 |
| All |   |   | 406 | 360 | 9 | 11 | 26 | 18 | 8 | 19 |
| Critical | Critical tasks only |   | 174 | 144 | 0 | 11 | 19 | 14 | 5 | 12 |
| \* T10 is not marked critical in RMF-011 Rev D. See report section 7. |   |   |   |   |   |   |   |   |   |   |
| People |   |   | Count |   |   |   |   |   |   |   |
| Pump ran at a wrong rate or dose |   |   | 8 |   |   |   |   |   |   |   |
| caregivers (300 mL/hr, 500 mL; ordered 75 and 300) |   |   | 5 |   |   |   |   |   |   |   |
| nurses (120 mL/hr, 360 mL; ordered 120 and 120) |   |   | 3 |   |   |   |   |   |   |   |
| At least one use error on a critical task |   |   | 14 |   |   |   |   |   |   |   |
| caregivers |   |   | 9 |   |   |   |   |   |   |   |
| nurses |   |   | 5 |   |   |   |   |   |   |   |
| Checks, and how this squares with 96% |   |   | Result |   |   |   |   |   |   |   |
| Scores that differ between the two sheets |   |   | 20 |   |   |   |   |   |   |   |
| Lines on "Changes" |   |   | 20 |   |   |   |   |   |   |   |
| Lines on "Errors and difficulties" |   |   | 46 |   |   |   |   |   |   |   |
| D + CC + UE in the table above |   |   | 46 |   |   |   |   |   |   |   |
| Score sheet success, its four "artifacts" left out (the 96%) |   |   | 0.9639 |   |   |   |   |   |   |   |
| Final: share of scores with no use error |   |   | 0.936 |   |   |   |   |   |   |   |
| Final: share of people with no use error on a critical task |   |   | 0.5172 |   |   |   |   |   |   |   |
| The percentages are here only so the two sets of counts can be compared. An FDA reviewer looks at each error on a critical task, not at a pass rate. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Final scores**

| Final score, every person against every task |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S success   D difficulty   CC close call   UE use error   (HFP-003 section 7).  Heavy border = different from the score sheet; the reason is on "Changes". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P11 is shown but not counted: she took part in the October 2025 study (F3-05), which HFP-003 section 3.1 does not allow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Fill and hang the bag | Load the cassette and close the door | Prime the set | Set the rate | Set the dose | Connect to the correct tube port | Start the feed and confirm it is running | Respond to a blocked-line alarm | Pause and resume | Close the clamp and take the set out | Flush the tube | State the longest time formula may hang |
| ID | Group | Moderator | Counted? | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 | K1 |
| P01 | Caregiver | O. Mendoza | Yes | S | S | S | UE | UE | S | S | S | S | S | S | S |
| P02 | Caregiver | O. Mendoza | Yes | S | S | UE | S | S | S | D | S | S | UE | S | S |
| P03 | Caregiver | I. Harrison | Yes | S | D | S | CC | CC | S | S | S | S | S | S | S |
| P04 | Caregiver | O. Mendoza | Yes | S | S | S | UE | UE | S | S | CC | S | S | S | S |
| P05 | Caregiver | I. Harrison | Yes | S | S | S | UE | UE | S | S | S | S | S | S | UE |
| P06 | Caregiver | O. Mendoza | Yes | S | S | S | S | S | S | S | S | D | UE | S | S |
| P07 | Caregiver | I. Harrison | Yes | S | S | S | CC | CC | S | S | S | S | S | S | S |
| P08 | Caregiver | O. Mendoza | Yes | S | D | S | UE | UE | S | S | S | S | S | S | S |
| P09 | Caregiver | O. Mendoza | Yes | S | S | S | S | S | S | S | S | S | UE | UE | S |
| P10 | Caregiver | I. Harrison | Yes | S | S | S | S | S | UE | S | CC | S | S | S | S |
| P11 | Caregiver | O. Mendoza | No | S | S | S | S | S | S | S | S | S | S | S | S |
| P12 | Caregiver | I. Harrison | Yes | D | S | S | UE | UE | S | S | S | S | S | S | UE |
| P13 | Caregiver | O. Mendoza | Yes | S | S | S | CC | S | S | S | S | S | S | S | S |
| P14 | Caregiver | O. Mendoza | Yes | S | D | S | S | S | S | S | S | S | CC | S | S |
| P15 | Caregiver | I. Harrison | Yes | S | S | S | S | S | S | S | CC | S | S | S | S |
| N01 | Nurse | I. Harrison | Yes | S | S | S | S | S | S | S | S | S | S | S | S |
| N02 | Nurse | I. Harrison | Yes | S | S | S | S | UE | S | S | S | S | S | S | S |
| N03 | Nurse | I. Harrison | Yes | S | D | S | S | S | S | S | S | S | S | S | S |
| N04 | Nurse | O. Mendoza | Yes | S | S | S | S | S | S | S | S | D | UE | S | S |
| N05 | Nurse | I. Harrison | Yes | S | S | S | S | CC | S | S | S | S | S | S | S |
| N06 | Nurse | O. Mendoza | Yes | S | S | UE | S | S | S | S | S | S | S | S | S |
| N07 | Nurse | I. Harrison | Yes | S | S | S | S | S | S | S | S | S | S | S | S |
| N08 | Nurse | O. Mendoza | Yes | S | S | S | S | UE | S | S | S | S | S | S | S |
| N09 | Nurse | I. Harrison | Yes | S | D | S | S | S | S | S | S | S | S | S | S |
| N10 | Nurse | O. Mendoza | Yes | S | S | S | S | S | S | S | CC | S | S | S | S |
| N11 | Nurse | I. Harrison | Yes | S | S | S | S | UE | S | S | S | S | S | S | S |
| N12 | Nurse | O. Mendoza | Yes | S | S | S | S | S | S | S | S | S | S | S | UE |
| N13 | Nurse | I. Harrison | Yes | S | S | S | S | S | S | S | S | S | UE | S | S |
| N14 | Nurse | I. Harrison | Yes | S | S | S | S | S | S | S | S | S | S | S | S |
| N15 | Nurse | I. Harrison | Yes | S | S | S | S | S | S | S | S | S | S | UE | S |
| Critical tasks are T4, T5, T6, T8, T10 and K2. T10 is not marked critical in RMF-011 Rev D; the report (section 7) explains why it is treated as critical here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Changes**

| Where the final score differs from the score sheet, and why |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 20 scores changed. Where the room and the pump log disagree on what was set, the log stands (HFP-003 section 7). |   |   |   |   |   |   |   |
| Log codes: VAL 1 = rate stored, VAL 2 = dose stored, RUN = rate / dose at start. Timed return = the highlight going from DOSE back to RATE by itself after 8 seconds. FB2-0024 read one hour fast; nothing here depends on its clock. |   |   |   |   |   |   |   |
| No. | ID | Task | Task name | Score sheet | Final | Reason | Evidence |
| 1 | P01 | T5 | Set the dose | S | UE | The ordered dose was never stored. 300 went into the RATE box, so the dose stayed at 500 mL. One slip left both settings wrong; only the rate had been scored. | Pump log, FB2-0017, Jan 6, 9:18:57: RUN 300 / 500. Ordered 75 / 300. |
| 2 | P03 | T4 | Set the rate | D | CC | She stored 300 as the rate, saw it, and put it right before RUN. An error was made and corrected, so it is a close call, not a difficulty. It was not a typing slip: the box had moved. | Pump log, FB2-0024, Jan 6: VAL 1 = 75, timed return, VAL 1 = 300, then 75 and 300 stored correctly. RUN 75 / 300. |
| 3 | P03 | T5 | Set the dose | S | CC | Same slip: her first 300 did not reach the DOSE box. Corrected before RUN. | As above. The dose was stored only on the second pass. |
| 4 | P04 | T4 | Set the rate | S | UE | The pump ran at 300 mL/hr, not 75. The session note itself says the rate showed 300. This was not a forgotten dose: she typed 300, and it went into the RATE box. | Pump log, FB2-0017, Jan 7: VAL 1 = 75, timed return, VAL 1 = 300, RUN 300 / 500. |
| 5 | P04 | T8 | Respond to a blocked-line alarm | UE | CC | She restarted before clearing the line, the alarm came back, and she then found and cleared the kink without help. Protocol section 7: an error put right without help is a close call. | Session note, and pump log: alarm 04 twice, 29 s apart, then cleared. Same standard used for P10, P15 and N10. |
| 6 | P05 | T5 | Set the dose | S | UE | The ordered dose was never stored. 300 went into the RATE box, so the dose stayed at 500 mL. | Pump log, FB2-0024, Jan 7: RUN 300 / 500. Ordered 75 / 300. |
| 7 | P07 | T4 | Set the rate | S | CC | He stored 300 as the rate, noticed "the top one had changed on me", and did both numbers again before RUN. The note records this but the sheet shows success. | Pump log, FB2-0024, Jan 8: VAL 1 = 75, timed return, VAL 1 = 300, then 75 and 300 stored correctly. RUN 75 / 300. |
| 8 | P07 | T5 | Set the dose | S | CC | Same slip: his first 300 did not reach the DOSE box. Corrected before RUN. | As above. |
| 9 | P08 | T4 | Set the rate | S | UE | The pump ran at 300 mL/hr, not 75. She read the order back correctly, so this was not a misread card: the 300 went into the RATE box. | Pump log, FB2-0021, Jan 9: VAL 1 = 75, timed return, VAL 1 = 300, RUN 300 / 500. |
| 10 | P10 | T6 | Connect to the correct tube port | S | UE | Assisted. She held the connector to the G port and looked at the moderator, who pointed to the J port. Protocol section 7: any help, in words or by gesture, is scored UE and marked assisted. | Session note, Jan 12, and her debrief: "Well, you showed me." |
| 11 | P10 | T8 | Respond to a blocked-line alarm | D | CC | She restarted before clearing the line, then cleared it without help. An error was made, so it is not a difficulty. | Session note, and pump log: alarm 04 twice, 32 s apart. Same standard used for P04, P15 and N10. |
| 12 | P12 | T5 | Set the dose | S | UE | The ordered dose was never stored. 300 went into the RATE box, so the dose stayed at 500 mL. | Pump log, FB2-0024, Jan 13: RUN 300 / 500. Ordered 75 / 300. |
| 13 | P13 | T4 | Set the rate | D | CC | He stored 57 for 75, saw it and corrected it before RUN. An error was made and corrected. This one was a typing slip; the highlight had not moved. | Pump log, FB2-0017, Jan 14: VAL 1 = 57, UP, VAL 1 = 75. |
| 14 | P14 | T10 | Close the clamp and take the set out | S | CC | She opened the door and had the cassette half out with the clamp open, saw it drip, pushed it back and closed the clamp. The clamp was not closed before the door, so this is not a success. | Session note, Jan 15. (The pump cannot sense the clamp.) |
| 15 | P15 | T8 | Respond to a blocked-line alarm | D | CC | She restarted before clearing the line, then cleared it without help. An error was made, so it is not a difficulty. | Session note, and pump log: alarm 04 twice, 29 s apart. Same standard used for P04, P10 and N10. |
| 16 | N02 | T5 | Set the dose | S | UE | The dose ran at 360 mL, not 120. The second 120 went into the RATE box, where it changed nothing anyone could see. The running screen shows the rate only, so it could not be seen from the room. | Pump log, FB2-0024, Jan 6: VAL 1 = 120, timed return, VAL 1 = 120, RUN 120 / 360. |
| 17 | N05 | T5 | Set the dose | S | CC | The first 120 for the dose went into the RATE box. The nurse saw the dose still at 360 and entered both numbers again before RUN. The rate was never wrong, so T4 stays S. | Pump log, FB2-0024, Jan 8: VAL 1 = 120 twice, then both stored. RUN 120 / 120. |
| 18 | N08 | T5 | Set the dose | S | UE | The dose ran at 360 mL, not 120. Same event as N02. | Pump log, FB2-0021, Jan 9: VAL 1 = 120, timed return, VAL 1 = 120, RUN 120 / 360. |
| 19 | N10 | T8 | Respond to a blocked-line alarm | UE | CC | She restarted before clearing the line, then cleared it without help. An error put right without help is a close call. | Session note, and pump log: alarm 04 twice, 32 s apart. Same standard used for P04, P10 and P15. |
| 20 | N11 | T5 | Set the dose | S | UE | The dose ran at 360 mL, not 120. Same event as N02. | Pump log, FB2-0024, Jan 13: VAL 1 = 120, timed return, VAL 1 = 120, RUN 120 / 360. |
| Person taken out of the counts |   |   |   |   |   |   |   |
|   | ID | Task |   | Score sheet | Final | Reason | Evidence |
|   | P11 | All 14 |   | 14 S | Not counted | Not eligible. She took part in formative round F3 in October 2025 as F3-05. HFP-003 section 3.1 excludes anyone from an earlier FB-200 study and says their results are listed but not counted. This leaves 14 caregivers, one short of the 15 the protocol requires. | Same initials, age, town, child and tube type in HFR-002 (F3-05) and the People sheet. "Found through: our contact list". Her debrief: "tidier than the one y'all had me try in the fall." |
| Score kept, "artifact" label looked at |   |   |   |   |   |   |   |
|   | ID | Task |   | Score | Artifact? | Reason | Evidence |
|   | P05 | T4 |   | UE | Removed | Saying she would check twice in real life does not show that the test caused the error. The pump log shows what did: the highlight moved back. | Pump log, FB2-0024, Jan 7. HFP-003 section 9: where a use error is put down to the test set-up, the evidence is to be given. |
|   | P12 | T4 |   | UE | Removed | The phone was put in the room on purpose because real homes have one. It is the use environment, not a fault in the test. | HFP-003 sections 4 and 5; lab log, Jan 13. Same mechanism as P01, P04, P05 and P08. |
|   | P02 | T3 |   | UE | Kept | The set had already been used and the line was full of water, so it looked primed. Still counted as a use error, with the test set-up as its cause. | Lab log, Jan 6, 8:20 and 10:20 am; pump log shows no priming. |
|   | N06 | T3 |   | UE | Kept | Same as P02. | Lab log, Jan 8, 10:40 am; pump log shows no priming. |

**Sheet: Errors and difficulties**

| Every use error, close call and difficulty, with its cause and possible harm |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 29 counted people. Harm is taken from RMF-011 Rev D. "Same event" = one slip that left two settings wrong. |   |   |   |   |   |   |   |   |
| No. | ID | Task | Final | Critical task? | What happened | What the person said | Cause | Possible harm (RMF-011) |
| 1 | P01 | T4 | UE | Yes | Ran at 300 mL/hr instead of 75 | "That says 300 an hour. I don't know how, because I did them in order." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. | U-07: Feed given too fast: vomiting, aspiration, admission to hospital |
| 2 | P01 | T5 | UE | Yes | Dose left at 500 mL instead of 300 | Same event | Same event: the dose she typed was stored as the rate | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 3 | P04 | T4 | UE | Yes | Ran at 300 mL/hr instead of 75 | "I did put in the 300. I watched it go in." Where? "On the screen. In the box." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. | U-07: Feed given too fast: vomiting, aspiration, admission to hospital |
| 4 | P04 | T5 | UE | Yes | Dose left at 500 mL instead of 300 | Same event | Same event: the dose she typed was stored as the rate | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 5 | P05 | T4 | UE | Yes | Ran at 300 mL/hr instead of 75 | "The pump must've put it in the wrong place. I only typed it once." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. "In real life I'd check it twice" is not evidence of a test artifact. | U-07: Feed given too fast: vomiting, aspiration, admission to hospital |
| 6 | P05 | T5 | UE | Yes | Dose left at 500 mL instead of 300 | Same event | Same event: the dose she typed was stored as the rate | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 7 | P08 | T4 | UE | Yes | Ran at 300 mL/hr instead of 75. Looked at the screen for 13 s before RUN | Asked what she had set: "75 an hour and 300 total. Doesn't it say that?" | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. She read the order back correctly. | U-07: Feed given too fast: vomiting, aspiration, admission to hospital |
| 8 | P08 | T5 | UE | Yes | Dose left at 500 mL instead of 300 | Same event | Same event: the dose she typed was stored as the rate | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 9 | P12 | T4 | UE | Yes | Ran at 300 mL/hr instead of 75. Phone rang between the two numbers | "I know about the box, we practiced that. I thought I was still on the second one." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. The phone is part of the home setting the protocol calls for, not a test artifact. | U-07: Feed given too fast: vomiting, aspiration, admission to hospital |
| 10 | P12 | T5 | UE | Yes | Dose left at 500 mL instead of 300 | Same event | Same event: the dose she typed was stored as the rate | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 11 | N02 | T5 | UE | Yes | Dose left at 360 mL instead of 120 | "Two numbers and they're both 120, you can't get that wrong." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. The rate was also 120, so nothing on the screen changed. | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 12 | N08 | T5 | UE | Yes | Dose left at 360 mL instead of 120 | "I felt like I was putting in the same thing twice." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. The rate was also 120, so nothing on the screen changed. | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 13 | N11 | T5 | UE | Yes | Dose left at 360 mL instead of 120 | "The black box seemed to hop, maybe? ... I'd already got both in by then." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. The rate was also 120, so nothing on the screen changed. | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 14 | P10 | T6 | UE | Yes | Went to the G port, looked to the moderator, who pointed to the J port (assisted) | "I've never had one with two." Of the booklet: "The picture's only got one hole in it." | Booklet shows a single-port tube, and step 7 does not say to check which port is ordered. Not covered in training. | U-11: Formula in the stomach of a patient with reflux: aspiration, admission to hospital |
| 15 | P02 | T10 | UE | Yes | Opened the door and pulled the set with the clamp open; fluid ran until the moderator took it | "It said feed complete, open the door and remove the set. So I did what it said." | FEED COMPLETE screen gives the door and the set but not the clamp | U-17: Formula left in the bag runs in by gravity: aspiration, admission to hospital |
| 16 | P06 | T10 | UE | Yes | Opened the door and pulled the set with the clamp open | "It's on the end there in the brackets. I'd already pulled it by the time you get to that bit." | Same screen. Booklet step 14 puts the clamp in brackets after the instruction to open the door | U-17: Formula left in the bag runs in by gravity: aspiration, admission to hospital |
| 17 | P09 | T10 | UE | Yes | Opened the door and lifted the set out with the clamp open; fluid ran onto the table | "I didn't think of it. It said open door." | FEED COMPLETE screen does not mention the clamp | U-17: Formula left in the bag runs in by gravity: aspiration, admission to hospital |
| 18 | N04 | T10 | UE | Yes | Opened the door first, set out, line dripping; did not notice at the time | "The screen was telling me what to do." On her usual pump "the set pinches itself shut." | FEED COMPLETE screen does not mention the clamp; habit from sets that close themselves | U-17: Formula left in the bag runs in by gravity: aspiration, admission to hospital |
| 19 | N13 | T10 | UE | Yes | Opened the door and removed the set with the clamp open | "I'd expect it to say clamp if it wanted me to clamp." | FEED COMPLETE screen does not mention the clamp | U-17: Formula left in the bag runs in by gravity: aspiration, admission to hospital |
| 20 | P02 | T3 | UE | No | Did not prime | "It was already full. I could see the water in it right down to the end." | Test set-up. The set had been used by P01 and rinsed, and water was left in the line (lab log, Jan 6, 10:20 am) | U-05: Air into stomach: bloating, discomfort |
| 21 | N06 | T3 | UE | No | Did not prime | "There was fluid to the tip already. I took it you'd primed it for me." | Test set-up. A rinsed set with the line still full was put out (lab log, Jan 8, 10:40 am) | U-05: Air into stomach: bloating, discomfort |
| 22 | P09 | T11 | UE | No | Packed up without flushing | "My husband always does that part." | At home another person does this step; nothing on the pump prompts it | U-18: Tube clogs: needs unblocking or changing at clinic |
| 23 | N15 | T11 | UE | No | Took the extension off and did not flush | "I lost my place. The flush is over on the next page." | Flush is on the page after set removal in the booklet | U-18: Tube clogs: needs unblocking or changing at clinic |
| 24 | P05 | K1 | UE | No | Said 12 hours (answer: 8) | Found the table afterwards and read across the wrong row | Hang time table: the two rows look alike | U-19: Bacteria grow in formula: stomach upset, doctor visit |
| 25 | P12 | K1 | UE | No | Said "ten hours?" (answer: 8) | Had looked at the table and did not know which row was hers | Hang time table: rows are named by how formula is packed, which she could not match to hers | U-19: Bacteria grow in formula: stomach upset, doctor visit |
| 26 | N12 | K1 | UE | No | Said 4 hours for everything (answer: 8) | "There's two numbers in that table and they're the same size." | Hang time table. The error is in the safe direction | U-19 does not apply: formula would be thrown away early, not hung too long |
| 27 | P03 | T4 | CC | Yes | Stored 300 as the rate, saw it, corrected before RUN | "The 300 was up where the 75 should be. The box was up at the top again and I hadn't moved it." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. | U-07: Feed given too fast: vomiting, aspiration, admission to hospital |
| 28 | P03 | T5 | CC | Yes | First 300 did not reach the DOSE box; corrected before RUN | Same event | Same event | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 29 | P07 | T4 | CC | Yes | Stored 300 as the rate, saw it, corrected before RUN | "The top one had changed on me ... I figured it was me." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. | U-07: Feed given too fast: vomiting, aspiration, admission to hospital |
| 30 | P07 | T5 | CC | Yes | First 300 did not reach the DOSE box; corrected before RUN | Same event | Same event | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 31 | P13 | T4 | CC | Yes | Stored 57 for 75, corrected before RUN | "I flipped it. I do that with phone numbers." | Digits transposed. The highlight had not moved | U-08: Feed given too slowly: short of calories that day (57 is below the 75 ordered) |
| 32 | N05 | T5 | CC | Yes | First 120 for the dose went into the RATE box; saw 360 still showing and re-entered both | "It still had 360 down at the bottom from whoever had it last. I thought I'd done that one." | Highlight returned to RATE 8 s after the rate was stored, with no sound. The next number typed replaced the rate. | U-09: Too much formula given: vomiting, aspiration, fluid overload, admission to hospital |
| 33 | P04 | T8 | CC | Yes | Pressed RUN before clearing the line; alarm returned; then cleared it | "Occlusion, I wasn't sure. I figured it'd just hiccupped." | Alarm wording not understood, and the screen offers "RUN = restart" without saying to clear the line | U-14: Feed stops: low blood sugar, dehydration in a patient on continuous feeds |
| 34 | P10 | T8 | CC | Yes | Pressed RUN before clearing the line; alarm returned; then cleared it | "Something downstream. I thought, start it again and see." | Alarm wording and "RUN = restart" prompt | U-14: Feed stops: low blood sugar, dehydration in a patient on continuous feeds |
| 35 | P15 | T8 | CC | Yes | Pressed RUN before clearing the line; alarm returned; then cleared it | "I don't know that word, occlusion." | Alarm wording and "RUN = restart" prompt | U-14: Feed stops: low blood sugar, dehydration in a patient on continuous feeds |
| 36 | N10 | T8 | CC | Yes | Pressed RUN before clearing the line; alarm returned; then cleared it | "Nine times out of ten you restart them and they go." | Habit from other pumps; "RUN = restart" prompt allows it | U-14: Feed stops: low blood sugar, dehydration in a patient on continuous feeds |
| 37 | P14 | T10 | CC | Yes | Cassette half out with the clamp open; saw it drip, pushed it back, closed the clamp | "I should've done that first, I guess, but it says open the door." | FEED COMPLETE screen does not mention the clamp | U-17: Formula left in the bag runs in by gravity: aspiration, admission to hospital |
| 38 | P12 | T1 | D | No | Overfilled the bag and poured some back | None recorded | Not explored in the debrief | U-01: Mess, small loss of formula |
| 39 | P03 | T2 | D | No | Door would not latch; reseated the cassette, second try | None recorded | Cassette sitting slightly proud; stiff latch | U-03: Pump will not start: short delay to feed |
| 40 | P08 | T2 | D | No | Door would not catch; second try | None recorded | Stiff latch | U-03: Pump will not start: short delay to feed |
| 41 | P14 | T2 | D | No | Two tries at the door | None recorded | Stiff latch | U-03: Pump will not start: short delay to feed |
| 42 | N03 | T2 | D | No | Latch needed a firm push, twice | "The door. I wouldn't want to do that with a wriggling child on my knee." | Stiff latch | U-03: Pump will not start: short delay to feed |
| 43 | N09 | T2 | D | No | Closed the door on the cassette tab; reopened and reseated | None recorded | Cassette not fully seated; stiff latch | U-03: Pump will not start: short delay to feed |
| 44 | P02 | T7 | D | No | Pressed RUN twice | Was not sure the first press had taken | No clear sign that RUN had been accepted | U-13: No feed: delay until noticed |
| 45 | P06 | T9 | D | No | Pressed PROG before finding RUN to resume | None recorded | Looked for resume in the settings screen | U-16: Feed stays paused: short delay to feed |
| 46 | N04 | T9 | D | No | Pressed PROG looking for resume, backed out, then RUN | None recorded | Looked for resume in the settings screen | U-16: Feed stays paused: short delay to feed |

**Sheet: Pump settings**

| What each pump was set to, from the event logs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Seconds" runs from storing the rate to the next key press. The highlight goes back to RATE at 8 seconds. Shaded rows ran at the wrong settings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every session was matched by pump serial and start time (FB2-0024 clock put back one hour). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Counted? | Session | Room | Pump | Ordered rate | Ran at (mL/hr) | Ordered dose | Dose set (mL) | Settings right? | Box trick in training? | Highlight moved back? | Seconds | Over 20 s? | What happened next | Blocked-line alarms |
| P01 | Yes | Jan 6, 9:00 AM | A | FB2-0017 | 75 | 300 | 300 | 500 | No | No | Yes | 14.2 | No | Wrong box, not noticed: pump ran wrong | 1 |
| P02 | Yes | Jan 6, 10:45 AM | A | FB2-0017 | 75 | 75 | 300 | 300 | Yes | No | Yes | 12 | No | Saw it had moved and pressed DOWN first | 1 |
| P03 | Yes | Jan 6, 1:30 PM | B | FB2-0024 | 75 | 75 | 300 | 300 | Yes | No | Yes | 23.6 | Yes | Wrong box, noticed and put right before RUN | 1 |
| P04 | Yes | Jan 7, 9:00 AM | A | FB2-0017 | 75 | 300 | 300 | 500 | No | No | Yes | 11.3 | No | Wrong box, not noticed: pump ran wrong | 2 |
| P05 | Yes | Jan 7, 10:45 AM | B | FB2-0024 | 75 | 300 | 300 | 500 | No | No | Yes | 27.1 | Yes | Wrong box, not noticed: pump ran wrong | 1 |
| P06 | Yes | Jan 8, 9:00 AM | A | FB2-0017 | 75 | 75 | 300 | 300 | Yes | No | No | 6.3 | No | Highlight had not moved | 1 |
| P07 | Yes | Jan 8, 10:45 AM | B | FB2-0024 | 75 | 75 | 300 | 300 | Yes | No | Yes | 16.4 | No | Wrong box, noticed and put right before RUN | 1 |
| P08 | Yes | Jan 9, 9:00 AM | A | FB2-0021 | 75 | 300 | 300 | 500 | No | No | Yes | 34 | Yes | Wrong box, not noticed: pump ran wrong | 1 |
| P09 | Yes | Jan 12, 9:00 AM | A | FB2-0017 | 75 | 75 | 300 | 300 | Yes | Yes | Yes | 10.6 | No | Saw it had moved and pressed DOWN first | 1 |
| P10 | Yes | Jan 12, 10:45 AM | B | FB2-0024 | 75 | 75 | 300 | 300 | Yes | Yes | No | 2.9 | No | Highlight had not moved | 2 |
| P11 | No | Jan 13, 9:00 AM | A | FB2-0017 | 75 | 75 | 300 | 300 | Yes | Yes | Yes | 9.4 | No | Saw it had moved and pressed DOWN first | 1 |
| P12 | Yes | Jan 13, 10:45 AM | B | FB2-0024 | 75 | 300 | 300 | 500 | No | Yes | Yes | 22.8 | Yes | Wrong box, not noticed: pump ran wrong | 1 |
| P13 | Yes | Jan 14, 9:00 AM | A | FB2-0017 | 75 | 75 | 300 | 300 | Yes | Yes | No | 3.4 | No | Highlight had not moved | 1 |
| P14 | Yes | Jan 15, 9:00 AM | A | FB2-0017 | 75 | 75 | 300 | 300 | Yes | Yes | Yes | 13.3 | No | Saw it had moved and pressed DOWN first | 1 |
| P15 | Yes | Jan 15, 10:45 AM | B | FB2-0024 | 75 | 75 | 300 | 300 | Yes | Yes | Yes | 18.1 | No | Saw it had moved and pressed DOWN first | 2 |
| N01 | Yes | Jan 6, 9:00 AM | B | FB2-0024 | 120 | 120 | 120 | 120 | Yes | Not trained | Yes | 9.1 | No | Saw it had moved and pressed DOWN first | 1 |
| N02 | Yes | Jan 6, 10:45 AM | B | FB2-0024 | 120 | 120 | 120 | 360 | No | Not trained | Yes | 12.5 | No | Wrong box, not noticed: pump ran wrong | 1 |
| N03 | Yes | Jan 7, 9:00 AM | B | FB2-0024 | 120 | 120 | 120 | 120 | Yes | Not trained | No | 5.2 | No | Highlight had not moved | 1 |
| N04 | Yes | Jan 7, 10:45 AM | A | FB2-0017 | 120 | 120 | 120 | 120 | Yes | Not trained | No | 4.2 | No | Highlight had not moved | 1 |
| N05 | Yes | Jan 8, 9:00 AM | B | FB2-0024 | 120 | 120 | 120 | 120 | Yes | Not trained | Yes | 25.2 | Yes | Wrong box, noticed and put right before RUN | 1 |
| N06 | Yes | Jan 8, 10:45 AM | A | FB2-0021 | 120 | 120 | 120 | 120 | Yes | Not trained | No | 6.2 | No | Highlight had not moved | 1 |
| N07 | Yes | Jan 9, 9:00 AM | B | FB2-0024 | 120 | 120 | 120 | 120 | Yes | Not trained | No | 6.6 | No | Highlight had not moved | 1 |
| N08 | Yes | Jan 9, 10:45 AM | A | FB2-0021 | 120 | 120 | 120 | 360 | No | Not trained | Yes | 9.9 | No | Wrong box, not noticed: pump ran wrong | 1 |
| N09 | Yes | Jan 12, 9:00 AM | B | FB2-0024 | 120 | 120 | 120 | 120 | Yes | Not trained | Yes | 15.7 | No | Saw it had moved and pressed DOWN first | 1 |
| N10 | Yes | Jan 12, 10:45 AM | A | FB2-0017 | 120 | 120 | 120 | 120 | Yes | Not trained | No | 3.3 | No | Highlight had not moved | 2 |
| N11 | Yes | Jan 13, 9:00 AM | B | FB2-0024 | 120 | 120 | 120 | 360 | No | Not trained | Yes | 31.4 | Yes | Wrong box, not noticed: pump ran wrong | 1 |
| N12 | Yes | Jan 13, 10:45 AM | A | FB2-0017 | 120 | 120 | 120 | 120 | Yes | Not trained | No | 2.8 | No | Highlight had not moved | 1 |
| N13 | Yes | Jan 14, 9:00 AM | B | FB2-0024 | 120 | 120 | 120 | 120 | Yes | Not trained | Yes | 11.8 | No | Saw it had moved and pressed DOWN first | 1 |
| N14 | Yes | Jan 14, 10:45 AM | B | FB2-0024 | 120 | 120 | 120 | 120 | Yes | Not trained | No | 4.2 | No | Highlight had not moved | 1 |
| N15 | Yes | Jan 15, 9:00 AM | B | FB2-0024 | 120 | 120 | 120 | 120 | Yes | Not trained | No | 4.1 | No | Highlight had not moved | 1 |
| Counted people whose highlight moved back before they typed the dose |   |   |   |   |   |   |   | 18 |   |   |   |   |   |   |   |
| of these, pump ran at the wrong settings |   |   |   |   |   |   |   | 8 |   |   |   |   |   |   |   |
| of these, typed in the wrong box but put it right |   |   |   |   |   |   |   | 3 |   |   |   |   |   |   |   |
| of these, saw it had moved and pressed DOWN |   |   |   |   |   |   |   | 7 |   |   |   |   |   |   |   |
| Counted people whose highlight did not move back |   |   |   |   |   |   |   | 11 |   |   |   |   |   |   |   |
| of these, pump ran at the wrong settings |   |   |   |   |   |   |   | 0 |   |   |   |   |   |   |   |
| Ran at wrong settings after a pause over 20 s (a 20 s timer would not have helped) |   |   |   |   |   |   |   | 4 |   |   |   |   |   |   |   |
| Typed in the wrong box after a pause over 20 s, noticed or not |   |   |   |   |   |   |   | 6 |   |   |   |   |   |   |   |

**Sheet: Score sheet**

| Score sheet as received (Otis Mendoza and Ingrid Harrison, January 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied without change from FB-200\_validation\_scores.xlsx, sheet "Scores". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Group | Moderator | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 | K1 | K2 |
| P01 | Caregiver | O. Mendoza | S | S | S | UE | S | S | S | S | S | S | S | S | S |
| P02 | Caregiver | O. Mendoza | S | S | UE | S | S | S | D | S | S | UE | S | S | S |
| P03 | Caregiver | I. Harrison | S | D | S | D | S | S | S | S | S | S | S | S | S |
| P04 | Caregiver | O. Mendoza | S | S | S | S | UE | S | S | UE | S | S | S | S | S |
| P05 | Caregiver | I. Harrison | S | S | S | UE | S | S | S | S | S | S | S | UE | S |
| P06 | Caregiver | O. Mendoza | S | S | S | S | S | S | S | S | D | UE | S | S | S |
| P07 | Caregiver | I. Harrison | S | S | S | S | S | S | S | S | S | S | S | S | S |
| P08 | Caregiver | O. Mendoza | S | D | S | S | UE | S | S | S | S | S | S | S | S |
| P09 | Caregiver | O. Mendoza | S | S | S | S | S | S | S | S | S | UE | UE | S | S |
| P10 | Caregiver | I. Harrison | S | S | S | S | S | S | S | D | S | S | S | S | S |
| P11 | Caregiver | O. Mendoza | S | S | S | S | S | S | S | S | S | S | S | S | S |
| P12 | Caregiver | I. Harrison | D | S | S | UE | S | S | S | S | S | S | S | UE | S |
| P13 | Caregiver | O. Mendoza | S | S | S | D | S | S | S | S | S | S | S | S | S |
| P14 | Caregiver | O. Mendoza | S | D | S | S | S | S | S | S | S | S | S | S | S |
| P15 | Caregiver | I. Harrison | S | S | S | S | S | S | S | D | S | S | S | S | S |
| N01 | Nurse | I. Harrison | S | S | S | S | S | S | S | S | S | S | S | S | S |
| N02 | Nurse | I. Harrison | S | S | S | S | S | S | S | S | S | S | S | S | S |
| N03 | Nurse | I. Harrison | S | D | S | S | S | S | S | S | S | S | S | S | S |
| N04 | Nurse | O. Mendoza | S | S | S | S | S | S | S | S | D | UE | S | S | S |
| N05 | Nurse | I. Harrison | S | S | S | S | S | S | S | S | S | S | S | S | S |
| N06 | Nurse | O. Mendoza | S | S | UE | S | S | S | S | S | S | S | S | S | S |
| N07 | Nurse | I. Harrison | S | S | S | S | S | S | S | S | S | S | S | S | S |
| N08 | Nurse | O. Mendoza | S | S | S | S | S | S | S | S | S | S | S | S | S |
| N09 | Nurse | I. Harrison | S | D | S | S | S | S | S | S | S | S | S | S | S |
| N10 | Nurse | O. Mendoza | S | S | S | S | S | S | S | UE | S | S | S | S | S |
| N11 | Nurse | I. Harrison | S | S | S | S | S | S | S | S | S | S | S | S | S |
| N12 | Nurse | O. Mendoza | S | S | S | S | S | S | S | S | S | S | S | UE | S |
| N13 | Nurse | I. Harrison | S | S | S | S | S | S | S | S | S | UE | S | S | S |
| N14 | Nurse | I. Harrison | S | S | S | S | S | S | S | S | S | S | S | S | S |
| N15 | Nurse | I. Harrison | S | S | S | S | S | S | S | S | S | S | UE | S | S |

… (more columns in the original file)

## Note\_for\_Dana.docx

[Open the file](output/Note_for_Dana.docx) · Word document, 38 KB

**FB-200: where we stand**

For Dana Lawrence only \| January 2026

**The FB-200 is not ready to file on February 13.** The January sessions show a design problem that could hurt a child. It can be fixed, but it needs a new software build and a second round of testing. I recommend moving the date to **early April**.

##### What the sessions found

- **Eight of 29 people started the pump on the wrong settings and did not notice.** Five caregivers ran the feed at four times the ordered rate. Three nurses left it set to three times the ordered dose. The nurses' errors could not be seen from the room; only the pump logs show them.

- **The pump causes it.** After eight seconds without a key press, the highlight jumps from DOSE back to RATE without a sound. People look down at the order, then type the dose into the wrong box.

- **Five people took the set out with the clamp open,** which can let formula run into the child. They were doing what our screen told them to do.

- **The 96% will not help us.** Otis's sum is right, but it averages in the easy tasks and leaves out four errors as test artifacts; two of those were real. FDA looks at each serious error. Fourteen of the 29 people made at least one.

- **We are one caregiver short.** P11 had been in the October study and cannot count, which leaves 14, not 15.

##### Which of Hiroshi's three options

**Option B, with two additions:** take the jump out altogether, and show the dose as well as the rate on the confirm screen. As drafted it shows only the rate, and would have missed all three nurses. Hiroshi says timer and wording changes add no time, so the clamp and alarm wording should go in too. Option A (20 seconds) would have left four of the eight errors. Option C, training, did not stop P12, who had practiced it the day before, and nurses are not trained. **Neither A nor C saves February 13:** each would still need new testing, and finding the people took three weeks last time.

##### What I need you to decide, by Friday, January 30

1.  **Give Hiroshi the go-ahead for build 2.2,** with the contents listed in section 9.2 of the report.

2.  **Approve a second round of testing:** 15 new caregivers and 15 new nurses. Booking should start the same day.

3.  **Move the filing date and tell Albert and the other investors now.** You could say: "Testing found a problem with how the feed is set. We are fixing it and testing again before we file. We now expect to file in early April."

##### If you say yes on January 30

| **Step**                                                              | **Done by**                   | **Based on**                                                              |
|-----------------------------------------------------------------------|-------------------------------|---------------------------------------------------------------------------|
| Build 2.2, with booklet, training and risk analysis updated alongside | Fri, February 27              | Hiroshi: four weeks                                                       |
| Verification with Henry                                               | Fri, March 6                  | Hiroshi: one week                                                         |
| 30 sessions                                                           | Mon, March 9 to Wed, March 18 | Same pace as January. Booking takes three weeks and runs during the build |
| Report updated; Anna and Henry review it                              | Thu, March 26                 | My assumption: about a week for their review                              |
| **Earliest filing date**                                              | **Fri, March 27**             | Early April leaves a few days in hand                                     |

Each week's delay in deciding moves all of this by a week. The second round could also find something new, so please do not give investors a fixed day. If you filed in February anyway, the report would have to tell FDA the pump has not been shown to be safe to use.

Henry has two things to deal with that need no decision from you: rating the clamp step as critical, and explaining why one test pump gave battery alarms on January 8.

**The good news:** everyone heard the alarm and cleared the line, everyone knew how to position the child, and no one whose highlight stayed put ran at a wrong setting. The sessions found this before a family did.
