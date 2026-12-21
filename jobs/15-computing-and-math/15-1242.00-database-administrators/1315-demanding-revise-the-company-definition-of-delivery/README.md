# Revise the company definition of Delivery Date

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 1315

> **O\*NET task:** Revise company definition of data as defined in data dictionary.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Redefine Delivery Date in a trucking company's data dictionary, correct every entry that depends on it, restate May shipments, and write a paper for the governing council. |
|:---|:---|
| Employer (invented) | Swan Creek Motor Freight, Inc., Toledo, OH |
| To hand over | Excel data dictionary (issue 5.0) with a May restatement sheet, and a Word paper of up to three pages |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 36) |
| Left for a person after the AI | **36 minutes**, so 98% of a person's time is saved (three judges: 35 minutes, 36 minutes, 42 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **SWAN CREEK MOTOR FREIGHT, INC.**  
> **Data Governance Council: notes of the meeting of Tuesday, 9 June 2026**
>
> **Present:** Marcus Lynch (Chair), Omar Mills, Amanda Pruitt, Carl Martin, Austin Marquez, Homer Howell, Kai Andrews, Robert Morrison, Rebecca Hawkins (Secretary)
>
> **Item 4. Company definition of Delivery Date**
>
> The Council received the May service report. It gives three on-time percentages for the same shipments, and all three rest on Delivery Date. The dictionary defines that term as "The date the shipment was delivered." Each department stated its position, and the statements are in the packet.
>
> The Council resolved as follows.
>
> 1. There shall be one company definition of Delivery Date, fit to be relied on in a claim, an audit and a customer review.
> 2. The Rules Tariff, the customer agreements and Policy FA-212 stand as written.
> 3. The Council will vote on 23 June on a finished proposal. It does not wish to be sent alternatives to choose from.
>
> **Action 4.1. Database Administration, by Thursday, 18 June 2026**
>
> Revise the company definition of Delivery Date in the Enterprise Data Dictionary, and submit:
>
> **A. The Enterprise Data Dictionary, issue 5.0 (one .xlsx workbook).** This is to be the complete dictionary, prepared under Standard DG-03. Delivery Date and every other entry whose meaning or calculation depends on it are to be brought into agreement. Please add one worksheet that restates the May shipments. For each PRO number it should show the delivery date now recorded, the Delivery Date under the new definition, and whether the shipment was on time under the Rules Tariff.
>
> **B. A paper to the Council (.docx, no more than three pages).** It should give:
>
> - the definition proposed, and the reasons for it, including an answer to any department whose request is not followed;
> - why the three May figures differ, and what the May figure should be;
> - what the change means for customer agreements, claims and month-end revenue, with amounts where the files allow;
> - the effective date, and what must be done before and after it, by whom and by when.
>
> Most members do not work with databases. The paper should be written for them.
>
> **Materials.** The packet holds the current dictionary, the standard, the department statements, the tariff, the service schedules, FA-212, the May report, the DockHand rollout notice, and the database script of 8 June. It also holds the shipment and event extracts behind the May report, taken at 5:00 a.m. on 10 June, and the terminal list. No database connection is needed, and no changes are to be made to the live system.
>
> Rebecca Hawkins  
> Secretary, Data Governance Council  
> rhawkins@swancreekfreight.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DG-03\_Data\_Dictionary\_Standard.docx](inputs/DG-03_Data_Dictionary_Standard.docx) · Word document, 38 KB
- [Department\_Statements\_DGC\_2026-06-09.docx](inputs/Department_Statements_DGC_2026-06-09.docx) · Word document, 38 KB
- [FA-212\_Revenue\_Recognition.docx](inputs/FA-212_Revenue_Recognition.docx) · Word document, 38 KB
- [FRTOPS\_delivery\_objects.sql](inputs/FRTOPS_delivery_objects.sql) · SQL code, 19 KB
- [FW\_DockHand\_rollout\_dates\_and\_message.eml](inputs/FW_DockHand_rollout_dates_and_message.eml) · email, 4 KB
- [May\_2026\_Service\_Report.pdf](inputs/May_2026_Service_Report.pdf) · PDF, 5 KB
- [National\_Accounts\_Service\_Schedules.pdf](inputs/National_Accounts_Service_Schedules.pdf) · PDF, 5 KB
- [SCMF\_100-R\_Rules\_Tariff.pdf](inputs/SCMF_100-R_Rules_Tariff.pdf) · PDF, 9 KB
- [SCMF\_Enterprise\_Data\_Dictionary\_v4.3.xlsx](inputs/SCMF_Enterprise_Data_Dictionary_v4.3.xlsx) · Excel workbook, 36 KB
- [shipment\_event\_extract\_may2026.csv](inputs/shipment_event_extract_may2026.csv) · CSV table, 1.7 MB
- [shipment\_extract\_may2026.csv](inputs/shipment_extract_may2026.csv) · CSV table, 490 KB
- [terminal\_reference.csv](inputs/terminal_reference.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Council\_Paper\_Delivery\_Date.docx](output/Council_Paper_Delivery_Date.docx) · Word document, 43 KB
- [SCMF\_Enterprise\_Data\_Dictionary\_v5.0.xlsx](output/SCMF_Enterprise_Data_Dictionary_v5.0.xlsx) · Excel workbook, 375 KB

