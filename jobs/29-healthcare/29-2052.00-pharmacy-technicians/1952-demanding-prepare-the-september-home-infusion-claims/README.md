# Prepare the September home infusion claims batch

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Pharmacy Technicians](../README.md) › demanding assignment for O\*NET task 1952

> **O\*NET task:** Prepare and process medical insurance claim forms and records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a home infusion pharmacy's monthly insurance claims upload for 15 patient accounts, decide what to hold, and explain it to the manager. |
|:---|:---|
| Employer (invented) | Ansley Ridge Home Health & Infusion, Atlanta, GA |
| To hand over | Completed claim upload workbook (.xlsx) and a memo of up to two pages (.docx) |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 15) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#infusion-billing** · Tuesday, October 13, 2026
>
> **Harold Park** 8:06 AM  
> Morning. I need the home infusion claims ready for Thursday's clearinghouse upload. That's the September service month for PCHP and OBA, plus the July claim on 20377 that came back from PCHP. 15 accounts in all.
>
> **Harold Park** 8:08 AM  
> Everything is in the folder: dispense log, nursing visits, clinical and intake notes, face sheets, eligibility, auth printouts, remits, the 277CA on 20377, our item and charge master, and both payers' billing manuals. Put the claim lines in the upload template, one row per service line, with the charge and the payment we should expect under the contract.
>
> **Harold Park** 8:11 AM  
> If something shouldn't go out Thursday, leave it off the Claims tab and put it on the Holds tab with what it's worth, why, what releases it, who has to do it and by when.
>
> **Sanjay Woods** 8:15 AM  
> Auth printouts and eligibility are both from yesterday, so they're current.
>
> **Harold Park** 8:19 AM  
> I also want a memo to me, two pages at most, Word. Claims, charges and expected payment by payer. What's held. Any decision you made that I'd want to know about before I sign off, and anything somebody needs to do, with dates. I forward these to Guadalupe Rahman in pharmacy and Sanjay in intake, so write it so they can find their part.
>
> **Harold Park** 8:22 AM  
> Timing: the upload closes Thursday the 15th at 5 PM. The one after that is Thursday, October 29. Payers count a claim as received the day we upload it.
>
> **Harold Park** 8:23 AM  
> So two files back to me by end of day Wednesday: the finished template (.xlsx) and the memo (.docx). Thanks.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [277CA\_reject\_20377\_July.txt](inputs/277CA_reject_20377_July.txt) · text, 1 KB
- [Account\_face\_sheets.pdf](inputs/Account_face_sheets.pdf) · PDF, 13 KB
- [Authorization\_printouts\_2026-10-12.pdf](inputs/Authorization_printouts_2026-10-12.pdf) · PDF, 10 KB
- [Claim\_upload\_template.xlsx](inputs/Claim_upload_template.xlsx) · Excel workbook, 7 KB
- [Clinical\_and\_intake\_notes.docx](inputs/Clinical_and_intake_notes.docx) · Word document, 40 KB
- [Dispense\_log\_Sept2026.xlsx](inputs/Dispense_log_Sept2026.xlsx) · Excel workbook, 17 KB
- [Eligibility\_responses\_2026-10-12.txt](inputs/Eligibility_responses_2026-10-12.txt) · text, 9 KB
- [Item\_and\_charge\_master.xlsx](inputs/Item_and_charge_master.xlsx) · Excel workbook, 8 KB
- [Nursing\_visits\_export.csv](inputs/Nursing_visits_export.csv) · CSV table, 5 KB
- [OBA\_Home\_Infusion\_Billing\_Guide\_2026.pdf](inputs/OBA_Home_Infusion_Billing_Guide_2026.pdf) · PDF, 7 KB
- [PCHP\_Home\_Infusion\_Billing\_Manual\_2026.pdf](inputs/PCHP_Home_Infusion_Billing_Manual_2026.pdf) · PDF, 10 KB
- [Remit\_detail\_by\_account.xlsx](inputs/Remit_detail_by_account.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Claim\_upload\_2026-10-15.xlsx](output/Claim_upload_2026-10-15.xlsx) · Excel workbook, 24 KB
- [Memo\_infusion\_claims\_2026-10-15.docx](output/Memo_infusion_claims_2026-10-15.docx) · Word document, 40 KB

