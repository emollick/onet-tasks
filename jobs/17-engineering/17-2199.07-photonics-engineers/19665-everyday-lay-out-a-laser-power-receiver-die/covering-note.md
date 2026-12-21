Ingrid,

The PPC-07A layout, check plot and grid calculation are ready for you and Andrew to look at. I checked the DXF against the DR-07 rev D layout and file rules and found no violations.

**What I picked:** M20 metal, 4 µm fingers (drawn) at 70 µm pitch, and a 2.00 mm aperture. That gives 0.565 W at 0.89 V at 85 °C, and 0.638 W at 0.99 V at 25 °C, at 1.20 W optical.

M40 comes out about 11 mW lower at its best pitch, because its 8 µm minimum line shades more than the thicker metal saves. With the spot 0.12 mm off center, the aperture still captures 99.4 % of the light and the die makes 0.562 W at 85 °C.

**Please look at these before it goes to Josiah:**
- **The mesa is not square like PPC-05.** It follows the bus and pads to cut dark current, which DR-07 allows. It is worth about 5 to 10 mW at 85 °C. A square mesa still makes 0.55 W, and only that one shape would change.
- **The fingers are at the M20 minimum line.** Rev D lowered it from 5 to 4 µm in March. Going to 5 µm, at about 80 µm pitch, would cost about 4 mW.

**For Thomas:** the yellow cell at the top of the Summary sheet is the optical power, and everything follows from it.
- **Not included:** power is at the die pads. I estimate the bond wires take another 4 mW or so.
- **Assumption:** emitter and contact resistance were only measured at 25 °C, so I held them constant to 85 °C.
- **Short links (1.50 W):** the most loaded wire carries about 0.18 A against its 0.30 A rating.

Files are in output/:
- PPC-07A.dxf
- PPC-07A_check_plot.pdf
- PPC-07A_grid_calculation.xlsx
