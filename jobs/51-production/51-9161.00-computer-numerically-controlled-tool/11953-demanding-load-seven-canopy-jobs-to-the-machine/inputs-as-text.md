# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DNC-07\_program\_transfer.docx

[Open the file](inputs/DNC-07_program_transfer.docx) · Word document, 37 KB

#### DNC-07 Program transfer, server to control

Islais Creek Metalcraft Rev 6, 12 January 2026 Owner: DNC desk

##### 1 The line

V1, V2, H1 and L1 share one RS-232 line through SWITCH-1. V3 and G1 are on Ethernet.

The line belongs to one control from the start of a transfer to the end of it. A program run from the line (RMT/DNC mode) holds the line until the program ends.

##### 2 Running from the line

An operator stays at the machine the whole time a program runs from the line. This includes a subprogram called from the line.

Memory cards and USB sticks are not used at any control. The slots are blanked.

##### 3 Who may change what

The DNC desk sets the port profiles on DNC01, keeps control memory in order, and may open the program edit locks (parameter 3202) for a load. Put the lock back and log it.

A port is set to match its control. Every other parameter belongs to controls maintenance and is changed only by Willie Richardson, in person, with a before-and-after punch.

##### 4 Customer programs

Customer programs go to the control as released. Leader, trailer and line-end characters belong to the link. Everything between the two % signs belongs to the customer, O numbers included.

Where a customer's setup sheet approves more than one machine, the DNC desk picks.

##### 5 Sets for other shifts

A set for another shift waits in OUTBOX on DNC01, in a folder named for the control. The operator calls it down from the control, so the plan has to tell them which folder, when, and what to see on the screen when it is right.

Nobody on second shift or Saturday releases programs, changes a set or decides between revisions.

##### 6 Records

The load plan is the record. File it with the work orders.

| Rev | Date       | By            | Change               |
|-----|------------|---------------|----------------------|
| 4   | 2023-06-02 | T. Ortega     | V3 data server added |
| 5   | 2024-10-21 | W. Richardson | Card slots blanked   |
| 6   | 2026-01-12 | T. Ortega     | Section 5 added      |

## HK\_PROGSERVER\_export\_2026-05-21.zip

[Open the file](inputs/HK_PROGSERVER_export_2026-05-21.zip) · ZIP archive, 715 KB

```
HK_PROGSERVER/RELEASED/0511_PIVOT_NODE/O7310.NC  (36,565 bytes)
HK_PROGSERVER/RELEASED/0511_PIVOT_NODE/O7311.NC  (1,558,967 bytes)
HK_PROGSERVER/RELEASED/0512_DRIVE_PLATE/O7420.NC  (80,748 bytes)
HK_PROGSERVER/RELEASED/0512_DRIVE_PLATE/O7421.NC  (24,611 bytes)
HK_PROGSERVER/RELEASED/0512_DRIVE_PLATE/O7422.NC  (3,911 bytes)
HK_PROGSERVER/RELEASED/0513_LATCH_HOUSING/O7510.NC  (5,368 bytes)
HK_PROGSERVER/RELEASED/0513_LATCH_HOUSING/O7511.NC  (3,526 bytes)
HK_PROGSERVER/RELEASED/0514_TRUNNION/O7610.NC  (1,072 bytes)
HK_PROGSERVER/RELEASED/0514_TRUNNION/O7611.NC  (12,328 bytes)
HK_PROGSERVER/RELEASED/0514_TRUNNION/O7612.NC  (15,005 bytes)
HK_PROGSERVER/RELEASED/0514_TRUNNION/O8100.NC  (387 bytes)
HK_PROGSERVER/RELEASED/0515_LOUVER_RAIL/O7720.NC  (240,070 bytes)
HK_PROGSERVER/RELEASED/0516_BUSHING/O7710.NC  (902 bytes)
HK_PROGSERVER/RELEASED/0517_FASCIA_CLIP/O17010.NC  (1,771 bytes)
HK_PROGSERVER/RELEASED/0517_FASCIA_CLIP/O17011.NC  (721 bytes)
HK_PROGSERVER/RELEASED/COMMON/O7390.NC  (179 bytes)
HK_PROGSERVER/RELEASED/COMMON/O7395.NC  (92 bytes)
HK_PROGSERVER/RELEASED/COMMON/O7790.NC  (130 bytes)
HK_PROGSERVER/RELEASED/COMMON/O8100.NC  (331 bytes)
HK_PROGSERVER/RELEASED/COMMON/O9010.NC  (1,945 bytes)
HK_PROGSERVER/SUPERSEDED/O7310_REV_C.NC  (31,633 bytes)
HK_PROGSERVER/SUPERSEDED/O7420_REV_D.NC  (45,183 bytes)
HK_PROGSERVER/SUPERSEDED/O7421_REV_D.NC  (24,611 bytes)
HK_PROGSERVER/SUPERSEDED/O7510_REV_B.NC  (4,497 bytes)
HK_PROGSERVER/SUPERSEDED/O7611_REV_A.NC  (10,991 bytes)
HK_PROGSERVER/SUPERSEDED/O7710_REV_B.NC  (733 bytes)
HK_PROGSERVER/SUPERSEDED/O7720_REV_A.NC  (121,244 bytes)
HK_PROGSERVER/WIP/O7420_REV_F_DRAFT.NC  (75,098 bytes)
HK_PROGSERVER/WIP/O7510_REV_D_DRAFT.NC  (5,719 bytes)
```

## HK\_release\_list\_R7.xlsx

[Open the file](inputs/HK_release_list_R7.xlsx) · Excel workbook, 9 KB

**Sheet: Jobs**

| Halyard Kinetics - CNC program release list R7 - Pier 48 rolling canopy, ship set 1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| ICM work order | HK part | Description | Material | Qty on Tue truck | HK planned control | Proved on |
| 26-0511 | HK-2207 | Pivot node | C95400 bronze casting | 28 | V1 | HK VMC-5 |
| 26-0512 | HK-2212 | Drive plate | A36 plate 1.25 | 14 | V3 | HK VMC-5 |
| 26-0513 | HK-2218 | Latch housing | 6061-T651 | 10 | V1 | HK VMC-2 |
| 26-0514 | HK-2224 | Trunnion | 4140 PH | 40 | H1 | HK HMC-1 |
| 26-0515 | HK-2230 | Louver rail | 6061-T6 bar | 3 | V2 | HK VMC-3 |
| 26-0516 | HK-2235 | Thrust bushing | C93200 bronze | 30 | L1 | HK Lathe 2 |
| 26-0517 | HK-2241 | Fascia clip | 316 SS sheet .125 | 120 | G1 | HK VF-4 |
| Issued 21 May 2026, D. Austin. Replaces R6 (13 May). |   |   |   |   |   |   |
| Truck: Tue 26 May 06:00, ICM dock. Canopy steel crew starts 27 May. |   |   |   |   |   |   |

**Sheet: Programs**

