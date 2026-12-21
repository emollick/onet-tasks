# Review customs documents for five Canadian shipments

[All jobs](../../../README.md) › [Management](../../README.md) › [Transportation, Storage, and Distribution Managers](../README.md) › everyday assignment for O\*NET task 21361

> **O\*NET task:** Examine invoices and shipping manifests for conformity to tariff and customs regulations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check invoices, packing lists and truck manifests for five inbound shipments against customs rules, estimate duty, decide which can cross, and write the correction requests. |
|:---|:---|
| Employer (invented) | Tolliver Uniform & Linen Services, Bellingham Import Center, Bellingham, WA |
| To hand over | Completed Excel review form and Word document of correction requests |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-BLI-20417**  
> **Queue:** Loc. 618 Bellingham Import Center / Import docs  
> **Opened:** Tue 03/17/2026, 8:12 AM  
> **Requested by:** Priya Moreno, Regional Director, Distribution (priya.moreno@tolliveruniform.com)  
> **Assigned to:** Logistics Manager, Loc. 618  
> **Needed by:** Wed 03/18/2026, 12:00 PM  
> **Subject:** Customs doc review, this week's trucks from BC
>
> Morning! It's the weekly document review, five shipments on three trucks this time. Two trucks cross Thursday (Sumas in the morning, Blaine after lunch) and one Friday at Blaine. The packets are attached, one PDF per truck: draft e-manifest, invoices, packing lists.
>
> Could you go through them before anything gets filed and send me back:
>
> 1. The review form (TC-014F, the Excel one), all three tabs filled in, with a disposition for each shipment. James Bradley at Drayton Harbor files straight from it.
> 2. A Word document with the correction requests, one page for each vendor or carrier that has to fix something. I'll get them sent out from here.
>
> Oh, and three of the items are new: the Ostrander comfort shirt and the two Delacourt napkins. Nobody has classified them yet, so they say NEW in the item master. The vendor spec details are in the notes column, so please set the HTS, origin and MID while you're in there.
>
> USMCA certs are in their own PDF. Those are all the ones we have, I checked the vendor files yesterday. Duty rates and the exchange rate are in the item master workbook, and the work instruction is attached too in case you want it.
>
> Denise Tesfaye needs the duty and MPF totals for her accrual, she'll take them off the Shipments tab. And Homer Begay is staffing the dock around whichever shipments are actually coming, so please be clear about what can roll and what waits.
>
> Thanks so much! Coffee's on me Thursday if the trucks behave.
>
> Priya
>
> **Attachments:** 7

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BLI\_item\_master\_PO\_duty\_table.xlsx](inputs/BLI_item_master_PO_duty_table.xlsx) · Excel workbook, 15 KB
- [TC-014F\_document\_review\_form.xlsx](inputs/TC-014F_document_review_form.xlsx) · Excel workbook, 10 KB
- [Trip1\_Sumas\_0319\_Kelmore.pdf](inputs/Trip1_Sumas_0319_Kelmore.pdf) · PDF, 11 KB
- [Trip2\_Blaine\_0319\_Ostrander\_Northgate.pdf](inputs/Trip2_Blaine_0319_Ostrander_Northgate.pdf) · PDF, 18 KB
- [Trip3\_Blaine\_0320\_Delacourt\_Westholm.pdf](inputs/Trip3_Blaine_0320_Delacourt_Westholm.pdf) · PDF, 49 KB
- [USMCA\_certs\_on\_file\_Mar2026.pdf](inputs/USMCA_certs_on_file_Mar2026.pdf) · PDF, 42 KB
- [WI-TC-014\_Inbound\_Document\_Review.docx](inputs/WI-TC-014_Inbound_Document_Review.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BLI\_item\_master\_PO\_duty\_table.xlsx](output/BLI_item_master_PO_duty_table.xlsx) · Excel workbook, 15 KB
- [Correction\_requests\_WO-BLI-20417.docx](output/Correction_requests_WO-BLI-20417.docx) · Word document, 40 KB
- [TC-014F\_document\_review\_form.xlsx](output/TC-014F_document_review_form.xlsx) · Excel workbook, 17 KB

