# Requisition material for three electrical jobs

[All jobs](../../../README.md) › [Construction](../../README.md) › [Helpers--Electricians](../README.md) › everyday assignment for O\*NET task 4849

> **O\*NET task:** Requisition materials, using warehouse requisition or release forms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a journeyman's material lists for three transit facility jobs into completed warehouse requisitions and supplier release forms, using spare truck stock first. |
|:---|:---|
| Employer (invented) | Bayou Region Transit Authority, Houston, TX |
| To hand over | Two Excel workbooks: three warehouse requisitions and four material release forms |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frances Garza <fgarza@bayouregiontransit.org>  
> **To:** Jordan Graham <jgraham@bayouregiontransit.org>  
> **Cc:** Wei Reyes <wreyes@bayouregiontransit.org>  
> **Date:** Tuesday, August 11, 2026, 1:42 PM  
> **Subject:** Material for the next three jobs - requisitions and releases
>
> Jordan,
>
> Please write up the material for the three jobs you and Wei have coming: the Northline high bays (26-14473), the Hardy Yard brake shop circuits (26-14502) and the Cypress Bend lot lights (26-14518). I need the forms before noon tomorrow so I can sign them and get them to Stores by the cutoff.
>
> Wei walked all three jobs yesterday and his lists are attached. Where he gave runs instead of counts, figure the pipe, fittings, straps and wire from the runs using our shop ordering notes. Those are on the last page of the Stores guide. Use what we can spare off Truck 412 first. Your count from last night is attached.
>
> Send me two Excel files:
>
> 1. The WR-7 warehouse requisitions, one tab per work order, with the truck stock section filled in so Wei knows what to pull.
> 2. The RL-3 releases for whatever has to come from the contract suppliers, one tab per release.
>
> Use the blank forms as they are and date them tomorrow, August 12. Put your name as requester with the shop phone, 713-555-0150. Print the approver names and leave the signatures for us.
>
> Attached: work orders, Wei's lists, the Stores stock report from this morning, the contract price schedules, the truck count, both blank forms and the Stores guide.
>
> Thanks,
>
> Frances Garza  
> Electrical Shop Supervisor, Facilities Maintenance  
> Bayou Region Transit Authority

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Electrical\_Contract\_Price\_Schedules.pdf](inputs/Electrical_Contract_Price_Schedules.pdf) · PDF, 9 KB
- [RL-3\_Material\_Release\_blank.xlsx](inputs/RL-3_Material_Release_blank.xlsx) · Excel workbook, 7 KB
- [Reyes\_Material\_Lists.pdf](inputs/Reyes_Material_Lists.pdf) · PDF, 10 KB
- [Stock\_Status\_Class26\_2026-08-11.xlsx](inputs/Stock_Status_Class26_2026-08-11.xlsx) · Excel workbook, 19 KB
- [Stores\_Requisition\_and\_Release\_Guide.docx](inputs/Stores_Requisition_and_Release_Guide.docx) · Word document, 39 KB
- [Truck\_412\_Count\_2026-08-10.xlsx](inputs/Truck_412_Count_2026-08-10.xlsx) · Excel workbook, 7 KB
- [WR-7\_Warehouse\_Requisition\_blank.xlsx](inputs/WR-7_Warehouse_Requisition_blank.xlsx) · Excel workbook, 8 KB
- [Work\_Orders\_26-14473\_14502\_14518.pdf](inputs/Work_Orders_26-14473_14502_14518.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RL-3\_Releases\_2026-08-12.xlsx](output/RL-3_Releases_2026-08-12.xlsx) · Excel workbook, 16 KB
- [WR-7\_Requisitions\_2026-08-12.xlsx](output/WR-7_Requisitions_2026-08-12.xlsx) · Excel workbook, 19 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Frances,
>
> The forms are ready for your signature: three WR-7s and four RL-3s, dated August 12. **Priya Vega also has to sign three of them** because they're over \$2,500.
>
> | Work order | Form | Total | Date required | Signers |
> |---|---|---|---|---|
> | 26-14473 Northline | WR-7, Pickup | \$439.20 | Fri 8/21 | You |
> | | RL-3 Lone Prairie | \$3,522.00 | Fri 8/21 | You **and Priya** |
> | 26-14502 Hardy Yard | WR-7, Deliver | \$1,508.79 | Tue 8/25 | You |
> | | RL-3 Gulf Crescent | \$621.50 | Tue 8/25 | You |
> | 26-14518 Cypress Bend | WR-7, Deliver | \$2,707.78 | Fri 8/28 | You **and Priya** |
> | | RL-3 Gulf Crescent | \$414.90 | Fri 8/28 | You |
> | | RL-3 Lone Prairie | \$2,734.80 | Fri 8/28 | You **and Priya** |
>
> **Watch these**
> - **Cypress Bend light heads:** These take 10 working days. If the release goes out tomorrow, they're due 8/26, two working days before we need them. The last safe day to send it is Friday 8/14. If it waits for next Wednesday's cutoff, they arrive 9/2, after the job starts 8/31.
> - **#8 black for Cypress Bend:** We need 1,628 ft and Stores has 1,150 ft available; the rest of their 1,900 ft is reserved. I requested all 1,150 ft and put one 500 ft reel on the Gulf Crescent release for the balance.
>     - **For Wei:** to avoid a splice, pull HH-4 to P9 and one 118 ft run from the reel (464 ft with make-up). The other four runs take 1,016 ft from the Stores wire.
> - **HP-1 breaker for Hardy Yard:** Stores has only two of the 3-pole 30s available, and the outage is set for 6:00 a.m. on 8/26.
>
> **How I figured it**
> - **Truck stock:** I gave it out in job start order, above the truck minimums only. Section 2 tells Wei where each item is on the truck and whether the rest is coming from Stores.
> - **Wire off the truck:** Only Hardy Yard's #12 black, blue and green and #10 green come off the truck. It couldn't cover the full amount of any other color or cable.
> - **Taps for Cypress Bend:** Stores carries the 3-port taps, so those are on the WR-7. They don't stock the 4-port, so those are on the Gulf Crescent release.
>
> **Please check:** The RL-3 has a Purchasing line the guide doesn't explain. I printed Abigail Ivanova there because she's the contract administrator. "Received by" on the WR-7s is blank for whoever picks up or receives the material.
>
> Files are in output/:
> - WR-7_Requisitions_2026-08-12.xlsx
> - RL-3_Releases_2026-08-12.xlsx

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

