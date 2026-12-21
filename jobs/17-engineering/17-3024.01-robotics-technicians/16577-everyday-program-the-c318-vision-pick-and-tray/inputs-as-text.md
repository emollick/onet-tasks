# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AUT-C7-004\_Cell7\_sequence.docx

[Open the file](inputs/AUT-C7-004_Cell7_sequence.docx) · Word document, 38 KB

#### Cell 7 sequence and program rules

Applies to every caliper family run in Cell 7. One TP program per family, named Cxxx_VPK, called from MAIN. Owner: A. Ward, Automation.

##### 1. What happens to each part

- PLC stops the belt with one housing under the camera and turns on DI\[101\].

- Arm goes clear of the camera. Ring light on, wait the settle time on the vision sheet, snap.

- Read model ID and score. Check the score, check the pick window, then pick with the vision offset.

- Lift, check RI\[2\], go clear, pulse belt release.

- LH parts go to nest A, RH parts go to nest B, in the pocket order on the tray print.

- Over the pocket, check RI\[2\] again before lowering. If the part is gone, UALM\[2\].

- Place, open, count the part, go clear, return to MAIN.

##### 2. Vision rules

- Three snaps maximum per try at a part. A find under its score cutoff is treated as no find and gets another snap.

- The score comes out of the Measurement Output Tool as MES\[1\]. The final cutoff lives in the TP program, not in the vision process.

- Setting a cutoff: take the lowest score the model gave on the part it is meant to find, and the highest score it gave on anything else, from the snap trial. Cutoff is half way between, rounded to the whole number. Leave out snaps marked bad. Each model ID gets its own (C212 predates this and has one).

- Pick window: found Y must keep the open fingers at least 15 mm off both guide rails at any part angle. Use the finger swing radius on the vision sheet. Outside the window, do not pick.

##### 3. Rejects

Every reject goes to recirc with the arm clear, ring light off, and adds one to its own count.

| Reason        | When                                                                                                               | Count                             |
|---------------|--------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| No find       | Third snap still has no good find                                                                                  | R\[51\]                           |
| Out of window | Right away                                                                                                         | R\[52\]                           |
| Missed pick   | RI\[2\] off after the second pick try. After the first miss, open, go clear and start over with three fresh snaps. | R\[53\]                           |
| Face down     | Right away, if the family can land face down on the belt. C212 cannot.                                             | Assign a spare in R\[54\]-R\[56\] |

All reject counts are zeroed in MAIN on DI\[109\].

##### 4. Trays

- Do not go to a nest unless its tray OK input is on. If it is off, turn on DO\[106\] and wait at the clear position.

- After the last pocket: go clear, pulse the tray full output, wait for tray OK to drop, zero the count.

- One taught position per tray, pocket 1. The rest are calculated from the tray print.

##### 5. Speeds

- Joint moves 60%. Last move down to the part 300 mm/sec, down into the pocket 250 mm/sec, both FINE. Up and away 800 mm/sec.

- Straight up and straight down with the family approach distance. Arm goes through the clear position between belt and nest.

##### 6. Writing it

- Remarks at the top: family, tray number, rev, date, initials. New programs start at rev A. Edits to an existing program bump its rev.

- Limits go in registers loaded at the top of the family program, not typed into the IF lines.

- Comment every register, label and taught position. FANUC limits apply: 16 characters on a register comment, 32 on a remark.

- Any new register goes on the Cell 7 I/O and register list the same day.

## C212\_VPK.LS

[Open the file](inputs/C212_VPK.LS) · LS file, 6 KB

