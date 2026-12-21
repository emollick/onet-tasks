# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DF-WDS-2025-R2.inp

[Open the file](inputs/DF-WDS-2025-R2.inp) · INP file, 18 KB

```
[TITLE]
Village of Darby Fork - Water Distribution System Model
Average day, extended period. Calibrated to May 2025 flow tests / C-factor tests.
Tri-Rivers Utility Operations - System Modeling Group. File DF-WDS-2025-R2. Elevations NAVD88.

[JUNCTIONS]
;ID              	Elev        	Demand      	Pattern
 J-100           	886         	0           	DIURNAL         	;WTP discharge header
 J-101           	889         	10          	DIURNAL         	;High & Canal
 J-102           	893         	17          	DIURNAL         	;High & Front
 J-103           	896         	19          	DIURNAL         	;High & Main (downtown)
 J-104           	892         	11          	DIURNAL         	;High & Water
 J-111           	895         	7           	DIURNAL         	;Third & Canal
 J-112           	899         	11          	DIURNAL         	;Third & Front
 J-113           	901         	11          	DIURNAL         	;Third & Main
 J-114           	897         	7           	DIURNAL         	;Third & Water
 J-121           	903         	6           	DIURNAL         	;Fifth & Canal
 J-122           	905         	12          	DIURNAL         	;Fifth & Front - Elementary
 J-123           	908         	8           	DIURNAL         	;Fifth & Main
 J-131           	884         	6           	DIURNAL         	;Mill & Canal
 J-132           	887         	8           	DIURNAL         	;Mill & Front
 J-133           	889         	10          	DIURNAL         	;Mill & Main
 J-134           	886         	6           	DIURNAL         	;Mill & Water
 J-141           	885         	6           	DIURNAL         	;Front St S end
 J-142           	887         	7           	DIURNAL         	;Main St S end
 J-150           	884         	4           	DIURNAL         	;High at Hamilton Run
 J-201           	896         	13          	DIURNAL         	;High & Walnut
 J-202           	906         	16          	DIURNAL         	;High & Elm
 J-203           	918         	19          	DIURNAL         	;High & Orchard
 J-204           	930         	14          	DIURNAL         	;High & SR 142
 J-205           	936         	22          	DIURNAL         	;High & Commerce
 J-206           	941         	16          	DIURNAL         	;High St E end
 J-211           	900         	11          	DIURNAL         	;Third & Walnut
 J-212           	911         	14          	DIURNAL         	;Third & Elm
 J-213           	925         	14          	DIURNAL         	;Third & Orchard
 J-214           	941         	11          	DIURNAL         	;SR 142 at tank drive
 J-221           	944         	16          	DIURNAL         	;Orchard at Winesap
 J-222           	960         	26          	DIURNAL         	;Maple Glen Care Ctr
 J-223           	972         	19          	DIURNAL         	;Winesap & Jonathan
 J-224           	966         	16          	DIURNAL         	;Jonathan & Cortland
 J-225           	955         	14          	DIURNAL         	;SR 142 at Cortland
 J-226           	968         	14          	DIURNAL         	;Winesap Ct
 J-227           	978         	13          	DIURNAL         	;Rome Beauty Dr (high pt)
 J-231           	893         	11          	DIURNAL         	;Mill & Walnut
 J-232           	902         	14          	DIURNAL         	;Mill & Elm
 J-233           	914         	22          	DIURNAL         	;Mill & Orchard - apts
 J-234           	924         	13          	DIURNAL         	;Mill & SR 142
 J-235           	930         	29          	DIURNAL         	;Commerce Pkwy N
 J-236           	934         	54          	DIURNAL         	;Commerce Pkwy E - cold storage
 J-241           	899         	11          	DIURNAL         	;Elm St S
 J-242           	909         	29          	DIURNAL         	;High School
 J-243           	917         	13          	DIURNAL         	;SR 142 S limit

[RESERVOIRS]
;ID              	Head        	Pattern
 R-1             	884.0       	                	;WTP clearwell, normal operating level
 R-2             	1084.0      	                	;Little Darby Rural Water District side of master meter, gauge HGL 06/2024

[TANKS]
;ID              	Elevation   	InitLevel   	MinLevel    	MaxLevel    	Diameter    	MinVol      	VolCurve
 T-1             	1047.0      	30.0        	0           	35.0        	50.0        	0           	                	;SR 142 elevated, 0.5 MG, overflow 1082.0

[PIPES]
;ID              	Node1           	Node2           	Length      	Diameter    	Roughness   	MinorLoss   	Status
 P-001           	J-100           	J-101           	1000        	12          	105         	0           	Open  	;12 CI 1958 WTP to Canal
 P-002           	J-101           	J-102           	715         	12          	105         	0           	Open  	;12 CI 1958
 P-003           	J-102           	J-103           	690         	12          	105         	0           	Open  	;12 CI 1958
 P-004           	J-103           	J-104           	720         	12          	105         	0           	Open  	;12 CI 1958
 P-005           	J-104           	J-150           	550         	12          	105         	0           	Open  	;12 CI 1958 culvert W, V-114
 P-006           	J-150           	J-201           	565         	12          	105         	0           	Open  	;12 CI 1958 culvert E, V-117
 P-007           	J-201           	J-202           	890         	12          	115         	0           	Open  	;12 DI 1974
 P-008           	J-202           	J-203           	1120        	12          	115         	0           	Open  	;12 DI 1974
 P-009           	J-203           	J-204           	1200        	12          	115         	0           	Open  	;12 DI 1974
 P-010           	J-204           	J-214           	1015        	12          	125         	0           	Open  	;12 DI 1988 tank main
 P-011           	J-214           	T-1             	370         	12          	125         	0           	Open  	;12 DI 1988 tank riser
 P-012           	J-204           	J-205           	1220        	8           	120         	0           	Open  	;8 DI 1988
 P-013           	J-205           	J-206           	1100        	8           	120         	0           	Open  	;8 DI 1988
 P-101           	J-101           	J-111           	815         	6           	80          	0           	Open  	;6 CI 1936
 P-102           	J-102           	J-112           	790         	6           	80          	0           	Open  	;6 CI 1936
 P-103           	J-103           	J-113           	820         	8           	90          	0           	Open  	;8 CI 1958
 P-104           	J-104           	J-114           	800         	6           	80          	0           	Open  	;6 CI 1936
 P-105           	J-111           	J-112           	715         	6           	80          	0           	Open  	;6 CI 1936
 P-106           	J-112           	J-113           	690         	6           	80          	0           	Open  	;6 CI 1936
 P-107           	J-113           	J-114           	720         	6           	80          	0           	Open  	;6 CI 1936
 P-108           	J-111           	J-121           	800         	6           	85          	0           	Open  	;6 CI 1949
 P-109           	J-112           	J-122           	815         	6           	85          	0           	Open  	;6 CI 1949
 P-110           	J-113           	J-123           	790         	6           	85          	0           	Open  	;6 CI 1949
 P-111           	J-121           	J-122           	720         	6           	85          	0           	Open  	;6 CI 1949
 P-112           	J-122           	J-123           	700         	6           	85          	0           	Open  	;6 CI 1949
 P-121           	J-101           	J-131           	815         	6           	80          	0           	Open  	;6 CI 1936
 P-122           	J-102           	J-132           	790         	6           	80          	0           	Open  	;6 CI 1936
 P-123           	J-103           	J-133           	820         	6           	80          	0           	Open  	;6 CI 1936
 P-124           	J-104           	J-134           	800         	6           	80          	0           	Open  	;6 CI 1936
 P-125           	J-131           	J-132           	715         	6           	80          	0           	Open  	;6 CI 1936
 P-126           	J-132           	J-133           	690         	6           	80          	0           	Open  	;6 CI 1936
 P-127           	J-133           	J-134           	720         	6           	80          	0           	Open  	;6 CI 1936
 P-128           	J-132           	J-141           	800         	6           	85          	0           	Open  	;6 CI 1949
 P-129           	J-133           	J-142           	815         	6           	85          	0           	Open  	;6 CI 1949
 P-130           	J-141           	J-142           	690         	6           	85          	0           	Open  	;6 CI 1949
 P-151           	J-114           	J-211           	1120        	6           	58          	0           	Open  	;6 CI 1936 Third St bridge hanger
 P-152           	J-134           	J-231           	1100        	4           	50          	0           	Open  	;4 CI 1936 Mill St crossing
 P-201           	J-201           	J-211           	815         	6           	95          	0           	Open  	;6 CI 1961
 P-202           	J-202           	J-212           	790         	6           	95          	0           	Open  	;6 CI 1961
 P-203           	J-203           	J-213           	920         	8           	115         	0           	Open  	;8 DI 1974
 P-204           	J-211           	J-212           	900         	6           	95          	0           	Open  	;6 CI 1961
 P-205           	J-212           	J-213           	1120        	6           	95          	0           	Open  	;6 CI 1961
 P-206           	J-213           	J-214           	1195        	8           	115         	0           	Open  	;8 DI 1974
 P-211           	J-213           	J-221           	1020        	8           	130         	0           	Open  	;8 PVC 1996
 P-212           	J-221           	J-222           	895         	8           	130         	0           	Open  	;8 PVC 1996
 P-213           	J-222           	J-223           	910         	8           	130         	0           	Open  	;8 PVC 1996
 P-214           	J-223           	J-224           	850         	8           	130         	0           	Open  	;8 PVC 1996
 P-215           	J-224           	J-225           	800         	8           	130         	0           	Open  	;8 PVC 1996
 P-216           	J-225           	J-214           	860         	8           	130         	0           	Open  	;8 PVC 1996
 P-217           	J-222           	J-226           	775         	6           	130         	0           	Open  	;6 PVC 1998
 P-218           	J-226           	J-227           	935         	6           	130         	0           	Open  	;6 PVC 2003
 P-219           	J-223           	J-227           	875         	6           	130         	0           	Open  	;6 PVC 2003
 P-221           	J-201           	J-231           	800         	6           	95          	0           	Open  	;6 CI 1961
 P-222           	J-202           	J-232           	915         	6           	95          	0           	Open  	;6 CI 1961
 P-223           	J-203           	J-233           	990         	8           	115         	0           	Open  	;8 DI 1974
 P-224           	J-204           	J-234           	1020        	8           	120         	0           	Open  	;8 DI 1988
 P-225           	J-205           	J-235           	1000        	8           	120         	0           	Open  	;8 DI 1988
 P-226           	J-206           	J-236           	1015        	8           	120         	0           	Open  	;8 DI 1988
 P-227           	J-231           	J-232           	895         	6           	95          	0           	Open  	;6 CI 1961
 P-228           	J-232           	J-233           	1125        	6           	95          	0           	Open  	;6 CI 1961
 P-229           	J-233           	J-234           	1200        	8           	115         	0           	Open  	;8 DI 1974
 P-230           	J-234           	J-235           	1215        	8           	120         	0           	Open  	;8 DI 1988
 P-231           	J-235           	J-236           	1090        	8           	120         	0           	Open  	;8 DI 1988
 P-232           	J-232           	J-241           	1020        	6           	95          	0           	Open  	;6 CI 1961
 P-233           	J-233           	J-242           	1000        	8           	115         	0           	Open  	;8 DI 1974
 P-234           	J-234           	J-243           	1015        	8           	120         	0           	Open  	;8 DI 1988
 P-235           	J-241           	J-242           	1095        	6           	95          	0           	Open  	;6 CI 1966
 P-236           	J-242           	J-243           	1220        	8           	115         	0           	Open  	;8 DI 1974
 P-900           	R-2             	J-206           	2600        	6           	130         	12          	Closed	;6 PVC 2009 LDRWD emergency interconnect, V-301 normally CLOSED

[PUMPS]
;ID              	Node1           	Node2           	Parameters
 HSP-1           	R-1             	J-100           	HEAD HSP	;Lead high service pump, constant speed
 HSP-2           	R-1             	J-100           	HEAD HSP	;Lag high service pump, constant speed

[VALVES]
;ID              	Node1           	Node2           	Diameter    	Type	Setting     	MinorLoss   

[TAGS]

[DEMANDS]
;Junction        	Demand      	Pattern         	Category

[STATUS]
;ID              	Status/Setting
 HSP-1           	Open
 HSP-2           	Closed

[PATTERNS]
;ID              	Multipliers
 DIURNAL         	0.55    	0.50    	0.48    	0.48    	0.55    	0.80    
 DIURNAL         	1.25    	1.50    	1.35    	1.20    	1.10    	1.05    
 DIURNAL         	1.05    	1.00    	0.95    	1.00    	1.15    	1.35    
 DIURNAL         	1.50    	1.40    	1.20    	1.00    	0.85    	0.74    

[CURVES]
;ID              	X-Value     	Y-Value
;PUMP: HSP-1 / HSP-2 design point, field verified 05/2025
 HSP             	800         	207         

[CONTROLS]
LINK HSP-1 OPEN IF NODE T-1 BELOW 26
LINK HSP-1 CLOSED IF NODE T-1 ABOVE 33
LINK HSP-2 OPEN IF NODE T-1 BELOW 22
LINK HSP-2 CLOSED IF NODE T-1 ABOVE 29

[RULES]

[ENERGY]
 Global Efficiency  	75
 Global Price       	0
 Demand Charge      	0

[EMITTERS]
;Junction        	Coefficient

[QUALITY]

[SOURCES]

[REACTIONS]
 Order Bulk            	1
 Order Tank            	1
 Order Wall            	1
 Global Bulk           	0
 Global Wall           	0
 Limiting Potential    	0
 Roughness Correlation 	0

[MIXING]

[TIMES]
 Duration            	120:00
 Hydraulic Timestep  	1:00
 Quality Timestep    	0:05
 Pattern Timestep    	1:00
 Pattern Start       	0:00
 Report Timestep     	1:00
 Report Start        	0:00
 Start ClockTime     	12 am
 Statistic           	None

[REPORT]
 Status             	No
 Summary            	No
 Page               	0

[OPTIONS]
 Units               	GPM
 Headloss            	H-W
 Specific Gravity    	1
 Viscosity           	1
 Trials              	40
 Accuracy            	0.001
 CHECKFREQ           	2
 MAXCHECK            	10
 DAMPLIMIT           	0
 Unbalanced          	Continue 10
 Pattern             	DIURNAL
 Demand Multiplier   	1.0
 Emitter Exponent    	0.5
 Quality             	None mg/L
 Diffusivity         	1
 Tolerance           	0.01

[COORDINATES]
;Node            	X-Coord           	Y-Coord
 J-100           	200.000           	0.000             
 J-101           	1200.000          	0.000             
 J-102           	1900.000          	0.000             
 J-103           	2600.000          	0.000             
 J-104           	3300.000          	0.000             
 J-111           	1200.000          	800.000           
 J-112           	1900.000          	800.000           
 J-113           	2600.000          	800.000           
 J-114           	3300.000          	800.000           
 J-121           	1200.000          	1600.000          
 J-122           	1900.000          	1600.000          
 J-123           	2600.000          	1600.000          
 J-131           	1200.000          	-800.000          
 J-132           	1900.000          	-800.000          
 J-133           	2600.000          	-800.000          
 J-134           	3300.000          	-800.000          
 J-141           	1900.000          	-1600.000         
 J-142           	2600.000          	-1600.000         
 J-150           	3850.000          	0.000             
 J-201           	4400.000          	0.000             
 J-202           	5300.000          	0.000             
 J-203           	6400.000          	0.000             
 J-204           	7600.000          	0.000             
 J-205           	8800.000          	0.000             
 J-206           	9900.000          	0.000             
 J-211           	4400.000          	800.000           
 J-212           	5300.000          	800.000           
 J-213           	6400.000          	900.000           
 J-214           	7600.000          	1000.000          
 J-221           	6400.000          	1900.000          
 J-222           	7200.000          	2300.000          
 J-223           	8000.000          	2700.000          
 J-224           	8700.000          	2200.000          
 J-225           	8100.000          	1700.000          
 J-226           	6900.000          	3000.000          
 J-227           	7700.000          	3500.000          
 J-231           	4400.000          	-800.000          
 J-232           	5300.000          	-900.000          
 J-233           	6400.000          	-1000.000         
 J-234           	7600.000          	-1000.000         
 J-235           	8800.000          	-1000.000         
 J-236           	9900.000          	-1000.000         
 J-241           	5300.000          	-1900.000         
 J-242           	6400.000          	-2000.000         
 J-243           	7600.000          	-2000.000         
 R-1             	-300.000          	0.000             
 R-2             	11300.000         	200.000           
 T-1             	7950.000          	1150.000          

[VERTICES]
;Link            	X-Coord           	Y-Coord

[LABELS]
;X-Coord          	Y-Coord         	Label & Anchor Node
 -300               500                "WTP"
 3650               -350               "Hamilton Run"
 11000              500                "LDRWD meter"

[BACKDROP]
 DIMENSIONS     	-900.000          	-2500.000         	11900.000         	4000.000
 UNITS          	Feet
 FILE           	
 OFFSET         	0.00              	0.00

[END]
```

