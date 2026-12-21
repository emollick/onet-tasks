# Investigate seven disputed invoice weight tickets

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14651

> **O\*NET task:** Investigate customer problems referred by technical support.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find out why seven customers' invoice weights are wrong, who else is affected and for how much, and whether to withdraw the latest software release. |
|:---|:---|
| Employer (invented) | Dequindre Systems, Inc. (warehouse and invoicing software for food distributors), Detroit, MI |
| To hand over | Word findings memo of up to four pages, Excel workbook with case-level detail, and Word document of ticket replies |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: nothing, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Gray, QA Manager, Dequindre Systems  
> **Date:** Tue 18 Aug 2026, 11:52 am  
> **Subject:** notes from the 8.4 weights meeting + your action item
>
> Typing this between meetings, sorry.
>
> **There:** Scott Johnston (VP Eng), Maxine Payne (Support), Pamela Bennett (Customer Success), Keoni Herrera (handhelds), Igor Howell (releases), me.
>
> - Support has seven tickets on wrong invoice weights, all under PRB-118. Maxine: it's one bug, it came in with 8.4, customers are losing patience.
> - Scott wants to put everybody back on 8.3.6 this weekend. Keoni doesn't. Nobody had numbers. Scott decides **Thursday 9:00**.
> - Ring 4 is still down for Monday the 24th. Also waiting on Thursday.
> - Keoni can't have a code fix out before mid-September, whatever it turns out to be.
> - Pamela has to call customers and wants dollars. Not "some invoices".
> - Igor pulled picks, invoices and adjustments for all 14 customers, 13 July to 14 August. Scan code from Keoni and the tickets are in the same folder.
>
> **ACTION (you):** investigate the tickets and tell us what is going on. In my inbox by end of day Wednesday:
>
> 1. **Findings memo, Word, 4 pages max.** Addressed to Scott, the rest of the room will read it. What is behind each ticket and how you know. Who is affected and for how much. Do we go back to 8.3.6, yes or no. What happens with ring 4. What each customer should be set to from Friday until Keoni's fix is out.
> 2. **Workbook, Excel.** Dollars billed wrong by customer, what they have already corrected themselves and what is left. Then the detail underneath, down to the case, so Pamela can send each customer their own list to correct from. Put the customer settings in here too.
> 3. **Ticket replies, Word.** One per ticket, ready for Pedro to paste and send. Kathleen Reid at Farnsworth has two open with us, one reply can cover both. These are warehouse and office people, so plain English.
>
> I'm in vendor reviews all day tomorrow, so work from what's in the folder. If something can't be settled from it, say so and say what would settle it.
>
> Agnieszka

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Gs1Parser.kt](inputs/Gs1Parser.kt) · KT file, 4 KB
- [ScanHandler\_8.3.6\_to\_8.4.0.diff](inputs/ScanHandler_8.3.6_to_8.4.0.diff) · DIFF file, 2 KB
- [customers\_and\_handhelds.xlsx](inputs/customers_and_handhelds.xlsx) · Excel workbook, 9 KB
- [extract\_notes.txt](inputs/extract_notes.txt) · text, 2 KB
- [huron\_valley\_scale\_check.xlsx](inputs/huron_valley_scale_check.xlsx) · Excel workbook, 8 KB
- [invoice\_adjustments.csv](inputs/invoice_adjustments.csv) · CSV table, 9 KB
- [invoice\_lines\_2026-07-13\_to\_2026-08-14.csv](inputs/invoice_lines_2026-07-13_to_2026-08-14.csv) · CSV table, 333 KB
- [item\_master.xlsx](inputs/item_master.xlsx) · Excel workbook, 15 KB
- [release\_notes\_8.4.md](inputs/release_notes_8.4.md) · text, 2 KB
- [scan\_log\_2026-07-13\_to\_2026-08-14.csv](inputs/scan_log_2026-07-13_to_2026-08-14.csv) · CSV table, 1.7 MB
- [support\_tickets\_PRB-118.pdf](inputs/support_tickets_PRB-118.pdf) · PDF, 529 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [customer\_lists/C1007\_Farnsworth\_weight\_corrections.xlsx](output/customer_lists/C1007_Farnsworth_weight_corrections.xlsx) · Excel workbook, 62 KB
- [customer\_lists/C1012\_Saginaw\_Valley\_weight\_corrections.xlsx](output/customer_lists/C1012_Saginaw_Valley_weight_corrections.xlsx) · Excel workbook, 17 KB
- [customer\_lists/C1019\_Livernois\_weight\_corrections.xlsx](output/customer_lists/C1019_Livernois_weight_corrections.xlsx) · Excel workbook, 13 KB
- [customer\_lists/C1023\_St\_Aubin\_weight\_corrections.xlsx](output/customer_lists/C1023_St_Aubin_weight_corrections.xlsx) · Excel workbook, 44 KB
- [customer\_lists/C1028\_Kowalczyk\_weight\_corrections.xlsx](output/customer_lists/C1028_Kowalczyk_weight_corrections.xlsx) · Excel workbook, 44 KB
- [customer\_lists/C1031\_Huron\_Valley\_weight\_corrections.xlsx](output/customer_lists/C1031_Huron_Valley_weight_corrections.xlsx) · Excel workbook, 25 KB
- [customer\_lists/C1040\_Bluewater\_weight\_corrections.xlsx](output/customer_lists/C1040_Bluewater_weight_corrections.xlsx) · Excel workbook, 30 KB
- [customer\_lists/C1044\_Lakeshore\_weight\_corrections.xlsx](output/customer_lists/C1044_Lakeshore_weight_corrections.xlsx) · Excel workbook, 30 KB
- [customer\_lists/C1047\_Calumet\_weight\_corrections.xlsx](output/customer_lists/C1047_Calumet_weight_corrections.xlsx) · Excel workbook, 47 KB
- [customer\_lists/C1052\_Mack\_Avenue\_weight\_corrections.xlsx](output/customer_lists/C1052_Mack_Avenue_weight_corrections.xlsx) · Excel workbook, 28 KB
- [customer\_lists/C1058\_Tri-City\_weight\_corrections.xlsx](output/customer_lists/C1058_Tri-City_weight_corrections.xlsx) · Excel workbook, 25 KB
- [PRB-118\_findings\_memo.docx](output/PRB-118_findings_memo.docx) · Word document, 43 KB
- [PRB-118\_ticket\_replies.docx](output/PRB-118_ticket_replies.docx) · Word document, 41 KB
- [PRB-118\_weight\_corrections.xlsx](output/PRB-118_weight_corrections.xlsx) · Excel workbook, 402 KB

