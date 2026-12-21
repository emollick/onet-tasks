# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Chief\_Gonzales\_camera\_order.eml

[Open the file](inputs/Chief_Gonzales_camera_order.eml) · email, 2 KB

```
From: Lorraine Gonzales <lgonzales@coloradobendhd.org>
To: Donna Romero <dromero@coloradobendhd.org>
Date: Thu, 10 Sep 2026 17:42:11 -0500
Subject: Camera order - what I need

Donna,

I read the three incident reviews again last night. The 2021 order was a city department's order with our name typed at the top, and it shows. I want it rewritten for a hospital.

What I can tell you now:

1. The storage block is what it is until August 2028. I went to the Board for it once and I am not going back. Whatever the order says has to fit, with South Campus counted.

2. Ten pages, and I mean it. An officer should be able to find the answer at a bedside at 3 a.m.

3. I would like it in effect October 1, with the new fiscal year. Tell me if that can't be done and when it can.

4. Video before statements. My lean is to keep what we have: in a critical incident or an IA case the officer writes a statement first and sees the video afterward. The Board's quality chair asked me about it, and the national groups have been moving that way. Arthur Armstrong will tell you the opposite. If there is a reason I can't or shouldn't, I want to hear it plainly and I want to know what we do instead.

5. I do not want an order that promises things we don't do. If sergeants can't keep up with something, don't write it.

Everyone has an opinion on cameras. I don't need everybody happy. I need to know who isn't getting what they asked for, and why, before I sign.

Lorraine

Lorraine Gonzales
Chief of Police
Colorado Bend Hospital District Police Department
```

## Evidence\_system\_notes\_Delgado.docx

[Open the file](inputs/Evidence_system_notes_Delgado.docx) · Word document, 39 KB

**Camera and evidence system notes**

From: Daniel Delgado, Digital Evidence Administrator  
To: Professional Standards Unit  
Date: September 11, 2026

You asked how the system is set up and what it can do. The recording export is in a separate CSV file. It covers every recording made from September 1, 2025 through August 31, 2026, with status as of this morning.

**Cameras**

| **Item**                 | **Setting today**                     | **What it can do**                                                                      |
|--------------------------|---------------------------------------|-----------------------------------------------------------------------------------------|
| Units in the field       | 52, one per patrol officer            | South Campus opens January 4, 2027 with 18 more officers, so 70                         |
| Video                    | 1080p, about 1.9 GB per recorded hour | 720p is possible but faces are poor at night. The prosecutors asked us to stay at 1080p |
| Pre-event buffer         | 30 seconds                            | 30, 60, 90 or 120 seconds                                                               |
| Battery                  | 12-hour shift with normal use         | Spare batteries at each dock                                                            |
| Mute                     | Off for all users                     | Can be allowed by role                                                                  |
| Holster and CEW triggers | Not installed                         | No date. Needs new hardware                                                             |
| Live view                | Off                                   | Needs a setting change                                                                  |

How the buffer works: a camera that is switched to Ready keeps the last few seconds of video and throws the rest away. When the officer presses Record, that last piece is saved at the front of the recording. The saved piece has picture and no sound. Nothing is saved if Record is never pressed. Each extra 30 seconds of buffer adds about 16 MB to a recording.

**Storage**

We bought a fixed block of 16 TB (1 TB = 1,000 GB = 1,000,000 MB). The term runs through August 31, 2028. The vendor will not sell a part block, and nothing is budgeted before renewal. Backup copies in the vendor's second region are included and do not count against the 16 TB.

If we reach 100 percent the system stops taking uploads and the cameras hold what they have until space is freed. District IT requires every system to be planned at no more than 85 percent full.

| **In use on September 11, 2026**                                                                          | **TB** |
|-----------------------------------------------------------------------------------------------------------|--------|
| Active recordings in the 12-month export                                                                  | 4.66   |
| Long-term holds (lawsuits, appeals, old cases). Steady from year to year, and none of it is in the export | 1.90   |
| Older criminal and force recordings still inside their retention period                                   | 1.40   |
| Recorded September 1 to 11                                                                                | 0.43   |
| Total                                                                                                     | 8.39   |

For South Campus, plan on each new camera recording the same amount and the same mix as a camera does now. I have no better number.

**Categories and expiry**

| **Category**           | **Days kept** | **Recordings expire from** |
|------------------------|---------------|----------------------------|
| Response to Resistance | 1,095         | date recorded              |
| Criminal Case          | 730           | date recorded              |
| Citation               | 180           | date recorded              |
| Emergency Detention    | 180           | date recorded              |
| General Contact        | 90            | date recorded              |
| Patient Assist/Standby | 90            | date recorded              |
| Parking/Traffic        | 90            | date recorded              |
| Uncategorized          | 90            | date recorded              |
| Test/Accidental        | 30            | date recorded              |

The officer picks the category when docking. If nothing is picked, the recording goes in as Uncategorized. On January 12 we renamed "Pt Assist/Stby" to "Patient Assist/Standby". They are the same category. I can change the number of days for a category in a minute, and the change reaches every active recording in that category on the next nightly run.

Expired recordings are deleted in the nightly run. I can get a deleted recording back for 14 days after its purge date. After that it is gone. The CSV keeps the line for the recording after the video is gone.

Hold is a separate flag. A recording on hold does not expire. Only the IA sergeant, the Captain and I can set it, and it takes a minute for each recording. An open IA case or RTR does not set a hold by itself.

**Features we own and have not turned on**

- CAD match: copies the CAD number, call type and clear code to a recording and can assign a category from them. It can also flag for a sergeant any recording left without a category.

- RTR link: puts every recording with the same CAD number as an RTR report into the Response to Resistance category.

- Random picker: draws recordings at random by officer and date range and logs who reviewed them.

- Redaction tool: blurs faces and mutes sound. One records clerk has been trained. A 30-minute recording takes her about three hours.

**Access and audit trail**

Officers can view their own recordings. Sergeants can view anyone's. Records can view and export. Every view, copy and change is logged and cannot be edited. A recording's hash is stored at upload.

I ran the audit trail for the monthly sergeant reviews. With 52 officers there should have been 3,120 reviews in the 12 months. There were 402. Most were under four minutes long. Two sergeants told me they do them all on the last night of the month.

Sharing with the county attorney is by case link. Nobody outside Records, IA and the Captain can make a link.

**Faults**

We logged 61 camera faults in the 12 months. In 23 of them the officer worked the rest of the shift without a camera because the spare cabinet was locked or the sergeant was not told. We have six spares.

## FW\_Camera\_order\_comments\_from\_the\_four\_offices.eml

[Open the file](inputs/FW_Camera_order_comments_from_the_four_offices.eml) · email, 3 KB

```
From: Donna Romero <dromero@coloradobendhd.org>
To: Dakota Franklin <dfranklin@coloradobendhd.org>
Date: Fri, 11 Sep 2026 15:08:37 -0500
Subject: FW: Camera order - comments from the four offices

Dakota, pasting these together so you have them in one place. I asked each of them for one page. Donna

----------------------------------------
From: Malia Montgomery, Director of Risk Management
Sent: Tuesday, September 8, 2026 9:20 AM

Donna,

My ask is simple. Keep everything for two years. I have had three claims in eighteen months where somebody said "there was a camera" and there was no video. November's hip fracture is the worst of them. The claim letter reached me four and a half months after the event, which is not late, and the video was already gone. Injury suits get filed right up to the second anniversary.

I also want the camera on for every standby. Those are the calls I get sued over. You can't tell ahead of time which standby goes bad.

If two years for everything is truly impossible, show me the arithmetic and tell me what I do get.

Malia

----------------------------------------
From: Ebony Alvarado, Chief Nursing Officer
Sent: Wednesday, September 9, 2026 7:05 AM

Captain Romero,

From nursing:

1. In the behavioral health pod I would like the officer posted there to have the camera recording for the whole shift. My staff were assaulted 31 times last year and they feel safer when it is on.

2. Everywhere else, the nurse in charge of the room has to be able to say "camera off" and have it go off. We have that now and I do not want to lose it.

3. Our restraint review committee meets every other Thursday. Please send us the video of each standby where a patient was held. We would use it for teaching.

4. Please do not make this a 40-page document. The charge nurses need a half page.

Ebony Alvarado, DNP, RN

----------------------------------------
From: Wei Reyes, Vice President, Communications
Sent: Wednesday, September 9, 2026 4:31 PM

Hi Donna,

After what happened in May I'd like us to be out front. City departments release video of a major incident in ten business days. I'd like the same promise in our order, with Communications making the call in consultation with the Chief. If we wait for every investigation to end, the story is written without us.

I also don't want Records asking reporters a lot of questions before they will look for a video. It reads as stalling.

Wei

----------------------------------------
From: Arthur Armstrong, President, CBHD Police Officers' Association
Sent: Friday, September 11, 2026 11:47 AM

Captain,

We support cameras. They have cleared more of us than they have hurt. Our points:

1. An officer sees the video before giving a statement. Every time. Officer 386 wrote what he remembered at the end of a 16-hour day and he is going to be cross-examined on it.

2. Ninety days is long enough for video where nothing happened. Our members do not want a two-year library of them standing in a hallway.

3. No fishing. Random audits only, by the picker, as we agreed.

4. Leave the buffer at 30 seconds. A longer one will catch private talk between officers.

5. A standby can run three hours. Nobody leaves the camera on for that, and writing an order that says so just sets officers up to be disciplined. Tell us when it really has to be on.

Arthur Armstrong
```

## GO\_4.18\_Body-Worn\_Cameras\_2021.docx

[Open the file](inputs/GO_4.18_Body-Worn_Cameras_2021.docx) · Word document, 38 KB

