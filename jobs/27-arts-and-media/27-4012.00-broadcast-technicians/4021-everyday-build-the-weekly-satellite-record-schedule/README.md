# Build the weekly satellite record schedule

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Broadcast Technicians](../README.md) › everyday assignment for O\*NET task 4021

> **O\*NET task:** Schedule programming or read television programming logs to determine which programs are to be recorded or aired.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read two stations' program logs against feed schedules and server inventory, then produce the week's record schedule with receivers and encoders assigned. |
|:---|:---|
| Employer (invented) | Lone Elm Broadcast Services, Dallas, TX |
| To hand over | Excel workbook (record schedule and live events tabs) |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christina Hollis, Master Control Manager  
> **To:** Terry Garcia  
> **Cc:** Sophia Maldonado  
> **Sent:** Thursday, March 19, 2026, 3:22 PM  
> **Subject:** FW: Final logs, week of 3/23, KWTD and KMSV
>
> Terry,
>
> Logs are final. I need the record schedule for both stations tonight by 8:00. Sophia loads the encoders from it overnight and the first record is tomorrow morning.
>
> - Use our MC-12 form, both tabs filled in, saved as one Excel file. MC-07 has the rules and the gear.
> - Cover everything that airs Monday 3/23 through Sunday 3/29, starting with Friday's feeds. Next week's shows that feed on the 27th and 28th go on the next schedule.
> - Jose has IRD-2 out of the rack Tuesday 3/24, 11:00 to 15:00 Central. Plan around it.
> - Tomorrow's own shows are already on the current schedule, on IRD-1 and ENC 1: 03:59 to 04:32, 08:59 to 10:02, and 15:29 to 16:02. Leave those alone.
> - Server inventory is from 3:00 today.
>
> Give every record an IRD or line and an encoder. No blanks for Sophia to work out.
>
> Christina
>
> ---------- Forwarded message ----------  
> **From:** Ama Delgado, Traffic  
> **To:** Christina Hollis  
> **Sent:** Thursday, March 19, 2026, 2:31 PM  
> **Subject:** Final logs, week of 3/23, KWTD and KMSV
>
> Christina,
>
> Rev 3 logs attached for both stations. No more changes coming.
>
> Both stations are repeating their late news overnight Monday through Friday again. KMSV is running the Friday rodeo and the Saturday baseball as repeats Saturday night, and KWTD repeats First Cedar Sunday at 11P.
>
> Feed schedules from Meridian and Cardinal are attached, plus the Pegasus Gate bookings.
>
> Ama
>
> **Attachments:** KWTD_ProgLog_wk032326.xlsx, KMSV_ProgLog_wk032326.xlsx, Meridian_FeedBulletin_26-12.pdf, Cardinal_Feeds_0320-0329.xlsx, PegasusGate_OU_Confirmations.txt, ServerInventory_20260319_1500.csv, MC-07_Record_Scheduling.docx, MC-12_RecordSchedule_FORM.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cardinal\_Feeds\_0320-0329.xlsx](inputs/Cardinal_Feeds_0320-0329.xlsx) · Excel workbook, 10 KB
- [KMSV\_ProgLog\_wk032326.xlsx](inputs/KMSV_ProgLog_wk032326.xlsx) · Excel workbook, 18 KB
- [KWTD\_ProgLog\_wk032326.xlsx](inputs/KWTD_ProgLog_wk032326.xlsx) · Excel workbook, 18 KB
- [MC-07\_Record\_Scheduling.docx](inputs/MC-07_Record_Scheduling.docx) · Word document, 38 KB
- [MC-12\_RecordSchedule\_FORM.xlsx](inputs/MC-12_RecordSchedule_FORM.xlsx) · Excel workbook, 10 KB
- [Meridian\_FeedBulletin\_26-12.pdf](inputs/Meridian_FeedBulletin_26-12.pdf) · PDF, 10 KB
- [PegasusGate\_OU\_Confirmations.txt](inputs/PegasusGate_OU_Confirmations.txt) · text, 3 KB
- [ServerInventory\_20260319\_1500.csv](inputs/ServerInventory_20260319_1500.csv) · CSV table, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MC-12\_RecordSchedule\_wk032326.xlsx](output/MC-12_RecordSchedule_wk032326.xlsx) · Excel workbook, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Christina,
>
> The record schedule for both stations is done: 61 records, each with an IRD or line and an encoder, plus four live events. The first record is tomorrow at 09:59, HHT-1131 on IRD-2 and ENC 3. I checked every record against both logs, the feed schedules, Jose's IRD-2 outage and tomorrow's three existing records, and found no conflicts.
>
> **Five records are on refeeds**
>
> | Show | Record time (CT) | Why not the first feed |
> |---|---|---|
> | YIN-0212 | Tue 13:59 | The 3/18 recording failed QC. |
> | JRC-7149 and JRC-7150 | Wed 04:59 and 05:29 | IRD-2 is out Tuesday. IRD-1 has to take CRW-4120, which has no refeed. |
> | DWS-1355 | Thu 10:59 | Both C-band IRDs are on SNF-0613 and CHC-0522. Their refeeds are too late for air. |
> | HGH-2213 | Sat 07:59 | Dish C is on the rodeo Friday night. It has to move to Galaxy 19 before this record. |
>
> Sunday's softball is on the Live Events tab but isn't recorded, because neither log repeats it.
>
> **For you to decide or pass on**
> 1. **Shows for the weekend of 4/4:** WRV-0319, OCR-0145 and YIN-0213 feed Wed 3/25, and WKT-0608 feeds Thu 3/26. They aren't on these logs, so I left them off.
>    - The first three refeed Tue 3/31.
>    - WKT-0608 refeeds Fri 3/27 at 13:00, when Judge Renata Cole and Quiz Row are also feeding for the next schedule. I'd take its first feed instead: Thu 3/26, 12:59 to 13:32, IRD-2 and ENC 3 are free. Do you want it added?
> 2. **Tomorrow's late news:** W9P-0320 and MTP-0320 aren't among the current-schedule records you listed. If they repeat overnight Friday, please check they're covered.
> 3. **Paid programs for the ingest desk:** two weren't on the server at 3:00. PP-88311 first airs Mon 3/23 at 12:30 CT on KMSV, and PP-88248 airs Tue 3/24 at 03:00 CT on KWTD.
>
> "Prepared by" and the issue time are blank for sign-off, and the Rec and QC initials are blank for the operators. "N/A" under Preset means an SRT line. I widened a few columns on the form so the notes fit.
>
> Files are in /work/output:
> - MC-12_RecordSchedule_wk032326.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every show that needs recording is listed, with correct times, receivers and encoders, and the Tuesday equipment outage is worked around. The blank name and missing issue time in the heading change nothing for the person loading it.
- **Nothing** (counts). Every needed recording is there, with correct times and a receiver and recorder assigned, and I found no clashes. The blank name and issue time in the heading change nothing for the person loading the recorders.
- **Nothing**. Every show that needs recording is listed with correct times, receiver and recorder, with no clashes, and the Tuesday equipment outage is avoided. The missing preparer's name and issue time change nothing about what gets recorded.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The heading on both tabs leaves 'Prepared by' blank and gives the issue date without a time. The form was to be filled in, so Terry Garcia's name and the time of issue should be there. No recording is affected. *(missing)*