PRB-118\_findings\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PRB-118_findings_memo.docx, page 1" width="300"></a>

PRB-118\_ticket\_replies.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PRB-118_ticket_replies.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> I've done the memo (3 pages), the workbook and the ticket replies. I also made a separate correction file for each of the 11 affected customers, so Pamela can send each one without showing another customer's data.
>
> **What is going on**
> - **It isn't one bug.** PRB-118 is five separate faults. One ticket, Huron Valley, is mostly their floor scale weighing the box as well as the meat.
> - **The biggest fault is in 8.3.6, not 8.4.** The old version misreads labels that show one decimal, such as 65.4. Mack Avenue's handhelds never left 8.3.6.
> - **Support's KG fix is what doubled Farnsworth's pork.** It is now doing the same at Calumet, whose ticket is marked Solved. Please have support stop using it today.
>
> **Dollars, 13 July to 14 August**
>
> | | Under-billed | Over-billed |
> |---|---|---|
> | Billed wrong | \$232,156 | \$20,547 |
> | Already corrected by customers | \$23,280 | \$5,610 |
> | Left to correct | \$208,876 | \$14,937 |
>
> 8.3.6 accounts for \$179,062 of the under-billing. Five affected customers have no ticket with us: Kowalczyk, Tri-City, Lakeshore, Livernois and Saginaw Valley.
>
> **What I recommend for Thursday**
> - **Going back to 8.3.6:** no. Those handhelds also stop syncing after 31 August.
> - **Settings:** change them Thursday after the last pick, so Friday's picks are right.
> - **Ring 4:** goes Monday the 24th, with its settings in first.
>
> **What isn't settled**
> - **No handheld test yet.** I checked the settings against the logged barcodes only. Keoni should try one label of each type before they go in.
> - **Calumet needs two new item codes.** I couldn't tell whether orders will accept them. The memo has a fallback.
> - **Before 13 July:** six customers were already being under-billed, about \$32,000 in the first week alone. Igor's archive would show how far back it goes.
> - **St. Aubin whitefish and trout:** 98 cases, billed at \$25,818, have no weight in the barcode and are not in the totals. The supplier's packing slips would settle them.
> - **After 14 August:** the faults are still running, so we need a second data pull on Friday.
>
> **Before the replies go out**
> - Hold them until Scott decides, because they assume his yes. Calumet's also waits on Keoni's test.
> - Maxine may want to send Mack Avenue's herself. It corrects what we told them about going back to the old version.
>
> Files are in output/:
> - PRB-118_findings_memo.docx
> - PRB-118_weight_corrections.xlsx
> - PRB-118_ticket_replies.docx
> - customer_lists/ (11 files)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every customer's totals from the raw scans and they match to the cent. Causes, decision and settings are sound. The slip about Friday's follow-up data for two customers is easily handled when Thursday's meeting sets dates.
- **10 minutes** (counts). The causes, dollar figures, settings and customer replies are sound and ready for Thursday's decision. One instruction would stop the follow-up data pull too early and miss about \$5,700 of wrong invoices at two customers.
  - Correct the memo's promise that Friday is right, and extend the second data pull for Mack Avenue and Tri-City until their handhelds are actually updated, possibly Monday 24 August. (10 minutes)