## DF\_Flow\_Tests\_Oct2026.xlsx

[Open the file](inputs/DF_Flow_Tests_Oct2026.xlsx) · Excel workbook, 8 KB

**Sheet: Flow tests**

| Darby Fork hydrant flow tests - October 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Crew: E. Ortega, K. Harper. Gauge readings corrected to junction elevation. One flowing hydrant per test, 2.5 in outlet(s), diffuser with pitot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Date | Time | Residual hydrant | Residual junction | Flow hydrant | Flow junction | Static (psi) | Residual (psi) | Flow (gpm) | Tank T-1 (ft) | HSP-1 | HSP-2 | System delivery that day (kgal) | Remarks |
| FT-26-01 | 2026-10-06 | 09:20 | H-33 | J-113 | H-32 | J-112 | 77 | 72 | 960 | 28.6 | On | Off | 878 |   |
| FT-26-02 | 2026-10-06 | 10:35 | H-44 | J-133 | H-43 | J-132 | 83 | 75 | 940 | 29.3 | On | Off | 878 | Some rust, cleared in 4 min |
| FT-26-03 | 2026-10-07 | 09:15 | H-112 | J-242 | H-110 | J-241 | 73 | 69 | 900 | 30.8 | Off | Off | 868 | Both pumps off |
| FT-26-04 | 2026-10-07 | 10:30 | H-130 | J-223 | H-135 | J-226 | 44 | 36 | 1060 | 29.9 | Off | Off | 868 | Both pumps off |
| FT-26-05 | 2026-10-07 | 13:10 | H-139 | J-235 | H-141 | J-236 | 62 | 56 | 1130 | 28.5 | Off | Off | 868 | Cold storage dock crew notified |

