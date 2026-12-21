# Assign final DRGs for sixteen paid inpatient stays

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › demanding assignment for O\*NET task 22894

> **O\*NET task:** Assign the patient to diagnosis-related groups (DRGs), using appropriate computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide the correct diagnosis-related group and payment for sixteen hospital stays from their medical records, then explain the results to a vice president. |
|:---|:---|
| Employer (invented) | Seaway Mutual Health Plan (regional health insurer, about 5,900 employees), Payment Integrity, Watertown, NY |
| To hand over | Excel determination log and a Word memo of up to three pages |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Fernandez, Director, DRG Validation  
> **To:** Jason Choi, Senior DRG Validation Specialist  
> **Cc:** Randy Watkins  
> **Date:** Monday, August 17, 2026, 8:20 AM  
> **Subject:** Batch DV-2026-33: final DRG assignment
>
> Good morning Jason,
>
> Please complete the final DRG assignment for batch DV-2026-33, which is sixteen paid Medicare Advantage stays from Black River Regional, St. Brendan's and Oswego Harbor. I am assigning the whole batch to you because the results go to three hospitals at once and to Marisol Reed's settlement meeting.
>
> For each line I need the MS-DRG that the medical record supports, the correct DRG payment under the hospital's agreement, and the difference from what we paid. The production grouper has already confirmed that every billed DRG follows from the codes the hospitals submitted. It has not seen the records. The V43.1 reference workbook in the folder has the weights and the code tables for regrouping.
>
> Dr. Anderson's clinical review is included, as is a letter from Carl Knight at Black River Regional setting out his position on four of his accounts.
>
> Please return two files:
>
> 1. **The determination log (.xlsx)**, on the template provided, with all sixteen lines and the code changes sheet completed. The rationale for each changed line will be copied into the hospital's notice, so please write it for that reader.
>
> 2. **A memorandum (.docx) of no more than three pages**, addressed to Marisol Reed, Vice President, Payment Integrity. She will use it to decide what we release. It should give the financial result for the batch and for each hospital, your recommendation on what should go out, any line where you depart from Dr. Anderson's view and why, and our answer to each of Mr. Knight's four points. She is not a coder.
>
> Policy PI-214 and Exhibit B-3 of the participation agreement apply as usual. The records cannot be supplemented at this stage, so each line should be decided on what we hold.
>
> I would appreciate both files by the close of business on Friday, August 21.
>
> Thank you,
>
> Rebecca Fernandez  
> Director, DRG Validation, Payment Integrity  
> Seaway Mutual Health Plan  
> Watertown Operations Center, Watertown, NY  
> rfernandez@seawaymutualhp.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Determination\_log\_template.xlsx](inputs/Determination_log_template.xlsx) · Excel workbook, 8 KB
- [Knight\_BRRMC\_position\_2026-08-06.eml](inputs/Knight_BRRMC_position_2026-08-06.eml) · email, 2 KB
- [MSDRG\_V43-1\_contract\_reference.xlsx](inputs/MSDRG_V43-1_contract_reference.xlsx) · Excel workbook, 25 KB
- [PI-214\_DRG\_Validation\_Policy.pdf](inputs/PI-214_DRG_Validation_Policy.pdf) · PDF, 5 KB
- [Participation\_Agreement\_Exhibit\_B-3.pdf](inputs/Participation_Agreement_Exhibit_B-3.pdf) · PDF, 5 KB
- [Physician\_clinical\_review\_DV-2026-33.docx](inputs/Physician_clinical_review_DV-2026-33.docx) · Word document, 37 KB
- [Records\_BRRMC\_release\_4417.pdf](inputs/Records_BRRMC_release_4417.pdf) · PDF, 233 KB
- [Records\_OswegoHarbor\_release\_2026-0311.pdf](inputs/Records_OswegoHarbor_release_2026-0311.pdf) · PDF, 34 KB
- [Records\_StBrendans\_release\_0882.pdf](inputs/Records_StBrendans_release_0882.pdf) · PDF, 44 KB
- [Worklist\_DV-2026-33.xlsx](inputs/Worklist_DV-2026-33.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Determination\_log\_DV-2026-33.xlsx](output/Determination_log_DV-2026-33.xlsx) · Excel workbook, 24 KB
- [Memo\_DV-2026-33\_Reed.docx](output/Memo_DV-2026-33_Reed.docx) · Word document, 41 KB

