# Calculate KOH etch times for three wafer lots

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 12586 of [Semiconductor Processing Technicians](../../../jobs/51-production/51-9141.00-semiconductor-processing-technicians/README.md)

> **O\*NET task:** Calculate etching time based on thickness of material to be removed from wafers or crystals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/51-production/51-9141.00-semiconductor-processing-technicians/12586-everyday-calculate-thursdays-wafer-etch-times/README.md).

| What was asked | Work out how long each of 31 silicon wafers must sit in a chemical etch bath to reach its target thickness, and schedule the two-day run. |
|:---|:---|
| Employer (invented) | Chisholm Wafer Services, Enid, OK |
| To hand over | Excel etch time sheet |
| Time a person needs from scratch | **4 hours** (three estimates: 3.5, 4, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joyce Franklin <joyce.franklin@chisholmwafer.com>  
> **To:** Otis Weaver <otis.weaver@chisholmwafer.com>  
> **Date:** Tuesday, February 17, 2026, 9:12 AM  
> **Subject:** FW: our box of wafers + time sheet please!
>
> Otis, this one's yours, job CWS-2614. Their PO, Bryan's thickness readings, the Tank 2 log and the KOH work instruction are in the job folder. Send me the Excel file and I'll pass it along today.
>
> Joyce
>
> ---
>
> **From:** Guadalupe Chapman, Salt Fork Sensors  
> **To:** Joyce Franklin  
> **Subject:** our box of wafers + time sheet please!
>
> Hi Joyce!
>
> Glad the box made it, I had visions of it sliding around the back of the truck the whole way to Enid. 31 wafers, three lots, all on PO 26-0117.
>
> Could you have whoever runs the KOH send me the etch time sheet before anything goes in? Excel is great. I need it for all three lots, every wafer, with how much silicon comes off, how long it's in, and the clock times. I'll print it for the binder.
>
> Days we talked about: the 110s and 115s tomorrow (Wednesday), the 125s Thursday. Still good for us.
>
> Oh, and Alejandra Simmons is driving over Wednesday! She wants to watch the finish etch on the 110s, both batches of it if there's more than one, and she has to be back on the road by 4:30. So please run the 110s ahead of the 115s. Can you put at the top of the sheet what time she should be there? She'd like to be standing at the tank when the first ones go back in, not sitting in your lobby since breakfast.
>
> One more thing. Wafer 09 in the 110s came back from the polisher wedgy. Run it with the others anyway, just mark it and tell me how thin and how thick we should expect it to end up, so I can warn the dicing folks.
>
> Thank you!! Tell Otis the pecans are from my aunt's tree.
>
> Guadalupe

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CWS-2614\_incoming\_thickness.xlsx](inputs/CWS-2614_incoming_thickness.xlsx) · Excel workbook, 7 KB
- [KOH\_tank2\_bath\_log.xlsx](inputs/KOH_tank2_bath_log.xlsx) · Excel workbook, 8 KB
- [SaltFork\_PO\_26-0117.pdf](inputs/SaltFork_PO_26-0117.pdf) · PDF, 46 KB
- [WI-ETCH-014\_KOH\_cavity\_etch.docx](inputs/WI-ETCH-014_KOH_cavity_etch.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CWS-2614\_KOH\_time\_sheet.xlsx](output/CWS-2614_KOH_time_sheet.xlsx) · Excel workbook, 24 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Joyce,
>
> The KOH etch time sheet for CWS-2614 is ready to forward to Guadalupe. It covers all 31 wafers and prints on six letter pages. Wafer lines give silicon to remove, minutes in KOH and finish clock times, and load times are by dipper (group of up to six).
>
> **I need her OK back today.** Her PO says nothing goes in KOH until she approves the sheet, and the first 110s load at 7:30 tomorrow morning. There is a sign-off line on page 1, or an email from her is fine.
>
> **For Guadalupe:**
> - **Alejandra:** She should arrive at 3:00 PM Wednesday.
>   - The first 110s go back in at 3:11 and the second batch at 3:41.
>   - The last 110 is out at 4:05, so she can leave by 4:30.
> - **110 wafer 09 (the wedge):** Expect about 26.4 µm at the thinnest, on the flat side, and 33.9 µm at the thickest, opposite the flat. The average should be about 30.1. Her tolerance is 27 to 33, so die near those two edges will be out. No other wafer is expected out of tolerance at any gauge point.
> - **110 wafer 06:** Bryan noted a small edge chip outside the pattern, and she may not know about it. If it broke through the nitride, KOH will enlarge it. I'd check it under the scope before it goes in.
>
> **Run days:**
>
> | Day | Parts | First in | Last out |
> |---|---|---|---|
> | Wednesday | 110s, then 115s | 7:30 AM | 5:04 PM |
> | Thursday | 125s | 7:30 AM | 1:13 PM |
>
> **What could move the times:**
> - **Morning rate check:** The times use this morning's rate, 65.41 µm/h corrected to 80 °C. A new coupon runs at 6:00 each morning. If it is more than 2% off, I have to redo the times before loading, and Alejandra's arrival would shift. Please get me a number where we can reach her early Wednesday.
> - **Finish times:** These are planned from incoming thickness. Each wafer's final minutes will come from its measured thickness after the rough etch, so expect small changes on the day.
>
> Please thank Guadalupe for the pecans.
>
> Otis
>
> File: output/CWS-2614_KOH_time_sheet.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Times, wafer readings, visitor arrival and wedge warning all check out, and it prints cleanly. The one flaw is a prompt that appears only if Wednesday's test is off, and the note beside it gives the right step.
- **Nothing** (counts). All 31 wafers are there with correct times, the visitor's arrival time is right, and the wedged wafer is marked. The retest message only matters if tomorrow's check is off, and the note beside it gives the right step.
- **Nothing**. All 31 wafers, times, clock schedule, visitor arrival and wedge figures follow the shop's instructions and the readings. The stuck message on the rate page appears only if a test drifts, and the note beside it gives the right step.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the Rate page, if Wednesday's test coupon is over 2% off, the result always says to run another coupon. It never moves on to "type new rate below", and the repeat coupon has no row. A note beside it gives the right step. *(does not work)*