**Sheet: Hydrant index**

| Hydrant | Model junction | Location | Note |
|---|---|---|---|
| H-11 | J-101 | High St &amp; Canal St | NE cor |
| H-17 | J-102 | High St &amp; Front St | SW cor |
| H-24 | J-103 | High St &amp; Main St | front of Village Hall |
| H-26 | J-104 | High St &amp; Water St | W of V-114 |
| H-31 | J-111 | Third St &amp; Canal St |   |
| H-32 | J-112 | Third St &amp; Front St |   |
| H-33 | J-113 | Third St &amp; Main St |   |
| H-35 | J-114 | Third St &amp; Water St | W end of bridge |
| H-36 | J-121 | Fifth St &amp; Canal St |   |
| H-37 | J-122 | Fifth St &amp; Front St | Darby Fork Elementary |
| H-38 | J-123 | Fifth St &amp; Main St |   |
| H-42 | J-131 | Mill St &amp; Canal St |   |
| H-43 | J-132 | Mill St &amp; Front St |   |
| H-44 | J-133 | Mill St &amp; Main St |   |
| H-46 | J-134 | Mill St &amp; Water St |   |
| H-48 | J-141 | Front St, south end | blow-off too |
| H-49 | J-142 | Main St, south end |   |
| H-61 | J-150 | 230 E. High St | inside culvert work limits |
| H-71 | J-201 | High St &amp; Walnut St | E of V-117 |
| H-74 | J-202 | High St &amp; Elm St |   |
| H-79 | J-203 | High St &amp; Orchard Rd |   |
| H-84 | J-204 | High St &amp; SR 142 |   |
| H-88 | J-205 | High St &amp; Commerce Pkwy |   |
| H-91 | J-206 | High St, east end | near LDRWD meter vault |
| H-95 | J-211 | Third St &amp; Walnut St |   |
| H-97 | J-212 | Third St &amp; Elm St |   |
| H-99 | J-213 | Third St &amp; Orchard Rd |   |
| H-101 | J-214 | SR 142 at tank drive |   |
| H-103 | J-231 | Mill St &amp; Walnut St |   |
| H-104 | J-232 | Mill St &amp; Elm St |   |
| H-105 | J-233 | Mill St &amp; Orchard Rd | Hamilton Landing Apts |
| H-107 | J-234 | Mill St &amp; SR 142 |   |
| H-110 | J-241 | Elm St, south end |   |
| H-112 | J-242 | 2000 Orchard Rd S | Darby Fork High School |
| H-114 | J-243 | SR 142, south corp. limit |   |
| H-124 | J-221 | Orchard Rd &amp; Winesap Dr |   |
| H-128 | J-222 | 415 Winesap Dr | Maple Glen Care Center |
| H-130 | J-223 | Winesap Dr &amp; Jonathan Ct |   |
| H-131 | J-224 | Jonathan Ct &amp; Cortland Dr |   |
| H-133 | J-225 | SR 142 &amp; Cortland Dr |   |
| H-135 | J-226 | Winesap Ct |   |
| H-137 | J-227 | Rome Beauty Dr | high point |
| H-139 | J-235 | Commerce Pkwy, north leg |   |
| H-141 | J-236 | 880 Commerce Pkwy | Prairie Star Cold Storage |

