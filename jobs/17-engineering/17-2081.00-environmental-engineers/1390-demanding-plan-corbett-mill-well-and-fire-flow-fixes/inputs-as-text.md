# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CorbettMill\_2016.inp

[Open the file](inputs/CorbettMill_2016.inp) · INP file, 15 KB

```
[TITLE]
Town of Corbett Mill - Water Distribution Model
PWS ID NC 04-98-173   built 6/2016 for 2016 LWSP update  (A. Huang, Longleaf Small Systems Co-op)
Average day demand set, 0.268 MGD. Field calibration not performed (no hydrant tests available).

[JUNCTIONS]
;ID              Elev        Demand      Pattern
 J-101          252         3.12        DIURNAL         ;
 J-102          254         3.68        DIURNAL         ;
 J-103          256         2.37        DIURNAL         ;
 J-104          258         2.80        DIURNAL         ;
 J-105          250         2.72        DIURNAL         ;
 J-106          252         5.60        DIURNAL         ;
 J-107          254         5.68        DIURNAL         ;
 J-108          255         2.99        DIURNAL         ;
 J-109          247         3.13        DIURNAL         ;
 J-110          248         3.76        DIURNAL         ;
 J-111          250         3.22        DIURNAL         ;
 J-112          251         2.49        DIURNAL         ;
 J-113          249         1.40        DIURNAL         ;
 J-114          251         3.91        DIURNAL         ;
 J-115          246         4.06        DIURNAL         ;
 J-116          236         2.89        DIURNAL         ;
 J-117          257         5.10        DIURNAL         ;
 J-118          243         2.69        DIURNAL         ;
 J-119          244         3.88        DIURNAL         ;
 J-120          239         12.66       DIURNAL         ;
 J-121          238         3.42        DIURNAL         ;
 J-122          240         3.60        DIURNAL         ;
 J-201          266         3.55        DIURNAL         ;
 J-202          279         2.90        DIURNAL         ;
 J-203          284         2.74        DIURNAL         ;
 J-204          287         3.75        DIURNAL         ;
 J-205          294         3.03        DIURNAL         ;
 J-206          293         2.71        DIURNAL         ;
 J-207          272         3.01        DIURNAL         ;
 J-301          259         2.14        DIURNAL         ;
 J-302          260         3.02        DIURNAL         ;
 J-303          261         3.23        DIURNAL         ;
 J-304          264         6.51        DIURNAL         ;
 J-305          262         2.16        DIURNAL         ;
 J-306          260         2.31        DIURNAL         ;
 J-307          258         2.10        DIURNAL         ;
 J-308          256         4.31        DIURNAL         ;
 J-309          255         3.49        DIURNAL         ;
 J-310          256         3.81        DIURNAL         ;
 J-401          248         3.21        DIURNAL         ;
 J-402          244         3.58        DIURNAL         ;
 J-403          247         3.22        DIURNAL         ;
 J-404          240         13.59       DIURNAL         ;
 J-405          239         4.01        DIURNAL         ;
 J-501          243         4.13        DIURNAL         ;
 J-502          237         2.70        DIURNAL         ;
 J-503          231         3.82        DIURNAL         ;
 J-504          228         0.72        DIURNAL         ;
 J-505          238         3.90        DIURNAL         ;
 J-506          242         3.28        DIURNAL         ;

[RESERVOIRS]
;ID              Head (pumping water level, ft)
 R-1            142.0       ;Well 1 pumping level
 R-2            131.0       ;Well 2 pumping level
 R-3            137.5       ;Well 3 pumping level
 R-4            139.0       ;Well 4 pumping level
 R-5            128.0       ;Well 5 pumping level

[TANKS]
;ID              Elevation   InitLevel   MinLevel    MaxLevel    Diameter    MinVol      VolCurve
 T-1            355.0       24.0        0           30.0        33.7        0           ;Depot St tank 200k gal
 T-2            360.0       20.0        0           25.0        36.9        0           ;East tank 200k gal

[PIPES]
;ID              Node1           Node2           Length      Diameter    Roughness   MinorLoss   Status
 P-101          J-101           J-102           475         8           100         0           Open   ;
 P-102          J-102           J-103           475         8           100         0           Open   ;
 P-103          J-103           J-104           475         8           100         0           Open   ;
 P-104          J-105           J-106           475         6           100         0           Open   ;
 P-105          J-106           J-107           475         6           100         0           Open   ;
 P-106          J-107           J-108           475         6           100         0           Open   ;
 P-107          J-109           J-110           475         6           100         0           Open   ;
 P-108          J-110           J-111           475         6           100         0           Open   ;
 P-109          J-111           J-112           475         6           100         0           Open   ;
 P-110          J-101           J-105           475         8           100         0           Open   ;
 P-111          J-105           J-109           475         6           100         0           Open   ;
 P-112          J-102           J-106           475         6           100         0           Open   ;
 P-113          J-106           J-110           475         6           100         0           Open   ;
 P-114          J-103           J-107           475         6           100         0           Open   ;
 P-115          J-107           J-111           475         6           100         0           Open   ;
 P-116          J-104           J-108           475         6           100         0           Open   ;
 P-117          J-108           J-112           475         6           100         0           Open   ;
 P-118          J-113           J-105           745         8           100         0           Open   ;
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
 P-401          J-104           J-301           745         8           100         0           Open   ;
 P-402          J-301           J-302           755         8           100         0           Open   ;
 P-403          J-302           J-303           735         8           130         0           Open   ;
 P-404          J-303           J-304           1460        8           130         0           Open   ;
 P-405          J-304           J-305           1080        8           130         0           Open   ;
 P-406          J-305           J-306           1130        8           130         0           Open   ;
 P-407          J-306           J-307           940         8           130         0           Open   ;
 P-408          J-302           J-308           915         6           130         0           Open   ;
 P-409          J-308           J-403           830         6           130         0           Open   ;
 P-410          J-307           J-309           875         6           140         0           Open   ;
 P-411          J-304           J-310           890         6           140         0           Open   ;
 P-501          J-112           J-401           650         6           100         0           Open   ;
 P-502          J-401           J-402           855         6           130         0           Open   ;
 P-503          J-402           J-403           960         8           130         0           Open   ;
 P-504          J-403           J-307           1750        6           130         0           Open   ;
 P-505          J-402           J-404           1215        6           140         0           Open   ;
 P-506          J-403           J-405           830         6           140         0           Open   ;
 P-601          J-110           J-501           745         8           140         0           Open   ;
 P-602          J-501           J-502           855         8           140         0           Open   ;
 P-603          J-502           J-503           940         8           140         0           Open   ;
 P-604          J-503           J-504           995         8           140         0           Open   ;
 P-605          J-501           J-505           1145        6           140         0           Open   ;
 P-606          J-501           J-506           670         6           140         0           Open   ;
 P-607          J-506           J-112           825         6           100         0           Open   ;
 P-001          T-1             J-101           480         10          130         0           Open   ;
 P-002          T-2             J-307           1900        8           130         0           Open   ;

[PUMPS]
;ID              Node1           Node2           Parameters
 W-1            R-1             J-113           HEAD CRV-1  ;
 W-2            R-2             J-117           HEAD CRV-2  ;
 W-3            R-3             J-207           HEAD CRV-3  ;
 W-4            R-4             J-405           HEAD CRV-4  ;
 W-5            R-5             J-505           HEAD CRV-5  ;

[VALVES]

[TAGS]

[DEMANDS]

[STATUS]

[PATTERNS]
;ID              Multipliers
 DIURNAL         0.52      0.45      0.42      0.43      0.52      0.8     
 DIURNAL         1.28      1.62      1.45      1.22      1.08      1.02    
 DIURNAL         1.03      0.98      0.94      0.97      1.1       1.36    
 DIURNAL         1.55      1.48      1.28      1.05      0.82      0.63    

[CURVES]
;ID              Flow        Head    (single design point, from 2009-2014 well completion/pump records)
 CRV-1          140         236         
 CRV-2          150         247         
 CRV-3          125         241         
 CRV-4          155         240         
 CRV-5          105         250         

[CONTROLS]
 LINK W-2 OPEN IF NODE T-1 BELOW 24.6
 LINK W-2 CLOSED IF NODE T-1 ABOVE 28.2
 LINK W-5 OPEN IF NODE T-1 BELOW 23.9
 LINK W-5 CLOSED IF NODE T-1 ABOVE 27.6
 LINK W-1 OPEN IF NODE T-1 BELOW 23.2
 LINK W-1 CLOSED IF NODE T-1 ABOVE 27.0
 LINK W-3 OPEN IF NODE T-1 BELOW 22.4
 LINK W-3 CLOSED IF NODE T-1 ABOVE 26.6
 LINK W-4 OPEN IF NODE T-2 BELOW 18.6
 LINK W-4 CLOSED IF NODE T-2 ABOVE 22.6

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
 T-1             9650            10280
 T-2             16850           8000
 R-1             9100            9440
 R-2             8150            10770
 R-3             9950            11320
 R-4             13400           8020
 R-5             9500            7520

[END]
```

