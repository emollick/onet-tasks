# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## README\_model\_export.txt

[Open the file](inputs/README_model_export.txt) · text, 2 KB

```
SBMA SUBAREA MODEL - EXPORT NOTES
Western Ave Bus Lanes, 2050 runs
Exported 9/11/2026, L. Bergstrom

RUNS
  r14  2019 Base         validated base year            flow_2019BASE_r14.csv
  r21  2050 No Build     adopted 2050 land use          flow_2050NB_r21.csv
  r22  2050 Build        r21 plus Western Ave bus lanes flow_2050BD_r22.csv
All three closed to a relative gap of 1E-4. TransCAD, user equilibrium, five time
periods. Western Ave bus lanes run Slauson to Imperial, all day, both directions,
taking one general-purpose lane each way. Vermont Ave BRT lanes are in r21 and r22
but not in r14, so Vermont drops from 3 lanes to 2 each way in both 2050 runs.

EXTENT
Arterials and collectors only, Crenshaw to Vermont, Slauson to El Segundo. Freeway
links (I-105, I-110) were in the runs but are not in this export.

WesternBL_links.geojson     WGS84 lon/lat. One record per link, same links in all runs.
  ID            link ID. Joins to ID1 in the flow tables.
  DIR           0 = two-way. Every link here is two-way.
  A_NODE B_NODE end nodes. The line is drawn from A to B. AB is travel from A to B,
                BA is the other way. Links were digitized both ways, so AB is not
                always northbound.
  NAME          street
  FT FT_DESC    facility type: 4 principal arterial, 5 minor arterial,
                6 major collector, 9 centroid connector (not a real street; its
                lane value of 9 is a placeholder)
  LENGTH_MI     miles
  AB_LN_19  BA_LN_19    general-purpose lanes by direction, 2019
  AB_LN_NB  BA_LN_NB    same, 2050 No Build
  AB_LN_BD  BA_LN_BD    same, 2050 Build
                Bus lanes are coded in the transit network and not counted here.

flow_*.csv
  ID1           link ID
  AB_xx_VEH  BA_xx_VEH  vehicles in the period, all classes. Not PCEs.
                AM 6-9 AM, MD 9 AM-3 PM, PM 3-7 PM, EV 7-9 PM, NT 9 PM-6 AM
  AB_xx_VOC  BA_xx_VOC  volume over capacity as assigned, AM and PM. Raw model
                values, before any adjustment to counts. Blank on connectors.
```

## SBMA\_count\_stations\_2026.xlsx

[Open the file](inputs/SBMA_count_stations_2026.xlsx) · Excel workbook, 12 KB

**Sheet: Stations**

| SBMA Count Station Index |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Western Ave study area. Screenlines run east-west across all five streets. Updated 8/28/2026. |   |   |   |   |   |   |
| Station | Street | Segment from | Segment to | Screenline | Counter location | Model link ID |
| CR-01 | Crenshaw Blvd | Slauson Ave | Florence Ave | SL-1 | Crenshaw Blvd between Slauson Ave and Gage Ave | 27739 |
| CR-02 | Crenshaw Blvd | Florence Ave | Manchester Ave | SL-2 | Crenshaw Blvd between Florence Ave and 79th St | 27426 |
| CR-03 | Crenshaw Blvd | Manchester Ave | Century Blvd | SL-3 | Crenshaw Blvd between Manchester Ave and 92nd St | 22690 |
| CR-04 | Crenshaw Blvd | Century Blvd | Imperial Hwy | SL-4 | Crenshaw Blvd between Century Blvd and 108th St | 27711 |
| CR-05 | Crenshaw Blvd | Imperial Hwy | El Segundo Blvd | SL-5 | Crenshaw Blvd between 120th St and El Segundo Blvd | 21473 |
| VN-01 | Van Ness Ave | Slauson Ave | Florence Ave | SL-1 | Van Ness Ave between Gage Ave and Florence Ave | 21876 |
| VN-02 | Van Ness Ave | Florence Ave | Manchester Ave | SL-2 | Van Ness Ave between 79th St and Manchester Ave | 26261 |
| VN-03 | Van Ness Ave | Manchester Ave | Century Blvd | SL-3 | Van Ness Ave between 92nd St and Century Blvd | 25559 |
| VN-04 | Van Ness Ave | Century Blvd | Imperial Hwy | SL-4 | Van Ness Ave between 108th St and Imperial Hwy | 28086 |
| VN-05 | Van Ness Ave | Imperial Hwy | El Segundo Blvd | SL-5 | Van Ness Ave between 120th St and El Segundo Blvd | 26397 |
| WE-01 | Western Ave | Slauson Ave | Florence Ave | SL-1 | Western Ave between Gage Ave and Florence Ave | 20431 |
| WE-02 | Western Ave | Florence Ave | Manchester Ave | SL-2 | Western Ave between 79th St and Manchester Ave | 20266 |
| WE-03 | Western Ave | Manchester Ave | Century Blvd | SL-3 | Western Ave between 92nd St and Century Blvd | 20364 |
| WE-04 | Western Ave | Century Blvd | Imperial Hwy | SL-4 | Western Ave between Century Blvd and 108th St | 28035 |
| WE-05 | Western Ave | Imperial Hwy | El Segundo Blvd | SL-5 | Western Ave between 120th St and El Segundo Blvd | 26470 |
| NO-01 | Normandie Ave | Slauson Ave | Florence Ave | SL-1 | Normandie Ave between Slauson Ave and Gage Ave | 21811 |
| NO-02 | Normandie Ave | Florence Ave | Manchester Ave | SL-2 | Normandie Ave between 79th St and Manchester Ave | 22180 |
| NO-03 | Normandie Ave | Manchester Ave | Century Blvd | SL-3 | Normandie Ave between 92nd St and Century Blvd | 20381 |
| NO-04 | Normandie Ave | Century Blvd | Imperial Hwy | SL-4 | Normandie Ave between Century Blvd and 108th St | 20873 |
| NO-05 | Normandie Ave | Imperial Hwy | El Segundo Blvd | SL-5 | Normandie Ave between Imperial Hwy and 120th St | 25532 |
| VE-01 | Vermont Ave | Slauson Ave | Florence Ave | SL-1 | Vermont Ave between Slauson Ave and Gage Ave | 25966 |
| VE-02 | Vermont Ave | Florence Ave | Manchester Ave | SL-2 | Vermont Ave between Florence Ave and 79th St | 21296 |
| VE-03 | Vermont Ave | Manchester Ave | Century Blvd | SL-3 | Vermont Ave between Manchester Ave and 92nd St | 27864 |
| VE-04 | Vermont Ave | Century Blvd | Imperial Hwy | SL-4 | Vermont Ave between 108th St and Imperial Hwy | 21595 |
| VE-05 | Vermont Ave | Imperial Hwy | El Segundo Blvd | SL-5 | Vermont Ave between Imperial Hwy and 120th St | 25519 |

**Sheet: Counts**

