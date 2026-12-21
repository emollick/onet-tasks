# Prepare the weekly parts back order report

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15894

> **O\*NET task:** Provide ongoing analyses in areas such as transportation costs, parts procurement, back orders, or delivery processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Allocate stock and incoming purchase orders to a railcar repair company's open parts back orders and issue the weekly report, including a new view of cars held. |
|:---|:---|
| Employer (invented) | Stickney Western Railcar, Inc., Chicago, IL (railcar repair shops and central parts stores) |
| To hand over | Excel workbook (Summary, Cars Held, Line Detail, Release List, Expedite List) |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7.5, 7.5, 8) |
| Left for a person after the AI | **12 minutes**, so 97.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Monday parts meeting, 9/14/2026, 8:30**  
> Notes: Helen Haddad, Director of Materials  
> In the room: Bryan Wallace, Yolanda Gomez, Sean Mensah, Ryan Aguilar, Keith Woods. On the phone: Earl Baker (Galesburg), Nadia Carpenter (Kansas City), Rebecca McDonald (Hammond).
>
> - Bryan wants to open the report and see which cars are stuck, what each one is waiting for and when it can go. Today he has to dig that out of the line detail.
> - Nadia has two cars waiting on draft gears and has heard nothing. She'll look at anything we can offer.
> - Earl: CNEX 340287 left Galesburg Friday. He used a slack adjuster he had off a scrap car. The back order is still open in the system. Treat it as cancelled. Ryan will close it.
> - Keith: the bearings and side frames in inspection clear this week. Dates are in the stock file.
> - Yolanda and Sean are calling suppliers this morning. Results by 11.
>
> **ACTION: Logistics Analyst. Weekly back order report, as of today.**
>
> - One Excel workbook, `back_order_report_2026-09-14.xlsx`. Same tabs and layout as last week's: Summary, Line Detail, Release List, Expedite List. MP-14 rules apply.
> - Add a Cars Held tab after the Summary. One row per Priority 1 car: shop, parts it's waiting on, date the last part lands, which part that is, and anything we could do to get it out sooner. This stays in the report from now on.
> - Rewrite the Summary notes for this week. Bryan reads those first. Keep them short.
> - To me by end of day. I'll send it to Bryan and the shop managers tonight. Ryan pulls the Release List first thing Tuesday, and Yolanda and Sean work the Expedite List.
>
> In the folder:
> - `open_backorders_2026-09-14.xlsx`
> - `stock_status_2026-09-14.xlsx` (Central Stores and shop stock)
> - `open_po_lines_2026-09-14.csv`
> - `supplier_call_around_2026-09-14.eml`
> - `back_order_report_2026-09-08.xlsx` (last week's)
> - `MP-14_back_order_report_rev6.docx`
>
> Helen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MP-14\_back\_order\_report\_rev6.docx](inputs/MP-14_back_order_report_rev6.docx) · Word document, 39 KB
- [back\_order\_report\_2026-09-08.xlsx](inputs/back_order_report_2026-09-08.xlsx) · Excel workbook, 37 KB
- [open\_backorders\_2026-09-14.xlsx](inputs/open_backorders_2026-09-14.xlsx) · Excel workbook, 16 KB
- [open\_po\_lines\_2026-09-14.csv](inputs/open_po_lines_2026-09-14.csv) · CSV table, 8 KB
- [stock\_status\_2026-09-14.xlsx](inputs/stock_status_2026-09-14.xlsx) · Excel workbook, 22 KB
- [supplier\_call\_around\_2026-09-14.eml](inputs/supplier_call_around_2026-09-14.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [back\_order\_report\_2026-09-14.xlsx](output/back_order_report_2026-09-14.xlsx) · Excel workbook, 44 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Helen, the 9/14 report is ready to send: `back_order_report_2026-09-14.xlsx`, in last week's layout with Cars Held added after the Summary.
>
> **Where we stand**
> - 21 cars are held, down from 30. Open lines are 132, up from 122.
> - 5 cars have no date. Three need draft gears: BRDX 61696 and HGTX 5576 at Kansas City, and PRLX 8761 at Galesburg. Two need seal kits: PRLX 9075 and BRDX 61657 at Decatur.
> - We can land parts for all 5 by 9/17 and bring 6 more cars forward, if the shop managers agree.
> - **Nadia's two cars:** 14 of the approved alternate gear (M-901G) are now free at Central Stores. Her 3 would arrive 9/17.
>
> **Decision for you or Bryan**
> - Hammond has 12 bearing adapters over max, and three cars need 20. I followed MP-14 order: 8 to MWTX 27036, which is then complete 9/23, and 4 to CNEX 340704.
> - If the 8 go to KGLX 104190 instead, that car is complete 9/17, but MWTX 27036 stays at 10/7.
>
> **Not in the report, because MP-14 doesn't list a shop's own stock as an option**
> - Kansas City already shows 4 of the M-901G gears on its own shelf, so Nadia may not need to wait for ours.
> - Galesburg shows 4 of the alternate side bearings. If it uses those on CNEX 340238, ours could go to KGLX 104508, which would get them 9/18 instead of 10/6.
>
> **For the team**
> - **Yolanda:** we are 16 side bearings short after Delmar's cut. Before she places them, 24 of the Hollis alternate are due 10/12 on PO 448116.
> - **Yolanda and Sean:** I used the call-around dates, which still need to be keyed. I show the Delmar PO at 10, not the system's 16.
> - **Ryan:** CNEX 340287 is counted as cancelled, and he still has to close W41388.
> - **Ryan:** the Release List covers available stock only. These ship as they clear inspection:
>   - Tuesday, 48 Class K bearings: W39789 (16), W40619 (24), W41459 (2) and W41672 (6).
>   - Wednesday, 2 side frames: W41643 and W41054.
>
> The cracked bolster has no clear date, so I did not count it as supply.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 0 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated all 132 lines and every status and date matched. The stuck cars, options and pick list are clear. The loosely worded bearing adapter split is only a proposal, and the alternative is shown beside it.
- **Nothing** (the middle answer). The dates, stock shares, pull list and buyer list I checked follow the company's rules and this morning's supplier calls. The one debatable choice, who gets Hammond's spare parts, is a proposal, with the alternative spelled out beside it.
- **Nothing**. Recalculating all 132 lines from the source files gave the same dates and statuses. The bearing adapter split is a proposal for managers, and the report states the alternative beside it, so loose wording there misleads nobody.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Drop the "MP-14 order" claim, offer the 12 adapters to KGLX 104190 and CNEX 340704 as a stated choice, and update the dates and notes for all three cars.
- **15 minutes** (counts). Offer Hammond's adapters to KGLX 104190 (8) and CNEX 340704 (4), call it a judgement call, and correct dates and comments for KGLX 104190 and MWTX 27036 throughout.
- **15 minutes**. Offer 8 adapters to KGLX 104190 and 4 to CNEX 340704, call it a judgement call, and correct both affected cars' options, dates and comments in Summary, Cars Held and Line Detail.

**Confirmed mistakes**

Mistakes that matter:

1. It says Hammond's 12 spare bearing adapters go to MWTX 27036 and CNEX 340704 "in MP-14 order". By that rule KGLX 104190 comes second. The split is a judgement call, and giving KGLX 104190 the 8 would finish two cars by 9/17, not one. *(reasoning or advice)*

The verdict: The report is accurate and ready to use: every back order line, date, stock release and supplier chase matches the source files. Its one fault is presenting the split of scarce bearing adapters as company rule, when it is a debatable choice that leaves one car waiting longer.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The Cars Held tab shows each stuck car, its last part and date, and a workable option checked against real spare stock. | All 132 line statuses and arrival dates match an independent rebuild from stock, purchase orders and the morning's supplier calls. | The new Cars Held tab shows each stuck car, its last part and date, and a specific workable way to free it sooner. |
| What holds it back | It says the Hammond bearing adapter split follows the procedure's order, when skipping the second car in line was a judgement call. | It misstates the rule order for Hammond's 12 spare bearing adapters, and its suggested split finishes one car by 9/17 instead of two. | It says sharing Hammond's spare bearing adapters follows the procedure's order when it doesn't, and that split finishes one car by 9/17 instead of two. |
| Why this grade | Supplier calls, stock and rules are applied correctly across 132 lines, and the new tab answers the director's question directly. The one mislabelled choice is disclosed beside its alternative, so managers can still decide. Most analysts would slip more. | The dates, release list and held-car options are right and ready to use, which few people manage in a day. The one poor parts split is only a proposal, and the alternative is spelled out beside it. | The dates, stock rules and supplier calls are worked through carefully, and the director could send it tonight. The one debatable parts split is mislabelled, but the alternative is spelled out beside it for managers to choose. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The report answers what was asked, and its dates and lists are sound. The bearing adapter split is sensible. It is loosely described as the rule, but the competing cars are shown and managers must approve it anyway.
- **Nothing** (the middle answer). All tabs are complete, and dates follow the supplier calls and company rules. One spare-parts suggestion is wrongly described as following the rule order, but it is sensible, needs managers' agreement, and the main alternative is shown.
- **Nothing**. The report has every requested tab, and its dates and stock options hold up. Calling the Hammond adapter split rule order is a slip, but the split is sensible, only a proposal, and the Decatur alternative is shown.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Reword the adapter notes in the workbook and message: the rule gives Decatur the last 4, but they would not free its car, so we suggest Kansas City.
- **12 minutes** (counts). Reword the summary note, Decatur car entry, line comment and cover message: rule order gives Decatur the last 4, but we suggest Kansas City because 4 completes its car.
- **12 minutes**. Reword the summary note, Cars Held entries, line comments and cover message to say Decatur was next by rule, but four adapters wouldn't free its car, so Kansas City is recommended.

### Confirmed mistakes

Mistakes that matter:

1. The report says Hammond's 12 spare bearing adapters were offered in the company's rule order. By that order the last 4 go to Decatur's car KGLX 104190, not Kansas City's CNEX 340704. Skipping Decatur was a sensible judgment, but it is presented as the rule. *(reasoning or advice)*

The verdict: The report is accurate and ready to use: every line's status, date and supply source checks out, and the held-car options are sound. Its one fault is telling the director that a split of scarce bearing adapters followed company rules when part of it was judgment.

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
| What it does best | All 132 lines carry the right status and arrival date, and Cars Held shows what each stuck car needs and how to free it. | The Cars Held tab shows each stuck car's missing parts, last arrival date and a workable way to free it sooner. | The Cars Held tab shows every stuck car, its last part and date, and a workable way to free it sooner. |
| What holds it back | It says the Hammond adapter split follows company rule order, when giving the last four to Kansas City was the analyst's own choice. | It says Hammond's spare adapters follow the rule order, when the last four actually skip Decatur's car in favour of Kansas City's. | It says Hammond's spare adapters were offered in rule order, when the rule would send the last four to Decatur, not Kansas City. |
| Why this grade | I recalculated every line and all matched. The new tab answers the director's questions and gives workable fixes for stuck cars. One sensible choice is mislabelled as the rule, but the trade-off is mostly laid out for her. | Supplier calls, inspection stock and the cancelled order are handled correctly, and all five undated cars get a fix. The one mislabelled choice is sensible, and the main trade-off behind it is put to the managers. | The dates, supplier updates and stock rules I checked were applied correctly, and it finds quicker options for 11 cars. The one mislabelled choice is sensible, and the message puts the main trade-off to the director. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the MP-14 allocation in code from the back orders, stock, PO lines and call-around, with W41388 left out. All 132 lines match on order, status, covered-by, arrival date, days late, short quantity, age and last week's arrival.
- Recomputed the Summary. 132 lines, \$140,312.65, 21 cars, 41 past need, 25 with no date or no PO, 46 opened, 35 closed and 1 cancelled all agree. Last week's column (122, \$116,706.20, 30, 49, 31) also agrees. Formula ranges cover every row.
- Checked Cars Held. All 21 Priority 1 cars are there, with correct last part and landing dates. Every approved alternate and every shop over max was found and correctly dated.
- Checked the Release List. 18 complete and 2 part releases, with correct quantities, bins and ship and arrive dates. No reserved or QA hold stock is used.
- Checked the Expedite List. All required PO lines and short items are present, and quantities owed, promise dates and shortages are right. Needed-on-dock dates follow last week's convention.
- Checked the call-around overrides. The Hollis split, Lindqvist split, Delmar cut to 10, lapsed promises and receiving inspection days are all applied correctly.
- Checked the message. Car counts, the 16-short side bearing figure, the QA hold shipments and the shop shelf stock figures agree with the inputs. The claim that the bearing adapters were offered in MP-14 order does not.
- Viewed page images of the Summary, Cars Held, Release List, Expedite List and first Line Detail page. No error found in the content.

Inspector 2:

- Rebuilt the MP-14 allocation in code from the back orders, stock, PO and call-around files: all 132 lines match on status, cover, arrival date and short quantity.
- Summary: 132 lines, \$140,312.65, 21 cars, 41 past need date and 25 with no date or no PO all recalculated and correct. Last week's figures and the movement (46 opened, 35 closed, 1 cancelled) also tie.
- CNEX 340287 / W41388 is left out and counted as cancelled, as the brief asked.
- Last Wk Arrival column checked against the 9/8 report: no differences.
- Expedite List rebuilt: every required row is present, and quantity owed, P1/P2 counts, cars and Needed on Dock all match.
- Release List: 20 rows (18 complete, 2 partial) agree with available stock. Leaving out QA-hold items follows last week's practice.
- Cars Held: last part, dates, approved alternates and shop-over-max quantities checked for every late or no-date P1 line. All options and landing dates are right except the order claimed for the Hammond adapters.
- Looked at the page images for Summary, Cars Held, the first Line Detail page and the Expedite List: readable, with no lost text that matters.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope and movement: 132 open lines worth \$140,312.65 (133 in the export less W41388 line 3 for CNEX 340287, cancelled in the meeting notes). Movement from last week's 122: 46 opened, 35 closed, 1 cancelled. 41 lines are past need date, against 49 last week.
   - The work **agrees**
2. Status after allocating under MP-14 with the call-around dates applied: RELEASE 18, ON TIME 27, LATE 62, NO DATE 14, NO PO 11. By priority: P1 5/0/18/5/0, P2 6/17/20/5/5, P3 7/10/24/4/6. Age buckets 0-7: 46, 8-14: 35, 15-30: 27, 31-60: 19, over 60: 5.
   - The work **agrees**
3. Cars held: 21 cars on 28 Priority 1 lines, down from 30 cars. Last part lands: BRDX 61783 9/16; KGLX 104528 and BRDX 61320 9/17; CNEX 340488 and HGTX 5698 9/22; PRLX 8834 9/24; PRLX 8362 9/28; PRLX 8237 9/29; KGLX 104224 10/1; CNEX 340238 10/2; KGLX 104508 10/6; MWTX 27036 and KGLX 104190 10/7; BRDX 61249 and CNEX 340704 10/8; BRDX 61022 10/16. No date: BRDX 61696, HGTX 5576 and PRLX 8761 (draft gears, PO 447227), BRDX 61657 and PRLX 9075 (seal kits, PO 447266).
   - The work **agrees**
4. Release List: 20 rows from available stock, 18 of them completing their line. The two partials are W41623 line 3 (3 of 5 E50BE knuckles) and W41748 line 4 (4 of 19 friction wedges). All ship 9/15. QA hold stock (48 K bearings clearing 9/15, 2 side frames clearing 9/16) is dated supply and not on the list; the cracked bolster has no clear date and is not supply.
   - The work **agrees**
5. Quantities to buy with no PO behind them: 16 side bearings (30-3145, after Delmar cut its PO to 10), 14 handholds (60-6121), 5 vacuum relief valves (40-4130), 4 hand brakes (20-2192), 2 outlet gates (50-5101).
   - The work **agrees**
6. Expedite List under MP-14 section 7: 29 PO lines plus the 5 buys. Five PO lines have no valid date and carry back orders: 447227-1 draft gears, 447266-1 gates, 447266-3 seal kits, 447258-3 vacuum reliefs, 447212-4 F knuckles. PO 447659-1 (24 K adapters) has no date but no back order rests on it, because the dated 48 on 448105-8 cover them all.
   - The work **agrees**
7. Options for held cars: alternate 10-1264 (14 available) for the draft gears on BRDX 61696, HGTX 5576 and PRLX 8761; alternate side bearing 30-3146 (6 available) covers only one of CNEX 340238 or KGLX 104508; alternate shoe 20-2106 for KGLX 104190. Shop surplus above max, arriving 9/17: 4 seal kits at FTM for both Decatur cars, 2 gates at KCK for BRDX 61022, 2 service portions at KCK for PRLX 8362, 2 brake cylinders at HAM for PRLX 8761, 2 slack adjusters at NLR for PRLX 8237, 12 K adapters at HAM.
   - The work **agrees**
8. Judgment on the options: the 12 surplus adapters free two cars if 8 go to KGLX 104190 (DEC) and 4 to CNEX 340704 (KCK). MWTX 27036 also waits on an outlet valve until 9/23, so it gains less. PRLX 8237 still waits on center plate liners until 9/22 even with the slack adjuster. If every option is agreed, 13 cars have all parts by 9/18, against 3 as things stand.
   - The work **differs, and the work is right**: MP-14 ranks MWTX 27036 first for the 8; the work also shows the KGLX 104190 alternative with correct dates.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
