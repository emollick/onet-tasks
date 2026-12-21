# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TP-MRV-03\_Rev\_D.docx

[Open the file](output/TP-MRV-03_Rev_D.docx) · Word document, 59 KB

Tiber Creek Gas Light Company

**TP-MRV-03 Meter Read Validation Test Procedure**

Revision D, December 11, 2026. CIS Release 27.1

#### 1 Purpose

To confirm that the nightly Meter Read Validation job (MRVN010) accepts, holds, estimates and rejects meter reads as set out in FS-214, after the changes in Release 27.1.

#### 2 Scope

Covers every rule in FS-214 version 2.0, changed or not, the MRVR020 report and the exceptions worklist. The changes in Release 27.1 are CR-1187, CR-1195, CR-1199, CR-1204 and CR-1210. Not tested here:

- Header, trailer and file checks: TP-MRV-01, Route Upload

- No-read records for inactive accounts. The route upload drops them, so MRV never sees them: TP-MRV-01, Route Upload

- Working an exception after it reaches the worklist: TP-MRV-04, Exceptions Desk

- Billing of accepted and estimated reads: TP-BIL-02

- Large Volume meters. They are read through the interval data system and never reach MRV

- A rollover accepted under the 20 CCF cap (MRV-07 with MRV-18). No low-usage meter in the QA2 test bed is near the top of its dials, so there is no case for it and it is not covered elsewhere. TC-55 covers the held side

#### 3 References

- FS-214 Meter Read Validation, version 2.0, approved December 4, 2026

- QS-07 Test Procedure Standard, revision 4

- QA2 meter test bed, restore set of November 20, 2026

#### 4 Environment and test data

| **Item**                | **Detail**                                                                                                                                       |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Environment             | CIS QA2                                                                                                                                          |
| Business date           | November 18, 2026. Fixed; the restore job sets it                                                                                                |
| Test meters             | QA2 meter test bed, kept by QA Environments. Working values for each case are in Appendix A. The four meters reserved for TP-BIL-02 are not used |
| Read file               | TP-MRV-03D_reads.csv, 55 detail records, issued with this procedure. One run of the file covers every case                                       |
| Expected control totals | Read 55, accepted 26, estimated 2, held 15, rejected 12                                                                                          |

#### 5 Entry criteria

All of these must be true before step 1.

- Section 11 of this revision is signed.

- QA Environments has put Release 27.1 build 3, or a later build, on QA2. Step 3 checks that its parameters are in place.

- You have CIS role QA-MTR in QA2. Check: screens SYSP, MRVP, MTRI and WKLS all open, and Scheduler \> On Demand shows CIS-QA2.

- You can open both folders: \\cisqa2\mrv\in and \\cisqa2\reports\MRVR020.

- You have TP-MRV-03D_reads.csv.

- Nobody else is using the QA2 meter test bed or the MRV input folder. The restore in step 1 resets every test meter, including those used by TP-BIL-02, clears the worklist and empties the folder.

#### 6 Procedure steps

##### 6.1 Run the job

> 1\. Restore the test bed. In **Scheduler \> On Demand \> CIS-QA2**, submit job **QA2MRVRS**. It takes about 20 minutes. Wait until it ends with return code 0. Do this before every run, including the first.
>
> 2\. Open screen **SYSP**. Check that the business date is **11/18/2026**.
>
> 3\. Open screen **MRVP**. Check each value against this table. If any is different, stop and go to 6.4.

| **Parameter** | **Must show**     | **Parameter** | **Must show** |
|---------------|-------------------|---------------|---------------|
| HI-PCT-RES    | 200               | LOW-EXP       | 10            |
| LO-PCT-RES    | 50                | LOW-CAP       | 20            |
| HI-PCT-GS     | 300               | EST-MAX       | 2             |
| LO-PCT-GS     | 40                | INACT-TOL     | 2             |
| ROLL-PCT      | Not on the screen |               |               |

> 4\. Open screen **MTRI** and look up these four meters to confirm the restore worked.

| **Meter** | **Previous read** | **Previous read date** | **Type** | **Estimates in a row** |
|-----------|-------------------|------------------------|----------|------------------------|
| 4116620   | 5354              | 10/15/2026             | A        | 0                      |
| 4176331   | 3475              | 10/19/2026             | E        | 2                      |
| 6244434   | 98840             | 10/16/2026             | A        | 0                      |
| 4199999   | Not found         |                        |          |                        |

