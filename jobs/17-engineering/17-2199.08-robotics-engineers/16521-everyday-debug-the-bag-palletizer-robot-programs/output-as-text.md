# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CALCPLC.LS

[Open the file](output/CALCPLC.LS) · LS file, 2 KB

```
/PROG  CALCPLC
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "PLACE POS CALC";
PROG_SIZE	= 1427;
CREATE		= DATE 14-03-19  TIME 13:05:18;
MODIFIED	= DATE 26-07-15  TIME 15:00:00;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 41;
MEMORY_SIZE	= 1837;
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
   1:  !PLACE POSITION FROM BAG COUNT ;
   2:  !R11 = BAGS ALREADY ON PALLET ;
   3:  R[8:LAYER]=R[11:CUR CNT] DIV R[2:BAGS PER LYR] ;
   4:  R[9:SLOT]=R[11:CUR CNT] MOD R[2:BAGS PER LYR] ;
   5:  R[9:SLOT]=R[9:SLOT]+1 ;
   6:  R[10:FLIP LYR]=R[8:LAYER] MOD 2 ;
   7:   ;
   8:  !SLOT TABLE 50LB=PR11-15 ;
   9:  !           25LB=PR21-28 ;
  10:  R[33:TBL INDEX]=R[16:SLOT TBL BASE]+R[9:SLOT] ;
  11:  PR[5:PLACE]=PR[R[33:TBL INDEX]] ;
  12:  R[37:LEAD IN]=75 ;
  13:  IF R[10:FLIP LYR]=0,JMP LBL[10] ;
  14:   ;
  15:  !EVERY 2ND LYR SPUN 180 ;
  16:  !ABOUT CENTER OF PALLET ;
  17:  PR[5,1:PLACE]=R[14:PAL X MM]-PR[5,1:PLACE] ;
  18:  PR[5,2:PLACE]=R[15:PAL Y MM]-PR[5,2:PLACE] ;
  19:  R[35:ROT]=PR[5,6:PLACE] ;
  20:  R[35:ROT]=R[35:ROT]+180 ;
  21:  IF R[35:ROT]<=180,JMP LBL[5] ;
  22:  R[35:ROT]=R[35:ROT]-360 ;
  23:  LBL[5] ;
  24:  PR[5,6:PLACE]=R[35:ROT] ;
  25:  R[37:LEAD IN]=(-75) ;
  26:   ;
  27:  LBL[10] ;
  28:  !HEIGHT ;
  29:  R[34:LAYER Z]=R[8:LAYER]*R[4:BAG HT MM] ;
  30:  PR[5,3:PLACE]=R[34:LAYER Z]+R[12:DROP HT] ;
  31:   ;
  32:  !COME IN AWAY FROM BAGS ;
  33:  !ALREADY DOWN, LEAVE STRAIGHT UP ;
  34:  PR[6:APPROACH]=PR[5:PLACE] ;
  35:  PR[6,1:APPROACH]=PR[5,1:PLACE]+R[37:LEAD IN] ;
  36:  PR[6,2:APPROACH]=PR[5,2:PLACE]+R[37:LEAD IN] ;
  37:  PR[6,3:APPROACH]=PR[5,3:PLACE]+250 ;
  38:  PR[7:OVER PAL]=PR[6:APPROACH] ;
  39:  PR[7,3:OVER PAL]=R[17:TRAVEL Z] ;
  40:  PR[8:RETREAT]=PR[5:PLACE] ;
  41:  PR[8,3:RETREAT]=PR[5,3:PLACE]+300 ;
/POS
/END
```

## Palletizer change list.pdf

[Open the file](output/Palletizer%20change%20list.pdf) · PDF, 9 KB

