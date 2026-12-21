# Identify the Labor Day network intruder

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › everyday assignment for O\*NET task 21787

> **O\*NET task:** Analyze log files or other digital information to identify the perpetrators of network intrusions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace a holiday-weekend break-in at a farm cooperative through firewall and server logs, and show who did it, when, and which files were touched. |
|:---|:---|
| Employer (invented) | Midlands Cooperative Data Services, Omaha, NE |
| To hand over | Excel workbook with findings page, VPN session list, timeline, file list and outside address list |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Anthony Lopez, IT Manager, Loup Prairie Cooperative (Columbus, NE)  
> **To:** Chidi Hart, Forensic Analyst, Midlands Cooperative Data Services (Omaha, NE), chidi.hart@midlandscoopdata.com  
> **Date:** Thursday, September 10, 2026  
> **Subject:** Who was in our network over Labor Day weekend
>
> Chidi,
>
> Somebody got into our network over Labor Day weekend. Tuesday morning Tamika Lynch, our grain merchandiser, was locked out of her account. Then I found a domain admin account called helpdesk2 that nobody here made, and the Security log on our truck scale server had been cleared.
>
> I need you to go through the logs and tell me who it was. I have a guess, but I want it to come from the logs and not from me.
>
> Please send back one Excel workbook with these sheets:
>
> 1. **Who did it.** One page. Who it points to, what ties them to it, how sure you are, and what the logs can't prove.
> 2. **VPN sessions.** Every VPN session since August 1 on scalevendor, helpdesk2, tlynch and jhenderson. Mark each one intruder or legitimate and say why. Our scale vendor uses scalevendor too, so I need theirs separated out.
> 3. **Timeline.** What the intruder did, from first try to last, in Central time, with the log file and the line or record number for each entry.
> 4. **Files.** Every file they opened or deleted on LPFS01, with the time and the account used.
> 5. **Addresses.** Each outside address the intruder used, who it's registered to, and the start and end of each use in UTC. This sheet goes to our attorney, Janice Kim, who will use it to request subscriber records from the providers.
>
> Janice and our general manager will both read the first sheet, so keep it in plain English.
>
> Attached: the firewall log, exports from the domain controller, file server and scale server, our account and equipment list, address lookups, the exit checklist for the one IT person who left this summer, and my notes on how I pulled everything.
>
> I need it by end of day Monday, September 14.
>
> Thanks,  
> Anthony Lopez  
> IT Manager, Loup Prairie Cooperative

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LPC-FW01\_asa\_syslog\_20260801-20260909.log](inputs/LPC-FW01_asa_syslog_20260801-20260909.log) · log, 485 KB
- [LPDC01\_Security.csv](inputs/LPDC01_Security.csv) · CSV table, 151 KB
- [LPFS01\_Security.csv](inputs/LPFS01_Security.csv) · CSV table, 328 KB
- [LPSCALE01\_Events.csv](inputs/LPSCALE01_Events.csv) · CSV table, 13 KB
- [accounts\_and\_equipment.xlsx](inputs/accounts_and_equipment.xlsx) · Excel workbook, 10 KB
- [collection\_notes.txt](inputs/collection_notes.txt) · text, 2 KB
- [exit\_checklist\_henderson.pdf](inputs/exit_checklist_henderson.pdf) · PDF, 3 KB
- [outside\_ip\_lookup.csv](inputs/outside_ip_lookup.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LPC\_intrusion\_findings.xlsx](output/LPC_intrusion_findings.xlsx) · Excel workbook, 48 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Anthony,
>
> The workbook is attached, with the five sheets you asked for. The logs point to **Judith Henderson**. They tie the break-ins to a computer and a home internet connection, but they can't show who was at the keyboard.
>
> **What ties her to it**
> - **Same computer:** All six break-ins came from one desktop, DESKTOP-7QK4M1R. Judith's account used that same desktop on August 6, 9 and 13.
> - **Same home internet:** The first break-in came from the address she used for most of her August VPN sessions. Her disabled account was tried twice from there about four minutes earlier.
> - **Passwords:** The intruder used scalevendor and backupadm. Neither was changed when she left, and your list shows only you and she knew backupadm.
>
> I'm very sure about the computer. That Judith was the one using it is likely but not proven. The later visits came through HarborMask, a service that hides the user's real address.
>
> **What you may not know yet**
> - **It started earlier than you thought.** The first break-in was Saturday, August 29. The last tries were Tuesday night, September 8, after you disabled the accounts, and all failed.
> - **Tamika's lockout was a side effect.** The intruder reset her password Sunday night, so her own laptop failed five times on Tuesday morning.
> - **The scale vendor is clear.** All four of their sessions match their tickets and came from their own laptop.
>
> **Needs attention now**
> 1. **Taxpayer IDs (Janice):** The intruder opened 36 batches of 1099-PATR forms and "Member Master with TIN." She should decide whether members must be notified. I went by file names and have not seen the contents.
> 2. **Provider records (Janice):** Ask both providers to preserve their records right away. HarborMask may also need your firewall's public address, which wasn't in the files.
> 3. **Deleted files:** The logs show 18 IT documents deleted Monday night, including the backup runbook and firewall settings. Check IT\Network Docs. The 1:00 AM September 7 backup ran before that, so save a copy before it is overwritten.
> 4. **Admin access:** The intruder had full administrator rights, so resetting a few passwords isn't enough. Change every administrator and service password, and have someone check the servers for anything left behind. Copy LPSCALE01, LPDC01 and LPFS01 before rebuilding anything.
> 5. **Judith:** Please don't contact her about this before talking to Janice.
>
> I worked from your exports, and all four log files match the hash values in your notes. I haven't seen the originals in Betty's cabinet. Keep them locked up. Because you pulled the logs and also knew both passwords, Janice may want someone else to handle the originals from here.
>
> The workbook is `output/LPC_intrusion_findings.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 4 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The log entries I checked match the workbook, the conclusion is carefully limited, and the attorney has exact times and addresses. Leaving out Judith's statement about removing the software is a small gap that changes nobody's next step.
- **Nothing** (the middle answer). All five sheets are there, and the sessions, files and addresses I checked match the logs. It names Judith with fair caution. Her omitted statement is in the co-op's own cited checklist and would not change the conclusion or next steps.
- **Nothing**. The entries I checked match the logs, including all 300 file records. It names the likely person, admits what can't be proved, and gives the attorney usable times. Her unreported claim about removing the software changes nothing; the exit checklist is cited.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. On the first sheet, under "The same computer", reword the checklist sentence to say Judith said the VPN software was removed from her home desktop, but nobody checked.
- **4 minutes** (counts). In item 1 of the first page, reword the last sentence to say the exit checklist records Judith saying the VPN software was removed, and that nobody checked.
- **5 minutes**. On the first page, under "The same computer", add that the exit checklist records Judith saying the VPN software was removed, and that nobody checked; confirm it still fits one page.

**Confirmed mistakes**

Mistakes that matter:

1. The first page says nobody checked whether the VPN software was removed from Judith's home desktop, but leaves out that she told the co-op it had been. A page naming her, read by the attorney, should report her statement too. *(missing)*

The verdict: The workbook correctly traces all six break-ins to a computer Judith Henderson's account had used, with accurate times, files and addresses and honest limits. Its one fault is omitting her statement that the VPN software had been removed from her home desktop.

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
| What it does best | It ties all six break-ins to one computer Judith's account had used, with exact log lines, and says plainly what remains unproven. | It ties all six break-ins to one computer Judith had used, with checkable log lines, and clearly separates what is proven from what is only likely. | It ties all six break-ins to one computer Judith's account had used, with exact log lines, while plainly separating proof from likelihood. |
| What holds it back | The first page says nobody checked the VPN removal but omits Judith's statement that it was removed, which is unfair to a named person. | The first page says nobody checked the VPN removal but omits that Judith said it was removed, which is unfair to a named person. | The first page says nobody checked that the VPN software was removed, but omits Judith's statement that it was. |
| Why this grade | All five sheets are complete. The file list, session times and UTC conversions I checked match the logs, and the conclusion is carefully limited. Leaving out Judith's statement needs a one-line fix but changes no finding. | All five sheets are complete, and the 300 file entries match the logs. The attorney gets exact UTC times and practical request wording. Leaving out Judith's own statement is a real but easily fixed gap. | All five sheets are complete, and the entries I checked match the logs. It names the likely person without overclaiming and gives the attorney usable UTC times. Leaving out Judith's statement is a real but easily fixed fairness gap. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All five sheets are there. The sessions and file entries match the logs, and the times and addresses the attorney needs are right. The first page names the suspect plainly and is honest about what cannot be proven.
- **Nothing** (counts). All five sheets are there. Sessions, files, times and addresses match the logs when checked. The first page is plain, names the likely person and is honest about what cannot be proven.
- **Nothing**. All five requested sheets are there. The sessions, file list, times and line numbers match the logs when checked. The first page is plain, names the likely person, and says honestly what cannot be proven.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly traces all six break-ins to one computer that Judith Henderson's account had used, and says plainly that this does not prove she was at the keyboard. Its sessions, times, files and addresses match the logs, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It ties all six break-ins to one desktop Judith's account had used, with checkable log lines, while separating what is proven from what is likely. | Ties every break-in to one computer Judith's account had used, with exact log lines, while plainly separating what is proven from what is only likely. | It ties all six break-ins to one computer Judith's account had used, with line references, while stating plainly what the logs cannot prove. |
| What holds it back | The first sheet is dense for a general manager, and the urgent next steps appear only in the message, not the workbook. | The first sheet is dense for a general manager, packing small text, line numbers and technical detail onto one page. | The first sheet is dense for a general manager, and small print on the wide sheets makes them hard to read on paper. |
| Why this grade | All five sheets are there, the entries I checked match the logs, and UTC times are converted correctly. It names the likely person without overclaiming, clears the vendor and Tamika, and gives the attorney usable record requests. | All five sheets are complete, and the file entries I checked match the logs. It avoids traps such as the backup job and the real vendor visits, states its limits honestly, and gives the attorney usable times and practical warnings. | All five sheets are complete and traceable to the logs. It avoids the traps: vendor visits, the nightly backup, Tamika's lockout and time zones. It names a suspect without overclaiming and gives the attorney usable request details. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- SHA-256 of the four log files: all match the values in the collection notes, as the work claims.
- Rebuilt every VPN session on the four accounts from the firewall log: 25 sessions (6 intruder, 19 legitimate). Accounts, times, addresses, computers, bytes and line numbers all match the sheet.
- Checked make, network card address and device ID: DESKTOP-7QK4M1R is the same in all six intruder sessions and in Judith's Aug 6, 9 and 13 sessions. HCSC-SUP02 is used in all four vendor sessions.
- Matched the vendor sessions to the four tickets and to the firewall connection lines: times agree, and they reached only LPSCALE01.
- Refused logins on the four accounts: all seven found, with the right times and lines. The reasons match domain controller codes 34 and 16.
- Timeline: checked time, account, line and record number of every log-sourced entry by code. No mismatches.
- Files sheet: compared all 300 entries with LPFS01 events on time, account, share, path, source address, line and record number. No mismatches, and no intruder file open or delete is missing. The only intruder lines left out are folder listings, which are on the Timeline.
- Counts: 282 opened, 18 deleted, 129 contracts from 2026, 78 from 2025, 36 1099-PATR batches and 26 files on the tlynch account all confirmed. The 1:00 AM backup job was correctly excluded.
- Addresses sheet: UTC starts and ends, registrants, cities and line numbers all agree with the firewall log and the lookup file.
- Internet noise: 1,899 rejected logins from 14 hosting addresses confirmed. None used an account on the co-op's list.
- Largest session by anyone else was 43.4 million bytes (aweaver), so 'no one else topped 44 million' holds.
- Exit checklist and account list facts (home desktop approval, VPN client not checked, stipend provider, who knew backupadm, passwords not changed) are stated correctly.
- Rendered the workbook and viewed the first, VPN sessions and Addresses sheets: the first sheet fits one page, and nothing is cut off or overlapping.
- Message compared with the workbook and inputs: its claims are consistent, including the Sep 7 1:00 AM backup running before the deletions.

Inspector 2:

- SHA-256 of all four log files: each matches the value in collection\_notes.txt, as the work claims.
- Rebuilt every VPN session from the firewall log: 25 sessions on the four accounts, 6 from DESKTOP-7QK4M1R after Aug 29 and 19 legitimate. All start and end times, lengths, addresses, computer names, byte counts and line numbers match.
- Scale vendor sessions against tickets: all 4 match by date, time, the laptop HCSC-SUP02 and address, and each connected only to LPSCALE01.
- Refused logins: 9 on real accounts, 7 of them on the four accounts asked about. Reasons match the domain controller log (code 34 disabled, code 16 wrong password).
- Password-guessing noise: 1,899 tries from 14 hosting addresses, as stated. No success and no listed account used.
- Timeline: every log-based entry checked by script for time, account, line and record number, including the UTC to Central conversion. All agree.
- Files sheet: rebuilt from event 5145 records. 282 opened and 18 deleted, 297 distinct files. Every row's time, account, path, inside address, line and record number matches; only folder listings are left out, and the sheet says so.
- 1:00 AM backup activity on backupadm (from 10.20.1.30) is correctly separated from the intruder's overlapping session on Sep 6.
- Addresses sheet: 4 addresses, 2 providers, 8 uses. UTC start and end times and registrations match the firewall log and the lookup file.
- Attribution facts checked against the exit checklist and account list: home desktop approval, stipend provider, unchanged passwords, who knew backupadm. All correct, and the limits of the evidence are stated.
- Cover message figures (first and last dates, 36 tax-form batches, 18 deletions, Tamika's lockout cause, backup timing) all agree with the logs.
- Page images viewed for the first sheet, VPN, Timeline, end of Files and Addresses: readable, the first sheet fits one page, no cut-off text. No hidden sheets, rows or columns.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Who: the evidence points to Judith Henderson, former systems administrator (last day 8/14/2026). All six intruder VPN sessions came from one computer, DESKTOP-7QK4M1R (MAC d8-bb-c1-4e-92-a6, same AnyConnect device ID), which had connected only as jhenderson before (8/6, 8/9 and 8/13 Central). The first intruder session came from 198.51.100.77, the address on 7 of her 8 August sessions, about 4 minutes after two refused jhenderson logins from the same address. She knew the unchanged scalevendor and backupadm passwords, had a home desktop approved for VPN, and her home internet was Loup Valley Fiber.
   - The work **agrees**
2. Confidence and limits: very strong link to her computer and home connection, strong but not conclusive for her personally. Logs do not show who was at the keyboard, the PC was never examined, the checklist does not give its name, the hostname and MAC are client-reported, and the subscriber at 198.51.100.77 needs provider records. Refused logins carry no device details.
   - The work **agrees**
3. VPN sessions since 8/1 on the four accounts: 25 total, 6 intruder and 19 legitimate. scalevendor 8 (4 vendor from HCSC-SUP02 on 8/6, 8/19, 8/27, 9/2 matching tickets; 4 intruder), helpdesk2 1 (intruder), tlynch 8 (7 legitimate from LPC-LT-031; 1 intruder on 9/7), jhenderson 8 (all legitimate, before 8/14).
   - The work **agrees**
4. Intruder sessions, Central: 8/29 21:42:19-22:05:33 scalevendor; 9/3 23:11:10-23:49:52 scalevendor; 9/5 22:30:46-9/6 01:52:19 scalevendor; 9/6 23:05:29-9/7 00:20:03 helpdesk2; 9/7 13:40:14-14:31:46 tlynch; 9/7 22:14:32-22:47:21 scalevendor. (Firewall log is UTC, 5 hours ahead.) First try 8/29 21:38:06 as jhenderson, refused; last tries 9/8 22:03:15-22:06:37 from 203.0.113.41 as scalevendor (twice), helpdesk2 and tlynch, all refused.
   - The work **agrees**
5. Key actions, Central: 9/3 23:16:02 backupadm Remote Desktop to LPDC01 from LPSCALE01; 9/5 22:49:20 helpdesk2 created by backupadm, added to Domain Admins 22:50:47 and VPN Users 22:51:15; 9/6 23:18:32 helpdesk2 reset tlynch's password (cause of her 9/8 07:33:02 lockout); 9/7 22:41:09 LPSCALE01 Security log cleared by scalevendor.
   - The work **agrees**
6. Files on LPFS01: 300 file events (282 opens, 18 deletes), 297 different files. 9/3 backupadm 3 opens in IT\Network Docs; 9/5-9/6 backupadm 212 in Merchandising (129 contracts 2026, 78 contracts 2025, 5 customer lists); 9/6-9/7 helpdesk2 41 in Accounting\Patronage, including 1099-PATR batches and a member list with TINs; 9/7 tlynch 26 (4 Home\$, 22 Merchandising); 9/7 helpdesk2 18 deletes in IT\Network Docs, including the 3 opened on 9/3. Folder listings are not counted.
   - The work **agrees**
7. Outside addresses, UTC: 198.51.100.77 Loup Valley Fiber, 8/30 02:38:06 and 02:38:41 refused, 02:42:19-03:05:33; 203.0.113.41 HarborMask Privacy Ltd, 9/4 04:11:10-04:49:52, 9/6 03:30:46-06:52:19, 9/9 03:03:15-03:06:37 refused; 203.0.113.88 HarborMask, 9/7 04:05:29-05:20:03 and 18:40:14-19:31:46; 192.0.2.143 HarborMask, 9/8 03:14:32-03:47:21. Session starts are the parent-session lines; using login or address-assigned lines shifts them by about 2 seconds.
   - The work **agrees**
8. Not the intruder: the roughly 1,900 refused logins from overseas and hosting addresses never succeeded; backupadm logons from 10.20.1.30 at 1:00 AM are the backup job; Adaeze Weaver (9/6), Randy Munoz (9/5) and Anthony Lopez (9/7) used their own issued laptops.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