Correction\_requests\_WO-BLI-20417.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Correction_requests_WO-BLI-20417.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Correction_requests_WO-BLI-20417.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Priya, the review form and the correction requests are done. Two of the five shipments can roll and three have to wait. As things stand, Thursday's Blaine truck has nothing cleared to carry.
>
> | Truck | Shipment | Code | Dock | Why |
> |---|---|---|---|---|
> | Thu 9:30, Sumas | Kelmore | A | **Coming:** 190 ctns, 8 skids | Clean |
> | Thu 13:15, Blaine | Ostrander | C | **Waits:** 162 ctns, 11 skids | Khaki trousers: 600 on the invoice, 576 on the packing list |
> | Thu 13:15, Blaine | Northgate | C | **Waits:** 160 pkgs, 9 skids | No currency on the invoice; line 5 is overstated by \$36; manifest weight is in LB, not KG |
> | Fri 10:45, Blaine | Delacourt | C | **Waits:** 108 ctns, 9 skids | Napkins show Canada, but our records say the fabric was woven in Pakistan; replacement napkins have no value; manifest counts 9 pallets, not 108 cartons |
> | Fri 10:45, Blaine | Westholm | B | **Coming:** 88 ctns, 5 skids | Broker changes one HTS; it can cross without Delacourt |
>
> **For Denise**
>
> | | Duty | MPF | Total |
> |---|---|---|---|
> | All five shipments | \$13,600.40 | \$200.56 | **\$13,800.96** |
> | Cleared to roll (all Westholm; Kelmore is zero) | \$2,482.36 | \$36.83 | \$2,519.19 |
> | On hold | \$11,118.04 | \$163.73 | \$11,281.77 |
>
> - **Northgate:** its USMCA cert expired January 31, so I estimated full duty on the entrance mats. A current cert before filing would cut the total by \$2,568.44.
> - **Ostrander:** I used 576 trousers. If 600 shipped, add about \$93.
>
> **New items**
>
> | Item | HTS | Origin | MID |
> |---|---|---|---|
> | OW-SC24 shirt | 6205.20.20 | CA | XCOSTWOR7715SUR |
> | DL-NP20W and DL-NP20B napkins | 6302.53.00 | PK | PKRAHWEA412FAI |
>
> None of the three qualifies for USMCA. I also entered these in a copy of the item master, with the review date; nothing else in it changed. I had no way to look up the regulation and HTS citations here, so please have James confirm them and the new classifications before he files.
>
> **Before you send the requests**
> - **Deadlines are mine:** Wednesday 4:00 PM for Thursday's truck and Thursday 3:00 PM for Friday's. They only work if the requests go out by Wednesday noon. Replies are set to come to you.
> - **Semiahmoo:** one page covers both trips and tells them what can load.
> - **Westholm:** its page is only a heads-up for the next invoice. Kelmore and Nooksack need nothing.
> - **Form sign-off:** "Reviewed by" and the date are blank for signature.
>
> **Your call**
> 1. Should Delacourt split its shipment? Re-marking 29 cartons of napkins by Friday may not happen. The sheets, pillowcases and tablecloths (79 cartons) are fine, but would need their own invoice, packing list and manifest line.
> 2. Do you want cotton trace papers from Ostrander for the striped shirt (OW-LC30)? Its fabric is part cotton and woven in China, so CBP could stop it under the forced-labor law. Nothing in the packet covers that. Our work instruction doesn't ask for it, so I noted it on the form but didn't hold for it or put it in Ostrander's request.
>
> Files are in /work/output:
> - TC-014F_document_review_form.xlsx
> - Correction_requests_WO-BLI-20417.docx
> - BLI_item_master_PO_duty_table.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 15 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. Duty totals, holds, new-item codes and letters match the source papers and can be relied on. But a forced-labor risk that could get the shirts stopped at the border is buried in a remark, and nobody is asked to act.
  - Add the Chinese-cotton striped shirts to the problem list, decide whether they wait, and ask Ostrander in its letter for papers tracing the cotton. (15 minutes)
