# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QRMWC\_model\_2014.inp

[Open the file](inputs/QRMWC_model_2014.inp) · INP file, 22 KB

```
[TITLE]
Quimby Ridge Mutual Water Company - distribution system model
Prepared by Sanders Hydraulics, March 2014 (job 13-118). M. Sanders
Elevations ft, NGVD 29 (USGS quad and field levels), finished grade at main.

;Demands are 2013 average day. Not calibrated to flow tests; C values from handbook by material.

;Skeleton: dead-end mains beyond the last hydrant or last modeled service tap are left off.
;Well 1 and the wholesale turnout are flow-controlled and are entered as negative demands.
;Do not use the global demand multiplier without resetting J-WELL1 and J-TURNOUT.

[JUNCTIONS]
;ID              Elev      Demand    Pattern
 J-100           606       0.00      DOM      ;Old Ranch Rd
 J-101           578       1.38      DOM      ;Old Ranch Rd
 J-102           560       2.30      DOM      ;Old Ranch Rd
 J-103           551       1.38      DOM      ;Old Ranch Rd
 J-104           542       1.84      DOM      ;Old Ranch Rd
 J-105           536       2.30      DOM      ;Old Ranch Rd
 J-106           528       1.38      DOM      ;Old Ranch Rd
 J-107           521       1.84      DOM      ;Old Ranch Rd
 J-108           514       2.30      DOM      ;Old Ranch Rd
 J-109           508       1.38      DOM      ;Old Ranch Rd
 J-110           501       1.38      DOM      ;Old Ranch Rd
 J-111           496       1.84      DOM      ;Old Ranch Rd
 J-112           490       2.30      DOM      ;Dove Hill Rd
 J-113           484       1.84      DOM      ;Dove Hill Rd
 J-114           479       1.84      DOM      ;Dove Hill Rd
 J-201           582       2.30      DOM      ;Vista Grande Dr
 J-202           571       2.76      DOM      ;Vista Grande Dr
 J-203           563       1.84      DOM      ;Vista Grande Dr
 J-204           552       2.30      DOM      ;Vista Grande Dr
 J-205           543       2.76      DOM      ;Vista Grande Dr
 J-206           534       1.84      DOM      ;Vista Grande Dr
 J-207           526       2.30      DOM      ;Vista Grande Dr
 J-208           518       2.76      DOM      ;Vista Grande Dr
 J-209           510       1.84      DOM      ;Casa Loma Way
 J-210           504       1.84      DOM      ;Casa Loma Way
 J-211           498       2.30      DOM      ;Casa Loma Way
 J-212           492       2.76      DOM      ;Casa Loma Way
 J-213           486       1.84      DOM      ;Casa Loma Way
 J-214           480       2.30      DOM      ;Casa Loma Way
 J-115           474       0.92      DOM      ;Dove Hill Loop
 J-301           556       3.22      DOM      ;Heron Ct
 J-302           548       3.68      DOM      ;Fallow Ct
 J-303           531       2.76      DOM      ;Madrone Pl
 J-304           534       3.22      DOM      ;Madrone Pl
 J-305           515       3.68      DOM      ;Sorrel Ln
 J-306           510       2.76      DOM      ;Sorrel Ln
 J-307           505       3.22      DOM      ;Sorrel Ln
 J-308           497       3.68      DOM      ;Bluebell Ct
 J-309           486       2.76      DOM      ;Kestrel Ct
 J-310           572       4.14      DOM      ;Crestline Ct
 J-311           549       3.22      DOM      ;Alder Ct
 J-312           540       3.68      DOM      ;Buckeye Ln
 J-313           533       2.76      DOM      ;Buckeye Ln
 J-314           522       3.22      DOM      ;Buckeye Ln
 J-315           513       3.68      DOM      ;Toyon Ct
 J-316           505       2.76      DOM      ;Casa Loma Ct
 J-317           499       3.22      DOM      ;Larkspur Ln
 J-318           493       3.68      DOM      ;Larkspur Ln
 J-319           487       2.76      DOM      ;Larkspur Ln
 J-320           480       2.76      DOM      ;Plum Tree Ct
 J-321           473       3.22      DOM      ;Dove Hill Ct
 J-322           473       3.68      DOM      ;Quail Run Ct
 J-WELL1         492       -205.16   CONST    ;Well 1 site
 J-TURNOUT       503       0.00      CONST    ;Turnout vault
 J-400           430       0.00      DOM      ;Larkmead Rd (PRV vault)
 J-401           424       2.76      DOM      ;Larkmead Rd
 J-400U          430       0.00      DOM      ;Larkmead Rd (PRV vault)
 J-402           416       3.22      DOM      ;Larkmead Rd
 J-403           407       2.30      DOM      ;Larkmead Rd
 J-404           398       2.76      DOM      ;Larkmead Rd
 J-405           390       3.22      DOM      ;Larkmead Rd
 J-406           383       2.30      DOM      ;Larkmead Rd
 J-407           377       2.76      DOM      ;Larkmead Rd
 J-408           372       3.22      DOM      ;Tule Ct
 J-409           379       2.30      DOM      ;Reed Ct
 J-410           388       2.30      DOM      ;Meadowlark Dr
 J-411           398       2.76      DOM      ;Meadowlark Dr
 J-412           409       3.22      DOM      ;Meadowlark Dr
 J-413           401       2.30      DOM      ;Meadowlark Dr
 J-414           391       2.76      DOM      ;Meadowlark Dr
 J-415           383       3.22      DOM      ;Meadowlark Dr
 J-416           369       2.30      DOM      ;Meadowlark Dr
 J-417           365       2.76      DOM      ;Meadowlark Dr
 J-BPS           571       0.00      DOM      ;Ridge booster
 J-500           574       0.00      DOM      ;Ridge booster
 J-501           630       1.84      DOM      ;Ridge Crest Dr
 J-502           668       2.30      DOM      ;Ridge Crest Dr
 J-503           695       1.38      DOM      ;Ridge Crest Dr
 J-504           718       1.84      DOM      ;Ridge Crest Dr
 J-505           731       2.30      DOM      ;Ridge Crest Dr
 J-506           726       1.38      DOM      ;Ridge Crest Dr
 J-507           712       1.84      DOM      ;Falcon Ridge Rd
 J-508           698       2.30      DOM      ;Falcon Ridge Rd
 J-509           684       1.38      DOM      ;Falcon Ridge Rd
 J-510           672       1.38      DOM      ;Falcon Ridge Rd
 J-511           702       1.84      DOM      ;Ridge Crest Dr
 J-512           738       2.30      DOM      ;Signal Ct
 J-513           705       1.38      DOM      ;Signal Ct
 J-514           690       1.84      DOM      ;Signal Ct
 J-515           661       2.30      DOM      ;Falcon Ridge Rd
 J-516           650       1.38      DOM      ;Ridge Crest Dr

[RESERVOIRS]
;ID              Head

[TANKS]
;ID              Elevation  InitLevel  MinLevel  MaxLevel  Diameter  MinVol
 T-QUIMBY        640        15         1.5       23        46        0  ;
 T-RIDGE         822        14         1.5       18        26        0  ;

[PIPES]
;ID              Node1           Node2           Length   Diam   Rough  MinorLoss Status
 P-100           T-QUIMBY        J-100           310      14     130    0         Open   ;DI Tank access rd
 P-101           J-100           J-101           515      12     130    0         Open   ;AC Old Ranch Rd
 P-102           J-101           J-102           560      12     130    0         Open   ;AC Old Ranch Rd
 P-103           J-102           J-103           555      12     130    0         Open   ;AC Old Ranch Rd
 P-104           J-103           J-104           505      10     130    0         Open   ;AC Old Ranch Rd
 P-105           J-104           J-105           500      10     130    0         Open   ;AC Old Ranch Rd
 P-106           J-105           J-106           505      10     130    0         Open   ;AC Old Ranch Rd
 P-107           J-106           J-107           455      10     130    0         Open   ;AC Old Ranch Rd
 P-108           J-107           J-108           455      10     130    0         Open   ;AC Old Ranch Rd
 P-109           J-108           J-109           460      10     130    0         Open   ;AC Old Ranch Rd
 P-110           J-109           J-110           465      8      140    0         Open   ;PVC Old Ranch Rd
 P-111           J-110           J-111           437      8      140    0         Open   ;PVC Old Ranch Rd
 P-112           J-111           J-112           435      8      140    0         Open   ;PVC Dove Hill Rd
 P-113           J-112           J-113           448      8      140    0         Open   ;PVC Dove Hill Rd
 P-114           J-113           J-114           455      8      140    0         Open   ;PVC Dove Hill Rd
 P-201           J-100           J-201           545      12     130    0         Open   ;AC Vista Grande Dr
 P-202           J-201           J-202           480      12     130    0         Open   ;AC Vista Grande Dr
 P-203           J-202           J-203           515      12     130    0         Open   ;AC Vista Grande Dr
 P-204           J-203           J-204           575      8      100    0         Open   ;CI Vista Grande Dr
 P-205           J-204           J-205           515      8      100    0         Open   ;CI Vista Grande Dr
 P-206           J-205           J-206           490      8      100    0         Open   ;CI Vista Grande Dr
 P-207           J-206           J-207           475      8      100    0         Open   ;CI Vista Grande Dr
 P-208           J-207           J-208           475      8      100    0         Open   ;CI Vista Grande Dr
 P-209           J-208           J-209           485      8      100    0         Open   ;CI Casa Loma Way
 P-210           J-209           J-210           465      6      100    0         Open   ;CI Casa Loma Way
 P-211           J-210           J-211           462      6      100    0         Open   ;CI Casa Loma Way
 P-212           J-211           J-212           442      8      100    0         Open   ;CI Casa Loma Way
 P-213           J-212           J-213           433      8      100    0         Open   ;CI Casa Loma Way
 P-214           J-213           J-214           422      8      100    0         Open   ;CI Casa Loma Way
 P-115           J-114           J-115           365      8      140    0         Open   ;PVC Dove Hill Loop
 P-116           J-115           J-214           405      8      140    0         Open   ;PVC Dove Hill Loop
 P-117           J-104           J-204           1570     6      100    0         Open   ;CI Miller Cutoff
 P-118           J-109           J-209           1870     6      100    0         Open   ;CI Paseo Alto
 P-301           J-102           J-301           430      6      130    0         Open   ;AC Heron Ct
 P-302           J-103           J-302           440      6      130    0         Open   ;AC Fallow Ct
 P-303           J-105           J-303           455      6      130    0         Open   ;AC Madrone Pl
 P-304           J-303           J-304           430      6      130    0         Open   ;AC Madrone Pl
 P-305           J-107           J-305           465      6      130    0         Open   ;AC Sorrel Ln
 P-306           J-305           J-306           440      6      130    0         Open   ;AC Sorrel Ln
 P-307           J-109           J-307           450      6      130    0         Open   ;AC Sorrel Ln
 P-308           J-110           J-308           440      6      140    0         Open   ;PVC Bluebell Ct
 P-309           J-112           J-309           445      6      140    0         Open   ;PVC Kestrel Ct
 P-310           J-203           J-310           430      6      100    0         Open   ;CI Crestline Ct
 P-311           J-204           J-311           440      4      100    0         Open   ;CI Alder Ct
 P-312           J-205           J-312           445      6      100    0         Open   ;CI Buckeye Ln
 P-313           J-312           J-313           445      6      100    0         Open   ;CI Buckeye Ln
 P-314           J-207           J-314           415      6      100    0         Open   ;CI Buckeye Ln
 P-315           J-208           J-315           435      6      100    0         Open   ;CI Toyon Ct
 P-316           J-209           J-316           425      6      100    0         Open   ;CI Casa Loma Ct
 P-317           J-210           J-317           435      6      100    0         Open   ;CI Larkspur Ln
 P-318           J-317           J-318           455      6      100    0         Open   ;CI Larkspur Ln
 P-319           J-212           J-319           445      6      100    0         Open   ;CI Larkspur Ln
 P-320           J-213           J-320           440      6      100    0         Open   ;CI Plum Tree Ct
 P-321           J-214           J-321           435      6      140    0         Open   ;PVC Dove Hill Ct
 P-322           J-114           J-322           445      6      140    0         Open   ;PVC Quail Run Ct
 P-331           J-304           J-306           560      6      130    0         Open   ;AC Sorrel Ln
 P-332           J-306           J-307           470      6      130    0         Open   ;AC Sorrel Ln
 P-333           J-313           J-314           460      6      100    0         Open   ;CI Buckeye Ln
 P-334           J-318           J-319           440      6      100    0         Open   ;CI Larkspur Ln
 P-341           J-212           J-WELL1         420      8      130    0         Open   ;DI Well 1 site
 P-342           J-210           J-TURNOUT       380      8      130    0         Open   ;DI Turnout vault
 P-400U          J-113           J-400U          780      8      140    0         Open   ;PVC Larkmead Rd
 P-401           J-400           J-401           160      8      140    0         Open   ;PVC Larkmead Rd
 P-402           J-401           J-402           415      8      140    0         Open   ;PVC Larkmead Rd
 P-403           J-402           J-403           435      8      140    0         Open   ;PVC Larkmead Rd
 P-404           J-403           J-404           435      8      140    0         Open   ;PVC Larkmead Rd
 P-405           J-404           J-405           435      8      140    0         Open   ;PVC Larkmead Rd
 P-406           J-405           J-406           460      8      140    0         Open   ;PVC Larkmead Rd
 P-407           J-406           J-407           450      8      140    0         Open   ;PVC Larkmead Rd
 P-408           J-407           J-408           450      6      140    0         Open   ;PVC Tule Ct
 P-409           J-408           J-409           425      6      140    0         Open   ;PVC Reed Ct
 P-410           J-409           J-410           435      6      140    0         Open   ;PVC Meadowlark Dr
 P-411           J-410           J-411           440      6      140    0         Open   ;PVC Meadowlark Dr
 P-412           J-402           J-412           435      6      140    0         Open   ;PVC Meadowlark Dr
 P-413           J-403           J-413           435      6      140    0         Open   ;PVC Meadowlark Dr
 P-414           J-404           J-414           425      6      140    0         Open   ;PVC Meadowlark Dr
 P-415           J-405           J-415           400      6      140    0         Open   ;PVC Meadowlark Dr
 P-416           J-407           J-416           435      6      140    0         Open   ;PVC Meadowlark Dr
 P-417           J-408           J-417           435      6      140    0         Open   ;PVC Meadowlark Dr
 P-418           J-411           J-401           610      6      140    0         Open   ;PVC Meadowlark Dr
 P-419           J-412           J-413           425      6      140    0         Open   ;PVC Meadowlark Dr
 P-420           J-413           J-414           430      6      140    0         Open   ;PVC Meadowlark Dr
 P-500           J-202           J-BPS           60       8      130    0         Open   ;AC Ridge booster
 P-501           J-500           J-501           545      6      130    0         Open   ;AC Ridge Crest Dr
 P-502           J-501           J-502           505      6      130    0         Open   ;AC Ridge Crest Dr
 P-503           J-502           J-503           480      6      130    0         Open   ;AC Ridge Crest Dr
 P-504           J-503           J-504           475      6      130    0         Open   ;AC Ridge Crest Dr
 P-505           J-504           J-505           500      6      130    0         Open   ;AC Ridge Crest Dr
 P-506           J-505           J-506           495      6      130    0         Open   ;AC Ridge Crest Dr
 P-507           J-506           J-507           475      6      130    0         Open   ;AC Falcon Ridge Rd
 P-508           J-507           J-508           465      6      130    0         Open   ;AC Falcon Ridge Rd
 P-509           J-508           J-509           470      6      130    0         Open   ;AC Falcon Ridge Rd
 P-510           J-509           J-510           435      6      130    0         Open   ;AC Falcon Ridge Rd
 P-511           J-503           J-511           420      6      130    0         Open   ;AC Ridge Crest Dr
 P-512           J-505           J-512           415      6      130    0         Open   ;AC Signal Ct
 P-513           J-507           J-513           415      6      130    0         Open   ;AC Signal Ct
 P-514           J-508           J-514           415      6      130    0         Open   ;AC Signal Ct
 P-515           J-510           J-515           415      6      130    0         Open   ;AC Falcon Ridge Rd
 P-516           J-502           J-516           350      6      130    0         Open   ;AC Ridge Crest Dr
 P-517           J-512           J-513           900      6      130    0         Open   ;AC Signal Ct
 P-520           J-505           T-RIDGE         640      8      130    0         Open   ;AC Ridge Tank rd

[PUMPS]
;ID              Node1           Node2           Parameters
 BP-1            J-BPS           J-500           HEAD BP  ;
 BP-2            J-BPS           J-500           HEAD BP  ;

[VALVES]
;ID              Node1           Node2           Diam   Type  Setting  MinorLoss
 PRV-1           J-400U          J-400           6      PRV   40       0  ;Larkmead vault

[STATUS]
;ID              Status
 BP-1            Closed
 BP-2            Closed

[PATTERNS]
;ID              Multipliers
 CONST           1.0
 DOM             0.55  0.50  0.48  0.50  0.62  0.95
 DOM             1.45  1.60  1.42  1.20  1.05  1.00
 DOM             0.98  0.95  0.95  1.02  1.15  1.35
 DOM             1.42  1.30  1.10  0.90  0.72  0.60

[CURVES]
;ID              Flow     Head
 BP              125      232

[CONTROLS]
 LINK BP-1 OPEN IF NODE T-RIDGE BELOW 12
 LINK BP-1 CLOSED IF NODE T-RIDGE ABOVE 16.5

[TIMES]
 Duration            24:00
 Hydraulic Timestep  0:15
 Pattern Timestep    1:00
 Report Timestep     1:00
 Start ClockTime     12 am
 Statistic           None

[REPORT]
 Status  No
 Summary No
 Page    0

[OPTIONS]
 Units               GPM
 Headloss            H-W
 Specific Gravity    1.0
 Viscosity           1.0
 Trials              100
 Accuracy            0.001
 Unbalanced          Continue 10
 Pattern             CONST
 Demand Multiplier   1.0

[COORDINATES]
;Node            X-Coord    Y-Coord
 J-100           900        4300      
 J-101           1400       4420      
 J-102           1950       4500      
 J-103           2500       4540      
 J-104           3000       4560      
 J-105           3500       4600      
 J-106           4000       4640      
 J-107           4450       4640      
 J-108           4900       4600      
 J-109           5350       4520      
 J-110           5800       4420      
 J-111           6220       4300      
 J-112           6620       4130      
 J-113           7000       3900      
 J-114           7300       3560      
 J-201           1150       3820      
 J-202           1500       3500      
 J-203           1950       3250      
 J-204           2500       3080      
 J-205           3000       2960      
 J-206           3480       2880      
 J-207           3950       2820      
 J-208           4420       2760      
 J-209           4900       2700      
 J-210           5360       2640      
 J-211           5820       2600      
 J-212           6260       2620      
 J-213           6680       2720      
 J-214           7060       2900      
 J-115           7320       3200      
 J-301           2010       4920      
 J-302           2540       4970      
 J-303           3530       5050      
 J-304           3950       5110      
 J-305           4490       5100      

… (the rest is in the original file)
```

