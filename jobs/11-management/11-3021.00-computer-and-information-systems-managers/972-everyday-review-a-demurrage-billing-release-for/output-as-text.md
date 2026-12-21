# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SD-07F\_REL-26-031.docx

[Open the file](output/SD-07F_REL-26-031.docx) · Word document, 48 KB

#### Part A. Submission (programmer)

| **Release**          | REL-26-031, DMG 4.2                    | **Submitted**      | 05/18/2026, Zachary Burns                             |
|----------------------|----------------------------------------|--------------------|-------------------------------------------------------|
| **Subject**          | Import demurrage, Item 340 Revision 13 | **Specification**  | FS-DMG-042 v1.1, approved 04/24/2026                  |
| **Window requested** | Saturday 05/30/2026, 22:00 to 24:00    | **First live run** | Sunday 05/31/2026, 00:30, for gate-outs of 05/30/2026 |

##### A1. Items submitted

| **Item**  | **Description**                                 | **Version**       | **Author** | **File**                   |
|-----------|-------------------------------------------------|-------------------|------------|----------------------------|
| SC-DMG-07 | System chart and DMR210 program chart, 2 sheets | Rev D, 05/01/2026 | K. Owens   | SC-DMG-07_System_Chart.pdf |
| DMR205    | Table changes and Revision 13 rate load         | 4.2.0             | Z. Burns   | DMR205.sql                 |
| DMR210    | Demurrage assessment                            | 4.2.2             | Z. Burns   | DMR210.py                  |
| DMR220    | Posting to accounts receivable                  | 4.2.0             | Z. Burns   | DMR220.sql                 |

##### A2. Testing and acceptance

| **Step**             | **By**                                  | **Date**            | **Remarks**                                       |
|----------------------|-----------------------------------------|---------------------|---------------------------------------------------|
| System test          | George Gonzales, QA Analyst             | 05/11 to 05/13/2026 | 20 cases, 20 passed. See DMG42_Test_Results.xlsx. |
| Parallel run         | George Gonzales, QA Analyst             | 05/12/2026          | 58 units, no differences against 4.1.0.           |
| DBA review of DMR205 | Randy Bailey, Database Administrator    | 05/14/2026          | Transaction and already-loaded check added.       |
| Business acceptance  | Doris Knight, Director, Revenue Billing | 05/13/2026          | Accepted on the results above.                    |

##### A3. Implementation plan, 05/30/2026

| **Step** | **Time** | **Action**                                                                                         | **Owner**                      |
|----------|----------|----------------------------------------------------------------------------------------------------|--------------------------------|
| 1        | 22:00    | Confirm the 05/30 00:30 run of DMR2_NIGHTLY ended normally. Disable the job.                       | Dennis Pruitt, Operations      |
| 2        | 22:10    | Run DMR205 on BILLING. Check the row counts: Revision 12, 10 rows; Revision 13, 15 rows.           | Randy Bailey, DBA              |
| 3        | 22:25    | Copy DMR210 4.2.2 to the production library.                                                       | Dennis Pruitt, Operations      |
| 4        | 22:35    | Create the 4.2.0 procedure usp_DMR220_PostDemurrage on BILLING.                                    | Randy Bailey, DBA              |
| 5        | 22:45    | Run DMR210 for 05/29 into a test folder. Compare with the production files for 05/29. Do not post. | Kavita Owens and Dennis Pruitt |
| 6        | 23:15    | Enable the job. Record completion in the Operations log.                                           | Dennis Pruitt, Operations      |

##### A4. Backout plan

Decision by 23:30, Zachary Burns and Dennis Pruitt. Restore DMR210 4.1.0 and the 4.1.0 procedure usp_DMR220_PostDemurrage from the program library. Enable the job. About 15 minutes.

##### A5. Operations instructions

Runs daily at 00:30 for the previous day. Normal run time is 12 minutes. If any step fails, page the Revenue Systems on-call programmer. After the cause is corrected, restart the job at step 010 for the same processing date.

