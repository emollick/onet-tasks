# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cell4\_config\_extract.cfg

[Open the file](inputs/Cell4_config_extract.cfg) · CFG file, 2 KB

```
EIO:CFG_1.0:6:0::
#
# Cell 4 - extract, system parameters   Anderson Creek Refractories
# saved with the program modules 2026-10-16 15:06
#
EIO_SIGNAL:

      -Name "diCarInPos" -SignalType "DI" -Device "D652_1" -Label "Kiln car located on turntable" -DeviceMap "0"
      -Name "diClampMade" -SignalType "DI" -Device "D652_1" -Label "Clamp closed, pressure switch + reed" -DeviceMap "1"
      -Name "diClampOpen" -SignalType "DI" -Device "D652_1" -Label "Clamp open reed" -DeviceMap "2"
      -Name "diPackReady" -SignalType "DI" -Device "D652_1" -Label "Pack against fence on take-off table" -DeviceMap "3"
      -Name "diAirOK" -SignalType "DI" -Device "D652_1" -Label "Cell air above 4.8 bar" -DeviceMap "4"
      -Name "doClamp" -SignalType "DO" -Device "D652_1" -Label "Clamp, 1 = close" -DeviceMap "0" -Access "All"
      -Name "doTableHold" -SignalType "DO" -Device "D652_1" -Label "Hold take-off table" -DeviceMap "1" -Access "All"
      -Name "doCarRelease" -SignalType "DO" -Device "D652_1" -Label "Release car to transfer" -DeviceMap "2" -Access "All"
      -Name "aiDeckLaser" -SignalType "AI" -Device "D651_1" -Label "Deck laser, mm to surface" -DeviceMap "0-15"\
      -MaxLog 600 -MaxPhys 10 -MaxPhysLimit 10 -MaxBitVal 65535 -MinLog 0 -MinPhys 0

SYS:CFG_1.0:6:0::
#
CAB_TASKS:

      -Name "T_ROB1" -Type "NORMAL" -MotionTask
      -Name "T_COMM" -Type "SEMISTATIC"

CAB_TASK_MODULES:

      -File "HOME:/CELL4/MainSet.mod" -ModName "MainSet" -Task "T_ROB1"
      -File "HOME:/CELL4/PickPlace.mod" -ModName "PickPlace" -Task "T_ROB1"
      -File "HOME:/CELL4/Recipe.mod" -ModName "Recipe" -Task "T_ROB1"
      -File "HOME:/CELL4/CommTask.mod" -ModName "CommTask" -Task "T_COMM"

SYS_MISC:

      -Name "NoOfRetry" -Value 4

MOC:CFG_6.0:6:1::
#
ROBOT:

      -name "ROB_1" -use_robot_type "ROB1_6700_200_2.60" -rec_conf "FIXED"

MOTION_SUP:

      -name "rob1_1" -path_col_detect_on -path_col_detect_level 100\
      -jog_col_detect_on -jog_col_detect_level 100
```

## Cell4\_handover\_notes.docx

[Open the file](inputs/Cell4_handover_notes.docx) · Word document, 38 KB

Sinking Valley Automation, Inc., Altoona, PA. Job 2417.  
Prepared by Dennis Adams, 22 May 2024, for Anderson Creek Refractories Co. Plant entries at the back are kept by J. Vargas.

#### 1. What the cell does

The robot takes packs of green brick from the press take-off table and sets them on a kiln car standing on the turntable, to the patterns in drawing SP-400. Parallel courses and cross courses alternate. The gripper has one fixed jaw and one moving jaw. The table fence lines every pack up with the fixed jaw, so the pick point does not change with the size of brick.

When a car is located the robot asks the kiln office PC what load it is. For a new load it reads the bare deck with the laser at four corners and sets every course from that height. If the cell is stopped part way through a car and started again from main, it recognises the load and carries on from the next pack.

#### 2. Equipment

| **Item**         | **Data**                                                                                                                                                                               |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Robot            | ABB IRB 6700-200/2.60, floor mounted. Rated handling capacity 200 kg                                                                                                                   |
| Controller       | IRC5, RobotWare 6.08                                                                                                                                                                   |
| Gripper          | 84.2 kg with laser and hoses. Rigid mounting, no breakaway                                                                                                                             |
| Clamp            | 80 bore cylinder, 190 stroke. Close command to clamp made is 0.55 to 0.60 s at 6.0 bar with good seals. Re-seal the cylinder and check the valve when the day average goes over 0.80 s |
| Deck laser       | 600 mm range, reads to 0.2 mm. 0 to 10 V                                                                                                                                               |
| Kiln office link | Ethernet, text message, port 5210                                                                                                                                                      |

#### 3. Timing

Measured over 20 cars during the acceptance run. CYCLE_S in the setting log runs from pack ready to clear of the stack. It does not include the swing back to the table.

| **Part of the cycle**                                                               | **Seconds** |
|-------------------------------------------------------------------------------------|-------------|
| CYCLE_S, pack ready to clear of the stack                                           | 13.1        |
| Swing back and stop over the table                                                  | 4.9         |
| Extra for any point where the robot has to stop rather than pass by, included above | 0.4 each    |
| Press, one pack of 9 in. brick                                                      | 18.5        |
| Press, one pack of 12B35 (added Sept. 2026)                                         | 24.0        |

The table holds one pack behind the one at the fence. If the robot falls behind the press on average, the table fills and the press stops.

#### 4. Settings agreed with the plant

- Acceleration is held at 50 percent. Green brick moves in the jaws above that.

- Set-down speed is 150 mm/s.

- The robot stays still for 0.35 s after the jaws have opened. Parting sand holds the outer faces to the pads for a moment and the end brick come away with the jaws if the robot lifts sooner.

- Packs are set 1.5 mm above the nominal course height to allow for bedding.

- Motion supervision is the only thing that stops the robot if it runs into the stack or a car.

#### 5. Acceptance

Twenty cars of 9S25 were set from 17 to 21 May 2024, 2,160 packs. No open slots. Pack position within 2 mm on both parallel and cross courses. 9S25 was the only size pressed at the time. The program takes other sizes through the tables in Recipe.

#### 6. Plant entries

| **Date**   | **Entry**                                                                                                                                                                                                                             | **By**         |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| 2024-06-03 | Cell released to production on 9S25.                                                                                                                                                                                                  | JV             |
| 2025-03-04 | 9S20 put in Recipe from SP-404. Not run on the robot yet, hand lines only.                                                                                                                                                            | JV             |
| 2026-09-14 | First run of 9S30 on the robot. Cross courses were sitting over toward the pit and the kiln door. Touched up on the car, good now.                                                                                                    | JV             |
| 2026-09-24 | 12B35 put in Recipe as product 3 from SP-407 rev A.                                                                                                                                                                                   | JV             |
| 2026-09-28 | Kiln office changed to the new plant system. Load numbers are now 8 digits, were 5. Cell 4 and hand lines H1, H2, H3 all draw from the same run of numbers. Message to the robot is otherwise the same. Tried three cars, no trouble. | JV / J. Barnes |
| 2026-10-05 | 12B35 started on the robot.                                                                                                                                                                                                           | JV             |
| 2026-10-05 | Deck laser replaced like for like.                                                                                                                                                                                                    | L. Lucas       |
| 2026-10-12 | Clamp-made switch replaced like for like.                                                                                                                                                                                             | L. Lucas       |

## Cell4\_trouble\_log.xlsx

[Open the file](inputs/Cell4_trouble_log.xlsx) · Excel workbook, 9 KB

**Sheet: Cell 4**

