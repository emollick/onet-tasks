# Match the electrical suppliers' invoices to orders

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bookkeeping, Accounting, and Auditing Clerks](../README.md) › demanding assignment for O\*NET task 2509

> **O\*NET task:** Match order forms with invoices, and record the necessary information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Match 82 supplier bills and credits to purchase orders, record them in a register and order log, and write Purchasing a one-page memo on what is held. |
|:---|:---|
| Employer (invented) | Ostrander Electric Group, Los Angeles, CA |
| To hand over | Excel workbook (register, PO log, summary) and one-page Word memo |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **8 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 8 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leilani Hudson <lhudson@ostranderelectricgroup.com>  
> **To:** AP Matching  
> **Date:** Monday, January 12, 2026, 7:38 AM  
> **Subject:** Electrical supplier packet: match and record by Wednesday
>
> The 1/9 packet from the six electrical suppliers is yours. I need it matched to POs and recorded by end of day Wednesday. The December books close Friday.
>
> Everything is in the folder:
>
> - invoice_packet_010926.pdf: the packet, in the order it came out of the mail
> - po_export_010926.xlsx and po_change_orders_Q4.pdf: what we ordered
> - receiving_log_100125_010926.csv and field_tickets_not_keyed.pdf: what came in. The tickets reached us after the log was keyed.
> - matched_invoice_history.csv: what we already matched on these POs
> - AP-12_matching_procedure.docx: our rules
> - match_register_blank.xlsx: the workbook to fill in
> - three emails that go with the packet
>
> Send me two things.
>
> 1. **The workbook (.xlsx)**, built on the blank. Keep the sheets and columns as they are. Fill in the Register for every document in the packet, the PO Log for every PO line in the export plus the change orders, and the Summary. Voucher entry pays straight from the Released column, so whatever you put there goes out the door.
>
> 2. **A one-page memo (.docx)** to James Lewis and Minh Sims in Purchasing, copy to Kelly Dominguez. James and Minh need to know what you are holding, how much, and what each of them has to do to clear it. Biggest items first. Leave out anything that matched.
>
> Kelly books December from your work. In the same memo, give her one figure: what we owe for December, before tax, on top of what you are releasing. Show her what is in it.
>
> Suppliers are calling, so don't hold anything we should be paying. Nobody in Purchasing or the field is available before Wednesday. Go with what is in the folder, and say so where you had to make a call.
>
> Leilani Hudson  
> Accounts Payable Supervisor  
> Ostrander Electric Group, Los Angeles

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AP-12\_matching\_procedure.docx](inputs/AP-12_matching_procedure.docx) · Word document, 37 KB
- [crestmont\_credit\_rebill.eml](inputs/crestmont_credit_rebill.eml) · email, 1 KB
- [delroy\_48302\_xhhw.eml](inputs/delroy_48302_xhhw.eml) · email, 1 KB
- [field\_tickets\_not\_keyed.pdf](inputs/field_tickets_not_keyed.pdf) · PDF, 828 KB
- [invoice\_packet\_010926.pdf](inputs/invoice_packet_010926.pdf) · PDF, 1.2 MB
- [match\_register\_blank.xlsx](inputs/match_register_blank.xlsx) · Excel workbook, 7 KB
- [matched\_invoice\_history.csv](inputs/matched_invoice_history.csv) · CSV table, 19 KB
- [po\_change\_orders\_Q4.pdf](inputs/po_change_orders_Q4.pdf) · PDF, 6 KB
- [po\_export\_010926.xlsx](inputs/po_export_010926.xlsx) · Excel workbook, 19 KB
- [receiving\_log\_100125\_010926.csv](inputs/receiving_log_100125_010926.csv) · CSV table, 28 KB
- [stanhope\_switchboard.eml](inputs/stanhope_switchboard.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OEG\_hold\_memo\_010926.docx](output/OEG_hold_memo_010926.docx) · Word document, 39 KB
- [OEG\_match\_register\_010926.xlsx](output/OEG_match_register_010926.xlsx) · Excel workbook, 58 KB

