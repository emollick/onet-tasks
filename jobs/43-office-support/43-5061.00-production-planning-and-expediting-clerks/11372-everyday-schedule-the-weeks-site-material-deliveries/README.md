# Schedule the week's site material deliveries

[All jobs](../../../README.md) › [Office support](../../README.md) › [Production, Planning, and Expediting Clerks](../README.md) › everyday assignment for O\*NET task 11372

> **O\*NET task:** Arrange for delivery, assembly, or distribution of supplies or parts to expedite flow of materials and meet production schedules.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule two trucks to deliver a week of pipe, duct and equipment to six building sites, with load sheets and a list of late items. |
|:---|:---|
| Employer (invented) | Tolliver Brandt Mechanical, Inc., Washington, DC |
| To hand over | Excel workbook with delivery schedule, load sheets and open items |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Dispatch desk  
> **From:** Dana Drummond  
> **Thu 8/13/2026**
>
> I'm out from tomorrow and back Monday 8/24. Dispatch is yours until then.
>
> First thing up is the delivery schedule for the week of Monday 8/17. Every open request in `material_requests_wk0817.xlsx` needs a truck, a driver and a time that keeps the crews working.
>
> - Use last week's file, `delivery_schedule_wk0810.xlsx`, as the layout. Same three tabs: Schedule, Load sheets, Open items.
> - Truck limits, site windows, drive times and our rules are in `truck_and_site_guide.docx`.
> - Fab ready dates, open POs and stock are all as of this morning.
> - F-12 is at annual inspection all day Wednesday 8/19. No rental.
> - Read the notes from Cheryl and Karen before you set anything.
>
> Some POs and fab packages won't make the date. Find another way to get those on site: free stock, material coming back from another job, will-call, a part shipment. If there isn't one, put it on the first run it can make. Anything still going late, short or not at all goes on Open items with the date it will be there.
>
> If you cover a request from somewhere other than its listed source, show that on the load sheet so Pedro pulls the right thing. When a late PO comes in after that, it goes to stock.
>
> Pedro prints the load sheets and loads Monday's first runs from them Friday afternoon. The supers and both drivers work from the Schedule tab. Priya takes her gate registration off it too, so get it out Friday morning.
>
> Send back one Excel file, `delivery_schedule_wk0817.xlsx`.
>
> Dana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [baker\_half\_street\_0813.eml](inputs/baker_half_street_0813.eml) · email, 1 KB
- [delivery\_schedule\_wk0810.xlsx](inputs/delivery_schedule_wk0810.xlsx) · Excel workbook, 13 KB
- [fab\_status\_0813.xlsx](inputs/fab_status_0813.xlsx) · Excel workbook, 7 KB
- [kim\_penn\_street\_0813.eml](inputs/kim_penn_street_0813.eml) · email, 1 KB
- [material\_requests\_wk0817.xlsx](inputs/material_requests_wk0817.xlsx) · Excel workbook, 10 KB
- [open\_po\_0813.csv](inputs/open_po_0813.csv) · CSV table, 2 KB
- [truck\_and\_site\_guide.docx](inputs/truck_and_site_guide.docx) · Word document, 38 KB
- [warehouse\_stock\_0813.csv](inputs/warehouse_stock_0813.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [delivery\_schedule\_wk0817.xlsx](output/delivery_schedule_wk0817.xlsx) · Excel workbook, 19 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dana,
>
> The schedule for the week of 8/17 is done: `delivery_schedule_wk0817.xlsx`, same three tabs. Of the 38 requests, 35 get there complete and on time. Three are on Open items.
>
> **Open items**
>
> | Req no. | Site | Item | On site | Why |
> |---|---|---|---|---|
> | MR-3307 | BSM | VFD for P-3 | Thu 8/27, 4 working days late | PO moved to 8/26. None in stock, and the vendor has no earlier unit. |
> | MR-3325 | LSB | EX-12 duct, pcs 10-16 | Fri 8/21, 2 days late | Not ready until 8/20. Pcs 1-9 go on time Wednesday. |
> | MR-3344 | KST | SM-14 lined fittings | Fri 8/21, 1 day late | Not ready until 8/20, and no partial is possible. |
>
> **Late POs covered another way**
> - **MR-3315, balancing valves (FED):** all 28 come from stock. PO 61915 goes to stock when it arrives.
> - **MR-3323, 4" grooved couplings (LSB):** 48 are Cheryl's leftovers, picked up Monday, and 12 come from stock. PO 61921 goes to stock when it arrives.
> - **MR-3337, 4" no-hub couplings (HSR):** will-call at Potomac Valley on Thursday, then straight to Half Street.
>
> **Notes from Cheryl and Karen**
> - Nothing goes to Half Street Wednesday. The 2" copper due that day goes Tuesday.
> - HR-2 is off the truck at Penn Street by 7:30 Friday, ahead of Karen's 10:00 limit.
>
> **Where it is tight**
> - **Thursday, F-12 run 1 (FED, then BSM):** the truck is out all day Wednesday, so I assumed it gets loaded Thursday 6:00 to 6:30. It finishes at BSM at 8:55, and the lot closes at 9:00. If F-12 is not back by Thursday morning, or that run misses a window, the next flatbed day at both sites is Tuesday 8/25.
> - **Monday, B-07 run 1 (KST):** the fan-powered boxes are due in Friday. If they miss Friday loading, Pedro can load them Monday morning, as long as the truck leaves by 7:35.
>
> **Still to do (nothing has been sent or called in yet)**
> - Get the schedule out Friday morning. Priya's gate registration for Tuesday is due by noon Friday, and Thursday's by noon Tuesday.
> - Tell Potomac Valley that PO 61934 is will-call for Thursday 8/20, and cancel their 8/24 truck so it isn't delivered twice.
> - Put the VFD on the schedule for the week of 8/24.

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

- **Nothing**. Every request has a truck, driver and workable time, or is listed as late with a date. Truck limits, site hours, stock and ready dates all check out, and the substitute sources are shown for the warehouse.
- **Nothing** (counts). Every request has a truck, driver and workable time, or is listed as late with a date. Truck limits, site hours, stock and ready dates all check out, and the substitute sources are clearly marked for loading.
- **Nothing**. Every request has a truck, driver and time, or is listed with the date it will arrive. I checked loads, site hours, driver limits, stock and ready dates against the files and they hold.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule can be used as it stands. All 38 requests are accounted for, every run fits the truck limits, site hours and ready dates, substitute sources are marked for the loader, and the three late items carry correct dates. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every request gets a legal truck, driver and time, and late supplies are covered from returns, stock, will-call and a part shipment. | Every request gets a legal truck, driver and time, and late supplies are covered from site returns, free stock, will-call and a part shipment. | Every request gets a workable truck, driver and time, and three late purchase orders are covered from stock, a site return and will-call. |
| What holds it back | The printed Schedule tab is small and dense, and key moves such as the coupling pickup sit in the notes column. | Thursday's flatbed run clears the Bryant Street lot with only five minutes to spare, and the schedule does not offer a fallback. | Some schedule notes are dense and print small, and the Wednesday box truck is filled to its full 12 spots. |
| Why this grade | I checked runs against site windows, truck limits, driver clearance and ready dates, and found no conflict. Only three items run late, all unavoidable and correctly dated. Most dispatchers would miss at least one of these constraints. | I checked site windows, ready dates, stock, truck limits and driver clearance and found no errors. It catches traps many clerks would miss, such as loading the flatbed Thursday morning after inspection, and only three items run late. | I checked dates, site windows, truck limits, stock reserves and driver rules, and all hold. Only three items run late, each unavoidable and clearly dated. Most experienced dispatchers would slip on at least one of these constraints. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 38 requests are accounted for. Trucks, drivers, site hours, load limits, ready dates and stock all check out. Late orders are sensibly covered, the three late items are listed with dates, and the sheets print cleanly.
- **Nothing** (counts). Every request has a workable truck, driver and time within the site and truck rules. Late supplies are covered from real sources, the three late items are listed with dates, and the load sheets print cleanly.
- **Nothing**. Every request has a workable truck, driver and time within site windows, load limits and ready dates. Late materials are covered sensibly, and the three unavoidable delays are listed with correct dates. It can go out Friday morning.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule can be used as it stands. It gets 35 of 38 requests to site complete and on time, keeps to every truck limit and site window, and states the three late items with correct dates. No mistakes were found.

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
| What it does best | Every request gets a workable truck, driver and time within all site windows, and late purchase orders are covered from stock, leftovers and will-call. | Every request gets a workable truck, driver and time within all site rules, with late orders covered from stock, returned couplings and will-call. | Every one of the 38 requests gets a workable truck, driver and time, with late orders covered from stock, a site return and will-call. |
| What holds it back | Thursday's first flatbed run finishes five minutes before the lot closes; the message flags this, but the load sheet gives no fallback. | Thursday's two-stop flatbed run finishes five minutes before the lot closes, and the Schedule tab prints small. | The Thursday flatbed run finishes five minutes before the lot closes, and the Schedule tab prints in small type with long notes. |
| Why this grade | The schedule obeys the truck, driver, site and timing rules, catches the traps in the notes, and leaves only three unavoidable late items. Loaders get clear fallback instructions. Most experienced dispatchers would miss at least one of these. | I checked site windows, drive times, truck limits, stock and ready dates and found no errors. Only three unavoidable items are late. Load sheets tell the warehouse what to pull and what to do if goods arrive late. | I checked truck limits, site hours, drive times, driver clearance and ready dates, and all hold. Only three unavoidable items run late, each with a date. The load sheets add practical fallback instructions most dispatchers would leave out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 38 requests traced: 37 are on the schedule and load sheets; MR-3307 is on Open items only, because its PO is not due until 8/26. Passed.
- Quantity, UOM, weight, spots, longest piece and cover on every load line checked by code against the request log, including the MR-3323 and MR-3325 splits. All match.
- Run totals on Load sheets and Schedule recomputed. All agree and are within 12,000 lb / 8,500 lb and 12 spots; Wed run 1 is exactly 12.
- Truck limits checked: no Cover Y item on F-12, nothing over 10 ft on B-07, box truck only at KST, F-12 not used Wed 8/19. Passed.
- Drive times, unload times, site windows, 30-minute reloads, 6:00 start and 12:30 return recomputed for every run. All fit; Thu F-12 finishes at BSM at 8:55 against a 9:00 close.
- Fab ready and PO receipt dates checked against ship dates (next working day or later). All comply.
- Early-delivery limits checked (two working days, one at PSH). All comply.
- Free stock after RESERVED\_AFTER\_0821 checked for every stock pull, including 28 balancing valves and 12 couplings. All are covered.
- Late POs checked: 61915 covered from stock, 61921 by 48 HSR returns plus 12 stock, 61934 by will-call from 8/19. Sources are shown on the load sheets and the late POs are sent to stock.
- FED rules checked: Leticia only, one vehicle a day, plates correct, registration deadlines of Fri 8/14 noon and Tue 8/18 noon. Passed.
- Cheryl's and Karen's notes checked: no HSR truck Wednesday, couplings picked up Monday, HR-2 unloaded by 7:30 Friday. Passed.
- Open items dates and working days late recomputed (4, 2, 1). Correct.
- Fallback departure times on the load sheets (7:35, 7:45, 8:15) recomputed against windows and the next run. They work.
- Message claims (35 of 38 on time, next flatbed day 8/25, follow-up steps) checked against the files. They hold.
- All seven page images viewed. Same three tabs and columns as last week; text is readable with nothing cut off.

Inspector 2:

- All 38 requests matched by code to the load sheets on site, qty, UOM, weight, spots, longest piece and cover: 37 are loaded in full. The other, MR-3307 (VFD), is correctly on Open items only.
- Run totals, SUM formulas and Schedule spots and weights: all agree with the load sheets. No run is over 12 spots or its truck's payload.
- Drive times, unload times, back-at-shop times, 30-minute reload gaps, the 6:00 start and the 12:30 finish: all correct against the guide.
- Site windows: all stops fit, including BSM flatbed Tue/Thu, BSM dock, FED, LSB hoist slot, HSR curb lane, KST dock and PSH. The tightest is BSM Thursday, 8:10 to 8:55 against a 9:00 close.
- Truck limits: no Cover Y item is on F-12, nothing over 10 ft is on B-07, KST gets the box truck only, and F-12 is not used Wed 8/19.
- FED rules: Leticia drives both days, one vehicle per day, and the gate registration deadlines (noon Fri 8/14 and noon Tue 8/18) are right.
- Early delivery limits: nothing goes more than two working days ahead, and nothing more than one day ahead at Penn Street.
- Fab ready and PO receipt dates: every package and PO ships at least one working day after its date.
- Free stock (on hand less reserved): enough for every stock pull, including 28 balancing valves from 34 free and 12 couplings from 24 free.
- Late PO cover: MR-3315 from stock, MR-3323 from 48 HSR returns plus 12 stock, and MR-3337 by will-call after 8/19 all work and are shown on the load sheets.
- Cheryl's and Karen's notes: no HSR truck Wednesday, couplings picked up Monday, and HR-2 off the truck by 7:30 Friday. All met.
- Open items: dates and working days late (4, 2 and 1) are correct, and no earlier run is possible for any of the three.
- Fallback departure times in the load sheet notes (7:35, 7:45 and 8:15): each one still makes its window and the next run.
- Message claims (35 of 38 on time, next flatbed day Tue 8/25, PO actions): all agree with the files.
- Layout and all seven page images: same three tabs and columns as last week's file, readable, with no cut-off or overlapping text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 38 open requests: 37 can be on site in full by Fri 8/21 and only MR-3307 (VFD) cannot. 35 are fully on time; MR-3344 and the balance of MR-3325 are late. A feasible schedule was built and checked by code (14 runs, meeting all windows, drive times, weights, spots and the 12:30 return). Other run arrangements are also valid.
   - The work **agrees**
2. MR-3307 VFD for P-3 does not ship this week: PO 61902 is due 8/26, there is no stock and no earlier unit, so the first possible delivery is the BSM dock on Thu 8/27, 4 working days after the 8/21 need date.
   - The work **agrees**
3. MR-3344 sheet metal SM-14 is fab ready 8/20 and cannot be split, so it goes to K Street on B-07 Fri 8/21 between 6:00 and 8:30, 1 working day late.
   - The work **agrees**
4. MR-3325 exhaust duct EX-12 ships in two parts: pieces 1-9 (510 lb, 4 spots) by Wed 8/19, and pieces 10-16 (390 lb, 2 spots, ready 8/20) in the Fri 8/21 hoist slot, so 7 pieces are 2 working days late.
   - The work **agrees**
5. MR-3323, 60 couplings for LSB by Wed 8/19: PO 61921 is not due until 8/25, so use 24 from bin C-07-3 plus 36 of the 48 surplus at Half Street, picked up Mon 8/17 or Tue 8/18. The other 12 and the late PO go to stock.
   - The work **differs, and the work is right**: Uses all 48 returned couplings plus 12 from the bin; totals 60, free stock, on time Wednesday.
6. MR-3315, 28 balancing valves for FED by Thu 8/20: PO 61915 is not due until 8/21, so pull from bin B-04-1 (44 on hand less 10 reserved = 34 free) and let the PO go to stock. MR-3337, 300 no-hub couplings: will-call PO 61934 at Potomac Valley from Wed 8/19 and deliver to Half Street Thu 8/20 or Fri 8/21.
   - The work **agrees**
7. Thu 8/20 F-12 with Leticia must carry FED spools HW-05 (4 spots) and BSM spools CH-08 (6 spots) on one run, FED first: for example leave 6:05, FED 6:30-7:30, BSM 7:45-8:30. Both need the flatbed, Thursday is the only day that fits ready date, window and need date for either, and no other order or separate runs fit the two windows.
   - The work **agrees**
8. Other fixed points: Leticia drives B-07 to FED Tue 8/18 with the VAV boxes and Roy takes F-12 to BSM Tue. The K Street fan-powered boxes (MR-3342) must go Mon 8/17, because B-07 cannot fit them with Tuesday's FED load (13 spots against 12) or make both as separate runs in the two windows. Half Street's 8/19 copper (MR-3334) goes by Tue 8/18. Wed 8/19 uses B-07 only. HR-2 (MR-3355) is unloaded at Penn Street by 10:00 Fri 8/21.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
