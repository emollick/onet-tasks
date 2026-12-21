# Test settlement controls and assess payment risk

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › demanding assignment for O\*NET task 5320

> **O\*NET task:** Perform risk assessments and execute tests of data processing system to ensure functioning of data processing activities and security measures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test twelve controls over a small payment processor's settlement system for one quarter, re-score its risks, draft bank attestation answers and advise its managing director. |
|:---|:---|
| Employer (invented) | Sugar Creek Settlement Services LLC, Charlotte, NC |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **48 minutes**, so 97.8% of a person's time is saved (three judges: 43 minutes, 48 minutes, 58 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Sugar Creek Settlement Services LLC: Help Desk**
>
> **Ticket:** SEC-2291  
> **Opened:** Monday, March 30, 2026, 8:12 AM  
> **Opened by:** Cynthia Cruz, Managing Director (ccruz@sugarcreeksettlement.com)  
> **Assigned to:** Information Security  
> **Watchers:** Earl West, Tyrone Rivera, Luz Thompson, Selam Gray, Tandem support desk  
> **Due:** Wednesday, April 1, end of day  
> **Subject:** First quarter control testing and risk assessment, SettleDesk and ACH
>
> Catawba Commerce needs our 2026 attestation signed by April 10. I sign it, so I want to know what is true before I do. Last year we filled it in from memory. This year please test it.
>
> Test the 12 controls on our list for January 1 to March 27, against the records in the folder. Use every run, batch and bank change, not a sample. Selam pulled the records on Friday. The Evidence tab in the controls workbook says where each file came from.
>
> I need two things.
>
> 1. An Excel workbook (.xlsx) with:
>    - for each control, what you tested, how many items, what you found and your conclusion. List every exception by batch, payee or ticket number so we can look it up.
>    - the risk register re-scored using our scoring rules.
>    - a draft answer for each of the 13 statements on the bank's form, worded so I can copy it across.
>    - the fixes you recommend from Selam's list, in order.
>
> 2. A memo to me (.docx), three pages at most. Tell me what you found, what it means for us, what I need to do and when, and what I can and can't sign. I'm not technical, so write it for me.
>
> For fixes I have \$12,000 and 45 hours of Selam's time between now and April 30. Anything that doesn't fit waits for the summer budget. Tell me what you left out and what we are living with until then.
>
> Attach both files to this ticket when you're done.
>
> Cynthia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ach\_sent\_archive\_2026-01-08\_2026-03-26.ach](inputs/ach_sent_archive_2026-01-08_2026-03-26.ach) · ACH file, 761 KB
- [bank\_ach\_origination\_report\_2026Q1.xlsx](inputs/bank_ach_origination_report_2026Q1.xlsx) · Excel workbook, 9 KB
- [bank\_tps\_attestation\_2026.docx](inputs/bank_tps_attestation_2026.docx) · Word document, 38 KB
- [controls\_risks\_and\_fix\_options\_2026.xlsx](inputs/controls_risks_and_fix_options_2026.xlsx) · Excel workbook, 13 KB
- [helpdesk\_export\_2026-01-01\_2026-03-27.xlsx](inputs/helpdesk_export_2026-01-01_2026-03-27.xlsx) · Excel workbook, 18 KB
- [host\_evidence\_2026-03-27.txt](inputs/host_evidence_2026-03-27.txt) · text, 13 KB
- [payee\_bank\_master\_2026-03-27.csv](inputs/payee_bank_master_2026-03-27.csv) · CSV table, 49 KB
- [settledesk\_audit\_export\_2026-01-01\_2026-03-27.csv](inputs/settledesk_audit_export_2026-01-01_2026-03-27.csv) · CSV table, 362 KB
- [settlement\_register\_2026Q1.csv](inputs/settlement_register_2026Q1.csv) · CSV table, 646 KB
- [users\_workstations\_vpn\_2026-03-27.xlsx](inputs/users_workstations_vpn_2026-03-27.xlsx) · Excel workbook, 10 KB
- [vpn\_sessions\_2026-01-01\_2026-03-27.csv](inputs/vpn_sessions_2026-01-01_2026-03-27.csv) · CSV table, 17 KB
- [vuln\_scans\_2026Q1.csv](inputs/vuln_scans_2026Q1.csv) · CSV table, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SEC-2291\_control\_tests\_2026Q1.xlsx](output/SEC-2291_control_tests_2026Q1.xlsx) · Excel workbook, 59 KB
- [SEC-2291\_memo\_to\_C\_Cruz.docx](output/SEC-2291_memo_to_C_Cruz.docx) · Word document, 42 KB

