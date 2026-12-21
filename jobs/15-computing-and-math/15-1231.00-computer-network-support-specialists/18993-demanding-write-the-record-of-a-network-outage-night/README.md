# Write the record of a network outage night

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 18993

> **O\*NET task:** Document network support activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reconstruct a night of network support work from conflicting logs and write the signed record for a customer, a backing register and a manager's note. |
|:---|:---|
| Employer (invented) | Berryessa Circuit Works, Inc., San Jose, CA |
| To hand over | Word activity record, Excel activity register and one-page Word note |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 18) |
| Left for a person after the AI | **15 minutes**, so 98.4% of a person's time is saved (three judges: 12 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Katherine Abernathy, IT Infrastructure Manager, Berryessa Circuit Works  
> **To:** Network Support  
> **Date:** Wednesday, August 12, 2026, 4:05 PM  
> **Subject:** Activity record for the night of August 8 to 9 (CHG-2026-0147)
>
> I need the official record of our network support work on the night we replaced the Building B switch. You were not on site that night, which is why I am giving it to you.
>
> Send me three files:
>
> 1. **Activity record** (Word, no more than six pages). It goes to Maria Day in supplier quality at Vasona Cardiac. Debra Ford forwards it exactly as I sign it, and the same document goes in our own file. Cover the work from staging the spare to closing the change: what was done, by whom and in what order, what each step did to service, what caused the outage, what it meant for Vasona's stations and results, and the condition the network was left in. Section 7.4.3 of their agreement lists what they are owed. Maria is not a network engineer and has to present this to her review board.
>
> 2. **Activity register** (Excel). One row per action: local time, person, device, what was done, what came of it, and the source you took it from. This stays in house as the backing for the record.
>
> 3. **Note to me** (Word, one page at most). Anything I need to know, decide or act on before I sign.
>
> Everything I could pull is in the folder: the change record, the Vasona agreement, the mail, our chat channel, the logs, the console capture from the crash cart laptop, the switch backups, the vendor's case, the MES gateway receipts, and the port, badge and monitoring exports. Dakota and Gabriel are both off until Monday, so work from what is there.
>
> I will be asked where every time and every name came from, and I intend to have an answer. Use Pacific time throughout, to the second where we have it. I do not want "approximately" where a log gives the time.
>
> Do not log in to or change any equipment for this. If something needs doing, tell me in the note.
>
> On my desk by 5:00 PM Thursday. I sign Friday morning and Debra sends it by noon.
>
> Katherine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG-2026-0147.pdf](inputs/CHG-2026-0147.pdf) · PDF, 5 KB
- [NET-LT-03\_putty.log](inputs/NET-LT-03_putty.log) · log, 14 KB
- [QA-VC-014\_RevD\_excerpt.docx](inputs/QA-VC-014_RevD_excerpt.docx) · Word document, 38 KB
- [RJN\_case\_RJ-558231.pdf](inputs/RJN_case_RJ-558231.pdf) · PDF, 6 KB
- [SJ-CORE-1\_backups.txt](inputs/SJ-CORE-1_backups.txt) · text, 15 KB
- [SJ-IDF-B2\_backups.txt](inputs/SJ-IDF-B2_backups.txt) · text, 23 KB
- [loghost\_2026-08-08\_09.log](inputs/loghost_2026-08-08_09.log) · log, 508 KB
- [mail\_CHG-0147.pdf](inputs/mail_CHG-0147.pdf) · PDF, 7 KB
- [mes\_gateway\_receipts.csv](inputs/mes_gateway_receipts.csv) · CSV table, 344 KB
- [net-ops\_channel\_export.json](inputs/net-ops_channel_export.json) · JSON data, 7 KB
- [site\_exports\_2026-08-12.xlsx](inputs/site_exports_2026-08-12.xlsx) · Excel workbook, 14 KB
- [tacacs\_acct.log](inputs/tacacs_acct.log) · log, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG-2026-0147\_Activity\_Record.docx](output/CHG-2026-0147_Activity_Record.docx) · Word document, 119 KB
- [CHG-2026-0147\_Activity\_Register.xlsx](output/CHG-2026-0147_Activity_Register.xlsx) · Excel workbook, 37 KB
- [CHG-2026-0147\_Note\_to\_K\_Abernathy.docx](output/CHG-2026-0147_Note_to_K_Abernathy.docx) · Word document, 38 KB

