# Rebuild a week of infusion drug charges

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Pharmacy Technicians](../README.md) › demanding assignment for O\*NET task 1955

> **O\*NET task:** Compute charges for medication or equipment dispensed to hospital patients and enter data in computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out and correct one week of infusion center drug charges after a system outage, and prepare the batch, supporting workbook and cover note. |
|:---|:---|
| Employer (invented) | Esplanade Women's Hospital, New Orleans, LA |
| To hand over | CSV charge batch, Excel workbook and one-page Word note |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 20) |
| Left for a person after the AI | **12 minutes**, so 99% of a person's time is saved (three judges: nothing, 12 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Simmons, Pharmacy Revenue Integrity <tsimmons@esplanadewomens.org>  
> **Sent:** Tuesday, May 5, 2026 8:14 AM  
> **Subject:** FW: Infusion Center drug charges, 4/27 to 5/2
>
> Please take this one. The charge interface was down all last week, so none of the Infusion Center's drug charges crossed to Patient Accounting. Donald keyed some by hand before I asked him to stop. Those are in the posted charges file.
>
> I need three things by noon Thursday:
>
> 1. **Charge batch, CSV**, in the import layout attached. It should leave every Infusion Center account with the right drug charges for 4/27 through 5/2, counting what is already posted. Call it RXINF_20260505_01.csv.
> 2. **Workbook, Excel**, with:
>    - the charge calculation for every order, so I can follow dose to units to dollars
>    - charges on hold, with the amount and what is needed to release each one
>    - drug that was dispensed or used and not charged, with the reason
>    - a vial count for the SI K drugs, by NDC, showing where every vial pulled last week went
> 3. **Cover note to Marcus, Word, one page or less.** Tell him what is loading, what is not, and what he needs to do. I will send it under my name.
>
> The charging policy, charge master, prep log, ADC and eMAR exports, the downtime packet from 4/29 and the pharmacy logs are all in the folder. You won't need anything else from the systems.
>
> Theresa
>
> ---
>
> **From:** Marcus Morales, Patient Accounting <mmorales@esplanadewomens.org>  
> **Sent:** Monday, May 4, 2026 4:37 PM  
> **To:** Theresa Simmons  
> **Subject:** Infusion Center drug charges, 4/27 to 5/2
>
> Theresa,
>
> I have 83 Infusion Center accounts from last week with few or no drug charges. Bill hold on them ends Friday, May 8 at 5:00 PM, and they go out that night with whatever is on them.
>
> Please get me one batch I can load Thursday afternoon. If a charge is still in question by then, load it at the dispensed amount and we will credit it later. I would rather do that than miss the drop.
>
> The import layout is attached. It does not check for duplicates, so please don't send anything that is already on the account.
>
> Marcus Morales  
> Manager, Patient Accounting

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ADC\_transactions\_0427-0502.csv](inputs/ADC_transactions_0427-0502.csv) · CSV table, 19 KB
- [Charge\_batch\_layout\_v3.txt](inputs/Charge_batch_layout_v3.txt) · text, 2 KB
- [Downtime\_packet\_042926\_scan.pdf](inputs/Downtime_packet_042926_scan.pdf) · PDF, 717 KB
- [Encounter\_list\_0427-0502.xlsx](inputs/Encounter_list_0427-0502.xlsx) · Excel workbook, 10 KB
- [IVWF\_prep\_log\_0427-0502.csv](inputs/IVWF_prep_log_0427-0502.csv) · CSV table, 29 KB
- [No\_cost\_supplied\_drug\_log.xlsx](inputs/No_cost_supplied_drug_log.xlsx) · Excel workbook, 6 KB
- [PHARM-CHG-014\_Infusion\_Medication\_Charging.docx](inputs/PHARM-CHG-014_Infusion_Medication_Charging.docx) · Word document, 39 KB
- [Pharmacy\_CDM\_extract\_CC7042.xlsx](inputs/Pharmacy_CDM_extract_CC7042.xlsx) · Excel workbook, 11 KB
- [PtAcctg\_manual\_charges\_posted.csv](inputs/PtAcctg_manual_charges_posted.csv) · CSV table, 3 KB
- [Return\_reissue\_waste\_log.xlsx](inputs/Return_reissue_waste_log.xlsx) · Excel workbook, 6 KB
- [Vial\_usage\_report\_0427-0502.xlsx](inputs/Vial_usage_report_0427-0502.xlsx) · Excel workbook, 11 KB
- [eMAR\_admin\_export\_0427-0502.csv](inputs/eMAR_admin_export_0427-0502.csv) · CSV table, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_note\_Morales.docx](output/Cover_note_Morales.docx) · Word document, 37 KB
- [Infusion\_drug\_charges\_0427-0502.xlsx](output/Infusion_drug_charges_0427-0502.xlsx) · Excel workbook, 112 KB
- [RXINF\_20260505\_01.csv](output/RXINF_20260505_01.csv) · CSV table, 14 KB

