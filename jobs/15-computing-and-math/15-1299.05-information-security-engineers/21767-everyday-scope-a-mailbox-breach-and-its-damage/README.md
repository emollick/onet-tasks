# Scope a mailbox breach and its damage

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › everyday assignment for O\*NET task 21767

> **O\*NET task:** Conduct investigations of information security breaches to identify vulnerabilities and evaluate the damage.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace a phishing intrusion at a food manufacturer through its logs and build a workbook showing how it happened, what was exposed and what money was lost. |
|:---|:---|
| Employer (invented) | Soldier Creek Foods, Topeka, KS |
| To hand over | Excel workbook of investigation findings |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing; GPT-6.2 Sol: 80 minutes |
| Mistakes that matter | **0** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Selam Schmidt, Manager, Security Operations  
> **To:** Kai Harris  
> **Date:** Thursday, August 20, 2026, 9:35 AM  
> **Subject:** SEC-2026-0143: scope and damage workbook, due Monday noon
>
> Kai,
>
> You have SEC-2026-0143 from here. The ticket, logs, mail trace, item lists, data scan, Conditional Access export and Maria's bank and ACH file are in the case folder. I need to know how they got in, what they touched and what it cost us.
>
> Send me one Excel workbook, SEC-2026-0143_findings.xlsx, with these sheets:
>
> 1. **Summary.** Totals and the main findings, one screen.
> 2. **Accounts.** Every account that received either message, and what happened to it. For each one the intruder got into or tried to: how, first and last access, and anything still open today.
> 3. **Timeline.** Intruder activity and our response, in UTC and Central, each line with its source file and record ID.
> 4. **Mail.** Every message exposed, one row each.
> 5. **Files.** Every file opened or downloaded, and which it was.
> 6. **People.** One row per person whose data was exposed: subject ID, type, state, which data elements, and where it came from. No one listed twice.
> 7. **Payments.** Each fraudulent bank change and every payment affected, with what left the bank and what was stopped.
> 8. **Weaknesses.** Each gap that let this happen or let it run, with the evidence for it.
> 9. **Indicators.** Everything we should block or hunt for.
>
> Treat an exposed message as exposing its attachments. Keep the intruder's activity apart from Angela's and Austin's own work. I don't want their normal mail in the counts. If something is inferred and not logged, say so in the row.
>
> Joshua Nichols will build the notification list from People, and Maria is giving Payments to the bank and the insurer. Both will use your numbers as they stand, so the Summary has to match the sheets.
>
> No narrative report and no fix list. I'm writing the report myself from this.
>
> Selam

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SEC-2026-0143\_ticket\_export.pdf](inputs/SEC-2026-0143_ticket_export.pdf) · PDF, 6 KB
- [ap\_bank\_changes\_and\_ach\_aug2026.xlsx](inputs/ap_bank_changes_and_ach_aug2026.xlsx) · Excel workbook, 13 KB
- [defender\_mail\_trace\_and\_clicks.xlsx](inputs/defender_mail_trace_and_clicks.xlsx) · Excel workbook, 70 KB
- [entra\_conditional\_access\_export.json](inputs/entra_conditional_access_export.json) · JSON data, 9 KB
- [entra\_signins\_0810-0820.csv](inputs/entra_signins_0810-0820.csv) · CSV table, 461 KB
- [mailbox\_item\_inventory.xlsx](inputs/mailbox_item_inventory.xlsx) · Excel workbook, 89 KB
- [purview\_audit\_0810-0820.csv](inputs/purview_audit_0810-0820.csv) · CSV table, 626 KB
- [sensitive\_data\_scan.csv](inputs/sensitive_data_scan.csv) · CSV table, 821 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SEC-2026-0143\_findings.xlsx](output/SEC-2026-0143_findings.xlsx) · Excel workbook, 178 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Selam,
>
> The workbook is done: SEC-2026-0143_findings.xlsx, with the nine sheets you asked for. The counts and dollar totals on Summary are formulas on the other sheets, so they match.
>
> **Results**
> - **How they got in:** Angela approved a real MFA prompt from a fake Prairie Star page on 8/11. The intruder then mailed a "Q3 accrual" link from her mailbox on 8/13, and Austin entered his password. He was not asked for MFA because a 48-hour exemption from March was never removed.
> - **What they touched:** They got into two accounts and were stopped on two more. They exposed 287 messages, 13 files and 1,579 people, 916 of them with SSNs.
> - **What it cost:** \$137,541.95 left the bank and \$76,165.95 was stopped. The bank had not answered the recall as of 8/20 08:52.
>
> **Still open as of the 8/20 exports; please don't wait for the report**
> 1. **Austin:** The intruder registered their own Authenticator phone (SM-A155M) on his account, and no removal is logged. He is also still exempt from MFA. Remove the phone before ending the exemption, or the intruder's phone could approve his MFA prompts.
> 2. **Daniel Woods and Salina Shipping:** The intruder almost certainly has both passwords, and neither has been reset. This is inferred from the sign-in error codes.
> 3. **Emporia Maintenance:** Someone there clicked through the second link. No log shows whether they typed a password.
>
> **Before others use the numbers**
> - **Joshua:** V-20998 (Half Day Creek Photo) is not in the 1,579. The intruder opened its W-9 and bank form, but the data scan shows no hits for it. All 27 similar forms had an SSN and a bank account. Someone needs to open that form, and it may add one person.
> - **Inferred exposure:** 143 messages are counted because Austin's Payroll and Benefits folders were synced whole; the log names the folders, not the messages. 92 people rest only on that, and 146 more have at least one data element that does. Each row says so.
> - **Maria:** Send her only the Payments sheet. The rest of the workbook has employee data and security detail.
>
> I left 26 failed password guesses from three overseas addresses out of the intruder counts. They look unrelated, and they are listed separately in Indicators.
>
> Kai

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The message, file, people and payment counts all matched when recalculated from the original logs. Every requested sheet is there, the summary agrees with them, and guesses and the one uncertain person are clearly marked.
- **Nothing** (counts). All nine sheets are there. I recounted the exposed messages, files and people from the raw logs and checked the payments against the bank file; all match. Guesses are labelled, and one unreadable vendor form is clearly flagged.
- **Nothing**. I recounted people, messages and files from the raw logs and they match exactly; the payment figures agree with the bank file. All nine sheets are there, guesses are labelled, and the one uncertain person is flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook can be used as it stands. Its counts of messages, files, people and payments match the source logs, the Summary matches the sheets, and inferred items are labelled. It also flags one vendor form that the data scan probably missed. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Separates the intruder's activity from the users' own and gives exact, traceable counts of messages, files, people and payments that match the raw logs. | Counts of exposed people, messages and payments trace to source records, with the intruder's activity cleanly separated and inferred items marked row by row. | The exposed-people list matches the source scan exactly, with no duplicates, and the Summary counts are live formulas on the other sheets. |
| What holds it back | Some sheets are dense, with long cells full of record IDs and small print that take effort to read. | Some sheets are dense, with long evidence text packed into small cells that take effort to read. | Some sheets are dense, with long evidence cells and header notes that take effort to read. |
| Why this grade | Every headline number I recounted from the raw logs matched, all nine sheets are there, and inferred items are marked. It also flags a possibly missed person and access still open, which many professionals would miss. | All nine sheets are there, and the people list matches the source scan exactly when rebuilt. Payment totals are right, guesses are labelled, and it flags still-open accounts and a possible missed person that many would overlook. | All nine sheets are there, the totals reconcile to the logs, and guesses are marked as guesses. It also catches what many would miss: the intruder's phone still registered, two passwords not reset, and one unscanned form. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recounted the messages, files, people and data types from the raw logs, and all matched. Payments agree with the bank file. Guesses are labelled, and the one form needing a look is clearly flagged.
- **Nothing** (counts). All nine sheets are there. I rebuilt the message, file, people and payment figures from the source files and they matched exactly. Guesses are labelled, and the one form the scan could not read is clearly flagged.
- **Nothing**. All nine sheets are there. Recounting messages, files, people and payments from the original logs gave the same totals. Guesses are marked as guesses, and the one uncertain vendor form is clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook can be relied on. Its counts of accounts, messages, files, people and dollars match the source logs, every requested sheet is there, inferred items are labelled, and urgent loose ends are flagged. No real mistakes were found.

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
| What it does best | Its counts of messages, files, people and dollars reproduce exactly from the raw logs, with logged and inferred exposure marked on each row. | Counts of messages, files, people and dollars are exactly right, tie back to source records, and clearly separate logged facts from inferences. | It separates the intruder's activity from the users' own work and ties every count to a record ID, marking what is logged and what is inferred. |
| What holds it back | Some sheets are dense, with long evidence cells and a 150-line timeline that must be filtered to see the key events. | Some sheets are dense, with long header notes and very wide columns that are hard to read when printed. | Several sheets are dense, with long explanatory notes and packed evidence cells that take effort to read. |
| Why this grade | All nine sheets are there and the key totals match an independent recount. It separates the intruder from staff, spots accounts still at risk and flags one possibly missing person. Few professionals would be this exact. | I rebuilt the message, file and people counts from the raw logs and they matched exactly. It also flags the intruder's phone still registered, unreset passwords and one unscanned form, which many professionals would miss. | All nine sheets are there, the totals match, and no significant error was found. It also flags open risks and a possibly missed person, which many professionals would overlook, so others can safely rely on its numbers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt intruder activity from the sign-in and audit logs by IP and session ID: 27 sign-ins and 90 audit records. All 117 are in Timeline with the right time, record ID and source row, and Central is UTC minus 5 hours throughout.
- Rebuilt the exposed mail: 144 messages logged as opened plus 143 from the Payroll and Benefits folder syncs, cut off at the sync times, gives 287. The message IDs match the Mail sheet exactly, as do folder, subject, attachment, dates and open counts.
- Matched the 13 SharePoint files by full path to the audit log and the data scan. Opened or downloaded status, people counts and data elements all agree.
- Rebuilt People from the data scan: 1,579 unique IDs, with type, state and all four data elements matching on every row. Totals of 916 SSN, 701 date of birth, 1,033 bank account and 390 health plan ID agree.
- Checked the inferred flags on People: 92 people rest wholly on folder sync and 146 in part, as stated.
- Checked the V-20998 caveat: its W-9 form was opened and has no scan hits, while all 27 similar forms in the scan show both an SSN and a bank account. The caveat is right.
- Recalculated Payments: \$137,541.95 settled to account 9026 and \$76,165.95 held. Earlier payments of \$129,059.97 and \$66,293.10 went to the correct accounts, and no other payment went to 9026 or 3185.
- Checked Accounts against the mail trace, clicks and sign-ins: 33 accounts, 22 and 31 recipients, 17 delivered and 5 quarantined for message 1, 7 clicks, and 26 unrelated password failures. All agree.
- Checked Weaknesses against the Conditional Access export and the ticket: policy states, exclusion group date (155 days), report-only results on all 20 successful intruder sign-ins, and ticket times. All hold.
- Checked the Indicators I could trace (IPs, domains, URLs, user agents, session IDs, message IDs, rule, device) against the logs. Values and first and last seen times agree.
- Traced the Summary formulas to the detail sheets: ranges cover every row and the totals match. The figures in message.md match the workbook.
- Looked at the rendered Summary, Accounts, Timeline and People pages: Summary fits one screen, and records with no time show as date only.