| Cell 4 trouble log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Keep at the operator station. One line per trouble. Fill in what was done. |   |   |   |   |   |   |   |
| No. | Date | Time | Reported by | What was seen | What was done | By | Down, min |
| 411 | 2026-09-28 | 13:10 | J. Spencer | Deadman on the pendant intermittent. | Pendant swapped with the spare from stores. Old one tagged for repair. | L. Lucas | 15 |
| 412 | 2026-09-29 | 07:35 | J. Spencer | Gate opened while robot was carrying, sweeper needed a brush that had rolled under the fence. | Restarted from main. Robot put the pack in the jaws on the reject table by itself and carried on with the car. | J. Spencer | 6 |
| 413 | 2026-09-29 | 10:15 | N. Dixon | Load 26104344, car 352. Bottom edges of first course chipped all round. Looks dropped, not set. 10 pcs. | Deck laser lens wiped, was dusty. | L. Lucas |   |
| 414 | 2026-09-29 | 15:05 | N. Dixon | Load 26104365, car 111. First course dropped again, 21 pcs. Courses above it all right. | Laser read on the test block, good. | L. Lucas |   |
| 415 | 2026-10-01 | 08:45 | N. Dixon | Load 26104441, car 147. First course dropped. The load before it and the one after it were fine. | Laser cable reseated at the gripper and at the cabinet. | L. Lucas | 10 |
| 416 | 2026-10-01 | 14:20 | N. Dixon | Load 26104468, car 165. First course crushed this time, cracks across the bottom faces as if pushed into the deck. | None. Watch it. | N. Dixon |   |
| 417 | 2026-10-02 | 09:46 | J. Spencer | Sand duster hose came off and was hanging in the cell. E-stop. | Hose clamped. Restarted from main. | L. Lucas | 9 |
| 418 | 2026-10-02 | 11:35 | J. Spencer | Table-full light three times this morning, press had to wait on the robot. | Set-down loosened up a little over lunch to get some time back. Press has not waited since. | J. Vargas |   |
| 419 | 2026-10-05 | 07:30 | J. Spencer | First day of 12B35. Robot stops with motion supervision lifting off the table or swinging over. Three times so far. Nothing in the way and nothing touched. | Restarted each time. Carries on as if nothing happened. | J. Spencer | 9 |
| 420 | 2026-10-05 | 10:20 | N. Dixon | 12B35: every second course sits over about 3/4 in. toward the pit side and 3/4 in. toward the kiln door. Courses 1, 3, 5, 7 are where they belong. Same on every car so far. | Slot table for product 3 checked against SP-407, all numbers agree. Letting it run, the cars are stable enough. Will touch up when there is time. | J. Vargas |   |
| 421 | 2026-10-05 | 12:25 | N. Dixon | Loads 26104560 and 26104577, cars 293 and 160. First course crushed, 22 and 18 pcs. | New deck laser ordered from stores for tonight. | L. Lucas |   |
| 422 | 2026-10-05 | 15:20 | L. Lucas | Deck laser replaced and set on the test block. | Ten readings within 0.2 mm. | L. Lucas |   |
| 423 | 2026-10-06 | 06:45 | N. Dixon | Load 26104613, car 346. First course dropped, 28 pcs. This is with the new laser. | Laser checked again on the block, good. Sensor is not the trouble as far as I can tell. | L. Lucas | 5 |
| 424 | 2026-10-06 | 08:00 | J. Spencer | Motion supervision again, fourth time this morning. | Supervision opened up. No stops since. | J. Vargas | 12 |
| 425 | 2026-10-07 | 14:30 | N. Dixon | More small chips on the bottom edges than we used to see. All courses, all sizes, every car. Seems to be since the end of last week. Hand lines have not changed. | Parting sand supply checked. Same lot as the hand lines. | N. Dixon |   |
| 426 | 2026-10-08 | 09:43 | J. Spencer | Pack skewed on the take-off table while the robot was waiting for it. Opened the gate to straighten it. | Restarted from main. | J. Spencer | 11 |
| 427 | 2026-10-09 | 08:25 | J. Spencer | Clamp alarm. Robot came up a couple of inches with the pack, let it go onto the table, then went back and took it again. | Carried on by itself. | J. Spencer |   |
| 428 | 2026-10-09 | 08:50 | N. Dixon | Load 26104803, car 118. One slot empty in the 8th course. | Filled by hand. | N. Dixon |   |
| 429 | 2026-10-12 | 09:30 | C. Ruiz | Load 26104852, car 371, stopped at the height gate. One pack standing by itself on top of the 9th course and a corner of the 9th course empty. | Pack taken off by hand, corner filled. Nobody can say how it got there. | C. Ruiz |   |
| 430 | 2026-10-12 | 15:10 | L. Lucas | Clamp alarm at the same time as the car above. | Clamp-made switch replaced as a precaution. Old switch tested good on the bench. | L. Lucas |   |
| 431 | 2026-10-13 | 08:48 | J. Spencer | Clamp alarm twice in a row on 12B35. N. Dixon found two empty slots side by side in the 5th course. | Filled by hand. | N. Dixon |   |
| 432 | 2026-10-14 | 08:49 | J. Spencer | Die change on the press part way through load 26104967. Car needed out of the way. | Car pulled at 31 packs and finished on H1. Next car put on the turntable after the change. | J. Spencer | 25 |
| 433 | 2026-10-14 | 09:30 | J. Spencer | Load 26104968, car 328. Robot did not look at the deck, went straight to the third course and let a pack go about 9 in. above a bare deck. E-stop. | Restarted from main twice, tried the same thing. J. Barnes gave the car a new number, 26104970, and it ran from the first course. | J. Vargas | 20 |
| 434 | 2026-10-14 | 14:45 | N. Dixon | Load 26104985, car 251. First course crushed, 31 pcs. Spencer says the robot pushed hard enough to hear and did not stop. | None. | N. Dixon |   |
| 435 | 2026-10-15 | 07:38 | J. Spencer | Gate opened while robot was carrying, broken brick on the floor by the turntable. | Restarted from main. | J. Spencer | 6 |
| 436 | 2026-10-16 | 07:25 | N. Dixon | Load 26105065, car 344. First course crushed, 38 pcs. | Held. | N. Dixon |   |
| 437 | 2026-10-16 | 12:10 | J. Spencer | Clamp alarms, five since start of shift. Can the robot be told to wait longer for the clamp? | Passed to engineering. | J. Vargas |   |
| 438 | 2026-10-16 | 14:45 | J. Spencer | End of shift. Load 26105111, car 340 is part set, robot was waiting for a pack. Jaws empty. Table cleared. | Car stays on the turntable for Wednesday. Cell locked out from 15:30 for the turntable bearing job. Program and parameters copied off at 15:06. | J. Vargas |   |

## CommTask.mod

[Open the file](inputs/CommTask.mod) · MOD file, 2 KB

```
%%%
  VERSION:1
  LANGUAGE:ENGLISH
%%%

MODULE CommTask
  !***************************************************************
  ! Cell 4 - link to the kiln office PC        Task: T_COMM
  !
  ! T_ROB1 raises bLoadReq. We send  LOAD?  and the PC answers with
  ! the load that is on the turntable now:
  !     LD;<load number>;<car number>;<product number>;
  ! The three values are written first, bLoadReady goes TRUE last.
  !***************************************************************

  PERS num nLoadNew;
  PERS num nCarNew;
  PERS num nProdNew;
  PERS bool bLoadReq;
  PERS bool bLoadReady;

  CONST string sHost:="192.168.40.12";
  CONST num nPort:=5210;

  VAR socketdev skKiln;
  VAR string sMsg;

  PROC main()
    rConnect;
    WHILE TRUE DO
      WaitUntil bLoadReq=TRUE;
      bLoadReq:=FALSE;
      rAskLoad;
    ENDWHILE
  ENDPROC

  PROC rConnect()
    SocketClose skKiln;
    SocketCreate skKiln;
    SocketConnect skKiln,sHost,nPort\Time:=10;
  ERROR
    IF ERRNO=ERR_SOCK_TIMEOUT OR ERRNO=ERR_SOCK_CLOSED THEN
      ! PC is off or rebooting, keep trying
      WaitTime 5;
      SocketClose skKiln;
      SocketCreate skKiln;
      ResetRetryCount;
      RETRY;
    ENDIF
    RAISE;
  ENDPROC

  PROC rAskLoad()
    SocketSend skKiln\Str:="LOAD?\0A";
    SocketReceive skKiln\Str:=sMsg\Time:=15;
    IF fParse(sMsg) THEN
      bLoadReady:=TRUE;
    ELSE
      ErrWrite\W,"Bad message from kiln office",sMsg;
      WaitTime 2;
      bLoadReq:=TRUE;
    ENDIF
  ERROR
    IF ERRNO=ERR_SOCK_TIMEOUT OR ERRNO=ERR_SOCK_CLOSED THEN
      ! no answer: reconnect and leave the request up
      rConnect;
      bLoadReq:=TRUE;
      RETURN;
    ENDIF
    RAISE;
  ENDPROC

  FUNC bool fParse(string sIn)
    VAR num n1;
    VAR num n2;
    VAR num n3;
    VAR num n4;
    VAR num nL;
    VAR num nC;
    VAR num nP;
    IF StrLen(sIn)<8 RETURN FALSE;
    IF StrPart(sIn,1,3)<>"LD;" RETURN FALSE;
    n1:=3;
    n2:=StrFind(sIn,n1+1,";");
    IF n2>=StrLen(sIn) RETURN FALSE;
    n3:=StrFind(sIn,n2+1,";");
    IF n3>=StrLen(sIn) RETURN FALSE;
    n4:=StrFind(sIn,n3+1,";");
    IF n4>StrLen(sIn) RETURN FALSE;
    IF NOT StrToVal(StrPart(sIn,n1+1,n2-n1-1),nL) RETURN FALSE;
    IF NOT StrToVal(StrPart(sIn,n2+1,n3-n2-1),nC) RETURN FALSE;
    IF NOT StrToVal(StrPart(sIn,n3+1,n4-n3-1),nP) RETURN FALSE;
    IF nP<1 OR nP>4 RETURN FALSE;
    nLoadNew:=nL;
    nCarNew:=nC;
    nProdNew:=nP;
    RETURN TRUE;
  ENDFUNC

ENDMODULE
```

## Event\_log\_2026-10-16.txt

[Open the file](inputs/Event_log_2026-10-16.txt) · text, 23 KB

