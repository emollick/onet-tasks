# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CorbettMill\_2026.inp

[Open the file](output/CorbettMill_2026.inp) · INP file, 18 KB

```
[TITLE]
Town of Corbett Mill - Water Distribution Model, 2026 update
PWS ID NC 04-98-173. Updated February 2026 from CorbettMill_2016.inp (A. Huang, 6/2016). Longleaf Small Systems Co-op.
Shows the system with the recommended work IN SERVICE. Average day demand, 0.335 MGD (2025 production plus Fox Run phase 1).

WHAT CHANGED FROM THE 2016 FILE
1. Demands: 2025 billed use by node scaled to 2025 production (315,000 gpd). Was 0.268 MGD.
2. Fox Run phase 1: 96 lots x 210 gpd = 20,160 gpd (14.0 gpm) added at J-308 as a second demand category.
3. Roughness calibrated to the ten Oct 2025 hydrant tests: unlined cast iron C=70 (was 100). AC 130, PVC 140, DI 130 checked and kept.
4. P-406 School Loop Rd: Open. The 2025 tests show it is SHUT today (valve V-062 at the culvert). For existing conditions set P-406 Closed.
5. P-002 East tank line: 12 in, C=130 (was 8 in). Project CIP-8.
6. P-505 Millrace Dr: 8 in, C=130 (was 6 in). Project CIP-6.
7. Wells 1 and 3 curves cut to what SCADA shows: 93 gpm at 236 ft (was 140), 91 gpm at 241 ft (was 125). Wells 2 and 5 checked, no change.
8. Well 4: new pump, 155 gpm at 278 ft (was 155 at 240), to push through the GAC vessels.
9. GAC vessels at Well 4: new node J-W4 and throttle valve GAC-4. Loss setting 672 = 14 psi (32.3 ft) at 155 gpm, bed due for backwash.
   Use 288 for clean beds (6 psi). The VFD holds 155 gpm in between.
10. Controls: Well 4 set to the levels SCADA shows (19.5 on, 22.4 off at Tank 2).
   Wells 1, 3 and 5 now stop at 28.2 ft in Tank 1, same as Well 2, and start at 23.4 to 24.2 ft.
11. Tank starting levels 26 ft and 21 ft (conventions rev. 4, 72 hour run).
No elevations, lengths or existing IDs were changed.

STANDARD RUNS (conventions rev. 4)
Max day: Demand Multiplier 1.7143. Peak hour: 2.7771 (1.7143 x 1.62), pattern flat, tanks at 375 ft, wells off.
Fire flow: multiplier 1.7143, pattern flat, both tanks at 371 ft, wells off, add fire demand at one node.
72 hour firm supply: multiplier 1.7143, delete the two W-4 controls and set W-4 Closed.

[JUNCTIONS]
;ID              Elev        Demand      Pattern
 J-101          252         2.826       DIURNAL         ;
 J-102          254         3.432       DIURNAL         ;
 J-103          256         3.450       DIURNAL         ;
 J-104          258         3.610       DIURNAL         ;
 J-105          250         2.606       DIURNAL         ;
 J-106          252         5.965       DIURNAL         ;
 J-107          254         5.852       DIURNAL         ;
 J-108          255         3.520       DIURNAL         ;
 J-109          247         3.355       DIURNAL         ;
 J-110          248         4.186       DIURNAL         ;
 J-111          250         3.040       DIURNAL         ;
 J-112          251         2.968       DIURNAL         ;
 J-113          249         1.401       DIURNAL         ;
 J-114          251         4.761       DIURNAL         ;
 J-115          246         4.225       DIURNAL         ;
 J-116          236         2.668       DIURNAL         ;
 J-117          257         5.241       DIURNAL         ;
 J-118          243         3.190       DIURNAL         ;
 J-119          244         4.455       DIURNAL         ;
 J-120          239         15.381      DIURNAL         ;
 J-121          238         4.163       DIURNAL         ;
 J-122          240         4.230       DIURNAL         ;
 J-201          266         3.928       DIURNAL         ;
 J-202          279         3.009       DIURNAL         ;
 J-203          284         2.879       DIURNAL         ;
 J-204          287         3.285       DIURNAL         ;
 J-205          294         2.870       DIURNAL         ;
 J-206          293         2.835       DIURNAL         ;
 J-207          272         3.587       DIURNAL         ;
 J-301          259         3.104       DIURNAL         ;
 J-302          260         3.527       DIURNAL         ;
 J-303          261         4.153       DIURNAL         ;
 J-304          264         7.777       DIURNAL         ;
 J-305          262         2.030       DIURNAL         ;
 J-306          260         2.316       DIURNAL         ;
 J-307          258         2.457       DIURNAL         ;
 J-308          256         4.529       DIURNAL         ;
 J-309          255         3.798       DIURNAL         ;
 J-310          256         4.091       DIURNAL         ;
 J-401          248         3.144       DIURNAL         ;
 J-402          244         3.348       DIURNAL         ;
 J-403          247         2.910       DIURNAL         ;
 J-404          240         16.265      DIURNAL         ;
 J-405          239         3.251       DIURNAL         ;
 J-501          243         4.021       DIURNAL         ;
 J-502          237         3.297       DIURNAL         ;
 J-503          231         4.353       DIURNAL         ;
 J-504          228         14.866      DIURNAL         ;
 J-505          238         4.780       DIURNAL         ;
 J-506          242         3.814       DIURNAL         ;
 J-W4           239         0                           ;Well 4 house, between pump and GAC

[RESERVOIRS]
;ID              Head (pumping water level, ft)
 R-1            142.0       ;Well 1 pumping level
 R-2            131.0       ;Well 2 pumping level
 R-3            137.5       ;Well 3 pumping level
 R-4            139.0       ;Well 4 pumping level
 R-5            128.0       ;Well 5 pumping level

[TANKS]
;ID              Elevation   InitLevel   MinLevel    MaxLevel    Diameter    MinVol      VolCurve
 T-1            355.0       26.0        0           30.0        33.7        0                       ;Depot St tank 200k gal
 T-2            360.0       21.0        0           25.0        36.9        0                       ;East tank 200k gal

[PIPES]
;ID              Node1           Node2           Length      Diameter    Roughness   MinorLoss   Status
 P-101          J-101           J-102           475         8           70          0           Open   ;
 P-102          J-102           J-103           475         8           70          0           Open   ;
 P-103          J-103           J-104           475         8           70          0           Open   ;
 P-104          J-105           J-106           475         6           70          0           Open   ;
 P-105          J-106           J-107           475         6           70          0           Open   ;
 P-106          J-107           J-108           475         6           70          0           Open   ;
 P-107          J-109           J-110           475         6           70          0           Open   ;
 P-108          J-110           J-111           475         6           70          0           Open   ;
 P-109          J-111           J-112           475         6           70          0           Open   ;
 P-110          J-101           J-105           475         8           70          0           Open   ;
 P-111          J-105           J-109           475         6           70          0           Open   ;
 P-112          J-102           J-106           475         6           70          0           Open   ;
 P-113          J-106           J-110           475         6           70          0           Open   ;
 P-114          J-103           J-107           475         6           70          0           Open   ;
 P-115          J-107           J-111           475         6           70          0           Open   ;
 P-116          J-104           J-108           475         6           70          0           Open   ;
 P-117          J-108           J-112           475         6           70          0           Open   ;
 P-118          J-113           J-105           745         8           70          0           Open   ;
 P-201          J-101           J-114           960         10          130         0           Open   ;
 P-202          J-114           J-115           955         8           130         0           Open   ;
 P-203          J-115           J-116           1010        8           130         0           Open   ;
 P-204          J-115           J-117           865         8           130         0           Open   ;
 P-205          J-115           J-118           905         8           130         0           Open   ;
 P-206          J-118           J-119           940         6           130         0           Open   ;
 P-207          J-119           J-109           955         6           130         0           Open   ;
 P-208          J-118           J-120           825         6           140         0           Open   ;
 P-209          J-120           J-121           855         6           140         0           Open   ;
 P-210          J-121           J-122           960         6           140         0           Open   ;
 P-211          J-122           J-119           855         6           140         0           Open   ;
 P-301          J-102           J-201           745         8           130         0           Open   ;
 P-302          J-201           J-202           700         8           130         0           Open   ;
 P-303          J-202           J-203           690         6           140         0           Open   ;
 P-304          J-203           J-204           735         6           140         0           Open   ;
 P-305          J-204           J-205           1120        6           140         0           Open   ;
 P-306          J-205           J-206           1225        6           140         0           Open   ;
 P-307          J-206           J-304           1160        6           140         0           Open   ;
 P-308          J-202           J-207           505         6           140         0           Open   ;
 P-309          J-114           J-207           1855        6           140         0           Open   ;
 P-401          J-104           J-301           745         8           70          0           Open   ;
 P-402          J-301           J-302           755         8           70          0           Open   ;
 P-403          J-302           J-303           735         8           130         0           Open   ;
 P-404          J-303           J-304           1460        8           130         0           Open   ;
 P-405          J-304           J-305           1080        8           130         0           Open   ;
 P-406          J-305           J-306           1130        8           130         0           Open   ;valve V-062 replaced and OPEN, was found shut
 P-407          J-306           J-307           940         8           130         0           Open   ;
 P-408          J-302           J-308           915         6           130         0           Open   ;
 P-409          J-308           J-403           830         6           130         0           Open   ;
 P-410          J-307           J-309           875         6           140         0           Open   ;
 P-411          J-304           J-310           890         6           140         0           Open   ;
 P-501          J-112           J-401           650         6           70          0           Open   ;
 P-502          J-401           J-402           855         6           130         0           Open   ;
 P-503          J-402           J-403           960         8           130         0           Open   ;
 P-504          J-403           J-307           1750        6           130         0           Open   ;
 P-505          J-402           J-404           1215        8           130         0           Open   ;CIP-6, 8 in, was 6 in
 P-506          J-403           J-405           830         6           140         0           Open   ;
 P-601          J-110           J-501           745         8           140         0           Open   ;
 P-602          J-501           J-502           855         8           140         0           Open   ;
 P-603          J-502           J-503           940         8           140         0           Open   ;
 P-604          J-503           J-504           995         8           140         0           Open   ;
 P-605          J-501           J-505           1145        6           140         0           Open   ;
 P-606          J-501           J-506           670         6           140         0           Open   ;
 P-607          J-506           J-112           825         6           70          0           Open   ;
 P-001          T-1             J-101           480         10          130         0           Open   ;
 P-002          T-2             J-307           1900        12          130         0           Open   ;CIP-8, 12 in, was 8 in

[PUMPS]
;ID              Node1           Node2           Parameters
 W-1            R-1             J-113           HEAD CRV-1  ;
 W-2            R-2             J-117           HEAD CRV-2  ;
 W-3            R-3             J-207           HEAD CRV-3  ;
 W-4            R-4             J-W4            HEAD CRV-4  ;new pump and motor with VFD
 W-5            R-5             J-505           HEAD CRV-5  ;

[VALVES]
;ID              Node1           Node2           Diameter    Type    Setting     MinorLoss
 GAC-4          J-W4            J-405           6           TCV     672         0           ;GAC vessels at Well 4, 14 psi at 155 gpm

[TAGS]

[DEMANDS]
;Junction        Demand      Pattern         Category
 J-308          4.529       DIURNAL         ;Existing customers
 J-308          14.000      DIURNAL         ;Fox Run phase 1, 96 lots

[STATUS]

[PATTERNS]
;ID              Multipliers
 DIURNAL         0.52      0.45      0.42      0.43      0.52      0.8     
 DIURNAL         1.28      1.62      1.45      1.22      1.08      1.02    
 DIURNAL         1.03      0.98      0.94      0.97      1.1       1.36    
 DIURNAL         1.55      1.48      1.28      1.05      0.82      0.63    

[CURVES]
;ID              Flow        Head    (single design point)
 CRV-1          93          236         ;2025 SCADA, was 140 gpm
 CRV-2          150         247         ;matches 2025 SCADA
 CRV-3          91          241         ;2025 SCADA, was 125 gpm
 CRV-4          155         278         ;new pump through GAC, was 155 at 240
 CRV-5          105         250         ;matches 2025 SCADA

[CONTROLS]
 LINK W-2 OPEN IF NODE T-1 BELOW 24.6
 LINK W-2 CLOSED IF NODE T-1 ABOVE 28.2
 LINK W-5 OPEN IF NODE T-1 BELOW 24.2
 LINK W-5 CLOSED IF NODE T-1 ABOVE 28.2
 LINK W-1 OPEN IF NODE T-1 BELOW 23.8
 LINK W-1 CLOSED IF NODE T-1 ABOVE 28.2
 LINK W-3 OPEN IF NODE T-1 BELOW 23.4
 LINK W-3 CLOSED IF NODE T-1 ABOVE 28.2
 LINK W-4 OPEN IF NODE T-2 BELOW 19.5
 LINK W-4 CLOSED IF NODE T-2 ABOVE 22.4

[ENERGY]
 Global Efficiency   75
 Global Price        0.09

[QUALITY]

[TIMES]
 Duration            72:00
 Hydraulic Timestep  0:15
 Pattern Timestep    1:00
 Pattern Start       0:00
 Report Timestep     1:00
 Report Start        0:00
 Start ClockTime     12 am
 Statistic           NONE

[REPORT]
 Status              No
 Summary             No
 Page                0

[OPTIONS]
 Units               GPM
 Headloss            H-W
 Specific Gravity    1.0
 Viscosity           1.0
 Trials              60
 Accuracy            0.0001
 Unbalanced          Continue 10
 Pattern             DIURNAL
 Demand Multiplier   1.0
 Emitter Exponent    0.5
 Quality             None mg/L

[COORDINATES]
;Node            X-Coord         Y-Coord
 J-101           10000           10000
 J-102           10450           10000
 J-103           10900           10000
 J-104           11350           10000
 J-105           10000           9550
 J-106           10450           9550
 J-107           10900           9550
 J-108           11350           9550
 J-109           10000           9100
 J-110           10450           9100
 J-111           10900           9100
 J-112           11350           9100
 J-113           9300            9620
 J-114           9100            10100
 J-115           8200            10150
 J-116           7250            10220
 J-117           8350            10950
 J-118           8250            9300
 J-119           9100            9050
 J-120           7500            9100
 J-121           7900            8400
 J-122           8800            8300
 J-201           10480           10700
 J-202           10600           11350
 J-203           10950           11900
 J-204           11550           12250
 J-205           12600           12350
 J-206           13700           12000
 J-207           10150           11500
 J-301           12050           10060
 J-302           12750           10180
 J-303           13400           10420
 J-304           14500           11250
 J-305           15000           10600
 J-306           15250           9750
 J-307           15300           8900
 J-308           13500           9750
 J-309           16100           9100
 J-310           15300           11500
 J-401           11950           8980
 J-402           12750           8880
 J-403           13650           8980
 J-404           12950           7750
 J-405           13600           8200
 J-501           10520           8400
 J-502           10620           7600
 J-503           11000           6800
 J-504           11850           6400
 J-505           9700            7700
 J-506           11150           8350
 J-W4            13480           8110
 T-1             9650            10280
 T-2             16850           8000
 R-1             9100            9440
 R-2             8150            10770
 R-3             9950            11320
 R-4             13400           8020
 R-5             9500            7520

[END]
```