## asset\_register\_rev11.xlsx

[Open the file](inputs/asset_register_rev11.xlsx) · Excel workbook, 18 KB

**Sheet: Pipes**

| Quimby Ridge MWC distribution asset register |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev. 11, March 2026. Pipe IDs follow the 2014 model where one exists. |   |   |   |   |   |   |   |   |   |
| Pipe ID | Street | From | To | Length (ft) | Nominal dia. (in.) | Material | Year installed | Status | Remarks |
| P-311 | Alder Ct | J-204 | J-311 | 440 | 4 | Cast iron, unlined | 1956 | In service |   |
| P-308 | Bluebell Ct | J-110 | J-308 | 440 | 6 | PVC C900 | 1996 | In service |   |
| P-312 | Buckeye Ln | J-205 | J-312 | 445 | 6 | Cast iron, unlined | 1956 | In service |   |
| P-313 | Buckeye Ln | J-312 | J-313 | 445 | 6 | Cast iron, unlined | 1956 | In service |   |
| P-314 | Buckeye Ln | J-207 | J-314 | 415 | 6 | Cast iron, unlined | 1956 | In service |   |
| P-333 | Buckeye Ln | J-313 | J-314 | 460 | 6 | Cast iron, unlined | 1956 | In service |   |
| P-316 | Casa Loma Ct | J-209 | J-316 | 425 | 6 | Cast iron, unlined | 1956 | In service |   |
| P-209 | Casa Loma Way | J-208 | J-209 | 485 | 8 | Cast iron, unlined | 1956 | In service |   |
| P-210 | Casa Loma Way | J-209 | J-210 | 465 | 8 | PVC C900 | 2018 | In service | Replaced 6 in. CI, Project 2018-03 |
| P-211 | Casa Loma Way | J-210 | J-211 | 462 | 8 | PVC C900 | 2018 | In service | Replaced 6 in. CI, Project 2018-03 |
| P-212 | Casa Loma Way | J-211 | J-212 | 442 | 8 | Cast iron, unlined | 1956 | In service |   |
| P-213 | Casa Loma Way | J-212 | J-213 | 433 | 8 | Cast iron, unlined | 1956 | In service |   |
| P-214 | Casa Loma Way | J-213 | J-214 | 422 | 8 | Cast iron, unlined | 1956 | In service |   |
| P-310 | Crestline Ct | J-203 | J-310 | 430 | 6 | Cast iron, unlined | 1956 | In service |   |
|   | Crestline Ct | J-310 | BO-7 | 410 | 6 | Cast iron, unlined | 1956 | In service | Dead end |
| P-321 | Dove Hill Ct | J-214 | J-321 | 435 | 6 | PVC C900 | 1996 | In service |   |
|   | Dove Hill Ct | J-321 | BO-11 | 240 | 4 | PVC C900 | 1996 | In service | Dead end |
| P-115 | Dove Hill Loop | J-114 | J-115 | 365 | 8 | PVC C900 | 1996 | In service |   |
| P-116 | Dove Hill Loop | J-115 | J-214 | 405 | 8 | PVC C900 | 1996 | In service |   |
| P-112 | Dove Hill Rd | J-111 | J-112 | 435 | 8 | PVC C900 | 1996 | In service |   |
| P-113 | Dove Hill Rd | J-112 | J-113 | 448 | 8 | PVC C900 | 1996 | In service |   |
| P-114 | Dove Hill Rd | J-113 | J-114 | 455 | 8 | PVC C900 | 1996 | In service |   |
| P-507 | Falcon Ridge Rd | J-506 | J-507 | 475 | 6 | Asbestos cement | 1978 | In service |   |
| P-508 | Falcon Ridge Rd | J-507 | J-508 | 465 | 6 | Asbestos cement | 1978 | In service |   |
| P-509 | Falcon Ridge Rd | J-508 | J-509 | 470 | 6 | Asbestos cement | 1978 | In service |   |
| P-510 | Falcon Ridge Rd | J-509 | J-510 | 435 | 6 | Asbestos cement | 1978 | In service |   |
| P-515 | Falcon Ridge Rd | J-510 | J-515 | 415 | 6 | Asbestos cement | 1978 | In service |   |
| P-302 | Fallow Ct | J-103 | J-302 | 440 | 6 | Asbestos cement | 1974 | In service |   |
| P-301 | Heron Ct | J-102 | J-301 | 430 | 6 | Asbestos cement | 1974 | In service |   |
|   | Heron Ct | J-301 | BO-2 | 215 | 4 | Asbestos cement | 1974 | In service | Dead end |
| P-309 | Kestrel Ct | J-112 | J-309 | 445 | 6 | PVC C900 | 1996 | In service |   |
| P-400U | Larkmead Rd | J-113 | J-400U | 780 | 8 | PVC C900 | 1996 | In service |   |
| P-401 | Larkmead Rd | J-400 | J-401 | 160 | 8 | PVC C900 | 1996 | In service |   |
| P-402 | Larkmead Rd | J-401 | J-402 | 415 | 8 | PVC C900 | 1996 | In service |   |
| P-403 | Larkmead Rd | J-402 | J-403 | 435 | 8 | PVC C900 | 1996 | In service |   |
| P-404 | Larkmead Rd | J-403 | J-404 | 435 | 8 | PVC C900 | 1996 | In service |   |
| P-405 | Larkmead Rd | J-404 | J-405 | 435 | 8 | PVC C900 | 1996 | In service |   |
| P-406 | Larkmead Rd | J-405 | J-406 | 460 | 8 | PVC C900 | 1996 | In service |   |
| P-407 | Larkmead Rd | J-406 | J-407 | 450 | 8 | PVC C900 | 1996 | In service |   |
| P-317 | Larkspur Ln | J-210 | J-317 | 435 | 6 | Cast iron, unlined | 1956 | In service |   |
| P-318 | Larkspur Ln | J-317 | J-318 | 455 | 6 | Cast iron, unlined | 1956 | In service |   |
| P-319 | Larkspur Ln | J-212 | J-319 | 445 | 6 | Cast iron, unlined | 1956 | In service |   |
| P-334 | Larkspur Ln | J-318 | J-319 | 440 | 6 | Cast iron, unlined | 1956 | In service |   |
| P-303 | Madrone Pl | J-105 | J-303 | 455 | 6 | Asbestos cement | 1974 | In service |   |
| P-304 | Madrone Pl | J-303 | J-304 | 430 | 6 | Asbestos cement | 1974 | In service |   |
|   | Madrone Pl | J-304 | BO-3 | 260 | 4 | Asbestos cement | 1974 | In service | Dead end |
| P-410 | Meadowlark Dr | J-409 | J-410 | 435 | 6 | PVC C900 | 1996 | In service |   |
| P-411 | Meadowlark Dr | J-410 | J-411 | 440 | 6 | PVC C900 | 1996 | In service |   |
| P-412 | Meadowlark Dr | J-402 | J-412 | 435 | 6 | PVC C900 | 1996 | In service |   |
| P-413 | Meadowlark Dr | J-403 | J-413 | 435 | 6 | PVC C900 | 1996 | In service |   |
| P-414 | Meadowlark Dr | J-404 | J-414 | 425 | 6 | PVC C900 | 1996 | In service |   |
| P-415 | Meadowlark Dr | J-405 | J-415 | 400 | 6 | PVC C900 | 1996 | In service |   |
| P-416 | Meadowlark Dr | J-407 | J-416 | 435 | 6 | PVC C900 | 1996 | In service |   |
| P-417 | Meadowlark Dr | J-408 | J-417 | 435 | 6 | PVC C900 | 1996 | In service |   |
| P-418 | Meadowlark Dr | J-411 | J-401 | 610 | 6 | PVC C900 | 1996 | In service |   |
| P-419 | Meadowlark Dr | J-412 | J-413 | 425 | 6 | PVC C900 | 1997 | In service |   |
| P-420 | Meadowlark Dr | J-413 | J-414 | 430 | 6 | PVC C900 | 1997 | In service |   |