```
/PROG  C212_VPK
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "C212 VIS PICK";
PROG_SIZE	= 4004;
CREATE		= DATE 24-08-19  TIME 10:12:40;
MODIFIED	= DATE 26-01-22  TIME 14:05:16;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 149;
MEMORY_SIZE	= 4384;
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
   1:  !C212 CALIPER HSG - VISION PICK ;
   2:  !LH TO NEST A, RH TO NEST B ;
   3:  !TRAY TD-212  5 COL X 2 ROW ;
   4:  !REV D 26-01-22 AW ;
   5:   ;
   6:  !LIMITS FOR THIS FAMILY ;
   7:  R[31:Min score]=75 ;
   8:  R[32:Win Y min]=103 ;
   9:  R[33:Win Y max]=417 ;
  10:  R[21:Snap tries]=0 ;
  11:  R[22:Pick tries]=0 ;
  12:  UFRAME_NUM=1 ;
  13:  UTOOL_NUM=1 ;
  14:  PAYLOAD[1] ;
  15:   ;
  16:  LBL[10:SNAP] ;
  17:  CALL GOCLEAR ;
  18:  DO[102:Clear of cam]=ON ;
  19:  DO[104:Ring light]=ON ;
  20:  WAIT    .20(sec) ;
  21:  R[21:Snap tries]=R[21:Snap tries]+1 ;
  22:  VISION RUN_FIND 'VP_C212' ;
  23:  VISION GET_OFFSET 'VP_C212' VR[1] JMP LBL[20] ;
  24:  R[23:Model ID]=VR[1].MODELID ;
  25:  !MES 1 = SCORE FROM MEAS OUTPUT ;
  26:  R[24:Score]=VR[1].MES[1] ;
  27:  IF R[24:Score]<R[31:Min score],JMP LBL[20] ;
  28:  PR[20:Found pos]=VR[1].FOUND_POS[1] ;
  29:  R[25:Found Y]=PR[20,2:Found pos] ;
  30:  IF R[25:Found Y]<R[32:Win Y min] OR R[25:Found Y]>R[33:Win Y max],JMP LBL[82] ;
  31:  JMP LBL[30] ;
  32:   ;
  33:  LBL[20:NO FIND OR LOW] ;
  34:  IF R[21:Snap tries]<3,JMP LBL[10] ;
  35:  JMP LBL[81] ;
  36:   ;
  37:  LBL[30:PICK] ;
  38:  DO[104:Ring light]=OFF ;
  39:  DO[102:Clear of cam]=OFF ;
  40:  CALL GR_OPEN ;
  41:  R[22:Pick tries]=R[22:Pick tries]+1 ;
  42:  IF R[23:Model ID]=2,JMP LBL[32] ;
  43:   ;
  44:  LBL[31:PICK LH] ;
  45:J P[1:LH REF PICK] 60% CNT50 VOFFSET,VR[1] Tool_Offset,PR[11:Appr C212]    ;
  46:L P[1:LH REF PICK] 300mm/sec FINE VOFFSET,VR[1]    ;
  47:  CALL GR_CLOSE ;
  48:L P[1:LH REF PICK] 800mm/sec CNT20 VOFFSET,VR[1] Tool_Offset,PR[11:Appr C212]    ;
  49:  JMP LBL[35] ;
  50:   ;
  51:  LBL[32:PICK RH] ;
  52:J P[2:RH REF PICK] 60% CNT50 VOFFSET,VR[1] Tool_Offset,PR[11:Appr C212]    ;
  53:L P[2:RH REF PICK] 300mm/sec FINE VOFFSET,VR[1]    ;
  54:  CALL GR_CLOSE ;
  55:L P[2:RH REF PICK] 800mm/sec CNT20 VOFFSET,VR[1] Tool_Offset,PR[11:Appr C212]    ;
  56:   ;
  57:  LBL[35:GRIP CHECK] ;
  58:  IF RI[2:Part gripped]=ON,JMP LBL[40] ;
  59:  CALL GR_OPEN ;
  60:  IF R[22:Pick tries]>=2,JMP LBL[83] ;
  61:  R[21:Snap tries]=0 ;
  62:  JMP LBL[10] ;
  63:   ;
  64:  LBL[40:GOT PART] ;
  65:  PAYLOAD[2] ;
  66:  CALL GOCLEAR ;
  67:  DO[103:Belt release]=PULSE,0.5sec ;
  68:  IF R[23:Model ID]=2,JMP LBL[60] ;
  69:   ;
  70:  LBL[50:PLACE LH NEST A] ;
  71:  IF DI[111:LH tray OK]=ON,JMP LBL[51] ;
  72:  DO[106:Need tray]=ON ;
  73:  WAIT DI[111:LH tray OK]=ON ;
  74:  DO[106:Need tray]=OFF ;
  75:  LBL[51] ;
  76:  UFRAME_NUM=2 ;
  77:  R[26:Col]=R[11:LH tray count] MOD 5 ;
  78:  R[27:Row]=R[11:LH tray count] DIV 5 ;
  79:  PR[21:Place pos]=P[3:LH POCKET 1] ;
  80:  R[28:Calc]=R[26:Col]*150 ;
  81:  PR[21,1:Place pos]=R[28:Calc]+90 ;
  82:  R[28:Calc]=R[27:Row]*240 ;
  83:  PR[21,2:Place pos]=R[28:Calc]+180 ;
  84:J PR[21:Place pos] 60% CNT50 Tool_Offset,PR[11:Appr C212]    ;
  85:  IF RI[2:Part gripped]=OFF,JMP LBL[90] ;
  86:L PR[21:Place pos] 250mm/sec FINE    ;
  87:  CALL GR_OPEN ;
  88:  R[11:LH tray count]=R[11:LH tray count]+1 ;
  89:L PR[21:Place pos] 800mm/sec CNT20 Tool_Offset,PR[11:Appr C212]    ;
  90:  PAYLOAD[1] ;
  91:  CALL GOCLEAR ;
  92:  UFRAME_NUM=1 ;
  93:  IF R[11:LH tray count]<10,JMP LBL[99] ;
  94:  DO[111:LH tray full]=PULSE,1.0sec ;
  95:  WAIT DI[111:LH tray OK]=OFF ;
  96:  R[11:LH tray count]=0 ;
  97:  JMP LBL[99] ;
  98:   ;
  99:  LBL[60:PLACE RH NEST B] ;
 100:  IF DI[112:RH tray OK]=ON,JMP LBL[61] ;
 101:  DO[106:Need tray]=ON ;
 102:  WAIT DI[112:RH tray OK]=ON ;
 103:  DO[106:Need tray]=OFF ;
 104:  LBL[61] ;
 105:  UFRAME_NUM=3 ;
 106:  R[26:Col]=R[12:RH tray count] MOD 5 ;
 107:  R[27:Row]=R[12:RH tray count] DIV 5 ;
 108:  PR[21:Place pos]=P[4:RH POCKET 1] ;
 109:  R[28:Calc]=R[26:Col]*150 ;
 110:  PR[21,1:Place pos]=R[28:Calc]+90 ;
 111:  R[28:Calc]=R[27:Row]*240 ;
 112:  PR[21,2:Place pos]=R[28:Calc]+180 ;
 113:J PR[21:Place pos] 60% CNT50 Tool_Offset,PR[11:Appr C212]    ;
 114:  IF RI[2:Part gripped]=OFF,JMP LBL[90] ;
 115:L PR[21:Place pos] 250mm/sec FINE    ;
 116:  CALL GR_OPEN ;
 117:  R[12:RH tray count]=R[12:RH tray count]+1 ;
 118:L PR[21:Place pos] 800mm/sec CNT20 Tool_Offset,PR[11:Appr C212]    ;
 119:  PAYLOAD[1] ;
 120:  CALL GOCLEAR ;
 121:  UFRAME_NUM=1 ;
 122:  IF R[12:RH tray count]<10,JMP LBL[99] ;
 123:  DO[112:RH tray full]=PULSE,1.0sec ;
 124:  WAIT DI[112:RH tray OK]=OFF ;
 125:  R[12:RH tray count]=0 ;
 126:  JMP LBL[99] ;
 127:   ;
 128:  LBL[81:REJ NO FIND] ;
 129:  R[51:Cnt no find]=R[51:Cnt no find]+1 ;
 130:  JMP LBL[85] ;
 131:  LBL[82:REJ OUT OF WIN] ;
 132:  R[52:Cnt out of win]=R[52:Cnt out of win]+1 ;
 133:  JMP LBL[85] ;
 134:  LBL[83:REJ MISSED PICK] ;
 135:  R[53:Cnt missed pick]=R[53:Cnt missed pick]+1 ;
 136:  LBL[85:TO RECIRC] ;
 137:  DO[104:Ring light]=OFF ;
 138:  CALL GOCLEAR ;
 139:  CALL RECIRC ;
 140:  JMP LBL[99] ;
 141:   ;
 142:  LBL[90:PART LOST] ;
 143:  UALM[2] ;
 144:  CALL GR_OPEN ;
 145:  PAYLOAD[1] ;
 146:  CALL GOCLEAR ;
 147:  UFRAME_NUM=1 ;
 148:   ;
 149:  LBL[99:DONE] ;
/POS
P[1:"LH REF PICK"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   322.140  mm,	Y =   255.870  mm,	Z =    36.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =    -8.450 deg
};
P[2:"RH REF PICK"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   315.620  mm,	Y =   249.310  mm,	Z =    36.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =   174.200 deg
};
P[3:"LH POCKET 1"]{
   GP1:
	UF : 2, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =    90.000  mm,	Y =   180.000  mm,	Z =    28.500  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =    90.000 deg
};
P[4:"RH POCKET 1"]{
   GP1:
	UF : 3, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =    90.000  mm,	Y =   180.000  mm,	Z =    28.500  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =   -90.000 deg
};
/END
```