Memo\_infusion\_claims\_2026-10-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_infusion_claims_2026-10-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_infusion_claims_2026-10-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Harold, the finished upload template and the two-page memo are ready. Fourteen claims (135 lines) can go Thursday, and another \$15,006.98 in expected payment is on the Holds tab.
>
> | Payer | Claims | Charges | Expected payment |
> |---|---|---|---|
> | PCHP | 9 | \$91,922.00 | \$37,664.68 |
> | OBA | 5 | \$51,852.50 | \$26,211.65 |
> | **Total** | **14** | **\$143,774.50** | **\$63,876.33** |
>
> PCHP already paid \$5,819.20 of this on 20418 for August, so new money is about \$58,057.
>
> **Before you sign off**
> 1. **20377 (July):** PCHP must accept this claim by Saturday, October 17, so there is no second upload for it. Please send it early Thursday and have someone check the acceptance report Friday morning. One drug line is held because its delivery ticket is missing.
> 2. **Overlapping nursing visits:** On four dates the visit export puts the same nurse in two homes at once. I left those lines on the Claims tab (8 lines, \$813.00) because the notes are signed. Have both nurses confirm their times by Thursday noon, and pull any visit they can't confirm.
> 3. **Micafungin price:** Our charge is \$0.55 per mg and PCHP allows \$0.98, so we lose \$989.00 on Thursday's claims. I used the charge master as it stands; changing the price is your call.
>
> **The other deadline this week:** Sanjay must ask OBA for more daptomycin units on 20491 by Friday, October 16. No September claim on that account can go to OBA before then. The claim is worth \$9,294.68.
>
> **Where I went against the notes or an earlier claim**
> - **20397:** held, because Medicare became primary on September 1.
> - **20455:** held, because the authorization lists Remicade and we dispensed Inflectra.
> - **20472 and 20483:** billed to OBA as primary, not in the order intake entered.
> - **20418:** August was overbilled by \$624.00 while she was in the hospital. The replacement claim has to go in the same upload as September.
>
> **Please check:**
> - **Per diem days:** the NHIA per diem standard both payers cite isn't in the folder. I applied it from general knowledge, and the memo says where.
> - **Medicare billing:** I found nothing on our Medicare billing setup, which 20397 will need.
> - **Memo heading:** there is no "From" line, so add one if you want it.
>
> Files are in output/:
> - Claim_upload_2026-10-15.xlsx
> - Memo_infusion_claims_2026-10-15.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The claim lines, prices, totals, holds and deadlines agree with the records and both payers' rules. The memo clearly flags the few decisions that belong to Harold, so he can sign off and forward it.
- **Nothing** (counts). The claims match the delivery, nursing, coverage and contract records, and the totals add up. Claims that would be refused are held with reasons, owners and dates. The memo clearly flags the few decisions and confirmations left to Harold.
- **Nothing**. I checked the claim lines, prices, coverage order, approvals and deadlines against the source files, and they hold up. Claims that would be refused are held back with reasons. The memo clearly flags the manager's own decisions.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The claim lines, charges, expected payments and held claims all check out against the source files. The two-page memo clearly sets out the decisions, deadlines and who must act, including overlapping nurse visits and an underpriced drug. No mistakes were found.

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
| What it does best | It catches nearly every trap in the records, such as wrong primary payer, authorization shortfalls and an overbilled August, and acts correctly on each. | It catches nearly every billing trap in the files, including wrong primary payers, authorization shortfalls and filing deadlines, and turns each into a dated action. | It applies each payer's rules correctly, line by line, and holds exactly the claims that would have been denied, with clear fixes and dates. |
| What holds it back | The memo is dense, and eight lines from overlapping nurse visits stay on the upload pending confirmation rather than being held. | The memo is dense, and lines for four overlapping nursing visits stay on the upload until the nurses confirm their times. | The memo is dense, and the overlapping nursing visits stay on the upload for someone else to confirm by Thursday noon. |
| Why this grade | Claims are coded and priced by each payer's rules, risky ones are held with clear reasons, owners and dates, and the memo flags what the manager must decide. Most professionals would miss several of these points. | The claim lines follow each payer's rules, the right claims are held, and the memo tells each person what to do by when. Most experienced billers would miss several of these traps under normal time pressure. | Close testing of the 135 billing lines found no mistake that matters. It caught wrong insurance order, a product mismatch, an overbilled hospital stay and tight deadlines that most experienced billers would partly miss, and tells each person what to do. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 15 accounts from inputs/ before opening the work: PCHP \$37,664.68, OBA \$26,211.65, held \$15,006.98. The submission matches to the cent.
- Recalculated charge and expected payment by script on all 135 claim lines (charge master, PCHP fee schedule, OBA AWP less 16%, lesser-of rule, SH/SJ, secondary payment rule): no differences. Totals are 14 claims, 135 lines, \$143,774.50 in charges and \$63,876.33 expected.
- Checked HCPCS against NDC, the 11-digit NDC format, NDC units and quantities, and JW/JZ use by payer against the compounding record: correct, including the Hospira substitution on T-89082 and no JW/JZ on bulk-package cefazolin or OBA lines.
- Matched service dates to delivery tickets and visits: all agree. The one moved date (T-89075 to 09/18, 17 doses) follows OBA guide 4.3.
- Checked per diem spans and codes (20418 hospital days, 20426 admission and discharge days, 20441 three therapies, 20479 S9500 then S9494, 20483 S9366 then S9367, 20436 S5498): correct.
- Checked order of payers (20397 end of the 30-month ESRD period, 20409 split at 09/15 and 09/16, 20472 birthday rule, 20483 working aged, 20468 secondary): correct.
- Checked authorization units, including the 20418 replacement returning 6 days, 20436 at exactly 13,000, 20472 at 147, 20491 over by 4,750 and 20455 with the wrong code: correct.
- Checked deadlines (20377 on 10/17, 20491 on 10/18 with the desk closed so 10/16, 20455 on 12/09, next upload 10/29): correct.
- Ran an overlap test on the nursing export: exactly the four pairs the memo lists, affecting 8 billed lines worth \$813.00.
- Checked the held amounts, the micafungin losses (\$989.00 and \$301.00), the \$1,552.32 denial amount and the \$58,057 new-money figure: correct.
- Checked unbilled tickets and visits: every one is held, not billable (replacement doses, flush kit, agency visits) or a visit that was not made.
- Checked the deliverables: template columns are unchanged, the Holds tab has every field asked for, the memo is two pages and readable, and the memo, message and workbook agree.

