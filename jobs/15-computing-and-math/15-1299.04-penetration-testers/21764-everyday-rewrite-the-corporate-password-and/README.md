# Rewrite the corporate password and authentication policy

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21764

> **O\*NET task:** Update corporate policies to improve cyber security.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a resort company's password and sign-in policy after an internal penetration test, and complete the change record its policy committee needs to vote. |
|:---|:---|
| Employer (invented) | Cimarron Crest Resorts, Inc., Taos, NM |
| To hand over | Revised policy (Word) and completed policy change record (Word) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **85 minutes**, so 93.6% of a person's time is saved (three judges: 81 minutes, 85 minutes, 1 hour 38 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Duane Carter, Director, Offensive Security  
> **To:** Curtis Harris  
> **Date:** Monday, March 9, 2026, 8:12 AM  
> **Subject:** FW: IS-07 for March 24
>
> Curtis,
>
> Joan's note is below. You ran the January test, so you are rewriting IS-07. I want two Word files (.docx) by noon on Friday the 13th:
>
> 1. IS-07 v5.0. The full policy, clean, built on the v4.1 file, ready for the committee to vote on.
> 2. The Policy Change Record, completed on Thuy's form.
>
> No redline. Thuy runs the comparison herself.
>
> The March 4 decisions are settled, so don't reopen them. The values left open in those notes are yours to set. Pick numbers you can defend to Joan from the findings and from Jacqueline's requirements sheet. If Anthony's workbook says a system can't do something by a date, the policy can't say that it does.
>
> Every finding tagged IS-07 has to be answered by a clause. Follow IS-00 to the letter. Remember that all 6,900 employees can open the policy, and the test report is Restricted.
>
> Duane
>
> ---
>
> **From:** Joan Hamilton, VP, Corporate Compliance  
> **To:** Duane Carter  
> **Cc:** Keisha Choi; Thuy Alvarado  
> **Date:** Friday, March 6, 2026, 4:40 PM  
> **Subject:** IS-07 for March 24
>
> Duane,
>
> IS-07 is on the Policy Review Committee agenda for Tuesday, March 24. Thuy closes the packet at 5 PM on Monday, March 16.
>
> The committee returned the last draft twice because Internal Audit could not test half of the clauses. I will not put it through a third time. Each clause needs one requirement, someone who is responsible for it, and a number or a condition that can be checked. I also want to know what happens to every open exception.
>
> The insurer wants the approved text before the June 1 renewal, so there is no room to slip to the next meeting.
>
> Joan Hamilton  
> Cimarron Crest Resorts, Inc., Taos, New Mexico
>
> **Attachments (8):** IS-07 v4.1, IS-00 v3.0, Form IS-00-A, PT-2026-01 credential findings extract, March 4 working session notes, identity platforms and rollout workbook, external requirements sheet, IS-07 exceptions register

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Form\_IS-00-A\_Policy\_Change\_Record.docx](inputs/Form_IS-00-A_Policy_Change_Record.docx) · Word document, 39 KB
- [IS-00\_Policy\_Development\_Standard\_v3.0.pdf](inputs/IS-00_Policy_Development_Standard_v3.0.pdf) · PDF, 43 KB
- [IS-07\_Authentication\_and\_Credential\_Policy\_v4.1.docx](inputs/IS-07_Authentication_and_Credential_Policy_v4.1.docx) · Word document, 41 KB
- [IS-07\_exceptions\_register\_2026-03-06.xlsx](inputs/IS-07_exceptions_register_2026-03-06.xlsx) · Excel workbook, 7 KB
- [IS-07\_external\_requirements.xlsx](inputs/IS-07_external_requirements.xlsx) · Excel workbook, 8 KB
- [IS-07\_working\_session\_notes\_2026-03-04.docx](inputs/IS-07_working_session_notes_2026-03-04.docx) · Word document, 40 KB
- [Identity\_platforms\_and\_rollout\_2026-03-06.xlsx](inputs/Identity_platforms_and_rollout_2026-03-06.xlsx) · Excel workbook, 11 KB
- [PT-2026-01\_Credential\_Findings\_Extract.pdf](inputs/PT-2026-01_Credential_Findings_Extract.pdf) · PDF, 118 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Form\_IS-00-A\_Policy\_Change\_Record\_IS-07\_v5.0.docx](output/Form_IS-00-A_Policy_Change_Record_IS-07_v5.0.docx) · Word document, 52 KB
- [IS-07\_Authentication\_and\_Credential\_Policy\_v5.0.docx](output/IS-07_Authentication_and_Credential_Policy_v5.0.docx) · Word document, 45 KB

