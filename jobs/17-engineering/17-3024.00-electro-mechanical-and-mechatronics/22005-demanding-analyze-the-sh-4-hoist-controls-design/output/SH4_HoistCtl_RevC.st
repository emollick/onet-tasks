(* =====================================================================
   PROGRAM      : PRG_HoistCtl
   PROJECT      : VD-2614  Scenery Hoist SH-4 controls retrofit
   CLIENT       : Knickerbocker Opera Association, Stage Automation & Controls
   AUTHOR       : K. Austin, Varick & Dunne Motion Systems PLLC
   REVISION     : C   2026-07-16   Rev B corrected after owner's analysis.
                                   Every change is marked (* C-nn ... *)
                  B   2026-07-02   ISSUED FOR RELEASE TO PANEL SHOP
                  A   2026-06-05   issued for owner comment
   TASK         : MainTask, cyclic 20 ms
   LANGUAGE     : IEC 61131-3 Structured Text
   NOTES        : Position 0.00 ft = stage deck, positive up, bottom of piece.
                  E-stop, final limits and STO act through the safety
                  controller SC1. They are monitored here, not performed here.
   REV C CHANGES (BoD = SAC-SH4-001 issue 3)
     C-01  slack rope input now healthy = 1, LS3 contact 11-12   BoD 4.4, 4.5
     C-02  overload timer restarts when the load falls back      BoD 4.3
     C-03  overspeed at 115 % of the cue that is running         BoD 4.2
     C-04  drive-ready relay lost while running is a trip        BoD 4.5
     C-05  brakes open only after torque is proven, torque
           preset sent to the drive, 2 s time-out                BoD 4.7
     C-06  reset goes to IDLE. Motion needs a new GO             BoD 4.6
     C-07  STOP / dead-man is latched. Motion needs a new GO     BoD 4.6
     C-08  end-of-travel stop from actual speed, not fixed zone  BoD 4.8
     C-09  drive enable drops 60 ms after a trip, with KB1/KB2   BoD 4.1
     C-10  brake-set timer cannot carry over from a trip         BoD 4.7
     C-11  log of each move is held for saving                   BoD 6.2
   LOAD TOGETHER WITH : SH4_params_RevC.csv, SH4_cues_RevC.csv, LS3 moved to
                  contact 11-12 in JB-4. With LS3 still on 13-14 this program
                  trips on slack rope at once and the hoist will not run.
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
    xSlackSw    AT %IX0.6 : BOOL;   (* C-01 LS3 NC 11-12, 1 = rope tight   *)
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
    iDrvTqPre   : INT;              (* C-05 fieldbus word 6: torque preset,
                                       percent of rated torque (P-216 = 1) *)
    nLogSeq     : INT := 0;         (* C-11 +1 each time a log is held, HMI
                                       saves the held buffer on change     *)
    nLogHeld    : INT := 0;         (* C-11 buffer held, 0 or 1            *)
    nLogNext    : INT := 0;         (* C-11 index after the newest sample  *)
    nLogCount   : INT := 0;         (* C-11 valid samples, up to 3000      *)
END_VAR

VAR CONSTANT
    cVMAX        : REAL := 200.0;       (* ft/min                          *)
    cOVSPD_K     : REAL := 1.15;        (* C-03 times the programmed speed *)
    cTSCURVE     : REAL := 0.30;        (* C-08 s, must equal P-151        *)
    cTLAT        : REAL := 0.06;        (* C-08 s, scan + fieldbus + drive *)
    cEOT_MARG    : REAL := 0.05;        (* C-08 ft                         *)
    cDEC_DEF     : REAL := 2.10;        (* C-08 ft/s2, must equal P-152    *)
    cTSCAN       : REAL := 0.02;        (* C-08 s, MainTask                *)
    cBATTEN_LB   : REAL := 340.0;       (* C-05 lb, batten and rigging     *)
    cTQ_PCT_LB   : REAL := 0.03685;     (* C-05 % rated torque per lb gross*)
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
    bContinue   : BOOL;             (* C-06 cue stopped part way           *)
    bStopReq    : BOOL;             (* C-07 operator stop, latched         *)
    bEotStop    : BOOL;             (* C-08 end-of-travel stop, latched    *)
    bRunHold    : BOOL;             (* C-09                                *)
    stCue       : ST_Cue;
    rPos, rSpeed, rLoadLb : REAL;
    rDistToLim  : REAL;
    rVelCmd     : REAL;
    rVelProg    : REAL;             (* C-03 programmed speed, ft/min       *)
    rDecUse     : REAL;             (* C-08                                *)
    rSpdAbs, rSpdOld, rAccMeas, rVEff, rStopDist : REAL;   (* C-08         *)
    bUp         : BOOL;
    bPermit     : BOOL;
    bTrip       : BOOL;
    bFltOvld, bFltSlack, bFltOvspd, bFltBrake, bFltHW : BOOL;
    bFltTorque  : BOOL;             (* C-05                                *)
    bDrvRunning, bDrvTorqueProven, bDrvFault, bDrvZero : BOOL;
    trigGo, trigReset : R_TRIG;
    tmrOvld, tmrSlack, tmrOvspd, tmrBrkOpen, tmrBrkSet : TON;
    tmrProve, tmrRunOff, tmrLogEnd : TON;                  (* C-05 C-09 C-11 *)
    dwHomeOffset : DINT := 0;
    (* logger *)
    (* C-11 two buffers: one runs, one holds the last move. 60 s at 50 S/s   *)
    aLogLoad    : ARRAY[0..1, 0..2999] OF REAL;
    aLogPos     : ARRAY[0..1, 0..2999] OF REAL;
    aLogSpd     : ARRAY[0..1, 0..2999] OF REAL;
    nLog        : INT := 0;
    nBuf        : INT := 0;         (* C-11                                *)
    nLogFill    : INT := 0;         (* C-11                                *)
    bLogArm     : BOOL;             (* C-11                                *)
END_VAR

(* ---------------------------------------------------------------- 1. INPUT *)
rPos    := DINT_TO_REAL(diDrumPos - dwHomeOffset) * cFT_PER_CNT;
rSpeed  := INT_TO_REAL(iDrvSpeed) * cFPM_PER_RPM;
rLoadLb := INT_TO_REAL(iLoadRaw) / 27648.0 * cLOAD_SPAN;

(* C-08 measured acceleration, zero when slowing                             *)
rSpdAbs  := ABS(rSpeed);
rAccMeas := MAX(0.0, (rSpdAbs - rSpdOld) / 60.0 / cTSCAN);
rSpdOld  := rSpdAbs;

bDrvRunning      := wDrvStatus.2;
bDrvFault        := wDrvStatus.3;
bDrvZero         := wDrvStatus.8;
bDrvTorqueProven := wDrvStatus.9;

trigGo(CLK := xGoPB);
trigReset(CLK := xResetPB);

(* --------------------------------------------------------------- 2. LOGGER *)
(* one sample per scan, scaled value, oldest overwritten. LA-4 is set to 10 Hz *)
aLogLoad[nBuf, nLog] := rLoadLb;                           (* C-11           *)
aLogPos[nBuf, nLog]  := rPos;                              (* C-11           *)
aLogSpd[nBuf, nLog]  := rSpeed;                            (* C-11           *)
nLog := nLog + 1;
IF nLog > 2999 THEN
    nLog := 0;
END_IF
nLogFill := MIN(nLogFill + 1, 3000);                       (* C-11           *)

(* C-11 at the end of a move, or 2 s after a trip, hold this buffer for the
   HMI to save and carry on in the other one                                 *)
IF (eState >= 20) AND (eState <= 50) THEN
    bLogArm := TRUE;
END_IF
tmrLogEnd(IN := bLogArm AND (eState = 90), PT := T#2S);
IF bLogArm AND ((eState = 0) OR (eState = 10) OR (eState = 60) OR tmrLogEnd.Q) THEN
    nLogHeld  := nBuf;
    nLogNext  := nLog;
    nLogCount := nLogFill;
    nLogSeq   := (nLogSeq + 1) MOD 10000;
    nBuf      := 1 - nBuf;
    nLog      := 0;
    nLogFill  := 0;
    bLogArm   := FALSE;
END_IF

(* ---------------------------------------------------------- 3. PROTECTION  *)
(* 3.1 overload: above 110 % for 400 ms                                      *)
(* C-02 called every scan, so the timer restarts each time the load falls back *)
tmrOvld(IN := rLoadLb > cOVLD_LB, PT := T#400MS);
IF tmrOvld.Q THEN
    bFltOvld := TRUE;
END_IF

(* 3.2 slack rope: switch, or load below 200 lb, for 100 ms                  *)
(* C-01 contact 11-12 opens on slack. Broken wire or lost 24 V also trips    *)
tmrSlack(IN := NOT xSlackSw OR (rLoadLb < cSLACK_LB), PT := T#100MS);
IF tmrSlack.Q THEN
    bFltSlack := TRUE;
END_IF

(* 3.3 overspeed                                                             *)
(* C-03 115 % of the programmed speed of the move that is running            *)
IF (eState >= 20) AND (eState <= 50) THEN
    rVelProg := MIN(stCue.rVel, cVMAX);
ELSE
    rVelProg := cVMAX;
END_IF
tmrOvspd(IN := ABS(rSpeed) > cOVSPD_K * rVelProg, PT := T#40MS);
IF tmrOvspd.Q THEN
    bFltOvspd := TRUE;
END_IF

(* 3.4 brake feedback: both must report open within 300 ms of command        *)
tmrBrkOpen(IN := (xBrk1 AND NOT xBrk1Open) OR (xBrk2 AND NOT xBrk2Open),
           PT := T#300MS);
IF tmrBrkOpen.Q THEN
    bFltBrake := TRUE;
END_IF

(* C-05 3.4a drive must prove torque within 2 s                              *)
tmrProve(IN := (eState = 20), PT := T#2S);
IF tmrProve.Q THEN
    bFltTorque := TRUE;
END_IF

(* 3.5 hard-wired devices                                                    *)
bFltHW := NOT xEstopOK OR NOT xFinalUpOK OR NOT xFinalDnOK
          OR NOT xPhaseOK OR NOT xResTempOK OR bDrvFault
          OR (NOT xDrvReady AND (eState >= 20) AND (eState <= 50));  (* C-04 *)

bTrip := bFltOvld OR bFltSlack OR bFltOvspd OR bFltBrake OR bFltHW
         OR bFltTorque;                                    (* C-05           *)

IF bTrip AND eState <> 90 THEN
    IF (eState >= 20) AND (eState <= 50) THEN              (* C-06 C-09      *)
        bContinue := TRUE;
        bRunHold  := TRUE;
    END_IF
    eState  := 90;
END_IF

(* C-09 on a trip the brakes are dropped at once. SC1 needs up to 48 ms to open
   KB1 and KB2, so the drive keeps torque for 60 ms and the load does not fall
   free while the contactors wait. E-stop and final limits act through SC1.   *)
tmrRunOff(IN := (eState = 90), PT := T#60MS);
IF tmrRunOff.Q THEN
    bRunHold := FALSE;
END_IF

(* C-10 called every scan, always starts from zero when SETBRK is entered    *)
tmrBrkSet(IN := (eState = 50), PT := T#150MS);

bPermit := xDrvReady AND xEnableDM AND xStopPB AND bCueLoaded AND NOT bTrip;

(* --------------------------------------------------------- 4. SEQUENCE     *)
CASE eState OF

    0:  (* IDLE *)
        IF bPermit THEN
            IF (stCueIn.sName <> stCue.sName) OR (stCueIn.rStart <> stCue.rStart)
               OR (stCueIn.rEnd <> stCue.rEnd) THEN
                bContinue := FALSE;                        (* C-06 other cue *)
            END_IF
            stCue := stCueIn;
            eState := 10;
        END_IF

    10: (* READY, wait for GO at the start trim *)
        (* C-06 a cue stopped part way may be finished, with a new GO        *)
        IF NOT bPermit THEN
            eState := 0;
        ELSIF trigGo.Q AND ((ABS(rPos - stCue.rStart) < 0.10)
              OR (bContinue AND (rPos > MIN(stCue.rStart, stCue.rEnd))
                            AND (rPos < MAX(stCue.rStart, stCue.rEnd))))
              (* C-08 an end trim outside the soft limits is refused         *)
              AND (stCue.rEnd <= cSOFT_HI) AND (stCue.rEnd >= cSOFT_LO) THEN
            bUp := stCue.rEnd > rPos;
            bStopReq := FALSE;                             (* C-07           *)
            bEotStop := FALSE;                             (* C-08           *)
            eState := 20;
        END_IF

    20: (* START, enable drive at zero speed *)
        (* C-05 brakes stay set until the drive reports torque proven        *)
        IF NOT bPermit THEN
            eState := 0;
        ELSIF bDrvRunning AND bDrvTorqueProven THEN
            eState := 30;
        END_IF

    30: (* OPENBRK, release both brakes *)
        IF xBrk1Open AND xBrk2Open THEN
            eState := 40;
        END_IF

    40: (* MOVE *)
        IF NOT xEnableDM OR NOT xStopPB THEN
            bStopReq := TRUE;                              (* C-07           *)
        END_IF
        IF bStopReq OR bEotStop THEN                       (* C-07 C-08      *)
            rVelCmd := 0.0;                     (* ramp down on rDec       *)
            IF bDrvZero THEN
                bContinue := NOT bEotStop;                 (* C-06           *)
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
            (* C-08 distance needed to stop from the actual speed, by the
               drive manual: v*(v/d + ts)/2, plus the delay and, if still
               accelerating, what is gained while the rate reverses          *)
            rDecUse := stCue.rDec;
            IF rDecUse <= 0.0 THEN
                rDecUse := cDEC_DEF;
            END_IF
            rVEff     := rSpdAbs / 60.0 + rAccMeas * (cTSCURVE / 2.0 + cTLAT);
            rStopDist := rVEff * (rVEff / rDecUse + cTSCURVE) / 2.0
                         + rVEff * (cTLAT + cTSCURVE * rAccMeas / rDecUse)
                         + cEOT_MARG;
            IF rDistToLim <= rStopDist THEN
                bEotStop := TRUE;
                rVelCmd  := 0.0;
            END_IF
            IF bDrvZero AND ABS(rPos - stCue.rEnd) < cTRIM_TOL THEN
                bContinue := FALSE;                        (* C-06           *)
                eState := 50;
            END_IF
        END_IF

    50: (* SETBRK, hold zero speed while the brakes set *)
        (* C-10 timer is called above, before the CASE                      *)
        IF tmrBrkSet.Q THEN
            eState := 60;
        END_IF

    60: (* ATTRIM *)
        IF NOT bContinue THEN              (* C-06 keep a part-run cue      *)
            bCueLoaded := FALSE;
        END_IF
        eState := 0;

    90: (* FAULT *)
        IF trigReset.Q THEN
            bFltOvld  := FALSE;
            bFltSlack := FALSE;
            bFltOvspd := FALSE;
            bFltBrake := FALSE;
            bFltTorque := FALSE;                           (* C-05           *)
            IF NOT bFltHW THEN
                eState := 0;                (* C-06 never back into motion   *)
            END_IF
        END_IF

END_CASE

(* ------------------------------------------------------------ 5. OUTPUTS   *)
xDrvRun     := ((eState >= 20) AND (eState <= 50))
               OR ((eState = 90) AND bRunHold);            (* C-09           *)
xBrk1       := (eState = 30) OR (eState = 40);
xBrk2       := (eState = 30) OR (eState = 40);
xFaultLamp  := (eState = 90);
xMovingLamp := (eState = 40);
xAtTrim     := ABS(rPos - stCue.rEnd) < cTRIM_TOL;

rDrvTarget  := stCue.rEnd;
rDrvAcc     := stCue.rAcc;
rDrvDec     := stCue.rDec;
(* C-05 torque that holds the hung load: gross lb * 0.03685 = % of rated     *)
iDrvTqPre   := REAL_TO_INT((stCue.rPayload + cBATTEN_LB) * cTQ_PCT_LB);
IF eState = 40 THEN
    rDrvVel := rVelCmd;
ELSE
    rDrvVel := 0.0;
END_IF

END_PROGRAM