| Colorado Bend Hospital District Police Department | General Order 4.18      |
|---------------------------------------------------|-------------------------|
| Subject: Body-Worn Cameras                        | Effective: 10/01/2021   |
| Issued by: Chief of Police                        | Supersedes: None (new)  |
| Distribution: All sworn                           | Next review: 10/01/2023 |

**4.18.01 Purpose**

This order sets rules for the use of body-worn cameras and the handling of the recordings.

**4.18.02 Policy**

Cameras build public trust, protect officers from false complaints and provide evidence. Officers will use them on all calls for service.

**4.18.03 Definitions**

> A. Body-worn camera (BWC): a camera worn on an officer's uniform that records audio and video.
>
> B. Evidentiary recording: a recording that may be useful in a criminal case, civil case or administrative investigation.
>
> C. Non-evidentiary recording: any other recording.
>
> D. Squad car video: a recording made by a camera mounted in a patrol vehicle.

**4.18.04 Issue and wear**

> A. Each patrol officer is issued one camera. It is worn at the center of the chest.
>
> B. The officer checks the camera at the start of shift and tells the sergeant if it does not work. The officer should use a spare if one is available.
>
> C. Officers should not use a personal recording device on duty.

**4.18.05 When to record**

> A. Officers shall turn on the camera upon dispatch to any call for service and during any self-initiated contact with the public, including traffic stops, pedestrian stops and consensual encounters.
>
> B. The camera stays on until the call is cleared.
>
> C. If the officer fails to turn on the camera, the officer should tell the sergeant.

**4.18.06 Where cameras are not used**

> A. Restrooms and locker rooms, except in an emergency.
>
> B. Meetings with supervisors, union or association business, and personal conversations.
>
> C. In residences, the officer should consider the resident's wish for privacy.

**4.18.07 Turning off the camera**

> A. An officer shall turn off the camera when asked to do so by a patient, a visitor or a member of the clinical staff.
>
> B. An officer may turn off the camera to talk with a supervisor, a prosecutor or a confidential informant.

**4.18.08 Upload and category**

> A. The officer docks the camera at the end of shift.
>
> B. The officer should choose a category for each recording. A recording with no category is kept for the system default period.

**4.18.09 Retention**

> A. Non-evidentiary recordings: 90 days.
>
> B. Citation and emergency detention: 180 days.
>
> C. Criminal cases: 2 years or until the case is over.
>
> D. Response to resistance: 3 years.
>
> E. Accidental and test recordings: 30 days.

**4.18.10 Viewing recordings**

> A. An officer may view the officer's own recording to help write a report.
>
> B. For a critical incident or an administrative investigation, viewing is governed by GO 3.06 and GO 2.11.
>
> C. Recordings are not copied, posted or shared without approval.

**4.18.11 Supervisors**

> A. Sergeants review recordings as required by GO 6.05.
>
> B. Sergeants may look at any recording at any time for any reason.

**4.18.12 Requests from outside**

Requests from the public and the media are handled under GO 5.09.

**4.18.13 Discipline**

Failure to follow this order may result in discipline.

## GO\_4.18\_comment\_log.xlsx

[Open the file](inputs/GO_4.18_comment_log.xlsx) · Excel workbook, 8 KB

**Sheet: Comments**

| No. | Received | From | About | Comment | Disposition (Accept / Accept in part / Decline / Out of scope) | Response and paragraph in new order |
|---|---|---|---|---|---|---|
| 1 | 8/17/2026 | Officer, nights | 4.18.05 | On a standby I turn it on at the door and after 40 minutes of nothing I turn it off. Then it goes sideways and I have both hands full. Give us something we can actually do. |   |   |
| 2 | 8/17/2026 | Officer, days | 4.18.05 | Say whether walking a visitor to a car needs the camera. Half of us do and half don't. |   |   |
| 3 | 8/17/2026 | Sergeant S-14 | 4.18.11 | Five reviews per officer per month is not happening. I have six officers, a desk full of reports and one computer. |   |   |
| 4 | 8/18/2026 | Officer, nights | 4.18.08 | The category list pops up at the dock at 0600 with twelve people in line. I hit skip. Everybody hits skip. |   |   |
| 5 | 8/18/2026 | Records clerk | 4.18.12 | People ask for 'the video from last Tuesday.' I spend hours searching. Can we ask them for a date, a place and who was in it? |   |   |
| 6 | 8/18/2026 | Officer, evenings | 4.18.10 | Can I watch my partner's video for my report, or just mine? |   |   |
| 7 | 8/19/2026 | Charge nurse, ED-1 | 4.18.07 | Please make it clear who decides about the camera in a patient room. Officers and nurses argue about it in front of families. |   |   |
| 8 | 8/19/2026 | Sergeant S-21 | GO 3.06 | After the November incident both officers drove back and docked their own cameras. In my last department the supervisor took them at the scene. |   |   |
| 9 | 8/20/2026 | Officer, nights | 4.18.06 | Should I record when I guard a prisoner upstairs? Twelve hours of a man sleeping. The order says yes and nobody believes it. |   |   |
| 10 | 8/20/2026 | Officer, evenings | 4.18.04 | Spare cabinet is locked after 1700. I worked three shifts in July with no camera. |   |   |
| 11 | 8/20/2026 | House supervisor | 4.18.06 | Families ask if they are being recorded. What should the officer say? |   |   |
| 12 | 8/21/2026 | Officer, days | 4.18.05 | Ban cameras on patient standbys altogether. It is a hospital room. |   |   |
| 13 | 8/21/2026 | Sergeant S-17 | 4.18.05 | Keep it simple: camera on from dispatch to clear on every call, no exceptions. Any exception will be used against us. |   |   |
| 14 | 8/21/2026 | Officer, days | Uniform | The magnetic mount falls off with the new outer vest. |   |   |
| 15 | 8/24/2026 | Detective | 4.18.09 | Two years is fine for most cases. A felony can take longer than that to reach trial. |   |   |
| 16 | 8/24/2026 | Officer, nights | 4.18.07 | If a sexual assault victim asks me not to record the interview, do I have to keep going? |   |   |
| 17 | 8/24/2026 | Training Unit | GO 7.03 | We have had officers on the road with a camera for seven weeks before the class. |   |   |
| 18 | 8/25/2026 | Records clerk | 4.18.12 | A man wants video of his own arrest in the ED. A nurse and another patient are in it. Do I need anyone's permission? |   |   |
| 19 | 8/25/2026 | Officer, evenings | 4.18.05 | Let us mute the sound when we talk tactics or call a sergeant. |   |   |
| 20 | 8/25/2026 | Sergeant S-26 | 4.18.10 | I looked at the November video for about a minute at 3:30 that morning. I never thought it would be the last time anyone saw it. |   |   |
| 21 | 8/26/2026 | Officer, days | 4.18.13 | No discipline for the first six months, please. |   |   |
| 22 | 8/26/2026 | Chaplain | 4.18.06 | Please keep cameras out of the chapel and the family consult rooms when families are getting bad news. |   |   |
| 23 | 8/26/2026 | Officer, nights | 4.18.04 | Can I use my own chest camera? It is better than the issued one. |   |   |
| 24 | 8/27/2026 | Crime prevention officer | 4.18.12 | Could we use a clip for new employee orientation? There is a good one of a car burglary in Garage B. |   |   |
| 25 | 8/27/2026 | Sergeant S-12 | GO 4.02 | On a three-officer use of force one video gets tagged right and the other two don't. Nobody owns that. |   |   |
| 26 | 8/27/2026 | Officer, days | Scheduling | Standbys should be rotated so nights don't get all of them. |   |   |
| 27 | 8/28/2026 | Pharmacy manager | 4.18.06 | Screens with patient names are visible in the pharmacy. Please record as little there as you can. |   |   |
| 28 | 8/28/2026 | Officer, evenings | 4.18.05 | What if the city police are running the scene in our ED and tell me to turn mine off? |   |   |
| 29 | 8/31/2026 | Officer, nights | 4.18.05 | If I did not turn it on because I was pulling someone off a nurse, where do I write that and will I be in trouble? |   |   |
| 30 | 8/31/2026 | Interpreter services | 4.18.07 | Patients with limited English do not always know they are being recorded or that they can ask about it. |   |   |
| 31 | 9/1/2026 | Officer, days | 4.18.09 | Can accidental recordings of me in the restroom be deleted right away? |   |   |
| 32 | 9/1/2026 | IA sergeant | GO 2.11 | By the time a complaint is typed, signed and assigned, I am two or three weeks in. Then I ask for the video. |   |   |
| 33 | 9/2/2026 | Physician, ED-1 | 4.18.12 | I would like a copy of the video from my patient's fall for a case conference. |   |   |
| 34 | 9/2/2026 | Officer, nights | 4.18.11 | I would like my sergeant to look at my good calls too, not just the bad ones. |   |   |

## General\_Orders\_Manual\_selected.pdf

[Open the file](inputs/General_Orders_Manual_selected.pdf) · PDF, 32 KB

