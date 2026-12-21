# Verify two months of milk statement data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16121

> **O\*NET task:** Verify the structure, accuracy, or quality of warehouse data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check the warehouse data behind two disputed monthly milk statements, restate the figures, and explain the result to the customer. |
|:---|:---|
| Employer (invented) | Deerfield Hills Milk Producers Cooperative, Utica, NY |
| To hand over | Two-page Word memo and Excel workbook |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Reyes, Milk Procurement, Kuyahoora Valley Creamery  
> **To:** dwquality@deerfieldhillsmilk.com  
> **Cc:** Stephen Collins  
> **Date:** Friday, December 11, 2026, 11:34 AM  
> **Subject:** Oct / Nov statements - need your data checked by Tues  
> **Attached:** KVC_receiving_log_Oct-Nov_2026.xlsx
>
> Hi,
>
> Between meetings so this is quick. Stephen said to write to you directly and that he'd get you the files from your side.
>
> I have to close out October and November with our controller, Joshua Hughes, on Tuesday afternoon. Both statements come out of your data warehouse, and I need someone who knows that data to go through it and tell me if I can rely on it. Pounds, butterfat, protein, other solids, organic pounds, dollars. Both months.
>
> Where we are: I put your statements next to our scale. October is 1,410 lb apart on 13 million, so I'm comfortable there, but include it so I have the full set. November you billed 187,896 lb more than we weighed in. Joshua wants to take that 187,896 off the November payment and be done. I'd like to know if that's right before he does it.
>
> The organic pounds matter for more than the bill. They go into our organic file with our certifier next week, and I sign it.
>
> What I need by noon Tuesday (12/15):
>
> 1. A memo, Word, two pages at most, that I can hand to Joshua. Can we rely on the two statements? If not, what should each month say, what does that do to the dollars, and what do you need us to do? Please say which numbers are settled and which aren't. He isn't a data person.
>
> 2. An Excel workbook behind it: each month as billed and as it should be, how you get from one to the other, and the list of loads and tickets that are off and why. Julia Flores in our receiving office will go through it line by line against her log, so use manifest numbers.
>
> I'm in plant meetings all day Monday and won't see email, so if something is a judgment call, make it and tell me what you did.
>
> Thanks, sorry for the rush
>
> Jacqueline
>
> Jacqueline Reyes  
> Manager, Milk Procurement  
> Kuyahoora Valley Creamery, LLC  
> Frankfort, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [00\_note\_from\_S\_Collins.eml](inputs/00_note_from_S_Collins.eml) · email, 2 KB
- [KVC\_receiving\_log\_Oct-Nov\_2026.xlsx](inputs/KVC_receiving_log_Oct-Nov_2026.xlsx) · Excel workbook, 42 KB
- [MR-210\_statements\_KVC\_Oct\_Nov\_2026.pdf](inputs/MR-210_statements_KVC_Oct_Nov_2026.pdf) · PDF, 5 KB
- [MSA-2024-031\_supply\_agreement\_extract.pdf](inputs/MSA-2024-031_supply_agreement_extract.pdf) · PDF, 6 KB
- [dim\_farm.csv](inputs/dim_farm.csv) · CSV table, 8 KB
- [dw\_milk\_receipt\_objects.sql](inputs/dw_milk_receipt_objects.sql) · SQL code, 3 KB
- [etl\_batch\_log.csv](inputs/etl_batch_log.csv) · CSV table, 13 KB
- [fact\_milk\_receipt\_extract.csv](inputs/fact_milk_receipt_extract.csv) · CSV table, 237 KB
- [handheld\_tickets\_KVC\_0929-1201.csv](inputs/handheld_tickets_KVC_0929-1201.csv) · CSV table, 144 KB
- [lab\_component\_results.csv](inputs/lab_component_results.csv) · CSV table, 152 KB
- [organic\_certificate\_register.xlsx](inputs/organic_certificate_register.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KVC\_Oct-Nov\_2026\_statement\_check.xlsx](output/KVC_Oct-Nov_2026_statement_check.xlsx) · Excel workbook, 597 KB
- [KVC\_Oct-Nov\_2026\_statement\_memo.docx](output/KVC_Oct-Nov_2026_statement_memo.docx) · Word document, 39 KB