```
ABB event log export
System name : ACR_CELL4        Controller : IRC5 6700-501873        RobotWare : 6.08.0134
Domains     : Operational, Program, Motion, User      From 2026-09-28 05:00  to  2026-10-16 15:10
Exported by : J. Vargas
Note        : 50024 Corner path failure, task T_ROB1, MainSet/PickPlace: 14106 occurrences, first 2026-10-02 12:00:13. Left out of this list.

DATE        TIME      NUMBER  TYPE         TITLE / DESCRIPTION
----------------------------------------------------------------------------------------------------
2026-09-28  05:31:12  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-09-28  05:31:12  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-09-28  14:50:35  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-09-28  14:51:15  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-09-29  05:24:29  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-09-29  05:25:34  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-09-29  07:35:02  10012   Warning      Safety guard stop state
                                           The system is in the Guard stop state.
2026-09-29  07:35:03  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the safety guard was opened.
2026-09-29  07:40:28  10015   Information  Manual mode selected
                                           The system is in the Manual mode.
2026-09-29  07:41:18  10002   Information  Program pointer has been reset
                                           The program pointer of task T_ROB1 has been reset. Started manually.
2026-09-29  07:41:53  10017   Information  Automatic mode confirmed
                                           The system is in the Automatic mode.
2026-09-29  07:42:18  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-09-29  07:42:30  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-09-29  14:59:02  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-09-29  14:59:42  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-09-30  05:27:47  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-09-30  05:29:14  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-09-30  14:57:26  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-09-30  14:58:06  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-01  05:28:47  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-01  05:29:59  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-01  15:02:40  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-01  15:03:20  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-02  05:23:52  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-02  05:24:58  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-02  09:46:04  10013   Warning      Emergency stop state
                                           The system is in the Emergency stop state.
2026-10-02  09:54:29  10015   Information  Manual mode selected
                                           The system is in the Manual mode.
2026-10-02  09:55:19  10002   Information  Program pointer has been reset
                                           The program pointer of task T_ROB1 has been reset. Started manually.
2026-10-02  09:55:54  10017   Information  Automatic mode confirmed
                                           The system is in the Automatic mode.
2026-10-02  09:56:19  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-02  09:56:31  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-02  14:59:06  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-02  14:59:46  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-05  05:23:44  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-05  05:24:08  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-05  06:15:15  50204   Error        Motion supervision
                                           Motion supervision triggered for axis 2 on mechanical unit ROB_1.
2026-10-05  06:15:15  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that motion supervision was triggered.
2026-10-05  06:17:25  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-05  06:17:34  10155   Information  Program restarted
                                           Execution of task T_ROB1 has been restarted from where it was stopped.
2026-10-05  07:18:29  50204   Error        Motion supervision
                                           Motion supervision triggered for axis 2 on mechanical unit ROB_1.
2026-10-05  07:18:29  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that motion supervision was triggered.
2026-10-05  07:19:51  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-05  07:20:00  10155   Information  Program restarted
                                           Execution of task T_ROB1 has been restarted from where it was stopped.
2026-10-05  07:26:52  50204   Error        Motion supervision
                                           Motion supervision triggered for axis 3 on mechanical unit ROB_1.
2026-10-05  07:26:52  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that motion supervision was triggered.
2026-10-05  07:30:11  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-05  07:30:20  10155   Information  Program restarted
                                           Execution of task T_ROB1 has been restarted from where it was stopped.
2026-10-05  09:31:45  50204   Error        Motion supervision
                                           Motion supervision triggered for axis 2 on mechanical unit ROB_1.
2026-10-05  09:31:45  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that motion supervision was triggered.
2026-10-05  09:34:58  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-05  09:35:07  10155   Information  Program restarted
                                           Execution of task T_ROB1 has been restarted from where it was stopped.
2026-10-05  12:02:16  50204   Error        Motion supervision
                                           Motion supervision triggered for axis 2 on mechanical unit ROB_1.
2026-10-05  12:02:16  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that motion supervision was triggered.
2026-10-05  12:05:29  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-05  12:05:38  10155   Information  Program restarted
                                           Execution of task T_ROB1 has been restarted from where it was stopped.
2026-10-05  15:02:00  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-05  15:02:40  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-06  05:25:07  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-06  05:25:41  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-06  05:30:34  50204   Error        Motion supervision
                                           Motion supervision triggered for axis 2 on mechanical unit ROB_1.
2026-10-06  05:30:34  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that motion supervision was triggered.
2026-10-06  05:34:09  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-06  05:34:18  10155   Information  Program restarted
                                           Execution of task T_ROB1 has been restarted from where it was stopped.
2026-10-06  06:38:08  50204   Error        Motion supervision
                                           Motion supervision triggered for axis 3 on mechanical unit ROB_1.
2026-10-06  06:38:08  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that motion supervision was triggered.
2026-10-06  06:39:37  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-06  06:39:46  10155   Information  Program restarted
                                           Execution of task T_ROB1 has been restarted from where it was stopped.
2026-10-06  06:44:38  50204   Error        Motion supervision
                                           Motion supervision triggered for axis 2 on mechanical unit ROB_1.
2026-10-06  06:44:38  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that motion supervision was triggered.
2026-10-06  06:46:50  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-06  06:46:59  10155   Information  Program restarted
                                           Execution of task T_ROB1 has been restarted from where it was stopped.
2026-10-06  08:00:11  50204   Error        Motion supervision
                                           Motion supervision triggered for axis 2 on mechanical unit ROB_1.
2026-10-06  08:00:11  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that motion supervision was triggered.
2026-10-06  08:01:29  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-06  08:01:38  10155   Information  Program restarted
                                           Execution of task T_ROB1 has been restarted from where it was stopped.
2026-10-06  15:14:10  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-06  15:14:50  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-07  05:27:20  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-07  05:28:21  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-07  14:56:42  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-07  14:57:22  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-08  05:22:26  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-08  05:23:21  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-08  09:43:30  10012   Warning      Safety guard stop state
                                           The system is in the Guard stop state.
2026-10-08  09:43:31  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the safety guard was opened.
2026-10-08  09:53:08  10015   Information  Manual mode selected
                                           The system is in the Manual mode.
2026-10-08  09:53:58  10002   Information  Program pointer has been reset
                                           The program pointer of task T_ROB1 has been reset. Started manually.
2026-10-08  09:54:33  10017   Information  Automatic mode confirmed
                                           The system is in the Automatic mode.
2026-10-08  09:54:58  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-08  09:55:10  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-08  15:06:35  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-08  15:07:15  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-09  05:22:42  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-09  05:24:10  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-09  08:25:02  80002   Warning      User event: Clamp not made
                                           Load 26104804 pack 91
2026-10-09  14:47:36  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-09  14:48:16  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-12  05:28:30  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-12  05:29:16  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-12  09:23:45  80002   Warning      User event: Clamp not made
                                           Load 26104852 pack 108
2026-10-12  14:51:40  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-12  14:52:20  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-13  05:27:29  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-13  05:28:38  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-13  08:47:59  80002   Warning      User event: Clamp not made
                                           Load 26104908 pack 26
2026-10-13  08:48:22  80002   Warning      User event: Clamp not made
                                           Load 26104908 pack 27
2026-10-13  15:10:15  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-13  15:10:55  10010   Information  Motors OFF state
                                           The system is in the Motors OFF state.
2026-10-14  05:22:15  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-14  05:23:39  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-14  08:48:57  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.
2026-10-14  09:13:57  10002   Information  Program pointer has been reset
                                           The program pointer of task T_ROB1 has been reset. Started manually.
2026-10-14  09:14:37  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-14  09:31:00  10013   Warning      Emergency stop state
                                           The system is in the Emergency stop state.
2026-10-14  09:49:00  10015   Information  Manual mode selected
                                           The system is in the Manual mode.
2026-10-14  09:50:00  10002   Information  Program pointer has been reset
                                           The program pointer of task T_ROB1 has been reset. Started manually.
2026-10-14  09:50:30  10017   Information  Automatic mode confirmed
                                           The system is in the Automatic mode.
2026-10-14  09:51:00  10011   Information  Motors ON state
                                           The system is in the Motors ON state.
2026-10-14  09:51:30  10151   Information  Program started
                                           Execution of task T_ROB1 has been started from the production window.
2026-10-14  15:17:23  10125   Information  Program stopped
                                           Task T_ROB1 has stopped. The reason is that the stop button was pressed.

… (the rest is in the original file)
```

## Kiln\_car\_ledger.xlsx

[Open the file](inputs/Kiln_car_ledger.xlsx) · Excel workbook, 54 KB

**Sheet: Loads**

