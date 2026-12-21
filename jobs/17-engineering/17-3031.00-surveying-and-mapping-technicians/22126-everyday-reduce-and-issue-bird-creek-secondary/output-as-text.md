# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-114\_Control\_Comps.xlsx

[Open the file](output/26-114_Control_Comps.xlsx) · Excel workbook, 66 KB

**Sheet: Summary**

| 26-114 Mingo Connector, Contract 3: Bird Creek secondary control |   |   |   |   |   |
|---|---|---|---|---|---|
| Computation summary. Every value on this tab is a live link to the tab named beside it. |   |   |   |   |   |
| Closures |   |   |   |   |   |
| Closure | Obtained | Limit | Result | Source | Basis |
| Angular | +8.5 sec | 15.0 sec | WITHIN LIMIT | Traverse B20 | 9 turned angles, before balancing |
| Position | 1 : 52,195 | 1 : 20,000 | WITHIN LIMIT | Traverse B41 | After balancing, before compass rule. 0.111 ft in 5,769.0 ft |
| Levels | -0.015 ft | 0.057 ft | WITHIN LIMIT | Levels B37 | After C&amp;R, before adjustment. Run of 1.28 mi |
| New points: NAD 83(2011) epoch 2010.00, Oklahoma North 3501, grid; NAVD 88; US survey ft |   |   |   |   |   |
| Point | Northing | Easting | Elevation | Code | Monument and ties |
| HB-301 | 461230 | 2,596,371.79 | 607.816 | RBC | 5/8" rebar + red plastic cap "HBC CONTROL", flush. 24.6' E of edge of gravel haul rd; 11.2' N of culvert marker |
| HB-302 | 461563 | 2,596,807.75 | 605.268 | RBC | 5/8" rebar + cap, 0.1' down. At clearing limit; 18.3' SW of 14" pecan w/ flagging |
| HB-303 | 462289 | 2,596,698.29 | 602.444 | RBC | 5/8" rebar + cap, flush, lath both sides. S side creek, 195' back of high bank; 42.0' W of C/L Abut 1 stake |
| HB-304 | 463147 | 2,596,910.30 | 603.922 | RBC | 5/8" rebar + cap, flush, lath both sides. N side creek, 62' back of high bank; clear of crane pad |
| HB-305 | 463531 | 2,597,326.59 | 606.734 | MAG | Mag nail + washer in asphalt. Old county rd, 3.1' N of S edge of pavement; 27.5' E of sign post |
| HB-306 | 464330 | 2,597,412.21 | 609.11 | RBC | 5/8" rebar + cap, 0.2' down. W side levee toe ditch, 9.4' W of flowline |
| HB-307 | 464978 | 2,597,154.90 | 611.457 | MAG | Mag nail + washer in asphalt. Levee access rd, on C/L; 15.8' S of gate post |
| TBM-31 |   |   | 609.939 | TBM | Chiseled square, NE cor. conc. base of gauge house, about 200' NE of HB-301 |
| TBM-32 |   |   | 604.592 | TBM | RR spike in E face of 20" sycamore, 1.2' up, top of S high bank, about 190' N of HB-303 |
| TBM-33 |   |   | 608.696 | TBM | Chiseled "X" on top of N bolt, W flange of old fire hydrant, county rd, about 215' NE of HB-305 |
| How to follow a number |   |   |   |   |   |
| Control: SC-1 values, constants, limits.   Raw: collector download, all 76 records.   Met: FB 318 p 25 and ppm. |   |   |   |   |   |
| Angles and Distances: by set, with REC numbers, then means.   Traverse: balancing, compass rule, final coordinates. |   |   |   |   |   |
| Levels: FB 318 pp 27-28, C&amp;R, closure, final elevations.   Inverse: point-to-point table.   Points: descriptions and collector lines.   Checks: proofs. |   |   |   |   |   |
| Blue figures are typed from the field record or the source sheets. Black figures are formulas. Yellow marks carried results. Grey rows are VOID. |   |   |   |   |   |
| Decisions made in the reduction |   |   |   |   |   |
| 1. HB-302 set 2 (REC 21 to 24) not used. Voided in the record and FB 318 p 25 (tripod kicked). Sets 1 and 3 meaned. |   |   |   |   |   |
| 2. Full precision carried throughout (SP-07 1.3). The point-to-point table is inversed from unrounded finals; see Inverse column I for the 0.001 ft effect of rounding. |   |   |   |   |   |
| 3. C&amp;R applied to every rod reading. Only the creek setup is materially unbalanced (42 ft BS, 574 ft FS). |   |   |   |   |   |
| 4. One creek crossing was run. The reciprocal zeniths HB-303 to HB-304 are used as an independent check only (Checks tab). |   |   |   |   |   |
| 5. NX-12 and NX-21 were not levelled through. Their GPS heights on SC-1 are for identification only and are not used. |   |   |   |   |   |
| Computed by: | Marisol Oliver |   | Date: |   |   |
| Checked by: |   |   | Date: |   |   |

**Sheet: Control**

| Owner's control held, project constants and SP-07 limits |   |   |   |   |
|---|---|---|---|---|
| Source: NOEA Sheet SC-1 Rev 1 (June 12, 2026) and SP-07 Rev 4. Blue = typed from source, black = computed. |   |   |   |   |
| Horizontal control held, NAD 83(2011) epoch 2010.00, Oklahoma North 3501, US survey ft, grid |   |   |   |   |
| Point | Northing | Easting | Use | Monument and location (SC-1) |
| NX-11 | 459326 | 2,595,766.98 | Backsight | 3-1/4" alum. cap on 5/8" rebar in conc., flush. E R/W haul road, 60' S of farm gate |
| NX-12 | 460649 | 2,596,180.62 | Start | 3-1/4" alum. cap on 5/8" rebar in conc., 0.1' down. E R/W haul road, 22' E of edge of gravel |
| NX-21 | 465786 | 2,597,603.25 | Close | 3-1/4" alum. cap on 5/8" rebar in conc., flush. N side of levee access road, 30' W of steel post |
| NX-22 | 466996 | 2,597,877.69 | Foresight | 3-1/4" alum. cap on 5/8" rebar in conc., 0.2' down. W fence line, 8' E of corner post |
| Vertical control held, NAVD 88 |   |   |   |   |
| Bench mark | Elevation |   | Use | Description (SC-1) |
| BM 7 | 608.447 |   | Start | Brass disk in E end of S headwall, 48" RCP, 40' NE of NX-12 |
| BM 9 | 614.206 |   | Close | Brass disk in NW corner of concrete pad, levee gate structure, 85' E of NX-21 |
| Closing azimuths by inverse (SC-1 note 1) |   |   |   |   |
| Line | Azimuth (deg) | Azimuth | Grid dist | Use |
| NX-12 to NX-11 | 197.36 | 197°21'36" | 1386.29 | Opening azimuth, backsight from NX-12 |
| NX-21 to NX-22 | 12.77 | 12°46'12" | 1241.6 | Closing azimuth, foresight from NX-21 |
| Constants |   |   |   |   |
| Item | Value | Unit | Source | Remark |
| Project combined factor | 0.9999 | grid/ground | SC-1 | Grid distance = ground distance x combined factor. Single factor for all Contract 3 work. |
| Mean grid scale factor | 0.9999 |   | SC-1 | Check only |
| Mean elevation factor | 1 |   | SC-1 | Check only. Product of the two is proved on the Checks tab. |
| EDM constant a | 281.8 | ppm | SP-07 2.2 | ppm = a - b P / (1 + c T) |
| EDM constant b | 0.2907 |   | SP-07 2.2 |   |
| EDM constant c | 0.0037 |   | SP-07 2.2 |   |
| Millibars per in. Hg | 33.8639 | mb | SP-07 2.2 |   |
| C&amp;R coefficient | 0.0206 | ft per K² | SP-07 3.1 | K = sight length in thousands of feet |
| Angular limit per angle | 5 | sec x √N | SP-07 4 | Before balancing |
| Traverse limit, 1 : | 20000 |   | SP-07 4 | After balancing angles, before compass rule |
| Level limit | 0.05 | ft x √M | SP-07 4 | M = run length in miles; after C&amp;R, before adjustment |

**Sheet: Raw**

