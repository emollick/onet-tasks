# Review weekly security alerts and report incidents

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14734

> **O\*NET task:** Monitor systems for intrusions or denial of service attacks, and report security breaches to appropriate personnel.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a week of web security alerts against server logs, record a finding for each, and write incident reports on the serious ones for management. |
|:---|:---|
| Employer (invented) | San Jacinto Contractor Safety Council, Houston, TX |
| To hand over | Completed alert log (Excel) and two incident reports (Word) |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **20 minutes**, so 96.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Billy Hughes, Web Administrator  
> **From:** Laura Oliver, Director of Information Technology  
> **Date:** Monday, May 18, 2026  
> **Re:** Week 20 alert review and incident reports, due 4:00 p.m. today
>
> Billy,
>
> The monitor logged 36 alerts last week, against 11 the week before. I need the weekly review finished today and anything serious written up properly, because some of it may have to leave this department.
>
> Two things back from you:
>
> 1. **The alert log.** Fill in columns J to O for every alert on the W20 tab of `Web_Alert_Log_2026.xlsx`. Keep the same file and leave the W19 and register tabs alone.
> 2. **Incident reports.** One SEC-07A form (.docx) for each incident that SEC-07 rates severity 1 or 2. Take the next numbers from the register and put the number in the file name. Address each one to the people SEC-07 lists for that severity. I will send them on, so they have to be complete and readable by someone who has never seen a log file.
>
> The logs for May 11 to 17 are in the folder: web01 access, portal audit, AIDE and the bastion. `Web_Reference.xlsx` has the log formats, known addresses, change calendar, monitor rules, portal data classes and contacts. Use last week's tab for the level of detail I expect in the findings.
>
> Where we stand: Hector's search rule went in on Wednesday and is on the change calendar. Beyond that, nobody has blocked an address, locked an account or reset a password as of this morning, and Member Services has had no calls from members about their accounts. If something needs doing today, put it in the report with an owner and a time.
>
> Email both to me when done.
>
> Laura

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SEC-07A\_Web\_Incident\_Report.docx](inputs/SEC-07A_Web_Incident_Report.docx) · Word document, 38 KB
- [SEC-07\_Web\_Monitoring\_and\_Incident\_Reporting.pdf](inputs/SEC-07_Web_Monitoring_and_Incident_Reporting.pdf) · PDF, 6 KB
- [Web\_Alert\_Log\_2026.xlsx](inputs/Web_Alert_Log_2026.xlsx) · Excel workbook, 13 KB
- [Web\_Reference.xlsx](inputs/Web_Reference.xlsx) · Excel workbook, 14 KB
- [aide\_20260511-20260517.txt](inputs/aide_20260511-20260517.txt) · text, 15 KB
- [bast01\_secure\_20260511-20260517.log](inputs/bast01_secure_20260511-20260517.log) · log, 77 KB
- [portal\_audit\_20260511-20260517.csv](inputs/portal_audit_20260511-20260517.csv) · CSV table, 685 KB
- [web01\_access\_20260511-20260517.log.gz](inputs/web01_access_20260511-20260517.log.gz) · GZ file, 963 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [INC-2026-004\_Web\_Incident\_Report.docx](output/INC-2026-004_Web_Incident_Report.docx) · Word document, 43 KB
- [INC-2026-005\_Web\_Incident\_Report.docx](output/INC-2026-005_Web_Incident_Report.docx) · Word document, 44 KB
- [Web\_Alert\_Log\_2026.xlsx](output/Web_Alert_Log_2026.xlsx) · Excel workbook, 16 KB

INC-2026-004\_Web\_Incident\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="INC-2026-004_Web_Incident_Report.docx, page 1" width="300"></a>

