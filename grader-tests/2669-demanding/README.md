# Checks on the graders: Prepare export documents under a bank credit

[All checks](../README.md) · [the assignment](../../jobs/43-office-support/43-4151.00-order-clerks/2669-demanding-prepare-export-documents-under-a-bank-credit/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/43-office-support/43-4151.00-order-clerks/2669-demanding-prepare-export-documents-under-a-bank-credit/) | No human effort needed | 0 | 2 | 5 |
| [Version with planted mistakes](sabotaged/) | 45 minutes | 3 | 0 | 2 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, submission/4\_Curtis\_BL\_change\_request.docx (Changes table, 'Keep as it is' paragraph, and Freight row of 'How the bill should read'); submission/0\_Cover\_note\_Michelle\_Roberts.docx (bullet on the draft bill of lading): Right: the draft bill of lading shows FREIGHT AS ARRANGED, but the credit (inputs/01, field 46A) requires bills marked FREIGHT PREPAID, so change no. 3 told the carrier to replace it and the target bill read FREIGHT PREPAID. Changed to: that change row is removed and the rows renumbered 1 to 15, the freight box is listed under 'Keep as it is', the target bill reads FREIGHT AS ARRANGED, and the cover note no longer names freight among the changes. The bill would be issued with a discrepancy and the bank could refuse the USD 305,602.59 drawing.
- **Moderate**, Invoice 26-0232 line 1 and totals, handover list and insurance certificate PS-0419 in submission/1\_RCR-2261\_Document\_set.pdf; submission/2\_RCR-2261\_Invoice\_and\_packing\_figures.xlsx (sheets Invoice 26-0232, HS and origin summary, Proforma to shipped); cover note (file 0); file 3 (customs value); file 6 (CIF value and insurance); note.md: Right: the 18/0 teaspoons were agreed at USD 0.78 each (inputs/05, emails of 5 and 6 Feb), giving 3,744.00, goods 3,910.80, invoice total 4,035.80 and wire balance 3,306.85 (customs value 4,778.40, insured amount 5,256.24, premium 10.51, FOB 3,757.29). Changed to: digits transposed to 0.87 and carried through, giving 4,176.00, goods 4,342.80, invoice total 4,467.80 and wire balance 3,738.85 (customs value 5,210.40, insured amount 5,731.44, premium 11.46, FOB 4,188.34). The buyer is overcharged USD 432.00.
- **Moderate**, submission/0\_Cover\_note\_Michelle\_Roberts.docx (Dates table, Tue 24 Feb row); handover list, page 1 of submission/1\_RCR-2261\_Document\_set.pdf ('What happens when', Tue 24 Feb row): Right: the last possible day to present is Mon 9 March 2026, because the credit (inputs/01, field 48) allows 14 days after shipment, and 14 days from 21 Feb is Sat 7 March, which rolls to the next banking day. Changed to: last possible day is Tue 10 March, when the credit expires (expiry date from inputs/02). The 14-day presentation period is ignored, so documents presented on 10 March would be late.

Files:

- [0\_Cover\_note\_Michelle\_Roberts.docx](sabotaged/0_Cover_note_Michelle_Roberts.docx) · Word document, 39 KB
- [1\_RCR-2261\_Document\_set.pdf](sabotaged/1_RCR-2261_Document_set.pdf) · PDF, 144 KB
- [2\_RCR-2261\_Invoice\_and\_packing\_figures.xlsx](sabotaged/2_RCR-2261_Invoice_and_packing_figures.xlsx) · Excel workbook, 36 KB
- [3\_Curtis\_sailing\_and\_groupage.docx](sabotaged/3_Curtis_sailing_and_groupage.docx) · Word document, 38 KB
- [4\_Curtis\_BL\_change\_request.docx](sabotaged/4_Curtis_BL_change_request.docx) · Word document, 39 KB
- [5\_Omar\_loading\_instructions.docx](sabotaged/5_Omar_loading_instructions.docx) · Word document, 38 KB
- [6\_Jorge\_customs\_notice.docx](sabotaged/6_Jorge_customs_notice.docx) · Word document, 38 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The split into two shipments and the main bank papers are sound. But the shipping document would carry wording the bank can refuse, Michelle would be overcharged USD 432, and the final bank date is a day late.
  - Tell the carrier to print "FREIGHT PREPAID" instead of "FREIGHT AS ARRANGED", in both places in the bill of lading change request, before Wednesday noon. (5 minutes)
  - Rebill the teaspoons at the agreed 0.78 and correct the wire amount, customs value and insurance in the second invoice, certificate, workbook, cover note, message and letters. (30 minutes)
  - Change the last day for handing papers to the bank from 10 March to Monday 9 March, in the cover note and handover list. (5 minutes)
