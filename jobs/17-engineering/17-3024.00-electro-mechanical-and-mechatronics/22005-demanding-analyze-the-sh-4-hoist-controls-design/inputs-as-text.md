# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SH4\_Basis\_of\_Design\_issue3.docx

[Open the file](inputs/SH4_Basis_of_Design_issue3.docx) · Word document, 39 KB

#### SH-4 scenery hoist controls retrofit: basis of design

Document SAC-SH4-001, issue 3, June 22, 2026. Knickerbocker Opera Association, Stage Automation & Controls. Owner of this document: Glenda Stewart. Issue 3 adds clause 4.7 and the load-trace clause 6.3.

##### 1 Purpose

SH-4 is a four-line drum hoist on the main stage. The designer's package must meet every clause below. Where a clause gives a number, the number is the limit. A clause can be relaxed only by a new issue of this document, signed by the Technical Director.

##### 2 Equipment that stays

| **Table 1**                                | **Value**                                                  |
|--------------------------------------------|------------------------------------------------------------|
| Motor M1                                   | 15 hp, see nameplate data in the designer's appendix       |
| Gear unit                                  | helical, ratio 30.40 : 1                                   |
| Drum                                       | 12.00 in pitch diameter, four lines, single layer          |
| Mechanical efficiency, motor shaft to load | 0.95, both directions                                      |
| Rotating inertia at the motor shaft        | 0.101 kg m2: motor, coupling, both brakes, gear unit, drum |
| Brakes B1, B2                              | two spring-applied brakes in tandem on the motor           |
| Ropes                                      | four lines, 3/8 in 7 x 19 galvanized                       |
| Soft limits                                | up 44.0 ft, down 1.0 ft                                    |
| Final limits                               | up 45.5 ft, down 0.5 ft below the soft limit               |
| Batten and rigging                         | 340 lb                                                     |

##### 3 Performance

3.1 Payload up to 2,000 lb. Gross load is payload plus batten and rigging, 340 lb. Every check is made on gross load.

3.2 Programmed speed not more than 200 ft/min. Acceleration and deceleration not more than 4.0 ft/s2.

3.3 S-curve time not less than 0.30 s on any move, to protect the scenery.

3.4 Cue times are those in the production cue requirements. Time runs from first movement to at trim. Fast cues have a longest time. Timed cues have a tolerance of plus or minus 0.5 s.

3.5 Trims are measured to the bottom of the piece, above the stage deck.

##### 4 Protection

4.1 Category 0 stop. Lowering, with the load actually hung, from the programmed speed, the hoist shall stop within 18.0 in of travel, measured from the moment the stop device operates. This shall hold with either brake acting alone and the other failed open. Take worst-case device times, and take mechanical efficiency as 1.0 for this check.

4.2 Overspeed. Category 0 stop at 115 % of the programmed speed of the move that is running.

4.3 Overload. Category 0 stop when the measured load is above 2,574 lb (110 % of the largest gross load) for longer than 400 ms. The trip output shall change within 500 ms of the load passing the limit. A normal move shall not cause a trip.

4.4 Slack rope. Category 0 stop on the slack rope switch, or on a measured load below 200 lb.

4.5 Every protective device and its cable shall fail safe. A broken wire, a pulled plug or a lost supply gives the same result as the device operating.

4.6 After any stop or trip the hoist stays at rest until the fault is reset and the operator gives a new GO. Reset by itself starts nothing.

4.7 The load shall be held by the brakes until the drive is shown to hold it.

4.8 End-of-travel slowdown shall bring any move to rest at or before the soft limit.

##### 5 Motor and drive

5.1 Steady hoisting at the hung load shall need not more than 100 % of the torque the motor can give continuously at that speed, on the supply at SH-4. While accelerating the limit is 150 %.

5.2 Braking power shall stay within what the chopper and resistor can absorb, at every point of every cue. Motor and drive losses are neglected.

5.3 Repeated duty: in technical rehearsals the heaviest lowering cue may be repeated every 90 s for an hour.

##### 6 Measurement and logging

6.1 Load, position and speed are logged at every controller scan.

6.2 The logs are kept with the hoist's inspection record.

6.3 The load trace is used to judge the condition of ropes, sheaves and drive train. It shall show what the ropes carry.

##### 7 Delivery

Installation is in the summer dark period, August 3 to 21, 2026. Load test August 19. First technical rehearsal on SH-4 is August 31.

## SH4\_HoistCtl\_RevB.st

[Open the file](inputs/SH4_HoistCtl_RevB.st) · PLC code, 10 KB

```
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
```

## SH4\_cue\_requirements\_2026-27.docx

[Open the file](inputs/SH4_cue_requirements_2026-27.docx) · Word document, 38 KB

#### SH-4 cue requirements, 2026-27 season

From Shirley Fox, Production Stage Manager. June 29, 2026. Replaces the list of May 11. Three productions use SH-4: La traviata, Turandot and Die Zauberflöte.

Times come from the conductors' tempi and the blocking. "Longest" means the piece must be at trim by then. "Timed" means the audience sees the whole move and it has to fill the music.

| **Cue** | **Move**                        | **Start ft** | **End ft** | **Payload lb** | **Time s**   | **Notes**                                                                                     |
|---------|---------------------------------|--------------|------------|----------------|--------------|-----------------------------------------------------------------------------------------------|
| TRV-03  | Act I garden wall, preset       | 4'-0"        | 43'-0"     | 1,240          | none         | House curtain in. No time limit.                                                              |
| TRV-07  | Act I garden wall in            | 43'-0"       | 6'-0"      | 1,240          | 14.0 longest | Blackout, bars 1 to 6.                                                                        |
| TRV-19  | Act I garden wall out           | 6'-0"        | 43'-0"     | 1,240          | 13.5 longest | Scrim lit, wall gone before the party enters.                                                 |
| TRV-31  | Act III ceiling in              | 43'-0"       | 3'-0"      | 1,620          | 15.2 longest | In view. Lands with the last chord.                                                           |
| TRV-44  | Act III ceiling out             | 3'-0"        | 43'-0"     | 1,620          | 14.5 longest | Curtain call reset, crew waiting.                                                             |
| TUR-01  | Act I palace front, preset      | 4'-0"        | 43'-0"     | 2,000          | none         | House curtain in. No time limit.                                                              |
| TUR-04  | Act I palace front in           | 43'-0"       | 2'-0"      | 2,000          | 16.0 longest | GO is on the gong. Nothing may move in view before it. Chorus enters under the piece at 16 s. |
| TUR-12  | Act I palace front out          | 2'-0"        | 43'-0"     | 2,000          | 15.2 longest | Clears for the moonrise.                                                                      |
| TUR-21  | Act II riddle screen in         | 43'-0"       | 9'-0"      | 1,880          | 14.5 longest | In view.                                                                                      |
| TUR-26  | Act II riddle screen out        | 9'-0"        | 43'-0"     | 1,880          | 13.0 longest | Blackout.                                                                                     |
| TUR-33  | Act III palace front in         | 43'-0"       | 2'-0"      | 2,000          | 18.0 longest | In view, slow tempo.                                                                          |
| TUR-38  | Act III palace front, slow rise | 2'-0"        | 43'-0"     | 2,000          | 30.0 timed   | Timed. Last scene, in view.                                                                   |
| MAG-05  | Act I star drop in              | 43'-0"       | 8'-0"      | 620            | 13.0 longest |                                                                                               |
| MAG-11  | Act I star drop out             | 8'-0"        | 43'-0"     | 620            | 13.0 longest |                                                                                               |
| MAG-14  | Act I star drop, float          | 43'-0"       | 12'-0"     | 620            | 45.0 timed   | Timed. Queen's entrance.                                                                      |
| MAG-22  | Act II temple in                | 43'-0"       | 12'-0"     | 1,450          | 11.8 longest | Monostatos exit is tight.                                                                     |
| MAG-30  | Act II temple out               | 12'-0"       | 43'-0"     | 1,450          | 12.0 longest |                                                                                               |
| MAG-36  | Finale temple, slow rise        | 12'-0"       | 40'-0"     | 1,450          | 60.0 timed   | Timed. Finale, in view.                                                                       |

