# Prepare Monday's bills of lading and invoice

[All jobs](../../../README.md) › [Office support](../../README.md) › [Cargo and Freight Agents](../README.md) › everyday assignment for O\*NET task 8192

> **O\*NET task:** Determine method of shipment and prepare bills of lading, invoices, and other shipping documents.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose how eight staged orders of cleaning products should ship, then prepare the bills of lading, a Canadian commercial invoice and a ship method sheet. |
|:---|:---|
| Employer (invented) | Lyles & Rountree Sanitary Products, Inc. (janitorial and laundry chemical manufacturer, about 1,350 employees), Columbia, SC |
| To hand over | PDF set of six bills of lading, PDF commercial invoice, and one-page Excel ship method sheet |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket TRF-20931** | Queue: Traffic Desk | Priority: Normal  
> **Opened:** Fri 12/11/2026, 1:42 PM  
> **From:** Michelle Jones, Shipping Supervisor, Columbia DC  
> **Assigned to:** Dakota Hollis  
> **Needed by:** Mon 12/14/2026, 7:00 AM  
> **Subject:** Monday's outbound: ship methods and paperwork
>
> Hi Dakota,
>
> Happy Friday! Monday's release is out, 8 orders, and everything on it is picked and staged. Could you work out how each one ships and get the paperwork ready so the dock can start handing it to drivers Monday morning?
>
> What I need back:
>
> 1. The bills of lading, filled in on our Form 210, all in one PDF in BOL number order. One copy of each is fine, the dock runs the extras.
> 2. The commercial invoice for the Norwell order (that's the one going to Canada), on Form 316, as a PDF.
> 3. The ship method sheet, in Excel, one row per shipment. Marvin likes this one on the wall by the dock doors, so please make sure it prints on one page.
>
> Next open number in the BOL log is 604418. Date everything 12/14.
>
> Oh, and Merridale sent their routing for the Lakeland load yesterday, so that e-mail is attached. And the Dallas hospital order is a real rush. Tyler promised them Wednesday, and I've already okayed the extra cost, so don't worry about that part.
>
> The routing guide is the current one (Rev. 14). Everything on the staging report has been checked against the floor, so those counts and dims are good to use.
>
> Thank you!! I owe you a coffee.
>
> Michelle
>
> **Attachments:**
> - Order_Release_2026-12-14.xlsx
> - Staging_Report_2026-12-14.csv
> - Item_Shipping_Data.xlsx
> - Outbound_Routing_Guide_Rev14.pdf
> - RE_Merridale_load_MLD-338106.eml
> - Form_210_Bill_of_Lading.docx
> - Form_316_Commercial_Invoice.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Form\_210\_Bill\_of\_Lading.docx](inputs/Form_210_Bill_of_Lading.docx) · Word document, 38 KB
- [Form\_316\_Commercial\_Invoice.docx](inputs/Form_316_Commercial_Invoice.docx) · Word document, 37 KB
- [Item\_Shipping\_Data.xlsx](inputs/Item_Shipping_Data.xlsx) · Excel workbook, 7 KB
- [Order\_Release\_2026-12-14.xlsx](inputs/Order_Release_2026-12-14.xlsx) · Excel workbook, 11 KB
- [Outbound\_Routing\_Guide\_Rev14.pdf](inputs/Outbound_Routing_Guide_Rev14.pdf) · PDF, 11 KB
- [RE\_Merridale\_load\_MLD-338106.eml](inputs/RE_Merridale_load_MLD-338106.eml) · email, 2 KB
- [Staging\_Report\_2026-12-14.csv](inputs/Staging_Report_2026-12-14.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BOLs\_604418-604423\_2026-12-14.pdf](output/BOLs_604418-604423_2026-12-14.pdf) · PDF, 285 KB
- [Commercial\_Invoice\_718255-CI.pdf](output/Commercial_Invoice_718255-CI.pdf) · PDF, 71 KB
- [Ship\_Method\_Sheet\_2026-12-14.xlsx](output/Ship_Method_Sheet_2026-12-14.xlsx) · Excel workbook, 8 KB