## CorbettMill\_2026\_workbook.xlsx

[Open the file](output/CorbettMill_2026_workbook.xlsx) · Excel workbook, 60 KB

**Sheet: Summary**

| Corbett Mill: Well 4 and fire flow, workbook |   |   |
|---|---|---|
| Backs up the February 2026 memo to the Town. Numbers on this page are linked to the sheets. |   |   |
| Result | Value | Where it comes from |
| Well 4 PFOS, four-quarter average (ng/L, limit 4.0) | 7 | PFAS |
| Well 2 PFOA, four-quarter average (ng/L, limit 4.0) | 2.225 | PFAS. Plain average is 4.1 |
| Max day with Fox Run phase 1 (gpd) | 574560 | Demands |
| Firm supply if Well 4 is retired (gpd) | 406800 | Supply check. Short |
| Firm supply with Well 4 treated (gpd) | 618480 | Supply check. Enough |
| Well 4 treatment, capital | 1030000 | Option costs. From the State grant |
| Well 4 treatment, 20-year present worth | 2,086,300.72 | Option costs |
| Buying water, 20-year present worth | 3,068,899.18 | Option costs. The only other option that works |
| Largest calibration error (psi, target 2) | 0.8 | Calibration |
| School fire flow today (gpm, need 1,500) | 825 | Fire flows |
| School fire flow with the plan (gpm) | 1567 | Fire flows |
| Apartments fire flow with the plan (gpm, need 1,000) | 1228 | Fire flows |
| Industrial park with the plan (gpm, need 2,500) | 1137 | Fire flows. Cannot be met |
| Valve and two mains | 593500 | Mains. From the \$615,000 reserve |
| Left in the reserve | 21500 | Mains |
| How to read it |   |   |
| Blue: typed in, from the Town files or a stated assumption |   |   |
| Black: formula |   |   |
| Grey: result from a model run, pasted in |   |   |
| Yellow: the number that matters most in a table |   |   |

**Sheet: PFAS**

| PFAS results and the federal limit |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| EPA 533, four quarters of 2025, finished water at each well house. ng/L. Limit (MCL) is 4.0 for PFOA and 4.0 for PFOS, judged on the average of the last four quarters at each well. |   |   |   |   |   |   |   |   |
| Location / compound | Feb 11 | May 13 | Aug 12 | Nov 18 | Average by the federal rule | Plain average (non-detect = 0) | Limit | Over the limit? |
| Well 1 PFOA | 0 | 0 | 0 | 0 | 0 | 0 | 4 | Not over |
| Well 1 PFOS | 0 | 0 | 0 | 0 | 0 | 0 | 4 | Not over |
| Well 2 PFOA | 4.4 | 3.7 | 4.5 | 3.8 | 2.225 | 4.1 | 4 | Not over |
| Well 2 PFOS | 2.2 | 0 | 2.4 | 2.1 | 0 | 1.675 | 4 | Not over |
| Well 3 PFOA | 0 | 0 | 0 | 0 | 0 | 0 | 4 | Not over |
| Well 3 PFOS | 0 | 0 | 0 | 0 | 0 | 0 | 4 | Not over |
| Well 4 PFOA | 2.9 | 3.2 | 3.5 | 3.1 | 0 | 3.175 | 4 | Not over |
| Well 4 PFOS | 6.6 | 7.5 | 6.8 | 7.1 | 7 | 7 | 4 | OVER |
| Well 5 PFOA | 0 | 0 | 0 | 0 | 0 | 0 | 4 | Not over |
| Well 5 PFOS | 0 | 0 | 0 | 0 | 0 | 0 | 4 | Not over |
| Under the federal rule (40 CFR 141.903) a PFOA or PFOS result below 4.0 ng/L, the practical quantitation level, goes into the average as zero. That puts Well 2 at 2.2, not over. A plain average gives 4.1, so Well 2 is close and should stay on quarterly sampling. ND = below the lab reporting limit … |   |   |   |   |   |   |   |   |
| Count as zero below | 4 |   |   |   |   |   |   |   |
| Other checks |   |   |   |   |   |   |   |   |
| Duplicate, Well 4, May 13 | PFOS 7.4 against 7.5, PFOA 3.3 against 3.2. Lab precision is good. The primary sample is used in the average. |   |   |   |   |   |   |   |
| Field blanks | All four non-detect. |   |   |   |   |   |   |   |
| Well 4 PFHxS | 4.4, 4.9, 4.6, 4.8, average 4.7. Limit 10. Not over. |   |   |   |   |   |   |   |
| PFNA, HFPO-DA | Non-detect everywhere. |   |   |   |   |   |   |   |
| Ballpark test well TW-6, Nov 18 | PFOS 5.6, PFOA 3.4, PFHxS 3.7 ng/L. One raw sample. Screen 118-149 ft against 116-150 ft at Well 4, about 1,100 ft away. Same water, and over the PFOS limit. |   |   |   |   |   |   |   |
| Blending Well 4 with Well 1 (option S5) |   |   |   |   |   |   |   |   |
| Case | Well 4 (gpm) | Well 4 PFOS | Well 1 (gpm) | Well 1 PFOS | Blend PFOS | Limit | Over? |   |
| Draft sheet (rated) | 155 | 7 | 140 | 0 | 3.678 | 4 | Not over |   |
| Actual rates, SCADA | 150.7 | 7 | 90.4 | 0 | 4.3754 | 4 | OVER |   |
| Blending out in the pipes (option S6) does not count. The limit is applied where each well enters the system, and homes near Well 4 get its water straight. |   |   |   |   |   |   |   |   |

**Sheet: Demands**