The verdict: The time sheet is correct and ready to send: etch times, clock times, the visitor's 3:00 PM arrival and the wedged wafer's expected thickness all check out. The one flaw is a Wednesday rate-check message that gets stuck, which does not change any times.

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
| What it does best | Every wafer has correct etch times and clock times, all driven from one rate cell, with the visitor's arrival time at the top. | Every wafer's times are correct and run off one rate cell, with the visitor's 3:00 PM arrival and the wedge warning on page one. | Every wafer has correct removal, etch and clock times, all driven by one rate cell, with the visitor's arrival time at the top. |
| What holds it back | The Rate page's result message keeps asking for another coupon after a large rate shift, with no row to record the repeat. | If a morning coupon is over 2% off, the result cell keeps asking for another coupon and gives no row for it. | The morning coupon check can keep saying "run another coupon", with no row for the repeat, so the operator must rely on the side note. |
| Why this grade | The times, batch order, visitor arrival and uneven-wafer forecast are all correct and follow the shop's written procedure. It prints cleanly, leaves room for actual readings, and recalculates if the morning test changes. The only slip is harmless. | All 31 wafers are timed correctly under the shop's own rules. The customer's questions are answered up front, it prints cleanly with write-in space, and the one flaw is minor with a note covering it. | All 31 wafers are correctly timed, the visitor gets a clear 3:00 PM arrival, and the wedged wafer's thin and thick limits are stated. It prints cleanly and recalculates if the rate changes. Only a trivial slip was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 31 wafers have correct removal amounts, minutes and clock times, with the visitor's arrival time and the uneven wafer clearly covered. The one fault is a status message in a rare case, and a note beside it gives the right instruction.
- **Nothing** (counts). All 31 wafers, etch times, clock times, visitor arrival and the wedged wafer's range match the source files and shop rules. The one faulty prompt appears only if Wednesday's test is off, and a nearby note covers it.
- **Nothing**. All 31 wafers have correct removal amounts, etch minutes and clock times. The visitor's arrival time and the wedged wafer's range are right. The one misleading status message appears only if a morning test fails, and a note beside it explains what to do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. If Wednesday's 6:00 AM test piece is over 2% off, the result cell always says to run another, even after the repeat is done and the new rate entered. It should then say to type the new rate; a nearby note does. *(does not work)*

