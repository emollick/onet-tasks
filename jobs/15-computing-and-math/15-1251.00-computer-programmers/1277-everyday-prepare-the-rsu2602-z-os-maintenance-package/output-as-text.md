# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RSU2602.jcl

[Open the file](output/RSU2602.jcl) · JCL file, 6 KB

```
//RSU2602B JOB (SYSP,0100),'RSU2602 BACKUP',CLASS=S,MSGCLASS=H,
//         NOTIFY=&SYSUID,REGION=0M
//*--------------------------------------------------------------------*
//* RSU2602  JOB 1 OF 4  BACK UP SET 2 BEFORE APPLY       CHG0049317   *
//* TARGET ZONE TZNRB2, DISTRIBUTION ZONE, SMPSCDS, VOLUME ZBRES2      *
//* EXPECT RC=0. SUBMIT THE JOBS ONE AT A TIME, IN THIS ORDER.         *
//*--------------------------------------------------------------------*
//DUMPCSI  EXEC PGM=ADRDSSU
//SYSPRINT DD SYSOUT=*
//OUT      DD DSN=SMPE.BKUP.RSU2602.TZNRB2,DISP=(NEW,CATLG,DELETE),
//         UNIT=VTS1,LABEL=(1,SL),RETPD=180
//SYSIN    DD *
  DUMP DATASET(INCLUDE(SMPE.ZOS25.TZNRB2.CSI -
                       SMPE.ZOS25.DZNB25.CSI -
                       SMPE.ZOS25.TZNRB2.SMPSCDS)) -
       OUTDDNAME(OUT) SPHERE SHARE TOL(ENQF) OPTIMIZE(4)
/*
//DUMPRES  EXEC PGM=ADRDSSU,COND=(0,NE)
//SYSPRINT DD SYSOUT=*
//DASD     DD UNIT=3390,VOL=SER=ZBRES2,DISP=SHR
//OUT      DD DSN=SMPE.BKUP.RSU2602.ZBRES2,DISP=(NEW,CATLG,DELETE),
//         UNIT=VTS1,LABEL=(1,SL),RETPD=180
//SYSIN    DD *
  DUMP FULL INDDNAME(DASD) OUTDDNAME(OUT) -
       ALLDATA(*) ALLEXCP OPTIMIZE(4)
/*
//RSU2602D JOB (SYSP,0100),'RSU2602 ALLOC LIBS',CLASS=S,MSGCLASS=H,
//         NOTIFY=&SYSUID,REGION=0M
//*--------------------------------------------------------------------*
//* RSU2602  JOB 2 OF 4  NEW LIBRARIES FOR UJ97222        CHG0049317   *
//* SYS1.SERBJSN ON ZBRES2, DDDEF IN TZNRB2                            *
//* SYS1.AERBJSN ON ZBDLB1, DDDEF IN TZNRB2 AND DZNB25                 *
//* RUN ONLY AFTER JOB 1 HAS ENDED RC=0. EXPECT RC=0.                  *
//*--------------------------------------------------------------------*
//* SERBJSN IS KEPT, NOT CATALOGED HERE. STEP DEFCAT CATALOGS IT.
//ALLOC    EXEC PGM=IEFBR14
//SERBJSN  DD DSN=SYS1.SERBJSN,DISP=(NEW,KEEP),
//         UNIT=3390,VOL=SER=ZBRES2,SPACE=(TRK,(30,10,20)),
//         DSNTYPE=LIBRARY,
//         DCB=(DSORG=PO,RECFM=VB,LRECL=1028,BLKSIZE=0)
//AERBJSN  DD DSN=SYS1.AERBJSN,DISP=(NEW,CATLG,DELETE),
//         UNIT=3390,VOL=SER=ZBDLB1,SPACE=(TRK,(30,10,20)),
//         DSNTYPE=LIBRARY,
//         DCB=(DSORG=PO,RECFM=VB,LRECL=1028,BLKSIZE=0)
//* ONE CATALOG ENTRY FOR BOTH SETS
//DEFCAT   EXEC PGM=IDCAMS,COND=(0,NE)
//SYSPRINT DD SYSOUT=*
//SYSIN    DD *
  DEFINE NONVSAM(NAME(SYS1.SERBJSN) -
         DEVICETYPES(0000) -
         VOLUMES(******))
/*
//DDDEF    EXEC PGM=GIMSMP,PARM='PROCESS=WAIT',COND=(0,NE)
//SMPCSI   DD DISP=SHR,DSN=SMPE.ZOS25.GLOBAL.CSI
//SMPCNTL  DD *
  SET BOUNDARY(TZNRB2).
  UCLIN.
    ADD DDDEF(SERBJSN)
        DATASET(SYS1.SERBJSN)
        UNIT(3390)
        VOLUME(ZBRES2)
        SHR.
    ADD DDDEF(AERBJSN)
        DATASET(SYS1.AERBJSN)
        UNIT(3390)
        VOLUME(ZBDLB1)
        SHR.
  ENDUCL.
  SET BOUNDARY(DZNB25).
  UCLIN.
    ADD DDDEF(AERBJSN)
        DATASET(SYS1.AERBJSN)
        UNIT(3390)
        VOLUME(ZBDLB1)
        SHR.
  ENDUCL.
/*
//RSU2602C JOB (SYSP,0100),'RSU2602 APPLY CHK',CLASS=S,MSGCLASS=H,
//         NOTIFY=&SYSUID,REGION=0M
//*--------------------------------------------------------------------*
//* RSU2602  JOB 3 OF 4  APPLY CHECK TO TZNRB2            CHG0049317   *
//* RUN ONLY AFTER JOB 2 HAS ENDED RC=0.                               *
//* EXPECT RC=4 OR LOWER. DO NOT RUN JOB 4 IF HIGHER.                  *
//*--------------------------------------------------------------------*
//APPCHK   EXEC PGM=GIMSMP,PARM='PROCESS=WAIT'
//SMPCSI   DD DISP=SHR,DSN=SMPE.ZOS25.GLOBAL.CSI
//SMPCNTL  DD *
  SET BOUNDARY(TZNRB2).
  APPLY CHECK
    PTFS
    SOURCEID(RSU2512,RSU2601,RSU2602,HIPER)
    GROUPEXTEND
    EXCLUDE(
      UJ97381      /* EC: Z15 BUNDLE S97 NEEDED, S83 ACTIVE          */
      UJ97415      /* PE AA68977, NO FIX AVAILABLE                   */
      UJ97448      /* PRE UJ97381 IS EXCLUDED                        */
      UJ97502      /* PRE UJ97415 IS EXCLUDED                        */
      UJ97529      /* IFREQ UJ97502 (HBB77D0) IS EXCLUDED            */
      UO05207      /* PE AH68733, FIX UO05611 NOT RECEIVED           */
      UO05344      /* PRE UO05207 IS EXCLUDED                        */
    )
    BYPASS(HOLDSYSTEM(
      ACTION,AO,DDDEF,DELETE,DEP,DOC,DYNACT,EC,ENH,EXIT,IPL,
      MSGSKEL,MULTSYS,RESTART
    ))
    RETRY(YES)
  .
/*
//RSU2602A JOB (SYSP,0100),'RSU2602 APPLY',CLASS=S,MSGCLASS=H,
//         NOTIFY=&SYSUID,REGION=0M,TYPRUN=HOLD
//*--------------------------------------------------------------------*
//* RSU2602  JOB 4 OF 4  APPLY TO TZNRB2                  CHG0049317   *
//* SAME OPERANDS AS JOB 3. RELEASE ONLY AFTER JOB 3 IS REVIEWED.      *
//* EXPECT RC=4 OR LOWER.                                              *
//*--------------------------------------------------------------------*
//APPLY    EXEC PGM=GIMSMP,PARM='PROCESS=WAIT'
//SMPCSI   DD DISP=SHR,DSN=SMPE.ZOS25.GLOBAL.CSI
//SMPCNTL  DD *
  SET BOUNDARY(TZNRB2).
  APPLY
    PTFS
    SOURCEID(RSU2512,RSU2601,RSU2602,HIPER)
    GROUPEXTEND
    EXCLUDE(
      UJ97381      /* EC: Z15 BUNDLE S97 NEEDED, S83 ACTIVE          */
      UJ97415      /* PE AA68977, NO FIX AVAILABLE                   */
      UJ97448      /* PRE UJ97381 IS EXCLUDED                        */
      UJ97502      /* PRE UJ97415 IS EXCLUDED                        */
      UJ97529      /* IFREQ UJ97502 (HBB77D0) IS EXCLUDED            */
      UO05207      /* PE AH68733, FIX UO05611 NOT RECEIVED           */
      UO05344      /* PRE UO05207 IS EXCLUDED                        */
    )
    BYPASS(HOLDSYSTEM(
      ACTION,AO,DDDEF,DELETE,DEP,DOC,DYNACT,EC,ENH,EXIT,IPL,
      MSGSKEL,MULTSYS,RESTART
    ))
    RETRY(YES)
    COMPRESS(ALL)
  .
/*
```