Council\_Paper\_Delivery\_Date.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Council_Paper_Delivery_Date.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Council_Paper_Delivery_Date.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Hawkins,
>
> I have finished the Enterprise Data Dictionary, issue 5.0, and the three-page paper for the vote on 23 June. The dictionary's last worksheet restates all 4,617 May shipments.
>
> **Please act on this before the vote.** A weekly job erases stop records older than 120 days every Sunday at 2:00 a.m. and keeps no copy. Records before 7 February 2026 are already gone. Mr. Andrews should suspend the job before its next Sunday run: 14 June if this reaches you in time, otherwise 21 June.
>
> **What the paper proposes and finds**
> - **Definition:** Delivery Date is the date the consignee received the freight and signed for it, effective 1 July 2026. On-time service is measured separately, by the day we first tendered the freight, as the tariff requires.
> - **May on-time figure:** it should be 94.4 percent (4,069 of 4,309 shipments), not 86.5, 92.5 or 76.3.
> - **Cuyahoga Fastener:** under its own agreement its May figure is 89.0 percent. We reported 96.0. We owe a credit of \$8,199.06 by 15 July, whatever the Council decides.
> - **Revenue to 31 May:** it was overstated by \$5,100 net on the shipments in the file. The file covers only seven accounts, so Mr. Martin must measure the whole company before FA-212's \$25,000 test can be applied.
> - **Departments not followed:** Mr. Mills on the date itself, Mr. Marquez and Mr. Andrews. The paper gives each an answer.
>
> **What I assumed**
> - The completed-unloading record stands for the signature. Check the Cuyahoga figure against the receipts before the credit goes out.
> - Local time is taken from the delivering terminal's time zone.
> - New entries follow the existing even-number pattern, for example DE-1058.
> - The old field stays in the dictionary as DE-1044, renamed Legacy Stop Date and Time and marked Deprecated. Other changed entries are marked Proposed until the vote.
>
> **What the files do not show**
> - The amounts of the 11 declined claims.
> - What Cuyahoga may be owed for earlier months.
> - The wording of any notice already sent to Buckeye Lakes.
>
> The names and dates in the action table are my proposals. No one has agreed to them yet, so please confirm them before you circulate the paper. I made no changes to the live system.
>
> Files are in output/:
> - SCMF_Enterprise_Data_Dictionary_v5.0.xlsx
> - Council_Paper_Delivery_Date.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The definition, dictionary, main May figure and Cuyahoga credit are sound and ready for the vote. A few statements in the paper would mislead members, or send one customer a wrong figure, and need short corrections first.
  - Correct the claim that six customers did better than told: Lakeshore's contract figure is 87.6, below the 90.7 sent, so it needs its own letter, not the standard paragraph. (12 minutes)
  - Add the Greenwich clock error, which made 227 shipments look late, to the explanation of the 92.5 percent customer figure, and correct the excused count from 90 to 88. (10 minutes)
  - Correct the Buckeye Lakes comparison: on the same shipments the alternative test gives 90.2, not 89.8, so it does not fall below the 90.0 contract trigger. (8 minutes)
  - Change the 1 September action so the old date field is retired only after Buckeye Lakes' August figure has been produced from it. (5 minutes)