BOLs\_604418-604423\_2026-12-14.pdf (the first 1 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="BOLs_604418-604423_2026-12-14.pdf, page 1" width="300"></a>

Commercial\_Invoice\_718255-CI.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Commercial_Invoice_718255-CI.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Michelle,
>
> The bills of lading, the Norwell invoice and the ship method sheet are ready for Monday. The 8 orders make 7 shipments and 6 bills, 604418 through 604423, so the next open number is 604424. The staging report matches the release on every line.
>
> | SO | Going to | Ships | BOL | Expected |
> |---|---|---|---|---|
> | 718204 | Merridale, Lakeland | Truckload, their carrier (Tamiami Trace) | 604418 | Wed 12/16, 5:30 AM appt |
> | 718231 + 718252 | Tellico Ridge, Knoxville | Volume LTL, Cumberland | 604419 | Wed 12/16 |
> | 718240 | Triad Linen, Winston-Salem | LTL, Old Fort | 604420 | Tue 12/15 |
> | 718246 | Augusta clinic | Parcel, Crossland | none | Tue 12/15 |
> | 718255 | Norwell, Mississauga | LTL with freeze protection, Huron Crossing | 604421 | Fri 12/18 |
> | 718261 | Edisto schools, Walterboro | LTL with liftgate, Santee | 604422 | Tue 12/15 |
> | 718270 | Trinity Oaks, Dallas | Expedited cargo van, Nightjar | 604423 | Wed 12/16 |
>
> - **Tellico Ridge:** Both orders go to the same address the same day, so they move on one bill. Together they are 9 pallets and 12,281 lb, which is over the LTL limit.
> - **Triad:** Santee can't take the alkali drums because they are fully regulated hazmat, so this goes Old Fort.
> - **Dallas:** This can't fly because the sanitizer refills are fully regulated hazmat, and regular LTL wouldn't arrive until Thursday.
>
> **Still to do** (I haven't booked or contacted anyone):
> 1. **Dallas:** Call Nightjar first thing Monday. Noon is their cutoff, and pickup is 2 hours from the call. The PO number, TO-774120, has to be on the pallet.
> 2. **Edisto:** Call Peggy Diaz (843-555-0155) early Monday, since she needs 24 hours' notice. If the call slips, delivery moves to Wednesday, which still makes their Thursday date.
> 3. **Merridale:** Benjamin Garza asked us to confirm 22 pallets. That count is right.
> 4. **Triad:** Give the driver CORROSIVE placards. It has to leave Monday to arrive before Wednesday's tank change-out.
> 5. **Norwell:** It also has to leave Monday, or it sits over the weekend and could freeze. The shipping office signs the invoice at pickup.
>
> PRO, trailer and seal numbers, signatures and signature dates are blank for the dock and drivers. I entered "None" for COD, declared value and other invoice charges because the orders don't show any. The Norwell invoice totals USD 5,741.20, and the USMCA statement leaves out the floor pads because they're made in Taiwan.
>
> Files are in output/:
> - BOLs_604418-604423_2026-12-14.pdf
> - Commercial_Invoice_718255-CI.pdf
> - Ship_Method_Sheet_2026-12-14.xlsx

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

- **Nothing**. Carriers, weights, freight classes, hazardous goods entries, delivery instructions and customs details all match the company's guide and source files. Only signatures and the details filled in at the dock are blank, as intended.
- **Nothing** (counts). Every shipment has the right carrier and method, and the weights, freight classes, hazardous-goods entries and customs details match the source files. The blanks left are ones the dock, driver or shipping office fills in.
- **Nothing**. Carriers, weights, freight classes, hazard entries, customs details and delivery dates all match the orders and the company's routing guide. The forms are complete, with only dock and signature fields left blank, and the wall sheet prints on one page.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The dock can use this paperwork as it stands. Carriers, weights, freight classes, hazmat entries, delivery notes and the Canadian invoice all match the source files and routing guide, and the method sheet prints on one page. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every shipping method, carrier, weight, freight class and hazmat entry follows the routing guide and matches the staging report, including the combined Knoxville load. | Every carrier choice, freight class, weight and hazmat entry follows the routing guide and matches the staging report, including the combined Knoxville orders. | Every carrier choice, freight class, weight and hazmat entry matches the routing guide, including the combined Knoxville order and the Dallas rush. |
| What holds it back | The wall sheet's text is small and crowded for reading at a dock door, and no cover note flags Monday's time-critical calls. | The one-page wall sheet is dense with small type, so it is harder to read at a distance by the dock doors. | The wall sheet is dense with small type, and no cover note flags Monday's time-critical calls, such as booking the Dallas van by noon. |
| Why this grade | The dock could use this Monday as it stands. It avoids the traps that commonly catch people: combining two orders, hazmat carrier limits, warning placards, freeze protection and the Taiwan-made item on the Canadian invoice. | The dock could use this paperwork Monday as it stands. It avoids the traps most people would slip on: combining two orders, hazmat carrier limits, freight classes, placards and the Canadian trade claim. | The dock could use this paperwork Monday as it stands. It avoids the usual traps in combining orders, hazmat carriers, density classes and customs statements, where most experienced clerks would slip at least once. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Carriers, weights, freight classes, hazardous goods entries, dates and the Canadian invoice all match the company's rules and records. Only signatures, seal numbers and similar blanks remain, and those are meant for the dock and drivers.
- **Nothing** (counts). Carriers, weights, freight classes, hazardous goods entries, customer references and the Canadian invoice all match the source files and routing guide. The wall sheet fits one page, and the blanks are meant for the dock and drivers.
- **Nothing**. Carriers, weights, freight classes, hazardous goods entries, addresses and Canadian invoice figures agree with the orders, staging report and routing guide. Blanks are only those the dock and drivers fill in, and Monday's calls are clearly listed.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The paperwork is ready for the dock. Carriers, weights, freight classes, hazardous-goods entries, delivery notes and the Canadian invoice all match the source files and the routing guide. The wall sheet prints on one page. No mistakes were found.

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
| What it does best | Every routing choice, freight class, weight and hazmat entry follows the company guide, including the combined Knoxville load and the Dallas van. | Every shipping method, freight class, weight and hazmat entry follows the routing guide, including the combined Knoxville load and the Dallas van. | Every carrier choice, freight class, weight and hazmat entry follows the routing guide and matches the staging report, including the tricky Dallas and Triad loads. |
| What holds it back | The wall sheet squeezes thirteen columns onto one page, so the print is small and cramped for reading by the dock doors. | The wall sheet is text-heavy and prints small, so dock staff must stand close to read the notes. | The one-page ship method sheet is dense with small print for something read off a dock wall. |
| Why this grade | All eight orders are routed correctly, the six bills and the Canadian invoice are complete and add up, and the message lists Monday's calls. Most professionals would slip somewhere on classes, hazmat or combining orders. | All the paperwork is correct and ready for drivers. It avoids the traps that catch busy people, such as hazmat limits, combined orders and freeze protection, and lists the calls still to make Monday. | All eight orders are routed correctly, the two Knoxville orders are combined, and hazmat and customs details are right. The dock could use the papers Monday, and the note lists the calls still needed. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked ship methods from the staging report and guide: truckload, volume LTL, LTL, parcel, LTL with PFF, LTL with liftgate and expedited van all match.
- Checked that SO 718231 and 718252 combine to 9 pallets and 12,281 lb on one bill: correct.
- Checked carriers, SCACs, services, pickup windows, transit days and expected delivery dates against guide section 3: all match.
- Recalculated density, NMFC sub and class for every pallet, including the mixed pallets: all bill lines correct.
- Summed pallets, packages and weights on all six bills, with pallet tare on the heavier item of mixed pallets: all tie to the staging report.
- Checked BOL numbers 604418-604423 against lowest SO order, with none for parcel: correct.
- Checked hazmat entries for UN1824 and UN1170: order of description, gross quantity, ERG guide and emergency contact are right.
- Checked placards: 2,528 lb of Class 8 needs CORROSIVE, and 768 lb of Class 3 is under 1,001 lb so needs none. Both are marked correctly.
- Checked limited quantity lines: wording is present, with no HM entry.
- Checked Merridale e-mail requirements (PO, load ID, vendor number, appointment, totals, seal blank, collect bill-to): all present.
- Checked addresses, contacts, freight terms, bill-to parties and standing instructions on every bill: all match the release.
- Recalculated the Norwell invoice: total USD 5,741.20, net 3,363.6 lb, gross 3,739 lb. HS codes, origins, USMCA scope, broker and NOEEI are correct.
- Checked the ship method sheet: 7 rows in SO order with all required columns, totals of 41 pallets, 3 cartons and 63,011 lb, and it prints on one landscape letter page.
- Viewed page images of all files: nothing clipped, overlapping or unreadable.
- Checked the statements in message.md against the files: all are supported.

Inspector 2:

- Staging report quantities against released order lines: every SO and item matches
- Method for each shipment re-derived from Routing Guide Rev. 14 (bands, hazmat, freeze protection, liftgate, transit, step-up order): all 7 methods and carriers are right
- Tellico Ridge orders 718231 and 718252 combined: 9 pallets, 12,281 lb, volume LTL on one bill, as the guide requires
- BOL numbers 604418-604423 run in order of lowest SO number, the parcel shipment takes none, and the PDF is in number order
- Density, NMFC sub and class recalculated for every palletized item, including the mixed pallets: all match the bills
- BOL line weights, pallet tare, package counts and totals recalculated: all six bills add up to the staging gross
- Hazmat entries checked (UN1824 and UN1170 descriptions, gross quantities 2,528 lb and 768 lb, ERG guides, emergency contact, limited quantity wording): correct
- Placards: CORROSIVE for 2,528 lb of Class 8, none needed for 768 lb of Class 3: correct
- Merridale e-mail requirements (PO, load ID, vendor number, appointment, pallet and case totals, seal, bill-to): all on the bill
- Addresses, contacts, freight terms, bill-to parties and standing instructions checked against the ship-to profiles: match
- Commercial invoice: extensions, USD 5,741.20 total, 3,363.6 lb net, 3,739 lb gross, HS codes, origins, USD 640 freight, USMCA scope, broker and NOEEI 30.36 all correct
- Ship method sheet: all columns the guide asks for are there, in SO order, totals 41 pallets, 3 cartons and 63,011 lb are right, and it converts to one landscape letter page
- Expected delivery dates and pickup windows recalculated from the carrier tables: all correct
- All page images viewed: nothing cut off, overlapping or unreadable, and the fields meant for the dock and driver are blank
- Claims in the message checked against the files: all hold

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Eight orders make seven shipments and six BOLs: SO 718231 and 718252 go to the same Knoxville address the same day and combine (PO KX-30988 and KX-31004). BOL numbers by lowest SO: 604418 Merridale 718204; 604419 Tellico Ridge 718231/718252; 604420 Triad Linen 718240; 604421 Norwell 718255; 604422 Edisto Plains 718261; 604423 Trinity Oaks 718270. Augusta 718246 is parcel and takes no BOL number.
   - The work **agrees**
2. Methods: Merridale = customer-routed truckload, Tamiami Trace (TTTN), collect. Knoxville = Volume LTL, Cumberland (CBVS), third party to Corrigan Freight Audit, due 12/16 (combined 9 pallets and 12,281 lb exceed the LTL limits). Triad = LTL on alternate carrier Old Fort (OFFS), since Santee takes no fully regulated hazmat, due 12/15. Augusta = parcel ground (CRPL), 3 cartons, 108 lb, due 12/15. Norwell = LTL, Huron Crossing (HNCF) with PFF, due Fri 12/18. Edisto = LTL, Santee (SNTM), due 12/15. Dallas = expedited ground cargo van, Nightjar (NJEX), due Wed 12/16: standard LTL would arrive 12/17 and the sanitizer cannot go by air.
   - The work **agrees**
3. BOL totals from the staging report: Merridale 22 pallets, 848 pkgs, 36,014 lb; Knoxville 9 pallets, 332 pkgs, 12,281 lb (718231 = 4 pallets, 172 pkgs, 5,872 lb; 718252 = 5 pallets, 160 pkgs, 6,409 lb); Triad 3 pallets, 47 pkgs, 6,153 lb; Norwell 3 pallets, 124 pkgs, 3,739 lb; Edisto 3 pallets, 124 pkgs, 3,763 lb (40 pads shipped, 20 back-ordered); Dallas 1 pallet, 34 pkgs, 953 lb.
   - The work **agrees**
4. NMFC sub and class from pallet density: LR-1110 155250-11 class 60 (31.2 lb/cu ft); LR-2205 48580-10 class 65 (28.5); LR-2310 48580-10 class 65 (29.3); Edisto mixed cleaner/degreaser pallet 48580-10 class 65 (28.9); LR-2500 48580-12 class 55 (41.6); LR-3120 48580-12 class 55 (38.9); LR-3350 drums 48580-12 class 55 (47.1); LR-3360 48580-10 class 65 (26.6); LR-5001 156600-3 class 250 (3.4); LR-5220 156600-3 class 250 (3.2); LR-4410 and LR-4412 mixed pallet 59420-9 class 70 (15.9).
   - The work **agrees**
5. Triad hazmat line first, X in HM: UN1824, Sodium hydroxide solution, 8, PG II, 4 drums, 2,528 lb gross (line weight 2,573 lb with pallet), ERG 154, ChemAlert 1-800-555-0148 contract LR-20417. CORROSIVE placards offered, because 2,528 lb in non-bulk packages is 1,001 lb or more. Note hazmat accepted at Door 4 only.
   - The work **agrees**
6. Dallas hazmat line first, X in HM: UN1170, Ethanol solutions, 3, PG II, 24 cases, 768 lb gross (line weight 813 lb with pallet), ERG 127. No placards required: under 1,001 lb. The 10 cases of 8 oz bottles (140 lb) are Limited Quantity with no HM entry. The 60 cases of drain opener to Knoxville (2,205 lb line) and 1 case to Augusta are also Limited Quantity, not HM.
   - The work **agrees**
7. Norwell invoice 718255-CI, dated 12/14/2026, DAP Mississauga, USD: 36 pails x 78.40 = 2,822.40 (HS 3405.20, US); 48 cases x 42.60 = 2,044.80 (3402.50, US); 40 cases x 21.85 = 874.00 (6805.30, Taiwan). Total USD 5,741.20 including USD 640.00 freight. Gross 3,739 lb, net 3,363.6 lb. USMCA blanket 2026-LR-07 covers the two US chemical lines only, not the pads. NOEEI 30.36; broker Credit Valley, Peace Bridge.
   - The work **agrees**
8. Service notes on the bills: Merridale load MLD-338106, vendor 20877, appointment LK-77182 12/16 5:30 AM, 10:00 AM pickup, seal left blank for the dock. Edisto liftgate, limited access (school), call Peggy Diaz 24 hours ahead at 843-555-0155, receiving 8:30-2:00. Norwell protect from freeze plus broker and NOEEI 30.36. Dallas must deliver by 5 PM Wed 12/16.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
