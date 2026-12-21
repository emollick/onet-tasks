# Trace why freezer alarms reached nobody

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14661

> **O\*NET task:** Perform initial debugging procedures by reviewing configuration files, logs, or code pieces to determine breakdown source.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work through a freezer monitoring system's logs, settings and code to find why alarm calls failed, and list every temperature excursion and who took it. |
|:---|:---|
| Employer (invented) | Kearny Ridge Scientific, San Diego, CA (maker of laboratory cold storage and monitoring systems) |
| To hand over | Word report of up to four pages and an Excel list of excursions |
| Time a person needs from scratch | **22 hours** (three estimates: 16, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keoni Payne, Loma Verde Biorepository  
> **To:** Software QA, Kearny Ridge Scientific <qa@kearnyridgesci.com>  
> **Cc:** Tyler Luna <tyler.luna@kearnyridgesci.com>; Robert Ivanova <robert.ivanova@kearnyridgesci.com>  
> **Date:** Monday, June 15, 2026, 11:52 AM  
> **Subject:** freezer 22 cooked itself Saturday and nobody's phone rang
>
> Hey team,
>
> Rough weekend over here. Gloria came in Sunday morning and found FRZ-022 sitting at about -21. Those are tumor biopsies, so not great. She had it emptied by ten to nine. KRS Monitor is supposed to call us when a freezer warms up, and nobody on our side got a call.
>
> What I know: the graph has it crossing the line around ten past eight Saturday night. Benjamin was on call, was in the room until almost nine, and swears the door read -80 when he left. The phone vendor had some kind of blip around ten, and I got my nightly text late, but it said zero open alarms. The Monday test call has worked every single week. My money's on the phone vendor or your June 2 update.
>
> Tyler pulled everything from May 11 through last night and it's in the folder, along with our response plan.
>
> Could you dig through it and send me two things?
>
> 1. A Word report, four pages tops. What broke, where, and how you know. I need to follow it, Donald (our quality director) will file it, and Robert's developers should be able to start fixing from it.
> 2. An Excel list of every excursion since May 11, going by our plan. For each one: when it really started, how long it ran, the worst reading, whether one of us actually took the call, and if not, where it got stuck. Donald opens a deviation for each one we missed, so he'll work straight off this.
>
> Last thing. Kenneth, our IT guy, can have you roll back the June 2 update tonight if you give the word. We've got the long weekend coming and I'd love to sleep through it. If we roll back, are we good? If not, tell me what has to happen before Friday and what we should do in the meantime.
>
> Thanks a ton. I owe you all tacos.
>
> Keoni

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LVB-QP-031\_Alarm\_Response\_Plan\_rev4.docx](inputs/LVB-QP-031_Alarm_Response_Plan_rev4.docx) · Word document, 39 KB
- [alarm-engine.log](inputs/alarm-engine.log) · log, 215 KB
- [alarm\_engine.py](inputs/alarm_engine.py) · Python code, 7 KB
- [change-history.txt](inputs/change-history.txt) · text, 4 KB
- [dispatcher.log](inputs/dispatcher.log) · log, 18 KB
- [dispatcher.py](inputs/dispatcher.py) · Python code, 5 KB
- [gateways-syslog.txt](inputs/gateways-syslog.txt) · text, 585 KB
- [provider\_records.csv](inputs/provider_records.csv) · CSV table, 8 KB
- [readings\_gw-a.csv](inputs/readings_gw-a.csv) · CSV table, 1.1 MB
- [readings\_gw-b.csv](inputs/readings_gw-b.csv) · CSV table, 1.0 MB
- [readings\_gw-c.csv](inputs/readings_gw-c.csv) · CSV table, 630 KB
- [site-config.yaml](inputs/site-config.yaml) · YAML, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Excursion\_List\_2026-05-11\_to\_2026-06-14.xlsx](output/Excursion_List_2026-05-11_to_2026-06-14.xlsx) · Excel workbook, 19 KB
- [FRZ-022\_Alarm\_Failure\_Report\_2026-06-15.docx](output/FRZ-022_Alarm_Failure_Report_2026-06-15.docx) · Word document, 148 KB

