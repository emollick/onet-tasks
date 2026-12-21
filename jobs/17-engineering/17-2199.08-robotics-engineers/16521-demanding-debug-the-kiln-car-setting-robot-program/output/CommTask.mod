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
  !
  ! 2026-10  Revised for start-up 2026-10-21, see MainSet.
  !   - load number is dnum here too. Must match MainSet
  !***************************************************************

  PERS dnum nLoadNew;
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
    VAR dnum nL;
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