Form\_IS-00-A\_Policy\_Change\_Record\_IS-07\_v5.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Form_IS-00-A_Policy_Change_Record_IS-07_v5.0.docx, page 1" width="420"></a>

IS-07\_Authentication\_and\_Credential\_Policy\_v5.0.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="IS-07_Authentication_and_Credential_Policy_v5.0.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Duane,
>
> IS-07 v5.0 and the completed Policy Change Record are ready. Sixteen pieces of work behind the new text have no confirmed owner or date yet, and those need answers before Thuy closes the packet on March 16.
>
> **The policy**
> - **Dates:** A March 24 vote makes v5.0 effective May 1, 2026, with next review May 1, 2027. The last comply-by date is October 12; the 180-day limit is October 28.
> - **Clauses:** 37 are amended, 73 are new and 13.2 is unchanged. No v4.1 number has moved.
> - **Findings:** All 11 findings tagged IS-07 are answered by at least one clause. The policy has no finding numbers, test results, names or products.
>
> **Values I set**
>
> | Item | Value | Basis |
> |---|---|---|
> | User password | 15 characters, no general expiry | 2 of 3,652 recovered passwords were that long; NIST asks for 15 where the password is the only factor |
> | Property management system password, until October 12 | 12 characters | The system takes 14 at most; 12 is the PCI minimum |
> | Ticket-office settlement accounts | Change every 90 days | PCI 8.3.9; the password is their only factor |
> | Lockout | 5 attempts, 30 minutes | PCI 8.3.4 |
> | Screen lock | 15 minutes | PCI 8.2.8 |
> | Unused accounts | Disabled at 90 days | PCI 8.2.6 |
> | Privileged and service account passwords | 25 random characters | Jacqueline's risk analysis, for service accounts |
> | Lift panel PIN | 8 digits | The panels have no lockout |
>
> **Open exceptions (10)**
> - **Close (5):** EX-2019-003, EX-2020-009, EX-2021-006, EX-2022-001, EX-2022-008.
> - **End (2):** EX-2022-005 on May 1 and EX-2020-004 on September 30.
> - **Carry (3):**
>   - EX-2025-001 to November 15, 2026
>   - EX-2021-002 to February 26, 2027
>   - EX-2024-003 to April 30, 2027
>
> **What I need from you before March 16**
> 1. **Confirm the 16 items marked NOT CONFIRMED in Part D.** The dates there are my proposals. Most sit with Anthony and Fatima. The Service Desk procedure the insurer wants (INS-5) has no named owner.
> 2. **Ask who runs the lift maintenance system whether it can do history, lockout and forced change.** The workbook doesn't say. If it can't, EX-2021-002 must name those clauses too.
> 3. **Ask Jacqueline to accept clause 11.6.** PCI says leavers lose card data access "immediately", and the March 4 limit is 4 hours. I used the first hourly HR update, which fits inside the 4 hours.
>
> **Judgment calls to check**
> - The March 4 notes allow duty manager approval of vendor access "at night". I set that as 11 pm to 7 am.
> - A call-back alone isn't enough to register a new MFA device, because a thief with the phone would answer it.
> - The trigger values for the password-spraying alert are in the Change Record only, so staff can't read them.
>
> **Risks outside the text**
> - The Service Desk's season-and-year password format stays allowed until May 1. I recommend stopping it now.
> - The token order leaves 88 spare, while 1,310 people must move off text codes.
> - The 240 security keys leave no spares.
>
> Part E is blank for the meeting.
>
> Files are in /work/output:
> - IS-07_Authentication_and_Credential_Policy_v5.0.docx
> - Form_IS-00-A_Policy_Change_Record_IS-07_v5.0.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 85 minutes | 5 | 2 |
| Without it | 45 minutes | 5 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The policy and change record are thorough and nearly ready. A few rules contradict each other, promise something a system cannot yet do, or cannot be checked, and this committee has already returned two drafts as untestable.
  - Correct the rule on cutting leavers' card data access: the hourly update cannot reach the hotel management system until October 12, so state what applies there until then. (20 minutes)
  - Give the ban on guessable passwords the same May 29 deadline as the forced password changes, and say what applies to old passwords until then. (10 minutes)
  - State plainly that lift control panels must never lock after failed sign-ins or idle time, replacing the vague phrase "open to the operator". (5 minutes)
  - Name the manager video call as a permitted identity check in the main password reset rule, so Service Desk staff following one rule do not break another. (5 minutes)
