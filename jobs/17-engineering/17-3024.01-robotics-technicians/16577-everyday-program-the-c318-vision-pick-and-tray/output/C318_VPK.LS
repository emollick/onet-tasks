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
