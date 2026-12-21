# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0048351\_Change\_Plan.docx

[Open the file](output/CHG0048351_Change_Plan.docx) · Word document, 129 KB

Change CHG0048351, following incident INC0090377. For Winona Riley, Andes Pacific Cargo Airlines. From Systems Software, Blue Lagoon Cargo Data Services. May 12, 2026.

#### 1 Summary

**The correction for Friday’s failure cannot go into production on May 17. It goes in on June 7.** IBM has found that UJ96412, the version you asked for, can itself stop every system at once. Its replacement can start only when all our systems are already running a preparatory fix, and that fix goes in on May 17. Until June 7 a higher limit, set on May 13, protects you from a repeat. The security service goes in on May 17 as you asked, and your dangerous goods rule stays in force throughout.

| **You asked for**                  | **What we will do**                                                                                                                                                             | **In production**           |
|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| UJ96412, the correction for Friday | **Not installed.** Replaced by UJ97055, which contains the same correction and repairs the fault IBM found in UJ96412.                                                          | **June 7**                  |
| UJ96655, RACF integrity            | **Installed as asked,** with the other service it depends on.                                                                                                                   | **May 17**                  |
| UJ95877, shared data set damage    | **Already in production,** inside the newer UJ96207. IBM has since found a fault in UJ96207, so we add its repair, UJ96820.                                                     | April 19; repair **May 17** |
| LCMOM01 still doing its job        | **Replaced by LCMOM02, which does the same job.** LCMOM01 does not fit the new level of the output manager. Left as it was, your declarations would have lost their protection. | **May 17**                  |

##### On Monday, May 18

**You will have:** the security service on both systems, two weeks before May 31; the shared data set correction with its repair; dangerous goods declarations held for 240 minutes and kept for their own printer; and a JES2 limit of 55,000, with about 18,000 in use at the busiest hour.

**You will not have:** the correction for the fault behind Friday’s failure. The fault will go on until June 7.

##### What protects you from a repeat of Friday

JES2 is the part of the system that queues work and print. It keeps track of them in a fixed pool of internal blocks, called BERTs. A fault loses about 800 of them each working day. On Friday all 30,000 were used and JES2 took no more work. The restart gave them back, but the loss goes on. **At the old limit we would run out again about June 4, three days before the correction.**

On May 13 we raise the limit to 55,000 with the systems running. The busiest hour before June 7 should then use under 32,000. If the correction had to wait for June 21, the figure would be about 42,000, still below the alarm at 44,000.

An alarm did come on April 30, eight days before the failure. It was logged and not followed up. From May 13 the operations shift lead sends the 05:00 reading and the daily high to the systems programmer and to the manager, Gary Guzman, every day. An alarm, or a reading more than 1,500 above the forecast, is acted on the same day.

(picture)

#### 2 Why the correction cannot go in sooner

- **It needs two rounds of restarts.** Every system in the group must be running UJ96118 before any one of them starts with UJ97055. A system without UJ96118 would fail at once, and could come back only by a cold start, which discards all queued work.

- **Two rounds do not fit in one window.** One round of MIA1 and MIA2 takes 170 minutes. The way back takes another 170. The window is 360. Schedule C.4 counts the way back as part of the window.

- **Stopping all the systems together is ruled out.** It would be quicker and would also recover the lost blocks, but Schedule C.3 requires one production system in service at all times.

- **No earlier date works.** May 24 and May 31 are in freeze periods. Between them, production could be changed only from May 27 to 18:00 on May 29. Set A is your way back until May 27, so the test system can start the new level no earlier than that evening. Its 48 hours of proof would end after the month-end freeze begins.

#### 3 What will be installed

We keep two copies of the system disks, set A and set B. We install on the idle set and then restart from it. Today all three systems run from set A, so set B is changed for May 17 and set A for June 7. Set B never received the April service, so that goes on too. Without it, the May 17 move would have taken away your April correction.

| **Service**                                                    | **What it is, and why it is in the plan**                                                                                           | **Set B, May 17** | **Set A, June 7** |
|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|-------------------|-------------------|
| **You asked for these, or their replacements**                 |                                                                                                                                     |                   |                   |
| UJ97055                                                        | JES2. Corrects the loss of BERTs. Contains UJ96412 and repairs the fault in it (IBM OA68120).                                       | No                | Yes               |
| UJ96655                                                        | RACF. Integrity service. IBM restricts the details.                                                                                 | Yes               | Yes               |
| UJ96207                                                        | Shared data set damage. Contains UJ95877.                                                                                           | Yes               | There since April |
| UJ96820                                                        | Repairs UJ96207, which could fail when a shared data set is closed (OA68199).                                                       | Yes               | Yes               |
| **Needed by the items above**                                  |                                                                                                                                     |                   |                   |
| UJ96118                                                        | JES2. The preparatory fix. Must be running on MIA1, MIA2 and MIAT before UJ97055 starts anywhere.                                   | Yes               | Yes               |
| UJ95990                                                        | JES2. Stops an output selection loop. Required by UJ96118.                                                                          | Yes               | There since April |
| UJ96940                                                        | Base system. The other half of UJ97055. IBM requires the two together.                                                              | No                | Yes               |
| UJ96871                                                        | Base system. Integrity service. IBM requires it with UJ96655.                                                                       | Yes               | Yes               |
| UJ97101                                                        | Repairs UJ96871, which could stop a system with wait state 07B (OA68244).                                                           | Yes               | Yes               |
| UJ96599                                                        | TCP/IP. Required by UJ97101.                                                                                                        | Yes               | Yes               |
| UJ96702                                                        | RACF. Contains UJ96301, which UJ96655 requires, and repairs a fault in it (OA67955).                                                | Yes               | Yes               |
| UJ96050                                                        | Restarts signalling paths between systems. Required by UJ96871 and UJ96940.                                                         | Yes               | There since April |
| **Meridian Output Manager (MOM), which prints your documents** |                                                                                                                                     |                   |                   |
| MP40198                                                        | Matches UJ95990. Prevents duplicate output.                                                                                         | Yes               | There since April |
| MP40217 MP40231                                                | Match UJ97055. Must be running on every system before UJ97055 starts anywhere, or printing stops. That is why they go in on May 17. | Yes               | Yes               |
| LCMOM02                                                        | Our modification for your dangerous goods declarations. Replaces LCMOM01, which MP40231 removes.                                    | Yes               | Yes               |

