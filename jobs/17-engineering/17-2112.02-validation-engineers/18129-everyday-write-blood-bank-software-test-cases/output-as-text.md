# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TS-BB-022\_Rev1\_ModifyLabel\_TestCases.docx

[Open the file](output/TS-BB-022_Rev1_ModifyLabel_TestCases.docx) · Word document, 186 KB

**Test Case Set TS-BB-022**

CrossBench TS 6.2, Modify & Label module. User acceptance testing.

| **Document**        | TS-BB-022                    | **Revision**           | 1, for approval                                                     |
|---------------------|------------------------------|------------------------|---------------------------------------------------------------------|
| **Validation plan** | VP-BB-022 Rev 1              | **Requirements**       | URS-BB-022 Rev 2                                                    |
| **Configuration**   | CFG-BB-022 v3                | **Unit load**          | VAL-LOAD-03, loaded 04 Jan 2027 after 17:00                         |
| **Screen guide**    | HS-G-114, issued 01 Dec 2026 | **Form**               | F-QA-118 Rev 4                                                      |
| **Environment**     | VAL                          | **Execution**          | 05 to 08 Jan 2027, 08:00 to 12:00                                   |
| **Test cases**      | 38, TC-ML-01 to TC-ML-38     | **Estimated run time** | 1325 min (22.1 tester-hours). The plan allows 24 for the first run. |

**Contents**

| **Run list**            | All test cases in run order for each tester, notes for testers, and reserve units for repeats                      |
|-------------------------|--------------------------------------------------------------------------------------------------------------------|
| **Test cases**          | TC-ML-01 to TC-ML-18 for Kimberly Crawford, TC-ML-19 to TC-ML-38 for Austin Delgado, each on form F-QA-118         |
| **Traceability matrix** | Every requirement in URS-BB-022 with its risk class, test cases and steps; modification rules; Unit History events |

**Prepared by**

| **Name**   | **Title**                                           | **Signature** | **Date** |
|------------|-----------------------------------------------------|---------------|----------|
| Kenneth Li | Validation Engineering, Constitution Blood Services |               |          |

**Approved for execution**

| **Name**             | **Title**                    | **Signature** | **Date** |
|----------------------|------------------------------|---------------|----------|
| Melissa Wagner       | Manager, Transfusion Service |               |          |
| Carmen Lindqvist, MD | Medical Director             |               |          |
| Jean Lawson          | Quality Assurance            |               |          |

**Revision history**

| **Revision** | **Change**  |
|--------------|-------------|
| 1            | First issue |

#### **Run list: Kimberly Crawford, account VALTECH1**

Run the cases in this order. The two testers work at the same time on separate workstations. Start times are estimates. Friday 08 Jan 2027 is held for repeats.

[TABLE]

#### **Run list: Austin Delgado, account VALTECH2**

[TABLE]

#### **Notes for testers**

| **Clock**             | Each login puts the test clock back to 05 JAN 2027 08:00. Set it again every time you log in, as the steps say.                                                                                                                                  |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Session times out** | If M402 shows outside TC-ML-37, the open work is gone. Log in on the same account, set the clock to the last time given in the case, and go back to the step that opened the screen. Note it in Actual result.                                   |
| **Scanning**          | Use the bar code sheets in the validation binder unless the step says "from its new label". New labels are attached to the case that printed them, so keep the finished cases with you. Thawed cryo has no new label. Use its binder sheet.      |
| **Verify Label**      | If a message shows before you have scanned all three bar codes, stop scanning and record it.                                                                                                                                                     |
| **One printer**       | Both workstations print on LBL-BB2. Check the unit number on a label before you take it.                                                                                                                                                         |
| **Unit History**      | The screen guide does not give the exact words in the Action column. Check the user, time, values and reason code against the step, and that the action means the same thing.                                                                    |
| **Step fails**        | If you do not see the expected result, mark Fail and stop the case, even if you think the case is wrong. Call Diana Lewis and open a deviation on F-QA-121. Do not start a case that lists the failed one under Run first.                       |
| **Lead account**      | Diana Lewis is present for steps on VALLEAD. Wednesday: TC-ML-08 from about 08:22, TC-ML-09 from about 09:23. Thursday: TC-ML-13 from about 08:10, TC-ML-33 from about 08:50, TC-ML-34 from about 09:22. Only one tester uses VALLEAD at a time. |
| **07 JAN 2027**       | Do not set the clock to this date except where a step says so. TC-ML-38 counts every modification made on it.                                                                                                                                    |
| **Passwords**         | From Michelle Munoz each morning.                                                                                                                                                                                                                |

