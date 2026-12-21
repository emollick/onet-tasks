# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## C318\_VPK.LS

[Open the file](output/C318_VPK.LS) · LS file, 8 KB

```
/PROG  C318_VPK
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "C318 VIS PICK";
PROG_SIZE	= 5084;
CREATE		= DATE 26-03-12  TIME 15:30:00;
MODIFIED	= DATE 26-03-12  TIME 15:30:00;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 189;
MEMORY_SIZE	= 5464;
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
   1:  !C318 CALIPER HSG - VISION PICK ;
   2:  !LH TO NEST A, RH TO NEST B ;
   3:  !TRAY TD-318-L/-R 4 COL X 3 ROW ;
   4:  !REV A 26-03-12 GD ;
   5:   ;
   6:  !LIMITS FOR THIS FAMILY ;
   7:  R[34:Min score LH]=72 ;
   8:  R[35:Min score RH]=74 ;
   9:  R[36:Min score down]=65 ;
  10:  !WINDOW = RAIL + 96 SWING + 15 ;
  11:  R[32:Win Y min]=121 ;
  12:  R[33:Win Y max]=399 ;
  13:  R[21:Snap tries]=0 ;
  14:  R[22:Pick tries]=0 ;
  15:  UFRAME_NUM=1 ;
  16:  UTOOL_NUM=1 ;
  17:  PAYLOAD[1] ;
  18:  !APPROACH 150, MINUS TOOL Z = UP ;
  19:  PR[12:Appr C318]=LPOS ;
  20:  PR[12,1:Appr C318]=0 ;
  21:  PR[12,2:Appr C318]=0 ;
  22:  PR[12,3:Appr C318]=(-150) ;
  23:  PR[12,4:Appr C318]=0 ;
  24:  PR[12,5:Appr C318]=0 ;
  25:  PR[12,6:Appr C318]=0 ;
  26:   ;
  27:  LBL[10:SNAP] ;
  28:  CALL GOCLEAR ;
  29:  DO[102:Clear of cam]=ON ;
  30:  DO[104:Ring light]=ON ;
  31:  WAIT    .40(sec) ;
  32:  R[21:Snap tries]=R[21:Snap tries]+1 ;
  33:  VISION RUN_FIND 'VP_C318' ;
  34:  VISION GET_OFFSET 'VP_C318' VR[1] JMP LBL[20] ;
  35:  R[23:Model ID]=VR[1].MODELID ;
  36:  !MES 1 = SCORE FROM MEAS OUTPUT ;
  37:  R[24:Score]=VR[1].MES[1] ;
  38:  !ID 1=LH UP, 2=RH UP, 3=DOWN ;
  39:  SELECT R[23:Model ID]=1,JMP LBL[11] ;
  40:         =2,JMP LBL[12] ;
  41:         =3,JMP LBL[13] ;
  42:         ELSE,JMP LBL[20] ;
  43:   ;
  44:  LBL[11:SCORE LH] ;
  45:  IF R[24:Score]<R[34:Min score LH],JMP LBL[20] ;
  46:  JMP LBL[15] ;
  47:  LBL[12:SCORE RH] ;
  48:  IF R[24:Score]<R[35:Min score RH],JMP LBL[20] ;
  49:  JMP LBL[15] ;
  50:  LBL[13:SCORE FACE DOWN] ;
  51:  IF R[24:Score]<R[36:Min score down],JMP LBL[20] ;
  52:  JMP LBL[84] ;
  53:   ;
  54:  LBL[15:PICK WINDOW] ;
  55:  PR[20:Found pos]=VR[1].FOUND_POS[1] ;
  56:  R[25:Found Y]=PR[20,2:Found pos] ;
  57:  IF R[25:Found Y]<R[32:Win Y min] OR R[25:Found Y]>R[33:Win Y max],JMP LBL[82] ;
  58:  JMP LBL[30] ;
  59:   ;
  60:  LBL[20:NO FIND OR LOW] ;
  61:  IF R[21:Snap tries]<3,JMP LBL[10] ;
  62:  JMP LBL[81] ;
  63:   ;
  64:  LBL[30:PICK] ;
  65:  DO[104:Ring light]=OFF ;
  66:  DO[102:Clear of cam]=OFF ;
  67:  CALL GR_OPEN ;
  68:  R[22:Pick tries]=R[22:Pick tries]+1 ;
  69:  IF R[23:Model ID]=2,JMP LBL[32] ;
  70:   ;
  71:  LBL[31:PICK LH] ;
  72:J P[1:LH REF PICK] 60% CNT50 VOFFSET,VR[1] Tool_Offset,PR[12:Appr C318]    ;
  73:L P[1:LH REF PICK] 300mm/sec FINE VOFFSET,VR[1]    ;
  74:  CALL GR_CLOSE ;
  75:L P[1:LH REF PICK] 800mm/sec CNT20 VOFFSET,VR[1] Tool_Offset,PR[12:Appr C318]    ;
  76:  JMP LBL[35] ;
  77:   ;
  78:  LBL[32:PICK RH] ;
  79:J P[2:RH REF PICK] 60% CNT50 VOFFSET,VR[1] Tool_Offset,PR[12:Appr C318]    ;
  80:L P[2:RH REF PICK] 300mm/sec FINE VOFFSET,VR[1]    ;
  81:  CALL GR_CLOSE ;
  82:L P[2:RH REF PICK] 800mm/sec CNT20 VOFFSET,VR[1] Tool_Offset,PR[12:Appr C318]    ;
  83:   ;
  84:  LBL[35:GRIP CHECK] ;
  85:  IF RI[2:Part gripped]=ON,JMP LBL[40] ;
  86:  CALL GR_OPEN ;
  87:  IF R[22:Pick tries]>=2,JMP LBL[83] ;
  88:  R[21:Snap tries]=0 ;
  89:  JMP LBL[10] ;
  90:   ;
  91:  LBL[40:GOT PART] ;
  92:  PAYLOAD[3] ;
  93:  CALL GOCLEAR ;
  94:  DO[103:Belt release]=PULSE,0.5sec ;
  95:  IF R[23:Model ID]=2,JMP LBL[60] ;
  96:   ;
  97:  LBL[50:PLACE LH NEST A] ;
  98:  IF DI[111:LH tray OK]=ON,JMP LBL[51] ;
  99:  DO[106:Need tray]=ON ;
 100:  WAIT DI[111:LH tray OK]=ON ;
 101:  DO[106:Need tray]=OFF ;
 102:  LBL[51:LH TRAY READY] ;
 103:  UFRAME_NUM=2 ;
 104:  R[26:Col]=R[11:LH tray count] MOD 4 ;
 105:  R[27:Row]=R[11:LH tray count] DIV 4 ;
 106:  PR[21:Place pos]=P[3:LH POCKET 1] ;
 107:  R[28:Calc]=R[26:Col]*175 ;
 108:  PR[21,1:Place pos]=PR[21,1:Place pos]+R[28:Calc] ;
 109:  R[28:Calc]=R[27:Row]*190 ;
 110:  PR[21,2:Place pos]=PR[21,2:Place pos]+R[28:Calc] ;
 111:  IF R[27:Row]<>1,JMP LBL[52] ;
 112:  !POCKET 5-8 22 TO PIN B, R 180 ;
 113:  PR[21,1:Place pos]=PR[21,1:Place pos]+22 ;
 114:  PR[21,6:Place pos]=PR[21,6:Place pos]-180 ;
 115:  LBL[52:LH POCKET SET] ;
 116:J PR[21:Place pos] 60% FINE Tool_Offset,PR[12:Appr C318]    ;
 117:  IF RI[2:Part gripped]=OFF,JMP LBL[90] ;
 118:L PR[21:Place pos] 250mm/sec FINE    ;
 119:  CALL GR_OPEN ;
 120:  R[11:LH tray count]=R[11:LH tray count]+1 ;
 121:L PR[21:Place pos] 800mm/sec CNT20 Tool_Offset,PR[12:Appr C318]    ;
 122:  PAYLOAD[1] ;
 123:  CALL GOCLEAR ;
 124:  UFRAME_NUM=1 ;
 125:  IF R[11:LH tray count]<12,JMP LBL[99] ;
 126:  DO[111:LH tray full]=PULSE,1.0sec ;
 127:  WAIT DI[111:LH tray OK]=OFF ;
 128:  R[11:LH tray count]=0 ;
 129:  JMP LBL[99] ;
 130:   ;
 131:  LBL[60:PLACE RH NEST B] ;
 132:  IF DI[112:RH tray OK]=ON,JMP LBL[61] ;
 133:  DO[106:Need tray]=ON ;
 134:  WAIT DI[112:RH tray OK]=ON ;
 135:  DO[106:Need tray]=OFF ;
 136:  LBL[61:RH TRAY READY] ;
 137:  UFRAME_NUM=3 ;
 138:  R[26:Col]=R[12:RH tray count] MOD 4 ;
 139:  R[27:Row]=R[12:RH tray count] DIV 4 ;
 140:  PR[21:Place pos]=P[4:RH POCKET 1] ;
 141:  R[28:Calc]=R[26:Col]*175 ;
 142:  PR[21,1:Place pos]=PR[21,1:Place pos]+R[28:Calc] ;
 143:  R[28:Calc]=R[27:Row]*190 ;
 144:  PR[21,2:Place pos]=PR[21,2:Place pos]+R[28:Calc] ;
 145:  IF R[27:Row]<>1,JMP LBL[62] ;
 146:  !POCKET 5-8 22 TO PIN A, R 180 ;
 147:  PR[21,1:Place pos]=PR[21,1:Place pos]-22 ;
 148:  PR[21,6:Place pos]=PR[21,6:Place pos]+180 ;
 149:  LBL[62:RH POCKET SET] ;
 150:J PR[21:Place pos] 60% FINE Tool_Offset,PR[12:Appr C318]    ;
 151:  IF RI[2:Part gripped]=OFF,JMP LBL[90] ;
 152:L PR[21:Place pos] 250mm/sec FINE    ;
 153:  CALL GR_OPEN ;
 154:  R[12:RH tray count]=R[12:RH tray count]+1 ;
 155:L PR[21:Place pos] 800mm/sec CNT20 Tool_Offset,PR[12:Appr C318]    ;
 156:  PAYLOAD[1] ;
 157:  CALL GOCLEAR ;
 158:  UFRAME_NUM=1 ;
 159:  IF R[12:RH tray count]<12,JMP LBL[99] ;
 160:  DO[112:RH tray full]=PULSE,1.0sec ;
 161:  WAIT DI[112:RH tray OK]=OFF ;
 162:  R[12:RH tray count]=0 ;
 163:  JMP LBL[99] ;
 164:   ;
 165:  LBL[81:REJ NO FIND] ;
 166:  R[51:Cnt no find]=R[51:Cnt no find]+1 ;
 167:  JMP LBL[85] ;
 168:  LBL[82:REJ OUT OF WIN] ;
 169:  R[52:Cnt out of win]=R[52:Cnt out of win]+1 ;
 170:  JMP LBL[85] ;
 171:  LBL[83:REJ MISSED PICK] ;
 172:  R[53:Cnt missed pick]=R[53:Cnt missed pick]+1 ;
 173:  JMP LBL[85] ;
 174:  LBL[84:REJ FACE DOWN] ;
 175:  R[54:Cnt face down]=R[54:Cnt face down]+1 ;
 176:  LBL[85:TO RECIRC] ;
 177:  DO[104:Ring light]=OFF ;
 178:  CALL GOCLEAR ;
 179:  CALL RECIRC ;
 180:  JMP LBL[99] ;
 181:   ;
 182:  LBL[90:PART LOST] ;
 183:  UALM[2] ;
 184:  CALL GR_OPEN ;
 185:  PAYLOAD[1] ;
 186:  CALL GOCLEAR ;
 187:  UFRAME_NUM=1 ;
 188:   ;
 189:  LBL[99:DONE] ;
/POS
P[1:"LH REF PICK"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   318.600  mm,	Y =   247.300  mm,	Z =    41.500  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =   -14.200 deg
};
P[2:"RH REF PICK"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   309.900  mm,	Y =   262.400  mm,	Z =    41.500  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =   171.300 deg
};
P[3:"LH POCKET 1"]{
   GP1:
	UF : 2, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   105.000  mm,	Y =   110.000  mm,	Z =    31.500  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =    90.000 deg
};
P[4:"RH POCKET 1"]{
   GP1:
	UF : 3, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   150.000  mm,	Y =   110.000  mm,	Z =    31.500  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =   -90.000 deg
};
/END
```

