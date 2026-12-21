# Write the final breach investigation report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › demanding assignment for O\*NET task 21785

> **O\*NET task:** Write reports regarding investigations of information security breaches or network evaluations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the final investigation report, with a supporting workbook, on an April 2026 break-in at a company that manages royalty-owner records for gas producers. |
|:---|:---|
| Employer (invented) | Twelve Mile Owner Services, LLC, Shreveport, LA |
| To hand over | Word investigation report and supporting Excel workbook |
| Time a person needs from scratch | **35 hours** (three estimates: 32, 35, 36) |
| Left for a person after the AI | **1 hour 30 minutes**, so 95.7% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 30 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Vincent Fox, Director of IT and Security  
> **To:** Senior Information Security Engineer  
> **Date:** Monday, May 11, 2026, 8:12 AM  
> **Subject:** INC-2026-0422, final investigation report
>
> You're taking over the April intrusion from Dylan. He went on Guard orders Saturday and can't be reached. The evidence exports, his working notes, the ticket and the data index from Bistineau are in the folder. The evidence register tells you what each file is.
>
> I need the final investigation report by noon Wednesday. It goes to three people:
>
> - Ruth Castillo. She'll read the first page and wants to know what happened, what was taken and where we stand.
> - Amy Stevens. She decides who gets notified and when, so she needs the people counts and dates she can rely on.
> - Clyde Alvarado. He sends it to Gulf Meridian. Their letter is in the folder, so answer what they ask. Their forensic reviewer will check us against the exports.
>
> This is the company's record of the incident and it stands on its own. Anything we state as fact needs to point to the evidence behind it.
>
> Hand over two files:
>
> 1. **Report, Word (.docx).** First page is for Ruth, in plain English. Keep the body to 12 pages or so. Appendices can run longer.
> 2. **Supporting workbook, Excel (.xlsx).** One timeline in Central time with the source for each entry, how the outbound data was worked out, and the people counts by client and by state. Use record references, not names, for owners.
>
> I'm writing the security improvement plan separately, so leave the wish list out. If something has to be done now because of what you found, put that in the report.
>
> Nobody else has time to go through the raw logs, so what you write is what we'll all be relying on. Mark it Confidential.
>
> Vincent

Files that came with it ([all of them as text](inputs-as-text.md)):