| Traverse raw observations, as downloaded |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-114\_Traverse\_Raw\_2026-08-18.csv, all 76 records in file order. Columns A to M are the download. N to P are computed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| JOB,26-114 MINGO CONNECTOR CONTR 3 - BIRD CREEK |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DATE,2026-08-18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CREW,K OLSON / T LEE / J OKAFOR |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| INSTRUMENT,TS-14  2 SEC  SN 1642207 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| UNITS,US SURVEY FT,ANGLES DDD.MMSS,ZENITH = 0 UP |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EDM,PPM SET 0.0,PRISM CONST APPLIED IN INSTRUMENT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MET,SEE FB 318 P 25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| REC | OCC | HI | SET | TGT | ROLE | FACE | HCR | ZEN | SLOPE\_DIST | HT | TIME | NOTE | USED | HCR deg | ZEN deg |
| 1 | NX-12 | 5.22 | 1 | NX-11 | BS | D | 0.0027 | 89.5127 | 1386.38 | 5.17 | 07:11 |   | 1 | 0.0075 | 89.8575 |
| 2 | NX-12 | 5.22 | 1 | HB-301 | FS | D | 180.513 | 90.1 | 611.792 | 5.05 | 07:12 |   | 1 | 180.857 | 90.1667 |
| 3 | NX-12 | 5.22 | 1 | HB-301 | FS | R | 0.5114 | 269.501 | 611.791 | 5.05 | 07:13 |   | 1 | 0.8539 | 269.837 |
| 4 | NX-12 | 5.22 | 1 | NX-11 | BS | R | 180.002 | 270.084 | 1386.38 | 5.17 | 07:14 |   | 1 | 180.007 | 270.144 |
| 5 | NX-12 | 5.22 | 2 | NX-11 | BS | D | 90.0028 | 89.5129 | 1386.38 | 5.17 | 07:16 |   | 1 | 90.0078 | 89.8581 |
| 6 | NX-12 | 5.22 | 2 | HB-301 | FS | D | 270.513 | 90.0956 | 611.8 | 5.05 | 07:17 |   | 1 | 270.859 | 90.1656 |
| 7 | NX-12 | 5.22 | 2 | HB-301 | FS | R | 90.5119 | 269.502 | 611.797 | 5.05 | 07:18 |   | 1 | 90.8553 | 269.837 |
| 8 | NX-12 | 5.22 | 2 | NX-11 | BS | R | 270.002 | 270.084 | 1386.39 | 5.17 | 07:19 |   | 1 | 270.007 | 270.145 |
| 9 | HB-301 | 5.18 | 1 | NX-12 | BS | D | 0.0016 | 89.5102 | 611.799 | 5.22 | 07:56 |   | 1 | 0.0044 | 89.8506 |
| 10 | HB-301 | 5.18 | 1 | HB-302 | FS | D | 214.276 | 90.1606 | 548.298 | 5.18 | 07:57 |   | 1 | 214.466 | 90.2683 |
| 11 | HB-301 | 5.18 | 1 | HB-302 | FS | R | 34.2752 | 269.44 | 548.296 | 5.18 | 07:58 |   | 1 | 34.4644 | 269.734 |
| 12 | HB-301 | 5.18 | 1 | NX-12 | BS | R | 180 | 270.09 | 611.793 | 5.22 | 07:59 |   | 1 | 180.001 | 270.151 |
| 13 | HB-301 | 5.18 | 2 | NX-12 | BS | D | 90.0043 | 89.5103 | 611.796 | 5.22 | 08:01 |   | 1 | 90.0119 | 89.8508 |
| 14 | HB-301 | 5.18 | 2 | HB-302 | FS | D | 304.282 | 90.1602 | 548.301 | 5.18 | 08:02 |   | 1 | 304.473 | 90.2672 |
| 15 | HB-301 | 5.18 | 2 | HB-302 | FS | R | 124.282 | 269.44 | 548.297 | 5.18 | 08:03 |   | 1 | 124.472 | 269.734 |
| 16 | HB-301 | 5.18 | 2 | NX-12 | BS | R | 270.004 | 270.091 | 611.792 | 5.22 | 08:04 |   | 1 | 270.011 | 270.152 |
| 17 | HB-302 | 5.31 | 1 | HB-301 | BS | D | 0.0021 | 89.4445 | 548.292 | 5.21 | 08:41 |   | 1 | 0.0058 | 89.7458 |
| 18 | HB-302 | 5.31 | 1 | HB-303 | FS | D | 118.455 | 90.1433 | 734.603 | 5.06 | 08:42 |   | 1 | 118.765 | 90.2425 |
| 19 | HB-302 | 5.31 | 1 | HB-303 | FS | R | 298.454 | 269.454 | 734.602 | 5.06 | 08:43 |   | 1 | 298.762 | 269.761 |
| 20 | HB-302 | 5.31 | 1 | HB-301 | BS | R | 180.002 | 270.153 | 548.293 | 5.21 | 08:44 |   | 1 | 180.004 | 270.257 |
| 21 | HB-302 | 5.31 | 2 | HB-301 | BS | D | 90.0005 | 89.4446 | 548.295 | 5.21 | 08:46 | VOID SEE FB 318 P 25 | 0 | 90.0014 | 89.7461 |
| 22 | HB-302 | 5.31 | 2 | HB-303 | FS | D | 208.454 | 90.1432 | 734.602 | 5.06 | 08:47 | VOID SEE FB 318 P 25 | 0 | 208.761 | 90.2422 |
| 23 | HB-302 | 5.31 | 2 | HB-303 | FS | R | 28.4613 | 269.454 | 734.604 | 5.06 | 08:48 | VOID SEE FB 318 P 25 | 0 | 28.7703 | 269.761 |
| 24 | HB-302 | 5.31 | 2 | HB-301 | BS | R | 270.004 | 270.152 | 548.3 | 5.21 | 08:49 | VOID SEE FB 318 P 25 | 0 | 270.011 | 270.256 |
| 25 | HB-302 | 5.31 | 3 | HB-301 | BS | D | 90.0011 | 89.4442 | 548.297 | 5.21 | 09:04 |   | 1 | 90.0031 | 89.745 |
| 26 | HB-302 | 5.31 | 3 | HB-303 | FS | D | 208.454 | 90.143 | 734.6 | 5.06 | 09:05 |   | 1 | 208.762 | 90.2417 |
| 27 | HB-302 | 5.31 | 3 | HB-303 | FS | R | 28.4537 | 269.454 | 734.6 | 5.06 | 09:06 |   | 1 | 28.7603 | 269.761 |
| 28 | HB-302 | 5.31 | 3 | HB-301 | BS | R | 270 | 270.152 | 548.295 | 5.21 | 09:07 |   | 1 | 270.001 | 270.256 |
| 29 | HB-303 | 5.07 | 1 | HB-302 | BS | D | 0.0021 | 89.4543 | 734.596 | 5.32 | 09:51 |   | 1 | 0.0058 | 89.7619 |
| 30 | HB-303 | 5.07 | 1 | HB-304 | FS | D | 202.272 | 89.531 | 883.882 | 5.38 | 09:52 |   | 1 | 202.456 | 89.8861 |
| 31 | HB-303 | 5.07 | 1 | HB-304 | FS | R | 22.271 | 270.065 | 883.881 | 5.38 | 09:53 |   | 1 | 22.4528 | 270.115 |
| 32 | HB-303 | 5.07 | 1 | HB-302 | BS | R | 180.001 | 270.143 | 734.603 | 5.32 | 09:54 |   | 1 | 180.004 | 270.241 |
| 33 | HB-303 | 5.07 | 2 | HB-302 | BS | D | 90.004 | 89.4541 | 734.6 | 5.32 | 09:56 |   | 1 | 90.0111 | 89.7614 |
| 34 | HB-303 | 5.07 | 2 | HB-304 | FS | D | 292.274 | 89.5306 | 883.885 | 5.38 | 09:57 |   | 1 | 292.461 | 89.885 |
| 35 | HB-303 | 5.07 | 2 | HB-304 | FS | R | 112.273 | 270.066 | 883.882 | 5.38 | 09:58 |   | 1 | 112.459 | 270.116 |
| 36 | HB-303 | 5.07 | 2 | HB-302 | BS | R | 270.003 | 270.143 | 734.597 | 5.32 | 09:59 |   | 1 | 270.009 | 270.241 |
| 37 | HB-304 | 5.25 | 1 | HB-303 | BS | D | 0.0024 | 90.0622 | 883.881 | 5.12 | 10:41 |   | 1 | 0.0067 | 90.1061 |
| 38 | HB-304 | 5.25 | 1 | HB-305 | FS | D | 213.262 | 89.4336 | 566.387 | 5.15 | 10:42 |   | 1 | 213.438 | 89.7267 |
| 39 | HB-304 | 5.25 | 1 | HB-305 | FS | R | 33.2611 | 270.163 | 566.389 | 5.15 | 10:43 |   | 1 | 33.4364 | 270.275 |
| 40 | HB-304 | 5.25 | 1 | HB-303 | BS | R | 180.002 | 269.535 | 883.884 | 5.12 | 10:44 |   | 1 | 180.006 | 269.896 |
| 41 | HB-304 | 5.25 | 2 | HB-303 | BS | D | 90.0014 | 90.0622 | 883.88 | 5.12 | 10:46 |   | 1 | 90.0039 | 90.1061 |
| 42 | HB-304 | 5.25 | 2 | HB-305 | FS | D | 303.261 | 89.4337 | 566.39 | 5.15 | 10:47 |   | 1 | 303.435 | 89.7269 |
| 43 | HB-304 | 5.25 | 2 | HB-305 | FS | R | 123.26 | 270.163 | 566.389 | 5.15 | 10:48 |   | 1 | 123.434 | 270.274 |
| 44 | HB-304 | 5.25 | 2 | HB-303 | BS | R | 270.001 | 269.534 | 883.879 | 5.12 | 10:49 |   | 1 | 270.002 | 269.895 |
| 45 | HB-305 | 5.14 | 1 | HB-304 | BS | D | 0.0021 | 90.1735 | 566.39 | 5.08 | 11:31 |   | 1 | 0.0058 | 90.2931 |
| 46 | HB-305 | 5.14 | 1 | HB-306 | FS | D | 138.486 | 89.5008 | 803.188 | 5.09 | 11:32 |   | 1 | 138.816 | 89.8356 |
| 47 | HB-305 | 5.14 | 1 | HB-306 | FS | R | 318.486 | 270.096 | 803.19 | 5.09 | 11:33 |   | 1 | 318.815 | 270.166 |
| 48 | HB-305 | 5.14 | 1 | HB-304 | BS | R | 180.002 | 269.424 | 566.39 | 5.08 | 11:34 |   | 1 | 180.005 | 269.711 |
| 49 | HB-305 | 5.14 | 2 | HB-304 | BS | D | 90.0015 | 90.1731 | 566.393 | 5.08 | 11:36 |   | 1 | 90.0042 | 90.2919 |
| 50 | HB-305 | 5.14 | 2 | HB-306 | FS | D | 228.485 | 89.5013 | 803.19 | 5.09 | 11:37 |   | 1 | 228.813 | 89.8369 |