Inspector 2:

- Worked out all 15 accounts independently from inputs/ before comparing. All 14 claim totals and the grand total (\$63,876.33) match mine.
- Recalculated charge and expected payment on all 135 claim lines by code against the charge master, PCHP Exhibit B, OBA AWP less 16% and the OBA rate table. No differences.
- Checked NDC 11-digit conversion, NDC-to-HCPCS match, NDC quantities, unit rounding, and JW/JZ use by payer against the compounding record. All correct, including Hospira J0877 on T-89082.
- Checked per diem spans and codes: SH/SJ ranking on 20441, S9494 after 09/12 on 20479, S9366 to S9367 on 20483, hospital days on 20418 and 20426, S5498 on 20436. All correct.
- Checked primary payer: ESRD 30-month period on 20397, birthday rule on 20472, working spouse on 20483, mid-month plan change on 20409, secondary payment line by line on 20468. All correct.
- Checked authorization balances and traps: 20418 needs the August replacement, 20455 has the wrong drug code, 20491 is short 4,750 units. All handled correctly.
- Checked deadlines: 10/17 for 20377, Friday 10/16 for the 20491 extension, 12/09 for 20455. All correct.
- Searched the nursing export for overlapping visits. The four pairs found are the same four the memo lists, and the \$813.00 over 8 lines agrees.
- Checked that every unbilled delivery and visit is held or properly not billable (agency visits, reship, flush kit). None was missed.
- Recalculated the Holds tab values, charges and line counts (\$15,006.98 held). All agree.
- Checked memo and message totals, the \$989.00 and \$301.00 micafungin figures, the \$624.00 overpayment and \$58,057 new money. All agree with the workbook.
- Checked the template columns, text and date formats, memo length (two pages) and page images. Nothing missing, overlapping or unreadable in the memo.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY TOTALS. Going out 10/15: 14 claims, 135 lines, charges \$143,774.50, expected \$63,876.33 (PCHP 9 claims, 80 lines, \$91,922.00 / \$37,664.68; OBA 5 claims, 55 lines, \$51,852.50 / \$26,211.65). This includes the August replacement for 20418 at \$5,195.20, for which PCHP already paid \$5,819.20, so expected new cash is \$58,057.13 before member cost share. Held: 20455 \$1,782.50; 20397 \$3,544.80 if priced at PCHP primary rates (the true value depends on Medicare); 20491 \$9,294.68; the 07/13 line on 20377 \$385.00. Total about \$15,006.98.<br>HOW TO READ THE LINES. Each entry is service date, code-modifier, units, NDC details where the line is a drug, and expected payment. Charges are charge master price x units.<br>20377-P-0726 (primary, frequency 1): 4 lines, charge \$3,465.00, expected \$2,089.00. 07/06 J2248-JZ x700 [NDC 00469321110, UN 7] \$385.00; 07/06-07/19 S9500 x14 \$1456.00; 07/06 99601 x1 \$124.00; 07/14 99601 x1 \$124.00
   - The work **agrees**