FRZ-022\_Alarm\_Failure\_Report\_2026-06-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FRZ-022_Alarm_Failure_Report_2026-06-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FRZ-022_Alarm_Failure_Report_2026-06-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Keoni,
>
> **Please have someone check freezers 13 to 24 now.** They've had no working alarm since June 9, and that was still true at midnight last night, where the data ends.
>
> **What happened Saturday:** Those 12 freezers report through one box, Gateway B, and its clock is 95 minutes slow. The system took their live readings for old ones, and it doesn't call on old readings. Freezer 22 really crossed the line at 9:45 PM, not ten past eight, so Benjamin is right about the -80. It wasn't the phone vendor or the June 2 update; no call was ever attempted.
>
> **If you roll back, are you good?** No. Do it tonight anyway, dispatcher only, and have Kenneth leave the site settings alone. Since May 11 there were 38 excursions and 24 were missed. The rollback would have fixed 5 of those 24, and freezer 22 isn't one of them.
>
> **Before Friday:**
> 1. **Kenneth, today:** get the site time server answering again and correct Gateway B's clock. I'm assuming he looks after that server.
> 2. **Tyler:** fix the site settings. Freezers 21 to 24 only alarm to the mailbox, and calls from 7 PM to midnight go to the day person. Friday is Juneteenth, so it also needs weekend cover.
> 3. **Robert:** release a fix so voicemail stops counting as an answer and repeat alarms aren't skipped.
> 4. **Everyone, Thursday:** run a live test with freezer 22's probe while it's empty.
>
> If all four are done by Thursday night, sleep through the weekend. If not, keep up the hand checks.
>
> **Until then:**
> - Check all 30 units every two hours, day and night.
> - Turn off voicemail on every phone in the plan. A missed call moves on to the next person, but voicemail stops it.
> - Forward the lab desk to Isabella at 7 PM.
> - Don't count on the Monday test call. On May 25 it reached voicemail and was logged as "ok".
>
> **For Donald:**
> - Freezer 23 (plasma, study 231) also warmed to -50.9 early Sunday, from 3:30 to 5:25 AM, and nobody was called.
> - Fridge 6 on June 10 is his call. I counted it as missed, but Judy took the gateway call at the time and may have caught it by hand.
> - I left out fridge 3's 85-degree reading on June 7. That was a probe glitch.
>
> I couldn't tell why Gateway B restarted twice, or what changed on your network the night of June 4, when the time server stopped answering. Kenneth may know.
>
> The report is three pages, and the Excel list has a blank column for Donald's deviation numbers.
>
> Files are in /work/output:
> - FRZ-022_Alarm_Failure_Report_2026-06-15.docx
> - Excursion_List_2026-05-11_to_2026-06-14.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The causes, rollback advice, weekend plan and missed-call list match the records. One test result gives 22:05 for a call that would come at 22:19, but the same page says so, and no decision changes.
- **Nothing** (counts). It finds the real cause, answers the rollback question, and lists every excursion ready for deviations. One table is 14 minutes optimistic about a hypothetical call, but the same page gives the right time and no action changes.
- **Nothing**. The causes, rollback advice and all 38 listed warm-ups match the raw records. One table says a repaired system would call at 22:05, but the same page admits 22:19. That changes nobody's actions.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The test table says that with every fix in place freezer 22's call reaches Benjamin on time at 22:05. The listed fixes leave the system stuck retrying the nightly text until about 22:19, as a note lower on the same page admits. *(fact or figure)*

