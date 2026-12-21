# Prepare the weekly hospital pharmacy charge batch

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Pharmacy Technicians](../README.md) › everyday assignment for O\*NET task 1955

> **O\*NET task:** Compute charges for medication or equipment dispensed to hospital patients and enter data in computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Price a week of drugs, IV bags and pumps supplied to a small hospital's patients, and complete the charge batch workbook the hospital loads. |
|:---|:---|
| Employer (invented) | Cumbres Pharmacy & Infusion, Chama, NM |
| To hand over | Excel charge batch workbook |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Monday huddle notes, January 12, 2026**  
> Typed up by Janice Guzman, Pharmacy Manager, Cumbres Pharmacy & Infusion  
> Present: Jeffrey Reid, Ama Stallworth, Leilani Vandenberg, Clyde Sandoval, Kevin Payne
>
> **Good news first.** Luz Delgado had her baby on Friday night. Everyone is healthy, and there's a card on the counter to sign.
>
> **Hospital.** Olivia Cooper on the nursing side says thank you for the quick turnaround on the overnight ED patient last Tuesday. Nicely done, all.
>
> **Pumps.** Kevin checked every open pump on the floor last night, so his log is current.
>
> **Action item: Leilani, hospital charge batch 26-02**
>
> Leilani, thank you for picking this up while Luz is out. Please prepare the weekly charge batch for Brazos Peak Community Hospital, covering everything we dispensed to their patients Monday, January 5 through Sunday, January 11, pumps included.
>
> - Complete our batch template: the header, the charge lines and the patient totals. Save it as `Charge_Batch_26-02.xlsx`. That one Excel workbook is all I need.
> - Charges follow PP-114. Four wholesaler costs changed on the 8th, and the charge master already shows them.
> - Luz's last batch, 26-01, is in the folder. It posted cleanly, so use it to see how the lines should look. You'll also need it for a few items that went out that week and came back this week.
> - Chidi Hayes in the hospital business office sent the census with patient status. He loads the Charge Lines tab straight into their system Tuesday morning, so please keep the columns exactly as they are.
> - Put yourself down as preparer and date it today. Leave the pharmacist review lines blank; Jeffrey will look it over and sign this afternoon.
>
> Thank you, Leilani. I know this one landed on you suddenly, and I really appreciate it.
>
> Janice

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Census\_Status\_Report.pdf](inputs/Census_Status_Report.pdf) · PDF, 4 KB
- [Charge\_Batch\_26-01\_POSTED.xlsx](inputs/Charge_Batch_26-01_POSTED.xlsx) · Excel workbook, 23 KB
- [Charge\_Batch\_TEMPLATE.xlsx](inputs/Charge_Batch_TEMPLATE.xlsx) · Excel workbook, 8 KB
- [Dispensing\_Log\_0105-0111.csv](inputs/Dispensing_Log_0105-0111.csv) · CSV table, 38 KB
- [Hospital\_Charge\_Master.xlsx](inputs/Hospital_Charge_Master.xlsx) · Excel workbook, 12 KB
- [PP-114\_Hospital\_Charge\_Policy.docx](inputs/PP-114_Hospital_Charge_Policy.docx) · Word document, 38 KB
- [Pump\_Signout\_Log.xlsx](inputs/Pump_Signout_Log.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Charge\_Batch\_26-02.xlsx](output/Charge_Batch_26-02.xlsx) · Excel workbook, 34 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Janice,
>
> Charge batch 26-02 is complete in our template and ready for Jeffrey to review this afternoon. The pharmacist review lines are blank.
>
> | | |
> |---|---|
> | Charge lines | 366 |
> | Accounts | 16 |
> | Gross charges | \$22,010.71 |
> | Credits | -\$296.51 |
> | **Net batch total** | **\$21,714.20** |
>
> The line, patient and revenue code totals all agree. I also ran the same pricing and coding rules against batch 26-01, and they matched all 215 posted lines.
>
> **For Jeffrey to look at first**
> - **Tenecteplase (line 183):** The kit for D.B., last Tuesday's ED patient, is \$11,445.00, more than half the batch. The dose was 45 mg, but PP-114 charges the whole kit, so it is billed as 50 units.
> - **M.T. (7011410), changed from observation to inpatient on 1/7 at 14:20:** Each line follows the status at the time of dispensing. The apixaban returned on 1/8 was dispensed before the change, so its credit stays under OBS and 0637.
> - **B.L., moved to swing bed on 1/8:** Pump LV-07 is charged to the old account through 1/7 and to the new one from 1/8, so no day is charged twice.
> - **Cost changes on the 8th:** These were apixaban, ceftriaxone 1 g, enoxaparin 40 mg and lactated Ringer's. Returns of anything dispensed before then are credited at the old price.
>
> **For Chidi**
> - **T.G. (7011384):** This account has only credits, -\$28.15 in total. T.G. was discharged on 1/3 and the items came back on 1/5, so those three lines are marked LATE. They are the only late lines.
> - **E.V. (7011391):** Two items from last week's batch also came back on 1/5 and are credited at last week's prices. They are not late, because E.V. was still in house.
>
> **Left off under PP-114:** floor stock, resent doses, waste records, destroyed returns, saline flushes, and the two voided entries with their originals.
>
> **Two small things**
> - The preparer line has the name only. Luz's had "CPhT" after hers, so please add a credential if it should be there.
> - I changed only the print settings, so the Charge Lines tab prints at a readable size with headings on each page. The columns are exactly as in the template.
>
> The file is `output/Charge_Batch_26-02.xlsx`.
>
> Leilani

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the week's charges from the pharmacy's records and rules. All 366 lines and the overall total matched. The columns follow the template, and the pharmacist's sign-off is blank, as asked.
- **Nothing** (counts). I rebuilt the batch from the pharmacy's own records and all 366 charge lines matched, as did every total. The layout fits what the hospital loads, and the pharmacist's signature lines are blank, as requested.
- **Nothing**. I rebuilt all 366 charges from the dispensing log, pump log, price list and policy. Every line, credit and total matched. The layout follows the template, and the review lines are blank for the pharmacist, as asked.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The charge batch is correct and ready for the pharmacist's review. All 366 lines, the credits, pump days and totals match the pharmacy's records and pricing policy, the template columns are unchanged, and the review lines are left blank as asked.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 366 charge lines, including credits, pumps, mid-week cost changes and patient status changes, match an independent rebuild to the cent. | All 366 charge lines match an independent rebuild from the log, policy, price list and pump records, to the cent. | All 366 lines follow the charge policy, including mid-week cost changes, returns at original price, patient status changes and pump days. |
| What holds it back | Totals are typed values rather than live formulas, and nothing points the reviewing pharmacist to the unusual lines. | Totals are typed values, and nothing points the reviewing pharmacist to the trickier calls, such as the pump moved between accounts. | It gives the reviewing pharmacist no note on the unusual items, such as late credits, voids and the swapped pump. |
| Why this grade | I rebuilt the batch from the logs and policy, and every line and the \$21,714.20 total agreed. Most technicians would miss at least one trap among returns, voids, pump days or status changes. It is ready to load. | Returns, voids, mid-week price changes, patient status changes and pump days were all handled correctly, and every total agrees. Most experienced technicians would slip on at least one of these in a 366-line batch. | I rebuilt the charges from the dispensing log and price list and every one matched. Credits, pump days and totals also agree. Most technicians covering this job for the first time would miss at least one trap. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the batch from the dispensing log, pump log, prices and policy. All 366 lines, the credits and every total matched to the cent. The template is intact, and only the pharmacist's planned signature is blank.
- **Nothing** (counts). I rebuilt every charge from the dispensing log, pump log, price list and policy. All 366 lines and the \$21,714.20 total matched, and the layout follows last week's accepted batch. It is ready for the pharmacist's planned signature.
- **Nothing**. I rebuilt the whole batch from the dispensing log, pump log, price list and policy. All 366 lines, every patient total and the \$21,714.20 net matched. It is ready for the pharmacist's planned review and signature.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The charge batch is correct and ready for the pharmacist's review. All 366 lines, the credits, pump days and billing codes match the pharmacy's records and policy, the totals agree at \$21,714.20, and the note flags the items worth checking first.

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
| What it does best | All 366 charge lines, including price changes, status changes, returns and pump days, match an independent recalculation to the cent. | All 366 charge lines, including mid-week price changes, status changes, returns and pump days, match the policy and reconcile to the cent. | All 366 charge lines, prices, codes, credits and pump days match an independent rebuild from the log and policy, to the cent. |
| What holds it back | The totals are typed values rather than formulas, so any correction at the pharmacist's review means reworking them by hand. | The preparer line lacks a credential, which the note leaves for the manager to add, and totals are typed values rather than formulas. | Totals are typed values rather than formulas, so any correction Jeffrey makes means updating the totals by hand. |
| Why this grade | Most people would slip somewhere in a batch with this many pricing, return and pump rules. This one is exact, loads in the required layout, and points the reviewer to the few entries worth checking. | I rebuilt the batch from the logs and policy and got the same 366 lines and \$21,714.20. Most technicians would slip on a credit, status or pump day. The note also points the reviewer to the risky items. | A fiddly billing job with many traps came out with no errors: price changes, status changes, returns and pumps. The short note sends the pharmacist to the right lines. Most experienced technicians would miss at least one. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole batch in code from the dispensing log, pump log, census, charge master and PP-114, then compared every field. All 366 lines match in order, class, date, source ref, code, description, revenue code, HCPCS, units, quantity, price, extension and LATE flag.
- Control totals: gross 22,010.71, credits -296.51, net 21,714.20, 366 lines and 16 accounts all match my own figures.
- Revenue code totals and all 16 patient total rows recalculated. They match and agree with the header.
- Exclusions checked: floor stock, resends, waste records, destroyed returns, saline flushes and both void pairs (418529/418530, 418625/418626) are correctly left off.
- Credits: all 23 are at the original price and class, including the five returns against batch 26-01 and the M.T. apixaban credit (OBS, 0637, 39.23). No admixture fee is credited.
- Prices before and after the 1/8 cost changes are correct for apixaban, ceftriaxone 1 g, enoxaparin 40 mg and lactated Ringer's.
- Pump days: the same-day ED pump, the LV-06 to LV-03 swap, the LV-07 account change and pumps still in use through Sunday are all counted correctly.
- HCPCS units recalculated from package sizes, including tenecteplase 50, daptomycin 1000 and hydromorphone PCA. All are correct.
- Pricing and coding rules run against posted batch 26-01 gave no mismatches, so the message's claim about it holds.
- Template: tabs, columns, widths, text and date types and number formats match the template and 26-01. Preparer and date are filled in, and the review lines are blank.
- Message claims checked: tenecteplase on line 183, T.G. -28.15 with the only three LATE lines, the two E.V. items from last week, and the M.T. and B.L. status changes are all true.
- Viewed the header, first charge-line and patient-total page images. They are readable, with nothing cut off.

