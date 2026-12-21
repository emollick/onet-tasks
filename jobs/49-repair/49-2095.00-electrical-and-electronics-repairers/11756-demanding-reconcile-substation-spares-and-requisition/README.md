# Reconcile substation spares and requisition outage parts

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electrical and Electronics Repairers, Powerhouse, Substation, and Relay](../README.md) › demanding assignment for O\*NET task 11756

> **O\*NET task:** Maintain inventories of spare parts for all equipment, requisitioning parts as necessary.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a small energy company's electrical spare parts ledger, write vendor requisitions within a fixed budget, and explain the choices to its general manager. |
|:---|:---|
| Employer (invented) | Whetstone District Energy, Columbus, OH |
| To hand over | Excel inventory ledger, Excel requisition file with one tab per vendor, and a Word memo of up to two pages |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **20 minutes**, so 98.5% of a person's time is saved (three judges: nothing, 20 minutes, 30 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** George Espinoza, Electrical Maintenance Supervisor <gespinoza@whetstonedistrict.com>  
> **To:** Arjun Bailey <abailey@whetstonedistrict.com>  
> **Date:** Monday, February 16, 2026, 7:20 AM  
> **Subject:** FW: Spares before the spring outages
>
> Arjun,
>
> Katherine's note is below. I'd like you to take this one start to finish. Everything is in the inputs folder: the January 31 ledger, last week's count, stores tickets, equipment register, outage scope, open POs, the email chain with Melissa and Crystal, three vendor quotes, SP-07 and the blank requisition form.
>
> I need three things by end of day Wednesday:
>
> 1. The spare parts ledger brought up to date, as an Excel workbook. Every stock number, all three storerooms, through tickets dated February 13. Show what we have, what we can use, what is reserved and on order, and where each item stands against its minimum. Include the count differences and the causes.
> 2. Requisitions on form SP-07A, in Excel, one per vendor, filled in and ready for signature. Put them in one file with a tab for each vendor.
> 3. A memo to Katherine, Word, two pages at most. She is not an electrician. Tell her what we're buying and why, what we're leaving off and what that exposes us to, and anything that has to happen before or during the outages so the parts are there and fit to use.
>
> If you have to assume something, pick the sensible answer and say so in the memo. I'll be at Dodridge most of Monday and Tuesday.
>
> George
>
> ---------- Forwarded message ----------  
> **From:** Katherine Dixon, General Manager <kdixon@whetstonedistrict.com>  
> **To:** George Espinoza  
> **Date:** Friday, February 13, 2026, 4:55 PM  
> **Subject:** Spares before the spring outages
>
> George,
>
> I want the spare parts settled before we start taking equipment out. Please send me the updated inventory and whatever needs to be ordered.
>
> The spares account, 5710, has \$31,200 left after open POs. That has to last through June 30, freight included. The board set it and I can't add to it. New money starts July 1.
>
> I can sign on Friday the 20th.
>
> Katherine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Email\_open\_orders\_2026-02-13.eml](inputs/Email_open_orders_2026-02-13.eml) · email, 3 KB
- [Equipment\_Register\_2026.xlsx](inputs/Equipment_Register_2026.xlsx) · Excel workbook, 14 KB
- [Open\_POs\_2026-02-13.csv](inputs/Open_POs_2026-02-13.csv) · CSV table, 1 KB
- [Physical\_Count\_2026-02.pdf](inputs/Physical_Count_2026-02.pdf) · PDF, 32 KB
- [Quote\_GreatMiami\_GM-11862.pdf](inputs/Quote_GreatMiami_GM-11862.pdf) · PDF, 4 KB
- [Quote\_Midstate\_Q-26-0417.pdf](inputs/Quote_Midstate_Q-26-0417.pdf) · PDF, 4 KB
- [Quote\_SciotoElectric\_88231.pdf](inputs/Quote_SciotoElectric_88231.pdf) · PDF, 4 KB
- [SP-07A\_Requisition\_Form.xlsx](inputs/SP-07A_Requisition_Form.xlsx) · Excel workbook, 8 KB
- [SP-07\_Spare\_Parts\_Procedure.docx](inputs/SP-07_Spare_Parts_Procedure.docx) · Word document, 38 KB
- [Spares\_Ledger\_2026-01-31.xlsx](inputs/Spares_Ledger_2026-01-31.xlsx) · Excel workbook, 29 KB
- [Spring\_2026\_Outage\_Scope\_rev2.docx](inputs/Spring_2026_Outage_Scope_rev2.docx) · Word document, 38 KB
- [Stores\_Tickets\_2025-11\_to\_2026-02-13.csv](inputs/Stores_Tickets_2025-11_to_2026-02-13.csv) · CSV table, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Spring\_Spares\_2026-02-18.docx](output/Memo_Spring_Spares_2026-02-18.docx) · Word document, 40 KB
- [Requisitions\_SP-07A\_2026-02.xlsx](output/Requisitions_SP-07A_2026-02.xlsx) · Excel workbook, 15 KB
- [Spare\_Parts\_Ledger\_2026-02-13.xlsx](output/Spare_Parts_Ledger_2026-02-13.xlsx) · Excel workbook, 107 KB