The verdict: The schedule can be loaded as it stands: all 61 recordings have correct times, sources and equipment with no clashes, and it plans correctly around Tuesday's receiver outage. The only slip is a form heading missing the preparer's name and issue time.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 61 records carry correct Central times, receivers and encoders with no clashes, including the hard Tuesday outage and Thursday morning conflicts. | All 61 recordings have a correct time, receiver and encoder, with the Tuesday, Thursday and Friday equipment clashes solved and explained. | All 61 recordings have a correct time, receiver and encoder, and the receiver outage and the Thursday and Friday feed clashes are solved and explained. |
| What holds it back | The heading on both tabs leaves the preparer's name and the time of issue blank. | The heading on both tabs leaves the preparer's name and the time of issue blank. | The 'Prepared by' name and the time of issue are left blank in the heading of both tabs. |
| Why this grade | Sophia could load the encoders from it tonight. Every needed show is covered, equipment never double-books, and the traps are solved and explained. Most professionals would slip somewhere across 61 records; this has only a blank heading line. | Sophia could load it tonight as it stands. It converts several time zones correctly, re-records the failed show and avoids every equipment clash. Most professionals would slip somewhere in 61 lines; this only missed a name and time. | The overnight operator can load the encoders straight from it. It avoids the time-zone, equipment-clash and refeed traps that often catch experienced schedulers. The only slip is an unfilled name and issue time, which affects no recording. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every needed recording is listed with correct times, receiver and encoder. Equipment clashes and Tuesday's outage are properly worked around. The encoders can be loaded from it tonight; the questions raised concern matters outside this schedule.
- **Nothing** (counts). Every needed show is scheduled at the right time, with a receiver and recorder assigned and no equipment clashes. First air and deletion dates match the station logs. The open questions concern other weeks or desks.
- **Nothing**. Every needed show is scheduled at the right Central time, with a receiver and recorder assigned and no clashes. Equipment downtime is worked around, deletion dates check out, and the overnight operator can load it as is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule can be used as it stands. All 61 recordings have correct times, sources, equipment, first-air times and kill dates, with no clashes. It works around the receiver outage, explains each repeat-feed choice, and flags the open questions. No mistakes were found.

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
| What it does best | All 61 records have correct times, gear and kill dates, with every equipment clash solved by a workable refeed and explained. | All 61 records have correct Central times, receivers, encoders, first-air and kill dates, with every equipment clash resolved by the right refeed. | All 61 records have a workable receiver and encoder, and the Tuesday outage, Thursday clash and Friday dish conflict are solved correctly. |
| What holds it back | The weekend-of-4/4 shows feeding midweek are left off and raised as a question, and the printed sheet is small to read. | The "Prepared by" and issue time are left blank, and the message leaves the manager a few extra items to read and decide. | The sign-off name and issue time are left blank, and the wide form prints very small. |
| Why this grade | Checked against both station logs, feed times and equipment rules, nothing needed is missing and nothing clashes. Sophia can load it tonight as it stands. Most professionals would slip somewhere among this many time-zone and equipment traps. | I rechecked the schedule against both station logs, the feed lists and the rules and found no errors or double-bookings. Most experienced people would slip somewhere across three time zones and 61 records. It can be loaded tonight. | The overnight operator could load this as it stands. Times, time zones, equipment and expiry dates matched the source files where I checked. It also flags gaps the manager had not asked about, which most people would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the required record list from both logs (KMSV shifted Mountain to Central, after-midnight rows rolled to the next date) and the server inventory: 61 house numbers, exact match with the submission, none missing, extra or duplicated.
- Matched every C-band taped record to the Meridian and Cardinal feeds (Eastern to Central): date, carrier, 1st/Refeed label, 1 min pre-roll and 2 min post-roll all correct.
- Converted the Pegasus bookings from UTC to Central: rodeo, gospel refeed, baseball and softball windows, on/off air times and booking numbers are correct on both tabs.
- Checked live and newscast start/stop times against MC-07 section 3: all correct.
- Checked feed-end to first-air lead (2 hours, or 30 minutes for day-and-date): all records pass.
- Checked encoder overlaps, IRD carrier changes (5 min gap), the IRD-2 outage Tue 11:00-15:00 and the three existing Friday records: no conflicts.
- Checked Dish C moves between Galaxy 16 and Galaxy 19, and the live-window holds on IRD-3 and SRT-3: feasible.
- Recomputed first air (station, date, time CT) and kill date (last play log date plus 7) for all 61 records: all match.
- Checked presets, lengths, titles, start-time order, numbering and the 'also feeds' cross-references in Notes: all correct.
- Checked the reason given for each of the five refeeds and each 'do not miss' note against the feed schedules: all true.
- Checked the message's claims: counts, the 4/4 weekend shows, the WKT-0608 slot on IRD-2 and ENC 3, and the two missing paid programs with their first air times: all correct.
- Rendered the workbook and viewed the pages: form layout kept, nothing clipped or unreadable.

