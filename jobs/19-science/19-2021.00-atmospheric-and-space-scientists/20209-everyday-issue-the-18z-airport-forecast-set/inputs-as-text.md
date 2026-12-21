# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HAF\_EWINS\_Manual\_Ch6\_TAF.pdf

[Open the file](inputs/HAF_EWINS_Manual_Ch6_TAF.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
HARPETH AIR FREIGHT, INC.   EWINS POLICIES AND PROCEDURES MANUAL
Chapter 6   Rev 9   02 MAR 2026
6-1
Controlled copy: Met Desk
CHAPTER 6 COMPANY TERMINAL FORECASTS
6.1 Stations and schedule
The Met Desk issues a company TAF for KCKV, KBNA, KMQY, KTHA and KCSV four times a day. Each TAF is
valid for 24 hours from the set time. Dispatch plans fuel, alternates and release from these TAFs.
Set
Issue no later than
Valid (example, 1st of month)
00Z
2340Z
0100/0200
06Z
0540Z
0106/0206
12Z
1140Z
0112/0212
18Z
1740Z
0118/0218
The forecast discussion follows within 30 minutes of the set.
6.2 Bulletin format
One plain text file per set, all five stations, in the order CKV, BNA, MQY, THA, CSV. The dispatch system reads
the file, so no formatting, tabs or commentary inside it. File name: HAF_TAF_ddMMMyy_hhZ.txt. The date/time
group on each TAF is the issue time, not the set time. End each TAF with an equals sign. Example layout:
HAF TAF SET 091800Z
ISSUED 091735Z  FCSTR LW
TAF KMQY 091735Z 0918/1018 24008KT P6SM SCT050
  FM100100 20005KT P6SM SKC
  FM100900 VRB03KT 4SM BR SCT003
    TEMPO 1010/1013 1SM BR BKN003
  FM101400 22007KT P6SM FEW045=
6.3 Groups and elements
• FM for any lasting change. We do not use BECMG. Give FM times to the half hour or better in the first 12
hours, to the hour after that.
• TEMPO for conditions lasting under an hour at a time and less than half the window in total. Window no longer
than 4 hours. Give it a place inside one FM group; do not run it across the next FM.
• PROB30 only for showers or thunder, and not in the first 9 hours of the TAF.
• VCSH, VCTS, VCFG may be used in the first line or an FM group, not in TEMPO or PROB30.
• Wind. Include gusts when peaks are expected to run 8 kt or more above the sustained speed. 00000KT for calm,
VRB for 6 kt or less with no settled direction.
• Visibility in statute miles; weather or obscuration is required at 6SM or less.
• Sky. Heights AGL at the station. Use VV for an indefinite ceiling. CB goes on the cloud group whenever TS is
forecast.
Start a new group when a ceiling is expected to cross 3,000, 2,000, 1,000, 500 or 200 ft, when visibility is expected
to cross 5, 3, 1 or 1/2 mile, or when the wind shifts 30 degrees or more at 10 kt or more.
6.4 Thunder
Thunder goes in a company TAF when the peak 1-hour lightning probability for the station in the latest guidance
(LAMP LP1) is 30 percent or higher. Place it at the forecaster's own frontal or storm time, not the model's. Below 30
percent leave it out and state the chance in the discussion.
6.5 Low level wind shear
Code non-convective shear as WS020/dddffKT when the vector difference between the surface wind and the wind at
2,000 ft AGL is expected to be 30 kt or more for at least 2 hours. Wind in the group is the wind at 2,000 ft. End the

--- page 2 of 2 ---
HARPETH AIR FREIGHT, INC.   EWINS POLICIES AND PROCEDURES MANUAL
Chapter 6   Rev 9   02 MAR 2026
6-2
Controlled copy: Met Desk
shear with the FM group for frontal passage unless the shear continues behind the front.
6.6 Amendments
Element
Amend when observed or expected conditions differ from the TAF and cross
Ceiling
2,000, 1,000, 500 or 200 ft
Visibility
3, 1 or 1/2 mile
Wind
Direction off by 30 degrees with 12 kt or more; sustained speed or gust off by 10 kt
Thunder, LLWS
Occurs or is expected and is not in the TAF, or is in the TAF and no longer expected
Timing
Frontal passage more than 1 hour off the FM time
6.7 Forecast discussion
One page, Word. Readers are dispatchers and the next forecaster. It carries a short synopsis; a table of the main
timings by station (frontal passage, lowest ceiling and visibility and when, return to 2,000 ft and 3 miles or better);
the reasoning by station where it departs from guidance; and confidence, including what would cause an
amendment. Write times in Z with local in brackets where dispatch will act on them.
Dispatch needs an alternate for any arrival with a ceiling below 2,000 ft or visibility below 3 miles within an hour
either side of the ETA. Keep those windows easy to find.
Appendix 6A Station notes
Station
Lat / Lon
Elev
(ft)
Obs
Local effects
KCKV
Clarksville
36.62 N
87.42 W
550
ASOS
Cumberland and Red River valleys. If it rains in the evening, then clears
by about 08Z with wind 3 kt or less, expect BR of 2 to 4 miles from 2 to
3 hours before sunrise until 1 to 2 hours after. Below 1 mile needs a
long calm period, usually with the high overhead.
KBNA
Nashville
36.12 N
86.68 W
599
ASOS
Stratus behind fall fronts normally keeps about the same base above sea
level that it had over the Missouri and Illinois stations. Radiation fog is
uncommon with 4 kt or more of wind.
KMQY Smyrna
36.01 N
86.52 W
543
ASOS
Runs close to BNA. Fog a little more likely than BNA on calm
mornings.
KTHA
Tullahoma
35.38 N
86.25 W
1,084
AWOS-3
Highland Rim. The same deck sits about 500 ft closer to the ground
than at BNA. AWOS does not report thunder.
KCSV
Crossville
35.95 N
85.08 W
1,881
ASOS
Cumberland Plateau. In northwest flow behind a front, a deck based
below about 1,900 ft MSL is on the ground here: 1/4 to 1/2 mile FG
with VV001 or OVC001-002, even with 10 kt of wind. Upslope flow
holds it. October to April it usually lifts to 500 ft only after sunrise and
breaks between 14Z and 17Z, well after BNA has cleared.
Sunset and sunrise for mid-October: BNA 2314Z and 1156Z. CSV is about 6 minutes earlier for both.
```

## HAF\_TAF\_14OCT26\_12Z.txt

[Open the file](inputs/HAF_TAF_14OCT26_12Z.txt) · text, 2 KB

```
HAF TAF SET 141200Z
ISSUED 141140Z  FCSTR TR

TAF KCKV 141140Z 1412/1512 18010KT 5SM BR BKN007
  FM141400 18012KT P6SM BKN015
  FM141600 18015G25KT P6SM BKN030
  FM142230 19015G26KT P6SM VCSH BKN035 OVC080
    TEMPO 1423/1424 2SM TSRA BKN020CB
  FM150000 33014G23KT 5SM -SHRA BR OVC011
  FM150400 34009KT P6SM BKN025
  FM150700 34004KT P6SM SKC=

TAF KBNA 141140Z 1412/1512 18011KT 5SM BR BKN007
  FM141400 17012KT P6SM BKN014
  FM141600 18016G25KT P6SM BKN030
  FM150030 19014KT P6SM VCSH BKN035 OVC080
  FM150200 33013G23KT 5SM -SHRA BR OVC010
  FM150600 34010KT P6SM BKN025
  FM150900 34006KT P6SM SKC=

TAF KMQY 141140Z 1412/1512 18010KT 5SM BR BKN007
  FM141400 18012KT P6SM BKN015
  FM141600 18015G25KT P6SM BKN030
  FM150100 18013KT P6SM VCSH BKN035 OVC080
  FM150230 33012G22KT 5SM -SHRA BR OVC011
  FM150630 34009KT P6SM BKN025
  FM150930 34006KT P6SM SKC=

TAF KTHA 141140Z 1412/1512 18008KT 5SM BR BKN006
  FM141430 18010KT P6SM BKN014
  FM141700 18013G23KT P6SM BKN030
  FM142300 18010KT P6SM BKN030 WS020/20043KT
  FM150400 33012G22KT 4SM -SHRA BR OVC007
  FM150800 34009KT P6SM BKN018
  FM151100 34006KT P6SM SKC=

TAF KCSV 141140Z 1412/1512 18009KT 5SM BR BKN006
  FM141500 18010KT P6SM BKN011
  FM141730 18013G23KT P6SM BKN025
  FM142300 18010KT P6SM BKN025 WS020/20046KT
  FM150530 33013G22KT 3SM -SHRA BR OVC005
  FM150700 33011KT 1/2SM FG OVC002=

------------------------------------------------------------
TURNOVER NOTE  0700L WED 14 OCT   TR TO DAY DESK

Front was between SGF and VIH when I built these. Frontal timing in the
12Z set is straight off the 06Z HRRR. I have not gone back and checked it
against the wind shifts since about 10Z, so please re-time it for 18Z.

Nothing severe. SPC has us in general thunder only. Only put TS in at CKV
because the 06Z guidance had everyone else under 30.

Morning stratus came in a bit lower than I wanted at all five but should
be gone by mid morning.

THA AWOS was out 02Z-04Z overnight, back up and looks fine.

TR
```

## chart\_pack\_14OCT26.pdf

[Open the file](inputs/chart_pack_14OCT26.pdf) · PDF, 222 KB

```
--- page 1 of 5 ---
96W
94W
92W
90W
88W
86W
84W
82W
33N
34N
35N
36N
37N
38N
39N
40N
SURFACE ANALYSIS   VALID 1600 UTC WED 14 OCT 2026
MSLP (2 mb), front, station plots from 1553Z obs: temp / dew point (F), wind (kt), pressure (tenths mb)
1008
1010
1012
1014
1014
1016
1016
1018
55
42
153
JLN
55
43
142
SGF
52
47
126
UNO
52
45
124
VIH
55
49
109
STL
54
51
109
FAM
63
57
106
POF
68
60
109
JBR
68
60
097
CGI
68
60
093
MDH
70
60
105
PAH
70
60
124
MEM
70
60
125
MKL
71
60
102
EVV
70
60
124
BWG
70
60
122
CKV
70
60
133
BNA
67
59
143
THA
63
57
142
CSV
Harpeth Air Freight Meteorology  |  chart pack 14 OCT 2026  |  page 1 of 5

--- page 2 of 5 ---
92W
90W
88W
86W
34N
35N
36N
37N
38N
39N
40N
SGF
UNO
VIH
STL
FAM
POF
JBR
CGI
MDH
PAH
MEM
MKL
EVV
BWG
CKV
BNA
MQY
THA
COMPOSITE REFLECTIVITY  1350 UTC 14 OCT 2026
92W
90W
88W
86W
34N
35N
36N
37N
38N
39N
40N
SGF
UNO
VIH
STL
FAM
POF
JBR
CGI
MDH
PAH
MEM
MKL
EVV
BWG
CKV
BNA
MQY
THA
COMPOSITE REFLECTIVITY  1550 UTC 14 OCT 2026
10
15
20
25
30
35
40
45
50
55
60
65
dBZ
Harpeth Air Freight Meteorology  |  chart pack 14 OCT 2026  |  page 2 of 5

--- page 3 of 5 ---
−30
−20
−10
0
10
20
30
40
50
Temperature (C)
1000
925
850
700
500
400
300
250
200
150
hPa
1
2
4
7
10
16
24
OBSERVED SOUNDING  72327 OHX  1200 UTC 14 OCT 2026
red: temperature   green: dew point   black dashed: surface parcel at 78/61 F (forecast afternoon)
Harpeth Air Freight Meteorology  |  chart pack 14 OCT 2026  |  page 3 of 5

--- page 4 of 5 ---
F06  valid Wed 1800 14 OCT UTC
1008
1010
1012
1014
1014
1016
F12  valid Thu 0000 15 OCT UTC
1008
1010
1012
1014
1014
F15  valid Thu 0300 15 OCT UTC
100
1008
1010
1012
1012
1014
1014
1016
F24  valid Thu 1200 15 OCT UTC
1010
1012
1014
1016
0.01
0.03
0.06
0.10
0.15
0.20
0.30
HRRR 1200 UTC 14 OCT 2026:  MSLP (2 mb), 10 m wind (kt), 1 h precipitation (in)     red triangles: CKV BNA MQY THA CSV
Harpeth Air Freight Meteorology  |  chart pack 14 OCT 2026  |  page 4 of 5

--- page 5 of 5 ---
12Z
14Z
16Z
18Z
20Z
22Z
00Z
02Z
04Z
06Z
08Z
10Z
12Z
14Z
16Z
18Z
0
1000
2000
3000
4000
5000
6000
7000
8000
ft AGL
KBNA  HRRR 1200 UTC 14 OCT 2026   time-height: relative humidity (%), wind (kt)   field elev 599 ft
12Z
14Z
16Z
18Z
20Z
22Z
00Z
02Z
04Z
06Z
08Z
10Z
12Z
14Z
16Z
18Z
0
1000
2000
3000
4000
5000
6000
7000
8000
ft AGL
KCSV  HRRR 1200 UTC 14 OCT 2026   time-height: relative humidity (%), wind (kt)   field elev 1881 ft
0
30
50
70
80
90
95
101
Harpeth Air Freight Meteorology  |  chart pack 14 OCT 2026  |  page 5 of 5
```

## guidance\_lamp15z\_mav12z.txt

[Open the file](inputs/guidance_lamp15z_mav12z.txt) · text, 13 KB

```
HARPETH AIR FREIGHT - METEOROLOGY / STATION GUIDANCE PULL 141605Z

==== GFS LAMP 1500 UTC ====

 KCKV   GFS LAMP GUIDANCE  10/14/2026  1500 UTC
 UTC  16 17 18 19 20 21 22 23 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16
 TMP  70 73 76 78 79 77 70 61 58 56 56 55 54 48 47 46 46 44 43 43 43 43 42 48 52
 DPT  60 60 60 60 61 61 60 57 54 51 50 48 47 46 45 44 44 43 43 42 42 42 42 42 42
 WDR  18 18 18 18 18 19 31 33 33 33 34 34 34 34 34 34 34 34 35 35 35 35 35 35 35
 WSP  15 15 16 16 17 17 14 13 13 12 10 09 08 06 05 04 03 03 02 02 01 01 03 05 06
 WGS  24 25 25 26 26 26 23 22 22 NG NG NG NG NG NG NG NG NG NG NG NG NG NG NG NG
 PPO   2  1  2  2  1  2 44 87 46 12  2  2  2  3  1  1  1  2  2  1  1  1  2  2  1
 PCO   N  N  N  N  N  N  N  Y  Y  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 P06                          93                68                 3            
 LP1   1  1  0  1  2 20 41 20  2  0  0  0  1  0  0  1  1  0  0  0  1  1  1  0  1
 LC1   N  N  N  N  N  L  M  L  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 CP1   1  1  0  1  4 32 69 46 11  1  1  0  1  1  1  0  1  0  0  1  1  1  0  1  1
 CC1   N  N  N  N  N  L  H  M  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 CLD  BK BK BK BK BK OV OV OV OV OV OV BK SC CL CL CL CL CL CL CL CL CL CL CL FW
 CIG   5  6  6  6  6  6  4  4  4  4  4  5  8  8  8  8  8  8  8  8  8  8  8  8  8
 VIS   7  7  7  7  7  7  5  5  5  6  7  7  7  7  7  7  7  6  5  5  5  5  5  7  7
 OBV   N  N  N  N  N  N  N BR BR BR  N  N  N  N  N  N  N BR BR BR BR BR BR  N  N

 KBNA   GFS LAMP GUIDANCE  10/14/2026  1500 UTC
 UTC  16 17 18 19 20 21 22 23 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16
 TMP  70 73 76 78 79 77 74 72 70 62 59 56 55 55 54 48 47 46 46 45 45 45 44 47 51
 DPT  60 60 60 60 61 61 61 61 61 57 54 52 50 48 47 46 45 44 44 43 43 42 42 42 42
 WDR  18 18 18 18 18 18 18 19 19 33 33 33 33 34 34 34 34 34 34 34 34 35 35 35 35
 WSP  15 16 16 17 17 17 17 15 14 13 13 12 11 11 10 10 09 08 07 06 06 05 05 06 06
 WGS  25 25 26 26 26 26 26 25 NG 22 22 21 NG NG NG NG NG NG NG NG NG NG NG NG NG
 PPO   1  1  1  3  2  2  2  3 24 90 59 19  4  1  1  1  2  1  3  2  1  2  1  1  1
 PCO   N  N  N  N  N  N  N  N  N  Y  Y  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 P06                          48                95                 3            
 LP1   0  1  0  1  0  1  1 11 36 27  5  1  1  0  0  1  1  0  1  1  1  0  0  0  1
 LC1   N  N  N  N  N  N  N  N  M  L  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 CP1   1  1  0  1  0  1  2 20 59 56 17  2  1  0  0  1  1  1  1  0  0  0  1  1  1
 CC1   N  N  N  N  N  N  N  L  M  M  L  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 CLD  BK BK BK BK BK BK BK OV OV OV OV OV OV OV BK CL CL CL CL CL CL CL CL CL FW
 CIG   5  6  6  6  6  6  6  6  6  4  3  3  4  4  5  8  8  8  8  8  8  8  8  8  8
 VIS   7  7  7  7  7  7  7  7  5  5  5  6  6  7  7  7  7  7  7  7  7  7  7  7  7
 OBV   N  N  N  N  N  N  N  N  N BR BR BR BR  N  N  N  N  N  N  N  N  N  N  N  N

 KMQY   GFS LAMP GUIDANCE  10/14/2026  1500 UTC
 UTC  16 17 18 19 20 21 22 23 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16
 TMP  71 73 76 78 79 77 75 72 70 67 61 58 56 56 55 53 48 47 46 46 45 45 45 48 52
 DPT  60 60 60 61 61 61 61 61 61 59 56 53 51 49 48 46 45 45 44 43 43 43 42 42 42
 WDR  18 18 18 18 18 18 18 18 19 33 33 33 33 34 34 34 34 34 34 34 34 35 35 35 35
 WSP  14 15 15 16 16 16 16 14 14 13 12 11 11 10 10 09 08 07 06 06 05 05 04 04 05
 WGS  24 24 25 26 25 25 25 24 NG 22 21 20 NG NG NG NG NG NG NG NG NG NG NG NG NG
 PPO   1  1  1  2  3  1  3  2  7 62 81 37  7  1  3  1  1  1  1  1  1  1  1  1  2
 PCO   N  N  N  N  N  N  N  N  N  Y  Y  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 P06                          21                95                 3            
 LP1   1  0  1  0  0  1  1  3 22 34 13  1  1  0  1  1  1  1  1  1  1  1  1  1  1
 LC1   N  N  N  N  N  N  N  N  L  M  L  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 CP1   1  0  0  1  1  0  1  7 37 62 33  6  0  0  1  1  1  1  1  1  1  1  1  1  1
 CC1   N  N  N  N  N  N  N  N  M  H  L  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 CLD  BK BK BK BK BK BK BK BK OV OV OV OV OV OV BK SC CL CL CL CL CL CL CL CL FW
 CIG   5  6  6  6  6  6  6  6  6  4  4  4  4  4  5  8  8  8  8  8  8  8  8  8  8
 VIS   7  7  7  7  7  7  7  7  7  5  5  5  6  7  7  7  7  7  7  7  7  7  7  7  7
 OBV   N  N  N  N  N  N  N  N  N  N BR BR BR  N  N  N  N  N  N  N  N  N  N  N  N

 KTHA   GFS LAMP GUIDANCE  10/14/2026  1500 UTC
 UTC  16 17 18 19 20 21 22 23 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16
 TMP  68 71 73 75 76 75 72 70 68 66 65 59 55 53 52 53 53 47 46 45 44 44 43 46 50
 DPT  59 59 59 59 60 60 60 60 60 60 60 56 53 51 49 47 46 44 44 43 42 42 41 41 41
 WDR  18 18 18 18 18 18 18 18 18 19 19 33 33 33 33 34 34 34 34 34 34 34 34 35 35
 WSP  12 13 13 14 14 14 14 10 10 10 10 12 12 11 10 10 09 09 08 07 06 05 05 04 04
 WGS  22 22 23 24 23 23 23 21 NG NG NG 21 21 20 NG NG NG NG NG NG NG NG NG NG NG
 PPO   1  2  2  1  3  1  1  1  2  2 25 90 60 17  2  1  1  2  1  3  2  1  2  1  1
 PCO   N  N  N  N  N  N  N  N  N  N  N  Y  Y  N  N  N  N  N  N  N  N  N  N  N  N
 P06                           8                94                 3            
 LP1   0  0  1  1  1  1  1  1  1  6 19 14  3  1  0  0  1  1  1  1  0  1  1  1  1
 LC1   N  N  N  N  N  N  N  N  N  N  L  L  N  N  N  N  N  N  N  N  N  N  N  N  N
 CP1   1  1  1  0  0  1  1  0  2 15 42 40 12  2  2  0  0  1  1  0  1  1  1  1  1
 CC1   N  N  N  N  N  N  N  N  N  L  M  M  L  N  N  N  N  N  N  N  N  N  N  N  N
 CLD  BK BK BK BK BK BK BK BK BK OV OV OV OV OV OV OV BK CL CL CL CL CL CL CL FW
 CIG   5  5  6  6  6  6  5  5  5  5  5  3  3  3  3  4  5  8  8  8  8  8  8  8  8
 VIS   7  7  7  7  7  7  7  7  7  7  5  5  5  5  6  7  7  7  7  7  7  7  7  7  7
 OBV   N  N  N  N  N  N  N  N  N  N  N BR BR BR BR  N  N  N  N  N  N  N  N  N  N

 KCSV   GFS LAMP GUIDANCE  10/14/2026  1500 UTC
 UTC  16 17 18 19 20 21 22 23 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16
 TMP  64 66 69 71 72 70 68 65 64 62 61 59 57 53 50 48 46 44 43 43 42 42 43 44 46
 DPT  57 57 58 58 58 58 58 59 59 58 58 58 57 53 50 48 46 44 43 42 41 40 40 39 39
 WDR  18 18 18 18 18 18 18 18 18 18 18 19 32 33 33 33 34 34 34 34 34 34 34 34 35
 WSP  13 13 14 14 14 14 14 10 10 10 10 10 13 13 12 12 11 11 10 09 09 09 09 08 08
 WGS  22 23 23 24 24 24 24 22 NG NG NG NG 22 22 21 NG NG NG NG NG NG NG NG NG NG
 PPO   1  3  2  2  1  1  2  2  1  1  2  4 53 83 40  9  2  2  1  2  3  1  1  1  1
 PCO   N  N  N  N  N  N  N  N  N  N  N  N  Y  Y  N  N  N  N  N  N  N  N  N  N  N
 P06                           4                92                 7            
 LP1   1  1  0  1  0  1  0  1  1  1  1  6  9  4  2  1  1  1  0  1  1  1  0  1  1
 LC1   N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N
 CP1   0  1  1  1  0  1  1  1  0  1  4 20 38 22  4  2  1  0  0  1  1  0  1  0  1
 CC1   N  N  N  N  N  N  N  N  N  N  N  L  M  L  N  N  N  N  N  N  N  N  N  N  N
 CLD  BK BK BK BK BK BK BK BK BK BK BK OV OV OV OV OV OV OV OV OV OV OV OV OV BK
 CIG   4  5  5  6  6  5  5  5  5  5  5  5  4  2  2  2  2  2  1  1  2  3  3  4  4
 VIS   7  7  7  7  7  7  7  7  7  7  7  7  5  2  2  2  2  2  2  3  3  3  5  7  7
 OBV   N  N  N  N  N  N  N  N  N  N  N  N  N FG FG FG FG FG FG BR BR BR BR  N  N

==== GFS MOS (MAV) 1200 UTC ====

 KCKV   GFS MOS GUIDANCE   10/14/2026  1200 UTC
 DT /OCT  14/OCT  15                /OCT  16                /OCT  17
 HR   18 21 00 03 06 09 12 15 18 21 00 03 06 09 12 15 18 21 00 06 12
 X/N        78          41          62          40          67    43
 TMP  76 77 62 56 48 45 43 48 59 60 51 46 43 41 40 49 62 64 53 46 43
 DPT  60 61 58 50 46 44 43 42 41 40 41 41 41 39 38 42 42 43 43 44 41
 CLD  BK BK OV OV CL CL CL CL FW CL CL CL CL CL CL CL FW FW FW FW FW
 WDR  18 18 33 33 34 34 35 35 35 35 35 35 04 04 04 13 13 13 13 13 13
 WSP  14 15 12 10 06 03 02 02 06 05 03 03 03 03 03 05 05 05 03 03 03
 P06        81    83     3     0     0     0     0     0     0  2  2
 P12        83          85           1           0           1     4
 Q06         2     2     0     0     0     0     0     0     0  0  0
 Q12         2           2           0           0                  
 T06      38/ 3 14/ 1  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0
 T12                  16/ 1           0/ 0           0/ 0   
 CIG   6  6  4  4  8  8  8  8  8  8  8  8  8  8  8  8  8  8  8  8  8
 VIS   7  7  5  6  7  6  5  7  7  7  7  7  7  7  7  7  7  7  7  7  7
 OBV   N  N BR BR  N BR BR  N  N  N  N  N  N  N  N  N  N  N  N  N  N

 KBNA   GFS MOS GUIDANCE   10/14/2026  1200 UTC
 DT /OCT  14/OCT  15                /OCT  16                /OCT  17
 HR   18 21 00 03 06 09 12 15 18 21 00 03 06 09 12 15 18 21 00 06 12
 X/N        79          44          63          43          68    46
 TMP  76 77 70 60 56 47 45 47 59 61 53 48 45 44 43 51 64 66 55 49 46
 DPT  60 61 61 55 49 45 43 42 42 40 41 41 41 42 41 42 42 43 43 44 44
 CLD  BK BK OV OV OV CL CL CL FW CL CL CL CL CL CL CL FW FW FW FW FW
 WDR  18 18 18 33 34 34 34 35 35 35 35 35 04 04 04 13 13 13 13 13 13
 WSP  15 15 13 12 10 08 06 05 06 05 03 03 03 03 03 05 05 05 03 03 03
 P06        31    93     5     0     0     0     0     0     0  2  2
 P12        33          95           1           0           1     4
 Q06         1     3     0     0     0     0     0     0     0  0  0
 Q12         1           3           0           0                  
 T06      18/ 3 35/ 1  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0
 T12                  37/ 1           0/ 0           0/ 0   
 CIG   6  6  6  4  4  8  8  8  8  8  8  8  8  8  8  8  8  8  8  8  8
 VIS   7  7  7  5  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7
 OBV   N  N  N BR  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N

 KMQY   GFS MOS GUIDANCE   10/14/2026  1200 UTC
 DT /OCT  14/OCT  15                /OCT  16                /OCT  17
 HR   18 21 00 03 06 09 12 15 18 21 00 03 06 09 12 15 18 21 00 06 12
 X/N        79          44          63          42          68    45
 TMP  76 77 70 62 56 48 46 48 59 61 52 47 45 43 42 51 63 66 55 48 45
 DPT  60 61 61 57 50 46 44 42 42 40 41 41 41 41 40 42 42 43 43 44 43
 CLD  BK BK BK OV OV CL CL CL FW CL CL CL CL CL CL CL FW FW FW FW FW
 WDR  18 18 18 33 34 34 34 35 35 35 35 35 04 04 04 13 13 13 13 13 13
 WSP  14 14 13 11 09 08 05 04 05 05 03 03 03 03 03 05 05 05 03 03 03
 P06        18    93     6     0     0     0     0     0     0  2  2
 P12        20          95           1           0           1     4
 Q06         0     3     0     0     0     0     0     0     0  0  0
 Q12         0           3           0           0                  
 T06      12/ 3 31/ 1  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0
 T12                  33/ 1           0/ 0           0/ 0   
 CIG   6  6  6  4  4  8  8  8  8  8  8  8  8  8  8  8  8  8  8  8  8
 VIS   7  7  7  5  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7
 OBV   N  N  N BR  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N

 KTHA   GFS MOS GUIDANCE   10/14/2026  1200 UTC
 DT /OCT  14/OCT  15                /OCT  16                /OCT  17
 HR   18 21 00 03 06 09 12 15 18 21 00 03 06 09 12 15 18 21 00 06 12
 X/N        76          43          61          41          66    44
 TMP  73 75 68 64 54 53 45 46 57 59 51 46 43 42 41 49 62 64 53 47 44
 DPT  59 60 60 60 52 46 43 41 41 40 41 41 41 40 39 42 42 43 43 44 42
 CLD  BK BK BK OV OV BK CL CL FW CL CL CL CL CL CL CL FW FW FW FW FW
 WDR  18 18 18 19 33 34 34 34 35 35 35 35 04 04 04 13 13 13 13 13 13
 WSP  12 12 09 09 10 08 06 04 04 05 03 03 03 03 03 05 05 05 03 03 03
 P06         9    93     9     0     0     0     0     0     0  2  2
 P12        11          95           1           0           1     4
 Q06         0     3     0     0     0     0     0     0     0  0  0
 Q12         0           3           0           0                  
 T06       5/ 3 18/ 1  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0
 T12                  20/ 1           0/ 0           0/ 0   
 CIG   6  6  5  5  3  4  8  8  8  8  8  8  8  8  8  8  8  8  8  8  8
 VIS   7  7  7  7  5  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7
 OBV   N  N  N  N BR  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N  N

 KCSV   GFS MOS GUIDANCE   10/14/2026  1200 UTC
 DT /OCT  14/OCT  15                /OCT  16                /OCT  17
 HR   18 21 00 03 06 09 12 15 18 21 00 03 06 09 12 15 18 21 00 06 12
 X/N        71          41          54          38          60    42
 TMP  69 70 64 59 56 47 42 42 46 53 46 42 40 39 38 45 56 58 49 44 42
 DPT  58 58 59 58 54 47 42 40 39 40 41 40 38 37 36 42 42 43 43 42 40
 CLD  BK BK BK BK OV OV OV OV BK CL CL CL CL CL CL CL FW FW FW FW FW
 WDR  18 18 18 18 33 33 34 34 35 35 35 35 04 04 04 13 13 13 13 13 13
 WSP  13 13 09 09 11 10 09 08 07 05 03 03 03 03 03 05 05 05 03 03 03
 P06         5    88    31     0     0     0     0     0     0  2  2
 P12         7          90           1           0           1     4
 Q06         0     3     0     0     0     0     0     0     0  0  0
 Q12         0           3           0           0                  
 T06       2/ 3 11/ 1  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0  0/ 0
 T12                  13/ 1           0/ 0           0/ 0   
 CIG   5  5  5  5  2  2  2  3  5  8  8  8  8  8  8  8  8  8  8  8  8
 VIS   7  7  7  7  3  2  2  5  7  7  7  7  7  7  7  7  7  7  7  7  7
 OBV   N  N  N  N BR FG FG BR  N  N  N  N  N  N  N  N  N  N  N  N  N
```

## hrrr\_12z\_point\_hourly.csv

[Open the file](inputs/hrrr_12z_point_hourly.csv) · CSV table, 26 KB

| station | init\_utc | valid\_utc | fhr | t2m\_f | td2m\_f | wdir10\_deg | wspd10\_kt | gust\_kt | wdir\_500agl | wspd\_500agl | wdir\_1000agl | wspd\_1000agl | wdir\_1500agl | wspd\_1500agl | wdir\_2000agl |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KPOF | 2026-10-14 12:00 | 2026-10-14 12:00 | 0 | 62.4 | 59.9 | 177 | 11 | 14 | 186 | 23 | 193 | 30 | 198 | 35 | 200 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 13:00 | 1 | 62.8 | 59.9 | 179 | 11 | 14 | 187 | 23 | 193 | 30 | 198 | 34 | 200 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 14:00 | 2 | 65.0 | 59.7 | 176 | 12 | 16 | 187 | 23 | 194 | 29 | 198 | 33 | 200 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 15:00 | 3 | 67.5 | 60.2 | 185 | 13 | 18 | 192 | 23 | 198 | 29 | 202 | 32 | 204 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 16:00 | 4 | 70.2 | 60.0 | 185 | 16 | 25 | 197 | 23 | 202 | 28 | 206 | 31 | 208 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 17:00 | 5 | 65.6 | 58.7 | 326 | 14 | 23 | 326 | 17 | 326 | 19 | 326 | 20 | 326 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 18:00 | 6 | 61.0 | 55.7 | 329 | 13 | 22 | 333 | 18 | 336 | 21 | 338 | 23 | 339 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 19:00 | 7 | 58.7 | 52.9 | 329 | 12 | 21 | 338 | 17 | 341 | 20 | 344 | 22 | 345 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 20:00 | 8 | 57.2 | 50.9 | 332 | 12 | 16 | 339 | 17 | 343 | 20 | 345 | 22 | 346 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 21:00 | 9 | 55.8 | 49.1 | 337 | 11 | 15 | 341 | 16 | 344 | 19 | 346 | 21 | 347 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 22:00 | 10 | 54.2 | 47.7 | 340 | 10 | 14 | 342 | 15 | 345 | 18 | 347 | 20 | 348 |
| KPOF | 2026-10-14 12:00 | 2026-10-14 23:00 | 11 | 53.5 | 46.6 | 339 | 10 | 13 | 343 | 14 | 346 | 17 | 348 | 19 | 349 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 00:00 | 12 | 51.9 | 45.1 | 340 | 9 | 12 | 344 | 13 | 347 | 16 | 349 | 18 | 350 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 01:00 | 13 | 49.5 | 44.7 | 339 | 8 | 11 | 345 | 12 | 348 | 15 | 349 | 17 | 350 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 02:00 | 14 | 48.1 | 44.1 | 341 | 7 | 10 | 346 | 11 | 348 | 14 | 350 | 16 | 351 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 03:00 | 15 | 46.1 | 43.3 | 343 | 7 | 9 | 347 | 11 | 349 | 13 | 350 | 15 | 351 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 04:00 | 16 | 44.8 | 43.1 | 341 | 6 | 8 | 348 | 10 | 350 | 13 | 351 | 15 | 351 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 05:00 | 17 | 44.8 | 42.7 | 349 | 6 | 8 | 348 | 10 | 350 | 13 | 351 | 14 | 352 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 06:00 | 18 | 44.6 | 42.5 | 346 | 5 | 7 | 349 | 10 | 350 | 12 | 352 | 14 | 352 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 07:00 | 19 | 44.7 | 42.4 | 348 | 5 | 8 | 349 | 10 | 351 | 12 | 352 | 14 | 353 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 08:00 | 20 | 44.1 | 41.7 | 345 | 6 | 9 | 349 | 10 | 351 | 12 | 352 | 14 | 353 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 09:00 | 21 | 44.2 | 41.5 | 346 | 7 | 10 | 350 | 10 | 352 | 13 | 353 | 14 | 354 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 10:00 | 22 | 43.5 | 41.3 | 346 | 8 | 11 | 350 | 11 | 352 | 13 | 353 | 14 | 354 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 11:00 | 23 | 44.0 | 41.5 | 350 | 8 | 11 | 351 | 11 | 353 | 13 | 354 | 14 | 354 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 12:00 | 24 | 43.5 | 41.3 | 348 | 8 | 11 | 351 | 11 | 353 | 12 | 354 | 13 | 355 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 13:00 | 25 | 43.4 | 41.2 | 352 | 8 | 11 | 351 | 11 | 353 | 12 | 354 | 13 | 355 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 14:00 | 26 | 44.4 | 41.2 | 346 | 8 | 11 | 352 | 11 | 353 | 12 | 354 | 13 | 355 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 15:00 | 27 | 48.4 | 41.2 | 352 | 8 | 11 | 352 | 11 | 353 | 12 | 354 | 13 | 355 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 16:00 | 28 | 51.9 | 41.0 | 347 | 8 | 11 | 352 | 11 | 354 | 12 | 354 | 13 | 355 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 17:00 | 29 | 56.2 | 41.1 | 352 | 8 | 11 | 352 | 11 | 354 | 12 | 354 | 13 | 355 |
| KPOF | 2026-10-14 12:00 | 2026-10-15 18:00 | 30 | 59.7 | 41.2 | 346 | 8 | 11 | 352 | 11 | 354 | 12 | 354 | 13 | 355 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 12:00 | 0 | 62.5 | 60.0 | 176 | 10 | 14 | 186 | 23 | 193 | 30 | 198 | 35 | 200 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 13:00 | 1 | 63.2 | 59.8 | 172 | 11 | 14 | 187 | 23 | 193 | 30 | 198 | 34 | 200 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 14:00 | 2 | 64.9 | 59.8 | 173 | 12 | 16 | 187 | 23 | 193 | 29 | 198 | 33 | 200 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 15:00 | 3 | 67.4 | 59.8 | 175 | 13 | 18 | 188 | 23 | 194 | 28 | 199 | 32 | 201 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 16:00 | 4 | 70.4 | 60.0 | 179 | 15 | 24 | 193 | 23 | 199 | 28 | 203 | 31 | 205 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 17:00 | 5 | 73.7 | 60.2 | 187 | 16 | 25 | 198 | 24 | 203 | 29 | 207 | 32 | 209 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 18:00 | 6 | 63.6 | 58.3 | 324 | 13 | 23 | 327 | 17 | 327 | 19 | 328 | 20 | 328 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 19:00 | 7 | 60.5 | 55.2 | 325 | 13 | 22 | 334 | 18 | 338 | 21 | 340 | 23 | 341 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 20:00 | 8 | 58.2 | 52.6 | 333 | 12 | 21 | 338 | 17 | 342 | 20 | 344 | 22 | 346 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 21:00 | 9 | 57.2 | 50.7 | 336 | 12 | 15 | 340 | 17 | 343 | 20 | 345 | 22 | 346 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 22:00 | 10 | 55.5 | 49.0 | 337 | 11 | 15 | 341 | 16 | 344 | 19 | 346 | 21 | 347 |
| KCGI | 2026-10-14 12:00 | 2026-10-14 23:00 | 11 | 54.4 | 47.3 | 340 | 10 | 14 | 342 | 15 | 345 | 18 | 347 | 20 | 348 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 00:00 | 12 | 51.9 | 46.5 | 336 | 10 | 13 | 343 | 14 | 346 | 17 | 348 | 19 | 349 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 01:00 | 13 | 49.8 | 45.3 | 341 | 9 | 12 | 344 | 13 | 347 | 16 | 349 | 18 | 350 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 02:00 | 14 | 48.2 | 44.5 | 343 | 8 | 11 | 345 | 12 | 348 | 15 | 349 | 17 | 350 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 03:00 | 15 | 46.8 | 43.9 | 343 | 7 | 10 | 346 | 11 | 348 | 14 | 350 | 15 | 351 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 04:00 | 16 | 45.8 | 43.5 | 342 | 6 | 9 | 347 | 11 | 349 | 13 | 350 | 15 | 351 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 05:00 | 17 | 45.5 | 42.8 | 344 | 6 | 8 | 348 | 10 | 350 | 13 | 351 | 15 | 352 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 06:00 | 18 | 44.9 | 42.8 | 344 | 5 | 8 | 348 | 10 | 350 | 13 | 351 | 14 | 352 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 07:00 | 19 | 44.3 | 42.5 | 344 | 5 | 7 | 349 | 10 | 351 | 12 | 352 | 14 | 352 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 08:00 | 20 | 44.1 | 41.8 | 343 | 6 | 8 | 349 | 10 | 351 | 12 | 352 | 14 | 353 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 09:00 | 21 | 44.1 | 41.7 | 344 | 6 | 9 | 350 | 10 | 351 | 12 | 353 | 14 | 353 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 10:00 | 22 | 43.8 | 41.9 | 350 | 7 | 10 | 350 | 10 | 352 | 13 | 353 | 14 | 354 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 11:00 | 23 | 43.7 | 41.6 | 349 | 8 | 11 | 350 | 11 | 352 | 13 | 353 | 14 | 354 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 12:00 | 24 | 43.9 | 41.7 | 345 | 8 | 11 | 351 | 11 | 353 | 13 | 354 | 14 | 354 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 13:00 | 25 | 43.8 | 41.4 | 351 | 8 | 11 | 351 | 11 | 353 | 12 | 354 | 13 | 355 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 14:00 | 26 | 44.9 | 41.6 | 346 | 8 | 11 | 351 | 11 | 353 | 12 | 354 | 13 | 355 |
| KCGI | 2026-10-14 12:00 | 2026-10-15 15:00 | 27 | 48.3 | 41.5 | 349 | 8 | 11 | 352 | 11 | 353 | 12 | 354 | 13 | 355 |

… (158 more rows and more columns in the original file)

## obs\_metar\_pirep\_141600Z.txt

[Open the file](inputs/obs_metar_pirep_141600Z.txt) · text, 18 KB

```
HARPETH AIR FREIGHT - METEOROLOGY / OBS PULL
GENERATED 14 OCT 2026 1602Z   WINDOW 05Z-16Z   SORT: STATION, NEWEST FIRST

STATION LIST
ID    NAME                 LAT     LON     ELEV FT
KJLN  JOPLIN MO            37.15  -94.50     981
KSGF  SPRINGFIELD MO       37.24  -93.39    1268
KUNO  WEST PLAINS MO       36.88  -91.90    1228
KVIH  ROLLA/VICHY MO       38.13  -91.77    1148
KSTL  ST LOUIS MO          38.75  -90.37     618
KFAM  FARMINGTON MO        37.76  -90.43     946
KPOF  POPLAR BLUFF MO      36.77  -90.32     331
KJBR  JONESBORO AR         35.83  -90.65     262
KCGI  CAPE GIRARDEAU MO    37.23  -89.57     342
KMDH  CARBONDALE IL        37.78  -89.25     411
KPAH  PADUCAH KY           37.06  -88.77     410
KMEM  MEMPHIS TN           35.04  -89.98     341
KMKL  JACKSON TN           35.60  -88.92     434
KEVV  EVANSVILLE IN        38.04  -87.53     418
KHOP  FORT CAMPBELL KY     36.67  -87.50     573
KBWG  BOWLING GREEN KY     36.96  -86.42     547
KCKV  CLARKSVILLE TN       36.62  -87.42     550
KBNA  NASHVILLE TN         36.12  -86.68     599
KMQY  SMYRNA TN            36.01  -86.52     543
KTHA  TULLAHOMA TN         35.38  -86.25    1084
KCSV  CROSSVILLE TN        35.95  -85.08    1881

METAR / SPECI

-- UPSTREAM --
METAR KJLN 141553Z 35005KT 10SM CLR 13/06 A2999 RMK AO2 SLP153 T01290056
METAR KJLN 141453Z 34008KT 10SM CLR 11/06 A2997 RMK AO2 SLP149 T01150059 52012
METAR KJLN 141353Z 35010KT 10SM CLR 11/06 A2996 RMK AO2 SLP143 T01070063
METAR KJLN 141253Z 34009KT 10SM CLR 10/07 A2995 RMK AO2 SLP141 T01000070
METAR KJLN 141153Z 34011KT 10SM SCT026 11/08 A2994 RMK AO2 SLP138 60020 T01150075 10151 20113 52009
METAR KJLN 141053Z 34011KT 10SM BKN020 12/08 A2993 RMK AO2 SLP134 T01200082
METAR KJLN 140953Z 34012KT 9SM OVC012 12/09 A2992 RMK AO2 RAE59 SLP131 P0000 T01190090
METAR KJLN 140853Z 33012KT 6SM BR OVC006 12/10 A2992 RMK AO2 SLP129 P0002 60020 T01160101 52014
METAR KJLN 140753Z 33013G22KT 3SM -RA BR OVC005 13/11 A2991 RMK AO2 SLP126 P0006 T01260114
METAR KJLN 140653Z 33013G23KT 2SM -RA BR OVC006 14/13 A2989 RMK AO2 SLP121 P0012 T01440127
METAR KJLN 140553Z 32013G22KT 3SM SHRA OVC012 15/15 A2988 RMK AO2 PK WND 19029/32 WSHFT 0535 RAB23 SLP115 P0006 60005 T01510148 10188 20148 57010
SPECI KJLN 140540Z 30014G23KT 3SM SHRA BR SCT012 OVC021 15/15 A2987 RMK AO2 P0002 T01460145

METAR KSGF 141553Z 34008KT 10SM CLR 13/06 A2995 RMK AO2 SLP141 T01300061
METAR KSGF 141453Z 34010KT 10SM CLR 12/06 A2994 RMK AO2 SLP136 T01200064 52011
METAR KSGF 141353Z 34010KT 10SM SCT024 11/07 A2993 RMK AO2 SLP132 T01110071
METAR KSGF 141253Z 34010KT 10SM BKN015 11/08 A2991 RMK AO2 SLP127 T01140076
METAR KSGF 141153Z 34010KT 9SM OVC008 11/09 A2990 RMK AO2 RAE03 SLP124 P0000 60025 T01060087 10157 20104 52009
METAR KSGF 141053Z 33011KT 2SM BR OVC004 11/10 A2990 RMK AO2 SLP122 P0002 T01070097
METAR KSGF 140953Z 33013G22KT 1 1/2SM -RA BR OVC002 12/11 A2989 RMK AO2 SLP120 P0006 T01170109
METAR KSGF 140853Z 32014G22KT 2SM -RA BR OVC004 14/13 A2988 RMK AO2 SLP115 P0012 60017 T01370127 55006
METAR KSGF 140753Z 32014G24KT 3SM SHRA OVC010 14/14 A2987 RMK AO2 PK WND 19029/36 WSHFT 0739 FROPA RAB27 SLP111 P0005 T01430142
SPECI KSGF 140743Z 31014G23KT 2 1/2SM SHRA BR SCT011 OVC020 14/14 A2986 RMK AO2 P0002 T01440143
METAR KSGF 140653Z 18010KT 10SM SCT015 BKN029 OVC075 15/15 A2988 RMK AO2 SLP116 T01540149
METAR KSGF 140553Z 18010KT 10SM FEW050 SCT120 16/15 A2989 RMK AO2 SLP120 T01570150 10182 20157 57012

METAR KUNO 141553Z AUTO 33011KT 10SM OVC010 11/09 A2991 RMK AO2 SLP127 P0000 T01070086
METAR KUNO 141453Z AUTO 33013KT 2SM BR OVC004 11/09 A2989 RMK AO2 RAE50 SLP120 P0001 60018 T01080095 52015
METAR KUNO 141353Z AUTO 33013G23KT 1 1/2SM -RA BR OVC004 12/11 A2988 RMK AO2 SLP116 P0005 T01160109
METAR KUNO 141253Z AUTO 33013G24KT 2SM -RA BR OVC004 13/12 A2986 RMK AO2 SLP109 P0011 T01340122
METAR KUNO 141153Z AUTO 33015G25KT 3SM SHRA OVC007 14/14 A2985 RMK AO2 WSHFT 1126 RAB14 SLP105 P0008 60007 T01430142 10158 20141 56016
METAR KUNO 141053Z AUTO 18011KT 10SM SCT014 BKN029 OVC075 15/14 A2985 RMK AO2 SLP106 T01540145
METAR KUNO 140953Z AUTO 18010KT 10SM SCT015 BKN029 OVC075 15/15 A2987 RMK AO2 SLP114 T01520146
METAR KUNO 140853Z AUTO 18011KT 10SM FEW050 SCT120 15/15 A2990 RMK AO2 SLP122 T01540147 57016
METAR KUNO 140753Z AUTO 18011KT 10SM SCT045 BKN110 16/15 A2991 RMK AO2 SLP127 T01570152
METAR KUNO 140653Z AUTO 18011KT 10SM SCT045 BKN110 16/15 A2993 RMK AO2 SLP133 T01590152
METAR KUNO 140553Z AUTO 17010KT 10SM SCT045 BKN110 16/15 A2994 RMK AO2 SLP137 T01570150 10186 20157 57008

METAR KVIH 141553Z AUTO 34009KT 10SM SCT024 11/07 A2990 RMK AO2 SLP125 T01110071
METAR KVIH 141453Z AUTO 33012KT 10SM BKN016 12/08 A2989 RMK AO2 SLP120 60002 T01190078 52015
METAR KVIH 141353Z AUTO 33011KT 9SM OVC010 11/09 A2987 RMK AO2 RAE05 SLP113 P0000 T01080087
METAR KVIH 141253Z AUTO 33012KT 2SM BR OVC004 11/10 A2986 RMK AO2 SLP109 P0002 T01100099
METAR KVIH 141153Z AUTO 33014G21KT 3SM -RA BR OVC005 12/11 A2985 RMK AO2 SLP106 P0006 60023 T01210112 10159 20121 53002
METAR KVIH 141053Z AUTO 33012G24KT 2SM -RA BR OVC005 14/13 A2984 RMK AO2 SLP102 P0012 T01370129
METAR KVIH 140953Z AUTO 32015G22KT 3SM SHRA OVC011 14/14 A2982 RMK AO2 PK WND 19029/38 WSHFT 0941 RAB29 SLP097 P0004 T01420141
SPECI KVIH 140946Z AUTO 31014G22KT 3SM SHRA BR SCT011 OVC020 14/14 A2983 RMK AO2 P0002 T01420142
METAR KVIH 140853Z AUTO 19011KT 10SM SCT015 BKN031 OVC075 16/15 A2985 RMK AO2 SLP105 T01550151 57016
METAR KVIH 140753Z AUTO 17011KT 10SM FEW050 SCT120 16/15 A2987 RMK AO2 SLP112 T01590150
METAR KVIH 140653Z AUTO 18010KT 10SM FEW050 SCT120 16/15 A2988 RMK AO2 SLP116 T01610153
METAR KVIH 140553Z AUTO 18011KT 10SM SCT045 BKN110 16/15 A2989 RMK AO2 SLP121 T01610154 10188 20159 57010

METAR KSTL 141553Z 34012KT 10SM OVC014 13/10 A2985 RMK AO2 RAE11 SLP108 P0000 T01300098
METAR KSTL 141453Z 34011KT 6SM BR OVC010 13/11 A2984 RMK AO2 SLP104 P0003 60023 T01290107 52017
METAR KSTL 141353Z 32012G21KT 4SM -RA BR OVC010 14/12 A2982 RMK AO2 SLP098 P0007 T01420119
METAR KSTL 141253Z 32013G23KT 4SM -RA BR OVC010 16/14 A2980 RMK AO2 SLP092 P0013 T01560136
METAR KSTL 141153Z 31014G25KT 3SM SHRA OVC019 15/15 A2979 RMK AO2 PK WND 19028/44 WSHFT 1147 FROPA RAB35 SLP086 P0002 60002 T01510146 10170 20148 57021
METAR KSTL 141053Z 18010KT 10SM SCT015 BKN035 OVC075 16/15 A2981 RMK AO2 SLP092 T01610155
METAR KSTL 140953Z 17009KT 10SM BKN006 16/15 A2983 RMK AO2 SLP101 T01610154
METAR KSTL 140853Z 18011KT 10SM FEW050 SCT120 16/16 A2985 RMK AO2 SLP107 T01620157 57016
METAR KSTL 140753Z 17010KT 10SM SCT045 BKN110 17/16 A2987 RMK AO2 SLP114 T01660159
METAR KSTL 140653Z 18010KT 10SM SCT045 BKN110 17/16 A2989 RMK AO2 SLP120 T01690158
METAR KSTL 140553Z 17012KT 10SM SCT045 BKN110 17/16 A2989 RMK AO2 SLP122 T01700161 10206 20170 57009

METAR KFAM 141553Z AUTO 34012G21KT 2SM BR OVC007 12/11 A2986 RMK AO2 SLP110 P0004 T01230106
METAR KFAM 141453Z AUTO 33014G22KT 2SM -RA BR OVC006 14/12 A2984 RMK AO2 SLP103 P0008 60021 T01380120 53002
METAR KFAM 141353Z AUTO 33015G24KT 4SM -RA BR OVC007 15/14 A2982 RMK AO2 PK WND 19032/00 WSHFT 1303 RAB1251 SLP096 P0012 T01530137
METAR KFAM 141253Z AUTO 18011KT 4SM -SHRA SCT014 BKN032 OVC075 15/15 A2981 RMK AO2 SLP093 P0000 T01550149
METAR KFAM 141153Z AUTO 18010KT 6SM BR SCT014 BKN032 OVC075 15/15 A2983 RMK AO2 SLP100 T01530148 10162 20153 57021
METAR KFAM 141053Z AUTO 17011KT 10SM BKN007 16/15 A2985 RMK AO2 SLP107 T01570151
METAR KFAM 140953Z AUTO 18012KT 10SM BKN007 16/15 A2987 RMK AO2 SLP115 T01590153
METAR KFAM 140853Z AUTO 18011KT 10SM SCT045 BKN110 16/15 A2989 RMK AO2 SLP122 T01600152 57013
METAR KFAM 140753Z AUTO 17011KT 10SM SCT045 BKN110 16/15 A2991 RMK AO2 SLP126 T01630153
METAR KFAM 140653Z AUTO 17011KT 10SM SCT045 BKN110 16/15 A2993 RMK AO2 SLP133 T01630154
METAR KFAM 140553Z AUTO 17011KT 10SM SCT045 BKN110 16/16 A2993 RMK AO2 SLP134 T01620156 10197 20162 57007

METAR KPOF 141553Z AUTO 33013G24KT 5SM -RA BR OVC013 17/14 A2984 RMK AO2 SLP106 P0013 T01720141
METAR KPOF 141453Z AUTO 31014G25KT 3SM SHRA OVC022 19/16 A2983 RMK AO2 WSHFT 1451 RAB39 SLP100 P0002 60002 T01860160 57016
METAR KPOF 141353Z AUTO 18012KT 10SM SCT014 BKN036 OVC075 18/15 A2984 RMK AO2 SLP105 T01810153
METAR KPOF 141253Z AUTO 18012KT 10SM BKN010 17/15 A2986 RMK AO2 SLP110 T01730154
METAR KPOF 141153Z AUTO 17010KT 6SM BR BKN008 17/16 A2987 RMK AO2 SLP115 T01670157 10178 20167 57020
METAR KPOF 141053Z AUTO 17010KT 10SM BKN007 17/16 A2989 RMK AO2 SLP122 T01690155
METAR KPOF 140953Z AUTO 18010KT 10SM BKN007 17/16 A2991 RMK AO2 SLP129 T01700159
METAR KPOF 140853Z AUTO 18011KT 10SM SCT045 BKN110 17/16 A2993 RMK AO2 SLP134 T01690159 57013
METAR KPOF 140753Z AUTO 17010KT 10SM SCT045 BKN110 17/16 A2995 RMK AO2 SLP141 T01700161
METAR KPOF 140653Z AUTO 18010KT 10SM SCT045 BKN110 18/16 A2996 RMK AO2 SLP144 T01760163
METAR KPOF 140553Z AUTO 18010KT 10SM SCT045 BKN110 18/16 A2997 RMK AO2 SLP148 T01790164 10215 20178 57004

METAR KJBR 141553Z AUTO 33014G23KT 3SM SHRA OVC020 20/16 A2985 RMK AO2 PK WND 19029/33 WSHFT 1536 RAB24 TSB38E51 SLP110 P0005 T02010157
SPECI KJBR 141539Z AUTO 30014G25KT 2 1/2SM -TSRA BR SCT014 OVC025CB 20/16 A2985 RMK AO2 P0002 T01970161
METAR KJBR 141453Z AUTO 19013KT 10SM SCT017 BKN036 OVC075 20/16 A2986 RMK AO2 SLP111 T01960156 57015
METAR KJBR 141353Z AUTO 18012KT 10SM BKN015 18/16 A2987 RMK AO2 SLP115 T01830157
METAR KJBR 141253Z AUTO 18010KT 10SM BKN009 17/16 A2989 RMK AO2 SLP121 T01720157
METAR KJBR 141153Z AUTO 17011KT 6SM BR BKN007 17/16 A2991 RMK AO2 SLP127 T01680156 10180 20168 57018
METAR KJBR 141053Z AUTO 17010KT 10SM BKN007 17/16 A2993 RMK AO2 SLP134 T01670157
METAR KJBR 140953Z AUTO 18011KT 10SM BKN007 17/16 A2994 RMK AO2 SLP138 T01690159
METAR KJBR 140853Z AUTO 17011KT 10SM SCT045 BKN110 17/16 A2996 RMK AO2 SLP144 T01700160 57013
METAR KJBR 140753Z AUTO 18010KT 10SM SCT045 BKN110 18/16 A2997 RMK AO2 SLP150 T01760160
METAR KJBR 140653Z AUTO 18009KT 10SM SCT045 BKN110 18/16 A2998 RMK AO2 SLP153 T01770163
METAR KJBR 140553Z AUTO 17010KT 10SM SCT045 BKN110 18/16 A2999 RMK AO2 SLP157 T01790163 10216 20179 57005

METAR KCGI 141553Z 32014G23KT 3SM SHRA OVC021 20/16 A2982 RMK AO2 PK WND 19030/39 WSHFT 1542 LTG DSNT SW RAB30 SLP098 P0004 T01990156
SPECI KCGI 141545Z 30014G24KT 3SM SHRA BR SCT014 OVC024 20/16 A2981 RMK AO2 P0002 T01990159
METAR KCGI 141453Z 18013KT 10SM SCT016 BKN037 OVC075 20/16 A2982 RMK AO2 SLP098 T01990155 57017
METAR KCGI 141353Z 18013KT 10SM BKN014 18/16 A2984 RMK AO2 SLP104 T01830155
METAR KCGI 141253Z 17011KT 10SM BKN010 17/15 A2986 RMK AO2 SLP111 T01710155
METAR KCGI 141153Z 17011KT 6SM BR BKN007 17/16 A2987 RMK AO2 SLP116 T01680155 10179 20168 57017
METAR KCGI 141053Z 18011KT 10SM BKN007 17/16 A2989 RMK AO2 SLP122 T01670158
METAR KCGI 140953Z 18010KT 10SM BKN007 17/16 A2991 RMK AO2 SLP128 T01690159
METAR KCGI 140853Z 17009KT 10SM SCT045 BKN110 17/16 A2992 RMK AO2 SLP133 T01700159 57012

METAR KMDH 141553Z AUTO 33014G23KT 3SM SHRA OVC017 20/15 A2981 RMK AO2 PK WND 19032/31 WSHFT 1534 RAB22 SLP093 P0006 T02030155
SPECI KMDH 141539Z AUTO 31013G23KT 2 1/2SM SHRA BR SCT014 OVC024 20/16 A2980 RMK AO2 P0002 T01950159
METAR KMDH 141453Z AUTO 19014KT 10SM SCT016 BKN035 OVC075 19/16 A2981 RMK AO2 SLP093 T01940156 57017
METAR KMDH 141353Z AUTO 19011KT 10SM BKN013 18/16 A2982 RMK AO2 SLP099 T01790156
METAR KMDH 141253Z AUTO 17010KT 10SM BKN010 17/16 A2984 RMK AO2 SLP105 T01700155
METAR KMDH 141153Z AUTO 17009KT 6SM BR BKN007 16/15 A2985 RMK AO2 SLP109 T01650155 10178 20165 57019
METAR KMDH 141053Z AUTO 18011KT 10SM BKN006 17/16 A2988 RMK AO2 SLP117 T01660156
METAR KMDH 140953Z AUTO 17011KT 10SM BKN007 17/16 A2989 RMK AO2 SLP122 T01670157
METAR KMDH 140853Z AUTO 18011KT 10SM SCT045 BKN110 17/16 A2991 RMK AO2 SLP127 T01730159 57013

METAR KPAH 141553Z 18015G25KT 10SM BKN025 21/15 A2985 RMK AO2 SLP106 T02110154
METAR KPAH 141453Z 18012KT 10SM BKN020 20/16 A2985 RMK AO2 SLP108 T01950156 57015
METAR KPAH 141353Z 17011KT 10SM BKN013 18/15 A2987 RMK AO2 SLP113 T01820154
METAR KPAH 141253Z 17012KT 10SM BKN010 17/16 A2988 RMK AO2 SLP118 T01740157
METAR KPAH 141153Z 18009KT 6SM BR BKN008 17/16 A2990 RMK AO2 SLP124 T01670157 10179 20167 57015
METAR KPAH 141053Z 18010KT 10SM BKN007 17/16 A2991 RMK AO2 SLP130 T01690158

METAR KMEM 141553Z 18015G24KT 10SM BKN025 21/15 A2990 RMK AO2 SLP125 T02100154
METAR KMEM 141453Z 17014KT 10SM BKN020 20/16 A2991 RMK AO2 SLP129 T01950155 57013
METAR KMEM 141353Z 18012KT 10SM BKN014 18/16 A2992 RMK AO2 SLP132 T01820155
METAR KMEM 141253Z 18011KT 10SM BKN009 17/16 A2994 RMK AO2 SLP137 T01710157
METAR KMEM 141153Z 17011KT 6SM BR BKN007 17/16 A2995 RMK AO2 SLP142 T01680156 10179 20167 57016
METAR KMEM 141053Z 17010KT 10SM BKN007 17/16 A2996 RMK AO2 SLP146 T01660158

METAR KMKL 141553Z AUTO 18014G23KT 10SM BKN025 21/16 A2990 RMK AO2 SLP125 T02130156
METAR KMKL 141453Z AUTO 18013KT 10SM BKN019 20/16 A2991 RMK AO2 SLP129 T01950155 57012
METAR KMKL 141353Z AUTO 17011KT 10SM BKN013 18/15 A2992 RMK AO2 SLP131 T01840155
METAR KMKL 141253Z AUTO 17010KT 10SM BKN010 17/15 A2993 RMK AO2 SLP135 T01710155
METAR KMKL 141153Z AUTO 17010KT 6SM BR BKN006 17/15 A2995 RMK AO2 SLP141 T01680154 10178 20166 57014
METAR KMKL 141053Z AUTO 18011KT 10SM BKN006 17/16 A2996 RMK AO2 SLP144 T01670155

METAR KEVV 141553Z 17014G26KT 10SM BKN026 21/16 A2983 RMK AO2 SLP102 T02120156
METAR KEVV 141453Z 18014KT 10SM BKN020 20/16 A2984 RMK AO2 SLP106 T01980156 57012
METAR KEVV 141353Z 18011KT 10SM BKN014 19/15 A2985 RMK AO2 SLP109 T01870155
METAR KEVV 141253Z 17010KT 10SM BKN010 17/16 A2987 RMK AO2 SLP114 T01740157
METAR KEVV 141153Z 17010KT 6SM BR BKN008 17/16 A2988 RMK AO2 SLP119 T01720157 10181 20170 57015
METAR KEVV 141053Z 17010KT 10SM BKN007 17/16 A2990 RMK AO2 SLP124 T01680159

METAR KHOP 141555Z 18013G25KT 10SM BKN025 21/16 A2989 RMK AO2A SLP121 T02110156
METAR KHOP 141455Z 17014KT 10SM BKN020 20/16 A2990 RMK AO2A SLP123 T01950156 57011
METAR KHOP 141355Z 17011KT 10SM BKN013 18/15 A2991 RMK AO2A SLP128 T01840153
METAR KHOP 141255Z 18010KT 10SM BKN008 17/15 A2992 RMK AO2A SLP131 T01700155
METAR KHOP 141155Z 18010KT 6SM BR BKN007 17/15 A2993 RMK AO2A SLP134 T01680153 10177 20165 57014
METAR KHOP 141055Z 18011KT 10SM BKN007 17/15 A2995 RMK AO2A SLP140 T01660155

METAR KBWG 141553Z AUTO 17015G23KT 10SM BKN026 21/15 A2990 RMK AO2 SLP123 T02120154
METAR KBWG 141453Z AUTO 17014KT 10SM BKN020 20/15 A2991 RMK AO2 SLP127 T01980155 57008
METAR KBWG 141353Z AUTO 18012KT 10SM BKN013 18/15 A2991 RMK AO2 SLP128 T01840155
METAR KBWG 141253Z AUTO 18010KT 10SM BKN009 17/16 A2992 RMK AO2 SLP132 T01750155
METAR KBWG 141153Z AUTO 18010KT 6SM BR BKN007 17/16 A2993 RMK AO2 SLP135 T01660157 10178 20166 57013
METAR KBWG 141053Z AUTO 17011KT 10SM BKN007 17/16 A2995 RMK AO2 SLP140 T01660155

-- TAF SITES --
METAR KCKV 141553Z AUTO 17016G26KT 10SM BKN025 21/15 A2990 RMK AO2 SLP123 T02090154
METAR KCKV 141453Z AUTO 17013KT 10SM BKN019 20/15 A2990 RMK AO2 SLP124 T01980154 57011
METAR KCKV 141353Z AUTO 17011KT 10SM BKN013 18/15 A2991 RMK AO2 SLP127 T01790154
METAR KCKV 141253Z AUTO 18011KT 10SM BKN010 17/15 A2992 RMK AO2 SLP131 T01690153
METAR KCKV 141153Z AUTO 17011KT 6SM BR BKN006 17/16 A2993 RMK AO2 SLP135 T01670157 10178 20166 57015
METAR KCKV 141053Z AUTO 18012KT 10SM BKN007 17/16 A2995 RMK AO2 SLP141 T01660156
METAR KCKV 140953Z AUTO 18011KT 10SM BKN007 17/16 A2996 RMK AO2 SLP145 T01660156
METAR KCKV 140853Z AUTO 18010KT 10SM CLR 17/16 A2997 RMK AO2 SLP150 T01720159 57008

METAR KBNA 141553Z 18016G25KT 10SM BKN025 21/15 A2992 RMK AO2 SLP133 T02110155
METAR KBNA 141453Z 17014KT 10SM BKN019 20/15 A2993 RMK AO2 SLP136 T01970153 57008
METAR KBNA 141353Z 17012KT 10SM BKN014 18/15 A2994 RMK AO2 SLP137 T01800153
METAR KBNA 141253Z 17011KT 10SM BKN009 17/15 A2994 RMK AO2 SLP140 T01720153
METAR KBNA 141153Z 17011KT 6SM BR BKN007 16/15 A2996 RMK AO2 SLP144 T01630154 10177 20163 57012
METAR KBNA 141053Z 17012KT 10SM BKN007 17/15 A2997 RMK AO2 SLP147 T01680155
METAR KBNA 140953Z 18012KT 10SM BKN006 17/16 A2999 RMK AO2 SLP153 T01690158
METAR KBNA 140853Z 17012KT 10SM SCT250 17/16 A3000 RMK AO2 SLP157 T01690157 57007

METAR KMQY 141556Z 18014G26KT 10SM BKN025 21/16 A2993 RMK AO2 SLP136 T02120156
METAR KMQY 141456Z 18012KT 10SM BKN020 20/15 A2994 RMK AO2 SLP137 T01960153 57009
METAR KMQY 141356Z 18011KT 10SM BKN014 18/15 A2994 RMK AO2 SLP138 T01800153
METAR KMQY 141256Z 18011KT 10SM BKN010 17/16 A2995 RMK AO2 SLP143 T01710156
METAR KMQY 141156Z 18011KT 6SM BR BKN007 17/15 A2996 RMK AO2 SLP146 T01660154 10178 20166 57012
METAR KMQY 141056Z 17010KT 10SM BKN007 17/16 A2997 RMK AO2 SLP149 T01660156
METAR KMQY 140956Z 18011KT 10SM BKN008 17/16 A2999 RMK AO2 SLP154 T01710157
METAR KMQY 140856Z 17009KT 10SM SCT250 17/16 A3000 RMK AO2 SLP157 T01700160 57008

METAR KTHA 141555Z AUTO 18011G22KT 10SM BKN023 20/15 A2996 RMK AO2
METAR KTHA 141455Z AUTO 17010KT 10SM BKN015 18/15 A2996 RMK AO2
METAR KTHA 141355Z AUTO 18009KT 10SM BKN011 17/15 A2997 RMK AO2
METAR KTHA 141255Z AUTO 17009KT 6SM BR BKN006 15/15 A2998 RMK AO2
METAR KTHA 141155Z AUTO 18008KT 6SM BR BKN006 16/15 A2999 RMK AO2
METAR KTHA 141055Z AUTO 17009KT 10SM BKN005 16/15 A3000 RMK AO2
METAR KTHA 140955Z AUTO 18009KT 10SM BKN006 16/15 A3001 RMK AO2
METAR KTHA 140855Z AUTO 17009KT 10SM CLR 16/15 A3002 RMK AO2

METAR KCSV 141553Z AUTO 17014G23KT 10SM BKN016 17/14 A2996 RMK AO2 SLP142 T01710142
METAR KCSV 141453Z AUTO 18010KT 10SM BKN010 16/14 A2996 RMK AO2 SLP143 T01600141 57007
METAR KCSV 141353Z AUTO 18010KT 10SM BKN006 15/14 A2997 RMK AO2 SLP144 T01470141
METAR KCSV 141253Z AUTO 17009KT 6SM BR BKN006 15/14 A2997 RMK AO2 SLP146 T01470140
METAR KCSV 141153Z AUTO 17008KT 6SM BR BKN006 15/14 A2999 RMK AO2 SLP151 T01500142 10154 20147 57010
METAR KCSV 141053Z AUTO 17008KT 10SM BKN007 15/14 A3000 RMK AO2 SLP154 T01500143
METAR KCSV 140953Z AUTO 18009KT 10SM BKN006 15/14 A3000 RMK AO2 SLP157 T01470144
METAR KCSV 140853Z AUTO 17010KT 10SM CLR 15/14 A3002 RMK AO2 SLP162 T01510143 57005

-- PIREPS LAST 2 HRS --
BNA UA /OV BNA285025/TM 1538/FL045/TP C208/SK BKN031-TOP055/TA 14/WV 20037KT/TB LGT/RM DURD BNA
BNA UA /OV KMQY/TM 1551/FLDURC/TP B190/SK BKN032-TOPUNKN/TB LGT-MOD BLO 040
CSV UA /OV CSV/TM 1529/FL060/TP PA31/SK BKN034-TOP058/TA 12/TB LGT/RM BASES MSL
CGI UA /OV FAM090015/TM 1521/FL070/TP BE99/SK OVC016-TOP105/TA 08/WV 22042KT/TB LGT/IC NEG/RM BASES MSL
SGF UA /OV SGF/TM 1418/FLDURD/TP E75L/SK SCT035/TB NEG/RM LAST OF THE STRATUS BREAKING UP E OF FIELD
```

## raob\_72327\_OHX\_141200Z.txt

[Open the file](inputs/raob_72327_OHX_141200Z.txt) · text, 3 KB

```
72327 OHX Nashville Observations at 12Z 14 Oct 2026

-----------------------------------------------------------------------------
   PRES   HGHT   TEMP   DWPT   RELH   MIXR   DRCT   SKNT   THTA   THTE   THTV
    hPa     m      C      C      %    g/kg    deg   knot     K      K      K 
-----------------------------------------------------------------------------
 1000.0    119
  993.0    180   17.0   15.8     93  11.44    180      7  290.7  323.2  292.8
  984.0    258   18.2   15.6     85  11.40    185     15  292.7  325.3  294.7
  966.0    417   18.8   15.0     79  11.17    193     25  294.8  327.1  296.9
  950.0    560   18.0   14.6     81  11.07    197     31  295.4  327.5  297.4
  925.0    788   16.4   13.8     85  10.79    200     34  296.1  327.4  298.0
  900.0   1021   15.0   12.6     86  10.24    203     35  297.0  326.8  298.8
  877.0   1241   14.2   11.2     82   9.57    206     36  298.3  326.5  300.1
  850.0   1505   14.2    7.2     63   7.52    209     37  301.0  323.6  302.4
  820.0   1808   13.1    3.6     52   6.06    213     37  302.9  321.4  304.1
  789.0   2131   11.6    0.2     45   4.93    217     37  304.7  320.0  305.6
  750.0   2553    9.3   -1.4     47   4.61    221     38  306.6  321.1  307.5
  700.0   3122    6.1   -5.2     44   3.72    225     39  309.2  321.1  309.9
  662.0   3576    3.0   -7.3     47   3.34    228     41  310.7  321.5  311.3
  620.0   4104   -0.6  -14.9     33   1.94    230     43  312.4  318.9  312.8
  578.0   4660   -4.0  -22.3     23   1.11    232     45  314.8  318.6  315.0
  541.0   5178   -7.6  -20.9     34   1.34    234     48  316.5  321.1  316.8
  500.0   5787  -11.6  -27.9     25   0.77    236     51  318.8  321.6  319.0
  462.0   6387  -15.8  -36.1     16   0.38    238     55  320.9  322.2  320.9
  431.0   6907  -19.6  -38.9     16   0.31    239     59  322.5  323.6  322.5
  400.0   7456  -24.0  -41.3     19   0.26    241     64  323.7  324.6  323.8
  362.0   8175  -29.8  -46.1     19   0.17    243     70  325.3  325.9  325.4
  335.0   8722  -34.4  -49.7     20   0.12    244     75  326.3  326.7  326.3
  300.0   9483  -41.0  -55.3     20   0.07    246     83  327.5  327.6  327.5
  272.0  10141  -46.7  -60.9     18   0.04    247     90  328.5  328.5  328.5
  250.0  10694  -51.5  -64.3     20   0.03    248     94  329.4  329.3  329.4
  228.0  11286  -55.6  -69.1     17   0.02    250     97  331.9  331.8  331.9
  214.0  11687  -58.1  -71.3     17   0.01    251     95  334.1  334.0  334.1
  200.0  12113  -58.1  -74.1     11   0.01    252     88  340.6  340.5  340.6
  178.0  12844  -59.7  -79.7      6   0.00    255     76  349.5  349.3  349.5
  150.0  13907  -61.9  -83.9      4   0.00    258     60  363.2  363.0  363.2
  128.0  14882  -64.3  -86.3      3   0.00    261     45  375.8  375.5  375.8
  100.0  16386  -65.7  -87.7      3   0.00    266     28  400.5  400.2  400.5

Station information and sounding indices

                         Station identifier: OHX
                             Station number: 72327
                           Observation time: 261014/1200
                           Station latitude: 36.25
                          Station longitude: -86.57
                          Station elevation: 180.0
                               Lifted index: 2.98
                                    K index: 21.70
                         Totals Totals index: 44.60
Pres [hPa] of the Lifted Condensation Level: 975.00
Precipitable water [mm] for entire sounding: 27.57
```