## DRAFT\_supply\_and\_main\_options.xlsx

[Open the file](inputs/DRAFT_supply_and_main_options.xlsx) · Excel workbook, 8 KB

**Sheet: Water supply**

| DRAFT for council - Well 4 / PFAS supply options (C. Nguyen, Jan 2026) |   |   |   |   |
|---|---|---|---|---|
| Option | What | Capital | Annual O&amp;M (added) | Notes |
| S1 | Retire Well 4. Abandon per state rules, keep house for storage | 35000 | 0 | Other four wells are rated 520 gpm. Run around the clock that is 749,000 gpd, more than double what we use. Looks like we have plenty. |
| S2 | GAC treatment at Well 4 (two vessels, building, piping, site, engineering, 20% contingency) | 985000 | 71000 | Vendor proposal is in the folder. Capital and O&amp;M here include everything in the proposal. Anything the vendor excluded on the well itself is not in here. |
| S3 | New Well 6 at the ballpark (J-402), 4-in test well already in | 780000 | 22000 | Test well says 120 gpm. Town owns the land. About 1,100 ft from Well 4. |
| S4 | Buy water from Moccasin Creek RWA, meter vault on NC 222 at J-116 | 610000 |   | Offer letter is in the folder. 150 gpm. Capital = tap fee, vault, 8" tie-in. Water purchase not added up yet. |
| S5 | Blend: raw line from Well 4 to the Well 1 house, treat and pump out together | 340000 | 9000 | (155 gpm x 7.0 ng/L) / (155 + 140 gpm) = 3.7 ng/L PFOS. Under 4.0. |
| S6 | Do nothing at the well, let the system blend it | 0 | 0 | Well 4 is about a quarter of our water so it should be under 2 by the time it gets to a tap. |

**Sheet: Mains**

| DRAFT main projects for fire flow (replace in place unless noted) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| No. | Project | Pipe IDs | Existing size | New size (in) | Length (ft) | Unit cost (\$/ft, all in) | Cost (rounded to \$1,000) | Remarks |
| CIP-1 | Old Stage Rd 12" from Pine St to the school | P-401, P-402, P-403, P-404 | 8 | 12 | 3695 | 205 | 757000 | Town priority 1. Fixes the school. |
| CIP-2 | Ridge Rd 8" from the crest (J-205) to the school | P-306, P-307 | 6 | 8 | 2385 | 160 | 382000 | School board asked for this one |
| CIP-3 | Hilltop Ln 8", J-202 to J-204 | P-303, P-304 | 6 | 8 | 1425 | 160 | 228000 |   |
| CIP-4 | Ridge Rd W 8", J-204 to J-205 | P-305 | 6 | 8 | 1120 | 160 | 179000 |   |
| CIP-5 | Elm St 8", Main to Mill | P-112, P-113 | 6 | 8 | 950 | 175 | 166000 |   |
| CIP-6 | Millrace Dr 8" to the apartments | P-505 | 6 | 8 | 1215 | 160 | 194000 |   |
| CIP-7 | NEW 8" link, Industrial Dr (J-504) to Millrace Dr (J-404) | none (new) | - | 8 | 1845 | 160 | 295000 |   |
| CIP-8 | East tank line 12", tank to J-307 | P-002 | 8 | 12 | 1900 | 205 | 390000 | Lucas asked to keep this on the list |

**Sheet: Money and unit prices**

| Water capital reserve available for mains, after audit | 615000 |
|---|---|
| State emerging contaminants grant offer | see letter |
| Borrowing | Council would rather not |
| Other unit prices (2025 bids) |   |
| Pull and replace well pump/motor with VFD, to 200 gpm, each | 45000 |
| In-line booster station, duplex 150 gpm, vault and generator, each | 185000 |
| Locate, dig up and replace 8" gate valve, each | 9500 |
| Hydrant replacement, each | 7800 |
| Rechlorination / chemical feed station, each | 95000 |
| Growth: Fox Run phase 1, 96 lots, is approved and its water allocation is signed (connects at J-308). Phases 2 and 3 (140 lots) are a concept sketch only. |   |

## GAC\_vendor\_proposal\_2601-114.pdf

[Open the file](inputs/GAC_vendor_proposal_2601-114.pdf) · PDF, 3 KB

```
Piedmont Filtration Systems, Inc.  Proposal 2601-114
Page 1
Piedmont Filtration Systems, Inc.
Budget proposal 2601-114    January 16, 2026    Valid 120 days
Corbett Mill Well 4, PFAS removal by granular activated carbon
Design basis
Item
Value
Flow
155 gpm
Arrangement
Two 8-ft diameter pressure vessels, lead-lag, with valve tree for
either order
Empty bed contact time
10 minutes per vessel, 20 minutes total at 155 gpm
Carbon
Virgin bituminous, 12x40, about 5,800 lb per vessel
Influent used
PFOS 7.0, PFOA 3.2, PFHxS 4.7 ng/L; TOC 0.6 mg/L; iron 0.08
mg/L
Treated water goal
PFOS and PFOA below 2.0 ng/L
Pressure drop, vessels and valve tree at
155 gpm
6 psi with clean beds. 14 psi at the point where a bed is
backwashed or changed.
Design pressure
125 psi
Location
After the well discharge, before chemical feed
Price
Item
Budget price
Vessels, valve tree, first carbon fill, freight, startup (3 days)
$418,000
Lead-bed changeout with reactivation of spent carbon, each
$31,500
Expected bed life, lead vessel
9 to 12 months, confirm with
rapid small-scale column test
($14,000)
Not included
Building, slab, site piping, electrical service, engineering, permits, sample analysis, disposal of
backwash water, and any change to the existing well pump or motor.
Adam Huang at Longleaf asked us to state pressure drop at full flow. It varies with about the
square of flow over this range.
Questions: Evelyn Adams, Applications Engineer
```

## GIS\_pipes\_and\_valves.xlsx

[Open the file](inputs/GIS_pipes_and_valves.xlsx) · Excel workbook, 13 KB

**Sheet: Pipes**

