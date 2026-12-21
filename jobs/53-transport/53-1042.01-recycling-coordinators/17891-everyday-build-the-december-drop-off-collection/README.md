# Build the December drop-off collection schedule

[All jobs](../../../README.md) › [Transport](../../README.md) › [Recycling Coordinators](../README.md) › everyday assignment for O\*NET task 17891

> **O\*NET task:** Coordinate recycling collection schedules to optimize service and efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set pull dates, run order and times for 28 drop-off recycling containers over the holidays, so none overflows and the single truck avoids light loads. |
|:---|:---|
| Employer (invented) | Blackland Community Recycling (nonprofit recycler), Austin, TX |
| To hand over | Excel workbook: Day Sheet, Site Calendar and fill rates |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **63 minutes**, so 92.5% of a person's time is saved (three judges: 60 minutes, 63 minutes, 83 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Fatima Silva, Director of Operations  
> **To:** Malia Choi, Recycling Coordinator  
> **Date:** Monday, November 16, 2026  
> **Subject:** FW: Drop-off schedule, December
>
> Malia,
>
> Please see Vincent's message below. Kindly prepare the drop-off collection schedule for Monday, November 30 through Saturday, January 2, covering all 28 containers at our eleven sites.
>
> I do not wish to repeat last winter's overflows, nor to send RO-11 across the county for half-empty boxes. Please set pull dates by how quickly each container fills, including the holiday increase visible in last winter's log, rather than carrying the weekly pattern forward. Our service standards (OPS-14) apply throughout. November stands as issued. The next schedule begins Monday, January 4, so every container must hold through the end of that day.
>
> Please send me one Excel workbook in the November layout: the Day Sheet, in run order with times, and the Site Calendar for our hosts. Add the expected percent full to each pull on the Day Sheet. Include a third tab with the fill rates you used, so that Dispatch can adjust when a driver reports something unusual.
>
> I need it by the end of Thursday. It goes to Dispatch and the hosts on Friday, November 20.
>
> Thank you,  
> Fatima Silva  
> Blackland Community Recycling
>
> ---
>
> **From:** Vincent Bowman, Fleet and Dispatch Supervisor  
> **To:** Fatima Silva  
> **Date:** Monday, November 16, 2026  
> **Subject:** Drop-off schedule, December
>
> Fatima,
>
> Two matters before the next drop-off schedule is drawn up. RO-11 will be out of service all day Wednesday, December 9, for its annual inspection. We have no spare roll-off, so nothing can be pulled that day. Walnut Bottoms has also sent its holiday gate hours.
>
> For reference, ten cardboard pulls came in above 100 percent between December 10 and January 9 last winter. This fall, about half of our cardboard and mixed pulls have been under 60 percent.
>
> I have attached the pull log through Saturday, the current site list, the November schedule, OPS-14 and the Walnut Bottoms notice.
>
> Respectfully,  
> Vincent Bowman

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dropoff\_Schedule\_Nov2026.xlsx](inputs/Dropoff_Schedule_Nov2026.xlsx) · Excel workbook, 15 KB
- [Dropoff\_Sites\_and\_Containers.xlsx](inputs/Dropoff_Sites_and_Containers.xlsx) · Excel workbook, 9 KB
- [OPS-14\_Dropoff\_Service\_Standards.docx](inputs/OPS-14_Dropoff_Service_Standards.docx) · Word document, 37 KB
- [Walnut\_Bottoms\_MRF\_Holiday\_Hours.pdf](inputs/Walnut_Bottoms_MRF_Holiday_Hours.pdf) · PDF, 3 KB
- [pull\_log\_Oct2025\_Nov2026.csv](inputs/pull_log_Oct2025_Nov2026.csv) · CSV table, 76 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dropoff\_Schedule\_Dec2026.xlsx](output/Dropoff_Schedule_Dec2026.xlsx) · Excel workbook, 33 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Fatima,
>
> The December schedule is ready for Dispatch and the hosts. It is one workbook with the Day Sheet, the Site Calendar and the Fill Rates tab.
>
> **Result**
> - It has 94 pulls, all on weekdays, with no Saturday overtime. That is about 19 a week, against about 22 in November.
> - No cardboard or mixed pull is planned above 95 percent, and no glass load above 9.0 tons. Every container stays within those limits through the end of January 4.
> - Five of the 84 cardboard and mixed pulls are under 60 percent, compared with about half this fall. One is on December 23, one on December 24 and three on December 31. Each has its reason in the Notes.
> - 45 of the 84 fall in the 75 to 90 percent range and 25 are between 60 and 75. Weekends, closures and the hours in the truck day account for most of those.
>
> **Fill rates**
> - I used this fall's rate for each container, plus the increase in last winter's log. For cardboard that is 20 percent from December 1 and 40 percent from December 25. For mixed it is 11 and 21 percent, and for glass 7 and 21 percent.
> - Kyle has no winter history, so I used the average for each material there.
> - Buda's cardboard rate uses only the new 40-yard box. I left out its first reading of 90 percent, which does not fit the five since.
>
> **Points to watch**
> - **Margin:** if containers fill 5 percent faster than planned, none passes 100 percent. At 10 percent faster, eight pulls would arrive at 100 to 104 percent. The tightest is the yard cardboard box on December 10, the day after the inspection. It is planned at 95 percent and goes first that morning.
> - **December 31:** the last cardboard load tips at 11:50 a.m., and the Walnut Bottoms gate closes at noon.
> - **January 4 and 5:** nine containers must be pulled by the end of January 5, about 14.5 hours of truck time. The January schedule should begin with them. The Fill Rates tab shows the latest pull date for each.
>
> **For Dispatch**
> - Changing a rate or a pull date updates the expected percentages on the Day Sheet. Run times and the Site Calendar must be changed by hand.
> - The sheet shows an issue date of November 20.
>
> Malia
>
> The file is `/work/output/Dropoff_Schedule_Dec2026.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 63 minutes | 4 | 0 |
| Without it | 80 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The pull dates, times, closures and site restrictions hold up, and the schedule can stand. But two pieces of guidance could mislead Dispatch into delaying or under-forecasting a box, risking the overflows the director wants to avoid.
  - Reword the instruction to Dispatch so a second correction for a container is multiplied by the one already entered, instead of replacing it. (5 minutes)
  - Add the "No slack" warning to the other 22 pulls that would pass their fill limit if delayed one day, so unmarked pulls are not mistaken for safe ones. (15 minutes)
- **80 minutes** (counts). Routes, gate hours and closures are handled well. But the holiday rush starts too late in the forecast, so a Round Rock cardboard box would probably overflow in the first week, which the director asked to avoid.
  - Start the holiday increase at Thanksgiving, then move the early December pulls that go over the limit, starting with Round Rock cardboard, and update later dates, times and the host calendar. (60 minutes)
  - Put the "No slack" warning on every pull that would go over its limit if delayed one day, not just nine of them. (15 minutes)
  - Reword the instruction to Dispatch so a second correction is multiplied by the one already entered, not typed over it. (5 minutes)
- **80 minutes**. The schedule respects truck hours, site access and holidays, and its layout works. But it starts the holiday rush too late, so one cardboard box would likely overflow in the first week, and Dispatch's warnings are incomplete.
  - Start the holiday increase around Thanksgiving, then move the early December pulls that now run too full, Round Rock cardboard first, fixing later dates, times and the host calendar. (60 minutes)
  - Mark every pull that would go over its limit if delayed one day, not just the nine marked now, so Dispatch does not postpone the wrong one. (15 minutes)
  - Reword the instruction to Dispatch so a new correction is multiplied by the one already entered, instead of being typed over it. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The holiday increase starts December 1, but last winter's log shows faster filling from about Thanksgiving. Counted that way, Round Rock cardboard on December 4 comes to about 102% full, not 92%, and two other early pulls pass the 95% limit. *(fact or figure)*
2. The "No slack" warning is on only nine pulls. Another 22 would also go over their limit if moved one day, some to 105%. Dispatch could take an unmarked pull as safe to delay and cause an overflow. *(missing)*
3. Dispatch is told to type each new correction over the old one. The expected figure already includes the old correction, so a second one erases it and can lower the forecast for a box filling faster. The two should be multiplied. *(does not work)*

Slips that would do no harm:

1. The fill rates tab gives Friday, January 8 as the latest January pull for Elgin cardboard. Elgin's gate is locked Friday to Sunday, so the last usable day is Thursday, January 7. *(fact or figure)*

The verdict: A lean, workable schedule that respects truck hours, closures and host rules and carries every box through January 4. It starts the holiday increase a few days late, and its delay warnings and adjustment steps could mislead Dispatch.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | about the same | better | better |
| Finish | better | about the same | better |
| What it does best | Sets every pull by measured fill rate with a two-step holiday increase, while respecting truck hours, gate closures, host restrictions and the January 4 hold. | It fits 28 containers onto one truck within every gate, school, holiday and meal-break rule, with no Saturday overtime and live percent-full figures. | It schedules all 28 containers around every gate, school, holiday and inspection limit, uses no Saturday overtime, and holds each box through January 4. |
| What holds it back | The holiday increase starts a few days late, and many tight pulls carry no warning, so a few boxes could pass the limit. | The holiday increase starts December 1 rather than Thanksgiving, so a few early pulls run fuller than shown, and the "No slack" warnings are incomplete. | The holiday increase starts too late, so three early December pulls are really over the limit, and many equally tight pulls carry no warning. |
| Why this grade | All 28 containers are scheduled from real fill rates, the closures and host rules I checked are met, and percentages update when dates change. The late holiday start and missing warnings need quick fixes, but most coordinators would slip more. | The schedule is ready to issue: pulls follow fill rates, access and closure rules I checked are met, and every box holds through January 4. The early-December figures and missing warnings need a quick fix, not a redo. | Dispatch could run this schedule as issued: times, closures and host rules all check out, and the percentages recalculate. A few early December boxes may run over, and the warnings and correction instructions need tightening. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The schedule is complete and respects the truck day, closures and nearly all site rules. But early December filling is understated, and the dispatcher's correction steps and warnings could mislead, risking the overflows the director wants to avoid.
  - Start the holiday increase at Thanksgiving, not December 1, then move the early December pulls that go over 95 percent, updating run times, notes and the host calendar. (40 minutes)
  - Rewrite the dispatcher's instruction so each new correction is multiplied by the one already entered, instead of replacing it. (5 minutes)
  - Put a "No slack" warning on every pull that would pass 95 percent by the next working day, not just nine of them. (12 minutes)
  - Change the latest January pull date for Elgin's cardboard box from Friday, January 8 to Thursday, January 7, because the gate is locked on Fridays. (3 minutes)
- **63 minutes** (counts). The schedule is complete, and most dates, times and site restrictions hold up. But a few early-December boxes would probably arrive overfull, and the guidance Dispatch will rely on could mislead them. Both can be fixed in about an hour.
  - Start the holiday increase at Thanksgiving instead of December 1, then move the few early-December pulls that go over the 95% limit and update times and calendar. (40 minutes)
  - Correct the Dispatch instruction so a new correction is multiplied by the one already entered, instead of replacing it. (5 minutes)
  - Put the "No slack" warning on every pull that would pass its limit by the next working day, not just nine of them. (15 minutes)
  - Change the latest January pull date for Elgin's cardboard box from Friday, January 8 to Thursday, January 7, because the gate is locked Fridays. (3 minutes)
- **83 minutes**. The schedule is complete, well laid out and mostly sound. But a few boxes would be overfull in early December, which the director wanted to avoid, and some guidance would lead Dispatch astray. Both can be fixed before Friday's issue.
  - Start the holiday increase at Thanksgiving, then re-plan the few early December pulls that go over 95 percent, updating run times, the host calendar and later pulls. (60 minutes)
  - Rewrite the Dispatch instruction so each new correction is multiplied by the one already entered, instead of replacing it. (5 minutes)
  - Add the "No slack" warning to every pull that would pass the limit by the next working day, not just nine of them. (15 minutes)
  - Change the latest January pull date for Elgin's cardboard box to Thursday, January 7, because the gate is locked on Fridays. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Dispatch is told to type each new correction over the old one, but the expected figure already includes the old one. A second reading wipes out the first, so a fast-filling box looks slower. The new ratio should be multiplied by the existing factor. *(reasoning or advice)*
2. The holiday increase starts December 1, but last winter's log shows filling sped up from Thanksgiving. Early December pulls are understated: Round Rock cardboard on December 4 is planned at 92% but would be about 100%, over the 95% limit. *(reasoning or advice)*
3. Only nine pulls carry a "No slack" warning, yet 27 others with no warning would also pass 95% by the next working day. Pflugerville cardboard on December 4 would reach 128% by Monday. Dispatch could take a blank note as room to delay. *(missing)*
4. The latest January pull date for Elgin's cardboard box is given as Friday, January 8, when that site's gate is locked. The real deadline is Thursday, January 7; waiting until Monday would leave the box overflowing. *(fact or figure)*

The verdict: A strong, workable schedule: 94 pulls that respect truck hours, closures and site access, with sound fill rates. Its weak spots are a holiday increase that starts too late, a Dispatch correction step that can hide overflows, patchy warnings and one unusable January deadline.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It fits 94 pulls for 28 containers around the truck inspection, host restrictions and holiday gate hours, using fill rates built from the log. | It fits 94 pulls for 28 containers around gate hours, host limits, the inspection and holidays, with live expected-fill figures and no Saturday overtime. | All 94 pulls fit the truck day, gate hours and host restrictions, with live fill percentages and every container planned to hold through January 4. |
| What holds it back | Dispatch is told to overwrite earlier corrections, and many tight pulls carry no warning, so later adjustments could let a fast-filling box overflow. | The holiday increase starts after Thanksgiving week, so early December boxes run fuller than shown, and the warnings miss many pulls that cannot slip. | The holiday increase starts after Thanksgiving's real surge, and Dispatch's correction instruction overwrites earlier corrections, so some boxes could fill sooner than shown. |
| Why this grade | The schedule is workable as issued, respects the site and truck rules I checked, and sharply cuts half-empty trips. The faulty correction step, missing warnings and slightly late holiday increase need fixing, but most professionals would leave bigger gaps. | The schedule is complete, workable and follows the service rules, so it could be issued. Early December fill is understated, and the correction instructions and delay warnings need fixing, but these are repairs rather than a redo. | The schedule is workable, complete and respects nearly every truck, gate and host limit. Early December fill levels run somewhat low, and one Dispatch instruction and some warnings need fixing, but the core plan can be used. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 28 fall fill rates from the pull log: they match to within about 0.1 point per day. Leaving out Buda's first 40-yard reading is sound.
- Rebuilt the holiday increase by week from last winter's log: cardboard about 1.15-1.21 in December and 1.40 after Christmas, mixed about 1.1 then 1.2. The factors used are supported.
- Recalculated expected % full for all 94 pulls day by day: all match. None is above 95%, and no glass load is above 75% (9.0 tons).
- Checked the hold through the end of January 4 for all 28 containers: all are within limits. The tightest are EAS-M1 at 94.95% and BEE-G1 at 74.4% (limit 75%).
- Checked every run's drive time, trip time, site name, stream, body size and weekday against the site list: no errors.
- Checked truck-day start and finish, meal breaks, Christmas Eve noon, December 31 gate, December 9 inspection and closures: no breaches.
- Checked host restrictions (Elgin Mon-Thu, Bee Cave no Wednesday or December 24, Dripping Springs Wednesday noon, Lago Vista 8:00, Round Rock 7:30, Buda school windows, Kyle closures): no breaches.
- Compared the Site Calendar with the Day Sheet for all 28 rows, and the last November pull dates with the November schedule: all agree.
- Checked the message's counts: 94 pulls, 84 cardboard and mixed, eight at 100-104% if filling runs 10% faster, nine due by January 5, 14.5 hours. They hold, allowing for rounding at 60% and 90%.
- Changed Dispatch Adjust values and recalculated: percentages, glass tons and January 4 figures update. The written instructions for a second adjustment give a wrong rate.

Inspector 2:

- Fall fill rates: recomputed all 28 from the pull log over the stated dates; all match.
- Holiday increase: last winter's log against normal rates gives about 1.15-1.22 for OCC in most of December and 1.40 after Christmas, mixed about 1.11 and 1.21; the sheet's multipliers hold up.
- Expected % Full: recomputed independently for all 94 pulls from the November schedule's last pulls; all match, highest 94.6% for OCC/mixed and 8.55 tons for glass.
- End of January 4: all 28 containers stay within limits; nine are due by January 5, at 870 minutes (14.5 hours), as the message says.
- Run times: drive-out, yard-to-yard, run order, meal breaks, 4:00 p.m. finish and noon finishes on Dec 24 and 31 all agree with the site list and OPS-14.
- Host and closure rules: Elgin Mon-Thu, Bee Cave no Wednesday or Dec 24, Dripping Springs Wednesday noon, Lago Vista 8:00, Round Rock 7:30, Buda school hours and Dec 9 inspection are all respected on the Day Sheet.
- Site Calendar: every X and every pull count matches the Day Sheet.
- Message margin claims: at 5% faster none reaches 100%; at 10% faster eight pulls reach 100-104%; both confirmed.
- 'No slack' notes: projected every OCC/mixed pull to the next weekday; 37 would pass 95% but only 9 carry the note.
- Dispatch Adjust: changed the factor and recalculated in LibreOffice; percentages follow, but the written steps fail on a second adjustment.
- January 'Pull No Later Than' dates: checked against host access; ELG-C1 falls on a day the gate is locked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Base fill rates, from the fall 2026 log (sum of percent full divided by sum of days between pulls): fastest are cardboard at EAS about 13%/day, RRK about 12 and PFL about 11.4, then EAS mixed about 11 and PFL mixed about 10; slowest OCC/mixed are DVL-C1 about 5.1, LAG-M1 about 5.1 and ELG-M1 about 5.4. Glass runs about 2.1 to 3.2%/day. Small differences from rounding and date window are fine.
   - The work **agrees**
2. BUD-C1 must be rated only on pulls after the 10/05/2026 change from 30 to 40 yd: about 9.4%/day of a 40-yd box. KYL opened 08/03/2026 and has no last-winter history, so it takes the stream-wide holiday increase.
   - The work **agrees**
3. Holiday increase, from last winter's log against October to November 2025: cardboard about +20% from Thanksgiving to Christmas Eve and about +40% from Christmas to about January 9; mixed about +10% then about +20%; glass about +5 to 10% then about +10 to 20% (few pulls, so less certain).
   - The work **differs, and the work is wrong**: Percentages match, but the work starts the increase December 1; last winter's log fits a Thanksgiving start better.
4. Glass is limited by weight, not space: 9.0 tons at 800 lb/yd is 22.5 yd, so a 30-yd glass box is planned at no more than 75% full, about every 20 to 31 days depending on site.
   - The work **agrees**
5. Longest safe gap at the 95% ceiling: EAS, PFL and RRK cardboard about 6 days before Christmas and 5 after, so weekly service is not enough; DVL-C1 about 15 days and ELG-C1, MAN-M1, BEE-M1 and DVL-M1 about 12 to 13 days before Christmas, so weekly service is wasteful.
   - The work **agrees**
6. No pulls on Wed Dec 9 (truck inspection), Fri Dec 25, Fri Jan 1 or Sundays. No OCC or mixed on Sat Dec 26 (MRF closed). All loads tipped by noon Dec 24; OCC and mixed tipped by noon Dec 31, when only glass may run later. ELG Mon-Thu only and not Dec 24; KYL not weekends or Dec 24; BEE not Wednesdays or Dec 24; DRP not Saturdays and off the lot by noon Wednesdays; BUD outside 7:10-8:10 and 2:30-3:30 on school days through Dec 18; LAG on site from 8:00; RRK from 7:30, so neither can be the first 6:45 run.
   - The work **agrees**
7. A compliant schedule exists with no Saturday runs. A worked optimum has 95 pulls and about 9,145 truck minutes, with average OCC/mixed load about 78% and every pull at or under 95% (glass 75%). Roughly 92 to 110 pulls is reasonable depending on rates and margin. Each weekday holds at most 525 run minutes, and noon-close days 315.
   - The work **agrees**
8. Carry-over: all 28 containers must stay at or under the limit through the end of Jan 4. EAS, PFL and RRK cardboard therefore need a late pull on Dec 31 or Jan 2, even if light (a Dec 30 pull reaches about 96% or more by then). First pulls are counted from the last November pull; for example EAS-C1, last pulled Nov 25, is due by Dec 1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