> 5\. Open screen **WKLS**. Check that the worklist is empty.
>
> 6\. Open folder **\\cisqa2\mrv\in**. It should be empty. Copy **TP-MRV-03D_reads.csv** into it. It must be the only file there, because the job takes any .csv it finds. Do not open and save the file in Excel, which strips leading zeros. If you want to look at it, use Notepad: the first line is H,MRV-IN,QA2,20261118 and the last is T,0055.
>
> 7\. In **Scheduler \> On Demand \> CIS-QA2**, submit job **MRVN010**. It takes about 5 minutes. Return code 0 is a good run. For any other code go to 6.4.
>
> 8\. Open folder **\\cisqa2\reports\MRVR020**. Open the newest PDF; its name carries the date and time of the run. Fill in the run record in 7.1 and keep the PDF with your results.

##### 6.2 Check the results

> 9\. **Report layout (TC-57).** Check the report against TC-57 in 7.4.
>
> 10\. **Report lines.** Go down the report and the table in 7.2 together. Both are in meter order, then file sequence order, so the lines match one for one. Two meters appear more than once; use the Seq. number to tell the lines apart. In the Actual column write the code and usage the report shows, for example “A00, 108”. If expected usage or a limit differs from the table, write that too. Where the table says “blank”, the report column must be empty.
>
> 11\. **Control totals (TC-59).** Go to the last page of the report and compare the five totals with TC-59 in 7.4.
>
> 12\. **Worklist (TC-58).** Open screen **WKLS**. Check that there are 15 items, and that each one matches the meter and code in the WKLS column of 7.3. There must be no item for a meter marked “none”.
>
> 13\. **Accounts.** On screen **MTRI**, look up each meter in 7.3. Compare previous read, previous read date, type and estimates in a row. Accepted and estimated reads must have updated the account. Held and rejected records must have left it as it was. Leading zeros may or may not show: 0787 and 787 are the same read.
>
> 14\. **Result.** Mark each case P or F and initial it. A case passes only if its line in 7.2 and its meter in 7.3 both match.
>
> 15\. **Defects.** Log each failed case in the defect tracker under TP-MRV-03 and the case number, the same day. Section 8 gives the severities. A failed case does not stop the run; finish the rest first.

##### 6.3 Running it again

Always start again from step 1. The first run posts the good reads to the accounts, so without a restore most of them come back as R03 the second time.

After a fix, load the whole file again. Record the failed case and every other case for the same requirement (section 9 lists them), on a clean copy of section 7.

##### 6.4 If something goes wrong

| **What you see**                                                              | **What to do**                                                                                                                                                                                                                             |
|-------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Restore job ends with a code other than 0                                     | Submit it once more. If it fails again, stop and contact Jerry Knight, QA Environments, ext. 4417.                                                                                                                                         |
| SYSP shows another date, WKLS is not empty, or a meter in step 4 is different | The restore did not finish or someone has used the test bed since. Go back to step 1. If it is still wrong after a second restore, contact Jerry Knight.                                                                                   |
| MRVP values do not match step 3                                               | Release 27.1 is not fully installed. A restore does not fix this, because it does not touch MRVP. Do not run MRVN010 and do not change the values yourself. Contact Jerry Knight.                                                          |
| MRVN010 ends with return code 16                                              | The file was refused and nothing was posted. Check that yours was the only file in the folder and that its first and last lines match step 6. Start again from step 1 with a fresh copy of the file. If it is refused again, log a defect. |
| MRVN010 ends with any other code                                              | The job failed. Log a Severity 1 defect and stop.                                                                                                                                                                                          |
| Most good reads show R03                                                      | The test bed was not restored before the run. Do not log defects. Start again from step 1.                                                                                                                                                 |

#### 7 Test cases

##### 7.1 Run record

| **Tester** | **Date of run** | **Release and build** | **Report file name** | **Run number (1, 2, ...)** |
|------------|-----------------|-----------------------|----------------------|----------------------------|
|            |                 |                       |                      |                            |

##### 7.2 Report lines