| Anderson Creek Refractories Co.  -  Kiln car ledger |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Kiln office, J. Barnes. Loads issued 28 September to 16 October 2026. Status as of Friday 16 October, 3:00 p.m. |   |   |   |   |   |   |   |   |   |
| Load no. | Issued | Station | Car no. | Product | Set complete | Green insp: bottom course rejects, pcs | Green insp: other rejects, pcs | Status | Remarks |
| 26104277 | 2026-09-28 05:31 | Cell 4 | 174 | 9S25 | 2026-09-28 06:04 | 0 | 3 | Fired |   |
| 26104278 | 2026-09-28 05:44 | H1 | 360 | AR-1 | 2026-09-28 06:48 | 4 | 2 | Fired |   |
| 26104279 | 2026-09-28 05:57 | H2 | 335 | KEY-3 | 2026-09-28 06:42 | 0 | 2 | Fired |   |
| 26104280 | 2026-09-28 06:09 | Cell 4 | 225 | 9S25 | 2026-09-28 06:43 | 0 | 0 | Fired |   |
| 26104281 | 2026-09-28 06:17 | H3 | 370 | 9S30 | 2026-09-28 07:04 | 2 | 1 | Fired |   |
| 26104282 | 2026-09-28 06:24 | H2 | 146 | AR-1 | 2026-09-28 07:43 | 1 | 5 | Fired |   |
| 26104283 | 2026-09-28 06:32 | H1 | 158 | 9S30 | 2026-09-28 07:41 | 0 | 1 | Fired |   |
| 26104284 | 2026-09-28 06:39 | H3 | 331 | 9S25 | 2026-09-28 08:03 | 1 | 3 | Fired |   |
| 26104285 | 2026-09-28 06:47 | Cell 4 | 295 | 9S25 | 2026-09-28 07:20 | 1 | 1 | Fired |   |
| 26104286 | 2026-09-28 07:25 | Cell 4 | 357 | 9S25 | 2026-09-28 07:58 | 1 | 4 | Fired |   |
| 26104287 | 2026-09-28 07:31 | H1 | 120 | 9S30 | 2026-09-28 08:26 | 0 | 3 | Fired |   |
| 26104288 | 2026-09-28 07:37 | H2 | 110 | 9S20 | 2026-09-28 08:44 | 1 | 2 | Fired |   |
| 26104289 | 2026-09-28 07:43 | H3 | 150 | 9S25 | 2026-09-28 08:48 | 1 | 2 | Fired |   |
| 26104290 | 2026-09-28 07:50 | H1 | 394 | AR-1 | 2026-09-28 09:23 | 2 | 2 | Fired |   |
| 26104291 | 2026-09-28 07:56 | H2 | 105 | 9S25 | 2026-09-28 09:47 | 0 | 5 | Fired |   |
| 26104292 | 2026-09-28 08:02 | Cell 4 | 321 | 9S25 | 2026-09-28 08:35 | 1 | 1 | Fired |   |
| 26104293 | 2026-09-28 08:09 | H3 | 151 | 9S25 | 2026-09-28 09:45 | 0 | 4 | Fired |   |
| 26104294 | 2026-09-28 08:17 | H1 | 231 | 9S30 | 2026-09-28 10:17 | 1 | 4 | Fired |   |
| 26104295 | 2026-09-28 08:24 | H3 | 319 | 9S25 | 2026-09-28 10:47 | 1 | 3 | Fired |   |
| 26104296 | 2026-09-28 08:32 | H2 | 198 | AR-1 | 2026-09-28 10:34 | 0 | 4 | Fired |   |
| 26104297 | 2026-09-28 08:39 | Cell 4 | 389 | 9S25 | 2026-09-28 09:24 | 1 | 0 | Fired |   |
| 26104298 | 2026-09-28 09:04 | H1 | 325 | 9S20 | 2026-09-28 11:06 | 3 | 1 | Fired |   |
| 26104299 | 2026-09-28 09:29 | Cell 4 | 246 | 9S25 | 2026-09-28 10:02 | 1 | 5 | Fired |   |
| 26104300 | 2026-09-28 09:47 | H2 | 371 | 9S20 | 2026-09-28 11:32 | 1 | 1 | Fired |   |
| 26104301 | 2026-09-28 10:05 | Cell 4 | 305 | 9S25 | 2026-09-28 10:39 | 2 | 0 | Fired |   |
| 26104302 | 2026-09-28 10:15 | H3 | 148 | KEY-3 | 2026-09-28 11:44 | 1 | 2 | Fired |   |
| 26104303 | 2026-09-28 10:24 | H1 | 188 | 9S30 | 2026-09-28 12:04 | 3 | 0 | Fired |   |
| 26104304 | 2026-09-28 10:33 | H2 | 168 | 9S30 | 2026-09-28 12:29 | 3 | 0 | Fired |   |
| 26104305 | 2026-09-28 10:42 | Cell 4 | 205 | 9S25 | 2026-09-28 11:15 | 1 | 0 | Fired |   |
| 26104306 | 2026-09-28 11:00 | H3 | 164 | 9S30 | 2026-09-28 12:49 | 1 | 4 | Fired |   |
| 26104307 | 2026-09-28 11:19 | Cell 4 | 107 | 9S25 | 2026-09-28 12:22 | 1 | 4 | Fired |   |
| 26104308 | 2026-09-28 11:35 | H1 | 318 | 9S20 | 2026-09-28 13:03 | 3 | 2 | Fired |   |
| 26104309 | 2026-09-28 11:52 | H2 | 395 | 9S25 | 2026-09-28 13:17 | 0 | 1 | Fired |   |
| 26104310 | 2026-09-28 12:08 | H3 | 119 | AR-1 | 2026-09-28 13:54 | 2 | 3 | Fired |   |
| 26104311 | 2026-09-28 12:25 | Cell 4 | 211 | 9S25 | 2026-09-28 12:58 | 2 | 1 | Fired |   |
| 26104312 | 2026-09-28 12:37 | H1 | 114 | 9S25 | 2026-09-28 13:47 | 0 | 0 | Fired |   |
| 26104313 | 2026-09-28 12:50 | H2 | 284 | KEY-3 | 2026-09-28 14:08 | 1 | 3 | Fired |   |
| 26104314 | 2026-09-28 13:02 | Cell 4 | 126 | 9S25 | 2026-09-28 13:36 | 1 | 0 | Fired |   |
| 26104315 | 2026-09-28 13:40 | Cell 4 | 268 | 9S25 | 2026-09-28 14:13 | 1 | 2 | Fired |   |
| 26104316 | 2026-09-28 13:47 | H1 | 253 | 9S20 | 2026-09-28 14:42 | 2 | 3 | Fired |   |
| 26104317 | 2026-09-28 13:55 | H3 | 210 | 9S30 | 2026-09-28 14:45 | 0 | 2 | Fired |   |
| 26104318 | 2026-09-28 14:02 | H2 | 314 | AR-1 | 2026-09-28 15:01 | 3 | 3 | Fired |   |
| 26104319 | 2026-09-28 14:09 | H1 | 241 | 9S20 | 2026-09-29 06:03 | 0 | 4 | Fired |   |
| 26104320 | 2026-09-28 14:17 | Cell 4 | 230 | 9S25 | 2026-09-28 14:50 | 0 | 4 | Fired |   |
| 26104321 | 2026-09-28 14:30 | H3 | 339 | AR-1 | 2026-09-29 05:43 | 0 | 5 | Fired |   |
| 26104322 | 2026-09-28 14:43 | H2 | 160 | 9S20 | 2026-09-29 05:49 | 0 | 1 | Fired |   |
| 26104323 | 2026-09-28 14:57 | H3 | 254 | AR-1 | 2026-09-29 06:42 | 0 | 1 | Fired |   |
| 26104324 | 2026-09-29 05:29 | Cell 4 | 109 | 9S25 | 2026-09-29 06:03 | 0 | 2 | Fired |   |
| 26104325 | 2026-09-29 05:48 | H2 | 272 | 9S25 | 2026-09-29 06:38 | 0 | 4 | Fired |   |
| 26104326 | 2026-09-29 06:06 | Cell 4 | 326 | 9S25 | 2026-09-29 06:39 | 0 | 5 | Fired |   |
| 26104327 | 2026-09-29 06:19 | H1 | 227 | 9S25 | 2026-09-29 07:25 | 3 | 2 | Fired |   |
| 26104328 | 2026-09-29 06:31 | H2 | 243 | KEY-3 | 2026-09-29 07:28 | 1 | 3 | Fired |   |
| 26104329 | 2026-09-29 06:44 | Cell 4 | 255 | 9S25 | 2026-09-29 07:18 | 0 | 2 | Fired |   |
| 26104330 | 2026-09-29 06:50 | H3 | 329 | 9S30 | 2026-09-29 07:49 | 0 | 3 | Fired |   |
| 26104331 | 2026-09-29 06:56 | H1 | 267 | 9S20 | 2026-09-29 08:15 | 0 | 1 | Fired |   |
| 26104332 | 2026-09-29 07:02 | H2 | 323 | 9S20 | 2026-09-29 08:15 | 1 | 4 | Fired |   |
| 26104333 | 2026-09-29 07:08 | H3 | 185 | 9S20 | 2026-09-29 08:52 | 1 | 8 | Fired |   |

… (778 more rows in the original file)

**Sheet: Car decks**

| Kiln car deck survey, car repair shop, 21 to 25 September 2026 |   |   |   |
|---|---|---|---|
| Mean deck height at four corners, mm above or below the turntable datum. Same datum as the robot (DECK\_Z). |   |   |   |
| Car no. | Deck mean, mm | Date | Remarks |
| 101 | 4 | 2026-09-21 |   |
| 102 | 11.5 | 2026-09-21 | New top this summer |
| 103 | 1.2 | 2026-09-21 |   |
| 104 | -7.3 | 2026-09-21 |   |
| 105 | -3.9 | 2026-09-21 |   |
| 106 | 6.7 | 2026-09-21 |   |
| 107 | -5.4 | 2026-09-21 |   |
| 108 | 1 | 2026-09-21 |   |
| 109 | 6.7 | 2026-09-21 |   |
| 110 | 3.3 | 2026-09-21 |   |
| 111 | -7.2 | 2026-09-21 |   |
| 112 | -6.7 | 2026-09-21 |   |
| 113 | -14.5 | 2026-09-21 | Low. Deck block worn, schedule re-top |
| 114 | 7.5 | 2026-09-21 |   |
| 115 | 1.3 | 2026-09-21 |   |
| 116 | 1.7 | 2026-09-21 |   |
| 117 | -4 | 2026-09-21 |   |
| 118 | 10.5 | 2026-09-21 | New top this summer |
| 119 | -7.1 | 2026-09-21 |   |
| 120 | 1.3 | 2026-09-21 |   |
| 121 | 1.9 | 2026-09-21 |   |
| 122 | -2 | 2026-09-21 |   |
| 123 | -2.8 | 2026-09-21 |   |
| 124 | -0.1 | 2026-09-21 |   |
| 125 | -1.8 | 2026-09-21 |   |
| 126 | 3 | 2026-09-21 |   |
| 127 | -3.2 | 2026-09-21 |   |
| 128 | -5 | 2026-09-21 |   |
| 129 | 4.2 | 2026-09-21 |   |
| 130 | 1.1 | 2026-09-21 |   |
| 131 | 7 | 2026-09-21 |   |
| 132 | 3 | 2026-09-21 |   |
| 133 | -2.8 | 2026-09-21 |   |
| 134 | -6.2 | 2026-09-21 |   |
| 135 | 7.5 | 2026-09-21 |   |
| 136 | -1.5 | 2026-09-21 |   |
| 137 | -5.5 | 2026-09-21 |   |
| 138 | -3.2 | 2026-09-21 |   |
| 139 | -4.7 | 2026-09-21 |   |
| 140 | 10.5 | 2026-09-21 | New top this summer |
| 141 | -2 | 2026-09-21 |   |
| 142 | 3.8 | 2026-09-21 |   |
| 143 | -1.6 | 2026-09-21 |   |
| 144 | 1.4 | 2026-09-21 |   |
| 145 | 11.1 | 2026-09-21 | New top this summer |
| 146 | 1.1 | 2026-09-21 |   |
| 147 | -12 | 2026-09-21 | Low. Deck block worn, schedule re-top |
| 148 | 2.6 | 2026-09-21 |   |
| 149 | -2.6 | 2026-09-21 |   |
| 150 | -2.8 | 2026-09-21 |   |
| 151 | -1.5 | 2026-09-21 |   |
| 152 | 3.3 | 2026-09-21 |   |
| 153 | -7.9 | 2026-09-21 |   |
| 154 | -6.6 | 2026-09-21 |   |
| 155 | -8.8 | 2026-09-21 |   |
| 156 | 6.9 | 2026-09-21 |   |
| 157 | -3.5 | 2026-09-21 |   |

