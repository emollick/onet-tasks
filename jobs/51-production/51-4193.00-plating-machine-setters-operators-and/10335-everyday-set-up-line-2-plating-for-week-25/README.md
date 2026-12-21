# Set up Line 2 plating for week 25

[All jobs](../../../README.md) › [Production](../../README.md) › [Plating Machine Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 10335

> **O\*NET task:** Read production schedules to determine setups of equipment and machines.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a four-day plating schedule and work out the run order, machine settings and racks for every tin and silver job on one line. |
|:---|:---|
| Employer (invented) | Onion Creek Power Products, Inc., Austin, TX |
| To hand over | Excel workbook with run order, setup cards and staging list |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 6) |
| Left for a person after the AI | **25 minutes**, so 92.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Ruiz <rruiz@onioncreekpower.com>  
> **To:** Darnell Torres <dtorres@onioncreekpower.com>  
> **Cc:** Kai Alvarez <kalvarez@onioncreekpower.com>  
> **Date:** Friday, June 12, 2026, 8:05 AM  
> **Subject:** Line 2 setups for next week
>
> Good morning Darnell,
>
> Thank you for getting that last silver job out yesterday. Assembly noticed, and so did I.
>
> Kenneth released the week 25 schedule this morning. Could you work up the Line 2 setups for Monday through Thursday? We're closed Friday for Juneteenth, so it's a four-day week, and everything released for Line 2 needs to make its plate-by date. Zinc is covered, so you can skip the Line 1 jobs.
>
> I'd like one Excel workbook with the usual three pieces from section 8 of the setup standard:
>
> 1. The run order, load by load, with launch times for each day
> 2. A setup card for each work order
> 3. The staging list for Kai, with racks to pull and parts to mask by day
>
> Please set it up to print cleanly on letter paper. The run order gets posted at the hoist panel and the cards ride with the jobs, so whoever is on the line should be able to set up straight from the page.
>
> Two things from Adam's tank status sheet to plan around: the tin rectifier is still down to one module all week, and silver is out on Wednesday for treatment.
>
> Everything is attached: the schedule, the item master with bar dimensions, the setup standard, Kai's rack list, the tank status and the two mask sketches. The item master still doesn't carry plating area, so you'll need to figure that from the dimensions.
>
> If you can get it to me by 2:00 today, Kai will have time to pull Monday's racks before he heads home.
>
> Thanks so much, Darnell. I really appreciate the care you put into these.
>
> Ruth
>
> Ruth Ruiz  
> Plating Supervisor  
> Onion Creek Power Products, Inc., Austin, TX

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Item\_Master\_Bus\_Parts.csv](inputs/Item_Master_Bus_Parts.csv) · CSV table, 3 KB
- [Line2\_Rack\_List.xlsx](inputs/Line2_Rack_List.xlsx) · Excel workbook, 6 KB
- [Line2\_Tank\_Status\_2026-06-12.docx](inputs/Line2_Tank_Status_2026-06-12.docx) · Word document, 37 KB
- [Mask\_Sketches\_MS-0412\_MS-0427.pdf](inputs/Mask_Sketches_MS-0412_MS-0427.pdf) · PDF, 6 KB
- [PL-STD-02\_RevG\_Line2\_Setup\_Standard.pdf](inputs/PL-STD-02_RevG_Line2_Setup_Standard.pdf) · PDF, 7 KB
- [Plating\_Schedule\_Wk25.xlsx](inputs/Plating_Schedule_Wk25.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Line2\_Setups\_Wk25.xlsx](output/Line2_Setups_Wk25.xlsx) · Excel workbook, 107 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ruth,
>
> The Line 2 setups for Monday through Thursday are ready in one workbook: the run order, 13 setup cards and Kai's staging list. All 13 released work orders make their plate-by dates, in 61 loads. Kai can pull Monday's racks now from the Friday block at the top of his list.
>
> | Day | Runs | Last launch |
> |---|---|---|
> | Mon | Tin: 118402, 118409, 118377, 118415 | 1:15 PM |
> | Tue | Silver: 118411, 118406, 118398 | 10:12 AM |
> | Wed | Aluminum: 118389, 118424. Change at 11:00, then tin: 118430 (3 of 4 loads) | 1:15 PM |
> | Thu | Tin: last load of 118430, then 118421. Change at 9:27, then silver: 118433, 118427 | 1:30 PM |
>
> **Your call by noon Monday: Thursday has no slack.** The last silver load launches right at the 1:30 limit, and we're closed Friday. I tested the other sequences. This is the only one that follows the standard with just two program changes during shifts.
> - **The alternative:** one more change moves Thursday's last launch up to 12:12. We would run six loads of 118421 Tuesday from 11:29 and its last two first thing Wednesday. All of 118430 would then run Thursday.
> - **My recommendation:** I'd take that trade. Monday's run is the same either way, but Tuesday through Thursday would need to be reissued. Kai would also pull 16 S-10 racks Monday.
>
> **Watch these**
> - **118406:** All 60 pieces arrive Monday and must be masked by end of shift. They can only run Tuesday, because they're due that day and silver is out Wednesday.
> - **118419:** It's on hold for ECN 2607 (rev C print coming), so I left it out. It's still on the schedule with a Wednesday plate-by date, so Kenneth may want to move it.
> - **Racks with no spares:** A-H8 on Wednesday, and S-10 and VF-3 on Thursday. Tuesday's V-6 racks are mostly Monday's set coming back off the line.
>
> **What I assumed**
> - Tin is figured on 750 A all week, so 675 A is the most any load can draw.
> - Kai masks 118433 on Tuesday when it arrives, with Wednesday as backup.
>
> I added a fourth sheet, Load Math, showing the plating areas, load limits and plate times in case you want to check them. The run order prints one page per day and the cards one page each. I checked the pages in LibreOffice, not Excel, so please look at print preview before you post them.
>
> The workbook is `output/Line2_Setups_Wk25.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Loads, electrical settings, plating times, launch times and rack counts agree with the shop's standard, and every job makes its date. The cropped sketch still shows every masking dimension, and the bar length is on the same card.
- **Nothing** (counts). Every job makes its date, and the machine settings, load sizes, launch times and rack counts follow the shop's rules. One sketch lost its overall length, but that length is printed on the same card and isn't needed for masking.
- **Nothing**. Every load size, current setting, plating time, launch time and rack count checks out, and all jobs make their dates. One sketch lost its overall length, but that length is printed on the same card.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the setup card for work order 118433, the masking sketch is cropped at the top, so the 42.00 in overall length is missing. The length is still in the card's quantity line, and all the masking dimensions show. *(layout or craft)*

The verdict: The run order, setup cards and staging list are complete, correctly calculated and ready to use: every job meets its date within the tank, rectifier and rack limits. The only flaw is one masking sketch cropped so its overall length is missing, which does no harm.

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
| What it does best | Every load's pieces, amps, minutes and launch time follow the shop standard, and all thirteen released jobs make their plate-by dates. | All 61 loads have correct amps, minutes and launch times, and every released job makes its plate-by date around the silver outage and weak tin rectifier. | It fits all 61 loads into four days with correct amps and times, working around the weak tin rectifier and Wednesday's silver shutdown. |
| What holds it back | The masking sketch on one card is cropped, losing the overall length, though that figure appears elsewhere on the same card. | The masking sketch on card 118433 is cropped at the top, losing the overall length, though that length is printed elsewhere on the card. | One masking sketch is cropped so its overall length is missing, though that length is printed elsewhere on the card. |
| Why this grade | The schedule handles the weak rectifier, the silver shutdown, the held job and the masking deadlines correctly. Pages print cleanly and an operator could set up straight from them. The only flaw is a harmless cropped sketch. | The schedule works, the settings follow the plant standard, and the held job is left out. Each card prints on one page an operator can set up from. The only flaw is a slightly cropped sketch. | Every job makes its due date, the settings follow the shop standard, and each page prints ready to use at the line. Most experienced setters would slip on at least one load limit, rack count or launch time. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The schedule, setup cards and rack list follow the shop's rules, meet every due date and print cleanly. The message's optional backup plan isn't the best one available, but the issued plan works without it.
- **Nothing** (the middle answer). The posted schedule meets every due date and follows the shop's rules; loads, currents, times, racks and masking check out. The weaker fallback suggestion is only an option in the message and doesn't affect the sheets.
- **Nothing**. The run order, cards and staging list follow the shop standard, meet every due date and print cleanly. The tight Thursday is flagged. The suggested fallback isn't the best available, but it is optional and would still work.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Work out the schedule with the aluminum order started after Tuesday's silver, check racks and due dates, then rewrite the message's alternative and recommendation around its 10:54 Thursday finish.
- **25 minutes** (counts). Re-time the week with aluminum order 118389 following Tuesday's silver, check racks and parts allow it, then rewrite the message's alternative and recommendation: 10:54 Thursday finish, four changes.
- **25 minutes**. Work out launch times and racks for running aluminum order 118389 after Tuesday's silver, then rewrite the message's alternative and recommendation around that plan: Thursday 10:54 finish, four changes.

### Confirmed mistakes

Mistakes that matter:

1. The message recommends a fallback schedule ending Thursday at 12:12 PM with five program changes. Running aluminum order 118389 after Tuesday's silver instead would end Thursday at 10:54 AM with only four changes, so the supervisor is steered to the weaker option. *(reasoning or advice)*

The verdict: The run order, setup cards and staging list are accurate, meet every due date and print cleanly, so the line can set up from them. The one weakness is the message's suggested fallback for the tight Thursday, which overlooks a better sequence.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The posted schedule and all 13 setup cards have correct amps, times, racks and masking, and every released order makes its date. | Every load has correct pieces, amps, minutes and launch time, on clean one-page cards an operator can set up from directly. | The posted run order, cards and staging list are correct and meet every plate-by date with only two program changes during shifts. |
| What holds it back | The message recommends a fallback schedule that finishes later and needs more program changes than another option it overlooked. | The message recommends a fallback schedule that finishes later and needs more program changes than another available option. | The message recommends a fallback schedule that finishes later and needs more program changes than another workable option. |
| Why this grade | The run order, cards and rack list are correct, print cleanly and can go straight to the line. The only real flaw is a second-best optional backup plan in the message; the delivered schedule still works. | The posted schedule, setup cards and staging list follow the shop standard, meet every due date and handle the hold, weak rectifier and silver outage. The only real fault is a second-best optional fallback in the message. | The load sizes, amps, plating times and rack counts I checked follow the shop standard, and pages print ready to use. The weak fallback advice is optional and leaves the delivered plan sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Order selection: the 13 released L2 work orders are all planned at their open quantities (118377 at 72). 118419 is correctly held out for ECN 2607 and the L1 jobs are left out.
- Plated area for all 13 parts, recalculated from bar dimensions, with bare zones only for MS-0412 and MS-0427: all match (for example 0.578 and 1.486 sq ft on the masked parts).
- Load limits (rack positions, 400 lb, 90% of strike and plate amps with R-14 at 750 A) and rack amp ratings: max pieces, load counts and even splits are all correct, 61 loads in total.
- Plate times at 92% tin and 97% silver efficiency come to 13.0, 14.5, 21.5, 10.0, 24.0 and 27.0 min. Pitches come to 21, 23, 30, 18, 32 and 35 min. All match.
- Strike and plate amp settings for every load, rounded to the nearest 5 A: all match.
- Launch times re-run for each day, including the 45 min program changes: last launches are 1:15, 10:12, 1:15 and 1:30, all within the limit.
- Arrival dates, plate-by dates, the Wednesday silver outage and the mask-the-day-before rule: all met.
- Other sequences tried: none meets every date with two in-shift changes while keeping work orders together. Running silver first on Thursday ends at 1:44.
- The alternative in the message checks out: Tuesday starts tin at 11:29 and ends at 1:14, Wednesday ends at 12:27, and Thursday's last launch is 12:12.
- Rack choice, racks per load, piece spread and bottom shield position (B only for the 14 in stab and the 16.25 in angle): correct on every card.
- Staging counts checked against the four-load rule, shared V-6 set and ready counts: correct, including the no-spare warnings.
- Program sequences, bath temperatures, strike times, finishes, revs and mask notes compared with the standard, item master and sketches: match.
- Formulas traced: the run order and cards read from Load Math and the stored values agree.
- Printed to PDF in LibreOffice: 19 letter pages, one per day, one per card, plus the staging list and Load Math. Nothing is cut off or overlapping, and the mask pictures match the sketches.

Inspector 2:

- Worked out area, load limits, loads, piece splits, strike and plate amps, plate minutes and pitch for all 13 released Line 2 work orders from the item master, rack list, standard and tank status; every figure matches the workbook
- Checked masked areas for 118406 and 118433 against MS-0412 and MS-0427 (bare ends only); both match
- Checked 90% rectifier limits (tin on 750 A), 400 lb per bar and rack amp ratings; no load goes over
- Stepped through all 61 launch times, including the 45 minute in-shift changes on Wednesday and Thursday; all are right and none is after 1:30 PM
- Checked arrival dates, plate-by dates, the silver outage Wednesday and the mask-the-day-before rule; all are met, and held WO 118419 is correctly left out
- Searched all job orders, keeping each work order together: the handed-in sequence is the only one with two or fewer in-shift changes, as the message says
- Recalculated the alternative plan in the message (six loads of 118421 from 11:29 Tuesday, last Thursday launch 12:12); it is right
- Checked racks, racks per load, bottom shield position, bath temperatures, programs, revs, finishes and quantities on all 13 cards; no errors
- Checked staging counts against ready racks and the four-load and shared-set rules; no errors
- Rendered the workbook in LibreOffice: 19 letter pages, one per run day and one per card, with nothing cut off and the mask sketches readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: 13 released Line 2 work orders, 61 loads in total. WO 118419 is on hold (ECN 2607) and the six L1 zinc jobs are out. WO 118377 is planned at 72 pieces open, not 96 ordered.
   - The work **agrees**
2. Plate minutes (thickness x distribution factor x Ah / latest efficiency 92% tin, 97% silver / ASF x 60, up to next half minute): T3 flat 13.0; T3 formed 14.5; T5 and TA5 flat 21.5; S2 flat 10.0; S5 flat 24.0; S5 formed 27.0. Launch pitch: 21, 23, 30, 18, 32 and 35 minutes.
   - The work **agrees**
3. Area per piece in sq ft: 118377 3.012; 118389 5.490; 118398 0.444; 118402 5.681; 118406 0.578 (two 6 in bare ends only); 118409 1.814; 118411 4.264; 118415 1.635; 118421 0.507; 118424 1.816; 118427 0.777; 118430 5.278; 118433 1.486 (two 8 in bare ends only).
   - The work **agrees**
4. Loads for tin on copper, R-14 capped at 675 A (90% of 750): 118402 on H-8, max 7, loads 7/7/7/7/6/6 at 595 and 510 A; 118377 on V-4W, max 14, 6 x 12 at 540 A; 118415 on V-6, 5 x 24 at 590 A; 118409 on VF-3, 3 x 12 at 325 A; 118421 on S-10, 8 x 40 at 305 A; 118430 on H-8, max 7 by the 400 lb limit, loads 6/6/5/5 at 475 and 395 A.
   - The work **agrees**
5. Loads for silver (plate A / strike A): 118398 on V-6, 4 x 24 at 105/160; 118406 on V-6, 3 x 20 at 115/175; 118411 on H-8, 4 x 8 at 340/510; 118427 on VF-3, 4 x 12 at 95/140; 118433 on V-4W, max 9 by the 400 lb limit, loads 8/8/7/7 at 120/180 and 105/155.
   - The work **agrees**
6. Loads for aluminum, limited by the bronze strike (R-10, 900 A at 25 ASF): 118389 on A-H8, max 6, 6 x 6 at 495 A tin and 825 A strike; 118424 on A-V6, max 19, 4 x 16 at 435 A tin and 725 A strike.
   - The work **agrees**
7. A feasible run with the fewest program changes (4, one of them overnight): Mon P21 118402, 118377, 118415, 118409 (20 loads, last launch 1:13 PM); Tue P22 118398, 118406, 118411, then P23 118389 from 11:29 AM with its sixth load Wed 6:30 AM; Wed P23 118424, then P21 118430 and 118421 from 9:45 AM, last two loads Thu; Thu P22 118433 and 118427 from 7:57 AM, last launch 10:54 AM. Other orders are fine if they meet every plate-by and arrival date, run no silver Wednesday and launch nothing after 1:30 PM.
   - The work **differs, and the work is right**: Different order, also four changes; meets every plate-by, arrival, no-silver-Wednesday and 1:30 PM limit.
8. Staging: mask 118406 on Monday for Tuesday; mask 118433 Tuesday or Wednesday for Thursday. Monday racks, pulled Friday: 4 H-8, 12 V-4W, 16 V-6, 12 VF-3. Tuesday: 16 V-6 shared, 4 H-8, 4 A-H8. Wednesday: 12 A-V6, 4 H-8, 16 S-10. Thursday: 8 V-4W, 16 VF-3. Bottom shield position B only for 118398 and 118427.
   - The work **differs, and the work is right**: Same counts, masking and shields; A-H8 racks fall on Wednesday because its run order puts aluminum there.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
