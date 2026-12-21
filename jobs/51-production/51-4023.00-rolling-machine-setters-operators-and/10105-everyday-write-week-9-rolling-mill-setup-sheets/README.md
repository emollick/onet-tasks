# Write week 9 rolling mill setup sheets

[All jobs](../../../README.md) › [Production](../../README.md) › [Rolling Machine Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 10105

> **O\*NET task:** Calculate draft space and roll speed for each mill stand to plan rolling sequences and specified dimensions and tempers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out pass schedules, anneals, screw settings and roll speeds for six coils of silver, bronze, brass and nickel silver strip on two rolling mills. |
|:---|:---|
| Employer (invented) | Lorimer & Thayer, Inc. (jewelry and silver house), Long Island City Metal Mill, New York, NY |
| To hand over | Excel workbook: six mill setup sheets and a front page of tandem settings |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#no5-mill** · Thursday, February 19, 2026
>
> **Danielle Santos** 8:12 AM  
> Morning Lucas! Bruce's knee surgery went great, and he says hi to everybody. That does leave us without his setup sheets for week 9, and I'd love for you to do them. You've run both mills long enough that I trust your numbers.
>
> **Danielle Santos** 8:14 AM  
> Arthur released six lots, list attached. I need a setup sheet for each one, start gauge to finish: the No. 3 passes and any anneals, then the No. 5 stand by stand, with drafts, screw settings and roll speeds. Same layout as Bruce's last one (SU-26-0031, attached) so the crews see what they're used to.
>
> **Danielle Santos** 8:15 AM  
> Put it all in one Excel workbook, one tab per lot. On the front, please add a one-page tab for the No. 5 pulpit: running order, roll set, and the screw setting and roll rpm for each stand on each lot, plus delivery speed. Everything should print one page landscape.
>
> **Omar Valdez** 8:21 AM  
> Rolls for you, Lucas: No. 3 gets set 3B Sunday night and keeps it all week. No. 5 gets S5-2 Wednesday night for the silver, then we swap to C5-1 for the brass, bronze and nickel silver. Vernon has them all ground, and the log is attached.
>
> **Danielle Santos** 8:23 AM  
> Thank you Omar! Lucas, one favor: leave the formulas live in the workbook. If a roll gets bruised and Vernon hands us a different diameter, I want to type it in and see the new settings.
>
> **Danielle Santos** 8:24 AM  
> End of day tomorrow is perfect, the No. 3 starts on these Monday. RP-07 and the mill data card are attached too. Really appreciate you picking this up!
>
> *Attached: week09_rolling_lots.xlsx, SU-26-0031_S-2598_issued.xlsx, work_roll_grind_log.csv, RP-07_cold_rolling_practice.pdf, mill_data_card_rev11.xlsx*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RP-07\_cold\_rolling\_practice.pdf](inputs/RP-07_cold_rolling_practice.pdf) · PDF, 36 KB
- [SU-26-0031\_S-2598\_issued.xlsx](inputs/SU-26-0031_S-2598_issued.xlsx) · Excel workbook, 7 KB
- [mill\_data\_card\_rev11.xlsx](inputs/mill_data_card_rev11.xlsx) · Excel workbook, 6 KB
- [week09\_rolling\_lots.xlsx](inputs/week09_rolling_lots.xlsx) · Excel workbook, 6 KB
- [work\_roll\_grind\_log.csv](inputs/work_roll_grind_log.csv) · CSV table, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [week09\_setup\_sheets.xlsx](output/week09_setup_sheets.xlsx) · Excel workbook, 63 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Danielle, the week 9 setup workbook is ready: the No. 5 pulpit tab is on the front, then one tab per lot in running order. Every pass and stand is inside the RP-07 limits, and every tab prints one page landscape. My calculations, run on Bruce's S-2598 gauges, match his sheet.
>
> | Run | Lot | Roll set | Anneal gauge | Finish aim | No. 5 delivery |
> |---|---|---|---|---|---|
> | 1 | S-2611 | S5-2 | .0505 | .0253 | 440 fpm |
> | 2 | S-2608 | S5-2 | .0405 | .0320 | 450 fpm |
> | 3 | S-2613 | S5-2 | .0395 | .0156 | 400 fpm |
> | 4 | N-2604 | C5-1 | .1010 | .0800 | 400 fpm |
> | 5 | B-2606 | C5-1 | .0320 | .0200 | 500 fpm |
> | 6 | B-2609 | C5-1 | .0360 | .0255 | 490 fpm |
>
> **Check before Monday**
> - **Extra anneals:** S-2608 and S-2613 each need one on the way down, or they go past the 65% limit for sterling. I put both at .0800, so the furnace sees one gauge. Please make sure Arthur has the furnace time.
> - **B-2606:** it is already 49% reduced since the .125 anneal, and I figured it from there. It reaches .0320 at 74%, under the 80% limit, so it needs no extra anneal.
> - **Aim gauges:** B-2609 and S-2613 have one-sided tolerances, so they aim at mid-tolerance, not the order gauge.
> - **S1 motor speed:** on S-2608 and B-2609, S1 runs within 1% of max motor rpm. The sheets tell the crew not to trim S1 up.
>
> **If a roll changes**
> - Type the new top and bottom diameters in the yellow cells on the Rolls tab. Screw settings, rpm and speeds all update, including the delivery speed if a limit moves. I tested this with smaller and full-size rolls.
> - If something goes over a limit, the lot sheet shows red and the pulpit tab says STOP. Reprint after any change.
> - The diameters in there now are Vernon's latest grinds: 3B on 2/18, S5-2 on 2/17 and C5-1 on 2/12.
>
> I added two tabs at the back: Rolls, and Tables, which holds the lot, mill and RP-07 figures. The blue pass gauges on the No. 3 are my picks within RP-07, and you can type over them. Prepared and Checked are blank for signatures.
>
> The file is `output/week09_setup_sheets.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All six lots follow the mill's written rules, use the latest roll measurements and match the old layout. The numbers I rechecked were right, and a new roll diameter updates every setting. The crew sheet prints cleanly.
- **Nothing** (counts). All six sheets and the front tab follow the mill's written practice, use the latest roll sizes, place extra anneals correctly and stay inside limits. Formulas are live, the layout matches the old sheet, and each page prints landscape.
- **Nothing**. I recalculated every pass and stand independently and all settings matched. Extra anneals, roll diameters, running order and speed limits follow the mill's rules, formulas are live, and each sheet prints on one page.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All six setup sheets and the pulpit page are correct: gauges, anneals, screw settings and speeds match the mill's written practice when recalculated. Typing in a new roll diameter updates the settings as requested. Nothing was found wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every No. 5 screw setting, roll speed and delivery speed matched an independent recalculation, and everything updates correctly when a roll diameter is changed. | Every force, screw setting and speed recalculates correctly, and typing a new roll diameter updates all the sheets and the pulpit page. | Every setting I checked follows the mill practice, and typing a new roll diameter updates screws, rpm and even the best delivery speed. |
| What holds it back | The sheets print in small type with working columns hidden off to the side, and no covering note explains the extra anneals to the manager. | Pass gauges are typed in and lot-sheet print is small, so a crew would have to rework passes by hand if a limit trips. | The prepared-by line is left blank, and the extra working columns and tables tab are dense for anyone who has to maintain them. |
| Why this grade | All six lots are correct, including the traps: one-sided tolerances, extra anneals on two silver lots, the half-rolled bronze coil and latest roll grinds. The pulpit page is clear and the live formulas really work. | All six lots follow the shop's rolling rules, including the traps: extra anneals, one-sided tolerances, a half-rolled coil and the latest roll sizes. My independent recalculation matched throughout, and the live formulas work as asked. | All six sheets are usable on Monday. It catches the two extra anneals, the one-sided tolerances and the already-hardened coil, uses the latest roll grinds, and recalculates correctly when a roll changes. Few working setters would match that. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every pass and stand independently and all settings match, within the plant's limits. Roll diameters feed through live as asked. The one typed anneal note is correct as issued and only matters if someone changes that gauge.
- **Nothing** (counts). All six sheets and the front tab follow the mill's rules, use the latest roll sizes, recalculate when a roll changes and print on one page. The one typed note is correct as issued and changes nothing the crews do.
- **Nothing**. All six setup sheets and the pulpit page follow the mill's written practice, use the latest roll sizes and recalculate when rolls change. The one typed note is correct as issued and only matters if someone later changes that gauge.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On S-2608 and S-2613, the note giving the extra anneal gauge as .0800 is typed text. If someone changes that pass gauge, as the message invites, the sheet shows two different anneal gauges. The note should follow the pass table; the sheets as issued are correct. *(does not work)*

The verdict: The setup sheets are correct and ready to use: gauges, anneals, screw settings, speeds and running order follow the mill's rules, and new roll diameters update everything. The only flaw is a typed anneal gauge in two notes that won't follow a later change.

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
| What it does best | Every screw setting, roll speed and delivery speed I recalculated for the No. 5 mill matched, and the formulas update when a roll diameter changes. | Every lot has correct, within-limit passes and settings that recalculate from typed roll diameters, with the extra anneals and tricky tolerances caught. | All six lots are set correctly within plant limits, and typing a new roll diameter updates screws, rpm and delivery speed everywhere. |
| What holds it back | The extra-anneal gauge on two silver lots is typed text, so it would not follow if someone changed that pass. | The extra-anneal gauge note on two silver lots is typed text, so it would not follow if someone changed that pass. | The extra-anneal note on two silver lots is typed text, so it would not follow if someone changed that pass gauge. |
| Why this grade | All six lots are correct and within mill limits. It catches the traps: extra anneals, one-sided tolerances and a half-rolled coil. It keeps the familiar layout, prints cleanly and warns if a roll change breaks a limit. | All six setup sheets are correct and usable on Monday. The hidden traps were caught, the formulas are live as asked, and the front sheet is easy to read. Most experienced setters would slip somewhere on this. | It avoids the easy mistakes: extra silver anneals, a half-rolled bronze coil, one-sided tolerances and current roll sizes. The pulpit page is clear, the formulas work when rolls change, and only a trivial note is fixed text. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every No. 3 pass and No. 5 stand on all six lots in independent code from RP-07 and the mill data card (force, screw, strip speed, roll rpm, motor rpm, HP, load): all match the workbook to rounding.
- Ran the same method on Bruce's S-2598 gauges: it reproduces SU-26-0031, so the message's claim holds.
- Aim gauges (including one-sided tolerances on B-2609 and S-2613), anneal gauges and temper reductions: correct and inside 1.5 points.
- Reduction between anneals: S-2608 (74%) and S-2613 (68%) do need an extra anneal. Placing it at .0800 leaves at least 35% on each side. B-2606 is correctly counted from .125 (74.4% against 80%).
- No. 3 schedules: fewest passes, per-pass limits, 10 to 15% last pass, 100/250 fpm rule, and the N-2604 pass 2 slowdown to 200 fpm for HP: all correct.
- No. 5 draft split 45/33/22 and highest delivery speed in 10 fpm steps: 440, 450, 400, 400, 500 and 490 fpm confirmed.
- Roll diameters against the grind log: latest grinds for 3B (2/18), S5-2 (2/17) and C5-1 (2/12) are used, averaged top and bottom.
- Running order: silver first, widest to narrowest within each set, roll change and No. 3 wipe-down noted: correct.
- Lot data, setup sheet numbers, k table, limits, slip and speed caps on the Tables tab match the inputs.
- Typed scrap-size, full-size and mismatched rolls and recalculated in LibreOffice: settings and delivery speeds update and, for the scrap-size and full-size rolls, match independent results on every lot. A blank diameter gives STOP.
- Typed an over-limit pass gauge on N-2604: the lot sheet warns and the pulpit tab shows STOP.
- Page images: nine tabs, each one landscape page, no cut-off or overlapping text. The pulpit tab carries everything asked for.

Inspector 2:

- Rebuilt the RP-07 sec. 1 to 6 method in Python. On Bruce's S-2598 gauges it reproduces every force, screw setting, rpm and HP on SU-26-0031.
- Aim gauges, anneal gauges and temper reductions for all six lots, including the one-sided tolerances on B-2609 and S-2613 and the 50% rule for soft: all correct.
- All 24 No. 3 passes recalculated (force, screw, speed, rpm, HP, load): all match. N-2604 pass 2 at 200 fpm is right, because 210 fpm goes over 85% HP.
- No. 3 pass counts, light last passes (11 to 14%), per-pass limits, total reduction since anneal, and at least 35% on each side of the extra anneals: all inside RP-07.
- B-2606 is figured from the .125 anneal, not from .064: correct, 74.4% against the 80% limit.
- No. 5 45/33/22 drafts, screw settings, rpm and highest delivery speed for all six lots: all match (440, 450, 400, 400, 500, 490 fpm).
- Roll diameters against the latest grind log entries for 3B, S5-2 and C5-1: all match.
- Lot data, mill data card and RP-07 tables copied to the Tables tab: all match the inputs.
- Running order, roll sets and the roll change line: silver first, widest to narrowest in each set, correct.
- Recalculated the workbook with small, new and mixed No. 5 roll diameters: screws, rpm, delivery speed, notes and pulpit tab all updated and matched the independent No. 5 model.
- Left a roll diameter blank: the lot sheets and pulpit tab show STOP / DO NOT RUN as claimed.
- Typed over the blue extra-anneal gauges on S-2608 and S-2613: the calculations follow, but one typed note does not.
- Looked at all nine page images: each tab is one landscape page, readable, with nothing cut off, and the setup sheet columns match Bruce's layout.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Aim gauges (mid-tolerance): S-2611 .0253, S-2608 .0320, S-2613 .0156 (.0160 +0/-.0008), N-2604 .0800, B-2606 .0200, B-2609 .0255 (.0250 +.0010/-0).
   - The work **agrees**
2. Final anneal gauges = aim/(1 - temper reduction), to nearest .0005: S-2611 .0505 (50%, soft), S-2608 .0405 (21.0%), S-2613 .0395 (60.5%), N-2604 .1010 (20.8%), B-2606 .0320 (37.5%), B-2609 .0360 (29.2%). S-2611 also gets a final anneal at gauge after No. 5.
   - The work **agrees**
3. Extra in-process anneal needed only on S-2608 (.156 to .0405 = 74.0%) and S-2613 (.125 to .0395 = 68.4%), both over the 65% sterling limit; its position is a choice with at least 35% each side (e.g. .080 and .078). B-2606 needs none: counted from .125 it is 74.4% at .032, under 80%, and its first pass from .064 starts at 48.8% prior reduction for k.
   - The work **agrees**
4. Fewest No. 3 passes inside the limits with a 10-15% last pass before each anneal: S-2611 4, S-2608 6, S-2613 5, N-2604 3, B-2606 3, B-2609 4. Individual pass gauges may vary; force, screw and rpm follow from them with roll set 3B average 5.9125 in. N-2604's middle pass is held near 200 fpm by the 85% HP limit (.1470 to .1155: 194 klb, 124 HP of 150).
   - The work **agrees**
5. No. 5 running order: S-2611 (7.25), S-2608 (6.50), S-2613 (4.00) on S5-2, then change to C5-1 for N-2604 (7.56), B-2606 (6.00), B-2609 (5.25). Roll averages S5-2: 3.8745/3.9020/3.9475; C5-1: 3.8935/3.9165/3.9620.
   - The work **agrees**
6. No. 5 delivery speeds and what limits them: S-2611 440 (S2 HP at 85%), S-2608 450 (S1 motor 2300 rpm), S-2613 400 (gauge cap), N-2604 400 (S1 HP), B-2606 500 (gauge cap), B-2609 490 (S1 motor rpm).
   - The work **agrees**
7. No. 5 settings S1/S2/S3, silver set (45/33/22 draft split, RP-07 sections 5 and 6; screws within about .0003 for rounding). S-2611: 440 fpm; exits 0.0392/0.0308/0.0253; screws 0.0306/0.0173/0.0134; force klb 44.0/57.8/53.4; roll rpm 269/340/413. S-2608: 450 fpm; exits 0.0367/0.0339/0.0320; screws 0.0373/0.0334/0.0320; force klb 18.4/21.5/20.0; roll rpm 381/410/429. S-2613: 400 fpm; exits 0.0287/0.0209/0.0156; screws 0.0267/0.0158/0.0110; force klb 25.7/34.4/32.8; roll rpm 206/281/372.
   - The work **agrees**
8. No. 5 settings S1/S2/S3, copper-base set (S1 exit on N-2604 is .0915 or .0916 by rounding of .09155). N-2604: 400 fpm; exits 0.0916/0.0846/0.0800; screws 0.0832/0.0726/0.0693; force klb 43.5/53.6/50.0; roll rpm 338/363/380. B-2606: 500 fpm; exits 0.0266/0.0226/0.0200; screws 0.0262/0.0187/0.0168; force klb 21.2/31.1/28.8; roll rpm 358/419/468. B-2609: 490 fpm; exits 0.0313/0.0278/0.0255; screws 0.0321/0.0261/0.0241; force klb 17.8/24.9/23.8; roll rpm 380/426/465.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
