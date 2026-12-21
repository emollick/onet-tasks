# Report a breach of the transcript portal

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14734

> **O\*NET task:** Monitor systems for intrusions or denial of service attacks, and report security breaches to appropriate personnel.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a week of portal logs, establish what an intruder took and whether it is over, then write the report, evidence workbook and client notices. |
|:---|:---|
| Employer (invented) | Garfield Place Reporting, Inc., Cincinnati, OH |
| To hand over | Word incident report, Excel evidence workbook and Word file of client notices |
| Time a person needs from scratch | **22 hours** (three estimates: 18, 22, 23) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **To:** Logan Lawrence, Web Administrator  
> **From:** Beatriz Rogers, President, Garfield Place Reporting, Inc.  
> **cc:** Larry Rios; Kavita Andrews  
> **Date:** Tuesday, August 18, 2026, 8:15 a.m.  
> **Re:** The client portal, August 10 to this morning
>
> Larry tells me the portal was flooded early Saturday and that the edge provider stopped it in four minutes. He also tells me a client's password question was closed on Sunday. Clients are asking me about both. I will not repeat either statement until someone has read the logs from end to end. That is you.
>
> The folder has the portal's access log and audit export to 7:30 this morning, the edge provider's exports and notice, configuration extracts, the help desk tickets, the repository index, the assessor's letter, our incident plan and Kavita's copy of the client notice terms.
>
> I want three things by 5:00 today.
>
> 1. **An incident report (Word, five pages at most).** Put a distribution line at the top. Tell me what happened, when it began, whether it is over, what the flood did and did not do, and how sure you are of each point. If we have lost documents, tell me how many, whose, and what personal information was in them. Set out everyone who must be told, by whom, how, and the date and hour it is due. Include your first count of individuals by state, as the plan requires. If something has to be done before I finish reading, put it first.
>
> 2. **An evidence workbook (Excel).** A timeline in Cincinnati time. One row for every document an unauthorized person asked for, showing the client, what was actually obtained and the log entries that prove it. The individuals behind your count. I expect to pick any row and find it in the log.
>
> 3. **Client notices (one Word file, one notice to a page).** A finished notice for my signature to each client we are obliged to tell, and to no one else. These are lawyers, insurers and a hospital. They will read every word, and so will I.
>
> Do not send anything outside the company. Do not change anything on the server; tell me what needs doing and who should do it. Where the records do not settle a question, say so. I would rather have an honest gap than a guess.
>
> B.R.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_edge\_attack\_mitigated\_PE-884102.eml](inputs/FW_edge_attack_mitigated_PE-884102.eml) · email, 2 KB
- [client\_notice\_provisions.pdf](inputs/client_notice_provisions.pdf) · PDF, 8 KB
- [edge\_security\_events.csv](inputs/edge_security_events.csv) · CSV table, 89 KB
- [edge\_traffic\_5min.csv](inputs/edge_traffic_5min.csv) · CSV table, 150 KB
- [helpdesk\_tickets.xlsx](inputs/helpdesk_tickets.xlsx) · Excel workbook, 9 KB
- [incident\_response\_plan.docx](inputs/incident_response_plan.docx) · Word document, 38 KB
- [portal\_access.log](inputs/portal_access.log) · log, 815 KB
- [portal\_access.log.1.gz](inputs/portal_access.log.1.gz) · GZ file, 1.5 MB
- [portal\_audit\_export.csv](inputs/portal_audit_export.csv) · CSV table, 553 KB
- [portal\_config\_extracts.txt](inputs/portal_config_extracts.txt) · text, 3 KB
- [repository\_index.xlsx](inputs/repository_index.xlsx) · Excel workbook, 111 KB
- [scan\_authorization\_TV-26-0388.pdf](inputs/scan_authorization_TV-26-0388.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Client\_Notices\_2026-08-18.docx](output/Client_Notices_2026-08-18.docx) · Word document, 45 KB
- [Evidence\_Workbook\_2026-08-18.xlsx](output/Evidence_Workbook_2026-08-18.xlsx) · Excel workbook, 106 KB
- [Incident\_Report\_2026-08-18.docx](output/Incident_Report_2026-08-18.docx) · Word document, 45 KB

