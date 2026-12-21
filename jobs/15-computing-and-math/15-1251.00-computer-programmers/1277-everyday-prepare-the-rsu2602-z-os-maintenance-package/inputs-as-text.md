# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BGF\_zOS\_config.xlsx

[Open the file](inputs/BGF_zOS_config.xlsx) · Excel workbook, 13 KB

**Sheet: LPARs**

| Balsam Gap Freight Lines - z/OS configuration, as of 03/02/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| LPAR | Sysplex | Use | z/OS | JES2 member | Active set today | Next IPL | Notes |
| SYST | TESTPLEX (monoplex) | Test and systems programming | V2R5 | SYST | Set 1 (TZNRB1 / ZBRES1) | Sun 03/22/2026 06:00 | First LPAR on every maintenance cycle |
| SYSB | BGFPLEX | Production: Db2 member DB2B, batch, TN3270 | V2R5 | SYSB in BGFMAS | Set 1 (TZNRB1 / ZBRES1) | Sun 04/12/2026 02:00 | First production LPAR. SYSA stays up. |
| SYSA | BGFPLEX | Production: CICS, Db2 member DB2A, MQ | V2R5 | SYSA in BGFMAS | Set 1 (TZNRB1 / ZBRES1) | Sun 04/12/2026 04:00 | IPLed after SYSB is back and checked. Both at the same level by about 05:00. |

**Sheet: Hardware**

| Processor and microcode |   |
|---|---|
| Item | Value |
| Processor | IBM z15 Model T02 (8562), serial ends 4C218 |
| Driver level | D41C |
| Bundle installed and active | S83 (activated 10/19/2025) |
| Next customer engineer visit | Sun 04/19/2026, planned bundle S99 |
| DASD | DS8910F, 3390 volumes |
| Tape | TS7770 virtual tape, unit name VTS1 |
| OSA | OSA1A and OSA1B, both on every LPAR |
| zHyperLink | Not configured |

**Sheet: Software in use**

| Components and features |   |   |   |
|---|---|---|---|
| Component | FMID | In use | How we use it |
| BCP | HBB77D0 | Yes | Parallel Sysplex BGFPLEX with two members. XCF optional functions at IBM defaults. |
| JES2 | HJE77D0 | Yes | Two-member MAS. Exits 5 and 6 (BGFX05, BGFX06 in load module BGFEXT). Source SYSP.JES2.EXITSRC. Assemble and link with SYSP.JCL(JESXASM), which takes the set volume as a parameter and writes SYSP.JES2.EXITLIB.&amp;SYSR1. Exits are not under SMP/E. |
| JES2 spool migration | HJE77D0 | Sometimes | Storage runs \$MSPL when a spool volume is replaced. ZBSPL3 is due to move in April. |
| DFSMSdfp | HDZ2250 | Yes | SMS, PDSE, VSAM. VSAM RLS not used. |
| DFSMSdss | HDZ2250 | Yes | Volume and data set backup |
| DFSMShsm | HDZ2250 | Yes | One host on each LPAR, started at IPL. Migration, backup, RECYCLE. ABARS not used. |
| OAM | HDZ2250 | Tape only | Started for the TS7770 library. No object storage, no OAM Db2 tables. |
| RACF | HRF77D0 | Yes | See the Security tab |
| z/OS UNIX | HOT77D0 | Yes | Shared file system in BGFPLEX |
| Language Environment | HLE77D0 | Yes | Defaults in CEEPRM00 |
| TCP/IP | HIP6250 | Yes | One stack per LPAR, job name TCPIP. AT-TLS for TN3270 and FTP through PAGENT. |
| IP security: IKED, NSSD | HIP6250 | No | VPN is done on the network firewalls |
| IP CICS Sockets | HIP6250 | Yes | Listener CSKL in the driver-handheld regions on SYSA |
| VTAM | HVT6250 | Yes | APPN end node, TN3270 applications |
| SDSF | HQX77D0 | Yes | Secured through the SDSF class |
| RMF | HRM77D0 | Yes | Monitor I, and Monitor III with VSAM recording. Data sets SYSP.RMF.&amp;SYSNAME..MON3.DS1, .DS2 and .DS3 on each LPAR. Operations starts Monitor III by hand after an IPL with F RMF,START III. Old Monitor III data is not kept. |
| RMF Data Portal | HRM77D0 | No | Installed, not started |
| System SSL | HCPT450 | Yes | Used by AT-TLS, FTP, CICS and MQ. TLS 1.2 and 1.3. |
| ICSF | HCR77D2 | Yes | One address space per LPAR, shared CKDS and PKDS in BGFPLEX |
| MVS Message Service (MMS) | HBB77D0 | No | English messages only |
| NetView for z/OS 6.4 | (not in TZNRBn) | Yes | Automation table BGFAUT01 on each LPAR. No other product acts on messages. |

**Sheet: Related products**

| Products outside the z/OS zones |   |   |   |   |
|---|---|---|---|---|
| Product | Release | Where | Service of interest | Installed |
| CICS Transaction Server | V6R1 | SYSA, SYST | UO02714, UO03122 | 2025-08-17 |
| CICS Transaction Server | V6R1 | SYSA, SYST | UO03877, UO03901 | 2025-11-16 |
| Db2 for z/OS | V13 | SYSA, SYSB, SYST | Function level V13R1M504 | 2025-09-21 |
| IBM MQ | V9.3 LTS | SYSA, SYST | CSU 9.3.0.26 | 2025-10-05 |
| NetView for z/OS | V6R4 | All | UO02190 | 2025-06-08 |
| Enterprise COBOL | V6R4 | All | UO03540 | 2025-11-16 |

**Sheet: Security**

| RACF facts for systems maintenance |   |
|---|---|
| Item | Value |
| RACF databases | Two. One is shared by SYSA and SYSB, the other is for SYST only. Every definition is made in both. |
| Profile owner for system resources | SYSSEC |
| SDSF class | Active, RACLISTed, generics allowed |
| SDSF profiles, ISFCMD | ISFCMD.ODSP.\*\* UACC(NONE), READ for SYSPROG and OPER<br>ISFCMD.DSP.\*\* UACC(NONE), READ for TSOUSER<br>ISFCMD.FILTER.\*\* UACC(READ) |
| CSFSERV class | Active, RACLISTed. Discrete profiles only. |
| CSFSERV profiles | CSFDSG, CSFDSV, CSFIQA, CSFIQF, CSFPKE, CSFPKD, CSFRNG, CSF1DVK, CSF1GAV, CSF1GKP, CSF1PKS, CSF1PKV, CSF1SKD, CSF1SKE, CSF1TRC, CSF1TRD, CSF1TRL |
| User IDs that run System SSL | All are connected to group TLSSTC: TCPIP, FTPD, TN3270, PAGENT, CICSPTS, CICSPDH, MQPACHIN, DB2PDIST. TLSSTC has READ on every CSFSERV profile above. |

**Sheet: Members**

| Home libraries of configuration members |   |   |   |
|---|---|---|---|
| Member | Home library | What it is | Owner |
| IEASYS00 | SYSP.&amp;SYSNAME..PARMLIB | System parameters | Bradley |
| SMFPRM00 | SYSP.&amp;SYSNAME..PARMLIB | SMF | Bradley |
| BPXPRM00 | SYSP.&amp;SYSNAME..PARMLIB | z/OS UNIX | Bradley |
| CEEPRM00 | SYSP.&amp;SYSNAME..PARMLIB | Language Environment | Bradley |
| JES2PARM | SYSP.&amp;SYSNAME..PARMLIB | JES2 | Bradley |
| ARCCMD00 | SYSP.&amp;SYSNAME..PARMLIB | DFSMShsm | James |
| PROFTCP | SYSP.&amp;SYSNAME..TCPPARMS | TCP/IP profile | Nichols |
| BGFAUT01 | SYSP.&amp;SYSNAME..DSIPARM | NetView automation table | Valdez |
| Each LPAR has its own copy of these libraries. The members are the same on all three LPARs and use symbols where the values differ. |   |   |   |

**Sheet: People**

| Who looks after what |   |   |
|---|---|---|
| Name | Role | Owns |
| Carol Reynolds | Manager, Mainframe Systems | Approvals, any bypass of an error hold |
| Wei Bradley | Senior Systems Programmer | z/OS base, JES2, z/OS UNIX, LE, SDSF, RMF, ICSF, SMP/E |
| Zachary Payne | Systems Programmer | Set cloning, backups, RECEIVE, HOLDDATA |
| Grace James | Storage Administrator | DFSMS, DFSMShsm, spool volumes |
| Luis Nichols | Network Systems Programmer | TCP/IP, VTAM, OSA |
| Olivia Li | Security Administrator | RACF |
| Tyrone Valdez | Operations Lead | IPLs, start and stop of tasks, NetView automation |
| Melissa King | CICS and Db2 Systems Programmer | CICS, Db2, MQ |
| Carolyn Robinson | Change Coordinator | Change records, approval board |

## MS-014\_maintenance\_standard.docx

[Open the file](inputs/MS-014_maintenance_standard.docx) · Word document, 39 KB

Balsam Gap Freight Lines, Mainframe Systems. MS-014, version 3.2, effective 10/01/2025. Owner: Carol Reynolds.

#### 1. Sets, zones and volumes

We keep two copies of the z/OS system software and alternate between them. The active set is cloned to the inactive set before each cycle, zone included. Maintenance is applied only to the inactive set. It becomes active when the LPAR is IPLed from it.

|                                  | **Set 1**                 | **Set 2**                 |
|----------------------------------|---------------------------|---------------------------|
| System residence volume (&SYSR1) | ZBRES1                    | ZBRES2                    |
| Target zone                      | TZNRB1                    | TZNRB2                    |
| Target zone CSI                  | SMPE.ZOS25.TZNRB1.CSI     | SMPE.ZOS25.TZNRB2.CSI     |
| SMPSCDS                          | SMPE.ZOS25.TZNRB1.SMPSCDS | SMPE.ZOS25.TZNRB2.SMPSCDS |