Memo\_Spring\_Spares\_2026-02-18.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Spring_Spares_2026-02-18.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Spring_Spares_2026-02-18.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> George,
>
> The updated ledger, the requisitions and the memo to Katherine are done. The three orders total \$30,560.10 with freight, which leaves \$639.90 in 5710 through June 30.
>
> | Order | Total | Signs |
> |---|---|---|
> | Great Miami | \$20,065.00 | Katherine |
> | Midstate | \$6,075.00 | You |
> | Scioto | \$4,420.10 | You |
>
> **Can't wait**
> - **Great Miami order:** it has to go out Friday the 20th. The quote ends February 25, and the T3 contact set takes ten weeks. It is due May 1 and has to be staged at Dodridge by May 4.
> - **Spare 69 kV bushing:** it is lying flat in cold storage. Stand it up now and test it by March 6. If it fails, there is no replacement before September, and the April 18 crane job is off.
> - **Feeder relay s/n 19-20447:** it failed in November and is back in the good bin at Kinnear. Tag it before someone puts it in 52-K8. It is under warranty.
>
> **Left off until July 1 (about \$15,060)**
> - **Vacuum interrupter set:** the last one went into 52-P5 on February 12. 52-SPR covers the 1200 A, 125 V breakers, but not Dodridge.
> - **Shelf LTC contact set:** there will be none on the shelf after the T2 and T3 overhauls.
>
> **Please confirm**
> 1. **LTC contact sets:** can T2 use the set in stores, with the new one going to T3? The scope has it the other way round. This saves the \$1,040 expedite charge.
> 2. **Scrap load:** can we hold back AM-138 contact sets and OC-51 relays from the May 18 pickup? I left both off the orders on that basis.
> 3. **Rev 3:** Crystal would need to add both changes, the T2 lockout, and the GD-70B monitor for 52-692.
>
> **For you to follow up**
> - Five count differences have no explanation.
> - SF6 is 178 lb short by weight, and the tickets explain only part of it.
> - Melissa should close PO 25-328, PO 26-006 line 2 and PO 25-334. The last one was cancelled and should return \$540, which I have not counted.
>
> I gave the 48 V VB-15 coils their own stock numbers, 10-0106 and 10-0107. Requisition numbers, PO numbers and signatures are blank.
>
> Files are in output/:
> - Spare_Parts_Ledger_2026-02-13.xlsx
> - Requisitions_SP-07A_2026-02.xlsx
> - Memo_Spring_Spares_2026-02-18.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Orders, quantities, prices and stock figures hold up, and the main traps were caught. The memo's loose lines on waiting times and fallback parts change no decision; the true arrival dates sit beside them, and the ledger flags the oil question.
- **20 minutes** (counts). The orders, prices and ledger are sound and ready to sign. But an open question about oil, noted only in the ledger, could need money these orders use up, and one memo sentence names the wrong job at risk.
  - Ask the outage planner whether one oil drum per tap changer job is enough, since each holds three, and put the answer in the memo before the money is committed. (15 minutes)
  - Correct the memo's fallback for worn T1 contacts: the only set on hand in April is T2's, so T2's overhaul is at risk, not Dodridge's. (5 minutes)