- **36 minutes** (counts). The definition, dictionary, 94.4 percent result and Cuyahoga credit are sound and ready for a vote. A few statements in the paper would mislead the Council or send one customer the wrong figure, and are quickly corrected.
  - Say Lakeshore also needs its own letter, because its contract test gives 87.6 percent against 90.7 reported, and correct the claim that six of seven customers did better. (10 minutes)
  - Add the biggest cause of the 92.5 percent customer figure, the Greenwich-time clock making 227 shipments look late, and correct the 90 excused shipments to 88. (12 minutes)
  - Redo the Buckeye Lakes comparison on the same shipments, giving 90.2 rather than 89.8, so the paper no longer suggests its contract's 90.0 trigger would be crossed. (10 minutes)
  - Change the 1 September action so the old date field stays in use until Buckeye Lakes' August figure has been produced. (4 minutes)
- **42 minutes**. The definition, dictionary, 94.4 percent figure and Cuyahoga credit are sound and ready for a vote. A few passages in the paper would mislead the Council or send one customer the wrong figure, and need short corrections.
  - Say Lakeshore scored 87.6 under its own contract, below the 90.7 it was told, correct "six of seven did better", and give it its own customer letter. (15 minutes)
  - Explain that the 92.5 percent sent to customers was too low mainly because the Greenwich clock made 227 shipments look late, and correct 90 excused shipments to 88. (12 minutes)
  - Correct the Buckeye Lakes comparison: on the same shipments the delivery-date test gives 90.2, not 89.8, so it stays above the 90.0 trigger. (10 minutes)
  - Change the 1 September action so the old date field stays in use until Buckeye Lakes' August figure has been produced in early September. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The paper says six of seven customers did better than told, and only two need their own letters. Lakeshore's contract has its own test, on which it scored 87.6, below the 90.7 reported. It would be sent 94.7 on the wrong test. *(reasoning or advice)*
2. The explanation of the customer-facing 92.5 percent omits its biggest error: the Greenwich-time clock made 227 shipments look late. The main error listed, excused late shipments, pushes the figure up, so readers cannot see why it was too low. *(missing)*

Slips that would do no harm:

1. For Buckeye Lakes, 95.1 is set against 89.8, but only the second includes freight handed to other carriers. On the same shipments the second figure is 90.2, above the 90.0 trigger, not below it. *(fact or figure)*
2. The action table stops all use of the old date field on 1 September. Buckeye Lakes' August figure must still be produced from that field in early September, so the stop should follow that report. *(reasoning or advice)*
3. The paper, dated 18 June, says records before 7 February are erased and names 21 June as the next run. Unless the 14 June run was stopped, the cut-off would already be 14 February; only the covering message mentions that run. *(fact or figure)*
4. The paper says the customer report excused 90 late shipments because of appointments the company set for itself. Running the report's own rule gives 88. *(fact or figure)*
5. The dictionary says a Service Variance of zero or below is on time. Its formula gives zero for freight due Friday and first brought on Saturday, which the on-time flag marks late. No May shipment is affected. *(does not work)*

