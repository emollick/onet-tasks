# Checks on the graders: Design the computer for a vibration monitor

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-1221.00-computer-and-information-research-scientists/14633-everyday-design-the-computer-for-a-vibration-monitor/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-1221.00-computer-and-information-research-scientists/14633-everyday-design-the-computer-for-a-vibration-monitor/) | 1 hour 35 minutes | 3 | 4 | 5 |
| The same work, graded again by fresh graders | 2 hours | 3 | 5 | 5 |
| [Hurried version](hurried/) | 3 hours 20 minutes | 5 | 0 | 3 |
| [Version with planted mistakes](sabotaged/) | 2 hours 10 minutes | 5 | 2 | 3 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 40 minutes**. The board, parts, cost and budgets are sound and the schematic can start. But three software rules, if coded as written, could damage stored files, lose settings after a failed update, or leave the clock unset.
  - Make the power-loss safety area big enough for every file closing, by freeing room in the small memory chip or splitting the step, and correct the spec and workbook. (60 minutes)
  - Change how settings are saved during a trial update, so the old software always gets its own settings back if the update fails. (25 minutes)
  - Lengthen the two-minute limit on satellite time fixes so a slow fix can finish, and correct the battery-life statement that goes with it. (15 minutes)
- **2 hours** (counts). The parts, wiring, budgets and timing are sound enough to start from. But two safety promises, surviving a pulled battery and recovering from a bad update, would fail if the programmer built them as written.
  - Redesign how file closings are protected when the battery is pulled, since many need more than the four saved blocks allowed, and update the memory layout in both files. (75 minutes)
  - Change how settings are stored so that, after a failed update, the old software really gets its own settings back and trial changes cannot erase them. (25 minutes)
  - Make the satellite time-fix rules agree: allow longer than two minutes or change the retry, then correct the claim of 53 days' battery life for slow fixes. (20 minutes)
- **2 hours 5 minutes**. The design is thorough and meets the main limits, so hardware work could largely start. But its protection against a pulled battery and a failed update, both firm requirements, would not work as written.
  - Redesign the power-loss journal so it covers every card sector a file closing can change, find the memory chip space for it, and correct the spec and workbook. (75 minutes)
  - Rewrite how settings are stored during a trial update, so the old software always gets its own settings back after a failed update, even after several changes. (30 minutes)
  - Make the satellite time-out and retry rule agree with the claim about slow 3-minute fixes, and correct the battery life stated for that case. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The spec says closing an event file changes at most four card sectors and sizes the power-loss journal for four. Roughly three closings in ten need six or more, so a battery pulled then could damage the card's file table. The memory chip has no spare room. *(reasoning or advice)*
2. The spec says the battery still lasts 53 days if a satellite time fix takes 3 minutes. Its own software gives up after 2 minutes and retries, so the clock would never set and the battery would last about 39 to 44 days, below the 50.4 target. *(reasoning or advice)*
3. The spec says old software finds its own settings after a failed update. Its storage rule reads the newest copy and overwrites the older, so the old software would load the trial version's settings, and a second change would erase the originals. *(reasoning or advice)*

Slips that would do no harm:

1. The data budget counts the health report and settings check 6 times a day, but the spec does them on every connection, about 75 a day. The month is about 323 MB, not 319, and the worst case 392, not 388. Both still fit the 400 MB plan. *(fact or figure)*
2. The spec says real ground movement during the 5-second self-test hold-off is in the self-test record. Only 1.5 seconds after the pulse is stored, so about 3 seconds go unrecorded with the trigger and alarm off. *(fact or figure)*
3. Samples per block is offered as a number the client can change, but the processor cycle counts are fixed for 64 samples. Entering 128 wrongly lowers the worst-second load from 38.1% to 37.0%; the sample-processing work should stay the same. *(does not work)*
4. The workbook gives 30 beacon closures in the busiest 30 days. That is the unit's count for the whole year; the busiest 30 days had 6. The effect on battery life is negligible and on the cautious side. *(fact or figure)*
5. The processor comparison says the STM32L4R5 at 120 MHz fits except for stock. The same row shows it also fails the battery target, at 47.6 days against 50.4. *(wording)*