The verdict: The time sheet is accurate and ready to send: all 31 wafers, the clock times, the visitor's arrival time and the wedged wafer's expected thickness check out. The one flaw is a Wednesday morning check message that gets stuck, with a correct instruction printed nearby.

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
| What it does best | Every wafer's etch time and clock time is right, follows the shop's work instruction, and recalculates from one rate if the morning check moves. | All 31 wafers have correct etch times and clock times from one corrected rate, with Alejandra's 3:00 PM arrival at the top. | Every wafer's etch minutes and clock times are right, follow the shop's procedure, and recalculate from one rate if the morning check changes. |
| What holds it back | The morning rate-check cell keeps saying to run another test piece even after the repeat is done, though a nearby note covers it. | The morning rate-check cell keeps saying to run another coupon even after the repeat is done, though a nearby note covers it. | The morning rate-check cell keeps saying to run another test piece even after the repeat is done, though a nearby note covers it. |
| Why this grade | All 31 wafers are timed correctly, the visitor's arrival time tops page one, and the uneven wafer's thin and thick figures are given. It prints cleanly and flags the approval needed today. The one slip is harmless. | Every time follows the shop's written rules and checks out. The visitor's arrival and uneven wafer are answered plainly, and the sheet recalculates if the morning rate shifts. The message also flags the approval needed today. | All 31 wafers are timed correctly, the visitor's arrival time tops the page, and the uneven wafer's range is stated plainly. It prints cleanly and updates easily. Most technicians' sheets would be rougher or miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rate: RC-0217 average 64.0 µm/h at 79.6 °C, corrected at 5.5%/°C = 65.408 µm/h, 0.55% below RC-0213. Matches the sheet.
- All 155 gauge readings and 31 averages checked against the incoming file. They match, the voided 115-03 line is not used, and 115-07 is excluded.
- Dipper fill independently recomputed, sorted thin to thick, six at most, one part per dipper. All six dippers match.
- Rough minutes recomputed: 431, 435, 412, 417, 263, 267. All match.
- Planned diaphragm after rough, finish minutes to the nearest half, and total minutes recomputed for all 31 wafers. All match.
- Clock times checked: first in 7:30, rough pulls 30 min apart, 30 min to finish start, last out 5:04 PM Wednesday and 1:13:30 PM Thursday. All within the limits.
- Alejandra's times checked: finish starts 3:11 and 3:41, last 110 out 4:05, arrive 3:00 PM. Correct, and she can leave by 4:30.
- Wedge wafer 110-09: 26.39 to 33.89 µm, average 30.13. Matches. No other wafer goes outside tolerance at any gauge point.
- Bath limits checked: 88 + 31 = 119 wafers (limit 150), 17 days old on Thursday (limit 21), 23 wafers in the tank on Wednesday (limit 24). All fine.
- All six page images viewed: letter landscape, legible, nothing clipped, with write-in space for measured diaphragm, actual times and initials.
- Recalculated the workbook with changed morning rates (63.5, 67.5, and Thursday-only 63.3). Minutes, clock times, arrival time and wedge text update correctly.
- Entered morning coupons in the Rate tab. In-tolerance coupons give the right message. A Wednesday coupon over 2% gives a message that never clears (see mistakes).
- Message claims checked against the PO, the work instruction and the workbook. No wrong figures found.

Inspector 2:

- Recomputed the rate from RC-0217: 64.0 µm/h x (1 + 5.5% x 0.4) = 65.408 µm/h, 0.5% below RC-0213. Matches.
- Compared all 31 wafers' five-point readings with the incoming file. All match, including the valid re-run for 115-03 and the absence of 115-07.
- Recalculated averages, dipper sort and fill, rough minutes, post-rough diaphragm, finish minutes, totals and clock-out times for all 31 wafers in code. All match.
- Checked work instruction limits: 7:30 first load, 30 min between rough pulls, 30 min from rough pull to finish start, 23 wafers in tank (max 24), out by 5:30 PM. All met.
- Checked bath limits: 17 days old on Thursday (limit 21), and 88 + 31 = 119 wafers (limit 150). Correct.
- Checked wedge wafer 110-09: 26.4 µm at the flat (B), 33.9 µm at T, average 30.1 µm. Correct.
- Checked every other wafer's five points against its tolerance. None falls outside, so the claim in the message holds.
- Checked Alejandra's visit: 110s run first, finish etches start at 3:11 and 3:41 PM, last wafer out at 4:05 PM. Arrival at 3:00 PM and leaving by 4:30 both work.
- Checked dates and weekdays, PO tolerances, customer sign-off line, and write-in space for measured diaphragm, actual times and initials. All present and correct.
- Viewed all six page images: letter landscape, one page per sheet, nothing cut off or overlapping.
- Entered trial morning coupons and new rates in LibreOffice. Minutes, clock times and arrival time recalculated correctly, but the Wednesday result message has a dead branch (reported below).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Etch rate at 80.0 °C is 1.090 µm/min. Coupon RC-0217 (02/17) averages 64.0 µm in 60 min at 79.6 °C = 1.0667 µm/min; corrected by 5.5% per °C x 0.4 °C. It is 0.5% below the corrected 02/13 check (1.096), inside the 2% limit.
   - The work **agrees**
2. Dippers, filled thin to thick by five-point average: SF-110 D1 = 04, 08, 02, 10, 06, 01; D2 = 12, 05, 09, 03, 07, 11. SF-115 D1 = 09, 03, 11, 05, 01, 08; D2 = 12, 04, 10, 02, 06. SF-125 D1 = 05, 08, 02, 04, 07, 01; D2 = 06, 03. Wafer 115-03 uses the re-run reading (520.6 µm), not the void one; 115-07 was never received.
   - The work **agrees**
3. Rough etch times, (thinnest average - target - 20 µm) / rate, rounded down: SF-110 431 and 435 min; SF-115 412 and 417 min; SF-125 263 and 267 min.
   - The work **agrees**
4. Planned finish times run from 18.5 to 24.0 min, each wafer (average - rough removal - target) / rate to the nearest half minute. SF-110: 04 18.5, 08 19, 02 20, 10 20.5, 06 21.5, 01 22.5; 12 19, 05 19.5, 09 20, 03 21, 07 22.5, 11 24. SF-115: 09 18.5, 03 19.5, 11 20.5, 05 21, 01 22.5, 08 23.5; 12 19, 04 20, 10 20.5, 02 22, 06 23. SF-125: 05 18.5, 08 19, 02 19.5, 04 21, 07 21.5, 01 22.5; 06 19, 03 20.5.
   - The work **agrees**
5. Total silicon removed is average minus target: 490.2 to 500.2 µm for SF-110 (about 450 to 459 min in KOH), 469.5 to 479.6 µm for SF-115 (431 to 440 min), 306.9 to 313.6 µm for SF-125 (282 to 288 min).
   - The work **agrees**
6. Wednesday schedule that fits, earliest start: SF-110 D1 in 07:30, rough out 14:41, finish 15:11 to about 15:34; D2 in 07:56, out 15:11, finish 15:41 to 16:05; SF-115 D1 in 08:49, out 15:41, finish 16:11 to about 16:35; D2 in 09:14, out 16:11, finish 16:41 to 17:04. Rough pulls are 30 min apart, all out before 17:30. Thursday: SF-125 in 07:30 and 07:56, rough out 11:53 and 12:23, all out by about 13:14. Small offsets are fine if the rules hold.
   - The work **agrees**
7. Alejandra should arrive shortly before 15:11 Wednesday, about 3:00 PM. Both SF-110 finish etches end by about 4:05 PM, ahead of her 4:30 departure.
   - The work **agrees**
8. Wafer 110-2604-09 averages 526.14 µm (522.4 to 529.9). Timed on its average it ends about 26.3 µm at B and 33.8 µm at T, both outside 30 ± 3 µm. No other wafer is expected out of tolerance. Bath reaches 119 of 150 wafers and day 17 of 21, so no bath change is needed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
