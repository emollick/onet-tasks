# Prepare bench setup for studio clock order

[All jobs](../../../README.md) › [Production](../../README.md) › [Timing Device Assemblers and Adjusters](../README.md) › everyday assignment for O\*NET task 15018

> **O\*NET task:** Review blueprints, sketches, or work orders to gather information about tasks to be completed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a 32-clock work order, drawing, parts list and test log into a per-clock setup sheet and a stockroom pick list with shortages. |
|:---|:---|
| Employer (invented) | Verdugo Time Systems, Inc., Los Angeles, CA |
| To hand over | Excel workbook with bench setup sheet and pick list |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing; Gemini 4 Hydrogen: nothing; Muse Ember: nothing; Kimi K3.1 Pro: 5 minutes |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes, in 2 goes: the first was broken off because the service did not answer |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dana Tidwell <dtidwell@verdugotimesystems.com>  
> **To:** Jose Mendez <jmendez@verdugotimesystems.com>  
> **Date:** Tue, March 17, 2026, 10:42 AM  
> **Subject:** FW: WO 26-0318 released, Pacific Crest clocks
>
> Jose,
>
> This one's yours for op 10. I need the setup workbook by end of day tomorrow. Kenneth pulls Thursday morning.
>
> One Excel file, two tabs:
>
> 1. **Bench setup.** One row per clock, all 32. Put in everything Otis and Winona have to fit, set or adjust that changes between clocks: timebase board and C14, R22, U7, W2 lengths, jumpers, every switch position, zone dials, legend text, and the rail, segment and frequency settings. Give low and high limits as the meter will read them. They shouldn't have to open the drawing to look up a switch.
> 2. **Pick list** for Kenneth. Part number, description, bin, total to pull, split by WO line, and what's available. Where we're short, show how many, the PO and its due date, and which serials wait on it. Leave bench stock off.
>
> List any timebase boards going back to MRB under the pick list so he can pull those too.
>
> They work from paper, so both tabs have to print clean on 11x17. Call it WO_26-0318_Setup.xlsx.
>
> Dana
>
> ---------- Forwarded message ----------  
> **From:** Hassan Weaver <hweaver@verdugotimesystems.com>  
> **To:** Dana Tidwell  
> **Date:** Tue, March 17, 2026, 8:20 AM  
> **Subject:** WO 26-0318 released, Pacific Crest clocks
>
> Dana,
>
> 26-0318 is released. 32 clocks, five lines, one shipment on April 3. ECO-1187 applies. Package attached:
>
> - WO_26-0318.pdf
> - DWG_40217_RevF.pdf
> - BOM_40217_RevF.xlsx
> - ECO-1187.pdf
> - TP-022_RevC_Timebase_Adjust.docx
> - Timebase_Incoming_Log_40221-01.csv
> - Stock_Status_2026-03-17.xlsx (this morning's)
>
> Hassan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BOM\_40217\_RevF.xlsx](inputs/BOM_40217_RevF.xlsx) · Excel workbook, 11 KB
- [DWG\_40217\_RevF.pdf](inputs/DWG_40217_RevF.pdf) · PDF, 24 KB
- [ECO-1187.pdf](inputs/ECO-1187.pdf) · PDF, 3 KB
- [Stock\_Status\_2026-03-17.xlsx](inputs/Stock_Status_2026-03-17.xlsx) · Excel workbook, 11 KB
- [TP-022\_RevC\_Timebase\_Adjust.docx](inputs/TP-022_RevC_Timebase_Adjust.docx) · Word document, 39 KB
- [Timebase\_Incoming\_Log\_40221-01.csv](inputs/Timebase_Incoming_Log_40221-01.csv) · CSV table, 3 KB
- [WO\_26-0318.pdf](inputs/WO_26-0318.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO\_26-0318\_Setup.xlsx](output/WO_26-0318_Setup.xlsx) · Excel workbook, 23 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dana,
>
> WO_26-0318_Setup.xlsx is ready. The Bench setup tab prints on one 11x17 sheet and the Pick list on two. Both are set to landscape.
>
> **Three parts are short.** Every PO is due before the April 3 ship date. I gave the stock on hand to serials in build order, so the last clocks wait.
>
> | Part | Need | Available | Short | PO | Due | Serials waiting |
> |---|---|---|---|---|---|---|
> | 34025-236 flush gasket | 12 | 10 | 2 | PO-20852 | 3/18 | 118417, 118418 |
> | 61010-12 power supply | 10 | 8 | 2 | PO-20844 | 3/25 | 118431, 118432 |
> | 31240-G green 4.0 in digit | 24 | 20 | 4 | PO-20871 | 3/27 | 118432 |
>
> - **Tightest clock:** 118432 can't be finished until the digits land on Friday 3/27, and it still needs its 24 h run. That leaves one week. If PO-20871 slips, the single shipment is at risk, so it's worth a call to the vendor now.
> - **Power supplies:** The bin holds 14, but 6 belong to other work orders. Kenneth should take only 8.
> - **Gaskets:** These are due the day before the pull. If they're in by Thursday morning, Kenneth can pull all 12.
>
> **ECO-1187 is worked in.** The BOM and drawing still show the old values.
> - **LTC clocks (lines 1 and 4):** These get 52007-L32. The -L31 chips show as available in stock, but the ECO puts them on hold.
> - **Line 5:** R22 is 3.32k, and the segment limits are 342 to 378 mV.
>
> **Timebase boards:** TB26-0115 (+34.1 ppm) and TB26-0131 (+8.7 ppm) are outside the C14 range and go back to MRB. The kit uses the other 32 boards from TB26-0110 to -0144. TB26-0120 is already in MRB. That leaves four good boards in stock, and the next PO isn't due until 4/14.
>
> **Two things I worked out:**
> - The 24 h limit for line 5 is ±43 ms. That is ±0.5 ppm over a day.
> - Wire is 45 ft of each color, which is the cut length plus 10%, rounded up per the drawing.
>
> Stock figures are from the 7:45 AM report on 3/17, so anything allocated since then won't show.
>
> Jose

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