… (26 more rows in the original file)

**Sheet: Met**

| Meteorological log and EDM correction |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Field Book 318 p 25, station pressure off the field barometer. Correction per SP-07 2.2, applied to every shot from the occupied station. |   |   |   |   |   |   |   |
| Setup | Start | Temp °F | Press in. Hg | Temp °C | Press mb | Correction ppm | Scale on slope |
| NX-12 | 07:10 | 78 | 29.36 | 25.5556 | 994.244 | 17.5401 | 1 |
| HB-301 | 07:55 | 80 | 29.36 | 26.6667 | 994.244 | 18.5192 | 1 |
| HB-302 | 08:40 | 83 | 29.36 | 28.3333 | 994.244 | 19.9743 | 1 |
| HB-303 | 09:50 | 87 | 29.35 | 30.5556 | 993.905 | 21.9781 | 1 |
| HB-304 | 10:40 | 90 | 29.34 | 32.2222 | 993.567 | 23.4839 | 1 |
| HB-305 | 11:30 | 92 | 29.33 | 33.3333 | 993.228 | 24.5079 | 1 |
| HB-306 | 13:15 | 95 | 29.31 | 35 | 992.551 | 26.0736 | 1 |
| HB-307 | 14:05 | 97 | 29.3 | 36.1111 | 992.212 | 27.0791 | 1 |
| NX-21 | 14:55 | 97 | 29.29 | 36.1111 | 991.874 | 27.166 | 1 |

**Sheet: Angles**

| Horizontal angles by set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SP-07 2.1: mean direct and reverse in each set, then mean the good sets. REC numbers are the rows on the Raw tab. Angle right, backsight to foresight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup | Set | BS | FS | REC (BS D, FS D, FS R, BS R) | BS D deg | BS R deg | FS D deg | FS R deg | BS mean | FS mean | Angle deg | Angle | Used | Remark |
| NX-12 | 1 | NX-11 | HB-301 | 1, 2, 3, 4 | 0.0075 | 180.007 | 180.857 | 0.8539 | 0.0071 | 180.856 | 180.849 | 180°50'55" | 1 |   |
| NX-12 | 2 | NX-11 | HB-301 | 5, 6, 7, 8 | 90.0078 | 270.007 | 270.859 | 90.8553 | 90.0072 | 270.857 | 180.85 | 180°50'59" | 1 |   |
| HB-301 | 1 | NX-12 | HB-302 | 9, 10, 11, 12 | 0.0044 | 180.001 | 214.466 | 34.4644 | 0.0028 | 214.465 | 214.462 | 214°27'45" | 1 |   |
| HB-301 | 2 | NX-12 | HB-302 | 13, 14, 15, 16 | 90.0119 | 270.011 | 304.473 | 124.472 | 90.0114 | 304.472 | 214.461 | 214°27'39" | 1 |   |
| HB-302 | 1 | HB-301 | HB-303 | 17, 18, 19, 20 | 0.0058 | 180.004 | 118.765 | 298.762 | 0.0051 | 118.764 | 118.758 | 118°45'31" | 1 |   |
| HB-302 | 2 | HB-301 | HB-303 | 21, 22, 23, 24 | 90.0014 | 270.011 | 208.761 | 28.7703 | 90.0062 | 208.765 | 118.759 | 118°45'33" | 0 | VOID, tripod kicked, FB 318 p 25 |
| HB-302 | 3 | HB-301 | HB-303 | 25, 26, 27, 28 | 90.0031 | 270.001 | 208.762 | 28.7603 | 90.0019 | 208.761 | 118.759 | 118°45'33" | 1 |   |
| HB-303 | 1 | HB-302 | HB-304 | 29, 30, 31, 32 | 0.0058 | 180.004 | 202.456 | 22.4528 | 0.0047 | 202.454 | 202.45 | 202°26'59" | 1 |   |
| HB-303 | 2 | HB-302 | HB-304 | 33, 34, 35, 36 | 90.0111 | 270.009 | 292.461 | 112.459 | 90.0103 | 292.46 | 202.45 | 202°26'59" | 1 |   |
| HB-304 | 1 | HB-303 | HB-305 | 37, 38, 39, 40 | 0.0067 | 180.006 | 213.438 | 33.4364 | 0.0061 | 213.437 | 213.431 | 213°25'52" | 1 |   |
| HB-304 | 2 | HB-303 | HB-305 | 41, 42, 43, 44 | 90.0039 | 270.002 | 303.435 | 123.434 | 90.0032 | 303.434 | 213.431 | 213°25'53" | 1 |   |
| HB-305 | 1 | HB-304 | HB-306 | 45, 46, 47, 48 | 0.0058 | 180.005 | 138.816 | 318.815 | 0.0053 | 138.816 | 138.81 | 138°48'37" | 1 |   |
| HB-305 | 2 | HB-304 | HB-306 | 49, 50, 51, 52 | 90.0042 | 270.002 | 228.813 | 48.8128 | 90.0032 | 228.813 | 138.81 | 138°48'35" | 1 |   |
| HB-306 | 1 | HB-305 | HB-307 | 53, 54, 55, 56 | 0.0094 | 180.008 | 152.24 | 332.238 | 0.0089 | 152.239 | 152.23 | 152°13'48" | 1 |   |
| HB-306 | 2 | HB-305 | HB-307 | 57, 58, 59, 60 | 90.0028 | 270 | 242.233 | 62.2314 | 90.0012 | 242.232 | 152.231 | 152°13'52" | 1 |   |
| HB-307 | 1 | HB-306 | NX-21 | 61, 62, 63, 64 | 0.0072 | 180.007 | 230.698 | 50.6956 | 0.0072 | 230.697 | 230.69 | 230°41'23" | 1 |   |
| HB-307 | 2 | HB-306 | NX-21 | 65, 66, 67, 68 | 90.0014 | 270 | 320.694 | 140.69 | 90.0006 | 320.692 | 230.691 | 230°41'28" | 1 |   |
| NX-21 | 1 | HB-307 | NX-22 | 69, 70, 71, 72 | 0.0058 | 180.004 | 163.737 | 343.735 | 0.0049 | 163.736 | 163.731 | 163°43'53" | 1 |   |
| NX-21 | 2 | HB-307 | NX-22 | 73, 74, 75, 76 | 90.0058 | 270.004 | 253.737 | 73.7347 | 90.005 | 253.736 | 163.731 | 163°43'51" | 1 |   |
| Mean of good sets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup | Good sets |   |   |   | Angle 1 | Angle 2 |   |   | Spread sec |   | Mean deg | Mean |   |   |
| NX-12 | 2 |   |   |   | 180.849 | 180.85 |   |   | 4.5 |   | 180.849 | 180°50'57" |   |   |
| HB-301 | 2 |   |   |   | 214.462 | 214.461 |   |   | 6 |   | 214.462 | 214°27'42" |   |   |
| HB-302 | 2 |   |   |   | 118.758 | 118.759 |   |   | 2.5 |   | 118.759 | 118°45'32" |   |   |
| HB-303 | 2 |   |   |   | 202.45 | 202.45 |   |   | 0.5 |   | 202.45 | 202°26'59" |   |   |
| HB-304 | 2 |   |   |   | 213.431 | 213.431 |   |   | 0.5 |   | 213.431 | 213°25'52" |   |   |
| HB-305 | 2 |   |   |   | 138.81 | 138.81 |   |   | 2 |   | 138.81 | 138°48'36" |   |   |
| HB-306 | 2 |   |   |   | 152.23 | 152.231 |   |   | 4 |   | 152.231 | 152°13'50" |   |   |
| HB-307 | 2 |   |   |   | 230.69 | 230.691 |   |   | 5.5 |   | 230.69 | 230°41'26" |   |   |
| NX-21 | 2 |   |   |   | 163.731 | 163.731 |   |   | 2.5 |   | 163.731 | 163°43'52" |   |   |