… (243 more rows in the original file)

## MainSet.mod

[Open the file](inputs/MainSet.mod) · MOD file, 4 KB

```
%%%
  VERSION:1
  LANGUAGE:ENGLISH
%%%

MODULE MainSet
  !***************************************************************
  ! Cell 4 - kiln car setting robot            Task: T_ROB1
  ! IRB 6700-200/2.60, IRC5, RobotWare 6.08
  ! Sinking Valley Automation job 2417         D. Adams   2024-05
  !
  ! One car at a time on the turntable. The kiln office PC gives
  ! the load number, car number and product for the car that is on
  ! the turntable (see CommTask). Packs are taken from the press
  ! take-off table and set to the pattern in Recipe.
  !***************************************************************

  ! ---- passed from T_COMM ----
  PERS num nLoadNew:=26105112;
  PERS num nCarNew:=340;
  PERS num nProdNew:=2;
  PERS bool bLoadReq:=FALSE;
  PERS bool bLoadReady:=TRUE;

  ! ---- car in progress, kept through power fail and PP to Main ----
  PERS num nLoadCur:=26105112;
  PERS num nCar:=340;
  PERS num nProd:=2;
  PERS num nIdx:=41;
  PERS num nDeckZ:=-3.4263;
  PERS bool bDeckOK:=TRUE;
  PERS num nPerCrs:=9;
  PERS num nPacksCar:=81;

  ! ---- frames ----
  PERS wobjdata wobjCar:=[FALSE,TRUE,"",[[1462.8,-951.2,318.6],[1,0,0,0]],[[0,0,-3.4263],[1,0,0,0]]];
  PERS wobjdata wobjTable:=[FALSE,TRUE,"",[[-212.4,-1874.9,702.3],[1,0,0,0]],[[0,0,0],[1,0,0,0]]];

  CONST jointtarget jHome:=[[0,-18,24,0,84,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! ---- deck probe, gripper turned so the laser looks straight down ----
  CONST num nStand:=420;
  CONST robtarget pDeck{4}:=[
    [[260,260,420],[0,1,0,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]],
    [[1640,260,420],[0,1,0,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]],
    [[1640,1640,420],[0,1,0,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]],
    [[260,1640,420],[0,1,0,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]]];
  CONST num nMaxTilt:=15;

  PROC main()
    rInit;
    WHILE TRUE DO
      rGetCar;
      rSetCar;
      rReleaseCar;
    ENDWHILE
  ENDPROC

  PROC rInit()
    AccSet 50,50;
    VelSet 100,2500;
    ConfJ\Off;
    ConfL\Off;
    SingArea\Wrist;
    MotionSup\On\TuneValue:=250;
    SetDO doTableHold,0;
    SetDO doCarRelease,0;
    rHome;
    IF DOutput(doClamp)=1 rDumpPack;
    GripLoad load0;
  ENDPROC

  PROC rHome()
    VAR robtarget pNow;
    ! straight up first, the jaws may be down in the setting
    pNow:=CRobT(\Tool:=tGrip\WObj:=wobj0);
    IF pNow.trans.z<1950 THEN
      pNow.trans.z:=1950;
      MoveL pNow,v200,fine,tGrip\WObj:=wobj0;
    ENDIF
    MoveAbsJ jHome,v1000,fine,tGrip\WObj:=wobj0;
  ENDPROC

  PROC rGetCar()
    WaitDI diCarInPos,1;
    ! ask the kiln office what is on the turntable
    bLoadReady:=FALSE;
    bLoadReq:=TRUE;
    WaitUntil bLoadReady=TRUE;
    IF nLoadNew=nLoadCur AND bDeckOK=TRUE THEN
      ! same load still here after a stop: carry on from nIdx.
      TPWrite "Resuming load "\Num:=nLoadCur;
    ELSE
      nLoadCur:=nLoadNew;
      nIdx:=0;
      bDeckOK:=FALSE;
      rProbeDeck;
      TPWrite "Starting load "\Num:=nLoadCur;
    ENDIF
    nCar:=nCarNew;
    nProd:=nProdNew;
  ENDPROC

  PROC rProbeDeck()
    ! four corners of the bare deck, mean goes to nDeckZ
    VAR num nRead{4};
    VAR num nMin:=9999;
    VAR num nMax:=-9999;
    VAR num nSum:=0;
    wobjCar.oframe.trans.z:=0;
    SetDO doClamp,0;
    FOR i FROM 1 TO 4 DO
      MoveL pDeck{i},v1000,fine,tGrip\WObj:=wobjCar;
      WaitTime\InPos,0.2;
      nRead{i}:=nStand-aiDeckLaser;
      nSum:=nSum+nRead{i};
      IF nRead{i}<nMin nMin:=nRead{i};
      IF nRead{i}>nMax nMax:=nRead{i};
    ENDFOR
    IF nMax-nMin>nMaxTilt THEN
      ErrWrite "Car deck out of level","Car "+NumToStr(nCarNew,0)+", send to car repair";
      Stop;
    ENDIF
    nDeckZ:=nSum/4;
    bDeckOK:=TRUE;
  ENDPROC

  PROC rSetCar()
    wobjCar.oframe.trans.z:=nDeckZ;
    nPerCrs:=nPerCourse{nProd};
    nPacksCar:=nPerCrs*nCourses{nProd};
    WHILE nIdx<nPacksCar DO
      rSetNext;
    ENDWHILE
  ERROR
    IF ERRNO=ERR_WAIT_MAXTIME THEN
      ! clamp did not make: back off the table and have another go
      ErrWrite\W,"Clamp not made","Load "+NumToStr(nLoadCur,0)+" pack "+NumToStr(nIdx,0);
      MoveL Offs(pPick,0,0,60),v200,fine,tGrip\WObj:=wobjTable;
      RETRY;
    ENDIF
    RAISE;
  ENDPROC

  PROC rReleaseCar()
    rHome;
    SetDO doCarRelease,1;
    WaitDI diCarInPos,0;
    SetDO doCarRelease,0;
    nIdx:=0;
    TPWrite "Car released, load "\Num:=nLoadCur;
  ENDPROC

ENDMODULE
```

## PickPlace.mod

[Open the file](inputs/PickPlace.mod) · MOD file, 4 KB

