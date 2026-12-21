# Run the June 340B contract pharmacy self-audit

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 15649 of [Compliance Managers](../../../jobs/11-management/11-9199.02-compliance-managers/README.md)

> **O\*NET task:** Monitor compliance systems to ensure their effectiveness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/11-management/11-9199.02-compliance-managers/15649-everyday-run-the-june-340b-contract-pharmacy-self/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Test 80 June pharmacy claims at a health center network against seven eligibility checks, rate each control, and request the corrections needed from the claims administrator. |
|:---|:---|
| Employer (invented) | Eastern Branch Health Centers, Washington, DC |
| To hand over | Completed self-audit workbook and correction request form (both Excel) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **15 minutes**, so 98.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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
- [OPAIS\_CH031875\_2026-07-06.pdf](inputs/OPAIS_CH031875_2026-07-06.pdf) · PDF, 5 KB · marked "simulated" for this repository
- [PH-340B-07\_Contract\_Pharmacy\_Self-Audit.docx](inputs/PH-340B-07_Contract_Pharmacy_Self-Audit.docx) · Word document, 40 KB
- [Provider\_Roster\_2026-07-06.xlsx](inputs/Provider_Roster_2026-07-06.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [340B\_SelfAudit\_Workbook\_2026-06.xlsx](output/340B_SelfAudit_Workbook_2026-06.xlsx) · Excel workbook, 31 KB
- [Larchmont\_Correction\_Request\_LS-12\_2026-06.xlsx](output/Larchmont_Correction_Request_LS-12_2026-06.xlsx) · Excel workbook, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Elizabeth,
>
> The June self-audit workbook and the LS-12 for Brian are ready. June is rated **Not effective**: 8 of the 80 claims had a finding, a 10.00% error rate against 3.75% in May. The price difference on the seven replenished claims is \$5,126.45.
>
> **Are Larchmont's controls working?** Three of the seven are: encounter match, claim to EHR order, and the contract pharmacy table. Four are not:
>
> | Control | Findings | Why |
> |---|---|---|
> | Location table | 3 | Fort Lincoln was loaded as eligible from 5/4/2026. Its OPAIS start date is 7/1/2026. |
> | Provider file / referral capture | 2 | The provider file has not been reloaded since 4/2/2026. Separately, a referral claim was approved with no consult note. |
> | Medicaid exclusion table | 2 | It lacks Anacostia Health Partners' new payer ID from 6/1/2026. Secondary payers are not screened at all. |
> | Unit crosswalk | 1 | A 6/12/2026 change doubles the units for Trulicity 1.5 mg. |
>
> **Part of this is ours, and the Summary says so.**
> - The wrong Fort Lincoln date came from our IT feed.
> - EBH Pharmacy approved the referral claim, a repeat from May. Hassan should see this before July 23.
> - Our refill protocol wrote a renewal under a prescriber who had already left.
>
> **May findings:** one is closed and two stay open.
> - **SA-2026-05-01:** the reversal posted, but the roster reload due 6/19 was not done, and the same fault recurred in June.
> - **SA-2026-05-03:** the 60-unit Entresto reversal never posted, so it is on this LS-12 again.
>
> **Before you send the LS-12**
> - It must reach Brian by noon on Friday, July 17. Sooner is better: one Medicaid claim (L26-60420815) was still pending and could replenish first.
> - Attach the 7/6 provider roster and the June Medicaid payer list, which the form refers to.
> - I dated both forms 7/7/2026. Change the LS-12 date if you send it later. If you change the workbook's completion date, the corrective action plan date moves too; it is now August 6, 30 days after completion.
>
> **For the Committee**
> - **What should the July sample total be?** The procedure doubles it to 160, at 40 per pharmacy. Minnesota Avenue became the fifth active pharmacy on 7/1, so 40 each makes 200. I recommend 200.
> - **Are the proposed owners and dates acceptable?** I assigned follow-up actions to Hassan and Michael and have not confirmed them with either. Dates marked "proposed" are mine, including July 31 for the look-back lists.
> - **Is this a material breach?** The sample does not settle that. The Committee decides after the look-back lists are reviewed.
>
> Files are in output/:
> - 340B_SelfAudit_Workbook_2026-06.xlsx
> - Larchmont_Correction_Request_LS-12_2026-06.xlsx
>
> Adaeze

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Rechecking all 80 claims gave the same eight problems, amounts and causes. The correction form is complete and ready to send. The loose July 17 date and the May nurse remark would not change anyone's decision.
- **Nothing** (the middle answer). I checked the claims against the source records: the eight findings, amounts, rating and corrections hold up. The loose July 17 date and the stray remark about May change no finding, correction or rating.
- **Nothing**. All eight faulty claims were found, with correct amounts, causes, rating and follow-up. The request to Larchmont is complete and can be sent. The loose July 17 date and the remark about May change nobody's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Give Larchmont a firm completion date for each table fix on the form, marking the roster reload overdue, then make the Summary match and show July 17 only as the submission cutoff.
- **15 minutes** (counts). Add firm completion dates for the five table fixes to the Larchmont form, overdue provider file first, and split the Summary action so July 17 is only the form cutoff.
- **15 minutes**. Give Larchmont a finish-and-confirm date for each table fix on the form, marking the staff-list reload overdue, then correct the Summary to match and show July 17 as the sending cutoff.

### Confirmed mistakes

Mistakes that matter:

1. The Summary tells the Committee Larchmont must finish the corrections and table fixes by July 17. That date is only the cutoff for sending the form. The form itself gives Larchmont no deadline for the table fixes, one of which is already overdue. *(reasoning or advice)*

Slips that would do no harm:

1. The findings tab says the nurse refill process wrote a renewal under a departed prescriber "as happened in May". The records show this only for June. For May they do not show who entered the renewal. *(fact or figure)*

The verdict: The audit finds all eight bad claims, with the right causes, dollar figures, ratings and May follow-up, and the correction form is accurate. Its weak point is a July 17 deadline shown for Larchmont's table fixes that the form never asks Larchmont to meet.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It traces every failed claim to its real cause, separates the vendor's faults from the health center's own, and turns each into a precise correction request. | All 80 claims are tested correctly; it catches all eight failures, avoids the false alarms and traces each failure to its real cause. | All eight ineligible or miscounted claims are found, correctly costed and traced to causes, including the clinic's own failures, with no false findings. |
| What holds it back | The Summary gives the Committee a July 17 deadline for Larchmont's table fixes, but the form sent to Larchmont never states that deadline. | The Summary tells the Committee Larchmont must fix its tables by July 17, but the form sent to Larchmont never sets that deadline. | The Summary gives July 17 as Larchmont's deadline for table fixes, but the form sent to Larchmont states no deadline for them. |
| Why this grade | Both files are complete and nearly ready to send. The eight findings, rating, dollar figure and May follow-up hold up, and the causes are clear. The missing deadline needs one added line, not a redo. | My recheck of the 80 claims found the same eight failures. The causes, look-back dates and May follow-up are sound, and it admits the health center's own errors. The missing deadline takes one line to fix. | My recheck of the 80 claims supported its results. It avoids the traps in the records, carries forward the unfinished May items and gives the Committee a straight answer. The missing deadline takes one line to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran all 80 claims against EHR, roster, OPAIS and payer list: same 8 findings (lines 10, 18, 21, 33, 50, 61, 63, 76) and the same failed attributes as the workbook
- Compared tab 2 with the Larchmont file and EHR field by field: all match; line 44 correctly uses the merged MRN 4232980
- Recalculated price differences: seven replenished claims total \$5,126.45; the pending claim is correctly left out
- Checked summary formulas, 10% error rate, control statuses, Not effective rating and June trend row (5 diversion, 2 duplicate discount, 1 accumulation): all correct
- Checked May close-out against the June adjustment report: 05-01 and 05-02 posted 6/16, 05-03 did not post, provider file was not reloaded; the statuses are right
- Checked LS-12 Part 1 (nine claims): the eight June rows match the Larchmont file on Rx, fill, date, NDC, units, adjustment sign and replenishment flag; SA-2026-05-03 matches the prior finding on tab 4
- Checked LS-12 Part 2: five set-up causes, look-back dates and payer identifiers agree with the set-up sheet, roster, OPAIS and payer list
- Looked at page images of both Summary and LS-12 pages and the findings tabs: no lost content found
- Checked action due dates against Brian's email and the LS-12 text: the 7/17 date is misused
- Searched the inputs for support that the May renewal came from the RN refill protocol: none found

Inspector 2:

- Re-tested all 80 claims in code for attributes A to G against the EHR extract, roster, OPAIS print and payer list: the same 8 findings came out, with no misses and no false findings
- Checked originating encounter, order ID, site code and claim fields in tab 2 for all 75 encounter-path claims, and the referral and consult note for all 5 referral claims: all agree
- Checked near-miss claims (locum gap, Trinidad before closure, merged MRN, shared BINs, late consult note, 11-month-old encounter): all correctly passed
- Recalculated price differences on the 7 replenished claims: \$5,126.45, agrees; the pending claim is correctly excluded
- Recalculated the summary: 8 of 80 = 10.00%, Not effective; B, C, E and G Not working; A, D and F Working: agrees with section 7
- Tied the May findings to the June adjustment report: 05-01 and 05-02 reversals posted, 05-03 did not, roster reload not done: statuses are correct
- Checked the LS-12 claim lines (9 claims, NDCs, units, reason codes, replenishment flags) against the Larchmont file and tab 4: all correct
- Checked the LS-12 set-up items and look-back dates against the set-up in force, roster, payer list and OPAIS: all five causes covered with supportable dates
- Checked trend tab, formulas, cached values, and that the pre-filled form text was not altered: no errors
- Viewed most of the page images: no lost or unreadable content of consequence
- Traced the statement that the RN refill protocol also caused the May finding: no support in the files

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