… (50 more rows in the original file)

**Sheet: Valves**

| Valve | Street | On pipe | Location | Size (in.) | Type | Position of record | Last exercised | Remarks |
|---|---|---|---|---|---|---|---|---|
| V-01 | Tank access rd | P-100 | at T-QUIMBY | 14 | Butterfly | Open | 2022-05-18 |   |
| V-02 | Vista Grande Dr | P-201 | at J-100 | 12 | Butterfly | Open | 2022-05-18 |   |
| V-03 | Vista Grande Dr | P-202 | at J-201 | 12 | Butterfly | Open | 2022-05-18 |   |
| V-04 | Vista Grande Dr | P-203 | at J-202 | 12 | Butterfly | Open | 2022-05-18 |   |
| V-05 | Vista Grande Dr | P-204 | at J-203 | 8 | Gate | Open | 2022-05-18 |   |
| V-06 | Vista Grande Dr | P-205 | at J-204 | 8 | Gate | Open | 2022-05-18 |   |
| V-07 | Vista Grande Dr | P-206 | at J-205 | 8 | Gate | Open | 2022-05-18 |   |
| V-08 | Vista Grande Dr | P-207 | at J-206 | 8 | Gate | Open | 2022-05-18 |   |
| V-09 | Vista Grande Dr | P-208 | at J-207 | 8 | Gate | Open | 2022-05-18 |   |
| V-10 | Casa Loma Way | P-209 | at J-208 | 8 | Gate | Open | 2017-09-27 |   |
| V-11 | Casa Loma Way | P-210 | at J-209 | 8 | Gate | Open | 2017-09-27 |   |
| V-12 | Casa Loma Way | P-211 | at J-210 | 8 | Gate | Open | 2017-09-27 |   |
| V-13 | Casa Loma Way | P-212 | at J-211 | 8 | Gate | Open | 2017-09-27 |   |
| V-14 | Casa Loma Way | P-213 | at J-212 | 8 | Gate | Open | 2017-09-27 |   |
| V-15 | Casa Loma Way | P-214 | at J-213 | 8 | Gate | Open | 2017-09-27 |   |
| V-16 | Dove Hill Loop | P-115 | at J-114 | 8 | Gate | Open | 2017-09-27 |   |
| V-17 | Dove Hill Loop | P-116 | at J-115 | 8 | Gate | Open | 2017-09-27 |   |
| V-18 | Miller Cutoff | P-117 | at J-104 | 6 | Gate | Open | 2022-05-18 |   |
| V-19 | Paseo Alto | P-118 | at J-109 | 6 | Gate | Open | 2022-05-18 |   |
| V-20 | Heron Ct | P-301 | at J-102 | 6 | Gate | Open | 2017-09-27 |   |
| V-21 | Old Ranch Rd | P-101 | at J-100 | 12 | Butterfly | Open | 2022-05-17 |   |
| V-22 | Fallow Ct | P-302 | at J-103 | 6 | Gate | Open | 2022-05-17 |   |
| V-23 | Old Ranch Rd | P-102 | at J-101 | 12 | Butterfly | Open | 2022-05-17 |   |
| V-24 | Madrone Pl | P-303 | at J-105 | 6 | Gate | Open | 2022-05-17 |   |
| V-25 | Old Ranch Rd | P-103 | at J-102 | 12 | Butterfly | Open | 2022-05-17 |   |
| V-26 | Madrone Pl | P-304 | at J-303 | 6 | Gate | Open | 2022-05-17 |   |
| V-27 | Old Ranch Rd | P-104 | at J-103 | 10 | Gate | Open | 2022-05-17 |   |
| V-28 | Sorrel Ln | P-305 | at J-107 | 6 | Gate | Open | 2022-05-17 |   |
| V-29 | Old Ranch Rd | P-105 | at J-104 | 10 | Gate | Open | 2022-05-17 |   |
| V-30 | Sorrel Ln | P-306 | at J-305 | 6 | Gate | Open | 2022-05-17 |   |
| V-31 | Old Ranch Rd | P-106 | at J-105 | 10 | Gate | Open | 2022-05-17 |   |
| V-32 | Sorrel Ln | P-307 | at J-109 | 6 | Gate | Open | 2022-05-17 |   |
| V-33 | Old Ranch Rd | P-107 | at J-106 | 10 | Gate | Open | 2022-05-17 |   |
| V-34 | Bluebell Ct | P-308 | at J-110 | 6 | Gate | Open | 2022-05-17 |   |
| V-35 | Old Ranch Rd | P-108 | at J-107 | 10 | Gate | Open | 2022-05-17 |   |
| V-36 | Kestrel Ct | P-309 | at J-112 | 6 | Gate | Open | 2017-09-26 |   |
| V-37 | Crestline Ct | P-310 | at J-203 | 6 | Gate | Open | 2017-09-26 |   |
| V-38 | Old Ranch Rd | P-109 | at J-108 | 10 | Gate | Open | 2017-09-26 |   |
| V-39 | Alder Ct | P-311 | at J-204 | 4 | Gate | Open | 2017-09-26 |   |
| V-40 | Buckeye Ln | P-312 | at J-205 | 6 | Gate | Open | 2017-09-26 |   |
| V-41 | Old Ranch Rd | P-110 | at J-109 | 8 | Gate | Open | 2017-09-26 |   |
| V-42 | Buckeye Ln | P-313 | at J-312 | 6 | Gate | Open | 2017-09-26 |   |
| V-43 | Buckeye Ln | P-314 | at J-207 | 6 | Gate | Open | 2017-09-26 |   |
| V-44 | Old Ranch Rd | P-111 | at J-110 | 8 | Gate | Open | 2017-09-26 |   |
| V-45 | Toyon Ct | P-315 | at J-208 | 6 | Gate | Open | 2017-09-26 |   |
| V-46 | Casa Loma Ct | P-316 | at J-209 | 6 | Gate | Open | 2017-09-26 |   |
| V-47 | Dove Hill Rd | P-112 | at J-111 | 8 | Gate | Open | 2017-09-26 |   |
| V-48 | Larkspur Ln | P-317 | at J-210 | 6 | Gate | Open | 2017-09-26 |   |
| V-49 | Dove Hill Rd | P-113 | at J-112 | 8 | Gate | Open | 2017-09-26 |   |
| V-50 | Larkspur Ln | P-318 | at J-317 | 6 | Gate | Open | 2017-09-26 |   |
| V-51 | Dove Hill Rd | P-114 | at J-113 | 8 | Gate | Open | 2017-09-26 |   |
| V-52 | Larkspur Ln | P-319 | at J-212 | 6 | Gate | Open | 2017-09-27 |   |
| V-53 | Plum Tree Ct | P-320 | at J-213 | 6 | Gate | Open | 2017-09-27 |   |
| V-54 | Dove Hill Ct | P-321 | at J-214 | 6 | Gate | Open | 2017-09-27 |   |
| V-55 | Quail Run Ct | P-322 | at J-114 | 6 | Gate | Open | 2017-09-27 |   |
| V-56 | Sorrel Ln | P-331 | at J-304 | 6 | Gate | Open | 2017-09-27 |   |
| V-57 | Sorrel Ln | P-332 | at J-306 | 6 | Gate | Open | 2017-09-27 |   |
| V-58 | Buckeye Ln | P-333 | at J-313 | 6 | Gate | Open | 2017-09-27 |   |
| V-59 | Larkspur Ln | P-334 | at J-318 | 6 | Gate | Open | 2017-09-27 |   |

