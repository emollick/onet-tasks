The H-14 package is finished: an 8-sheet drawing set, the plate DXF, the probe and wire workbook, and a one-page cover note to Vikram. The head has 66 probes, all from free stock. The probe coordinates match across the drawings, the DXF and the workbook.

**Different from what we were given**
- **Frame wire to add:** J3-4 is dead, so J3-3 would carry the full 9.5 A return, and it is good for 7.5 A. Miguel needs to run 16 AWG black from TB-G to J3-11 before step 25. No other head uses that pin.
- **Step 22:** K2_NO is at 120 VAC and was assigned to a 30 VAC meter channel. I moved it from MA12 to MB02.
- **Steps 4 and 29:** the frame grounds 485_REF for H-12, which would short out the isolation step 4 measures. I put a UR1 relay contact in that line. Vikram closes it for step 29 only.
- **Step 14:** the counter reads CLKO instead of the crystal pin, because a probe and coax could stop the crystal.
- **Step 24:** BRK_GATE can't be probed. MA08 can show that the brake switches, but not the gate voltage itself.
- **Step 30:** the brake has to stay ON at power-down, or LOAD1 can't drain the 24 V bus. Vikram should confirm on the first board that the bus gets under 2 V.

**Before Friday and Monday**
- **Homer's zero:** the DXF zero is the center of pin A, as DS-07 calls for. His blank file used the plate corner. Pin A is at 8.000, 1.900 from that corner.
- **Thin spot:** probes 59 and 60 leave only .011 in. of plate between their holes.
- **Spare probes:** this head uses the last free H187, S075 and S050 probes. Lead time is three weeks, so order spares now.
- **Reducers:** Miguel needs two 22 AWG reducers for P3. They aren't on the stock sheet.

**My assumptions**
- The drawings are dated 4-16-26 and show J. Walker as drawn by. The checked box is blank.
- Sheet 2 shows the pin faces with the head turned over on the bench. A small key shows them right side up.

Files are in /work/output:
- H-14_drawing_set_RevA.pdf
- H-14_plate_RevA.dxf
- H-14_probe_and_wire_lists_RevA.xlsx
- H-14_cover_note.docx