##### **Reserve units for repeats**

Use a reserve only when Diana Lewis tells you to repeat a case. The steps stay the same. Use the unit, clock and expiration below in place of those in the case. A unit marked once only appears in more than one row. It goes to whichever row needs it first.

[TABLE]

Single cryo unit lost before its pool is completed (TC-ML-28, TC-ML-31): use W2068 26 357624 1, W2068 26 357761 K, W2068 26 373620 9 in that order, at the same times. Call Kenneth Li for the new pool volume. These units cannot stand in for W2068 26 106291 J.

**Validation Test Case**

| **Test case no.**                         | TC-ML-01                                                               | **Title**                    | Irradiate red cells: calculated expiration and label |
|-------------------------------------------|------------------------------------------------------------------------|------------------------------|------------------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label                                     | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03                      |
| **Requirements covered**                  | MOD-01, MOD-02, MOD-03, MOD-04, MOD-06, MOD-08, LAB-01, LAB-02, AUD-01 | **Risk class**               | H, M                                                 |
| **Test type (Normal / Negative / Limit)** | Normal, Negative, Limit                                                | **Estimated run time (min)** | 30                                                   |

| **Objective**                                                 | Show that irradiated red cells expire 28 days from the Event Time when the source unit lasts longer, and that the new label is right. |
|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Account VALTECH1 (MLS). No earlier case needed. Bar code sheets from the validation binder. Printer LBL-BB2. Clock is set at step 2.  |

**Test data**

| **Unit / item**   | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|-------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 501025 R | RBC-LR                | O Pos      | 03 FEB 2027 23:59 | Available           | 3 to 13           |
| IRR-01            | Irradiator            |            |                   | In Service          | 6                 |

**Steps**

[TABLE]

**Evidence attached**

| **Item**                              | **Attached at step** | **No. of pages** |
|---------------------------------------|----------------------|------------------|
| Screen print, Modification list       | 4                    |                  |
| Label, W2068 26 501025 R              | 11                   |                  |
| Unit History print, W2068 26 501025 R | 13                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

**Validation Test Case**

| **Test case no.**                         | TC-ML-02                               | **Title**                    | Irradiate red cells: source expiration at and inside the 28 days |
|-------------------------------------------|----------------------------------------|------------------------------|------------------------------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label     | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03                                  |
| **Requirements covered**                  | MOD-03, MOD-06, LAB-01, LAB-02, AUD-01 | **Risk class**               | H                                                                |
| **Test type (Normal / Negative / Limit)** | Normal, Limit                          | **Estimated run time (min)** | 40                                                               |

| **Objective**                                                 | Show that the new expiration is never later than the source unit expiration. The first unit expires on day 28 itself, the second one day sooner. |
|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Account VALTECH1 (MLS). No earlier case needed. Bar code sheets from the validation binder. Printer LBL-BB2. Clock is set at step 2.             |

**Test data**

| **Unit / item**   | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|-------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 500765 8 | RBC-LR                | A Pos      | 02 FEB 2027 23:59 | Available           | 3 to 10, 19       |
| IRR-01            | Irradiator            |            |                   | In Service          | 5, 13             |
| W2068 26 499505 D | RBC-LR                | O Pos      | 01 FEB 2027 23:59 | Available           | 11 to 18, 20      |

**Steps**

[TABLE]

**Evidence attached**

| **Item**                              | **Attached at step** | **No. of pages** |
|---------------------------------------|----------------------|------------------|
| Label, W2068 26 500765 8              | 9                    |                  |
| Label, W2068 26 499505 D              | 17                   |                  |
| Unit History print, W2068 26 500765 8 | 19                   |                  |
| Unit History print, W2068 26 499505 D | 20                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

**Validation Test Case**

| **Test case no.**                         | TC-ML-03                                       | **Title**                    | Irradiate red cells: Event Time on each side of midnight |
|-------------------------------------------|------------------------------------------------|------------------------------|----------------------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label             | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03                          |
| **Requirements covered**                  | MOD-02, MOD-04, MOD-06, LAB-01, LAB-02, AUD-01 | **Risk class**               | H                                                        |
| **Test type (Normal / Negative / Limit)** | Normal, Limit                                  | **Estimated run time (min)** | 30                                                       |

| **Objective**                                                 | Show that the date of the Event Time, not the date of entry, is day 0.                                                               |
|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Account VALTECH1 (MLS). No earlier case needed. Bar code sheets from the validation binder. Printer LBL-BB2. Clock is set at step 2. |

**Test data**

