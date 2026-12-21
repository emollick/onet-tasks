# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DR2420W.LS

[Open the file](output/DR2420W.LS) · LS file, 13 KB

```
/PROG  DR2420W
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "41-2420-W DOOR";
PROG_SIZE	= 5386;
CREATE		= DATE 26-12-11  TIME 12:00:00;
MODIFIED	= DATE 26-12-11  TIME 12:00:00;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 66;
MEMORY_SIZE	= 5786;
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
   2:  !DR2420W  DOOR 41-2420-W REV B ;
   3:  !BEAD W, THEN BEAD D ;
   4:  !JOINTS ON BOTTOM RUNS ;
   5:  !Z SIMMONS 12/11/26 ;
   6:  !**************************** ;
   7:  UFRAME_NUM=3 ;
   8:  UTOOL_NUM=2 ;
   9:  PAYLOAD[2] ;
  10:  DO[12:SHOT REQUEST]=OFF ;
  11:J PR[1:HOME] 50% FINE ;
  12:  DO[13:CYCLE COMPLETE]=OFF ;
  13:  WAIT DI[23:VACUUM OK]=ON ;
  14:  WAIT DI[21:MIX HEAD READY]=ON ;
  15:  WAIT DI[22:SHOT ACTIVE]=OFF ;
  16:  !RECIPE 2 = WINDOW BEAD ;
  17:  GO[2:RECIPE]=2 ;
  18:  WAIT DI[25:RECIPE READY]=ON ;
  19:  DO[14:ROBOT CLEAR]=OFF ;
  20:  !BEAD W ;
  21:J P[1:W above in] 50% FINE ;
  22:  !CHECK READY AGAIN, IT CAN LAG ;
  23:  WAIT DI[25:RECIPE READY]=ON ;
  24:L P[2:W run-in] 500mm/sec FINE ;
  25:L P[3:W gun on] 160mm/sec CNT100    TB    .09sec,DO[12:SHOT REQUEST]=ON ;
  26:L P[4:W bottom] 160mm/sec CNT100 ;
  27:C P[5:W btm/latch via]    
    :  P[6:W btm/latch end] 160mm/sec CNT100 ;
  28:L P[7:W latch side] 160mm/sec CNT100 ;
  29:C P[8:W top/latch via]    
    :  P[9:W top/latch end] 160mm/sec CNT100 ;
  30:L P[10:W top] 160mm/sec CNT100 ;
  31:C P[11:W top/hinge via]    
    :  P[12:W top/hinge end] 160mm/sec CNT100 ;
  32:L P[13:W hinge side] 160mm/sec CNT100 ;
  33:C P[14:W btm/hinge via]    
    :  P[15:W btm/hinge end] 160mm/sec CNT100 ;
  34:L P[16:W gun off] 160mm/sec CNT100    TB    .06sec,DO[12:SHOT REQUEST]=OFF ;
  35:L P[17:W run-out] 160mm/sec CNT50 ;
  36:  !FOAM OFF, RECIPE 1 = DOOR BEAD ;
  37:  WAIT DI[22:SHOT ACTIVE]=OFF ;
  38:  GO[2:RECIPE]=1 ;
  39:L P[18:W above out] 500mm/sec FINE ;
  40:  !BEAD D ;
  41:J P[19:D above in] 50% FINE ;
  42:  WAIT DI[25:RECIPE READY]=ON ;
  43:L P[20:D run-in] 500mm/sec FINE ;
  44:L P[21:D gun on] 150mm/sec CNT100    TB    .09sec,DO[12:SHOT REQUEST]=ON ;
  45:L P[22:D bottom] 150mm/sec CNT100 ;
  46:C P[23:D btm/latch via]    
    :  P[24:D btm/latch end] 150mm/sec CNT100 ;
  47:L P[25:D latch low] 150mm/sec CNT100 ;
  48:C P[26:D jog 1 via]    
    :  P[27:D jog 1 end] 150mm/sec CNT100 ;
  49:L P[28:D jog lower] 150mm/sec CNT100 ;
  50:C P[29:D jog 2 via]    
    :  P[30:D jog 2 end] 150mm/sec CNT100 ;
  51:L P[31:D jog side] 150mm/sec CNT100 ;
  52:C P[32:D jog 3 via]    
    :  P[33:D jog 3 end] 150mm/sec CNT100 ;
  53:L P[34:D jog upper] 150mm/sec CNT100 ;
  54:C P[35:D jog 4 via]    
    :  P[36:D jog 4 end] 150mm/sec CNT100 ;
  55:L P[37:D latch high] 150mm/sec CNT100 ;
  56:C P[38:D top/latch via]    
    :  P[39:D top/latch end] 150mm/sec CNT100 ;
  57:L P[40:D top] 150mm/sec CNT100 ;
  58:C P[41:D top/hinge via]    
    :  P[42:D top/hinge end] 150mm/sec CNT100 ;
  59:L P[43:D hinge side] 150mm/sec CNT100 ;
  60:C P[44:D btm/hinge via]    
    :  P[45:D btm/hinge end] 150mm/sec CNT100 ;
  61:L P[46:D gun off] 150mm/sec CNT100    TB    .06sec,DO[12:SHOT REQUEST]=OFF ;
  62:L P[47:D run-out] 150mm/sec CNT50 ;
  63:L P[48:D above out] 500mm/sec FINE ;
  64:J PR[1:HOME] 50% FINE ;
  65:  DO[14:ROBOT CLEAR]=ON ;
  66:  DO[13:CYCLE COMPLETE]=ON ;
/POS
P[1:"W above in"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   317.500  mm,	Y =   232.175  mm,	Z =    80.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[2:"W run-in"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   317.500  mm,	Y =   232.175  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[3:"W gun on"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   317.500  mm,	Y =   257.175  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[4:"W bottom"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   317.500  mm,	Y =   371.475  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[5:"W btm/latch via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   324.939  mm,	Y =   389.436  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[6:"W btm/latch end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   342.900  mm,	Y =   396.875  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[7:"W latch side"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   495.300  mm,	Y =   396.875  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[8:"W top/latch via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   513.261  mm,	Y =   389.436  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[9:"W top/latch end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   520.700  mm,	Y =   371.475  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[10:"W top"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   520.700  mm,	Y =   142.875  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[11:"W top/hinge via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   513.261  mm,	Y =   124.914  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[12:"W top/hinge end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   495.300  mm,	Y =   117.475  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[13:"W hinge side"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   342.900  mm,	Y =   117.475  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[14:"W btm/hinge via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   324.939  mm,	Y =   124.914  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[15:"W btm/hinge end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   317.500  mm,	Y =   142.875  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[16:"W gun off"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   317.500  mm,	Y =   265.175  mm,	Z =     7.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[17:"W run-out"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   317.500  mm,	Y =   295.175  mm,	Z =    27.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[18:"W above out"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   317.500  mm,	Y =   295.175  mm,	Z =    80.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[19:"D above in"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   232.175  mm,	Z =    80.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[20:"D run-in"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   232.175  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[21:"D gun on"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   257.175  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[22:"D bottom"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   479.425  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[23:"D btm/latch via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    21.455  mm,	Y =   492.895  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[24:"D btm/latch end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    34.925  mm,	Y =   498.475  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[25:"D latch low"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   257.175  mm,	Y =   498.475  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[26:"D jog 1 via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   266.155  mm,	Y =   494.755  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[27:"D jog 1 end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   269.875  mm,	Y =   485.775  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[28:"D jog lower"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   269.875  mm,	Y =   479.425  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[29:"D jog 2 via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   273.595  mm,	Y =   470.445  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[30:"D jog 2 end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   282.575  mm,	Y =   466.725  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[31:"D jog side"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   333.375  mm,	Y =   466.725  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[32:"D jog 3 via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   342.355  mm,	Y =   470.445  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[33:"D jog 3 end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   346.075  mm,	Y =   479.425  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[34:"D jog upper"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   346.075  mm,	Y =   485.775  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[35:"D jog 4 via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   349.795  mm,	Y =   494.755  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[36:"D jog 4 end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   358.775  mm,	Y =   498.475  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[37:"D latch high"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   581.025  mm,	Y =   498.475  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[38:"D top/latch via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   594.495  mm,	Y =   492.895  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[39:"D top/latch end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   600.075  mm,	Y =   479.425  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[40:"D top"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   600.075  mm,	Y =    34.925  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[41:"D top/hinge via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   594.495  mm,	Y =    21.455  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[42:"D top/hinge end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   581.025  mm,	Y =    15.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[43:"D hinge side"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    34.925  mm,	Y =    15.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[44:"D btm/hinge via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    21.455  mm,	Y =    21.455  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[45:"D btm/hinge end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =    34.925  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[46:"D gun off"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   265.175  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[47:"D run-out"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   295.175  mm,	Z =    29.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[48:"D above out"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   295.175  mm,	Z =    80.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
/END
```

