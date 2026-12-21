# Design the computer for a vibration monitor

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › everyday assignment for O\*NET task 14633

> **O\*NET task:** Design computers and the software that runs them.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the processor board and software architecture for a battery-powered construction vibration monitor, and hand over a build-ready specification with supporting calculations. |
|:---|:---|
| Employer (invented) | Eslava Creek Computing, Mobile, AL |
| To hand over | Word design specification and Excel workbook of parts and budgets |
| Time a person needs from scratch | **70 hours** (three estimates: 60, 70, 70) |
| Left for a person after the AI | **80 minutes**, so 98.1% of a person's time is saved (three judges: 70 minutes, 80 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Aaron Turner, Causeway Vibration Services  
> **To:** Albert Park <albert@eslavacreekcomputing.com>  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** The new monitor is yours, if you'll have us again
>
> Hi Albert,
>
> I hope the six of you are well. The CVM-2 you designed for us has had a good long run, and we're ready for the next one. Would you design the computer for the CVM-3, the board and the software that runs on it?
>
> Here is what I've attached:
>
> - our requirements, revision B
> - Liam's bench notes: cycle counts, currents and code sizes
> - Marvin Lawrence's stocked parts list from Theodore Electronic Assembly
> - Steven's sheet for the front-end board and the panel
> - last year's event log for the whole fleet
>
> I'd like two things back by Friday, May 29:
>
> 1. The design specification, as a Word document. Steven Rahman starts the schematic from it on June 8, and Wei Ellis starts the code the same day. They need the block diagram, the parts you chose and why, what connects to what, how memory is laid out, the tasks with their timing and priorities, what gets stored and in what format, and how the unit starts, updates, sends and gets through a pulled battery. Steven will do the pin numbers himself from the processor data sheet.
> 2. An Excel workbook behind it, with the board parts list and cost, and the budgets for memory, processor time, battery, storage and cellular data. Please leave the formulas live so Liam can change a number and see what happens.
>
> Everything in the requirements is settled on our side, so you can take it as written. If you have to assume something, just say so where it comes up.
>
> Thank you, Albert. The crews still talk about how the last one never quit on them, and I'm really glad it's you doing this.
>
> Warmly,  
> Aaron
>
> Aaron Turner  
> Causeway Vibration Services  
> Mobile, Alabama  
> 251-555-0148

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFE-4\_and\_panel\_interface.pdf](inputs/AFE-4_and_panel_interface.pdf) · PDF, 6 KB
- [CVM-2\_event\_log\_2025.csv](inputs/CVM-2_event_log_2025.csv) · CSV table, 2.2 MB
- [CVM-3\_bench\_notes.xlsx](inputs/CVM-3_bench_notes.xlsx) · Excel workbook, 11 KB
- [CVM-3\_requirements\_rev\_B.docx](inputs/CVM-3_requirements_rev_B.docx) · Word document, 39 KB
- [TEA\_stocked\_parts\_2026-05-04.xlsx](inputs/TEA_stocked_parts_2026-05-04.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CVM-3\_design\_specification.docx](output/CVM-3_design_specification.docx) · Word document, 631 KB
- [CVM-3\_design\_workbook.xlsx](output/CVM-3_design_workbook.xlsx) · Excel workbook, 195 KB

