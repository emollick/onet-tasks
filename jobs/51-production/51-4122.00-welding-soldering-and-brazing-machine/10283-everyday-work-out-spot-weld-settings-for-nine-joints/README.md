# Work out spot weld settings for nine joints

[All jobs](../../../README.md) › [Production](../../README.md) › [Welding, Soldering, and Brazing Machine Setters, Operators, and Tenders](../README.md) › everyday assignment for O\*NET task 10283

> **O\*NET task:** Compute and record settings for new work, applying knowledge of metal properties, principles of welding, and shop mathematics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate the spot welding machine settings for nine new sheet metal joints and record them on setup sheets and in the shop's schedule log. |
|:---|:---|
| Employer (invented) | Paw Creek Air Products, Charlotte, NC |
| To hand over | Excel setup book with nine setup sheets and log entries |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: 5 minutes; Muse Ember: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Tran <dtran@pawcreekair.com>  
> **To:** Tyrone Lynch <tlynch@pawcreekair.com>  
> **Cc:** Beverly Pruitt <bpruitt@pawcreekair.com>  
> **Date:** Wed, Feb 11, 2026, 10:42 AM  
> **Subject:** spot weld setups for 2614 and 2617
>
> Tyrone,
>
> Quick one between meetings. 2614 (filter housings) starts welding Monday and 2617 (coil module base and drain pan) is right behind it on Wednesday. Nine new joints between them and we have no schedules for any of it. I need the settings worked out and in the book before the steel gets to you.
>
> Bruce's joint list is attached. You pick SW-1 or SW-2 for each one. Gary re-did the current survey in November, so use his numbers for tap and heat, not what's in the old sheets. Chart is still Rev F.
>
> What I need back is the setup book, same Excel file, with:
>
> - an F-17 sheet filled in for each of the nine joints, numbered on from 131 in the order Bruce has them, tab named with the number like the last two
> - a line in the LOG for each one. Put Status as "Pending" until first piece is done.
>
> Fill in the whole sheet except the First Piece block at the bottom, you'll do that at the machine. Use Remarks for anything whoever is running it needs to know, could be Alexis on second shift and she hasn't seen these parts.
>
> The door skin on 2614 is the one the customer looks at, so think about the marks.
>
> Beverly wants to look them over Friday morning, then I'm printing them for the machines. So end of day Thursday please.
>
> Thanks, running
>
> Diana
>
> Attached:  
> Spot_joint_list_2614_2617.xlsx  
> WC-1_spot_weld_chart_revF.pdf  
> SW-1_SW-2_machine_data.pdf  
> Spot_weld_setup_book.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SW-1\_SW-2\_machine\_data.pdf](inputs/SW-1_SW-2_machine_data.pdf) · PDF, 7 KB
- [Spot\_joint\_list\_2614\_2617.xlsx](inputs/Spot_joint_list_2614_2617.xlsx) · Excel workbook, 7 KB
- [Spot\_weld\_setup\_book.xlsx](inputs/Spot_weld_setup_book.xlsx) · Excel workbook, 16 KB
- [WC-1\_spot\_weld\_chart\_revF.pdf](inputs/WC-1_spot_weld_chart_revF.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Spot\_weld\_setup\_book.xlsx](output/Spot_weld_setup_book.xlsx) · Excel workbook, 42 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Diana,
>
> The setup book is done: nine F-17 sheets and nine LOG lines, all marked "Pending". The First Piece blocks are blank. Each sheet prints on one page.
>
> **Numbers run 132 to 140.** 131 was already used on 01/22 for the 2603 fan shelf bracket, so I started at the next one.
>
> | Sched | Joint | Machine | Tips | Force lb / psi | Weld cyc | Amps | Tap / % heat |
> |---|---|---|---|---|---|---|---|
> | 132 | 2614 A | SW-2 | 1/4 | 770 / 27 | 17 | 12,600 | 4 / 83 |
> | 133 | 2614 B | SW-1 | 1/4 | 570 / 58 | 14 | 11,000 | 4 / 81 |
> | 134 | 2614 C | SW-2 | 1/4 | 770 / 27 | 17 | 12,600 | 4 / 83 |
> | 135 | 2614 D | SW-1 | Flat up, 3/16 down | 390 / 40 | 8 | 7,800 | 2 / 88 |
> | 136 | 2614 E | SW-1 | 1/4 | 450 / 46 | 9 | 8,700 | 3 / 78 |
> | 137 | 2617 A | SW-2 | 5/16 | 1,040 / 37 | 16 | 12,900 | 4 / 85 |
> | 138 | 2617 B | SW-2 | 3/8 | 1,510 / 53 | 22 | 15,700 | 6 / 81 |
> | 139 | 2617 C | SW-2 | 3/16, Class 3 | 830 / 29 | 6 | 7,300 | 1 / 70 |
> | 140 | 2617 D | SW-2 | 1/4, Class 3 | 1,200 / 42 | 8 | 9,500 | 2 / 81 |
>
> Each joint only works on the machine listed. The other one runs out of throat, air range or current. All nine joints meet the chart minimums for lap and pitch.
>
> **Things to know**
> - **Door skin (135):** the skin goes up, against a flat tip, the same way we did 116. Remarks cover keeping the flat clean and checking every skin.
> - **Deep joints (133 and 135):** steel in the throat pulls the current down. 113 needed 3% more heat for that. 133 will likely end up near 84%. 135 may go past the 90% limit, so its sheet says when to move to tap 3.
> - **Curb rail splice (138):** kVA demand is 115 on a 100 kVA machine. At Bruce's pace that works out to 35.8 at 50% duty, so it is fine to run.
> - **Drain pan end cap (139):** the 1/2 in lap is only 1/16 over minimum, so spots have to stay centered.
>
> **For Beverly on Friday**
> - **Hold time:** the chart doesn't give one, so I followed the book: 5 cycles up to 20 ga, 10 for 18 ga and heavier. The 12 ga splice is heavier than anything in the log. Its sheet says to try 15 if the peeled button shows a crack or a hole.
> - **Bluing on the drain pan (139):** she OK'd it on 111. Is it OK here too?
>
> I dated the sheets 02/12/2026 with TL as "Set by". I shortened the 134 description to fit its box and widened the LOG description column a little. The old entries are unchanged.
>
> The file is `output/Spot_weld_setup_book.xlsx`.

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