| PIPE\_ID | FROM\_NODE | TO\_NODE | STREET | DIA\_IN | LENGTH\_FT | MATERIAL | YEAR |
|---|---|---|---|---|---|---|---|
| P-101 | J-101 | J-102 | Main St | 8 | 475 | CI, unlined | 1949 |
| P-102 | J-102 | J-103 | Main St | 8 | 475 | CI, unlined | 1949 |
| P-103 | J-103 | J-104 | Main St | 8 | 475 | CI, unlined | 1949 |
| P-104 | J-105 | J-106 | Church St | 6 | 475 | CI, unlined | 1952 |
| P-105 | J-106 | J-107 | Church St | 6 | 475 | CI, unlined | 1952 |
| P-106 | J-107 | J-108 | Church St | 6 | 475 | CI, unlined | 1952 |
| P-107 | J-109 | J-110 | Mill St | 6 | 475 | CI, unlined | 1952 |
| P-108 | J-110 | J-111 | Mill St | 6 | 475 | CI, unlined | 1952 |
| P-109 | J-111 | J-112 | Mill St | 6 | 475 | CI, unlined | 1952 |
| P-110 | J-101 | J-105 | Depot St | 8 | 475 | CI, unlined | 1949 |
| P-111 | J-105 | J-109 | Depot St | 6 | 475 | CI, unlined | 1952 |
| P-112 | J-102 | J-106 | Elm St | 6 | 475 | CI, unlined | 1952 |
| P-113 | J-106 | J-110 | Elm St | 6 | 475 | CI, unlined | 1952 |
| P-114 | J-103 | J-107 | Oak St | 6 | 475 | CI, unlined | 1952 |
| P-115 | J-107 | J-111 | Oak St | 6 | 475 | CI, unlined | 1952 |
| P-116 | J-104 | J-108 | Pine St | 6 | 475 | CI, unlined | 1952 |
| P-117 | J-108 | J-112 | Pine St | 6 | 475 | CI, unlined | 1952 |
| P-118 | J-113 | J-105 | Depot St well line | 8 | 745 | CI, unlined | 1949 |
| P-201 | J-101 | J-114 | NC 222 W | 10 | 960 | AC | 1966 |
| P-202 | J-114 | J-115 | NC 222 W | 8 | 955 | AC | 1966 |
| P-203 | J-115 | J-116 | NC 222 W | 8 | 1010 | AC | 1971 |
| P-204 | J-115 | J-117 | Gin Rd | 8 | 865 | AC | 1966 |
| P-205 | J-115 | J-118 | Bynum Rd | 8 | 905 | AC | 1971 |
| P-206 | J-118 | J-119 | Bynum Rd | 6 | 940 | AC | 1971 |
| P-207 | J-119 | J-109 | Mill St Ext | 6 | 955 | AC | 1971 |
| P-208 | J-118 | J-120 | Autumn Ln | 6 | 825 | PVC C900 | 1986 |
| P-209 | J-120 | J-121 | Autumn Ln | 6 | 855 | PVC C900 | 1986 |
| P-210 | J-121 | J-122 | Sawmill Rd | 6 | 960 | PVC C900 | 1986 |
| P-211 | J-122 | J-119 | Sawmill Rd | 6 | 855 | PVC C900 | 1986 |
| P-301 | J-102 | J-201 | Elm St N | 8 | 745 | AC | 1963 |
| P-302 | J-201 | J-202 | Elm St N | 8 | 700 | AC | 1963 |
| P-303 | J-202 | J-203 | Hilltop Ln | 6 | 690 | PVC C900 | 1983 |
| P-304 | J-203 | J-204 | Hilltop Ln | 6 | 735 | PVC C900 | 1983 |
| P-305 | J-204 | J-205 | Ridge Rd | 6 | 1120 | PVC C900 | 1983 |
| P-306 | J-205 | J-206 | Ridge Rd | 6 | 1225 | PVC C900 | 1983 |
| P-307 | J-206 | J-304 | Ridge Rd | 6 | 1160 | PVC C900 | 1992 |
| P-308 | J-202 | J-207 | Hilltop Ln W | 6 | 505 | PVC C900 | 1983 |
| P-309 | J-114 | J-207 | Cutoff Rd | 6 | 1855 | PVC C900 | 1983 |
| P-401 | J-104 | J-301 | Old Stage Rd | 8 | 745 | CI, unlined | 1958 |
| P-402 | J-301 | J-302 | Old Stage Rd | 8 | 755 | CI, unlined | 1958 |
| P-403 | J-302 | J-303 | Old Stage Rd | 8 | 735 | AC | 1964 |
| P-404 | J-303 | J-304 | Old Stage Rd | 8 | 1460 | AC | 1964 |
| P-405 | J-304 | J-305 | School Loop Rd | 8 | 1080 | DI, cement lined | 1997 |
| P-406 | J-305 | J-306 | School Loop Rd | 8 | 1130 | DI, cement lined | 1997 |
| P-407 | J-306 | J-307 | School Loop Rd | 8 | 940 | DI, cement lined | 1997 |
| P-408 | J-302 | J-308 | Fox Run Rd | 6 | 915 | AC | 1964 |
| P-409 | J-308 | J-403 | Fox Run Rd | 6 | 830 | AC | 1964 |
| P-410 | J-307 | J-309 | East Ave | 6 | 875 | PVC C900 | 1998 |
| P-411 | J-304 | J-310 | Eagle Ct | 6 | 890 | PVC C900 | 1992 |
| P-501 | J-112 | J-401 | Pecan Grove Rd | 6 | 650 | CI, unlined | 1958 |
| P-502 | J-401 | J-402 | Pecan Grove Rd | 6 | 855 | AC | 1964 |
| P-503 | J-402 | J-403 | Pecan Grove Rd | 8 | 960 | AC | 1964 |
| P-504 | J-403 | J-307 | Pecan Grove Rd | 6 | 1750 | DI, cement lined | 1997 |
| P-505 | J-402 | J-404 | Millrace Dr | 6 | 1215 | PVC C900 | 2001 |
| P-506 | J-403 | J-405 | Well 4 Rd | 6 | 830 | PVC C900 | 2001 |
| P-601 | J-110 | J-501 | Mill Pond Rd | 8 | 745 | PVC C900 | 1994 |
| P-602 | J-501 | J-502 | Mill Pond Rd | 8 | 855 | PVC C900 | 1994 |
| P-603 | J-502 | J-503 | Industrial Dr | 8 | 940 | PVC C900 | 1999 |
| P-604 | J-503 | J-504 | Industrial Dr | 8 | 995 | PVC C900 | 1999 |

… (5 more rows in the original file)

**Sheet: Valves**

| VALVE\_ID | ON\_PIPE | AT\_NODE\_END | STREET | SIZE\_IN | TYPE | TURNS | LAST\_OPERATED | GIS\_STATUS | NOTES |
|---|---|---|---|---|---|---|---|---|---|
| V-001 | P-101 | J-101 | Main St | 8 | Gate | 24 | 2019-06-23 | open |   |
| V-002 | P-102 | J-102 | Main St | 8 | Gate | 24 | 2025-08-19 | open | closed for Main St break, reopened same day |
| V-003 | P-103 | J-103 | Main St | 8 | Gate | 25 | 2025-08-19 | open | closed for Main St break, reopened same day |
| V-004 | P-104 | J-105 | Church St | 6 | Gate | 20 |   | open | no record |
| V-005 | P-105 | J-106 | Church St | 6 | Gate | 18 | 2018-05-12 | open | ok |
| V-006 | P-106 | J-107 | Church St | 6 | Gate | 18 | 2021-04-14 | open | ok, stiff |
| V-007 | P-107 | J-109 | Mill St | 6 | Gate | 19 |   | open | no record |
| V-008 | P-108 | J-110 | Mill St | 6 | Gate | 20 |   | open | no record |
| V-009 | P-109 | J-111 | Mill St | 6 | Gate | 18 | 2022-09-06 | open | box raised |
| V-010 | P-110 | J-101 | Depot St | 8 | Gate | 25 |   | open | no record |
| V-011 | P-111 | J-105 | Depot St | 6 | Gate | 19 | 2018-05-28 | open | ok |
| V-012 | P-112 | J-102 | Elm St | 6 | Gate | 20 | 2022-09-25 | open | box raised |
| V-013 | P-113 | J-106 | Elm St | 6 | Gate | 18 | 2021-04-16 | open | ok |
| V-014 | P-114 | J-103 | Oak St | 6 | Gate | 19 | 2021-04-29 | open | ok |
| V-015 | P-115 | J-107 | Oak St | 6 | Gate | 19 | 2021-04-13 | open |   |
| V-016 | P-116 | J-104 | Pine St | 6 | Gate | 19 | 2021-04-03 | open | ok |
| V-017 | P-117 | J-108 | Pine St | 6 | Gate | 19 | 2022-09-24 | open | ok |
| V-018 | P-118 | J-113 | Depot St well line | 8 | Gate | 26 |   | open | no record |
| V-019 | P-201 | J-101 | NC 222 W | 10 | Gate | 30 | 2019-06-06 | open | ok |
| V-020 | P-201 | J-114 | NC 222 W | 10 | Gate | 32 | 2018-05-30 | open | ok |
| V-021 | P-202 | J-114 | NC 222 W | 8 | Gate | 24 |   | open | no record |
| V-022 | P-202 | J-115 | NC 222 W | 8 | Gate | 26 | 2018-05-17 | open | box raised |
| V-023 | P-203 | J-115 | NC 222 W | 8 | Gate | 26 | 2021-04-16 | open | box raised |
| V-024 | P-203 | J-116 | NC 222 W | 8 | Gate | 24 |   | open | no record |
| V-025 | P-204 | J-115 | Gin Rd | 8 | Gate | 25 | 2021-04-25 | open | ok |
| V-026 | P-204 | J-117 | Gin Rd | 8 | Gate | 25 | 2019-06-28 | open | ok |
| V-027 | P-205 | J-115 | Bynum Rd | 8 | Gate | 25 | 2019-06-06 | open | box raised |
| V-028 | P-205 | J-118 | Bynum Rd | 8 | Gate | 24 |   | open | no record |
| V-029 | P-206 | J-118 | Bynum Rd | 6 | Gate | 19 | 2021-04-17 | open | ok |
| V-030 | P-206 | J-119 | Bynum Rd | 6 | Gate | 18 | 2018-05-29 | open | ok |
| V-031 | P-207 | J-119 | Mill St Ext | 6 | Gate | 20 | 2017-10-03 | open | operating nut rounded off |
| V-032 | P-207 | J-109 | Mill St Ext | 6 | Gate | 19 | 2021-04-29 | open | ok |
| V-033 | P-208 | J-118 | Autumn Ln | 6 | Gate | 18 |   | open | no record |
| V-034 | P-208 | J-120 | Autumn Ln | 6 | Gate | 19 | 2019-06-05 | open | ok, stiff |
| V-035 | P-209 | J-120 | Autumn Ln | 6 | Gate | 19 | 2021-04-28 | open | ok |
| V-036 | P-209 | J-121 | Autumn Ln | 6 | Gate | 20 | 2018-05-13 | open | ok |
| V-037 | P-210 | J-121 | Sawmill Rd | 6 | Gate | 18 |   | open | no record |
| V-038 | P-210 | J-122 | Sawmill Rd | 6 | Gate | 20 |   | open | no record |
| V-039 | P-211 | J-122 | Sawmill Rd | 6 | Gate | 20 | 2019-06-05 | open |   |
| V-040 | P-211 | J-119 | Sawmill Rd | 6 | Gate | 19 | 2018-05-29 | open | ok |
| V-041 | P-301 | J-102 | Elm St N | 8 | Gate | 25 |   | open | no record |
| V-042 | P-302 | J-201 | Elm St N | 8 | Gate | 26 |   | open | no record |
| V-043 | P-303 | J-202 | Hilltop Ln | 6 | Gate | 18 | 2021-04-28 | open | ok, stiff |
| V-044 | P-304 | J-203 | Hilltop Ln | 6 | Gate | 18 | 2022-09-09 | open | ok |
| V-045 | P-305 | J-204 | Ridge Rd | 6 | Gate | 20 | 2019-06-08 | open | box raised |
| V-046 | P-305 | J-205 | Ridge Rd | 6 | Gate | 19 | 2021-04-26 | open | ok, stiff |
| V-047 | P-306 | J-205 | Ridge Rd | 6 | Gate | 18 | 2019-06-04 | open | could not locate box 2022, needs locator |
| V-048 | P-306 | J-206 | Ridge Rd | 6 | Gate | 20 | 2019-06-02 | open | ok, stiff |
| V-049 | P-307 | J-206 | Ridge Rd | 6 | Gate | 19 | 2022-09-17 | open | ok |
| V-050 | P-307 | J-304 | Ridge Rd | 6 | Gate | 18 | 2019-06-27 | open | ok |
| V-051 | P-308 | J-202 | Hilltop Ln W | 6 | Gate | 19 |   | open | no record |
| V-052 | P-309 | J-114 | Cutoff Rd | 6 | Gate | 20 | 2021-04-27 | open | ok, stiff |
| V-053 | P-309 | J-207 | Cutoff Rd | 6 | Gate | 20 | 2021-04-21 | open |   |
| V-054 | P-401 | J-104 | Old Stage Rd | 8 | Gate | 26 |   | open | no record |
| V-055 | P-402 | J-301 | Old Stage Rd | 8 | Gate | 24 |   | open | no record |
| V-056 | P-403 | J-302 | Old Stage Rd | 8 | Gate | 24 | 2022-09-20 | open | stiff, 11 of 25 turns then backed off open |
| V-057 | P-404 | J-303 | Old Stage Rd | 8 | Gate | 25 | 2021-04-13 | open | ok. box full of dirt |
| V-058 | P-404 | J-304 | Old Stage Rd | 8 | Gate | 26 | 2021-04-13 | open |   |
| V-059 | P-405 | J-304 | School Loop Rd | 8 | Gate | 24 | 2018-05-08 | open | ok |

