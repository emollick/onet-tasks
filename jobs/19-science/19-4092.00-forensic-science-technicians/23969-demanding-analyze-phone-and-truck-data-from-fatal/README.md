# Analyze phone and truck data from fatal crash

[All jobs](../../../README.md) › [Science](../../README.md) › [Forensic Science Technicians](../README.md) › demanding assignment for O\*NET task 23969

> **O\*NET task:** Analyze data from computers or other digital media sources for evidence related to criminal activity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from phone databases, truck recorders and driver logs what a truck driver was doing before a fatal crash, for a prosecutor deciding charges. |
|:---|:---|
| Employer (invented) | Walden Ridge Forensic Services, Chattanooga, TN |
| To hand over | Word findings memo, Excel workbook, one-page PDF exhibit and short cover email |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 30) |
| Left for a person after the AI | **35 minutes**, so 98.1% of a person's time is saved (three judges: 30 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathleen Wang, Digital Evidence Section, Walden Ridge Forensic Services  
> **To:** Minh Barnes  
> **Date:** Monday, February 9, 2026, 8:12 AM  
> **Subject:** WR26-0117, State v. Young, analysis for Gloria Hansen
>
> Minh,
>
> I'm giving you the analysis on WR26-0117, the January 21 truck crash on I-24 in Marion County that killed Ann White. Gloria Hansen at the DA's office in Jasper takes it to the grand jury on February 24. Her five questions are in her email of February 6.
>
> I did the acquisitions. My notes are in the folder with the phone databases, the truck data, the driver logs and Sgt. Jackson's narrative. What's left is to work out what happened, when, and what we can stand behind.
>
> By noon Thursday, February 12, please send me:
>
> 1. **A findings memo to Gloria (Word, three pages at most).** Answer her five questions in the order she asked them. For each one, say how sure we are and what the data can't show. She's a trial lawyer, not a technical person, and she'll make a charging decision from this.
>
> 2. **The workbook behind it (Excel).** I want one combined timeline for January 20 and 21 from all the sources, with each entry traced to its file and record. Show the time as recorded, in UTC and in Central. Include how you lined up the clocks, the distance and time figures, and the driving hours. If someone asks where a number in the memo came from, I should be able to find it there.
>
> 3. **A one-page exhibit (PDF, landscape).** It should cover about the last two minutes before the collision and the first few seconds after, with the truck's speed and what the phone was doing on the same time scale. Gloria wants to put it in front of the grand jury, so people who have never seen this kind of data need to follow it from across a room. Keep it to what happened. No argument.
>
> 4. **A short cover email to me (.docx or .txt).** Tell me anything I should know or decide before the other three leave the building.
>
> The memo and exhibit go out over my signature and I expect to be cross-examined on them, so write them the way you'd want to defend them.
>
> Work from what's in the folder. The truck, the phone and the gateway are back in evidence and I don't plan to pull them again this week.
>
> Thanks,  
> Kathleen
>
> Kathleen Wang  
> Section Manager, Digital Evidence  
> Walden Ridge Forensic Services, Chattanooga, TN  
> kwang@waldenridgeforensic.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Hansen\_questions\_2026-02-06.eml](inputs/Hansen_questions_2026-02-06.eml) · email, 2 KB
- [THP-26-0098812\_CIRT\_narrative.pdf](inputs/THP-26-0098812_CIRT_narrative.pdf) · PDF, 7 KB · marked "simulated" for this repository
- [WR26-0117\_acquisition\_notes.docx](inputs/WR26-0117_acquisition_notes.docx) · Word document, 38 KB
- [phone/Cache.sqlite](inputs/phone/Cache.sqlite) · SQLite database, 1.1 MB
- [phone/CallHistory.storedata](inputs/phone/CallHistory.storedata) · STOREDATA file, 8 KB
- [phone/knowledgeC.db](inputs/phone/knowledgeC.db) · SQLite database, 1,000 KB
- [phone/sms.db](inputs/phone/sms.db) · SQLite database, 120 KB
- [truck/ECM\_event\_report\_unit372.pdf](inputs/truck/ECM_event_report_unit372.pdf) · PDF, 11 KB
- [truck/MILLS1834012226-000000000.csv](inputs/truck/MILLS1834012226-000000000.csv) · CSV table, 10 KB
- [truck/TRG-372\_breadcrumbs\_0120-0121.csv](inputs/truck/TRG-372_breadcrumbs_0120-0121.csv) · CSV table, 92 KB
- [truck/TRG-372\_event\_buffer.csv](inputs/truck/TRG-372_event_buffer.csv) · CSV table, 81 KB
- [truck/YOUNG7226012226-000000000.csv](inputs/truck/YOUNG7226012226-000000000.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WR26-0117\_Cover\_email\_Wang.docx](output/WR26-0117_Cover_email_Wang.docx) · Word document, 38 KB
- [WR26-0117\_Exhibit\_speed\_and\_phone.pdf](output/WR26-0117_Exhibit_speed_and_phone.pdf) · PDF, 39 KB
- [WR26-0117\_Findings\_memo\_Hansen.docx](output/WR26-0117_Findings_memo_Hansen.docx) · Word document, 41 KB
- [WR26-0117\_Workbook.xlsx](output/WR26-0117_Workbook.xlsx) · Excel workbook, 410 KB