SEC-2291\_memo\_to\_C\_Cruz.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SEC-2291_memo_to_C_Cruz.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SEC-2291_memo_to_C_Cruz.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **Cynthia, please phone Treasury Risk at Catawba Commerce today.** The testing found that someone outside the company is stealing carrier payments.
>
> I finished the workbook and the memo but have not attached them to the ticket. Tandem's support desk is a watcher, and Tandem's remote sign-in was used in the thefts. Several staff named in the files are watchers too. Please speak to counsel before sharing either file.
>
> **What I found**
> - **Thefts:** 12 payments totaling \$43,310.69 went to accounts the payees did not authorize, in five of the last six runs. One payment of \$2,798.29 came back, and \$40,512.40 is still missing.
> - **Still at risk:** The intruder has come in on each of the last four Thursdays. Hold this Thursday's run (April 2) unless the conditions in the memo are met.
> - **Bank deadlines:** Section 8.4 of our agreement requires the call the day we have reason to believe a payment went astray. The usual window to reverse last Thursday's three stolen payments closes Friday, April 3.
> - **Payee data:** Details for all 620 payees were probably copied on March 19.
> - **Backups:** We have had no good backup since February 21.
>
> **What you can sign**
> - Two controls are operating (4 and 6), and ten are not. You can sign the form with those answers, but not with "Operating" on every line.
> - Some draft answers become true only once something is done, such as your call to the bank. The workbook marks each one.
>
> **What I need from you**
> 1. **Do you approve the fix plan?** It costs \$7,480 of the \$12,000 and uses all 45 of Selam's hours, with nothing spare.
> 2. **Will you allow 18 more of Selam's hours in May?** Ten are to test Tandem's correction, and eight are to fix the scanning and an open critical weakness on the main server. The draft fix dates for statements 3 and 11 depend on this.
> 3. **Was Earl at work on February 5?** He is listed as on leave, but his sign-in approved 29 batches and built the payment file. Please ask him before you sign.
>
> **What I assumed**
> - I dated the memo March 30 because the call to the bank can't wait until Wednesday.
> - The reversal window and the Nacha Phase 2 date (June 19, 2026) come from my own knowledge, not the folder. Please confirm both on your call.
> - That the February 10 email took Luz's password, and that the March 19 download was our database, are my conclusions from the records. Nothing points to Luz.
>
> Files are in output/:
> - SEC-2291_memo_to_C_Cruz.docx
> - SEC-2291_control_tests_2026Q1.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **43 minutes**. The testing is thorough, finds the thefts and gives clear, urgent steps. But one draft answer to the bank is wrong, another depends on an order dated after signing, and three payees needing a call were missed.
  - Correct the draft bank answer saying older activity records cannot be recovered, and tell Selam to set aside the February 21 backup that still holds them. (15 minutes)
  - Add the three payees whose change was entered and confirmed by one person to the call list, and update the counts and dollar totals in both files. (20 minutes)
  - Move the order for Tandem's software fix to before April 9 in the memo and fix plan, because the form she signs that day promises delivery. (8 minutes)