## PATH-DR2420W.xlsx

[Open the file](output/PATH-DR2420W.xlsx) · Excel workbook, 182 KB

**Sheet: Path sheet**

| PATH SHEET: CELL 3 GASKET DISPENSING |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Program |   | DR2420W |   |   |   | Sheet rev | A |   |
| Part / drawing rev |   | 41-2420-W Rev B |   |   |   | Date | 12/11/2026 |   |
| Description |   | Door, 24 x 20 wall mount, window |   |   |   | Written by | Z. Simmons |   |
| Frame / tool |   | UFRAME 3 / UTOOL 2 |   |   |   | Process spec | WI-GSK-07 Rev E |   |
| Travel height |   | Z 80 mm. Highest item in nest is the pushers at 52 mm. |   |   |   | Nozzle attitude | W 180, P 0, R 0 |   |
| BEADS |   |   |   |   |   |   |   |   |
| Bead | Recipe | Output g/s | Target g/m | Speed mm/s | Closed loop mm | Poured length mm (loop + 8) | Pour time s | Shot weight g (±10 %) |
| W | 2 | 1.2 | 7.5 | 160 | 921.6 | 929.6 | 5.81 | 6.972 |
| D | 1 | 2.1 | 14 | 150 | 2142.6 | 2150.6 | 14.3373 | 30.1084 |
| ROBOT TIME ESTIMATE |   |   |   |   |   |   |   |   |
| Recipe 1 to 2 at HOME, until RECIPE READY |   |   |   |   | 1.5 |   |   |   |
| HOME to above W run-in |   |   |   |   | 1.2 |   |   |   |
| Drop to bead height |   |   |   |   | 0.4 |   |   |   |
| Bead W with 25 mm run-in, to gun off |   |   |   |   | 5.9662 |   |   |   |
| Recipe 2 to 1, from W gun off (run-out, lift, move inside) |   |   |   |   | 1.5 |   |   |   |
| Drop to bead height |   |   |   |   | 0.4 |   |   |   |
| Bead D with 25 mm run-in and run-out (36.1 mm of path) |   |   |   |   | 14.7447 |   |   |   |
| Lift to travel height |   |   |   |   | 0.4 |   |   |   |
| Return to HOME |   |   |   |   | 1.2 |   |   |   |
| Total, s (limit 30) |   |   |   |   | 27.3109 |   |   |   |
| POINTS (UF3, mm) |   |   |   |   |   |   |   |   |
| Point | Comment | X | Y | Z | Motion | Speed | Term. | Output |
| P1 | W above in | 317.5 | 232.175 | 80 | J | 50% | FINE | Wait DI\[25\] ON |
| P2 | W run-in | 317.5 | 232.175 | 7.9 | L | 500mm/sec | FINE |   |
| P3 | W gun on | 317.5 | 257.175 | 7.9 | L | 160mm/sec | CNT100 | DO\[12\] ON, TB .09 s |
| P4 | W bottom | 317.5 | 371.475 | 7.9 | L | 160mm/sec | CNT100 |   |
| P5 | W btm/latch via | 324.939 | 389.436 | 7.9 | C via | 160mm/sec |   |   |
| P6 | W btm/latch end | 342.9 | 396.875 | 7.9 | C end | 160mm/sec | CNT100 |   |
| P7 | W latch side | 495.3 | 396.875 | 7.9 | L | 160mm/sec | CNT100 |   |
| P8 | W top/latch via | 513.261 | 389.436 | 7.9 | C via | 160mm/sec |   |   |
| P9 | W top/latch end | 520.7 | 371.475 | 7.9 | C end | 160mm/sec | CNT100 |   |
| P10 | W top | 520.7 | 142.875 | 7.9 | L | 160mm/sec | CNT100 |   |
| P11 | W top/hinge via | 513.261 | 124.914 | 7.9 | C via | 160mm/sec |   |   |
| P12 | W top/hinge end | 495.3 | 117.475 | 7.9 | C end | 160mm/sec | CNT100 |   |
| P13 | W hinge side | 342.9 | 117.475 | 7.9 | L | 160mm/sec | CNT100 |   |
| P14 | W btm/hinge via | 324.939 | 124.914 | 7.9 | C via | 160mm/sec |   |   |
| P15 | W btm/hinge end | 317.5 | 142.875 | 7.9 | C end | 160mm/sec | CNT100 |   |
| P16 | W gun off | 317.5 | 265.175 | 7.9 | L | 160mm/sec | CNT100 | DO\[12\] OFF, TB .06 s |
| P17 | W run-out | 317.5 | 295.175 | 27.9 | L | 160mm/sec | CNT50 | DI\[22\] OFF, GO\[2\]=1 |
| P18 | W above out | 317.5 | 295.175 | 80 | L | 500mm/sec | FINE |   |
| P19 | D above in | 15.875 | 232.175 | 80 | J | 50% | FINE | Wait DI\[25\] ON |
| P20 | D run-in | 15.875 | 232.175 | 9.9 | L | 500mm/sec | FINE |   |
| P21 | D gun on | 15.875 | 257.175 | 9.9 | L | 150mm/sec | CNT100 | DO\[12\] ON, TB .09 s |
| P22 | D bottom | 15.875 | 479.425 | 9.9 | L | 150mm/sec | CNT100 |   |
| P23 | D btm/latch via | 21.455 | 492.895 | 9.9 | C via | 150mm/sec |   |   |
| P24 | D btm/latch end | 34.925 | 498.475 | 9.9 | C end | 150mm/sec | CNT100 |   |
| P25 | D latch low | 257.175 | 498.475 | 9.9 | L | 150mm/sec | CNT100 |   |
| P26 | D jog 1 via | 266.155 | 494.755 | 9.9 | C via | 150mm/sec |   |   |
| P27 | D jog 1 end | 269.875 | 485.775 | 9.9 | C end | 150mm/sec | CNT100 |   |
| P28 | D jog lower | 269.875 | 479.425 | 9.9 | L | 150mm/sec | CNT100 |   |
| P29 | D jog 2 via | 273.595 | 470.445 | 9.9 | C via | 150mm/sec |   |   |
| P30 | D jog 2 end | 282.575 | 466.725 | 9.9 | C end | 150mm/sec | CNT100 |   |
| P31 | D jog side | 333.375 | 466.725 | 9.9 | L | 150mm/sec | CNT100 |   |
| P32 | D jog 3 via | 342.355 | 470.445 | 9.9 | C via | 150mm/sec |   |   |
| P33 | D jog 3 end | 346.075 | 479.425 | 9.9 | C end | 150mm/sec | CNT100 |   |
| P34 | D jog upper | 346.075 | 485.775 | 9.9 | L | 150mm/sec | CNT100 |   |
| P35 | D jog 4 via | 349.795 | 494.755 | 9.9 | C via | 150mm/sec |   |   |
| P36 | D jog 4 end | 358.775 | 498.475 | 9.9 | C end | 150mm/sec | CNT100 |   |
| P37 | D latch high | 581.025 | 498.475 | 9.9 | L | 150mm/sec | CNT100 |   |

… (21 more rows in the original file)

**Sheet: Plot**

(empty)
