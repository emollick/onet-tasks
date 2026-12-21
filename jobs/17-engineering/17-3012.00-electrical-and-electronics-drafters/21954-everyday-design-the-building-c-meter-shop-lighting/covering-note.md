Latoya,

Sheet E-2.1 is finished, as the DXF and a 24x36 PDF plotted at 1/4" = 1'-0", and the LP-C schedule is updated in the same Excel file. My initials are in Drawn By. Checked By and the seal are blank.

**Lighting**

| Room | Luminaires | Calc fc | Target fc |
|---|---|---|---|
| 101 Meter shop | 14 C90 | 51.2 | 50 |
| 102 Parts storage | 6 D90 | 21.7 | 20 |
| 103 Supervisors | 6 A30 | 42.8 | 40 |
| 104 Crew / break | 6 A30 | 36.3 | 30 |
| 105 Corridor | 3 B20 | 11.3 | 10 |
| 106 Restroom / lockers | 8 F10 | 17.8 | 15 |
| 107 Electrical | 2 E35 | 22.5 | 20 |
| 108 Electronics bench | 10 A30 | 58.3 | 50 |
| 109 Instrument storage | 2 E35 | 22.5 | 20 |

- **Power:** The building total is 1,954 W against an allowance of 2,224.8 W. Rooms 107 and 109 run over their own allowances, which Section 5.5 permits.
- **Daylight:** Only 108 reaches the 75 W trigger. It has two dimmed zones on one photosensor.

**Circuits**

| Ckt | Serves | VA |
|---|---|---|
| 1 and 3 | Meter shop, alternating luminaires | 420 and 426 |
| 5 | 102 | 375 |
| 9 | 103 to 109 | 745 |
| 11 | Exterior, through TC-1 | 78 |

- Circuits 13 and 15 stay spare, and 7 is untouched.
- The phases are within 4.2% of average. Panel demand drops from 47.2 A to 43.4 A.

**Please check these**
1. **Room 109:** It has shelves on one wall and no aisles, so I left off the 0.70 shelving factor. If you want it applied, change the two E35s to E55s in the same spots. That gives 24.8 fc and adds 30 W.
2. **Meter shop:** 51.2 fc is only 2% over target. Two rows of seven keep the fixtures clear of the monorail and the room under its own allowance.
3. **Circuit 11:** Each W30-EM needs an unswitched hot from the line side of TC-1, or its battery sits uncharged while the clock is off. The sheet shows 3 #12 plus ground. The clock itself is not changed.
4. **My assumptions:** The standards don't give exit sign height (7'-6" to bottom) or wall control height (4'-0" to top of box), so I set both. The sheet date is 8/13/2026, so change it if you want the issue date.

I moved some room names, door numbers, equipment labels and one EXIT mark so they read clear of the new work. No architectural linework or ceiling grid moved. The background is screened, and the DXF is set to plot with monochrome.ctb.

Files are in output/:
- C2611_E-2.1_Lighting_Plan.dxf
- C2611_E-2.1_Lighting_Plan.pdf
- LP-C_Panel_Schedule.xlsx

Dmitri
