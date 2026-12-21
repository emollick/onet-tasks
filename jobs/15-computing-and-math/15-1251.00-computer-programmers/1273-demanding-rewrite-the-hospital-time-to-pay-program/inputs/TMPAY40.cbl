       IDENTIFICATION DIVISION.
       PROGRAM-ID.    TMPAY40.
       AUTHOR.        C COOK.
       INSTALLATION.  HUECO BASIN REGIONAL MEDICAL CENTER.
       DATE-WRITTEN.  03/14/94.
      *****************************************************************
      *  TMPAY40 - TIME TO GROSS PAY, NON-EXEMPT STAFF
      *
      *  READS THE PUNCH EXTRACT (TMPUNX) AND THE EMPLOYEE MASTER
      *  EXTRACT, PRICES THE PAY PERIOD AND PRINTS THE GROSS PAY
      *  REGISTER.  RUNS BI-WEEKLY, JOB PAYB0140, STEP 030.
      *
      *  CHANGE LOG
      *  03/14/94 CC  ORIGINAL. REPLACES TMPAY30.
      *  11/02/95 CC  EVENING AND NIGHT DIFF BY THE HOUR, NOT BY SHIFT.
      *  12/27/96 CC  YEAR-END PERIOD - TMPUNX SENDS JAN DATES AS 12/32,
      *               12/33 AND SO ON, OLD YEAR, SO THE DAY NUMBER
      *               WORKS. LEAVE IT ALONE.
      *  09/30/98 CC  Y2K - 8 DIGIT DATES IN TMPNCH.
      *  07/02/01 CC  ALT-RATE FOR WORK IN A SECOND JOB CODE. CHARGE.
      *  02/26/03 CC  8/80 PLAN. OVER 8 IN A DAY, OVER 80 IN THE PERIOD.
      *  06/14/04 CC  TIE OUT 80-HOUR OVERTIME NET OF DAILY. HR 04-118.
      *  10/19/09 CC  FLAT AMOUNTS (TYPE F).
      *  08/23/12 CC  WEEKEND DIFF NOT FOR PER DIEM OR TEMP. HR 12-077.
      *  05/11/15 CC  NEW CLOCKS. EXC BYTE ADDED TO TMPNCH, NOT USED.
      *  08/08/16 CC  PERSON-ID REPLACES SSN. NO LOGIC CHANGE.
      *  01/09/23 CC  RATES PER PR-114 AMENDMENT 6.
      *****************************************************************
       ENVIRONMENT DIVISION.
       CONFIGURATION SECTION.
       SOURCE-COMPUTER.  IBM-390.
       OBJECT-COMPUTER.  IBM-390.
       SPECIAL-NAMES.
           C01 IS TOP-OF-PAGE.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT PUNCH-FILE    ASSIGN TO TMPUNCH.
           SELECT EMPM-FILE     ASSIGN TO TMEMPM.
           SELECT REGISTER-FILE ASSIGN TO TMREG.
       DATA DIVISION.
       FILE SECTION.
       FD  PUNCH-FILE
           RECORDING MODE IS F
           LABEL RECORDS ARE STANDARD.
           COPY TMPNCH.
       FD  EMPM-FILE
           RECORDING MODE IS F
           LABEL RECORDS ARE STANDARD.
           COPY TMEMPM.
       FD  REGISTER-FILE
           RECORDING MODE IS F
           LABEL RECORDS ARE STANDARD.
       01  REG-LINE                    PIC X(132).

       WORKING-STORAGE SECTION.
       01  WS-PARM-CARD.
           05  PC-PERIOD-ID            PIC X(6).
           05  FILLER                  PIC X.
           05  PC-START-DATE           PIC 9(8).
           05  PC-START-X REDEFINES PC-START-DATE.
               10  PC-START-YYYY       PIC 9(4).
               10  PC-START-MM         PIC 9(2).
               10  PC-START-DD         PIC 9(2).
           05  FILLER                  PIC X(65).

       01  WS-SWITCHES.
           05  WS-PUNCH-EOF-SW         PIC X       VALUE 'N'.
               88  PUNCH-EOF                       VALUE 'Y'.
           05  WS-EMPM-EOF-SW          PIC X       VALUE 'N'.
               88  EMPM-EOF                        VALUE 'Y'.

      *  RATES - PR-114 APPENDIX A
       01  WS-RATES.
           05  WS-EVE-RATE             PIC 9V99    VALUE 2.65.
           05  WS-NITE-RATE            PIC 9V99    VALUE 4.35.
           05  WS-WKND-RATE            PIC 9V99    VALUE 1.85.
           05  WS-CHG-RATE             PIC 9V99    VALUE 2.25.
           05  WS-STBY-RATE            PIC 9V99    VALUE 4.50.

      *  DAYS BEFORE THE FIRST OF EACH MONTH
       01  WS-CUM-VALUES.
           05  FILLER                  PIC X(18)
                                       VALUE '000031059090120151'.
           05  FILLER                  PIC X(18)
                                       VALUE '181212243273304334'.
       01  WS-CUM-TABLE REDEFINES WS-CUM-VALUES.
           05  WS-CUM-DAYS             PIC 9(3)    OCCURS 12 TIMES.

       01  WS-DATE-WORK.
           05  WS-JUL-START            PIC 9(3).
           05  WS-JUL-IN               PIC 9(3).
           05  WS-DAY-NO               PIC 9(2).
           05  WS-WK-NO                PIC 9.

      *  ALL CLOCK WORK IS IN MINUTES PAST MIDNIGHT OF THE IN-DATE
       01  WS-TIME-WORK                COMP.
           05  WS-IN-MIN               PIC S9(5).
           05  WS-OUT-MIN              PIC S9(5).
           05  WS-ELAPSED              PIC S9(5).
           05  WS-MEAL                 PIC S9(5).
           05  WS-PAID-MIN             PIC S9(5).
           05  WS-MID-MIN              PIC S9(5).
           05  WS-EVE-MIN              PIC S9(5).
           05  WS-NITE-MIN             PIC S9(5).
           05  WS-WIN-LO               PIC S9(5).
           05  WS-WIN-HI               PIC S9(5).
           05  WS-LAP-LO               PIC S9(5).
           05  WS-LAP-HI               PIC S9(5).
           05  WS-LAP                  PIC S9(5).
           05  WS-QTRS                 PIC S9(5).
           05  WS-ODD                  PIC S9(5).

       01  WS-LINE-WORK.
           05  WS-LINE-RATE            PIC 9(3)V99.
           05  WS-HRS                  PIC 9(2)V99.
           05  WS-DIFF-HRS             PIC 9(2)V99.
           05  WS-LINE-PAY             PIC 9(5)V99.
           05  WS-FLAT-AMT             PIC 9(5)V99.

       01  WS-EMP-ACCUM.
           05  WS-TOT-HRS              PIC 9(2)V99.
           05  WS-DAY-HRS              PIC 9(2)V99 OCCURS 14 TIMES.
           05  WS-WK-HRS               PIC 9(2)V99 OCCURS 2 TIMES.
           05  WS-OT-HRS               PIC 9(3)V99.
           05  WS-OVER-80              PIC S9(3)V99.
           05  WS-BASE-PAY             PIC 9(5)V99.
           05  WS-EVE-PAY              PIC 9(5)V99.
           05  WS-NITE-PAY             PIC 9(5)V99.
           05  WS-WKND-PAY             PIC 9(5)V99.
           05  WS-CHG-PAY              PIC 9(5)V99.
           05  WS-STBY-PAY             PIC 9(5)V99.
           05  WS-PTO-PAY              PIC 9(5)V99.
           05  WS-FLAT-PAY             PIC 9(5)V99.
           05  WS-OT-PAY               PIC 9(5)V99.
           05  WS-GROSS                PIC 9(5)V99.

       01  WS-SUBSCRIPTS               COMP.
           05  WS-D                    PIC S9(4).
           05  WS-W                    PIC S9(4).

       01  WS-GRAND-TOTALS.
           05  GT-EMPS                 PIC 9(5)    VALUE ZERO.
           05  GT-PUNCHES              PIC 9(7)    VALUE ZERO.
           05  GT-OT-HRS               PIC 9(6)V99 VALUE ZERO.
           05  GT-BASE                 PIC 9(8)V99 VALUE ZERO.
           05  GT-EVE                  PIC 9(8)V99 VALUE ZERO.
           05  GT-NITE                 PIC 9(8)V99 VALUE ZERO.
           05  GT-WKND                 PIC 9(8)V99 VALUE ZERO.
           05  GT-CHG                  PIC 9(8)V99 VALUE ZERO.
           05  GT-STBY                 PIC 9(8)V99 VALUE ZERO.
           05  GT-PTO                  PIC 9(8)V99 VALUE ZERO.
           05  GT-FLAT                 PIC 9(8)V99 VALUE ZERO.
           05  GT-OT                   PIC 9(8)V99 VALUE ZERO.
           05  GT-GROSS                PIC 9(8)V99 VALUE ZERO.

       01  WS-PRINT-CONTROL.
           05  WS-LINE-CT              PIC 9(3)    VALUE 99.
           05  WS-PAGE-CT              PIC 9(3)    VALUE ZERO.

       01  HD-1.
           05  FILLER                  PIC X(10)   VALUE 'TMPAY40-01'.
           05  FILLER                  PIC X(28)   VALUE SPACES.
           05  FILLER                  PIC X(54)   VALUE
               'HUECO BASIN REGIONAL MEDICAL CENTER GROSS PAY REGISTER'.
           05  FILLER                  PIC X(12)   VALUE SPACES.
           05  FILLER                  PIC X(7)    VALUE 'PERIOD '.
           05  HD-PERIOD               PIC X(6).
           05  FILLER                  PIC X(5)    VALUE SPACES.
           05  FILLER                  PIC X(5)    VALUE 'PAGE '.
           05  HD-PAGE                 PIC ZZ9.
           05  FILLER                  PIC X(2)    VALUE SPACES.
       01  HD-2.
           05  FILLER                  PIC X(44)   VALUE
               'EMP-NO DEPT P   HOURS  OT HRS      BASE     '.
           05  FILLER                  PIC X(44)   VALUE
               ' EVE    NIGHT     WKND    CHG     STBY      '.
           05  FILLER                  PIC X(44)   VALUE
               'PTO     FLAT        OT     GROSS            '.

       01  DL-1.
           05  DL-EMP-NO               PIC 9(6).
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-DEPT                 PIC 9(4).
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-PLAN                 PIC X.
           05  FILLER                  PIC X(3)    VALUE SPACES.
           05  DL-TOT-HRS              PIC Z9.99.
           05  FILLER                  PIC X(2)    VALUE SPACES.
           05  DL-OT-HRS               PIC ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-BASE                 PIC ZZ,ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-EVE                  PIC Z,ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-NITE                 PIC Z,ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-WKND                 PIC Z,ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-CHG                  PIC ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-STBY                 PIC Z,ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-PTO                  PIC Z,ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-FLAT                 PIC Z,ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-OT                   PIC ZZ,ZZ9.99.
           05  FILLER                  PIC X       VALUE SPACE.
           05  DL-GROSS                PIC ZZ,ZZ9.99.
           05  FILLER                  PIC X(12)   VALUE SPACES.

       01  TL-1.
           05  TL-LABEL                PIC X(24).
           05  TL-AMT                  PIC ZZ,ZZZ,ZZ9.99.
           05  FILLER                  PIC X(95)   VALUE SPACES.

       PROCEDURE DIVISION.
       0000-MAIN.
           PERFORM 1000-INITIALIZE.
           PERFORM 2000-PROCESS-EMPLOYEE UNTIL EMPM-EOF.
           PERFORM 9000-FINISH.
           STOP RUN.

       1000-INITIALIZE.
           OPEN INPUT  PUNCH-FILE
                       EMPM-FILE
                OUTPUT REGISTER-FILE.
           ACCEPT WS-PARM-CARD FROM SYSIN.
           MOVE PC-PERIOD-ID TO HD-PERIOD.
           COMPUTE WS-JUL-START = WS-CUM-DAYS (PC-START-MM)
                                + PC-START-DD.
           PERFORM 8100-READ-EMPM.
           PERFORM 8200-READ-PUNCH.

       2000-PROCESS-EMPLOYEE.
           PERFORM 2100-CLEAR-ACCUM.
           PERFORM 8200-READ-PUNCH
               UNTIL PUNCH-EOF OR PN-EMP-NO NOT < EM-EMP-NO.
           PERFORM 3000-PROCESS-PUNCH
               UNTIL PUNCH-EOF OR PN-EMP-NO NOT = EM-EMP-NO.
           PERFORM 4000-OVERTIME.
           PERFORM 5000-GROSS-AND-PRINT.
           PERFORM 8100-READ-EMPM.

       2100-CLEAR-ACCUM.
           INITIALIZE WS-EMP-ACCUM.
           MOVE EM-BASE-RATE TO WS-LINE-RATE.

      *---------------------------------------------------------------
      *  ONE PUNCH RECORD
      *---------------------------------------------------------------
       3000-PROCESS-PUNCH.
           PERFORM 3050-DAY-NUMBER.
           IF PN-ALT-RATE > ZERO
              MOVE PN-ALT-RATE TO WS-LINE-RATE.
           EVALUATE TRUE
              WHEN PN-WORKED
              WHEN PN-CALLBACK
                 PERFORM 3100-WORKED
              WHEN PN-STANDBY
                 PERFORM 3500-STANDBY
              WHEN PN-PTO
                 PERFORM 3600-PTO
              WHEN PN-FLAT
                 PERFORM 3700-FLAT-AMOUNT
           END-EVALUATE.
           PERFORM 8200-READ-PUNCH.

       3050-DAY-NUMBER.
           COMPUTE WS-JUL-IN = WS-CUM-DAYS (PN-MM-IN) + PN-DD-IN.
           COMPUTE WS-DAY-NO = WS-JUL-IN - WS-JUL-START + 1.
           IF WS-DAY-NO > 7
              MOVE 2 TO WS-WK-NO
           ELSE
              MOVE 1 TO WS-WK-NO.

      *---------------------------------------------------------------
      *  WORKED SHIFT OR CALL-BACK
      *---------------------------------------------------------------
       3100-WORKED.
           PERFORM 3110-ROUND-CLOCK.
           MOVE ZERO TO WS-MEAL.
           IF WS-ELAPSED > 360 AND PN-NO-MEAL NOT = 'Y'
              MOVE 30 TO WS-MEAL.
           COMPUTE WS-PAID-MIN = WS-ELAPSED - WS-MEAL.
           COMPUTE WS-HRS = WS-PAID-MIN / 60.
           PERFORM 3200-EVE-NIGHT.
           PERFORM 3300-WEEKEND.
           IF PN-CHARGE = 'Y'
              COMPUTE WS-LINE-PAY = WS-HRS * WS-CHG-RATE
              ADD WS-LINE-PAY TO WS-CHG-PAY.
           IF PN-CALLBACK AND WS-HRS < 2.00
              MOVE 2.00 TO WS-HRS.
           COMPUTE WS-LINE-PAY = WS-HRS * WS-LINE-RATE.
           ADD WS-LINE-PAY TO WS-BASE-PAY.
           ADD WS-HRS TO WS-TOT-HRS
                         WS-DAY-HRS (WS-DAY-NO)
                         WS-WK-HRS (WS-WK-NO).

      *  QUARTER HOUR ROUNDING, 7 DOWN 8 UP
       3110-ROUND-CLOCK.
           DIVIDE PN-IN-MN BY 15 GIVING WS-QTRS REMAINDER WS-ODD.
           IF WS-ODD > 7
              ADD 1 TO WS-QTRS.
           COMPUTE WS-IN-MIN = PN-IN-HH * 60 + WS-QTRS * 15.
           DIVIDE PN-OUT-MN BY 15 GIVING WS-QTRS REMAINDER WS-ODD.
           IF WS-ODD > 7
              ADD 1 TO WS-QTRS.
           COMPUTE WS-OUT-MIN = PN-OUT-HH * 60 + WS-QTRS * 15.
           IF WS-OUT-MIN NOT > WS-IN-MIN
              ADD 1440 TO WS-OUT-MIN.
           COMPUTE WS-ELAPSED = WS-OUT-MIN - WS-IN-MIN.

      *  EVENING 1500-2300, NIGHT 2300-0700.  MEAL COMES OUT OF
      *  WHICHEVER ONE THE MIDDLE OF THE SHIFT IS IN.
       3200-EVE-NIGHT.
           MOVE ZERO TO WS-EVE-MIN WS-NITE-MIN.
           COMPUTE WS-MID-MIN = (WS-IN-MIN + WS-OUT-MIN) / 2.
           MOVE 0    TO WS-WIN-LO.
           MOVE 420  TO WS-WIN-HI.
           PERFORM 3250-OVERLAP.
           ADD WS-LAP TO WS-NITE-MIN.
           MOVE 900  TO WS-WIN-LO.
           MOVE 1380 TO WS-WIN-HI.
           PERFORM 3250-OVERLAP.
           ADD WS-LAP TO WS-EVE-MIN.
           MOVE 1380 TO WS-WIN-LO.
           MOVE 1860 TO WS-WIN-HI.
           PERFORM 3250-OVERLAP.
           ADD WS-LAP TO WS-NITE-MIN.
           IF (WS-EVE-MIN + WS-NITE-MIN) * 2 NOT < WS-PAID-MIN
              COMPUTE WS-DIFF-HRS = WS-EVE-MIN / 60
              COMPUTE WS-LINE-PAY = WS-DIFF-HRS * WS-EVE-RATE
              ADD WS-LINE-PAY TO WS-EVE-PAY
              COMPUTE WS-DIFF-HRS = WS-NITE-MIN / 60
              COMPUTE WS-LINE-PAY = WS-DIFF-HRS * WS-NITE-RATE
              ADD WS-LINE-PAY TO WS-NITE-PAY.

       3250-OVERLAP.
           MOVE WS-IN-MIN TO WS-LAP-LO.
           IF WS-WIN-LO > WS-LAP-LO
              MOVE WS-WIN-LO TO WS-LAP-LO.
           MOVE WS-OUT-MIN TO WS-LAP-HI.
           IF WS-WIN-HI < WS-LAP-HI
              MOVE WS-WIN-HI TO WS-LAP-HI.
           COMPUTE WS-LAP = WS-LAP-HI - WS-LAP-LO.
           IF WS-LAP < ZERO
              MOVE ZERO TO WS-LAP.
           IF WS-MID-MIN NOT < WS-WIN-LO AND WS-MID-MIN < WS-WIN-HI
              SUBTRACT WS-MEAL FROM WS-LAP.

      *  DAY 1 IS A SUNDAY.  NO WEEKEND DIFF FOR PER DIEM OR TEMP.
       3300-WEEKEND.
           IF EM-STATUS NOT = 'D' OR 'T'
              IF WS-DAY-NO = 1 OR 7 OR 8 OR 14
                 COMPUTE WS-LINE-PAY = WS-HRS * WS-WKND-RATE
                 ADD WS-LINE-PAY TO WS-WKND-PAY.

      *---------------------------------------------------------------
      *  STANDBY, PTO, FLAT AMOUNTS
      *---------------------------------------------------------------
       3500-STANDBY.
           PERFORM 3110-ROUND-CLOCK.
           COMPUTE WS-HRS = WS-ELAPSED / 60.
           COMPUTE WS-LINE-PAY = WS-HRS * WS-STBY-RATE.
           ADD WS-LINE-PAY TO WS-STBY-PAY.

       3600-PTO.
           COMPUTE WS-LINE-PAY = PN-HOURS * EM-BASE-RATE.
           ADD WS-LINE-PAY TO WS-PTO-PAY.
           ADD PN-HOURS TO WS-TOT-HRS
                           WS-WK-HRS (WS-WK-NO).

       3700-FLAT-AMOUNT.
           MOVE PN-FLAT-AMT TO WS-FLAT-AMT.
           ADD WS-FLAT-AMT TO WS-FLAT-PAY.

      *---------------------------------------------------------------
      *  OVERTIME
      *  PLAN 8  OVER 8 IN A DAY, THEN OVER 80 NET OF DAILY
      *  PLAN 4  OVER 40 IN A WEEK
      *  STRAIGHT TIME IS ALREADY IN BASE. THIS ADDS THE HALF.
      *---------------------------------------------------------------
       4000-OVERTIME.
           IF EM-OT-PLAN = '8'
              PERFORM 4100-DAILY-OT
                  VARYING WS-D FROM 1 BY 1 UNTIL WS-D > 14
              COMPUTE WS-OVER-80 = WS-TOT-HRS - WS-OT-HRS - 80
              IF WS-OVER-80 > ZERO
                 ADD WS-OVER-80 TO WS-OT-HRS
              END-IF
           ELSE
              PERFORM 4200-WEEKLY-OT
                  VARYING WS-W FROM 1 BY 1 UNTIL WS-W > 2
           END-IF.
           COMPUTE WS-OT-PAY = WS-OT-HRS * EM-BASE-RATE * 0.5.

       4100-DAILY-OT.
           IF WS-DAY-HRS (WS-D) > 8
              COMPUTE WS-OT-HRS = WS-OT-HRS + WS-DAY-HRS (WS-D) - 8.

       4200-WEEKLY-OT.
           IF WS-WK-HRS (WS-W) > 40
              COMPUTE WS-OT-HRS = WS-OT-HRS + WS-WK-HRS (WS-W) - 40.

      *---------------------------------------------------------------
      *  GROSS AND REGISTER LINE
      *---------------------------------------------------------------
       5000-GROSS-AND-PRINT.
           COMPUTE WS-GROSS = WS-BASE-PAY + WS-EVE-PAY + WS-NITE-PAY
                            + WS-WKND-PAY + WS-CHG-PAY + WS-STBY-PAY
                            + WS-PTO-PAY + WS-FLAT-PAY + WS-OT-PAY.
           IF WS-LINE-CT > 54
              PERFORM 5100-HEADINGS.
           MOVE EM-EMP-NO    TO DL-EMP-NO.
           MOVE EM-DEPT      TO DL-DEPT.
           MOVE EM-OT-PLAN   TO DL-PLAN.
           MOVE WS-TOT-HRS   TO DL-TOT-HRS.
           MOVE WS-OT-HRS    TO DL-OT-HRS.
           MOVE WS-BASE-PAY  TO DL-BASE.
           MOVE WS-EVE-PAY   TO DL-EVE.
           MOVE WS-NITE-PAY  TO DL-NITE.
           MOVE WS-WKND-PAY  TO DL-WKND.
           MOVE WS-CHG-PAY   TO DL-CHG.
           MOVE WS-STBY-PAY  TO DL-STBY.
           MOVE WS-PTO-PAY   TO DL-PTO.
           MOVE WS-FLAT-PAY  TO DL-FLAT.
           MOVE WS-OT-PAY    TO DL-OT.
           MOVE WS-GROSS     TO DL-GROSS.
           WRITE REG-LINE FROM DL-1 AFTER ADVANCING 1 LINE.
           ADD 1 TO WS-LINE-CT GT-EMPS.
           ADD WS-OT-HRS   TO GT-OT-HRS.
           ADD WS-BASE-PAY TO GT-BASE.
           ADD WS-EVE-PAY  TO GT-EVE.
           ADD WS-NITE-PAY TO GT-NITE.
           ADD WS-WKND-PAY TO GT-WKND.
           ADD WS-CHG-PAY  TO GT-CHG.
           ADD WS-STBY-PAY TO GT-STBY.
           ADD WS-PTO-PAY  TO GT-PTO.
           ADD WS-FLAT-PAY TO GT-FLAT.
           ADD WS-OT-PAY   TO GT-OT.
           ADD WS-GROSS    TO GT-GROSS.

       5100-HEADINGS.
           ADD 1 TO WS-PAGE-CT.
           MOVE WS-PAGE-CT TO HD-PAGE.
           WRITE REG-LINE FROM HD-1 AFTER ADVANCING TOP-OF-PAGE.
           WRITE REG-LINE FROM HD-2 AFTER ADVANCING 2 LINES.
           MOVE SPACES TO REG-LINE.
           WRITE REG-LINE AFTER ADVANCING 1 LINE.
           MOVE 4 TO WS-LINE-CT.

       8100-READ-EMPM.
           READ EMPM-FILE
               AT END MOVE 'Y' TO WS-EMPM-EOF-SW.

       8200-READ-PUNCH.
           READ PUNCH-FILE
               AT END MOVE 'Y' TO WS-PUNCH-EOF-SW
               NOT AT END ADD 1 TO GT-PUNCHES
           END-READ.

       9000-FINISH.
           MOVE 'POSITIONS' TO TL-LABEL.
           MOVE GT-EMPS TO TL-AMT.
           WRITE REG-LINE FROM TL-1 AFTER ADVANCING 3 LINES.
           MOVE 'PUNCH RECORDS READ' TO TL-LABEL.
           MOVE GT-PUNCHES TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'OVERTIME HOURS' TO TL-LABEL.
           MOVE GT-OT-HRS TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'BASE' TO TL-LABEL.
           MOVE GT-BASE TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'EVENING' TO TL-LABEL.
           MOVE GT-EVE TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'NIGHT' TO TL-LABEL.
           MOVE GT-NITE TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'WEEKEND' TO TL-LABEL.
           MOVE GT-WKND TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'CHARGE' TO TL-LABEL.
           MOVE GT-CHG TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'STANDBY' TO TL-LABEL.
           MOVE GT-STBY TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'PTO' TO TL-LABEL.
           MOVE GT-PTO TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'FLAT AMOUNTS' TO TL-LABEL.
           MOVE GT-FLAT TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'OVERTIME PREMIUM' TO TL-LABEL.
           MOVE GT-OT TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           MOVE 'GROSS PAY' TO TL-LABEL.
           MOVE GT-GROSS TO TL-AMT.
           PERFORM 9100-TOTAL-LINE.
           CLOSE PUNCH-FILE EMPM-FILE REGISTER-FILE.

       9100-TOTAL-LINE.
           WRITE REG-LINE FROM TL-1 AFTER ADVANCING 1 LINE.