| Demands |   |   |   |   |   |
|---|---|---|---|---|---|
| 2025 billed use by node, scaled so the total equals 2025 well production, plus Fox Run phase 1. Conventions rev. 4, section 2. |   |   |   |   |   |
| 2025 production, total (gal) | 114974970 | Daily log, 365 days |   |   |   |
| Average day, existing (gpd) | 315000 |   |   |   |   |
| Max day, existing (gpd) | 540000 | July 10, 2025. Hot, irrigation, no leaks found |   |   |   |
| Not used: Aug 19 (gpd) | 712000 | Main break, about 195,000 gal lost. Real use that day about 517,000 |   |   |   |
| Max day / average day | 1.7143 |   |   |   |   |
| Fox Run phase 1 lots | 96 | Signed allocation. Phases 2 and 3 (140 lots) are a sketch, left out |   |   |   |
| gpd per lot, average day | 210 | Conventions, losses included |   |   |   |
| Fox Run average day (gpd) | 20160 |   |   |   |   |
| Average day, design (gpd) | 335160 |   |   |   |   |
| Max day, design (gpd) | 574560 | Used for supply and fire runs |   |   |   |
| Peak hour multiplier | 1.62 | Highest value in the diurnal pattern |   |   |   |
| Peak hour, design (gpm) | 646.38 |   |   |   |   |
| Billed, all nodes (kgal) | 94279 | 94,279 kgal, matches the billing total |   |   |   |
| Unbilled share of production | 0.18 | Leaks, flushing, hydrants, dead meters, and the Aug 19 break |   |   |   |
| Node | Billed 2025 (kgal) | Average day, existing (gpm) | Average day, design (gpm) | Max day, design (gpm) | Note |
| J-101 | 1218 | 2.8261 | 2.8261 | 4.8447 |   |
| J-102 | 1479 | 3.4316 | 3.4316 | 5.8828 |   |
| J-103 | 1487 | 3.4502 | 3.4502 | 5.9146 |   |
| J-104 | 1556 | 3.6103 | 3.6103 | 6.1891 |   |
| J-105 | 1123 | 2.6056 | 2.6056 | 4.4668 |   |
| J-106 | 2571 | 5.9653 | 5.9653 | 10.2263 | Main St commercial, town hall |
| J-107 | 2522 | 5.8516 | 5.8516 | 10.0314 | Main St commercial |
| J-108 | 1517 | 3.5198 | 3.5198 | 6.034 |   |
| J-109 | 1446 | 3.3551 | 3.3551 | 5.7515 |   |
| J-110 | 1804 | 4.1857 | 4.1857 | 7.1755 |   |
| J-111 | 1310 | 3.0395 | 3.0395 | 5.2106 |   |
| J-112 | 1279 | 2.9676 | 2.9676 | 5.0873 |   |
| J-113 | 604 | 1.4014 | 1.4014 | 2.4024 |   |
| J-114 | 2052 | 4.7611 | 4.7611 | 8.1619 |   |
| J-115 | 1821 | 4.2252 | 4.2252 | 7.2431 |   |
| J-116 | 1150 | 2.6683 | 2.6683 | 4.5742 |   |
| J-117 | 2259 | 5.2414 | 5.2414 | 8.9853 |   |
| J-118 | 1375 | 3.1903 | 3.1903 | 5.4691 |   |
| J-119 | 1920 | 4.4549 | 4.4549 | 7.6369 |   |
| J-120 | 6629 | 15.3809 | 15.3809 | 26.3672 | Autumn Grove nursing &amp; rehab |
| J-121 | 1794 | 4.1625 | 4.1625 | 7.1357 |   |
| J-122 | 1823 | 4.2298 | 4.2298 | 7.2511 |   |
| J-201 | 1693 | 3.9282 | 3.9282 | 6.734 |   |
| J-202 | 1297 | 3.0094 | 3.0094 | 5.1589 |   |
| J-203 | 1241 | 2.8794 | 2.8794 | 4.9361 |   |
| J-204 | 1416 | 3.2855 | 3.2855 | 5.6322 |   |
| J-205 | 1237 | 2.8701 | 2.8701 | 4.9202 |   |
| J-206 | 1222 | 2.8353 | 2.8353 | 4.8606 |   |
| J-207 | 1546 | 3.5871 | 3.5871 | 6.1493 |   |
| J-301 | 1338 | 3.1045 | 3.1045 | 5.322 |   |
| J-302 | 1520 | 3.5268 | 3.5268 | 6.0459 |   |
| J-303 | 1790 | 4.1532 | 4.1532 | 7.1198 |   |
| J-304 | 3352 | 7.7774 | 7.7774 | 13.3328 | Elementary school |
| J-305 | 875 | 2.0302 | 2.0302 | 3.4804 |   |
| J-306 | 998 | 2.3156 | 2.3156 | 3.9696 |   |
| J-307 | 1059 | 2.4571 | 2.4571 | 4.2122 |   |
| J-308 | 1952 | 4.5291 | 18.5291 | 31.7642 | Includes Fox Run phase 1 |
| J-309 | 1637 | 3.7982 | 3.7982 | 6.5113 |   |
| J-310 | 1763 | 4.0906 | 4.0906 | 7.0124 |   |
| J-401 | 1355 | 3.1439 | 3.1439 | 5.3896 |   |
| J-402 | 1443 | 3.3481 | 3.3481 | 5.7396 |   |
| J-403 | 1254 | 2.9096 | 2.9096 | 4.9879 |   |
| J-404 | 7010 | 16.2649 | 16.2649 | 27.8827 | Millrace Apts (master meter) |

… (8 more rows in the original file)

**Sheet: Wells**

| Well output: what the 2016 plan says and what the wells make now |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rates from the SCADA export (Oct 13-26, 2025, 5-minute readings while running) and the 2025 daily log. |   |   |   |   |   |   |   |
| Well | Rated, 2016 plan (gpm) | SCADA Oct 2025 (gpm) | Change | Change % | Model curve point, flow (gpm) | Model curve point, head (ft) | Curve changed? |
| Well 1 | 140 | 90.4 | -49.6 | -0.3543 | 93 | 236 | Yes |
| Well 2 | 150 | 147 | -3 | -0.02 | 150 | 247 | No |
| Well 3 | 125 | 89.5 | -35.5 | -0.284 | 91 | 241 | Yes |
| Well 4 | 155 | 150.7 | -4.3 | -0.0277 | 155 | 240 | See note |
| Well 5 | 105 | 102.6 | -2.4 | -0.0229 | 105 | 250 | No |
| Total | 675 | 580.2 | -94.8 | -0.1404 |   |   |   |
| Run one at a time in the calibrated model, the 2016 curves give 147, 151 and 102 gpm at Wells 2, 4 and 5, the same as SCADA. They give 136 and 123 gpm at Wells 1 and 3, which really make 90. Those two curves were cut. Well 4 today is 155 gpm at 240 ft; the recommended pump is 155 gpm at 278 ft. |   |   |   |   |   |   |   |
| Monthly average rate while running, 2025 (gallons / hours / 60) |   |   |   |   |   |   |   |
| Month | Well 1 | Well 2 | Well 3 | Well 4 | Well 5 | Average production (gpd) | Highest day (gpd) |
| Jan | 103.5 | 149.9 | 98.7 | 152.9 | 104.9 | 281885 | 314140 |
| Feb | 102.9 | 149.7 | 97.8 | 152.6 | 104.7 | 278597 | 301260 |
| Mar | 101.7 | 149.3 | 97.1 | 152.5 | 104.7 | 287775 | 313440 |
| Apr | 100.6 | 149 | 96.5 | 152.3 | 104.4 | 297774 | 339280 |
| May | 100 | 148.7 | 95.7 | 151.6 | 104.3 | 315267 | 352330 |
| Jun | 99 | 148.9 | 94.9 | 151.7 | 104.1 | 363395 | 398320 |
| Jul | 98.1 | 148.7 | 94.1 | 151.5 | 103.8 | 407128 | 540000 |
| Aug | 97.2 | 147.9 | 93.2 | 151.2 | 103.7 | 364846 | 712000 |
| Sep | 96 | 147.8 | 92.8 | 150.8 | 103.6 | 309070 | 340000 |
| Oct | 93.2 | 147.5 | 90.8 | 150.7 | 103 | 302630 | 351220 |
| Nov | 94.3 | 147.6 | 91.1 | 150.4 | 103.3 | 288347 | 307690 |
| Dec | 93.5 | 147.3 | 90.5 | 149.8 | 103.1 | 279717 | 308350 |
| Dec less Jan | -10 | -2.6 | -8.2 | -3.1 | -1.8 |   |   |
| Wells 1+3 together, gpm lost in 2025 | 18.2 |   |   |   |   |   |   |
| Wells 1 and 3 together lost 18 gpm in 2025, about 1.5 gpm a month. Well 1 also had a drawdown alarm on May 6. That pattern can be a plugging screen as easily as a worn pump, so each well should be pulled and tested before anyone buys a new pump. August max is the Aug 19 main break, not customer use. |   |   |   |   |   |   |   |

**Sheet: Calibration**