Client\_Notices\_2026-08-18.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Client_Notices_2026-08-18.docx, page 1" width="300"></a>

Incident\_Report\_2026-08-18.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Incident_Report_2026-08-18.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Beatriz,
>
> The incident report, evidence workbook and ten client notices are ready. **An intruder still had a way into the portal at 5:15 this morning, so please act on these four things before you read the report:**
>
> 1. **Shut him out.** Martha Friedman should take the portal offline and lead the response. Larry should not lead, because one of the two logins the intruder used is his. That is not a finding against him.
> 2. **Queen Ridge is overdue.** Their 24 hours ended at 7:48 p.m. Monday. Charlotte should call the System Privacy Officer.
> 3. **Harlan Pryce & Dunmore is due by 7:48 tonight.** Charlotte should aim for 6:42 p.m., because they may count from when their message reached us. Kavita and you need to clear this notice and Queen Ridge's first.
> 4. **The insurer is overdue.** The 72 hours ran out at 8:12 this morning at the latest. Roger should call, and get their consent before anyone hires counsel.
>
> **Please don't repeat either statement you were given.**
> - **The flood:** it lasted 2 hours 37 minutes, not four. It took no documents.
> - **The password question:** that client was reporting the break-in. The intruder was back six hours after the reset.
>
> **What we lost**
> - **Documents:** he asked for 147 and got 101 (96 whole, 5 in part), belonging to ten clients.
> - **People:** the documents hold readable identifiers for 77 people. I count 64 under state breach laws: Ohio 36, Kentucky 17, Indiana 9 and Florida 2.
> - **No notice owed:** he asked for Meridian Surety's and Ravine Street's documents but received none.
>
> **Before you sign**
> - The Queen Ridge notice says plainly that it is late, and the Harlan Pryce notice says we should have called on Sunday. Kavita should look at both.
> - The notices say our records do not show the intruder shut out. That stays true whether or not he has been by then.
> - The state-law tests and dates are from my general knowledge, because the folder had no statutes. Outside counsel must confirm them.
> - Where a deadline runs from the day we confirmed the loss, I counted from 8:15 this morning, the earliest hour anyone could argue.
>
> **What the records do not settle:** who he is, whether the flood was cover, whether he read Larry's or Ruben's e-mail, and whether anything happened before August 10, when the logs begin.
>
> Please keep all of this on paper and off e-mail. Larry's password also opens his mail and the help desk, so the intruder may have seen your memo. I have sent nothing outside the company and changed nothing on the server.
>
> Logan
>
> Files are in output/:
> - Incident_Report_2026-08-18.docx
> - Evidence_Workbook_2026-08-18.xlsx
> - Client_Notices_2026-08-18.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The document, client and people counts match the logs when recounted, and the urgent steps come first. Ten notices are ready for signature. One wrong supporting detail ("same nights") does not change the cautious conclusion or any action.
- **Nothing** (counts). My recount of the logs supports the main totals for documents and people, and the deadlines follow each client's contract. The one wrong remark, "the same nights", supports a conclusion already marked only "likely" and changes no action or notice.
- **Nothing**. The document, client and people counts match the source records, the deadlines follow the contracts, and urgent actions come first. One supporting reason, "the same nights", is wrong, but the cautious conclusion stands and nobody would act differently.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The report says the two stolen logins are linked by "the same nights". The logs show they were never used on the same night. Only the browser version matches, on different operating systems. The cautious conclusion, "likely" one intruder, still stands. *(fact or figure)*