- **Nothing**. All nine sheets and log lines are complete. The force, air, weld time, current, tap and heat settings match the shop's chart and machine survey when recalculated. Machine choices are sound and the visible door is protected.
- **Nothing** (counts). All nine setup sheets and log lines are there. Recalculated settings match the shop's chart and machine survey, machine choices hold up, and the notes protect the visible door skin and guide a new operator.
- **Nothing**. All nine setup sheets and log lines are filled in. I recalculated the main settings from the shop's chart and current survey, and they match. The visible door skin is protected, and the operator notes are clear.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All nine setup sheets and log lines are complete, and their settings match the shop's chart, machine data and current survey. The remarks give a second-shift operator clear warnings, including how to protect the visible door skin. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every setting on all nine sheets recalculates correctly from the chart and November survey, with the right machine and tips chosen for each joint. | All nine setups follow the chart and current survey correctly, with the right machine, tips, tap and heat for every joint. | All nine setups follow the shop's chart and current survey correctly, with the right machine, tips, tap and heat chosen for each joint. |
| What holds it back | Some remarks run long for a sheet read at the machine, and a few explain machine choice rather than tell the operator what to do. | Some remarks boxes are crowded, so a second-shift operator must read several lines to find the one warning that matters most. | Some remarks boxes are long blocks of small print, so a second-shift operator must read closely to find the key warning. |
| Why this grade | All nine setups check out against the shop's own chart and machine data, including the tricky ones. The notes give a second-shift operator real warnings about the visible door, deep panels and tip changes. Most setters would slip somewhere. | Every setting I recalculated was right, including the tricky joints. The customer-facing door skin gets a flat tip, and the notes warn a new operator about tip changes, deep panels and tight laps. It is ready to print. | The settings I recalculated matched the shop's chart and machine data. The sheets and log are complete, and the remarks warn a new operator about door marks, current loss and tip changes. Most setters would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main settings for all nine joints and they match the shop's chart and machine data. The sheets are complete. The message puts the one open question, blue colour on the drain pan, to Quality before printing.
- **Nothing** (counts). All nine sheets and log lines are complete, and the settings match the shop's chart and machine survey when recalculated. The drain pan colour question is already put to Quality, who reviews the sheets before printing.
- **Nothing**. All nine sheets and log lines are complete, and the settings match the shop's chart and machine survey. The drain pan colour question is already put to Quality, who reviews the sheets Friday before printing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The drain pan sheet (139) tells the operator light blue colour around the spot is normal, but the message asks Quality whether that is acceptable on this part. The sheet should say approval is pending. *(reasoning or advice)*