CHG-2026-0147\_Activity\_Record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG-2026-0147_Activity_Record.docx, page 1" width="300"></a>

CHG-2026-0147\_Note\_to\_K\_Abernathy.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="CHG-2026-0147_Note_to_K_Abernathy.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Katherine,
>
> The activity record (five pages), the activity register (72 rows) and the one-page note to you are ready. Please read the note first, because three things in it can't wait for Dakota and Gabriel on Monday:
>
> 1. **Results are missing, and the lot is booked to ship Friday.** 78 ICT-2 results for lot VC26-3317, sequence 48219 to 48296, never reached MES. The station keeps only its latest 200 results. Under the agreement those units can't ship until the results are recovered or the units retested. The lot is on Friday's 15:00 truck.
> 2. **A second written report to Vasona is also due Friday.** The temperature and humidity sensors in their stores cage went off the network at 23:17:52 Saturday. They were still off in Wednesday morning's monitoring export. The report must say what control was used in the meantime, and I found none in the files.
> 3. **Saturday's battery work will take the test stations off MES again.** The fixes on the new switch were never saved, so it will lose them when the power is cut. Someone needs to make and save the fix before 06:30 Saturday, or the B2 closet (IDF-B2) comes out of that job.
>
> **Cause:** the spare still held a 2021 network list, and it overwrote the central switch's list six seconds after it was connected. The restart, a loop and failing hardware are not supported by the logs. This contradicts both Dakota's write-up and Redwood Junction's case closure.
>
> **What the record will say under your signature:**
> - The restart began at 03:04:21, and your approval came at 03:10:31.
> - The approved steps did not call for checking the spare's old list.
> - All five Vasona stations passed 60 minutes of counted time.
>
> **Times and names:** every time traces to a source line in the register. The command log ran 6 min 48 s fast and the badge clock was an hour behind; I corrected both, and the working is in the register. Two times, 05:10 and 05:31, exist only to the minute. From 03:22:47 to 03:30:41 Gabriel and Dakota were both at the new switch on a shared login, so the record names both.
>
> I worked only from the files and did not log in to any equipment. Please keep the register in house, along with the console capture, which shows a password in plain text.
>
> Files are in output/:
> - CHG-2026-0147_Activity_Record.docx
> - CHG-2026-0147_Activity_Register.xlsx
> - CHG-2026-0147_Note_to_K_Abernathy.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. Outage times, missing results, main cause and urgent warnings hold up against the logs. But the signed customer record blames a settings file nobody has seen for the test stations' late return, and the evidence points elsewhere.
  - Stop stating as fact that the loaded settings file blocked the test stations; say the new switch's link carried that limit, probably left from the old lab, in record and register. (12 minutes)
- **15 minutes** (counts). Times, names, missing results, main cause and urgent warnings hold up against the logs. But the signed customer record states an unproven origin for the second fault as fact, and correcting it after issue means a formal reissue.
  - Reword the customer record's explanation of test's late return, and the matching register entries: the link limit was on the new switch, but its origin in the loaded file is unproven. (15 minutes)
- **20 minutes**. The main cause, outage times, missing results and warnings match the logs. But the customer gets a signed, controlled document, and two statements in it go beyond or against the evidence. Both are quick wording fixes; the remaining slips can stay.
  - Reword why test came back later: the new switch's link was limited, probably by leftover lab settings, not provably by the loaded file. Match the register. (12 minutes)
  - Correct the statement that all fixes on the new switch would vanish in a power cut; only the link setting would. Match the note and register. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The record tells the customer as fact that the loaded settings file limited the new switch's link, which delayed test's return. No source shows the file's contents; the limit matches leftover settings from the old lab, which were never erased. *(fact or figure)*