## RSU2602\_holds.xlsx

[Open the file](output/RSU2602_holds.xlsx) · Excel workbook, 15 KB

**Sheet: Summary**

| RSU2602 hold worksheet - CHG0049317 |   |
|---|---|
| Item | Value |
| Cycle | RSU2602 (RSU2512, RSU2601, RSU2602, HIPER) |
| Set / target zone / volume | Set 2 / TZNRB2 / ZBRES2 |
| Prepared by | W Bradley |
| Prepared on | 2026-03-09 |
| PTFs considered | 60 |
| PTFs excluded | 7 |
| PTFs to apply | 53 |
| System holds on PTFs to apply | 51 |
| of which Applies = Y | 32 |
| of which Applies = N | 19 |
| SYST IPL | 2026-03-22 |
| SYSB / SYSA IPL | 2026-04-12 |
| Members changed | IEASYS00, ARCCMD00, PROFTCP, BGFAUT01 |
| APPLY (jobs B, D, C, A in that order) | 2026-03-12 |
| IPL times | SYST 3/22 06:00, SYSB 4/12 02:00, SYSA 4/12 04:00. All from ZBRES2 with CLPA. |
| Staging the members | Bradley loads all four into SYSP.CHANGE.PEND before 3/22. Valdez copies them to each LPAR just before its IPL. |
| Error holds bypassed | None. UJ97188 (AA68590) is cleared by UJ98112 and UJ97551 (AA68644) by UJ98140, in the same APPLY. |