The verdict: All nine setup sheets and log lines are complete, with machine choices and settings that match the shop's chart and current survey, plus useful operator notes. The one slip is a drain pan note treating blue discolouration as settled while Quality is still being asked.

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
| What it does best | All nine setups are worked out correctly from the chart and November survey, with practical remarks a second-shift operator can follow. | All nine schedules agree with the chart, the November survey and the machine limits, and each sheet says why its machine and tap were chosen. | All nine settings follow the chart and November survey, and the remarks tell a new operator exactly what to watch for on each joint. |
| What holds it back | The drain pan sheet tells the operator light blue colour is normal while the message still asks Quality to approve it. | The drain pan sheet tells the operator light bluing is normal while the message is still asking Quality to approve it. | The drain pan sheet calls light blue colour normal while the message is still asking Quality whether it is acceptable. |
| Why this grade | I recalculated the machine choices, force, time, current and heat settings for all nine joints, and they hold up. The sheets warn about show-side marks, deep-throat current loss and tip mix-ups. Most experienced setters would slip somewhere. | I recalculated the key settings and they held up, including the tricky joints. Remarks give a second-shift operator real help, especially on the customer-facing door. Most setters would slip on a number or write thinner notes. | Every setting I checked was right. It caught that number 131 was already used, chose workable machines, protected the visible door skin and warned about current loss. Most experienced setters would slip somewhere across nine sheets. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all nine joints from WC-1 Rev F (governing T, interpolation, galvanized adders, rounding): force, weld time, current, nugget, shear, tip face, overlap and pitch all match the sheets
- Recalculated air pressure from the cylinder bores and the SW-1 2:1 arm: all nine psi figures match and fall in the working range
- Checked the machine choice for each joint against throat, pressure range and current at 90% heat or less: each joint works only on the machine listed
- Interpolated tap and % heat from the November 2025 survey using the lowest tap at 90% or less: all nine match
- Recalculated duty, kVA demand and 50% duty equivalent: all match, including 115 kVA / 35.8 on 138
- Checked dressing intervals in parts and the dressing counts in Remarks: correct
- Checked tip taper, nose and class against the crib list, and squeeze, hold and water against the book and machine data: consistent
- Checked numbering: 131 was already used on 01/22/2026, so 132 to 140 is right, and the message says so
- Compared every original cell in LOG, F-17 BLANK, 130 and 131 with the input file: no values changed
- Compared the nine LOG lines with their sheets: they agree, all are Pending, and the First Piece blocks are blank
- Rendered the workbook: 13 pages, one per sheet, with no clipped Remarks or LOG text
- Checked deep-throat joints 133 and 135: the 3% allowance taken from 113 is quoted correctly, and the tap 3 fallback of 71% on 135 matches the survey

Inspector 2:

- Recalculated force, weld time, current, nugget and shear for all nine joints from WC-1 Rev F, with galvanized adders applied before rounding: all match the sheets
- Checked governing T, pile-up and max ratio against the gauge table, including the 3-sheet joint and the 14/20 ga joint: all correct
- Worked out psi from each cylinder (SW-1 through the 15/30 arm, SW-2 direct): all nine gauge settings match and fall inside the working ranges
- Tested both machines for every joint on throat, air range and the 90% heat limit: only the listed machine works in each case, as the message claims
- Interpolated the November survey for the lowest tap at 90% heat or less: all nine tap and % heat settings match, including tap 6 on 138
- Recalculated duty cycle, kVA demand and 50% duty equivalent: all match, including 115 kVA / 35.8 on the curb rail splice
- Checked overlap and pitch minimums, with +30% pitch for the 3-sheet joint: all match and every joint passes
- Checked dressing intervals in whole parts and the dressing counts in Remarks: correct
- Checked tip taper, nose, face and class against the crib list: all are stocked; Class 3 on stainless; flat tip on the door skin side, following 116
- Compared the nine LOG lines with the sheets: they agree, Status is Pending, and 132 is the right first number because 131 is already used
- Compared the submitted workbook with the original: old LOG rows, F-17 BLANK, 130 and 131 have no changed values; only the LOG description column width changed
- Checked the facts quoted in Remarks and the message (113 reading 300 A low, 106/122/85/16 psi, tap limits, tap 3 at 71%): all trace to the files
- Viewed all 13 page images: each setup sheet is on one page, no Remarks text is cut off, and First Piece blocks are blank on the new sheets

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 5 minutes**. The setup sheet could lead an operator to accept a finish that Quality has not yet approved for this part.
  - Revise schedule 139 to say that Quality approval of blue discoloration is pending, rather than presenting it as normal. (5 minutes)
- **Muse Ember (Meta): 5 minutes**. Sheet 139 tells the operator bluing is normal while the cover message asks Quality if it is acceptable, so unapproved parts could be run. Apart from that one sentence, the book is ready to use.
  - On sheet 139, replace 'Light blue around the spot is normal' with wording that Quality approval is pending, so operator does not treat it as accepted. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Governing thickness T = thinnest outside sheet, using the gauge column for that metal (WC-1 Table 4): 132 (2614-A) 0.0516 in; 133 (2614-B) 0.0396 in; 134 (2614-C) 0.0516 in; 135 (2614-D) 0.0299 in; 136 (2614-E) 0.0359 in; 137 (2617-A) 0.0747 in; 138 (2617-B) 0.1046 in; 139 (2617-C) 0.0375 in; 140 (2617-D) 0.0500 in
   - The work **agrees**
2. Machine: SW-1 for 133, 135, 136; SW-2 for 132, 134, 137, 138, 139, 140. 133 and 135 need 20-21 in reach (SW-2 throat is 18 in). 136 would need about 16 psi on SW-2, under its 25 psi minimum. 132 and 134 need 12,600 A, over SW-1's 12,200 A at 90% heat on top tap. 137-140 need more than 80 psi on SW-1 (139 is 84.5 psi).
   - The work **agrees**
3. Force / weld time / current, interpolated from WC-1, G90 adders (+15% force, +40% time, +20% current) applied before rounding: 132 (2614-A) 770 lb, 17 cyc, 12,600 A; 133 (2614-B) 570 lb, 14 cyc, 11,000 A; 134 (2614-C) 770 lb, 17 cyc, 12,600 A; 135 (2614-D) 390 lb, 8 cyc, 7,800 A; 136 (2614-E) 450 lb, 9 cyc, 8,700 A; 137 (2617-A) 1040 lb, 16 cyc, 12,900 A; 138 (2617-B) 1510 lb, 22 cyc, 15,700 A; 139 (2617-C) 830 lb, 6 cyc, 7,300 A; 140 (2617-D) 1200 lb, 8 cyc, 9,500 A
   - The work **agrees**
4. Air gauge psi = force / 9.817 on SW-1 (5 in bore x 15/30 lever) or / 28.27 on SW-2 (6 in bore): 132 (2614-A) 27 psi; 133 (2614-B) 58 psi; 134 (2614-C) 27 psi; 135 (2614-D) 40 psi; 136 (2614-E) 46 psi; 137 (2617-A) 37 psi; 138 (2617-B) 53 psi; 139 (2617-C) 29 psi; 140 (2617-D) 42 psi
   - The work **agrees**
