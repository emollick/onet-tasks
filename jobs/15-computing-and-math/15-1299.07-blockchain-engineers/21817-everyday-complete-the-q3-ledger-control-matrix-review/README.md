# Complete the Q3 ledger control matrix review

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21817

> **O\*NET task:** Evaluate blockchain processes or risks based on security assessments or control matrix reviews.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test 23 controls on a dairy cooperative's blockchain ledger against quarter-end evidence, rescore eight risks, and write up the findings for the risk committee. |
|:---|:---|
| Employer (invented) | Henderson Bay Dairy Cooperative, Inc., Watertown, NY |
| To hand over | Completed risk and control matrix (Excel workbook) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **25 minutes**, so 97.7% of a person's time is saved (three judges: 25 minutes, 25 minutes, 35 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 28 minutes; Muse Ember: 50 minutes |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **HENDERSON BAY DAIRY COOPERATIVE, INC.**  
> **MEMORANDUM**
>
> **To:** Blockchain Engineer, IT Risk & Compliance  
> **From:** Elizabeth Gray, Director, IT Risk & Compliance (egray@hendersonbaydairy.com)  
> **Cc:** Debra Bryant, Internal Audit  
> **Date:** October 6, 2026  
> **Subject:** MilkTrail ledger, Q3 control matrix review
>
> Complete the Q3 2026 risk and control matrix for the MilkTrail ledger. It goes to the IT Risk Committee on October 20, and Debra's team will reperform a selection of your tests.
>
> Work in the attached `MT-RCM_2026-Q3.xlsx`. The evidence is the quarter-end position at September 30: both channel configurations, the committed chaincode definitions, the CA certificate register, the Q3 change log, the operations evidence workbook, and the August security assessment, SA-2026-117.
>
> I require the following.
>
> 1. **Controls.** Test all 23 controls against the criteria as written. Fill in every shaded column. Each observation must name the items that failed and where you saw them, so that Debra can find them without asking you.
> 2. **Risks.** Residual scores for all eight risks under the Method tab, with a treatment note for anything above appetite.
> 3. **Findings.** Decide the three findings open from Q2. Write up the new ones in full. If the files show what happened but not why, say so in the root cause column. Do not guess.
> 4. **Summary.** The Committee sees only this page. Keep it to one landscape page when printed, and write the overall statement for directors who do not know Fabric.
>
> Do not change the control wording, criteria, inherent scores or Q2 entries. If you disagree with a criterion, test it as written and put your view in the observations.
>
> A change ticket marked closed is not evidence that the fix is in place. Check the exports.
>
> Date the matrix October 14, 2026 and return it to me that day as `MT-RCM_2026-Q3_completed.xlsx`. I need the workbook only, with no covering report.
>
> E. Gray

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MT-RCM\_2026-Q3.xlsx](inputs/MT-RCM_2026-Q3.xlsx) · Excel workbook, 21 KB
- [SA-2026-117\_assessment\_report.pdf](inputs/SA-2026-117_assessment_report.pdf) · PDF, 10 KB
- [ca\_certificates\_20260930.csv](inputs/ca_certificates_20260930.csv) · CSV table, 17 KB
- [change\_log\_2026-Q3.csv](inputs/change_log_2026-Q3.csv) · CSV table, 6 KB
- [config\_coldchain\_20260930.json](inputs/config_coldchain_20260930.json) · JSON data, 73 KB
- [config\_lottrace\_20260930.json](inputs/config_lottrace_20260930.json) · JSON data, 87 KB
- [lifecycle\_committed\_20260930.txt](inputs/lifecycle_committed_20260930.txt) · text, 9 KB
- [operations\_evidence\_2026-Q3.xlsx](inputs/operations_evidence_2026-Q3.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MT-RCM\_2026-Q3\_completed.xlsx](output/MT-RCM_2026-Q3_completed.xlsx) · Excel workbook, 33 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Elizabeth,
>
> The completed Q3 matrix is in `output/MT-RCM_2026-Q3_completed.xlsx`, dated October 14, 2026.
>
> **Results**
>
> | | Q2 | Q3 |
> |---|---|---|
> | Effective | 18 | 9 |
> | Needs improvement | 1 | 7 |
> | Ineffective | 2 | 6 |
> | Not operated | 2 | 1 |
>
> Five risks are above appetite. R1, R2, R4 and R8 are Critical, and R3 is High. R5 improved from High to Moderate.
>
> **Tickets closed while the fault remains on coldchain**
> - **Endorsement:** one organization can still endorse temperature and gauge records alone. Your exception EX-2026-05 expired August 31, and nobody raised the revert.
> - **LBH revocation list:** SA-03 is marked remediated, but only lottrace was updated. The retired LBH gateway certificate is still accepted on coldchain.
> - **orderer4:** its new certificate was loaded on lottrace only. Coldchain has run on four of five orderers since August 22, so losing Watertown would stop it.
>
> **Act before the Committee meets**
> - Contractor identity c88213 should have been revoked by September 18 and was still active at September 30.
> - orderer2's certificate expires November 2 with no renewal ticket. Fix orderer4 first.
>
> **Findings:** F-26-04 and F-26-06 are closed on evidence. F-26-03 is carried forward as overdue. I raised ten new ones, F-26-07 to F-26-16. Where the files do not show why something happened, the root cause column says so.
>
> **For you to decide or supply**
> 1. Do you agree with my reading of CFG-04? I counted orderer4 as not a working consenter on coldchain, because the node inventory shows it as a follower. Counting configuration entries alone would make CFG-04 Effective and R4 10 High, still above appetite.
> 2. Do you approve October 30 as the new date for F-26-03? I put it in the comment and left the original date unchanged.
> 3. Who signs as Reviewer? I left the name blank, along with your acceptance date.
> 4. Can Stephanie Hicks supply the weekly reconcile records that EX-2026-03 requires? They are not in the files.
>
> **Limits**
> - I did not test individual ledger transactions, so I cannot say whether any false records were entered. The new findings require that check.
> - Configuration signatures were read from the change log, because the exports do not include the signed updates.
>
> The new owners and target dates are my proposals and have not been agreed with the people named.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 3 | 1 |
| Without it | 21 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The testing is thorough and easy to trace. But one control was failed on the author's own stricter test, against a clear instruction, so the only page directors see gives a wrong risk score and wrong totals.
  - Mark the site-loss control (CFG-04) as passed under its written test, keep the objection as a note, and correct the linked finding's rating and the risk note. (15 minutes)
  - Correct the Committee page wording to ten controls working and three critical risks, and check the ordering risk now shows 10, High and improved. (5 minutes)
  - Enter the reviewer's name in the empty box on the Committee page. (1 minute)