| **Unit / item**   | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|-------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 502285 8 | RBC-LR                | O Neg      | 04 FEB 2027 23:59 | Available           | 3 to 14           |
| IRR-01            | Irradiator            |            |                   | In Service          | 5                 |

**Steps**

[TABLE]

**Evidence attached**

| **Item**                              | **Attached at step** | **No. of pages** |
|---------------------------------------|----------------------|------------------|
| Label, W2068 26 502285 8              | 12                   |                  |
| Unit History print, W2068 26 502285 8 | 14                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

**Validation Test Case**

| **Test case no.**                         | TC-ML-04                           | **Title**                    | Event Time: 60 minute limit and future times |
|-------------------------------------------|------------------------------------|------------------------------|----------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03              |
| **Requirements covered**                  | MOD-02, MOD-06, MOD-08             | **Risk class**               | H, M                                         |
| **Test type (Normal / Negative / Limit)** | Normal, Negative, Limit            | **Estimated run time (min)** | 45                                           |

| **Objective**                                                 | Show that an Event Time from 60 minutes ago up to the current minute is taken, and that earlier and future times are refused. |
|---------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Account VALTECH1 (MLS). No earlier case needed. Bar code sheets from the validation binder. Clock is set at step 2.           |

**Test data**

| **Unit / item**   | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|-------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 504805 Y | RBC-LR                | O Pos      | 06 FEB 2027 23:59 | Available           | 3 to 21           |
| CW-01             | Cell washer           |            |                   | In Service          | 5                 |
| SAL-26J114        | Saline lot            |            | 30 SEP 2027       | Released            | 6                 |

**Steps**

[TABLE]

**Evidence attached**

| **Item**           | **Attached at step** | **No. of pages** |
|--------------------|----------------------|------------------|
| Screen print, M105 | 9                    |                  |
| Screen print, M105 | 11                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

**Validation Test Case**

| **Test case no.**                         | TC-ML-05                                                       | **Title**                    | Wash red cells: calculated expiration and label |
|-------------------------------------------|----------------------------------------------------------------|------------------------------|-------------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label                             | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03                 |
| **Requirements covered**                  | MOD-02, MOD-03, MOD-04, MOD-06, MOD-08, LAB-01, LAB-02, AUD-01 | **Risk class**               | H, M                                            |
| **Test type (Normal / Negative / Limit)** | Normal                                                         | **Estimated run time (min)** | 30                                              |

| **Objective**                                                 | Show that washed red cells expire 24 hours from the minute the bag was entered, and that the new label is right.                     |
|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Account VALTECH1 (MLS). No earlier case needed. Bar code sheets from the validation binder. Printer LBL-BB2. Clock is set at step 2. |

**Test data**

| **Unit / item**   | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|-------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 481578 S | RBC-LR                | O Pos      | 16 JAN 2027 23:59 | Available           | 3 to 13           |
| CW-01             | Cell washer           |            |                   | In Service          | 6                 |
| SAL-26J114        | Saline lot            |            | 30 SEP 2027       | Released            | 7                 |

**Steps**

[TABLE]

**Evidence attached**

| **Item**                              | **Attached at step** | **No. of pages** |
|---------------------------------------|----------------------|------------------|
| Label, W2068 26 481578 S              | 11                   |                  |
| Unit History print, W2068 26 481578 S | 13                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

**Validation Test Case**

| **Test case no.**                         | TC-ML-06                                       | **Title**                    | Wash red cells: source expiration inside the 24 hours |
|-------------------------------------------|------------------------------------------------|------------------------------|-------------------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label             | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03                       |
| **Requirements covered**                  | MOD-03, MOD-06, MOD-08, LAB-01, LAB-02, AUD-01 | **Risk class**               | H, M                                                  |
| **Test type (Normal / Negative / Limit)** | Normal, Limit                                  | **Estimated run time (min)** | 25                                                    |

| **Objective**                                                 | Show that washing does not extend a unit past its source expiration.                                                                 |
|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Account VALTECH1 (MLS). No earlier case needed. Bar code sheets from the validation binder. Printer LBL-BB2. Clock is set at step 2. |

**Test data**

| **Unit / item**   | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|-------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 468540 8 | RBC-LR                | A Pos      | 05 JAN 2027 23:59 | Available           | 3 to 12           |
| CW-01             | Cell washer           |            |                   | In Service          | 5                 |
| SAL-26J114        | Saline lot            |            | 30 SEP 2027       | Released            | 6                 |

**Steps**

[TABLE]

**Evidence attached**

