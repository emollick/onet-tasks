# Prepare a manufacturer support request for guidance dropouts

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 18290

> **O\*NET task:** Contact equipment manufacturers for technical assistance, as needed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read two tractors' GPS and modem logs, then complete the manufacturer's support form, dropout list and covering email for a steering unit that keeps losing RTK. |
|:---|:---|
| Employer (invented) | Arroyo Crest Produce Company (grower-packer-shipper), Riverside, CA |
| To hand over | Completed Word support form, Excel dropout list and covering email |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marisol Whitfield, Whitfield Family Farming, San Jacinto  
> **To:** Emeka Lewis, Precision Agriculture Technician, Arroyo Crest Produce Company, Riverside (emeka.lewis@arroyocrestproduce.com)  
> **Date:** Thursday, January 15, 2026, 6:12 AM  
> **Subject:** T1 steering, can you get this to Halden please?
>
> Morning Emeka!
>
> Well, it did it again all day yesterday, even with the SIM cards swapped like you told Lawrence. T1 loses RTK, steering kicks off, he sits there, it comes back. T2 right next door is happy as can be. So yes please, let's go to Halden. They only deal with you folks since the account is yours.
>
> Everything off the USB stick is attached: logs for both tractors, the configs, Lawrence's notes, Halden's blank form, the kit sheet from when you set us up, and a PDF about that update (found it on the stick, maybe useful?).
>
> What I'd love back from you, ready to send:
>
> - Halden's form, filled in, in Word
> - the list of drop-outs they want with it (their Attachment B), in Excel
> - the email to Halden it all goes out with, Word or plain text is fine
>
> I'll read it over with Lawrence tonight, then you can send it tomorrow before the long weekend.
>
> Timing, because they'll ask: we still have blocks 8 and 9 to list, and potato planting starts Monday the 26th. That has to be on RTK, the planter follows the same lines. I'd want T1 right by Friday the 23rd at the latest. And please ask what we do about T2, I do NOT want it catching whatever this is in the middle of planting!
>
> They can log in remotely any weekday after 4, both tractors are parked at the shop with good signal. Lawrence has to turn the key on, so have them go through you and you text him.
>
> Oh, and the seed is here, it looks great. Come see it!
>
> Thank you thank you,  
> Marisol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GR-350\_firmware\_5.2.0\_release\_notes.pdf](inputs/GR-350_firmware_5.2.0_release_notes.pdf) · PDF, 4 KB
- [Halden\_TSR-G\_rev7\_blank.docx](inputs/Halden_TSR-G_rev7_blank.docx) · Word document, 40 KB
- [Kit\_schedule\_GL-2025-041.pdf](inputs/Kit_schedule_GL-2025-041.pdf) · PDF, 4 KB
- [Lawrence\_notes\_T1.txt](inputs/Lawrence_notes_T1.txt) · text, 2 KB
- [T1\_T2\_config\_reports.txt](inputs/T1_T2_config_reports.txt) · text, 3 KB
- [T1\_modem\_log\_0113-0114.log](inputs/T1_modem_log_0113-0114.log) · log, 56 KB
- [T1\_position\_log\_0113-0114.nmea.txt](inputs/T1_position_log_0113-0114.nmea.txt) · text, 947 KB
- [T2\_position\_log\_0113-0114.nmea.txt](inputs/T2_position_log_0113-0114.nmea.txt) · text, 917 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Attachment\_B\_event\_list\_GR35-2503-01184.xlsx](output/Attachment_B_event_list_GR35-2503-01184.xlsx) · Excel workbook, 16 KB
- [Email\_to\_Halden.txt](output/Email_to_Halden.txt) · text, 3 KB
- [Halden\_TSR-G\_GR35-2503-01184.docx](output/Halden_TSR-G_GR35-2503-01184.docx) · Word document, 44 KB

