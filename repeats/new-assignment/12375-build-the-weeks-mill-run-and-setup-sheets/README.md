# Build the week's mill run and setup sheets

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 12375 of [Crushing, Grinding, and Polishing Machine Setters, Operators, and Tenders](../../../jobs/51-production/51-9021.00-crushing-grinding-and-polishing-machine/README.md)

> **O\*NET task:** Read work orders to determine production specifications and information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/51-production/51-9021.00-crushing-grinding-and-polishing-machine/12375-everyday-build-the-weekly-mill-run-sheet/README.md).

| What was asked | Read fifteen spice-milling work orders and turn them into a run list, a raw pull list and a setup sheet for each order. |
|:---|:---|
| Employer (invented) | Marbrook Manufacturing, Los Angeles Spice Plant (division of grocery chain Marbrook Markets, Inc.), Los Angeles, CA |
| To hand over | Excel workbook with run list, raw pull list and 15 mill setup sheets |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> Jordan,
>
> I'm off starting tomorrow, so week 21 (Mon 5/18 to Fri 5/22) in the mill room is yours. I got the packet together but never got to the paperwork.
>
> What I need from you is the week's run list, the raw pull list and a setup sheet for each work order, all in one Excel workbook on our MR-114 form. There are 15 WOs. Copy the Setup tab for each one and name the tab with the WO number. Leave section 6 and the "staged by" column blank, those get filled in on the floor.
>
> It's all in the folder:
>
> - WO packet from Janice, printed Wednesday
> - an email from Janice with one change after it printed (ginger)
> - settings book, with the changeovers and run rules in the back tabs
> - raw on hand from this morning. It's already net of what we're using up this week, so what you see is what you've got for Monday.
> - HM-2 screen log
> - blank MR-114
>
> Robert's on CR-1 next week, Andrea's on HM-2 and you've got CY-3, so the setup sheets go up at those mills. Guadalupe works off the pull list and needs it Friday morning so she can stage Monday's raw before she goes home. Jennifer looks at the bottom of the run list to see if she has to send a wet clean crew, so fill that line in even if it's just the one mill or none.
>
> Save it as MR-114_wk21.xlsx and drop it in the same folder. Lorraine will print from there.
>
> Nothing weird going on with the mills, they've been running good. Have a good week, I'll be thinking of you guys from a lake.
>
> Miguel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HM-2\_screen\_log.xlsx](inputs/HM-2_screen_log.xlsx) · Excel workbook, 6 KB
- [MR-110\_mill\_settings\_book\_rev14.xlsx](inputs/MR-110_mill_settings_book_rev14.xlsx) · Excel workbook, 13 KB
- [MR-114\_run\_list\_and\_setup\_BLANK.xlsx](inputs/MR-114_run_list_and_setup_BLANK.xlsx) · Excel workbook, 10 KB
- [WO\_7204426\_qty\_change.eml](inputs/WO_7204426_qty_change.eml) · email, 1 KB
- [WO\_packet\_wk21.pdf](inputs/WO_packet_wk21.pdf) · PDF, 37 KB
- [raw\_on\_hand\_2026-05-14.csv](inputs/raw_on_hand_2026-05-14.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MR-114\_wk21.xlsx](output/MR-114_wk21.xlsx) · Excel workbook, 52 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Miguel,
>
> The week 21 workbook is done on the MR-114 form: run list, pull list and 15 setup sheets. All 15 WOs make their need-by dates. The tabs are in mill and run order, so each mill's sheets print together. It prints as 17 pages.
>
> **Run order**
>
> | Mill | Order | Done |
> |---|---|---|
> | CR-1 (Robert) | organic cracked pepper, butcher grind, cracked pepper, coriander, mustard | Thu 10:15 |
> | HM-2 (Andrea) | organic cinnamon, cumin, California chile, crushed red, cinnamon, ginger | Fri 12:15 |
> | CY-3 | nutmeg, cloves, white pepper, table grind | Thu 08:15 |
>
> **Jennifer:** there is one wet clean, HM-2 on Wednesday night 5/20. The dates can't be made without it. The mill is free from 12:15 Wednesday and has to be released by 06:30 Thursday. CR-1 and CY-3 need none.
>
> **Tightest spot:** after that clean, HM-2 has only 1 hr 45 min of slack before ginger is due Friday at 14:00.
>
> **Guadalupe:** nine lines are to be staged Friday 5/15 for Monday. Two notes at the bottom of the pull list cover lots to leave alone:
> - **Black pepper:** BP-25340 is on QA hold and BP-26127 is pending micro. The three black pepper WOs still have enough released stock.
> - **Cinnamon for the bakery (7204425):** skip KC-25322 even though it's the oldest lot. Its volatile oil is 1.6% and the WO calls for 2.0% minimum.
>
> **Worth knowing**
> - **Ginger (7204426):** it's planned at 2,000 lb. The printed WO still says 1,500 and needs the change written on it.
> - **Ginger screen:** use S033-06. S033-04 has only 2.5 hours left and the run is 4.5.
> - **Cinnamon screens:** organic runs on S020-07 and the bakery order on S020-09. S020-07 doesn't have the hours left for the bakery run.
> - **Cloves:** the WO spec is 95% through #40, so I used the Fine settings, not Regular.
> - **Super sacks:** the last sack will be a light one on butcher grind (about 88 lb), table grind (about 74 lb) and mustard (about 21 lb).
>
> **Left blank:** "Prepared by", "Staged by" and section 6. I dated the run list 5/14, the day of the on-hand count. I also left out the empty Setup tab so Lorraine doesn't print a blank.
>
> The file is in `output/`, so it still has to be copied into the week 21 folder for Lorraine:
> - MR-114_wk21.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The run order, dates, raw lots, mill settings, screens and cleaning booking all check out against the plant's rules and orders. The blank "Prepared by" space changes nothing anyone does with the sheets.
- **Nothing** (counts). Run order, times, raw lots, screens, lot codes and the one wet clean agree with the plant's rules and orders. Only the preparer's name is blank, which changes nothing anyone does and can be penned on the printout.
- **Nothing**. The schedule, material lots, machine settings and cleaning booking I checked follow the plant's rules and meet the due dates. The blank "Prepared by" space changes nothing anyone does, and can be signed on the printout.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by" space at the top of the run list is empty, though the week and date beside it are filled in. It should carry Jordan's name, since only section 6 and the "staged by" column were to be left blank. *(missing)*

