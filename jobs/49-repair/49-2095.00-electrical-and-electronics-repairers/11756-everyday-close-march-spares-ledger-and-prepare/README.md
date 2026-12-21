# Close March spares ledger and prepare requisitions

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electrical and Electronics Repairers, Powerhouse, Substation, and Relay](../README.md) › everyday assignment for O\*NET task 11756

> **O\*NET task:** Maintain inventories of spare parts for all equipment, requisitioning parts as necessary.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Close a transit railroad's March ledger of substation spare parts against the quarterly count, then prepare vendor requisitions covering second-quarter maintenance jobs. |
|:---|:---|
| Employer (invented) | Hudson & Harlem Rapid Transit Corporation, New York, NY |
| To hand over | Completed spare parts ledger and requisition workbook, both Excel |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Murphy, Superintendent, Traction Power Maintenance <m.murphy@hhrapidtransit.org>  
> **To:** Jose Vega, Powerhouse and Substation Electrician <j.vega@hhrapidtransit.org>  
> **Date:** Monday, April 6, 2026  
> **Subject:** March spare parts ledger and second quarter requisitions
>
> Mr. Vega,
>
> Please close the traction power spare parts ledger for March and prepare the requisitions for the second quarter. The quarterly count was completed on March 31, and the maintenance program has been issued. I require both by the close of business on Friday, April 10.
>
> Please send me two Excel files:
>
> 1. The spare parts ledger, completed for all items in accordance with TP-204, with the March entries added to the Adjustments sheet.
> 2. The requisitions, on Form TP-17, in one workbook with a sheet for each vendor. Number them from TP-26-031 in vendor number order and date them April 10. I will sign them and send those that need his signature to Mr. Montgomery. Ms. Woods will place the orders the following Monday. Use April 10 as the starting date for lead times.
>
> If a program job is due to start before enough of a part will be on hand, state the job, the quantity short and the expected arrival date in the remarks for that part in the ledger. If the part is also being requisitioned, put the same note on the requisition. I will use these notes to take up the outage dates with Power Control, or to press the vendor.
>
> The last CO-9 relays in service were removed at Mott Haven in February. Please treat the CO-9 as retired. The CO-11 relays at West 72nd Street and Mott Haven remain in service.
>
> The ledger, the March storeroom transactions, the count sheets, the open purchase order report, the program, the job parts lists, the procedure and the blank form are attached.
>
> Thank you for your attention to this.
>
> Margaret Murphy  
> Superintendent, Traction Power Maintenance  
> Hudson & Harlem Rapid Transit Corporation

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Count\_Sheets\_2026-03-31.pdf](inputs/Count_Sheets_2026-03-31.pdf) · PDF, 12 KB
- [Form\_TP-17\_Material\_Requisition.xlsx](inputs/Form_TP-17_Material_Requisition.xlsx) · Excel workbook, 7 KB
- [Open\_PO\_Report\_2026-04-03.csv](inputs/Open_PO_Report_2026-04-03.csv) · CSV table, 2 KB
- [Q2\_2026\_Maintenance\_Program.pdf](inputs/Q2_2026_Maintenance_Program.pdf) · PDF, 6 KB
- [Standard\_Job\_Parts\_Lists\_Rev7.xlsx](inputs/Standard_Job_Parts_Lists_Rev7.xlsx) · Excel workbook, 7 KB
- [Storeroom\_Transactions\_Mar2026.csv](inputs/Storeroom_Transactions_Mar2026.csv) · CSV table, 5 KB
- [TP-204\_Spare\_Parts\_Procedure\_Rev5.docx](inputs/TP-204_Spare_Parts_Procedure_Rev5.docx) · Word document, 38 KB
- [TP\_Spares\_Ledger\_2026-03.xlsx](inputs/TP_Spares_Ledger_2026-03.xlsx) · Excel workbook, 21 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TP-17\_Requisitions\_2026-Q2.xlsx](output/TP-17_Requisitions_2026-Q2.xlsx) · Excel workbook, 20 KB
- [TP\_Spares\_Ledger\_2026-03.xlsx](output/TP_Spares_Ledger_2026-03.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Murphy,
>
> The March ledger is closed for all 94 items, and the five second quarter requisitions are ready for your signature. Three program jobs start before enough of a part will be on hand. **The first, Q2-01 at Canal Street, starts Monday, April 13.**
>
> | Job | Start | Part | Short | Expected |
> |---|---|---|---|---|
> | Q2-01 Canal Street | 04/13 | 72-0207 arc chute side plate | 1 PR | 05/08, PO 88190 |
> | Q2-08 Canal Street | 05/04 | 52-0102 arcing contact, moving | 1 EA | 05/08, TP-26-033 |
> | Q2-14 Kingsbridge | 06/01 | 52-0107 trip coil, 48 VDC | 1 EA | 06/05, TP-26-033 |
>
> - **Outages:** Each job covers two breakers, and the stock on hand is enough to do one of them. You could keep the start date and hold the second breaker for the parts.
> - **PO 88190:** The vendor has already moved this delivery from April 10 to May 8. Q2-10 at Kingsbridge, starting May 11, also depends on it. The side plates are not being requisitioned, because the eight pairs due bring us back to Min.
> - **Arrival dates:** The two TP-26-033 dates count from April 10, as you asked. Ms. Woods orders on April 13, so they could run about three days later.
>
> **Requisitions**
>
> | No. | Vendor | Lines | Total |
> |---|---|---|---|
> | TP-26-031 | V-1560 Gansevoort | 7 | \$2,224.90 |
> | TP-26-032 | V-1894 Knickerbocker | 4 | \$1,866.50 |
> | TP-26-033 | V-2107 Tri-Boro | 11 | \$19,096.25 |
> | TP-26-034 | V-2233 Passaic Valley | 8 | \$8,640.80 |
> | TP-26-035 | V-2410 Nyack | 3 | \$1,158.60 |
>
> Only TP-26-033 needs Mr. Montgomery's signature.
>
> **For Ms. Woods, also noted on the forms**
> - **72-0212 flexible shunt:** Passaic Valley cancelled the last six on PO 88102 in February. Please confirm they can supply before placing the order.
> - **BA-0704 charger capacitor:** Our records give no capacitance or voltage, so it should be confirmed against the part number.
> - **52-0120 trip coil:** This is ordered as VCP-TC-125B, the current number.
>
> **Ledger**
> - **Adjustments:** There are 25 March entries for your initials. Count variances come to a net -\$255.90, and quarantine moves to -\$4,050.15. The largest is the failed SEL-751A relay at \$2,140.00, which is waiting for an RMA.
> - **Unexplained variances:** Eight items have no known cause, all small.
> - **CO-9:** The relay and its disk are marked SURPLUS, with Min and Max at zero. One relay remains on the shelf. The cover gasket and ICS stay active because the CO-11 uses them.
> - **Q2-20:** I left this job out of the requirements because it is deferred to the third quarter.
>
> The files are in output/:
> - TP_Spares_Ledger_2026-03.xlsx
> - TP-17_Requisitions_2026-Q2.xlsx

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

- **Nothing**. Stock figures, order quantities, prices and dates agree with the count, records and procedure. The three parts that will arrive late are correctly flagged, and the five order forms are ready to sign.
- **Nothing** (counts). Stock balances, order quantities, dates and totals agree with the count, slips, open orders and maintenance program. The three parts that will arrive late are flagged correctly, and the requisitions are ready to sign.
- **Nothing**. I recalculated every stock balance, order quantity, price and required-by date from the source records, and all agree. The three late-part warnings are right, and the five order forms are ready to sign and send.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The ledger and all five requisitions are correct and ready to sign. Counts, order quantities, prices, dates and signatures match the source records and the procedure, and the three parts that will arrive late for jobs are clearly flagged. No mistakes were found.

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
| What it does best | Every balance, order quantity and required-by date checks out, and all three parts shortages are caught with job, quantity and arrival date. | Balances, order quantities and required-by dates follow the procedure throughout, and all three job shortages carry the job, quantity and arrival date. | Every balance, order quantity, shortage and required-by date I checked follows the procedure, including the traps in the count sheets and program. |
| What holds it back | A few requisition remarks are internal notes, such as the missing capacitor rating, that leave a small check for the buyer. | The shortages and the one requisition needing Mr. Montgomery's signature are not summarized anywhere, so she must find them in the remarks and signature blocks. | There is no short cover summary of the three shortages, so the superintendent must find them in a long remarks column. |
| Why this grade | The month-end stock figures, quarantine entries and five purchase requisitions follow the procedure without a meaningful error. Most experienced people would slip on at least one of the many traps, such as expired stock, voided slips or late deliveries. | I reworked the stock figures, job needs and dates and found no errors. It avoids traps such as expired stock, voided slips, a deferred job and replaced part numbers, where most people would slip at least once. | The ledger and all five requisitions can be signed as they stand. It catches expired stock, a voided slip, a deferred job, a replaced part number and all three job shortages, where most people would miss something. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Stock balances, order quantities, dates and totals agree with the count, the slips, the program and the procedure. All three parts shortages are correctly flagged, and the five requisitions are ready to sign and place.
- **Nothing** (counts). I recalculated all 94 stock items and every order line from the source records, and they matched. The three late-parts warnings are correct and placed where asked. The forms are ready to sign and the ledger to initial.
- **Nothing**. I recalculated all 94 ledger items, every order quantity, required-by date and shortage note from the source records, and everything matched. The requisitions are ready to sign, and the late parts are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The March ledger and five requisitions are complete and correct: counts, quarantined stock, order quantities, prices and dates all match the source records. The three jobs facing late parts are clearly flagged. No mistakes were found.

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
| What it does best | Every balance, order quantity, shortage and required-by date I recomputed was right, including traps such as voided slips, expiring stock and superseded part numbers. | It finds all three jobs that will run short, with correct quantities and arrival dates, and repeats the notes where the superintendent asked for them. | All 94 items close correctly, and all three jobs that will run short are caught with the right quantities and arrival dates. |
| What holds it back | The program requirement figures sit as bare sums with no job breakdown, so a checker must rebuild them from the parts lists. | The charger capacitor requisition lacks capacitance and voltage ratings, so the buyer must confirm them, though the gap is openly flagged. | Shortage notes sit in plain text among the other remarks, and the printed ledger is small and crowded. |
| Why this grade | The ledger and all five requisitions can be signed as they stand. The three late-parts jobs are correctly found and put first, with practical advice. Most experienced people would slip somewhere across 94 items and these rules. | The stock figures, expired items, order quantities and need-by dates I checked against the records held up. Most experienced people would slip somewhere among 94 items; this can be signed and used as it stands. | The counts, expired stock, cancelled orders, deferred job and retired relay were all handled correctly. The order forms can be signed as they stand, and the message puts the urgent April 13 shortage first. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 94 ledger lines from the slips, count sheets, PO report, program and parts lists: every receipt, issue, book, count, variance, unserviceable, closing, on-order, requirement, available and order quantity matches
- Posting traps: voided slip 20619 left out, returns netted, 2 BX of CT-0605 posted as 20 EA, recounts used; all correct
- Shelf-life and red-tag stock tested against 06/30/2026: all 13 quarantine quantities correct
- Program requirements: Q2-20 left out as deferred, 48 V trip coils assigned to Dyckman and Kingsbridge, per-pole quantities multiplied by 3; all correct
- Open POs: closed PO 88102 balance excluded, partial PO 88175 counted as 12 due; correct
- Walked stock job by job against arrival dates: only Q2-01 (72-0207), Q2-08 (52-0102) and Q2-14 (52-0107) start short, each by 1, with arrivals 05/08, 05/08 and 06/05, as noted in the ledger and on the requisitions
- Checked all 33 requisition lines for quantity, price, vendor, part number and required-by date under TP-204 section 6: no differences and no line missing or extra
- Requisition totals \$2,224.90, \$1,866.50, \$19,096.25, \$8,640.80 and \$1,158.60 recomputed and agree; only TP-26-033 needs the General Superintendent
- Numbering, date, vendor names and addresses, and TP-17 form text checked against the inputs: correct and unaltered
- Adjustments: 12 variances net -\$255.90 and 13 quarantine moves -\$4,050.15 recomputed; codes and explanations match the count sheets; prior entries unchanged
- CO-9 items RL-0503 and RL-0519 set to zero Min and Max and marked SURPLUS; gasket and ICS kept for CO-11; correct
- Ledger formulas are consistent down all 94 rows; no original data changed except the CO-9 Min, Max and remarks
- Claims in the message (25 entries, eight unexplained variances, one breaker possible on each short job, Q2-10 depending on PO 88190) checked and true
- Viewed four of the nine page images (ledger page 1, Adjustments, TP-26-033, TP-26-035): no text cut off or overlapping that affects use

Inspector 2:

- Rebuilt all 94 ledger rows from the March slips, count sheets, PO report, program and parts lists: receipts, issues, book, count, variance, unserviceable, closing, on order, requirement, available and order quantity all match, with no differences.
- Checked the traps in the inputs: void slip 20619, box-to-each conversion on CT-0605, returns, recounts, the cancelled PO 88102 balance, the partial PO 88175 and deferred Q2-20. All were handled correctly.
- Shelf-life cutoff of 06/30/2026 and red tags: all 13 quarantine moves are correct, totalling -\$4,050.15.
- Count variances: 12 entries, net -\$255.90, 8 of them unexplained. Codes and explanations agree with the count sheet remarks. The message's total of 25 entries is right.
- Ran a date-by-date stock simulation for every program part. Only Q2-01 (72-0207), Q2-08 (52-0102) and Q2-14 (52-0107) are short, each by 1, with arrivals 05/08, 05/08 and 06/05 as stated.
- Requisitions: all 33 lines were compared for item, quantity, price, extension and required-by date under TP-204 section 6. All match, and no line is missing or extra.
- Requisition totals of \$2,224.90, \$1,866.50, \$19,096.25, \$8,640.80 and \$1,158.60 are confirmed. Numbering, vendor order, addresses, date and the \$10,000 signature rule are correct.
- CO-9 retirement: RL-0503 and RL-0519 are set to zero Min/Max and marked SURPLUS. The gasket and ICS shared with the CO-11 stay active.
- 52-0120 is ordered under the current number VCP-TC-125B. Trip coils are split correctly between 48 V and 125 V stations.
- Original ledger columns, earlier adjustments and the Vendors sheet are unchanged except for the CO-9 Min/Max. Formulas calculate without errors.
- Message claims checked against the files: one breaker can be done from stock on each short job, Q2-10 depends on PO 88190, and the notes for Ms. Woods appear on the forms. All are true.
- Viewed page images of the TP-26-033 requisition, the first ledger page and the Adjustments sheet: readable, with nothing missing.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Requisitions: 33 lines to five vendors, total \$32,987.05. Available = usable count + open PO balance - Q2 program need; where below Min, order to Max, rounded up to the order multiple.
   - The work **agrees**
2. Quantities and totals by requisition: TP-26-031 Gansevoort Electrical Supply Corp. (V-1560), 7 lines, \$2,224.90: CT-0606 x30, CT-0608 x7, CS-0801 x23, CS-0802 x5, CS-0803 x36, CS-0805 x7, CS-0807 x16; TP-26-032 Knickerbocker Relay & Instrument Supply (V-1894), 4 lines, \$1,866.50: RL-0506 x3, RL-0509 x10, RL-0516 x30, RL-0517 x30; TP-26-033 Tri-Boro Switchgear Renewal Parts, Inc. (V-2107), 11 lines, \$19,096.25: 52-0102 x27, 52-0103 x21, 52-0104 x3, 52-0106 x6, 52-0107 x4, 52-0112 x8, 52-0114 x24, 52-0120 x4, 52-0121 x3, 52-0125 x6, 52-0126 x12; TP-26-034 Passaic Valley Breaker & Rectifier Co. (V-2233), 8 lines, \$8,640.80: 72-0203 x10, 72-0205 x8, 72-0212 x8, 72-0222 x4, RE-0301 x7, RE-0303 x7, RE-0304 x18, RE-0308 x5; TP-26-035 Nyack Stationary Power LLC (V-2410), 3 lines, \$1,158.60: BA-0702 x6, BA-0704 x10, BA-0706 x6.
   - The work **agrees**
3. Only the Tri-Boro requisition is \$10,000 or more, so it alone also needs the General Superintendent (H. Montgomery).
   - The work **agrees**
4. Q2 needs turn on three poles per AC breaker and station control voltage: 10 DHP overhauls need 30 each of 52-0102 and 52-0103 and 60 of 52-0114; trip coils split 6 at 125 VDC (52-0106) and 4 at 48 VDC (52-0107, Dyckman and Kingsbridge). Deferred job Q2-20 is left out.
   - The work **agrees**
5. Parts late for jobs: Q2-01 (April 13) short 1 pair of 72-0207, PO 88190 due May 8, no new order; Q2-08 (May 4) short 1 of 52-0102, new order arrives May 8; Q2-14 (June 1) short 1 of 52-0107, new order arrives June 5.
   - The work **agrees**
6. Count variances, logged on Adjustments: 52-0114 -1, 72-0203 -1, 72-0212 +2, RE-0304 -1, RL-0509 -1, RL-0510 -1, RL-0517 -2, CT-0602 +1, CT-0603 -1, CT-0605 -2, CS-0806 -2, CS-0807 -1. Recounts stand for 52-0114 (41), 72-0212 (16), CT-0605 (43), RE-0304 (21). The voided CT-0602 slip is not posted and 2 BX of CT-0605 post as 20 EA.
   - The work **agrees**
7. Moved to quarantine, code Q: 52-0102 1, 52-0104 1, 52-0107 1, 52-0126 2, 72-0203 1, RE-0301 1, RE-0310 1, RL-0501 1, RL-0516 6, BA-0704 2, BA-0706 3, CS-0801 6, CS-0805 3. These are red-tagged pieces and shelf-life lots dated on or before June 2026.
   - The work **agrees**
8. CO-9 items RL-0503 and RL-0519 go to Min 0, Max 0, SURPLUS, no order. RL-0504, RL-0517 and RL-0518 stay active because they also serve CO-11. 52-0120 is requisitioned as VCP-TC-125B, not 125A.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