## C318\_snap\_trial\_031126.csv

[Open the file](inputs/C318_snap_trial_031126.csv) · CSV table, 18 KB

| snap | time | actual\_on\_belt | found\_model\_id | score | contrast | X\_uf1\_mm | Y\_uf1\_mm | R\_deg | note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13:04:26 | 318-L up | 1 | 91.6 | 64 | 377.4 | 169.3 | 80.4 | C318 Wed trial, VP threshold 40, overlap off |
| 1 | 13:04:26 | 318-L up | 2 | 61.3 | 43 | 376.8 | 170.3 | 13.0 |   |
| 1 | 13:04:26 | 318-L up | 3 | 46.6 | 35 | 374.5 | 172.6 | 62.6 |   |
| 2 | 13:04:49 | 318-L up | 1 | 91.6 | 67 | 301.6 | 359.6 | 53.3 |   |
| 2 | 13:04:49 | 318-L up | 2 | 56.1 | 36 | 293.5 | 358.8 | 149.7 |   |
| 3 | 13:05:07 | 318-L up | 1 | 87.4 | 68 | 264.4 | 361.5 | -80.4 |   |
| 3 | 13:05:07 | 318-L up | 2 | 46.1 | 30 | 263.0 | 365.1 | -101.5 |   |
| 3 | 13:05:07 | 318-L up | 3 | 42.9 | 27 | 268.5 | 364.8 | 176.1 |   |
| 4 | 13:05:18 | 318-L up | 1 | 87.5 | 70 | 279.8 | 151.2 | 68.2 |   |
| 4 | 13:05:18 | 318-L up | 2 | 54.8 | 47 | 280.5 | 149.8 | 138.7 |   |
| 4 | 13:05:18 | 318-L up | 3 | 49.0 | 44 | 282.0 | 149.7 | 73.0 |   |
| 5 | 13:05:29 | 318-L up | 1 | 87.8 | 59 | 358.5 | 289.5 | 98.6 |   |
| 5 | 13:05:29 | 318-L up | 2 | 58.0 | 42 | 360.0 | 289.0 | -48.1 |   |
| 6 | 13:05:43 | 318-L up | 1 | 93.1 | 60 | 253.4 | 362.8 | 42.3 |   |
| 6 | 13:05:43 | 318-L up | 2 | 57.2 | 35 | 251.2 | 364.4 | -137.2 |   |
| 7 | 13:05:59 | 318-L up | 1 | 96.5 | 67 | 346.8 | 166.5 | -21.7 |   |
| 7 | 13:05:59 | 318-L up | 2 | 49.7 | 40 | 348.6 | 166.6 | -92.7 |   |
| 7 | 13:05:59 | 318-L up | 3 | 48.7 | 30 | 350.3 | 165.0 | 39.4 |   |
| 8 | 13:06:18 | 318-L up | 1 | 91.5 | 71 | 389.2 | 311.4 | 178.6 |   |
| 8 | 13:06:18 | 318-L up | 2 | 54.3 | 36 | 388.6 | 308.5 | -73.1 |   |
| 8 | 13:06:18 | 318-L up | 3 | 40.8 | 36 | 389.3 | 313.0 | 24.4 |   |
| 9 | 13:06:41 | 318-L up | 1 | 85.4 | 68 | 329.0 | 338.4 | 163.4 |   |
| 9 | 13:06:41 | 318-L up | 2 | 60.0 | 48 | 329.1 | 337.0 | -162.6 |   |
| 9 | 13:06:41 | 318-L up | 3 | 48.3 | 22 | 332.9 | 338.1 | 142.9 |   |
| 10 | 13:06:56 | 318-L up | 1 | 91.5 | 65 | 268.5 | 317.3 | -120.1 |   |
| 10 | 13:06:56 | 318-L up | 2 | 62.7 | 43 | 272.1 | 317.3 | -134.1 |   |
| 10 | 13:06:56 | 318-L up | 3 | 46.1 | 28 | 266.2 | 315.6 | 49.6 |   |
| 11 | 13:07:19 | 318-L up | 1 | 88.9 | 59 | 370.8 | 371.5 | 42.6 |   |
| 11 | 13:07:19 | 318-L up | 2 | 51.9 | 37 | 372.9 | 368.9 | -57.2 |   |
| 11 | 13:07:19 | 318-L up | 3 | 40.1 | 29 | 371.7 | 373.6 | -3.5 |   |
| 12 | 13:07:32 | 318-L up | 1 | 88.4 | 65 | 349.3 | 268.3 | -105.7 |   |
| 12 | 13:07:32 | 318-L up | 2 | 57.7 | 32 | 347.3 | 264.6 | 88.6 |   |
| 12 | 13:07:32 | 318-L up | 3 | 45.2 | 26 | 348.8 | 268.3 | 136.2 |   |
| 13 | 13:07:49 | 318-L up | 1 | 86.8 | 57 | 392.0 | 292.7 | -65.4 |   |
| 13 | 13:07:49 | 318-L up | 2 | 49.2 | 31 | 392.0 | 294.8 | -84.4 |   |
| 13 | 13:07:49 | 318-L up | 3 | 43.3 | 23 | 390.4 | 293.4 | 145.3 |   |
| 14 | 13:08:06 | 318-L up | 1 | 97.6 | 69 | 252.0 | 196.4 | -105.0 |   |
| 14 | 13:08:06 | 318-L up | 2 | 58.2 | 36 | 251.0 | 197.7 | 172.6 |   |
| 14 | 13:08:06 | 318-L up | 3 | 46.0 | 36 | 252.2 | 195.1 | -60.3 |   |
| 15 | 13:08:19 | 318-L up | 1 | 51.7 | 30 | 313.8 | 354.6 | -90.0 | ring light cable fell out - bad snap, ignore |
| 16 | 13:08:36 | 318-L up | 1 | 88.5 | 57 | 383.1 | 269.7 | -160.8 |   |
| 16 | 13:08:36 | 318-L up | 2 | 56.9 | 40 | 378.5 | 265.5 | -126.1 |   |
| 16 | 13:08:36 | 318-L up | 3 | 53.3 | 48 | 382.6 | 265.4 | 72.7 |   |
| 17 | 13:08:53 | 318-L up | 1 | 90.0 | 71 | 349.3 | 238.9 | -113.3 |   |
| 17 | 13:08:53 | 318-L up | 2 | 55.6 | 30 | 347.2 | 238.9 | 79.1 |   |
| 17 | 13:08:53 | 318-L up | 3 | 41.5 | 25 | 349.3 | 236.8 | 87.0 |   |
| 18 | 13:09:16 | 318-L up | 1 | 87.3 | 65 | 365.2 | 288.9 | 142.0 |   |
| 18 | 13:09:16 | 318-L up | 2 | 49.1 | 37 | 363.9 | 286.3 | 173.7 |   |
| 19 | 13:09:39 | 318-L up | 1 | 89.4 | 67 | 312.0 | 319.4 | 22.5 |   |
| 19 | 13:09:39 | 318-L up | 2 | 51.5 | 34 | 310.9 | 322.4 | -81.7 |   |
| 19 | 13:09:39 | 318-L up | 3 | 43.2 | 32 | 311.0 | 318.0 | 159.2 |   |
| 20 | 13:09:56 | 318-L up | 1 | 92.2 | 62 | 391.9 | 242.0 | 11.6 |   |
| 20 | 13:09:56 | 318-L up | 2 | 53.5 | 36 | 395.1 | 239.3 | 24.3 |   |
| 20 | 13:09:56 | 318-L up | 3 | 47.5 | 40 | 390.6 | 240.0 | -51.6 |   |
| 21 | 13:10:14 | 318-L up | 1 | 85.4 | 61 | 308.1 | 269.1 | -157.9 |   |
| 21 | 13:10:14 | 318-L up | 2 | 61.8 | 45 | 306.5 | 270.3 | -107.4 |   |
| 21 | 13:10:14 | 318-L up | 3 | 46.7 | 39 | 305.4 | 274.1 | 146.4 |   |
| 22 | 13:10:26 | 318-L up | 1 | 94.8 | 75 | 292.8 | 257.4 | -61.8 |   |
| 22 | 13:10:26 | 318-L up | 2 | 51.4 | 41 | 292.6 | 262.4 | -41.5 |   |