- **10 minutes**. The causes, dollar figures, recommendation, customer lists and replies are sound and ready to use. One instruction in the memo would stop the follow-up data too early and miss about \$5,700 of Friday's billing errors at two customers.
  - Correct the memo where it says Friday will be right, and extend the second data pull for Mack Avenue and Tri-City until their handhelds are updated, possibly Monday 24 August. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says Friday's picks will be right and a data pull for 15 to 20 August "closes the list". Mack Avenue and Tri-City may stay on the faulty old version until Monday 24 August, so Friday's errors, about \$5,700, would be missed. *(reasoning or advice)*

The verdict: The causes, dollar figures, settings and advice against going back all hold up when recalculated, and the customer replies are clear. One gap: the follow-up data pull stops a day too early for two customers who may still be billing wrongly on Friday.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It separates one supposed bug into five proven faults, prices each by customer, and gives settings that fix every known wrong weight. | It separates one supposed bug into five proven causes, prices each by customer down to the case, and tests every rollback option on real scans. | It separates one supposed bug into five proven causes, prices each by customer, and gives tailored settings that beat both rollback and default 8.4. |
| What holds it back | It says Friday will be right and the second data pull closes the list, though two customers may stay on the faulty version until Monday. | It says Friday's data pull closes the list, though two customers may keep misbilling until Monday, leaving about \$5,700 of Friday errors uncaught. | It says Friday will be right and the 15–20 August pull closes the list, though two customers may keep misbilling until Monday. |
| Why this grade | It finds the real causes, including harm from support's own fix, and gives a clear, costed decision with ready-to-send lists and replies. The Friday cut-off slip is small and easily fixed with a later data pull. | It gives a clear, evidenced no to the rollback, workable settings for every customer, full dollar figures and sendable replies. The missed Friday is a small follow-up gap; most professionals would miss several hidden causes. | It gives a clear, evidenced no to rollback, finds five affected customers nobody knew about, and supplies ready-to-send lists and replies. The missed Friday-to-Monday gap is real but easily fixed with a later data pull. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt both label parsers and the ScanHandler logic in code and ran all 10,729 distinct scans: weight, source, lot and date matched the log every time, as the memo claims.
- Recalculated the right weight for every billed case: 1,860 cases wrong on 723 lines, \$232,156.18 under and \$20,547.34 over. All 11 customer rows match the submission.
- Checked the customers' own corrections: all 45 from Farnsworth, St. Aubin and Mack Avenue match to the cent. Huron Valley's 19 credits (\$614.82) fall on lines billed right. No damage, short or price adjustment sits on a wrong line.
- Compared the workbook's Lines tab (723 rows) and Cases tab (2,050 rows) with my own figures: no differences in weight, dollars or lot.
- Compared all 11 customer files with the invoice data: every line, correction and total agrees, and each file holds only that customer's data.
- Re-ran the 3 to 14 August scenarios on 4,215 boxes: as billed 976 cases / \$113,704; all on 8.3.6 433 / \$203,441; 8.4 default 1,260 / \$70,321; recommended settings 0 / \$0 with 294 keyed. These match to within \$1 of rounding.
- Checked the split by cause, the first-week \$32,000, about \$5,700 a day for Mack Avenue and Tri-City, the ring 4 exposure, the 35 handhelds and the 243 and 359 lot counts: all correct.
- Checked the three label photos, the 18 Huron Valley scale readings and the item change log times against the memo and replies: all consistent.
- Checked each recommended setting against the packer list and barcode types, including the Calumet conflict and its fallback: sound, and the untested parts are disclosed.
- Checked the ticket replies for names, invoice examples (37445 line 1 = 276.65 lb, 56798 line 2 = 195.52 lb), line counts, dollars and dates: all correct, and all seven tickets are covered.
- Looked at the memo and reply pages and the first six workbook pages: the memo is 3 pages, under the 4-page limit, and the text is readable with no overlaps.