## Cell7\_IO\_Registers.xlsx

[Open the file](output/Cell7_IO_Registers.xlsx) · Excel workbook, 13 KB

**Sheet: IO**

| Cell 7 I/O |   |   |   |
|---|---|---|---|
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/12/26 G. Duncan |   |   |   |
| Signal | Comment | To / from | What it does |
| DI\[101\] | Part at cam | PLC | ON = part under camera, belt stopped. PLC drops it when the belt moves. |
| DI\[108\] | Cycle stop | PLC | ON = finish this part, go home |
| DI\[109\] | Reset counts | PLC | Shift reset of the reject counts. Read in MAIN. |
| DI\[111\] | LH tray OK | PLC | Nest A tray present and clamped. Drops when the PLC sees DO\[111\]. |
| DI\[112\] | RH tray OK | PLC | Nest B tray present and clamped. Drops when the PLC sees DO\[112\]. |
| DI\[113\] | spare |   |   |
| DI\[114\] | spare |   |   |
| GI\[1\] | Recipe | PLC | 4 bits, DI\[121\]-\[124\]. See Recipes tab. |
| RI\[1\] | Grip open | Gripper | Reed sw, fingers full open |
| RI\[2\] | Part gripped | Gripper | Reed sw, mid stroke. OFF if the fingers are open or closed on nothing. |
| RI\[3\] | Grip full close | Gripper | Reed sw, fingers closed on nothing |
| RO\[1\] | Close | Gripper | Used inside GR\_CLOSE |
| RO\[2\] | Open | Gripper | Used inside GR\_OPEN |
| DO\[101\] | Robot running | PLC | UOP side, do not drive from TP |
| DO\[102\] | Clear of cam | PLC | ON = arm is out of the camera view |
| DO\[103\] | Belt release | PLC | Pulse 0.5 s once the part is lifted and clear. PLC indexes the next one in. |
| DO\[104\] | Ring light | Light | ON for the snap, OFF after |
| DO\[105\] | Recirc | PLC | Used inside RECIRC. Belt runs the part off the end into the recirc tote. |
| DO\[106\] | Need tray | Beacon | Blue light, robot is waiting on a tray |
| DO\[111\] | LH tray full | PLC | Pulse 1.0 s, arm clear of nest |
| DO\[112\] | RH tray full | PLC | Pulse 1.0 s, arm clear of nest |
| DO\[113\] | spare |   |   |
| UALM\[1\] |   | Alarm | RECIPE NOT LOADED IN ROBOT |
| UALM\[2\] |   | Alarm | PART LOST ON WAY TO TRAY |
| UALM\[3\] |   | Alarm | GRIPPER DID NOT OPEN (in GR\_OPEN) |