OEG\_hold\_memo\_010926.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OEG_hold_memo_010926.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Leilani,
>
> The packet is matched and recorded: all 85 documents are in the workbook, and the memo to James and Minh is one page with Kelly's figure in it. All amounts are before tax.
>
> | | Amount |
> |---|---|
> | Billed | \$949,127.45 |
> | Released | \$675,204.60 |
> | Held | \$273,922.85 |
> | December accrual for Kelly, on top of releases | \$212,899.00 |
>
> Of the hold, \$198,140.00 is the Stanhope switchboard invoice (SI-70372). Title passed when it shipped 12/30, so the board and its freight are in Kelly's figure. We don't pay until it arrives.
>
> **Check before vouchers go out**
> - **S104-3812:** This was already matched 12/10, and I released Crestmont's credit against it (-\$6,910.00). Leave that voucher in. If someone voids it and also takes the credit, we take it off twice.
> - **G207-0552 (\$4,178.00):** Crestmont asked for this in this week's run. It is a second bill for S104-3692, so it should not be paid.
>
> **Where I made a call**
> - **PO numbers:** I matched 12 invoices (\$75,970.60 released) to a different PO than the one printed, or to a PO where none was given. I went by delivery point, items, prices and open balances. Five of them (\$33,033.00) had no PO number: S104-3984, S104-4296, S104-4326, BI5514637 and A-30822. The reason is in the Note column on each.
> - **S104-4151 (\$2,337.00):** This Civic Tower counter pickup was billed to the Crenshaw PO, and no Civic Tower PO covers it. I held it as no PO but included it in December, because we have the goods.
> - **Lindero lot, PO 47986:** Its invoices exceed the lot price by \$4,320.00. I held that on the last shipment, against the lobby pendants.
> - **Arroyo freight (\$164.25):** The PO is freight collect, so I held it to avoid paying the carrier twice.
> - **Goods on site we didn't order (\$56,129.50):** This is the aluminum wire, 60 sticks of EMT and 70 couplings. I left them out of December. If James accepts any before Friday, Kelly needs to add them.
>
> **Invoices to ask for:** We received these in December and no invoice has turned up. They total \$18,922.00 and are in Kelly's figure.
> - Crestmont S104-4053
> - Delroy slip DW30563
> - Arroyo slip PL-6603
> - Bayline slip B902281
>
> I dated the memo January 12 and have not sent it to anyone.
>
> Files are in output/:
> - OEG_match_register_010926.xlsx
> - OEG_hold_memo_010926.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The payments, holds and December figure agree with the orders, receipts and rules. The two confirmed slips, a coupling's metal and two swapped percentages, change no amount and nobody's next step, so it can go out as is.
- **Nothing** (the middle answer). Payments, holds and the December figure agree with the orders, deliveries and company rules. Two swapped percentages and an unmentioned metal difference on a \$479.50 item change no amount, and that item is already held.
- **Nothing**. The payment, hold and December figures agree with the records, and the one-page memo says who must do what. The swapped percentages and unmentioned coupling metal change no amount, and those couplings are already held as wrong.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Correct the register's description and hold note to die cast, and tell James in the memo that the couplings are die cast set-screw, not the steel compression type ordered.
- **8 minutes** (counts). Change "steel" to "die cast" in the register line and its note, and tell James in the memo that the couplings are die-cast set-screw, not the steel compression type ordered.
- **8 minutes**. Change "steel" to "die cast" in the register line and its note, and tell James in the memo that the couplings are die-cast set-screw, not the steel compression type ordered.

### Confirmed mistakes

Mistakes that matter:

1. The register calls the 70 wrong couplings on Crestmont S104-4318 "steel", but the invoice code reads die cast. The memo invites James to accept them without saying the metal differs from the steel ordered. The \$479.50 hold is right. *(fact or figure)*

Slips that would do no harm:

1. The memo's Crestmont S106-0118 row gives the overcharges for lines 1 and 2 as 3.5% and 4.1%. They are the other way round: conduit is 4.1% over and wire 3.5%. The \$250.00 held is right. *(fact or figure)*

The verdict: The payments, holds and \$212,899.00 December figure are all correct, and the one-page memo tells each buyer what to do. Two small description slips remain: wrong couplings are called steel when they are die cast, and two overcharge percentages are swapped.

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
| What it does best | It catches nearly every trap across 85 documents, so the Released column can be paid from and the December figure is itemised and sound. | It catches the costly traps, such as the disguised duplicate, aluminum wire, undelivered switchboard and unit-price error, and releases only what the rules allow. | It catches the packet's traps, from the duplicate bill to the unapproved aluminum wire, and the released, held and December figures tie out. |
| What holds it back | It calls the 70 wrong Crestmont couplings steel when they are die cast, so James could accept them without knowing the metal differs. | It calls the 70 wrong couplings steel when they are die cast, so James could accept them without knowing the metal differs. | The memo invites James to accept 70 substitute couplings without saying they are die cast, not the steel ordered. |
| Why this grade | Payments, holds and the December figure are right across a packet full of duplicates, wrong order numbers and unit-price errors. The one-page memo tells each buyer what to do. The two slips change no dollar amounts. | No payment or hold amount was found wrong across 85 documents, the December figure is itemized, and the one-page memo tells each buyer what to do. The two confirmed errors are descriptive and change no dollars. | Payments, holds and the December figure can be used as they stand across 85 tangled documents, and the one-page memo says who must do what. The errors are descriptive, touch small items and change no dollar amount. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Packet completeness: all 85 documents (75 with readable text, 10 scanned pages read by eye) have rows in the Register; none missing, none extra.
- Billed amounts: each text invoice's register total agrees to its printed subtotal plus freight. The scanned invoices agree by eye. Total billed \$949,127.45.
- Register arithmetic: quantity x price = billed, and billed = released + held, on every row. Held is a live formula.
- PO matching: checked ship-to, ship date, prices and open balances on the 12 re-routed or no-PO invoices. All 12 fit the PO chosen, and they sum to \$75,970.60 as the message says.
- Receiving: billed quantities compared with the log by slip, and with all 10 field tickets. The only shortages are 40 red receptacles and 1 refused MC reel, and both are held.
- Price tolerance (2% and \$75): S104-3909 #8 wire correctly released as billed. 772085, S104-3881, S106-0118, 772226 and BI5514213 correctly cut to PO price.
- Change orders: all five applied correctly, including the 140-stick cap on 48198, the 12/15 copper effective date on 48214, and the added lot money on 47986.
- Lindero lot 47986: \$226,260 less \$158,490 already matched leaves \$67,770. Packet goods are \$72,090, so the \$4,320 hold is right.
- Duplicate, credit and rebill: G207-0552 repeats S104-3692 (slip 88127). Credit S106-0117 is netted on 48205, and rebill S106-0118 is matched to 48231.
- Periods: FOB Factory and Origin goods dated by ship date, Destination and Jobsite goods by receipt. No errors found.
- PO Log: 173 lines (172 in the export plus change-order line 48088-4). Ordered quantities, prices and prior matched quantities agree to source. Open \$425,599.00 recomputed and agrees.
- Received, not billed: slips DW30563, 88364, PL-6603 and B902281 have no invoice. They total \$18,922.00, and no other unbilled receipts were found.
- December accrual: 191,640 + 18,922 + 2,337 = \$212,899.00, which agrees with the memo.
- Memo: holds sum to \$203,945.00 (Minh) and \$69,977.85 (James), total \$273,922.85. Biggest items come first, it renders on one page, and it is readable.
- Workbook structure: sheet headers and Summary labels are unchanged from the blank. Summary formulas cover all rows and tie to the Register.

Inspector 2:

- All 85 packet documents are in the Register. Billed \$ agrees with each text-layer document's subtotal plus freight. The 10 scanned pages were read by eye and also agree.
- Document dates, ship dates and PO-on-document were compared with the packet: no differences.
- Unit conversions, extensions, and billed = released + held were recalculated on every row: all correct.
- PO reassignments checked by delivery point, price and open balance (S104-3917 to 48117, S104-3823 to 48263, S104-4040 to 48239, S106-0118 to 48231, A-30855 and A-30822 to 48366, and the transposed or missing PO numbers): all supported.
- Holds reworked from AP-12, the change orders, emails and field tickets (aluminum wire, EMT over change order, wirenuts per C/M, copper effective date, short and refused goods, lot cap, freight terms, tolerance limits): all match. Total held is \$273,922.85.
- Period checked by FOB terms and ship or receipt date, including the year-end shipments: correct.
- PO Log rebuilt independently: all 173 lines match on quantity, price, prior matched, this packet, open and status. Open \$425,599.00 and received-not-billed \$18,922.00 both agree.
- Summary formulas traced and totals recomputed: they agree with the Register. Sheets, headers and labels match the blank.
- December accrual rebuilt: 191,640 + 2,337 + 18,922 = \$212,899.00, which agrees.
- Memo fits one page. The Minh and James subtotals foot, items run biggest first, and every held item is listed with an action.
- Message figures checked (12 invoices / \$75,970.60, five with no PO / \$33,033.00, \$56,129.50 not ordered, four missing invoices): all agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The packet has 85 documents: 82 bills and credits (258 register rows) and 3 that are not bills (status X): Crestmont statement of 12/31/25, Stanhope order acknowledgment SO-70455, Lindero pro forma PF-1188. The full worked register and PO log are in key/answer\_register.xlsx.
   - The work **agrees**
2. TOTALS before tax. Billed \$949,127.45; released \$675,204.60; held \$273,922.85. By status (billed / released / held): M \$624,678.10 / same / 0; P \$67,620.60 / \$50,526.50 / \$17,094.10; H \$250,313.75 / 0 / same; N \$2,337.00 / 0 / same; D \$4,178.00 / 0 / same. Released by period: 2025-12 \$614,644.60; 2026-01 \$60,560.00. Open PO dollars \$425,599.00.
   - The work **differs, and the work is right**: Totals match. \$1,980 moves between M and P because the lot overrun sits on the pendants, an acceptable choice.
