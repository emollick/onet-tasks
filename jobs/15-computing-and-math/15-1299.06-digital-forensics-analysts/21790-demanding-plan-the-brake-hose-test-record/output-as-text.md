# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HL-2026-0147\_Investigation\_plan.docx

[Open the file](output/HL-2026-0147_Investigation_plan.docx) · Word document, 46 KB

HL-2026-0147. From Jin Harper to Kavita Richards, copy Jennifer Vasquez. July 1, 2026, for signature Thursday July 2 at 12:30. Covers through Friday July 10.

Doug Harvey's sheet lists 203 hoses that failed the leak test and now show as passed. 58 of them were retested within the rules. **The other 145 were changed with no retest, on 11 evenings, all under Jacqueline Haddad's login. That does not show she did it.** 37 of the 145 were changed while she was on PTO, 24 of those in three seconds from the QTrace server. Help desk tickets show her team leads using her PIN. This plan secures the records first, then works out who or what made each change.

##### What you are approving

1.  **This plan and its scope**, July 2 to July 10.

2.  **Collection that needs your signature** (Protocol 4.2): imaging Jacqueline's laptop, CFS-L-20417, and live capture of three test stand panels, LT-HMI-02, -04 and -05.

3.  **A shipping hold on all 50 banked Halvorsen pallets** until you release them. 20 of them hold 35 of the suspect hoses. This stops the trucks due Tuesday and Thursday, and only your office can tell Halvorsen why.

4.  **No call, no leave and no phone collection for Jacqueline** before you decide on July 10 (section 5).

5.  **Huron Ridge, up to 30 of the 40 prepaid hours**, remote, for the QTrace database. You send the notice Thursday (section 6).

6.  **Doug steps out of the inquiry.** You tell him Thursday (section 7).

##### What can't wait

Jennifer can order all of this today under Protocol 4.1, without your signature, except the pallet hold, which is yours.

| **Last safe time** | **What is lost, and what stops it**                                                                                                                     | **Who acts**                |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| Thu 7/2, 12:00     | Panel and remote gateway records vanish at power-off on Saturday. Keith must hear **before noon Thursday** to book his escort and shut these down last. | Jennifer calls Keith Howell |
| Thu 7/2, 21:15     | June 8 video of the quality lab bench, the best record of who was at that PC. Export it.                                                                | Security desk               |
| Thu 7/2, 21:45     | QTrace log backups for June 18. Stop the 14-day deletion.                                                                                               | Ben McCoy                   |
| Fri 7/3, 01:00     | The daily QTrace backup from just before the June 3 changes. Stop the 30-day deletion.                                                                  | Ben McCoy                   |
| Mon 7/6, 08:00     | Banked pallets are checked for loading. The first truck loads Tuesday at 06:00. Hold them.                                                              | Jennifer calls Shipping     |
| Tue 7/7, 08:00     | The PC refresh wipes Jacqueline's laptop and the lab bench PC. Hold the whole batch of 44.                                                              | Keith, Ben McCoy            |
| Wed 7/8, 07:00     | Brightwell, the test stand vendor, takes away the stand LT-4 controller and its test curves. Copy it Monday; keep the old unit.                         | Jin, Keith                  |
| Fri 7/10, 17:00    | The QTrace snapshot from before the June 10 update deletes itself. Cancel that and copy it.                                                             | Ben McCoy                   |

**Separate, and yours to decide now:** 110 of the suspect hoses have already shipped to Halvorsen, on 67 pallets, May 7 to June 26. These are brake hoses. Please speak to product-safety counsel this week, including on whether the five-working-day federal defect reporting rule (49 CFR Part 573) applies. Do not wait for July 10.

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Kavita Richards Date and time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. What we know so far

This comes from the tip, Doug's sheet, the help desk export and the system register. Nothing here has been checked against original records yet.

All 145 changes were made more than 24 hours after the failed test. By then the retest window had closed and the work instruction made the part scrap. The work instruction expects fewer than five overrides a month.

| **Evening**    | **Time** | **Changed at** | **Parts** | **What can still show who did it**                             |
|----------------|----------|----------------|-----------|----------------------------------------------------------------|
| Tue May 5      | 21:38    | Lab bench PC   | 9         | Server logs, badge reads and shift punches only                |
| Thu May 14     | 21:51    | Panel 01       | 11        | Same. The panel was restarted June 26                          |
| Wed May 20     | 21:44    | Lab bench PC   | 10        | Same                                                           |
| Thu May 28     | 21:47    | Panel 04       | 8         | Same. The panel was restarted June 1                           |
| Wed Jun 3      | 21:55    | Panel 04       | 14        | Panel memory, until Saturday                                   |
| **Mon Jun 8**  | 21:52    | Lab bench PC   | 13        | **On PTO.** Video until Thursday; PC activity log until July 8 |
| **Wed Jun 10** | 23:05    | QTrace server  | 24        | **On PTO.** Snapshot, gateway log, server logons               |
| Tue Jun 16     | 21:49    | Panel 04       | 12        | Panel memory; video until July 10                              |
| Thu Jun 18     | 21:46    | Panel 05       | 15        | Panel memory, video, database log backups                      |
| Tue Jun 23     | 21:57    | Panel 02       | 16        | Panel memory, video, database log backups                      |
| Thu Jun 25     | 21:40    | Panel 03       | 13        | Video, database log backups. The panel was restarted June 26   |

**Times are plant time.** QTrace stores change times in UTC, so in Doug's sheet the May 5 changes read as 01:38 on May 6. They were made at 21:38, near the end of second shift. The video recorder runs an hour behind plant time in summer.

**Her login is not her.** The tip says everyone on second shift knows her number. On May 7 a second-shift lead reported that the override PIN on her login was locked (INC-48199). On June 5 Doug asked for cover while she was away, and the ticket was closed with the leads using "the existing supervisor PIN for the week" (INC-48870). QTrace does not tie the PIN to a badge or to a Windows logon.

**June 10 looks like software.** Brightwell updated QTrace that night, and the ticket says a script was run "to clear stuck supervisor items" (CHG-20931). The 24 changes were written at 23:05 while QTrace was shut down for users.

#### 2. Questions to answer, and how