**Sheet: R**

| Cell 7 numeric registers |   |   |   |
|---|---|---|---|
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/12/26 G. Duncan |   |   |   |
| R\[ \] | Comment | Written by | Notes |
| R\[1\] | Recipe | MAIN | From GI\[1\] |
| R\[2\] | Last recipe | MAIN | Change of recipe zeroes R\[11\] and R\[12\] |
| R\[3\] | Cycle count | MAIN | Never reset |
| R\[4\] | spare |   |   |
| R\[5\] | spare |   |   |
| R\[11\] | LH tray count | family programs | Parts in the nest A tray. Shared by all families. |
| R\[12\] | RH tray count | family programs | Parts in the nest B tray. Shared by all families. |
| R\[13\] | spare |   |   |
| R\[14\] | spare |   |   |
| R\[21\] | Snap tries | family programs | Scratch, shared |
| R\[22\] | Pick tries | family programs | Scratch, shared |
| R\[23\] | Model ID | family programs | Scratch, shared |
| R\[24\] | Score | family programs | Scratch, shared |
| R\[25\] | Found Y | family programs | Scratch, shared |
| R\[26\] | Col | family programs | Scratch, shared. Counts from 0. |
| R\[27\] | Row | family programs | Scratch, shared. Counts from 0. |
| R\[28\] | Calc | family programs | Scratch, shared |
| R\[29\] | spare |   |   |
| R\[31\] | Min score | C212\_VPK | Limit. 75, one cutoff for both hands. |
| R\[32\] | Win Y min | family programs | Limit, shared. Each family loads its own at the top. C212 = 103, C318 = 121 |
| R\[33\] | Win Y max | family programs | Limit, shared. Each family loads its own at the top. C212 = 417, C318 = 399 |
| R\[34\] | Min score LH | C318\_VPK | Limit, model ID 1. C318 = 72. Trial 3/11/26: low good 82.3, high wrong 61.2 |
| R\[35\] | Min score RH | C318\_VPK | Limit, model ID 2. C318 = 74. Trial 3/11/26: low good 79.1, high wrong 68.4 |
| R\[36\] | Min score down | C318\_VPK | Limit, model ID 3. C318 = 65. Trial 3/11/26: low good 73.2, high wrong 57.5 |
| R\[37\] | spare |   |   |
| R\[38\] | spare |   |   |
| R\[39\] | spare |   |   |
| R\[51\] | Cnt no find | family programs | Reject count, shared. Zeroed in MAIN on DI\[109\]. |
| R\[52\] | Cnt out of win | family programs | Reject count, shared. Zeroed in MAIN on DI\[109\]. |
| R\[53\] | Cnt missed pick | family programs | Reject count, shared. Zeroed in MAIN on DI\[109\]. |
| R\[54\] | Cnt face down | C318\_VPK | Reject count. Zeroed in MAIN on DI\[109\]. PLC already reads R\[51\] to R\[56\] for the HMI |
| R\[55\] | spare |   | PLC already reads R\[51\] to R\[56\] for the HMI |
| R\[56\] | spare |   |   |

