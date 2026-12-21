# Schedule August inbound loads for vinyl plant

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › everyday assignment for O\*NET task 1409

> **O\*NET task:** Schedule deliveries based on production forecasts, material substitutions, storage and handling facilities, and maintenance requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan four weeks of inbound material deliveries for a vinyl siding plant, working around a resin substitution, silo and bay limits, and maintenance closures. |
|:---|:---|
| Employer (invented) | Darby Creek Building Products, Columbus, OH |
| To hand over | Excel workbook with load list, weekly dock calendar and daily stock projection |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 12) |
| Left for a person after the AI | **8 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 8 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Notes: August inbound materials meeting**  
> Tue Jul 28, 2026. Latoya Sullivan (notes), Donna Sandoval, Danielle Wright, Walter Schmidt, Minh Hollis, Janice Harrison, Jack Lockhart, Julie Chavez, Jin Dunn
>
> - Gulfmark stops shipping GV-660 after Aug 14. Siding and soffit substrate goes to PP-670 on Mon Aug 17. Capstock and window profile stay on GV-660, so we have to bank enough before the cutoff.
> - S2 is down for inspection Aug 10-12 and comes back as the PP-670 silo.
> - Jack's Rev C forecast is final. Week 34 includes a Saturday.
> - Loads confirmed for Aug 3-5 stay as booked. The carton load booked for Aug 12 has to move, Dock 2 is closed that week.
> - Minh's other August work orders are in the CMMS export.
>
> **ACTION: Jin Dunn. Due Thu Jul 30, noon.**
>
> Build the inbound delivery schedule for Mon Aug 3 through Fri Aug 28, covering every material on Julie's list. One Excel workbook (.xlsx) with:
>
> 1. **Load list.** One line per load: date, slot, dock or bulk pad, material, supplier, PO and release number, quantity, and the silo or bay it goes to. Include the loads already booked. Danielle sends releases from this Friday morning.
> 2. **Dock calendar.** One printable page per week. Walter posts it in receiving.
> 3. **Daily stock projection.** Every material, and every silo separately, with usage, receipts and closing stock. Show which silo the blenders draw GV-660 from each day, since Minh needs S2 empty on time.
>
> Stay inside storage limits and above minimum cover every day. Don't bring in more loads than it takes to do that. Freight is already over budget.
>
> If you have to make a judgment call, note it in the workbook.
>
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CF-118\_compound\_formulas\_rev14.pdf](inputs/CF-118_compound_formulas_rev14.pdf) · PDF, 3 KB
- [RCV-07\_receiving\_and\_storage\_rules\_rev10.pdf](inputs/RCV-07_receiving_and_storage_rules_rev10.pdf) · PDF, 4 KB
- [TMS-26-014\_resin\_substitution.docx](inputs/TMS-26-014_resin_substitution.docx) · Word document, 37 KB
- [cmms\_export\_maintenance\_aug2026.csv](inputs/cmms_export_maintenance_aug2026.csv) · CSV table, 1 KB
- [email\_wright\_resin\_supply\_2026-07-28.eml](inputs/email_wright_resin_supply_2026-07-28.eml) · email, 1 KB
- [inbound\_materials\_list\_2026-07-28.xlsx](inputs/inbound_materials_list_2026-07-28.xlsx) · Excel workbook, 9 KB
- [production\_forecast\_wk32-36\_revC.xlsx](inputs/production_forecast_wk32-36_revC.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Inbound\_delivery\_schedule\_Aug3-28\_2026.xlsx](output/Inbound_delivery_schedule_Aug3-28_2026.xlsx) · Excel workbook, 67 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The inbound schedule for Aug 3–28 is done, in one workbook: load list, four one-page dock calendars, and daily stock by material and silo. Judgment calls are on the Notes sheet, and I added Usage and Checks sheets for the math.
>
> The plan has 51 loads: 8 stay as booked, 1 is moved and 42 are new releases. That is the fewest that hold minimum cover through Aug 28 for every material. Every day stays inside the storage, dock and receiving limits, with no more than four loads a day.
>
> - **S2:** The blenders draw it down on Aug 3 and empty it on Aug 4, three days before Minh needs it. No GV-660 goes into it.
> - **GV-660:** 18 loads arrive by Aug 14. S1 is filled by Aug 4 and held as the bank. The blenders draw from S3 from Aug 5 to 14, then from S1 from Aug 17 until it runs out on Aug 26, then S3 again.
> - **PP-670:** 16 loads, all into S2. The first two arrive on Aug 13.
> - **Carton load 040:** It moves from Aug 12 to Thu Aug 6, 10:00, Dock 2. It has to arrive by Aug 7, or cartons fall below minimum cover while Dock 2 is closed.
>
> **To settle:**
> 1. **Should Gulfmark hold a 19th GV-660 load for Fri Aug 14? (Latoya, before releases go out Friday)** The plan ends Aug 28 only 9,469 lb above minimum, about 0.8% of the GV-660 used Aug 3–28, and nothing more arrives until Aug 31. The load is not in the plan. It only fits if S3 closes Aug 13 at 84,000 lb or less, which would mean usage has run over.
> 2. **Will Licking Valley take Aug 6 for load 040? (Danielle)** I assumed yes, because the materials list says they will move it to Aug 5 or later.
> 3. **Will S2 and Dock 2 come back on time? (Minh)** PP-670 needs S2 on Thu Aug 13. Carton load 041 needs Dock 2 on Mon Aug 17, and neither load can slip a day.
>
> Opening stock is Julie's projection from the Jul 27 count, so check the silo levels on Monday morning. If a load's date, slot, dock or silo changes on the load list, the calendars and stock update. The "Latest date" column and the written notes do not.
>
> The stock sheet prints on 11 x 17; everything else prints on letter.
>
> Files are in output/:
> - Inbound_delivery_schedule_Aug3-28_2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 1 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the stock day by day. The schedule keeps every material above minimum, inside storage limits and clear of closures, with the fewest loads. The calendars are ready to post, and the known slips sit in side notes.
- **Nothing** (counts). The schedule uses the fewest loads possible and stays within storage, dock and minimum-stock rules every day. The calendars are ready to post. The faults are in side notes and would not change any delivery.
- **Nothing**. All 51 deliveries fit the storage, dock and supplier limits, stock never falls below minimum, and no load is surplus. The confirmed slips sit in side notes and change no delivery or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Latest date" column reads as if a load can slip to any day up to that date. Some days in between do not work: GV-660 and calcium carbonate trucks planned for Aug 12 cannot come Aug 13, when all three bulk slots are taken. *(wording)*
2. A note says a tenth PP-670 load by Aug 21 would leave 2,628 lb of room in silo S2. With two loads a day at most, it would overfill S2 by about 22,700 lb on Aug 19. The plan rightly avoids it. *(fact or figure)*
3. The note on the Aug 17 carton load says stock would close at 1,181 if the dock repair overruns. The workbook's own projection gives 1,179. The conclusion, about 1.3 days of stock, still holds. *(fact or figure)*

