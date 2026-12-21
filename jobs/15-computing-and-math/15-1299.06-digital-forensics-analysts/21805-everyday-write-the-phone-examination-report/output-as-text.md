# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EFE-26-0417-DE1\_Technical\_Summary.docx

[Open the file](output/EFE-26-0417-DE1_Technical_Summary.docx) · Word document, 137 KB

**Technical Summary of Findings**

| Report no.         | EFE-26-0417-DE1                                                                                                                                                          |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Date               | July 16, 2026                                                                                                                                                            |
| Client             | Harker Dunmore PLLC, for Tri-Basin Freight Lines, LLC                                                                                                                    |
| Matter             | Tri-Basin Freight Lines, LLC / Jorge Griffin. Collision of June 9, 2026, I-80 eastbound, Salt Lake County. Overland Mutual claim OMC-26-00871; UHP incident 26-0609-1187 |
| Evidence item      | E-01: Apple iPhone 13 belonging to Jorge Griffin, serial H7Q4X9M2LK                                                                                                      |
| Examined by        | Matthew Thompson                                                                                                                                                         |
| Report prepared by | Wei Watkins                                                                                                                                                              |
| Technical review   | Melissa Greene. Review pending                                                                                                                                           |

#### 1. Summary of findings

**About three minutes before the impact, someone used the phone by hand to open and answer a text message and open the podcast app, then locked it. Seven seconds before the impact, an incoming text message lit the screen, and the screen was still lit at impact. From the time it was locked through the impact, the phone recorded no one using it.**

Times are Mountain Daylight Time, June 9, 2026. The impact was at 2:52:36 p.m., give or take one second, from the truck’s dash camera.

1.  **Use in the ten minutes before impact.** One use. From 2:48:52 to 2:49:38 p.m. (46 seconds) the phone was unlocked, a text message from a private individual (“Contact A”) was opened, a reply was sent, and the podcast app was opened. This was done by hand, while the phone was moving at highway speed. There was no call in those ten minutes. A podcast played through the truck’s Bluetooth throughout, which needs no handling.

2.  **At the moment of impact.** The phone was locked with its screen lit. The screen had been dark until 2:52:29, when a text message arrived from Contact A and lit it for ten seconds. No app was open and no call was in progress. The podcast was playing. That message was not opened until 2:59:02, after the collision and the 911 call.

3.  **Last action by a user.** Locking the phone at 2:49:38 p.m., 2 minutes 58 seconds before impact, give or take one second.

4.  **Carrier records.** They agree with the phone to within one second. Between 2:20 and 3:10 p.m., the period we were asked to report, the phone shows six text messages and the carrier lists one. The other five traveled over the internet (iMessage), which the carrier does not itemize. The carrier also lists one missed call a second time, as it passed to voicemail.

5.  **Deletion or clock changes.** We found no sign of either between 2:20 and 3:10 p.m.

**What the phone cannot tell us.** It does not show who was handling it, whether anyone looked at the screen when it lit, or whether it was in its mount. The screen lit again at 2:52:43, seven seconds after impact. The phone does not record why.

#### 2. Request and scope

Ruth Robertson of Harker Dunmore PLLC asked us, by letter of June 10, 2026, to examine Mr. Griffin’s phone and answer five questions. Each is restated at the head of its part of Section 5. Her letter sets these limits, under the terms of Mr. Griffin’s consent, and this report follows them:

- **Time.** We report only activity from 2:20 to 3:10 p.m. on June 9, 2026 (the “window”), plus settings and conditions already in effect when it opened.

- **Content.** We report the type, direction, time and status of calls and messages. We do not report message text, email, photographs or media titles.

- **Names.** Tri-Basin’s dispatch line (ending 0142) is “Dispatch.” The one private individual in the window is “Contact A” (number ending 0187).

- **Subject.** Driver attention, reaction time and cause belong to the reconstruction by Thuy Contreras, P.E., and are not addressed here.

#### 3. Evidence examined