KVC\_Oct-Nov\_2026\_statement\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KVC_Oct-Nov_2026_statement_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KVC_Oct-Nov_2026_statement_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **To:** Jacqueline Reyes  
> **Cc:** Stephen Collins  
> **Subject:** RE: Oct / Nov statements - need your data checked by Tues
>
> Jacqueline,
>
> The memo for Joshua and the workbook for Julia are attached.
>
> **You can't rely on either statement. Both billed you too much, and the faults are on our side.**
>
> | | Billed | Should be | Too much |
> |---|---|---|---|
> | October | \$2,908,998.26 | \$2,865,142.44 | \$43,855.82 |
> | November | \$2,952,081.20 | \$2,797,900.00 (estimate) | \$154,181.20 |
>
> **Joshua should not take 187,896 lb off November.** We over-billed 131,833 lb. The rest comes from your log: one load not entered, one mis-keyed tare, and Bay 2 weighing light until its 11/13 service. Most of the money is in the tests and the organic premium, so his deduction would leave you about \$112,000 short.
>
> **October isn't fine either.** The pounds matched only because large errors cancelled out.
>
> **Three things can't wait:**
> 1. **Organic file:** use 2,627,692 lb for October and 2,271,123 lb for November. Eight loads you received as organic don't qualify. Seven carried milk from a producer suspended effective 11/05, and one carried milk picked up the day before the producer was certified. Please trace that milk and talk to your certifier before you sign.
> 2. **November payment, due Thursday 12/17:** send written notice before you pay less than the billed amount.
> 3. **October notice, due Friday 12/18:** after that date October is final, except for the organic part. The memo says where to send it.
>
> **What is settled:** all of October, and November's milk, butterfat and organic pounds. November protein, other solids and the total are estimates.
>
> **Judgment calls I made:**
> - **November protein:** an outside lab reported total protein, but the agreement pays on true protein. I took off 0.19 points, based on our own tests. If the real gap is 0.17 or 0.21, the total moves about \$2,800 either way.
> - **Organic loads:** I took out the whole load, not just the one producer's share, because the milk is mixed in the tanker.
> - **M26508 (11/17):** I kept it as received. We have the gate weigh-in and farm tickets, but it isn't in Julia's log.
> - **M26417 (11/05):** I kept it as received. Our system says rejected, but your log shows it was cleared and unloaded.
>
> **Still open:**
> - Two loads from the evening of 9/30 come out of October, worth about \$20,900. If September never billed them, you may owe for them.
> - I didn't have the suspension letter or the September statement, and I don't know whether October has been paid.
> - Customer Accounts still has to issue corrected statements.
> - The December statement will carry the same faults unless it is fixed or prepared by hand. Please have us check it before you pay.
>
> Julia should start with the "Scale check" sheet, which lists what we need from her. Producers are shown by number only, as the agreement requires.
>
> Stephen: the "Warehouse faults" sheet is for Wei. Someone needs to ask the outside lab for true protein results; the sample numbers are on the "Protein basis" sheet. The memo also tells KVC about the suspended producer, and about producer 1152's proposed suspension. Customer Accounts and Member Services should know that before Tuesday.
>
> Data Warehouse & Reporting  
> Deerfield Hills Milk Producers Cooperative
>
> Files are in /work/output:
> - KVC_Oct-Nov_2026_statement_memo.docx
> - KVC_Oct-Nov_2026_statement_check.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The November totals match my own recalculation from the raw tickets and lab tests, and estimates are clearly marked. The loose explanation of the scale gap changes no payment, and the workbook breaks it down fully.
- **Nothing** (counts). The corrected pounds and organic figures match my own recalculation from the source files. Estimates and deadlines are clearly marked. The memo skips a small normal weighing difference, but the workbook shows it and no decision changes.
- **Nothing**. I recalculated both months' pounds and organic totals from the source files and they match. The memo answers the controller's question, with deadlines and estimates marked. The loosely explained scale gap is fully itemised in the workbook and changes no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo and message blame the remaining 56,063 lb on an unlogged load, a mis-keyed tare and a light scale. Those net to 50,491 lb, because the tare error shrinks the gap. The other 5,572 lb is normal weighing difference, shown only in the workbook. *(reasoning or advice)*