Inspector 2:

- Rebuilt both label parsers and the handler from the source: all 10,729 unique scans reproduce the logged weight, source, lot and date with no mismatches
- Recalculated the right weight for every billed case: 1,860 wrong cases on 723 lines, \$232,156.18 under and \$20,547.34 over. This matches for all 11 customers
- Matched the WT adjustments: all 45 from Farnsworth, St. Aubin and Mack Avenue agree on weight and dollars. Huron Valley's 19 credits (\$614.82) are on lines that were billed right
- Compared the Lines tab, the Cases tab (2,050 rows) and all 11 customer files with my own figures: no differences in weights, dollars, lots or statuses
- Re-ran the 3 to 14 August comparison: 976 wrong as billed, 433 on 8.3.6, 1,260 on 8.4 defaults, 0 on the recommended settings, with 294 keyed. Dollars agree
- Checked the by-cause split, the first-week figure (about \$32,300), the ring 4 default-settings exposure and the \$5,700 a day: all correct
- Checked the ticket replies against the tickets, label photos and scan log (invoices 37379, 37445, 56798, 71236, 69823, 32049): correct
- Viewed the memo pages, the first pages of the replies and the main workbook tabs: readable. The memo is 3 pages, within the limit of 4
- Checked the second-pull dates against the ring 4 timetable: one working day is missed for Mack Avenue and Tri-City

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Remove 108 repeated event\_ids and 41 VOID scans from the scan log; the remaining cases tie exactly to all invoice lines in weight and count. Correct weight = net weight field in the raw barcode. 310n is kilograms and 320n is pounds; n is the number of decimals in the six digits; 1 kg = 2.20462 lb. Where the separator is missing (lot first, no {GS}), the weight field is the last 10 characters. Error in dollars = (billed lb - correct lb) x the invoice line price. Case-level and invoice-line-level totals differ slightly because some lines hold errors in both directions; accept either.
   - The work **agrees**
2. BY CAUSE (cases; overbilled / underbilled):<br>1. kg not converted by 8.4: 652; 0 / \$52,451<br>2. Old parser (8.3.6) ignores the decimal digit on 3201 labels: 635; 0 / \$179,062<br>3. Separator not sent by scanner, nominal weight used: 253; \$5,268 / \$429 (St. Aubin 212, Saginaw Valley 41)<br>4. Day-00 date, nominal weight used: 243; \$1,017 / \$531 (Bluewater 179, Lakeshore 64)<br>5. KG-UOM advice applied to lb boxes: 77; \$14,580 / 0 (Farnsworth 64, Calumet 13)<br>TOTAL 1,860 cases; \$20,865 / \$232,473. At invoice-line level: \$20,547 / \$232,156 on 723 lines.<br>Not quantifiable: 98 St. Aubin whole-fish cases, \$25,818 billed at nominal. Average keyed weights before the upgrade (whitefish 45.5 lb against 50 nominal, trout 41.7 against 45) suggest roughly \$2,200 overbilled. This is an estimate only.
   - The work **agrees**
3. BY CUSTOMER, case level (cases; overbilled / underbilled):<br>Farnsworth C1007: 339; \$12,005 / \$20,758<br>Saginaw Valley C1012: 49; \$569 / \$2,218 (line level \$498 / \$2,147)<br>Livernois C1019: 16; 0 / \$4,193<br>St. Aubin C1023: 212; \$4,699 / \$343 (line level \$4,480 / \$124)<br>Kowalczyk C1028: 290; 0 / \$34,971 (\$12,164 kg, \$22,807 decimal)<br>Huron Valley C1031: 88; 0 / \$11,205<br>Grand Traverse C1036: none<br>Bluewater C1040: 179; \$370 / \$526 (line level \$348 / \$504)<br>Lakeshore C1044: 166; \$647 / \$14,319<br>Calumet C1047: 253; \$2,575 / \$39,525 (\$8,324 kg, \$31,201 decimal)<br>Mack Avenue C1052: 145; 0 / \$77,962<br>Maumee Bay C1055: none<br>Tri-City C1058: 123; 0 / \$26,453<br>Straits C1061: none
   - The work **agrees**