```
--- page 1 of 17 ---
CBHD PD General Orders Manual
Page 1
Colorado Bend Hospital District
Police Department
General Orders Manual
Selected orders, printed September 11, 2026 for the Professional Standards Unit
Order
Title
Effective
Owner
1.02
Written Directives System
03/01/2024
Chief of Police
2.11
Internal Affairs Investigations
06/15/2023
Professional Standards Unit
3.02
Radio Procedures and Status Checks
09/01/2022
Operations Division
3.06
Critical Incidents
11/10/2022
Operations Division
4.02
Response to Resistance
02/01/2025
Operations Division
4.07
Patient Standby and Clinical Assist
05/01/2021
Operations Division
4.12
Emergency Detention
09/01/2025
Operations Division
4.21
In-Custody Patient Watch
08/15/2021
Operations Division
5.03
Evidence and Property
01/15/2023
Support Services Division
5.09
Records and Public Information
04/01/2020
Support Services Division
6.05
Duties of Patrol Sergeants
10/01/2021
Operations Division
7.03
Training
01/10/2022
Training Unit
GO 4.18, Body-Worn Cameras, is kept as a separate Word file and is not reprinted here.

--- page 2 of 17 ---
CBHD PD General Orders Manual
Page 2
Colorado Bend Hospital District Police Department
General Order 1.02
Subject: Written Directives System
Effective: 03/01/2024
Issued by: Chief of Police
Owner: Chief of Police
Distribution: All sworn; affected civilian staff
Revision: 2
1.02.01 Purpose
This order sets how the Department writes, approves, issues and reviews its directives so that every
employee can find the current rule and knows what it requires.
1.02.02 Types of directives
A. General Order (GO). A standing order of continuing effect. Only the Chief of Police may issue,
revise or rescind a General Order.
B. Special Order (SO). A temporary order for a single matter. A Special Order may take effect on
signature where the Chief finds it is needed to comply with law or to preserve evidence. It expires 90
days after issue unless made part of a General Order.
C. Training Bulletin. Explains an existing order. It may not create or change a duty.
1.02.03 Words used in directives
A. "Shall" and "shall not" state a duty. "May" states a choice left to the employee. "Should" states a
recommended practice and is not a basis for discipline.
B. A directive shall not use "should" where a duty is intended.
1.02.04 Form of a General Order
A. Each General Order carries a header block with the order number, title, effective date, the order it
supersedes, the issuing authority and the next review date.
B. The body is set out in this sequence: Purpose, Policy, Definitions, Procedures, Responsibilities.
References and Revision History close the order. Definitions are limited to terms used in the order.
C. Paragraphs are numbered to the order number (for example, 4.18.05 B.2) so that a report or a
complaint can cite them.
D. Text that rests on a statute or rule carries the citation in brackets at the end of the paragraph.
E. Where an order relies on another order, it cites that order and does not repeat it. When a revision
makes another order inaccurate, the office proposing the revision lists the order, the paragraph and
the replacement text in the transmittal memo. The Chief signs the set together.
1.02.05 High-liability orders
The following are high-liability orders: GO 3.06, GO 4.02, GO 4.07, GO 4.12, GO 4.18 and GO 4.21.
Each affected employee shall complete training on a new or revised high-liability order before its
effective date. The Training Unit needs two full 14-day pay periods to reach all patrol shifts. The pay
periods in effect this fall begin September 20, October 4, October 18 and November 1.
1.02.06 Review
The Professional Standards Unit reviews each General Order at least every two years and each
high-liability order every year.

--- page 3 of 17 ---
CBHD PD General Orders Manual
Page 3
Colorado Bend Hospital District Police Department
General Order 2.11
Subject: Internal Affairs Investigations
Effective: 06/15/2023
Issued by: Chief of Police
Owner: Professional Standards Unit
Distribution: All sworn; affected civilian staff
Revision: 1
2.11.01 Purpose
To provide fair, thorough and timely investigation of complaints against Department employees.
2.11.02 Policy
The Department accepts complaints from any source and investigates each one to a finding. Complaints
protect the public and protect employees who acted properly.
2.11.03 Classification
A. Class 1: use of force, injury, criminal conduct, bias, untruthfulness. Investigated by the IA sergeant.
B. Class 2: discourtesy, minor rule violations, service complaints. May be assigned to a patrol sergeant
outside the employee's chain.
2.11.04 Intake
A. Any supervisor shall accept a complaint. The supervisor records the complainant's account, the date,
time and place of the event and the CAD number if one can be found.
B. Intake forwards the complaint to the IA sergeant by the end of the next business day. The IA sergeant
assigns a case number within ten business days.
C. An anonymous complaint is reviewed and is investigated if there is enough information to do so.
2.11.05 Notice to the employee
The employee receives a copy of the signed complaint within a reasonable time after it is filed and before
any discipline is imposed. Notice may be delayed where it would compromise a criminal inquiry.
2.11.06 Collection of evidence
A. The investigator identifies all witnesses, reports, hospital security video and other records.
B. The investigator requests any body-worn camera recording from the Digital Evidence Administrator
after the case is assigned and the investigation plan is approved.
2.11.07 Employee statements
A. An employee who is the subject of an investigation shall answer questions that are specifically,
directly and narrowly related to the employee's duties.
B. The investigator gives the administrative warning before a compelled statement.
C. Whether the employee may view body-worn camera or security video before giving a statement is at
the discretion of the IA sergeant. The default is that the employee is not shown video until the
statement is complete.
D. Statements are audio recorded and transcribed.

--- page 4 of 17 ---
CBHD PD General Orders Manual
Page 4
2.11.08 Findings
Findings are Sustained, Not Sustained, Exonerated or Unfounded. The investigator's report goes through
the Captain to the Chief, who makes the finding.
2.11.09 Time limits
Class 2 investigations are completed within 45 days and Class 1 within 90 days. The Captain may grant
one 30-day extension in writing.
2.11.10 Confidentiality and retention
IA files are kept apart from personnel files. Files are released only as law requires, through the Records
Supervisor.

--- page 5 of 17 ---
CBHD PD General Orders Manual
Page 5
Colorado Bend Hospital District Police Department
General Order 3.02
Subject: Radio Procedures and Status Checks
Effective: 09/01/2022
Issued by: Chief of Police
Owner: Operations Division
Distribution: All sworn; affected civilian staff
Revision: 1
3.02.01 Purpose
To keep radio traffic brief, clear and accurate and to account for officer safety on every call.
3.02.02 Policy
Officers use plain language. Ten-codes are not used except the CAD clear codes.
3.02.03 Call types and clear codes
A. Dispatch assigns a call type when the call is created. The officer gives a clear code at the end of the
call.
B. The primary officer is responsible for an accurate clear code. An officer who used force shall clear
the call with a report code (RPT) or arrest code (ARR), as applicable, and not NPA.
C. If a call changes in nature, the officer tells dispatch and the call type is updated. The original type is
retained in CAD.
3.02.04 Status checks
A. Dispatch checks each two-officer call at ten minutes and each single-officer call at five minutes.
Patient standbys are checked every 20 minutes.
B. After two unanswered checks dispatch sends the nearest unit and notifies the sergeant.
3.02.05 Emergency traffic
An officer needing help says "officer needs help" and the location. Dispatch holds the channel until the
sergeant clears it.
3.02.06 Clinical areas
Officers lower radio volume or use an earpiece in patient care areas. Radios are not keyed within six feet
of infusion pumps or telemetry equipment in the ICU.
3.02.07 Outside agencies
Requests from the city police, the sheriff or EMS are relayed through dispatch on the interoperability
channel. The sergeant approves any response off District property.

--- page 6 of 17 ---
CBHD PD General Orders Manual
Page 6
Colorado Bend Hospital District Police Department
General Order 3.06
Subject: Critical Incidents
Effective: 11/10/2022
Issued by: Chief of Police
Owner: Operations Division
Distribution: All sworn; affected civilian staff
Revision: 1
3.06.01 Purpose
To set duties at the scene and afterward when an officer is involved in a critical incident.
3.06.02 Definition
A critical incident is an officer's discharge of a firearm at a person, any use of force that causes death or
serious bodily injury, or a death in Department custody.
3.06.03 Duties of the first supervisor
A. Make the scene safe and see that medical care is given.
B. Ask each involved officer only what is needed for immediate safety: whether anyone is injured or
outstanding, the direction of any shots, and where evidence lies.
C. Separate involved and witness officers and assign a companion officer to each. Companions do not
discuss the event.
D. Notify the Captain, the Chief, the IA sergeant and the District's administrator on call.
E. Protect the scene and begin a log. The outside agency named in the interlocal agreement leads the
criminal investigation.
3.06.04 Weapons
The supervisor takes custody of any firearm discharged and issues a replacement out of public view.
3.06.05 Body-worn cameras
A. Each involved officer shall turn off the camera when the scene is secure, return to the substation and
dock the camera before the end of shift.
B. Each involved officer shall enter the category and CAD number for the officer's own recording.
3.06.06 Support
Involved officers are offered peer support and a confidential appointment with a licensed counselor
within 72 hours. Administrative leave is not discipline.
3.06.07 Statements
A. An involved officer gives a written administrative statement within 48 hours of the incident unless
the Chief extends the time.
B. Involved officers shall not view any recording of the incident until the written statement has been
signed. An officer who later views a recording may add a supplement.
3.06.08 Review
The Captain convenes a review within 60 days after the administrative investigation closes. The review
looks at tactics, training, equipment, supervision and policy.

--- page 7 of 17 ---
CBHD PD General Orders Manual
Page 7
Colorado Bend Hospital District Police Department
General Order 4.02
Subject: Response to Resistance
Effective: 02/01/2025
Issued by: Chief of Police
Owner: Operations Division
Distribution: All sworn; affected civilian staff
Revision: 1
4.02.01 Purpose
To govern the use of force by officers and the reporting and review of each use.
4.02.02 Policy
Officers use only the force that is objectively reasonable under the circumstances known to the officer at
the time. Officers give medical aid as soon as it is safe. Hospital patients may be confused, in withdrawal,
post-operative or in crisis. Officers take that into account.
4.02.03 De-escalation
A. When safe and feasible, officers use time, distance, cover, clear communication and clinical staff to
reduce the need for force.
B. Force is never used to carry out a clinical order. Restraint for a medical reason is ordered, applied and
monitored by clinical staff under hospital policy. Officers step in when there is a threat of harm or an
offense.
4.02.04 Duty to intervene and report
An officer who sees another officer use force that is clearly excessive shall intervene if there is a
reasonable opportunity, and shall report it to a supervisor without delay.
4.02.05 Reportable force
A. A Response to Resistance (RTR) report is required for any physical control beyond unresisted
handcuffing or escort, any takedown or strike, any display or deployment of a conducted energy
weapon, any use of OC spray, any firearm pointed at a person, and any force followed by injury or a
complaint of injury.
B. Holding a patient's limbs at the request of clinical staff is reportable when the patient resists.
4.02.06 Report and evidence
A. Each officer who used or saw reportable force completes the RTR narrative before the end of shift.
B. The primary officer tags the body-worn camera recording "Response to Resistance" by the end of the
work week. Other officers on the call tag their own recordings as they see fit.
C. The sergeant photographs any injury, interviews the subject and witnesses, and confirms medical
care.
4.02.07 Sergeant's review
A. The sergeant reviews the report and all available video within 30 days and records a finding in the
RTR log: within policy, training need, or refer to IA.
B. Video used in an RTR review is kept for one year after the review is closed.

--- page 8 of 17 ---
CBHD PD General Orders Manual
Page 8
4.02.08 Annual analysis
The Professional Standards Unit publishes an annual analysis of RTR incidents by location, time, call
type, force used and injury.

--- page 9 of 17 ---
CBHD PD General Orders Manual
Page 9
Colorado Bend Hospital District Police Department
General Order 4.07
Subject: Patient Standby and Clinical Assist
Effective: 05/01/2021
Issued by: Chief of Police
Owner: Operations Division
Distribution: All sworn; affected civilian staff
Revision: 1
4.07.01 Purpose
To guide officers asked by clinical staff to stand by with a patient or assist staff in a patient care area.
4.07.02 Policy
Officers are present to keep people safe. The clinical team directs care. Most standbys end with no police
action, and the officer's calm presence is the whole of the service.
4.07.03 Request and response
A. A nurse, physician or house supervisor may request a standby through dispatch. The caller gives the
unit, the bed and the behavior of concern.
B. Two officers respond when the patient has threatened or struck anyone, or when the caller asks for
two.
4.07.04 On arrival
A. The officer meets the charge nurse before going to the bedside and learns the concern, the plan and
any medical risk.
B. The officer turns on the body-worn camera on arrival at the unit and records continuously until
relieved or cleared.
C. The officer stands where the patient can be seen and the exit is open.
4.07.05 Physical assistance
A. If the patient becomes a threat to self or others, officers may use reasonable force under GO 4.02.
B. Officers do not apply medical restraints. An officer may hold a limb for safety while clinical staff
apply a restraint. Handcuffs are a law enforcement device and are not used as a substitute for a
medical restraint.
C. If the patient resists a hold, an RTR report is required.
4.07.06 Privacy
A. Officers do not enter a room during an examination or procedure unless asked or unless there is a
threat.
B. Any member of the clinical staff may direct an officer to turn off a body-worn camera, and the
officer shall comply at once.
C. Officers do not discuss patient information except as needed for safety.
4.07.07 Length of standby
A. A standby is reassessed with the charge nurse at 30 minutes and each 30 minutes after.

--- page 10 of 17 ---
CBHD PD General Orders Manual
Page 10
B. A standby lasting more than two hours is referred to the sergeant, who decides with the house
supervisor whether a patient safety attendant can take over.
4.07.08 Clearing
The officer clears with the correct code. If nothing beyond presence was needed, the code is NPA.

--- page 11 of 17 ---
CBHD PD General Orders Manual
Page 11
Colorado Bend Hospital District Police Department
General Order 4.12
Subject: Emergency Detention
Effective: 09/01/2025
Issued by: Chief of Police
Owner: Operations Division
Distribution: All sworn; affected civilian staff
Revision: 1
4.12.01 Purpose
To guide officers who take a person into custody for emergency mental health evaluation under Chapter
573, Health and Safety Code.
4.12.02 Policy
Officers treat a person in crisis as a patient first. Detention is used when the legal standard is met and no
less restrictive option will keep the person safe.
4.12.03 On scene
A. The officer speaks with the person, family and clinical staff, and considers voluntary care before
custody.
B. The officer states clearly in the notification the specific recent behavior, acts, attempts or threats
relied on. Conclusions without facts are returned by the sergeant.
C. Body-worn camera use follows GO 4.18.
4.12.04 Search and property
A. The person is searched for weapons. Property is listed and secured under GO 5.03.
B. A firearm taken from the person is handled as the law requires and a receipt is given.
4.12.05 Transfer to the clinical team
A. The officer gives the completed notification to the receiving clinician and stays until the clinician
accepts responsibility.
B. An officer who remains after acceptance does so as a standby under GO 4.07.
4.12.06 Transport
Persons are not transported in a marked unit in restraints unless needed for safety. A same-sex officer or
attendant is present when practical.
4.12.07 Records
The officer completes an incident report and clears the call EDT. The sergeant reviews each notification
before end of shift.

--- page 12 of 17 ---
CBHD PD General Orders Manual
Page 12
Colorado Bend Hospital District Police Department
General Order 4.21
Subject: In-Custody Patient Watch
Effective: 08/15/2021
Issued by: Chief of Police
Owner: Operations Division
Distribution: All sworn; affected civilian staff
Revision: 1
4.21.01 Purpose
To provide for the security of prisoners who are admitted or treated while in the custody of this
Department or held for another agency under agreement.
4.21.02 Policy
A prisoner who is a patient is entitled to the same clinical care and privacy as any other patient, consistent
with security.
4.21.03 Assignment
A. The sergeant assigns one officer for each prisoner, or two where risk calls for it. A watch is worked
in 12-hour blocks and relief is given for meals.
B. The officer is briefed on charges, escape risk, medical limits and visitors approved by the jail.
4.21.04 Restraints
A. Prisoners are restrained to the bed frame by one limb unless the clinician states in the chart that it
would interfere with care or the sergeant approves otherwise.
B. Restraints are checked every hour for circulation. A pregnant prisoner is not restrained during labor,
delivery or recovery except as law permits.
4.21.05 Body-worn camera
The watch officer turns on the body-worn camera at the start of the watch and leaves it on until relieved,
changing batteries as needed. The recording is tagged Patient Assist/Standby.
4.21.06 Visitors and calls
Visits follow the rules of the holding agency. Attorney visits are allowed at any time the patient is able.
The officer stays in sight and out of hearing of an attorney visit.
4.21.07 Escape or attempted escape
The officer gives the description and direction to dispatch, and does not leave the unit on foot without
telling staff. Dispatch notifies the sergeant and locks down the elevator bank.
4.21.08 Log
The officer keeps the watch log with restraint checks, meals, medication rounds, visitors and relief.

--- page 13 of 17 ---
CBHD PD General Orders Manual
Page 13
Colorado Bend Hospital District Police Department
General Order 5.03
Subject: Evidence and Property
Effective: 01/15/2023
Issued by: Chief of Police
Owner: Support Services Division
Distribution: All sworn; affected civilian staff
Revision: 1
5.03.01 Purpose
To protect the integrity and chain of custody of evidence and the property of others.
5.03.02 Policy
Every item is documented, packaged, secured and tracked from the time it is received until its final
disposition.
5.03.03 Intake

… (the rest is in the original file)
```