5. Lowest tap making the current at 90% heat or less, % heat interpolated from the survey (+/-1 point): 132 (2614-A) tap 4 at 83%; 133 (2614-B) tap 4 at 81%; 134 (2614-C) tap 4 at 83%; 135 (2614-D) tap 2 at 88%; 136 (2614-E) tap 3 at 78%; 137 (2617-A) tap 4 at 85%; 138 (2617-B) tap 6 at 81%; 139 (2617-C) tap 1 at 70%; 140 (2617-D) tap 2 at 81%
   - The work **agrees**
6. Duty cycle (weld cyc x spots/min / 3600), kVA demand (open circuit V x A / 1000) and 50% duty equivalent (demand x sqrt(duty/50)), all under nameplate: 132 (2614-A) 9.4%, 71.8 kVA, 31.2 kVA; 133 (2614-B) 7.8%, 61.6 kVA, 24.3 kVA; 134 (2614-C) 7.1%, 71.8 kVA, 27.0 kVA; 135 (2614-D) 4.0%, 28.1 kVA, 7.9 kVA; 136 (2614-E) 3.0%, 39.1 kVA, 9.6 kVA; 137 (2617-A) 4.4%, 73.5 kVA, 21.9 kVA; 138 (2617-B) 4.9%, 114.6 kVA, 35.8 kVA; 139 (2617-C) 3.3%, 28.5 kVA, 7.4 kVA; 140 (2617-D) 2.7%, 41.8 kVA, 9.7 kVA
   - The work **agrees**
7. Tip class and face: Class 2 on galvanized and carbon steel, Class 3 (as stocked and as the log shows) on 139 and 140, flat C nose against the show-side skin on 135 with 3/16 E nose on the stiffener side. 5RW on SW-1, 6RW on SW-2. Faces: 132 (2614-A) 1/4; 133 (2614-B) 1/4; 134 (2614-C) 1/4; 135 (2614-D) 3/16; 136 (2614-E) 1/4; 137 (2617-A) 5/16; 138 (2617-B) 3/8; 139 (2617-C) 3/16; 140 (2617-D) 1/4. Dress every (parts): 132 (2614-A) 16; 133 (2614-B) 12; 134 (2614-C) 33; 135 (2614-D) 125; 136 (2614-E) 333; 137 (2617-A) 250; 138 (2617-B) 200; 139 (2617-C) 107; 140 (2617-D) 375
   - The work **agrees**
8. Joint checks all pass. Min overlap / min pitch (in), with +30% pitch for the three-sheet joint 134: 132 (2614-A) 5/8 / 1; 133 (2614-B) 1/2 / 0.75; 134 (2614-C) 5/8 / 1.3; 135 (2614-D) 7/16 / 0.5; 136 (2614-E) 1/2 / 0.75; 137 (2617-A) 11/16 / 1.25; 138 (2617-B) 13/16 / 1.62; 139 (2617-C) 7/16 / 0.625; 140 (2617-D) 1/2 / 0.75. Min nugget / shear: 132 (2614-A) 0.22 in, 1420 lb; 133 (2614-B) 0.19 in, 900 lb; 134 (2614-C) 0.22 in, 1420 lb; 135 (2614-D) 0.16 in, 540 lb; 136 (2614-E) 0.18 in, 760 lb; 137 (2617-A) 0.28 in, 2520 lb; 138 (2617-B) 0.32 in, 3940 lb; 139 (2617-C) 0.15 in, 910 lb; 140 (2617-D) 0.18 in, 1450 lb. Squeeze is at least 24 cyc on SW-1 and 30 on SW-2 (log uses 30 and 35); hold follows the log, 5 cyc under .040, 10 to about .090, 15 at .1046.
   - The work **differs, and the work is right**: Only 138 hold differs, 10 not 15. Chart gives none, log never exceeds 10, and the work flags it.

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [10283-everyday](../../../../grader-tests/10283-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