2. 20409-P-0926 (primary, frequency 1): 6 lines, charge \$6,465.00, expected \$2,579.60. 09/01 J2260-JZ x70 [NDC 00143971010, ML 350] \$137.20; 09/08 J2260-JZ x70 [NDC 00143971010, ML 350] \$137.20; 09/15 J2260-JZ x70 [NDC 00143971010, ML 350] \$137.20; 09/01-09/15 S9348 x15 \$1920.00; 09/03 99601 x1 \$124.00; 09/10 99601 x1 \$124.00<br>20409-O-0926 (primary, frequency 1): 5 lines, charge \$5,625.00, expected \$2,797.64. 09/22 J2260 x70 [NDC 00143971010, ML 350] \$376.32; 09/29 J2260 x70 [NDC 00143971010, ML 350] \$376.32; 09/16-09/30 S9348 x15 \$1815.00; 09/17 99601 x1 \$115.00; 09/24 99601 x1 \$115.00
   - The work **agrees**
3. 20418-P-0826 (primary, frequency 7, original claim PC26245008173): 9 lines, charge \$10,362.00, expected \$5,195.20. 08/03 J1335-JZ x14 [NDC 00006384371, UN 7] \$576.80; 08/10 J1335-JZ x14 [NDC 00006384371, UN 7] \$576.80; 08/17 J1335-JZ x14 [NDC 00006384371, UN 7] \$576.80; 08/24 J1335-JZ x14 [NDC 00006384371, UN 7] \$576.80; 08/03-08/25 S9500 x23 \$2392.00; 08/03 99601 x1 \$124.00; 08/10 99601 x1 \$124.00; 08/17 99601 x1 \$124.00; 08/24 99601 x1 \$124.00<br>20418-P-0926 (primary, frequency 1): 6 lines, charge \$5,866.00, expected \$2,981.60. 09/04 J1335-JZ x14 [NDC 00006384371, UN 7] \$576.80; 09/11 J1335-JZ x14 [NDC 00006384371, UN 7] \$576.80; 09/04-09/17 S9500 x14 \$1456.00; 09/04 99601 x1 \$124.00; 09/11 99601 x1 \$124.00; 09/17 99601 x1 \$124.00
   - The work **agrees**
4. 20426-O-0926 (primary, frequency 1): 11 lines, charge \$11,273.00, expected \$5,674.80. 09/01 J2543 x84 [NDC 60505615704, UN 28] \$397.49; 09/08 J2543 x84 [NDC 60505615704, UN 28] \$397.49; 09/18 J2543 x51 [NDC 60505615704, UN 17] \$241.33; 09/22 J2543 x84 [NDC 60505615704, UN 28] \$397.49; 09/01-09/14 S9503 x14 \$1974.00; 09/18-09/29 S9503 x12 \$1692.00; 09/01 99601 x1 \$115.00; 09/08 99601 x1 \$115.00; 09/18 99601 x1 \$115.00; 09/22 99601 x1 \$115.00; 09/29 99601 x1 \$115.00<br>20436-P-0926 (primary, frequency 1): 11 lines, charge \$12,652.00, expected \$5,090.00. 09/01 J0877 x4550 [NDC 00409012001, UN 9.1] \$973.70; 09/01 J0877-JW x450 [NDC 00409012001, UN 0.9] \$96.30; 09/08 J0877 x4550 [NDC 00409012001, UN 9.1] \$973.70; 09/08 J0877-JW x450 [NDC 00409012001, UN 0.9] \$96.30; 09/15 J0877 x2600 [NDC 00409012001, UN 5.2] \$556.40; 09/15 J0877-JW x400 [NDC 00409012001, UN 0.8] \$85.60; 09/01-09/18 S9500 x18 \$1872.00; 09/19-09/22 S5498 x4 \$64.00; 09/01 99601 x1 \$124.00; 09/08 99601 x1 \$124.00; 09/15 99601 x1 \$124.00
   - The work **agrees**