… (42 more rows in the original file)

**Sheet: Hydrants**

| Hydrant | Street | Model node | Type | Outlets | Year |
|---|---|---|---|---|---|
| H-01 | Old Ranch Rd | J-101 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1974 |
| H-02 | Old Ranch Rd | J-103 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1974 |
| H-03 | Old Ranch Rd | J-105 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1974 |
| H-04 | Old Ranch Rd | J-107 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1974 |
| H-05 | Old Ranch Rd | J-108 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1974 |
| H-06 | Old Ranch Rd | J-109 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1974 |
| H-07 | Old Ranch Rd | J-110 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-08 | Old Ranch Rd | J-111 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-09 | Dove Hill Rd | J-112 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-10 | Dove Hill Rd | J-113 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-11 | Dove Hill Rd | J-114 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-12 | Vista Grande Dr | J-202 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1988 |
| H-13 | Vista Grande Dr | J-204 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1988 |
| H-14 | Vista Grande Dr | J-205 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1988 |
| H-15 | Vista Grande Dr | J-207 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1988 |
| H-16 | Vista Grande Dr | J-208 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1988 |
| H-17 | Casa Loma Way | J-210 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1988 |
| H-18 | Casa Loma Way | J-211 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1988 |
| H-19 | Casa Loma Way | J-212 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1988 |
| H-20 | Casa Loma Way | J-214 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1988 |
| H-21 | Crestline Ct | J-310 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1956 |
| H-22 | Buckeye Ln | J-313 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1956 |
| H-23 | Larkspur Ln | J-317 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1956 |
| H-24 | Sorrel Ln | J-306 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1975 |
| H-25 | Larkmead Rd | J-402 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-26 | Larkmead Rd | J-405 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-27 | Larkmead Rd | J-406 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-28 | Tule Ct | J-408 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-29 | Meadowlark Dr | J-411 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |
| H-30 | Ridge Crest Dr | J-502 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1978 |
| H-31 | Ridge Crest Dr | J-505 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1978 |
| H-32 | Ridge Crest Dr | J-506 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1978 |
| H-33 | Falcon Ridge Rd | J-508 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1978 |
| H-34 | Falcon Ridge Rd | J-510 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1978 |
| H-35 | Dove Hill Loop | J-115 | Wet barrel | 1 x 4.5 in., 2 x 2.5 in. | 1996 |

**Sheet: Facilities**

| Facility | Item | Value |
|---|---|---|
| Quimby Tank | Type | Welded steel, ground level, 1974, recoated 2015 |
| Quimby Tank | Inside diameter (ft) | 46 |
| Quimby Tank | Overflow above floor (ft) | 24 |
| Quimby Tank | High water alarm (ft) | 23 |
| Quimby Tank | Outlet | 14 in. side outlet with 18 in. silt stop |
| Ridge Tank | Type | Bolted steel, 1978 |
| Ridge Tank | Inside diameter (ft) | 26 |
| Ridge Tank | Overflow above floor (ft) | 19 |
| Ridge Tank | High water alarm (ft) | 18 |
| Ridge Tank | Outlet | 8 in. side outlet with 18 in. silt stop |
| Ridge booster | Pumps | 2 x 15 hp end suction, 125 gpm at 232 ft, alternating, one runs at a time |
| Ridge booster | Standby power | Receptacle for portable set |
| Well 1 | Pump | Submersible, VFD held to 280 gpm |
| Well 1 | Standby power | 75 kW diesel with auto transfer |
| Wholesale turnout | Control | Flow control valve set to 320 gpm (contract maximum) |
| Wholesale turnout | Meter | 6 in. turbine, reads CCF |
| PRV-1 Larkmead | Setting | 40 psi downstream, 6 in. with 2 in. bypass |
| Ridge zone | Customers served | 63 |
| Main zone | Customers served | 282 |
| Larkmead zone | Customers served | 101 |

## board\_capital\_ideas\_2026-05.docx

[Open the file](inputs/board_capital_ideas_2026-05.docx) · Word document, 37 KB

#### Quimby Ridge Mutual Water Company

Capital ideas list, for the board meeting of May 19, 2026. Draft 3, I. Wagner

These are the four projects that have come up so far. Costs are from the 2025 rate study, brought up to 2026 dollars, and include design, inspection and 25% contingency. We have about \$900,000 in the capital reserve. Anything above that means a loan and a Prop 218-style mailing to shareholders, even if the lawyers say a mutual does not strictly need one.

| No. | Project                                     | What it is                                                                                                                                                                                                                                                    | Cost        |
|-----|---------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| 1   | Vista Grande and Casa Loma main replacement | Replace the rest of the 1956 cast iron on the south route, J-203 to J-209 and J-211 to J-214, with 10 in. PVC. About 4,300 ft. Reconnect 60 or so services.                                                                                                   | \$2,370,000 |
| 2   | Falcon Ridge tie                            | New 8 in. main from the end of Falcon Ridge Rd (J-515) down the PG&E easement to Larkspur Ln (J-318), about 2,450 ft, with a pressure reducing station at the bottom (ground about 493 ft) set to 50 psi. Brings Ridge zone water to the east side in a fire. | \$1,290,000 |
| 3   | Second main from Quimby Tank                | New 12 in. PVC from the tank (J-100) to Dove Hill Loop (J-115), parallel to Old Ranch Rd, about 6,400 ft.                                                                                                                                                     | \$3,840,000 |
| 4   | Crestline to Ridge zone                     | Move the 9 Crestline Ct services from the Main zone to the Ridge zone. About 760 ft of 4 in. from the end of Ridge Crest (J-516) and down the court. The existing 6 in. and hydrant H-21 stay on the Main zone.                                               | \$310,000   |

Comments so far

- No. 1 has been on the list since 2009. The pipe is 70 years old and everybody expects it to be next.

- No. 2 was suggested by a shareholder, on the grounds that the Ridge Tank sits 180 ft higher and "has pressure to spare."

- No. 4 is there because the top of Crestline has weak showers. The 2021 shareholder survey had five of the nine homes asking for it. It has always lost out to bigger things.

- Priya Hayes asked that staff bring a recommendation before any of these goes to the shareholders.

## fire\_district\_letter\_2026-04-28.pdf

[Open the file](inputs/fire_district_letter_2026-04-28.pdf) · PDF, 3 KB

```
East Foothills Fire Protection District
Fire Prevention Bureau, San Jose, California
April 28, 2026
Oscar Reed, General Manager
Quimby Ridge Mutual Water Company
Re: Dove Hill Commons, 28-bed memory care residence and community hall, Dove Hill Loop.
Plan check FP-26-0187. Applicant: Emma Maldonado
Mr. Reed,
The Bureau has finished its first review of the project above. The required fire flow, with the sprinkler
allowance already taken, is 1,500 gallons per minute at 20 pounds per square inch residual for a
duration of 2 hours, measured at the existing public hydrant on the project frontage (your H-35).
Please provide a statement from the water company that the system can supply this flow. The statement
must rest on a hydraulic analysis calibrated to flow tests made within the last 12 months. The 2014
analysis on file for the Quail Run lots is too old for this purpose. Test sheets and the calibration
comparison should be kept available for our review.
If improvements are needed, the statement should list them. The Bureau can condition the building
permit on improvements, but it will not allow combustible construction to start until the required flow
is in place and has been shown by a witnessed test.
The applicant's engineer gives the domestic and irrigation demand for the project as 7,200 gallons on
the maximum day. This is in addition to fire flow.
We need your response by June 5, 2026.
Diana Ramirez
Fire Marshal
cc: E. Maldonado; plan check file
```

## hydrant\_flow\_tests\_2026-04.pdf

[Open the file](inputs/hydrant_flow_tests_2026-04.pdf) · PDF, 20 KB

