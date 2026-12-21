(* =====================================================================
   PROGRAM      : PRG_HoistCtl
   PROJECT      : VD-2614  Scenery Hoist SH-4 controls retrofit
   CLIENT       : Knickerbocker Opera Association, Stage Automation & Controls
   AUTHOR       : K. Austin, Varick & Dunne Motion Systems PLLC
   REVISION     : B   2026-07-02   ISSUED FOR RELEASE TO PANEL SHOP
                  A   2026-06-05   issued for owner comment
   TASK         : MainTask, cyclic 20 ms
   LANGUAGE     : IEC 61131-3 Structured Text
   NOTES        : Position 0.00 ft = stage deck, positive up, bottom of piece.
                  E-stop, final limits and STO act through the safety
                  controller SC1. They are monitored here, not performed here.
   ===================================================================== *)

TYPE ST_Cue : STRUCT
    sName    : STRING(8);
    rStart   : REAL;      (* ft        *)
    rEnd     : REAL;      (* ft        *)
    rPayload : REAL;      (* lb        *)
    rVel     : REAL;      (* ft/min    *)
    rAcc     : REAL;      (* ft/s2     *)
    rDec     : REAL;      (* ft/s2     *)
END_STRUCT
END_TYPE

PROGRAM PRG_HoistCtl
VAR_INPUT
    (* digital inputs, card DI-1, see IO list VD-2614-IO *)
    xEstopOK    AT %IX0.0 : BOOL;   (* SC1 monitor, 1 = chain healthy      *)
    xFinalUpOK  AT %IX0.1 : BOOL;   (* LS1 NC, 1 = not at final limit      *)
    xFinalDnOK  AT %IX0.2 : BOOL;   (* LS2 NC, 1 = not at final limit      *)
    xBrk1Open   AT %IX0.3 : BOOL;   (* B1 microswitch, 1 = released        *)
    xBrk2Open   AT %IX0.4 : BOOL;   (* B2 microswitch, 1 = released        *)
    xDrvReady   AT %IX0.5 : BOOL;   (* drive ready relay                   *)
    xSlackSw    AT %IX0.6 : BOOL;   (* LS3 slack rope switch, 1 = slack    *)
    xGoPB       AT %IX0.7 : BOOL;   (* console GO                          *)
    xStopPB     AT %IX1.0 : BOOL;   (* console STOP, NC, 1 = not pressed   *)
    xResetPB    AT %IX1.1 : BOOL;   (* console fault reset                 *)
    xEnableDM   AT %IX1.2 : BOOL;   (* operator dead-man, 1 = held         *)
    xPhaseOK    AT %IX1.3 : BOOL;   (* phase monitor                       *)
    xResTempOK  AT %IX1.4 : BOOL;   (* braking resistor thermostat, NC     *)
    (* analog and fieldbus *)
    iLoadRaw    AT %IW64  : INT;    (* AI-1 ch0, 4-20 mA = 0..27648        *)
    diDrumPos   AT %ID72  : DINT;   (* drum absolute encoder, counts       *)
    wDrvStatus  AT %IW80  : WORD;   (* drive status word                   *)
    iDrvSpeed   AT %IW82  : INT;    (* drive actual speed, rpm             *)
    stCueIn     : ST_Cue;           (* loaded from the cue file by HMI     *)
END_VAR

VAR_IN_OUT
    bCueLoaded  : BOOL;             (* set by HMI, cleared at end of cue   *)
END_VAR

VAR_OUTPUT
    xBrk1       AT %QX0.0 : BOOL;   (* to SC1 gate, KB1, 1 = release       *)
    xBrk2       AT %QX0.1 : BOOL;   (* to SC1 gate, KB2, 1 = release       *)
    xDrvRun     AT %QX0.2 : BOOL;
    xFaultLamp  AT %QX0.3 : BOOL;
    xMovingLamp AT %QX0.4 : BOOL;
    xAtTrim     AT %QX0.5 : BOOL;
    rDrvVel     : REAL;             (* fieldbus: speed limit, ft/min       *)
    rDrvTarget  : REAL;             (* fieldbus: target position, ft       *)
    rDrvAcc     : REAL;             (* fieldbus: accel, ft/s2              *)
    rDrvDec     : REAL;             (* fieldbus: decel, ft/s2              *)