| **Question**                                                      | **How we answer it**                                                                                                                                                                   | **By July 10**                                                                                                                                        |
|-------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Did these parts fail, and were they changed without a retest?** | Each stand keeps its own pressure curve for every test, and QTrace cannot write to it. I match every part to its curve and look for a later passing test.                              | A firm answer for 122 of 145. The other 23 curves (May 5, May 14, three from May 20) are already overwritten, so those rest on the emailed 6am files. |
| **Who or what made each change?**                                 | Panel memory shows who was badged on. Video shows who was standing there. Badge reads and punches show who was in the plant. Log backups show which database account wrote the change. | A fair chance for the seven evenings from June 3 (107 parts). For the four in May (38 parts), probably no more than who was on shift.                 |
| **Was any of it allowed?**                                        | Each override needs a paper form QA-F-112 with a maintenance work order for a fixture fault. I compare the binder with the work orders.                                                | A full answer, if the binder is complete                                                                                                              |
| **Who knew, or made it possible?**                                | Full help desk tickets, and follow-up questions to the reporter through ClearPath.                                                                                                     | Partly. Mail is held but not read in this plan.                                                                                                       |
| **How far does it go?**                                           | Our own list of every fail changed to pass since January, for all stands and part numbers.                                                                                             | Back to early January, where the 6am files start                                                                                                      |
| **Where are the parts?**                                          | Pallet and shipping records for every serial on our list.                                                                                                                              | A full answer                                                                                                                                         |

**In scope:** results on stands LT-1 to LT-6, the accounts and devices that can change them, and the people who used them.

**Out of scope:** who sent the tip (nobody should try to work that out), other plants, personal phones, and whether the hoses are safe. That last question belongs to you and product-safety counsel.

#### 3. Other explanations I will test

| **Explanation**                        | **Why it is possible**                                                                                                                    | **What would settle it**                                                         |
|----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| Jacqueline made the changes            | Her login, at the end of her shift, on nine evenings with no PTO shown                                                                    | Her badge session on the panel, or video of her there, with a matching door read |
| Someone else used her PIN              | The tickets and the tip both say it was shared                                                                                            | Another person's badge session or face at the panel; June 8 is the best test     |
| Software did it                        | 24 changes in three seconds on June 10                                                                                                    | The script itself, and the database before and after it ran                      |
| Someone wrote straight to the database | The "changed by" name is only text that QTrace fills in. Zach Valdez, the QTrace service account and Brightwell have full database rights | Log backups from June 18 on show the account that really wrote each change       |
| The overrides were proper              | Supervisors may override a fixture fault                                                                                                  | Form QA-F-112 and a work order for the same stand and day                        |
| The list is wrong                      | Doug built it. It relies on a plain file that he and Zach can both edit                                                                   | Stand curves, and emailed copies of the same files                               |

I will not put a name to an evening on the login alone. I need two records that do not depend on each other, and at least one must come from outside QTrace.

#### 4. The evidence, in the order we take it

Jennifer suggested starting with Jacqueline's laptop. I would leave it until Monday. QTrace shows none of the 145 changes coming from a laptop, and the laptop is safe once the PC refresh is held. The panels are lost on Saturday.

| **When**               | **What**                                                                                                                                        | **Why then**                                                                                 |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| **Wed and Thu**        | Ben stops the deletions, then copies the log backups, restore points, snapshot and sign-in logs. The desk exports the June 8 and June 10 video. | These are on timers. Copying them also protects them from anyone with rights to delete them. |
| **Thu 13:00 to 17:00** | Panel 04, then panel 02. Two hours each.                                                                                                        | Their logs live in memory. These two hold 42 of the 145 changes.                             |
| **Thu evening**        | Check the video and backup copies. Export the bench PC activity log and the 6am files.                                                          | The June 8 activity log goes on July 8, when I am in court.                                  |
| **Sat 06:00 to 10:00** | Remote gateway log, then panel 05. One hour to spare.                                                                                           | Last access before the power goes off.                                                       |
| **Mon**                | Laptop, bench PC and override binder. Then the curves from all six stands, LT-4 first. The desk exports the other four evenings of video.       | The LT-4 swap is Wednesday. Thursday's gauge study overwrites 1,200 curves on every stand.   |
| **Tue to Thu**         | Examination. Jennifer takes the old LT-4 unit from Brightwell on Wednesday.                                                                     | It needs Monday's copies and the bench PC image.                                             |

**Already gone:** all video before June 7, log backups before June 17, and the memory of panels 01 and 03.

**Left out on purpose:** video from all 64 cameras (64 hours and 19 TB), the whole file server, panel disk images (the disks do not keep session records) and label printer logs. None would change your decision on July 10.

**Handling** follows Protocol 4.5: evidence number, SHA-256 hash, custody form and a second copy for every item, with originals in the lab locker. I expect about 2.2 TB, or 4.4 TB with second copies, and the lab has room. Panel capture leaves small traces on the panel, which I will record.

#### 5. HR: Deepa's three asks

| **Ask**                         | **Answer** | **Why**                                                                                                                                                                                                            | **Instead**                                                                                                                             |
|---------------------------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| **Call Jacqueline Monday at 9** | **No**     | We could not test what she tells us, because the evidence will not be in. It would warn anyone else involved. 37 changes were made while she was away, so she may be a witness.                                    | Interview after July 10, led by HR with you or your delegate (Protocol 6). Hold Monday July 13, before her 14:00 shift.                 |
| **Paid leave the same morning** | **No**     | She is off until July 13 and the line is down, so leave protects nothing. The Workday change also shuts her account and sends someone for the laptop, outside evidence custody. It singles her out before we know. | Decide on July 10. Her account, badge and status stay as they are until then.                                                           |
| **Have the lab copy her phone** | **No**     | It is her own phone. Our policy covers company devices and gives us no right to copy hers. Nothing so far points to it.                                                                                            | Work mail and Teams are on our own systems and are on hold from today. If the phone ever matters, you decide, with her written consent. |

**What Deepa can do now:** pull second-shift punches and PTO, name the two team leads and the technicians, and find out from labor relations how union representation works for interviews. The leads and technicians are in the UAW unit. Nobody should question them informally before then.

**The bonus:** the Q2 quality bonus pays July 24, and 40% of it is first pass yield, which these changes raise. Supervisors on both shifts and Doug are all in it. Please decide by July 10 whether to hold that part back.

#### 6. Huron Ridge

**Yes, for the QTrace database, remotely.** They would read the log backups, compare the database before and after June 8 and June 10, examine the June 10 script, build our list of changed results, and challenge my findings on Friday morning. The people here who know that database best are Zach and Brightwell, and both were part of the June 10 update. Huron Ridge has cleared conflicts with Brightwell and Halvorsen. They also keep the work moving on Wednesday.

