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