##### Pieces

Payloads are from the scale tickets of June 24 and include practical lighting and cable. The Traviata garden wall is struck and the ceiling hung at the first intermission. In Turandot the palace front is struck for the riddle screen and re-hung for Act III. The preset for each piece brings it up from the 4'-0" loading height; a re-hung piece goes to the same trim as its first cue starts from unless the list says otherwise.

The palace front is one welded frame with its lanterns built in. Nothing comes off it. It stops in floor guides at 2'-0", still hanging on the hoist.

##### Masking and trims

Borders 3 and 4 hide everything above 37'-6" from every seat, checked from the front row and the side boxes on June 17. The 43'-0" out trim is the house habit for SH-4 and dates from the old production book.

The electrics on both sides of SH-4 stay at 46'-0" or higher all season. No other scenery crosses the SH-4 bay above 30'-0".

In trims are the designers'. They are fixed to the floor guides and the set. If any trim, time or GO point has to change, I need to agree it and reissue this list before the cue file is loaded.

## SH4\_cues\_RevB.csv

[Open the file](inputs/SH4_cues_RevB.csv) · CSV table, 1 KB

| # SH-4 cue file;VD-2614;Rev B;2026-07-02;KA |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Cue | Description | Dir | StartTrim\_ft | EndTrim\_ft | Payload\_lb | Vel\_fpm | Acc\_fps2 | Dec\_fps2 | CalcTime\_s |
| TRV-03 | Act I garden wall, preset | UP | 4.00 | 43.00 | 1240 | 60.0 | 3.00 | 3.00 | 40.6 |
| TRV-07 | Act I garden wall in | DOWN | 43.00 | 6.00 | 1240 | 200.0 | 3.00 | 3.00 | 13.5 |
| TRV-19 | Act I garden wall out | UP | 6.00 | 43.00 | 1240 | 200.0 | 3.00 | 3.00 | 13.5 |
| TRV-31 | Act III ceiling in | DOWN | 43.00 | 3.00 | 1620 | 200.0 | 3.00 | 3.00 | 14.4 |
| TRV-44 | Act III ceiling out | UP | 3.00 | 43.00 | 1620 | 200.0 | 3.00 | 3.00 | 14.4 |
| TUR-01 | Act I palace front, preset | UP | 4.00 | 43.00 | 2000 | 60.0 | 3.00 | 3.00 | 40.6 |
| TUR-04 | Act I palace front in | DOWN | 43.00 | 2.00 | 2000 | 200.0 | 3.00 | 3.00 | 14.7 |
| TUR-12 | Act I palace front out | UP | 2.00 | 43.00 | 2000 | 200.0 | 3.00 | 3.00 | 14.7 |
| TUR-21 | Act II riddle screen in | DOWN | 43.00 | 9.00 | 1880 | 200.0 | 3.00 | 3.00 | 12.6 |
| TUR-26 | Act II riddle screen out | UP | 9.00 | 43.00 | 1880 | 200.0 | 3.00 | 3.00 | 12.6 |
| TUR-33 | Act III palace front in | DOWN | 43.00 | 2.00 | 2000 | 200.0 | 3.00 | 3.00 | 14.7 |
| TUR-38 | Act III palace front, slow rise | UP | 2.00 | 43.00 | 2000 | 87.0 | 3.00 | 3.00 | 30.0 |
| MAG-05 | Act I star drop in | DOWN | 43.00 | 8.00 | 620 | 200.0 | 3.00 | 3.00 | 12.9 |
| MAG-11 | Act I star drop out | UP | 8.00 | 43.00 | 620 | 200.0 | 3.00 | 3.00 | 12.9 |
| MAG-14 | Act I star drop, float | DOWN | 43.00 | 12.00 | 620 | 42.7 | 3.00 | 3.00 | 45.0 |
| MAG-22 | Act II temple in | DOWN | 43.00 | 12.00 | 1450 | 200.0 | 3.00 | 3.00 | 11.7 |
| MAG-30 | Act II temple out | UP | 12.00 | 43.00 | 1450 | 200.0 | 3.00 | 3.00 | 11.7 |
| MAG-36 | Finale temple, slow rise | UP | 12.00 | 40.00 | 1450 | 28.7 | 3.00 | 3.00 | 59.9 |

## SH4\_params\_RevB.csv

[Open the file](inputs/SH4_params_RevB.csv) · CSV table, 4 KB