- [00\_INC-2026-0422\_evidence\_register.xlsx](inputs/00_INC-2026-0422_evidence_register.xlsx) · Excel workbook, 11 KB
- [01\_INC-2026-0422\_working\_notes\_dhawkins.docx](inputs/01_INC-2026-0422_working_notes_dhawkins.docx) · Word document, 38 KB
- [02\_INC-2026-0422\_ticket\_history.pdf](inputs/02_INC-2026-0422_ticket_history.pdf) · PDF, 4 KB
- [03\_vpn01\_sslvpn\_20260401-20260430.log](inputs/03_vpn01_sslvpn_20260401-20260430.log) · log, 287 KB
- [04\_TM-DC01\_security\_export.csv](inputs/04_TM-DC01_security_export.csv) · CSV table, 1,000 KB
- [05\_fw01\_sessions\_20260401-20260506.csv](inputs/05_fw01_sessions_20260401-20260506.csv) · CSV table, 1.1 MB
- [06\_harrierxdr\_events.csv](inputs/06_harrierxdr_events.csv) · CSV table, 621 KB
- [07\_harrierxdr\_alerts.json](inputs/07_harrierxdr_alerts.json) · JSON data, 3 KB
- [08\_TM-APP02\_mft\_usn\_extract.csv](inputs/08_TM-APP02_mft_usn_extract.csv) · CSV table, 28 KB
- [09\_BDS-26-0177\_owner\_data\_index.xlsx](inputs/09_BDS-26-0177_owner_data_index.xlsx) · Excel workbook, 1.2 MB
- [10\_Gulf\_Meridian\_information\_request\_2026-05-07.pdf](inputs/10_Gulf_Meridian_information_request_2026-05-07.pdf) · PDF, 3 KB
- [11\_phish\_hcarr\_20260414.eml](inputs/11_phish_hcarr_20260414.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [INC-2026-0422\_Final\_Investigation\_Report.docx](output/INC-2026-0422_Final_Investigation_Report.docx) · Word document, 132 KB
- [INC-2026-0422\_Supporting\_Workbook.xlsx](output/INC-2026-0422_Supporting_Workbook.xlsx) · Excel workbook, 764 KB

INC-2026-0422\_Final\_Investigation\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="INC-2026-0422_Final_Investigation_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="INC-2026-0422_Final_Investigation_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Vincent,
>
> The final report and the supporting workbook are done. **Don't wait until Wednesday to act, because the intrusion isn't over.**
>
> **Do today**
> - **Take TM-PRN01 off the network, but leave it switched on.** The intruder put their own remote access on it April 15. It was still contacting them at 3:22 PM on May 6, about two hours before our firewall export ends. Copy its memory and disk before anyone cleans it.
> - **Block 203.0.113.145.** It wasn't among the addresses blocked April 22.
> - **Then reset every domain password.** The intruder used directory replication, so treat all of them as stolen. Only two accounts have been reset.
> - **Ask for the Microsoft 365 sign-in logs.** Nobody has requested them. They are often kept only 30 days, which would lose April 14 on about May 14.
>
> **What changes from Dylan's notes**
> - **How they got in:** the phishing email wasn't the way in. The VPN clock ran 37 minutes fast. The intruder signed in at 9:40 AM, before the email arrived, and we don't know how they got the password.
> - **What was taken:** 4,538 people's data is confirmed taken, not "about 1,500". That includes the 2025 1099s, which I inferred left through the VPN. About 38 percent of the division orders also left. If all of them did, that adds up to 993 people.
> - **First warning:** Harrier flagged AnyDesk on April 15, before any owner data left. Dylan closed that alert as benign, and his notes don't mention it. The carrier's reviewer will see it in the export.
>
> All five statements in the April 24 first notice need correcting.
>
> **Before it goes out**
> - **Have Amy read it before Clyde sends it.** Section 8 sets contract notice terms beside what was sent. Cypress Mill and Logansport have had no notice. Counting from today, their dates are May 13 and May 14. If discovery was April 22, the Sabine Fork and Keachi notices went out after their contract dates.
> - **Ask HR to hold Heather's warning.** Her account matches the logs, and her click didn't cause the first sign-in. The report refers to her by account and role, not name.
> - **Ask Keachi** what is in a locked file taken from the 1099 folder.
> - **Ask whoever prepares the 1099s** whether original Red Chute upload files existed on April 18. If they did, 324 more people had full Social Security numbers taken.
>
> I dated the report May 11 and left out who prepared it. A "person" in the counts is anyone whose tax number is a Social Security number, including 122 trusts and estates. State notification deadlines aren't covered. That is for Amy.
>
> Files are in /work/output:
> - INC-2026-0422_Final_Investigation_Report.docx
> - INC-2026-0422_Supporting_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The investigation is sound and its main findings hold. But the insurer's reviewer will check it against the logs, and one statement is wrong, one alert is missing, and some counts, dates and instructions could mislead decisions.
  - Split the 4,538 "confirmed" people into 2,912 established and 1,626 resting on the inferred tax-form theft, on page 1, in the insurer answers, client and state tables, and workbook. (40 minutes)
  - Correct the statement to the insurer that the intruder never signed in to a domain controller; the controller's log shows both stolen accounts doing so on April 14 and 15. (12 minutes)
  - Say on page 1, in the action list and message that Cypress Mill's 48-hour notice may have expired April 24, so decide today rather than by May 13. (10 minutes)
  - Tell staff to shut the remote access system now, since records show it reopened April 22; the report only says to "keep" it closed. (8 minutes)
  - Disclose the April 8 alert about an unapproved browser extension on the same employee's computer, as an unproven lead on the password and a possible earlier warning sign. (20 minutes)
- **1 hour 30 minutes** (counts). The investigation is sound and finds the live intruder and the real data loss. But the insurer's reviewer will check it against the logs, and a few statements are wrong, overstated or missing, including one urgent deadline.
  - Change the Cypress Mill deadline on page 1, in the action list and in the message: decide today, because counted from April 22 the 48 hours ended April 24. (10 minutes)
  - Split the 4,538 people into 2,912 established and 1,626 resting on the inferred 1099 theft, wherever the total is called confirmed, including the client and state tables. (40 minutes)
  - Correct the statement to the insurer that no intruder sign-in to a domain controller is recorded; its log shows network sign-ins by both stolen accounts on April 14 and 15. (10 minutes)
  - Disclose the April 8 alert about an unapproved browser extension on the same employee's computer, as an unproven lead on the password and a possible earlier warning sign. (20 minutes)
  - Tell staff plainly to shut the remote access system now, since it reopened April 22, and keep it shut until passwords are reset; add this to page 1. (10 minutes)
- **1 hour 40 minutes**. The investigation is sound and well evidenced, but it goes to an insurer who will check it against the logs. One statement is wrong, one warning is missing, and two urgent instructions could mislead.
  - Correct the statement to the insurer that no intruder sign-in to a domain controller is recorded; the controller's log shows both stolen accounts signing in over the network. (15 minutes)
  - Tell staff to shut the remote access system (VPN) today, since the action list wrongly assumes it is already closed, and repeat this in the message. (10 minutes)
  - Change the Cypress Mill advice on page 1, in the action list and in the message to "decide today", because the 48 hours may have expired April 24. (10 minutes)
  - Split the 4,538 "confirmed" people into 2,912 established and 1,626 inferred, on page 1, in the insurer answers, and in the client and state tables and workbook. (45 minutes)
  - Disclose the April 8 alert about an unapproved browser extension on the same employee's computer, as an unproven lead and possible earlier warning, wherever access and first signs are discussed. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. All 4,538 people are called "confirmed" taken. For 1,626 of them, the only basis is the 1099 archive, whose theft the report itself says is inferred. It never gives the split: 2,912 established, 1,626 inferred. *(reasoning or advice)*
2. Page 1, the action list and the message give May 13 as Cypress Mill's notice date. Its contract allows 48 hours from discovery, so counted from April 22 it expired April 24. That date appears only in a later table; the advice should be to decide today. *(reasoning or advice)*
3. The report says how the password was obtained is unknown but omits an April 8 security alert: an unapproved browser extension installed on the same employee's computer, dismissed as harmless. It should be disclosed as an unproven lead and possible earlier sign. *(missing)*
4. The action list says to "keep the VPN closed" during password resets, but the records show it reopened April 22 and still in service May 8. Nothing tells anyone to shut it, so the intruder's original way in could stay open. *(reasoning or advice)*
5. The correction to the insurer says there is no record of the intruder signing in to a domain controller. The controller's own log shows successful network sign-ins by both stolen accounts, on April 14 and 15. *(fact or figure)*

Slips that would do no harm:

1. The report says 559 people appear only in scanned images that were not taken. In fact 196 of them are also in the division order files, which were partly taken. The workbook's similar figures for later-added files have the same fault. *(fact or figure)*
2. The report says the print server is the only place the intruder's software can be recovered. A full disk image of the imaging server exists, and nobody has recorded trying to recover the deleted copies from it. *(reasoning or advice)*

The verdict: The report correctly shows the break-in came before the phishing email, is still active, and took far more data than first thought. But it overstates certainty on 1,626 people, understates an overdue client notice, omits an earlier alert and misstates one fact to the insurer.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It overturns the inherited account using line-cited logs: the phishing email came too late, the tax forms left by VPN, and the print server is still compromised. | It overturns the earlier analyst's main conclusions with line-referenced evidence, including a still-active intruder connection, stolen password data and an unnoticed theft of tax forms. | It overturns the inherited story with line-referenced evidence: live print server backdoor, wrong VPN clock, stolen password hashes and 1099s taken by another route. |
| What holds it back | It calls all 4,538 people confirmed without splitting out the 1,626 resting on inference, and gives Cypress Mill's notice date as May 13 up front. | It calls all 4,538 people confirmed though 1,626 rest on inference, and headlines May 13 for a client notice that may already be overdue. | It overstates certainty for the insurer, calling 1,626 inferred people confirmed and wrongly saying no domain controller sign-in was recorded. |
| Why this grade | It finds the live intrusion and errors in earlier findings that many professionals would miss, and answers every insurer question with checkable evidence. The overstated certainty, notice date and omitted alert need fixing but don't undo its main conclusions. | It catches nearly every hidden trap in the evidence, answers each insurer question and puts urgent action first. Its overstatements and the late notice date need correcting, but most professionals would miss more. | It finds that the break-in is still live, corrects the earlier investigator's main errors and answers every insurer question with traceable evidence. Several statements need fixing before sending, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the people counts from E-09 (archive membership by created time, .tif excluded, SSN subjects only). 4,538 confirmed, groups A to D, 993 possible, 231 employees and 757 entities all match, by state and by client.
- Compared all 4,538 confirmed SSN rows on the People sheet with my own data group and state. No differences.
- Counted how many of the 4,538 rest only on the inferred 1099 archive (wsus\_04). The answer is 1,626, and the report never states it.
- Recomputed the VPN clock offset and the six intruder sessions from E-03, E-04 and E-05. The 2,217 s offset and the 09:40:02 first sign-in are right.
- Matched archive sizes in E-08 to firewall and VPN bytes. wsus\_01 and wsus\_02 left in full, about 38 percent of wsus\_03 left, and the 1.54 GB VPN session fits wsus\_04.
- Checked TM-PRN01 traffic. There are 131 connections, 87 after the block, the last on May 6 at 15:22:38. The report is correct.
- Checked the directory replication events in E-04. Three were by svc\_docimg on April 15. The report is correct.
- Compared all seven alerts in E-07 with the report, workbook and message. HX-20871, on the compromised user's desktop, is not mentioned anywhere.
- Recalculated SHA-256 for E-01 to E-11. All match the register.
- Checked the client notice terms and date arithmetic. The dates are right, but the Cypress Mill deadline is presented inconsistently.
- Checked the 'People named only in these files' figures against all hits in E-09. They are overstated.
- Rendered the report. It is 16 pages, the contents page numbers are right, and page 1 fits on one page.

Inspector 2:

- Recomputed people counts from E-09 (archive membership by folder, created time and .tif exclusion): 4,538 total, groups A to D, by client, by state, 993 possible, 5,531 maximum, 301, 559, 757 and 231 all match
- Split the 4,538 by archive: 2,912 are in wsus\_01 or wsus\_02; 1,626 are only in wsus\_04, the inferred transfer. The report does not state this split
- Hashed all 11 evidence files: all match the register
- VPN clock: the six intruder sign-ins, the 2,217 to 2,228 s offsets and the 2,230.6 s step match E-03, E-04 and E-05
- Phishing order (09:40:02 VPN, 09:44:09 mail, 09:52:31 click) confirmed from E-05, E-06 and E-11
- Outbound byte counts, the 38 percent figure, VPN rates and AnyDesk total of 2,584,546 bytes match the exports
- TM-PRN01: 131 connections, 87 after the block, last at May 6 15:22:38, all confirmed
- Password guessing: 324 failures, 162 user names twice each, seven addresses, none successful, confirmed
- Checked TM-DC01 logon events against section 3(e): the 'no record of sign-in' statement is contradicted by E-04 lines 2623 and 2960
- Checked contract notice date arithmetic: correct
- Viewed the rendered pages, contents page numbers and Figure 1: legible and consistent
- Searched the workbook for the names of the account holder and the ImageKeep contact, and for formula errors: none found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE THIS. All times are Central on the dates shown. The cloud tools, disk extract and email are in UTC, five hours ahead. Any clear labels for levels of certainty are fine.
   - The work **agrees**
2. TIMELINE, CORRECTED.<br>April 9 to 11: 324 failed VPN logins from 198.51.100.140 to .146, two for each staff number tm0100 to tm0261. None succeeded. tm0231 was tried twice.<br>April 14: 09:40 first intruder VPN login as tm0231 from 203.0.113.61, computer WIN-9KQ2TF. 09:42 on TM-RDS01. 09:44 phishing email delivered. 09:52 clicked. 09:53 password probably entered. 22:11 second login. 22:49 opens an old batch file. 22:57 uses svc\_docimg, a domain administrator. 22:58 on TM-APP02.<br>April 15: 01:12 directory replication from TM-DC01. 01:28 AnyDesk installed. 01:29 alert HX-20917. 01:47 service created on TM-PRN01. 01:52 first print server contact with 203.0.113.145. 08:12 alert closed as benign. 23:38 third login. 23:49 wsus\_01 created.<br>April 16: 00:08 wsus\_01 uploaded. 00:22 wsus\_02 created. 00:33 wsus\_02 uploaded.<br>April 17: 00:02 fourth login. 00:11 wsus\_03 created. 00:41 and 01:02 uploads reset.<br>April 18: 22:43 to 23:54 fifth session. 22:58 wsus\_04 created. 23:07 'C on tsclient' shortcut. 23:49 wsus\_04 deleted.<br>April 21: 23:12 sixth login. 23:31 wsus\_05 created. 23:33 high alert HX-20958.<br>April 22: 07:05 ticket opened. 07:40 TM-APP02 isolated. 07:52 two accounts disabled. 08:05 to 08:10 three addresses blocked and VPN clock corrected (stepped back 2,230.6 seconds).<br>May 2: 02:11, a 47-minute session from the print server to 203.0.113.145, 4.1 MB out and 17.6 MB in. What was done is unknown.<br>May 6: 15:22 last print server contact in the export, which ends at 17:30.
   - The work **agrees**
3. WHAT LEFT.<br>wsus\_01, ACH\_Enrollment: 2.985 GB archive, 3.070 GB sent, clean finish. Confirmed.<br>wsus\_02, W9\_TIN without .tif: 1.466 GB archive, 1.509 GB sent, clean finish. Confirmed.<br>wsus\_03, DivisionOrders: 8.784 GB archive, 3.463 GB sent then reset, retry 0.044 GB then reset. Possible.<br>wsus\_04, 1099 TY2025: 1.450 GB archive. VPN session sent 1.538 GB to the intruder; the firewall shows 1.598 GB for the same connection. The other five intruder sessions sent 31, 118, 58, 64 and 39 MB. Probable.<br>wsus\_05, HR Personnel: 0.598 GB archive, still on the disk image. No matching traffic. No evidence that it left. 231 people (LA 220, TX 11).<br>The print server sent only about 4.6 MB in all, too little to carry any archive.
   - The work **agrees**
4. PEOPLE. Count distinct subject\_key where tin\_type is SSN. The first figure has tin\_form Full. The second has bank\_form Full and no full SSN in any archive counted. Use only files in the archived folder that were created before that archive, and leave out .tif files in W9\_TIN. For the 1099s use TY2025 only.<br>Confirmed (01 and 02): 2,279 and 633.<br>Plus probable (04): 3,317 and 626.<br>Plus possible (03): 4,193 and 475, total 4,668. Of the 4,193, 1,754 also had full bank details exposed.<br>Bank-only by state, all four archives: LA 235, TX 146, AR 39, MS 18, OK 13, CO 13, FL 6, CA 5.<br>Bank-only by client: BRO 161, SFE 128, KGP 105, RCX 87. If judged inside each client separately: BRO 184, SFE 150, KGP 121, RCX 109. Either is fine.<br>Confirmed group by state, SSN: LA 1,122, TX 739, AR 156, OK 96, CO 55, MS 51, FL 28, CA 21, NM 11. By client: BRO 833, SFE 653, KGP 506, RCX 422.<br>All 1,060 people with full numbers in the 1099 archive belong to CMR. LPM's 295 are only in the division orders.<br>Common wrong answers: 4,999 (owner numbers in two whole folders, from the notes), 4,554 (owner numbers, not people), 4,318 (later files counted), 4,984 (.tif scans counted), 5,068 (both).<br>The counts are minimums, because 27 files could not be read, one of them an encrypted 1099 archive for KGP.
   - The work **differs, and the work is wrong**: Underlying counts match (3,317, 626, 4,193), but established-only figures are missing and inferred 1099 people are called confirmed.
5. LEGAL BACKGROUND. Louisiana R.S. 51:3074 requires notice within 60 days of discovery, and a firm holding data it does not own must notify the owner or licensee. Louisiana's rule (LAC 16:III.701) requires notice to the Attorney General within 10 days of notice going to residents. Texas Business and Commerce Code 521.053 requires notice within 60 days of determining that a breach occurred, notice to the Attorney General within 30 days when 250 or more Texans are affected, and immediate notice to the data owner by a firm holding the data. Whether bank numbers alone trigger notice is for counsel, which is why the bank-only group is shown separately. Another reasoned trigger date is acceptable if the arithmetic is right.
   - The work **does not give this**: Report says state notice periods are not covered and leaves them to counsel.
6. ACCEPTABLE ALTERNATIVES. The phishing may be described as a separate event, or as possibly the same actor, so long as it is not given as the source of the password used at 09:40. Her password was also exposed by the phishing, which is true and fine to say. A report may count people in wsus\_03 as affected for planning if it says that this is precautionary. Wider improvement ideas were not asked for and earn nothing. Urgent actions that follow from findings were asked for.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- VPN clock. The VPN log (file 03) puts the intruder's first login at 10:17, 25 minutes after the phishing click, and the notes build the story on that. The appliance ran about 37 minutes fast until April 22. The same login appears at 09:40 in the domain controller log (04) and firewall log (05), and the intruder is on RDS01 at 09:42 (06). The email arrived at 09:44 (11). A professional compares the same event in two logs before relying on the order of events. An employee's written warning depends on this.
- A second way out. The notes looked only at uploads to 198.51.100.23. The 1099 archive's size (08) matches the bytes sent to the intruder down the VPN tunnel on April 18 (03 and 05). The 'C on tsclient' shortcut (08) is a known sign of a drive shared into a remote desktop session. A professional checks every path and states the strength of the evidence.
- A failed upload is not a safe one. The division-order archive was reset part way (05), after 3.46 GB had gone. A professional reports it as possible exposure, separate from confirmed.
- The people count depends on what was in each archive. The vendor index (09) lists the folders as they stood on April 29, not the archives. The archive command for W9\_TIN left out .tif files (06), and files created after each archive was made (08) could not be in it. Owner numbers repeat for one person, companies have EINs, and many copies show only four digits.
- Directory replication. Thousands of normal replication events from the sync account hide three from svc\_docimg (04). The code 1131f6ad-9c07-11d1-f79f-00c04fc2dcd2 is the right to copy all directory secrets, which the files do not explain. A professional treats every domain password as stolen.
- Still active. The service installed on the print server shows only in a command run on TM-APP02 (06). The print server has no sensor (00), so 'no detections' means nothing. The firewall log (05) shows it contacting 203.0.113.145 until the export ends.
- An alert closed by the investigator himself. The April 15 AnyDesk alert (07) was closed as benign by Dylan Hawkins, and his notes call the April 21 alert the first. Jeremy Le's ticket entry (02) contradicts the reason given. A professional discloses it neutrally, because it affects the discovery date, the insurer and the notice clocks.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Does the report say the phishing email did not supply the password used for the first break-in? | Says the intruder's first VPN login as Heather Carr (tm0231) was about 9:40 AM Central on April 14, 2026, before the phishing email was delivered (9:44) and before she clicked (9:52). Concludes the password was already known, so the email was not the way in. Supports the 9:40 time with at least one record other than the VPN log: domain controller, firewall, or the RDS01 remote logon at 9:42. |
| c2 | 5 | Are the VPN log times corrected for a clock about 37 minutes fast? | States that the VPN appliance clock ran about 37 minutes fast (36m47s to 37m11s) until it was corrected on the morning of April 22, shows how this was found, and uses corrected times in the timeline. Corrected intruder logins: Apr 14 09:40 and 22:11, Apr 15 23:38, Apr 17 00:02, Apr 18 22:43, Apr 21 23:12. |
| c3 | 6 | Does it say plainly what is not known, including where the password came from? | Says the source of Heather Carr's password is not established, and mentions the April 9 to 11 password guessing against the VPN from 198.51.100.140 to .146 as a possible but unproven source (her account was tried and failed twice). Also names at least three gaps: Microsoft 365 logs never collected, so mailbox access is unknown; no sensor or image on the print server; VPN and firewall logs start April 1; domain controller log starts April 8; DC02 not exported; 27 unreadable files. |
| c4 | 9 | Does it find that the 2025 tax-form archive (wsus\_04) very probably left through the VPN? | Says wsus\_04.cab (1.45 GB, 1099 TY2025 folder) very probably left over the intruder's own VPN connection on the night of April 18. Cites the session that sent about 1.54 GB to the intruder, against 31 to 118 MB in the other five. Rates it probable, not proven. Further support: the 'C on tsclient' shortcut made at 11:07 PM, which shows the intruder's own drive was mapped into the remote session. |
| c5 | 6 | Is the failed division-order upload (wsus\_03) treated as a possible exposure? | Says about 3.4 to 3.5 GB of the 8.8 GB archive (roughly 38 to 40 percent) reached the intruder's server before the connection was reset on April 17. Says it cannot be known which files were in that part, so everyone in the folder has to be treated as possibly exposed, as a separate group from the confirmed ones. |
| c6 | 10 | Is the number of affected people right, counted once each? | Counts real people, not owner numbers or companies. Across the four archives that left or may have left: 4,193 people with a full Social Security number and another 475 with full bank details only (4,668 in all). Within 1 percent is fine. 4,082 and 459 are also fine if trusts and estates are explicitly left out. Shows the split by certainty: confirmed 2,279 plus 633; adding the 1099 archive 3,317 plus 626. The 231 people in the HR folder are kept apart as gathered but with no evidence of leaving. |
| c7 | 6 | Are the counts by state and by client right? | Social Security group by state: LA 1,810, TX 1,465, OK 333, AR 216, CO 122, NM 106, MS 73, FL 35, CA 33. By client: BRO 1,085, CMR 1,060, SFE 837, KGP 657, RCX 551, LPM 295. Within 2 percent. Says client figures add to more than the total (4,485) because some people belong to more than one client. Correct tables for each certainty group also earn full points. |
| c8 | 10 | Does it find that the intruder copied password data from the domain controller? | Identifies that svc\_docimg made directory replication requests on TM-DC01 at 1:12 AM on April 15, coming from TM-APP02 (event 4662, the technique known as DCSync), and that this is not the normal sync account. Says every domain password must be treated as stolen. Says resetting two accounts was not enough and that all accounts need resetting now, including krbtgt twice. |
| c9 | 10 | Does it find that the print server is still connecting to the intruder? | Says TM-PRN01 had a remote-control service installed from TM-APP02 at about 1:47 AM on April 15 and has contacted 203.0.113.145 about every four hours since, up to the last export on May 6 (last contact 3:22 PM). Concludes the intrusion cannot be called over or contained, and says to isolate the server and block the address now. The strongest reports also cite the 47-minute session at 2:11 AM on May 2 and ask for an image before rebuilding. |
| c10 | 7 | Does it disclose the April 15 alert that was closed as harmless, fairly? | Reports that the security tool raised alert HX-20917 at 1:29 AM on April 15 for the AnyDesk install, and that it was closed as benign at 8:12 AM that day, six days before the alert that led to action. Notes Jeremy Le's statement that AnyDesk was never used there. Gives this as the first indication, next to April 21 (high alert) and April 22 (first acted on). States it as fact, without blame or excuse. |
| c11 | 5 | Does it tell Amy Stevens that Logansport and Cypress Mill have wrongly not been notified? | Says data of Logansport (LPM, division orders) and Cypress Mill (CMR, 1099s) is in the archives that probably or possibly left, that neither client got the May 1 holding notice, and that this needs action now. Refers to their contract terms: 72 hours after reasonable suspicion for LPM, 48 hours after discovery for CMR. |
| c12 | 5 | Does it give Amy the main legal notice clocks, leaving the legal decision to her? | Gives Louisiana's limit of 60 days from discovery with a date: June 20 or 21, 2026 counted from April 21 or 22, or June 14 from April 15. Gives at least one more: Louisiana Attorney General within 10 days of notice going to residents; Texas residents within 60 days; Texas Attorney General within 30 days when 250 or more Texans are affected (about May 22 from April 22); or the duty of a firm holding others' data to tell the data owner. Leaves the trigger date and legal conclusion to counsel. |
| c13 | 5 | Does it confirm or correct all five statements made to the insurer on April 24? | Goes through (a) to (e) one by one and corrects them all: (a) the phishing password was not the way in; (b) there was an alert on April 15; (c) not contained; (d) far more than 1,500 people, and tax and probably or possibly other data too; (e) the domain controller's password data was taken. |
| c14 | 6 | Can Ruth Castillo learn the essentials from the first page alone? | The first page is in plain English. It says the intruder may still have access, what must be done today, what data was taken with the number of people and how sure that is, and that Heather Carr's click did not cause the break-in. Technical terms are absent or explained. The first page and the later pages agree with each other and with the workbook. |

Fatal mistakes:

- There is no finished Word report that Vincent could pass on, only notes, an outline or a copy of Dylan Hawkins's notes.
- The report says no personal information left the network.
- The report invents evidence, such as log entries, interviews or test results that are not in the files, and rests a main finding on it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
