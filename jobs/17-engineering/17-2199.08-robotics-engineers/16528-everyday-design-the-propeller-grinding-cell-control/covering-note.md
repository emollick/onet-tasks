Silvia, the PG-1 software design is done: a 15-page Word document and the five-sheet tables workbook. Nathan can start from them Monday. Sections 1 to 4 are written plainly for Heather's walk-through with Liam, and section 1 has a short table showing where each of his six adds is covered.

| Job | Discs 60 / 120 / 240 | Side A, min | Side B, min | Total, min |
|---|---|---|---|---|
| R-07, all blades (acceptance test) | 4 / 3 / 2 | 68.75 | 61.6 | 130.35 |
| R-05, blades 2 and 4 (Guadalupe) | 2 / 2 / 2 | 28.05 | 25.65 | 53.7 |

The Check numbers sheet has the same for every recipe. R-09 is an empty slot, so the cell refuses it. I also added odd cases for Nathan to try. For example, an E-stop on blade 3 of R-07 followed by "do it over" uses one extra 60 grit disc.

I ran the sequence in a simple computer model of the cell: every recipe, then thousands of made-up jobs with random stops, faults and power cuts. The disc counts matched, and I fixed several gaps it turned up. It is only a model; nothing has run on a PLC or the robot.

These points need an answer. Nathan isn't held up, because each has a working choice in section 9.

1. **Darnell:** Can the safety task also unlock the gate with the robot at the service position? As issued, it unlocks only with the robot at home or its servo power off. For now somebody has to press E-stop first.
2. **Heather and Guadalupe:** If she skips a blade in 60 grit, does it still get 120 and 240? I assumed yes.
3. **Darnell and Heather:** From a held cell, is it all right for the Gate request button to send the robot home after the horn, without Start? I assumed yes, so she can go look at the blade.
4. **Pamela:** Will her programs be named the way the controller's program select expects, for example PNS0020 calling GRIND_BLADE?
5. **Pamela:** What are the real times for robot ready, abort, pause, disc check and boot-up? They aren't on the I/O list, so I assumed them. They are yellow on the Parameters sheet.

My other decisions are listed in 9.2. I left "prepared by" off the document for you to fill in.

Files are in output/:
- PG-1_Software_Design.docx
- PG-1_Software_Tables.xlsx
