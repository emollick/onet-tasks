# ST-300 spindle sensor: build review notes

**Tuesday, October 13, 2026, 10:00. Marburg Instrument Company, Cincinnati, conference room B**
Present: Linda Hicks, Gabriel Fowler, Austin Li, Sean Powell, Sara Le. Notes: L. Hicks

**Where we are**
- Sensor dies, interface dies and ceramic packages are all in stock, enough for a 12-piece prototype build of the sensing element, part 40417.
- Board 40382 rev B is at fab. The package pinout is frozen. Sean's list is final.
- The build is on the bonder the week of October 19. Nothing can be bonded until Austin has a layout.

**Decided**
- Both dies and the VREF capacitor go in the one cavity.
- +a on the sensor die points toward lead 1. That puts it along the spindle axis once the board is in the housing.

**Action item 1. Owner: Sara. Due Friday, October 16, noon.**

Do the assembly layout for 40417, rev X1: place the two dies and the capacitor in the package, and route every wire. Follow WI-418 and the two die sheets. Placement is your call inside those limits.

Hand over:
1. `40417_X1.dxf`, the assembly layout drawing on our B border, with everything WI-418 section 5 calls for
2. `40417_X1.pdf`, the plot of the same sheet
3. `40417_X1_wires.csv`, the wire file for the bonder

Title block: "LAYOUT, SENSING ELEMENT" / "1-AXIS, LCC-28".

Gabriel checks the drawing and sets up the die attach from it. Austin programs the bonder from the CSV, so the two have to match.

**Files**
- `40417_connections.xlsx`: pinout, inside nets, parts (Sean)
- `MX2140_die_sheet_revC.pdf`: sensor die
- `TA7312_bare_die_sheet_r1p2.pdf`: interface die
- `die_pad_coordinates.csv`: pads for both dies, same numbers as the sheets
- `BTC-28C450-07_package.pdf` and `BTC-28C450-07_top.dxf`: package
- `WI-418_revF.docx`: layout rules
- `BORDER_B_15X.dxf`: border and layers

Next review: Tuesday, October 20, 10:00.