Halden\_TSR-G\_GR35-2503-01184.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Halden_TSR-G_GR35-2503-01184.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Halden_TSR-G_GR35-2503-01184.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marisol, Halden's form, the drop-out list (Attachment B) and the email are ready for you and Lawrence to read tonight. The email still needs Halden's support desk address. It's on our support plan, which wasn't in your files, so I've marked the spot.
>
> **What's wrong with T1**
> - **Cause:** that PDF was useful. T1 updated itself to 5.2.0 on December 17, and it now renews its login to the RTK network every 60 minutes. The network refuses the new login as "already connected" for 5 to 6 minutes, and the steering drops out.
> - **Evidence:** on Tuesday and Wednesday there were 12 renewals and 12 drop-outs. T2 is still on the old version and held RTK through all of them. Halden still has to confirm the cause.
> - **Eucalyptus blinks:** these are tree shading. They're listed separately because Halden wants every drop over 10 seconds.
>
> **What I asked Halden for**
> - **T1:** the file to go back to 5.1.3 by Wednesday the 21st, which leaves time to install and test it by Friday. If they can't, I ask for an exchange receiver by Thursday the 22nd. That backup was my idea, so tell me if you don't want it.
> - **T2:** it's due to get the same update from **February 2**, in the middle of planting. I asked them to hold it back.
>
> **For Lawrence**
> 1. On T2, set System > Updates > Automatic to **Off** now. The form tells Halden we'll do this before February 2.
> 2. Leave the SIM cards swapped.
> 3. Before anything is installed on T1, export its vehicle profile (Setup > Vehicle > Export), because going back erases it.
> 4. If he can, save T2's modem log to the stick by Monday. It only keeps 7 days. Halden may ask for it, and the form says we don't have it yet.
> 5. Until it's fixed, expect a drop about an hour after RTK comes back. He should try to be at the end of a pass by then.
>
> **Please check**
> - The form says nothing else changed on T1 between November 26 and January 12. Is that right?
> - I dated the form Friday the 16th and asked for severity S2. S1 is only for unsafe steering or a tractor that can't be driven.
> - The remote login times are as you gave them. Halden should allow 70 minutes to see a drop, so Lawrence may need to leave the key on that long.
>
> The attachments table on the form runs over from page 4 to page 5, but nothing is missing. The logs, configs and Lawrence's notes from your stick go out with the email too.
>
> Glad the seed looks great!
>
> Files are in /work/output:
> - Halden_TSR-G_GR35-2503-01184.docx
> - Attachment_B_event_list_GR35-2503-01184.xlsx
> - Email_to_Halden.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drop-out times and totals match the raw logs, the cause is well supported, and the requests and dates are right. The support desk address wasn't in the files; Emeka simply enters it when sending.
- **Nothing** (counts). The form is complete, the drop-out list matches the tractor logs, and the email asks for the right fix by workable dates. Halden's address was not in the files, so Emeka simply enters it when sending.
- **Nothing**. The form is complete, the drop-out list matches the tractor logs, and the requests and dates are right. Only Halden's address, which was not in the files, gets filled in when Emeka sends the email.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The form, drop-out list and email match the tractor logs, tie the hourly steering loss to the login renewal, and make clear, dated requests for both tractors. No mistakes found; only Halden's support email address, which was not in the files, remains to be filled in.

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
| What it does best | It traces every real drop-out to the hourly login renewal brought in by the firmware update, backed by exact log times and a healthy comparison tractor. | It ties all 12 real drop-outs to the hourly login renewal added by the update, with every event matching the raw logs. | It pins the fault to the hourly login renewal added in 5.2.0, proves it event by event, and requests the exact downgrade package needed. |
| What holds it back | The email's recipient address is still a placeholder, and the covering email repeats much of what the form already says. | The support desk email address is left as a bracketed placeholder, and nothing outside the email tells the sender to fill it in. | The support desk email address is left as a placeholder, so Emeka must look it up before sending. |
| Why this grade | All sixteen drop-outs match the raw logs, the cause is proven, harmless tree blinks are separated out, and the requests to Halden are specific, dated and protect the second tractor. Few technicians would be this thorough. | The form is complete, and the drop-out list matched my own recount of the logs exactly. It finds the likely cause, asks for the right fix by workable dates, and protects the second tractor. Most technicians would be less thorough. | The form is complete, the drop-out list matches the logs, and tree-shade blinks are separated from the real fault. Requests are dated around the planting deadline and protect the second tractor. Only the recipient's address is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form, event list and email are complete, match the logs and make clear, dated requests. The two small wording slips change nothing Halden would do. The support address, missing from the files, is clearly marked for the sender.
- **Nothing** (counts). The form, drop-out list and email are complete, match the logs, and ask Halden for the right fix by workable dates. The two small wording slips change nothing. Emeka just enters Halden's address when sending.
- **Nothing**. The form is complete, the drop-out list matches the raw logs, and the requests and dates are right. The two wording slips change nothing Halden would do. The support address is typed in when sending.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The form says the second tractor's position log shows it used the same network address and data feed. That log shows only the base station number, 0417; the other two details come from the configuration report. The facts themselves are true. *(fact or figure)*
2. A note under the drop-out list says the highest correction age is the last value before 120 seconds. Two rows show 120 itself, and one stopped at 115 because the receiver was switched off. The figures in the table are right. *(wording)*