Listed in the order the report prints them. Appendix A lists the same cases in case number order. All read dates are 2026. Usage, expected, low and high are in CCF.

[TABLE]

##### 7.3 Accounts and worklist after the run

One row per meter, in the same order as 7.2. “Updated” means the run should have posted to the account. “No change” means the account should still show its restored values.

| **Meter** | **Case**            | **WKLS item** | **Account** | **Expected on MTRI** |                        |          |                        | **Actual, if different** | **P/F** | **Init.** |
|-----------|---------------------|---------------|-------------|----------------------|------------------------|----------|------------------------|--------------------------|---------|-----------|
|           |                     |               |             | **Previous read**    | **Previous read date** | **Type** | **Estimates in a row** |                          |         |           |
| 4111837   | TC-41               | none          | Updated     | 8179                 | 11/17/2026             | A        | 0                      |                          |         |           |
| 4115031   | TC-08, TC-09, TC-52 | none          | Updated     | 1427                 | 11/17/2026             | A        | 0                      |                          |         |           |
| 4116620   | TC-01               | none          | Updated     | 5462                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 4117833   | TC-16               | H10           | No change   | 8165                 | 10/16/2026             | A        | 0                      |                          |         |           |
| 4118926   | TC-11               | none          | No change   | 1195                 | 10/19/2026             | A        | 0                      |                          |         |           |
| 4122704   | TC-35               | none          | Updated     | 7866                 | 11/16/2026             | E        | 2                      |                          |         |           |
| 4126508   | TC-47               | none          | Updated     | 0225                 | 11/17/2026             | A        | 0                      |                          |         |           |
| 4129917   | TC-19               | H50           | No change   | 4787                 | 10/15/2026             | E        | 3                      |                          |         |           |
| 4133854   | TC-37               | none          | Updated     | 0156                 | 11/18/2026             | A        | 0                      |                          |         |           |
| 4135223   | TC-48               | none          | Updated     | 8011                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 4138114   | TC-13               | none          | No change   | 2884                 | 10/19/2026             | A        | 0                      |                          |         |           |
| 4143276   | TC-05               | H21           | No change   | 4297                 | 10/16/2026             | A        | 0                      |                          |         |           |
| 4143432   | TC-17               | none          | Updated     | 2418                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 4147589   | TC-04               | none          | Updated     | 4076                 | 11/17/2026             | A        | 0                      |                          |         |           |
| 4153761   | TC-56               | none          | Updated     | 2656                 | 11/08/2026             | A        | 0                      |                          |         |           |
| 4154277   | TC-43               | H10           | No change   | 1581                 | 10/16/2026             | A        | 0                      |                          |         |           |
| 4156385   | TC-53               | none          | No change   | 3317                 | 10/16/2026             | A        | 0                      |                          |         |           |
| 4156568   | TC-31               | none          | Updated     | 3847                 | 11/17/2026             | A        | 0                      |                          |         |           |
| 4159516   | TC-36               | none          | Updated     | 0139                 | 11/17/2026             | A        | 0                      |                          |         |           |
| 4160595   | TC-45               | none          | No change   | 6764                 | 10/15/2026             | A        | 0                      |                          |         |           |
| 4161645   | TC-03               | H20           | No change   | 8266                 | 10/15/2026             | A        | 0                      |                          |         |           |
| 4162330   | TC-49               | none          | Updated     | 0069                 | 11/16/2026             | E        | 1                      |                          |         |           |
| 4162857   | TC-30               | none          | Updated     | 3564                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 4163413   | TC-06               | none          | Updated     | 3718                 | 11/17/2026             | A        | 0                      |                          |         |           |
| 4164929   | TC-55               | H10           | No change   | 0596                 | 10/19/2026             | A        | 0                      |                          |         |           |
| 4165091   | TC-51               | none          | No change   | 1601                 | 10/16/2026             | A        | 0                      |                          |         |           |
| 4166750   | TC-21               | none          | Updated     | 8337                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 4166895   | TC-38               | H10           | No change   | 9908                 | 10/19/2026             | A        | 0                      |                          |         |           |
| 4170772   | TC-28               | none          | Updated     | 0787                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 4173382   | TC-14               | none          | No change   | 3479                 | 10/19/2026             | A        | 0                      |                          |         |           |
| 4173391   | TC-20               | none          | Updated     | 4224                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 4176044   | TC-22               | none          | Updated     | 3653                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 4176331   | TC-18               | H50           | No change   | 3475                 | 10/19/2026             | E        | 2                      |                          |         |           |
| 4180540   | TC-29               | H21           | No change   | 1288                 | 10/15/2026             | A        | 0                      |                          |         |           |
| 4180801   | TC-54               | none          | Updated     | 1958                 | 11/18/2026             | A        | 0                      |                          |         |           |
| 4187419   | TC-12               | H30           | No change   | 6050                 | 10/19/2026             | A        | 0                      |                          |         |           |
| 4189618   | TC-34               | H30           | No change   | 3965                 | 10/15/2026             | A        | 0                      |                          |         |           |
| 4189777   | TC-32               | none          | Updated     | 0724                 | 11/17/2026             | A        | 0                      |                          |         |           |
| 4193368   | TC-44               | none          | No change   | 5084                 | 10/15/2026             | A        | 0                      |                          |         |           |
| 4194442   | TC-46               | none          | No change   | 6032                 | 10/19/2026             | A        | 0                      |                          |         |           |
| 4199999   | TC-10, TC-50        | none          | Not on file | Not found            |                        |          |                        |                          |         |           |
| 6214877   | TC-25               | none          | Updated     | 2337                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 6235651   | TC-27               | none          | Updated     | 03611                | 11/17/2026             | A        | 0                      |                          |         |           |
| 6235888   | TC-42               | H40           | No change   | 8346                 | 10/15/2026             | A        | 0                      |                          |         |           |
| 6242997   | TC-33               | H20           | No change   | 2799                 | 10/16/2026             | A        | 0                      |                          |         |           |
| 6244434   | TC-40               | none          | Updated     | 00140                | 11/17/2026             | A        | 0                      |                          |         |           |
| 6248604   | TC-24               | none          | Updated     | 7884                 | 11/18/2026             | A        | 0                      |                          |         |           |
| 6276066   | TC-02               | none          | Updated     | 5310                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 6285834   | TC-23               | none          | Updated     | 5075                 | 11/18/2026             | A        | 0                      |                          |         |           |
| 6290831   | TC-26               | H21           | No change   | 02849                | 10/19/2026             | A        | 0                      |                          |         |           |
| 6293619   | TC-39               | none          | Updated     | 0066                 | 11/16/2026             | A        | 0                      |                          |         |           |
| 6296730   | TC-07               | H20           | No change   | 2547                 | 10/15/2026             | A        | 0                      |                          |         |           |