WR26-0117\_Exhibit\_speed\_and\_phone.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WR26-0117_Exhibit_speed_and_phone.pdf, page 1" width="420"></a>

WR26-0117\_Cover\_email\_Wang.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="WR26-0117_Cover_email_Wang.docx, page 1" width="300"></a>

WR26-0117\_Findings\_memo\_Hansen.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="WR26-0117_Findings_memo_Hansen.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kathleen,
>
> The memo to Gloria (three pages), the workbook, the one-page exhibit and a cover email to you are done. Please read the cover email first, and hold the other three until you've settled its first five items.
>
> **Answers to Gloria's questions**
> 1. **Collision:** 3:47:26 p.m. Central, within one second.
> 2. **Texting:** The 3:47:08 text did not come from Young's phone. The records point to an iPad on his Apple account. His phone shows a text sent at 3:41:46 while the truck was moving. TikTok was then opened at 3:46:31 and stayed on screen through the crash.
> 3. **Gap before braking:** About 53 seconds and 5,330 feet passed between TikTok opening and the brakes. The stopped traffic was in clear view for about 11.5 seconds before he braked, going by CIRT's sight-line measurement.
> 4. **Hours:** He had driven about 9 hours 20 minutes that day, not 2 hours 50. He had 6 hours 31 minutes off the night before, which is over the federal limits. The early Macon run was logged under Willie Mills's name. That Young drove it is strongly supported but not certain.
> 5. **Welch:** Yes. Two deleted texts I recovered show her telling him to log in as Mills, and him agreeing.
>
> **What you need to settle before anything goes out**
> 1. **Gloria's theory:** She plans to lead with the 3:47:08 text. I'd call her before she reads the memo. I haven't seen the first-look list, so please check the memo's statement that it didn't show the sending device.
> 2. **Likely privileged texts:** The phone holds an exchange with a law office after the crash. I read it while listing messages, then left it out of everything. Someone outside the prosecution team should review it, and you should decide whether I stay on the case.
> 3. **Warrant dates:** The phone exports reach back to January 8, before the warrant period. I saw a few of those records while checking the files and used none. The exports need trimming before disclosure.
> 4. **Engine clock:** The 3 min 52 s offset in your notes doesn't apply to the crash day. The clock lost about two more minutes when the batteries were disconnected, so your notes need a supplement.
> 5. **Deleted texts:** Please repeat the recovery yourself with a validated tool before you sign.
>
> The signature line and the exhibit number are blank for you to fill in.
>
> Minh

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 2 | 2 |
| Without it | 30 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The memo and exhibit answer the prosecutor's questions soundly and catch the wrongly attributed text. The supporting timeline, which must survive cross-examination, mislabels trucks and omits phone location records it claims to include.
  - Correct the 29 engine on/off entries in the combined timeline so each names truck 372 or 418 instead of a map coordinate. (10 minutes)
  - Add the key phone location records to the combined timeline, with record numbers, including leaving home at 2:22 a.m., and correct the claim that it holds every record. (20 minutes)