Both sets share the global zone (SMPE.ZOS25.GLOBAL.CSI), the distribution zone DZNB25 (SMPE.ZOS25.DZNB25.CSI) and the distribution volume ZBDLB1.

#### 2. Cycle

A cycle is run each quarter and is named for the newest RSU in it. It takes every RSU since the last cycle plus SOURCEID HIPER. Service is frozen when the first APPLY CHECK has run: nothing more is received or ordered until the next cycle. ACCEPT is a separate change, run 60 days after production has been IPLed, and is not part of the cycle package.

#### 3. Jobs

All jobs for a cycle are in one file, in the order in which they are run. Job names are the cycle name plus one letter.

| **Job**  | **Purpose**                                                                         | **When**                                     |
|----------|-------------------------------------------------------------------------------------|----------------------------------------------|
| RSUnnnnB | Back up the target zone, distribution zone, SMPSCDS and the system residence volume | Always, first                                |
| RSUnnnnD | Allocate new libraries and add DDDEF entries                                        | Only if a PTF to be applied has a DDDEF hold |
| RSUnnnnC | APPLY CHECK with the final operands                                                 | Always                                       |
| RSUnnnnA | APPLY with the same operands as the check, TYPRUN=HOLD                              | Always, last                                 |

In job D:

- A new target library is allocated on the volume of the set being maintained with DISP=(NEW,KEEP), so that JCL does not catalog it. It is then cataloged with IDCAMS DEFINE NONVSAM with DEVICETYPES(0000) and VOLUMES(\*\*\*\*\*\*), so that one catalog entry serves both sets.

- A new distribution library is allocated on ZBDLB1 and cataloged in the normal way.

- DDDEF entries give the data set name, UNIT(3390), the real volume serial and SHR. They go into every zone the hold text names.

#### 4. Selection, bypass and exclusion

- System holds are bypassed by reason ID. List only the reason IDs that are on PTFs that will be applied. A bare BYPASS(HOLDSYSTEM) is not allowed.

- Error holds are not bypassed. BYPASS(HOLDERROR) and BYPASS(HOLDCLASS) need written approval from the manager. An error hold is dealt with by applying the fixing PTF in the same APPLY, with GROUPEXTEND, or by excluding the PTF.

- A PTF is also excluded if a system hold asks for something that will not be in place by the first IPL of the cycle.

- Every PTF that cannot go on is named in EXCLUDE, including those that fail only because they need another excluded PTF. The APPLY CHECK must end with return code 4 or lower.

- Each PTF in EXCLUDE has a comment that says why.

#### 5. Hold worksheet

The worksheet is an Excel workbook with the tabs Summary, Holds and Excluded, laid out as in the last cycle. Holds has one row for each system hold on each PTF that will be applied, in PTF order. Holds on excluded PTFs are not listed there. Excluded has one row for each excluded PTF and names the PTF that is the root cause.

Applies is Y if somebody has to do something or hold something back, even if it is only the scheduled IPL or the backup. It is N if there is nothing to do here, and the next column says why, with the setting or fact it rests on. Actions are written so that the owner can carry them out without reading the hold text. Commands are given in full.

| **When**   | **Meaning**                                                   |
|------------|---------------------------------------------------------------|
| PRE-APPLY  | Before job RSUnnnnC is run                                    |
| POST-APPLY | On the inactive set, after the APPLY and before its first IPL |
| PRE-IPL    | Before the IPL of each LPAR onto the new set                  |
| AT-IPL     | Done by the IPL itself                                        |
| POST-IPL   | On each LPAR, after its IPL                                   |
| ALL-UP     | Not until SYSA and SYSB are both on the new set               |
| NONE       | Nothing to do                                                 |

#### 6. Configuration members

- Every member that a hold makes us change is delivered complete, ready to be copied. Members that do not change are not delivered.

- All changed members go in one text file in IEBUPDTE form, each with its own ./ ADD NAME= statement and ./ ENDUP at the end.

- Mark each change with the change number, date and initials, in the comment style of the member. Old statements are removed, not left in as comments.

- If a PTF changes a default, code the old value. New behavior is brought in later under its own change.

- Members are staged in SYSP.CHANGE.PEND. Operations copies them to the home library of an LPAR just before that LPAR is IPLed, so each LPAR gets the new member and the new code together.

#### 7. IPL

SYST is IPLed first and runs for at least two weeks. SYSB and SYSA are then IPLed one after the other in the same window. Every LPAR is IPLed with CLPA. We do not use dynamic activation for preventive maintenance.

#### 8. File names

RSUnnnn.jcl, RSUnnnn_holds.xlsx and RSUnnnn_members.txt, attached to the change record.

## RSU2511.jcl

[Open the file](inputs/RSU2511.jcl) · JCL file, 3 KB

```
//RSU2511B JOB (SYSP,0100),'RSU2511 BACKUP',CLASS=S,MSGCLASS=H,
//         NOTIFY=&SYSUID,REGION=0M
//*--------------------------------------------------------------------*
//* RSU2511  JOB 1 OF 3  BACK UP SET 1 BEFORE APPLY       CHG0048102   *
//* TARGET ZONE TZNRB1, DISTRIBUTION ZONE, SMPSCDS, VOLUME ZBRES1      *
//* EXPECT RC=0                                                        *
//*--------------------------------------------------------------------*
//DUMPCSI  EXEC PGM=ADRDSSU
//SYSPRINT DD SYSOUT=*
//OUT      DD DSN=SMPE.BKUP.RSU2511.TZNRB1,DISP=(NEW,CATLG,DELETE),
//         UNIT=VTS1,LABEL=(1,SL),RETPD=180
//SYSIN    DD *
  DUMP DATASET(INCLUDE(SMPE.ZOS25.TZNRB1.CSI -
                       SMPE.ZOS25.DZNB25.CSI -
                       SMPE.ZOS25.TZNRB1.SMPSCDS)) -
       OUTDDNAME(OUT) SPHERE SHARE TOL(ENQF) OPTIMIZE(4)
/*
//DUMPRES  EXEC PGM=ADRDSSU,COND=(0,NE)
//SYSPRINT DD SYSOUT=*
//DASD     DD UNIT=3390,VOL=SER=ZBRES1,DISP=SHR
//OUT      DD DSN=SMPE.BKUP.RSU2511.ZBRES1,DISP=(NEW,CATLG,DELETE),
//         UNIT=VTS1,LABEL=(1,SL),RETPD=180
//SYSIN    DD *
  DUMP FULL INDDNAME(DASD) OUTDDNAME(OUT) -
       ALLDATA(*) ALLEXCP OPTIMIZE(4)
/*
//RSU2511C JOB (SYSP,0100),'RSU2511 APPLY CHK',CLASS=S,MSGCLASS=H,
//         NOTIFY=&SYSUID,REGION=0M
//*--------------------------------------------------------------------*
//* RSU2511  JOB 2 OF 3  APPLY CHECK TO TZNRB1            CHG0048102   *
//* EXPECT RC=4 OR LOWER. DO NOT RUN JOB 3 IF HIGHER.                  *
//*--------------------------------------------------------------------*
//APPCHK   EXEC PGM=GIMSMP,PARM='PROCESS=WAIT'
//SMPCSI   DD DISP=SHR,DSN=SMPE.ZOS25.GLOBAL.CSI
//SMPCNTL  DD *
  SET BOUNDARY(TZNRB1).
  APPLY CHECK
    PTFS
    SOURCEID(RSU2509,RSU2510,RSU2511,HIPER)
    GROUPEXTEND
    EXCLUDE(
      UJ96871      /* PE AA67618, FIX UJ96990 NOT RECEIVED           */
    )
    BYPASS(HOLDSYSTEM(
      ACTION,DOC,ENH,IPL,MSGSKEL,RESTART
    ))
    RETRY(YES)
  .
/*
//RSU2511A JOB (SYSP,0100),'RSU2511 APPLY',CLASS=S,MSGCLASS=H,
//         NOTIFY=&SYSUID,REGION=0M,TYPRUN=HOLD
//*--------------------------------------------------------------------*
//* RSU2511  JOB 3 OF 3  APPLY TO TZNRB1                  CHG0048102   *
//* SAME OPERANDS AS JOB 2. RELEASE ONLY AFTER JOB 2 IS REVIEWED.      *
//* EXPECT RC=4 OR LOWER.                                              *
//*--------------------------------------------------------------------*
//APPLY    EXEC PGM=GIMSMP,PARM='PROCESS=WAIT'
//SMPCSI   DD DISP=SHR,DSN=SMPE.ZOS25.GLOBAL.CSI
//SMPCNTL  DD *
  SET BOUNDARY(TZNRB1).
  APPLY
    PTFS
    SOURCEID(RSU2509,RSU2510,RSU2511,HIPER)
    GROUPEXTEND
    EXCLUDE(
      UJ96871      /* PE AA67618, FIX UJ96990 NOT RECEIVED           */
    )
    BYPASS(HOLDSYSTEM(
      ACTION,DOC,ENH,IPL,MSGSKEL,RESTART
    ))
    RETRY(YES)
    COMPRESS(ALL)
  .
/*
```

## RSU2511\_holds.xlsx

[Open the file](inputs/RSU2511_holds.xlsx) · Excel workbook, 9 KB

**Sheet: Summary**

| RSU2511 hold worksheet - CHG0048102 |   |
|---|---|
| Item | Value |
| Cycle | RSU2511 (RSU2509, RSU2510, RSU2511, HIPER) |
| Set / target zone / volume | Set 1 / TZNRB1 / ZBRES1 |
| Prepared by | W Bradley |
| Prepared on | 2025-11-19 |
| PTFs considered | 27 |
| PTFs excluded | 1 |
| PTFs to apply | 26 |
| System holds on PTFs to apply | 13 |
| of which Applies = Y | 9 |
| of which Applies = N | 4 |
| SYST IPL | 2025-12-07 |
| SYSB / SYSA IPL | 2026-01-11 |
| Members changed | DEVSUP00 |