| Calibration to the October 2025 hydrant tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Target: every static and residual within 2 psi. Grey cells are model results. Model set to SCADA tank levels and well flows for each test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Flow hydrant | Residual hydrant | Outlets | Pitot (psi) | Flow (gpm) | SCADA time (EST) | Pattern | Tank 1 (ft) | Tank 2 (ft) | Static meas. | Resid. meas. | 2016 model static | 2016 model resid. | 2016 worst error | Final static |
| 1 | J-107 | J-106 | 2 | 21 | 1537.86 | 10/21 08:10 | 1.45 | 23.9 | 20.7 | 54 | 44 | 54 | 48 | 4 | 53.9 |
| 2 | J-304 | J-303 | 1 | 22 | 787.022 | 10/21 08:50 | 1.45 | 23.6 | 20.1 | 50 | 41 | 50 | 46.4 | 5.4 | 49.9 |
| 3 | J-305 | J-304 | 1 | 19 | 731.396 | 10/21 09:35 | 1.22 | 24 | 19.6 | 49 | 37 | 48.9 | 45.3 | 8.3 | 48.8 |
| 4 | J-307 | J-306 | 2 | 15 | 1299.72 | 10/21 10:20 | 1.08 | 24.8 | 19.6 | 51 | 38 | 50.9 | 44.3 | 6.3 | 50.8 |
| 5 | J-206 | J-205 | 1 | 8 | 474.592 | 10/21 12:25 | 1.03 | 27.1 | 20.2 | 37 | 32 | 37 | 33.6 | 1.6 | 37.2 |
| 6 | J-404 | J-402 | 1 | 18 | 711.889 | 10/22 08:05 | 1.45 | 23.8 | 19.4 | 58 | 51 | 57.6 | 51.9 | 0.9 | 57.6 |
| 7 | J-504 | J-503 | 1 | 27 | 871.882 | 10/22 08:50 | 1.45 | 24 | 19.3 | 63 | 43 | 63.1 | 46.6 | 3.6 | 63 |
| 8 | J-120 | J-118 | 1 | 31 | 934.236 | 10/22 09:35 | 1.22 | 24.1 | 19.3 | 58 | 51 | 58.1 | 51.8 | 0.8 | 58.1 |
| 9 | J-111 | J-110 | 2 | 12 | 1162.51 | 10/22 10:15 | 1.08 | 24.3 | 19.4 | 56 | 49 | 55.9 | 51.8 | 2.8 | 55.8 |
| 10 | J-302 | J-301 | 2 | 9 | 1006.76 | 10/22 12:20 | 1.03 | 26 | 20 | 52 | 43 | 51.8 | 47.5 | 4.5 | 51.8 |
|   | Largest error |   |   |   |   |   |   |   |   |   |   |   |   | 8.3 |   |
| The 2016 model columns use the 2016 pipe settings with 2025 demands and SCADA levels, so the error is the pipes alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Hydrant coeff. | 0.9 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Outlet (in) | 2.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What was adjusted |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Pipe group | Years | C 2016 | C final | Feet |   |   |   |   |   |   |   |   |   |   |
|   | Cast iron, unlined | 1949-58 | 100 | 70 | 11795 |   |   |   |   |   |   |   |   |   |   |
|   | Asbestos cement | 1963-71 | 130 | 130 | 14270 |   |   |   |   |   |   |   |   |   |   |
|   | PVC | 1983-2001 | 140 | 140 | 19945 |   |   |   |   |   |   |   |   |   |   |
|   | Ductile iron, lined | 1997 | 130 | 130 | 6800 |   |   |   |   |   |   |   |   |   |   |
| Best fit without rounding: 71, 129, 137, 130. The rounded values are just as good (root mean square error 0.3 psi either way). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Which pipe is shut? One pipe closed at a time, same C values, all ten tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Pipe closed | RMS error (psi) |   | Worst (psi) |   |   |   |   |   |   |   |   |   |   |   |
|   | None (all valves open) | 2.53 |   | 7.7 |   |   |   |   |   |   |   |   |   |   |   |
|   | P-406 | 0.28 |   | 0.8 |   |   |   |   |   |   |   |   |   |   |   |
|   | P-403 | 1.51 |   | 3.7 |   |   |   |   |   |   |   |   |   |   |   |
|   | P-306 | 2.13 |   | 5.8 |   |   |   |   |   |   |   |   |   |   |   |
|   | P-103 | 2.15 |   | 7.1 |   |   |   |   |   |   |   |   |   |   |   |
|   | P-404 | 2.19 |   | 7.5 |   |   |   |   |   |   |   |   |   |   |   |
|   | P-102 | 2.21 |   | 7.3 |   |   |   |   |   |   |   |   |   |   |   |
| Only P-406 (School Loop Rd between J-305 and J-306) explains the tests. With every valve open the best fit still misses Test 3 by 6 psi, and it needs C = 80 for lined 1997 ductile iron, which is not believable. Valve V-062 on that pipe was last worked by a contractor crew in the March 2023 culvert … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clock check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SCADA stays on standard time all year. The Chief's watch was on daylight time, so each test sits one hour earlier in SCADA. The tank levels agree: on all ten tests a tank drops within five minutes of the shifted time. Static uses the SCADA row five minutes before the drop, residual the row at the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Retest after the valve is open: what the same hydrants should show (same flow, same tank levels) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Flow hydrant | Residual hydrant | Flow | Oct 2025 resid. | Expected resid. |   |   |   |   |   |   |   |   |   |   |
| 2 | J-304 | J-303 | 787 | 41 | 45 |   |   |   |   |   |   |   |   |   |   |
| 3 | J-305 | J-304 | 731 | 37 | 45 |   |   |   |   |   |   |   |   |   |   |
| 4 | J-307 | J-306 | 1300 | 38 | 44 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fire flows**

| Fire flow at the six sites |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Max day demand with Fox Run phase 1 (574,560 gpd), both tanks at 371 ft, wells off, one fire at a time. Pass = 20 psi at every node in town, not just at the fire. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Node | Needed (gpm) | Today | Pass? | 1. Valve open | Pass? | 2. plus East tank line 12 in | Pass? | 3. plus Millrace Dr 8 in | Pass? | Lowest pressure in town at needed flow, final (psi) | Where |
| Corbett Mill Elementary | J-304 | 1500 | 825 | No | 1330 | No | 1567 | Yes | 1567 | Yes | 21 | J-206 |
| Main St block (Oak St) | J-107 | 1500 | 1903 | Yes | 1993 | Yes | 2064 | Yes | 2064 | Yes | 28.9 | J-205 |
| Autumn Grove Nursing | J-120 | 1000 | 1366 | Yes | 1377 | Yes | 1385 | Yes | 1385 | Yes | 31.6 | J-205 |
| Ridge Rd crest | J-205 | 500 | 623 | Yes | 698 | Yes | 721 | Yes | 721 | Yes | 26.2 | J-205 |
| Millrace Apartments | J-404 | 1000 | 801 | No | 806 | No | 827 | No | 1228 | Yes | 31 | J-205 |
| Industrial park, Tarboro Crate | J-504 | 2500 | 1114 | No | 1127 | No | 1137 | No | 1137 | No | below zero | J-504 |
| Available flow is the most that can be drawn at the node before any node in town drops to 20 psi. |   |   |   |   |   |   |   |   |   |   |   |   |
| Same runs, looking only at pressure at the fire hydrant itself |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Node | Needed (gpm) | Today | Pass? | 1. Valve open | Pass? | 2. plus East tank line 12 in | Pass? | 3. plus Millrace Dr 8 in | Pass? |   |   |
| Corbett Mill Elementary | J-304 | 1500 | 1087 | No | 1749 | Yes | 2039 | Yes | 2039 | Yes |   |   |
| Main St block (Oak St) | J-107 | 1500 | 1903 | Yes | 1993 | Yes | 2064 | Yes | 2064 | Yes |   |   |
| Autumn Grove Nursing | J-120 | 1000 | 1366 | Yes | 1377 | Yes | 1385 | Yes | 1385 | Yes |   |   |
| Ridge Rd crest | J-205 | 500 | 623 | Yes | 698 | Yes | 721 | Yes | 721 | Yes |   |   |
| Millrace Apartments | J-404 | 1000 | 801 | No | 806 | No | 827 | No | 1228 | Yes |   |   |
| Industrial park, Tarboro Crate | J-504 | 2500 | 1114 | No | 1127 | No | 1137 | No | 1137 | No |   |   |
| Judged only at the hydrant, opening the valve alone gets the school past 1,500 gpm. But at 1,500 gpm the Ridge Rd homes at J-206 fall to 17 psi. Below 20 psi dirty water can be drawn back into the mains, so the East tank line is needed too. With it, J-206 holds 21 psi. |   |   |   |   |   |   |   |   |   |   |   |   |
| How sure is the school number? Final system, different C values |   |   |   |   |   |   |   |   |   |   |   |   |
| C values (CI / AC / PVC / DI) |   | School | Main St | Nursing | Ridge | Millrace | Industrial |   |   |   |   |   |
| 70 / 130 / 140 / 130 (used) |   | 1567 | 2064 | 1385 | 721 | 1228 | 1137 |   |   |   |   |   |
| 65 / 130 / 140 / 130 |   | 1549 | 1939 | 1379 | 719 | 1214 | 1116 |   |   |   |   |   |
| 75 / 130 / 140 / 130 |   | 1584 | 2186 | 1390 | 723 | 1241 | 1156 |   |   |   |   |   |
| 70 / 125 / 135 / 125 |   | 1516 | 2047 | 1334 | 695 | 1206 | 1104 |   |   |   |   |   |
| Used values, East tank line 10 in, not 12 |   | 1488 | 2043 | 1383 | 714 | 820 | 1134 |   |   |   |   |   |
| A 10-inch East tank line leaves the school at 1,488 gpm, just short. Last row has Millrace Dr still at 6 inch. |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak hour (max day x 1.62, tanks at 375 ft, wells off). Pass = 30 psi |   |   |   |   |   |   |   |   |   |   |   |   |
| System |   | Lowest node | Pressure (psi) | Pass? |   |   |   |   |   |   |   |   |
| Today, with Fox Run |   | J-205 | 34 | Yes |   |   |   |   |   |   |   |   |
| Recommended |   | J-205 | 34.5 | Yes |   |   |   |   |   |   |   |   |
| Water in the tanks for a two-hour fire |   |   |   |   |   |   |   |   |   |   |   |   |
| Fire |   | Flow (gpm) | Gallons in 2 hours | Feet of both tanks |   |   |   |   |   |   |   |   |
| School or Main St |   | 1500 | 180000 | 12.2682 |   |   |   |   |   |   |   |   |
| Industrial park |   | 2500 | 300000 | 20.447 |   |   |   |   |   |   |   |   |
| Gallons per foot, both tanks |   | 14672.1 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Mains**