## DF\_Plant\_Log\_Nov2026.xlsx

[Open the file](inputs/DF_Plant_Log_Nov2026.xlsx) · Excel workbook, 22 KB

**Sheet: Daily**

| Village of Darby Fork WTP - Daily Production Log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| November 2026 (through 11/17)   \|   Operated by Tri-Rivers Utility Operations   \|   K. Harper, plant superintendent |   |   |   |   |   |   |   |   |   |   |
| Date | Day | HSP-1 run hrs | HSP-2 run hrs | Pumped to system (kgal) | Tank level 0000 start (ft) | Tank level 2400 end (ft) | Tank min (ft) | Tank max (ft) | Cl2 at entry pt (mg/L) | Remarks |
| 2026-11-01 | Sun | 17.1 | 0 | 857 | 29.4 | 30.8 | 26 | 33 | 1.21 |   |
| 2026-11-02 | Mon | 16.8 | 0 | 840 | 30.8 | 30.7 | 26 | 33 | 1.18 | Filter 2 backwash AM |
| 2026-11-03 | Tue | 16.9 | 0 | 847 | 30.7 | 30.6 | 26 | 33 | 1.25 |   |
| 2026-11-04 | Wed | 16.6 | 0 | 834 | 30.6 | 30.9 | 26 | 33 | 1.19 |   |
| 2026-11-05 | Thu | 16.4 | 0 | 823 | 30.9 | 31 | 26 | 33 | 1.17 |   |
| 2026-11-06 | Fri | 16.6 | 0 | 832 | 31 | 30.8 | 26 | 33 | 1.25 | Softener 1 regen |
| 2026-11-07 | Sat | 16 | 0 | 797 | 30.8 | 26.7 | 26 | 33 | 1.38 |   |
| 2026-11-08 | Sun | 17.8 | 0 | 887 | 26.7 | 28.3 | 25.8 | 33 | 1.35 |   |
| 2026-11-09 | Mon | 17.2 | 0 | 862 | 28.3 | 31 | 26 | 33 | 1.34 | Monthly TC samples pulled, all sites |
| 2026-11-10 | Tue | 16.4 | 0 | 821 | 31 | 31 | 26 | 33 | 1.21 |   |
| 2026-11-11 | Wed | 16 | 0 | 795 | 31 | 26.8 | 26 | 33 | 1.28 | Holiday - school, Village Hall closed |
| 2026-11-12 | Thu | 18 | 0 | 900 | 26.8 | 30.7 | 25.9 | 33 | 1.22 | VFD hose testing at station, est. 6 kgal |
| 2026-11-13 | Fri | 17 | 0 | 851 | 30.7 | 30.5 | 26 | 33 | 1.19 |   |
| 2026-11-14 | Sat | 16.4 | 0 | 817 | 30.5 | 27.4 | 26 | 33 | 1.18 |   |
| 2026-11-15 | Sun | 16.9 | 0 | 838 | 27.4 | 26.6 | 25.9 | 33 | 1.2 |   |
| 2026-11-16 | Mon | 17.9 | 0 | 895 | 26.6 | 30.9 | 25.9 | 33 | 1.38 | HSP-2 due for monthly exercise 11/24 |
| 2026-11-17 | Tue | 16.5 | 0 | 823 | 30.9 | 27.9 | 26 | 33 | 1.36 |   |
| MTD |   | 286.5 |   | 14319 |   |   |   |   |   |   |

