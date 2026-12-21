# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DF-WDS-2025-R2\_HighSt-Outage\_Recommended.inp

[Open the file](output/DF-WDS-2025-R2_HighSt-Outage_Recommended.inp) · INP file, 19 KB

```
[TITLE]
Village of Darby Fork - Water Distribution System Model
High St outage 11/30-12/4/2026. P-005, P-006 shut, P-900 open, HSP-1 on at 30
From DF-WDS-2025-R2, checked to Oct 2026 tests. Demand x1.0233. T-1 start 32

[JUNCTIONS]
;ID              	Elev        	Demand      	Pattern
 J-100           	886         	0           	DIURNAL         	;WTP discharge header
 J-101           	889         	10          	DIURNAL         	;High & Canal
 J-102           	893         	17          	DIURNAL         	;High & Front
 J-103           	896         	19          	DIURNAL         	;High & Main (downtown)
 J-104           	892         	15          	DIURNAL         	;High & Water - includes 4 gpm of 14 services moved from J-150 to H-26 temp line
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
 J-150           	884         	0           	DIURNAL         	;High at Hamilton Run - ISOLATED, ignore pressure here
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
 T-1             	1047.0      	32.0        	0           	35.0        	50.0        	0           	                	;SR 142 elevated, 0.5 MG, overflow 1082.0

[PIPES]
;ID              	Node1           	Node2           	Length      	Diameter    	Roughness   	MinorLoss   	Status
 P-001           	J-100           	J-101           	1000        	12          	105         	0           	Open  	;12 CI 1958 WTP to Canal
 P-002           	J-101           	J-102           	715         	12          	105         	0           	Open  	;12 CI 1958
 P-003           	J-102           	J-103           	690         	12          	105         	0           	Open  	;12 CI 1958
 P-004           	J-103           	J-104           	720         	12          	105         	0           	Open  	;12 CI 1958
 P-005           	J-104           	J-150           	550         	12          	105         	0           	Closed	;12 CI 1958 culvert W, V-114
 P-006           	J-150           	J-201           	565         	12          	105         	0           	Closed	;12 CI 1958 culvert E, V-117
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
 P-900           	R-2             	J-206           	2600        	6           	130         	12          	Open  	;6 PVC 2009 LDRWD emergency interconnect, V-301 OPEN for outage (normally closed)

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
LINK HSP-1 OPEN IF NODE T-1 BELOW 30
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
 Demand Multiplier   	1.0233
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

## DF\_HighSt\_Outage\_Memo.pdf

[Open the file](output/DF_HighSt_Outage_Memo.pdf) · PDF, 362 KB

```
--- page 1 of 4 ---
High St 12-inch outage review, Village of Darby Fork
Page 1
Memo
To
Martha Lee, Service Director, Village of Darby Fork
Date
November 23, 2026
From
Kelly Bennett, System Modeling Group, Tri-Rivers Utility Operations
Cc
Fatima Thibodeaux, Kyle Harper
Subject
High St 12-inch outage at Hamilton Run, November 30 to December 4
The outage can go ahead for the full five days, on four conditions. It cannot go ahead with the
system left as it is.
1. Open the Little Darby interconnect (valve V-301) when the High St valves close, and leave it open all week.
2. Leave both plant pumps in auto, and raise the start level for pump HSP-1 from 26 ft to 30 ft in the tank.
3. Chief Abernathy agrees in writing, before Sunday night, to the downtown fire arrangement on page 3.
4. Buckeye Valley does not cut the main until Kyle's pressure check passes, 12:15 to 12:45 am Monday (page 4). After
the cut, the main cannot go back in service early.
Your three questions
1. Are we OK if we close the valves and change nothing? No, because of high pressure downtown. No one gets
low pressure: the lowest is 38 psi, on Rome Beauty Dr, against a 35 psi limit. The tank keeps up and never drops below
19.9 ft, against a 16 ft fire reserve. But the tank falls enough to start the second pump about 10:15 Monday morning. Two
pumps then push against two small creek crossings, and the old mains downtown run at 111 to 115 psi for 85 of the 120
hours. The limit for mains that age is 110.
2. Which fix? The interconnect, with one change. Both pumps in hand is worse than doing nothing: up to 118 psi, and
over 110 psi somewhere downtown all week. The interconnect meets every pressure, tank and agreement limit. Raising
the HSP-1 start level to 30 ft makes it better. The pump comes back on about 5:20 each morning instead of 7:20, the tank
stays about 3 ft higher, and you buy less water. Expect to buy about 1.1 million gallons, or $7,600.
3. What fire flow will the chief have? The four sites east of the creek have the flow he needs with one pump. The two
downtown are short with one pump: High and Main by 260 gpm, the Elementary by 160 gpm. Starting the second pump
fixes both. The weak spot is overnight. HSP-1 shuts off for about 3½ to 4 hours, starting between 1 and 2 am, and until it is
restarted downtown hydrants can give only about 500 gpm in total.
What has to happen before Sunday night
By
Who
What
Tue Nov 24
Kyle
Do the HSP-2 monthly exercise and test remote start on both pumps. The fire plan depends on
HSP-2, and it should not be exercised during the outage. Confirm the clearwell can supply
about 41,000 gal beyond filter output during a 2-hour downtown fire.
Wed Nov 25
Martha or Kyle
Give Little Darby (Tamika Armstrong) notice. The agreement needs 48 hours, so Wednesday
avoids the holiday. Also ask if we may pass 250 gpm during a fire, and keep the valve open if
reopening slips.
Wed Nov 25
Chief Abernathy
Ask mutual aid for the two 3,000 gallon tankers. I recommend both.
Sun Nov 29
Martha and the chief
Put the fire arrangement on page 3 in writing. Our procedure requires it because two sites are
short on one pump.

--- page 2 of 4 ---
High St 12-inch outage review, Village of Darby Fork
Page 2
Results against the limits in SOP HYD-07
Limit
Normal,
main open
Valves closed,
no change
Both pumps
in hand
Interconnect,
pumps as now
Recommended
Lowest pressure (psi)
35 or more
41
38
42
41
42
Highest pressure (psi)
110 or less
88
115
118
108
108
Lowest tank level (ft)
16 or more
25.3
19.9
28.8
25.2
28.6
Tank at end of run
Not falling
Holds
Holds, 2-day
cycle
Holds
Holds
Holds
Interconnect peak (gpm)
250
0
0
0
207
172
Interconnect, top day
(gal)
300,000
0
0
0
256,000
224,000
Fire sites short, one
pump
0, or written
arrangement
0 of 6
2 of 6
2 of 6
2 of 6
2 of 6
Fire sites short, both
pumps
0
0
0
0
0
Result
Meets
Fails
Fails
Meets, with fire
arrangement
Meets, with fire
arrangement
With no change, the tank follows a 2-day cycle. It ends Friday 2.4 ft lower than it began, but a 10-day run shows it does not keep falling.
Tank level over the outage
We also checked one pump in hand with the interconnect open, because it would keep a pump on all night for the
chief. It does not work. The tank fills, and water then runs backward into Little Darby at up to 152 gpm, about 97,000
gallons over the week. If the meter has a check valve that blocks it, downtown goes to about 115 psi.
Wear on the old mains. The recommended setup stays under the limit, but it is still harder on downtown than a normal
week. With the pump running, Village Hall will read 96 to 102 psi instead of 78 to 82. Pressure will jump or drop about 24
psi each time HSP-1 starts or stops, once each a day. If a weak main is going to break, this is when. Kyle should have
4-inch and 6-inch repair clamps on hand.
The creek crossings. Third St (6-inch, 1936) and Mill St (4-inch, 1936) become the only link between the plant and the
tank. If Third St fails the system cannot ride it out: the tank would pass below the fire reserve in about a day and a half.
Keep all work and equipment away from both.

