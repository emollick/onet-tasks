# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LB3\_Hydraulic\_Calculations.xlsx

[Open the file](output/LB3_Hydraulic_Calculations.xlsx) · Excel workbook, 212 KB

**Sheet: Summary**

| Hydraulic Calculations, Laurel Bluff Sector 3 |   |   |   |   |   |
|---|---|---|---|---|---|
| Hollis &amp; Crane Homes, Inc.  Job LB-3  \|  JVWB Project No. D-26-014  \|  Prepared to JVWB Developer Water Main Standards, July 2024, Amendment 1 |   |   |   |   |   |
| Check | Result | Limit | Margin | Status | Where |
| Peak hour, lowest lot pressure, psi | 35.9206 | 35 | 0.9206 | OK | Lot 158, at main floor elevation |
| Peak hour, highest velocity, ft/s | 0.3355 | 5 | 4.6645 | OK | Pipe P-1 |
| Fire flow, lowest residual, psi | 20.8362 | 20 | 0.8362 | OK | At J-10, with FH-5 flowing |
| Fire flow, highest velocity, ft/s | 9.6088 | 10 | 0.3912 | OK | Pipe P-8 |
| Static, highest pressure in a main, psi | 108.745 | 150 | 41.2554 | OK | Slate Hollow Cove, 4 in. main |
| Hydrant spacing, longest, ft | 495 | 500 | 5 | OK | EH-2217 to FH-1 |
| Lot to hydrant, longest, ft | 284 | 300 | 16 | OK | Lots 181 to 183 to FH-7 |
| Storm and sanitary crossings, least clearance, ft | 1.63 | 1.5 | 0.13 | OK | C-1, under the 30 in. storm |
| Lots above 80 psi static | 35 |   |   |   | Individual PRV on each; see PRV Lots |
| 12 in. justification (4.4) | Result | Limit | Margin | Status | Note |
| 8 in. main throughout: residual at FH-5, psi | 16.745 | 20 | -3.255 | FAILS | 8 in. does not meet Table 3-1 |
| Best of the shorter 12 in. options: residual at FH-5, psi | 19.6129 | 20 | -0.3871 | FAILS | All 9 shorter options fail |
| Adopted, 12 in. to Quarryman Court: residual at FH-5, psi | 20.8362 | 20 | 0.8362 | OK | P-1, P-2, P-3 |
| 12 in. main adopted, ft | 757 |   |   |   | Connection 1 to Quarryman Court |
| Basis |   |   |   |   |   |
| Demand: 68 lots at 300 gpd, plus irrigation at 15 and 20 gpm. Maximum day factor 2.0, peak hour factor 3.5. |   |   |   |   |   |
| Supply: flow test FT-26-003 at both connections, static HGL lowered 15.9 ft to the tank low operating level (3.2). Both connections open in every run (3.3). |   |   |   |   |   |
| Fire flow: 1,500 gpm at one hydrant at a time, added to maximum day demand. |   |   |   |   |   |
| Junction elevations are finished grade on the street centerline, from the Road Profiles table. |   |   |   |   |   |
| Every result sheet is live. Each one solves the network with Newton's method on two loops: Loop A runs between the two connections and Loop B is Chert Ridge Loop. The iterations are to the right of the pipe results. Change a length, size, C value or demand and the results update. |   |   |   |   |   |
| Each result sheet checks itself: flow balance at every junction and head closure around both loops. |   |   |   |   |   |
| At peak hour S-2 is negative: the Connection 1 static HGL is 0.34 ft higher, so a small flow passes through the sector into Sector 2. |   |   |   |   |   |
| Contents |   |   |   |   |   |
| Sheet | Section 3.7 item |   |   |   |   |
| Demand | Demand table |   |   |   |   |
| Supply | Supply curves |   |   |   |   |
| Junctions | Junction table |   |   |   |   |
| Pipes | Pipe table |   |   |   |   |
| Peak Hour | Peak hour results and pressure by lot |   |   |   |   |
| Fire FH-1 to Fire FH-8 | Hydrant runs: junction pressures, pipe flows and velocities |   |   |   |   |
| Fire Summary | Summary of the eight hydrant runs |   |   |   |   |
| 12-inch Justification | 8 in. failure run and every shorter 12 in. option |   |   |   |   |
| Static by Lot | Static pressure by lot |   |   |   |   |
| Hydrant Coverage | Spacing and lot coverage, Section 6 |   |   |   |   |
| Crossings | Crossing clearances, Section 4.7 |   |   |   |   |
| Material Schedule, PRV Lots, Takeoff | Purchasing quantities, same as the plan |   |   |   |   |

**Sheet: Demand**

| Demand Table |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. Section 2. Blue text is input. Lots go to the nearest model junction on the address street (2.3). |   |   |   |   |   |   |
| 300 | gpd per lot, average day (2.1) |   |   |   |   |   |
| 2 | Maximum day factor (2.1) |   |   |   |   |   |
| 3.5 | Peak hour factor (2.1) |   |   |   |   |   |
| Lot | Address street | Front sta. | Junction | Average day, gpm | Maximum day, gpm | Peak hour, gpm |
| 142 | Laurel Bluff Drive | 10+74 | J-1 | 0.2083 | 0.4167 | 0.7292 |
| 143 | Laurel Bluff Drive | 11+62 | J-1 | 0.2083 | 0.4167 | 0.7292 |
| 144 | Laurel Bluff Drive | 12+50 | J-2 | 0.2083 | 0.4167 | 0.7292 |
| 145 | Laurel Bluff Drive | 13+38 | J-2 | 0.2083 | 0.4167 | 0.7292 |
| 146 | Laurel Bluff Drive | 14+27 | J-3 | 0.2083 | 0.4167 | 0.7292 |
| 147 | Laurel Bluff Drive | 15+15 | J-3 | 0.2083 | 0.4167 | 0.7292 |
| 148 | Laurel Bluff Drive | 16+03 | J-4 | 0.2083 | 0.4167 | 0.7292 |
| 149 | Laurel Bluff Drive | 16+86 | J-4 | 0.2083 | 0.4167 | 0.7292 |
| 150 | Quarryman Court | 12+12 | J-9 | 0.2083 | 0.4167 | 0.7292 |
| 151 | Quarryman Court | 13+08 | J-9 | 0.2083 | 0.4167 | 0.7292 |
| 152 | Quarryman Court | 14+02 | J-9 | 0.2083 | 0.4167 | 0.7292 |
| 153 | Quarryman Court | 14+98 | J-10 | 0.2083 | 0.4167 | 0.7292 |
| 154 | Quarryman Court | 16+16 | J-10 | 0.2083 | 0.4167 | 0.7292 |
| 155 | Quarryman Court | 16+40 | J-10 | 0.2083 | 0.4167 | 0.7292 |
| 156 | Quarryman Court | 16+40 | J-10 | 0.2083 | 0.4167 | 0.7292 |
| 157 | Quarryman Court | 16+40 | J-10 | 0.2083 | 0.4167 | 0.7292 |
| 158 | Quarryman Court | 16+16 | J-10 | 0.2083 | 0.4167 | 0.7292 |
| 159 | Quarryman Court | 14+98 | J-10 | 0.2083 | 0.4167 | 0.7292 |
| 160 | Quarryman Court | 14+02 | J-9 | 0.2083 | 0.4167 | 0.7292 |
| 161 | Quarryman Court | 13+08 | J-9 | 0.2083 | 0.4167 | 0.7292 |
| 162 | Quarryman Court | 12+12 | J-9 | 0.2083 | 0.4167 | 0.7292 |
| 163 | Laurel Bluff Drive | 18+34 | J-5 | 0.2083 | 0.4167 | 0.7292 |
| 164 | Laurel Bluff Drive | 19+17 | J-5 | 0.2083 | 0.4167 | 0.7292 |
| 165 | Laurel Bluff Drive | 20+05 | J-6 | 0.2083 | 0.4167 | 0.7292 |
| 166 | Laurel Bluff Drive | 20+92 | J-6 | 0.2083 | 0.4167 | 0.7292 |
| 167 | Laurel Bluff Drive | 21+80 | J-7 | 0.2083 | 0.4167 | 0.7292 |
| 168 | Laurel Bluff Drive | 22+68 | J-8 | 0.2083 | 0.4167 | 0.7292 |
| 169 | Laurel Bluff Drive | 23+56 | J-8 | 0.2083 | 0.4167 | 0.7292 |
| 170 | Laurel Bluff Drive | 23+51 | J-8 | 0.2083 | 0.4167 | 0.7292 |
| 171 | Laurel Bluff Drive | 22+52 | J-7 | 0.2083 | 0.4167 | 0.7292 |
| 172 | Laurel Bluff Drive | 21+59 | J-7 | 0.2083 | 0.4167 | 0.7292 |
| 173 | Chert Ridge Loop | 24+27 | J-14 | 0.2083 | 0.4167 | 0.7292 |
| 174 | Chert Ridge Loop | 23+42 | J-14 | 0.2083 | 0.4167 | 0.7292 |
| 175 | Chert Ridge Loop | 22+57 | J-14 | 0.2083 | 0.4167 | 0.7292 |
| 176 | Chert Ridge Loop | 21+75 | J-14 | 0.2083 | 0.4167 | 0.7292 |
| 177 | Chert Ridge Loop | 20+96 | J-14 | 0.2083 | 0.4167 | 0.7292 |
| 178 | Chert Ridge Loop | 20+03 | J-13 | 0.2083 | 0.4167 | 0.7292 |
| 179 | Chert Ridge Loop | 19+01 | J-13 | 0.2083 | 0.4167 | 0.7292 |
| 180 | Slate Hollow Cove | 12+16 | J-15 | 0.2083 | 0.4167 | 0.7292 |
| 181 | Slate Hollow Cove | 12+40 | J-15 | 0.2083 | 0.4167 | 0.7292 |
| 182 | Slate Hollow Cove | 12+40 | J-15 | 0.2083 | 0.4167 | 0.7292 |
| 183 | Slate Hollow Cove | 12+40 | J-15 | 0.2083 | 0.4167 | 0.7292 |
| 184 | Slate Hollow Cove | 12+16 | J-15 | 0.2083 | 0.4167 | 0.7292 |
| 185 | Chert Ridge Loop | 17+33 | J-12 | 0.2083 | 0.4167 | 0.7292 |
| 186 | Chert Ridge Loop | 16+31 | J-12 | 0.2083 | 0.4167 | 0.7292 |
| 187 | Chert Ridge Loop | 15+38 | J-11 | 0.2083 | 0.4167 | 0.7292 |
| 188 | Chert Ridge Loop | 14+59 | J-11 | 0.2083 | 0.4167 | 0.7292 |
| 189 | Chert Ridge Loop | 13+71 | J-11 | 0.2083 | 0.4167 | 0.7292 |
| 190 | Chert Ridge Loop | 12+72 | J-11 | 0.2083 | 0.4167 | 0.7292 |
| 191 | Chert Ridge Loop | 11+73 | J-3 | 0.2083 | 0.4167 | 0.7292 |
| 192 | Chert Ridge Loop | 10+79 | J-3 | 0.2083 | 0.4167 | 0.7292 |
| 193 | Laurel Bluff Drive | 14+75 | J-3 | 0.2083 | 0.4167 | 0.7292 |
| 194 | Laurel Bluff Drive | 15+60 | J-3 | 0.2083 | 0.4167 | 0.7292 |
| 195 | Laurel Bluff Drive | 16+50 | J-4 | 0.2083 | 0.4167 | 0.7292 |

… (20 more rows in the original file)

**Sheet: Supply**

| Supply Curves |   |   |   |
|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. Sections 3.1 and 3.2. Flow test FT-26-003, January 8, 2026. Blue text is input. |   |   |   |
| Item | Connection 1 (R-1) | Connection 2 (R-2) | Source |
| Main tested | 12 in., Old Tramway Road | 8 in., Laurel Bluff Drive | FT-26-003 |
| Residual hydrant | EH-2217 | EH-2391 | 150 ft and 145 ft from the connections; under 500 ft, applied at the connection (3.1) |
| Gauge elevation, ft | 671.8 | 726.9 | FT-26-003 |
| Static pressure, psi | 92 | 68 | FT-26-003 |
| Residual pressure, psi | 81 | 42 | FT-26-003 |
| Number of 2-1/2 in. outlets | 2 | 1 | FT-26-003 |
| Pitot, psi | 42 | 26 | FT-26-003 |
| Test flow Qt, gpm | 2175.58 | 855.87 | 29.84 c d² p^0.5; report gives 2,176 and 856 |
| Test flow used, gpm | 2176 | 856 | Report value |
| Static HGL at test, ft | 884.32 | 883.98 | Gauge elevation + static x 2.31 |
| Tank level at test, ft | 884.6 | 884.6 | SCADA, FT-26-003 |
| Tank low operating level, ft | 868.7 | 868.7 | Availability letter |
| Tank adjustment, ft | 15.9 | 15.9 | Section 3.2 |
| Adjusted static HGL (reservoir), ft | 868.42 | 868.08 | Used for peak hour and fire flow |
| Test drop ht, ft | 25.41 | 60.06 | Not changed by the tank adjustment |
| Curve constant K = ht/Qt^1.85 | 0 | 0.0002 | h = K Q^1.85 |
| Tank overflow, ft (static condition) | 890 | 890 | Availability letter |
| Curve points: HGL available at the connection |   |   |   |
| Flow through connection, gpm | R-1 HGL, ft | R-2 HGL, ft |   |
| 0 | 868.42 | 868.08 |   |
| 200 | 868.113 | 864.002 |   |
| 400 | 867.313 | 853.38 |   |
| 600 | 866.076 | 836.957 |   |
| 800 | 864.429 | 815.086 |   |
| 1000 | 862.39 | 788.003 |   |
| 1200 | 859.971 | 755.88 |   |
| 1400 | 857.182 | 718.854 |   |
| 1600 | 854.033 | 677.037 |   |

(1 chart on this sheet)

**Sheet: Junctions**

