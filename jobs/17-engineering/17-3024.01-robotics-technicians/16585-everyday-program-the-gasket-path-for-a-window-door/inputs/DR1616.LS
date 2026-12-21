/PROG  DR1616
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "41-1616-00 DOOR";
PROG_SIZE	= 2306;
CREATE		= DATE 25-03-11  TIME 09:12:40;
MODIFIED	= DATE 25-08-19  TIME 15:41:06;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 35;
MEMORY_SIZE	= 2706;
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
   1:  !**************************** ;
   2:  !DR1616  DOOR 41-1616-00 REV D ;
   3:  !BEAD D ONLY. JOINT ON BOTTOM RUN ;
   4:  !J MARSHALL 3/11/25 ;
   5:  !**************************** ;
   6:  UFRAME_NUM=3 ;
   7:  UTOOL_NUM=2 ;
   8:  PAYLOAD[2] ;
   9:  DO[12:SHOT REQUEST]=OFF ;
  10:J PR[1:HOME] 50% FINE ;
  11:  DO[13:CYCLE COMPLETE]=OFF ;
  12:  WAIT DI[23:VACUUM OK]=ON ;
  13:  WAIT DI[21:MIX HEAD READY]=ON ;
  14:  !RECIPE 1 = DOOR BEAD ;
  15:  GO[2:RECIPE]=1 ;
  16:  WAIT DI[25:RECIPE READY]=ON ;
  17:  DO[14:ROBOT CLEAR]=OFF ;
  18:  !BEAD D ;
  19:J P[1:D above in] 50% FINE ;
  20:L P[2:D run-in] 500mm/sec FINE ;
  21:L P[3:D gun on] 150mm/sec CNT100    TB    .09sec,DO[12:SHOT REQUEST]=ON ;
  22:L P[4:bottom] 150mm/sec CNT100 ;
  23:C P[5:btm/latch via]    
    :  P[6:btm/latch end] 150mm/sec CNT100 ;
  24:L P[7:latch side] 150mm/sec CNT100 ;
  25:C P[8:top/latch via]    
    :  P[9:top/latch end] 150mm/sec CNT100 ;
  26:L P[10:top] 150mm/sec CNT100 ;
  27:C P[11:top/hinge via]    
    :  P[12:top/hinge end] 150mm/sec CNT100 ;
  28:L P[13:hinge side] 150mm/sec CNT100 ;
  29:C P[14:btm/hinge via]    
    :  P[15:btm/hinge end] 150mm/sec CNT100 ;
  30:L P[16:D gun off] 150mm/sec CNT100    TB    .06sec,DO[12:SHOT REQUEST]=OFF ;
  31:L P[17:D run-out] 150mm/sec CNT50 ;
  32:L P[18:D above out] 500mm/sec CNT50 ;
  33:J PR[1:HOME] 50% FINE ;
  34:  DO[14:ROBOT CLEAR]=ON ;
  35:  DO[13:CYCLE COMPLETE]=ON ;
/POS
P[1:"D above in"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   181.375  mm,	Z =    80.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[2:"D run-in"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   181.375  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[3:"D gun on"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   206.375  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[4:"bottom"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   377.825  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[5:"btm/latch via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    21.455  mm,	Y =   391.295  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[6:"btm/latch end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    34.925  mm,	Y =   396.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[7:"latch side"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   377.825  mm,	Y =   396.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[8:"top/latch via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   391.295  mm,	Y =   391.295  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[9:"top/latch end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   396.875  mm,	Y =   377.825  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[10:"top"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   396.875  mm,	Y =    34.925  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[11:"top/hinge via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   391.295  mm,	Y =    21.455  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[12:"top/hinge end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   377.825  mm,	Y =    15.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[13:"hinge side"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    34.925  mm,	Y =    15.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[14:"btm/hinge via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    21.455  mm,	Y =    21.455  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[15:"btm/hinge end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =    34.925  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[16:"D gun off"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   214.375  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[17:"D run-out"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   244.375  mm,	Z =    29.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[18:"D above out"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   244.375  mm,	Z =    80.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
/END