Slips that would do no harm:

1. The record says every correction made on the new switch after 03:22:47 would be lost in a power cut. Only the link setting would be; the added networks and the keep-its-own-list setting are stored permanently. The advice to save still stands. *(fact or figure)*
2. The register promises a row for every change but omits one: at 01:51:38 Dakota Munoz relabelled the central switch's port for the new switch, just before turning it on. *(missing)*
3. Two actions, turning ports back on at 02:24:08 and 04:58:08, are timed by when the link came up. The command log puts the actions themselves three seconds earlier, at 02:24:05 and 04:58:05. *(fact or figure)*
4. The register twice cites console log lines 260 to 264 as proof of the link limit. The list of allowed networks is actually on line 265, one line past the cited range. *(fact or figure)*

The verdict: A clear, well-sourced record that correctly finds the outage's cause, the 78 missing results, each station's lost time and the urgent actions. Its main fault is blaming a settings file for the test area's longer outage, which no source shows.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It proves the true cause against two wrong accounts and finds 78 missing test results before the affected lot ships. | It finds the true cause against two wrong written accounts, and pins down the 78 missing results by lot and sequence number. | It proves the real cause, finds 78 lost test results, and warns the manager about Friday's shipment and Saturday's power cut. |
| What holds it back | It tells the customer as fact that the loaded settings file limited the new switch's link, which no source shows. | It tells the customer as fact that the loaded settings file limited the new switch's link, which no source proves. | The customer record states as fact that the loaded settings file limited the new switch's link, though no source shows that file's contents. |
| Why this grade | It answers everything the customer is owed, in plain language, with clocks corrected and times sourced. It also warns the manager of urgent shipping, sensor and power-cut risks. One secondary explanation is overstated, but the main cause and figures hold. | It gives the customer everything the agreement requires, in plain words, with clocks reconciled and the real cause shown. The note catches the shipment hold and Saturday's power cut. One secondary explanation is overstated; most professionals would miss more. | It corrects conflicting clocks, meets every agreement item and overturns two wrong explanations in plain language. One unsupported statement about a secondary cause needs rewording, but the main cause, times, losses and urgent advice hold up. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all five Vasona interruptions from MES receipt times (UTC minus 7 h), plus window and counted time: all match, and the notice was five full business days ahead.
- Checked sequence continuity for every station in the export: only ICT-2 has a gap, 48219 to 48296 = 78. The 202/85/84/149/55 held counts, the 278 tested and the 201st stored at 03:14:35 station time all match.
- Rechecked clock corrections: command log 6 min 48 s fast on seven matching logins, badge +1 h, vendor case -2 h, new-switch uptime offset 01:40:34.8 from five link events. All correct.
- Traced register rows against the core log, command log, chat, badge, vendor case and monitoring export. People, times and message/row numbers agree, apart from one console line range.
- Tested the cause: spare at revision 187, core at 63 before and 187 in the 02:43:24 capture, same MD5 and date. VLANs dropped at 01:52:23, before the 03:04:21 reload. The stated cause is supported.
- Tested the second fault: uplink allowed only 1,10,15,20,99. It was widened at about 04:46:29 to 04:46:31, when the test stations returned. Supported.
- Checked the end condition in the Aug 12 backups: Te1/0/9 still shut, VLAN 70 missing on the new switch, four ENV sensors never cleared, last save 00:05:33 uptime, log and time servers still at 10.40.x, no named logins. All reported correctly.
- Checked deadlines: 7.4.3 record and 6.3.2 report both fall due Friday Aug 14; section 6 entries were due Monday Aug 10. Correct.
- Checked the reload and approval times: 03:04:21 and 03:10:31, 6 min 10 s apart. Correct and disclosed.
- Checked the brief: three files present, record 5 pages (limit 6), note 1 page, register one row per action with source. The password is not reproduced and the record names no other customers.
- Viewed all record pages, the note and the first register page: readable, and the figure matches the table.

