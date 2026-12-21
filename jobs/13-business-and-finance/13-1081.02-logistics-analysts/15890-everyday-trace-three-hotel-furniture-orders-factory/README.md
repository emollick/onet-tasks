# Trace three hotel furniture orders factory to site

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15890

> **O\*NET task:** Track product flow from origin to final delivery.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace every line of three hotel furniture orders from factory to hotel dock, showing current location, hand-off dates, projected arrivals and open problems, in a workbook for the customer. |
|:---|:---|
| Employer (invented) | Rubidoux Contract Furnishings, Riverside, CA |
| To hand over | Excel workbook: owner front page, line-by-line trace, open-issues list |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nicole Fernandez, Account Manager  
> **To:** Timothy Baker, Logistics <tbaker@rubidouxcontract.com>  
> **Date:** Monday, August 17, 2026, 8:04 AM  
> **Subject:** FW: where's all our stuff?
>
> Tim, this one's yours, and it can go straight back to Keisha. This morning's exports, the PODs and Mei's desk guide are in the folder. The POD for the truck that left for Paso on 8/11 isn't back from the carrier yet.
>
> Nicole
>
> ---
>
> **From:** Keisha Price, Project Manager, Tidewell Hospitality Group  
> **To:** Nicole Fernandez <nfernandez@rubidouxcontract.com>  
> **Date:** Monday, August 17, 2026, 7:22 AM  
> **Subject:** where's all our stuff?
>
> Hey Nicole,
>
> Happy Monday! I've got the owners' call tomorrow and they're going to ask me where everything is, so could someone trace all three orders for me, factory to hotel? That's Sandlark (PO TWH-26-031), Alder House (032) and Copperline (033).
>
> One Excel file would be perfect. What I'm picturing:
>
> - A front page I can show the owners. Each hotel, how many pieces we ordered, how many are there, where the rest are sitting right now, and when the last of it should land.
> - The full trace behind that, every line on every PO. Which container or trailer it came in on, which truck it went out on, the date it hit each step, where it is today, and when it lands if it hasn't yet. If a line got split up, give each chunk its own row so I can follow it.
> - A list of anything short, busted, stuck or going to miss our on-site dates, with what's happening on each one.
>
> Pieces please, not cartons, my brain can't do cartons. And don't sweat making it pretty, just readable.
>
> End of day is totally fine. Thanks a million!
>
> Keisha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carrier\_214\_events\_Tidewell.csv](inputs/Carrier_214_events_Tidewell.csv) · CSV table, 2 KB
- [DC\_receipts\_Tidewell.csv](inputs/DC_receipts_Tidewell.csv) · CSV table, 3 KB
- [Inbound\_load\_log\_Tidewell.xlsx](inputs/Inbound_load_log_Tidewell.xlsx) · Excel workbook, 12 KB
- [Order\_trace\_desk\_guide.docx](inputs/Order_trace_desk_guide.docx) · Word document, 37 KB
- [Outbound\_BOL\_lines\_Tidewell.csv](inputs/Outbound_BOL_lines_Tidewell.csv) · CSV table, 4 KB
- [POD\_packet\_Tidewell.pdf](inputs/POD_packet_Tidewell.pdf) · PDF, 178 KB
- [Tidewell\_orders\_081726.xlsx](inputs/Tidewell_orders_081726.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Tidewell\_order\_trace\_081726.xlsx](output/Tidewell_order_trace_081726.xlsx) · Excel workbook, 25 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **Subject:** RE: where's all our stuff?
>
> Hi Keisha,
>
> Your trace is attached as one Excel file: an owners' page, the full trace, and the open issues. As of this morning, 1,797 of your 3,880 pieces are at the hotels.
>
> | Hotel | Ordered | At the hotel | Still to come | Last of it should land |
> |---|---|---|---|---|
> | Sandlark | 1,272 | 1,268 | 4 | Thu 9/10 |
> | Alder House | 988 | 529 | 459 | Thu 9/3, plus 3 pieces with no date yet |
> | Copperline | 1,620 | 0 | 1,620 | Thu 10/1 |
>
> **What will miss your on-site dates**
> - **Copperline, 444 pieces needed 9/18:**
>   - 120 desks and 120 luggage benches should land 9/24.
>   - 84 nightstands and 120 mirrors should land 10/1. They're still being finished at the factory.
> - **Alder House, 12 queen headboards needed 8/28:** we ran out of fabric, and they should land 9/3.
> - **Sandlark, 4 pieces that were due 8/7:** these are 2 replacements for the crushed desks and 2 nightstands left behind at the factory. All 4 are on the water now.
>
> **No date yet (Alder House, needed 8/28)**
> - **1 media console:** one of its two cartons is missing, and the carrier is tracing it.
> - **2 luggage benches:** their carton came in wet, and we still have to open and inspect it.
>
> **Coming this week**
> - **Alder House:** 174 pieces are due tomorrow, 8/18.
> - **Copperline:** the first truck, with 156 bed bases, broke down Sunday in Blythe, CA. It's now due Wednesday 8/19 instead of tomorrow, still well ahead of 9/18.
>
> Future dates are estimates. I used the carrier's date for anything already on a truck to a hotel, and our standard transit times for the rest.
>
> **Two questions for you**
> 1. Could Bryan Perez at Alder House confirm what came in on 8/13? The carrier shows that truck delivered, so I counted its 456 pieces as there, but we don't have the signed receipt back yet.
> 2. Is there any room in the 9/18 date at Copperline? If not, tell me which of the late items matter most, and I'll see what we can do about those first.
>
> Thanks,  
> Tim
>
> Attachment: Tidewell_order_trace_081726.xlsx (in `output/`)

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

