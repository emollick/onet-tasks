**MEMO**

**To:** Samantha Patterson, Detection Electronics
**From:** Brenda Chavez, Director, Detection Electronics
**Date:** Monday, February 9, 2026
**Re:** DB-4417 modification for the Series 8 line rate

Samantha,

We are moving the flake sorter to 4,400 lines per second, on new machines and on the 64 Series 7 machines already out there. The two detector channels have to get faster and quieter at the same time, on the board we have. I need a modification plan I can release to the kit team.

The limits and the rework rules are in DSR-0812. The schematic, BOM, harness drawing, photodiode data, approved parts, Minh's notebook pages and measurements, and the summer head log are in the folder. So is last week's email thread, in which everyone has an answer and no two agree.

By Friday, February 13, send me:

1. **Modification plan (Word, 8 pages at most).** Page one is for me and Caleb: what we change, what we get, what we don't get, and what you need decided. After that, each channel: what limits it today, what you are changing and why, and the predicted performance against every limit in DSR-0812. Give a plain yes or no, with the reason, to each proposal in the thread and to Minh's two recommendations. Tell Piotr what is behind his clamp faults. Include the rework steps in the order the kit tech should do them.

2. **Calculation workbook (Excel).** Noise, bandwidth and DC limits for both channels, present and modified. Show that your model matches what Minh measured before you use it to predict anything. Keep the inputs where I can change them and see the result move.

3. **Marked-up schematic (PDF).** Every change to the board, harness and head in red on one sheet, with part numbers and values.

The plan also needs a table for Malia: what she should read at TP1 to TP4 on a good modified board, dark, at 25 °C, with pass limits, and anything she has to do differently from her usual routine.

If a limit can't be met, say so and tell me what you recommend. I would rather hear it now than from Toledo.

Brenda
