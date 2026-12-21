# Write the final file-server breach report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › everyday assignment for O\*NET task 21785

> **O\*NET task:** Write reports regarding investigations of information security breaches or network evaluations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the final investigation report on an outsider's access to a small software company's file server, using the case log, server logs, file inventory and company template. |
|:---|:---|
| Employer (invented) | Prairie Gauge Systems, LLC, Tulsa, OK |
| To hand over | Incident investigation report (Word document) |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **25 minutes**, so 96.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-26-0613**  
> **Opened by:** Raul Wells, Director of Technology  
> **Assigned to:** Ngozi Spencer, Information Security Engineer  
> **Date:** Thursday, June 25, 2026  
> **Due:** Friday, June 26, 2026, end of day  
> **Subject:** Final report for INC-2026-014, outside access to the carrier file server
>
> Ngozi,
>
> Please write the final incident investigation report for INC-2026-014. Frank ran the investigation while you were out and closed it Wednesday. His work log, the evidence and the change record are attached. What is left is the report.
>
> Use our template, SEC-F-07, and fill in every section, including the list of files taken in Appendix A. Set the final severity from the scale in the template. Frank pulled the logs and the file inventory but did not total anything, so the file and driver counts need to come from you.
>
> Who reads it:
>
> - Susan Sorensen, our president. She is not technical and will mostly read the summary.
> - Janice Vandenberg. She writes the letters to the carriers from your numbers. Her email with what she needs is attached.
> - Our SOC 2 auditor, who will ask for it this fall and will check it against the evidence.
>
> It is an internal report and does not go to the carriers. You do not need to draft the letters. The corrective actions were agreed on the 23rd, so list them as they stand. If you think something is missing, add it and mark it as proposed.
>
> Send me one Word file (.docx), ready to issue, named INC-2026-014_Final_Report.docx.
>
> Thanks,  
> Raul
>
> **Attachments (8):** incident record, change record, server log, firewall export, file inventory and roster extract, server config, Janice's email, report template

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG-2025-118\_change\_record.pdf](inputs/CHG-2025-118_change_record.pdf) · PDF, 3 KB
- [INC-2026-014\_incident\_record.pdf](inputs/INC-2026-014_incident_record.pdf) · PDF, 10 KB
- [RE\_INC-2026-014\_numbers\_for\_carrier\_letters.eml](inputs/RE_INC-2026-014_numbers_for_carrier_letters.eml) · email, 2 KB
- [SEC-F-07\_incident\_investigation\_report\_template.docx](inputs/SEC-F-07_incident_investigation_report_template.docx) · Word document, 39 KB
- [fgt\_traffic\_3-sources\_2026-06-10\_2026-06-17\_CDT.csv](inputs/fgt_traffic_3-sources_2026-06-10_2026-06-17_CDT.csv) · CSV table, 106 KB
- [pgs-sftp01\_auth\_2026-06-10\_2026-06-17\_UTC.log](inputs/pgs-sftp01_auth_2026-06-10_2026-06-17_UTC.log) · log, 1.5 MB
- [pgs-sftp01\_config\_before\_change\_2026-06-17.txt](inputs/pgs-sftp01_config_before_change_2026-06-17.txt) · text, 3 KB
- [sftp\_outbound\_inventory\_and\_roster\_extract.xlsx](inputs/sftp_outbound_inventory_and_roster_extract.xlsx) · Excel workbook, 55 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [INC-2026-014\_Final\_Report.docx](output/INC-2026-014_Final_Report.docx) · Word document, 51 KB

