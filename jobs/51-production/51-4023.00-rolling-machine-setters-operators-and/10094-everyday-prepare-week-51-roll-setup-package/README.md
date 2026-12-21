# Prepare week 51 roll setup package

[All jobs](../../../README.md) › [Production](../../README.md) › [Rolling Machine Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 10094

> **O\*NET task:** Read rolling orders, blueprints, and mill schedules to determine setup specifications, work sequences, product dimensions, and installation procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn ten rolling orders and their tank drawings into a blank cutting list, a timed weekly run order and a machine setup card for each order. |
|:---|:---|
| Employer (invented) | Islais Tank & Vessel Works, San Francisco, CA |
| To hand over | Excel workbook with blank list, run order and ten setup cards |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7.5, 7.5, 8) |
| Left for a person after the AI | **3 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 2 minutes, 3 minutes, 3 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Fri 12/11/26**
>
> Hiroshi,
>
> I'm out from tonight, back January 4. Week 51 on the rolls is yours to lay out. Ten orders, RO-4471 to 4480, three jobs: the two fermenters for Precita Valley, their CIP carts and vent stack, and the Hotel Alvarado hot water tank.
>
> I need one Excel workbook, on our forms, done before you go home today:
>
> 1. **Blank list** for Katherine in cutting. She starts cutting Saturday and works straight off it, so sizes, stock tags and grain all have to be on there.
> 2. **Run order** for the week, with start and finish times. Linh is operating, Pedro's helping. Use the times in the book. Hit every need date on Christina's schedule and don't do more clean-downs than you have to.
> 3. **Setup cards**, one per rolling order, one tab each. Fill in the whole card, including the install and rolling steps. Linh sets up from the card, not the drawing.
>
> Copy the card tab in the forms file for each RO. Name the file `Wk51_Roll_Package.xlsx`. All of it gets printed and clipped to the machines, so keep each card to one page.
>
> What you've got:
>
> - `Rolling_Orders_4471-4480.pdf`
> - `Drawings_2614_2618_2621.pdf`, six sheets
> - `Roll_Shop_Schedule_Wk51.xlsx`
> - `Roll_Shop_Setup_Book_iss9.pdf`, for settings, allowances and times
> - `stock_on_hand_2026-12-11.csv`
> - `Roll_Setup_Forms.xlsx`, blanks
>
> The #4 sheet for the cladding isn't here until Wednesday. Put the PO number down for the tag and leave the mic reading for Linh to fill in when it lands. Everything else is on the racks.
>
> Watch the faces on the fermenter parts. The shell and the cladding don't go in the same way up.
>
> Raul

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Drawings\_2614\_2618\_2621.pdf](inputs/Drawings_2614_2618_2621.pdf) · PDF, 28 KB
- [Roll\_Setup\_Forms.xlsx](inputs/Roll_Setup_Forms.xlsx) · Excel workbook, 9 KB
- [Roll\_Shop\_Schedule\_Wk51.xlsx](inputs/Roll_Shop_Schedule_Wk51.xlsx) · Excel workbook, 7 KB
- [Roll\_Shop\_Setup\_Book\_iss9.pdf](inputs/Roll_Shop_Setup_Book_iss9.pdf) · PDF, 13 KB
- [Rolling\_Orders\_4471-4480.pdf](inputs/Rolling_Orders_4471-4480.pdf) · PDF, 11 KB
- [stock\_on\_hand\_2026-12-11.csv](inputs/stock_on_hand_2026-12-11.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Wk51\_Roll\_Package.xlsx](output/Wk51_Roll_Package.xlsx) · Excel workbook, 44 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Raul,
>
> The week 51 package is done: the blank list, the run order and ten setup cards, each tab set to print on one letter page. Every order makes its need date with one clean-down and no overtime.
>
> | Day | Order of work |
> |---|---|
> | Mon | 4471 shells, 4473 manway necks, 4472 cones |
> | Tue | 4479 angle rings, 4475 CIP shells, then 4477 hot water tank courses at 12:30 |
> | Wed | 4480 flat bar rings, 4476 vent stack, 4478 wear plates at 10:30 when No. 1 is back, clean-down 12:30 to 2:00 |
> | Thu | 4474 cladding, 9:00 to 11:45 |
> | Fri | Open. If the #4 sheet is late, 6:30 to 9:15 still makes 10:00 |
>
> **Watch these**
> - **RO-4477 is the tight one.** The blanks are due at noon Tuesday, and it finishes at 2:45 with 15 minutes to spare. No. 1 is down Wednesday morning. If one course is left over, it can roll Wednesday 10:30 to 11:15. If neither gets done Tuesday, it misses Wednesday noon.
> - **Katherine can't cut everything Saturday.** The 5/16 plate (T-1177) is on hold until UT clears Monday, and the cladding waits for the sheet. The cones are down for plasma Monday, per Christina's schedule.
> - **Faces:** the shell and cone go film side up. The cladding goes #4 and film side down. The tank courses go heat number down.
>
> **My calls, please check**
> - The stock list gives no grain direction for T-1177. I ran it with the 144 and told Katherine to stop if the mill mark reads the other way.
> - The drawing gives no seam offset limit for the manway neck. I put 1/32, same as the shell.
> - Four finals fall between lines in the book, so I worked them out in proportion:
>
> | RO | Final setting |
> |---|---|
> | 4473 | 5.08 |
> | 4474 | 3.94 |
> | 4476 | 1.68 |
> | 4477 | 3.12 |
>
> **Left blank:** the mic reading and heat number on RO-4474 are for Linh, and "Checked" is open on every card.
>
> No. 3 ends the week with carbon on it, so it needs a clean-down before its next stainless job.
>
> The file is `output/Wk51_Roll_Package.xlsx`.
>
> Hiroshi

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 minutes | 1 | 0 |
| Without it | 3 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Sizes, machine settings, faces and timings agree with the shop's book and drawings, and every need date is met with one clean-down. Two cards drop a leading zero from a heat number, but the stock tag identifies the steel correctly.
- **Nothing** (the middle answer). Sizes, machine settings, faces and timings match the shop's book and drawings, and every deadline is met. Two cards drop a leading zero from a steel batch number, but the correct stock tag beside it identifies the sheet.
- **3 minutes**. Sizes, machine settings, sheet faces and the week's timing all agree with the shop's book, drawings and schedule. Only the steel's identity number is wrong, on two cards, and that number must match the metal exactly.
  - Correct the steel's heat number from H4418 to 0H4418 on the setup cards for the fermenter shells and cones, then reprint those two cards. (3 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. Change the steel's heat number from H4418 to 0H4418 in the stock tag box on setup cards RO-4471 and RO-4472, checking it against the stock list.