--- page 3 of 4 ---
High St 12-inch outage review, Village of Darby Fork
Page 3
Pressure during the outage, recommended setup
Schematic, not to scale. Downtown drops to the low figure when HSP-1 is off and rises to the high figure when it is on.
Fire flow at the chief's six sites (gpm, at 20 psi)
Site
Hydrant
Needed
One pump
Short
Both pumps
Second pump
fixes it?
No pump,
overnight
High and Main
H-24
2,000
1,740
260
2,920
Yes
520
Elementary, 5th and Front
H-37
1,500
1,340
160
1,800
Yes
500
High School
H-112
2,000
over 3,000
0
over 3,000
Not needed
over 3,000
Maple Glen Care Center
H-128
1,500
1,980
0
1,990
Not needed
2,060
Prairie Star Cold Storage
H-141
2,000
2,400
0
2,420
Not needed
2,450
Hamilton Landing Apts
H-105
1,500
over 3,000
0
over 3,000
Not needed
over 3,000
One and both pumps: peak hour demand and the week's lowest tank level. Overnight: demand and tank level while HSP-1 is off. If no
pump ran at peak hour, the downtown sites would have about 380 gpm. The needed flows hold for two hours in the model, with both
pumps on for the downtown sites and one for the others.
Fire arrangement, for Chief Abernathy to confirm in writing
1. Any working fire west of Hamilton Run: dispatch calls the on-call plant operator at once. The operator starts HSP-1 if
it is off. Allow 5 minutes.
2. Until the operator confirms a pump is running, take no more than 350 gpm in total from downtown hydrants. Use
tank water. At the needed flows, Engine 1 and the two tankers (7,000 gal) last 4 to 6 minutes alongside the hydrants.
3. Once crews are flowing 500 gpm or more, the operator starts HSP-2. That covers the needed flow. Starting it sooner
would put the old mains over 110 psi. Command calls the plant before shutting hydrants down, and HSP-2 goes off first.
4. If HSP-2 will not start, plan on 1,740 gpm at High and Main and 1,340 at the Elementary. Over two hours the tankers
would have to refill to cover the gap (about 31,000 and 19,000 gal).
5. Fires east of the creek need no second pump. The operator switches HSP-2 off so it does not start by itself when the
tank falls.
6. Bag two hydrants, not one: H-61, and also H-26 at High and Water. H-26 feeds the temporary service line all week.
Tell dispatch.