INC-2026-005\_Web\_Incident\_Report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="INC-2026-005_Web_Incident_Report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Laura,
>
> The alert log is finished and there are two incident reports. One is severity 1 and needs action before anything else today.
>
> **INC-2026-005, severity 1: portal accounts broken into, access still open**
> - Early Saturday, someone used a list of passwords to sign in to nine portal accounts (eight trainees, one coordinator).
> - On Sunday afternoon they came back and took Restricted data on **218 people**. That is 212 on the C-0417 roster, plus six trainees whose profile pages were opened.
> - Those passwords and sign-ins still work.
> - **Phone calls:** SEC-07 requires you and Hannah Salazar (713-555-0110) to be phoned at once. I have not made either call.
> - **Order of the fix:** the intruder changed the e-mail address on T-418855. Thuy must put the old one back before any password reset, or the reset link goes to the intruder.
> - **Hector and Thuy:** SEC-07 does not put them on the severity 1 distribution, but they own steps due today at 4:30 and 5:00 p.m. Please get section 7 to them now.
>
> **INC-2026-004, severity 2: request flood on May 13**
> - The portal was degraded for 35 minutes, from 11:05 to 11:40. No accounts or data were touched.
> - Hector's rule stopped the errors, but it can be worked around, so the report asks for a stronger fix.
> - Three trainees' class registrations failed and never went through. Luis Boyd has that check, due tomorrow at noon.
>
> **Alert log, 36 alerts**
>
> | Disposition | Alerts |
> |---|---|
> | Incident (INC) | 11 |
> | Attempts only (ATT) | 9 |
> | Expected activity (OK) | 15 |
> | False positive (FP) | 1 |
>
> The false positive, W20-03, still has to go to Thuy for tuning. The W19 and register tabs are unchanged.
>
> **Please check**
> - I numbered the incidents by the date they happened. The register is yours to update.
> - The deadlines are my proposals; change any that don't work.
> - The logs end Sunday night, so today's activity is unchecked. That check is a step in the 005 report, due at 5:00 p.m.
> - The logs have not been copied to the incident folders yet. That is also due at 5:00 p.m.
>
> Files are in /work/output:
> - Web_Alert_Log_2026.xlsx
> - INC-2026-004_Web_Incident_Report.docx
> - INC-2026-005_Web_Incident_Report.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | 15 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every alert is reviewed, both serious incidents are correctly reported, and the main counts match the logs. The urgent steps have owners and times. The two small slips in the flood report change no decision.
- **Nothing** (the middle answer). Both incidents are correctly identified, rated and addressed. The stolen-data counts, accounts and times I checked match the logs, and urgent steps have owners and deadlines. The two confirmed slips change neither the findings nor the recommended fixes.
- **Nothing**. All 36 alerts are reviewed. Both reports have the right severity, recipients and urgent steps, and the break-in facts I checked match the logs. The two small wording faults in the flood report change no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. In the flood report's action table, replace the "would not have helped" claim with advice to add a low per-address search limit, set just above normal use as counted in the logs.
- **15 minutes** (counts). In the flood report's action for Hector Banks, replace the "would not have helped" claim with advice to set a low search limit per address, based on normal use in the logs.
- **15 minutes**. Check normal and attack search rates in the web log, then rewrite the flood report's one action row to recommend a low per-address search limit alongside the overall cap.

**Confirmed mistakes**

Mistakes that matter:

1. The flood report tells the network administrator that a limit per address "would not have helped". That is true only at the existing alert level of 300. Normal users made at most 4 searches in five minutes, so a low limit would have blocked most of the flood. *(reasoning or advice)*

Slips that would do no harm:

1. The flood report's summary counts 17 failed attempts to reach sign-in. That covers only submitted sign-ins; another 12 requests for the sign-in page itself also failed, making 29. The overall total of 77 user errors is correct. *(fact or figure)*