- **Nothing**. Checked against the drawing, change order, test procedure, board log and stock report, the settings, part quantities, shortages and rejected boards all agree. Both tabs are set up for 11x17 paper, so the stockroom and bench can use them.
- **Nothing** (counts). All 32 clocks have correct boards, parts, switch settings and limits, with the engineering change applied. Pick totals, the three shortages and the two rejected boards match the source files, and both sheets print cleanly.
- **Nothing**. Settings, part choices, quantities and shortages agree with the work order, drawing, change order and stock report. Both tabs are laid out to print clearly, so the stockroom and bench can work from them as they are.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The setup sheet gives correct parts, switch positions and meter limits for all 32 clocks, including the late engineering change. The pick list has the right quantities, three shortages and two rejected boards, and both tabs print cleanly. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every clock's parts, switches and meter limits are correct, with the engineering change and the out-of-range timebase boards already worked in. | Every clock's board, parts, switches and meter limits are correct in one row, with the engineering change and out-of-range boards already handled. | Every clock's parts, switch positions and meter limits are correct, including the engineering change, skipped boards and loop terminations. |
| What holds it back | The bench sheet packs 42 columns onto one page, so the print is small for reading at the bench. | The bench sheet packs about 40 narrow columns onto one page, so the print is small for people working from paper. | The bench sheet packs 42 columns onto one page, so the print is small for people working from paper. |
| Why this grade | Settings, part counts, shortages and rejected boards agree with the drawing, change order, test log and stock report. It avoids the traps most people would slip on, and prints cleanly for the bench and stockroom. | The settings, part choices, shortages and rejected boards I checked against the source files were right, including traps many would miss. Both sheets print cleanly and can go straight to the bench and stockroom. | I checked settings, capacitor picks, quantities and shortages against the source files and found no errors. It catches the traps most people would slip on, and the stockroom and benches can use it as printed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Settings, capacitor choices, limits, quantities and shortages I checked agree with the drawing, change order, test procedure and stock report. Both tabs print cleanly on 11x17, so the stockroom and bench can work from them.
- **Nothing** (counts). Every clock's parts, switch settings and meter limits agree with the drawing, change order and test procedure. Pick quantities, shortages and rejected boards are right, and both tabs print cleanly for the bench and stockroom.
- **Nothing**. Settings, parts, quantities and shortages agree with the work order, drawing, test procedure, change order and stock report. The engineering change is applied, both tabs print cleanly, and rejected boards are listed. Staff can work from it directly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook gives correct boards, parts, switch positions and meter limits for all 32 clocks, and a correct pick list with the three shortages and two rejected boards. It prints cleanly on 11x17, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every board, capacitor, switch, jumper and meter limit for all 32 clocks is right, with the engineering change already worked in. | Every board, capacitor, switch, jumper and meter limit for all 32 clocks is correct, with the engineering change already worked in. | Every clock's parts, switches and limits are right, with the engineering change, out-of-range boards and allocated stock all handled correctly. |
| What holds it back | The setup sheet packs 42 narrow columns onto one page, so the print is small for people reading at a bench. | The bench sheet squeezes 42 columns onto one page, so the type is small and the switch rows take care to read. | The bench sheet packs 42 narrow columns onto one page, so the print is small for people working from paper. |
| Why this grade | The settings I checked against the source files were correct, including the traps: held chips, changed resistor, rejected boards and stock promised elsewhere. Shortages are tied to serials and dates, and both tabs print ready to use. | The settings and part counts I checked match the source documents. It catches the engineering change, rejected boards and allocated stock, and names the waiting clocks. Most experienced people would slip somewhere in this much detail. | The settings and quantities I checked against the source files were correct, including several easy traps. Shortages are tied to specific clocks and dates, and both tabs can go straight to the bench and stockroom. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 32 Bench setup rows in code from the WO, drawing, ECO-1187, TP-022 and the incoming log, then compared every column from line number to frequency limits: 0 differences.
- Timebase boards: 34 STOCK boards from TB26-0110 to -0144. TB26-0115 (+34.1 ppm) and -0131 (+8.7 ppm) are out of range, leaving 32. Serial pairing and C14 picks all match TP-022 Table 1.
- Jumpers, SW1, SW2 binary addresses 21-32 and 41-48, auto-dim, zone dials, and JP1 termination on 118402, 118404, 118406 and 118428: all correct.
- Limits: 11.90-12.10 V and 12.20-12.40 V rails, segment mV at ±5%, 10 MHz ±20 Hz and ±5 Hz, and 24 h ±43 ms (43.2 ms calculated): all correct.
- ECO-1187: 52007-L32 on lines 1 and 4, and 3.32k with 342-378 mV on line 5. Both are applied on both tabs.
- Pick list: exploded the BOM by line, including double faces. All 61 part numbers are present with none extra, and the line splits and totals match. Bench stock is left off.
- Bins, descriptions, units and available quantities match the stock report for all 61 parts.
- Shortages recalculated: 34025-236 short 2, 61010-12 short 2, 31240-G short 4. POs, due dates and waiting serials are correct, and there are no other shortages.
- Wire: 486 in cut length plus 10% is 44.55 ft, which rounds up to 45 ft of each color. Correct.
- Formulas for total, pull and short trace correctly and the stored values agree.
- Print: both tabs are set to 11x17 landscape. Rendered as 1 page plus 2 pages, with no clipped or overlapping text, and the header row repeats on the second Pick list page.
- Message claims (dates, shortages, four good boards left, TB26-0120 already in MRB) checked against the inputs: all true.

