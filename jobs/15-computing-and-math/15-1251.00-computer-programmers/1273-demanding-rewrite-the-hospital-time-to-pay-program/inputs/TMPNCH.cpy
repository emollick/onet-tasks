      *****************************************************************
      *  COPY TMPNCH  -  TIME PUNCH RECORD FROM TMPUNX         LRECL 80
      *  SORTED BY EMP-NO, SEQ
      *  03/14/94 CC  ORIGINAL
      *  07/02/01 CC  ADD ALT-RATE, CHARGE
      *  10/19/09 CC  ADD FLAT-CODE, FLAT-AMT
      *  05/11/15 CC  ADD EXC BYTE FOR NEW CLOCKS
      *****************************************************************
       01  PN-REC.
           05  PN-EMP-NO               PIC 9(6).
           05  PN-SEQ                  PIC 9(4).
           05  PN-TYPE                 PIC X.
               88  PN-WORKED                     VALUE 'W'.
               88  PN-CALLBACK                   VALUE 'B'.
               88  PN-STANDBY                    VALUE 'S'.
               88  PN-PTO                        VALUE 'P'.
               88  PN-FLAT                       VALUE 'F'.
           05  PN-DATE-IN              PIC 9(8).
           05  PN-DATE-IN-X REDEFINES PN-DATE-IN.
               10  PN-YYYY-IN          PIC 9(4).
               10  PN-MM-IN            PIC 9(2).
               10  PN-DD-IN            PIC 9(2).
           05  PN-TIME-IN              PIC 9(4).
           05  PN-TIME-IN-X REDEFINES PN-TIME-IN.
               10  PN-IN-HH            PIC 9(2).
               10  PN-IN-MN            PIC 9(2).
           05  PN-TIME-OUT             PIC 9(4).
           05  PN-TIME-OUT-X REDEFINES PN-TIME-OUT.
               10  PN-OUT-HH           PIC 9(2).
               10  PN-OUT-MN           PIC 9(2).
           05  PN-HOURS                PIC 9(2)V99.
           05  PN-ALT-RATE             PIC S9(3)V99.
           05  PN-CHARGE               PIC X.
           05  PN-NO-MEAL              PIC X.
           05  PN-FLAT-CODE            PIC X(3).
           05  PN-FLAT-AMT             PIC S9(5)V99.
           05  PN-EXC                  PIC X.
           05  FILLER                  PIC X(31).
