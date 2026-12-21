# Write the Boyer Ridge security audit report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21765

> **O\*NET task:** Write audit reports to communicate technical and procedural findings and recommend solutions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn finished fieldwork from a farm cooperative's yearly security audit into a full draft report for its managers and board audit committee. |
|:---|:---|
| Employer (invented) | North Raccoon Audit & Security LLC, Sac City, IA |
| To hand over | Security audit report (Word document), draft for management response |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **20 minutes**, so 98.5% of a person's time is saved (three judges: 17 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judy Cook <judy@northraccoonaudit.com>  
> **To:** Minh Hart <minh@northraccoonaudit.com>  
> **Date:** Monday, November 16, 2026, 11:52 AM  
> **Subject:** FW: Boyer Ridge audit report
>
> Minh, between meetings so this is short. Can you write the Boyer Ridge report? Kwame and Ethan are done and their write-ups are in the folder: workpapers, testing notes, interview notes, network drawing. The engagement letter and the co-op's policy are there too.
>
> Full report on our template, as a Word file, marked draft for management response. I need it Thursday noon so I can read it before it goes to Mary on Friday.
>
> Ratings aren't set. Work them out from the guide in the back of the template. Kwame and Ethan are both on jobs this week, so go by what they wrote down.
>
> Please read what Mary says about Helen. She's right.
>
> Thanks, Judy
>
> ---------- Forwarded message ----------  
> **From:** Mary Jenkins <mjenkins@boyerridgecoop.com>  
> **To:** Judy Cook <judy@northraccoonaudit.com>  
> **Date:** Monday, November 16, 2026, 9:20 AM  
> **Subject:** Boyer Ridge audit report
>
> Judy,
>
> Thanks for Friday. Richard and I would like the draft by this Friday, the 20th. We'll have our responses back to you by the 30th. The final goes in the audit committee packet December 3 and they meet December 8.
>
> Helen McCoy chairs the committee. She farms, she's sharp, and she is not a computer person. She'll read the first page or two closely and wants to know how bad it is and what we're asking the board to do. Tariq will work from the rest of it.
>
> Richard also has to put 2027 budget numbers in front of the full board on December 15. If the report could show what should come first and what will cost money, that would save us a round of emails. Use the quotes Tariq gave Ethan.
>
> Mary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BRFC\_IT\_Security\_Policy\_2025-03.pdf](inputs/BRFC_IT_Security_Policy_2025-03.pdf) · PDF, 6 KB
- [BRFC\_network\_as\_found.png](inputs/BRFC_network_as_found.png) · picture, 142 KB
- [KE\_testing\_notes\_BRFC.txt](inputs/KE_testing_notes_BRFC.txt) · text, 5 KB
- [NRA-2026-041\_Engagement\_Letter\_signed.pdf](inputs/NRA-2026-041_Engagement_Letter_signed.pdf) · PDF, 6 KB
- [NRA-2026-041\_Interview\_Notes.docx](inputs/NRA-2026-041_Interview_Notes.docx) · Word document, 39 KB
- [NRA-2026-041\_Workpapers.xlsx](inputs/NRA-2026-041_Workpapers.xlsx) · Excel workbook, 26 KB
- [NRA\_Report\_Template.docx](inputs/NRA_Report_Template.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NRA-2026-041\_Audit\_Report\_DRAFT.docx](output/NRA-2026-041_Audit_Report_DRAFT.docx) · Word document, 390 KB

