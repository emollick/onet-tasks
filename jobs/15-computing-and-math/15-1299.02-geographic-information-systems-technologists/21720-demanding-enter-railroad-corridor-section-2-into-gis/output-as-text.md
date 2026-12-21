# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## section2\_entry\_log.xlsx

[Open the file](output/section2_entry_log.xlsx) · Excel workbook, 46 KB

**Sheet: Summary**

| Section 2 entry log: 540+00 to 690+00 |   |   |   |   |
|---|---|---|---|---|
| Goes with wgt\_corridor.gpkg. Coordinates are NAD83 / Pennsylvania North, US survey feet (EPSG:2271). Right and left are railroad right and left, looking South with the stations, so right is West. |   |   |   |   |
| What was entered |   |   |   |   |
| Layer | Records |   |   | Notes |
| centerline | 11 |   |   | 5 tangents and 6 curves (C-9 to C-14), drawn by coordinate geometry |
| row\_parcel | 17 |   |   | Railroad parcels 41 to 55 and 46A, plus 48A (1924 side track, not on the schedule) |
| row\_disposition | 1 |   |   | 1953 sale out of 46A |
| asset\_pt | 32 |   |   | Cards A-106 to A-137: 27 placed by station, 4 at field ties, 1 not placed (A-124) |
| control\_tie | 8 |   |   | 7 used, 1 not used (205) |
| Acres by interest code |   |   |   |   |
| Code | Acquired | Sold | Still held | Parcels |
| FEE | 19.73 | 0.77 | 18.96 | 41, 44, 45, 46, 46A (part sold), 48, 50, 52, 54, 55 |
| FEEDET | 2.16 | 0 | 2.16 | 49 |
| EASE | 4.69 | 0 | 4.69 | 42, 47, 48A, 53 |
| COND | 1.73 | 0 | 1.73 | 43 |
| UNK | 0.72 | 0 | 0.72 | 51 (no instrument found, so "acquired" here means occupied) |
| Total | 29.03 | 0.77 | 28.26 | Section 2 only. "Held" means no sale by the railroad or the Conservancy was found. It is not an opinion of title. |
| Accuracy |   |   |   |   |
| Largest residual, 7 ties used | 0.3956 |   |   |   |
| Standard (section 4) | 1.5 |   |   |   |
| Tie 205, not used | 8.5346 |   |   |   |
| Length along center line as chained, ft | 15320 |   |   |   |
| Length by subtracting stations, ft | 15000 |   |   |   |
| Parcel overlaps or gaps inside Section 2 | None |   |   |   |
| To rebuild Section 2 from the sources |   |   |   |   |
| 1. Center line: start at the point and rotation on the Center line sheet and run the 11 courses in order. The formulas are live. |   |   |   |   |
| 2. Convert printed stations to line feet with the rule on the Stations sheet. 613+60 to 616+80 occurs twice. |   |   |   |   |
| 3. Property lines: lay each source bearing, turned by its datum, through the center line at its station (Property lines sheet). Cut the offset lines (widths on the Parcels sheet) where they meet it. |   |   |   |   |
| 4. Curved parcel edges are concentric with the center line. Vertices are every 5 ft of line on all curves. |   |   |   |   |
| 5. 46A, the 1953 sale and 48A: see the Station grounds sheet. |   |   |   |   |
| 6. Cards: station to line feet, then the offset square to the center line (Cards sheet). Why each choice was made is on the Decisions sheet. |   |   |   |   |

**Sheet: Center line**