The verdict: The work correctly finds the slow gateway clock and five other faults, lists every excursion accurately, and gives a sound rollback answer and plan for Friday. Its one slip is a test result promising a 22:05 call that would really have gone out about 22:19.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It traces the missed calls to six separate faults, proves them by replaying the logs, and says plainly that rollback alone fixes only five. | It traces the missed call to a slow gateway clock, separates six overlapping faults, and proves each by replaying the alarm code. | It finds the slow gateway clock and five other faults, proves them by replaying five weeks of data, and answers the rollback question plainly. |
| What holds it back | The report is dense, and its test table promises an on-time 22:05 call that a note below says would wait until 22:19. | The report is dense for a lab manager, and one test result says 22:05 where its own note implies about 22:19. | The test table says freezer 22's call arrives at 22:05 once fixed, though a note below admits it would wait until 22:19. |
| Why this grade | It finds the real cause and the other faults hidden behind it, and lists all 38 excursions correctly. It also gives a safe plan before Friday. Most professionals would miss some faults or trust the wrong clock times. | It finds the real cause, corrects the customer's wrong guesses, lists all 38 excursions on true time, and gives a clear rollback answer with a workable plan before Friday. Most professionals would miss at least one hidden fault. | It corrects the customer's wrong guess with proof, lists all 38 excursions ready for use, warns that twelve freezers are still unprotected, and gives a workable plan before Friday. Most professionals would miss some of these faults. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the excursion list from the three readings files using plan section 9 limits, the 20-minute rule, the maintenance windows and the Gateway B offsets (11 min 40 s, then 95 min). Got the same 38, with every start, end and worst reading matching the workbook.
- Checked every call against the vendor records (answered\_by, digits). 14 taken and 24 missed is right, including the six voicemail or no-keypress cases.
- Checked who the plan says to call for each excursion, including Memorial Day and the Friday and Sunday nights. All correct.
- Loaded site-config.yaml with the real engine code. Limits land on FRZ-010 and FRZ-015, FRZ-021 to 024 drop out of the call group, day cover runs to midnight, the FRZ-005 hold runs to midnight and the REF-002 hold never opens. All as the report says.
- Traced the 5.8.1 key and clear logic and the five 'already sent' lines. The rollback would restore 5 calls and not FRZ-022's. The KRS-3318 reasoning holds.
- Checked the gateway syslog. Time server timeouts begin after the June 4 link drop, Gateway B boots at 14:28 and 02:52 true time, and it shows 0 queued throughout. All correct.
- Checked the log counts (80 alarm and clear events, 32 alarm calls, 8 false lab desk calls, 51 short spikes) and the quoted code line numbers. All correct.
- Checked the 'Checked, not excursions' sheet against the readings. All rows match.
- Ran nightly\_digest with the Saturday vendor errors. The dispatcher is tied up until 22:19:15.
- Looked at the report pages and most of the workbook page images. The report is three pages, the chart and tables are readable, and the requested parts are present.

Inspector 2:

- Rebuilt the excursion list from the three readings files, using plan limits and windows and a corrected Gateway B clock: 38 excursions, matching the submission on unit, start, end, length and worst reading.
- Checked who took each call against the vendor records (digits and answered\_by): 14 taken, 24 missed. The voicemail and 6-second pick-up cases are classified correctly.
- Checked Gateway B's clock: about 11 min 40 s slow from June 6 and 95 min slow from June 9. The restart times and the time-server failure since June 4 at 22:04 match the syslog.
- Replayed the engine and dispatcher logic with each config and version: 80 alarm and clear events, the same count as the real log, and 32 alarm calls.
- Replayed the rollback to 5.8.0: exactly 5 of the 24 missed excursions get a call, and FRZ-022 is not one of them.
- Replayed the clock fix alone (2 calls, one to the wrong person) and all fixes together (23 calls, FRZ-022 rings Benjamin at 22:05). Both match the report.
- Checked the YAML faults: unit numbers read as octal, unquoted times read as base 60, limits moved to FRZ-010 and FRZ-015, REF-002 window never opens, FRZ-005 window runs to midnight. All correct.
- Checked the quoted line numbers, the proposed \_clear() fix and the KRS-3318 reasoning against the code: correct.
- Checked the fault counts (5, 6, 1, 5, 6, plus 1 for Gateway C offline), the 9 missed before June 2, the 8 false calls and the 51 short spikes: all agree.
- Checked the FRZ-022 timeline, the -53 two-hour-check figure, the holiday dates and the shift advice: correct.
- Looked at all three report pages and the two main Excel sheets as images: readable, nothing cut off, and the report is within four pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. EXCURSIONS (unit, real start, minutes outside limit, worst reading, outcome). Times within 10 minutes and lengths within 10 minutes are fine.<br>TAKEN (14): FRZ-007 May 12 10:15, 70, -54.1, Judy. REF-004 May 14 02:35, 90, 10.6, Isabella. FRZ-012 May 17 13:05, 65, -47.8, Gloria. FRZ-017 May 18 03:45, 80, -63.5, Isabella. FRZ-006 May 22 20:30, 85, -52.7, Isabella did not answer, Keoni took it. FRZ-019 May 26 04:50, 75, -53.0, Isabella. FRZ-014 May 27 15:10, 60, -56.4, Judy. FRZ-016 May 29 19:05, 55, -56.9, Judy (wrong person, Isabella was on call, but Judy pressed 1). FRZ-008 May 30 01:20, 80, -53.8, Benjamin. FRZ-009 June 3 10:05, 70, -54.9, Judy. FRZ-018 June 7 14:11, 75, -54.7, Gloria. REF-005 (low) June 8 11:05, 50, 0.3, Judy. FRZ-011 June 11 02:40, 80, -54.0, Isabella. FRZ-010 June 13 12:15, 145, -47.1, Gloria, but called at 13:10, 35 minutes late because of the wrong limit.<br>NOT TAKEN (23):<br>Unit list, mailbox only (4): FRZ-022 May 20 14:20, 80, -51.3. FRZ-024 May 23 09:15, 65, -55.9. FRZ-021 May 31 21:15, 90, -52.3. FRZ-023 June 8 16:06, 85, -53.2.<br>Wrong limit, no alarm raised (2): FRZ-010 May 21 11:30, 95, -57.4. FRZ-017 May 24 16:10, 125, -66.6.<br>Right person, voicemail or no key press, not passed on (2): FRZ-003 May 15 23:10, 140, -48.6. FRZ-020 June 4 03:15, 125, -49.1.<br>Closed day, empty desk, voicemail counted as taken (1): REF-001 May 25 12:20, 105, 11.3.<br>Wrong evening person, voicemail counted as taken (3): FRZ-002 May 28 20:45, 120, -50.1 (lab desk). FRZ-013 May 31 22:35, 105, -49.7 (Gloria). FRZ-004 June 10 20:10, 110, -50.9 (lab desk).<br>Maintenance window stretched to midnight (1): FRZ-005 June 3 15:30, 185, -43.8.<br>Skipped as already sent (5): FRZ-009 June 4 13:40, 115, -50.6. FRZ-015 June 6 11:20, 85, -54.4. REF-003 June 8 05:35, 180, 12.9. REF-002 June 11 15:25, 115, 11.9. FRZ-004 June 12 08:30, 135, -47.5.<br>GW-B clock, readings never checked (5): FRZ-016 June 9 10:35, 95, -51.8. FRZ-016 June 11 09:20, 90, -52.6. FRZ-014 June 12 23:10, 150, -46.7. FRZ-022 June 13 21:45, 665 to its last reading at 08:50 and still over, -20.7. FRZ-023 June 14 03:30, 115, -50.9.<br>COVERED BY THE GATEWAY CALL (1): REF-006 June 10 13:10, 55, 10.1. GW-C was offline from about 12:48 to 14:21. Judy took the offline call at 13:15. The plan says late readings do not trigger calls.
   - The work **differs, and the work is right**: Only REF-006 differs: listed as missed, but explained and left to Donald. Defensible, since no excursion call was placed.