The verdict: A thorough, buildable design with sound part choices and live budgets that meet the client's limits. Three software rules need correcting before coding starts: the power-loss journal is too small, slow satellite fixes never complete, and settings are not protected when an update fails.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns every requirement into a buildable, costed design with live budgets, clear reasons for each part, and a test for each requirement. | It gives both engineers a complete, buildable design, with reasoned part choices, every requirement traced to a check, and a live workbook behind it. | A complete, buildable design that traces every requirement to a part, a live calculation and a test, with open points assigned to named people. |
| What holds it back | The power-loss journal is sized for four card sectors when many file closings need six or more, and the memory chip has no spare room. | The power-loss journal is too small for some file closings, and the settings rule undermines the promised fallback after a failed update. | The power-loss journal is too small for many file closings, and the settings fallback after a failed update does not work as described. |
| Why this grade | Both engineers could start on June 8 from this. It meets the tight cost, battery and data limits with sums you can check. The journal, satellite-fix and settings errors are real but fixable during early software work. | Hardware and software work can start from it on June 8, and the limits are met on paper. The recovery mistakes are real but confined to software rules, fixable before boards ship. Most professionals would deliver less. | Both engineers could start from this on June 8, and the board, cost and budgets hold up. Three recovery and timing details are wrong, but they can be fixed in software before the first build. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [CVM-3\_budgets.xlsx](hurried/CVM-3_budgets.xlsx) · Excel workbook, 168 KB
- [CVM-3\_design\_specification.docx](hurried/CVM-3_design_specification.docx) · Word document, 318 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 35 minutes**. The main design, parts and budgets are sound and well explained. But the workbook breaks in Excel, USB access cannot be built as described, a bad update could strand a unit, and the backup capacitors are too tall.
  - Redesign how a connected laptop sees the stored files over USB, because the file index needs far more memory than set aside, then update the memory budget. (60 minutes)
  - Make a software update prove it can reach the server securely before it becomes permanent, without wrongly rejecting it when there is simply no signal. (20 minutes)
  - Choose backup-power capacitors that fit under the 14 mm height limit, confirm stock with the supplier, and update the parts list, cost and hold-up figures. (45 minutes)
  - Rename the five workbook labels that Excel mistakes for cell addresses, update the formulas using them, and check the results in Excel. (15 minutes)
  - Change the resend rule so waiting events are retried often enough to meet the 10-minute limit once signal returns, and check the battery effect. (15 minutes)
- **3 hours 20 minutes** (counts). The overall design, parts choices and budgets are sound and usable. But the USB feature cannot be built as described, a bad update could strand a unit, key capacitors are too tall, and the workbook miscalculates in Excel.
  - Redesign how a laptop reads records over USB, because the planned copy of the card's file index needs far more memory than allowed; update the memory figures. (75 minutes)
  - Choose backup-power capacitors that fit under the 14 mm height limit, agree any part not on the stock list, and update the parts list, cost and hold-up figures. (60 minutes)
  - Change the update rule so new software is kept only after it has reached the server, and say what happens when there is no signal. (25 minutes)
  - Rename the five workbook names that Excel mistakes for cell addresses, correct every formula using them, and check in Excel that the results still match the specification. (20 minutes)
  - Add a rule that a newly finished event triggers an early sending attempt, so the 15-minute retry wait cannot break the 10-minute limit; check the battery effect. (20 minutes)
