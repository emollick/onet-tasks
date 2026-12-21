# Kit the week's coil winding orders

[All jobs](../../../README.md) › [Production](../../README.md) › [Coil Winders, Tapers, and Finishers](../README.md) › everyday assignment for O\*NET task 11905

> **O\*NET task:** Review work orders and specifications to determine materials needed and types of parts to be processed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review ten coil winding shop orders against their specifications, work out the wire and insulation each needs, and requisition the week's materials from stores. |
|:---|:---|
| Employer (invented) | Corwith Elevator Company, Erie Components Plant, Erie, PA |
| To hand over | Excel workbook with job list, ten kit sheets and a stores requisition |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **12 minutes**, so 97.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lauren Roberts <lauren.roberts@corwithelevator.com>  
> **To:** Dylan Cunningham <dylan.cunningham@corwithelevator.com>  
> **Date:** Wednesday, August 12, 2026, 7:08 AM  
> **Subject:** Week 34 kitting
>
> Good morning Dylan,
>
> Thanks so much for covering the kitting desk while Marvin is off. He told me you'd be the right person for it, and I agree.
>
> Planning has released ten shop orders for us for the week of August 17. Could you go through them against the winding specs and work out what we're making and what it takes to make it? I'd like one Excel workbook with:
>
> 1. A front sheet listing the ten jobs by coil type and machine, with quantities and due dates, so I can set the board Monday morning.
> 2. A kit sheet for each order, one printed page apiece. These go in the traveler sleeves and the winders will set up from them.
> 3. One stores requisition for the whole week. Russell starts pulling Friday at 6:00, so please total it by item in the units he issues, with bin numbers. Check it against his stock report from this morning. If we're short on anything, show me which job it holds up and what you'd do about it.
>
> Everything is attached: the shop orders, the spec sheets, Russell's stock report and WS-014, which has the allowances and the approved substitutes. The Pittsburgh brake coil is an old one, so its spec is a scan of the 1964 sheet. It's perfectly readable, just in the old material names.
>
> End of day Thursday would be great.
>
> I really appreciate this. Coffee's on me Friday.
>
> Lauren
>
> Lauren Roberts  
> Supervisor, Dept 320 Winding  
> Corwith Elevator Company, Erie Components Plant
>
> Attachments:
> - Work_Orders_Wk34.pdf
> - Winding_Specs_Wk34.pdf
> - BRK-0932_1964_sheet_scan.pdf
> - WS-014_Kitting_Winding_Jobs_Rev9.docx
> - Stock_On_Hand_Dept320_0812.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BRK-0932\_1964\_sheet\_scan.pdf](inputs/BRK-0932_1964_sheet_scan.pdf) · PDF, 310 KB
- [Stock\_On\_Hand\_Dept320\_0812.xlsx](inputs/Stock_On_Hand_Dept320_0812.xlsx) · Excel workbook, 11 KB
- [WS-014\_Kitting\_Winding\_Jobs\_Rev9.docx](inputs/WS-014_Kitting_Winding_Jobs_Rev9.docx) · Word document, 40 KB
- [Winding\_Specs\_Wk34.pdf](inputs/Winding_Specs_Wk34.pdf) · PDF, 174 KB
- [Work\_Orders\_Wk34.pdf](inputs/Work_Orders_Wk34.pdf) · PDF, 26 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Week\_34\_Kitting\_Dept320.xlsx](output/Week_34_Kitting_Dept320.xlsx) · Excel workbook, 70 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lauren,
>
> The week 34 workbook is ready: the board, Russell's requisition, a shortage sheet, ten one-page kit sheets, and a last tab with the figuring. It comes to ten jobs and 1,224 coils. Six jobs are fully covered from stock, and a seventh is covered with substitute wire. The requisition is in bin order and can go to Russell as it is.
>
> **Short items**
>
> | Item | Short | Job | What I'd do |
> |---|---|---|---|
> | MW79-28S wire | 2 spools | CTR-2206-03, due 8/21 | Wind it all in MW82-28S, which WS-014 approves and we have. Not held up, but the solder pot goes to 840 F. |
> | MW35-12H wire | 1 spool | XFM-5075, due 8/26 | Hold the start until the PO lands 8/19. Run SOL-2815 on W-4 first. |
> | GT75 tape | 6 rolls | DOP-3302, due 8/28 | Wind all 24 sets and finish-tape 7. Tape the other 17 when the PO lands 8/24. |
> | BOB-2206 bobbins | 18 | CTR-2206-05, due 8/24 | Start on 105. The rest are due 8/18. |
>
> GT75 is the one to worry about. Please have Purchasing confirm 8/24, because even a day or two late puts DOP-3302 at risk.
>
> **Quantities that differ from the order or spec**
> - **SOL-2815:** kitted for 38, since 22 of the 60 are already done.
> - **BRK-0932 (Pittsburgh):** kitted for 4. Three ship and one goes to Coil Engineering.
> - **DOP-3302:** 24 sets is 96 coils.
> - **XFM-5031:** all leads are 24 in, not 12.
> - **The two brake coils:** both are no-splice, so each takes 4 spools, more than the weight alone calls for.
>
> **Tight spots, figuring one 8-hour shift a day**
> - BRK-0932 and SOL-2815 both need to start first thing Monday.
> - W-1 has 46 hours of winding against a 40-hour week.
> - Bench 2 has about 108 standard hours from these ten orders. I don't know your staffing there, so please check coverage.
>
> **Questions for Coil Engineering (H. Thibodeaux)**
> 1. Does the Pittsburgh coil get sleeving over the lead joints? The 1964 sheet lists none, so I kitted none, but the shop order mentions sleeve. We need to know before the leads go on; winding can start without it.
> 2. If the GT75 is late, can DOP-3302 be taped in 1 in GT100? We have enough, but a width change needs their approval.
>
> If you change a quantity on the board, the kit and requisition numbers update. The written notes and the shortage sheet do not.
>
> The workbook is `output/Week_34_Kitting_Dept320.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 2 |
| Without it | 15 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Quantities, bins, shortages and kit sheets are sound and ready to print. The dead links are bypassed by labelled tabs, the rounded limits sit beside the correct tolerance, and the shortage page explains the tape.
- **Nothing** (the middle answer). Quantities, stock pulls, shortages and set-ups match the specs and stock report. The dead links are bypassed by clicking the labelled tabs; the tape note and rounded resistance limits are small slips beside correct figures.
- **6 minutes**. The quantities, shortages and stores list are sound and can go out. Two kit sheets need a short correction before winders rely on them. The broken front-page links can stay, because the tabs are clearly labelled.
  - On the CTR-2206-03 kit sheet, change the printed resistance limits from 37 to 45 ohms to 36.6 to 44.8, then reprint that page. (2 minutes)
  - On the door-operator coil kit sheet, say that tape left over from the SOL-2815 job must be passed on, otherwise there is not enough for seven sets. (4 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **14 minutes**
  - Re-point the ten order-number links on the front sheet to the matching kit sheet tabs in this workbook, then click each one to check it. (6 minutes)
  - Reword the DOP-3302 tape note to say 2 rolls plus about 73 ft left from SOL-2815, and add a matching pass-it-on note to the SOL-2815 sheet and requisition. (8 minutes)
- **15 minutes** (counts)
  - Re-point each of the ten order-number links on the front sheet to its matching kit sheet tab in this workbook, then click each one to check it. (8 minutes)
  - Reword the DOP-3302 tape note to say 2 rolls plus about 73 ft left from SOL-2815 covers 7 sets, and add a matching pass-it-on note to SOL-2815's sheet. (7 minutes)
- **15 minutes**
  - Re-point all ten order-number links on the front sheet to the matching kit sheet tabs inside this workbook, then click each one to check it. (7 minutes)
  - Reword the DOP-3302 tape note to say two rolls plus the SOL-2815 leftover make 7 sets, and add a matching pass-it-on note to the SOL-2815 sheet and requisition. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The front sheet says to click an order number to open its kit sheet, but all ten links point to a separate file that was never supplied. They should jump to the tabs in this workbook. *(does not work)*
2. The door-operator coil kit sheet (DOP-3302) says it starts with enough glass tape for 7 sets, but the requisition sends it 2 rolls, enough for 5 or 6. It should say to pass on the tape left over from the SOL-2815 job. *(reasoning or advice)*

Slips that would do no harm:

1. The CTR-2206-03 kit sheet prints the acceptable resistance as 37 to 45 ohms. The correct limits are 36.6 to 44.8, so a coil right at the edge could be wrongly passed or rejected. The target and tolerance beside it are correct. *(fact or figure)*

The verdict: The coil counts, material quantities, stock check and shortage plans are right, and the kit sheets are clear enough to set up from. The front-sheet links do not work, and one job is promised more tape than the requisition sends it.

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
| What it does best | It gets quantities, spool counts, the substitute wire and all four shortages right, and says what to do about each one. | Material quantities, spool counts and all four shortages are right, each shortage tied to the job it holds up with a workable plan. | Wire, paper and tape quantities check out, and each shortage names the job held, the purchase order, the action and a fallback. |
| What holds it back | Front-sheet links to the kit sheets are broken, and the door-operator kit promises slightly more finish tape than stores will send it. | Front-sheet order links lead to a missing file, and the door-operator kit sheet promises more glass tape than its two rolls provide. | The front-sheet links are dead, and the door-operator sheet promises tape for seven sets without saying some must come from another job's leftovers. |
| Why this grade | Stores could pull from it Friday and winders could set up Monday. It catches the traps most people would miss, such as no-splice spool counts and sets versus coils. Dead links and one tape note are small fixes. | It catches the traps in the orders, such as partial quantities, longer leads, sets of four and no-splice spools. Stores can pull from it and winders can set up. The dead links and tape note are quick fixes. | The supervisor can set the board, stores can pull Friday, and winders can set up from these sheets. It catches the traps most people would miss. The dead links and tape note are nuisances, quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Quantities, stock checks and shortage plans I checked hold up, and every sheet is ready to print. The tape hand-over is inferable from the shortage sheet, the door-operator risk is flagged, and the exact resistance tolerance sits beside the rounded limits.
- **Nothing** (the middle answer). Quantities, spool counts, substitutes and shortages I checked agree with the specs and stock report. The tape handover, tight schedule and rounded limits are small: the tape risk is flagged and the exact tolerance is printed.
- **Nothing**. Quantities, stock checks, shortages and setup details match the specs and shop rules. The leftover-tape handover, the tight door-coil schedule and one rounded test limit are small slips that would not change Friday's pull or Monday's start.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Add notes to both coil sheets, the stores requisition and the shortage sheet: the solenoid job's leftover tape, about 73 feet, goes to the door-operator job, not back to stores.
- **12 minutes** (counts). Add a note to both coil sheets, the requisition and the shortage sheet: pass the solenoid job's leftover glass tape (about 73 ft) to the door-operator job, not back to stores.
- **12 minutes**. Add a note to the requisition, shortage sheet and both kit sheets: the solenoid job's leftover tape, about 73 ft, goes to the door-operator job, not back to stores.

### Confirmed mistakes

Mistakes that matter:

1. The door-operator coil sheet promises enough glass tape for 7 sets, but the stores requisition gives that job only two rolls, enough for 5. Reaching 7 needs tape left over from the solenoid job, and no sheet says to hand it over. *(reasoning or advice)*

Slips that would do no harm:

1. The list of tight jobs leaves out the door-operator coils (DOP-3302). By the list's own method they need 80.5 hours in an 80-hour window, the tightest of all. The date is called at risk only if the tape arrives late. *(missing)*
2. The kit sheet for contactor coil CTR-2206-03 rounds the pass limits to 37 to 45 ohms. The specification's 40.7 ohms plus or minus 10% gives 36.6 to 44.8, so a borderline coil could be judged wrongly. *(fact or figure)*

The verdict: The quantities, wire weights, stores totals, substitutes and shortages are all correct, and the kit sheets are clear enough to use. The one real snag is glass tape: the door-operator job is promised tape for 7 sets but allotted enough for 5.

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
| What it does best | It gets nearly every quantity, spool count and order exception right, and turns the four shortages into workable plans tied to jobs and dates. | Quantities, spool counts, the approved wire substitute and all four shortages are right, each with a workable plan and the job it affects. | It catches the order-note quantities, no-splice spool counts, old material names and all four shortages, and gives a workable plan for each. |
| What holds it back | The door-operator sheet promises tape for 7 sets, but only two rolls are assigned, and nobody is told to pass over the solenoid job's leftover tape. | The door-operator kit promises tape for seven sets, but its two rolls cover five unless leftover tape is passed from the solenoid job. | The door-operator job is promised tape for seven sets, but its two rolls cover five unless someone passes on the solenoid job's leftover. |
| Why this grade | The board, one-page kit sheets and stores list are ready to use and catch traps many would miss, such as no-splice spools and sets versus coils. The tape handover gap is real but easily fixed on the floor. | The supervisor can set the board, the storeroom can pull and winders can set up from it. It catches the order's traps most people would partly miss. The tape hand-over gap is small and easily fixed on the floor. | The board, requisition and ten one-page kit sheets are ready to use, with traps caught that many would miss. The tape handover gap and the unlisted tight job are small and easily fixed on the floor. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all wire weights (turns x mean turn x wires in hand x WS-014 lb/1,000 ft, plus allowance) for all ten orders: every kit quantity matches
- Recomputed paper, tape, lead wire, sleeving and piece-part quantities with allowances and rounding: all match
- Recomputed spool counts on all three WS-014 rules (weight, set-up positions, no-splice whole coils): all match
- Compared every requisition bin, net per unit and available quantity with the 08/12 stock report: no differences
- Read the 1964 BRK-0932 scan and checked the conversion to current items: correct
- Checked order notes (38 balance, wind 4, 24 in leads, sets x 4, trays of 50): all carried through
- Checked the four shortages, PO numbers and dates, and the MW82-28S substitution: correct
- Split the five GT75 rolls the way the requisition does and compared with the 7-set promise: does not agree
- Checked machine hours, Bench 2 hours and lead-time windows against the shop orders: the stated figures are right
- Changed two Board quantities and recalculated: kit and requisition numbers follow as claimed
- Checked the 'agree within 1 %' resistance claim on all windings: true
- Checked printed resistance limits against the spec tolerances: CTR-2206-03 is rounded to whole ohms
- Viewed the Board, Requisition, Shortages and four of the ten kit sheet page images: readable, each of those kit sheets on one page

Inspector 2:

- Reworked all 76 kit lines from the specs, the 1964 scan and WS-014 sections 3, 4 and 8: every quantity, cut length, strip count and rounding agrees
- Checked turns, mean turn and gauge against the spec resistance on all windings: all within 0.3 %, so the 'within 1 %' claim holds
- Reworked the spool counts by weight, set-up and no-splice whole coils: all 12 wire items agree, including 4 spools each for BRK-0932 and BRK-4410
- Compared all 54 requisition items with the stock report for bin, description, issue unit, net per unit and available: all match
- Reworked the shortages: MW79-28S 2 spools, MW35-12H 1 spool, GT75 6 rolls, BOB-2206 18; PO numbers, PO dates and due-date-first allocation are right
- Checked the substitutes: MW82-28S with an 840 F pot is approved, the 1964 materials are converted correctly, and the GT100 width change is sent to Coil Engineering
- Checked order notes: SOL-2815 kitted for 38, BRK-0932 for 4, XFM-5031 leads 24 in, DOP-3302 at 96 coils; all carried through
- Changed four Board quantities and recalculated: kit and requisition numbers updated with no errors, as the message claims
- Printed the workbook to PDF: each kit sheet fits one page, nothing clipped or overlapping
- Added the standard hours against due dates for every order: the stated figures are right, but the tight-spots list leaves out DOP-3302

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coils to wind: BRK-0932 4 (ship 3 plus 1 cut-up); SOL-2815 38 (balance of 60); CTR-2206-03 240; XFM-5031 60; BRK-4410-01 10; CTR-2206-05 120; RLY-1180-02 600; XFM-5075 20; CHK-6120 36; DOP-3302 96 (24 sets x 4). Machines: W-1 CTR-05 and RLY; W-2 CTR-03; W-4 SOL and XFM-5075; W-5 XFM-5031 and CHK; W-6 both brake coils; W-7 DOP.
   - The work **agrees**
2. Wire kit weight = turns x mean turn x wires in hand / 12 x lb per 1,000 ft x coils x scrap allowance: #24H 58.9 lb (BRK-0932); #26H 23.7 and #34H 20.6 (SOL); #28S 78.5 (CTR-03); #25H 15.7 and #18H 20.6 (XFM-5031); #20H 154.5 (BRK-4410); #35S 40.3 (CTR-05); #38S 43.8 (RLY); #18H 38.1 and #12H 48.1 (XFM-5075); #14H 36.8, two in hand (CHK); #27H 94.1 (DOP).
   - The work **agrees**
3. Spools to requisition (largest of weight, supply positions, whole coils per spool on no-splice work): #12H 1x60; #14H 2x60 (two in hand); #18H 2x60 (two spindles); #20H 4x60 (no splice, 3 coils per spool; weight alone gives 3); #24H 4x25 (no joints, 1 coil per spool; weight alone gives 3); #25H 2x25; #26H 1x25; #27H 4x25; #34H 3x10; #35S 6x10; #38S 6x10 (six spindles); #28S 4x25.
   - The work **agrees**
4. #28 MW 79-C is short for CTR-2206-03: 78.5 lb needed, 50 lb available, PO 4500718301 not due until 09/02, order due 08/21. Run the whole order in approved substitute MW82-28S (125 lb available), solder pot at 840 F, noted on the kit sheet. Do not mix wire types or use MW 35-C.
   - The work **agrees**
5. #12H is short for XFM-5075: 48.1 lb needed, 0 available (60 on hand, all allocated). PO 4500718263, 120 lb, due 08/19; order due 08/26, so start it after the wire arrives. BOB-2206 is short across the two contactor orders: 245 + 123 = 368 needed, 350 available, 18 short on CTR-2206-05; PO 4500718290 due 08/18, order due 08/24.
   - The work **agrees**
6. 3/4 in glass tape GT75: 251 ft for SOL-2815 plus 885 ft for DOP-3302 (14.07 x 2.68 / 0.375 / 12 = 8.38 ft per coil x 96 x 1.10) = 1,136 ft = 11 rolls; 5 available. SOL (due 08/20) is covered first; DOP (due 08/28) is short 6 rolls until PO 4500718277 lands 08/24. Wind DOP in week 34, tape what the remaining stock allows (about 31 coils, 7 full sets), finish the week after; ask for the PO to be expedited. No tape width change without Coil Engineering.
   - The work **agrees**
7. BRK-0932 old names converted: HF Formex #24 to MW35-24H; .007 V.C. 5-1/4 to AR7-525, 41 strips per coil x 15.375 in, 221 ft, 2 rolls; cotton tape to GT100, 145 ft; lead to LW14-BK, 21 ft; lugs to TRM-R10-14, 8; tube TUB-0932, 4; washers WSH-0932, 8.
   - The work **agrees**
8. Other week totals: AR5-425 447 ft, 2 rolls; AR5-288 204 ft, 1 roll; AR7-288 78 ft, 1 roll; AR10-288 224 ft, 2 rolls; AR10-225 79 ft, 1 roll; AR10-425 39 ft, 1 roll; GT100 343 ft, 4 rolls; MIC75 885 ft, 9 rolls; PFT125 396 ft, 2 rolls; PFT100 330 ft, 2 rolls; PFT138 143 ft, 1 roll; BOB-1180 612; BOB-5031 62; TRM-250T 735. XFM-5031 leads are cut 24 in per the order note, not 12 in: 252 ft each of LW18-BK and LW18-YL.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