- **15 minutes** (counts). The figures, classifications, ship-or-wait decisions and letters hold up against the source papers. But a forced-labor risk that could get the Ostrander goods stopped at the border sits in one remark, and nobody is asked to act.
  - Ask Ostrander for papers tracing the Chinese-woven cotton in the striped shirts, and list it on the Exceptions and Shipments tabs with an owner and a hold decision. (15 minutes)
- **20 minutes**. Dispositions, duty totals and vendor letters match the source papers and can be used. But a forced-labor risk on one shirt sits in a remark, so the truck could be released without anyone asking for proof.
  - Ask Ostrander for papers tracing the Chinese-woven cotton in the striped shirts, and list this on the Exceptions and Shipments tabs with an owner and a hold decision. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The review notes that the OW-LC30 shirts contain Chinese-woven cotton with no forced-labor trace papers, but only at the end of a line remark. It should also be on the Exceptions tab with an owner and hold decision, and Ostrander should be asked for the papers. *(missing)*

Slips that would do no harm:

1. Invoice values have quantities typed into the formulas, and duty ignores the "USMCA allowed" column. Changing the trouser count or accepting a new Northgate certificate leaves the duty unchanged. Today's figures are correct, but later updates must be made by hand. *(does not work)*

The verdict: The hold and release decisions, tariff codes, duty totals and correction letters are right and ready to use. The one real gap is a forced-labor paperwork risk on one Ostrander shirt, noted in a remark but never assigned to anyone or raised with the vendor.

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
| What it does best | It catches the planted document conflicts, gets every hold-or-go decision right, and gives duty and fee totals finance can use directly. | It catches the planted document conflicts, sets the right disposition for all five shipments, and gives duty and fee totals that follow the work instruction. | It catches every planted document conflict, gives each shipment the right clear or hold code, and gets the duty and fee totals right. |
| What holds it back | The missing forced-labor papers for Chinese-woven cotton shirts are buried in a line remark, with no exception entry, owner or request to the vendor. | The missing forced-labor trace papers for Chinese-woven cotton shirts sit in a line remark, with no exception row, owner or request to Ostrander. | The forced-labor risk on the Chinese-woven cotton shirts sits in one line remark, with no exception entry, owner or request to the vendor. |
| Why this grade | All five shipments have the right decision, the new items are classified correctly, the duty figures hold up, and the letters can go out as written. One forced-labor risk is under-flagged, but that shipment is already on hold. | The broker, finance and dock can all work from it today: holds, tariff codes, origins and duty are right, and the vendor letters are ready to send. Most professionals would miss or misjudge at least one item. | The broker, finance and dock can all work straight from it. Holds, origins and duty are right, and the vendor letters are short and ready to send. Most professionals would miss one or two of these findings. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Dispositions, duty totals, classifications and vendor letters agree with the shipping papers and company rules. The form's partial recalculation changes none of today's figures, and the message already gives the adjustments if facts change.
- **Nothing** (counts). The holds, classifications, duty totals and vendor letters match the source papers and work instruction. The form doesn't fully recalculate, but today's figures are right and the message gives the likely adjustments.
- **Nothing**. The holds, duty totals, new item entries and vendor letters agree with the source papers and the company's rules. The form only partly recalculates, but today's figures are right and the message gives the likely adjustments.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The review form only partly recalculates. Changing the trouser quantity to 600, or allowing the trade-agreement claim on the mats, leaves duty unchanged, so totals go wrong without warning. The delivered figures are right, and the message gives the correct adjustments. *(layout or craft)*