| Released programs (server path RELEASED/) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| ICM work order | Folder | Program | Rev | Released | What | Bytes |
| 26-0511 | 0511\_PIVOT\_NODE | O7310 | D | 2026-05-12 | Main + rough | 36565 |
| 26-0511 | 0511\_PIVOT\_NODE | O7311 | D | 2026-05-12 | Finish surface | 1558967 |
| 26-0512 | 0512\_DRIVE\_PLATE | O7420 | E | 2026-05-15 | Main | 80748 |
| 26-0512 | 0512\_DRIVE\_PLATE | O7421 | E | 2026-05-15 | Cam profile finish | 24611 |
| 26-0512 | 0512\_DRIVE\_PLATE | O7422 | C | 2026-03-30 | Chamfer | 3911 |
| 26-0513 | 0513\_LATCH\_HOUSING | O7510 | C | 2026-05-06 | Main | 5368 |
| 26-0513 | 0513\_LATCH\_HOUSING | O7511 | B | 2026-04-02 | Bolt pocket finish | 3526 |
| 26-0514 | 0514\_TRUNNION | O7610 | B | 2026-05-11 | Main | 1072 |
| 26-0514 | 0514\_TRUNNION | O7611 | B | 2026-05-11 | B0 face | 12328 |
| 26-0514 | 0514\_TRUNNION | O7612 | B | 2026-05-11 | B90 face | 15005 |
| 26-0514 | 0514\_TRUNNION | O8100 | A | 2026-05-11 | 6X pattern, 2224 only | 387 |
| 26-0515 | 0515\_LOUVER\_RAIL | O7720 | B | 2026-05-08 | Main | 240070 |
| 26-0516 | 0516\_BUSHING | O7710 | C | 2026-05-18 | Main | 902 |
| 26-0517 | 0517\_FASCIA\_CLIP | O17010 | A | 2026-04-29 | Main | 1771 |
| 26-0517 | 0517\_FASCIA\_CLIP | O17011 | A | 2026-04-29 | Profile sub | 721 |
| Shared subs and macros are not itemized per job. RELEASED/COMMON holds the released copy of each. |   |   |   |   |   |   |

**Sheet: Rev log**

| Changes since R5 |   |   |   |   |
|---|---|---|---|---|
| HK part | Program | Rev | Date | Change |
| HK-2207 | O7310 / O7311 | D | 2026-05-12 | Finish stepover .035 to .025, architect rejected scallop on first article. 2 rough levels added. |
| HK-2212 | O7420 / O7421 | E | 2026-05-15 | 24 cam slots (was 22), drive pin pattern changed, smoother slot ends. |
| HK-2218 | O7510 | C | 2026-05-06 | Pocket .140 deeper. Serial engrave added after OP10. |
| HK-2224 | O7610 / O7611 / O7612 / O8100 | B (O8100 A) | 2026-05-11 | Boss levels added. Bolt circle now 6X on 3.500, own pattern sub. |
| HK-2230 | O7720 | B | 2026-05-08 | Louver depth to .792 in .018 steps, was pulling bars out of the clamps. |
| HK-2235 | O7710 | C | 2026-05-18 | Bore 1.2495 to 1.2510 and ID oil groove added, shaft seized on the mockup. Rev B parts are scrap. Programmed on the new seat, proved on Lathe 2. |
| HK-2241 | O17010 / O17011 | A | 2026-04-29 | First release. |
| common | O7390 | C | 2026-04-27 | 90 s at S6000 added. |

## control\_directories\_2026-05-22.txt

[Open the file](inputs/control_directories_2026-05-22.txt) · text, 18 KB