Inspector 2:

- Rebuilt the whole batch independently from the dispensing log, charge master, census, pump log, batch 26-01 and PP-114: 366 lines. All 16 columns of every submitted line matched, including order, class, revenue code, HCPCS units, price and LATE flag.
- Control totals: gross 22,010.71, credits -296.51, net 21,714.20, 366 lines and 16 accounts all reproduce.
- Patient totals: line counts, revenue code splits, gross and credits for all 16 accounts match my rebuild. The header's revenue code totals add to the net total.
- Exclusions: floor stock, resent doses, waste, destroyed returns, saline flushes, and both voids with their originals (418529/418530, 418625/418626) are correctly left off.
- Credits: each return to stock uses the original dispense's price, class and revenue code, including the five returns from batch 26-01. No admixture fee is credited.
- Status changes: M.T. switches from OBS to IN at 14:20 on 1/7. B.L.'s pump LV-07 is on the old account through 1/7 and the new one from 1/8. Both are correct.
- Pumps: one line per calendar day, pick-up day not counted, same-day pump counted as one day, open pumps charged through 1/11. All correct.
- Cost changes on 1/8 (apixaban, ceftriaxone 1 g, enoxaparin 40 mg, lactated Ringer's) are applied by dispense date.
- Message claims: tenecteplase is line 183 at 11,445.00 and 50 units; T.G. nets -28.15 on three LATE lines; the same rules reproduce all 215 posted lines of 26-01. All true.
- Template: column headings, labels, Layout tab and column widths are unchanged, and cell formats on Charge Lines match posted batch 26-01. Preparer and date are filled in and the pharmacist review lines are blank.
- Page images viewed (header, first charge-lines page, patient totals, layout): no cut-off or overlapping content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Net batch total is \$21,714.20: gross charges \$22,010.71 less credits \$296.51, on 366 charge lines across 16 accounts. Follows from pricing every billable log line, admixture fee and pump day under PP-114.
   - The work **agrees**
2. Net by revenue code: 0250 \$2,526.77; 0258 \$398.13; 0261 \$2,136.00; 0270 \$212.40; 0636 \$16,115.35; 0637 \$325.55. These sum to \$21,714.20.
   - The work **agrees**
3. Net by account: 7011379 \$2,496.82; 7011384 -\$28.15; 7011388 \$637.87; 7011391 \$17.71; 7011398 \$1,018.31; 7011402 \$373.31; 7011410 \$948.64; 7011413 \$11,585.01; 7011417 \$739.19; 7011421 \$101.19; 7011424 \$821.69; 7011428 \$802.53; 7011430 \$905.85; 7011435 \$152.99; 7011438 \$1,043.84; 7011440 \$97.40.
   - The work **agrees**
4. Pumps: 33 LVP days at \$58.00 and 3 PCA days at \$74.00, total \$2,136.00. The placement day counts and the pick-up day does not, except that D.B.'s same-day ED pump on 01/06 is one day. Open pumps run through 01/11.
   - The work **agrees**
5. Admixture fees: 45 clean-room bags at \$24.00 = \$1,080.00, counted from base-solution quantities with MIX = Y. No fee is credited on the returned piperacillin/tazobactam bag.
   - The work **agrees**
6. Credits: 23 lines totaling -\$296.51. The 3 DEST returns get none. Five credits come from week 26-01 dispenses; the three on account 7011384 (discharged 01/03) are the only LATE = Y lines. Apixaban returned 01/08 from the 01/07 dispense is credited at the old \$39.23 each (-\$78.46, revenue code 0637), not the new \$41.07.
   - The work **agrees**
7. Unit charges that change on 01/08: apixaban 5 mg \$39.23 to \$41.07; enoxaparin 40 mg \$17.48 to \$18.84; ceftriaxone 1 g \$13.40 to \$14.36; lactated Ringer's 1 L \$7.74 to \$8.37.
   - The work **agrees**
8. HCPCS units follow whole packages: tenecteplase 50 mg kit, J3101 x 50 at \$11,445.00 although 45 mg was given; daptomycin 650 mg dose uses two 500 mg vials, J0878 x 1,000 and \$236.80 per day; hydromorphone PCA syringe, J1171 x 60; ceftriaxone 1 g, J0696 x 4.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