INC-2026-014\_Final\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="INC-2026-014_Final_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="INC-2026-014_Final_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Raul,
>
> The final report for INC-2026-014 is done: 11 pages on SEC-F-07, with every section filled in and the guidance text and severity scale removed.
>
> **Main results**
> - **Severity:** SEV-2. Access to customer data is confirmed, but none of the SEV-1 marks is met.
> - **Files taken:** 86 different files from five carriers.
>
> | Carrier | Files | Taken (Central) |
> |---|---|---|
> | Blackjack | 18 | June 14 |
> | Cimarron | 17 | June 14 |
> | Flint Hills | 20 | June 14 and 15 |
> | Glass Mountain | 16 | June 15 |
> | Nowata | 15 | June 17 |
>
> - **Carriers with nothing taken:** Osage Plains, Redbud, Salt Fork and Washita River.
> - **Drivers:** 235 different people had their license number taken. Another 8 were listed without one.
> - **Data condition:** The files were not encrypted. Nothing was changed or deleted.
>
> **For Janice**
> - **June 15 session:** It shows as June 16 in the server log, which is in UTC. The letters should say June 15.
> - **The 8 drivers with no license number:** More than name and phone was in the files. The rosters also have fields for driver number, license class and medical card expiration date.
>
> **Please check before it goes to the auditor**
> 1. **Old password:** Frank's log says xfer_ops was unlocked "with no password set". The server log shows the password being unlocked, but no step that deletes it. It can't be used while the server is key-only, but Frank should confirm it is gone.
> 2. **Missing evidence:** Several findings rest only on Frank's work log, including the Graylog search, the host check and the file comparison. The auditor can't recheck them until the output is saved. Graylog starts dropping the November 2025 entries this November.
> 3. **File comparison:** Frank's June 22 check covers 49 of the 86 files. The other 37 had already been purged, so for those "nothing changed" rests on the server log.
> 4. **72-hour notice:** I did not have the carrier contracts, so the report cites Frank's log for this.
> 5. **Independence:** The report notes that Frank both led the investigation and made the original configuration change.
>
> The ten agreed actions are listed as they stand. I added four, marked as proposed. Two cover items 1 and 2. The others add a password strength check and have someone other than the approver review the old exceptions. Their owners and dates are my suggestions, and nobody has agreed to them yet.
>
> I dated the report June 26 and marked it Final. Change the date if you issue it on another day.
>
> Ngozi
>
> The report is at `output/INC-2026-014_Final_Report.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recounting from the evidence gave the same file, driver and state totals. Every section is filled in and Janice's questions are answered. The unmentioned background login attempts all failed and change no number, conclusion or letter.
- **Nothing** (counts). The file, driver and failed-sign-in counts match the evidence, every template section is filled, and all of Janice's questions are answered. The unmentioned background login attempts are routine internet noise and change nothing.
- **Nothing**. The file, driver and sign-in counts match the evidence when recounted, and every question for the carrier letters is answered. The one gap, unmentioned background login attempts that all failed, changes no number, conclusion or action.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Appendix B says only two other addresses in the records are unrelated to the incident. The server log also shows ten more outside addresses making 418 failed tries with made-up account names. None got in, so no count or conclusion changes. *(fact or figure)*

The verdict: The report is ready to rely on: its file, driver, timing and severity figures all match the evidence, and it is candid about what cannot be proved. Its one slip is leaving unrelated background login attempts out of an appendix note.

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
| What it does best | File and driver counts match the raw evidence exactly, with repeats removed, split by carrier and state, and the counting method explained. | File and driver counts are correct, deduplicated, explained and traceable to evidence, so the carrier letters and the audit can rely on them directly. | File and driver counts are right, reconciled by carrier and state, and the counting method is explained so an auditor can retrace it. |
| What holds it back | Appendix B omits ten unrelated outside addresses that also tried and failed to sign in, which an auditor might query. | The indicators appendix says only two unrelated addresses appear, overlooking ten others in the server log that made harmless failed sign-in attempts. | Appendix B says only two unrelated addresses appear in the records, overlooking ten others that made harmless failed sign-in attempts. |
| Why this grade | Every key number checks out against the logs, the president gets a plain one-page summary, and the letter writer gets all her figures. It also spots that the stolen password may never have been deleted. | I recounted the driver totals and they match. Every question for the carrier letters is answered, the summary is plain, and it catches that the old password may still exist. The one slip changes nothing. | Every section is complete, the president gets a plain one-page summary, and the carrier-letter numbers are ready to use. It also catches that the stolen password may never have been deleted. The only slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The driver counts, sign-ins and severity match the evidence, and Janice has every number she needs. The appendix omits ten unrelated addresses making routine failed attempts, which changes no finding, letter or action.
- **Nothing** (the middle answer). File, driver and state counts, sign-in times and evidence codes match the records, and every template section is filled. The unlisted addresses were routine internet noise that never got in, so no conclusion or carrier letter changes.
- **Nothing**. The file and driver counts match the evidence, every section is filled in, and open questions are stated honestly. The unlisted addresses were routine internet probing that never got in, so no finding, letter or action changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Pull the ten addresses from the server log, confirm none got in, then correct Appendix B to list them with attempt counts and dates and why they were judged unrelated.
- **25 minutes** (counts). Pull the ten other outside addresses from the server log, confirm none got in, then correct the Appendix B sentence and list them there as judged unrelated, with reasons.
- **25 minutes**. Pull the ten extra addresses from the server log, confirm none signed in, then correct Appendix B to list them with dates, names tried and why they were judged unrelated.

### Confirmed mistakes

Mistakes that matter:

1. Appendix B says only two other addresses appear in the records. The server log also shows ten more outside addresses trying account names that week. None got in, but the report should list them and say they were judged unrelated. *(fact or figure)*

The verdict: The report is accurate and complete on what was taken, whose data it was, how it happened and how severe it was, and its counts match the evidence. Its one error is failing to mention ten other outside addresses that tried and failed to get in.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | File and driver counts are right, split exactly as the letter writer asked, with the counting method explained so an auditor can recheck them. | File and driver counts are correct, counted once per person, split by carrier and state, and traceable to the evidence. | File and driver counts by carrier and state are correct, de-duplicated and explained, so the carrier letters can be written straight from them. |
| What holds it back | Appendix B says only two other addresses appear in the records, missing ten unrelated outside addresses that also tried account names that week. | Appendix B says only two other addresses appear in the records, missing ten unrelated outside addresses that also tried account names. | Appendix B says only two other addresses appear in the records, but the server log shows ten more outside addresses trying account names. |
| Why this grade | The key numbers match the evidence, the summary suits a non-technical president, and it catches that the old password may still exist. The missed background addresses are an easily fixed appendix error that changes no finding. | The key numbers match the evidence when recounted, every section and every question from Janice is answered, and it catches a possibly undeleted password. The missed background addresses are an easily corrected gap that changes no finding. | I recounted the key numbers from the logs and they match. It answers every question asked, separates proof from judgment and flags a password that may remain. The missed background addresses are a small, quick fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the outside xfer\_ops sessions from the server log: 4 password sign-ins, 92 reads, 86 different files, 2,575,609 bytes. All match the report.
- Files by carrier, kind and Central date (18/17/20/16/15; 7 rosters, 3 settlements, 76 tickets): match Table 1. The June 16 UTC session is correctly given as June 15.
- Appendix A: all 86 names, kinds and sizes match the inventory, and the read times match the log, including the Flint Hills repeats and the one cut-off read.
- Drivers counted by license key from the 7 rosters taken (555 rows): 66/97/76 by carrier, 235 overall, 4 shared between carriers. All state columns match Table 3.
- Drivers with no license number in any roster taken: 2/4/2, total 8. Matches Table 4, and drivers whose number was filled in another week are handled correctly.
- Password guessing: 420 + 412 = 832 failures, nine unknown account names, about one try every 9 minutes, never more than 2 in 10 minutes. All match.
- Firewall export: 19 + 19 blocked probes, 3 blocks at 10:58 on June 17, 3.16 MB sent in the copying sessions. All match.
- Carrier sign-ins: each carrier used one key throughout and only its address on file; Redbud's move on June 12 is correct.
- Elapsed times (168 days past end date, 3 days 6 hours to detection, 52 minutes to lock, 28 hours to notice): correct.
- 49 of 86 files still on the server on June 22 and 37 purged: correct.
- The old-password caveat holds: the log shows usermod -U unlocking the password and no step deleting it.
- SEV-2 tested against the template scale: correct, with at most 243 people, no data altered and no outage.
- The ten agreed actions, owners and dates match the incident record; the four additions are marked as proposed.
- SHA-256 values recalculated for all five evidence files and the incident record: match.
- All of Janice's six items are answered, with no driver names or license numbers; every template section is filled and the guidance text and scale are removed.
- All 11 page images checked: readable, no overlaps or cut-off text, and the summary fits on page 1.
- Claims in the cover message checked against the report and evidence: they hold.

Inspector 2:

- Rebuilt the four outside xfer\_ops sessions from EV-01: times, addresses, folders listed, refusals at /inbound and /archive, and the dropped connection all match the report
- Recounted files from EV-01 matched to EV-03: 92 reads, 86 different files, 2,575,609 bytes. Split by carrier is 18/17/20/16/15 and by kind is 7/3/76. All match
- Checked all 86 Appendix A rows by script for name, kind, size and Central read time, including the repeat reads: no differences
- Recounted drivers from the 7 rosters taken (555 rows): 66/97/76 by carrier, 235 overall, every state figure, the 4 people under two carriers, and 2/4/2 with no number. All match
- Compared the files on the server at each visit with those read: the claim that every available file was taken by the last visit to each folder is true
- Recounted password guessing: 832 failures (420 and 412), first and last times, about 9 minutes apart, never more than 2 in 10 minutes per address. All match
- Checked the firewall export: 19 + 19 blocked probes, 3 blocks at 10:58 on June 17, and 3.16 MB sent out in the copying sessions. All match
- Checked the old password point: EV-01 shows usermod -U at 11:44 and no step that deletes the password, so the caveat is correct
- Recalculated SHA-256 for EV-01 to EV-05 and the incident record: all match Appendix C
- Checked the June 22 file comparison coverage: 49 of the 86 files were still on the server, 37 had been purged, as stated
- Checked durations (168 days past end date, 52 minutes, 28 hours, 3 days 6 hours) and the SEV-2 choice against the template scale: correct
- Compared the ten agreed actions, owners and dates with the incident record: they match, and the four additions are marked proposed
- Checked Janice's six requests: all answered, with no driver names or license numbers in the report
- Looked at all 11 page images: readable, summary fits on one page, guidance text and severity scale removed
- Listed every source address in EV-01 against Appendix B: ten outside scanning addresses are not accounted for

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Access: after 832 failed passwords for xfer\_ops (420 from 198.51.100.23, 412 from 198.51.100.77) starting 06/11/2026 10:08 Central, the first success was 06/14/2026 02:17:42 Central (07:17:42 UTC) from 198.51.100.23. Counted from 'Failed password' and 'Accepted password' lines in the server log, less 5 hours.
   - The work **agrees**
2. Four outside sessions, all xfer\_ops by password, Central time: 06/14 02:17 (198.51.100.23, listing only, /inbound and /archive refused); 06/14 02:31 (192.0.2.156, 42 reads, last one cut off); 06/15 23:05 (35 reads); 06/17 01:48 (15 reads). The third falls on 06/16 in UTC. Firewall bytes returned agree with each session.
   - The work **agrees**
3. 92 file reads, 86 different files, 2,575,609 bytes at full file size: Blackjack 18 (2 roster, 1 settlement, 15 ticket), Cimarron Valley 17 (2 roster, 15 ticket), Flint Hills 20 (3 roster, 1 settlement, 16 ticket), Glass Mountain 16 (1 settlement, 15 ticket), Nowata 15 (ticket). Six Flint Hills files were read twice. RT\_FLNT\_20260602 was cut off at 32,768 bytes on 06/14 and read in full on 06/15.
   - The work **agrees**
4. No files read by the outsider for Osage Plains, Redbud, Salt Fork and Washita River. Redbud's new address (198.51.100.163) is the carrier's own after an office move.
   - The work **agrees**
5. Different drivers whose license number was in the 7 roster files taken: 235 overall (OK 120, KS 66, TX 24, MO 14, AR 9, NM 2). Blackjack 66 (OK 42, KS 9, TX 8, AR 4, MO 2, NM 1); Cimarron Valley 97 (OK 60, KS 14, TX 11, MO 6, AR 5, NM 1); Flint Hills 76 (KS 44, OK 19, MO 7, TX 6). Four drivers appear under two carriers, so 239 less 4. Found by distinct license key in those 7 files only.
   - The work **agrees**
6. Drivers in the taken rosters with no license number in any of them: 8 (Blackjack 2, Cimarron Valley 4, Flint Hills 2). Twelve have a blank at some point, and 4 of those have a number in a later roster that was taken.
   - The work **agrees**
7. Final severity SEV-2: confirmed access to customer data, fewer than 500 people (235, or 243 with the 8 without license numbers), nothing altered (0 bytes written, no deletes, hashes match) and no outage. Files were plain text, not encrypted.
   - The work **agrees**
8. Root cause: the password exception from CHG-2025-118 was due out by 12/31/2025, but the change was closed 11/20/2025 with the removal step unassigned, so it was still live 168 days later. Contributing: a guessable 12-character password against a 20-character random standard, user name shown in a public guide, port 22 open to any address, fail2ban limit of 5 in 10 minutes never reached (at most 2 per address), no alert. Account locked 06/17 09:26, about 3 days 7 hours after first access.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