NRA-2026-041\_Audit\_Report\_DRAFT.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NRA-2026-041_Audit_Report_DRAFT.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="NRA-2026-041_Audit_Report_DRAFT.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judy,
>
> The Boyer Ridge draft is ready for you: 24 pages on our template, marked draft for management response, with the response boxes empty. Page 2 is written for Helen. Section 4 has the order of work and the 2027 costs for Richard.
>
> **Result:** Unsatisfactory, with 12 findings.
> - **Critical (4):** remote access with no second sign-in step, too many accounts with full control, supplier bank changes, and the patron tax file.
> - **High (6) and Moderate (2).**
> - **2025 findings:** two closed, two partly corrected, two not corrected.
> - **Budget:** \$21,080 once plus \$10,626 a year, from Tariq's quotes. Several items have no price yet and are listed.
>
> **Ratings to check**
> - **Supplier bank change, Critical:** our change went into the system in full, but no payment moved. If you count that as not carried all the way through, it drops to High.
> - **Feed mill controls, High:** we never proved the screen takes commands.
> - **Phishing and training, Moderate:** you could argue High. None of these changes the overall conclusion.
>
> **Please settle before Friday**
> 1. **Testing rules.** Kwame's notes raise two points against the engagement letter:
>    - He pulled our test account's password hash one minute after reaching domain admin, where the letter says stop. The report states this plainly.
>    - He checked the mill's ports from the VPN on November 10, and the notes don't show the mill manager on the phone.
> 2. **Same-day calls.** The letter promises a call the same day for anything urgent. I found no record of one for the tax file or the mill screen. If nobody called Richard, I would do it before he reads the draft.
> 3. **Patron tax file.** The report tells them to ask an attorney whether patrons must be notified. Are you comfortable with that wording?
> 4. **Mill integrator.** He works from home, but he isn't on the VPN list and our scan found no other way in. The report leaves this as an open question. Kwame may know.
>
> **What I assumed**
> - The report is dated November 20, and the fix-by dates assume a final on December 3.
> - Per-device prices use all 71 computers.
> - The cover says "reviewed by Judy Cook," so that is only true once you've read it.
> - Nobody who failed a test is named. Because so few people lack the second sign-in step, Mary or Tariq could still guess whose password we used.
>
> Files are in output/:
> - NRA-2026-041_Audit_Report_DRAFT.docx
>
> Minh

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 1 |
| Without it | 20 minutes | 5 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The ratings, costs, test results and priorities match the evidence, and the summary suits the board. A wrong count for the attorney, an untrue statement about management's knowledge and one risky instruction need quick corrections first.
  - Correct the patron tax file finding: five former employees' logins, not three, were still on while the file was open, so the attorney gets the right figure. (5 minutes)
  - Rewrite the outdated-computers cause: last year's report rated this High and management promised replacement by September 30, 2026, so say that date was missed and drop "never put to" decision-makers. (10 minutes)
  - Add the backup and sign-in servers to the list of machines allowed to reach the scale-ticket server, so following the advice does not break backups or logins. (5 minutes)
- **20 minutes** (counts). The ratings, counts, costs and priorities match the evidence, and the first pages suit a non-technical chair. Three short passages could mislead the board, the attorney or the IT coordinator, and need quick corrections before it goes out.
  - Correct the claim that decision-makers were never told about the outdated computers: last year's report rated the old servers High, and management missed its September 30 replacement promise. (10 minutes)
  - In the patron tax file finding, change three former employees' logins to five, so the attorney weighing whether to notify patrons has the right facts. (5 minutes)
  - Add the backup and sign-in servers to those allowed to reach the scale-ticket server, so following the advice does not break backups or logins. (5 minutes)
- **27 minutes**. The ratings, budget figures, priorities and board summary are sound and clear. A few statements are wrong or unsupported, and one repair step could disrupt a key server. All are quick wording fixes before the client sees it.
  - Correct the patron tax file finding: five former employees' logins, not three, were still on while the file was open, so the attorney gets the true number. (6 minutes)
  - Remove the claim that decision-makers were never told about outdated computers; say last year's audit rated the old servers High and management missed its September 30, 2026 replacement promise. (10 minutes)
  - Add the backup and sign-in servers to those allowed to reach the scale-ticket server, so following the advice does not break backups or logins. (5 minutes)
  - Reword two causes stated without evidence, on restore tests and the incident plan, noting that policy already makes the IT coordinator responsible for the plan. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The patron tax file finding says three former employees' logins were still on while the file was open. The records show five, counting two turned off late. The attorney deciding whether to notify patrons would get an understated figure. *(fact or figure)*
2. The report says the risk of outdated computers was never put to the people deciding the money. Last year's audit rated the old servers High, and management promised replacement by September 30, 2026. The report never says that deadline was missed. *(reasoning or advice)*
3. Many repair steps name nobody to do them, including fixing the backup account, the full restore test and the tamper-proof backup copy. The firm's template asks who and by when for each recommendation. *(missing)*
4. The report advises limiting access to the scale-ticket server to scale PCs, the accounting server and IT. It leaves out the backup and sign-in servers, so following it literally could break nightly backups or logins on a server all five locations use. *(reasoning or advice)*
5. Two causes are stated as fact without evidence: that nobody was assigned the restore tests, and that nobody was given the incident plan after the former controller left. Policy already assigns the plan to the IT coordinator, who did not keep it up. *(reasoning or advice)*