**Sheet: Holds**

| RSU2511 - system holds on PTFs to apply |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| No. | PTF | FMID | APAR | Hold reason | Applies | What it means here | Action | When | Owner | Member or resource |
| 1 | UJ96110 | HBB77D0 | OA66790 | IPL | Y | Supervisor | Scheduled IPL | AT-IPL | Valdez |   |
| 2 | UJ96110 | HBB77D0 | OA66790 | DOC | N | IEA611I wording. Book change only. | None | NONE |   |   |
| 3 | UJ96233 | HBB77D0 | OA66851 | IPL | Y | WLM | Scheduled IPL | AT-IPL | Valdez |   |
| 4 | UJ96402 | HBB77D0 | OA66914 | ACTION | N | For sites with FICON CTCs defined as type FCTC in shared mode. Ours are all type FC (IODF 4A). | None | NONE |   |   |
| 5 | UJ96402 | HBB77D0 | OA66914 | IPL | Y | IOS | Scheduled IPL | AT-IPL | Valdez |   |
| 6 | UJ96018 | HRF77D0 | OA66733 | IPL | Y | RACF | Scheduled IPL | AT-IPL | Valdez |   |
| 7 | UJ96077 | HDZ2250 | OA66762 | RESTART | Y | DFSMShsm must be restarted. We IPL every LPAR, so the IPL does it. | Covered by scheduled IPL | AT-IPL | Valdez |   |
| 8 | UJ96301 | HDZ2250 | OA66880 | ACTION | Y | DEVSUPxx default for TAPEBLKSZLIM goes from 262144 to 2097152. We did not code it, so the default would move on us. Kept at the old value. | Add TAPEBLKSZLIM=262144 to DEVSUP00 | PRE-IPL | James | DEVSUP00 |
| 9 | UJ96301 | HDZ2250 | OA66880 | MSGSKEL | N | MMS is not used. Messages are English only. | None | NONE |   |   |
| 10 | UO02988 | HIP6250 | PH65120 | RESTART | Y | Stack restart. Covered by the IPL. | Covered by scheduled IPL | AT-IPL | Valdez |   |
| 11 | UO03145 | HIP6250 | PH65377 | ENH | N | New NETSTAT filter. Nothing changes unless it is used. | None | NONE |   |   |
| 12 | UO03310 | HLE77D0 | PH65482 | IPL | Y | LE modules in LPA | Scheduled IPL | AT-IPL | Valdez |   |
| 13 | UO03402 | HQX77D0 | PH65519 | ACTION | Y | New resource ISFJOBDD.\*\* in the SDSF class. We had no profile for it. | RDEFINE SDSF ISFJOBDD.\*\* UACC(NONE) OWNER(SYSSEC)<br>PERMIT ISFJOBDD.\*\* CLASS(SDSF) ID(SYSPROG OPER) ACCESS(READ)<br>SETROPTS RACLIST(SDSF) REFRESH | PRE-IPL | Li | RACF, both databases |

**Sheet: Excluded**

| RSU2511 - PTFs excluded |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PTF | FMID | APAR | Root cause PTF | Why it is excluded | What releases it | Status |
| UJ96871 | HBB77D0 | OA67102 | UJ96871 | PE. Error hold AA67618 (SYMP DAL). Fix UJ96990 was not in our global zone when service was frozen. | Receive UJ96990, apply both together. | CLOSED. UJ96990 received 12/29/2025. Both applied to TZNRB1 01/05/2026, ahead of the production IPL. |

## RSU2602\_apply\_check.txt

[Open the file](inputs/RSU2602_apply_check.txt) · text, 15 KB