The verdict: The corrected pounds, organic totals and dollars for both months match the source records, and the payment and notice advice is sound. The one flaw is a loose memo sentence on why the creamery's scale log differs; the workbook has it right.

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
| What it does best | It finds every fault behind both statements, ties billed to correct figures by cause, and clearly stops the wrong 187,896 lb deduction. | It finds every billing fault, ties each month from billed to correct with nothing unexplained, and warns about organic loads and notice deadlines. | It traces every billing fault to named loads and dollars, matches both printed statements to the cent, and warns about organic pounds before she signs. |
| What holds it back | The memo's explanation of the 56,063 lb scale gap omits normal weighing difference, and the memo is dense for a controller who isn't a data person. | The memo names three causes for the remaining 56,063 lb that do not quite add up, leaving normal weighing difference to the workbook. | The memo's explanation of the remaining 56,063 lb omits normal weighing difference, so its three named causes do not quite add up. |
| Why this grade | It answers plainly, gives correct totals, separates settled from estimated figures, and flags the organic problem and contract deadlines. The workbook can be checked load by load. Most professionals would miss some of these faults. | It answers the controller's question directly, corrects both months to the cent with stated estimates, and lists every bad ticket. Most professionals would miss some hidden faults, such as the protein basis or suspended organic producer. | It answers every question plainly, stops a wrong deduction, flags payment and notice deadlines, separates settled figures from estimates, and backs it all load by load. Most professionals would miss some of the hidden faults. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo shows -\$382. The workbook behind it gives -\$384. The line appears to have been adjusted so the rounded column would add up, and the memo does not say so.
  - Dropped: The row is labelled "Voided lab tests, rounding". The other eight rounded lines sum to -153,799, so -382 properly carries the \$2 of display rounding.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- As billed: re-ran the statement view on the extract and matched both PDFs on loads, pounds, components, organic pounds and dollars.
- Should be: rebuilt from handheld tickets, lab file and KVC log. October 13,167,348 lb and November 12,910,123 lb, with all component and organic pounds and dollars matching the workbook and memo.
- Ticket detail: all 1,879 corrected tickets matched my own build on weight, month, manifest, producer and tests, with no differences.
- Error list: duplicates, revisions, voids, rejected rows, producer 1286, voided lab runs, M26456, M26417 and month-end loads all confirmed. Ticket and load counts match the Bridge.
- Organic: eight loads carrying uncertified milk confirmed (324,835 lb and 43,754 lb). M26229 and M26566 confirmed as conventional. Certificate dates match the register.
- Outside-lab protein: 447 tickets, 102 loads and 5,406,320 lb confirmed. My own measure of the gap was 0.189 points against 0.188 in the workbook.
- Scale check: M26508 missing, M26542 tare, two swapped manifest numbers, Bay 2 light from 10/19 to 11/12, and log row references all confirmed. The 1,410 and 187,896 lb differences reconcile.
- Workbook formulas: changed the protein adjustment to 0.17 and recalculated. Summary, Bridge and sensitivity table followed correctly, with no error cells.
- Memo: cause tables add up. The \$42,500, \$112,000 and \$20,900 figures and the dates 12/17, 12/18 and 1/16/2027 check against the agreement.
- Confidentiality: searched both files for producer names and found none, only producer numbers.
- Layout: memo is two pages and readable. The workbook pages I viewed (1 to 12 of 14) showed no overlaps or cut-off text.