… (300 more rows in the original file)

## Cell7\_IO\_Registers.xlsx

[Open the file](inputs/Cell7_IO_Registers.xlsx) · Excel workbook, 13 KB

**Sheet: IO**

| Cell 7 I/O |   |   |   |
|---|---|---|---|
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/11/26 K. Contreras |   |   |   |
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
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/11/26 K. Contreras |   |   |   |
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
| R\[32\] | Win Y min | family programs | Limit, shared. Each family loads its own at the top. C212 = 103 |
| R\[33\] | Win Y max | family programs | Limit, shared. Each family loads its own at the top. C212 = 417 |
| R\[34\] | spare |   |   |
| R\[35\] | spare |   |   |
| R\[36\] | spare |   |   |
| R\[37\] | spare |   |   |
| R\[38\] | spare |   |   |
| R\[39\] | spare |   |   |
| R\[51\] | Cnt no find | family programs | Reject count, shared. Zeroed in MAIN on DI\[109\]. |
| R\[52\] | Cnt out of win | family programs | Reject count, shared. Zeroed in MAIN on DI\[109\]. |
| R\[53\] | Cnt missed pick | family programs | Reject count, shared. Zeroed in MAIN on DI\[109\]. |
| R\[54\] | spare |   | PLC already reads R\[51\] to R\[56\] for the HMI |
| R\[55\] | spare |   |   |
| R\[56\] | spare |   |   |