**Not for the panels.** With notice on Thursday they can be on site on Tuesday July 7. The panels are gone on Saturday.

I have planned 22.5 hours. I ask for up to 30, which leaves room for one on-site day if something fails and needs no change order. Only your office can send the notice. Please send it Thursday right after signing, and ask for a SQL Server examiner from Tuesday.

#### 7. Who knows, and what everyone else is told

**In the group:** Kavita, Jennifer, Jin, Deepa and Doug. Huron Ridge's named examiners join when you send notice. Everyone else gets a task and a true reason, and no more.

| **Person**        | **What they are told**                                                                                                                                                                                                               |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Doug Harvey**   | From you: "Counsel has this now. Please stop checking, keep everything you have, and send Jennifer your sheet and notes. When Zach's file arrives, forward it unopened. Don't discuss it with anyone."                               |
| **Zach Valdez**   | Nothing new. His pull goes ahead.                                                                                                                                                                                                    |
| **Ben McCoy**     | "Security needs QTrace backups and some Microsoft 365 logs kept and copied before the shutdown. Please do it directly and not through a ticket, and keep it between us." Jennifer tells him by phone and confirms on form SEC-F-031. |
| **Keith Howell**  | "Security needs records from three panels, the RG-2 gateway and the stands. Please leave them alone until Jin is done."                                                                                                              |
| **Security desk** | Camera numbers and recorder times                                                                                                                                                                                                    |
| **Shipping**      | "These pallets are on hold for a records check. Jennifer will release them."                                                                                                                                                         |
| **Brightwell**    | From Keith: "The old parts stay here this time."                                                                                                                                                                                     |

**Why Doug steps out.** The tip says he was told in May and waved it off. He owns QTrace. On May 4, the day before the first evening on his list, he asked for the daily override count to be dropped from the 6am email (CHG-20848). The June 5 ticket says the leads used the PIN at his request. He is in the bonus plan. There may be ordinary reasons for each of these, but he is now a witness.

**Why we do not rely on Zach's pull.** He handled the June 10 update behind 24 of the changes. He has full rights to the database and can delete its backups. Stopping him now would tell him something is up, so let it run. I will use it only to compare with our own copy, which comes from Ben. Please do not log any of this as a ServiceDesk data request, because that mails both Doug and Zach.

#### 8. Friday July 10

You will have a short findings brief by 13:00, and I have assumed we meet at 14:00. It will set out for each evening what the records show, how sure I am, and what is missing.

| **If the evidence shows**                                                   | **I would recommend**                                                                                                         |
|-----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **One person at the device on most evenings**, from two independent records | HR and counsel interview that person first, from July 13. Decide on leave then.                                               |
| **Several people using the PIN**                                            | Do not single out Jacqueline. Interview the leads with union representation arranged. Treat the shared PIN as a main finding. |
| **Doug or another manager knew, or asked for it**                           | Move the inquiry above plant level, approve a search of their mail, and consider outside counsel to run it.                   |
| **The script, or a database account, made changes**                         | Open a second line on IT and Brightwell led by Huron Ridge. Suspend Zach's and Brightwell's access to QTrace first.           |
| **Forms and work orders support the overrides**                             | Close as a control failure, with fixes to QTrace and the work instruction.                                                    |
| **The stand curves disagree with the list**                                 | Stop action against any individual. Find out how the list went wrong.                                                         |
| **Changes before May, or on other parts**                                   | Widen the product hold the same day. Extend the plan.                                                                         |
| **Not enough to say who**                                                   | Interview on what is proven: the changes, the shared PIN and any override with no form.                                       |

**Other decisions due that day:**

- Release, sort or keep holding the pallets. The third truck is due Monday July 13 at 06:00.

- QTrace overrides for the restart on Monday at 06:00. I recommend a new PIN for every supervisor, and a second signature from outside plant quality on every override.

- The bonus, the PC refresh, and how long the backups stay on hold.

**You will not have** an account of motive, anyone's side of the story, or a firm name for the May evenings.

**I will call you sooner if** a panel or backup fails to copy, if someone changes or deletes records, if the June 8 video clearly shows who was there, or if our list turns out much longer than Doug's. We also have a set checkpoint on Tuesday at 16:30.

#### 9. Assumptions and weak points

- **The pallet hold covers all 50, not just the 20.** The list of 20 rests on Doug's sheet, which has no parts tested after June 24. If the supply hit is too great, holding the 20 is the minimum. I hope to narrow the list Thursday July 9.

- **Thursday and Saturday have almost no slack.** If a panel capture overruns on Thursday, it takes Saturday's spare hour. If both overrun, we lose panel 05 (15 parts).

- **Zach may notice** that backup settings have changed. Ben's copies on Thursday are the protection. If they are not finished that day, I will ask you about suspending Zach's rights.

- **The laptop may be at her home.** If it is not on its dock on Monday, nobody asks her for it, and you and I talk.

- **Not confirmed:** Ben's hours on Wednesday, Jennifer's and Deepa's hours all week, and whether the aisle cameras can see the red bin. Microsoft 365 sign-in logs are taken to last 30 days, the standard for our license.

Every job, with owner, start time and length, is in the Excel schedule that goes with this plan.

## HL-2026-0147\_Schedule.xlsx

[Open the file](output/HL-2026-0147_Schedule.xlsx) · Excel workbook, 31 KB

**Sheet: Schedule**