- **Nothing**. Piece counts, locations and landing dates match the shipping records and the company's own timing rules. The front page, line-by-line trace and problem list are all there, and uncertain items are clearly flagged.
- **Nothing** (counts). Piece counts, locations and landing dates match the shipping records and the company's own rules. The front page suits the owners, every line is traced, and the problems and the missing receipt are stated openly.
- **Nothing**. All three parts Keisha asked for are there, in pieces. Counts, locations and landing dates match the source records and the company's dating rules. Late, missing and unconfirmed items are plainly flagged, so it can go straight to her.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook accounts for all 3,880 pieces, and its dates, truck details and arrival estimates match the source records. It clearly shows what is late, missing or held, and the front page is ready for the owners. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every piece on all three orders is placed in one spot, with correct landing dates and a front page the owners can read at once. | Every piece on all three orders is traced and reconciled, with split lines, landing dates and receiving days worked out correctly. | Every piece on all three orders is traced and adds up, with correct landing dates and an owner-ready front page in plain language. |
| What holds it back | The trace sheet is very wide at 29 columns, and it offers few ways to speed up the late Copperline and Alder House items. | The full trace is 29 columns wide, and the 456 pieces without a signed receipt are flagged only in small print on the front page. | The full trace is 29 columns wide, so following one item from factory to hotel takes a lot of sideways scrolling. |
| Why this grade | It answers all three requests in plain words, converts cartons to pieces correctly, handles the missing, damaged and held items properly, and works out realistic delivery dates. Most professionals would slip on a date or a split somewhere. | The counts and dates I checked match the source records, including the half-delivered console, refused desks and limited receiving days. The client can show the front page to the owners as it stands. Most professionals would slip somewhere. | I checked counts and arrival dates against the shipping records and they held, including holiday and delivery-day rules. The split, refused, missing and wet items are all handled properly, and the customer could use it tomorrow unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Piece counts, locations and landing dates match the shipping records and the desk guide's rules. Late, missing and held items are listed with what is happening, and the unconfirmed Alder House delivery is clearly flagged.
- **Nothing** (counts). Piece counts, locations and landing dates agree with the source records and the desk guide. Split lines are traced separately, problems are explained, and the unconfirmed delivery is clearly flagged. The front page can go to the owners as is.
- **Nothing**. Piece counts, locations and landing dates match the shipping records and the company's own rules. The owners' page is clear, split lines are traced separately, and late, missing or unconfirmed items are stated openly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook accounts for all 3,880 pieces, with counts, locations and dates that match the shipping records. It clearly flags late, missing and damaged items and one delivery still lacking a signed receipt. Nothing was found wrong; it can go to the customer as is.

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
| What it does best | Every piece on all three orders is correctly traced, split and dated, and the totals tie from the owners' page down to the trace. | Every piece is traced to one location, totals reconcile to 3,880, and landing dates correctly follow transit standards, the holiday and hotel receiving days. | Every piece on all three orders is accounted for, with split lines, carton conversions and projected delivery dates worked out correctly. |
| What holds it back | The full trace is 29 columns wide, and the owners' page leaves the count of late pieces to the notes instead of a column. | The full trace is 29 columns wide and dense, and the late Copperline items come with a question rather than a proposed fix. | The trace sheet is very wide and the issues list runs to 14 items, so a casual reader must hunt a little. |
| Why this grade | Counts and landing dates I checked match the source records, including tricky holidays, receiving days and split cartons. The owners' page is ready to show, problems are ranked honestly, and the cover note asks useful questions. | The counts and dates I checked against the source records held up. The front page is ready for owners, split shipments are easy to follow, and late or uncertain items are stated plainly. Most professionals would slip somewhere here. | The counts and the delivery dates I checked match the source records, including tricky split, refused and missing pieces. The owners' page is ready to show, and the late items and unconfirmed delivery are stated plainly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Order quantities: every one of the 43 PO lines in the trace sums to the quantity ordered; totals 1,272 / 988 / 1,620 = 3,880 are right.
- Delivered counts against the PODs, 214 events and carton-to-piece conversions: Sandlark 1,268, Alder House 529 (73 complete consoles plus 456 POD pending), Copperline 0. All correct.
- Stage counts by hotel (factory, origin port, inbound, US port, warehouse, on truck, missing): they match the load log, plant and BOL files and add to 2,083.
- Container, vessel and milestone dates: checked each container-linked row by code against the load log, and the rows with no container yet by eye. All match.
- Outbound BOL, PRO, trailer, carrier and ship date: checked each shipped row by code against the BOL export. All match.
- Projected dates: rebuilt from the desk guide (business days, Labor Day, Alder House Tue/Thu receiving, DC appointment, carrier AG dates). Every landing date agrees, including 9/10, 9/3, 9/24 and 10/1.
- Required dates and late flags: required dates match the order file; 34, 6 and 13 days late are right; the 444 late Copperline pieces and 1,176 on-time pieces are right.
- QC hold and carrier tracer items: both shown as TBD with the reason, as the desk guide requires. The 8/20 clear-by date for the wet carton works out.
- Formulas and estimate marking: SUMIFS ranges cover all rows, and every future date carries the 'est' format while no past date does.
- Open issues list: all short, damaged, stuck and late items are present, with pieces, dates and causes matching the sources.
- Message to Keisha: its figures and dates agree with the workbook and the inputs.
- Page images: all 8 viewed; tables are readable and nothing material is cut off.