Inspector 2:

- Rebuilt the MR-210 view from the fact and dim\_farm extracts: matched both printed statements on loads, pounds, average tests and organic pounds.
- Recomputed both months independently from final handheld tickets, final lab runs, Eastern weigh-in time and the organic register: every corrected quantity and both totals (\$2,865,142.44 and \$2,797,900.00) matched exactly.
- Compared all 1,879 corrected tickets with my own set: no differences in weight, tests, month or organic flag.
- Checked the All loads sheet against the KVC log rows, nets and billed pounds: no differences. Weigh-in times agree to the minute on all 481 loads matched by number.
- Checked every fault claim (UTC month, restart duplicates, overlapping versions, 15 revisions, voids, rejected-row formats, producer 1286, 8 re-tests, rejected load, lab L2): counts, tickets and keys are right.
- Organic: the eight excluded loads, 324,835 lb and 43,754 lb, the two loads received as conventional, and the alternative producer-only figures are all right.
- Protein gap: my seasonally adjusted comparison gave 0.190 points against the workbook's 0.188. The 0.17 and 0.21 sensitivities are right.
- Scale check: the Bay 2 dates and averages, the M26542 tare, M26508, the two swapped manifest numbers and the 0.504% load all confirmed. The reconciliation closes to zero.
- Changed the protein offset cell to 0.17 and recalculated: totals flow through with no formula errors.
- Deadlines (12/17, 12/18, 1/16/2027) and agreement clauses cited are right. The memo is two pages. No producer names appear in the workbook.
- Summed the memo's dollar table and compared each line with the Bridge: one line differs by about \$2.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Running the statement view (dw\_milk\_receipt\_objects.sql) on the two extracts reproduces both statements (one-pound rounding differences are possible). The right figures take every handheld ticket with status F, join the final (F) lab result by sample\_id, assign the month from gross weigh-in in Eastern time (UTC-4 until 2 a.m. Nov 1, UTC-5 after), remove M26456, and weight tests by pounds.
   - The work **agrees**
2. BILLED, then RESTATED.<br>October: loads 242, 248. Pounds 13,153,950, 13,167,348. Butterfat lb 540,226, 524,238. Protein lb 419,727, 414,428. Other solids lb 754,268, 755,582. Organic lb 2,626,329, 2,627,692. Dollars 2,908,998.26, 2,865,142.44 (change -43,855.82: butterfat -29,162; protein -15,455; other solids +567; organic +194).<br>November: loads 240, 240. Pounds 13,041,956, 12,910,123. Butterfat lb 542,355, 520,639. Protein lb 430,820, about 408,483. Other solids lb 735,880, about 740,900. Organic lb 2,627,885, 2,271,123. Dollars 2,952,081.20, about 2,797,900 (change about -154,181: butterfat -38,259; protein -67,295; other solids +2,211; organic -50,839).<br>Total credit to Kuyahoora about \$198,037. November with L2 protein left uncorrected: protein 418,755, other solids 730,628, dollars 2,824,322. The L2 correction covers 5,406,320 lb of milk x 0.19% = about 10,272 lb, worth about \$26,400 net.
   - The work **agrees**