| Param | Name | Value | Unit | Default | Remark |
|---|---|---|---|---|---|
| P-001 | Drive model code | K4-2-046-HD | - | - | read only |
| P-002 | Firmware | 3.18 | - | - | read only |
| P-003 | Parameter set name | SH4\_REVB | - | - |   |
| P-004 | Access level | 3 | - | 1 |   |
| P-010 | Control mode | 4 | - | 0 | 0 V/Hz, 2 sensorless, 4 closed-loop vector |
| P-011 | Application macro | 7 | - | 0 | 7 hoist |
| P-012 | Start source | 2 | - | 0 | 2 fieldbus plus DI1 enable |
| P-013 | Speed reference source | 2 | - | 0 | 2 fieldbus |
| P-014 | Stop mode | 1 | - | 1 | 0 coast, 1 ramp |
| P-015 | Positioner enable | 1 | - | 0 |   |
| P-020 | Mains supply voltage | 208 | V | 240 |   |
| P-021 | Mains phase-loss action | 1 | - | 1 | 1 trip |
| P-022 | Undervoltage trip | 250 | Vdc | 250 |   |
| P-101 | Motor rated power | 15.0 | hp | 15.0 | nameplate |
| P-102 | Motor rated voltage | 230 | V | 230 | nameplate, low-voltage connection |
| P-103 | Motor rated current | 36.0 | A | - | nameplate |
| P-104 | Motor rated frequency | 60.0 | Hz | 60.0 | nameplate |
| P-105 | Motor rated speed | 1765 | rpm | - | nameplate |
| P-106 | Motor power factor | 0.84 | - | - | nameplate |
| P-107 | Motor thermistor input | 1 | - | 0 | 1 PTC |
| P-108 | Motor thermal model | 1 | - | 1 |   |
| P-109 | Auto-tune result | 0 | - | 0 | run at commissioning |
| P-112 | Stator resistance | - | ohm | - | from auto-tune |
| P-113 | Magnetizing current | - | A | - | from auto-tune |
| P-120 | Torque limit, motoring | 150 | % | 150 |   |
| P-121 | Torque limit, generating | 150 | % | 150 |   |
| P-122 | Current limit | 54.0 | A | 69.0 | 150 % of P-103 |
| P-130 | Minimum speed | 0 | rpm | 0 |   |
| P-131 | Maximum speed | 1936 | rpm | 1800 | 200 ft/min |
| P-132 | Maximum output frequency | 70.0 | Hz | 60.0 |   |
| P-133 | Zero-speed threshold | 6 | rpm | 15 |   |
| P-134 | Zero-speed delay | 60 | ms | 0 |   |
| P-140 | Drive overspeed trip | 2260 | rpm | 2160 |   |
| P-141 | Speed deviation trip | 60 | rpm | 90 |   |
| P-142 | Speed deviation delay | 80 | ms | 200 |   |
| P-150 | Default acceleration | 3.00 | ft/s2 | 1.00 | used when cue value = 0 |
| P-151 | S-curve time | 1.25 | s | 0.10 | one period of 0.81 Hz hoist mode |
| P-152 | Default deceleration | 3.00 | ft/s2 | 1.00 | used when cue value = 0 |
| P-153 | Quick-stop deceleration | 4.00 | ft/s2 | 4.00 |   |
| P-154 | Jog speed | 15.0 | ft/min | 10.0 |   |
| P-155 | Jog acceleration | 1.00 | ft/s2 | 1.00 |   |
| P-160 | Gear ratio numerator | 3040 | - | 1 |   |
| P-161 | Gear ratio denominator | 100 | - | 1 |   |
| P-162 | Drum circumference | 3.1416 | ft | - | 12.00 in pitch diameter |
| P-163 | Position units | 1 | - | 0 | 1 ft |
| P-164 | Position loop gain | 8.0 | 1/s | 5.0 |   |
| P-165 | Position window | 0.02 | ft | 0.10 |   |
| P-166 | Following-error trip | 0.50 | ft | 1.00 |   |
| P-200 | Brake control mode | 2 | - | 1 | 2 external, by PLC |
| P-210 | Brake open time | 90 | ms | 100 | data sheet |
| P-211 | Brake close time | 50 | ms | 100 | data sheet |
| P-215 | Brake release torque threshold | 0 | % | 0 |   |
| P-216 | Torque preset source | 0 | - | 0 | 0 none, 1 fieldbus, 2 last stop |
| P-230 | Encoder type | 1 | - | 0 | 1 incremental HTL |
| P-231 | Encoder pulses per rev | 2048 | ppr | 1024 |   |
| P-232 | Encoder loss detection | 1 | - | 1 |   |
| P-233 | Encoder direction | 0 | - | 0 |   |
| P-234 | Encoder input filter | 1 | us | 1 |   |
| P-300 | Speed loop proportional gain | 18.0 | - | 12.0 | to be trimmed at commissioning |

… (34 more rows in the original file)

## SH4\_test\_runs\_2026-05-19.csv

[Open the file](inputs/SH4_test_runs_2026-05-19.csv) · CSV table, 86 KB

| # PORTABLE LOGGER DL-2  SN 40117   Knickerbocker Opera - Stage Automation |   |   |   |   |   |
|---|---|---|---|---|---|
| # Hoist SH-4 existing drive   test runs 2026-05-19   operator M. Brown | with K. Austin (V&amp;D) |   |   |   |   |
| # Hung load: 1500 lb test weights + batten = 1840 lb |   |   |   |   |   |
| # CH1 SPEED ft/min | motor tach   CH2 POS ft   CH3 LOAD lb | load pins via amplifier LA-4   CH4 MOTOR A |   |   |   |
| # Scan rate 25 S/s | all channels.  CH3 amplifier bandwidth 1 kHz. |   |   |   |   |
| t\_s | run | speed\_fpm | pos\_ft | load\_lb | motor\_A |
| 0.00 | T1 | 0.0 | 4.00 | 1841 | 0.0 |
| 0.04 | T1 | 0.1 | 4.00 | 1840 | 0.0 |
| 0.08 | T1 | -0.0 | 4.00 | 1832 | 0.0 |
| 0.12 | T1 | -0.0 | 4.00 | 1842 | 0.0 |
| 0.16 | T1 | -0.0 | 4.00 | 1833 | 0.0 |
| 0.20 | T1 | 0.0 | 4.00 | 1843 | 0.0 |
| 0.24 | T1 | 0.0 | 4.00 | 1842 | 0.0 |
| 0.28 | T1 | 0.0 | 4.00 | 1843 | 0.0 |
| 0.32 | T1 | 0.0 | 4.00 | 1843 | 0.0 |
| 0.36 | T1 | 0.1 | 4.00 | 1841 | 0.0 |
| 0.40 | T1 | 0.0 | 4.00 | 1838 | 0.0 |
| 0.44 | T1 | 0.0 | 4.00 | 1839 | 0.0 |
| 0.48 | T1 | -0.0 | 4.00 | 1845 | 0.0 |
| 0.52 | T1 | 0.1 | 4.00 | 1838 | 0.0 |
| 0.56 | T1 | -0.0 | 4.00 | 1839 | 0.0 |
| 0.60 | T1 | -0.0 | 4.00 | 1837 | 0.0 |
| 0.64 | T1 | -0.1 | 4.00 | 1838 | 0.0 |
| 0.68 | T1 | -0.0 | 4.00 | 1839 | 0.0 |
| 0.72 | T1 | 0.0 | 4.00 | 1841 | 0.0 |
| 0.76 | T1 | -0.1 | 4.00 | 1839 | 0.0 |
| 0.80 | T1 | -0.1 | 4.00 | 1839 | 0.0 |
| 0.84 | T1 | -0.0 | 4.00 | 1838 | 0.0 |
| 0.88 | T1 | -0.0 | 4.00 | 1840 | 0.0 |
| 0.92 | T1 | -0.0 | 4.00 | 1835 | 0.0 |
| 0.96 | T1 | -0.0 | 4.00 | 1840 | 0.0 |
| 1.00 | T1 | 0.0 | 4.00 | 1845 | 0.0 |
| 1.04 | T1 | 0.0 | 4.00 | 1837 | 0.0 |
| 1.08 | T1 | 0.1 | 4.00 | 1840 | 0.0 |
| 1.12 | T1 | -0.0 | 4.00 | 1850 | 0.0 |
| 1.16 | T1 | 0.0 | 4.00 | 1837 | 0.0 |
| 1.20 | T1 | -0.0 | 4.00 | 1834 | 0.0 |
| 1.24 | T1 | 0.0 | 4.00 | 1839 | 0.0 |
| 1.28 | T1 | -0.0 | 4.00 | 1846 | 0.0 |
| 1.32 | T1 | -0.1 | 4.00 | 1847 | 0.0 |
| 1.36 | T1 | 0.0 | 4.00 | 1836 | 0.0 |
| 1.40 | T1 | 0.1 | 4.00 | 1842 | 0.0 |
| 1.44 | T1 | -0.0 | 4.00 | 1840 | 0.0 |
| 1.48 | T1 | -0.0 | 4.00 | 1838 | 0.0 |
| 1.52 | T1 | -0.0 | 4.00 | 1833 | 0.0 |
| 1.56 | T1 | -0.1 | 4.00 | 1844 | 0.0 |
| 1.60 | T1 | 0.1 | 4.00 | 1837 | 0.0 |
| 1.64 | T1 | 0.1 | 4.00 | 1841 | 0.0 |
| 1.68 | T1 | 0.1 | 4.00 | 1840 | 0.0 |
| 1.72 | T1 | 0.0 | 4.00 | 1847 | 0.0 |
| 1.76 | T1 | -0.0 | 4.00 | 1844 | 0.0 |
| 1.80 | T1 | -0.1 | 4.00 | 1836 | 0.0 |
| 1.84 | T1 | -0.0 | 4.00 | 1839 | 0.0 |
| 1.88 | T1 | 0.0 | 4.00 | 1844 | 0.0 |
| 1.92 | T1 | -0.0 | 4.00 | 1835 | 0.0 |
| 1.96 | T1 | -0.0 | 4.00 | 1839 | 0.0 |
| 2.00 | T1 | 0.0 | 4.00 | 1789 | 0.0 |
| 2.04 | T1 | 3.6 | 4.00 | 1908 | 32.9 |
| 2.08 | T1 | 7.2 | 4.00 | 1958 | 32.9 |
| 2.12 | T1 | 10.8 | 4.01 | 1952 | 33.0 |