#### Part B. Review (Manager, Application Systems)

##### B1. Checklist

Result: Met, Not met or N/A. Give finding numbers from B2 where not met.

| **SD-07** | **Criterion**                                                              | **Result** | **Findings**       | **Remarks**                                                                                                                                                              |
|-----------|----------------------------------------------------------------------------|------------|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.1       | Charts show every input, process, output and decision; all exits labeled   | Not met    | 13, 14             | One decision exit missing and one input table not shown, both on sheet 1. Sheet 2 is complete.                                                                           |
| 4.2       | Charts, specification and programs agree                                   | Not met    | 1, 2, 4, 6, 10, 14 | Chart and specification agree on the rules. The programs depart from both.                                                                                               |
| 4.3       | Programs carry out every approved requirement                              | Not met    | 1, 2, 3, 4, 6, 7   | BR-02, 06, 09, 10, 11 and 12 are not carried out. DMR210 4.2.2 was run on the QA test units for this review. DMR205 and DMR220 were read, not run.                       |
| 4.4       | Every input record accounted for; control totals between steps             | Not met    | 4, 6               | Containers can drop out of DMR210 and DMR220 unreported.                                                                                                                 |
| 4.5       | Job can be rerun; restart instructions correct                             | Not met    | 7                  | DMR210 reruns safely. DMR220 does not.                                                                                                                                   |
| 4.6       | No credentials in source                                                   | Not met    | 5                  | DMR210 only. None in DMR205 or DMR220.                                                                                                                                   |
| 4.7       | Rates and dates in tables and agree with the specification                 | Met        |                    | All 15 Revision 13 rates, the free days and the effective dates in DMR205 agree with FS-DMG-042, section 4. The fault in choosing the revision is in DMR210 (finding 1). |
| 4.8       | Program header current                                                     | Not met    | 9                  | DMR205 only. DMR210 and DMR220 headers are current.                                                                                                                      |
| 4.9       | System tests cover every requirement, with boundary, error and rerun cases | Not met    | 9, 12              | The cases that would have shown findings 1, 2, 6 and 7 were not run.                                                                                                     |
| 4.10      | Test and acceptance done on the versions submitted                         | Not met    | 9, 11              | DMR210 was tested at 4.2.1, not 4.2.2. DMR205 was changed after the test.                                                                                                |
| 4.11      | Implementation steps complete, owned, timed and checked                    | Not met    | 15                 | Order, owners and times are given. The checks are incomplete.                                                                                                            |
| 4.12      | Backout reverses every step                                                | Not met    | 8                  | DMR205 is not reversed.                                                                                                                                                  |

##### B2. Findings

Add rows as needed.

[TABLE]

##### B3. Retest required

[TABLE]

##### B4. Disposition

| **Item**           | **Version** | **Disposition**              | **Remarks**                                                                                                                                            |
|--------------------|-------------|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| SC-DMG-07          | Rev D       | **Approved with conditions** | Findings 13 and 14, Class 2. I will check Rev E before promotion. No retest.                                                                           |
| DMR205             | 4.2.0       | **Returned**                 | Findings 8 and 9, Class 1; 10, Class 2. Rates, free days and dates are correct.                                                                        |
| DMR210             | 4.2.2       | **Returned**                 | Findings 1 to 5, 11 and 12, Class 1.                                                                                                                   |
| DMR220             | 4.2.0       | **Returned**                 | Findings 6, 7 and 12, Class 1.                                                                                                                         |
| Release REL-26-031 | DMG 4.2     | **Returned**                 | Lowest disposition of any item. Correct all 15 findings, retest by B3, obtain new acceptance, and resubmit complete, with Part A revised (finding 15). |

##### B5. Effect on the window requested

[TABLE]

##### B6. Signature

| **Reviewed by** | Adaeze Delgado | **Title** | Manager, Application Systems |
|-----------------|----------------|-----------|------------------------------|
| **Signature**   | Adaeze Delgado | **Date**  | 05/19/2026                   |