| SBMA Count Summary |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Average weekday (Tue-Thu) machine counts. ADT and peak-hour volumes are by direction. Highest 60 minutes within 6-9 AM and 3-7 PM. |   |   |   |   |   |   |   |   |   |   |
| Station | Dir | First count day | Days | ADT | AM pk hr begins | AM pk hr vol | PM pk hr begins | PM pk hr vol | Counted by | Remarks |
| CR-01 | NB | 2025-10-07 | 3 | 14834 | 7:00 AM | 1180 | 5:15 PM | 1040 | LADOT |   |
| CR-01 | SB | 2025-10-07 | 3 | 15056 | 7:00 AM | 971 | 5:15 PM | 1274 | LADOT |   |
| CR-02 | NB | 2024-04-09 | 3 | 14343 | 7:30 AM | 1104 | 4:30 PM | 981 | Inglewood |   |
| CR-02 | SB | 2024-04-09 | 3 | 14284 | 7:30 AM | 943 | 4:30 PM | 1157 | Inglewood |   |
| CR-03 | NB | 2024-04-16 | 3 | 15723 | 7:00 AM | 1250 | 5:15 PM | 1059 | Inglewood |   |
| CR-03 | SB | 2024-04-16 | 3 | 15239 | 7:00 AM | 1017 | 5:15 PM | 1271 | Inglewood |   |
| CR-04 | NB | 2025-05-13 | 3 | 16854 | 7:45 AM | 1301 | 5:15 PM | 1187 | Inglewood | No stadium or arena events on count days |
| CR-04 | SB | 2025-05-13 | 3 | 16674 | 7:45 AM | 1088 | 5:15 PM | 1361 | Inglewood |   |
| CR-05 | NB | 2017-05-02 | 3 | 17699 | 7:00 AM | 1421 | 5:15 PM | 1274 | Hawthorne |   |
| CR-05 | SB | 2017-05-02 | 3 | 17800 | 7:00 AM | 1141 | 5:15 PM | 1436 | Hawthorne |   |
| CR-05 | NB | 2023-04-04 | 3 | 18161 | 7:15 AM | 1467 | 5:00 PM | 1316 | Hawthorne |   |
| CR-05 | SB | 2023-04-04 | 3 | 17995 | 7:15 AM | 1186 | 5:00 PM | 1508 | Hawthorne |   |
| VN-01 | NB | 2025-04-08 | 3 | 5530 | 7:00 AM | 527 | 5:00 PM | 395 | LADOT | Residential fronting both sides |
| VN-01 | SB | 2025-04-08 | 3 | 5364 | 7:00 AM | 396 | 5:00 PM | 541 | LADOT |   |
| VN-02 | NB | 2025-10-21 | 3 | 5974 | 7:45 AM | 573 | 4:45 PM | 454 | LADOT |   |
| VN-02 | SB | 2025-10-21 | 3 | 5878 | 7:45 AM | 414 | 4:45 PM | 585 | LADOT |   |
| VN-03 | NB | 2024-04-16 | 3 | 6587 | 7:15 AM | 620 | 4:45 PM | 491 | Inglewood |   |
| VN-03 | SB | 2024-04-16 | 3 | 6771 | 7:15 AM | 491 | 4:45 PM | 684 | Inglewood |   |
| VN-04 | NB | 2021-10-26 | 3 | 6305 | 7:45 AM | 577 | 5:00 PM | 452 | Inglewood | Volumes still recovering, see later count |
| VN-04 | SB | 2021-10-26 | 3 | 6196 | 7:45 AM | 445 | 5:00 PM | 634 | Inglewood |   |
| VN-04 | NB | 2025-10-21 | 3 | 7412 | 7:30 AM | 678 | 4:45 PM | 527 | Inglewood |   |
| VN-04 | SB | 2025-10-21 | 3 | 7235 | 7:30 AM | 513 | 4:45 PM | 726 | Inglewood |   |
| VN-05 | NB | 2023-05-09 | 3 | 6487 | 7:30 AM | 621 | 5:15 PM | 472 | Hawthorne |   |
| VN-05 | SB | 2023-05-09 | 3 | 6292 | 7:30 AM | 451 | 5:15 PM | 633 | Hawthorne |   |
| WE-01 | NB | 2026-03-17 | 3 | 15346 | 7:30 AM | 1376 | 4:30 PM | 1028 | SBMA | Counted for this project |
| WE-01 | SB | 2026-03-17 | 3 | 15517 | 7:30 AM | 1015 | 4:30 PM | 1449 | SBMA |   |
| WE-02 | NB | 2018-10-02 | 3 | 17914 | 7:30 AM | 1524 | 4:30 PM | 1179 | LADOT | Superseded |
| WE-02 | SB | 2018-10-02 | 3 | 17523 | 7:30 AM | 1060 | 4:30 PM | 1693 | LADOT |   |
| WE-02 | NB | 2026-02-03 | 3 | 17075 | 7:30 AM | 1466 | 5:00 PM | 1142 | SBMA | Counted for this project |
| WE-02 | SB | 2026-02-03 | 3 | 16726 | 7:30 AM | 1056 | 5:00 PM | 1596 | SBMA |   |
| WE-03 | NB | 2018-10-02 | 3 | 18656 | 7:45 AM | 1635 | 4:45 PM | 1232 | LADOT | Superseded |
| WE-03 | SB | 2018-10-02 | 3 | 18266 | 7:45 AM | 1151 | 4:45 PM | 1674 | LADOT |   |
| WE-03 | NB | 2026-03-17 | 3 | 17648 | 7:30 AM | 1571 | 4:45 PM | 1173 | SBMA | Counted for this project |
| WE-03 | SB | 2026-03-17 | 3 | 17386 | 7:30 AM | 1139 | 4:45 PM | 1625 | SBMA |   |
| WE-04 | NB | 2026-03-17 | 3 | 15628 | 7:15 AM | 1399 | 5:15 PM | 1057 | SBMA | Counted for this project |
| WE-04 | SB | 2026-03-17 | 3 | 15588 | 7:15 AM | 979 | 5:15 PM | 1435 | SBMA |   |
| WE-05 | NB | 2025-10-28 | 3 | 13091 | 7:45 AM | 1165 | 5:00 PM | 910 | LADOT |   |
| WE-05 | SB | 2025-10-28 | 3 | 13150 | 7:45 AM | 858 | 5:00 PM | 1267 | LADOT |   |
| NO-01 | NB | 2025-10-07 | 3 | 8819 | 7:00 AM | 796 | 5:15 PM | 602 | LADOT |   |
| NO-01 | SB | 2025-10-07 | 3 | 8777 | 7:00 AM | 592 | 5:15 PM | 859 | LADOT |   |
| NO-02 | NB | 2025-04-15 | 3 | 10025 | 7:00 AM | 938 | 4:30 PM | 682 | LADOT |   |
| NO-02 | SB | 2025-04-15 | 3 | 9867 | 7:00 AM | 664 | 4:30 PM | 939 | LADOT |   |
| NO-03 | NB | 2022-05-03 | 3 | 10765 | 7:00 AM | 997 | 4:45 PM | 739 | LADOT |   |
| NO-03 | SB | 2022-05-03 | 3 | 10252 | 7:00 AM | 705 | 4:45 PM | 1047 | LADOT |   |
| NO-03 | NB | 2025-10-21 | 3 | 11264 | 7:30 AM | 1022 | 5:15 PM | 770 | LADOT |   |
| NO-03 | SB | 2025-10-21 | 3 | 11093 | 7:30 AM | 723 | 5:15 PM | 1104 | LADOT |   |
| NO-04 | NB | 2025-05-06 | 3 | 9731 | 7:45 AM | 890 | 4:30 PM | 668 | LACPW |   |
| NO-04 | SB | 2025-05-06 | 3 | 9586 | 7:45 AM | 629 | 4:30 PM | 960 | LACPW |   |
| NO-05 | NB | 2024-05-21 | 3 | 7808 | 7:00 AM | 715 | 5:00 PM | 538 | LACPW |   |
| NO-05 | SB | 2024-05-21 | 3 | 7847 | 7:00 AM | 505 | 5:00 PM | 766 | LACPW |   |
| VE-01 | NB | 2025-04-15 | 3 | 17064 | 7:30 AM | 1403 | 4:30 PM | 1123 | LADOT |   |
| VE-01 | SB | 2025-04-15 | 3 | 16804 | 7:30 AM | 1047 | 4:30 PM | 1442 | LADOT |   |
| VE-02 | NB | 2022-04-19 | 3 | 17288 | 7:30 AM | 1356 | 5:00 PM | 1155 | LADOT |   |
| VE-02 | SB | 2022-04-19 | 3 | 17310 | 7:30 AM | 1083 | 5:00 PM | 1440 | LADOT |   |
| VE-02 | NB | 2025-10-21 | 3 | 18320 | 7:30 AM | 1415 | 4:45 PM | 1219 | LADOT |   |
| VE-02 | SB | 2025-10-21 | 3 | 18002 | 7:30 AM | 1118 | 4:45 PM | 1549 | LADOT |   |
| VE-03 | NB | 2025-05-20 | 3 | 18901 | 7:45 AM | 1491 | 4:45 PM | 1310 | LADOT | Curb lane closed NB 9 AM-2 PM one day, outside peaks |

… (5 more rows in the original file)

## TP-07\_Post-Processing\_Rev3.pdf

[Open the file](inputs/TP-07_Post-Processing_Rev3.pdf) · PDF, 49 KB

```
--- page 1 of 2 ---
South Basin Mobility Authority
Technical Procedure TP-07, Rev. 3
TP-07  Post-Processing of Model Volumes to Forecasts
1. Purpose
Raw assignment volumes from the subarea model are not released as forecasts. This procedure adjusts them 
to ground counts before they go to designers, member agencies or the Technical Advisory Committee. It 
follows the factoring methods in NCHRP Reports 255 and 765.
2. Counts
2.1  Use the most recent weekday count at each station. Earlier counts stay in the file for reference. Counts 
are used as taken and are not grown to a common year. The most recent count is reported as "Existing".
2.2  Compare each count with the model link the counter sits on, direction by direction. The station index 
gives the link ID. The result stands for the whole segment between the two screenline streets.
3. Model volumes
3.1  AM is the 3-hour period 6-9 AM and PM is the 4-hour period 3-7 PM. Convert period volume to peak 
hour with the factors below. Daily is the sum of the five periods.
Period
Hours
Peak hour as share of period
AM
6-9 AM
0.38
PM
3-7 PM
0.28
3.2  Bring the base run to the count year by straight-line interpolation between the base year run and the 
future No Build run, using whole calendar years:
Mc = M2019 + (count year – 2019) / (2050 – 2019) × (MNoBuild – M2019)
4. Adjustment
4.1  For each station, direction and time period (AM peak hour, PM peak hour, daily), with count C and future 
model volume Mf:
Ratio method:  C × Mf / Mc
Difference method:  C + (Mf – Mc)
Forecast:  the average of the two
4.2  Where Mc/C is below 0.60, use the difference method alone. Where Mc/C is above 1.50, use the ratio 
method alone. Mark these in the table.
4.3  A Build forecast is made the same way, with the Build run as Mf. Mc does not change: it is always taken 
on the No Build line.
4.4  Carry full precision through the calculation. Take changes and percentages on unrounded values. Show 
peak-hour volumes to the nearest 10 and daily volumes to the nearest 100.
Example. A 2022 count of 1,000 vehicles in the AM peak hour. Model peak hour 900 in 2019, 1,055 in 2050 
No Build. Mc = 900 + 3/31 × 155 = 915. Ratio gives 1,153, difference gives 1,140, and the forecast is 1,147, 
shown as 1,150.
Adopted March 12, 2025. Supersedes Rev. 2 (June 2021).

--- page 2 of 2 ---
South Basin Mobility Authority
Technical Procedure TP-07, Rev. 3
5. Level of service
5.1  Planning-level LOS is read from v/c by direction in the AM and PM peak hour. Capacity is general-purpose 
lanes times the value below. Use the lanes coded for the scenario; Existing uses the 2019 lanes.
FT code
Facility type
Capacity, veh/h per lane
4
Principal arterial
800
5
Minor arterial
700
6
Major collector
600
LOS
A
B
C
D
E
F
v/c, to two 
decimals
0.60 or less
0.61-0.70
0.71-0.80
0.81-0.90
0.91-1.00
over 1.00
6. Reasonableness checks
6.1  Compare Mc with counts on daily volume, both directions together. A screenline should be within ±10 
percent. Percent RMSE over all segments should be 30 or less:
%RMSE = 100 × √[ Σ(Mc – C)² / (n – 1) ] / mean C
6.2  A screenline outside tolerance does not stop the release of forecasts. Say so wherever its numbers are 
used, and say which way the model is off.
7. Diversion
7.1  Report diversion from adjusted forecasts, Build minus No Build, by screenline, both directions together. 
Set the loss on the project street against the gain on each parallel street. The part not found on the parallel 
streets has left the screenline: it has changed mode, route, destination or time of day, and the model 
volumes alone do not say which.
8. Release
8.1  Workbooks are released with formulas live from the model volume and count through to LOS, so a 
reviewer can trace any figure to its link ID and run number.
8.2  Maps carry a title, legend, scale bar, north arrow, run numbers, date, and the words "Planning-level 
forecast".
Adopted March 12, 2025. Supersedes Rev. 2 (June 2021).
```

