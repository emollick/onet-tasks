The 40417 rev X1 layout is done: the drawing, its 15:1 B-size plot, and the 25-row wire file for the bonder. As drawn, it meets every WI-418 rev F limit and both die sheets. The wires in the drawing, the wire table and the CSV match each other and Sean's list.

**Placement** (mm from package center, lead 1 at top)

| Part | X | Y | Rotation from supplier sheet |
|---|---|---|---|
| MX2140 | -1.40 | -0.25 | 90° CCW, so +a points at lead 1 |
| TA7312 | 1.50 | 0.00 | 90° CCW |
| CREF | 0.20 | -2.50 | 0° |

**Tightest results**

| Check | Result | Limit |
|---|---|---|
| Die gap | 0.45 | 0.40 min |
| CA, CM, CB wires | 0.702, 0.700, 0.702 | 0.80 max |
| CA to CB length match | equal | within 0.02 |
| VREF to capacitor | 0.873 | 1.20 max |
| Longest wire (9, CSN) | 2.356 | 2.50 max |
| Steepest wire (22, VSSD) | 38.7° | 45° max |
| Closest wire pair (15 and 16) | 0.136 | 0.10 min |
| Lid clearance over the sensor cap | 0.45 | 0.30 min |

**For Gabriel**
- **Placement tolerance:** the title block allows ±0.05 and ±1°, which is too loose to guarantee the two TA7312 sense-wire limits.
  - If both dies shift the full 0.05 and one is turned 1°, the CA/CB mismatch reaches about 0.030 against the 0.02 limit.
  - Those wires could also reach about 0.83 against the 0.80 limit.
  - I suggest measuring both dies after cure and before bonding. Tighter placement at die attach would also work.
- **Epoxy fillet:** the dashed line 0.10 from the TA7312 and CREF is my reference line, not a supplier figure. The note keeps the fillet under 0.35, off the sensor die and off the capacitor's top plate.

**For Austin**
- Wires 1 to 6 stitch onto gold bumps on TA7312 pads 16 to 21. The WI-418 CSV format has no row for bumps, so they need to be programmed separately.

**Before issue**
- I entered "S. LE" as drawn by, since this is Sara's action item, and left the drawn date blank. Once the date is added in the DXF, the PDF needs replotting. Checked and Released are blank, as WI-418 requires.
- I checked the DXF with software but not in AutoCAD. Please open it there once before release.

Files are in output/:
- 40417_X1.dxf
- 40417_X1.pdf
- 40417_X1_wires.csv