| Center line, course by course |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs: the fitted start and rotation, and what the 1918 sheets print. Everything else calculates from them. The last columns compare with the database. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Azimuths are degrees clockwise from grid North. Tangent end = start + length on the grid azimuth. Curve end = start + long chord, where chord = 2R sin(I/2) on azimuth start + or - I/2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start, East (540+00) |   |   |   |   |   | 1,351,077.10 |   |   |   |   |   |   |   |   |   |
| Start, North (540+00) |   |   |   |   |   | 671062 |   |   |   |   |   |   |   |   |   |
| Rotation, 1916 bearings to grid, deg. (1°32'10") |   |   |   |   |   | 1.5361 |   |   |   |   |   |   |   |   |   |
| 1907 bearings less 1916 bearings at the equation, deg. (3°36') |   |   |   |   |   | 3.6 |   |   |   |   |   |   |   |   |   |
| Seq | Type / curve | From sta. | To sta. | Line from | Line to | Source bearing | Survey | Source azimuth | D, deg. | I, deg. (+R, -L) | Radius, ft (chord def.) | Length, ft (true) | Grid bearing at start | Grid azimuth at start | Start East |
| 1 | TAN | 540+00.0 | 556+40.0 | 0 | 1640 | S 14°20' E | 1916 | 165.667 |   |   |   | 1640 | S 12°47'50" E | 167.203 | 1,351,077.10 |
| 2 | CUR C-9 | 556+40.0 | 564+60.0 | 1640 | 2460 | S 14°20' E | 1916 | 165.667 | 3 | 24.6 | 1910.08 | 820.094 | S 12°47'50" E | 167.203 | 1,351,440.36 |
| 3 | TAN | 564+60.0 | 583+25.0 | 2460 | 4325 | S 10°16' W | 1916 | 190.267 |   |   |   | 1865 | S 11°48'10" W | 191.803 | 1,351,447.42 |
| 4 | CUR C-10 | 583+25.0 | 589+25.0 | 4325 | 4925 | S 10°16' W | 1916 | 190.267 | 2.5 | -15 | 2292.01 | 600.048 | S 11°48'10" W | 191.803 | 1,351,065.95 |
| 5 | CUR C-11 | 589+25.0 | 595+45.0 | 4925 | 5545 | S 4°44' E | 1916 | 175.267 | 5 | -31 | 1146.28 | 620.197 | S 3°11'50" E | 176.803 | 1,351,021.06 |
| 6 | TAN | 595+45.0 | 628+10.0 | 5545 | 9130 | S 35°44' E | 1916 | 144.267 |   |   |   | 3585 | S 34°11'50" E | 145.803 | 1,351,217.46 |
| 7 | CUR C-12 | 628+10.0 | 637+70.0 | 9130 | 10090 | S 32°08' E | 1907 | 147.867 | 4 | 38.4 | 1432.69 | 960.195 | S 34°11'50" E | 145.803 | 1,353,232.38 |
| 8 | TAN | 637+70.0 | 655+30.0 | 10090 | 11850 | S 6°16' W | 1907 | 186.267 |   |   |   | 1760 | S 4°12'10" W | 184.203 | 1,353,476.23 |
| 9 | CUR C-13 | 655+30.0 | 659+88.3 | 11850 | 12308.3 | S 6°16' W | 1907 | 186.267 | 6 | -27.5 | 955.366 | 458.543 | S 4°12'10" W | 184.203 | 1,353,347.25 |
| 10 | CUR C-14 | 659+88.3 | 665+42.5 | 12308.3 | 12862.5 | S 21°14' E | 1907 | 158.767 | 6 | 33.25 | 955.366 | 554.42 | S 23°17'50" E | 156.703 | 1,353,422.57 |
| 11 | TAN | 665+42.5 | 690+00.0 | 12862.5 | 15320 | S 12°01' W | 1907 | 192.017 |   |   |   | 2457.5 | S 9°57'10" W | 189.953 | 1,353,486.09 |
| Equation point, 616+80.0 BK = 613+60.0 AH, line ft 7680.0: East 1352417.42, North 663880.19. It lies on seq 6, which is one straight line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S 4°44' E (seq 5) and S 21°14' E (seq 10) are not printed on the sheets. They are the bearing before, turned by I of C-10 and C-13. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The printed bearings close through every curve: S 14°20' E + 24°36' = S 10°16' W; less 15°00' and 31°00' = S 35°44' E. On 1907 bearings, S 32°08' E + 38°24' = S 6°16' W; less 27°30' plus 33°15' = S 12°01' W. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section 3 starts at the End East / End North of seq 11, on that line's grid azimuth. Its own start should not be traced. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Stations**

| Stations to line feet |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Line feet run from 540+00 = 0 along the center line as chained. Sheets 12 and 13 carry a station equation, left by the 1907 line revision: 616+80.0 BACK = 613+60.0 AHEAD. |   |   |   |   |   |   |   |   |
| BACK stations (540+00 to 616+80, sheets 11 and 12): line ft = station ft - 54,000.   AHEAD stations (613+60 to 690+00, sheets 13 and 14): line ft = station ft - 61,360 + 7,680. |   |   |   |   |   |   |   |   |
| Any station from 613+60 to 616+80 names two places 320 ft apart. Check: the cards and sheets give mileposts, miles from Erie with 0+00 = M.P. 0, so milepost = (54,000 + line ft) / 5,280. |   |   |   |   |   |   |   |   |
| Card | Item | Station | Station ft | Back or ahead | Line ft | M.P. computed | M.P. on card | Result |
| A-106 | 18" C.I. pipe | 543+15 | 54315 | BK | 315 | 10.2869 | 10.29 | Agrees |
| A-109 | 2x3 stone box | 558+05 | 55805 | BK | 1805 | 10.5691 | 10.57 | Agrees |
| A-113 | 4x4 stone box | 578+62 | 57862 | BK | 3862 | 10.9587 | 10.96 | Agrees |
| A-115 | 14-ft stone arch | 589+90 | 58990 | BK | 4990 | 11.1723 | 11.17 | Agrees |
| A-116 | Milepost 11 (from Erie) | 580+80 | 58080 | BK | 4080 | 11 | 11 | Agrees |
| A-122 | 18-ft I-beam on stone abuts, Trout Run | 614+52 | 61452 | BK | 7452 | 11.6386 | 11.64 | Agrees |
| A-123 | 30" C.I. pipe | 614+90 | 61490 | AH | 7810 | 11.7064 | 11.71 | Agrees |
| A-127 | 24" C.I. pipe | 626+35 | 62635 | AH | 8955 | 11.9233 | 11.92 | Agrees |
| A-128 | Milepost 12 (from Erie) | 630+40 | 63040 | AH | 9360 | 12 | 12 | Agrees |
| A-131 | 32-ft deck girder, W. Br. LeBoeuf Cr. | 650+24 | 65024 | AH | 11344 | 12.3758 | 12.38 | Agrees |
| A-132 | 3x4 stone box | 656+90 | 65690 | AH | 12010 | 12.5019 | 12.5 | Agrees |
| A-136 | Milepost 13 (from Erie) | 683+20 | 68320 | AH | 14640 | 13 | 13 | Agrees |
| A-137 | 3x3 stone box | 689+10 | 68910 | AH | 15230 | 13.1117 | 13.11 | Agrees |

**Sheet: Ties**

| Field ties and residuals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vernon's eight points, shot June 18, 2026. "Entered" is the same point computed from the line and parcels in the database. The start and rotation of the line were fitted to all the ties except 205 (least squares, three unknowns, scale held at 1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Along" is + South with the stations; "across" is + right (West). "If left out" refits without that tie and then predicts it, so it is an independent check. Standard: 1.5 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Description | Station | Line ft | Side | Offset | Field East | Field North | Elev. NAVD88 | Entered East | Entered North | dE | dN | Along | Across | Used |
| 201 | STONE RW W | 548+30 | 840.3 | R | 33 | 1,351,231.16 | 670235 | 1186.42 | 1,351,231.05 | 670235 | 0.11 | -0.38 | 0.4 | -0.03 | Y |
| 202 | STONE RW E | 575+00 | 3500 | L | 50 | 1,351,283.57 | 667620 | 1174.1 | 1,351,283.64 | 667620 | -0.07 | -0.07 | 0.08 | 0.06 | Y |
| 203 | CULV 10.96 CL BBL | 578+62 | 3862 | CL | 0 | 1,351,160.82 | 667276 | 1169.85 | 1,351,160.65 | 667276 | 0.17 | -0.13 | 0.09 | -0.19 | Y |
| 204 | BR 11.64 CL N BRG SEAT | 614+52 | 7452 | CL | 0 | 1,352,289.14 | 664069 | 1161.33 | 1,352,289.27 | 664069 | -0.13 | -0.13 | 0.03 | 0.18 | Y |
| 205 | STONE RW E | 640+00 | 10320 | L | 50 | 1,353,516.29 | 661533 | 1166.71 | 1,353,509.24 | 661538 | 7.05 | -4.81 | 4.28 | -7.38 | N |
| 206 | BR 12.38 CL N BRG SEAT | 650+24 | 11344 | CL | 0 | 1,353,384.35 | 660520 | 1158.2 | 1,353,384.33 | 660520 | 0.02 | 0.27 | -0.27 | 0 | Y |
| 207 | STONE RW W | 657+60 | 12083.9 | R | 33 | 1,353,326.02 | 659777 | 1163.94 | 1,353,326.19 | 659777 | -0.17 | 0.23 | -0.26 | 0.13 | Y |
| 208 | CULV 13.11 CL BBL | 689+10 | 15230 | CL | 0 | 1,353,076.94 | 656693 | 1171.58 | 1,353,076.90 | 656693 | 0.04 | 0.2 | -0.2 | -0.01 | Y |
| How the ties settle the readings of the map |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As entered |   |   |   |   |   | 0.10 to 0.40 on seven ties |   |   |   |   |   |   |   |   |   |
| 1916 bearings used as grid, no rotation |   |   |   |   |   | 22 ft at tie 201, growing to 389 ft at tie 208 |   |   |   |   |   |   |   |   |   |
| 1907 bearings on sheets 13 and 14 used as if they were 1916 bearings (line kinks at the equation) |   |   |   |   |   | 220 ft at tie 206, 453 ft at tie 208 |   |   |   |   |   |   |   |   |   |
| Station equation ignored |   |   |   |   |   | 320 ft at ties 206 and 208 |   |   |   |   |   |   |   |   |   |
| Parcel 44 with 33 ft on the East, as the schedule has it |   |   |   |   |   | about 17 ft at tie 202 |   |   |   |   |   |   |   |   |   |
| Start on the traced end of Section 1, same rotation |   |   |   |   |   | 4.1 to 4.4 ft at all seven |   |   |   |   |   |   |   |   |   |
| Curves by arc definition instead of chord |   |   |   |   |   | 0.2 to 0.8 ft. Either would pass; see D-08 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Parcels**

| Parcels: source acreage beside entered acreage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source acres are from the 1918 schedule (48A from its deed). Entered acres are computed from the polygon. No difference is more than 0.01 acre. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parcel | Grantor | Instrument | Date | Book / page | Code | From sta. | To sta. | Line from | Line to | Left, ft | Right, ft | Length, ft | Length in deed, ft | Source acres | Deed acres |
| 41 | Amos Hazen et ux | Deed | 1881-05-03 | D.B. 71, 318 | FEE | 540+00 | 548+30 | 0 | 830 | 33 | 33 | 830 | 830 | 1.26 |   |
| 42 | John C. Doolittle | Deed | 1881-05-03 | D.B. 71, 321 | EASE | 548+30 | 559+75 | 830 | 1975 | 33 | 33 | 1145 | 1145 | 1.73 |   |
| 43 | Heirs of Eliza Moorhead | Condemnation | 1882-02-27 | C.P., No. 61, Feb. Term 1882 | COND | 559+75 | 571+20 | 1975 | 3120 | 33 | 33 | 1145 | 1145 | 1.73 |   |
| 44 | Silas W. Brotherton | Deed | 1881-06-11 | D.B. 71, 377 | FEE | 571+20 | 582+00 | 3120 | 4200 | 50 | 33 | 1080 | 1080 | 2.05 | 2.0562 |
| 45 | Patrick Garvey et ux | Deed | 1881-06-11 | D.B. 71, 380 | FEE | 582+00 | 597+30 | 4200 | 5730 | 33 | 33 | 1530 | 1530 | 2.68 | 2.6812 |
| 46 | Wm. Strong Judson | Deed | 1881-04-19 | D.B. 71, 266 | FEE | 597+30 | 609+00 | 5730 | 6900 | 33 | 33 | 1170 | 1170 | 1.77 | 1.7688 |
| 46A | Wm. Strong Judson | Deed | 1889-09-02 | D.B. 94, 143 | FEE | 600+50 |   | 6050 | 6555.2 |   |   | 505.2 |   | 1.63 | 1.6313 |
| 47 | Hugh Skelly et ux | Deed | 1881-06-25 | D.B. 71, 402 | EASE | 609+00 | 615+00 | 6900 | 7500 | 33 | 33 | 600 | 600 | 0.91 |   |
| 48 | Martha A. Vincent | Deed | 1907-03-14 | D.B. 163, 58 | FEE | 615+00 | 624+80 | 7500 | 8800 | 50 | 50 | 1300 | 1300 | 2.98 | 2.98 |
| 48A | Martha A. Vincent | Deed | 1924-10-06 | D.B. 268, 77 | EASE | 615+30 | 618+00 | 7530 | 8120 |   | 30 | 590 | 590 | 0.41 | 0.41 |
| 49 | Geo. &amp; Anna Lindsley | Deed | 1907-03-14 | D.B. 163, 61 | FEEDET | 624+80 | 634+20 | 8800 | 9740 | 50 | 50 | 940 | 940 | 2.16 |   |
| 50 | F. J. Kahle | Deed | 1907-04-02 | D.B. 163, 109 | FEE | 634+20 | 642+00 | 9740 | 10520 | 50 | 50 | 780 | 780 | 1.79 |   |
| 51 |   | No record |   |   | UNK | 642+00 | 645+15 | 10520 | 10835 | 50 | 50 | 315 |   | 0.72 |   |
| 52 | Estate of Orrin Shields | Executors' deed | 1907-05-20 | D.B. 163, 204 | FEE | 645+15 | 657+60 | 10835 | 12080 | 33 | 33 | 1245 | 1245 | 1.89 |   |
| 53 | Benj. Whitley | Release | 1881-07-30 | D.B. 72, 19 | EASE | 657+60 | 668+40 | 12080 | 13160 | 33 | 33 | 1080 | 1080 | 1.64 |   |
| 54 | Corinth M. Phelps et al | Quitclaim deed | 1881-08-06 | D.B. 72, 33 | FEE | 668+40 | 679+00 | 13160 | 14220 | 41.25 | 41.25 | 1060 | 1060 | 2.01 |   |
| 55 | Jerome Waggoner et ux | Deed | 1881-08-06 | D.B. 72, 36 | FEE | 679+00 | 690+00 | 14220 | 15320 | 33 | 33 | 1100 | 1840 | 1.6679 | 2.7875 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   | 29.0279 |   |
| Sale by the railroad |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Grantee | Instrument | Date | Book / page | Code | Out of |   |   |   |   |   |   |   | Source acres |   |
| 46A-1 | LeBoeuf Grange Milling Co. | Deed | 1953-11-17 | D.B. 641, 212 | FEE | 46A |   |   |   |   |   |   |   | 0.77 |   |

… (more columns in the original file)

**Sheet: Property lines**

| Property lines and parcel corners |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each line runs through the center line at the printed station. Grid bearing = source bearing + rotation. Rotation is +1°32'10" for 1916 bearings and -2°03'50" for 1907 bearings. Corners are where the line meets the offset lines; both parcels use the same corners. 540+00 and 690+00 are cut square. |   |   |   |   |   |   |   |   |   |
| Between | Crosses at | Line ft | Source bearing | Grid bearing | Bearing from | Offset, ft (L - / R +) | Line ft opposite corner | Corner East | Corner North |
| Sec. 1 / 41 | 540+00 | 0 | square |   |   | -33 | 0 | 1,351,109.28 | 671069 |
|   |   |   |   |   |   | 0 | 0 | 1,351,077.10 | 671062 |
|   |   |   |   |   |   | 33 | 0 | 1,351,044.92 | 671054 |
| 41/42 | 548+30 | 830 | N 58°20' E | N 59°52'10" E | V-3/11, 1916 | -33 | 819.7 | 1,351,290.84 | 670270 |
|   |   |   |   |   |   | 0 | 830 | 1,351,260.95 | 670252 |
|   |   |   |   |   |   | 33 | 840.3 | 1,351,231.05 | 670235 |
| 42/43 | 559+75 | 1975 | N 70°00' E | N 71°32'10" E | V-3/11, 1916 | -33 | 1965.9 | 1,351,518.11 | 669142 |
|   |   |   |   |   |   | 0 | 1975 | 1,351,485.61 | 669131 |
|   |   |   |   |   |   | 33 | 1984.5 | 1,351,453.07 | 669120 |
| 43/44 | 571+20 | 3120 | S 88°15' E | S 86°42'50" E | V-3/11, 1916 | -50 | 3112.5 | 1,351,362.90 | 668000 |
|   |   |   |   |   |   | -33 | 3115.1 | 1,351,345.74 | 668001 |
|   |   |   |   |   |   | 0 | 3120 | 1,351,312.43 | 668003 |
|   |   |   |   |   |   | 33 | 3124.9 | 1,351,279.11 | 668004 |
| 44/45 | 582+00 | 4200 | N 74°00' E | N 73°18'10" E | D.B. 71/377: N 74° E where center line is S 12°30' W (map S 10°16' W) | -50 | 4172.9 | 1,351,146.01 | 666962 |
|   |   |   |   |   |   | -33 | 4182.1 | 1,351,127.49 | 666956 |
|   |   |   |   |   |   | 0 | 4200 | 1,351,091.52 | 666945 |
|   |   |   |   |   |   | 33 | 4217.9 | 1,351,055.55 | 666935 |
| 45/46 | 597+30 | 5730 | N 62°10' E | N 63°42'10" E | V-3/12, 1916 | -33 | 5734.6 | 1,351,351.30 | 665508 |
|   |   |   |   |   |   | 0 | 5730 | 1,351,321.44 | 665493 |
|   |   |   |   |   |   | 33 | 5725.4 | 1,351,291.57 | 665478 |
| 46/47 | 609+00 | 6900 | N 41°30' E | N 43°02'10" E | V-3/12, 1916 | -33 | 6892.5 | 1,352,002.12 | 664550 |
|   |   |   |   |   |   | 0 | 6900 | 1,351,979.03 | 664525 |
|   |   |   |   |   |   | 33 | 6907.5 | 1,351,955.93 | 664501 |
| 47/48 | 615+00 BK | 7500 | N 62°10' E | N 63°42'10" E | V-3/12, 1916 | -50 | 7506.9 | 1,352,361.51 | 664051 |
|   |   |   |   |   |   | -33 | 7504.6 | 1,352,346.12 | 664044 |
|   |   |   |   |   |   | 0 | 7500 | 1,352,316.25 | 664029 |
|   |   |   |   |   |   | 33 | 7495.4 | 1,352,286.38 | 664014 |
|   |   |   |   |   |   | 50 | 7493.1 | 1352271 | 664007 |
| 48/49 | 624+80 | 8800 | N 65°46' E | N 63°42'10" E | V-3/13, 1907 | -50 | 8806.9 | 1,353,092.16 | 662976 |
|   |   |   |   |   |   | 0 | 8800 | 1,353,046.91 | 662954 |
|   |   |   |   |   |   | 50 | 8793.1 | 1,353,001.65 | 662931 |
| 49/50 | 634+20 | 9740 | N 69°36' E | N 67°32'10" E | V-3/13, 1907 | -50 | 9729.2 | 1,353,506.51 | 662139 |
|   |   |   |   |   |   | 0 | 9740 | 1,353,459.19 | 662119 |
|   |   |   |   |   |   | 50 | 9751.7 | 1,353,411.79 | 662100 |
| 50/51 | 642+00 | 10520 | S 72°10' E | S 74°13'50" E | V-3/13, 1907 | -50 | 10530.2 | 1,353,493.83 | 661328 |
|   |   |   |   |   |   | 0 | 10520 | 1,353,444.72 | 661342 |
|   |   |   |   |   |   | 50 | 10509.8 | 1,353,395.60 | 661356 |
| 51/52 | 645+15 | 10835 | S 72°10' E | S 74°13'50" E | V-3/13, 1907 | -50 | 10845.2 | 1,353,470.75 | 661014 |
|   |   |   |   |   |   | -33 | 10841.8 | 1,353,454.05 | 661018 |
|   |   |   |   |   |   | 0 | 10835 | 1,353,421.63 | 661028 |
|   |   |   |   |   |   | 33 | 10828.2 | 1,353,389.22 | 661037 |
|   |   |   |   |   |   | 50 | 10824.8 | 1,353,372.52 | 661042 |
| 52/53 | 657+60 | 12080 | N 75°30' E | N 73°26'10" E | V-3/14, 1907 | -33 | 12075.8 | 1,353,389.93 | 659796 |
|   |   |   |   |   |   | 0 | 12080 | 1,353,358.05 | 659786 |
|   |   |   |   |   |   | 33 | 12083.9 | 1,353,326.19 | 659777 |
| 53/54 | 668+40 | 13160 | S 88°20' E | N 89°36'10" E | V-3/14, 1907 | -41.25 | 13152.5 | 1,353,476.60 | 658732 |
|   |   |   |   |   |   | -33 | 13154 | 1,353,468.22 | 658732 |
|   |   |   |   |   |   | 0 | 13160 | 1,353,434.67 | 658732 |
|   |   |   |   |   |   | 33 | 13166 | 1,353,401.13 | 658731 |
|   |   |   |   |   |   | 41.25 | 13167.5 | 1,353,392.74 | 658731 |
| 54/55 | 679+00 | 14220 | S 75°00' E | S 77°03'50" E | V-3/14, 1907 | -41.25 | 14222.1 | 1,353,291.72 | 657678 |
|   |   |   |   |   |   | -33 | 14221.7 | 1,353,283.67 | 657680 |
|   |   |   |   |   |   | 0 | 14220 | 1,353,251.46 | 657687 |
|   |   |   |   |   |   | 33 | 14218.3 | 1,353,219.26 | 657695 |
|   |   |   |   |   |   | 41.25 | 14217.9 | 1,353,211.21 | 657697 |
| 55 / Sec. 3 | 690+00 | 15320 | square |   |   | -33 | 15320 | 1,353,093.85 | 656598 |
|   |   |   |   |   |   | 0 | 15320 | 1,353,061.34 | 656604 |

… (6 more rows in the original file)

**Sheet: Station grounds**

| 46A, the 1953 sale and 48A |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 46A runs by metes and bounds. The deed takes the center line as N 33°00' W; the map has the same tangent at N 35°44' W. So deed bearings are turned -2°44' to the map and +1°32'10" to grid, -1°11'50" in all. 1 perch = 16.5 ft, 1 link = 0.66 ft. |   |   |   |   |   |   |   |   |
| 46A course | Deed distance | Distance, ft | Grid bearing | Line ft at end | Offset Rt. at end | End East | End North | Note |
| Begin: post in West line opp. 600+50 |   |   |   | 6050 | 33 | 1351474 | 665210 |   |
| S 57°00' W to a post | 7 p. 10 l. | 122.1 | S 55°48'10" W | 6050 | 155.1 | 1,351,373.01 | 665141 |   |
| S 28°30' E to a stone | 30 p. 5 l. | 498.3 | S 29°41'50" E | 6546.8 | 194.2 | 1,351,619.87 | 664708 |   |
| N 60°00' E to the right of way line | 9 p. 20 l. | 161.7 | N 58°48'10" E | 6555.2 | 33 | 1,351,757.95 | 664792 | Deed distance ends 0.28 ft past the line. Held to the line at 161.42 ft |
| Along right of way to beginning | 30 p. 15 l. | 504.9 |   | 6050 | 33 | 1351474 | 665210 | Entered 505.2 ft, 0.3 ft more than the deed |
| Area, 46A | Deed: 1 a. 101 p. = 1.63 |   |   |   |   |   |   | Entered 1.63 acres |
| 1953 sale, out of 46A (D.B. 641, p. 212) |   |   |   |   |   |   |   |   |
| Corner |   |   |   | Line ft | Offset Rt. | East | North |   |
| 603+00, 50 ft line |   |   |   | 6300 | 50 | 1,351,600.45 | 664994 |   |
| 603+00, West line of 46A |   |   |   | 6300 | 174.8 | 1,351,497.24 | 664923 |   |
| South-west corner (stone) |   |   |   | 6546.8 | 194.2 | 1,351,619.87 | 664708 |   |
| South line, 50 ft line |   |   |   | 6554.3 | 50 | 1,351,743.38 | 664783 |   |
| Area, sale | Deed: 0.77 |   |   |   |   |   |   | Entered 0.77 acre. Left to us: the part North of 603+00, and the strip 33 to 50 ft Rt. South of it |
| 48A (D.B. 268, p. 77) |   |   |   |   |   |   |   |   |
| 615+30 BACK |   |   |   | 7530 | 50 | 1,352,291.76 | 663976 |   |
| 615+30 BACK |   |   |   | 7530 | 80 | 1,352,266.95 | 663959 |   |
| 618+00 AHEAD |   |   |   | 8120 | 80 | 1,352,598.55 | 663471 |   |
| 618+00 AHEAD |   |   |   | 8120 | 50 | 1,352,623.36 | 663488 |   |
| Length 590 ft, as the deed says | Deed: 0.41 |   |   |   |   |   |   | Entered 0.41 acre |

**Sheet: Cards**

| Register cards |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 32 cards fall in Section 2. S = placed from station and offset, G = at the field tie, U = not placed. All other card fields are keyed as typed. |   |   |   |   |   |   |   |   |   |   |
| Card | Type | Description | Station | Sheet | Back / ahead | Line ft | Code | East | North | Remarks in database |
| A-101 |   | Section 1, already loaded | 486+20 |   |   |   |   |   |   |   |
| A-102 |   | Section 1, already loaded | 501+75 |   |   |   |   |   |   |   |
| A-103 |   | Section 1, already loaded | 518+40 |   |   |   |   |   |   |   |
| A-104 |   | Section 1, already loaded | 527+10 |   |   |   |   |   |   |   |
| A-105 |   | Section 1, already loaded | 536+65 |   |   |   |   |   |   |   |
| A-106 | CULV | 18" C.I. pipe | 543+15 | V-3/11 | BK | 315 | S | 1,351,146.87 | 670754 |   |
| A-107 | XING | Farm crossing | 547+20 | V-3/11 | BK | 720 | S | 1,351,236.58 | 670360 | planked |
| A-108 | WIRE | Electric, overhead, 2300 v. | 551+90 | V-3/11 | BK | 1190 | S | 1,351,340.69 | 669901 | now Penelec |
| A-109 | CULV | 2x3 stone box | 558+05 | V-3/11 | BK | 1805 | S | 1,351,469.92 | 669300 | on curve |
| A-110 | SIGN | Whistle post | 562+30 | V-3/11 | BK | 2230 | S | 1,351,468.86 | 668877 |   |
| A-111 | XING | Public crossing, Judson Rd (T-448) | 566+85 | V-3/11 | BK | 2685 | S | 1,351,401.40 | 668428 | paved 1936 |
| A-112 | PIPE | 2" gas in 4" casing | 569+40 | V-3/11 | BK | 2940 | S | 1,351,349.24 | 668179 |   |
| A-113 | CULV | 4x4 stone box | 578+62 | V-3/11 | BK | 3862 | G | 1,351,160.82 | 667276 | Field tie 203 |
| A-114 | PIPE | 8" vitrified drain, outlet | 584+75 | V-3/12 | BK | 4475 | S | 1,351,069.80 | 666671 |   |
| A-115 | BRDG | 14-ft stone arch | 589+90 | V-3/12 | BK | 4990 | S | 1,351,026.52 | 666162 | under high fill. M.P. 11.17 agrees with station. No field tie |
| A-116 | SIGN | Milepost 11 (from Erie) | 580+80 | V-3/12 | BK | 4080 | S | 1,351,106.28 | 667065 | leaning |
| A-117 | BLDG | LeBoeuf station, frame 20x48 | 602+10 | V-3/12 | BK | 6210 | S | 1,351,553.17 | 665070 | burned 1957 |
| A-118 | XING | Public crossing, Depot St | 600+20 | V-3/12 | BK | 6020 | S | 1,351,484.43 | 665253 |   |
| A-119 | WIRE | Telephone, overhead | 607+95 | V-3/12 | BK | 6795 | S | 1,351,920.01 | 664612 |   |
| A-120 | PIPE | 3/4" water service to station | 603+60 | V-3/12 | BK | 6360 | S | 1,351,675.52 | 664972 |   |
| A-121 | XING | Farm crossing | 614+05 |   | BK | 7405 | S | 1,352,262.86 | 664108 | D.B. 71 p. 402. Station 614+05 exists twice; the crossing is Skelly's, and parcel 47 lies wholly on BACK stations |
| A-122 | BRDG | 18-ft I-beam on stone abuts, Trout Run | 614+52 | V-3/12 | BK | 7452 | G | 1,352,289.14 | 664069 | N. bearing seat. 614+52 is BACK station (sheet 12, M.P. 11.64). Field tie 204 |
| A-123 | CULV | 30" C.I. pipe | 614+90 |   | AH | 7810 | S | 1,352,490.49 | 663773 | 614+90 is AHEAD station (sheet 13, M.P. 11.71) |
| A-124 | WIRE | Electric, overhead, 12 kv. | 615+75 |   | ? |   | U |   |   | now Penelec. Not placed. 615+75 exists twice: BACK (line ft 7575) or AHEAD (line ft 7895), 320 ft apart. Card gives no sheet or M.P. Check in field |
| A-125 | PIPE | 6" gas in 10" casing | 616+20 | V-3/13 | AH | 7940 | S | 1,352,563.55 | 663665 | now National Fuel. 616+20 is AHEAD station (sheet 13) |
| A-126 | SIGN | Switch stand, S. end siding | 618+00 | V-3/13 | AH | 8120 | S | 1,352,658.10 | 663512 |   |
| A-127 | CULV | 24" C.I. pipe | 626+35 | V-3/13 | AH | 8955 | S | 1,353,134.03 | 662826 |   |
| A-128 | SIGN | Milepost 12 (from Erie) | 630+40 | V-3/13 | AH | 9360 | S | 1,353,336.82 | 662477 |   |
| A-129 | XING | Private crossing | 636+10 | V-3/13 | AH | 9930 | S | 1,353,479.03 | 661931 |   |
| A-130 | XING | Public crossing, Kahle Rd (T-439) | 646+80 | V-3/13 | AH | 11000 | S | 1,353,409.54 | 660863 |   |
| A-131 | BRDG | 32-ft deck girder, W. Br. LeBoeuf Cr. | 650+24 | V-3/13 | AH | 11344 | G | 1,353,384.35 | 660520 | N. bearing seat. Field tie 206 |
| A-132 | CULV | 3x4 stone box | 656+90 | V-3/14 | AH | 12010 | S | 1,353,348.91 | 659856 | on curve |
| A-133 | WIRE | Electric, overhead, 34.5 kv. | 663+35 | V-3/14 | AH | 12655 | S | 1,353,499.56 | 659231 |   |
| A-134 | XING | Farm crossing | 671+25 | V-3/14 | AH | 13445 | S | 1,353,385.41 | 658451 |   |
| A-135 | PIPE | 10" crude oil | 676+80 | V-3/14 | AH | 14000 | S | 1,353,289.49 | 657904 | line pulled 1961 |
| A-136 | SIGN | Milepost 13 (from Erie) | 683+20 | V-3/14 | AH | 14640 | S | 1,353,169.02 | 657276 |   |
| A-137 | CULV | 3x3 stone box | 689+10 | V-3/14 | AH | 15230 | G | 1,353,076.94 | 656693 | Field tie 208 |
| A-138 |   | Section 3, not loaded | 693+45 |   |   |   |   |   |   |   |
| A-139 |   | Section 3, not loaded | 704+20 |   |   |   |   |   |   |   |
| A-140 |   | Section 3, not loaded | 711+85 |   |   |   |   |   |   |   |

**Sheet: Decisions**

| Decisions made and why |   |   |   |
|---|---|---|---|
| No. | Subject | What was done | Why |
| D-01 | Where the line sits | Fitted start and rotation to seven ties: 540+00 at East 1351077.10, North 671061.65; 1916 bearings + 1°32'10" = grid. Nothing was traced from the scans. | The 1918 sheets have bearings and distances but no coordinates. The sheets say 1916 bearings are from the sun, so they should differ from grid by the convergence here, 1°30'. The ties give 1°32', which agrees. |
| D-02 | Two sets of bearings | Bearings on sheets 13 and 14 turned back 3°36' before use: 1907 bearing - 3°36' + 1°32'10" = grid. | Sheets 11 and 12 use the 1916 survey and 13 and 14 the 1907 line revision. The same tangent is S 35°44' E on one and S 32°08' E on the other. The skew property lines show it too (N 62°10' E and N 65°46' E). Used as printed, the line would be 453 ft off at culvert 13.11. |
| D-03 | Join with Section 1 | Section 2 starts where its own ties put it. Section 1 was not touched. The traced line ends 4.3 ft from the new start: 4.0 ft West and 1.5 ft past it. So parcels 40 and 41 overlap by 94 sq ft at the joint, and their side lines step 4 ft sideways. | Section 1 is locked and changes go through Andrea. Starting on its end would put all of Section 2 more than 4 ft off the ties, against a 1.5 ft standard. The standard wants the center line to read as one line, so Section 1 is the one to move. See O-01. |
| D-04 | Station equation | 616+80.0 BACK = 613+60.0 AHEAD entered at line ft 7680.0. Section 2 is 15,320 ft long, not 15,000. Remarks say BACK or AHEAD where it matters. The tangent through the equation is one record. | Printed on both sheets. The Vincent deed is 1,300 ft (980 by subtracting stations) and the 1924 deed is 590 ft (270 by subtracting). Mileposts and ties 206 and 208 agree. |
| D-05 | Tie 205 not used | Entered with used = N, residual 8.53 ft. It took no part in the fit. | The stone is 4.3 ft South and 7.4 ft East of where 640+00, 50 ft left should be. The other seven agree within 0.4 ft, including the two on either side (204 and 206). Vernon found it in a concrete collar by a driveway, so it has probably been reset. |
| D-06 | Parcel 44 widths | 50 ft left (East), 33 ft right (West). | The deed says 50 ft Easterly and 33 ft Westerly. The schedule and sheets 11 and 12 have it the other way. No later instrument changes it, and the stone at 575+00 East (tie 202) is at 50 ft within 0.1 ft. The acreage is the same either way. |
| D-07 | Line between 44 and 45 | Laid at N 71°46' E on map bearings (grid N 73°18'10" E) through 582+00. | The map says "line per deed" and gives no bearing. The deed has N 74° E where the center line is S 12°30' W, an angle of 61°30'. The map has that center line at S 10°16' W. The angle was held. |
| D-08 | Curve radius | R = 50 / sin(D/2), the chord definition. Stations inside a curve are shared out evenly by angle. | Usual railroad practice of the period. The sheets do not say. Their lengths are 100 x I / D, which suits both. The arc definition makes radii 0.2 to 0.4 ft shorter and the fit slightly worse at 208, but it would also pass. True arc lengths run slightly longer than chained, 1.0 ft in all; line feet … |
| D-09 | No scale factor | Map feet entered as State Plane feet. | Solving for scale gave 0.99996, less than 1 ft over the whole section. Grid and height factors here amount to about 0.99995. The standard accepts State Plane acreage. |
| D-10 | 46A, station grounds | Deed bearings turned to the map by the center line bearing in the deed. Third course held to the right of way line. Widths and end station left null; line\_to computed. | The schedule sends the reader to the deed. Turned this way it closes within 0.3 ft each way and gives the deed's 1.63 acres. |
| D-11 | 48A added | 1924 side track right entered as 48A, EASE, 50 to 80 ft right, 590 ft. | Not on the 1918 schedule because it is later. It adjoins 48, so it takes the next letter. Left width is null: none of it is left of center. |
| D-12 | 51, no instrument | Entered as a gap: UNK, grantor and recording fields null, widths and length from the schedule. | Olga found nothing from 1875 to 1930. "No record" is what the schedule prints for kind of instrument. |
| D-13 | Interest codes | Coded from the granting words. 42 is EASE though captioned "Deed". 53 is EASE (release and right to use). 46 and 52 stay FEE though they mention railroad use. 49 is FEEDET. 54 is FEE. | Standard, section 3. 54 is a quitclaim, but of "all that strip of land", so land is what it passes, if the grantors had it. It could be argued the other way, so it is on Luz's reading list. If it were EASE, FEE held would drop by 2.01 acres. |
| D-14 | 55 cut at 690+00 | 1,100 of 1,840 ft entered, 1.67 acres. ac\_source left at 2.79, the figure on the source, with a remark. | Standard says inside the section limits. Anyone adding up ac\_source should use the prorated figure on the Parcels sheet. Section 3 needs the other 740 ft, about 1.12 acres. |
| D-15 | Sales | One: 46A-1, 1953. 46A is PART SOLD and not clipped. The 1912 mortgage and 1998 deed are not entered. | The mortgage was satisfied in 1946. The 1998 deed is how the Conservancy got the line, so it is not a sale out of it. It excepts the 1953 land, which agrees with the entry. |
| D-16 | Cards where stations repeat | A-121 and A-122 placed on BACK stations, A-123 and A-125 on AHEAD. A-124 not placed (U). | A-121 is Skelly's crossing, and Skelly is all on BACK stations. The others have a sheet or milepost. A-124 (12 kv. line, 615+75) has neither. Card order hints at AHEAD, but cards elsewhere are out of order. Line ft is null for the same reason. |
| D-17 | Cards with ties | A-113, A-122, A-131 and A-137 sit at Vernon's position, code G. Line ft is still the card's station. | Field position is better than computed. They differ by 0.3 ft or less. |
| D-18 | Parcel acreage | ac\_source is the schedule's figure, or the deed's for 48A. | One source throughout. Deed acreages are beside it on the Parcels sheet and agree. |
| D-19 | Skewed stones, 201 and 207 | Station is the printed crossing of the property line. line\_ft is where the stone itself stands opposite the center line (840.3 and 12083.9). | The property lines are skewed, so a stone at 33 ft is not opposite the crossing. line\_ft and offset together give the stone. |
| D-20 | Entered by, entered on | "Jorge" and 2026-07-13 on every Section 2 record. | Section 1 uses initials, but no surname was in the folder. The date is that of the request. Change either with one update if needed. |

**Sheet: Open items**

| Left open |   |   |   |
|---|---|---|---|
| No. | For | Item | Suggested next step |
| O-01 | Andrea | Section 1 does not meet Section 2 at 540+00 (4.3 ft). Section 1 has no ties, so its error further North is unknown. | Decide whether to re-enter Section 1 by coordinate geometry from sheet V-3/10. Ties at a few of its culverts would settle it. Until then, do not measure across 540+00. |
| O-02 | Surveyor | Stone at 640+00 East (tie 205) is 8.5 ft from its record position. | Do not use it as a boundary corner until the surveyor has looked at it. |
| O-03 | Surveyor | Schedule and sheets 11 and 12 show parcel 44 with the wide side West. Anyone working from them would take 17 ft on the West that the deed does not give and miss 17 ft on the East, for 1,080 ft. | Use the deed and the database. Check for neighbors' fences or uses on the East side. |
| O-04 | Surveyor | No field evidence at the station grounds or 609+00. 46A and the 1953 sale rest on the deeds alone. | Check the farm supply lot against the line 50 ft from center, South of 603+00. We hold 33 to 50 ft. |
| O-05 | Vernon | A-124, 12 kv. line (Erie County Electric 1931, now Penelec), could be at line ft 7575 or 7895. | One shot on the wires where they cross. The two places are 320 ft apart. Or ask Penelec for agreement L-731. |
| O-06 | Bridge engineer | Bridges 11.64 and 12.38 are tied at the North bearing seat (elevations on the Ties sheet). Bridge 11.17 is placed by station only. | Tie 11.17 before using its position for design. |
| O-07 | Luz | Title questions on 49, 51, 42, 47, 53, 43, 48A, 46A and 54. | See the note to Luz. |
| O-08 | Section 3 | Starts at the end of seq 11. Parcel 55 runs on to 697+40. | Check which bearings sheet V-3/15 uses. If 1907, use the same rotation. Enter the rest of parcel 55. |

## section2\_note\_to\_luz.docx

[Open the file](output/section2_note_to_luz.docx) · Word document, 38 KB

#### What we hold in Section 2 (stations 540+00 to 690+00)

To: Luz Jimenez For: state grant meeting, Friday, July 17, 2026

The railroad acquired 29.03 acres here and sold 0.77. That leaves **28.26 acres, along 2.9 miles of line**. For 18.96 of those acres the deeds grant land. The rest is rights of way, a court taking, land that may go back to the former owners, and a piece with no paper at all.

| **Code**  | **What the papers grant**                        | **Acquired** | **Sold** | **Still held** |
|-----------|--------------------------------------------------|--------------|----------|----------------|
| FEE       | Land (41, 44, 45, 46, 46A, 48, 50, 52, 54, 55)   | 19.73        | 0.77     | 18.96          |
| FEEDET    | Land, but it goes back if railway use stops (49) | 2.16         | 0        | 2.16           |
| EASE      | A right to use, not the land (42, 47, 48A, 53)   | 4.69         | 0        | 4.69           |
| COND      | Taken through the court (43)                     | 1.73         | 0        | 1.73           |
| UNK       | No paper found (51)                              | 0.72         | 0        | 0.72           |
| **Total** |                                                  | **29.03**    | **0.77** | **28.26**      |

Acres are from the new map. “Still held” means we found no later sale. It is not a title opinion: in 1998 we got only whatever the railroad still had. Parcel 51 is counted because the railroad occupied it. Parcel 55 runs on into Section 3; only its 1.67 acres here are counted.

##### Read these files before Friday

- **49, Lindsley (2.16 acres, 940 ft).** The 1907 deed lasts only while the land is used for a railway, then it goes back to the family. The tracks are gone, and our own 1998 deed calls the line “abandoned.” We may already have lost it. This is the one to take to a lawyer.

- **51, owner unknown (0.72 acre, 315 ft).** No deed was found from 1875 to 1930. The railroad’s own list says “claimant unknown.” The list says the railroad had occupied it since 1907, which shows use, not ownership.

- **42, Doolittle (1.73 acres, 1,145 ft).** It is called a deed and indexed as one, but it grants only a right of way for a railroad. Please don’t count it as land we own.

- **47, Skelly (0.91) and 53, Whitley (1.64).** These are also only rights of way for the railroad. Skelly kept a farm crossing. For 42, 47 and 53, ask whether the right covers a trail now that the railroad is gone.

- **48A, Vincent (0.41).** A 1924 right to keep a side track beside the main line. It is not on the railroad’s 1918 list, so it may be new to you. It covers a side track and nothing else.

- **43, Moorhead heirs (1.73).** Taken by court order in 1882, with no deed. The court file should show whether the railroad got the land or only its use.

- **46A, station grounds (1.63).** The railroad sold 0.77 acre in 1953, now the farm supply lot. We have 0.86 acre left, including a 17-foot strip between that lot and the main right of way.

- **54, Phelps (2.01).** I counted it as land, but it is a quitclaim. It passed only what the signers owned.

##### A fair way to put it on Friday

“We have deeds that grant land for about 19 of the 28 acres. About 6½ more came as rights of way or a court taking. We are checking title on two pieces, about 3 acres.” I would not say we own the strip from end to end. Parcels 42, 43, 47, 49, 51 and 53 each cross its full width, and none of them is a plain grant of land.

## wgt\_corridor.gpkg

[Open the file](output/wgt_corridor.gpkg) · map data, 176 KB

**Table: centerline** (12 rows)

| fid | geom | section\_no | seq | seg\_type | sta\_from | sta\_to | line\_from | line\_to | src\_bearing | grid\_bearing | curve\_dir | degree\_d | delta | radius\_ft | seg\_len\_ft |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 1 | 1 | DIG | 480+00.0 | 540+00.0 | 0 | 6000 |   |   |   |   |   |   | 6001.5 |
| 2 | (binary) | 2 | 1 | TAN | 540+00.0 | 556+40.0 | 0 | 1640 | S 14°20' E | S 12°47'50" E |   |   |   |   | 1640 |
| 3 | (binary) | 2 | 2 | CUR | 556+40.0 | 564+60.0 | 1640 | 2460 | S 14°20' E | S 12°47'50" E | R | 3°00' | 24°36' | 1910.08 | 820.09 |
| 4 | (binary) | 2 | 3 | TAN | 564+60.0 | 583+25.0 | 2460 | 4325 | S 10°16' W | S 11°48'10" W |   |   |   |   | 1865 |
| 5 | (binary) | 2 | 4 | CUR | 583+25.0 | 589+25.0 | 4325 | 4925 | S 10°16' W | S 11°48'10" W | L | 2°30' | 15°00' | 2292.01 | 600.05 |
| 6 | (binary) | 2 | 5 | CUR | 589+25.0 | 595+45.0 | 4925 | 5545 | S 4°44' E | S 3°11'50" E | L | 5°00' | 31°00' | 1146.28 | 620.2 |
| 7 | (binary) | 2 | 6 | TAN | 595+45.0 | 628+10.0 | 5545 | 9130 | S 35°44' E | S 34°11'50" E |   |   |   |   | 3585 |
| 8 | (binary) | 2 | 7 | CUR | 628+10.0 | 637+70.0 | 9130 | 10090 | S 32°08' E | S 34°11'50" E | R | 4°00' | 38°24' | 1432.69 | 960.19 |
| 9 | (binary) | 2 | 8 | TAN | 637+70.0 | 655+30.0 | 10090 | 11850 | S 6°16' W | S 4°12'10" W |   |   |   |   | 1760 |
| 10 | (binary) | 2 | 9 | CUR | 655+30.0 | 659+88.3 | 11850 | 12308.3 | S 6°16' W | S 4°12'10" W | L | 6°00' | 27°30' | 955.37 | 458.54 |
| 11 | (binary) | 2 | 10 | CUR | 659+88.3 | 665+42.5 | 12308.3 | 12862.5 | S 21°14' E | S 23°17'50" E | R | 6°00' | 33°15' | 955.37 | 554.42 |
| 12 | (binary) | 2 | 11 | TAN | 665+42.5 | 690+00.0 | 12862.5 | 15320 | S 12°01' W | S 9°57'10" W |   |   |   |   | 2457.5 |

… (more columns in the original file)

**Table: row\_parcel** (21 rows)

| fid | geom | parcel\_no | section\_no | grantor | instr\_kind | instr\_date | rec\_book | rec\_page | interest | sta\_from | sta\_to | line\_from | line\_to | width\_l\_ft | width\_r\_ft |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 37 | 1 | Township of Waterford | Deed | 1881-04-02 | D.B. 71 | 212 | EASE | 480+00 | 491+80 | 0 | 1180 | 33 | 33 |
| 2 | (binary) | 38 | 1 | Robt. &amp; Jane Ensworth | Deed | 1881-04-12 | D.B. 71 | 240 | FEE | 491+80 | 506+35 | 1180 | 2635 | 33 | 33 |
| 3 | (binary) | 39 | 1 | Lucius Boyd | Deed | 1881-04-12 | D.B. 71 | 243 | FEE | 506+35 | 524+90 | 2635 | 4490 | 33 | 33 |
| 4 | (binary) | 40 | 1 | James Carter | Deed | 1881-05-03 | D.B. 71 | 315 | FEE | 524+90 | 540+00 | 4490 | 6000 | 33 | 33 |
| 5 | (binary) | 41 | 2 | Amos Hazen et ux | Deed | 1881-05-03 | D.B. 71 | 318 | FEE | 540+00 | 548+30 | 0 | 830 | 33 | 33 |
| 6 | (binary) | 42 | 2 | John C. Doolittle | Deed | 1881-05-03 | D.B. 71 | 321 | EASE | 548+30 | 559+75 | 830 | 1975 | 33 | 33 |
| 7 | (binary) | 43 | 2 | Heirs of Eliza Moorhead | Condemnation | 1882-02-27 | C.P. | No. 61, Feb. Term 1882 | COND | 559+75 | 571+20 | 1975 | 3120 | 33 | 33 |
| 8 | (binary) | 44 | 2 | Silas W. Brotherton | Deed | 1881-06-11 | D.B. 71 | 377 | FEE | 571+20 | 582+00 | 3120 | 4200 | 50 | 33 |
| 9 | (binary) | 45 | 2 | Patrick Garvey et ux | Deed | 1881-06-11 | D.B. 71 | 380 | FEE | 582+00 | 597+30 | 4200 | 5730 | 33 | 33 |
| 10 | (binary) | 46 | 2 | Wm. Strong Judson | Deed | 1881-04-19 | D.B. 71 | 266 | FEE | 597+30 | 609+00 | 5730 | 6900 | 33 | 33 |
| 11 | (binary) | 46A | 2 | Wm. Strong Judson | Deed | 1889-09-02 | D.B. 94 | 143 | FEE | 600+50 |   | 6050 | 6555.2 |   |   |
| 12 | (binary) | 47 | 2 | Hugh Skelly et ux | Deed | 1881-06-25 | D.B. 71 | 402 | EASE | 609+00 | 615+00 | 6900 | 7500 | 33 | 33 |
| 13 | (binary) | 48 | 2 | Martha A. Vincent | Deed | 1907-03-14 | D.B. 163 | 58 | FEE | 615+00 | 624+80 | 7500 | 8800 | 50 | 50 |
| 14 | (binary) | 48A | 2 | Martha A. Vincent | Deed | 1924-10-06 | D.B. 268 | 77 | EASE | 615+30 | 618+00 | 7530 | 8120 |   | 30 |
| 15 | (binary) | 49 | 2 | Geo. &amp; Anna Lindsley | Deed | 1907-03-14 | D.B. 163 | 61 | FEEDET | 624+80 | 634+20 | 8800 | 9740 | 50 | 50 |

… (6 more rows and more columns in the original file)

**Table: row\_disposition** (1 rows)

| fid | geom | disp\_no | section\_no | parent\_parcel | grantee | instr\_kind | instr\_date | rec\_book | rec\_page | ac\_source | ac\_gis | source | remarks | entered\_by | entered\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 46A-1 | 2 | 46A | LeBoeuf Grange Milling Co. | Deed | 1953-11-17 | D.B. 641 | 212 | 0.77 | 0.77 | abstract item 18 | Part of 46A West of a line 50 ft Rt. of center line and South of a square line at 603+00. Special warranty. Excepted from the 1998 deed to the Conservancy. Now a farm supply lot | Jorge | 2026-07-13 |

**Table: asset\_pt** (37 rows)

| fid | geom | reg\_no | section\_no | asset\_type | descr | sta | line\_ft | side | offset\_ft | party | agmt\_no | agmt\_date | status | loc\_code | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | A-101 | 1 | CULV | 24" C.I. pipe | 486+20 | 620 | CL | 0 |   |   |   | In place | S |   |
| 2 | (binary) | A-102 | 1 | XING | Public crossing, Donation Rd (T-462) | 501+75 | 2175 | CL | 0 | Waterford Twp |   |   | In place | S |   |
| 3 | (binary) | A-103 | 1 | CULV | 3x3 stone box | 518+40 | 3840 | CL | 0 |   |   |   | In place | S |   |
| 4 | (binary) | A-104 | 1 | WIRE | Telephone, overhead | 527+10 | 4710 | CL | 0 | Mutual Telephone Co. | L-311 | 1909-06-01 | Cancelled | S | removed 1948 |
| 5 | (binary) | A-105 | 1 | XING | Farm crossing | 536+65 | 5665 | CL | 0 | J. Carter |   |   | In place | S |   |
| 6 | (binary) | A-106 | 2 | CULV | 18" C.I. pipe | 543+15 | 315 | CL | 0 |   |   |   | In place | S |   |
| 7 | (binary) | A-107 | 2 | XING | Farm crossing | 547+20 | 720 | CL | 0 | A. Hazen |   |   | In place | S | planked |
| 8 | (binary) | A-108 | 2 | WIRE | Electric, overhead, 2300 v. | 551+90 | 1190 | CL | 0 | Erie County Electric Co. | L-402 | 1915-08-16 | In force | S | now Penelec |
| 9 | (binary) | A-109 | 2 | CULV | 2x3 stone box | 558+05 | 1805 | CL | 0 |   |   |   | In place | S | on curve |
| 10 | (binary) | A-110 | 2 | SIGN | Whistle post | 562+30 | 2230 | R | 12 |   |   |   | Gone | S |   |
| 11 | (binary) | A-111 | 2 | XING | Public crossing, Judson Rd (T-448) | 566+85 | 2685 | CL | 0 | Waterford Twp |   |   | In place | S | paved 1936 |
| 12 | (binary) | A-112 | 2 | PIPE | 2" gas in 4" casing | 569+40 | 2940 | CL | 0 | Pennsylvania Gas Co. | L-588 | 1921-04-11 | In force | S |   |
| 13 | (binary) | A-113 | 2 | CULV | 4x4 stone box | 578+62 | 3862 | CL | 0 |   |   |   | In place | G | Field tie 203 |
| 14 | (binary) | A-114 | 2 | PIPE | 8" vitrified drain, outlet | 584+75 | 4475 | L | 30 | P. Garvey | L-097 | 1893-10-02 | In force | S |   |
| 15 | (binary) | A-115 | 2 | BRDG | 14-ft stone arch | 589+90 | 4990 | CL | 0 |   |   |   | In place | S | under high fill. M.P. 11.17 agrees with station. No field tie |

… (22 more rows and more columns in the original file)

**Table: control\_tie** (8 rows)

| fid | geom | pt\_no | section\_no | descr | sta | line\_ft | side | offset\_ft | elev\_ft | resid\_ft | used | source | remarks | entered\_by | entered\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 201 | 2 | STONE RW W | 548+30 | 840.3 | R | 33 | 1186.42 | 0.4 | Y | begay\_ties\_2026-06-18.csv; V. Begay email 2026-06-19 | Stone at Hazen/Doolittle line. Station is where that line crosses the center line; the line is skewed, so the stone stands opposite line\_ft | Jorge | 2026-07-13 |
| 2 | (binary) | 202 | 2 | STONE RW E | 575+00 | 3500 | L | 50 | 1174.1 | 0.1 | Y | begay\_ties\_2026-06-18.csv; V. Begay email 2026-06-19 | Proves 50 ft Easterly on parcel 44 (33 ft would miss by 17 ft) | Jorge | 2026-07-13 |
| 3 | (binary) | 203 | 2 | CULV 10.96 CL BBL | 578+62 | 3862 | CL | 0 | 1169.85 | 0.21 | Y | begay\_ties\_2026-06-18.csv; V. Begay email 2026-06-19 |   | Jorge | 2026-07-13 |
| 4 | (binary) | 204 | 2 | BR 11.64 CL N BRG SEAT | 614+52 | 7452 | CL | 0 | 1161.33 | 0.19 | Y | begay\_ties\_2026-06-18.csv; V. Begay email 2026-06-19 | 614+52 is BACK station | Jorge | 2026-07-13 |
| 5 | (binary) | 205 | 2 | STONE RW E | 640+00 | 10320 | L | 50 | 1166.71 | 8.53 | N | begay\_ties\_2026-06-18.csv; V. Begay email 2026-06-19 | NOT USED: 8.5 ft off, 4.3 ft South and 7.4 ft East of position; the other seven fit within 0.5 ft. In a concrete collar by a driveway; looks reset | Jorge | 2026-07-13 |
| 6 | (binary) | 206 | 2 | BR 12.38 CL N BRG SEAT | 650+24 | 11344 | CL | 0 | 1158.2 | 0.27 | Y | begay\_ties\_2026-06-18.csv; V. Begay email 2026-06-19 |   | Jorge | 2026-07-13 |
| 7 | (binary) | 207 | 2 | STONE RW W | 657+60 | 12083.9 | R | 33 | 1163.94 | 0.29 | Y | begay\_ties\_2026-06-18.csv; V. Begay email 2026-06-19 | Stone at Shields/Whitley line. Station is where that line crosses the center line; the line is skewed, so the stone stands opposite line\_ft | Jorge | 2026-07-13 |
| 8 | (binary) | 208 | 2 | CULV 13.11 CL BBL | 689+10 | 15230 | CL | 0 | 1171.58 | 0.2 | Y | begay\_ties\_2026-06-18.csv; V. Begay email 2026-06-19 |   | Jorge | 2026-07-13 |

**Table: dom\_interest** (5 rows)

| fid | code | meaning |
|---|---|---|
| 1 | FEE | Land granted |
| 2 | FEEDET | Land granted, ends or reverts if use stops |
| 3 | EASE | Right, way, privilege or release |
| 4 | COND | Court taking |
| 5 | UNK | No instrument found |

**Table: dom\_loc\_code** (3 rows)

| fid | code | meaning |
|---|---|---|
| 1 | S | Placed from station and offset |
| 2 | G | Field located |
| 3 | U | Not placed |

**Table: dom\_method** (4 rows)

| fid | code | meaning |
|---|---|---|
| 1 | COGO | Coordinate geometry |
| 2 | DIG | Heads-up digitized |
| 3 | GPS | Field GPS |
| 4 | KEY | Keyed from document |

**Table: dom\_parcel\_status** (3 rows)

| fid | code | meaning |
|---|---|---|
| 1 | HELD | All held |
| 2 | PART SOLD | Part sold by railroad |
| 3 | SOLD | All sold by railroad |