**Sheet: Hourly trend**

| SCADA hourly snapshot (top of hour), 11/4 - 11/17 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date / time | Tank T-1 level (ft) | HSP-1 (1=on) | HSP-2 (1=on) | HS flow (gpm) | Plant discharge (psi) | Village Hall, High &amp; Main (psi) | Maple Glen (psi) |
| 2026-11-04 | 30.6 | 1 | 0 | 812 | 87.6 | 81 | 51.2 |
| 2026-11-04 01:00 | 32.7 | 1 | 0 | 803 | 88.5 | 82.2 | 52.1 |
| 2026-11-04 02:00 | 32 | 0 | 0 | 0 | 83.7 | 79.5 | 51.5 |
| 2026-11-04 03:00 | 30.9 | 0 | 0 | 0 | 82.5 | 78.9 | 50.6 |
| 2026-11-04 04:00 | 29.7 | 0 | 0 | 0 | 82.4 | 77.7 | 50.5 |
| 2026-11-04 05:00 | 28.4 | 0 | 0 | 0 | 81.5 | 77.4 | 50.8 |
| 2026-11-04 06:00 | 26.6 | 0 | 0 | 0 | 80.4 | 76.3 | 48.3 |
| 2026-11-04 07:00 | 26.4 | 1 | 0 | 848 | 85.2 | 78.5 | 49.1 |
| 2026-11-04 08:00 | 26.4 | 1 | 0 | 848 | 84.8 | 78.8 | 48.8 |
| 2026-11-04 09:00 | 26.6 | 1 | 0 | 854 | 85.3 | 79.1 | 49.2 |
| 2026-11-04 10:00 | 27.3 | 1 | 0 | 845 | 85.6 | 79.6 | 49.5 |
| 2026-11-04 11:00 | 28.1 | 1 | 0 | 841 | 86.3 | 79.7 | 49.7 |
| 2026-11-04 12:00 | 29 | 1 | 0 | 834 | 86.6 | 80.5 | 50.2 |
| 2026-11-04 13:00 | 30 | 1 | 0 | 828 | 87.1 | 80.6 | 50.8 |
| 2026-11-04 14:00 | 31 | 1 | 0 | 820 | 87.2 | 80.6 | 51 |
| 2026-11-04 15:00 | 32.1 | 1 | 0 | 818 | 88.2 | 81.6 | 51.9 |
| 2026-11-04 16:00 | 32.9 | 0 | 0 | 0 | 83.5 | 79.1 | 51.5 |
| 2026-11-04 17:00 | 30.1 | 0 | 0 | 0 | 82.1 | 78 | 50 |
| 2026-11-04 18:00 | 27 | 0 | 0 | 0 | 80 | 76.5 | 48.7 |
| 2026-11-04 19:00 | 26 | 1 | 0 | 855 | 85.2 | 78.1 | 49.6 |
| 2026-11-04 20:00 | 26.1 | 1 | 0 | 856 | 85.3 | 78.9 | 49 |
| 2026-11-04 21:00 | 26.8 | 1 | 0 | 836 | 85.7 | 79.3 | 49.7 |
| 2026-11-04 22:00 | 27.8 | 1 | 0 | 837 | 86.3 | 80.2 | 49.6 |
| 2026-11-04 23:00 | 29.2 | 1 | 0 | 828 | 87.3 | 80.4 | 49.9 |
| 2026-11-05 | 30.9 | 1 | 0 | 808 | 88 | 81.6 | 51.7 |
| 2026-11-05 01:00 | 32.9 | 1 | 0 | 796 | 88.7 | 82.5 | 52.1 |
| 2026-11-05 02:00 | 31.9 | 0 | 0 | 0 | 82.7 | 79.3 | 52.1 |
| 2026-11-05 03:00 | 30.8 | 0 | 0 | 0 | 83.3 | 78.3 | 50.8 |
| 2026-11-05 04:00 | 29.6 | 0 | 0 | 0 | 82.5 | 78.8 | 50.6 |
| 2026-11-05 05:00 | 28.4 | 0 | 0 | 0 | 81.7 | 77.8 | 49.7 |
| 2026-11-05 06:00 | 26.5 | 0 | 0 | 0 | 81 | 75.9 | 48.5 |
| 2026-11-05 07:00 | 26.5 | 1 | 0 | 853 | 85.5 | 78.7 | 49.1 |
| 2026-11-05 08:00 | 26.4 | 1 | 0 | 838 | 85 | 78.5 | 48.9 |
| 2026-11-05 09:00 | 26.8 | 1 | 0 | 847 | 85.4 | 79.2 | 49.3 |
| 2026-11-05 10:00 | 27.4 | 1 | 0 | 837 | 85.9 | 79.5 | 49.8 |
| 2026-11-05 11:00 | 28.3 | 1 | 0 | 832 | 86.2 | 79.3 | 50.4 |
| 2026-11-05 12:00 | 29.2 | 1 | 0 | 837 | 86.5 | 80 | 50 |
| 2026-11-05 13:00 | 30.2 | 1 | 0 | 825 | 87.1 | 81.2 | 50.9 |
| 2026-11-05 14:00 | 31.2 | 1 | 0 | 814 | 86.7 | 81.5 | 51.3 |
| 2026-11-05 15:00 | 32.3 | 1 | 0 | 805 | 87.9 | 81 | 52.8 |
| 2026-11-05 16:00 | 32.2 | 0 | 0 | 0 | 83.3 | 78.8 | 51.1 |
| 2026-11-05 17:00 | 29.5 | 0 | 0 | 0 | 80.9 | 77.2 | 49.4 |
| 2026-11-05 18:00 | 26.4 | 0 | 0 | 0 | 80.2 | 75.1 | 48.1 |
| 2026-11-05 19:00 | 26 | 1 | 0 | 856 | 85.5 | 78.1 | 48.4 |
| 2026-11-05 20:00 | 26.2 | 1 | 0 | 851 | 85.5 | 78.4 | 48.8 |
| 2026-11-05 21:00 | 26.9 | 1 | 0 | 837 | 85.4 | 79 | 49.7 |
| 2026-11-05 22:00 | 28 | 1 | 0 | 836 | 87 | 79.9 | 49.8 |
| 2026-11-05 23:00 | 29.4 | 1 | 0 | 818 | 87 | 80.2 | 50 |
| 2026-11-06 | 31 | 1 | 0 | 815 | 88.4 | 81.8 | 51.7 |
| 2026-11-06 01:00 | 33 | 0 | 0 | 0 | 84 | 79.3 | 51.9 |
| 2026-11-06 02:00 | 31.8 | 0 | 0 | 0 | 83.3 | 78.7 | 50.9 |
| 2026-11-06 03:00 | 30.7 | 0 | 0 | 0 | 82.4 | 78.6 | 50.9 |
| 2026-11-06 04:00 | 29.5 | 0 | 0 | 0 | 82.2 | 78.5 | 50.4 |
| 2026-11-06 05:00 | 28.2 | 0 | 0 | 0 | 81.8 | 77.6 | 49.4 |
| 2026-11-06 06:00 | 26.3 | 0 | 0 | 0 | 79.7 | 76.2 | 48.3 |
| 2026-11-06 07:00 | 26.4 | 1 | 0 | 856 | 85.1 | 78.8 | 49.3 |
| 2026-11-06 08:00 | 26.4 | 1 | 0 | 838 | 85.3 | 78.4 | 48.8 |
| 2026-11-06 09:00 | 26.6 | 1 | 0 | 842 | 85.6 | 79.1 | 49.5 |