- **3 minutes** (counts). Correct the heat number to 0H4418 in the stock tag box on the RO-4471 and RO-4472 cards, check it against the stock list, and reprint both cards.
- **3 minutes**. On the RO-4471 and RO-4472 setup cards, correct the heat number in the stock tag box from H4418 to 0H4418, matching the stock list, then save and reprint both.

**Confirmed mistakes**

Mistakes that matter:

1. The setup cards for the fermenter shells and cones (RO-4471 and RO-4472) give the steel's heat number as H4418. The stock list says 0H4418. The dropped zero could stop the operator or put a wrong number in the material record. *(fact or figure)*

The verdict: A sound, usable package: blank sizes, machine settings, face directions and a run order that meets every date with one clean-down all check out. The one fault is a heat number missing its leading zero on the two fermenter cards.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Blank sizes, roll settings and the one-clean-down schedule I checked all match the setup book, and each card warns the operator about the right face. | Every blank size, machine setting and start time I checked follows the shop book, with one clean-down and every need date met. | Blank sizes, roll settings and the week's sequence all follow the shop's book, meeting every need date with only one clean-down. |
| What holds it back | The shell and cone cards drop the leading zero from the steel heat number, so that traceability entry needs correcting by hand. | The heat number on the fermenter shell and cone cards drops its leading zero, so it does not match the stock list. | The shell and cone cards give the steel heat number as H4418 when the stock list says 0H4418, which could confuse the material record. |
| Why this grade | Cutting and rolling could work straight from it: sizes and settings check out, every deadline is met with one clean-down, and fallbacks are planned. The heat number slip is a quick fix because the stock tags are right. | Cutting and the operator can work straight from it: sizes, settings, faces and timings are right, with useful fallback plans. The mistyped heat number on two cards needs a quick pen correction but spoils no parts. | Cutting and the operator could work straight from it. Sizes, settings, face directions and timing check out, with useful fallback plans. The dropped zero on two cards is a quick pen fix because the stock tags are right. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Sizes, machine settings, faces and timings match the shop's book, drawings and schedule. Two cards drop a leading zero from a heat number, but the stock tags are right, so nobody would cut or roll differently.
- **Nothing** (the middle answer). Blank sizes, machine settings, faces and schedule all agree with the drawings, setup book and need dates. The dropped leading zero in one heat number changes nothing on the floor, because the stock tags that identify the steel are right.
- **Nothing**. Sizes, machine settings, faces and times agree with the shop's book and drawings, and every date is met. Two cards drop a leading zero from a heat number, but the correct stock tag beside it identifies the steel.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **2 minutes**. Change the heat number from H4418 to 0H4418 in the stock tag box on the RO-4471 and RO-4472 setup cards, checking it against the stock list.
- **3 minutes** (counts). Change the heat number from H4418 to 0H4418 in the stock tag box on both cards, RO-4471 and RO-4472, check it against the stock list, and reprint them.
- **3 minutes**. Change the heat number from H4418 to 0H4418 in cell F7 of the RO-4471 and RO-4472 setup cards, check it against the stock list, and reprint both cards.

