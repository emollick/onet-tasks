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