**Sheet: PR**

| Cell 7 position and vision registers |   |   |   |   |
|---|---|---|---|---|
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/11/26 K. Contreras |   |   |   |   |
| Register | Comment | Used by | Type | Value / notes |
| PR\[1\] | Home | GOHOME | Joint |   |
| PR\[2\] | Clear pos | GOCLEAR | Joint | Above and behind everything, out of camera view. OK to go to or from belt, nest A or nest B. |
| PR\[3\] | spare |   |   |   |
| PR\[11\] | Appr C212 | C212\_VPK | Tool offset, Cartesian | X0 Y0 Z-120 W0 P0 R0. Tool Z points down at the part, so minus Z is up. |
| PR\[12\] | spare |   |   |   |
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
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/11/26 K. Contreras |   |   |   |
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
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/11/26 K. Contreras |   |   |   |
| Program | What it does | Args | Notes |
| MAIN | Cycle loop. Waits for a part, reads recipe, calls the family program. |   |   |
| C212\_VPK | C212 family: snap, check, pick, place, rejects. One part per call. |   | UF1, UT1 |
| C240\_VPK | Deleted 6/2025, C240 dropped. Line left remarked in MAIN. |   |   |
| GOHOME | J move to PR\[1\] | none |   |
| GOCLEAR | J move to PR\[2\], FINE. Sets nothing. | none | Joint move, any frame |
| GR\_OPEN | Opens the fingers, waits for RI\[1\] up to 1.5 s, UALM\[3\] if it never makes | none |   |
| GR\_CLOSE | Closes the fingers, waits 0.35 s, returns. Does not check for a part. | none | Caller checks RI\[2\] |
| RECIRC | Pulses DO\[105\], waits for DI\[101\] to drop, returns. Counts nothing. | none | Arm must be clear first |