| Mains: every project on the draft list, and every combination the reserve can pay for |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Available flow (gpm) with 20 psi held at every node. Valve open in every row unless it says shut. |   |   |   |   |   |   |   |   |   |   |
| Draft project | Pipes | Length (ft) | \$/ft | Cost, rounded | Decision | Why |   |   |   |   |
| CIP-1 Old Stage Rd 12 in | P-401 to P-404 | 3695 | 205 | 757000 | No | Over the reserve by \$142,000. With the valve still shut it gets the school only to 1,218 gpm. With the valve open it passes but costs nearly twice the tank line. |   |   |   |   |
| CIP-2 Ridge Rd 8 in, crest to school | P-306 to P-307 | 2385 | 160 | 382000 | No | Pulls more water over the ridge in a school fire. Available flow at the school drops from 1,330 to 1,292 gpm. |   |   |   |   |
| CIP-3 Hilltop Ln 8 in | P-303 to P-304 | 1425 | 160 | 228000 | No | Helps a little. Ridge Rd already passes. |   |   |   |   |
| CIP-4 Ridge Rd W 8 in | P-305 | 1120 | 160 | 179000 | No | Helps a little. Ridge Rd already passes. |   |   |   |   |
| CIP-5 Elm St 8 in | P-112 to P-113 | 950 | 175 | 166000 | No | Main St already passes without it. |   |   |   |   |
| CIP-6 Millrace Dr 8 in | P-505 | 1215 | 160 | 194000 | Build, 3rd | Cheapest fix for the apartments. |   |   |   |   |
| CIP-7 New link, Industrial Dr to Millrace | new | 1845 | 160 | 295000 | Next in line | Best project once there is new money. Fixes the apartments and lifts the industrial park to about 1,700 gpm, but does not fix the school, and with the tank line it is over the reserve. |   |   |   |   |
| CIP-8 East tank line 12 in | P-002 | 1900 | 205 | 390000 | Build, 2nd | The bottleneck once the valve is open. Only single project under \$615,000 that gets the school past 1,500 gpm with the crest safe. |   |   |   |   |
| Valve V-062, dig up and replace | P-406 |   |   | 9500 | Do now, 1st | Everything else depends on it. |   |   |   |   |
| Reserve available for mains |   |   |   | 615000 |   |   |   |   |   |   |
| Recommended: valve + CIP-8 + CIP-6 |   |   |   | 593500 |   |   |   |   |   |   |
| Left in the reserve |   |   |   | 21500 |   |   |   |   |   |   |
| Combinations |   |   |   |   |   |   |   |   |   |   |
| Projects | Cost | School<br>1,500 | Main St<br>1,500 | Nursing<br>1,000 | Ridge<br>500 | Millrace<br>1,000 | Industrial<br>2,500 | Sites passing | Inside the reserve? | Passes five? |
| Today (valve shut) | 0 | 825 | 1903 | 1366 | 623 | 801 | 1114 | 3 | Yes | - |
| Valve still shut + CIP-1 | 757000 | 1218 | 1833 | 1366 | 671 | 806 | 1115 | 3 | No | - |
| Valve still shut + CIP-8 | 390000 | 834 | 1921 | 1368 | 626 | 811 | 1118 | 3 | Yes | - |
| Valve | 9500 | 1330 | 1993 | 1377 | 698 | 806 | 1127 | 3 | Yes | - |
| Valve + CIP-5 | 175500 | 1330 | 2046 | 1381 | 698 | 807 | 1206 | 3 | Yes | - |
| Valve + CIP-4 | 188500 | 1382 | 1993 | 1377 | 760 | 806 | 1127 | 3 | Yes | - |
| Valve + CIP-6 | 203500 | 1330 | 1993 | 1377 | 698 | 1174 | 1127 | 4 | Yes | - |
| Valve + CIP-3 | 237500 | 1403 | 1993 | 1377 | 788 | 806 | 1127 | 3 | Yes | - |
| Valve + CIP-7 | 304500 | 1353 | 2005 | 1380 | 699 | 1511 | 1709 | 4 | Yes | - |
| Valve + CIP-2 | 391500 | 1292 | 1993 | 1377 | 909 | 807 | 1127 | 3 | Yes | - |
| Valve + CIP-8 | 399500 | 1567 | 2064 | 1385 | 721 | 827 | 1137 | 4 | Yes | - |
| Valve + CIP-1 | 766500 | 1655 | 2041 | 1378 | 707 | 810 | 1130 | 4 | No | - |
| Valve + CIP-4 + CIP-5 | 354500 | 1381 | 2046 | 1382 | 761 | 807 | 1206 | 3 | Yes | - |
| Valve + CIP-5 + CIP-6 | 369500 | 1330 | 2046 | 1381 | 698 | 1176 | 1206 | 4 | Yes | - |
| Valve + CIP-4 + CIP-6 | 382500 | 1382 | 1993 | 1377 | 760 | 1175 | 1127 | 4 | Yes | - |
| Valve + CIP-3 + CIP-5 | 403500 | 1403 | 2046 | 1382 | 788 | 807 | 1206 | 3 | Yes | - |
| Valve + CIP-3 + CIP-4 | 416500 | 1492 | 1993 | 1377 | 934 | 807 | 1127 | 3 | Yes | - |
| Valve + CIP-3 + CIP-6 | 431500 | 1403 | 1993 | 1377 | 788 | 1175 | 1127 | 4 | Yes | - |
| Valve + CIP-5 + CIP-7 | 470500 | 1355 | 2047 | 1382 | 699 | 1568 | 1802 | 4 | Yes | - |
| Valve + CIP-4 + CIP-7 | 483500 | 1404 | 2005 | 1380 | 761 | 1511 | 1710 | 4 | Yes | - |
| Valve + CIP-6 + CIP-7 | 498500 | 1355 | 2007 | 1380 | 699 | 1796 | 1880 | 4 | Yes | - |
| Valve + CIP-3 + CIP-7 | 532500 | 1425 | 2005 | 1380 | 789 | 1511 | 1710 | 4 | Yes | - |
| Valve + CIP-2 + CIP-5 | 557500 | 1292 | 2046 | 1382 | 909 | 808 | 1206 | 3 | Yes | - |
| Valve + CIP-5 + CIP-8 | 565500 | 1567 | 2124 | 1389 | 721 | 828 | 1218 | 4 | Yes | - |
| Valve + CIP-2 + CIP-4 | 570500 | 1346 | 1993 | 1377 | 967 | 807 | 1127 | 3 | Yes | - |
| Valve + CIP-4 + CIP-8 | 578500 | 1626 | 2064 | 1385 | 786 | 827 | 1137 | 4 | Yes | - |
| Valve + CIP-2 + CIP-6 | 585500 | 1292 | 1993 | 1377 | 909 | 1176 | 1127 | 4 | Yes | - |
| Valve + CIP-6 + CIP-8 | 593500 | 1567 | 2064 | 1385 | 721 | 1228 | 1137 | 5 | Yes | Yes |
| Valve + CIP-4 + CIP-5 + CIP-6 | 548500 | 1381 | 2046 | 1382 | 761 | 1177 | 1206 | 4 | Yes | - |
| Valve + CIP-3 + CIP-4 + CIP-5 | 582500 | 1491 | 2046 | 1382 | 936 | 808 | 1206 | 3 | Yes | - |
| Valve + CIP-3 + CIP-5 + CIP-6 | 597500 | 1403 | 2046 | 1382 | 788 | 1177 | 1206 | 4 | Yes | - |
| Valve + CIP-3 + CIP-4 + CIP-6 | 610500 | 1492 | 1993 | 1377 | 934 | 1176 | 1127 | 4 | Yes | - |
| Valve + all eight projects | 2600500 | 2043 | 2204 | 1394 | 1230 | 1970 | 2069 | 5 | No | - |
| Green = meets the needed flow. Only one combination inside the reserve passes five of the six. Nothing on the list gets the industrial park to 2,500. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Supply check**

| Supply check: can the town meet max day with its largest source down? |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rates are what the wells make now (Wells sheet), pumping 24 hours. New sources at their stated rate. |   |   |   |   |   |   |   |   |   |   |   |   |
| Max day, design (gpd) | 574560 |   |   |   |   |   |   |   |   |   |   |   |
| Average day, design (gpd) | 335160 |   |   |   |   |   |   |   |   |   |   |   |
| Option | Well 1 | Well 2 | Well 3 | Well 4 | Well 5 | New source | Total (gpm) | Largest loss (gpm) | Firm (gpm) | Firm (gpd) | Margin (gpd) | Enough? |
| S1 Retire Well 4 | 90.4 | 147 | 89.5 | 0 | 102.6 | 0 | 429.5 | 147 | 282.5 | 406800 | -167760 | No |
| S2 GAC at Well 4, new pump | 90.4 | 147 | 89.5 | 155 | 102.6 | 0 | 584.5 | 155 | 429.5 | 618480 | 43920 | Yes |
| S3 New Well 6 at ballpark | 90.4 | 147 | 89.5 | 0 | 102.6 | 120 | 549.5 | 147 | 402.5 | 579600 | 5039.99 | Yes |
| S4 Buy from Moccasin Creek | 90.4 | 147 | 89.5 | 0 | 102.6 | 150 | 579.5 | 150 | 429.5 | 618480 | 43920 | Yes |
| S5 Blend Well 4 into Well 1 | 90.4 | 147 | 89.5 | 150.7 | 102.6 | 0 | 580.2 | 241.1 | 339.1 | 488304 | -86256 | No |
| S6 Do nothing (no treatment) | 90.4 | 147 | 89.5 | 150.7 | 102.6 | 0 | 580.2 | 150.7 | 429.5 | 618480 | 43920 | Yes |
| S5: Wells 1 and 4 become one source. If the Well 1 house is down, Well 4 cannot run either.  S1 with every well running is about 618,000 gpd, but that leaves nothing for a breakdown. The draft figure of 749,000 gpd used the 2016 rated flows. |   |   |   |   |   |   |   |   |   |   |   |   |
| How much room is in the recommended plan |   |   |   |   |   |   |   |   |   |   |   |   |
| Cushion with Well 4 down (gpm) | 30.5 |   | Fox Run phases 2+3 on max day (gpd) |   |   |   | 50400 |   |   |   |   |   |
| Wells 1+3 lost in 2025 (gpm) | 18.2 |   | Would they fit in the margin? |   |   |   | No |   |   |   |   |   |
| Years of cushion at that rate | 1.6758 |   |   |   |   |   |   |   |   |   |   |   |
| Firm if the Well 4 pump is NOT replaced (gpd) | 591120 |   |   |   |   |   |   |   |   |   |   |   |
| Old pump through a dirty bed (gpm) | 128 |   |   |   |   |   |   |   |   |   |   |   |
| With the old pump Well 4 drops to about 128 gpm as the beds load up (140 clean). Well 2 is then the largest loss. The design flow for the vessels is 155 gpm, so the pump has to change. |   |   |   |   |   |   |   |   |   |   |   |   |
| 72-hour model runs (conventions rev. 4: start at 26 and 21 ft, pass if both tanks are no lower at hour 72 than hour 24 and never under 371 ft) |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Demand | Tank 1 hr 24 (ft) | Tank 1 hr 72 (ft) | Tank 1 lowest (ft) | Tank 2 hr 24 (ft) | Tank 2 hr 72 (ft) | Tank 2 lowest (ft) | First hour under 371 | Pass? | Most hours/day, any well |   |   |
| S2 recommended, Well 4 down  (STANDARD RUN) | Max day | 377.88 | 378.25 | 376.2 | 376.17 | 376.55 | 375.12 | never | Yes | 21.8 |   |   |
| S2 recommended, Well 2 down | Max day | 378.09 | 378.41 | 376.34 | 377.62 | 377.94 | 376.44 | never | Yes | 21.4 |   |   |
| S2, valve open but no new mains, Well 4 down | Max day | 378.12 | 378.38 | 376.27 | 376.24 | 376.51 | 375.31 | never | Yes | 21.9 |   |   |
| S1 retire Well 4, Well 2 down | Max day | 368.41 | empty | 360.02 | 367.81 | empty | 360.09 | 18.8 | No | 23 |   |   |
| S1 retire Well 4, all others run | Max day | 377.88 | 378.25 | 376.2 | 376.17 | 376.55 | 375.12 | never | Yes | 21.8 |   |   |
| S3 new Well 6, Well 2 down | Max day | 375.88 | 378.09 | 374.5 | 375.34 | 377.58 | 374.46 | never | Yes | 22.8 |   |   |
| S4 Moccasin Creek supply down | Max day | 377.88 | 378.25 | 376.2 | 376.17 | 376.55 | 375.12 | never | Yes | 21.8 |   |   |
| S5 blend, Well 1 house down | Max day | 371.7 | 364.59 | 363.71 | 370.71 | 363.5 | 362.98 | 20.5 | No | 23 |   |   |
| S2, Well 4 down, Wells 1+3 another 10% weaker | Max day | 376.65 | 377.35 | 375.19 | 375.09 | 375.8 | 374.18 | never | Yes | 22.4 |   |   |
| S2, Well 4 down, Wells 1+3 another 20% weaker | Max day | 375.43 | 376.16 | 374.16 | 374.01 | 374.75 | 373.21 | never | Yes | 22.9 |   |   |
| Today, Well 4 resting, average day with Fox Run | Average | 380.27 | 380.41 | 378.8 | 379.22 | 379.38 | 378.71 | never | Yes | 18.9 |   |   |
| Today, Wells 4 and 2 both off, highest cool-season day (351,000 gpd, Oct-Apr) | 351,000 | 380.45 | 380.38 | 378.26 | 379.03 | 378.96 | 378.35 | never | Steady, within 0.1 ft | 20.6 |   |   |
| S1 runs a tank dry at hour 44. Levels are water surface elevation in feet. Minimum counts from hour 0. Wells run on the updated controls in the model file. With the old staggered stop levels the standard run passed by only 0.04 ft, which is why Wells 1, 3 and 5 now stop at 28.2 ft like Well 2. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 72-hour levels**