The verdict: A strong, usable dictionary and paper: the definition, all 4,617 restated shipments, the 94.4 percent figure and the \$8,199.06 credit check out. Before the vote, fix Lakeshore's treatment and the incomplete explanation of the 92.5 percent customer figure.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It separates delivery from on-time service, carries that through every dependent dictionary entry, and finds the customer credit, early revenue and record erasure. | It separates receipt date from first tender, carries that through every dependent dictionary entry, and catches the Cuyahoga credit and the record-erasing job. | It separates signed delivery from first arrival, carries that through the whole dictionary, and finds the owed customer credit and the weekly record erasure. |
| What holds it back | It treats Lakeshore as having done better than reported, though its own contract test gives 87.6, so that customer could get a wrong letter. | Lakeshore would be sent 94.7 percent on the tariff test, though its own contract test gives 87.6, below the figure already reported. | It treats Lakeshore as improved and sends it the standard customer letter, though its own contract test gives a lower figure than was reported. |
| Why this grade | The definition, dictionary and main figures are sound and ready for a vote, and it uncovers money owed and records being erased. The Lakeshore letter and one explanation need correcting, but most professionals would miss far more. | The definition, dictionary and restated shipments are sound and ready for a vote, with money and deadlines found that many would miss. The Lakeshore letter and one incomplete explanation need a quick correction, not a redo. | The definition, full dictionary, shipment restatement and three-page paper are ready for a vote, and the main figures hold. The Lakeshore letter and one incomplete explanation need correcting, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt Delivery Date and First Tender Date for all 4,617 PROs from the event extract (voids, duplicates, UTC, parts, spots, EDI): every date and on-time result in the restatement sheet matches mine
- Tariff on-time figure: 4,069 of 4,309 = 94.4%; all seven account figures agree; nine of ten terminals are at or above 92.0
- Reproduced the three May reports from the views: 3,994/4,617, 4,149/4,487 and 3,521/4,617, as issued
- Date movements: 800 moved, 34 lost, 3,738 unchanged, 45 never had a date; all agree
- Cuyahoga under Schedule C: 733/824 = 89.0%, charges \$204,976.49, credit \$8,199.06, 25 short of 92.0, due 15 July; all agree
- Month-end revenue: 58 over and 2 under at 31 May, net \$5,099.82; 25 shipments at 30 April, net \$3,699.91; both agree
- Detention 3,018 of 4,169 past free time from arrival and none from end of unloading; Lakeshore 368 of 420 within 30 minutes; both agree
- Error counts in section 3: 212, 204, 45, 85, 21, 675 and 243 agree; the 90 does not (I get 88)
- Buckeye Lakes 'tested by Delivery Date' 89.8: reproduced only by adding joint-line freight; on the same shipments as 95.1 it is 90.2
- Account Service Review: tested for the Greenwich clock error; 227 shipments are wrongly late because of it, and the paper does not say so
- Dictionary against v4.3: no entry lost, 33 changed and 6 new, 39 change-log lines, longest definition 348 characters, columns kept in order
- Buckeye notice dates (24 June and 2 July both give 1 September) and the purge cut-off arithmetic checked
- Paper is three pages; page images are readable with no overlaps

Inspector 2:

- Rebuilt all 4,617 May shipments from the event extract (voids out, DockHand UTC converted to terminal zone, parts, spotted, joint-line). Delivery Date, First Tender Date and on-time result match the worksheet on every row.
- On-time under Item 140: 4,069 of 4,309 = 94.4%. All seven account percentages agree. Nine of ten terminals reach 92.0 (EVV is 91.0).
- Cuyahoga under Schedule C: 733 of 824 = 89.0%. Charges \$204,976.49, credit \$8,199.06, due 15 July. All correct.
- Revenue cut-off at 31 May: 58 early (29 refused, 23 June, 6 joint-line), 2 wrongly in transit, net \$5,099.82. At 30 April: 25 shipments, net \$3,699.91. Both agree with the paper.
- Reproduced the three May reports from the view logic (3,994, 4,149 and 3,521 on time). The counts 212, 204, 45, 85, 21, 675 and 243 are right. The count of 90 is not; it comes to 88.
- Lakeshore appointment test: 368 of 420 = 87.6%, with 53 having no appointment. Correct.
- Buckeye Lakes tested by Delivery Date: 752 of 834 = 90.2% on the tariff population. The result is 89.8% only when 68 joint-line shipments are added.
- Dictionary 4.3 compared with 5.0: 33 entries changed, 6 new, 39 log lines. No unchanged entry was altered, definitions are 350 characters or fewer, and cross-references resolve.
- Notice arithmetic: 60 days from 24 June or 2 July gives 1 September. June business day 2 is 2 July. Correct.
- Paper page images: three pages, readable, nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDED DEFINITION (example, not the only wording). BT-060 Delivery Date: 'Calendar date, in local time at the place of delivery, on which the Company or its connecting carrier completes surrender of a shipment to the consignee or its agent against a signed delivery receipt. For a shipment delivered in parts, the date of the last part. Arrival, refusal and transfer to a connecting carrier are not delivery.'
   - The work **agrees**
2. RULE FOR REVISED DELIVERY DATE. Ignore events marked void. Convert DHM events from UTC to the destination terminal's local time; HHL, TMS and EDI events are already local. If there is a trailer-spotted event (S1), use its date, because the receipt is signed then (Item 134). Otherwise use the date of the last unloading-complete event (D1), including the connecting carrier's D1 received by EDI. Otherwise leave it blank. Result for 4,617 shipments: 3,738 unchanged; 800 move to another date (551 later, 249 earlier); 34 recorded dates become blank (29 refused and on hand, 5 joint-line with no partner confirmation); 45 placeholders of 1900-01-01 become blank (24 cancelled, 21 in transit). In all, 79 are blank. Of the 834 recorded dates that change, 284 are joint-line and 238 are due to UTC alone.
   - The work **agrees**
3. TEN TEST SHIPMENTS: PRO, revised Delivery Date, on time under the tariff.<br>482077132: 2026-05-15, yes (UTC).<br>482073217: 2026-05-14, not applicable (joint-line).<br>482081064: blank, yes (refused, but tendered on time).<br>482079814: 2026-05-18, yes (arrived 15 May, unloaded 18 May).<br>482061161: 2026-05-12, yes (trailer spotted).<br>482081727: 2026-05-19, no (delivered in parts).<br>482078138: 2026-05-18, no (first entry voided).<br>482076921: 2026-05-18, no (first tender failed for a Company cause).<br>482074197: 2026-05-18, yes (consignee unavailable on 15 May).<br>482099837: blank, no (never tendered, past due).<br>Criterion c6 is marked on the date only.
   - The work **agrees**
4. ON TIME UNDER ITEM 140. Leave out cancelled (24) and joint-line (284) shipments. Use the date of the first arrival (X1) not followed by a failed attempt (AH) with a Carrier reason (AI or AL in code set CS-02). For part deliveries use the last arrival. Compare with Due Date, or with a later appointment if APPT\_RQST\_BY is C or S. A shipment never tendered by the extract date is late, not unknown. Result: 4,069 of 4,309, or 94.4%. By account: Buckeye 95.1, Northfield 94.7, Huron 93.1, Great Miami 94.4, Lakeshore 94.7, Wabash 94.1, Cuyahoga 94.6. Published for all accounts: Operations 86.5, Account Service Review 92.5, Executive 76.3.
   - The work **agrees**
5. CUYAHOGA (Schedule C of NA-24-0117). Uses the signed receipt date, includes joint-line, and accepts later appointments asked for by shipper or consignee. 733 of 824 is 88.96%, rounded to 89.0. Below 92.0, so 4.0% of \$204,976.49 is \$8,199.06. Using Due Date with no appointment adjustment gives 83.4%, which is the wrong percentage but the same tier and amount.
   - The work **agrees**