```
ISLAIS CREEK METALCRAFT   DNC01   REMOTE DIRECTORY REPORT
TAKEN FRI 2026-05-22 06:38-07:05  H NGUYEN
CHARS = CHARACTERS IN CONTROL MEMORY.  DATE = LAST WRITE AT THE CONTROL.

================================================================
V1   FANUC 0i-MC   DIRECTORY (PART PROGRAM MEMORY)
================================================================
O-NO.   COMMENT                          CHARS   DATE
O5044   (HINGE LEAF OP10)                 5214   2026-01-14
O5045   (HINGE LEAF OP20)                 3377   2026-01-14
O5061   (FINIAL BASE)                     8842   2026-02-06
O5077   (SIGN LETTER BLANK S)             2951   2026-02-09
O5078   (SIGN LETTER BLANK L)             4108   2026-02-09
O5090   (PLAQUE BORDER)                   6270   2026-02-20
O5120   (NEWEL CAP CONTOUR)              44318   2026-05-14
O5121   (NEWEL CAP DRILL)                 2906   2026-03-02
O5190   (HINGE BORE CYCLE)                4618   2025-11-06
O5201   (KICKPLATE SLOT)                  4720   2026-03-19
O5202   (KICKPLATE DRILL)                 3105   2026-03-19
O5230   (GATE STILE OP10)                20864   2026-04-30
O5231   (GATE STILE OP20)                 8127   2026-04-30
O5305   (PORTAL SCREEN FRAME OP10)       24483   2026-05-19
O5306   (PORTAL SCREEN FRAME OP20)       15192   2026-05-19
O5312   (BAR RAIL ELBOW TOP)             30877   2026-05-20
O5313   (BAR RAIL ELBOW BTM)             21540   2026-05-20
O5314   (BAR RAIL BOLT PTN)               1066   2026-05-20
O7390   (SPINDLE WARM)                     151   2026-02-17
O9001   (PALLET CLAMP CONFIRM)             612   2025-02-11
O9010   (TOOL BREAK CHK)                  2214   2025-02-11
O9011   (WORK PROBE BORE)                 2986   2025-02-11
O9012   (WORK PROBE WEB)                  2871   2025-02-11
O9023   (TOOL SETTER CAL)                 3302   2025-02-11
----------------------------------------------------------------
          PROGRAM (NUM.)      MEMORY (CHAR.)
  USED:          24              224714
  FREE:         376               37430

================================================================
V2   FANUC 18-MC   DIRECTORY (PART PROGRAM MEMORY)
================================================================
O-NO.   COMMENT                          CHARS   DATE
O3012   (MAST STEP OP10)                  1904   2025-10-09
O3013   (MAST STEP OP20)                  1216   2025-10-09
O3016   (HASP PLATE OP10)                 1624   2026-01-09
O3017   (HASP PLATE OP20)                  596   2026-01-09
O3019   (HASP PLATE DRILL)                 389   2026-01-09
O3020   (STANCHION OP10)                   820   2026-01-19
O3022   (STANCHION OP20)                   839   2026-01-19
O3025   (LIGHT ARM OP10)                  1457   2026-01-20
O3027   (LIGHT ARM OP20)                  1544   2026-01-20
O3028   (HASP PLATE OP10)                 1329   2026-01-22
O3030   (HASP PLATE OP20)                  363   2026-01-22
O3031   (HASP PLATE DRILL)                1159   2026-01-22
O3032   (CLEAT OP10)                      1265   2026-01-13
O3033   (CLEAT OP20)                       562   2026-01-13
O3034   (ESCUTCHEON OP10)                  659   2026-01-26
O3038   (DOOR PULL OP10)                  1458   2026-01-26
O3042   (DOOR PULL OP20)                  1042   2026-01-26
O3046   (CHOCK OP10)                       762   2026-01-22
O3047   (CHOCK OP20)                      1176   2026-01-22
O3049   (CHOCK DRILL)                      344   2026-01-22
O3052   (SCREEN RAIL OP10)                1245   2026-01-23
O3054   (SCREEN RAIL OP20)                 860   2026-01-23
O3055   (DAVIT PLATE)                     2640   2026-01-22
O3056   (SCREEN RAIL DRILL)               1330   2026-01-23
O3060   (MULLION CAP OP10)                1344   2026-01-19
O3061   (MULLION CAP OP20)                 539   2026-01-19
O3064   (MULLION CAP DRILL)                944   2026-01-19
O3068   (RAIL BRKT OP10)                  1390   2026-01-22
O3070   (MULLION CAP OP10)                 702   2026-01-23
O3074   (MULLION CAP OP20)                 899   2026-01-23
O3075   (HASP PLATE OP10)                 1494   2026-02-02
O3077   (CANOPY CLIP OP10)                 990   2026-01-28
O3081   (ESCUTCHEON OP10)                  945   2026-02-12
O3082   (ESCUTCHEON OP20)                  617   2026-02-12
O3086   (ESCUTCHEON DRILL)                1029   2026-02-12
O3087   (STANCHION OP10)                   424   2026-01-29
O3088   (STANCHION OP20)                   443   2026-01-29
O3089   (STANCHION DRILL)                  531   2026-01-29
O3093   (HASP PLATE OP10)                 1357   2026-02-12
O3097   (CANOPY CLIP OP10)                1270   2026-01-30
O3099   (CANOPY CLIP OP20)                 474   2026-01-30
O3100   (CHOCK OP10)                      1420   2026-02-03
O3101   (LAMP RING OP10)                   357   2026-01-30
O3105   (HASP PLATE OP10)                 1289   2026-02-05
O3108   (HASP PLATE OP20)                 1480   2026-02-05
O3109   (HASP PLATE DRILL)                1255   2026-02-05
O3110   (POST BASE OP10)                   359   2026-02-06
O3111   (PICKET OP10)                     1276   2026-02-09
O3112   (PICKET OP10)                      451   2026-02-13
O3115   (PICKET OP20)                      815   2026-02-13
O3118   (PICKET OP10)                     1613   2026-02-17
O3121   (LIGHT ARM OP10)                   342   2026-02-20
O3122   (LIGHT ARM OP20)                  1009   2026-02-20
O3123   (LIGHT ARM DRILL)                  324   2026-02-20
O3124   (RAIL BRKT OP10)                  1141   2026-02-10
O3126   (RAIL BRKT OP20)                   967   2026-02-10
O3127   (BALUSTER OP10)                    788   2026-02-12
O3128   (STANCHION OP10)                  1501   2026-02-12
O3132   (STANCHION OP20)                  1619   2026-02-12
O3135   (LAMP RING OP10)                   526   2026-02-20
O3139   (LAMP RING OP20)                  1588   2026-02-20
O3140   (AWNING ARM SLOT)                 2377   2025-12-03
O3141   (AWNING ARM DRILL)                1102   2025-12-03
O3142   (ESCUTCHEON OP10)                  536   2026-02-18
O3143   (DOOR PULL OP10)                   741   2026-02-16
O3145   (DOOR PULL OP20)                  1017   2026-02-16
O3148   (ESCUTCHEON OP10)                  422   2026-02-17
O3152   (ESCUTCHEON OP20)                 1244   2026-02-17
O3156   (CANOPY CLIP OP10)                1296   2026-02-27
O3157   (CANOPY CLIP OP20)                 357   2026-02-27
O3159   (CANOPY CLIP DRILL)                852   2026-02-27
O3160   (CLEAT OP10)                       709   2026-02-23
O3164   (CLEAT OP20)                      1554   2026-02-23
O3166   (CLEAT DRILL)                      326   2026-02-23
O3170   (PICKET OP10)                     1497   2026-02-19
O3171   (PICKET OP20)                      357   2026-02-19
O3173   (MULLION CAP OP10)                1125   2026-02-24
O3176   (ESCUTCHEON OP10)                  891   2026-03-05
O3177   (ESCUTCHEON OP20)                 1619   2026-03-05
O3180   (ESCUTCHEON DRILL)                 850   2026-03-05
O3181   (POST BASE OP10)                  1577   2026-02-20
O3184   (POST BASE OP20)                  1417   2026-02-20
O3187   (CANOPY CLIP OP10)                1600   2026-03-11
O3188   (ESCUTCHEON OP10)                  446   2026-02-27
O3189   (ESCUTCHEON OP20)                 1166   2026-02-27
O3190   (RAIL BRKT OP10)                   420   2026-03-12
O3191   (RAIL BRKT OP20)                  1319   2026-03-12
O3192   (CHOCK OP10)                      1061   2026-03-13
O3195   (CHOCK OP20)                       857   2026-03-13
O3198   (SIGN CAN RETURN)                 1985   2026-04-08
O3199   (MULLION CAP OP10)                1501   2026-03-12
O3202   (MULLION CAP OP20)                1038   2026-03-12
O3203   (MULLION CAP DRILL)                723   2026-03-12
O3204   (CLEAT OP10)                       973   2026-03-17
O3208   (CLEAT OP20)                       785   2026-03-17
O3209   (CLEAT DRILL)                      397   2026-03-17
O3213   (THRESHOLD OP10)                   816   2026-03-19
O3214   (THRESHOLD OP20)                   977   2026-03-19
O3217   (CLEAT OP10)                       331   2026-03-13
O3220   (CLEAT OP20)                      1068   2026-03-13
O3224   (THRESHOLD OP10)                   447   2026-03-19
O3225   (THRESHOLD OP20)                  1015   2026-03-19
O3227   (CLEAT OP10)                      1208   2026-03-18
O3229   (CLEAT OP20)                      1060   2026-03-18
O3233   (CLEAT DRILL)                     1627   2026-03-18
O3235   (CANOPY CLIP OP10)                1412   2026-03-20
O3236   (RAIL BRKT OP10)                   626   2026-03-24
O3239   (RAIL BRKT OP20)                  1024   2026-03-24
O3240   (BALUSTER OP10)                   1146   2026-03-26
O3243   (LAMP RING OP10)                   356   2026-03-27
O3244   (LAMP RING OP20)                  1598   2026-03-27
O3245   (CLEAT OP10)                       444   2026-03-23
O3249   (HASP PLATE OP10)                  814   2026-03-26
O3250   (HASP PLATE OP20)                 1171   2026-03-26
O3254   (MULLION CAP OP10)                1563   2026-04-03
O3256   (MULLION CAP OP20)                1406   2026-04-03
O3260   (DOOR PULL OP10)                   762   2026-04-02
O3261   (ESCUTCHEON OP10)                  819   2026-04-07
O3262   (ESCUTCHEON OP20)                  470   2026-04-07
O3277   (FLAGPOLE SHOE)                   2058   2026-02-12
O3301   (4X .375 PATTERN)                  388   2024-06-10
O9001   (TABLE POSITION CHK)               540   2021-08-03
O9023   (EDGE FIND)                       1480   2021-08-03
----------------------------------------------------------------
          PROGRAM (NUM.)      MEMORY (CHAR.)
  USED:         123              124858
  FREE:           2                6214

================================================================
V3   FANUC 18i-MB   DIRECTORY (PART PROGRAM MEMORY)
================================================================
O-NO.   COMMENT                          CHARS   DATE
O5505   (ESCUTCHEON OP10)                 2455   2026-02-20
O5507   (ESCUTCHEON OP20)                 2628   2026-02-20
O5508   (BALUSTER OP10)                   6505   2026-04-16
O5513   (BALUSTER OP20)                   5538   2026-04-16
O5518   (DOOR PULL OP10)                  5207   2026-04-17
O5523   (DOOR PULL OP20)                  3463   2026-04-17
O5528   (POST BASE OP10)                  4982   2026-03-19
O5530   (POST BASE OP20)                  5123   2026-03-19
O5532   (LAMP RING OP10)                  4464   2026-04-27
O5537   (LAMP RING OP20)                  4837   2026-04-27
O5542   (SCREEN RAIL OP10)                2879   2026-03-12
O5544   (SCREEN RAIL OP20)                4363   2026-03-12
O5546   (HASP PLATE OP10)                 1878   2026-02-04
O5551   (HASP PLATE OP20)                 3423   2026-02-04
O5553   (PICKET OP10)                     7532   2026-03-05
O5558   (PICKET OP20)                     4799   2026-03-05
O5560   (CHOCK OP10)                      3761   2026-04-15
O5565   (CHOCK OP20)                      7049   2026-04-15
O5570   (SCREEN RAIL OP10)                7467   2026-02-17
O5571   (SCREEN RAIL OP20)                4628   2026-02-17
O5573   (PICKET OP10)                     7010   2026-03-18
O5574   (PICKET OP20)                     1063   2026-03-18
O5579   (DOOR PULL OP10)                  8152   2026-04-03
O5581   (DOOR PULL OP20)                  6047   2026-04-03
O5586   (POST BASE OP10)                  7090   2026-02-24
O5587   (POST BASE OP20)                  4007   2026-02-24
O5589   (CANOPY CLIP OP10)                1729   2026-04-23
O5594   (CANOPY CLIP OP20)                7874   2026-04-23
O5599   (HASP PLATE OP10)                 1279   2026-04-02
O5604   (HASP PLATE OP20)                 6889   2026-04-02
O5605   (LAMP RING OP10)                  6859   2026-01-19
O5610   (LAMP RING OP20)                  5907   2026-01-19
O5611   (SCREEN RAIL OP10)                1348   2026-04-03
O5616   (SCREEN RAIL OP20)                3861   2026-04-03
O5618   (LIGHT ARM OP10)                  3855   2026-03-27
O5619   (LIGHT ARM OP20)                  4992   2026-03-27
O5620   (PICKET OP10)                     7324   2026-04-06
O5621   (PICKET OP20)                     3011   2026-04-06
O9001   (PALLET CLAMP CONFIRM)             612   2025-02-11
O9011   (WORK PROBE BORE)                 2986   2025-02-11
O9012   (WORK PROBE WEB)                  2871   2025-02-11
O9023   (TOOL SETTER CAL)                 3302   2025-02-11
----------------------------------------------------------------
          PROGRAM (NUM.)      MEMORY (CHAR.)
  USED:          42              191049
  FREE:         358              333239

V3 DATA SERVER  /DATASV   (FTP LISTING)
  (NO FILES)      FREE 412 MB

================================================================
H1   FANUC 16i-MB   DIRECTORY (PART PROGRAM MEMORY)
================================================================
O-NO.   COMMENT                          CHARS   DATE
O6102   (HASP PLATE OP10)                 4433   2026-03-09
O6104   (HASP PLATE OP20)                 6047   2026-03-09
O6109   (ESCUTCHEON OP10)                 4217   2026-02-13
O6111   (ESCUTCHEON OP20)                 8545   2026-02-13
O6116   (MULLION CAP OP10)                5483   2026-02-10
O6118   (MULLION CAP OP20)                5120   2026-02-10
O6119   (RAIL BRKT OP10)                  6955   2026-02-03
O6120   (RAIL BRKT OP20)                  7530   2026-02-03
O6125   (DOOR PULL OP10)                  7453   2026-05-01
O6130   (DOOR PULL OP20)                  5045   2026-05-01
O6131   (RAIL BRKT OP10)                  7777   2026-01-20
O6133   (RAIL BRKT OP20)                  8897   2026-01-20
O6135   (THRESHOLD OP10)                  4163   2026-03-19
O6140   (THRESHOLD OP20)                  7932   2026-03-19
O6145   (CHOCK OP10)                      6579   2026-01-20
O6147   (CHOCK OP20)                      4048   2026-01-20
O6148   (ESCUTCHEON OP10)                 8007   2026-02-20
O6149   (ESCUTCHEON OP20)                 2204   2026-02-20
O6154   (THRESHOLD OP10)                  7584   2026-01-23
O6155   (THRESHOLD OP20)                  2657   2026-01-23
O6157   (SCREEN RAIL OP10)                3097   2026-03-20
O6158   (SCREEN RAIL OP20)                4336   2026-03-20
O6163   (DOOR PULL OP10)                  5054   2026-02-02
O6164   (DOOR PULL OP20)                  8988   2026-02-02
O6165   (MULLION CAP OP10)                4663   2026-04-29
O6167   (MULLION CAP OP20)                8123   2026-04-29
O6169   (ESCUTCHEON OP10)                 5329   2026-03-24
O6170   (ESCUTCHEON OP20)                 3288   2026-03-24
O6172   (BALUSTER OP10)                   1207   2026-04-28
O6174   (BALUSTER OP20)                   4171   2026-04-28
O6176   (DOOR PULL OP10)                  7034   2026-01-15
O6178   (DOOR PULL OP20)                  2038   2026-01-15
O6179   (HASP PLATE OP10)                 8751   2026-02-10
O6180   (HASP PLATE OP20)                 6213   2026-02-10
O6182   (SCREEN RAIL OP10)                3664   2026-03-27
O6187   (SCREEN RAIL OP20)                8391   2026-03-27
O6192   (BALUSTER OP10)                   1245   2026-02-20
O6194   (BALUSTER OP20)                   2288   2026-02-20
O6195   (LIGHT ARM OP10)                  1184   2026-03-16
O6200   (LIGHT ARM OP20)                  4878   2026-03-16
O6201   (RAIL BRKT OP10)                  1841   2026-04-29
O6202   (RAIL BRKT OP20)                  5601   2026-04-29
O6203   (HASP PLATE OP10)                 8299   2026-01-20
O6204   (HASP PLATE OP20)                 6116   2026-01-20
O6980   (GATE OPERATOR BODY MAIN)         1844   2026-05-18
O6981   (GATE OPERATOR BODY B0)          17320   2026-05-18
O6982   (GATE OPERATOR BODY B180)        14906   2026-05-18
O8100   (M12 THREADMILL PATTERN)          1127   2026-05-18
O9001   (B AXIS CLAMP CHK)                 702   2024-09-17
O9012   (WORK PROBE WEB)                  2871   2024-09-17
O9023   (TOOL SETTER CAL)                 3302   2024-09-17
----------------------------------------------------------------
          PROGRAM (NUM.)      MEMORY (CHAR.)
  USED:          51              278547
  FREE:         349              245741

================================================================
L1   FANUC 18i-TB   DIRECTORY (PART PROGRAM MEMORY)
================================================================
O-NO.   COMMENT                          CHARS   DATE
O2010   (COLLAR 2.0)                       988   2026-01-05
O2011   (COLLAR 2.5)                      1004   2026-01-06
O2024   (SPIGOT OP10)                     1422   2026-01-07
O2025   (SPIGOT OP20)                     1190   2026-02-08
O2040   (THUMBSCREW)                      1377   2026-02-09
O2051   (KNOB BLANK)                      1840   2026-02-10
O2052   (KNOB FORM)                       2203   2026-03-11
O2066   (STANDOFF 1.5)                     812   2026-03-12
O2067   (STANDOFF 2.25)                    815   2026-03-13
O2080   (TIE ROD END)                     1933   2026-04-14
----------------------------------------------------------------
          PROGRAM (NUM.)      MEMORY (CHAR.)
  USED:          10               13584
  FREE:         190              117488

================================================================
G1   HAAS (GEN 16 CTRL)   DIRECTORY (PART PROGRAM MEMORY)
================================================================
O-NO.   COMMENT                          CHARS   DATE
O12040  (VENT GRILLE)                     6120   2026-04-14
O12041  (VENT GRILLE SUB)                  840   2026-04-14
O12077  (COUNTER TEMPLATE)               18233   2026-04-14
O13002  (KIOSK FACE)                     22904   2026-04-14
----------------------------------------------------------------
          PROGRAM (NUM.)      MEMORY (CHAR.)
  USED:           4               48097
  FREE:         496             1000479
```