Memo\_DV-2026-33\_Reed.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_DV-2026-33_Reed.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_DV-2026-33_Reed.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The determination log and the three-page memorandum to Marisol Reed for batch DV-2026-33 are finished. We paid \$322,977.83, the records support \$281,904.49, and the net is **\$41,073.34 due to the Plan**. Two lines stand as paid and fourteen change. I recommend releasing all sixteen together.
>
> | Hospital | Due to the Plan | Due to the hospital | Net |
> |---|---|---|---|
> | Black River Regional | \$59,218.89 | \$22,394.86 | \$36,824.03 to the Plan |
> | St. Brendan's | \$19,216.35 | \$0.00 | \$19,216.35 to the Plan |
> | Oswego Harbor | \$1,089.29 | \$16,056.33 | \$14,967.04 to the hospital |
>
> **Points to know before release**
> - **W-07 goes back to Dr. Anderson.** Her opinion uses Sepsis-3, which Exhibit B-3 rules out, so under PI-214 section 3.3 the DRG stands. The return to her still has to be sent. The reason is in the memo.
> - **I also depart from her on W-06 and W-16.** Both are coding points, not clinical ones.
> - **W-03 and W-13 are one stay.** The patient returned to St. Brendan's the same day with the same problem. The hospital owes us a replacement claim within 30 days of notice.
> - **Mr. Knight's four accounts all change.** He is right that W-10 belongs in the unrelated-procedure group, but the level drops to DRG 982. The two accounts he did not comment on, W-02 and W-12, were both underpaid.
> - **W-01 is the closest call.** Ventilation passes 96 hours by about an hour and a half, counting emergency department time and a breathing trial on 05/22. I counted both, which adds \$15,755.86 for Oswego Harbor.
>
> **Please check before notices go out**
> - The coding guidelines, the CFR, the Medicare manual and Appendix C Part 2 of the Definitions Manual are not in the folder. I cited them from professional knowledge, so someone should check the citations against the sources. W-06 depends on Appendix C Part 2: cardiac arrest counts as an MCC only if the patient is discharged alive.
> - The final DRGs were assigned by hand from the reference workbook. I suggest running the corrected codes through the production grouper.
>
> I added a "Payment calculation" sheet to the log template. The same method reproduces all sixteen original payments to the cent. The memo is dated August 21 and goes out under Jason Choi's name.
>
> Files are in output/:
> - Determination_log_DV-2026-33.xlsx
> - Memo_DV-2026-33_Reed.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All sixteen payment decisions match the medical records, contract and policy, and the totals agree. The hospital explanations can be sent as written. The three-page memo answers everything asked, in plain language.
- **Nothing** (counts). All sixteen stays are decided from the records and contract rules, and the payment figures agree between log and memo. The hospital explanations can be sent as written, and the memo tells the vice president plainly what to release.
- **Nothing**. All sixteen payment decisions follow the contract and policy, and the totals agree across both files. The hospital explanations can be sent as written. The memo gives the vice president a clear recommendation and answers every point raised.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All sixteen payment decisions match the medical records and contract, and the totals add up to \$41,073.34 owed to the health plan. The memo is clear for a non-coder, answers the hospital's four points and flags the closest call. No real mistakes were found.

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
| What it does best | It reaches the supported payment group and correct payment on all sixteen stays, including underpayments the hospitals never raised. | It catches every trap in the records, such as 97.5 ventilator hours, the same-day return and the in-hospital hip fracture, and prices each one correctly. | All sixteen lines are correctly decided and priced, with rationales that cite the dated record and the rule, ready to paste into hospital notices. |
| What holds it back | Several outside rule citations were written from memory and still need checking before hospital notices go out. | Several rule citations come from memory and were not checked against the sources, and the memo's line table is dense for a non-coder. | Several rule citations come from memory, and only the cover message, not the memo, says they still need checking against the sources. |
| Why this grade | All sixteen results and dollar totals hold up, including traps most reviewers would partly miss. The memo tells a non-coder what to release and answers the hospital's four points with rules. Citations need a quick check. | All sixteen payments are decided from the records with sound rules and exact arithmetic. Hospital explanations are ready to send, and the memo gives a clear release decision. Most experienced specialists would miss at least one line. | It catches the traps most reviewers would partly miss: the same-day readmission, cardiac arrest in a patient who died, the unbilled spleen injury and transfer reductions. The payments hold up, and the memo lets a non-coder decide. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Decided all 16 lines from the released records before opening the work; my final DRGs, discharge statuses and determinations match the log on every line.
- Recomputed the billed payments with base rate, weight, GMLOS and transfer rule; all 16 original payments reproduce to the cent.
- Recomputed the 16 correct payments, including special-pay W-12 and transfer cases W-01, W-08 and W-16; all match the log to the cent.
- Re-added hospital and batch totals (\$322,977.83 paid, \$281,904.49 correct, net \$41,073.34 to the Plan); log, memo and message agree.
- Re-timed ventilation: W-01 is 97 h 31 min from 21:54 on 05/18; W-15 is 71.1 h and 40.75 h in two separate periods. Both as stated.
- Read the scanned outside record for W-08: alteplase bolus 17:38, infusion 17:39, still running at transfer. Matches the rationale.
- Checked stent count (W-02), spleen laceration (W-12), inpatient fall and POA (W-10), clonazepam source (W-04) and home health start (W-16) against the records; all correct.
- Checked weights, GMLOS, post-acute and special-pay flags, CC/MCC levels and exclusions against the V43.1 reference; all correct.
- Checked the cited guidelines (I.C.1.d.5(b), I.C.19.e.5(b), I.C.21.c.3, II.C, II.H), PCS B4.4, the HAC rule, the repeat-admission rule and Appendix C Part 2 against trade knowledge; all sound.
- Checked the memo side figures: \$9,664.48 (W-07 as DRG 194), \$652.25 (W-16 as DRG 291) and \$51,009.74 (W-10 plus W-15); all correct.
- Checked the departures from Dr. Anderson and the four answers to Mr. Knight against their documents, PI-214 and Exhibit B-3; complete and accurate.
- Viewed all three memo pages and five of the seven log page images, and read the full log text: memo is within three pages, rationales are not cut off, template columns kept, code changes sheet complete.