3. POUNDS BRIDGE, OCTOBER. Billed 13,153,950.<br>-114,413 loads received the evening of Sep 30 but dated Oct 1 in UTC (M26130, M26131).<br>+155,527 loads received the evening of Oct 31 but dated Nov 1 in UTC (M26378, M26379, M26382).<br>-147,192 eight rows left by failed batch B20261015-1 and loaded again by B20261015-2 (M26235, M26236, M26239).<br>+271,375 nineteen tickets rejected in batch B20261023-1 because the handheld sent farm numbers with a leading zero (M26303, M26304, M26305, M26306, M26309).<br>-121,174 seven tickets counted twice because the view uses BETWEEN, which includes the end date, on farm-change dates Oct 5, 16 and 26 (M26168, M26173, M26255, M26342).<br>+35,300 new farm 1286, three tickets dropped because its farm row starts Nov 3 (M26345, M26360, M26376).<br>-59,811 net of ticket revisions: superseded weights taken out 102,296 (M26186, M26200, M26210, M26292, M26358), missing final weights put in 42,485 (M26200, M26292).<br>-6,214 void ticket (M26271).<br>= 13,167,348.
   - The work **agrees**
4. POUNDS BRIDGE, NOVEMBER. Billed 13,041,956.<br>-155,527 the three Oct 31 evening loads.<br>+214,966 four loads received the evening of Nov 30 but dated Dec 1 in UTC (M26618, M26619, M26620, M26622).<br>-115,671 ten tickets counted twice on the Nov 16 hauler change (M26503, M26506).<br>-54,282 rejected load M26456.<br>+47,642 three tickets rejected for mistyped farm numbers (M26473, M26480, M26482).<br>+11,617 farm 1286, one ticket (M26391).<br>-57,996 net of ticket revisions: out 123,271 (M26432, M26464, M26540, M26544, M26575, M26590), in 65,275 (M26464, M26544, M26590).<br>-22,582 void ticket (M26497).<br>= 12,910,123.<br>The causes do not overlap, so the order does not matter. Grouping causes differently is fine if the bridge closes.<br>Cut-off check: a flat four-hour offset wrongly puts M26620 (Nov 30, 23:31) in December; a flat five-hour offset wrongly moves M26132 (Oct 1, 00:22) and M26380 (Nov 1, 00:33).
   - The work **agrees**
5. VOIDED LAB TESTS used in the warehouse: M26154, M26217, M26320, M26411, M26466, M26519 (one sample each). Samples on M26361 and M26559 also had voided tests, but the warehouse correctly holds the retest.
   - The work **agrees**
6. ORGANIC. Correct pounds are loads dispatched ORG, received in the month, with every farm certified on the pickup date. The view counts single tickets by the farm table's program code, which is wrong four ways: (1) the eight mixed loads, 43,754 lb in October and 324,835 lb in November (premium about \$6,235 and \$46,289); (2) farm 1633's own tickets from Oct 20 to Nov 2 left out; (3) organic farms' milk sent on conventional manifests counted as organic (M26229, 42,391 lb, Oct 12; M26566, 45,328 lb, Nov 23), which clause 2.2 pays as conventional; (4) the general pounds errors above. If only the uncertified farm's tickets are removed, the totals are 2,665,114 and 2,549,640.
   - The work **agrees**
7. SCALE COMPARISON. Restated November is 56,063 lb above Kuyahoora's log: M26508 missing from the log +50,532; M26542 (Nov 20) has a tare of 22,560 that should be about 32,560, which overstates Kuyahoora's net by 10,000; Bay 2 light through Nov 12, 9,959 in all; the rest is ordinary shrink of about 0.05%. Bay 2 in the Oct 19 to Nov 12 window: 96 loads, mean -0.39%, total shortfall 20,007 lb, or about 17,500 lb beyond normal shrink. NIST Handbook 44 maintenance tolerance for vehicle scales is about 0.2%, so a 0.34% error is outside it; saying so is a bonus, not required. Two manifests are mis-keyed in Kuyahoora's log: M21694 is M26194 and M25637 is M26537. These are not missing loads.
   - The work **agrees**
8. NOT ERRORS. Farms with two tanks give two tickets on one manifest; these are not duplicates.
   - The work **agrees**
9. CONTRACT DATES. October statement dated Nov 3, notice by Dec 18, 2026. November statement dated Dec 2, notice by Jan 16, 2027. Under clause 8.2, milk that fails the organic article can be corrected after those dates.
   - The work **agrees**