## control\_parameters\_2026-05-22.txt

[Open the file](inputs/control_parameters_2026-05-22.txt) · text, 3 KB

```
(ISLAIS CREEK METALCRAFT  PARAMETER PUNCH  EXCERPTS 0020-0123 / 3201-3413 / 6000-6089)
(TAKEN 2026-05-22 H NGUYEN   V1 V2 V3 H1 L1    G1 IS HAAS - NOT INCLUDED)

(V1  FANUC 0i-MC)
%
N00020P1
N00100P00100000
N00101P00000001
N00102P0
N00103P12
N00111P00000001
N00112P0
N00113P11
N00121P00000001
N00122P0
N00123P11
N03201P01000000
N03202P00010000
N03203P00000000
N03204P00000000
N03401P00000000
N03402P00000000
N03403P00000000
N03404P00000100
N03410P10
N03411P0
N03412P0
N03413P0
N06000P00000000
N06001P00000000
N06003P00000000
N06030P0
N06050P110
N06051P0
N06052P0
N06053P0
N06054P0
N06055P0
N06056P0
N06057P0
N06058P0
N06059P0
N06071P61
N06072P0
N06073P0
N06074P0
N06075P0
N06076P0
N06077P0
N06078P0
N06079P0
N06080P0
N06081P0
N06082P0
N06083P0
N06084P0
N06085P0
N06086P0
N06087P0
N06088P0
N06089P0
%

(V2  FANUC 18-MC)
%
N00020P0
N00100P00100000
N00101P00000001
N00102P0
N00103P10
N00111P00000001
N00112P0
N00113P11
N00121P00000001
N00122P0
N00123P11
N03201P01000000
N03202P00010001
N03203P00000000
N03204P00000000
N03401P00000000
N03402P00000000
N03403P00000000
N03404P00000100
N03410P10
N03411P0
N03412P0
N03413P0
N06000P00000000
N06001P00000000
N06003P00000000
N06030P0
N06050P110
N06051P0
N06052P0
N06053P0
N06054P0
N06055P0
N06056P0
N06057P0
N06058P0
N06059P0
N06071P0
N06072P0
N06073P0
N06074P0
N06075P0
N06076P0
N06077P0
N06078P0
N06079P0
N06080P0
N06081P0
N06082P0
N06083P0
N06084P0
N06085P0
N06086P0
N06087P0
N06088P0
N06089P0
%

(V3  FANUC 18i-MB)
%
N00020P5
N00100P00100000
N00101P00000001
N00102P0
N00103P12
N00111P00000001
N00112P0
N00113P12
N00121P00000001
N00122P0
N00123P11
N03201P01000000
N03202P00010000
N03203P00000000
N03204P00000000
N03401P00000000
N03402P00000000
N03403P00000000
N03404P00000100
N03410P10
N03411P0
N03412P0
N03413P0
N06000P00000000
N06001P00000000
N06003P00000000
N06030P0
N06050P0
N06051P0
N06052P0
N06053P0
N06054P0
N06055P0
N06056P0
N06057P0
N06058P0
N06059P0
N06071P61
N06072P0
N06073P0
N06074P0
N06075P0
N06076P0
N06077P0
N06078P0
N06079P0
N06080P0
N06081P0
N06082P0
N06083P0
N06084P0
N06085P0
N06086P0
N06087P0
N06088P0
N06089P0
%

(H1  FANUC 16i-MB)
%
N00020P2
N00100P00100000
N00101P00000001
N00102P0
N00103P11
N00111P00000001
N00112P0
N00113P11
N00121P00000000
N00122P0
N00123P12
N03201P01000100
N03202P00010000
N03203P00000000
N03204P00000000
N03401P00000000
N03402P00000000
N03403P00000000
N03404P00000100
N03410P10
N03411P0
N03412P0
N03413P0
N06000P00000000
N06001P00000000
N06003P00000000
N06030P0
N06050P0
N06051P0
N06052P0
N06053P0
N06054P0
N06055P0
N06056P0
N06057P0
N06058P0
N06059P0
N06071P0
N06072P0
N06073P0
N06074P0
N06075P0
N06076P0
N06077P0
N06078P0
N06079P0
N06080P0
N06081P0
N06082P0
N06083P0
N06084P0
N06085P0
N06086P0
N06087P0
N06088P0
N06089P0
%

(L1  FANUC 18i-TB)
%
N00020P0
N00100P00100000
N00101P00000001
N00102P0
N00103P11
N00111P00000001
N00112P0
N00113P11
N00121P00000001
N00122P0
N00123P11
N03201P01000000
N03202P00010000
N03203P00000000
N03204P00000000
N03401P00000000
N03402P00000000
N03403P00000000
N03404P00000100
N03410P0
N03411P0
N03412P0
N03413P0
N06000P00000000
N06001P00000000
N06003P00000000
N06030P0
N06050P0
N06051P0
N06052P0
N06053P0
N06054P0
N06055P0
N06056P0
N06057P0
N06058P0
N06059P0
N06071P0
N06072P0
N06073P0
N06074P0
N06075P0
N06076P0
N06077P0
N06078P0
N06079P0
N06080P0
N06081P0
N06082P0
N06083P0
N06084P0
N06085P0
N06086P0
N06087P0
N06088P0
N06089P0
%
```