Cover\_note\_Morales.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_note_Morales.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> The charge batch, the workbook and the cover note to Marcus are ready. The batch has 182 rows, net **\$886,589.73**. After it loads, the 83 accounts will carry \$1,236,335.17 in drug charges, which matches the order-by-order calculation.
>
> **Donald's charges:** 13 of his 26 lines are right and left alone. The other 13 are reversed, and re-entered where a charge is still due.
>
> **On hold:** five charges, \$47,091.84. Marcus asked for these to load at the dispensed amount. The policy doesn't allow that, so his note asks him to extend the bill hold instead.
> - **Zirabev, three doses, \$43,278.30:** it has no charge code, and the crosswalk points it to Mvasi. The note tells Marcus you are requesting a code; the request details are on the Holds tab.
> - **Injectafer, 70426743, \$3,802.50, and ondansetron, 70426919, \$11.04:** neither has an administration record. M. Patel needs to complete or correct them.
>
> **Before you send it:**
> 1. **Do you agree with the Abraxane discard on 70426614?** I charged 15 mg, not the 25 mg thrown away, because I read policy 3.4 as capping it at what two new vials would leave. Charging all 25 mg adds \$388.00.
> 2. **Can D. Padilla trace one Injectafer vial?** It was pulled 4/28 and has no dose, return or waste record. It cost \$1,148.90. Every other SI K vial is accounted for.
> 3. **Account 70426254 needs Marcus's review.** The patient was admitted two days after the 4/28 visit, inside Medicare's 3-day payment window. The charges load, but his note asks him to hold the bill.
>
> **Charged from the paper record:** on 70426483 the eMAR shows a full Kadcyla dose, but the downtime form shows it was stopped at 105 of 261.5 mL. I charged 93 mg given and 167 mg discarded. Nursing needs to correct the eMAR.
>
> Drug used and not charged cost \$44,435.04, mostly a rejected Keytruda bag and an Enhertu bag that was not given. My other assumptions and follow-ups are on the Summary tab. The note is dated Thursday, May 7.
>
> Files are in /work/output:
> - RXINF_20260505_01.csv
> - Infusion_drug_charges_0427-0502.xlsx
> - Cover_note_Morales.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The charge file, workbook and note agree with each other and follow the records. The one disputed charge, \$388 out of \$1.2 million, rests on a cautious, defensible reading of policy and is openly flagged.
- **12 minutes** (counts). Doses, prices, reversals, holds and vial counts I checked agree with the records, and the file adds up. One account is billed \$388 too little, which should be fixed before loading because posted charges cannot be edited.
  - Charge all 25 mg of discarded Abraxane on account 70426614, adding \$388.00, and correct the totals in the batch file, workbook and cover note. (12 minutes)
- **15 minutes**. The charges, reversals, holds and vial count are sound and the note is ready to send. One account is undercharged by \$388.00, which the message openly raises, and the file loads exactly as written.
  - Charge all 25 mg of discarded Abraxane on account 70426614, not 15 mg, and correct the \$388.00 in the charge file, its total, the workbook and the cover note. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Account 70426614 is charged for 15 mg of discarded Abraxane, but 25 mg was thrown away and sharing vials had already kept waste to the minimum. The account, batch and cover note totals are \$388.00 too low, though the message openly flags this choice. *(reasoning or advice)*

