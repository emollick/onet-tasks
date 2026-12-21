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