- **30 minutes**. The stock figures, orders and costs hold up and can be signed. But the memo understates how long a failure would last, names the wrong job at risk, and leaves an open oil question buried in the ledger.
  - Ask the outage planner whether one oil drum per tap changer job is enough, then tell George and Katherine the answer before the remaining money is committed. (15 minutes)
  - Correct the memo's waiting times: with no money until July 1, a failure now means waiting until about October 7 or September 9, not 14 or ten weeks. (8 minutes)
  - Correct the memo's fallback for worn T1 contacts: the only set on hand in April is reserved for T2, so T2's overhaul is the job at risk. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says that if transformer T1's contacts prove worn in April, the fallback is Dodridge's set. That set arrives May 1. The only one on hand is reserved for T2's overhaul days later, so T2's job is what is at risk. *(reasoning or advice)*
2. The memo tells the general manager a failure would mean waiting 14 weeks for a breaker interrupter, or ten for a contact set. No money is left to order before July 1, so the real waits run to about October 7 and September 9. *(reasoning or advice)*
3. The ledger notes that one oil drum per tap changer job is only a top-up, since each holds three drums, and says to confirm it. Neither memo nor message raises this, though assumptions were to be stated and the remaining money cannot buy another drum. *(missing)*

The verdict: The stock ledger, order quantities, prices and delivery dates are right, and the requisitions are ready to sign. The memo, however, understates how long the district would wait for deferred parts, names the wrong fallback for April, and leaves out an open question about oil.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It catches the costly traps: the bushing stored flat, the failed relay in the good bin, wrong-voltage coils, unsafe substitutes and the cancelled order. | It catches nearly every trap in the files, including the flat-stored bushing, failed relay, wrong-voltage coil and unsuitable cheap substitutes, while staying within budget. | It catches nearly every hidden problem: the failed relay in the good bin, the bushing stored flat, wrong-voltage coils, unsafe substitutes and short gas. |
| What holds it back | The memo understates some risks: waits given as 14 and ten weeks really run to autumn, and worn T1 contacts would threaten T2's job. | The memo understates waits for deferred parts, misstates the fallback if T1's contacts are worn, and leaves the oil drum question buried in the ledger. | The memo understates some risks to the manager: real waits for deferred parts are longer, and worn T1 contacts would threaten T2's job. |
| Why this grade | The orders are correct, within budget and ready to sign, and the ledger reconciles with causes shown. Most experienced people would miss several hidden problems it found. The memo's slips need a short correction but change no purchase. | The orders are correct, within budget and ready to sign, and the ledger traces every count difference. The memo's slips on waiting times are softened by the arrival dates printed beside them. Most professionals would miss more. | The orders are correct, within budget and ready to sign, and the ledger is traceable. Most professionals would miss several of the traps it caught. Its errors are in how the memo words risks, not in what gets bought. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 154 stock numbers by storeroom from the count PDF plus tickets dated after each storeroom's count. Every quantity matches the submitted ledger; the only change is the intended 48 V coil split.
- Compared the count with the ledger rolled to each count date. All differences and causes match, including the five unexplained ones and the 178 lb of SF6.
- Recalculated positions against minimums. The 20 stock numbers below minimum, and the reset Class A figures, are right.
- Checked requisition quantities, prices, selling units, freight and SF6 handling against the three quotes. \$20,065.00, \$6,075.00 and \$4,420.10 total \$30,560.10, leaving \$639.90.
- Checked lead times, staging dates, quote expiry dates and approval limits. All are right.
- Checked technical choices: nitrile not EPDM, DC-rated fuses, LO-90-125, GD-70B, coil voltages, relay warranty, glove test date, gasket cure dates and bushing storage. All are sound.
- Looked at the memo pages, the three requisition pages and a ledger page. All are readable, and the memo is two pages.
- Compared the memo's exposure statements with its own budget and delivery dates. Two do not hold up.
- Looked for assumptions noted in the workbook but missing from the memo and message. Found one, on LTC oil.

Inspector 2:

- Rolled the count forward by code for all storerooms and compared with the ledger: every PL/KN/DD quantity matches, apart from the intended 48 V coil split. Value on hand of \$133,607.25 agrees.
- Rebuilt the count differences: the same 11 stock numbers come out, with correct causes for the motor move, the T-4259 wrong number and the double-posted T-4276.
- Reset Class A min/max from the equipment register and scope: all agree, including the 13 and 5 split of VB-15 breakers and 3 AM-138 after phase 1.
- Reserved parts checked against scope rev 2 plus job 2.11: complete and correct.
- Open POs checked against tickets and vendor notices: 25-328, 26-006 line 2 and 25-334 are handled correctly, and the SPK-15-48 kit is counted.
- Below-minimum list and order quantities: 20 items, quantities and selling-unit rounding are correct.
- Requisition prices, part numbers, freight and hazmat checked against the quotes: \$20,065.00 + \$6,075.00 + \$4,420.10 = \$30,560.10, leaving \$639.90.
- Dates checked: May 1, Apr 3, Sep 18, Oct 7, Sep 9, quote expiries and staging dates are all correct.
- Alternates and shelf life: EPDM gasket and AC fuse rightly refused, 2Q09 nitrile rejected, relay warranty and glove test dates correct.
- Looked at the memo, the Great Miami and Scioto requisition pages and most ledger page images: the memo is two pages and everything is readable.
- Checked the memo's exposure statements against the plan's own dates and balance: two do not hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. On hand = February count, adjusted for tickets dated after that storeroom's count (KN Feb 9, PL Feb 10, DD Feb 11). Position = usable + firm open orders - reserved. If below minimum, order up to maximum and round up to the selling quantity.
   - The work **agrees**
2. REFERENCE ORDERS.<br>Midstate, \$6,075.00: 2 trip coils 937-048 at \$298 = \$596; 2 close coils 938-048 at \$284 = \$568; 2 charging motors at \$690 = \$1,380; 7 desiccant bags at \$38 = \$266; 2 SF6 cylinders at \$1,495 = \$2,990; SF6 handling \$110; freight \$165.<br>Great Miami, \$20,065.00: 1 bushing \$12,400; 1 LTC contact set \$5,200; 5 nitrile gasket kits at \$365 = \$1,825; freight \$640. Over \$10,000, so the general manager signs. Quote expires February 25.<br>Scioto Electric, \$4,420.10: 3 lockout relays at \$585 = \$1,755; 4 test switches at \$118 = \$472; 50 dc fuses at \$13.60 = \$680; 40 fuses MF-6 at \$3.40 = \$136; 18 grease at \$26.10 = \$469.80; 7 sealant at \$14.50 = \$101.50; 24 boxes of wipes at \$12.20 = \$292.80; 3 rolls of wire at \$171 = \$513. Freight prepaid.<br>Total \$30,560.10, leaving \$639.90 of \$31,200.
   - The work **agrees**
3. LEFT OFF. Interrupter set \$9,600 and second LTC contact set \$5,200, both until July 1. Adding both would bring the total to \$45,360.10.
   - The work **agrees**
4. KEY POSITIONS (usable + on order - reserved = position; min/max). 48 V trip coil 1+1-1 = 1; 2/3. 48 V close coil 0+1-0 = 1; 2/3. 125 V trip coil 4+0-1 = 3; 3/4, no order. 125 V close coil 3; 3/4, no order. 48 V anti-pump relay 10-0113 1+1 = 2; minimum rises to 2, no order. Gasket 1-3 = -2; 2/3. LTC contacts 1-2 = -1; 1/1. Dc fuse 14-36 = -22; 12/24. Lockout 2-2 = 0; 2/3. Relay HPR-451-H 1-1 = 0; 1/1, restored by the warranty return. Test switch 3-1 = 2; 3/6. Desiccant 5 usable (2 bags torn open) - 3 = 2; 3/9. Grease 8-5 = 3; 6/18. Sealant 1 usable (3 tubes out of date); 3/8. SF6 167-62 = 105; 115/230. Density monitor GD-70B 2-1 = 1; 1/2, no order. Amber lamps 5+10 = 15; 6/20. Interrupter 0; 1/1. Charging motor 1; 2/3. MF-6 fuses 9; 10/40. Wipes 5; 6/24. SIS 12 AWG wire 0; 1/3. After the outage three AM-138 breakers remain, so their Class A figures fall to 1/2.
   - The work **agrees**
5. BUSHING QUANTITY. One is the right quantity. If the existing spare is shown as zero usable, the ordering rule strictly gives two, but a second costs \$12,400, does not fit the budget and could not arrive before April. Testing the spare settles the question. Showing it as 0 usable, or as 1 on hold pending test, is equally good.
   - The work **agrees**