```
--- page 1 of 9 ---
HYDRANT FLOW TEST
Penitencia Utility Services, Field Services, San Jose
Form FS-22 rev 4
Sheet 1 of 9
System
Quimby Ridge MWC
Date
Tue 04/14/2026
Test no.
2026-01
Crew
LJ / SW
Flow hydrant
H-14  Vista Grande Dr
Time static read
09:12
Residual hydrant, gauge 1 (no. G-1)
H-13  Vista Grande Dr
Time residual read (flow steady)
09:17
Residual hydrant, gauge 2 (no. G-2)
H-15  Vista Grande Dr
Time flow stopped
09:19
Pressure (psi)
Gauge
Hydrant
Static
Residual
G-1
H-13
44
40
G-2
H-15
60
52
Flow
Outlet
Inside dia. (in.)
Outlet coefficient
Pitot (psi)
Flow (gpm)
2.5 in. #1
2.50
0.90
24
office
Sketch / notes
Flow across street, no damage. Static steady.
H-13
gauge 1
H-14
FLOW
H-15
gauge 2
Weather: clear, light wind
Traffic control: cones and one flagger. Dechlor pads at discharge.
Prepared: LJ    Checked: SW

--- page 2 of 9 ---
HYDRANT FLOW TEST
Penitencia Utility Services, Field Services, San Jose
Form FS-22 rev 4
Sheet 2 of 9
System
Quimby Ridge MWC
Date
Tue 04/14/2026
Test no.
2026-02
Crew
LJ / SW
Flow hydrant
H-16  Vista Grande Dr
Time static read
09:47
Residual hydrant, gauge 1 (no. G-1)
H-15  Vista Grande Dr
Time residual read (flow steady)
09:53
Residual hydrant, gauge 2 (no. G-2)
H-13  Vista Grande Dr
Time flow stopped
09:55
Pressure (psi)
Gauge
Hydrant
Static
Residual
G-1
H-15
56
49
G-2
H-13
49
47
Flow
Outlet
Inside dia. (in.)
Outlet coefficient
Pitot (psi)
Flow (gpm)
2.5 in. #1
2.50
0.90
15
office
Sketch / notes
One block down from Test 1. Some traffic noise on G-2, settled.
H-15
gauge 1
H-16
FLOW
H-13
gauge 2
Weather: clear, light wind
Traffic control: cones and one flagger. Dechlor pads at discharge.
Prepared: LJ    Checked: SW

--- page 3 of 9 ---
HYDRANT FLOW TEST
Penitencia Utility Services, Field Services, San Jose
Form FS-22 rev 4
Sheet 3 of 9
System
Quimby Ridge MWC
Date
Tue 04/14/2026
Test no.
2026-03
Crew
LJ / SW
Flow hydrant
H-05  Old Ranch Rd
Time static read
10:38
Residual hydrant, gauge 1 (no. G-1)
H-04  Old Ranch Rd
Time residual read (flow steady)
10:44
Residual hydrant, gauge 2 (no. G-2)
H-06  Old Ranch Rd
Time flow stopped
10:47
Pressure (psi)
Gauge
Hydrant
Static
Residual
G-1
H-04
57
49
G-2
H-06
68
59
Flow
Outlet
Inside dia. (in.)
Outlet coefficient
Pitot (psi)
Flow (gpm)
Steamer
4.50
0.90
8
office
Sketch / notes
2.5 in. barely moved the gauges so opened the steamer instead.
H-04
gauge 1
H-05
FLOW
H-06
gauge 2
Weather: clear, light wind
Traffic control: cones and one flagger. Dechlor pads at discharge.
Prepared: LJ    Checked: SW

--- page 4 of 9 ---
HYDRANT FLOW TEST
Penitencia Utility Services, Field Services, San Jose
Form FS-22 rev 4
Sheet 4 of 9
System
Quimby Ridge MWC
Date
Tue 04/14/2026
Test no.
2026-04
Crew
LJ / SW
Flow hydrant
H-07  Old Ranch Rd
Time static read
11:21
Residual hydrant, gauge 1 (no. G-1)
H-06  Old Ranch Rd
Time residual read (flow steady)
11:27
Residual hydrant, gauge 2 (no. G-2)
H-08  Old Ranch Rd
Time flow stopped
11:29
Pressure (psi)
Gauge
Hydrant
Static
Residual
G-1
H-06
63
51
G-2
H-08
75
73
Flow
Outlet
Inside dia. (in.)
Outlet coefficient
Pitot (psi)
Flow (gpm)
2.5 in. #1
2.50
0.90
19
office
2.5 in. #2
2.50
0.90
18
office
Sketch / notes
Both 2.5 in. ports flowing, diffusers on. Pitot read separately, N port then S
port.
H-06
gauge 1
H-07
FLOW
H-08
gauge 2
Weather: clear, light wind
Traffic control: cones and one flagger. Dechlor pads at discharge.
Prepared: LJ    Checked: SW

--- page 5 of 9 ---
HYDRANT FLOW TEST
Penitencia Utility Services, Field Services, San Jose
Form FS-22 rev 4
Sheet 5 of 9
System
Quimby Ridge MWC
Date
Tue 04/14/2026
Test no.
2026-05
Crew
LJ / SW
Flow hydrant
H-20  Casa Loma Way
Time static read
13:34
Residual hydrant, gauge 1 (no. G-1)
H-35  Dove Hill Loop
Time residual read (flow steady)
13:40
Residual hydrant, gauge 2 (no. G-2)
H-19  Casa Loma Way
Time flow stopped
13:43
Pressure (psi)
Gauge
Hydrant
Static
Residual
G-1
H-35
80
62
G-2
H-19
78
69
Flow
Outlet
Inside dia. (in.)
Outlet coefficient
Pitot (psi)
Flow (gpm)
2.5 in. #1
2.50
0.90
10
office
Sketch / notes
Closest pair to the Dove Hill Commons frontage. H-35 is the hydrant on the
frontage.
H-35
gauge 1
H-20
FLOW
H-19
gauge 2
Weather: clear, light wind
Traffic control: cones and one flagger. Dechlor pads at discharge.
Prepared: LJ    Checked: SW

--- page 6 of 9 ---
HYDRANT FLOW TEST
Penitencia Utility Services, Field Services, San Jose
Form FS-22 rev 4
Sheet 6 of 9
System
Quimby Ridge MWC
Date
Wed 04/15/2026
Test no.
2026-06
Crew
LJ / SW
Flow hydrant
H-09  Dove Hill Rd
Time static read
08:52
Residual hydrant, gauge 1 (no. G-1)
H-08  Old Ranch Rd
Time residual read (flow steady)
08:58
Residual hydrant, gauge 2 (no. G-2)
H-10  Dove Hill Rd
Time flow stopped
09:00
Pressure (psi)
Gauge
Hydrant
Static
Residual
G-1
H-08
66
33
G-2
H-10
76
45
Flow
Outlet
Inside dia. (in.)
Outlet coefficient
Pitot (psi)
Flow (gpm)
2.5 in. #1
2.50
0.90
9
office
Sketch / notes
Diffuser, some rusty color first 2 min, then clear.
H-08
gauge 1
H-09
FLOW
H-10
gauge 2
Weather: overcast early, clear by 10
Traffic control: cones and one flagger. Dechlor pads at discharge.
Prepared: LJ    Checked: SW

--- page 7 of 9 ---
HYDRANT FLOW TEST
Penitencia Utility Services, Field Services, San Jose
Form FS-22 rev 4
Sheet 7 of 9
System
Quimby Ridge MWC
Date
Wed 04/15/2026
Test no.
2026-07
Crew
LJ / SW
Flow hydrant
H-27  Larkmead Rd
Time static read
09:41
Residual hydrant, gauge 1 (no. G-1)
H-26  Larkmead Rd
Time residual read (flow steady)
09:46
Residual hydrant, gauge 2 (no. G-2)
H-28  Tule Ct
Time flow stopped
09:48
Pressure (psi)
Gauge
Hydrant
Static
Residual
G-1
H-26
56
54
G-2
H-28
69
66
Flow
Outlet
Inside dia. (in.)
Outlet coefficient
Pitot (psi)
Flow (gpm)
2.5 in. #1
2.50
0.90
13
office
Sketch / notes
Larkmead zone. PRV vault quiet before test, could hear it open up.
H-26
gauge 1
H-27
FLOW
H-28
gauge 2
Weather: overcast early, clear by 10
Traffic control: cones and one flagger. Dechlor pads at discharge.
Prepared: LJ    Checked: SW

--- page 8 of 9 ---
HYDRANT FLOW TEST
Penitencia Utility Services, Field Services, San Jose
Form FS-22 rev 4
Sheet 8 of 9
System
Quimby Ridge MWC
Date
Wed 04/15/2026
Test no.
2026-08
Crew
LJ / SW
Flow hydrant
H-32  Ridge Crest Dr
Time static read
10:29
Residual hydrant, gauge 1 (no. G-1)
H-31  Ridge Crest Dr
Time residual read (flow steady)
10:34
Residual hydrant, gauge 2 (no. G-2)
H-33  Falcon Ridge Rd
Time flow stopped
10:36
Pressure (psi)
Gauge
Hydrant
Static
Residual
G-1
H-31
45
43
G-2
H-33
65
61
Flow
Outlet
Inside dia. (in.)
Outlet coefficient
Pitot (psi)
Flow (gpm)
2.5 in. #1
2.50
0.90
12
office
Sketch / notes
Ridge zone. Booster was running the whole time.
H-31
gauge 1
H-32
FLOW
H-33
gauge 2
Weather: overcast early, clear by 10
Traffic control: cones and one flagger. Dechlor pads at discharge.
Prepared: LJ    Checked: SW

--- page 9 of 9 ---
HYDRANT FLOW TEST
Penitencia Utility Services, Field Services, San Jose
Form FS-22 rev 4
Sheet 9 of 9
System
Quimby Ridge MWC
Date
Wed 04/15/2026
Test no.
2026-09
Crew
LJ / SW
Flow hydrant
H-18  Casa Loma Way
Time static read
11:16
Residual hydrant, gauge 1 (no. G-1)
H-17  Casa Loma Way
Time residual read (flow steady)
11:22
Residual hydrant, gauge 2 (no. G-2)
H-19  Casa Loma Way
Time flow stopped
11:24
Pressure (psi)
Gauge
Hydrant
Static
Residual
G-1
H-17
65
57
G-2
H-19
76
67
Flow
Outlet
Inside dia. (in.)
Outlet coefficient
Pitot (psi)
Flow (gpm)
2.5 in. #1
2.50
0.90
11
office
Sketch / notes
New PVC end of Casa Loma.
H-17
gauge 1
H-18
FLOW
H-19
gauge 2
Weather: overcast early, clear by 10
Traffic control: cones and one flagger. Dechlor pads at discharge.
Prepared: LJ    Checked: SW
```

## production\_2016-2025.xlsx

[Open the file](inputs/production_2016-2025.xlsx) · Excel workbook, 8 KB

**Sheet: Monthly production**