- **Nothing**. I reworked the pipe, wire, fittings and truck stock figures and they match. Items, prices, dates, delivery points and approver names follow the shop's rules, so the forms are ready to sign and send.
- **Nothing** (counts). I refigured the pipe, wire, fittings, truck stock, shortages, prices, dates and approvals against the shop's rules, and everything matches. The forms are complete and ready for the supervisor to sign.
- **Nothing**. I recalculated the pipe, fittings, straps, wire and truck quantities, and they match the shop's rules. Suppliers, prices, dates, delivery points and approver names are also right, so the forms can be signed and sent.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All seven forms are ready to sign. Quantities, stock numbers, prices, dates, delivery points and approvals match the job lists and shop rules, spare truck stock is used correctly, and the Stores shortage of black wire is covered by a supplier order. No mistakes found.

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
| What it does best | Every pipe, fitting, strap and wire quantity I recalculated from the measured runs matches the shop rules, truck minimums and available stock. | Every pipe, strap, anchor and wire quantity follows the shop rules, with truck stock split correctly between jobs and stores. | Every pipe, fitting, strap and wire quantity I refigured from the runs matches the shop rules, with truck stock split correctly between jobs. |
| What holds it back | It gives no short note on how the run quantities were worked out, so the supervisor must recompute them to check. | No calculation summary shows how the run-based quantities were worked out, so the supervisor must refigure them to check. | No short cover note points out the one split wire order or which forms need the manager's signature. |
| Why this grade | The forms can be signed as they stand. Quantities, truck pulls, the short black wire, contract items, dates and approvals all follow the rules, where most people would slip on at least one or two. | The supervisor can sign these forms as they stand. Quantities, part choices, truck pulls, the short wire balance, dates and approval limits all check out, where most people would slip on at least one. | All seven forms can be signed as they stand. Quantities, stock numbers, prices, dates, charge codes and approvers check out, including traps such as reserved stock and truck minimums where most people would slip at least once. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I refigured the quantities, truck stock, prices, dates and approvals against the source papers and they all agree. The official forms are intact and complete, so they can be signed and sent to Stores.
- **Nothing** (counts). I refigured pipe, fittings, wire, truck stock, prices, dates and signers against the source files, and all of it matched. The forms follow the rules, and the message flags the tight deliveries. They can be signed and sent.
- **Nothing**. I recalculated the pipe, fittings, straps, wire and truck stock, and they match the shop rules. Stock numbers, contract lines, dates, charge codes and approvers are right. The forms can be signed and sent.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All seven forms are ready to sign: quantities, stock numbers, prices, truck stock, dates and approvers match the source files and shop rules. The message also flags the tight light delivery and the short wire correctly. Nothing was found wrong.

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
| What it does best | Every pipe, fitting, strap and wire quantity follows the shop rules exactly, with truck stock correctly shared across the three jobs. | Every quantity, truck split, stock number, date and approval follows the shop's rules, including the short #8 black wire and its balance release. | Every pipe, fitting, strap, wire and truck-stock figure I recalculated from the runs and shop rules came out right, with correct stock numbers and prices. |
| What holds it back | The covering message is somewhat dense, and the wire-pulling tip for Wei appears only there, not on the forms he will use. | The cover message is somewhat dense, and the Purchasing approver's name is an assumption left for Frances to confirm. | The covering message is somewhat dense, and the printed Purchasing name is an assumption Frances has to confirm. |
| Why this grade | I recalculated the quantities, stock choices, prices, dates and signers, and all were right. Most people would slip somewhere in this many rules. It also warns about the tight light delivery and the wire shortage. | The forms can be signed as they stand. Pipe, wire and fittings recalculate correctly, and the right items were chosen. The message also warns about tight light delivery and avoiding a splice, where most people would slip somewhere. | All seven forms can be signed as they stand. Quantities, stock splits, dates and approvals follow the rules, where most people would slip somewhere. The message also warns about late light heads and short wire, with a workable no-splice plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refigured pipe, connectors, couplings, straps and Tapcons from the runs using the shop notes: 18 LG 3/4 EMT, 8 LG 1/2 EMT, 75 LG PVC, 46 straps and 66 Tapcons. All match.
- Refigured every wire color with make-up plus 10 percent: #12 black 97, red 141, blue 183, white 421, green 183; #10 117 each; #8 black 1,628, #8 green 814; pole leads 212; MC 212. All match.
- Checked truck stock against count less minimum, shared out in job start order. No item is overdrawn, and the wire-piecing rule was followed.
- Compared every WR-7 line with the stock report for number, description, U/I, pack rounding, unit cost, Available and status. All agree; #8 black is correctly held to 1,150 ft available with the balance on an RL-3.
- Compared every RL-3 line with the price schedules for line number, catalog number, unit, price, lead time and N/S reason. All agree, and the voltage, color temperature, mount and hub size are right.
- Re-added all totals: 439.20, 1,508.79, 2,707.78, 3,522.00, 621.50, 414.90 and 2,734.80. All are correct, and Priya Vega is printed on the three forms over \$2,500.
- Checked headers, charge codes, delivery points, contacts, Pickup/Deliver and required dates (8/21, 8/25, 8/28) against the work orders and guide. All are correct.
- Checked the message: 10-working-day lead gives 8/26, last safe send date is 8/14, and sending 8/19 gives 9/2. The no-splice plan of 464 ft from the reel and 1,016 ft from Stores works.
- Compared both workbooks cell by cell with the blank forms. Labels, formulas, number formats, merged cells and print areas are intact.
- Looked at four of the seven page images (all three WR-7s and the Cypress Bend Gulf Crescent RL-3). Nothing is cut off or overlapping.

