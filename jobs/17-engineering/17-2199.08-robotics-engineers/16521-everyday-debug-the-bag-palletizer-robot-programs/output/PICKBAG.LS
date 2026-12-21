/PROG  PICKBAG
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "PICK FROM INFEED";
PROG_SIZE	= 902;
CREATE		= DATE 14-03-20  TIME 08:47:02;
MODIFIED	= DATE 26-07-15  TIME 15:00:00;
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
  14:  WAIT RI[2:GRIP IS CLOSED]=ON ;
  15:  $WAITTMOUT=200 ;
  16:  WAIT RI[3:BAG IN GRIP]=ON TIMEOUT,LBL[50] ;
  17:   ;
  18:L P[3:LIFT] 1200mm/sec CNT50    ;
  19:  DO[1:INFEED REL]=ON ;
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