Inspector 2:

- Rebuilt all 32 Bench setup rows in code from the work order, drawing, ECO, TP-022 and incoming log, then compared every cell: no differences apart from 43 being written as ±43.
- Timebase boards: recomputed ppm from TP3 and took STOCK boards in serial order. The 32 board-to-clock pairings and C14 values match, TB26-0115 (+34.1) and TB26-0131 (+8.7) are correctly sent to MRB, and 4 good boards are left.
- SW1, SW2 (address and auto-dim), JP1 to JP3 and zone dials checked against drawing Tables 1, 2, 3 and 7, including the page images: all correct, with termination only on 118402, 118404, 118406 and 118428.
- Limits checked: rail 11.90-12.10 V and 12.20-12.40 V, segment ±5% with the ECO value for line 5 (342-378 mV), frequency ±20 Hz and ±5 Hz, 24 h run ±43 ms (0.5 ppm x 86,400 s = 43.2 ms): all correct.
- ECO-1187: 52007-L32 on lines 1 and 4, and 71332-1F (3.32k) on line 5, are applied on both tabs. 52007-L31 is left on hold.
- Pick list: exploded the BOM by unit, face, digit and colon for all five lines. All 61 kitted parts are present with the right quantities, line splits, bins, descriptions and available stock, and bench stock is left off.
- Wire: 486 in cut length plus 10% is 44.55 ft, rounded up to 45 ft of each color: correct.
- Shortages: only 34025-236 (2), 61010-12 (2) and 31240-G (4) are short. The POs, due dates and waiting serials are correct in build order.
- Formulas for total, pull and short quantities traced: correct.
- Print: rendered to PDF at 11x17 landscape. Bench setup fits 1 page and the Pick list 2 pages with a repeated header, with nothing clipped or overlapping.
- Claims in message.md checked against the files and the workbook: all hold.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. All 32 clock setups, 61 pick-list parts, shortages, ECO-1187 updates, timebase board pairings, and MRB rejections match the work order, drawing, test procedure, incoming log, and stock status, and all three 11x17 pages print cleanly.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Both tabs are complete and correct against the work order, drawing, ECO-1187, BOM, stock report and incoming log: C14 choices, board pairing, switches, jumpers, zones, limits, quantities and the three shortages all reconcile, and both tabs print clean on 11x17.
- **GPT-6.1 Terra (OpenAI): nothing**. The workbook provides the per-clock settings, pick quantities, shortages and MRB boards, and both tabs print cleanly on 11×17 paper.

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Both tabs check out against the drawing, ECO, stock and procedure. The 24-hour drift limit is rounded from ±43.2 to ±43 ms, finer than the 1 ms test counter can resolve, so no clock's pass/fail changes.
  - It found one mistake that matters.