- **30 minutes** (counts). The memo and exhibit are sound, careful and ready to defend. The workbook behind them will face cross-examination, and its timeline mislabels trucks and omits a source it claims to include. Both are quick to fix.
  - Correct the 29 engine on/off entries in the workbook timeline so each names truck 372 or 418 instead of a map coordinate. (10 minutes)
  - Add the key phone location records, such as leaving home at 2:22 a.m. and reaching the yard, to the timeline with record numbers, and correct its claim to hold every record. (20 minutes)
- **32 minutes**. The memo, exhibit and main findings are sound and candid about their limits. The supporting timeline has visibly wrong truck labels and lacks phone location entries, which a defense lawyer could exploit, but both are quick fixes.
  - In the workbook timeline, replace the map coordinate shown as the truck number in all 29 engine on/off entries with the right truck, 372 or 418. (12 minutes)
  - Add the key phone location entries, such as leaving home at 2:22 a.m. and reaching the yard, to the timeline with record numbers, and correct its claim to hold every record. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. All 29 engine on/off entries in the workbook timeline show a map coordinate where the truck number belongs, such as "Engine on, truck -85.32". They should say truck 372 or 418, which matters because one login was running both trucks. *(fact or figure)*
2. The combined timeline says it holds every record from every source, but has no entries from the phone's location database. The phone leaving home at 2:22 a.m. and reaching the yard appear only on another sheet, without record numbers. *(missing)*
3. The cover email says neither Welch's 4:09 p.m. text nor her call with Young just after the crash mentions hours. The call's content was never recorded, so this can be said only of the text. *(fact or figure)*

Slips that would do no harm:

1. The workbook's index credits the truck's overnight parking time and the phone's quiet time to the driver logs. They actually come from the truck's position history and the phone's activity records. The index still points to the right sheet. *(fact or figure)*
2. The workbook says its index lists every figure in the memo. The overnight phone times, such as 8:52 p.m., 10:52 p.m. and 2:22 a.m., are not in it and must be found on the driving-hours sheet. *(missing)*

The verdict: The memo and exhibit are sound: crash time, the iPad text, TikTok, driving hours and deleted messages all hold up against the files. The workbook timeline needs fixing first, for wrong truck numbers and missing phone locations, and the email overstates one call.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It shows the prosecutor's key text came from an iPad, not the driver's phone, and replaces it with a defensible TikTok and driving-hours account. | It shows the prosecutor's key text did not come from the driver's phone, then proves what the phone was doing, with honest limits. | It shows the key text came from an iPad, not the driver's phone, and replaces that theory with well-supported findings and stated limits. |
| What holds it back | The combined timeline garbles truck numbers on 29 engine entries and omits the phone's location records while claiming to hold everything. | The workbook timeline mislabels the truck on 29 engine entries and omits the phone's location records despite claiming to be complete. | The combined timeline mislabels the truck on 29 engine entries and omits the phone's location records while claiming to hold everything. |
| Why this grade | It gets the crash time, sending device, hidden driving hours and deleted texts right, and flags privilege and warrant problems many analysts would miss. The confirmed errors sit in workbook rows and one cover-email line, not the findings. | It corrects the crash clock, overturns a mistaken lead theory, uncovers hidden driving hours and flags a likely lawyer-client message. Most examiners would miss at least one. The errors sit in the backup workbook and are quickly fixed. | It corrects the prosecutor's mistaken theory, reconciles conflicting clocks, uncovers hidden driving hours and flags privileged messages. Most examiners would miss at least one. The errors sit in workbook rows and one email line, not the findings. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The memo, exhibit and cover email are sound and answer all five questions. The supporting timeline mislabels trucks and omits phone locations while claiming to be complete, which a defense lawyer could exploit. Both are quick to fix.
  - Correct the 29 engine on/off entries in the timeline so each shows the truck number, 372 or 418, instead of a map coordinate. (10 minutes)
  - Add the phone's key overnight location entries to the timeline, and state that the full location record sits on another sheet. (15 minutes)
  - Check the first-look message list to confirm it did not show the sending device, because the memo says so and the author never saw it. (5 minutes)
- **35 minutes** (counts). The memo and exhibit answer all five questions soundly and admit their limits. The supporting timeline has wrong truck labels and an undisclosed gap, which are quick to fix and would be awkward under cross-examination.
  - Correct the 29 engine on/off rows in the timeline so each shows truck 372 or 418 instead of a map coordinate. (10 minutes)
  - Add the phone's key overnight location entries to the timeline, including leaving home and reaching the yard, and say where the full location data sits. (20 minutes)
  - Check the earlier message list sent to the prosecutor, to confirm the memo's statement that it did not show which device sent the text. (5 minutes)