… (278 more rows in the original file)

**Sheet: System data**

| System data for outage planning - K. Harper 11/17/2026 |   |   |
|---|---|---|
| Item | Value | Notes |
| High service pumps | HSP-1 (lead), HSP-2 (lag) | Identical, constant speed. Design point 800 gpm at 207 ft TDH. Only two units. |
| Pump controls, AUTO | HSP-1 on 26 ft / off 33 ft; HSP-2 on 22 ft / off 29 ft | Off tank T-1 level. |
| Pump controls, HAND | Runs continuously | Ignores tank level. Altitude valve at T-1 closes at 35 ft. |
| WTP filter capacity | 1,600 gpm | Enough for both pumps for the length of the outage. |
| Tank T-1 (SR 142) | 0.5 MG elevated, 50 ft dia. | Bottom of range El. 1047.0, overflow El. 1082.0. Levels on this sheet are feet above El. 1047.0. |
| Fire reserve level, T-1 | 16 ft | About 235,000 gal. |
| LDRWD interconnect | 8 x 6 in meter vault, High St east end; V-301 | Normally closed. Opened by hand, then left open. Gauge on LDRWD side reads hydraulic grade El. 1084, steady. |
| Interconnect agreement limits | 250 gpm at any time; 300,000 gal in any day | Little Darby Rural Water District, Tamika Armstrong, general manager. 48 hours notice. |
| Interconnect rate | \$6.85 per 1,000 gal | 2026 rate. |
| Disinfection | Free chlorine, both systems |   |
| SCADA pressure points | Plant discharge; Village Hall; Maple Glen | Can be alarmed, with call-out to the on-call operator. Pumps can be started remotely, about 5 minutes. |