**Sheet: PR**

| Cell 7 position and vision registers |   |   |   |   |
|---|---|---|---|---|
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/12/26 G. Duncan |   |   |   |   |
| Register | Comment | Used by | Type | Value / notes |
| PR\[1\] | Home | GOHOME | Joint |   |
| PR\[2\] | Clear pos | GOCLEAR | Joint | Above and behind everything, out of camera view. OK to go to or from belt, nest A or nest B. |
| PR\[3\] | spare |   |   |   |
| PR\[11\] | Appr C212 | C212\_VPK | Tool offset, Cartesian | X0 Y0 Z-120 W0 P0 R0. Tool Z points down at the part, so minus Z is up. |
| PR\[12\] | Appr C318 | C318\_VPK | Tool offset, Cartesian | X0 Y0 Z-150 W0 P0 R0. Loaded by C318\_VPK at the top, no need to key it in. |
| PR\[13\] | spare |   |   |   |
| PR\[14\] | spare |   |   |   |
| PR\[20\] | Found pos | family programs | Cartesian, UF1 | Scratch, shared. VR\[1\].FOUND\_POS\[1\] |
| PR\[21\] | Place pos | family programs | Cartesian, UF2 or UF3 | Scratch, shared |
| PR\[22\] | spare |   |   |   |
| PR\[23\] | spare |   |   |   |
| VR\[1\] | Vision result | family programs | Vision register | Shared |
| VR\[2\] | spare |   |   |   |

