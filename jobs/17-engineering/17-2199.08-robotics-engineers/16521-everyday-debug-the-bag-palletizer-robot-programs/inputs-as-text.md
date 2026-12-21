# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CALCPLC.LS

[Open the file](inputs/CALCPLC.LS) · LS file, 2 KB

```
/PROG  CALCPLC
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "PLACE POS CALC";
PROG_SIZE	= 1427;
CREATE		= DATE 14-03-19  TIME 13:05:18;
MODIFIED	= DATE 26-07-08  TIME 15:12:54;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 41;
MEMORY_SIZE	= 1837;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/APPL
/MN
   1:  !PLACE POSITION FROM BAG COUNT ;
   2:  !R11 = BAGS ALREADY ON PALLET ;
   3:  R[8:LAYER]=R[11:CUR CNT] DIV 5 ;
   4:  R[9:SLOT]=R[11:CUR CNT] MOD R[2:BAGS PER LYR] ;
   5:  R[9:SLOT]=R[9:SLOT]+1 ;
   6:  R[10:FLIP LYR]=R[8:LAYER] MOD 2 ;
   7:   ;
   8:  !SLOT TABLE 50LB=PR11-15 ;
   9:  !           25LB=PR21-28 ;
  10:  R[33:TBL INDEX]=R[16:SLOT TBL BASE]+R[9:SLOT] ;
  11:  PR[5:PLACE]=PR[R[33:TBL INDEX]] ;
  12:  R[37:LEAD IN]=75 ;
  13:  IF R[10:FLIP LYR]=0,JMP LBL[10] ;
  14:   ;
  15:  !EVERY 2ND LYR SPUN 180 ;
  16:  !ABOUT CENTER OF PALLET ;
  17:  PR[5,1:PLACE]=R[14:PAL X MM]-PR[5,1:PLACE] ;
  18:  PR[5,2:PLACE]=R[15:PAL Y MM]-PR[5,2:PLACE] ;
  19:  R[35:ROT]=PR[5,6:PLACE] ;
  20:  R[35:ROT]=R[35:ROT]+180 ;
  21:  IF R[35:ROT]<=180,JMP LBL[5] ;
  22:  R[35:ROT]=R[35:ROT]-360 ;
  23:  LBL[5] ;
  24:  PR[5,6:PLACE]=R[35:ROT] ;
  25:  R[37:LEAD IN]=(-75) ;
  26:   ;
  27:  LBL[10] ;
  28:  !HEIGHT ;
  29:  R[34:LAYER Z]=R[8:LAYER]*R[4:BAG HT MM] ;
  30:  PR[5,3:PLACE]=R[34:LAYER Z]+R[12:DROP HT] ;
  31:   ;
  32:  !COME IN AWAY FROM BAGS ;
  33:  !ALREADY DOWN, LEAVE STRAIGHT UP ;
  34:  PR[6:APPROACH]=PR[5:PLACE] ;
  35:  PR[6,1:APPROACH]=PR[5,1:PLACE]+R[37:LEAD IN] ;
  36:  PR[6,2:APPROACH]=PR[5,2:PLACE]+R[37:LEAD IN] ;
  37:  PR[6,3:APPROACH]=PR[5,3:PLACE]+250 ;
  38:  PR[7:OVER PAL]=PR[6:APPROACH] ;
  39:  PR[7,3:OVER PAL]=R[17:TRAVEL Z] ;
  40:  PR[8:RETREAT]=PR[5:PLACE] ;
  41:  PR[8,3:RETREAT]=PR[5,3:PLACE]+300 ;
/POS
/END
```

## Cell sheet YBS-1147 rev C.pdf