Inspector 2:

- Refigured Hardy Yard pipe, fittings, straps and Tapcons from Wei's runs by the shop notes: 18 + 8 lengths, 6 + 10 connectors, 18 + 8 couplings, 26 + 20 straps, 66 Tapcons. All match.
- Refigured Hardy Yard wire with 6 ft make-up and 10 percent: #12 black 97, red 141, blue 183, white 421, green 183; #10 117 ft each color. All match.
- Refigured Cypress Bend: 75 lengths of PVC, #8 black 1,628 ft, #8 green 814 ft ordered as 825, pole leads 212 ft per color. All match.
- Refigured Northline: MC 212 ft is 1 coil, and all counts match Wei's list after truck stock.
- Added up truck stock use across the three jobs: nothing goes below a truck minimum, job start order is followed, and the no-piecing wire rule is followed.
- Checked every WR-7 line by script against the stock report: numbers, descriptions, units, costs and Available all agree. The only difference is a balance note added to the #8 black description.
- Checked RL-3 lines against the price schedules: contract line, catalog number, price, lead time, voltage, mount and N/S reason are all correct.
- Recalculated form totals: 439.20, 1,508.79, 2,707.78, 3,522.00, 621.50, 414.90 and 2,734.80. All match the forms and the message, and the three over \$2,500 carry Priya Vega.
- Checked dates required, Pickup or Deliver, ship-to addresses, contacts and charge codes against the work orders and guide. All correct.
- Checked the message's lead-time dates (8/26, 8/14 last safe day, 9/2) and the #8 black no-splice split (464 ft and 1,016 ft). All correct.
- Compared the filled forms with the blanks: labels, formulas, merged cells and print areas are unchanged. Page images of all three WR-7s and two of the four RL-3s read cleanly.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The requisitions and releases cover the three jobs, follow the stock and ordering rules, and are ready for the requested approvals.
- **Muse Ember (Meta): nothing**. All three requisitions and four releases were rechecked against the work orders, stock, truck count, ordering notes and contract prices; quantities, truck allocations, totals, dates and signers are correct, so the forms can be signed and sent to Stores as they stand.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Form set: 3 WR-7s (one per work order) and 4 RL-3s: 26-14473 on BPA-25-0142; 26-14502 on BPA-24-0317; 26-14518 on BPA-24-0317 and on BPA-25-0142. Dates required are the working day before start: 08/21, 08/25 and 08/28/2026. 14473 is Pickup; 14502 and 14518 are Deliver because they include conduit.
   - The work **agrees**