- **21 minutes** (counts). The testing is thorough and traceable, but one control was failed on the author's own stricter rule, against a clear instruction. That puts a wrong score and wrong counts on the only page the Committee sees.
  - Change the site-loss control to a pass as the request requires, keep the concern as a note, and correct the linked finding, its rating and the ordering-risk note. (15 minutes)
  - Correct the Committee page wording to ten controls working and three critical risks, and check the ordering risk now shows 10, High and improved. (5 minutes)
  - Enter the reviewer's name in the empty box on the Committee page. (1 minute)
- **26 minutes**. The testing is thorough and traceable, but one control was failed on the author's own stricter test, against a direct instruction. That gives directors a wrong risk score and wrong totals. The correction is short.
  - Change the site-loss control (CFG-04) to a pass, as the written test requires, and keep the warning about the idle fourth server as a comment only. (10 minutes)
  - Correct the Committee page: ten controls working, three critical risks, and ordering risk down to 10, High. Check the recalculated figures and reword the statement to match. (8 minutes)
  - Bring the ordering-server finding (F-26-08) and the risk treatment note into line: remove the failed-control link and lower the rating from High to Medium. (7 minutes)
  - Add the reviewer's name beside the date already entered on the Committee page. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. The control on losing one site (CFG-04) is failed using the author's own stricter test. Both ledgers list five ordering servers with no more than two at any site, so it passes as written. The brief wanted disagreement put in the notes only. *(reasoning or advice)*
2. Because of that, the Committee page overstates the ordering-service risk as 15, Critical and unchanged. It should be 10, High and improved. The page should also show ten controls working, not nine, and three critical risks, not four. *(fact or figure)*

Slips that would do no harm:

1. On the Committee page the Reviewer box is empty although the date beside it is filled in, and nothing says the name is still to be added. *(missing)*

