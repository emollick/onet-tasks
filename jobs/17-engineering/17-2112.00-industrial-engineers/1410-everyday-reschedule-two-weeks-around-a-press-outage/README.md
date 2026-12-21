# Reschedule two weeks around a press outage

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › everyday assignment for O\*NET task 1410

> **O\*NET task:** Regulate and alter workflow schedules according to established manufacturing sequences and lead times to expedite production operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rework a packaging plant's two-week machine schedule after a press breakdown, a rush order and a late film delivery, and issue it as Rev 1. |
|:---|:---|
| Employer (invented) | Ogeechee Flexible Packaging, Inc., Savannah, GA |
| To hand over | Excel workbook (revised machine schedule, order ship dates and wall board) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Fri 8/14, about 3:30
>
> I'm between meetings and then I'm on the Port Wentworth warehouse move all week, so the schedule is yours from now. Sorry about the timing.
>
> I issued Rev 0 for weeks 34 and 35 this morning and three things have hit it since:
>
> - Press 2 is down Monday and Tuesday for a gearbox (Frank's email)
> - Tybee Roads needs 61829 a week early, on the Fri 8/21 truck (Layla's email)
> - the Canoochee sealant film is short until Thursday (Agnieszka's email)
>
> I need you to rework the whole thing and issue **Rev 1**, Mon 8/17 through Fri 8/28, every machine, all 24 orders. Same Excel workbook, same three tabs as Rev 0: Schedule, Orders, Board. Save it as `PS_2026-W34-35_Rev1.xlsx`.
>
> Mark, Doris and Margaret run their departments straight off the Schedule tab, and Mark prints it for the 05:30 huddle Monday, so it has to be something they can actually run. Layla works from the Orders tab. If anything is going to miss its ship date, put the truck it will make and a line on why, so she can call the customer.
>
> Denise does not want Saturday unless it really saves a ship date. If you need it, show which machine and what hours.
>
> 61788 is already on Pouch 2 and stays there. Nothing else is staged that can't be moved, so resequence however you need to. Go by the 15:05 floor status. The estimates for tonight are good.
>
> What's in the folder:
>
> - `PS_2026-W34-35_Rev0.xlsx`: this morning's schedule
> - `WIP_Status_2026-08-14.xlsx`: where every order and machine stands
> - `Item_Master_and_Machine_Standards.xlsx`: routings, cure times, speeds, setups
> - `PC-014_Scheduling_Rules.docx`: our scheduling rules
> - the three emails
>
> Just the workbook, no write-up needed. Thanks, I owe you one.
>
> Bradley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Email\_Press2\_gearbox.eml](inputs/Email_Press2_gearbox.eml) · email, 1 KB
- [Email\_SF-350E\_film.eml](inputs/Email_SF-350E_film.eml) · email, 1 KB
- [Email\_Tybee\_Roads\_61829.eml](inputs/Email_Tybee_Roads_61829.eml) · email, 1 KB
- [Item\_Master\_and\_Machine\_Standards.xlsx](inputs/Item_Master_and_Machine_Standards.xlsx) · Excel workbook, 9 KB
- [PC-014\_Scheduling\_Rules.docx](inputs/PC-014_Scheduling_Rules.docx) · Word document, 38 KB
- [PS\_2026-W34-35\_Rev0.xlsx](inputs/PS_2026-W34-35_Rev0.xlsx) · Excel workbook, 17 KB
- [WIP\_Status\_2026-08-14.xlsx](inputs/WIP_Status_2026-08-14.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PS\_2026-W34-35\_Rev1.xlsx](output/PS_2026-W34-35_Rev1.xlsx) · Excel workbook, 19 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Bradley,
>
> Rev 1 is done: every machine, all 24 orders, Mon 8/17 through Fri 8/28. 23 orders make their ship dates and one ships a day late. There is no Saturday overtime.
>
> **For Layla**
> - **61806 Vernon River Dark Roast misses Mon 8/24 and makes the Tue 8/25 truck.** Only Press 2 can run this 9-color job. After printing it needs 72 hours of cure and 14 hours on the pouch machine. Going first on Press 2 Wednesday, or working Sat 8/22, would not save it. The Tybee pull-in did not cause it.
> - **61829 Tybee Roads makes the Fri 8/21 truck, whole order.** It goes first on Press 1 Monday and finishes Wed 8/19 at 17:30. It pushes nobody else off their truck.
>
> **Watch these**
> - **61809 Brier Creek BBQ has only 2 hours to spare for Fri 8/21.** It goes first on Press 2 Wednesday. If Frank hands the press back after 08:00, it misses that truck.
> - **61806 has to come off its second laminating pass Friday night 8/21.** If it slips to Monday, it misses Tuesday too.
>
> **Canoochee film:** 61814 gets the film in house. 61830 runs on Thursday's delivery and laminates Friday morning, so a late truck Thursday won't hurt it.
>
> **Two things for you**
> 1. **Do you want to try to save 61806?** The way I found is to print it on Press 2 before the gearbox job, for example tomorrow, Sat 8/15, 06:00–09:00. It would then finish Fri 8/21 and make Monday's truck. I left it out because Frank only cleared the press to finish tonight's work, and he is finding metal in the oil. It would need a yes from both Frank and Denise today, and I'd have to reissue the schedule.
> 2. **"Prepared by" is blank** on the Schedule and Orders tabs. Fill in a name before Mark prints it.
>
> Machine changes are in the Schedule remarks, and the Rev 0 finish is on the Orders tab. I also added the Press 2 downtime to the Schedule and Board, and a remarks column to Orders.
>
> The file is `output/PS_2026-W34-35_Rev1.xlsx`. I haven't sent it to anyone.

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

- **Nothing**. I recalculated every run, setup, cure and truck time, and all follow the plant's rules. All 24 orders are covered, the rush order ships Friday, and the one unavoidable late order is explained with its new truck.
- **Nothing** (counts). I recalculated every run, setup, cure wait and machine limit, and all of them hold. Tybee Roads makes Friday's truck. The one late order cannot be avoided, and its new truck and reason are given. No Saturday work is needed.
- **Nothing**. All 24 orders are scheduled within the plant's rules on machine limits, curing, film and the press outage. Tybee Roads makes its Friday truck. The one unavoidable late order shows its new truck and the reason.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule can be run as issued: every time, setup, cure and machine limit checks out, and the three tabs agree. It holds 23 of 24 ship dates without Saturday work and clearly explains the one unavoidable late order. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every run time, setup, cure, film and shift limit checks out, and only one unavoidable order slips, by a single day, without Saturday work. | All 24 orders run within every cure, setup, shift and machine limit; only one order ships late, by one unavoidable day, with no Saturday work. | Every run obeys the setup, cure, shift and film rules, and only one order is late, with no Saturday work. |
| What holds it back | The Schedule prints small across eight pages, and the tight Friday order 61809 has only two hours of slack after the gearbox repair. | The Schedule prints small, one machine per page with much empty space, and "Prepared by" is left blank for someone to fill in. | Remarks are sparse, the "Prepared by" line is blank, and the schedule prints small across eight mostly empty pages. |
| Why this grade | I rechecked every line against the plant's rules and found no errors. The rush order makes its truck, the one late order truly cannot be saved, and the reason is ready for the customer call. | I recalculated every run, setup, cure and handoff and found no errors. The rush order makes its truck, the one late order is explained for the customer call, and tight spots are flagged. Most schedulers would slip somewhere. | I recalculated all 77 runs and found no timing or rule errors. The rush order makes its truck, and the one unavoidable late order has a new truck and a clear reason. Many experienced schedulers would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every run time, setup, curing wait, machine limit and truck date checks out against the plant's rules. The one late order truly cannot be saved within them, and it is clearly explained for the customer call.
- **Nothing** (counts). I rechecked every run time, setup, waiting period, machine limit and ship date, and all hold. The one late order is unavoidable and clearly explained. The departments can run from it; the blank name line is trivial.
- **Nothing**. Every run time, setup, curing wait and machine limit checks out. The urgent order makes its truck, and the one unavoidable late order is explained with its new truck. The blank name line needs only a signature.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule can be run as issued: all 77 operations follow the plant's rules, and 23 of 24 orders ship on time without Saturday work. The one unavoidable late order is clearly explained with its new truck date. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every run, setup, cure and move time obeys the plant's rules, and 23 of 24 orders ship on time without Saturday work. | It holds 23 of 24 ship dates, including the pulled-in Tybee order, with no Saturday work and no broken cure or machine rules. | Every run time, setup, cure and machine limit checks out, and only the one order that cannot be saved ships late, by one day. |
| What holds it back | "Prepared by" is left blank on the issued schedule, and the printed pages use small type with mostly empty space. | "Prepared by" is left blank, and the printed schedule is small type spread over eight mostly empty pages. | "Prepared by" is left blank on an issued schedule, and one order has only two hours of slack against its truck. |
| Why this grade | I rechecked all 77 machine runs and found no rule broken. The rush order ships on time, the one late order is unavoidable and clearly explained, and tight spots are flagged. Most planners would slip somewhere. | The schedule can be run as issued. Only the one unavoidable order is late, with its new truck and reason given. Tight spots are flagged, and most schedulers would slip somewhere in a rework this tangled. | The departments can run this schedule as issued. It absorbs all three disruptions, gets the rush order out on time, avoids Saturday work, and explains the single unavoidable late order. Most planners would leave a timing slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed setup and run hours for all 77 operations from the item master standards (quarter-hour round-up, ink-set and format changeovers): all match.
- Recomputed every finish time on the shift calendars, including SL-2 first shift only and no weekend work: all match, with no overlap on any machine.
- Checked routing order, 2-hour moves, and LAM 1 and LAM 2 cure times against the item master and the 15:05 WIP status: no violations.
- Checked machine limits (P1 8 colors / 42 in web, SL-2 44 in web, pouch machine formats): no violations.
- Press 2 is empty until Wed 8/19 06:00, and the first job carries a full 2.75 h setup: correct.
- SF-350E film: 61814 (77,000 ft) uses the 90,000 ft in house. 61830 laminates Fri 8/21, after the film is usable Thu 14:00: correct.
- All 24 orders and every Rev 0 operation are present. Item, quantity, footage, customer and Rev 0 finish match the sources.
- Orders tab: finish, truck and status recomputed with the 13:00 cutoff all match. 23 orders are on time and 61806 is late to Tue 8/25.
- 61806 worked independently: even first on Press 2 Wed 06:00 it cures until Sat 8/22 16:15, so Mon 8/24 cannot be made and Saturday 8/22 does not help. The claim is true.
- 61809 has 2 h to spare and needs Press 2 back by 08:00 Wed: confirmed.
- The Sat 8/15 06:00-09:00 option for 61806 finishes Fri 8/21: confirmed.
- All five machine changes from Rev 0 are noted in the Schedule remarks.
- Board tab rebuilt shift by shift from the Schedule: every cell matches.
- Page images viewed (Press 1, Press 2, laminator, PM-2, Orders, Board): readable. The page-break settings start each machine on its own page.

Inspector 2:

- Recalculated setup and run hours for all 77 operations from the item master (speeds, quarter-hour rounding, ink set and format changes, full setup on Press 2 after the gearbox): all match.
- Recalculated every finish time against shift hours, nights and the weekend, including SL-2 first shift only: all match. No overlaps on any machine.
- Checked routings, 2-hour moves and 24/48-hour cures from the 15:05 floor status: no violations and no missing operations for any of the 24 orders.
- Checked machine limits (P1 8 colors and 42 in, SL-2 44 in, pouch machine formats): all respected.
- Press 2 is empty until Wed 8/19 06:00, and 61788 stays on PM-2 with 6.50 h and no setup: correct.
- SF-350E film: 61814 (77,000 ft) fits the 90,000 ft in house. 61830 laminates Fri 8/21 08:45, after the Thu 8/20 14:00 release: correct.
- Orders tab: quantities, ship dates (61829 moved to 8/21), finishes, trucks under the 13:00 cutoff, status and Rev 0 finishes all agree with the Schedule and Rev 0.
- Worked 61806 independently: even first on Press 2 Wednesday, its cure ends Sat 8/22 at 16:15, after overtime closes. Tue 8/25 is the earliest truck, as stated.
- Tested the 61809 margin: a 2-hour slip finishes slitting at exactly 13:00 Fri 8/21, and a 2.25-hour slip misses the truck, as stated.
- Tested the Sat 8/15 06:00-09:00 print option for 61806: it finishes Fri 8/21 and makes Monday's truck, as stated.
- Compared every order's machine with Rev 0: all machine changes are marked in Remarks and none is marked falsely.
- Rebuilt the Board from the Schedule, every machine and shift: all cells match.
- Viewed a sample of the printed pages (Schedule, Orders and Board): headers repeat, and the remarks are readable and not cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 23 of 24 orders can hold their ship dates (61829 counted at its new date, Fri 8/21), with no Saturday overtime. A full 77-operation schedule proving this was built and checked against every rule in the files.
   - The work **agrees**
2. 61806 (Vernon River Dark Roast) is the only order that must miss. It is 9-color, so Press 2 only, from Wed 8/19 06:00. Two laminator passes with 24 h and 48 h cures mean it cannot be slit before Mon 8/24 06:00, then 2 h move and 14.0 h on a pouch machine (1.0 setup + 13.0 run). Earliest finish is Tue 8/25 07:30, so it ships Tue 8/25, one day after Mon 8/24. Saturday does not help: even run first on Press 2, its cure ends Sat 8/22 at 16:15, after the 14:00 close.
   - The work **agrees**
3. 61809 (Brier Creek BBQ, 48 in web, Press 2 and Slitter 1 only) must be first on Press 2 on Wed 8/19 and go straight through: print Wed 06:00-14:45 (2.75 + 6.0 h), laminate Wed 16:45 to Thu 06:30, cure to Fri 06:30, slit on SL-1 Fri 06:30-11:00, against the 13:00 cutoff on Fri 8/21. Any other order ahead of it on Press 2 makes it late.
   - The work **agrees**
4. 61829 (Tybee Roads) can make Fri 8/21, but only if printed on Press 1 on Mon or Tue (3.75 h run there instead of 2.75 h on Press 2). Working back from Fri 13:00: pouching starts by Thu 16:15, slitting by Thu 11:45, laminating by Wed 08:45. Waiting for Press 2 on Wed finishes about Fri 17:45 at best, which is late.
   - The work **agrees**
5. The 90,000 ft of SF-350E in house goes to 61814 (77,000 ft, due Mon 8/24). 61830 (83,500 ft, due Thu 8/27) waits and is not laminated before Thu 8/20 14:00 (10:00 dock arrival + 4 h), and still makes its date. The other way round, 61814 would finish about Mon 8/24 19:45, late.
   - The work **agrees**
6. Six unprinted orders can run only on Press 2, so none can print before Wed 8/19 06:00: 61806, 61824, 61836 and 61845 (9 or 10 colors), 61809 and 61825 (48 in web). The first job on Press 2 takes a full 2.75 h setup because the decks come back washed up.
   - The work **agrees**
7. Orders moved from Press 2 to Press 1 need new run hours at 400 ft/min: 61814 goes from 2.50 to 3.25 h, 61829 from 2.75 to 3.75 h, 61833 (if moved) from 0.75 to 1.00 h. Setups are reset to the new sequence (1.50 h same ink set, 2.75 h otherwise).
   - The work **agrees**
8. 61788 stays first on PM-2, Mon 8/17 06:00-12:30 (6.5 h left, no setup). Sequences after it are open, and more than one Rev 1 is valid if it meets PC-014.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