**Sheet: Frames\_Tools**

| Cell 7 frames, tools, payloads |   |   |   |
|---|---|---|---|
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/12/26 G. Duncan |   |   |   |
| Item | Name | Value | Notes |
| UFRAME 1 | Belt | X1250.0 Y260.0 Z-180.0 W0 P0 R180.0 | X with belt travel, Y across the belt, Z0 at belt surface. Also the iRVision app frame. |
| UFRAME 2 | Nest A (LH) | X150.0 Y430.0 Z-320.0 W0 P0 R0 | Origin at tray pin A, X to pin B, Z0 at tray base plate |
| UFRAME 3 | Nest B (RH) | X150.0 Y-1030.0 Z-320.0 W0 P0 R0 | Origin at tray pin A, X to pin B, Z0 at tray base plate |
| UTOOL 1 | Gripper | X0 Y0 Z212.5 W0 P0 R0 | TCP on finger centerline. Used for everything. |
| UTOOL 2 | Cal pointer | X0 Y0 Z165.0 W0 P0 R0 | Setup only |
| PAYLOAD 1 | Empty gripper | 3.4 kg |   |
| PAYLOAD 2 | C212 in gripper | 6.2 kg |   |
| PAYLOAD 3 | C318 in gripper | 8.1 kg | Set 3/11/26 K. Contreras |

**Sheet: Programs**