## WesternBL\_links.geojson

[Open the file](inputs/WesternBL_links.geojson) · map data, 47 KB

```
{"type":"FeatureCollection","name":"WesternBL_links","features":[
{"type": "Feature", "properties": {"ID": 20118, "DIR": 0, "A_NODE": 41022, "B_NODE": 41032, "NAME": "VAN NESS AVE", "FT": 5, "FT_DESC": "Minor arterial", "LENGTH_MI": 0.511, "AB_LN_19": 1, "BA_LN_19": 1, "AB_LN_NB": 1, "BA_LN_NB": 1, "AB_LN_BD": 1, "BA_LN_BD": 1}, "geometry": {"type": "LineString", "coordinates": [[-118.3177, 33.9746], [-118.317649, 33.970937], [-118.31758, 33.9672]]}},
{"type": "Feature", "properties": {"ID": 20266, "DIR": 0, "A_NODE": 41043, "B_NODE": 41033, "NAME": "WESTERN AVE", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.504, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 3, "BA_LN_NB": 3, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.30888, 33.9599], [-118.308968, 33.963545], [-118.309, 33.9672]]}},
{"type": "Feature", "properties": {"ID": 20303, "DIR": 0, "A_NODE": 3102, "B_NODE": 41012, "NAME": "CC", "FT": 9, "FT_DESC": "Centroid connector", "LENGTH_MI": 0.311, "AB_LN_19": 9, "BA_LN_19": 9, "AB_LN_NB": 9, "BA_LN_NB": 9, "AB_LN_BD": 9, "BA_LN_BD": 9}, "geometry": {"type": "LineString", "coordinates": [[-118.312499, 33.981311], [-118.31782, 33.9822]]}},
{"type": "Feature", "properties": {"ID": 20327, "DIR": 0, "A_NODE": 3111, "B_NODE": 41054, "NAME": "CC", "FT": 9, "FT_DESC": "Centroid connector", "LENGTH_MI": 0.296, "AB_LN_19": 9, "BA_LN_19": 9, "AB_LN_NB": 9, "BA_LN_NB": 9, "AB_LN_BD": 9, "BA_LN_BD": 9}, "geometry": {"type": "LineString", "coordinates": [[-118.305321, 33.953134], [-118.30018, 33.9527]]}},
{"type": "Feature", "properties": {"ID": 20362, "DIR": 0, "A_NODE": 3112, "B_NODE": 41054, "NAME": "CC", "FT": 9, "FT_DESC": "Centroid connector", "LENGTH_MI": 0.266, "AB_LN_19": 9, "BA_LN_19": 9, "AB_LN_NB": 9, "BA_LN_NB": 9, "AB_LN_BD": 9, "BA_LN_BD": 9}, "geometry": {"type": "LineString", "coordinates": [[-118.295742, 33.951598], [-118.30018, 33.9527]]}},
{"type": "Feature", "properties": {"ID": 20364, "DIR": 0, "A_NODE": 41063, "B_NODE": 41053, "NAME": "WESTERN AVE", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.498, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 3, "BA_LN_NB": 3, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.30894, 33.9455], [-118.309023, 33.949111], [-118.30906, 33.9527]]}},
{"type": "Feature", "properties": {"ID": 20366, "DIR": 0, "A_NODE": 41064, "B_NODE": 41065, "NAME": "W CENTURY BLVD", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.509, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 3, "BA_LN_NB": 3, "AB_LN_BD": 3, "BA_LN_BD": 3}, "geometry": {"type": "LineString", "coordinates": [[-118.30036, 33.9455], [-118.295897, 33.945486], [-118.29148, 33.9455]]}},
{"type": "Feature", "properties": {"ID": 20381, "DIR": 0, "A_NODE": 41064, "B_NODE": 41054, "NAME": "NORMANDIE AVE", "FT": 5, "FT_DESC": "Minor arterial", "LENGTH_MI": 0.498, "AB_LN_19": 2, "BA_LN_19": 2, "AB_LN_NB": 2, "BA_LN_NB": 2, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.30036, 33.9455], [-118.300237, 33.949076], [-118.30018, 33.9527]]}},
{"type": "Feature", "properties": {"ID": 20423, "DIR": 0, "A_NODE": 41033, "B_NODE": 41032, "NAME": "W 79TH ST", "FT": 6, "FT_DESC": "Major collector", "LENGTH_MI": 0.492, "AB_LN_19": 1, "BA_LN_19": 1, "AB_LN_NB": 1, "BA_LN_NB": 1, "AB_LN_BD": 1, "BA_LN_BD": 1}, "geometry": {"type": "LineString", "coordinates": [[-118.309, 33.9672], [-118.313308, 33.967188], [-118.31758, 33.9672]]}},
{"type": "Feature", "properties": {"ID": 20431, "DIR": 0, "A_NODE": 41013, "B_NODE": 41023, "NAME": "WESTERN AVE", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.525, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 3, "BA_LN_NB": 3, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.30894, 33.9822], [-118.308992, 33.978407], [-118.30912, 33.9746]]}},
{"type": "Feature", "properties": {"ID": 20483, "DIR": 0, "A_NODE": 3117, "B_NODE": 41091, "NAME": "CC", "FT": 9, "FT_DESC": "Centroid connector", "LENGTH_MI": 0.263, "AB_LN_19": 9, "BA_LN_19": 9, "AB_LN_NB": 9, "BA_LN_NB": 9, "AB_LN_BD": 9, "BA_LN_BD": 9}, "geometry": {"type": "LineString", "coordinates": [[-118.322024, 33.923435], [-118.3266, 33.9237]]}},
{"type": "Feature", "properties": {"ID": 20591, "DIR": 0, "A_NODE": 3101, "B_NODE": 41012, "NAME": "CC", "FT": 9, "FT_DESC": "Centroid connector", "LENGTH_MI": 0.329, "AB_LN_19": 9, "BA_LN_19": 9, "AB_LN_NB": 9, "BA_LN_NB": 9, "AB_LN_BD": 9, "BA_LN_BD": 9}, "geometry": {"type": "LineString", "coordinates": [[-118.323418, 33.983246], [-118.31782, 33.9822]]}},
{"type": "Feature", "properties": {"ID": 20605, "DIR": 0, "A_NODE": 41055, "B_NODE": 41065, "NAME": "VERMONT AVE", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.498, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 2, "BA_LN_NB": 2, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.2916, 33.9527], [-118.29151, 33.949093], [-118.29148, 33.9455]]}},
{"type": "Feature", "properties": {"ID": 20694, "DIR": 0, "A_NODE": 41051, "B_NODE": 41061, "NAME": "CRENSHAW BLVD", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.497, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 3, "BA_LN_NB": 3, "AB_LN_BD": 3, "BA_LN_BD": 3}, "geometry": {"type": "LineString", "coordinates": [[-118.3266, 33.9527], [-118.326573, 33.949065], [-118.3266, 33.9455]]}},
{"type": "Feature", "properties": {"ID": 20774, "DIR": 0, "A_NODE": 41021, "B_NODE": 41022, "NAME": "W FLORENCE AVE", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.51, "AB_LN_19": 2, "BA_LN_19": 2, "AB_LN_NB": 2, "BA_LN_NB": 2, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.3266, 33.9746], [-118.322179, 33.974588], [-118.3177, 33.9746]]}},
{"type": "Feature", "properties": {"ID": 20789, "DIR": 0, "A_NODE": 41031, "B_NODE": 41032, "NAME": "W 79TH ST", "FT": 6, "FT_DESC": "Major collector", "LENGTH_MI": 0.517, "AB_LN_19": 1, "BA_LN_19": 1, "AB_LN_NB": 1, "BA_LN_NB": 1, "AB_LN_BD": 1, "BA_LN_BD": 1}, "geometry": {"type": "LineString", "coordinates": [[-118.3266, 33.9672], [-118.322064, 33.967182], [-118.31758, 33.9672]]}},
{"type": "Feature", "properties": {"ID": 20796, "DIR": 0, "A_NODE": 41041, "B_NODE": 41031, "NAME": "CRENSHAW BLVD", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.504, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 3, "BA_LN_NB": 3, "AB_LN_BD": 3, "BA_LN_BD": 3}, "geometry": {"type": "LineString", "coordinates": [[-118.3266, 33.9599], [-118.326633, 33.963575], [-118.3266, 33.9672]]}},
{"type": "Feature", "properties": {"ID": 20830, "DIR": 0, "A_NODE": 41094, "B_NODE": 41095, "NAME": "W 120TH ST", "FT": 6, "FT_DESC": "Major collector", "LENGTH_MI": 0.492, "AB_LN_19": 1, "BA_LN_19": 1, "AB_LN_NB": 1, "BA_LN_NB": 1, "AB_LN_BD": 1, "BA_LN_BD": 1}, "geometry": {"type": "LineString", "coordinates": [[-118.3003, 33.9237], [-118.29602, 33.923703], [-118.29172, 33.9237]]}},
{"type": "Feature", "properties": {"ID": 20849, "DIR": 0, "A_NODE": 3119, "B_NODE": 41093, "NAME": "CC", "FT": 9, "FT_DESC": "Centroid connector", "LENGTH_MI": 0.286, "AB_LN_19": 9, "BA_LN_19": 9, "AB_LN_NB": 9, "BA_LN_NB": 9, "AB_LN_BD": 9, "BA_LN_BD": 9}, "geometry": {"type": "LineString", "coordinates": [[-118.303899, 33.92382], [-118.30888, 33.9237]]}},
{"type": "Feature", "properties": {"ID": 20873, "DIR": 0, "A_NODE": 41074, "B_NODE": 41064, "NAME": "NORMANDIE AVE", "FT": 5, "FT_DESC": "Minor arterial", "LENGTH_MI": 0.504, "AB_LN_19": 2, "BA_LN_19": 2, "AB_LN_NB": 2, "BA_LN_NB": 2, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.30024, 33.9382], [-118.300307, 33.94183], [-118.30036, 33.9455]]}},
{"type": "Feature", "properties": {"ID": 21124, "DIR": 0, "A_NODE": 3110, "B_NODE": 41053, "NAME": "CC", "FT": 9, "FT_DESC": "Centroid connector", "LENGTH_MI": 0.285, "AB_LN_19": 9, "BA_LN_19": 9, "AB_LN_NB": 9, "BA_LN_NB": 9, "AB_LN_BD": 9, "BA_LN_BD": 9}, "geometry": {"type": "LineString", "coordinates": [[-118.313951, 33.951989], [-118.30906, 33.9527]]}},
{"type": "Feature", "properties": {"ID": 21159, "DIR": 0, "A_NODE": 41073, "B_NODE": 41072, "NAME": "W 108TH ST", "FT": 6, "FT_DESC": "Major collector", "LENGTH_MI": 0.492, "AB_LN_19": 1, "BA_LN_19": 1, "AB_LN_NB": 1, "BA_LN_NB": 1, "AB_LN_BD": 1, "BA_LN_BD": 1}, "geometry": {"type": "LineString", "coordinates": [[-118.30912, 33.9382], [-118.313411, 33.938162], [-118.3177, 33.9382]]}},
{"type": "Feature", "properties": {"ID": 21265, "DIR": 0, "A_NODE": 3115, "B_NODE": 41073, "NAME": "CC", "FT": 9, "FT_DESC": "Centroid connector", "LENGTH_MI": 0.302, "AB_LN_19": 9, "BA_LN_19": 9, "AB_LN_NB": 9, "BA_LN_NB": 9, "AB_LN_BD": 9, "BA_LN_BD": 9}, "geometry": {"type": "LineString", "coordinates": [[-118.30389, 33.938668], [-118.30912, 33.9382]]}},
{"type": "Feature", "properties": {"ID": 21296, "DIR": 0, "A_NODE": 41035, "B_NODE": 41025, "NAME": "VERMONT AVE", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.511, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 2, "BA_LN_NB": 2, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.29154, 33.9672], [-118.291582, 33.970886], [-118.29166, 33.9746]]}},
{"type": "Feature", "properties": {"ID": 21312, "DIR": 0, "A_NODE": 41043, "B_NODE": 41053, "NAME": "WESTERN AVE", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.498, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 3, "BA_LN_NB": 3, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.30888, 33.9599], [-118.308984, 33.956284], [-118.30906, 33.9527]]}},
{"type": "Feature", "properties": {"ID": 21324, "DIR": 0, "A_NODE": 41054, "B_NODE": 41044, "NAME": "NORMANDIE AVE", "FT": 5, "FT_DESC": "Minor arterial", "LENGTH_MI": 0.498, "AB_LN_19": 2, "BA_LN_19": 2, "AB_LN_NB": 2, "BA_LN_NB": 2, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.30018, 33.9527], [-118.300235, 33.956328], [-118.3003, 33.9599]]}},
{"type": "Feature", "properties": {"ID": 21336, "DIR": 0, "A_NODE": 41015, "B_NODE": 41025, "NAME": "VERMONT AVE", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.525, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 2, "BA_LN_NB": 2, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.29148, 33.9822], [-118.291533, 33.978362], [-118.29166, 33.9746]]}},
{"type": "Feature", "properties": {"ID": 21473, "DIR": 0, "A_NODE": 41091, "B_NODE": 41101, "NAME": "CRENSHAW BLVD", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.497, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 3, "BA_LN_NB": 3, "AB_LN_BD": 3, "BA_LN_BD": 3}, "geometry": {"type": "LineString", "coordinates": [[-118.3266, 33.9237], [-118.326607, 33.920104], [-118.3266, 33.9165]]}},
{"type": "Feature", "properties": {"ID": 21538, "DIR": 0, "A_NODE": 41052, "B_NODE": 41053, "NAME": "W 92ND ST", "FT": 6, "FT_DESC": "Major collector", "LENGTH_MI": 0.492, "AB_LN_19": 1, "BA_LN_19": 1, "AB_LN_NB": 1, "BA_LN_NB": 1, "AB_LN_BD": 1, "BA_LN_BD": 1}, "geometry": {"type": "LineString", "coordinates": [[-118.31764, 33.9527], [-118.313327, 33.952732], [-118.30906, 33.9527]]}},
{"type": "Feature", "properties": {"ID": 21554, "DIR": 0, "A_NODE": 3106, "B_NODE": 41033, "NAME": "CC", "FT": 9, "FT_DESC": "Centroid connector", "LENGTH_MI": 0.209, "AB_LN_19": 9, "BA_LN_19": 9, "AB_LN_NB": 9, "BA_LN_NB": 9, "AB_LN_BD": 9, "BA_LN_BD": 9}, "geometry": {"type": "LineString", "coordinates": [[-118.312605, 33.966758], [-118.309, 33.9672]]}},
{"type": "Feature", "properties": {"ID": 21595, "DIR": 0, "A_NODE": 41085, "B_NODE": 41075, "NAME": "VERMONT AVE", "FT": 4, "FT_DESC": "Principal arterial", "LENGTH_MI": 0.504, "AB_LN_19": 3, "BA_LN_19": 3, "AB_LN_NB": 2, "BA_LN_NB": 2, "AB_LN_BD": 2, "BA_LN_BD": 2}, "geometry": {"type": "LineString", "coordinates": [[-118.29154, 33.9309], [-118.291639, 33.934516], [-118.29166, 33.9382]]}},

… (the rest is in the original file)
```