| Monthly production by source, 2016 to 2025 |   |   |   |   |
|---|---|---|---|---|
| Meters read on the last day of the month. Source: monthly reports to the Division of Drinking Water |   |   |   |   |
| Year | Month | Well 1 (thousand gal) | Turnout (CCF) | Notes |
| 2016 | Jan | 4289 | 946 |   |
| 2016 | Feb | 3982.8 | 975 |   |
| 2016 | Mar | 4713 | 1007 |   |
| 2016 | Apr | 5171.1 | 1204 |   |
| 2016 | May | 5279 | 3460 |   |
| 2016 | Jun | 5288.4 | 4665 |   |
| 2016 | Jul | 6657.1 | 4317 |   |
| 2016 | Aug | 5831.6 | 5981 |   |
| 2016 | Sep | 6273.2 | 3679 |   |
| 2016 | Oct | 4793.2 | 3509 |   |
| 2016 | Nov | 4121.1 | 1535 |   |
| 2016 | Dec | 4014 | 1441 |   |
| 2017 | Jan | 4272.9 | 1306 |   |
| 2017 | Feb | 3914 | 960 |   |
| 2017 | Mar | 5208.2 | 791 |   |
| 2017 | Apr | 5717.4 | 1146 |   |
| 2017 | May | 5432.2 | 3863 |   |
| 2017 | Jun | 5701.4 | 5104 |   |
| 2017 | Jul | 7490.5 | 4304 |   |
| 2017 | Aug | 7260.2 | 4911 |   |
| 2017 | Sep | 5504.9 | 5068 |   |
| 2017 | Oct | 4418.9 | 4459 |   |
| 2017 | Nov | 4835.8 | 1268 |   |
| 2017 | Dec | 4593.7 | 1221 |   |
| 2018 | Jan | 4766.4 | 719 |   |
| 2018 | Feb | 3640 | 1146 |   |
| 2018 | Mar | 4882.6 | 1190 |   |
| 2018 | Apr | 5465.2 | 1437 |   |
| 2018 | May | 5132.9 | 3725 |   |
| 2018 | Jun | 5622.1 | 5057 |   |
| 2018 | Jul | 6207.3 | 5382 |   |
| 2018 | Aug | 7202.4 | 4826 |   |
| 2018 | Sep | 5320.5 | 4851 |   |
| 2018 | Oct | 4245.2 | 4309 | Tie-ins for Project 2018-03 |
| 2018 | Nov | 4533.7 | 1469 |   |
| 2018 | Dec | 4448.8 | 1111 |   |
| 2019 | Jan | 4300.4 | 766 |   |
| 2019 | Feb | 3760.4 | 750 |   |
| 2019 | Mar | 4442.9 | 1141 |   |
| 2019 | Apr | 4913.9 | 1464 |   |
| 2019 | May | 5316.9 | 3462 |   |
| 2019 | Jun | 5996 | 3705 |   |
| 2019 | Jul | 6047.5 | 5057 |   |
| 2019 | Aug | 6671.2 | 4805 |   |
| 2019 | Sep | 5961.8 | 3440 |   |
| 2019 | Oct | 4274.6 | 3871 |   |
| 2019 | Nov | 4436.1 | 1249 |   |
| 2019 | Dec | 4254.5 | 1509 | Main break Old Ranch Rd 9-10 Dec |
| 2020 | Jan | 4475.5 | 961 |   |
| 2020 | Feb | 4168.1 | 876 |   |
| 2020 | Mar | 4848.3 | 1203 |   |
| 2020 | Apr | 5664.3 | 1360 |   |
| 2020 | May | 5659.8 | 3539 |   |
| 2020 | Jun | 5429.8 | 5222 |   |
| 2020 | Jul | 7021.5 | 4530 |   |
| 2020 | Aug | 3261.2 | 9704 | Well 1 pump and motor pulled 3 Aug, back 24 Aug |
| 2020 | Sep | 6531.2 | 3892 |   |

… (63 more rows in the original file)

## scada\_export\_2026-04-13\_to\_04-15.csv

[Open the file](inputs/scada_export_2026-04-13_to_04-15.csv) · CSV table, 42 KB

| Timestamp | QT\_LEVEL\_FT | RT\_LEVEL\_FT | WELL1\_FLOW\_GPM | TURNOUT\_FLOW\_GPM | BP1\_RUN | BP2\_RUN | BPS\_DISCH\_PSI | PRV1\_DS\_PSI |
|---|---|---|---|---|---|---|---|---|
| 2026-04-13 00:00 | 13.89 | 14.6 | 0 | 0 | 0 | 0 | 113.8 | 40.1 |
| 2026-04-13 00:05 | 13.87 | 14.55 | 0 | 0 | 0 | 0 | 113.7 | 39.8 |
| 2026-04-13 00:10 | 13.85 | 14.57 | 0 | 0 | 0 | 0 | 113.7 | 39.9 |
| 2026-04-13 00:15 | 13.8 | 14.56 | 0 | 0 | 0 | 0 | 113.2 | 40.3 |
| 2026-04-13 00:20 | 13.76 | 14.55 | 0 | 0 | 0 | 0 | 113.5 | 39.7 |
| 2026-04-13 00:25 | 13.74 | 14.52 | 0 | 0 | 0 | 0 | 113.4 | 40.0 |
| 2026-04-13 00:30 | 13.72 | 14.52 | 0 | 0 | 0 | 0 | 113.7 | 40.3 |
| 2026-04-13 00:35 | 13.68 | 14.5 | 0 | 0 | 0 | 0 | 113.5 | 40.2 |
| 2026-04-13 00:40 | 13.67 | 14.49 | 0 | 0 | 0 | 0 | 113.5 | 39.5 |
| 2026-04-13 00:45 | 13.65 | 14.47 | 0 | 0 | 0 | 0 | 114.0 | 39.9 |
| 2026-04-13 00:50 | 13.62 | 14.46 | 0 | 0 | 0 | 0 | 113.8 | 39.6 |
| 2026-04-13 00:55 | 13.57 | 14.44 | 0 | 0 | 0 | 0 | 113.4 | 40.2 |
| 2026-04-13 01:00 | 13.58 | 14.43 | 0 | 0 | 0 | 0 | 113.8 | 39.8 |
| 2026-04-13 01:05 | 13.52 | 14.41 | 0 | 0 | 0 | 0 | 113.8 | 40.0 |
| 2026-04-13 01:10 | 13.52 | 14.39 | 0 | 0 | 0 | 0 | 113.4 | 40.1 |
| 2026-04-13 01:15 | 13.48 | 14.36 | 0 | 0 | 0 | 0 | 114.0 | 40.2 |
| 2026-04-13 01:20 | 13.44 | 14.39 | 0 | 0 | 0 | 0 | 113.5 | 40.6 |
| 2026-04-13 01:25 | 13.41 | 14.36 | 0 | 0 | 0 | 0 | 113.8 | 39.8 |
| 2026-04-13 01:30 | 13.4 | 14.36 | 0 | 0 | 0 | 0 | 113.6 | 39.9 |
| 2026-04-13 01:35 | 13.35 | 14.34 | 0 | 0 | 0 | 0 | 113.4 | 40.1 |
| 2026-04-13 01:40 | 13.32 | 14.32 | 0 | 0 | 0 | 0 | 113.6 | 40.2 |
| 2026-04-13 01:45 | 13.34 | 14.3 | 0 | 0 | 0 | 0 | 113.5 | 40.4 |
| 2026-04-13 01:50 | 13.3 | 14.29 | 0 | 0 | 0 | 0 | 113.6 | 39.9 |
| 2026-04-13 01:55 | 13.26 | 14.26 | 0 | 0 | 0 | 0 | 113.5 | 40.3 |
| 2026-04-13 02:00 | 13.22 | 14.25 | 0 | 0 | 0 | 0 | 113.9 | 40.1 |
| 2026-04-13 02:05 | 13.21 | 14.24 | 0 | 0 | 0 | 0 | 113.6 | 39.8 |
| 2026-04-13 02:10 | 13.18 | 14.24 | 0 | 0 | 0 | 0 | 113.7 | 40.2 |
| 2026-04-13 02:15 | 13.13 | 14.21 | 0 | 0 | 0 | 0 | 113.3 | 40.1 |
| 2026-04-13 02:20 | 13.14 | 14.2 | 0 | 0 | 0 | 0 | 113.5 | 40.3 |
| 2026-04-13 02:25 | 13.1 | 14.2 | 0 | 0 | 0 | 0 | 113.5 | 39.9 |
| 2026-04-13 02:30 | 13.08 | 14.18 | 0 | 0 | 0 | 0 | 113.4 | 39.8 |
| 2026-04-13 02:35 | 13.05 | 14.17 | 0 | 0 | 0 | 0 | 113.3 | 40.1 |
| 2026-04-13 02:40 | 13.01 | 14.15 | 0 | 0 | 0 | 0 | 114.1 | 40.4 |
| 2026-04-13 02:45 | 12.96 | 14.14 | 0 | 0 | 0 | 0 | 113.2 | 40.1 |
| 2026-04-13 02:50 | 12.97 | 14.12 | 0 | 0 | 0 | 0 | 113.6 | 40.3 |
| 2026-04-13 02:55 | 12.93 | 14.09 | 0 | 0 | 0 | 0 | 113.3 | 39.7 |
| 2026-04-13 03:00 | 12.93 | 14.09 | 0 | 0 | 0 | 0 | 113.5 | 39.4 |
| 2026-04-13 03:05 | 12.92 | 14.07 | 0 | 0 | 0 | 0 | 113.3 | 39.3 |
| 2026-04-13 03:10 | 12.86 | 14.07 | 0 | 0 | 0 | 0 | 113.7 | 39.9 |
| 2026-04-13 03:15 | 12.82 | 14.05 | 0 | 0 | 0 | 0 | 113.2 | 39.9 |
| 2026-04-13 03:20 | 12.81 | 14.03 | 0 | 0 | 0 | 0 | 113.2 | 40.2 |
| 2026-04-13 03:25 | 12.78 | 14.03 | 0 | 0 | 0 | 0 | 113.5 | 39.9 |
| 2026-04-13 03:30 | 12.76 | 14.0 | 0 | 0 | 0 | 0 | 113.5 | 39.7 |
| 2026-04-13 03:35 | 12.7 | 13.98 | 0 | 0 | 0 | 0 | 113.3 | 40.1 |
| 2026-04-13 03:40 | 12.67 | 13.96 | 0 | 0 | 0 | 0 | 113.3 | 39.3 |
| 2026-04-13 03:45 | 12.65 | 13.97 | 0 | 0 | 0 | 0 | 113.1 | 40.2 |
| 2026-04-13 03:50 | 12.61 | 13.94 | 0 | 0 | 0 | 0 | 113.7 | 40.2 |
| 2026-04-13 03:55 | 12.56 | 13.94 | 0 | 0 | 0 | 0 | 113.6 | 40.2 |
| 2026-04-13 04:00 | 12.56 | 13.92 | 0 | 0 | 0 | 0 | 113.5 | 40.4 |
| 2026-04-13 04:05 | 12.52 | 13.91 | 0 | 0 | 0 | 0 | 113.7 | 40.0 |
| 2026-04-13 04:10 | 12.54 | 13.85 | 280 | 0 | 0 | 0 | 113.4 | 39.7 |
| 2026-04-13 04:15 | 12.61 | 13.86 | 283 | 0 | 0 | 0 | 113.5 | 39.8 |
| 2026-04-13 04:20 | 12.7 | 13.84 | 281 | 0 | 0 | 0 | 113.2 | 40.1 |
| 2026-04-13 04:25 | 12.77 | 13.81 | 280 | 0 | 0 | 0 | 113.2 | 39.9 |
| 2026-04-13 04:30 | 12.85 | 13.78 | 280 | 0 | 0 | 0 | 113.6 | 40.2 |
| 2026-04-13 04:35 | 12.9 | 13.76 | 278 | 0 | 0 | 0 | 113.2 | 40.2 |
| 2026-04-13 04:40 | 12.95 | 13.76 | 281 | 0 | 0 | 0 | 113.5 | 39.8 |
| 2026-04-13 04:45 | 13.03 | 13.73 | 282 | 0 | 0 | 0 | 113.4 | 40.0 |
| 2026-04-13 04:50 | 13.11 | 13.68 | 280 | 0 | 0 | 0 | 113.3 | 40.1 |

