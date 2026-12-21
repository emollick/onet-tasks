# Schedule the molding presses for April 20

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Manufacturing Engineers](../README.md) › everyday assignment for O\*NET task 18170

> **O\*NET task:** Communicate manufacturing capabilities, production schedules, or other information to facilitate production processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a one-week press schedule for a small rubber molding shop, with a compound mixing list and a ship-date list for every open order. |
|:---|:---|
| Employer (invented) | Wagners Point Rubber Co., Baltimore, MD |
| To hand over | Excel workbook with press board, mill list and ship dates |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Wagners Point Rubber Co.  |  Work request WR-2611**
>
> | | |
> |---|---|
> | Opened | Thu 4/16/2026, 10:20 AM |
> | Opened by | Olga Jimenez, Production |
> | Assigned to | Thomas Hernandez, Manufacturing Engineering |
> | Subject | Press schedule, week of April 20 |
> | Needed by | Before the mill starts Friday morning, 4/17 |
>
> Hey Tom,
>
> Need the press schedule for next week, Monday 4/20 through Friday 4/24. Joe has Press 3 for the heaters the first part of the week, so it'll take some shuffling. I'd rather everybody work off the same sheet than off my whiteboard.
>
> Can you put it in one Excel workbook, three tabs, each one printing on a single page:
>
> 1. **Press board** for Marcus and Andrew. Every press, every shift, with the work order, mold, compound and how many heats they should get. Show the mold changes, which three presses run each night, and the oven loads. They'll tape it up at the presses, so it has to read from a few feet away.
> 2. **Mill list** for Pedro. What to mix each day, how many batches of what, starting with this Friday for Monday. Finish with what he mixes on Friday the 24th for Monday the 27th. Put the bought compounds on there too, so he knows what to preform and when.
> 3. **Ship dates** for Ngozi. Every open order, the date it's due and the date it'll really ship. If something's going to be late, give her the new date and a reason she can repeat to the customer. She's calling people Friday.
>
> If there's open press time after everything that has to run, pull in the May 1 orders.
>
> Everything's attached: open orders, compound stock, the press and mold book, our loading rules, Joe's note on Press 3 and Marcus's note on what'll be hanging Monday.
>
> Thanks!  
> Olga

Files that came with it ([all of them as text](inputs-as-text.md)):