**Sheet: Distances**

| Slope to horizontal distances by set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Slope x (1 + ppm) x sin(zenith). Zenith is the mean of direct and reverse, so the index error drops out. Ground distances on this tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup | Target | Role | Set | REC (D, R) | Zenith D deg | Zenith R deg | Zenith mean | Index err sec | Slope D | Slope R | Slope mean | ppm | Slope corr. | Horizontal ground | Used |
| NX-12 | NX-11 | BS | 1 | 1, 4 | 89.8575 | 270.144 | 89.8568 | 2.5 | 1386.38 | 1386.38 | 1386.38 | 17.5401 | 1386.41 | 1386.4 | 1 |
| NX-12 | HB-301 | FS | 1 | 2, 3 | 90.1667 | 269.837 | 90.1649 | 6.5 | 611.792 | 611.791 | 611.792 | 17.5401 | 611.802 | 611.8 | 1 |
| NX-12 | NX-11 | BS | 2 | 5, 8 | 89.8581 | 270.145 | 89.8564 | 6 | 1386.38 | 1386.39 | 1386.38 | 17.5401 | 1386.41 | 1386.4 | 1 |
| NX-12 | HB-301 | FS | 2 | 6, 7 | 90.1656 | 269.837 | 90.164 | 5.5 | 611.8 | 611.797 | 611.798 | 17.5401 | 611.809 | 611.807 | 1 |
| HB-301 | NX-12 | BS | 1 | 9, 12 | 89.8506 | 270.151 | 89.8497 | 3 | 611.799 | 611.793 | 611.796 | 18.5192 | 611.807 | 611.805 | 1 |
| HB-301 | HB-302 | FS | 1 | 10, 11 | 90.2683 | 269.734 | 90.2669 | 5 | 548.298 | 548.296 | 548.297 | 18.5192 | 548.307 | 548.301 | 1 |
| HB-301 | NX-12 | BS | 2 | 13, 16 | 89.8508 | 270.152 | 89.8496 | 4.5 | 611.796 | 611.792 | 611.794 | 18.5192 | 611.805 | 611.803 | 1 |
| HB-301 | HB-302 | FS | 2 | 14, 15 | 90.2672 | 269.734 | 90.2664 | 3 | 548.301 | 548.297 | 548.299 | 18.5192 | 548.309 | 548.303 | 1 |
| HB-302 | HB-301 | BS | 1 | 17, 20 | 89.7458 | 270.257 | 89.7443 | 5.5 | 548.292 | 548.293 | 548.293 | 19.9743 | 548.303 | 548.298 | 1 |
| HB-302 | HB-303 | FS | 1 | 18, 19 | 90.2425 | 269.761 | 90.241 | 5.5 | 734.603 | 734.602 | 734.602 | 19.9743 | 734.617 | 734.611 | 1 |
| HB-302 | HB-301 | BS | 2 | 21, 24 | 89.7461 | 270.256 | 89.7449 | 4.5 | 548.295 | 548.3 | 548.298 | 19.9743 | 548.308 | 548.303 | 0 |
| HB-302 | HB-303 | FS | 2 | 22, 23 | 90.2422 | 269.761 | 90.2407 | 5.5 | 734.602 | 734.604 | 734.603 | 19.9743 | 734.618 | 734.611 | 0 |
| HB-302 | HB-301 | BS | 3 | 25, 28 | 89.745 | 270.256 | 89.7444 | 2 | 548.297 | 548.295 | 548.296 | 19.9743 | 548.307 | 548.302 | 1 |
| HB-302 | HB-303 | FS | 3 | 26, 27 | 90.2417 | 269.761 | 90.2406 | 4 | 734.6 | 734.6 | 734.6 | 19.9743 | 734.615 | 734.608 | 1 |
| HB-303 | HB-302 | BS | 1 | 29, 32 | 89.7619 | 270.241 | 89.7604 | 5.5 | 734.596 | 734.603 | 734.6 | 21.9781 | 734.616 | 734.609 | 1 |
| HB-303 | HB-304 | FS | 1 | 30, 31 | 89.8861 | 270.115 | 89.8854 | 2.5 | 883.882 | 883.881 | 883.881 | 21.9781 | 883.901 | 883.899 | 1 |
| HB-303 | HB-302 | BS | 2 | 33, 36 | 89.7614 | 270.241 | 89.7604 | 3.5 | 734.6 | 734.597 | 734.598 | 21.9781 | 734.615 | 734.608 | 1 |
| HB-303 | HB-304 | FS | 2 | 34, 35 | 89.885 | 270.116 | 89.8847 | 1 | 883.885 | 883.882 | 883.884 | 21.9781 | 883.903 | 883.901 | 1 |
| HB-304 | HB-303 | BS | 1 | 37, 40 | 90.1061 | 269.896 | 90.105 | 4 | 883.881 | 883.884 | 883.883 | 23.4839 | 883.903 | 883.902 | 1 |
| HB-304 | HB-305 | FS | 1 | 38, 39 | 89.7267 | 270.275 | 89.726 | 2.5 | 566.387 | 566.389 | 566.388 | 23.4839 | 566.401 | 566.395 | 1 |
| HB-304 | HB-303 | BS | 2 | 41, 44 | 90.1061 | 269.895 | 90.1056 | 2 | 883.88 | 883.879 | 883.88 | 23.4839 | 883.9 | 883.899 | 1 |
| HB-304 | HB-305 | FS | 2 | 42, 43 | 89.7269 | 270.274 | 89.7265 | 1.5 | 566.39 | 566.389 | 566.389 | 23.4839 | 566.403 | 566.396 | 1 |
| HB-305 | HB-304 | BS | 1 | 45, 48 | 90.2931 | 269.711 | 90.2913 | 6.5 | 566.39 | 566.39 | 566.39 | 24.5079 | 566.404 | 566.397 | 1 |
| HB-305 | HB-306 | FS | 1 | 46, 47 | 89.8356 | 270.166 | 89.8347 | 3 | 803.188 | 803.19 | 803.189 | 24.5079 | 803.209 | 803.205 | 1 |
| HB-305 | HB-304 | BS | 2 | 49, 52 | 90.2919 | 269.71 | 90.2908 | 4 | 566.393 | 566.385 | 566.389 | 24.5079 | 566.403 | 566.396 | 1 |
| HB-305 | HB-306 | FS | 2 | 50, 51 | 89.8369 | 270.166 | 89.8356 | 5 | 803.19 | 803.185 | 803.188 | 24.5079 | 803.207 | 803.204 | 1 |
| HB-306 | HB-305 | BS | 1 | 53, 56 | 90.1689 | 269.834 | 90.1674 | 5.5 | 803.188 | 803.189 | 803.188 | 26.0736 | 803.209 | 803.206 | 1 |
| HB-306 | HB-307 | FS | 1 | 54, 55 | 89.8103 | 270.192 | 89.8089 | 5 | 697.48 | 697.481 | 697.481 | 26.0736 | 697.499 | 697.495 | 1 |
| HB-306 | HB-305 | BS | 2 | 57, 60 | 90.1683 | 269.834 | 90.1674 | 3.5 | 803.185 | 803.191 | 803.188 | 26.0736 | 803.209 | 803.206 | 1 |
| HB-306 | HB-307 | FS | 2 | 58, 59 | 89.8106 | 270.192 | 89.8092 | 5 | 697.483 | 697.481 | 697.482 | 26.0736 | 697.5 | 697.496 | 1 |
| HB-307 | HB-306 | BS | 1 | 61, 64 | 90.1853 | 269.818 | 90.1838 | 5.5 | 697.48 | 697.482 | 697.481 | 27.0791 | 697.5 | 697.496 | 1 |
| HB-307 | NX-21 | FS | 1 | 62, 63 | 89.9008 | 270.101 | 89.9001 | 2.5 | 923.678 | 923.672 | 923.675 | 27.0791 | 923.7 | 923.699 | 1 |
| HB-307 | HB-306 | BS | 2 | 65, 68 | 90.1856 | 269.817 | 90.184 | 5.5 | 697.483 | 697.481 | 697.482 | 27.0791 | 697.501 | 697.497 | 1 |
| HB-307 | NX-21 | FS | 2 | 66, 67 | 89.9017 | 270.101 | 89.9003 | 5 | 923.673 | 923.681 | 923.677 | 27.0791 | 923.702 | 923.701 | 1 |
| NX-21 | HB-307 | BS | 1 | 69, 72 | 90.1019 | 269.899 | 90.1014 | 2 | 923.679 | 923.678 | 923.678 | 27.166 | 923.704 | 923.702 | 1 |
| NX-21 | NX-22 | FS | 1 | 70, 71 | 89.8564 | 270.145 | 89.8556 | 3 | 1241.68 | 1241.68 | 1241.68 | 27.166 | 1241.71 | 1241.71 | 1 |
| NX-21 | HB-307 | BS | 2 | 73, 76 | 90.1022 | 269.899 | 90.1014 | 3 | 923.675 | 923.676 | 923.676 | 27.166 | 923.701 | 923.699 | 1 |
| NX-21 | NX-22 | FS | 2 | 74, 75 | 89.8578 | 270.145 | 89.8565 | 4.5 | 1241.68 | 1241.67 | 1241.68 | 27.166 | 1241.71 | 1241.71 | 1 |
| Leg means: good sets meaned each way, forward and back meaned, then to grid (SP-07 2.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From | To |   |   |   | Forward ground | Back ground | Fwd - back |   | Mean ground |   | Grid |   |   |   |   |
| NX-12 | HB-301 |   |   |   | 611.803 | 611.804 | -0.001 |   | 611.804 |   | 611.756 |   |   |   |   |
| HB-301 | HB-302 |   |   |   | 548.302 | 548.3 | 0.0025 |   | 548.301 |   | 548.258 |   |   |   |   |
| HB-302 | HB-303 |   |   |   | 734.609 | 734.609 | 0.0007 |   | 734.609 |   | 734.552 |   |   |   |   |
| HB-303 | HB-304 |   |   |   | 883.9 | 883.9 | -0.0001 |   | 883.9 |   | 883.831 |   |   |   |   |
| HB-304 | HB-305 |   |   |   | 566.396 | 566.396 | -0.0005 |   | 566.396 |   | 566.352 |   |   |   |   |
| HB-305 | HB-306 |   |   |   | 803.205 | 803.206 | -0.0012 |   | 803.205 |   | 803.143 |   |   |   |   |
| HB-306 | HB-307 |   |   |   | 697.496 | 697.497 | -0.0012 |   | 697.496 |   | 697.442 |   |   |   |   |
| HB-307 | NX-21 |   |   |   | 923.7 | 923.701 | -0.001 |   | 923.7 |   | 923.628 |   |   |   |   |
| Backsight and foresight check: measured to grid against the Owner's inverse (not used in the adjustment) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From | To |   |   |   | Measured ground | To grid | Published inverse | Diff | Ratio 1 : |   |   |   |   |   |   |
| NX-12 | NX-11 |   |   |   | 1386.4 | 1386.3 | 1386.29 | 0.0029 | 484032 |   |   |   |   |   |   |
| NX-21 | NX-22 |   |   |   | 1241.71 | 1241.61 | 1241.6 | 0.0076 | 162649 |   |   |   |   |   |   |

**Sheet: Traverse**

| Traverse adjustment, NX-12 to NX-21 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| SP-07 2.4: angular misclosure spread equally over the 9 turned angles, position misclosure by the compass rule. Grid, US survey ft. |   |   |   |   |   |   |   |   |   |   |
| Angles and azimuths |   |   |   |   |   |   |   |   |   |   |
| Setup | Mean angle deg | Correction sec | Balanced deg | Azimuth to next, deg | Azimuth to next | Azimuth before balancing, deg |   |   |   |   |
| NX-12 | 180.849 | -0.9444 | 180.849 | 18.2088 | 18°12'32" | 18.2091 |   |   |   |   |
| HB-301 | 214.462 | -0.9444 | 214.461 | 52.6701 | 52°40'12" | 52.6706 |   |   |   |   |
| HB-302 | 118.759 | -0.9444 | 118.759 | 351.429 | 351°25'43" | 351.429 |   |   |   |   |
| HB-303 | 202.45 | -0.9444 | 202.449 | 13.878 | 13°52'41" | 13.8791 |   |   |   |   |
| HB-304 | 213.431 | -0.9444 | 213.431 | 47.309 | 47°18'32" | 47.3103 |   |   |   |   |
| HB-305 | 138.81 | -0.9444 | 138.81 | 6.1187 | 6°07'07" | 6.1203 |   |   |   |   |
| HB-306 | 152.231 | -0.9444 | 152.23 | 338.349 | 338°20'56" | 338.351 |   |   |   |   |
| HB-307 | 230.69 | -0.9444 | 230.69 | 29.0392 | 29°02'21" | 29.0413 |   |   |   |   |
| NX-21 | 163.731 | -0.9444 | 163.731 | 12.77 | 12°46'12" | 12.7723 |   |   |   |   |
| Sum | 1615.41 | -8.4992 | 1615.41 |   |   |   |   |   |   |   |
| Angular closure |   |   |   |   |   |   |   |   |   |   |
| Angles, N | 9 |   |   |   |   |   |   |   |   |   |
| Fixed az deg | 12.77 | NX-21 to NX-22 by inverse |   |   |   |   |   |   |   |   |
| Misclosure sec | 8.4992 | Carried minus fixed, before balancing |   |   |   |   |   |   |   |   |
| Limit sec | 15 | 5" √N |   |   |   |   |   |   |   |   |
| Result | WITHIN LIMIT |   |   |   |   |   |   |   |   |   |
| Latitudes, departures and compass rule |   |   |   |   |   |   |   |   |   |   |
| Point | Grid dist to point | Latitude | Departure | Unadjusted N | Unadjusted E | Distance along | Corr N | Corr E | Final N | Final E |
| NX-12 |   |   |   | 460649 | 2,596,180.62 | 0 | 0 | 0 | 460649 | 2,596,180.62 |
| HB-301 | 611.756 | 581.122 | 191.162 | 461230 | 2,596,371.78 | 611.756 | -0.0033 | 0.0112 | 461230 | 2,596,371.79 |
| HB-302 | 548.258 | 332.466 | 435.951 | 461563 | 2,596,807.73 | 1160.01 | -0.0063 | 0.0213 | 461563 | 2,596,807.75 |
| HB-303 | 734.552 | 726.347 | -109.478 | 462289 | 2,596,698.25 | 1894.57 | -0.0103 | 0.0348 | 462289 | 2,596,698.29 |
| HB-304 | 883.831 | 858.031 | 211.992 | 463147 | 2,596,910.25 | 2778.4 | -0.015 | 0.0511 | 463147 | 2,596,910.30 |
| HB-305 | 566.352 | 384.012 | 416.28 | 463531 | 2,597,326.53 | 3344.75 | -0.0181 | 0.0615 | 463531 | 2,597,326.59 |
| HB-306 | 803.143 | 798.567 | 85.6057 | 464330 | 2,597,412.13 | 4147.89 | -0.0225 | 0.0762 | 464330 | 2,597,412.21 |
| HB-307 | 697.442 | 648.236 | -257.323 | 464978 | 2,597,154.81 | 4845.33 | -0.0262 | 0.089 | 464978 | 2,597,154.90 |
| NX-21 | 923.628 | 807.517 | 448.337 | 465786 | 2,597,603.15 | 5768.96 | -0.0312 | 0.106 | 465786 | 2,597,603.25 |
| Position closure (angles balanced, before compass rule) |   |   |   |   |   |   |   |   |   |   |
| Length, grid ft | 5768.96 |   |   |   |   |   |   |   |   |   |
| Misclosure N | 0.0312 | Computed minus published at NX-21 |   |   |   |   |   |   |   |   |
| Misclosure E | -0.106 |   |   |   |   |   |   |   |   |   |
| Linear | 0.1105 |   |   |   |   |   |   |   |   |   |
| Precision 1 : | 52194.6 |   |   |   |   |   |   |   |   |   |
| Limit 1 : | 20000 |   |   |   |   |   |   |   |   |   |
| Result | WITHIN LIMIT |   |   |   |   |   |   |   |   |   |

**Sheet: Levels**

| Differential levels, BM 7 to BM 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field Book 318 pp 27-28. SP-07 3.1: C&amp;R = 0.0206 K² subtracted from every rod reading. SP-07 3.2: misclosure spread by distance along the run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | BS + | FS - | BS dist | FS dist | C&amp;R BS | C&amp;R FS | BS corr. | FS corr. | HI | Elev before adj. | Dist along | Adj. corr. | Final elev | Remarks (FB 318) |
| BM 7 | 5.446 |   | 113 |   | 0.0003 |   | 5.4457 |   | 613.893 | 608.447 | 0 | 0 | 608.447 | p 27. NOEA bench, elev per SC-1 |
| TP-1 | 5.293 | 4.885 | 119 | 119 | 0.0003 | 0.0003 | 5.2927 | 4.8847 | 614.301 | 609.008 | 232 | 0.0005 | 609.009 |   |
| TP-2 | 5.001 | 6.266 | 124 | 125 | 0.0003 | 0.0003 | 5.0007 | 6.2657 | 613.036 | 608.035 | 476 | 0.0011 | 608.036 |   |
| HB-301 | 6.08 | 5.222 | 113 | 121 | 0.0003 | 0.0003 | 6.0797 | 5.2217 | 613.894 | 607.814 | 721 | 0.0016 | 607.816 |   |
| TBM-31 | 3.525 | 3.957 | 146 | 120 | 0.0004 | 0.0003 | 3.5246 | 3.9567 | 613.462 | 609.937 | 954 | 0.0021 | 609.939 |   |
| TP-3 | 3.391 | 5.596 | 108 | 139 | 0.0002 | 0.0004 | 3.3908 | 5.5956 | 611.257 | 607.866 | 1239 | 0.0028 | 607.869 |   |
| HB-302 | 5.368 | 5.992 | 111 | 110 | 0.0003 | 0.0002 | 5.3677 | 5.9918 | 610.633 | 605.265 | 1457 | 0.0033 | 605.268 |   |
| TP-4 | 3.518 | 6.762 | 147 | 118 | 0.0004 | 0.0003 | 3.5176 | 6.7617 | 607.389 | 603.871 | 1686 | 0.0038 | 603.875 |   |
| TP-5 | 5.473 | 5.145 | 117 | 145 | 0.0003 | 0.0004 | 5.4727 | 5.1446 | 607.717 | 602.244 | 1978 | 0.0045 | 602.249 |   |
| HB-303 | 6.782 | 5.278 | 128 | 117 | 0.0003 | 0.0003 | 6.7817 | 5.2777 | 609.221 | 602.439 | 2212 | 0.005 | 602.444 |   |
| TBM-32 | 5.098 | 4.635 | 42 | 135 | 0 | 0.0004 | 5.098 | 4.6346 | 609.684 | 604.586 | 2475 | 0.0056 | 604.592 | BS 42 ft, next FS 574 ft, over creek |
| TP-6 | 5.759 | 6.821 | 133 | 574 | 0.0004 | 0.0068 | 5.7586 | 6.8142 | 608.629 | 602.87 | 3091 | 0.007 | 602.877 | N bank. Target rod, mean of 5. One crossing |
| HB-304 | 6.271 | 4.714 | 142 | 127 | 0.0004 | 0.0003 | 6.2706 | 4.7137 | 610.185 | 603.915 | 3351 | 0.0075 | 603.922 | N bank |
| TP-7 | 4.353 | 5.262 | 126 | 149 | 0.0003 | 0.0005 | 4.3527 | 5.2615 | 609.277 | 604.924 | 3642 | 0.0082 | 604.932 |   |
| TP-8 | 6.086 | 3.632 | 109 | 123 | 0.0002 | 0.0003 | 6.0858 | 3.6317 | 611.731 | 605.645 | 3891 | 0.0088 | 605.654 |   |
| HB-305 | 5.499 | 5.006 | 131 | 112 | 0.0004 | 0.0003 | 5.4986 | 5.0057 | 612.223 | 606.725 | 4112 | 0.0093 | 606.734 | p 28 starts |
| TBM-33 | 4.684 | 3.538 | 134 | 127 | 0.0004 | 0.0003 | 4.6836 | 3.5377 | 613.37 | 608.686 | 4370 | 0.0098 | 608.696 |   |
| TP-9 | 4.475 | 3.703 | 107 | 127 | 0.0002 | 0.0003 | 4.4748 | 3.7027 | 614.142 | 609.667 | 4631 | 0.0104 | 609.677 |   |
| TP-10 | 5.197 | 4.432 | 138 | 110 | 0.0004 | 0.0002 | 5.1966 | 4.4318 | 614.906 | 609.71 | 4848 | 0.0109 | 609.721 |   |
| HB-306 | 4.327 | 5.808 | 120 | 133 | 0.0003 | 0.0004 | 4.3267 | 5.8076 | 613.426 | 609.099 | 5119 | 0.0115 | 609.11 |   |
| TP-11 | 6.745 | 4.568 | 121 | 122 | 0.0003 | 0.0003 | 6.7447 | 4.5677 | 615.602 | 608.858 | 5361 | 0.0121 | 608.87 |   |
| TP-12 | 4.278 | 4.878 | 110 | 122 | 0.0002 | 0.0003 | 4.2778 | 4.8777 | 615.003 | 610.725 | 5604 | 0.0126 | 610.737 |   |
| HB-307 | 6.166 | 3.559 | 132 | 111 | 0.0004 | 0.0003 | 6.1656 | 3.5587 | 617.61 | 611.444 | 5825 | 0.0131 | 611.457 |   |
| TP-13 | 5.243 | 4.862 | 113 | 126 | 0.0003 | 0.0003 | 5.2427 | 4.8617 | 617.99 | 612.748 | 6083 | 0.0137 | 612.761 |   |
| TP-14 | 3.827 | 3.906 | 111 | 110 | 0.0003 | 0.0002 | 3.8267 | 3.9058 | 617.912 | 614.085 | 6306 | 0.0142 | 614.099 |   |
| TP-15 | 3.893 | 3.738 | 122 | 105 | 0.0003 | 0.0002 | 3.8927 | 3.7378 | 618.066 | 614.174 | 6522 | 0.0147 | 614.188 |   |
| BM 9 |   | 3.876 |   | 126 |   | 0.0003 |   | 3.8757 |   | 614.191 | 6770 | 0.0152 | 614.206 | NOEA bench, close |
| Sum | 131.778 | 126.041 | 3117 | 3653 | 0.0079 | 0.0147 | 131.77 | 126.026 |   |   |   |   |   |   |
| Level closure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Length ft | 6770 |   | Sum of all sight lengths |   |   |   |   |   |   |   |   |   |   |   |
| Length mi | 1.2822 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Misclosure | -0.0152 |   | Carried minus published at BM 9, after C&amp;R, before adjustment |   |   |   |   |   |   |   |   |   |   |   |
| Limit | 0.0566 |   | 0.05 ft √M |   |   |   |   |   |   |   |   |   |   |   |
| Result | WITHIN LIMIT |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setups | 26 |   | 26 booked |   |   |   |   |   |   |   |   |   |   |   |
| No C&amp;R | -0.022 |   | Misclosure if C&amp;R were left out, for information |   |   |   |   |   |   |   |   |   |   |   |
| Creek C&amp;R | 0.0068 |   | Net C&amp;R in the creek setup (574 ft FS, 42 ft BS) |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inverse**

| Point-to-point inverse from final coordinates |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SP-07 5.2. Inversed from the final coordinates at full precision. Ground distance = grid distance / combined factor. |   |   |   |   |   |   |   |   |   |
| Leg | From | To | Azimuth deg | Grid azimuth | Grid distance | Ground distance | Ground from rounded coords | Rounding effect | Final - measured ground |
| 1 | NX-12 | HB-301 | 18.2099 | 18°12'36" | 611.756 | 611.804 | 611.804 | 0 | 0.0004 |
| 2 | HB-301 | HB-302 | 52.671 | 52°40'16" | 548.264 | 548.307 | 548.308 | 0.001 | 0.0062 |
| 3 | HB-302 | HB-303 | 351.43 | 351°25'47" | 734.546 | 734.603 | 734.604 | 0.001 | -0.0059 |
| 4 | HB-303 | HB-304 | 13.8791 | 13°52'45" | 883.83 | 883.899 | 883.899 | 0 | -0.0008 |
| 5 | HB-304 | HB-305 | 47.3099 | 47°18'36" | 566.357 | 566.401 | 566.401 | 0 | 0.0056 |
| 6 | HB-305 | HB-306 | 6.1198 | 6°07'11" | 803.14 | 803.202 | 803.203 | 0.001 | -0.0028 |
| 7 | HB-306 | HB-307 | 338.35 | 338°20'59" | 697.433 | 697.488 | 697.487 | -0.001 | -0.0082 |
| 8 | HB-307 | NX-21 | 29.0403 | 29°02'25" | 923.632 | 923.704 | 923.704 | 0 | 0.0039 |
| Owner's azimuth lines, inversed from published coordinates |   |   |   |   |   |   |   |   |   |
| BS | NX-12 | NX-11 | 197.36 | 197°21'36" | 1386.29 | 1386.4 | 1386.4 | 0 | -0.0029 |
| FS | NX-21 | NX-22 | 12.77 | 12°46'12" | 1241.6 | 1241.7 | 1241.7 | 0 | -0.0076 |
| Column J is the change the adjustment made to each measured leg. An inverse of the printed coordinates can differ from the sheet by 0.001 ft (column I). |   |   |   |   |   |   |   |   |   |

**Sheet: Points**

| Final points, descriptions and collector file |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Descriptions and ties from FB 318 pp 24 and 26. Column H is the PNEZD line written to 26-114\_Control\_Points.csv. |   |   |   |   |   |   |   |
| Point | Code | Northing | Easting | Elevation | Monument (FB 318) | Ties (FB 318) | PNEZD line |
| HB-301 | RBC | 461230 | 2,596,371.79 | 607.816 | 5/8" rebar + red plastic cap "HBC CONTROL", flush | 24.6' E of edge of gravel haul rd; 11.2' N of culvert marker | 301,461230.449,2596371.792,607.816,RBC HB-301 |
| HB-302 | RBC | 461563 | 2,596,807.75 | 605.268 | 5/8" rebar + cap, 0.1' down | At clearing limit; 18.3' SW of 14" pecan w/ flagging | 302,461562.912,2596807.754,605.268,RBC HB-302 |
| HB-303 | RBC | 462289 | 2,596,698.29 | 602.444 | 5/8" rebar + cap, flush, lath both sides | S side creek, 195' back of high bank; 42.0' W of C/L Abut 1 stake | 303,462289.256,2596698.289,602.444,RBC HB-303 |
| HB-304 | RBC | 463147 | 2,596,910.30 | 603.922 | 5/8" rebar + cap, flush, lath both sides | N side creek, 62' back of high bank; clear of crane pad | 304,463147.282,2596910.297,603.922,RBC HB-304 |
| HB-305 | MAG | 463531 | 2,597,326.59 | 606.734 | Mag nail + washer in asphalt | Old county rd, 3.1' N of S edge of pavement; 27.5' E of sign post | 305,463531.290,2597326.588,606.734,MAG HB-305 |
| HB-306 | RBC | 464330 | 2,597,412.21 | 609.11 | 5/8" rebar + cap, 0.2' down | W side levee toe ditch, 9.4' W of flowline | 306,464329.853,2597412.208,609.110,RBC HB-306 |
| HB-307 | MAG | 464978 | 2,597,154.90 | 611.457 | Mag nail + washer in asphalt | Levee access rd, on C/L; 15.8' S of gate post | 307,464978.085,2597154.899,611.457,MAG HB-307 |
| Temporary bench marks (elevation only, not in the point file) |   |   |   |   |   |   |   |
| TBM |   |   |   | Elevation | Description (FB 318 p 26) |   |   |
| TBM-31 |   |   |   | 609.939 | Chiseled square, NE cor. conc. base of gauge house, about 200' NE of HB-301 |   |   |
| TBM-32 |   |   |   | 604.592 | RR spike in E face of 20" sycamore, 1.2' up, top of S high bank, about 190' N of HB-303 |   |   |
| TBM-33 |   |   |   | 608.696 | Chiseled "X" on top of N bolt, W flange of old fire hydrant, county rd, about 215' NE of HB-305 |   |   |

**Sheet: Checks**

| Independent checks |   |   |   |   |   |
|---|---|---|---|---|---|
| None of these values feed the adjustment. They test the field data and the arithmetic. |   |   |   |   |   |
| Trigonometric levels against differential levels (beyond SP-07, check only) |   |   |   |   |   |
| Difference in elevation from the traverse zeniths, forward and back, with HI, HT and C&amp;R, against the adjusted level differences. |   |   |   |   |   |
| Leg | Trig forward | Trig back, sign reversed | Trig mean | Levels, adjusted | Trig - levels |
| HB-301 to HB-302 | -2.5457 | -2.5524 | -2.5491 | -2.5473 | -0.0018 |
| HB-302 to HB-303 | -2.8258 | -2.8329 | -2.8294 | -2.8243 | -0.0051 |
| HB-303 to HB-304   (creek crossing) | 1.4791 | 1.478 | 1.4786 | 1.4783 | 0.0003 |
| HB-304 to HB-305 | 2.8128 | 2.8105 | 2.8116 | 2.8118 | -0.0001 |
| HB-305 to HB-306 | 2.3744 | 2.3729 | 2.3736 | 2.3762 | -0.0025 |
| HB-306 to HB-307 | 2.3448 | 2.3486 | 2.3467 | 2.3466 | 0.0001 |
| Arithmetic and data checks |   |   |   |   |   |
| Item tested | Found | Expected / limit | Result |   |   |
| Raw records loaded | 76 | 76 | OK |   |   |
| Raw records marked VOID (REC 21 to 24) | 4 | 4 | OK |   |   |
| Good sets at every setup, minimum | 2 | 2 | OK |   |   |
| Largest spread between good sets, sec | 6 |   | for information |   |   |
| Largest forward - back difference, ft | 0.0025 |   | for information |   |   |
| Combined factor = scale x elevation factor | 0.9999 | 0.9999 | OK |   |   |
| Final northing at NX-21 against published | 465786 | 465786 | OK |   |   |
| Final easting at NX-21 against published | 2,597,603.25 | 2,597,603.25 | OK |   |   |
| Final elevation at BM 9 against published | 614.206 | 614.206 | OK |   |   |
| Closing azimuth after balancing, deg | 12.77 | 12.77 | OK |   |   |
| BM 7 + sum BS - sum FS (corrected) = carried BM 9 | 614.191 | 614.191 | OK |   |   |
| Level run: setups | 26 | 26 | OK |   |   |
| Peg test AL-06, FB 318 p 26, August 19 06:45, pegs 200 ft apart |   |   |   |   |   |
| Position | Rod A | Rod B | A - B |   |   |
| Level at mid-point | 5.212 | 4.876 | 0.336 |   |   |
| Level near A | 5.498 | 5.163 | 0.335 |   |   |
| Apparent error at 200 ft |   |   | 0.001 |   |   |
| C&amp;R expected at 200 ft |   |   | 0.0008 |   |   |
| The difference is C&amp;R to the resolution of the rod. No collimation correction applied to the levels. |   |   |   |   |   |

## 26-114\_Control\_Points.csv

[Open the file](output/26-114_Control_Points.csv) · CSV table, 1 KB

| 301 | 461230.449 | 2596371.792 | 607.816 | RBC HB-301 |
|---|---|---|---|---|
| 302 | 461562.912 | 2596807.754 | 605.268 | RBC HB-302 |
| 303 | 462289.256 | 2596698.289 | 602.444 | RBC HB-303 |
| 304 | 463147.282 | 2596910.297 | 603.922 | RBC HB-304 |
| 305 | 463531.290 | 2597326.588 | 606.734 | MAG HB-305 |
| 306 | 464329.853 | 2597412.208 | 609.110 | RBC HB-306 |
| 307 | 464978.085 | 2597154.899 | 611.457 | MAG HB-307 |

## 26-114\_Control\_Sheet.pdf

[Open the file](output/26-114_Control_Sheet.pdf) · PDF, 61 KB

```
SECONDARY CONTROL SHEET
Job 26-114  Mingo Connector, Contract 3: Bird Creek Bridges and Approaches
Owner: Northeast Oklahoma Expressway Authority.  Tulsa County, Oklahoma
Hallett-Burke Constructors, Inc.
Survey Department
Traverse August 18, 2026.  Levels August 19, 2026.  Field Book 318, pp 22-28
Basis
Horizontal
NAD 83(2011) epoch 2010.00, Oklahoma State Plane, North Zone (3501). Coordinates are GRID.
Vertical
NAVD 88, from NOEA bench marks.     Units: US survey feet
Combined factor
0.99992191     Grid distance = ground distance x factor.  Ground distance = grid distance / factor.
Held
NOEA Sheet SC-1 Rev 1, June 12, 2026: NX-11, NX-12, NX-21, NX-22, BM 7, BM 9
New points
Elevation is on top of cap or nail head. Collector file: 26-114_Control_Points.csv
Point
Northing
Easting
Elevation
Code
Monument
Ties
HB-301
461,230.449
2,596,371.792
607.816
RBC
5/8" rebar + red plastic cap "HBC CONTROL", flush 24.6' E of edge of gravel haul rd; 11.2' N of culvert marker
HB-302
461,562.912
2,596,807.754
605.268
RBC
5/8" rebar + cap, 0.1' down
At clearing limit; 18.3' SW of 14" pecan w/ flagging
HB-303
462,289.256
2,596,698.289
602.444
RBC
5/8" rebar + cap, flush, lath both sides
S side creek, 195' back of high bank; 42.0' W of C/L Abut 1 stake
HB-304
463,147.282
2,596,910.297
603.922
RBC
5/8" rebar + cap, flush, lath both sides
N side creek, 62' back of high bank; clear of crane pad
HB-305
463,531.290
2,597,326.588
606.734
MAG
Mag nail + washer in asphalt
Old county rd, 3.1' N of S edge of pavement; 27.5' E of sign post
HB-306
464,329.853
2,597,412.208
609.110
RBC
5/8" rebar + cap, 0.2' down
W side levee toe ditch, 9.4' W of flowline
HB-307
464,978.085
2,597,154.899
611.457
MAG
Mag nail + washer in asphalt
Levee access rd, on C/L; 15.8' S of gate post
Temporary bench marks
Elevation only. No coordinates.
TBM
Elevation
Description
TBM-31
609.939
Chiseled square, NE cor. conc. base of gauge house, about 200' NE of HB-301
TBM-32
604.592
RR spike in E face of 20" sycamore, 1.2' up, top of S high bank, about 190' N of HB-303
TBM-33
608.696
Chiseled "X" on top of N bolt, W flange of old fire hydrant, county rd, about 215' NE of HB-305
Point to point
Inversed from final coordinates
Leg
From
To
Grid azimuth
Grid distance
GROUND DISTANCE
1
NX-12
HB-301
18°12'36"
611.756
611.804
2
HB-301
HB-302
52°40'16"
548.264
548.307
3
HB-302
HB-303
351°25'47"
734.546
734.603
4
HB-303
HB-304
13°52'45"
883.830
883.899
5
HB-304
HB-305
47°18'36"
566.357
566.401
6
HB-305
HB-306
6°07'11"
803.140
803.202
7
HB-306
HB-307
338°20'59"
697.433
697.488
8
HB-307
NX-21
29°02'25"
923.632
923.704
BS
NX-12
NX-11
197°21'36"
1,386.292
1,386.400
FS
NX-21
NX-22
12°46'12"
1,241.603
1,241.700
BS and FS are the NOEA azimuth lines, inversed from the SC-1 coordinates.
An inverse of the printed coordinates can differ by 0.001 ft from rounding.
NOEA control held
Sheet SC-1 Rev 1
Point
Northing
Easting
Use
NX-11
459,326.186
2,595,766.985
Backsight
NX-12
460,649.331
2,596,180.619
Start
NX-21
465,785.597
2,597,603.252
Close
NX-22
466,996.489
2,597,877.693
Foresight
Bench mark
Elevation
Description
BM 7
608.447
Brass disk in E end of S headwall, 48" RCP, 40' NE of NX-12
BM 9
614.206
Brass disk in NW corner of concrete pad, levee gate structure, 85' E of NX-21
Closures obtained
Closure
Obtained
SP-07 limit
Angular
+8.5" over 9 turned angles
15"  (5" x √9)
Position
1 : 52,195   (0.111 ft in 5,769 ft)
1 : 20,000
Levels
−0.015 ft in 1.28 mi
0.057 ft  (0.05 ft x √M)
All within limits. Balanced by SP-07 Rev 4, compass rule and by distance.
Field use
1. The point file is GRID. For layout, set the combined factor above in the collector. With it off,
distances are off by 0.08 ft per 1,000 ft.
2. Checking between points: compare horizontal distance, scale factor 1.0 and air temperature
and pressure set in the gun, to the GROUND DISTANCE column.
3. Creek level crossing (TBM-32 to N bank) was one unbalanced sight, 574 ft, run once.
Corrected for curvature and refraction.
COMPUTED BY
Marisol Oliver, Survey Technician
Date
CHECKED BY
Not for layout until signed here
Judith Patel, PLS, Survey Manager
Date
Plan of control
Plotted to scale, 1 in = 1,000 ft at 11 x 17
460,000
461,000
462,000
463,000
464,000
465,000
466,000
467,000
2,596,000
2,597,000
2,598,000
2,599,000
BIRD CREEK
flow E
high bank to high bank
Abut 1 side
Abut 2 side
1
2
3
4
5
6
7
8
NX-11
NX-12
HB-301
HB-302
HB-303
HB-304
HB-305
HB-306
HB-307
NX-21
NX-22
BM 7 (40' NE of NX-12)
BM 9 (85' E of NX-21)
TBM-31
TBM-32
TBM-33
N
GRID
NOEA control
New point, this survey
Bench mark or TBM (by description)
1
Leg number, see Point to point
0
500
1,000
1,500
2,000 ft
Creek, BMs and TBMs placed from
field descriptions, not surveyed.
```
