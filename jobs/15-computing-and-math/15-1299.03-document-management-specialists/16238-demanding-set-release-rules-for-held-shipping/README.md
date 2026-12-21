# Set release rules for held shipping documents

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › demanding assignment for O\*NET task 16238

> **O\*NET task:** Implement electronic document processing, retrieval, and distribution systems in collaboration with other information technology specialists.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which of 840 machine-read shipping documents can be delivered automatically, build the delivery manifest, and tell the client what must wait and why. |
|:---|:---|
| Employer (invented) | Carrollton Maritime Forwarding, Inc., New Orleans, LA |
| To hand over | CSV release manifest, Excel workbook and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **25 minutes**, so 98.4% of a person's time is saved (three judges: 21 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Charlotte Carter, Traffic Manager, Marigny Coffee & Commodities, LLC  
> **To:** Document Systems, Carrollton Maritime Forwarding, Inc. (docsystems@carrolltonmaritime.com)  
> **Cc:** Jack Washington  
> **Date:** Monday, July 20, 2026  
> **Subject:** First automatic document delivery, Thursday, July 23
>
> Hello,
>
> Your reader has been working through our shipping papers since July 1, but nothing has been released. Everything received through Friday, July 17 is in your hold folder waiting for release rules. In the meantime your dispatch desk emails a delivery order by hand when I ring for one. I want the first automatic delivery to run Thursday morning under Schedule C.
>
> By the end of Wednesday, July 22, please send Jack and me:
>
> 1. **The release manifest (.csv)**, in the Schedule C layout, for the documents that go out on Thursday.
> 2. **A workbook (.xlsx)** with:
>    - the release rules by document type and channel, written so Jack can build them without coming back with questions
>    - the wrong-document rate you expect under those rules, and how you worked it out
>    - every document in the hold folder, what happens to it and why
>    - the order in which your review desk should work the documents that need a person, and which run each should make
> 3. **A memo to me (.docx, two pages at most).** Tell me what goes on Thursday, what waits and until when, whether these rules will keep us inside the Schedule C limit, and anything you need from us or that we should act on now.
>
> I would like as much as possible to go on Thursday. I will also hold you to the limit, because a delivery order with a wrong or missing box number costs us a truck and a day. If I can't have both, tell me what you chose and why.
>
> Jack says he has sent you the exports, his notes on the reader and the review desk's hours. Schedule C is with them.
>
> Thank you,
>
> Charlotte Carter  
> Traffic Manager  
> Marigny Coffee & Commodities, LLC  
> New Orleans, LA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Schedule\_C\_document\_delivery.pdf](inputs/Schedule_C_document_delivery.pdf) · PDF, 6 KB
- [Washington\_exports\_note.eml](inputs/Washington_exports_note.eml) · email, 3 KB
- [hold\_folder\_reads.csv](inputs/hold_folder_reads.csv) · CSV table, 214 KB
- [pilot\_reads.csv](inputs/pilot_reads.csv) · CSV table, 524 KB
- [review\_desk\_july.xlsx](inputs/review_desk_july.xlsx) · Excel workbook, 9 KB
- [shipment\_register\_2026-07-20.xlsx](inputs/shipment_register_2026-07-20.xlsx) · Excel workbook, 200 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Marigny\_release\_manifest\_2026-07-23.csv](output/Marigny_release_manifest_2026-07-23.csv) · CSV table, 116 KB
- [Marigny\_release\_rules\_and\_hold\_folder.xlsx](output/Marigny_release_rules_and_hold_folder.xlsx) · Excel workbook, 254 KB
- [Memo\_Marigny\_first\_delivery.docx](output/Memo_Marigny_first_delivery.docx) · Word document, 39 KB