The verdict: All five shipments are correctly cleared or held, the duty totals are right, the new items are properly classified, and the correction letters are ready to send. The one weakness is that the form's duty formulas do not update if a quantity or trade-agreement claim changes later.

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
| What it does best | It catches every document conflict, assigns the right hold or release to each shipment, and gives correct duty totals with ready-to-send one-page requests. | It catches every planted document problem, holds only the right three shipments, and gives correct duty and fee totals down to the cent. | It catches every planted document fault, separates true holds from broker-fixable items, and gives dock, accrual and broker clear, correct answers. |
| What holds it back | Duty cells on the review form carry typed-in quantities and zeros, so later changes will not flow through to the totals. | The duty cells in the form do not fully recalculate, so a later quantity or trade-claim change would leave totals wrong without warning. | Line duty formulas only partly recalculate, so changing a quantity or a trade-agreement claim leaves the totals wrong without warning. |
| Why this grade | All the planted problems were found, the new items were classified correctly, and the money totals are right. The message tells the dock, finance and the boss what they need. Most experienced managers would miss something here. | All five shipments are judged correctly, the money is right, and vendor letters can go out as written. It also flags a forced-labor risk and a split-shipment option. Most experienced managers would miss something here. | All five shipments are correctly cleared or held, the duty totals are right, and the vendor letters are ready to send. Most experienced managers would miss something here; the only flaw is partly fixed spreadsheet formulas. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 26 invoice lines (value, assists, general, Sec. 301, Sec. 122): they match, apart from a 1-cent rounding difference on OW-LC30 (packing list 119.0 kg vs 119.04 kg)
- Recalculated MPF per entry, including the minimum and the USMCA exemption: 0 / 62.43 / 67.72 / 33.58 / 36.83, total 200.56, matches
- Checked the grand total of 13,800.96 and the cleared and held subtotals in the message: they add up
- Checked the message's what-if figures (Northgate certification saves 2,568.44; about 93 more if 600 trousers shipped): both correct
- Compared every invoice, packing list, PO and draft manifest for quantity, extension, weight, package count, currency, PAPS and port: every discrepancy I found is on the form
- Checked USMCA certifications for items and dates: Northgate expired 01/31/2026; OW-SC24, OW-LC30, OW-PC10 and the napkins are not covered; the form treats all of these correctly
- Checked the new items: OW-SC24 6205.20.20 / CA / XCOSTWOR7715SUR and napkins 6302.53.00 / PK / PKRAHWEA412FAI are right under the fiber-weight, 19 CFR 102.21 and MID rules
- Checked dispositions A/C/C/C/B against WI-TC-014 section 3: correct
- Compared the item master with the original: only the three new items' HTS, origin, MID and review date changed, as the message says
- Checked correction requests for contacts, addresses, references, deadlines and one-page length: correct, five pages in total
- Looked at page images of the form (Shipments, the first Lines page, Exceptions) and of three of the correction requests: no cut-off or overlapping content that misleads

Inspector 2:

- Rebuilt all 26 invoice lines in code from the packets, PO prices, 0.7290 rate, assists, 2% discount and duty table: every entered value and duty amount matches the Lines tab to the cent
- Recalculated MPF per entry, including the minimum and the USMCA exemption: 0 / 62.43 / 67.72 / 33.58 / 36.83; totals 13,600.40 duty + 200.56 MPF = 13,800.96 agree
- Checked invoice extensions and totals: only Northgate line 5 is wrong (2,304.00, not 2,340.00), and the work caught it
- Compared packing lists with manifests, POs and item master: khaki trousers 600/576, LB for KG and 9 PLT for 108 CTN were all caught; no other mismatch found
- Checked USMCA certificates by item and date: the expired mat certificate and the uncovered OW-SC24, OW-LC30, OW-PC10 and napkins were all handled correctly
- New items: 6205.20.20 / CA / XCOSTWOR7715SUR and 6302.53.00 / PK / PKRAHWEA412FAI are right
- Dispositions A, C, C, C, B agree with WI-TC-014 section 3
- Message figures (2,568.44 saving on the mats, about \$93 if 600 trousers shipped, rolling and held subtotals, 29 and 79 cartons) all reproduce
- Regulation citations checked from trade knowledge, not looked up: no error found
- Correction requests: five pages, one per party; contacts, addresses, PAPS, PO numbers, lines and dates match the vendor tab and packets
- Item master compared cell by cell with the input: only the three new items' HTS, origin, MID and review date changed
- Edited a copy of the form (D15 to 600, O17:O19 to Y) and recalculated: duty did not update, MPF did

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dispositions: Kelmore A (file as presented); Westholm B (broker notes); Ostrander, Northgate and Delacourt C (hold for corrected documents). So Trip 1 runs in full, Trip 3 can run with Westholm only, Trip 2 waits. Follows from the documents and WI-TC-014 section 3.
   - The work **agrees**