## flow\_2019BASE\_r14.csv

[Open the file](inputs/flow_2019BASE_r14.csv) · CSV table, 12 KB

| ID1 | AB\_AM\_VEH | BA\_AM\_VEH | AB\_MD\_VEH | BA\_MD\_VEH | AB\_PM\_VEH | BA\_PM\_VEH | AB\_EV\_VEH | BA\_EV\_VEH | AB\_NT\_VEH | BA\_NT\_VEH | AB\_AM\_VOC | BA\_AM\_VOC | AB\_PM\_VOC | BA\_PM\_VOC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20118 | 823.79 | 1248.42 | 1161.62 | 1240.11 | 1754.98 | 1354.59 | 339.18 | 352.05 | 461.76 | 466.81 | 0.447 | 0.678 | 0.702 | 0.542 |
| 20266 | 3844.90 | 3020.24 | 5851.69 | 5020.74 | 4038.82 | 6473.13 | 1612.99 | 1374.29 | 2193.96 | 1894.04 | 0.609 | 0.478 | 0.471 | 0.755 |
| 20303 | 189.06 | 212.25 | 434.35 | 539.47 | 327.94 | 365.89 | 106.99 | 111.75 | 136.33 | 138.57 |   |   |   |   |
| 20327 | 352.34 | 245.99 | 805.63 | 505.54 | 602.67 | 378.39 | 154.88 | 110.53 | 228.55 | 173.95 |   |   |   |   |
| 20362 | 384.05 | 297.97 | 738.01 | 584.18 | 623.26 | 515.86 | 175.60 | 148.25 | 244.61 | 172.04 |   |   |   |   |
| 20364 | 4321.64 | 2811.14 | 5262.21 | 5535.89 | 4476.69 | 5580.02 | 1456.67 | 1625.45 | 2046.06 | 2118.35 | 0.684 | 0.445 | 0.522 | 0.651 |
| 20366 | 2654.98 | 2152.09 | 6709.60 | 4886.69 | 4320.30 | 3377.90 | 1418.39 | 965.39 | 1754.09 | 1495.59 | 0.420 | 0.341 | 0.504 | 0.394 |
| 20381 | 2621.75 | 1871.82 | 3027.29 | 2730.94 | 2725.23 | 3586.18 | 893.20 | 790.92 | 1149.75 | 1039.24 | 0.712 | 0.508 | 0.545 | 0.717 |
| 20423 | 598.29 | 549.86 | 1172.58 | 1114.15 | 915.69 | 808.89 | 263.68 | 234.58 | 352.85 | 309.44 | 0.379 | 0.348 | 0.427 | 0.377 |
| 20431 | 2961.87 | 4054.15 | 4580.31 | 4773.42 | 5395.02 | 3991.61 | 1244.60 | 1357.40 | 1687.11 | 1858.25 | 0.469 | 0.642 | 0.629 | 0.466 |
| 20483 | 206.89 | 229.56 | 383.60 | 505.49 | 321.01 | 370.34 | 101.36 | 101.67 | 116.20 | 144.56 |   |   |   |   |
| 20591 | 419.67 | 146.79 | 922.12 | 282.36 | 625.51 | 248.89 | 204.57 | 58.94 | 230.13 | 100.41 |   |   |   |   |
| 20605 | 3224.64 | 4296.98 | 6494.77 | 6860.67 | 6259.05 | 4663.22 | 1840.28 | 1978.85 | 2494.16 | 2734.93 | 0.511 | 0.680 | 0.730 | 0.544 |
| 20694 | 2708.60 | 2992.94 | 4287.62 | 5332.31 | 4659.63 | 3559.99 | 1199.98 | 1551.84 | 1639.98 | 2042.40 | 0.429 | 0.474 | 0.544 | 0.415 |
| 20774 | 1621.89 | 1809.06 | 3583.18 | 4140.67 | 2871.33 | 2614.07 | 827.97 | 893.87 | 1248.77 | 1172.27 | 0.385 | 0.430 | 0.502 | 0.457 |
| 20789 | 479.45 | 526.11 | 961.84 | 1133.37 | 692.32 | 879.46 | 217.56 | 231.99 | 332.07 | 360.04 | 0.304 | 0.333 | 0.323 | 0.410 |
| 20796 | 2575.34 | 2343.22 | 4377.72 | 3808.56 | 2904.86 | 3835.96 | 1225.00 | 1107.93 | 1689.91 | 1487.97 | 0.408 | 0.371 | 0.339 | 0.448 |
| 20830 | 435.42 | 467.47 | 869.69 | 889.74 | 676.08 | 821.39 | 212.02 | 213.99 | 286.86 | 271.33 | 0.276 | 0.296 | 0.316 | 0.383 |
| 20849 | 224.23 | 333.21 | 394.12 | 607.46 | 353.29 | 557.90 | 101.27 | 148.05 | 142.93 | 218.34 |   |   |   |   |
| 20873 | 2164.25 | 1471.94 | 2741.40 | 2613.45 | 2431.64 | 3163.55 | 752.82 | 754.23 | 1072.01 | 997.15 | 0.587 | 0.400 | 0.486 | 0.633 |
| 21124 | 349.85 | 246.38 | 699.01 | 523.58 | 627.37 | 352.61 | 164.17 | 113.58 | 243.86 | 140.68 |   |   |   |   |
| 21159 | 504.79 | 467.23 | 1071.38 | 1120.48 | 783.15 | 779.70 | 220.02 | 202.15 | 302.20 | 273.00 | 0.320 | 0.296 | 0.365 | 0.364 |
| 21265 | 246.51 | 339.66 | 611.47 | 704.73 | 413.14 | 474.41 | 129.93 | 135.70 | 177.51 | 180.78 |   |   |   |   |
| 21296 | 4019.04 | 3154.78 | 6560.79 | 6143.01 | 4575.35 | 6049.23 | 1892.01 | 1716.98 | 2591.93 | 2317.19 | 0.636 | 0.500 | 0.534 | 0.706 |
| 21312 | 2708.35 | 4192.75 | 5333.47 | 5105.26 | 5375.99 | 4343.17 | 1566.02 | 1413.22 | 2040.89 | 1985.03 | 0.429 | 0.664 | 0.627 | 0.507 |
| 21324 | 2730.83 | 1991.03 | 3153.23 | 2904.86 | 2838.61 | 3814.58 | 930.36 | 841.29 | 1197.58 | 1105.43 | 0.741 | 0.540 | 0.568 | 0.763 |
| 21336 | 2855.30 | 3903.63 | 6234.22 | 6550.32 | 5598.76 | 4136.99 | 1801.26 | 1838.29 | 2359.84 | 2565.94 | 0.452 | 0.618 | 0.653 | 0.483 |
| 21473 | 3785.59 | 4435.76 | 6413.76 | 6334.20 | 6272.42 | 5717.07 | 1879.26 | 1852.65 | 2560.69 | 2500.45 | 0.599 | 0.702 | 0.732 | 0.667 |
| 21538 | 547.85 | 521.45 | 1052.87 | 1034.22 | 840.34 | 701.12 | 245.47 | 247.46 | 377.73 | 272.47 | 0.347 | 0.330 | 0.392 | 0.327 |
| 21554 | 141.80 | 142.34 | 287.49 | 271.27 | 210.65 | 242.47 | 57.71 | 73.21 | 86.27 | 100.33 |   |   |   |   |
| 21595 | 4174.06 | 3298.09 | 6116.05 | 5511.08 | 4424.81 | 6441.36 | 1743.18 | 1536.21 | 2378.59 | 2178.50 | 0.661 | 0.522 | 0.516 | 0.751 |
| 21696 | 287.22 | 297.23 | 533.43 | 627.50 | 408.86 | 445.77 | 146.04 | 115.09 | 195.27 | 182.77 |   |   |   |   |
| 21753 | 3933.72 | 3069.54 | 5986.87 | 5102.69 | 4132.12 | 6578.79 | 1650.25 | 1396.73 | 2244.64 | 1924.96 | 0.623 | 0.486 | 0.482 | 0.768 |
| 21811 | 1337.75 | 1945.58 | 2194.11 | 2388.72 | 2666.56 | 2047.53 | 654.10 | 657.89 | 889.95 | 906.08 | 0.363 | 0.528 | 0.533 | 0.410 |
| 21876 | 751.23 | 854.20 | 1413.34 | 1197.67 | 1162.21 | 1492.53 | 403.45 | 336.15 | 520.65 | 455.20 | 0.408 | 0.464 | 0.465 | 0.597 |
| 21999 | 503.32 | 563.17 | 1242.82 | 1185.42 | 938.55 | 849.34 | 243.37 | 239.23 | 332.69 | 331.45 | 0.319 | 0.357 | 0.438 | 0.396 |
| 22000 | 354.91 | 365.83 | 718.34 | 846.70 | 588.22 | 571.54 | 151.65 | 188.67 | 196.32 | 238.51 |   |   |   |   |
| 22107 | 2098.41 | 2083.85 | 4584.59 | 3842.10 | 3763.16 | 3333.98 | 1135.54 | 912.05 | 1321.36 | 1132.97 | 0.498 | 0.495 | 0.659 | 0.583 |
| 22133 | 2205.13 | 2337.36 | 4408.50 | 4955.66 | 3291.83 | 4087.95 | 1062.88 | 1079.75 | 1350.38 | 1616.50 | 0.349 | 0.370 | 0.384 | 0.477 |
| 22180 | 2240.25 | 1403.99 | 2805.16 | 2453.70 | 1980.01 | 3089.77 | 804.26 | 695.26 | 1093.67 | 915.59 | 0.608 | 0.381 | 0.396 | 0.618 |
| 22232 | 4265.98 | 3277.17 | 6963.91 | 6381.33 | 4856.47 | 6283.91 | 2008.26 | 1783.59 | 2751.19 | 2407.09 | 0.675 | 0.519 | 0.567 | 0.733 |
| 22265 | 2198.43 | 1464.42 | 2784.70 | 2600.10 | 2470.04 | 3147.39 | 764.71 | 750.38 | 1088.94 | 992.06 | 0.597 | 0.397 | 0.494 | 0.629 |
| 22315 | 1390.15 | 987.97 | 1845.33 | 2041.31 | 1439.34 | 1357.02 | 508.31 | 578.11 | 687.35 | 748.13 | 0.377 | 0.268 | 0.288 | 0.271 |
| 22409 | 2061.67 | 2093.64 | 2188.57 | 2677.19 | 2915.63 | 2170.56 | 600.93 | 745.94 | 823.96 | 1011.23 | 0.560 | 0.568 | 0.583 | 0.434 |
| 22411 | 481.79 | 545.63 | 975.71 | 934.79 | 737.33 | 871.34 | 204.94 | 253.04 | 295.63 | 321.46 | 0.305 | 0.346 | 0.344 | 0.407 |
| 22635 | 2477.17 | 4034.85 | 4672.47 | 4738.66 | 5587.02 | 4195.14 | 1356.82 | 1396.54 | 1841.33 | 1835.47 | 0.392 | 0.639 | 0.652 | 0.489 |
| 22690 | 2618.79 | 2875.84 | 4145.44 | 5123.68 | 4505.12 | 3420.70 | 1160.19 | 1491.13 | 1585.60 | 1962.49 | 0.415 | 0.455 | 0.526 | 0.399 |
| 22718 | 457.50 | 556.62 | 1121.06 | 1206.58 | 848.85 | 945.86 | 249.47 | 236.71 | 343.41 | 342.83 | 0.290 | 0.353 | 0.396 | 0.441 |
| 22802 | 2922.77 | 2212.93 | 5375.13 | 5246.49 | 4996.30 | 3686.14 | 1478.20 | 1163.70 | 1786.09 | 1688.62 | 0.463 | 0.350 | 0.583 | 0.430 |
| 22881 | 2530.93 | 1697.74 | 4568.56 | 4462.16 | 3333.69 | 3062.92 | 1065.08 | 993.77 | 1367.63 | 1285.67 | 0.601 | 0.403 | 0.583 | 0.536 |
| 23091 | 321.74 | 292.11 | 695.47 | 621.32 | 514.10 | 434.38 | 139.77 | 145.39 | 200.18 | 187.59 |   |   |   |   |
| 23215 | 238.57 | 311.25 | 508.60 | 551.01 | 374.17 | 449.45 | 104.77 | 123.60 | 164.04 | 178.21 |   |   |   |   |
| 23219 | 3177.56 | 2593.95 | 4592.73 | 4312.84 | 3561.14 | 5183.49 | 1323.25 | 1223.38 | 1726.87 | 1611.79 | 0.755 | 0.616 | 0.623 | 0.907 |
| 23234 | 1573.56 | 1145.95 | 1649.65 | 1502.95 | 1529.41 | 2067.53 | 450.21 | 427.90 | 621.57 | 595.96 | 0.427 | 0.311 | 0.306 | 0.414 |
| 23306 | 264.91 | 315.98 | 563.26 | 604.49 | 390.44 | 478.89 | 108.67 | 143.44 | 162.98 | 214.75 |   |   |   |   |
| 23362 | 1024.17 | 1282.28 | 1474.52 | 1527.96 | 2003.46 | 1490.18 | 413.22 | 434.70 | 590.52 | 584.93 | 0.278 | 0.348 | 0.401 | 0.298 |
| 23391 | 1319.72 | 1101.05 | 2897.30 | 2385.65 | 2232.30 | 1710.11 | 678.92 | 470.83 | 800.66 | 712.71 | 0.358 | 0.299 | 0.446 | 0.342 |
| 23397 | 401.86 | 334.95 | 838.11 | 679.60 | 605.24 | 553.75 | 179.64 | 148.70 | 254.05 | 214.60 |   |   |   |   |
| 23428 | 1778.99 | 2160.41 | 3983.97 | 4015.67 | 3224.92 | 3532.97 | 838.11 | 894.39 | 1372.10 | 1133.03 | 0.423 | 0.513 | 0.564 | 0.618 |

