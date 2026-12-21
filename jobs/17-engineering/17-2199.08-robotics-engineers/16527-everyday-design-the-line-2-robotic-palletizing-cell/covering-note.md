Brian,

The cell layout (SK-2-131 Rev A, DXF and PDF) and the workbook are ready for Chidi. The design meets ES-114 Rev C and keeps up with the line on all five formats.

**Robot: Halvorsen HP-160/31 on the R300 riser, $78,050.** With the Tri-Rivers tool it comes to $116,650.
- **HP-160/31 without the R300:** on the floor plate it can't reach the B20 and C20 top layers. On the R600 it comes too close to the duct.
- **HP-300/31 on the R300:** it also passes, but costs $99,350.
- **HP-100/24 and HX-180/27:** neither passes on any riser.

| Format | Per pallet (today) | Load height, in. | Robot utilization (limit 85%) | Minutes per pallet |
|---|---|---|---|---|
| B40 | 50 (50) | 55.5 | 71.6% | 4.17 |
| B20 | 91 (78) | 57.5 | 68.1% | 4.55 |
| C20 | 45 (40) | 59.5 | 67.5% | 3.21 |
| K12 | 50 (50) | 55.5 | 42.2% | 3.33 |
| T40 | 16 (16) | 53.5 | 29.1% | 3.20 |

Zach will need to change the B20 and C20 counts in the WMS.

**For Chidi to decide**
- Is the deeper cell acceptable? ES-114 4.4 measures the curtain distance to the 8 in. lines only. The robot's base swing would then sit closer to the curtain than the 67.6 in. stopping distance. I applied that distance to the base swing too, so it is 68.5 in. from the curtain. The cost is that trucks drive about 110 in. past the curtain to reach a pallet. Read literally, 4.4 would let the cell move up to about 34 in. south.

**To confirm before ordering**
1. **Tri-Rivers:** can the tool pick a pair of C20 bags 28 in. across the bags? The quote says 28 x 26 in. but not which way the 28 runs. If it can't, C20 goes to single picks at 83.8%, which still passes.
2. **Doris:** can every T40 tray arrive with the printed face leading? I assumed so, and the display pattern depends on it.
3. **Zach:** is there enough time for the pallet swap? At his 3-minute worst case, T40 leaves 12 seconds and C20 leaves 13 to pull the full pallet and set an empty.

**Timing:** Halvorsen quotes 12 to 14 weeks. An order on 11/30 would deliver between about 2/22 and 3/8, before installation.

**On the drawing**
- Dakota's layers are unchanged. The H1–H3 boxes and the "area available" text are only masked where the cell goes.
- Plot from the layout tab "SK-2-131".
- Drawn-by, dates and approval are blank for you to fill in.

Files are in output/:
- SK-2-131_RevA_Line2_palletizing_cell.dxf
- SK-2-131_RevA_Line2_palletizing_cell.pdf
- Line2_palletizing_cell_patterns_rate_robot_check.xlsx