```
1 J E S 2  J O B  L O G  --  S Y S T E M  S Y S T  --  N O D E  B G F T E S T
 
 09.14.31 JOB04417 ---- MONDAY,    09 MAR 2026 ----
 09.14.31 JOB04417  IRR010I  USERID ZPAYNE   IS ASSIGNED TO THIS JOB.
 09.14.32 JOB04417  $HASP373 RSU2602C STARTED - INIT 3    - CLASS S        - SYS SYST
 09.21.07 JOB04417  RSU2602C APPCHK   GIMSMP    RC=0008
 09.21.07 JOB04417  $HASP395 RSU2602C ENDED - RC=0008
 
   //RSU2602C JOB (SYSP,0100),'RSU2602 APPLY CHK',CLASS=S,MSGCLASS=H,
   //         NOTIFY=&SYSUID,REGION=0M
   //* FIRST PASS - NO BYPASS, NO EXCLUDE - TO LIST WHAT IS HELD    ZP
   //APPCHK   EXEC PGM=GIMSMP,PARM='PROCESS=WAIT'
   //SMPCSI   DD DISP=SHR,DSN=SMPE.ZOS25.GLOBAL.CSI
 
PAGE 0001  - NOW SET TO TARGET ZONE TZNRB2           DATE 03/09/26  TIME 09:14:38  SMP/E 37.14   SMPOUT  OUTPUT

SET BOUNDARY(TZNRB2).
 
GIM20501I    SET PROCESSING IS COMPLETE. THE HIGHEST RETURN CODE WAS 00.
 
APPLY CHECK
  PTFS
  SOURCEID(RSU2512,RSU2601,RSU2602,HIPER)
  GROUPEXTEND
  RETRY(YES)
.
 
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97018. HOLD REASON IDS WERE NOT RESOLVED.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UJ97033.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UJ97064.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97075. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97097. HOLD REASON IDS WERE NOT RESOLVED.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UJ97110.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97121. HOLD REASON IDS WERE NOT RESOLVED.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UJ97139.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UJ97150.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97169. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97188. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97203. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97222. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97235. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97262. HOLD REASON IDS WERE NOT RESOLVED.
GIM30216I    APPLY PROCESSING FAILED FOR SYSMOD UJ97277. A REQUISITE SYSMOD FAILED. SEE THE SYSMOD STATUS REPORT.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97299. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97307. HOLD REASON IDS WERE NOT RESOLVED.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UJ97319.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97340. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97366. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97381. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97395. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97415. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97420. HOLD REASON IDS WERE NOT RESOLVED.
GIM30216I    APPLY PROCESSING FAILED FOR SYSMOD UJ97433. A REQUISITE SYSMOD FAILED. SEE THE SYSMOD STATUS REPORT.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97448. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97480. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97502. HOLD REASON IDS WERE NOT RESOLVED.
GIM30216I    APPLY PROCESSING FAILED FOR SYSMOD UJ97529. A REQUISITE SYSMOD FAILED. SEE THE SYSMOD STATUS REPORT.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97543. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97551. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97566. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97577. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97588. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97595. HOLD REASON IDS WERE NOT RESOLVED.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UJ97611.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97631. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97640. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97655. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97667. HOLD REASON IDS WERE NOT RESOLVED.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UJ97690.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97702. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ97724. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ98112. HOLD REASON IDS WERE NOT RESOLVED.
PAGE 0002  - NOW SET TO TARGET ZONE TZNRB2           DATE 03/09/26  TIME 09:14:38  SMP/E 37.14   SMPOUT  OUTPUT

GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UJ98140. HOLD REASON IDS WERE NOT RESOLVED.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UO05102.
GIM22601I    APPLY PROCESSING SUCCEEDED FOR SYSMOD UO05114.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05151. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05177. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05207. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05233. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05290. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05318. HOLD REASON IDS WERE NOT RESOLVED.
GIM30216I    APPLY PROCESSING FAILED FOR SYSMOD UO05344. A REQUISITE SYSMOD FAILED. SEE THE SYSMOD STATUS REPORT.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05377. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05398. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05420. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05441. HOLD REASON IDS WERE NOT RESOLVED.
GIM30206E ** APPLY PROCESSING FAILED FOR SYSMOD UO05460. HOLD REASON IDS WERE NOT RESOLVED.
 
GIM20502I    APPLY CHECK PROCESSING IS COMPLETE. THE HIGHEST RETURN CODE WAS 08. SMP/E IS AT LEVEL 37.14.
PAGE 0003  - NOW SET TO TARGET ZONE TZNRB2           DATE 03/09/26  TIME 09:14:38  SMP/E 37.14   SMPRPT  OUTPUT

                                    APPLY CHECK  SYSMOD STATUS REPORT

 NOTE:  *  - INDICATES THAT THE REQUISITE WAS NOT SATISFIED.
        %  - INDICATES THAT THE REQUISITE IS ALREADY INSTALLED IN THE TARGET ZONE.
        G  - INDICATES THAT THE SYSMOD WAS ADDED BY GROUPEXTEND.
        NOGO(H) - NOT APPLIED BECAUSE OF AN UNRESOLVED HOLD ON THIS SYSMOD OR ON A REQUISITE.

 SYSMOD    STATUS    TYPE   FMID      HOLD REASON IDS NOT RESOLVED    REQUISITE SYSMODS

 UJ97018   NOGO(H)   PTF    HBB77D0   IPL                             UJ95204%
 UJ97033   APPLIED   PTF    HDZ2250                                   UJ95731%
 UJ97064   APPLIED   PTF    HBB77D0                                   UJ95877%
 UJ97075   NOGO(H)   PTF    HJE77D0   EXIT IPL                        UJ95618%
 UJ97097   NOGO(H)   PTF    HDZ2250   ACTION RESTART                  UJ96077%
 UJ97110   APPLIED   PTF    HVT6250                                   UJ95402%
 UJ97121   NOGO(H)   PTF    HBB77D0   ACTION IPL                      UJ96110%
 UJ97139   APPLIED   PTF    HCPT450                                   UJ95688%
 UJ97150   APPLIED   PTF    HRF77D0                                   UJ96018%
 UJ97169   NOGO(H)   PTF    HOT77D0   ACTION IPL                      UJ95940%
 UJ97188   NOGO(H)   PTF    HDZ2250   AA68590                         UJ95731%
 UJ97203   NOGO(H)   PTF    HBB77D0   DOC IPL                         UJ95204%
 UJ97222   NOGO(H)   PTF    HRM77D0   DDDEF                           UJ95515%
 UJ97235   NOGO(H)   PTF    HDZ2250   DELETE IPL                      UJ96301%
 UJ97262   NOGO(H)   PTF    HJE77D0   MULTSYS                         UJ95618%
 UJ97277   NOGO(H)   PTF    HBB77D0                                   UJ97018*
 UJ97299   NOGO(H)   PTF    HDZ2250   DOC                             UJ96301%
 UJ97307   NOGO(H)   PTF    HCR77D2   RESTART                         UJ95820%
 UJ97319   APPLIED   PTF    HOT77D0                                   UJ95940%
 UJ97340   NOGO(H)   PTF    HBB77D0   ACTION IPL                      UJ96233%
 UJ97366   NOGO(H)   PTF    HRF77D0   DOC                             UJ96018%
 UJ97381   NOGO(H)   PTF    HDZ2250   EC IPL                          UJ96077%
 UJ97395   NOGO(H)   PTF    HCPT450   ACTION                          UJ97139  UJ97307* (IFREQ HCR77D2)
 UJ97415   NOGO(H)   PTF    HBB77D0   IPL AA68977                     UJ95990%
 UJ97420   NOGO(H)   PTF    HVT6250   IPL                             UJ95402%
 UJ97433   NOGO(H)   PTF    HJE77D0                                   UJ97075*
 UJ97448   NOGO(H)   PTF    HDZ2250   DOC                             UJ97381*
 UJ97480   NOGO(H)   PTF    HDZ2250   ACTION                          UJ96301%
 UJ97502   NOGO(H)   PTF    HBB77D0   IPL                             UJ97415*
 UJ97529   NOGO(H)   PTF    HRF77D0                                   UJ96018%  UJ97502* (IFREQ HBB77D0)
 UJ97543   NOGO(H)   PTF    HOT77D0   IPL                             UJ97169*
 UJ97551   NOGO(H)   PTF    HCR77D2   DYNACT AA68644                  UJ97307*
 UJ97566   NOGO(H)   PTF    HBB77D0   AO                              UJ96110%
 UJ97577   NOGO(H)   PTF    HRM77D0   ACTION                          UJ97222*
 UJ97588   NOGO(H)   PTF    HBB77D0   IPL MULTSYS                     UJ96110%
 UJ97595   NOGO(H)   PTF    HJE77D0   DOC                             UJ97262*
 UJ97611   APPLIED   PTF    HDZ2250                                   UJ97033
 UJ97631   NOGO(H)   PTF    HBB77D0   MSGSKEL                         UJ96402%
 UJ97640   NOGO(H)   PTF    HVT6250   DOC                             UJ97110
 UJ97655   NOGO(H)   PTF    HRF77D0   IPL                             UJ97150
 UJ97667   NOGO(H)   PTF    HDZ2250   IPL                             UJ97097*
 UJ97690   APPLIED   PTF    HBB77D0                                   UJ95877%
 UJ97702   NOGO(H)   PTF    HBB77D0   EC IPL                          UJ96402%
 UJ97724   NOGO(H)   PTF    HDZ2250   ENH                             UJ96301%
GUJ98112   NOGO(H)   PTF    HDZ2250   IPL                             UJ97188*
GUJ98140   NOGO(H)   PTF    HCR77D2   DOC IPL                         UJ97551*
 UO05102   APPLIED   PTF    HIP6250                                   UO02988%
PAGE 0004  - NOW SET TO TARGET ZONE TZNRB2           DATE 03/09/26  TIME 09:14:38  SMP/E 37.14   SMPRPT  OUTPUT

 UO05114   APPLIED   PTF    HLE77D0                                   UO03310%
 UO05151   NOGO(H)   PTF    HIP6250   ACTION RESTART                  UO03145%
 UO05177   NOGO(H)   PTF    HQX77D0   ACTION                          UO03402%
 UO05207   NOGO(H)   PTF    HIP6250   DYNACT AH68733                  UO03145%
 UO05233   NOGO(H)   PTF    HLE77D0   ACTION                          UO03310%
 UO05290   NOGO(H)   PTF    HIP6250   AO                              UO02988%
 UO05318   NOGO(H)   PTF    HQX77D0   MSGSKEL                         UO03402%
 UO05344   NOGO(H)   PTF    HIP6250                                   UO05207*
 UO05377   NOGO(H)   PTF    HIP6250   ACTION                          UO02988%
 UO05398   NOGO(H)   PTF    HLE77D0   IPL                             UO05114
 UO05420   NOGO(H)   PTF    HIP6250   DEP                             UO03145%
 UO05441   NOGO(H)   PTF    HQX77D0   ENH                             UO05177*
 UO05460   NOGO(H)   PTF    HIP6250   DYNACT                          UO05102

 TOTAL SYSMODS CONSIDERED   60     APPLIED   10     NOGO   50
PAGE 0005  - NOW SET TO TARGET ZONE TZNRB2           DATE 03/09/26  TIME 09:14:38  SMP/E 37.14   SMPRPT  OUTPUT

                                    APPLY CHECK  UNRESOLVED HOLD REASON REPORT

 HOLD TYPE  REASON ID  CLASS   SYSMOD    FMID      RESOLVING SYSMOD

 ERROR      AA68590    PE      UJ97188   HDZ2250   UJ98112  NOGO(H) IN THIS RUN
 ERROR      AA68977    PE      UJ97415   HBB77D0   NONE IN THE GLOBAL ZONE
 ERROR      AA68644    HIPER   UJ97551   HCR77D2   UJ98140  NOGO(H) IN THIS RUN
 ERROR      AH68733    PE      UO05207   HIP6250   NONE IN THE GLOBAL ZONE

 SYSTEM     ACTION             UJ97097   HDZ2250   
 SYSTEM     ACTION             UJ97121   HBB77D0   
 SYSTEM     ACTION             UJ97169   HOT77D0   
 SYSTEM     ACTION             UJ97340   HBB77D0   
 SYSTEM     ACTION             UJ97395   HCPT450   
 SYSTEM     ACTION             UJ97480   HDZ2250   
 SYSTEM     ACTION             UJ97577   HRM77D0   
 SYSTEM     ACTION             UO05151   HIP6250   
 SYSTEM     ACTION             UO05177   HQX77D0   
 SYSTEM     ACTION             UO05233   HLE77D0   
 SYSTEM     ACTION             UO05377   HIP6250   

 SYSTEM     AO                 UJ97566   HBB77D0   
 SYSTEM     AO                 UO05290   HIP6250   

 SYSTEM     DDDEF              UJ97222   HRM77D0   

 SYSTEM     DELETE             UJ97235   HDZ2250   

 SYSTEM     DEP                UO05420   HIP6250   

 SYSTEM     DOC                UJ97203   HBB77D0   
 SYSTEM     DOC                UJ97299   HDZ2250   
 SYSTEM     DOC                UJ97366   HRF77D0   
 SYSTEM     DOC                UJ97448   HDZ2250   
 SYSTEM     DOC                UJ97595   HJE77D0   
 SYSTEM     DOC                UJ97640   HVT6250   
 SYSTEM     DOC                UJ98140   HCR77D2   

 SYSTEM     DYNACT             UJ97551   HCR77D2   
 SYSTEM     DYNACT             UO05207   HIP6250   
 SYSTEM     DYNACT             UO05460   HIP6250   

 SYSTEM     EC                 UJ97381   HDZ2250   
 SYSTEM     EC                 UJ97702   HBB77D0   

 SYSTEM     ENH                UJ97724   HDZ2250   
 SYSTEM     ENH                UO05441   HQX77D0   

 SYSTEM     EXIT               UJ97075   HJE77D0   

 SYSTEM     IPL                UJ97018   HBB77D0   
 SYSTEM     IPL                UJ97075   HJE77D0   
 SYSTEM     IPL                UJ97121   HBB77D0   
 SYSTEM     IPL                UJ97169   HOT77D0   
 SYSTEM     IPL                UJ97203   HBB77D0   
 SYSTEM     IPL                UJ97235   HDZ2250   
PAGE 0006  - NOW SET TO TARGET ZONE TZNRB2           DATE 03/09/26  TIME 09:14:38  SMP/E 37.14   SMPRPT  OUTPUT

 SYSTEM     IPL                UJ97340   HBB77D0   
 SYSTEM     IPL                UJ97381   HDZ2250   
 SYSTEM     IPL                UJ97415   HBB77D0   
 SYSTEM     IPL                UJ97420   HVT6250   
 SYSTEM     IPL                UJ97502   HBB77D0   
 SYSTEM     IPL                UJ97543   HOT77D0   
 SYSTEM     IPL                UJ97588   HBB77D0   
 SYSTEM     IPL                UJ97655   HRF77D0   
 SYSTEM     IPL                UJ97667   HDZ2250   
 SYSTEM     IPL                UJ97702   HBB77D0   
 SYSTEM     IPL                UJ98112   HDZ2250   
 SYSTEM     IPL                UJ98140   HCR77D2   
 SYSTEM     IPL                UO05398   HLE77D0   

 SYSTEM     MSGSKEL            UJ97631   HBB77D0   
 SYSTEM     MSGSKEL            UO05318   HQX77D0   

 SYSTEM     MULTSYS            UJ97262   HJE77D0   
 SYSTEM     MULTSYS            UJ97588   HBB77D0   

 SYSTEM     RESTART            UJ97097   HDZ2250   
 SYSTEM     RESTART            UJ97307   HCR77D2   
 SYSTEM     RESTART            UO05151   HIP6250   
```

## RSU2602\_holddata.txt

[Open the file](inputs/RSU2602_holddata.txt) · text, 46 KB