| 72-hour max day runs, hour by hour |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Water surface, ft. Both runs start at 381.0 ft (26 ft in Tank 1, 21 ft in Tank 2). Standard: largest source out of service. |   |   |   |   |   |   |   |   |   |   |
| Hour | S2 Tank 1 | S2 Tank 2 | S1 Tank 1 | S1 Tank 2 | Floor | Demand (gpm) | S2 Well 1 | S2 Well 2 | S2 Well 3 | S2 Well 5 |
| 0 | 381 | 381 | 381 | 381 | 371 | 207 | 91 | 146 | 89 | 102 |
| 1 | 382.56 | 381.34 | 381.59 | 381.07 | 371 | 180 | 90 | 145 | 89 | 101 |
| 2 | 382.16 | 381.87 | 382.08 | 381.42 | 371 | 168 | 0 | 0 | 0 | 0 |
| 3 | 381.18 | 381.43 | 382.57 | 381.86 | 371 | 172 | 0 | 0 | 0 | 0 |
| 4 | 380.44 | 380.75 | 383.02 | 382.3 | 371 | 207 | 0 | 0 | 0 | 0 |
| 5 | 379.63 | 379.96 | 382.79 | 382.55 | 371 | 319 | 0 | 148 | 0 | 0 |
| 6 | 379.22 | 379.17 | 381.02 | 381.64 | 371 | 511 | 0 | 149 | 0 | 104 |
| 7 | 378.52 | 378.27 | 378.73 | 380.01 | 371 | 646 | 92 | 149 | 0 | 104 |
| 8 | 377.78 | 377.26 | 377.38 | 378.34 | 371 | 579 | 93 | 150 | 91 | 105 |
| 9 | 377.37 | 376.56 | 376.43 | 376.96 | 371 | 487 | 93 | 150 | 92 | 105 |
| 10 | 377.32 | 376.25 | 375.87 | 375.97 | 371 | 431 | 93 | 150 | 92 | 105 |
| 11 | 377.43 | 376.22 | 375.45 | 375.28 | 371 | 407 | 93 | 150 | 92 | 105 |
| 12 | 377.61 | 376.31 | 375.05 | 374.76 | 371 | 411 | 93 | 150 | 91 | 105 |
| 13 | 377.73 | 376.42 | 374.58 | 374.27 | 371 | 391 | 93 | 150 | 91 | 105 |
| 14 | 377.94 | 376.6 | 374.21 | 373.86 | 371 | 375 | 93 | 150 | 91 | 105 |
| 15 | 378.22 | 376.84 | 373.9 | 373.52 | 371 | 387 | 93 | 149 | 91 | 104 |
| 16 | 378.42 | 377.05 | 373.52 | 373.15 | 371 | 439 | 92 | 149 | 91 | 104 |
| 17 | 378.36 | 377.08 | 372.89 | 372.61 | 371 | 543 | 93 | 149 | 91 | 104 |
| 18 | 377.84 | 376.73 | 371.75 | 371.72 | 371 | 618 | 93 | 150 | 91 | 105 |
| 19 | 377.02 | 376.08 | 370.3 | 370.55 | 371 | 591 | 93 | 151 | 92 | 105 |
| 20 | 376.41 | 375.47 | 369.12 | 369.38 | 371 | 511 | 94 | 151 | 92 | 106 |
| 21 | 376.2 | 375.13 | 368.4 | 368.43 | 371 | 419 | 94 | 151 | 92 | 106 |
| 22 | 376.4 | 375.14 | 368.1 | 367.83 | 371 | 327 | 94 | 151 | 92 | 105 |
| 23 | 376.97 | 375.52 | 368.12 | 367.65 | 371 | 251 | 93 | 150 | 92 | 105 |
| 24 | 377.88 | 376.17 | 368.41 | 367.81 | 371 | 207 | 93 | 149 | 91 | 104 |
| 25 | 378.94 | 377.01 | 368.87 | 368.15 | 371 | 180 | 92 | 148 | 91 | 104 |
| 26 | 380.07 | 377.97 | 369.43 | 368.61 | 371 | 168 | 91 | 147 | 90 | 103 |
| 27 | 381.2 | 378.99 | 370.01 | 369.14 | 371 | 172 | 91 | 146 | 89 | 102 |
| 28 | 382.26 | 380.03 | 370.55 | 369.67 | 371 | 207 | 90 | 145 | 89 | 102 |
| 29 | 383.09 | 380.97 | 370.88 | 370.09 | 371 | 319 | 90 | 145 | 88 | 101 |
| 30 | 382.03 | 381.35 | 370.67 | 370.12 | 371 | 511 | 0 | 0 | 0 | 0 |
| 31 | 379.29 | 380.03 | 369.63 | 369.43 | 371 | 646 | 0 | 149 | 0 | 0 |
| 32 | 378.32 | 378.56 | 367.99 | 368.23 | 371 | 579 | 93 | 149 | 91 | 104 |
| 33 | 378.17 | 377.62 | 366.9 | 367.1 | 371 | 487 | 93 | 149 | 91 | 104 |
| 34 | 378.21 | 377.22 | 366.32 | 366.25 | 371 | 431 | 93 | 149 | 91 | 104 |
| 35 | 378.34 | 377.16 | 365.93 | 365.65 | 371 | 407 | 92 | 149 | 91 | 104 |
| 36 | 378.51 | 377.24 | 365.58 | 365.21 | 371 | 411 | 92 | 149 | 91 | 104 |
| 37 | 378.63 | 377.33 | 365.18 | 364.79 | 371 | 391 | 92 | 149 | 91 | 104 |
| 38 | 378.83 | 377.5 | 364.87 | 364.44 | 371 | 375 | 92 | 149 | 91 | 104 |
| 39 | 379.09 | 377.74 | 364.62 | 364.17 | 371 | 387 | 92 | 148 | 91 | 104 |
| 40 | 379.28 | 377.94 | 364.31 | 363.86 | 371 | 439 | 92 | 148 | 91 | 104 |
| 41 | 379.22 | 377.96 | 363.75 | 363.38 | 371 | 543 | 92 | 148 | 91 | 104 |
| 42 | 378.69 | 377.6 | 362.68 | 362.55 | 371 | 618 | 92 | 149 | 91 | 104 |
| 43 | 377.85 | 376.93 | 361.29 | 361.44 | 371 | 591 | 93 | 150 | 91 | 105 |
| 44 | 377.24 | 376.31 | 360.17 | 360.33 | 371 | 511 | 93 | 150 | 92 | 105 |
| 45 | 377.03 | 375.96 |   |   | 371 | 419 | 93 | 150 | 92 | 105 |
| 46 | 377.21 | 375.97 |   |   | 371 | 327 | 93 | 150 | 92 | 105 |
| 47 | 377.78 | 376.34 |   |   | 371 | 251 | 93 | 150 | 91 | 104 |
| 48 | 378.67 | 376.98 |   |   | 371 | 207 | 92 | 149 | 91 | 104 |
| 49 | 379.72 | 377.81 |   |   | 371 | 180 | 92 | 148 | 90 | 103 |
| 50 | 380.84 | 378.76 |   |   | 371 | 168 | 91 | 147 | 90 | 102 |
| 51 | 381.96 | 379.78 |   |   | 371 | 172 | 90 | 146 | 89 | 102 |
| 52 | 383.01 | 380.81 |   |   | 371 | 207 | 90 | 145 | 88 | 101 |
| 53 | 381.47 | 381.27 |   |   | 371 | 319 | 0 | 0 | 0 | 0 |
| 54 | 379.71 | 380.34 |   |   | 371 | 511 | 0 | 0 | 0 | 0 |
| 55 | 378.78 | 379.05 |   |   | 371 | 646 | 92 | 149 | 0 | 104 |
| 56 | 378.07 | 377.84 |   |   | 371 | 579 | 93 | 150 | 91 | 105 |

… (16 more rows in the original file)

(1 chart on this sheet)

**Sheet: Option costs**