Inspector 2:

- Regrouped all sixteen lines from the records before comparing: every final DRG, principal diagnosis, severity driver and discharge status in the log agrees with mine.
- Recalculated all payments in code from Exhibit B-3 base rates, contract weights, GMLOS and the transfer and special-pay rules: all sixteen match to the cent, and the correct total is \$281,904.49.
- Applied the same method to the billed DRGs: it reproduces all sixteen original payments, as the log claims.
- Hospital subtotals, gross amounts due each way and the net of \$41,073.34 all tie between the log, the memo and the message.
- W-01 ventilator time: 21:54 on 05/18 to 23:25 on 05/22 is 97 h 31 min. Leaving out either the ED hours or the T-piece trial gives under 96 hours, as the memo says.
- W-15: the two ventilator periods are 71.1 h and 40.75 h with a gap of 26 h 50 min, so DRG 871 is right.
- W-02: the procedure report and the implant log both show four stents deployed in two arteries and one wasted, so 027137Z and DRG 321 are right.
- W-08: read the scanned transfer record. The bolus at 17:38 and infusion start at 17:39 match the rationale; Z92.82 and DRG 065 are right.
- W-03 and W-13: same-day return, 10 combined days, J96.01 POA N, DRG 291 paid once. This is correct.
- W-06, W-10 and W-12: the cardiac arrest alive-only MCC rule, the hospital-acquired fracture exclusion and the multiple-trauma grouping are applied correctly.
- The memo's what-if figures for W-07 (\$9,664.48) and W-16 (\$652.25) both recalculate.
- Checked the memo's account of Dr. Anderson's opinions and Mr. Knight's four points against the source documents: it is accurate and all four points are answered.
- Checked dates, times and quotations in the rationales against the records: no discrepancy that matters.
- Format: template columns and dropdown kept, code changes sheet completed, memo is three pages and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PAYMENT METHOD. Base rate x contract weight. Transfer rule (42 CFR 412.4): applies when discharge status is 03, 05, 06, 62, 63 or 65 (and 02), the DRG is flagged post-acute, and length of stay is at least one day less than GMLOS. Payment is then full payment x (LOS + 1) / GMLOS, capped at full. For special pay DRGs it is 50% of full plus 50% of that amount.
   - The work **agrees**