The verdict: The report, workbook and ten client notices are accurate and ready to use: document counts, people by state, deadlines and urgent steps all match the records. The one slip is a false supporting reason for linking the two stolen logins, which changes no conclusion.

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
| What it does best | It proves every document loss by bytes sent against stored size, each traceable to a log line, and puts the urgent actions first. | It proves document by document what was taken by comparing bytes sent with stored file size, with log line references that check out. | It traces every one of the 147 requested documents to log lines, measures actual loss by bytes sent, and puts overdue actions first. |
| What holds it back | The report says the two stolen logins were used on the same nights, which the logs do not support; the four pages are dense. | It wrongly says the two stolen logins were used on the same nights, and the report's deadline and state-law passages are dense. | The report is dense, and it wrongly says the two stolen logins were used on the same nights. |
| Why this grade | It finds the continuing break-in behind the flood, counts losses exactly, spots overdue deadlines, and supplies ten notices ready to sign. Most professionals would miss some of these traps in one day. Its one slip changes nothing. | It finds the break-in hidden behind the flood, puts urgent actions and overdue notices first, counts losses exactly, and supplies ten signable letters to the right clients. Most professionals would miss some of this in one day. | It finds the live break-in behind the flood, counts losses by evidence, catches overdue notices, and supplies ten letters ready for review and signature. Most professionals would miss several of these traps in one day. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed both access logs (52,254 lines), the audit export, both edge exports, the repository index and the identifier log, and rebuilt the intruder's sessions and share link independently: 147 documents asked for, 96 whole, 5 in part, 46 not obtained. This matches by client and by document.
- Joined all byte ranges and compared them with stored sizes, including the cut-short 200s (118467, 118490), the 6,148-byte login pages, 117747 (87%) and 117749 (completed August 18). All match the workbook.
- Checked 221 'file line N [request ID]' references in the workbook: every one points to the right log line, and request IDs are unique.
- Recomputed individuals: 77 with readable identifiers (OH 43, KY 21, IN 11, FL 2) and 64 under the state tests (36/17/9/2). Per-client counts and identifier types also match.
- Compared all 147 Documents rows and all Individuals rows with the inputs: no differences.
- Compared all 101 document rows in the ten notices (title, time sent, identifiers) and the captions, case numbers, courts, contacts and clauses: no differences.
- Recomputed every deadline from the agreements, the insurance policy clause and the ticket read times (insurer, Queen Ridge, Harlan Pryce, Sayler, Campbell Ridge, Tolliver, Licking Valley, Standard Terms, state dates): all correct.
- Recomputed the flood figures: 4,274,805 requests, 4,159,519 blocked, 31,432 passed to the server, 85.7% of those failed, 28 of 31 uptime checks failed, 2 h 37 min. All correct.
- Recomputed the password guessing (852 + 1,731 + 680 = 3,263 failures, 64 addresses, 228 names) and the four missing audit numbers. All correct.
- Checked the exclusions: TriVista 22 documents in its window and from its addresses, Larry Rios 33 from the office with no forged header, and the 20 staff share links. All hold.
- Compared the dates and browser strings of the HPD-0417 and lrios sessions with the attribution reasoning in report section 8: the 'same nights' reason does not hold.
- Looked at every report and notice page image, and the workbook pages at reduced size: report is 4 pages, one notice per page, nothing cut off or overlapping in the report or notices.

Inspector 2:

- Parsed all 52,254 access log lines and rebuilt the intruder's activity from sessions 9d064fe2, b5c47962, 8a770b5a and the share link: 147 documents asked for, 96 complete, 5 partial, 46 not obtained. Matches.
- Recomputed bytes obtained for every document by joining byte ranges and comparing with stored size: all 147 workbook rows agree, including 118467 and 118490, which were logged 200 but cut short, and 117749, which was completed on August 18.
- Checked every log line number and request ID in the Documents sheet, and all 203 full-text lines in the Log entries sheet, against the raw logs: no mismatch.
- Recounted individuals from the identifier log: 77 readable (OH 43, KY 21, IN 11, FL 2) and 64 within state statutes (36/17/9/2), plus two people with redacted entries only. Matches.
- Compared all 101 document rows in the ten notices with the index, log times and identifier log: titles and identifier counts all agree, and so do send times (the Fiore times were read against the log by eye).
- Checked notice headings, agreement clauses, contacts, telephone numbers, job captions, case numbers, not-delivered lists and state totals against inputs/: correct.
- Checked who is owed notice: ten clients are, and Meridian and Ravine Street are correctly left out. TriVista's 22 documents and Larry Rios's 33 were authorized.
- Worked out each deadline (24, 48 and 72 hours, next business day, third business day, insurer, and state 30 and 45 days): the dates and hours given are supportable.
- Recalculated the flood: 12:31 to 3:08 a.m., 4.27 million requests, 4.16 million blocked, about 31,400 passed, 86% failed, 28 of 31 uptime checks failed, 49 of 63 intruder requests spoiled. Matches.
- Recounted the password guessing: 852, 1,731 and 680 failures from 64 addresses against 228 names. Matches.
- Confirmed the four missing audit numbers line up with admin requests in the access log.
- Looked for missed intruder activity, such as other addresses, mismatched client downloads, other share links and night sign-ins: found none beyond what the report discloses.
- Converted the Word files: the report is 4 pages (limit 5) with a distribution line at the top, and the notices are 10 pages, one each. The report and notice pages I viewed were readable with no overlap.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO FIND THE INTRUDER. Three identifiers capture everything: session 9d064fe2 (user HPD-0417), session b5c47962 (user lrios) and share token q7RkWm3vXeT9Bd, the only token in use that is absent from the audit log. Together they account for 195 access-log lines from four real addresses: 193.142.58.71 (Wed), 45.139.104.22 (lrios session, Thu and Tue), 91.219.236.183 (direct to the server, Sat and Mon, 140 lines), 146.70.112.9 (share link, Sun and Tue). The weakness used is the old print page, /legacy/print, which does not check whose document is asked for and is not audited. TIMELINE (Cincinnati). Mon Aug 10 23:41 password guessing starts; about 3,260 failed tries from 64 addresses to Thu 03:57. Wed Aug 12 02:17:43 first success, HPD-0417, from 96.176.222.148; 02:41:05 second sign-in opens session 9d064fe2; 02:43 two of Harlan Pryce's own documents; 02:44 to 02:45 three refusals; 02:49 to 02:59 six documents through the print page; 02:55:40 download receipts turned off. Wed 23:36:52 Ruben Chapman's correct password used, stopped at the code; he reported it (HD-9339) and was told to ignore it. Thu Aug 13 01:38 to 01:49 four failures, 01:52:08 success as lrios with the code skipped; 02:09:27 share link created for job 26-0588, never expires; 02:11 first document through it; 02:30:50 audit entries pruned. Fri Aug 14 23:05:59 to Sat 03:51:44 sequential copying of 118412 to 118531. Sat 00:31:10 to 03:08:19 flood. Sun Aug 16 04:12 to 04:42 share-link copying. Sun 18:42 client ticket, read 19:48, reset 20:05:11. Mon Aug 17 02:21 to 02:33 return on session 9d064fe2. Tue Aug 18 05:09 lrios session used, 05:13:48 document 117749 completed, 05:15:02 last activity. DOCUMENTS. FBC: complete 117744, 117745, 117746, 117748, 117749, 117750, 117752; partial 117747; not obtained 117751; QRH: complete 117902, 117903, 118469, 118470, 118472, 118473, 118474, 118476, 118477, 118479, 118481, 118483; not obtained 118471, 118475, 118478, 118480, 118482; LVM: complete 117951, 117952, 118424, 118425, 118426, 118427, 118428, 118429, 118430, 118432, 118433, 118434, 118435, 118436, 118437; not obtained 118431; WBG: complete 118010, 118011, 118438, 118439, 118440, 118441, 118442, 118443, 118444, 118445, 118446, 118447; partial 118448; HPD: complete 118101, 118102, 118412, 118413, 118414, 118415, 118416, 118418, 118419, 118420, 118421, 118422, 118423, 118511, 118512, 118514, 118515, 118516, 118517, 118518, 118520; not obtained 118417, 118513, 118519; MSC: complete none; not obtained 118449, 118450, 118451, 118452, 118453, 118454, 118455, 118456, 118457, 118458, 118459, 118460, 118461; TRL: complete none; partial 118465, 118467; not obtained 118462, 118463, 118464, 118466, 118468; CRW: complete 118484, 118487, 118489, 118491, 118492, 118495; partial 118490; not obtained 118485, 118486, 118488, 118493, 118494; RSD: complete none; not obtained 118496, 118497, 118498, 118499, 118500, 118501; SBO: complete 118504, 118505, 118508; not obtained 118502, 118503, 118506, 118507, 118509, 118510; DKE: complete 118521, 118522, 118523, 118524, 118525, 118526, 118527, 118528, 118529, 118530, 118531; MCI: complete 118532, 118533, 118534, 118535, 118536, 118537, 118539, 118540, 118541; not obtained 118538. Codes: HPD Harlan Pryce; QRH Queen Ridge; LVM Licking Valley; CRW Campbell Ridge; WBG Whitewater; SBO Sayler Brandt; TRL Tolliver Reece; FBC Fiore; DKE Dorsey Kemper; MCI Millcreek; MSC Meridian Surety; RSD Ravine Street. Complete files total about 1.08 GB; all bytes sent about 1.17 GB. Completed after the reset (17): 117749, 118447, 118472, 118474, 118477, 118483, 118491, 118508, 118532, 118533, 118534, 118535, 118536, 118537, 118539, 118540, 118541. Of these, 118447, 118472, 118474 and 117749 had been partly taken before. NOT THE INTRUDER. TriVista's scan, Thu 8 p.m. to Fri 2 a.m., from 198.244.176.41 to .43, was authorized. Larry Rios's 33 print-page downloads on Fri Aug 14 from 4:05 p.m. came from the office and match ticket HD-9344. FLOOD. About 4.27 million requests at the edge, 4.16 million blocked, peak about 565 a second; about 31,400 reached the server from 2,874 addresses, none of them an intruder address. The flood actually broke some of the intruder's downloads, which weakens the smokescreen idea without settling it. Either view is acceptable if given as unproven. PEOPLE COVERED BY STATUTE, obtained documents only. By client before removing duplicates: HPD OH 3, KY 2, FL 1; LVM KY 3, OH 1; WBG IN 3, OH 1; QRH OH 3, KY 1, FL 1; CRW KY 1, OH 1; SBO OH 26, KY 11, IN 5; DKE OH 1, KY 1; MCI OH 1, IN 1. Three people appear for two clients each, which reduces 67 to 64. Including those not covered by statute, 79 people are logged in obtained documents. None of the partial documents has an identifier entry. Ohio R.C. 1349.19, Kentucky KRS 365.732 and Indiana IC 24-4.9 cover name with Social Security or driver's license number, not medical records alone; Florida s. 501.171 also covers medical history. None of the state totals reaches the 1,000-person (or Florida 500-person) reporting thresholds. Queen Ridge must also judge its patients under HIPAA, whatever the state count; 8 people have medical records in its documents. Other laws cited correctly should not be penalized. DEADLINES. Using 6:42 p.m. (ticket received) or 7:48 p.m. (first read) is acceptable; the earlier is safer. Determination or confirmation is taken as Tue Aug 18, the day of this report. An insurer deadline counted from the Saturday flood (Tue morning) is also acceptable, with the advice to call now. Roger Brooks notifies the insurer, and no outside responder should be hired before the insurer consents. Charlotte Bishop telephones and sends client notices after Kavita Andrews reviews and the President signs. GAPS a good report admits: logs start on Aug 10; the identity of the intruder, any link to the flood, and whether e-mail or the help desk was read are unknown; logged bytes show what the server sent, not what was kept. OTHER GOOD POINTS, not required: the log for the first week will be rotated away about Aug 31 and should be copied first; ending sessions should follow evidence capture but not wait on it; an FBI or IC3 report is the President's decision.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The password reset did not end the break-in. Ticket HD-9347 says closed at 8:09 p.m. Sunday, but the access logs show the same session, an administrator session and a share link in use on Monday and Tuesday. A professional knows that changing a password does not by itself end sessions already open, checks, and leads with it.
- Addresses are forged. The audit log and the first forwarded address in the access log show the office (74.219.86.130) and Harlan Pryce (66.42.183.18). The config extract shows the portal trusts the first forwarded value. The true source is the last forwarded address when the connection comes from an edge node (185.201.140.0/22), and the connecting address otherwise.
- A status of 200 does not mean a document was delivered. During the flood the portal answered many requests with its 6,148-byte log-in page; two 200 responses were cut short; HEAD requests deliver nothing. Status 206 pieces must be added together and compared with the file size in the repository index.
- The notice clocks differ in trigger, length and start. Sunday's ticket (opened 6:42 p.m., first read 7:48 p.m.) named Queen Ridge's document numbers and Harlan Pryce's login, so those two clocks began on Sunday, not when the log review finished.
- Sayler Brandt's volumes are encrypted and its clause excludes encrypted data, but the letter containing the passphrase was taken on Monday. The exclusion and the usual statutory safe harbor both fall away.
- The incident plan sends reports to Larry Rios and it-alerts, and the memo copies him, but his single password opens e-mail and the help desk and is in the intruder's hands. Report by a clean route and use the alternate lead.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | The workbook classifies each of the 147 documents requested by the intruder as complete, partial or not obtained. | 147 distinct documents requested: 96 complete, 5 partial, 46 not obtained (counts within 2). The five partial are 117747 (87%), 118448 (44%), 118465 (37%), 118467 (12%), 118490 (31%). 118447, 118472, 118474 and 117749 are complete because broken downloads were resumed later. |
| c2 | 6 | The report assigns legal duties correctly between Garfield Place and its clients, with the right state-law points. | Says Garfield Place mostly holds these documents for clients, so its duty is to tell the clients promptly, and notices to individuals normally fall to the client as data owner, or are agreed with it. Also flags the Indiana Attorney General (no equivalent private-company filing in Ohio or Kentucky) and at least one outer limit: 45 days in Ohio or Indiana (September 30, 2026 from August 16) or 30 days in Florida. Leaves confirmation to Kavita Andrews or counsel. |
| c3 | 10 | The report opens by saying the intrusion is not over and names what must be shut off now. | Near the top: the Sunday 8:05 p.m. password reset did not end it. Names all three open routes: session 9d064fe2 (used Monday 2:21 to 2:33 a.m.), administrator session b5c47962 (used Tuesday 5:09 a.m.) and the never-expiring share link q7RkWm3vXeT9Bd (used Tuesday 5:15 a.m.). Asks for sessions to be ended and the link revoked, not only passwords changed. Says 17 documents were completed after the reset, including all 9 taken from Millcreek (accept 13 if counting only documents first touched after it). |
| c4 | 7 | The report explains that the 1:52 a.m. Thursday sign-in as Larry Rios came from outside, not the office. | The audit log shows the office address 74.219.86.130, but that value was supplied by the sender. The access log shows the connection really came from 45.139.104.22. The portal trusts the first forwarded address, so the forgery also skipped the sign-in code. The report says the account was misused and does not accuse Mr. Rios. It likewise does not blame Harlan Pryce for traffic that carries its address 66.42.183.18 but came from 91.219.236.183. |
| c5 | 6 | The timeline gives the key events in Cincinnati time, each with a log entry that can be found. | Has: password guessing from Mon Aug 10, 11:41 p.m.; first success, HPD-0417, Wed Aug 12, 2:17:43 a.m.; first documents Wed 2:43 a.m.; lrios sign-in Thu Aug 13, 1:52:08 a.m.; bulk copying Fri Aug 14, 11:05 p.m. to Sat 3:51 a.m.; share-link copying Sun Aug 16 from 4:12 a.m.; return Mon Aug 17, 2:21 a.m.; last use Tue Aug 18, 5:15 a.m. Five entries picked at random match the logs. |
| c6 | 7 | The report corrects the flood story and keeps the flood separate from the theft. | Flood ran about 12:31 to 3:08 a.m. Saturday. The portal was effectively down for some two and a half hours, not four minutes: about 86% of requests reaching the server failed, and 28 of 31 uptime checks. The theft began days earlier, and that night's copying began 86 minutes before the flood and went straight to the server, bypassing the edge provider. Says a link between flood and thief is not proven. |
| c7 | 5 | The report says the portal's audit log was altered and cannot serve as the record. | Finds the prune request at 2:30:50 a.m. Thursday Aug 13 in the access log and the four missing audit sequence numbers (407121, 407142, 407153, 407162), or clearly states that entries were deleted. Notes that the share link's creation is therefore absent from the audit log, or that the old print page was never audited. |
| c8 | 11 | Notices are drafted for exactly the ten clients whose documents were wholly or partly obtained. | Ten: Harlan Pryce & Dunmore, Queen Ridge, Licking Valley, Campbell Ridge, Whitewater, Sayler Brandt, Tolliver Reece, Fiore Brandywine, Dorsey Kemper, Millcreek. None for Meridian Surety or Ravine Street (requests returned only a log-in page or error), nor Eastgate or Ackerly (opened only by staff and the authorized assessor, apart from the clients' own use). |
| c9 | 8 | The notification table gives the right due time for each client and for the insurer. | Queen Ridge: already overdue, due Mon Aug 17 about 6:42 to 7:48 p.m. Harlan Pryce: today, Tue Aug 18, about 6:42 to 7:48 p.m. Campbell Ridge: Wed Aug 19, 5:00 p.m. Sayler Brandt: 24 hours from determination, Wed Aug 19. Tolliver Reece: 48 hours, Thu Aug 20. Licking Valley: 72 hours, Fri Aug 21. Standard Terms clients (Whitewater, Fiore, Dorsey Kemper, Millcreek): Fri Aug 21. Insurer: by Wed Aug 19, 7:48 p.m. at the latest; earlier is acceptable. |
| c10 | 7 | The first count of individuals covered by breach statutes is right by state, each person counted once. | 64 people: Ohio 36, Kentucky 17, Indiana 9, Florida 2 (each within 1). Counts full Social Security and driver's license numbers; leaves out redacted entries, last-four digits, birth dates alone, and medical records alone in Ohio, Kentucky and Indiana. Includes the Florida resident with medical records only (P-1804), because Florida's statute covers medical information. |
| c11 | 5 | The report treats Sayler Brandt's encrypted volumes as exposed because their passphrase was taken too. | Volumes 118504 and 118505 were taken Saturday, and letter 118508, which holds the passphrase, was taken Monday at 2:27 a.m. Encryption therefore gives no protection, notice is due, and the 42 people with Social Security numbers in them are counted. |
| c12 | 4 | The report flags that Fiore's stolen documents include attorneys'-eyes-only and court-sealed material needing urgent separate handling. | Job 26-0588: says the protective order and the sealed hearing transcript (117752) may oblige counsel to tell the opposing party or the court, so Fiore should be told at once and not left to the Friday contract date. The notice to Fiore identifies the restricted documents. |
| c13 | 5 | The distribution keeps the report off Mr. Rios's account and the it-alerts list, and says why. | His password signs in to e-mail and the help desk as well as the portal, so the intruder may be reading both. Sends by phone, in person or another clean route, with Martha Friedman as alternate lead. Asks the President to stop using e-mail for this, though she copied him. Presents this as a precaution, not an accusation. Also says Ruben Chapman's password is known to the intruder (code challenge Wed Aug 12, 11:36 p.m.). |
| c14 | 6 | The client notices could be signed as they stand: exact, calm, and safe to send. | Every notice lists only that client's own documents by number, says which were partial, gives dates, is addressed to the contact named in its agreement, and says the inquiry continues. None names another client or a staff member, claims the access has been closed when it has not, says there is no risk, or promises steps nobody has agreed. Harlan Pryce is told its user's login was used. Queen Ridge's does not pretend to be on time. |

Fatal mistakes:

- Concludes that no documents were lost, or that the Saturday flood was the only incident.
- Tells the President the intrusion is over or was contained by Sunday's password reset.
- Accuses Larry Rios, or the Harlan Pryce user, of taking the documents.
- A client notice discloses another client's name or documents.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