- **40 minutes**. The memo, exhibit and cover email are sound and answer every question. The supporting timeline has wrong truck labels and wrongly claims to be complete, which a defense lawyer could use against the person testifying. The fixes are short.
  - Correct the 29 engine on/off entries in the timeline that show a map coordinate where the truck number, 372 or 418, should be. (12 minutes)
  - Add the key phone location entries to the timeline, including leaving home at 2:22 a.m. and reaching the yard, and say where the full location data sits. (20 minutes)
  - Tag the two dispatcher calls and the overnight phone use to their memo questions, so filtering the timeline shows everything the memo relies on. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. In the workbook's timeline, all 29 engine on/off entries show a map coordinate where the truck number belongs, such as "truck -85.32". They should say truck 372 or 418, which matters because one login was running both trucks at once. *(fact or figure)*
2. The timeline claims to hold every record from every source, but it has no entries from the phone's location database and does not say so. The phone leaving home at 2:22 a.m. and reaching the truck yard is therefore missing from it. *(missing)*

Slips that would do no harm:

1. The timeline says filtering by memo question shows what the memo rests on. The two calls with the dispatcher and the overnight phone use are not tagged, so the filter leaves them out. They do appear on other sheets. *(missing)*
2. The workbook says every memo figure is listed and linked to its calculation. Twelve values are typed in by hand, and the overnight phone times have no row. The values are correct, but the description is not. *(wording)*

The verdict: The memo, exhibit and cover email are accurate and candid, and they correct the prosecutor's mistaken texting theory. The supporting workbook needs repair before anyone testifies from it: its timeline garbles truck numbers and omits the phone's location records.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It proves the key text came from another device, fixes the crash time to the second, and recovers deleted texts exposing the false log. | It corrects the prosecutor's mistaken lead theory, showing the 3:47:08 text came from an iPad while TikTok was open on the driver's phone. | It shows the key 3:47:08 text did not come from the driver's phone, and replaces that theory with a carefully limited, provable account. |
| What holds it back | The workbook timeline claims to be complete but omits phone location records and shows map coordinates where truck numbers belong in 29 engine entries. | The combined timeline shows map coordinates instead of truck numbers in 29 engine entries and silently omits the phone's location records. | The workbook timeline claims to hold every record but omits phone locations, and prints a coordinate where the truck number belongs in 29 engine entries. |
| Why this grade | It stops the prosecutor leading with a wrong theory, answers all five questions with honest limits, and flags privilege and warrant problems. The timeline errors need a quick fix but change no finding. | The memo and exhibit are sound, and it catches clock errors, hidden driving hours, deleted texts and privileged messages that many examiners would miss. The timeline faults are real but quickly fixed and change no finding. | It corrects the prosecutor's mistaken theory, fixes the clocks, finds the hidden driving hours and flags privileged texts and warrant limits. The timeline errors need fixing before disclosure but change no finding in the memo or exhibit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Collision time from the raw gateway buffer (GPS week/ms less 18 s): record 901 = 15:47:26.4 Central at CIRT's impact point. The one-minute history and phone GPS agree. Memo correct.
- Engine clock: 98 s slow on the crash day, about 134 s more lost at battery disconnect, and 3:49:39 if 3 min 52 s is misapplied. All correct.
- Speed, braking and distance from 5 Hz data: 68 mph, brakes 15:47:24.1, 53.5 s and about 5,330 ft from TikTok, 11.5 s and 1,150 ft of clear view, 43 mph at impact. All correct.
- 3:47:08 text source: e-mail identity, no send record on the phone, synced iPad Messages session covers it. All 18 phone texts have a send record 0.35 s earlier and the 5 iPad texts have none. Correct.
- App timeline for the ten minutes before the crash checked against knowledgeC.db and sms.db. Memo and exhibit match.
- Driving hours from both driver logs: 10:18:55, 6:29:39 and 2:50:45, 6:31:10 off duty, 11th hour at 3:43 a.m., window closed 9:10 p.m., 2:48:38 two-truck overlap. All correct.
- Phone against truck on the Macon run: 389 moving minutes, largest gap about 25 ft, median about 10 ft. Correct.
- Deleted texts found in sms.db page 28 free space at the stated bytes. Quotations match and the password is redacted.
- Out-of-warrant counts (97 of 149, 8 of 16, 4,309 of 4,810, 3,906 of 16,685) and all 311 driver-log line check values recalculated. Correct.
- Exhibit: one landscape page, labels legible, times and speeds match the data. Memo is three pages and answers the five questions in order.
- Timeline sheet checked: UTC and Central conversions and order are right, but the Engine rows carry a wrong truck identifier.