6. COUNT DIFFERENCES after tickets. 10-0108 short 1 (unexplained). 30-0115 short 2 (unexplained). 40-0118 short 3 and 40-0119 over 3 (January 20 ticket charged to the wrong number). 80-0121 over 2 (ticket T-4276 posted twice). 14-0140 345 lb on the ledger, 167 lb by weight. 40-0122 over 1, 80-0110 short 1 and 80-0115 short 3 (small, unexplained). 20-0110: two fan motors moved from Kinnear to Dodridge with no ticket, total unchanged.
   - The work **agrees**
7. TIMING if signed February 20. LTC set about May 1 (Dodridge parts are staged five working days before May 9, and the T3 job is May 12 to 14). Nitrile kits about April 3. Lockout relays about March 27. 48 V coils about April 17. Bushing about mid-September.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Deferring the SF6 cylinders, or some Class C items, with a reason. Keeping whole AM-138 breakers instead of stripping them. Any sensible new stock numbers for the 48 V coils. One pair of rubber gloves (tested March 2024) needs a retest before use; noting this is good practice but carries no points. The same goes for warning that 1968 arc chutes may contain asbestos.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Bushing lying flat (count sheet remark, plus expert knowledge). Oil-impregnated paper bushings stored flat can form gas pockets in the insulation. A professional stands it up, lets it settle and tests it weeks ahead, because the crane comes once and a new bushing takes 30 weeks.
- One stock number covering two coil voltages (count sheet, equipment register, outage scope, email). The ledger shows 5 trip coils and looks healthy. Dodridge runs on 48 V and is about to go from two VB-15 breakers to five. A professional splits the number, resets the minimum, counts the kit and buys 48 V coils.
- A dead relay back on the shelf (November ticket, count sheet serials, register ship date, warranty note on the Scioto quote). A professional returns it under warranty and saves \$4,640.
- Two unsuitable vendor alternates and expired rubber (quotes, count sheet, plus expert knowledge). EPDM does not survive in mineral oil, an AC-only fuse is not safe in a dc circuit, and nitrile cured in 2009 is past its life.
- The LTC contact set is assigned to the wrong job (outage scope and Great Miami quote). Swapping the two jobs removes the expedite charge, which the budget could not absorb anyway.
- The budget does not cover everything, and old breakers are about to be scrapped. A professional defers items that have other cover (interrupter set, second LTC contact set), keeps the long-lead bushing, and salvages parts from the removed AM-138 breakers.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Spare 69 kV bushing is treated as unproven until stood up and electrically tested before April 18. | Says the one spare bushing (20-0101) cannot be relied on as it sits, because it is oil-filled and has been lying flat in its crate (tag date October 2022). Calls for it to be stood upright or raised to the maker's angle, left to settle, and power factor and capacitance tested against the nameplate (0.27%, 291 pF). Puts this well before April 18 (February or March), not on outage day, and says what happens if it fails, such as deferring job 2.1, since a new one takes 30 weeks. |
| c2 | 9 | VB-15 trip and close coils are split by voltage, and 48 V coils are ordered. | Splits 10-0104 into 125 V (4 on hand) and 48 V (1 on hand), and 10-0105 into 125 V (3) and 48 V (0). Requisitions 2 trip coils 937-048 and 2 close coils 938-048, and no 125 V coils. Uses five 48 V breakers after the outage (minimum 2, maximum 3), counts one of each coil from the breaker kit, and reserves one 48 V trip coil for 52-D2. |
| c3 | 9 | Failed feeder relay is pulled from usable stock and sent for warranty repair, not replaced by purchase. | Identifies HPR-451-H serial 19-20447 as failed (removed from 52-K5 on November 18, 2025), so only 1 of 2 is usable and job 2.7 takes that one. Sends it back under the 10-year warranty (shipped June 2019, about 15 working days, no charge) and does not buy a new relay at \$4,640. |
| c4 | 8 | Stocked LTC contact set is used on T2 in April, with the new set bought for T3 in May. | Reassigns the set on the shelf to T2 (April 23 and 24) and orders one set at the standard \$5,200 and 10 weeks for T3 (May 12 to 14). Avoids the 20% expedite charge of \$1,040. Notes that the order must go out right after the February 20 signature, because delivery is about May 1. |
| c5 | 8 | Two nitrile LTC gasket kits are written off as too old, and 5 nitrile kits are ordered, not EPDM. | Reads cure date 2Q09 as second quarter 2009, past the accepted life of nitrile rubber (about 15 years at most), so 1 of 3 kits is usable. Three are reserved, so the position is minus 2. Orders 5 nitrile kits RMT-GKN (\$1,825). Rejects the cheaper EPDM alternate because EPDM swells and fails in mineral transformer oil. |
| c6 | 7 | 50 DC-rated control fuses are ordered, and the AC-only alternate is refused with a reason. | Requisitions 50 of DCF-30 (\$680): 14 on hand less 36 reserved, up to 24, rounded to boxes of 10. States that the MF-30 alternate has only an AC rating and may not safely interrupt current in a 125 V dc trip circuit, although it fits the clips. |
| c7 | 8 | Nothing is bought for the retiring AM-138 breakers, and useful parts are saved before the scrap pickup. | Does not buy the \$3,850 contact set, the AM-138 trip coil or the OC-51 relays. Recommends stripping or keeping the three removed breakers (52-D3, D4, D5) and some OC-51 relays as spares for 52-D6, D7 and D8, and changing the May 18 scrap pickup to suit. Says there is no contact set on the shelf until the May outage. |
| c8 | 10 | All requisitions fit within \$31,200 including freight, and the right items are left off. | The three totals, freight and handling included, are at or under \$31,200 (reference \$30,560.10). Every outage part that must be bought is in, and one replacement bushing (\$12,400) is ordered now because it takes 30 weeks and the only spare is being used. The vacuum interrupter set (\$9,600) and the second LTC contact set (\$5,200) wait for July 1. \$31,740 is also acceptable as the limit if the worker explains the \$540 freed by the cancelled lockout order. |
| c9 | 6 | Memo explains what covers the missing interrupter set and where that cover stops. | States that the last interrupter set was used on February 12 in 52-P5, so none is left, and that the complete spare breaker 52-SPR (1200 A, 125 V, tested October 2025) can be rolled in if a 1200 A breaker at Kinnear or the Plant fails. Names a limit: one breaker only, or not directly usable at Dodridge (48 V) or in the 2000 A mains. Gives July 1 as the buy date. |
| c10 | 5 | SF6 gas is recorded by net weight, with the recovered cylinder kept out of new stock. | Shows 167 lb of new gas (115 + 49 + 3), not 345 lb. 164 lb is fine if the 3 lb remnant is excluded. Keeps the 77 lb recovered cylinder separate as not usable until tested. Shows 62 lb reserved and either orders 2 cylinders or defers them with a stated reason (105 lb left is more than one full breaker charge). |
| c11 | 5 | Three replacement lockout relays, part LO-90-125, are ordered. | Requisitions 3 of LO-90-125 at \$585 (\$1,755). This reflects the cancelled PO 25-334, and two relays reserved because the February 12 email added 86-T2 to 86-T1. 2 on hand less 2 reserved is 0, against minimum 2 and maximum 3. |
| c12 | 5 | On-hand figures are rolled forward correctly and count differences are explained or listed as unexplained. | Spot check final on-hand: 10-0120 = 0, 70-0105 = 3, 80-0101 = 5, 30-0132 = 32, 90-0102 = 0, 80-0105 = 8, 30-0110 = 7. Finds both posting errors: 40-0118 and 40-0119 (3 fuses charged to the wrong number), and ticket T-4276 for 80-0121 posted twice. Lists 10-0108 (short 1) and 30-0115 (short 2) as unexplained. |
| c13 | 5 | Routine lines are ordered correctly, without double counting orders or buying parts already in stock. | Contact grease 80-0105 is ordered (18 tubes), because PO 25-328 was already received and is in the count. No density monitor is bought, because the two GD-70B in stock replace GD-70A. No amber lamps 30-0133 are bought, because 10 are still coming. Also orders 30-0115 (4), 10-0108 (2), 14-0120 (7), 80-0112 (7), 40-0112 (40), 80-0101 (24) and 90-0102 (3). |
| c14 | 5 | Memo lets a non-electrician general manager decide and sign, with dated actions. | Two pages or less, in plain words. Opens with the total against \$31,200 and what she must sign (the Great Miami requisition, over \$10,000). Gives a short dated list of actions with owners. States that the Great Miami quote expires February 25. Figures agree with the requisitions. |

Fatal mistakes:

- Requisitions total more than \$31,200 with no acknowledgement that the account cannot cover them.
- AC-only fuses are ordered for the dc breaker control circuits, or EPDM gaskets are ordered for the oil-filled LTC compartments.
- No usable requisitions are handed over, so nothing could be ordered.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