CVM-3\_design\_specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CVM-3_design_specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CVM-3_design_specification.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Aaron,
>
> Thank you, and please thank the crews. The design specification (17 pages, Word) and the Excel workbook behind it are ready. On paper the design meets everything in revision B, with three things below to settle. Nothing has been built or bench-tested yet, so the specification ends with a check for each requirement on the first boards.
>
> The board is built around the STM32U575 processor from Marvin's list. Unit 2-07 at the Terminal dock had the busiest stretch in the log, so I sized everything to it.
>
> | | Your limit | Design |
> |---|---|---|
> | Days on one battery | 50.4 (42 plus 20 %) | 56.9 |
> | Cellular data, busiest month | 400 MB | 319 MB; 388 MB if every file packs as badly as Liam's worst |
> | Parts for one board | \$125 | \$122.24 |
> | Processor busy, worst second | 50 % | 38 % |
> | Flash and RAM free | 30 % each | 50 % each |
> | Beacon contact closes | 100 ms | 41 ms |
>
> **Three things to settle.** None of them stops work on June 8.
>
> 1. **Can your server unpack the waveforms?** The data plan only works if they are sent packed with Liam's lossless routine; unpacked, the busiest month is 557 MB. I didn't have the server's interface, so section 11 says what the unit needs from it. Could Wei confirm by June 8?
> 2. **How tall is the 2,200 uF capacitor (TEA 20-0150)?** Marvin's list doesn't say. Parts like it are often about 16.5 mm, and Steven's limit is 14 mm. If it is too tall, shorter ones would have to come from off the list.
> 3. **Can Marvin add one small inductor, 2.2 uH, by July 17?** The processor needs it and it isn't on his list. I allowed \$0.30. Without it the unit still works, at about 53 days on a battery.
>
> **Two behaviors to know about**
> - The morning self-test shakes the geophones well past the normal alarm level. The beacon and trigger are held off for about 5 seconds while it runs.
> - Over USB, a laptop can read the files but not change them, so it can't damage a recording in progress.
>
> **Assumptions and checks**
> - My assumptions are marked where they come up in the specification, and most are in yellow in the workbook. The one Liam should measure first is the 60 seconds I allowed for each GNSS fix.
> - Liam also needs to supply the self-test limits for frequency and damping.
> - I worked from your papers, not the manufacturers' data sheets. Section 4 lists what Steven should check as he draws.
>
> Liam can change any blue number in the workbook, or pick another processor, and the budgets recalculate.
>
> Files are in output/:
> - CVM-3_design_specification.docx
> - CVM-3_design_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 80 minutes | 2 | 3 |
| Without it | 1 hour 35 minutes | 3 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The design is complete, well reasoned and meets the requirements on paper. However, the programmer would build three faults straight in, including one that could damage the card's file table when a battery is pulled.
  - Rework the safety journal so closing a file can change six or more card sectors, freeing space in the small backup memory, and update the specification and workbook. (50 minutes)
  - Let the satellite receiver search longer than 2 minutes before giving up, set a sensible retry interval, then recalculate and correct the battery-life claim for slow fixes. (20 minutes)
  - Tell the programmer to subtract the 7-sample filter delay when marking event starts, last crossings and peaks in the saved waveform files. (15 minutes)
- **1 hour 35 minutes** (counts). The parts, costs, budgets and layout are sound, and the board design can go ahead. Three software instructions would mislead the programmer, risking a damaged card, a short battery life or slightly misplaced event markers.
  - Resize the safety journal for closing a file: count every card sector that can change, find room in the small memory chip, and correct the specification and workbook. (60 minutes)
  - Lengthen the two-minute satellite search limit and slow the retries, so a three-minute fix can finish, then recheck the battery-life claim. (20 minutes)
  - Tell the programmer to subtract the filter's seven-sample delay when marking event starts, crossings and peaks in the saved files. (15 minutes)
- **2 hours 10 minutes**. The board, parts, cost and budgets are sound, so the schematic can start from them. But the programmer would build in a pulled-battery weakness, a battery-draining satellite retry and slightly late event markers unless three passages are corrected.
  - Redesign the safety journal so it covers every card sector changed when an event file closes, and find room for it in the full journal memory, in both documents. (1 hour 30 minutes)
  - Change the satellite-fix time-out and retry rule so slow fixes can finish without draining the battery, and correct the 53-day claim to match. (25 minutes)
  - Tell the programmer to shift event start, crossing and peak markers back seven samples, so they line up with the unfiltered waveform saved in each file. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The design says closing an event file changes at most four card sectors and sizes its safety journal for four. It can need six or more, so a battery pulled at that moment could damage the card's file table. The journal memory has no spare room. *(reasoning or advice)*
2. The specification says the battery still lasts 53 days if a satellite fix takes 3 minutes. Its own procedure gives up after 2 minutes and retries every 5, so the fix never completes and life falls to roughly 39 to 44 days, below the 50.4 required. *(reasoning or advice)*
3. Triggers and peaks are found in filtered data that runs 7 samples late, but the saved waveform is unfiltered. The programmer is never told to correct for this, so event start and peak markers in every file would be about 3.4 ms late. *(missing)*