… (2,810 more rows in the original file)

## Site\_check\_SH4\_2026-07-09.eml

[Open the file](inputs/Site_check_SH4_2026-07-09.eml) · email, 2 KB

```
From: Dennis Gilbert <dgilbert@knickerbockeropera.org>
To: Carmen Lindqvist <clindqvist@knickerbockeropera.org>
Cc: Malia Brown <mbrown@knickerbockeropera.org>
Date: Thu, 09 Jul 2026 16:48:12 -0400
Subject: SH-4 site check, what we found

Carmen,

Malia and I went through SH-4 on Tuesday and Wednesday. Here is the list.

Supply. DP-S3 circuit 14-16-18 is 208Y/120 like the rest of the stage. I had the recorder on it from June 30 to July 7: 206 to 210 V line to line, nothing outside that, balanced within 1 percent. Breaker is the 70 A one the drawing asks for.

Motor. Nameplate matches the appendix. It is strapped for low voltage. Megger 400 Mohm.

Brakes. Air gaps 0.4 on B1 and 0.4 on B2, both discs fine. Coil resistance the same on both within an ohm. I tried each by hand release with the test weights on, and each one holds 2,340 alone.

JB-4. All the old field wiring is landed and tagged. The slack switch has three wires, common, 13/14 and 11/12, all on terminals. I worked the lever and both contacts change over.

KB1 and KB2 in the new panel at Varick & Dunne: Malia saw them on the bench last week. Both are the three pole CK-9. All poles are brought out to terminals, so moving a wire is a ten minute job.

From Malia:
- When the crew lands the 2,000 lb test weight on the batten the batten drops 3/8 in. Same on all four lines.
- We changed the motor coupling insert in March. Lined it up with a straightedge, the laser kit was out on loan. It runs smooth enough by hand but I would not swear to it.
- Gear oil changed the same day. No metal in it.
- Head block bearings were regreased in May, before the test runs.

Nothing in the store for this job apart from fuses, terminals and wire. No spare rectifiers, no spare encoder, no resistor.

Dennis Gilbert
House Head Electrician
Knickerbocker Opera
```

## VD-2614\_Calcs\_RevB.xlsx

[Open the file](inputs/VD-2614_Calcs_RevB.xlsx) · Excel workbook, 17 KB

**Sheet: Inputs**

| VD-2614  SH-4 controls retrofit  -  Calculations |   |   |   |
|---|---|---|---|
| Varick &amp; Dunne Motion Systems PLLC   Rev B  2026-07-02   by KA  chk HE |   |   |   |
| Item | Value | Unit | Source |
| Rated payload | 2000 | lb | Basis of Design 3.1 |
| Batten and rigging | 340 | lb | Basis of Design 3.1 |
| Gross load | 2340 | lb |   |
| Maximum speed | 200 | ft/min | Basis of Design 3.2 |
| Acceleration / deceleration | 3 | ft/s2 | selected |
| S-curve time | 1.25 | s | see report section 5 |
| Drum pitch diameter | 12 | in | Basis of Design table 1 |
| Gear ratio | 30.4 | - | Basis of Design table 1 |
| Mechanical efficiency | 0.95 | - | Basis of Design table 1 |
| Rotating inertia at motor shaft | 0.101 | kg m2 | Basis of Design table 1 |
| Motor rated power | 15 | hp | nameplate |
| Motor rated speed | 1765 | rpm | nameplate |
| Motor rated voltage | 230 | V | nameplate |
| Brake nominal torque, each | 100 | N m | BKS-100 data |
| Brake closing time | 50 | ms | BKS-100 data |
| Contactor drop-out | 20 | ms | CK-9 data |
| Safety controller input filter | 3 | ms | SC-20 data |
| Safety controller task | 20 | ms | SC-20 data |
| Safety controller output | 5 | ms | SC-20 data |
| Chopper turn-on | 390 | V dc | drive data |
| Braking resistor | 15 | ohm | drive data |
| Encoder pulses per rev | 2048 | ppr | encoder data |

**Sheet: Hoisting**

| Motor duty, hoisting at gross load and maximum speed |   |   |   |
|---|---|---|---|
| VD-2614 Rev B |   |   |   |
| Step | Value | Unit | Note |
| Motor speed at maximum speed | 1935.32 | rpm |   |
| Motor rated torque | 60.5177 | N m |   |
| Full torque available up to | 1765 | rpm | 230 V, 60 Hz. Constant power above |
| Torque available at maximum speed | 55.1916 | N m |   |
| Load torque at motor, hoisting | 54.9248 | N m |   |
| Utilisation | 0.9952 | - | not more than 1.00   OK |
| Output frequency, approx. | 65.7108 | Hz |   |
| Linear acceleration torque | 5.1212 | N m |   |
| Rotor acceleration torque | 18.4224 | N m |   |
| Peak torque / torque available | 1.4217 | - | not more than 1.50   OK |

**Sheet: Stopping**

| Category 0 stop, lowering gross load from maximum speed, one brake |   |   |   |
|---|---|---|---|
| VD-2614 Rev B |   |   |   |
| Step | Value | Unit | Note |
| Response: filter + task + output | 28 | ms |   |
| Contactor drop-out | 20 | ms |   |
| Brake closing | 50 | ms | B1 and B2 identical |
| Time to brake torque | 98 | ms |   |
| Speed | 1.016 | m/s |   |
| Travel before brake torque | 0.0996 | m | at constant speed |
| Load torque at motor | 52.1786 | N m | efficiency 1.0 |
| Total inertia at motor | 0.1277 | kg m2 |   |
| Deceleration | 1.8777 | m/s2 | one brake, nominal torque |
| Braking travel | 0.2749 | m |   |
| Stopping distance | 14.7415 | in | limit 18.0 in   OK |

**Sheet: Regeneration**

| Braking resistor, lowering gross load at maximum speed |   |   |   |
|---|---|---|---|
| VD-2614 Rev B |   |   |   |
| Step | Value | Unit | Note |
| Speed | 1.016 | m/s |   |
| Power returned, steady lowering | 10.0461 | kW |   |
| Chopper power available | 10.14 | kW |   |
| Utilisation | 0.9907 | - | not more than 1.00   OK |
| Resistor continuous rating | 2 | kW | see open query Q2 |

**Sheet: Encoder**

| Motor encoder signal |   |   |   |
|---|---|---|---|
| VD-2614 Rev B |   |   |   |
| Step | Value | Unit | Note |
| Motor speed at maximum speed | 1935.32 | rpm |   |
| Channel frequency | 66.0591 | kHz | A or B |
| Count rate, x4 | 264.236 | kHz | see open query Q1 |