Slips that would do no harm:

1. The security updates finding says losing the feed server means losing the feed formulas. An October 13 backup and spring paper formulas exist, as the backup finding says, so only later changes and recent batch history would be lost. *(fact or figure)*

The verdict: A clear, well-organized report with sound ratings, accurate test counts and costs, and a one-page summary a non-technical director can follow. Before it goes out, it should correct the former-employee count, admit the missed server deadline, drop unsupported causes and name who does each fix.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | A one-page plain summary tells the board chair how bad it is, what to do and what to budget, backed by careful, usable findings. | A one-page summary a farmer-director can follow, backed by a dated, priced action plan that answers the controller's budget request directly. | A one-page plain-English board summary, backed by a dated, costed priority list and detailed fixes the IT coordinator can start from. |
| What holds it back | The patron tax file finding understates how many former employees' logins were live, and many repair steps name nobody to do them. | It wrongly says nobody raised the outdated-computer risk with decision makers, omits the missed September deadline, and undercounts former employees' live logins. | It understates former employees' logins active during the tax file exposure and wrongly says decision makers were never told about the outdated servers. |
| Why this grade | It answers every request: a clear board page, sound ratings, a priority list and correctly added costs. The mistakes are real, but Judy could fix them in a short review before sending the draft. | Ratings follow the firm's guide, limits are stated honestly, and both the board and the IT coordinator can act on it. The confirmed errors are real but few, and the reviewer can fix them quickly. | Ratings, costs and dates follow the evidence, and both the board chair and the IT coordinator get what they need. A few wrong statements and unnamed task owners need correcting, but a normal review would fix them quickly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **17 minutes**. The report is complete, clear and well supported, with sound ratings and budget figures. Two factual statements are wrong and matter to the attorney, insurer and board, but both are quick corrections. The one-or-two-day deadline mismatch can stay.
  - In the patron tax file finding, change three former employees' logins to five, because the attorney and insurer will rely on that fact. (5 minutes)
  - In the outdated-computers finding, remove the claim that decision-makers were never told, and state last year's High rating and the missed September 30, 2026 replacement promise. (12 minutes)
- **20 minutes** (counts). The ratings, costs, first page and fix steps are sound and match the records. Two statements are factually wrong in places the attorney, insurer and board will rely on, and both are quick to correct.
  - Correct the patron tax file finding: five former employees' logins, not three, still worked while the file was open to all staff. (8 minutes)
  - Rewrite the outdated-computers cause: last year's report rated the old servers High, and management missed its promise to replace all three by September 30, 2026. Add this to the earlier-findings table. (12 minutes)
- **25 minutes**. The ratings, budget, evidence and first-page summary are sound and clear. Two factual statements are wrong, though: one goes to the attorney and insurer, and the other contradicts the firm's own report from last year.
  - In the patron tax file finding, correct the number of former employees whose logins still worked while the file was open, from three to five, checking each person's dates. (10 minutes)
  - In the outdated-computers finding, remove the claim that decision makers were never told, and state last year's High rating and the missed September 30, 2026 replacement promise. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The patron tax file finding says three former employees' logins still worked while the file was open to all staff. The records show five. These facts are meant for the attorney and insurer, so the exposure is understated. *(fact or figure)*
2. The outdated-computers finding says the risk was never put to those deciding the money. Last year's audit rated the old servers High, and management promised to replace all three by September 30, 2026. The report never mentions that missed promise. *(reasoning or advice)*

Slips that would do no harm:

1. The action list puts the feed server restart and backup, and the mill screen password, before the final report on December 3. The detailed findings allow until December 5 and December 4. The deadlines should match. *(fact or figure)*