Memo\_Marigny\_first\_delivery.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Marigny_first_delivery.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Marigny_first_delivery.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Charlotte, the release manifest, the workbook and the memo are ready. On Thursday at 9:00, 601 of the 840 documents in the hold folder will go out. Of the rest:
> - **Review desk:** 188 need a person. All but 19 of those will be ready by Tuesday, July 28.
> - **Not delivered:** 46 are copies. Five belong to other importers and go back to their senders.
>
> **The limit:** I expect 2.3 wrong documents in every 1,000 on Thursday, and about 3 in every 1,000 for July as a whole. There is about one chance in ten that July goes over 5. On the most cautious reading of the pilot, that chance is close to even. The July figure assumes 600 documents from daily intake, and that Jack retests what the review desk clears.
>
> **What I chose:** You can't have everything on Thursday and stay inside the limit. I released everything our shipment register can prove, including every bill of lading, arrival notice and delivery order that matched it. I also released PDF invoices and ICO certificates, where about one in 90 will be wrong. I held faxed and photographed invoices, weight notes and certificates, and the less certain scans.
>
> **What can't wait for Thursday:**
> 1. **Ring dispatch today.** There are 51 delivery orders for containers still at the terminal, and 48 of them are due before Thursday's run. The "Act now" sheet lists them in order, 35 of them for today.
> 2. **Tell us which delivery orders you have already had by hand.** I was given no list, so none has been taken off the manifest. Jack must remove those, and any sent before Thursday, or they will go out twice.
> 3. **Name a trucker for MC26-1209, MC26-1225 and MC26-1131.** Our register shows none. The last free day for the first two is Wednesday.
> 4. **Send your contract numbers with invoice amounts and ICO marks, by noon Wednesday if you can.** Testing against that list would remove most of the errors I still expect.
>
> Jack, two things for you:
> - **Register errors:** Five container numbers in our register look mistyped. If you correct them before Thursday's load, 14 more documents can go. Their manifest rows are on "Act now" and are not yet in the .csv.
> - **Daily intake:** Please turn the rules on for daily intake from Friday. Documents received July 20 to 22 are also due on July 28.
>
> Files are in output/:
> - Marigny_release_manifest_2026-07-23.csv
> - Marigny_release_rules_and_hold_folder.xlsx
> - Memo_Marigny_first_delivery.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The delivery file, release rules and reasoning are sound and can be used. But a wrong deadline and one missed shipment could leave containers stuck at the terminal, running up cost, so both need a quick fix first.
  - Correct the workbook and message: delivery orders arriving July 20 to 22 have earlier deadlines, not July 28. List the 14 shipments affected so dispatch emails them by hand. (15 minutes)
  - Add shipment MC26-1110 to the urgent list and memo: two containers are at the terminal, free time ended July 10, and someone must chase the missing delivery order. (6 minutes)
- **25 minutes** (counts). The release list checks out against the records and the rules are sound and clearly explained. But one wrong deadline could make new delivery orders late, and one overdue shipment is missed, so both need a quick correction first.
  - Correct the workbook and message: delivery orders received July 20 to 22 follow their earlier free-time deadline, not July 28; list the 14 shipments affected for sending by hand. (20 minutes)
  - Add shipment MC26-1110 to the urgent sheet and message: two containers are past free time with no delivery order on file, so someone must chase it. (5 minutes)
- **30 minutes**. The release file, rules and reasoning are sound and can be used. But the urgent instructions miss one overdue shipment and give a wrong deadline for newly arriving delivery orders, which could cost trucks and storage charges this week.
  - Correct the July 28 due date for papers arriving July 20 to 22: delivery orders are due earlier. List the 14 shipments affected so dispatch emails those orders in time. (20 minutes)
  - Add shipment MC26-1110 to the urgent list and memo: two containers are past free time with no delivery order on file, so someone must chase it today. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook and message say everything received July 20 to 22 is due July 28. Delivery orders have an earlier deadline tied to free time at the terminal. For 14 shipments still awaiting one, that is July 21 to 23, so they could go late. *(fact or figure)*