| Junction Table |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. Names match plan sheets W-1 and W-2. Elevation is finished grade from the Road Profiles table (3.5). |   |   |   |   |   |   |   |   |   |   |   |
| Junction | Description | Street | Station | Elevation, ft | Hydrant | Lots | Average day, gpm | Maximum day, gpm | Peak hour, gpm | Max. day + irrigation, gpm | Peak hour + irrigation, gpm |
| J-1 | Connection 1, tap on ex. 12 in. | Laurel Bluff Drive | 10+22 | 670.7 |   | 2 | 0.4167 | 0.8333 | 1.4583 | 0.8333 | 1.4583 |
| J-2 | FH-1 tee | Laurel Bluff Drive | 13+45 | 689.3 | FH-1 | 2 | 0.4167 | 0.8333 | 1.4583 | 15.8333 | 16.4583 |
| J-3 | Chert Ridge Loop tee (south) | Laurel Bluff Drive | 13+81 | 692.3 |   | 7 | 1.4583 | 2.9167 | 5.1042 | 2.9167 | 5.1042 |
| J-4 | Quarryman Court tee | Laurel Bluff Drive | 17+79 | 722 |   | 4 | 0.8333 | 1.6667 | 2.9167 | 1.6667 | 2.9167 |
| J-5 | FH-2 tee | Laurel Bluff Drive | 17+90 | 722.5 | FH-2 | 4 | 0.8333 | 1.6667 | 2.9167 | 1.6667 | 2.9167 |
| J-6 | Chert Ridge Loop tee (north) | Laurel Bluff Drive | 20+99 | 728.7 |   | 3 | 0.625 | 1.25 | 2.1875 | 1.25 | 2.1875 |
| J-7 | FH-3 tee | Laurel Bluff Drive | 21+24 | 728.5 | FH-3 | 3 | 0.625 | 1.25 | 2.1875 | 1.25 | 2.1875 |
| J-8 | Connection 2, ex. 8 in. plug | Laurel Bluff Drive | 24+00 | 723.2 |   | 3 | 0.625 | 1.25 | 2.1875 | 1.25 | 2.1875 |
| J-9 | FH-4 tee | Quarryman Court | 12+60 | 746.9 | FH-4 | 6 | 1.25 | 2.5 | 4.375 | 2.5 | 4.375 |
| J-10 | FH-5 tee, end of 8 in. main | Quarryman Court | 16+40 | 783 | FH-5 | 7 | 1.4583 | 2.9167 | 5.1042 | 2.9167 | 5.1042 |
| J-11 | FH-6 tee | Chert Ridge Loop | 14+20 | 669.7 | FH-6 | 6 | 1.25 | 2.5 | 4.375 | 2.5 | 4.375 |
| J-12 | Slate Hollow Cove tee | Chert Ridge Loop | 18+36 | 658.4 |   | 5 | 1.0417 | 2.0833 | 3.6458 | 2.0833 | 3.6458 |
| J-13 | FH-7 tee | Chert Ridge Loop | 18+61 | 659.9 | FH-7 | 4 | 0.8333 | 1.6667 | 2.9167 | 1.6667 | 2.9167 |
| J-14 | FH-8 tee | Chert Ridge Loop | 22+99 | 698.3 | FH-8 | 7 | 1.4583 | 2.9167 | 5.1042 | 22.9167 | 25.1042 |
| J-15 | End of 4 in. main, blow-off | Slate Hollow Cove | 12+80 | 642.2 |   | 5 | 1.0417 | 2.0833 | 3.6458 | 2.0833 | 3.6458 |
| Total |   |   |   |   |   | 68 | 14.1667 | 28.3333 | 49.5833 | 63.3333 | 84.5833 |
| Reservoir | Description |   |   | HGL, ft |   |   |   |   |   |   |   |
| R-1 | Connection 1, adjusted test 1 static; joined to J-1 by supply curve S-1 |   |   | 868.42 |   |   |   |   |   |   |   |
| R-2 | Connection 2, adjusted test 2 static; joined to J-8 by supply curve S-2 |   |   | 868.08 |   |   |   |   |   |   |   |

**Sheet: Pipes**

| Pipe Table |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. Names and lengths match plan sheets W-1 and W-2. Length is plan length along the main. The diameters here drive the peak hour and all eight fire flow sheets. |   |   |   |   |   |   |   |
| Pipe | From | To | Length, ft | Diameter, in. | C | Material | Location |
| P-1 | J-1 | J-2 | 323 | 12 | 130 | DIP, Pressure Class 350 | Laurel Bluff Dr., Connection 1 to FH-1 |
| P-2 | J-2 | J-3 | 36 | 12 | 130 | DIP, Pressure Class 350 | Laurel Bluff Dr., FH-1 to Chert Ridge Loop |
| P-3 | J-3 | J-4 | 398 | 12 | 130 | DIP, Pressure Class 350 | Laurel Bluff Dr., Chert Ridge Loop to Quarryman Court |
| P-4 | J-4 | J-5 | 11 | 8 | 130 | DIP, Pressure Class 350 | Laurel Bluff Dr., Quarryman Court to FH-2 |
| P-5 | J-5 | J-6 | 309 | 8 | 130 | DIP, Pressure Class 350 | Laurel Bluff Dr., FH-2 to Chert Ridge Loop |
| P-6 | J-6 | J-7 | 25 | 8 | 130 | DIP, Pressure Class 350 | Laurel Bluff Dr., Chert Ridge Loop to FH-3 |
| P-7 | J-7 | J-8 | 276 | 8 | 130 | DIP, Pressure Class 350 | Laurel Bluff Dr., FH-3 to Connection 2 |
| P-8 | J-4 | J-9 | 279 | 8 | 130 | DIP, Pressure Class 350 | Quarryman Court, Laurel Bluff Dr. to FH-4 |
| P-9 | J-9 | J-10 | 380 | 8 | 130 | DIP, Pressure Class 350 | Quarryman Court, FH-4 to FH-5 |
| P-10 | J-3 | J-11 | 401 | 8 | 130 | DIP, Pressure Class 350 | Chert Ridge Loop, Laurel Bluff Dr. to FH-6 |
| P-11 | J-11 | J-12 | 448.3 | 8 | 130 | DIP, Pressure Class 350 | Chert Ridge Loop, FH-6 to Slate Hollow |
| P-12 | J-12 | J-13 | 25 | 8 | 130 | DIP, Pressure Class 350 | Chert Ridge Loop, Slate Hollow to FH-7 |
| P-13 | J-13 | J-14 | 470.3 | 8 | 130 | DIP, Pressure Class 350 | Chert Ridge Loop, FH-7 to FH-8 |
| P-14 | J-14 | J-6 | 316 | 8 | 130 | DIP, Pressure Class 350 | Chert Ridge Loop, FH-8 to Laurel Bluff Dr. |
| P-15 | J-12 | J-15 | 261 | 4 | 130 | DIP, Pressure Class 350 | Slate Hollow Cove, to blow-off |
| Length by diameter |   |   |   |   |   |   |   |
| 12 in. |   | 757 |   |   |   |   |   |
| 8 in. |   | 2940.6 |   |   |   |   |   |
| 4 in. |   | 261 |   |   |   |   |   |
| Head loss: h = 4.727 L Q^1.852 / (C^1.852 d^4.871), Q in cfs and d in ft. In gpm and inches the constant is 10.462. Same form as EPANET. |   |   |   |   |   |   |   |
| Velocity = 0.4085 Q / d². Nominal diameters (3.4). Fitting and valve losses and hydrant leads are not modeled (3.4, 3.5). |   |   |   |   |   |   |   |
| Hazen-Williams constant, gpm and in. |   |   |   |   | 10.4621 |   |   |

**Sheet: Peak Hour**