| Cell 7 TP programs |   |   |   |
|---|---|---|---|
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/12/26 G. Duncan |   |   |   |
| Program | What it does | Args | Notes |
| MAIN | Cycle loop. Waits for a part, reads recipe, calls the family program. |   |   |
| C212\_VPK | C212 family: snap, check, pick, place, rejects. One part per call. |   | UF1, UT1 |
| C318\_VPK | C318 family: snap, check, face down check, pick, place, rejects. One part per call. |   | UF1, UF2, UF3, UT1. Recipe 3 |
| C240\_VPK | Deleted 6/2025, C240 dropped. Line left remarked in MAIN. |   |   |
| GOHOME | J move to PR\[1\] | none |   |
| GOCLEAR | J move to PR\[2\], FINE. Sets nothing. | none | Joint move, any frame |
| GR\_OPEN | Opens the fingers, waits for RI\[1\] up to 1.5 s, UALM\[3\] if it never makes | none |   |
| GR\_CLOSE | Closes the fingers, waits 0.35 s, returns. Does not check for a part. | none | Caller checks RI\[2\] |
| RECIRC | Pulses DO\[105\], waits for DI\[101\] to drop, returns. Counts nothing. | none | Arm must be clear first |

**Sheet: Recipes**

| Cell 7 recipes (GI\[1\]) |   |   |   |   |   |
|---|---|---|---|---|---|
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/12/26 G. Duncan |   |   |   |   |   |
| No. | Family | Parts | Vision process | Tray | Status |
| 1 | C212 | 212-L / 212-R | VP\_C212 | TD-212 | Running |
| 2 | C240 | 240-L / 240-R | (deleted) | TD-240 | Dropped 6/2025 |
| 3 | C318 | 318-L / 318-R | VP\_C318 | TD-318-L, TD-318-R | New. Number set in PLC 3/10/26 S. Martin |

## MAIN.LS

[Open the file](output/MAIN.LS) · LS file, 2 KB

```
/PROG  MAIN
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "CELL 7 MAIN";
PROG_SIZE	= 1072;
CREATE		= DATE 24-08-19  TIME 09:41:12;
MODIFIED	= DATE 26-03-12  TIME 15:35:00;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 42;
MEMORY_SIZE	= 1452;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= *,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/APPL
/MN
   1:  !CELL 7 MAIN - CALIPER HSG TRAY ;
   2:  !RUNS ONE PART PER LOOP ;
   3:  !REV G 26-03-12 GD ;
   4:   ;
   5:  UFRAME_NUM=1 ;
   6:  UTOOL_NUM=1 ;
   7:  PAYLOAD[1] ;
   8:  CALL GR_OPEN ;
   9:  CALL GOCLEAR ;
  10:  DO[106:Need tray]=OFF ;
  11:   ;
  12:  LBL[1:CYCLE] ;
  13:  IF DI[108:Cycle stop]=ON,JMP LBL[99] ;
  14:  IF DI[109:Reset counts]=OFF,JMP LBL[2] ;
  15:  R[51:Cnt no find]=0 ;
  16:  R[52:Cnt out of win]=0 ;
  17:  R[53:Cnt missed pick]=0 ;
  18:  R[54:Cnt face down]=0 ;
  19:  WAIT DI[109:Reset counts]=OFF ;
  20:  LBL[2] ;
  21:  IF DI[101:Part at cam]=OFF,JMP LBL[1] ;
  22:   ;
  23:  !RECIPE CHANGE = EMPTY TRAYS ;
  24:  R[1:Recipe]=GI[1:Recipe] ;
  25:  IF R[1:Recipe]=R[2:Last recipe],JMP LBL[5] ;
  26:  R[11:LH tray count]=0 ;
  27:  R[12:RH tray count]=0 ;
  28:  R[2:Last recipe]=R[1:Recipe] ;
  29:  LBL[5:RUN FAMILY] ;
  30:  SELECT R[1:Recipe]=1,CALL C212_VPK ;
  31:  //       =2,CALL C240_VPK ;
  32:         =3,CALL C318_VPK ;
  33:         ELSE,JMP LBL[900] ;
  34:  R[3:Cycle count]=R[3:Cycle count]+1 ;
  35:  JMP LBL[1] ;
  36:   ;
  37:  LBL[900:BAD RECIPE] ;
  38:  UALM[1] ;
  39:  JMP LBL[1] ;
  40:   ;
  41:  LBL[99:CYCLE STOP] ;
  42:  CALL GOHOME ;
/POS
/END
```