The verdict: Thorough, traceable testing: 22 of 23 control results are right and the findings are specific and honest about unknown causes. One control was failed against a stricter test than the one written, so the Committee page overstates the ordering-service risk.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Tests all 23 controls against the raw exports and names each failed item with its location, catching fixes closed on only one ledger. | It traces each failure to a named item, serial number and file row, and catches repairs marked closed that fixed only one ledger. | Traces nearly every failed item to its exact record, catching repairs marked complete that fixed only one of the two ledgers. |
| What holds it back | It fails the site-loss control on the author's own stricter test, so the Committee page overstates the ordering risk and the critical count. | It fails the site-loss control on the author's own stricter test, so the Committee page overstates the ordering risk as Critical. | Fails the site-loss control on the author's own stricter test, against instructions, so the Committee page overstates the ordering risk and miscounts results. |
| Why this grade | Thorough, traceable testing with sound findings and a plain summary. One control was marked against instructions, which distorts a headline risk, but the author disclosed the choice and its effect, so it is quick to correct. | Twenty-two of 23 controls hold up, with evidence an auditor can follow and well-written findings. One control was marked against instructions, which skews the Committee page, but the author says so openly and correcting it is quick. | Testing is thorough, traceable and honest about unknown causes. One control was judged against instructions, distorting one headline risk and the counts, but the note discloses this and gives the alternative result, so correction is quick. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The testing is thorough and traceable, but one control was failed against the instruction to test as written. That puts wrong totals and a wrong critical rating on the only page directors see. Both corrections are short.
  - Mark the site-loss test (CFG-04) as passed, move the concern to observations, and correct the linked finding, ordering-risk note and the Committee page's counts and wording. (20 minutes)
  - Reword the directors' statement so the three problems read as the most serious of 11 open findings, and the hauler pickup rule change reads as unresolved. (5 minutes)
- **25 minutes** (counts). The testing is thorough and traceable, but one control was failed on the author's own reading despite instructions to test as written. That puts wrong totals before the Committee, and the directors' statement understates what remains open.
  - Mark the site-loss control (CFG-04) as passed, as its written test requires, keep the concern as an observation, and correct the linked finding, its rating and the ordering-risk note. (15 minutes)
  - Correct the Committee page to 10 effective controls, 5 ineffective and three critical risks, with ordering risk at 10 High, including the figures typed into the directors' statement. (5 minutes)
  - Reword "Three problems are still open" so directors know these are the most serious of 11 open findings, and that the unapproved hauler pickup rule change is also unresolved. (5 minutes)
- **35 minutes**. The testing is thorough and easy to trace. But one test was not judged as written, despite a clear instruction, so the only page the Committee sees shows wrong totals, and its statement understates what remains open.
  - Pass the site-loss test (CFG-04) as its wording requires, keep the concern as an observation, and correct the linked finding, ordering risk notes, and Committee page counts and wording. (25 minutes)
  - Reword the directors' statement so the three problems read as the most serious of 11 open findings, and the unapproved pickup rule change reads as unresolved, within 150 words. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The test that losing one site cannot stop ordering (CFG-04) is failed using the author's own reading. The request said to test criteria as written. Five servers are configured and no site has three, so it passes; the concern belonged in the observations. *(reasoning or advice)*
2. Because of that, the Committee page overstates the results. It shows 9 controls effective, 6 ineffective and four critical risks, with ordering risk R4 at 15 Critical. It should show 10, 5 and three, with R4 improved to 10 High. *(fact or figure)*
3. The directors' statement says "Three problems are still open", but the findings log has 11 open. The unapproved change to the hauler pickup rule is also unresolved, yet it reads as past. It should say these are the most serious, or give the count. *(fact or figure)*

Slips that would do no harm:

1. Finding F-26-10 says a former employee's certificate stayed usable for six business days past the limit. The ledgers kept accepting it until the revocation list was published on 9 September, so it was seven. *(fact or figure)*

