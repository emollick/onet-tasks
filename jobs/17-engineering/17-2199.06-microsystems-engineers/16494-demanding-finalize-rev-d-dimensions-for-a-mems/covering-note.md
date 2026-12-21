Delia, the Rev D layout, calc workbook and release memo are ready, and the layout can go to Owyhee as is. By calculation it meets every REQ-004 item across the process window except R5, the scale factor. That comes out at 27 fF/g, not 45.

**What gives:** R5. Nothing REQ-004 lets us change gives 45 together with the resonance and shock requirements. The noise limit and the recorders don't need it; output stays at 200 mV/g.

| Across the window | Limit | Rev C | Rev D |
|---|---|---|---|
| Resonance, front end running (Hz) | 2,350 ± 200 | 1,142 to 2,043 | 2,220 to 2,455 |
| Electronics noise (µg/√Hz) | 15 or less | up to 12.7 | up to 14.2 |
| Spring force ÷ electrical pull at the stop | above 1 | down to 0.61 | 1.30 or better |

**Why Rev C failed**
- **Resonance:** the springs sat in wide openings, where the etch takes more silicon and takes it unevenly. Rev D puts 4.0 µm trenches around every beam and widens the beam from 3.6 to 4.4 µm.
- **Shock:** the seven stuck units were held by the 3 V carrier, not by stiction. The calculation matches all twelve test results, with one survivor right on the line.

**Answers to the four**
- **Ryan:** no. Adding 0.7 fixes the average but leaves the spread at 1,900 to 2,828 Hz.
- **Ama:** no. At a 2.4 µm gap, every die could latch.
- **Jessica:** no coating. It wouldn't stop this kind of latching, and skipping it saves $6,800 and two weeks.
- **Heather:** yes, nothing changes at the recorders. No on keeping Rev C's noise: typical electronics noise goes from about 8 to 13.5 µg/√Hz, still inside the limit.

**What has to happen**
1. You send the DXF to Owyhee before noon Mountain on Friday the 24th.
2. Daniel revises R5 to "25 fF/g or better" before the file goes.
3. Ama changes the gain code from 4 to 6 at calibration.
4. Jessica repeats the powered drop test on the first Rev D parts. Hold sonde assembly until it passes, because the shock fix is calculated, not yet tested.

The two Rev C sondes in the Placer Ridge test hole can latch the same way. If one does, it stays at the rail until its power is cycled.

Files are in output/:
- LC7_RevD_layout.dxf
- LC7_RevD_calc.xlsx
- LC7_RevD_release_memo.docx