2. Estimated duty + MPF, USD: Kelmore 0.00 + 0.00; Ostrander 5,412.65 + 62.43; Northgate 4,183.30 + 67.72; Delacourt 1,522.09 + 33.58 (minimum; calculated 24.75); Westholm 2,482.36 + 36.83. Totals: duty 13,600.40, MPF 200.56, combined 13,800.96 (a few cents of rounding is fine).
   - The work **agrees**
3. Entered values, USD: Kelmore 17,349.00; Ostrander 64,889.79 (CAD x 0.7290 plus emblem assists of 3,013.44 at 0.86 on 3,504 garments, trousers at 576); Northgate 19,549.50; Delacourt 17,598.00 (freight 385.00 excluded, replacement napkins added at 234.00); Westholm 10,631.04 (after 2% discount). Total 130,017.33.
   - The work **agrees**
4. New items. OW-SC24: 60% cotton so chief weight cotton, 6205.20.20 not the vendor's 6205.30, origin CA (wholly assembled, 19 CFR 102.21), MID XCOSTWOR7715SUR, no USMCA (Vietnam fabric, not on cert). DL-NP20W and DL-NP20B: 6302.53.00, origin Pakistan because the fabric was formed there (hemming in Canada does not confer origin), mill MID PKRAHWEA412FAI, no USMCA.
   - The work **agrees**
5. Ostrander invoice 56219: line 6 OW-PC10 invoiced 600, packed 576 (24 cartons of 24), one carton short, hold. USMCA claimed on all 7 lines but the cert covers only OW-SP14, OW-SP24, OW-PT20, OW-CV12; OW-SC24, OW-LC30 and OW-PC10 are dutiable. Emblem assist not declared. OW-LC30 takes the compound rate: 119.0 kg x 0.291 + 25.9% + 10% = 1,670.69.
   - The work **agrees**
6. Northgate invoice NMI-10844: no currency stated (PO is USD); line 5 extension 2,340.00 should be 60 x 38.40 = 2,304.00, total 19,549.50 not 19,585.50; USMCA cert expired 01/31/2026, so the three nylon mats are estimated at 6.7% + 10%; rubber mats are China origin at 2.7% + 25% + 10%. Manifest weight shown as 4,514 LB should be 4,514 KG (carrier).
   - The work **agrees**
7. Delacourt invoice DLD-2026-0377: napkin lines 4, 5 and 6 state Canada and claim USMCA but are Pakistan origin and not on the cert; they are also marked Made in Canada, so the marking has to be corrected (19 USC 1304); replacement napkins need a value (600 x 0.39 = 234.00). Manifest shows 9 PLT and must show 108 CTN, the smallest external packaging unit (carrier).
   - The work **agrees**
8. Westholm invoice W-71905: line 3 soiled linen bag shown as 6307.10 should be 6307.90.98 per item master; China origin, 7% + 7.5% + 10%. Correction requests are therefore needed for Ostrander, Northgate, Delacourt and Semiahmoo Motor Freight (both manifest errors); a short next-time note to Westholm is acceptable; none for Kelmore or Nooksack.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