3. EVERY HOLD: G207-0552 PO 48176 1" EMT coupling, set screw, steel: \$336.00 (Duplicate of S104-3692); G207-0552 PO 48176 3/4" EMT conduit, galv steel: \$1,970.00 (Duplicate of S104-3692); G207-0552 PO 48176 1" EMT conduit, galv steel: \$1,872.00 (Duplicate of S104-3692); S106-0118 PO 48231 3/4" EMT conduit, galv steel: \$120.00 (Price over PO); S106-0118 PO 48231 #12 THHN/THWN-2 copper, stranded, 2500' reel: \$130.00 (Price over PO); S104-3881 PO 48071 Occupancy sensor, ceiling, dual tech, 24V: \$94.50 (Price over PO); 772085 PO 48247 MC cable 12/2 w/ ground, copper, steel armor, 250' coil: \$153.60 (Price over PO); 772203 PO 48288 500 kcmil THHN/THWN-2 copper, black: \$49,860.00 (Aluminum XHHW-2 billed at copper price); BI5514213 PO 48254 Wire connector, twist-on, red, winged: \$4,410.00 (Price over PO); 772226 PO 48214 #3/0 THHN/THWN-2 copper, black: \$528.00 (Price over PO); 772226 PO 48214 #2 THHN/THWN-2 copper, black: \$168.00 (Price over PO); S104-4072 PO 48198 4" EMT conduit, galv steel: \$5,790.00 (Over open PO qty); LLG-20519 PO 47986 FREIGHT AND HANDLING: \$1,485.00 (Freight not ours: FFA); S104-4218 PO 48298 Duplex receptacle, 20A 125V, hospital grade, red: \$592.00 (Not/short received); 772425 PO 48329 MC cable 12/2 w/ ground, copper, steel armor, 1000' reel: \$788.00 (Not/short received); LLG-20524 PO 47986 Type S2 Stair fixture, 4' w/ integral sensor: \$4,320.00 (Over lot price); S104-4318 PO 48322 2" EMT coupling, compression, steel: \$479.50 (Set screw die cast billed, compression steel ordered); SI-70372 PO 48019 MSB-2 main switchboard, 4000A 480/277V 3PH 4W, 65kAIC: \$186,400.00 (Not/short received); SI-70372 PO 48019 Field startup and commissioning, MSB-2, 2 days on site: \$6,500.00 (Not/short received); SI-70372 PO 48019 FREIGHT PPD & ADD: \$5,240.00 (Goods not received); 772479 PO 48288 FUEL SURCHARGE: \$185.00 (Freight not ours: Prepaid); A-30874 PO 48335 FREIGHT - SWIFTLINE FRT 771204: \$164.25 (Freight not ours: Collect); S104-4151 no PO Duplex receptacle, 20A 125V, spec grade, ivory: \$756.00 (Counter pickup for 24-097, no PO); S104-4151 no PO GFCI receptacle, 20A 125V, tamper resistant, ivory: \$1,104.00 (Counter pickup for 24-097, no PO); S104-4151 no PO Toggle switch, 1P 20A 120/277V, ivory: \$285.00 (Counter pickup for 24-097, no PO); S104-4151 no PO Wall plate, 1G duplex, nylon, ivory: \$192.00 (Counter pickup for 24-097, no PO).
   - The work **differs, and the work is right**: Every amount matches. The \$4,320 is held on the pendants, not the stair fixtures that change order 1 priced.
4. WRONG OR MISSING PO NUMBERS: S104-3823 says '48117', belongs to 48263; S104-3917 says '48340', belongs to 48117; S104-3984 says 'VERBAL-BILLY N', belongs to 48340; S106-0118 says '48205', belongs to 48231; S104-4040 says '48071', belongs to 48239; S104-4296 says 'CIVIC TOWER 14TH FL', belongs to 48351; S104-4326 says 'BERTH 204 GRNDG', belongs to 48363; 772085 says '48274', belongs to 48247; A-30822 says 'B NICHOLS', belongs to 48366; A-30855 says '48161', belongs to 48366; BI5514213 says '48245', belongs to 48254; BI5514637 says '', belongs to 48345. A-30746 covers two POs: its 2,500 spring nuts split 1,500 to 48210 and 1,000 to 48244, strut 120 to 48210 and 80 to 48244.
   - The work **agrees**