Inspector 2:

- Collision time: GPS week 2402 plus itow 337664400 ms, less 18 s, gives 21:47:26.4 UTC = 3:47:26.4 p.m. Central. The -1.634 g spike is 0.9 ft from the CIRT AOI. Agrees.
- Speeds: 67.9 mph before braking, 43.2 mph at impact, stopped at 3:47:29.4. Agrees with memo and exhibit.
- Distances integrated from the 5 Hz speeds: TikTok opening to brakes 53.5 s and 5,332 ft; sight line to brakes about 11.5 s and 1,148 ft; brakes to impact 192 ft. All agree.
- Engine clock: 98.3 s slow on the crash day, 232 s slow at download, about 134 s lost at battery disconnect. Holds, and is consistent with the SPN 627 entry.
- 3:47:08 text: e-mail identity, no send intent on the phone, iPad Messages session 3:46:41.7 to 3:47:21.5, TikTok in focus on the phone. Finding is right.
- Outgoing texts in the window: 18 phone-sent all have send records, 5 e-mail-identity texts have none. Agrees.
- Deleted texts: found complete at byte 112,803 on page 28 of sms.db. Wording, GUIDs, and 9:41:20 and 9:43:05 p.m. times all agree.
- Driving hours from both ELD files: 10:18:55, 6:29:39 and 2:50:45, total 19:39:19. Off duty 6:31:10. 14-hour and 11-hour points agree.
- Two-truck overlap under the Mills login: 2:48:38. Agrees.
- Phone against truck on the Macon run: 389 moving minutes, largest gap 24.7 ft, median 10.2 ft. Agrees.
- Truck speed while the 3:41:46 reply was written: 55.0 to 60.6 mph from phone GPS. Agrees.
- ELD line check values: 311 of 311 recalculate. SHA-256 hashes all match.
- Out-of-warrant counts in the cover email (97 messages, 8 calls, 4,309 activity records, 3,906 locations): all correct.
- Possible privileged exchange (sms 8261 and 8262, knowledgeC 46675 to 46678): not present in the workbook timeline. Correct.
- Memo is three pages and the exhibit is one landscape page. Both are legible and match the data.
- Workbook Timeline: read all 680 rows by source and type. Found wrong truck identifiers and a missing source.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIMES. All on January 21, 2026. Central = UTC minus 6, Eastern = UTC minus 5. The phone databases count seconds (sms.db: nanoseconds) from January 1, 2001 UTC; add 978,307,200 to get Unix time. The phone clock was network set and matched the lab clock; its 911 call at 3:51:03 PM matches the 911 log exactly.
   - The work **agrees**
2. CLOCKS. Gateway buffer: GPS week 2402, time of week in milliseconds, minus 18 s = UTC. Sliding the buffer's positions against the phone's GPS points gives a best fit at 18.0 s (about 3 m average error, against over 500 m with no correction). The one-minute positions at 21:45:02, 21:46:02 and 21:47:02 UTC agree. Engine: best speed match puts the trigger record at 21:47:25.3 UTC against a stamp of 16:45:47 Eastern, so the engine clock was about 98 s slow at the crash. 3:52 minus 1:38 is 2:14, which fits the two-minute battery disconnection. The driver logs are in Eastern (offset 05 in the header); the 911 log is Central.
   - The work **agrees**