The verdict: The schedule is sound and ready to use: it covers every material with the fewest possible loads, 51, and keeps every storage, dock and minimum-stock rule each day. Only small slips in the notes and one loosely worded column need tidying.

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
| What it does best | It meets every storage, cover, dock and supplier limit with the provable minimum of 51 loads, and live formulas tie the calendars and stock together. | It meets every storage, cover, dock and supplier limit with the provable minimum of 51 loads, and live formulas check each rule. | It meets every storage, cover, dock and maintenance limit with the provably fewest loads, 51, and the stock figures follow live from the load list. |
| What holds it back | The typed-in "Latest date" column can mislead, because some days before the date shown would not actually work for that load. | The typed-in "Latest date" column suggests loads can slip to any day up to that date, when some days between are already full. | The typed-in "Latest date" column and a couple of notes are slightly off and could mislead someone rescheduling a late truck. |
| Why this grade | The schedule can be released Friday as it stands. It catches the hidden traps, such as closed docks, the silo changeover and the Saturday run, proves no load is wasted, and flags decisions by name. The slips are trivial. | The schedule works as handed in: no shortages, no overfilled silos, no wasted freight. It flags the thin resin reserve and names who must decide. Most professionals would miss at least one buried constraint; the slips here are harmless. | The schedule works every day, avoids all the hidden closures, wastes no freight and can be posted and released from directly. It also flags the real risks with names and dates. The few slips change no delivery. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The loads, calendars and daily stock agree with each other and respect every storage, cover, supplier and maintenance limit. The two wrong figures are side remarks in the notes and change no delivery.
- **Nothing** (the middle answer). The delivery plan follows the supplier, storage and maintenance limits and uses the fewest loads possible. The two wrong figures sit in side notes, and correcting them would not change any delivery or decision.
- **Nothing**. All 51 deliveries fit the storage, dock and supplier limits, and stock stays above minimum every day. The two wrong figures sit in side notes; correcting them would not change any delivery, calendar page or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Rewrite the one Notes cell (D18) to say no tenth load can fit by Aug 21, because it would overfill S2 by 22,686 lb on Aug 19; the schedule stays unchanged.
- **8 minutes** (counts). Rewrite the Notes line to say a tenth resin load cannot fit by Aug 21, because arriving by Aug 18 would overfill silo S2 by about 22,700 lb on Aug 19.
- **10 minutes**. Rewrite the one sentence on the Notes sheet to say a tenth PP-670 load by Aug 21 cannot fit, because it would overfill silo S2 by 22,686 lb on Aug 19.