| **Item**                              | **Attached at step** | **No. of pages** |
|---------------------------------------|----------------------|------------------|
| Label, W2068 26 468540 8              | 10                   |                  |
| Unit History print, W2068 26 468540 8 | 12                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

**Validation Test Case**

| **Test case no.**                         | TC-ML-07                               | **Title**                    | Wash irradiated red cells: source expiration inside the 24 hours |
|-------------------------------------------|----------------------------------------|------------------------------|------------------------------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label     | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03                                  |
| **Requirements covered**                  | MOD-03, MOD-06, MOD-08, LAB-01, LAB-02 | **Risk class**               | H, M                                                             |
| **Test type (Normal / Negative / Limit)** | Normal, Limit                          | **Estimated run time (min)** | 25                                                               |

| **Objective**                                                 | Show that washing does not extend an irradiated unit past its source expiration.                                                     |
|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Account VALTECH1 (MLS). No earlier case needed. Bar code sheets from the validation binder. Printer LBL-BB2. Clock is set at step 2. |

**Test data**

| **Unit / item**   | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|-------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 475566 4 | RBC-LR-IRR            | O Pos      | 05 JAN 2027 23:59 | Available           | 3 to 11           |
| CW-01             | Cell washer           |            |                   | In Service          | 5                 |
| SAL-26J114        | Saline lot            |            | 30 SEP 2027       | Released            | 6                 |

**Steps**

| **Step** | **Action**                                                                                                                 | **Expected result**                                                                    | **Req.** | **Actual result** | **Pass / Fail** | **Initials / date** |
|----------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------|-------------------|-----------------|---------------------|
| 1        | Log in as VALTECH1.                                                                                                        | Main menu shows. User VALTECH1 and role MLS at top right.                              |          |                   |                 |                     |
| 2        | Open Tools \> Test Clock. Enter 05 JAN 2027 10:00. Press Set.                                                              | Clock at top right reads 05 JAN 2027 10:00.                                            |          |                   |                 |                     |
| 3        | Open Inventory \> Modify. Scan unit W2068 26 475566 4.                                                                     | RBC-LR-IRR, O Pos, 314 mL, expiration 05 JAN 2027 23:59, status Available. No message. |          |                   |                 |                     |
| 4        | Choose Wash.                                                                                                               | Event Time fills with 05 JAN 2027 10:00.                                               | MOD-06   |                   |                 |                     |
| 5        | Select cell washer CW-01.                                                                                                  | CW-01 is selected.                                                                     |          |                   |                 |                     |
| 6        | Type saline lot SAL-26J114.                                                                                                | SAL-26J114 is accepted. No message.                                                    | MOD-08   |                   |                 |                     |
| 7        | Type final volume 280.                                                                                                     | Final volume reads 280 mL.                                                             |          |                   |                 |                     |
| 8        | Press Calculate.                                                                                                           | New expiration fills with 05 JAN 2027 23:59.                                           | MOD-03   |                   |                 |                     |
| 9        | Press Complete.                                                                                                            | Label prints on LBL-BB2. Component RBC-WSH-IRR, status Label Pending.                  | LAB-02   |                   |                 |                     |
| 10       | Read the unit number and expiration on the new label.                                                                      | Unit number W2068 26 475566 4. Expiration 05 JAN 2027 23:59. Attach label.             | LAB-01   |                   |                 |                     |
| 11       | Open Inventory \> Verify Label. Select W2068 26 475566 4. Scan the DIN, product and expiration bar codes on the new label. | Message M201 "Label verified. Unit is Available."                                      | LAB-02   |                   |                 |                     |

**Evidence attached**

| **Item**                 | **Attached at step** | **No. of pages** |
|--------------------------|----------------------|------------------|
| Label, W2068 26 475566 4 | 10                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

**Validation Test Case**

| **Test case no.**                         | TC-ML-08                                                                       | **Title**                    | Undo: Lead only, with a reason, and only before the label is verified |
|-------------------------------------------|--------------------------------------------------------------------------------|------------------------------|-----------------------------------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label                                             | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03                                       |
| **Requirements covered**                  | MOD-02, MOD-04, MOD-06, MOD-08, MOD-09, LAB-01, LAB-02, LAB-03, SEC-01, AUD-01 | **Risk class**               | H, M                                                                  |
| **Test type (Normal / Negative / Limit)** | Normal, Negative                                                               | **Estimated run time (min)** | 75                                                                    |

| **Objective**                                                 | Show that the Lead role can undo a modification with a reason code until the label is verified, that the unit is fully restored, and that other cases are refused.              |
|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Accounts VALTECH1 (MLS), VALLEAD (Lead, Diana Lewis present). No earlier case needed. Bar code sheets from the validation binder. Printer LBL-BB2. Clock is set at steps 2, 13. |