Not installed: UJ96412, UJ95877 and UJ96301, because newer service contains them, and 26 other items we have received that nobody asked for and nothing here needs. Our other two local modifications, LCSMF01 and LCRAC01, are not affected. The jobs for both dates are in CHG0048351_Installation_Jobs.txt, and LCMOM02 with its note is in LCMOM02_Local_Modification.txt.

#### 4 Schedule

| **When (Miami time)**          | **What happens**                                                                                                                                                                             | **Effect on you**                  |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| Wed May 13, 06:00              | BERT limit raised from 30,000 to 55,000 by command.                                                                                                                                          | None                               |
| Wed May 13, from 08:00         | Service and LCMOM02 installed on set B, which no system is using. Then the RACF data sets are copied and their templates raised.                                                             | None                               |
| Wed May 13, 19:00 to 23:00     | Test system MIAT restarts from set B. Spare evening: Thu May 14, same hours. It runs at least 48 hours and stays on set B until June 3.                                                      | None                               |
| Sat May 16, 20:00              | Go or no-go, on the conditions in section 5.                                                                                                                                                 | You are told the result            |
| **Sun May 17, 00:00 to 06:00** | **00:00 to 01:25** MIA1 moves to set B. **01:25 to 02:50** MIA2 moves to set B, starting only when MIA1 has passed its checks. **03:10** is the latest time to begin returning both systems. | One system in service at all times |
| May 17 to May 27               | Set A is left untouched as the way back.                                                                                                                                                     | None                               |
| Thu May 28                     | Latest IBM fault list read. Trial run of the set A installation, which changes nothing.                                                                                                      | None                               |
| Wed June 3                     | From 08:00, service installed on set A. At 19:00 MIAT restarts from set A, the first system with the correction. Spare evening: Thu June 4.                                                  | None expected. See risk 3          |
| **Sun June 7, 00:00 to 06:00** | MIA1, then MIA2, move to set A, with the same times as May 17. **The loss of BERTs stops when MIA2 is back.**                                                                                | One system in service at all times |
| Sun June 21                    | Reserve window for either step. The CICS work pencilled in can move.                                                                                                                         | \-                                 |

Systems Software installs the service. The operations shift lead runs the restarts. The two together take the go or no-go decision and any decision to return.

#### 5 Work before and after

##### Before the test system restarts, May 13

- Check that the two reserve checkpoint data sets (NEWCKPT1 and NEWCKPT2) are large enough for the higher BERT limit, and enter the limit in the JES2 start-up statements.

- Copy the shared RACF data sets, then raise the templates once with the program from set B. IBM requires this before the first restart with UJ96655. Systems without UJ96655 are not affected.

##### Conditions for going ahead on May 17

- MIAT has run for 48 hours on set B without a new fault.

- Dangerous goods test passed on MIAT: form DGD1 for Andes Pacific and for another client, with the printer ready and not ready. Forms AWB1, LBL1 and CSD1 also print.

- A test shared data set has been extended, closed and reopened on MIAT without an error.

##### After each system restarts on May 17

- Confirm it is running from the new set, JES2 and MOM are active, sign-on works, and the dangerous goods test passes again. New messages to expect: IGW038A, and changed text for ICH408I.

- On Monday, May 18, we follow your first live DGD1 declarations and report the hold time and printer to you by noon.

##### Before June 3

- Confirm that MIA1, MIA2 and MIAT all run from set B with MOM active. **If any one does not, the correction is not started.**

- Change alarm rule J2001. UJ97055 moves the percentage in the BERT alarm by one word, and the present rule would miss it. The new rule finds the percentage wherever it is. Both message forms are tested by May 29.

- If IBM reports a new fault that changes this plan, you get the changed pages by June 3.

##### After June 7

- The 05:00 BERT reading should stop rising. We confirm this to you on June 12. Blocks already lost, about 20,000, stay lost, which is why the limit stays at 55,000. Use should then peak near 33,000.

#### 6 Risks we are accepting, and why

|     | **Risk**                                                                                                                                   | **Why we accept it, and what limits it**                                                                                                                                                                            |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | The loss of BERTs goes on until June 7.                                                                                                    | There is no safe earlier date (section 2). The limit of 55,000 lasts until about July 8 at the highest loss rate we have measured. June 21 is in reserve.                                                           |
| 2   | UJ97055 has one open fault and no repair yet (OA68377, estimated end of June). It can bring JES2 down while its checkpoint is being moved. | IBM says it affects only users with both checkpoints in coupling facility structures. Ours has one on disk, confirmed on May 12. We will not move it until IBM’s repair is installed. Waiting would prolong risk 1. |
| 3   | From June 3, test system MIAT runs the correction while sharing the JES2 queue with production.                                            | IBM supports this mix because production will be at UJ96118. It is the only way to prove the correction first. We wait until the month-end freeze ends at 06:00 that day.                                           |
| 4   | Several items are new. MP40231 is dated May 11, UJ97055 May 10 and UJ97101 May 8.                                                          | Each repairs or matches something we need. Each runs on MIAT for at least 48 hours first.                                                                                                                           |
| 5   | LCMOM02 has not yet run on a real system.                                                                                                  | Its logic was checked against the old version in 36,864 simulated cases, with the same result in every one. It must pass on MIAT before production moves.                                                           |
| 6   | One production system carries all the work for 85 minutes, twice in each window.                                                           | Schedule C.3 allows it, and it is the only way to change either system without stopping both. The two are never restarted together.                                                                                 |
| 7   | The higher BERT limit cannot be lowered without stopping all systems. It uses 425 of the 640 spare records in the smaller checkpoint.      | We do not need to lower it. 215 records stay free, enough for about 12,000 more BERTs.                                                                                                                              |
| 8   | MP40231 treats form CSD1 (consignment security declaration) as a form of its own: 30 minutes’ hold instead of 60, and its own printer.     | It comes with the service and cannot be left out. If you do not print CSD1, nothing changes. If you do, the MIAT test must show it printing.                                                                        |
| 9   | One SMP/E safety check is overridden when MP40231 replaces the module that LCMOM01 changed.                                                | The usual step, removing LCMOM01 first, would fail or would also remove January’s service. The override is confined to that job, which may report only that one conflict.                                           |