### Confirmed mistakes

Mistakes that matter:

1. The Notes sheet says a tenth PP-670 resin load by Aug 21 would still fit silo S2, with 2,628 lb to spare. It would not: the load would have to arrive by Aug 18, overfilling S2 by about 22,700 lb on Aug 19. *(reasoning or advice)*

Slips that would do no harm:

1. The Notes sheet says cartons would close Aug 17 at 1,181 if that day's delivery is missed. The workbook's own stock sheet gives 1,179. The "about 1.3 days of stock" conclusion is unaffected. *(fact or figure)*

The verdict: The schedule is sound and ready to use: 51 loads, the fewest possible, with every storage, dock and minimum-stock rule met daily. One side note wrongly says an extra PP-670 resin load would fit in silo S2; it would overfill it.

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
| What it does best | It proves 51 loads is the minimum and keeps every silo, bay, dock and cover rule satisfied on every day. | It meets every storage, dock, supplier and stock-cover rule with the fewest possible loads, 51, and proves it with live daily stock calculations. | The 51-load plan meets every silo, dock, cover and supplier limit at once, with stock figures that trace back to the load list. |
| What holds it back | One note wrongly says a tenth PP-670 load by Aug 21 would still fit in silo S2, which could mislead anyone adding a truck. | One note wrongly says a tenth substitute-resin load by August 21 would fit silo S2, which could mislead someone adding a safety load. | One note wrongly says a tenth PP-670 load would fit by Aug 21; acting on it would overfill silo S2. |
| Why this grade | The schedule works as delivered: it catches every closure, supplier limit and formula change, uses the fewest trucks, and flags the real risks. The one wrong note concerns a load that is not in the plan. | The schedule can be released as it stands: every limit holds, no load is wasted, and the tight spots are flagged with named owners. The one real error is in a side note about a load not planned. | The schedule works as issued: releases can go out, calendars can be posted, and S2 empties early. It handles traps many planners would miss. The wrong side note concerns a load that isn't in the plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt daily usage for all 9 materials from Rev C forecast, yields, CF-118 and TMS-26-014: matches the Usage sheet to the whole lb or carton
- Worked out the fewest loads per material from opening stock, usage and cover: 18, 16, 3, 3, 2, 2, 2, 2, 3 = 51, same as the plan
- Checked opening stock, receipts, usage, closing, cover and space day by day for every silo and bay: no breach of minimum cover or storage
- Checked the 9 booked loads against Julie's sheet: dates, slots, docks, POs and releases all kept, only carton load 040 moved
- Checked release numbers, load sizes, POs and suppliers on new loads: correct and in date order
- Checked supply and closure rules (Gulfmark cap and cutoff, PP-670 two a day, S2, Dock 2, blower, LT-07, Tuesday/Thursday totes, four loads a day): all met
- Worked through the 'Latest date' column by hand: no wrong date found
- Moved load 040 to Aug 7 and a PP-670 load to Aug 18 and recalculated: calendars, stock and Checks updated as claimed
- Viewed the four dock calendar pages: one page each, readable, and they match the load list
- Tested the figures in the Notes: the tenth PP-670 load claim fails, and one carton figure is 2 off the stock sheet

Inspector 2:

- Rebuilt daily usage for weeks 32-36 from forecast Rev C, the net yields, CF-118 and the TMS-26-014 phr changes: all nine materials match the Usage sheet to the whole lb or ea.
- Ran my own stock projection from the 51 loads: closing stock, minimum cover, silo room and bay/pad/floor positions match the workbook (largest differences are a few lb from rounding), with no cover or storage breach on any day.
- Worked out the fewest loads per material (GV 18, PP 16, CC 3, TR 3, AIM 2, TS 2, PA 2, LP 2, CTN 3 = 51): the plan equals the minimum for every material.
- Checked suppliers, POs, load sizes, release numbers in date order and booked loads against the materials list: all correct, and the Aug 3-5 bookings are unchanged.
- Checked the rules: four loads a day, slots, Gulfmark cap of 10 and Aug 14 cutoff, PP-670 from Aug 13 at two a day, Dock 2 closure, blower down Aug 20, LT-07 out Aug 24-25, TS-181 on Tue/Thu only, no Saturday receiving. All met.
- S2 is empty on Aug 4, no GV-660 goes into it, and the first PP-670 load is in on Aug 13. The daily draw plan balances silo by silo.
- Recomputed the 'Latest date' column by slipping each load one at a time: 50 of 51 match. The other, PP-670 release 001, is correctly held at Aug 13 by the TMS.
- Moved a load's date, slot and silo and recalculated in LibreOffice: calendars, stock and checks followed, and the over-limit silo was flagged as BREAK.
- Looked at the page images for the load list, four dock calendars, stock projection, Notes and Checks: each calendar is one readable page that matches the load list.
- Checked the figures in Notes and the message (9,469 lb, 0.8%, 84,000 lb, 53 of 52 positions, 2,628 lb, Aug 31 needs): all hold except one carton figure.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Minimum total is 51 loads for Aug 3-28, including the 8 confirmed loads and the moved carton load: GV-660 18, PP-670 16, CC-3T 3, TR-92 3, AIM-330 2, TS-181 2, PA-20 2, LP-7 2, CTN-1256 3. Each is (Aug 3-28 usage + minimum cover at close of Aug 28 - opening stock) / load size, rounded up. A solver run confirmed that 51 loads can meet every rule at once; many different date patterns work.
   - The work **agrees**
2. Daily resin usage from good lb / yield, compound split and phr: GV-660 about 83,548 lb/day in week 32 and 85,246 in week 33, then only capstock and window profile at 25,693 (week 34) and 26,081 (week 35). PP-670 about 57,657 lb/day in week 34 (six days) and 57,770 in week 35. Aug 3-28 totals: GV-660 about 1,128,500 lb, PP-670 about 634,800 lb.
   - The work **agrees**
3. GV-660 bank: S1 and S3 together must close Fri Aug 14 with at least about 310,560 lb (Aug 17-28 usage plus Aug 31 cover), since no GV-660 arrives Aug 15-30. All 18 loads must land by Aug 14, no more than 10 per week. That closes Aug 14 at about 320,000 lb and Aug 28 at about 35,500 lb, with no load putting S1 or S3 over 225,000 lb on opening stock.
   - The work **agrees**
4. S2 is drawn to zero by close of Fri Aug 7 (86,000 lb opening, about one day of usage), has no fill or draw Aug 10-12, and from Thu Aug 13 takes PP-670 only, up to 222,000 lb. The first PP-670 load arrives Aug 13 and at least 2 loads are in by Aug 14.
   - The work **agrees**
5. No bulk loads on Thu Aug 20 (blower B-1), so at least 7 PP-670 loads are in by Wed Aug 19 and at least 9 by Fri Aug 21 to cover Saturday Aug 22 running and Monday cover. PP-670 never exceeds 2 loads a day. The closing PP-670 balance on Aug 28 with 16 loads is about 85,200 lb.
   - The work **agrees**
6. Carton release 040 moves from Aug 12 to Aug 5, 6 or 7 through Dock 2. It cannot wait for Aug 17, because cover would fail during the Aug 10-14 closure. Later carton loads arrive on Aug 17 and then on Aug 21 or 24 (28-bundle limit, 2-day cover).
   - The work **agrees**
7. No supersacks (TR-92, AIM-330) on Aug 24-25 while LT-07 is out, so the second AIM-330 load is in by Fri Aug 21 (cover would otherwise fail Aug 24). The first TR-92 and AIM-330 loads are due by Aug 10.
   - The work **agrees**
8. From Aug 17 the substrate formula changes to 1.1 phr PA-20 and 1.0 phr TS-181 (total 121.2 phr). PA-20 usage rises from about 734 to 891 lb/day and TS-181 from about 845 to 885 lb/day. First PA-20 load is due by Aug 6. TS-181 arrives on Tuesdays or Thursdays only, the first by Thu Aug 6 and the second by Tue Aug 25.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