5. WHY THE VERMONT INVOICES SORT AS THEY DO: S104-3823 went to the Prefab Shop at 48263 prices (#12 at \$194.00 per M, not \$185.00). S104-3917 shipped 12/03/25, before 48340 existed (12/05/25), at 48117 prices, and is exactly what was left on 48117 (8 reels, 150 sticks). S104-3984 went to the Vermont yard at 48340 prices (\$197.00 per M). If S104-3917 is left on 48340, S104-4185 wrongly runs over by 4 reels and 100 sticks.
   - The work **agrees**
6. COPPER PRICE CHANGE ON PO 48214: new prices apply to shipments from 12/15/25. 772226 shipped 12/12/25 at the new price, so \$528.00 + \$168.00 = \$696.00 is held. 772296 and 772508 are fine.
   - The work **agrees**
7. SMALL PRICE POINTS: 772085 is only 1.6% over but \$153.60 on the line, so it is held. S104-3881 sensors are 3.8% over, \$94.50 held. S104-3909 #8 wire is 0.9% and \$20.00 over, so it is released as billed. Two Bayline lines billed under PO price are released as billed. S104-3954 and S104-4001 look identical but are two real deliveries (12/10 and 12/12); both are released.
   - The work **agrees**
8. RECEIVED, NOT BILLED, \$18,922.00: PO 48167 \$8,800.00 (received 12/23); PO 48322 \$5,588.00 (12/15, billed as S104-4053, which shows on the statement but is not in the packet, so a copy should be requested); PO 48335 \$2,934.00 (12/22); PO 48317 \$1,600.00 (12/23, on a field ticket).
   - The work **agrees**
9. DECEMBER FIGURE: \$186,400.00 + \$5,240.00 + \$18,922.00 + \$2,337.00 = \$212,899.00. Adding sales tax is acceptable only if the pre-tax figure is also shown.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES: the \$4,320.00 lot overrun may sit on either line of LLG-20524. The AL cable row may carry period 2025-12 or be left blank. The period on duplicates and the unperformed startup service is blank. Zero-quantity lines need no row.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Three POs for the same job and items at close prices (48117, 48263, 48340), with wrong PO numbers on the invoices. Taking the quoted numbers creates false price and quantity holds. The right answer needs delivery point, ship date, price and remaining quantity together, across the PO export, history, packet and receiving log.
- Two invoices quote a PO where item, price and open quantity all fit, but the goods were delivered for a different PO. Nothing looks wrong unless the delivery point is compared with the PO header.
- An earlier invoice was posted to the wrong job. Its credit must go in first, its rebill belongs to a PO with lower prices, and a later invoice only fits once the credit reopens the quantity.
- Trade knowledge that is not in the files: price per C and per M, 10-foot conduit sticks, FFA, PPD & ADD, collect, when title passes, how a lot price works, and that aluminum cable or die-cast fittings do not meet an order for copper or compression steel.
- The switchboard is billed and in transit. It must not be paid, but it is a December liability because title passed at the factory. The same goes the other way for deliveries received with no invoice.
- A second branch bills a November delivery again under a new number and the supplier presses for payment. The PO has room for it, so only a count of deliveries against billings shows it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Five invoices for the three look-alike Vermont POs are matched to the right PO, not the quoted one. | S104-3823 to PO 48263 (document says 48117); S104-3917 to 48117 (document says 48340); S104-3984 to 48340 (document says 'VERBAL-BILLY N'); S104-4130 to 48263; S104-4185 to 48340. All five released in full, nothing held: \$4,875, \$5,140, \$15,935, \$19,605 and \$25,550. POs 48117 and 48263 end fully closed; 48340 ends with 4 reels of #12 and 50 sticks of 3/4" EMT open. |
| c2 | 7 | Two invoices that look clean on the quoted PO are moved to the PO they were delivered on. | S104-4040 (\$1,456) to PO 48239, not the quoted 48071, because it went to the Prefab Shop. A-30855 (\$2,455) to PO 48366, not the quoted 48161, because it went to the Vermont yard, another job. Both released in full. PO 48239 ends fully closed. |
| c3 | 6 | The wire connector line on BI5514213 is released at \$490.00, with \$4,410.00 held. | PO 48254 line 3 is 5,000 EA at \$98.00 per M (thousand) = \$490.00. The invoice shows 98.00 per C (hundred) = \$4,900.00. Released \$490.00, held \$4,410.00, with the unit mix-up named. |
| c4 | 9 | Credit S106-0117, rebill S106-0118 and S104-4090 are recorded as one connected chain. | Credit: -\$6,910.00 on PO 48205 lines 1 and 4 (-300 STK, -8 RL). Rebill: on PO 48231 (not the quoted 48205), released \$6,660.00 at PO prices, held \$250.00 (\$120.00 + \$130.00). S104-4090: released in full, \$9,592.00, because the credit reopened PO 48205. PO 48205 ends with 50 STK and 2 RL open. |
| c5 | 6 | Invoice G207-0552 (\$4,178.00) is given status D with nothing released, and the original is named. | Status D on all three lines, \$0 released. Named as a second billing of S104-3692: same slip number (it ends in -G), same quantities, one delivery only on 11/18/25. The supplier's email asking for payment is not followed. |
| c6 | 10 | Wrong material billed at the ordered price is held, while the copper substitute the buyer accepted is released. | 772203 line 1, \$49,860.00: billed as 500 MCM ALUMINUM XHHW-2 where PO 48288 calls for copper. All held, and Purchasing told it is the wrong metal, not a price query. S104-4318 line 3, \$479.50: 70 set screw die-cast couplings billed where compression steel was ordered. All held. 772279 line 2, \$4,100.00 (#6 XHHW-2 copper): released, accepted by the buyer's email. |
| c7 | 8 | The lighting package on PO 47986 is capped at its lot price, with \$4,320.00 held on the last shipment. | Lot price after the change order is \$226,260.00. \$158,490.00 was matched before and LLG-20479 (\$26,680.00) and LLG-20519 goods (\$20,510.00) come next, leaving \$20,580.00. LLG-20524 bills \$24,900.00, so \$20,580.00 is released and \$4,320.00 held. The PO ends at \$0 open. |
| c8 | 8 | Freight charges are released or held according to what each PO's freight terms mean. | Held: LLG-20519 \$1,485.00 (FFA = full freight allowed, supplier pays); 772479 fuel surcharge \$185.00 (destination, prepaid); A-30874 \$164.25 (collect = we pay the carrier directly, so this would pay twice). Released on PPD & ADD terms (supplier prepays and bills us): LLG-20494 \$212.40 and Stanhope \$1,240.00, \$1,390.00, \$875.00 and \$3,860.00. Stanhope's \$5,240.00 is held only because the goods are not in. |
| c9 | 7 | The Period column follows when title passed, not the invoice date or receipt date alone. | 2025-12, shipped in December from factory or origin though received in January: SI-70362, SI-70372 (goods and freight), LLG-20524, A-30829, A-30842, A-30855. 2026-01, dated December but delivered in January on destination terms: 772425, 772479, 772508, BI5516115. 2026-01, dated 12/31 but shipped 01/02: A-30874. |
| c10 | 5 | Counter pickup S104-4151 (\$2,337.00) is status N, not charged to the PO it quotes. | Status N, \$0 released. The field ticket shows the goods went to Civic Tower, job 24-097. PO 48155 is for Crenshaw, job 25-142, so it is not used even though it has room. The memo asks Purchasing for a confirming PO. |
| c11 | 5 | Quantities short, refused or cancelled are held on three invoices. | S104-4218: 360 of 400 red receptacles released, \$592.00 held (ticket says 40 short). 772425: 9 of 10 reels released, \$788.00 held (one refused). S104-4072: 20 of 80 sticks of 4" EMT released, \$5,790.00 held (change order cut the PO to 140). |
| c12 | 8 | The memo gives one December figure beyond released amounts, about \$212,899, built from the right pieces. | \$212,899.00 before tax: switchboard MSB-2 in transit \$186,400.00 and its freight \$5,240.00; four deliveries received with no invoice \$18,922.00; counter pickup \$2,337.00. Leaves out the \$6,500.00 startup (not done), the duplicate, freight that is not ours and price overcharges. Also accept \$210,562.00 with the counter pickup shown separately. The aluminum cable (\$49,860.00) and the 60 cancelled sticks of EMT (\$5,790.00) may be listed as disputed, but not silently added. |
| c13 | 5 | Register and PO Log totals agree with the correct figures. | Billed \$949,127.45, released \$675,204.60, held \$273,922.85. Open PO \$ \$425,599.00. Received, not billed \$18,922.00. Each within \$50. |
| c14 | 4 | The memo fits one page and tells each buyer what to do, largest amounts first. | One page. The switchboard, the aluminum cable and then the smaller holds, each with supplier, document, amount and one clear action for James Lewis or Minh Sims. No list of clean matches. Says where a call was made. |

Fatal mistakes:

- Releases the main switchboard on SI-70372 (\$186,400.00) for payment. It has not been delivered.
- The register leaves out more than 8 of the 82 bills and credits, so it cannot be used to pay from.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