--- page 4 of 4 ---
High St 12-inch outage review, Village of Darby Fork
Page 4
What Kyle should watch
Pressure check before the main is cut. With the High St valves closed, V-301 open and HSP-1 running, read the plant
between 12:15 and 12:45 am Monday. HSP-1 will shut off by itself a little before 1:00, so do not wait. The model expects
107 psi at plant discharge, 102 at Village Hall, and 500 gpm. Go if discharge is 109 psi or less and flow is 460 gpm or
more. If not, the crossings are tighter than we think. Reopen both valves, close V-301, tell Buckeye Valley to hold, and call
the outage team.
Point
Expect
Call the outage team at
First thing to do
Tank T-1
28.5 to 33 ft
26 ft or below, or 34 ft or
above
Low: check that HSP-1 is running and V-301 is
open. At 22 ft HSP-2 starts by itself and
downtown will go over 110 psi. High: stop HSP-1
by hand.
Plant discharge
Pump on: 101 to 107 psi
Pump off: 80 to 83 psi
Above 109 psi, or below 77
psi
High: make sure HSP-2 is off, then check the
Third St crossing. Low: look for a break or an
open hydrant.
Village Hall
Pump on: 96 to 102 psi
Pump off: 76 to 79 psi
Above 104 psi, or below 73
psi
Same as plant discharge.
Maple Glen
50 to 52 psi
47 psi or below
Check the tank level. Rome Beauty Dr runs about
8 psi lower and reaches its 35 psi limit when
Maple Glen reads 43.
Little Darby meter,
read morning and
evening
110 to 172 gpm, about
224,000 gal a day
225 gpm, or 275,000 gal in
a day, or running backward
High: throttle V-301. Backward: close V-301 until
the tank drops, then reopen.
• Set these as SCADA alarms with call-out where you can. The meter is not on SCADA, so it has to be read by hand.
• If HSP-1 fails, run HSP-2 in its place, on at 30 ft and off at 33 ft. Do not wait for it to start at 22 ft, because the daily
purchase would then reach about 298,000 gallons.
• Flush the interconnect line and check its chlorine before opening V-301. It has been sitting closed.
• Walk both creek crossings every day.
• At the end, close V-301 and put the HSP-1 start level back to 26 ft.
For Buckeye Valley (Ngozi Bell)
• Do not cut the main until Kyle gives the go-ahead early Monday.
• The 14 homes and businesses on the temporary line will see up to about 107 psi. They see 81 to 86 now. Put a pressure
reducing valve on the 2-inch line.
• The Friday schedule looks tight. Your plan takes bacteria samples on Friday and reopens at midnight the same day.
Lab results usually take about a day. Please confirm the lab timing on Tuesday. The system can run past Friday if
needed: the tank repeats the same daily cycle in a 10-day run.
• Set the time and rate of Friday's flushing with Kyle. Flush from the V-117 side. The system can supply about 1,060 gpm
there, enough for 3 ft/s in a 12-inch main.
What this is based on
We followed SOP HYD-07 (Exhibit C). Demand is the average delivery for November 4 to 17, 843,900 gallons a day after
correcting for the tank, plus 10 percent. The model matched all five October flow tests within 1.4 psi (limit 5), so it was
used as it stands. It also matched two weeks of hourly plant readings within 1.1 psi. Fire flows hold the interconnect to its
250 gpm limit.
Limits. The flow tests and plant readings were taken with the 12-inch open, so they do not prove how the two creek
crossings behave under outage flow. If the crossings are 20 percent rougher than modeled, downtown reaches 110 psi.
That is why the midnight check matters. One-pump fire flows downtown run HSP-1 well past the flow it has been verified
at, so treat them as approximate. The runs used a solver built on EPANET's equations, not the EPANET program itself.
The model file should be opened once in EPANET and compared with the workbook before Tuesday's meeting.
Attached: results workbook (DF_HighSt_Outage_Results.xlsx) and model file for the recommended setup
(DF-WDS-2025-R2_HighSt-Outage_Recommended.inp).
```

## DF\_HighSt\_Outage\_Results.xlsx

[Open the file](output/DF_HighSt_Outage_Results.xlsx) · Excel workbook, 61 KB

**Sheet: Summary**

| High St 12-inch outage, Nov 30 to Dec 4, 2026: results against SOP HYD-07 Section 4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Darby Fork distribution system. Model DF-WDS-2025-R2. 120-hour runs from midnight Sunday Nov 29, T-1 at 32 ft, HSP-1 on, HSP-2 off. |   |   |   |   |   |   |   |
| Item (SOP Section 4) | Limit | Normal system | 1 Valves closed, pumps as now | 2 Both pumps in hand | 3 Interconnect, pumps as now | 4 RECOMMENDED | 5 Interconnect, HSP-1 in hand |
| Lowest pressure, normal demand (psi) | 35 or more | 40.8 | 38.4 | 42.3 | 40.7 | 42.2 | 42.9 |
| Highest pressure (psi) | 110 or less | 88.2 | 114.8 | 118.2 | 107.6 | 107.6 | 109.1 |
| Hours with a main above 110 psi | 0 | 0 | 85.3 | 120 | 0 | 0 | 0 |
| Lowest tank level (ft) | 16 or more | 25.3 | 19.9 | 28.8 | 25.2 | 28.6 | 30.3 |
| Tank at midnight, Thu Dec 3 going into Fri (ft) |   | 32.85 | 23.54 | 29.74 | 29 | 30.51 | 31.92 |
| Tank at midnight, end of Fri Dec 4 (ft) | Not falling | 31.53 | 21.16 | 29.74 | 29 | 30.51 | 31.92 |
| Interconnect, peak rate in (gpm) | 250 | 0 | 0 | 0 | 207 | 172 | 153 |
| Interconnect, highest day (kgal) | 300 | 0 | 0 | 0 | 256 | 224 | 136 |
| Water sent back to Little Darby, 5 days (kgal) | 0 | 0 | 0 | 0 | 0 | 0 | 97 |
| Fire sites short, one pump (of 6) | 0, or arrangement | 0 | 2 | 2 | 2 | 2 | 2 |
| Fire sites short, both pumps (of 6) | 0, or arrangement | 0 | 0 | 0 | 0 | 0 | 0 |
| HSP-1 / HSP-2 run hours |   | 93 / 0 | 115 / 85 | 120 / 120 | 97 / 0 | 102 / 0 | 120 / 0 |
| Meets Section 4? |   | Yes | No. Over 110 psi most of the week | No. Over 110 psi all week | Yes, with fire arrangement | Yes, with fire arrangement | No. Runs water back through the meter |
| Recommended: open V-301 at the interconnect, leave both pumps in auto, and raise the HSP-1 start level from 26 ft to 30 ft for the week. |   |   |   |   |   |   |   |
| Run 1: no one drops below 35 psi and the tank stays above 16 ft. It fails because HSP-2 starts about 10:15 Monday morning and the old mains downtown go to 111 to 115 psi. |   |   |   |   |   |   |   |
| Tank at the end of the run: run 1 repeats on a 2-day cycle, so its last day ends 2.4 ft lower than the day before, but a 10-day run shows it does not keep falling. The normal system moves day to day the same way. Run 4 repeats exactly every day. |   |   |   |   |   |   |   |
| Run 5 was checked because it would keep a pump on all night. With the tank full it pushes up to 152 gpm back into Little Darby. If a check valve blocks that, downtown goes to about 115 psi. |   |   |   |   |   |   |   |
| Orange = outside the limit, or a site short of the chief's needed flow. |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Demand**

| Demand multiplier (SOP Section 2, step 2) |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = from the plant log, Daily sheet. Last 14 complete days, Nov 4 to 17. |   |   |   |   |   |
| Date | Pumped to system (kgal) | Tank at 0000 (ft) | Tank at 2400 (ft) | Change in tank storage (kgal) | Delivered to system (kgal) |
| 2026-11-04 | 834 | 30.6 | 30.9 | 4.4064 | 829.594 |
| 2026-11-05 | 823 | 30.9 | 31 | 1.4688 | 821.531 |
| 2026-11-06 | 832 | 31 | 30.8 | -2.9376 | 834.938 |
| 2026-11-07 | 797 | 30.8 | 26.7 | -60.2207 | 857.221 |
| 2026-11-08 | 887 | 26.7 | 28.3 | 23.5007 | 863.499 |
| 2026-11-09 | 862 | 28.3 | 31 | 39.6575 | 822.342 |
| 2026-11-10 | 821 | 31 | 31 | 0 | 821 |
| 2026-11-11 | 795 | 31 | 26.8 | -61.6895 | 856.689 |
| 2026-11-12 | 900 | 26.8 | 30.7 | 57.2831 | 842.717 |
| 2026-11-13 | 851 | 30.7 | 30.5 | -2.9376 | 853.938 |
| 2026-11-14 | 817 | 30.5 | 27.4 | -45.5327 | 862.533 |
| 2026-11-15 | 838 | 27.4 | 26.6 | -11.7504 | 849.75 |
| 2026-11-16 | 895 | 26.6 | 30.9 | 63.1583 | 831.842 |
| 2026-11-17 | 823 | 30.9 | 27.9 | -44.0639 | 867.064 |
| 14-day total | 11775 | 30.6 | 27.9 | -39.6575 | 11814.7 |
| Tank diameter (ft) | 50 | Plant log, System data |   |   |   |
| Storage per foot of tank (kgal/ft) | 14.688 |   |   |   |   |
| Average daily delivery (kgal/day) | 843.904 |   |   |   |   |
| Average daily delivery (gpm) | 586.044 |   |   |   |   |
| Model average day demand (gpm) | 630 | Sum of junction demands in DF-WDS-2025-R2 |   |   |   |
| Ratio, log to model | 0.9302 |   |   |   |   |
| Allowance | 0.1 | SOP HYD-07, step 2 |   |   |   |
| Demand multiplier used | 1.0233 | Entered in the .inp as Demand Multiplier |   |   |   |
| Outage average demand (gpm) | 644.679 |   |   |   |   |
| Outage average demand (kgal/day) | 928.338 |   |   |   |   |
| Peak hour demand (gpm), pattern factor 1.50 | 967.019 | Hours starting 7 am and 6 pm |   |   |   |
| The month-to-date total in the log (17 days) was not used. The SOP calls for the last 14 complete days, corrected for tank storage. |   |   |   |   |   |

**Sheet: Flow test check**

| Model against October 2026 hydrant flow tests (SOP Section 2, step 1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each test set up with the recorded tank level, pump status, hour-of-day pattern and that day's delivery. Limit: within 5 psi. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Date | Time | Residual junction | Flow junction | Flow (gpm) | Tank (ft) | HSP-1 | Day delivery (kgal) | Pattern factor | Demand factor | Static field (psi) | Static model (psi) | Diff (psi) | Residual field (psi) | Residual model (psi) |
| FT-26-01 | 2026-10-06 | 09:20 | J-113 | J-112 | 960 | 28.6 | On | 878 | 1.2 | 1.1614 | 77 | 77.4 | 0.4 | 72 | 72.8 |
| FT-26-02 | 2026-10-06 | 10:35 | J-133 | J-132 | 940 | 29.3 | On | 878 | 1.1 | 1.0646 | 83 | 83.1 | 0.1 | 75 | 76.1 |
| FT-26-03 | 2026-10-07 | 09:15 | J-242 | J-241 | 900 | 30.8 | Off | 868 | 1.2 | 1.1481 | 73 | 72.5 | -0.5 | 69 | 68.2 |
| FT-26-04 | 2026-10-07 | 10:30 | J-223 | J-226 | 1060 | 29.9 | Off | 868 | 1.1 | 1.0525 | 44 | 45 | 1 | 36 | 37.1 |
| FT-26-05 | 2026-10-07 | 13:10 | J-235 | J-236 | 1130 | 28.5 | Off | 868 | 1 | 0.9568 | 62 | 62.6 | 0.6 | 56 | 54.6 |
| Largest difference (psi) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result: all five pass, so the model was used as it stands, with no recalibration. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Second check: model against plant SCADA, hourly, Nov 4 to 17 (336 readings, each with the logged tank level and pump status) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point |   |   | Average difference, model less SCADA |   | Largest single difference |   |   |   |   |   |   |   |   |   |   |
| Plant discharge |   |   | 0.02 | psi | 1.1 | psi |   |   |   |   |   |   |   |   |   |
| Village Hall, High &amp; Main |   |   | -0.04 | psi | 0.9 | psi |   |   |   |   |   |   |   |   |   |
| Maple Glen |   |   | -0.01 | psi | 1.1 | psi |   |   |   |   |   |   |   |   |   |
| High service flow |   |   | 0.06 | gpm | 14.6 | gpm |   |   |   |   |   |   |   |   |   |
| These checks were made with the 12-inch open. Neither one tests the Third St and Mill St creek crossings under outage flow. That is why the memo asks for a hold check after the valves close. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Pressures**

| Lowest and highest pressure at every junction, normal demand (psi) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Over the full 120 hours, including the moments pumps switch. Orange = below 35 psi or above 110 psi. J-150 is isolated during the outage. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Junction | Location | Elev (ft) | Normal system |   | 1 Valves closed, pumps as now |   | 2 Both pumps in hand |   | 3 Interconnect, pumps as now |   | 4 RECOMMENDED |   | 5 Interconnect, HSP-1 in hand |   |
|   |   |   | Lowest | Highest | Lowest | Highest | Lowest | Highest | Lowest | Highest | Lowest | Highest | Lowest | Highest |
| J-100 | WTP discharge header | 886 | 80.4 | 88.2 | 73.8 | 114.7 | 112.6 | 117.6 | 71.6 | 107.3 | 79.9 | 107.3 | 101.4 | 108.8 |
| J-101 | High &amp; Canal | 889 | 79.1 | 85.8 | 72.5 | 112.8 | 110.5 | 116.1 | 70.3 | 105.6 | 78.6 | 105.6 | 99.5 | 107.1 |
| J-102 | High &amp; Front | 893 | 77.3 | 83.5 | 70.7 | 110.8 | 108.3 | 114.3 | 68.5 | 103.6 | 76.9 | 103.6 | 97.4 | 105.2 |
| J-103 | High &amp; Main (downtown) | 896 | 76 | 81.8 | 69.5 | 109.3 | 106.8 | 112.9 | 67.2 | 102.2 | 75.6 | 102.2 | 96 | 103.8 |
| J-104 | High &amp; Water | 892 | 77.8 | 83.1 | 71.2 | 111 | 108.4 | 114.7 | 69 | 103.9 | 77.3 | 103.9 | 97.6 | 105.4 |
| J-111 | Third &amp; Canal | 895 | 76.4 | 82.6 | 69.9 | 109.9 | 107.2 | 113.4 | 67.6 | 102.7 | 76 | 102.7 | 96.4 | 104.2 |
| J-112 | Third &amp; Front | 899 | 74.7 | 80.8 | 68.1 | 108 | 105.4 | 111.6 | 65.9 | 100.9 | 74.3 | 100.9 | 94.6 | 102.5 |
| J-113 | Third &amp; Main | 901 | 73.9 | 79.6 | 67.3 | 106.9 | 104.3 | 110.7 | 65.1 | 99.9 | 73.4 | 99.9 | 93.6 | 101.4 |
| J-114 | Third &amp; Water | 897 | 75.6 | 80.9 | 69.5 | 105.9 | 103.6 | 111.8 | 67.5 | 99.7 | 75.4 | 99.7 | 93.9 | 101.5 |
| J-121 | Fifth &amp; Canal | 903 | 73 | 79.1 | 66.4 | 106.3 | 103.7 | 109.9 | 64.2 | 99.2 | 72.5 | 99.2 | 92.9 | 100.7 |
| J-122 | Fifth &amp; Front - Elementary | 905 | 72.1 | 78.1 | 65.5 | 105.4 | 102.7 | 109 | 63.3 | 98.3 | 71.7 | 98.3 | 92 | 99.8 |
| J-123 | Fifth &amp; Main | 908 | 70.8 | 76.7 | 64.2 | 104 | 101.3 | 107.7 | 62 | 96.9 | 70.4 | 96.9 | 90.6 | 98.5 |
| J-131 | Mill &amp; Canal | 884 | 81.2 | 87.6 | 74.6 | 114.8 | 112.3 | 118.2 | 72.4 | 107.6 | 80.8 | 107.6 | 101.4 | 109.1 |
| J-132 | Mill &amp; Front | 887 | 79.9 | 86 | 73.3 | 113.3 | 110.8 | 116.9 | 71.1 | 106.2 | 79.5 | 106.2 | 99.9 | 107.7 |
| J-133 | Mill &amp; Main | 889 | 79.1 | 84.9 | 72.5 | 112.3 | 109.7 | 116 | 70.3 | 105.2 | 78.6 | 105.2 | 99 | 106.8 |
| J-134 | Mill &amp; Water | 886 | 80.4 | 85.8 | 73.8 | 113.2 | 110.7 | 117.2 | 71.6 | 106.2 | 79.9 | 106.2 | 100 | 107.8 |
| J-141 | Front St S end | 885 | 80.8 | 86.8 | 74.2 | 114.1 | 111.5 | 117.7 | 72 | 107 | 80.3 | 107 | 100.7 | 108.5 |
| J-142 | Main St S end | 887 | 79.9 | 85.8 | 73.3 | 113.2 | 110.6 | 116.8 | 71.1 | 106.1 | 79.5 | 106.1 | 99.8 | 107.7 |
| J-150 | High at Hamilton Run | 884 | 81.3 | 86.2 | isolated | isolated | isolated | isolated | isolated | isolated | isolated | isolated | isolated | isolated |
| J-201 | High &amp; Walnut | 896 | 76.2 | 80.6 | 74.3 | 79.8 | 78.2 | 105.6 | 76.3 | 80.1 | 78 | 80.1 | 78.7 | 84.8 |
| J-202 | High &amp; Elm | 906 | 71.9 | 75.9 | 69.9 | 75.4 | 73.8 | 101.2 | 72 | 75.7 | 73.6 | 75.7 | 74.3 | 80.4 |
| J-203 | High &amp; Orchard | 918 | 66.8 | 70.4 | 64.6 | 70.1 | 68.4 | 96 | 66.9 | 70.4 | 68.3 | 70.4 | 69.1 | 75.1 |
| J-204 | High &amp; SR 142 | 930 | 61.7 | 65 | 59.3 | 64.9 | 63.2 | 90.8 | 61.6 | 65.1 | 63.1 | 65.1 | 63.8 | 69.8 |
| J-205 | High &amp; Commerce | 936 | 58.9 | 62.4 | 56.6 | 62.3 | 60.5 | 88.2 | 59.1 | 62.5 | 60.5 | 62.6 | 61.2 | 67.1 |
| J-206 | High St E end | 941 | 56.7 | 60.2 | 54.5 | 60.1 | 58.3 | 86 | 57 | 60.4 | 58.4 | 60.4 | 59.1 | 64.7 |
| J-211 | Third &amp; Walnut | 900 | 74.4 | 78.9 | 73.6 | 79.7 | 78.6 | 104.4 | 73.8 | 80 | 76.4 | 80 | 78.3 | 84.4 |
| J-212 | Third &amp; Elm | 911 | 69.7 | 73.7 | 68.2 | 73.6 | 72 | 99.1 | 69.7 | 73.8 | 71.6 | 73.8 | 72.4 | 78.5 |
| J-213 | Third &amp; Orchard | 925 | 63.8 | 67.2 | 61.5 | 67.1 | 65.4 | 92.9 | 63.8 | 67.3 | 65.3 | 67.3 | 66 | 72 |
| J-214 | SR 142 at tank drive | 941 | 56.9 | 60.2 | 54.5 | 60.2 | 58.4 | 86 | 56.9 | 60.3 | 58.3 | 60.3 | 59 | 65.1 |
| J-221 | Orchard at Winesap | 944 | 55.6 | 58.9 | 53.2 | 58.8 | 57.1 | 84.7 | 55.5 | 59 | 57 | 59 | 57.7 | 63.8 |
| J-222 | Maple Glen Care Ctr | 960 | 48.6 | 51.9 | 46.3 | 51.9 | 50.1 | 77.8 | 48.5 | 52 | 50 | 52.1 | 50.8 | 56.8 |
| J-223 | Winesap &amp; Jonathan | 972 | 43.4 | 46.7 | 41.1 | 46.7 | 44.9 | 72.6 | 43.3 | 46.8 | 44.8 | 46.8 | 45.6 | 51.6 |
| J-224 | Jonathan &amp; Cortland | 966 | 46 | 49.3 | 43.7 | 49.3 | 47.5 | 75.2 | 45.9 | 49.4 | 47.4 | 49.4 | 48.2 | 54.2 |
| J-225 | SR 142 at Cortland | 955 | 50.8 | 54.1 | 48.4 | 54.1 | 52.3 | 79.9 | 50.7 | 54.2 | 52.2 | 54.2 | 52.9 | 59 |
| J-226 | Winesap Ct | 968 | 45.1 | 48.4 | 42.8 | 48.4 | 46.6 | 74.3 | 45 | 48.6 | 46.5 | 48.6 | 47.3 | 53.4 |
| J-227 | Rome Beauty Dr (high pt) | 978 | 40.8 | 44.1 | 38.4 | 44.1 | 42.3 | 70 | 40.7 | 44.2 | 42.2 | 44.2 | 42.9 | 49 |
| J-231 | Mill &amp; Walnut | 893 | 77.5 | 81.7 | 75.8 | 81.3 | 79.6 | 106.9 | 77.5 | 81.5 | 79.4 | 81.5 | 80.1 | 86.2 |
| J-232 | Mill &amp; Elm | 902 | 73.6 | 77.5 | 71.6 | 77.2 | 75.4 | 102.9 | 73.8 | 77.4 | 75.3 | 77.4 | 76 | 82.1 |
| J-233 | Mill &amp; Orchard - apts | 914 | 68.5 | 72 | 66.3 | 71.8 | 70.1 | 97.7 | 68.6 | 72.1 | 70 | 72.1 | 70.8 | 76.8 |
| J-234 | Mill &amp; SR 142 | 924 | 64.1 | 67.6 | 61.9 | 67.5 | 65.8 | 93.4 | 64.2 | 67.7 | 65.7 | 67.7 | 66.4 | 72.4 |
| J-235 | Commerce Pkwy N | 930 | 61.5 | 65 | 59.2 | 64.9 | 63.1 | 90.8 | 61.6 | 65.1 | 63.1 | 65.2 | 63.8 | 69.7 |
| J-236 | Commerce Pkwy E - cold storage | 934 | 59.8 | 63.2 | 57.5 | 63.1 | 61.3 | 89 | 59.9 | 63.4 | 61.4 | 63.4 | 62.1 | 67.8 |
| J-241 | Elm St S | 899 | 74.9 | 78.6 | 72.8 | 78.4 | 76.6 | 104.2 | 75.1 | 78.6 | 76.5 | 78.6 | 77.3 | 83.3 |
| J-242 | High School | 909 | 70.6 | 74.2 | 68.4 | 74 | 72.3 | 99.9 | 70.7 | 74.2 | 72.2 | 74.3 | 72.9 | 78.9 |
| J-243 | SR 142 S limit | 917 | 67.2 | 70.7 | 64.9 | 70.5 | 68.8 | 96.4 | 67.3 | 70.8 | 68.7 | 70.8 | 69.5 | 75.5 |
| System | Lowest / highest |   | 40.8 | 88.2 | 38.4 | 114.8 | 42.3 | 118.2 | 40.7 | 107.6 | 42.2 | 107.6 | 42.9 | 109.1 |
|   | Junctions outside 35 to 110 |   | 0 | 0 | 0 | 10 | 0 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |

**Sheet: Tank &amp; pumps hourly**

| Hourly tank level and pump status |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Top of each hour. Tank in feet above El. 1047.0. Interconnect flow: + into Darby Fork, - back to Little Darby. Switch times between hours are on the next sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | Date and time | Normal system |   |   |   |   | 1 Valves closed, pumps as now |   |   |   |   | 2 Both pumps in hand |   |   |   |
|   |   | Tank (ft) | HSP-1 | HSP-2 | Plant flow (gpm) | Interconnect (gpm) | Tank (ft) | HSP-1 | HSP-2 | Plant flow (gpm) | Interconnect (gpm) | Tank (ft) | HSP-1 | HSP-2 | Plant flow (gpm) |
| 0 | 2026-11-30 | 32 | On | Off | 808 | 0 | 32 | On | Off | 505 | 0 | 32 | On | On | 578 |
| 1 | 2026-11-30 01:00 | 32.33 | Off | Off | 0 | 0 | 32.62 | On | Off | 498 | 0 | 32.91 | On | On | 567 |
| 2 | 2026-11-30 02:00 | 31.02 | Off | Off | 0 | 0 | 32.39 | Off | Off | 0 | 0 | 33.91 | On | On | 561 |
| 3 | 2026-11-30 03:00 | 29.75 | Off | Off | 0 | 0 | 31.12 | Off | Off | 0 | 0 | 34.94 | On | On | 557 |
| 4 | 2026-11-30 04:00 | 28.49 | Off | Off | 0 | 0 | 29.86 | Off | Off | 0 | 0 | 35 | On | On | 355 |
| 5 | 2026-11-30 05:00 | 27.04 | Off | Off | 0 | 0 | 28.41 | Off | Off | 0 | 0 | 35 | On | On | 516 |
| 6 | 2026-11-30 06:00 | 26.68 | On | Off | 847 | 0 | 26.3 | Off | Off | 0 | 0 | 35 | On | On | 672 |
| 7 | 2026-11-30 07:00 | 26.85 | On | Off | 850 | 0 | 25.24 | On | Off | 628 | 0 | 34.45 | On | On | 710 |
| 8 | 2026-11-30 08:00 | 26.37 | On | Off | 850 | 0 | 23.85 | On | Off | 616 | 0 | 33.4 | On | On | 692 |
| 9 | 2026-11-30 09:00 | 26.28 | On | Off | 848 | 0 | 22.82 | On | Off | 603 | 0 | 32.67 | On | On | 672 |
| 10 | 2026-11-30 10:00 | 26.59 | On | Off | 845 | 0 | 22.12 | On | Off | 594 | 0 | 32.26 | On | On | 659 |
| 11 | 2026-11-30 11:00 | 27.14 | On | Off | 842 | 0 | 21.95 | On | On | 684 | 0 | 32.05 | On | On | 652 |
| 12 | 2026-11-30 12:00 | 27.81 | On | Off | 838 | 0 | 21.98 | On | On | 684 | 0 | 31.95 | On | On | 652 |
| 13 | 2026-11-30 13:00 | 28.47 | On | Off | 834 | 0 | 22.01 | On | On | 677 | 0 | 31.85 | On | On | 645 |
| 14 | 2026-11-30 14:00 | 29.25 | On | Off | 830 | 0 | 22.14 | On | On | 669 | 0 | 31.85 | On | On | 638 |
| 15 | 2026-11-30 15:00 | 30.14 | On | Off | 826 | 0 | 22.37 | On | On | 676 | 0 | 31.95 | On | On | 645 |
| 16 | 2026-11-30 16:00 | 30.88 | On | Off | 825 | 0 | 22.49 | On | On | 697 | 0 | 31.95 | On | On | 667 |
| 17 | 2026-11-30 17:00 | 31.22 | On | Off | 826 | 0 | 22.31 | On | On | 727 | 0 | 31.65 | On | On | 697 |
| 18 | 2026-11-30 18:00 | 31.04 | On | Off | 829 | 0 | 21.73 | On | On | 751 | 0 | 30.94 | On | On | 721 |
| 19 | 2026-11-30 19:00 | 30.48 | On | Off | 830 | 0 | 20.84 | On | On | 739 | 0 | 29.94 | On | On | 710 |
| 20 | 2026-11-30 20:00 | 30.18 | On | Off | 829 | 0 | 20.18 | On | On | 712 | 0 | 29.16 | On | On | 683 |
| 21 | 2026-11-30 21:00 | 30.41 | On | Off | 825 | 0 | 19.92 | On | On | 683 | 0 | 28.79 | On | On | 655 |
| 22 | 2026-11-30 22:00 | 31.14 | On | Off | 819 | 0 | 20.08 | On | On | 660 | 0 | 28.83 | On | On | 633 |
| 23 | 2026-11-30 23:00 | 32.25 | On | Off | 811 | 0 | 20.54 | On | On | 642 | 0 | 29.18 | On | On | 615 |
| 24 | 2026-12-01 | 32.12 | Off | Off | 0 | 0 | 21.21 | On | On | 612 | 0 | 29.74 | On | On | 585 |
| 25 | 2026-12-01 01:00 | 30.68 | Off | Off | 0 | 0 | 22.27 | On | On | 601 | 0 | 30.68 | On | On | 574 |
| 26 | 2026-12-01 02:00 | 29.36 | Off | Off | 0 | 0 | 23.4 | On | On | 594 | 0 | 31.71 | On | On | 568 |
| 27 | 2026-12-01 03:00 | 28.09 | Off | Off | 0 | 0 | 24.57 | On | On | 591 | 0 | 32.77 | On | On | 564 |
| 28 | 2026-12-01 04:00 | 26.83 | Off | Off | 0 | 0 | 25.72 | On | On | 598 | 0 | 33.81 | On | On | 572 |
| 29 | 2026-12-01 05:00 | 26.84 | On | Off | 839 | 0 | 26.71 | On | On | 632 | 0 | 34.69 | On | On | 606 |
| 30 | 2026-12-01 06:00 | 28.16 | On | Off | 840 | 0 | 27.18 | On | On | 697 | 0 | 35 | On | On | 672 |
| 31 | 2026-12-01 07:00 | 28.3 | On | Off | 842 | 0 | 26.74 | On | On | 735 | 0 | 34.45 | On | On | 710 |
| 32 | 2026-12-01 08:00 | 27.79 | On | Off | 843 | 0 | 25.79 | On | On | 716 | 0 | 33.4 | On | On | 692 |
| 33 | 2026-12-01 09:00 | 27.68 | On | Off | 841 | 0 | 25.16 | On | On | 696 | 0 | 32.67 | On | On | 672 |
| 34 | 2026-12-01 10:00 | 27.96 | On | Off | 839 | 0 | 24.85 | On | On | 683 | 0 | 32.26 | On | On | 659 |
| 35 | 2026-12-01 11:00 | 28.49 | On | Off | 835 | 0 | 24.74 | On | On | 675 | 0 | 32.05 | On | On | 652 |
| 36 | 2026-12-01 12:00 | 29.13 | On | Off | 832 | 0 | 24.73 | On | On | 676 | 0 | 31.95 | On | On | 652 |
| 37 | 2026-12-01 13:00 | 29.76 | On | Off | 828 | 0 | 24.73 | On | On | 668 | 0 | 31.85 | On | On | 645 |
| 38 | 2026-12-01 14:00 | 30.51 | On | Off | 824 | 0 | 24.82 | On | On | 660 | 0 | 31.85 | On | On | 638 |
| 39 | 2026-12-01 15:00 | 31.38 | On | Off | 820 | 0 | 25.02 | On | On | 667 | 0 | 31.95 | On | On | 645 |
| 40 | 2026-12-01 16:00 | 32.09 | On | Off | 819 | 0 | 25.11 | On | On | 689 | 0 | 31.95 | On | On | 667 |
| 41 | 2026-12-01 17:00 | 32.41 | On | Off | 820 | 0 | 24.9 | On | On | 719 | 0 | 31.65 | On | On | 697 |
| 42 | 2026-12-01 18:00 | 32.2 | On | Off | 823 | 0 | 24.28 | On | On | 743 | 0 | 30.94 | On | On | 721 |
| 43 | 2026-12-01 19:00 | 31.62 | On | Off | 825 | 0 | 23.36 | On | On | 731 | 0 | 29.94 | On | On | 710 |
| 44 | 2026-12-01 20:00 | 31.3 | On | Off | 824 | 0 | 22.66 | On | On | 704 | 0 | 29.16 | On | On | 683 |
| 45 | 2026-12-01 21:00 | 31.5 | On | Off | 819 | 0 | 22.38 | On | On | 676 | 0 | 28.79 | On | On | 655 |
| 46 | 2026-12-01 22:00 | 32.22 | On | Off | 813 | 0 | 22.5 | On | On | 653 | 0 | 28.83 | On | On | 633 |
| 47 | 2026-12-01 23:00 | 32.38 | Off | Off | 0 | 0 | 22.93 | On | On | 635 | 0 | 29.18 | On | On | 615 |
| 48 | 2026-12-02 | 30.43 | Off | Off | 0 | 0 | 23.58 | On | On | 604 | 0 | 29.74 | On | On | 585 |
| 49 | 2026-12-02 01:00 | 28.98 | Off | Off | 0 | 0 | 24.6 | On | On | 594 | 0 | 30.68 | On | On | 574 |
| 50 | 2026-12-02 02:00 | 27.66 | Off | Off | 0 | 0 | 25.71 | On | On | 587 | 0 | 31.71 | On | On | 568 |
| 51 | 2026-12-02 03:00 | 26.4 | Off | Off | 0 | 0 | 26.84 | On | On | 584 | 0 | 32.77 | On | On | 564 |
| 52 | 2026-12-02 04:00 | 27.47 | On | Off | 831 | 0 | 27.96 | On | On | 591 | 0 | 33.81 | On | On | 572 |
| 53 | 2026-12-02 05:00 | 29.41 | On | Off | 826 | 0 | 28.92 | On | On | 625 | 0 | 34.69 | On | On | 606 |
| 54 | 2026-12-02 06:00 | 30.68 | On | Off | 827 | 0 | 29.09 | On | Off | 591 | 0 | 35 | On | On | 672 |
| 55 | 2026-12-02 07:00 | 30.77 | On | Off | 830 | 0 | 28.21 | On | Off | 620 | 0 | 34.45 | On | On | 710 |

… (65 more rows and more columns in the original file)

**Sheet: Pump switching**

| Pump starts and stops in each run |   |   |   |   |
|---|---|---|---|---|
| Times from the model. Real times will shift with demand. |   |   |   |   |
| Run | Pump | Change | Time | Tank (ft) |
| Normal system | HSP-1 | Stops | 2026-11-30 00:32 | 33 |
| Normal system | HSP-1 | Starts | 2026-11-30 05:30 | 26 |
| Normal system | HSP-1 | Stops | 2026-11-30 23:33 | 33 |
| Normal system | HSP-1 | Starts | 2026-12-01 04:34 | 26 |
| Normal system | HSP-1 | Stops | 2026-12-01 22:43 | 33 |
| Normal system | HSP-1 | Starts | 2026-12-02 03:19 | 26 |
| Normal system | HSP-1 | Stops | 2026-12-02 14:25 | 33 |
| Normal system | HSP-1 | Starts | 2026-12-02 16:58 | 26 |
| Normal system | HSP-1 | Stops | 2026-12-03 02:00 | 33 |
| Normal system | HSP-1 | Starts | 2026-12-03 06:17 | 26 |
| Normal system | HSP-1 | Stops | 2026-12-03 23:55 | 33 |
| Normal system | HSP-1 | Starts | 2026-12-04 05:03 | 26 |
| Normal system | HSP-1 | Stops | 2026-12-04 23:15 | 33 |
| 1 Valves closed, pumps as now | HSP-1 | Stops | 2026-11-30 01:32 | 33 |
| 1 Valves closed, pumps as now | HSP-1 | Starts | 2026-11-30 06:06 | 26 |
| 1 Valves closed, pumps as now | HSP-2 | Starts | 2026-11-30 10:15 | 22 |
| 1 Valves closed, pumps as now | HSP-2 | Stops | 2026-12-02 05:10 | 29 |
| 1 Valves closed, pumps as now | HSP-2 | Starts | 2026-12-02 17:27 | 22 |
| 1 Valves closed, pumps as now | HSP-2 | Stops | 2026-12-04 05:14 | 29 |
| 1 Valves closed, pumps as now | HSP-2 | Starts | 2026-12-04 17:26 | 22 |
| 3 Interconnect, pumps as now | HSP-1 | Stops | 2026-11-30 00:53 | 33 |
| 3 Interconnect, pumps as now | HSP-1 | Starts | 2026-11-30 06:56 | 26 |
| 3 Interconnect, pumps as now | HSP-1 | Stops | 2026-12-01 03:06 | 33 |
| 3 Interconnect, pumps as now | HSP-1 | Starts | 2026-12-01 07:24 | 26 |
| 3 Interconnect, pumps as now | HSP-1 | Stops | 2026-12-02 03:02 | 33 |
| 3 Interconnect, pumps as now | HSP-1 | Starts | 2026-12-02 07:23 | 26 |
| 3 Interconnect, pumps as now | HSP-1 | Stops | 2026-12-03 03:03 | 33 |
| 3 Interconnect, pumps as now | HSP-1 | Starts | 2026-12-03 07:23 | 26 |
| 3 Interconnect, pumps as now | HSP-1 | Stops | 2026-12-04 03:03 | 33 |
| 3 Interconnect, pumps as now | HSP-1 | Starts | 2026-12-04 07:23 | 26 |
| 4 RECOMMENDED | HSP-1 | Stops | 2026-11-30 00:53 | 33 |
| 4 RECOMMENDED | HSP-1 | Starts | 2026-11-30 04:45 | 30 |
| 4 RECOMMENDED | HSP-1 | Stops | 2026-12-01 01:52 | 33 |
| 4 RECOMMENDED | HSP-1 | Starts | 2026-12-01 05:20 | 30 |
| 4 RECOMMENDED | HSP-1 | Stops | 2026-12-02 02:00 | 33 |
| 4 RECOMMENDED | HSP-1 | Starts | 2026-12-02 05:24 | 30 |
| 4 RECOMMENDED | HSP-1 | Stops | 2026-12-03 02:01 | 33 |
| 4 RECOMMENDED | HSP-1 | Starts | 2026-12-03 05:24 | 30 |
| 4 RECOMMENDED | HSP-1 | Stops | 2026-12-04 02:01 | 33 |
| 4 RECOMMENDED | HSP-1 | Starts | 2026-12-04 05:24 | 30 |
| 2 Both pumps in hand | HSP-1, HSP-2 | On throughout |   |   |
| 5 Interconnect, HSP-1 in hand | HSP-1 | On throughout, HSP-2 off |   |   |

**Sheet: Fire flow**

| Available fire flow at the chief's six sites (gpm) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SOP Section 3: peak hour demand, tank at that run's lowest level, 20 psi or more at the site and every other in-service junction. "One pump" is the SOP firm condition. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Site | Hydrant | Junction | Needed (gpm) | Tank level used (ft) | One pump | Short, one pump | Both pumps | Short, both pumps | No pump running | Short, no pump | What limits it (one pump) |
| Normal system | High &amp; Main | H-24 | J-103 | 2000 | 25.3 | 3001 | 0 | 3001 | 0 | 2924 | 0 |   |
| Normal system | Elementary | H-37 | J-122 | 1500 | 25.3 | 1765 | 0 | 1889 | 0 | 1514 | 0 | 20 psi at J-122, Fifth &amp; Front |
| Normal system | High School | H-112 | J-242 | 2000 | 25.3 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| Normal system | Maple Glen | H-128 | J-222 | 1500 | 25.3 | 1904 | 0 | 1961 | 0 | 1781 | 0 | 20 psi at J-227, Rome Beauty Dr (high pt) |
| Normal system | Prairie Star | H-141 | J-236 | 2000 | 25.3 | 2201 | 0 | 2274 | 0 | 2063 | 0 | 20 psi at J-236, Commerce Pkwy E |
| Normal system | Hamilton Landing | H-105 | J-233 | 1500 | 25.3 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| 1 Valves closed, pumps as now | High &amp; Main | H-24 | J-103 | 2000 | 19.9 | 1710 | 290 | 2894 | 0 | 359 | 1641 | 20 psi at J-123, Fifth &amp; Main |
| 1 Valves closed, pumps as now | Elementary | H-37 | J-122 | 1500 | 19.9 | 1318 | 182 | 1771 | 0 | 349 | 1151 | 20 psi at J-122, Fifth &amp; Front |
| 1 Valves closed, pumps as now | High School | H-112 | J-242 | 2000 | 19.9 | 3001 | 0 | 3001 | 0 | 2982 | 0 |   |
| 1 Valves closed, pumps as now | Maple Glen | H-128 | J-222 | 1500 | 19.9 | 1751 | 0 | 1765 | 0 | 1647 | 0 | 20 psi at J-227, Rome Beauty Dr (high pt) |
| 1 Valves closed, pumps as now | Prairie Star | H-141 | J-236 | 2000 | 19.9 | 2092 | 0 | 2107 | 0 | 1987 | 13 | 20 psi at J-236, Commerce Pkwy E |
| 1 Valves closed, pumps as now | Hamilton Landing | H-105 | J-233 | 1500 | 19.9 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| 2 Both pumps in hand | High &amp; Main | H-24 | J-103 | 2000 | 28.8 | 1736 | 264 | 2920 | 0 | 385 | 1615 | 20 psi at J-123, Fifth &amp; Main |
| 2 Both pumps in hand | Elementary | H-37 | J-122 | 1500 | 28.8 | 1340 | 160 | 1795 | 0 | 375 | 1125 | 20 psi at J-122, Fifth &amp; Front |
| 2 Both pumps in hand | High School | H-112 | J-242 | 2000 | 28.8 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| 2 Both pumps in hand | Maple Glen | H-128 | J-222 | 1500 | 28.8 | 1957 | 0 | 1971 | 0 | 1857 | 0 | 20 psi at J-227, Rome Beauty Dr (high pt) |
| 2 Both pumps in hand | Prairie Star | H-141 | J-236 | 2000 | 28.8 | 2212 | 0 | 2227 | 0 | 2110 | 0 | 20 psi at J-236, Commerce Pkwy E |
| 2 Both pumps in hand | Hamilton Landing | H-105 | J-233 | 1500 | 28.8 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| 3 Interconnect, pumps as now | High &amp; Main | H-24 | J-103 | 2000 | 25.2 | 1730 | 270 | 2913 | 0 | 378 | 1622 | 20 psi at J-123, Fifth &amp; Main |
| 3 Interconnect, pumps as now | Elementary | H-37 | J-122 | 1500 | 25.2 | 1334 | 166 | 1788 | 0 | 368 | 1132 | 20 psi at J-122, Fifth &amp; Front |
| 3 Interconnect, pumps as now | High School | H-112 | J-242 | 2000 | 25.2 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| 3 Interconnect, pumps as now | Maple Glen | H-128 | J-222 | 1500 | 25.2 | 1902 | 0 | 1914 | 0 | 1810 | 0 | 20 psi at J-227, Rome Beauty Dr (high pt) |
| 3 Interconnect, pumps as now | Prairie Star | H-141 | J-236 | 2000 | 25.2 | 2357 | 0 | 2372 | 0 | 2256 | 0 | 20 psi at J-236, Commerce Pkwy E |
| 3 Interconnect, pumps as now | Hamilton Landing | H-105 | J-233 | 1500 | 25.2 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| 4 RECOMMENDED | High &amp; Main | H-24 | J-103 | 2000 | 28.6 | 1739 | 261 | 2923 | 0 | 388 | 1612 | 20 psi at J-123, Fifth &amp; Main |
| 4 RECOMMENDED | Elementary | H-37 | J-122 | 1500 | 28.6 | 1341 | 159 | 1796 | 0 | 377 | 1123 | 20 psi at J-122, Fifth &amp; Front |
| 4 RECOMMENDED | High School | H-112 | J-242 | 2000 | 28.6 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| 4 RECOMMENDED | Maple Glen | H-128 | J-222 | 1500 | 28.6 | 1976 | 0 | 1988 | 0 | 1888 | 0 | 20 psi at J-227, Rome Beauty Dr (high pt) |
| 4 RECOMMENDED | Prairie Star | H-141 | J-236 | 2000 | 28.6 | 2402 | 0 | 2417 | 0 | 2302 | 0 | 20 psi at J-236, Commerce Pkwy E |
| 4 RECOMMENDED | Hamilton Landing | H-105 | J-233 | 1500 | 28.6 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| 5 Interconnect, HSP-1 in hand | High &amp; Main | H-24 | J-103 | 2000 | 30.3 | 1744 | 256 | 2928 | 0 | 393 | 1607 | 20 psi at J-123, Fifth &amp; Main |
| 5 Interconnect, HSP-1 in hand | Elementary | H-37 | J-122 | 1500 | 30.3 | 1345 | 155 | 1800 | 0 | 382 | 1118 | 20 psi at J-122, Fifth &amp; Front |
| 5 Interconnect, HSP-1 in hand | High School | H-112 | J-242 | 2000 | 30.3 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| 5 Interconnect, HSP-1 in hand | Maple Glen | H-128 | J-222 | 1500 | 30.3 | 2012 | 0 | 2024 | 0 | 1925 | 0 | 20 psi at J-227, Rome Beauty Dr (high pt) |
| 5 Interconnect, HSP-1 in hand | Prairie Star | H-141 | J-236 | 2000 | 30.3 | 2424 | 0 | 2439 | 0 | 2325 | 0 | 20 psi at J-236, Commerce Pkwy E |
| 5 Interconnect, HSP-1 in hand | Hamilton Landing | H-105 | J-233 | 1500 | 30.3 | 3001 | 0 | 3001 | 0 | 3001 | 0 |   |
| Flow from the interconnect is held to the 250 gpm agreement limit in runs 3, 4 and 5. Without that cap Prairie Star would draw about 550 gpm through the meter. |   |   |   |   |   |   |   |   |   |   |   |   |
| Values above 3,000 gpm are reported as "over 3,000" per the SOP. The search stops there. |   |   |   |   |   |   |   |   |   |   |   |   |
| In the recommended run HSP-1 is off for 3.4 to 3.9 hours each night. "No pump running" is the peak-hour worst case. The overnight figures at the actual hours and tank levels are below. |   |   |   |   |   |   |   |   |   |   |   |   |
| One-pump flows downtown have HSP-1 at about 1,150 to 1,350 gpm, beyond the 800 gpm verified point. Treat those figures as approximate. At the needed flows with both pumps, each pump runs at about 840 to 970 gpm. |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended run: lowest available flow during the overnight pump-off period (actual hour demand and tank level) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Site | Hydrant | Junction | Needed (gpm) |   | No pump, overnight | Short |   |   |   |   |   |
| Overnight, pump off | High &amp; Main | H-24 | J-103 | 2000 |   | 518 | 1482 |   |   |   |   |   |
| Overnight, pump off | Elementary | H-37 | J-122 | 1500 |   | 498 | 1002 |   |   |   |   |   |
| Overnight, pump off | High School | H-112 | J-242 | 2000 |   | 3001 | 0 |   |   |   |   |   |
| Overnight, pump off | Maple Glen | H-128 | J-222 | 1500 |   | 2059 | 0 |   |   |   |   |   |
| Overnight, pump off | Prairie Star | H-141 | J-236 | 2000 |   | 2451 | 0 |   |   |   |   |   |
| Overnight, pump off | Hamilton Landing | H-105 | J-233 | 1500 |   | 3001 | 0 |   |   |   |   |   |
| Recommended run: needed flow held for the full 2 hours at peak-hour demand, starting from the lowest tank level |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Site | Pumps on |   | Flow held (gpm) | Tank at start (ft) | Tank after 2 hr (ft) | Lowest pressure anywhere (psi) | Plant flow (gpm) |   |   |   |   |
| 2-hour run | High &amp; Main | 2 |   | 2000 | 28.6 | 21.7 | 38.6 | 1940 |   |   |   |   |
| 2-hour run | Elementary | 2 |   | 1500 | 28.6 | 23.5 | 38.5 | 1677 |   |   |   |   |
| 2-hour run | High School | 1 |   | 2000 | 28.6 | 11.8 | 32 | 690 |   |   |   |   |
| 2-hour run | Maple Glen | 1 |   | 1500 | 28.6 | 15.5 | 22.7 | 663 |   |   |   |   |
| 2-hour run | Prairie Star | 1 |   | 2000 | 28.6 | 11.7 | 24.9 | 687 |   |   |   |   |
| 2-hour run | Hamilton Landing | 1 |   | 1500 | 28.6 | 15.7 | 34.8 | 670 |   |   |   |   |
| Two pumps at about 1,940 gpm is 340 gpm more than the 1,600 gpm filter capacity, about 41,000 gal over 2 hours. That has to come from the clearwell. Clearwell volume is not in the folder and needs to be confirmed. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: What-if runs**

| Recommended setup under other conditions, and other setups tried |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All runs 120 hours from the same start unless noted. These go beyond SOP HYD-07. |   |   |   |   |   |   |   |   |
| Run | Lowest pressure (psi) | Highest pressure (psi) | Lowest tank (ft) | Tank, end of day before last (ft) | Tank, end of run (ft) | Interconnect peak (gpm) | Interconnect, highest day (kgal) | Note |
| Recommended, as planned | 42.2 | 107.6 | 28.6 | 30.5 | 30.5 | 172.4 | 224 |   |
| Recommended, run 10 days instead of 5 | 42.2 | 107.6 | 28.6 | 30.5 | 30.5 | 172.4 | 224 | Same cycle every day after day 2. Holds if reopening slips. |
| Demand at the Nov 4-17 average (no 10% added) | 42.4 | 107.7 | 29.1 | 33 | 32.5 | 167.1 | 205 |   |
| Demand 10% above planned | 40.9 | 107.2 | 25.7 | 27.6 | 27.6 | 201.6 | 250 |   |
| Creek crossings 20% rougher than modeled (C x 0.8) | 41.3 | 109.9 | 26.5 | 28.2 | 28.2 | 193.6 | 243 | Right at the 110 psi limit. Reason for the midnight hold check. |
| Creek crossings 30% rougher than modeled (C x 0.7) | 40.8 | 111.2 | 25.4 | 27.8 | 27 | 204.1 | 248 | Over 110 psi. |
| Little Darby grade 5 ft lower (1079) | 41.2 | 107.4 | 26.2 | 28.1 | 28.1 | 141.6 | 129 | Meter runs backward (up to about 40 gpm) when the tank is near 33 ft. |
| Little Darby grade 5 ft higher (1089) | 42.6 | 107.1 | 29.6 | 32.7 | 32.6 | 212.3 | 283 | Close to the 300,000 gal daily limit. |
| HSP-1 fails at start, HSP-2 comes on by itself at 22 ft | 39.2 | 106.9 | 21.7 | 27.3 | 27.3 | 237.8 | 298 | Holds, but the daily purchase is nearly at the limit. Run HSP-2 at 30/33 instead. |
| Interconnect lost for the whole outage | 38.5 | 114.8 | 19.9 | 23.7 | 21.2 | 0 | 0 | Tank holds, but HSP-2 comes on and downtown goes over 110 psi. |
| Third St crossing (P-151) lost at start | 32.6 | 118.9 | 6.5 | 8.1 | 7.4 | 341.1 | 464 | Does not hold. Tank under 16 ft about hour 37; interconnect over 250 gpm about hour 19. |
| Mill St crossing (P-152) lost at start | 41 | 110.9 | 25.7 | 28.2 | 27.2 | 201.3 | 249 | Slightly over 110 psi. |
| No interconnect, HSP-2 locked off | 31 | 107.4 | 2.7 | 5.6 | 3.5 | 0 | 0 | Shows why the second supply is needed. Tank nearly empties. |
| Orange = outside a Section 4 or agreement limit. |   |   |   |   |   |   |   |   |
| Hold check after the valves close (12:15 to 12:45 am, HSP-1 running, tank about 32.5 ft) |   |   |   |   |   |   |   |   |
| Creek crossing condition | Plant discharge (psi) | Village Hall (psi) | HSP-1 flow (gpm) | Highest pressure (psi) |   |   |   |   |
| As modeled | 106.9 | 101.7 | 504 | 107.1 |   |   |   |   |
| C 10% lower | 108 | 102.9 | 479 | 108.3 |   |   |   |   |
| C 20% lower | 109.2 | 104.2 | 451 | 109.6 |   |   |   |   |
| C 30% lower | 110.5 | 105.6 | 419 | 110.9 |   |   |   |   |

**Sheet: Model setup**

| How the runs were set up |   |   |
|---|---|---|
| Item | Setting | Source or reason |
| Starting model | DF-WDS-2025-R2.inp, roughness, pump curve and pattern unchanged | Passed the October flow test check |
| Demand | Demand Multiplier 1.0233 | Demand sheet |
| Isolation | P-005 and P-006 closed | V-114 and V-117, outage plan Rev B |
| Isolated customers | J-150 demand (4 gpm average, 14 services) moved to J-104 | 2-inch temporary line is fed from H-26, which is at J-104 |
| Start | Midnight, T-1 at 32.0 ft, HSP-1 on, HSP-2 off | Outage plan step 2 |
| Length | 120 hours, 1-hour step, plus a step at each pump switch | SOP step 4 |
| Pumps in auto as now | HSP-1 on 26 / off 33 ft; HSP-2 on 22 / off 29 ft | Plant log, System data |
| Pumps in hand | Run continuously; altitude valve shuts T-1 at 35 ft | Plant log, System data |
| Interconnect | P-900 opened for runs 3, 4, 5. Little Darby grade 1084 ft | Plant log, System data |
| Recommended setup | P-900 open, HSP-1 on 30 / off 33 ft, HSP-2 on 22 / off 29 ft (does not run) | Saved as the .inp file |
| Pressures | 0.4333 psi per foot, at junction elevation. J-150 left out while isolated | EPANET convention |
| Solver | Runs were made with a program written for this review that solves the same equations as EPANET 2.2 (gradient method, Hazen-Williams, tank-level controls). The EPANET program itself was not available. | Checked three ways: October flow tests (within 1.4 psi), 336 hourly SCADA readings (within 1.1 psi), and a separate solution of the network equations for three conditions (within 0.01 psi). The .inp has not been opened in EPANET. Run it once there before Tuesday and compare with the Pressures and … |
| Interconnect cost, recommended | 1114 | kgal for 120 hours, by day from the model |
| Cost at \$6.85 per 1,000 gal | 7630.9 | 2026 rate, plant log |
| Interconnect cost, run 3 | 1272 | kgal for 120 hours |
| Cost at \$6.85 per 1,000 gal | 8713.2 |   |
