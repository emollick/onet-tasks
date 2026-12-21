# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_SB-84-017\_database\_changes.pdf

[Open the file](inputs/Corvane_SB-84-017_database_changes.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Corvane Laboratory Systems   Support Bulletin SB-84-017, issue 3
Page 1
Customer changes to the QLab database
Support Bulletin SB-84-017, issue 3. QLab 8.2 to 8.4 on Oracle Database 19c. 9 February 2026.
1. Purpose
This bulletin says which changes a customer may make to the QLAB schema and stay within the support
agreement. Changes not listed as supported need written approval from Corvane Support before they go
into production. Objects in your own schemas are yours and are not covered here.
2. Supported and unsupported changes
Change
Supported
Notes
New indexes on QLAB tables,
including function-based indexes
Yes
Name them so that they cannot clash with ours. An
upgrade may drop and rebuild a table; you must put your
indexes back.
Dropping indexes
Yes, if ours is
not affected
SAMPLE_PK, SAMPLE_NO_UK, SAMPLE_IX1,
SAMPLE_IX2, LAB_RESULT_PK and
LAB_RESULT_IX1 must exist. They may be rebuilt, with
any storage or partitioning attributes, on the same
columns.
Partitioning SAMPLE,
LAB_RESULT or PRINT_LOG
Yes
The table may be rebuilt in place or by copy. Table
name, column names, column order, data types and
constraint names must come out the same.
Adding, dropping or retyping
columns
No
Includes virtual and invisible columns. The loader inserts
whole rows by position.
Changing primary, unique or
foreign keys
No
Includes key columns and constraint state.
LAB_RESULT_SAMPLE_FK is checked at commit by
design.
Triggers on QLAB tables
No
They run inside the loader transaction. We have had
batch failures at other sites.
Materialized view logs on QLAB
tables
Yes
Allow for the extra insert on each change.
Changing QLAB packages or views
No
Upgrades overwrite them.
Direct inserts, updates or deletes
on LAB_RESULT by customer
code
No
Use QLAB_RESULT_API. Disposal of expired results by
the customer is allowed under section 4.
3. Session settings
QLab expects lot numbers, sample numbers and codes to match without regard to case. The installer
creates the logon trigger QLAB_NLS_LOGON for this. Any session that runs the QLab client or calls a
QLab package must keep NLS_COMP=LINGUISTIC and NLS_SORT=BINARY_CI. Do not disable the
trigger. A session that does neither may set these as it likes after logon.

--- page 2 of 2 ---
Corvane Laboratory Systems   Support Bulletin SB-84-017, issue 3
Page 2
4. Disposal of expired results
QLab 8.4 has no disposal function of its own. You may delete, truncate or drop expired results from
LAB_RESULT with your own code. Leave the SAMPLE rows in place; the client shows a sample with no
results as "results archived". The QLab client must be able to open any sample while disposal is running,
and no index may be left in an unusable state, since the client stops with ORA-01502.
5. Outages
The loaders tolerate an outage of the database. Instrument and online files queue on the collector for up
to 24 hours and post in order when the database returns. Stop the loader service before you rename or
replace LAB_RESULT, and recompile the QLAB schema before you start it again.
6. Upgrades
QLab 8.5 is planned for the first quarter of 2027. The installer checks column count, column order and
constraint names on SAMPLE and LAB_RESULT and will stop if they differ from what it expects. Send
the output of qlab_check.sql with any support request that follows a structural change.
Support contact: your usual case portal. Quote the bulletin number.
```

## RS-114\_retention\_rev6.docx

[Open the file](inputs/RS-114_retention_rev6.docx) · Word document, 39 KB

#### 1. What this covers

Results held in QLab, whether typed by an analyst, posted by a laboratory instrument or streamed from the online analysers, and every copy of those results in a company database, including the reporting warehouse. It does not cover paper bench sheets (RS-109) or environmental permits and correspondence (RS-131).

#### 2. Periods

The period is set by the program of the sample the result belongs to.

| **Program** | **Records**                                                        | **Keep for** | **Reason**                                     |
|-------------|--------------------------------------------------------------------|--------------|------------------------------------------------|
| PC          | Process control readings from the online analysers and line checks | 13 months    | Year-on-year comparison by Operations          |
| QC          | Plant quality results                                              | 36 months    | Customer complaint limit in our standard terms |
| EN          | Environmental monitoring, discharge and dust                       | 60 months    | Permit condition plus two years                |
| CR          | Certificate of analysis release results                            | 84 months    | Sales contract, clause 11                      |
| US          | USP and food-contact release results                               | 120 months   | Customer quality agreements                    |
| XP          | Core drilling, deposit and R and D                                 | Permanent    | Reserve estimates                              |

#### 3. How to count

Count from the month the result was entered, not the month of collection. A result is kept through the end of the last full calendar month of its period. A result with a 13-month period entered on any day in January 2025 is kept through 28 February 2026 and may go on 1 March 2026.

Nothing is to be kept beyond its period unless section 4 or 5 applies. Records past their period are to be removed within 45 days.

#### 4. USP campaigns

While a line is running a USP campaign its process control and plant quality results are part of the batch record. They take the US period, not their own. The sample header carries the campaign code. The laboratory sometimes corrects the code after the lot is closed, so the header as it stands on the day of disposal decides.

#### 5. Legal holds

A hold notice from the General Counsel overrides every period in this schedule for the records it names. Holds are listed in the hold register. Check the register before each disposal.

#### 6. Disposal record

Each disposal is recorded with the date, the program, the entry month, the number of results removed, the number in that month that stayed and why, and the name of the person who ran it. The disposal record is itself kept for 10 years.

#### 7. Revision history

| **Rev** | **Date**    | **Change**                                                                                                   |
|---------|-------------|--------------------------------------------------------------------------------------------------------------|
| 4       | 14 Mar 2022 | XP made permanent                                                                                            |
| 5       | 16 Sep 2024 | CR raised from 60 to 84 months                                                                               |
| 6       | 1 Dec 2025  | Section 4 extended from process control to plant quality results. Copies in the warehouse named in section 1 |

## analyte\_limits.csv

[Open the file](inputs/analyte_limits.csv) · CSV table, 1 KB

| ANALYTE\_CODE | ANALYTE\_NAME | DATA\_TYPE | UOM\_CODE | LIMIT\_LOW | LIMIT\_HIGH | DETECTION\_LIMIT | LIMITS\_INCLUSIVE |
|---|---|---|---|---|---|---|---|
| BRT | GE brightness | N | % | 86.0 |   |   | Y |
| MOI | Free moisture | N | % |   | 1.50 |   | Y |
| R325 | +325 mesh residue | N | % |   | 0.30 | 0.01 | Y |
| PH | pH, 20% solids | N |   | 6.0 | 7.5 |   | Y |
| BFV | Brookfield viscosity, 70% solids, 20 rpm | N | cP |   | 400 |   | Y |
| P2UM | Finer than 2 micron | N | % | 80.0 |   |   | Y |
| TIO2 | Titanium dioxide | N | % |   | 1.60 | 0.01 | Y |
| FE2O3 | Iron oxide | N | % |   | 0.90 | 0.01 | Y |
| AS | Arsenic | N | ppm |   | 3 | 1 | Y |
| PB | Lead | N | ppm |   | 10 | 2 | Y |
| TPC | Total aerobic plate count | N | CFU/g |   | 1000 | 10 | Y |
| SOL | Slurry solids | N | % |   |   |   |   |
| TMP | Slurry temperature | N | deg C |   |   |   |   |
| ECOL | E. coli, 10 g | T |   |   |   |   |   |
| COLR | Munsell colour, fired | T |   |   |   |   |   |
| SCRN | Screen used | T |   |   |   |   |   |

## coa\_service\_draft.txt

[Open the file](inputs/coa_service_draft.txt) · text, 3 KB

```
coa-service   branch feature/coa-temp-table   pulled 29-APR-2026 G. Ruiz
=======================================================================

--- src/main/resources/application.yml ---------------------------------
spring:
  datasource:
    url: jdbc:oracle:thin:@//qlabp-db.tcm.local:1521/QLABP
    username: TCM_COA_SVC
    driver-class-name: oracle.jdbc.OracleDriver
    hikari:
      pool-name: coa-pool
      minimum-idle: 8
      maximum-pool-size: 24
      max-lifetime: 1800000
      connection-timeout: 10000
      # auto-commit not set
server:
  port: 8443
coa:
  max-samples-per-certificate: 2500


--- src/main/java/com/tcm/coa/CoaRequestDao.java -----------------------
package com.tcm.coa;

@Repository
public class CoaRequestDao {

    private final DataSource ds;

    public CoaRequestDao(DataSource ds) { this.ds = ds; }

    /** Step 1: put the sample ids in the temp table. */
    public void addSamples(List<Long> sampleIds) throws SQLException {
        try (Connection c = ds.getConnection();
             PreparedStatement ps = c.prepareStatement(
                 "INSERT INTO TCM_APP.COA_REQUEST (SAMPLE_ID, SORT_NO) VALUES (?, ?)")) {
            int n = 0;
            for (Long id : sampleIds) {
                ps.setLong(1, id);
                ps.setInt(2, ++n);
                ps.addBatch();
            }
            ps.executeBatch();
        }
    }

    /** Step 2: open the certificate cursor and map the rows. */
    public List<CoaLine> openCertificate(String user, String certNo) throws SQLException {
        try (Connection c = ds.getConnection();
             CallableStatement cs = c.prepareCall(
                 "{call TCM_APP.TCM_COA_PKG.OPEN_CERTIFICATE(?, ?, ?)}")) {
            cs.setString(1, user);
            cs.setString(2, certNo);
            cs.registerOutParameter(3, OracleTypes.CURSOR);
            cs.execute();
            try (ResultSet rs = (ResultSet) cs.getObject(3)) {
                return CoaLineMapper.mapAll(rs);
            }
        }
    }
}


--- src/main/java/com/tcm/coa/CoaController.java (extract) --------------
    @PostMapping("/certificates/{certNo}/lines")
    public List<CoaLine> lines(@PathVariable String certNo,
                               @RequestBody CoaRequest req,
                               Principal who) throws SQLException {
        dao.addSamples(req.getSampleIds());
        return dao.openCertificate(who.getName(), certNo);
    }


--- note in the pull request --------------------------------------------
GR 29-APR: works from SQL*Plus on QLABT, rows come back in order.
           Have not run it through the service yet.
```

## environment.xlsx

[Open the file](inputs/environment.xlsx) · Excel workbook, 11 KB

**Sheet: databases**

|   | QLABP | QLABP\_STBY | QLABT | QWH |
|---|---|---|---|---|
| Use | QLab production | Standby at the Augusta plant | QLab test | Reporting warehouse |
| Version | 19.22.0.0 | 19.22.0.0 | 19.22.0.0 | 19.22.0.0 |
| Edition | Enterprise Edition | Enterprise Edition | Enterprise Edition | Standard Edition 2 |
| Cores | 8 | 8 | 4 | 4 |
| State | Open | Mounted, redo apply on | Open | Open |
| Copy of LAB\_RESULT | Master | Physical standby | Master, refreshed from QLABP 2 May 2026 | QWH.LAB\_RESULT\_COPY, same columns, heap table, PK on RESULT\_ID |
| Database link |   |   |   | QWH reads QLABP over link QLABP\_RO as QLAB\_RO |

**Sheet: licences**

| Product | QLABP and standby | QLABT | QWH |
|---|---|---|---|
| Partitioning | Licensed | Licensed | No |
| Diagnostics and Tuning Packs | Licensed | Licensed | No |
| Advanced Compression | No | No | No |
| Active Data Guard | No | No | No |
| Real Application Clusters | No | No | No |
| GoldenGate | No | No | No |
| No licence spend is approved for 2026. |   |   |   |

**Sheet: parameters**

| Parameter | QLABP | Remark |
|---|---|---|
| compatible | 19.0.0 |   |
| db\_block\_size | 8192 |   |
| nls\_comp (instance) | BINARY | See logon trigger |
| nls\_sort (instance) | BINARY | See logon trigger |
| nls\_territory | AMERICA |   |
| FORCE\_LOGGING | YES | Set when the standby was built |
| cursor\_sharing | EXACT |   |
| undo\_retention | 10800 |   |
| undo tablespace | 60 GB fixed |   |
| temp\_undo\_enabled | FALSE |   |
| global\_temp\_table\_stats | SESSION | Default preference |
| recyclebin | ON |   |
| job\_queue\_processes | 40 |   |
| dbtimezone | +00:00 |   |
| Server time zone | America/New\_York | SYSDATE follows it |

**Sheet: storage**

| Segment | Type | Size GB | Note |
|---|---|---|---|
| QLAB.LAB\_RESULT | TABLE | 46.2 | NUM\_ROWS 525,202,457 at 30 Apr 2026 |
| QLAB.LAB\_RESULT\_PK | INDEX | 11.3 |   |
| QLAB.LAB\_RESULT\_IX1 | INDEX | 10.7 |   |
| QLAB.LAB\_RESULT\_IX2 | INDEX | 16.4 |   |
| QLAB.LAB\_RESULT\_IX3 | INDEX | 12.7 |   |
| QLAB.LAB\_RESULT\_IX4 | INDEX | 9.1 | BATCH\_ID is null on hand entry |
| QLAB.LAB\_RESULT\_IX5 | INDEX | 9.4 |   |
| QLAB.SAMPLE | TABLE | 0.5 | NUM\_ROWS 3,104,882 |
| DATA disk group | FREE | 78 | Usable, after mirroring. New disks are in the 2027 budget. |
| RECO disk group | FREE | 210 | Archived logs and flash recovery area |
| TEMP | FREE | 40 |   |
| QWH users tablespace | FREE | 120 |   |

**Sheet: standby\_and\_link**

| Item | Value |
|---|---|
| Protection mode | Maximum Performance, asynchronous redo |
| Circuit | Macon to Augusta, 100 Mbit/s, shared with both plants |
| Share reserved for redo | 30 Mbit/s, enforced on the router |
| Normal redo from QLABP | 1.5 GB per hour, seven-day average, weekends included |
| Redo transport compression | Off |
| Recovery policy DR-02 | Standby never more than 30 minutes behind. Applies to planned work too. |
| Backup | RMAN level 0 Saturday 22:00, level 1 nightly. Finishes before 04:00. |

**Sheet: test\_copy**

| Test copy on QLABT, 5 May 2026, one month of LAB\_RESULT to an empty heap table |   |
|---|---|
| Item | Value |
| Month copied | 2025-09 |
| Rows | 7201719 |
| Method | INSERT /\*+ APPEND \*/ SELECT, serial, force logging on as in production |
| Copy, elapsed | 3 min 05 s |
| Copy, redo MB (1 MB = 1,000,000 bytes) | 670 |
| Build PK and IX1 to IX5, elapsed | 4 min 20 s |
| Build PK and IX1 to IX5, redo MB | 972 |
| New table segment MB | 634 |
| New index segments MB | 954 |
| Remark | QLABT and QLABP are on the same storage array. Only a serial run was timed. |

**Sheet: change\_window**

| Item | Value |
|---|---|
| Window | Sunday 14 June 2026, 06:00 to 12:00 |
| State of plant | All five lines down for the quarterly wash-out. No certificates issued on Sundays. |
| Loader service | Can be stopped for the whole window |
| Next window | Sunday 13 September 2026 |
| People | Gabriel Ruiz on site. Igor Welch for the loaders. Juan Tidwell checks certificates. |
| Feed and warehouse | TCM\_WH\_FEED can be paused for the window |

## lab\_result\_sample.csv

[Open the file](inputs/lab_result_sample.csv) · CSV table, 591 KB

| RESULT\_ID | SAMPLE\_ID | ANALYTE\_CODE | REP\_NO | VALUE\_TEXT | UOM\_CODE | SOURCE\_CODE | INSTRUMENT\_CODE | BATCH\_ID | STATUS | ENTERED\_DT | MODIFIED\_DT | ENTERED\_BY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 690000475 | 41543762 | BRT | 1 | 89.1 | % | LAB | BRT1 | 881319 | A | 2026-01-02 05:02:37 | 2026-01-02 05:02:37 | LOADER |
| 690001351 | 41319766 | PB | 2 | &lt;10 | ppm | LAB | ICP1 | 882283 | A | 2026-01-02 05:07:27 | 2026-01-03 20:06:27 | LOADER |
| 690009289 | 57268926 | BRT | 3 | 88.8 | % | LAB | BRT1 | 882020 | A | 2026-01-02 05:51:16 | 2026-01-02 05:51:16 | LOADER |
| 690012639 | 63490530 | FE2O3 | 1 | 0.67 | % | LAB | XRF2 | 883145 | A | 2026-01-02 06:09:45 | 2026-01-02 06:09:45 | LOADER |
| 690014404 | 57622491 | TPC | 1 | 39 | CFU/g | LAB | MIC1 | 881645 | A | 2026-01-02 06:19:29 | 2026-01-02 06:19:29 | LOADER |
| 690020520 | 57269339 | TIO2 | 2 | 1.48 | % | LAB | XRF1 | 881245 | A | 2026-01-02 06:53:15 | 2026-01-02 06:53:15 | LOADER |
| 690025157 | 41585755 | PB | 2 | &lt;10 | ppm | LAB | ICP1 | 882040 | A | 2026-01-02 07:18:50 | 2026-01-02 07:18:50 | LOADER |
| 690026276 | 41405871 | TPC | 1 | 141 | CFU/g | LAB | MIC1 | 882184 | A | 2026-01-02 07:25:00 | 2026-01-02 07:25:00 | LOADER |
| 690028847 | 41382167 | ECOL | 2 | ABSENT |   | LAB | MIC1 | 881540 | A | 2026-01-02 07:39:12 | 2026-01-02 07:39:12 | LOADER |
| 690029992 | 40224030 | P2UM | 1 | 97.7 | % | LAB | PSD1 | 881202 | R | 2026-01-02 07:45:31 | 2026-01-02 07:45:31 | LOADER |
| 690032787 | 40287644 | TIO2 | 1 | 1.25 | % | LAB | XRF2 | 883006 | R | 2026-01-02 08:00:56 | 2026-01-02 09:10:56 | LOADER |
| 690036940 | 41311809 | SCRN | 2 | 200 |   | LAB | MAN |   | A | 2026-01-02 08:23:52 | 2026-01-02 08:23:52 | jtidwell |
| 690037319 | 57586820 | TIO2 | 2 | 1.31 | % | LAB | XRF2 | 881915 | A | 2026-01-02 08:25:57 | 2026-01-02 08:25:57 | LOADER |
| 690037776 | 57804074 | BFV | 1 | 266 | cP | LAB | VIS1 | 881431 | A | 2026-01-02 08:28:28 | 2026-01-03 04:47:28 | LOADER |
| 690040111 | 40386867 | R325 | 2 | 0.12 | % | LAB | MAN |   | A | 2026-01-02 08:41:22 | 2026-01-02 08:41:22 | jtidwell |
| 690044259 | 40121487 | BFV | 2 | 476 | cP | LAB | MAN |   | A | 2026-01-02 09:04:15 | 2026-01-03 03:27:15 | astallwo |
| 690056904 | 40021929 | P2UM | 1 | 78.6 | % | LAB | PSD1 | 881991 | A | 2026-01-02 10:14:02 | 2026-01-03 22:02:02 | LOADER |
| 690064310 | 40878447 | BFV | 2 | 161 | cP | LAB | VIS1 | 882748 | A | 2026-01-02 10:54:55 | 2026-01-02 10:54:55 | LOADER |
| 690071273 | 57202235 | MOI | 2 | 1.01 | % | LAB | MOB2 | 881888 | A | 2026-01-02 11:33:20 | 2026-01-02 11:33:20 | LOADER |
| 690071790 | 40872486 | FE2O3 | 2 | 0.55 | % | LAB | XRF2 | 881503 | R | 2026-01-02 11:36:11 | 2026-01-02 11:36:11 | LOADER |
| 690084496 | 57529201 | P2UM | 1 | 90.3 | % | LAB | PSD1 | 881661 | A | 2026-01-02 12:46:19 | 2026-01-02 12:46:19 | LOADER |
| 690089435 | 41555102 | TPC | 1 | 472 | CFU/g | LAB | MIC1 | 883025 | A | 2026-01-02 13:13:34 | 2026-01-04 05:17:34 | LOADER |
| 690106973 | 40080692 | TPC | 3 | 481 | CFU/g | LAB | MIC1 | 881929 | A | 2026-01-02 14:50:21 | 2026-01-02 14:50:21 | LOADER |
| 690120467 | 57299826 | R325 | 2 | 0.11 | % | LAB | MAN |   | A | 2026-01-02 16:04:50 | 2026-01-02 16:04:50 | jtidwell |
| 690127816 | 41420019 | P2UM | 3 | 81.0 | % | LAB | PSD1 | 881522 | A | 2026-01-02 16:45:23 | 2026-01-04 11:35:23 | LOADER |
| 690134334 | 63166543 | R325 | 3 | 0.07 | % | LAB | MAN |   | A | 2026-01-02 17:21:21 | 2026-01-02 17:21:21 | jtidwell |
| 690135443 | 57339414 | MOI | 3 | 1.51 | % | LAB | MOB2 | 882847 | A | 2026-01-02 17:27:29 | 2026-01-04 06:28:29 | LOADER |
| 690136797 | 40190519 | BRT | 3 | 86.5 | % | LAB | BRT1 | 882153 | A | 2026-01-02 17:34:57 | 2026-01-04 07:09:57 | LOADER |
| 690147287 | 40062094 | PH | 3 | 7.3 |   | LAB | MAN |   | A | 2026-01-02 18:32:50 | 2026-01-02 18:32:50 | jtidwell |
| 690147309 | 63496637 | PH | 1 | 6.8 |   | LAB | MAN |   | A | 2026-01-02 18:32:58 | 2026-01-02 20:52:58 | jtidwell |
| 690148902 | 41495229 | TIO2 | 2 | 1.25 | % | LAB | XRF1 | 881645 | A | 2026-01-02 18:41:45 | 2026-01-04 05:38:45 | LOADER |
| 690149633 | 41869259 | MOI | 2 | 0.85 | % | LAB | MOB2 | 882450 | A | 2026-01-02 18:45:47 | 2026-01-02 18:45:47 | LOADER |
| 690156173 | 40777018 | PH | 2 | 6.5 |   | LAB | MAN |   | A | 2026-01-02 19:21:53 | 2026-01-02 19:21:53 | jtidwell |
| 690169154 | 57160836 | PB | 3 | 3.8 | ppm | LAB | ICP2 | 883017 | A | 2026-01-02 20:33:31 | 2026-01-04 19:09:31 | LOADER |
| 690170900 | 63482827 | SOL | 1 | 69.7 | % | LAB | MAN |   | A | 2026-01-02 20:43:09 | 2026-01-02 20:43:09 | jtidwell |
| 690173788 | 41108809 | PH | 1 | 6.9 |   | LAB | MAN |   | A | 2026-01-02 20:59:06 | 2026-01-02 20:59:06 | jtidwell |
| 690177359 | 41289060 | BRT | 1 | 88.2 | % | LAB | BRT1 | 882103 | A | 2026-01-02 21:18:48 | 2026-01-02 21:18:48 | LOADER |
| 690187429 | 40042030 | PH | 2 | 6.8 |   | LAB | MAN |   | A | 2026-01-02 22:14:22 | 2026-01-04 16:20:22 | jtidwell |
| 690193932 | 41611064 | BFV | 1 | 311 | cP | LAB | MAN |   | A | 2026-01-02 22:50:16 | 2026-01-02 22:50:16 | jtidwell |
| 690196914 | 40346910 | PH | 2 | 7.0 |   | LAB | MAN |   | P | 2026-01-02 23:06:43 | 2026-01-04 03:58:43 | jtidwell |
| 690199104 | 41798598 | PH | 1 | 6.7 |   | LAB | MAN |   | A | 2026-01-02 23:18:48 | 2026-01-02 23:18:48 | astallwo |
| 690209956 | 57727832 | TPC | 3 | 52 | CFU/g | LAB | MIC1 | 882437 | A | 2026-01-03 00:18:42 | 2026-01-03 00:18:42 | LOADER |
| 690210229 | 40648167 | MOI | 3 | 1.04 | % | LAB | MOB2 | 882323 | A | 2026-01-03 00:20:12 | 2026-01-03 00:20:12 | LOADER |
| 690216164 | 63640475 | FE2O3 | 1 | 0.47 | % | LAB | XRF1 | 882851 | A | 2026-01-03 00:52:57 | 2026-01-03 00:52:57 | LOADER |
| 690217920 | 41392678 | SCRN | 1 | 200 |   | LAB | MAN |   | A | 2026-01-03 01:02:39 | 2026-01-04 13:43:39 | jtidwell |
| 690227461 | 40567539 | FE2O3 | 2 | 0.55 | % | LAB | XRF2 | 881829 | A | 2026-01-03 01:55:18 | 2026-01-04 07:30:18 | LOADER |
| 690241737 | 41051501 | FE2O3 | 1 | 0.45 | % | LAB | XRF2 | 881927 | A | 2026-01-03 03:14:05 | 2026-01-03 03:14:05 | LOADER |
| 690242043 | 41027270 | PH | 3 | 7.3 |   | LAB | MAN |   | A | 2026-01-03 03:15:47 | 2026-01-04 21:16:47 | astallwo |
| 690249604 | 57679241 | P2UM | 1 | 84.4 | % | LAB | PSD1 | 881551 | A | 2026-01-03 03:57:30 | 2026-01-03 03:57:30 | LOADER |
| 690250054 | 57791838 | AS | 1 | &lt;5 | ppm | LAB | ICP1 | 882957 | A | 2026-01-03 03:59:59 | 2026-01-03 21:07:59 | LOADER |
| 690258243 | 57438374 | AS | 2 | 2.3 | ppm | LAB | ICP2 | 881615 | A | 2026-01-03 04:45:11 | 2026-01-03 12:02:11 | LOADER |
| 690259298 | 41442099 | TIO2 | 1 | 1.46 | % | LAB | XRF1 | 881540 | A | 2026-01-03 04:51:00 | 2026-01-03 04:51:00 | LOADER |
| 690265906 | 40723046 | BRT | 2 | 86.9 | % | LAB | BRT1 | 883103 | A | 2026-01-03 05:27:28 | 2026-01-03 05:27:28 | LOADER |
| 690270308 | 57201860 | BRT | 3 | 88.0 | % | LAB | BRT1 | 882124 | A | 2026-01-03 05:51:46 | 2026-01-03 05:51:46 | LOADER |
| 690296963 | 40271528 | FE2O3 | 1 | 0.78 | % | LAB | XRF2 | 882857 | A | 2026-01-03 08:18:52 | 2026-01-03 08:18:52 | LOADER |
| 690301219 | 63783897 | FE2O3 | 2 | 0.68 | % | LAB | XRF2 | 882748 | A | 2026-01-03 08:42:21 | 2026-01-03 08:42:21 | LOADER |
| 690304452 | 40212958 | MOI | 2 | 1.44 | % | LAB | MOB2 | 882139 | A | 2026-01-03 09:00:12 | 2026-01-04 16:34:12 | LOADER |
| 690306174 | 41960436 | P2UM | 2 | 91,7 | % | LAB | PSD2 | 882719 | A | 2026-01-03 09:09:42 | 2026-01-03 09:09:42 | LOADER |
| 690308797 | 40632425 | BRT | 1 | 91.1 | % | LAB | BRT1 | 883057 | A | 2026-01-03 09:24:10 | 2026-01-03 09:24:10 | LOADER |

… (6,181 more rows in the original file)

## legal\_hold\_LH-2026-03.eml

[Open the file](inputs/legal_hold_LH-2026-03.eml) · email, 2 KB

```
From: Nadia Nelson <nnelson@tobesofkeeclay.com>
To: Judith Nguyen <jnguyen@tobesofkeeclay.com>
Cc: Virginia Mason <vmason@tobesofkeeclay.com>, <>
Date: Thu, 23 Apr 2026 15:18:07 -0400
Subject: RE: Legal hold LH-2026-03, coating clay claim

Judith, all,

This widens the hold I sent on 12 March. Discovery in the claim now reaches
the blending stock as well.

Keep every QLab result entered for:

  Line 3, 1 April 2023 through 30 September 2023
  Line 2, 1 July 2023 through 31 August 2023

Every program, online readings included. The readings must stay in QLab and
stay readable there. A backup tape or an export file will not do, because
the other side's expert has asked to query them in place. The hold runs
until I lift it in writing.

Please confirm nothing in these ranges has been removed since 12 March.

Nadia Nelson
General Counsel
Tobesofkee Clay & Minerals Company


-----Original Message-----
From: Judith Nguyen
Sent: Friday, March 13, 2026 8:52 AM
To: Nadia Nelson
Cc: Ann Stallworth
Subject: RE: Legal hold LH-2026-03, coating clay claim

Nadia,

Confirmed. Nothing has ever been purged from QLab, so everything back to
September 2019 is there. I have noted the hold against RS-114.

Judith Nguyen
Records Manager


-----Original Message-----
From: Nadia Nelson
Sent: Thursday, March 12, 2026 4:40 PM
To: Judith Nguyen
Cc: Ann Stallworth
Subject: Legal hold LH-2026-03, coating clay claim

Judith,

A paper customer has filed over viscosity drift in coating clay shipped in
2023. Please hold all QLab results entered for Line 3 from 1 April 2023
through 30 September 2023, whatever their normal retention.

Nadia
```

## qlab\_packages.sql

[Open the file](inputs/qlab_packages.sql) · SQL code, 6 KB

```
-- =====================================================================
-- Packages that read or write LAB_RESULT.   QLABP, extracted 06-MAY-2026
-- Part A  Corvane (schema QLAB)  - read only to us
-- Part B  TCM (schema TCM_APP)   - in production
-- Part C  TCM draft, not deployed (G. Ruiz, 29-APR-2026)
-- =====================================================================

-- ------------------------------ PART A -------------------------------
CREATE OR REPLACE PACKAGE BODY QLAB.QLAB_LOADER_PKG AS
  -- One call per instrument batch. g_files is the list of raw files the
  -- instrument PC has dropped for this batch; large runs arrive as they
  -- finish, so this waits for the end-of-batch marker.
  PROCEDURE post_batch (p_batch_id IN NUMBER, p_instrument IN VARCHAR2) IS
    l_rows  t_result_tab;
    l_hdrs  t_sample_tab;
  BEGIN
    LOOP
      EXIT WHEN end_of_batch(p_batch_id);
      read_next_file(p_batch_id, p_instrument, l_rows, l_hdrs);
      FOR i IN 1 .. l_rows.COUNT LOOP
        l_rows(i).RESULT_ID   := LAB_RESULT_SEQ.NEXTVAL;
        l_rows(i).ENTERED_DT  := SYSDATE;
        l_rows(i).MODIFIED_DT := SYSDATE;
      END LOOP;
      FORALL i IN 1 .. l_rows.COUNT
        INSERT INTO LAB_RESULT VALUES l_rows(i);
    END LOOP;
    -- headers last: the sample sheet is the final file in the batch
    FORALL i IN 1 .. l_hdrs.COUNT
      MERGE INTO SAMPLE s
      USING (SELECT l_hdrs(i).SAMPLE_ID sid FROM dual) d ON (s.SAMPLE_ID = d.sid)
      WHEN NOT MATCHED THEN INSERT
        (SAMPLE_ID, SAMPLE_NO, LOT_NO, PROGRAM_CODE, CAMPAIGN_CODE, LINE_CODE,
         PRODUCT_CODE, COLLECTED_DT, REGISTERED_DT, STATUS, MODIFIED_DT)
      VALUES
        (l_hdrs(i).SAMPLE_ID, l_hdrs(i).SAMPLE_NO, l_hdrs(i).LOT_NO,
         l_hdrs(i).PROGRAM_CODE, l_hdrs(i).CAMPAIGN_CODE, l_hdrs(i).LINE_CODE,
         l_hdrs(i).PRODUCT_CODE, l_hdrs(i).COLLECTED_DT, SYSDATE, 'O', SYSDATE);
    COMMIT;
  END post_batch;

  -- Online analysers: one five-minute file per line, sample already open
  PROCEDURE post_online (p_file IN VARCHAR2) IS
    l_rows  t_result_tab;
  BEGIN
    read_online_file(p_file, l_rows);       -- sets ids, SYSDATE stamps
    FORALL i IN 1 .. l_rows.COUNT
      INSERT INTO LAB_RESULT VALUES l_rows(i);
    COMMIT;
  END post_online;
END QLAB_LOADER_PKG;
/

CREATE OR REPLACE PACKAGE BODY QLAB.QLAB_RESULT_API AS
  PROCEDURE edit_result (p_result_id IN NUMBER, p_value IN VARCHAR2,
                         p_status IN VARCHAR2, p_user IN VARCHAR2) IS
  BEGIN
    UPDATE LAB_RESULT
       SET VALUE_TEXT  = p_value,
           STATUS      = p_status,
           MODIFIED_DT = SYSDATE
     WHERE RESULT_ID   = p_result_id;
    COMMIT;
  END edit_result;

  PROCEDURE cancel_result (p_result_id IN NUMBER, p_user IN VARCHAR2,
                           p_reason IN VARCHAR2) IS
  BEGIN
    INSERT INTO CANCEL_LOG VALUES (p_result_id, p_user, SYSDATE, p_reason);
    DELETE FROM LAB_RESULT WHERE RESULT_ID = p_result_id;
    COMMIT;
  END cancel_result;
END QLAB_RESULT_API;
/

CREATE OR REPLACE PACKAGE BODY QLAB.QLAB_RECALC_PKG AS
  -- Re-applies a calibration curve to results already posted
  PROCEDURE recalc (p_instrument IN VARCHAR2, p_analyte IN VARCHAR2,
                    p_from IN DATE, p_to IN DATE, p_curve IN NUMBER) IS
  BEGIN
    UPDATE LAB_RESULT r
       SET r.VALUE_TEXT = apply_curve(p_curve, r.VALUE_TEXT)
     WHERE r.INSTRUMENT_CODE = p_instrument
       AND r.ANALYTE_CODE    = p_analyte
       AND r.ENTERED_DT     >= p_from
       AND r.ENTERED_DT      < p_to;
    COMMIT;
  END recalc;
END QLAB_RECALC_PKG;
/

CREATE OR REPLACE PACKAGE BODY QLAB.QLAB_AUDIT_PKG AS
  PROCEDURE log_print (p_user IN VARCHAR2, p_doc_type IN VARCHAR2,
                       p_doc_ref IN VARCHAR2) IS
  BEGIN
    INSERT INTO PRINT_LOG VALUES (p_user, p_doc_type, p_doc_ref, SYSDATE);
    COMMIT;
  END log_print;
END QLAB_AUDIT_PKG;
/

-- ------------------------------ PART B -------------------------------
CREATE OR REPLACE PACKAGE BODY TCM_APP.TCM_COA_PKG AS
  -- p_ids is a comma list, up to 1000 sample ids, built by the service
  PROCEDURE open_certificate (p_user IN VARCHAR2, p_cert_no IN VARCHAR2,
                              p_ids  IN CLOB,     p_cur OUT SYS_REFCURSOR) IS
  BEGIN
    QLAB.QLAB_AUDIT_PKG.log_print(p_user, 'COA', p_cert_no);
    OPEN p_cur FOR
      'SELECT s.SAMPLE_NO, s.LOT_NO, r.ANALYTE_CODE, r.REP_NO, r.VALUE_TEXT, r.UOM_CODE '||
      '  FROM QLAB.LAB_RESULT r JOIN QLAB.SAMPLE s ON s.SAMPLE_ID = r.SAMPLE_ID '||
      ' WHERE r.STATUS = ''A'' AND r.SAMPLE_ID IN ('||p_ids||')';
  END open_certificate;
END TCM_COA_PKG;
/

CREATE OR REPLACE PACKAGE BODY TCM_APP.TCM_WH_FEED_PKG AS
  -- Scheduler job TCM_WH_FEED, hourly at 15 past. QWH pulls the staging
  -- table over its database link as soon as this commits, then merges on
  -- RESULT_ID. There is no delete step.
  PROCEDURE run_extract IS
    v_last DATE;
    v_now  DATE := SYSDATE;
  BEGIN
    SELECT LAST_RUN INTO v_last FROM WH_FEED_CONTROL FOR UPDATE;
    DELETE FROM WH_FEED_STAGE;
    INSERT INTO WH_FEED_STAGE
      SELECT * FROM QLAB.LAB_RESULT
       WHERE MODIFIED_DT >  v_last
         AND MODIFIED_DT <= v_now;
    UPDATE WH_FEED_CONTROL SET LAST_RUN = v_now;
    COMMIT;
  END run_extract;
END TCM_WH_FEED_PKG;
/

-- ------------------------------ PART C -------------------------------
-- DRAFT 29-APR-2026 GR. Replaces the literal IN list. The Java side that
-- goes with it is in coa_service_draft.txt.
CREATE GLOBAL TEMPORARY TABLE TCM_APP.COA_REQUEST
 ( SAMPLE_ID  NUMBER(12) NOT NULL,
   SORT_NO    NUMBER(5)
 ) ON COMMIT DELETE ROWS;

CREATE OR REPLACE PACKAGE BODY TCM_APP.TCM_COA_PKG AS
  PROCEDURE open_certificate (p_user IN VARCHAR2, p_cert_no IN VARCHAR2,
                              p_cur OUT SYS_REFCURSOR) IS
  BEGIN
    QLAB.QLAB_AUDIT_PKG.log_print(p_user, 'COA', p_cert_no);
    OPEN p_cur FOR
      SELECT q.SORT_NO, s.SAMPLE_NO, s.LOT_NO, r.ANALYTE_CODE, r.REP_NO,
             r.VALUE_TEXT, r.UOM_CODE
        FROM COA_REQUEST q
        JOIN QLAB.SAMPLE s     ON s.SAMPLE_ID = q.SAMPLE_ID
        JOIN QLAB.LAB_RESULT r ON r.SAMPLE_ID = q.SAMPLE_ID
       WHERE r.STATUS = 'A'
       ORDER BY q.SORT_NO, r.ANALYTE_CODE, r.REP_NO;
  END open_certificate;
END TCM_COA_PKG;
/
```

## qlab\_schema.sql

[Open the file](inputs/qlab_schema.sql) · SQL code, 6 KB

```
-- ---------------------------------------------------------------------
-- QLABP   Oracle Database 19c   DBMS_METADATA extract
-- Taken   06-MAY-2026 16:42   by gruiz
-- Scope   QLAB.SAMPLE, QLAB.LAB_RESULT, QLAB.ANALYTE and what hangs off
--         them; TCM_APP grants; database logon trigger
-- QLAB    = Corvane QLab 8.4 schema (vendor)
-- TCM_APP = our own code
-- ---------------------------------------------------------------------

CREATE TABLE "QLAB"."ANALYTE"
 ( "ANALYTE_CODE"    VARCHAR2(10)  NOT NULL ENABLE,
   "ANALYTE_NAME"    VARCHAR2(80)  NOT NULL ENABLE,
   "DATA_TYPE"       VARCHAR2(1)   NOT NULL ENABLE,
   "UOM_CODE"        VARCHAR2(10),
   "LIMIT_LOW"       NUMBER,
   "LIMIT_HIGH"      NUMBER,
   "DETECTION_LIMIT" NUMBER,
   CONSTRAINT "ANALYTE_PK" PRIMARY KEY ("ANALYTE_CODE") USING INDEX TABLESPACE "QLAB_IDX",
   CONSTRAINT "ANALYTE_TYPE_CK" CHECK (DATA_TYPE IN ('N','T')) ENABLE
 ) TABLESPACE "QLAB_DATA";

CREATE TABLE "QLAB"."SAMPLE"
 ( "SAMPLE_ID"       NUMBER(12)    NOT NULL ENABLE,
   "SAMPLE_NO"       VARCHAR2(20)  NOT NULL ENABLE,
   "LOT_NO"          VARCHAR2(24),
   "PROGRAM_CODE"    VARCHAR2(6)   NOT NULL ENABLE,
   "CAMPAIGN_CODE"   VARCHAR2(6),
   "LINE_CODE"       VARCHAR2(4),
   "PRODUCT_CODE"    VARCHAR2(12),
   "COLLECTED_DT"    DATE,
   "REGISTERED_DT"   DATE          NOT NULL ENABLE,
   "STATUS"          VARCHAR2(1)   NOT NULL ENABLE,
   "MODIFIED_DT"     DATE,
   CONSTRAINT "SAMPLE_PK" PRIMARY KEY ("SAMPLE_ID") USING INDEX TABLESPACE "QLAB_IDX",
   CONSTRAINT "SAMPLE_NO_UK" UNIQUE ("SAMPLE_NO") USING INDEX TABLESPACE "QLAB_IDX"
 ) TABLESPACE "QLAB_DATA";

COMMENT ON COLUMN "QLAB"."SAMPLE"."SAMPLE_ID" IS
 'From pre-printed bar-code label stock held at each line and in the lab. Not in date order.';
COMMENT ON COLUMN "QLAB"."SAMPLE"."PROGRAM_CODE" IS
 'PC process control, QC plant quality, CR certificate release, US USP and food-contact release, EN environmental, XP exploration and R and D';
COMMENT ON COLUMN "QLAB"."SAMPLE"."CAMPAIGN_CODE" IS
 'US when the line was running a USP campaign at collection, otherwise null. Lab may set it after the event.';

CREATE INDEX "QLAB"."SAMPLE_IX1" ON "QLAB"."SAMPLE" ("LOT_NO") TABLESPACE "QLAB_IDX";
CREATE INDEX "QLAB"."SAMPLE_IX2" ON "QLAB"."SAMPLE" ("REGISTERED_DT") TABLESPACE "QLAB_IDX";
-- added by TCM 2024-02-19, GR
CREATE INDEX "TCM_APP"."SAMPLE_XU1" ON "QLAB"."SAMPLE" (UPPER("LOT_NO")) TABLESPACE "QLAB_IDX";

CREATE TABLE "QLAB"."LAB_RESULT"
 ( "RESULT_ID"       NUMBER(15)    NOT NULL ENABLE,
   "SAMPLE_ID"       NUMBER(12)    NOT NULL ENABLE,
   "ANALYTE_CODE"    VARCHAR2(10)  NOT NULL ENABLE,
   "REP_NO"          NUMBER(5)     NOT NULL ENABLE,
   "VALUE_TEXT"      VARCHAR2(60),
   "UOM_CODE"        VARCHAR2(10),
   "SOURCE_CODE"     VARCHAR2(3)   NOT NULL ENABLE,
   "INSTRUMENT_CODE" VARCHAR2(8),
   "BATCH_ID"        NUMBER(12),
   "STATUS"          VARCHAR2(1)   NOT NULL ENABLE,
   "ENTERED_DT"      DATE          NOT NULL ENABLE,
   "MODIFIED_DT"     DATE,
   "ENTERED_BY"      VARCHAR2(30),
   CONSTRAINT "LAB_RESULT_PK" PRIMARY KEY ("RESULT_ID")
     USING INDEX TABLESPACE "QLAB_IDX",
   CONSTRAINT "LAB_RESULT_SAMPLE_FK" FOREIGN KEY ("SAMPLE_ID")
     REFERENCES "QLAB"."SAMPLE" ("SAMPLE_ID")
     DEFERRABLE INITIALLY DEFERRED ENABLE,
   CONSTRAINT "LAB_RESULT_ANALYTE_FK" FOREIGN KEY ("ANALYTE_CODE")
     REFERENCES "QLAB"."ANALYTE" ("ANALYTE_CODE") ENABLE
 ) PCTFREE 10 NOCOMPRESS LOGGING TABLESPACE "QLAB_DATA";

COMMENT ON COLUMN "QLAB"."LAB_RESULT"."VALUE_TEXT" IS
 'Result exactly as reported by the instrument or the analyst.';
COMMENT ON COLUMN "QLAB"."LAB_RESULT"."SOURCE_CODE" IS
 'ONL online analyser, LAB laboratory, EXT outside laboratory. Records where the reading came from, not what it was for.';
COMMENT ON COLUMN "QLAB"."LAB_RESULT"."STATUS" IS
 'P pending review, A approved (loaders approve in-limit results as they post them), R retest ordered';
COMMENT ON COLUMN "QLAB"."LAB_RESULT"."ENTERED_DT" IS
 'Database server time at first insert. Never changed afterwards.';
COMMENT ON COLUMN "QLAB"."LAB_RESULT"."MODIFIED_DT" IS
 'Database server time of insert or of an edit made in the QLab client.';

CREATE INDEX "QLAB"."LAB_RESULT_IX1" ON "QLAB"."LAB_RESULT" ("SAMPLE_ID") TABLESPACE "QLAB_IDX";
-- the next four were added by TCM between 2020 and 2023, not shipped by Corvane
CREATE INDEX "QLAB"."LAB_RESULT_IX2" ON "QLAB"."LAB_RESULT" ("ANALYTE_CODE","ENTERED_DT") TABLESPACE "QLAB_IDX";
CREATE INDEX "QLAB"."LAB_RESULT_IX3" ON "QLAB"."LAB_RESULT" ("MODIFIED_DT") TABLESPACE "QLAB_IDX";
CREATE INDEX "QLAB"."LAB_RESULT_IX4" ON "QLAB"."LAB_RESULT" ("BATCH_ID") TABLESPACE "QLAB_IDX";
CREATE INDEX "QLAB"."LAB_RESULT_IX5" ON "QLAB"."LAB_RESULT" ("STATUS") TABLESPACE "QLAB_IDX";

CREATE SEQUENCE "QLAB"."LAB_RESULT_SEQ" START WITH 1 INCREMENT BY 1 CACHE 1000 NOORDER;

CREATE TABLE "QLAB"."CANCEL_LOG"
 ( "RESULT_ID" NUMBER(15), "CANCELLED_BY" VARCHAR2(30), "CANCELLED_DT" DATE, "REASON" VARCHAR2(200)
 ) TABLESPACE "QLAB_DATA";

CREATE TABLE "QLAB"."PRINT_LOG"
 ( "PRINTED_BY" VARCHAR2(30), "DOC_TYPE" VARCHAR2(10), "DOC_REF" VARCHAR2(40), "PRINTED_DT" DATE
 ) TABLESPACE "QLAB_DATA";

-- grants
GRANT SELECT ON "QLAB"."SAMPLE"     TO "TCM_APP" WITH GRANT OPTION;
GRANT SELECT ON "QLAB"."LAB_RESULT" TO "TCM_APP" WITH GRANT OPTION;
GRANT SELECT ON "QLAB"."ANALYTE"    TO "TCM_APP" WITH GRANT OPTION;
GRANT SELECT ON "QLAB"."LAB_RESULT" TO "QLAB_RO";
GRANT EXECUTE ON "QLAB"."QLAB_AUDIT_PKG" TO "TCM_APP";

-- shipped with QLab 8.4, installed by the Corvane installer
CREATE OR REPLACE TRIGGER "QLAB"."QLAB_NLS_LOGON"
AFTER LOGON ON DATABASE
BEGIN
  IF SYS_CONTEXT('USERENV','SESSION_USER') NOT IN ('SYS','SYSTEM','DBSNMP') THEN
    EXECUTE IMMEDIATE 'ALTER SESSION SET NLS_COMP=LINGUISTIC';
    EXECUTE IMMEDIATE 'ALTER SESSION SET NLS_SORT=BINARY_CI';
  END IF;
END;
/
```

## result\_rows\_by\_month.csv

[Open the file](inputs/result_rows_by_month.csv) · CSV table, 34 KB

| ENTERED\_MONTH | PROGRAM\_CODE | LINE\_CODE | CAMPAIGN\_CODE | ROW\_COUNT |
|---|---|---|---|---|
| 2019-09 | PC | L1 |   | 1370520 |
| 2019-09 | QC | L1 |   | 38948 |
| 2019-09 | CR | L1 |   | 8197 |
| 2019-09 | PC | L2 |   | 1340640 |
| 2019-09 | QC | L2 |   | 35025 |
| 2019-09 | CR | L2 |   | 6151 |
| 2019-09 | PC | L3 |   | 1312200 |
| 2019-09 | QC | L3 |   | 32822 |
| 2019-09 | CR | L3 |   | 6345 |
| 2019-09 | EN |   |   | 5860 |
| 2019-09 | XP |   |   | 7081 |
| 2019-10 | PC | L1 |   | 1520640 |
| 2019-10 | QC | L1 |   | 44371 |
| 2019-10 | CR | L1 |   | 7812 |
| 2019-10 | PC | L2 |   | 1519380 |
| 2019-10 | QC | L2 |   | 42007 |
| 2019-10 | CR | L2 |   | 8080 |
| 2019-10 | PC | L3 |   | 1435860 |
| 2019-10 | QC | L3 |   | 44297 |
| 2019-10 | CR | L3 |   | 7894 |
| 2019-10 | EN |   |   | 6801 |
| 2019-10 | XP |   |   | 3867 |
| 2019-11 | PC | L1 |   | 1326240 |
| 2019-11 | QC | L1 |   | 39716 |
| 2019-11 | CR | L1 |   | 7106 |
| 2019-11 | PC | L2 |   | 1354860 |
| 2019-11 | QC | L2 |   | 36620 |
| 2019-11 | CR | L2 |   | 6590 |
| 2019-11 | PC | L3 |   | 1274040 |
| 2019-11 | QC | L3 |   | 32779 |
| 2019-11 | CR | L3 |   | 7457 |
| 2019-11 | EN |   |   | 7015 |
| 2019-11 | XP |   |   | 26211 |
| 2019-12 | PC | L1 |   | 1327500 |
| 2019-12 | QC | L1 |   | 34902 |
| 2019-12 | CR | L1 |   | 6389 |
| 2019-12 | PC | L2 |   | 1487520 |
| 2019-12 | QC | L2 |   | 40209 |
| 2019-12 | CR | L2 |   | 7754 |
| 2019-12 | PC | L3 |   | 1365120 |
| 2019-12 | QC | L3 |   | 41054 |
| 2019-12 | CR | L3 |   | 8600 |
| 2019-12 | EN |   |   | 7667 |
| 2019-12 | XP |   |   | 4884 |
| 2020-01 | PC | L1 |   | 1412460 |
| 2020-01 | QC | L1 |   | 44521 |
| 2020-01 | CR | L1 |   | 6849 |
| 2020-01 | PC | L2 |   | 1433700 |
| 2020-01 | QC | L2 |   | 44103 |
| 2020-01 | CR | L2 |   | 9238 |
| 2020-01 | PC | L3 |   | 1462500 |
| 2020-01 | QC | L3 |   | 46829 |
| 2020-01 | CR | L3 |   | 9290 |
| 2020-01 | EN |   |   | 5997 |
| 2020-01 | XP |   |   | 5269 |
| 2020-02 | PC | L1 |   | 1247040 |
| 2020-02 | QC | L1 |   | 31880 |
| 2020-02 | CR | L1 |   | 5884 |
| 2020-02 | PC | L2 |   | 1284120 |

… (1,487 more rows in the original file)

## warehouse\_reconciliation.xlsx

[Open the file](inputs/warehouse_reconciliation.xlsx) · Excel workbook, 858 KB

**Sheet: notes**

| Warehouse reconciliation, QLABP.LAB\_RESULT against QWH.LAB\_RESULT\_COPY |   |
|---|---|
| Entered 1 Oct 2025 to 30 Apr 2026. Compared key by key on 4 May 2026, after the last April feed run had been merged. |   |
| Prepared by Ravi Anderson, 8 May 2026 |   |
| Sheet | What it holds |
| differences | Every RESULT\_ID that is not the same on both sides |
| loader\_batches | QLAB\_LOADER\_PKG.post\_batch log, instrument batches and historian backfills, same period. Online five-minute files are not logged. |
| feed\_runs | TCM\_WH\_FEED job log |
| recalc\_runs | QLAB\_RECALC\_PKG runs, from the lab notebook |
| All times are database server local time (America/New\_York). |   |
| ISSUE: MISSING IN QWH = in QLab, never arrived. VALUE DIFFERS = on both sides, VALUE\_TEXT not the same. NOT IN QLABP = still in the warehouse, gone from QLab. |   |
| BATCH\_ID is blank for online files and hand entry. |   |

**Sheet: differences**

| ISSUE | RESULT\_ID | BATCH\_ID | ANALYTE\_CODE | INSTRUMENT\_CODE | SOURCE\_CODE | STATUS | MODIFIED\_DT | VALUE\_QLABP | VALUE\_QWH |
|---|---|---|---|---|---|---|---|---|---|
| MISSING IN QWH | 712450599 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:12 | 301 |   |
| MISSING IN QWH | 712450601 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:12 | 386 |   |
| MISSING IN QWH | 712450603 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:12 | 287 |   |
| MISSING IN QWH | 712450605 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:13 | 289 |   |
| MISSING IN QWH | 712450607 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:13 | 369 |   |
| MISSING IN QWH | 712450609 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:13 | 278 |   |
| MISSING IN QWH | 712450611 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:13 | 370 |   |
| MISSING IN QWH | 712450613 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:13 | 382 |   |
| MISSING IN QWH | 712450615 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:14 | 322 |   |
| MISSING IN QWH | 712450617 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:14 | 323 |   |
| MISSING IN QWH | 712450619 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:14 | 344 |   |
| MISSING IN QWH | 712450621 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:14 | 393 |   |
| MISSING IN QWH | 712450623 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:14 | 323 |   |
| MISSING IN QWH | 712450625 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:14 | 177 |   |
| MISSING IN QWH | 712450627 | 880416 | BFV | VIS1 | LAB | A | 2025-10-01 16:15 | 182 |   |
| MISSING IN QWH | 712520606 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:56 | 91.8 |   |
| MISSING IN QWH | 712520608 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:56 | 88.1 |   |
| MISSING IN QWH | 712520610 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:56 | 89.5 |   |
| MISSING IN QWH | 712520612 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:57 | 92.6 |   |
| MISSING IN QWH | 712520614 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:57 | 82.1 |   |
| MISSING IN QWH | 712520616 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:58 | 81.5 |   |
| MISSING IN QWH | 712520618 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:58 | 85.8 |   |
| MISSING IN QWH | 712520620 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:58 | 94.1 |   |
| MISSING IN QWH | 712520622 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:59 | 91.3 |   |
| MISSING IN QWH | 712520624 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:59 | 83.6 |   |
| MISSING IN QWH | 712520626 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 08:59 | 91.6 |   |
| MISSING IN QWH | 712520628 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:00 | 93.2 |   |
| MISSING IN QWH | 712520630 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:00 | 90.3 |   |
| MISSING IN QWH | 712520632 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:00 | 89.4 |   |
| MISSING IN QWH | 712520634 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:01 | 90.6 |   |
| MISSING IN QWH | 712520636 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:01 | 86.0 |   |
| MISSING IN QWH | 712520638 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:02 | 91.6 |   |
| MISSING IN QWH | 712520640 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:02 | 84.0 |   |
| MISSING IN QWH | 712520642 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:02 | 95.8 |   |
| MISSING IN QWH | 712520644 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:03 | 95.6 |   |
| MISSING IN QWH | 712520646 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:03 | 94.5 |   |
| MISSING IN QWH | 712520648 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:03 | 90.6 |   |
| MISSING IN QWH | 712520650 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:04 | 93.8 |   |
| MISSING IN QWH | 712520652 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:04 | 89.9 |   |
| MISSING IN QWH | 712520654 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:04 | 95.0 |   |
| MISSING IN QWH | 712520656 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:05 | 87.4 |   |
| MISSING IN QWH | 712520658 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:05 | 86.4 |   |
| MISSING IN QWH | 712520660 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:06 | 87.1 |   |
| MISSING IN QWH | 712520662 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:06 | 95.4 |   |
| MISSING IN QWH | 712520664 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:06 | 82.5 |   |
| MISSING IN QWH | 712520666 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:07 | 89.6 |   |
| MISSING IN QWH | 712520668 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:07 | 90.0 |   |
| MISSING IN QWH | 712520670 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:07 | 88.2 |   |
| MISSING IN QWH | 712520672 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:08 | 94.0 |   |
| MISSING IN QWH | 712520674 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:08 | 91.0 |   |
| MISSING IN QWH | 712520676 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:08 | 95.1 |   |
| MISSING IN QWH | 712520678 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:09 | 84.1 |   |
| MISSING IN QWH | 712520680 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:09 | 81.4 |   |
| MISSING IN QWH | 712520682 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:10 | 94.5 |   |
| MISSING IN QWH | 712520684 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:10 | 84.8 |   |
| MISSING IN QWH | 712520686 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:10 | 90.4 |   |
| MISSING IN QWH | 712520688 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:11 | 86.6 |   |
| MISSING IN QWH | 712520690 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:11 | 92.6 |   |
| MISSING IN QWH | 712520692 | 880423 | P2UM | PSD1 | LAB | A | 2025-10-02 09:11 | 86.2 |   |

… (15,663 more rows in the original file)

**Sheet: loader\_batches**

| BATCH\_ID | BATCH\_TYPE | INSTRUMENT\_CODE | STARTED | COMMITTED | ROWS\_POSTED |
|---|---|---|---|---|---|
| 880414 | INSTR | PSD1 | 2025-10-01 13:44 | 2025-10-01 13:55 | 37 |
| 880415 | INSTR | VIS1 | 2025-10-01 14:48 | 2025-10-01 14:52 | 39 |
| 880416 | INSTR | VIS1 | 2025-10-01 16:12 | 2025-10-01 16:19 | 38 |
| 880419 | INSTR | VIS1 | 2025-10-01 18:22 | 2025-10-01 18:27 | 85 |
| 880420 | INSTR | ICP2 | 2025-10-02 05:25 | 2025-10-02 05:58 | 211 |
| 880421 | INSTR | VIS1 | 2025-10-02 07:58 | 2025-10-02 08:06 | 95 |
| 880423 | INSTR | PSD1 | 2025-10-02 08:56 | 2025-10-02 09:42 | 128 |
| 880425 | INSTR | ICP2 | 2025-10-02 12:40 | 2025-10-02 12:49 | 72 |
| 880426 | INSTR | XRF2 | 2025-10-03 06:31 | 2025-10-03 06:33 | 24 |
| 880429 | INSTR | XRF2 | 2025-10-03 17:27 | 2025-10-03 17:32 | 74 |
| 880432 | INSTR | PSD2 | 2025-10-03 18:44 | 2025-10-03 18:51 | 35 |
| 880435 | INSTR | XRF1 | 2025-10-03 19:22 | 2025-10-03 19:38 | 59 |
| 880438 | INSTR | XRF2 | 2025-10-04 05:31 | 2025-10-04 05:41 | 69 |
| 880441 | INSTR | VIS1 | 2025-10-05 03:27 | 2025-10-05 03:34 | 85 |
| 880443 | INSTR | VIS1 | 2025-10-05 12:33 | 2025-10-05 12:37 | 53 |
| 880445 | INSTR | XRF1 | 2025-10-05 19:17 | 2025-10-05 19:27 | 76 |
| 880446 | INSTR | VIS1 | 2025-10-06 05:51 | 2025-10-06 06:07 | 29 |
| 880449 | INSTR | VIS1 | 2025-10-06 07:07 | 2025-10-06 07:11 | 84 |
| 880452 | INSTR | XRF2 | 2025-10-06 11:11 | 2025-10-06 11:58 | 195 |
| 880453 | INSTR | PSD2 | 2025-10-06 17:44 | 2025-10-06 17:51 | 55 |
| 880454 | INSTR | XRF1 | 2025-10-06 19:21 | 2025-10-06 19:53 | 181 |
| 880457 | INSTR | XRF2 | 2025-10-07 01:44 | 2025-10-07 01:50 | 44 |
| 880458 | INSTR | PSD2 | 2025-10-07 03:46 | 2025-10-07 03:55 | 87 |
| 880461 | INSTR | XRF2 | 2025-10-07 04:06 | 2025-10-07 04:15 | 27 |
| 880463 | INSTR | XRF1 | 2025-10-07 06:57 | 2025-10-07 07:00 | 85 |
| 880465 | INSTR | XRF2 | 2025-10-07 12:56 | 2025-10-07 13:02 | 63 |
| 880466 | INSTR | XRF1 | 2025-10-07 14:48 | 2025-10-07 14:53 | 95 |
| 880467 | INSTR | XRF1 | 2025-10-07 15:24 | 2025-10-07 16:10 | 192 |
| 880470 | INSTR | XRF2 | 2025-10-07 18:44 | 2025-10-07 18:50 | 84 |
| 880471 | INSTR | XRF1 | 2025-10-08 05:00 | 2025-10-08 05:09 | 75 |
| 880472 | INSTR | VIS1 | 2025-10-08 07:00 | 2025-10-08 07:08 | 63 |
| 880475 | INSTR | XRF1 | 2025-10-08 08:31 | 2025-10-08 08:38 | 67 |
| 880477 | INSTR | PSD1 | 2025-10-08 09:12 | 2025-10-08 09:30 | 56 |
| 880478 | INSTR | PSD2 | 2025-10-08 11:19 | 2025-10-08 11:26 | 58 |
| 880481 | INSTR | XRF1 | 2025-10-08 13:04 | 2025-10-08 13:08 | 91 |
| 880482 | INSTR | XRF2 | 2025-10-09 01:57 | 2025-10-09 02:06 | 32 |
| 880485 | INSTR | XRF2 | 2025-10-09 03:35 | 2025-10-09 03:47 | 37 |
| 880486 | INSTR | PSD2 | 2025-10-09 11:33 | 2025-10-09 11:39 | 67 |
| 880489 | INSTR | PSD2 | 2025-10-09 14:23 | 2025-10-09 14:27 | 83 |
| 880490 | INSTR | PSD2 | 2025-10-09 17:07 | 2025-10-09 17:11 | 85 |
| 880492 | INSTR | XRF1 | 2025-10-09 18:02 | 2025-10-09 18:50 | 212 |
| 880494 | INSTR | XRF1 | 2025-10-10 01:47 | 2025-10-10 01:54 | 69 |
| 880496 | INSTR | PSD1 | 2025-10-10 02:10 | 2025-10-10 02:26 | 83 |
| 880499 | INSTR | XRF1 | 2025-10-10 06:05 | 2025-10-10 06:41 | 220 |
| 880502 | INSTR | VIS1 | 2025-10-10 10:08 | 2025-10-10 10:13 | 59 |
| 880504 | INSTR | XRF2 | 2025-10-10 12:20 | 2025-10-10 12:24 | 52 |
| 880506 | INSTR | XRF2 | 2025-10-10 15:16 | 2025-10-10 15:27 | 62 |
| 880508 | INSTR | XRF1 | 2025-10-10 16:59 | 2025-10-10 17:15 | 26 |
| 880509 | INSTR | VIS1 | 2025-10-10 17:22 | 2025-10-10 17:26 | 28 |
| 880512 | INSTR | PSD1 | 2025-10-11 07:11 | 2025-10-11 07:18 | 49 |
| 880513 | INSTR | VIS1 | 2025-10-11 12:51 | 2025-10-11 13:00 | 38 |
| 880515 | INSTR | XRF1 | 2025-10-12 04:22 | 2025-10-12 04:28 | 74 |
| 880517 | INSTR | PSD2 | 2025-10-12 04:44 | 2025-10-12 04:54 | 47 |
| 880520 | INSTR | XRF2 | 2025-10-13 02:35 | 2025-10-13 02:47 | 42 |
| 880521 | INSTR | VIS1 | 2025-10-13 03:10 | 2025-10-13 03:20 | 61 |
| 880522 | INSTR | PSD1 | 2025-10-13 17:22 | 2025-10-13 17:27 | 64 |
| 880524 | INSTR | PSD2 | 2025-10-13 19:19 | 2025-10-13 19:29 | 51 |
| 880526 | INSTR | PSD1 | 2025-10-13 19:29 | 2025-10-13 19:44 | 47 |
| 880528 | BACKFILL | HIST | 2025-10-14 01:21 | 2025-10-14 03:42 | 410 |

… (946 more rows in the original file)

**Sheet: feed\_runs**

| RUN\_ID | STARTED | V\_LAST | V\_NOW | ROWS\_EXTRACTED | STATUS |
|---|---|---|---|---|---|
| 41873 | 2025-10-01 00:15 | 2025-09-30 23:15 | 2025-10-01 00:15 | 9908 | OK |
| 41874 | 2025-10-01 01:15 | 2025-10-01 00:15 | 2025-10-01 01:15 | 10138 | OK |
| 41875 | 2025-10-01 02:15 | 2025-10-01 01:15 | 2025-10-01 02:15 | 10289 | OK |
| 41876 | 2025-10-01 03:15 | 2025-10-01 02:15 | 2025-10-01 03:15 | 10582 | OK |
| 41877 | 2025-10-01 04:15 | 2025-10-01 03:15 | 2025-10-01 04:15 | 10131 | OK |
| 41878 | 2025-10-01 05:15 | 2025-10-01 04:15 | 2025-10-01 05:15 | 10539 | OK |
| 41879 | 2025-10-01 06:15 | 2025-10-01 05:15 | 2025-10-01 06:15 | 8665 | OK |
| 41880 | 2025-10-01 07:15 | 2025-10-01 06:15 | 2025-10-01 07:15 | 9591 | OK |
| 41881 | 2025-10-01 08:15 | 2025-10-01 07:15 | 2025-10-01 08:15 | 10566 | OK |
| 41882 | 2025-10-01 09:15 | 2025-10-01 08:15 | 2025-10-01 09:15 | 9957 | OK |
| 41883 | 2025-10-01 10:15 | 2025-10-01 09:15 | 2025-10-01 10:15 | 10506 | OK |
| 41884 | 2025-10-01 11:15 | 2025-10-01 10:15 | 2025-10-01 11:15 | 8832 | OK |
| 41885 | 2025-10-01 12:15 | 2025-10-01 11:15 | 2025-10-01 12:15 | 9593 | OK |
| 41886 | 2025-10-01 13:15 | 2025-10-01 12:15 | 2025-10-01 13:15 | 9115 | OK |
| 41887 | 2025-10-01 14:15 | 2025-10-01 13:15 | 2025-10-01 14:15 | 9733 | OK |
| 41888 | 2025-10-01 15:15 | 2025-10-01 14:15 | 2025-10-01 15:15 | 9818 | OK |
| 41889 | 2025-10-01 16:15 | 2025-10-01 15:15 | 2025-10-01 16:15 | 8627 | OK |
| 41890 | 2025-10-01 17:15 | 2025-10-01 16:15 | 2025-10-01 17:15 | 9040 | OK |
| 41891 | 2025-10-01 18:15 | 2025-10-01 17:15 | 2025-10-01 18:15 | 9184 | OK |
| 41892 | 2025-10-01 19:15 | 2025-10-01 18:15 | 2025-10-01 19:15 | 10541 | OK |
| 41893 | 2025-10-01 20:15 | 2025-10-01 19:15 | 2025-10-01 20:15 | 10208 | OK |
| 41894 | 2025-10-01 21:15 | 2025-10-01 20:15 | 2025-10-01 21:15 | 8927 | OK |
| 41895 | 2025-10-01 22:15 | 2025-10-01 21:15 | 2025-10-01 22:15 | 10274 | OK |
| 41896 | 2025-10-01 23:15 | 2025-10-01 22:15 | 2025-10-01 23:15 | 8891 | OK |
| 41897 | 2025-10-02 00:15 | 2025-10-01 23:15 | 2025-10-02 00:15 | 9902 | OK |
| 41898 | 2025-10-02 01:15 | 2025-10-02 00:15 | 2025-10-02 01:15 | 8863 | OK |
| 41899 | 2025-10-02 02:15 | 2025-10-02 01:15 | 2025-10-02 02:15 | 8603 | OK |
| 41900 | 2025-10-02 03:15 | 2025-10-02 02:15 | 2025-10-02 03:15 | 10418 | OK |
| 41901 | 2025-10-02 04:15 | 2025-10-02 03:15 | 2025-10-02 04:15 | 9044 | OK |
| 41902 | 2025-10-02 05:15 | 2025-10-02 04:15 | 2025-10-02 05:15 | 9057 | OK |
| 41903 | 2025-10-02 06:15 | 2025-10-02 05:15 | 2025-10-02 06:15 | 10660 | OK |
| 41904 | 2025-10-02 07:15 | 2025-10-02 06:15 | 2025-10-02 07:15 | 10420 | OK |
| 41905 | 2025-10-02 08:15 | 2025-10-02 07:15 | 2025-10-02 08:15 | 9215 | OK |
| 41906 | 2025-10-02 09:15 | 2025-10-02 08:15 | 2025-10-02 09:15 | 10619 | OK |
| 41907 | 2025-10-02 10:15 | 2025-10-02 09:15 | 2025-10-02 10:15 | 9732 | OK |
| 41908 | 2025-10-02 11:15 | 2025-10-02 10:15 | 2025-10-02 11:15 | 10017 | OK |
| 41909 | 2025-10-02 12:15 | 2025-10-02 11:15 | 2025-10-02 12:15 | 9037 | OK |
| 41910 | 2025-10-02 13:15 | 2025-10-02 12:15 | 2025-10-02 13:15 | 10570 | OK |
| 41911 | 2025-10-02 14:15 | 2025-10-02 13:15 | 2025-10-02 14:15 | 10067 | OK |
| 41912 | 2025-10-02 15:15 | 2025-10-02 14:15 | 2025-10-02 15:15 | 10617 | OK |
| 41913 | 2025-10-02 16:15 | 2025-10-02 15:15 | 2025-10-02 16:15 | 10468 | OK |
| 41914 | 2025-10-02 17:15 | 2025-10-02 16:15 | 2025-10-02 17:15 | 9227 | OK |
| 41915 | 2025-10-02 18:15 | 2025-10-02 17:15 | 2025-10-02 18:15 | 9358 | OK |
| 41916 | 2025-10-02 19:15 | 2025-10-02 18:15 | 2025-10-02 19:15 | 8963 | OK |
| 41917 | 2025-10-02 20:15 | 2025-10-02 19:15 | 2025-10-02 20:15 | 8898 | OK |
| 41918 | 2025-10-02 21:15 | 2025-10-02 20:15 | 2025-10-02 21:15 | 8744 | OK |
| 41919 | 2025-10-02 22:15 | 2025-10-02 21:15 | 2025-10-02 22:15 | 9220 | OK |
| 41920 | 2025-10-02 23:15 | 2025-10-02 22:15 | 2025-10-02 23:15 | 9872 | OK |
| 41921 | 2025-10-03 00:15 | 2025-10-02 23:15 | 2025-10-03 00:15 | 8614 | OK |
| 41922 | 2025-10-03 01:15 | 2025-10-03 00:15 | 2025-10-03 01:15 | 10026 | OK |
| 41923 | 2025-10-03 02:15 | 2025-10-03 01:15 | 2025-10-03 02:15 | 9288 | OK |
| 41924 | 2025-10-03 03:15 | 2025-10-03 02:15 | 2025-10-03 03:15 | 9271 | OK |
| 41925 | 2025-10-03 04:15 | 2025-10-03 03:15 | 2025-10-03 04:15 | 10313 | OK |
| 41926 | 2025-10-03 05:15 | 2025-10-03 04:15 | 2025-10-03 05:15 | 9598 | OK |
| 41927 | 2025-10-03 06:15 | 2025-10-03 05:15 | 2025-10-03 06:15 | 9270 | OK |
| 41928 | 2025-10-03 07:15 | 2025-10-03 06:15 | 2025-10-03 07:15 | 9615 | OK |
| 41929 | 2025-10-03 08:15 | 2025-10-03 07:15 | 2025-10-03 08:15 | 10074 | OK |
| 41930 | 2025-10-03 09:15 | 2025-10-03 08:15 | 2025-10-03 09:15 | 8707 | OK |
| 41931 | 2025-10-03 10:15 | 2025-10-03 09:15 | 2025-10-03 10:15 | 10653 | OK |

… (5,029 more rows in the original file)

**Sheet: recalc\_runs**

| RUN\_NO | RUN\_AT | INSTRUMENT\_CODE | ANALYTE\_CODE | ENTERED\_FROM | ENTERED\_TO | ROWS\_CHANGED |
|---|---|---|---|---|---|---|
| RC-2207 | 2025-10-29 14:12 | XRF2 | FE2O3 | 2025-10-06 | 2025-10-27 | 286 |
| RC-2216 | 2026-01-15 09:40 | PSD2 | P2UM | 2026-01-02 | 2026-01-13 | 174 |
| RC-2225 | 2026-02-26 16:05 | VIS1 | BFV | 2026-02-03 | 2026-02-25 | 341 |
| RC-2234 | 2026-04-09 11:27 | ICP2 | AS | 2026-03-16 | 2026-04-08 | 138 |

## workload\_4-10\_may.txt

[Open the file](inputs/workload_4-10_may.txt) · text, 8 KB

```
QLABP   WORKLOAD ON LAB_RESULT AND SAMPLE
AWR snapshots 61204 - 61372   04-MAY-2026 00:00 to 11-MAY-2026 00:00  (7 days)
Plans from DBMS_XPLAN.DISPLAY_CURSOR, +PREDICATE, trimmed.   G. Ruiz 11-MAY-2026
Segment at snapshot: LAB_RESULT 5,641,216 blocks of 8 KB; SAMPLE 61,440 blocks
"Vendor" = statement text ships inside the QLab client or a QLab package.
"TCM"    = ours; text can be changed.

 #  SQL_ID         Origin  Module                 Execs    Elapsed/exec   Gets/exec    Rows/exec
--- -------------- ------- ------------------- --------- --------------- ------------ -----------
 1  (4,120 ids)    TCM     coa-service             4,212        1.84 s        2,906        2,410
 2  9c2hw7d41t0fz  Vendor  QLab result grid      288,066       0.004 s           19           14
 3  4ub3rvq9x6k1m  TCM     trend-web               1,964         214 s    5,642,880       25,900
 4  0mjt5y2ak8gs3  TCM     trend-web                 312         221 s    5,641,904           61
 5  f81zqn6c7dw2p  Vendor  QLab lot search        23,418        0.92 s       61,512            6
 6  2rp0xa5hv9b7t  Vendor  QLab pending list       1,183         208 s    5,641,377          188
 7  8kd4sg1wz3y6u  TCM     TCM_WH_FEED               168         6.1 s       11,870       10,016
 8  6vn9fj0eb5c2r  Vendor  QLab batch review       1,127       0.031 s           58           71
 9  (2 ids)        Vendor  QLAB_LOADER_PKG        11,240       0.052 s        5,310          148

------------------------------------------------------------------------------------------------
#1  coa-service.  4,120 separate SQL_IDs, one FORCE_MATCHING_SIGNATURE. Every one hard parsed.
------------------------------------------------------------------------------------------------
SELECT s.SAMPLE_NO, s.LOT_NO, r.ANALYTE_CODE, r.REP_NO, r.VALUE_TEXT, r.UOM_CODE
  FROM QLAB.LAB_RESULT r JOIN QLAB.SAMPLE s ON s.SAMPLE_ID = r.SAMPLE_ID
 WHERE r.STATUS = 'A' AND r.SAMPLE_ID IN (41022817,41022818,41022823, ...)

| Id | Operation                              | Name           |
|  0 | SELECT STATEMENT                       |                |
|  1 |  NESTED LOOPS                          |                |
|  2 |   INLIST ITERATOR                      |                |
|  3 |    TABLE ACCESS BY INDEX ROWID         | SAMPLE         |
|* 4 |     INDEX UNIQUE SCAN                  | SAMPLE_PK      |
|* 5 |   TABLE ACCESS BY INDEX ROWID BATCHED  | LAB_RESULT     |
|* 6 |    INDEX RANGE SCAN                    | LAB_RESULT_IX1 |
   4 - access("S"."SAMPLE_ID"=41022817 OR "S"."SAMPLE_ID"=41022818 OR ...)
   5 - filter(NLSSORT("R"."STATUS",'nls_sort=''BINARY_CI''')=HEXTORAW('6100'))
   6 - access("S"."SAMPLE_ID"="R"."SAMPLE_ID")

------------------------------------------------------------------------------------------------
#2  9c2hw7d41t0fz
------------------------------------------------------------------------------------------------
SELECT * FROM LAB_RESULT WHERE SAMPLE_ID = :1 ORDER BY RESULT_ID

|  0 | SELECT STATEMENT                       |                |
|  1 |  SORT ORDER BY                         |                |
|  2 |   TABLE ACCESS BY INDEX ROWID BATCHED  | LAB_RESULT     |
|* 3 |    INDEX RANGE SCAN                    | LAB_RESULT_IX1 |
   3 - access("SAMPLE_ID"=TO_NUMBER(:1))
   Index LAB_RESULT_IX1: BLEVEL 3

------------------------------------------------------------------------------------------------
#3  4ub3rvq9x6k1m    typical range 30 to 90 days, one analyte, one line
------------------------------------------------------------------------------------------------
SELECT r.ENTERED_DT, r.VALUE_TEXT, r.INSTRUMENT_CODE
  FROM QLAB.LAB_RESULT r JOIN QLAB.SAMPLE s ON s.SAMPLE_ID = r.SAMPLE_ID
 WHERE r.ANALYTE_CODE = :1
   AND r.ENTERED_DT >= :2 AND r.ENTERED_DT < :3
   AND s.LINE_CODE = :4
 ORDER BY r.ENTERED_DT

|  0 | SELECT STATEMENT      |            |
|  1 |  SORT ORDER BY        |            |
|* 2 |   FILTER              |            |
|* 3 |    HASH JOIN          |            |
|* 4 |     TABLE ACCESS FULL | SAMPLE     |
|* 5 |     TABLE ACCESS FULL | LAB_RESULT |
   2 - filter(:3>:2)
   3 - access("S"."SAMPLE_ID"="R"."SAMPLE_ID")
   4 - filter(NLSSORT("S"."LINE_CODE",'nls_sort=''BINARY_CI''')=NLSSORT(:4,'nls_sort=''BINARY_CI'''))
   5 - filter(("R"."ENTERED_DT">=:2 AND "R"."ENTERED_DT"<:3 AND
              NLSSORT("R"."ANALYTE_CODE",'nls_sort=''BINARY_CI''')=NLSSORT(:1,'nls_sort=''BINARY_CI''')))

------------------------------------------------------------------------------------------------
#4  0mjt5y2ak8gs3    numeric search. 74 of 312 runs ended ORA-01722: invalid number
------------------------------------------------------------------------------------------------
SELECT r.RESULT_ID, r.SAMPLE_ID, r.VALUE_TEXT, r.ENTERED_DT
  FROM QLAB.LAB_RESULT r
 WHERE r.ANALYTE_CODE = :1
   AND TO_NUMBER(r.VALUE_TEXT) > :2
   AND r.ENTERED_DT >= :3

|  0 | SELECT STATEMENT    |            |
|* 1 |  TABLE ACCESS FULL  | LAB_RESULT |
   1 - filter(("R"."ENTERED_DT">=:3 AND
              NLSSORT("R"."ANALYTE_CODE",'nls_sort=''BINARY_CI''')=NLSSORT(:1,'nls_sort=''BINARY_CI''') AND
              TO_NUMBER("R"."VALUE_TEXT")>:2))
   There is a twin of this statement with < in place of > for the low limits (same counts above include it).

------------------------------------------------------------------------------------------------
#5  f81zqn6c7dw2p
------------------------------------------------------------------------------------------------
SELECT * FROM SAMPLE WHERE LOT_NO = :1 ORDER BY SAMPLE_NO

|  0 | SELECT STATEMENT    |        |
|  1 |  SORT ORDER BY      |        |
|* 2 |   TABLE ACCESS FULL | SAMPLE |
   2 - filter(NLSSORT("LOT_NO",'nls_sort=''BINARY_CI''')=NLSSORT(:1,'nls_sort=''BINARY_CI'''))

------------------------------------------------------------------------------------------------
#6  2rp0xa5hv9b7t    about 2,000 of the rows in the table are pending at any time
------------------------------------------------------------------------------------------------
SELECT * FROM LAB_RESULT WHERE STATUS = 'P' AND ENTERED_DT > SYSDATE - 45 ORDER BY ENTERED_DT

|  0 | SELECT STATEMENT    |            |
|  1 |  SORT ORDER BY      |            |
|* 2 |   TABLE ACCESS FULL | LAB_RESULT |
   2 - filter((NLSSORT("STATUS",'nls_sort=''BINARY_CI''')=HEXTORAW('7000') AND "ENTERED_DT">SYSDATE@!-45))

------------------------------------------------------------------------------------------------
#7  8kd4sg1wz3y6u    see TCM_WH_FEED_PKG.RUN_EXTRACT
------------------------------------------------------------------------------------------------
|  0 | INSERT STATEMENT                       |                |
|  1 |  LOAD TABLE CONVENTIONAL               | WH_FEED_STAGE  |
|* 2 |   FILTER                               |                |
|  3 |    TABLE ACCESS BY INDEX ROWID BATCHED | LAB_RESULT     |
|* 4 |     INDEX RANGE SCAN                   | LAB_RESULT_IX3 |
   2 - filter(:B1>:B2)
   4 - access("MODIFIED_DT">:B2 AND "MODIFIED_DT"<=:B1)

------------------------------------------------------------------------------------------------
#8  6vn9fj0eb5c2r
------------------------------------------------------------------------------------------------
SELECT * FROM LAB_RESULT WHERE BATCH_ID = :1 ORDER BY RESULT_ID

|  0 | SELECT STATEMENT                       |                |
|  1 |  SORT ORDER BY                         |                |
|  2 |   TABLE ACCESS BY INDEX ROWID BATCHED  | LAB_RESULT     |
|* 3 |    INDEX RANGE SCAN                    | LAB_RESULT_IX4 |
   3 - access("BATCH_ID"=TO_NUMBER(:1))

------------------------------------------------------------------------------------------------
#9  QLAB_LOADER_PKG inserts, post_batch and post_online together
------------------------------------------------------------------------------------------------
INSERT INTO LAB_RESULT VALUES (:B1,:B2,:B3,:B4,:B5,:B6,:B7,:B8,:B9,:B10,:B11,:B12,:B13)
   Conventional array insert. Six indexes maintained per row.

Index use over the same week (DBA_INDEX_USAGE, TOTAL_ACCESS_COUNT)
   LAB_RESULT_PK         41,207
   LAB_RESULT_IX1     9,014,772
   LAB_RESULT_IX2             0
   LAB_RESULT_IX3           168
   LAB_RESULT_IX4         1,127
   LAB_RESULT_IX5             0
   SAMPLE_PK          8,871,305
   SAMPLE_IX1                 0
   SAMPLE_IX2               612
   SAMPLE_XU1                 0
```