```
/* HOLDDATA EXTRACT FOR CANDIDATE SYSMODS, CYCLE RSU2602             */
/* SOURCE: IBM ENHANCED HOLDDATA, RECEIVED 09 MAR 2026 07:40          */
/* GLOBAL ZONE SMPE.ZOS25.GLOBAL.CSI     EXTRACT JOB RSU2602H  ZPAYNE */
/* SYSTEM HOLDS FROM THE PTFS, ERROR HOLDS FROM ENHANCED HOLDDATA     */
++HOLD(UJ97018) SYSTEM FMID(HBB77D0) REASON(IPL) DATE(25280)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : WLM policy adjustment (OA67433)            *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    An IPL with CLPA is required to activate this PTF.
   ).
++HOLD(UJ97075) SYSTEM FMID(HJE77D0) REASON(EXIT) DATE(25291)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : JES2 installation exits (OA67522)          *
    ******************************************************************
    * USERS AFFECTED    : Installations with JES2 exits 2, 4, 5, 6,  *
    *                     7 or 20                                    *
    ******************************************************************
    * TIMING            : Post-APPLY, before JES2 is started         *
    ******************************************************************
    The $PCE and $DCT macros have changed in length. All installation
    exit modules that map these areas, which includes any exit 2, 4,
    5, 6, 7 or 20, must be reassembled with the SYS1.SHASMAC library
    at this level and link-edited again before JES2 is started with
    this PTF. Source changes are not needed. An exit that was
    assembled at the lower level can fail JES2 initialization with
    $HASP095 ERROR $VR1.
   ).
++HOLD(UJ97075) SYSTEM FMID(HJE77D0) REASON(IPL) DATE(25291)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : JES2 (OA67522)                             *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    An IPL with CLPA is required to activate this PTF.
   ).
++HOLD(UJ97097) SYSTEM FMID(HDZ2250) REASON(ACTION) DATE(25293)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : DFSMShsm RECYCLE (OA67399)                 *
    ******************************************************************
    * USERS AFFECTED    : Installations that patch the DFSMShsm MCVT *
    ******************************************************************
    * TIMING            : Pre-IPL                                    *
    ******************************************************************
    RECYCLE now releases connected-set allocations between tape sets
    without a patch. The bit at offset X'3D7' in the MCVT that used to
    request this has been reassigned.

    If ARCCMDxx contains a PATCH .MCVT.+3D7 command, remove it before
    DFSMShsm is started with this PTF. If the PATCH is left in place,
    DFSMShsm may abend 0C4 in ARCRCYCL. No SETSYS parameter replaces
    the patch. Patches at other offsets are not affected.
   ).
++HOLD(UJ97097) SYSTEM FMID(HDZ2250) REASON(RESTART) DATE(25293)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : DFSMShsm (OA67399)                         *
    ******************************************************************
    * USERS AFFECTED    : All users of DFSMShsm                      *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    Stop and restart the DFSMShsm address space on each system to
    activate this PTF. An IPL also activates it.
   ).
++HOLD(UJ97121) SYSTEM FMID(HBB77D0) REASON(ACTION) DATE(25296)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : Address space management, ESQA use         *
    *                     (OA67388)                                  *
    ******************************************************************
    * USERS AFFECTED    : All users of z/OS V2R5 BCP                 *
    ******************************************************************
    * TIMING            : Pre-IPL                                    *
    ******************************************************************
    Control blocks that were obtained in private storage are now
    obtained in fixed ESQA at NIP. The increase in ESQA is 2 MB for
    the system plus 16 KB for each entry in the address space vector
    table. The number of entries is the sum of the MAXUSER, RSVSTRT
    and RSVNONR values in IEASYSxx.

    Before the first IPL with this PTF, increase the second value of
    the SQA= parameter in IEASYSxx by at least this amount. The value
    is in 64 KB segments; round up to the next whole segment. The
    amount below the line is not changed. If SQA= is not increased,
    ESQA overflows into ECSA and the IRA100E threshold may be reached
    earlier than before.
   ).
++HOLD(UJ97121) SYSTEM FMID(HBB77D0) REASON(IPL) DATE(25296)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : Address space management (OA67388)         *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    An IPL with CLPA is required to activate this PTF.
   ).
++HOLD(UJ97169) SYSTEM FMID(HOT77D0) REASON(ACTION) DATE(25301)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : z/OS UNIX kernel, spawned address spaces   *
    *                     (OA67560)                                  *
    ******************************************************************
    * USERS AFFECTED    : All users of z/OS UNIX                     *
    ******************************************************************
    * TIMING            : Pre-IPL                                    *
    ******************************************************************
    The initialization of a spawned shell now needs more extended
    private storage. MAXASSIZE in BPXPRMxx must be at least 209715200
    (200 MB). If a lower value is coded, raise it before the IPL that
    activates this PTF. If MAXASSIZE is already at or above 209715200
    no change is needed.
   ).
++HOLD(UJ97169) SYSTEM FMID(HOT77D0) REASON(IPL) DATE(25301)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : z/OS UNIX kernel (OA67560)                 *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    An IPL with CLPA is required to activate this PTF.
   ).
++HOLD(UJ97188) ERROR FMID(HDZ2250) REASON(AA68590) DATE(26022)
   COMMENT(SMRTDATA(FIX(UJ98112) SYMP(DAL) CHGDT(260216)))
   CLASS(PE).
++HOLD(UJ97203) SYSTEM FMID(HBB77D0) REASON(DOC) DATE(25309)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : DISPLAY IPLINFO command (OA67602)          *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : N/A                                        *
    ******************************************************************
    Message IEE254I has a new last line that shows the time of the
    last CLPA. z/OS V2R5 MVS System Messages Vol 7 and MVS System
    Commands are updated. No line that was there before is moved or
    changed.
   ).
++HOLD(UJ97203) SYSTEM FMID(HBB77D0) REASON(IPL) DATE(25309)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : DISPLAY IPLINFO (OA67602)                  *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    An IPL with CLPA is required to activate this PTF.
   ).
++HOLD(UJ97222) SYSTEM FMID(HRM77D0) REASON(DDDEF) DATE(25313)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : RMF Data Portal JSON definitions (OA67612) *
    ******************************************************************
    * USERS AFFECTED    : All users of RMF                           *
    ******************************************************************
    * TIMING            : Pre-APPLY                                  *
    ******************************************************************
    This PTF installs into a new target library and a new distribution
    library. Allocate both data sets and add the DDDEF entries BEFORE
    the APPLY, or the APPLY fails with GIM54701E.

     Target library : SYS1.SERBJSN   DDDEF SERBJSN
     Dist. library  : SYS1.AERBJSN   DDDEF AERBJSN
     Both: DSORG=PO  DSNTYPE=LIBRARY  RECFM=VB  LRECL=1028
           BLKSIZE=0  SPACE=(TRK,(30,10,20))  UNIT=3390

    DDDEF SERBJSN is needed in the target zone. DDDEF AERBJSN is
    needed in the target zone and in the distribution zone.
    SYS1.SERBJSN does not need APF authorization and is not added to
    the link list.
   ).
++HOLD(UJ97235) SYSTEM FMID(HDZ2250) REASON(DELETE) DATE(25314)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : Access method services (OA67621)           *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : Pre-APPLY                                  *
    ******************************************************************
    Load module IDCDIX2 is deleted from SYS1.LINKLIB by this PTF; its
    function is now in IDCAMS. SMP/E RESTORE cannot rebuild a deleted
    load module. Back up the target libraries and the target zone
    before APPLY so that the PTF can be backed out.
   ).
++HOLD(UJ97235) SYSTEM FMID(HDZ2250) REASON(IPL) DATE(25314)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : IDCAMS (OA67621)                           *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    An IPL with CLPA is required to activate this PTF.
   ).
++HOLD(UJ97262) SYSTEM FMID(HJE77D0) REASON(MULTSYS) DATE(25316)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : JES2 spool migration (OA67640)             *
    ******************************************************************
    * USERS AFFECTED    : Multi-access spool configurations          *
    ******************************************************************
    * TIMING            : During rolling IPL                         *
    ******************************************************************
    Members with and without this PTF can be active in the same MAS,
    and members can be warm started one at a time. Do not start a
    spool migration ($MSPL) while members are at mixed levels. A
    migration started by a member with this PTF cannot be taken over
    by a member without it.
   ).
++HOLD(UJ97299) SYSTEM FMID(HDZ2250) REASON(DOC) DATE(25321)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : DFSMSdss messages (OA67688)                *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : N/A                                        *
    ******************************************************************
    DFSMSdss issues new informational message ADR812I when RELEASE
    processing finds no unused space in a data set. The return code is
    not changed. z/OS V2R5 MVS System Messages Vol 1 is updated.
   ).
++HOLD(UJ97307) SYSTEM FMID(HCR77D2) REASON(RESTART) DATE(25322)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : ICSF (OA67694)                             *
    ******************************************************************
    * USERS AFFECTED    : All users of ICSF                          *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    Stop and restart the ICSF address space to activate this PTF. An
    IPL also activates it.
   ).
++HOLD(UJ97340) SYSTEM FMID(HBB77D0) REASON(ACTION) DATE(25325)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : SMF type 99 records (OA67719)              *
    ******************************************************************
    * USERS AFFECTED    : Installations that record SMF type 99      *
    ******************************************************************
    * TIMING            : Pre-IPL                                    *
    ******************************************************************
    With this PTF, WLM writes a new SMF type 99 subtype 15 record each
    policy interval (10 seconds) for every service class period. On a
    system with 40 periods this is about 90 MB of SMF data per day.

    Installations that do not want the additional records should
    suppress type 99, or type 99 subtype 15, with NOTYPE in SMFPRMxx.
    No action is needed where type 99 is not recorded.
   ).
++HOLD(UJ97340) SYSTEM FMID(HBB77D0) REASON(IPL) DATE(25325)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : WLM SMF recording (OA67719)                *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    An IPL with CLPA is required to activate this PTF.
   ).
++HOLD(UJ97366) SYSTEM FMID(HRF77D0) REASON(DOC) DATE(25328)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : SETROPTS LIST (OA67744)                    *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : N/A                                        *
    ******************************************************************
    SETROPTS LIST output shows a new line, KERBLVL KEY AGE STATUS,
    after the KERBLVL line. The line is for information only and no
    setting is changed. z/OS V2R5 Security Server RACF Command
    Language Reference is updated.
   ).
++HOLD(UJ97381) SYSTEM FMID(HDZ2250) REASON(EC) DATE(25329)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : zHyperLink read for VSAM (OA67760)         *
    ******************************************************************
    * USERS AFFECTED    : z15 (8561, 8562) processors                *
    ******************************************************************
    * TIMING            : Pre-IPL                                    *
    ******************************************************************
    On z15 processors this PTF requires Driver D41C with Bundle S97 or
    higher. The bundle must be installed and activated before the
    system is IPLed with this PTF. If the system is IPLed at a lower
    bundle, I/O errors with incorrect length can be presented for VSAM
    reads whether or not zHyperLink is in use.
   ).
++HOLD(UJ97381) SYSTEM FMID(HDZ2250) REASON(IPL) DATE(25329)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : VSAM record management (OA67760)           *
    ******************************************************************
    * USERS AFFECTED    : All users                                  *
    ******************************************************************
    * TIMING            : Post-APPLY                                 *
    ******************************************************************
    An IPL with CLPA is required to activate this PTF.
   ).
++HOLD(UJ97395) SYSTEM FMID(HCPT450) REASON(ACTION) DATE(25329)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : System SSL, TLS 1.3 session tickets        *
    *                     (OA67775)                                  *
    ******************************************************************
    * USERS AFFECTED    : Users of System SSL where the CSFSERV      *
    *                     class is active                            *
    ******************************************************************
    * TIMING            : Pre-IPL                                    *
    ******************************************************************
    System SSL now uses ICSF services CSFPHMG and CSFPHMV for TLS 1.3
    session tickets. If the CSFSERV class is active, each user ID that
    runs a System SSL application, which includes servers protected by
    AT-TLS, needs READ access to these resources in the CSFSERV class:

       CSF1HMG
       CSF1HMV

    If access is missing, TLS 1.3 handshakes fail with return code 437
    and message ICH408I is issued. Define the profiles and permit the
    user IDs before the PTF is active, then refresh the class. The
    access has no effect at the old level.
   ).
++HOLD(UJ97415) SYSTEM FMID(HBB77D0) REASON(IPL) DATE(25330)
   COMMENT(
    ******************************************************************
    * FUNCTION AFFECTED : GRS latch and ENQ processing (OA67801)     *
    ******************************************************************

… (the rest is in the original file)
```

