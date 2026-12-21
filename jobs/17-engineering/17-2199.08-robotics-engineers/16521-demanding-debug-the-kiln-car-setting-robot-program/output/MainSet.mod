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
  !
  ! 2026-10  Revised for start-up 2026-10-21. Load all four modules
  !          together, then Reset RAPID (T_COMM must reload too).
  !   - load numbers are dnum. A num holds 24 bits only, so 8 digit
  !     numbers were rounded and neighbouring loads looked the same
  !   - nIdx counts packs SET, not packs started (see rPlace)
  !   - clamp retry opens the jaws on the table, before lifting
  !   - motion supervision back to 100, pack weights in Recipe
  !***************************************************************

  ! ---- passed from T_COMM ----
  PERS dnum nLoadNew:=26105111;
  PERS num nCarNew:=340;
  PERS num nProdNew:=2;
  PERS bool bLoadReq:=FALSE;
  PERS bool bLoadReady:=TRUE;

  ! ---- car in progress, kept through power fail and PP to Main ----
  ! values below are for load 26105111, car 340: 40 packs are on the car
  PERS dnum nLoadCur:=26105111;
  PERS num nCar:=340;
  PERS num nProd:=2;
  ! packs set on this car so far
  PERS num nIdx:=40;
  PERS num nDeckZ:=-3.4263;
  PERS bool bDeckOK:=TRUE;
  PERS num nPerCrs:=9;
  PERS num nPacksCar:=81;
  ! clamp tries on the pack at the fence
  VAR num nTry:=0;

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
    ! leave at 100. If it trips, look at loPack in Recipe first
    MotionSup\On\TuneValue:=100;
    SetDO doTableHold,0;
    SetDO doCarRelease,0;
    ! restart with a pack in the jaws: the arm must know the weight
    IF DOutput(doClamp)=1 GripLoad loPack{nProd};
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
    IF nLoadNew=nLoadCur AND nCarNew=nCar AND bDeckOK=TRUE THEN
      ! same load on the same car after a stop: carry on from nIdx.
      TPWrite "Resuming load "+DnumToStr(nLoadCur,0)+", packs set "+NumToStr(nIdx,0);
    ELSE
      nLoadCur:=nLoadNew;
      nIdx:=0;
      bDeckOK:=FALSE;
      rProbeDeck;
      TPWrite "Starting load "+DnumToStr(nLoadCur,0)+", deck "+NumToStr(nDeckZ,1);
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
    nTry:=0;
    WHILE nIdx<nPacksCar DO
      rSetNext;
      nTry:=0;
    ENDWHILE
  ERROR
    IF ERRNO=ERR_WAIT_MAXTIME THEN
      ! clamp did not make: let go on the table, back off and have
      ! another go at the same pack for the same slot
      Incr nTry;
      ErrWrite\W,"Clamp not made","Load "+DnumToStr(nLoadCur,0)+" pack "+NumToStr(nIdx+1,0);
      SetDO doClamp,0;
      WaitDI diClampOpen,1;
      WaitTime 0.35;
      MoveL Offs(pPick,0,0,60),v200,fine,tGrip\WObj:=wobjTable;
      IF nTry>=3 THEN
        TPWrite "Clamp not made 3 times on one pack.";
        TPWrite "Check cell air and the pack, then Start.";
        Stop;
        nTry:=0;
      ENDIF
      ResetRetryCount;
      RETRY;
    ENDIF
    RAISE;
  ENDPROC

  PROC rReleaseCar()
    rHome;
    SetDO doCarRelease,1;
    WaitDI diCarInPos,0;
    SetDO doCarRelease,0;
    ! car has gone: its deck reading must not be used again. Not before
    ! this line, or a restart would probe a deck with brick on it
    bDeckOK:=FALSE;
    nIdx:=0;
    TPWrite "Car released, load "+DnumToStr(nLoadCur,0);
  ENDPROC

ENDMODULE