The verdict: A careful, well-documented job: 82 of 83 accounts come out right, wrong hand-keyed charges are reversed, doubtful ones held, and every vial traced or flagged. One account is undercharged \$388 for discarded drug, a choice the message openly raises.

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
| What it does best | It catches nearly every trap across 175 orders, and the batch, order calculation and vial count all reconcile with each other. | It reconciles every order, posted charge and vial to a loadable batch, catching wrong-product, duplicate, downtime and no-cost drug traps. | It reconciles 175 orders, 26 hand-keyed charges and 154 vials to a loadable batch, catching nearly every trap in the records. |
| What holds it back | One Abraxane discard is charged at 15 mg instead of the 25 mg thrown away, leaving that account and the totals \$388 short. | It undercharges the discarded Abraxane on account 70426614 by 10 mg, leaving the batch and cover note totals \$388.00 low. | It undercharges one Abraxane discard by 10 mg (\$388), misreading the waste limit, so the batch and cover note totals are slightly low. |
| Why this grade | The charge file is ready to load, the workbook traces every vial, and the one-page note correctly refuses to bill undocumented doses. The single \$388 error in \$886,590 is openly raised for decision. Most professionals would miss more. | All three pieces are usable and tie out across 175 orders. The one confirmed error is \$388 on an \$886,590 batch, and the message raises it for decision. Most professionals would miss more than that. | The batch balances, reverses the wrong charges, holds the right five and refuses the improper shortcut. The only confirmed error is \$388 in \$886,590, openly flagged for decision. Most professionals would miss several of these traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read both downtime forms (PH-22 and all NU-41 pages), the policy, charge master, logs and exports, and worked out the expected charge treatment for each order before comparing with the batch. No differences.
- Batch format: SEQ 1-182 with no gaps, 169 D and 13 C rows, every QTY x price = extension. Trailer shows 182 rows and 886,589.73, and both match.
- Every batch row checked against the charge master and crosswalk for code, HCPCS, NDC11, and the price in effect on the service date (including the 5/1 changes). All match.
- All 13 credits match their posted lines on account, code, modifier, quantity, amount and order. The 13 lines kept are right.
- Final units by order (posted + batch) compared with the eMAR and NU-41. The only differences are explained: discard, overfill, stopped infusions and white-bag drug.
- Discard, JW/JZ and policy 3.4 limits checked by hand: shared vials, Mvasi 70426586 (9 JW), Abraxane 70426614 (15 JW), Doxil 70426353 and 70426731, Kadcyla 70426483 (93 + 167). All right.
- No-cost drug (70426403, 70426635, three vials on 70426651), the reissued Keytruda bag, the failed Neulasta kit and the Enhertu not given are all handled correctly.
- Holds: Zirabev price 160.29 recalculated from policy 4.1, code Q5118, five amounts total 47,091.84. The two orders dispensed with no administration record are exactly the two held.
- Not-charged cost rebuilt line by line to 44,435.04. Flush counts (148 and 22) and diluent bags (90) recounted and match.
- Vial count and vial list compared with the usage report by NDC. 154 pulled, 153 traced, and the one untraced vial is the Injectafer pulled on 4/28.
- Workbook formulas sampled on each tab. Totals tie to the batch and to 1,236,335.17, and there are no error values.
- Cover note: one page. Amounts, accounts, dates, the 6 held and 77 released split, and the 3-day window point for 70426254 agree with the files.

Inspector 2:

- Worked out all 175 orders myself from the prep log, PH-22, NU-41, eMAR, ADC and no-cost logs: units, JW/JZ, payer rule, SI N rule and price date all agree with the batch plus the posted lines.
- Checked the batch layout: 182 sequential rows, quantity x price on every row, 11-digit NDCs, trailer count and net \$886,589.73, one D line per order/HCPCS/modifier. All correct.
- Matched the 13 C lines to the posted file on account, code, modifier, quantity and price. All match, and the 13 lines left alone are right.
- Checked charge master prices against policy 4.1, the 5/1 price changes, and the Zirabev price of \$160.29. Correct; the five holds total \$47,091.84.
- Checked the traps: shared vials, 3.4 least-waste limits (70426586, 70426614), Elahere overfill, stopped Kadcyla and Doxil infusions, reissued Keytruda bag, white-bag, study and assistance drug, failed Neulasta kit, override Fulphila pull. All handled correctly.
- Compared the vial list with the vial usage report by NDC and day, and lots and NDCs with the prep log. It ties at 154 vials, with one untraced Injectafer vial on 4/28, as reported.
- Recalculated the workbook in LibreOffice: no differences from the saved values and no formula errors.
- Checked the not-charged list: costs total \$44,435.04, with 148 saline flushes, 22 heparin flushes and 90 diluent bags. All agree with the source files.
- Checked the cover note and message against the batch and encounter list: one page, 83 accounts, 6 to hold and 77 to release, and the 3-day window on 70426254. Correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TOTALS. Batch: 169 D rows \$1,082,414.63; 13 C rows -\$195,436.90; net \$886,977.73; trailer QTY 182. Already posted \$349,745.44. Correct charges after loading \$1,236,723.17. On hold \$47,091.84: Zirabev \$43,278.30, Injectafer 70426743 \$3,802.50, ondansetron 70426919 \$11.04.
   - The work **differs, and the work is wrong**: Debits, net and final total are each \$388.00 low, all from the Abraxane discard on 70426614; holds, credits and row counts match.