- [compound\_stock\_2026-04-16.csv](inputs/compound_stock_2026-04-16.csv) · CSV table, 1 KB
- [floor\_handoff\_friday.eml](inputs/floor_handoff_friday.eml) · email, 1 KB
- [how\_we\_load\_the\_presses.docx](inputs/how_we_load_the_presses.docx) · Word document, 37 KB
- [open\_orders\_2026-04-16.csv](inputs/open_orders_2026-04-16.csv) · CSV table, 3 KB
- [press3\_heaters.eml](inputs/press3_heaters.eml) · email, 1 KB
- [press\_and\_mold\_book.xlsx](inputs/press_and_mold_book.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Press\_Schedule\_Week\_of\_2026-04-20.xlsx](output/Press_Schedule_Week_of_2026-04-20.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Olga,
>
> The press schedule for next week is ready: one workbook with the press board, mill list and ship dates, each on a single page. Print the press board on 11x17; it will fit on letter, but it won't read from a few feet away.
>
> **Late**
> - **40786, Severn Tide butterfly valve seats:** all 40 ship Tue 4/28 instead of Fri 4/24. The mold is out for weld repair until Thursday afternoon. This date only holds if Kenneth picks it up Thursday.
> - **40804, Old Forge wheel chocks:** 80 ship on the due date, Mon 4/27. The other 120 ship Wed 4/29. They only fit Press 5, which is full with other orders until Thursday. The 4/29 date assumes P5 runs both Monday and Tuesday nights that week.
>
> Everything else on the board ships on or before its due date. Both May 1 orders fit and are ready to ship Mon 4/27.
>
> **Keep an eye on**
> - **Thursday's oven:** 40805 has to be loaded by noon. If it isn't, 40800 won't come out before we close Friday and will ship late.
> - **Tuesday night on P5:** that mold takes two people to unload. I have the P4 operator helping, so Andrew should know ahead of time.
> - **Wednesday first shift:** all five presses change molds. P4's change can wait until mid-morning if you're short of hands.
> - **Pedro, this Friday:** he has a full seven batches. Monday only needs three of them. The other four are early because Wednesday would otherwise need eight. I assumed nothing else is booked on the mill Friday.
>
> **Questions for you**
> 1. Will Accounting release 40807, the Fells Point credit hold? It's off the board, and Ngozi has no date to give. If it clears by 8:00 Friday morning, 4/24, it can still make its 4/29 due date.
> 2. Do you want any of the May 6–8 orders started Monday 4/27? Pedro's last mix covers only the wheel chocks, and he has three open slots that Friday. Tell him by that morning. I showed those orders shipping on their due dates, from a rough check of that week rather than a full schedule.
>
> I assumed bought compounds get preformed the shift before they're pressed. The press, mold, oven and compound limits all check out against your loading rules.
>
> Tom
>
> The workbook is `/work/output/Press_Schedule_Week_of_2026-04-20.xlsx`.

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

- **Nothing**. I rechecked the press counts, mold changes, oven times, rubber quantities and ship dates against the shop's rules, and they hold. Each tab fits one page, and the two late orders have clear reasons to give customers.
- **Nothing** (counts). I recalculated the press counts, mold changes, oven loads, mixing amounts and ship dates against the shop's rules, and they hold. Each tab prints on one page, and the two late orders have dates and reasons customers can be told.
- **Nothing**. The press counts, mold changes, night crews, oven loads, rubber quantities and ship dates all agree with the shop's rules and stock. The late orders have new dates and reasons customers will understand. Each tab prints on one page.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule can be used as it stands: every shift fits the available hours, molds suit their presses, and compound and oven timing work. Only the two unavoidable orders run late, with clear reasons for customers. Checking found no real mistakes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | Heat counts, mold changes, oven loads, mixing and ship dates all agree with each other and follow the shop's loading rules. | Every heat count, mold change, night crew pick and oven load I recalculated fits the shop's rules, leaving only two orders with late pieces. | It fits every press, mold, oven, crew and mixing limit together, so only two orders have late pieces, each with a correct new date and reason. |
| What holds it back | Split shift cells, mold and compound lines and footnotes on the press board are small for reading from several feet away. | Split-shift cells, mold lines and notes on the press board are small for something meant to be read from several feet away. | The press board is dense on split shifts, where mold and compound text is small for reading from a few feet away. |
| Why this grade | The schedule works as written: only two orders run late, both unavoidably, and the May 1 orders are pulled in. It catches traps such as Thursday's oven deadline and Wednesday's mixing limit, which many professionals would miss. | The schedule works as written: counts are right, the tight Thursday oven sequence is caught, May 1 orders are pulled in, and late customers get honest dates with repeatable reasons. Most professionals would slip somewhere in this puzzle. | The heat counts, hours, oven timing and ship dates I checked hold up. All three one-page sheets are usable as they stand, and they catch traps most schedulers would miss, such as the overnight oven load and Wednesday's mixing limit. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Heat counts, mold changes, night crews, oven loads, compound and ship dates all agree with the shop's own rules. Each tab fits one page, the late orders have repeatable reasons, and open questions are clearly put to Olga.
- **Nothing** (counts). I recalculated the press counts, mold changes, oven loads, key rubber quantities and ship dates, and they follow the shop's own rules. All three pages print cleanly, and late orders have new dates and reasons customers will understand.
- **Nothing**. I rechecked heat counts, shift hours, mold changes, oven timing, rubber quantities and ship dates against the plant's rules, and they hold. Each sheet fits one page, and late orders have dates and reasons customers can be told.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule can be used as it stands: press times, mold changes, night crews, oven loads, rubber quantities and ship dates all check out against the shop's rules. It correctly names the only two late orders, with reasons customers can be given. No mistakes found.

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
| What it does best | Heat counts, night crews, oven timing and compound all fit together, leaving only two orders with late pieces, each with a clear reason. | The schedule obeys the press, mold, oven, crew and compound limits together, and only two orders have late pieces. | Heat counts, mold changes, oven loads, mixing and ship dates all agree with each other and with the shop's loading rules. |
| What holds it back | The press board is dense, with small mold and compound text in split shifts, so it needs 11x17 paper to read from a distance. | Split-shift cells on the board and the ship dates text print small, so the board needs 11x17 paper to read from a distance. | The press board packs small text into split shift boxes, so mold and compound are hard to read from a few feet away. |
| Why this grade | The heat counts I recalculated matched, and the schedule follows the shop's rules. All three one-page tabs are ready to use. It also spots the tight oven slot, two-person unload and mixing overload that many schedulers would miss. | The heat counts, press hours, compound pounds and ship dates I checked agree with the shop's rules. Late orders carry reasons a customer can hear, and the message flags the real risks. Most engineers would slip somewhere. | The schedule works as written, keeps lateness to two unavoidable cases, and gives each reader a usable single page. Most experienced engineers would slip somewhere on the stock, scrap, oven or mixing limits. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated heats for every open order (finished stock once, scrap added, rounded up to whole heats): all match the board totals, including 121 for 40783, 52 for 40788, 102 for 40798 and 41 through Friday for 40804.
- Recalculated minutes for every press and shift, including mold changes: none is over 450 min, and no shift is planned for more heats than fit.
- Checked clamp range, platen fit, process and the clean-side rule for every mold and press pairing: all are allowed.
- Checked crew and downtime: three presses each night, P3 locked out until Wednesday first shift, mold changes on first shift only, M-233 not used before Friday 4/24.
- Checked oven loads: no overlaps, one order per load, 6 hr and 20 hr cycles, staff present to load and unload. The noon limit for 40805 holds.
- Recalculated pounds by compound and day with the 5% allowance, batches and left over: all match, and no day runs short or goes over seven batches. The claim that Wednesday would otherwise need 8 batches is correct.
- Checked bought-compound preform pounds, lot order, use-by dates and the PO 7731 arrival: all correct.
- Worked out ship dates from last press or oven-out day plus finishing days: all match, including 40786 on 4/28 and 40804 as 80 on 4/27 and 120 on 4/29.
- Compared WO, SO, PO, customer, part, description, quantity and due date on the Ship dates tab with the open order file: all 26 orders are present and match, with 40804 split 80 and 120.
- Checked the held order 40807: 21 heats on P4 on Monday 4/27 with two finishing days makes 4/29, as stated.
- Checked page setup and page images: three tabs, each fits one page, press board set to 11x17, nothing cut off or overlapping.
- Checked the statements in message.md against the workbook and inputs: they agree.

Inspector 2:

- Worked out heats for every open order from the mold book (stock taken off once, scrap added, rounded up): all scheduled orders match the board, e.g. 40783 = 121, 40798 = 102, 40810 = 75. 40804 needs 102, with 41 this week and 61 the next.
- Added up press hours per shift including mold changes: every press and shift is at or under 7.5 hours. The tightest is P1 on Monday at 7.50.
- Checked tons, platen size, transfer process and clean side for each mold and press: all fit. P3 stays empty until Wednesday, and M-233 is used only on Friday.
- Checked night crews and mold changes: three presses each night, and all changes are on first shift.
- Checked the oven: one compound and one work order per load, no overlaps, 6 and 20 hour cures are right, and the Thursday noon cutoff holds.
- Recalculated daily compound use with the 5% allowance: it matches the pounds check, no day runs short, and no day exceeds seven batches. Mixing only a day ahead would put 8 batches on Wednesday, as stated.
- Checked bought compounds: pounds, lots, oldest lot first and the PO 7731 arrival are all right, and the held lot R26-033 is not used.
- Worked out ship dates from finishing days and oven time: all match, including 40786 on Tue 4/28 and 40804 as 80 on 4/27 and 120 on 4/29.
- Compared all 26 orders on the Ship dates tab with the order file: customer, PO, SO, part, due date and quantity all match. 40804 is split 80 and 120.
- Checked the 40807 claim: 21 heats plus a mold change fit on P4 on Monday 4/27, and there is enough NR-60B, so 4/29 can be met.
- Rendered the workbook: three tabs, one page each, with the board set for 11x17. Nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Only two open orders with dates must ship late. Every other order due through Tue 4/28 can be made on time under the loading rules (checked by search: many valid schedules exist, e.g. nights on P4 and P5 all week, with the third operator on P2 Mon, P1 Tue, P3 Wed and Thu).
   - The work **agrees**
2. WO 40786 (CV-2330 butterfly seat, Severn Tide, due Fri 4/24) ships Tue 4/28. Mold M-233 is out for weld repair until first shift Fri 4/24. 32 net pcs = 17 heats x 18 min = 5.1 h plus 1.5 h mold change = 6.6 h, so it finishes Friday on P3 or P4, then 2 finishing days.
   - The work **agrees**
3. WO 40804 (WC-2750 wheel chock, Old Forge, priority S, due Mon 4/27) ships complete Wed 4/29. It fits only P5. P5 has 67.5 h for the week; the other P5 work needs 41.8 h of running plus 5.0 h of changes (7.5 h with the chock change), and the chocks need 103 heats = 41.2 h. About 41 heats fit by Friday and the rest finish on second shift Tue 4/28. Since Ship Complete is N, roughly 80 pcs could go Mon 4/27.
   - The work **agrees**
4. Whole heats after stock and scrap: CV-1180 121; FS-4090 78 + 52; CV-2330 17; MM-2120 53; FB-3010 21; EJ-2880 26; PL-2260 31; HV-0310 52; CV-1152 63; CV-2210 103; FS-4150 62; HG-3100 62 new + 20 carried over; WC-2750 103; VD-4220 43; MM-2070 38 carried over; for 5/1, DB-2380 82 and GR-0225 75.
   - The work **differs, and the work is right**: Rule says add scrap: 204/4=51, 408/4=102, 624/12=52, 204/2=102. Beforehand figures divided by yield; others match.
5. Press fit: M-275, M-288, M-301 and M-310 run only on P5; transfer molds M-207 and M-212 only on P4; M-409, M-415 and M-422 only on P2. P3 is empty Mon 4/20 and Tue 4/21. WO 40771 (38 heats, 10.1 h, 2 finishing days, due Wed 4/22) means P4 must run Monday night.
   - The work **agrees**
6. P2 and oven: FS-4150 cannot run through before Wed 4/22 first shift: red silicone on hand is 65 lb (about 22 heats) against about 182 lb needed for 62 heats, and the 250 lb delivery is usable Wednesday. VD-4220 must be in the 20 h oven by about 18:30 Thu 4/23 to come out Friday and ship Tue 4/28. Silicone and FKM never share an oven load; each work order is its own load.
   - The work **agrees**
7. No press time needed for WO 40795 (300 grommets ship from 640 in stock, leaving 340 toward WO 40810, net 1,160) or WO 40768 (in trim, ships 4/17). WO 40807 is on credit hold: kept off the board, date to be set on release. The 5/6 to 5/8 orders stay for later and hold their dates.
   - The work **agrees**
8. Mill, for the example schedule with 5% loss: Friday 4/17 needs about 2 batches C-60B and 1 of NR-60B for Monday; roughly 29 batches in total through Fri 4/24 (about 15 NR, 7 E, 4 C, 3 N), never over 7 a day. Exact daily split follows the schedule chosen. NR-60B lot R26-033 (75 lb, past use-by, on hold) is not counted.
   - The work **differs, and the work is right**: 33 batches, not 29: 8 C-60B are needed once the May 1 ladder pads run. Pounds balance daily, never over seven.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