Inspector 2:

- Coverage: worked out the required list from both logs and the server inventory. Got 61 house numbers. The submission has the same 61, with none missing, extra or duplicated.
- Record times: converted all Meridian and Cardinal feeds from ET to CT and applied the 1 min / 2 min rule. All taped records match. Newscast records (+5 min) and live records (5 min before air to window close) are also right.
- Pegasus bookings: converted UTC to CT for the rodeo, gospel refeed, baseball and softball. All dates, windows, satellites and presets match.
- First air: converted KMSV Mountain to Central and after-midnight plays to calendar date. Station, date and time match on all 61 rows, and live programs use the repeat.
- Kill dates: last log date on either station plus 7 days. All 61 match.
- QC lead time: every taped record meets 2 hours before first air, or 30 minutes for day-and-date.
- Gear conflicts: checked for encoder overlaps, IRD carrier changes under 5 min, the IRD-2 outage on Tue 3/24 11:00-15:00, and Friday's existing IRD-1/ENC 1 records. No conflicts.
- Dish C: the Galaxy 16 to Galaxy 19 move between the rodeo and the gospel refeed has enough time. The first gospel feed does clash with the rodeo, as the notes say.
- Refeed choices (YIN-0212, JRC-7149, JRC-7150, DWS-1355, HGH-2213): each reason holds against the feed schedules, and each is explained in Notes.
- Notes: the 'IRD also feeds' cross-references match the actual overlaps, and the 'do not miss' refeed times are correct.
- Form rules: numbering, start-time order, titles, episode descriptions, lengths, sources and presets all match the logs and MC-07.
- Live Events tab: four events with correct windows, air times, stations, lines and record numbers. Newscasts are correctly left off.
- Message claims: the 61-record and five-refeed counts, the 4/4 weekend feeds, the free IRD-2/ENC 3 slot on Thu 3/26, and the two missing paid programs all check out.
- Page images: all three pages are complete, with no cut-off or overlapping text that affects use.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 61 records and four live events are present with a source/line and encoder; feed choices, record windows, the IRD-2 outage, pre-existing Friday records, first-air and kill dates all check out.
- **GPT-6.1 Terra (OpenAI): nothing**. The two-tab schedule supplies the requested record and live-event details, including equipment assignments and explanations for refeeds. The message flags related items outside the requested schedule.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 61 records in total: 48 taped satellite feeds, 10 weeknight newscasts recorded for overnight repeat (W9P and MTP, Mon-Fri), and 3 live events recorded for repeat (RRR-2604, PCB-0328, FCL-0329). Each house number appears once even when both stations carry it.
   - The work **agrees**