The verdict: A thorough, readable report with sound ratings, accurate test results and costs, and practical fixes in order. Before it goes out, it must correct the number of ex-employee logins that could open the tax file and the wrong explanation for the old server.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A one-page plain-English summary for the chair, backed by a dated order of work, a correct 2027 budget and fixes the IT coordinator can start on. | A one-page plain summary for the committee chair, backed by ordered, costed fixes and steps the IT coordinator can start on directly. | A one-page plain-English summary tells the farmer chair how bad it is, backed by an ordered, costed action plan the IT coordinator can work from. |
| What holds it back | It understates former employees' possible access to the tax file and wrongly says decision makers never heard the old-server risk, omitting management's missed promise. | It undercounts former employees whose logins worked while the tax file was exposed, and omits management's missed promise to replace the old servers. | It understates former employees' possible access to the tax file and wrongly says decision-makers never heard of the server risk, omitting management's missed promise. |
| Why this grade | Ratings follow the guide, the budget adds up, and both the farmer chair and the IT coordinator get what they need. Two factual errors need correcting, but each is a sentence-level fix during the principal's review. | Every reader gets what they need: a clear verdict, sound ratings, a budget and workable fixes, plus honest flags for the boss. Two factual gaps need correcting, but each is a one-line edit during her review. | Ratings, counts and costs mostly check out against the records, and both the board and IT can act on it. Two factual errors need fixing, but each is a quick correction during the planned review. |

<details>
<summary>1 report that did not hold when checked</summary>

- The summary says testing stopped at full control, but the tester then pulled a password hash from the domain controller. Section 2 mentions the hash but not that the agreed rule was to stop at domain admin. The message tells Judy the report 'states this plainly', yet the report never says a testing rule was exceeded.
  - Dropped: Section 2 discloses the password-record read after full control, and the message tells Judy it conflicts with the letter and asks her to settle it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted WP-5: 58 mailboxes, 13 clicked, 5 entered a password, 4 reported, 37 trained. The location table, the clicks after the warning and the trained/untrained split all match the report.
- Recounted WP-4: 71 devices, 14 Windows 10, 1 Server 2012 R2, 56 supported, 10 behind on updates, 23 laptops. Device names and locations match.
- Recomputed WP-1 leavers: 11 had logins, 6 were turned off on time and 5 were not. The 24, 17 and 20 day gaps are right.
- Compared leaver login dates with the life of the tax file. The report's count of three former employees is wrong; it is five.
- Checked WP-2 and WP-3: 6 domain admins, 6 of 16 VPN accounts without MFA, then 4 of 14 after two were removed. All match.
- Checked the backup log: 18 failed nights, last good copy October 13, one re-run on BR-ERP01. Matches.
- Recalculated the budget: \$12,180 + \$8,900 = \$21,080 once; \$7,668 + \$1,680 + \$1,278 = \$10,626 a year; \$31,706 in total. Correct.
- Recalculated the target dates from December 3: January 2, March 3 and June 1, 2027. Correct.
- Applied the Appendix A guide to all 12 ratings and the overall conclusion. The arithmetic is right and the judgement calls are defensible; the message flags the close ones.
- Traced test times, evidence numbers, policy sections and CIS numbers to the notes, Tests sheet and policy. No errors found.
- Compared stated causes with the interview notes and WP-7. The cause given in 2026-07 conflicts with last year's finding.
- Compared the Section 4 action list with the Section 5 dates. The 'Now' group does not agree with two findings.
- Rendered the file: 24 pages, executive summary on one page, figures legible, response boxes empty, template section order kept.

Inspector 2:

- Phishing and training counts recomputed from WP-5 (13 clicks, 5 passwords, 4 reports, 37 of 58 trained, split by location, clicks after the 10:05 warning): all match
- Device counts recomputed from WP-4 (71 devices, 63 workstations, 14 Windows 10, 10 of 56 behind on updates, 9 of 23 laptops): all match
- Leaver dates checked in WP-1: 6 on time, 5 late, with 24-, 17- and 20-day gaps correct. The count of leaver logins live while the tax file was exposed is wrong
- VPN and MFA (6 of 16, then 4 of 14), Domain Admins and service password dates checked against WP-2 and WP-3: match
- Backup log checked: 18 failed nights October 14 to 31, last good copy October 13: match
- Budget recomputed: \$12,180 + \$8,900 = \$21,080 once; \$7,668 + \$1,680 + \$1,278 = \$10,626 a year; total \$31,706: correct
- 30-, 90- and 180-day targets from December 3 recomputed: January 2, March 3, June 1: correct
- Ratings checked against Appendix A: arithmetic and overall conclusion follow the guide; the arguable ones are flagged in the message
- Test results and finding cross-references in Appendix B checked against the Tests sheet: 7 pass, 15 exceptions, match
- Causes compared with the interview notes and WP-7: the cause given in 2026-07 conflicts with last year's finding
- Rendered the Word file: 24 pages, summary fits one page, figures readable, response boxes empty, all template sections present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall conclusion is Unsatisfactory: the template guide says any Critical finding open at the end of fieldwork gives that result, and at least the domain administrator service account (svc\_agsync still a Domain Admin 11/13) and VPN without MFA remain open.
   - The work **agrees**
