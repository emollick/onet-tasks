# Run the June 340B contract pharmacy self-audit

[All jobs](../../../README.md) › [Management](../../README.md) › [Compliance Managers](../README.md) › everyday assignment for O\*NET task 15649

> **O\*NET task:** Monitor compliance systems to ensure their effectiveness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test 80 June pharmacy claims at a health center network against seven eligibility checks, rate each control, and request the corrections needed from the claims administrator. |
|:---|:---|
| Employer (invented) | Eastern Branch Health Centers, Washington, DC |
| To hand over | Completed self-audit workbook and correction request form (both Excel) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **5 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Elizabeth Contreras <econtreras@easternbranchhealth.org>  
> **To:** Adaeze Martinez <amartinez@easternbranchhealth.org>  
> **Cc:** Hassan Diaz <hdiaz@easternbranchhealth.org>  
> **Date:** Tuesday, July 7, 2026, 8:52 AM  
> **Subject:** FW: EBH June 340B sample
>
> Adaeze,
>
> Larchmont's June sample is in (Brian's note is below). Please run the June contract pharmacy self-audit under PH-340B-07 and send me two files by Tuesday, July 14:
>
> 1. The June self-audit workbook (.xlsx), all five tabs complete. This goes to the 340B Oversight Committee on July 23, so the Summary tab should tell Luis and Michael whether Larchmont's controls are working and, where they are not, why.
> 2. The LS-12 correction request (.xlsx), ready for me to send to Brian. Include the claim corrections and any set-up changes and look-back lists we need from them.
>
> Everything is in the June audit folder: the procedure, both blank forms, the Larchmont file, Vikram's EHR extract, Agnieszka's provider roster, yesterday's OPAIS print and the current Medicaid payer list. The May findings are already on tab 4 of the workbook. Please close those out, or carry them forward if they aren't done.
>
> Use your own name as preparer on both forms.
>
> Thanks,  
> Elizabeth
>
> ---
>
> **From:** Brian Papadakis <bpapadakis@larchmont340b.com>  
> **To:** Elizabeth Contreras  
> **Date:** Thursday, July 2, 2026, 4:05 PM  
> **Subject:** EBH June 340B sample
>
> Hi Elizabeth,
>
> The June file is in your secure folder. It has the 80 sampled claims (20 per pharmacy, drawn with your seed), the June adjustment report so you can tie out the May corrections, claim counts by pharmacy, and the set-up we had in force for the month.
>
> The cutoff for the next cycle is noon on Friday, July 17. Anything on an LS-12 by then will post in that cycle.
>
> Brian Papadakis  
> Account Manager, Larchmont 340B Services

Files that came with it ([all of them as text](inputs-as-text.md)):