The verdict: The testing is thorough and traceable, and it catches the faults hidden behind closed tickets. But one control was failed on the author's own reading, which overstates the ordering risk on the Committee page, and directors are told only three problems remain open.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It checks the exports instead of trusting closed tickets, catching half-finished repairs and an unrecorded rule change, with exact references Internal Audit can follow. | It checks every export closely and catches repairs marked closed that fixed only one ledger, citing exact serials, rows and sequence numbers. | It checks every ticket against the actual exports, catches repairs made on only one ledger, and cites exact serials, rows and sequences for reperformance. |
| What holds it back | It fails the site-loss control on the author's own reading, against instructions, so the Committee page shows one critical risk too many. | It fails CFG-04 on the author's own reading, against instructions, so the Committee page overstates ineffective controls and critical risks. | It fails CFG-04 on the author's own reading, against a direct instruction, so the Committee page overstates ineffective controls and critical risks. |
| Why this grade | All 23 controls are tested, with traceable evidence and practical findings. One control was judged against instructions, which distorts the Committee page. The author openly says so and gives the alternative result, so correcting it is quick. | Nearly all 23 tests are right, traceable and well explained, including the hidden faults. One control was failed against instructions, which skews the directors' page, but the author openly flagged it and it is quick to correct. | Thorough, traceable testing that finds the real faults. One control was scored against instructions, which distorts the Committee page, but the author disclosed it, gave the alternative score, and correcting it is quick. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every input cell with the submission: no control wording, criteria, inherent scores or Q2 entries were changed, and all shaded columns are filled
- Recomputed all 23 populations and exception counts from the configs, lifecycle export, CA register, change log and operations workbook: all match (9 Effective, 7 Needs improvement, 6 Ineffective, 1 Not operated)
- Decoded all consenter TLS certificates: only orderer4 on coldchain is wrong (0febe0a2, expired 29 Aug), as stated
- Decoded all revocation lists: population is 17 + 15 = 32, and only lbh-dispatch-legacy on coldchain is missing, as stated
- Certificate expiry: 42 in the population. orderer2 TLS has 33 days left and the two peer1.lbh certificates have 40 days, none with a ticket. The peer0.eng certificates are covered by CHG0048343. All correct
- Business-day counts for the nine deprovisioned identities, allowing for the holidays: c88213 and u106254 fail, correct
- Change tests: 7 chaincode increments, 10 config increments and 24 closed records. The exceptions named are correct
- Snapshots, restore tests, 13 High alerts, node versions, collections and SA-2026-117 due dates: all correct, and row and cell references are right
- Risk formulas, bands, finding ratings and target-date limits follow the Method tab
- Rendered the workbook: Summary fits one landscape page, the statement is 149 words, and no cut-off text was seen on the Summary and Findings pages viewed at full size
- Checked message.md against the workbook: the figures and claims agree

Inspector 2:

- Decoded both channel configurations: policies, mod\_policy, batch values, capabilities, consenter certificates and revocation lists. CFG-01, 02, 05, 06 and IAM-05 (lottrace 17, coldchain 15, one missing) agree.
- Recomputed IAM-01 to IAM-04 from the CA register. Populations 12, 17, 42 and 9, exceptions 1, 0, 3 and 2, and the business-day counts all agree.
- Checked all 26 change records and the 7 sequence increments. CHG-01 (2 of 7), CHG-02 (0 of 10), CHG-03 (1 of 24) and CHG-04 (none) agree.
- Read the encoded chaincode policies and collection members against the printed policies and the Baselines tab. CFG-03, PRV-01 and PRV-02 agree.
- Checked snapshots, restore tests, nodes and alerts. OPS-01 (2 of 26), OPS-02, OPS-03 (1 of 15), OPS-04 and MON-01 (13 alerts, longest 26 minutes) agree, and the cell references cited are right.
- Recalculated the VUL-01 due dates (13 Sep, 12 Nov, 10 Feb) and tested SA-01 to SA-03 against the exports. 2 of 3 failed, as stated.
- Traced the residual score, band, change and count formulas. All eight risks and the 9/7/6/1 split follow the Method tab, with no formula errors.
- CFG-04 depends on counting orderer4 (shown as follower) as not a working consenter. The choice is supportable and is disclosed with its effect on the score.
- Compared the workbook with the original. No control wording, criteria, inherent scores or Q2 entries were changed.
- Checked the Summary. It prints on one landscape page, the statement is 149 words, and I saw no cut-off text on the pages viewed.
- Checked finding ratings and target dates against the Method limits. All are within them, and the prior-finding decisions are supported by the exports.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): 28 minutes**. The incorrect control result changes a reported risk rating and the Committee’s control counts. The dated review also lacks attribution.
  - Correct CFG-04 to pass as written, retain the operational concern in its notes, and update the related finding, risk score and Committee summary. (25 minutes)
  - Identify the reviewer on the Committee page or clearly mark the name as pending. (3 minutes)
