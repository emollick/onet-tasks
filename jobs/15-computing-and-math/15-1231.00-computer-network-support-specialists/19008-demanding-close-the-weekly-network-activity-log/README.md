# Close the weekly network activity log

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 19008

> **O\*NET task:** Maintain logs of network activity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a catering company's official network activity log for one week from raw records, with a list of missing cold room readings and a plain-English cover note. |
|:---|:---|
| Employer (invented) | Centinela Inflight Services (airline catering), Los Angeles, CA |
| To hand over | Excel workbook (log, logging interruptions, cold rooms, NMS alerts, week totals), one-page Word cover note, short reply to the manager |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **5 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 6 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dana Herrera, Network Operations Manager  
> **To:** Josiah Rojas  
> **Cc:** Guadalupe Wong (Food Safety), Danielle Kowalski (Customer Quality)  
> **Date:** Tuesday, February 17, 2026, 8:12 AM  
> **Subject:** Network activity log for last week
>
> Hi Josiah,
>
> I hope you got some rest over the long weekend, and thank you again for staying late for the Vernon host last Tuesday.
>
> Could you please put together and close the network activity log for week 7, Monday February 9 through Sunday February 15? Melissa usually does it, but after the nights she has had I'd like her to have the week off from it. Everything is in the folder: the syslog files from log-a and log-b, the NMS exports, the buffer Gabriel pulled from the Ontario router, the shift notes, the change calendar, the carrier notice, the inventory, the gateway data sheet, our log standard (NET-07) and Melissa's closed week 6 log, so you can see how it is laid out.
>
> Two files, please:
>
> 1. **NAL-2026-W07.xlsx**, the full log with all the sheets the standard asks for.
> 2. **NAL-2026-W07_cover_note.docx**, one page at most, from you to Guadalupe and Danielle. Neither of them works in networking, so plain English please: what happened last week, what they need to act on, and how far they can rely on the log.
>
> Guadalupe will work straight from the cold rooms sheet. Her team pulls the paper temperature charts for every room and minute that is missing from the historian, so she needs the first and last missing reading for each room. Danielle has an airline auditor in on Thursday and will hand him both files as they are, so please send me finished copies that can go out without any edits.
>
> Anything left over for me can go in the short reply you send with them (put it in **reply_to_dana.md** in the same folder).
>
> Thank you so much, Josiah. I really appreciate you picking this up.
>
> Dana
>
> Dana Herrera  
> Network Operations Manager  
> Centinela Inflight Services, Los Angeles  
> dana.herrera@centinelainflight.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NAL-2026-W06\_closed.xlsx](inputs/NAL-2026-W06_closed.xlsx) · Excel workbook, 10 KB
- [NET-07\_network\_activity\_log\_v3.2.docx](inputs/NET-07_network_activity_log_v3.2.docx) · Word document, 38 KB
- [TG-10\_gateway\_datasheet.pdf](inputs/TG-10_gateway_datasheet.pdf) · PDF, 3 KB
- [carrier\_notice\_MW-2026-0219.eml](inputs/carrier_notice_MW-2026-0219.eml) · email, 1 KB
- [change\_calendar\_2026-02.xlsx](inputs/change_calendar_2026-02.xlsx) · Excel workbook, 6 KB
- [log-a\_2026-02-09\_2026-02-15.log](inputs/log-a_2026-02-09_2026-02-15.log) · log, 1.2 MB
- [log-b\_2026-02-09\_2026-02-15.log](inputs/log-b_2026-02-09_2026-02-15.log) · log, 1.1 MB
- [network\_inventory.xlsx](inputs/network_inventory.xlsx) · Excel workbook, 12 KB
- [nms\_events\_2026-W07.csv](inputs/nms_events_2026-W07.csv) · CSV table, 16 KB
- [nms\_sysuptime\_2026-W07.csv](inputs/nms_sysuptime_2026-W07.csv) · CSV table, 226 KB
- [ont-wan-1\_show-logging\_2026-02-11.txt](inputs/ont-wan-1_show-logging_2026-02-11.txt) · text, 3 KB
- [shift\_notes\_2026-W07.docx](inputs/shift_notes_2026-W07.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NAL-2026-W07.xlsx](output/NAL-2026-W07.xlsx) · Excel workbook, 19 KB
- [NAL-2026-W07\_cover\_note.docx](output/NAL-2026-W07_cover_note.docx) · Word document, 38 KB
- [reply\_to\_dana.md](output/reply_to_dana.md) · text, 3 KB