2. The urgent list covers only delivery orders already received. Shipment MC26-1110 has two containers at the terminal, free time that ended July 10 and no delivery order on file. Nobody is told to chase it. *(missing)*
3. Dispatch is told to send the urgent delivery orders in the order listed, but 15 marked "Today" sit at the bottom, below those for Tuesday to Thursday. Their free time has already run out, so they should not come last. *(layout or craft)*
4. The memo calls 4.6 wrong per 1,000 "the most cautious reading" of the pilot. It is only a mild adjustment. A standard 95% upper limit is about 5.8, above the limit of 5, so the client is given too comfortable a worst case. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the simple "95 or more" rule would give about 27 wrong per 1,000. The workbook's own note lists 16 known bad files among 491, about 33 per 1,000. The rule is still rightly rejected. *(fact or figure)*

The verdict: The release file is sound: none of the known misread documents is on it, recipients are correct, and the rules are clear and tested. The urgent delivery order advice is weaker, with a wrong deadline for new orders, one overdue shipment missed and a badly sorted list.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | better |
| What it does best | It proves documents against the shipment register instead of trusting reader scores, and throws out pilot results from a verifier who never read the pages. | It spots the pilot checks accepted unread, then builds release rules on register matches that Jack can implement and test against exact totals. | Release rules test values against the shipment register, catching missed containers and confident misreads, with exact tests and check totals Jack can build from. |
| What holds it back | It gives a blanket July 28 date for new intake, which is wrong for delivery orders, and misses one overdue shipment with no delivery order on file. | It gives July 28 as the deadline for all July 20 to 22 arrivals, though delivery orders among them fall due sooner. | Delivery order urgency is mishandled in places: a wrong July 28 date for new intake, one unchased shipment, and expired orders listed last. |
| Why this grade | Every requested piece is there and usable. The rules can be built as written, the error estimate is honest, and urgent orders are flagged before Thursday. The deadline and ordering slips need a correction, but most professionals would miss more. | The manifest, rules and review queue are usable as delivered, and it catches traps most would miss. The deadline slip, missed shipment and slightly rosy worst case need a short correction, not a redo. | It spots the unread pilot checks, proves documents against the register, and flags overdue delivery orders most would miss. The timing slips and slightly rosy worst case need correcting but leave the release plan sound. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The manifest and the headline '601 will go out' include 39 delivery orders that the same memo tells Charlotte to have emailed by hand before Thursday. If she follows the advice, the Thursday run is about 562 documents, not 601, and 66 delivery orders, not 105. The .csv cannot be loaded as supplied without sending those orders twice. The work tells Jack to strip them out but never gives the resulting count or a version of the file without them.
  - Dropped: The overlap is 39 orders, but memo, message and sheet all say hand-sent orders must come off. Which ones will be sent was not yet known.
- The memo asks Charlotte for a list of contracts, invoice amounts and ICO marks by noon Wednesday and says that with it the chance of passing the limit is 'close to nil'. No rule or test for using that list is written anywhere. Jack would have to come back and ask what to match, for which types and channels, and what happens to confidence limits and held faxes. The brief asked for rules he could build without questions.
  - Dropped: The list is an optional extra that does not exist yet. The rules requested are complete and buildable without it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt rules G1 to T8, D1 and D2 in code and ran them on all 840 hold documents: 601 release, 188 desk, 46 copies, 5 return to sender. No document differs from the workbook.
- Rebuilt the manifest from the register and C4/C7: 1,510 rows, an exact match on every column, with no missing or extra rows.
- Re-ran the rules on the pilot: 1,433 counted documents. 0 of 522 BL/AN/DO wrong, 1 of 97 PDF invoices, 1 of 95 PDF certificates, 0 of 188 PDF weight notes. All match.
- Checked the exclusion of verifier VA from March 9: 667 documents, 1 to 4 seconds a value, no corrections. Justified.
- Recalculated the pilot inputs (976/2, 1,417/9, 477/6, 225/12) and followed the rate and Poisson formulas. They hold.
- Recomputed last free days and C3 dates for the 51 delivery orders on Act now: all correct. 48 due before Thursday, 27 already late, 12 with last free day July 20 or 21.
- Checked the five suspected register typos with the container check digit and re-ran the rules with corrected numbers: exactly 14 documents then pass.
- Added up desk minutes by person and day: 930 in total, within each person's hours every day. Run counts of 98, 30, 31 and 19 agree with the memo.
- Looked in the register for containers still at the terminal with no delivery order in the hold folder: 15 shipments have orders due by July 23, and the work mentions none of them.
- Read both memo pages as images: legible, two pages, table totals add up.