```
%%%
  VERSION:1
  LANGUAGE:ENGLISH
%%%

MODULE PickPlace
  !***************************************************************
  ! Cell 4 - pick, place and setting log       Task: T_ROB1
  !
  ! tGrip: origin on the jaw centre line at the bottom of the pack,
  ! Z away from the flange (down), Y from fixed jaw to moving jaw,
  ! X along the brick length. Fixed jaw face at Y = -161.25.
  !***************************************************************

  PERS tooldata tGrip:=[TRUE,[[0,0,512.4],[1,0,0,0]],[84.2,[0,11.6,236.8],[1,0,0,0],4.12,2.87,3.05]];

  ! pack in the jaws
  CONST loaddata loPack:=[39,[0,0,-58],[1,0,0,0],0,0,0];

  CONST robtarget pPick:=[[610,402.5,0],[0,1,0,0],[-1,-1,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pReject:=[[-640,402.5,150],[0,1,0,0],[-2,0,-2,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! quarter turn for the cross courses
  CONST orient oPar:=[0,1,0,0];
  CONST orient oCross:=[0,0.70710678,0.70710678,0];

  CONST speeddata vTrav:=[1800,180,5000,1000];
  ! bedding allowance above nominal
  CONST num nBed:=1.5;

  VAR clock ckClamp;
  VAR clock ckCycle;
  VAR num nClampT:=0;
  VAR num nCycT:=0;
  VAR iodev ioLog;

  PROC rSetNext()
    VAR robtarget pSet;
    Incr nIdx;
    pSet:=fTarget(nIdx);
    rPick;
    rPlace pSet;
    rLogPack pSet;
  ENDPROC

  FUNC robtarget fTarget(num nI)
    ! where pack nI goes, in wobjCar
    VAR robtarget p:=[[0,0,0],[0,1,0,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    VAR num nCrs;
    VAR num nSlot;
    nCrs:=((nI-1) DIV nPerCrs)+1;
    nSlot:=((nI-1) MOD nPerCrs)+1;
    IF (nCrs MOD 2)=1 THEN
      p.trans.x:=nSlotPar{nProd,nSlot,1};
      p.trans.y:=nSlotPar{nProd,nSlot,2};
      p.rot:=oPar;
    ELSE
      p.trans.x:=nSlotCross{nProd,nSlot,1};
      p.trans.y:=nSlotCross{nProd,nSlot,2};
      p.rot:=oCross;
    ENDIF
    p.trans.z:=(nCrs-1)*nCrsHt{nProd}+nBed;
    ! pack centre is not on the jaw centre for every size
    p:=Offs(p,0,nGripOff{nProd},0);
    RETURN p;
  ENDFUNC

  PROC rPick()
    SetDO doClamp,0;
    WaitDI diClampOpen,1;
    MoveJ Offs(pPick,0,0,350),vTrav,fine,tGrip\WObj:=wobjTable;
    WaitDI diPackReady,1;
    ClkReset ckCycle;
    ClkStart ckCycle;
    SetDO doTableHold,1;
    MoveL pPick,v250,fine,tGrip\WObj:=wobjTable;
    ClkReset ckClamp;
    ClkStart ckClamp;
    SetDO doClamp,1;
    WaitDI diClampMade,1\MaxTime:=1.0;
    ClkStop ckClamp;
    nClampT:=ClkRead(ckClamp);
    GripLoad loPack;
    MoveL Offs(pPick,0,0,350),v400,z50,tGrip\WObj:=wobjTable;
    SetDO doTableHold,0;
  ENDPROC

  PROC rPlace(robtarget pSet)
    MoveJ Offs(pSet,0,0,300),vTrav,z50,tGrip\WObj:=wobjCar;
    MoveL Offs(pSet,0,0,40),v400,z10,tGrip\WObj:=wobjCar;
    MoveL pSet,v150,z10,tGrip\WObj:=wobjCar;
    SetDO doClamp,0;
    WaitDI diClampOpen,1;
    WaitTime 0.35;
    GripLoad load0;
    MoveL Offs(pSet,0,0,300),v600,z50,tGrip\WObj:=wobjCar;
    ClkStop ckCycle;
    nCycT:=ClkRead(ckCycle);
  ENDPROC

  PROC rDumpPack()
    ! pack still in the jaws after a restart, put it on the reject table
    GripLoad loPack;
    MoveJ Offs(pReject,0,0,350),v500,z50,tGrip\WObj:=wobjTable;
    MoveL pReject,v150,fine,tGrip\WObj:=wobjTable;
    SetDO doClamp,0;
    WaitDI diClampOpen,1;
    WaitTime 0.35;
    GripLoad load0;
    MoveL Offs(pReject,0,0,350),v400,fine,tGrip\WObj:=wobjTable;
    MoveAbsJ jHome,v1000,fine,tGrip\WObj:=wobj0;
  ENDPROC

  PROC rLogPack(robtarget pSet)
    VAR string sA;
    VAR string sB;
    VAR bool bNew;
    VAR num nCrs;
    VAR num nSlot;
    nCrs:=((nIdx-1) DIV nPerCrs)+1;
    nSlot:=((nIdx-1) MOD nPerCrs)+1;
    bNew:=NOT IsFile("HOME:/SETLOG.CSV");
    Open "HOME:/SETLOG.CSV",ioLog\Append;
    IF bNew THEN
      Write ioLog,"DATE,TIME,LOAD,CAR,PROD,PACK,COURSE,SLOT,"\NoNewLine;
      Write ioLog,"X,Y,Z,CLAMP_S,CYCLE_S,DECK_Z";
    ENDIF
    sA:=CDate()+","+CTime()+","+NumToStr(nLoadCur,0)+","+NumToStr(nCar,0);
    sA:=sA+","+NumToStr(nProd,0)+","+NumToStr(nIdx,0)+",";
    sB:=NumToStr(nCrs,0)+","+NumToStr(nSlot,0)+","+NumToStr(pSet.trans.x,2);
    sB:=sB+","+NumToStr(pSet.trans.y,2)+","+NumToStr(pSet.trans.z,1)+",";
    sB:=sB+NumToStr(nClampT,2)+","+NumToStr(nCycT,2)+","+NumToStr(nDeckZ,1);
    Write ioLog,sA\NoNewLine;
    Write ioLog,sB;
    Close ioLog;
  ENDPROC

ENDMODULE
```

## Recipe.mod

[Open the file](inputs/Recipe.mod) · MOD file, 2 KB

```
%%%
  VERSION:1
  LANGUAGE:ENGLISH
%%%

MODULE Recipe
  !***************************************************************
  ! Cell 4 - setting patterns                  Task: T_ROB1
  !
  ! First index is the product number sent by the kiln office:
  !   1  9S25   9 x 4-1/2 x 2-1/2 straight      SP-401
  !   2  9S30   9 x 4-1/2 x 3 straight          SP-402
  !   3  12B35  12 x 6 x 3-1/2 furnace block    SP-407
  !   4  9S20   9 x 4-1/2 x 2 split             SP-404
  ! Odd courses are parallel, even courses are crossed.
  !***************************************************************

  ! packs in a course, courses on a car, course height mm
  CONST num nPerCourse{4}:=[12,9,6,12];
  CONST num nCourses{4}:=[9,9,7,9];
  CONST num nCrsHt{4}:=[116,116,154,116];

  ! pack centre from jaw centre, along the jaw travel, mm
  CONST num nGripOff{4}:=[0,32.25,18.75,-32.25];

  ! slot centres X,Y in wobjCar, in setting order
  CONST num nSlotPar{4,12,2}:=[
    [[468,391.25],[950,391.25],[1432,391.25],
     [468,763.75],[950,763.75],[1432,763.75],
     [468,1136.25],[950,1136.25],[1432,1136.25],
     [468,1508.75],[950,1508.75],[1432,1508.75]],
    [[468,503],[950,503],[1432,503],
     [468,950],[950,950],[1432,950],
     [468,1397],[950,1397],[1432,1397],
     [0,0],[0,0],[0,0]],
    [[631,530],[1269,530],[631,950],
     [1269,950],[631,1370],[1269,1370],
     [0,0],[0,0],[0,0],
     [0,0],[0,0],[0,0]],
    [[468,488],[950,488],[1432,488],
     [468,796],[950,796],[1432,796],
     [468,1104],[950,1104],[1432,1104],
     [468,1412],[950,1412],[1432,1412]]];

  CONST num nSlotCross{4,12,2}:=[
    [[391.25,468],[391.25,950],[391.25,1432],
     [763.75,468],[763.75,950],[763.75,1432],
     [1136.25,468],[1136.25,950],[1136.25,1432],
     [1508.75,468],[1508.75,950],[1508.75,1432]],
    [[471,436],[471,918],[471,1400],
     [918,436],[918,918],[918,1400],
     [1365,436],[1365,918],[1365,1400],
     [0,0],[0,0],[0,0]],
    [[530,631],[530,1269],[950,631],
     [950,1269],[1370,631],[1370,1269],
     [0,0],[0,0],[0,0],
     [0,0],[0,0],[0,0]],
    [[488,468],[488,950],[488,1432],
     [796,468],[796,950],[796,1432],
     [1104,468],[1104,950],[1104,1432],
     [1412,468],[1412,950],[1412,1432]]];

ENDMODULE
```

## SETLOG.CSV

[Open the file](inputs/SETLOG.CSV) · CSV table, 1.5 MB