| HL-2026-0147: schedule, Wed July 1 to Fri July 10, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant local time. Pink = the evidence (or the pallet) is gone after that time. Change a start or a length and the end time and Hours tab update. |   |   |   |   |   |   |   |   |   |   |   |
| Wednesday's jobs need only Jennifer's direction (Protocol 4.1). No jobs on Fri July 3 (holiday, building alarmed) or Sun July 5 (power off). Jin is in court all day Wed July 8. This file names people: do not forward it. Give each helper their own lines only. |   |   |   |   |   |   |   |   |   |   |   |
| No. | Day | Start | Hours | End | Who | Job | Where | With | Last safe time | Notes | Status |
| 1 | 2026-07-01 | 13:00 | 0.5 | 13:30 | Jennifer Vasquez | Call Keith.<br>(1) Book his escort Thu 13:00-17:00, Sat 06:00-10:00, Mon and Tue 07:00-15:00.<br>(2) Shut down LT-HMI-02, -04, -05 and gateway RG-2 (cabinet C4, panel LP-2C) last on Saturday; nobody restarts or works on them before then.<br>(3) On Monday power LT-4 first and run no cycles on any … | Phone | Keith Howell | Thu 7/2 12:00 | Keith needs to hear by noon Thursday, before the plan is signed. If he cannot give both escort windows, call Jin at once. | Not started |
| 2 | 2026-07-01 | 13:30 | 0.25 | 13:45 | Jennifer Vasquez | Call Ben with a preservation directive (SEC-F-031), covering the three Ben jobs below and his copies on Thursday. By phone, no ServiceDesk ticket: a Data Request ticket mails Doug and Zach. | Phone | Ben McCoy | Thu 7/2 12:00 | Ben's Wednesday hours are not in the availability sheet. If he is out, this is his first job at 08:00 Thursday. | Not started |
| 3 | 2026-07-01 | 13:45 | 0.25 | 14:00 | Jennifer Vasquez | Brief the security desk: cameras and recorder times from the Evenings and video tab, sets V1 and V2. | HQ | Security desk | Thu 7/2 12:00 | Give camera numbers and times only. | Not started |
| 4 | 2026-07-01 | 14:00 | 0.5 | 14:30 | Ben McCoy | Stop the deletion of QTrace log backups (14 days) and restore points (30 points). Remove the auto-delete on snapshot PRE-742. | HQ |   | Thu 7/2 21:45 | Log backups from the June 18 evening go at 21:45 Thu. The June 3 restore point goes at 01:00 Fri. | Not started |
| 5 | 2026-07-01 | 14:00 | 3.9 | 17:54 | Security desk | Export video set V1 (June 8), bench camera CAM-2-14 first, then set V2 (June 10). Save to a sealed evidence drive. Do not review it. | HQ security room |   | Thu 7/2 21:15 | 13.5 camera-hours plus set-up. If it has not run by Thu 17:30, Jin exports CAM-2-14 himself before anything else. | Not started |
| 6 | 2026-07-01 | 14:30 | 0.25 | 14:45 | Ben McCoy | Tell the IT depot not to collect or reimage anything in PC refresh batch 3 (all 44 PCs). | Phone | IT depot | Tue 7/7 08:00 | Hold all 44, so no name stands out. The batch includes Jacqueline's laptop and QL-WS-07. | Not started |
| 7 | 2026-07-01 | 14:45 | 0.5 | 15:15 | Ben McCoy | Put a Microsoft 365 hold on all Plant 2 quality and HQ IT mailboxes, OneDrive and Teams. | Remote |   | Thu 7/2 17:00 | Group hold, no names singled out. Hold only; nobody reads mail under this plan. | Not started |
| 8 | 2026-07-01 | 16:00 | 0.25 | 16:15 | Jennifer Vasquez | Tell Kavita what was directed today (Protocol 4.1, same-day notice). | Phone | Kavita Richards | Wed 7/1 end of day |   | Not started |
| 9 | 2026-07-02 | 08:00 | 1.5 | 09:30 | Ben McCoy | Copy all QTrace log backups to a sealed evidence drive, with a hash list. | HQ |   | Thu 7/2 21:45 | 90 GB. | Not started |
| 10 | 2026-07-02 | 09:00 | 0.5 | 09:30 | Jennifer Vasquez | Confirm yesterday's phone directives on form SEC-F-031. Check that video V1 plays. | HQ |   | Thu 7/2 17:00 | Form is due within one business day. | Not started |
| 11 | 2026-07-02 | 09:30 | 2 | 11:30 | Ben McCoy | Copy all 30 QTrace restore points and the May 3 and June 7 monthly fulls to the same drive, with a hash list. | HQ |   | Fri 7/3 01:00 | 640 GB for the daily points. The two monthlies add to that; a 4 TB drive has room. | Not started |
| 12 | 2026-07-02 | 12:30 | 0.5 | 13:00 | Kavita Richards | Read and sign the plan. | HQ | Jennifer Vasquez, Jin Harper | Thu 7/2 13:00 | Laptop imaging and live capture cannot start without the signature (Protocol 4.2). | Not started |
| 13 | 2026-07-02 | 13:00 | 0.25 | 13:15 | Kavita Richards | Send Huron Ridge written notice under HRF-R-2291. Ask for a SQL Server examiner from Tue 7/7, remote, up to 30 hours. | Email |   | Thu 7/2 17:00 | Must come from the Office of General Counsel. Remote work can start Mon 7/6. | Not started |
| 14 | 2026-07-02 | 13:00 | 2 | 15:00 | Ben McCoy | Export snapshot PRE-742 (both QTrace servers) to the evidence drive, with a hash list. | HQ |   | Fri 7/10 17:00 | 180 GB. Done now because Zach also has rights to delete it. | Not started |
| 15 | 2026-07-02 | 13:00 | 2 | 15:00 | Jin Harper | Live capture of LT-HMI-04: memory, overlay, logs. | Plant 2 floor | Escort | Sat 7/4 10:00 | Holds June 3 and June 16 (26 changes). At the panel the whole time. First because it covers two evenings. | Not started |
| 16 | 2026-07-02 | 13:00 | 0.5 | 13:30 | Jennifer Vasquez | Put all 50 banked 7714-A pallets on hold with Shipping, using the Pallet hold tab. Tell Keith the truck jobs WO-26-3364, -3388 and -3409 are waiting for release. | Phone | Shipping lead | Mon 7/6 08:00 | Monday 08:00 is the load check; truck 1 loads Tue 06:00. | Not started |
| 17 | 2026-07-02 | 13:15 | 0.5 | 13:45 | Kavita Richards | Speak to Doug: stop checking, keep everything, send Jennifer his sheet and notes, forward Zach's pull unopened, speak to nobody about it. | Phone | Doug Harvey | Mon 7/6 07:00 |   | Not started |
| 18 | 2026-07-02 | 13:45 | 0.25 | 14:00 | Kavita Richards | Tell Deepa no to all three asks (plan section 5). | Phone | Deepa Contreras | Mon 7/6 09:00 |   | Not started |
| 19 | 2026-07-02 | 14:00 | 0.5 | 14:30 | Kavita Richards | Call product-safety counsel about the 110 suspect parts already shipped. | Phone |   | Thu 7/2 17:00 | Legal question, separate from who changed the records. | Not started |
| 20 | 2026-07-02 | 14:00 | 0.5 | 14:30 | Deepa Contreras | Pull second-shift punches and PTO, 4/27 to 6/26. List the two team leads and the technicians. Match employee numbers to asset tags for Doug, Zach and the leads. | Workday |   | Tue 7/7 10:00 | Deepa runs it herself; HR systems is not told. | Not started |
| 21 | 2026-07-02 | 14:00 | 0.5 | 14:30 | Jennifer Vasquez | Run badge reads for Plant 2 and HQ, 4/27 to 6/30, all people. | HQ |   | Tue 7/7 10:00 | Reads are entry only. They show who came in, not who left. | Not started |
| 22 | 2026-07-02 | 14:45 | 0.25 | 15:00 | Jennifer Vasquez | Post follow-up questions to the reporter through ClearPath: who told Doug in May, which evenings, who else uses the number. Do not ask who they are. | Web | Kavita Richards | Mon 7/6 12:00 |   | Not started |
| 23 | 2026-07-02 | 15:00 | 2 | 17:00 | Jin Harper | Live capture of LT-HMI-02. | Plant 2 floor | Escort | Sat 7/4 10:00 | Holds June 23 (16 changes). | Not started |
| 24 | 2026-07-02 | 15:00 | 1.5 | 16:30 | Ben McCoy | Export Entra sign-ins and the Microsoft 365 audit log for the whole company, 6/2 to 7/2. | Remote |   | Wed 7/8 21:30 | Sign-ins are kept 30 days on this licence, so June 8 goes on July 8. | Not started |
| 25 | 2026-07-02 | 16:00 | 0.5 | 16:30 | Jennifer Vasquez | Take the Huron Ridge call-back. | Phone | Huron Ridge | Thu 7/2 17:00 | They call within 4 hours of notice. Jin is on the floor. | Not started |
| 26 | 2026-07-02 | 16:30 | 0.5 | 17:00 | Jennifer Vasquez | Take custody of the evidence drives from Ben and the security desk. Custody forms, locker. | HQ | Ben McCoy | Thu 7/2 17:00 | Ben is at work until 17:00. | Not started |
| 27 | 2026-07-02 | 17:00 | 0.5 | 17:30 | Jin Harper | Return to HQ, log and lock up the panel captures. | Travel |   |   |   | Not started |
| 28 | 2026-07-02 | 17:30 | 0.5 | 18:00 | Jin Harper | Hash the June 8 and June 10 video and check that it plays. | HQ lab |   | Thu 7/2 21:15 | If a file is bad, the recorder still has it until 21:15. | Not started |
| 29 | 2026-07-02 | 18:00 | 0.5 | 18:30 | Jin Harper | Start the hash check and second copy of Ben's backup drive. | HQ lab |   | Mon 7/6 12:00 | Runs alone over the holiday. | Not started |
| 30 | 2026-07-02 | 18:30 | 1.5 | 20:00 | Jin Harper | Export EDR telemetry for QL-WS-07. | HQ lab |   | Wed 7/8 21:30 | 30 days. June 8 is gone after Wed 7/8, when Jin is in court. | Not started |
| 31 | 2026-07-02 | 20:00 | 1 | 21:00 | Jin Harper | Copy the 6am csv files from the share and the emailed copies from a recipient outside plant quality and IT. | HQ lab |   | Tue 7/7 17:00 | Doug and Zach can write to the share. This job can slide to Tuesday if Thursday runs over. | Not started |
| 32 | 2026-07-04 | 06:00 | 1 | 07:00 | Jin Harper | Export the RG-2 gateway log and configuration. | Plant 2 floor, cabinet C4 | Escort | Sat 7/4 10:00 | Held in memory. Pre-outage electrical checks also start at 06:00, so LP-2C must stay on. | Not started |
| 33 | 2026-07-04 | 07:00 | 2 | 09:00 | Jin Harper | Live capture of LT-HMI-05. | Plant 2 floor | Escort | Sat 7/4 10:00 | Holds June 18 (15 changes). | Not started |
| 34 | 2026-07-04 | 09:00 | 1 | 10:00 | Jin Harper | Margin for a retry. Then evidence to the HQ locker and a text to Kavita and Jennifer on what was captured. | Plant 2 floor / HQ | Escort | Sat 7/4 10:00 | Nothing can be recovered from these panels after this. | Not started |
| 35 | 2026-07-06 | 07:00 | 1 | 08:00 | Jin Harper | Collect Jacqueline's laptop (CFS-L-20417), bench PC QL-WS-07 (CFS-D-11862) and the override binder. Custody forms. | Plant 2 offices and quality lab | Escort | Tue 7/7 08:00 | If the laptop is not on its dock, do not ask her for it. Tell Kavita. | Not started |
| 36 | 2026-07-06 | 07:45 | 0.25 | 08:00 | Jennifer Vasquez | Confirm with Shipping that the hold is in place before the load check. | Phone | Shipping lead | Mon 7/6 08:00 |   | Not started |
| 37 | 2026-07-06 | 08:00 | 1 | 09:00 | Jin Harper | Copy the LT-4 curve store over the service port, read only. Hash. | Plant 2 floor | Escort | Wed 7/8 07:00 | First, because the controller is swapped on Wed. 35 of our curves. | Not started |
| 38 | 2026-07-06 | 08:00 | 5 | 13:00 | Security desk | Export video sets V3 to V6 (June 16, 18, 23, 25). Do not review it. | HQ security room |   | Fri 7/10 21:15 | 18 camera-hours plus set-up. June 16 is the first to go. | Not started |
| 39 | 2026-07-06 | 08:00 | 0.5 | 08:30 | Ben McCoy | Export all QTrace and leak test tickets, April 20 to June 30, with attachments and requester names. | HQ |   | Wed 7/8 17:00 | Includes INC-48199, INC-48870, CHG-20848 and CHG-20931. | Not started |
| 40 | 2026-07-06 | 08:30 | 1 | 09:30 | Ben McCoy | Export pallet and shipment history for 7714-A, and maintenance work orders on LT-1 to LT-6, 4/27 to 6/30. | HQ |   | Wed 7/8 17:00 | The work orders test whether any override had a fixture fault behind it. | Not started |
| 41 | 2026-07-06 | 09:00 | 1 | 10:00 | Jin Harper | Copy the LT-5 curve store over the service port, read only. Hash. | Plant 2 floor | Escort | Thu 7/9 06:00 | 34 of our curves. Thursday's gauge study overwrites 3 of them. | Not started |
| 42 | 2026-07-06 | 10:00 | 1 | 11:00 | Jin Harper | Copy the LT-2 curve store over the service port, read only. Hash. | Plant 2 floor | Escort | Thu 7/9 06:00 | 19 of our curves. | Not started |
| 43 | 2026-07-06 | 11:00 | 1 | 12:00 | Jin Harper | Copy the LT-1 curve store over the service port, read only. Hash. | Plant 2 floor | Escort | Thu 7/9 06:00 | 12 of our curves. | Not started |
| 44 | 2026-07-06 | 12:00 | 1 | 13:00 | Jin Harper | Copy the LT-3 curve store over the service port, read only. Hash. | Plant 2 floor | Escort | Thu 7/9 06:00 | 12 of our curves. | Not started |
| 45 | 2026-07-06 | 13:00 | 1 | 14:00 | Jin Harper | Copy the LT-6 curve store over the service port, read only. Hash. | Plant 2 floor | Escort | Thu 7/9 06:00 | 10 of our curves. | Not started |
| 46 | 2026-07-06 | 13:00 | 1 | 14:00 | Huron Ridge | Set up remote access to an isolated lab PC. Agree method and note-keeping. | Remote | Jennifer Vasquez at the lab PC | Tue 7/7 09:00 | Evidence stays on our machine. | Not started |
| 47 | 2026-07-06 | 14:00 | 1 | 15:00 | Jin Harper | Margin on the floor for a failed copy. | Plant 2 floor | Escort | Mon 7/6 15:00 | More escort time is open Tue 07:00-15:00. If LT-4 is not copied by then, ask Keith to delay the swap. | Not started |
| 48 | 2026-07-06 | 15:00 | 0.5 | 15:30 | Jin Harper | Return to HQ, log and lock up. | Travel |   |   |   | Not started |
| 49 | 2026-07-06 | 15:00 | 0.25 | 15:15 | Jennifer Vasquez | Receive Zach's pull from Doug. Lock it up unopened. | HQ | Doug Harvey | Tue 7/7 12:00 | For comparison only. Not relied on. | Not started |
| 50 | 2026-07-06 | 15:30 | 1 | 16:30 | Jin Harper | Start disk images of the laptop and QL-WS-07. | HQ lab |   | Thu 7/9 13:00 | 0.5 h hands-on each; each then runs about 2.5 h alone. | Not started |
| 51 | 2026-07-06 | 16:30 | 0.5 | 17:00 | Jin Harper | Evidence log and daily call. | Phone | Kavita Richards, Jennifer Vasquez |   |   | Not started |
| 52 | 2026-07-07 | 07:00 | 0.5 | 07:30 | Jin Harper | Check both disk images and their hashes. | HQ lab |   |   |   | Not started |
| 53 | 2026-07-07 | 07:30 | 1.5 | 09:00 | Jin Harper | Restore the July 2 QTrace restore point on the isolated lab PC. | HQ lab |   | Tue 7/7 09:00 | Huron Ridge needs it at 09:00. | Not started |
| 54 | 2026-07-07 | 08:00 | 0.25 | 08:15 | Jennifer Vasquez | Confirm that no PC was collected and truck 1 did not load. | Phone |   | Tue 7/7 08:00 |   | Not started |
| 55 | 2026-07-07 | 09:00 | 1.5 | 10:30 | Jin Harper | Export EDR telemetry for SRV-QTAPP01. | HQ lab |   | Fri 7/10 22:00 | June 10 rolls off on July 10. | Not started |
| 56 | 2026-07-07 | 09:00 | 6 | 15:00 | Huron Ridge | Read the log backups for June 18, 23 and 25 (44 changes): which account wrote each one, and when. | Remote |   | Thu 7/9 07:00 | Earlier log backups are already deleted. | Not started |