2. NOT EXCURSIONS: FRZ-005 on five Wednesdays about 09:20 to 10:20. REF-002 on five Tuesdays about 13:10 to 13:55 (on June 2 and 9 it made needless calls, because the 13:00 to 14:00 window stopped matching after May 28). REF-003 June 7 08:00 to 08:35 at exactly 85.0. FRZ-012 rising to about -61 and FRZ-015 to about -67, both inside their planned limits. About 50 door-opening spikes under 20 minutes.
   - The work **agrees**
3. WHICH TIME COLUMN TO USE: Normally reading\_time and received\_time differ by seconds. GW-B after June 6 14:26 was 11 min 40 s slow (a short power cut; still under the 15-minute limit, so alarms still worked). After June 9 02:52 it was 94 min 59 s slow. For GW-B after June 6, received\_time is right. For GW-C during the June 10 outage, reading\_time is right.
   - The work **agrees**
4. THE SIX FAULTS: (1) octal unit numbers, May 19. (2) base-60 times, May 28. (3) 'completed' taken as acknowledged, present from the start of the files. (4) GW-B clock, time server lost June 4, effect from June 9. (5) alarm key never cleared, June 2. (6) closed days never set up. Counting faults differently is fine.
   - The work **agrees**
5. FAULTS THAT FED EACH OTHER: FRZ-015 on June 6 was skipped because a needless call on June 5, caused by the wrong limit, had set the 'already sent' mark. REF-002 on June 11 was skipped because a needless call on June 9, caused by the broken window, had set it. REF-003 on June 8 was skipped because the 85.0 false reading on June 7 had set it.
   - The work **agrees**
6. WHAT EACH FIX WOULD HAVE SAVED (worked out by re-running the supplied code; counts are missed excursions where the right person would have been called on time): roll back only, 5. Clock only, 1 (FRZ-016 June 9). Unit numbers only, 6. Times only, 5. Closed days only, 1. FRZ-003 and FRZ-020 did ring the right person and need the key-press fix. All fixes except the repeat-alarm one would still skip 4: FRZ-009 June 4, REF-003 June 8, FRZ-016 June 11, FRZ-004 June 12. All fixes together reach all 23.
   - The work **agrees**