… (805 more rows in the original file)

## survey\_points\_2026-04.csv

[Open the file](inputs/survey_points_2026-04.csv) · CSV table, 4 KB

| # Quimby Ridge MWC - hydrant and appurtenance survey |   |   |   |   |   |
|---|---|---|---|---|---|
| # Job 26-0412   field 2026-04-07/08   GNSS RTK, local grid (ft), elevations NAVD 88 (US survey ft) |   |   |   |   |   |
| Pt | X | Y | Elev | Code | Description |
| 101 | 590.57 | 4401.59 | 642.80 | BM | Quimby Tank, top of floor slab at manway |
| 102 | 375.32 | 1283.74 | 824.81 | BM | Ridge Tank, top of floor slab at manway |
| 103 | 1404.53 | 4404.36 | 583.33 | HYD | H-01 CL nozzle, Old Ranch Rd |
| 104 | 2482.47 | 4552.15 | 555.81 | HYD | H-02 CL nozzle, Old Ranch Rd |
| 105 | 3491.34 | 4590.44 | 541.09 | HYD | H-03 CL nozzle, Old Ranch Rd |
| 106 | 4467.84 | 4638.93 | 526.25 | HYD | H-04 CL nozzle, Old Ranch Rd |
| 107 | 4912.11 | 4599.15 | 519.19 | HYD | H-05 CL nozzle, Old Ranch Rd |
| 108 | 5355.01 | 4507.42 | 513.37 | HYD | H-06 CL nozzle, Old Ranch Rd |
| 109 | 5804.85 | 4433.25 | 506.32 | HYD | H-07 CL nozzle, Old Ranch Rd |
| 110 | 6220.83 | 4308.69 | 501.38 | HYD | H-08 CL nozzle, Old Ranch Rd |
| 111 | 6626.17 | 4114.31 | 494.57 | HYD | H-09 CL nozzle, Dove Hill Rd |
| 112 | 7009.3 | 3903.28 | 488.94 | HYD | H-10 CL nozzle, Dove Hill Rd |
| 113 | 7292.85 | 3543.12 | 483.99 | HYD | H-11 CL nozzle, Dove Hill Rd |
| 114 | 1513.16 | 3499.02 | 575.61 | HYD | H-12 CL nozzle, Vista Grande Dr |
| 115 | 2507.88 | 3093.64 | 556.56 | HYD | H-13 CL nozzle, Vista Grande Dr |
| 116 | 3007.71 | 2975.16 | 548.30 | HYD | H-14 CL nozzle, Vista Grande Dr |
| 117 | 3946.22 | 2830.83 | 531.43 | HYD | H-15 CL nozzle, Vista Grande Dr |
| 118 | 4418.01 | 2775.68 | 523.26 | HYD | H-16 CL nozzle, Vista Grande Dr |
| 119 | 5373.64 | 2625.51 | 508.83 | HYD | H-17 CL nozzle, Casa Loma Way |
| 120 | 5806.89 | 2589.81 | 503.18 | HYD | H-18 CL nozzle, Casa Loma Way |
| 121 | 6276.76 | 2617.7 | 496.82 | HYD | H-19 CL nozzle, Casa Loma Way |
| 122 | 7064.56 | 2892.84 | 485.22 | HYD | H-20 CL nozzle, Casa Loma Way |
| 123 | 1890.26 | 2825.89 | 576.80 | HYD | H-21 CL nozzle, Crestline Ct |
| 124 | 3414.63 | 2493.06 | 538.25 | HYD | H-22 CL nozzle, Buckeye Ln |
| 125 | 5363.03 | 2224.55 | 504.44 | HYD | H-23 CL nozzle, Larkspur Ln |
| 126 | 4926.55 | 5155.44 | 515.44 | HYD | H-24 CL nozzle, Sorrel Ln |
| 127 | 8312.83 | 4277.68 | 421.34 | HYD | H-25 CL nozzle, Larkmead Rd |
| 128 | 9526.17 | 4027.87 | 395.37 | HYD | H-26 CL nozzle, Larkmead Rd |
| 129 | 9832.98 | 3726.73 | 388.19 | HYD | H-27 CL nozzle, Larkmead Rd |
| 130 | 9834.57 | 2872.49 | 377.05 | HYD | H-28 CL nozzle, Tule Ct |
| 131 | 8587.7 | 2859.6 | 403.38 | HYD | H-29 CL nozzle, Meadowlark Dr |
| 132 | 821.94 | 2492.65 | 672.63 | HYD | H-30 CL nozzle, Ridge Crest Dr |
| 133 | 992.26 | 1144.28 | 735.88 | HYD | H-31 CL nozzle, Ridge Crest Dr |
| 134 | 1452.74 | 977.63 | 731.10 | HYD | H-32 CL nozzle, Ridge Crest Dr |
| 135 | 2325.19 | 1070.82 | 702.98 | HYD | H-33 CL nozzle, Falcon Ridge Rd |
| 136 | 3186.78 | 1267.43 | 677.26 | HYD | H-34 CL nozzle, Falcon Ridge Rd |
| 137 | 7312.58 | 3209.68 | 478.73 | HYD | H-35 CL nozzle, Dove Hill Loop |
| 138 | 1813.59 | 2424.12 | 606.84 | BO | BO-7 blowoff at end of main, Crestline Ct, grade |
| 139 | 2057.86 | 5103.91 | 555.75 | BO | BO-2 blowoff at end of main, Heron Ct, grade |
| 140 | 4207.3 | 5200.2 | 539.84 | BO | BO-3 blowoff at end of main, Madrone Pl, grade |
| 141 | 4493.15 | 2134.77 | 511.85 | BO | BO-9 blowoff at end of main, Toyon Ct, grade |
| 142 | 7653.13 | 2629.11 | 471.31 | BO | BO-11 blowoff at end of main, Dove Hill Ct, grade |
| 143 | 793.98 | 647.62 | 743.79 | BO | BO-14 blowoff at end of main, Ridge Crest Dr, grade |
| 144 | 1901.53 | 2843.24 | 576.30 | WM | Meter box, 410 Crestline Ct |
| 145 | 1848.24 | 2799.45 | 580.67 | WM | Meter box, 417 Crestline Ct |
| 146 | 1918.16 | 2731.48 | 584.46 | WM | Meter box, 424 Crestline Ct |
| 147 | 1839.4 | 2689.55 | 588.05 | WM | Meter box, 431 Crestline Ct |
| 148 | 1894.94 | 2645.21 | 591.52 | WM | Meter box, 438 Crestline Ct |
| 149 | 1828.84 | 2599.03 | 594.91 | WM | Meter box, 445 Crestline Ct |
| 150 | 1891.51 | 2547.9 | 598.23 | WM | Meter box, 452 Crestline Ct |
| 151 | 1810.11 | 2508.52 | 601.49 | WM | Meter box, 459 Crestline Ct |
| 152 | 1852.08 | 2446.37 | 604.71 | WM | Meter box, 466 Crestline Ct |
| 153 | 6317.2 | 3050.76 | 494.83 | PAD | Well 1 pump pad |
| 154 | 7751.74 | 4132.41 | 432.79 | VLT | PRV-1 vault rim, Larkmead |
| 155 | 1446.95 | 3422.88 | 573.82 | PAD | Booster station slab |

## system\_map\_rev11.pdf

[Open the file](inputs/system_map_rev11.pdf) · PDF, 71 KB

```
Ridge booster
PRV-1
BO-7
BO-2
BO-3
BO-9
BO-11
BO-14
Quimby Tank, floor 640
Ridge Tank, floor 822
Well 1
Wholesale turnout
OLD RANCH RD
DOVE HILL RD
VISTA GRANDE DR
CASA LOMA WAY
DOVE HILL LOOP
MILLER CUTOFF
PASEO ALTO
CRESTLINE CT
SORREL LN
BUCKEYE LN
LARKSPUR LN
LARKMEAD RD
MEADOWLARK DR
RIDGE CREST DR
FALCON RIDGE RD
SIGNAL CT
Dove Hill
Commons
(proposed)
MAIN ZONE
LARKMEAD ZONE
RIDGE ZONE
4 in.
6 in.
8 in.
10 in.
12 in.
14 in.
Hydrant
Valve
Blowoff
V-01
V-21
V-23
V-25
V-27
V-29
V-31
V-33
V-35
V-38
V-41
V-44
V-47
V-49
V-51
V-02
V-03
V-04
V-05
V-06
V-07
V-08
V-09
V-10
V-11
V-12
V-13
V-14
V-15
V-16
V-17
V-18
V-19
V-20
V-22
V-24
V-26
V-28
V-30
V-32
V-34
V-36
V-37
V-39
V-40
V-42
V-43
V-45
V-46
V-48
V-50
V-52
V-53
V-54
V-55
V-56
V-57
V-58
V-59
V-60
V-61
V-62
V-63
V-64
V-65
V-66
V-67
V-68
V-69
V-70
V-71
V-72
V-73
V-74
V-75
V-76
V-77
V-78
V-79
V-80
V-81
V-82
V-83
V-84
V-85
V-86
V-87
V-88
V-89
V-90
V-91
V-92
V-93
V-94
V-95
V-96
V-97
V-98
V-99
V-100
V-101
J-100
J-101
J-102
J-103
J-104
J-105
J-106
J-107
J-108
J-109
J-110
J-111
J-112
J-113
J-114
J-201
J-202
J-203
J-204
J-205
J-206
J-207
J-208
J-209
J-210
J-211
J-212
J-213
J-214
J-115
J-301
J-302
J-303
J-304
J-305
J-306
J-307
J-308
J-309
J-310
J-311
J-312
J-313
J-314
J-315
J-316
J-317
J-318
J-319
J-320
J-321
J-322
J-WELL1
J-TURNOUT
J-401
J-402
J-403
J-404
J-405
J-406
J-407
J-408
J-409
J-410
J-411
J-412
J-413
J-414
J-415
J-416
J-417
J-501
J-502
J-503
J-504
J-505
J-506
J-507
J-508
J-509
J-510
J-511
J-512
J-513
J-514
J-515
J-516
H-01
H-02
H-03
H-04
H-05
H-06
H-07
H-08
H-09
H-10
H-11
H-12
H-13
H-14
H-15
H-16
H-17
H-18
H-19
H-20
H-35
H-24
H-21
H-22
H-23
H-25
H-26
H-27
H-28
H-29
H-30
H-31
H-32
H-33
H-34
Quimby Ridge Mutual Water Company   Distribution system atlas, sheet 1 of 1
Schematic, not to scale. Rev. 11, March 2026. Junction numbers follow the 2014 model.
```