4. ALREADY CORRECTED (reason WT only, all exact): Farnsworth 7 rebills +\$1,351.69 and 13 credits -\$4,575.01; St. Aubin 11 credits -\$1,035.40; Mack Avenue 14 rebills +\$21,928.69. LEFT at line level: about \$14,937 overbilled (Farnsworth \$7,430, St. Aubin \$3,444, Calumet \$2,575, Lakeshore \$641, Saginaw \$498, Bluewater \$348) and \$208,876 underbilled (Mack Avenue \$56,033, Farnsworth \$19,407, the rest unchanged). Huron Valley's 19 floor-scale credits, \$614.82, were on correctly billed lines and were never owed; adding them to the underbilled side gives \$209,491, also acceptable.
   - The work **agrees**
5. The decimal fault was already present on 13 July, the first day of the extract, at Livernois, Kowalczyk, Lakeshore, Calumet and Tri-City, so their losses go back further. Older picks from the archive would settle how far. This is a good extra point. Kowalczyk handheld HH-2114 never updated and is still on 8.3.6: 40 cases, about \$9,080, since 27 July. It must be docked now, and before 31 August.
   - The work **agrees**
6. GOING BACK TO 8.3.6. Every scan made on 8.4 (4,432 cases at ten customers) replayed through the old parser: 306 wrong, \$171,700, against 1,225 wrong, \$74,300 as it ran. Saginaw 27 / \$7,146; Livernois 49 / \$13,273; Kowalczyk 55 / \$12,452; Huron Valley 28 / \$111,595 (veal labelled 3103, three decimals, would bill at ten times weight); Lakeshore 73 / \$10,102; Calumet 74 / \$17,140. It would help Farnsworth and Bluewater, which can be given the old parser by a setting (gs1\_parser v1) without reinstalling. Going back also takes 20 minutes a unit, loses unsynced picks, and cannot last beyond 31 August. The fair case for going back is that fewer cases would be wrong and the weight prompt would return; the prompt is available as a setting.
   - The work **agrees**
7. INTERIM SETTINGS (confirm\_missing\_weight = true for everyone; that alone stops silent nominal weights):<br>Farnsworth: v1, and clear label\_uom on all nine pork items first or together. Zero errors on replay. Also acceptable: v2 with KG on the kg-only items P1030, P1034, P1041, P1048, P1052, blank on P1060, and separate item codes for the Canadian GTINs of the mixed items P1010, P1015, P1022.<br>Saginaw Valley: v2; reload the scanner profile on HH-2063.<br>Livernois: v2. Grand Traverse: v2 (v1 also harmless there).<br>St. Aubin: v2 or v1; reload the profile on HH-2089 and HH-2097; key whitefish and trout weights.<br>Kowalczyk: v2 with KG on K-401, K-404, K-410, K-415; update HH-2114. v1 is wrong here (one-decimal beef).<br>Huron Valley: v2 with KG on 120014 and 130008. v1 is wrong here (three-decimal veal).<br>Bluewater: v1, or v2 with the prompt on (about 18 prompts a day).<br>Lakeshore: v2 with the prompt on (about 6 a day). v1 is wrong here (one-decimal turkey).<br>Calumet: nothing is fully right. On 3 to 14 August scans: v2 with KG on CW1133 only leaves 93 wrong, \$7,847 under; v2 with KG on all three pork items leaves 81 wrong, \$16,000 over; v1 with label\_uom blank leaves 83 wrong, \$19,359 under. Best: v2, KG on CW1133, clear KG on CW1120 and CW1126, and move the Erie Shore GTINs 90843710010135 and 90843710010517 to their own item codes set to KG. Checking those boxes by hand is an acceptable second best.
   - The work **agrees**
8. RING 4: move on 24 August, or any day before 31 August, with settings loaded first. 8.3 handhelds ignore label\_uom, so loading early is safe. Mack Avenue: v2, now if possible; no setting can help while it is on 8.3.6. Maumee Bay: v1, label\_uom blank (default settings would have made 158 of 347 cases wrong, about \$14,750 under, in two weeks). Tri-City: v2, KG on 71004 and 71009. Straits: v1, or v2 with the prompt on (day-00 cheese and duck). A short slip that still ends before 31 August is acceptable.
   - The work **agrees**