**Sheet: Recipes**

| Cell 7 recipes (GI\[1\]) |   |   |   |   |   |
|---|---|---|---|---|---|
| Hueco Reman  \|  Cell 7, FANUC M-10iD/12, R-30iB Plus, iRVision 2D  \|  last edit 3/11/26 K. Contreras |   |   |   |   |   |
| No. | Family | Parts | Vision process | Tray | Status |
| 1 | C212 | 212-L / 212-R | VP\_C212 | TD-212 | Running |
| 2 | C240 | 240-L / 240-R | (deleted) | TD-240 | Dropped 6/2025 |
| 3 | C318 | 318-L / 318-R | VP\_C318 | TD-318-L, TD-318-R | New. Number set in PLC 3/10/26 S. Martin |

## MAIN.LS

[Open the file](inputs/MAIN.LS) · LS file, 2 KB

```
/PROG  MAIN
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "CELL 7 MAIN";
PROG_SIZE	= 1014;
CREATE		= DATE 24-08-19  TIME 09:41:12;
MODIFIED	= DATE 26-01-22  TIME 14:11:52;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 40;
MEMORY_SIZE	= 1394;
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
   3:  !REV F 26-01-22 AW ;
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
  18:  WAIT DI[109:Reset counts]=OFF ;
  19:  LBL[2] ;
  20:  IF DI[101:Part at cam]=OFF,JMP LBL[1] ;
  21:   ;
  22:  !RECIPE CHANGE = EMPTY TRAYS ;
  23:  R[1:Recipe]=GI[1:Recipe] ;
  24:  IF R[1:Recipe]=R[2:Last recipe],JMP LBL[5] ;
  25:  R[11:LH tray count]=0 ;
  26:  R[12:RH tray count]=0 ;
  27:  R[2:Last recipe]=R[1:Recipe] ;
  28:  LBL[5:RUN FAMILY] ;
  29:  SELECT R[1:Recipe]=1,CALL C212_VPK ;
  30:  //       =2,CALL C240_VPK ;
  31:         ELSE,JMP LBL[900] ;
  32:  R[3:Cycle count]=R[3:Cycle count]+1 ;
  33:  JMP LBL[1] ;
  34:   ;
  35:  LBL[900:BAD RECIPE] ;
  36:  UALM[1] ;
  37:  JMP LBL[1] ;
  38:   ;
  39:  LBL[99:CYCLE STOP] ;
  40:  CALL GOHOME ;
/POS
/END
```