##### 7.4 Whole-run cases

[TABLE]

#### 8 Exit criteria and defects

The procedure passes when:

- every case in section 7 has been run

- every control total agrees (TC-59)

- no Severity 1 or 2 defect is open

- any open Severity 3 or 4 defect has been accepted in writing by the business owner, the Director, Meter Reading and Billing.

Log each defect in the defect tracker under TP-MRV-03 and the case number, on the day found. After a fix, run the failed case and all cases for the same requirement again from a restored test bed, as set out in 6.3.

| **Severity** | **Meaning**                                                  | **Example in this procedure**                                        |
|--------------|--------------------------------------------------------------|----------------------------------------------------------------------|
| 1            | Job fails, or data is lost or corrupted                      | MRVN010 does not finish, or a held read changes the account on MTRI  |
| 2            | Wrong disposition, code or calculated value                  | H20 where A00 is expected, or a high limit of 250% of expected usage |
| 3            | Wrong display or report content that does not affect billing | A limit printed where the report should be blank                     |
| 4            | Cosmetic                                                     | A misspelled heading                                                 |

#### 9 Traceability

##### 9.1 Requirements

[TABLE]

##### 9.2 Cases for each new or changed limit

QS-07 section 3.2 asks for a case one unit below, at, and one unit above each limit.