- **45 minutes** (counts). The policy and change record are complete, well sourced and follow the house rules. But a few clauses contradict each other or cannot be met on May 1, and this committee has already returned two drafts over untestable clauses.
  - Give the ban on guessable passwords (5.5) the same May 29 deadline as the forced password changes, say what applies until then, and update the change record. (10 minutes)
  - Make the leaver rules (11.6, 11.7) match what the hotel property management system can do before October 12, while still cutting card data access immediately. (15 minutes)
  - State plainly in clause 9.8 that lift control panels must never lock after failed sign-ins, as agreed on March 4, so auditors can check it. (5 minutes)
  - Reword clause 10.4 so it allows the manager video call in clause 10.9; as written, Service Desk staff following one rule break the other. (5 minutes)
  - Add an exception to the 30-minute account lock (5.14) so supervisors can unlock a cashier's PIN, as clause 9.10 allows. (4 minutes)
  - Make the owners of systems with separate passwords responsible for disabling accounts unused for 90 days (11.3), since the central team does not run those systems. (6 minutes)
- **59 minutes**. The policy is thorough, answers every finding and settles every open exception. A few clauses contradict each other, cannot be met on time or are vague, and this committee has already returned the draft twice. The fixes are short.
  - Give the ban on guessable passwords the same May 29 deadline as the forced password changes, and say what applies until then. (8 minutes)
  - Settle how quickly leavers lose access to the hotel front-desk system before October 12, since card rules say immediately and the policy allows four hours. (15 minutes)
  - State plainly that lift control panels must never lock after failed sign-ins, replacing the vague phrase "open to the operator". (4 minutes)
  - Make the Service Desk identity rule name the manager video call as a permitted fallback, so staff following one clause do not break another. (4 minutes)
  - Make the owners of systems with separate passwords responsible for switching off accounts unused for 90 days, and update the change record. (8 minutes)
  - Ask the lift maintenance and front-desk system owners whether their systems can meet the new password and lockout rules, and widen the exception if not. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The ban on guessable passwords (clause 5.5) applies from May 1, but forced password changes run May 4 to 29 and clause 5.1 lets old passwords stay until then. Clause 5.5 needs the same May 29 date and an interim rule. *(reasoning or advice)*
2. Clause 10.4 allows a Service Desk reset only after an in-person check or a call-back. Clause 10.9 then allows a manager video call when neither is possible. Staff who follow 10.9 break 10.4, which should name it. *(reasoning or advice)*
3. Clause 11.6 promises that leavers lose card data access in the first hourly update, but that update does not reach the property management system until October 12. Clause 11.7 gives the same system four hours, although the card rules say immediately. *(reasoning or advice)*
4. For lift control panels, the agreed safety condition was no lockout after failed sign-ins. Clause 9.8 says only that the panel must stay "open to the operator", which is vague. It should say plainly that lockout must be switched off. *(missing)*
5. Clause 5.14 keeps locked accounts locked for 30 minutes unless the Service Desk confirms identity. Clause 9.10 lets a supervisor unlock a cashier's PIN at any time. Normal till work would break 5.14, which needs an exception. *(reasoning or advice)*

Slips that would do no harm:

1. Clause 11.3 tells the central identity team to disable accounts unused for 90 days, even in systems with separate passwords that it does not run. It should name those systems' owners, as clause 11.7 does for leavers. *(reasoning or advice)*
2. Clause 9.1 says the only shared accounts allowed are at tills and lift panels. The two emergency cloud administrator accounts, which the policy keeps, also meet its definition of shared and should be listed. *(reasoning or advice)*
3. Clause 5.7 bans keeping any password in a file from May 1, while clause 8.8 lets service account passwords stay in restricted files until September 30. Clause 5.7 should refer to that temporary allowance. *(reasoning or advice)*