… (65 more rows in the original file)

## flow\_2050BD\_r22.csv

[Open the file](inputs/flow_2050BD_r22.csv) · CSV table, 12 KB

| ID1 | AB\_AM\_VEH | BA\_AM\_VEH | AB\_MD\_VEH | BA\_MD\_VEH | AB\_PM\_VEH | BA\_PM\_VEH | AB\_EV\_VEH | BA\_EV\_VEH | AB\_NT\_VEH | BA\_NT\_VEH | AB\_AM\_VOC | BA\_AM\_VOC | AB\_PM\_VOC | BA\_PM\_VOC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20118 | 972.78 | 1507.23 | 1385.68 | 1524.28 | 2133.70 | 1625.01 | 390.21 | 416.26 | 518.31 | 528.31 | 0.528 | 0.818 | 0.853 | 0.650 |
| 20266 | 3180.32 | 2663.20 | 5174.74 | 4500.88 | 3534.67 | 5302.10 | 1540.41 | 1324.03 | 2198.63 | 1928.06 | 0.755 | 0.633 | 0.619 | 0.928 |
| 20303 | 197.95 | 226.62 | 456.03 | 574.57 | 343.21 | 389.63 | 112.35 | 119.30 | 142.61 | 148.10 |   |   |   |   |
| 20327 | 373.23 | 260.02 | 854.84 | 535.94 | 639.27 | 401.65 | 164.44 | 116.82 | 242.73 | 183.94 |   |   |   |   |
| 20362 | 408.77 | 304.69 | 782.64 | 598.44 | 661.56 | 528.59 | 186.66 | 151.50 | 259.68 | 175.79 |   |   |   |   |
| 20364 | 3584.69 | 2436.08 | 4644.24 | 4844.59 | 3899.70 | 4599.79 | 1396.54 | 1542.82 | 2048.96 | 2161.74 | 0.851 | 0.579 | 0.682 | 0.805 |
| 20366 | 2874.50 | 2277.41 | 7333.66 | 5178.56 | 4760.14 | 3579.56 | 1559.04 | 1010.21 | 1919.38 | 1573.33 | 0.455 | 0.361 | 0.555 | 0.418 |
| 20381 | 3085.54 | 2147.57 | 3527.20 | 3201.18 | 3167.01 | 4258.58 | 1007.42 | 895.89 | 1273.38 | 1141.46 | 0.838 | 0.583 | 0.633 | 0.852 |
| 20423 | 644.29 | 575.43 | 1256.84 | 1170.25 | 995.99 | 854.95 | 284.86 | 244.29 | 382.82 | 324.92 | 0.408 | 0.364 | 0.465 | 0.399 |
| 20431 | 2695.30 | 3492.49 | 4250.76 | 4318.28 | 4762.21 | 3583.81 | 1218.00 | 1319.10 | 1730.44 | 1873.69 | 0.640 | 0.829 | 0.833 | 0.627 |
| 20483 | 220.44 | 239.38 | 408.40 | 526.27 | 342.74 | 386.22 | 108.07 | 106.20 | 123.61 | 151.22 |   |   |   |   |
| 20591 | 439.02 | 151.24 | 963.47 | 290.91 | 652.76 | 256.09 | 213.64 | 60.79 | 240.79 | 103.26 |   |   |   |   |
| 20605 | 2939.60 | 4030.74 | 5889.96 | 6252.19 | 5797.38 | 4319.06 | 1664.66 | 1782.38 | 2217.27 | 2434.73 | 0.698 | 0.957 | 1.015 | 0.756 |
| 20694 | 2924.83 | 3300.82 | 4665.54 | 5846.68 | 5088.63 | 3915.94 | 1301.34 | 1689.07 | 1749.53 | 2197.61 | 0.463 | 0.523 | 0.594 | 0.457 |
| 20774 | 1722.14 | 1985.72 | 3862.23 | 4600.24 | 3046.53 | 2853.52 | 888.22 | 987.70 | 1326.43 | 1276.14 | 0.409 | 0.472 | 0.533 | 0.499 |
| 20789 | 531.19 | 560.13 | 1047.93 | 1198.54 | 768.22 | 930.06 | 240.03 | 247.50 | 365.68 | 381.73 | 0.336 | 0.355 | 0.359 | 0.434 |
| 20796 | 2854.10 | 2582.26 | 4828.59 | 4210.14 | 3198.46 | 4327.33 | 1342.56 | 1202.92 | 1840.86 | 1607.05 | 0.452 | 0.409 | 0.373 | 0.505 |
| 20830 | 460.48 | 494.85 | 916.61 | 937.14 | 713.88 | 866.65 | 223.88 | 225.47 | 302.95 | 287.88 | 0.292 | 0.313 | 0.333 | 0.404 |
| 20849 | 233.28 | 349.49 | 408.80 | 635.61 | 368.07 | 583.78 | 105.51 | 154.82 | 148.23 | 228.09 |   |   |   |   |
| 20873 | 2561.74 | 1730.76 | 3160.31 | 3054.27 | 2810.41 | 3705.07 | 842.21 | 852.65 | 1188.43 | 1111.56 | 0.695 | 0.470 | 0.562 | 0.741 |
| 21124 | 371.51 | 257.17 | 743.95 | 547.28 | 667.22 | 367.44 | 174.35 | 118.47 | 258.85 | 146.91 |   |   |   |   |
| 21159 | 538.42 | 506.80 | 1133.81 | 1223.08 | 832.70 | 838.64 | 234.10 | 217.79 | 316.91 | 296.64 | 0.341 | 0.321 | 0.389 | 0.391 |
| 21265 | 256.89 | 353.85 | 637.26 | 734.07 | 430.03 | 494.84 | 135.40 | 141.34 | 185.13 | 188.31 |   |   |   |   |
| 21296 | 3770.67 | 2844.46 | 6083.44 | 5515.79 | 4287.25 | 5617.90 | 1713.58 | 1523.34 | 2338.50 | 2043.69 | 0.896 | 0.676 | 0.750 | 0.983 |
| 21312 | 2347.01 | 3477.77 | 4667.45 | 4505.72 | 4431.60 | 3783.39 | 1486.41 | 1354.89 | 2082.69 | 1987.85 | 0.557 | 0.826 | 0.776 | 0.662 |
| 21324 | 3213.91 | 2284.34 | 3673.94 | 3405.06 | 3298.77 | 4529.79 | 1049.33 | 952.95 | 1326.36 | 1214.15 | 0.872 | 0.620 | 0.660 | 0.906 |
| 21336 | 2634.63 | 3566.92 | 5611.66 | 5959.09 | 5134.66 | 3772.96 | 1609.85 | 1649.19 | 2117.36 | 2297.40 | 0.626 | 0.847 | 0.899 | 0.660 |
| 21473 | 4104.65 | 4736.76 | 6918.36 | 6772.19 | 6845.64 | 6112.53 | 2046.18 | 1978.29 | 2786.77 | 2669.36 | 0.650 | 0.750 | 0.799 | 0.713 |
| 21538 | 591.02 | 541.66 | 1114.65 | 1073.41 | 903.99 | 735.57 | 261.68 | 258.17 | 403.87 | 286.49 | 0.374 | 0.343 | 0.422 | 0.343 |
| 21554 | 150.19 | 149.71 | 303.32 | 285.00 | 222.75 | 255.55 | 60.92 | 77.11 | 91.21 | 105.49 |   |   |   |   |
| 21595 | 3910.51 | 2966.06 | 5557.69 | 5022.40 | 4027.36 | 5863.43 | 1556.26 | 1356.35 | 2097.08 | 1914.68 | 0.929 | 0.704 | 0.705 | 1.026 |
| 21696 | 306.65 | 317.44 | 569.59 | 672.76 | 436.37 | 476.75 | 155.22 | 123.03 | 208.05 | 195.47 |   |   |   |   |
| 21753 | 3253.78 | 2706.67 | 5294.28 | 4574.35 | 3616.32 | 5388.64 | 1576.00 | 1345.64 | 2249.42 | 1959.53 | 0.773 | 0.643 | 0.633 | 0.943 |
| 21811 | 1572.68 | 2313.39 | 2557.48 | 2773.46 | 3153.66 | 2388.06 | 736.75 | 746.89 | 971.75 | 1002.78 | 0.427 | 0.628 | 0.631 | 0.478 |
| 21876 | 919.73 | 999.94 | 1610.52 | 1403.93 | 1342.08 | 1789.16 | 452.14 | 378.61 | 568.72 | 508.59 | 0.499 | 0.543 | 0.537 | 0.716 |
| 21999 | 522.47 | 608.15 | 1292.35 | 1271.87 | 974.41 | 926.14 | 256.08 | 260.42 | 345.72 | 354.77 | 0.331 | 0.385 | 0.455 | 0.432 |
| 22000 | 369.09 | 395.29 | 747.74 | 915.13 | 612.37 | 619.87 | 158.21 | 204.18 | 204.76 | 257.89 |   |   |   |   |
| 22107 | 2149.77 | 2238.80 | 4689.07 | 4130.47 | 3862.71 | 3598.68 | 1165.42 | 983.22 | 1352.01 | 1222.57 | 0.511 | 0.532 | 0.676 | 0.630 |
| 22133 | 2369.67 | 2446.47 | 4808.69 | 5181.06 | 3550.49 | 4298.53 | 1157.27 | 1132.40 | 1449.97 | 1686.94 | 0.375 | 0.387 | 0.414 | 0.501 |
| 22180 | 2655.25 | 1644.05 | 3280.49 | 2866.14 | 2356.31 | 3748.23 | 917.25 | 792.58 | 1210.44 | 1004.92 | 0.721 | 0.446 | 0.471 | 0.750 |
| 22232 | 4002.35 | 2954.81 | 6457.23 | 5729.78 | 4550.67 | 5835.84 | 1818.86 | 1582.44 | 2482.18 | 2122.98 | 0.951 | 0.702 | 0.796 | 1.021 |
| 22265 | 2602.20 | 1721.92 | 3210.22 | 3038.66 | 2854.80 | 3686.14 | 855.51 | 848.30 | 1207.20 | 1105.88 | 0.706 | 0.467 | 0.571 | 0.737 |
| 22315 | 1636.05 | 1109.71 | 2122.75 | 2292.29 | 1695.15 | 1584.03 | 575.78 | 637.62 | 768.96 | 813.54 | 0.444 | 0.301 | 0.339 | 0.317 |
| 22409 | 2260.22 | 2311.33 | 2429.33 | 2941.26 | 3250.22 | 2379.74 | 656.51 | 819.00 | 904.16 | 1085.77 | 0.613 | 0.627 | 0.650 | 0.476 |
| 22411 | 498.47 | 584.62 | 1022.18 | 1012.97 | 757.11 | 944.17 | 213.09 | 272.45 | 304.15 | 349.44 | 0.316 | 0.370 | 0.353 | 0.441 |
| 22635 | 2223.29 | 3485.76 | 4266.41 | 4269.40 | 4855.52 | 3777.81 | 1315.08 | 1376.91 | 1883.72 | 1868.11 | 0.528 | 0.828 | 0.850 | 0.661 |
| 22690 | 2827.84 | 3171.67 | 4510.83 | 5617.92 | 4919.89 | 3762.72 | 1258.18 | 1622.98 | 1691.52 | 2111.63 | 0.448 | 0.502 | 0.574 | 0.439 |
| 22718 | 479.88 | 572.94 | 1195.55 | 1257.34 | 901.72 | 967.66 | 265.03 | 247.05 | 360.90 | 351.66 | 0.304 | 0.363 | 0.421 | 0.452 |
| 22802 | 3191.52 | 2414.67 | 5965.00 | 5707.67 | 5545.30 | 3981.51 | 1632.32 | 1277.74 | 1960.09 | 1852.86 | 0.505 | 0.382 | 0.647 | 0.465 |
| 22881 | 2737.11 | 1753.62 | 4913.85 | 4637.61 | 3612.17 | 3155.43 | 1151.11 | 1021.25 | 1472.85 | 1339.78 | 0.650 | 0.416 | 0.632 | 0.552 |
| 23091 | 348.51 | 310.99 | 752.00 | 664.08 | 555.78 | 462.84 | 151.53 | 154.81 | 217.08 | 200.35 |   |   |   |   |
| 23215 | 252.98 | 323.22 | 539.34 | 572.79 | 396.82 | 468.11 | 111.13 | 128.61 | 174.33 | 185.19 |   |   |   |   |
| 23219 | 3165.04 | 2627.79 | 4595.94 | 4393.09 | 3607.58 | 5239.40 | 1363.13 | 1267.47 | 1800.00 | 1693.84 | 0.752 | 0.624 | 0.631 | 0.917 |
| 23234 | 1760.07 | 1278.62 | 1837.08 | 1674.56 | 1720.06 | 2285.30 | 500.04 | 472.42 | 686.50 | 658.67 | 0.478 | 0.347 | 0.344 | 0.457 |
| 23306 | 278.12 | 327.27 | 592.57 | 623.06 | 410.66 | 494.21 | 114.42 | 148.13 | 171.15 | 222.34 |   |   |   |   |
| 23362 | 1208.87 | 1557.78 | 1769.08 | 1784.28 | 2405.60 | 1739.81 | 481.19 | 500.31 | 666.43 | 654.26 | 0.328 | 0.423 | 0.481 | 0.348 |
| 23391 | 1403.91 | 1179.50 | 3073.24 | 2577.76 | 2366.96 | 1844.34 | 713.23 | 505.58 | 852.01 | 771.72 | 0.381 | 0.320 | 0.473 | 0.369 |
| 23397 | 418.34 | 361.93 | 874.81 | 736.64 | 630.25 | 600.09 | 187.08 | 161.28 | 264.49 | 232.57 |   |   |   |   |
| 23428 | 1944.02 | 2363.47 | 4385.62 | 4395.91 | 3563.45 | 3881.40 | 918.76 | 968.95 | 1495.06 | 1240.02 | 0.462 | 0.561 | 0.624 | 0.679 |