… (29 more rows in the original file)

**Sheet: Hours**

| Hours by person and day |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Adds up from the Schedule tab. Jobs where someone is listed only under With are not counted. |   |   |   |   |   |   |   |   |   |
| Who | 2026-07-01 | 2026-07-02 | 2026-07-04 | 2026-07-06 | 2026-07-07 | 2026-07-08 | 2026-07-09 | 2026-07-10 | Total |
| Jin Harper | 0 | 8 | 4 | 10 | 9.5 | 0 | 9.5 | 7.5 | 48.5 |
| Jennifer Vasquez | 1.25 | 2.75 | 0 | 0.5 | 1.25 | 4.25 | 0 | 1.5 | 11.5 |
| Ben McCoy | 1.25 | 7 | 0 | 1.5 | 0 | 0 | 0 | 0 | 9.75 |
| Security desk | 3.9 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 8.9 |
| Kavita Richards | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 3 |
| Deepa Contreras | 0 | 0.5 | 0 | 0 | 0 | 0 | 0.5 | 0 | 1 |
| Huron Ridge | 0 | 0 | 0 | 1 | 6 | 8 | 6.5 | 1 | 22.5 |
| Jin: hours available |   | 8 | 4 | 10 | 10 | 0 | 10 | 10 | 52 |
| Jin: hours left |   | 0 | 0 | 0 | 0.5 | 0 | 0.5 | 2.5 | 3.5 |
| Huron Ridge: hours to approve | 30 |   |   |   |   |   |   |   |   |
| Huron Ridge: hours not yet planned | 7.5 |   |   |   |   |   |   |   |   |
| Thursday July 2 and Saturday July 4 are full. Nothing else fits before the power goes off. |   |   |   |   |   |   |   |   |   |