```
--- page 1 of 2 ---
Page 1 of 2
Musselshell Pulse bag palletizer: program changes
Cell YBS-1147  |  PALMAIN, CALCPLC, PICKBAG, PLACEBAG  |  For the Friday, July 17, 2026 visit
Six things were wrong, spread across all four programs. Five match complaints in the log. The sixth (no. 2) had not
shown up yet because the 25s never got past bag 6. No speeds, taught points, slot positions or stored registers were
changed. I stepped the old and new programs through a desk simulation. The old ones reproduce the layer, pallet, count
and infeed faults in the log. The new ones fill 50 and 96 on both pallets to the sheet pattern. It checks logic, not motion,
so no. 3 rests on the program and what Tuan described. Nothing here has been run on a robot.
What changed
Program and
line
What was wrong
Was / now
Their complaint
1
CALCPLC
line 3
Layer was figured on 5 bags for both
sizes. On 25s, bag 6 was treated as layer
2: up one layer and spun 180, which puts
it over #3.
WAS R[8]=R[11] DIV 5
NOW R[8]=R[11] DIV
R[2:BAGS PER LYR]
25s: #6 came in high, turned
around, set down on #3 (7/13
twice, 7/14)
2
PALMAIN
new line 34
The 25 lb recipe never set bag height, so
it kept the 50 lb 118 mm. Sheet says 94.
Every layer would drop from 24 mm
higher than the last: 264 mm (over 10 in)
too high by layer 12.
WAS (no line)
NOW R[4:BAG HT MM]=94
None yet. This is the one that
would have bitten you on the
25s after layer 1.
3
PLACEBAG
line 16
CNT100 at the drop point. The robot
never got there, so the forks opened while
it was still moving in from the approach
corner.
WAS L PR[5:PLACE]
900mm/sec CNT100
NOW L PR[5:PLACE]
900mm/sec FINE
Bags an inch or two toward the
corner it comes from, cocked,
other way on the next layer. All
the squaring up (7/9 to 7/14)
4
PICKBAG
was line 14,
now line 19
Next bag was called as the forks closed,
while they were still down in the rollers.
Now it is called after the lift, as the sheet
says.
WAS DO[1:INFEED REL]=ON
before the grip check
NOW same line, right
after L P[3:LIFT]
Next bag bumped the forks;
NO BAG IN GRIP (7/9 twice,
7/10)
5
PALMAIN
was line 69,
now line 70
The "is B full" check looked at A's count.
A full made B look full; A not full meant B
never looked full.
WAS IF R[6:CNT PAL A]>=
R[13],JMP LBL[110]
NOW IF R[7:CNT PAL B]>=
R[13],JMP LBL[110]
Beacon with an empty pallet on
B (7/9). B kept going after 50
(7/10 twice)
6
PALMAIN
lines 93-98 out
PLACEBAG
lines 20-26 in
Bag was counted before it was placed.
Stop with a bag in the forks, restart from
the top, and that bag went one spot too
far. The count is now in PLACEBAG, right
after the forks open and before the robot
leaves, so a stop on the way out is right
too.
WAS R[6] or R[7] +1,
then CALL PLACEBAG
NOW +1 after WAIT
RI[1:GRIP IS OPEN]=ON
Bag one spot over, left a hole;
49 bags on a count of 50 (7/10)
Left alone, but you should know
•
Cycle time. All of Dennis's speeds are still in. No. 3 adds a brief full stop at each drop. No. 4 should cost nothing,
since the next bag rolls in while the robot is at the pallet.
•
Robot sitting with no beacon after someone takes a bag off the pick rollers. DO[1] stays on once it has called a
bag, and the infeed needs an off-to-on. If that bag is lifted off by hand, as at a size change, the robot waits for good.
Turn DO[1] off on the I/O screen and it will call again. Nobody has logged this, so I did not change it. The fix would be
a new line after PALMAIN line 7, DO[1:INFEED REL]=OFF.
•
The short pallet from 7/10. Tuan counted 49 bags on it. Worth asking Beverly whether it was topped up before it
shipped.

--- page 2 of 2 ---
Page 2 of 2
What order to try things in
Before you load
•
Keep Tuesday's files in their own folder. They are the only way back to how it was.
•
Clean off both pallets and the forks, and set empties on both sides. On Tuesday, A was left with six 25s on it and R[6]
at 6.
•
Abort all, then load all four together. The count moved from one program to another, so a mix of old and new
counts every bag twice or not at all. Check: PALMAIN has 113 lines, PLACEBAG line 16 says FINE. Header dates
are 7/15/26; Dennis's are 7/8/26.
In T1
1. Zero the counts. Set the bag switch to match R[1] (1 = 50 lb, 2 = 25 lb; it was 2 on Tuesday). END RUN on, press
both CLEAR buttons, run PALMAIN from line 1. It should go home, zero R[6] and R[7], and stop without picking.
2. 50s on A, six bags. Take any leftover 25 off the pick rollers, put the 50 lb end stop and guides in, switch to 50, END
RUN off. If it sits at home and will not call a bag, turn DO[1] off (see page 1). Once the robot goes in to pick, DO[1]
should stay off until the forks have lifted. R[6] should go up when the forks open, not before. Bag 6 starts layer 2,
spun 180.
3. Stop and restart, bags 7 and 8. E-stop with bag 7 in the forks, jog clear, abort, run from line 1. R[6] should still be 6
and the bag should go where it was headed. Then e-stop on the way up after bag 8 is let go and restart the same
way. R[6] should be 8 and the next bag is #9 (layer 2, slot 4).
4. Pallet swap, no stacking needed. END RUN on and let it stop. Clear off both pallets and set empties. On the DATA
screen set R[6]=50 and R[7]=0, END RUN off, run. It should go to B and lay one bag on the deck. END RUN on, let it
stop, take the bag off. Now set R[7]=50 as well, END RUN off, run: beacon on, no pick. Press CLEAR A: beacon off
and it goes to A. Only type in 0 or a full count. Anything in between on an empty pallet drops the bag from up in the
air. When done, END RUN on, empties on, and zero both as in step 1.
In Auto, 50s
5. This is the real test of no. 3. T1 is slow enough to hide the old problem, so good placement in T1 proves little. Start
at low override and work up to 100%. Two layers should go down with no squaring up. Let A fill and watch it move to
B by itself. If there is time, let B reach 50 and go back to A.
25s
6. Change over the way the sheet says (section 8, item 3). After you take the last 50 off the pick rollers, turn DO[1] off
if the robot does not call a bag.
7. T1, nine bags on A. R[4] should read 94. Watch bag 6 (beside #5, same height) and bag 9 (first of layer 2, spun).
8. Auto, a full pallet. Low override through layer 2, then 100%. It should stop at 96, light the green light and go to B for
the next bag. Check the drop height again around layer 6 and layer 12; it should still be 60 mm.
Numbers to check against
Read these while the robot is carrying the bag. They change to the next bag soon after it lets go. Same for A and B.
Size
Bag
R[8] layer
R[9] slot
PR[5] X
Y
Z
R
50 lb
1
0
1
203
305
60
90
50 lb
6
1
1
1016
711
178
-90
50 lb
50
9
5
305
203
1122
0
25 lb
6
0
6
457
762
60
-90
25 lb
9
1
1
1067
762
154
-90
25 lb
17
2
1
152
254
248
90
25 lb
96
11
8
152
254
1094
90
For Tuan and Evelyn: before restarting from the top after an abort, check that the count matches the bags on the pallet.
If the stop hits in the instant the forks are opening, the count can still miss that bag.
```