[Open the file](inputs/Cell%20sheet%20YBS-1147%20rev%20C.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
YELLOWSTONE BAG & SCALE, LLC
Billings, Montana
CELL SHEET  YBS-1147   Rev C   7/6/26
Musselshell Pulse & Seed, Roundup MT - bag palletizer
Page 1 of 3
1. Equipment
Item
Detail
Robot
FANUC R-2000iB/165F, used, installed 3/2014. R-30iA controller, HandlingTool V7.50, ASCII program load enabled
Gripper
YBS fork-style bag gripper, double solenoid. Forks drop through the infeed rollers and close under the bag. TCP (UT1) is
at bag center, level with the bottom of the bag. Tool +X points to the sewn end.
Pallets
GMA 48 x 40 in (1219 x 1016 mm). Pallet A existing. Pallet B added July 2026.
Rev history
A 3/2014 first issue (50 lb, pallet A). B 8/2019 light curtain A. C 7/6/26 adds pallet B and 25 lb bag (D. Esposito).
2. Frames (mm, deg)
Frame
Use
X
Y
Z
W
P
R
UF1
Infeed pick rollers
1420.0
-203.0
-62.0
0
0
0
UF2
Pallet A, origin at corner, on top deck. X = 48 in side, Y =
40 in side
-600.0
1000.0
-500.0
0
0
0
UF3
Pallet B, same layout
619.0
-1000.0
-500.0
0
0
180.0
3. I/O
Signal
Name
Notes
DI[1]
BAG AT PICK
Photoeye, bag against the end stop on the pick rollers
DI[2] / DI[3]
PAL A PRES / PAL B PRES
Pallet in position
DI[4] / DI[5]
PAL A CLR PB / PAL B CLR PB
Operator presses after setting an empty pallet. Panel relay holds it on
until CLR ACK
DI[6] / DI[7]
ZONE A CLEAR / ZONE B CLEAR
Light curtain made
DI[8]
25LB SELECT
Panel switch. Off = 50 lb, On = 25 lb
DI[9]
END RUN SS
On = finish the bag in hand, go home, stop
DO[1]
INFEED REL
Off-to-on drops the blade stop and lets one bag roll to the pick rollers.
Must go off before it will pass another. Roll time is about 1 second
DO[2] / DO[3]
PAL A FULL LT / PAL B FULL LT
Green stack light at each pallet
DO[5]
PAL REQ BCN
Yellow beacon, robot has no pallet to fill
DO[6] / DO[7]
CLR A ACK / CLR B ACK
Drops the CLR PB relay
RI[1] / RI[2]
GRIP IS OPEN / GRIP IS CLOSED
Cylinder prox switches
RI[3]
BAG IN GRIP
Paddle switch on the forks
RO[1] / RO[2]
GRIP OPEN / GRIP CLOSE
Double solenoid
4. User alarms
No.
Text
UALM[1]
CLEAR PALLETS FIRST
UALM[2]
NO BAG IN GRIP
UALM[3]
BAD RECIPE NUMBER

--- page 2 of 3 ---
YELLOWSTONE BAG & SCALE, LLC
Billings, Montana
CELL SHEET  YBS-1147   Rev C   7/6/26
Musselshell Pulse & Seed, Roundup MT - bag palletizer
Page 2 of 3
5. Recipes
50 lb
25 lb
Bag, filled and flattened (L x W x H)
610 x 406 x 118 mm
508 x 305 x 94 mm
Bags per layer
5
8
Layers
10
12
Bags per pallet
50 (2,500 lb)
96 (2,400 lb)
Slot positions
PR[11] to PR[15]
PR[21] to PR[28]
6. Stack patterns, looking down on the pallet
Numbers are the order the bags go down. Red dashes are the sewn end, always toward the middle of the pallet. Every
second layer is the first pattern spun 180 about the center of the pallet. Same for A and B.
1
2
3
4
5
+X
+Y
50 lb - layers 1, 3, 5, 7, 9
1
2
3
4
5
+X
+Y
50 lb - layers 2, 4, 6, 8, 10
1
2
3
4
5
6
7
8
+X
+Y
25 lb - layers 1, 3, 5, 7, 9, 11
1
2
3
4
5
6
7
8
+X
+Y
25 lb - layers 2, 4, 6, 8, 10, 12

--- page 3 of 3 ---
YELLOWSTONE BAG & SCALE, LLC
Billings, Montana
CELL SHEET  YBS-1147   Rev C   7/6/26
Musselshell Pulse & Seed, Roundup MT - bag palletizer
Page 3 of 3
7. How it runs
1
Cycle start runs PALMAIN from line 1. Robot goes home, reads the bag size switch and loads that recipe.
2
Robot fills one pallet until it has its full count. Then it moves over to the other one if a pallet is there and it has room. If
neither is ready it turns on the yellow beacon and waits.
3
Infeed passes one bag at a time to the pick rollers. The next bag is called after the robot has lifted the last one clear.
4
Robot comes over the pallet on the open side, away from the bags already down, and angles in to the drop point 60 mm
above the layer. It lets go there and leaves straight up.
5
A bag counts toward the pallet once it has been let go on it. Green light comes on at full count.
6
Operator takes the full pallet, sets an empty one and presses that side's CLEAR button. That zeroes the count for that
side only.
8. Stops and changeover
1
After an e-stop or gate stop the operator can resume, or jog up clear of the stack, abort and cycle start from the top.
2
If there is still a bag in the forks at cycle start, the robot skips the pick and puts that bag in the spot it was headed for.
3
Changing bag size: set empty pallets and press CLEAR with the old size still selected, turn END RUN on and let it stop,
then change the switch. Swap the infeed end stop and side guides to the matching pinned set so both bag sizes sit
centered on the same pick point.
9. Programs
Program
Does
PALMAIN
Recipe, pallet choice, bag loop
CALCPLC
Works out the place position from the bag count
PICKBAG
Pick from the infeed rollers
PLACEBAG
Place on pallet A or B
10. Registers
Register
Use
R[1] to R[4], R[13], R[16]
Recipe: number, bags per layer, layers, bag height (mm), bags per pallet, base of slot table
R[5]
Active pallet, 1 = A, 2 = B
R[6], R[7]
Bags on pallet A, bags on pallet B. Kept through power off
R[8] to R[11]
Working values for the bag being placed: layer (0 = bottom), slot, flip, count on the active pallet
R[12], R[17]
Drop height 60 mm. Travel height over pallet 1700 mm
R[14], R[15]
Pallet size 1219, 1016
R[21]
Total bags, for service interval only
R[30] to R[37]
Scratch
PR[1]
Home
PR[5] to PR[8]
Calculated: place, approach, over pallet, retreat
```

## ERRALL.LS

[Open the file](inputs/ERRALL.LS) · LS file, 5 KB

```
ERRALL.LS      Robot Name MPS-PAL1 14-JUL-26 14:52:38

   45" 14-JUL-26 14:31:17 " SRVO-001 Operator panel E-stop                            " " SERVO    " "00110110" "act"
   44" 14-JUL-26 10:10:46 " R E S E T                                                 " "          " "00000000" "   "
   43" 14-JUL-26 10:08:33 " SRVO-004 Fence open                                       " " SERVO    " "00110110" "   "
   42" 14-JUL-26 07:55:51 " SYST-026 System normal power up                           " " WARN     " "00000000" "   "
   41" 13-JUL-26 13:15:20 " R E S E T                                                 " "          " "00000000" "   "
   40" 13-JUL-26 13:12:39 " SRVO-004 Fence open                                       " " SERVO    " "00110110" "   "
   39" 13-JUL-26 09:55:07 " R E S E T                                                 " "          " "00000000" "   "
   38" 13-JUL-26 09:52:30 " INTP-213 CLEAR PALLETS FIRST (PALMAIN, 111) UALM[1]       " " PAUSE.G  " "00000100" "   "
   37" 13-JUL-26 09:46:15 " R E S E T                                                 " "          " "00000000" "   "
   36" 13-JUL-26 09:38:54 " SRVO-001 Operator panel E-stop                            " " SERVO    " "00110110" "   "
   35" 13-JUL-26 09:30:08 " R E S E T                                                 " "          " "00000000" "   "
   34" 13-JUL-26 09:21:26 " SRVO-001 Operator panel E-stop                            " " SERVO    " "00110110" "   "
   33" 13-JUL-26 07:57:44 " SYST-026 System normal power up                           " " WARN     " "00000000" "   "
   32" 10-JUL-26 14:40:50 " R E S E T                                                 " "          " "00000000" "   "
   31" 10-JUL-26 14:37:12 " INTP-213 NO BAG IN GRIP (PICKBAG, 28) UALM[2]             " " PAUSE.G  " "00000100" "   "
   30" 10-JUL-26 13:49:21 " R E S E T                                                 " "          " "00000000" "   "
   29" 10-JUL-26 13:44:05 " SRVO-001 Operator panel E-stop                            " " SERVO    " "00110110" "   "
   28" 10-JUL-26 10:57:13 " R E S E T                                                 " "          " "00000000" "   "
   27" 10-JUL-26 10:51:40 " SRVO-001 Operator panel E-stop                            " " SERVO    " "00110110" "   "
   26" 10-JUL-26 08:26:49 " R E S E T                                                 " "          " "00000000" "   "
   25" 10-JUL-26 08:22:18 " SRVO-001 Operator panel E-stop                            " " SERVO    " "00110110" "   "
   24" 10-JUL-26 07:56:02 " SYST-026 System normal power up                           " " WARN     " "00000000" "   "
   23" 09-JUL-26 15:29:02 " R E S E T                                                 " "          " "00000000" "   "
   22" 09-JUL-26 15:26:33 " INTP-213 NO BAG IN GRIP (PICKBAG, 28) UALM[2]             " " PAUSE.G  " "00000100" "   "
   21" 09-JUL-26 14:05:27 " R E S E T                                                 " "          " "00000000" "   "
   20" 09-JUL-26 14:02:51 " SRVO-004 Fence open                                       " " SERVO    " "00110110" "   "
   19" 09-JUL-26 11:19:45 " R E S E T                                                 " "          " "00000000" "   "
   18" 09-JUL-26 11:16:08 " INTP-213 NO BAG IN GRIP (PICKBAG, 28) UALM[2]             " " PAUSE.G  " "00000100" "   "
   17" 09-JUL-26 09:10:12 " R E S E T                                                 " "          " "00000000" "   "
   16" 09-JUL-26 09:07:55 " SRVO-004 Fence open                                       " " SERVO    " "00110110" "   "
   15" 09-JUL-26 08:33:40 " R E S E T                                                 " "          " "00000000" "   "
   14" 09-JUL-26 08:31:14 " SRVO-004 Fence open                                       " " SERVO    " "00110110" "   "
   13" 09-JUL-26 07:54:36 " SYST-026 System normal power up                           " " WARN     " "00000000" "   "
   12" 08-JUL-26 16:49:30 " R E S E T                                                 " "          " "00000000" "   "
   11" 08-JUL-26 16:48:37 " SRVO-002 Teach pendant E-stop                             " " SERVO    " "00110110" "   "
   10" 08-JUL-26 14:18:25 " R E S E T                                                 " "          " "00000000" "   "
    9" 08-JUL-26 14:18:03 " SRVO-003 Deadman switch released                          " " SERVO    " "00110110" "   "
    8" 08-JUL-26 11:06:20 " R E S E T                                                 " "          " "00000000" "   "
    7" 08-JUL-26 11:05:52 " SRVO-003 Deadman switch released                          " " SERVO    " "00110110" "   "
    6" 07-JUL-26 14:40:33 " R E S E T                                                 " "          " "00000000" "   "
    5" 07-JUL-26 14:40:09 " SRVO-003 Deadman switch released                          " " SERVO    " "00110110" "   "
    4" 07-JUL-26 07:55:20 " SYST-026 System normal power up                           " " WARN     " "00000000" "   "
    3" 06-JUL-26 13:25:31 " R E S E T                                                 " "          " "00000000" "   "
    2" 06-JUL-26 13:22:47 " SRVO-004 Fence open                                       " " SERVO    " "00110110" "   "
    1" 06-JUL-26 07:58:10 " SYST-026 System normal power up                           " " WARN     " "00000000" "   "
```

## PALMAIN.LS

[Open the file](inputs/PALMAIN.LS) · LS file, 4 KB

```
/PROG  PALMAIN
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "PALLETIZE MAIN";
PROG_SIZE	= 2782;
CREATE		= DATE 14-03-19  TIME 10:22:40;
MODIFIED	= DATE 26-07-08  TIME 16:41:12;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 118;
MEMORY_SIZE	= 3192;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/APPL
/MN
   1:  !PALLETIZER MAIN ;
   2:  !RCP 1=50LB 5/LYR   2=25LB 8/LYR ;
   3:  !PAL B + 25LB ADDED 7/8/26 DE ;
   4:  UTOOL_NUM=1 ;
   5:  UFRAME_NUM=1 ;
   6:  PAYLOAD[1] ;
   7:  DO[5:PAL REQ BCN]=OFF ;
   8:J PR[1:HOME] 25% FINE    ;
   9:   ;
  10:  !READ RECIPE SWITCH ;
  11:  R[30:NEW RCP]=1 ;
  12:  IF DI[8:25LB SELECT]=OFF,JMP LBL[4] ;
  13:  R[30:NEW RCP]=2 ;
  14:  LBL[4] ;
  15:  IF R[30:NEW RCP]=R[1:RCP NUM],JMP LBL[5] ;
  16:  R[31:BAGS ON FLOOR]=R[6:CNT PAL A]+R[7:CNT PAL B] ;
  17:  IF R[31:BAGS ON FLOOR]>0,JMP LBL[90] ;
  18:  LBL[5] ;
  19:  R[1:RCP NUM]=R[30:NEW RCP] ;
  20:  SELECT R[1:RCP NUM]=1,JMP LBL[11] ;
  21:         =2,JMP LBL[12] ;
  22:         ELSE,JMP LBL[91] ;
  23:   ;
  24:  LBL[11:50LB] ;
  25:  R[2:BAGS PER LYR]=5 ;
  26:  R[3:LYRS PER PAL]=10 ;
  27:  R[4:BAG HT MM]=118 ;
  28:  R[16:SLOT TBL BASE]=10 ;
  29:  JMP LBL[13] ;
  30:   ;
  31:  LBL[12:25LB] ;
  32:  R[2:BAGS PER LYR]=8 ;
  33:  R[3:LYRS PER PAL]=12 ;
  34:  R[16:SLOT TBL BASE]=20 ;
  35:  LBL[13] ;
  36:  R[13:BAGS PER PAL]=R[2:BAGS PER LYR]*R[3:LYRS PER PAL] ;
  37:   ;
  38:  LBL[100:NEXT BAG] ;
  39:  !PALLET CLEAR BUTTONS ;
  40:  IF DI[4:PAL A CLR PB]=OFF,JMP LBL[101] ;
  41:  IF DI[2:PAL A PRES]=OFF,JMP LBL[101] ;
  42:  R[6:CNT PAL A]=0 ;
  43:  DO[2:PAL A FULL LT]=OFF ;
  44:  DO[6:CLR A ACK]=PULSE,0.5sec ;
  45:  LBL[101] ;
  46:  IF DI[5:PAL B CLR PB]=OFF,JMP LBL[102] ;
  47:  IF DI[3:PAL B PRES]=OFF,JMP LBL[102] ;
  48:  R[7:CNT PAL B]=0 ;
  49:  DO[3:PAL B FULL LT]=OFF ;
  50:  DO[7:CLR B ACK]=PULSE,0.5sec ;
  51:  LBL[102] ;
  52:  IF DI[9:END RUN SS]=ON,JMP LBL[900] ;
  53:   ;
  54:  !STAY ON ACTIVE PAL TIL FULL ;
  55:  !THEN TRY THE OTHER ONE ;
  56:  R[32:PAL TRIES]=0 ;
  57:  IF R[5:ACTIVE PAL]=2,JMP LBL[120] ;
  58:  LBL[110:TRY A] ;
  59:  R[32:PAL TRIES]=R[32:PAL TRIES]+1 ;
  60:  IF R[32:PAL TRIES]>2,JMP LBL[140] ;
  61:  IF R[6:CNT PAL A]>=R[13:BAGS PER PAL],JMP LBL[120] ;
  62:  IF DI[2:PAL A PRES]=OFF,JMP LBL[120] ;
  63:  R[5:ACTIVE PAL]=1 ;
  64:  R[11:CUR CNT]=R[6:CNT PAL A] ;
  65:  JMP LBL[130] ;
  66:  LBL[120:TRY B] ;
  67:  R[32:PAL TRIES]=R[32:PAL TRIES]+1 ;
  68:  IF R[32:PAL TRIES]>2,JMP LBL[140] ;
  69:  IF R[6:CNT PAL A]>=R[13:BAGS PER PAL],JMP LBL[110] ;
  70:  IF DI[3:PAL B PRES]=OFF,JMP LBL[110] ;
  71:  R[5:ACTIVE PAL]=2 ;
  72:  R[11:CUR CNT]=R[7:CNT PAL B] ;
  73:  JMP LBL[130] ;
  74:   ;
  75:  LBL[140:NO PALLET] ;
  76:  DO[5:PAL REQ BCN]=ON ;
  77:  WAIT    .50(sec) ;
  78:  JMP LBL[100] ;
  79:   ;
  80:  LBL[130:RUN A BAG] ;
  81:  DO[5:PAL REQ BCN]=OFF ;
  82:  CALL CALCPLC ;
  83:  !BAG STILL IN GRIP ON RESTART ;
  84:  IF RI[3:BAG IN GRIP]=ON,JMP LBL[135] ;
  85:  IF DI[1:BAG AT PICK]=ON,JMP LBL[132] ;
  86:  DO[1:INFEED REL]=ON ;
  87:  WAIT    .10(sec) ;
  88:  JMP LBL[100] ;
  89:  LBL[132] ;
  90:  CALL PICKBAG ;
  91:  IF RI[3:BAG IN GRIP]=OFF,JMP LBL[100] ;
  92:  LBL[135] ;
  93:  IF R[5:ACTIVE PAL]=2,JMP LBL[136] ;
  94:  R[6:CNT PAL A]=R[6:CNT PAL A]+1 ;
  95:  JMP LBL[137] ;
  96:  LBL[136] ;
  97:  R[7:CNT PAL B]=R[7:CNT PAL B]+1 ;
  98:  LBL[137] ;
  99:  CALL PLACEBAG ;
 100:  R[21:TOTAL BAGS]=R[21:TOTAL BAGS]+1 ;
 101:   ;
 102:  !FULL LIGHTS ;
 103:  IF R[6:CNT PAL A]<R[13:BAGS PER PAL],JMP LBL[138] ;
 104:  DO[2:PAL A FULL LT]=ON ;
 105:  LBL[138] ;
 106:  IF R[7:CNT PAL B]<R[13:BAGS PER PAL],JMP LBL[100] ;
 107:  DO[3:PAL B FULL LT]=ON ;
 108:  JMP LBL[100] ;
 109:   ;
 110:  LBL[90:CHANGEOVER] ;
 111:  UALM[1] ;
 112:  ABORT ;
 113:  LBL[91:BAD RECIPE] ;
 114:  UALM[3] ;
 115:  ABORT ;
 116:   ;
 117:  LBL[900:END RUN] ;
 118:J PR[1:HOME] 25% FINE    ;
/POS
/END
```

## PICKBAG.LS

[Open the file](inputs/PICKBAG.LS) · LS file, 2 KB

```
/PROG  PICKBAG
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "PICK FROM INFEED";
PROG_SIZE	= 902;
CREATE		= DATE 14-03-20  TIME 08:47:02;
MODIFIED	= DATE 26-07-08  TIME 16:18:36;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 28;
MEMORY_SIZE	= 1312;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/APPL
/MN
   1:  !PICK BAG FROM INFEED ROLLERS ;
   2:  UTOOL_NUM=1 ;
   3:  UFRAME_NUM=1 ;
   4:  DO[1:INFEED REL]=OFF ;
   5:  RO[2:GRIP CLOSE]=OFF ;
   6:  RO[1:GRIP OPEN]=ON ;
   7:J P[1:OVER PICK] 100% CNT60    ;
   8:  WAIT RI[1:GRIP IS OPEN]=ON ;
   9:  WAIT    .30(sec) ;
  10:   ;
  11:L P[2:PICK] 900mm/sec FINE    ;
  12:  RO[1:GRIP OPEN]=OFF ;
  13:  RO[2:GRIP CLOSE]=ON ;
  14:  DO[1:INFEED REL]=ON ;
  15:  WAIT RI[2:GRIP IS CLOSED]=ON ;
  16:  $WAITTMOUT=200 ;
  17:  WAIT RI[3:BAG IN GRIP]=ON TIMEOUT,LBL[50] ;
  18:   ;
  19:L P[3:LIFT] 1200mm/sec CNT50    ;
  20:J P[4:SWING CLEAR] 100% CNT100    ;
  21:  END ;
  22:   ;
  23:  LBL[50:NO BAG] ;
  24:  RO[2:GRIP CLOSE]=OFF ;
  25:  RO[1:GRIP OPEN]=ON ;
  26:  WAIT RI[1:GRIP IS OPEN]=ON ;
  27:L P[1:OVER PICK] 500mm/sec FINE    ;
  28:  UALM[2] ;
/POS
P[1:"OVER PICK"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  305.000  mm,	Y =  203.000  mm,	Z =  420.000  mm,
	W =  180.000 deg,	P =    0.000 deg,	R =    0.000 deg
};
P[2:"PICK"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  304.600  mm,	Y =  203.200  mm,	Z =   -1.800  mm,
	W =  180.000 deg,	P =    0.000 deg,	R =    0.120 deg
};
P[3:"LIFT"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  304.600  mm,	Y =  203.200  mm,	Z =  520.000  mm,
	W =  180.000 deg,	P =    0.000 deg,	R =    0.120 deg
};
P[4:"SWING CLEAR"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  118.400  mm,	Y =  203.200  mm,	Z = 1140.000  mm,
	W =  180.000 deg,	P =    0.000 deg,	R =    0.120 deg
};
/END
```

## PLACEBAG.LS

[Open the file](inputs/PLACEBAG.LS) · LS file, 1 KB

```
/PROG  PLACEBAG
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "PLACE ON PALLET";
PROG_SIZE	= 827;
CREATE		= DATE 14-03-20  TIME 09:31:26;
MODIFIED	= DATE 26-07-08  TIME 16:29:08;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 22;
MEMORY_SIZE	= 1237;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/APPL
/MN
   1:  !PLACE BAG - PAL A=UF2 PAL B=UF3 ;
   2:  UTOOL_NUM=1 ;
   3:  R[36:PAL UFRAME]=R[5:ACTIVE PAL]+1 ;
   4:  UFRAME_NUM=R[36:PAL UFRAME] ;
   5:   ;
   6:  !LIGHT CURTAIN CLEAR ;
   7:  IF R[5:ACTIVE PAL]=2,JMP LBL[10] ;
   8:  WAIT DI[6:ZONE A CLEAR]=ON ;
   9:  JMP LBL[20] ;
  10:  LBL[10] ;
  11:  WAIT DI[7:ZONE B CLEAR]=ON ;
  12:  LBL[20] ;
  13:   ;
  14:J PR[7:OVER PAL] 100% CNT80    ;
  15:L PR[6:APPROACH] 1800mm/sec CNT40    ;
  16:L PR[5:PLACE] 900mm/sec CNT100    ;
  17:  RO[2:GRIP CLOSE]=OFF ;
  18:  RO[1:GRIP OPEN]=ON ;
  19:  WAIT RI[1:GRIP IS OPEN]=ON ;
  20:   ;
  21:L PR[8:RETREAT] 1800mm/sec CNT60    ;
  22:J PR[7:OVER PAL] 100% CNT100    ;
/POS
/END
```

## Palletizer log July 2026.xlsx

[Open the file](inputs/Palletizer%20log%20July%202026.xlsx) · Excel workbook, 8 KB

**Sheet: July 2026**

| MUSSELSHELL PULSE &amp; SEED - PALLETIZER LOG |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Write down every stop and anything weird. Pallets = full ones off the robot that day, put it on the last line. |   |   |   |   |   |   |
| Date | Time | Bag | Pallet | What happened | Pallets | Who |
| 2026-07-06 | 08:10 | 50 | A | Started on Crimson lentil lot 2641. Running good. |   | TR |
| 2026-07-06 | 13:20 | 50 | A | Opened gate to get a broken bag off the infeed. Seam let go, not the robot. |   | TR |
| 2026-07-06 | 16:30 | 50 | A | Done for the day. | 31 | TR |
| 2026-07-07 | 08:00 | - | - | Dennis here from Yellowstone. Robot down, putting in the B side conveyor + light curtain. | 0 | TR |
| 2026-07-08 | 08:00 | - | - | Dennis still on it. B side and 25 lb setup. Says he got some time out of the cycle too. |   | EO |
| 2026-07-08 | 17:00 | 50 | A | Ran a few bags on A with Dennis watching, looked ok. He left 5:15. | 0 | EO |
| 2026-07-09 | 08:30 | 50 | A | Faster for sure but bags are not landing where they used to. First layer they sit an inch or two toward the corner the robot comes in from and a little cocked. Next layer is off the other way. Went in and squared them up. |   | TR |
| 2026-07-09 | 08:50 | 50 | A | First pallet on A full. Yellow beacon came on and robot just sat there. Empty pallet is sitting on B, light curtain is clear. Took A away, new pallet, hit A clear, it went right back to A. |   | TR |
| 2026-07-09 | 09:05 | 50 | A | Crooked again, one slid half off the corner. Squared up by hand. |   | TR |
| 2026-07-09 | 11:15 | 50 | A | NO BAG IN GRIP. Next bag rolled down and bumped the forks while they were still in the rollers, knocked the bag crooked. |   | TR |
| 2026-07-09 | 14:00 | 50 | A | Opened gate to square up layer 6. |   | EO |
| 2026-07-09 | 15:25 | 50 | A | Next bag hit the forks again. Comes close a lot, mostly the forks get out of the way in time. |   | EO |
| 2026-07-09 | 16:30 | 50 | A | Never used B all day. Beacon every time A filled. | 26 | EO |
| 2026-07-10 | 08:20 | 50 | A | Hit e-stop, sewing thread was hung up on a bag in the forks. Cut it off, jogged up, aborted and restarted from the top. It put that bag one spot over from where it was going and left a hole. Pallet stopped at 50 on the count but only 49 bags on it. |   | TR |
| 2026-07-10 | 10:00 | 50 | B | New pallet on A, hit A clear, then pulled that pallet right back out so it would have to use B. That worked, B is running. |   | TR |
| 2026-07-10 | 10:50 | 50 | B | B FULL light came on at 50 like it should but the robot went and got another bag and was headed for the top of the stack with it. E-stop. |   | TR |
| 2026-07-10 | 13:45 | 50 | B | Tried B again. Same deal, kept going after 50. Pulled B and put a pallet back in A. |   | EO |
| 2026-07-10 | 14:35 | 50 | A | Bumped forks, no bag alarm. |   | EO |
| 2026-07-10 | 16:30 | 50 | A | Changed needle on the sewing head, 20 min. | 22 | EO |
| 2026-07-13 | 09:20 | 25 | A | Empty pallets both sides, cleared both, END RUN, switched to 25. First try on 25s. 5 bags went down fine then #6 came in high, turned around, and set down on top of #3. E-stop. |   | TR |
| 2026-07-13 | 09:40 | 25 | A | Cleaned off, cleared, started over. Exact same thing on #6. |   | TR |
| 2026-07-13 | 09:50 | 50 | A | Flipped switch back to 50, got CLEAR PALLETS FIRST. Right, my fault. Back to 25, cleared A, then back to 50 ok. |   | TR |
| 2026-07-13 | 13:10 | 50 | A | Gate open, squared up bags. |   | EO |
| 2026-07-13 | 16:30 | 50 | A | Hand stacked 40 of the 25s for the Great Falls pickup. | 19 | EO |
| 2026-07-14 | 10:05 | 50 | A | Squared up bags, layer 3. |   | TR |
| 2026-07-14 | 14:30 | 25 | A | Rachel here. Showed her the 25s, #6 went on top of #3 again. E-stop and left it sitting for her to pull the files. | 14 | TR |

## REGS\_071426.TXT

[Open the file](inputs/REGS_071426.TXT) · text, 4 KB

```
[*NUMREG*]$NUMREG  Storage: CMOS  Access: RW  : ARRAY[200] OF Numeric Reg
     [1] = 2  'RCP NUM'
     [2] = 8  'BAGS PER LYR'
     [3] = 12  'LYRS PER PAL'
     [4] = 118  'BAG HT MM'
     [5] = 1  'ACTIVE PAL'
     [6] = 6  'CNT PAL A'
     [7] = 0  'CNT PAL B'
     [8] = 1  'LAYER'
     [9] = 6  'SLOT'
     [10] = 1  'FLIP LYR'
     [11] = 5  'CUR CNT'
     [12] = 60  'DROP HT'
     [13] = 96  'BAGS PER PAL'
     [14] = 1219  'PAL X MM'
     [15] = 1016  'PAL Y MM'
     [16] = 20  'SLOT TBL BASE'
     [17] = 1700  'TRAVEL Z'
     [18] = 0  ''
     [19] = 0  ''
     [20] = 0  ''
     [21] = 412386  'TOTAL BAGS'
     [22] = 0  ''
     [23] = 0  ''
     [24] = 0  ''
     [25] = 0  ''
     [26] = 0  ''
     [27] = 0  ''
     [28] = 0  ''
     [29] = 0  ''
     [30] = 2  'NEW RCP'
     [31] = 0  'BAGS ON FLOOR'
     [32] = 1  'PAL TRIES'
     [33] = 26  'TBL INDEX'
     [34] = 118  'LAYER Z'
     [35] = 90  'ROT'
     [36] = 2  'PAL UFRAME'
     [37] = -75  'LEAD IN'
     [38] = 0  ''
     [39] = 0  ''
     [40] = 0  ''

[*POSREG*]$POSREG  Storage: CMOS  Access: RW  : ARRAY[1,100] OF Position Reg
     [1,1] =   'HOME'   Group: 1
  J1 =     0.000 deg   J2 =   -32.000 deg   J3 =   -18.500 deg
  J4 =     0.000 deg   J5 =   -71.500 deg   J6 =     0.000 deg
     [1,2] =   ''   Uninitialized
     [1,3] =   ''   Uninitialized
     [1,4] =   ''   Uninitialized
     [1,5] =   'PLACE'   Group: 1   Config: N U T, 0, 0, 0
  X:   762.000   Y:   254.000   Z:   178.000
  W:   180.000   P:     0.000   R:    90.000
     [1,6] =   'APPROACH'   Group: 1   Config: N U T, 0, 0, 0
  X:   687.000   Y:   179.000   Z:   428.000
  W:   180.000   P:     0.000   R:    90.000
     [1,7] =   'OVER PAL'   Group: 1   Config: N U T, 0, 0, 0
  X:   687.000   Y:   179.000   Z:  1700.000
  W:   180.000   P:     0.000   R:    90.000
     [1,8] =   'RETREAT'   Group: 1   Config: N U T, 0, 0, 0
  X:   762.000   Y:   254.000   Z:   478.000
  W:   180.000   P:     0.000   R:    90.000
     [1,9] =   ''   Uninitialized
     [1,10] =   ''   Uninitialized
     [1,11] =   '50LB SLOT 1'   Group: 1   Config: N U T, 0, 0, 0
  X:   203.000   Y:   305.000   Z:     0.000
  W:   180.000   P:     0.000   R:    90.000
     [1,12] =   '50LB SLOT 2'   Group: 1   Config: N U T, 0, 0, 0
  X:   610.000   Y:   305.000   Z:     0.000
  W:   180.000   P:     0.000   R:    90.000
     [1,13] =   '50LB SLOT 3'   Group: 1   Config: N U T, 0, 0, 0
  X:  1016.000   Y:   305.000   Z:     0.000
  W:   180.000   P:     0.000   R:    90.000
     [1,14] =   '50LB SLOT 4'   Group: 1   Config: N U T, 0, 0, 0
  X:   305.000   Y:   813.000   Z:     0.000
  W:   180.000   P:     0.000   R:     0.000
     [1,15] =   '50LB SLOT 5'   Group: 1   Config: N U T, 0, 0, 0
  X:   914.000   Y:   813.000   Z:     0.000
  W:   180.000   P:     0.000   R:   180.000
     [1,16] =   ''   Uninitialized
     [1,17] =   ''   Uninitialized
     [1,18] =   ''   Uninitialized
     [1,19] =   ''   Uninitialized
     [1,20] =   ''   Uninitialized
     [1,21] =   '25LB SLOT 1'   Group: 1   Config: N U T, 0, 0, 0
  X:   152.000   Y:   254.000   Z:     0.000
  W:   180.000   P:     0.000   R:    90.000
     [1,22] =   '25LB SLOT 2'   Group: 1   Config: N U T, 0, 0, 0
  X:   457.000   Y:   254.000   Z:     0.000
  W:   180.000   P:     0.000   R:    90.000
     [1,23] =   '25LB SLOT 3'   Group: 1   Config: N U T, 0, 0, 0
  X:   762.000   Y:   254.000   Z:     0.000
  W:   180.000   P:     0.000   R:    90.000
     [1,24] =   '25LB SLOT 4'   Group: 1   Config: N U T, 0, 0, 0
  X:  1067.000   Y:   254.000   Z:     0.000
  W:   180.000   P:     0.000   R:    90.000
     [1,25] =   '25LB SLOT 5'   Group: 1   Config: N U T, 0, 0, 0
  X:   152.000   Y:   762.000   Z:     0.000
  W:   180.000   P:     0.000   R:   -90.000
     [1,26] =   '25LB SLOT 6'   Group: 1   Config: N U T, 0, 0, 0
  X:   457.000   Y:   762.000   Z:     0.000
  W:   180.000   P:     0.000   R:   -90.000
     [1,27] =   '25LB SLOT 7'   Group: 1   Config: N U T, 0, 0, 0
  X:   762.000   Y:   762.000   Z:     0.000
  W:   180.000   P:     0.000   R:   -90.000
     [1,28] =   '25LB SLOT 8'   Group: 1   Config: N U T, 0, 0, 0
  X:  1067.000   Y:   762.000   Z:     0.000
  W:   180.000   P:     0.000   R:   -90.000
     [1,29] =   ''   Uninitialized
     [1,30] =   ''   Uninitialized
```