Inspector 2:

- Order quantities: all 43 PO lines match the order file in pieces, SKU and needed-on-site date. Totals are 1,272 / 988 / 1,620, or 3,880 in all.
- Carton-to-piece conversion and stage counts: rebuilt from the DC receipts, BOLs, PODs and load contents. Delivered is 1,268 / 529 / 0, and every location bucket on the Summary agrees.
- Inbound dates, containers and vessels: checked by script against the load log for every row with a container or trailer number. No mismatches.
- Outbound BOL, PRO, trailer, carrier and ship date: checked by script against the BOL file. No mismatches.
- Delivery dates and exceptions: checked against the six PODs and the 214 events. The 2 refused desks, the 1 short media console carton and the crushed chair carton that was kept are all handled correctly.
- Projected site dates: recomputed from the desk guide, including business days, the Labor Day closure, Alder House Tue/Thu receiving, DC appointments and carrier AG dates. All match.
- Late and on-time flags: 34, 6 and 13 days late are right, as are 444 late and 1,176 on track at Copperline.
- Desk guide rules: the POD-pending truck is counted as delivered and flagged. The QC-hold and tracer pieces show TBD with the reason.
- Open issues: all 14 entries checked against the sources, including the 8/20 clear-by date and the two-working-day slack on the queen headboards. All correct.
- Summary formulas: ranges cover every trace row and the cached values are right. Projected dates carry the 'est' marking and past dates do not.
- Message to Keisha: every figure and date agrees with the workbook and the inputs.
- Page images: the pages viewed (1, 2, 4, 7, 8) are readable, with no overlapping or cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Pieces ordered: Sandlark 1,272; Alder House 988; Copperline 1,620; total 3,880 (sum of order lines, 43 lines).
   - The work **agrees**
