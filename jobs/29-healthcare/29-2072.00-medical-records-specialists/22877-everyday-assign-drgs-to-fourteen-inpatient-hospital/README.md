# Assign DRGs to fourteen inpatient hospital claims

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Records Specialists](../README.md) › everyday assignment for O\*NET task 22877

> **O\*NET task:** Assign the patient to diagnosis-related groups (DRGs), using appropriate computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check fourteen hospital claims against the medical records, assign the correct payment group to each, and complete the health plan's log with reasons and amounts. |
|:---|:---|
| Employer (invented) | Elkhorn Ridge Health Plan, Baker City, OR |
| To hand over | Excel workbook (completed DRG assignment log, three tabs) |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julia Stallworth <jstallworth@elkhornridgehp.org>  
> **To:** Jose Payne <jpayne@elkhornridgehp.org>  
> **Date:** Tuesday, May 12, 2026, 8:17 AM  
> **Subject:** This week's inpatient batch, IP-2619
>
> Morning Jose,
>
> Hope the drive in from Haines was dry, mine was not.
>
> Batch IP-2619 is ready for you: 14 inpatient claims, all late April and first days of May discharges, from Foothills, Malheur Valley and Umatilla River. I need our DRG assigned on every one of them so they can go in Friday's payment run. Same routine as always, check the codes that matter against the records, regroup where they don't hold up, and fill in the log.
>
> What I put in the folder:
>
> - Claims_IP-2619.xlsx, the claims and codes as billed
> - three records packets (PDF), one per hospital
> - the v43.1 extract with our 2026 weights, and the base rates are on the last tab
> - DRG_Log_IP-2619.xlsx, the blank log
> - PI-07, in case you want it handy
>
> Please send me back the completed log, the Excel file, all three tabs, by end of day Thursday. Samir prices straight off it Friday morning. Oh, and Virginia pastes your "Basis for assignment" wording into the hospital letters now, so write those so they can go out as they are. Foothills has a new coding manager who reads every word!
>
> If a claim is fine as billed just say why it holds, a couple of sentences is plenty.
>
> I think that's everything. There are leftover maple bars in the break room if Samir hasn't found them.
>
> Thanks!  
> Julia
>
> Julia Stallworth  
> Manager, Payment Integrity  
> Elkhorn Ridge Health Plan, Baker City, OR

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Claims\_IP-2619.xlsx](inputs/Claims_IP-2619.xlsx) · Excel workbook, 12 KB
- [DRG\_Log\_IP-2619.xlsx](inputs/DRG_Log_IP-2619.xlsx) · Excel workbook, 9 KB
- [MS-DRG\_v43.1\_extract\_ERHP\_2026.xlsx](inputs/MS-DRG_v43.1_extract_ERHP_2026.xlsx) · Excel workbook, 19 KB
- [PI-07\_Inpatient\_DRG\_Assignment.docx](inputs/PI-07_Inpatient_DRG_Assignment.docx) · Word document, 37 KB
- [Records\_FRMC\_IP-2619.pdf](inputs/Records_FRMC_IP-2619.pdf) · PDF, 25 KB
- [Records\_MVMC\_IP-2619.pdf](inputs/Records_MVMC_IP-2619.pdf) · PDF, 19 KB
- [Records\_URMC\_IP-2619.pdf](inputs/Records_URMC_IP-2619.pdf) · PDF, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DRG\_Log\_IP-2619.xlsx](output/DRG_Log_IP-2619.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Julia,
>
> The IP-2619 log is finished, all three tabs. All 14 claims have a DRG assigned and none are on hold. Eight DRGs changed, and the batch comes down \$86,302.45, from \$343,142.61 billed to \$256,840.16 assigned.
>
> | Claim | Hospital | Billed | Assigned | Difference | Why |
> |---|---|---|---|---|---|
> | 118204 | Foothills | 062 | 065 | -\$13,176.93 | Thrombolytic was given at Eagle Cap before transfer |
> | 118377 | Foothills | 207 | 208 | -\$48,075.28 | Ventilator time was 88 h 45 min, not over 96 |
> | 118402 | Foothills | 521 | 522 | -\$12,673.90 | Severe malnutrition documented only by the dietitian |
> | 118590 | Foothills | 291 | 292 | -\$5,510.63 | Respiratory failure appears only in the nursing/RT intake note |
> | 118240 | Umatilla River | 571 | 603 | -\$9,163.26 | Debridement was non-excisional, skin level |
> | 118533 | Malheur Valley | 872 | 690 | -\$2,932.21 | Sepsis ruled out; pyelonephritis is principal |
> | 118219 | Malheur Valley | 418 | 415 | +\$4,231.79 | Laparoscopic cholecystectomy converted to open |
> | 118561 | Malheur Valley | 788 | 785 | +\$997.97 | Sterilization at the cesarean wasn't billed |
>
> - **Codes corrected, DRG unchanged:** 118288 stays at 378. The principal diagnosis is now the bleeding duodenal ulcer, and I corrected the drug code because the NSAID was naproxen.
> - **Fine as billed:** 118156, 118231, 118475, 118549 and 118648.
>
> **Before it goes out**
> - **Foothills:** it has four of the six reductions, \$79,436.74 in all. I'd expect questions on 118402 and 118590. Both turn on who documented the diagnosis, and the wording says so.
> - **118475:** respiratory failure as principal would have paid more (DRG 189). Either condition could go first, so under PI-07 I left the hospital's sequence.
> - **Please check:** Z92.82, Z30.2, R09.02 and T39.315A aren't in the v43.1 extract, and the guidelines weren't in the folder. I used those codes and the section numbers in the basis wording from coding knowledge, so someone should check them against the FY 2026 books before Virginia's letters go out. No assigned DRG depends on those four codes.
> - **Amounts:** they are before outlier, transfer and member cost share, for Samir to apply.
> - **Dr. Abebe:** I found nothing to refer to her.
> - **Log header:** "Assigned by" has Jose's name. The date is blank, to be filled in at sign-off.
>
> The file is `output/DRG_Log_IP-2619.xlsx`.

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

- **Nothing**. All 14 payment groups, weights and dollar amounts agree with the hospital records and the plan's tables, and the explanations can go into letters. The blank date at the top changes no payment or letter.
- **Nothing** (counts). All 14 payment groups match the hospital records and the plan's tables, the amounts add up, and the explanations can go into letters as written. The blank date at the top changes no payment or letter.
- **Nothing**. All 14 payment groups match the hospital records and plan rules, the amounts are right, and the explanations can go into letters. The blank date at the top changes no payment or letter.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Date:" field at the top of the log was left blank, although the "Assigned by" name beside it was filled in. A completed log should show the date the payment groups were assigned. *(missing)*

The verdict: All 14 claims are assigned the correct payment group, with code corrections, dollar amounts and hospital totals that match the records and the plan's rates. The explanations are clear, cited and ready for letters. The only slip is a blank date in the log's header.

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
| What it does best | All 14 payment groups are right, each backed by a short, page-cited reason that can go straight into a hospital letter. | All 14 payment groups are right, including the hidden traps, and each explanation cites the record page and coding rule in letter-ready wording. | All 14 payment groups match the records, and each has a short, page-cited explanation that can go straight into a hospital letter. |
| What holds it back | The date field at the top of the log was left blank, and some explanations are dense with codes. | The date field at the top of the log was left blank, so the completed log does not show when groups were assigned. | The date field at the top of the log was left blank, a small omission on a completed record. |
| Why this grade | Every claim was checked against the records and priced correctly, including hidden traps such as a converted surgery and a missed sterilization. Letters and payments can proceed as is; only a blank date needs filling. | Every claim checks out against the records, the weights and the dollar amounts. It raises payments where hospitals underbilled as well as cutting them. The hospital wording can go out as written; only a blank date needs filling. | Every claim is grouped and priced correctly, including the increases owed to a hospital. The code corrections are complete, and the explanations are ready to send. Most experienced coders would miss a secondary code or write looser explanations. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 14 payment groups match the medical records and the plan's rules, the amounts calculate correctly, and all three tabs are complete. The explanations are clear enough to paste into hospital letters. The four codes flagged for checking are right.
- **Nothing** (counts). All 14 payment groups match the hospital records and the plan's rules, the amounts calculate correctly, and all three tabs are complete. The explanations are clear, cite pages and can go into the hospital letters as written.
- **Nothing**. All 14 payment groups match the medical records, the plan's rules and its price tables. The sums are right, all three tabs are complete, and the hospital wording is clear, cites pages and can go out as written.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 14 claims are assigned the right payment group, with correct dollar amounts and clear reasons that match the hospital records. The log is complete and usable for pricing; no mistakes were found, and the message openly lists the few codes to double-check.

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
| What it does best | Every one of the 14 payment groups is correct against the records, with letter-ready explanations citing the page and coding rule. | All 14 payment groups match the hospital records, and each reason cites the page, the evidence and the coding rule in letter-ready wording. | All 14 claims get the right DRG, each backed by page-cited, guideline-based wording ready to paste into hospital letters. |
| What holds it back | Four added codes and the guideline citations were used from memory, so someone must verify them before the hospital letters go out. | Four supporting codes and the guideline section numbers were used from memory, so someone must check them before the hospital letters go out. | Four added codes and the guideline citations are left for someone else to verify before letters go out, and the date is blank. |
| Why this grade | It caught every billing trap, including two underpayments that favour the hospital. The sums are right, all three tabs are complete, and the explanations can go into letters. Most experienced coders would miss or word something less well. | Every claim is grouped correctly, including two where the hospital was underpaid. The dollar figures calculate properly, the log is complete, and the explanations can go into letters after a quick code check. | Every payment group and dollar amount agrees with the records and the plan's tables, including two changes in the hospital's favor. The explanations are clear enough to send, and the cover note flags what still needs checking. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Regrouped all 14 claims from the records, the v43.1 extract and PI-07: every assigned DRG matches mine (871, 065, 415, 322, 603, 378, 208, 522, 190, 690, 470, 785, 292, 638).
- Checked member IDs, hospitals, discharge dates, billed DRGs, weights, titles, MDCs, medical/surgical type and base rates by code against the claims file and extract: no differences.
- Recalculated billed and assigned amounts and differences with exact rounding: all 14 rows match. Batch total is 343,142.61 billed, 256,840.16 assigned, -86,302.45.
- Recalculated case-mix indexes, claim counts and changed-DRG counts on the By hospital tab, and traced the formulas: all correct.
- 118377: ventilator time from 04/14 16:20 to 04/18 09:05 is 88 h 45 min. BiPAP after extubation is correctly left out.
- 118204: tenecteplase was given at Eagle Cap and the Foothills pharmacy dispensed none. Removing 3E03317 and adding Z92.82 is right.
- 118219: the operative note shows conversion to open through a subcostal incision. 0FT40ZZ with 0FJ44ZZ under PCS guideline B3.2d is right.
- 118402 and 118590: E43 is documented only by the dietitian and J96.01 only in the RT/nursing intake. Both removals are right, and I50.23 does not count as an MCC with I13.0 principal.
- 118533, 118240, 118561 and 118288: the record supports sepsis ruled out, non-excisional debridement, complete bilateral salpingectomy, and a duodenal ulcer bleed from naproxen.
- 118475: J44.1 or J96.21 could be principal, so keeping the hospital's sequence follows PI-07. DRG 189 does carry a higher weight, as the message says.
- CC/MCC exclusions checked for every claim against the extract: correctly applied.
- Packet page citations, quoted wording and guideline section numbers (I.B.14, II.C, II.H, I.C.1.d.4, I.C.10.b.3) checked: correct.
- Outcome letters A/B/L/H, basis length of two to four sentences, and Code changes entries checked against PI-07: they comply, and the two tabs agree.
- Message figures and claims compared with the workbook: they agree, including the four codes named as missing from the extract.
- Viewed all page images: all three tabs are filled in, with no text cut off or overlapping.

Inspector 2:

- Assigned all 14 DRGs independently from the three records packets, the v43.1 extract and PI-07. All 14 match the log, including the eight changes.
- Recalculated every billed and assigned amount and difference with decimal rounding. All agree, with totals of 343,142.61 billed, 256,840.16 assigned and -86,302.45 difference.
- Checked member IDs, discharge dates, billed DRGs, weights, titles, MDC, Med/Surg type and base rates against the claims file and extract. No mismatches.
- Checked the By hospital tab: claim counts, DRGs changed, case-mix indexes to four decimals and dollar sums. All correct, and the formulas cover the right rows.
- 118377: ventilator time from 04/14 16:20 to 04/18 09:05 is 88 h 45 min, so 5A1945Z and DRG 208 are right. BiPAP after extubation is correctly left out.
- 118204: tenecteplase was given at Eagle Cap and Foothills pharmacy dispensed none. Removing 3E03317, adding Z92.82 and assigning DRG 065 are right.
- 118219: conversion to open is documented. 0FT40ZZ plus 0FJ44ZZ under Guideline B3.2d and DRG 415 are right.
- 118402 and 118590: E43 appears only in the dietitian's note and J96.01 only in the nursing/RT intake note. Both removals and the Section I.B.14 citation hold, and E87.1 supports DRG 292.
- 118240, 118533 and 118561: non-excisional debridement, sepsis ruled out and bilateral salpingectomy are all confirmed in the records. DRGs 603, 690 and 785 are right.
- 118288: K26.4 as principal, T39.315A for naproxen and D62 as the CC are right. DRG 378 is unchanged and outcome B is correct.
- 118156, 118231, 118475, 118549 and 118648: the billed codes are supported and CC/MCC exclusions are applied correctly, so outcome A is correct.
- Checked the packet page citations, quotations, dates and times in the Basis and Code changes text against the PDFs. They match.
- Checked the Basis text against PI-07: each entry is two to four sentences, cites a packet page and gives the coding reason.
- Checked the figures and statements in message.md, including the Foothills subtotal of 79,436.74 and the four codes not in the extract. All true, and the blank date is disclosed.
- Looked at all page images and compared the workbook with the blank template. All three tabs are complete, the headings are unchanged and no text is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Unchanged DRGs (6 of 14): 118156 = 871 (A40.3 with R65.20, J13, J96.01 as documented MCCs); 118231 = 322 (one LAD stent, chronic systolic HF I50.22 is only a CC, no MCC); 118475 = 190 (COPD exacerbation with documented J96.21 as MCC; hospital sequence stands); 118549 = 470; 118648 = 638 (E10.10 with N17.9 as CC); 118288 = 378 but principal dx corrected from K92.2 to K26.4 (EGD and discharge summary: bleeding duodenal ulcer), D62 is the CC, outcome B. The other five are outcome A.
   - The work **agrees**
2. Foothills reductions, lines and procedures: 118204 billed 062, assigned 065: tenecteplase was given at Eagle Cap before transfer, so delete 3E03317 and add Z92.82 (G81.91 and R47.01 are also CCs); difference -13,176.93. 118377 billed 207, assigned 208: ventilated 04/14 16:20 to 04/18 09:05 = 88 h 45 min, later BiPAP does not count, so 5A1955Z becomes 5A1945Z; difference -48,075.28.
   - The work **agrees**
3. Foothills reductions, unsupported MCCs: 118402 billed 521, assigned 522: severe malnutrition E43 is documented only by the dietitian, so delete; D62 is only a CC; difference -12,673.90. 118590 billed 291, assigned 292: acute respiratory failure appears only as an RT protocol selection, provider documents hypoxia, so J96.01 is removed (R09.02 may replace it); I50.23 is excluded as an MCC with principal I13.0; E87.1 is the CC; difference -5,510.63.
   - The work **agrees**
4. Other reductions: 118533 billed 872, assigned 690: sepsis ruled out, principal becomes N10 with B96.20 and no MCC; difference -2,932.21. 118240 billed 571, assigned 603: wound care note is non-excisional, skin level, so 0JBN0ZZ becomes 0HDKXZZ (non-O.R.) and the claim groups medically to cellulitis without MCC; difference -9,163.26.
   - The work **agrees**
5. Increases: 118219 billed 418, assigned 415: laparoscopic attempt converted to open, so 0FT44ZZ becomes 0FT40ZZ plus 0FJ44ZZ (Z53.31 may be added), N17.9 is the CC; difference +4,231.79. 118561 billed 788, assigned 785: bilateral salpingectomy for sterilization was not reported, add 0UT70ZZ and Z30.2; difference +997.97.
   - The work **agrees**
6. Amounts, base rate x ERHP weight, billed / assigned / difference: Foothills 202,562.13 / 123,125.39 / -79,436.74; Malheur Valley 64,262.93 / 66,560.48 / +2,297.55; Umatilla River 76,317.55 / 67,154.29 / -9,163.26; batch 343,142.61 / 256,840.16 / -86,302.45.
   - The work **agrees**
7. Case-mix index billed / assigned: Foothills 2.8510 / 1.7329; Malheur Valley 1.1037 / 1.1432; Umatilla River 1.6751 / 1.4740; batch 1.8910 / 1.4483. DRGs changed: Foothills 4 of 5, Malheur Valley 3 of 5, Umatilla River 1 of 4, batch 8 of 14 (6 lower, 2 higher).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