| **Limit**                                  | **Value**                         | **Requirement** | **One below** | **At** | **One above** |
|--------------------------------------------|-----------------------------------|-----------------|---------------|--------|---------------|
| Residential high                           | 200%                              | MRV-11          | TC-21         | TC-04  | TC-03         |
| Residential low                            | 50%                               | MRV-11          | TC-05         | TC-06  | TC-22         |
| General service high                       | 300%                              | MRV-11          | TC-24         | TC-23  | TC-07         |
| General service low                        | 40%, same value, now set by class | MRV-11          | TC-26         | TC-25  | TC-27         |
| Expected usage below which the cap applies | 10 CCF                            | MRV-18          | TC-28         | TC-29  | TC-30         |
| Cap for low-usage accounts                 | 20 CCF                            | MRV-18          | TC-31         | TC-32  | TC-33         |
| Estimates in a row already on file         | 2                                 | MRV-14          | TC-35         | TC-18  | TC-19         |
| Rollover usage against the high limit      | High limit                        | MRV-07          | TC-37         | TC-36  | TC-38         |
| Usage accepted on an inactive account      | 2 CCF                             | MRV-08          | TC-17         | TC-41  | TC-42         |

#### 10 Revision record

[TABLE]

#### 11 Approval

| **Name**        | **Title**                           | **Signature** | **Date** |
|-----------------|-------------------------------------|---------------|----------|
| Svetlana Murray | Director, Meter Reading and Billing |               |          |
| Hector Crabtree | Release Manager                     |               |          |
| Delia Hall      | Manager, Application Quality        |               |          |

#### Appendix A Working values

In case number order. Previous read, date, type and estimates are the restored values, before the run. Expected usage = base load x days + heat factor x degree days, rounded to a whole CCF, half up. Degree days run from the day after the previous read date through the read date. Limits are 200% and 50% of expected usage for RES, 300% and 40% for GS, each rounded half up. When expected usage is under 10, the high limit is 20 and there is no low limit. Working columns are empty where MRV stops before it works out expected usage.