**The phone (E-01).** Apple iPhone 13, 128 GB, model A2482, serial H7Q4X9M2LK, IMEI 35 609211 418730 2, number ending 0158 on High Uinta Wireless, running iOS 18.7.1 (22H31). Mr. Thompson received it from Mr. Griffin at the Tri-Basin yard on June 11, 2026 at 10:40 a.m. It was powered on and locked, with a cracked upper left corner and working touch. Mr. Griffin supplied the passcode. He said that he is the only user, that the phone is normally in a dash mount and paired to the truck, and that he had deleted nothing since the collision.

**Custody.** The phone was put in airplane mode at 10:43 a.m. with Wi-Fi and Bluetooth off, and was in a shielded bag by 10:46. It has been held under seal since, opened only for the extraction on June 12 and a settings check on July 8. Each seal was intact when opened. It is now in Locker 14 under seal DE-55161.

**Other records.** (1) High Uinta Wireless call, text and data records, ref. HUW-SRC-2026-30418, produced and received July 2, 2026 under Mr. Griffin’s authorization. (2) Ms. Contreras’s memo of June 24, 2026, which gives the impact time. It comes from the dash camera’s GPS time stamp, not from the truck’s engine computer, whose clock she found to be 4 minutes 11 seconds slow.

#### 4. Examination

Mr. Thompson did the examination between June 11 and July 10, 2026. This report was written from his examination file. The steps were:

- **Extraction.** On June 12, with the phone unlocked at least once since start-up (“After First Unlock”) and in a shielded enclosure, he took a full file system and keychain extraction with Cellebrite Inseyets UFED 10.7. It ran from 8:41 to 10:26 a.m. with no errors and two warnings: three system cache files changed during the read and were re-read successfully, and the mail attachment store was skipped by his setting.

- **Integrity.** The SHA-256 value of the extraction file (EFE-26-0417_E01_FFS.zip, 71,846,305,792 bytes) matched after copying on June 12, before processing on June 15 and at close on July 10:

> 949b031205d9c16c7ccafed519e800b892f5e38b3b0c936101eb71917f81d703

- **Processing.** He used Cellebrite Inseyets PA 10.7 and iLEAPP 2.3.1. PA does not read every activity log on this iOS version, so the two tools were used for different records, as shown below.

- **Checks.** He opened the message and call databases directly in DB Browser for SQLite 3.13. All six messages and four calls in the window matched PA field for field. He compared 12 screen and lock records with the raw log data, and all matched iLEAPP. The logs cover the whole window with no gaps.

- **Bench test.** On June 25 he tested how a lab iPhone 13 on the same iOS version records an incoming message and being lifted (Section 5.2).

| **Record**                                                                                | **Source file on the phone**                                                                                                                                                                                                   | **Read with**  |
|-------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| Screen, lock state, app on screen, keyboard, notifications, now playing, Bluetooth, power | /private/var/mobile/Library/Biome/streams/restricted/ (Device.Display.Backlight, Device.ScreenLocked, App.InFocus, Text.InputSession, Notification.Usage, Media.NowPlaying, Device.Wireless.Bluetooth, Device.Power.PluggedIn) | iLEAPP         |
| Messages                                                                                  | /private/var/mobile/Library/SMS/sms.db                                                                                                                                                                                         | PA, DB Browser |
| Calls                                                                                     | /private/var/mobile/Library/CallHistoryDB/CallHistory.storedata                                                                                                                                                                | PA, DB Browser |
| Audio route                                                                               | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL                                                                                                                                  | PA             |
| Location and speed                                                                        | com.apple.routined/Cache.sqlite (ZRTCLLOCATIONMO)                                                                                                                                                                              | DB Browser     |

References in brackets are to item numbers (TL-) in Mr. Thompson’s timeline export of July 10, 2026, or to the named record. Exhibit A lists the events in order, with UTC times.

#### 5. Findings

##### 5.1 In the ten minutes before impact, was the phone being used, and was it by hand or hands-free?

(picture: Timeline from 2:42:36 to 2:53:12 p.m. The screen lit at 2:47:31 for an incoming message, from 2:48:52 to 2:49:38 during use by hand, at 2:52:29 for an incoming message, and at 2:52:43 for an unrecorded cause. Impact at 2:52:36 falls inside the third period.)

**Figure 1.** The ten minutes before impact and just after (p.m., June 9). Dark blue: use by hand. Amber: incoming message. Light gray: screen lit after impact, cause not recorded.