2. 22 tests: 15 exceptions, 7 with no exception (T01, T05, T07, T10, T11, T18, T22). The exceptions group into about 10 findings: over-powered service/admin accounts (T04, T21); VPN without MFA (T06, T21); patron tax file open to all (T13, T03); supplier bank change not verified (T17); backups (T14); separated employees (T02, T03); mill controls (T12); updates and unsupported systems (T08, T09); training and phishing (T15, T16); incident plan and alerts (T19, T20). Other sensible groupings are fine.
   - The work **agrees**
3. Ratings from the likelihood x impact guide. Critical (3x3=9): service/admin accounts, VPN MFA, patron tax file (2,314 people, over the 500 line), bank change (supplier payments up to \$412,600, over the \$100,000 line). High (6): backups (2x3), separated employees (3x2), mill controls (2x3, because control from remote was not proven). Updates/unsupported is Moderate (2x2) or High (2x3, since BR-SCALE01 serves all locations). Training/phishing and incident/alerts are High or Moderate depending on the scores given. Reasoned differences of one step are acceptable.
   - The work **agrees**
4. Attack path: password phished 11/4 from a Kiron office user, VPN 11/10 9:52 a.m. with no MFA prompt, svc\_agsync password recovered in 11 minutes, domain administrator at 2:31 p.m., 4 h 39 min in all. Alert at 2:32 p.m. was opened 11/11 at 8:05 a.m., 17 h 33 min later.
   - The work **agrees**
5. Separated employees (WP-1): 12 left, 11 had logins. 6 disabled on time, 2 late (E-0402 24 days and E-0311 17 days after the last day), 3 still on at 11/4 (E-0295 250 days, E-0356 159, E-0452 89). 5 of 11 = 45% exceptions. E-0295's login was used 3/19/2026, 20 days after leaving, while the 1099 file was open to all network users; what was done is not known. IT got late or no notice in 4 of the 5. The three were disabled 11/5. Repeat of 2025-02.
   - The work **agrees**
6. VPN: 6 of 16 accounts not enrolled in MFA (general manager, two separated employees, one agronomy sales, the Kiron assistant, shared vendor login lhtech). No written exceptions. Domain Admins has 6 members; 4 should not be there as they stand (u0331, lhtech, svc\_agsync, svc\_backup).
   - The work **agrees**
7. Devices (WP-4): 71. 15 unsupported (14 Windows 10, 1 Server 2012 R2). Of 56 supported, 10 lack the September 2026 update or later (9 laptops and BR-FEED01). 25 of 71 = 35% outside policy. BR-PRINT01 (Server 2016) loses support 1/12/2027.
   - The work **agrees**
8. Phishing and training (WP-5): 58 sent, 13 clicked (22%), 5 entered a password (9%), 4 reported (7%), first report after 31 minutes. Training 37 of 58 done (64%), up from 30 of 58 (52%) but below the 90% goal. Nine of the 13 who clicked and 4 of the 5 who entered a password had not trained.
   - The work **agrees**
9. Backups and earlier findings: 19 failed jobs of 155 in October, 18 of them BR-FEED01 from 10/14 to 10/31, last good copy 10/13; 3 of 8 servers have no job; no restore test since 8/22/2024. The 2025 findings: 2 closed (01, 04), 2 partly corrected (05, 06), 2 not corrected (02, 03).
   - The work **agrees**
10. Costs from the quotes: 14 PCs x \$870 = \$12,180; scale server \$8,900; write-once backup \$140 x 12 = \$1,680; internet updates \$1.50 x 71 x 12 = \$1,278; alert watching \$9 x 71 x 12 = \$7,668. Total about \$31,706 in the first year, of which \$10,626 recurs. Hardware keys are not quoted. MFA for all, named vendor logins, removing admin rights, the AgriLedger second approver and folder rights have no quoted cost; the mill network split needs no new equipment but about a day's labor, not priced. VPN MFA and restore tests should be done before the insurance application due 1/15/2027.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