… (39 more rows in the original file)

## Hydrant\_flow\_tests\_Oct2025.pdf

[Open the file](inputs/Hydrant_flow_tests_Oct2025.pdf) · PDF, 10 KB

```
--- page 1 of 6 ---
CORBETT MILL FIRE DEPARTMENT
118 Depot Street, Corbett Mill, NC
November 4, 2025
Clyde,
Attached are the ten flow tests we ran with Lucas and one of his crew on October 21
and 22. Pressures are straight off the gauge. I left the GPM blank, whoever does the model can
work it up from the pitot readings. Times are off my watch. Each flow ran about five minutes.
These are the needed fire flows we would like the water system to support. They come from the
ISO survey and my own pre-plans. All are for two hours.
Site
Model node
Needed fire flow (gpm)
Corbett Mill Elementary
J-304
1,500
Main St commercial block (Oak St)
J-107
1,500
Autumn Grove Nursing & Rehab
J-120
1,000
Ridge Road homes, at the crest
J-205
500
Millrace Apartments
J-404
1,000
Industrial park, Tarboro Crate & Pallet (no sprinklers)
J-504
2,500
The school is the one I lose sleep over. If there is one thing the council fixes, I want it to be
that one.
Tyler Robertson
Fire Chief

--- page 2 of 6 ---
HYDRANT FLOW TEST REPORT
Test No. 1 of 10
Date
10/21/2025
Time
9:10 AM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
Church St @ Oak St   (node J-107)
Residual hydrant
Church St @ Elm St   (node J-106)
Residual gauge elevation
254.3 ft
Static pressure
54 psi
Residual pressure, flowing
44 psi
Outlets flowed
2  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading (each outlet)
21 psi
Flow (gpm)
Remarks
HYDRANT FLOW TEST REPORT
Test No. 2 of 10
Date
10/21/2025
Time
9:50 AM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
School, front loop   (node J-304)
Residual hydrant
Old Stage Rd, west of school   (node J-303)
Residual gauge elevation
263.3 ft
Static pressure
50 psi
Residual pressure, flowing
41 psi
Outlets flowed
1  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading
22 psi
Flow (gpm)
Remarks
Dropped more than expected. Retook reading, same.
CMFD Form 22

--- page 3 of 6 ---
HYDRANT FLOW TEST REPORT
Test No. 3 of 10
Date
10/21/2025
Time
10:35 AM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
School Loop Rd, north of culvert   (node J-305)
Residual hydrant
School, front loop   (node J-304)
Residual gauge elevation
266.3 ft
Static pressure
49 psi
Residual pressure, flowing
37 psi
Outlets flowed
1  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading
19 psi
Flow (gpm)
Remarks
Flow weak. Water clear.
HYDRANT FLOW TEST REPORT
Test No. 4 of 10
Date
10/21/2025
Time
11:20 AM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
School Loop Rd @ Pecan Grove Rd   (node J-307)
Residual hydrant
School Loop Rd, south of culvert   (node J-306)
Residual gauge elevation
262.3 ft
Static pressure
51 psi
Residual pressure, flowing
38 psi
Outlets flowed
2  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading (each outlet)
15 psi
Flow (gpm)
Remarks
Strong. Rusty for 2 min then clear.
CMFD Form 22

--- page 4 of 6 ---
HYDRANT FLOW TEST REPORT
Test No. 5 of 10
Date
10/21/2025
Time
1:25 PM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
Ridge Rd, lower bend   (node J-206)
Residual hydrant
Ridge Rd, crest   (node J-205)
Residual gauge elevation
296.3 ft
Static pressure
37 psi
Residual pressure, flowing
32 psi
Outlets flowed
1  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading
8 psi
Flow (gpm)
Remarks
Dog.
HYDRANT FLOW TEST REPORT
Test No. 6 of 10
Date
10/22/2025
Time
9:05 AM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
Millrace Apts, end of drive   (node J-404)
Residual hydrant
Pecan Grove Rd @ Millrace Dr   (node J-402)
Residual gauge elevation
246.3 ft
Static pressure
58 psi
Residual pressure, flowing
51 psi
Outlets flowed
1  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading
18 psi
Flow (gpm)
Remarks
Maintenance man says tubs go brown when we flow.
CMFD Form 22

--- page 5 of 6 ---
HYDRANT FLOW TEST REPORT
Test No. 7 of 10
Date
10/22/2025
Time
9:50 AM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
Industrial Dr, end   (node J-504)
Residual hydrant
Industrial Dr @ Mill Pond Rd   (node J-503)
Residual gauge elevation
233.3 ft
Static pressure
63 psi
Residual pressure, flowing
43 psi
Outlets flowed
1  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading
27 psi
Flow (gpm)
Remarks
Forklift in the way, had to wait.
HYDRANT FLOW TEST REPORT
Test No. 8 of 10
Date
10/22/2025
Time
10:35 AM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
Autumn Ln at nursing home   (node J-120)
Residual hydrant
Bynum Rd @ Autumn Ln   (node J-118)
Residual gauge elevation
245.3 ft
Static pressure
58 psi
Residual pressure, flowing
51 psi
Outlets flowed
1  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading
31 psi
Flow (gpm)
Remarks
CMFD Form 22

--- page 6 of 6 ---
HYDRANT FLOW TEST REPORT
Test No. 9 of 10
Date
10/22/2025
Time
11:15 AM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
Mill St @ Oak St   (node J-111)
Residual hydrant
Mill St @ Elm St   (node J-110)
Residual gauge elevation
250.3 ft
Static pressure
56 psi
Residual pressure, flowing
49 psi
Outlets flowed
2  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading (each outlet)
12 psi
Flow (gpm)
Remarks
Rusty.
HYDRANT FLOW TEST REPORT
Test No. 10 of 10
Date
10/22/2025
Time
1:20 PM
Tested by
T. Robertson / L. Fontenot
Flow hydrant
Old Stage Rd @ Fox Run Rd   (node J-302)
Residual hydrant
Old Stage Rd @ Dogwood   (node J-301)
Residual gauge elevation
261.3 ft
Static pressure
52 psi
Residual pressure, flowing
43 psi
Outlets flowed
2  x  2-1/2 in., smooth, coeff. 0.90
Pitot reading (each outlet)
9 psi
Flow (gpm)
Remarks
Traffic control by PD.
CMFD Form 22
```