- **Muse Ember (Meta): 50 minutes**. Most testing and findings are sound and need no rework, but as written the Committee would be told ordering risk is critical and unchanged when the correct score is high and improving, so those entries must be corrected first.
  - Correct CFG-04 on Controls to 0 exceptions and Effective, rewriting its observation to pass both channels as written and moving the working-consenter concern to a view note. (15 minutes)
  - Update F-26-08 and CFG-04's finding reference to remove CFG-04, and re-rate the finding Medium keeping its 23 October date. (10 minutes)
  - Update the R4 treatment note on Risks to remove CFG-04 from the condition for falling to 5, after checking its formula-driven 10 High score. (10 minutes)
  - Correct the Summary overall statement to ten of 23 controls working and three critical risks, verifying the R4 row and counts now show 10 High. (10 minutes)
  - Add the reviewer's name, or 'to be added', in the empty Reviewer box beside the 14 October 2026 date on Summary. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Control results: 10 Effective (CFG-01, CFG-04, CFG-06, IAM-02, CHG-02, OPS-02, OPS-04, MON-01, PRV-01, PRV-02), 7 Needs improvement (CFG-05, IAM-01, IAM-03, IAM-05, CHG-03, OPS-01, OPS-03), 5 Ineffective (CFG-02, CFG-03, IAM-04, CHG-01, VUL-01), 1 Not operated (CHG-04). Total 23.
   - The work **differs, and the work is wrong**: CFG-04 marked Ineffective; coldchain config lists five consenters, two at most per site, so it passes as written.
2. Endorsement: coldchain Application/Endorsement is still ANY and exception EX-2026-05 ended 31 Aug, so CFG-02 fails on 1 of 2 channels (50%). tempreading and gaugecal use that default, so CFG-03 fails on 2 of 7 definitions (28.6%). recall on lottrace uses the same reference but resolves to MAJORITY and passes. SA-02 was due 13 Sep and remains open.
   - The work **agrees**
3. Identity: IAM-01 1 of 12 (hbdc-ops-admin, 8.3%). IAM-02 0 of 17. IAM-03 3 of 42 (7.1%): orderer2 TLS expires 2 Nov, peer1.lbh enrollment and TLS expire 9 Nov, no tickets; peer0.eng passes on open ticket CHG0048343. IAM-04 2 of 9 (22.2%): u106254 revoked after 11 business days, c88213 still not revoked after 13. IAM-05 1 of 32 (3.1%): lbh-dispatch-legacy is missing from the LBHMSP revocation list on coldchain, which is still the 19 May list.
   - The work **agrees**
4. Consenters: CFG-05 1 of 10 (10.0%, Needs improvement). The coldchain entry for orderer4 holds the old TLS certificate, expired 29 Aug; CHG0048171 replaced it on lottrace only. orderer4 is a follower on coldchain, leaving 4 of 5 active consenters, and orderer2's certificate expiry on 2 Nov would leave only the quorum of 3.
   - The work **agrees**
5. Change: CHG-01 2 of 7 increments (28.6%): haulerevent sequence 5 has no change record (committed 24 Sep by hbdc-ops-admin, policy widened to any two of HBDC, LBH, ADL), and labresult sequence 6 was committed 11 Aug before UAT sign-off on 13 Aug (CHG0048127). CHG-02 0 of 10. CHG-03 1 of 24 (4.2%): CHG0048157 was approved and implemented by Sean James.
   - The work **agrees**
6. Operations and assessment: OPS-01 2 of 26 (7.7%): coldchain 23 Aug and lottrace 6 Sep. OPS-03 1 of 15 (6.7%): peer1.adl on 2.5.9; peer1.eng is covered by EX-2026-04 to 31 Oct. OPS-04 0 of 15, MON-01 0 of 13, PRV-01 0 of 4 with pdcHaulRates covered by EX-2026-03, PRV-02 0 of 4. VUL-01 2 of 3 High findings due 13 Sep (66.7%): SA-02 open, SA-03 closed on the ticket but fixed on lottrace only; SA-01 confirmed fixed.
   - The work **agrees**
7. Residual risk: R1 15 Critical, R2 16 Critical, R3 12 High, R4 10 High, R5 8 Moderate, R6 4 Low, R7 3 Low, R8 16 Critical. R1, R2, R3, R4 and R8 are above appetite. Against Q2: R1, R2, R3 and R8 are worse; R4 (from 15) and R5 (from 12) are better; R6 and R7 are unchanged.
   - The work **differs, and the work is wrong**: R4 shown as 15 Critical, unchanged; with CFG-04 Effective it is 10 High, an improvement. Other seven agree.
8. Findings: F-26-04 closes (orderer5 now at Canton; Watertown has 2 of 5) and F-26-06 closes (RT-2026-06 passed on 20 Aug). F-26-03 stays open, overdue since 31 Aug, and covers IAM-01. New findings by root cause start at F-26-07; the endorsement finding covers CFG-02, CFG-03 and VUL-01, and the LBH revocation list finding covers IAM-05 and VUL-01, both High. Latest target dates from 14 Oct: High 13 Nov 2026, Medium 12 Jan 2027, with earlier dates needed for the certificates expiring on 2 and 9 Nov.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
