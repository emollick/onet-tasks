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