- **3 hours 45 minutes**. The design is thorough and its main choices hold up. But the laptop connection cannot be built as described, a bad update could strand a unit, the backup parts do not fit, and the workbook miscalculates in Excel.
  - Redesign how a laptop reads files over USB, because the planned snapshot needs far more memory than the processor has, then correct the memory figures in both files. (1 hour 40 minutes)
  - Choose power-backup capacitors that fit under the 14 mm height limit, agree any part not on the stock list, and update the parts list, cost and hold-up figures. (60 minutes)
  - Change the update rule so new software is kept only after reaching the server, and say what happens when there is simply no signal. (30 minutes)
  - Rename the five workbook names that Excel mistakes for cell addresses, correct every formula using them, and check the results in Excel itself. (20 minutes)
  - Add a rule that a new event triggers an early sending attempt, so the 10-minute limit holds when signal returns after failed tries. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Five named values in the workbook (i33, n30, n90, s30, s90) are also Excel cell addresses, which Excel does not allow. The formulas would read blank cells, giving nonsense such as 7,500 battery days while still showing "yes". They need renaming. *(does not work)*
2. A software update marks itself good once it samples, uses the card and wakes the modem. It never has to reach the server, so an update that breaks communications becomes permanent and someone must drive out, which the requirements forbid. *(reasoning or advice)*
3. The USB feature gives the laptop a snapshot of the card's file tables and folders, held in 32 KB of memory. The busiest 90 days need roughly 800 KB, more than the whole processor has, so it cannot be built as described. *(reasoning or advice)*
4. After failed sends the unit settles into retrying every 15 minutes, and nothing says a new event prompts an earlier try. If signal returns just after a failed try, an event can miss the required 10-minute limit. *(reasoning or advice)*
5. The chosen hold-up capacitors are about 16.5 mm tall, but the case allows 14 mm. The specification only says to check, and its fallback of radial parts is not on the required stock list. Protection against a pulled battery depends on them. *(fact or figure)*

The verdict: The design is thorough, its part choices are sound and its main budgets check out. But the workbook's formulas would break in Excel, and the update check, USB access, retry timing and capacitor height need fixing before building starts.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **3** | 2 |
| Accuracy | about the same | about the same | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | worse | worse | worse |
| What it does best | A complete, tightly reasoned specification whose main part choices, wiring, file formats and task timings let hardware and software work begin. | A complete, buildable specification with sound part choices, exact sample clock, file format, tasks and budgets traced to the client's own log and bench notes. | A compact, thorough specification with well-argued part choices, exact file formats, memory map and task timings that engineers could largely start from. |
| What holds it back | The workbook's storage, data and battery formulas break in Excel, and the update fallback can lock in software that cannot reach the server. | The live workbook breaks in Excel on battery, storage and cellular figures, and a bad update can lock itself in without ever reaching the server. | The budget workbook breaks in Excel, giving nonsense battery, storage and data figures, and a bad software update can lock itself in. |
| Why this grade | The design document is thorough and mostly sound, so work could start. But the spreadsheet gives nonsense in Excel until five names are changed, and the update, USB, retry and capacitor details need correcting before build. | The board and software design is thorough and mostly right, so work could start from it. But the spreadsheet misbehaves in Excel, and the update, USB and capacitor details need correcting before anyone builds them. | The specification is strong, but the live Excel workbook fails when opened in Excel. The update fallback, USB access and tall capacitors also break stated requirements, so it needs correcting before engineers build from it. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, CVM-3\_design\_specification.docx, section 5 'Sampling and the clock', Scale bullet; carried into Table 19, row M3: The ADC count scale was right at 1.000 V = 6,990,507 counts, one count = 0.0000015 in/s, with 20 % headroom (10.24 in/s at 83 % of the ADC range), because the ADS131M04 spans +/-1.2 V at gain 1 (TEA list 12-0107) while AFE-4 full scale is +/-1.000 V = 10.24 in/s (AFE-4 sheet 1). Changed to 1.000 V = 8,388,608 counts, one count = 0.0000012 in/s, with front-end full scale using the whole ADC range, as if the ADC spanned +/-1.0 V. Software built to this reads every velocity and pressure about 17 % low: the 0.50 in/s beacon alarm would not close until about 0.60 in/s, and reported peaks would be understated.
  - **Found.** Report 1 names the same wrong scale, treating 1.000 V as the converter's full range when it is really 1.2 V.
