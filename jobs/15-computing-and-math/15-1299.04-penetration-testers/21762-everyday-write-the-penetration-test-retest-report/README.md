# Write the penetration test retest report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21762

> **O\*NET task:** Prepare and submit reports describing the results of security fixes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the formal report showing which of 13 security weaknesses found in an April network test were really fixed, using the July retest logs and remediation tickets. |
|:---|:---|
| Employer (invented) | Tolliver Hayes Foodservice Corporation, Dallas, TX |
| To hand over | Retest report (Word document) |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **8 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 8 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Penetration Tester, Offensive Security  
> **From:** Carmen Scott, Manager, Offensive Security  
> **Date:** July 20, 2026  
> **Subject:** Retest report for PT-2026-011
>
> Timothy Ward finished retesting the findings from the April internal network test on Friday. He is on the Houston wireless job from today, so please write the retest report from his logs.
>
> Report number is PT-2026-011-R1. Send it to me as a Word document by the end of Thursday, July 23, and put that date on it as the issue date. It should be ready to go out as it is.
>
> It goes to Gloria Wells, VP Infrastructure and Operations, and Jonathan Ivanova in Internal Audit, with copies to the finding owners. Gloria will read the first page and wants to know what is fixed, what is not, and what her teams have to do next. Jonathan will use it to decide which parts of audit issue IA-2026-0117 he can close, so each finding needs a clear status with the evidence behind it. The owners will work from the individual entries.
>
> Follow OS-STD-06 for the status values, residual severity, due dates and contents. Most of the tickets are marked Resolved. Go by what the retest showed, and say which tickets have to be reopened.
>
> List Timothy as tester and Offensive Security as author.
>
> Attached:
>
> - PT-2026-011_Internal_Pentest_Final_Report.pdf, the original report from May 8
> - PT-2026-011_remediation_tickets_2026-07-17.xlsx, ticket export with the owners' notes
> - console_log_1_AD_windows.txt and console_log_2_network_apps.txt, Timothy's retest output
> - F-07_local_admin_sweep_2026-07-15.csv, host results for F-07
> - retest_notes_tward.txt, his notes for the week
> - OS-STD-06_Retest_Reporting_v2.3.docx, our reporting standard
>
> Carmen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F-07\_local\_admin\_sweep\_2026-07-15.csv](inputs/F-07_local_admin_sweep_2026-07-15.csv) · CSV table, 17 KB
- [OS-STD-06\_Retest\_Reporting\_v2.3.docx](inputs/OS-STD-06_Retest_Reporting_v2.3.docx) · Word document, 39 KB
- [PT-2026-011\_Internal\_Pentest\_Final\_Report.pdf](inputs/PT-2026-011_Internal_Pentest_Final_Report.pdf) · PDF, 237 KB
- [PT-2026-011\_remediation\_tickets\_2026-07-17.xlsx](inputs/PT-2026-011_remediation_tickets_2026-07-17.xlsx) · Excel workbook, 43 KB
- [console\_log\_1\_AD\_windows.txt](inputs/console_log_1_AD_windows.txt) · text, 20 KB
- [console\_log\_2\_network\_apps.txt](inputs/console_log_2_network_apps.txt) · text, 14 KB
- [retest\_notes\_tward.txt](inputs/retest_notes_tward.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PT-2026-011-R1\_Internal\_Pentest\_Retest\_Report.docx](output/PT-2026-011-R1_Internal_Pentest_Retest_Report.docx) · Word document, 55 KB