## PALMAIN.LS

[Open the file](output/PALMAIN.LS) · LS file, 4 KB

```
/PROG  PALMAIN
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "PALLETIZE MAIN";
PROG_SIZE	= 2782;
CREATE		= DATE 14-03-19  TIME 10:22:40;
MODIFIED	= DATE 26-07-15  TIME 15:00:00;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 113;
MEMORY_SIZE	= 3192;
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
   1:  !PALLETIZER MAIN ;
   2:  !RCP 1=50LB 5/LYR   2=25LB 8/LYR ;
   3:  !PAL B + 25LB ADDED 7/8/26 DE ;
   4:  UTOOL_NUM=1 ;
   5:  UFRAME_NUM=1 ;
   6:  PAYLOAD[1] ;
   7:  DO[5:PAL REQ BCN]=OFF ;
   8:J PR[1:HOME] 25% FINE    ;
   9:   ;
  10:  !READ RECIPE SWITCH ;
  11:  R[30:NEW RCP]=1 ;
  12:  IF DI[8:25LB SELECT]=OFF,JMP LBL[4] ;
  13:  R[30:NEW RCP]=2 ;
  14:  LBL[4] ;
  15:  IF R[30:NEW RCP]=R[1:RCP NUM],JMP LBL[5] ;
  16:  R[31:BAGS ON FLOOR]=R[6:CNT PAL A]+R[7:CNT PAL B] ;
  17:  IF R[31:BAGS ON FLOOR]>0,JMP LBL[90] ;
  18:  LBL[5] ;
  19:  R[1:RCP NUM]=R[30:NEW RCP] ;
  20:  SELECT R[1:RCP NUM]=1,JMP LBL[11] ;
  21:         =2,JMP LBL[12] ;
  22:         ELSE,JMP LBL[91] ;
  23:   ;
  24:  LBL[11:50LB] ;
  25:  R[2:BAGS PER LYR]=5 ;
  26:  R[3:LYRS PER PAL]=10 ;
  27:  R[4:BAG HT MM]=118 ;
  28:  R[16:SLOT TBL BASE]=10 ;
  29:  JMP LBL[13] ;
  30:   ;
  31:  LBL[12:25LB] ;
  32:  R[2:BAGS PER LYR]=8 ;
  33:  R[3:LYRS PER PAL]=12 ;
  34:  R[4:BAG HT MM]=94 ;
  35:  R[16:SLOT TBL BASE]=20 ;
  36:  LBL[13] ;
  37:  R[13:BAGS PER PAL]=R[2:BAGS PER LYR]*R[3:LYRS PER PAL] ;
  38:   ;
  39:  LBL[100:NEXT BAG] ;
  40:  !PALLET CLEAR BUTTONS ;
  41:  IF DI[4:PAL A CLR PB]=OFF,JMP LBL[101] ;
  42:  IF DI[2:PAL A PRES]=OFF,JMP LBL[101] ;
  43:  R[6:CNT PAL A]=0 ;
  44:  DO[2:PAL A FULL LT]=OFF ;
  45:  DO[6:CLR A ACK]=PULSE,0.5sec ;
  46:  LBL[101] ;
  47:  IF DI[5:PAL B CLR PB]=OFF,JMP LBL[102] ;
  48:  IF DI[3:PAL B PRES]=OFF,JMP LBL[102] ;
  49:  R[7:CNT PAL B]=0 ;
  50:  DO[3:PAL B FULL LT]=OFF ;
  51:  DO[7:CLR B ACK]=PULSE,0.5sec ;
  52:  LBL[102] ;
  53:  IF DI[9:END RUN SS]=ON,JMP LBL[900] ;
  54:   ;
  55:  !STAY ON ACTIVE PAL TIL FULL ;
  56:  !THEN TRY THE OTHER ONE ;
  57:  R[32:PAL TRIES]=0 ;
  58:  IF R[5:ACTIVE PAL]=2,JMP LBL[120] ;
  59:  LBL[110:TRY A] ;
  60:  R[32:PAL TRIES]=R[32:PAL TRIES]+1 ;
  61:  IF R[32:PAL TRIES]>2,JMP LBL[140] ;
  62:  IF R[6:CNT PAL A]>=R[13:BAGS PER PAL],JMP LBL[120] ;
  63:  IF DI[2:PAL A PRES]=OFF,JMP LBL[120] ;
  64:  R[5:ACTIVE PAL]=1 ;
  65:  R[11:CUR CNT]=R[6:CNT PAL A] ;
  66:  JMP LBL[130] ;
  67:  LBL[120:TRY B] ;
  68:  R[32:PAL TRIES]=R[32:PAL TRIES]+1 ;
  69:  IF R[32:PAL TRIES]>2,JMP LBL[140] ;
  70:  IF R[7:CNT PAL B]>=R[13:BAGS PER PAL],JMP LBL[110] ;
  71:  IF DI[3:PAL B PRES]=OFF,JMP LBL[110] ;
  72:  R[5:ACTIVE PAL]=2 ;
  73:  R[11:CUR CNT]=R[7:CNT PAL B] ;
  74:  JMP LBL[130] ;
  75:   ;
  76:  LBL[140:NO PALLET] ;
  77:  DO[5:PAL REQ BCN]=ON ;
  78:  WAIT    .50(sec) ;
  79:  JMP LBL[100] ;
  80:   ;
  81:  LBL[130:RUN A BAG] ;
  82:  DO[5:PAL REQ BCN]=OFF ;
  83:  CALL CALCPLC ;
  84:  !BAG STILL IN GRIP ON RESTART ;
  85:  IF RI[3:BAG IN GRIP]=ON,JMP LBL[135] ;
  86:  IF DI[1:BAG AT PICK]=ON,JMP LBL[132] ;
  87:  DO[1:INFEED REL]=ON ;
  88:  WAIT    .10(sec) ;
  89:  JMP LBL[100] ;
  90:  LBL[132] ;
  91:  CALL PICKBAG ;
  92:  IF RI[3:BAG IN GRIP]=OFF,JMP LBL[100] ;
  93:  LBL[135] ;
  94:  CALL PLACEBAG ;
  95:  R[21:TOTAL BAGS]=R[21:TOTAL BAGS]+1 ;
  96:   ;
  97:  !FULL LIGHTS ;
  98:  IF R[6:CNT PAL A]<R[13:BAGS PER PAL],JMP LBL[138] ;
  99:  DO[2:PAL A FULL LT]=ON ;
 100:  LBL[138] ;
 101:  IF R[7:CNT PAL B]<R[13:BAGS PER PAL],JMP LBL[100] ;
 102:  DO[3:PAL B FULL LT]=ON ;
 103:  JMP LBL[100] ;
 104:   ;
 105:  LBL[90:CHANGEOVER] ;
 106:  UALM[1] ;
 107:  ABORT ;
 108:  LBL[91:BAD RECIPE] ;
 109:  UALM[3] ;
 110:  ABORT ;
 111:   ;
 112:  LBL[900:END RUN] ;
 113:J PR[1:HOME] 25% FINE    ;
/POS
/END
```