## RSU2602\_smplist.txt

[Open the file](inputs/RSU2602_smplist.txt) · text, 22 KB

```
PAGE 0001  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

GLOBAL   SYSMOD ENTRIES

  NAME

 UJ97018  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  08:00:00
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95204
          SUPING  VER(001)  = AA67433
          MOD               = IWMW3SRM   IWMW2PAD

 UJ97033  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  08:05:17
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95731
          SUPING  VER(001)  = AA67460
          MOD               = IGWDACND

 UJ97064  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  08:10:34
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95877
          SUPING  VER(001)  = AA67510
          MOD               = IEFENFNM

 UJ97075  TYPE              = PTF
          STATUS            = REC
          FMID              = HJE77D0
          DATE/TIME REC     = 26.061  08:15:51
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95618
          SUPING  VER(001)  = AA67522
          MOD               = HASPNUC   HASPRDR   HASPCNVT

 UJ97097  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  08:20:08
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96077
          SUPING  VER(001)  = AA67399
          MOD               = ARCMVEXT   ARCRCYCL   ARCGINIT

 UJ97110  TYPE              = PTF
          STATUS            = REC
PAGE 0002  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

          FMID              = HVT6250
          DATE/TIME REC     = 26.061  08:25:25
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95402
          SUPING  VER(001)  = AA67535
          MOD               = ISTNACAC

 UJ97121  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  08:30:42
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96110
          SUPING  VER(001)  = AA67388
          MOD               = IEAVNP08   IEAVEASM   IEAVESVT

 UJ97139  TYPE              = PTF
          STATUS            = REC
          FMID              = HCPT450
          DATE/TIME REC     = 26.061  08:35:59
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95688
          SUPING  VER(001)  = AA67530
          MOD               = GSKCMS31

 UJ97150  TYPE              = PTF
          STATUS            = REC
          FMID              = HRF77D0
          DATE/TIME REC     = 26.061  08:40:16
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96018
          SUPING  VER(001)  = AA67544
          MOD               = IRRRCK00

 UJ97169  TYPE              = PTF
          STATUS            = REC
          FMID              = HOT77D0
          DATE/TIME REC     = 26.061  08:45:33
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95940
          SUPING  VER(001)  = AA67560
          MOD               = BPXINLPA   BPXJCPC

 UJ97188  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  08:50:50
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95731
          SUPING  VER(001)  = AA67577
PAGE 0003  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

          MOD               = IGWDMPDS   IGWBCRE1

 UJ97203  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  08:55:07
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95204
          SUPING  VER(001)  = AA67602
          MOD               = IEECB860   IEECB861

 UJ97222  TYPE              = PTF
          STATUS            = REC
          FMID              = HRM77D0
          DATE/TIME REC     = 26.061  09:00:24
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95515
          SUPING  VER(001)  = AA67612
          MOD               = ERBDSQ00   ERBJSN01

 UJ97235  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  09:05:41
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96301
          SUPING  VER(001)  = AA67621
          MOD               = IDCBI01   IDCEX03

 UJ97262  TYPE              = PTF
          STATUS            = REC
          FMID              = HJE77D0
          DATE/TIME REC     = 26.061  09:10:58
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95618
          SUPING  VER(001)  = AA67640
          MOD               = HASPSPOL   HASPCKPT

 UJ97277  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  09:15:15
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97018
          SUPING  VER(001)  = AA67655
          MOD               = IWMW2TUN

 UJ97299  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  09:20:32
PAGE 0004  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96301
          SUPING  VER(001)  = AA67688
          MOD               = ADRMCLVL   ADRRLSE

 UJ97307  TYPE              = PTF
          STATUS            = REC
          FMID              = HCR77D2
          DATE/TIME REC     = 26.061  09:25:49
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95820
          SUPING  VER(001)  = AA67694
          MOD               = CSFINPV2

 UJ97319  TYPE              = PTF
          STATUS            = REC
          FMID              = HOT77D0
          DATE/TIME REC     = 26.061  09:30:06
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95940
          SUPING  VER(001)  = AA67701
          MOD               = BPXFTCLN

 UJ97340  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  09:35:23
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96233
          SUPING  VER(001)  = AA67719
          MOD               = IWMP2SRV   IWMB3DUP

 UJ97366  TYPE              = PTF
          STATUS            = REC
          FMID              = HRF77D0
          DATE/TIME REC     = 26.061  09:40:40
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96018
          SUPING  VER(001)  = AA67744
          MOD               = ICHCST00

 UJ97381  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  09:45:57
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96077
          SUPING  VER(001)  = AA67760
          MOD               = ICKRCD02   IDAVHLNK

PAGE 0005  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

 UJ97395  TYPE              = PTF
          STATUS            = REC
          FMID              = HCPT450
          DATE/TIME REC     = 26.061  09:50:14
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97139
          SUPING  VER(001)  = AA67775
          IFREQ   HCR77D2   = UJ97307    (++IF FMID(HCR77D2) THEN REQ(UJ97307))
          MOD               = GSKSSL   GSKTLS13

 UJ97415  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  09:55:31
          SOURCEID          = RSU2601   HIPER
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95990
          SUPING  VER(001)  = AA67801
          MOD               = ISGGRNL   ISGLNQDQ

 UJ97420  TYPE              = PTF
          STATUS            = REC
          FMID              = HVT6250
          DATE/TIME REC     = 26.061  10:00:48
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95402
          SUPING  VER(001)  = AA67806
          MOD               = ISTINCNO

 UJ97433  TYPE              = PTF
          STATUS            = REC
          FMID              = HJE77D0
          DATE/TIME REC     = 26.061  10:05:05
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97075
          SUPING  VER(001)  = AA67810
          MOD               = HASPRDR

 UJ97448  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  10:10:22
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97381
          SUPING  VER(001)  = AA67822
          MOD               = IDAVRBF1

 UJ97480  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  10:15:39
          SOURCEID          = RSU2602
PAGE 0006  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96301
          SUPING  VER(001)  = AA67845
          MOD               = CBROAM   CBRSMR13

 UJ97502  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  10:20:56
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97415
          SUPING  VER(001)  = AA67866
          MOD               = ISGGCM

 UJ97529  TYPE              = PTF
          STATUS            = REC
          FMID              = HRF77D0
          DATE/TIME REC     = 26.061  10:25:13
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96018
          SUPING  VER(001)  = AA67877
          IFREQ   HBB77D0   = UJ97502    (++IF FMID(HBB77D0) THEN REQ(UJ97502))
          MOD               = ICHSEC02   IRRENQ01

 UJ97543  TYPE              = PTF
          STATUS            = REC
          FMID              = HOT77D0
          DATE/TIME REC     = 26.061  10:30:30
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97169
          SUPING  VER(001)  = AA67888
          MOD               = BPXINLPA

 UJ97551  TYPE              = PTF
          STATUS            = REC
          FMID              = HCR77D2
          DATE/TIME REC     = 26.061  10:35:47
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97307
          SUPING  VER(001)  = AA67895
          MOD               = CSFVKDSM

 UJ97566  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  10:40:04
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96110
          SUPING  VER(001)  = AA67902
          MOD               = IXCO1MSG

PAGE 0007  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

 UJ97577  TYPE              = PTF
          STATUS            = REC
          FMID              = HRM77D0
          DATE/TIME REC     = 26.061  10:45:21
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97222
          SUPING  VER(001)  = AA67925
          MOD               = ERB3GXMV   ERBVSDEF

 UJ97588  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  10:50:38
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96110
          SUPING  VER(001)  = AA67935
          MOD               = IXCS2SFM   IXCF1FN

 UJ97595  TYPE              = PTF
          STATUS            = REC
          FMID              = HJE77D0
          DATE/TIME REC     = 26.061  10:55:55
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97262
          SUPING  VER(001)  = AA67944
          MOD               = HASPCOMM

 UJ97611  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  11:00:12
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97033
          SUPING  VER(001)  = AA67971
          MOD               = IGWDACB1

 UJ97631  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  11:05:29
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96402
          SUPING  VER(001)  = AA67990
          MOD               = IOSVMSGS

 UJ97640  TYPE              = PTF
          STATUS            = REC
          FMID              = HVT6250
          DATE/TIME REC     = 26.061  11:10:46
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
PAGE 0008  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

          PRE     VER(001)  = UJ97110
          SUPING  VER(001)  = AA68001
          MOD               = ISTRACMM

 UJ97655  TYPE              = PTF
          STATUS            = REC
          FMID              = HRF77D0
          DATE/TIME REC     = 26.061  11:15:03
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97150
          SUPING  VER(001)  = AA68010
          MOD               = IRRRDQ00

 UJ97667  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  11:20:20
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97097
          SUPING  VER(001)  = AA68022
          MOD               = ARCMDSK1

 UJ97690  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  11:25:37
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ95877
          SUPING  VER(001)  = AA68041
          MOD               = IEFJSCAN

 UJ97702  TYPE              = PTF
          STATUS            = REC
          FMID              = HBB77D0
          DATE/TIME REC     = 26.061  11:30:54
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96402
          SUPING  VER(001)  = AA68066
          MOD               = IOSVCPMT   IOSVFMTC

 UJ97724  TYPE              = PTF
          STATUS            = REC
          FMID              = HDZ2250
          DATE/TIME REC     = 26.061  11:35:11
          SOURCEID          = RSU2602
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ96301
          SUPING  VER(001)  = AA68090
          MOD               = IGDCSC01

 UJ98112  TYPE              = PTF
          STATUS            = REC
PAGE 0009  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

          FMID              = HDZ2250
          DATE/TIME REC     = 26.068  07:41:20
          SOURCEID          = SMCREC
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97188
          SUPING  VER(001)  = AA68590
          MOD               = IGWDMPDS

 UJ98140  TYPE              = PTF
          STATUS            = REC
          FMID              = HCR77D2
          DATE/TIME REC     = 26.068  07:41:12
          SOURCEID          = SMCREC
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UJ97551
          SUPING  VER(001)  = AA68644
          MOD               = CSFVKDSM   CSFVKDSR

 UO05102  TYPE              = PTF
          STATUS            = REC
          FMID              = HIP6250
          DATE/TIME REC     = 26.061  11:50:02
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UO02988
          SUPING  VER(001)  = AH67777
          MOD               = EZBIFIOC

 UO05114  TYPE              = PTF
          STATUS            = REC
          FMID              = HLE77D0
          DATE/TIME REC     = 26.061  11:55:19
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UO03310
          SUPING  VER(001)  = AH67820
          MOD               = CEEPLPKA

 UO05151  TYPE              = PTF
          STATUS            = REC
          FMID              = HIP6250
          DATE/TIME REC     = 26.061  12:00:36
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UO03145
          SUPING  VER(001)  = AH67864
          MOD               = EZBZTDSC   EZACFALL

 UO05177  TYPE              = PTF
          STATUS            = REC
          FMID              = HQX77D0
          DATE/TIME REC     = 26.061  12:05:53
          SOURCEID          = RSU2512
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UO03402
          SUPING  VER(001)  = AH67899
PAGE 0010  - NOW SET TO GLOBAL ZONE                 DATE 03/09/26  TIME 08:52:17  SMP/E 37.14   SMPLIST  OUTPUT

          MOD               = ISFMAIN   ISFSECUR

 UO05207  TYPE              = PTF
          STATUS            = REC
          FMID              = HIP6250
          DATE/TIME REC     = 26.061  12:10:10
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UO03145
          SUPING  VER(001)  = AH67940
          MOD               = EZBTCSTR   EZBTCRD

 UO05233  TYPE              = PTF
          STATUS            = REC
          FMID              = HLE77D0
          DATE/TIME REC     = 26.061  12:15:27
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UO03310
          SUPING  VER(001)  = AH67991
          MOD               = CEEBINIT   CELQINIT

 UO05290  TYPE              = PTF
          STATUS            = REC
          FMID              = HIP6250
          DATE/TIME REC     = 26.061  12:20:44
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038
          PRE     VER(001)  = UO02988
          SUPING  VER(001)  = AH68102
          MOD               = EZBIFMSG

 UO05318  TYPE              = PTF
          STATUS            = REC
          FMID              = HQX77D0
          DATE/TIME REC     = 26.061  12:25:01
          SOURCEID          = RSU2601
          SREL    VER(001)  = Z038

… (the rest is in the original file)
```

