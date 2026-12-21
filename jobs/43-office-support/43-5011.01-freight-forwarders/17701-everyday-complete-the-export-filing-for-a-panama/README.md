# Complete the export filing for a Panama container

[All jobs](../../../README.md) › [Office support](../../README.md) › [Freight Forwarders](../README.md) › everyday assignment for O\*NET task 17701

> **O\*NET task:** Complete customs paperwork.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in the U.S. export customs filing sheet for a 66-line container of restaurant equipment and supplies going from Atlanta to a franchisee in Panama. |
|:---|:---|
| Employer (invented) | Chattooga Restaurant Brands, Inc., Atlanta, GA |
| To hand over | Completed EEI filing sheet (Excel workbook) |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#intl-docs | Tuesday, August 18, 2026**
>
> **Carmen Simmons** 1:42 PM  
> Linh, need the EEI filing sheet for the Panama Store 5 container. SO 718264, invoice EX26-0418 Rev B, sails Savannah Saturday. Yours start to finish please.
>
> **Carmen Simmons** 1:43 PM  
> Use the blank IL-07 in the folder. Fill every tab: Shipment, EEI Lines, Not Filed, Crosswalk. Kenneth keys straight from it into AESDirect, so it has to be ready to go, not a draft.
>
> **Kenneth Griffin** 1:47 PM  
> House Notes tab still applies. Item master extract is from Friday and every item on this order is classified, so take codes, units and ECCNs from there. I do want the crosswalk line by line, all 66. That's what I check against before I hit transmit.
>
> **Carmen Simmons** 1:49 PM  
> Rev B is the right invoice. Cheryl reissued after Emeka cut two furniture lines at loading. Packing list matches it. Booking amendment 2 came in this morning with container and seal.
>
> **Carmen Simmons** 1:50 PM  
> Customer profile is in there too, Sara updated it this month.
>
> **Kenneth Griffin** 1:52 PM  
> Leave my sign-off and the ITN blank. Carrier wants the ITN by 5 tomorrow, so I need the sheet by 10 AM.
>
> **Carmen Simmons** 1:53 PM  
> One Excel file back here, same form. Save it as EEI_Filing_Sheet_IL-07_718264.xlsx. Thanks
>
> 📎 Commercial_Invoice_EX26-0418_RevB.pdf  
> 📎 Packing_List_PL-718264.xlsx  
> 📎 Booking_Confirmation_SAV6340817.pdf  
> 📎 Item_Master_Export_Class_Extract.xlsx  
> 📎 Customer_Profile_60418.docx  
> 📎 EEI_Filing_Sheet_IL-07_blank.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Booking\_Confirmation\_SAV6340817.pdf](inputs/Booking_Confirmation_SAV6340817.pdf) · PDF, 3 KB
- [Commercial\_Invoice\_EX26-0418\_RevB.pdf](inputs/Commercial_Invoice_EX26-0418_RevB.pdf) · PDF, 14 KB
- [Customer\_Profile\_60418.docx](inputs/Customer_Profile_60418.docx) · Word document, 37 KB
- [EEI\_Filing\_Sheet\_IL-07\_blank.xlsx](inputs/EEI_Filing_Sheet_IL-07_blank.xlsx) · Excel workbook, 14 KB
- [Item\_Master\_Export\_Class\_Extract.xlsx](inputs/Item_Master_Export_Class_Extract.xlsx) · Excel workbook, 12 KB
- [Packing\_List\_PL-718264.xlsx](inputs/Packing_List_PL-718264.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EEI\_Filing\_Sheet\_IL-07\_718264.xlsx](output/EEI_Filing_Sheet_IL-07_718264.xlsx) · Excel workbook, 25 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carmen, Kenneth: the EEI filing sheet for SO 718264 is ready to key, with all four tabs filled. Kenneth's sign-off and the ITN are blank.
>
> | | Codes | EEI lines | Value USD | Gross kg |
> |---|---|---|---|---|
> | File | 23 | 29 | 203,085 | 6,825 |
> | Not filed, NOEEI 30.37(a) | 14 | – | 11,617 | 912 |
> | **Total** | **37** | **29** | **214,702** | **7,737** |
>
> All 66 lines are on the Crosswalk and tie to invoice Rev B and the packing list. The only differences are whole-number rounding: \$0.15 and 0.3 kg. Origins, units and HS codes on the invoice agree with the item master.
>
> **Kenneth, when you key it:**
> - **Port of unlading:** this is entered as Manzanillo, Panama. The Schedule K code isn't in the order files, so pick it in AESDirect under Panama, not Mexico.
> - **Parties related is Y:** the customer profile shows we hold 12.5% of the consignee's voting shares, and the threshold is 10%.
> - **Value basis:** packing and inland freight (\$3,385) are spread over all lines. Ocean freight and insurance are left out. The no-charge lines, 32 and 66, are in at \$545 and \$620.
> - **Lines 1 and 2 (3924.10.4000):** the unit is X, so leave the quantity empty.
> - **ECCN 5A992.c:** this applies to line 22 (POS terminals) and line 24 (router). The router is only \$904 but is filed because its code totals \$6,858 with the headset. I used C33 (no license required) on every line.
> - **Inbond and FTZ:** I entered "not in bond" and no FTZ because nothing in the files shows either. Correct these if you know otherwise.
>
> **Carmen:** the B/L needs the NOEEI 30.37(a) legend as well as the ITN. Shipping instructions are due at the carrier at 5 PM tomorrow, the same cutoff as the ITN.
>
> "Prepared by" shows Linh, August 18, 2026. No surname was in the files, so add it if the form needs one.
>
> The file is `output/EEI_Filing_Sheet_IL-07_718264.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every code, value, weight and quantity rechecked against the invoice, packing list and item master agrees. Shipment details match the booking and customer profile, totals tie out, and the sign-off and ITN are left blank as asked.
- **Nothing** (counts). Every code, value, weight and quantity was recalculated from the invoice, packing list and item list, and all match. Shipment details agree with the booking and customer profile, and only the sign-off and confirmation number are blank, as asked.
- **Nothing**. I recalculated all 66 invoice lines against the invoice, packing list and item list. Every code, value, weight and quantity matches, the house rules are followed, and the shipment details agree with the booking and customer profile.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The export filing sheet is complete and ready to key. All 66 invoice lines trace correctly to 29 filed lines or the not-filed list, and values, weights, codes and party details match the source documents. No mistakes were found.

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
| What it does best | All 66 invoice lines trace through to 29 correct filing lines, with formulas that tie values and weights back to the invoice and packing list. | All 66 invoice lines are correctly coded, costed, weighed and grouped into 29 filing lines, with totals that tie to the invoice and packing list. | All 66 invoice lines trace by live formula to 29 correct filing lines, and the totals tie to the invoice and packing list. |
| What holds it back | The foreign port's numeric code is not supplied, so Kenneth must pick the right Manzanillo himself when keying. | The foreign port's numeric code is left for Kenneth to look up, though the sheet says so and tells him which Manzanillo to pick. | The port code for Manzanillo is not supplied, so Kenneth must pick the port himself when keying. |
| Why this grade | Every tab is complete and follows the house rules. It handles the easy-to-miss points: part-ownership, no-charge goods, origin splits, the low-value test and shared charges. Kenneth could key from it immediately; most professionals would slip somewhere. | I rechecked every line against the invoice, packing list and item master and found no errors. It avoids the usual traps, such as related parties, no-charge goods and the low-value test, and Kenneth can key from it directly. | Every tab is complete and correct. It avoids the usual traps: related parties, shipping address, no-charge goods, dozens, the low-value test and encryption codes. Kenneth can key from it and check every line, with only one port code to look up. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 66 invoice lines, codes, values, weights and shipment details match the source papers and house rules. The cover message miscounts product codes, but the filing is keyed from the sheet, which is right.
- **Nothing** (counts). The filing sheet is complete, follows the house rules and matches the invoice, packing list, booking and product records. The wrong code count is only in the covering message; nobody types it into the filing.
- **Nothing**. The filing sheet is complete and matches the invoice, packing list, product records and house rules. Only the cover message miscounts product codes; nobody keys from that count, and its line count, values and weights are right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The summary table in the cover message says 23 product codes are filed and 37 exist in total. The filing sheet itself correctly has 21 filed and 35 in total, so the message does not match the file. *(fact or figure)*

The verdict: The export filing sheet is complete and ready to key: all 66 invoice lines, values, weights, codes and shipment details match the source documents. The only error is in the cover message, which miscounts the product codes by two.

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
| What it does best | Every filing line's value, quantity, weight and origin recomputes correctly from the invoice, packing list and item master, with a full 66-line tie-out. | All 66 invoice lines are correctly coded, valued, grouped and tied to the invoice and packing list, so the sheet can be keyed straight in. | All 66 invoice lines are coded, costed and tied out to the invoice and packing list, so the filing can be keyed straight from it. |
| What holds it back | The cover message miscounts the product codes (23 and 37 instead of 21 and 35), and the port code is left to look up. | The cover message miscounts product codes (23 and 37 instead of 21 and 35), and the port code is left for Kenneth to look up. | The cover message miscounts product codes (23 filed and 37 total, not 21 and 35), and the port code is left for Kenneth to pick. |
| Why this grade | The form is complete and can be keyed as it stands. It handles the traps correctly: free-of-charge goods, related parties, low-value exemptions and encryption codes. The only error is a miscount in the message, which does not affect the filing. | The form is complete and correct, including the easily missed ownership link, low-value test and no-charge goods. Most people would slip somewhere across 66 lines. The only error is a harmless count in the message. | The customs filing sheet is complete and correct, including traps such as the related-party flag, free goods and the low-value test. The only error is a wrong count in the message, which nobody keys from. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 66 crosswalk lines from the invoice PDF, packing list and item master. Codes, D/F, net value, packing/inland share, EEI value, pieces, net kg, gross kg and EEI line number all match the sheet.
- Compared the invoice with the item master and packing list. HS prefix, origin, unit of measure, pieces per unit and quantities agree on all 66 lines.
- Regrouped by code + D/F + ECCN and applied the \$2,500 test to each code total. This gives 29 EEI lines, USD 203,085 and 6,825 kg filed, and USD 11,617 and 912 kg not filed, all matching.
- Recomputed Qty 1 and Qty 2 (KG, NO, DOZ, X). All are right, including 14 DOZ / 44 KG for the men's polos.
- Checked the tie-outs to the invoice goods total, no-charge memo, CIP total, and net and gross lb. Only the stated rounding differences of \$0.15 and 0.3 kg remain.
- Checked the Shipment tab (SRN, booking, vessel, ETD, container, seal, EIN + suffix, cargo-origin address, consignees, related-party and routed flags, mode, port and inbond codes) against the files and AES practice. No errors found.
- Checked that sign-off and ITN are blank, the form labels are unchanged, descriptions are 45 characters or fewer, and the page images are readable. All fine.
- Counted distinct codes for the message's summary table: 21 filed, 14 not filed, 35 in total. The message says 23, 14 and 37.

Inspector 2:

- Extracted all 66 invoice lines: extensions, 5% allowance, goods total 210,151.85, charges and total due 217,314.85 all recompute.
- Checked invoice against item master for HS heading, origin, unit and pieces per unit: no mismatches. Packing list quantities match on every line.
- Rebuilt the crosswalk for all 66 lines (code, D/F, net value, freight and packing share, pieces, net and gross kg): every row matches.
- Regrouped by code, D/F and ECCN and applied the \$2,500 test on code totals: 29 EEI lines, 14 codes not filed, same order, values, weights and quantities as submitted.
- Totals: filed 203,085 USD and 6,825 kg, not filed 11,617 USD and 912 kg. Both match, and the rounding differences of 0.15 USD and 0.288 kg are confirmed.
- Counted distinct Sched B / HTSUS codes: 21 filed and 14 not filed, 35 in all. The message says 23 and 37, which is wrong.
- Shipment tab checked against booking amendment 2, customer profile and house notes (SRN, voyage, container, seal, dates, EIN plus suffix, cargo origin address, related party, consignee type): all correct.
- AES entries checked (mode 11, port 1703, inbond 70, OS, C33, unit X with no quantity, NOEEI 30.37(a)): correct. Descriptions are all 45 characters or fewer with no brand names or item numbers.
- Sign-off and ITN are blank as asked, the file name is right, and the page images I opened (Shipment, EEI Lines, Not Filed, two of the Crosswalk pages) are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total EEI-basis value is \$214,702: net goods \$210,151.85 + no-charge goods at customs value \$1,165.00 + packing \$1,960 + inland freight to Savannah \$1,425 = \$214,701.85. Ocean freight \$3,280 and marine insurance \$498 are excluded. Spread factor is 3,385 / 211,316.85 = 1.60186%.
   - The work **agrees**
2. 29 EEI lines are filed, total \$203,085 and 6,825 kg. Codes are grouped by Sched B, D/F and ECCN (35 codes in all, 21 filed).
   - The work **agrees**
3. 14 codes are at or under \$2,500 and not filed, total \$11,617 and 912 kg, legend NOEEI 30.37(a): 3923.50, 4016.91, 4818.30, 4819.40, 4911.10, 6106.10, 7324.10, 7615.10, 8205.51, 8302.20, 8421.21, 8443.32, 9025.19, 9403.70. Filed plus unfiled weight is 7,737 kg, matching 17,057.8 lb gross; container tare is left out.
   - The work **agrees**
4. Largest line: 8419.81.9040 D, 6 NO, \$58,232, 1,214 kg (invoice lines 1-3). Its foreign line is 3 NO, \$4,266, 96 kg (lines 4-5).
   - The work **agrees**
5. D/F parts under \$2,500 are still filed where the code total is over: 3924.10.4000 F \$748, 7323.93.0060 D \$1,134 (65 kg), 8517.62.0090 F \$904 (5A992.c). Refrigerator line 10 is D, \$8,224, under the item master remark.
   - The work **agrees**
6. Units: 6105.10.0010 F is 14 DOZ and 44 KG, \$2,970; 3924.10.4000 is unit X with no quantity; 8528.52.0000 F is 8 NO, \$6,950, including the no-charge warranty monitor; 4819.20.0040 D is 605 KG net, \$3,753, 662 kg shipping weight.
   - The work **agrees**
7. Shipment data: SRN 718264EX260418; predeparture (2); booking SAV6340817; mode 11 vessel containerized; port of export 1703 Savannah; unlading Manzanillo, Panama; destination Panama (PA); state of origin GA; export date 08/22/2026; not in-bond (70); no FTZ; hazmat N; routed N; carrier BATL; ANTILLES COURIER 634S; container BATU4172656; seal BA0932714.
   - The work **agrees**
8. Parties: related = Y (USPPI holds 12.5% of consignee, 10% or more); USPPI address is the Union City DC, not headquarters, EIN 58-2999041 + 00; ultimate consignee type D, Direct Consumer; intermediate consignee Corozal Aduanas y Logistica, S.A.; agent N/A. Every line uses export code OS and license code C33 (NLR).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