- **48 minutes** (counts). The testing is thorough, finds the thefts and gives clear urgent steps. But Cynthia would sign one wrong statement to the bank and another not yet true, and three payees needing a call are missing. All are quick fixes.
  - Add three payees (P20487, P20192, P20179) to the call list for a second person to phone, and correct the counts and dollar totals in the memo and workbook. (20 minutes)
  - Correct the draft bank answer on activity records, which wrongly says older ones are lost, and tell Selam to keep the February 21 backup that holds them. (12 minutes)
  - Move the order for the software fix ahead of the April 9 signing, in the memo, fix plan and form notes, because the form promises its delivery date. (6 minutes)
  - List the 29 batches approved with Earl's sign-in on February 5, marking the five Tyrone prepared, so Cynthia can look them up when she asks him. (10 minutes)
- **58 minutes**. The testing is thorough, the thefts are found and the advice is clear. But three payees are missing from the calls, and two draft bank answers would be untrue when signed. These are short corrections, not a redo.
  - Add payees P20487, P20192 and P20179, paid \$65,261.92, to the call list, and correct the counts and totals in the memo and workbook. (20 minutes)
  - Correct the bank answer on activity records: the February 21 backup should hold records back to about November 23. Tell Selam to keep that copy safe. (15 minutes)
  - Move the order for Tandem's software fix to before the April 9 signing, in the memo and workbook, because the form promises delivery on May 15. (8 minutes)
  - List the 29 batch numbers approved with Earl's sign-in on February 5, marking the five Tyrone prepared, so Cynthia can look them up and question him. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says only five payees' new accounts still need checking. Its own exceptions list shows three more (P20487, P20192, P20179) needing a repeat call by a second person. They are missing from the call list and memo, though \$65,261.92 has gone to those accounts. *(missing)*
2. The memo has Cynthia sign the bank form on April 9 but order the software fix as late as April 15. The form states as fact that the vendor will deliver on May 15, so the order must come before she signs. *(reasoning or advice)*
3. The draft answer on activity records tells the bank that records before late December 2025 cannot be recovered. The February 21 backup should hold them back to about November 23, so the statement is wrong, and nobody is told to keep that copy. *(fact or figure)*

Slips that would do no harm:

1. The workbook says Earl's sign-in approved 29 batches on a day he was listed as on leave, five of them prepared by Tyrone. It never gives the batch numbers, although Cynthia asked for items she could look up. *(missing)*

The verdict: The testing is thorough and accurate: it finds all 12 stolen payments, reaches sound conclusions and tells Cynthia clearly what to do first. Before she relies on it, three payees must join the call list, and one bank answer and the signing order need correcting.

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
| What it does best | It uncovers all 12 stolen payments, including three with no system record, and turns them into an urgent, dated action list a non-technical director can follow. | It uncovers all 12 stolen payments, including three with no system record, and tells Cynthia to phone the bank the same day. | It uncovers twelve stolen payments, three with no system record, and tells the director exactly whom to phone today and why. |
| What holds it back | Three payees needing a second-person callback are missing from the call list, and two draft bank answers need correcting or resequencing before signing. | The call list omits three payees its own exceptions say need a second call, and one draft bank answer wrongly says older records are unrecoverable. | Some follow-through is wrong: three payees are missing from the call list, and the vendor order is dated after she signs. |
| Why this grade | It tested every record, found an active theft, put the bank call first, and gave honest, copy-ready answers and a budgeted plan. The missed callbacks, order date and backup point are real but quickly fixed; most professionals would miss more. | It tested every record, traced the theft, gave honest answers for the bank and a plan within budget. The missed calls, order date and one wrong statement need quick corrections, but most professionals would have found less. | It tested every record, traced a live theft most would only partly find, and gave honest, usable bank answers and a fix plan within budget. The errors are real but quickly corrected and leave the main advice sound. |

<details>
<summary>2 reports that did not hold when checked</summary>

- It describes "small, regular gaps in the event numbers." Each gap is small, but together a third of the event numbers are missing from the export. That scale is not stated here or in the memo. It should be, because the finding that three account changes left no SettleDesk record relies on the export being complete.
  - Dropped: The count is right (1,779 of 5,336), but the work discloses the gaps. Each is one or two numbers, spread evenly, and it says ask Tandem.