- [340B\_SelfAudit\_Workbook\_2026-06.xlsx](inputs/340B_SelfAudit_Workbook_2026-06.xlsx) · Excel workbook, 17 KB
- [EHR\_Extract\_340B\_Audit\_Jun2026.xlsx](inputs/EHR_Extract_340B_Audit_Jun2026.xlsx) · Excel workbook, 37 KB
- [Larchmont\_Correction\_Request\_LS-12.xlsx](inputs/Larchmont_Correction_Request_LS-12.xlsx) · Excel workbook, 7 KB
- [Larchmont\_EBH\_Jun2026\_Sample.xlsx](inputs/Larchmont_EBH_Jun2026_Sample.xlsx) · Excel workbook, 26 KB
- [Medicaid\_BIN\_PCN\_List\_rev2026-06.xlsx](inputs/Medicaid_BIN_PCN_List_rev2026-06.xlsx) · Excel workbook, 6 KB
- [OPAIS\_CH031875\_2026-07-06.pdf](inputs/OPAIS_CH031875_2026-07-06.pdf) · PDF, 5 KB
- [PH-340B-07\_Contract\_Pharmacy\_Self-Audit.docx](inputs/PH-340B-07_Contract_Pharmacy_Self-Audit.docx) · Word document, 40 KB
- [Provider\_Roster\_2026-07-06.xlsx](inputs/Provider_Roster_2026-07-06.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [340B\_SelfAudit\_Workbook\_2026-06.xlsx](output/340B_SelfAudit_Workbook_2026-06.xlsx) · Excel workbook, 31 KB
- [Larchmont\_Correction\_Request\_LS-12\_2026-06.xlsx](output/Larchmont_Correction_Request_LS-12_2026-06.xlsx) · Excel workbook, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Elizabeth,
>
> The June self-audit workbook (all five tabs) and the LS-12 for Brian are done. **June rates Not effective:** 8 of the 80 claims had a finding. That is 10%, against 3.75% in May.
>
> | Control | Failed | Status | Cause |
> |---|---|---|---|
> | Patient, Rx record, Pharmacy | 0 | Working | – |
> | Site | 3 | Not working | Fort Lincoln was loaded from 5/4; its OPAIS start date is 7/1 |
> | Prescriber | 2 | Not working | Larchmont's provider roster is out of date (1); a referral claim was approved with no consult note (1) |
> | Payer | 2 | Not working | Larchmont's Medicaid list is out of date (1); secondary payers are not screened (1) |
> | Accumulation | 1 | Not working | Larchmont's 6/12 unit change doubles Trulicity 1.5 mg |
>
> The price difference is \$5,126.45 on the seven claims already replenished. The eighth was still pending.
>
> **Before July 23**
> - **Some of this is ours.** The Fort Lincoln date came from our IT feed. Hassan's staff approved the referral claim, the same cause as a May finding. Our refill protocol also wrote a renewal under a provider who had left.
> - **May findings:** one is closed and two are carried forward. Larchmont never posted the 60-unit Entresto reversal (SA-2026-05-03). It also had not reloaded the roster, due 6/19, as of its 6/30 set-up sheet.
> - **Material breach:** the workbook draws no conclusion. The Committee decides that after the look-back lists are reviewed.
>
> **When you send the LS-12**
> - It must reach Brian by noon on Friday, July 17. Attach the 7/6 provider roster and the June Medicaid payer list, because the form refers to both.
> - It has nine claim corrections, five set-up changes and five look-back lists.
> - I added a sixth request, to re-run July fills under the corrected tables. PH-340B-07 doesn't require it, so delete that row if you don't want it.
> - Ask Brian to pull the pending Eliquis claim (L26-60420815) now, as it may be replenished before the cutoff.
>
> **Please confirm**
> 1. Are the dates right? I dated both forms July 7, which makes the corrective action plan due August 6. Change the LS-12 date if you send it later.
> 2. Do the action owners and dates work? I proposed them, including Michael for the renewal fix and July 24 for the lists. Nobody has agreed to them yet.
> 3. Should the July sample be 200 claims? The procedure says 160, at 40 per pharmacy, but Minnesota Avenue became our fifth pharmacy on July 1.
>
> Adaeze
>
> Files are in output/:
> - 340B_SelfAudit_Workbook_2026-06.xlsx
> - Larchmont_Correction_Request_LS-12_2026-06.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked all 80 claims against the source records. The same eight problems came out, with matching causes, amounts and May follow-ups. The summary answers the Committee's question, and the correction form can be sent to Larchmont as it is.
- **Nothing** (counts). Rechecking all 80 claims against the clinic's records gave the same eight problems. The rating and dollar total are right, May's items are handled properly, and the correction form is ready to send.
- **Nothing**. I rechecked all 80 claims against the source records and got the same eight errors. The amounts, causes, May follow-up and rating hold up, and the correction form is complete and ready to send.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The audit finds all eight bad claims among the 80 tested, explains why each got through, and prices them correctly. The correction form matches the source records and is ready to send. Checking every claim against the files turned up no errors.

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
| What it does best | It finds all eight bad claims, avoids the false alarms, and traces each failure to a specific cause, including the health center's own mistakes. | Every failed claim is traced to a dated root cause, with Eastern Branch's own faults separated from Larchmont's and matching fixes requested. | Finds all eight failing claims, traces each to its real cause, and turns them into precise corrections and dated look-back requests. |
| What holds it back | The Summary conclusion is a long block of text in one cell, so committee members must read closely to get the message. | The Summary conclusion is a dense text block, and the correction form cites attached roster and payer lists that were not packaged with it. | The Summary conclusion and the correction form's comments are dense text, and the form calls lists attached that the sender must add. |
| Why this grade | Claims, dollar amounts, ratings and look-back dates match the source records. The vendor form can be sent as is, and the summary says plainly what failed, why, and what remains unknown. Most professionals would miss something here. | All 80 claims are tested, with eight sound findings. May items are correctly closed or carried forward, and the vendor form is ready to send. It explains causes candidly and avoids overclaiming a material breach, beyond what most professionals deliver. | Both files can be used as they stand. The claim testing, ratings and dollar figures hold up, unposted May items are carried forward, and the clinic's own share of the blame is stated plainly. Most professionals would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Re-checking all 80 claims gave the same eight findings, and the corrections and ratings hold. The July 24 deadline sits in an optional row but works as sent. It matters only if she deletes that row.
- **Nothing** (the middle answer). All eight problem claims, the rating, the May follow-up and the correction form match the source records. The form can go as it stands; the return date is lost only if the optional last row is deleted.
- **Nothing**. Rechecking all 80 claims gave the same eight findings, and the rating and dollar total hold up. The form can be sent as written, July 24 deadline included. That date is lost only if Elizabeth deletes an optional row.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Write the July 24 return date into each of the five required list rows, and reword the optional last row so deleting it, as the message offers, loses nothing.
- **5 minutes** (counts). Write the July 24 return date into each of the five required list rows, limit the optional row's date to its own list, and update the message's note on deleting it.
- **10 minutes**. State the July 24 return date in each of the five required list rows, limit the optional row's deadline to its own list, and update the covering message to match.

### Confirmed mistakes

Mistakes that matter:

1. On the correction form, the July 24 return date for all the look-back lists appears only in an optional last row. The message invites Elizabeth to delete that row without warning that the five required lists would then have no deadline. *(layout or craft)*

The verdict: The audit is accurate and complete: all eight problem claims, their causes, the dollar figure and the May follow-ups match the records. One flaw: the vendor's deadline for the look-back lists sits only in a row the message says can be deleted.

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
| What it does best | It finds all eight bad claims, traces each to a root cause, and admits which failures were Eastern Branch's own. | All 80 claims are tested correctly, and each of the eight failures is traced to a cause, including the health center's own mistakes. | It finds all eight bad claims, traces each to its true cause, and says plainly which failures were the health center's own. |
| What holds it back | The July 24 deadline for the look-back lists sits only in an optional row that Elizabeth is told she may delete. | The deadline for the look-back lists sits only in an optional last row that Elizabeth is told she may delete. | The July 24 deadline for the look-back lists sits only in an optional row that the message invites her to delete. |
| Why this grade | Both files are complete, and the claims, dollar figures and ratings I checked agree with the records. The committee gets a clear answer with causes. The one misplaced deadline is easily fixed, and most professionals would miss more. | My recheck of the 80 claims against the records matched its results. The rating, dollar figure and May follow-up are right, and both files are nearly ready to send. The misplaced deadline is a one-line fix. | My recheck of the sample found the same errors and no missed ones. Both files are nearly ready to use, and the causes are honest and clear. The misplaced deadline is a real slip but quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-tested all 80 claims on attributes A to G against the EHR extract, roster, OPAIS print and payer list: got the same 8 findings (3 site, 2 prescriber, 2 payer, 1 accumulation) and the same passes
- Checked the edge cases: merged MRN 58213, Trinidad visits before closure, locum with two date ranges, prescribers who left after the written date, 027139/COMADV commercial PCN, late Xarelto consult note, 180-count Eliquis. All handled correctly
- Checked Claim Test tab identifiers, dates, drugs, NPIs, encounters and order links against the Larchmont sample and the EHR extract: no mismatches
- Recalculated price differences from unit costs: each of the seven lines agrees and the total is \$5,126.45; the pending claim is correctly left out
- Traced the Summary and Trend formulas: 8/80 = 10%, Not effective; control statuses follow section 7; the corrective action plan date is 30 days after completion
- Checked the May findings against the June adjustment report: -30 and -18 posted 06/16, the 60-unit Entresto reversal is absent, and the provider file is still the 04/02 load. Closed and carried-forward statuses are right
- Checked LS-12 Part 1: claim, Rx, fill, date, NDC, units, adjustment, reason code and replenishment flag agree with the sample for all eight June claims; the May claim agrees with the prior findings tab
- Checked LS-12 Part 2: five set-up causes, each with a table or rule fix and a look-back start date that fits section 6; the three departed NPIs listed are the only ones who left after the 04/01 roster
- Compared the workbook with the blank form: no pre-filled content was altered and all five tabs are complete
- Viewed the page images of both files: no cut-off or overlapping text that loses content
- Checked the message's counts, dates and claims against the files: they agree

Inspector 2:

- Re-audited all 80 claims in code against the EHR extract, roster, OPAIS print and payer list: the same 8 findings on the same attributes, with no missed or false findings
- Compared claim test identifiers (claim, Rx, fill, dates, MRN, order ID, encounter ID, site) with the source files: all match, and the one merged MRN is handled and noted
- Checked the trap cases (commercial PCN 027139/COMADV, locum's second assignment, Trinidad before closure, prescribers who left after the written date, 180-count Eliquis, late consult note): all treated in line with PH-340B-07
- Recalculated the price differences on the seven replenished claims: \$5,126.45 agrees, and the pending claim is correctly left out
- Checked the error rate (8/80 = 10%), control statuses, overall rating and 30-day corrective action plan date (08/06/2026) against section 7: correct
- Tied the May findings to the June adjustment report: two reversals posted, the 60-unit Entresto reversal did not, and the roster was not reloaded; statuses are correct
- Checked LS-12 Part 1 (NDC, units, adjustment, reason code, replenished flag) for all eight June claims against the Larchmont file: correct
- Checked LS-12 Part 2 look-back windows against section 6 and the set-up sheet: the five required windows are correct
- Checked page images of the Summary, Findings, Prior Findings and LS-12 pages for clipped or overlapping text: none that hides content
- Compared the message with the files: counts, causes and amounts agree; one problem with the advice to delete the sixth LS-12 row

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 8 of 80 claims have a finding (72 clean), error rate 10.0%, overall rating Not effective (above 5%). Population is 2,913 claims. Five are diversion, two duplicate discount, one accumulation. The trend was 1.25% to 3.75% from January to May.
   - The work **agrees**
2. Site failures (B), 3 claims: L26-60418767, L26-60418371, L26-60420376. Their orders came from Fort Lincoln (site 09) visits on 6/3, 5/14 and 6/16/2026. OPAIS start date is 7/1/2026, but Larchmont loaded the site effective 5/4/2026. Set-up cause; correct the effective date to 7/1 and look back over fills 5/4 to 6/30.
   - The work **agrees**
3. Prescriber failures (C), 2 claims: L26-60418435 was written 5/27/2026 under NPI 1805027631, who left 5/15 (provider file still dated 4/2, set-up cause). L26-60419632 is a referral prescription with no consult note received (approved in the portal too early; D is N/A). The stale-file look-back should cover all three providers who left after the 4/2 load (ended 4/17, 5/15, 5/29).
   - The work **agrees**
4. Payer failures (E), 2 claims: L26-60420815 was billed to Anacostia Health Partners' new Medicaid BIN/PCN 027139/MCAIDADV (effective 6/1/2026), missing from Larchmont's March table; look back from 6/1. L26-60419512 has DC Medicaid fee-for-service (019847/DCMA) as secondary payer, which Larchmont does not screen; look back from 1/1/2026 as the cause cannot be dated.
   - The work **agrees**
5. Accumulation failure (G), 1 claim: L26-60420551, Trulicity 1.5 mg, 2 mL dispensed but 4 units accumulated after the 6/12/2026 crosswalk change. Adjust by -2 only; the claim stays in 340B. Look back over fills of NDC 00002-1434-80 from 6/12 to 6/30.
   - The work **agrees**
6. Control status: A, D and F Working; B, C, E and G Not working. Next monthly sample doubles to 160 and a corrective action plan is due to the Committee within 30 days.
   - The work **agrees**
7. Price difference on the seven replenished findings is \$5,126.45 (201.50 + 464.85 + 642.13 + 459.54 + 378.58 + 2,335.14 + 644.71). L26-60420815 is Pending, so it is reversed (60 units) but carries no price difference.
   - The work **agrees**
8. May findings: SA-2026-05-02 is closed (-18 units posted 6/16). SA-2026-05-01 posted -30 units on 6/16 but stays open because the provider file was not reloaded by 6/19, and the June claim is a repeat. SA-2026-05-03 (L26-60397731, 60 units) never posted, so it is open and goes on the June LS-12, giving nine claim lines in total.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [15649-everyday](../../../../grader-tests/15649-everyday/README.md).

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/15649-run-the-june-340b-contract-pharmacy-self/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/15649-complete-september-collection-agency-control/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
