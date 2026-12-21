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