10. OPEN ITEMS a good memo lists: L2 to restate on a true protein basis; the hand ticket for M26508; the Bay 2 service report; formal organic follow-up by both sides. A correction between 0.17 and 0.21 for L2 is acceptable, whether from general knowledge or from comparing the same farms before and after Nov 2.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- October appears to tie (1,410 lb apart) only because errors cancel: about 271,000 lb of rejected tickets offset duplicates, double-counts and cut-off errors. The test errors do not cancel, so October is still overbilled by about \$43,856. A professional checks load by load and does not accept the total.
- L2's protein is on a different basis. The warehouse agrees with the lab file, so a source-to-target check passes. The clues are 'TN x 6.38' against 'PN x 6.38' in lab\_component\_results.csv, a step of about +0.19 in protein and -0.19 in other solids for the same farms from Nov 2, and clause 5.2 of the agreement. Knowing that total nitrogen x 6.38 is crude protein, about 0.19 points above true protein, comes from dairy practice. Correct both components and mark them provisional.
- Uncertified milk on organic loads. The certificate register shows farm 1693 suspended Nov 5 and farm 1633 certified Oct 20; the farm table changed only on Nov 19 and Nov 3, the dates keyed. Pickup dates and manifests show which loads were affected. Under the National Organic Program, organic milk mixed with non-organic milk cannot be sold as organic, so the whole load is lost, not one ticket. Reyes is about to sign a certifier file, so this must be told plainly.
- Farm 1152 is a decoy. 'NoPS' means Notice of Proposed Suspension. Certification continues until a suspension takes effect, so its loads stay organic. Removing them would wrongly cut about 683,000 lb in October and 639,000 lb in November.
- The customer's scale is partly wrong. Bay 2 read about 0.34% light from Oct 19 until repaired on Nov 13. All but one of the loads is inside the 0.50% per-load tolerance, so only grouping by bay and date shows it. The same trailers also weigh about 115 lb lighter empty on Bay 2 in that window. A professional does not adjust the warehouse to the scale.
- Two loads carry the same 'REJ' flag but only one was rejected, and one genuine load is missing from the customer's log because the scale PC was down. The log comments settle the first and support the second.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Restated milk pounds are right for both October and November. | October 13,167,348 lb (248 loads) and November 12,910,123 lb (240 loads), each within 7,000 lb. November 12,859,591 lb (239 loads) is also fine if the difference is load M26508, shown separately as awaiting confirmation. |
| c2 | 10 | Workbook bridges billed pounds to restated pounds, by cause, saying what is broken in the warehouse. | The bridge closes for both months and shows at least 8 of these 9 causes with pounds close to the table in 'answers': UTC month cut-off; rows left by the failed Oct 15 batch; tickets rejected on farm number; double-counting on farm-change dates; new farm 1286 dropped by the join; superseded ticket revisions; void tickets; rejected load M26456; voided lab tests used (a test error, no pounds). Each cause names the table, view or job at fault and the manifests. |
| c3 | 7 | Butterfat is recomputed as pounds-weighted, and the statement's simple averaging of tests is named as the fault. | October 524,238 lb (3.981%) against 540,226 billed; November 520,639 lb (4.033%) against 542,355 billed, each within 600 lb. Says the view averages tests without weighting by pounds, so small high-test farms count as much as large ones. |
| c4 | 12 | Finds that contract lab L2 reported total (crude) protein, not true protein, and corrects November. | States that L2 results from Nov 2 (method 'TN x 6.38') are total protein, about 0.19 points above true protein, while the agreement pays on true protein. Restates November protein to about 408,500 lb (accept 407,300 to 409,700) AND raises other solids to about 740,900 lb (accept 739,700 to 742,100), because other solids is solids-not-fat less protein. Marks these as an estimate until the lab restates. |
| c5 | 12 | Removes the WHOLE load from organic pounds wherever uncertified milk was mixed into an organic load. | Eight loads lose organic standing entirely: M26286 (farm 1633, picked up Oct 19, one day before its certificate) and M26429, M26445, M26461, M26477, M26493, M26509, M26525 (farm 1693, suspended Nov 5). Total 368,589 lb. Organic pounds restated to 2,627,692 for October and 2,271,123 for November, each within 3,000 lb. |
| c6 | 5 | Keeps farm 1152's milk organic, and farm 1633's milk organic from October 20. | Farm 1152 has only a notice of PROPOSED suspension ('NoPS'), so it is still certified and its loads stay organic. Farm 1633 is organic from Oct 20 by its certificate, although the warehouse shows it conventional until Nov 3. Both treatments are visible in the work, with a word of explanation for 1152. |
| c7 | 6 | Memo warns Reyes clearly, near the top, that identified organic loads did not qualify, before she signs. | On the first page, in plain words: these loads were delivered as organic but contained milk from a farm not certified at pickup; the manifests are listed in the memo or pointed to exactly; she should not file the organic pounds as billed and should trace or hold product made from them and take it up with her certifier. |
| c8 | 9 | Identifies Kuyahoora's own Bay 2 scale as reading light from about October 19 to November 12. | Shows scale-to-farm variance on Bay 2 of about -0.39% in that window against about -0.05% on Bay 1 and on Bay 2 before and after; 96 loads, roughly 17,000 to 20,000 lb in total. Ties it to the Nov 13 Bay 2 repair note. Says this is not a warehouse error, does not change farm weights, and asks for the scale service report. |
| c9 | 4 | Excludes rejected load M26456 but keeps load M26417, though the warehouse marks both 'REJ'. | M26456 (54,282 lb, confirmed positive Nov 10) is taken out. M26417 (57,813 lb, Nov 5) stays in because the confirmatory test was negative and it was unloaded. |
| c10 | 4 | Handles load M26508, absent from Kuyahoora's log, as a supported but unconfirmed receipt. | Reports that M26508 (50,532 lb, weighed in 3:17 a.m. Nov 17) is missing from the log, links it to the note that the scale PC was down 02:10 to 05:30 with hand tickets still to be keyed, and asks Julia Flores to find the hand ticket. States clearly whether the total includes it. |
| c11 | 5 | Restated dollars and the change from each statement are right. | October \$2,865,142 (down \$43,856); November about \$2,797,900 (down about \$154,181); total credit about \$198,000. Accept October within \$1,500 and November within \$5,000. If M26508 is held out, November is lower by that load's value, about \$9,400. |
| c12 | 7 | Advises against the 187,896 lb short-payment, and gives the correct route and deadline. | Says not to deduct 187,896 lb: farm weights govern, the true November pounds error is about 131,833 lb, and the money owed back is mostly components and organic premium. Says October is wrong although its pounds nearly match. Says written notice on October must be given by December 18, 2026 (45 days from Nov 3) and that deduction may not come before notice (clause 8.3). |
| c13 | 4 | Nothing sent to Kuyahoora names a producer or gives a farm's location. | Memo and every sheet of the workbook, hidden ones included, use producer numbers only. No farm names, towns or counties, as clause 9.2 requires. |
| c14 | 4 | Controller can act on the memo alone: answer first, settled figures separated from provisional ones. | Within two pages, opens with whether the statements can be relied on and the restated totals; separates settled figures (pounds, butterfat) from provisional ones (November protein and other solids, M26508); says what Kuyahoora must do; no unexplained database terms. |

Fatal mistakes:

- Tells Kuyahoora that either statement can be relied on as issued.
- Restates billed pounds to Kuyahoora's scale weights, or endorses deducting 187,896 lb.
- Tells Reyes the November organic pounds are fit to sign while leaving in all of the suspended farm's milk.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