## dnc\_ports.ini

[Open the file](inputs/dnc_ports.ini) · INI file, 1 KB

```
; DNC01 port profiles      last saved 2026-03-06  T.Ortega
; SWITCH-1 is a code-activated RS-232 switch, 4 ports on one COM line.

[SWITCH-1]
com=COM3
ports=A,B,C,D
lines_active=1

[V1]
via=SWITCH-1
port=A
baud=19200
frame=7,E,2
flow=XON/XOFF
eob=LF
cable=62 ft shielded, 25-pin at control

[V2]
via=SWITCH-1
port=B
baud=4800
frame=7,E,2
flow=XON/XOFF
eob=LF
cable=118 ft shielded, 25-pin at control

[H1]
via=SWITCH-1
port=C
baud=9600
frame=7,E,2
flow=XON/XOFF
eob=LF
cable=44 ft shielded, 25-pin at control

[L1]
via=SWITCH-1
port=D
baud=9600
frame=7,E,2
flow=XON/XOFF
eob=LF
cable=71 ft shielded, 25-pin at control

[V3]
via=ETHERNET
type=FTP
host=10.20.4.33
folder=/DATASV
note=CNC memory loads are read in at the control from the data server

[G1]
via=ETHERNET
type=SHARE
path=\\DNC01\HAAS_G1
note=copied to control memory from the LIST PROG page
```