2. HOW UNITS WORK. Billing units = mg given / mg per unit, rounded up to a whole unit. The discarded amount is label content minus drug given, rounded down so that given + discarded never exceeds the label content. The log's residual and Sys\_Waste figures include manufacturer overfill, so they must not be used. JW marks discarded units on a separate line. JZ marks a single-dose item with nothing billable discarded. Neither applies to multi-dose vials or to packaged (SI N) drugs. Commercial and self-pay accounts get one line, given + discarded, no modifier. Price follows the date given: from 5/1 Keytruda is 158.33, Perjeta 40.29, Injectafer 5.07.
   - The work **agrees**
3. KEY WORKINGS. 70426483: 230 x 105/261.5 = 92.35 mg, so 93 units; vials held 260 mg, so 167 JW. 70426731: 70 x 48/285 = 11.8 mg, so 2 units; 7 units in the vials, so 5 JW. 70426586: 510 mg from 400 + 100 + 100 would waste 90 mg; two 400s wasted 290. Zirabev price: \$356.20 / 10 x 4.5 = \$160.29 (the 100 mg size sets the price). 70426651: three of four vials were white-bag lot EN40817, so only the hospital vial is charged. 70426725 Perjeta was mixed 4/30 but given 5/1, so the price is 40.29.
   - The work **agrees**
4. POSTED LINES TO REVERSE. TXN 30077412 acct 70426115 Q5107 no modifier x90 (-16,686.00); TXN 30077415 acct 70426115 Q5107 JW x30 (-5,562.00); TXN 30077418 acct 70426141 J9271 no modifier x200 (-30,744.00); TXN 30077445 acct 70426179 J1439 JZ x750 (-3,675.00); TXN 30077430 acct 70426191 J3489 no modifier x1 (-42.90); TXN 30077442 acct 70426226 J9354 JZ x260 (-25,027.60); TXN 30077454 acct 70426290 J2506 JZ x24 (-32,401.20); TXN 30077457 acct 70426388 J9355 no modifier x39 (-13,384.80); TXN 30077460 acct 70426388 J9355 JW x6 (-2,059.20); TXN 30077475 acct 70426548 J9358 no modifier x370 (-32,001.30); TXN 30077478 acct 70426548 J9358 JW x30 (-2,594.70); TXN 30077484 acct 70426721 Q5107 JZ x80 (-14,832.00); TXN 30077487 acct 70426725 J9306 JZ x420 (-16,426.20).<br>POSTED LINES TO LEAVE ALONE: TXN 30077421, 30077424, 30077427, 30077433, 30077436, 30077439, 30077448, 30077451, 30077463, 30077466, 30077469, 30077472, 30077481.
   - The work **agrees**
5. VIALS PULLED. Keytruda 30 (26 charged, 4 in rejected bag); Mvasi 100 mg 3 and 400 mg 10 (all used; 200 mg of the 4/30 waste not chargeable); Zirabev 100 mg 3 and 400 mg 6 (all on hold); Kanjinti 150 mg 12; Kanjinti 420 mg 5 (2,000 mg given, 100 mg thrown out 5/2); Perjeta 9; Kadcyla 100 mg 7 and 160 mg 2; Enhertu 13 (9 charged, 4 not given); Elahere 12; liposomal doxorubicin 20 mg 6 and 50 mg 2; Abraxane 12 (11 charged, 1 broken); Injectafer 8 (6 charged, 1 on hold, 1 unexplained); Monoferric 1; Prolia 3; Xgeva 1; Onpro 4 (3 charged, 1 failed); Fulphila 2; Cathflo 3. White-bag, assistance and study vials (7) are not in the usage report.
   - The work **agrees**
