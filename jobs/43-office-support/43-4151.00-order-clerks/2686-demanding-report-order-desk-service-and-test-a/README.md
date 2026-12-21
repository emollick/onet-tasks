# Report order desk service and test a guarantee

[All jobs](../../../README.md) › [Office support](../../README.md) › [Order Clerks](../README.md) › demanding assignment for O\*NET task 2686

> **O\*NET task:** Calculate and compile order-related statistics, and prepare reports for management.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compile three months of order statistics from raw system extracts, find the true on-time rate, and advise the owner on a proposed customer service guarantee. |
|:---|:---|
| Employer (invented) | Poso Creek Packaging Supply, Inc., Bakersfield, CA |
| To hand over | Excel workbook with line-level working and a Word memo of up to two pages |
| Time a person needs from scratch | **24 hours** (three estimates: 21, 24, 26) |
| Left for a person after the AI | **22 minutes**, so 98.5% of a person's time is saved (three judges: 15 minutes, 22 minutes, 22 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Management meeting, Thursday, February 5, 2026: notes and action item**
>
> Poso Creek Packaging Supply, Inc., Bakersfield  
> Present: Dennis Sullivan, Jacqueline Hunt, Raul Bailey, Dylan Zhou, Ebony Johnston (notes)
>
> **Discussed**
>
> - Jacqueline wants to give six accounts a written service commitment. Her draft v2 is in the folder. Dennis will not sign until he has seen our own figures.
> - Dennis: whatever number we give these accounts, their receiving clerks will hold it up against their own paperwork. It has to stand.
> - Raul says the carton press is fixed and cartons belong in the commitment. His email is in the folder.
> - Dennis asked whether anyone on the order desk needs retraining.
>
> **Action item: order desk report, November 2025 through January 2026**  
> Owner: Adaeze Smith. Due: Monday, February 9, end of day. Dennis takes it into Tuesday's meeting.
>
> 1. Orders, lines and dollars booked, by month.
> 2. The share of order lines that reached the customer on time and complete: by month, by product class, and for each of the six accounts. Tie it to the January system summary, line count to line count.
> 3. For each product class, the shortest lead time in working days we could have quoted and met 95 times in 100. Set it beside Jacqueline's draft.
> 4. What the draft would have cost us had it been in force these three months, and whether Dennis should sign it. If not, what we should offer instead. Jacqueline's conditions: 95%, all six accounts, every product, no lead time longer than in her draft. Dennis's condition: it would have cost no more than \$3,000 for the three months. If they cannot all be met, say which one gives and why.
> 5. Order entry errors by clerk, and an answer to Dennis's retraining question.
>
> **Hand over**
>
> - One Excel workbook. Keep the line-level working in it. I will pick figures and trace them back to order numbers.
> - One Word memo to Dennis, two pages at most. He must be able to decide from it without opening the workbook.
>
> Percentages to one decimal. Write down every rule you used to count or leave out a line; I do not want to discover one later. Where a call could reasonably go the other way, say so and say what it does to the number. This goes to Dennis as you send it, so no drafts and no "to be confirmed."
>
> Everything you need is in the folder.
>
> Ebony

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_Service\_commitment\_cartons\_and\_clamshells.eml](inputs/RE_Service_commitment_cartons_and_clamshells.eml) · email, 2 KB
- [Service\_Commitment\_DRAFT\_v2.docx](inputs/Service_Commitment_DRAFT_v2.docx) · Word document, 37 KB
- [holiday\_closures\_2025-26.pdf](inputs/holiday_closures_2025-26.pdf) · PDF, 2 KB
- [order\_desk\_summary\_2026-01.pdf](inputs/order_desk_summary_2026-01.pdf) · PDF, 3 KB
- [order\_error\_log.xlsx](inputs/order_error_log.xlsx) · Excel workbook, 10 KB
- [order\_lines\_20260204.csv](inputs/order_lines_20260204.csv) · CSV table, 304 KB
- [promise\_date\_changes\_20260204.csv](inputs/promise_date_changes_20260204.csv) · CSV table, 29 KB
- [proof\_log\_FY26.xlsx](inputs/proof_log_FY26.xlsx) · Excel workbook, 17 KB
- [report\_writer\_field\_list.pdf](inputs/report_writer_field_list.pdf) · PDF, 4 KB
- [shipment\_lines\_20260204.csv](inputs/shipment_lines_20260204.csv) · CSV table, 105 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Service\_Commitment\_2026-02-09.docx](output/Memo_Service_Commitment_2026-02-09.docx) · Word document, 41 KB
- [Order\_Desk\_Report\_Nov2025-Jan2026.xlsx](output/Order_Desk_Report_Nov2025-Jan2026.xlsx) · Excel workbook, 896 KB

