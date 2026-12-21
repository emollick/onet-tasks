# Plan two days of diffusion furnace runs

[All jobs](../../../README.md) › [Production](../../README.md) › [Semiconductor Processing Technicians](../README.md) › everyday assignment for O\*NET task 12577

> **O\*NET task:** Study work orders, instructions, formulas, and processing charts to determine specifications and sequence of operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn twelve wafer work orders into a two-day furnace plan, with run order, process times, boat loading and wet-bench start times. |
|:---|:---|
| Employer (invented) | Robledo Detector Corp., Las Cruces, NM |
| To hand over | Excel workbook (completed DF-12 diffusion bay plan) |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#diffusion-planning** · Friday, April 17, 2026
>
> **Carl Moore** 1:08 PM  
> Jin, I need the diffusion run plan for Monday and Tuesday, April 20 and 21, both shifts. Lisa released twelve work orders this morning. PDF is in the folder.
>
> **Carl Moore** 1:10 PM  
> Fill in the blank DF-12 and send it back as one Excel file. All four tabs: run plan, step times, boat map, bench schedule. I'm printing it for the board and the operators will key their times from it, so every run needs its set time and the chart reading behind it.
>
> **Lisa Day** 1:13 PM  
> Need-by times are on each work order. 26-1194 is the hot lot for Hector. Four lots aren't at diffusion yet. Their arrival times are on the work orders, and Photo and Wet have confirmed them.
>
> **Christopher Riley** 1:17 PM  
> Tube status is posted. T4 is mine until 2:00 Monday afternoon. T5 is down for the bubbler change until 10:00 that morning.
>
> **Hassan Hart** 1:21 PM  
> Wet benches are staffed both shifts both days. My crew will work straight off the bench tab, so give me start times and wafer counts with the monitors in.
>
> **Jin Hoffman** 1:24 PM  
> Got it. Same rules as last week?
>
> **Carl Moore** 1:26 PM  
> Yes, DI-204 Rev K and the PC-11 Rev F charts. Everything on the twelve work orders should be done by Tuesday night and inside its need-by. Name the file DF-12_2026-04-20.xlsx. I'll sign it this afternoon.
>
> Files in folder:
> - Work_Orders_DIFF_wk17.pdf
> - DI-204_RevK_Run_Planning_and_Loading.docx
> - PC-11_Process_Charts_RevF.pdf
> - Tube_Status_wk17.xlsx
> - DF-12_RevE_blank.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DF-12\_RevE\_blank.xlsx](inputs/DF-12_RevE_blank.xlsx) · Excel workbook, 13 KB
- [DI-204\_RevK\_Run\_Planning\_and\_Loading.docx](inputs/DI-204_RevK_Run_Planning_and_Loading.docx) · Word document, 41 KB
- [PC-11\_Process\_Charts\_RevF.pdf](inputs/PC-11_Process_Charts_RevF.pdf) · PDF, 78 KB
- [Tube\_Status\_wk17.xlsx](inputs/Tube_Status_wk17.xlsx) · Excel workbook, 8 KB
- [Work\_Orders\_DIFF\_wk17.pdf](inputs/Work_Orders_DIFF_wk17.pdf) · PDF, 78 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DF-12\_2026-04-20.xlsx](output/DF-12_2026-04-20.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carl, the DF-12 is filled in and ready for your signature. All twelve work orders finish inside their need-by times. The last Monday wafers are in cassette at 20:04, and the last Tuesday wafers at 13:31. I checked the times, operator overlaps, bench loads and scribe numbers against DI-204 and the work orders.
>
> There are 13 runs: 11 product and 2 service. The service runs are the T2 TCA clean, due Monday, and the BN activation on T3, where the sources have been idle over 72 h. Both start at 06:00 Monday.
>
> | Work order | In cassette | Need-by |
> |---|---|---|
> | 26-1194 (hot) | Mon 13:49 | Mon 16:00 |
> | 26-1183, 26-1187 | Mon 13:19 | Mon 16:00 |
> | 26-1109 | Mon 15:15 | Mon 18:00 |
> | 26-1116 | Mon 16:45 | Mon 20:00 |
> | 26-1179 | Mon 18:19 | Mon 20:00 |
> | 26-1144 | Mon 19:46 | Tue 08:00 |
> | 26-1152 | Mon 20:04 | Tue 08:00 |
> | 26-1158 | Tue 13:15 | Tue 17:00 |
> | 26-1131 | Tue 13:15 | Tue 16:00 |
> | 26-1136 | Tue 13:15 | Tue 18:00 |
> | 26-1148 | Tue 13:31 | Tue 17:00 |
>
> **Watch on Monday**
> - **T1, first run:** push at 09:00, and no later than 09:15. 26-1187 is cleaned first and will have waited 105 of its 120 minutes. 26-1183 with three monitors would be 51 wafers, so its monitors are cleaned with 26-1187.
> - **26-1144 and 26-1152:** both have to run Monday to make Tuesday 08:00. With the cleans as planned, push 26-1144 by 16:05 and 26-1152 by 17:20. A late lot from Wet or a late T4 release uses up that margin.
> - **26-1144 set time:** it works out to 196.498 min, so it is set at 196. The 392 Å pad is already subtracted, and it gets RCA-B only.
>
> **Where DI-204 was silent**
> - I left at least 10 minutes between the end of a clean and the push, for loading the boat.
> - "At temp." is the end of stabilize, when step 1 starts.
> - DI-204 gives no wafer facing for T8, and the boat map says so. Please tell the operators if you want one specified.
>
> The chart readings behind each set time are listed under the table on the Step times tab. Jin's name is typed in "Prepared by", and "Reviewed by" is blank for you. It prints on seven landscape letter pages, three of them the boat map.
>
> The file is `output/DF-12_2026-04-20.xlsx`.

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

- **Nothing**. All twelve orders finish before their deadlines. I rechecked the furnace times, chart readings, wafer positions, cleaning batches and operator clashes against the shop's rules, and they hold. It can be signed and posted.
- **Nothing** (counts). All twelve orders finish before their deadlines. Furnace times match the charts, wafer counts and slots add up, and no operator or bench is double-booked. It is ready to sign, print and post.
- **Nothing**. All twelve orders finish before their deadlines. I rechecked the furnace times, chart readings, wafer positions, cleaning batches and waiting limits against the shop's rules and they hold. It can be signed and printed.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The plan is ready to sign and post. All twelve work orders finish inside their deadlines, the furnace times match the charts, and the boat loads, wafer counts and cleaning times follow the shop's rules. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every set time, push, clean and slot checks out against the charts and rules, with the chart rows behind each time shown. | Every set time traces to the right chart rows and tube factor, and the schedule fits all queue limits, operator overlaps and need-by times. | Every set time traces to the right chart rows and tube factor, and the schedule meets every need-by, queue limit and operator constraint. |
| What holds it back | Several tight 10-minute gaps between clean and push leave little slack, and the plan does not flag this to Carl. | Printed text is small, and chart readings sit in dense notes under the step table, which is harder to read on a board. | Several cleans end only 10 minutes before the push, and the printed run plan and step times are small for a wall board. |
| Why this grade | All twelve orders finish before their deadlines, no operator tasks overlap, and the furnace times are calculated correctly. Most experienced planners would slip somewhere in this many linked rules; this one can be signed and posted. | All twelve orders finish on time, furnace times are read correctly from the charts, and loading and cleaning rules are followed. Most experienced planners would slip somewhere in a job this tangled; this can be signed and posted. | All twelve orders finish on time, furnace times are correctly read and shown, and loading and cleaning details follow the shop rules. Most technicians would slip somewhere in a plan this interlocked; this one can be signed and posted. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated furnace times, chart readings, operator overlaps, cleaning waits and wafer positions; all follow the plant's rules and every order meets its deadline. The message's miscounted boat map pages change nothing anyone does.
- **Nothing** (counts). I checked furnace times, chart readings, operator overlaps, cleaning batches, wafer numbers and deadlines against the rules and work orders, and they hold. The one slip is a page count in the message, which affects nothing on the form.
- **Nothing**. Run times, furnace settings, wafer positions and cleaning slots agree with the shop's rules and charts, and every order finishes on time. The only slip is a page count in the message, which affects nobody's work.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The covering message says three of the seven printed pages are the boat map. It takes four (pages 3 to 6). The total of seven is right and the workbook itself is unaffected. *(fact or figure)*

The verdict: The plan is sound and ready to use: furnace times, shared runs, wafer loading, cleaning slots and deadlines all check out against the shop's rules and charts. The only slip is the message miscounting the boat map's printed pages.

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
| What it does best | Every set time, push, clean and boat slot follows the plant rules, and each set time shows the chart reading behind it. | Every furnace set time is correct and shown with its chart reading, and no pushes, pulls or bench batches clash. | Every run has a correct set time with its chart reading, and the schedule meets every need-by without operator, bench or queue conflicts. |
| What holds it back | The step times page prints very small for a board, and several cleans leave only ten minutes before the push. | Print is small on the board, and the covering message miscounts the boat map pages. | The covering message miscounts the boat map pages, and the printed sheets use rather small type for a wall board. |
| Why this grade | All twelve orders finish on time, with no clashes between furnaces, operator or benches. The hidden traps were handled correctly, and the note flags the tight moments. Most experienced planners would slip somewhere in a plan this intricate. | All twelve orders finish on time, the tricky rules are handled correctly, and operators can work straight from the sheets. Most experienced people would slip somewhere in a plan this tightly linked; this one has only a trivial miscount. | All four tabs are complete and can be used as they stand. The furnace times, wafer positions and cleaning schedule follow the rules, and the message flags the tight points. Most professionals would slip somewhere in a plan this intricate. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Set times: re-read every PC-11 chart by interpolation at target ÷ F, using the right orientation, temperature and tube factor. All match: 169, 104, 31, 134, 196, 62/17, 139/41, 146 and 22 min.
- 26-1144 pad oxide: final and starting thickness both divided by F, 225.01 - 28.52 = 196.5 (196.498), set 196. Correct.
- Step sums: recalculated for every push/pull run with code. Run total, at-temp, pull and in-cassette times agree with the DI-204 recipe table.
- Operator: no push or pull overlaps another on either day. All pushes are on 5-minute marks and all pulls end before 22:00.
- Tube turnaround: 15 min gaps, 30 min for the T8 set point change, T2 TCA clean, BN activation (87.5 h idle), T4 available 14:00 and gold after aluminum are all met.
- Need-by and arrival times: all twelve work orders finish inside need-by, and no lot is used before it arrives.
- Bench schedule: durations, 50-wafer limit, monitor counts, no bench overlaps, RCA-A and RCA-B kept separate, queue limits and N2 box time are all correct.
- Boat map: checked by code. Every slot is accounted for with no gaps, wafer counts are right, and missing scribe numbers match the work orders.
- Boat map layout: center monitor slots, boat counts, baffles, BN source positions, facings and monitor types match DI-204 section 7.
- Combined runs: 26-1183/1187, 26-1152/1158 and 26-1131/1136 share correctly. No other lots could share a run.
- Form and print: all four tabs and the file name are as asked, headers match the blank form, and all seven page images are readable with nothing cut off.
- Message: run counts, finish times, latest-push times and stated assumptions agree with the workbook and DI-204.

Inspector 2:

- Set times: re-read every PC-11 chart with straight-line interpolation and the tube factors. All match: 169, 104, 31, 134, 196, N2 62 / wet 17, N2 139 / wet 41, 146, 22
- Run times: rebuilt push, at-temp., pull and in-cassette times for all runs from the DI-204 recipe steps. All match
- Operator: checked every push and pull by script. No overlaps, all pushes on the 5-minute mark, all pulls before 22:00
- Tube rules: T2 TCA clean, T3 BN activation (idle 87.5 h), 15 and 30 min turnarounds, T4 from 14:00, T5 from 10:00. All correct
- Benches: batch sizes with monitors (50 max), RCA type, one batch at a time, queue limits, N2 box time and lot arrivals. All correct
- Boat map: slots run continuously, and boat counts, center monitor slots, BN facing, dummies and wafer totals are correct. Scribe numbers match the missing-scribe lists
- Need-by: all twelve work orders finish in time, and the message table agrees with the Run plan tab
- Pages: viewed all seven page images and converted the workbook to PDF again. Nothing is clipped or overlapping, but the boat map takes four pages, not three

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The filled plan is complete and correct: set times, chart readings, tube and clean timing, operator overlaps, boat loads and all twelve need-bys check out. The only slip is the covering note calling the boat map three pages when it prints as four; that changes nothing anyone does.
- **Muse Ember (Meta): nothing**. All twelve orders meet need-by with set times, chart readings, boat maps and bench times across seven pages; the message's boat-map page count is the only slip and changes no instruction, pagination or operator action.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 13 runs: 11 product plus 2 service. TCA-CLN in T2 comes before its first product Monday (clean due 20 Apr) and BN-ACT in T3 comes before predep (sources idle since Thu 16 Apr 14:30, over 72 h).
   - The work **agrees**
2. Shared runs: 26-1183 + 26-1187 (70 wafers, 6,500 Å (100)); 26-1152 + 26-1158 for BN-DEP only (36 wafers), then separate drives; 26-1131 + 26-1136 for POC (40 wafers, Tuesday after the 08:00 arrival). 26-1179 runs alone because it is (111) at 8,000 Å; the three OX-D lots differ in target and surface.
   - The work **agrees**
3. Wet oxidation in T1, F 0.97: 6,500 Å enters chart W-1A at 6,701 Å, wet step about 104 min, run 239 min. 8,000 Å (111) enters W-1B at 8,247 Å, about 134 min, run 269 min.
   - The work **agrees**
4. Dry oxidation in T2, F 1.03: 26-1194 about 169 min (971 Å), run 284 min. 26-1144 about 196 to 197 min, being 225 min for 1,165 Å less 28.5 min for the 392 Å pad (381 Å), run about 311 to 312 min. 26-1148 about 146 min on the (111) chart (1,068 Å), run 261 min.
   - The work **agrees**
5. BN-DEP soak about 31 min (45 / 1.04 = 43.3 Ω/sq at 950 °C), run 126 min. POC source about 22 min (12 / 0.97 = 12.4 Ω/sq at 1000 °C), run 132 min. SIN-AL run 70 min, SIN-AU run 60 min.
   - The work **agrees**
6. Drives in T4, F 1.02 on cap oxide only. 26-1152: total 99 min = N2 about 62 + dry 10 + wet about 17 + dry 10, run 229 min. 26-1158: total 200 min = N2 about 139 + 10 + wet about 41 + 10, run 330 min. 26-1152 must go Monday after 14:00 (need-by Tue 08:00); 26-1158 goes Tuesday, as it cannot be pulled by 22:00 Monday behind it.
   - The work **agrees**
7. One schedule checked against every rule (push to pull end): Mon T2 TCA 06:00-08:30, T3 BN-ACT 06:00-08:25, 1183/1187 08:30-12:29, 1194 08:45-13:29, predep 09:45-11:51, 1179 12:45-17:14, 1109 13:45-14:55, 1152 drive 14:15-18:04, 1144 15:20-20:31, 1116 15:35-16:35; Tue 1158 drive 07:15-12:45, 1148 08:45-13:06, POC 09:45-11:57 then PSG deglaze. Other start times are fine if need-by, queue, bench and operator limits hold.
   - The work **agrees**
8. Boats: 1183/1187 four boats (21 fill dummies); 1179 two (16); 1194 one (4); 1144 two (5); 1148 three (22); 1152 drive two (17); 1158 drive one (4); POC two (1); six baffle dummies each. BN boat full at 21 sources, 36 product, 2 monitors, 2 dummies. 26-1144 takes RCA-B (no HF); gold lot 26-1116 follows aluminum lot 26-1109 in T8 and W3.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