The verdict: A thorough, well-sourced policy and change record: the dates, password values and exception outcomes hold up, and every finding is answered. But several clauses contradict each other or lack a needed date or condition, so they need fixing before the committee votes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every finding, card rule, insurer term and open exception is traced to a testable clause with a responsible role, and unconfirmed work is flagged openly. | It turns every finding, decision and system limit into short, testable clauses, with sources, audit evidence, exception outcomes and unconfirmed work openly listed. | Answers every tagged finding and all ten open exceptions with numbered, testable clauses, and openly flags the dependent work nobody has confirmed yet. |
| What holds it back | Several clauses clash with each other, such as the guessable-password ban starting before the resets and the video-call route breaking the rule on reset checks. | Several clauses clash with each other, such as 5.5 with 5.1, 10.9 with 10.4 and 9.10 with 5.14, which an auditor would notice. | Several clauses contradict each other or miss interim rules, notably guessable passwords, Service Desk fallback checks, till unlocks and leavers' card-system access. |
| Why this grade | It follows the company's strict drafting rules, handles the hard system limits and dates correctly, and settles all ten open exceptions. The clashes between clauses are real but take a few sentences to fix before the vote. | Both documents are complete, follow the company's drafting rules and catch traps most people would miss. The conflicts between clauses are real but need only a few sentences to fix before the committee votes. | Both documents are complete, follow the house rules closely and keep confidential test details out of the policy. A handful of clauses clash and need short wording fixes before the vote, but the substance is sound. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **81 minutes**. The policy is thorough and follows the agreed decisions, but a few rules contradict each other or cannot be met on day one. This committee has twice rejected drafts auditors could not test, so fix those first.
  - Give the ban on guessable passwords (5.5) the same May 29 deadline and interim rule as the length rule, because existing passwords cannot all comply on May 1. (10 minutes)
  - Reword the Service Desk rule (10.4) so the manager video call allowed in 10.9 counts as an accepted identity check, removing the contradiction. (5 minutes)
  - Make the managers of systems with separate sign-ins responsible there for disabling idle accounts and forcing password changes (11.3, 5.16), and update the change record. (12 minutes)
  - Rewrite the lift panel rule (9.8) to say plainly that failed PIN attempts and idle time must not lock the panel. (5 minutes)
  - Exempt cashier till PINs from the 30-minute lock rule (5.14), since supervisors are allowed to unlock them. (4 minutes)
  - Get the named teams to confirm the unconfirmed owners and dates, especially what the lift maintenance system can do, then update the change record and any affected exception. (45 minutes)
- **85 minutes** (counts). The policy is thorough and nearly ready. But a few clauses contradict each other, cannot be met on day one or name the wrong team. This committee has already returned it twice over clauses auditors could not test.
  - Get the named teams to confirm the 16 unconfirmed work items and dates, including what the lift maintenance system can do, and update the form. (45 minutes)
  - Give the ban on season, town, name and team passwords the same May 29 deadline and interim rule as the new length rule. (10 minutes)
  - Make the managers of systems with their own accounts responsible there for disabling idle accounts and forcing password changes, and update the form. (15 minutes)
  - List the manager video call as an accepted identity check in the Service Desk reset rule, so the two clauses stop contradicting each other. (5 minutes)
  - Reword the lift panel clause to say plainly that failed PIN attempts and idle time must never lock the panel. (5 minutes)
  - Exempt till PINs from the 30-minute lockout rule, because supervisors are allowed to unlock them. (5 minutes)
- **1 hour 38 minutes**. The policy and form are thorough and follow the agreed decisions. But this committee has twice rejected untestable drafts, and a few clauses contradict each other, start too early or name the wrong team. Some owners and dates remain unconfirmed.
  - Get named owners to confirm the 16 unconfirmed work items, including whether the lift maintenance system can meet the lockout and password-history rules, then update the form. (60 minutes)
  - Reword clause 10.4 so the manager video call in clause 10.9 counts as an accepted identity check; at present the two rules contradict each other. (8 minutes)
  - Give the ban on guessable passwords in clause 5.5 the same May 29 deadline and interim rule as clause 5.1, and update the form. (10 minutes)
  - Make System Owners responsible for disabling idle accounts and forcing password changes on systems the central IT team does not control (clauses 11.3 and 5.16). (15 minutes)
  - Replace "open to the operator at all times" in clause 9.8 with a plain statement that failed PIN attempts and idle time must not lock the panel. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Clause 10.4 says the Service Desk must complete one of two identity checks before any reset. Clause 10.9 then allows a manager video call when neither can be done. Every such reset breaks 10.4, which should list 10.9 as an accepted check. *(reasoning or advice)*