## Longleaf\_modeling\_conventions\_rev4.docx

[Open the file](inputs/Longleaf_modeling_conventions_rev4.docx) · Word document, 37 KB

#### Longleaf Small Systems Co-op: modeling conventions

Rev. 4, August 2025, Adam Huang. So that two of us running the same town get the same answer.

##### 1. Model upkeep

- Keep the node and pipe IDs. Save a new file name with the year. Leave the old one alone.

- Elevations in our models are from lidar and are good to half a foot. Do not change them to make a test fit.

- Put the date and what changed in the \[TITLE\] block.

- New pipe goes in at C = 130.

##### 2. Demands

- Spread by billed use at each node for the last full calendar year, scaled so the total equals production.

- Max day: the highest day last year that was real customer use.

- Committed lots: 210 gpd each on an average day, losses included. Use the same max day to average day ratio as the town. Only lots with a signed allocation count.

- The diurnal pattern in the 2016 file was checked against SCADA in 2024 and is still fine. Peak hour is its highest multiplier on max day.

##### 3. Calibration

- Set tanks and wells in the model to what SCADA shows at the time of each flow test. Use average October demand with the diurnal pattern.

- Aim for every static and residual within 2 psi.

- Change roughness by material and age group, not pipe by pipe.

##### 4. Standard runs

| Run               | Setup                                                                                                                                                                            | Pass                                                                                  |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| Peak hour         | Max day x peak multiplier. Tanks at 375 ft, wells off.                                                                                                                           | 30 psi                                                                                |
| Fire flow         | Max day demand, one fire at a time. Both tanks at 371 ft, wells off. That is about where the tanks sit at the end of a two-hour, 1,500 gpm fire, so do not draw them down again. | 20 psi                                                                                |
| Max day, 72 hours | Largest source out of service, rest on their controls. Start Tank 1 (Depot St) at 26 ft, Tank 2 (East) at 21 ft.                                                                 | Water level at hour 72 no lower than at hour 24 in both tanks, and never below 371 ft |

##### 5. Money

- Present worth over 20 years at 3 percent, no inflation, no salvage.

- Leave out costs that are the same in every option.

## Moccasin\_Creek\_RWA\_offer\_letter.pdf