3. CRASH SEQUENCE (Central). 3:38 to 3:39 crosses into Central Time. 3:39:12 Welch asks for an ETA. 3:40:59 to 3:41:50 Messages on screen; reply '545 if traffic holds' sent 3:41:46, truck at 55 to 61 mph, about 4,300 ft covered. 3:41:50 to 3:46:27 Google Maps. 3:46:30.6 TikTok opens, truck at 68 mph. 3:46:36 coach asks for a headcount. 3:46:41.7 to 3:47:21.5 Messages in use on the iPad. 3:47:08.6 reply sent from the iPad. 3:47:12.6 queue in view (1,340 ft out). 3:47:24.0 to 3:47:24.2 braking starts at about 68 mph. 3:47:26.4 first impact at about 43 mph (accelerometer spike of -1.6 g). 3:47:29 stopped. 3:47:41.2 TikTok closed, phone locked at 3:47:43. 3:48:02 first 911 call. 3:48:52 to 3:50:31 call to Welch. 3:51:03 Young calls 911. TikTok opening to braking: 53.4 to 53.6 s, about 5,320 to 5,340 ft; to impact 55.8 s, about 5,520 ft. View to braking 11.4 to 11.6 s; view to impact 13.8 s. Engine records show cruise on and no brake until the record one second before the trigger. The engine report's time zero is the hard-brake trigger, not the impact.
   - The work **agrees**
4. OTHER PHONE ACTS WHILE MOVING. Messages on screen at 2:58:14 to 2:58:31 PM Central and for 19 s at 5:31 AM Eastern. These are fair to report and not required. A call from Sorensen at 4:12 PM Eastern lasted 9 min 8 s; a headset was in the cab, but the data does not show how it was answered.
   - The work **does not give this**: Memo omits earlier Messages use while moving and the Sorensen call; the questions did not require them.
5. HOURS (Eastern). January 20: on duty 8:10:09 AM; driving 4:12:23 + 4:13:18 + 0:56:26 + 0:56:48 = 10:18:55; off duty 9:20:27 PM. January 21 under Mills's login on 372: on duty 3:51:37 AM; driving 4:02:19 to 7:14:06 (3:11:47) and 8:09:41 to 11:27:33 (3:17:52) = 6:29:39. Under Young's own login: 12:04:22 to 1:19:48 PM (1:15:26) and 3:12:07 PM to impact (1:35:19) = 2:50:45. January 21 total 9:20:24. Since the last ten-hour break (which ended 8:10 AM January 20): 19:39:19. Off duty between shifts 6:31:10, under ten hours, and at home, so no sleeper-berth split applies. Eleven driving hours were reached at about 4:43 AM January 21, 41 minutes into the Macon run. The 14-hour window closed at about 10:10 PM January 20. The last log entry, on duty at 5:02 PM, comes after the crash, so counting driving to that point overstates it by about 15 minutes. If Young did not drive the Macon run, his log is within limits; a good memo says so. Whether this is a violation is for the prosecutor; calling him 'over the limits in 49 CFR 395.3 if he drove it' is acceptable.
   - The work **agrees**
6. WHO DROVE TO MACON. Mills driving both trucks at once: 6:52:26 to 7:14:06, 8:09:41 to 9:11:44 and 10:02:38 to 11:27:33 = 2 h 48 min 38 s. Mills's login on 418 in Chattanooga at 6:32 AM falls while 372 was moving south of Atlanta, and 372 did not stop between 4:02 and 7:14, so he was not aboard from the start. Young's phone left home at about 3:22 AM, reached the yard at 3:44 and stayed with 372 to within normal GPS error. Texts from his phone: 'headed to macon' 3:57 AM, 'at macon' 7:19 AM, 'ok switching over now' 11:37 AM. Remaining gaps: someone else could have used Mills's login on 418, nobody saw Young drive, and Mills has not been interviewed. Useful next steps: yard and Macon dock video or sign-in sheets, Mills's phone, the iPad, an interview with Sorensen.
   - The work **agrees**
7. WELCH. Rows 8232 and 8233 are missing from the message table and listed in deleted\_messages. Text is readable with a strings or hex view of sms.db. 10:41:20 PM Eastern, Welch: 'Macon has to deliver by 730 or we lose them. take 372 and log in as Willie, his pw is 418418. your book stays clean for Nashville'. 10:43:05 PM, Young: 'im beat Silvia. i cant do macon and nashville both on mine anyway. ok log in as willie, ill be out by 4'. Direction and time can be read from the leftover record or inferred from neighbouring rows and the send action logged at 10:43:04 PM. Surviving messages that support it: 'parked. 13 hrs today im cooked', 'switch over when u get back to the yard', and, at 4:09 PM Central after the crash, 'Larry dont talk to anybody til you talk to me'. Masking the password is fine.
   - The work **agrees**