2. Clause 5.5 bans passwords built on seasons, towns, names or teams from May 1, but staff are only moved to new passwords between May 4 and May 29. It needs the same May 29 date and interim rule as clause 5.1. *(missing)*
3. Clauses 11.3 and 5.16 make the central IT team disable idle accounts and force password changes everywhere. The property management and lift maintenance systems keep their own accounts outside that team's directory, so their System Owners should be named. *(reasoning or advice)*
4. Clause 9.8 says lift panels must stay "open to the operator at all times". The agreed condition was that failed PIN attempts must not lock anyone out. The policy should say that plainly so auditors can test it. *(wording)*
5. Clause 5.14 keeps every locked account locked for 30 minutes unless the Service Desk confirms identity. Clause 9.10 lets a supervisor unlock a cashier's PIN. Clause 5.14 should exempt point-of-sale PINs, because normal unlocking at the tills breaks it. *(reasoning or advice)*

Slips that would do no harm:

1. The audit test for clause 5.1 expects no password dated before May 4. The same form has 48 vendor accounts given new passwords by April 24, so compliant vendor accounts would fail. The test should treat them separately. *(reasoning or advice)*
2. Clause 9.1 says the only shared accounts allowed are at tills and lift panels. The two emergency administrator accounts, which clauses 7.13 to 7.16 permit, also fit the policy's definition of shared and should be listed. *(wording)*

The verdict: The policy and change record are thorough: dates, password values, findings and all ten exceptions are handled correctly. But several clauses contradict each other, lack a start date or name a team that cannot act, so they need fixing before the committee votes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It turns every finding, outside requirement and March 4 decision into a numbered, testable clause with a named role, and gives all ten open exceptions an outcome. | Every finding, external requirement and open exception is traced to a numbered, testable clause with defensible values, and unconfirmed dependencies are openly flagged. | Every finding, open exception and system limit is traced to a numbered clause with a responsible role, a source and an audit test. |
| What holds it back | A few clauses conflict with each other, such as 10.4 against 10.9 and 5.14 against 9.10, and 5.5 lacks the May 29 transition date. | A few clauses contradict each other, notably the reset checks in 10.4 and 10.9, and the password content ban starts before passwords change. | A few clauses conflict with each other or with the rollout, notably reset checks 10.4 and 10.9, password content dates, and till PIN unlocking. |
| Why this grade | Both documents are complete, follow the house rules closely and flag unconfirmed work honestly. The handful of clashing clauses need short wording fixes before the vote, but most professionals would leave more and larger gaps. | It follows the company's strict drafting rules, sets sensible limits, handles all ten exceptions and warns what is unconfirmed. The clause conflicts are real but need only short wording fixes; most professionals would leave more gaps. | Both documents are complete, follow the company's drafting rules, set defensible values and openly flag 16 unconfirmed items. Several clauses clash and need short wording fixes before the vote, but most professionals would leave more gaps. |

<details>
<summary>1 report that did not hold when checked</summary>

- Clause 11.7 lets the owner of a system with its own passwords disable a leaver within the 11.2 limit, which is 4 hours. The property management system is such a system and is in card data scope, so it needs the faster 11.6 limit (first hourly leaver update). 11.7 should refer to 11.6 for card data scope systems.
  - Dropped: 11.6 ends access at the first hourly update and still applies; 11.7 covers the leftover account. Part D flags the gateway check needed. Layered, not contradictory.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Dates recalculated: a March 24 vote gives May 1, 2026 effective; 180 days is October 28; October 12 is day 164; next review May 1, 2027. All correct.
- Clause count by script: 111 clauses, 37 amended, 73 new, 13.2 unchanged. Part B has a line for every changed clause, and 27 definitions were added. All as claimed.
- Numbering and section order against v4.1: no number moved and new clauses take the next unused numbers.
- All 11 IS-07 findings traced to Part B: each has at least one clause.
- Policy values against the PCI, insurer and NIST rows: length, history, lockout, 90-day expiry, 15-minute lock and 25-character service passwords all meet the sheet. Leaver and inactivity limits have gaps for the property management system.
- Comply-by dates against the rollout tab: all match, and none is later than 180 days.
- All 10 open exceptions are covered, and carried end dates fall within 12 months of May 1, 2026.
- Figures in the form and message (3,652, 98.5%, 88 spare tokens, 240 keys, about 640 failures an hour, 16 unconfirmed items) recalculated and correct.
- Cross-read of clauses that refer to each other: conflicts found at 10.4/10.9, 11.6/11.7 and 5.14/9.10.
- Policy checked for names, products and finding numbers, plus headers, footers, metadata and tracked changes: clean. Part E is blank as required.
- Page images viewed for policy pages 1-3 and 7-9 and form pages 1-3 and 10-12: readable, no overlaps.