## PICKBAG.LS

[Open the file](output/PICKBAG.LS) · LS file, 2 KB

```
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
```

## PLACEBAG.LS

[Open the file](output/PLACEBAG.LS) · LS file, 1 KB

```
/PROG  PLACEBAG
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "PLACE ON PALLET";
PROG_SIZE	= 827;
CREATE		= DATE 14-03-20  TIME 09:31:26;
MODIFIED	= DATE 26-07-15  TIME 15:00:00;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 29;
MEMORY_SIZE	= 1237;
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
   1:  !PLACE BAG - PAL A=UF2 PAL B=UF3 ;
   2:  UTOOL_NUM=1 ;
   3:  R[36:PAL UFRAME]=R[5:ACTIVE PAL]+1 ;
   4:  UFRAME_NUM=R[36:PAL UFRAME] ;
   5:   ;
   6:  !LIGHT CURTAIN CLEAR ;
   7:  IF R[5:ACTIVE PAL]=2,JMP LBL[10] ;
   8:  WAIT DI[6:ZONE A CLEAR]=ON ;
   9:  JMP LBL[20] ;
  10:  LBL[10] ;
  11:  WAIT DI[7:ZONE B CLEAR]=ON ;
  12:  LBL[20] ;
  13:   ;
  14:J PR[7:OVER PAL] 100% CNT80    ;
  15:L PR[6:APPROACH] 1800mm/sec CNT40    ;
  16:L PR[5:PLACE] 900mm/sec FINE    ;
  17:  RO[2:GRIP CLOSE]=OFF ;
  18:  RO[1:GRIP OPEN]=ON ;
  19:  WAIT RI[1:GRIP IS OPEN]=ON ;
  20:  !COUNT BAG ONCE IT IS LET GO ;
  21:  IF R[5:ACTIVE PAL]=2,JMP LBL[30] ;
  22:  R[6:CNT PAL A]=R[6:CNT PAL A]+1 ;
  23:  JMP LBL[40] ;
  24:  LBL[30] ;
  25:  R[7:CNT PAL B]=R[7:CNT PAL B]+1 ;
  26:  LBL[40] ;
  27:   ;
  28:L PR[8:RETREAT] 1800mm/sec CNT60    ;
  29:J PR[7:OVER PAL] 100% CNT100    ;
/POS
/END
```