#### 7 The way back

The way back is always a restart from the set the system has just left. It takes 85 minutes for one system and 170 for both.

| **If this happens**                    | **We do this**                                                                                                                     | **In service by** |
|----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| May 17: MIA1 fails its checks at 01:25 | MIA2 is not touched. MIA1 returns to set A.                                                                                        | 02:50             |
| May 17: MIA2 fails its checks at 02:50 | MIA2 returns to set A, then MIA1.                                                                                                  | 05:40             |
| Both must go back, for any reason      | Decision no later than 03:10. One at a time.                                                                                       | 06:00             |
| A serious fault appears after May 17   | Until June 3 set A is intact. Each system can return in 85 minutes, one at a time. Outside a window we ask for your consent first. | 85 minutes each   |
| June 7: either system fails its checks | Return to set B, at the same times as above. IBM supports UJ96118 as the level to fall back to.                                    | As above          |

- The RACF templates, the BERT limit and the new JES2 level on set B need no undoing.

- From 19:00 on June 3, no system may start from a level without UJ96118. After that, set B is the only way back.

- **If May 17 fails,** the BERT limit still protects you. The security service moves to June 7, which misses your May 31 date but is day 45 of the 45 days in Schedule C.8. The correction moves to June 21.

- **If June 7 fails,** production stays on set B and the correction moves to June 21.

## CHG0048351\_Installation\_Jobs.txt

[Open the file](output/CHG0048351_Installation_Jobs.txt) · text, 20 KB

