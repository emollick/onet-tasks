# Plan setups and run schedule for rotomolding job

[All jobs](../../../README.md) › [Production](../../README.md) › [Molding, Coremaking, and Casting Machine Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 10186

> **O\*NET task:** Read specifications, blueprints, and work orders to determine setups, temperatures, and time settings required to mold, form, or cast plastic materials, as well as to plan production sequences.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out oven, cooling and shot settings for five rotomolded dock parts and schedule the three-arm machine so both customer trucks are met. |
|:---|:---|
| Employer (invented) | Bolton Road Rotomolding Co., Atlanta, GA |
| To hand over | Excel workbook with arm setup sheets, run schedule and resin table |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **8 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 8 minutes, 10 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 17 minutes; Muse Ember: 30 minutes |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Regina Carlson, Halloran Marine Products  
> **To:** Carlos Fernandez, Lead Setter, Bolton Road Rotomolding <cfernandez@boltonroadroto.com>  
> **Cc:** Jacob Santos <jsantos@boltonroadroto.com>  
> **Date:** Wed, July 8, 2026, 11:52 AM  
> **Subject:** PO 26-0417 / your job 26-118: setup sheets and run schedule
>
> Carlos,
>
> Between two meetings so this is quick. You start our dock order on M-2 Monday and I have to sign the setups before anyone shoots a production part. I need them by end of day Thursday.
>
> One Excel workbook please, with:
>
> 1. A filled-in setup sheet on your F-11 form for every arm load you plan to run, start to finish of the job. One tab each.
> 2. The run schedule, day by day and arm by arm: what's hanging, how many turns, good pieces planned that day and running total by PO line, tool changes, and the day each line is ready on your dock.
> 3. A short table by PO line: turns, pieces, pounds of resin. Ashley keeps asking me if you have enough white and black, so show it against what you have and what's coming in.
>
> Things to know. The box body is rev C now, heavier wall, same tools. The float tools are brand new and you haven't run them, so show me how you plan to start them. Everything else you've run before and I was happy with it.
>
> Trucks are fixed: Friday the 24th for release 1, Friday the 31st for release 2, both 8 am at your dock. I can't move either one, marinas are waiting.
>
> Jacob said he put our PO and drawings in the job folder along with your machine card, tool and stock list, process guide, run log and the blank F-11. Should be everything.
>
> I'll print the sheets and sign them Friday morning, so make sure each one fits on a page.
>
> Thanks, running,  
> Regina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F-11\_arm\_setup\_sheet\_blank.xlsx](inputs/F-11_arm_setup_sheet_blank.xlsx) · Excel workbook, 7 KB
- [Halloran\_PO\_26-0417.pdf](inputs/Halloran_PO_26-0417.pdf) · PDF, 4 KB
- [Halloran\_tool\_drawings.pdf](inputs/Halloran_tool_drawings.pdf) · PDF, 25 KB
- [M-2\_machine\_card.pdf](inputs/M-2_machine_card.pdf) · PDF, 5 KB
- [M-2\_run\_log\_Halloran\_tools.csv](inputs/M-2_run_log_Halloran_tools.csv) · CSV table, 5 KB
- [PG-04\_process\_guide\_LLDPE.docx](inputs/PG-04_process_guide_LLDPE.docx) · Word document, 38 KB
- [Tools\_and\_stock\_26-118.xlsx](inputs/Tools_and_stock_26-118.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_Setup\_sheets\_and\_run\_schedule.xlsx](output/26-118_Setup_sheets_and_run_schedule.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Regina,
>
> The workbook is ready. It has six setup sheets to sign, each one page, plus the float start-up plan, the run schedule, and the turns and resin table. On this plan both trucks go out full.
>
> | PO line | Good planned / ordered | Last shot | On our dock | Truck |
> |---|---|---|---|---|
> | 1 Bodies, white | 120 / 120 | Tue 21 July | Wed 22 July | 24 July |
> | 2 Lids, white | 120 / 120 | Tue 21 July | Wed 22 July | 24 July |
> | 3 Caps, white | 240 / 240 | Thu 16 July | Mon 20 July | 24 July |
> | 5 Bumpers, black | 162 / 160 | Mon 20 July | Tue 21 July | 24 July |
> | 4 Caps, black | 240 / 240 | Thu 23 July | Mon 27 July | 31 July |
> | 6 Floats, black | 91 / 90 | Mon 27 July | Tue 28 July | 31 July |
>
> Those counts already allow for 3% scrap. If we come up short on bodies or lids, Wednesday the 22nd is open and still makes the first truck. Floats have Tuesday the 28th and Wednesday the 29th.
>
> **For Ashley:** there is enough white and black, but only with the loads due Thursday 16 July.
>
> | | Free now | Due 16 July | Needed | Left over |
> |---|---|---|---|---|
> | White, lb | 5,850 | 3,000 | 8,184 | 666 |
> | Black, lb | 1,240 | 2,900 | 3,346 | 794 |
>
> White is the one to watch. If it lands after Monday 20 July, we miss the first truck.
>
> **What to look at before you sign**
> - **Bodies (Load 1):** the shot goes from 36.3 to 42.6 lb and the oven from 15.5 to 17.5 min for the new wall. We have not run that setting yet, so we check the first two bodies before any others are released.
> - **Bumpers (Load 3):** they ran before at 550°F for 22 min. All three arms share one oven at 575°F, so they now run 20 min.
> - **Floats (Load 5):** they start Tuesday 21 July, and the first two turns are trial parts that don't count toward your 90. We section the first part from each tool and check wall, oven temperature and dart. No production float is shot until those pass. If the dart result isn't back by about 8:05 that morning, the float tools ride empty and the caps keep running.
> - **If a trial changes a setting:** you get a reissued sheet to sign before we run production on it.
>
> **Two things from you**
> 1. Do you want to be here for the float trial? The first parts come out about 7:10 am on the 21st.
> 2. If a sheet has to be reissued that morning, can you approve it by email? The plan assumes a same-day answer.
>
> Carlos is shown as preparer, dated 9 July. The setter and customer signature lines are blank for the two of you.
>
> Files are in /work/output:
> - 26-118_Setup_sheets_and_run_schedule.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 1 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. Settings, dates, weights and resin otherwise hold up against the shop's records. But the cap mold last ran black, and the sheet to be signed omits the required cleaning before white, so first caps could be spoiled.
  - On the Load 2 sheet, tell operators to run one white purge shot and hand-wipe the cap mold first, discard those caps, and stop caps one turn later. (8 minutes)
  - Add the purge turn to the white cap line in the run schedule and resin table, correcting daily counts, stop round, pounds needed and stock left. (12 minutes)
- **20 minutes** (counts). Settings, weights, timing and resin follow the shop's records, and both trucks are met. But the customer would sign a sheet that starts white caps in a mold last used for black, without the required cleaning.
  - On the Load 2 setup sheet, add the cleaning shot and hand wipe for the cap mold, which last ran black, and say those first caps are scrapped. (7 minutes)
  - Add the extra cap turn to the schedule and turns table: white caps finish one round later on 16 July, daily counts shift, and white resin rises 13.6 lb. (13 minutes)
- **23 minutes**. The settings, timing, balance, truck dates and resin cover hold up. But the white caps would start in a mold that last ran black, without the required cleaning, so the customer should not sign that sheet yet.
  - On the Load 2 setup sheet, tell the operator to run one throwaway white shot and hand-wipe the cap mold, which last ran black, before counting any white caps. (8 minutes)
  - Add that extra cap turn and 13.6 lb of white resin to the schedule and resin table, correcting the cap stop point, daily counts and totals. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The cap mold last ran black, but the Load 2 sheet starts white caps without the purge shot and hand wipe the shop's guide requires. The first caps could be contaminated, and the purge turn and about 13.6 lb of resin are missing from the plan. *(missing)*

The verdict: The setup sheets, schedule and resin table are accurate, print cleanly and meet both truck dates, with a sound trial plan for the new float tools. The one real gap is the missing black-to-white cleanout before the white caps run.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Six complete one-page setup sheets whose shot weights, oven times, balance and round counts follow the shop's rules, with a workable schedule that meets both trucks. | Shots, oven times, arm balance, round counts and resin all trace to the shop's own records, and every line makes its truck. | Six complete one-page setup sheets with correct shots, oven times and balance, tied to a feasible schedule that meets both trucks with makeup days. |
| What holds it back | The white cap load omits the required purge shot and hand wipe after black, so the first caps could be contaminated and one turn is unplanned. | Load 2 starts white caps in a tool that last ran black, with no purge shot or hand wipe. | Load 2 starts white caps in a tool that last ran black, with no purge shot or hand wipe called out or planned. |
| Why this grade | Nearly everything is right, traceable and ready to sign, including the heavier box wall and new float trial. One required color-change step is missing, but spare rounds and resin make it a quick fix. | Six one-page setup sheets, a workable schedule, a resin table and a careful plan for the new tools. The missed color-change cleaning is a real slip, but one added note and one extra turn would fix it. | Settings, schedule, resin and new-tool trial plan are sound and ready to print and sign. The missed colour-change purge could spoil the first white caps, but one added note and turn fixes it, and there is slack. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Settings, weights, schedule and resin match the shop's own records, and every sheet prints on one page. The thin first-check wording and tight float trial are small, with fallback steps and spare days before both trucks.
- **Nothing** (the middle answer). Settings, weights, quantities, resin and dates agree with the shop's own records, and each sheet prints on one page. The tight float check has a written fallback and spare days; checking the first two bodies is normal practice.
- **Nothing**. Settings, weights, resin and dates agree with the shop's own records, and every setup sheet fits one page. The float trial timing is tight, but the plan has a fallback and two spare days before the truck.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Reword the box body sheet's hold, and the matching line in the message, so no bodies are released until parts from the second cycle, at 17.5 minutes, also pass.
- **8 minutes** (counts). Reword the body sheet's hold so nothing is released until the two bodies from the second, 17.5-minute cycle also pass every check, and correct the cover message to match.
- **10 minutes**. Reword the body sheet's first-piece check to hold all bodies until the second cycle's pair, the first at 17.5 minutes, also passes every check; match the cover message.

### Confirmed mistakes

Mistakes that matter:

1. The box body sheet holds parts only until the first two are checked. Both come from the longer 19.5-minute warm-up cycle, so the new, never-run 17.5-minute setting is not checked before release. The hold should also cover the second cycle. *(reasoning or advice)*

Slips that would do no harm:

1. The float plan allows about five minutes between the second trial parts coming out and the release decision, too short for all the listed checks. One lost cycle leaves 89 good floats against 90, moving the finish from 27 to 28 July. The truck is still safe. *(reasoning or advice)*

The verdict: The setup sheets, schedule and resin figures are accurate, follow the shop's rules and meet both trucks. The main flaw is that the first-part check on the thicker box body misses the new oven time; the float start-up morning is also timed too tightly.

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
| What it does best | Settings, arm balance, resin and day-by-day counts all trace correctly to the shop's guide, log and machine card, with both trucks met. | Shots, oven times, arm balance, resin and dock dates all trace correctly to the run log, process guide and machine card. | Six correct one-page setup sheets tie cleanly to a workable day-by-day schedule that gets both trucks out full, with spare days shown. |
| What holds it back | The box body hold releases parts after checking only the longer warm-up cycle, so the new 17.5-minute setting goes unchecked. | The box body hold covers only first-turn parts from the longer warm-up cycle, so the new normal oven setting is not checked before release. | The first-piece hold on the heavier-wall box bodies covers only warm-up-cycle parts, so the new 17.5-minute running setting is never checked before release. |
| Why this grade | Everything asked for is there, correct and printable on single pages, with spare days before each truck. The body check needs extending by one cycle, a one-line fix, and the tight float trial has a workable fallback. | All six sheets are printable and correctly set, both trucks are met with spare days, and resin is clearly answered. The body check needs one more cycle, a one-line fix most setters' packages would also need. | Settings, balance, resin and dates all follow the shop's own records, and the customer can print and sign. The body check needs one more cycle and float trial timing is tight, but both are easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Shot weights worked from drawing area x wall x 0.0339 and checked against the run log: body 42.6, lid 20.0, cap 3.4, bumper 5.1, float 21.1 lb. All agree.
- Oven and cool times: body at .220 by table plus 0.5 min carry-over gives 17.5 / 17.5; bumper 22.0 at 550°F / 1.10 gives 20.0; lids 14.0 / 16.0 with no mist; caps and floats 13.0 / 12.5. All agree.
- Arm sharing rules (color, ratio, 1.5 min oven spread, no mist with lids), footprints (70 and 66 in of 72), 50 lb face balance and 1,500 lb limit: all six loads pass.
- Round times and rounds per day recalculated from the machine card: 10, 10, 10, 10, 11, 11, 12, 12, 14. All fit in 570 min and match the schedule.
- Turns, 3% scrap, trial turns and daily and running good counts recalculated: 62 / 62 / 31 / 31 / 42 / 47 + 2 turns. All match, with no shorts and no line over the 5% overrun.
- Last shot and dock dates checked against the one-working-day trim rule and no Friday trim: both trucks are met and the stated spare days are real.
- Tool changes checked: one arm per evening, Monday to Thursday, apart from the Friday 10 July hang the calendar allows. White runs before black on T-2210.
- Resin: white 8,184 lb against 8,850, black 3,346 lb against 4,140. The first rounds needing new resin (white Mon 20 July round 4, black Tue 21 July round 7) and the latest white landing date were confirmed.
- Inserts: 1,488 of 2,150 and 392 of 500. Correct.
- Drawing callouts on the sheets (walls, flatness, inserts, mouth rout, bumper holes, float fill hole, trim band, dart test) match the drawings.
- Run log statements quoted on the sheets (PIAT ranges, job numbers, bow, soft demold, tips not closed) match the CSV.
- Float start-up clock times for turns 1 and 2 were rebuilt from the round timing and agree. The 14.0 min fallback still holds the round counts.
- Workbook recalculated in LibreOffice with no changed values. F-11 labels and layout match the blank form, and each setup sheet prints on one page.
- The figures and dates in the message match the workbook.

Inspector 2:

- Shot weights recalculated from drawing areas x wall x 0.0339 and checked against the run log: 42.6, 20.0, 3.4, 5.1 and 21.1 lb are all right
- Oven and cool times reworked from PG-04 and the log: bodies 17.5/17.5, lids 14/16 no mist, bumpers 22/1.10 = 20/20, floats and black caps 13/12.5 are all right
- Face weights, counterweights (within 50 lb), arm totals, side-by-side footprints and plate count checked against the machine card: all within limits
- Turns and scrap recalculated at 3%: 62, 62, 31, 31, 42 and 47 + 2 trial; overruns stay within the PO's 5%
- Round times and rounds per day recalculated with the cold-mold allowance and 570 min window: 10, 11, 12 and 14 rounds are right; last-arm-out times are right
- Day-by-day turns, good pieces and running totals added up: they match the line totals and the message
- Resin recalculated: white 8,184 lb, black 3,346.2 lb; leftovers, stock before the new load, first round needing the new load, and the white 'by Mon 20 July' deadline are all right
- Insert counts recalculated: 1,488 and 392, both covered by stock
- Tool changes: one arm per evening Monday to Thursday, plus the Friday 10 July exception; white before black on T-2210 is right
- Dock dates checked against the trim and Friday rules: every line makes its truck
- Log quotations (PIAT ranges, bow, soft bumpers, tips not closed) traced to the CSV: correct
- Drawing call-outs (walls, hole positions, fill hole, flatness, inserts) compared with the sheets: correct
- Page images and print setup checked: each setup sheet fits one page and is readable
- First-piece and float release steps checked against the planned clock times: two weak points found, reported below

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 17 minutes**. Otherwise complete and consistent, but Load 2 omits the required black-to-white purge: the first white caps may be contaminated, and one cap turn plus 13.6 lb of white resin are unplanned.
  - Load 2: add the cap mold's black-to-white hand wipe and purge shot, scrap the first eight caps, and change the turn-31 stop and 1-to-31 label to 32. (6 minutes)
  - Run schedule: show Monday's cap line as nine production turns plus one purge (72 molded, 69 good), add a Thursday cap turn (15 good), and stop at round 2. (6 minutes)
  - Resin table: add the purge shot's 13.6 lb to white caps, update the white totals and stock figures, and confirm white still covers the job. (5 minutes)
- **Muse Ember (Meta): 30 minutes**. Apart from purge omission, calculations, schedule, truck dates and stock cover check out, so small correction makes it signable.
  - Add purge shot and hand wipe before first white cap on Load 2, noting T-2210 last ran black. (10 minutes)
  - Count purge as extra cap turn: add 13.6 lb white resin, shift one cap turn to Thu 16 July, update totals and day-by-day counts. (20 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Shot per cavity = area x wall x 0.0339: box body rev C 42.6 lb (was 36.3 at rev B), lid 20.0, cap pair 3.4 (13.6-13.8 per turn of 4 pairs), bumper 5.1 (20.4 per turn), float 21.1.
   - The work **agrees**
2. Oven at 575 F for all arms: body rev C 17.5 min (table 17.1 for .220 wall plus the 0.5 min it ran over table at .1875); lid 14.0 (proven); caps 13.0 alone or 14.0 with lids (both proven); bumper 20.0 (proven 22.0 at 550 F divided by 1.10); float 12.5 table start, 13.0 when sharing with caps. First turn of each day +2 min.
   - The work **agrees**
3. Cooling: body 17.5 min (.220 wall by table), lid 16 fan only with no mist, so caps riding with lids also get 16 fan only; caps 12.5; bumper 20; float 12.5.
   - The work **agrees**
4. Turns at 3% scrap rounded to whole turns: bodies 62, lids 62, white caps 31, black caps 31, bumpers 42, floats 47 plus 2 trial turns = 49. Pieces 124, 124, 248, 248, 168, 94 plus 4 trial floats.
   - The work **agrees**
5. Tools that can share an arm: white caps with lids (14.0 vs 13.0 min) and black caps with floats (12.5 vs 13.0). Bumpers cannot share with bodies (2.5 min apart, different color). The 190 lb cap tool needs about 175-250 lb of counterweight on the other face, the single bumper tool about 150-225 lb. All arms are under 1,500 lb (bodies about 1,025, lids and caps about 1,125, floats and caps about 1,235 with 200 lb of plates).
   - The work **agrees**
6. Round times: bodies + lids/caps + bumpers 54.5 min (oven limited), 10 rounds a day; bodies + lids + floats/caps 50 min (body arm turn limited), 11 rounds a day; floats with caps alone 44.5 min, 12 a day.
   - The work **agrees**
7. A plan that meets both trucks: arm 1 bodies and arm 2 lids from 13 July, done 21 or 22 July; white caps on arm 2 done 16 July; bumpers first on arm 3, done 20 July; floats with black caps on arm 3 from 21 July, caps done 23 July, floats done 27 or 28 July. Release 1 on the dock by 23 July, release 2 by 29 July. Other sequences are fine if they follow the machine card and meet 24 and 31 July; floats before bumpers on arm 3 puts release 1 at risk.
   - The work **agrees**
8. Resin: white about 8,180-8,200 lb (bodies 5,282, lids 2,480, caps 422-434) against 5,850 free plus 3,000 due 16 July; black about 3,345-3,375 lb (bumpers 857, floats 2,068 with trials, caps 422-434) against 1,240 free plus 2,900 due 16 July. Both covered, but black is not enough for floats until the delivery lands. Inserts: 1,488 of 2,150 and 392 of 500.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