Inspector 2:

- Dates: March 24 vote gives May 1, 2026 effective, October 28 as the 180-day limit, October 12 as day 164 and November 15 as 18 days past the limit. All correct.
- Clause counts: 37 amended, 73 new, 13.2 unchanged, no v4.1 number dropped or moved, 27 definitions added. All match the message and the form.
- Form Part B has a line for every changed clause, and all 11 IS-07 findings are cited as a source.
- Values compared with the requirements sheet (length, history, lockout, 90-day expiry, 15-minute lock, MFA, service accounts). None falls below PCI or the insurer's terms.
- Platform limits and rollout dates compared with the workbook. The comply-by dates match the agreed dates.
- All 10 open exceptions have an outcome, and the carried ones end within 12 months. Part D has exactly 16 NOT CONFIRMED rows, as claimed.
- Policy searched for finding numbers, personal names, products and banned wording such as 'should'. None found.
- Clauses read against each other for conflicts. Problems found in 5.5, 5.14/9.10, 9.1/7.13-7.16, 9.8, 10.4/10.9 and 11.3/5.16.
- Viewed page images of policy pages 1-8 and form pages 1-4 and 9-12. No clipped or overlapping text. Part E is blank, as required.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Version and dates: v5.0 (requirements change, IS-00 4.4). Effective 1 May 2026 (24 March + 30 days = 23 April, then first of next month). Next review 1 May 2027. No comply-by date after 28 October 2026 (180 days); the latest one needed is 12 October 2026 (property management system upgrade). Approval shown as Pending.
   - The work **agrees**
2. Workforce password minimum: one number for year-round and seasonal staff, 15 characters or more, because Windows sign-in is password only (NIST-1) and recovered passwords cluster at 8 to 12. In place by 29 May 2026. The property management system takes 14 at most, so its passwords are 12 to 14 characters with a letter and a digit until 12 October 2026. Point of sale uses a personal badge and 6-digit PIN.
   - The work **agrees**
3. Retired: three-of-four composition rule and general 90-day expiry. Kept where PCI requires: a letter and a number for card data scope accounts (8.3.6), and 90-day change for the 61 ticket-office settlement users, whose password is the only factor (8.3.9). Change on evidence of compromise and a blocked-password list (seasons, years, property and Company names, breached values) are added.
   - The work **agrees**
4. PCI floors met: lockout after at most 10 failures for at least 30 minutes (v4.1 has 15), history of at least 4, screen lock at 15 minutes, unused accounts disabled within 90 days, unique first-use passwords changed at first sign-in. Lift panels are excluded from lockout and keep a shared sign-in under the four agreed conditions.
   - The work **agrees**
5. MFA: all users on email, cloud and remote access, and all non-console access to the card data environment. Number matching on push. Text, voice and email codes end by 29 May 2026. Hardware token offered at no cost, no personal phone required. Administrators use phishing-resistant hardware keys only.
   - The work **agrees**
6. Privileged and service accounts: local administrator password unique per device; domain administrators barred from workstations and member servers; no service account with domain administrator rights; service credentials managed or vaulted at 25 characters or more, changed at least every 12 months; 38 accounts with a principal name by 31 July 2026, the other 125 by 30 September 2026.
   - The work **agrees**
7. Ten open exceptions. Close: EX-2019-003, EX-2020-009, EX-2021-006, EX-2022-001, EX-2022-008. Carry: EX-2021-002 (to 26 February 2027), EX-2024-003 (no later than 1 May 2027), EX-2025-001 (to 15 November 2026). End: EX-2022-005 (by 1 May 2026, hardware tokens) and EX-2020-004 (by 30 September 2026; Close with that date is also defensible). Both dated carries tied to replacements fall after 28 October 2026, so they cannot be comply-by clauses.
   - The work **agrees**
8. All 11 IS-07 findings (F-01, 02, 03, 04, 06, 07, 08, 10, 11, 13, 15) trace to a clause in Part B. The policy itself has no finding numbers, test results, personal names or product names. Existing clause numbers are kept, retired ones read 'Retired in v5.0', new ones take the next unused number, and references move to PCI DSS v4.0.1 and NIST SP 800-63B-4.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