## Incident\_reviews\_FY26.pdf

[Open the file](inputs/Incident_reviews_FY26.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
CBHD PD Professional Standards Unit
Page 1
Incident Reviews, Fiscal Year 2026
Professional Standards Unit. Internal working document.
Review No. 26-01
RTR-25-140, CAD 25-044771
November 18, 2025, 02:41, ED-BH
Officers 348 and 386. Reviewed April 27, 2026
Two officers were on a standby in the behavioral health pod with a 71-year-old patient who was confused
after a fall at home. Both cameras were recording before contact. The patient swung an IV pole at a nurse.
Officer 386 took him to the floor. The patient broke a hip and had surgery the same day. The sergeant
classified the event as a critical incident.
The sergeant watched Officer 386's video on a tablet at about 03:30 and wrote in the log, "consistent with
verbal account." Both officers went back to the substation under GO 3.06 and docked their own cameras
at 06:10. Each entered his own category. Both chose Patient Assist/Standby. The call was cleared NPA.
Officer 386 was told to sign a written statement by 07:00 on November 19. He asked twice to see his
recording first. He was told that GO 3.06.07 did not allow it. He wrote that the patient "swung and then
came at me." The nurse said the pole was already on the floor. The RTR review closed December 8
without anyone opening the video again.
On April 2, 2026 the District received written notice of a claim from the patient's family. Risk
Management asked for the video on April 3. The audit trail shows that both recordings expired on
February 16, 2026. The hospital's ceiling camera in the hall did not reach the room.
Review group's comment: the force may well have been reasonable. We cannot now show it. The officer
and the family are both worse off.

--- page 2 of 3 ---
CBHD PD Professional Standards Unit
Page 2
Review No. 26-02
RTR-26-011, CAD 26-001779, IA-26-009
February 9, 2026, 19:52, ED-1
Officer 335 (camera), Officer 387. Reviewed May 11, 2026
A visitor was accused of shoving a registration clerk. Officer 335 took the visitor by the arm and turned
the camera on 26 seconds later. He moved the visitor to the family alcove and began to ask what
happened. Officer 387 did not have a camera on.
About eight minutes in, a charge nurse said other patients were close by and asked for the camera to be
turned off. Officer 335 stopped recording, as GO 4.18 and GO 4.07 say to do. Over the next eleven
minutes he finished the visitor's interview, took the clerk's account and gave a criminal trespass warning.
None of that was recorded.
On February 12 the visitor complained that Officer 335 had squeezed her arm a second time and called
her a liar after the camera was off. The finding was Not Sustained. The nurse told IA she had been
worried about a patient on the next stretcher and would have been fine with the officer moving the
interview to another room.
Review group's comment: nobody broke a rule. The rule produced the gap.

--- page 3 of 3 ---
CBHD PD Professional Standards Unit
Page 3
Review No. 26-03
RTR-26-022, CAD 26-004666
April 14, 2026, 13:28, ED-1
Officers 384 and 385. Reviewed June 8, 2026
A visitor with a utility knife was arrested in a treatment bay after a conducted energy weapon was
displayed. No one was hurt. The case was sent to the county attorney and is still pending.
On Monday, April 20, a television station asked by e-mail for "all body camera from the knife call at the
hospital on Tuesday." The request gave no name. The Records Supervisor logged it and asked the county
attorney for a position. On Monday, May 11 the county attorney answered that the video should be
withheld. The Records Supervisor noted that the ten business days in GO 5.09 had passed, treated the
video as presumed public and did not write to the attorney general. The Communications Office sent the
station all 38 minutes on May 12.
The video was shot inside the bay. It shows the arrested man, his wife, and a second patient on a stretcher
with her face and wristband in view. The station blurred the second patient. Her daughter recognized her
voice and complained on May 14.
Review group's comment: Records followed the order as written. We would like the next revision to
make the steps for video clear, and to say who decides.
```

## POA\_Consultation\_MOU\_excerpt.pdf

[Open the file](inputs/POA_Consultation_MOU_excerpt.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Board Resolution 2025-31
Page 1
Memorandum of Understanding on Consultation
Colorado Bend Hospital District and the CBHD Police Officers' Association
Excerpt: Articles 1, 6, 11, 12 and 19
Article 1. Nature of this Memorandum
1.1 This Memorandum sets out how the Colorado Bend Hospital District ("District") consults with the
Colorado Bend Hospital District Police Officers' Association ("Association") on matters that affect
sworn employees below the rank of lieutenant.
1.2 The Memorandum is a consultation policy adopted by the Board of Managers (Resolution 2025-31).
It is not a collective bargaining contract. Nothing in it limits a duty or a right created by state or
federal law.
1.3 It runs from October 1, 2025 through September 30, 2028.
Article 6. Notice and consultation
6.1 The Department gives the Association President written notice, with the full text, at least thirty (30)
calendar days before the effective date of any new or revised General Order that changes working
conditions. Working conditions include equipment worn on the person, the recording of employees,
the review of recordings and discipline.
6.2 Within ten (10) calendar days after notice the Association may ask to meet. The Department meets
within ten (10) calendar days after the request and considers the Association's comments in good
faith. The Chief's decision is final.
6.3 If the text changes in substance after notice, the Department sends the changed text. A change made
in response to the Association's own comment does not restart the thirty days.
6.4 A Special Order needed to comply with law or to preserve evidence may take effect at once. The
Association President receives a copy the same day.
Article 11. Body-worn cameras
11.1 The pre-event buffer in use on the date of this Memorandum is thirty (30) seconds. The Department
may change it after notice and consultation under Article 6.
11.2 Cameras are not used to listen to or watch employees remotely. Live viewing is allowed only when
an officer has called for help or cannot be reached by radio.
11.3 A supervisor may review an officer's recording for a complaint, a reportable use of force, an injury, a
collision, a pending case, a training request by the officer, or as part of a random audit.
11.4 A random audit applies to all officers equally. Recordings are picked by a random method and not
by the supervisor. The number is set by General Order.
11.5 A minor violation first seen in a random audit is handled by coaching. This does not apply to force,
dishonesty, criminal conduct or bias.
11.6 Officers are paid for time spent docking cameras and entering categories.
Article 12. Complaints
12.1 Complaints are handled under GO 2.11 and state law.

--- page 2 of 2 ---
Board Resolution 2025-31
Page 2
12.2 An officer may have an Association representative present at an administrative interview. The
representative may advise but may not answer for the officer.
12.3 An interview is held at a reasonable hour, when the officer is on duty if that can be done.
Article 19. Signatures
Signed September 22, 2025: Lorraine Gonzales, Chief of Police; Arthur Armstrong, President, Colorado
Bend Hospital District Police Officers' Association.
```

## Privacy\_Office\_memo\_2026-09-03.pdf

[Open the file](inputs/Privacy_Office_memo_2026-09-03.pdf) · PDF, 4 KB

```
Privacy Office, Colorado Bend Hospital District
Page 1
MEMORANDUM
To
Captain Donna Romero, Police Department
From
Theresa Marquez, Chief Privacy Officer
Date
September 3, 2026
Re
Cameras in patient areas
Donna, thank you for asking before the draft was written this time. Here is where the Privacy Office
stands.
Status of your recordings. The District is a hybrid entity under HIPAA. Board Resolution 2019-44 lists
the units in the health care component. The Police Department is not one of them. Its recordings are law
enforcement records of the Department. They are not part of the patient's chart and do not go to Health
Information Management. They still show sick people at bad moments, and I ask that your order treat
them with the same care we give a chart.
The wall works both ways. Because you are outside the component, clinical staff may give your officers
patient information only where the privacy rule allows it. Clinical staff who want to see your video for
quality review or teaching are asking for a law enforcement record. They need your permission and a
reason, and I would like to be told each time.
What I am asking for. My first choice is that cameras stay off in every patient care area, meaning every
unit marked Clinical in the location list. If that cannot be done, I ask for a short list of places where the
camera stays off unless something serious is happening. The rest of the hospital can then follow your
general rule. My list is below.
Unit
Place
Reason
RC-1
Recovery Clinic
Being seen here identifies a person as a substance use disorder
patient (42 CFR Part 2)
SX-1
Forensic nurse examination suite
Examination of sexual assault patients
LD-3
Labor and delivery rooms
Unclothed patients, newborns
NICU-3
Neonatal intensive care, lactation rooms
Newborns, nursing parents
OR-2
Operating and procedure rooms
Unclothed and sedated patients
DEC-1
Decontamination showers
Unclothed patients
BH-4G
Group and therapy rooms, 4 West
Group members speak in confidence
All
Restrooms, locker rooms, changing areas
Self-evident
Signs. We can add a line to the lobby and emergency department signs saying that District police officers
may wear cameras. I need three weeks to have them made.
A question I could not answer. Ebony's managers have asked whether a patient or family may insist that
the camera go off in the patient's own room. I told them it would depend on what the officer is there to
do. Please make the order clear on this, because they will be the ones explaining it at the bedside.
I will not have time to review a draft before the 18th. I am glad to read it after it goes to the Chief.
Theresa
```

## RTR\_and\_IA\_log.xlsx

[Open the file](inputs/RTR_and_IA_log.xlsx) · Excel workbook, 15 KB

**Sheet: RTR Log**

| RTR No. | Date | Time | CAD No. | Initial call type | Unit | Officers (badge) | Subject | Highest force used | Injury | BWC status | Seconds, first hands-on to BWC on | IA No. | Reviewing sgt | Review completed | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RTR-25-119 | 2025-09-05 | 18:53 | 25-041430 | PTSB | BH-4 | 307, 377 | Patient | Soft empty hand control | None | After contact | 94 |   | S-22 | 2025-09-17 | Closed |
| RTR-25-120 | 2025-09-10 | 22:54 | 25-041657 | DIST | ED-1 | 368, 374, 382 | Patient | Soft empty hand control | None | Before contact |   |   | S-15 | 2025-09-24 | Closed |
| RTR-25-121 | 2025-09-12 | 19:36 | 25-041744 | PTSB | ED-1 | 357, 373 | Patient | Hard empty hand | Minor, subject | Before contact |   |   | S-22 | 2025-09-22 | Closed |
| RTR-25-122 | 2025-09-16 | 05:10 | 25-041870 | DIST | LOB-M | 369, 379 | Trespasser | Takedown | None | Before contact |   |   | S-14 | 2025-09-24 | Closed |
| RTR-25-123 | 2025-09-25 | 13:42 | 25-042290 | TRSP | LOB-M | 358, 381 | Patient | Soft empty hand control | None | Before contact |   |   | S-12 | 2025-10-18 | Closed |
| RTR-25-124 | 2025-09-25 | 22:56 | 25-042308 | ASLT | ED-BH | 323, 368 | Visitor | CEW deployment | Minor, subject | After contact | 168 |   | S-15 | 2025-10-10 | Closed |
| RTR-25-125 | 2025-09-27 | 13:01 | 25-042385 | PTSB | ED-BH | 335, 367 | Patient | Soft empty hand control | None | Before contact |   |   | S-26 | 2025-10-07 | Closed |
| RTR-25-126 | 2025-09-30 | 17:08 | 25-042519 | ASLT | BH-4 | 362, 393 | Visitor | Soft empty hand; handcuffs | None | Before contact |   |   | S-26 | 2025-10-03 | Closed |
| RTR-25-127 | 2025-10-10 | 22:25 | 25-042980 | EDET | ED-BH | 351, 368 | Patient | Soft empty hand control | None | Before contact |   |   | S-21 | 2025-10-13 | Closed |
| RTR-25-128 | 2025-10-12 | 09:18 | 25-043045 | TRSP | LOB-M | 372, 373, 377 | Visitor | Soft empty hand; handcuffs | Minor, subject | After contact | 55 |   | S-22 | 2025-10-21 | Closed |
| RTR-25-129 | 2025-10-17 | 12:27 | 25-043305 | TRSP | LOB-M | 334, 358 | Patient | Soft empty hand control | None | Before contact |   |   | S-22 | 2025-10-26 | Closed |
| RTR-25-130 | 2025-10-20 | 12:27 | 25-043437 | DIST | CAF-1 | 328, 385 | Trespasser | CEW display only | Minor, officer | Before contact |   |   | S-22 | 2025-11-08 | Closed |
| RTR-25-131 | 2025-10-22 | 03:52 | 25-043530 | PTSB | ED-BH | 371, 394 | Patient | Soft empty hand control | Minor, officer | Before contact |   |   | S-24 | 2025-10-29 | Closed |
| RTR-25-132 | 2025-11-03 | 10:00 | 25-044074 | PTSB | ED-BH | 369, 373 | Patient | Soft empty hand control | Minor, subject | Before contact |   |   | S-12 | 2025-11-26 | Closed |
| RTR-25-133 | 2025-11-04 | 18:04 | 25-044142 | PTSB | BH-4 | 312, 327 | Patient | Takedown | Minor, subject | After contact | 52 |   | S-14 | 2025-11-27 | Closed |
| RTR-25-134 | 2025-11-05 | 02:35 | 25-044160 | PTSB | ED-BH | 310, 347, 386 | Patient | Soft empty hand; handcuffs | None | After contact | 44 |   | S-12 | 2025-11-10 | Closed |
| RTR-25-135 | 2025-11-05 | 12:37 | 25-044173 | EDET | ED-BH | 338, 364 | Patient | Takedown | Minor, subject | Before contact |   |   | S-26 | 2025-11-15 | Closed |
| RTR-25-136 | 2025-11-07 | 21:11 | 25-044282 | DIST | LOB-M | 357, 393 | Trespasser | Soft empty hand control | None | Before contact |   |   | S-15 | 2025-11-18 | Closed |
| RTR-25-137 | 2025-11-12 | 03:45 | 25-044468 | PTSB | MS-5 | 328, 392 | Patient | Soft empty hand control | None | Before contact |   |   | S-15 | 2025-11-27 | Closed |
| RTR-25-138 | 2025-11-13 | 17:40 | 25-044534 | WARR | ED-1 | 338, 356 | Trespasser | Soft empty hand control | Minor, subject | Before contact |   |   | S-17 | 2025-11-23 | Closed |
| RTR-25-139 | 2025-11-16 | 03:11 | 25-044659 | PTSB | ED-1 | 310, 381 | Patient | Soft empty hand; handcuffs | None | Before contact |   |   | S-21 | 2025-11-19 | Closed |
| RTR-25-140 | 2025-11-18 | 02:41 | 25-044771 | PTSB | ED-BH | 348, 386 | Patient | Takedown | Serious, subject | Before contact |   |   | S-26 | 2025-12-08 | Closed |
| RTR-25-141 | 2025-11-18 | 13:45 | 25-044790 | TRSP | LOB-M | 331, 342 | Trespasser | Soft empty hand control | Minor, subject | No recording |   |   | S-14 | 2025-12-11 | Closed |
| RTR-25-142 | 2025-11-20 | 03:30 | 25-044875 | PTSB | ED-BH | 328, 379 | Patient | Soft empty hand; handcuffs | None | No recording |   |   | S-19 | 2025-12-16 | Closed |
| RTR-25-143 | 2025-11-24 | 17:10 | 25-045088 | DIST | LOB-M | 345, 386 | Trespasser | CEW display only | None | Before contact |   |   | S-24 | 2025-11-28 | Closed |
| RTR-25-144 | 2025-12-04 | 23:37 | 25-045591 | PTSB | BH-4 | 334, 382 | Patient | Soft empty hand; handcuffs | Minor, subject | After contact | 57 |   | S-24 | 2025-12-20 | Closed |
| RTR-25-145 | 2025-12-06 | 14:49 | 25-045675 | EDET | ED-1 | 301, 385 | Patient | Soft empty hand control | None | Before contact |   |   | S-14 | 2025-12-11 | Closed |
| RTR-25-146 | 2025-12-12 | 21:53 | 25-045985 | TRSP | LOB-M | 348, 394 | Visitor | Soft empty hand control | None | Before contact |   |   | S-14 | 2025-12-16 | Closed |
| RTR-25-147 | 2025-12-13 | 03:50 | 25-045996 | PTSB | ED-BH | 347, 357 | Patient | CEW display only | None | Before contact |   |   | S-17 | 2025-12-17 | Closed |
| RTR-25-148 | 2025-12-16 | 18:45 | 25-046176 | EDET | ED-1 | 323, 369, 384 | Patient | Soft empty hand; handcuffs | None | After contact | 91 |   | S-21 | 2026-01-03 | Closed |
| RTR-25-149 | 2025-12-17 | 10:14 | 25-046205 | PTSB | ED-1 | 358, 394 | Patient | Soft empty hand; handcuffs | None | Before contact |   |   | S-22 | 2025-12-20 | Closed |
| RTR-25-150 | 2025-12-20 | 21:09 | 25-046386 | PTSB | BH-4 | 358, 394 | Patient | Soft empty hand; handcuffs | Minor, subject | Before contact |   |   | S-26 | 2026-01-07 | Closed |
| RTR-25-151 | 2025-12-24 | 08:03 | 25-046561 | DIST | RC-1 | 301, 369, 375 | Trespasser | Soft empty hand; handcuffs | Minor, subject | Before contact |   |   | S-15 | 2026-01-12 | Closed |
| RTR-25-152 | 2025-12-24 | 22:11 | 25-046598 | TRSP | LOB-M | 323, 371 | Visitor | Soft empty hand; handcuffs | None | After contact | 109 |   | S-12 | 2026-01-17 | Closed |
| RTR-25-153 | 2025-12-24 | 22:12 | 25-046600 | PTSB | ED-BH | 359, 372 | Patient | CEW display only | Minor, staff | No recording |   |   | S-14 | 2025-12-27 | Closed |
| RTR-25-154 | 2025-12-31 | 11:15 | 25-046901 | DIST | CL-A | 307, 348 | Visitor | Hard empty hand | Minor, subject | Before contact |   |   | S-24 | 2026-01-23 | Closed |
| RTR-26-001 | 2026-01-03 | 18:46 | 26-000114 | DIST | ED-BH | 328, 338 | Patient | Soft empty hand control | Minor, subject | Before contact |   |   | S-22 | 2026-01-10 | Closed |
| RTR-26-002 | 2026-01-07 | 00:01 | 26-000286 | PTSB | ED-BH | 362, 374 | Patient | Takedown | Minor, staff | After contact | 81 |   | S-26 | 2026-01-12 | Closed |
| RTR-26-003 | 2026-01-10 | 12:55 | 26-000464 | DIST | CAF-1 | 351, 374, 392 | Visitor | CEW display only | None | After contact | 47 |   | S-26 | 2026-01-13 | Closed |
| RTR-26-004 | 2026-01-12 | 14:45 | 26-000550 | PTSB | RC-1 | 354, 358 | Patient | Hard empty hand | Minor, subject | No recording |   |   | S-14 | 2026-01-26 | Closed |
| RTR-26-005 | 2026-01-14 | 11:43 | 26-000629 | TRSP | ED-1 | 354, 374 | Trespasser | Soft empty hand control | Minor, officer | Before contact |   |   | S-19 | 2026-01-22 | Closed |
| RTR-26-006 | 2026-01-26 | 21:25 | 26-001150 | PTSB | MS-5 | 328, 392 | Patient | Soft empty hand; handcuffs | Minor, subject | Before contact |   |   | S-22 | 2026-02-20 | Closed |
| RTR-26-007 | 2026-01-28 | 14:24 | 26-001207 | EDET | ED-1 | 327, 354, 382 | Patient | Soft empty hand control | None | Before contact |   |   | S-17 | 2026-02-10 | Closed |
| RTR-26-008 | 2026-01-29 | 19:14 | 26-001275 | DIST | LOB-M | 327, 373 | Trespasser | Soft empty hand control | None | Before contact |   |   | S-14 | 2026-02-20 | Closed |
| RTR-26-009 | 2026-01-31 | 16:58 | 26-001368 | EDET | ED-BH | 327, 386 | Patient | Soft empty hand control | None | Before contact |   |   | S-15 | 2026-02-11 | Closed |
| RTR-26-010 | 2026-02-02 | 19:45 | 26-001461 | PTSB | BH-4 | 335, 362, 386 | Patient | Soft empty hand control | Minor, subject | After contact | 102 |   | S-21 | 2026-02-10 | Closed |
| RTR-26-011 | 2026-02-09 | 19:52 | 26-001779 | TRSP | ED-1 | 335, 387 | Visitor | Soft empty hand control | None | After contact | 26 | IA-26-009 | S-19 | 2026-03-07 | Closed |
| RTR-26-012 | 2026-02-11 | 18:45 | 26-001889 | PTSB | ED-1 | 385, 393 | Patient | Soft empty hand control | None | After contact | 117 |   | S-26 | 2026-02-19 | Closed |
| RTR-26-013 | 2026-02-13 | 01:00 | 26-001960 | PTSB | ED-1 | 367, 381 | Patient | Soft empty hand; handcuffs | None | Before contact |   |   | S-15 | 2026-02-25 | Closed |
| RTR-26-014 | 2026-02-15 | 11:53 | 26-002103 | PTSB | ED-1 | 323, 372 | Patient | Soft empty hand control | Minor, subject | After contact | 29 |   | S-19 | 2026-02-23 | Closed |
| RTR-26-015 | 2026-02-18 | 23:44 | 26-002270 | DIST | LOB-M | 312, 357 | Patient | Soft empty hand; handcuffs | None | Before contact |   |   | S-19 | 2026-03-09 | Closed |
| RTR-26-016 | 2026-02-20 | 03:15 | 26-002321 | PTSB | ED-1 | 335, 368 | Patient | Soft empty hand; handcuffs | None | No recording |   |   | S-21 | 2026-03-01 | Closed |
| RTR-26-017 | 2026-02-27 | 09:02 | 26-002627 | PTSB | ED-1 | 367, 369 | Patient | Soft empty hand control | Minor, officer | After contact | 48 |   | S-17 | 2026-03-11 | Closed |
| RTR-26-018 | 2026-03-01 | 13:07 | 26-002734 | PTSB | BH-4 | 337, 339 | Patient | Soft empty hand control | Minor, subject | After contact | 203 |   | S-21 | 2026-03-25 | Closed |
| RTR-26-019 | 2026-03-11 | 07:47 | 26-003161 | PTSB | BH-4 | 342, 354 | Patient | CEW deployment | None | After contact | 27 |   | S-14 | 2026-03-25 | Closed |
| RTR-26-020 | 2026-03-16 | 17:22 | 26-003367 | TRSP | LOB-M | 371, 387 | Visitor | Takedown | Minor, subject | Before contact |   |   | S-14 | 2026-04-08 | Closed |
| RTR-26-021 | 2026-04-09 | 05:33 | 26-004419 | PTSB | ED-BH | 335, 365 | Patient | Hard empty hand | Minor, officer | After contact | 14 |   | S-17 | 2026-04-13 | Closed |
| RTR-26-022 | 2026-04-14 | 13:28 | 26-004666 | DIST | ED-1 | 384, 385 | Visitor | CEW display only | None | Before contact |   |   | S-21 | 2026-05-01 | Closed |
| RTR-26-023 | 2026-05-09 | 18:53 | 26-005769 | DIST | ED-1 | 373, 384 | Visitor | CEW display only | None | Before contact |   |   | S-15 | 2026-05-14 | Closed |

… (33 more rows in the original file)

**Sheet: IA Cases**

| IA No. | Complaint received | Source | Event date | CAD No. | RTR No. | Allegation | Assigned to | Status | Closed | Finding | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IA-25-041 | 2025-10-14 | Patient family | 2025-10-07 | 25-042818 |   | Discourtesy | S-19 | Closed | 2025-11-20 | Not sustained |   |
| IA-25-047 | 2025-12-09 | Visitor | 2025-12-03 | 25-045525 |   | Improper trespass warning | S-19 | Closed | 2026-01-16 | Exonerated |   |
| IA-26-003 | 2026-01-26 | Employee | 2026-01-22 | 26-000957 |   | Discourtesy | S-22 | Closed | 2026-02-18 | Not sustained |   |
| IA-26-009 | 2026-02-12 | Visitor | 2026-02-09 | 26-001779 | RTR-26-011 | Unnecessary force; camera turned off | S-19 | Closed | 2026-04-30 | Not sustained | See incident review 26-02. |
| IA-26-014 | 2026-03-16 | Employee | 2026-03-11 | 26-003162 |   | Citation issued in error | S-22 | Closed | 2026-03-27 | Exonerated |   |
| IA-26-021 | 2026-05-20 | Patient | 2026-05-16 | 26-006089 |   | Failure to act | S-19 | Closed | 2026-07-08 | Unfounded |   |
| IA-26-028 | 2026-07-15 | Patient | 2026-07-02 | 26-008184 | RTR-26-034 | Excessive force | S-19 | Open |   |   | Complainant interviewed 8/6. Officer statements not yet taken. |
| IA-26-030 | 2026-08-03 | Employee | 2026-07-28 | 26-009389 |   | Discourtesy | S-22 | Open |   |   | Video pulled and held 8/4. |
| IA-26-031 | 2026-08-24 | Patient's mother | 2026-06-21 | 26-007723 |   | Officers held patient down, no report made | S-19 | Open |   |   | Assigned 9/2. Intake only so far. |
| IA-26-033 | 2026-09-02 | Visitor | 2026-06-10 | 26-007184 |   | Racial remark; pushed complainant toward bus stop | S-22 | Open |   |   | Assigned 9/9. Intake only so far. |

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| Call type | PTSB | Patient standby / clinical assist |
| Call type | PTCU | In-custody patient watch |
| Call type | DIST | Disturbance |
| Call type | TRSP | Trespass |
| Call type | EDET | Emergency detention |
| Call type | ASLT | Assault |
| Call type | THFT | Theft |
| Call type | WARR | Warrant |
| Call type | PARK | Parking or traffic |
| Call type | INFO | Citizen contact, information |
| Call type | ESCT | Escort |
| Call type | ALRM | Alarm |
| Call type | TEST | Equipment check |
| Clear code | NPA | Cleared, no police action |
| Clear code | WRN | Warning issued |
| Clear code | RPT | Offense or incident report |
| Clear code | CIT | Citation |
| Clear code | EDT | Emergency detention completed |
| Clear code | ARR | Arrest |
| BWC status | Before contact | Camera recording before first hands-on contact |
| BWC status | After contact | Camera turned on after first hands-on contact |
| BWC status | No recording | No officer on the call recorded |

## bwc\_recordings\_export\_2025-09\_2026-08.csv

[Open the file](inputs/bwc_recordings_export_2025-09_2026-08.csv) · CSV table, 1.4 MB

| recording\_id | officer\_badge | start\_local | duration\_min | size\_mb | cad\_no | call\_type | clear\_code | unit\_code | category | hold | status | purge\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RD0618402 | 312 | 2025-09-01 00:58 | 3.1 | 105.5 | 25-041201 | ESCT | NPA | ADM-7 | General Contact | N | Purged | 2025-11-30 |
| RD0618403 | 392 | 2025-09-01 01:45 | 3.4 | 104.1 | 25-041203 | ESCT | NPA | PKG-B | General Contact | N | Purged | 2025-11-30 |
| RD0618404 | 393 | 2025-09-01 08:44 | 12.5 | 432.5 | 25-041205 | THFT | RPT | PHR-B | Criminal Case | N | Active | 2027-09-01 |
| RD0618405 | 327 | 2025-09-01 08:45 | 60.3 | 1899.4 | 25-041207 | PTSB | NPA | BH-4 | Pt Assist/Stby | N | Purged | 2025-11-30 |
| RD0618407 | 381 | 2025-09-01 08:48 | 46.2 | 1516.1 | 25-041205 | THFT | RPT | PHR-B | Criminal Case | N | Active | 2027-09-01 |
| RD0618408 | 347 | 2025-09-01 08:49 | 65.0 | 2016.5 | 25-041207 | PTSB | NPA | BH-4 | Pt Assist/Stby | N | Purged | 2025-11-30 |
| RD0618410 | 367 | 2025-09-01 11:13 | 63.1 | 2064.7 | 25-041208 | PTSB | NPA | ICU-2 | Pt Assist/Stby | N | Purged | 2025-11-30 |
| RD0618411 | 372 | 2025-09-01 11:39 | 107.6 | 3472.5 | 25-041209 | PTSB | NPA | ED-BH | Uncategorized | N | Purged | 2025-11-30 |
| RD0618412 | 301 | 2025-09-01 11:42 | 161.2 | 5362.3 | 25-041209 | PTSB | NPA | ED-BH | Pt Assist/Stby | N | Purged | 2025-11-30 |
| RD0618413 | 307 | 2025-09-01 13:03 | 8.2 | 276.0 | 25-041211 | PARK | WRN | EXT-1 | Parking/Traffic | N | Purged | 2025-11-30 |
| RD0618414 | 301 | 2025-09-01 13:28 | 5.1 | 149.0 | 25-041212 | INFO | NPA | ED-1 | General Contact | N | Purged | 2025-11-30 |
| RD0618416 | 392 | 2025-09-01 13:40 | 6.1 | 190.0 | 25-041213 | PARK | CIT | PKG-A | Uncategorized | N | Purged | 2025-11-30 |
| RD0618417 | 328 | 2025-09-01 14:31 | 9.2 | 291.1 | 25-041214 | PTSB | WRN | BH-4 | Pt Assist/Stby | N | Purged | 2025-11-30 |
| RD0618418 | 339 | 2025-09-01 14:33 | 42.4 | 1423.2 | 25-041214 | PTSB | WRN | BH-4 | Pt Assist/Stby | N | Purged | 2025-11-30 |
| RD0618419 | 335 | 2025-09-01 15:37 | 13.7 | 436.5 | 25-041217 | ALRM | NPA | ADM-7 | General Contact | N | Purged | 2025-11-30 |
| RD0618421 | 362 | 2025-09-01 16:24 | 6.0 | 200.3 | 25-041219 | DIST | ARR | LOB-M | Criminal Case | N | Active | 2027-09-01 |
| RD0618422 | 373 | 2025-09-01 16:26 | 9.5 | 301.9 | 25-041219 | DIST | ARR | LOB-M | Criminal Case | N | Active | 2027-09-01 |
| RD0618423 | 357 | 2025-09-01 16:28 | 18.8 | 601.5 | 25-041219 | DIST | ARR | LOB-M | Criminal Case | N | Active | 2027-09-01 |
| RD0618425 | 387 | 2025-09-01 17:40 | 4.2 | 131.8 | 25-041220 | INFO | NPA | LOB-M | General Contact | N | Purged | 2025-11-30 |
| RD0618427 | 375 | 2025-09-01 19:03 | 15.8 | 516.4 | 25-041222 | INFO | NPA | ED-1 | General Contact | N | Purged | 2025-11-30 |
| RD0618428 | 372 | 2025-09-01 19:19 | 31.9 | 1004.5 | 25-041224 | DIST | WRN | LOB-M | Uncategorized | N | Purged | 2025-11-30 |
| RD0618429 | 371 | 2025-09-01 19:21 | 12.8 | 434.1 | 25-041224 | DIST | WRN | LOB-M | General Contact | N | Purged | 2025-11-30 |
| RD0618430 | 382 | 2025-09-01 19:40 | 39.8 | 1172.4 | 25-041225 | EDET | EDT | RC-1 | Emergency Detention | N | Purged | 2026-02-28 |
| RD0618431 | 359 | 2025-09-01 19:44 | 30.8 | 1001.0 | 25-041225 | EDET | EDT | RC-1 | Emergency Detention | N | Purged | 2026-02-28 |
| RD0618432 | 379 | 2025-09-01 20:22 | 3.9 | 122.1 | 25-041226 | ESCT | NPA | PHR-B | General Contact | N | Purged | 2025-11-30 |
| RD0618433 | 332 | 2025-09-01 20:45 | 21.2 | 658.2 | 25-041227 | DIST | WRN | CL-B | Uncategorized | N | Purged | 2025-11-30 |
| RD0618434 | 342 | 2025-09-01 20:48 | 12.1 | 390.9 | 25-041230 | INFO | NPA | LOB-M | General Contact | N | Purged | 2025-11-30 |
| RD0618435 | 328 | 2025-09-01 21:38 | 56.6 | 1786.8 | 25-041231 | PTSB | NPA | MS-6 | Pt Assist/Stby | N | Purged | 2025-11-30 |
| RD0618436 | 375 | 2025-09-01 21:38 | 103.0 | 3419.5 | 25-041231 | PTSB | NPA | MS-6 | Pt Assist/Stby | N | Purged | 2025-11-30 |
| RD0618437 | 362 | 2025-09-01 21:48 | 7.5 | 233.8 | 25-041233 | INFO | NPA | ED-1 | Uncategorized | N | Purged | 2025-11-30 |
| RD0618438 | 362 | 2025-09-01 21:53 | 12.0 | 404.8 | 25-041235 | TRSP | WRN | PKG-A | General Contact | N | Purged | 2025-11-30 |
| RD0618439 | 382 | 2025-09-02 01:08 | 3.4 | 106.3 | 25-041236 | PARK | WRN | PKG-B | Parking/Traffic | N | Purged | 2025-12-01 |
| RD0618440 | 357 | 2025-09-02 01:42 | 13.3 | 411.1 | 25-041237 | PARK | NPA | PKG-A | Parking/Traffic | N | Purged | 2025-12-01 |
| RD0618442 | 327 | 2025-09-02 01:51 | 4.6 | 148.6 | 25-041238 | TRSP | NPA | PKG-A | General Contact | N | Purged | 2025-12-01 |
| RD0618443 | 357 | 2025-09-02 01:51 | 11.5 | 353.9 | 25-041238 | TRSP | NPA | PKG-A | General Contact | N | Purged | 2025-12-01 |
| RD0618444 | 362 | 2025-09-02 03:55 | 4.7 | 154.6 | 25-041240 | ESCT | NPA | ADM-7 | Uncategorized | N | Purged | 2025-12-01 |
| RD0618445 | 357 | 2025-09-02 05:48 | 24.9 | 820.2 | 25-041243 | DIST | ARR | ED-BH | Criminal Case | N | Active | 2027-09-02 |
| RD0618446 | 388 | 2025-09-02 07:57 | 81.8 | 2572.2 | 25-041244 | PTSB | NPA | ED-1 | Pt Assist/Stby | N | Purged | 2025-12-01 |
| RD0618447 | 332 | 2025-09-02 08:00 | 87.0 | 2811.5 | 25-041244 | PTSB | NPA | ED-1 | Pt Assist/Stby | N | Purged | 2025-12-01 |
| RD0618448 | 380 | 2025-09-02 08:02 | 56.0 | 1795.8 | 25-041247 | EDET | EDT | ED-1 | Emergency Detention | N | Purged | 2026-03-01 |
| RD0618449 | 377 | 2025-09-02 08:03 | 17.7 | 575.9 | 25-041247 | EDET | EDT | ED-1 | Emergency Detention | N | Purged | 2026-03-01 |
| RD0618450 | 387 | 2025-09-02 09:28 | 2.5 | 74.1 | 25-041248 | PARK | WRN | PKG-A | Parking/Traffic | N | Purged | 2025-12-01 |
| RD0618452 | 307 | 2025-09-02 11:19 | 4.8 | 144.5 | 25-041249 | PARK | WRN | PKG-A | Parking/Traffic | N | Purged | 2025-12-01 |
| RD0618453 | 365 | 2025-09-02 11:50 | 10.2 | 307.1 | 25-041251 | TRSP | WRN | LOB-M | General Contact | N | Purged | 2025-12-01 |
| RD0618454 | 307 | 2025-09-02 12:25 | 7.2 | 221.1 | 25-041253 | PARK | NPA | PKG-B | Parking/Traffic | N | Purged | 2025-12-01 |
| RD0618455 | 385 | 2025-09-02 12:32 | 2.0 | 61.5 | 25-041254 | INFO | NPA | LOB-M | General Contact | N | Purged | 2025-12-01 |
| RD0618456 | 329 | 2025-09-02 13:43 | 11.1 | 343.3 | 25-041257 | PARK | WRN | PKG-B | Parking/Traffic | N | Purged | 2025-12-01 |
| RD0618457 | 354 | 2025-09-02 13:48 | 44.5 | 1519.3 | 25-041260 | PTSB | NPA | ED-1 | Pt Assist/Stby | N | Purged | 2025-12-01 |
| RD0618458 | 312 | 2025-09-02 13:49 | 41.3 | 1329.4 | 25-041260 | PTSB | NPA | ED-1 | Uncategorized | N | Purged | 2025-12-01 |
| RD0618459 | 355 | 2025-09-02 13:49 | 68.9 | 2203.5 | 25-041260 | PTSB | NPA | ED-1 | Pt Assist/Stby | N | Purged | 2025-12-01 |
| RD0618460 | 388 | 2025-09-02 14:06 | 161.5 | 4909.4 | 25-041261 | PTSB | RPT | BH-4 | Criminal Case | N | Active | 2027-09-02 |
| RD0618461 | 334 | 2025-09-02 14:27 | 100.6 | 3162.7 | 25-041262 | PTSB | NPA | ED-1 | Uncategorized | N | Purged | 2025-12-01 |
| RD0618463 | 335 | 2025-09-02 16:47 | 5.5 | 184.8 | 25-041263 | INFO | NPA | EXT-1 | Uncategorized | N | Purged | 2025-12-01 |
| RD0618464 | 335 | 2025-09-02 17:10 | 3.4 | 100.4 | 25-041264 | PARK | NPA | EXT-1 | Parking/Traffic | N | Purged | 2025-12-01 |
| RD0618466 | 354 | 2025-09-02 17:20 | 9.5 | 296.5 | 25-041266 | PARK | CIT | PKG-B | Citation | N | Purged | 2026-03-01 |
| RD0618467 | 327 | 2025-09-02 17:56 | 20.5 | 639.5 | 25-041268 | DIST | WRN | ED-BH | General Contact | N | Purged | 2025-12-01 |
| RD0618469 | 351 | 2025-09-02 18:00 | 11.7 | 365.7 | 25-041268 | DIST | WRN | ED-BH | General Contact | N | Purged | 2025-12-01 |
| RD0618471 | 356 | 2025-09-02 18:21 | 14.8 | 455.8 | 25-041269 | INFO | NPA | LOB-M | General Contact | N | Purged | 2025-12-01 |
| RD0618473 | 356 | 2025-09-02 18:32 | 10.8 | 338.2 | 25-041271 | INFO | NPA | LOB-M | General Contact | N | Purged | 2025-12-01 |

… (13,986 more rows in the original file)

## location\_codes.csv

[Open the file](inputs/location_codes.csv) · CSV table, 2 KB

| unit\_code | unit\_name | campus | area\_class |
|---|---|---|---|
| ED-1 | Emergency Department, main | Central | Clinical - patient care |
| ED-BH | Emergency Department, behavioral health pod | Central | Clinical - patient care |
| BH-4 | Behavioral health inpatient, 4 West | Central | Clinical - patient care |
| BH-4G | Behavioral health group and therapy rooms, 4 West | Central | Clinical - restricted |
| ICU-2 | Intensive care, 2nd floor | Central | Clinical - patient care |
| MS-5 | Medical-surgical, 5th floor | Central | Clinical - patient care |
| MS-6 | Medical-surgical, 6th floor | Central | Clinical - patient care |
| LD-3 | Labor and delivery, 3rd floor | Central | Clinical - restricted |
| NICU-3 | Neonatal intensive care and lactation rooms | Central | Clinical - restricted |
| OR-2 | Operating and procedure rooms | Central | Clinical - restricted |
| SX-1 | Forensic nurse examination suite | Central | Clinical - restricted |
| RC-1 | Recovery Clinic (substance use disorder program) | Central | Clinical - restricted |
| DEC-1 | Decontamination showers, ambulance bay | Central | Clinical - restricted |
| CL-A | Outpatient clinics, Tower A | Central | Clinical - patient care |
| CL-B | Outpatient clinics, Tower B | Central | Clinical - patient care |
| LOB-M | Main lobby and information desk | Central | Public |
| CAF-1 | Cafeteria and vending | Central | Public |
| CHP-1 | Chapel and family consult rooms | Central | Public - sensitive |
| ADM-7 | Administrative offices, 7th floor | Central | Support |
| PHR-B | Pharmacy, basement | Central | Support |
| DOC-B | Loading dock | Central | Support |
| PKG-A | Parking garage A | Central | Exterior |
| PKG-B | Parking garage B | Central | Exterior |
| EXT-1 | Campus grounds and bus stop | Central | Exterior |
| SC-TBD | South Campus units, codes to be assigned before opening | South |   |