```
//* ===================================================================
//* INSTALLATION JOBS           BLUE LAGOON CARGO DATA SERVICES, INC.
//* CHANGE CHG0048351           INCIDENT INC0090377        2026-05-12
//* ===================================================================
//* THESE ARE ALL THE JOBS IN THE CHANGE PLAN, IN RUNNING ORDER.
//* EACH IS SUBMITTED ON ITS OWN, AFTER THE OUTPUT OF THE ONE BEFORE
//* IT HAS BEEN READ.
//*
//* STAGE 1   RESIDENT SET B (MVST200, MOMT200)   PRODUCTION MAY 17
//*   SSMP5101  RECEIVE CURRENT HOLDDATA (FILE CREATED 2026-05-12 05:00)
//*   SSMP5102  RECEIVE THE REWORKED LOCAL MODIFICATION LCMOM02
//*   SSMP5103  APPLY CHECK, Z/OS SERVICE, SET B (MVST200)
//*   SSMP5104  APPLY, Z/OS SERVICE, SET B (MVST200)
//*   SSMP5105  APPLY CHECK, MOM SERVICE, SET B (MOMT200)
//*   SSMP5106  APPLY, MOM SERVICE, SET B (MOMT200)
//*   SSMP5107  APPLY CHECK, LOCAL MODIFICATION, SET B (MOMT200)
//*   SSMP5108  APPLY, LOCAL MODIFICATION, SET B (MOMT200)
//*   SSMP5109  PROVE WHAT IS ON SET B
//*   SSMP5110  COPY THE SHARED RACF DATA SETS (BEFORE THE TEMPLATE UPDATE)
//*   SSMP5111  RAISE THE RACF TEMPLATES (++HOLD ACTION OF UJ96655)
//* STAGE 2   RESIDENT SET A (MVST100, MOMT100)   PRODUCTION JUNE 7
//*   SSMP5201  RECEIVE HOLDDATA OF THE DAY
//*   SSMP5202  APPLY CHECK, Z/OS SERVICE, SET A (MVST100)
//*   SSMP5203  APPLY, Z/OS SERVICE, SET A (MVST100)
//*   SSMP5204  APPLY CHECK, MOM SERVICE, SET A (MOMT100)
//*   SSMP5205  APPLY, MOM SERVICE, SET A (MOMT100)
//*   SSMP5206  APPLY CHECK, LOCAL MODIFICATION, SET A (MOMT100)
//*   SSMP5207  APPLY, LOCAL MODIFICATION, SET A (MOMT100)
//*   SSMP5208  PROVE WHAT IS ON SET A
//*
//* NOTES
//* - ALL PTFS ARE ALREADY RECEIVED.  ONLY HOLDDATA AND LCMOM02 ARE
//*   RECEIVED HERE.
//* - EVERY SYSMOD IS NAMED IN SELECT.  GROUP AND GROUPEXTEND ARE NOT
//*   USED, SO NOTHING ELSE CAN COME IN.
//* - NO JOB RUNS ACCEPT OR RESTORE.  THE WAY BACK IS AN IPL FROM THE
//*   OTHER RESIDENT SET.
//* - HOLDDATA FILES ARE MEMBERS HDYYMMDD OF SYSS.CHANGE.CNTL.
//* - THE LCMOM02 TEXT IN SSMP5102 IS THE SAME AS IN THE SEPARATE
//*   LOCAL MODIFICATION FILE, WHERE THE REASONING IS GIVEN.
//*
//* OPERATOR COMMANDS THAT BELONG TO THE PLAN BUT ARE NOT JOBS
//*   WED MAY 13, 06:00, ON MIA1   $D CKPTSPACE
//*                                $T CKPTSPACE,BERTNUM=55000
//*                                $D CKPTSPACE
//*   EXPECT BERTNUM=55000, CKPT1 UNUSED=755, CKPT2 UNUSED=215 (ABOUT).
//*   SET THE SAME VALUE IN THE JES2 INITIALIZATION STATEMENTS.
//*   BEFORE THE MIAT IPL ON JUNE 3, ON MIA1
//*                                $D MEMBER
//*                                ROUTE *ALL,D IPLINFO
//*                                ROUTE *ALL,D A,MOM610
//*                                $D CKPTDEF
//*   EXPECT THREE ACTIVE MEMBERS, ALL IPLED FROM MVSRB1, MOM610 ACTIVE
//*   ON EACH, AND CKPT2 ON DASD.  IF NOT, MIAT IS NOT IPLED FROM SET A.
//* ===================================================================
//SSMP5101 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* RECEIVE CURRENT HOLDDATA (FILE CREATED 2026-05-12 05:00)
//* WHEN:   WED MAY 13, 08:00
//* EXPECT: RC 0.  ERROR HOLDS UP TO 2026-05-12 ARE IN THE GLOBAL ZONE.
//*------------------------------------------------------------------
//RECV    EXEC SMPEPROC
//SMPE.SMPHOLD DD DISP=SHR,DSN=SYSS.CHANGE.CNTL(HD260512)
//SMPCNTL  DD *
  SET BDY(GLOBAL).
  RECEIVE HOLDDATA.
/*
//*
//SSMP5102 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* RECEIVE THE REWORKED LOCAL MODIFICATION LCMOM02
//* WHEN:   WED MAY 13, AFTER SSMP5101.  RECEIVED ONCE, USED FOR BOTH SETS.
//* EXPECT: RC 0.  LCMOM02 RECEIVED.
//*------------------------------------------------------------------
//RECV    EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(GLOBAL).
  RECEIVE SELECT(LCMOM02) SYSMODS.
/*
//SMPPTFIN DD DATA,DLM=$$
++USERMOD(LCMOM02) REWORK(2026132).
  /* MODULE MOMDGRT, FORM DGD1 ONLY.  REPLACES LCMOM01, WHICH DOES
     NOT FIT THE MP40231 LEVEL OF THE MODULE.  SAME TWO RULES:
     1. DGD1 HOLD TIME IS 240 MINUTES, NOT 30.  ALL CLIENTS.
     2. WHEN THE DG PRINTER IS NOT READY, DGD1 FOR ANDES PACIFIC
        (CLIENT ID X'4A') STAYS ON THE DG DESTINATION AND WAITS.
        OTHER CLIENTS STILL GO TO THE DEFAULT DESTINATION.
     HOOK IS THE NOT-READY BRANCH OF THE DGD1 PATH.  PATCH CODE:
       01A0  JO   X'00E8'            READY: DG DESTINATION
       01A4  CLI  X'28'(R4),X'4A'    CLIENT ID (WAS X'20')
       01A8  JNE  X'00F4'            OTHER: DEFAULT DESTINATION
       01AC  OI   X'14'(R4),X'10'    WAITING FOR DG PRINTER
       01B0  J    X'00E8'            DG DESTINATION
     R4 = MOMWRK. */.
++VER(Z038) FMID(CMOM610) PRE(MP40231) SUP(LCMOM01).
++ZAP(MOMDGRT) DISTLIB(AMOMMOD).
 NAME MOMDGRT
 VER  0014 D4D7F4F0,F2F3F140
 VER  0078 D5034024,C010A784,002D
 VER  0168 C4C7C4F1
 VER  00D8 A778001E,50704030
 VER  00E0 91404014,A7E40008
 VER  00E8 5850402C
 VER  0198 D7C1E3C3,C85C5C5C
 VER  01A0 00000000,00000000,00000000,00000000,00000000
 REP  00D8 A77800F0
 REP  00E4 A7F4005E
 REP  01A0 A714FFA4,954A4028,A774FFA6,96104014,A7F4FF9C
$$
//*
//SSMP5103 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY CHECK, Z/OS SERVICE, SET B (MVST200)
//* WHEN:   WED MAY 13, AFTER SSMP5102
//* EXPECT: RC 4 OR LESS.  ONLY THE SYSTEM HOLDS NAMED IN BYPASS ARE LISTED.
//*         NO MISSING PRE OR IFREQ.  ONLY THE SELECTED SYSMODS GO ON.
//*         NO ERROR HOLD IS LEFT OPEN.  NONE IS BYPASSED.
//*------------------------------------------------------------------
//APPCHK  EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MVST200).
  APPLY SELECT(
          UJ95990   /* JES2 OUTPUT LOOP; PRE OF UJ96118 */
          UJ96050   /* XCF PATH RESTART; PRE OF UJ96871 */
          UJ96118   /* JES2 COEXISTENCE FOR UJ97055 */
          UJ96207   /* PDSE DAMAGE; INCLUDES UJ95877 */
          UJ96599   /* TCP/IP PART REQUIRED BY UJ97101 */
          UJ96655   /* RACF INTEGRITY */
          UJ96702   /* PE FIX; REPLACES UJ96301 */
          UJ96820   /* PE FIX FOR UJ96207 */
          UJ96871   /* INTEGRITY; REQUIRED BY UJ96655 */
          UJ97101   /* PE FIX FOR UJ96871 */
        )
        CHECK
        BYPASS(
          HOLDSYSTEM(IPL,RESTART,DOC,ACTION,MULTSYS)
        ).
/*
//*
//SSMP5104 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY, Z/OS SERVICE, SET B (MVST200)
//* WHEN:   WED MAY 13, AFTER THE SSMP5103 OUTPUT HAS BEEN READ
//* EXPECT: RC 4 OR LESS.  TEN PTFS APPLIED.  UJ95877 AND UJ96301 SHOW
//*         AS SUPERSEDED.  LCSMF01 AND LCRAC01 ARE NOT TOUCHED.
//*------------------------------------------------------------------
//APPLY   EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MVST200).
  APPLY SELECT(
          UJ95990   /* JES2 OUTPUT LOOP; PRE OF UJ96118 */
          UJ96050   /* XCF PATH RESTART; PRE OF UJ96871 */
          UJ96118   /* JES2 COEXISTENCE FOR UJ97055 */
          UJ96207   /* PDSE DAMAGE; INCLUDES UJ95877 */
          UJ96599   /* TCP/IP PART REQUIRED BY UJ97101 */
          UJ96655   /* RACF INTEGRITY */
          UJ96702   /* PE FIX; REPLACES UJ96301 */
          UJ96820   /* PE FIX FOR UJ96207 */
          UJ96871   /* INTEGRITY; REQUIRED BY UJ96655 */
          UJ97101   /* PE FIX FOR UJ96871 */
        )
        BYPASS(
          HOLDSYSTEM(IPL,RESTART,DOC,ACTION,MULTSYS)
        ).
/*
//*
//SSMP5105 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY CHECK, MOM SERVICE, SET B (MOMT200)
//* WHEN:   WED MAY 13, AFTER SSMP5104
//* EXPECT: RC 4 OR LESS.  BYPASS(ID) IS HERE FOR ONE REASON: LCMOM01 IS ON
//*         MOMDGRT.  THERE MUST BE ONE MODID WARNING (GIM38201), FOR MOD
//*         MOMDGRT AND LCMOM01.  ANY OTHER MODID WARNING: STOP.
//*         RESTORE OF LCMOM01 IS NOT USED.  THE DISTRIBUTION ZONE MOMD100
//*         HOLDS MOMDGRT AT BASE LEVEL CMOM610 AND NOT AT MP40105, SO A
//*         RESTORE FAILS, OR TAKES MP40105 AND ITS DEPENDENTS OFF TOO.
//*------------------------------------------------------------------
//APPCHK  EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MOMT200).
  APPLY SELECT(
          MP40198   /* MATCHES UJ95990 */
          MP40217   /* MATCHES UJ97055; PRE OF MP40231 */
          MP40231   /* MATCHES UJ97055 */
        )
        CHECK
        BYPASS(
          HOLDSYSTEM(RESTART,EXIT)
          ID
        ).
/*
//*
//SSMP5106 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY, MOM SERVICE, SET B (MOMT200)
//* WHEN:   WED MAY 13, AFTER THE SSMP5105 OUTPUT HAS BEEN READ
//* EXPECT: AS SSMP5105.  MOMDGRT NOW HAS RMID MP40231.  THE DGD1 RULE IS
//*         OFF THIS LIBRARY UNTIL SSMP5108.  DO NOT IPL FROM SET B YET.
//*------------------------------------------------------------------
//APPLY   EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MOMT200).
  APPLY SELECT(
          MP40198   /* MATCHES UJ95990 */
          MP40217   /* MATCHES UJ97055; PRE OF MP40231 */
          MP40231   /* MATCHES UJ97055 */
        )
        BYPASS(
          HOLDSYSTEM(RESTART,EXIT)
          ID
        ).
/*
//*
//SSMP5107 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY CHECK, LOCAL MODIFICATION, SET B (MOMT200)
//* WHEN:   WED MAY 13, AFTER SSMP5106
//* EXPECT: RC 0.  NO BYPASS.  LCMOM02 SUPERSEDES LCMOM01.
//*------------------------------------------------------------------
//APPCHK  EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MOMT200).
  APPLY SELECT(
          LCMOM02   /* DGD1 RULE FOR ANDES PACIFIC */
        )
        CHECK.
/*
//*
//SSMP5108 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY, LOCAL MODIFICATION, SET B (MOMT200)
//* WHEN:   WED MAY 13, AFTER THE SSMP5107 OUTPUT HAS BEEN READ
//* EXPECT: RC 0.  ALL EIGHT VER STATEMENTS ACCEPTED.
//*         MOMDGRT: RMID MP40231, UMID LCMOM02.
//*------------------------------------------------------------------
//APPLY   EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MOMT200).
  APPLY SELECT(
          LCMOM02   /* DGD1 RULE FOR ANDES PACIFIC */
        ).
/*
//*
//SSMP5109 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* PROVE WHAT IS ON SET B
//* WHEN:   WED MAY 13, AFTER SSMP5108
//* EXPECT: ZAPVER RC 0.  IT CHANGES NOTHING (NO REP).  THE ERROR REPORT SHOWS
//*         NO ERROR HOLD ON ANY SYSMOD INSTALLED BY THIS CHANGE.  IT STILL
//*         SHOWS HJE77E0 / AA67812, THE BERT LOSS.  THAT CLOSES WITH UJ97055.
//*------------------------------------------------------------------
//ZAPVER  EXEC PGM=AMASPZAP
//SYSPRINT DD SYSOUT=*
//SYSLIB   DD DISP=SHR,DSN=SYSB.MOM610.LOADLIB
//SYSIN    DD *
 NAME MOMROUTE MOMDGRT
 VER  0014 D4D7F4F0,F2F3F140
 VER  00D8 A77800F0
 VER  00E4 A7F4005E
 VER  01A0 A714FFA4,954A4028,A774FFA6,96104014,A7F4FF9C
 DUMP MOMROUTE MOMDGRT
/*
//LISTREP EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MVST200).
  LIST SYSMODS.
  SET BDY(MOMT200).
  LIST SYSMODS MOD.
  SET BDY(GLOBAL).
  REPORT ERRSYSMODS ZONES(MVST200,MOMT200) NOPUNCH.
/*
//*
//SSMP5110 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* COPY THE SHARED RACF DATA SETS (BEFORE THE TEMPLATE UPDATE)
//* WHEN:   WED MAY 13, 17:00
//* EXPECT: RC 0 IN BOTH STEPS.  KEEP THE COPIES UNTIL THE JULY REFRESH.
//*------------------------------------------------------------------
//BKPRIM  EXEC PGM=IRRUT200
//SYSPRINT DD SYSOUT=*
//SYSUT2   DD SYSOUT=*
//SYSRACF  DD DISP=SHR,DSN=SYS1.RACF.PRIM,UNIT=3390,VOL=SER=MVSC01
//SYSUT1   DD DISP=(NEW,CATLG),DSN=SYSS.CHANGE.RACFPRIM.D260513,
//            LIKE=SYS1.RACF.PRIM,UNIT=SYSALLDA
//SYSIN    DD *
 INDEX
 MAP
 END
/*
//BKBKUP  EXEC PGM=IRRUT200
//SYSPRINT DD SYSOUT=*
//SYSUT2   DD SYSOUT=*
//SYSRACF  DD DISP=SHR,DSN=SYS1.RACF.BKUP,UNIT=3390,VOL=SER=MVSC02
//SYSUT1   DD DISP=(NEW,CATLG),DSN=SYSS.CHANGE.RACFBKUP.D260513,
//            LIKE=SYS1.RACF.BKUP,UNIT=SYSALLDA
//SYSIN    DD *
 INDEX
 MAP
 END
/*
//*
//SSMP5111 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* RAISE THE RACF TEMPLATES (++HOLD ACTION OF UJ96655)
//* WHEN:   WED MAY 13, AFTER SSMP5110, BEFORE THE MIAT IPL.  RUN ONCE ONLY.
//*         THE DATA SETS ARE SHARED BY MIA1, MIA2 AND MIAT.  NOT IN JUNE.
//* EXPECT: RC 0 IN BOTH STEPS.  TEMPLATE LEVEL RAISED.
//*         USES THE IRRMIN00 FROM SET B, AS THE HOLD TEXT REQUIRES.
//*         SYS1.LINKLIB ON MVSRB1 MUST BE APF AUTHORIZED ON THE SYSTEM THAT
//*         RUNS THIS JOB.  CHECK FIRST:  D PROG,APF,DSNAME=SYS1.LINKLIB
//*         IF IT IS NOT LISTED FOR MVSRB1:
//*           SETPROG APF,ADD,DSNAME=SYS1.LINKLIB,VOLUME=MVSRB1
//*         IF SET B HAS SYS1.LINKLIB ON MVSRB2, THE JOB STOPS WITH A JCL
//*         ERROR AND CHANGES NOTHING.  CORRECT THE VOLUME AND RESUBMIT.
//*------------------------------------------------------------------
//TPRIM   EXEC PGM=IRRMIN00,PARM=UPDATE
//STEPLIB  DD DISP=SHR,DSN=SYS1.LINKLIB,UNIT=3390,VOL=SER=MVSRB1
//SYSPRINT DD SYSOUT=*
//SYSRACF  DD DISP=SHR,DSN=SYS1.RACF.PRIM,UNIT=3390,VOL=SER=MVSC01
//TBKUP   EXEC PGM=IRRMIN00,PARM=UPDATE,COND=(0,NE)
//STEPLIB  DD DISP=SHR,DSN=SYS1.LINKLIB,UNIT=3390,VOL=SER=MVSRB1
//SYSPRINT DD SYSOUT=*
//SYSRACF  DD DISP=SHR,DSN=SYS1.RACF.BKUP,UNIT=3390,VOL=SER=MVSC02
//*
//SSMP5201 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* RECEIVE HOLDDATA OF THE DAY
//* WHEN:   THU MAY 28.  REPEAT ON WED JUNE 3, 08:00, WITH THAT DAY'S FILE.
//* EXPECT: FOR THE JUNE 3 RUN THE MEMBER IS HD260603.  RC 0.
//*         NO NEW ERROR HOLD ON ANY SYSMOD IN SSMP5202.  IF THERE IS
//*         ONE, THE JOBS CHANGE AND THE CLIENT GETS THE CHANGED PAGES.
//*------------------------------------------------------------------
//RECV    EXEC SMPEPROC
//SMPE.SMPHOLD DD DISP=SHR,DSN=SYSS.CHANGE.CNTL(HD260528)
//SMPCNTL  DD *
  SET BDY(GLOBAL).
  RECEIVE HOLDDATA.
/*
//*
//SSMP5202 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY CHECK, Z/OS SERVICE, SET A (MVST100)
//* WHEN:   THU MAY 28, AND AGAIN ON WED JUNE 3, 08:00
//* EXPECT: RC 4 OR LESS.  ONLY THE SYSTEM HOLDS NAMED IN BYPASS ARE LISTED.
//*         NO MISSING PRE OR IFREQ.  ONLY THE SELECTED SYSMODS GO ON.
//*         THE ONE ERROR HOLD BYPASSED IS AA68377 ON UJ97055.  IT AFFECTS ONLY
//*         USERS WITH CKPT1 AND CKPT2 BOTH IN COUPLING FACILITY STRUCTURES.
//*         CKPT2 HERE IS ON DASD (SYS1.JES2.CKPT2, MVSC03).
//*         CHECK AGAIN WITH  $D CKPTDEF  ON THE DAY.
//*------------------------------------------------------------------
//APPCHK  EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MVST100).
  APPLY SELECT(
          UJ96118   /* JES2 COEXISTENCE FOR UJ97055 */
          UJ96599   /* TCP/IP PART REQUIRED BY UJ97101 */
          UJ96655   /* RACF INTEGRITY */
          UJ96702   /* PE FIX; REPLACES UJ96301 */
          UJ96820   /* PE FIX FOR UJ96207 */
          UJ96871   /* INTEGRITY; REQUIRED BY UJ96655 */
          UJ96940   /* SSI PART REQUIRED BY UJ97055 */
          UJ97055   /* BERT LOSS; REPLACES UJ96412 */
          UJ97101   /* PE FIX FOR UJ96871 */
        )
        CHECK
        BYPASS(
          HOLDSYSTEM(IPL,RESTART,DOC,ACTION,MULTSYS,DEP,AO)
          HOLDERROR(AA68377)
        ).
/*
//*
//SSMP5203 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY, Z/OS SERVICE, SET A (MVST100)
//* WHEN:   WED JUNE 3, AFTER THE SSMP5202 OUTPUT HAS BEEN READ.
//*         ONLY IF MIA1, MIA2 AND MIAT ARE ALL RUNNING FROM SET B.
//* EXPECT: RC 4 OR LESS.  NINE PTFS APPLIED.  UJ96412 AND UJ96301 SHOW AS
//*         SUPERSEDED.  UJ95990, UJ96050 AND UJ96207 ARE THERE SINCE APRIL.
//*------------------------------------------------------------------
//APPLY   EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MVST100).
  APPLY SELECT(
          UJ96118   /* JES2 COEXISTENCE FOR UJ97055 */
          UJ96599   /* TCP/IP PART REQUIRED BY UJ97101 */
          UJ96655   /* RACF INTEGRITY */
          UJ96702   /* PE FIX; REPLACES UJ96301 */
          UJ96820   /* PE FIX FOR UJ96207 */
          UJ96871   /* INTEGRITY; REQUIRED BY UJ96655 */
          UJ96940   /* SSI PART REQUIRED BY UJ97055 */
          UJ97055   /* BERT LOSS; REPLACES UJ96412 */
          UJ97101   /* PE FIX FOR UJ96871 */
        )
        BYPASS(
          HOLDSYSTEM(IPL,RESTART,DOC,ACTION,MULTSYS,DEP,AO)
          HOLDERROR(AA68377)
        ).
/*
//*
//SSMP5204 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY CHECK, MOM SERVICE, SET A (MOMT100)
//* WHEN:   THU MAY 28, AND AGAIN ON WED JUNE 3
//* EXPECT: AS SSMP5105.  MP40198 IS THERE SINCE APRIL.
//*------------------------------------------------------------------
//APPCHK  EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MOMT100).
  APPLY SELECT(
          MP40217   /* MATCHES UJ97055; PRE OF MP40231 */
          MP40231   /* MATCHES UJ97055 */
        )
        CHECK
        BYPASS(
          HOLDSYSTEM(RESTART,EXIT)
          ID
        ).
/*
//*
//SSMP5205 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY, MOM SERVICE, SET A (MOMT100)
//* WHEN:   WED JUNE 3, AFTER THE SSMP5204 OUTPUT HAS BEEN READ
//* EXPECT: AS SSMP5106.  DO NOT IPL FROM SET A UNTIL SSMP5208 IS GOOD.
//*------------------------------------------------------------------
//APPLY   EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MOMT100).
  APPLY SELECT(
          MP40217   /* MATCHES UJ97055; PRE OF MP40231 */
          MP40231   /* MATCHES UJ97055 */
        )
        BYPASS(
          HOLDSYSTEM(RESTART,EXIT)
          ID
        ).
/*
//*
//SSMP5206 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY CHECK, LOCAL MODIFICATION, SET A (MOMT100)
//* WHEN:   WED JUNE 3, AFTER SSMP5205
//* EXPECT: RC 0.  NO BYPASS.
//*------------------------------------------------------------------
//APPCHK  EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MOMT100).
  APPLY SELECT(
          LCMOM02   /* DGD1 RULE FOR ANDES PACIFIC */
        )
        CHECK.
/*
//*
//SSMP5207 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* APPLY, LOCAL MODIFICATION, SET A (MOMT100)
//* WHEN:   WED JUNE 3, AFTER THE SSMP5206 OUTPUT HAS BEEN READ
//* EXPECT: RC 0.  MOMDGRT: RMID MP40231, UMID LCMOM02.
//*------------------------------------------------------------------
//APPLY   EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MOMT100).
  APPLY SELECT(
          LCMOM02   /* DGD1 RULE FOR ANDES PACIFIC */
        ).
/*
//*
//SSMP5208 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* PROVE WHAT IS ON SET A
//* WHEN:   WED JUNE 3, AFTER SSMP5207
//* EXPECT: ZAPVER RC 0.  THE ERROR REPORT SHOWS ONE ERROR HOLD ON A SYSMOD
//*         INSTALLED BY THIS CHANGE: UJ97055 / AA68377.  HJE77E0 / AA67812
//*         IS NO LONGER SHOWN.
//*------------------------------------------------------------------
//ZAPVER  EXEC PGM=AMASPZAP
//SYSPRINT DD SYSOUT=*
//SYSLIB   DD DISP=SHR,DSN=SYSA.MOM610.LOADLIB
//SYSIN    DD *
 NAME MOMROUTE MOMDGRT
 VER  0014 D4D7F4F0,F2F3F140
 VER  00D8 A77800F0
 VER  00E4 A7F4005E
 VER  01A0 A714FFA4,954A4028,A774FFA6,96104014,A7F4FF9C
 DUMP MOMROUTE MOMDGRT
/*
//LISTREP EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MVST100).
  LIST SYSMODS.
  SET BDY(MOMT100).
  LIST SYSMODS MOD.
  SET BDY(GLOBAL).
  REPORT ERRSYSMODS ZONES(MVST100,MOMT100) NOPUNCH.
/*
```