The verdict: The week's plan is sound: run order, dates, raw lots, mill settings, screens and the single wet clean all follow the plant's rules, and the ginger increase is included. The only flaw is that the preparer's name was left off the run list.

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
| What it does best | The run order meets every due date with only one mid-week wet clean, and the lots, screens and settings all follow the plant's rules. | The run order meets every need-by date with only one mid-week wet clean, and lots, screens, settings and times all follow the plant's rules. | Every date is met with only one mid-week wet clean, and lots, screens, settings and times all follow the plant's own rules. |
| What holds it back | The "Prepared by" box on the run list was left empty, so the form does not show who made it. | The "Prepared by" space on the run list was left empty, so the form goes out without Jordan's name. | The "Prepared by" space on the run list was left blank, so Jordan has to write the name in. |
| Why this grade | All 15 jobs are scheduled on time, with the right materials and machine settings. It avoids the traps: held lots, weak cinnamon, worn screens and the changed ginger order. Most people would slip on at least one. | All 15 jobs are scheduled on time, with the right raw lots, mill settings and late ginger change. Most people would slip somewhere in this many linked figures; here only a name is missing. | All 15 orders are scheduled on time with correct raw lots, machine settings and the late ginger change. It avoids traps many people would miss, such as weak cinnamon and worn screens. Only a name is missing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Bags, pulled lb, run time, expected output and containers recalculated for all 15 WOs from the order lb, yield, feed rate and bag weights: all match, over-runs all under 5%
- Ginger WO 7204426 is at the Rev 1 quantity of 2,000 lb on the run list, pull list and setup sheet: correct
- Schedule rebuilt against the 06:30-14:00 window with changeover times: every start and finish matches and every need-by date is met
- Changeover types checked against the matrix: all correct. Organic runs first on CR-1 and HM-2, and mustard runs last on CR-1
- Checked whether HM-2 could avoid a mid-week wet clean: no. Cassia or ginger ahead of cumin makes cumin miss Tue 14:00, so the one clean on Wed night 5/20 is right
- Lots checked for released status, oldest first, and allocation by WO start order: correct. Black pepper lots on hold or pending are skipped, and cassia KC-25322 (1.6% VO) is skipped for the bakery WO
- Pull list bags, lb, locations, staging dates and order compared with on hand and the setup sheets: all agree, and no lot is overdrawn
- HM-2 screen IDs checked against hours on and pull-at hours: S020-07, S050-05, S079-03, S312-01, S020-09 and S033-06 are all right
- Mill settings, scalper decks, sieve specs, moisture, containers and WO instructions compared with the settings book and packet: all match
- LN2 recalculated for each WO and for the week (about 9,080 lb): correct
- Finished lot codes recalculated (days 138-142, mill number, letter): all correct
- Form labels compared with the blank MR-114: unchanged. Section 6 and Staged by are left blank as asked
- Printed all 17 sheets to PDF and looked at each: one page per sheet, nothing cut off
- Run list header checked: Week and Date are filled in, Prepared by is empty

Inspector 2:

- Brute-forced every run order on the three mills against the need-by dates and changeover table: the submitted order has the fewest wet cleans (CR-1 0, HM-2 1, CY-3 0), ties for least changeover time, and runs mildest first
- Recalculated bags, lb pulled, run time, start and finish for all 15 WOs with the 06:30-14:00 window: all match and all need-by dates are met
- Checked expected output, containers to stage and the 5% over-run limit on all 15: all match, highest over-run is about 3%
- Checked all 25 pull lines for lot status, age order, location, bags available, lb and agreement with the setup sheets: all correct, including skipping KC-25322 for low volatile oil
- Checked staging dates against the working-day-before rule: all correct, with Monday's raw on Friday 5/15
- Compared CR-1, HM-2 and CY-3 settings, feed rates and scalper decks with settings book rev 14: all match
- Checked HM-2 screen choices against logged hours: all correct, including S020-09 for WO 7204425 and S033-06 for ginger
- Checked LN2 per WO and the 9,080 lb week total: correct
- Checked finished lot codes (days 138 to 142, mill number, letter): all correct
- Checked specs, pack-off, allergen, organic and WO instructions against the packet, and ginger at 2,000 lb Rev 1: all match
- Compared the workbook with the blank MR-114: labels and layout unchanged, 15 WO tabs present, section 6 and 'Staged by' blank, each sheet prints on one page
- Checked the header fields on the Run List: 'Prepared by' is empty

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run order. CR-1: 7204418 org cracked pepper, 7204421 butcher grind, 7204422 cracked pepper, 7204430 coriander, 7204433 mustard (changeovers G, G, A, A; 150 min). HM-2: 7204419 org cinnamon, 7204416 cumin, 7204417 chile, 7204428 crushed red, 7204425 cinnamon, 7204426 ginger (B, A, A, C, A). CY-3: 7204427 nutmeg, 7204429 cloves, 7204420 white pepper, 7204423 table grind (A, B, A; 180 min). Every permutation was checked against need-by dates and run rules.
   - The work **agrees**
2. Only one mid-week wet clean is needed: HM-2 on Wednesday night 5/20, between crushed red pepper and conventional cinnamon. Cumin is due Tue and chile Wed, so the cinnamon and ginger cannot all run ahead of them. CR-1 and CY-3 need none.
   - The work **agrees**
3. All need-bys are met. Start to finish, CR-1: 4418 Mon 06:30-08:30; 4421 Mon 09:00-Tue 09:30; 4422 Tue 10:00-Wed 08:00; 4430 Wed 08:45-11:45; 4433 Wed 12:30-Thu 10:15. HM-2: 4419 Mon 06:30-10:00; 4416 Mon 11:30-Tue 10:00; 4417 Tue 10:45-Wed 08:15; 4428 Wed 09:00-12:15; 4425 Thu 06:30-Fri 07:00; 4426 Fri 07:45-12:15. CY-3: 4427 Mon 06:30-10:45; 4429 Mon 11:30-Tue 06:45; 4420 Tue 08:15-12:00; 4423 Tue 12:45-Thu 08:15.
   - The work **agrees**
4. Bags to pull (order / yield, up to full bags): 4418 23; 4421 85; 4422 68; 4430 57; 4433 103; 4419 31; 4416 83; 4417 57; 4428 53; 4425 37; 4426 38; 4427 34; 4429 23; 4420 17; 4423 84. Ginger 4426 is figured on 2,000 lb from the planner's email, not the printed 1,500 lb.
   - The work **agrees**
5. Black pepper 20110 lots, oldest released first in start order, skipping BP-25340 (QA hold) and BP-26127 (pending micro): 4421 takes 58 of BP-25311 and 27 of BP-26012; 4422 takes 45 of BP-26012 and 23 of BP-26049; 4423 takes 67 of BP-26049 and 17 of BP-26088. Cinnamon 4425 skips KC-25322 (VO 1.6%, WO needs 2.0%) and takes 22 of KC-26037 and 15 of KC-26091.
   - The work **agrees**
6. Settings follow from matching the WO sieve to the book, e.g. 4421 (#12) gaps 0.070/0.044 in at 1,200 lb/hr; 4416 (#30) knife fwd, 3,600 rpm, .050 RD at 700 lb/hr; 4425 and 4419 (#60) impact fwd, 4,600 rpm, .020 HB at 520 lb/hr; 4429 (#40) 3,600 rpm, -90 F, max 30 F; 4420 (#60) 5,200 rpm, -90 F, max 40 F.
   - The work **agrees**
7. HM-2 screens, most hours that still finish the WO: 4419 S020-07 (3.5 h run, 7 h left); 4425 S020-09 (8 h run); 4426 S033-06 (S033-04 has only 2.5 h left for a 4.5 h run); 4416 S050-05; 4417 S079-03; 4428 S312-01.
   - The work **agrees**
8. CY-3 LN2: nutmeg 1,780 lb, cloves 1,078, white pepper 1,593, table grind 4,630 (about 9,081 lb in all). Finished lot codes use start day of year 138-142: e.g. 4418 LA61381A, 4421 LA61381B, 4422 LA61391A, 4425 LA61412A, 4423 LA61393B.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