The verdict: All 36 alerts are sorted correctly, and both incident reports match the logs on times, accounts, the 218 people affected and the urgent steps. The one real fault is advice in the flood report that wrongly dismisses a workable limit on searches per address.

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
| What it does best | It ties Friday's trial, Saturday's attack and Sunday's data theft into one incident, with exact counts and a correctly ordered containment plan. | It links Saturday's password attack to Sunday's data theft, counts the 218 people affected correctly, and orders today's lock-down steps sensibly. | It ties the weekend attack together, including nine addresses that raised no alert, counts 218 people affected, and orders today's lockdown steps correctly. |
| What holds it back | The flood report wrongly tells the network administrator that a per-address limit would not have helped, steering him away from a useful defence. | The flood report wrongly tells the network administrator that a limit per address would not have helped, steering him away from a useful defence. | The flood report wrongly tells the network administrator that a limit per address would not have helped, steering him away from a useful defense. |
| Why this grade | All 36 alerts are closed with checkable evidence, and both serious incidents are correctly rated, addressed and plainly explained. It caught quiet attack addresses and the changed e-mail trap. One poor piece of flood advice barely reduces its use. | All 36 alerts are explained with evidence, and both serious incidents are reported fully, plainly and to the right people. The one bad piece of advice concerns a later fix, not today's urgent steps. | All 36 alerts are explained with checkable evidence, and both reports are complete and readable by non-technical people. The serious breach is handled very well. One poor piece of technical advice sits in the less urgent report. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The break-in, the people affected and the urgent steps match the logs. The flood report wrongly dismisses one extra defence, but its recommended fixes still work and the network specialist can judge that himself.
- **Nothing** (the middle answer). The break-in and outage facts I checked match the logs, and the urgent steps are correct and well ordered. The overstated remark about per-address limits sits beside sound advice to a specialist, so it holds nothing up.
- **Nothing**. The break-in facts I checked match the logs, and the urgent steps are ordered correctly with owners and times. One remark about limiting searches per address is too sweeping, but the fix it recommends still works.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Confirm ordinary users' peak search rate in the log, then rewrite the network administrator's action in the flood report to recommend a low per-address search limit alongside the overall cap.
- **20 minutes** (counts). In section 7 of the flood report, replace the "would not have helped" claim with advice to set a low per-address search limit, checked against ordinary use in the log, alongside the overall cap.
- **20 minutes**. Confirm normal and flood search rates in the web log, then rewrite that action in the flood report to recommend a low per-address search limit alongside the overall cap.

### Confirmed mistakes

Mistakes that matter:

1. The flood report tells the network administrator that limiting searches per address "would not have helped". That is true only at the 300-request alert level. Ordinary users never passed 4 searches in five minutes, so a low limit would have cut the flood to a manageable level. *(reasoning or advice)*