2. 26-14473 WR-7, total \$439.20: 20 EA deep 4-sq box 260533-A102, 24 EA KO cover -B102, 1 PK pigtails 260526-0010, 1 BX 1/4-20 strut nuts 260529-0425, 1 CL 277 V brown/gray MC 260519-2007 (24 x 8 ft x 1.10 = 212 ft), 1 BX MC connectors 260533-1501, 1 BX strut clips 260529-0290, 1 HID lamp carton 265113-0081. Truck: 4 boxes, 5 pigtails, 48 machine screws, 10 MC connectors, 144 red and 48 orange wire nuts, 2 black tape.
   - The work **agrees**
3. 26-14502 takeoff: 3/4 EMT 156 ft = 18 lengths, 1/2 EMT 68 ft = 8 lengths; straps 26 (3/4) and 20 (1/2); connectors 6 and 10; masonry screws 66; #12 black 97, red 141, blue 183, white 421, green 183 ft; #10 brown, orange, yellow, green 117 ft each.
   - The work **agrees**
4. 26-14502 WR-7, total \$1,508.79, 20 lines: 6 LG 1/2 EMT, 18 LG 3/4 EMT, 1 BX each of 3/4 couplings, 1/2 connectors, 3/4 straps and 1/4x1-1/4 masonry screws, 1 RL each of #12 red, #12 white, #10 brown, orange and yellow, 6 deep boxes, 3 GFCI/duplex covers, 3 two-duplex covers, 3 GFCI 262726-0310, 4 gray duplex, 1 PK pigtails, 1 BX red wire nuts, 3 QOB120 262816-0220, 1 EDB34030 262816-0433. Truck: 2 LG 1/2 EMT, 8 1/2 and 2 3/4 couplings, 6 3/4 connectors, 20 1/2 and 10 3/4 straps, 45 masonry screws, #12 black 97, blue 183, green 183 ft, #10 green 117 ft, 5 duplex, 16 red wire nuts, 3 FRS-R-30, 2 black tape.
   - The work **agrees**
5. 26-14518 takeoff: 680 ft of 1 in PVC = 75 lengths; #8 black (680 + 60) x 2 x 1.10 = 1,628, ordered as 1,650 ft; #8 green 814, ordered as 825 ft; pole leads 6 x 32 x 1.10 = 212 ft each of #12 brown, orange and green. Stores has only 1,150 ft of #8 black available (1,900 less 750 reserved), so 1,150 ft goes on the WR-7 and the 500 ft balance is one reel on BPA-24-0317.
   - The work **agrees**
6. 26-14518 WR-7, total \$2,707.78, 15 lines: 75 LG PVC, 12 each ells, couplings and bell ends, 1 QT cement, 4 duct seal, 1 RL warning tape, 1,150 ft #8 black, 825 ft #8 green, 1 RL each #12 brown, orange and green, 14 three-port taps 260519-4021, 12 fuse holders 262816-0750, 2 BX KTK-5. Truck: 1 QT primer, 2 duct seal, 1 brown, 1 orange and 3 black tape.
   - The work **agrees**
7. RL-3s: 26-14473 Lone Prairie \$3,522.00 (24 HBR-150-50K-UNV line 0115, 24 HBR-SC line 0135); 26-14502 Gulf Crescent \$621.50 (H361, 430R7W, BBA2030-75, 1 each); 26-14518 Gulf Crescent \$414.90 (7 UTW-4P4, 2 HHC-35, 1 WR08BK500 reason S); 26-14518 Lone Prairie \$2,734.80 (6 ALX-200-T3-40K-HV-AM line 0215, 6 SC-TL line 0315).
   - The work **agrees**
8. Approvals: Frances Garza on all seven forms. Priya Vega is also needed on the three over \$2,500: the 26-14518 WR-7 and both Lone Prairie releases.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
