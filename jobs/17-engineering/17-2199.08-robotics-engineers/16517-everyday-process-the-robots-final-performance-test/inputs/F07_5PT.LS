/PROG  F07_5PT
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "ISO 5PT AP/RP";
PROG_SIZE	= 1184;
CREATE		= DATE 19-02-11  TIME 09:14:22;
MODIFIED	= DATE 26-04-14  TIME 08:31:06;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 35;
MEMORY_SIZE	= 1580;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !F-07 five point, stand 2 ;
   2:  !UT1 = SMR center on 50 kg fixture ;
   3:  !Cube 1000, plane C1-C2-C7-C8 ;
   4:  UFRAME_NUM=0 ;
   5:  UTOOL_NUM=1 ;
   6:  PAYLOAD[1] ;
   7:  OVERRIDE=100% ;
   8:  DO[101]=OFF ;
   9:  R[1:CYCLE]=0 ;
  10:J P[1] 100% FINE    ;
  11:  WAIT   1.00(sec) ;
  12:  LBL[10] ;
  13:  R[1:CYCLE]=R[1:CYCLE]+1 ;
  14:J P[5] 100% FINE    ;
  15:  DO[101]=ON ;
  16:  WAIT   2.00(sec) ;
  17:  DO[101]=OFF ;
  18:J P[4] 100% FINE    ;
  19:  DO[101]=ON ;
  20:  WAIT   2.00(sec) ;
  21:  DO[101]=OFF ;
  22:J P[3] 100% FINE    ;
  23:  DO[101]=ON ;
  24:  WAIT   2.00(sec) ;
  25:  DO[101]=OFF ;
  26:J P[2] 100% FINE    ;
  27:  DO[101]=ON ;
  28:  WAIT   2.00(sec) ;
  29:  DO[101]=OFF ;
  30:J P[1] 100% FINE    ;
  31:  DO[101]=ON ;
  32:  WAIT   2.00(sec) ;
  33:  DO[101]=OFF ;
  34:  IF R[1:CYCLE]<R[10:CYC TO RUN],JMP LBL[10] ;
  35:  END ;
/POS
P[1]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  1250.000  mm,	Y =     0.000  mm,	Z =  -100.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[2]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  1650.000  mm,	Y =  -400.000  mm,	Z =   300.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[3]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  1650.000  mm,	Y =   400.000  mm,	Z =   300.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[4]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   850.000  mm,	Y =   400.000  mm,	Z =  -500.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[5]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   850.000  mm,	Y =  -400.000  mm,	Z =  -500.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
/END