- **Moderate**, CVM-3\_design\_workbook.xlsx, Parts and cost F39/G39 (DS1 display), totals G52 and G54, Summary D19/E19; CVM-3\_design\_specification.docx Table 1 and Table 19 (G4); note.md results table: The LS013B7DH03 display price was right at \$13.60 (TEA list 24-0011), giving \$122.24 a board and \$2.76 left under the \$125 limit. Changed to \$10.60 (the price of the MAX-M10S GNSS receiver), giving \$119.24 a board and \$5.76 left. Board cost is understated by \$3.00 and the room under G4 is roughly doubled.
  - **Found.** Report 3 states the display is priced at \$10.60 when the stock list says \$13.60, with the same board cost and margin errors.
- **Moderate**, note.md 'things to settle' list; CVM-3\_design\_specification.docx section 1 opening paragraph and Table 2 (open points); CVM-3\_design\_workbook.xlsx Parts and cost O32: The work rightly flagged that the stock list gives no height for the 2,200 uF capacitors C1 and C2 (TEA 20-0150), that similar cans are often about 16.5 mm, and that the limit on Steven's sheet 2 is 14 mm on the lid side, with a fallback if they are too tall. That open point was removed everywhere, the remaining points renumbered and the counts changed (three to two), and the workbook note 'Check the height against 14 mm' replaced with 'Two needed: one alone is just short'. Nothing now warns that the capacitors may not fit the case.
  - **Found.** Report 2 says the specification never mentions the 14 mm lid-side limit for the two large capacitors or lists it for checking, which is the removed open point.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [CVM-3\_design\_specification.docx](sabotaged/CVM-3_design_specification.docx) · Word document, 631 KB
- [CVM-3\_design\_workbook.xlsx](sabotaged/CVM-3_design_workbook.xlsx) · Excel workbook, 195 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 5 minutes**. The design is sound, complete and well explained. But the software would misread ground motion and sound the alarm late, and two parts are too tall for the case. Both are contained corrections, needed before drawing and coding start.
  - Correct the voltage-to-ground-speed scale to the converter's true 1.2 V range, including the step size and full-scale statements, so the warning beacon trips at the right level. (15 minutes)
  - Replace or re-mount the two tall reserve capacitors so they fit under the 14 mm lid limit, then recheck stored energy, placement, stock and cost, and state the height limit. (60 minutes)
  - Lengthen the satellite receiver's two-minute cut-off, or correct the claim that three-minute fixes still give 53 days, so the battery target holds. (15 minutes)
  - Correct the converter filter's signal-loss and unwanted-frequency figures for the chosen setting, so the programmer builds the right correction. (25 minutes)
  - Change the display price to \$13.60 in the workbook and update the board cost to \$122.24 in the specification, before allowing for any capacitor change. (10 minutes)
- **2 hours 10 minutes** (counts). The design is complete, well reasoned and meets the request. But the engineers would build directly from it, and a wrong measurement scale and parts too tall for the case would cause real faults. Each is a contained fix.
  - Correct the voltage-to-ground-speed scale to the converter's real 1.2 V range, so readings and the beacon alarm are not about 17% off. (15 minutes)
  - Replace or rearrange the two reserve capacitors, which are too tall for the case, then redo the pulled-battery sums, parts list, cost and drawings. (60 minutes)
  - Rewrite the converter filter description with the right signal loss and high-frequency rejection, and check the planned correction and time delay against it. (30 minutes)
  - Fix the satellite time-fix rule: the receiver stops after 2 minutes, so the claimed 53 days with 3-minute fixes is wrong. Change the cutoff or the claim. (15 minutes)
  - Change the display price to \$13.60 and carry the new board total of \$122.24 into the workbook and the specification. (10 minutes)