**Sheet: Cue times**

| Cue times at Rev B settings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| t = D/v + v/a + ts |   |   |   |   |   |   |   |   |   |   |
| Cue | Description | Dir | Travel ft | Payload lb | v ft/min | a ft/s2 | ts s | Time s | Required s | Result |
| TRV-03 | Act I garden wall, preset | UP | 39 | 1240 | 60 | 3 | 1.25 | 40.5833 |   | preset |
| TRV-07 | Act I garden wall in | DOWN | 37 | 1240 | 200 | 3 | 1.25 | 13.4611 | 14 | OK |
| TRV-19 | Act I garden wall out | UP | 37 | 1240 | 200 | 3 | 1.25 | 13.4611 | 13.5 | OK |
| TRV-31 | Act III ceiling in | DOWN | 40 | 1620 | 200 | 3 | 1.25 | 14.3611 | 15.2 | OK |
| TRV-44 | Act III ceiling out | UP | 40 | 1620 | 200 | 3 | 1.25 | 14.3611 | 14.5 | OK |
| TUR-01 | Act I palace front, preset | UP | 39 | 2000 | 60 | 3 | 1.25 | 40.5833 |   | preset |
| TUR-04 | Act I palace front in | DOWN | 41 | 2000 | 200 | 3 | 1.25 | 14.6611 | 16 | OK |
| TUR-12 | Act I palace front out | UP | 41 | 2000 | 200 | 3 | 1.25 | 14.6611 | 15.2 | OK |
| TUR-21 | Act II riddle screen in | DOWN | 34 | 1880 | 200 | 3 | 1.25 | 12.5611 | 14.5 | OK |
| TUR-26 | Act II riddle screen out | UP | 34 | 1880 | 200 | 3 | 1.25 | 12.5611 | 13 | OK |
| TUR-33 | Act III palace front in | DOWN | 41 | 2000 | 200 | 3 | 1.25 | 14.6611 | 18 | OK |
| TUR-38 | Act III palace front, slow rise | UP | 41 | 2000 | 87 | 3 | 1.25 | 30.0092 | 30 | OK |
| MAG-05 | Act I star drop in | DOWN | 35 | 620 | 200 | 3 | 1.25 | 12.8611 | 13 | OK |
| MAG-11 | Act I star drop out | UP | 35 | 620 | 200 | 3 | 1.25 | 12.8611 | 13 | OK |
| MAG-14 | Act I star drop, float | DOWN | 31 | 620 | 42.7 | 3 | 1.25 | 45.0469 | 45 | OK |
| MAG-22 | Act II temple in | DOWN | 31 | 1450 | 200 | 3 | 1.25 | 11.6611 | 11.8 | OK |
| MAG-30 | Act II temple out | UP | 31 | 1450 | 200 | 3 | 1.25 | 11.6611 | 12 | OK |
| MAG-36 | Finale temple, slow rise | UP | 28 | 1450 | 28.7 | 3 | 1.25 | 59.946 | 60 | OK |

## VD-2614\_Design\_Report\_RevB.pdf

[Open the file](inputs/VD-2614_Design_Report_RevB.pdf) · PDF, 102 KB

```
--- page 1 of 3 ---
VD-2614-R   Rev B   2026-07-02
Page 1
VD-2614 Scenery Hoist SH-4 controls retrofit
Design report, Revision B - issued for release
Client
Knickerbocker Opera Association, Stage Automation & Controls
Prepared by
Kevin Austin, controls designer
Checked by
Hassan Edwards, PE, principal
Date
July 2, 2026
Firm
Varick & Dunne Motion Systems PLLC, 21-07 41st Avenue, Long Island City, NY
1 Scope
The 2011 drive, relay logic and console of scenery hoist SH-4 are replaced by a new drive panel, a safety controller, a
motion controller and a load-measuring channel with logging. The motor, gear unit, drum, ropes, both brakes and the
limit switches stay. Structural and rope calculations are outside this report; the shock load with both brakes applied
together is covered by the client's structural file S-114.
The panel has been built to the Rev A power layout and is on the bench at our shop. Rev B closes the client
comments on Rev A. Subject to the open queries in section 9 we consider the design suitable for release.
2 Documents in this issue
Document
Title
Rev
VD-2614-R
Design report (this document), with Appendix D vendor data
B
VD-2614-C
Calculations, Excel
B
VD-2614-E
Schematics, 6 sheets
B
VD-2614-IO
Input / output list, Excel
B
SH4_params
Drive parameter file
B
SH4_cues
Cue file
B
SH4_HoistCtl
Controller program, structured text
B
3 Hoisting duty
At 200 ft/min the motor turns at 1,935 rpm, above its rated 1,765 rpm, and works in the constant-power range. At gross
load, 2,340 lb, the load torque at the motor shaft is 54.9 N m. Torque available at that speed is 55.2 N m (60.5 N m x
1765 / 1935). Utilization is 99.5 %. Peak torque during acceleration at 3.0 ft/s2 is 142 % of the torque available, inside
the 150 % limit. One speed and one acceleration are therefore used for every fast cue.
4 Emergency stop
On an emergency stop the safety controller removes drive torque and drops both brake contactors. B1 and B2 are
identical units with a closing time of 50 ms. With one brake failed, the time from the input to brake torque is 98 ms and
the stopping distance from 200 ft/min with the gross load is 14.7 in, against a limit of 18.0 in. See calculation sheet
"Stopping".
5 Hoist vibration
Test runs on the existing drive were logged on May 19, 2026 with an 1,840 lb gross load. Run T1, at the full existing
speed of 160 ft/min, was analysed. The load signal shows a steady oscillation of about +/- 27 lb at 0.81 Hz for as long
as the hoist is moving (figure 1). We take this to be the vertical bounce of the load on its ropes.

--- page 2 of 3 ---
VD-2614-R   Rev B   2026-07-02
Page 2
Figure 1. Run T1. Top, load signal. Bottom, spectrum of the constant-speed part.
A ramp whose S-curve time equals one period of a vibration does not excite it. P-151 is set to 1.25 s (1 / 0.81 Hz =
1.23 s, rounded up). A notch filter at 0.81 Hz, 20 dB deep, is added in the speed controller so that the loop does not
respond to the mode (P-330 to P-333). The cost in cue time is 1.15 s per move against the factory S-curve, which the
200 ft/min speed recovers.
6 Braking energy
Lowering the gross load at 200 ft/min returns 10.05 kW to the drive. The chopper with 15 ohm at 390 V dc absorbs
10.14 kW. Resistor BR-15-2000 is rated 2.0 kW continuous; see query Q2.
7 Controller program
The program loads one cue at a time from the cue file, waits for GO, enables the drive, releases the brakes, runs the
drive positioner to the end trim and sets the brakes. Overspeed, overload, slack rope, brake feedback and
end-of-travel slowdown are handled in the program. Emergency stop, final limits, STO and the brake contactors are
handled in the safety controller.
Fault reset returns the sequence to the step at which the fault occurred.
8 Load measurement and cue times
The four load pins are summed in amplifier LA-4 and read by the controller at every scan (20 ms). The signal serves
the overload and slack-rope trips and is logged at 50 samples per second. The amplifier stays at its factory bandwidth
of 1 kHz so that the trips are not delayed.
Cue times at Rev B settings, all with 3.0 ft/s2 and 1.25 s:
Cue
Travel ft
Speed ft/min
Time s
Required s
TRV-07
37
200
13.5
14.0 max
TRV-19
37
200
13.5
13.5 max
TRV-31
40
200
14.4
15.2 max
TRV-44
40
200
14.4
14.5 max
TUR-04
41
200
14.7
16.0 max
TUR-12
41
200
14.7
15.2 max

--- page 3 of 3 ---
VD-2614-R   Rev B   2026-07-02
Page 3
Cue
Travel ft
Speed ft/min
Time s
Required s
TUR-21
34
200
12.6
14.5 max
TUR-26
34
200
12.6
13.0 max
TUR-33
41
200
14.7
18.0 max
TUR-38
41
87.0
30.0
30.0 +/- 0.5
MAG-05
35
200
12.9
13.0 max
MAG-11
35
200
12.9
13.0 max
MAG-14
31
42.7
45.0
45.0 +/- 0.5
MAG-22
31
200
11.7
11.8 max
MAG-30
31
200
11.7
12.0 max
MAG-36
28
28.7
59.9
60.0 +/- 0.5
9 Open queries to client
No.
Query
Q1
The motor encoder gives 264 kHz at 200 ft/min when counted x4 (2048 ppr). The encoder card accepts 100 kHz. Should
we change to a 512 ppr encoder? Delivery is five weeks.
Q2
The resistor is rated 2.0 kW but the chopper peak is above 10 kW. Does the client want a 10 kW resistor? It would not fit
the present roof of the panel.
Q3
The S-curve time of 1.25 s makes starts and stops softer than at present. Please confirm that stage management accepts
this.
```