## DF\_System\_Map\_2026.pdf

[Open the file](inputs/DF_System_Map_2026.pdf) · PDF, 69 KB

```
P-001  12"
P-002  12"
P-003  12"
P-004  12"
P-005  12"
P-006  12"
P-007  12"
P-008  12"
P-009  12"
P-010  12"
P-012  8"
P-013  8"
P-101  6"
P-102  6"
P-103  8"
P-104  6"
P-105  6"
P-106  6"
P-107  6"
P-108  6"
P-109  6"
P-110  6"
P-111  6"
P-112  6"
P-121  6"
P-122  6"
P-123  6"
P-124  6"
P-125  6"
P-126  6"
P-127  6"
P-128  6"
P-129  6"
P-130  6"
P-151  6"
P-152  4"
P-201  6"
P-202  6"
P-203  8"
P-204  6"
P-205  6"
P-206  8"
P-211  8"
P-212  8"
P-213  8"
P-214  8"
P-215  8"
P-216  8"
P-217  6"
P-218  6"
P-219  6"
P-221  6"
P-222  6"
P-223  8"
P-224  8"
P-225  8"
P-226  8"
P-227  6"
P-228  6"
P-229  8"
P-230  8"
P-231  8"
P-232  6"
P-233  8"
P-234  8"
P-235  6"
P-236  8"
P-900  6"
HAMILTON RUN
P-011  12"
J-100
El. 886
J-101
El. 889
J-102
El. 893
J-103
El. 896
J-104
El. 892
J-111
El. 895
J-112
El. 899
J-113
El. 901
J-114
El. 897
J-121
El. 903
J-122
El. 905
J-123
El. 908
J-131
El. 884
J-132
El. 887
J-133
El. 889
J-134
El. 886
J-141
El. 885
J-142
El. 887
J-150
El. 884
J-201
El. 896
J-202
El. 906
J-203
El. 918
J-204
El. 930
J-205
El. 936
J-206
El. 941
J-211
El. 900
J-212
El. 911
J-213
El. 925
J-214
El. 941
J-221
El. 944
J-222
El. 960
J-223
El. 972
J-224
El. 966
J-225
El. 955
J-226
El. 968
J-227
El. 978
J-231
El. 893
J-232
El. 902
J-233
El. 914
J-234
El. 924
J-235
El. 930
J-236
El. 934
J-241
El. 899
J-242
El. 909
J-243
El. 917
WTP clearwell R-1
HSP-1, HSP-2
LDRWD interconnect R-2
(normally closed, V-301)
Tank T-1, 0.5 MG
Overflow El. 1082
HIGH ST
THIRD ST
FIFTH ST
MILL ST
CANAL
FRONT
MAIN
WATER
WALNUT
ELM
ORCHARD RD
SR 142
COMMERCE PKWY
Village Hall
Darby Fork Elem.
(Fifth & Front)
High School
Maple Glen
Care Center
Prairie Star
Cold Storage
Hamilton Landing Apts
V-114
V-117
N
1,000 ft (approx.)
12 in main
8 in main
6 in main
4 in main
Normally closed
VILLAGE OF DARBY FORK - WATER DISTRIBUTION SYSTEM MAP
Schematic for planning use. Node and pipe numbers match hydraulic model DF-WDS-2025-R2. Elevations NAVD88, ft. Verify field locations before digging.
Prepared by Tri-Rivers Utility Operations, Columbus, OH.  Map rev. 02/2026.
```

## Fire\_Dept\_Needed\_Flows.docx

[Open the file](inputs/Fire_Dept_Needed_Flows.docx) · Word document, 37 KB

#### Darby Fork Volunteer Fire Department

To: Martha Lee, Service Director  
From: Terrence Abernathy, Fire Chief  
Date: November 17, 2026  
Re: High Street water main outage, November 30 to December 4

Martha, these are the six places I care about most while the High Street main is out. Flows are what we pre-plan for, at 20 psi left in the main.

| **Site**                                      | **Hydrant** | **Needed flow (gpm)** | **Duration** | **Remarks**                        |
|-----------------------------------------------|-------------|-----------------------|--------------|------------------------------------|
| Downtown block, High and Main                 | H-24        | 2,000                 | 2 hr         | Attached brick, no sprinklers      |
| Darby Fork Elementary, 5th and Front          | H-37        | 1,500                 | 2 hr         | In session all week                |
| Darby Fork High School, Orchard Rd S          | H-112       | 2,000                 | 2 hr         | Sprinklered except gym. In session |
| Maple Glen Care Center, 415 Winesap           | H-128       | 1,500                 | 2 hr         | 94 beds, sprinklered               |
| Prairie Star Cold Storage, 880 Commerce       | H-141       | 2,000                 | 2 hr         | Sprinklered, ammonia on site       |
| Hamilton Landing Apartments, Mill and Orchard | H-105       | 1,500                 | 2 hr         | 3 story, wood frame                |

For each one I need to know what we can really count on that week. If any of them comes up short, tell me how many gpm short and whether starting a pump at the plant fixes it. Engine 1 carries 1,000 gallons. I can get two 3,000 gallon tankers staged through mutual aid, but I need to ask for them by Wednesday the 25th.

We also know we lose H-61 for the week. If any other hydrant is affected, let me know so we can bag it and tell dispatch.

T. Abernathy

## High\_St\_Culvert\_Water\_Outage\_Plan\_RevB.pdf

[Open the file](inputs/High_St_Culvert_Water_Outage_Plan_RevB.pdf) · PDF, 52 KB