Memo\_Service\_Commitment\_2026-02-09.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Service_Commitment_2026-02-09.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Service_Commitment_2026-02-09.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ebony, the workbook and the two-page memo to Dennis are ready to send. Adaeze is named on the memo as sender, since your notes make her the owner.
>
> **What the memo tells Dennis**
> - **Draft v2:** Do not sign. It would have cost \$25,724 over the three months, and all six accounts were under 95% in all three months.
> - **Offer instead:** The same 95% and the same six accounts, on stock supplies at 3 working days and pallets and bins at 5. That ran at 95.7% and would have cost \$844.
> - **Which condition gives:** "Every product." The offer covers 54.1% of these accounts' lines but only 21.4% of their dollars, so expect Jacqueline to raise that.
> - **On time and complete:** 84.2% for the three months and 81.3% for January. The system's 98% for January checks lines against due dates we had already moved. The line counts tie, 1,233 to 1,226.
> - **Raul's 55 cartons:** His count is right against today's dates. Against the dates first promised, 31 of the 55 made it.
> - **Retraining:** No. Guzman has the most errors because 74.1% of Guzman's lines come by phone or fax.
>
> **Calls I made that could be argued**
> - **Who moved a date:** I went by the clerk's note, not the reason code. Going by the codes gives 88.5%.
> - **Slow proofs:** They do not excuse a late carton. Excusing the ones the customer held up gives 85.4%.
> - **Printed runs:** Labels and cartons count as complete at up to 10% under. Nothing in the folder says this; it is trade custom. With no allowance the figure is 79.0%.
> - **Cartons at 31 working days:** This counts lines still open as missed. If they all land on today's dates, it is 27.
>
> None of these changes the recommendation. The Rules sheet lists all 24 rules, and the What-if sheet shows the effect of each call that could go the other way.
>
> **Two open orders the desk should look at now** (not in the memo)
> - **418140-1, Cawelo Citrus:** It is due February 27, but the customer asked for February 23.
> - **418079-1, Stockdale Bakery:** It was due January 30, had not shipped by February 3, and has no new date.
>
> Files are in output/:
> - Memo_Service_Commitment_2026-02-09.docx
> - Order_Desk_Report_Nov2025-Jan2026.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The figures, the advice not to sign and the cheaper offer are sound and traceable. But one sentence would leave a promise the company cannot keep in a signed document, and the summary understates what Jacqueline gives up.
  - Replace "the rest of Jacqueline's draft can stand" with new wording for her promise section, which still guarantees 95% every month on every product. (10 minutes)
  - Say in the opening recommendation that her guarantee of 95% every month also gives, not only "every product", since the offer missed it in 7 of 18 customer-months. (5 minutes)
- **22 minutes** (counts). The figures, the advice not to sign and the replacement offer are sound and traceable. But followed literally, the memo leaves a promise in the contract that the company would break, and understates what Jacqueline gives up.
  - Replace the memo's "rest of the draft can stand" with new wording for the promise section, removing 95% every month and every product, so the contract matches the offer. (12 minutes)
  - Correct the memo and covering message to say Jacqueline also gives up her 95%-every-month promise, missed in 7 of 18 customer-months, not only "every product." (10 minutes)