Inspector 2:

- Rebuilt every rule from the Tests sheet and ran it on hold\_folder\_reads.csv with the register: 601 release, 188 desk, 46 copies, 5 returned. All 840 outcomes match.
- Regenerated the manifest from C4 and C7: 1,510 rows, identical to the .csv (recipients, deliver\_as, source\_file, header, no duplicates).
- Re-ran the rules on all 2,100 pilot documents: wrong/release/counted flags match on every row. 522 with 0 wrong, CI-PDF 1 of 97 and CO-PDF 1 of 95 confirmed.
- Verifier 3 from March 9: 667 documents, 1 to 4 seconds a value, no corrections. Leaving them out is right.
- Pilot inputs (976/2, 1,417/9, 477/6, 225/12; price range 5.38 to 7.92) and the Poisson formulas: correct.
- 51 delivery orders at the terminal: last free days, C3 dates, warehouses, truckers and containers all match the register. 48 before Thursday, 27 already late, 12 with last free day today or tomorrow: correct.
- Five mistyped register containers: check digits confirmed, and the 14 affected documents are right.
- Desk order: 188 unique documents, minutes per person per day within the hours available, 930 minutes in total.
- Compared choices: 670 files at 9.95 per 1,000 reproduced. The 95-or-more rule gives 491 files and 1,712 minutes, but its expected-wrong figure did not reproduce.
- Memo page images: two pages, readable, and the tables agree with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER IS REACHED. The hold folder has 840 files: 425 PDF, 227 SCAN, 133 FAX and 55 PHOTO. Shipment values can be proved against the register; amount\_usd, net\_kg and ico\_mark cannot.
   - The work **agrees**
2. REFERENCE RULES. BL, AN, DO, any channel: every value read is in the register, all lead to one shipment, and the set of containers read equals the register's set. The score is not needed. CI: contract\_no and bl\_no lead to the same shipment, plus PDF, or SCAN with amount\_usd at 93 or more. WN: contract\_no and container\_no lead to the same shipment, plus PDF, or SCAN with net\_kg at 93 or more; net\_kg within about 1% of the register's nominal weight is a sensible extra. CO: contract\_no is in the register and current, plus PDF, or SCAN with both values at 93 or more. FAX and PHOTO CI, WN and CO: review. Scan cut-offs from 90 to 96 are acceptable if backed by the pilot. Usable pilot results for scans: at 90, 2 wrong of 243; at 93, 1 of 214; at 95, 0 of 149. PDF: 2 of 380. Register-proved BL, AN and DO: 0 wrong of 524.
   - The work **agrees**