Slips that would do no harm:

1. The workbook says the 1.0-second filtered buffer feeds the self-test, but the specification has the self-test capture 1.5 seconds. The capture needs the 4-second raw buffer or its own space, and there is plenty of free memory for that. *(reasoning or advice)*
2. The workbook gives 30 beacon closures in the busiest 30 days. The event log shows 6; 30 is that unit's count for the whole year. The effect on battery life is negligible and on the cautious side. *(fact or figure)*
3. The workbook says the STM32L4R5 processor at 120 MHz fits except for stock. The same row shows it also fails the battery target, at 47.6 days against 50.4. It is rejected either way. *(wording)*
4. In the event record drawing, the first and last crossing markers sit where the trace has not reached the trigger line. The true crossings are one cycle inside each marker. The text beside it is correct. *(layout or craft)*

The verdict: A thorough, buildable design with sound part choices and live budgets that meet the main limits. Before coding starts, fix the undersized file-table journal, the contradictory satellite-fix time-out and battery claim, and the uncorrected filter delay in event markers.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Chooses parts that meet every tight limit together, with live budgets behind them and enough wiring, timing and file detail to start work. | It turns every requirement into a specific, costed and checkable design choice, backed by a live workbook and an honest list of open points. | It gives both engineers a complete, reasoned design they can start from, tied to a live workbook that checks the main numeric limits. |
| What holds it back | The pulled-battery journal is sized for four card sectors when closing a file can need six, so a badly timed pull could damage the file table. | The pulled-battery journal is sized for too few card sectors, so the file-table protection it promises can fail until it is reworked. | The power-loss journal is sized for too few card sectors, so a battery pulled as a file closes could damage the card's file table. |
| Why this grade | Both engineers could start on June 8 from this. Parts, cost, battery and data plan hold up, and open points are named. The journal size, slow-fix claim and 3.4 ms marker offset need correcting, but none changes the main design. | Both engineers could start on June 8 from this. Parts, wiring, memory, tasks, file formats and recovery are all specified. The journal size, slow-fix claim and 3.4 ms marker offset need correcting, but none changes the main design. | It covers everything asked, chooses parts with evidence, and states its assumptions and open points. The three real mistakes are fixable in software or settings without changing the board, and most professionals' first issues would have more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The design is complete, meets the limits on paper, and the board work can start from it. But the programmer would build in a file safeguard that is too small, and a satellite timing rule that contradicts the battery claim.
  - Enlarge or restructure the pulled-battery safeguard so it covers every card sector that closing a file can change, and update the memory layout in both files. (50 minutes)
  - Make the satellite receiver's two-minute cut-off and retry rule agree with the claim that three-minute fixes still give 53 days, and correct the battery figures. (20 minutes)
- **80 minutes** (counts). The design is thorough and both engineers could start from it. But the programmer would build a safeguard too small to protect stored files when the battery is pulled, and a satellite cut-off that contradicts the battery claim.
  - Rework the pulled-battery safeguard so it holds every card sector that closing a file can change, and update the small memory chip's layout in the specification and workbook. (60 minutes)
  - Lengthen the satellite receiver's two-minute cut-off, or correct the claim that three-minute fixes still give 53 days, so the rule and the battery figure agree. (20 minutes)
- **1 hour 30 minutes**. The design is complete, meets the limits and is sound enough to start the board. But the programmer would build in an undersized pulled-battery safeguard and a satellite timing rule that could drain the battery early.
  - Enlarge the pulled-battery safeguard to cover every card sector that closing a file can change, or split the steps safely, then correct the memory map, text and workbook. (60 minutes)
  - Make the satellite time-fix rule and battery claim agree: choose a workable give-up time and retry interval, recalculate battery life for slow fixes, and correct the 53-day statement. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The specification says the battery still lasts 53 days if each satellite time fix takes 3 minutes. But the software gives up after 2 minutes and retries every 5, so it would never get a fix and would last about 39 to 44 days, below the 50.4 target. *(reasoning or advice)*
2. The safeguard for a pulled battery holds four card sectors, said to be the most that closing a file changes. With the specified file names and folders it can be five or more, so the promise that the file table always survives whole fails. *(does not work)*

Slips that would do no harm:

1. The workbook enters 30 beacon closures for the busiest 30 days, citing the event log. The log shows 6 in that period; 30 is the unit's total for the year. The effect on battery life is negligible. *(fact or figure)*
2. The processor comparison says the STM32L4R5 at 120 MHz fits except for stock. The same row shows it also misses the battery target, at 47.6 days against 50.4. *(fact or figure)*
3. The event record drawing marks the first and last trigger crossings where the wave is still inside the trigger lines. The real crossings are about a cycle later and earlier. The written rule is correct. *(layout or craft)*

The verdict: A thorough, buildable design whose parts, cost, data and main battery figures hold up against the client's papers. Two things need fixing before coding: the battery reassurance for slow satellite fixes is wrong, and the pulled-battery file protection is sized too small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gives both engineers a complete, buildable design, with every requirement traced to a calculated result, a section and a test. | It turns the client's own measurements into a complete, buildable design, with live budgets and a test for every requirement. | It gives both engineers a complete, buildable design, with each requirement traced to a calculation, a section and a bench check. |
| What holds it back | The pulled-battery journal is too small for its own file scheme, and the slow satellite-fix fallback contradicts the two-minute timeout. | The pulled-battery journal is too small for some file closings, so its promise that the file table always survives is not fully met. | The pulled-battery journal is too small for the promise made, and the fallback battery life for slow satellite fixes is wrong. |
| Why this grade | The parts, budgets, memory map, tasks and file formats are ready to build from, and hidden traps are caught. Two real errors need correcting, but both are small design changes that leave the board and main results standing. | Both engineers could start on June 8 from this. It meets the limits, catches traps in the source papers and flags open points. The two real mistakes are software details that can be fixed without changing the board. | Part choices, budgets and live workbook are sound, and open questions are stated plainly. The two real mistakes sit in backup cases, can be fixed in software or settings, and don't stop the schematic or code starting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the busiest windows from the CSV: unit 2-07, 2,067 events / 20,317.5 s (27 May-25 Jun) and 5,473 events / 54,078.9 s (28 Apr-26 Jul). Both match.
- Recalculated the whole workbook in LibreOffice: 0 differences from the stored values and no formula errors. Changing the processor and GNSS time flows through to the Summary.
- Checked every BOM line (part number, price, stock, lead, temperature) against the TEA list. All match, and the total is \$122.24.
- Checked the bench cycle counts against Liam's sheet. All match.
- Re-derived battery life (56.9 days), cellular data (319 / 388 / 557 MB), storage (1,529 MB), worst second (38 %) and beacon time (41 ms). All hold.
- Re-derived the ADC rate, PLL, count scaling, sinc droop, alias rejection, +3V3A drop, reservoir energy and fuse I2t. All hold.
- Checked the WAV header offsets and the RAM, flash and FRAM maps. They add up with no overlaps.
- Checked the J1 pinout, panel connectors and placement against Steven's sheets. They match.
- Tested the 3-minute GNSS case against the receiver cut-off in section 5. They contradict each other.
- Counted the FAT32 sectors changed when an event file is closed, using the specified file name. This exceeds the journal's four-sector limit.
- Counted 2-07 events above 0.50 in/s in the busiest 30 days: 6, where the workbook says 30.

Inspector 2:

- Recomputed the busiest 30 and 90 days from the event log: unit 2-07, 2,067 events / 20,317.5 s and 5,473 events / 54,078.9 s. Both match, and every daily total on 'Log by day' matches the CSV.
- Checked every parts-list row against the TEA list for part number, price, shelf stock, lead and temperature. All match and the total is \$122.24.
- Recalculated the workbook in LibreOffice as issued and with changed inputs (48 MHz, H743, 120 days, 45-minute fixes, 1.31 events per connection). Budgets follow and there are no formula errors.
- Re-derived sample rate, PLL clock, ADC scale, sinc droop, alias rejection, high-pass settling, beacon delay and UTC hold. All agree with the specification.
- Checked flash, RAM and FRAM maps and the 512-byte WAV header offsets. All add up, with no gaps or overlaps.
- Checked the battery, cellular, storage and processor-time budgets and Table 4 against the bench notes. The figures agree.
- Compared the '3 minutes a fix' battery claim with the GNSS rules in section 5. They conflict.
- Counted the FAT32 sectors changed when an event file is closed and moved, against the four-sector journal. The journal can be too small.
- Counted unit 2-07 events above 0.50 in/s: 6 in the busiest 30 days, 30 in the whole year. The workbook uses 30 for the 30 days.
- Viewed all five figures and the 17 rendered pages. They are readable; the Figure 4 crossing markers are misplaced.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Processor: STM32U575VIT6Q. Two 421 KB application copies plus a 48 KB boot loader need 890 KB: 43% of 2 MB flash, but 87% of 1 MB, so L476 and F407 break the 30%-free rule. F407 (about 124 mW at best) and H743 (about 170 mW at best) also break the power limit. STM32L4R5 passes technically at 80 MHz but costs \$3.45 more, uses more power and has only 96 on the shelf with 14 weeks lead (enough for the first 60).
   - The work **agrees**