The verdict: All 36 alerts are sorted correctly, and both incident reports match the logs on times, counts, accounts and the 218 people affected, with clear urgent steps. The one fault is that the flood report wrongly dismisses a per-address search limit.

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
| What it does best | It ties Friday's trial, Saturday's break-in and Sunday's data theft into one incident, counts 218 people exactly, and orders the urgent fixes safely. | It links the weekend's alerts into one breach, counts 218 affected people correctly, and orders the containment steps so the password reset cannot help the intruder. | It ties the weekend sign-in attack to Sunday's data theft, counts 218 people affected, and sets out containment steps in the right order. |
| What holds it back | The flood report wrongly tells the network administrator that a per-address search limit would not have helped, steering him away from a useful defence. | The flood report wrongly tells the network administrator that limiting searches per address would not have helped, steering him away from a useful defence. | The flood report wrongly dismisses a per-address search limit, which could steer the network administrator away from a simple, effective defence. |
| Why this grade | All 36 alerts are closed with checkable evidence, and both reports are complete, plain and ready to forward. One piece of technical advice is wrong, but other sound fixes are offered and the urgent breach is handled very well. | All 36 alerts are classified with checkable evidence, and both reports are complete, plain and ready to forward. It found quiet attack addresses and a trial run many would miss. One poor technical remark affects only a later fix. | All 36 alerts are explained with checkable evidence, and both reports are complete and readable by non-technical people. The serious breach is fully traced with urgent, owned actions. One piece of poor technical advice sits in the lesser report. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all 63,180 web01 log lines and 7,510 portal audit rows, then rebuilt both incidents independently. My results matched the submission.
- INC-2026-004 flood: 63 addresses, 25,563 requests, 11:06:12 to 11:57:20, split 7,421 (200), 10,845 (503) and 7,297 (429). All match.
- INC-2026-004 degraded period: 5xx share is 32-63% in each of the seven 5-minute intervals from 11:05 to 11:40. Total is 10,928 of 18,595 over 35 minutes, so severity 2 is right.
- INC-2026-004 user impact: 77 errors to 20 addresses, 17 failed sign-in submissions and 4 failed registrations. K-1130 retried successfully; the three trainees show no later registration. Median response went from 0.08 s to about 12 s. All match.
- INC-2026-005 sign-in attack: 10-try trial on May 15 at 22:51:37, then 2,721 tries from 14 addresses: 2,710 failed, 9 signed in, 2 stopped at MFA. 2,577 names were tried, 180 of them real accounts. All match.
- INC-2026-005 use of accounts on May 17: 7 accounts signed in from 203.0.113.201, 6 profiles and 4 wallet cards opened, e-mail changed on T-418855, and the C-0417 roster exported with 212 rows. The total of 218 people is right, with no overlap.
- Looked for missed activity: no attacker session reused from another address, no account opening another trainee's or company's pages, and no password reset on the 11 accounts. Nothing was missed.
- INC-2026-005 Appendix A times and Appendix B per-address counts, countries and alert IDs agree with the portal audit log.
- All 36 alert dispositions, severities and incident numbers checked against SEC-07, the change calendar and known addresses. Tally is 11 INC, 9 ATT, 15 OK and 1 FP, and the evidence statements hold.
- AIDE entries checked against CHG-2026-059, 060, 062E and STD-04. Bastion logins checked as staff or svc-ansible only, with SSH failure counts of 94, 171 and 58. All match.
- Monitor columns A-I, the W19 tab and the register tab are unchanged from the input, and the drop-down validations are kept.
- Distribution lists, action owners, privacy limits, the 35-day log expiry dates (June 17 and 19) and the 14-day session expiry agree with SEC-07 and the reference file.
- SHA-256 values in both reports match the input files.
- Viewed every page image of both reports: all form sections are filled, tables are readable, and nothing is cut off or overlapping.

Inspector 2:

- Re-ran the May 13 flood from the web01 log: 25,563 requests, 63 addresses, 11:06:12-11:57:20, and 10,928 of 18,595 requests returning 5xx over seven intervals (35 min). All match.
- Compared the 63-address appendix and the five-minute table in INC-2026-004 with the log: every figure matches.
- Checked user impact in 004: 77 errors to 20 addresses, 17 sign-in posts, 4 failed registrations, and the three trainees with no later registration. All correct.
- Re-ran the credential-stuffing figures: 10 trial tries, then 2,721 (2,710 failed, 9 signed in, 2 stopped at MFA), 14 + 1 addresses, 2,577 names, 180 real accounts. All match.
- Traced every page opened in the intruder's 16 sessions: 6 profiles, 4 wallet cards, 1 e-mail change, 1 roster export of 212 rows. The total of 218 people and Appendix A are correct.
- Looked for missed activity (other foreign sign-ins, accounts sharing an address, users opening others' records, other exports): nothing missed.
- Checked all 36 dispositions and findings against the access, audit, AIDE and bastion logs and the change calendar: correct; totals are 11 INC, 9 ATT, 15 OK, 1 FP.
- Compared the workbook with the original: the W19 and register tabs are unchanged, and only columns J-O were filled on W20.
- Checked severity, distribution lists, incident numbers, action owners, phone numbers, log-expiry dates and SHA-256 values against SEC-07 and the inputs: correct.
- Simulated a per-address search limit on the May 13 flood to test the advice in 004 section 7: the advice is wrong.
- Looked at page images of both reports and the W20 tab: readable, with no cut-off text on the pages viewed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dispositions of the 36 W20 alerts: INC = 12, 13, 14 (flood) and 24, 25, 26, 27, 28, 29, 34, 35 (account break-in); ATT, severity 3 = 01, 04, 06, 19, 21, 22, 23, 31, 36; FP = 03 (staff class notes, rule 942360); OK = 02 (Deer Park kiosks), 05 and 18 (K-1227 in Monterrey, see W19-04), 07 (forgotten password, reset by owner), 08-11 (Tidemark scan, CHG-2026-061), 15 (gate system, within agreed rate), 16 (CHG-2026-059 and CHG-2026-062E), 17 (CHG-2026-059), 20 (crawler), 30 (STD-04 certificate), 32 and 33 (CHG-2026-060).
   - The work **agrees**
2. Exactly two incidents need an SEC-07A report, taking the next register numbers INC-2026-004 and INC-2026-005. The May 13 request flood is severity 2; the password-guessing campaign and account break-in is severity 1 because Restricted data was obtained.
   - The work **agrees**
3. Flood: 25,563 requests to /courses/search with random 5-letter terms from 63 addresses, 11:06:12 to 11:57:20 CDT on May 13. Portal degraded for 35 minutes, 11:05 to 11:40 (seven 5-minute intervals over 10% 5xx); 10,928 5xx responses in that time. www was not affected. H. Banks's rule (CHG-2026-062E, file time 11:39:22) ended the 503s at 11:39:41; the last 7,297 flood requests got 429. Goes to Oliver, Banks and Boyd.
   - The work **agrees**
4. Break-in, guessing phase: trial of 10 attempts from 198.51.100.23 starting Fri May 15 22:51:37, then 2,721 attempts from 14 addresses Sat May 16 01:12:19 to 04:46:46 CDT (2,731 in all). Only 5 of the 14 addresses raised AUTH-01; the other 9 (62 to 69 attempts each) show only in the logs, sharing one Chrome/109 user agent. Saturday results: 2,710 failed, 9 signed in, 2 stopped at MFA; 2,567 different user names tried, 180 of them real accounts.
   - The work **agrees**
5. Accounts accessed (9): T-402963, T-405835, T-407331, T-418855, T-420490, T-423151, T-425991, T-436646 and coordinator K-1080 (C-0417, Redfish Mechanical Contractors). Password known but stopped at MFA (2): S-031 and K-1088.
   - The work **agrees**
6. Use of the stolen passwords: 203.0.113.201 signed in to 7 of the 9 accounts on Sun May 17, 14:06 to 14:35 CDT. It opened the profile on 6 trainee accounts (407331, 436646, 418855, 423151, 425991, 420490), downloaded wallet cards on 4 (407331, 436646, 418855, 425991), changed the e-mail on T-418855 at 14:17:30, and exported the C-0417 roster (212 rows) from K-1080 at 14:25:28. T-402963 and T-405835 show only the account summary on Saturday.
   - The work **agrees**
7. People whose Restricted data was obtained: 218 (212 on the roster export plus 6 trainee profiles, none of the 6 in C-0417). Elements: name, date of birth, ID type and number (driver license or TWIC) for all; also home address, phone and photo for the 6.
   - The work **agrees**
8. Severity 1 report goes to Oliver, Salazar, Nichols and Patterson the same day, with Oliver and Salazar phoned at once. Urgent actions: T. Austin to lock or reset all 11 accounts and end sessions (none signed out, sessions last 14 days) and restore the T-418855 e-mail; H. Banks to block the 15 addresses; D. Patterson to reach the T-418855 owner by phone, not by the changed e-mail; notification is left to H. Salazar.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