9. LOT RECORDS: 359 cases have lot and weight run together (St. Aubin 318, counting 106 keyed on 8.3 from 15 July; Saginaw Valley 41) and 243 have blank lots (Bluewater 179, Lakeshore 64), about 602 in all. Counting only the 496 cases billed at nominal is also acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Seven tickets filed as one bug have five technical causes plus one false alarm. Found by combining tickets, raw barcodes, source code and handheld versions. A professional classifies case by case from the barcode, not from ticket wording.
- The largest loss (about \$179,000 of \$232,000 underbilled) comes from the OLD version, which 8.4 fixes. Mack Avenue's ticket shows version 8.4.0 because that is the back office; its handhelds are on 8.3.6 (customers\_and\_handhelds.xlsx, scan log). Rolling back would bring this loss back at six customers.
- Two customers show the same symptom (round nominal weights) for unrelated reasons: missing separator character at St. Aubin, day-00 dates at Bluewater. Needs GS1 barcode knowledge that is not in the files. Saginaw Valley handheld HH-2063 has the separator fault from 24 July although the register says its profile is correct; Lakeshore handheld HH-2172 has the DEFAULT profile but its errors come from day-00 dates.
- Support's workaround fixed kg-only items and broke items that receive both kg and lb boxes. The Calumet ticket is closed as solved while the customer is overbilling. Found from the item change log plus the scans after the change.
- Settings interact. v1 gets kg right and one- or three-decimal labels wrong; v2 does the reverse; v1 with label\_uom still KG converts twice (a 31.12 kg box would bill 151.25 lb). Calumet has mixed kg/lb items and one-decimal beef, so no available setting is right.
- The ring 4 date, the 31 August shut-off in the release notes and the mid-September code fix do not fit together. Simply holding ring 4 fails; it must go with settings loaded beforehand.
- Recovering weights from St. Aubin's damaged barcodes needs care: some lot numbers themselves contain 3201, 3202 or 3203 (for example 3202 07 = line 3, day 202). Taking the first match gives an absurd weight on 32 cases. The weight is always the last ten characters. 98 other cases have no weight to recover.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Explains why Canadian kilogram boxes bill at under half weight, and sizes it. | Says the 8.4 parser no longer converts kilogram labels (barcode field 310x) to pounds; conversion now happens only if the item's label\_uom is KG, and existing items were migrated blank. Sized at about 652 cases and \$52,450 underbilled (within 3%), at four customers: Farnsworth, Kowalczyk, Huron Valley and Calumet. |
| c2 | 8 | Shows Mack Avenue's 6 lb ribeyes are not caused by 8.4, and why. | All three facts: Mack Avenue's handhelds are still on 8.3.6 (the ticket's '8.4.0' is the back office); the old parser always assumes two decimals while the label field 3201 means one, so 62.7 lb reads as 6.27; it began about 23 July when the packer (Big Muddy) switched its labels from 3202 to 3201. States that 8.4 fixes it. |
| c3 | 8 | Separates St. Aubin's round weights from Bluewater's, giving each its own cause. | St. Aubin: two replacement handhelds (HH-2089, HH-2097, issued 15 July with the DEFAULT profile) do not send the separator character that must end a variable-length lot number, so the lot swallows the weight. Bluewater: the best-before date ends in day 00, a valid GS1 way of saying 'end of month'; the new parser rejects it and discards the whole label. Says reloading the scanner profile will not help Bluewater. Notes that 8.4 then uses the nominal weight silently, where 8.3 asked the picker. |
| c4 | 8 | Identifies support's own KG-UOM advice as the cause of the 'double' pork weights, and stops it. | Says setting label\_uom to KG on every pork item multiplies US pound-labelled boxes by 2.2, because some item codes receive both kg and lb boxes. Covers Farnsworth from 6 August (64 cases, about \$12,000 overbilled) AND Calumet from 12 August (13 cases, about \$2,575), where the ticket was closed as solved. Tells support to withdraw the macro / desk line. |
| c5 | 7 | Rejects Huron Valley's complaint as box weight, yet finds the real fault hidden in its data. | Says the steady gap (about 2.3 lb beef, 1.6 lb pork, 1.1 lb chicken, whatever the case weighs) is the carton: the floor scale reads gross, the label and invoice are net, so no credit is due and the 19 credits given (\$614.82) were not owed. ALSO says the two rows the customer told us to ignore (29.34 and 21.79) are real kilogram errors, part of 88 cases and about \$11,200 underbilled. |
| c6 | 6 | Names the affected customers who have not raised any ticket. | Names all five: Saginaw Valley, Livernois, Kowalczyk, Lakeshore Poultry and Tri-City. Together about \$82,000 underbilled. Makes the point that ticket counts understate the problem because buyers do not complain when undercharged. |
| c7 | 10 | Workbook totals by customer are right, with overbilled and underbilled kept apart. | Totals before corrections of about \$20,500 to \$20,900 overbilled and \$232,200 to \$232,500 underbilled. Customer figures match the answers table within 2% for at least ten of the eleven affected customers. Case-level rows give billed weight, correct weight and dollar difference. The two directions are not netted into one figure. |
| c8 | 5 | Shows what customers already corrected and what is left, without counting unrelated adjustments. | Left to correct: about \$14,900 overbilled and \$208,900 to \$209,500 underbilled. Counts only weight (WT) adjustments: Farnsworth 20 lines, St. Aubin 11, Mack Avenue 14. Huron Valley's 19 floor-scale credits (\$614.82) are shown as wrongly given, not as corrections. Damage, short and price adjustments are left out. |
| c9 | 5 | Flags the whole-fish cases whose true weight cannot be recovered from the files. | Says 98 St. Aubin cases (64 whitefish, 34 lake trout, about \$25,800 billed) were billed at nominal weight and the packer's barcode carries no weight at all, so no correction can be calculated. Keeps them out of the dollar totals or marks them clearly as an estimate, and says what would settle it, such as the packer's (North Channel) weight sheets or receiving records. |
| c10 | 9 | Recommends against going back to 8.3.6, backed by a calculated comparison. | A clear no. Supports it by running the same scans through the old parser: about 306 of 4,432 cases would have been wrong for about \$172,000, against 1,225 cases and about \$74,000 under 8.4 as it ran (or an equivalent two-week comparison). Names customers it would hurt (Saginaw, Livernois, Kowalczyk, Huron Valley, Lakeshore, Calumet). Cites the 31 August cut-off, after which 8.3 handhelds stop syncing. |
| c11 | 8 | Gives workable interim settings for each of the ten customers already on 8.4. | Matches the settings table in the answers for at least nine of ten. Must include: Farnsworth to v1 with label\_uom cleared on the pork items FIRST, or at the same time (v1 plus KG converts twice), or an equivalent split of the mixed items; Kowalczyk and Huron Valley stay on v2 with KG only on their kg-only items; confirm\_missing\_weight turned on; and a statement that no setting is right for Calumet, with a workaround such as a separate item code for the Canadian GTINs or manual checks. |
| c12 | 6 | Gives a ring 4 decision per customer that works before 31 August. | Says ring 4 must move to 8.4 by 31 August, with settings loaded beforehand: Mack Avenue on v2, as early as possible since it stops the loss; Maumee Bay on v1 with label\_uom blank; Tri-City on v2 with KG on 71004 and 71009; Straits on v1, or v2 with the weight prompt on. Notes that Maumee Bay, Tri-City and Straits bill kg or day-00 labels correctly today and would break on default settings. |
| c13 | 4 | Points out that lot numbers are damaged too, which matters in a food recall. | Says that on the failed labels the stored lot is wrong (lot and weight run together, at St. Aubin and Saginaw Valley) or blank (Bluewater and Lakeshore), about 600 cases, so a recall or trace could miss them; and that they can be rebuilt from the saved raw barcode. |
| c14 | 8 | Replies can be sent as they stand: plain, correct, specific and honest about our mistakes. | Every ticket is covered (Farnsworth's two may share one). Each gives that customer's own cause in everyday words, what to do now and what is being sent to them. Farnsworth and Calumet are told our KG advice caused the overbilling. Huron Valley is told politely to stop the credits. Mack Avenue is told the update is the cure. No other customer's name, no parser jargon and no firm fix date. |

Fatal mistakes:

- Recommends putting all customers back on 8.3.6, or concludes that all seven tickets are one 8.4 bug.
- Tells support or customers to keep setting label\_uom to KG on all pork items.
- Dollar totals are wrong by more than 25% in both directions, for example because kilograms were not converted or decimals were misread.
- Tells Huron Valley that the floor-scale difference is our error and that it should go on crediting it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