## TD-318\_tray\_print.pdf

[Open the file](inputs/TD-318_tray_print.pdf) · PDF, 12 KB

```
--- page 1 of 2 ---
PIN A
PIN B
1
2
3
4
5
6
7
8
9
10
11
12
105
175
175
175
780 PIN TO PIN
110
190
190
22  ROW 2 (POCKETS 5-8), ALL FOUR POCKETS, TOWARD PIN B
NOTES
1. DIMENSIONS IN MM, TO CENTER OF BORE SEAT,
    FROM PIN A. TOLERANCE +/-0.3.
2. POCKET NUMBERS ARE THE FILL ORDER.
3. POCKETS 5-8 HOLD THE PART TURNED 180 DEG
    FROM POCKETS 1-4 AND 9-12.
4. PARTS LOAD FACE UP, BORE ON SEAT.
5. SAME PIN BLOCKS AS TD-212, EITHER NEST.
6. LH HOUSINGS ONLY. TD-318-R IS OPPOSITE HAND.
7. TALLEST POST 118 ABOVE BASE PLATE.
8. MATL: 12 HDPE ON 6 ALUM BASE.
+X
+Y
TRAY AXES, 0,0 AT PIN A
HUECO REMAN   EL PASO, TX
TRAY, C318 CALIPER HSG, LH, 12 UP
DWG TD-318-L   REV B
DRAWN  A. SHAW  2/24/26
CHKD  J. HALL  2/26/26
SCALE 1:3.5   TOP VIEW
SHEET 1 OF 2

--- page 2 of 2 ---
PIN A
PIN B
1
2
3
4
5
6
7
8
9
10
11
12
150
175
175
175
780 PIN TO PIN
110
190
190
22  ROW 2 (POCKETS 5-8), ALL FOUR POCKETS, TOWARD PIN A
NOTES
1. DIMENSIONS IN MM, TO CENTER OF BORE SEAT,
    FROM PIN A. TOLERANCE +/-0.3.
2. POCKET NUMBERS ARE THE FILL ORDER.
3. POCKETS 5-8 HOLD THE PART TURNED 180 DEG
    FROM POCKETS 1-4 AND 9-12.
4. PARTS LOAD FACE UP, BORE ON SEAT.
5. SAME PIN BLOCKS AS TD-212, EITHER NEST.
6. RH HOUSINGS ONLY. TD-318-L IS OPPOSITE HAND.
7. TALLEST POST 118 ABOVE BASE PLATE.
8. MATL: 12 HDPE ON 6 ALUM BASE.
+X
+Y
TRAY AXES, 0,0 AT PIN A
HUECO REMAN   EL PASO, TX
TRAY, C318 CALIPER HSG, RH, 12 UP
DWG TD-318-R   REV B
DRAWN  A. SHAW  2/24/26
CHKD  J. HALL  2/26/26
SCALE 1:3.5   TOP VIEW
SHEET 2 OF 2
```