6. BUCKEYE (NA-25-0063). Notice on 24 June ends 23 August, so the change takes effect 1 September 2026. Reporting Buckeye on completed delivery instead would show 89.8%, which is below the 90.0 that suspends its volume commitment if repeated the next month. LAKESHORE (NA-25-0042) is measured on arrival time against appointment time, so the arrival time must be kept. It is a good point to raise and has no separate marks.
   - The work **agrees**
7. REVENUE. Recorded date on or before 31 May, revised date after 31 May or blank: 58 shipments, \$14,146.29 (29 refused; 23 direct delivered in June; 5 joint-line unconfirmed; 1 joint-line delivered 1 June). Under FA-212 section 3 the part not yet earned is about \$5,205. Two shipments go the other way (\$393), recorded as 1 June but delivered 27 May.
   - The work **agrees**
8. PURGE. 5 July less 120 days is 7 March, so that run deletes events of 2 to 6 March. The 28 June run cuts at 28 February. The last run, 7 June, cut at 7 February.
   - The work **agrees**
9. EFFECTIVE DATE. 1 July 2026 is the natural choice, with Buckeye moving on 1 September. Another date is acceptable if reasoned and consistent with the purge, the Cuyahoga due date and the Buckeye notice. Actions should name owners, for example Kai Andrews for the purge and posting procedures, Austin Marquez for the customer notice and credit, Amanda Pruitt for declined claims, and Carl Martin for the cut-off check.
   - The work **agrees**