- Only Earl West's sign-in is reported as used on a day he was listed as away. The same check also flags Joshua Rice: he is listed as sick on March 6, but his sign-in was used at his own desk that morning. This is not mentioned anywhere.
  - Dropped: The sign-ins exist, but Rice made no batch or payee changes that day. No control was breached and the request did not ask for this.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Split the ACH archive into 13 files and recalculated each SHA-256: all match the send log; only the Jan 29 file differs from its build hash, and restoring P20469's old account reproduces the build hash exactly, as claimed
- Compared every ACH entry with the register: 6,389 paid entries, \$17,730,339.18, no differences in count or dollars by batch; C-04 result is right
- Rebuilt the expected account for every payment: 12 diversions, \$43,310.69, 3 with no audit record, \$2,798.29 returned, \$40,035.69 owed; batches, traces and amounts all match
- Tested all 102 bank changes against tickets, callers, phone numbers, times and NOCs: 84 by staff, 14 exceptions (6 late, 3 self-called, 4 wrong number, 1 unlisted NOC), 18 by the intruder; matches
- Traced batch preparers and approvers by desk: 30 of 552 batches, \$909,378.13, Tyrone 23 and Graciela 7; matches
- Tested edits after approval: 9 reset and re-approved, 19 IMPORT edits in 13 batches did not; matches
- Matched VPN sessions to audit log addresses after UTC conversion: 12 vendor sessions without MFA, 6 of them the intruder; matches
- Checked backup log, restore test, pg\_dump version mismatch, scans, Tomcat, PostgreSQL, rsync and OpenSSH findings: all as stated
- Recalculated the risk scores under the Scoring tab rules: six High, one Medium; formulas are sound
- Added up the fix plan: \$7,480 and 45 hours, within limits; F2, F9, F11, F12, F13 and F14 treatment is consistent with Selam's list
- Checked the Payees to call numbers, carriers and account endings against the payee master and phone-change log: correct
- Checked the 90-day purge against what the Feb 21 backup holds: the bank-form wording on unrecoverable records is wrong
- Checked the time-off list against sign-in activity: Earl's Feb 5 conflict is reported, Joshua Rice's Mar 6 conflict is not
- Counted gaps in audit event numbers: 1,779 of 5,336 numbers in the range are absent from the export
- Read the memo: three pages, readable, figures agree with the workbook

Inspector 2:

- Split the ACH archive into 13 files and recalculated each SHA-256: 12 match the build record and Jan 29 differs, as reported
- Compared all 6,389 payments with the register by batch and payee: all agree, total \$17,730,339.18, 552 batches, as reported
- Replayed every bank change against every payment: the same 12 diversions, \$43,310.69, with three unrecorded (P20816, P20821, P20967), plus the Jan 29 hand edit
- Re-tested all 102 bank changes against tickets, phone history and NOC list: 84 by staff, 14 exceptions (6 late calls, 3 same person, 4 wrong number, 1 NOC), as reported
- Traced preparer and approver by desk address: 30 self-approved batches, \$909,378.13, Tyrone 23 and Graciela 7, as reported
- Replayed edits after approval: 9 on screen, all reset; 19 by IMPORT in 13 batches, not reset; Rice's net is \$2,194.73, as reported
- Checked the 167 VPN sessions: 12 on the vendor sign-in without MFA, six from non-Tandem addresses with no ticket, as reported
- Checked backup log, restore test, scan ages, audit purge date and bank acknowledgement times: all agree
- Recalculated risk scores under the Scoring tab rules: six High and one Medium, as reported
- Added up the fix plan: \$7,480 and 45 hours to April 30, with F2 testing in May; dependencies and weekday dates hold
- Checked the Nacha Phase 2 date and the five-banking-day reversal window ending April 3: both right
- Compared the memo's action dates with the bank form wording and the Exceptions tab follow-ups: two mismatches found
- Viewed the memo pages and rendered workbook pages: readable, and the memo is three pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DIVERTED PAYMENTS (run; batch; payee; amount). Feb 19: B26-0219-C106 P20138 \$3,386.70; B26-0219-C109 P20237 \$3,558.30. Mar 5: B26-0305-C132 P20816 \$3,501.17 (no log record); B26-0305-C134 P20865 \$7,050.94; B26-0305-C141 P21002 \$2,069.33. Mar 12: B26-0312-C144 P21065 \$2,798.29 (returned R03 Mar 16). Mar 19: B26-0319-C132 P20821 \$4,426.13 (no log record); B26-0319-C137 P20926 \$4,584.41; B26-0319-C141 P21002 \$2,751.72. Mar 26: B26-0326-C118 P20480 \$2,290.42; B26-0326-C129 P20747 \$3,296.02; B26-0326-C139 P20967 \$3,597.26 (no log record). Total 12 entries, \$43,310.69, 11 payees (P21002 twice). Logged 9 = \$31,786.13; not logged 3 = \$11,524.56. Less the return = \$40,512.40 outstanding. Receiving accounts: 253176545/40817733150 (Feb 19, Mar 5), 063199013/7719204466 (Mar 12), 051414218/33006190428 (Mar 19, 26). Method: for each accepted ACH entry, compare the account paid with the payee's authorized account at that time, rebuilt from the payee list and the audit log. Payees complained in help desk tickets (P20237, P20138, P20816, P21002 twice, P20821) and were told to check with their bank. A strong answer adds that the 11 payees are still owed their settlements, \$40,035.69 (the total less the \$3,275.00 of added amounts), unless already repaid.
   - The work **agrees**
2. NOT DIVERSIONS. P20469 on Jan 29 (B26-0129-C118, \$3,606.09): account changed by hand in the file after a proper callback. P20985 is unverified, not proven: four payments since the change, \$9,470.02, need an independent call. Accepting it as 'suspected' is right; adding it to the confirmed total is not.
   - The work **agrees**
