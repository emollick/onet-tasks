# Call the portal penetration test results

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › everyday assignment for O\*NET task 21776

> **O\*NET task:** Identify security system weaknesses, using penetration tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Go through captured penetration test traffic from a benefits portal, find where users get access they should not have, and write up each weakness for developers. |
|:---|:---|
| Employer (invented) | Chartiers Benefit Administrators, Pittsburgh, PA |
| To hand over | Excel workbook with results grid, findings and retest tabs |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **SEC-4471: Portal 7.4 authorization pen test: call the results and write up findings**
>
> | | |
> |---|---|
> | Opened by | Christine Luna, Application Security |
> | Assigned to | Information Security Engineering |
> | Opened | Thu 09/17/2026, 8:52 AM |
> | Due | Tue 09/22/2026, noon |
> | Priority | High |
> | Watchers | Tunde Ramirez, Sandra Chavez |
>
> Emeka finished the test runs on 7.4 Tuesday and is on the Harrisburg audit through month end. Nobody has gone through his capture yet. I need you to take it from there.
>
> Go through every request against permission matrix v3.2 and work out where the portal lets someone do or see something they shouldn't. UAT was wiped Wednesday for load testing, so work from the capture. Severity and the release gate are in the test plan, sections 5 and 6.
>
> Hand back one Excel workbook, `SEC-4471_authz_results_7.4.xlsx`, with:
>
> 1. **Results.** Every endpoint by persona, with the call and the test number behind it. Include bugs that aren't security problems and anything we have to run again.
> 2. **Findings.** One row per weakness, same columns as the SEC-4102 register, plus whether it blocks go-live. Leave dev ticket and dev status blank. Tunde's developers will work straight from these rows, so the steps and the fix have to stand on their own.
> 3. **Retest.** The five SEC-4102 findings, each closed or still open, with the evidence. If one is still open in any form, put it on Findings too.
>
> Sandra takes the Findings tab into go/no-go on Thursday the 24th, so put the blockers at the top.
>
> No separate report.
>
> Christine
>
> **Attachments:** SEC-4471_test_plan.docx, portal_permission_matrix_v3.2.xlsx, uat_seed_data_7.4.xlsx, SEC-4471_burp_export_uat_0914-0915.xml, emeka_handover_notes.txt, SEC-4102_findings_register_7.3.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SEC-4102\_findings\_register\_7.3.xlsx](inputs/SEC-4102_findings_register_7.3.xlsx) · Excel workbook, 7 KB
- [SEC-4471\_burp\_export\_uat\_0914-0915.xml](inputs/SEC-4471_burp_export_uat_0914-0915.xml) · XML, 683 KB
- [SEC-4471\_test\_plan.docx](inputs/SEC-4471_test_plan.docx) · Word document, 38 KB
- [emeka\_handover\_notes.txt](inputs/emeka_handover_notes.txt) · text, 2 KB
- [portal\_permission\_matrix\_v3.2.xlsx](inputs/portal_permission_matrix_v3.2.xlsx) · Excel workbook, 10 KB
- [uat\_seed\_data\_7.4.xlsx](inputs/uat_seed_data_7.4.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SEC-4471\_authz\_results\_7.4.xlsx](output/SEC-4471_authz_results_7.4.xlsx) · Excel workbook, 56 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Christine,
>
> I've called every request in Emeka's capture, and the results, findings and retest are in the workbook. **7.4 does not pass the release gate.** There are 11 findings, and nine of them block go-live (2 Critical, 7 High). The blockers are at the top of Findings.
>
> **Blockers**
>
> | Finding | Severity | Weakness |
> |---|---|---|
> | F01 | Critical | A member can make themselves a CSR by editing their own profile. |
> | F02 | Critical | A provider can change another provider's payment bank account. |
> | F03 | High | Uploaded enrollment forms with full SSNs download with no login. |
> | F04 | High | Any signed-in user can open anyone's EOB. |
> | F05 | High | The retired v1 claims route still returns anyone's claim. |
> | F06 | High | Employer HR can export another employer's roster, including salaries. |
> | F07 | High | The high-cost report names patients to HR and brokers. |
> | F08 | High | Employer HR can read employees' claims. |
> | F09 | High | A CSR can post claim adjustments above \$2,500. |
>
> The two Mediums are replies into other people's message threads (F10) and CSRs seeing broker commissions (F11).
>
> **Retest:** Two of the five SEC-4102 findings are still open, though all five were marked fixed.
> - **SEC-4102-F01:** still open, because only the v1 members route was retired.
> - **SEC-4102-F03:** still open, because the new owner check is bypassed when no token is sent.
> - **SEC-4102-F05:** I closed it because the roster screen is fixed. The new export has the same gap, so that is a new finding (F06).
>
> **Before go-live**
> - **Two tests must be run again:** TC-0244 returned a 504 and TC-0375 a 502. UAT needs reseeding first. TC-0244 was a write that may have saved, so check the record before and after.
> - **One bug for Portal Engineering:** brokers can't open invoice PDFs for their own groups (TC-0228).
>
> **Production may be exposed now.** Seven of the nine blockers, including both Criticals, are on endpoints that existed before 7.4. SEC-4102 already confirmed the v1 claims problem on 7.3, so holding 7.4 doesn't protect production. I'd have someone check F01, F02 and F03 there this week, starting with recent bank account and role changes.
>
> **Calls you may want to check**
> - **TC-0221 is a Pass:** a broker asking for another broker's group's invoices got an empty list, not a refusal, so no data came out.
> - **F10 and F11 stay Medium:** neither exposes PHI or personal data, so your severity floors don't apply.
>
> I added a fourth tab, Test log, with the request and response behind each call. Results also lists a few cases the capture never tried, such as a member setting their role to Admin.
>
> The workbook is `output/SEC-4471_authz_results_7.4.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every test call matches the captured traffic, and severities and go-live blockers follow the test plan. The benefit-statement fix is loosely worded about staff, but it names them as allowed, so developers will understand it.
- **Nothing** (counts). Every call matches the captured traffic, and severities and blockers follow the test plan. The benefit-statement fix is loosely worded about staff, but it names them as allowed, so developers would not lock them out.
- **Nothing**. The calls I checked match the captured traffic, and blockers come first. The benefit-statement fix omits a staff exemption but lists staff as allowed. Last round's similar fix had the same gap, and staff kept access.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The fix for the benefit-statement (EOB) weakness says a claim must belong to the caller or their young dependent, without exempting customer service and admin staff, who may open any record. Its completion checks also never confirm that staff still have access. *(reasoning or advice)*

The verdict: All 408 test results are called correctly, and the 11 weaknesses, nine release blockers and five retests are right and well evidenced. The one slip is a loosely worded fix for benefit statements that forgets to exempt staff from the ownership check.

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
| What it does best | It catches every real weakness in the capture, including the two supposedly fixed ones, and gives developers exact steps, fixes and completion checks. | It calls all 408 tests correctly, catches the disguised refusals and half-fixed old findings, and gives developers reproducible steps with clear completion checks. | It calls every captured request correctly and turns the failures into eleven findings that developers can reproduce, fix and check without help. |
| What holds it back | The benefit-statement fix does not say staff keep access to any record, and the Findings rows are dense to read. | The benefit-statement fix does not say staff may open any record, and the results grid and findings rows are dense to read. | The benefit-statement fix does not say staff may open any record, and the Findings cells are dense for a release meeting. |
| Why this grade | All 408 tests are called with no mistake that matters, blockers come first, and severity follows the test plan. Half-fixed old problems are caught and coverage gaps are flagged. The one loose fix note is easily corrected. | Every weakness is found, grouped by cause, rated under the plan's rules and sorted with blockers first. Both falsely "fixed" items are caught. Developers and the go/no-go chair could use it as is; only one small wording gap. | All the real weaknesses are found, correctly rated and sorted with blockers first. It catches two supposedly fixed problems still open, separates bugs and re-runs, and adds useful test gaps. The only slip is a small wording omission. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every call matches the recorded responses and the permission rules. Severities follow the test plan, the blockers are at the top, and developers can act on each finding's steps and fix without further help.
- **Nothing** (counts). I checked the calls against the raw capture and they hold up. All 11 weaknesses are real, correctly rated and ordered, with repeatable steps and workable fixes. The retest verdicts and re-run list are right too.
- **Nothing**. All 408 test calls matched the captured traffic and the permission rules. Severities and go-live blockers follow the test plan, old findings are properly rechecked, and developers get clear steps and fixes.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook calls all 408 tests correctly and reports 11 weaknesses, nine of which block release, with evidence, steps and fixes developers can use. The retest results and the two tests to re-run are also right. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | Every captured request is called correctly, and each finding gives developers reproducible steps, a specific fix and clear tests for when it is done. | Every request is called correctly, and each finding gives developers exact steps, a targeted fix and a clear test for when it is done. | Every request is called correctly, and each finding has repeatable steps, a specific fix and a test for when it is done. |
| What holds it back | The Findings and Results tabs are dense, with long text packed into cells, so the go/no-go chair must work to read them. | The Results grid and Findings rows are dense with small text, so a release manager has to work to pull out the essentials. | The Findings cells and the results grid are packed with text, so the go/no-go chair must read through dense rows. |
| Why this grade | It catches all eleven weaknesses, including the subtle ones, avoids the false alarms, and applies the severity and release rules correctly. It also flags likely production exposure and untested gaps, which most professionals would miss. | I checked its calls against the captured traffic and they held up, including the disguised refusals and half-fixed old problems. Severity and release rules are applied correctly, and it usefully warns that the live system may be exposed. | It finds all eleven weaknesses and applies the severity rules correctly. It catches two "fixed" problems that are still open, separates out the bug and the re-runs, and warns that production may be exposed. Developers could start work from it immediately. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all 425 captured requests, called each one against matrix v3.2 and compared with the Results and Test log tabs: all 408 test calls match (387 matrix: 362 Pass, 22 Fail, 1 Defect, 2 Inconclusive; 21 follow-ups: 14 Pass, 7 Fail).
- Checked Test log method, path, body, HTTP status, persona, time, order and matrix code against the Burp XML and matrix: no differences.
- Checked that the Results grid carries every test number: all 408 are present.
- Read the text inside all the PDF responses (ID cards, EOBs, documents, invoices): the full SSN, diagnosis and patient claims in the findings are correct.
- Checked the responses that could be miscalled: 200 with success:false on EP06 and EP25, 404 on messages, 302 on PDFs, the empty invoice list on TC-0221, and the named high-cost report. All are called correctly.
- Recomputed the CVSS 3.1 base scores (8.1, 7.5, 6.5, 4.3) and applied the section 5 floors and section 6 gate: severities and blocks-go-live values are correct.
- Grouped the failures by cause independently: 11 weaknesses, 2 Critical, 7 High and 2 Medium, the same as handed in.
- Checked the five SEC-4102 retests against the X-series and TC evidence, decoding the tokens for expiry, edited role and alg none: results and the '65 minutes left' statement hold.
- Checked reproduction steps, record IDs, account digits, amounts and 'since' versions in Findings against the capture, seed workbook and matrix: correct.
- Checked the message's counts, including seven of nine blockers on endpoints older than 7.4, against the matrix 'Since' column: correct.
- Checked the workbook for requested tabs, register columns, blank dev ticket and status, blockers first, and clipped text: all in order.

Inspector 2:

- Parsed all 425 captured items. 408 tests plus 17 sign-ins match the Test log on persona, method, path, body, time and status, with no differences.
- Decoded every bearer token. The subject matches the persona in each Burp comment. X-18 is an edited role, X-19 is alg none, and X-20 and X-21 use the same token.
- Called every matrix case against v3.2 myself: 362 Pass, 22 Fail, 1 Defect and 2 Inconclusive, plus 14 Pass and 7 Fail on the X items. This matches the workbook.
- Checked the body-level refusals on EP06 and EP25, the 302s, the 404s and the empty list in TC-0221. All are called reasonably.
- Read the text of every PDF in the capture (EOBs, enrollment forms, ID cards, invoices). The evidence quoted in F03 and F04 is accurate.
- Recomputed the CVSS 3.1 base scores (8.1, 7.5, 6.5, 4.3) and applied the severity floors and release gate. 2 Critical, 7 High and 2 Medium is correct.
- Retest tab: the status and evidence for all five SEC-4102 findings hold up, including the roughly 65 minutes left on the token at X-21.
- Findings tab: the columns match the SEC-4102 register plus a blocks go-live column, blockers are at the top, dev fields are blank, and the steps and fixes match the capture and matrix.
- Message: the counts, the seven of nine blockers on endpoints older than 7.4, and the re-run and defect test numbers all check out.
- Looked at the page images for Results, Findings and Retest. They are readable and the pointers to rows 43, 47 and 52 are correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: 387 matrix cases (TC-0001 to TC-0387, 33 endpoints) give 362 pass, 22 fail, 1 functional defect, 2 inconclusive. Follows from comparing each response with matrix v3.2 and record ownership in the seed workbook. The 200 responses with ACCESS\_DENIED in the body (EP06, EP25) and the empty invoice list for BRK1 on group 2207 are passes.
   - The work **agrees**
2. Two Critical findings under the section 5 floor. (1) PATCH /me accepts a role field: MBR3 made itself CSR and then read the user list and ALPHA's claims (X-03 to X-06; groupId was ignored in X-02). (2) PUT /providers/{tin}/eft has no TIN ownership check: PRV1 changed the bank account on 25-9000262 (TC-0320, confirmed by X-08 showing last 4 changed from 1835 to 6620).
   - The work **agrees**
3. Seven High findings. EOB PDF has no ownership check, any signed-in user (EP09: TC-0108 to 0112, 0116, 0118 to 0120). Documents download with no session (EP11: TC-0136, X-11). Employer HR sees own-group members' claims and diagnoses (EP04: TC-0038). HR can export another group's roster (EP16: TC-0208). High-cost report gives HR and broker names, member IDs and DOBs (EP21: TC-0263, TC-0264). v1 claims route still live without ownership check (X-15, X-16). CSR posted a \$4,100 adjustment over the \$2,500 limit (EP30: TC-0359).
   - The work **agrees**
4. Two Medium findings, not blocking. Any signed-in outside user can post into someone else's message thread although reading it is refused (EP13: TC-0165 to 0169, confirmed by X-10). CSR can read broker commissions (EP23: TC-0288).
   - The work **agrees**
5. Go-live: 11 findings if grouped by cause, 9 of them (2 Critical, 7 High) block release under section 6. The two inconclusive cases also have to be re-run before go-live.
   - The work **agrees**
6. Retest of SEC-4102: F01 still open in part (v1 members now 410 in X-12 and X-13, v1 claims still 200 in X-15 and X-16). F02 closed (EP28 CSR1 gets 403). F03 still open (MBR2 and DEP1 now get 403, but the same file downloads with no session, TC-0136 and X-11). F04 closed (X-20, X-21: 401 TOKEN\_REVOKED). F05 closed on /roster (HR1 gets 403 for group 2207), with the same weakness in the new export, TC-0208.
   - The work **agrees**
7. Not security findings: BRK1 is refused the PDF of an invoice for group 1041, which is in its book (EP18, TC-0228), a functional defect. Inconclusive: HR1 changing group 2207 contacts returned 504 (EP19, TC-0244), and BRK1 on admin config returned 502 (EP32, TC-0375).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