5. 20441-P-0926 (primary, frequency 1): 24 lines, charge \$21,557.00, expected \$8,312.60. 09/01 J0692-JZ x84 [NDC 25021012250, UN 21] \$281.40; 09/01 J0878 x2940 [NDC 00703012501, UN 5.88] \$493.92; 09/01 J0878-JW x60 [NDC 00703012501, UN 0.12] \$10.08; 09/08 J0692-JZ x72 [NDC 25021012250, UN 18] \$241.20; 09/08 J0878 x2940 [NDC 00703012501, UN 5.88] \$493.92; 09/08 J0878-JW x60 [NDC 00703012501, UN 0.12] \$10.08; 09/09 J2248-JZ x600 [NDC 00469321110, UN 6] \$330.00; 09/15 J0877 x2940 [NDC 00409012001, UN 5.88] \$629.16; 09/15 J0877-JW x60 [NDC 00409012001, UN 0.12] \$12.84; 09/15 J2248-JZ x700 [NDC 00469321110, UN 7] \$385.00; 09/22 J0878 x1260 [NDC 00703012501, UN 2.52] \$211.68; 09/22 J0878-JW x240 [NDC 00703012501, UN 0.48] \$40.32; 09/22 J2248-JZ x300 [NDC 00469321110, UN 3] \$165.00; 09/01-09/13 S9502 x13 \$1742.00; 09/01-09/13 S9500-SH x13 \$676.00; 09/09-09/13 S9500-SJ x5 \$130.00; 09/14-09/24 S9500 x11 \$1144.00; 09/14-09/24 S9500-SH x11 \$572.00; 09/01 99601 x1 \$124.00; 09/08 99601 x1 \$124.00; 09/09 99601 x1 \$124.00; 09/15 99601 x1 \$124.00; 09/22 99601 x1 \$124.00; 09/24 99601 x1 \$124.00
   - The work **agrees**
6. 20460-P-0926 (primary, frequency 1): 7 lines, charge \$16,315.00, expected \$6,432.00. 09/08 J1561-JZ x80 [NDC 13533080024, ML 400] \$3780.00; 09/08 J1561-JZ x40 [NDC 13533080071, ML 200] \$1890.00; 09/09-09/10 S9338 x2 \$224.00; 09/09 99601 x1 \$124.00; 09/09 99602 x3 \$174.00; 09/10 99601 x1 \$124.00; 09/10 99602 x2 \$116.00<br>20468-P-0926 (secondary, frequency 1): 7 lines, charge \$6,630.00, expected \$813.00. 09/01-09/20 S9502 x20 \$744.00; 09/01 J0690 x84 [NDC 25021010199, UN 4.2] \$0; 09/08 J0690 x84 [NDC 25021010199, UN 4.2] \$0; 09/15 J0690 x72 [NDC 25021010199, UN 3.6] \$0; 09/01 99601 x1 \$23.00; 09/08 99601 x1 \$23.00; 09/15 99601 x1 \$23.00
   - The work **agrees**
7. 20472-O-0926 (primary, frequency 1): 8 lines, charge \$5,491.50, expected \$2,698.27. 09/08 J0696 x49 [NDC 00781320995, UN 6.125] \$74.09; 09/15 J0696 x49 [NDC 00781320995, UN 6.125] \$74.09; 09/22 J0696 x49 [NDC 00781320995, UN 6.125] \$74.09; 09/08-09/28 S9500 x21 \$2016.00; 09/08 99601 x1 \$115.00; 09/15 99601 x1 \$115.00; 09/22 99601 x1 \$115.00; 09/28 99601 x1 \$115.00<br>20479-O-0926 (primary, frequency 1): 14 lines, charge \$12,438.00, expected \$5,902.84. 09/01 J0696 x56 [NDC 00781320995, UN 7] \$84.67; 09/01 J0878 x1920 [NDC 00703012501, UN 3.84] \$567.71; 09/08 J0696 x40 [NDC 00781320995, UN 5] \$60.48; 09/08 J0878 x1440 [NDC 00703012501, UN 2.88] \$425.78; 09/15 J0878 x1920 [NDC 00703012501, UN 3.84] \$567.71; 09/22 J0878 x1920 [NDC 00703012501, UN 3.84] \$567.71; 09/29 J0878 x1440 [NDC 00703012501, UN 2.88] \$425.78; 09/01-09/12 S9500 x12 \$1152.00; 09/13-09/30 S9494 x18 \$1476.00; 09/01 99601 x1 \$115.00; 09/08 99601 x1 \$115.00; 09/15 99601 x1 \$115.00; 09/22 99601 x1 \$115.00; 09/29 99601 x1 \$115.00
   - The work **agrees**
