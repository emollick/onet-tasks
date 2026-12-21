# Track Unit 3 outage orders to a start date

[All jobs](../../../README.md) › [Office support](../../README.md) › [Procurement Clerks](../README.md) › demanding assignment for O\*NET task 2539

> **O\*NET task:** Track the status of requisitions, contracts, and orders.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the true status of every requisition, order and contract for a power plant outage, and tell management which start date they support. |
|:---|:---|
| Employer (invented) | Pah Rah Geothermal Operating Company, Reno, NV |
| To hand over | Excel status tracker and a Word memo of up to two pages |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 18) |
| Left for a person after the AI | **25 minutes**, so 97.4% of a person's time is saved (three judges: nothing, 25 minutes, 31 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket PUR-0614**  
> **Queue:** Purchasing  
> **Opened by:** Glenda Hart, Monday 12/14/2026, 7:48 AM  
> **Priority:** High  
> **Due:** Wednesday 12/16, noon  
> **Subject:** U3 spring outage, where's everything at?
>
> Hey,
>
> With Tariq off to the drilling group, the Unit 3 outage orders are yours. First job is figuring out where everything stands.
>
> Paul has a meeting Thursday and wants one answer out of us. Will everything be here for a March 1 start? If it won't, Rachel has four other Mondays she can live with: 3/8, 3/15, 3/22 and 3/29. Tell him the earliest one that works and what has to happen to make it.
>
> Two things please:
>
> 1. **A status tracker in Excel.** Give me one row for every line on Rachel's worklist that isn't coming out of stores, contractors included, plus anything on order for U3 that isn't on her list. For each one I want the req, PO or contract number, where it really is today, the date you honestly expect it on our dock (or the crew at the gate), the date it's needed, and whether it makes it for 3/1 and for the Monday you pick. Then who has the ball and what's next. I'll be running this every week until the breaker opens, so make it something I can filter and update.
>
> 2. **A memo to Paul in Word, two pages at most.** Your answer on the date, why, and what you need from whom by when. He'll read it on his phone walking into the meeting. I'll send it under my name, so write it so I can.
>
> For planning, figure that anything needing a yes from somebody in-house gets it by end of day Friday 12/18. If that's not soon enough for something, say so.
>
> Everything's in the folder. The system exports and tracking are from Friday night. You've also got Rachel's worklist (Rev C is current), the expediting mailbox, the supplier paperwork Tariq saved, the freight quote, Rosemary's contract register and extracts, Tariq's notes and our desk guide for freight days and approval times.
>
> Don't contact suppliers or change anything in the system yet. I'd like to see it first, and if something needs to go out this week just tell me what and to whom.
>
> Thanks a bunch. Coffee's on me.
>
> Glenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carrier\_tracking\_20261211.csv](inputs/Carrier_tracking_20261211.csv) · CSV table, 5 KB
- [Contract\_Extracts\_U3.pdf](inputs/Contract_Extracts_U3.pdf) · PDF, 10 KB
- [Contract\_Register.xlsx](inputs/Contract_Register.xlsx) · Excel workbook, 8 KB
- [Expediting\_Mailbox\_Sep30-Dec11.pdf](inputs/Expediting_Mailbox_Sep30-Dec11.pdf) · PDF, 27 KB
- [Freight\_Quote\_DG-26-2207.pdf](inputs/Freight_Quote_DG-26-2207.pdf) · PDF, 3 KB
- [Handover\_Notes\_TWeber.docx](inputs/Handover_Notes_TWeber.docx) · Word document, 37 KB
- [PO\_lines\_export\_20261211.csv](inputs/PO_lines_export_20261211.csv) · CSV table, 27 KB
- [Purchasing\_Desk\_Guide.docx](inputs/Purchasing_Desk_Guide.docx) · Word document, 37 KB
- [Receipts\_export\_20261211.csv](inputs/Receipts_export_20261211.csv) · CSV table, 8 KB
- [Requisition\_export\_20261211.csv](inputs/Requisition_export_20261211.csv) · CSV table, 24 KB
- [Supplier\_Acks\_and\_Quotes\_U3.pdf](inputs/Supplier_Acks_and_Quotes_U3.pdf) · PDF, 17 KB
- [U3\_Outage\_Worklist\_RevC.xlsx](inputs/U3_Outage_Worklist_RevC.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [U3\_Outage\_Memo\_to\_Paul.docx](output/U3_Outage_Memo_to_Paul.docx) · Word document, 39 KB
- [U3\_Outage\_Tracker.xlsx](output/U3_Outage_Tracker.xlsx) · Excel workbook, 52 KB

U3\_Outage\_Memo\_to\_Paul.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="U3_Outage_Memo_to_Paul.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="U3_Outage_Memo_to_Paul.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Glenda, I've put together the status tracker and a two-page memo to Paul, ready for your name. Nothing has been sent to suppliers or changed in the system.
>
> **March 1 doesn't work. March 15 is the earliest Monday that does, and the only one.**
> - **March 1:** eight must-do orders get here too late, even with every approval in by Friday.
> - **March 8:** the turbine rep (Rankine) isn't available.
> - **March 22 and 29:** both run past the crane's April 5 departure and the rep's April 12 one.
>
> **End of day Friday isn't soon enough for two things:**
> - **Rotor:** Paul has had the \$186,400 change (RQ-7130) since 11/19. The shop holds our slot only through Friday, and Houston is two hours ahead. Ask him to approve it Thursday.
> - **Turbine rep:** his second block is also held only through Friday. Take it by noon, after the rotor go-ahead.
>
> **What needs to go out this week, once you OK it:**
>
> | To | What |
> |---|---|
> | Housatonic Bearing | Re-send PO 45212 by Wednesday. The October email bounced, so they never got it. |
> | Gulf Meridian | The rotor go-ahead, the same day Paul approves. |
> | Rankine scheduling | Take Block 2 and release Block 1. |
> | Kettle Moraine | Jacob's approved panel drawings. He hasn't started them. |
> | Tulare Pump | The \$41,250 deposit. Rosemary needs our prepayment form first. |
> | Calcasieu | The two relief valves with the wrong set pressure. |
> | Delta Rotary Seal | Proof the seals shipped. The carrier never got the box. |
> | Puget, Keystone, Panhandle, Maumee, Tri-Rivers, Sun Valley | Ask whether they have our POs. None was ever acknowledged. |
> | Sparks Plate, Bay Instrument | Ship dates on overdue orders. |
> | Suppliers on RQ-7142, 7143 and 7145 | POs for reqs already approved. RQ-7143 is with you. |
> | Intermountain | Cancel the duplicate belts, PO 45262. |
>
> Tube freight, crane notice and the co-op come next, by 12/23. The To do tab has the details.
>
> **Before you send the memo:**
> - The \$75,800 tube freight req doesn't exist yet. Chris needs to enter it by Wednesday so Paul can approve it Thursday.
> - Sixteen casing studs and four vaporizer cover gaskets aren't on order, so they have no date. March 15 depends on finding them.
> - The relief valves have a state permit date that isn't in the file. Chris needs to confirm it allows work through April 4.
> - I recommended the panel shop's \$9,800 second shift, because March 15 otherwise has one day to spare. Take it out if you disagree.
>
> Where a supplier gave no date, I used its quoted or original lead time, restarted from 12/18. The seals got three more weeks. Those rows are marked "Estimate."
>
> Files are in output/:
> - U3_Outage_Tracker.xlsx
> - U3_Outage_Memo_to_Paul.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The March 15 answer and the dates behind it match the suppliers' papers. The cover message warns that the freight request isn't entered yet. The tracker lists the extra gaskets, and the remaining slips change nobody's decision.
- **25 minutes** (counts). The March 15 answer, the dates and the costs hold up against the files, and the tracker is usable. But the memo asks Paul to approve a freight request that does not exist yet, and two orders lack a supplier.
  - Say in the memo that the \$75,800 freight request still has to be entered and pass the department manager before Paul, and make the tracker agree on who enters it. (12 minutes)
  - Find who supplies the insulation blankets and calibration gas, or mark both as needing a supplier, because the requests those orders rely on name nobody. (10 minutes)
  - Add the 12 missing preheater gaskets to Chris's Friday task in the memo, since they are also must-do and not on order. (3 minutes)
- **31 minutes**. The March 15 answer, the dates and the reasons hold up against the records. But Paul would be asked to approve a request that does not exist, one must-order item is missing, and two orders have no supplier.
  - Tell Paul in the memo that the \$75,800 freight request is not entered yet, and make the tracker name one person to enter it and the manager who approves first. (12 minutes)
  - Find out from the requesters who should supply the insulation blankets and calibration gas, then name them in the tracker's order instructions and this week's send list. (15 minutes)
  - Add the 12 missing preheater gaskets to Chris's Friday task in the memo, since they are also must-do and nobody has ordered them. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo asks Paul to approve \$75,800 of tube freight Thursday without saying no request exists yet. The tracker's tabs disagree on who enters it, and none mentions the department manager's approval that comes before Paul's. *(missing)*
2. The memo and cover message list only the casing studs and vaporizer cover gaskets as not ordered. Twelve preheater gaskets, also must-do, are not on order either, so Chris's Friday task in the memo is one item short. *(missing)*
3. Glenda is told to send orders to "the suppliers on the reqs", but those requests name no supplier. For the insulation blankets and calibration gas, someone must find one first. She had asked to be told who gets what. *(fact or figure)*

Slips that would do no harm:

1. The tracker gives December 23 as the due date for Jacob's decision on the new breakers, while the To do tab gives December 31. It should be one date, ahead of the quote's December 31 expiry. *(fact or figure)*

The verdict: The work correctly shows that March 15 is the only start date that works, backed by a thorough, accurate tracker. The memo needs small fixes: it hides that the tube freight request doesn't exist yet and leaves out one unordered must-do gasket.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It proves March 15 is the only workable Monday by combining real dock dates with the limits on the crane, the turbine rep and the co-op. | It reaches the right date, March 15, by checking supplier emails and contracts against the misleading system dates, and shows what each step needs. | It picks March 15 correctly by testing every Monday against material, the turbine rep, the crane and contracts, and catches dead system dates. |
| What holds it back | The memo asks Paul to approve tube freight without telling him no request exists yet, and it leaves twelve unordered preheater gaskets off Chris's list. | The memo asks Paul to approve tube freight without saying no request has been entered, and leaves twelve unordered preheater gaskets off Chris's list. | The memo asks Paul to approve \$75,800 of freight without saying no request exists, and leaves twelve unordered must-do gaskets off Chris's list. |
| Why this grade | The date is right and well supported. It catches buried problems such as the bounced order, unpaid deposit and lapsed contract. The gaps are small, and the tracker or cover message covers most of them. | It gives the correct answer with sound reasons, catches buried problems most clerks would miss, and provides a tracker usable weekly. The gaps are small, and the cover note or tracker covers most of them. | The date is right and well proven, and the tracker exposes orders that never arrived, stalled or were never placed. The gaps in freight paperwork, gaskets and supplier names are quick fixes; most clerks would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo presents the studs and cover gaskets as the only items without a delivery date. It does not tell Paul that the turbine mechanical seals are unaccounted for, or that several must-do orders were never acknowledged and carry only our own estimated dates.
  - Dropped: Memo's statement is true. Tracker and message cover the seals and unconfirmed orders, with 24 or more days spare. Leaving them out of two pages is judgement.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the start date independently from the rep blocks, the crane's 4/5 departure, the co-op limit and all priority A material. 3/15 is the only Monday that works. Matches.
- Recalculated the eight late items for 3/1 (rotor 3/15, panel 3/18, nozzle kit 3/8, thrust bearing 3/12, generator bearing 3/11, bowl 3/16, column pipe 3/16, sea tubes 3/24). All match.
- Recalculated the other expected dates (lead times, freight working days, holidays, re-started estimates, the PSV return loop). All match.
- Checked coverage: 71 material lines not from stores plus 11 services make 82, plus the orphan strainers and duplicate belts. The U1 valves and STORES I/O cards were found. Complete.
- Checked the contract reading: High Desert lapsed, Tahoe auto-renewed, Comstock and Basin end 3/31, crane free change through 1/2 then \$74,000, co-op notice by 12/31. All correct.
- Checked the money: \$262,200, \$272,000, \$81,600 and \$18,520 all add up.
- Recalculated the workbook in LibreOffice. No errors, the counts in the header line agree, and the filter, drop-downs and five-Monday formulas work.
- Memo renders at two pages with nothing cut off or overlapping.
- Compared the memo, message, Tracker and To do tab for who does what by when. Found conflicts on the tube freight req and smaller ones listed below.

Inspector 2:

- Worked out the start date from inputs: March 15 is the only Monday that fits rep Block 2, the crane's 4/5 departure, the rotor, the panel and the tubes. Matches.
- Recalculated dock dates for the late and open lines (freight days, holidays, Houston shop closure, ISO week 5, sea and air transit). All match.
- Compared all 71 non-stores material lines with Worklist Rev C on WP, quantity, on-site day and priority. No differences. All 11 service lines and the 2 extra orders are there.
- Checked receipts, holds, shortages and tracking: studs 44 of 60, preheater gaskets 24 of 36, PSVs 4 good and 2 held, seals label only, gasket kits delivered but not posted. All correct.
- Checked contract and insurance calls for High Desert, Comstock, Basin, Tahoe Meadows and Bristlecone, plus the 60-day crane and co-op notices. All correct.
- Recalculated the workbook with the start set to each of the five Mondays. Headings, counts and Yes/If/No answers follow, with no formula errors.
- Checked the memo's money totals (\$262,200 and \$272,000) and the To do amounts (\$81,600 and \$18,520). Correct.
- Memo is two pages and readable. Compared its task list with the tracker's To do tab and found two gaps.
- Checked whether each 'what to whom' action names a real recipient. The POs for RQ-7143 and RQ-7145 do not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE DATES WORK. Day 0 is the Monday the breaker opens. Need date = start + the worklist day. Working days skip weekends and 12/24, 12/25, 1/1, 1/18, 2/15. Where a supplier date is a ship date, add the desk guide's freight days. In-house approvals are assumed on Friday 12/18. A day or two either way is fine if the method is sound.
   - The work **agrees**
2. KEY DOCK DATES, WITH NEED DATES FOR 3/1, 3/8 AND 3/15<br>- Rotor (PO 45139, change RQ-7130 \$186,400): released 12/18 + 10 weeks + 11 closed days (12/24-1/3) = ready 3/9, + 4 working days = 3/15. Released at the 12/17 meeting: ready 3/8, dock 3/12. Need 3/5, 3/12, 3/19. Fails 3/1 even if released 12/14. Slack at 3/15: 4 days.<br>- Control panel (PO 45224): drawings back 12/18 + 12 weeks = 3/12, + 4 working days = 3/18. With the \$9,800 speed-up (10 weeks): ship 2/26, dock 3/4. Need 3/5, 3/12, 3/19. Slack at 3/15: 1 day. Last return date at normal lead time is 12/21, and 1/4 with the speed-up.<br>- Tubes (PO 45162): ready 2/5 at the latest. Air: 2/16. Sea: at the terminal 5 working days, sails 2/12, Oakland 3/18, Reno 3/24. Pass A need 3/4, 3/11, 3/18. Pass B need 3/15, 3/22, 3/29. For 3/15, pass A must fly and pass B can sail (5 days of slack; one missed weekly sailing uses it up).<br>- Bowl assembly (PO 45210): deposit 12/18 + 12 weeks = 3/12, + 2 working days = 3/16. Need 3/9, 3/16, 3/23.<br>- Thrust bearing (PO 45212): re-sent 12/15 + 11 weeks = 3/2, + 5 working days = 3/9. Need 3/7, 3/14, 3/21.<br>- Column pipe (PO 45220): the acknowledgment says ship 3/12; the system was keyed 2/12. Dock 3/16. Need 3/9, 3/16, 3/23.<br>- Nozzle ring kit (PO 45197 line 1): dock 3/8. Need 3/5, 3/12, 3/19.<br>- Generator bearing (PO 45223): ships 3/5, dock 3/11. Need 3/9, 3/16, 3/23.<br>- PSVs (PO 45115): four good. Two sent back 12/18 + freight + 8 weeks + freight = about 2/26. Need 3/15, 3/22, 3/29. Makes any date if returned now.<br>- Gearboxes (PO 45153): about 4/12. Misses every Monday, but the worklist says the job can be done with the unit running.<br>- Breakers (RQ-7078): 22 weeks from order, so June or later. Priority B.<br>So 3/1 fails on the rotor (cannot be hurried), bowl assembly, column pipe, thrust bearing, nozzle ring kit and generator bearing, and on the panel unless it is speeded up.
   - The work **agrees**
3. WHY ONLY 3/15. The rep is needed days 4-17 and 24-27, in one block. 3/8 needs 3/12-3/25 and 4/1-4/4: Block 1 ends 3/28, Block 2 starts 3/18. 3/15 needs 3/19-4/1 and 4/8-4/11: Block 2 (3/18-4/12) fits. 3/22 needs 4/15-4/18 and 3/29 needs 4/22-4/25: he has gone until 6/7. The crane is needed days 2-18: for 3/15 that is 3/17-4/2, and it leaves Reno 4/5. For 3/22 (to 4/9) and 3/29 (to 4/16) it is gone. 3/8 is also very tight on the rotor. A 3/15 start closes the breaker 4/11, before the April 30 limit. If the rotor misses 12/18, the next slot is 1/25: ready 4/5, dock 4/9, earliest start 4/5, breaker closed 5/2, which is past the limit and after the crane and rep have gone. The outage would move to the fall, after September 30.
   - The work **agrees**
4. DEADLINES FOR 3/15<br>- 12/18: Paul approves RQ-7130 and purchasing emails Gulf Meridian the go-ahead the same day (the change order can follow). The normal 3 working days from approval to PO would miss it. Confirm Rankine Block 2. Jacob returns the panel drawings. Tulare deposit paid, which needs a prepayment form to Rosemary first.<br>- This week: re-send PO 45212. Get requisitions in for channel cover gaskets, 16 studs (needs a new source for B16 bar) and 12 preheater gaskets. Return the two PSVs with the form and NCR copy.<br>- 12/23: book the tube freight. No requisition or PO for it exists.<br>- 12/31: offtaker notice. Crane change in writing (contract limit is receipt by 1/2, a Saturday).<br>- January to February: amend C-2024-011 and C-2025-012; paper for High Desert; 30 days' notice to Comstock, 3 weeks to Carson Sink; new dates for scaffold, hydroblast, NDE and electrical testing.
   - The work **agrees**
5. SPOT-CHECK LIST FOR THE TRACKER ROWS<br>1. VLV-38210, 12 in valves: PO 45140 (coded U1-MAINT), 3 of 4 received, last one on the dock about 2/4.<br>2. CTL-80322, I/O cards: PO 45225 (coded STORES), about 1/26.<br>3. VLV-38260, globe valves: live PO is 45232, about 1/21; PO 45175 is cancelled.<br>4. PMP-18040, column pipe: about 3/16, misses 3/1.<br>5. GSK-51208, casing gasket kit: PO 45208, delivered 12/10 per the carrier, receipt not yet posted.<br>6. HSE-30922, gas meters: PO 45216, delayed by weather, due 12/16.<br>7. VAP-12735, impingement plate: PO 45202, past due since 11/25 with no word, so no reliable date.<br>8. CTL-80355, transmitters: PO 45184, 7 of 10 received, 3 past due since 12/4.<br>9. GAS detection, GDS-90110 and 90125: RQ-7141 still waiting on Andre, no PO, about 2/22-3/1.<br>10. PEN-66500, pentane: RQ-7132 approved 11/24, no PO placed.<br>11. BLT-24450, fan belts: ordered twice, PO 45222 and PO 45262, 48 each against a need of 48. Cancel one (45262 is the later).<br>12. STR-29044, strainers: PO 45206, \$14,280, for WP-317, which Rev C deleted. Hold or cancel, or keep for the fall.<br>13. S-06, hydroblast: contract C-2022-014 has ended, so PO 45268 has no live agreement behind it.<br>14. S-01, scaffold: contract C-2023-009 has renewed through 12/31/2027, no rebid needed.
   - The work **agrees**
6. CONTRACT STANDING (for rows 13 and 14). High Desert C-2022-014 shows as active to 11/30/2027, but the second option was never exercised, so it ended 11/30/2026, and PO 45268 was issued 12/1 under it. It needs new paper before the crew arrives (3/19 for a 3/15 start). Tahoe Meadows C-2023-009 looks as if it expires 12/31/2026, but it renews by itself and the 60-day notice date has passed with no notice, so it runs to 12/31/2027 and needs no rebid. Insurance certificates for High Desert (1/1), Comstock (2/1) and Bristlecone (3/1) run out before those crews arrive.
   - The work **agrees**
7. ROW COUNT. A full tracker has 71 material lines (75 less 4 from stores), 11 service lines, and at least the strainer PO as an extra: about 83 rows, more if split by PO.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. All air for the tubes if the extra \$45,200 is justified as insurance. Keeping the gearbox order and fitting them after the outage. Taking the Unit 2 spare seals as a backup with Andre's agreement. Dates counted from a 12/17 approval.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lead times that have not started. The system dates for the panel (1/22), bowl assembly (1/13) and rotor (1/29) assume the clock ran from the order. The acknowledgments say "12 wks ARAD" (after receipt of approved drawings) and "12 wks ARO/DEP" (after receipt of order and deposit), and the rotor work stopped 11/16 pending approval. A professional restarts each clock from the day the in-house hold is cleared.
- FCA Genova on the tube order. Only trade knowledge says this means the buyer books and pays for the main freight. The freight quote sits unanswered, the ready week slipped from CW 04 to CW 05 in a 12/9 email, and the two tube lots have different need dates. A professional books air for the first lot and sea for the second, or all air.
- A bounced purchase order. The mailbox has an undeliverable notice for the thrust bearing PO, the supplier's new address is in a 9/30 notice, and the PO line has no acknowledgment and a promise date equal to the need date. A professional treats the order as not placed.
- Something nobody ordered. The channel cover gaskets are marked "Contractor" on the worklist and Tariq's notes agree, but Exhibit B of the retube contract gives them to the owner. No report of open orders can show this. It has to be found by setting the worklist against the contract.
- The fix creates new problems. Moving from 3/1 to 3/15 carries the retube (to 4/5) and the pentane delivery (4/7) past agreements that end 3/31, and means moving the crane, the rep and the offtaker notice by set deadlines.
- The rep and the crane pin the date. The rep's two blocks (email 12/7), the two visits (worklist) and the warranty term (contract) rule out every Monday but 3/1 and 3/15. The crane leaving on 4/5 also rules out 3/22 and 3/29.
- Finished on paper, not in fact. PSVs on hold, studs closed short and gaskets overtaken by Rev C do not appear as open. Seals are "shipped" only in the sense that a label was printed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Memo says March 1 fails and names March 15 as the earliest Monday that works, with reasons. | Says 3/1 does not hold and recommends 3/15. Gives at least the rotor (or another priority A item) as why 3/1 fails. Rules out 3/8 because the Rankine rep fits neither block (needed 3/12-3/25 and 4/1-4/4; Block 1 ends 3/28, Block 2 starts 3/18). Says later Mondays fail too, because the rep leaves 4/12 or the crane leaves Reno 4/5. |
| c2 | 9 | Rotor: shows it is waiting on Paul's approval, must be released by 12/18, and what a miss costs. | States that RQ-7130 (\$186,400) has sat with Paul Jones since 11/19 and work has stopped. Quote and blade slot end 12/18. Dock about 3/12-3/15 if released 12/17-12/18, not 1/29 plus freight. Says that missing 12/18 pushes the start to the 1/25 slot, with the rotor here about 4/9, so the spring outage is lost (April 30 limit, rep, crane). |
| c3 | 8 | Control panel: 12 weeks starts when approved drawings go back, and they are still with Jacob. | Says the clock has not started: drawings received 11/13, unopened, Jacob plans to look after New Year. Rejects the 1/22 system date. Returned 12/18 gives ship 3/12 and dock about 3/17-3/18. Says January review misses 3/15 at the normal lead time, or that 12/21 is about the last day. |
| c4 | 9 | Tubes: sees that we must book the freight, nobody has, and picks a routing that meets both need dates. | Explains FCA Genova means the mill only hands over in Genoa and we arrange the trip. Uses ready week CW 05 (2/1-2/5). Sea arrives about 3/24, too late for pass A (3/18), in time for pass B (3/29). Recommends Option C, \$75,800 (pass A by air, about 2/16), or all air at \$121,000 with a reason. Book by 12/23. |
| c5 | 9 | Finds that the bowl assembly and thrust bearing orders have never started at the supplier. | Bowl assembly PO 45210: 12 weeks runs from the \$41,250 deposit (D-1187), which AP bounced 11/12 for want of a prepayment form. Paid 12/18 gives dock about 3/16. Thrust bearing PO 45212: the email bounced 10/22, so the supplier never had it. Re-send to orders@housatonicbearing.com; 11 weeks gives dock about 3/8-3/10. |
| c6 | 7 | Finds that the four channel cover gaskets (GSK-51330) are ours to supply and nobody has ordered them. | Says the worklist and Tariq's notes have Comstock bringing them, but Exhibit B item (c) of C-2024-011 puts them on us. No requisition or PO exists. Raises a rush requisition as the next step, needed on site by 3/27 for a 3/15 start (3/13 for 3/1). |
| c7 | 9 | Sees that moving to March 15 pushes two jobs past agreements that end March 31. | Names both. Comstock retube C-2024-011: work runs 3/22-4/5, and no work is allowed after 3/31 without a signed amendment. Basin Hydrocarbon pentane C-2025-012: delivery about 4/7, after the price and delivery commitment end. Asks for both extensions to start now or with weeks to spare (15 working days each). |
| c8 | 7 | Lists the outside commitments that must be moved for March 15, with their real deadlines. | Gives all three: Rankine Block 2 confirmed by 12/18; crane change in writing at least 60 days before 3/3, so received by 1/2 (a Saturday; by 12/31 in practice) or pay 50%, \$74,000; offtaker told by 12/31. Also says that the crews (at least Comstock, 30 days' notice) need new dates. |
| c9 | 6 | Catches three lines the system shows as finished that are really short or unusable. | All three: PSVs, 2 of 6 on QA hold with wrong set pressure (NCR-26-041), not yet returned, 8 weeks once the shop has them; casing studs, 44 of 60, 16 short and nothing on order; preheater gaskets, 24 of 36 after Rev C, 12 short and nothing on order. |
| c10 | 5 | Treats dates with nothing behind them as unconfirmed: the seals and the unacknowledged POs. | Seals PO 45120: label made 12/1 but the carrier has never had the box, after three earlier slips; not shown as in transit or on time. Unacknowledged POs, where the promise date just repeats the need date, are marked unconfirmed: at least five of 45212, 45227, 45230, 45231, 45243, 45252, 45256. |
| c11 | 5 | Keeps the fan gearboxes and 5 kV breakers from driving the start date. | Gearboxes (about 4/12) miss every Monday but can be fitted with the unit running, so they come out of the outage or follow it. Breakers (RQ-7078 returned 10/9, never resubmitted, 22 weeks) cannot make any date; they are wanted, not required, so drop them and service the existing ones or plan for the fall. |
| c12 | 4 | Says how thin March 15 is and offers a way to buy time. | Names the tightest items with their slack (panel about 1-2 days, rotor about 4 days, pass B by sea about 5 days) and recommends at least one sensible hedge, such as the \$9,800 panel speed-up (dock about 3/4), a faster truck for the rotor, or both tube cases by air. |
| c13 | 5 | Spot check fourteen tracker rows for correct status, reference and date. | At least 11 of 14 match the spot-check list in "answers" (dates within 3 days). |
| c14 | 5 | Memo works for an executive reading on a phone: answer first, named asks, dated, tactful. | The start date is in the first two sentences. Each ask has a name and a date, in date order or similar. It tells Paul plainly and politely that the rotor is waiting on him. It makes the point that most of the hold-ups are in-house, not at suppliers. Two pages or fewer, and Glenda could send it unedited. |

Fatal mistakes:

- Tells Paul that March 1 holds, or recommends no date at all.
- Leaves out the rotor approval deadline of 12/18 altogether, so the reader would not know that the spring outage depends on it.
- Only one of the two files is handed over, or the tracker covers fewer than half of the worklist lines.
- States that suppliers were contacted, orders were changed or dates were confirmed when nothing in the files supports it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