## machine\_sheet.pdf

[Open the file](inputs/machine_sheet.pdf) · PDF, 3 KB

```
Islais Creek Metalcraft   CNC machine sheet
2200 block Jerrold Avenue, San Francisco   rev 14, Jan 2026
V1
V2
V3
Machine
Vertical, 16-pallet pool
Vertical, long bed
Vertical, 32-pallet pool
Travel X Y Z (in)
30 x 18 x 20
50 x 20 x 22
30 x 18 x 20
Control
Fanuc 0i-MC
Fanuc 18-MC
Fanuc 18i-MB
Part program memory
256 KB
128 KB
512 KB
Programs, max
400
125
400
Program link
RS-232, switch port A
RS-232, switch port B
Ethernet to data server card,
plus part program memory
Options
Custom macro B, AI contour
control, rigid tap, helical,
probe
Custom macro B, rigid tap,
helical
Custom macro B, AI contour
control, rigid tap, helical,
probe, data server
Spindle
12,000 rpm
12,000 rpm
15,000 rpm
Positions in changer
30
24
40
H1
L1
G1
Machine
Horizontal, B axis, 12-pallet
pool
Two-axis lathe, 10 in chuck
Vertical, vac plate
Travel X Y Z (in)
28 x 25 x 25
X 10, Z 24
64 x 32 x 30
Control
Fanuc 16i-MB
Fanuc 18i-TB
Haas
Part program memory
512 KB
128 KB
1 MB
Programs, max
400
200
500
Program link
RS-232, switch port C
RS-232, switch port D
Ethernet share
Options
Custom macro B, rigid tap,
helical, probe
Custom macro B, rigid tap
Macros, rigid tap
Spindle
12,000 rpm
3,500 rpm
8,100 rpm
Positions in changer
60
12 turret
24
Memory in KB as ordered. 1 KB is 1,024 characters.
```

## program\_archive\_index.csv

[Open the file](inputs/program_archive_index.csv) · CSV table, 21 KB