```
--- page 1 of 2 ---
HAMILTON RUN
EAST HIGH STREET
WATER ST
WALNUT ST
V-114
12" GV, CLOSE
V-117
12" GV, CLOSE
Work limits: remove culvert and 110 LF of
12" CI. Install box culvert and 12" DI, restrained,
2 ft below new invert
H-61 OUT OF SERVICE
H-26
2" temporary service line from H-26 to 14 services, 204 to 248 E. High St
12" CI 1958
12" DI 1974 E of Walnut
to WTP
HIGH STREET CULVERT REPLACEMENT AT HAMILTON RUN
Water main isolation plan - not to scale (N up)
Village of Darby Fork Project 2026-07
Buckeye Valley Bridge & Excavating, Inc.
Prepared: N. Bell, project manager
Sheet 1 of 2
Rev A  10/29/2026  first issue
Rev B  11/16/2026  start moved to midnight; temp service from H-26

--- page 2 of 2 ---
Valve
Location
Model pipe
Action
Turned 11/12?
V-114
12" GV, High St, 25 ft E of Water St
P-005
Close
Yes, holds
V-117
12" GV, High St, 30 ft W of Walnut St
P-006
Close
Yes, holds
V-301
8" GV, LDRWD meter vault, High St E end
P-900
Normally closed
Yes
Step
When
What
Who
1
Sun 11/29, by 11:30 pm
Charge temporary service line from H-26,
move 14 services over
Buckeye Valley
2
Sun 11/29, midnight
Tank at 32 ft, HSP-1 running, HSP-2 off.
Close V-114, then V-117
K. Harper
3
Mon 11/30, 12:30 am
Confirm shutdown holds at H-61, bag hydrant
K. Harper
4
Mon 11/30 to Thu 12/3
Cut out main, set box culvert, lay 12" DI
Buckeye Valley
5
Fri 12/4
Pressure test, disinfect, flush, bacteria samples
Buckeye Valley,
K. Harper
6
Fri 12/4, midnight
Open V-117, then V-114. Return pumps
and V-301 to normal
K. Harper
WATER OUTAGE PLAN - REV B
High Street Culvert Replacement, Project 2026-07            Sheet 2 of 2
Window
Close:     12:00 midnight, Sunday night November 29 going into Monday November 30, 2026
Reopen:  12:00 midnight at the end of Friday December 4, 2026 (120 hours)
Main is cut and cannot be put back in service early once excavation starts Monday.
Isolation
Sequence
Notes
1. All 14 services between V-114 and V-117 stay on water from the 2" temporary line. No other
    customer is meant to lose service.
2. Third Street (6") and Mill Street (4") creek crossings stay in service. No work within 300 ft of either.
3. Street closed to through traffic at the creek for the whole window. Fire apparatus detour is Third Street.
4. Plan is on hold until the Village confirms the system can carry the outage. Pre-shutdown meeting is
    Tuesday November 24, 9:00 am, Village Hall.
Buckeye Valley Bridge & Excavating, Inc.    N. Bell    11/16/2026
```

## SOP\_HYD-07\_Planned\_Outage\_Review\_Rev4.docx

[Open the file](inputs/SOP_HYD-07_Planned_Outage_Review_Rev4.docx) · Word document, 38 KB

#### SOP HYD-07: Planned Outage Hydraulic Review

Tri-Rivers Utility Operations, Columbus, OH \| System Modeling Group \| Rev 4, effective March 2, 2026  
Owner: Laura Dunn, PE \| modeling@tririversutilityops.com  
Darby Fork operating contract, Exhibit C

##### 1. When it applies

Any planned outage of a main 10 inches or larger, or of any tank or high service pump, lasting more than 8 hours. The review is done before the outage is confirmed with the contractor.

##### 2. Model setup

1.  Check the model against the latest hydrant flow tests. Set each test up with the recorded tank level and pump status, the demand pattern for that hour, and demand scaled to that day's system delivery. Static and residual pressure should each be within 5 psi of the field reading. If they are, use the model as it stands.

2.  Set demand from the plant log. Take average daily delivery to the system over the last 14 complete days (volume pumped, corrected for change in tank storage), divide by the model's average day demand, and add 10 percent. Apply the result as one demand multiplier.

3.  Close the isolation valves. Move the demand of any isolated customers to the point where their temporary service connects.

4.  Run an extended period simulation for the full length of the outage, starting at the hour, tank level and pump status in the outage plan. Time step is 1 hour or less. A single steady state run is not enough. Run the normal system the same way for comparison.

5.  Run the outage with pump controls as they are now, then each operating change under consideration.

##### 3. Fire flow

Report available fire flow at each site as the most that can be drawn there, on top of other demand, with at least 20 psi at that site and at every other in-service junction. Conditions are the peak demand hour, the tank at the lowest level reached in that scenario's simulation, and firm pumping (one high service pump, the largest unit being out). If a site falls short on firm pumping, also report it with all pumps running. Report anything above 3,000 gpm as "over 3,000".

##### 4. Criteria

| **Item**                                                       | **Limit**                                                                                                       |
|----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Pressure at every in-service junction, normal demand           | 35 psi or more at all hours                                                                                     |
| Pressure anywhere in the system during a fire                  | 20 psi or more                                                                                                  |
| Highest pressure, systems with cast iron mains older than 1960 | 110 psi or less at all hours                                                                                    |
| Elevated tank                                                  | At or above the fire reserve level at all hours, and not falling from one day to the next at the end of the run |
| Interconnects                                                  | Within the limits of the agreement                                                                              |
| Fire flow                                                      | Needed flow at each site, or a written arrangement with the fire chief before the outage                        |

##### 5. What goes out

- Memo to the client, 2 to 4 pages. Opens with whether the outage can go ahead and under what operating conditions. Covers results against Section 4 for each scenario, tank level over the outage, a map of pressures, fire flow by site, and what the operator should watch, with set levels or pressures for calling the outage team.

- Results workbook: demand calculation, flow test check, lowest and highest pressure at every junction for each scenario, hourly tank level and pump status, fire flow.

- Model input file (.inp) for the recommended condition, ready to run.