| DATE | TIME | LOAD | CAR | PROD | PACK | COURSE | SLOT | X | Y | Z | CLAMP\_S | CYCLE\_S | DECK\_Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-28 | 05:31:48 | 26104276 | 174 | 1 | 1 | 1 | 1 | 468 | 391.25 | 1.5 | 0.59 | 13.15 | -5.3 |
| 2026-09-28 | 05:32:06 | 26104276 | 174 | 1 | 2 | 1 | 2 | 950 | 391.25 | 1.5 | 0.62 | 13.06 | -5.3 |
| 2026-09-28 | 05:32:24 | 26104276 | 174 | 1 | 3 | 1 | 3 | 1432 | 391.25 | 1.5 | 0.58 | 13.18 | -5.3 |
| 2026-09-28 | 05:32:42 | 26104276 | 174 | 1 | 4 | 1 | 4 | 468 | 763.75 | 1.5 | 0.6 | 13.21 | -5.3 |
| 2026-09-28 | 05:33:00 | 26104276 | 174 | 1 | 5 | 1 | 5 | 950 | 763.75 | 1.5 | 0.59 | 13.15 | -5.3 |
| 2026-09-28 | 05:33:19 | 26104276 | 174 | 1 | 6 | 1 | 6 | 1432 | 763.75 | 1.5 | 0.62 | 13.33 | -5.3 |
| 2026-09-28 | 05:33:36 | 26104276 | 174 | 1 | 7 | 1 | 7 | 468 | 1136.25 | 1.5 | 0.55 | 12.85 | -5.3 |
| 2026-09-28 | 05:33:55 | 26104276 | 174 | 1 | 8 | 1 | 8 | 950 | 1136.25 | 1.5 | 0.59 | 13.22 | -5.3 |
| 2026-09-28 | 05:34:13 | 26104276 | 174 | 1 | 9 | 1 | 9 | 1432 | 1136.25 | 1.5 | 0.6 | 13.22 | -5.3 |
| 2026-09-28 | 05:34:31 | 26104276 | 174 | 1 | 10 | 1 | 10 | 468 | 1508.75 | 1.5 | 0.6 | 13.13 | -5.3 |
| 2026-09-28 | 05:34:49 | 26104276 | 174 | 1 | 11 | 1 | 11 | 950 | 1508.75 | 1.5 | 0.57 | 13.33 | -5.3 |
| 2026-09-28 | 05:35:07 | 26104276 | 174 | 1 | 12 | 1 | 12 | 1432 | 1508.75 | 1.5 | 0.61 | 13.2 | -5.3 |
| 2026-09-28 | 05:35:25 | 26104276 | 174 | 1 | 13 | 2 | 1 | 391.25 | 468 | 117.5 | 0.62 | 12.98 | -5.3 |
| 2026-09-28 | 05:35:43 | 26104276 | 174 | 1 | 14 | 2 | 2 | 391.25 | 950 | 117.5 | 0.54 | 12.92 | -5.3 |
| 2026-09-28 | 05:36:01 | 26104276 | 174 | 1 | 15 | 2 | 3 | 391.25 | 1432 | 117.5 | 0.58 | 13.11 | -5.3 |
| 2026-09-28 | 05:36:19 | 26104276 | 174 | 1 | 16 | 2 | 4 | 763.75 | 468 | 117.5 | 0.58 | 13.11 | -5.3 |
| 2026-09-28 | 05:36:37 | 26104276 | 174 | 1 | 17 | 2 | 5 | 763.75 | 950 | 117.5 | 0.58 | 13.16 | -5.3 |
| 2026-09-28 | 05:36:55 | 26104276 | 174 | 1 | 18 | 2 | 6 | 763.75 | 1432 | 117.5 | 0.55 | 13.28 | -5.3 |
| 2026-09-28 | 05:37:13 | 26104276 | 174 | 1 | 19 | 2 | 7 | 1136.25 | 468 | 117.5 | 0.59 | 13.06 | -5.3 |
| 2026-09-28 | 05:37:31 | 26104276 | 174 | 1 | 20 | 2 | 8 | 1136.25 | 950 | 117.5 | 0.6 | 13.11 | -5.3 |
| 2026-09-28 | 05:37:49 | 26104276 | 174 | 1 | 21 | 2 | 9 | 1136.25 | 1432 | 117.5 | 0.6 | 13.36 | -5.3 |
| 2026-09-28 | 05:38:07 | 26104276 | 174 | 1 | 22 | 2 | 10 | 1508.75 | 468 | 117.5 | 0.54 | 13.16 | -5.3 |
| 2026-09-28 | 05:38:25 | 26104276 | 174 | 1 | 23 | 2 | 11 | 1508.75 | 950 | 117.5 | 0.5 | 13.21 | -5.3 |
| 2026-09-28 | 05:38:44 | 26104276 | 174 | 1 | 24 | 2 | 12 | 1508.75 | 1432 | 117.5 | 0.56 | 13.37 | -5.3 |
| 2026-09-28 | 05:39:01 | 26104276 | 174 | 1 | 25 | 3 | 1 | 468 | 391.25 | 233.5 | 0.62 | 12.88 | -5.3 |
| 2026-09-28 | 05:39:20 | 26104276 | 174 | 1 | 26 | 3 | 2 | 950 | 391.25 | 233.5 | 0.6 | 13.22 | -5.3 |
| 2026-09-28 | 05:39:37 | 26104276 | 174 | 1 | 27 | 3 | 3 | 1432 | 391.25 | 233.5 | 0.58 | 13.06 | -5.3 |
| 2026-09-28 | 05:39:56 | 26104276 | 174 | 1 | 28 | 3 | 4 | 468 | 763.75 | 233.5 | 0.54 | 13.01 | -5.3 |
| 2026-09-28 | 05:40:14 | 26104276 | 174 | 1 | 29 | 3 | 5 | 950 | 763.75 | 233.5 | 0.56 | 13.13 | -5.3 |
| 2026-09-28 | 05:40:32 | 26104276 | 174 | 1 | 30 | 3 | 6 | 1432 | 763.75 | 233.5 | 0.58 | 13.26 | -5.3 |
| 2026-09-28 | 05:40:50 | 26104276 | 174 | 1 | 31 | 3 | 7 | 468 | 1136.25 | 233.5 | 0.54 | 13.01 | -5.3 |
| 2026-09-28 | 05:41:08 | 26104276 | 174 | 1 | 32 | 3 | 8 | 950 | 1136.25 | 233.5 | 0.56 | 13.44 | -5.3 |
| 2026-09-28 | 05:41:26 | 26104276 | 174 | 1 | 33 | 3 | 9 | 1432 | 1136.25 | 233.5 | 0.58 | 13.3 | -5.3 |
| 2026-09-28 | 05:41:44 | 26104276 | 174 | 1 | 34 | 3 | 10 | 468 | 1508.75 | 233.5 | 0.56 | 13.04 | -5.3 |
| 2026-09-28 | 05:42:02 | 26104276 | 174 | 1 | 35 | 3 | 11 | 950 | 1508.75 | 233.5 | 0.58 | 13.23 | -5.3 |
| 2026-09-28 | 05:42:20 | 26104276 | 174 | 1 | 36 | 3 | 12 | 1432 | 1508.75 | 233.5 | 0.57 | 13.34 | -5.3 |
| 2026-09-28 | 05:42:38 | 26104276 | 174 | 1 | 37 | 4 | 1 | 391.25 | 468 | 349.5 | 0.59 | 12.84 | -5.3 |
| 2026-09-28 | 05:42:56 | 26104276 | 174 | 1 | 38 | 4 | 2 | 391.25 | 950 | 349.5 | 0.54 | 13.02 | -5.3 |
| 2026-09-28 | 05:43:14 | 26104276 | 174 | 1 | 39 | 4 | 3 | 391.25 | 1432 | 349.5 | 0.61 | 13.13 | -5.3 |
| 2026-09-28 | 05:43:32 | 26104276 | 174 | 1 | 40 | 4 | 4 | 763.75 | 468 | 349.5 | 0.56 | 12.89 | -5.3 |
| 2026-09-28 | 05:43:50 | 26104276 | 174 | 1 | 41 | 4 | 5 | 763.75 | 950 | 349.5 | 0.63 | 13.07 | -5.3 |
| 2026-09-28 | 05:44:08 | 26104276 | 174 | 1 | 42 | 4 | 6 | 763.75 | 1432 | 349.5 | 0.61 | 13.13 | -5.3 |
| 2026-09-28 | 05:44:26 | 26104276 | 174 | 1 | 43 | 4 | 7 | 1136.25 | 468 | 349.5 | 0.51 | 12.9 | -5.3 |
| 2026-09-28 | 05:44:44 | 26104276 | 174 | 1 | 44 | 4 | 8 | 1136.25 | 950 | 349.5 | 0.57 | 13.23 | -5.3 |
| 2026-09-28 | 05:45:02 | 26104276 | 174 | 1 | 45 | 4 | 9 | 1136.25 | 1432 | 349.5 | 0.58 | 13.19 | -5.3 |
| 2026-09-28 | 05:45:21 | 26104276 | 174 | 1 | 46 | 4 | 10 | 1508.75 | 468 | 349.5 | 0.58 | 13.13 | -5.3 |
| 2026-09-28 | 05:45:39 | 26104276 | 174 | 1 | 47 | 4 | 11 | 1508.75 | 950 | 349.5 | 0.65 | 13.21 | -5.3 |
| 2026-09-28 | 05:45:58 | 26104276 | 174 | 1 | 48 | 4 | 12 | 1508.75 | 1432 | 349.5 | 0.58 | 13.39 | -5.3 |
| 2026-09-28 | 05:46:16 | 26104276 | 174 | 1 | 49 | 5 | 1 | 468 | 391.25 | 465.5 | 0.61 | 13.1 | -5.3 |
| 2026-09-28 | 05:46:35 | 26104276 | 174 | 1 | 50 | 5 | 2 | 950 | 391.25 | 465.5 | 0.6 | 13.1 | -5.3 |
| 2026-09-28 | 05:46:53 | 26104276 | 174 | 1 | 51 | 5 | 3 | 1432 | 391.25 | 465.5 | 0.59 | 13.15 | -5.3 |
| 2026-09-28 | 05:47:12 | 26104276 | 174 | 1 | 52 | 5 | 4 | 468 | 763.75 | 465.5 | 0.55 | 13.14 | -5.3 |
| 2026-09-28 | 05:47:30 | 26104276 | 174 | 1 | 53 | 5 | 5 | 950 | 763.75 | 465.5 | 0.62 | 13.37 | -5.3 |
| 2026-09-28 | 05:47:49 | 26104276 | 174 | 1 | 54 | 5 | 6 | 1432 | 763.75 | 465.5 | 0.65 | 13.36 | -5.3 |
| 2026-09-28 | 05:48:07 | 26104276 | 174 | 1 | 55 | 5 | 7 | 468 | 1136.25 | 465.5 | 0.6 | 13.09 | -5.3 |
| 2026-09-28 | 05:48:25 | 26104276 | 174 | 1 | 56 | 5 | 8 | 950 | 1136.25 | 465.5 | 0.56 | 13.06 | -5.3 |
| 2026-09-28 | 05:48:45 | 26104276 | 174 | 1 | 57 | 5 | 9 | 1432 | 1136.25 | 465.5 | 0.62 | 13.64 | -5.3 |
| 2026-09-28 | 05:49:03 | 26104276 | 174 | 1 | 58 | 5 | 10 | 468 | 1508.75 | 465.5 | 0.58 | 13.08 | -5.3 |
| 2026-09-28 | 05:49:21 | 26104276 | 174 | 1 | 59 | 5 | 11 | 950 | 1508.75 | 465.5 | 0.56 | 13.25 | -5.3 |