END_VAR

VAR CONSTANT
    cVMAX        : REAL := 200.0;       (* ft/min                          *)
    cOVSPD       : REAL := 230.0;       (* ft/min, 115 % of 200            *)
    cCREEP       : REAL := 20.0;        (* ft/min                          *)
    cSLOWDN      : REAL := 4.0;         (* ft, v*(v/a + ts)/2 at 200 fpm   *)
    cSOFT_HI     : REAL := 44.0;        (* ft                              *)
    cSOFT_LO     : REAL := 1.0;         (* ft                              *)
    cOVLD_LB     : REAL := 2574.0;      (* 110 % of 2340 lb gross          *)
    cSLACK_LB    : REAL := 200.0;       (* lb, batten alone is 340         *)
    cLOAD_SPAN   : REAL := 4000.0;      (* lb at 20 mA                     *)
    cFT_PER_CNT  : REAL := 0.000383495; (* 3.14159 ft / 8192 counts        *)
    cFPM_PER_RPM : REAL := 0.103342;    (* 3.14159 / 30.40                 *)
    cTRIM_TOL    : REAL := 0.02;        (* ft                              *)
END_VAR

VAR
    eState      : INT := 0;   (* 0 IDLE 10 READY 20 START 30 OPENBRK
                                 40 MOVE 50 SETBRK 60 ATTRIM 90 FAULT      *)
    nResume     : INT := 0;
    stCue       : ST_Cue;
    rPos, rSpeed, rLoadLb : REAL;
    rDistToLim  : REAL;
    rVelCmd     : REAL;
    bUp         : BOOL;
    bPermit     : BOOL;
    bTrip       : BOOL;
    bFltOvld, bFltSlack, bFltOvspd, bFltBrake, bFltHW : BOOL;
    bDrvRunning, bDrvTorqueProven, bDrvFault, bDrvZero : BOOL;
    trigGo, trigReset : R_TRIG;
    tmrOvld, tmrSlack, tmrOvspd, tmrBrkOpen, tmrBrkSet : TON;
    dwHomeOffset : DINT := 0;
    (* logger *)
    aLogLoad    : ARRAY[0..2999] OF REAL;   (* 60 s at 50 S/s              *)
    aLogPos     : ARRAY[0..2999] OF REAL;
    aLogSpd     : ARRAY[0..2999] OF REAL;
    nLog        : INT := 0;
END_VAR

(* ---------------------------------------------------------------- 1. INPUT *)
rPos    := DINT_TO_REAL(diDrumPos - dwHomeOffset) * cFT_PER_CNT;
rSpeed  := INT_TO_REAL(iDrvSpeed) * cFPM_PER_RPM;
rLoadLb := INT_TO_REAL(iLoadRaw) / 27648.0 * cLOAD_SPAN;

bDrvRunning      := wDrvStatus.2;
bDrvFault        := wDrvStatus.3;
bDrvZero         := wDrvStatus.8;
bDrvTorqueProven := wDrvStatus.9;

trigGo(CLK := xGoPB);
trigReset(CLK := xResetPB);

(* --------------------------------------------------------------- 2. LOGGER *)
(* one sample per scan, raw scaled value, oldest overwritten                 *)
aLogLoad[nLog] := rLoadLb;
aLogPos[nLog]  := rPos;
aLogSpd[nLog]  := rSpeed;
nLog := nLog + 1;
IF nLog > 2999 THEN
    nLog := 0;
END_IF