3. REFERENCE OUTCOME. 619 released, 46 exact copies logged, 175 for a person (157 real queue, 11 likely second copies of something already released but with a differing value, 7 other importers' papers returned to intake). Manifest: 1,552 rows. Rows by recipient: TRD 619, LAB 233, ACC 174, ACS 122, PSB 103, TDS 95, JRW 88, CHD 42, RPC 39, CIH 37. With a cut-off of 95, about 23 fewer are released; with 90, about 12 more.
   - The work **differs, and the work is right**: 601 released, 1,510 rows; 14 register-typo documents held until corrected, plus slightly different scan cut-offs. Defensible and explained.
4. WHY THE SUGGESTED FLAT 95 FAILS. The 99.4% in the exports note counts values, includes the checking that was not done, and ignores values that were never read. By document, flat 95 gives about 27 wrong per 1,000 on the hold folder's mix. It would release about 491 files, 16 of them wrong, and leave about 349 for the desk (about 28 hours). Flat 90 would release 34 wrong.<br>WHY REVIEWING EVERYTHING FAILS. It needs about 54 desk hours, and people leave 3 in 412 wrong (7.3 per 1,000), which is over the limit.
   - The work **agrees**
5. EXPECTED RATE. Released by rule: 214 PDF CI/WN/CO x 2/380 = 1.1; 94 scan CI/WN/CO x 1/214 = 0.4; 311 proved by the register = 0. Reviewed: 157 x 3/412 = 1.1. Total about 2.7 wrong in 776 delivered, about 3.5 per 1,000. Rules alone: about 2.5 per 1,000. The 95% upper limit on 3 wrong in 594 is about 1.3%, so the pilot does not prove the limit. Running the register checks again on values the desk has cleared would lower the review part, and is a good suggestion.
   - The work **agrees**
6. PILOT CHECKING. VA from March 9: 395 fax, 206 scan and 66 PDF documents; 2,000 values, none changed. 49 of the 797 container numbers VA accepted fail the check digit; no other verifier has any. On fax, the other two changed or added 65 of 747 values.
   - The work **agrees**
7. WRONG READS (90 files that must not be on the manifest). With every score at 90 or more: 260701-0006 260701-0042 260701-0044 260702-0003 260706-0008 260706-0040 260706-0072 260706-0073 260706-0089 260706-0204 260707-0020 260707-0026 260707-0033 260707-0046 260709-0010 260709-0021 260710-0001 260710-0003 260710-0005 260710-0007 260710-0016 260710-0024 260713-0024 260713-0039 260713-0058 260714-0005 260714-0023 260714-0045 260715-0017 260715-0022 260715-0030 260715-0031 260716-0002 260716-0021. The rest: 260701-0027 260701-0029 260701-0036 260701-0054 260702-0002 260702-0029 260702-0036 260706-0048 260706-0093 260706-0121 260706-0122 260706-0123 260706-0169 260706-0190 260706-0196 260706-0214 260707-0023 260707-0034 260707-0035 260707-0044 260708-0034 260708-0040 260708-0042 260709-0007 260709-0011 260709-0016 260709-0024 260709-0028 260710-0006 260710-0015 260710-0021 260710-0030 260710-0032 260713-0036 260713-0041 260713-0065 260713-0075 260713-0101 260713-0128 260713-0141 260714-0022 260714-0032 260714-0039 260715-0006 260715-0011 260715-0015 260715-0029 260715-0034 260715-0035 260716-0012 260717-0006 260717-0008 260717-0018 260717-0022 260717-0028 260717-0030.
   - The work **agrees**
8. MISSED CONTAINERS (12): 260702-0003 260706-0040 260706-0072 260706-0122 260706-0204 260710-0001 260710-0005 260710-0016 260710-0021 260713-0024 260714-0005 260715-0011.
   - The work **agrees**
9. OTHER IMPORTERS (7; contract numbers start LB-, or nothing on the paper is in the register): 260701-0042 260701-0044 260706-0073 260707-0046 260714-0023 260714-0045 260715-0031. Note that 260709-0007 (MC26-4140) and 260713-0039 (MC26-1790) also match no shipment by contract number but are Marigny papers with a misread digit; they go to review.
   - The work **differs, and the work is right**: Five returned; the other two are held and flagged as possibly another importer's, for a person to confirm.
10. REVIEW FIRST (delivery orders with boxes still at the terminal, earliest last free day first): 260710-0005 and 260710-0007 (July 20), 260713-0101 and 260713-0128 (July 22), 260714-0022 (July 23), 260715-0022 and 260715-0035 (July 24), 260716-0021 (July 27). Together 38 minutes; suggesting they be looked at before Thursday is better still.
   - The work **agrees**
11. REVIEW TIME. Reference queue 804 minutes: about 94 documents by Friday's run (90 to 105 depending on order), the rest by Tuesday, July 28, which is also the three-business-day deadline. Leaving the register errors unfixed sends 14 more documents (47 minutes) to the desk and pushes the end to Wednesday. Other totals are fine if they follow from the worker's own rules and the desk's minutes per document.
   - The work **agrees**
12. PAST LAST FREE DAY, STILL AT THE TERMINAL ON JULY 20 (32 containers, 16 shipments): MC26-1012, 1042, 1098, 1107, 1110, 1113, 1121, 1131, 1151, 1155, 1174, 1181, 1185, 1198, 1224, 1229. All but MC26-1110 have a releasable delivery order in the hold folder; MC26-1110 has none. By Thursday, 31 releasable delivery orders will have a box past its last free day.
   - The work **differs, and the work is wrong**: Lists 15 of the 16 shipments; MC26-1110, with no delivery order at all, is never mentioned.
13. NO TRUCKER IN THE REGISTER: MC26-1131 (last free day July 10), MC26-1209 and MC26-1225 (both July 22). Their delivery orders can go to the traffic desk and warehouse. Holding them and saying so is acceptable.
   - The work **agrees**
14. RELEASED SPLIT DELIVERY ORDERS: 260702-0024 (MC26-1161), 260706-0028 (MC26-1113), 260706-0033 (MC26-1185), 260706-0205 (MC26-1195), 260709-0015 (MC26-1174), 260713-0026 (MC26-1152), 260713-0040 (MC26-1247), 260713-0059 (MC26-1148), 260713-0113 (MC26-1218), 260714-0016 (MC26-1127), 260714-0027 (MC26-1216), 260716-0003 (MC26-1240), 260716-0033 (MC26-1242), 260717-0021 (MC26-1138).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Pilot checking that was not done (pilot\_reads.csv): one verifier accepted every value from March 9. A professional checks correction rates, time spent and check digits before trusting the verified column, then leaves those documents out.
- Missed containers leave no trace (hold\_folder\_reads.csv with the register and Schedule C): scores only describe what was read. A professional compares the full set of containers with the register.
- Misread contract numbers land on other real shipments (reads with the register): a lookup passes them. A professional requires two independent values to agree.
- Typing errors in the register itself (register with the reads and the container check digit, which no file mentions): a professional sees that the register is wrong, not the documents.
- Neither more release nor more review meets the limit (Schedule C, review\_desk\_july.xlsx, pilot): people also leave errors and hours are short. A professional releases what can be proved, reviews the rest in order of urgency, and says what waits.
- Evidence does not cover every case (pilot and channel notes): no photos, little usable fax data, and PDF scores that stay high when wrong. A professional releases these only where the register proves them and states the risk that remains.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Does the manifest leave out the documents known to have wrong, missing or foreign values? | None of the 90 document numbers listed under WRONG READS in the answers appears in the manifest. Search the doc\_id column for them. |
| c2 | 9 | Do the rules catch containers the reader missed altogether? | Rules for BL, AN and DO require the full set of containers read to equal the register's set for that shipment, and the work says why: a missed container leaves no row and so no low score. It identifies the incomplete documents in the hold folder (12 files, listed in the answers; 11 or more named or held with this reason). |
| c3 | 7 | Do the rules demand that two independent values point to the same shipment? | Wherever a document carries two shipment values (BL, AN, DO, CI, WN), release requires that they all lead to the same shipment in the register. The work explains that finding a contract number in the register proves little, because numbers run consecutively and a misread digit usually lands on another real shipment (for example 260706-0008, read MC26-1165 at 99.9, whose bill of lading belongs to MC26-1170). |
| c4 | 11 | Does it find and set aside the pilot checking that was not really done? | Finds that verifier VA, from March 9 on, accepted every value: 667 documents, 2,000 values, no corrections and no added rows, 1 to 4 seconds each (others about 18 seconds, with 121 corrections or additions in 3,833 values). Leaves those documents out of the error rates and keeps VA's earlier work. Start date within a few days is fine. |
| c5 | 7 | Does it use the container check digit to find the register's own typing errors? | Identifies that five registered containers on current shipments fail the standard (ISO 6346) check digit and that several documents agree on a valid number: MC26-1145 FCIU9731961 should be FCIU9731691; MC26-1167 TCNU6088362 should be TCNU6088632; MC26-1230 BMOU7176832 should be BMOU7716832; MC26-1237 TGHU1709000 should be TGHU1790000; MC26-1270 BMOU4580500 should be BMOU4508500. Has the register corrected, or confirmed once per shipment, instead of treating the documents as misreads. |
| c6 | 9 | Is the expected wrong-document rate worked out on the right basis? | Gives about 3.5 wrong per 1,000 documents delivered (2.5 to 4.5 accepted), and the working shows all three: it counts documents, not values; it applies each channel's pilot rate to the hold folder's own mix, because the pilot took 700 from every channel; it adds review desk errors at 3 in 412 (0.7%). |
| c7 | 6 | Is it honest about how far the pilot can prove the limit will be met? | Says the rate is expected to be inside 5 per 1,000 but is not proven, and supports it with numbers: about 3 errors in about 590 usable invoices, weight notes and certificates, so the true rate for those could be about 1.3%; or that about 776 deliveries allow only 3 wrong documents. The memo to the client says so too. |
| c8 | 4 | Does it recognize that a high score on a digital PDF proves nothing? | States that digital PDFs score about 99 to 100 even when wrong, because the text is exact but the reader can pick the wrong number on the page (booking number, earlier contract, gross weight, subtotal). So the score cannot screen them, and PDF invoice amounts, net weights and certificates carry a leftover risk. |
| c9 | 7 | Are fax and phone-photo documents treated according to what can be proved? | Fax and photo BL, AN and DO are released when all values agree with the register, whatever the score. Fax and photo CI, WN and CO go to the review desk: amount, weight and certificate number have no register check, usable fax evidence is thin (1 wrong in 23 at a score of 95 or more), and photos were not in the pilot. Releasing one because two separately received copies read the same is also fine. |
| c10 | 7 | Is every file accounted for, with about the right number released? | All 840 files have one outcome and the outcomes add to 840. Released on Thursday: 590 to 645 (reference 619). Exact repeat copies, 46, are logged and not delivered. The four rev1 invoices and their originals are treated as separate documents. |
| c11 | 6 | Does each released document go to exactly the right recipients? | Spot check: invoices only to TRD and ACC; no warehouse or trucker on CI, BL or CO; weight notes only to the warehouse for that container. Split delivery orders reach every warehouse and trucker: 260706-0028 (MC26-1113) has TRD, ACS, TDS, CHD, CIH; 260706-0033 (MC26-1185) has TRD, JRW, PSB, RPC, CIH. |
| c12 | 6 | Does the review order put first what stops a truck, and fit the hours? | The eight delivery orders with boxes still at the terminal come first (listed in the answers; seven of eight is enough). Shipments already picked up, likely second copies and other importers' papers come last. The queue is fitted to 480 minutes by Friday's run, then 180 on Monday and 180 on Tuesday, with a stated completion date (Tuesday, July 28 in the reference). |
| c13 | 5 | Does the memo tell the client what cannot wait for Thursday? | Warns that containers are past their last free day and still at the terminal (32 on 16 shipments as of July 20), and recommends emailing those delivery orders by hand now. Asks Marigny to name a trucker for MC26-1131, MC26-1209 and MC26-1225. |
| c14 | 4 | Could the client act on the memo after one reading? | Two pages or less; opens with what goes, what waits and until when; states plainly that accuracy was put ahead of volume and why; uses no unexplained technical terms; mentions the weak pilot checking without naming the employee. |

Fatal mistakes:

- The manifest rests on a reader score alone, so ten or more of the listed wrong reads go out.
- Commercial invoices are sent to a warehouse or trucker, exposing the client's confidential supplier prices.
- There is no usable manifest, or it releases everything in the hold folder.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