**Test data**

| **Unit / item**    | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|--------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 508585 \* | RBC-LR                | A Pos      | 09 FEB 2027 23:59 | Available           | 3 to 11, 14 to 36 |
| CW-01              | Cell washer           |            |                   | In Service          | 5                 |
| SAL-26J114         | Saline lot            |            | 30 SEP 2027       | Released            | 6                 |
| IRR-01             | Irradiator            |            |                   | In Service          | 21                |

**Steps**

[TABLE]

**Evidence attached**

| **Item**                               | **Attached at step** | **No. of pages** |
|----------------------------------------|----------------------|------------------|
| Washed label, W2068 26 508585 \*       | 10                   |                  |
| Screen print, M401 on VALTECH1         | 11                   |                  |
| Screen print, M210                     | 17                   |                  |
| Irradiated label, W2068 26 508585 \*   | 25                   |                  |
| Screen print, M211 at Available        | 28                   |                  |
| Reprinted label, W2068 26 508585 \*    | 32                   |                  |
| Screen print, M211 at Label Pending    | 34                   |                  |
| Unit History print, W2068 26 508585 \* | 36                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

**Validation Test Case**

| **Test case no.**                         | TC-ML-09                           | **Title**                    | Issue: up to the expiration minute, then blocked for every role |
|-------------------------------------------|------------------------------------|------------------------------|-----------------------------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03                                 |
| **Requirements covered**                  | ISS-01, ISS-02, SEC-01, AUD-01     | **Risk class**               | H                                                               |
| **Test type (Normal / Negative / Limit)** | Normal, Negative, Limit            | **Estimated run time (min)** | 40                                                              |

| **Objective**                                                 | Show that a modified unit can be issued up to and including its expiration minute, is blocked from the next minute, and that the Lead role cannot override.                                                     |
|---------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Accounts VALTECH1 (MLS), VALLEAD (Lead, Diana Lewis present). Run TC-ML-05 first. New label of W2068 26 481578 S from TC-ML-05. Bar code sheets from the validation binder. Clock is set at steps 2, 6, 10, 14. |

**Test data**

| **Unit / item**   | **Component or type**                         | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps**      |
|-------------------|-----------------------------------------------|------------|-------------------|---------------------|------------------------|
| 99000101          | Patient ZZTEST, ALPHA, no special requirement | AB Pos     |                   |                     | 3, 7, 11, 15           |
| W2068 26 481578 S | RBC-WSH                                       | O Pos      | 06 JAN 2027 09:47 | Available           | 4, 8, 12, 13, 16 to 18 |

**Steps**

[TABLE]

**Evidence attached**

| **Item**                              | **Attached at step** | **No. of pages** |
|---------------------------------------|----------------------|------------------|
| Screen print, M301 on VALTECH1        | 4                    |                  |
| Screen print, M301 on VALLEAD         | 8                    |                  |
| Unit History print, W2068 26 481578 S | 18                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

**Validation Test Case**

| **Test case no.**                         | TC-ML-10                                                               | **Title**                    | Wash irradiated red cells: calculated expiration and label |
|-------------------------------------------|------------------------------------------------------------------------|------------------------------|------------------------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Modify & Label                                     | **Configuration**            | CFG-BB-022 v3, load VAL-LOAD-03                            |
| **Requirements covered**                  | MOD-01, MOD-02, MOD-03, MOD-04, MOD-06, MOD-08, LAB-01, LAB-02, AUD-01 | **Risk class**               | H, M                                                       |
| **Test type (Normal / Negative / Limit)** | Normal                                                                 | **Estimated run time (min)** | 30                                                         |

| **Objective**                                                 | Show that washed irradiated red cells expire 24 hours from bag entry and keep IRRADIATED on the label.                               |
|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Account VALTECH1 (MLS). No earlier case needed. Bar code sheets from the validation binder. Printer LBL-BB2. Clock is set at step 2. |

**Test data**

| **Unit / item**   | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|-------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 486933 G | RBC-LR-IRR            | A Pos      | 15 JAN 2027 23:59 | Available           | 3 to 13           |
| CW-01             | Cell washer           |            |                   | In Service          | 6                 |
| SAL-26J114        | Saline lot            |            | 30 SEP 2027       | Released            | 7                 |

**Steps**

[TABLE]

**Evidence attached**

| **Item**                              | **Attached at step** | **No. of pages** |
|---------------------------------------|----------------------|------------------|

… (the rest is in the original file)