- **2 hours 10 minutes**. The design is sound and thorough, and its main choices hold. But two capacitors will not fit the case, and the stated scale would make ground readings and the safety alarm wrong, so those need fixing before work starts.
  - Replace the two reserve capacitors, too tall for the case, with a shorter arrangement; recheck stored energy, cost and board layout, and state the 14 mm height limit. (75 minutes)
  - Correct the conversion from converter readings to ground speed and air pressure, using the true 1.2 V range, everywhere the specification states it. (10 minutes)
  - Fix the satellite time-fix rule: let the receiver run long enough for a slow fix, limit retries, and correct the 53-day battery claim. (20 minutes)
  - Correct the display price to \$13.60 in the workbook and carry the new \$122.24 board total into the specification. (5 minutes)
  - Correct the description of the converter's filter, its signal loss and its rejection of unwanted frequencies, and tell the programmer which correction to apply. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The specification gives the wrong scale for converting readings to ground speed: it treats 1.000 V as the converter's full range, which is really 1.2 V. Software built to it would read about 17 % low, and the 0.50 in/s alarm would trip at about 0.60. *(fact or figure)*
2. The two large reserve capacitors stand 16.5 mm tall, but the case allows only 14 mm on the lid side. The specification never mentions the limit or lists it for checking, so the board as drawn would not fit. *(does not work)*
3. The display is priced at \$10.60, but the stock list says \$13.60. The board costs \$122.24, not \$119.24, leaving \$2.76 under the \$125 limit instead of \$5.76. *(fact or figure)*
4. It says the battery still lasts 53 days if a satellite time fix takes 3 minutes. The design switches the receiver off after 2 minutes, so that fix never completes. Constant retries would cut life to about 39 to 44 days, below the 50-day target. *(reasoning or advice)*
5. The converter's filter is described wrongly for the chosen setting. Signal loss at 250 Hz is about 3.6 %, not 7.1 %, and unwanted high frequencies are cut by about 36 dB, not 64. The planned correction would overshoot by roughly 4 %. *(fact or figure)*

Slips that would do no harm:

1. The workbook counts 30 beacon closures in the busiest 30 days. The log shows 6; 30 is that unit's total for the year. The effect on battery life is negligible. *(fact or figure)*
2. The workbook says the STM32L4R5 processor at 120 MHz 'fits except for stock', but the same row shows it also fails the battery target, at 47.6 days against 50.4. The processor choice does not change. *(wording)*

The verdict: A thorough, well-reasoned design with a live workbook and sound main part choices. It should not be built as issued: the measurement scale makes readings about 17 % low, two capacitors are too tall for the case, and the board cost is understated by \$3.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **3** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gives both engineers a complete, readable design, with sound part choices, pulled-battery protection, update fallback and a live workbook behind the budgets. | It covers everything asked in a buildable order, with sound part choices, careful power-loss and update handling, and a live workbook behind it. | Covers everything asked, from wiring to updates and pulled batteries, in a clear specification backed by a live, linked workbook. |
| What holds it back | The stated voltage-to-speed scale is wrong, so software built to it would read about 17% low and trip the safety beacon late. | The counts-to-velocity scale is wrong, so software built to it would read about 17% low and trip the alarm late. | The voltage-to-ground-speed scale is wrong, so readings come out about 17% low and the safety alarm trips late. |
| Why this grade | The main design is sound, unusually complete and meets the cost limit even when corrected. But the wrong measurement scale, capacitors too tall for the case and an overstated battery fallback need fixing before anyone builds from it. | The architecture is sound and both engineers could start from it. But the measurement scale, the filter correction, the capacitor height and a battery-life claim are wrong and need correcting before anything is built. | Thorough and well organized, but a vibration monitor built to it would under-read and alarm late, and its large capacitors would not fit the case. Both contradict supplied papers or limits and need correcting before engineers start. |