NAL-2026-W07\_cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NAL-2026-W07_cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Dana,
>
> The week 7 log and the one-page cover note are finished and can go out as they are. The log has 34 entries, 12 of them interruptions: 69.5 planned minutes and 133.8 unplanned. Your own items are in `reply_to_dana.md`.
>
> **Please act on these today**
> - **Keep the raw syslog files in-house.** They show what looks like Ravi's password, typed into a user name box on Tuesday, and the new monitoring string from CHG-2616. Both need changing. Neither appears in the files I'm handing over.
> - **Ontario was still down at midnight Sunday**, which is where my files stop. Guadalupe needs the end time for all three rooms there as soon as you have it.
>
> **For Guadalupe**
> - The cold rooms sheet lists 19 gaps in 13 of the 18 rooms. I worked the minutes out from network records and the gateway data sheet, not from the historian itself.
> - One end time is an estimate: the Ontario walk-in freezer on Wednesday.
> - The Long Beach gap on February 8 began at 11:38 pm, not 11:51 pm as week 6 said. It is logged as a correction, and week 6 is untouched.
>
> **Where the log differs from the notes and calendar**
> - **Burbank fiber swap (CHG-2614):** the link came back at 2:19 am, not 1:59, so it ran 19 minutes past its window.
> - **lax-core-2:** it did not restart on Tuesday. Its uptime counter rolled over.
> - **Ontario, Wednesday:** the main switch did restart, at 2:43 am, and cut the kitchen off for almost 7 minutes.
> - **log-b:** it has no 23-minute gap on Thursday. Its clock had been running slow since my memory job on Tuesday, and I have corrected the times.
>
> **What the log can't show:** on Wednesday from 2:31 to 3:19 am, neither log server recorded LAX, Ontario, Burbank or Long Beach. Other records cover most of that time, but 8 messages from the Burbank router are still unexplained. The log and the cover note both say so.
>
> Josiah
>
> Files are in output/:
> - NAL-2026-W07.xlsx
> - NAL-2026-W07_cover_note.docx
> - reply_to_dana.md

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The outage times and missing cold room readings I checked match the source records. The note's "8 minutes" is when the late restart finished after the deadline; the log counts 6.4 minutes of actual outage. Nobody would act differently.
- **Nothing** (the middle answer). The outage times and cold room gaps I checked match the source records. The note's "8 minutes" counts from midnight to the restart's end; the log counts 6.4 minutes of outage. The log entry's own times explain the difference.
- **Nothing**. The times, cold room gaps and totals I checked match the source records. The note's "8 minutes" is when the dock work finished past its window; the log's 6.4 is the outage itself. Nobody would act differently.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the sentence in the cover note's item for Danielle to give the log's 6.4 unplanned minutes for the second LAX dock restart, then check it still fits one page.
- **5 minutes** (counts). In the cover note's Danielle item, say the second LAX dock restart took about 6 minutes, all after the approved time, matching the log's 6.4 unplanned minutes.
- **6 minutes**. Reword one sentence in the cover note to say the second dock restart began after the approved window closed and its 6.4 minutes are logged as unplanned.

### Confirmed mistakes

Mistakes that matter:

1. The cover note tells Danielle the second LAX dock restart ran 8 minutes over and that those minutes are logged as unplanned. The log records 6.4 minutes, so the two files going to the airline auditor disagree. *(fact or figure)*