- **Muse Ember (Meta): nothing**. All 32 bench rows and 61 pick-list lines check against the work order, drawing with ECO-1187, TP-022, incoming log and stock status. Shortages, waiting serials, MRB boards and 11x17 print setup are correct, so it can be issued as-is.
  - It found no mistake that matters.
- **Kimi K3.1 Pro (Moonshot AI): 5 minutes**. Everything else needed for bench setup and kit pulling is present and printable. The free-run acceptance limit must be corrected first because the current value could reject a clock that meets TP-022.
  - In Bench setup, change AP35:AP38 from ±43 ms to ±43.2 ms so all four free-run clocks use TP-022’s full 24-hour acceptance limit. (5 minutes)
  - It found one mistake that matters.
- **GPT-6.1 Terra (OpenAI): 15 minutes**. The bench sheet omits the ribbon fit and gives a tighter run limit than specified; both can affect assembly or acceptance.
  - Add the W3 ribbon part for each clock and face to the bench setup. (10 minutes)
  - Correct the line 5 24-hour run limit to ±43.2 ms for all four clocks. (5 minutes)
  - It found 2 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Kimi K3.1 Pro (Moonshot AI), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Kimi K3.1 Pro |
|---:|:---|:---|:---|:---|:---|
| 1 | DeepSeek V4.1 Flash | The 24 h limit is stated as ±43 ms; TP-022 4.4/4.5 allows 0.5 ppm over 24 h, which is 0.5e-6 x 86 400 s = 43.2 ms. Rounding the limit down makes the sheet's tolerance slightly tighter than the procedure. | no | **not confirmed**: 0.5 ppm is 43.2 ms, but the counter is specified to 1 ms. 43 is the highest whole reading that passes, as the brief asked. | **confirmed**: AP35:AP38 contain ±43; 0.5 ppm across 86,400 seconds equals 43.2 ms, so the stated limit is tighter. |
| 2 | GPT-6.1 Terra | The bench setup omits the variable W3 ribbon-cable fit. In particular, it does not say which cable goes to each face of the double-face clocks. | yes | **not confirmed**: The brief's list of setup items omits ribbon cables. They are not in the Bench 1 fit operation, and the pick list gives lengths and quantities. | **confirmed**: No W3 assignment appears; Table 8 requires 81010-18 on face A and 81010-26 on face B. |
| 3 | DeepSeek V4.1 Flash | The 24 h drift limit for the four free-run clocks is shown as +/-43 ms. The limit TP-022 4.5 allows is +/-0.5 ppm over 24 h = +/-43.2 ms; 43 ms is 0.2 ms tighter than the spec, so a clock 43.1-43.2 ms out passes TP-022 but would be rejected against this sheet. Should read +/-43.2 ms (or 44 ms if rounded outward). | no | **not confirmed**: Same point as report 1. At 1 ms resolution, 43 passes and 44 fails; the suggested 44 ms would exceed the procedure's limit. | **confirmed**: Four free-run rows use ±43 ms instead of the TP-022-derived ±43.2 ms, potentially rejecting compliant clocks. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Timebase boards and C14 (TP-022 3.2-3.4): usable STOCK boards in serial order go to clocks in serial order; offset ppm = (TP3 - 10,000,000)/10. Clock=board TB26-xxxx/C14: 118401=0110/4.7 pF; 118402=0111/6.8 pF; 118403=0112/6.8 pF; 118404=0113/6.8 pF; 118405=0114/4.7 pF; 118406=0116/6.8 pF; 118407=0117/10 pF; 118408=0118/8.2 pF; 118409=0119/6.8 pF; 118410=0121/4.7 pF; 118411=0122/12 pF; 118412=0123/12 pF; 118413=0124/4.7 pF; 118414=0125/12 pF; 118415=0126/6.8 pF; 118416=0127/8.2 pF; 118417=0128/4.7 pF; 118418=0129/8.2 pF; 118419=0130/3.3 pF; 118420=0132/8.2 pF; 118421=0133/8.2 pF; 118422=0134/3.3 pF; 118423=0135/4.7 pF; 118424=0136/10 pF; 118425=0137/6.8 pF; 118426=0138/6.8 pF; 118427=0139/4.7 pF; 118428=0140/10 pF; 118429=0141/4.7 pF; 118430=0142/6.8 pF; 118431=0143/6.8 pF; 118432=0144/3.3 pF. C14 totals: 3.3 pF x3, 4.7 pF x8, 6.8 pF x10, 8.2 pF x5, 10 pF x3, 12 pF x3 (32).
   - The work **agrees**