PT-2026-011-R1\_Internal\_Pentest\_Retest\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PT-2026-011-R1_Internal_Pentest_Retest_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PT-2026-011-R1_Internal_Pentest_Retest_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carmen,
>
> The retest report for PT-2026-011 is ready to send. It is a 13-page Word document dated July 23, and Gloria's summary is on the first page.
>
> | Status | Findings |
> |---|---|
> | Remediated (6) | F-01, F-02, F-06, F-09, F-12, F-13 |
> | Partially Remediated (5) | F-04, F-05, F-07, F-08, F-10 |
> | Not Remediated (1) | F-11 |
> | Compensating Control (1) | F-03, under EXC-2026-038, which expires December 31 |
>
> Nothing still open is rated above Medium.
>
> **Tickets to reopen:**
> - **VUL0031845 (F-04):** logins can still be captured from shipping PCs in Garland.
> - **VUL0031846 (F-05):** two servers still do not require signing. One was left out on purpose, with no exception on file.
> - **VUL0031848 (F-07):** four PCs still accept the April administrator password, and six did not answer.
> - **VUL0031849 (F-08):** the script is gone, but the svc_invsync password was never changed. It still gives administrator rights on both inventory servers.
> - **VUL0031851 (F-10):** two switches still answer to the default SNMP string.
>
> The first four are past due.
>
> **New ticket needed:** N-01 is the factory login on the new host THFS-HV19. I rated it Medium, due October 21. Stephanie said she would have the password changed, but nobody has checked.
>
> **Before you send it:**
> - **F-11:** the fix is approved for August 15, nine days after its August 6 due date. The report asks Raymond to move it up.
> - **F-01:** Timothy did not check that the two April test certificates were revoked. The report says so and points Jonathan to Directory Services for the record.
> - **F-12:** it is Remediated for the HQ management network it named. One switch each in Garland and Mesquite still answers SNMP from the HQ office. I covered that under F-10 instead of raising a second new observation.
> - **Approval line:** the April report had an "Approved by" line. I left it off because OS-STD-06 does not ask for it and you have not signed off yet.
>
> **For you only:** console log 1 still holds both captured Garland login hashes in full. Cut them before anyone shares the log with Internal Audit. They are shortened in the report.
>
> The report is `output/PT-2026-011-R1_Internal_Pentest_Retest_Report.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every status, rating, due date and ticket decision matches the test logs and the company's reporting standard. The first page tells management what is fixed, what is not and who acts next. It can go out as is.
- **Nothing** (counts). Every status, rating, due date and count matches the tester's logs and the company's reporting standard. Page one tells the executive what is fixed, what is not and who acts next. It can go out as it is.
- **Nothing**. Every status, rating, date and ticket decision matches the test logs and the company's reporting standard. The first page tells the executive what is fixed, what is not and who acts next. It can go out as it is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report correctly says which of the 13 security weaknesses are fixed, which are not, and which five tickets must be reopened, with evidence for each. The one-page summary gives clear next steps, and checking against the test records found no errors.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Every status follows the retest evidence rather than the ticket state, and the first page tells the VP what is fixed, open and next. | It sets every status by the retest evidence, not the ticket, and names the five tickets to reopen with a clear audit position for each. | Every status follows the retest evidence, not the ticket, and the report says plainly which five tickets reopen and what audit can close. |
| What holds it back | Page breaks leave large blank areas and split some entries, and actions are repeated in three places, making it longer than necessary. | The first page is dense, and some technical shorthand such as SMB signing and SNMP strings goes unexplained for an executive reader. | Some pages are left part empty, and the first page is dense, with next actions not strictly ordered by due date. |
| Why this grade | It catches the traps in the files, such as the unchanged password, unapproved server exclusion and late change date. It follows the company standard closely, states its limits honestly and could go out as it is. | Statuses, dates, ratings and counts match the logs and the standard. It catches the unchanged password, the server left out without an exception and the late change date, and can be issued as it stands. | All 13 statuses, ratings and due dates match the logs and the company standard. It catches the unchanged password, the skipped servers and the late change date, hides secrets properly, and could go out as it is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every status, rating, due date and ticket decision matches the test logs and the company standard. The two small slips change no result or action, and the manager was already warned about the log holding captured logins.
- **Nothing** (the middle answer). Every status, rating, due date and ticket decision matches the test logs and the company standard. The two confirmed slips change no result or action, and the manager was told separately about the log holding captured logins.
- **Nothing**. Every status, rating, due date and ticket decision matches the test logs and the reporting standard. The two small slips change no result or action, and the cover message already warns about the login hashes in the log.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Reword the cleanup paragraph to say console log 1 still holds both captured Garland login hashes in full, and must be restricted or trimmed before anyone shares it.
- **8 minutes** (counts). Reword the cleanup paragraph to say console log 1 still holds both captured Garland login hashes in full, and must be restricted and have them cut before sharing.
- **8 minutes**. Reword the report's cleanup paragraph to say console log 1 still holds both captured Garland login hashes in full, and must have them cut before anyone shares it.

### Confirmed mistakes

Mistakes that matter:

1. The cleanup paragraph says the two captured Garland login hashes were deleted and only logs are kept. One kept log still holds both in full. The report should say so; only the private cover message does. *(missing)*

Slips that would do no harm:

1. The table of test locations lists the shared administrator password check (F-07) only under the HQ office. The last retry, at 4:48 PM on July 15, was made from the Garland shipping office. The result is unaffected. *(fact or figure)*

The verdict: The report gives every finding the right status, severity, due date and ticket action, backed by evidence, with a clear first page. Its one notable fault is implying captured login data was deleted when a retained log still holds it.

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
| What it does best | Every status follows the retest evidence, not the ticket, with clear reopen decisions, audit positions and next actions for each owner. | Every finding gets the status the test evidence supports, not the ticket's, with ratings, due dates and reopen decisions that follow the company standard. | It judges every finding by the retest evidence, not the ticket state, and catches the unchanged svc\_invsync password and the five tickets to reopen. |
| What holds it back | The cleanup paragraph says captured login hashes were deleted, without telling readers that a kept log still holds both in full. | The cleanup paragraph says captured login hashes were deleted, without telling readers that a retained log still holds both in full. | The cleanup paragraph says captured login hashes were deleted, but a kept log still holds both in full; only the cover message admits it. |
| Why this grade | It gets all 13 statuses, severities and due dates right, catches the traps in tickets marked Resolved, and serves all three readers. The one misleading cleanup sentence is flagged to the manager and quickly fixed. | It catches the fixes that only looked finished, names the five tickets to reopen, and gives the executive a usable first page. The one notable slip concerns a retained log, and the cover message flags it. | All 13 statuses, ratings and due dates follow the standard and match the logs. The first page tells the executive what to do next. The one real misstatement concerns cleanup, and the manager was warned of it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 13 statuses independently from the logs, csv, notes and OS-STD-06 section 2: all match (6 Remediated, 5 Partially Remediated, 1 Not Remediated, 1 Compensating Control)
- Re-read residual severities from the section 3 matrix: F-03, F-04, F-05, F-07, F-08 and F-11 Medium, F-10 Low, N-01 Medium; all are supported
- Recalculated due dates and the past-due test: June 7, July 7, August 6 and November 4 are right; F-04, F-05, F-07 and F-08 are past due; N-01 is due October 21 (90 days from July 23)
- Recounted the F-07 csv: 118 hosts, 108 refused, 4 accepted, 6 no answer; the site split, host names and IP addresses in the report match
- Checked F-05 against E-03: 21 servers require signing, THFS-PRTARCH02 and THFS-FAX01 do not, and THFS-TS03 is confirmed gone
- Checked F-10, F-09 and F-12 against E-11 to E-14 and E-16: 2 of 31 switches answer to public, 22 iDRACs refuse the factory login and .123 accepts it, and the scans give 0, 0 and 62; all match
- Checked ticket numbers, change numbers, dates, owners, exception number, approver and expiry against the ticket workbook: no differences
- Checked the five tickets to reopen, and F-11 kept open: correct
- Compared quoted evidence with the console logs: accurate; passwords and hashes are cut as section 7 requires
- Checked contents against OS-STD-06 section 5: every required part is present and the management summary fits on page 1
- Viewed all 13 page images: nothing is cut off, overlapping or unreadable
- Checked the cover message against the report: figures and statuses agree

Inspector 2:

- Set my own status for all 13 findings from the console logs, CSV and OS-STD-06: 6 Remediated, 5 Partially Remediated, 1 Not Remediated, 1 Compensating Control. The report matches.
- Re-read every residual severity from the likelihood and impact tables, including F-10 at High/Low = Low and F-03 at Low/Severe = Medium. All are consistent.
- Recalculated due dates from May 8 (June 7, July 7, August 6, November 4), N-01 at 90 days from July 23 = October 21, and the past-due rule. All are right.
- Recounted the F-07 CSV: 118 hosts, 108 refused, 4 accepted, 6 no answer. The site split, host names and IPs all match.
- Recounted F-05 from E-03: 21 servers require signing, 2 do not (THFS-PRTARCH02, THFS-FAX01), 1 is retired. Matches.
- Checked ticket numbers, change numbers, dates, owners, work notes and exception EXC-2026-038 against the ticket workbook. All match.
- Compared the quoted console output and evidence numbers E-01 to E-21 with the logs. They match, and secrets and hashes are cut as section 7 requires.
- Checked the section 5 contents list: title block, one-page summary, scope, results table, entries, new observation and actions are all there.
- Checked the scope table of networks, dates and findings against the log times and Timothy's notes. One omission, for F-07.
- Looked at all 13 page images. Nothing is cut off, overlapping or unreadable, and the summary fits on page 1.
- Checked the statements in message.md against the report and inputs. They are accurate.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Status totals for 13 findings: 6 Remediated (F-01, F-02, F-06, F-09, F-12, F-13), 1 Compensating Control (F-03), 5 Partially Remediated (F-04, F-05, F-07, F-08, F-10), 1 Not Remediated (F-11), 0 Not Tested. From console logs E-01 to E-21 read against OS-STD-06 section 2.
   - The work **agrees**
2. Counts behind the partial findings: F-04 HQ clean, Garland still gives 2 captures (GAR-SHIP-PC04 and PC07, OU Shipping blocks policy inheritance; neither cracked); F-05 21 of 24 servers require signing, 2 do not (THFS-FAX01, THFS-PRTARCH02), 1 retired (THFS-TS03); F-07 108 of 118 reject the old hash, 4 still accept it (HQ-TRAIN-06, MES-KIOSK-03, -04, -05), 6 did not answer and are untested (HQ-CONF-02, HQ-CONF-05, HQ-HR-PC03, GAR-DISP-PC02, GAR-RCV-PC06, MES-SHIP-PC03); F-10 2 of 31 switches still answer public (GAR-IDF3-SW1, MES-IDF1-SW1), none accept private.
   - The work **agrees**
3. F-08 is only partly fixed although the script is gone and the share is closed: the svc\_invsync password from April (last set February 9, 2023) still works and is local administrator on THFS-INV01 and THFS-INV02 (E-08). The action is to change the password.
   - The work **agrees**
4. Residual severity from the section 3 tables: F-03 Medium (Low x Severe), F-04, F-05, F-07 and F-08 Medium (Medium x High), F-10 Low (High x Low, read only now), F-11 Medium (High x Moderate, unchanged). F-08 at High is defensible if the password is treated as already known to employees. Others have none.
   - The work **agrees**: Severities all match; F-04 impact is scored Moderate, not High, which still gives Medium, as the report says.
5. Due dates from May 8, 2026: Critical June 7, High July 7, Medium August 6, Low November 4. Past due at the end of the retest (July 17): F-04, F-05, F-07, F-08. F-10 and F-11 are open and not yet due; the F-11 change (CHG0049120, August 15) falls nine days after its August 6 due date.
   - The work **agrees**
6. Tickets to reopen, marked Resolved but still open: F-04 VUL0031845, F-05 VUL0031846, F-07 VUL0031848, F-08 VUL0031849, F-10 VUL0031851. F-11 VUL0031852 stays In Progress. F-03 relies on exception EXC-2026-038, approved June 30, 2026, expiring December 31, 2026.
   - The work **agrees**
7. New observation N-01: iDRAC 10.20.250.123 (THFS-HV19, racked June 22) accepts the factory login (E-13). It was not among the hosts in F-09, so F-09 stays Remediated and a new ticket is needed. Medium x High = Medium, due October 21, 2026 (90 days from July 23).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