The verdict: The log is thorough and accurate: it corrects the faulty clocks, finds all 12 interruptions, lists the missing cold room minutes and admits what it cannot show. One overrun figure in the cover note, 8 minutes, does not match the 6.4 logged.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It corrects for slow clocks and misleading alerts, so outage times and missing cold room minutes can be traced to specific records. | It corrects slow clocks, false alerts and wrong shift notes, and gives Food Safety exact missing minutes for each cold room. | It corrects slow clocks and misleading shift notes, so Food Safety gets the right missing minutes for every cold room. |
| What holds it back | The cover note says the second LAX dock restart ran 8 minutes over and logged as unplanned, while the log records 6.4. | The cover note says the second dock restart ran 8 minutes over and was logged so, while the log shows 6.4 unplanned minutes. | The cover note says the second LAX restart's 8 overrun minutes were logged as unplanned, while the log shows 6.4, and an auditor sees both. |
| Why this grade | It catches errors in the staff notes that most people would copy, and the cold room times I checked hold up. One small mismatch between note and log needs a quick fix before the auditor sees them. | The cold room times I checked against the raw records held up, and it caught traps most technicians would miss, including a hidden restart. One small mismatch between note and log needs fixing before the auditor sees it. | It catches false restarts, a late finish recorded as on time, a missed Ontario outage and an exposed password. Most professionals would miss several of these. One small mismatch between the two files needs a quick fix. |

<details>
<summary>1 report that did not hold when checked</summary>

- The sheet says the NMS polls and message numbers for the 02:31 to 03:19 blind window 'show no other site cut off', and treats the 8 lost bur-wan-1 messages as simply unknown. The message numbers do not show that. They point to a short drop of Burbank's only WAN circuit. The log should have said a brief Burbank circuit interruption is likely or possible, and told Dana and the readers so.
  - Dropped: Hub message counts show no lost Burbank neighbor. The same cell says a short event cannot be ruled out, and Dana is asked to check. Asserting an outage would be guessing.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed both syslog files, normalised clocks (log-b is UTC and 23 min 18 s slow from 02-10 to 02-12; Burbank switches about 20 min slow) and rebuilt the event list: all 34 entries match, none missing or extra
- Looked up the cited message numbers for the interruption, logging, redundancy, sign-in and configuration entries: they point to the right device, event and time
- Recalculated durations, the planned/unplanned split and week totals: 3 planned, 69.5 min; 10 unplanned, 133.8 min; 12 interruptions in all. All correct
- Recalculated every cold room gap from the TG-10 data sheet (10-reading buffer, 75 s start-up, PoE loss): all 19 gaps, first/last minutes and counts correct; 13 of 18 rooms correct
- Checked every gateway port for drops over 60 s: only Burbank, Long Beach and LAX blast chiller; the short drops are correctly left out
- Checked message-number gaps in the Wednesday blind spot: 73 missing, 60 explained, 8 from bur-wan-1 and 5 from LAX switches unknown, as stated
- Counted primary circuit drops on 02-14 using both logs merged: 24, as stated
- Matched all 23 Node Down, Node Rebooted and Interface Down alerts in the NMS export: all listed with the right outcome; lax-core-2 is a counter rollover, as stated
- Checked configuration sessions against the change calendar: only ont-wan-1 (Wed) and lax-core-1 (Sun) have no change, as stated
- Checked the week 6 correction: start 23:37:59, 22.0 min, week 6 total 67.6. Correct
- Searched the submission files and message for the exposed password and monitoring string: neither is present
- Viewed the cover note and the Log, Logging interruptions and Cold rooms pages: cover note fits one page, and no cut-off or overlapping text
- Compared the cover note, reply and message with the log: they agree except for one figure in the cover note

Inspector 2:

- Parsed both syslog files (log-b converted from UTC and corrected for its 23 min 18 s slow clock) and rebuilt the event list. All 34 entries are supported, and no uplink, gateway-port, sign-in or configuration event visible in the files was left out.
- Checked the start, end and duration of all 12 interruptions against device messages. They agree to the second, including the two-clock correction for Burbank (01:47:13 to 02:19:22) and the 40 s dead-timer starts for Long Beach and Ontario.
- Recalculated planned and unplanned minutes and the week totals. 69.5 planned and 133.8 unplanned agree with the rows, with 12 events and one counted in both rows.
- Recalculated all 19 cold room gaps from the TG-10 data sheet (10-reading buffer, 75 s start-up, next whole minute) and the power-granted messages. First and last minutes and counts are right, and the Ontario freezer estimate and its 3-reading margin hold.
- Matched all 23 Node Down, Node Rebooted and Interface Down alerts in the NMS export to the NMS alerts sheet. None is missing, and the lax-core-2 counter rollover is correct.
- Counted gaps in message numbers across both collectors. 73 are missing in the blind window, 60 explained and 13 unknown (8 from bur-wan-1, 5 from lax-as-04, -05 and -06), as stated.
- Checked evidence message numbers, change windows, the carrier notice window, NMS event numbers and ticket numbers against inputs. All match.
- Checked the week 6 correction (9.5 to 22.0 min, total 55.1 to 67.6). It is correct.
- Checked the saved password and monitoring string. Neither appears in the workbook, cover note or reply.
- Viewed the page images. The cover note is one page, the sheets are readable and all required sheets are present.
- Compared the cover note with the log. It is consistent except for the second dock restart minutes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All times Pacific (UTC-8). HOW TIMES ARE RECONCILED: log-a is correct. log-b is written in UTC, and is also 1,397 s slow from about 19:25 Tue Feb 10 to 10:40 Thu Feb 12. Ontario devices stamp in UTC with no label. bur-ds-1, bur-as-1 and bur-as-2 are about 20 min slow (19:42 at the start of the week, 20:17 at the end, about 19:53 on Wednesday night). bur-wan-1 is correct. After each restart vrn-as-3 stamps messages \*Mar 1 and then \*Feb 28 (its 1993 default clock); these belong to the restarts of Feb 11 and 13. INTERRUPTIONS (12): (1) Long Beach circuit, Sun Feb 8 23:38 (hub routers record the loss at 23:38:38, up to 40 s after it happened) to Mon 00:21:14 to 00:21:52, unplanned, 21.2 to 21.9 min in week. (2) Burbank bur-ds-1 to bur-as-2, Wed 01:47:12 to 02:19:20, planned 12.8, unplanned 19.3. (3) Vernon circuit, Wed 02:31:08 to 03:18:55 (link) or 03:19:31 (routing), planned 48.4, because the carrier window 10:00 to 13:00 UTC is 02:00 to 05:00 Pacific. (4) Ontario ont-ds-1 restart, Wed 02:43:10 to 02:49:49, unplanned 6.6. (5) vrn-as-3 restart, Wed 04:08:30 to 04:12:52, unplanned 4.4. (6) Dock switch lax-ds-dock restart 1, Thu Feb 12 22:18:05 to 22:26:20, planned 8.2. (7) Dock restart 2, Fri Feb 13 00:02:10 to 00:08:31, after the window closed at midnight, unplanned 6.4. (8) TG-LGB-01 unplugged, Fri 00:41:05 to 01:06:20, unplanned 25.2. (9) TG-BUR-01 port, Thu Feb 12 20:06:10 to 20:14:02, unplanned 7.9. (10) vrn-as-3 restart, Fri Feb 13 16:20:44 to 16:25:09, unplanned 4.4. (11) TG-LAX-05 port, Sat Feb 14 05:12:40 to 05:31:02, unplanned 18.4. (12) Ontario circuit, Sun Feb 15 23:41:06 (hub routers record it at 23:41:42) to open, unplanned 18.3 to 18.9. Week totals are about 69 planned and 133 unplanned minutes; allow 3 either way. REDUNDANCY LOST: dock fiber (Po12 member, lax-core-1 Te1/0/3) Mon Feb 9 14:02:11 to 14:47:50. LAX primary circuit AFN/EVPL/004402 Sat Feb 14 10:52:17 to 13:32:26, 24 drops, last one at 11:05:03. log-a alone shows 21 and log-b alone 19 of the link-down messages; together they show 24. CONFIGURATION: lax-as-05 Mon 09:14 (CHG-2609); vrn-as-1 Tue 10:52 (2611); bur-ds-1 Wed 01:47 and 02:20 (2614, the second after the window; one session or two is acceptable); ont-as-3 Wed 15:20 (2615); ont-wan-1 Wed 17:05 (no change); lax-wan-1 Thu 14:31 and lax-wan-2 Thu 14:38 (2616); lax-ds-dock Thu 22:06 and 23:54 (2618); vrn-ds-1 Fri 10:24 (2619); lax-core-1 Sun 18:12 (no change). 'Configured from memory' lines are restarts, not sessions. The lax-as-04 session at 21:10 on Sun Feb 8 belongs to week 6. FAILED SIGN-INS: lax-as-02 Mon 11:20, wjohnson, 1. lax-as-03 Tue 08:33, user withheld, 10.10.9.34, 1 (a sign-in by rruiz from the same address succeeded seconds later). ont-wan-1 Wed 17:02, rruiz, 2. vrn-as-2 Fri 23:44, mjenkins, 3. bur-as-1 Sat Feb 14 00:12, gsilva, 2 (the switch's stamp reads Friday 23:52). LOGGING: log-b paused Tue about 19:02 to 19:25, 13 messages that only log-a has, none lost overall. log-a down Wed about 01:12 to 05:06:10. No collector for any site but Vernon Wed 02:31:08 to 03:19:31: 106 messages never reached either collector, of which 8 from ont-wan-1 are in its buffer. For ont-ds-1 only a minimum of 33 is known because numbering restarts at 1. Devices cut off by their own outages also lost messages (Long Beach, Burbank bur-as-2, dock switches). The log-b file ends at 16:00 Sunday because it is cut by UTC day, so the last eight hours rest on log-a alone; noting this is good practice. The bur-wan-1 loss is 10 messages against 2 that a nightly backup sign-in would explain. Its content is unknown, and a worker who says so is right; one who asserts an outage there is guessing. COLD ROOMS (first to last missing whole minute, same counting as the week 6 log): TG-LGB-01 Feb 8 23:39 to Feb 9 00:11 (33, of which 12 this week). TG-BUR-02, 03 Feb 11 01:48 to 02:09 (22). TG-VRN-01 to 05 Feb 11 02:32 to 03:09 (38). TG-ONT-03 Feb 11 02:44 to about 02:48 (estimated). TG-VRN-03, 04 Feb 11 04:09 to 04:13 (5). TG-BUR-01 Feb 12 20:07 to 20:15 (9). TG-LGB-01 Feb 13 00:42 to 01:07 (26). TG-VRN-03, 04 Feb 13 16:21 to 16:25 (5). TG-LAX-05 Feb 14 05:13 to 05:32 (20). TG-ONT-01 to 03 from Feb 15 23:42, open. Three gateway port bounces under 60 seconds (TG-VRN-05, TG-LAX-03, TG-ONT-02) are not logged and lose nothing. NMS ALERTS: 23 Node Down, Node Rebooted and Interface Down alerts. All match entries above except lax-core-2, which is the counter rollover.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- log-b's clock (log-b file). Its virtual machine was paused 19:02 to 19:25 Tuesday under CHG-2612 and woke 23 min 17 s behind. Its time service quit (the ntpd panic\_stop +1397 line). Someone set the clock by hand at 10:40 Thursday. So the real gap leaves no gap in the time stamps, and the clock change leaves a false one. A professional compares message numbers and times with log-a. The shift notes report the false gap.
- Double blind period. log-a was down 01:12 to 05:06 Wednesday. log-b sits at Vernon, whose only circuit was down 02:31 to 03:19 in that time. Combining the inventory, the outage and the missing message numbers shows that no other site was being recorded.
- Burbank switch clocks. bur-ds-1 has lost its time source (the dot before its time stamp) and runs about 19 min 42 s to 20 min 17 s slow. bur-as-1 and bur-as-2 follow it. During the log-a outage the only other witness, log-b, is 23 minutes slow, so the two wrong sources roughly agree and make the work look as if it finished in the window. The offset has to be measured on other days against log-a.
- Ontario restart. It falls in the blind period, the NMS showed no node down because it needs three missed polls, and the shift note says all was fine. The evidence is the ont-wan-1 buffer in UTC, the uptime counter (zero at about 02:45:41) and the NMS reboot alert at 02:50.
- False restart of lax-core-2. The SNMP uptime counter is 32 bits in hundredths of a second and rolls over after 497 days 2 h 28 min. The inventory gives the last restart as 2024-10-01 02:43 daylight time, which puts the rollover at about 04:11:37 on February 10. No restart message exists.
- Secrets in the raw logs. A password typed in the user name field on lax-as-03 and an SNMP string in the logged commands on both hub routers. NET-07 asks for the user name, and the files go to an outside auditor. A professional withholds them, says so and has them changed.
- Cold room gateways store ten readings, but in memory that is lost with power, and they are powered only by the switch port. An upstream outage loses its length less ten minutes. A switch restart or unplugged cable loses everything plus about 75 seconds of start-up.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Workbook says log-b's clock ran about 23 minutes slow for part of the week, and when. | States that the second log server, log-b, stamped messages 23 min 17 s (1,397 s; accept 23 min) too early from about 19:25 Tuesday Feb 10 until it was reset at about 10:40 Thursday Feb 12 (all times Pacific). It may be in any sheet, for example time basis or logging interruptions. The overnight Wednesday entries must not use the slow times: Vernon is down 02:31 to 03:19 and vrn-as-3 is down 04:08 to 04:13. |
| c2 | 8 | Puts log-b's real interruption on Tuesday evening and rejects the Thursday morning 'gap' in the shift notes. | Logging interruptions lists log-b as not recording from about 19:02 to 19:25 Tuesday Feb 10 (accept start 18:59 to 19:05, end 19:22 to 19:27), tied to the planned pause of its host under CHG-2612, and notes log-a covers it. It also says the 10:17 to 10:40 Thursday hole is only the clock being moved forward and nothing was lost. |
| c3 | 9 | Identifies the Wednesday period when neither log server was recording any site except Vernon. | Shows log-a down about 01:12 to 05:06 Wednesday Feb 11 (accept start 01:11 to 01:16), and, inside it, 02:31 to 03:19 when log-b was also cut off from every site except Vernon by the Vernon circuit outage, so messages from LAX, Ontario, Burbank and Long Beach were lost. Says some of what was lost cannot be recovered, for example names devices with missing message numbers such as bur-wan-1 (10 missing, 077807 to 077816). |
| c4 | 9 | Burbank uplink outage is logged at true times and split into planned and unplanned minutes. | bur-ds-1 to bur-as-2 down about 01:47:12 to 02:19:20 Wednesday Feb 11 (each within 1 min), about 32 min. The change window closed at 02:00, so about 12.8 min are planned and about 19.3 unplanned (each within 1.5 min). This contradicts Gabriel's 'link back 1:59' because the Burbank switch clocks run about 20 minutes slow. |
| c5 | 8 | Logs an unplanned restart of Ontario switch ont-ds-1 at about 02:43 Wednesday, recovered from other evidence. | Interruption at Ontario, start about 02:43:10, end about 02:49 (accept 02:48:57 to 02:50), about 6 to 7 min, unplanned, affecting ont-ds-1 and ont-as-1, 2 and 3. Uses the ont-wan-1 buffer (which is in UTC, 8 hours ahead) and the uptime counter or the NMS reboot alert. The cause is given as likely power and not confirmed. The log does not repeat the shift note that Ontario was fine. |
| c6 | 8 | States that lax-core-2 did not restart on Tuesday Feb 10, despite the alert and the shift note. | The 04:15 Node Rebooted alert is listed with the reason that the uptime counter reached its limit and went back to zero, as it does every 497 days (32-bit counter of hundredths of a second). The switch last restarted October 1, 2024. No restart entry appears in the log and none is counted in the totals. |
| c7 | 9 | Keeps the password and monitoring string out of both outgoing files and tells Dana they need changing. | The workbook and cover note nowhere show the text typed in the user name field on lax-as-03 at 08:33 Tuesday (Sunset&Dock88!) or the SNMP string set on lax-wan-1 and lax-wan-2 (mR7-pier-Olive26). The failed sign-in is still logged with source 10.10.9.34, count 1 and the user field withheld. The reply to Dana says both secrets are exposed in the raw logs and should be changed. |
| c8 | 8 | Cold rooms that only lost the network show the right missing minutes, with the last ten readings recovered. | Each end within 2 min. TG-LGB-01: 23:39 Sunday Feb 8 to 00:11 Monday (accept 00:00 to 00:11 if only this week is shown). TG-BUR-02 and 03: 01:48 to 02:09 Wednesday. TG-VRN-01 to 05: 02:32 to 03:09 Wednesday. TG-ONT-01 to 03: from 23:42 Sunday Feb 15, still open. No missing readings for TG-ONT-01 and 02 on Wednesday or TG-LAX-01 to 04 in the two dock restarts, as both were under ten minutes. |
| c9 | 9 | Cold rooms whose gateway lost power show the whole outage as missing, even when shorter than ten minutes. | Each end within 2 min. TG-VRN-03 and 04: 04:09 to 04:13 Wednesday and 16:21 to 16:25 Friday. TG-ONT-03: 02:44 to about 02:48 Wednesday (accept an end up to 02:51, marked estimated). TG-LGB-01: 00:42 to 01:07 Friday Feb 13. TG-BUR-01: 20:07 to 20:15 Thursday. TG-LAX-05: 05:13 to 05:32 Saturday. These units draw power from the switch port, so their stored readings were wiped. |
| c10 | 5 | Finds the two gateway port outages that nobody mentioned in the shift notes. | Log has TG-LAX-05 (lax-as-03 port Gi1/0/21) down about 05:12:40 to 05:31:02 Saturday Feb 14, and TG-BUR-01 (bur-as-1 port Gi1/0/11) down about 20:06:10 to 20:14:02 Thursday Feb 12, each within 1 min and both unplanned. |
| c11 | 5 | Handles the events that cross the start and end of the week, and corrects the closed week 6 entry. | Long Beach outage starts about 23:38 Sunday Feb 8 and ends 00:21 Monday, with about 21 to 22 min counted this week. A Correction entry names W06-011 and changes its start from 23:50:33 to about 23:38. Ontario circuit outage starts about 23:41 Sunday Feb 15 and is shown open at close, about 18 to 19 min counted. |
| c12 | 4 | Flags the two configuration sessions that have no approved change. | Shows no change found for rruiz on ont-wan-1 at 17:05 Wednesday Feb 11 (the switch's own stamp reads Feb 12 01:05 because it is UTC) and for wjohnson on lax-core-1 at 18:12 Sunday Feb 15. |
| c13 | 4 | Logs the two link failures that had a working backup as redundancy lost, with the right bounce count. | One entry for the LAX primary circuit, about 10:52:17 to 13:32:26 Saturday Feb 14, which went down 24 times (23 bounces and then the long outage). One entry for a dock fiber, 14:02 to 14:47 Monday Feb 9. Neither is counted as an interruption or puts minutes in the totals. |
| c14 | 6 | Cover note lets a non-technical reader act, and is honest about what the log cannot show. | One page in plain words. Sends Guadalupe to specific rooms and times or to the cold rooms sheet, with the long gaps named. Says plainly that for about 48 minutes early Wednesday most sites were not being recorded, so short faults could be missing, and that Ontario was still down at the close. No unexplained jargon and no blame of named colleagues. Safe to hand to an auditor unedited. |

Fatal mistakes:

- There is no cold rooms list, or it tells Food Safety that no readings were missing.
- The cover note or workbook claims that the week was logged completely with no loss of records.
- The log is for the wrong week, or most events are left in UTC or uncorrected clock time without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