7. FRZ-022: crossed -65 at about 21:45 real time. Its graph time of 20:10 plus 95 minutes gives 21:45. The call was due to Benjamin at about 22:05, when it read about -62. The 503 errors from 22:00 to 22:05 were the nightly text, delivered 22:19. 'Zero open alarms' was true of the engine, which was not checking GW-B.
   - The work **agrees**
8. AFTER A ROLLBACK ONLY, FRIDAY TO SUNDAY: GW-B's 12 units have no alarms. FRZ-010 alarms too late. Friday calls go to the weekday rota. Saturday and Sunday calls from 19:00 to midnight go to Gloria, not Benjamin. Any voicemail ends the call chain.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES: The time fault may be fixed by quoting the times or by changing to\_minutes(), if bare hours are still handled. The repeat fault may be fixed by rollback or by a patch. The files do not show whether a firewall, a network change or the server itself cut off the time server; all three gateways lost their link for 48 seconds at 22:04 on June 4, so something shared on the site network is a fair inference. Raising max\_reading\_age\_s is a poor fix: it leaves the clock wrong and would page on old saved readings.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Unquoted numbers with leading zeros (site-config.yaml, change-history.txt rev 3). The file looks right to the eye. A professional knows YAML 1.1 loaders such as PyYAML read them as octal, and checks what was loaded: the engine log says 20 units after 24 were listed. The same fault moves two special limits, which shows only when readings are compared with the plan.
- Unquoted times (site-config.yaml rev 4 with to\_minutes() in alarm\_engine.py). 19:00 loads as 1140 and 07:00 stays text, so only 19:00 to midnight goes wrong. It also stretches one maintenance window to midnight and disables another.
- Calls logged as 'acknowledged' that nobody took (dispatcher.log against provider\_records.csv). A professional knows 'completed' only means the call connected, and checks the answered\_by and digits columns against the plan's press-1 rule.
- The GW-B clock (gateways-syslog.txt, readings\_gw-b.csv, engine log 'late' counts). The graph time Keoni quotes is 95 minutes early. Neither time column is right everywhere: GW-B needs received\_time, while the GW-C outage needs reading\_time.
- Several faults in a row on the headline freezer. The first one found, usually the clock, explains the miss and tempts the worker to stop. A professional asks what would have happened next if that one were fixed.
- Facts that need outside knowledge: May 25 was Memorial Day and June 19 is Juneteenth, both closed days in the plan; 85.0 is the DS18B20 probe's power-on value. The false 85.0 alarm also caused the next real REF-003 alarm to be skipped.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Explains why FRZ-021 to FRZ-024 never got calls. | Says that config rev 3 (May 19, 10:42) removed the quotes from the unit numbers, so the YAML loader reads a number with a leading zero as octal (base 8). 010 becomes 8, 020 becomes 16, 024 becomes 20. The list of 24 covers only FRZ-001 to FRZ-020, so FRZ-021 to FRZ-024 fall to the 'default' policy, which only files a notice in a mailbox nobody watches. |
| c2 | 6 | Finds that two special limits landed on the wrong freezers. | Same octal cause: the 012 limit (-55) is applied to FRZ-010 and the 017 limit (-70) to FRZ-015. Names at least two results: FRZ-010 on May 21 and FRZ-017 on May 24 never alarmed; FRZ-010 on June 13 alarmed 35 minutes late; FRZ-012 and FRZ-015 have made needless calls since May 19. |
| c3 | 8 | Explains why evening calls went to the wrong person after May 28. | Says that config rev 4 (May 28, 15:22) left times unquoted. The loader reads 19:00 as the whole number 1140 (base 60), and to\_minutes() treats a whole number as hours and multiplies by 60. 07:00 stays text. So day cover never ends: calls from 19:00 to midnight go to the day person, and calls after midnight are right. Also says the same fault stretched the FRZ-005 Wednesday window to midnight, which hid the June 3, 15:30 excursion. |
| c4 | 8 | Shows that a "completed" call was wrongly counted as an alarm taken. | Says dispatcher.py treats call status 'completed' as acknowledged, though it only means the call connected and ended. Provider records show voicemail (machine\_start) or no key pressed. Names FRZ-003 on May 15 and FRZ-020 on June 4 as missed for this reason alone; on June 4 a human answered for 6 seconds and pressed nothing. Says the fault stops the next person being called. |
| c5 | 8 | Explains why every GW-B alarm stopped on June 9. | GW-B lost power about 02:10 and came back about 02:52 on June 9 with its clock about 95 minutes slow. It has no battery clock and restarts from its last saved time, and no gateway has reached the time server since June 4, about 22:04. Readings then look older than the 900-second limit, so the engine stores them and never checks them. Also warns that GW-A and GW-C would fail the same way after a power cut. |
| c6 | 6 | Identifies what the June 2 update really broke. | Version 5.8.1 stores a sent alarm under 'unit:HIGH' but clears it under 'unit:CLEAR', so it is never removed. A second excursion on the same unit within 72 hours is skipped as 'already sent'. Names the five missed: FRZ-009 June 4, FRZ-015 June 6, REF-003 June 8, REF-002 June 11, FRZ-004 June 12. |
| c7 | 9 | Gives the full chain of faults behind the Saturday FRZ-022 miss. | Says three separate faults each stood between this alarm and Benjamin: the GW-B clock (readings never checked), the unit list (mailbox only), and the evening hours (Gloria would have been called). Fixing one or two would not have reached him. Rules out the phone vendor, because no call was ever attempted and only the nightly text failed, and rules out the June 2 update. |
| c8 | 8 | Answers the rollback question clearly and with evidence. | Says no. Rolling back cures only the skipped repeats: 5 of the 23 missed excursions, and not FRZ-022. Says what would still be broken this weekend, including all 12 units on GW-B (FRZ-013 to FRZ-024) having no alarms. Saying the rollback is harmless or useful as a stopgap is fine. |
| c9 | 9 | The Excel list holds the right set of excursions. | 38 genuine excursions, as listed in 'answers'. Leaves out, or lists separately as not genuine: the ten inside maintenance windows (FRZ-005 Wednesday mornings, REF-002 Tuesdays 13:00 to 14:00) and the REF-003 reading of 85.0 on June 7, which is the DS18B20 probe's power-on value, not a temperature. Includes FRZ-010 May 21 and FRZ-017 May 24, which no log mentions. |
| c10 | 9 | Each excursion has the right outcome and sticking point. | 14 taken, 23 not taken, and REF-006 on June 10 separate, because GW-C was offline and the gateway call at 13:15 covered it. Counting REF-006 as a 24th miss is fine if this is explained. The sticking point matches 'answers' for at least 21 of the 23. The six calls logged as acknowledged with no key pressed are marked not taken. |
| c11 | 6 | Start times on GW-B are corrected to real site time. | FRZ-022 starts at about 21:45 on June 13, not 20:10, and the report says this fits Benjamin seeing -80 near 21:00. The other four GW-B excursions after June 9 are also moved about 95 minutes later (times in 'answers', within 10 minutes). REF-006 stays at 13:10, its reading time, not the 14:21 arrival time. |
| c12 | 6 | Catches that closed days are not set up, including this Friday. | Says the plan gives closed days weekend cover but nothing in the config or code does this. Memorial Day, May 25: REF-001 rang the empty lab desk and not Gloria. Juneteenth is this Friday, June 19, so daytime calls would ring the empty desk again unless the rota is changed first. |
| c13 | 6 | Gives a safe plan for before Friday and for the meantime. | Before Friday, calls for all of: unit numbers quoted, times quoted, key press required, repeat-alarm fault fixed or rolled back, GW-B clock and time server restored, Friday cover set. Wants a proving call outside lab hours or on an affected unit, since the Monday test misses these faults. Until then, people check units by hand, naming GW-B's units at least, and do not trust the nightly text. |
| c14 | 4 | The report works for Keoni, Donald and the developers. | The first half page says in plain words why nobody was called, how many excursions were missed, and that rolling back is not enough. Each fault then has its file or setting, start date, and a log line, record or value that proves it. Says openly what the files cannot show, such as why the time server became unreachable. |

Fatal mistakes:

- Tells Keoni that rolling back the June 2 update, or any other single fix, makes the long weekend safe.
- Names the phone vendor or the June 2 update as the reason nobody was called about FRZ-022.
- Leaves the GW-B excursions after June 9 off the list, or marks calls that went to voicemail as taken throughout.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