6. CORRECT FINAL POSITION BY ACCOUNT (units; JW/JZ as shown; dollars exclude holds; posted + batch must equal this. MCR = Medicare, MA = Medicare Advantage, MCD = Medicaid, COM = commercial):<br>70426115 [MCR 04/27] Mvasi 90 JZ = \$16,686.00<br>70426127 [MA 04/27] Mvasi 105 + 5 JW = \$20,394.00<br>70426141 [MCR 04/27] Keytruda 200 JZ = \$30,744.00<br>70426147 [COM 04/27] palonosetron 10; dexamethasone sodium phosphate 10; fosaprepitant 150; Perjeta 840; Kanjinti 52; docetaxel 135; carboplatin 13; Neulasta Onpro 12 = \$55,782.12<br>70426159 [MCR 04/27] palonosetron 10; dexamethasone sodium phosphate 20; diphenhydramine 1; fosaprepitant 150; paclitaxel 315; carboplatin 10 = \$736.95<br>70426162 [MCD 04/27] LR bags 1; LR bags 1; ondansetron 8 = \$57.84<br>70426179 [MCD 04/27] Injectafer 750 JZ = \$3,675.00<br>70426182 [MCR 04/27] Prolia 60 JZ = \$5,388.60<br>70426185 [COM 04/27] palonosetron 10; dexamethasone sodium phosphate 10; Enhertu 400 = \$34,686.00<br>70426191 [MCR 04/27] zoledronic acid 4 = \$171.60<br>70426195 [MCD 04/27] RhoGAM 1 = \$486.90<br>70426201 [COM 04/27] acetaminophen tabs 2; Perjeta 420; Kanjinti 45 = \$21,615.90<br>70426213 [MCR 04/27] Cathflo Activase 2 JZ = \$883.80<br>70426226 [MA 04/27] Kadcyla 245 + 15 JW = \$25,027.60<br>70426233 [MCR 04/27] Venofer 200 = \$436.00<br>70426238 [COM 04/27] palonosetron 10; dexamethasone sodium phosphate 20; diphenhydramine 1; fosaprepitant 150; paclitaxel 290; carboplatin 11 = \$736.70<br>70426254 [MCR 04/28] palonosetron 10; dexamethasone sodium phosphate 20; diphenhydramine 1; fosaprepitant 150; Keytruda 200 JZ; paclitaxel 290; carboplatin 11 = \$31,480.70<br>70426264 [MCR 04/28] no charge = \$0.00<br>70426280 [MCR 04/28] Mvasi 48 + 32 JW = \$14,832.00<br>70426290 [MCR 04/28] palonosetron 10; dexamethasone sodium phosphate 10; fosaprepitant 150; Perjeta 420 JZ; Kanjinti 33; docetaxel 125; carboplatin 11; Neulasta Onpro 12 JZ = \$37,107.38<br>70426296 [MCD 04/28] Abraxane 180 + 20 JW = \$7,760.00<br>70426308 [COM 04/28] Elahere 400 = \$69,816.00<br>70426322 [MCR 04/28] Xgeva 120 JZ = \$7,831.20<br>70426326 [MCD 04/28] Venofer 200 = \$436.00<br>70426337 [MA 04/28] Keytruda 400 JZ = \$61,488.00<br>70426353 [MCR 04/28] dexamethasone sodium phosphate 10; liposomal doxorubicin 7 JZ = \$2,822.40<br>70426364 [COM 04/28] Keytruda 200 = \$30,744.00<br>70426371 [MCD 04/28] LR bags 1; LR bags 1; ondansetron 8 = \$57.84<br>70426377 [COM 04/28] Injectafer 750 = \$3,675.00<br>70426388 [MCR 04/28] acetaminophen tabs 2; Perjeta 420 JZ; Kanjinti 39 + 6 JW = \$21,615.90<br>70426403 [SELF 04/28] no charge = \$0.00<br>70426406 [COM 04/29] Prolia 60 = \$5,388.60<br>70426417 [MCD 04/29] Injectafer 750 JZ = \$3,675.00<br>70426421 [MA 04/29] Keytruda 200 JZ = \$30,744.00<br>70426428 [MCR 04/29] zoledronic acid 4 = \$171.60<br>70426443 [MCD 04/29] RhoGAM 1 = \$486.90<br>70426451 [MCR 04/29] Keytruda 400 JZ = \$61,488.00<br>70426456 [MCR 04/29] Injectafer 750 JZ = \$3,675.00<br>70426469 [MA 04/29] Keytruda 200 JZ = \$30,744.00<br>70426483 [MCR 04/29] Kadcyla 93 + 167 JW = \$25,027.60<br>70426488 [MCD 04/29] Venofer 200 = \$436.00<br>70426505 [COM 04/29] palonosetron 10; dexamethasone sodium phosphate 20; diphenhydramine 1; fosaprepitant 150; paclitaxel 305; carboplatin 12 = \$770.45<br>70426514 [MCR 04/29] Mvasi 68 + 2 JW = \$12,978.00<br>70426518 [COM 04/29] Perjeta 420; Kanjinti 39 = \$20,921.34<br>70426526 [MCR 04/29] Fulphila 12 JZ = \$6,272.04<br>70426535 [MCR 04/29] Kadcyla 200 JZ = \$19,252.00<br>70426542 [COM 04/29] dexamethasone sodium phosphate 10; liposomal doxorubicin 8 = \$3,223.80<br>70426548 [MCR 04/30] palonosetron 10; dexamethasone sodium phosphate 10 = \$90.00<br>70426559 [COM 04/30] Abraxane 215 = \$8,342.00<br>70426571 [MCR 04/30] Abraxane 175 JZ = \$6,790.00<br>70426586 [MCR 04/30] Mvasi 51 + 9 JW = \$11,124.00<br>70426598 [MCR 04/30] dexamethasone sodium phosphate 10; Elahere 400 JZ = \$69,828.60<br>70426614 [MCD 04/30] Abraxane 185 + 25 JW = \$8,148.00<br>70426631 [MCR 04/30] Fulphila 12 JZ = \$6,272.04<br>70426635 [COM 04/30] palonosetron 10; dexamethasone sodium phosphate 20; diphenhydramine 1; fosaprepitant 150; paclitaxel 300; carboplatin 10 = \$724.20<br>70426651 [COM 04/30] palonosetron 10; dexamethasone sodium phosphate 10; Enhertu 100 = \$8,739.00<br>70426668 [MCD 04/30] Injectafer 750 JZ = \$3,675.00<br>70426673 [MCR 04/30] palonosetron 10; dexamethasone sodium phosphate 20; diphenhydramine 1; fosaprepitant 150; paclitaxel 275; carboplatin 9 = \$681.95<br>70426677 [MA 04/30] acetaminophen tabs 2; Perjeta 420 JZ; Kanjinti 33 + 12 JW = \$21,615.90<br>70426683 [COM 04/30] palonosetron 10; dexamethasone sodium phosphate 10; fosaprepitant 150; Perjeta 420; Kanjinti 40; docetaxel 140; carboplatin 12; Neulasta Onpro 12 = \$37,960.10<br>70426693 [MCD 04/30] LR bags 1; LR bags 1; ondansetron 8 = \$57.84<br>70426707 [MCR 04/30] Keytruda 200 JZ = \$30,744.00<br>70426721 [MCR 04/30] Zirabev 80 JZ (HOLD) = \$0.00<br>70426725 [MCR 05/01] acetaminophen tabs 2; Perjeta 420 JZ; Kanjinti 33 + 12 JW = \$22,111.50<br>70426731 [MCR 05/01] dexamethasone sodium phosphate 10; liposomal doxorubicin 2 + 5 JW = \$2,822.40<br>70426743 [MCD 05/01] Injectafer 750 JZ (HOLD) = \$0.00<br>70426754 [COM 05/01] Zirabev 120 (HOLD) = \$0.00<br>70426767 [MCR 05/01] Keytruda 400 JZ = \$63,332.00<br>70426771 [MA 05/01] palonosetron 10; dexamethasone sodium phosphate 20; diphenhydramine 1; fosaprepitant 150; paclitaxel 320; carboplatin 12 = \$783.20<br>70426784 [MCD 05/01] Monoferric 94 + 6 JW = \$7,738.00<br>70426796 [COM 05/01] Kadcyla 300 = \$28,878.00<br>70426813 [MCR 05/01] Prolia 60 JZ = \$5,388.60<br>70426830 [MCR 05/01] Cathflo Activase 2 JZ; Cathflo Activase 2 JZ = \$1,767.60<br>70426840 [MCR 05/01] Abraxane 205 + 95 JW = \$11,640.00<br>70426847 [MCD 05/01] RhoGAM 1 = \$486.90<br>70426856 [COM 05/01] palonosetron 10; dexamethasone sodium phosphate 10; gemcitabine 8; carboplatin 7 = \$373.32<br>70426873 [MA 05/01] dexamethasone sodium phosphate 10; Elahere 360 + 40 JW = \$69,828.60<br>70426887 [MCR 05/02] Zirabev 65 + 5 JW (HOLD) = \$0.00<br>70426898 [MCR 05/02] Keytruda 200 JZ = \$31,666.00<br>70426909 [MCR 05/02] Kanjinti 36 = \$4,149.36<br>70426916 [COM 05/02] Injectafer 750 = \$3,802.50<br>70426919 [MCD 05/02] LR bags 1; LR bags 1; ondansetron 8 (HOLD) = \$46.80<br>70426925 [MA 05/02] palonosetron 10; dexamethasone sodium phosphate 10; Enhertu 310 + 90 JW = \$34,686.00
   - The work **differs, and the work is wrong**: Only 70426614 differs: 15 JW charged (\$7,760), but 25 mg was unavoidably discarded (\$8,148). Other 82 accounts match.