… (20,970 more rows in the original file)

## SP-400\_Setting\_Patterns.pdf

[Open the file](inputs/SP-400_Setting_Patterns.pdf) · PDF, 27 KB

```
--- page 1 of 5 ---
ANDERSON CREEK REFRACTORIES CO.   CURWENSVILLE, PA
PACK GRIPPER AND GENERAL NOTES
DWG NO.
SP-400
DATE
2026-09-24
REV
D
SHEET
1 OF 5
Dimensions in mm, green (unfired) sizes. Do not scale.
PLAN, LOOKING DOWN THROUGH THE TOOL
Pack 9S30 shown. Jaws closed.
FIXED JAW
MOVING JAW  (stroke 190, opens toward +Y)
X tool
Y tool
tGrip origin, Z down
161.25
PACK WIDTH W
PACK LENGTH
CAR AXES (wobjCar), PLAN
Origin at tail / robot-side datum corner, Z up from the deck.
X
Y
PIT SIDE
ROBOT SIDE
KILN
DOOR END
TAIL
deck 1900 x 1900
centre 950, 950
PACK ON THE CAR
Parallel course (1, 3, 5 ...)
   tool X along car +X
   tool Y along car -Y
Cross course (2, 4, 6 ...)
   tool X along car +Y
   tool Y along car +X
   (quarter turn of the gripper)
PACK DATA
CODE
SIZE (nominal, in.)
GREEN BRICK L x H x T
GREEN kg/pc
BRICKS ACROSS x ROWS
PACK LENGTH
PACK WIDTH W
COURSE HEIGHT
BRAND
9S25
9 x 4-1/2 x 2-1/2 straight
231 x 116 x 64.5
3.89
5 x 2
462
322.5
116
CLEARFIELD SD
9S30
9 x 4-1/2 x 3 straight
231 x 116 x 77.4
4.67
5 x 2
462
387
116
CLEARFIELD SD
12B35
12 x 6 x 3-1/2 furnace block
309 x 154 x 90
11.60
4 x 2
618
360
154
SUSQUE-AL 70
9S20
9 x 4-1/2 x 2 split
231 x 116 x 51.6
3.11
5 x 2
462
258
116
CLEARFIELD SD
1.  Brick are set on edge, faces dusted with parting sand, packed face to face across the jaws and end to end along them.
2.  The pack is pushed against the fence under the fixed jaw on the take-off table, whatever the size.
3.  Slot centres on sheets 2 to 5 are the centre of the pack. They are the same for robot and hand setting.
4.  A pack is to be within 6 mm of its slot centre in X and in Y. Bottom course is to be set to the deck within 3 mm.
5.  Nothing above 1120 over the deck. The height gate at the kiln door is set to this.
6.  Every slot in every course is to be filled. A car with an open slot is to be made good by hand before it goes to the kiln.
7.  Rev D: sheet 5 (12B35) added, SP-407 rev A.

--- page 2 of 5 ---
ANDERSON CREEK REFRACTORIES CO.   CURWENSVILLE, PA
SETTING PATTERN 9S25   9 X 4-1/2 X 2-1/2 STRAIGHT
DWG NO.
SP-401
DATE
2025-02-11
REV
C
SHEET
2 OF 5
Dimensions in mm, green (unfired) sizes. Do not scale.
PARALLEL COURSES  1, 3, 5, 7, 9
1
2
3
4
5
6
7
8
9
10
11
12
X
Y
482
372.5
SLOT CENTRES
(in setting order)
X
Y
X
Y
1
468
391.25
2
950
391.25
3
1432
391.25
4
468
763.75
5
950
763.75
6
1432
763.75
7
468
1136.25
8
950
1136.25
9
1432
1136.25
10
468
1508.75
11
950
1508.75
12
1432
1508.75
CROSS COURSES  2, 4, 6, 8
1
2
3
4
5
6
7
8
9
10
11
12
X
Y
372.5
482
SLOT CENTRES
(in setting order)
X
Y
X
Y
1
391.25
468
2
391.25
950
3
391.25
1432
4
763.75
468
5
763.75
950
6
763.75
1432
7
1136.25
468
8
1136.25
950
9
1136.25
1432
10
1508.75
468
11
1508.75
950
12
1508.75
1432
ELEVATION, FROM ROBOT SIDE
1
2
3
4
5
6
7
8
9
1120 height gate
9 courses x 116 = 1044 over deck
Packs per course:  12
Courses:  9
Packs per car:  108
Pieces per car:  1080
Pack:  462 x 322.5, course height 116
See SP-400 sheet 1 for gripper, axes and notes.

--- page 3 of 5 ---
ANDERSON CREEK REFRACTORIES CO.   CURWENSVILLE, PA
SETTING PATTERN 9S30   9 X 4-1/2 X 3 STRAIGHT
DWG NO.
SP-402
DATE
2025-02-11
REV
B
SHEET
3 OF 5
Dimensions in mm, green (unfired) sizes. Do not scale.
PARALLEL COURSES  1, 3, 5, 7, 9
1
2
3
4
5
6
7
8
9
X
Y
482
447
SLOT CENTRES
(in setting order)
X
Y
X
Y
1
468
503
2
950
503
3
1432
503
4
468
950
5
950
950
6
1432
950
7
468
1397
8
950
1397
9
1432
1397
CROSS COURSES  2, 4, 6, 8
1
2
3
4
5
6
7
8
9
X
Y
447
482
SLOT CENTRES
(in setting order)
X
Y
X
Y
1
503
468
2
503
950
3
503
1432
4
950
468
5
950
950
6
950
1432
7
1397
468
8
1397
950
9
1397
1432
ELEVATION, FROM ROBOT SIDE
1
2
3
4
5
6
7
8
9
1120 height gate
9 courses x 116 = 1044 over deck
Packs per course:  9
Courses:  9
Packs per car:  81
Pieces per car:  810
Pack:  462 x 387, course height 116
See SP-400 sheet 1 for gripper, axes and notes.

--- page 4 of 5 ---
ANDERSON CREEK REFRACTORIES CO.   CURWENSVILLE, PA
SETTING PATTERN 9S20   9 X 4-1/2 X 2 SPLIT
DWG NO.
SP-404
DATE
2025-03-03
REV
B
SHEET
4 OF 5
Dimensions in mm, green (unfired) sizes. Do not scale.
PARALLEL COURSES  1, 3, 5, 7, 9
1
2
3
4
5
6
7
8
9
10
11
12
X
Y
482
308
SLOT CENTRES
(in setting order)
X
Y
X
Y
1
468
488
2
950
488
3
1432
488
4
468
796
5
950
796
6
1432
796
7
468
1104
8
950
1104
9
1432
1104
10
468
1412
11
950
1412
12
1432
1412
CROSS COURSES  2, 4, 6, 8
1
2
3
4
5
6
7
8
9
10
11
12
X
Y
308
482
SLOT CENTRES
(in setting order)
X
Y
X
Y
1
488
468
2
488
950
3
488
1432
4
796
468
5
796
950
6
796
1432
7
1104
468
8
1104
950
9
1104
1432
10
1412
468
11
1412
950
12
1412
1432
ELEVATION, FROM ROBOT SIDE
1
2
3
4
5
6
7
8
9
1120 height gate
9 courses x 116 = 1044 over deck
Packs per course:  12
Courses:  9
Packs per car:  108
Pieces per car:  1080
Pack:  462 x 258, course height 116
See SP-400 sheet 1 for gripper, axes and notes.

--- page 5 of 5 ---
ANDERSON CREEK REFRACTORIES CO.   CURWENSVILLE, PA
SETTING PATTERN 12B35   12 X 6 X 3-1/2 FURNACE BLOCK
DWG NO.
SP-407
DATE
2026-09-24
REV
A
SHEET
5 OF 5
Dimensions in mm, green (unfired) sizes. Do not scale.
PARALLEL COURSES  1, 3, 5, 7
1
2
3
4
5
6
X
Y
638
420
SLOT CENTRES
(in setting order)
X
Y
1
631
530
2
1269
530
3
631
950
4
1269
950
5
631
1370
6
1269
1370
CROSS COURSES  2, 4, 6
1
2
3
4
5
6
X
Y
420
638
SLOT CENTRES
(in setting order)
X
Y
1
530
631
2
530
1269
3
950
631
4
950
1269
5
1370
631
6
1370
1269
ELEVATION, FROM ROBOT SIDE
1
2
3
4
5
6
7
1120 height gate
7 courses x 154 = 1078 over deck
Packs per course:  6
Courses:  7
Packs per car:  42
Pieces per car:  336
Pack:  618 x 360, course height 154
See SP-400 sheet 1 for gripper, axes and notes.
```