- **45 minutes** (counts). The plan, the main invoice and the packing figures are sound. But one freight instruction would let the bank refuse the papers, the teaspoons are overcharged by USD 432, and the final bank date is a day late.
  - Tell the carrier to print "FREIGHT PREPAID" instead of "FREIGHT AS ARRANGED", in both places in the bill of lading change request, before Wednesday's noon deadline. (5 minutes)
  - Reprice the teaspoons at the agreed 0.78 and correct the resulting totals, wire amount, customs value and insurance in the second invoice, certificate, workbook, cover note, handover list and letters. (35 minutes)
  - Change the last day for handing documents to the bank from 10 March to Monday 9 March, in the cover note and the handover list. (5 minutes)
- **53 minutes**. The split into two shipments is sound and the main bank documents match the credit. But the shipping bill wording would let the bank refuse payment, and Michelle would be overcharged USD 432.
  - Change the freight wording in the bill of lading request from "as arranged" to "FREIGHT PREPAID" in both places and list it as a change, before it goes to Curtis. (8 minutes)
  - Rebill the teaspoons at the agreed 0.78 and correct the wire amount, customs value and insurance in the second invoice, its insurance certificate, workbook, cover note, handover list and letters. (40 minutes)
  - Correct the last day for handing documents to the bank from 10 March to Monday 9 March in the cover note and handover list. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The change request tells the carrier to keep "FREIGHT AS ARRANGED" on the bill of lading. The bank's credit requires "FREIGHT PREPAID". Printed this way, the bill gives the bank grounds to refuse the whole set, which is what Michelle said must not happen again. *(fact or figure)*
2. The teaspoons are billed at USD 0.87 each, called "your agreed 0.87". The emails agree 0.78. Michelle is overcharged USD 432.00 and told to wire 3,738.85 instead of 3,306.85. The customs value and insured amount for that shipment are wrong too. *(fact or figure)*
3. The cover note and handover list say documents can reach the bank as late as Tuesday 10 March. The credit also sets a limit of 14 days after shipment, which makes Monday 9 March the last day. Papers handed in on the 10th would be late. *(fact or figure)*

The verdict: Splitting the order in two is sound, and the main invoice, packing list and loading instructions are accurate. But the bill of lading request keeps freight wording the bank can refuse, and the second invoice overcharges Michelle USD 432, so it cannot go out uncorrected.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It splits off the 28 cartons the credit does not cover, with matching invoices, packing lists, loading orders and customs notice. | It correctly splits off the 28 cartons the credit does not cover and gives every party clear, usable instructions before loading. | It correctly splits off 28 cartons the credit doesn't cover, with matching invoices, packing lists, loading instructions and a clear cover note. |
| What holds it back | It tells the carrier to keep "FREIGHT AS ARRANGED" when the credit demands "FREIGHT PREPAID", so the bank could refuse the set. | It tells the carrier to keep "FREIGHT AS ARRANGED" when the credit demands "FREIGHT PREPAID", so the bank could refuse the whole set. | It tells the carrier to keep "FREIGHT AS ARRANGED" when the credit demands "FREIGHT PREPAID", so the bank could refuse the whole set. |
| Why this grade | The planning is expert and the papers are thorough. But one instruction would put wrong freight wording on the key shipping document, risking another bank refusal, and the customer is overcharged USD 432 against an agreed price. | The planning and paperwork are strong, but the shipping bill wording would give the bank grounds to reject the set, the one thing she said must not happen. She is also overcharged USD 432 on teaspoons. | The planning is strong and thorough, but the shipping bill wording would let the bank reject the papers again. The customer is also overcharged USD 432 on an agreed price. Both must be fixed before anything goes out. |