… (65 more rows in the original file)

## flow\_2050NB\_r21.csv

[Open the file](inputs/flow_2050NB_r21.csv) · CSV table, 12 KB

| ID1 | AB\_AM\_VEH | BA\_AM\_VEH | AB\_MD\_VEH | BA\_MD\_VEH | AB\_PM\_VEH | BA\_PM\_VEH | AB\_EV\_VEH | BA\_EV\_VEH | AB\_NT\_VEH | BA\_NT\_VEH | AB\_AM\_VOC | BA\_AM\_VOC | AB\_PM\_VOC | BA\_PM\_VOC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20118 | 880.38 | 1364.33 | 1238.48 | 1347.81 | 1886.08 | 1489.87 | 365.43 | 389.13 | 500.73 | 509.69 | 0.478 | 0.741 | 0.754 | 0.596 |
| 20266 | 4095.40 | 3234.27 | 6247.81 | 5409.81 | 4316.87 | 6899.04 | 1709.12 | 1472.73 | 2322.19 | 2035.07 | 0.648 | 0.512 | 0.504 | 0.805 |
| 20303 | 198.54 | 226.98 | 456.14 | 576.92 | 344.38 | 391.30 | 112.36 | 119.51 | 143.17 | 148.19 |   |   |   |   |
| 20327 | 374.89 | 261.13 | 857.19 | 536.65 | 641.24 | 401.67 | 164.80 | 117.33 | 243.18 | 184.65 |   |   |   |   |
| 20362 | 409.18 | 305.46 | 786.31 | 598.87 | 664.05 | 528.83 | 187.10 | 151.98 | 260.62 | 176.37 |   |   |   |   |
| 20364 | 4654.09 | 2998.51 | 5614.17 | 5864.82 | 4795.14 | 6012.78 | 1564.02 | 1722.43 | 2168.99 | 2279.49 | 0.737 | 0.475 | 0.559 | 0.701 |
| 20366 | 2863.05 | 2246.29 | 7235.44 | 5100.59 | 4658.89 | 3525.75 | 1529.55 | 1007.64 | 1891.56 | 1561.05 | 0.453 | 0.356 | 0.544 | 0.411 |
| 20381 | 2784.07 | 1983.30 | 3254.87 | 2896.75 | 2906.02 | 3836.75 | 963.69 | 848.31 | 1239.72 | 1105.38 | 0.756 | 0.538 | 0.581 | 0.767 |
| 20423 | 639.22 | 571.83 | 1252.81 | 1158.65 | 978.34 | 841.20 | 281.72 | 243.95 | 376.99 | 321.80 | 0.405 | 0.362 | 0.457 | 0.393 |
| 20431 | 3149.81 | 4262.41 | 4928.23 | 5022.57 | 5808.37 | 4204.58 | 1325.86 | 1437.69 | 1805.30 | 1952.06 | 0.499 | 0.675 | 0.678 | 0.491 |
| 20483 | 221.09 | 240.17 | 409.93 | 528.85 | 343.05 | 387.45 | 108.32 | 106.37 | 124.18 | 151.24 |   |   |   |   |
| 20591 | 439.67 | 151.44 | 966.07 | 291.30 | 655.32 | 256.77 | 214.32 | 60.81 | 241.10 | 103.59 |   |   |   |   |
| 20605 | 2824.89 | 3819.41 | 5671.51 | 6065.01 | 5480.88 | 4146.74 | 1629.11 | 1744.88 | 2194.21 | 2408.20 | 0.671 | 0.907 | 0.959 | 0.726 |
| 20694 | 2858.08 | 3183.64 | 4543.45 | 5739.53 | 4921.22 | 3822.27 | 1281.40 | 1668.85 | 1735.90 | 2185.10 | 0.453 | 0.504 | 0.574 | 0.446 |
| 20774 | 1718.80 | 1968.12 | 3797.28 | 4504.73 | 3042.89 | 2843.90 | 877.44 | 972.46 | 1323.39 | 1275.34 | 0.408 | 0.467 | 0.533 | 0.498 |
| 20789 | 521.46 | 551.16 | 1046.13 | 1187.33 | 753.00 | 921.33 | 236.62 | 243.04 | 361.17 | 377.18 | 0.330 | 0.349 | 0.351 | 0.430 |
| 20796 | 2759.30 | 2533.04 | 4724.10 | 4120.49 | 3119.29 | 4160.09 | 1327.70 | 1188.07 | 1829.95 | 1597.50 | 0.437 | 0.401 | 0.364 | 0.485 |
| 20830 | 458.88 | 493.10 | 916.55 | 938.53 | 712.51 | 866.43 | 223.44 | 225.73 | 302.32 | 286.21 | 0.291 | 0.312 | 0.333 | 0.404 |
| 20849 | 233.70 | 349.64 | 410.75 | 637.39 | 368.21 | 585.40 | 105.55 | 155.34 | 148.97 | 229.10 |   |   |   |   |
| 20873 | 2346.30 | 1614.60 | 2977.23 | 2871.92 | 2640.96 | 3410.73 | 809.69 | 820.19 | 1165.89 | 1090.62 | 0.637 | 0.438 | 0.528 | 0.682 |
| 21124 | 373.16 | 257.82 | 745.59 | 547.89 | 669.18 | 368.98 | 175.11 | 118.85 | 260.11 | 147.21 |   |   |   |   |
| 21159 | 528.62 | 500.00 | 1121.95 | 1199.09 | 820.11 | 834.40 | 230.40 | 216.33 | 316.46 | 292.15 | 0.335 | 0.317 | 0.383 | 0.389 |
| 21265 | 257.19 | 355.11 | 637.95 | 736.78 | 431.03 | 495.99 | 135.56 | 141.87 | 185.20 | 189.00 |   |   |   |   |
| 21296 | 3581.42 | 2741.61 | 5883.00 | 5341.00 | 4126.46 | 5291.03 | 1682.42 | 1492.47 | 2314.17 | 2023.10 | 0.851 | 0.651 | 0.722 | 0.926 |
| 21312 | 2888.87 | 4515.28 | 5650.37 | 5446.72 | 5792.92 | 4652.13 | 1659.45 | 1517.37 | 2196.14 | 2104.30 | 0.457 | 0.715 | 0.676 | 0.543 |
| 21324 | 2899.90 | 2109.61 | 3390.29 | 3081.24 | 3026.92 | 4081.10 | 1003.78 | 902.33 | 1291.30 | 1175.78 | 0.787 | 0.573 | 0.605 | 0.816 |
| 21336 | 2552.39 | 3424.77 | 5500.97 | 5843.57 | 4948.53 | 3665.85 | 1589.03 | 1628.11 | 2104.04 | 2283.84 | 0.606 | 0.813 | 0.866 | 0.642 |
| 21473 | 4092.61 | 4716.65 | 6897.82 | 6750.66 | 6813.03 | 6093.43 | 2042.40 | 1974.52 | 2784.27 | 2666.66 | 0.648 | 0.747 | 0.795 | 0.711 |
| 21538 | 579.31 | 540.35 | 1113.32 | 1071.71 | 888.60 | 726.53 | 259.56 | 256.43 | 399.42 | 282.35 | 0.367 | 0.342 | 0.415 | 0.339 |
| 21554 | 150.30 | 150.04 | 304.72 | 285.95 | 223.28 | 255.59 | 61.17 | 77.17 | 91.44 | 105.76 |   |   |   |   |
| 21595 | 3700.14 | 2866.76 | 5399.23 | 4833.16 | 3871.47 | 5620.75 | 1528.02 | 1328.06 | 2076.33 | 1896.20 | 0.879 | 0.681 | 0.678 | 0.984 |
| 21696 | 306.75 | 318.93 | 569.70 | 673.32 | 436.66 | 478.32 | 155.97 | 123.49 | 208.55 | 196.12 |   |   |   |   |
| 21753 | 4190.00 | 3287.06 | 6392.13 | 5498.11 | 4416.59 | 7011.65 | 1748.60 | 1496.77 | 2375.83 | 2068.29 | 0.663 | 0.520 | 0.515 | 0.818 |
| 21811 | 1445.02 | 2097.65 | 2379.53 | 2578.26 | 2866.35 | 2224.37 | 708.52 | 715.50 | 952.80 | 983.34 | 0.392 | 0.569 | 0.573 | 0.445 |
| 21876 | 810.80 | 930.64 | 1510.48 | 1304.52 | 1257.15 | 1632.37 | 435.56 | 363.97 | 557.58 | 496.98 | 0.440 | 0.505 | 0.503 | 0.653 |
| 21999 | 519.57 | 601.01 | 1282.96 | 1265.07 | 968.86 | 906.40 | 251.23 | 255.30 | 343.44 | 353.71 | 0.329 | 0.381 | 0.452 | 0.423 |
| 22000 | 370.41 | 397.00 | 749.71 | 918.84 | 613.91 | 620.24 | 158.28 | 204.74 | 204.89 | 258.83 |   |   |   |   |
| 22107 | 2150.90 | 2236.48 | 4699.27 | 4123.53 | 3857.30 | 3578.19 | 1163.94 | 978.85 | 1354.41 | 1215.95 | 0.511 | 0.531 | 0.675 | 0.626 |
| 22133 | 2366.97 | 2426.75 | 4732.03 | 5145.17 | 3533.41 | 4244.28 | 1140.88 | 1121.04 | 1449.49 | 1678.32 | 0.375 | 0.384 | 0.412 | 0.495 |
| 22180 | 2413.71 | 1498.72 | 3006.46 | 2623.94 | 2157.74 | 3345.76 | 875.07 | 752.48 | 1180.06 | 977.15 | 0.655 | 0.407 | 0.432 | 0.669 |
| 22232 | 3801.47 | 2847.98 | 6244.47 | 5548.21 | 4380.00 | 5496.30 | 1785.79 | 1550.37 | 2456.36 | 2101.59 | 0.903 | 0.676 | 0.766 | 0.962 |
| 22265 | 2383.35 | 1606.36 | 3024.25 | 2857.25 | 2682.67 | 3393.30 | 822.47 | 816.00 | 1184.30 | 1085.05 | 0.647 | 0.436 | 0.537 | 0.679 |
| 22315 | 1523.30 | 1055.90 | 2019.55 | 2201.23 | 1594.53 | 1445.29 | 559.17 | 620.47 | 757.95 | 802.76 | 0.413 | 0.287 | 0.319 | 0.289 |
| 22409 | 2232.32 | 2267.17 | 2386.83 | 2889.80 | 3174.60 | 2335.29 | 648.24 | 809.46 | 898.91 | 1080.44 | 0.606 | 0.615 | 0.635 | 0.467 |
| 22411 | 494.69 | 581.03 | 1001.85 | 995.45 | 757.08 | 927.88 | 210.43 | 269.46 | 303.55 | 342.32 | 0.313 | 0.368 | 0.353 | 0.433 |
| 22635 | 2666.64 | 4372.49 | 5051.05 | 5068.33 | 6065.25 | 4517.02 | 1449.90 | 1511.42 | 1974.93 | 1960.99 | 0.422 | 0.692 | 0.708 | 0.527 |
| 22690 | 2763.30 | 3059.08 | 4392.79 | 5514.96 | 4758.03 | 3672.72 | 1238.91 | 1603.56 | 1678.34 | 2099.60 | 0.438 | 0.484 | 0.555 | 0.428 |
| 22718 | 477.62 | 568.65 | 1170.35 | 1232.64 | 886.17 | 966.29 | 260.44 | 241.83 | 358.51 | 350.23 | 0.302 | 0.360 | 0.414 | 0.451 |
| 22802 | 3182.75 | 2380.44 | 5853.26 | 5643.63 | 5440.73 | 3965.17 | 1609.69 | 1251.79 | 1944.96 | 1816.44 | 0.504 | 0.377 | 0.635 | 0.463 |
| 22881 | 2691.28 | 1740.01 | 4858.00 | 4573.26 | 3544.90 | 3139.18 | 1132.56 | 1018.51 | 1454.27 | 1317.68 | 0.639 | 0.413 | 0.620 | 0.549 |
| 23091 | 349.31 | 312.39 | 755.06 | 664.45 | 558.15 | 464.54 | 151.74 | 155.49 | 217.33 | 200.61 |   |   |   |   |
| 23215 | 254.19 | 324.35 | 541.90 | 574.20 | 398.67 | 468.37 | 111.63 | 128.80 | 174.78 | 185.72 |   |   |   |   |
| 23219 | 3371.60 | 2757.73 | 4822.07 | 4597.27 | 3800.31 | 5562.78 | 1402.07 | 1303.02 | 1824.98 | 1716.69 | 0.801 | 0.655 | 0.665 | 0.973 |
| 23234 | 1737.51 | 1264.38 | 1808.13 | 1652.49 | 1699.11 | 2244.15 | 494.99 | 467.88 | 683.38 | 655.99 | 0.472 | 0.343 | 0.340 | 0.449 |
| 23306 | 278.99 | 327.30 | 593.20 | 626.14 | 411.19 | 496.04 | 114.45 | 148.58 | 171.64 | 222.44 |   |   |   |   |
| 23362 | 1138.47 | 1408.88 | 1625.51 | 1663.92 | 2214.93 | 1630.49 | 456.73 | 478.19 | 649.55 | 639.12 | 0.309 | 0.382 | 0.443 | 0.326 |
| 23391 | 1382.25 | 1166.79 | 3034.60 | 2528.07 | 2338.09 | 1812.21 | 711.09 | 498.93 | 838.60 | 755.25 | 0.375 | 0.317 | 0.468 | 0.362 |
| 23397 | 419.81 | 363.54 | 875.56 | 737.60 | 632.28 | 601.01 | 187.67 | 161.39 | 265.40 | 232.92 |   |   |   |   |
| 23428 | 1923.96 | 2328.78 | 4308.62 | 4328.64 | 3487.71 | 3808.32 | 906.40 | 964.10 | 1483.92 | 1221.33 | 0.457 | 0.553 | 0.610 | 0.666 |

… (65 more rows in the original file)