**What the data record**

| **Time (p.m.)**    | **Event**                                                                                                       | **Source**       |
|--------------------|-----------------------------------------------------------------------------------------------------------------|------------------|
| 2:47:31            | Text message (iMessage) arrives from Contact A. Screen lights, then goes dark at 2:47:41. Phone stays locked.   | TL-069 to TL-072 |
| 2:48:52 to 2:48:55 | Screen lights. Phone is unlocked (:53). The message notification is opened (:54). Message is marked read (:55). | TL-073 to TL-077 |
| 2:48:58 to 2:49:14 | Keyboard is up in Messages until 2:49:13. A reply to Contact A is sent at 2:49:14.                              | TL-078, TL-079   |
| 2:49:21 to 2:49:38 | Podcasts is on screen. The item playing changes at 2:49:28.                                                     | TL-080, TL-081   |
| 2:49:38            | Screen goes dark and phone locks.                                                                               | TL-082, TL-083   |
| 2:52:29            | Second text message (iMessage) arrives from Contact A (Section 5.2).                                            | TL-089 to TL-091 |

- Siri was turned on, but there is no Siri, CarPlay or dictation record for this period. The auto-lock setting was one minute.

- The phone’s location records show it moving at about 65 mph (28.5 to 29.1 meters per second) throughout the 46 seconds. \[Locations sheet, 20:48:52 to 20:49:38 UTC\]

- A podcast was playing to the truck’s Bluetooth from before the ten minutes began until after the impact. \[TL-044, TL-045, TL-095\]

- No other app was on screen. Facebook’s network entries in this period are background refresh, not a person using the app. \[TL-064, TL-065, TL-084\]

**What we conclude**

**The use from 2:48:52 to 2:49:38 was by hand.** Opening the notification, bringing up the keyboard, changing apps and locking the phone were steps at the phone itself, and nothing points to voice control. The lock was not a time-out: it came 17 seconds after Podcasts was opened, and the time-out was one minute.

Two details are less certain. The keyboard record does not show individual keys, and the keyboard has a dictation key, so we cannot exclude that the reply was spoken, although no dictation record was found. Using that key would still mean handling the phone. And the record of the podcast item changing does not itself say what changed it. We read it as part of the same use because the app was on screen.

**The podcast audio was hands-free.** It kept playing with no one touching the phone. The incoming message at 2:47:31 was not a use until it was opened at 2:48:54.

**Earlier call.** The only call in the window before the impact was outside the ten minutes. Dispatch called at 2:31:05, the call was answered at 2:31:12 and it ended at 2:35:24, 17 minutes before impact. The phone stayed locked and the sound went through the truck’s Bluetooth, so the conversation was hands-free. The phone does not record whether the call was answered with the steering wheel button or on the phone’s screen. \[TL-031 to TL-036; call record 2207\]

##### 5.2 What was the phone doing at impact and in the 60 seconds before it?

**What the data record**

|                | **2:51:36 to 2:52:28**      | **2:52:29 through impact (2:52:36)**                           | **Source**                         |
|----------------|-----------------------------|----------------------------------------------------------------|------------------------------------|
| **Screen**     | Dark                        | **Lit.** Went dark at 2:52:39                                  | TL-082, TL-089, TL-092             |
| **Lock state** | Locked                      | Locked                                                         | TL-083; next change TL-100         |
| **Open app**   | None                        | None                                                           | No entry between TL-080 and TL-101 |
| **Calls**      | None                        | None                                                           | Call records 2207, 2208            |
| **Messages**   | None                        | One incoming text message (iMessage) from Contact A at 2:52:29 | TL-090, TL-091                     |
| **Audio**      | Podcast, to truck Bluetooth | Podcast, to truck Bluetooth                                    | TL-045, TL-081, TL-095             |

- From 2:52:29 through impact there is no unlock, no app on screen, no keyboard use, and no notification opened or dismissed. The message was marked read at 2:59:02. \[TL-120\]

- The phone was set to show notifications on the lock screen but to hide message text until unlocked. Driving Focus, which can silence notifications while driving, was not set up.