## VD-2614\_IO\_List\_RevB.xlsx

[Open the file](inputs/VD-2614_IO_List_RevB.xlsx) · Excel workbook, 9 KB

**Sheet: IO**

| VD-2614-IO  SH-4 input / output list |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Varick &amp; Dunne Motion Systems PLLC   Rev B  2026-07-02   KA |   |   |   |   |   |   |   |   |   |
| Address | Card / ch | Tag | Device | Contact / signal | State when healthy | Field cable | Terminal | Schematic sheet | Remark |
| %IX0.0 | DI-1 / 0 | xEstopOK | SC1 monitor output | solid state | 1 | internal | X1-1 | 4 |   |
| %IX0.1 | DI-1 / 1 | xFinalUpOK | LS1 final limit, up | NC | 1 | W-LS1 | X1-2 | 5 | second contact to SC1 |
| %IX0.2 | DI-1 / 2 | xFinalDnOK | LS2 final limit, down | NC | 1 | W-LS2 | X1-3 | 5 | second contact to SC1 |
| %IX0.3 | DI-1 / 3 | xBrk1Open | B1 microswitch | NO, closes when released | 0 at rest | W-B1 | X1-4 | 5 |   |
| %IX0.4 | DI-1 / 4 | xBrk2Open | B2 microswitch | NO, closes when released | 0 at rest | W-B2 | X1-5 | 5 |   |
| %IX0.5 | DI-1 / 5 | xDrvReady | Drive relay 1 | NO, closes when ready | 1 | internal | X1-6 | 5 |   |
| %IX0.6 | DI-1 / 6 | xSlackSw | LS3 slack rope switch | NC, opens on slack | 1 | W-LS3 | X1-7 | 5 | existing switch reused |
| %IX0.7 | DI-1 / 7 | xGoPB | Console GO | NO | 0 | W-CON | X1-8 | 5 |   |
| %IX1.0 | DI-1 / 8 | xStopPB | Console STOP | NC | 1 | W-CON | X1-9 | 5 |   |
| %IX1.1 | DI-1 / 9 | xResetPB | Console RESET | NO | 0 | W-CON | X1-10 | 5 |   |
| %IX1.2 | DI-1 / 10 | xEnableDM | Operator dead-man | NO, 1 = held | 0 | W-CON | X1-11 | 5 |   |
| %IX1.3 | DI-1 / 11 | xPhaseOK | PM1 phase monitor | NO, closes when healthy | 1 | internal | X1-12 | 5 |   |
| %IX1.4 | DI-1 / 12 | xResTempOK | Braking resistor thermostat | NC, opens at 200 C | 1 | W-RB | X1-13 | 5 |   |
| %IX1.5 | DI-1 / 13 | - | spare |   |   |   | X1-14 | 5 |   |
| %IX1.6 | DI-1 / 14 | - | spare |   |   |   | X1-15 | 5 |   |
| %IX1.7 | DI-1 / 15 | - | spare |   |   |   | X1-16 | 5 |   |
| %QX0.0 | DO-1 / 0 | xBrk1 | Release request B1 to SC1 | 24 V dc | 0 at rest | internal | X2-1 | 4 | gated by SC1 |
| %QX0.1 | DO-1 / 1 | xBrk2 | Release request B2 to SC1 | 24 V dc | 0 at rest | internal | X2-2 | 4 | gated by SC1 |
| %QX0.2 | DO-1 / 2 | xDrvRun | Drive DI1 enable | 24 V dc | 0 at rest | internal | X2-3 | 5 |   |
| %QX0.3 | DO-1 / 3 | xFaultLamp | Console lamp, fault | 24 V dc | 0 | W-CON | X2-4 | 5 |   |
| %QX0.4 | DO-1 / 4 | xMovingLamp | Console lamp, moving | 24 V dc | 0 | W-CON | X2-5 | 5 |   |
| %QX0.5 | DO-1 / 5 | xAtTrim | Console lamp, at trim | 24 V dc | - | W-CON | X2-6 | 5 |   |
| %QX0.6 | DO-1 / 6 | - | spare |   |   |   | X2-7 | 5 |   |
| %QX0.7 | DO-1 / 7 | - | spare |   |   |   | X2-8 | 5 |   |
| %IW64 | AI-1 / 0 | iLoadRaw | Load pins via amplifier LA-4 | 4-20 mA, 0-4000 lb | - | W-LC, screened | X3-1/2 | 6 | LA-4 SW2 at 1 kHz |
| %IW66 | AI-1 / 1 | - | spare |   |   |   | X3-3/4 | 6 |   |
| %ID72 | Fieldbus node 12 | diDrumPos | Drum absolute encoder | 8192 counts/rev | - | W-ENC2 | - | 5 |   |
| %IW80 | Fieldbus node 14 | wDrvStatus | Drive status word | - | - | internal | - | 5 |   |
| %IW82 | Fieldbus node 14 | iDrvSpeed | Drive actual speed | rpm | - | internal | - | 5 |   |

## VD-2614\_Schematics\_RevB.pdf

[Open the file](inputs/VD-2614_Schematics_RevB.pdf) · PDF, 19 KB