The verdict: The form, drop-out list and email are accurate, complete and ready to send once the support address is added. They match the logs, pin down the likely cause and ask for the right fixes. Only two small explanatory notes are slightly wrong.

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
| What it does best | It ties all 12 steering losses to the hourly login renewal added by the update, and asks Halden for the exact fix by workable dates. | It ties all 12 long drop-outs to the hourly login renewal added by the update, and asks Halden for the exact fix by workable dates. | It ties all 12 steering drop-outs to the hourly login renewal added by the update, and asks Halden for the right fix by workable dates. |
| What holds it back | The form is dense, with tables splitting across pages, and the support desk address still has to be filled in before sending. | The form is dense in places, and one entry credits the second tractor's position log with details that come from its configuration report. | The form is dense, with tables splitting across pages, and the email repeats much of it and still needs Halden's address. |
| Why this grade | All three pieces are complete and nearly ready to send. The cause is proven from the logs, tree-shading blinks are kept separate, the second tractor is protected before planting, and only harmless wording slips were found. | All three documents are ready to use once the support address is added. The cause is proven from the logs, harmless tree blinks are separated, the second tractor is protected, and only trivial wording slips were found. | The form, drop-out list and email are complete and nearly ready to send. The cause is proven from the logs, harmless tree blinks are kept separate, and the second tractor is protected before planting. Only trivial wording slips were found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every loss of RTK fixed from the T1 and T2 position logs (all checksums good). All 16 rows match on start, end, duration, lowest quality, satellites, HDOP and correction age.
- Recalculated the totals: T1 15:11:05 and T2 14:39:05 in operation; group C 12 losses / 1:04:20 (7.1%); group S 3 / 2:10; 7.3% overall; longest 06:20. All match, and the workbook formulas reference the right ranges.
- Traced the T1 modem log: 12 renewals, each exactly 60:00 after stream open, with 62 refusals (401). Refusals per event and accept times all match the Login renewals sheet.
- Checked the section 5 ranges: 18-25 satellites, rsrp -97 to -85 dBm, TCP 70-189 ms, RTK back 15-60 s after stream open, T2 correction age no higher than 11 s. All correct.
- Confirmed T2 stayed on RTK fixed through all 12 of T1's group C losses. Correct.
- Checked account, serials, firmware history, SIMs, warranty, plan and addresses against the kit schedule and configuration reports. All correct.
- Checked downgrade, update wave, profile export and modem log retention statements against the release notes. All correct.
- Checked dates and weekdays, the S2 severity choice, remote access terms, the T2 request and the subject line format against the brief and the form. All correct.
- Looked at all page images: no cut-off or overlapping text. The attachments table splits across pages 4 and 5, as the message says.
- Checked completeness: form in Word, event list in Excel and email in text are all present. The missing Halden support address is not in the inputs and is openly flagged.

Inspector 2:

- Rebuilt the event list from both raw NMEA logs (all checksums valid): 12 C and 3 S losses on T1, 1 S loss on T2. Every start, end, duration, quality, satellite count, HDOP and correction age matches Attachment B.
- Recalculated hours in operation (15:11:05 and 14:39:05), time lost (1:04:20 C, 2:10 S, 0:35 T2), percentages (7.1, 0.2, 7.3 and 0.1) and longest losses. All match, and the workbook formulas and ranges are correct.
- Checked the modem log: 12 renewals, each exactly 60 min after stream open; 62 refusals with 401; per-event refusal counts and 200 OK times. All match the Login renewals sheet.
- Checked the form's signal and timing claims: rsrp -97 to -85 dBm in and out of losses, TCP open 70 to 189 ms, 18 to 25 satellites during C losses, T2 correction age no higher than 11 s while fixed. All correct.
- Checked T2 during all 12 of T1's C losses: RTK fixed at every record.
- Checked eucalyptus events by position: T1 events 7 to 9 and the T2 event lie along the same field edge, and cause group S is supported.
- Checked the restart during event 2: one loss, noted as a restart, with two refusals after reboot. Handled as the form asks.
- Checked form sections 1 to 3 against the kit schedule and config report: account, plan, warranty, ship-to address, serials, firmware dates, and SIM now fitted after the swap. All correct.
- Checked release-note points: downgrade by signed package through TSR-G, profile and calibration cleared, wave 2 on February 2, modem log kept 7 days on 5.1.3. All used correctly.
- Checked S2 against the form's definitions, the weekday and date pairs, the January 23 and 26 deadlines, and remote access after 4 pm through Emeka. All consistent with the request.
- Compared the form with the blank: no sections or wording lost, all fields filled, and the subject line follows the required format.
- Viewed the form and workbook page images: nothing cut off or overlapping. The attachments table splits across pages 4 and 5, as the message says.
- Checked the email and message against the form and logs: figures and attachment names agree. The missing Halden support address is not in the inputs and is openly flagged.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. T1 (GR35-2503-01184, fw 5.2.0) has 15 losses of RTK fixed over 10 s on 13-14 Jan: 12 group C (corrections stopped; 6 each day) and 3 group S (windbreak shading: 13 Jan 23:13:00 UTC, 14 Jan 15:16:50 and 15:18:15 UTC; 8-9 satellites, HDOP 2.6-2.7, correction age 2-3 s). T2 (GR35-2503-01191, fw 5.1.3) has 1 loss, group S, 14 Jan 23:06:20 UTC, 35 s.
   - The work **agrees**
2. Group C starts, UTC. 13 Jan: 16:03:05, 17:09:15, 18:14:10, 19:19:20, 21:41:35, 22:46:40. 14 Jan: 16:10:30, 17:16:40, 18:21:45, 19:27:55, 21:30:45, 22:35:55. Durations 4:50 to 6:20; longest is the first on 13 Jan (6:20). The 17:09:15 loss on 13 Jan includes a power-off restart (17:10:40 to 17:11:15) and counts as one loss.
   - The work **agrees**
3. T1 hours in operation are 15:11:05 (7:40:40 + 7:30:25). Time without RTK fixed is 1:04:20 group C + 0:02:10 group S = 1:06:30, which is 7.1% for group C and 7.3% in total. T2: 14:39:05 in operation (7:24:05 + 7:15:00), 0:00:35 lost, under 0.1%. Follows the form's definitions applied to the GGA records.
   - The work **agrees**
4. Pattern: each group C loss follows a 'login renewal start' line in the modem log exactly 60:00 after the last NTRIP stream opened; the timer restarts after lunch and after the restart. The caster then answers 401 'user wdf-t1 already connected' 4 to 6 times until it accepts the login about 5 to 6 minutes after the renewal. RTK fixed is lost about 30 s after renewal, matching the 30 s max correction age. Satellites stay at 18 or more, HDOP 0.8 or less, and LTE stays registered.
   - The work **agrees**
5. Likely cause to put to Halden: the fixed-interval NTRIP login renewal new in firmware 5.2.0 (installed automatically 17 Dec 2025), apparently logging in again while the caster still holds the old session. Last known good 26 Nov 2025 on 5.1.3; first seen 12 Jan 2026. T2 on 5.1.3, with the same hardware revision C, network, mount point and correction settings, is unaffected. This is a strong inference for Halden to confirm, not proven.
   - The work **agrees**
6. Already ruled out: SIM (swapped 14 Jan, fault stayed with T1; T1 now holds ICCID 8901260407321184536), antenna cable (reseated 12 Jan), restart as a cure, satellite view, IVRN outage (status page green, T2 fixed at the same times), and shared login (wdf-t1 and wdf-t2 are separate).
   - The work **agrees**
7. Severity S2: repeated loss, hand steering does not hold accuracy, and RTK work is under way with planting from 26 Jan 2026, 11 days after the request. Subject line order: AC-20617 / GR35-2503-01184 / S2 / short description. Priority plan to 30 June 2026; warranty to 17 March 2027.
   - The work **agrees**
8. Requests to Halden: confirm the defect; issue a signed 5.1.3 downgrade package for GR35-2503-01184 (or a fix, or a way to turn renewal off) so T1 works by Fri 23 Jan; say when a permanent fix is due. Keep T2 on 5.1.3: its config shows automatic updates On and 5.2.0 pending from 2 Feb 2026 (wave 2), so Automatic must be set Off before then. Export T1's vehicle profile before downgrading, because the downgrade clears the profile and steering calibration.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
