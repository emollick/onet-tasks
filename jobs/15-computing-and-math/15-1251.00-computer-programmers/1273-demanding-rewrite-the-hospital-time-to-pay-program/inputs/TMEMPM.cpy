      *****************************************************************
      *  COPY TMEMPM  -  EMPLOYEE MASTER EXTRACT FOR TIME PAY  LRECL 50
      *  ONE RECORD PER POSITION, SORTED BY EMP-NO
      *  03/14/94 CC  ORIGINAL
      *  02/26/03 CC  ADD OT-PLAN (8/80 ELECTION)
      *  08/08/16 CC  SSN REPLACED BY PERSON-ID PER HR
      *****************************************************************
       01  EM-REC.
           05  EM-EMP-NO               PIC 9(6).
           05  EM-PERSON-ID            PIC X(8).
           05  EM-DEPT                 PIC 9(4).
           05  EM-JOB                  PIC X(5).
           05  EM-STATUS               PIC X.
           05  EM-OT-PLAN              PIC X.
           05  EM-BASE-RATE            PIC S9(3)V99.
           05  EM-HIRE-DATE            PIC 9(8).
           05  FILLER                  PIC X(12).