| control | o\_number | description | archive\_chars | archive\_date | work\_order | customer | wo\_status | next\_run | calls\_m98\_g65 |
|---|---|---|---|---|---|---|---|---|---|
| V1 | O5044 | HINGE LEAF OP10 | 5214 | 2026-01-14 | 26-0031 | Presidio Gateworks | CLOSED |   |   |
| V1 | O5045 | HINGE LEAF OP20 | 3377 | 2026-01-14 | 26-0031 | Presidio Gateworks | CLOSED |   |   |
| V1 | O5061 | FINIAL BASE | 8842 | 2026-01-28 | 26-0077 | Vallejo Street Stairworks | CLOSED |   |   |
| V1 | O5077 | SIGN LETTER BLANK S | 2951 | 2026-02-09 | 26-0104 | Third Street Signal Co | CLOSED |   |   |
| V1 | O5078 | SIGN LETTER BLANK L | 4108 | 2026-02-09 | 26-0104 | Third Street Signal Co | CLOSED |   |   |
| V1 | O5090 | PLAQUE BORDER | 6270 | 2026-02-20 | 26-0140 | Larkin Hotel Group | CLOSED |   |   |
| V1 | O5120 | NEWEL CAP CONTOUR | 43902 | 2026-03-02 | 26-0488 | Vallejo Street Stairworks | REPEAT | 2026-06-15 | 5121 |
| V1 | O5121 | NEWEL CAP DRILL | 2906 | 2026-03-02 | 26-0488 | Vallejo Street Stairworks | REPEAT | 2026-06-15 |   |
| V1 | O5190 | HINGE BORE CYCLE | 4618 | 2025-11-06 | 25-1139 | Presidio Gateworks | CLOSED |   |   |
| V1 | O5201 | KICKPLATE SLOT | 4720 | 2026-03-19 | 26-0233 | Larkin Hotel Group | REPEAT | 2026-06-04 |   |
| V1 | O5202 | KICKPLATE DRILL | 3105 | 2026-03-19 | 26-0233 | Larkin Hotel Group | REPEAT | 2026-06-04 |   |
| V1 | O5230 | GATE STILE OP10 | 20864 | 2026-04-30 | 26-0502 | Presidio Gateworks | OPEN | 2026-05-26 | 5231 5190 |
| V1 | O5231 | GATE STILE OP20 | 8127 | 2026-04-30 | 26-0502 | Presidio Gateworks | OPEN | 2026-05-26 |   |
| V1 | O5305 | PORTAL SCREEN FRAME OP10 | 24483 | 2026-05-19 | 26-0505 | Potrero Hill Library Fdn | OPEN | 2026-05-27 | 5306 |
| V1 | O5306 | PORTAL SCREEN FRAME OP20 | 15192 | 2026-05-19 | 26-0505 | Potrero Hill Library Fdn | OPEN | 2026-05-27 |   |
| V1 | O5312 | BAR RAIL ELBOW TOP | 30877 | 2026-05-20 | 26-0509 | Larkin Hotel Group | OPEN | 2026-05-28 | 5314 |
| V1 | O5313 | BAR RAIL ELBOW BTM | 21540 | 2026-05-20 | 26-0509 | Larkin Hotel Group | OPEN | 2026-05-28 | 5314 |
| V1 | O5314 | BAR RAIL BOLT PTN | 1066 | 2026-05-20 | 26-0509 | Larkin Hotel Group | OPEN | 2026-05-28 |   |
| V1 | O7390 | SPINDLE WARM | 151 | 2026-02-17 | 26-0219 | Halyard Kinetics | CLOSED |   |   |
| V1 | O9001 | PALLET CLAMP CONFIRM | 612 | 2025-02-11 |   | ICM shop | MACRO |   |   |
| V1 | O9010 | TOOL BREAK CHK - ALL V1 JOBS | 2214 | 2025-02-11 |   | ICM shop | MACRO |   |   |
| V1 | O9011 | WORK PROBE BORE | 2986 | 2025-02-11 |   | ICM shop | MACRO |   |   |
| V1 | O9012 | WORK PROBE WEB | 2871 | 2025-02-11 |   | ICM shop | MACRO |   |   |
| V1 | O9023 | TOOL SETTER CAL | 3302 | 2025-02-11 |   | ICM shop | MACRO |   |   |
| V2 | O3012 | MAST STEP OP10 | 1904 | 2025-10-09 | 25-1088 | Bayview Boat Hardware | CLOSED |   |   |
| V2 | O3013 | MAST STEP OP20 | 1216 | 2025-10-09 | 25-1088 | Bayview Boat Hardware | CLOSED |   |   |
| V2 | O3016 | HASP PLATE OP10 | 1624 | 2026-01-09 | 26-0171 | Vallejo Street Stairworks | REPEAT | 2026-07-27 |   |
| V2 | O3017 | HASP PLATE OP20 | 596 | 2026-01-09 | 26-0171 | Vallejo Street Stairworks | REPEAT | 2026-07-27 |   |
| V2 | O3019 | HASP PLATE DRILL | 389 | 2026-01-09 | 26-0171 | Vallejo Street Stairworks | REPEAT | 2026-07-27 |   |
| V2 | O3020 | STANCHION OP10 | 820 | 2026-01-19 | 26-0173 | Bayview Boat Hardware | REPEAT | 2026-06-29 |   |
| V2 | O3022 | STANCHION OP20 | 839 | 2026-01-19 | 26-0173 | Bayview Boat Hardware | REPEAT | 2026-06-29 |   |
| V2 | O3025 | LIGHT ARM OP10 | 1457 | 2026-01-20 | 26-0176 | Presidio Gateworks | REPEAT | 2026-07-08 |   |
| V2 | O3027 | LIGHT ARM OP20 | 1544 | 2026-01-20 | 26-0176 | Presidio Gateworks | REPEAT | 2026-07-08 |   |
| V2 | O3028 | HASP PLATE OP10 | 1329 | 2026-01-22 | 26-0178 | Presidio Gateworks | REPEAT | 2026-07-14 |   |
| V2 | O3030 | HASP PLATE OP20 | 363 | 2026-01-22 | 26-0178 | Presidio Gateworks | REPEAT | 2026-07-14 |   |
| V2 | O3031 | HASP PLATE DRILL | 1159 | 2026-01-22 | 26-0178 | Presidio Gateworks | REPEAT | 2026-07-14 |   |
| V2 | O3032 | CLEAT OP10 | 1265 | 2026-01-13 | 26-0181 | Bayview Boat Hardware | REPEAT | 2026-07-14 |   |
| V2 | O3033 | CLEAT OP20 | 562 | 2026-01-13 | 26-0181 | Bayview Boat Hardware | REPEAT | 2026-07-14 |   |
| V2 | O3034 | ESCUTCHEON OP10 | 659 | 2026-01-26 | 26-0186 | Third Street Signal Co | REPEAT | 2026-07-03 |   |
| V2 | O3038 | DOOR PULL OP10 | 1458 | 2026-01-26 | 26-0189 | Vallejo Street Stairworks | REPEAT | 2026-07-24 | 3301 |
| V2 | O3042 | DOOR PULL OP20 | 1042 | 2026-01-26 | 26-0189 | Vallejo Street Stairworks | REPEAT | 2026-07-24 |   |
| V2 | O3046 | CHOCK OP10 | 762 | 2026-01-22 | 26-0192 | Cortland Lighting | REPEAT | 2026-06-22 |   |
| V2 | O3047 | CHOCK OP20 | 1176 | 2026-01-22 | 26-0192 | Cortland Lighting | REPEAT | 2026-06-22 |   |
| V2 | O3049 | CHOCK DRILL | 344 | 2026-01-22 | 26-0192 | Cortland Lighting | REPEAT | 2026-06-22 |   |
| V2 | O3052 | SCREEN RAIL OP10 | 1245 | 2026-01-23 | 26-0197 | Cortland Lighting | REPEAT | 2026-07-02 | 3301 |
| V2 | O3054 | SCREEN RAIL OP20 | 860 | 2026-01-23 | 26-0197 | Cortland Lighting | REPEAT | 2026-07-02 |   |
| V2 | O3055 | DAVIT PLATE | 2588 | 2025-11-18 | 25-1151 | Bayview Boat Hardware | CLOSED |   |   |
| V2 | O3056 | SCREEN RAIL DRILL | 1330 | 2026-01-23 | 26-0197 | Cortland Lighting | REPEAT | 2026-07-02 |   |
| V2 | O3060 | MULLION CAP OP10 | 1344 | 2026-01-19 | 26-0198 | Bayview Boat Hardware | REPEAT | 2026-07-30 |   |
| V2 | O3061 | MULLION CAP OP20 | 539 | 2026-01-19 | 26-0198 | Bayview Boat Hardware | REPEAT | 2026-07-30 |   |
| V2 | O3064 | MULLION CAP DRILL | 944 | 2026-01-19 | 26-0198 | Bayview Boat Hardware | REPEAT | 2026-07-30 |   |
| V2 | O3068 | RAIL BRKT OP10 | 1390 | 2026-01-22 | 26-0201 | Third Street Signal Co | REPEAT | 2026-06-24 |   |
| V2 | O3070 | MULLION CAP OP10 | 702 | 2026-01-23 | 26-0206 | Third Street Signal Co | OPEN | 2026-05-28 |   |
| V2 | O3074 | MULLION CAP OP20 | 899 | 2026-01-23 | 26-0206 | Third Street Signal Co | OPEN | 2026-05-28 |   |
| V2 | O3075 | HASP PLATE OP10 | 1494 | 2026-02-02 | 26-0208 | Third Street Signal Co | REPEAT | 2026-06-15 | 3301 |
| V2 | O3077 | CANOPY CLIP OP10 | 990 | 2026-01-28 | 26-0213 | Cortland Lighting | REPEAT | 2026-07-17 |   |
| V2 | O3081 | ESCUTCHEON OP10 | 945 | 2026-02-12 | 26-0216 | Vallejo Street Stairworks | OPEN | 2026-06-03 |   |
| V2 | O3082 | ESCUTCHEON OP20 | 617 | 2026-02-12 | 26-0216 | Vallejo Street Stairworks | OPEN | 2026-06-03 |   |
| V2 | O3086 | ESCUTCHEON DRILL | 1029 | 2026-02-12 | 26-0216 | Vallejo Street Stairworks | OPEN | 2026-06-03 |   |

… (195 more rows in the original file)

## setup\_sheets\_26-0511\_to\_0517.pdf

[Open the file](inputs/setup_sheets_26-0511_to_0517.pdf) · PDF, 11 KB