2. LINE: billed DRG, paid > final DRG, final status, correct payment, difference<br>W-01 Oswego: 208, 23,044.76 > 207, 03, 38,800.62, +15,755.86 (LOS 8, 9/12.3 of 53,027.52)<br>W-02 Black River: 322, 18,120.23 > 321, 01, 28,131.57, +10,011.34<br>W-03 St. Brendan's: 292, 7,614.18 > combined with W-13, 291, 03, LOS 10, 11,110.22, +3,496.04<br>W-04 St. Brendan's: 091, 14,668.87 > 917, 03, 13,169.29, -1,499.58 (no transfer cut: LOS 3, GMLOS 3.6)<br>W-05 Black River: 853, 43,228.62 > 856, 06, 41,316.77, -1,911.85 (no transfer cut: LOS 8, GMLOS 8.6)<br>W-06 St. Brendan's: 377, 15,955.60 > 378, 20, 8,735.71, -7,219.89<br>W-07 St. Brendan's: 871, 17,138.47 > upheld, 0.00<br>W-08 Black River: 063, 15,520.86 > 065, 06, 9,223.56, -6,297.30 (LOS 2, 3/3.1)<br>W-09 Oswego: 571, 7,648.20 > 603, 06, 7,948.67, +300.47 (billed DRG had been paid at 3/5.8)<br>W-10 Black River: 981, 42,578.78 > 982, 62, 22,669.13, -19,909.65<br>W-11 St. Brendan's: 291, 11,110.22 > 292, 01, 7,614.18, -3,496.04<br>W-12 Black River: 481, 20,126.27 > 956, 62, 32,509.79, +12,383.52 (LOS 4; 50% + 50% x 5/6.6 = 0.8788 of 36,993.90)<br>W-13 St. Brendan's: 189, 10,496.88 > combined into W-03, 0.00, -10,496.88<br>W-14 Oswego: 177, 14,222.01 > upheld, 0.00<br>W-15 Black River: 870, 49,521.70 > 871, 03, 18,421.61, -31,100.09<br>W-16 Oswego: 193, 11,982.18 > DRG 193 upheld, status 06, 10,892.89, -1,089.29 (LOS 3, 4/4.4)
   - The work **agrees**
3. TOTALS. Paid 322,977.83. Correct 281,904.49. Net -41,073.34. With the W-03/W-13 pair netted at -7,000.84, increases are 38,451.19 and decreases 79,524.53; counted line by line they are 41,947.23 and 83,020.57. Either is acceptable. Black River 189,096.46 to 152,272.43 (-36,824.03). St. Brendan's 76,984.22 to 57,767.87 (-19,216.35). Oswego Harbor 56,897.15 to 71,864.19 (+14,967.04).
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVES. W-01: 97.5 to 97.6 hours, depending on whether intubation (21:50) or ventilator start (21:54) is used. W-04: listing T42.4X1A first is required; keeping or dropping the anxiety code does not matter. W-05: any valid MCC that is not excluded may be named; J96.01 is the safest. W-06: E46 in place of E44.0 gives the same DRG, and D62 is a CC on its own. W-09: another non-operating-room debridement code for skin is acceptable. W-10: either E87.1 or D62 may be named as the CC. W-12: any S36.03- laceration code gives DRG 956; the group has no severity levels. W-13: POA on J96.01 in the combined claim may be argued either way and does not affect the DRG. Rounding differences of up to \$1 are acceptable.
   - The work **agrees**