| **Case** | **Seq.** | **Meter** | **Class**   | **Status** | **Dials** | **Previous read** | **Previous date** | **Type** | **Est. in a row** | **Days** | **Degree days** | **Base load** | **Heat factor** | **Before rounding** | **Expected** | **Low** | **High** |
|----------|----------|-----------|-------------|------------|-----------|-------------------|-------------------|----------|-------------------|----------|-----------------|---------------|-----------------|---------------------|--------------|---------|----------|
| TC-01    | 0001     | 4116620   | RES         | Active     | 4         | 5354              | 10/15             | A        | 0                 | 32       | 427             | 0.739         | 0.2038          | 110.6706            | 111          | 56      | 222      |
| TC-02    | 0002     | 6276066   | GS          | Active     | 4         | 4915              | 10/15             | A        | 0                 | 32       | 427             | 6.443         | 0.4579          | 401.6993            | 402          | 161     | 1206     |
| TC-03    | 0003     | 4161645   | RES         | Active     | 4         | 8266              | 10/15             | A        | 0                 | 32       | 427             | 0.782         | 0.1086          | 71.3962             | 71           | 36      | 142      |
| TC-04    | 0004     | 4147589   | RES         | Active     | 4         | 3884              | 10/16             | A        | 0                 | 32       | 435             | 0.87          | 0.1568          | 96.0480             | 96           | 48      | 192      |
| TC-05    | 0005     | 4143276   | RES         | Active     | 4         | 4297              | 10/16             | A        | 0                 | 32       | 435             | 0.651         | 0.1106          | 68.9430             | 69           | 35      | 138      |
| TC-06    | 0006     | 4163413   | RES         | Active     | 4         | 3681              | 10/16             | A        | 0                 | 32       | 435             | 0.68          | 0.1202          | 74.0470             | 74           | 37      | 148      |
| TC-07    | 0007     | 6296730   | GS          | Active     | 4         | 2547              | 10/15             | A        | 0                 | 32       | 427             | 6.653         | 1.0493          | 660.9471            | 661          | 264     | 1983     |
| TC-08    | 0008     | 4115031   | RES         | Active     | 4         | 1334              | 10/19             | A        | 0                 | 29       | 404             | 0.399         | 0.1955          | 90.5530             | 91           | 46      | 182      |
| TC-09    | 0009     | 4115031   | RES         | Active     | 4         | 1334              | 10/19             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-10    | 0010     | 4199999   | Not on file |            |           |                   |                   |          |                   |          |                 |               |                 |                     |              |         |          |
| TC-11    | 0011     | 4118926   | RES         | Active     | 4         | 1195              | 10/19             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-12    | 0012     | 4187419   | RES         | Active     | 4         | 6050              | 10/19             | A        | 0                 | 30       | 423             | 0.524         | 0.1149          | 64.3227             | 64           | 32      | 128      |
| TC-13    | 0013     | 4138114   | RES         | Active     | 4         | 2884              | 10/19             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-14    | 0014     | 4173382   | RES         | Active     | 4         | 3479              | 10/19             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-16    | 0015     | 4117833   | RES         | Active     | 4         | 8165              | 10/16             | A        | 0                 | 32       | 435             | 0.404         | 0.1673          | 85.7035             | 86           | 43      | 172      |
| TC-17    | 0016     | 4143432   | RES         | Inactive   | 4         | 2417              | 10/15             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-18    | 0017     | 4176331   | RES         | Active     | 4         | 3475              | 10/19             | E        | 2                 | 30       | 423             | 0.755         | 0.1402          | 81.9546             | 82           |         |          |
| TC-19    | 0018     | 4129917   | RES         | Active     | 4         | 4787              | 10/15             | E        | 3                 | 32       | 427             | 0.753         | 0.1121          | 71.9627             | 72           |         |          |
| TC-20    | 0019     | 4173391   | RES         | Inactive   | 4         | 4224              | 10/15             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-21    | 0020     | 4166750   | RES         | Active     | 4         | 8140              | 10/15             | A        | 0                 | 32       | 427             | 0.693         | 0.1794          | 98.7798             | 99           | 50      | 198      |
| TC-22    | 0021     | 4176044   | RES         | Active     | 4         | 3613              | 10/15             | A        | 0                 | 32       | 427             | 0.528         | 0.1401          | 76.7187             | 77           | 39      | 154      |
| TC-23    | 0022     | 6285834   | GS          | Active     | 4         | 2321              | 10/19             | A        | 0                 | 30       | 423             | 8.585         | 1.5605          | 917.6415            | 918          | 367     | 2754     |
| TC-24    | 0023     | 6248604   | GS          | Active     | 4         | 5263              | 10/19             | A        | 0                 | 30       | 423             | 11.538        | 1.2477          | 873.9171            | 874          | 350     | 2622     |
| TC-25    | 0024     | 6214877   | GS          | Active     | 4         | 1969              | 10/15             | A        | 0                 | 32       | 427             | 8.181         | 1.5417          | 920.0979            | 920          | 368     | 2760     |
| TC-26    | 0025     | 6290831   | GS          | Active     | 5         | 02849             | 10/19             | A        | 0                 | 30       | 423             | 12.123        | 1.0762          | 818.9226            | 819          | 328     | 2457     |
| TC-27    | 0026     | 6235651   | GS          | Active     | 5         | 03312             | 10/16             | A        | 0                 | 32       | 435             | 9.214         | 1.0376          | 746.2040            | 746          | 298     | 2238     |
| TC-28    | 0027     | 4170772   | RES         | Active     | 4         | 0786              | 10/15             | A        | 0                 | 32       | 427             | 0.28          | 0               | 8.9600              | 9            | none    | 20       |
| TC-29    | 0028     | 4180540   | RES         | Active     | 4         | 1288              | 10/15             | A        | 0                 | 32       | 427             | 0.31          | 0               | 9.9200              | 10           | 5       | 20       |
| TC-30    | 0029     | 4162857   | RES         | Active     | 4         | 3543              | 10/15             | A        | 0                 | 32       | 427             | 0.34          | 0               | 10.8800             | 11           | 6       | 22       |
| TC-31    | 0030     | 4156568   | RES         | Active     | 4         | 3828              | 10/16             | A        | 0                 | 32       | 435             | 0.19          | 0               | 6.0800              | 6            | none    | 20       |
| TC-32    | 0031     | 4189777   | RES         | Active     | 4         | 0704              | 10/16             | A        | 0                 | 32       | 435             | 0.28          | 0               | 8.9600              | 9            | none    | 20       |
| TC-33    | 0032     | 6242997   | GS          | Active     | 4         | 2799              | 10/16             | A        | 0                 | 32       | 435             | 0.215         | 0               | 6.8800              | 7            | none    | 20       |
| TC-34    | 0033     | 4189618   | RES         | Active     | 4         | 3965              | 10/15             | A        | 0                 | 32       | 427             | 0.25          | 0               | 8.0000              | 8            | none    | 20       |
| TC-35    | 0034     | 4122704   | RES         | Active     | 4         | 7763              | 10/15             | E        | 1                 | 32       | 427             | 0.533         | 0.2011          | 102.9257            | 103          |         |          |
| TC-36    | 0035     | 4159516   | RES         | Active     | 4         | 9931              | 10/16             | A        | 0                 | 32       | 435             | 0.532         | 0.1997          | 103.8935            | 104          | 52      | 208      |
| TC-37    | 0036     | 4133854   | RES         | Active     | 4         | 9947              | 10/19             | A        | 0                 | 30       | 423             | 0.545         | 0.21            | 105.1800            | 105          | 53      | 210      |
| TC-38    | 0037     | 4166895   | RES         | Active     | 4         | 9908              | 10/19             | A        | 0                 | 30       | 423             | 0.723         | 0.1741          | 95.3343             | 95           | 48      | 190      |
| TC-39    | 0038     | 6293619   | GS          | Active     | 4         | 8716              | 10/15             | A        | 0                 | 32       | 427             | 9.85          | 1.142           | 802.8340            | 803          | 321     | 2409     |
| TC-40    | 0039     | 6244434   | GS          | Active     | 5         | 98840             | 10/16             | A        | 0                 | 32       | 435             | 14.2          | 1.806           | 1240.0100           | 1240         | 496     | 3720     |
| TC-41    | 0040     | 4111837   | RES         | Inactive   | 4         | 8177              | 10/16             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-42    | 0041     | 6235888   | GS          | Inactive   | 4         | 8346              | 10/15             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-43    | 0042     | 4154277   | RES         | Inactive   | 4         | 1581              | 10/16             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-44    | 0043     | 4193368   | RES         | Active     | 4         | 5084              | 10/15             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-45    | 0044     | 4160595   | RES         | Active     | 4         | 6764              | 10/15             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-46    | 0045     | 4194442   | RES         | Active     | 4         | 6032              | 10/19             | A        | 0                 |          |                 |               |                 |                     |              |         |          |
| TC-47    | 0046     | 4126508   | RES         | Active     | 4         | 0139              | 10/16             | A        | 0                 | 32       | 435             | 0.612         | 0.148           | 83.9640             | 84           | 42      | 168      |
| TC-48    | 0047     | 4135223   | RES         | Active     | 4         | 7915              | 10/15             | E        | 3                 | 32       | 427             | 0.649         | 0.1698          | 93.2726             | 93           | 47      | 186      |
| TC-49    | 0048     | 4162330   | RES         | Active     | 4         | 9962              | 10/15             | A        | 0                 | 32       | 427             | 0.624         | 0.2033          | 106.7771            | 107          |         |          |
| TC-50    | 0049     | 4199999   | Not on file |            |           |                   |                   |          |                   |          |                 |               |                 |                     |              |         |          |
| TC-51    | 0050     | 4165091   | RES         | Active     | 4         | 1601              | 10/16             | A        | 0                 |          |                 |               |                 |                     |              |         |          |