**Sheet: Holds**

| RSU2602 - system holds on PTFs to apply |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| No. | PTF | FMID | APAR | Hold reason | Applies | What it means here | Action | When | Owner | Member or resource |
| 1 | UJ97018 | HBB77D0 | OA67433 | IPL | Y | WLM | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 2 | UJ97075 | HJE77D0 | OA67522 | EXIT | Y | We run JES2 exits 5 and 6 (BGFX05 and BGFX06, load module BGFEXT). JES2 control blocks they map change size, so the old BGFEXT can stop JES2 from starting. The source stays as it is. EXITLIB is separate for each set, so one run covers all three LPARs and set 1 keeps the old exits. | After RSU2602A has ended RC 4 or lower, and before the SYST IPL on 3/22:<br>1. Submit SYSP.JCL(JESXASM) with the set volume parameter set to ZBRES2. It must use SYS1.SHASMAC on ZBRES2, not on ZBRES1.<br>2. Check that BGFEXT in SYSP.JES2.EXITLIB.ZBRES2 has the new link date, and that … | POST-APPLY | Bradley | BGFEXT in SYSP.JES2.EXITLIB.ZBRES2 |
| 3 | UJ97075 | HJE77D0 | OA67522 | IPL | Y | JES2 | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 4 | UJ97097 | HDZ2250 | OA67399 | ACTION | Y | ARCCMD00 has PATCH .MCVT.+3D7, which we use so that RECYCLE lets go of tape sets. DFSMShsm now does this by itself and uses that bit for something else. With the patch left in, RECYCLE can abend 0C4. The other patch, +297 for ABARS messages, stays. | 1. James: before 3/22, check the new ARCCMD00 in SYSP.CHANGE.PEND. The +3D7 PATCH and its comment are gone; every other command is as it was. Nothing replaces the patch.<br>2. Valdez: just before the IPL of each LPAR, and not earlier, copy ARCCMD00 from SYSP.CHANGE.PEND to<br>SYSP.SYST.PARMLIB (Sun … | PRE-IPL | James, then Valdez | ARCCMD00 |
| 5 | UJ97097 | HDZ2250 | OA67399 | RESTART | Y | DFSMShsm has to be restarted. It starts at every IPL. | No separate restart. Covered by the scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 6 | UJ97121 | HBB77D0 | OA67388 | ACTION | Y | ESQA use goes up by 2 MB plus 16 KB for each address space slot. We have 725 slots (MAXUSER 600 + RSVSTRT 25 + RSVNONR 100).<br>2,048 KB + 725 x 16 KB = 13,648 KB<br>13,648 / 64 = 213.25, so 214 segments<br>1600 + 214 = 1814<br>Without it ESQA spills into ECSA and IRA100E pages early. | 1. Bradley: before 3/22, check the new IEASYS00 in SYSP.CHANGE.PEND. SQA=(16,1600) is now SQA=(16,1814); no other value changed.<br>2. Valdez: just before the IPL of each LPAR, and not earlier, copy IEASYS00 from SYSP.CHANGE.PEND to<br>SYSP.SYST.PARMLIB (Sun 3/22)<br>SYSP.SYSB.PARMLIB (Sun … | PRE-IPL | Bradley, then Valdez | IEASYS00 |
| 7 | UJ97121 | HBB77D0 | OA67388 | IPL | Y | Address space management | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 8 | UJ97169 | HOT77D0 | OA67560 | ACTION | N | Needs MAXASSIZE of 209715200 or more. BPXPRM00 has MAXASSIZE(2147483647). | None | NONE |   |   |
| 9 | UJ97169 | HOT77D0 | OA67560 | IPL | Y | z/OS UNIX kernel | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 10 | UJ97203 | HBB77D0 | OA67602 | DOC | N | D IPLINFO (IEE254I) gets one more line at the end. BGFAUT01 does not act on IEE254I. | None | NONE |   |   |
| 11 | UJ97203 | HBB77D0 | OA67602 | IPL | Y | D IPLINFO command | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 12 | UJ97222 | HRM77D0 | OA67612 | DDDEF | Y | RMF gets a new target library, SYS1.SERBJSN, and a new distribution library, SYS1.AERBJSN. The APPLY fails if they are not there. This holds even though we do not start the RMF Data Portal. | Thu 3/12, after RSU2602B has ended RC=0 and before RSU2602C: run job RSU2602D. All steps must end RC=0. It allocates SYS1.SERBJSN on ZBRES2 and SYS1.AERBJSN on ZBDLB1, and adds the DDDEFs to TZNRB2 (both) and DZNB25 (AERBJSN). | PRE-APPLY | Bradley | SYS1.SERBJSN, SYS1.AERBJSN, TZNRB2, DZNB25 |
| 13 | UJ97235 | HDZ2250 | OA67621 | DELETE | Y | Load module IDCDIX2 is removed from SYS1.LINKLIB and SMP/E RESTORE cannot bring it back. The volume and zone backup is the only way to back this PTF out. | Thu 3/12, before any other job: run job RSU2602B. Both steps must end RC=0. It dumps the zones and SMPSCDS to SMPE.BKUP.RSU2602.TZNRB2 and the volume to SMPE.BKUP.RSU2602.ZBRES2. Tell Bradley when it is done. Nothing else runs until then. | PRE-APPLY | Payne | ZBRES2, TZNRB2, DZNB25, SMPSCDS |
| 14 | UJ97235 | HDZ2250 | OA67621 | IPL | Y | IDCAMS | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 15 | UJ97262 | HJE77D0 | OA67640 | MULTSYS | Y | SYSB and SYSA share one MAS and are at different levels from the SYSB IPL at 02:00 until SYSA is back at about 05:00 on Sun 4/12. No spool migration may run in that time. The ZBSPL3 move is due in April, so it must be kept clear of that window. | Do not enter \$MSPL for ZBSPL3, or for any other volume, until SYSB and SYSA are both up on set 2. If you move ZBSPL3 earlier in April, it must be finished before 02:00 on Sun 4/12.<br>Before the first \$MSPL after the IPLs, enter:<br>RO \*ALL,D IPLINFO<br>\$D MEMBER(\*)<br>Both systems must show … | ALL-UP | James | Spool volume ZBSPL3 |
| 16 | UJ97299 | HDZ2250 | OA67688 | DOC | N | New information message ADR812I from DFSMSdss RELEASE. Return codes stay the same and BGFAUT01 does not act on ADR messages. | None | NONE |   |   |
| 17 | UJ97307 | HCR77D2 | OA67694 | RESTART | Y | ICSF has to be restarted. It comes up with the IPL. | No separate restart. Covered by the scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 18 | UJ97340 | HBB77D0 | OA67719 | ACTION | N | More SMF type 99 data. SMFPRM00 has type 99 in NOTYPE, so we do not record it. | None | NONE |   |   |
| 19 | UJ97340 | HBB77D0 | OA67719 | IPL | Y | WLM | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 20 | UJ97366 | HRF77D0 | OA67744 | DOC | N | One more line in SETROPTS LIST output. No RACF setting changes. | None | NONE |   |   |
| 21 | UJ97395 | HCPT450 | OA67775 | ACTION | Y | System SSL will call two more ICSF services for TLS 1.3. CSFSERV is active with discrete profiles only, and we have none for CSF1HMG and CSF1HMV. Without them TLS 1.3 connections fail (return code 437, ICH408I). All our System SSL user IDs are in group TLSSTC, so one PERMIT for each profile is … | Before the SYST IPL on 3/22, in both RACF databases: once on SYST, and once on SYSB or SYSA. It does no harm at the old level.<br>RDEFINE CSFSERV CSF1HMG UACC(NONE) OWNER(SYSSEC)<br>RDEFINE CSFSERV CSF1HMV UACC(NONE) OWNER(SYSSEC)<br>PERMIT CSF1HMG CLASS(CSFSERV) ID(TLSSTC) ACCESS(READ)<br>PERMIT … | PRE-IPL | Li | RACF, both databases |
| 22 | UJ97420 | HVT6250 | OA67806 | IPL | Y | VTAM | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 23 | UJ97480 | HDZ2250 | OA67845 | ACTION | N | Only for sites that store objects with OAM. We use OAM for the TS7770 library only and have no OAM Db2 tables. | None | NONE |   |   |
| 24 | UJ97543 | HOT77D0 | OA67888 | IPL | Y | z/OS UNIX kernel | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 25 | UJ97551 | HCR77D2 | OA67895 | DYNACT | Y | ICSF. Could be activated without an IPL, but we do not do that for preventive maintenance (MS-014 section 7). | No separate restart. Covered by the scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 26 | UJ97566 | HBB77D0 | OA67902 | AO | N | The layout of IXC585E changes. BGFAUT01 acts on IXC101I and IXC402D only, and no other product acts on messages. | None | NONE |   |   |
| 27 | UJ97577 | HRM77D0 | OA67925 | ACTION | Y | We run RMF Monitor III with VSAM recording. The new level cannot write to data sets made at the old level, and Monitor III ends with ERB446I. They must be deleted and defined again on each LPAR after its IPL, before Monitor III is started. We do not keep old Monitor III data, so there is nothing to … | Do this on one LPAR at a time, after its own IPL. Do not touch the data sets of an LPAR that is still on set 1.<br>1. Valdez: do NOT enter F RMF,START III after the IPL. Wait for Bradley.<br>2. Bradley: under TSO on that LPAR (shown for SYST; on SYSB and SYSA use that name in place of … | POST-IPL | Bradley, then Valdez | SYSP.RMF.&amp;SYSNAME..MON3.DS1, .DS2, .DS3 |
| 28 | UJ97588 | HBB77D0 | OA67935 | IPL | Y | XCF | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 29 | UJ97588 | HBB77D0 | OA67935 | MULTSYS | Y | A new XCF option, BCPIIRET, comes switched off. SYSB and SYSA can run at mixed levels as long as it stays off. We run XCF options at IBM defaults, so nothing turns it on for us. | Do not enter SETXCF FUNCTIONS,ENABLE=BCPIIRET and do not add BCPIIRET to COUPLE00 until SYSB and SYSA are both up on set 2 (about 05:00 on Sun 4/12). After that leave it off. Turning it on needs its own change. | ALL-UP | Bradley | COUPLE00 (no change) |
| 30 | UJ97595 | HJE77D0 | OA67944 | DOC | N | New field in \$HASP893 during a spool migration. BGFAUT01 does not act on \$HASP893. | None | NONE |   |   |
| 31 | UJ97631 | HBB77D0 | OA67990 | MSGSKEL | N | MMS is not used. Messages are English only. | None | NONE |   |   |
| 32 | UJ97640 | HVT6250 | OA68001 | DOC | N | New report IDs in the D NET,STATS display. The ones we have today do not change. | None | NONE |   |   |
| 33 | UJ97655 | HRF77D0 | OA68010 | IPL | Y | RACF | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 34 | UJ97667 | HDZ2250 | OA68022 | IPL | Y | DFSMShsm | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 35 | UJ97702 | HBB77D0 | OA68066 | EC | N | Needs z15 bundle S76 or higher at Driver D41C. Ours is at D41C with S83, active since 10/19/2025. | None | NONE |   |   |
| 36 | UJ97702 | HBB77D0 | OA68066 | IPL | Y | IOS | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 37 | UJ97724 | HDZ2250 | OA68090 | ENH | N | New filter on the D SMS,SG display. Nothing changes unless it is used. | None | NONE |   |   |
| 38 | UJ98112 | HDZ2250 | OA68590 | IPL | Y | PDSE. This PTF is the fix for the error hold on UJ97188. | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 39 | UJ98140 | HCR77D2 | OA68644 | DOC | N | New status text in CSFM668I. BGFAUT01 does not act on CSFM668I. | None | NONE |   |   |
| 40 | UJ98140 | HCR77D2 | OA68644 | IPL | Y | ICSF. This PTF is the fix for the error hold on UJ97551. | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 41 | UO05151 | HIP6250 | PH67864 | ACTION | Y | The TCP/IP default for zERT discovery goes from off to on. PROFTCP codes neither, so it would come on by itself and use more storage and CPU. NOZERT is now coded to keep today's behavior. | 1. Nichols: before 3/22, check the new PROFTCP in SYSP.CHANGE.PEND. NOZERT is added to GLOBALCONFIG; no other statement changed.<br>2. Valdez: just before the IPL of each LPAR, and not earlier, copy PROFTCP from SYSP.CHANGE.PEND to<br>SYSP.SYST.TCPPARMS (Sun 3/22)<br>SYSP.SYSB.TCPPARMS (Sun … | PRE-IPL | Nichols, then Valdez | PROFTCP |
| 42 | UO05151 | HIP6250 | PH67864 | RESTART | Y | The TCP/IP stack has to be restarted. It comes up with the IPL. | No separate restart. Covered by the scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 43 | UO05177 | HQX77D0 | PH67899 | ACTION | N | New SDSF panel ESQA needs a profile. ISFCMD.ODSP.\*\* with UACC(NONE) already covers it, with READ for SYSPROG and OPER. | None | NONE |   |   |
| 44 | UO05233 | HLE77D0 | PH67991 | ACTION | N | Only for sites with XPLINK(ON) as the default. CEEPRM00 has XPLINK(OFF) in both CEEDOPT and CEECOPT. | None | NONE |   |   |
| 45 | UO05290 | HIP6250 | PH68102 | AO | Y | EZZ4341I gets the TCP/IP job name as its second word, so the interface name moves from word 6 to word 7. BGFAUT01 looks for OSA1A and OSA1B in word 6. Left alone, the automatic OSA restart would stop working with no warning. EZZ4340I (interface up) does not change. | 1. Before 3/22, check the new BGFAUT01 in SYSP.CHANGE.PEND. The two EZZ4341I tests now use TOKEN(7). The two EZZ4340I tests stay at TOKEN(6).<br>2. Just before the IPL of each LPAR, and not earlier, copy BGFAUT01 from SYSP.CHANGE.PEND to<br>SYSP.SYST.DSIPARM (Sun 3/22)<br>SYSP.SYSB.DSIPARM (Sun … | PRE-IPL | Valdez | BGFAUT01 |
| 46 | UO05318 | HQX77D0 | PH68140 | MSGSKEL | N | MMS is not used. Messages are English only. | None | NONE |   |   |
| 47 | UO05377 | HIP6250 | PH68215 | ACTION | N | Only for sites that run IKED or NSSD. We run neither. VPN is on the network firewalls. | None | NONE |   |   |
| 48 | UO05398 | HLE77D0 | PH68244 | IPL | Y | LE modules in LPA | Scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |
| 49 | UO05420 | HIP6250 | PH68290 | DEP | N | CICS V6R1 needs UO03877 first. It has been on SYSA and SYST since 11/16/2025. SYSB has no CICS. | None | NONE |   |   |
| 50 | UO05441 | HQX77D0 | PH68310 | ENH | N | New SDSF REXX variable. Nothing changes unless it is set. | None | NONE |   |   |
| 51 | UO05460 | HIP6250 | PH68333 | DYNACT | Y | TCP/IP. Could be activated without an IPL, but we do not do that for preventive maintenance (MS-014 section 7). | No separate restart. Covered by the scheduled IPL from ZBRES2: SYST 3/22, SYSB and SYSA 4/12 | AT-IPL | Valdez |   |

**Sheet: Excluded**

| RSU2602 - PTFs excluded |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PTF | FMID | APAR | Root cause PTF | Why it is excluded | What releases it | Status |
| UJ97381 | HDZ2250 | OA67760 | UJ97381 | EC hold. Needs z15 bundle S97 active before the first IPL. Ours is at S83, and the next CE visit is Sun 04/19/2026, after all three IPLs. Not having zHyperLink does not help us: VSAM reads can fail either way. | Bundle S97 or higher active. S99 is planned for 04/19/2026. Apply next cycle. | OPEN |
| UJ97415 | HBB77D0 | OA67801 | UJ97415 | PE. Error hold AA68977 (SYMP SYS, DAL). HOLDDATA names no fix. | A fix for AA68977. Receive it, apply both together. | OPEN |
| UJ97448 | HDZ2250 | OA67822 | UJ97381 | Needs UJ97381 (PRE), which is excluded. | Goes on with UJ97381, next cycle. | OPEN |
| UJ97502 | HBB77D0 | OA67866 | UJ97415 | Needs UJ97415 (PRE), which is excluded. | Goes on with UJ97415. | OPEN |
| UJ97529 | HRF77D0 | OA67877 | UJ97415 | Needs UJ97502 because HBB77D0 is installed (IFREQ), and UJ97502 needs UJ97415. Both are excluded. | Goes on with UJ97415 and UJ97502. | OPEN |
| UO05207 | HIP6250 | PH67940 | UO05207 | PE. Error hold AH68733 (SYMP PRF, SYS). Fix UO05611 was not in our global zone when service was frozen. | Receive UO05611 next cycle, apply both together. | OPEN |
| UO05344 | HIP6250 | PH68170 | UO05207 | Needs UO05207 (PRE), which is excluded. | Goes on with UO05207 and UO05611, next cycle. | OPEN |

## RSU2602\_members.txt

[Open the file](output/RSU2602_members.txt) · text, 5 KB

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
SQA=(16,1814),         CHG0049317 03/09/26 WB WAS (16,1600)
SSN=00,
SVC=00,
VAL=00,
VIODSN=IGNORE
./ ADD NAME=ARCCMD00
/* DFSMSHSM STARTUP - HOST 1 ON SYSA, HOST 2 ON SYSB, HOST 3 ON SYST */
/* CHG0036410 02/12/23 G JAMES  RECYCLE PATCH                        */
/* CHG0045530 02/02/25 G JAMES  MAXRECYCLETASKS 4                    */
/* CHG0049317 03/09/26 WB  MCVT+3D7 PATCH REMOVED, UJ97097           */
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
/* LIMIT ABARS MESSAGES ON THE CONSOLE                               */
PATCH .MCVT.+297 BITS(..1.....)
ADDVOL ZBML11 UNIT(3390) MIGRATION(MIGRATIONLEVEL1 NOSMALLDATASETPACKING)
ADDVOL ZBML12 UNIT(3390) MIGRATION(MIGRATIONLEVEL1 NOSMALLDATASETPACKING)
./ ADD NAME=PROFTCP
; TCP/IP PROFILE - STACK TCPIP - ALL LPARS
; CHG0043377 07/21/24 L NICHOLS  AT-TLS FOR TN3270 AND FTP
; CHG0046902 06/08/25 L NICHOLS  SECOND OSA
; CHG0049317 03/09/26 WB  NOZERT CODED, UO05151 CHANGES THE DEFAULT
ARPAGE 20
DATASETPREFIX TCPIP
GLOBALCONFIG NOTCPIPSTATISTICS
             ECSALIMIT 0M
             POOLLIMIT 0M
             EXPLICITBINDPORTRANGE 5000 256
             NOZERT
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
* CHG0049317 03/09/26 WB  EZZ4341I INTERFACE IS TOKEN 7, UO05290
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
IF MSGID = 'EZZ4341I' & TOKEN(7) = 'OSA1A' THEN
   EXEC(CMD('BGFOSA RESTART OSA1A') ROUTE(ONE AUTO1)) DISPLAY(Y);
IF MSGID = 'EZZ4341I' & TOKEN(7) = 'OSA1B' THEN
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