## VS-C318\_vision\_setup.pdf

[Open the file](inputs/VS-C318_vision_setup.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
VS-C318 rev A
Page 1
Vision setup sheet: VP_C318
Hueco Reman, Cell 7  |  Sheet VS-C318 rev A  |  K. Contreras, 3/11/26
Camera and process
Camera
Fixed over infeed belt, mono 1280 x 1024, 12 mm lens, view about 640 x 512 mm at
the belt
Calibration
CAL_C7, grid, 2/18/26, mean error 0.21 px. Not touched for C318.
Process
VP_C318, 2-D Single-View. Fixed frame offset, offset frame UF1. Overlap on. Process
threshold 60 for running (it was 40 for the trial).
Measurement Output
Tool
MES[1] = score, same as VP_C212
Ring light
On 0.40 s before the snap. The new zinc is shiny and the light needs the extra time to
come up.
Trial
3/11/26, 129 snaps, C318_snap_trial_031126.csv
Models
Model ID
Finds
Model origin
Part Z height
1
318-L, face up
Center of bore
41.5
2
318-R, face up
Center of bore
41.5
3
318-L or 318-R, face down. One model does both, it
cannot tell the hand and does not need to.
Center of bore
n/a, not picked
Reference picks, taught 3/11/26 (UF1, UT1)
Reference position was set for each ID with the part sitting where I taught the pick. Config N U T, 0, 0, 0 on all of
them.
X
Y
Z
W
P
R
318-L (ID 1)
318.6
247.3
41.5
180.0
0.0
-14.2
318-R (ID 2)
309.9
262.4
41.5
180.0
0.0
171.3
Pocket 1, taught 3/11/26 (UT1)
Frame
X
Y
Z
W
P
R
318-L, tray TD-318-L
UF2
105.0
110.0
31.5
180.0
0.0
90.0
318-R, tray TD-318-R
UF3
150.0
110.0
31.5
180.0
0.0
-90.0
Same C212 fingers. They grip on the bore boss, so the TCP is on the bore center and the tray print dimensions are
TCP positions as they stand. RH is gripped the other way round so the finger relief clears the bleeder, which is why
its R is flipped.

--- page 2 of 2 ---
VS-C318 rev A
Page 2
Clearances
Finger swing radius, open, on C318
96 mm from TCP
Guide rails, inside faces
Y = 10 and Y = 510 in UF1
Approach and depart height, C318
150 mm, belt and tray. C212 uses 120, the C318 tray posts are taller.
Payload
Schedule 3 is set for a C318 in the gripper
Belt view from above, 318-L at its reference position
guide rail Y=10
guide rail Y=510
camera view
318-L reference (318.6, 247.3)
+X  belt travel
+Y
UF1 0,0
```