… (the rest is in the original file)

## TP-MRV-03D\_reads.csv

[Open the file](output/TP-MRV-03D_reads.csv) · CSV table, 2 KB

| H | MRV-IN | QA2 | 20261118 |   |   |   |   |
|---|---|---|---|---|---|---|---|
| D | 0001 | 0412 | 4116620 | 20261116 | 5462 | A |   |
| D | 0002 | 0412 | 6276066 | 20261116 | 5310 | A |   |
| D | 0003 | 0412 | 4161645 | 20261116 | 8409 | A |   |
| D | 0004 | 0418 | 4147589 | 20261117 | 4076 | A |   |
| D | 0005 | 0418 | 4143276 | 20261117 | 4331 | A |   |
| D | 0006 | 0418 | 4163413 | 20261117 | 3718 | A |   |
| D | 0007 | 0412 | 6296730 | 20261116 | 4531 | A |   |
| D | 0008 | 0533 | 4115031 | 20261117 | 1427 | A |   |
| D | 0009 | 0533 | 4115031 | 20261118 | 1431 | A |   |
| D | 0010 | 0412 | 4199999 | 20261116 | 2210 | A |   |
| D | 0011 | 0533 | 4118926 | 20261119 | 1270 | A |   |
| D | 0012 | 0533 | 4187419 | 20261118 | 6050 | A |   |
| D | 0013 | 0533 | 4138114 | 20261118 | 29O8 | M |   |
| D | 0014 | 0533 | 4173382 | 20261118 | 35620 | A |   |
| D | 0015 | 0418 | 4117833 | 20261117 | 8142 | A |   |
| D | 0016 | 0412 | 4143432 | 20261116 | 2418 | A |   |
| D | 0017 | 0533 | 4176331 | 20261118 |   | M | NA |
| D | 0018 | 0412 | 4129917 | 20261116 |   | M | DG |
| D | 0019 | 0412 | 4173391 | 20261116 | 4224 | A |   |
| D | 0020 | 0412 | 4166750 | 20261116 | 8337 | A |   |
| D | 0021 | 0412 | 4176044 | 20261116 | 3653 | A |   |
| D | 0022 | 0533 | 6285834 | 20261118 | 5075 | A |   |
| D | 0023 | 0533 | 6248604 | 20261118 | 7884 | A |   |
| D | 0024 | 0412 | 6214877 | 20261116 | 2337 | A |   |
| D | 0025 | 0533 | 6290831 | 20261118 | 03176 | A |   |
| D | 0026 | 0418 | 6235651 | 20261117 | 03611 | A |   |
| D | 0027 | 0412 | 4170772 | 20261116 | 0787 | A |   |
| D | 0028 | 0412 | 4180540 | 20261116 | 1292 | A |   |
| D | 0029 | 0412 | 4162857 | 20261116 | 3564 | A |   |
| D | 0030 | 0418 | 4156568 | 20261117 | 3847 | A |   |
| D | 0031 | 0418 | 4189777 | 20261117 | 0724 | A |   |
| D | 0032 | 0418 | 6242997 | 20261117 | 2820 | A |   |
| D | 0033 | 0412 | 4189618 | 20261116 | 3965 | A |   |
| D | 0034 | 0412 | 4122704 | 20261116 |   | M | DD |
| D | 0035 | 0418 | 4159516 | 20261117 | 0139 | A |   |
| D | 0036 | 0533 | 4133854 | 20261118 | 0156 | A |   |
| D | 0037 | 0533 | 4166895 | 20261118 | 0099 | A |   |
| D | 0038 | 0412 | 6293619 | 20261116 | 0066 | A |   |
| D | 0039 | 0418 | 6244434 | 20261117 | 00140 | A |   |
| D | 0040 | 0418 | 4111837 | 20261117 | 8179 | A |   |
| D | 0041 | 0412 | 6235888 | 20261116 | 8349 | A |   |
| D | 0042 | 0418 | 4154277 | 20261117 | 1570 | A |   |
| D | 0043 | 0412 | 4193368 | 20261116 |   | M |   |
| D | 0044 | 0412 | 4160595 | 20261015 | 6867 | A |   |
| D | 0045 | 0533 | 4194442 | 20261016 | 6130 | A |   |
| D | 0046 | 0418 | 4126508 | 20261117 | 225 | A |   |
| D | 0047 | 0412 | 4135223 | 20261116 | 8011 | A |   |
| D | 0048 | 0412 | 4162330 | 20261116 |   | M | CV |
| D | 0049 | 0412 | 4199999 | 20261119 | 22X0 | M |   |
| D | 0050 | 0418 | 4165091 | 20261119 | 17X5 | M |   |
| D | 0051 | 0533 | 4115031 | 20261119 | 1436 | A |   |
| D | 0052 | 0418 | 4156385 | 20261016 |   | M | NA |
| D | 0053 | 0533 | 4180801 | 20261118 | 1958 | M | DG |
| D | 0054 | 0533 | 4164929 | 20261118 | 0590 | A |   |
| D | 0055 | 0533 | 4153761 | 20261108 | 2656 | A |   |
| T | 0055 |   |   |   |   |   |   |