```
--- page 1 of 6 ---
SH-4 SCENERY HOIST CONTROLS RETROFIT
Knickerbocker Opera Association, New York, NY
INDEX AND NOTES
Varick & Dunne Motion Systems PLLC
VD-2614-E
DRN KA  CHK HE
SHEET 1 OF 6
REV B   2026-07-02
1
2
3
4
5
6
7
8
SH-4 SCENERY HOIST  -  ELECTRICAL SCHEMATICS
1
Index and notes
2
Power: supply, drive, motor, braking resistor
3
Brakes B1 and B2
4
Safety controller, STO, brake contactor coils
5
Controller digital inputs and outputs
6
Load measurement
NOTES
1.  Contacts are drawn with the equipment without power, hoist at mid travel, ropes tight, no push button pressed.
2.  Wire 14 AWG control, 18 AWG signal, 6 AWG motor and supply unless marked.
3.  Existing field devices are marked (E). Field cables W-LS1, W-LS2, W-LS3, W-B1, W-B2 are reused, all cores landed at JB-4.
4.  24 V dc from PS1, 10 A. 0 V bonded at one point in the panel.
5.  Panel built to Rev A power layout, tag SH4-CP1. Changes after Rev A: logic inputs, analog channel, brake contactor KB2 added.
6.  Screens of analog and encoder cables earthed at panel gland.
7.  Symbols: contactor poles 1-2, 3-4, 5-6; auxiliary contact 21-22.
REVISIONS
A   2026-06-05   Issued for client comment
B   2026-07-02   Second brake contactor added per client comment 4. Drum encoder moved to fieldbus. Issued for release.

--- page 2 of 6 ---
SH-4 SCENERY HOIST CONTROLS RETROFIT
Knickerbocker Opera Association, New York, NY
POWER
Varick & Dunne Motion Systems PLLC
VD-2614-E
DRN KA  CHK HE
SHEET 2 OF 6
REV B   2026-07-02
1
2
3
4
5
6
7
8
SUPPLY FROM DP-S3, CIRCUIT 14-16-18
208Y/120 V, 3 PH, 4 W, 60 Hz
L1
L2
L3
Q1  70 A
LR1 3 %
to PM1 phase monitor, PS1, control transformer
K1
A1  DRIVE
Kestrel K4-2-046-HD   46 A
parameters: SH4_params_RevB.csv
R
S
T
U
V
W
M1 (E)
3 ~
15 hp, 230 V connection, 36 A, 1765 rpm
Separate fan FN1, 120 V
DC+
PB
RB1   15 ohm, 2.0 kW
BR-15-2000, on panel roof
thermostat to sheet 5
ENC1  2048 ppr HTL
on motor NDE, to A1 card E-HTL
ENC
PROTECTION AND CABLE SCHEDULE
Q1
70 A, 3 pole, 22 kA at 240 V
LR1
3 %, 45 A, 208/240 V
K1
Line contactor, 60 A AC-1, closed by panel ON
A1
Input 44 A at 208 V, full load
W-M1
4 x 6 AWG screened, 85 ft
W-RB
2 x 10 AWG high temperature, 8 ft
W-ENC1
4 x 2 x 22 AWG screened, 90 ft
PM1
Phase monitor, loss and reversal
PS1
24 V dc, 10 A
FN1
Motor fan, 120 V, fused F3, 2 A

--- page 3 of 6 ---
SH-4 SCENERY HOIST CONTROLS RETROFIT
Knickerbocker Opera Association, New York, NY
BRAKES B1 AND B2
Varick & Dunne Motion Systems PLLC
VD-2614-E
DRN KA  CHK HE
SHEET 3 OF 6
REV B   2026-07-02
1
2
3
4
5
6
7
8
From Q4, 10 A, 2 pole.  208 V between L1 and L2
L1
L2
1
2
KB1
3
4
G1
RECTIFIER GR-2
1
2
3
4
5
6
KB1
5
6
96 V
B1 (E)   BKS-100
cable W-B1, 2 x 14 AWG
microswitch to sheet 5
1
2
KB2
3
4
G2
RECTIFIER GR-2
1
2
3
4
5
6
96 V
B2 (E)   BKS-100
cable W-B2, 2 x 14 AWG
microswitch to sheet 5
5
6
KB2
KB1, KB2: CK-9. Coils on sheet 4.   W-B1, W-B2 run in separate conduits to the motor platform.

--- page 4 of 6 ---
SH-4 SCENERY HOIST CONTROLS RETROFIT
Knickerbocker Opera Association, New York, NY
SAFETY CONTROLLER
Varick & Dunne Motion Systems PLLC
VD-2614-E
DRN KA  CHK HE
SHEET 4 OF 6
REV B   2026-07-02
1
2
3
4
5
6
7
8
SC1
Sentra SC-20
project SH4_SAFE
+24 V
I1
Stage manager desk E-stop, ch 1
I2
Stage manager desk E-stop, ch 2
I3
Fly floor console E-stop, ch 1
I4
Fly floor console E-stop, ch 2
I5
LS1 (E) final limit up, contact 1
I6
LS2 (E) final limit down, contact 1
I7
KB1 21-22 and KB2 21-22 in series
I8
Safety reset, console key
Q1
A1 STO channel 1
Q2
A1 STO channel 2
Q3
KB1
A1 - A2
Q4
KB2
A1 - A2
Q5
xEstopOK to DI-1/0 (sheet 5)
0 V
I9
xBrk1 from DO-1/0
I10
xBrk2 from DO-1/1
Q3 = I9 AND safety chain healthy.  Q4 = I10 AND safety chain healthy.  Q1, Q2, Q3, Q4 drop in the same task when I1 to I6 open.
After I1 to I6 close again SC1 needs I8 before the outputs can return. Supply 24 V dc from PS1, fuse F6.

--- page 5 of 6 ---
SH-4 SCENERY HOIST CONTROLS RETROFIT
Knickerbocker Opera Association, New York, NY
DIGITAL INPUTS AND OUTPUTS
Varick & Dunne Motion Systems PLLC
VD-2614-E
DRN KA  CHK HE
SHEET 5 OF 6
REV B   2026-07-02
1
2
3
4
5
6
7
8
+24 V
DI-1
0
from SC1 Q5, sheet 4
X1-1
21
22
1
LS1 (E) contact 2, final limit up
X1-2
21
22
2
LS2 (E) contact 2, final limit down
X1-3
3
B1 microswitch
X1-4
4
B2 microswitch
X1-5
5
A1 relay 1, drive ready
X1-6
13
14
6
LS3 (E) slack rope switch
X1-7
7
S1 GO
X1-8
8
S2 STOP
X1-9
9
S3 RESET
X1-10
10
S4 dead-man
X1-11
11
PM1 phase monitor
X1-12
12
RB1 thermostat
X1-13
DO-1
0
xBrk1 to SC1 I9
X2-1
1
xBrk2 to SC1 I10
X2-2
2
A1 DI1 enable
X2-3
3
H1 fault lamp
X2-4
4
H2 moving lamp
X2-5
5
H3 at-trim lamp
X2-6
FIELDBUS
Node 2    controller PX-3
Node 12   ENC2 drum absolute encoder, 8192 counts/rev
Node 14   A1 drive: control, status, speed, target, rates
Node 20   console panel HMI, cue file
Watchdog 60 ms. On loss the drive trips.

--- page 6 of 6 ---
SH-4 SCENERY HOIST CONTROLS RETROFIT
Knickerbocker Opera Association, New York, NY
LOAD MEASUREMENT
Varick & Dunne Motion Systems PLLC
VD-2614-E
DRN KA  CHK HE
SHEET 6 OF 6
REV B   2026-07-02
1
2
3
4
5
6
7
8
LP1
W-LP1, 6-wire, screened
CH1
LP2
W-LP2, 6-wire, screened
CH2
LP3
W-LP3, 6-wire, screened
CH3
LP4
W-LP4, 6-wire, screened
CH4
Load pins at head blocks, lines 1 to 4
LA-4
SUMMING AMPLIFIER
SW2-1 OFF
SW2-2 OFF
Span 4000 lb = 20 mA
Zero 0 lb = 4 mA
OUT+
OUT-
W-LC, 2 x 18 AWG screened, 40 ft
AI-1
channel 0, 4-20 mA
X3-1
X3-2
iLoadRaw  %IW64
LA-4 supply 24 V dc from PS1, fuse F8. LA-4 mounted in JB-4 on the grid. Calibrated with 1500 lb test weights, 2026-05-19.
```