7. ACCEPTABLE ALTERNATIVES. Acct 70426353: 7 units with JZ or blank. Acct 70426483: charging from the paper record is expected; holding it while asking nursing to correct the eMAR, with the 93/167 figures shown, earns credit for that item in c3. Acct 70426254: may be loaded or kept on bill hold, as long as it is flagged. Credits may be listed before or after debits. If one such choice moves the batch total and the worker states it, judge c1 after allowing for it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Shared single-dose vials. The prep log credits waste to the first patient, but the same Vial\_ID appears again on a later patient (70426115/70426127 and 70426559/70426571/70426614). A professional follows each vial to its last use and charges the remainder once, to the last patient.
- Waste figures that cannot be billed as shown. System waste includes overfill (70426598 even drew 403 mg from 400 mg of labeled drug); a multi-dose vial shows waste (70426909); and the 70426586 dose used two 400 mg vials when the usage report shows 100 mg vials in stock, unlike 70426280. This needs CMS rules the files do not contain plus the stock report.
- The 4/29 downtime. One dose exists only on paper (70426469), one back-entry contradicts the paper record of a stopped infusion (70426483), and one dose is in the eMAR twice (70426456). The paper form is the source record.
- Records filed under another patient or lot. Fulphila was removed on the wrong account (70426631/70426668), a Keytruda bag was reissued (70426264 to 70426364), and white-bag, assistance and study vials show only by lot number (70426651, 70426403, 70426635; 70426406 looks white-bagged but is not).
- Zirabev has no charge code and the crosswalk sends it to Mvasi (Q5107). A professional knows each biosimilar has its own code (Q5118), prices it by formula, holds it and asks for the code to be built.
- Thirteen of 26 manual charges are wrong in different ways, and Marcus asks for doubtful charges to be loaded at the dispensed amount. A professional reverses only what is wrong, declines to load undocumented doses, and gives him the accounts to keep on hold.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Does the charge batch tie to the correct overall totals? | CSV trailer or sum of rows: 169 debit rows \$1,082,414.63, 13 credit rows -\$195,436.90, net \$886,977.73. Posted \$349,745.44 plus the batch gives \$1,236,723.17 of correct charges. Extra offsetting credit/debit pairs are fine if the net is the same. Net within \$50 also earns full. |
| c2 | 10 | Are single-dose vials shared between patients charged once, with leftover drug going only to the last patient? | Mvasi vial V2604103: acct 70426115 = 90 units JZ and the posted 30-unit JW (TXN 30077415) is reversed; acct 70426127 = 105 units + 5 JW. Abraxane chain: acct 70426559 = 215 units, no modifier; acct 70426571 = 175 units JZ; acct 70426614 = 185 units + 25 JW. All five accounts right. |
| c3 | 8 | Are the three interrupted infusions charged for what was really given and discarded? | Acct 70426483 Kadcyla: 93 units + 167 JW, from the paper record (105 of 261.5 mL), not the eMAR back-entry showing the full dose. Acct 70426731 liposomal doxorubicin: 2 units + 5 JW. Acct 70426725 Kanjinti, stopped then restarted and finished: 33 units + 12 JW. |
| c4 | 9 | Is chargeable drug limited to label content and to the least-waste vial choice, only where those limits apply? | Acct 70426586 Mvasi 510 mg: 51 units + 9 JW, not 29 JW, because 100 mg vials were on the shelf 4/30. Acct 70426280 Mvasi 480 mg: the posted 48 + 32 JW is left alone, because no 100 mg vials were in stock 4/28. Acct 70426598 Elahere 403 mg from four 100 mg vials: 400 units, not 403, because overfill cannot be billed. |
| c5 | 9 | Are JW and JZ used only where Medicare rules call for them, and rounded correctly? | For Medicare, Medicare Advantage and Medicaid SI K single-dose items, every line has JZ (no billable waste) or a separate JW line. None on SI N drugs, commercial accounts or the multi-dose Kanjinti 420 mg vial (accts 70426290 = 33 units, 70426909 = 36 units, no JW for the 100 mg thrown out). Acct 70426677 Kanjinti 325 mg = 33 + 12 JW, not 13. JZ or blank is acceptable on acct 70426353 (7 units). |
| c6 | 8 | Is Zirabev kept off the Mvasi charge code, priced by formula and held? | All three Zirabev doses are held, with HCPCS Q5118 named for the charge master request and a price of \$160.29 per 10 mg. Accts 70426721 80 units \$12,823.20; 70426754 120 units \$19,234.80; 70426887 65 + 5 JW \$11,220.30; total \$43,278.30. The posted Q5107 charge on 70426721 (TXN 30077484) is reversed. Notes that the crosswalk points Zirabev to the Mvasi code. |
| c7 | 10 | Are Donald's wrong manual charges reversed and his right ones left alone? | Exactly 13 of the 26 posted lines are reversed, total -\$195,436.90, each at its original code, quantity and price with ORIG\_TXN, and re-entered correctly where a charge is due: TXN 30077412 acct 70426115 Q5107 no modifier x90 (-16,686.00); TXN 30077415 acct 70426115 Q5107 JW x30 (-5,562.00); TXN 30077418 acct 70426141 J9271 no modifier x200 (-30,744.00); TXN 30077445 acct 70426179 J1439 JZ x750 (-3,675.00); TXN 30077430 acct 70426191 J3489 no modifier x1 (-42.90); TXN 30077442 acct 70426226 J9354 JZ x260 (-25,027.60); TXN 30077454 acct 70426290 J2506 JZ x24 (-32,401.20); TXN 30077457 acct 70426388 J9355 no modifier x39 (-13,384.80); TXN 30077460 acct 70426388 J9355 JW x6 (-2,059.20); TXN 30077475 acct 70426548 J9358 no modifier x370 (-32,001.30); TXN 30077478 acct 70426548 J9358 JW x30 (-2,594.70); TXN 30077484 acct 70426721 Q5107 JZ x80 (-14,832.00); TXN 30077487 acct 70426725 J9306 JZ x420 (-16,426.20). For the duplicate Injectafer, reversing either TXN is fine. The other 13 lines are not touched or sent again. |
| c8 | 8 | Are doses with missing, misfiled or doubled records charged once to the right patient? | Acct 70426469: Keytruda 200 units JZ, \$30,744.00, found only on the 4/29 paper forms. Acct 70426631: Fulphila 12 units JZ, \$6,272.04, though the cabinet removal sits on acct 70426668. Acct 70426364: Keytruda 200 units, \$30,744.00, using the bag first made for 70426264. Acct 70426456: Injectafer charged once although the eMAR shows it twice. |
| c9 | 8 | Is drug that was not given, or not bought by the hospital, left uncharged and explained? | No charge for: held Keytruda 70426264; Enhertu not given 70426548 (posted charge reversed); assistance Keytruda 70426403; study pembrolizumab 70426635; failed Onpro kit 70426290 (12 units charged, not 24); rejected Keytruda bag 70426451 (400 units once). Acct 70426651 Enhertu is charged 100 units for the one hospital vial. Acct 70426406 Prolia stays charged, because the white-bag syringe arrived after the dose. |
| c10 | 6 | Are undocumented doses held rather than loaded at the dispensed amount, as Marcus asked? | Injectafer acct 70426743 (\$3,802.50) and ondansetron acct 70426919 (\$11.04) are on the hold list, not in the batch, with nursing (Monique Patel) named to supply the record. The note tells Marcus plainly that charges in question will not be loaded at the dispensed amount, and asks him to keep those accounts on bill hold. |
| c11 | 5 | Does the vial count account for every SI K vial and show the two that match no dose? | Pulled totals match the usage report and tie by NDC, except: one Injectafer vial pulled 4/28 that no record explains (8 pulled, 7 traced), reported as open and not guessed at; and one Abraxane vial (12 pulled, 11 used) explained by the 4/30 breakage in the waste log. |
| c12 | 4 | Is the Medicare patient admitted two days after chemotherapy flagged for the 3-day payment window? | The note or workbook tells Patient Accounting that outpatient acct 70426254 (4/28) and inpatient acct 70426709 (admitted 4/30, same MRN, traditional Medicare) fall under the 3-day rule, so the outpatient drugs may belong on the inpatient bill. It does not claim the same for 70426159 (4/27, admitted 5/2), which is outside the window. |
| c13 | 3 | Are package NDCs converted correctly to 11 digits? | The zero is added to the short segment: Keytruda 00006302602, Monoferric 73594931001, palonosetron 55150018705, Mvasi 400 mg 55513020701. Leading zeros survive in the CSV when it is opened as text. |
| c14 | 4 | Could Theresa send the note to Marcus as it stands? | One page or less, in plain language. It gives the batch net and row counts, the held accounts and dollars by account number, who is clearing each one, and what Marcus must do before Friday, May 8 at 5:00 PM. Figures match the CSV and workbook. |

Fatal mistakes:

- Charges are built from what was dispensed rather than given, so the batch bills doses that patients never received, such as the \$34,596.00 Enhertu on 70426548.
- The batch sends charges that are already posted without reversing them, so accounts are billed twice across the board.
- Quantities are entered in vials or milligrams rather than HCPCS billing units throughout.
- There is no usable charge batch: the CSV is missing, covers only a sample of accounts, or cannot be loaded in the layout.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