[Open the file](inputs/Moccasin_Creek_RWA_offer_letter.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Moccasin Creek Regional Water Authority
Page 1
Moccasin Creek Regional Water Authority
4400 Reservoir Road
January 20, 2026
Mr. Clyde Nguyen, Town Manager
Town of Corbett Mill, NC
Re: Wholesale water, NC 222 master meter
Dear Clyde,
Thank you for meeting with us. The Authority has capacity in our NC 222 main and is glad to offer
the Town a firm wholesale supply on these terms.
Term
Offer
Contract quantity
216,000 gallons per day, at up to 150 gpm
Minimum purchase
75,000 gallons per day, billed whether taken or not, every day of the year
Wholesale rate
$5.35 per 1,000 gallons, FY2026. Reviewed each July.
Initial term
20 years
Delivery point
Downstream flange of the master meter, vault at NC 222 (your node J-116). The
Authority maintains up to this point.
Delivery pressure
As available. Our crew read 47 psi static and 41 psi with 150 gpm flowing on
1/8/2026. Gauge elevation 236.0 ft.
Water quality
Finished water as delivered from our Reservoir Road plant. Typical values are on the
next page.
Schedule
About 10 months from signed agreement
The offer is open until June 30, 2026. The tap fee and vault cost we discussed are unchanged. If
the Town would like a higher rate of flow we would need to look at our own main first.
Sincerely,
Brenda Fisher
Director of Utilities

--- page 2 of 2 ---
Moccasin Creek Regional Water Authority
Page 2
Finished water, NC 222 main, calendar year 2025
Parameter
Units
Average
Range
pH
s.u.
8.1
7.9 - 8.4
Total alkalinity
mg/L CaCO3
31
26 - 38
Total hardness
mg/L CaCO3
27
22 - 35
Total chlorine residual
mg/L
3.1
2.4 - 3.6
Monochloramine
mg/L as Cl2
2.9
2.2 - 3.4
Free ammonia
mg/L as N
0.06
0.02 - 0.14
Total trihalomethanes
ug/L
34
19 - 52
Haloacetic acids (five)
ug/L
22
14 - 31
Fluoride
mg/L
0.68
0.6 - 0.8
Orthophosphate
mg/L as PO4
1.1
0.9 - 1.3
PFOA
ng/L
< 2.0
all < 2.0
PFOS
ng/L
< 2.0
all < 2.0
Temperature
deg C
18
7 - 28
March 1 to 31 each year the plant feeds free chlorine only for annual main maintenance.
Wholesale customers are notified in February.
```

## PFAS\_lab\_results\_2025.csv

[Open the file](inputs/PFAS_lab_results_2025.csv) · CSV table, 18 KB

| LAB\_SAMPLE\_ID | LOC\_ID | LOC\_DESC | SAMPLE\_TYPE | SAMPLE\_DATE | METHOD | ANALYTE | CAS | RESULT | QUAL | MRL | UNITS | MATRIX | RELEASED\_BY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TEL250211-01 | EP-1 | Entry point Well 1, finished tap | N | 02/11/2025 | EPA 533 | PFOA | 335-67-1 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-01 | EP-1 | Entry point Well 1, finished tap | N | 02/11/2025 | EPA 533 | PFOS | 1763-23-1 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-01 | EP-1 | Entry point Well 1, finished tap | N | 02/11/2025 | EPA 533 | PFHxS | 355-46-4 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-01 | EP-1 | Entry point Well 1, finished tap | N | 02/11/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-01 | EP-1 | Entry point Well 1, finished tap | N | 02/11/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-01 | EP-1 | Entry point Well 1, finished tap | N | 02/11/2025 | EPA 533 | PFBS | 375-73-5 | 2.1 |   | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-02 | EP-2 | Entry point Well 2, finished tap | N | 02/11/2025 | EPA 533 | PFOA | 335-67-1 | 4.4 |   | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-02 | EP-2 | Entry point Well 2, finished tap | N | 02/11/2025 | EPA 533 | PFOS | 1763-23-1 | 2.2 |   | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-02 | EP-2 | Entry point Well 2, finished tap | N | 02/11/2025 | EPA 533 | PFHxS | 355-46-4 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-02 | EP-2 | Entry point Well 2, finished tap | N | 02/11/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-02 | EP-2 | Entry point Well 2, finished tap | N | 02/11/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-02 | EP-2 | Entry point Well 2, finished tap | N | 02/11/2025 | EPA 533 | PFBS | 375-73-5 | 2.9 |   | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-03 | EP-3 | Entry point Well 3, finished tap | N | 02/11/2025 | EPA 533 | PFOA | 335-67-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-03 | EP-3 | Entry point Well 3, finished tap | N | 02/11/2025 | EPA 533 | PFOS | 1763-23-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-03 | EP-3 | Entry point Well 3, finished tap | N | 02/11/2025 | EPA 533 | PFHxS | 355-46-4 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-03 | EP-3 | Entry point Well 3, finished tap | N | 02/11/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-03 | EP-3 | Entry point Well 3, finished tap | N | 02/11/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-03 | EP-3 | Entry point Well 3, finished tap | N | 02/11/2025 | EPA 533 | PFBS | 375-73-5 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-04 | EP-4 | Entry point Well 4, finished tap | N | 02/11/2025 | EPA 533 | PFOA | 335-67-1 | 2.9 |   | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-04 | EP-4 | Entry point Well 4, finished tap | N | 02/11/2025 | EPA 533 | PFOS | 1763-23-1 | 6.6 |   | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-04 | EP-4 | Entry point Well 4, finished tap | N | 02/11/2025 | EPA 533 | PFHxS | 355-46-4 | 4.4 |   | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-04 | EP-4 | Entry point Well 4, finished tap | N | 02/11/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-04 | EP-4 | Entry point Well 4, finished tap | N | 02/11/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-04 | EP-4 | Entry point Well 4, finished tap | N | 02/11/2025 | EPA 533 | PFBS | 375-73-5 | 5.2 |   | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-05 | EP-5 | Entry point Well 5, finished tap | N | 02/11/2025 | EPA 533 | PFOA | 335-67-1 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-05 | EP-5 | Entry point Well 5, finished tap | N | 02/11/2025 | EPA 533 | PFOS | 1763-23-1 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-05 | EP-5 | Entry point Well 5, finished tap | N | 02/11/2025 | EPA 533 | PFHxS | 355-46-4 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-05 | EP-5 | Entry point Well 5, finished tap | N | 02/11/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-05 | EP-5 | Entry point Well 5, finished tap | N | 02/11/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-05 | EP-5 | Entry point Well 5, finished tap | N | 02/11/2025 | EPA 533 | PFBS | 375-73-5 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250211-06 | FRB | Field reagent blank | FRB | 02/11/2025 | EPA 533 | PFOA | 335-67-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-06 | FRB | Field reagent blank | FRB | 02/11/2025 | EPA 533 | PFOS | 1763-23-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-06 | FRB | Field reagent blank | FRB | 02/11/2025 | EPA 533 | PFHxS | 355-46-4 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-06 | FRB | Field reagent blank | FRB | 02/11/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-06 | FRB | Field reagent blank | FRB | 02/11/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250211-06 | FRB | Field reagent blank | FRB | 02/11/2025 | EPA 533 | PFBS | 375-73-5 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-07 | EP-1 | Entry point Well 1, finished tap | N | 05/13/2025 | EPA 533 | PFOA | 335-67-1 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250513-07 | EP-1 | Entry point Well 1, finished tap | N | 05/13/2025 | EPA 533 | PFOS | 1763-23-1 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250513-07 | EP-1 | Entry point Well 1, finished tap | N | 05/13/2025 | EPA 533 | PFHxS | 355-46-4 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250513-07 | EP-1 | Entry point Well 1, finished tap | N | 05/13/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250513-07 | EP-1 | Entry point Well 1, finished tap | N | 05/13/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250513-07 | EP-1 | Entry point Well 1, finished tap | N | 05/13/2025 | EPA 533 | PFBS | 375-73-5 |   | U | 2.0 | ng/L | DW | Guadalupe Jones |
| TEL250513-08 | EP-2 | Entry point Well 2, finished tap | N | 05/13/2025 | EPA 533 | PFOA | 335-67-1 | 3.7 |   | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-08 | EP-2 | Entry point Well 2, finished tap | N | 05/13/2025 | EPA 533 | PFOS | 1763-23-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-08 | EP-2 | Entry point Well 2, finished tap | N | 05/13/2025 | EPA 533 | PFHxS | 355-46-4 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-08 | EP-2 | Entry point Well 2, finished tap | N | 05/13/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-08 | EP-2 | Entry point Well 2, finished tap | N | 05/13/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-08 | EP-2 | Entry point Well 2, finished tap | N | 05/13/2025 | EPA 533 | PFBS | 375-73-5 | 2.6 |   | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-09 | EP-3 | Entry point Well 3, finished tap | N | 05/13/2025 | EPA 533 | PFOA | 335-67-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-09 | EP-3 | Entry point Well 3, finished tap | N | 05/13/2025 | EPA 533 | PFOS | 1763-23-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-09 | EP-3 | Entry point Well 3, finished tap | N | 05/13/2025 | EPA 533 | PFHxS | 355-46-4 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-09 | EP-3 | Entry point Well 3, finished tap | N | 05/13/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-09 | EP-3 | Entry point Well 3, finished tap | N | 05/13/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-09 | EP-3 | Entry point Well 3, finished tap | N | 05/13/2025 | EPA 533 | PFBS | 375-73-5 |   | U | 1.9 | ng/L | DW | Guadalupe Jones |
| TEL250513-10 | EP-4 | Entry point Well 4, finished tap | N | 05/13/2025 | EPA 533 | PFOA | 335-67-1 | 3.2 |   | 1.8 | ng/L | DW | Guadalupe Jones |
| TEL250513-10 | EP-4 | Entry point Well 4, finished tap | N | 05/13/2025 | EPA 533 | PFOS | 1763-23-1 | 7.5 |   | 1.8 | ng/L | DW | Guadalupe Jones |
| TEL250513-10 | EP-4 | Entry point Well 4, finished tap | N | 05/13/2025 | EPA 533 | PFHxS | 355-46-4 | 4.9 |   | 1.8 | ng/L | DW | Guadalupe Jones |
| TEL250513-10 | EP-4 | Entry point Well 4, finished tap | N | 05/13/2025 | EPA 533 | PFNA | 375-95-1 |   | U | 1.8 | ng/L | DW | Guadalupe Jones |
| TEL250513-10 | EP-4 | Entry point Well 4, finished tap | N | 05/13/2025 | EPA 533 | HFPO-DA | 13252-13-6 |   | U | 1.8 | ng/L | DW | Guadalupe Jones |

… (97 more rows in the original file)

## Production\_and\_billing\_2025.xlsx

[Open the file](inputs/Production_and_billing_2025.xlsx) · Excel workbook, 34 KB

**Sheet: Daily 2025**

| Town of Corbett Mill - daily well production log 2025 (gallons, hours run) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Operator in charge: L. Fontenot (B-Well / Distribution B) |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | W-1 gal | W-1 hrs | W-2 gal | W-2 hrs | W-3 gal | W-3 hrs | W-4 gal | W-4 hrs | W-5 gal | W-5 hrs | Total gal | Remarks |
| 2025-01-01 | 34270 | 5.5 | 71380 | 8 | 27740 | 4.7 | 87460 | 9.6 | 46410 | 7.3 | 267260 |   |
| 2025-01-02 | 41970 | 6.8 | 77350 | 8.6 | 32380 | 5.5 | 76250 | 8.3 | 39850 | 6.3 | 267800 |   |
| 2025-01-03 | 38360 | 6.1 | 91520 | 10.2 | 32870 | 5.6 | 68030 | 7.4 | 51710 | 8.2 | 282490 |   |
| 2025-01-04 | 45150 | 7.2 | 74950 | 8.3 | 35170 | 6 | 79260 | 8.5 | 58690 | 9.3 | 293220 |   |
| 2025-01-05 | 44800 | 7.2 | 70780 | 7.8 | 37140 | 6.2 | 91620 | 10 | 56990 | 9.1 | 301330 |   |
| 2025-01-06 | 40880 | 6.6 | 67570 | 7.5 | 36530 | 6.1 | 82280 | 9.1 | 50160 | 8 | 277420 |   |
| 2025-01-07 | 33850 | 5.4 | 83520 | 9.3 | 34480 | 5.8 | 71460 | 7.7 | 50410 | 8 | 273720 |   |
| 2025-01-08 | 40950 | 6.6 | 69960 | 7.8 | 39190 | 6.7 | 84990 | 9.2 | 49690 | 7.8 | 284780 |   |
| 2025-01-09 | 45850 | 7.4 | 70920 | 7.8 | 37640 | 6.3 | 68100 | 7.3 | 59190 | 9.4 | 281700 |   |
| 2025-01-10 | 37780 | 6 | 78050 | 8.7 | 36880 | 6.2 | 77860 | 8.5 | 40790 | 6.5 | 271360 |   |
| 2025-01-11 | 42810 | 6.9 | 75090 | 8.3 | 39000 | 6.5 | 70730 | 7.7 | 45590 | 7.2 | 273220 |   |
| 2025-01-12 | 43440 | 7 | 67850 | 7.5 | 32110 | 5.4 | 79270 | 8.7 | 49510 | 7.9 | 272180 |   |
| 2025-01-13 | 40940 | 6.5 | 83110 | 9.3 | 35790 | 6 | 74070 | 8.1 | 59730 | 9.6 | 293640 |   |
| 2025-01-14 | 36580 | 5.9 | 66300 | 7.4 | 42360 | 7.1 | 67680 | 7.3 | 61110 | 9.7 | 274030 |   |
| 2025-01-15 | 37310 | 6 | 77740 | 8.6 | 36100 | 6.1 | 106790 | 11.8 | 48640 | 7.7 | 306580 |   |
| 2025-01-16 | 31060 | 5 | 68190 | 7.6 | 39600 | 6.7 | 75140 | 8.2 | 52520 | 8.3 | 266510 |   |
| 2025-01-17 | 39300 | 6.4 | 61720 | 6.9 | 30210 | 5.1 | 82860 | 9 | 56470 | 9 | 270560 |   |
| 2025-01-18 | 44220 | 7.1 | 77450 | 8.6 | 35710 | 6 | 84660 | 9.3 | 52530 | 8.4 | 294570 |   |
| 2025-01-19 | 44430 | 7.2 | 66540 | 7.4 | 42580 | 7.2 | 89010 | 9.6 | 55260 | 8.8 | 297820 |   |
| 2025-01-20 | 33390 | 5.4 | 74460 | 8.3 | 43030 | 7.3 | 83860 | 9.2 | 58600 | 9.3 | 293340 |   |
| 2025-01-21 | 36590 | 5.9 | 69170 | 7.7 | 38220 | 6.4 | 66600 | 7.2 | 57450 | 9 | 268030 |   |
| 2025-01-22 | 32350 | 5.2 | 71640 | 8 | 41400 | 7 | 77040 | 8.4 | 59450 | 9.5 | 281880 |   |
| 2025-01-23 | 34770 | 5.6 | 79180 | 8.8 | 31830 | 5.4 | 80070 | 8.7 | 37480 | 6 | 263330 |   |
| 2025-01-24 | 39330 | 6.4 | 94390 | 10.5 | 42330 | 7.2 | 71820 | 7.8 | 62860 | 10 | 310730 |   |
| 2025-01-25 | 40850 | 6.6 | 69700 | 7.8 | 45890 | 7.8 | 102190 | 11.1 | 55510 | 8.7 | 314140 |   |
| 2025-01-26 | 43310 | 7 | 81520 | 9.1 | 38180 | 6.4 | 73090 | 8 | 51160 | 8.2 | 287260 |   |
| 2025-01-27 | 42470 | 6.8 | 67610 | 7.5 | 37070 | 6.3 | 85930 | 9.4 | 49800 | 7.9 | 282880 |   |
| 2025-01-28 | 42070 | 6.8 | 82080 | 9.1 | 36490 | 6.1 | 59390 | 6.5 | 52690 | 8.4 | 272720 |   |
| 2025-01-29 | 42870 | 6.9 | 83940 | 9.3 | 30340 | 5.2 | 79030 | 8.6 | 48210 | 7.7 | 284390 |   |
| 2025-01-30 | 37560 | 6.1 | 65560 | 7.3 | 38170 | 6.5 | 72230 | 7.9 | 46180 | 7.3 | 259700 |   |
| 2025-01-31 | 45800 | 7.4 | 71220 | 7.9 | 32030 | 5.4 | 71000 | 7.8 | 49780 | 8 | 269830 |   |
| 2025-02-01 | 44510 | 7.1 | 63050 | 7 | 37920 | 6.5 | 67160 | 7.3 | 56450 | 9 | 269090 |   |
| 2025-02-02 | 35640 | 5.7 | 78070 | 8.8 | 44850 | 7.6 | 84610 | 9.2 | 46460 | 7.4 | 289630 |   |
| 2025-02-03 | 44930 | 7.2 | 73010 | 8.2 | 45920 | 7.8 | 79890 | 8.8 | 56250 | 9 | 300000 |   |
| 2025-02-04 | 38260 | 6.2 | 67250 | 7.6 | 41080 | 7 | 74900 | 8.2 | 55820 | 8.9 | 277310 |   |
| 2025-02-05 | 34220 | 5.5 | 72440 | 8 | 33550 | 5.7 | 74890 | 8.2 | 49570 | 7.9 | 264670 |   |
| 2025-02-06 | 42800 | 7 | 76800 | 8.5 | 28450 | 4.9 | 72390 | 7.8 | 57990 | 9.2 | 278430 |   |
| 2025-02-07 | 37320 | 6.1 | 87910 | 9.8 | 36350 | 6.2 | 68600 | 7.5 | 46960 | 7.4 | 277140 |   |
| 2025-02-08 | 42290 | 6.8 | 86240 | 9.5 | 39570 | 6.7 | 67840 | 7.4 | 53240 | 8.4 | 289180 |   |
| 2025-02-09 | 36560 | 5.9 | 69840 | 7.8 | 39070 | 6.7 | 60730 | 6.6 | 50050 | 8 | 256250 |   |
| 2025-02-10 | 29740 | 4.8 | 74860 | 8.2 | 34890 | 5.9 | 83410 | 9.2 | 50400 | 7.9 | 273300 |   |
| 2025-02-11 | 40820 | 6.7 | 66980 | 7.4 | 44670 | 7.6 | 69500 | 7.6 | 49560 | 7.9 | 271530 |   |
| 2025-02-12 | 33300 | 5.4 | 75930 | 8.4 | 34480 | 5.9 | 84830 | 9.3 | 45630 | 7.2 | 274170 |   |
| 2025-02-13 | 46360 | 7.5 | 91320 | 10.2 | 37200 | 6.4 | 65100 | 7.1 | 61280 | 9.8 | 301260 |   |
| 2025-02-14 | 38990 | 6.3 | 62850 | 7 | 30150 | 5.2 | 76430 | 8.3 | 58230 | 9.3 | 266650 |   |
| 2025-02-15 | 38410 | 6.2 | 77750 | 8.6 | 33750 | 5.7 | 68310 | 7.4 | 47150 | 7.5 | 265370 |   |
| 2025-02-16 | 43510 | 7.1 | 92960 | 10.5 | 42050 | 7.1 | 66740 | 7.3 | 47490 | 7.6 | 292750 |   |
| 2025-02-17 | 44380 | 7.3 | 69650 | 7.8 | 39570 | 6.7 | 88240 | 9.7 | 41840 | 6.6 | 283680 |   |
| 2025-02-18 | 31860 | 5.1 | 64820 | 7.2 | 37680 | 6.4 | 71370 | 7.7 | 54590 | 8.7 | 260320 |   |
| 2025-02-19 | 36160 | 5.9 | 80190 | 8.9 | 34120 | 5.8 | 76770 | 8.4 | 37680 | 6 | 264920 |   |
| 2025-02-20 | 34070 | 5.5 | 82370 | 9.1 | 39610 | 6.7 | 70770 | 7.8 | 37730 | 6 | 264550 |   |
| 2025-02-21 | 37670 | 6.1 | 69930 | 7.9 | 38700 | 6.6 | 102230 | 11.1 | 51840 | 8.3 | 300370 |   |
| 2025-02-22 | 41170 | 6.6 | 79220 | 8.8 | 39530 | 6.7 | 77070 | 8.4 | 50690 | 8.1 | 287680 |   |
| 2025-02-23 | 33760 | 5.5 | 73570 | 8.2 | 40430 | 6.9 | 89430 | 9.8 | 51230 | 8.2 | 288420 |   |
| 2025-02-24 | 38910 | 6.3 | 74890 | 8.3 | 37500 | 6.5 | 69610 | 7.6 | 42070 | 6.7 | 262980 |   |
| 2025-02-25 | 43710 | 7.2 | 85920 | 9.6 | 32440 | 5.5 | 63410 | 6.9 | 46720 | 7.4 | 272200 |   |
| 2025-02-26 | 35130 | 5.7 | 89660 | 10.1 | 30940 | 5.3 | 72450 | 7.9 | 57610 | 9.2 | 285790 |   |

… (308 more rows in the original file)

**Sheet: Billed by node**

| 2025 metered sales by model node (accounts assigned from billing route/parcel join, Jan 2026) |   |   |   |
|---|---|---|---|
| Node | Accounts | Billed 2025 (kgal) | Note |
| J-101 | 22 | 1218 |   |
| J-102 | 26 | 1479 |   |
| J-103 | 24 | 1487 |   |
| J-104 | 28 | 1556 |   |
| J-105 | 20 | 1123 |   |
| J-106 | 31 | 2571 | Main St commercial, town hall |
| J-107 | 29 | 2522 | Main St commercial |
| J-108 | 27 | 1517 |   |
| J-109 | 25 | 1446 |   |
| J-110 | 30 | 1804 |   |
| J-111 | 26 | 1310 |   |
| J-112 | 24 | 1279 |   |
| J-113 | 12 | 604 |   |
| J-114 | 34 | 2052 |   |
| J-115 | 31 | 1821 |   |
| J-116 | 14 | 1150 |   |
| J-117 | 36 | 2259 |   |
| J-118 | 22 | 1375 |   |
| J-119 | 33 | 1920 |   |
| J-120 | 38 | 6629 | Autumn Grove nursing &amp; rehab |
| J-121 | 35 | 1794 |   |
| J-122 | 37 | 1823 |   |
| J-201 | 30 | 1693 |   |
| J-202 | 26 | 1297 |   |
| J-203 | 24 | 1241 |   |
| J-204 | 27 | 1416 |   |
| J-205 | 25 | 1237 |   |
| J-206 | 22 | 1222 |   |
| J-207 | 28 | 1546 |   |
| J-301 | 22 | 1338 |   |
| J-302 | 27 | 1520 |   |
| J-303 | 24 | 1790 |   |
| J-304 | 6 | 3352 | Elementary school |
| J-305 | 15 | 875 |   |
| J-306 | 18 | 998 |   |
| J-307 | 20 | 1059 |   |
| J-308 | 31 | 1952 |   |
| J-309 | 26 | 1637 |   |
| J-310 | 29 | 1763 |   |
| J-401 | 23 | 1355 |   |
| J-402 | 27 | 1443 |   |
| J-403 | 24 | 1254 |   |
| J-404 | 12 | 7010 | Millrace Apts (master meter) |
| J-405 | 28 | 1401 |   |
| J-501 | 29 | 1733 |   |
| J-502 | 26 | 1421 |   |
| J-503 | 14 | 1876 | Industrial park |
| J-504 | 9 | 6407 | Industrial park |
| J-505 | 33 | 2060 |   |
| J-506 | 27 | 1644 |   |
| TOTAL | 1256 | 94279 |   |
| Metered sales only. Not in here: hydrant use, flushing, leaks, dead meters. |   |   |   |

**Sheet: Wells**

| Well summary (carried from 2016 local water supply plan) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Well | Location | Year | Model node | Rated gpm | Screen (ft) | Aquifer | Treatment at wellhead |
| W-1 | Depot St | 1961 | J-113 | 140 | 96-126 | Black Creek | NaOCl, orthophosphate |
| W-2 | Gin Rd | 1974 | J-117 | 150 | 121-156 | Black Creek | NaOCl, orthophosphate |
| W-3 | Hilltop Ln | 1983 | J-207 | 125 | 104-131 | Black Creek | NaOCl, orthophosphate |
| W-4 | Pecan Grove | 2001 | J-405 | 155 | 116-150 | Black Creek | NaOCl, orthophosphate |
| W-5 | Mill Pond Rd | 1994 | J-505 | 105 | 110-138 | Black Creek | NaOCl, orthophosphate |
| Each well has its own treatment house and feeds straight into the main next to it. Free chlorine leaving each house 0.8 - 1.3 mg/L. |   |   |   |   |   |   |   |

## SCADA\_export\_2025-10-13\_to\_10-26.csv

[Open the file](inputs/SCADA_export_2025-10-13_to_10-26.csv) · CSV table, 162 KB

| # Corbett Mill WTR SCADA historian export |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # Interval 5 min. Controller clock = EST (UTC-5) year round; not adjusted for daylight time |   |   |   |   |   |   |   |
| # T1 base 355.0 ovfl 385.0 / T2 base 360.0 ovfl 385.0 (ft msl). Levels are ft above base. 0 gpm = well off |   |   |   |   |   |   |   |
| TIMESTAMP | T1\_LVL\_FT | T2\_LVL\_FT | W1\_GPM | W2\_GPM | W3\_GPM | W4\_GPM | W5\_GPM |
| 10/13/2025 00:00 | 26.1 | 20.3 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:05 | 26.0 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:10 | 25.9 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:15 | 25.8 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:20 | 25.7 | 20.5 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:25 | 25.6 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:30 | 25.5 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:35 | 25.5 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:40 | 25.4 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:45 | 25.4 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:50 | 25.3 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 00:55 | 25.2 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:00 | 25.2 | 20.4 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:05 | 25.2 | 20.3 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:10 | 25.1 | 20.3 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:15 | 25.0 | 20.3 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:20 | 25.0 | 20.3 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:25 | 24.9 | 20.3 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:30 | 24.8 | 20.3 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:35 | 24.8 | 20.2 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:40 | 24.8 | 20.2 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:45 | 24.8 | 20.1 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:50 | 24.7 | 20.1 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 01:55 | 24.7 | 20.1 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 02:00 | 24.6 | 20.1 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 02:05 | 24.6 | 20.0 | 0 | 0 | 0 | 0 | 0 |
| 10/13/2025 02:10 | 24.6 | 20.0 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 02:15 | 24.6 | 20.0 | 0 | 146 | 0 | 0 | 0 |
| 10/13/2025 02:20 | 24.7 | 20.0 | 0 | 146 | 0 | 0 | 0 |
| 10/13/2025 02:25 | 24.8 | 19.9 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 02:30 | 24.8 | 19.9 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 02:35 | 24.9 | 19.9 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 02:40 | 25.0 | 19.9 | 0 | 149 | 0 | 0 | 0 |
| 10/13/2025 02:45 | 25.0 | 19.9 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 02:50 | 25.1 | 19.9 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 02:55 | 25.1 | 20.0 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 03:00 | 25.2 | 20.0 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 03:05 | 25.2 | 19.9 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 03:10 | 25.2 | 19.9 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 03:15 | 25.2 | 20.0 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 03:20 | 25.3 | 19.9 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 03:25 | 25.3 | 20.0 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 03:30 | 25.3 | 20.0 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 03:35 | 25.4 | 20.0 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 03:40 | 25.4 | 20.0 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 03:45 | 25.5 | 20.1 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 03:50 | 25.4 | 20.0 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 03:55 | 25.5 | 20.0 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 04:00 | 25.5 | 20.1 | 0 | 146 | 0 | 0 | 0 |
| 10/13/2025 04:05 | 25.5 | 20.1 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 04:10 | 25.6 | 20.1 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 04:15 | 25.6 | 20.2 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 04:20 | 25.6 | 20.1 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 04:25 | 25.6 | 20.2 | 0 | 148 | 0 | 0 | 0 |
| 10/13/2025 04:30 | 25.6 | 20.1 | 0 | 147 | 0 | 0 | 0 |
| 10/13/2025 04:35 | 25.6 | 20.2 | 0 | 147 | 0 | 0 | 0 |

… (3,976 more rows in the original file)

## State\_grant\_offer\_EC-25-0417.docx

[Open the file](inputs/State_grant_offer_EC-25-0417.docx) · Word document, 37 KB

#### State of North Carolina, Division of Water Infrastructure

December 12, 2025

Town of Corbett Mill, Attn: Clyde Nguyen, Town Manager

Re: Emerging Contaminants in Small or Disadvantaged Communities grant, offer EC-25-0417

The Town is offered a grant of up to \$1,250,000, with no local match, to address PFAS in its drinking water sources. This letter sets out what the grant can pay for and what happens next.

| Can be paid from the grant                                                                                                                       | Cannot be paid from the grant                                                          |
|--------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| Planning, design and construction of treatment, replacement sources or interconnections whose main purpose is to address an emerging contaminant | Work whose main purpose is fire protection, growth, or replacing aging mains           |
| Equipment needed for the treatment or source to work as designed, including pumps, power and controls                                            | Operation and maintenance, purchased water, and carbon changeouts after the first fill |
| Pilot or column testing                                                                                                                          | Costs incurred before this letter                                                      |
| Sampling during startup, up to 12 months                                                                                                         | Land bought from a Town official or employee                                           |

##### Dates

A signed acceptance and council resolution are due April 15, 2026. A preliminary engineering report naming the selected alternative is due June 30, 2026. Grant funds must be under construction contract by March 31, 2028.

##### Selected alternative

The report must show that the selected alternative brings the affected source into compliance with the federal limits for PFOA and PFOS, and that the Town will still have an adequate supply. Include the present worth of each alternative considered.

##### Changes

Grant money left over after the approved work is complete returns to the State. It may not be moved to other Town projects.

Alejandra Willis

Project Manager, Drinking Water Programs

## System\_map.png

[Open the file](inputs/System_map.png) · picture, 282 KB

Picture, 2210 x 1495 pixels (282 KB).