## VD-2614\_Vendor\_Data\_AppxD.pdf

[Open the file](inputs/VD-2614_Vendor_Data_AppxD.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
VD-2614 Appendix D   Rev B   2026-07-02
Page 1
Appendix D - Manufacturers' data, extracts
Assembled for VD-2614, SH-4. Only the pages used for the design are reproduced.
D1 Motor (existing) - Ostrand Electric, frame 254TC, catalog 15-4-254TC
Item
Value
Rated power
15 hp, 60 Hz, continuous duty
Voltage / current
230 / 460 V, 36.0 / 18.0 A. Connected low voltage (YY)
Rated speed
1765 rpm, 4 pole
Power factor / efficiency
0.84 / 91.7 %
Breakdown torque
260 % of rated at rated voltage and frequency
Maximum mechanical speed
2700 rpm
Insulation
Class F, PTC thermistors fitted, separately driven fan 120 V
Serial
OE 254-88130, 2011
D2 Drive - Halvorsen Drives, Kestrel K4-2-046-HD, 240 V class
Item
Value
Mains
200 to 240 V, 3 phase, 50/60 Hz
Output voltage
0 to mains voltage, 3 phase
Output frequency
0 to 200 Hz
Output current
46 A continuous heavy duty; 69 A for 60 s in 600 s
Braking chopper
built in. Turn-on 390 V dc, fixed. Smallest resistor 10 ohm
DC bus overvoltage trip
410 V dc
Safe torque off (STO)
two channels. Torque removed not more than 10 ms after the inputs drop
Encoder card E-HTL
incremental HTL, 10 to 30 V. Maximum input frequency 100 kHz (channel A or B)
P-101 to P-106 Motor data. Enter the nameplate values for the connection used. The drive takes the motor flux from the ratio P-102 /
P-104 and holds it for as long as the output voltage allows.
P-150 / P-152 Acceleration, deceleration. Peak rate during the ramp. The ramp from rest to speed v takes v/a + P-151.
P-151 S-curve time. Time, in seconds, for the rate to build from zero to its set value, and to fall back. Applies to every ramp. Travel
during a ramp from or to rest is v (v/a + P-151) / 2. For a complete move over distance D: t = D/v + v/(2 a) + v/(2 d) + P-151.
P-215 Brake release torque threshold. Percent of motor rated torque. With the brake closed and RUN active, the drive builds torque
against the brake; status bit 9 (TQPROVEN) is set when the threshold is reached and the motor current agrees with the torque estimate.
With P-215 = 0 the bit is set together with RUN.
P-216 Torque preset source. 0 none. 1 fieldbus word 6, percent of rated torque, written by the controller. 2 value stored at the last stop.
P-330 to P-333 Notch filter. Acts on the speed controller output. Intended for mechanical resonances above the speed loop bandwidth.
A notch inside the bandwidth reduces phase margin and load stiffness.
Sizing the resistor. Use the largest mechanical power returned to the motor shaft, which occurs at the start of deceleration at full speed,
and include the rotating masses. If the chopper cannot absorb the power, the bus rises and the drive trips (F07 overvoltage). Average
power over the duty cycle shall not exceed the continuous rating of the resistor.
Braking resistor BR-15-2000: 15 ohm, 2.0 kW continuous. Short time 6 x continuous for 20 s, provided the average over 90 s is within
the continuous rating. Thermostat NC, 200 C.

--- page 2 of 3 ---
VD-2614 Appendix D   Rev B   2026-07-02
Page 2
D3 Brakes B1 and B2 (existing) - Brevik Spring Brakes, BKS-100, with rectifier GR-2
Spring applied, electrically released, two-face disc brake. Coil 96 V dc. Fitted in tandem on the motor non-drive end.
Item
Symbol
Value
Nominal torque, each brake
MB
100 N m
Release time
t2
90 ms
Closing time, coil switched on the DC side
t1 DC
50 ms
Closing time, coil switched on the AC side
t1 AC
230 ms
Maximum speed
3000 rpm
Friction work per stop, allowed
18 kJ
Air gap, new / readjust at
0.3 / 0.9 mm
Closing times run from the opening of the contactor to full torque. Before t1 has passed no torque may be assumed.
In service the torque of a run-in disc at speed may fall to 80 % of MB. Use this value when verifying stopping distances.
Rectifier GR-2 terminals
Terminals
Connection
1 - 2
AC supply 200 to 240 V, through the brake contactor
3 - 4
DC circuit. Contact of the brake contactor, or link when only the AC supply is switched
5 - 6
Brake coil. Varistor fitted across 5 - 6
D4 Brake contactors KB1, KB2 - CK-9, 3 pole
Item
Value
Main poles
3 NO: 1-2, 3-4, 5-6. 9 A AC-3; 5 A DC-3 at 110 V dc on one pole
Coil
24 V dc, with built-in suppressor
Drop-out time
20 ms, with the built-in suppressor
Auxiliary
1 NC mirror contact 21-22
D5 Safety controller SC1 - Sentra SC-20
Item
Value
Input filter
3 ms
Task period
20 ms as configured (project SH4_SAFE, checksum 7C1E)
Output switching
5 ms
Response time
An input that changes just after it is read is seen in the next task and acted on at the end of it. Worst
case is input filter + two task periods + output switching
Outputs used
Q1/Q2 drive STO (both channels). Q3 KB1. Q4 KB2. All drop in the same task

--- page 3 of 3 ---
VD-2614 Appendix D   Rev B   2026-07-02
Page 3
D6 Load pin amplifier LA-4 - Tarrow Instruments
Sums four load pins. Output 4 to 20 mA. Low-pass filter, 2 pole, set on switch SW2. Accuracy 0.1 % of span.
SW2-1
SW2-2
Cut-off (-3 dB)
Step response, 10 to 90 %
OFF
OFF
1 kHz (factory)
0.35 ms
ON
OFF
100 Hz
3.5 ms
OFF
ON
10 Hz
35 ms
ON
ON
1 Hz
350 ms
D7 Controller and analog input - Sentra PX-3 with AI-1
Item
Value
AI-1 conversion
16 bit, 5 ms for all channels, no smoothing as configured
Range
4 to 20 mA = 0 to 27648
Main task
20 ms, the fastest this controller supports with the HMI option
Logger
one sample per channel per main task, 3000 samples, ring buffer
D8 Encoders
Item
Motor encoder ENC1
Drum encoder ENC2
Type
incremental, HTL push-pull, A, B, Z and inverse
absolute, multiturn, fieldbus
Resolution
2048 pulses per revolution
8192 counts per revolution
Maximum speed
6000 rpm
3000 rpm
Maximum output frequency
160 kHz
-
D9 Slack rope switch LS3 (existing) - Marlow ML-12
Roller lever, snap action, one changeover contact. 13-14 open at rest, closes when the lever moves (slack). 11-12
closed at rest, opens when the lever moves (positive opening). 24 V dc, 2 A.
D10 Final limit switches LS1, LS2 (existing) - Marlow ML-22
Plunger, two NC contacts with positive opening. Contact 1 to SC1, contact 2 to controller.
```