### Confirmed mistakes

Mistakes that matter:

1. The setup cards for the fermenter shells and cones (RO-4471 and RO-4472) give the steel's heat number as H4418. The stock list says 0H4418, so the number will not match the material or its traceability records. *(fact or figure)*

The verdict: A complete, printable package: blank sizes, machine settings and faces are right, and the week meets every need date with one clean-down. The one error is a dropped leading zero in the steel heat number on the fermenter shell and cone cards.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Blank sizes, machine settings and the one-clean-down schedule all check out against the setup book, with correct face-up instructions on every card. | Every blank size and roll setting I checked is right, and the week meets every need date with only one clean-down. | Blank sizes, roll settings and face directions check out against the setup book, and the week runs with one clean-down and every need date met. |
| What holds it back | The fermenter shell and cone cards give the steel heat number as H4418 instead of 0H4418, which must be corrected for traceability. | The fermenter shell and cone cards drop the leading zero from heat number 0H4418, so the steel will not match its records. | The fermenter shell and cone cards drop the leading zero from heat number 0H4418, so they will not match the material records until corrected. |
| Why this grade | Cutting and the operator could work straight from it: sizes, settings and times are right and every due date is met. One dropped digit in a heat number needs a pen correction; the stock tags are right. | The cutter and operator could work straight from it. Sizes, settings, faces and timing hold up, and risks are flagged with fallbacks. The wrong heat number on two cards matters, but the stock tags are right and it is a quick fix. | The cutter and operator could work straight from these sheets. Sizes, settings and schedule are right and the traps were caught. One mistyped heat number on two cards needs a quick fix, but the stock tags are correct. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all ten blank lengths and the cone (outer R 60.141, inner R 20.141, 180 deg) from drawing sizes and book thicknesses: all match, including the 1 in. cladding lap and the 10 in. ring ends
- Recalculated all blank weights at .290 and .2836 lb/cu in.: all match, and the piece-time brackets follow from them
- Checked stock tags, heats, mic readings, sheet sizes, quantity available and grain against the stock list: every blank nests and the tags are right
- Interpolated every roll setting from the book tables (5.08, 3.94, 1.68, 3.12, cone 5.11/3.16, ring rams 0.85 and 1.13) and worked the pass percentages: all match
- Checked clamp pressures, No. 2 pinch gaps, cone tilt (.049 against a .060 limit), minimum IDs, prebend flats and No. 3 tooling sets against the book: all match
- Checked face-up calls (shell and cone film up, cladding #4 down, tank courses heat number down, angle leg out) against the drawings and the wrap-up rule: right
- Rebuilt the run order from the book times: no overlaps, lunch and the No. 1 downtime are respected, blanks are there before each start, and every need date is met. Hours total 21.5 plus 1.5 clean-down
- Checked clean-downs: one is the minimum, because the tank courses are due before the cladding sheet can be rolled
- Recalculated pi tape targets, chord and rise figures, template lengths and tolerances: they agree with the drawings to within normal fraction rounding
- Rendered the workbook: 12 letter pages, one per card, no cut-off or overlapping text. All card fields are filled except the ones left open on purpose
- Checked the message's claims on fallbacks, stock list gaps, the missing offset limit and the blanks left open against the files: they hold up

Inspector 2:

- Blank sizes for all 10 ROs recalculated from book section 3 (mean diameter, ring CG plus 20 in., 1 in. lap, cone R 60.141 / 20.141 at 180 deg): all match, decimals and fractions
- Blank weights recalculated at .290 and .2836 lb/cu in.: all match
- Blanks checked against stock sheet, plate, remnant and bar sizes, quantities and grain: all fit
- Final settings, step percentages and interpolations (5.08, 3.94, 1.68, 3.12) checked against book tables: all match
- Clamp pressures, pinch gaps, cone tilt (.049 in. per in.), ram travels and minimum IDs: all match the book
- Run order times recalculated from book standards, with lunch, the No. 1 outage, blank arrivals and need dates: all work, with one clean-down and 21.5 hr plus 1.5 hr
- Fallbacks for a late #4 sheet and a leftover RO-4477 course: times hold
- Faces (film up on shell and cone, #4 down on cladding, heat number down on tank courses, angle leg out with Set B): correct
- Pi tape targets, chord and rise, template lengths and drawing limits: correct
- Stock tags, heats and mic readings on the cards compared with the stock CSV: all match except the heat on RO-4471 and RO-4472
- Print setup and page images: every tab is set to one letter page, and the pages viewed were readable with nothing cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cylinder blanks, pi x (ID + T) on chart thickness: 4471 = 188.937 (188-15/16) x 70; 4473 = 55.763 (55-3/4) x 4-1/2, from 18.00 OD; 4475 = 44.228 (44-7/32) x 30; 4476 = 31.220 (31-7/32) x 48, from 10.00 OD; 4477 = 130.965 (130-31/32) x 48, from 42.00 OD.
   - The work **agrees**
2. Cone blank 4472: mean diameters 60.1406 and 20.1406, 60 deg included, so outer R 60.141, inner R 20.141, sector 180 deg, slant 40.00; about 206 lb; one per 72 x 144 sheet, tag T-1183.
   - The work **agrees**
3. Part-circle blanks: cladding half 4474 = pi x 64.5781 / 2 + 1.00 lap = 102.439 (102-7/16) x 70, qty 4; wear plate 4478 = 21.125 x 132 deg in radians = 48.669 (48-21/32) x 14, inside chord 38.37, rise 12.46.
   - The work **agrees**
4. Ring bars with 10 in. each end: 4479 = pi x (60.3125 + 2 x .592) + 20 = 213.197 (213-3/16); 4480 = pi x 44.125 + 20 = 158.623 (158-5/8). One ring per 240 in. bar.
   - The work **agrees**
5. No. 1 final settings and clamp: 4471 3.16, 700 psi; 4472 small end 5.11, large end 3.16, 275 psi, tilt .049 in./in. against .060 limit; 4473 5.08 (steps 3.30, 5.08), 250 psi; 4474 3.94, 500 psi; 4477 3.12 (steps 1.56, 2.49, 3.12), 1050 psi; 4478 3.13 (steps 2.03, 3.13), 600 psi.
   - The work **agrees**
6. Nos. 2 and 3 settings: 4475 rear roll 1.40, gap .076; 4476 rear roll 1.68, gap .060; 4479 Set B, ram .34 / .59 / .85; 4480 Set A, ram .45 / .79 / 1.13.
   - The work **agrees**
7. Face up in the roll becomes the inside: 4471 and 4472 film (2B product) side up; 4474 #4 film side down; 4477 heat number face down.
   - The work **agrees**
8. Run order: exactly one clean-down (1.5 hr) is the minimum, before 4474, confirmed by exhaustive search; many orders work. One that meets all dates: Mon 4471 6:30-8:45, 4473 8:45-10:00, 4472 10:00-2:30; Tue 4479 6:30-9:00, 4480 9:00-11:30, 4477 12:30-2:45; Wed 4475 6:30-8:00, 4476 8:00-9:15, 4478 10:30-11:45, clean No. 1 12:30-2:00; Thu 4474 9:00-12:15. Setup plus run totals 21.5 hr, 23.0 hr with the clean-down.
   - The work **differs, and the work is right**: Different valid order, one clean-down, all dates met. RO-4474 takes 2.75 hr, so 11:45 is right, not 12:15.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