2. RAM: 129 KB static plus about 120 to 170 KB of sample ring, spectrum and card buffers, about 275 KB or 35% of 786 KB. The ring must cover 1.0 s of pre-trigger plus the 250 ms longest card stall (32 KB/s as int32). L476 (128 KB) and F407 (192 KB) cannot leave 30% free.
   - The work **differs, and the work is right**: Uses 395 KB, 50% free: a longer 4 s ring, more buffers and 15% growth. Still meets the 30% rule.
3. Sampling: ADS131M04 clocked from the 8.388608 MHz TCXO at OSR 2048 gives exactly 2,048 S/s (8,388,608 / 4,096). The 8.192 MHz part gives 2,000. The +/-1.0 ppm part drifts 3.6 ms in an hour, so a GNSS sync at least about every 80 minutes holds 5 ms; the +/-2.5 ppm part needs one about every 30 minutes.
   - The work **agrees**
4. Event load, 2025 log, unit 2-07: the busiest 30 days (ending 25 June) have 2,066 events and 20,313 s of record (span + 4 s), about 499 MB raw at 24.576 KB/s. That exceeds the 400 MB plan. Lossless packing brings it to about 275 MB typical, 339 MB at the worst-file ratio. Interval records add a few MB, depending on record size.
   - The work **agrees**
5. Storage: the busiest 90 days (ending 26 July) have 5,470 events and 54,065 s, about 1.33 GB raw or 0.73 GB packed. 128 MB NAND fails and eMMC is not removable, so the choice is the industrial 8 GB microSD, with power-fail protection.
   - The work **agrees**
6. Battery: 12 V x 12 Ah x 75% = 108 Wh. 42 days allows 107 mW and the 20% margin (50.4 days) allows about 89 mW. The design comes to about 70 to 75 mW at the battery, roughly 60 to 65 days, with U575 at 48 or 80 MHz sleeping between blocks, hourly GNSS fixes of about 45 s, modem in PSM, memory LCD and TPS62933. GNSS always on (about 164 mW), modem idling registered (about 135 mW), the OLED (about 116 mW) or the LM2596 (about 100 mW) each break it.
   - The work **differs, and the work is right**: 56.9 days, from more cautious assumptions: a 60 s fix every 30 minutes and one connection per event.
7. Processor time on the U575: about 2.6 M cycles/s continuous, 3.0 M in an event, about 4.9 M with sending. A TLS open is one 18.2 M cycle lump, so the busiest second is about 44 to 46% at 48 MHz, or 27% at 80 MHz, under the 50% limit. It must run below the sampling, trigger and storage tasks in a preemptive scheduler. Beacon latency with 64-sample blocks is about 31 ms + processing + 5 ms photorelay, under 40 ms against 100 ms.
   - The work **differs, and the work is right**: 38% at 80 MHz because it adds a USB copy and untimed work; 41 ms includes filter delays.
8. Board cost at 100: about \$117 (reasonable range \$110 to \$122) against \$125, including the \$11.30 allowances. The multiplexed ADS1256 and MCP3564 fail simultaneous sampling. The BG95-M1 UART is 1.8 V, so it needs the level translator.
   - The work **differs, and the work is right**: \$122.24 matches list prices; it includes antenna pigtails and a second reservoir capacitor, and stays under \$125.

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [14633-everyday](../../../../grader-tests/14633-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