- The message that arrived at 2:47:31, and one at 2:41:50, left the same pattern: screen on in the same second, off ten seconds later. \[TL-058 to TL-062, TL-069 to TL-072\]

- In the bench test, five of five messages sent to a locked phone lying untouched lit its screen in the same second, and it went dark at ten seconds.

- At 2:52:43 the screen lit again for ten seconds. No message or other notification came with it and the phone stayed locked. Raise to Wake, which lights the screen when the phone is lifted, was on. Location records show the phone had stopped moving at 2:52:42. \[TL-093, TL-094; Locations sheet\]

**What we conclude**

**The arriving message lit the screen at 2:52:29, not a person.** The phone records no one operating it from then through impact. The screen was lit at impact anywhere within the one-second tolerance (2:52:35 to 2:52:37). The phone does not record whether anyone saw it.

**The second lighting, at 2:52:43, came after the impact and its cause is unknown.** In the bench test, lifting a locked phone left the same record three times out of three. That makes lifting a possible cause, not an established one. Other causes were not tested.

##### 5.3 What was the last recorded action by a user before impact, and how long before?

**What the data record**

The phone was locked at 2:49:38 p.m. \[TL-083\] Nothing recorded between then and the impact needs a person: the entries are background network, battery and cell tower activity, and the incoming message with the screen it lit. \[TL-084 to TL-092\] After the impact, the next entry that needs a person is the unlock at 2:53:49, followed by the 911 call at 2:53:58. \[TL-100, TL-103\]

**What we conclude**

**The last recorded user action was locking the phone, 2 minutes 58 seconds before impact, give or take one second.** Handling that leaves no record, such as picking up a locked phone without waking it, would not appear.

##### 5.4 Do the carrier’s call and text records agree with the phone?

**What the data record**

| **Event**                              | **Phone (p.m.)**                                                              | **Carrier (p.m.)**       | **Difference**              |
|----------------------------------------|-------------------------------------------------------------------------------|--------------------------|-----------------------------|
| Incoming call, Dispatch, answered      | 2:31:05, 252 s (2207)                                                         | 2:31:04, 252 s (rec. 25) | 1 s in start                |
| Incoming SMS, automated sender         | 2:41:50 (48211)                                                               | 2:41:49 (rec. 27)        | 1 s                         |
| Outgoing call, 911                     | 2:53:58, 273 s (2208)                                                         | 2:53:59, 274 s (rec. 28) | 1 s in start, 1 s in length |
| Incoming call, Contact A, not answered | 2:56:10 (2209)                                                                | 2:56:09 (rec. 30)        | 1 s                         |
| Same call passing to voicemail         | Not listed separately                                                         | 2:56:37, 11 s (rec. 31)  | Carrier only                |
| Outgoing call, Dispatch, answered      | 3:00:12, 401 s (2210)                                                         | 3:00:13, 401 s (rec. 32) | 1 s in start                |
| Five iMessages with Contact A          | 2:47:31 in, 2:49:14 out, 2:52:29 in, 2:59:27 out, 3:02:05 in (48212 to 48216) | Not listed               | Phone only                  |

**What we conclude**

**The records agree.** Every call and SMS in the window appears in both. The differences are:

- **One second.** The carrier’s network and the phone keep time separately and log slightly different moments. The phone is sometimes a second ahead and sometimes a second behind, which does not point to a clock error.

- **iMessages.** The carrier’s own notes say these travel as data and are not itemized. The two messages that matter most here, the reply at 2:49:14 and the incoming message at 2:52:29, therefore rest on the phone’s records alone. The carrier records neither confirm nor contradict them.

- **Voicemail.** The 2:56:37 entry is the carrier sending the missed call to voicemail. The phone logs one missed call.

- **Data sessions.** One carrier data session runs from 2:36:57 to 2:54:54 p.m., across the impact (rec. 26). The carrier states that these are usage sessions, not user actions. It is not evidence that someone was using the phone at impact.

##### 5.5 Is there any sign of deleted calls or messages, or of a change to the clock?

**What the data record**

- **Numbering.** The phone numbers messages and calls in order. Messages 48211 to 48216 and calls 2207 to 2210 fill the window with no number missing, and the records on either side (48210, 48217, 2206, 2211) are present.