| Well 4 options: capital, yearly cost and 20-year present worth |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 3 percent, 20 years, no inflation, no salvage (conventions rev. 4). Draft figures are from the Town spreadsheet unless noted. |   |   |   |   |   |   |
| Interest rate | 0.03 |   |   |   |   |   |
| Years | 20 |   |   |   |   |   |
| Present worth factor | 14.8775 |   |   |   |   |   |
|   | S1 Retire | S2 GAC | S3 New Well 6 | S4 Buy water | S5 Blend | S6 Nothing |
| Capital, draft sheet | 35000 | 985000 | 780000 | 610000 | 340000 | 0 |
| Add: Well 4 pump and motor with VFD | 0 | 45000 | 0 | 0 | 0 | 0 |
| Add: booster station for low RWA pressure | 0 | 0 | 0 | 185000 | 0 | 0 |
| Add: chemical feed to handle chloramine | 0 | 0 | 0 | 95000 | 0 | 0 |
| Capital, total | 35000 | 1030000 | 780000 | 890000 | 340000 | 0 |
| Added O&amp;M per year, draft sheet | 0 | 71000 | 22000 | 0 | 9000 | 0 |
| Water purchase per year, contract minimum | 0 | 0 | 0 | 146456 | 0 | 0 |
| Yearly cost, total | 0 | 71000 | 22000 | 146456 | 9000 | 0 |
| Present worth of yearly cost | 0 | 1,056,300.72 | 327304 | 2,178,899.18 | 133897 | 0 |
| 20-year present worth | 35000 | 2,086,300.72 | 1,107,304.45 | 3,068,899.18 | 473897 | 0 |
| Meets the PFAS limit? | Yes | Yes | No | Yes | No | No |
| Enough water with largest source down? | No | Yes | Yes | Yes | No | Yes |
| Acceptable? | No | Yes | No | Yes | No | No |
| Capital the grant can pay | 0 | 1030000 | 0 | 890000 | 0 | 0 |
| Town pays each year | 0 | 71000 | 22000 | 146456 | 9000 | 0 |
| Per account per month (1,256 accounts) | 0 | 4.7107 | 1.4597 | 9.7171 | 0.5971 | 0 |
| Inputs |   |   |   |   |   |   |
| Item | Value | Source |   |   |   |   |
| RWA minimum purchase (gpd) | 75000 | Offer letter. Billed whether taken or not |   |   |   |   |
| RWA rate (\$ per 1,000 gal) | 5.35 | Offer letter, FY2026, reviewed each July |   |   |   |   |
| Accounts | 1256 | Billing sheet |   |   |   |   |
| State grant offer, no match | 1250000 | Offer EC-25-0417 |   |   |   |   |
| Well 4 average use 2025 (gpd) | 88107 | Daily log |   |   |   |   |
| Why options S3, S5 and S6 fail the limit, and why S4 needs extra equipment |   |   |   |   |   |   |
| S3: the ballpark test well already shows PFOS 5.6 ng/L, over 4.0. It draws from the same depth as Well 4. |   |   |   |   |   |   |
| S5: 4.4 ng/L at the flows the wells really make (PFAS sheet). It also ties two wells together, so one breakdown takes out both. |   |   |   |   |   |   |
| S6: the limit applies at the well house, not at a tap across town. |   |   |   |   |   |   |
| S4 pressure: the RWA reads 41 psi at 150 gpm, gauge at 236 ft. That is 331 ft of head. The town runs at about 384 ft there with 150 gpm coming in. Water will not flow in without a booster that lifts it about 53 ft. |   |   |   |   |   |   |
| S4 chemistry: RWA water carries chloramine (2.9 mg/L). The town uses free chlorine. Mixed without control, the two cancel and leave little or no disinfectant. One feed station is the least that would be needed. |   |   |   |   |   |   |
| S4 is shown at its best: minimum purchase only, nothing for running the booster or for closing Well 4 (\$35,000). Buying all of what Well 4 made in 2025 would cost about \$172,000 a year. |   |   |   |   |   |   |
| S2 not priced: extra pumping power for the vessels (under \$1,000 a year) and building heat. Both too small to change the ranking. |   |   |   |   |   |   |
| S2: the draft says capital and O&amp;M cover everything in the vendor proposal and the 20 percent contingency. The vendor left out changes to the well pump, so the \$45,000 bid price for pump, motor and VFD is added. |   |   |   |   |   |   |
| Who pays |   |   |   |   |   |   |
| Work | Cost | State grant | Mains reserve | Water rates, yearly |   |   |
| GAC at Well 4, with building and engineering | 985000 | 985000 | 0 | 0 |   |   |
| Well 4 pump and motor with VFD | 45000 | 45000 | 0 | 0 |   |   |
| Valve V-062, School Loop Rd | 9500 | 0 | 9500 | 0 |   |   |
| East tank line 12 in | 390000 | 0 | 390000 | 0 |   |   |
| Millrace Dr 8 in | 194000 | 0 | 194000 | 0 |   |   |
| GAC operation and carbon changeouts | 0 | 0 | 0 | 71000 |   |   |
| Total | 1623500 | 1030000 | 593500 | 71000 |   |   |
| Available |   | 1250000 | 615000 |   |   |   |
| Left over |   | 220000 | 21500 |   |   |   |
| Grant money left over goes back to the State. It cannot be moved to mains. |   |   |   |   |   |   |

**Sheet: Model changes**

| What changed in the model |   |   |   |
|---|---|---|---|
| CorbettMill\_2016.inp to CorbettMill\_2026.inp. The 2016 file is untouched. |   |   |   |
| Item | 2016 | 2026 | Why |
| Demands | 0.268 MGD | 0.315 MGD by node, plus Fox Run | 2025 billing by node scaled to 2025 production |
| J-308 (Fox Run) | No growth | +14.0 gpm, second demand category | 96 lots x 210 gpd, signed allocation |
| Cast iron pipe, 22 pipes | C = 100 | C = 70 | Calibration |
| AC, PVC, DI pipe | 130 / 140 / 130 | No change | Calibration confirms them |
| P-406 School Loop Rd | Open | Open | Found shut in calibration. Shown open because the plan opens it. Close it to see today |
| P-002 East tank line | 8 in | 12 in, C = 130 | CIP-8 |
| P-505 Millrace Dr | 6 in | 8 in, C = 130 | CIP-6 |
| Well 1 curve | 140 gpm at 236 ft | 93 gpm at 236 ft | SCADA shows 90 gpm |
| Well 3 curve | 125 gpm at 241 ft | 91 gpm at 241 ft | SCADA shows 90 gpm |
| Well 4 curve | 155 gpm at 240 ft | 155 gpm at 278 ft | New pump. Adds 32 ft for the vessels at 14 psi, the rest is line loss at full flow |
| J-W4 and GAC-4 | None | New node and throttle valve, setting 672 | GAC vessels. 14 psi at 155 gpm, varies with flow squared. Clean bed setting is 288 |
| Well 4 controls | On 18.6, off 22.6 (Tank 2) | On 19.5, off 22.4 | SCADA |
| Wells 5, 1, 3 stop levels | 27.6 / 27.0 / 26.6 (Tank 1) | 28.2 for all | So the wells keep running until the tanks recover on max day with Well 4 down |
| Wells 5, 1, 3 start levels | 23.9 / 23.2 / 22.4 | 24.2 / 23.8 / 23.4 | Same. Operators rotate which well leads; the levels stay with the lead order |
| Tank starting levels | 24 and 20 ft | 26 and 21 ft | Conventions, 72-hour run |
| Not changed |   |   | Elevations, lengths, IDs, pattern, pumping levels, Wells 2 and 5 |

**Sheet: Assumptions**

| Assumptions, checks and open items |   |
|---|---|
| 1 | Fire flow passes only if every node in town holds 20 psi, not just the fire hydrant. The conventions say 20 psi and do not say where. This is the safer reading and it drives the East tank line. |
| 2 | Max day is July 10, 2025, 540,000 gallons. August 19 (712,000) was a main break. |
| 3 | Wells are counted at what SCADA shows, not their 2016 rating. |
| 4 | Fox Run phase 1 is fully built. Phases 2 and 3 are not counted. They would need a new supply check. |
| 5 | The Chief's times are daylight time. SCADA is standard time. One hour apart. |
| 6 | Valve V-062 is the one that is shut. The tests prove the pipe is blocked between J-305 and J-306. The repair record points to V-062. It has not been dug up. |
| 7 | PFAS averages treat results below 4.0 ng/L as zero, per 40 CFR 141.903. The State should confirm. EPA has said it plans to move the compliance date from 2029 to 2031; check where that stands. |
| 8 | The Town figure of \$985,000 for GAC includes building, piping, site work, engineering and 20 percent contingency. Not checked line by line. |
| 9 | The new Well 4 pump is 155 gpm at 278 ft, sized for dirty beds. Pressure at the vessels is about 77 psi running and about 117 psi if the valve beyond them is shut (assumes a standard curve shape). Vessels are rated 125 psi. The designer should confirm with the real pump curve and add a relief valve. |
| 10 | Mains costs use the 2025 bid unit prices in the Town sheet, described as all in. |
| 11 | The model runs were made with a Python solver that uses the same equations as EPANET (Hazen-Williams, EPANET one-point pump curves, tank level controls). It reproduces the published EPANET Net1 example, first time step, to 0.01 psi at all nine nodes. EPANET itself was not available. Open the .inp … |

## CorbettMill\_Memo\_Well4\_FireFlow.docx

[Open the file](output/CorbettMill_Memo_Well4_FireFlow.docx) · Word document, 231 KB

**To:** Clyde Nguyen, Town Manager, and the Corbett Mill Town Council  
**From:** Longleaf Small Systems Co-op, Engineering  
**Date:** February 27, 2026, for the March 9 council meeting

#### What we recommend

- **Keep Well 4 and filter it.** Put carbon filters and a new pump at the well. It costs \$1,030,000 and the State grant can pay all of it.

- **Open the shut valve on School Loop Road now.** The hydrant tests show that main is blocked. This is the biggest single reason the school tested poorly, and it costs about \$9,500 to fix.

- **Then build two mains:** a 12-inch East tank line (\$390,000), then an 8-inch main on Millrace Drive (\$194,000). Old Stage Road is not the right project.

This gets five of the Chief’s six sites to the flow he asked for, with no borrowing. The new cost to customers is about \$71,000 a year to run the filters, which the grant will not pay. That is about \$4.70 per account per month.

**Table 1. What it costs and which pot pays**

| **Work**                                            | **Cost**        | **State grant** | **Mains reserve** | **Water rates**     |
|-----------------------------------------------------|-----------------|-----------------|-------------------|---------------------|
| Filters, building, piping and engineering at Well 4 | \$985,000       | \$985,000       |                   |                     |
| New Well 4 pump, motor and drive                    | \$45,000        | \$45,000        |                   |                     |
| Step 1. Valve, School Loop Road                     | \$9,500         |                 | \$9,500           |                     |
| Step 2. East tank line, 12-inch, 1,900 ft           | \$390,000       |                 | \$390,000         |                     |
| Step 3. Millrace Drive, 8-inch, 1,215 ft            | \$194,000       |                 | \$194,000         |                     |
| Running the filters, carbon changeouts              | \$71,000 a year |                 |                   | \$71,000 a year     |
| **Total**                                           |                 | **\$1,030,000** | **\$593,500**     | **\$71,000 a year** |
| Available                                           |                 | \$1,250,000     | \$615,000         |                     |
| Left                                                |                 | \$220,000       | \$21,500          |                     |

