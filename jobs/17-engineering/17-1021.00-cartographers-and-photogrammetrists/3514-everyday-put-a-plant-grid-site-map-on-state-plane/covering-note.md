Rachel,

The State Plane base map, Figure 2 and the coordinate table are ready. All 45 locations on Russell's log are in both the table and the DXF. The tie fits well, and Edward's check points agree with it.

**Plant grid to State Plane**
- **PM-4 is dropped.** With all six monuments in the fit it was off by 0.33 ft, over our 0.10 ft limit. Edward found the post leaning and the concrete cracked.
- **Final fit:** it uses PM-1, 2, 3, 5 and 6, and the largest residual is 0.02 ft. The scale is 0.999934, and plant north is 31.29° west of grid north.
- **Check points:** MW-3, MW-7, MW-10 and the two building corners miss by 0.06 ft or less. The limit is 0.20 ft.

**Elevations**
- **1994 elevations:** plant datum plus 660.12 ft gives NAVD88. The three bench marks agree within 0.02 ft.
- **2003 elevations:** the log calls these NGVD29, but the driller got them from the plant bench marks using note 3 on P-101. I reversed that step and applied the same bench mark shift, which lowers them by 0.50 ft. MW-10 then matches Edward's elevations within 0.01 ft.

**Figure 2** is at 1 inch = 100 ft. The site and street frontage are about 980 x 877 ft, and the map window at 1 inch = 60 ft covers only 768 x 612 ft.

**When you send the files to Deepa**
- **Units:** she should insert the DXF at 0,0 at scale 1. If her software converts between international and US survey feet, the map moves about 4 ft. MW-1 should land at N 2117054.32, E 487291.76. A note in the drawing says this.
- **PM-4:** she should not use it for control. It is drawn at its plant grid position, and the actual monument is 0.42 ft away.
- **Plant grid layer:** it is in the DXF but turned off.
- **Input sheets:** the workbook has two extra sheets that feed the formulas. The log sheet is marked not for design because it still has the old plant coordinates.

**Please check**
- **Title block:** I put LH for drawn, RR for checked, and August 2026 for the date. Change the date if you want a specific day.
- **Base map labels:** I set the building and feature names level and moved some so they read clearly. The line work is only moved to State Plane, and the figure shows the fence dash-dot, as on P-101.
- **DXF in CAD:** I checked the file with DXF software but did not have AutoCAD or Civil 3D. Please open it once in CAD before it goes out.

Files are in output/:
- 26-041_base_SPC.dxf
- 26-041_Fig2.pdf
- 26-041_coordinates.xlsx