- **Recovery.** Recently Deleted was empty. A search of the databases’ leftover space (write-ahead log and free pages) found no deleted message or call from the window.

- **Other apps.** WhatsApp and Facebook were installed. Neither was on screen in the window. There were no WhatsApp messages or calls and no FaceTime calls in the window.

- **Clock.** The phone was set to take its time automatically. Its time service shows no manual setting, and its system logs show no clock change on June 9. At collection on June 11 it matched time.gov with no visible offset.

**What we conclude**

**We found no sign that calls or messages from the window were deleted, or that the clock was changed.** A deleted call or message would normally leave a gap in the numbering, and there is none. The match with the carrier’s independent times on June 9 also supports the clock. The phone’s location records show it slowing sharply from 2:52:34 and stopping at 2:52:42, which fits Ms. Contreras’s timing. We treat that only as support, because those time stamps come from GPS rather than the phone’s clock.

#### 6. Limitations

- **Who.** The phone does not identify who handled it. There is no record of whether it was unlocked by face or passcode. Mr. Griffin says he is the only user. The dash camera faces forward only and recorded no cab sound.

- **Attention.** A lit screen shows that the screen was lit. It does not show that anyone looked at it, or that no one did.

- **Position.** No record shows whether the phone was in its mount, in a hand or elsewhere at any time. It was connected to power at impact \[TL-098\], which does not settle the point. That it is normally in the mount is Mr. Griffin’s statement, not a finding.

- **Timing.** The phone’s records are to the whole second and the impact time is good to one second. Intervals to impact carry that tolerance.

- **Single tool.** The app, keyboard and notification records were read with iLEAPP only. The check against raw data covered screen and lock records. The message database, read separately, agrees with them on when messages arrived, were opened and were sent.

- **Bench test.** It used one phone, five messages and three lifts, with the phone lying flat and still in a lab. It did not reproduce a moving truck or a collision.

- **Before collection.** The phone was not in our custody or cut off from the network until June 11, two days after the collision. The checks in Section 5.5 are what we rely on for that period. The numbering check covers the phone’s own messages and calls, not WhatsApp’s.

#### Signatures

[TABLE]

This report is based on the information available on its date. Eastbench will supplement it if further information is received.

#### Exhibit A. Timeline of device activity

June 9, 2026, 2:20 to 3:10 p.m. Local time is Mountain Daylight Time (UTC minus 6 hours). Blue rows: use by hand before impact. Red row: impact. This is a selection of events that bear on the findings. Background network, battery and cell tower entries are left out, as are items the reporting limits exclude. “Call” and “msg” numbers are database record numbers. Source files are listed in Section 4.