## test\_day\_notes.eml

[Open the file](inputs/test_day_notes.eml) · email, 1 KB

```
From: Liam Jimenez <liam.jimenez@penitenciautility.com>
To: Natalie Le <natalie.le@penitenciautility.com>
Cc: Sara Washington <sara.washington@penitenciautility.com>
Date: Thu, 16 Apr 2026 14:22:08 -0700
Subject: Quimby Ridge flow tests, what you need to know

Natalie,

All nine tests are done. Sheets are scanned into one PDF. Times on the sheets are off my phone.

- Two residual gauges on every test. I kept G-1 and Sara had G-2, so the gauge numbers on the sheets follow us around. Both are 0-160 liquid filled out of the truck box.
- Pressures are at the nozzle. Survey shot the nozzle centerlines the week before, so use those elevations.
- I left the flow column blank. Pitots are averaged by eye over about a minute, good to a pound.
- Everything ran in auto both days. We did not touch the well, the boosters or the PRV.

Set points out of the PLC, in case the old model is off:
  Well 1 on at 12.5 ft, off at 19 (Quimby Tank)
  Turnout on at 11, off at 17 (Quimby Tank), only comes on if the well can't keep up
  Booster on at 12, off at 16.5 (Ridge Tank), lead pump alternates each start

Quimby Tank gets down to about 11 most mornings on hot weeks in summer. It never goes much lower because the turnout catches it.

The SCADA export is straight from the historian, three days at five minutes, nothing cleaned up.

Liam
```

## work\_orders\_2017-2026.csv

[Open the file](inputs/work_orders_2017-2026.csv) · CSV table, 12 KB

| WO | Date | Type | Street | Work done | Crew |
|---|---|---|---|---|---|
| 17-001 | 2017-01-04 | Service leak | Kestrel Ct | Leak at curb stop 181 Kestrel Ct. Repaired, no shutdown. | QRMWC |
| 17-002 | 2017-01-12 | Meter | Quail Run Ct | Re-read, 376 Quail Run Ct. Read was right, customer has a toilet leak. | QRMWC |
| 17-003 | 2017-01-13 | Service leak | Tule Ct | Service leak at 399 Tule Ct. Replaced saddle and 12 ft of 1 in. copper. | QRMWC |
| 17-004 | 2017-02-02 | Meter | Sorrel Ln | Changed out meter at 332 Sorrel Ln, stopped register. | QRMWC |
| 17-005 | 2017-03-07 | Meter | Kestrel Ct | Re-read, 440 Kestrel Ct. Read was right, customer has a toilet leak. | QRMWC |
| 17-006 | 2017-04-24 | Hydrant | Casa Loma Way | H-20 weeping at an outlet, new seat rubber. | QRMWC |
| 17-007 | 2017-08-18 | Complaint | Old Ranch Rd | Rusty water at 1680 Old Ranch Rd. Flushed H-08, cleared in 20 min. | QRMWC |
| 17-008 | 2017-09-07 | Meter | Tule Ct | Re-read, 358 Tule Ct. Read was right, customer has a toilet leak. | QRMWC |
| 17-009 | 2017-09-26 | Valves | Old Ranch Rd | Exercised V-21 to V-51, all turn. V-38 stiff. | QRMWC |
| 17-010 | 2017-11-13 | Meter | Signal Ct | Changed out meter at 111 Signal Ct, stopped register. | QRMWC |
| 17-011 | 2017-12-04 | Locate | Dove Hill Ct | USA ticket, marked main and services. | QRMWC |
| 17-012 | 2017-12-15 | Complaint | Crestline Ct | Rusty water at 438 Crestline Ct. Flushed H-21, cleared in 25 min. | QRMWC |
| 18-001 | 2018-01-08 | Meter | Sorrel Ln | Re-read, 560 Sorrel Ln. Read was right, customer has a toilet leak. | QRMWC |
| 18-002 | 2018-01-10 | Service leak | Bluebell Ct | Leak at curb stop 437 Bluebell Ct. Repaired, no shutdown. | QRMWC |
| 18-003 | 2018-01-10 | Flushing | Fallow Ct | Flushed 40 min, ran clear. | QRMWC |
| 18-004 | 2018-02-19 | Meter | Alder Ct | Re-read, 406 Alder Ct. Read was right, customer has a toilet leak. | QRMWC |
| 18-005 | 2018-03-15 | Meter | Dove Hill Loop | Changed out meter at 291 Dove Hill Loop, stopped register. | QRMWC |
| 18-006 | 2018-07-17 | Locate | Heron Ct | USA ticket, marked main and services. | QRMWC |
| 18-007 | 2018-09-04 | Flushing | Dove Hill Loop | Flushed 25 min, ran clear. | QRMWC |
| 18-008 | 2018-09-14 | Service leak | Plum Tree Ct | Service leak at 441 Plum Tree Ct. Replaced saddle and 12 ft of 1 in. copper. | QRMWC |
| 18-009 | 2018-09-20 | Flushing | Falcon Ridge Rd | Flushed 15 min, ran clear. | QRMWC |
| 18-010 | 2018-10-04 | Main | Casa Loma Way | Project 2018-03, shut main 08:00 for tie-in at J-209. Back in service 16:40. | QRMWC |
| 18-011 | 2018-10-12 | Locate | Dove Hill Loop | USA ticket, marked main and services. | QRMWC |
| 18-012 | 2018-10-18 | Main | Casa Loma Way | Project 2018-03 final tie-in at J-211. Chlorinated, bac-t passed, in service. | QRMWC |
| 18-013 | 2018-11-09 | Hydrant | Ridge Crest Dr | Painted and lubed H-32. | QRMWC |
| 18-014 | 2018-11-13 | Flushing | Crestline Ct | Flushed 20 min, ran clear. | QRMWC |
| 19-001 | 2019-01-22 | Flushing | Casa Loma Ct | Flushed 15 min, ran clear. | QRMWC |
| 19-002 | 2019-03-06 | Complaint | Dove Hill Rd | Rusty water at 681 Dove Hill Rd. Flushed H-10, cleared in 10 min. | QRMWC |
| 19-003 | 2019-03-07 | Meter | Kestrel Ct | Re-read, 194 Kestrel Ct. Read was right, customer has a toilet leak. | QRMWC |
| 19-004 | 2019-03-11 | Service leak | Fallow Ct | Service leak at 471 Fallow Ct. Replaced saddle and 12 ft of 1 in. copper. | QRMWC |
| 19-005 | 2019-04-10 | Locate | Toyon Ct | USA ticket, marked main and services. | QRMWC |
| 19-006 | 2019-07-16 | Service leak | Tule Ct | Service leak at 542 Tule Ct. Replaced saddle and 12 ft of 1 in. copper. | QRMWC |
| 19-007 | 2019-09-17 | Hydrant | Vista Grande Dr | Painted and lubed H-16. | QRMWC |
| 19-008 | 2019-11-11 | Meter | Buckeye Ln | Changed out meter at 164 Buckeye Ln, stopped register. | QRMWC |
| 19-009 | 2019-12-02 | Flushing | Kestrel Ct | Flushed 40 min, ran clear. | QRMWC |
| 19-010 | 2019-12-10 | Main break | Old Ranch Rd | Beam break at lateral tap, 60 ft east of 2210. Shut V-44 and V-47, 21:15. Full circle clamp. V-47 opened 03:40, flushed H-08 until clear. Crew off 04:30. | QRMWC |
| 19-011 | 2019-12-12 | Service leak | Quail Run Ct | Service leak at 364 Quail Run Ct. Replaced saddle and 12 ft of 1 in. copper. | QRMWC |
| 20-001 | 2020-01-17 | Meter | Reed Ct | Changed out meter at 188 Reed Ct, stopped register. | QRMWC |
| 20-002 | 2020-04-02 | Meter | Kestrel Ct | Changed out meter at 124 Kestrel Ct, stopped register. | QRMWC |
| 20-003 | 2020-04-16 | Locate | Heron Ct | USA ticket, marked main and services. | QRMWC |
| 20-004 | 2020-07-14 | Complaint | Sorrel Ln | Rusty water at 267 Sorrel Ln. Flushed H-24, cleared in 25 min. | QRMWC |
| 20-005 | 2020-07-24 | Complaint | Crestline Ct | Air in lines at 424 Crestline Ct after flushing. Cleared at hose bib. | QRMWC |
| 20-006 | 2020-08-18 | Meter | Alder Ct | Re-read, 362 Alder Ct. Read was right, customer has a toilet leak. | QRMWC |
| 20-007 | 2020-08-24 | Well | Well 1 site | New pump and motor set, VFD set to 280 gpm. Back on line. | QRMWC |
| 20-008 | 2020-10-12 | Locate | Falcon Ridge Rd | USA ticket, marked main and services. | QRMWC |
| 20-009 | 2020-11-16 | Meter | Reed Ct | Changed out meter at 358 Reed Ct, stopped register. | QRMWC |
| 20-010 | 2020-12-23 | Locate | Ridge Crest Dr | USA ticket, marked main and services. | QRMWC |
| 21-001 | 2021-01-04 | Complaint | Heron Ct | Air in lines at 356 Heron Ct after flushing. Cleared at hose bib. | QRMWC |
| 21-002 | 2021-01-12 | Meter | Dove Hill Rd | Changed out meter at 2208 Dove Hill Rd, stopped register. | QRMWC |
| 21-003 | 2021-01-13 | Complaint | Larkspur Ln | Air in lines at 185 Larkspur Ln after flushing. Cleared at hose bib. | QRMWC |
| 21-004 | 2021-02-08 | Service leak | Quail Run Ct | Leak at curb stop 210 Quail Run Ct. Repaired, no shutdown. | QRMWC |
| 21-005 | 2021-04-09 | Hydrant | Ridge Crest Dr | Painted and lubed H-32. | QRMWC |
| 21-006 | 2021-04-23 | Complaint | Crestline Ct | Rusty water at 445 Crestline Ct. Flushed H-21, cleared in 20 min. | QRMWC |
| 21-007 | 2021-05-21 | Hydrant | Buckeye Ln | Painted and lubed H-22. | QRMWC |
| 21-008 | 2021-07-01 | Admin | System | Operations contract starts, Penitencia Utility Services. Records handed over. | PUS |
| 21-009 | 2021-07-14 | Service leak | Meadowlark Dr | Service leak at 551 Meadowlark Dr. Replaced saddle and 12 ft of 1 in. copper. | PUS |
| 21-010 | 2021-07-16 | Flushing | Kestrel Ct | Flushed 25 min, ran clear. | PUS |
| 21-011 | 2021-09-06 | Service leak | Dove Hill Loop | Service leak at 148 Dove Hill Loop. Replaced saddle and 12 ft of 1 in. copper. | PUS |
| 21-012 | 2021-10-04 | Locate | Dove Hill Loop | USA ticket, marked main and services. | PUS |

… (57 more rows in the original file)