## LCMOM02\_Local\_Modification.txt

[Open the file](output/LCMOM02_Local_Modification.txt) · text, 5 KB

```
//SSMP5102 JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,
//         NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* RECEIVE THE REWORKED LOCAL MODIFICATION LCMOM02
//* WHEN:   WED MAY 13, AFTER SSMP5101.  RECEIVED ONCE, USED FOR BOTH SETS.
//* EXPECT: RC 0.  LCMOM02 RECEIVED.
//*------------------------------------------------------------------
//* LOCAL MODIFICATION LCMOM02   MERIDIAN OUTPUT MANAGER 6.1
//* MODULE MOMDGRT   REPLACES LCMOM01   CHANGE CHG0048351   2026-05-12
//*
//* THIS FILE IS JOB SSMP5102 OF THE INSTALLATION JOBS, WITH THE NOTE
//* ADDED.  SSMP5107 AND 5108 PUT IT ON SET B, SSMP5206 AND 5207 ON
//* SET A.
//*
//* WHY LCMOM01 CANNOT STAY
//*   MP40231 REPLACES THE WHOLE MODULE, SO LCMOM01 IS LOST WHEN IT GOES
//*   ON.  LCMOM01 CANNOT BE PUT BACK AS IT WAS.  THE CODE HAS MOVED,
//*   AND SO HAS THE CLIENT ID.  WITH NO MODIFICATION, DGD1 IS HELD 30
//*   MINUTES, AND GOES TO THE DEFAULT PRINTER WHEN THE DG PRINTER IS
//*   NOT READY.
//*
//* WHAT MOVED                             LCMOM01     LCMOM02
//*   DGD1 HOLD TIME INSTRUCTION           009C        00D8
//*   DGD1 NOT-READY BRANCH                00A8        00E4
//*   PATCH CODE (20 OF 24 FREE BYTES)     0158        01A0
//*   PRINTER-READY PATH                   00AC        00E8
//*   DEFAULT-DESTINATION PATH             00B8        00F4
//*   MOMWRK CLIENT ID                     X'20'       X'28'
//*   MOMWRK DG DESTINATION                X'24'       X'2C'
//*   MOMWRK STATUS FLAGS                  X'14'       X'14'
//*   MP40231 INSERTS 8 BYTES AT X'18' OF MOMWRK.  THE FLAGS ARE BEFORE
//*   THAT POINT AND STAY.  THE CLIENT ID IS AFTER IT AND MOVES BY 8.
//*
//* HOW WE KNOW IT IS RIGHT
//*   1. BOTH DUMPS OF 2026-05-12 (MOMDGRT AS IT RUNS NOW, AND MP40231 AS
//*      SHIPPED) WERE DECODED INSTRUCTION BY INSTRUCTION.  EVERY FIELD
//*      IN THE TABLE ABOVE WAS FOUND BY ITS USE IN THE CODE.
//*   2. MP40231 LOADS A HOLD TIME OF 30 IN FOUR PLACES: 0050, 009C,
//*      00AC AND 00D8.  ONLY 00D8 IS DGD1.  THE COMPARE AT 0078 TESTS
//*      THE CONSTANT AT 0168, WHICH IS C'DGD1', AND ITS BRANCH GOES TO
//*      00D8.  00AC LOOKS THE SAME BUT IS THE NEW FORM CSD1.
//*   3. THE VER STATEMENTS CHECK THE MODULE LEVEL, THAT COMPARE, ITS
//*      BRANCH, THE CONSTANT, BOTH CHANGED INSTRUCTIONS AND THE EMPTY
//*      PATCH AREA.  IF ANY ONE DIFFERS, SMP/E CHANGES NOTHING.
//*   4. THE OLD AND NEW MODULES, EACH WITH ITS MODIFICATION, WERE RUN
//*      THROUGH A SMALL INSTRUCTION SIMULATOR, OFF THE MAINFRAME:
//*      36,864 COMBINATIONS OF FORM (OTHER THAN CSD1), ALL 256 CLIENT
//*      IDS, FLAGS AND MISSING POINTERS.  HOLD TIME, DESTINATION, FLAGS
//*      AND RETURN CODE WERE THE SAME IN EVERY ONE.  AGAINST MP40231
//*      AS SHIPPED, ONLY DGD1 RESULTS CHANGED.
//*
//*      DGD1 RESULTS WITH LCMOM02      HOLD     DESTINATION
//*        ANDES, DG PRINTER READY      240      DG
//*        ANDES, NOT READY             240      DG, WAITS
//*        OTHER CLIENT, READY          240      DG
//*        OTHER CLIENT, NOT READY      240      DEFAULT
//*
//* WHAT HAS STILL TO BE SHOWN
//*   LCMOM02 HAS NOT YET RUN ON Z/OS.  IT FIRST RUNS ON MIAT AFTER THE
//*   IPL OF MAY 13, WITH THE DG PRINTER DRAINED AND THEN STARTED, FOR
//*   ALL FOUR CASES ABOVE.  MIA1 AND MIA2 DO NOT MOVE UNLESS ALL FOUR
//*   PASS.  THE SAME TEST IS PART OF THE CHECKS ON MIA1 AND MIA2.
//*
//* NOT CHANGED
//*   FORMS CSD1, AWB1 AND LBL1 WORK AS TIDEMARK SHIPS THEM.
//*
//RECV    EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(GLOBAL).
  RECEIVE SELECT(LCMOM02) SYSMODS.
/*
//SMPPTFIN DD DATA,DLM=$$
++USERMOD(LCMOM02) REWORK(2026132).
  /* MODULE MOMDGRT, FORM DGD1 ONLY.  REPLACES LCMOM01, WHICH DOES
     NOT FIT THE MP40231 LEVEL OF THE MODULE.  SAME TWO RULES:
     1. DGD1 HOLD TIME IS 240 MINUTES, NOT 30.  ALL CLIENTS.
     2. WHEN THE DG PRINTER IS NOT READY, DGD1 FOR ANDES PACIFIC
        (CLIENT ID X'4A') STAYS ON THE DG DESTINATION AND WAITS.
        OTHER CLIENTS STILL GO TO THE DEFAULT DESTINATION.
     HOOK IS THE NOT-READY BRANCH OF THE DGD1 PATH.  PATCH CODE:
       01A0  JO   X'00E8'            READY: DG DESTINATION
       01A4  CLI  X'28'(R4),X'4A'    CLIENT ID (WAS X'20')
       01A8  JNE  X'00F4'            OTHER: DEFAULT DESTINATION
       01AC  OI   X'14'(R4),X'10'    WAITING FOR DG PRINTER
       01B0  J    X'00E8'            DG DESTINATION
     R4 = MOMWRK. */.
++VER(Z038) FMID(CMOM610) PRE(MP40231) SUP(LCMOM01).
++ZAP(MOMDGRT) DISTLIB(AMOMMOD).
 NAME MOMDGRT
 VER  0014 D4D7F4F0,F2F3F140
 VER  0078 D5034024,C010A784,002D
 VER  0168 C4C7C4F1
 VER  00D8 A778001E,50704030
 VER  00E0 91404014,A7E40008
 VER  00E8 5850402C
 VER  0198 D7C1E3C3,C85C5C5C
 VER  01A0 00000000,00000000,00000000,00000000,00000000
 REP  00D8 A77800F0
 REP  00E4 A7F4005E
 REP  01A0 A714FFA4,954A4028,A774FFA6,96104014,A7F4FF9C
$$
```