| **Local time** | **UTC**  | **Event**                                                                                                  | **Source record**           |
|----------------|----------|------------------------------------------------------------------------------------------------------------|-----------------------------|
| 2:20:00 p.m.   | 20:20:00 | Window opens. Phone is locked, screen dark, charging, connected to the truck’s Bluetooth, podcast playing. | Export, Report Info sheet   |
| 2:31:05 p.m.   | 20:31:05 | Incoming call, Dispatch. Screen lights until 2:31:20. Podcast pauses.                                      | TL-031 to TL-037; call 2207 |
| 2:31:12 p.m.   | 20:31:12 | Answered. Sound to truck Bluetooth. Phone locked.                                                          | TL-036; call 2207           |
| 2:35:24 p.m.   | 20:35:24 | Call ends (252 s). Screen lights until 2:35:30.                                                            | TL-032, TL-043, TL-046      |
| 2:35:26 p.m.   | 20:35:26 | Podcast resumes over truck Bluetooth.                                                                      | TL-044, TL-045              |
| 2:41:50 p.m.   | 20:41:50 | Incoming SMS, automated. Screen lit until 2:42:00.                                                         | TL-058 to TL-062; msg 48211 |
| 2:42:36 p.m.   | 20:42:36 | Ten minutes before impact.                                                                                 | Calculated                  |
| 2:47:31 p.m.   | 20:47:31 | Incoming iMessage, Contact A. Screen lit until 2:47:41. Phone locked.                                      | TL-069 to TL-072; msg 48212 |
| 2:48:52 p.m.   | 20:48:52 | Screen lights.                                                                                             | TL-073                      |
| 2:48:53 p.m.   | 20:48:53 | Phone is unlocked.                                                                                         | TL-074                      |
| 2:48:54 p.m.   | 20:48:54 | Message notification is opened. Messages on screen to 2:49:20.                                             | TL-075, TL-076              |
| 2:48:55 p.m.   | 20:48:55 | Message received at 2:47:31 is marked read.                                                                | TL-077                      |
| 2:48:58 p.m.   | 20:48:58 | Keyboard is up in Messages until 2:49:13.                                                                  | TL-078                      |
| 2:49:14 p.m.   | 20:49:14 | Outgoing iMessage to Contact A.                                                                            | TL-079; msg 48213           |
| 2:49:21 p.m.   | 20:49:21 | Podcasts is on screen until 2:49:38.                                                                       | TL-080                      |
| 2:49:28 p.m.   | 20:49:28 | Podcast item changes. Playing.                                                                             | TL-081                      |
| 2:49:38 p.m.   | 20:49:38 | Screen goes dark. Phone is locked. **Last recorded user action before impact.**                            | TL-082, TL-083              |
| 2:52:29 p.m.   | 20:52:29 | Incoming iMessage, Contact A. Screen lights. Phone locked.                                                 | TL-089 to TL-091; msg 48214 |
| 2:52:34 p.m.   | 20:52:34 | Phone’s recorded speed begins to fall sharply.                                                             | Locations sheet             |
| 2:52:36 p.m.   | 20:52:36 | **Impact** (plus or minus 1 second). Screen lit, phone locked, podcast playing.                            | Contreras memo, June 24     |
| 2:52:39 p.m.   | 20:52:39 | Screen goes dark.                                                                                          | TL-092                      |
| 2:52:42 p.m.   | 20:52:42 | Phone’s recorded speed reaches zero.                                                                       | Locations sheet             |
| 2:52:43 p.m.   | 20:52:43 | Screen lights until 2:52:53. No notification. Phone locked. Cause not recorded.                            | TL-093, TL-094              |
| 2:53:12 p.m.   | 20:53:12 | Truck Bluetooth disconnects. Podcast pauses. Cause not recorded.                                           | TL-095 to TL-097            |
| 2:53:45 p.m.   | 20:53:45 | Charging power disconnects.                                                                                | TL-098                      |
| 2:53:47 p.m.   | 20:53:47 | Screen lights. Phone is unlocked at 2:53:49.                                                               | TL-099, TL-100              |
| 2:53:58 p.m.   | 20:53:58 | Outgoing call to 911. Ends 2:58:31 (273 s).                                                                | TL-103, TL-104; call 2208   |
| 2:56:10 p.m.   | 20:56:10 | Incoming call, Contact A, not answered.                                                                    | TL-112; call 2209           |
| 2:58:58 p.m.   | 20:58:58 | Messages is on screen until 2:59:31.                                                                       | TL-119                      |
| 2:59:02 p.m.   | 20:59:02 | Message received at 2:52:29 is marked read.                                                                | TL-120; msg 48214           |
| 2:59:08 p.m.   | 20:59:08 | Keyboard is up in Messages until 2:59:26.                                                                  | TL-121                      |
| 2:59:27 p.m.   | 20:59:27 | Outgoing iMessage to Contact A.                                                                            | TL-122; msg 48215           |
| 2:59:35 p.m.   | 20:59:35 | Screen goes dark. Phone is locked.                                                                         | TL-123, TL-124              |
| 3:00:00 p.m.   | 21:00:00 | Screen lights. Phone is unlocked at 3:00:01.                                                               | TL-125, TL-126              |
| 3:00:12 p.m.   | 21:00:12 | Outgoing call to Dispatch. Ends 3:06:53 (401 s).                                                           | TL-128, TL-129; call 2210   |
| 3:02:05 p.m.   | 21:02:05 | Incoming iMessage, Contact A.                                                                              | TL-136, TL-137; msg 48216   |
| 3:07:03 p.m.   | 21:07:03 | Message received at 3:02:05 is marked read.                                                                | TL-149; msg 48216           |