**Sheet: Evenings and video**

| The 11 evenings, in each system's clock, and the video to export |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From Doug's sheet: 145 results changed from FAIL to PASS with no retest, all under login jhaddad. Not yet checked against our own copies. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| QTrace stores the change time in UTC (plant time + 4 h). The video recorder does not follow daylight saving (plant time - 1 h). Type the recorder time at the security desk. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Evening | Changed at | Changes | First change, plant | Last change, plant | First change, UTC | First change, recorder | Jacqueline | Video overwritten | Log backup deleted | EDR deleted | Panel memory | Stand curves left |
| 1 | 2026-05-05 | QL-WS-07 | 9 | 2026-05-05 21:38 | 2026-05-05 21:42 | 2026-05-06 01:38 | 2026-05-05 20:38 | No PTO shown | 2026-05-29 21:38 | 2026-05-19 21:38 | 2026-06-04 21:38 | n/a, PC | 0 of 9 |
| 2 | 2026-05-14 | LT-HMI-01 | 11 | 2026-05-14 21:51 | 2026-05-14 21:56 | 2026-05-15 01:51 | 2026-05-14 20:51 | No PTO shown | 2026-06-07 21:51 | 2026-05-28 21:51 | Not covered | Lost, restarted 6/26 | 0 of 11 |
| 3 | 2026-05-20 | QL-WS-07 | 10 | 2026-05-20 21:44 | 2026-05-20 21:49 | 2026-05-21 01:44 | 2026-05-20 20:44 | No PTO shown | 2026-06-13 21:44 | 2026-06-03 21:44 | 2026-06-19 21:44 | n/a, PC | 7 of 10 |
| 4 | 2026-05-28 | LT-HMI-04 | 8 | 2026-05-28 21:47 | 2026-05-28 21:50 | 2026-05-29 01:47 | 2026-05-28 20:47 | No PTO shown | 2026-06-21 21:47 | 2026-06-11 21:47 | Not covered | Lost, restarted 6/1 | 8 of 8 |
| 5 | 2026-06-03 | LT-HMI-04 | 14 | 2026-06-03 21:55 | 2026-06-03 22:01 | 2026-06-04 01:55 | 2026-06-03 20:55 | No PTO shown | 2026-06-27 21:55 | 2026-06-17 21:55 | Not covered | Live until Sat 7/4 10:00 | 14 of 14 |
| 6 | 2026-06-08 | QL-WS-07 | 13 | 2026-06-08 21:52 | 2026-06-08 21:57 | 2026-06-09 01:52 | 2026-06-08 20:52 | On PTO | 2026-07-02 21:52 | 2026-06-22 21:52 | 2026-07-08 21:52 | n/a, PC | 13 of 13 |
| 7 | 2026-06-10 | SRV-QTAPP01 | 24 | 2026-06-10 23:05 | 2026-06-10 23:05 | 2026-06-11 03:05 | 2026-06-10 22:05 | On PTO | 2026-07-04 23:05 | 2026-06-24 23:05 | 2026-07-10 23:05 | n/a, server | 24 of 24 |
| 8 | 2026-06-16 | LT-HMI-04 | 12 | 2026-06-16 21:49 | 2026-06-16 21:55 | 2026-06-17 01:49 | 2026-06-16 20:49 | No PTO shown | 2026-07-10 21:49 | 2026-06-30 21:49 | Not covered | Live until Sat 7/4 10:00 | 12 of 12 |
| 9 | 2026-06-18 | LT-HMI-05 | 15 | 2026-06-18 21:46 | 2026-06-18 21:53 | 2026-06-19 01:46 | 2026-06-18 20:46 | No PTO shown | 2026-07-12 21:46 | 2026-07-02 21:46 | Not covered | Live until Sat 7/4 10:00 | 15 of 15 |
| 10 | 2026-06-23 | LT-HMI-02 | 16 | 2026-06-23 21:57 | 2026-06-23 22:05 | 2026-06-24 01:57 | 2026-06-23 20:57 | No PTO shown | 2026-07-17 21:57 | 2026-07-07 21:57 | Not covered | Live until Sat 7/4 10:00 | 16 of 16 |
| 11 | 2026-06-25 | LT-HMI-03 | 13 | 2026-06-25 21:40 | 2026-06-25 21:46 | 2026-06-26 01:40 | 2026-06-25 20:40 | No PTO shown | 2026-07-19 21:40 | 2026-07-09 21:40 | Not covered | Lost, restarted 6/26 | 13 of 13 |
|   |   | Total | 145 |   |   |   |   |   |   |   |   |   | 122 of 145 |
| Struck through = already gone on Wed July 1 at 13:00. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Video to export |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | Evening | Cameras | Camera-hours | From, plant | To, plant | From, RECORDER | To, RECORDER | Export by (plant) | Why |   |   |   |   |
| V1 | 2026-06-08 | CAM-2-14 first, then CAM-2-12, CAM-2-17, CAM-2-06, CAM-2-07 | 7.5 | 2026-06-08 21:15 | 2026-06-08 22:45 | 2026-06-08 20:15 | 2026-06-08 21:45 | 2026-07-02 21:15 | Who was at the lab bench PC while Jacqueline was on PTO |   |   |   |   |
| V2 | 2026-06-10 | CAM-1-03, CAM-1-05, CAM-2-30 | 6 | 2026-06-10 22:00 | 2026-06-11 | 2026-06-10 21:00 | 2026-06-10 23:00 | 2026-07-04 22:00 | Who was at the server room, IT corridor and gateway cabinet during the update |   |   |   |   |
| V3 | 2026-06-16 | CAM-2-07, CAM-2-06, CAM-2-17 | 4.5 | 2026-06-16 21:15 | 2026-06-16 22:45 | 2026-06-16 20:15 | 2026-06-16 21:45 | 2026-07-10 21:15 | Panel LT-HMI-04, the red bin if in view, supervisor corridor |   |   |   |   |
| V4 | 2026-06-18 | CAM-2-07, CAM-2-06, CAM-2-17 | 4.5 | 2026-06-18 21:15 | 2026-06-18 22:45 | 2026-06-18 20:15 | 2026-06-18 21:45 | 2026-07-12 21:15 | Panel LT-HMI-05, the red bin if in view, supervisor corridor |   |   |   |   |
| V5 | 2026-06-23 | CAM-2-06, CAM-2-07, CAM-2-17 | 4.5 | 2026-06-23 21:15 | 2026-06-23 22:45 | 2026-06-23 20:15 | 2026-06-23 21:45 | 2026-07-17 21:15 | Panel LT-HMI-02, the red bin if in view, supervisor corridor |   |   |   |   |
| V6 | 2026-06-25 | CAM-2-06, CAM-2-07, CAM-2-17 | 4.5 | 2026-06-25 21:15 | 2026-06-25 22:45 | 2026-06-25 20:15 | 2026-06-25 21:45 | 2026-07-19 21:15 | Panel LT-HMI-03, the red bin if in view, supervisor corridor. This panel's own record is gone |   |   |   |   |
|   |   | Total | 31.5 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pallet hold**

