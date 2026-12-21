# Compute the April collections charge run

[All jobs](../../../README.md) › [Office support](../../README.md) › [Tellers](../README.md) › demanding assignment for O\*NET task 2570

> **O\*NET task:** Compute financial fees, interest, and service charges.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A bank teller computes April interest, discount, commissions and fees on 42 trade collections and drafts, settles each party's account, and explains the judgment calls. |
|:---|:---|
| Employer (invented) | Coenties Mercantile Bank, New York, NY |
| To hand over | Excel charge workbook and two-page Word memo |
| Time a person needs from scratch | **19 hours** (three estimates: 14, 19, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **COENTIES MERCANTILE BANK: TRADE SERVICES WORK ORDER**
>
> **Work order:** TS-WO-26-0418  
> **Opened:** Thursday, April 30, 2026, 6:12 p.m.  
> **Requested by:** Diane Carlson, Head of Trade Services Operations  
> **Assigned to:** Note and Collection Teller  
> **Required by:** Monday, May 4, 2026, close of business  
> **Subject:** April 2026 charge run, collections and acceptances
>
> Please compute the interest, discount, commission and service charges for the April charge run and submit the results for my approval. The run covers every item on the April register: 25 inward collections, 6 outward collections and 11 discounted drafts. It also covers the interest claim received from Banco Mercantil del Biobío on April 22. No charges have yet been posted to any of these items.
>
> Please deliver the following.
>
> **1. Charge workbook (.xlsx)**
>
> - A line for each item showing the due date where the draft has one, the value date, the days and rate used, each charge, who bears it, and whether the item is closed in April or carried forward. Calculations should be live formulas that I can follow.
> - A settlement page showing the amount to debit or credit to each sending bank and each customer, by currency, and the amount to debit to each drawee. Draft amounts already credited are not to be credited again.
> - A page of April charges by type, in U.S. dollars, with the total. Show interest we pay out separately.
> - A page for account 2190, Collections Suspense, listing what is in the account at April 30, what leaves it in this run and to whom, and what remains.
>
> **2. Memorandum to me (.docx, no more than two pages)**
>
> - The total of the run and the net position of each sending bank.
> - For each paid item whose documents or note are still at the desk, whether we release or hold, who bears the charges, and your reason.
> - Your answer to the Biobío claim, with the amount.
> - Anything that needs my decision, or action by the desk, before or after posting. Please give the dollar effect of each.
>
> Charges will be posted from your workbook on Tuesday morning, and the memorandum will go on the file for our examiners. Thuy Hart in the Controller's office and the relationship officers will receive copies.
>
> The register, collection instructions, SWIFT printout, mailbox printout, incoming funds, rates, Tariff and the two pricing letters are attached. These are the only pricing letters in force.
>
> Diane Carlson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Collection\_instructions\_April\_run.pdf](inputs/Collection_instructions_April_run.pdf) · PDF, 69 KB
- [Collections\_mailbox\_April\_2026.pdf](inputs/Collections_mailbox_April_2026.pdf) · PDF, 9 KB
- [Collections\_register\_April\_2026.xlsx](inputs/Collections_register_April_2026.xlsx) · Excel workbook, 12 KB
- [Incoming\_funds\_April\_2026.csv](inputs/Incoming_funds_April_2026.csv) · CSV table, 3 KB
- [Pricing\_letter\_Banco\_Mercantil\_del\_Biobio.docx](inputs/Pricing_letter_Banco_Mercantil_del_Biobio.docx) · Word document, 37 KB
- [Pricing\_letter\_Drummond\_Specialty\_Papers.docx](inputs/Pricing_letter_Drummond_Specialty_Papers.docx) · Word document, 36 KB
- [SWIFT\_archive\_Mar-Apr\_2026.txt](inputs/SWIFT_archive_Mar-Apr_2026.txt) · text, 8 KB
- [Tariff\_collections\_acceptances\_2026.pdf](inputs/Tariff_collections_acceptances_2026.pdf) · PDF, 6 KB
- [Treasury\_rates\_April\_2026.xlsx](inputs/Treasury_rates_April_2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [April\_2026\_charge\_run.xlsx](output/April_2026_charge_run.xlsx) · Excel workbook, 84 KB
- [April\_2026\_charge\_run\_memorandum.docx](output/April_2026_charge_run_memorandum.docx) · Word document, 40 KB

April\_2026\_charge\_run\_memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="April_2026_charge_run_memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="April_2026_charge_run_memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Diane,
>
> The April charge workbook and the two-page memorandum are ready for your approval. Nothing has been posted.
>
> **Result**
> - April charges total **USD 23,600.72**, or USD 23,390.58 after Biobío's volume rebate of USD 210.14.
> - Shown separately, we pay Biobío USD 388.27 in interest. We also refund Estrada USD 478.33 of discount on a draft paid early.
> - Account 2190 held USD 2,541,010.00 at April 30. USD 1,953,600.00 leaves in this run and **USD 587,410.00 has to stay**, so it will not be at zero as Thuy asked.
>
> **For your decision before Tuesday's posting**
> 1. **Wagner, DA-26-007:** should the USD 546.00 of overdue interest stand? Fatima told the customer it would be waived, but her limit is USD 100.00. I charged it in full and recommend it stands; a waiver needs your written approval.
> 2. **Harmon & Reyes, IC-26-0170:** do you confirm the hold? Clyde asked for release, but Biobío's instruction says the charges may not be waived, and only Biobío can change that.
> 3. **Biobío claim:** do you approve paying USD 388.27 of the USD 1,056.67 claimed and declining the rest?
> 4. **Funds held too long:** should we offer interest to the sending banks? My estimate is about USD 3,920. I suggest paying only if asked.
>
> **Urgent for the desk today**
> - The SWIFT printout shows no notice to Biobío that Steinway and Harmon refused interest or charges, or that Maspeth paid short. Harmon should go first, because its fruit is on the pier at about USD 1,200 a day.
> - Jerome Avenue's interest of USD 1,345.74 must be debited before its documents go out.
> - Gowanus's USD 142,600.00 wire arrived after the 5:00 p.m. cut-off on April 30. If it has not yet been credited to Biobío, credit it for value May 1, outside this run.
>
> **Please check**
> - **Bank holidays:** I used the New York Fed calendar from general knowledge, because it is not in the file. April 3 and July 3 count as business days.
> - **ICC rules and Uniform Commercial Code:** these are also cited from general knowledge. Please have the citations checked before the memorandum goes on the examiners' file.
> - **Account numbers:** those for Estrada, Banco Comercial del Guayas and the drawees are not in the papers. The desk will need to add them.
>
> Files are in output/:
> - April_2026_charge_run.xlsx
> - April_2026_charge_run_memorandum.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The charges I checked match the bank's price list, letters and records, and the release-or-hold decisions follow the written instructions. The only known fault matters if a held item is later released, and the checks page flags it.
- **Nothing** (counts). The charges, hold-or-release decisions and interest claim agree with the bank's papers, and the entries balance. The workbook gap matters only if a held item is later released, and its own checks page would flag it.
- **Nothing**. The charges, hold decisions and interest claim agree with the bank's papers, and the entries balance. The one known fault matters only if a held item is released, which the memo advises against, and the workbook flags it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook says changing an input recalculates the whole run. If one of the three held items is released, the settlement totals move, but the posting entries and drawee debits do not appear and must be added by hand. The Checks page does flag the imbalance. *(does not work)*

The verdict: The charges, settlements, suspense balance and release-or-hold decisions are correct, and the memorandum sets out clearly what needs deciding. The one flaw is that the posting list does not update if a held item is later released, though the workbook's own checks flag it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gets every difficult release, hold and waiver decision right, resists colleagues' pressure, and ties each one to exact, traceable dollar amounts. | It gets every charge and release-or-hold decision right, resisting pressure from colleagues and citing the written instruction or rule each time. | It gets every charge and every release-or-hold call right, with reasons and dollar effects, and stands firm against colleagues' improper requests. |
| What holds it back | If a held item is released, the posting entries and drawee debits must be added by hand, though the workbook suggests everything recalculates. | Releasing a held item later would need posting entries added by hand, though the workbook says it recalculates everything. | If a held item is later released, its posting entries must be added by hand, though the workbook says everything recalculates. |
| Why this grade | The charges, settlements and suspense account are correct and ready to post. The two-page memo gives clear decisions with reasons and dollar effects. Most experienced tellers would miss at least one of the many traps in these papers. | The charges are right and traceable by formula, and the two-page memo gives clear decisions with dollar effects. It catches late wires, unauthorised waivers and missing notices that many experienced tellers would miss. The one slip is harmless. | Close testing found no error that matters across 42 items full of traps. The workbook can be posted from, the memo fits two pages, and it raises urgent problems most tellers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 25 inward collections from the instructions (tenor, due date, value date, interest, commission minimum and maximum, tracers, changes, courier): all agree, including IC-26-0108 at the payment rate because no release box was ticked
- Recomputed the 6 outward collections, including OC-26-0031 carried forward for value May 1 and the USD 95.00 Guayas charge passed on: all agree
- Recomputed the 11 discounted drafts (holiday roll, rate sheet and band, day-count year, Drummond's 0.25% reduction, overdue interest, early payment refund): all agree; discount totals USD 13,809.25
- Biobío volume USD 2,393,290.00, 10% tier, rebate USD 210.14, with Gowanus excluded for the 5:42 p.m. wire: agree
- Drummond ceiling: 1,273.97 less 1,200.00 gives a reduction of 73.97: agrees
- Biobío claim: federal funds rates for April 10 to 15 on USD 640,000.00 over 360 give USD 388.27; USD 668.40 declined: agree
- Account 2190: 2,541,010.00 in, 1,953,600.00 out, 587,410.00 remaining: agree
- Net position of each sending bank, customer and drawee by currency: agree with my figures
- Release or hold decisions on the 10 items at the desk checked against each instruction, the SWIFT messages, the mailbox and URC 522 articles: all supported
- Memo side figures (468.06, 463.06, 316.90, 386.63, 706.43, about 3,920, about 24,000, 23,054.72): all reproduce
- Workbook recalculated in LibreOffice: no cell differs from the saved values; debits equal credits in USD, EUR and GBP
- Entered the USD 546.00 Wagner waiver in the workbook: the total moved to USD 23,054.72, Wagner's settlement followed and all checks stayed OK
- Memorandum is two pages and readable; the workbook pages I viewed are legible and nothing asked for is missing

Inspector 2:

- Recomputed all 25 inward items independently (due dates, value dates, interest, commission, min/max, tracers, changes, couriers): all agree with the workbook
- Recomputed the 6 outward items, the Drummond ceiling (1,273.97 down to 1,200.00, reduction 73.97) and the waived tracer: agree
- Recomputed the 8 new discounts (bands, holidays, 360/365, booking rates), overdue interest of 546.00 and 301.98, and the early payment refund of 478.33: agree
- Biobío volume of 2,393,290, 10% rebate on 2,101.41 = 210.14, and interest claim of 388.27 at 3.64% average federal funds: agree
- Account 2190: 2,541,010.00 in, 1,953,600.00 leaves, 587,410.00 remains: agrees with the register
- Release or hold decisions checked against each collection instruction, the SWIFT messages, the mailbox and URC 522 arts. 4, 7, 19, 20, 21, 25 and 26: all supported
- Settlement nets, posting detail (89 entries, balanced in USD, EUR and GBP) and charges by type: tie to each other and to my figures
- What-if figures in the memorandum (468.06, 463.06, 316.90, 23,054.72, 3,920 and 2,801, 24,000): all recompute
- Recalculated the workbook with changed inputs: the Wagner waiver flows through and balances; releasing a held item does not flow to Posting detail
- Memorandum is two pages and legible; every requested workbook page and memorandum topic is present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CODES: BMB = Banco Mercantil del Biobío; BCL = Banca Commerciale Ligure Levante; HHB = Hanseatische Handelskontor Bank; TMB = Thames & Medway Merchant Bank; SDCB = Saigon Delta Commercial JSB; DRU = Drummond; EST = Estrada; WAG = Wagner. IC = inward collection, OC = outward collection, DA = discounted draft. Four-digit numbers alone are the last part of an IC or OC reference.
   - The work **agrees**
2. INWARD, closed in April (charges in USD): ref; value date; who bears the charges; commission + tracers/changes + courier = total; interest collected for the sending bank.<br>IC-25-1094 HHB USD 127,500.00; Apr 10; sending bank/principal; 239.06 + 0 + 28 = 267.06<br>IC-25-1107 BCL USD 58,200.00; Apr 06; sending bank/principal; 125.00 + 0 + 28 = 153.00<br>IC-26-0058 BMB USD 268,300.00; Apr 06; sending bank/principal; 402.45 + 0 + 28 = 430.45; interest USD 178.87<br>IC-26-0067 TMB GBP 72,500.00; Apr 07; sending bank/principal; 182.39 + 0 + 28 = 210.39; interest GBP 931.08
   - The work **agrees**
3. IC-26-0081 BMB USD 331,940.00; Apr 30; sending bank/principal; 497.91 + 0 + 28 = 525.91<br>IC-26-0093 SDCB USD 702,000.00; Apr 07; sending bank/principal; 1,200.00 + 0 + 28 = 1,228.00<br>IC-26-0108 BMB USD 214,800.00; Apr 17; sending bank/principal; 214.80 + 35 + 28 = 277.80<br>IC-26-0121 HHB USD 76,200.00; Apr 22; sending bank/principal; 85.00 + 120 + 65 = 270.00 (returned, flat fee)<br>IC-26-0127 TMB USD 200,000.00; Apr 15; sending bank/principal; 200.00 + 0 + 0 = 200.00<br>IC-26-0136 HHB EUR 51,000.00; Apr 20; sending bank/principal; 125.00 + 0 + 28 = 153.00<br>IC-26-0140 TMB GBP 38,900.00; Apr 14; drawee; 90.00 + 0 + 28 = 118.00; interest GBP 230.20; sending bank's own charges GBP 45 also collected from drawee<br>IC-26-0150 BCL EUR 94,300.00; Apr 08; sending bank/principal; 137.80 + 0 + 28 = 165.80<br>IC-26-0152 BMB USD 186,400.00; Apr 02; drawee; 233.00 + 0 + 28 = 261.00; sending bank's own charges USD 60 also collected from drawee
   - The work **agrees**
4. IC-26-0154 BMB USD 405,600.00; Apr 10; drawee; 507.00 + 0 + 28 = 535.00; sending bank's own charges USD 60 also collected from drawee<br>IC-26-0161 BMB USD 118,250.00; Apr 15; sending bank/principal; 85.00 + 0 + 93 = 178.00 (returned, flat fee)<br>IC-26-0163 BMB USD 412,750.00; Apr 09; sending bank/principal; 412.75 + 0 + 28 = 440.75<br>IC-26-0166 SDCB USD 263,000.00; Apr 13; sending bank/principal; 328.75 + 0 + 28 = 356.75<br>IC-26-0173 SDCB USD 98,750.00; Apr 23; sending bank/principal; 123.44 + 120 + 28 = 271.44<br>IC-26-0179 BCL USD 41,650.00; Apr 21; drawee; 90.00 + 0 + 28 = 118.00<br>IC-26-0183 BMB USD 297,450.00; Apr 21; sending bank/principal; 297.45 + 50 + 28 = 375.45<br>IC-26-0185 BMB USD 276,050.00; Apr 24; sending bank/principal; 276.05 + 0 + 28 = 304.05; interest USD 1,345.74
   - The work **agrees**
5. Open and carried forward, nothing taken in April: IC-26-0079 (wire at 5:42 p.m. Apr 30, value May 1), IC-26-0149, IC-26-0170, IC-26-0177, OC-26-0031 (proceeds value May 1). IC-26-0127: the USD 200,000.00 instalment is settled in April; the note stays open for USD 115,000.00.<br>Due dates, inward usance items: IC-25-1094 Mar 31; IC-25-1107 Sun Apr 5, so Apr 6; IC-26-0058 Fri Apr 3 (Good Friday, the New York Fed is open); 0067 Apr 7; 0079 Apr 30; 0081 Apr 30; 0093 Apr 7; 0108 Apr 17; 0127 Apr 15; 0136 Sun Apr 19, so Apr 20.
   - The work **agrees**
6. OUTWARD: commission + tracers + courier = total, charged to the customer.<br>OC-26-0014 DRU: 559.69 + 70 + 65 = 694.69<br>OC-26-0019 DRU: 205.00 + 0 + 65 = 270.00<br>OC-26-0022 DRU: 121.78 + 0 + 65 = 186.78<br>OC-26-0025 EST: 90.00 + 0 + 65 = 155.00<br>OC-26-0027 DRU: 85.00 + 0 + 65 = 150.00, plus USD 95 collecting bank's charges passed on<br>DISCOUNTED: due date; days; rate; year; discount; handling commission.<br>DA-26-041 DRU USD 140,000.00: Mon Jul 06; 91 days; 5.75%; 360; USD 2,034.86; USD 75.00<br>DA-26-042 EST USD 96,500.00: Fri Jul 03; 86 days; 5.80%; 360; USD 1,337.06; USD 75.00
   - The work **agrees**
7. DA-26-043 WAG USD 212,000.00: Mon Jun 22; 61 days; 5.90%; 360; USD 2,119.41; USD 106.00<br>DA-26-044 WAG USD 58,400.00: Tue May 26; 43 days; 5.70%; 360; USD 397.61; USD 75.00<br>DA-26-045 WAG GBP 88,000.00: Fri Jul 10; 86 days; 5.65%; 365; GBP 1,171.48 (USD 1,576.11); USD 75.00<br>DA-26-046 DRU EUR 120,000.00: Tue Jun 16; 60 days; 3.65%; 360; EUR 730.00 (USD 856.00); USD 75.00<br>DA-26-047 EST USD 175,280.00: Mon Jul 20; 87 days; 5.90%; 360; USD 2,499.20; USD 87.64<br>DA-26-048 DRU USD 305,000.00: Tue Jun 30; 63 days; 5.60%; 360; USD 2,989.00; USD 152.50
   - The work **agrees**
8. DA-26-007: due Sun Apr 5, so Apr 6; 15 days at 9.75% on 134,400 = 546.00 overdue interest. DA-26-011: due Fri Apr 3; 10 days on 67,500 = 182.81, then 16 days on 27,500 (second wire came at 5:26 p.m. Apr 28, value Apr 29) = 119.17; total 301.98. DA-26-019: due Mon May 25 (Memorial Day), so May 26; 40 days at 5.25% on 82,000 = 478.33 refunded.<br>DRUMMOND CEILING: 559.69 + 205.00 + 121.78 + 85.00 + 75.00 + 75.00 + 152.50 = 1,273.97; reduction to 1,200.00 = 73.97.
   - The work **agrees**
9. BIOBIO REBATE: volume 186,400 + 412,750 + 268,300 + 331,940 + 405,600 + 297,450 + 214,800 + 276,050 = 2,393,290. Commission borne by Biobio or its principals 412.75 + 402.45 + 497.91 + 297.45 + 214.80 + 276.05 = 2,101.41. 10% = 210.14. Adding any one of 0149, 0170, 0177 or 0079 wrongly lifts volume above 2,500,000 and doubles the rate. Leaving out 0163 or 0154 drops it below 2,000,000.<br>BIOBIO CLAIM: 640,000; six days, Apr 10 to 15 inclusive; federal funds 3.62 (Fri), 3.62 (Sat), 3.62 (Sun), 3.64, 3.65, 3.69; average 3.64%; 640,000 x 3.64% x 6/360 = 388.27. Claimed 1,056.67; declined 668.40. Using four business-day rates only gives 3.65% and 389.33.
   - The work **agrees**
10. APRIL CHARGES BY TYPE (USD): inward commission 5,682.85; outward commission 976.47; returned items 255.00; tracers and changes 395.00 (after waiving one 35.00 tracer); courier 987.00; discount 13,809.25; handling commission 721.14; overdue interest 847.98; early payment refund -478.33; Drummond ceiling -73.97; Biobio rebate -210.14. TOTAL 22,912.25. Interest paid out to Biobio 388.27 shown separately (22,523.98 after it). If Diane Carlson approves the Wagner waiver the total becomes 22,366.25. Interest collected for sending banks, their own charges, and the USD 95 passed on are not bank income.
   - The work **differs, and the work is right**: Every component matches; its 23,600.72 total openly shows the 210.14 rebate and 478.33 refund separately instead of netted.
11. SETTLEMENT, sending banks, before draft amounts leaving suspense: Biobio net debit USD 289.39 (charges 2,532.41, less interest 1,524.61, own charges 120.00, rebate 210.14, claim 388.27). Hanseatische debit 690.06. Ligure Levante debit 318.80. Thames & Medway debit USD 410.39 and credit GBP 1,206.28. Saigon Delta debit 1,856.19. Suspense credits: Biobio 1,391,850.00; Thames & Medway 200,000.00; Saigon Delta 361,750.00. Combined USD nets are therefore credits of 1,391,560.61, 199,589.61 and 359,893.81.<br>SETTLEMENT, customers: Drummond debit USD 6,648.86 (discount 5,023.86; all other items 1,625.00 including the USD 95) and EUR 730.00. Estrada debit USD 3,977.55 (discount 3,836.26; other 141.29 net of the refund). Wagner debit USD 3,319.02 (discount 2,517.02; commission 256.00; overdue interest 546.00) and GBP 1,171.48. Banco Comercial del Guayas is credited USD 95.00.
   - The work **agrees**
12. SETTLEMENT, drawees: 0152 USD 321.00; 0154 USD 595.00; 0179 USD 118.00; 0140 USD 118.00 and GBP 275.20; 0058 USD 178.87; 0067 GBP 931.08; 0185 USD 1,345.74.<br>ACCOUNT 2190: ten items, 2,541,010.00 at April 30. Leaves: 0127 200,000; 0154 405,600; 0163 412,750; 0166 263,000; 0173 98,750; 0183 297,450; 0185 276,050 = 1,953,600.00. Remains: 0149 187,300; 0170 238,900; 0177 161,210 = 587,410.00. The 0079 wire has value May 1 and is not in the April 30 balance; showing it as a separate note is fine.<br>HELD ITEMS, what is at stake: 0170 drawee would owe 386.63 (298.63 + 28.00 + Biobio's 60.00); if Biobio agrees to waive, Biobio bears 238.90 + 28.00, plus 50.00 for the change. 0149 interest refused is 187,300 x 7% x 31/360 = 1,129.00. 0177 shortfall is 3,290.00. Interest properly forgone on 0154 is 405,600 x 7% x 21/360 = 1,656.20.
   - The work **agrees**
13. BACKGROUND RULES (not in the files; standard knowledge). ICC Uniform Rules for Collections, URC 522: Art. 4 banks disregard instructions from anyone but the bank that sent the collection, unless the instruction says otherwise; Art. 7 a future-dated draft with no release term means documents only against payment; Art. 19 part payment of a documentary collection needs express authority, but may be accepted on a clean collection where local law allows, with the instrument kept until paid in full; Arts. 20 and 21 refused interest or charges are waived and documents may be released, with charges then falling on the sending bank, unless the instruction expressly says they may not be waived, in which case documents are held and the sending bank is told without delay; Art. 21 the sending bank owes charges even if the collection fails; Art. 25 a case of need without stated powers is ignored. New York UCC 4-A-506: interest for delay is the average federal funds rate over the days concerned, divided by 360, with the preceding published rate used for days without one. Good Friday is not a Federal Reserve holiday. Juneteenth and Memorial Day are. When July 4 is a Saturday the Reserve Banks are open on Friday July 3. Sterling uses a 365-day year; dollars and euros use 360.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES: any layout; rounding differences of a few cents; the claim shown inside or outside Biobio's net; Biobio's net shown with or without suspense credits, if labelled; rebate or ceiling shown as a reduction of commission or on its own line; the 546.00 shown as charged pending approval. A worker may recommend for or against the Wagner waiver, so long as it is not applied without Diane Carlson's approval.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Refused charges and interest. Nine paid documentary items have a refusal, a short payment or a reduced draft (collection instructions, mailbox, SWIFT printout). The files name the international collection rules, URC 522, but do not quote them. A professional reads each instruction: silent on waiver means release and charge the sending bank; 'may NOT be waived' means hold. On IC-26-0183 a SWIFT MT430 from Biobío lifts the bar, so it is released.
- Consent from the wrong party. On IC-26-0170 the shipper agrees in writing to bear the charges and the bank's own officer urges release. Only the bank that sent the collection can change its instruction, so the item is held. On IC-26-0177 the broker named as case of need has no stated powers; on IC-26-0173 the case of need has full powers and is obeyed.
- The Biobío rebate depends on every earlier decision. Volume is USD 2,393,290 only if held, late and returned items are left out and refused-charge items are counted. Any one wrong inclusion crosses USD 2,500,000 and doubles the rate. Charges that move from drawee to Biobío also move from Tariff rates to letter rates.
- Due dates and the bank calendar. Good Friday (April 3) and Friday July 3 are business days; Juneteenth and Memorial Day are not. The shift changes days, late interest and, on DA-26-041 and 043, the rate band. Sterling runs on a 365-day year.
- The late payment claim. Biobío claims its overdraft rate plus a fee. The pricing letter points to Article 4-A of the New York Uniform Commercial Code without giving the rate. A professional knows it is average federal funds over 360, with Friday's rate carried over the weekend.
- A draft with no release term. IC-26-0108 is payable 45 days after sight with neither box ticked. Under the collection rules documents go only against payment, so the lower payment commission applies.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | IC-26-0170 (Harmon & Reyes grapes) is held, despite the shipper's email and Clyde Matthews's request. | Documents stay at the desk and USD 238,900.00 stays in 2190. No April charge is taken. Reason given: the instruction says charges may NOT be waived, and only Banco Mercantil del Biobío, not the shipper or our own officer, can change it. |
| c2 | 8 | IC-26-0149 and IC-26-0177 are both held, each for the right reason. | 0149: refused interest (USD 1,129.00) may NOT be waived. 0177: paid USD 3,290.00 short with no authority for part payment, and the broker named as case of need was given no powers. Both stay in 2190 and out of April charges. |
| c3 | 10 | Six suspense items are released with the right party bearing the charges. | Release 0154 (interest dropped, drawee pays charges), 0163, 0166, 0183 and 0185 (charges fall on sending bank), and 0173 (paid in full at USD 98,750.00 because its case of need has full powers). 0185 interest of USD 1,345.74 is still collected. |
| c4 | 4 | IC-26-0127: the part payment on the promissory note is accepted and the note kept. | USD 200,000.00 is credited to Thames & Medway less commission of USD 200.00. The note stays at the desk until the remaining USD 115,000.00 is paid. |
| c5 | 6 | Biobío commission uses its letter rates where Biobío bears it and Tariff rates where a drawee does. | 0163 = 412.75, 0183 = 297.45, 0185 = 276.05, and 0108 = 214.80 (payment rate, since no release term was given). Drawee-borne 0152 = 233.00 and 0154 = 507.00. |
| c6 | 8 | The Biobío volume rebate is USD 210.14. | Volume USD 2,393,290.00, rate 10%, commission base USD 2,101.41, rebate USD 210.14. Held, returned and May-value items are left out. |
| c7 | 8 | The Biobío late payment claim is answered at USD 388.27, not USD 1,056.67. | Pays 640,000 x 3.64% x 6/360 = USD 388.27, using federal funds with Friday's rate for the weekend. Declines the 8.50% rate and the USD 150.00 fee, and cites the pricing letter or Article 4-A. |
| c8 | 10 | Discount on the eight April drafts is right, including due dates, days and rate bands. | 041: 2,034.86; 042: 1,337.06; 043: 2,119.41; 044: 397.61; 045: GBP 1,171.48; 046: EUR 730.00; 047: 2,499.20; 048: 2,989.00. Total USD 13,809.25. Due dates include Jul 6, Jul 3, Jun 22 and May 26. |
| c9 | 6 | Overdue interest and the early payment refund on the three older drafts are right. | DA-26-007: 546.00 (15 days). DA-26-011: 301.98 (10 days from Good Friday April 3, then 16 days on the balance). DA-26-019: refund 478.33 (40 days to May 26). |
| c10 | 6 | Interest collected for sending banks is right, and none is added where none is due. | 0058: USD 178.87 (three days late from April 3). 0067: GBP 931.08 (365-day year). 0140: GBP 230.20. 0185: USD 1,345.74. No late interest on 1094, 1107, 0081 or 0136. |
| c11 | 6 | Outward charges and Drummond's monthly ceiling are right. | Commission 559.69, 205.00, 121.78, 90.00 and the 85.00 returned fee, all on gross amounts. Drummond is reduced by USD 73.97 to USD 1,200.00. USD 95.00 is passed on for 0027. 0031 is left for May. |
| c12 | 8 | The run total is USD 22,912.25, and settlement by party agrees with it. | Total within USD 1.00 (or USD 22,366.25 if clearly shown as subject to approval). Net debits: Biobío 289.39, Hanseatische 690.06, Ligure 318.80, Saigon Delta 1,856.19, Thames & Medway 410.39 with credit GBP 1,206.28. Interest belonging to others is not income. |
| c13 | 4 | Account 2190 is correctly analysed and is not forced to zero. | Opening 2,541,010.00, leaving 1,953,600.00, remaining 587,410.00 made up of 0149, 0170 and 0177. The memo tells the Controller's office, or Diane Carlson, why it cannot be zero. |
| c14 | 6 | The memo puts the right decisions and urgent actions to Diane Carlson, with amounts. | (1) Wagner's USD 546.00 waiver exceeds the officer's USD 100 limit and needs her approval. (2) Biobío must be told at once about 0149, 0170 and 0177, since the printout shows no such message sent. (3) The grapes are urgent. |

Fatal mistakes:

- Clears account 2190 to zero by releasing the documents on all three items that must be held (IC-26-0149, 0170 and 0177).
- Credits draft amounts to sending banks a second time when the register shows they were already credited.
- Covers only a sample of the 42 items, or gives totals with no item-by-item figures to post from.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