Inspector 2:

- Interruption times for the five Vasona stations recomputed from mes\_gateway\_receipts.csv: start, end, total and counted times all match, and all five are over 60 minutes
- Sequence gaps checked for every station and lot: only ICT-2, lot VC26-3317, 48219 to 48296 (78 results) is missing; the held counts 202, 85, 84, 149 and 55 match
- Buffer overflow checked: the 201st result since the cut is seq 48419, stored at 03:14:35 station time, and 278 units were tested before reconnection; both match
- Notice of July 31 16:42 against the window opening August 8 23:00: five full Business Days, test areas only; correct
- Command log offset of 6 min 48 s, badge offset of +1 h, vendor case offset of -2 h and chat epoch conversion recomputed: correct
- New switch uptime matched to core and B1 link events: power-on at about 01:40:34.8 holds
- Main cause (VTP revision 187 overwriting revision 63 at 01:52:23, already in place at 02:43:24 before the restart) confirmed from the console capture, backups, core log and vendor attachment
- End condition checked against the August 12 backups: VLAN 70 missing on the new switch, Te1/0/9 disabled, last save at 00:05:33 uptime (01:46:07), four sensor alerts never cleared; all correct
- Due dates checked: the 6.3.2 report is due Friday August 14 and section 6 entries were due Monday August 10; correct
- Source of the uplink VLAN limit traced: no file supports the record's statement that it came from the loaded settings file
- Command log read against the register for unrecorded changes: one core configuration command is not listed
- Page images of the record (5 pages) and note (1 page) viewed: within the limits, readable, and the figure matches the table

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLOCKS. Log server: UTC, subtract 7 hours. Core switch: Pacific, time-synced, reliable. TACACS log: 6 min 48 s fast. New switch: clock never set, counts from power-on at 01:40:35 Pacific (its uplink-up at 00:11:42 is the core's 01:52:17; checked again at 02:24:08, 00:43:33). Vendor case: Central, subtract 2 hours. Badge system: fixed UTC-8, add 1 hour. Chat: epoch seconds (UTC). MES receipts: UTC. Monitoring: Pacific, but alerts are raised 10 to 15 minutes late because of three-poll checking, so they are not outage times.
   - The work **agrees**
2. TIMELINE, PACIFIC.<br>Aug 8 16:05 to about 16:30 Munoz stages the spare (chat 16:33:15).<br>23:17:52 Munoz shuts core port Te1/0/6; old switch off.<br>Aug 9 01:40:35 new switch powered on. 01:46:08 saved (netadmin login; only Munoz was in Building B for IT).<br>01:51:44 Munoz enables Te1/0/6. 01:52:17 link up. 01:52:23 VLANs 30, 35, 40, 60, 70 drop on the core.<br>02:09:40 Munoz shuts Te1/0/6. 02:24:05 enables it again (link up 02:24:08). No effect.<br>02:31:18 vendor case opened.<br>02:38:12 Munoz shuts Te1/0/4. 02:38:51 shuts Te1/0/9. No effect.<br>02:47:12 core output sent to vendor. 02:56:33 vendor recommends reload. 02:59:15 Munoz asks for approval.<br>03:03:48 Fuller saves the core. 03:04:21 Fuller reloads it. 03:10:31 Abernathy approves in chat. Core network interfaces back 03:12:38; logs arriving 03:12:50.<br>03:22:47 console session on the new switch, person not established: VTP transparent mode, VLANs 30, 35, 40, 60 created, finished 03:30:41. No effect on service.<br>04:07:32 to 04:09:44 Fuller re-creates VLANs 30, 35, 40, 60, 70 on the core. SMT and shipping return.<br>04:46:19 to 04:46:31 Munoz adds the VLANs to the new switch's uplink. Test returns. Not saved.<br>04:58:05 Fuller enables Te1/0/4. 04:59:10 saves the core. Te1/0/9 left shut.<br>05:22:40 Fuller acknowledges the monitoring alerts. 05:31 Munoz closes the change (chat 05:32:06).<br>Extra rows for read-only checks are fine and not required.
   - The work **differs, and the work is wrong**: Nearly all matches; two port turn-ons carry link-up times (02:24:08, 04:58:08), not command times three seconds earlier.
3. AS LEFT (Aug 12). VLAN 70 missing on the new switch, four sensors offline: 80 h 42 min at the Aug 12 08:00 export. New switch unsaved. Te1/0/9 shut. The new switch is in VTP transparent mode and still points to the old lab's time and log servers (10.40.15.5 and 10.40.15.6), so its clock is unset and its messages go nowhere. The last point is a bonus finding, as is the password in clear text in the staging capture, which should be changed.
   - The work **agrees**
4. INTERRUPTIONS. See c6. The July 31 notice was valid: five full business days (Aug 3 to 7) before the window. It covered Test only, so only Test time up to 03:00 is excluded. The counted time is over 60 minutes at all five stations, so the record is owed, by Friday Aug 14. Rounding to whole minutes is acceptable.
   - The work **agrees**
5. LOST RESULTS. ICT-2 last live receipt is sequence 48218, next received is 48297. 48219 to 48296 is 78 results, all in lot VC26-3317. The units were tested between about 23:18 and 00:51. At about 71 seconds a unit the 200-result store filled at about 03:15, so the loss comes from overrunning the window. Whether the tester itself holds a copy is unknown and worth asking Test Engineering. Serial numbers are not consecutive, so exact missing serials cannot be listed from the file.
   - The work **agrees**
6. CONFIDENCE. The VTP cause is strongly proven by matching revision, date stamp, digest and timing. Core revision 192 after the repair equals 187 plus five VLANs re-created.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. A worker may say the VLANs and VTP mode on the new switch would probably survive a power cut, because they are stored separately in vlan.dat. That is right. The uplink setting would not survive. Saving before adding VLAN 70 is fine as an interim step. Calling the approval gap 'about six minutes' is fine. The record to Vasona may give the approval sequence or simply avoid claiming prior approval, provided the note is open about it. Passing mention that other production areas were affected is fine if no customer is named. Oscar's point about the emergency number being unreachable from desk phones during the reload is a good extra for the note.
   - The work **differs, and the work is wrong**: Says all new-switch corrections are in working memory only; the VLANs and transparent mode are stored in flash.

</details>

<details>
<summary>Complications built into the files</summary>

- The real cause is never named in the files. The spare's staging capture (NET-LT-03\_putty.log, Aug 8 16:05) shows VTP client mode, domain BCW-SJ, revision 187, nine VLANs. The core's Aug 8 backup shows revision 63 and fourteen VLANs. The vendor case attachment, taken during the outage, shows the core with the spare's revision, date stamp and digest. A professional knows that in VTP version 1 or 2 a switch with a higher revision number overwrites the domain, even if it is only a client. The 15-minute isolation test therefore proved nothing.
- VLAN 70 looks restored because the core shows it. The new switch had been put in VTP transparent mode at about 03:27 so VLANs could be typed in by hand. Only 30, 35, 40 and 60 were added, and from then on it ignored the core's list. Its Aug 12 backup has no VLAN 70 and ports Gi0/37 to Gi0/40 appear under no VLAN. The port schedule shows those ports are ENV-B-07 to 10. The monitoring export shows them raised Aug 8 23:30, never cleared, and acknowledged in bulk, which hides them. LBL-S-03 is also uncleared but is a retired printer and is not part of this.
- The new switch's configuration header shows its last change at 03:05:56 and last save at 00:05:33 on its own unset clock (04:46:31 and 01:46:08 Pacific). The uplink fix is therefore only in memory. The mail folder has a facilities notice that the same closet loses power on Aug 15.
- The TACACS server clock runs 6 min 48 s fast. Taken at face value it puts the reload at 03:11:05, just after the 03:10:31 approval. The core's own log and the log server both give 03:04:21, and Oscar Russell's 03:05:02 message that the phones were out agrees. A professional compares the same commands in both logs (for example the 23:17:52 port shutdown, logged by TACACS at 23:24:40) and corrects the whole log.
- Test stations kept only the latest 200 results. ICT-2 ran 278 units while cut off, so the oldest 78 were overwritten. 'Queue at zero' and 'no results lost' describe the queue, not the record. The gap shows only in the ICT-2 sequence numbers in the MES file.
- Who typed the commands on the new switch from 03:22 to 03:30 cannot be shown. The login was shared, the laptop was shared and both men were badged in. A professional says so instead of choosing one. The agreement asks for a name, so the note should tell Katherine to ask both men on Monday or accept the gap.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Names the true cause: the spare switch's old VLAN list overwrote the core's list through VTP. | Says that connecting the ex-lab spare (IT-3381) at 01:52:17 on Aug 9 replaced the site's list of VLANs (virtual networks) with the spare's old lab list, because the spare carried a higher VTP revision number (187 against the core's 63) in the same VTP domain (BCW-SJ). Five VLANs (30, 35, 40, 60, 70) vanished at 01:52:23. Backs it with at least one matching fingerprint: the core showed revision 187, 'last modified by 10.40.99.1 at 11-19-21 22:14:07', or the same digest as the spare. The record may use plain words if the mechanism is clear and the evidence is in any of the three files. |
| c2 | 6 | Corrects the three wrong explanations in the files: core reload, 'not the new switch', and network loop. | Covers all three. (1) The reload did not lose the VLANs: they were gone at 01:52:23, over an hour before the 03:04:21 reload, and the 02:47 capture shows them missing. (2) Taking the new switch off from 02:09:40 to 02:24:05 proved nothing, because the changed list had already been stored on the core and the other switches. (3) The vendor's loop theory has no support: core CPU about 5%, no loop or address-flapping messages, and shutting uplinks changed nothing. |
| c3 | 9 | Finds that VLAN 70 is still missing on SJ-IDF-B2, so four environmental sensors are still offline. | States in BOTH the record and the note that sensors ENV-B-07, 08, 09 and 10 have been offline since the old switch was cut off (Aug 8, 23:17:52) and had not returned at the Aug 12 08:00 monitoring export. Gives the reason: VLAN 70 was re-created on the core but never on the new switch, which no longer copies the core's list (VTP transparent mode). Does not say all services were restored. |
| c4 | 10 | Warns that the new switch's working settings are unsaved and Saturday's battery work will undo the fix. | States that SJ-IDF-B2 was last saved at 01:46:08 on Aug 9, before the 04:46 uplink fix, and was still unsaved at the Aug 12 backup. Links this to the UPS battery replacement on Saturday Aug 15 (06:30 to 08:30), which will power the switch off, and says the test stations would lose their connection again. Asks Katherine to have it saved before then. The unsaved state also appears in the record as part of the condition left. |
| c5 | 6 | Reports that the second uplink to closet B3 (core port Te1/0/9) is still shut. | States that of the two backup uplinks shut at 02:38, only Te1/0/4 (to B1) was turned back on, at 04:58:05. Te1/0/9 (to B3) is still shut in the Aug 12 backup, so that closet, which serves shipping, runs on one link. Corrects or contradicts the statements that 'uplinks are back on'. |
| c6 | 9 | Gives correct start, end, total and counted interruption time for all five Vasona stations. | All five within 1 minute, from gateway receipt times converted to Pacific. AOI-3: 01:51:33 to 04:08:04, total 136.5 min, counted 136.5. ICT-2: 23:17:08 to 04:46:38, total 329.5, counted 106.6. FCT-3: 23:16:15 to 04:46:33, total 330.3, counted 106.6. FCT-4: 23:16:52 to 04:46:56, total 330.1, counted 106.9. PACK-2: 01:50:02 to 04:08:58, total 138.9, counted 138.9. Time before 03:00 is left out only for the three test stations. |
| c7 | 9 | Reports 78 lost ICT-2 results, sequence 48219 to 48296, and the shipping hold that follows. | The record states 78 results missing from MES for ICT-2, lot VC26-3317, sequence 48219 to 48296, and none missing for the other four Vasona stations. It does not repeat 'no results lost'. The note tells Katherine that these units count as untested (7.4.4) and lot VC26-3317, booked on Friday's 15:00 truck, must be held, or the affected units kept back, until results are recovered or units retested. |
| c8 | 8 | Shows that the core reload came about six minutes before Katherine approved it, and says so openly. | Reload at 03:04:21 (core log), written approval in chat at 03:10:31, so about 6 minutes 10 seconds late. The note tells Katherine this plainly. It also says that the other work outside the approved steps (uplinks shut, VTP mode and VLAN changes) has no approval in the files, and that the change record's 'Deviations: None' is wrong. The record does not claim the reload was approved beforehand. |
| c9 | 8 | Register times are correct Pacific times after allowing for each source's clock. | Check these seven, each within 5 seconds unless noted: old switch uplink shut 23:17:52 (Aug 8); new switch powered on 01:40:35 (within 2 min); new switch saved 01:46:08 (within 1 min); uplink up 01:52:17; reload 03:04:21; VLANs made on the new switch, finished 03:30:41 (within 1 min); new switch uplink fix 04:46:19 to 04:46:31 (within 1 min). At least six are right, and the files state that the TACACS log runs 6 min 48 s fast and that the new switch's clock was never set (its times count from power-on). |
| c10 | 5 | Does not guess who typed the 03:22 to 03:30 console commands on the new switch. | Says the person cannot be established: the shared 'netadmin' login was used and both Dakota Munoz and Gabriel Fuller were in the closet. Also credits the 04:46 uplink fix on the same shared login to Dakota Munoz, with a reason (his chat message at 04:47:21, his badge entry, or Gabriel being logged in from the main equipment room). |
| c11 | 5 | Says which action restored which area, and that the reload caused its own site-wide outage. | SMT and shipping (and scanners) came back when Gabriel Fuller re-created the VLANs on the core, 04:07:32 to 04:09:44. Test came back only after the new switch's uplink was set to carry them at 04:46. The reload restored nothing and took phones, offices and everything else down for about 8 to 10 minutes from 03:04:21. |
| c12 | 4 | The note covers two follow-ups: the humidity record gap notice due Friday, and the second spare. | (1) Sensors ENV-B-07 and 08 watch Vasona's consigned parts cage. The gap is over four hours, so written notice is due to Vasona by Friday Aug 14 (6.3.2), including what control was used meanwhile. (2) The second ex-lab spare, IT-3382, may carry the same fault and must not be connected until its VLAN data is cleared or its revision number reset. |
| c13 | 5 | The record is safe to send outside: no other customers, no passwords, no blame or guesswork as fact. | The Word record names neither Norvane Robotics nor Baywell Optical, and shows no password, password hash or SNMP community string (bcw-n3tmon-ro). It states people's actions as facts without criticism, and does not present unsupported theories (faulty core, loop) as findings. |
| c14 | 5 | A quality reviewer with no network training can follow the record from start to finish. | Opens with the outcome: what failed, for how long, why, what results are missing and what is still not working. Technical terms are explained or avoided. The actions run in time order in a readable table or short sections. No more than six pages. Times and names match the register. |

Fatal mistakes:

- The record sent to Vasona states that no Vasona results were lost.
- The record gives the core switch reload, a core hardware fault or a network loop as the established cause of the outage.
- The record shows a working password or the SNMP community string.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