(* ---------------------------------------------------------- 3. PROTECTION  *)
(* 3.1 overload: above 110 % for 400 ms                                      *)
IF rLoadLb > cOVLD_LB THEN
    tmrOvld(IN := TRUE, PT := T#400MS);
END_IF
IF tmrOvld.Q THEN
    bFltOvld := TRUE;
END_IF

(* 3.2 slack rope: switch, or load below 200 lb, for 100 ms                  *)
tmrSlack(IN := xSlackSw OR (rLoadLb < cSLACK_LB), PT := T#100MS);
IF tmrSlack.Q THEN
    bFltSlack := TRUE;
END_IF

(* 3.3 overspeed                                                             *)
tmrOvspd(IN := ABS(rSpeed) > cOVSPD, PT := T#40MS);
IF tmrOvspd.Q THEN
    bFltOvspd := TRUE;
END_IF

(* 3.4 brake feedback: both must report open within 300 ms of command        *)
tmrBrkOpen(IN := (xBrk1 AND NOT xBrk1Open) OR (xBrk2 AND NOT xBrk2Open),
           PT := T#300MS);
IF tmrBrkOpen.Q THEN
    bFltBrake := TRUE;
END_IF

(* 3.5 hard-wired devices                                                    *)
bFltHW := NOT xEstopOK OR NOT xFinalUpOK OR NOT xFinalDnOK
          OR NOT xPhaseOK OR NOT xResTempOK OR bDrvFault;

bTrip := bFltOvld OR bFltSlack OR bFltOvspd OR bFltBrake OR bFltHW;

IF bTrip AND eState <> 90 THEN
    nResume := eState;
    eState  := 90;
END_IF

bPermit := xDrvReady AND xEnableDM AND xStopPB AND bCueLoaded AND NOT bTrip;

(* --------------------------------------------------------- 4. SEQUENCE     *)
CASE eState OF

    0:  (* IDLE *)
        IF bPermit THEN
            stCue := stCueIn;
            eState := 10;
        END_IF

    10: (* READY, wait for GO at the start trim *)
        IF NOT bPermit THEN
            eState := 0;
        ELSIF trigGo.Q AND ABS(rPos - stCue.rStart) < 0.10 THEN
            bUp := stCue.rEnd > rPos;
            eState := 20;
        END_IF

    20: (* START, enable drive at zero speed *)
        IF bDrvRunning THEN
            eState := 30;
        END_IF

    30: (* OPENBRK, release both brakes *)
        IF xBrk1Open AND xBrk2Open THEN
            eState := 40;
        END_IF

    40: (* MOVE *)
        IF NOT xEnableDM OR NOT xStopPB THEN
            rVelCmd := 0.0;                     (* ramp down on rDec       *)
            IF bDrvZero THEN
                eState := 50;
            END_IF
        ELSE
            rVelCmd := MIN(stCue.rVel, cVMAX);
            (* end of travel slowdown *)
            IF bUp THEN
                rDistToLim := cSOFT_HI - rPos;
            ELSE
                rDistToLim := rPos - cSOFT_LO;
            END_IF
            IF rDistToLim < cSLOWDN THEN
                rVelCmd := MIN(rVelCmd, cCREEP);
            END_IF
            IF rDistToLim <= 0.0 THEN
                rVelCmd := 0.0;
            END_IF
            IF bDrvZero AND ABS(rPos - stCue.rEnd) < cTRIM_TOL THEN
                eState := 50;
            END_IF
        END_IF

    50: (* SETBRK, hold zero speed while the brakes set *)
        tmrBrkSet(IN := TRUE, PT := T#150MS);
        IF tmrBrkSet.Q THEN
            tmrBrkSet(IN := FALSE);
            eState := 60;
        END_IF

    60: (* ATTRIM *)
        bCueLoaded := FALSE;
        eState := 0;

    90: (* FAULT *)
        IF trigReset.Q THEN
            bFltOvld  := FALSE;
            bFltSlack := FALSE;
            bFltOvspd := FALSE;
            bFltBrake := FALSE;
            IF NOT bFltHW THEN
                eState := nResume;
            END_IF
        END_IF

END_CASE

(* ------------------------------------------------------------ 5. OUTPUTS   *)
xDrvRun     := (eState >= 20) AND (eState <= 50);
xBrk1       := (eState = 30) OR (eState = 40);
xBrk2       := (eState = 30) OR (eState = 40);
xFaultLamp  := (eState = 90);
xMovingLamp := (eState = 40);
xAtTrim     := ABS(rPos - stCue.rEnd) < cTRIM_TOL;

rDrvTarget  := stCue.rEnd;
rDrvAcc     := stCue.rAcc;
rDrvDec     := stCue.rDec;
IF eState = 40 THEN
    rDrvVel := rVelCmd;
ELSE
    rDrvVel := 0.0;
END_IF

END_PROGRAM