| Peak Hour Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. Reservoirs at low operating level. Limits: 35 psi at every lot at main floor elevation, 5 ft/s in every main (Table 3-1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak hour demand, all pipes at adopted size |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe | From | To | Length, ft | Diameter, in. | C | Flow, gpm | Head loss, ft | Velocity, ft/s | Velocity check | K | n | Starting flow | Loop A | Loop B | Iteration |
| P-1 | J-1 | J-2 | 323 | 12 | 130 | 118.253 | 0.0157 | 0.3355 | OK | 0 | 1.852 | 83.125 | -1 | 0 | 0 |
| P-2 | J-2 | J-3 | 36 | 12 | 130 | 101.795 | 0.0013 | 0.2888 | OK | 0 | 1.852 | 66.6667 | -1 | 0 | 1 |
| P-3 | J-3 | J-4 | 398 | 12 | 130 | 64.3213 | 0.0063 | 0.1825 | OK | 0 | 1.852 | 21.875 | -1 | -1 | 2 |
| P-4 | J-4 | J-5 | 11 | 8 | 130 | 51.9255 | 0.0008 | 0.3314 | OK | 0 | 1.852 | 9.4792 | -1 | -1 | 3 |
| P-5 | J-5 | J-6 | 309 | 8 | 130 | 49.0088 | 0.0212 | 0.3128 | OK | 0 | 1.852 | 6.5625 | -1 | -1 | 4 |
| P-6 | J-6 | J-7 | 25 | 8 | 130 | 39.5033 | 0.0011 | 0.2521 | OK | 0 | 1.852 | 4.375 | -1 | 0 | 5 |
| P-7 | J-7 | J-8 | 276 | 8 | 130 | 37.3158 | 0.0114 | 0.2382 | OK | 0 | 1.852 | 2.1875 | -1 | 0 | 6 |
| P-8 | J-4 | J-9 | 279 | 8 | 130 | 9.4792 | 0.0009 | 0.0605 | OK | 0 | 1.852 | 9.4792 | 0 | 0 | 7 |
| P-9 | J-9 | J-10 | 380 | 8 | 130 | 5.1042 | 0.0004 | 0.0326 | OK | 0 | 1.852 | 5.1042 | 0 | 0 | 8 |
| P-10 | J-3 | J-11 | 401 | 8 | 130 | 32.3694 | 0.0128 | 0.2066 | OK | 0 | 1.852 | 39.6875 | 0 | 1 | 9 |
| P-11 | J-11 | J-12 | 448.3 | 8 | 130 | 27.9944 | 0.0109 | 0.1787 | OK | 0 | 1.852 | 35.3125 | 0 | 1 | 10 |
| P-12 | J-12 | J-13 | 25 | 8 | 130 | 20.7028 | 0.0003 | 0.1321 | OK | 0 | 1.852 | 28.0208 | 0 | 1 | 11 |
| P-13 | J-13 | J-14 | 470.3 | 8 | 130 | 17.7861 | 0.0049 | 0.1135 | OK | 0 | 1.852 | 25.1042 | 0 | 1 | 12 |
| P-14 | J-14 | J-6 | 316 | 8 | 130 | -7.3181 | -0.0006 | 0.0467 | OK | 0 | 1.852 | 0 | 0 | 1 | 13 |
| P-15 | J-12 | J-15 | 261 | 4 | 130 | 3.6458 | 0.0043 | 0.0931 | OK | 0.0004 | 1.852 | 3.6458 | 0 | 0 |   |
| S-1 | R-1 | J-1 | Supply curve |   |   | 119.712 | 0.1188 |   |   | 0 | 1.85 | 84.5833 | -1 | 0 |   |
| S-2 | R-2 | J-8 | Supply curve |   |   | -35.1283 | -0.1633 |   |   | 0.0002 | 1.85 | 0 | 1 | 0 |   |
| Junction | Hydrant | Elevation, ft | Demand, gpm | Fire flow, gpm | Total, gpm | HGL, ft | Pressure, psi | Pressure check | Continuity residual, gpm |   |   |   |   |   |   |
| J-1 |   | 670.7 | 1.4583 | 0 | 1.4583 | 868.301 | 85.5416 |   | 0 |   |   |   |   |   |   |
| J-2 | FH-1 | 689.3 | 16.4583 | 0 | 16.4583 | 868.285 | 77.4829 |   | 0 |   |   |   |   |   |   |
| J-3 |   | 692.3 | 5.1042 | 0 | 5.1042 | 868.284 | 76.1836 |   | -0 |   |   |   |   |   |   |
| J-4 |   | 722 | 2.9167 | 0 | 2.9167 | 868.278 | 63.3238 |   | 0 |   |   |   |   |   |   |
| J-5 | FH-2 | 722.5 | 2.9167 | 0 | 2.9167 | 868.277 | 63.1069 |   | 0 |   |   |   |   |   |   |
| J-6 |   | 728.7 | 2.1875 | 0 | 2.1875 | 868.256 | 60.4138 |   | 0 |   |   |   |   |   |   |
| J-7 | FH-3 | 728.5 | 2.1875 | 0 | 2.1875 | 868.255 | 60.4999 |   | 0 |   |   |   |   |   |   |
| J-8 |   | 723.2 | 2.1875 | 0 | 2.1875 | 868.243 | 62.7893 |   | 0 |   |   |   |   |   |   |
| J-9 | FH-4 | 746.9 | 4.375 | 0 | 4.375 | 868.277 | 52.5441 |   | 0 |   |   |   |   |   |   |
| J-10 | FH-5 | 783 | 5.1042 | 0 | 5.1042 | 868.277 | 36.9163 |   | 0 |   |   |   |   |   |   |
| J-11 | FH-6 | 669.7 | 4.375 | 0 | 4.375 | 868.271 | 85.9616 |   | 0 |   |   |   |   |   |   |
| J-12 |   | 658.4 | 3.6458 | 0 | 3.6458 | 868.26 | 90.8487 |   | 0 |   |   |   |   |   |   |
| J-13 | FH-7 | 659.9 | 2.9167 | 0 | 2.9167 | 868.26 | 90.1992 |   | 0 |   |   |   |   |   |   |
| J-14 | FH-8 | 698.3 | 25.1042 | 0 | 25.1042 | 868.255 | 73.5737 |   | 0 |   |   |   |   |   |   |
| J-15 |   | 642.2 | 3.6458 | 0 | 3.6458 | 868.256 | 97.8598 |   | 0 |   |   |   |   |   |   |
| Closure check, ft |   |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |   |   |
| Pressure by lot, HGL at the assigned junction less main floor elevation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Junction | FFE, ft | HGL, ft | Pressure, psi | Check |   |   |   |   |   |   |   |   |   |   |
| 142 | J-1 | 673.4 | 868.301 | 84.3728 | OK |   |   |   |   |   |   |   |   |   |   |
| 143 | J-1 | 676.8 | 868.301 | 82.9009 | OK |   |   |   |   |   |   |   |   |   |   |
| 144 | J-2 | 684.3 | 868.285 | 79.6474 | OK |   |   |   |   |   |   |   |   |   |   |
| 145 | J-2 | 692.4 | 868.285 | 76.1409 | OK |   |   |   |   |   |   |   |   |   |   |
| 146 | J-3 | 699.6 | 868.284 | 73.0234 | OK |   |   |   |   |   |   |   |   |   |   |
| 147 | J-3 | 706.4 | 868.284 | 70.0797 | OK |   |   |   |   |   |   |   |   |   |   |
| 148 | J-4 | 713.4 | 868.278 | 67.0467 | OK |   |   |   |   |   |   |   |   |   |   |
| 149 | J-4 | 719.6 | 868.278 | 64.3627 | OK |   |   |   |   |   |   |   |   |   |   |
| 150 | J-9 | 743.4 | 868.277 | 54.0593 | OK |   |   |   |   |   |   |   |   |   |   |
| 151 | J-9 | 754.1 | 868.277 | 49.4273 | OK |   |   |   |   |   |   |   |   |   |   |
| 152 | J-9 | 764.6 | 868.277 | 44.8818 | OK |   |   |   |   |   |   |   |   |   |   |
| 153 | J-10 | 774.7 | 868.277 | 40.5093 | OK |   |   |   |   |   |   |   |   |   |   |
| 154 | J-10 | 784.2 | 868.277 | 36.3968 | OK |   |   |   |   |   |   |   |   |   |   |
| 155 | J-10 | 785 | 868.277 | 36.0505 | OK |   |   |   |   |   |   |   |   |   |   |
| 156 | J-10 | 784.8 | 868.277 | 36.137 | OK |   |   |   |   |   |   |   |   |   |   |
| 157 | J-10 | 785 | 868.277 | 36.0505 | OK |   |   |   |   |   |   |   |   |   |   |
| 158 | J-10 | 785.3 | 868.277 | 35.9206 | OK |   |   |   |   |   |   |   |   |   |   |
| 159 | J-10 | 777 | 868.277 | 39.5137 | OK |   |   |   |   |   |   |   |   |   |   |
| 160 | J-9 | 766.1 | 868.277 | 44.2325 | OK |   |   |   |   |   |   |   |   |   |   |
| 161 | J-9 | 755.6 | 868.277 | 48.7779 | OK |   |   |   |   |   |   |   |   |   |   |

… (48 more rows and more columns in the original file)

**Sheet: Fire FH-1**

| Maximum Day plus Fire Flow, FH-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. 1,500 gpm drawn at J-2, Laurel Bluff Drive Sta 13+45. Limits: 20 psi at every junction, 10 ft/s in every main. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum day plus 1,500 gpm at FH-1 (J-2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe | From | To | Length, ft | Diameter, in. | C | Flow, gpm | Head loss, ft | Velocity, ft/s | Velocity check | K | n | Starting flow | Loop A | Loop B | Iteration |
| P-1 | J-1 | J-2 | 323 | 12 | 130 | 1253.54 | 1.2441 | 3.5561 | OK | 0 | 1.852 | 1562.5 | -1 | 0 | 0 |
| P-2 | J-2 | J-3 | 36 | 12 | 130 | -262.291 | -0.0077 | 0.7441 | OK | 0 | 1.852 | 46.6667 | -1 | 0 | 1 |
| P-3 | J-3 | J-4 | 398 | 12 | 130 | -187.558 | -0.0455 | 0.5321 | OK | 0 | 1.852 | 12.5 | -1 | -1 | 2 |
| P-4 | J-4 | J-5 | 11 | 8 | 130 | -194.641 | -0.0097 | 1.2424 | OK | 0 | 1.852 | 5.4167 | -1 | -1 | 3 |
| P-5 | J-5 | J-6 | 309 | 8 | 130 | -196.308 | -0.2768 | 1.253 | OK | 0 | 1.852 | 3.75 | -1 | -1 | 4 |
| P-6 | J-6 | J-7 | 25 | 8 | 130 | -306.457 | -0.0511 | 1.9561 | OK | 0 | 1.852 | 2.5 | -1 | 0 | 5 |
| P-7 | J-7 | J-8 | 276 | 8 | 130 | -307.707 | -0.5683 | 1.964 | OK | 0 | 1.852 | 1.25 | -1 | 0 | 6 |
| P-8 | J-4 | J-9 | 279 | 8 | 130 | 5.4167 | 0.0003 | 0.0346 | OK | 0 | 1.852 | 5.4167 | 0 | 0 | 7 |
| P-9 | J-9 | J-10 | 380 | 8 | 130 | 2.9167 | 0.0001 | 0.0186 | OK | 0 | 1.852 | 2.9167 | 0 | 0 | 8 |
| P-10 | J-3 | J-11 | 401 | 8 | 130 | -77.6499 | -0.0645 | 0.4956 | OK | 0 | 1.852 | 31.25 | 0 | 1 | 9 |
| P-11 | J-11 | J-12 | 448.3 | 8 | 130 | -80.1499 | -0.0764 | 0.5116 | OK | 0 | 1.852 | 28.75 | 0 | 1 | 10 |
| P-12 | J-12 | J-13 | 25 | 8 | 130 | -84.3165 | -0.0047 | 0.5382 | OK | 0 | 1.852 | 24.5833 | 0 | 1 | 11 |
| P-13 | J-13 | J-14 | 470.3 | 8 | 130 | -85.9832 | -0.0913 | 0.5488 | OK | 0 | 1.852 | 22.9167 | 0 | 1 | 12 |
| P-14 | J-14 | J-6 | 316 | 8 | 130 | -108.9 | -0.095 | 0.6951 | OK | 0 | 1.852 | 0 | 0 | 1 | 13 |
| P-15 | J-12 | J-15 | 261 | 4 | 130 | 2.0833 | 0.0015 | 0.0532 | OK | 0.0004 | 1.852 | 2.0833 | 0 | 0 |   |
| S-1 | R-1 | J-1 | Supply curve |   |   | 1254.38 | 9.1712 |   |   | 0 | 1.85 | 1563.33 | -1 | 0 |   |
| S-2 | R-2 | J-8 | Supply curve |   |   | 308.957 | 9.1164 |   |   | 0.0002 | 1.85 | 0 | 1 | 0 |   |
| Junction | Hydrant | Elevation, ft | Demand, gpm | Fire flow, gpm | Total, gpm | HGL, ft | Pressure, psi | Pressure check | Continuity residual, gpm |   |   |   |   |   |   |
| J-1 |   | 670.7 | 0.8333 | 0 | 0.8333 | 859.249 | 81.6228 | OK | 0 |   |   |   |   |   |   |
| J-2 | FH-1 | 689.3 | 15.8333 | 1500 | 1515.83 | 858.005 | 73.0323 | OK | 0 |   |   |   |   |   |   |
| J-3 |   | 692.3 | 2.9167 | 0 | 2.9167 | 858.012 | 71.7369 | OK | 0 |   |   |   |   |   |   |
| J-4 |   | 722 | 1.6667 | 0 | 1.6667 | 858.058 | 58.8995 | OK | -0 |   |   |   |   |   |   |
| J-5 | FH-2 | 722.5 | 1.6667 | 0 | 1.6667 | 858.067 | 58.6872 | OK | 0 |   |   |   |   |   |   |
| J-6 |   | 728.7 | 1.25 | 0 | 1.25 | 858.344 | 56.1231 | OK | 0 |   |   |   |   |   |   |
| J-7 | FH-3 | 728.5 | 1.25 | 0 | 1.25 | 858.395 | 56.2317 | OK | 0 |   |   |   |   |   |   |
| J-8 |   | 723.2 | 1.25 | 0 | 1.25 | 858.964 | 58.7721 | OK | 0 |   |   |   |   |   |   |
| J-9 | FH-4 | 746.9 | 2.5 | 0 | 2.5 | 858.058 | 48.1201 | OK | 0 |   |   |   |   |   |   |
| J-10 | FH-5 | 783 | 2.9167 | 0 | 2.9167 | 858.057 | 32.4923 | OK | 0 |   |   |   |   |   |   |
| J-11 | FH-6 | 669.7 | 2.5 | 0 | 2.5 | 858.077 | 81.5484 | OK | 0 |   |   |   |   |   |   |
| J-12 |   | 658.4 | 2.0833 | 0 | 2.0833 | 858.153 | 86.4733 | OK | 0 |   |   |   |   |   |   |
| J-13 | FH-7 | 659.9 | 1.6667 | 0 | 1.6667 | 858.158 | 85.8259 | OK | -0 |   |   |   |   |   |   |
| J-14 | FH-8 | 698.3 | 22.9167 | 0 | 22.9167 | 858.249 | 69.2421 | OK | 0 |   |   |   |   |   |   |
| J-15 |   | 642.2 | 2.0833 | 0 | 2.0833 | 858.152 | 93.4856 | OK | 0 |   |   |   |   |   |   |
| Closure check, ft |   |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fire FH-2**

| Maximum Day plus Fire Flow, FH-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. 1,500 gpm drawn at J-5, Laurel Bluff Drive Sta 17+90. Limits: 20 psi at every junction, 10 ft/s in every main. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum day plus 1,500 gpm at FH-2 (J-5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe | From | To | Length, ft | Diameter, in. | C | Flow, gpm | Head loss, ft | Velocity, ft/s | Velocity check | K | n | Starting flow | Loop A | Loop B | Iteration |
| P-1 | J-1 | J-2 | 323 | 12 | 130 | 1241.22 | 1.2216 | 3.5211 | OK | 0 | 1.852 | 1562.5 | -1 | 0 | 0 |
| P-2 | J-2 | J-3 | 36 | 12 | 130 | 1225.39 | 0.133 | 3.4762 | OK | 0 | 1.852 | 1546.67 | -1 | 0 | 1 |
| P-3 | J-3 | J-4 | 398 | 12 | 130 | 1111.4 | 1.2267 | 3.1528 | OK | 0 | 1.852 | 1512.5 | -1 | -1 | 2 |
| P-4 | J-4 | J-5 | 11 | 8 | 130 | 1104.32 | 0.2415 | 7.0486 | OK | 0 | 1.852 | 1505.42 | -1 | -1 | 3 |
| P-5 | J-5 | J-6 | 309 | 8 | 130 | -397.35 | -1.0216 | 2.5362 | OK | 0 | 1.852 | 3.75 | -1 | -1 | 4 |
| P-6 | J-6 | J-7 | 25 | 8 | 130 | -318.777 | -0.055 | 2.0347 | OK | 0 | 1.852 | 2.5 | -1 | 0 | 5 |
| P-7 | J-7 | J-8 | 276 | 8 | 130 | -320.027 | -0.6112 | 2.0427 | OK | 0 | 1.852 | 1.25 | -1 | 0 | 6 |
| P-8 | J-4 | J-9 | 279 | 8 | 130 | 5.4167 | 0.0003 | 0.0346 | OK | 0 | 1.852 | 5.4167 | 0 | 0 | 7 |
| P-9 | J-9 | J-10 | 380 | 8 | 130 | 2.9167 | 0.0001 | 0.0186 | OK | 0 | 1.852 | 2.9167 | 0 | 0 | 8 |
| P-10 | J-3 | J-11 | 401 | 8 | 130 | 111.073 | 0.1251 | 0.709 | OK | 0 | 1.852 | 31.25 | 0 | 1 | 9 |
| P-11 | J-11 | J-12 | 448.3 | 8 | 130 | 108.573 | 0.1341 | 0.693 | OK | 0 | 1.852 | 28.75 | 0 | 1 | 10 |
| P-12 | J-12 | J-13 | 25 | 8 | 130 | 104.406 | 0.007 | 0.6664 | OK | 0 | 1.852 | 24.5833 | 0 | 1 | 11 |
| P-13 | J-13 | J-14 | 470.3 | 8 | 130 | 102.739 | 0.127 | 0.6558 | OK | 0 | 1.852 | 22.9167 | 0 | 1 | 12 |
| P-14 | J-14 | J-6 | 316 | 8 | 130 | 79.8226 | 0.0535 | 0.5095 | OK | 0 | 1.852 | 0 | 0 | 1 | 13 |
| P-15 | J-12 | J-15 | 261 | 4 | 130 | 2.0833 | 0.0015 | 0.0532 | OK | 0.0004 | 1.852 | 2.0833 | 0 | 0 |   |
| S-1 | R-1 | J-1 | Supply curve |   |   | 1242.06 | 9.0053 |   |   | 0 | 1.85 | 1563.33 | -1 | 0 |   |
| S-2 | R-2 | J-8 | Supply curve |   |   | 321.277 | 9.8002 |   |   | 0.0002 | 1.85 | 0 | 1 | 0 |   |
| Junction | Hydrant | Elevation, ft | Demand, gpm | Fire flow, gpm | Total, gpm | HGL, ft | Pressure, psi | Pressure check | Continuity residual, gpm |   |   |   |   |   |   |
| J-1 |   | 670.7 | 0.8333 | 0 | 0.8333 | 859.415 | 81.6947 | OK | -0 |   |   |   |   |   |   |
| J-2 | FH-1 | 689.3 | 15.8333 | 0 | 15.8333 | 858.193 | 73.1139 | OK | 0 |   |   |   |   |   |   |
| J-3 |   | 692.3 | 2.9167 | 0 | 2.9167 | 858.06 | 71.7577 | OK | -0 |   |   |   |   |   |   |
| J-4 |   | 722 | 1.6667 | 0 | 1.6667 | 856.833 | 58.3695 | OK | 0 |   |   |   |   |   |   |
| J-5 | FH-2 | 722.5 | 1.6667 | 1500 | 1501.67 | 856.592 | 58.0485 | OK | 0 |   |   |   |   |   |   |
| J-6 |   | 728.7 | 1.25 | 0 | 1.25 | 857.614 | 55.8068 | OK | 0 |   |   |   |   |   |   |
| J-7 | FH-3 | 728.5 | 1.25 | 0 | 1.25 | 857.669 | 55.9171 | OK | 0 |   |   |   |   |   |   |
| J-8 |   | 723.2 | 1.25 | 0 | 1.25 | 858.28 | 58.4761 | OK | 0 |   |   |   |   |   |   |
| J-9 | FH-4 | 746.9 | 2.5 | 0 | 2.5 | 856.833 | 47.5901 | OK | 0 |   |   |   |   |   |   |
| J-10 | FH-5 | 783 | 2.9167 | 0 | 2.9167 | 856.833 | 31.9624 | OK | 0 |   |   |   |   |   |   |
| J-11 | FH-6 | 669.7 | 2.5 | 0 | 2.5 | 857.935 | 81.4871 | OK | 0 |   |   |   |   |   |   |
| J-12 |   | 658.4 | 2.0833 | 0 | 2.0833 | 857.801 | 86.3208 | OK | 0 |   |   |   |   |   |   |
| J-13 | FH-7 | 659.9 | 1.6667 | 0 | 1.6667 | 857.794 | 85.6684 | OK | 0 |   |   |   |   |   |   |
| J-14 | FH-8 | 698.3 | 22.9167 | 0 | 22.9167 | 857.667 | 68.9901 | OK | 0 |   |   |   |   |   |   |
| J-15 |   | 642.2 | 2.0833 | 0 | 2.0833 | 857.799 | 93.3331 | OK | 0 |   |   |   |   |   |   |
| Closure check, ft |   |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fire FH-3**

| Maximum Day plus Fire Flow, FH-3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. 1,500 gpm drawn at J-7, Laurel Bluff Drive Sta 21+24. Limits: 20 psi at every junction, 10 ft/s in every main. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum day plus 1,500 gpm at FH-3 (J-7) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe | From | To | Length, ft | Diameter, in. | C | Flow, gpm | Head loss, ft | Velocity, ft/s | Velocity check | K | n | Starting flow | Loop A | Loop B | Iteration |
| P-1 | J-1 | J-2 | 323 | 12 | 130 | 1183.07 | 1.1177 | 3.3561 | OK | 0 | 1.852 | 1562.5 | -1 | 0 | 0 |
| P-2 | J-2 | J-3 | 36 | 12 | 130 | 1167.23 | 0.1215 | 3.3112 | OK | 0 | 1.852 | 1546.67 | -1 | 0 | 1 |
| P-3 | J-3 | J-4 | 398 | 12 | 130 | 800.252 | 0.6677 | 2.2702 | OK | 0 | 1.852 | 1512.5 | -1 | -1 | 2 |
| P-4 | J-4 | J-5 | 11 | 8 | 130 | 793.169 | 0.1308 | 5.0626 | OK | 0 | 1.852 | 1505.42 | -1 | -1 | 3 |
| P-5 | J-5 | J-6 | 309 | 8 | 130 | 791.502 | 3.6605 | 5.052 | OK | 0 | 1.852 | 1503.75 | -1 | -1 | 4 |
| P-6 | J-6 | J-7 | 25 | 8 | 130 | 1123.07 | 0.5662 | 7.1683 | OK | 0 | 1.852 | 1502.5 | -1 | 0 | 5 |
| P-7 | J-7 | J-8 | 276 | 8 | 130 | -378.183 | -0.8326 | 2.4139 | OK | 0 | 1.852 | 1.25 | -1 | 0 | 6 |
| P-8 | J-4 | J-9 | 279 | 8 | 130 | 5.4167 | 0.0003 | 0.0346 | OK | 0 | 1.852 | 5.4167 | 0 | 0 | 7 |
| P-9 | J-9 | J-10 | 380 | 8 | 130 | 2.9167 | 0.0001 | 0.0186 | OK | 0 | 1.852 | 2.9167 | 0 | 0 | 8 |
| P-10 | J-3 | J-11 | 401 | 8 | 130 | 364.064 | 1.1274 | 2.3238 | OK | 0 | 1.852 | 31.25 | 0 | 1 | 9 |
| P-11 | J-11 | J-12 | 448.3 | 8 | 130 | 361.564 | 1.2444 | 2.3078 | OK | 0 | 1.852 | 28.75 | 0 | 1 | 10 |
| P-12 | J-12 | J-13 | 25 | 8 | 130 | 357.397 | 0.0679 | 2.2812 | OK | 0 | 1.852 | 24.5833 | 0 | 1 | 11 |
| P-13 | J-13 | J-14 | 470.3 | 8 | 130 | 355.731 | 1.2668 | 2.2706 | OK | 0 | 1.852 | 22.9167 | 0 | 1 | 12 |
| P-14 | J-14 | J-6 | 316 | 8 | 130 | 332.814 | 0.7524 | 2.1243 | OK | 0 | 1.852 | 0 | 0 | 1 | 13 |
| P-15 | J-12 | J-15 | 261 | 4 | 130 | 2.0833 | 0.0015 | 0.0532 | OK | 0.0004 | 1.852 | 2.0833 | 0 | 0 |   |
| S-1 | R-1 | J-1 | Supply curve |   |   | 1183.9 | 8.2408 |   |   | 0 | 1.85 | 1563.33 | -1 | 0 |   |
| S-2 | R-2 | J-8 | Supply curve |   |   | 379.433 | 13.3324 |   |   | 0.0002 | 1.85 | 0 | 1 | 0 |   |
| Junction | Hydrant | Elevation, ft | Demand, gpm | Fire flow, gpm | Total, gpm | HGL, ft | Pressure, psi | Pressure check | Continuity residual, gpm |   |   |   |   |   |   |
| J-1 |   | 670.7 | 0.8333 | 0 | 0.8333 | 860.179 | 82.0256 | OK | 0 |   |   |   |   |   |   |
| J-2 | FH-1 | 689.3 | 15.8333 | 0 | 15.8333 | 859.062 | 73.4898 | OK | -0 |   |   |   |   |   |   |
| J-3 |   | 692.3 | 2.9167 | 0 | 2.9167 | 858.94 | 72.1385 | OK | 0 |   |   |   |   |   |   |
| J-4 |   | 722 | 1.6667 | 0 | 1.6667 | 858.272 | 58.9924 | OK | -0 |   |   |   |   |   |   |
| J-5 | FH-2 | 722.5 | 1.6667 | 0 | 1.6667 | 858.141 | 58.7193 | OK | 0 |   |   |   |   |   |   |
| J-6 |   | 728.7 | 1.25 | 0 | 1.25 | 854.481 | 54.4507 | OK | 0 |   |   |   |   |   |   |
| J-7 | FH-3 | 728.5 | 1.25 | 1500 | 1501.25 | 853.915 | 54.2922 | OK | 0 |   |   |   |   |   |   |
| J-8 |   | 723.2 | 1.25 | 0 | 1.25 | 854.748 | 56.947 | OK | 0 |   |   |   |   |   |   |
| J-9 | FH-4 | 746.9 | 2.5 | 0 | 2.5 | 858.272 | 48.213 | OK | 0 |   |   |   |   |   |   |
| J-10 | FH-5 | 783 | 2.9167 | 0 | 2.9167 | 858.272 | 32.5852 | OK | 0 |   |   |   |   |   |   |
| J-11 | FH-6 | 669.7 | 2.5 | 0 | 2.5 | 857.813 | 81.434 | OK | 0 |   |   |   |   |   |   |
| J-12 |   | 658.4 | 2.0833 | 0 | 2.0833 | 856.568 | 85.7871 | OK | 0 |   |   |   |   |   |   |
| J-13 | FH-7 | 659.9 | 1.6667 | 0 | 1.6667 | 856.5 | 85.1083 | OK | -0 |   |   |   |   |   |   |
| J-14 | FH-8 | 698.3 | 22.9167 | 0 | 22.9167 | 855.234 | 67.9366 | OK | 0 |   |   |   |   |   |   |
| J-15 |   | 642.2 | 2.0833 | 0 | 2.0833 | 856.567 | 92.7994 | OK | 0 |   |   |   |   |   |   |
| Closure check, ft |   |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fire FH-4**

| Maximum Day plus Fire Flow, FH-4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. 1,500 gpm drawn at J-9, Quarryman Court Sta 12+60. Limits: 20 psi at every junction, 10 ft/s in every main. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum day plus 1,500 gpm at FH-4 (J-9) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe | From | To | Length, ft | Diameter, in. | C | Flow, gpm | Head loss, ft | Velocity, ft/s | Velocity check | K | n | Starting flow | Loop A | Loop B | Iteration |
| P-1 | J-1 | J-2 | 323 | 12 | 130 | 1243.04 | 1.2249 | 3.5263 | OK | 0 | 1.852 | 1562.5 | -1 | 0 | 0 |
| P-2 | J-2 | J-3 | 36 | 12 | 130 | 1227.21 | 0.1333 | 3.4813 | OK | 0 | 1.852 | 1546.67 | -1 | 0 | 1 |
| P-3 | J-3 | J-4 | 398 | 12 | 130 | 1131.78 | 1.2687 | 3.2106 | OK | 0 | 1.852 | 1512.5 | -1 | -1 | 2 |
| P-4 | J-4 | J-5 | 11 | 8 | 130 | -375.305 | -0.0327 | 2.3955 | OK | 0 | 1.852 | 5.4167 | -1 | -1 | 3 |
| P-5 | J-5 | J-6 | 309 | 8 | 130 | -376.971 | -0.9267 | 2.4061 | OK | 0 | 1.852 | 3.75 | -1 | -1 | 4 |
| P-6 | J-6 | J-7 | 25 | 8 | 130 | -316.961 | -0.0544 | 2.0231 | OK | 0 | 1.852 | 2.5 | -1 | 0 | 5 |
| P-7 | J-7 | J-8 | 276 | 8 | 130 | -318.211 | -0.6048 | 2.0311 | OK | 0 | 1.852 | 1.25 | -1 | 0 | 6 |
| P-8 | J-4 | J-9 | 279 | 8 | 130 | 1505.42 | 10.871 | 9.6088 | OK | 0 | 1.852 | 1505.42 | 0 | 0 | 7 |
| P-9 | J-9 | J-10 | 380 | 8 | 130 | 2.9167 | 0.0001 | 0.0186 | OK | 0 | 1.852 | 2.9167 | 0 | 0 | 8 |
| P-10 | J-3 | J-11 | 401 | 8 | 130 | 92.5104 | 0.0892 | 0.5905 | OK | 0 | 1.852 | 31.25 | 0 | 1 | 9 |
| P-11 | J-11 | J-12 | 448.3 | 8 | 130 | 90.0104 | 0.0947 | 0.5745 | OK | 0 | 1.852 | 28.75 | 0 | 1 | 10 |
| P-12 | J-12 | J-13 | 25 | 8 | 130 | 85.8437 | 0.0048 | 0.5479 | OK | 0 | 1.852 | 24.5833 | 0 | 1 | 11 |
| P-13 | J-13 | J-14 | 470.3 | 8 | 130 | 84.1771 | 0.0878 | 0.5373 | OK | 0 | 1.852 | 22.9167 | 0 | 1 | 12 |
| P-14 | J-14 | J-6 | 316 | 8 | 130 | 61.2604 | 0.0327 | 0.391 | OK | 0 | 1.852 | 0 | 0 | 1 | 13 |
| P-15 | J-12 | J-15 | 261 | 4 | 130 | 2.0833 | 0.0015 | 0.0532 | OK | 0.0004 | 1.852 | 2.0833 | 0 | 0 |   |
| S-1 | R-1 | J-1 | Supply curve |   |   | 1243.87 | 9.0297 |   |   | 0 | 1.85 | 1563.33 | -1 | 0 |   |
| S-2 | R-2 | J-8 | Supply curve |   |   | 319.461 | 9.698 |   |   | 0.0002 | 1.85 | 0 | 1 | 0 |   |
| Junction | Hydrant | Elevation, ft | Demand, gpm | Fire flow, gpm | Total, gpm | HGL, ft | Pressure, psi | Pressure check | Continuity residual, gpm |   |   |   |   |   |   |
| J-1 |   | 670.7 | 0.8333 | 0 | 0.8333 | 859.39 | 81.6841 | OK | 0 |   |   |   |   |   |   |
| J-2 | FH-1 | 689.3 | 15.8333 | 0 | 15.8333 | 858.165 | 73.1019 | OK | -0 |   |   |   |   |   |   |
| J-3 |   | 692.3 | 2.9167 | 0 | 2.9167 | 858.032 | 71.7455 | OK | 0 |   |   |   |   |   |   |
| J-4 |   | 722 | 1.6667 | 0 | 1.6667 | 856.764 | 58.3392 | OK | -0 |   |   |   |   |   |   |
| J-5 | FH-2 | 722.5 | 1.6667 | 0 | 1.6667 | 856.796 | 58.1369 | OK | 0 |   |   |   |   |   |   |
| J-6 |   | 728.7 | 1.25 | 0 | 1.25 | 857.723 | 55.8541 | OK | 0 |   |   |   |   |   |   |
| J-7 | FH-3 | 728.5 | 1.25 | 0 | 1.25 | 857.777 | 55.9642 | OK | 0 |   |   |   |   |   |   |
| J-8 |   | 723.2 | 1.25 | 0 | 1.25 | 858.382 | 58.5203 | OK | 0 |   |   |   |   |   |   |
| J-9 | FH-4 | 746.9 | 2.5 | 1500 | 1502.5 | 845.893 | 42.8539 | OK | 0 |   |   |   |   |   |   |
| J-10 | FH-5 | 783 | 2.9167 | 0 | 2.9167 | 845.892 | 27.2261 | OK | 0 |   |   |   |   |   |   |
| J-11 | FH-6 | 669.7 | 2.5 | 0 | 2.5 | 857.943 | 81.4905 | OK | 0 |   |   |   |   |   |   |
| J-12 |   | 658.4 | 2.0833 | 0 | 2.0833 | 857.848 | 86.3412 | OK | 0 |   |   |   |   |   |   |
| J-13 | FH-7 | 659.9 | 1.6667 | 0 | 1.6667 | 857.843 | 85.6898 | OK | 0 |   |   |   |   |   |   |
| J-14 | FH-8 | 698.3 | 22.9167 | 0 | 22.9167 | 857.756 | 69.0284 | OK | 0 |   |   |   |   |   |   |
| J-15 |   | 642.2 | 2.0833 | 0 | 2.0833 | 857.847 | 93.3536 | OK | 0 |   |   |   |   |   |   |
| Closure check, ft |   |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fire FH-5**

| Maximum Day plus Fire Flow, FH-5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. 1,500 gpm drawn at J-10, Quarryman Court Sta 16+40. Limits: 20 psi at every junction, 10 ft/s in every main. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum day plus 1,500 gpm at FH-5 (J-10) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe | From | To | Length, ft | Diameter, in. | C | Flow, gpm | Head loss, ft | Velocity, ft/s | Velocity check | K | n | Starting flow | Loop A | Loop B | Iteration |
| P-1 | J-1 | J-2 | 323 | 12 | 130 | 1243.04 | 1.2249 | 3.5263 | OK | 0 | 1.852 | 1562.5 | -1 | 0 | 0 |
| P-2 | J-2 | J-3 | 36 | 12 | 130 | 1227.21 | 0.1333 | 3.4813 | OK | 0 | 1.852 | 1546.67 | -1 | 0 | 1 |
| P-3 | J-3 | J-4 | 398 | 12 | 130 | 1131.78 | 1.2687 | 3.2106 | OK | 0 | 1.852 | 1512.5 | -1 | -1 | 2 |
| P-4 | J-4 | J-5 | 11 | 8 | 130 | -375.305 | -0.0327 | 2.3955 | OK | 0 | 1.852 | 5.4167 | -1 | -1 | 3 |
| P-5 | J-5 | J-6 | 309 | 8 | 130 | -376.971 | -0.9267 | 2.4061 | OK | 0 | 1.852 | 3.75 | -1 | -1 | 4 |
| P-6 | J-6 | J-7 | 25 | 8 | 130 | -316.961 | -0.0544 | 2.0231 | OK | 0 | 1.852 | 2.5 | -1 | 0 | 5 |
| P-7 | J-7 | J-8 | 276 | 8 | 130 | -318.211 | -0.6048 | 2.0311 | OK | 0 | 1.852 | 1.25 | -1 | 0 | 6 |
| P-8 | J-4 | J-9 | 279 | 8 | 130 | 1505.42 | 10.871 | 9.6088 | OK | 0 | 1.852 | 1505.42 | 0 | 0 | 7 |
| P-9 | J-9 | J-10 | 380 | 8 | 130 | 1502.92 | 14.7609 | 9.5928 | OK | 0 | 1.852 | 1502.92 | 0 | 0 | 8 |
| P-10 | J-3 | J-11 | 401 | 8 | 130 | 92.5104 | 0.0892 | 0.5905 | OK | 0 | 1.852 | 31.25 | 0 | 1 | 9 |
| P-11 | J-11 | J-12 | 448.3 | 8 | 130 | 90.0104 | 0.0947 | 0.5745 | OK | 0 | 1.852 | 28.75 | 0 | 1 | 10 |
| P-12 | J-12 | J-13 | 25 | 8 | 130 | 85.8437 | 0.0048 | 0.5479 | OK | 0 | 1.852 | 24.5833 | 0 | 1 | 11 |
| P-13 | J-13 | J-14 | 470.3 | 8 | 130 | 84.1771 | 0.0878 | 0.5373 | OK | 0 | 1.852 | 22.9167 | 0 | 1 | 12 |
| P-14 | J-14 | J-6 | 316 | 8 | 130 | 61.2604 | 0.0327 | 0.391 | OK | 0 | 1.852 | 0 | 0 | 1 | 13 |
| P-15 | J-12 | J-15 | 261 | 4 | 130 | 2.0833 | 0.0015 | 0.0532 | OK | 0.0004 | 1.852 | 2.0833 | 0 | 0 |   |
| S-1 | R-1 | J-1 | Supply curve |   |   | 1243.87 | 9.0297 |   |   | 0 | 1.85 | 1563.33 | -1 | 0 |   |
| S-2 | R-2 | J-8 | Supply curve |   |   | 319.461 | 9.698 |   |   | 0.0002 | 1.85 | 0 | 1 | 0 |   |
| Junction | Hydrant | Elevation, ft | Demand, gpm | Fire flow, gpm | Total, gpm | HGL, ft | Pressure, psi | Pressure check | Continuity residual, gpm |   |   |   |   |   |   |
| J-1 |   | 670.7 | 0.8333 | 0 | 0.8333 | 859.39 | 81.6841 | OK | 0 |   |   |   |   |   |   |
| J-2 | FH-1 | 689.3 | 15.8333 | 0 | 15.8333 | 858.165 | 73.1019 | OK | -0 |   |   |   |   |   |   |
| J-3 |   | 692.3 | 2.9167 | 0 | 2.9167 | 858.032 | 71.7455 | OK | 0 |   |   |   |   |   |   |
| J-4 |   | 722 | 1.6667 | 0 | 1.6667 | 856.764 | 58.3392 | OK | -0 |   |   |   |   |   |   |
| J-5 | FH-2 | 722.5 | 1.6667 | 0 | 1.6667 | 856.796 | 58.1369 | OK | 0 |   |   |   |   |   |   |
| J-6 |   | 728.7 | 1.25 | 0 | 1.25 | 857.723 | 55.8541 | OK | 0 |   |   |   |   |   |   |
| J-7 | FH-3 | 728.5 | 1.25 | 0 | 1.25 | 857.777 | 55.9642 | OK | 0 |   |   |   |   |   |   |
| J-8 |   | 723.2 | 1.25 | 0 | 1.25 | 858.382 | 58.5203 | OK | 0 |   |   |   |   |   |   |
| J-9 | FH-4 | 746.9 | 2.5 | 0 | 2.5 | 845.893 | 42.8539 | OK | 0 |   |   |   |   |   |   |
| J-10 | FH-5 | 783 | 2.9167 | 1500 | 1502.92 | 831.132 | 20.8362 | OK | 0 |   |   |   |   |   |   |
| J-11 | FH-6 | 669.7 | 2.5 | 0 | 2.5 | 857.943 | 81.4905 | OK | 0 |   |   |   |   |   |   |
| J-12 |   | 658.4 | 2.0833 | 0 | 2.0833 | 857.848 | 86.3412 | OK | 0 |   |   |   |   |   |   |
| J-13 | FH-7 | 659.9 | 1.6667 | 0 | 1.6667 | 857.843 | 85.6898 | OK | 0 |   |   |   |   |   |   |
| J-14 | FH-8 | 698.3 | 22.9167 | 0 | 22.9167 | 857.756 | 69.0284 | OK | 0 |   |   |   |   |   |   |
| J-15 |   | 642.2 | 2.0833 | 0 | 2.0833 | 857.847 | 93.3536 | OK | 0 |   |   |   |   |   |   |
| Closure check, ft |   |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fire FH-6**

| Maximum Day plus Fire Flow, FH-6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laurel Bluff Sector 3 (LB-3), JVWB Project D-26-014. 1,500 gpm drawn at J-11, Chert Ridge Loop Sta 14+20. Limits: 20 psi at every junction, 10 ft/s in every main. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum day plus 1,500 gpm at FH-6 (J-11) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe | From | To | Length, ft | Diameter, in. | C | Flow, gpm | Head loss, ft | Velocity, ft/s | Velocity check | K | n | Starting flow | Loop A | Loop B | Iteration |
| P-1 | J-1 | J-2 | 323 | 12 | 130 | 1241.56 | 1.2222 | 3.5221 | OK | 0 | 1.852 | 1562.5 | -1 | 0 | 0 |
| P-2 | J-2 | J-3 | 36 | 12 | 130 | 1225.72 | 0.133 | 3.4771 | OK | 0 | 1.852 | 1546.67 | -1 | 0 | 1 |
| P-3 | J-3 | J-4 | 398 | 12 | 130 | 229.21 | 0.0659 | 0.6502 | OK | 0 | 1.852 | 12.5 | -1 | -1 | 2 |
| P-4 | J-4 | J-5 | 11 | 8 | 130 | 222.127 | 0.0124 | 1.4178 | OK | 0 | 1.852 | 5.4167 | -1 | -1 | 3 |
| P-5 | J-5 | J-6 | 309 | 8 | 130 | 220.46 | 0.3431 | 1.4072 | OK | 0 | 1.852 | 3.75 | -1 | -1 | 4 |
| P-6 | J-6 | J-7 | 25 | 8 | 130 | -318.445 | -0.0549 | 2.0326 | OK | 0 | 1.852 | 2.5 | -1 | 0 | 5 |
| P-7 | J-7 | J-8 | 276 | 8 | 130 | -319.695 | -0.61 | 2.0406 | OK | 0 | 1.852 | 1.25 | -1 | 0 | 6 |
| P-8 | J-4 | J-9 | 279 | 8 | 130 | 5.4167 | 0.0003 | 0.0346 | OK | 0 | 1.852 | 5.4167 | 0 | 0 | 7 |
| P-9 | J-9 | J-10 | 380 | 8 | 130 | 2.9167 | 0.0001 | 0.0186 | OK | 0 | 1.852 | 2.9167 | 0 | 0 | 8 |
| P-10 | J-3 | J-11 | 401 | 8 | 130 | 993.595 | 7.2381 | 6.3419 | OK | 0 | 1.852 | 1531.25 | 0 | 1 | 9 |
| P-11 | J-11 | J-12 | 448.3 | 8 | 130 | -508.905 | -2.3437 | 3.2482 | OK | 0 | 1.852 | 28.75 | 0 | 1 | 10 |
| P-12 | J-12 | J-13 | 25 | 8 | 130 | -513.071 | -0.1327 | 3.2748 | OK | 0 | 1.852 | 24.5833 | 0 | 1 | 11 |
| P-13 | J-13 | J-14 | 470.3 | 8 | 130 | -514.738 | -2.5112 | 3.2855 | OK | 0 | 1.852 | 22.9167 | 0 | 1 | 12 |
| P-14 | J-14 | J-6 | 316 | 8 | 130 | -537.655 | -1.829 | 3.4317 | OK | 0 | 1.852 | 0 | 0 | 1 | 13 |
| P-15 | J-12 | J-15 | 261 | 4 | 130 | 2.0833 | 0.0015 | 0.0532 | OK | 0.0004 | 1.852 | 2.0833 | 0 | 0 |   |
| S-1 | R-1 | J-1 | Supply curve |   |   | 1242.39 | 9.0097 |   |   | 0 | 1.85 | 1563.33 | -1 | 0 |   |
| S-2 | R-2 | J-8 | Supply curve |   |   | 320.945 | 9.7815 |   |   | 0.0002 | 1.85 | 0 | 1 | 0 |   |
| Junction | Hydrant | Elevation, ft | Demand, gpm | Fire flow, gpm | Total, gpm | HGL, ft | Pressure, psi | Pressure check | Continuity residual, gpm |   |   |   |   |   |   |
| J-1 |   | 670.7 | 0.8333 | 0 | 0.8333 | 859.41 | 81.6928 | OK | -0 |   |   |   |   |   |   |
| J-2 | FH-1 | 689.3 | 15.8333 | 0 | 15.8333 | 858.188 | 73.1117 | OK | -0 |   |   |   |   |   |   |
| J-3 |   | 692.3 | 2.9167 | 0 | 2.9167 | 858.055 | 71.7554 | OK | 0 |   |   |   |   |   |   |
| J-4 |   | 722 | 1.6667 | 0 | 1.6667 | 857.989 | 58.8698 | OK | -0 |   |   |   |   |   |   |
| J-5 | FH-2 | 722.5 | 1.6667 | 0 | 1.6667 | 857.977 | 58.648 | OK | 0 |   |   |   |   |   |   |
| J-6 |   | 728.7 | 1.25 | 0 | 1.25 | 857.634 | 55.8154 | OK | 0 |   |   |   |   |   |   |
| J-7 | FH-3 | 728.5 | 1.25 | 0 | 1.25 | 857.688 | 55.9258 | OK | 0 |   |   |   |   |   |   |
| J-8 |   | 723.2 | 1.25 | 0 | 1.25 | 858.298 | 58.4842 | OK | 0 |   |   |   |   |   |   |
| J-9 | FH-4 | 746.9 | 2.5 | 0 | 2.5 | 857.989 | 48.0904 | OK | 0 |   |   |   |   |   |   |
| J-10 | FH-5 | 783 | 2.9167 | 0 | 2.9167 | 857.989 | 32.4626 | OK | 0 |   |   |   |   |   |   |
| J-11 | FH-6 | 669.7 | 2.5 | 1500 | 1502.5 | 850.817 | 78.4056 | OK | 0 |   |   |   |   |   |   |
| J-12 |   | 658.4 | 2.0833 | 0 | 2.0833 | 853.161 | 84.312 | OK | -0 |   |   |   |   |   |   |
| J-13 | FH-7 | 659.9 | 1.6667 | 0 | 1.6667 | 853.293 | 83.7201 | OK | 0 |   |   |   |   |   |   |
| J-14 | FH-8 | 698.3 | 22.9167 | 0 | 22.9167 | 855.805 | 68.1838 | OK | 0 |   |   |   |   |   |   |
| J-15 |   | 642.2 | 2.0833 | 0 | 2.0833 | 853.159 | 91.3243 | OK | 0 |   |   |   |   |   |   |
| Closure check, ft |   |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |   |   |

… (more columns in the original file)

… (10 more sheets in the original file: Fire FH-7, Fire FH-8, Fire Summary, 12-inch Justification, Static by Lot, Hydrant Coverage, Crossings, Material Schedule, PRV Lots, Takeoff)

## LB3\_Water\_Distribution\_Plan\_W-1\_W-2.dxf

[Open the file](output/LB3_Water_Distribution_Plan_W-1_W-2.dxf) · CAD drawing (DXF), 757 KB

```
Drawing with 1,247 objects on the layers 0, Defpoints, V-PROP-LOTS, V-PROP-ROW, V-PROP-ESMT, V-PROP-TEXT, C-ROAD-CNTR, C-ROAD-CURB, C-ROAD-STAN, C-ROAD-TEXT, V-ROAD-EXST, C-SSWR-PIPE, C-SSWR-NODE, C-SSWR-TEXT, C-STRM-PIPE, C-STRM-NODE, C-STRM-TEXT, V-WATR-EXST, V-WATR-TEXT, C-ANNO-NOTE, C-WATR-PIPE-12, C-WATR-PIPE-08, C-WATR-PIPE-06, C-WATR-PIPE-04, C-WATR-SERV, C-WATR-METR, C-WATR-SYMB-PLAN, C-WATR-SYMB-DETL, C-WATR-TEXT-PLAN, C-WATR-TEXT-DETL, C-WATR-LEAD-PLAN, C-WATR-LEAD-DETL, C-WATR-PRVL, C-WATR-XING-PLAN, C-WATR-XING-DETL, C-ANNO-DETL, G-ANNO-TABL, G-ANNO-TABL-HEAD, G-ANNO-TEXT, G-ANNO-TTLB, G-ANNO-PROF, G-ANNO-VPRT
Text in the drawing:
142
FFE 673.4
143
FFE 676.8
144
FFE 684.3
145
FFE 692.4
146
FFE 699.6
147
FFE 706.4
148
FFE 713.4
149
FFE 719.6
150
FFE 743.4
151
FFE 754.1
152
FFE 764.6
153
FFE 774.7
154
FFE 784.2
155
FFE 785.0
156
FFE 784.8
157
FFE 785.0
158
FFE 785.3
159
FFE 777.0
160
FFE 766.1
161
FFE 755.6
162
FFE 744.7
163
FFE 726.8
164
FFE 728.7
165
FFE 731.4
166
FFE 731.9
167
FFE 730.2
168
FFE 728.6
169
FFE 726.9
170
FFE 725.9
171
FFE 727.1
172
FFE 729.3
173
FFE 711.9
174
FFE 704.0
175
FFE 695.5
176
FFE 688.2
177
FFE 681.3
178
FFE 672.8
179
FFE 664.6
180
FFE 646.7
181
FFE 645.2
182
FFE 644.1
183
FFE 644.1
184
FFE 644.8
185
FFE 658.1
186
FFE 661.0
187
FFE 663.1
188
FFE 668.8
189
FFE 674.4
190
FFE 681.2
191
FFE 687.1
192
FFE 692.3
193
FFE 701.7
194
FFE 707.5
195
FFE 715.1
196
FFE 721.5
197
FFE 724.6
198
FFE 727.3
199
FFE 729.1
200
FFE 704.5
201
FFE 689.7
202
FFE 674.0
203
FFE 666.3
204
FFE 660.5
205
FFE 660.3
206
FFE 662.2
207
FFE 669.9
208
FFE 680.3
209
FFE 686.6
COMMON AREA "A" / POND 1
COMMON AREA "B"
OLD TRAMWAY ROAD (EXIST. 60' R/W)
11+00
12+00
13+00
14+00
15+00
16+00
17+00
18+00
19+00
20+00
21+00
22+00
23+00
24+00
11+00
12+00
13+00
14+00
15+00
16+00
17+00
18+00
19+00
20+00
21+00
22+00
23+00
24+00
25+00
26+00
11+00
12+00
13+00
14+00
15+00
16+00
11+00
12+00
LAUREL BLUFF DRIVE
LAUREL BLUFF DRIVE
CHERT RIDGE LOOP
CHERT RIDGE LOOP
CHERT RIDGE LOOP
QUARRYMAN COURT
SLATE HOLLOW COVE
18" RCP
18" RCP
18" RCP
18" RCP
24" RCP
30" RCP
30" RCP
18" RCP
24" RCP
18" RCP
24" RCP
24" RCP
24" RCP
18" RCP
SS-1
SS-2
SS-3
SS-4
SS-5
SS-6
SS-7
SS-8
SS-9
SS-10
SS-11
SS-12
SS-13
SS-14
SS-15
SS-16
SS-17
SS-18
SS-19
EX MH 118
EX MH 204
ST-1
ST-2
ST-3
ST-4
ST-5
ST-6
ST-7
ST-8
ST-9
ST-10
ST-11
ST-12
ST-13
ST-14
ST-15
ST-16
ST-17
ST-18
ST-19
ST-20
EX ST-9
15' D.E.
15' D.E.
20' S.S.E.
EX. 12" DIP W.M. (JVWB, 1998)
EX. 8" DIP W.M. (SECTOR 2, 2021)
EX. 8" PLUG, STA 24+00
EX. 8" GV (CLOSED)
EX. F.H. EH-2217
EX. F.H. EH-2218
EX. F.H. EH-2391
LAUREL BLUFF SECTOR 2
N
LAUREL BLUFF SECTOR 3 - BASE SHEET
HOLLIS & CRANE HOMES, INC. - JOB LB-3
LOTS / R/W: C. STEPHENS PLS, PRELIM. PLAT 12/04/2025
ROADS / STORM / SANITARY: D. ALVAREZ PE, ISSUED 01/28/2026
NAD83 ALABAMA WEST (US SURVEY FT); NAVD88
MODEL UNITS: FEET.  SITE GRID ROTATED 8.6 DEG COUNTERCLOCKWISE FROM STATE PLANE
ALL ROADS BEGIN STA 10+00.  B-B CURB 28', R/W 50'
PIPE INVERTS AND ROAD GRADES: SEE LB3_Lot_Road_Utility_Tables.xlsx
B
B
P-1  79.8 LF 12" DIP
P-1  215.4 LF 12" DIP
P-3  398.0 LF 12" DIP
P-5  309.0 LF 8" DIP
P-7  276.0 LF 8" DIP
P-8  279.0 LF 8" DIP
P-9  380.0 LF 8" DIP
P-10  401.0 LF 8" DIP
P-14  316.0 LF 8" DIP
P-11  232.0 LF 8" DIP
P-13  219.7 LF 8" DIP
P-13  108.7 LF 8" DIP
P-15  261.0 LF 4" DIP
47.3
47.3
47.3
47.3
47.3
47.3
23.7
J-1  CONNECTION 1  STA 10+22
EX. 12" DIP, WET TAP, NO SHUTDOWN
12"x12" TAPPING SLEEVE, 12" TAPPING VALVE
LOWER 12" MAIN UNDER 30" STORM (C-1)
STA 11+01.8 TO 11+29.6
4-12" 45° BENDS. 4.2, 18.0 AND 5.6 LF
BETWEEN BENDS. SEE W-2
J-2 / FH-1  STA 13+45
12x12x6 TEE, 6" GV
P-2  36.0 LF 12" DIP
J-3  STA 13+81
12x12x8 TEE, 2-12" GV, 1-8" GV
J-4  STA 17+79
12x12x8 TEE, 12x8 RED., 1-12" GV, 2-8" GV
J-5 / FH-2  STA 17+90
8x8x6 TEE, 6" GV
P-4  11.0 LF 8" DIP
J-6  STA 20+99
8x8x8 TEE, 3-8" GV
J-7 / FH-3  STA 21+24
8x8x6 TEE, 6" GV
P-6  25.0 LF 8" DIP
J-8  CONNECTION 2  STA 24+00
REMOVE PLUG, 8" SOLID SLEEVE
EX. 8" GV STAYS IN PLACE. JVWB OPENS WHEN IN SERVICE.
J-9 / FH-4  STA 12+60
8x8x6 TEE, 6" GV
J-10 / FH-5  STA 16+40
8x8x6 TEE, 8" PLUG
22 LF 6" LEAD, 6" GV
J-11 / FH-6  STA 14+20
8x8x6 TEE, 6" GV
GV-11, 8" IN LINE
J-14 / FH-8  STA 22+99
8x8x6 TEE, 6" GV
GV-15, 8" IN LINE
B-1 TO B-4
4-8" 22-1/2° BENDS
B-5 TO B-8
4-8" 22-1/2° BENDS
J-12  STA 18+36
8x8x4 TEE, 2-8" GV, 1-4" GV
LOWER 8" MAIN (C-6, C-7)
STA 17+85.4 TO 18+32.1
4-8" 45° BENDS. SEE W-2
J-13 / FH-7  STA 18+61
8x8x6 TEE, 6" GV
P-12  25.0 LF 8" DIP
J-15  STA 12+80
END 4" MAIN
2" BLOW-OFF
IRR-1, 1" METER, 15 GPM
IRR-2, 1" METER, 20 GPM
C-1
C-2
C-3
C-4
C-5
C-6
C-7
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
EX. 12" DIP W.M. (JVWB, 1998)
LBD CL
8" SAN.
EDGE EX. PAVEMENT
19'
J-1  CONNECTION 1, STA 10+22
12"x12" TAPPING SLEEVE
BLOCK BEHIND SLEEVE
GV-1  12" TAPPING VALVE
P-1  12" DIP
OLD TRAMWAY ROAD
R/W
LOT 142 SERVICE
J-3  STA 13+81
12x12x8 TEE
GV-3  12"
GV-4  8"
GV-2  12"
J-2 / FH-1  STA 13+45
12x12x6 TEE, 6" GV
HYDRANT 2 FT BEHIND CURB
C-2
8" SAN.
8" SAN.
30" STORM
P-2  36.0 LF 12"
P-1
P-3
P-10  8" DIP
LBD
CHERT RIDGE LOOP
J-4  STA 17+79
12x12x8 TEE
12x8 REDUCER
GV-6  8"
GV-5  12"
GV-7  8"
J-5 / FH-2  STA 17+90
8x8x6 TEE, 6" GV
C-3
C-4
8" SAN.
18" STORM
P-8  8" DIP
P-3  12" DIP
P-5  8" DIP
QUARRYMAN COURT
J-6  STA 20+99
8x8x8 TEE
GV-8  8"
GV-9  8"
GV-10  8"
J-7 / FH-3  STA 21+24
8x8x6 TEE, 6" GV
P-6  25.0 LF 8"
P-5
P-7
P-14  8" DIP
8" SAN.
LBD CL
CHERT RIDGE LOOP
LOT 166 SERVICE
J-12  STA 18+36
8x8x4 TEE
GV-13  8"
GV-14  4"
GV-12  8"
J-13 / FH-7  STA 18+61
8x8x6 TEE, 6" GV
45° V. BENDS (2)
45° V. BENDS (2)
C-7  SANITARY BELOW
C-6  STORM ABOVE
P-11  8" DIP, LOWERED
P-15  4" DIP
P-12
24" STORM
8" SAN.
CRL CL
24" STORM
LOT 204 SERVICE
J-10 / FH-5  STA 16+40
8x8x6 TEE, 22 LF 6" LEAD
6" GV, 8" PLUG
P-9
SS-15
CENTER OF BULB, STA 16+40
LOT 156
LOT 157
LOT 155
LOT 158
LOT 154
J-15
STA 12+80
2" BLOW-OFF
P-15  4" DIP
SS-14
CENTER OF BULB, STA 12+40
8" SAN.
ST-18
LOT 180
LOT 181
LOT 182
LOT 183
LOT 184
J-8  CONNECTION 2, STA 24+00
REMOVE EX. PLUG
8" SOLID SLEEVE, RESTRAINED
EX. 8" GV, CLOSED, STAYS
JVWB OPENS WHEN IN SERVICE
P-7  8" DIP
EX. 8" DIP W.M.
18" STORM
8" SAN.
LBD CL
12'
R/W
```

## LB3\_Water\_Distribution\_Plan\_W-1\_W-2.pdf

[Open the file](output/LB3_Water_Distribution_Plan_W-1_W-2.pdf) · PDF, 448 KB

```
--- page 1 of 2 ---
142
FFE 673.4
143
FFE 676.8
144
FFE 684.3
145
FFE 692.4
146
FFE 699.6
147
FFE 706.4
148
FFE 713.4
149
FFE 719.6
150
FFE 743.4
151
FFE 754.1
152
FFE 764.6
153
FFE 774.7
154
FFE 784.2
155
FFE 785.0
156
FFE 784.8
157
FFE 785.0
158
FFE 785.3
159
FFE 777.0
160
FFE 766.1
161
FFE 755.6
162
FFE 744.7
163
FFE 726.8
164
FFE 728.7
165
FFE 731.4
166
FFE 731.9
167
FFE 730.2
168
FFE 728.6
169
FFE 726.9
170
FFE 725.9
171
FFE 727.1
172
FFE 729.3
173
FFE 711.9
174
FFE 704.0
175
FFE 695.5
176
FFE 688.2
177
FFE 681.3
178
FFE 672.8
179
FFE 664.6
180
FFE 646.7
181
FFE 645.2
182
FFE 644.1
183
FFE 644.1
184
FFE 644.8
185
FFE 658.1
186
FFE 661.0
187
FFE 663.1
188
FFE 668.8
189
FFE 674.4
190
FFE 681.2
191
FFE 687.1
192
FFE 692.3
193
FFE 701.7
194
FFE 707.5
195
FFE 715.1
196
FFE 721.5
197
FFE 724.6
198
FFE 727.3
199
FFE 729.1
200
FFE 704.5
201
FFE 689.7
202
FFE 674.0
203
FFE 666.3
204
FFE 660.5
205
FFE 660.3
206
FFE 662.2
207
FFE 669.9
208
FFE 680.3
209
FFE 686.6
COMMON AREA "A" / POND 1
COMMON AREA "B"
OLD TRAMWAY ROAD (EXIST. 60' R/W)
11+00
12+00
13+00
14+00
15+00
16+00
17+00
18+00
19+00
20+00
21+00
22+00
23+00
24+00
11+00
12+00
13+00
14+00
15+00
16+00
17+00
18+00
19+00
20+00
21+00
22+00
23+00
24+00
25+00
26+00
11+00
12+00
13+00
14+00
15+00
16+00
11+00
12+00
LAUREL BLUFF DRIVE
LAUREL BLUFF DRIVE
CHERT RIDGE LOOP
CHERT RIDGE LOOP
CHERT RIDGE LOOP
QUARRYMAN COURT
SLATE HOLLOW COVE
18" RCP
18" RCP
18" RCP
18" RCP
24" RCP
30" RCP
30" RCP
18" RCP
24" RCP
18" RCP
24" RCP
24" RCP
24" RCP
18" RCP
SS-1
SS-2
SS-3
SS-4
SS-5
SS-6
SS-7
SS-8
SS-9
SS-10
SS-11
SS-12
SS-13
SS-14
SS-15
SS-16
SS-17
SS-18
SS-19
EX MH 118
EX M
ST-1
ST-2
ST-3
ST-4
ST-5
ST-6
ST-7
ST-8
ST-9
ST-10
ST-11
ST-12
ST-13
ST-14
ST-15
ST-16
ST-17
ST-18
ST-19
ST-20
EX ST-9
15' D.E.
15' D.E.
20' S.S.E.
LAUREL BLUFF SECTOR 2
EX. 12" DIP W.M. (JVWB, 1998)
EX. 8" DIP W.M. (SECTOR 2, 2021)
EX. 8" PLUG, STA 24+00
EX. 8" GV (CLOSED)
EX. F.H. EH-2217
EX. F.H. EH-2218
EX. F.H. EH-2391
B
P-1  79.8 LF 12" DIP
P-1  215.4 LF 12" DIP
P-3  398.0 LF 12" DIP
P-5  309.0 LF 8" DIP
P-7  276.0 LF 8" DIP
P-8  279.0 LF 8" DIP
P-9  380.0 LF 8" DIP
P-10  401.0 LF 8" DIP
P-14  316.0 LF 8" DIP
P-11  232.0 LF 8" DIP
P-13  219.7 LF 8" DIP
P-13  108.7 LF 8" DIP
P-15  261.0 LF 4" DIP
47.3
47.3
47.3
47.3
47.3
47.3
23.7
J-1  CONNECTION 1  STA 10+22
EX. 12" DIP, WET TAP, NO SHUTDOWN
12"x12" TAPPING SLEEVE, 12" TAPPING VALVE
LOWER 12" MAIN UNDER 30" STORM (C-1)
STA 11+01.8 TO 11+29.6
4-12" 45° BENDS. 4.2, 18.0 AND 5.6 LF
BETWEEN BENDS. SEE W-2
J-2 / FH-1  STA 13+45
12x12x6 TEE, 6" GV
P-2  36.0 LF 12" DIP
J-3  STA 13+81
12x12x8 TEE, 2-12" GV, 1-8" GV
J-4  STA 17+79
12x12x8 TEE, 12x8 RED., 1-12" GV, 2-8" GV
J-5 / FH-2  STA 17+90
8x8x6 TEE, 6" GV
P-4  11.0 LF 8" DIP
J-6  STA 20+99
8x8x8 TEE, 3-8" GV
J-7 / FH-3  STA 21+24
8x8x6 TEE, 6" GV
P-6  25.0 LF 8" DIP
J-8  CONNECTION 2  STA 24+00
REMOVE PLUG, 8" SOLID SLEEVE
EX. 8" GV STAYS IN PLACE. JVWB OPENS WHEN IN SERVICE.
J-9 / FH-4  STA 12+60
8x8x6 TEE, 6" GV
J-10 / FH-5  STA 16+40
8x8x6 TEE, 8" PLUG
22 LF 6" LEAD, 6" GV
J-11 / FH-6  STA 14+20
8x8x6 TEE, 6" GV
GV-11, 8" IN LINE
J-14 / FH-8  STA 22+99
8x8x6 TEE, 6" GV
GV-15, 8" IN LINE
B-1 TO B-4
4-8" 22-1/2° BENDS
B-5 TO B-8
4-8" 22-1/2° BENDS
J-12  STA 18+36
8x8x4 TEE, 2-8" GV, 1-4" GV
LOWER 8" MAIN (C-6, C-7)
STA 17+85.4 TO 18+32.1
4-8" 45° BENDS. SEE W-2
J-13 / FH-7  STA 18+61
8x8x6 TEE, 6" GV
P-12  25.0 LF 8" DIP
J-15  STA 12+80
END 4" MAIN
2" BLOW-OFF
IRR-1, 1" METER, 15 GPM
IRR-2, 1" METER, 20 GPM
C-1
C-2
C-3
C-4
C-5
C-6
C-7
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
PRV
LAUREL BLUFF SECTOR 3
LB-3
02/20/2026
WATER DISTRIBUTION PLAN
1" = 80'
W-1
HOLLIS & CRANE
HOMES, INC.
LAND DEVELOPMENT ENGINEERING
2200 CAHABA PARK SOUTH, SUITE 600
BIRMINGHAM, ALABAMA
SEAL
REVISIONS
NO.
DATE
DESCRIPTION
BY
UTILITY APPROVAL
JONES VALLEY WATER BOARD
BY: ____________________
DATE: __________________
PROJECT
JOB NO.
DATE
DRAWN BY
CHECKED BY
SHEET TITLE
SCALE
SHEET NO.
JVWB PROJECT NO. D-26-014
SHEET 1 OF 2
WATER DISTRIBUTION PLAN
LAUREL BLUFF SECTOR 3, 68 LOTS.  SCALE 1" = 80'.  SEE W-2 FOR ENLARGED DETAILS, LOWERED MAIN PROFILES, AND VALVE, FITTING AND RUN TABLES.
MATERIAL SCHEDULE
ITEM
DESCRIPTION
QTY
UNIT
PIPE
1
12 in. DIP, Class 350, push-on (P-1, P-2, P-3)
757
LF
2
8 in. DIP, Class 350, push-on (P-4 to P-14)
2,941
LF
3
4 in. DIP, Class 350, push-on (P-15)
261
LF
4
6 in. DIP, Class 350, hydrant leads (7 at 3 ft, 1 at 22 ft)
43
LF
5
Add for slope length at lowered crossings: 12 in. 5 LF, 8 in. 5 LF
10
LF
FITTINGS, MJ, AWWA C153
6
12 x 12 in. tapping sleeve (Connection 1)
1
EA
7
12 x 12 x 8 in. tee (J-3, J-4)
2
EA
8
12 x 12 x 6 in. hydrant tee (J-2)
1
EA
9
12 x 8 in. reducer (north of J-4)
1
EA
10
8 x 8 x 8 in. tee (J-6)
1
EA
11
8 x 8 x 4 in. tee (J-12)
1
EA
12
8 x 8 x 6 in. hydrant tee (J-5, J-7, J-9, J-10, J-11, J-13, J-14)
7
EA
13
12 in. 45° bend (lowered main, C-1)
4
EA
14
8 in. 45° bend (lowered main, C-6 and C-7)
4
EA
15
8 in. 22-1/2° bend (B-1 to B-8)
8
EA
16
8 in. plug (J-10)
1
EA
17
8 in. solid sleeve (Connection 2, J-8)
1
EA
VALVES
18
12 in. tapping valve with box (Connection 1)
1
EA
19
12 in. gate valve with box
3
EA
20
8 in. gate valve with box
10
EA
21
4 in. gate valve with box
1
EA
22
6 in. gate valve with box (hydrant leads)
8
EA
HYDRANTS AND BLOW-OFF
23
Three-way fire hydrant, 5-1/4 in. valve opening (FH-1 to FH-8)
8
EA
24
2 in. blow-off assembly, Standard Detail W-14 (J-15)
1
EA
SERVICES
25
1 in. service with 5/8 x 3/4 in. meter and box (Lots 142-209)
68
EA
26
1 in. service with 1 in. meter and box (IRR-1, IRR-2)
2
EA
27
1 in. Type K copper, main to meter
1,892
LF
28
2 in. PVC casing, 40 services under pavement
1,309
LF
RESTRAINT (glands: one per MJ end)
29
MJ restraint glands: 12 in. 22, 8 in. 69, 6 in. 32, 4 in. 4
127
EA
30
Restrained push-on gaskets: 12 in. 41, 8 in. 108, 4 in. 8
157
EA
Pipe is plan length along the main, rounded to the foot, no allowance for waste. PRVs are by the builder and are not included.
CROSSING TABLE (ELEVATIONS IN FEET, NAVD88)
NO.
WATER
MAIN
LINE CROSSED
TYPE
STREET
STATION
FIN.
GRADE
WATER
TOP
WATER
BOTTOM
OTHER
TOP
OTHER
BOTTOM
CLEAR-
ANCE
WATER
IS
C-1
P-1, 12"
ST-4 to ST-5
30" RCP
LBD 11+15
671.09
663.20
662.10
667.91
664.83
1.63
UNDER
C-2
P-3, 12"
SS-4 to SS-5
8" PVC SAN.
LBD 14+00
693.91
690.91
689.81
684.52
683.82
5.29
OVER
C-3
P-8, 8"
SS-2 to SS-3
8" PVC SAN.
LBD 17+79
722.03
719.03
718.28
711.82
711.12
6.46
OVER
C-4
P-8, 8"
ST-1 to ST-2
18" RCP
LBD 17+79
722.03
719.03
718.28
716.43
714.51
1.85
OVER
C-5
P-9, 8"
ST-8 to ST-7
18" RCP
QC 13+55
757.56
754.56
753.81
752.00
750.09
1.81
OVER
C-6
P-11, 8"
ST-13 to ST-18
24" RCP
CRL 18+00
656.98
648.30
647.55
652.54
650.04
1.74
UNDER
C-7
P-11, 8"
SS-9 to SS-14
8" PVC SAN.
CRL 18+17
657.67
648.30
647.55
645.78
645.08
1.77
OVER
Elevations and clearance are outside to outside of pipe. 1.50 ft required. Fin. grade is street centerline grade at the station.
C-1: lower the 12" main under the storm. C-6, C-7: 8" main passes under the storm and over the sanitary. See W-2.
C-4, C-5: hold 36" cover (39" maximum) to keep 1.50 ft above the storm. LBD = Laurel Bluff Drive, QC = Quarryman Court, CRL = Chert Ridge Loop.
RESTRAINED JOINT TABLE (FEET EACH SIDE OF FITTING)
PIPE
22-1/2°
BEND
TEE,
BRANCH
DEAD END OR
IN-LINE VALVE
45° VERTICAL
UPPER BENDS
45° VERTICAL
LOWER BENDS
12x8 REDUCER
12 IN. SIDE
4 in.
-
35
70
-
-
-
6 in.
-
55
99
-
-
-
8 in.
12
80
129
54
26
-
12 in.
-
-
184
77
36
100
From JVWB Table 8-1, 200 psi test, 36 in. cover. Lengths may run through other fittings. Use MJ restraint glands and restrained push-on gaskets.
N
NAD83 ALABAMA WEST, NAVD88
SCALE IN FEET, 1" = 80'
0
40
80
160
240
BASE: LOTS AND R/W, C. STEPHENS PLS, PRELIM. PLAT 12/04/2025.
ROADS, STORM, SANITARY: D. ALVAREZ PE, ISSUED 01/28/2026.
LEGEND
PROPOSED 12" WATER MAIN
PROPOSED 8" WATER MAIN
PROPOSED 4" WATER MAIN
EXISTING WATER MAIN
GATE VALVE
PROPOSED FIRE HYDRANT
EXISTING FIRE HYDRANT
BEND
B
BLOW-OFF
1" SERVICE AND METER
1" IRRIGATION METER
C-1
CROSSING, SEE TABLE
PRV
LOT REQUIRES A PRV
STORM DRAIN
SANITARY SEWER, 8" PVC
J = JUNCTION, P = PIPE, FH = HYDRANT.
NAMES MATCH THE CALCULATIONS.
MAINS ARE 19' FROM STREET CL.
GENERAL NOTES
1. Construct to JVWB Developer Water Main Standards, July 2024, Amendment 1, and Jones Valley Water Board Project No.
D-26-014.
2. PIPE: ductile iron, Pressure Class 350, AWWA C151, cement-lined per C104, push-on joint C111, polyethylene encased per
C105.
3. FITTINGS: ductile iron compact, AWWA C153, 350 psi, mechanical joint. GATE VALVES: AWWA C509 or C515, open left, 2
in. operating nut, cast iron box.
4. HYDRANTS: AWWA C502, 250 psi, open left, three-way, 5-1/4 in. valve opening, 4-1/2 in. pumper and two 2-1/2 in. nozzles.
Set 2 ft behind back of curb. Keep 5 ft clear of driveways and inlets.
5. PRESSURE AND LEAKAGE TEST: 200 psi for 2 hours, AWWA C600.
6. DISINFECTION: AWWA C651. Take two consecutive passing bacteriological samples, 24 hours apart, per 1,200 ft of main
and at each dead end (J-10 and J-15). 3,959 ft of main requires 4 locations plus the 2 dead ends.
7. COVER: 36 in. minimum from finished grade to top of pipe. Normal cover is 36 to 48 in. Deeper only at C-1, C-6 and C-7.
8. SEPARATION: 10 ft horizontal, outside to outside, from parallel sanitary and storm lines. At crossings keep 18 in. vertical
clearance and center a full length of water pipe on the crossing. Sanitary laterals are not on the base; keep 18 in. at laterals
also.
9. NOTICE: give the Board 48 hours' notice before any tap.
10. CONNECTION 1: wet tap with tapping sleeve and valve. No shutdown will be given. CONNECTION 2: remove the plug and
connect. The existing 8 in. gate valve 12 ft north of the plug stays in place; only JVWB operates it. JVWB opens it when the
main goes into service. Both connections are required.
11. LOCATION: mains are 19 ft from street centerline, 6 ft inside the R/W. Chert Ridge Loop curves are laid on chords with
22-1/2° bends.
12. RESTRAINT: mechanical joint restraint glands and restrained push-on gaskets at all fittings, valves and dead ends, for the
lengths in the Restrained Joint Table. Concrete blocking only behind the tapping sleeve and hydrant shoes.
13. SERVICES: one 1 in. Type K copper service per lot with 5/8 x 3/4 in. meter; irrigation 1 in. service and meter. Meter box 1 ft
inside the R/W. Services under pavement are in 2 in. PVC casing that extends 2 ft beyond back of curb.
14. PRESSURE REDUCING VALVES: required on the lots listed below, on the customer side of the meter, by the builder.
LOTS REQUIRING A PRESSURE REDUCING VALVE (35 LOTS)
LOT
STREET
FFE
PSI
LOT
STREET
FFE
PSI
LOT
STREET
FFE
PSI
142
Laurel Bluff Dr.
673.4
93.8
181
Slate Hollow Cv.
645.2
106.0
193
Laurel Bluff Dr.
701.7
81.5
143
Laurel Bluff Dr.
676.8
92.3
182
Slate Hollow Cv.
644.1
106.5
200
Chert Ridge Lp.
704.5
80.3
144
Laurel Bluff Dr.
684.3
89.0
183
Slate Hollow Cv.
644.1
106.5
201
Chert Ridge Lp.
689.7
86.7
145
Laurel Bluff Dr.
692.4
85.5
184
Slate Hollow Cv.
644.8
106.1
202
Chert Ridge Lp.
674.0
93.5
146
Laurel Bluff Dr.
699.6
82.4
185
Chert Ridge Lp.
658.1
100.4
203
Chert Ridge Lp.
666.3
96.8
174
Chert Ridge Lp.
704.0
80.5
186
Chert Ridge Lp.
661.0
99.1
204
Chert Ridge Lp.
660.5
99.4
175
Chert Ridge Lp.
695.5
84.2
187
Chert Ridge Lp.
663.1
98.2
205
Chert Ridge Lp.
660.3
99.4
176
Chert Ridge Lp.
688.2
87.4
188
Chert Ridge Lp.
668.8
95.8
206
Chert Ridge Lp.
662.2
98.6
177
Chert Ridge Lp.
681.3
90.3
189
Chert Ridge Lp.
674.4
93.3
207
Chert Ridge Lp.
669.9
95.3
178
Chert Ridge Lp.
672.8
94.0
190
Chert Ridge Lp.
681.2
90.4
208
Chert Ridge Lp.
680.3
90.8
179
Chert Ridge Lp.
664.6
97.6
191
Chert Ridge Lp.
687.1
87.8
209
Chert Ridge Lp.
686.6
88.1
180
Slate Hollow Cv.
646.7
105.3
192
Chert Ridge Lp.
692.3
85.6
Static pressure at the main floor, tank overflow 890.0 ft. PRV required above 80 psi (Table 3-1).
HYDRANT TABLE
HYDRANT
JUNCTION
STREET
STATION
LEAD, FT
LOCATION
FH-1
J-2
Laurel Bluff Drive
13+45
3
SE corner Chert Ridge Loop (south)
FH-2
J-5
Laurel Bluff Drive
17+90
3
E side, at Quarryman Court
FH-3
J-7
Laurel Bluff Drive
21+24
3
NE corner Chert Ridge Loop (north)
FH-4
J-9
Quarryman Court
12+60
3
Lot line 161/162
FH-5
J-10
Quarryman Court
16+40
22
Bulb, lot line 157/158
FH-6
J-11
Chert Ridge Loop
14+20
3
Lot line 188/189
FH-7
J-13
Chert Ridge Loop
18+61
3
NE corner Slate Hollow Cove
FH-8
J-14
Chert Ridge Loop
22+99
3
Lot line 174/175
JUNCTION TABLE
JUNCTION
DESCRIPTION
STREET
STATION
ELEV.
J-1
Connection 1, tap on ex. 12 in.
LBD
10+22
670.7
J-2
FH-1 tee
LBD
13+45
689.3
J-3
Chert Ridge Loop tee (south)
LBD
13+81
692.3
J-4
Quarryman Court tee
LBD
17+79
722.0
J-5
FH-2 tee
LBD
17+90
722.5
J-6
Chert Ridge Loop tee (north)
LBD
20+99
728.7
J-7
FH-3 tee
LBD
21+24
728.5
J-8
Connection 2, ex. 8 in. plug
LBD
24+00
723.2
J-9
FH-4 tee
QC
12+60
746.9
J-10
FH-5 tee, end of 8 in. main
QC
16+40
783.0
J-11
FH-6 tee
CRL
14+20
669.7
J-12
Slate Hollow Cove tee
CRL
18+36
658.4
J-13
FH-7 tee
CRL
18+61
659.9
J-14
FH-8 tee
CRL
22+99
698.3
J-15
End of 4 in. main, blow-off
SHC
12+80
642.2
PIPE TABLE
PIPE
FROM
TO
LENGTH
IN.
P-1
J-1
J-2
323.0
12
P-2
J-2
J-3
36.0
12
P-3
J-3
J-4
398.0
12
P-4
J-4
J-5
11.0
8
P-5
J-5
J-6
309.0
8
P-6
J-6
J-7
25.0
8
P-7
J-7
J-8
276.0
8
P-8
J-4
J-9
279.0
8
P-9
J-9
J-10
380.0
8
P-10
J-3
J-11
401.0
8
P-11
J-11
J-12
448.3
8
P-12
J-12
J-13
25.0
8
P-13
J-13
J-14
470.3
8
P-14
J-14
J-6
316.0
8
P-15
J-12
J-15
261.0
4
Elevation is finished grade, feet. Length is plan length, feet. LBD, QC, CRL, SHC = Laurel Bluff Dr., Quarryman Ct., Chert Ridge Lp., Slate Hollow Cv.

--- page 2 of 2 ---
EX. 12" DIP W.M. (JVWB, 1998)
LBD CL
8" SAN.
EDGE EX. PAVEMENT
19'
OLD TRAMWAY ROAD
R/W
J-1  CONNECTION 1, STA 10+22
12"x12" TAPPING SLEEVE
BLOCK BEHIND SLEEVE
GV-1  12" TAPPING VALVE
P-1  12" DIP
LOT 142 SERVICE
8" SAN.
8" SAN.
30" STORM
LBD
CHERT RIDGE LOOP
J-3  STA 13+81
12x12x8 TEE
GV-3  12"
GV-4  8"
GV-2  12"
J-2 / FH-1  STA 13+45
12x12x6 TEE, 6" GV
HYDRANT 2 FT BEHIND CURB
C-2
P-2  36.0 LF 12"
P-1
P-3
P-10  8" DIP
8" SAN.
18" STORM
QUARRYMAN COURT
J-4  STA 17+79
12x12x8 TEE
12x8 REDUCER
GV-6  8"
GV-5  12"
GV-7  8"
J-5 / FH-2  STA 17+90
8x8x6 TEE, 6" GV
C-3
C-4
P-8  8" DIP
P-3  12" DIP
P-5  8" DIP
8" SAN.
LBD CL
CHERT RIDGE LOOP
J-6  STA 20+99
8x8x8 TEE
GV-8  8"
GV-9  8"
GV-10  8"
J-7 / FH-3  STA 21+24
8x8x6 TEE, 6" GV
P-6  25.0 LF 8"
P-5
P-7
P-14  8" DIP
LOT 166 SERVICE
24" STORM
8" SAN.
CRL CL
24" STORM
J-12  STA 18+36
8x8x4 TEE
GV-13  8"
GV-14  4"
GV-12  8"
J-13 / FH-7  STA 18+61
8x8x6 TEE, 6" GV
45° V. BENDS (2)
45° V. BENDS (2)
C-7  SANITARY BELOW
C-6  STORM ABOVE
P-11  8" DIP, LOWERED
P-15  4" DIP
P-12
LOT 204 SERVICE
SS-15
CENTER OF BULB, STA 16+40
J-10 / FH-5  STA 16+40
8x8x6 TEE, 22 LF 6" LEAD
6" GV, 8" PLUG
P-9
LOT 156
LOT 157
LOT 155
LOT 158
LOT 154
SS-14
CENTER OF BULB, STA 12+40
8" SAN.
ST-18
B
J-15
STA 12+80
2" BLOW-OFF
P-15  4" DIP
LOT 180
LOT 181
LOT 182
LOT 183
LOT 184
EX. 8" DIP W.M.
18" STORM
8" SAN.
LBD CL
12'
R/W
J-8  CONNECTION 2, STA 24+00
REMOVE EX. PLUG
8" SOLID SLEEVE, RESTRAINED
EX. 8" GV, CLOSED, STAYS
JVWB OPENS WHEN IN SERVICE
P-7  8" DIP
LAUREL BLUFF SECTOR 3
LB-3
02/20/2026
WATER DETAILS AND TABLES
AS NOTED
W-2
HOLLIS & CRANE
HOMES, INC.
LAND DEVELOPMENT ENGINEERING
2200 CAHABA PARK SOUTH, SUITE 600
BIRMINGHAM, ALABAMA
SEAL
REVISIONS
NO.
DATE
DESCRIPTION
BY
UTILITY APPROVAL
JONES VALLEY WATER BOARD
BY: ____________________
DATE: __________________
PROJECT
JOB NO.
DATE
DRAWN BY
CHECKED BY
SHEET TITLE
SCALE
SHEET NO.
JVWB PROJECT NO. D-26-014
SHEET 2 OF 2
DETAIL A:  CONNECTION 1, J-1
1" = 20'
DETAIL B:  J-2, J-3 AND FH-1
1" = 20'
DETAIL C:  J-4, J-5 AND FH-2
1" = 20'
DETAIL D:  J-6, J-7 AND FH-3
1" = 20'
DETAIL E:  J-12, J-13 AND FH-7
1" = 20'
DETAIL F:  QUARRYMAN COURT BULB, J-10 AND FH-5
1" = 20'
DETAIL G:  SLATE HOLLOW COVE BULB, J-15
1" = 20'
DETAIL H:  CONNECTION 2, J-8
1" = 20'
LOWERED 12" MAIN AT C-1, LAUREL BLUFF DRIVE
1" = 5' HORIZONTAL AND VERTICAL
662
664
666
668
670
672
674
11+00
11+10
11+20
11+30
FINISHED GRADE
30" RCP, ST-4 TO ST-5
TOP 667.91, BOTTOM 664.83
TOP OF WATER 663.20
BOTTOM 662.10
CLEARANCE 1.63 FT
12" 45°
STA 11+01.8
12" 45°
STA 11+06.0
12" 45°
STA 11+24.0
12" 45°
STA 11+29.6
36" COVER
36" COVER
LOWERED 8" MAIN AT C-6 AND C-7, CHERT RIDGE LOOP
1" = 5' HORIZONTAL AND VERTICAL
644
646
648
650
652
654
656
658
660
17+80
17+90
18+00
18+10
18+20
18+30
18+40
FINISHED GRADE
24" RCP, ST-13 TO ST-18
TOP 652.54, BOTTOM 650.04
8" PVC SANITARY, SS-9 TO SS-14
TOP 645.78, BOTTOM 645.08
TOP OF WATER 648.30, BOTTOM 647.55
CLEARANCE 1.74 FT
CLEARANCE 1.77 FT
8" 45°
STA 17+85.4
8" 45°
STA 17+91.0
8" 45°
STA 18+26.1
8" 45°
STA 18+32.1
36" COVER
48" COVER
J-12
Keep a full length of pipe centered on each crossing. C-6 and C-7 are 17.1 ft apart: cut two lengths to 17.5 ft with the joint midway.
VALVE TABLE
VALVE
SIZE, IN.
JUNCTION
LEG
STREET
STATION
TYPE
GV-1
12
J-1
North, P-1
LBD
10+26
Tapping valve
GV-2
12
J-3
South, P-2
LBD
13+77
Gate valve
GV-3
12
J-3
North, P-3
LBD
13+85
Gate valve
GV-4
8
J-3
East, P-10
CRL
10+23
Gate valve
GV-5
12
J-4
South, P-3
LBD
17+75
Gate valve
GV-6
8
J-4
North, P-4
LBD
17+84
Gate valve
GV-7
8
J-4
West, P-8
LBD
17+79
Gate valve
GV-8
8
J-6
South, P-5
LBD
20+95
Gate valve
GV-9
8
J-6
North, P-6
LBD
21+03
Gate valve
GV-10
8
J-6
East, P-14
CRL
26+11
Gate valve
GV-11
8
J-11
In line, P-10
CRL
14+11
Gate valve
GV-12
8
J-12
South, P-11
CRL
18+34
Gate valve
GV-13
8
J-12
North, P-12
CRL
18+39
Gate valve
GV-14
4
J-12
East, P-15
SHC
10+23
Gate valve
GV-15
8
J-14
In line, P-13
CRL
22+91
Gate valve
Each hydrant lead also has one 6 in. gate valve anchored to the tee. GV-7 is 15 ft right of centerline.
FITTINGS BY LOCATION
AT
FITTINGS
J-1
12x12 tapping sleeve, 12 in. tapping valve
J-2
12x12x6 tee
J-3
12x12x8 tee
J-4
12x12x8 tee, 12x8 reducer on north run
J-5
8x8x6 tee
J-6
8x8x8 tee
J-7
8x8x6 tee
J-8
8 in. solid sleeve, existing plug removed
J-9
8x8x6 tee
J-10
8x8x6 tee, 8 in. plug
J-11
8x8x6 tee
J-12
8x8x4 tee
J-13
8x8x6 tee
J-14
8x8x6 tee
J-15
2 in. blow-off, Standard Detail W-14
P-1
Four 12 in. 45° vertical bends at C-1
P-11
B-1 to B-4, 8 in. 22-1/2°; four 8 in. 45° vertical bends at C-6 and C-7
P-13
B-5 to B-8, 8 in. 22-1/2°
RUNS BETWEEN FITTINGS
PIPE
FROM
TO
LGTH, FT
IN.
P-1
J-1
45° bend
79.8
12
P-1
45° bend
45° bend
4.2
12
P-1
45° bend
45° bend
18.0
12
P-1
45° bend
45° bend
5.6
12
P-1
45° bend
J-2
215.4
12
P-2
J-2
J-3
36.0
12
P-3
J-3
J-4
398.0
12
P-4
J-4
J-5
11.0
8
P-5
J-5
J-6
309.0
8
P-6
J-6
J-7
25.0
8
P-7
J-7
J-8
276.0
8
P-8
J-4
J-9
279.0
8
P-9
J-9
J-10
380.0
8
P-10
J-3
J-11
401.0
8
P-11
J-11
B-1
23.7
8
P-11
B-1
B-2
47.3
8
P-11
B-2
B-3
47.3
8
P-11
B-3
B-4
47.3
8
P-11
B-4
45° bend
232.0
8
P-11
45° bend
45° bend
5.6
8
P-11
45° bend
45° bend
35.1
8
P-11
45° bend
45° bend
6.0
8
P-11
45° bend
J-12
4.0
8
P-12
J-12
J-13
25.0
8
P-13
J-13
B-5
219.7
8
P-13
B-5
B-6
47.3
8
P-13
B-6
B-7
47.3
8
P-13
B-7
B-8
47.3
8
P-13
B-8
J-14
108.7
8
P-14
J-14
J-6
316.0
8
P-15
J-12
J-15
261.0
4
HYDRANT SPACING
FROM
TO
FEET
EH-2217
FH-1
495
FH-1
FH-2
445
FH-2
FH-3
334
FH-3
EH-2391
421
FH-2
FH-4
290
FH-4
FH-5
380
FH-1
FH-6
475
FH-6
FH-7
441
FH-7
FH-8
438
FH-8
FH-3
379
Along street centerlines, 500 ft maximum.
Longest lot front to hydrant 284 ft, 300 ft max.
```