2. Delivered as of 8/17/26: Sandlark 1,268; Alder House 529; Copperline 0. Sandlark is everything except 2 desks and 2 nightstands. Alder House is 73 complete consoles (BOL 20070441) plus 456 pieces on BOL 20070455, delivered 8/13 per the 214 with the POD still pending.
   - The work **agrees**
3. Sandlark balance, 4 pieces: 2 replacement desks (2 refused on BOL 20070388, returned and scrapped) and 2 nightstands (1 carton short on IB26-0596), all on the water on IB26-0640. Projected on site 9/10/26 against 8/7/26 required: ETA 8/26, +6 business days = 9/3, +3 skipping Labor Day = 9/9, +1 = 9/10.
   - The work **agrees**
4. Alder House balance, 459 pieces: 174 on truck BOL 20070468, due 8/18; 270 at the Riverside DC free to ship, projected 8/25; 2 luggage benches at the DC on QC hold, TBD (so 272 at the DC in all); 12 queen headboards in production (WO-77263B); 1 media console short, carton 2/2, carrier tracer 26-08817 open, TBD.
   - The work **agrees**
5. Alder House last dated arrival is 9/3/26: the 12 queen headboards complete 8/26, +3 = 8/31, +2 = Wed 9/2, rolled to Thu 9/3 because the site receives Tue/Thu only. Required 8/28, so late.
   - The work **agrees**
6. Copperline, 1,620 pieces: 156 on truck BOL 20070470, due 8/19 after a tractor breakdown; 12 sleeper sofas at the DC, projected 8/24; 72 consoles at Long Beach (IB26-0631), projected 8/26; 660 inbound (168 at Otay Mesa in CBP exam, projected 8/27; 324 lamps on the water, projected 9/8; 168 consoles and nightstands on IB26-0640, projected 9/11); 240 at origin port (IB26-0649); 480 at factory (156 headboards, 120 desk chairs, 84 nightstands, 120 mirrors).
   - The work **agrees**
7. Copperline late lines against 9/18/26 required: 120 desks and 120 luggage benches on IB26-0649, projected 9/24; 84 nightstands and 120 mirrors on IB26-0655, projected 10/1, which is also the last arrival for the hotel. Headboards make it: king 9/10, queen 9/16. Desk chairs 9/9 against 9/25.
   - The work **agrees**
8. Open-issues list should carry: 2 Sandlark desks refused and replaced, 2 Sandlark nightstands short-shipped, 1 Alder House console short with tracer open, 2 Alder House benches on QC hold, 12 Alder House headboards late, trailer SGT 5341 in CBP exam (168 lounge chairs and ottomans), truck BOL 20070470 delayed to 8/19, and the four late Copperline line quantities. The crushed desk-chair carton on BOL 20070352 was opened, accepted and needs no action.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