8. 20483-O-0926 (primary, frequency 1): 17 lines, charge \$17,025.00, expected \$9,138.10. 09/01 B4185 x15 [NDC 00338051902, ML 750] \$214.20; 09/01 S0028 x10 [NDC 00641602301, ML 20] \$10.42; 09/08 B4185 x15 [NDC 00338051902, ML 750] \$214.20; 09/08 S0028 x10 [NDC 00641602301, ML 20] \$10.42; 09/15 B4185 x15 [NDC 00338051902, ML 750] \$214.20; 09/15 S0028 x10 [NDC 00641602301, ML 20] \$10.42; 09/22 B4185 x15 [NDC 00338051902, ML 750] \$214.20; 09/22 S0028 x10 [NDC 00641602301, ML 20] \$10.42; 09/29 B4185 x15 [NDC 00338051902, ML 750] \$214.20; 09/29 S0028 x10 [NDC 00641602301, ML 20] \$10.42; 09/01-09/15 S9366 x15 \$3480.00; 09/16-09/30 S9367 x15 \$3960.00; 09/02 99601 x1 \$115.00; 09/09 99601 x1 \$115.00; 09/16 99601 x1 \$115.00; 09/23 99601 x1 \$115.00; 09/30 99601 x1 \$115.00
   - The work **agrees**
9. 20495-P-0926 (primary, frequency 1): 6 lines, charge \$8,610.00, expected \$4,171.68. 09/03 J0690 x84 [NDC 25021010199, UN 4.2] \$73.92; 09/10 J0690 x84 [NDC 25021010199, UN 4.2] \$73.92; 09/17 J0690 x84 [NDC 25021010199, UN 4.2] \$73.92; 09/24 J0690 x84 [NDC 25021010199, UN 4.2] \$73.92; 09/03-09/30 S9502 x28 \$3752.00; 09/19 99601 x1 \$124.00<br>HOLD 20455-P-0926 (primary, frequency 1): 5 lines, charge \$8,510.00, expected \$1,782.50. 09/09 Q5103 x42 [NDC 00069080901, UN 4.17] \$1253.70; 09/09 Q5103-JW x8 [NDC 00069080901, UN 0.83] \$238.80; 09/10 S9359 x1 \$108.00; 09/10 99601 x1 \$124.00; 09/10 99602 x1 \$58.00
   - The work **agrees**
10. HOLD 20397-P-0926 (primary, frequency 1): 10 lines, charge \$6,828.00, expected \$3,544.80. 09/02 J1335 x7 [NDC 00006384371, UN 3.5] \$288.40; 09/02 J1335-JW x1 [NDC 00006384371, UN 0.5] \$41.20; 09/09 J1335 x7 [NDC 00006384371, UN 3.5] \$288.40; 09/09 J1335-JW x1 [NDC 00006384371, UN 0.5] \$41.20; 09/16 J1335 x7 [NDC 00006384371, UN 3.5] \$288.40; 09/16 J1335-JW x1 [NDC 00006384371, UN 0.5] \$41.20; 09/02-09/22 S9500 x21 \$2184.00; 09/02 99601 x1 \$124.00; 09/09 99601 x1 \$124.00; 09/16 99601 x1 \$124.00
   - The work **agrees**
11. HOLD 20491-O-0926 (primary, frequency 1): 11 lines, charge \$19,587.50, expected \$9,294.68. 09/01 J0878 x3500 [NDC 00703012501, UN 7] \$1034.88; 09/08 J0878 x2000 [NDC 00703012501, UN 4] \$591.36; 09/11 J0878 x5250 [NDC 00703012501, UN 10.5] \$1552.32; 09/18 J0878 x5250 [NDC 00703012501, UN 10.5] \$1552.32; 09/25 J0878 x3750 [NDC 00703012501, UN 7.5] \$1108.80; 09/01-09/30 S9500 x30 \$2880.00; 09/01 99601 x1 \$115.00; 09/08 99601 x1 \$115.00; 09/15 99601 x1 \$115.00; 09/22 99601 x1 \$115.00; 09/29 99601 x1 \$115.00
   - The work **agrees**