| Banked 7714-A pallets to hold |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Hold all 50. A pallet is released only when Jennifer confirms it in writing. Doug's sheet puts 35 suspect parts on 20 of them (pink), and that sheet is not yet checked. |   |   |   |   |   |   |   |   |
| Give Shipping columns A to E only. The suspect parts columns are for the people named in the plan. |   |   |   |   |   |   |   |   |
| Truck | Pallet | Bin | Hoses | Built | Suspect parts | Serials changed with no retest | Hold placed | Released |
| 1, Tue 7/7 06:00 | P2-4855 | FG-F-19 | 360 | 2026-06-18 |   |   |   |   |
| 1, Tue 7/7 06:00 | P2-4858 | FG-F-07 | 480 | 2026-06-18 |   |   |   |   |
| 1, Tue 7/7 06:00 | P2-4862 | FG-F-29 | 480 | 2026-06-18 |   |   |   |   |
| 1, Tue 7/7 06:00 | P2-4863 | FG-F-28 | 480 | 2026-06-18 |   |   |   |   |
| 1, Tue 7/7 06:00 | P2-4867 | FG-F-14 | 480 | 2026-06-19 | 2 | 77A26-411937, 77A26-414687 |   |   |
| 1, Tue 7/7 06:00 | P2-4869 | FG-F-28 | 480 | 2026-06-19 | 2 | 77A26-408497, 77A26-414590 |   |   |
| 1, Tue 7/7 06:00 | P2-4870 | FG-F-21 | 360 | 2026-06-19 | 3 | 77A26-407223, 77A26-408643, 77A26-409501 |   |   |
| 1, Tue 7/7 06:00 | P2-4871 | FG-F-05 | 480 | 2026-06-19 | 1 | 77A26-411805 |   |   |
| 1, Tue 7/7 06:00 | P2-4873 | FG-F-02 | 480 | 2026-06-19 | 1 | 77A26-416721 |   |   |
| 1, Tue 7/7 06:00 | P2-4874 | FG-F-19 | 480 | 2026-06-19 | 1 | 77A26-417909 |   |   |
| 1, Tue 7/7 06:00 | P2-4875 | FG-F-28 | 480 | 2026-06-19 | 2 | 77A26-407394, 77A26-413647 |   |   |
| 1, Tue 7/7 06:00 | P2-4877 | FG-F-21 | 480 | 2026-06-19 | 1 | 77A26-410489 |   |   |
| 1, Tue 7/7 06:00 | P2-4878 | FG-F-19 | 480 | 2026-06-19 | 1 | 77A26-413348 |   |   |
| 2, Thu 7/9 06:00 | P2-4879 | FG-F-20 | 480 | 2026-06-22 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4880 | FG-F-02 | 480 | 2026-06-22 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4881 | FG-F-20 | 480 | 2026-06-22 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4882 | FG-F-18 | 480 | 2026-06-22 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4883 | FG-F-23 | 480 | 2026-06-22 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4884 | FG-F-06 | 480 | 2026-06-22 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4885 | FG-F-13 | 480 | 2026-06-22 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4890 | FG-F-02 | 480 | 2026-06-22 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4892 | FG-F-32 | 480 | 2026-06-23 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4894 | FG-F-33 | 480 | 2026-06-23 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4896 | FG-F-31 | 240 | 2026-06-23 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4897 | FG-F-08 | 480 | 2026-06-23 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4898 | FG-F-22 | 480 | 2026-06-23 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4899 | FG-F-25 | 432 | 2026-06-23 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4900 | FG-F-04 | 480 | 2026-06-23 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4902 | FG-F-37 | 480 | 2026-06-23 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4905 | FG-F-25 | 480 | 2026-06-24 | 1 | 77A26-430022 |   |   |
| 2, Thu 7/9 06:00 | P2-4906 | FG-F-20 | 480 | 2026-06-24 | 2 | 77A26-430136, 77A26-432720 |   |   |
| 2, Thu 7/9 06:00 | P2-4907 | FG-F-16 | 480 | 2026-06-24 | 2 | 77A26-424161, 77A26-429928 |   |   |
| 2, Thu 7/9 06:00 | P2-4908 | FG-F-36 | 480 | 2026-06-24 | 2 | 77A26-429587, 77A26-432490 |   |   |
| 2, Thu 7/9 06:00 | P2-4909 | FG-F-11 | 432 | 2026-06-24 |   |   |   |   |
| 2, Thu 7/9 06:00 | P2-4910 | FG-F-38 | 480 | 2026-06-24 | 2 | 77A26-430102, 77A26-431416 |   |   |
| 2, Thu 7/9 06:00 | P2-4911 | FG-F-15 | 480 | 2026-06-24 | 2 | 77A26-429449, 77A26-430983 |   |   |
| 2, Thu 7/9 06:00 | P2-4912 | FG-F-01 | 480 | 2026-06-24 | 2 | 77A26-431727, 77A26-432407 |   |   |
| 3, Mon 7/13 06:00 | P2-4916 | FG-F-26 | 480 | 2026-06-25 |   |   |   |   |
| 3, Mon 7/13 06:00 | P2-4917 | FG-F-32 | 480 | 2026-06-25 |   |   |   |   |
| 3, Mon 7/13 06:00 | P2-4918 | FG-F-03 | 480 | 2026-06-25 |   |   |   |   |
| 3, Mon 7/13 06:00 | P2-4919 | FG-F-28 | 480 | 2026-06-25 |   |   |   |   |
| 3, Mon 7/13 06:00 | P2-4920 | FG-F-26 | 480 | 2026-06-25 |   |   |   |   |
| 3, Mon 7/13 06:00 | P2-4921 | FG-F-24 | 360 | 2026-06-25 |   |   |   |   |
| 3, Mon 7/13 06:00 | P2-4923 | FG-F-40 | 480 | 2026-06-25 |   |   |   |   |
| 3, Mon 7/13 06:00 | P2-4925 | FG-F-20 | 480 | 2026-06-25 |   |   |   |   |
| 3, Mon 7/13 06:00 | P2-4926 | FG-F-06 | 480 | 2026-06-25 |   |   |   |   |
| 3, Mon 7/13 06:00 | P2-4927 | FG-F-03 | 480 | 2026-06-26 | 2 | 77A26-440476, 77A26-442670 |   |   |
| 3, Mon 7/13 06:00 | P2-4928 | FG-F-02 | 480 | 2026-06-26 | 2 | 77A26-437615, 77A26-444415 |   |   |
| 3, Mon 7/13 06:00 | P2-4929 | FG-F-35 | 480 | 2026-06-26 | 2 | 77A26-441216, 77A26-441358 |   |   |
| 3, Mon 7/13 06:00 | P2-4931 | FG-F-15 | 480 | 2026-06-26 | 2 | 77A26-443730, 77A26-443869 |   |   |
| Total | 50 |   | 23304 |   | 35 | 20 pallets with suspect parts |   |   |