2. Not recorded: WRV-0318, OCR-0144, WKT-0607 and HHT-1088 (READY on server), PCS-0329 softball (live, never repeated), all other newscasts, SRV library and FTP programs, shows neither log carries, and next week's episodes. YIN-0212 is QC FAIL, so it is re-recorded from the Tue 3/24 refeed, 13:59-14:32 CT, on IRD-1.
   - The work **agrees**
3. Tue 3/24 IRD-2 outage: Courtroom Weekday CRW-4120 keeps the first feed (11:59-12:32 CT on IRD-1) because it has no refeed that day, so JRC-7149 and JRC-7150 move to the Wed 3/25 refeed, 04:59-05:32 and 05:29-06:02 CT. That morning DWS-1353 must be on IRD-2 and HHT-1133 on IRD-1, since HHT runs to 11:02.
   - The work **agrees**
4. Thu 3/26 morning has three C-band carriers and two IRDs. SNF-0613 (08:59-11:02 CT) and CHC-0522 (09:29-10:32 CT) must take first feeds because their Saturday refeeds end too late for Saturday air (18:30 for 19:00, 22:00 for 22:00). DWS-1355 moves to the refeed, 10:59-12:02 CT, for 15:00 air.
   - The work **agrees**
5. Hometown Gospel Hour HGH-2213 cannot use its first feed (Fri 3/27 19:30-20:30 CT, Galaxy 19) because Dish C is on Galaxy 16 for the rodeo until 21:30. It records from the refeed Sat 3/28 07:59-09:02 CT (1300-1400 UTC) on IRD-3.
   - The work **agrees**
6. Only five records are off the first feed: YIN-0212, JRC-7149, JRC-7150, DWS-1355 and HGH-2213. A search of all feed choices shows this is the only set with the fewest moves that fits the IRDs, dish and encoders.
   - The work **agrees**
7. Live event records in CT: rodeo Fri 3/27 18:55-21:30 on IRD-3 preset 11; baseball Sat 3/28 12:55-17:00 on IRD-3 preset 12; First Cedar Church Sun 3/29 09:55-11:15 on SRT-3. The Live Events tab lists these three plus softball Sun 3/29, on air 14:00-16:30 CT, window 13:30-17:30.
   - The work **agrees**
8. First record is HHT-1131, Fri 3/20 09:59-11:02 CT, on IRD-2 and any encoder but ENC 1. All four encoders are in use 12:29-12:32 CT that day (CRW-4118, JRC-7145, JRC-7146, QZR-2231). Newscasts record 20:59-22:05 CT on SRT-1 and 22:59-23:40 CT on SRT-2.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