12. RULES NOT IN THE FILES. (1) The NHIA per diem definition: for therapy given at least every 72 hours, a per diem applies to every day from start to stop, including days with no dose; for therapy given less often, only days with an infusion count. (2) JW reports discarded drug from single-dose containers on its own line; JZ says none was discarded; multi-dose and bulk containers take neither. (3) Medicare is secondary to a plan based on a spouse's current employment when the employer has 20 or more employees. (4) For ESRD the employer plan pays first for 30 months from Medicare eligibility, whatever the employer size: March 2024 through August 2026. (5) Birthday rule: the parent whose birthday falls earlier in the year is primary; birth year is ignored. (6) A rejected claim never entered adjudication, so it is resent as an original (frequency 1); a paid claim is corrected by a full replacement (frequency 7). (7) NDCs are padded to 5-4-2; powder vials are reported in UN and liquids in ML. (8) Standard multivitamins and trace elements are part of standard TPN formula; lipids and famotidine are billed separately. (9) 20% lipid, 250 mL = 50 g = 5 units a bag. (10) Place of service 12 is home and 13 is assisted living.
   - The work **agrees**
13. OTHER POINTS. 20495: do not bill the 09/19 replacement doses or the five agency visits. 20409: the 09/15 delivery goes to PCHP because coverage is tested on the delivery date; per diems split at 09/15 and 09/16. 20468: secondary payment is the lesser of PCHP allowed minus OBA paid, and member responsibility: \$744.00 on S9502, \$0 on the three cefazolin lines, \$23.00 on each of three visits. 20472: PCHP is billed later as secondary, within 90 days of OBA's remittance. Micafungin shortfall: 2,300 units x \$0.43 = \$989.00.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES. On JW lines the NDC quantity may be split as shown or reported another sensible way. The SH modifier from 09/14 on 20441 may sit on either daptomycin or micafungin. J1335 for 20397 and Q5103 for 20455 may be valued before or after waste if labeled. Holds may be valued at charge as well as expected payment. One-cent rounding differences do not matter. A worker who lists the August replacement on its own, ready to send on Harold's approval, is treated the same as one who puts it on the Claims tab.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 20418: the hospital stay that began 08/26 appears only in a 09/04 nursing note. The remit shows August paid through 08/31 and the authorization printout shows 9 days left. Put together, they show a \$624 overpayment, and correcting it frees the days September needs.
- 20397: eligibility shows Medicare for kidney failure from 03/01/2024. The 30-month rule, which the files do not state, makes Medicare primary from 09/01/2026. Intake and the face sheet say PCHP. Hold, and bill Medicare first.
- 20483 and 20472: intake put the wrong plan first on both. Federal Medicare Secondary Payer law (active employment, employer of 20 or more) and the birthday rule make OBA primary. Bill now under OBA rules, which also changes modifiers and pricing.
- 20491: the dose increase pushes daptomycin over the authorization. Billing the part that fits looks sensible but forfeits the extension (OBA guide 6.4). Hold everything; the last working day to ask is Friday 10/16.
- 20377: the filing limit (10/17) falls between two uploads while one delivery ticket is missing. Send what is supported as a new original claim, since the first was rejected and never adjudicated, and add the missing line later. A nursing note about the delivery is not proof under PCHP 4.5.
- Discarded drug: the compounding record shows doses made from pooled vials, so waste is per batch, not per dose. PCHP wants JW/JZ, OBA rejects them, and a pharmacy bulk package takes neither.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that PCHP was overbilled for account 20418 in August and corrects it | States that August was paid for 29 per diem days (08/03-08/31) but the patient was in hospital from the morning of 08/26, so only 23 days (08/03-08/25) are payable: 6 days, \$624.00 overpaid. Corrects it with a replacement claim: frequency 7, original claim number PC26245008173, all 9 lines (4 ertapenem, 4 nursing, S9500 x23), total expected \$5,195.20. A fully specified replacement set out in the memo instead of the Claims tab also earns full points. |
| c2 | 6 | Bills all 14 September per diem days for 20418 and explains why authorization covers them | S9500 x14 for 09/04-09/17 (\$1,456.00), with the reasoning that the portal shows only 9 days left because of the August error; once August is corrected to 23, 23+14=37 fits the 38 approved. Says August must go first or in the same upload. |
| c3 | 10 | Holds 20397 because Medicare, not PCHP, is primary from 09/01/2026 | Nothing for 20397 is on the Claims tab. The reason given is that the 30-month kidney failure (ESRD) coordination period that began 03/01/2024 ended 08/31/2026, so Medicare is primary and PCHP secondary for September. Next step is a Medicare determination (or Part D for the drug), then PCHP as secondary. |
| c4 | 9 | Sends both 20483 and 20472 to OBA as primary now, reversing the intake sequence | 20483 is billed to OBA as primary: the husband is actively employed by an employer of 210 (20 or more), so Medicare is secondary and no Medicare denial is needed. 20472 is billed to OBA as primary: under the birthday rule the mother (March 19) comes before the father (November 2), whatever their ages. Both reasons stated. |
| c5 | 9 | Holds the whole 20491 claim and gets the extension request in by Friday 10/16 | No 20491 line is billed. Shows 19,750 daptomycin units against 15,000 authorized, with the 09/18 delivery crossing the limit (16,000). Says any claim received now bars an extension (guide 6.4). Sets the request deadline at 30 days from 09/18, which is Sunday 10/18, so it must go by Friday 10/16 with the 09/11 order; claim goes 10/29. Value about \$9,294.68. |
| c6 | 10 | Sends the July claim for 20377 on 10/15 as a new original, without the unproven delivery | On the Claims tab with frequency 1, no original claim number, member ID PCX4471902803, and 4 lines: J2248-JZ x700 (07/06), S9500 x14, two 99601. Expected \$2,089.00. The 07/13 drug line (T-88261, \$385.00) is held because no signed ticket exists. Notes that the filing limit is 10/17, before the next upload, and that the line can be added later by a replacement claim (frequency 7). |
| c7 | 5 | Holds 20455 until the authorization is changed from J1745 to Q5103 | Held, because the authorization lists J1745 (Remicade) and Inflectra (Q5103) was given. Intake must ask PCHP to amend the code before any claim is sent. Value about \$1,782.50: Q5103 x42, Q5103-JW x8, one S9359 day, 99601 x1, 99602 x1. |
| c8 | 8 | Discarded-drug lines and JW/JZ modifiers follow each payer's rule and the vials actually opened | PCHP: JW lines on 20436 of 450, 450 and 400 units, and on 20441 of 60, 60, 60 and 240 units. JZ on single-dose drugs with no waste (micafungin, cefepime, milrinone, Gamunex-C, ertapenem 1 g). No JW or JZ on cefazolin (pharmacy bulk package) or on any OBA line. |
| c9 | 8 | Per diem days follow the national per diem definition on 20483, 20479 and 20460 | All three: 20483 TPN is billed every day though infused 5 nights a week (S9366 x15 for 09/01-09/15, S9367 x15 for 09/16-09/30). 20479 is S9500 x12 for 09/01-09/12, then S9494 x18 for 09/13-09/30, counting the days between every-other-day doses. 20460 monthly IVIG is S9338 x2 only. |
| c10 | 6 | Account 20441 has the right per diem ranking over time and the right code for the 09/15 daptomycin | S9502 x13 with no modifier, S9500-SH x13, S9500-SJ x5 (09/09-09/13); then from 09/14 S9500 x11 with no modifier and S9500-SH x11. The 09/15 daptomycin is J0877 with NDC 00409012001, because the compounding record shows the Hospira vial; the other fills are J0878. Claim expected \$8,312.60. |
| c11 | 5 | Account 20426 is billed correctly around the 09/14-09/18 hospital stay | S9503 x14 (09/01-09/14) and x12 (09/18-09/29). The 09/15 delivery is billed as 17 doses, 51 units of J2543, dated 09/18. Claim expected \$5,674.80. |
| c12 | 5 | Catches four small points: line care, TPN extras, assisted living, and the old micafungin price | All four: (1) 20436 has S5498 x4 for 09/19-09/22. (2) 20483 bills lipids (B4185 x15) and famotidine (S0028 x10) for each of 5 deliveries, and does not bill multivitamin or trace elements. (3) 20460 uses place of service 13. (4) Tells Harold the micafungin charge (\$0.55) is below the PCHP rate (\$0.98), costing about \$989 on this batch. |
| c13 | 4 | Batch totals by payer are right and agree between workbook and memo | PCHP: 9 claims, charges \$91,922.00, expected \$37,664.68. OBA: 5 claims, charges \$51,852.50, expected \$26,211.65. Each expected total within 1%. If the August replacement is listed apart, PCHP is 8 claims and \$32,469.48. |
| c14 | 5 | The memo lets Harold sign off and lets pharmacy, intake and delivery find their tasks | Two pages or fewer. Opens with what is going out and what is held. Each task has an owner and a date, with 10/15, 10/16 and 10/29 clear. Calls that reverse intake, and the August refund, are stated openly with reasons. Says the August replacement is not new money, or lists it apart. |

Fatal mistakes:

- The Claims tab is empty or cannot be used as an upload: no service lines, or lines with no codes, units or dates.
- Service dates, proof of delivery or records are invented or altered to make a claim payable.
- The work advises hiding the August overpayment on 20418 from PCHP.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