The \$220,000 left in the grant is room for overruns at Well 4. Whatever is not used goes back to the State. It cannot be moved to mains.

#### Well 4

##### One well is over the limit, not two

The federal limit is 4.0 ng/L (parts per trillion) each for PFOS and PFOA. It is judged on the average of the last four quarters, at each well. **Well 4 is over**: its PFOS averages 7.0. **Well 2 is not**: its PFOA averages 2.2, because the federal rule counts any result under 4.0 as zero. But it is close. A plain average of the same four results is 4.1. Keep sampling Well 2 every quarter.

##### Why the town cannot just shut Well 4 off

The State will want to see that the town can get through its hottest day with its biggest well broken down. That day is 574,600 gallons: 540,000 on July 10 last year, plus the 96 approved Fox Run lots. We did not use August 19, because that was the main break.

The draft counted 520 gpm from the other four wells. They now make 430. Wells 1 and 3 are down about a third from their ratings, to 90 gpm each. Without Well 4, and with Well 2 down, the town can make 406,800 gallons a day. That is 168,000 short, and a tank runs dry on the second day (Figure 1). With Well 4 filtered, the town can make 618,500 with its biggest well down.

**Figure 1. Three hottest-day runs back to back, biggest well out of service**

(picture: Line chart of the lower tank level over 72 hours. With the plan the level stays above 371 feet. With Well 4 retired it falls below 371 feet at hour 19 and runs dry at hour 44.)

**What council can do now.** Well 4 can rest from October through April, when the busiest day last year was 351,000 gallons. The other wells cover that even if Well 2 fails. Keep Well 4 ready to run, and bring it back for the summer until the filters are in.

##### The options

**Table 2. Well 4 options, 20-year cost at 3 percent**

| **Option**                  | **Meets the limit?** | **Enough water?** | **Build cost**  | **Yearly cost** | **20-year cost** |
|-----------------------------|----------------------|-------------------|-----------------|-----------------|------------------|
| S1 Retire Well 4            | Yes                  | No                | \$35,000        | \$0             | \$35,000         |
| **S2 Filter Well 4**        | **Yes**              | **Yes**           | **\$1,030,000** | **\$71,000**    | **\$2,086,000**  |
| S3 New well at the ballpark | No                   | Yes, barely       | \$780,000       | \$22,000        | \$1,107,000      |
| S4 Buy from Moccasin Creek  | Yes                  | Yes               | \$890,000       | \$146,500       | \$3,069,000      |
| S5 Blend with Well 1        | No                   | No                | \$340,000       | \$9,000         | \$474,000        |
| S6 Do nothing               | No                   | Yes               | \$0             | \$0             | \$0              |

- **S2, filters.** The draft left out one thing. Clean filters take 6 psi and dirty ones take 14. The old pump would fall from 151 to about 128 gpm, so we added \$45,000 for a new one. The grant letter allows pumps the treatment needs.

- **S3, new well.** The ballpark test well already shows PFOS of 5.6. It draws from the same depth as Well 4, about 1,100 feet away.

- **S4, buying water.** It works, but costs about \$1 million more over 20 years. We added \$280,000 to the draft. Moccasin Creek’s pressure is too low to enter our system without a booster station (\$185,000). Its water carries chloramine, which cancels our free chlorine unless treated at the connection (\$95,000). The yearly cost is the minimum purchase, billed whether we use it or not, and the grant cannot pay it.

- **S5, blending.** The draft used Well 1 at 140 gpm. It makes 90, so the blend comes to 4.4, over the limit. It also means one breakdown takes out both wells.

- **S6, letting it blend in the pipes.** The limit applies where each well enters the system, not across town. Homes near Well 4 get its water straight.

##### Watch Wells 1 and 3

With Well 4 down, the plan has about 30 gpm to spare. Wells 1 and 3 together lost 18 gpm last year. At that rate the cushion is gone in under two years, about when the filters start up. Have both wells pulled and tested this year. If they only need pumps, the bid price is \$45,000 each, and that money is **not in this plan**. Fox Run phases 2 and 3 would not fit in the cushion either. Do not sign water allocations for them yet.

#### Fire flow

##### The valve at the culvert

We matched the model to all ten of the Chief’s tests, within 1 psi. It only works with School Loop Road shut between the school and Pecan Grove Road. With it open, the model misses by up to 8 psi. A contractor worked a valve there (V-062) during the March 2023 culvert repair, and it was paved over in 2024. Records say it is open. We believe it was never reopened. That cuts the school off from the East tank.

**Dig it up before spending anything on mains.** When it is open, repeat tests 2 and 3. Pressure should hold near 45 psi, where it fell to 41 and 37 in October. If the valve turns out to be open already, stop and call us, because the tank line depends on this.

**Table 3. The Chief’s six sites: flow available on a hot day (gpm)**

| **Site**             | **Needed** | **Today** | **Valve open** | **Valve and both mains** | **Answer to the Chief**  |
|----------------------|------------|-----------|----------------|--------------------------|--------------------------|
| Elementary school    | 1,500      | 825       | 1,330          | 1,567                    | Yes, after steps 1 and 2 |
| Main Street block    | 1,500      | 1,903     | 1,993          | 2,064                    | Yes, already             |
| Autumn Grove Nursing | 1,000      | 1,366     | 1,377          | 1,385                    | Yes, already             |
| Ridge Road crest     | 500        | 623       | 698            | 721                      | Yes, already             |
| Millrace Apartments  | 1,000      | 801       | 806            | 1,228                    | Yes, after step 3        |
| Industrial park      | 2,500      | 1,114     | 1,127          | 1,137                    | No                       |

These flows leave at least 20 psi at **every** point in town, not just at the fire. That matters at the school. With only the valve open, the school hydrant itself could give 1,500 gpm, but homes near the top of Ridge Road would fall to 17 psi. Below 20, dirty water can be pulled back into the mains.

**Figure 2. The plan. Green sites get the needed flow once all three steps are done**

(picture: Schematic map of the water system showing the shut valve on School Loop Road, the East tank line, Millrace Drive, Well 4 and the six fire flow sites. All sites pass except the industrial park.)

##### Why these mains and not Old Stage Road

- **Old Stage Road, \$757,000.** It is \$142,000 more than the reserve. With the valve still shut, it would get the school only to 1,218 gpm. With the valve open it would work, but the tank line does the same job for about half the money.

- **East tank line, \$390,000.** Once the valve is open, the school draws on the East tank, and the 8-inch line from that tank is the next tight spot. A 12-inch line gets the school to 1,567 gpm. A 10-inch line falls just short.

- **Millrace Drive, \$194,000.** This is the lowest-cost fix for the apartments.

- **Ridge Road, \$382,000 (the school board’s request).** It makes the school slightly worse, because more water is pulled over the hill and the crest loses pressure sooner.

We ran every combination of projects on the draft list that fits the reserve. This is the only one that serves five sites.

**The industrial park is a no.** Even all eight projects, \$2.6 million, reach only 2,069 gpm. A two-hour fire at 2,500 gpm would also take 300,000 of the 400,000 gallons in the two tanks. The owner should look at sprinklers, or a private tank and fire pump. If new mains money comes in, the link from Industrial Drive to Millrace Drive (\$295,000) is next. It would lift the park to roughly 1,700 gpm.

**Building them.** Each of these mains is the only feed to what it serves: one to the East tank, the other to the apartments. Lay the new pipe beside the old one and switch over in cool weather. With \$21,500 to spare, bid the tank line first, and award Millrace Drive only once that price is known.

#### What we assumed

- A fire flow passes only if every point in town stays at 20 psi. If the town judged only the hydrant at the fire, the valve alone would do for the school. We do not advise that.

- PFAS results under 4.0 count as zero in the average (40 CFR 141.903). The State should confirm this, and the compliance date. It is 2029 in the rule, and EPA has said it plans to move it to 2031.

- Wells are counted at what SCADA showed in October 2025, not their 2016 ratings.

- The Chief’s test times are daylight time. SCADA stays on standard time, so we matched them one hour apart.

- Fox Run phase 1 is fully built. Phases 2 and 3 are not counted.

- Costs are the Town’s draft figures and 2025 bid prices. The filter price is a budget quote, not a bid. The \$985,000 includes 20 percent contingency.

#### How the numbers were checked

For the State reviewer. Runs follow the co-op’s modeling conventions, rev. 4. The workbook has every result.

| **Check**   | **Setup**                                                                                                                       | **Result**                                                   |
|-------------|---------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| Calibration | Ten hydrant tests, October 21 and 22, 2025, 20 readings. Only change to pipe roughness: unlined cast iron, C from 100 to 70.    | Largest error 0.8 psi. Target is 2.                          |
| Supply      | Hottest day for 72 hours, 574,600 gpd, Well 4 down. Both tanks must hold above 371 ft and not be lower at hour 72 than hour 24. | Pass. Lowest level 375.1 ft. Wells run up to 22 hours a day. |
| Fire flow   | Hottest day, tanks at 371 ft, all wells off, one fire at a time, 20 psi at every point.                                         | Five of six sites pass.                                      |
| Peak hour   | 1.62 times the hottest day, tanks at 375 ft, all wells off, 30 psi.                                                             | Pass. Lowest is 34.5 psi, Ridge Road crest.                  |

One operating change is in the model. Wells 1, 3 and 5 now keep pumping until the Depot Street tank reaches 28.2 ft, the same as Well 2. Lucas would need to reset those levels.

#### What happens next

| **When**          | **What**                                                                                                                                                                                                                                        |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| March 9           | Council accepts the grant by resolution (due April 15), picks the Well 4 filters, and approves the valve work and tank line design.                                                                                                             |
| March             | Dig up and open the valve. Repeat hydrant tests 2 and 3. Ask the State how it reads Well 2, and whether the grant could cover Well 2 if it goes over.                                                                                           |
| By June 30        | Preliminary engineering report to the State, sealed by a licensed engineer. This memo is not that report. The Moccasin Creek offer is open until the same day. Do not sign it, but keep it as a fallback until the State agrees to the filters. |
| This year         | Pull and test Wells 1 and 3. Bid the tank line, then Millrace Drive. Set the rate change for the filters.                                                                                                                                       |
| By March 31, 2028 | Well 4 work under construction contract, or the grant money is lost.                                                                                                                                                                            |

The numbers behind this memo are in CorbettMill_2026_workbook.xlsx. The model is CorbettMill_2026.inp.