- **22 minutes**. The figures, recommendation and workbook are sound and can be traced. But the memo leaves standing a written promise it advises against, and tells Dennis that Jacqueline gives up less than she does. Both are short wording fixes.
  - Replace "the rest of the draft can stand" with new wording for the promise section, removing "95% every month" and "every product", so the customer document matches the offer. (12 minutes)
  - Correct the claim that only "every product" gives: tell Dennis the 95% held over three months, but the every-month promise to each customer also has to go. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says only "every product" gives and Jacqueline keeps her 95%. Her draft promises each customer 95% every month, and the offer misses that in 7 of 18 customer-months. Her monthly 95% promise gives too, as the memo's later advice concedes. *(reasoning or advice)*
2. After replacing the credit clause and lead times, the memo says the rest of Jacqueline's draft can stand. That leaves in a promise of 95% every month on every product, which the memo itself advises against. That section must be rewritten. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says no alternative way of counting changes its recommendation. If the clerks' reason codes are believed, the offer falls to 94.8%, just under its own 95% test. The figure is shown but this is never pointed out. *(reasoning or advice)*
2. In the workbook's breakdown of late lines, five sit under the wrong label. One counted as meeting its moved date arrived a day late, and four pickups counted as missing theirs were ready on time. The total is right. *(fact or figure)*

The verdict: The figures are careful, traceable and openly explained, and the advice not to sign is sound. But the memo wrongly says the 95% promise survives, and its contract wording would leave in the very guarantee it warns against. Fix both before Dennis uses it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It rebuilds on-time performance from the first promised dates, ties it line by line to the system's 98%, and gives a costed decision. | It measures against the first date promised, ties line counts to the system summary, and shows Dennis why 98% is really 81.3%. | It shows why the system's 98% is false, prices the draft at \$25,724, and gives Dennis a costed alternative traceable to order lines. |
| What holds it back | It says the rest of Jacqueline's draft can stand, leaving in the 95%-every-month, every-product promise the memo itself advises against. | It says the rest of Jacqueline's draft can stand, leaving in the monthly 95% promise on every product that the memo itself advises against. | It says the rest of the draft can stand, which leaves in the every-month, every-product promise the memo itself advises against. |
| Why this grade | Dennis gets a clear, traceable answer to all five items, and the hidden date changes are exposed. The contract wording contradicts itself in one place, but the next paragraph gives the right advice. Most clerks would miss more. | Dennis gets a clear, costed answer with traceable figures, and the traps in the records are caught. The contract wording needs one section fixed, but the next paragraph warns him. Most experienced clerks would miss more. | All five items are answered with traceable figures and a clear decision. Most clerks would miss the re-dated lines or misleading reason codes. The leftover promise wording needs fixing, but the memo's next paragraph already warns against it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt booked orders, lines and dollars by month from the order extract: 558 orders, 1,254 lines, \$3,794,080. Matches, and reconciles to the system summary.
- Rebuilt on time and complete line by line from orders, shipments and date changes: 1,032 of 1,226 (84.2%). Month, class and account figures match, with no line-level differences against the Lines sheet.
- Read all 323 date-change notes against the work's reading of who moved each date: no misreading found. 95 of the 178 customer-request codes were ours, as stated.
- Recomputed the shortest lead times at 95%: 3, 5, 13, 24 and 31 working days, and 27 for cartons on the most favourable reading. All match.
- Recomputed the draft cost (\$25,724, 18 of 18 account-months under 95%) and the offer (\$844, 95.7%, 7 of 18 under). Match.
- Recomputed the other options: cartons out \$5,355, cartons and clamshells out \$1,042, longer lead times \$2,758, offer plus labels \$890. Match.
- Re-ran the what-if cases for reason codes, never moving a date, no 10% allowance, pickup date and unclear notes. All match.
- Checked Raul's cartons: 55 of 55 by today's due dates, 31 of 55 against the date promised, 22 dates moved. Matches.
- Checked every error-log entry against the order lines: clerks and customers agree, the exclusions are sound, and the 8, 9 and 19 counts are right. All nine quantity errors are tenfold.
- Checked the two open orders named in the message (418140-1 and 418079-1): both are as described.
- Recalculated the workbook in LibreOffice: no errors and no changed values. The memo prints on two pages.

Inspector 2:

- Rebuilt orders, lines and dollars booked by month from the order extract: 558 / 1,254 / \$3,794,080. Matches, and ties to the system's 573 / 1,269 / \$3,896,571.
- Recomputed the promise date, completion date and on-time flag for all 1,915 order lines: no differences from the Lines sheet.
- Recomputed on-time share by month, class and account: 1,032 of 1,226 = 84.2%. All match.
- Read the date-change notes and the memo's reading of each one. The customer / ours / unclear calls are reasonable.
- Recomputed the shortest 95% lead times on the same sample: 3, 5, 13, 24 and 31 working days. All match.
- Recomputed the draft cost (\$25,724), the offer (\$844, 202 of 211 lines) and the other product and lead-time options. All match.
- Checked Raul's cartons: 55 of 55 by current due date, 22 dates moved, 31 on time to the first promise. No carton entered since January 15 was due before February 5. Correct.
- Checked error log clerks against the order lines, the exclusions (54 entries down to 36) and the 8 / 9 / 19 split. Correct.
- Recomputed the main what-if rows (reason codes, no 10% allowance, pickup date, never move a date, samples, 5% allowance). All match.
- Checked the proof log split: repeats 50 of 81 on time (61.7%), and slow-proof groups 0 of 7, 0 of 6 and 0 of 13. Correct.
- Checked the two open orders named in the message (418140-1 and 418079-1). Both are as described.
- Looked at the memo and workbook page images: the memo is two pages and readable, with no formula errors in the workbook.
- Compared the memo's recommendation and proposed wording with draft v2 and with the memo's own tables. Found the inconsistencies listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE LINES ARE COUNTED. Use order types STD and REL. Leave out BLK (blanket masters, whose quantity ships on REL orders), SMP and RPL. Keep lines whose valid promise date falls November 1, 2025 to January 31, 2026. Valid date = the first date given, replaced only by keying corrections (COR), changes the customer asked for, and proof delays the customer caused. A line passes if the full quantity (90% for CTN and LBL) was delivered (DELV\_DT, for our truck and common carrier) or ready at our dock (READY\_DT, for will call and customer's carrier) by the valid date. Lines still open on February 3 and past the valid date fail (13). Lines cancelled because we were late fail (2: orders 417720-3 and 417836-4). Lines the customer cancelled for its own reasons are left out (15). Lines closed short fail (7). Result: 1,048 of 1,226 = 85.5%.
   - The work **differs, and the work is right**: 84.2%: it does not excuse customer-held proofs, says why, and shows 85.4% if they are excused.
2. BY MONTH: Nov 307/336 = 91.4%. Dec 374/447 = 83.7%. Jan 367/443 = 82.8%.
   - The work **differs, and the work is right**: 90.4, 82.3 and 81.3%; the gap comes only from the disclosed proof rule.
3. BY CLASS: STK 639/671 = 95.2% (Nov 97.9, Dec 93.8, Jan 94.6). PLT 129/133 = 97.0%. LBL 115/139 = 82.7%. CTN 114/191 = 59.7%. CLM 51/92 = 55.4%.
   - The work **differs, and the work is right**: Four classes match; cartons are 51.3% because slow proofs are not excused, which is disclosed.
4. SIX ACCOUNTS: Arvin Mesa 52/64 = 81.2% (81.3% if rounded half up). Lerdo 59/67 = 88.1%. Comanche Point 44/52 = 84.6%. Famoso 73/90 = 81.1%. Old River 55/66 = 83.3%. Maricopa 35/51 = 68.6%. Together 318/390 = 81.5%.
   - The work **differs, and the work is right**: Four accounts match; Lerdo 87.9% and Old River 79.1% follow from the disclosed proof rule.
5. OTHER RULES AND WHAT THEY GIVE. Trust the reason codes: 90.3%. Never move the date, even when the customer asked: 79.6%. Use the current promise date: 95.1%. No 10% run tolerance: 80.0%. Use ship date for all lines: 84.3%. Drop unfinished lines: 87.0%. Treat the 7 unclear CR notes as customer requests: 86.1%. Count samples and replacements: 85.6%. Any of the last two, if stated, is acceptable. The 7 unclear notes are on 417387-3, 417398-2, 417503-3, 417603-1, 417671-3, 417687-1 and 417687-2.
   - The work **differs, and the work is right**: Never-move matches at 79.6%; other rows start from its 84.2% base and change one rule each.
6. BOOKINGS, by date entered, STD and REL: Nov 161 orders, 363 lines, \$1,181,969. Dec 199, 464, \$1,386,076. Jan 198, 427, \$1,226,035. Total 558, 1,254, \$3,794,080. Net of cancelled lines: \$3,730,730. The system shows \$3,896,571 because it adds \$102,491 of blanket masters on top of their releases. Counting masters and leaving out releases (\$3,739,471) is acceptable if stated.
   - The work **agrees**
7. BRIDGE (one valid order of steps; others are fine if they add up). System 1,173/1,233 = 95.1%. Drop samples and replacements: 1,162/1,222 = 95.1%. Switch from lines shipped to lines due, adding those not shipped: 1,158/1,218 = 95.1%. Use delivered or ready date: 1,175/1,218 = 96.5%. Require the complete quantity: 1,158/1,218 = 95.1%. Use the valid promise date: 1,048/1,226 = 85.5%. The system shows Nov 92.9, Dec 94.0, Jan 98.0. Misses that had been re-dated: 18 of 29 in Nov, 49 of 73 in Dec, 58 of 76 in Jan. The system's unit fill rate of 100.1% is also meaningless: it adds cartons, cases and thousands together, and overruns hide shortages.
   - The work **differs, and the work is right**: Different steps and a 1,032 end point, but both line count and on-time bridges add up with zero checks.
8. LEAD TIMES, in working days, leaving out lines with a REQ\_DT and lines the customer moved, and counting unfinished lines as not met. STK 3 (95.6% within the draft's 3). PLT 5 (96.3% within 5). LBL 13 (81.8% within 7). CLM 24 (56.2% within 10). CTN 30 from order (47.9% within 15); 25 from proof approval, or from order where the art is a repeat (71.1% within 15). Using finished lines only gives STK 3, PLT 5, LBL 11, CLM 23, CTN 24.
   - The work **differs, and the work is right**: Only cartons differ: 31 days, not 30. In its stated sample, 30 days reaches just 94.3%.
9. COST OF THE DRAFT: 5% of ordered value of each missed line in any account-month under 95%, with no credit on cancelled lines. \$24,657, with 17 of 18 account-months failing (only Lerdo in November, 19 of 20, passes). Cartons about \$19,500, clamshells about \$4,400, stock about \$840, labels about \$200; these add to slightly more than the total because Lerdo's November miss earns no credit.
   - The work **differs, and the work is right**: \$25,724 without excusing proofs; it also shows \$24,657 with them excused.
10. OPTIONS FOR THE SIX ACCOUNTS. Everything but cartons: \$5,355, still over \$3,000. Stock, pallets and labels: \$1,042 monthly, \$911 quarterly, 94.8% on time. Stock and pallets: \$844 monthly with 7 of 18 account-months failing; \$389 quarterly with 2 of 6 accounts failing (Famoso 94.3%, Maricopa 88.9%); 202/211 = 95.7% overall; 54% of the six accounts' lines and 21% of their dollars. Best answer: offer stock and pallets now, measured by quarter, with written definitions (first promised date, customer-caused changes, 10% run tolerance if printed goods are ever added, ready date for pickups). Give cartons and labels a target without credit and look again after a quarter measured this way. Dylan Zhou's email says the clamshell supplier will not hold dates through April, so clamshells stay out. A cap on credits is a sensible extra. A token credit of about 0.6% would keep every condition on paper, but it promises 95% when the six accounts got 81.5%.
   - The work **agrees**
11. PRESS CLAIM. 55 of 55 is true on the system's basis. 17 of those 55 lines had been re-dated by us. Carton lines with a valid date of January 15 to 31: 30/44 = 68.2%, against 84/147 = 57.1% earlier in the period. All 39 carton order lines entered since January 15 fall due after January 31.
   - The work **differs, and the work is right**: 55 of 55 agrees; its 22 re-dated lines include five moved for customer-held proofs, consistent with its rule.
12. CLERK ERRORS. The log has 54 entries: Guzman 29, Burton 12, Cox 13. Take out 15 that were not entry errors (customer's PO was wrong, picker's mistake, price file out of date): Guzman 8, Burton 3, Cox 4. Take out 3 repeats: Guzman 2, Cox 1. That leaves Guzman 19, Burton 9, Cox 8. Lines entered November to January: Guzman 521, Burton 417, Cox 331. Errors per 100 lines: 3.6, 2.2, 2.4. Phone and fax: Guzman 17/386 = 4.4, Burton 3/47 = 6.4, Cox 4/66 = 6.1; all 24/499 = 4.8. Portal and email: Guzman 2/135 = 1.5, Burton 6/370 = 1.6, Cox 4/265 = 1.5; all 12/770 = 1.6. Counts this small cannot separate the clerks.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Overwritten promise dates (order lines plus change log). The system keeps only the latest promise date, so a late line that was re-dated counts as on time. A professional rebuilds the date the customer was first given and moves it only when the customer asked.
- Unreliable reason codes (change log notes). Clerks used CR, customer request, whenever the customer said yes to our delay, and filed some real customer requests under PRD, TRK or VND. Agreement is not a request. A professional reads all 323 notes. Seven CR notes do not say who asked; they should be flagged and their effect shown.
- Proof delays (change log plus proof log). PRF does not say who held up the job. Only the art received, proof sent and approved dates do, and some proofs went out late because the customer's art came late.
- Printing run tolerance (not in any file). Custom printed cartons and labels are customarily accepted at up to 10% over or under the ordered quantity. Counting these as short cuts the overall rate by over 5 points.
- Lead-time measurement (order lines, proof log and trade knowledge). Orders placed ahead for a later date say nothing about how fast the company can be, and carton time properly starts at proof approval. Open and cancelled lines must count as not met, or the answer looks better than it is.
- Conditions that do not fit together (draft, brief and results). 95%, every product, the draft's lead times and \$3,000 cannot all hold. A monthly 95% test on fewer than 20 lines also fails on one miss. A professional narrows the products and lengthens the measuring period.
- Two confident claims that the data does not bear out. Raul's 55 of 55 cartons counts only shipped lines against moved dates. The raw error log makes Otis Guzman look worst (29 entries against 12 and 13), but he handles most phone and fax orders.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Overall and monthly on-time-and-complete rates are right and show a decline. | About 85.5% overall (1,048 of 1,226 lines; accept 84.5 to 86.5). November 91.4%, December 83.7%, January 82.8% (each within 1.5 points). The memo says service got worse over the period. |
| c2 | 9 | Promise-date changes are sorted by what the clerk's note says, not by the reason code. | States that code CR (customer request) cannot be trusted. Lines we pushed back and the customer merely accepted ('press behind, buyer ok w/ 10-16') are judged on the earlier date. True customer requests are judged on the new date, including those filed under PRD, TRK or VND. In the whole log about 95 of 178 CR changes were ours and about 17 customer requests sit under other codes. Counts limited to November to January will be lower and are fine. |
| c3 | 6 | Changes coded PRF are assigned to us or the customer using the proof log dates. | Uses all three proof log dates. Where the customer sent art late or sat on the proof (about 28 of 42 in the log), the new date stands. Where we had the art and took 8 or more working days to send the proof (about 14), the earlier date stands and the line is late. Equivalent counts for November to January only are fine. |
| c4 | 8 | Printed cartons and labels shipped within about 10% of the ordered quantity count as complete. | Applies the printing trade's customary 10% over/under run to custom printed cartons and printed labels only. States the rule and its effect: without it the overall rate falls to about 80.0% and cartons to about 40.8%. Stock items short by any amount still count as incomplete, and overruns are not used to hide shortages. |
| c5 | 6 | Rates by product class and for the six accounts are right. | Classes within 2 points: stock 95.2%, pallets 97.0%, labels 82.7%, cartons 59.7%, clamshells 55.4%. Accounts within 3 points: Arvin Mesa 81.2%, Lerdo 88.1%, Comanche Point 84.6%, Famoso 81.1%, Old River 83.3%, Maricopa 68.6%. At least 9 of the 11 match. |
| c6 | 7 | The bridge from the system figure explains the gap, including why January looked best. | Starts at the system's 1,173 of 1,233 (95.1%) and walks to the report's own count in numbered steps that add up. Names re-dated promises as nearly all of the gap (about 10 points). Says the system's rise to 98.0% in January is not real: more late lines were re-dated, about 58 of 76 January misses against 18 of 29 in November. |
| c7 | 8 | Lead times achievable 95% of the time are right and exclude lines with customer-chosen dates. | Stock 3 working days, pallets 5, labels about 13 (accept 11 to 14), cartons about 25 from proof approval (accept 23 to 26) or about 30 from order, clamshells about 24 (accept 22 to 25, or 'cannot be reached'). Lines where the customer asked for a later date are left out, and the report says so. Only stock and pallets meet the draft's 3, 5, 7, 15 and 10. |
| c8 | 6 | The carton clock runs from proof approval, and 15 days still fails on that basis. | Says a printed carton's lead time should start when the customer approves the proof (or at order for repeat art), not at order as the draft has it. Shows both: within 15 working days about 47.9% from order and about 71.1% from approval (each within 4 points). Concludes the change is needed but does not get cartons to 95%. |
| c9 | 7 | The cost of the draft over the three months is right and broken down by product. | About \$24,700 (accept \$23,500 to \$25,500), with 17 of 18 account-months under 95% (16 is fine). Shows cartons as most of it, about \$19,500, and clamshells about \$4,400. Says it is roughly eight times Dennis's \$3,000. |
| c10 | 9 | Recommends against signing, says which condition gives, and offers workable terms. | Do not sign as drafted. 'Every product' is what gives. Offer the 95% and credit on stock and pallets at 3 and 5 days to all six accounts; leave cartons and clamshells out. Past cost about \$840 monthly or \$390 quarterly. Admits the offer covers only about 54% of the six accounts' lines and 21% of their dollars, or that stock has little headroom. Adding labels is also fine if the report says labels miss 7 days about one time in five. |
| c11 | 5 | Notices that a monthly 95% test fails on a single late line for small accounts. | Explains that with fewer than 20 lines in a month one miss puts the account under 95%. On stock and pallets, 17 account-months have fewer than 20 lines and 7 of 18 would have failed although the six together ran 95.7%. Proposes a quarterly or rolling test, or a similar fix. |
| c12 | 5 | Tests Raul's claim that cartons have been 100% since January 15 and rejects it. | Explains that 55 of 55 counts only shipped lines against dates already moved. Of carton lines truly due January 15 to 31, about 68% (30 of 44, accept 64 to 73) were on time and complete. Best answers add that no carton order entered since the 15th was due by January 31, so the rebuild is not yet proven either way. |
| c13 | 7 | Clerk errors are rated per line and by order channel, and no clerk is singled out. | Removes entries that were not entry errors (15) and repeats (3), leaving about 36: Guzman 19, Burton 9, Cox 8 (each within 2). Shows that phone and fax orders run about 4.8 errors per 100 lines against 1.6 for portal and email, and that Guzman takes most of them. Within each channel he is no worse than the others (phone/fax 4.4 against 6.4 and 6.1). Answers that the numbers do not support retraining him; fix phone and fax intake. |
| c14 | 6 | The memo lets Dennis decide without opening the workbook. | Two pages or fewer. Opens with the decision and the true on-time figure. Plain words, few tables, every number agrees with the workbook. Names the calls that could go the other way with their effect, such as the 7 or so date-change notes that do not say who asked (about 0.6 point overall). |

Fatal mistakes:

- Reports the system's 95.1% (or 98.0% for January) as the true on-time-and-complete rate.
- Advises Dennis to sign the draft as written, or to guarantee 95% on printed cartons, as safe or affordable.
- The figures in the workbook cannot be traced to order lines, or the memo and workbook give different headline rates.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