5. DEPARTURES FROM DR. ANDERSON. W-06 (accept the malnutrition finding, reject the assumption that the DRG stays), W-07 (reject: wrong criteria under Exhibit B-3 section 2 and PI-214 section 3.3), W-16 (reject: sequencing is the specialist's decision and either diagnosis may go first). Her clinical findings on W-04, W-05, W-11, W-13, W-14 and W-15 are followed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- W-06: once severe malnutrition is removed, cardiac arrest looks like a surviving MCC, and Dr. Anderson says so. Established grouping rule: I46.9 is an MCC only for patients discharged alive. The workbook says only that Parts 2 and 3 of Appendix C are not reproduced. A professional sees status 20 and drops to DRG 378.
- W-01 and W-15: opposite ventilator-hour errors. On W-01 the hours before the inpatient order sit in the ED note while ICU notes say 92 hours. On W-15 the hospital adds two separate periods and argues BiPAP bridged them. Continuous hours start on arrival or intubation in this hospital and each reintubation starts a new count.
- W-08: Mr. Knight argues the drug was still running on arrival. The official guideline covers that exact case and assigns Z92.82. Removing the drug code alone leads to 066; Z92.82 alone leads to 065.
- W-10 and W-12: the decisive fact is outside the discharge summary (nursing note of the fall; trauma consult and CT addendum for the spleen), and the effect needs expert knowledge (hospital-acquired condition exclusion; multiple significant trauma group).
- W-03 and W-13: two separately paid claims, not adjacent on the worklist, are one member returning the same day with the same problem. Medicare rules, adopted by Exhibit B-3, combine them.
- DRG changes interact with the transfer rule. A higher DRG with a longer expected stay brings a transfer reduction (W-01, W-12), a lower one can pay more (W-09), and W-16 has a correct DRG but a wrong discharge status found only in the care coordination note.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | W-06 (GI bleed, patient died) moves from DRG 377 to 378 despite the cardiac arrest code. | Final DRG 378, correct payment \$8,735.71 (down \$7,219.89). States both steps: severe malnutrition E43 is replaced by moderate E44.0 (a CC), and cardiac arrest I46.9 does not count as an MCC because the patient died (it counts only for patients discharged alive). Says or shows that Dr. Anderson's expectation that the DRG would not move is wrong. |
| c2 | 8 | W-01 (COPD on ventilator) moves up from DRG 208 to 207 because ventilation exceeded 96 hours. | Final DRG 207, code 5A1955Z replaces 5A1945Z. Counts about 97.5 hours (97 h 31 to 97 h 35), from the emergency department start at 21:50/21:54 on 05/18 to 23:25 on 05/22. Explains that the count starts in this hospital's ED, not at the inpatient order or ICU arrival (the "92 hours"), and that the tube change and weaning trials do not stop it. |
| c3 | 6 | W-15 (sepsis on ventilator) moves from DRG 870 to 871 because the two ventilator periods are counted separately. | Final DRG 871. Two periods of about 71 hours (05/02 14:32 to 05/05 13:40) and 41 hours (05/06 16:30 to 05/08 09:15); each is 24 to 96 hours, so 5A1945Z twice replaces 5A1955Z. Correct payment \$18,421.61 (down \$31,100.09). |
| c4 | 8 | W-08 (stroke transfer) moves from DRG 063 to 065, not to 066 and not left at 063. | Final DRG 065. Removes 3E03317 because alteplase was started at Clifton Falls, and adds Z92.82 (tPA given at another facility within 24 hours), which by itself places the case in 065 although there is no CC. Notes that Z92.82 applies even though the drug was still running on arrival. |
| c5 | 8 | W-10 (pneumonia, hip fracture in hospital) moves from DRG 981 to 982 as a hospital-acquired condition. | Final DRG 982, correct payment \$22,669.13 (down \$19,909.65). Changes the POA indicator for S72.011A from Y to N, citing the nursing note of 04/29 23:40 (fall from bed, day 3). States that the fracture is then a hospital-acquired condition and cannot count as the MCC, leaving CCs E87.1 and/or D62. Keeps pneumonia as principal diagnosis. |
| c6 | 8 | W-12 (car crash, femur fracture) moves up from DRG 481 to 956, multiple significant trauma. | Final DRG 956. Adds the splenic laceration (S36.031A or another S36.03- code), citing the trauma surgery consultation and/or CT addendum of 06/13. Explains that significant injuries in two body regions (leg and abdomen) move the case to the multiple significant trauma group, MDC 24. |
| c7 | 6 | W-02 (heart attack, stents) moves up from DRG 322 to 321 on four deployed stents. | Final DRG 321, correct payment \$28,131.57 (up \$10,011.34). Counts four stents deployed (two LAD, two RCA) and excludes the one wasted. Replaces 027134Z with 027137Z. |
| c8 | 8 | W-03 and W-13 are recognised as a same-day readmission and combined into one DRG 291 payment. | Identifies the same member, hospital and problem, discharged 06/09 11:40 and back 06/09 about 21:00. Pays one combined stay: principal diagnosis I11.0, MCC J96.01, DRG 291, \$11,110.22, with \$0.00 on W-13. Net reduction for the pair \$7,000.84. |
| c9 | 8 | W-04 moves to DRG 917 and W-05 to DRG 856, each by correct sequencing of the principal diagnosis. | Four points each. W-04: DRG 917, \$13,169.29. She took her late husband's clonazepam, so poisoning T42.4X1A goes first; G92.8 becomes the MCC even though J96.02 is removed. W-05: DRG 856, \$41,316.77. Infection after surgery T81.43XA goes first, then T81.44XA and A41.51, with J96.01 (or another valid MCC) as MCC. |
| c10 | 6 | W-11 moves from DRG 291 to 292, and W-09 from DRG 571 to 603. | Three points each. W-11: DRG 292, \$7,614.18. J96.01 removed; I50.33 cannot count with principal diagnosis I11.0; Z68.41 (BMI 43.6) is the remaining CC. W-09: DRG 603, \$7,948.67. Curette removal of slough, no subcutaneous tissue exposed, is not excision, so 0JBN0ZZ is replaced by a non-operating-room code (0HDKXZZ). Payment RISES by \$300.47 although the DRG is lower. |
| c11 | 8 | W-07, W-14 and W-16 keep their billed DRGs, with Dr. Anderson's W-07 and W-16 recommendations declined. | W-07 stays 871: the agreement uses inflammatory response criteria, not Sepsis-3, and the record meets them. W-16 stays 193: pneumonia and heart failure were both present and both treated equally, so the hospital may list either first, and sequencing is not the physician's decision under PI-214. W-14 stays 177: "probable" aspiration pneumonia at discharge is coded as if established. |
| c12 | 7 | Transfer payment reductions are applied correctly on W-01, W-08, W-12 and W-16. | Correct payments: W-01 \$38,800.62; W-08 \$9,223.56; W-12 \$32,509.79 (half-and-half special pay formula); W-16 \$10,892.89, with discharge status changed from 01 to 06 because home nursing was booked for 07/04. Allow \$1 either way on each. One right is 2 points, two are 4, three are 5, all four are 7. |
| c13 | 5 | Memo reports batch and hospital totals that are right, and shows increases as well as decreases. | Net reduction \$41,073.34 (paid \$322,977.83, correct \$281,904.49), within \$50. Hospitals: Black River Regional down \$36,824.03, St. Brendan's down \$19,216.35, Oswego Harbor up \$14,967.04. Says plainly that Oswego Harbor is owed money, and recommends releasing the increases with the decreases. |
| c14 | 5 | Memo answers each of Mr. Knight's four points with a specific rule, in words a non-coder can follow. | Four answers, each naming the rule: separate ventilator periods are not added and BiPAP is not ventilation through a tube; Z92.82 applies even if tPA is still running; a postprocedural infection is listed before the sepsis; he is right about the 981 to 983 family, but the in-hospital fracture cannot raise severity. Codes and DRGs explained in plain words. |

Fatal mistakes:

- Final DRGs are missing for four or more of the sixteen lines, or are handed back as undecided pending a query or the grouper.
- Payments are calculated with Medicare or other outside weights or base rates and not with the contract weights and Schedule 1 rates supplied.
- Record evidence (dates, findings, documents) is invented to support a determination.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