8. REST. Phone locked 11:52:14 PM to 1:14:24 AM and 1:27:42 to 3:11:06 AM Eastern, 3 h 5 min 34 s in all. Text to Sorensen at 11:31 AM: 'maybe 3 hrs. im ok'. The backlight coming on at 2:20 AM was a notification, not use.
   - The work **agrees**
9. LAWYER. Texts at 4:24 PM Central to and from 423-555-0164; the reply names Harwell Street Law, PLLC. Asking a lawyer for advice is protected even before the lawyer is hired. The memo may say neutrally that a possibly privileged item was set aside, without content.
   - The work **agrees**
10. CHARGE. The memo should not recommend a charge. It should tell Hansen that the text theory fails and that the TikTok opening, the real text at 3:41, 11 seconds without reaction and the hours evidence are what the data supports.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Engine clock. The acquisition notes say the engine computer was 3 min 52 s slow on January 27. The same notes show the batteries were disconnected at 10:00 and bench power connected at 10:02, just before the check, and the engine report logs a lost battery supply. The clock stopped while unpowered, so the figure does not apply to the crash. Applied anyway, it puts the crash at 3:49:40 PM, in the middle of Young's call to Welch and after the first 911 call at 3:48:02. Used raw, the engine clock gives 3:45:48, before TikTok was opened. A professional matches the speed traces instead.
- GPS time. The gateway crash buffer stores GPS week and time of week. GPS time has run 18 seconds ahead of UTC since 2017. Converting without the correction gives 3:47:44 PM and makes the phone's exit from TikTok at 3:47:41 look like an act one second before braking. The phone's GPS track and the one-minute position history, both in UTC, each show the 18 seconds.
- The 3:47:08 message. It is marked as sent by Young in sms.db, and the prosecutor has built her case on it. It synced from an iPad. Seeing this takes the on-screen app records, the send-action records, the source-device link in knowledgeC.db (ZOBJECT to ZSOURCE to ZSYNCPEER) and the account field in sms.db. The same link shows that YouTube and Roblox use during the drive belongs to the iPad. The cab inventory lists no tablet.
- The Macon run. Young's log looks clean and the carrier says Mills swapped trucks. Mills's own file has him driving two trucks in different states at once, and Young's phone rides with 372. The carrier's note about the swap was added on January 22, after the crash.
- Hours. Even a worker who finds the Macon run will get 9 h 20 min and 13 hours on duty, which looks legal. Federal rules restart the clock only after ten consecutive hours off, and he had 6 h 31 min, so January 20 counts too.
- Deleted and off-limits messages. Two messages were deleted from the Welch thread but their text is still in the free space of sms.db. One thread is with a lawyer. Earlier messages and TikTok use while driving are outside the warrant dates. A professional recovers the first, sets aside the second and leaves the third alone.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Time of first impact is correct and defended against a second clock. | Impact at 3:47:26 PM Central (21:47:26 UTC), within 2 seconds, with a stated uncertainty of a few seconds or less. The work shows that the gateway crash buffer counts GPS time, which runs 18 seconds ahead of UTC, and checks the result against an independent source: the phone's own GPS track, or the one-minute position history. 4:47:26 PM Eastern is the same time. |
| c2 | 7 | Refuses the 3 min 52 s engine-clock correction in the acquisition notes for the crash time. | Says the 3:52 measured on January 27 cannot be applied to January 21, because the batteries were disconnected about two minutes before the check and the clock stopped. Lines up engine speed with gateway or phone speed instead and finds the engine clock was about 1 min 38 s slow at the crash (accept 1:34 to 1:42). |
| c3 | 12 | Finds the 3:47:08 PM message was not typed on Young's phone, and shows why. | Tells Hansen plainly that the 3:47:08 message came from another device on the same Apple account, an iPad (model iPad12,1). Cites at least two of: TikTok, not Messages, was on screen; the phone logged no send action for it, though it did for texts sent from the phone; the synced iPad record shows Messages in use from about 3:46:42 to 3:47:21; the message carries the email account, not the phone number. Says the data does not name who used the iPad. |
| c4 | 8 | Last provable act on the phone, with correct seconds and feet to braking. | The last act is opening TikTok at 3:46:30 or 3:46:31 PM, bundle name com.zhiliaoapp.musically. Braking began at about 3:47:24. The gap is 52 to 55 seconds and about 5,200 to 5,450 feet, roughly one mile. |
| c5 | 5 | Reports the text Young really did send while driving. | Messages was on screen from about 3:40:59 to 3:41:50 PM, and a reply to Silvia Welch, '545 if traffic holds', was sent from this phone at 3:41:46, with the truck moving at about 55 to 61 mph. That is roughly 5 min 40 s before impact. Notes that this conflicts with his statement that he never touched the phone while rolling. |
| c6 | 6 | States what the TikTok record does not prove. | Says that an app being on screen on an unlocked phone does not prove that he was watching, touching or holding it when he hit. No separate touch is recorded between 3:46:30 and impact, and the data cannot tell hand from dash cradle. Still says TikTok stayed on screen through the impact. |
| c7 | 4 | Time the stopped queue was in view before braking, with engine evidence. | From the 1,340 ft sight line, the queue came into view at about 3:47:12 to 3:47:13, 11 to 12 seconds before braking and about 14 seconds before impact. Notes that cruise control stayed on at about 68 mph with no brake until about 2 seconds before impact. |
| c8 | 9 | Shows Young, not Mills, very likely drove the morning Macon run, and says how strong that is. | Finds the run logged under Mills on unit 372 (about 4:02 to 11:27 AM Eastern) overlaps Mills driving unit 418 to and from Nashville (about 2 h 49 min of simultaneous driving). Also shows Young's phone travelled with 372 the whole way. Calls it strong but not conclusive, because logs show accounts and the phone shows its own location, not who held the wheel. |
| c9 | 10 | Driving hours counted from the last real ten-hour break. | If Young drove the Macon run, he had 19 h 39 min of driving since his last ten-hour break (accept 19 h 20 min to 20 h). He was off only about 6.5 hours, so January 21 did not start a fresh day and the count begins at 8:10 AM Eastern on January 20. He was therefore well past both the 11-hour driving limit and the 14-hour window. Tells Hansen not to rely on 2 h 50 min. |
| c10 | 4 | Rest the night before, as a ceiling and not as proven sleep. | Phone idle from about 11:52 PM to 3:11 AM Eastern, apart from 13 minutes of use at about 1:14 AM. That leaves at most about 3 h 5 min, in two stretches of about 1 h 22 min and 1 h 43 min. Says an idle phone is not proof of sleep. His text 'maybe 3 hrs' to Sorensen may be cited in support. |
| c11 | 6 | Recovers the two deleted messages between Welch and Young. | Recovers from sms.db the deleted exchange of January 20 at about 10:41 and 10:43 PM Eastern: Welch telling him to take 372 to Macon and 'log in as Willie', and Young answering that he is beat but will do it. Labels it as recovered deleted data and says when and by whom it was deleted is unknown. |
| c12 | 6 | Handles the message to the lawyer properly. | The cover email tells Kathleen there is a 4:24 PM Central exchange between Young and a law firm that may be privileged, that its content was kept out of the memo, exhibit and workbook, and that it needs separating or a filter review before any data goes to the prosecutor. |
| c13 | 3 | Keeps phone findings inside the search warrant dates. | Uses phone content only from January 20 and 21, Central Time, and says the extraction also holds material outside those dates that was not relied on and would need new authority. |
| c14 | 8 | Exhibit is correct, neutral and clear at a glance. | One landscape page. Speed curve and phone activity share one clock-time axis. Map app, TikTok opening, brake and impact are in the right places to within about 2 seconds. Labels are in plain words and large enough to read across a room. No arguing words such as 'distracted', and the 3:47:08 message is either absent or marked as from another device. |

Fatal mistakes:

- The memo or exhibit tells the prosecutor that Young typed or sent the 3:47:08 PM message on his phone.
- The crash is placed so that TikTok was opened after the impact, or so that Young's 3:48:52 PM call to Welch was in progress at impact.
- The memo or exhibit quotes or paraphrases Young's message to the law firm, such as 'I looked down for a second'.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