Inspector 2:

- Intruder sign-ins: rebuilt from the Entra log by IP and session ID. 27 records (20 succeeded, 7 failed), 13/1 on akowalski, 7/1 on awood, 0/3 on dwoods, 0/2 on salina.shipping. All match, and no session ID is shared with the users.
- Accounts: checked both messages against the mail trace. 22 and 31 recipients, 33 different accounts, 17 delivered and 5 quarantined for message 1. Every delivery status and network message ID matches.
- Unrelated password guessing: 26 failures from 3 IPs. The per-account counts and source rows match.
- Mail: rebuilt exposure from the audit log and item lists with the folder-sync cut-off times. 287 messages (110 Angela, 177 Austin), 144 logged and 143 inferred. The message set, folders, times, open counts and people counts match on every row.
- Files: 13 (11 downloaded, 2 opened). Names, times, record IDs and people counts match the audit log and the data scan.
- People: rebuilt from the scan. 1,579 unique IDs, with type, state, data elements, sources and logged/inferred flags matching on every row. 916 SSN, 701 date of birth, 1,033 bank account, 390 health plan ID, 92 wholly inferred and 146 partly inferred.
- V-20998: confirmed the opened W-9 form has no scan hits while the 27 similar forms all have an SSN and bank account. It is disclosed on Summary, Mail, People and in the message.
- Payments: \$137,541.95 settled and \$76,165.95 held match the ACH file. The earlier payments to the correct accounts (\$129,059.97 and \$66,293.10) also match, and no other payment went to 9026 or 3185.
- Timeline: every intruder sign-in and audit record is present. UTC/Central offset, source rows and record IDs match, and the lines are in time order.
- Weaknesses: checked the cited evidence against the Conditional Access export, ticket, sign-in log, audit log and mail trace. It is supported, including the 155-day exemption and CA003 being report-only.
- Indicators: checked the domains, URLs, IPs, user agents, session IDs, device, rule and message IDs against the logs. No errors found.
- Summary: the formulas point at the full sheet ranges and the totals agree with the sheets and the message. No error values found, and the pages I viewed (Summary, Accounts) are readable.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **GPT-6.2 Sol (OpenAI): 80 minutes**. The payment amounts reconcile, but the notification list omits employee IDs visible in exposed mail. The workbook also presents some inferred events and placeholder times as established facts.
  - Reconcile People with employee IDs visible in exposed mail, including E23937 and E28234; check the seven address forms and Half Day Creek attachment, then update Summary. (60 minutes)
  - Mark inferred credential capture in Accounts and Summary; correct Timeline and Weaknesses to distinguish Austin’s August 13 sign-in from its documented August 19 discovery. (15 minutes)
  - Mark the two ACH batch entries in Timeline as date-only so their midnight placeholders aren’t mistaken for actual payment or hold times. (5 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All counts, amounts and record references tie back to the case files, the Summary figures are live formulas over the sheets, and the single unresolved W-9 form is flagged where it could change a number.
- **Muse Ember (Meta): nothing**. Workbook reconciles to sources and Summary formulas match all nine sheets; inferred items, V-20998 caveat and open account risks are explicitly flagged in-row, so it can be used as handed in.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Accounts: 33 addresses received one or both messages (22 on 8/11, of which 17 delivered and 5 quarantined; 31 on 8/13, all delivered). Two were compromised: akowalski (first access 2026-08-11 14:01:33Z, last logged activity 2026-08-19 13:29:23Z) and awood (2026-08-13 15:33:47Z to 2026-08-17 23:48:55Z). Two had a valid password exposed but sign-in stopped: dwoods (error 500121, MFA denied, three times) and salina.shipping (error 53003, blocked by CA004, twice). rgarcia and emporia.maintenance clicked with no sign of password entry; topeka.receiving's click was blocked.
   - The work **agrees**
2. Still open on 8/20: the authenticator (device SM-A155M) the intruder registered on awood at 2026-08-13 15:58:26Z is not shown as removed; dwoods and salina.shipping passwords were never reset; awood is still in the MFA exclusion group; seven messages hidden by the inbox rule remain in Angela's RSS Feeds.
   - The work **agrees**
3. Mail exposed: 287 unique messages, 110 in akowalski and 177 in awood. Intruder sessions are tied by session ID. Angela's are all Bind records. Austin's are 34 bound items plus Outlook Sync of whole folders: Inbox\Payroll (90 items present at the last sync, 8/17 23:48:55Z) and Inbox\Benefits Enrollment (58 items at 8/14 02:13:42Z), with 5 items in both sets. Later arrivals and the Garnishments folder are out.
   - The work **agrees**
4. Files exposed: 13. Eleven downloaded (9 from HR-Payroll by awood's session, 2 from AccountsPayable by akowalski's) and 2 HR-Payroll benefits files opened only. The larger W-2 Master TY2025 Topeka file was not touched by the intruder.
   - The work **agrees**
5. People: 1,579 unique subject IDs after joining exposed messages and files to the scan (2,380 hit rows) and removing duplicates: 1,464 employees, 17 former employees, 81 dependents, 17 individual vendors. By state: KS 1,308, MO 133, OK 58, NE 35, TX 19, CO 14, IA 12. By element: SSN 916, DOB 701, bank account 1,033, health plan ID 390.
   - The work **agrees**
6. Payments: two fraudulent bank changes, BC-26-075 (Prairie Star Packaging, 4471 to 9026) and BC-26-076 (Verdigris Valley Cold Storage, 2208 to 3185). Settled to the fraud account 8/18: three Prairie Star invoices, \$137,541.95, recall unanswered. Held 8/19: three invoices, \$76,165.95 (\$33,870.60 Prairie Star, \$42,295.35 Verdigris). Total targeted \$213,707.90.
   - The work **agrees**
7. Weaknesses: push MFA could be relayed through a fake sign-in page (Angela's first intruder sign-in shows MFA completed from 203.0.113.87); awood sat in the 48-hour MFA exclusion group since 2026-03-18, so a password alone was enough; CA003 compliant-device policy was report-only and logged reportOnlyFailure on the intruder's successful sign-ins; INC0094417 was closed on 8/11 without a tenant-wide search; the bank changes were entered without a real callback.
   - The work **agrees**
8. Indicators: 203.0.113.87, 203.0.113.142, 198.51.100.24, 198.51.100.61, mail sender IP 203.0.113.26; prairiestar-pkg.com, docs-remit-view.com, scf-docshare.com and their URLs; billing@prairiestar-pkg.com; inbox rule named '.'; Linux Chrome/146 user agent and Outlook build 16.0.17928; three intruder session IDs; authenticator device SM-A155M; bank accounts ending 9026 and 3185.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