2. Boards to MRB: TB26-0115 (+34.1 ppm) and TB26-0131 (+8.7 ppm) are outside +9.5 to +32.5. TB26-0120 is already in MRB (solder bridge). 0101-0109 are issued to other WOs. Last board used is TB26-0144.
   - The work **agrees**
3. SW1 positions 1-8 (1=ON): 118401-404 and 118427-428 = 10001010; 118405-406 (23.976) = 10111010; line 2 = 01001010; line 3 = 01000100; line 5 = 00001010. Position 8 is OFF to ship, ON only while setting VR2.
   - The work **agrees**
4. SW2 positions 1-7 are the NTP address in binary, position 1 = 1: 21 = 1010100 through 32 = 0000010 for 118407-418, and 41 = 1001010 through 48 = 0000110 for 118419-426; LTC and free-run all OFF. Position 8 (auto-dim) ON for lines 2, 3, 4 and OFF for lines 1, 5. Zone S3/S4: Los Angeles 1/4, Denver 1/6, Chicago 1/8, New York 2/0, London 3/1, Tokyo 5/4, line 3 all 1/4, lines 1, 4, 5 all 0/0.
   - The work **agrees**
5. Jumpers: JP1 1-2 (600 ohm) only on loop ends 118402, 118404, 118406, 118428, all others 2-3. JP2 1-2 on lines 2 and 3, 2-3 on lines 1, 4, 5. JP3 fitted on line 4 only.
   - The work **agrees**
6. R22, TP7 and U7 with ECO-1187: lines 1 and 4 1.87k, 640 mV (608-672); line 2 3.01k, 400 mV (380-420); line 3 2.49k, 480 mV (456-504); line 5 3.32k, 360 mV (342-378), not the drawing's 2.49k and 480 mV. Line 4 needs R22 and VR2 set on both faces. U7: 52007-L32 lines 1 and 4 (not L31), 52008-N44 lines 2 and 3, 52009-X20 line 5.
   - The work **agrees**
7. Rail TP1 12.00 V (11.90-12.10), line 4 12.30 V (12.20-12.40). TP3 9,999,980-10,000,020 Hz on lines 1-4 (2 ppm), 9,999,995-10,000,005 Hz on line 5 (0.5 ppm); line 5 24 h run within 43.2 ms (0.5 ppm x 86,400 s). W2 cut: line 1 and 5 18.5 in, line 2 11.5, line 3 9.0, line 4 18.5 face A and 27.0 face B. Bulk wire 486 in = 40.5 ft, +10% = 44.55, pull 45 ft each of red and black.
   - The work **agrees**
8. Pick list has 61 part lines. Shorts: 31240-G needs 24, avail 20, short 4, PO-20871 due 3/27, holds 118432; 61010-12 needs 10 (6 line 1, 4 line 5), avail 8, short 2, PO-20844 due 3/25, holds 118431 and 118432; 34025-236 needs 12, avail 10, short 2, PO-20852 due 3/18, the day before the pull, 118417 and 118418 if late. Other key totals: 31240-R 60, 31223-R 72, 31223-A 32, 40230-40 14, 40230-23 20, 35001-BK 26, 71249-1F 8, 71187-1F 10, 71301-1F 12, 71332-1F 4.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