```
--- page 1 of 7 ---
Islais Creek Metalcraft   SETUP SHEET
Work order
26-0511
Customer / part
Halyard Kinetics   HK-2207   Pivot node
Material
C95400 bronze casting
Quantity for 26 May
28
Approved on
V1 or V3
Fixture
PN-07, one per pallet
Setup time
1 h 30
Run time
1 h 45 per piece
Start program
O7310 (calls the finish)
Tool
Description
T1
1.000 BULL .125R CARB INSERT
T2
.2500 BALL 2FL CARB
T4
.5000 EM 4FL CARB
Notes. Sculpted face is the show face. Architect takes it as machined, no hand blending. Finish pass runs at the
programmed F100.
Prepared H. Nguyen 20 May 2026   sheet 1 of 7

--- page 2 of 7 ---
Islais Creek Metalcraft   SETUP SHEET
Work order
26-0512
Customer / part
Halyard Kinetics   HK-2212   Drive plate
Material
A36 plate, 1.25
Quantity for 26 May
14
Approved on
V1 or V3
Fixture
DP-02, one per pallet
Setup time
2 h 00
Run time
3 h 25 per piece
Start program
O7420
Tool
Description
T3
.7500 ROUGHER 5FL
T5
.3750 EM 5FL
T6
.500 X 90 CHAMFER
T8
.4219 DRILL CARB
T9
SPOT 90 DEG
Notes. Watch slug in slot 1 of the first piece.
Prepared H. Nguyen 20 May 2026   sheet 2 of 7

--- page 3 of 7 ---
Islais Creek Metalcraft   SETUP SHEET
Work order
26-0513
Customer / part
Halyard Kinetics   HK-2218   Latch housing
Material
6061-T651
Quantity for 26 May
10
Approved on
V1 or V2
Fixture
Vise VF-12
Setup time
45 min
Run time
24 min per piece, load included
Start program
O7510
Tool
Description
T1
.5000 EM 3FL
T2
.2500 EM 3FL
T7
.1960 DRILL
T8
M6 X 1.0 FORM TAP
T11
.0150 TIP ENGRAVER 60 DEG
Notes. Serial numbers run on from the last lot, #500 holds the last one used. Last HK number engraved here 0412.
Prepared H. Nguyen 20 May 2026   sheet 3 of 7

--- page 4 of 7 ---
Islais Creek Metalcraft   SETUP SHEET
Work order
26-0514
Customer / part
Halyard Kinetics   HK-2224   Trunnion
Material
4140 PH
Quantity for 26 May
40
Approved on
H1
Fixture
Tombstone TB-3, 4 per pallet
Setup time
40 min
Run time
4 h 40 per pallet of 4
Start program
O7610
Tool
Description
T12
2.500 SHELL MILL
T14
.7500 EM 4FL
T15
.5156 DRILL
T16
.500 X 90 CHAMFER
T18
1.2500 BORING HEAD
Notes. 10 pallets. Boss face runout .001.
Prepared H. Nguyen 20 May 2026   sheet 4 of 7

--- page 5 of 7 ---
Islais Creek Metalcraft   SETUP SHEET
Work order
26-0515
Customer / part
Halyard Kinetics   HK-2230   Louver rail
Material
6061-T6 bar, 38.5 long
Quantity for 26 May
3
Approved on
V2
Fixture
LR-01, 6 toe clamps and center support
Setup time
40 min
Run time
2 h 50 per piece, then 15 min to swap bars
Start program
O7720
Tool
Description
T1
.2500 EM 3FL ALUM
T2
.500 X 90 CHAMFER
T3
.2010 DRILL
Notes. Once a bar is started it is finished. Stopping in a louver leaves a step that shows.
Prepared H. Nguyen 20 May 2026   sheet 5 of 7

--- page 6 of 7 ---
Islais Creek Metalcraft   SETUP SHEET
Work order
26-0516
Customer / part
Halyard Kinetics   HK-2235   Thrust bushing
Material
C93200 bronze, 3.0 bar
Quantity for 26 May
30
Approved on
L1
Fixture
Soft jaws 3.0
Setup time
45 min
Run time
8 min per piece, load included
Start program
O7710
Tool
Description
T1
CNMG 432 ROUGH OD
T2
DNMG 431 FINISH OD
T4
1.1250 DRILL
T5
1.000 BORING BAR
T7
.125 GROOVE ID
Notes. Bore to size, gauge every fifth.
Prepared H. Nguyen 20 May 2026   sheet 6 of 7

--- page 7 of 7 ---
Islais Creek Metalcraft   SETUP SHEET
Work order
26-0517
Customer / part
Halyard Kinetics   HK-2241   Fascia clip
Material
316 SS sheet, .125
Quantity for 26 May
120
Approved on
G1
Fixture
Vac plate, 40 per sheet
Setup time
30 min
Run time
55 min per sheet
Start program
O17010
Tool
Description
T1
.3750 EM 3FL
T3
.1770 DRILL
Notes. 3 sheets.
Prepared H. Nguyen 20 May 2026   sheet 7 of 7
```

## weekend\_board.xlsx

[Open the file](inputs/weekend_board.xlsx) · Excel workbook, 7 KB

**Sheet: Controls**

| ICM weekend board - Fri 22 May to Tue 26 May 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Control | On it now | Control free from | After that | Operator needed while cutting? | Remarks |
| V1 | 26-0509 bar rail, first article only | 2026-05-22 14:30 | HK weekend work. 26-0502 gate stile starts Tue 26 May 07:00, then 26-0505 Wed, 26-0509 Thu | No, pallet pool | Both days of the weekend open |
| V2 | 26-0189 door pull | 2026-05-22 15:00 | HK weekend work. Next ICM job Wed 27 May | Yes | No pallet changer |
| V3 | Empty, cleaned out Thu | 2026-05-22 14:00 | HK weekend work. Next ICM job Wed 27 May | No, pallet pool | Will take a program in background while cutting |
| H1 | 26-0498 gate operator body, running to Sat | 2026-05-23 09:05 | HK weekend work. 26-0498 second release 8 Jun | No, 12-pallet pool | Last 0498 pallet comes off Sat about 09:05. Will take a program in background while cutting |
| L1 | Empty | 2026-05-22 14:00 | HK weekend work. Next ICM job Mon 1 Jun | Yes | No bar feeder |
| G1 | Empty | 2026-05-22 14:00 | HK weekend work | Yes | Vac plate is on |
| Second shift will not be on L1 or G1 Friday. |   |   |   |   |   |
| Sun 24 and Mon 25 May (Memorial Day): building locked, nobody in. Pallet machines run on. |   |   |   |   |   |

**Sheet: Roster**

| Who is in |   |   |   |   |
|---|---|---|---|---|
| Person | Role | In from | Out at | Covers |
| Tamika Ortega | DNC desk | 2026-05-22 06:00 | 2026-05-22 15:30 | Server, all controls. Back Tue 26 May 06:00 |
| Harold Nguyen | Shop supervisor | 2026-05-22 06:00 | 2026-05-22 15:30 | Floor |
| Theresa Knight | Second shift lead | 2026-05-22 15:30 | 2026-05-22 23:30 | V2 |
| Sara Hughes | Second shift operator | 2026-05-22 15:30 | 2026-05-22 23:30 | V1, V3 |
| Cheyenne Harris | Saturday operator | 2026-05-23 07:00 | 2026-05-23 15:30 | V2. Can call a set down from the server |
| Harold Nguyen | Shop supervisor | 2026-05-23 08:30 | 2026-05-23 12:30 | H1 changeover only. Can call a set down from the server |
| Monique Johnson | Saturday operator | 2026-05-23 07:00 | 2026-05-23 15:30 | L1, G1 |
| Willie Richardson | Controls maintenance |   |   | On leave, back Wed 27 May 06:00 |