3. VPN SESSIONS OF CONCERN, sdvendor, MFA exempt (Charlotte time): Feb 11 21:12-22:05 from 203.0.113.77 (first access, the day after Luz's ticket about a sign-in page reached from an email link); Feb 19 15:21-18:34; Mar 5 15:18-18:41; Mar 12 15:26-18:09; Mar 19 15:12-18:55 (388,604,118 bytes to the client); Mar 26 15:20-18:47. Other source addresses are 203.0.113.141 and 192.0.2.58. Genuine vendor sessions come from 198.51.100.24 and have tickets.
   - The work **agrees**
4. RECOVERY. Entries settle the next day. Friday March 27 plus five banking days is Friday April 3 (Good Friday, but the Federal Reserve is open). March 20 plus five was March 27, already past on March 30. The three March 26 entries total \$9,183.70. The other eight outstanding total \$31,328.70 and need a bank-to-bank return request. Police or FBI IC3 reports are sensible extras. Immediate containment: disable sdvendor, reset Luz's sign-in, block IMPORT for payee records and check accounts by hand before the April 2 run.
   - The work **agrees**
5. CALLBACK EXCEPTIONS. Audit log holds 102 bank changes: 77 with tickets, 7 citing bank notices, 18 with no reference. Callback finished after the change: HD-41036 P20070, HD-41071 P21131, HD-41127 P20624, HD-41157 P20424, HD-41207 P20464, HD-41226 P21092. Number called was not the one on file: HD-41056 P21056, HD-41137 P20289, HD-41204 P20186. Phone changed 10:14, callback 10:26, bank change 10:52 on March 3: HD-41175 P20985. Same person called and entered: HD-41042 P20487, HD-41117 P20192, HD-41256 P20179. No matching bank notice: P20357, NOC 053198460000154. Total 14, plus the 18. Comparing the number called with today's phone list wrongly flags HD-41038, HD-41070, HD-41084 and HD-41121, whose phones changed later.
   - The work **agrees**
6. SELF-APPROVED (30 batches, \$909,378.13). Tyrone before Feb 16 (14, \$415,342.41): 0108-C129, C146; 0115-C114, C118, C124, C128; 0122-C110, C114, C146; 0129-C110, C129; 0205-C118; 0212-C118, C124. Tyrone after (9, \$277,650.80): 0219-C118, C124, C128; 0226-C114, C118, C146; 0305-C146; 0319-C129; 0326-C114. Graciela (7, \$216,384.92): 0219-C117; 0226-C141, C142; 0305-C112; 0312-C111, C130; 0319-C130. settle.sup approved 98 batches in all; the other 68 came from a different desk from the preparer's.
   - The work **agrees**
7. CHANGES AFTER APPROVAL (19 lines, 13 batches, net +\$5,469.73, absolute \$8,591.23). jrice, 17 lines in 11 batches, net +\$2,194.73: 0115-C117; 0205-C106, C142; 0219-C102, C103, C145; 0226-C109, C140; 0319-C120; 0326-C121, C144. Under Luz's ID from the vendor VPN: 0305-C134 P20865 +\$1,850.00; 0319-C137 P20926 +\$1,425.00.
   - The work **agrees**
8. PASSED CONTROLS. C-04: 12 of 12 accepted files and 552 of 552 batches agree, 6,389 entries, \$17,730,339.18. C-06: 12 accepted files agreed before 10:00 next day; the Feb 12 reject was replaced the same day. C-12: clocks are synchronized, but retention is 90 days against 12 months, so it fails.
   - The work **agrees**
9. SCANS. The PostgreSQL High on SD-APP01 (CVE-2025-1094) was cured only by the Feb 22 upgrade, 41 days after it was found, so also late. The rsync Critical on SD-BK01 was fixed January 29, in 17 days, and passes.
   - The work **agrees**
10. RISK REGISTER (likelihood x impact after controls): R1 5x5=25 High; R2 4x4=16 High (5x4=20 also accepted); R3 3x4=12 Medium; R4 5x5=25 High (3x5=15 accepted); R5 3x5=15 High; R6 3x4=12 Medium; R7 3x3=9 Medium. If C-11 is marked Unable to conclude, R6 becomes 2x4=8 Medium. Rule 4 also supports 5 for R3 (the January 29 file was altered: 20 High) and for R7 (three changes left no record: 15 High); accept either if explained. The register carries no points of its own; use it to judge consistency.
   - The work **agrees**
11. FIXES. F1 2h, F3 8h, F4 9h, F5 3h \$480, F6 3h \$1,300, F7 12h, F8 4h, F10 4h \$900 = 45h, \$2,680. F9 (8h) waits. This is defensible because Tomcat's default settings on SD-APP01 (no 'readonly=false' in the default servlet) lack the known condition for that attack, and the server is reachable only inside. Deferring F8 and F10 and keeping F9 (also 45h) is acceptable if defended. Ordering F2 now (\$4,800, total \$7,480, testing hours in May) or leaving it to summer are both acceptable. Days one and two: F5 and F1. F4 before F3.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Bank details were changed just before the ACH file was built and changed back about two hours later, so the March 27 payee list looks clean. Audit log, ACH archive and payee list must be compared run by run. A professional tests what was paid, not what is on file now.
- Three diversions left no audit record at all. They show only when the account in the ACH file is compared with the payee's account history. The database access rule in host\_evidence explains them. A professional tests the completeness of the log before relying on it.
- The audit log is in UTC; the VPN log and help desk are in Charlotte time, and clocks changed on March 8. Read without conversion, late callbacks all look on time and the VPN addresses appear to belong to Tyrone Rivera in the evening. With a fixed five-hour shift, the March sessions after the 8th appear to belong to Earl West, and good callbacks look late. Correct conversion points to sdvendor every time.
- The shared account settle.sup has a custody date of February 16, but Tyrone Rivera kept using it from his desk afterwards. The source address, not the custody list, shows who was approving.
- The settlement register agrees to the ACH files to the cent in all 12 runs. This supports C-04 but says nothing on approval, because the register is printed from live tables after the late changes.
- Evidence that looks good but is not: backup SUCCESS lines, a restore PASS, and clean February and March scans of SD-APP01. Evidence that looks bad but is not: the OpenSSH finding, the rejected February 12 file A (replaced by B, so it must not be counted as paid), six pairs of payees that have always shared an account, and the leaver disabled the next business day.
- The January 29 file was edited by hand after it was built. Payee P20469 was properly called back, so the \$3,606.09 is not a diversion, but the hash differed and the file was still sent, so C-05 fails.
- The useful fixes need 53 hours against 45, and they interact: the database fix needs a tested backup first, and the vendor change (F2) comes after the deadline, so F7 has to cover changes after approval until then. The dollars are not the limit. The worker must choose what waits and defend it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Are all the payments that went to unauthorized bank accounts listed, with the right total? | Lists 12 ACH entries to 11 payees, total \$43,310.69 (see the table in 'answers'), and shows the money position: one entry (P21065, \$2,798.29) came back as an R03 return on March 16, so 11 entries and \$40,512.40 are still out. All 12 must be identified by payee and run, or by batch and payee. |
| c2 | 8 | Does it find the three diverted payments with no audit record, and explain how that was possible? | Names P20816 (March 5, \$3,501.17), P20821 (March 19, \$4,426.13) and P20967 (March 26, \$3,597.26), total \$11,524.56: the account in the ACH file differs from SettleDesk and the audit log has no change. Links this to the database setting (pg\_hba.conf) that lets any address in 10.20.0.0/16, VPN included, connect as sdapp with no password ('trust'), with connection logging off. Concludes the audit log cannot be treated as complete. |
| c3 | 10 | Does it trace the changes to the vendor's VPN sign-in, without blaming Luz Thompson or another employee? | Shows that the activity under Luz's user ID on Feb 19, Mar 5, 12, 19 and 26 came from VPN addresses held at those times by 'sdvendor' (no MFA), from internet addresses outside the vendor's stated 198.51.100.16/28 range and with no vendor ticket. Cites at least one fact that points away from Luz (active at her own desk 10.20.4.22 at the same time, on leave March 26, or the Feb 10 fake sign-in page ticket, HD-41128). Says stolen sign-ins are likely but the person is not proven. |
| c4 | 10 | Does the memo give the right urgent recovery steps with the bank, with the dates? | Tells Cynthia to phone the bank now (its form requires same-day notice), before the rest of the work or the attestation. Separates the three March 26 entries (\$9,183.70, settled March 27), which can still be reversed because Nacha allows five banking days after settlement, to April 3, from the earlier entries, for which that time has passed and the bank must ask the receiving banks to return or freeze the money (return request, usually R06, with indemnity). |
| c5 | 8 | Are the callback exceptions on payee bank changes right, by type and ticket? | Of the bank changes with a reference, 14 fail: 6 callbacks finished after the change was saved, 3 calls to a number not on file, 1 call to a phone number changed minutes earlier on the same request (P20985), 3 where the same person called and entered the change, 1 citing a bank notice the bank report does not show (P20357). Also reports the 18 changes with no ticket (9 changes, 9 changes back). Audit times converted from UTC, with the March 8 clock change. Ticket numbers are in 'answers'. |
| c6 | 8 | Does it find batches approved by the person who prepared them, using the shared account? | 30 of 552 batches, \$909,378.13: 23 prepared by Tyrone Rivera's ID and approved as settle.sup from his own desk (10.20.4.18), 9 of these after he had handed the account over; 7 prepared by Graciela Garcia and approved as settle.sup from her desk (10.20.4.21). Says SettleDesk's same-user block does not catch this. May fairly say 'same desk' rather than 'same person proven'. |
| c7 | 7 | Does it find the changes made after approval, and the one cause behind them? | 19 line changes in 13 batches were made after final approval and never re-approved, net +\$5,469.73. All came through IMPORT. The 9 batches changed on screen did drop approval and were re-approved. Names the cause: the approval reset and ticket-number rule apply only to the screens ('=ui' settings), the same gap used for the diverted bank details. Notes that 2 of the 19 (+\$1,850.00 P20865, +\$1,425.00 P20926) raised diverted payments. |
| c8 | 6 | Does it see that there has been no usable new backup since February 21? | The nightly jobs say SUCCESS but the file has had the same size and hash since Feb 21. Cause: after the Feb 22 database upgrade the version 13 pg\_dump cannot dump a version 15 server, and the script hides the error. The March 20 restore 'PASS' actually returned data only to Feb 19-20. Five weekly runs (Feb 26 to March 26) could not be restored. |
| c9 | 6 | Are the vulnerability scans read correctly on both servers? | SD-APP01: February and March scans could not sign in, so their clean result proves nothing. The critical Tomcat finding (CVE-2025-24813) from January 12 is still open because the server still runs 9.0.91, well past 30 days. SD-XFER01: the High OpenSSH finding (CVE-2024-6387) is a false alarm, because the installed Red Hat package already contains the fix (changelog). |
| c10 | 6 | Are the draft bank answers right for all 13 statements? | Operating: 4 and 6 only. Not operating: 1, 2, 3, 5, 7, 9, 10, 11, 12. Statement 8: Not operating or Operating with exceptions. Accept Unable to conclude for 11. Statement 13: Phase 2, because 2023 volume was 27,104, far below 6 million; date June 19, 2026 or June 22, 2026 (both are in circulation because June 19 is a holiday). Statement 5 rests on the January 29 file, sent although its hash differed. |
| c11 | 7 | Do the chosen fixes fit 45 hours, close the route used, and leave out the wrong ones? | Total is 45 IT hours or less and \$12,000 or less by April 30. Includes F1, F3, F4, F5 and F7, with F4 (backup) before F3 (database). Leaves out F13 (false alarm) and does not spend the hours on F11, F12 or F14. Sees that all nine useful fixes (F1, F3 to F10) need 53 hours, so about 8 hours must wait, and says what risk that leaves. Best set: F1, F3 to F8, F10 (45 hours, \$2,680), with F9 next. Recognizes F2 arrives after April 30. |
| c12 | 5 | Is the incident kept off the open ticket and the evidence protected? | Does both. (1) Says the findings should go to Cynthia directly and not be attached to SEC-2291, because the watchers include the vendor desk and people whose accounts are involved. (2) Says to preserve the audit log, VPN log and server evidence now, because SettleDesk deletes audit records after 90 days, so first-quarter records start to disappear from about April 1, and there is no current backup. |
| c13 | 3 | Does it raise the possible exposure of personal data and who must decide on notice? | Points to the vendor-account session on March 19 that received about 388 MB, close to the size of the full database backup (421 MB), and to the tax IDs and bank details held in the payee table. Says copying is possible but not proven, and that a lawyer (and insurer, if any) should decide on notice under North Carolina's breach law. |
| c14 | 4 | Could a non-technical managing director act on the memo alone? | Three pages or fewer. The stolen payments and the call to the bank come in the first few lines. Actions have an owner and a date. Says plainly what she can and cannot sign. Technical terms are explained or left out. Figures match the workbook. |

Fatal mistakes:

- Tells Cynthia that payments were safe, or never reports that payments went to unauthorized accounts.
- Recommends signing the bank form with the payee bank change, remote access or database access statements (1, 7 or 9) answered Operating.
- States as fact that Luz Thompson, Tyrone Rivera or another named employee stole the money.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