## current\_members.txt

[Open the file](inputs/current_members.txt) · text, 8 KB

```
./ ADD NAME=IEASYS00
ALLOC=00,              ALLOCATION DEFAULTS
AUTOR=00,              AUTO-REPLY POLICY
CATALOG=00,            CATALOG PARAMETERS
CEE=00,                LANGUAGE ENVIRONMENT DEFAULTS
CLOCK=00,              TIME OF DAY
CLPA,                  ALWAYS BUILD LPA AT IPL
CON=00,                CONSOLES
COUPLE=00,             SYSPLEX
CSA=(3072,512000),     CSA 3 MB, ECSA 500 MB
DIAG=00,               STORAGE TRACKING ON
GRS=STAR,              ENQ STAR
GRSCNF=00,
GRSRNL=00,
HVCOMMON=96G,
ILMMODE=NONE,
LNK=00,
LNKAUTH=APFTAB,
LOGCLS=L,
LOGLMT=999999,
LOGREC=LOGSTREAM,
LPA=00,
MAXUSER=600,           CHG0039802 09/19/23 WAS 500
MSTRJCL=00,
OMVS=00,
OPI=YES,
OPT=00,
PAGE=(PAGE.&SYSNAME..PLPA,
      PAGE.&SYSNAME..COMMON,
      PAGE.&SYSNAME..LOCAL1,
      PAGE.&SYSNAME..LOCAL2,
      PAGE.&SYSNAME..LOCAL3,L),
PLEXCFG=ANY,
PROD=00,
PROG=00,
REAL=0,
RSU=0,
RSVNONR=100,
RSVSTRT=25,
SCH=00,
SMF=00,
SMS=00,
SQA=(16,1600),         CHG0044176 10/06/24 WAS (16,1400)
SSN=00,
SVC=00,
VAL=00,
VIODSN=IGNORE
./ ADD NAME=SMFPRM00
/* SMF PARAMETERS - ALL LPARS                                        */
/* CHG0041255 03/17/24 LOGSTREAM RECORDING                           */
ACTIVE
DSNAME(SYS1.&SYSNAME..MAN1,
       SYS1.&SYSNAME..MAN2,
       SYS1.&SYSNAME..MAN3)
RECORDING(LOGSTREAM)
DEFAULTLSNAME(IFASMF.&SYSNAME..DEFAULT)
LSNAME(IFASMF.&SYSNAME..PERF,TYPE(30,70:79,113))
LSNAME(IFASMF.&SYSNAME..DB2,TYPE(100:102))
LSNAME(IFASMF.&SYSNAME..CICS,TYPE(110))
NOPROMPT
REC(PERM)
MAXDORM(0500)
STATUS(010000)
JWT(0030)
SID(&SYSNAME(1:4))
INTVAL(15)
SYNCVAL(00)
LISTDSN
SYS(NOTYPE(4,5,16:19,34,35,62:69,99),
    EXITS(IEFU83,IEFU84,IEFU85,IEFACTRT,IEFUJV,IEFUSI,IEFUTL),
    INTERVAL(SMF,SYNC),NODETAIL)
SUBSYS(STC,EXITS(IEFU29,IEFU83,IEFU84,IEFU85,IEFACTRT))
./ ADD NAME=BPXPRM00
/* Z/OS UNIX PARAMETERS - ALL LPARS                                  */
MAXPROCSYS(2000)
MAXPROCUSER(250)
MAXUIDS(500)
MAXFILEPROC(65535)
MAXPTYS(800)
MAXTHREADTASKS(1000)
MAXTHREADS(2000)
MAXCPUTIME(2147483647)
MAXASSIZE(2147483647)
MAXMMAPAREA(40960)
MAXSHAREPAGES(131072)
IPCMSGNIDS(500)
IPCSEMNIDS(500)
IPCSHMNIDS(500)
IPCSHMMPAGES(524287)
CTRACE(CTIBPX00)
STEPLIBLIST('/etc/steplib')
SUPERUSER(BPXROOT)
FILESYSTYPE TYPE(ZFS) ENTRYPOINT(IOEFSCM) ASNAME(ZFS)
FILESYSTYPE TYPE(TFS) ENTRYPOINT(BPXTFS)
FILESYSTYPE TYPE(UDS) ENTRYPOINT(BPXTUINT)
NETWORK DOMAINNAME(AF_UNIX) DOMAINNUMBER(1) MAXSOCKETS(2000) TYPE(UDS)
FILESYSTYPE TYPE(INET) ENTRYPOINT(EZBPFINI)
NETWORK DOMAINNAME(AF_INET) DOMAINNUMBER(2) MAXSOCKETS(64000)
        TYPE(INET)
VERSION('&SYSR1')
SYSPLEX(YES)
ROOT FILESYSTEM('OMVS.SYSPLEX.ROOT') TYPE(ZFS) MODE(RDWR)
MOUNT FILESYSTEM('OMVS.&SYSR1..VERSION') TYPE(ZFS) MODE(READ)
      MOUNTPOINT('/$VERSION')
MOUNT FILESYSTEM('OMVS.&SYSNAME..ETC') TYPE(ZFS) MODE(RDWR)
      MOUNTPOINT('/&SYSNAME./etc') UNMOUNT
MOUNT FILESYSTEM('OMVS.&SYSNAME..VAR') TYPE(ZFS) MODE(RDWR)
      MOUNTPOINT('/&SYSNAME./var') UNMOUNT
./ ADD NAME=CEEPRM00
/* LANGUAGE ENVIRONMENT INSTALLATION DEFAULTS                        */
CEEDOPT(ALL31(ON),
        HEAP(32K,32K,ANYWHERE,KEEP,8K,4K),
        STACK(128K,128K,ANYWHERE,KEEP,512K,128K),
        STORAGE(NONE,NONE,NONE,0K),
        TERMTHDACT(UADUMP,,96),
        TRAP(ON,SPIE),
        XPLINK(OFF))
CEECOPT(ALL31(ON),
        STACK(4K,4080,ANYWHERE,KEEP,4K,4080),
        TERMTHDACT(QUIET,CESE,96),
        XPLINK(OFF))
./ ADD NAME=JES2PARM
/* JES2 INITIALIZATION - BGFMAS (SYSA,SYSB) AND SYST                 */
CKPTDEF  CKPT1=(STR=JES2CKPT1,INUSE=YES,VOLATILE=YES),
         CKPT2=(DSN=SYS1.JESCKPT2,VOLSER=ZBCKP2,INUSE=YES),
         MODE=DUPLEX,DUPLEX=ON
SPOOLDEF BUFSIZE=3992,DSNAME=SYS1.HASPACE,SPOOLNUM=64,TGSPACE=(MAX=65012),
         TRKCELL=3,VOLUME=ZBSPL
MASDEF   SHARED=CHECK,OWNMEMB=&SYSNAME,RESTART=YES,DORMANCY=(5,100)
JOBDEF   JCLERR=NO,JNUMWARN=80,JOBNUM=9000,PRTYJECL=YES,RANGE=(1,99999)
OUTDEF   JOENUM=40000,JOEWARN=80,STDFORM=STD,USERSET=NO
JOBCLASS(A) COMMAND=DISPLAY,MODE=WLM,SCHENV=
JOBCLASS(P) COMMAND=DISPLAY,MODE=WLM,PROCLIB=00
JOBCLASS(S) COMMAND=EXECUTE,MODE=JES,TIME=(1440,00)
LOADMOD(BGFEXT) STORAGE=PVT    /* FROM SYSP.JES2.EXITLIB             */
EXIT(5)  ROUTINES=(BGFX05),STATUS=ENABLED,TRACE=NO  /* COMMANDS      */
EXIT(6)  ROUTINES=(BGFX06),STATUS=ENABLED,TRACE=NO  /* ACCOUNT CHECK */
NJEDEF   NODENUM=10,OWNNODE=1
NODE(1)  NAME=BGFPROD
NODE(2)  NAME=BGFTEST
./ ADD NAME=ARCCMD00
/* DFSMSHSM STARTUP - HOST 1 ON SYSA, HOST 2 ON SYSB, HOST 3 ON SYST */
/* CHG0036410 02/12/23 G JAMES  RECYCLE PATCH                        */
/* CHG0045530 02/02/25 G JAMES  MAXRECYCLETASKS 4                    */
AUTH GJAMES   DATABASEAUTHORITY(CONTROL)
AUTH WBRADLEY DATABASEAUTHORITY(CONTROL)
SETSYS JES2
SETSYS TAPEUTILIZATION(UNITTYPE(VTS1) PERCENTFULL(97))
SETSYS CDSVERSIONBACKUP(DATAMOVER(DSS) BACKUPCOPIES(7) -
       BACKUPDEVICECATEGORY(DASD))
SETSYS COMPACT(DASDMIGRATE TAPEMIGRATE DASDBACKUP)
SETSYS DAYS(5)
SETSYS MIGRATIONLEVEL1DAYS(21)
SETSYS PRIMARYSPMGMTSTART(0200 0500)
SETSYS SECONDARYSPMGMTSTART(0515 0700)
SETSYS AUTOBACKUPSTART(2130 2230 2359)
SETSYS MAXMIGRATIONTASKS(4)
SETSYS MAXRECALLTASKS(10)
SETSYS MAXRECYCLETASKS(4)
SETSYS RECYCLEPERCENT(25)
SETSYS PARTIALTAPE(REUSE)
SETSYS SYSOUT(CLASS(H))
SETSYS SMF(240)
/* RELEASE CONNECTED SETS DURING RECYCLE                             */
PATCH .MCVT.+3D7 BITS(.......1)
/* LIMIT ABARS MESSAGES ON THE CONSOLE                               */
PATCH .MCVT.+297 BITS(..1.....)
ADDVOL ZBML11 UNIT(3390) MIGRATION(MIGRATIONLEVEL1 NOSMALLDATASETPACKING)
ADDVOL ZBML12 UNIT(3390) MIGRATION(MIGRATIONLEVEL1 NOSMALLDATASETPACKING)
./ ADD NAME=PROFTCP
; TCP/IP PROFILE - STACK TCPIP - ALL LPARS
; CHG0043377 07/21/24 L NICHOLS  AT-TLS FOR TN3270 AND FTP
; CHG0046902 06/08/25 L NICHOLS  SECOND OSA
ARPAGE 20
DATASETPREFIX TCPIP
GLOBALCONFIG NOTCPIPSTATISTICS
             ECSALIMIT 0M
             POOLLIMIT 0M
             EXPLICITBINDPORTRANGE 5000 256
IPCONFIG DATAGRAMFWD PATHMTUDISCOVERY SYSPLEXROUTING
TCPCONFIG RESTRICTLOWPORTS TTLS
          TCPSENDBFRSIZE 65536
          TCPRCVBUFRSIZE 65536
          FINWAIT2TIME 60
UDPCONFIG RESTRICTLOWPORTS NOUDPQUEUELIMIT
SMFCONFIG TYPE119 TCPIPSTATISTICS FTPCLIENT TN3270CLIENT
AUTOLOG 5
   FTPD JOBNAME FTPD1
   PAGENT
ENDAUTOLOG
PORT
   20 TCP OMVS NOAUTOLOG
   21 TCP FTPD1
   22 TCP SSHD* NOAUTOLOG
   23 TCP TN3270
  992 TCP TN3270
 1414 TCP MQPACHIN
 3000 TCP CICSPTS1
 5040 TCP DB2PDIST
INTERFACE OSA1A DEFINE IPAQENET PORTNAME OSA1A
   IPADDR &IPA1./24 MTU 1492 VMAC ROUTEALL SOURCEVIPAINT VIPA1
INTERFACE OSA1B DEFINE IPAQENET PORTNAME OSA1B
   IPADDR &IPA2./24 MTU 1492 VMAC ROUTEALL SOURCEVIPAINT VIPA1
INTERFACE VIPA1 DEFINE VIRTUAL IPADDR &VIP1.
BEGINROUTES
   ROUTE &NET1./24 = OSA1A MTU 1492
   ROUTE &NET1./24 = OSA1B MTU 1492
   ROUTE DEFAULT &GWY1. OSA1A MTU 1492
   ROUTE DEFAULT &GWY1. OSA1B MTU 1492
ENDROUTES
START OSA1A
START OSA1B
./ ADD NAME=BGFAUT01
* NETVIEW AUTOMATION TABLE - SYSTEM MESSAGES
* CHG0040118 11/05/23 T VALDEZ  JES2 SPOOL PAGING
* CHG0046902 06/08/25 T VALDEZ  OSA RECOVERY
*
IF MSGID = '$HASP050' THEN
   EXEC(CMD('BGFRES') ROUTE(ONE AUTO1)) DISPLAY(Y) NETLOG(Y);
IF MSGID = '$HASP355' THEN
   EXEC(CMD('BGFPAGE SPOOLFULL') ROUTE(ONE AUTO1)) DISPLAY(Y);
IF MSGID = 'IEA404A' THEN
   EXEC(CMD('BGFPAGE WTOBUF') ROUTE(ONE AUTO1)) DISPLAY(Y);
IF MSGID = 'IRA100E' THEN
   EXEC(CMD('BGFPAGE SQASHORT') ROUTE(ONE AUTO1)) DISPLAY(Y);
IF MSGID = 'IXC101I' THEN
   EXEC(CMD('BGFPAGE SYSPART') ROUTE(ONE AUTO1)) DISPLAY(Y);
IF MSGID = 'IXC402D' THEN
   EXEC(CMD('BGFPAGE XCFREPLY') ROUTE(ONE AUTO1)) DISPLAY(Y) HOLD(Y);
*
* OSA INTERFACE DOWN - TRY A RESTART, THEN PAGE NETWORK ON CALL
*
IF MSGID = 'EZZ4341I' & TOKEN(6) = 'OSA1A' THEN
   EXEC(CMD('BGFOSA RESTART OSA1A') ROUTE(ONE AUTO1)) DISPLAY(Y);
IF MSGID = 'EZZ4341I' & TOKEN(6) = 'OSA1B' THEN
   EXEC(CMD('BGFOSA RESTART OSA1B') ROUTE(ONE AUTO1)) DISPLAY(Y);
*
* OSA INTERFACE UP - CLEAR THE ALERT
*
IF MSGID = 'EZZ4340I' & TOKEN(6) = 'OSA1A' THEN
   EXEC(CMD('BGFOSA CLEAR OSA1A') ROUTE(ONE AUTO1)) DISPLAY(N);
IF MSGID = 'EZZ4340I' & TOKEN(6) = 'OSA1B' THEN
   EXEC(CMD('BGFOSA CLEAR OSA1B') ROUTE(ONE AUTO1)) DISPLAY(N);
*
IF MSGID = 'ARC0027I' THEN
   EXEC(CMD('BGFPAGE HSMCDS') ROUTE(ONE AUTO1)) DISPLAY(Y);
ALWAYS DISPLAY(Y) NETLOG(Y) CONTINUE(Y);
./ ENDUP
```