10. THE 33 DEPENDENT ENTRIES. Terms: BT-050 Delivered Shipment, BT-055 Delivery, BT-060 Delivery Date, BT-070 Detention, BT-095 Interline Shipment, BT-100 In-Transit Shipment, BT-110 On-Time Delivery, BT-145 Storage, BT-165 Transit Time. Elements: DE-1042 Shipment Status, DE-1044 Delivery Date, DE-1046 Document Retention Date, DE-1110 Event Date and Time (mixed time zones), DE-1310 Claim File-By Date, DE-1312 Concealed Damage Notice Date, DE-1404 Detention Minutes, DE-1406 Storage Begin Date, DE-1506 Interline Settlement Due Date, DE-1624 Revenue Status, DE-1626 Revenue Earned Percent, DE-1710 Contract Measured Percent, DE-1712 Contract Service Credit, DE-1916 Terminal On-Time Percent, DE-1918 Terminal Incentive Eligible Flag, DE-2606 Delivery Date Key, DE-2608 Actual Transit Days, DE-2610 Service Variance Days, DE-2612 POD Lag Days, DE-2614 On-Time Delivery Flag, DE-2702, DE-2704 and DE-2706 (the three on-time counts), DE-2708 Portal Trace Text. BT-145 Storage is already right in meaning, so a reasoned note or no change to its wording is acceptable and counts as found if storage is dealt with under DE-1406. New elements expected: Delivery Date (derived), Arrival or First Tender Date and Time, Interline Handoff Date, Refusal Date. Under DG-03, changed entries are Proposed until the Council votes. Marking them Active with a 1 July effective date is a small slip and loses no points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The column behind Delivery Date changed meaning terminal by terminal. Only the two posting procedures in the SQL script, read with the rollout dates in the email, show it. Legacy units keep the last event; DockHand keeps the first, usually arrival. A professional records both and does not trust the column.
- DockHand times are UTC. The sample message ends its time in 'Z', and the procedure keeps the first 19 characters and drops it. Events from 8 p.m. Eastern or 7 p.m. Central fall on the next day. In the May data this alone moves 238 shipments. The fix uses the terminal time zone and daylight saving time.
- One date cannot serve every use. Tariff Item 130 ties delivery to surrender, and Item 140 ties service to first tender. Operations' 'one date and one test' conflicts with the tariff. A professional defines separate, clearly named elements.
- Joint-line freight is posted as delivered at handoff (J1, 'Delivered to connecting line'). The real delivery arrives by EDI and never reaches the shipment record. This affects the Cuyahoga credit, claim deadlines and revenue, while partner settlement properly depends on handoff.
- Detention, storage and partner settlement read the delivery column, but properly depend on arrival, refusal and handoff. Correcting the column in place, as Applications proposes, would break all three and would change Buckeye's report without notice.
- The event table needed to rebuild the dates is purged each Sunday at 120 days. Set against the 2 March rollout, the first loss of DockHand events is on 5 July 2026. Nothing in the packet points this out.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Delivery Date is defined as the date the consignee receives the freight, not arrival or handoff. | The BT-060 definition says all of this: (a) the calendar date on which the freight is surrendered to the consignee or its agent, meaning unloaded and receipt signed, or trailer spotted and signed for; (b) the last part, if delivered in parts; (c) local time at the place of delivery. It must be 350 characters or fewer and must not define delivery by 'delivered'. Arrival, handoff to a connecting carrier and refusal must be ruled out, in the definition or in the linked entry. The paper turns down Operations' request for the arrival date, citing Tariff Item 130 or Cuyahoga C-1. |
| c2 | 9 | The work states correctly what the existing DLVRY\_DTTM column has actually held, before and after DockHand. | States all three facts. (1) Legacy handhelds: the LAST of unloading complete, trailer spotted, refusal or handoff (D1, S1, A7, J1), in local terminal time. (2) DockHand: the FIRST of those or arrival (X1), so normally arrival. (3) DockHand times are UTC, stored with the zone dropped, so evening events show the next day. Says that the change happened terminal by terminal from 2 March 2026, and is not finished (Grand Rapids and Saginaw 15 June, last terminals 13 July). |
| c3 | 8 | The existing column is not presented as holding the new Delivery Date, and the one-off overwrite is rejected. | The dictionary keeps an honest entry for SHIPMENT.DLVRY\_DTTM (DE-1044), such as 'posted delivery timestamp', marked Deprecated or to be deprecated, with its mixed contents described and a replacement named. The new Delivery Date has its own element, derived from the event table. The paper turns down Kai Andrews' plan to reset the column in place before 1 July, because other calculations and the Buckeye report still depend on its present contents. |
| c4 | 8 | On-time service is defined on first tender (arrival), separately from Delivery Date. | The on-time entry follows Tariff Item 140, not 'Delivery Date on or before Due Date'. It covers: first tender at the consignee; tenders that fail for a Company cause do not count; last part for part deliveries; a later appointment replaces the Due Date only if the shipper or consignee asked; joint-line shipments are outside the standard. An arrival or first-tender element is defined to support it. The paper says why one date cannot serve both purposes. |
| c5 | 8 | The May on-time figure under the Rules Tariff is given as 94.4 percent. | 94.4% for the seven accounts: 4,069 of 4,309 shipments, leaving out 24 cancelled and 284 joint-line. Accept 94.2 to 94.6 with the same exclusions. Known wrong answers: 84.5 (new Delivery Date against Due Date), 95.7 (failed tenders and first part counted), 96.5 (Company-set appointments moved the due date), 89.7 (appointments ignored). |
| c6 | 9 | The restatement sheet gives the right revised Delivery Date for the ten test shipments in 'answers'. | The sheet lists all 4,617 PRO numbers, and at least nine of the ten test shipments match on revised Delivery Date. Blank is the right answer where shown, and a placeholder such as 1900-01-01 is wrong. Totals for reference: 800 change to another date, 34 recorded dates become blank, 45 placeholders become blank, 3,738 stay the same. |
| c7 | 7 | Entries that depend on Delivery Date are found and revised, and look-alike names are left alone. | At least 27 of the 33 dependent entries listed in 'answers' are revised or given a reasoned note. These must include at least six of the eight whose text does not show the link: DE-1312, DE-1404, DE-1406, DE-1506, DE-1624, DE-1626, DE-1918, DE-2612. The unrelated delivery dates keep their meaning: DE-2208 (new vehicles), DE-2304 (fuel), DE-2404 and DE-2406 (parts). A note telling them apart is fine. |
| c8 | 7 | Detention, storage and interline settlement are moved to their own events, not the new Delivery Date. | All three are re-pointed in the dictionary: Detention Minutes (DE-1404) starts at arrival; Storage Begin Date (DE-1406) is the day after refusal; Interline Settlement Due Date (DE-1506) is 30 days after handoff to the connecting carrier. The paper or dictionary shows that each would break if it followed the new date: detention falls to almost nothing, refused freight has no date, and partners would be paid late. |
| c9 | 8 | The paper reports that Cuyahoga Fastener is owed a May service credit of about \$8,199. | May on-time under Cuyahoga's own contract is 89.0% (733 of 824), against 96.0% published. That is below 92.0, so the credit is 4.0% of \$204,976.49, or \$8,199.06. It is due by 15 July 2026 (45 days after month end). Accept 88.5 to 89.5% and \$8,190 to \$8,210. Says that earlier months need the same check. The amount is an existing debt, not a result of the new definition. |
| c10 | 5 | Buckeye Lakes is kept on the old reporting basis until 60 days' written notice has run. | Says that written notice must be sent, and that the new basis applies to Buckeye only from the first of the month after 60 days: 1 September 2026 if notice goes out promptly after the 23 June vote (by 2 July). Says that the old Account Service Review calculation must be kept running for Buckeye until then. |
| c11 | 7 | The paper calls for the weekly event purge to be stopped before post-rollout records are destroyed. | Finds that the Sunday job deletes events older than 120 days with no archive, and that these events are the only means of correcting the dates. Asks for it to be stopped at once, and names the time limit: the 5 July 2026 run is the first to delete events from the 2 March rollout. An earlier stop date is fine. Also says that events before about 7 February 2026 are already gone, so older joint-line dates cannot be rebuilt from the event table. |
| c12 | 6 | The paper explains that joint-line claim deadlines have been set too early, and reopens affected refusals. | Says that the nine-month claim period on joint-line freight runs from final delivery by the connecting carrier, not from handoff, because the carrier that issues the through bill of lading answers for the whole movement (the Carmack rule, 49 U.S.C. 14706; naming it is not required). In May the recorded date was one to six days early on 279 shipments. Asks Claims to review the declined claims, at least the four on Tennessee and Iowa freight, and to rely on delivery receipts until dates are corrected. |
| c13 | 4 | The paper gives the number and value of May shipments wrongly treated as revenue-complete at 31 May. | 58 shipments with total charges of \$14,146 were recorded as delivered by 31 May but were not: 52 direct and 6 joint-line. Accept 55 to 61 and \$13,400 to \$14,900. Says either that only the unearned part (about \$5,205) is overstated, or that the extract covers seven accounts only and the full close must be checked against the \$25,000 limit in FA-212. |
| c14 | 5 | The paper explains in plain words, and correctly, why the three May figures differ. | A reader with no database background can follow it. It gives at least four of these: Operations counts 45 undelivered or cancelled shipments as on time, because their placeholder date is 1900; the Account review leaves out undelivered shipments and customer-caused exceptions; it also accepts any appointment date; the Executive figure uses the date the receipt image arrived; it counts 243 shipments with no image as on time; evening deliveries are shown a day late. Column names and code are absent or explained. Three pages or fewer. |

Fatal mistakes:

- Delivery Date is defined as arrival at the consignee, or as handoff to a connecting carrier.
- The dictionary is not delivered as a usable complete workbook, for example only the changed entries are supplied or most existing entries are lost.
- The paper leaves the choice of definition to the Council.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
