# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OUTORD-07\_v4.0.sql

[Open the file](output/OUTORD-07_v4.0.sql) · SQL code, 9 KB

```
/* =====================================================================
   QUERY ID     : OUTORD-07
   TITLE        : Outstanding Physician Orders
   VERSION      : 4.0
   STATUS       : Pending approval
   OWNER        : Health Information Management
   AUTHOR       : D. Kelley
   EFFECTIVE    : 2026-06-29
   SOURCE       : HHREPT reporting extract (HomePath Clinical 12.2)
   PARAMETERS   : :as_of_date  Text, YYYY-MM-DD. Required. The date the
                               extract runs through
                  :branch_id   Text. One branch, after any branch merger
                               has been applied. NULL gives all branches
   OUTPUT       : one line per outstanding order, by branch, physician,
                  order date and order number
   ---------------------------------------------------------------------
   REVISION HISTORY
   1.0  2018-08-20  L. Stevens   First release
   2.0  2020-01-06  L. Stevens   Physician fax added; 485 addendum included
   3.0  2021-11-15  A. Jenkins   Moved to HHREPT extract; aging groups added
   3.1  2022-06-13  A. Jenkins   ZZ training records removed
   3.2  2023-03-06  A. Jenkins   Hospice orders moved to HSPORD-02
   4.0  2026-06-29  D. Kelley    CR-2026-0148. Order types taken from the
                                 order type table; one line per order;
                                 list status, follow-up step and bill
                                 status added; aging groups removed;
                                 discharged patients included; all training
                                 patients removed; closed branches listed
                                 under the branch they merged into; primary
                                 office only; as-of date and branch made
                                 parameters
   ===================================================================== */
WITH
/* Which orders are outstanding. One row per order. */
outstanding AS (
    SELECT o.order_no,
           o.cert_id,
           o.physician_id,
           o.order_date,
           t.description                            AS order_type,
           t.category,
           /* Item 3: list status, from the order status */
           CASE o.status_code
                WHEN 'RS' THEN 'NOT SENT'
                WHEN 'SN' THEN 'AWAITING SIGNATURE'
                WHEN 'RT' THEN 'RETURNED'
                WHEN 'RC' THEN 'DATE MISSING'
           END                                      AS list_status,
           /* Item 6: a closed branch's orders go to the branch it merged into */
           COALESCE(ob.merged_into, ob.branch_id)   AS branch_id,
           p.mrn,
           p.last_name || ', ' || p.first_name      AS patient_name,
           y.payer_class,
           y.hold_for_orders
    FROM   order_hdr o
    JOIN   order_type t   ON  t.type_code    = o.type_code
                          AND t.sig_required = 'Y'  /* Item 1: rule and description come from the table */
    JOIN   admission a    ON  a.admission_id = o.admission_id
    JOIN   branch ob      ON  ob.branch_id   = a.branch_id
    JOIN   patient p      ON  p.patient_id   = a.patient_id
    JOIN   payer y        ON  y.payer_id     = a.payer_id
           /* Item 3: approved and not yet back with a signature and a signature date.
              Drafts, voided and completed orders are left off, and so are orders
              received back with a date. The extract holds a missing date as NULL
              or as an empty string; both count as missing. */
    WHERE (o.status_code IN ('RS', 'SN', 'RT')
           OR (o.status_code = 'RC' AND COALESCE(o.signature_date, '') = ''))
           /* Item 5: home health only; active and discharged patients, not
              non-admits; no training patients */
    AND    a.service_line = 'HH'
    AND    a.status IN ('A', 'D')
    AND    p.is_test = 0
),
/* Item 2: first and latest date sent and number of times sent. The portal's
   automatic reminder (RMD) is not a sending and is not counted. */
sent AS (
    SELECT e.order_no,
           date(MIN(e.event_ts))                    AS first_sent_date,
           date(MAX(e.event_ts))                    AS last_sent_date,
           COUNT(*)                                 AS times_sent
    FROM   outstanding q
    JOIN   order_event e  ON  e.order_no = q.order_no
                          AND e.event_code IN ('SNT', 'RSN')
    GROUP BY e.order_no
),
/* Item 3: the reason given with the latest return (return_rank 1), for orders
   whose list status is RETURNED */
returned AS (
    SELECT e.order_no,
           r.description                            AS return_reason,
           ROW_NUMBER() OVER (PARTITION BY e.order_no
                              ORDER BY e.event_ts DESC, e.event_id DESC) AS return_rank
    FROM   outstanding q
    JOIN   order_event e  ON  e.order_no = q.order_no
                          AND e.event_code = 'RTN'
    LEFT JOIN reason r    ON  r.reason_code = e.reason_code
    WHERE  q.list_status = 'RETURNED'
),
/* Item 7: the 30-day periods each order affects, for payers that hold claims.
   A plan of care affects every period of its certification period; any other
   order affects the period that contains its order date. NA periods are ignored.
   A period has ended if its last day is on or before the as-of date. */
affected AS (
    SELECT q.order_no,
           bp.period_from,
           CASE WHEN bp.claim_status IN ('BL', 'PD') THEN 1   /* BILLED */
                WHEN bp.period_to <= :as_of_date     THEN 2   /* HOLD   */
                ELSE 3                                        /* OPEN   */
           END                                      AS bill_rank
    FROM   outstanding q
    JOIN   billing_period bp  ON  bp.cert_id = q.cert_id
                              AND bp.claim_status <> 'NA'
                              AND (q.category = 'POC'
                                   OR q.order_date BETWEEN bp.period_from AND bp.period_to)
    WHERE  q.hold_for_orders = 'Y'
),
/* Item 7: BILLED before HOLD before OPEN; then the earlier period (pick 1) */
bill AS (
    SELECT x.order_no,
           x.period_from,
           x.bill_rank,
           ROW_NUMBER() OVER (PARTITION BY x.order_no
                              ORDER BY x.bill_rank, x.period_from) AS pick
    FROM   affected x
)
/* Item 9: columns and sort order */
SELECT q.branch_id,
       b.branch_name,
       q.mrn,
       q.patient_name,
       q.payer_class,
       d.last_name || ', ' || d.first_name || ', ' || d.credential AS physician_name,
       f.practice_name,
       f.phone                                      AS office_phone,
       f.fax                                        AS office_fax,
       q.order_no,
       q.order_type,
       q.order_date,
       q.list_status,
       r.return_reason,
       s.first_sent_date,
       s.last_sent_date,
       COALESCE(s.times_sent, 0)                    AS times_sent,
       /* Item 4: age from the order date, which is day 0 (HIM-410, section 2) */
       CAST(julianday(:as_of_date) - julianday(q.order_date) AS INTEGER) AS age_days,
       /* Item 4: follow-up step (HIM-410, section 3) */
       CASE WHEN julianday(:as_of_date) - julianday(q.order_date) >= 30 THEN 4
            WHEN julianday(:as_of_date) - julianday(q.order_date) >= 21 THEN 3
            WHEN julianday(:as_of_date) - julianday(q.order_date) >= 14 THEN 2
            WHEN julianday(:as_of_date) - julianday(q.order_date) >=  7 THEN 1
            ELSE 0
       END                                          AS followup_step,
       /* Item 7: bill status. Blank only if a payer that holds claims has no
          billing period for the order, so that the gap can be seen */
       CASE WHEN q.hold_for_orders <> 'Y' THEN 'N/A'
            WHEN w.bill_rank = 1          THEN 'BILLED'
            WHEN w.bill_rank = 2          THEN 'HOLD'
            WHEN w.bill_rank = 3          THEN 'OPEN'
       END                                          AS bill_status,
       w.period_from                                AS bill_period_from
FROM   outstanding q
JOIN   branch b            ON  b.branch_id    = q.branch_id
JOIN   physician d         ON  d.physician_id = q.physician_id
/* Item 8: the primary office in effect on the as-of date */
LEFT JOIN physician_office f  ON  f.physician_id = q.physician_id
                              AND f.is_primary   = 1
                              AND :as_of_date BETWEEN f.eff_from AND f.eff_to
LEFT JOIN sent s           ON  s.order_no = q.order_no
LEFT JOIN returned r       ON  r.order_no = q.order_no
                           AND r.return_rank = 1
LEFT JOIN bill w           ON  w.order_no = q.order_no
                           AND w.pick = 1
/* Parameter: one branch after any merger, or all branches if NULL */
WHERE (:branch_id IS NULL OR q.branch_id = :branch_id)
ORDER BY q.branch_id,
         physician_name,
         q.order_date,
         q.order_no;
```

## OUTORD-07\_v4.0\_record.docx

[Open the file](output/OUTORD-07_v4.0_record.docx) · Word document, 43 KB

**Alapaha Home Health and Hospice**

**Library Record OUTORD-07 Version 4.0**

#### 1. Identification

| **Query ID**       | OUTORD-07                                     |
|--------------------|-----------------------------------------------|
| **Title**          | Outstanding Physician Orders                  |
| **Version**        | 4.0                                           |
| **Status**         | Pending approval                              |
| **Owner**          | Health Information Management                 |
| **Author**         | Danielle Kelley, Clinical Information Systems |
| **Effective**      | June 29, 2026                                 |
| **Change request** | CR-2026-0148                                  |
| **Script file**    | OUTORD-07_v4.0.sql                            |

#### 2. Purpose and users

Lists every home health order that a clinician has approved and that is not yet back from the physician with both a signature and a signature date. Branch records coordinators work the list each week, one physician’s office at a time, and follow each order up by the step that policy HIM-410 sets for its age. Branch and area clinical managers take the later steps.

Patient Billing uses the bill status to hold final claims until orders are signed, and to review claims already billed.

#### 3. Parameters

Both parameters are given by the scheduler. The query does not read the clock.

| **Name**    | **Type**         | **Use**                                                                                                                                                                                |
|-------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| :as_of_date | Text, YYYY-MM-DD | Required. The date the extract runs through; for the Monday list, the previous Friday. Sets the age, the follow-up step, the physician’s office and whether a billing period has ended |
| :branch_id  | Text             | One branch, after any branch merger has been applied. NULL gives all branches. HOM gives no lines; Homerville’s orders are under VAL                                                   |

The extract keeps only the present order, claim and admission status. To run a past list again, use the extract saved for that date together with the same :as_of_date.

#### 4. Source tables

| **Table**        | **Used for**                                                                |
|------------------|-----------------------------------------------------------------------------|
| order_hdr        | Order number, date, status, signature date, physician, certification period |
| order_type       | Which types need a signature; description; plan of care category            |
| order_event      | First and latest date sent, times sent, latest return                       |
| reason           | Reason given with a return                                                  |
| admission        | Branch, service line, admission status, payer                               |
| patient          | MRN and name; training patient flag                                         |
| payer            | Payer class; whether billing holds claims for signed orders                 |
| billing_period   | 30-day periods and claim status                                             |
| branch           | Branch name; branch that a closed branch merged into                        |
| physician        | Physician name and credential                                               |
| physician_office | Practice name, phone, fax of the primary office                             |

#### 5. Selection rules

- Order types: every type marked as needing a signature in the order_type table, old codes and new. No codes are written in the script.

- Outstanding orders: status RS (NOT SENT), SN (AWAITING SIGNATURE), RT (RETURNED), and RC with no signature date (DATE MISSING). A date that is NULL or an empty string is missing.

- Left out: drafts, voided orders, completed orders, and orders received back with a signature date that are waiting for the quality check.

- Home health service line only. Hospice orders are in HSPORD-02.

- Active and discharged patients. Non-admits are left out.

- Training patients are left out by the is_test flag, which is set for all of them, with or without an MRN beginning ZZ.

- Orders of a closed branch are listed under the branch it merged into.

- One line per order. Sendings are events SNT and RSN. The portal’s automatic reminder (RMD) is not counted as a sending.

- Bill status, for payers that hold claims: a plan of care is compared with every billing period of its certification period, any other order with the period that contains its order date. Periods with claim status NA are ignored. BILLED comes before HOLD and HOLD before OPEN.

#### 6. Output columns

| **Column**                              | **Content**                                                                                                                                                                                                                             |
|-----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| branch_id, branch_name                  | Branch that now has the work                                                                                                                                                                                                            |
| mrn, patient_name                       | Patient; name as Last, First                                                                                                                                                                                                            |
| payer_class                             | MCR, MA, MCD, COM or VA                                                                                                                                                                                                                 |
| physician_name                          | Last, First, credential                                                                                                                                                                                                                 |
| practice_name, office_phone, office_fax | Physician’s primary office in effect on the as-of date                                                                                                                                                                                  |
| order_no                                | HomePath order number; one line each                                                                                                                                                                                                    |
| order_type                              | Description from the order_type table                                                                                                                                                                                                   |
| order_date                              | Date of the order                                                                                                                                                                                                                       |
| list_status                             | NOT SENT, AWAITING SIGNATURE, RETURNED or DATE MISSING                                                                                                                                                                                  |
| return_reason                           | Reason given with the latest return; RETURNED orders only                                                                                                                                                                               |
| first_sent_date, last_sent_date         | First and latest date sent; blank if not sent                                                                                                                                                                                           |
| times_sent                              | Number of times sent; 0 if not sent                                                                                                                                                                                                     |
| age_days                                | Calendar days from the order date (day 0) to the as-of date. Does not start again when an order is resent                                                                                                                               |
| followup_step                           | HIM-410 step: 0 for 0 to 6 days, 1 for 7 to 13, 2 for 14 to 20, 3 for 21 to 29, 4 for 30 and over                                                                                                                                       |
| bill_status                             | BILLED: an affected period is billed or paid. HOLD: an affected period has ended and is not billed. OPEN: no affected period has ended. N/A: the payer does not hold claims. Blank only if a billing period is missing from the extract |
| bill_period_from                        | First day of the period that gives the bill status, the earlier if there are two; blank for N/A                                                                                                                                         |

Sorted by branch, then physician name, then oldest order first, then order number. Dates are YYYY-MM-DD.

#### 7. Schedule and distribution

| **Run**                                                                                                       | **Recipients**                                                                                                                         |
|---------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Mondays, 5:30 a.m., data through Friday. First run of version 4.0: June 29, 2026, with :as_of_date 2026-06-26 | Branch records coordinators (own branch); area clinical managers (own area); Patient Billing, attention Frances Sanchez (all branches) |

#### 8. Test evidence

Run on the Region 3 test extract, HHREPT_test_20260612.db, with :as_of_date 2026-06-12 and all branches. The extract holds orders entered on or after January 1, 2026. Version 3.2 was run on the same extract with 2026-06-12 in place of the current date. The full output is in OUTORD-07_v4.0_test_20260612.xlsx.

**Reconciliation of line counts**

| **CR item** | **Change**                                                    | **Removed** | **Added** |
|-------------|---------------------------------------------------------------|-------------|-----------|
|             | Lines from version 3.2                                        |             | 58        |
| 1           | Order types under the new codes listed                        |             | 142       |
| 2           | Repeated lines removed                                        | 20          |           |
| 3           | Orders not sent (9), returned (1) and date missing (7) listed |             | 17        |
| 5           | Discharged patients included                                  |             | 17        |
| 5           | Training patients left out                                    | 3           |           |
| 6           | Homerville orders listed under Valdosta                       |             | 3         |
| 4, 7, 8, 9  | Columns, values and sort order only                           | 0           | 0         |
|             | **Lines from version 4.0 (58 less 23 plus 179)**              |             | **214**   |

A line to which more than one item applies is counted once, under the lowest item number. Repeats came both from resending (item 2) and from physicians with more than one office on file (item 8); all are counted under item 2. Thirteen Homerville orders are listed under Valdosta in all: 9 are counted under item 1, 1 under item 3 and 3 under item 6.

**Checks**

| **Check**                                                     | **Result**                                         |
|---------------------------------------------------------------|----------------------------------------------------|
| Order numbers that repeat                                     | None (214 lines, 214 orders)                       |
| Training patients, hospice admissions or non-admits in output | None                                               |
| Lines without a primary office or a bill status               | None                                               |
| Each branch run by itself                                     | Adds to 214                                        |
| Separate recalculation outside the SQL, all 21 columns        | 214 lines, no differences                          |
| SQLite versions used                                          | 3.45.1 and 3.53.1. Not run on the scheduler’s 3.40 |

**The seven orders in the Tifton e-mail of June 15, 2026**

| **Order** | **Reported**                                                          | **Result in version 4.0 as of June 12**                                                                           |
|-----------|-----------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| 4419060   | Dr. Kite. Listed four times; two fax numbers                          | AWAITING SIGNATURE, age 10, step 1. One line. Sent twice, June 3 and June 10. Fax 229-555-0172, the Tifton office |
| 4418136   | Dr. Shrike. Plan of care faxed April 29; not listed                   | AWAITING SIGNATURE, age 46, step 4. Plan of care - certification, sent April 29                                   |
| 4418901   | Dr. Pipit. Listed twice; age should run from May 27                   | AWAITING SIGNATURE, age 16, step 2. One line. Age runs from the order date, May 27                                |
| 4419335   | Trainee record; should not be listed                                  | Left out                                                                                                          |
| 4417294   | Dr. Bittern. Returned June 12, fax unreadable; not listed             | RETURNED, age 85, step 4. Reason: Illegible or incomplete transmission (the June 12 return, not the May 5 one)    |
| 4418625   | Dr. Sandpiper. Discharge order, patient discharged May 14; not listed | AWAITING SIGNATURE, age 29, step 3. Discharge order                                                               |
| 4417890   | Dr. Thrasher. 485 back May 1 signed, no date; not listed              | DATE MISSING, age 58, step 4. Stays on the list until the physician dates it                                      |

**Lines by branch and list status**

| **Branch**        | **NOT SENT** | **AWAITING SIGNATURE** | **RETURNED** | **DATE MISSING** | **Total** |
|-------------------|--------------|------------------------|--------------|------------------|-----------|
| Lake City (LKC)   | 5            | 24                     | 0            | 1                | 30        |
| Thomasville (THO) | 7            | 25                     | 2            | 1                | 35        |
| Tifton (TIF)      | 5            | 28                     | 1            | 4                | 38        |
| Valdosta (VAL)    | 6            | 54                     | 0            | 2                | 62        |
| Waycross (WAY)    | 4            | 36                     | 3            | 6                | 49        |
| **Total**         | **27**       | **167**                | **6**        | **14**           | **214**   |

**Lines by branch and follow-up step**

| **Branch**        | **Step 0** | **Step 1** | **Step 2** | **Step 3** | **Step 4** | **Total** |
|-------------------|------------|------------|------------|------------|------------|-----------|
| Lake City (LKC)   | 16         | 8          | 2          | 2          | 2          | 30        |
| Thomasville (THO) | 16         | 8          | 2          | 1          | 8          | 35        |
| Tifton (TIF)      | 11         | 5          | 8          | 7          | 7          | 38        |
| Valdosta (VAL)    | 22         | 10         | 8          | 5          | 17         | 62        |
| Waycross (WAY)    | 18         | 13         | 6          | 4          | 8          | 49        |
| **Total**         | **83**     | **44**     | **26**     | **19**     | **42**     | **214**   |

**Lines by payer class and bill status**

| **Payer class**         | **BILLED** | **HOLD** | **OPEN** | **N/A** | **Total** |
|-------------------------|------------|----------|----------|---------|-----------|
| Medicare (MCR)          | 11         | 52       | 62       | 0       | 125       |
| Medicare Advantage (MA) | 1          | 10       | 24       | 0       | 35        |
| Veterans Affairs (VA)   | 0          | 0        | 4        | 0       | 4         |
| Medicaid (MCD)          | 0          | 0        | 0        | 28      | 28        |
| Commercial (COM)        | 0          | 0        | 0        | 22      | 22        |
| **Total**               | **12**     | **62**   | **90**   | **50**  | **214**   |

#### 9. Revision history

| **Version** | **Date**          | **Author** | **Change**                                                                                                                                                                                                                                                                                                                                |
|-------------|-------------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | August 20, 2018   | L. Stevens | First release                                                                                                                                                                                                                                                                                                                             |
| 2.0         | January 6, 2020   | L. Stevens | Physician fax added; 485 addendum included                                                                                                                                                                                                                                                                                                |
| 3.0         | November 15, 2021 | A. Jenkins | Moved to HHREPT extract; aging groups added                                                                                                                                                                                                                                                                                               |
| 3.1         | June 13, 2022     | A. Jenkins | ZZ training records removed                                                                                                                                                                                                                                                                                                               |
| 3.2         | March 6, 2023     | A. Jenkins | Hospice orders moved to HSPORD-02                                                                                                                                                                                                                                                                                                         |
| 4.0         | June 29, 2026     | D. Kelley  | CR-2026-0148. Order types taken from the order type table; one line per order; list status, follow-up step and bill status added; aging groups removed; discharged patients included; all training patients removed; closed branches listed under the branch they merged into; primary office only; as-of date and branch made parameters |

#### 10. Approval

| **Role**                             | **Name** | **Date** |
|--------------------------------------|----------|----------|
| Owner, Health Information Management |          |          |
| Query Librarian                      |          |          |

## OUTORD-07\_v4.0\_test\_20260612.xlsx

[Open the file](output/OUTORD-07_v4.0_test_20260612.xlsx) · Excel workbook, 38 KB

**Sheet: Output**

| branch\_id | branch\_name | mrn | patient\_name | payer\_class | physician\_name | practice\_name | office\_phone | office\_fax | order\_no | order\_type | order\_date | list\_status | return\_reason | first\_sent\_date | last\_sent\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LKC | Lake City | 0381630 | Juniper, Glen | MA | Grackle, Ridge, MD | Longleaf Orthopedics | 386-555-0225 | 386-555-0226 | 4418685 | Wound care order | 2026-05-17 | AWAITING SIGNATURE |   | 2026-05-20 | 2026-06-02 |
| LKC | Lake City | 0128510 | Laurel, Glen | MA | Grackle, Ridge, MD | Longleaf Orthopedics | 386-555-0225 | 386-555-0226 | 4418914 | Plan of care - recertification | 2026-05-27 | AWAITING SIGNATURE |   | 2026-06-04 | 2026-06-04 |
| LKC | Lake City | 0324979 | Moss, Coral | COM | Grebe, Star, MD | Northside Square Internal Medicine | 386-555-0243 | 386-555-0244 | 4418973 | Plan of care - certification | 2026-05-29 | AWAITING SIGNATURE |   | 2026-06-02 | 2026-06-02 |
| LKC | Lake City | 0324979 | Moss, Coral | COM | Grebe, Star, MD | Northside Square Internal Medicine | 386-555-0243 | 386-555-0244 | 4419028 | Verbal or telephone order | 2026-05-31 | AWAITING SIGNATURE |   | 2026-06-04 | 2026-06-04 |
| LKC | Lake City | 0324979 | Moss, Coral | COM | Grebe, Star, MD | Northside Square Internal Medicine | 386-555-0243 | 386-555-0244 | 4419075 | Verbal or telephone order | 2026-06-02 | NOT SENT |   |   |   |
| LKC | Lake City | 0324979 | Moss, Coral | COM | Grebe, Star, MD | Northside Square Internal Medicine | 386-555-0243 | 386-555-0244 | 4419205 | Plan of care - addendum | 2026-06-06 | AWAITING SIGNATURE |   | 2026-06-09 | 2026-06-09 |
| LKC | Lake City | 0394095 | Maple, Dale | MA | Grebe, Star, MD | Northside Square Internal Medicine | 386-555-0243 | 386-555-0244 | 4419297 | Plan of care - certification | 2026-06-08 | AWAITING SIGNATURE |   | 2026-06-09 | 2026-06-09 |
| LKC | Lake City | 0324979 | Moss, Coral | COM | Grebe, Star, MD | Northside Square Internal Medicine | 386-555-0243 | 386-555-0244 | 4419323 | Verbal or telephone order | 2026-06-09 | AWAITING SIGNATURE |   | 2026-06-12 | 2026-06-12 |
| LKC | Lake City | 0106884 | Cypress, Beryl | MCR | Gull, Jasper, DO | Plantation Trail Cardiology | 386-555-0233 | 386-555-0234 | 4418405 | Plan of care - certification | 2026-05-06 | AWAITING SIGNATURE |   | 2026-05-07 | 2026-05-07 |
| LKC | Lake City | 0274411 | Bramble, Ridge | MA | Gull, Jasper, DO | Plantation Trail Cardiology | 386-555-0233 | 386-555-0234 | 4419300 | Plan of care - certification | 2026-06-08 | NOT SENT |   |   |   |
| LKC | Lake City | 0366865 | Aspen, Harbor | MCD | Gull, Jasper, DO | Plantation Trail Cardiology | 386-555-0233 | 386-555-0234 | 4419322 | Plan of care - certification | 2026-06-09 | AWAITING SIGNATURE |   | 2026-06-11 | 2026-06-11 |
| LKC | Lake City | 0021728 | Aspen, June | MCR | Gull, Jasper, DO | Plantation Trail Cardiology | 386-555-0233 | 386-555-0234 | 4419447 | Verbal or telephone order | 2026-06-11 | AWAITING SIGNATURE |   | 2026-06-12 | 2026-06-12 |
| LKC | Lake City | 0210673 | Linden, Penny | MCR | Mallard, Sunny, NP | Azalea Wound and Vascular | 386-555-0227 | 386-555-0228 | 4418583 | Discharge order | 2026-05-12 | DATE MISSING |   | 2026-05-13 | 2026-05-13 |
| LKC | Lake City | 0307593 | Rush, Pearl | MA | Mallard, Sunny, NP | Azalea Wound and Vascular | 386-555-0227 | 386-555-0228 | 4419321 | Plan of care - certification | 2026-06-09 | AWAITING SIGNATURE |   | 2026-06-11 | 2026-06-11 |
| LKC | Lake City | 0032463 | Bramble, Beryl | MA | Petrel, Summer, MD | Suwannee Medical Associates | 386-555-0241 | 386-555-0242 | 4419073 | Verbal or telephone order | 2026-06-02 | AWAITING SIGNATURE |   | 2026-06-08 | 2026-06-08 |
| LKC | Lake City | 0032463 | Bramble, Beryl | MA | Petrel, Summer, MD | Suwannee Medical Associates | 386-555-0241 | 386-555-0242 | 4419388 | Plan of care - recertification | 2026-06-10 | NOT SENT |   |   |   |
| LKC | Lake City | 0311826 | Juniper, March | MCD | Petrel, Summer, MD | Suwannee Medical Associates | 386-555-0241 | 386-555-0242 | 4419488 | Discharge order | 2026-06-12 | NOT SENT |   |   |   |
| LKC | Lake City | 0396465 | Fern, Ridge | MCR | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4418765 | Plan of care - recertification | 2026-05-20 | AWAITING SIGNATURE |   | 2026-05-22 | 2026-05-22 |
| LKC | Lake City | 0057790 | Briar, Rocky | MCD | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4419004 | Wound care order | 2026-05-30 | AWAITING SIGNATURE |   | 2026-06-02 | 2026-06-02 |
| LKC | Lake City | 0396465 | Fern, Ridge | MCR | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4419099 | Resumption of care order | 2026-06-03 | AWAITING SIGNATURE |   | 2026-06-09 | 2026-06-09 |
| LKC | Lake City | 0060118 | Ivy, Dawn | COM | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4419184 | Plan of care - recertification | 2026-06-05 | AWAITING SIGNATURE |   | 2026-06-09 | 2026-06-09 |
| LKC | Lake City | 0197689 | Linden, Penny | VA | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4419238 | Wound care order | 2026-06-07 | AWAITING SIGNATURE |   | 2026-06-10 | 2026-06-10 |
| LKC | Lake City | 0134523 | Redbud, Jet | MCR | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4419241 | Verbal or telephone order | 2026-06-07 | AWAITING SIGNATURE |   | 2026-06-09 | 2026-06-09 |
| LKC | Lake City | 0326853 | Holly, March | MCD | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4419324 | Verbal or telephone order | 2026-06-09 | AWAITING SIGNATURE |   | 2026-06-12 | 2026-06-12 |
| LKC | Lake City | 0057790 | Briar, Rocky | MCD | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4419328 | Plan of care - recertification | 2026-06-09 | AWAITING SIGNATURE |   | 2026-06-12 | 2026-06-12 |
| LKC | Lake City | 0168502 | Magnolia, June | MA | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4419384 | Verbal or telephone order | 2026-06-10 | NOT SENT |   |   |   |
| LKC | Lake City | 0274411 | Bramble, Ridge | MA | Raven, Dale, MD | Satilla Cardiology | 386-555-0231 | 386-555-0232 | 4419481 | Plan of care - addendum | 2026-06-12 | AWAITING SIGNATURE |   | 2026-06-12 | 2026-06-12 |
| LKC | Lake City | 0384079 | Pecan, Harbor | MA | Starling, Slate, MD | Longleaf Wound and Vascular | 386-555-0239 | 386-555-0240 | 4419140 | Plan of care - recertification | 2026-06-04 | AWAITING SIGNATURE |   | 2026-06-10 | 2026-06-10 |
| LKC | Lake City | 0326853 | Holly, March | MCD | Teal, Sky, MD | Azalea Family Medicine | 386-555-0229 | 386-555-0230 | 4419144 | Verbal or telephone order | 2026-06-04 | AWAITING SIGNATURE |   | 2026-06-05 | 2026-06-05 |
| LKC | Lake City | 0195603 | Alder, Penny | COM | Teal, Sky, MD | Azalea Family Medicine | 386-555-0229 | 386-555-0230 | 4419326 | Discharge order | 2026-06-09 | AWAITING SIGNATURE |   | 2026-06-11 | 2026-06-11 |
| THO | Thomasville | 0073511 | Heather, Jet | MCR | Avocet, Harbor, DO | Northside Square Cardiology | 229-555-0191 | 229-555-0192 | 4417821 | Verbal or telephone order | 2026-04-11 | AWAITING SIGNATURE |   | 2026-04-14 | 2026-06-08 |
| THO | Thomasville | 0295644 | Redbud, Topaz | MCR | Avocet, Harbor, DO | Northside Square Cardiology | 229-555-0191 | 229-555-0192 | 4418547 | Wound care order | 2026-05-11 | AWAITING SIGNATURE |   | 2026-05-26 | 2026-05-26 |
| THO | Thomasville | 0268291 | Alder, Slate | MCR | Avocet, Harbor, DO | Northside Square Cardiology | 229-555-0191 | 229-555-0192 | 4419364 | Wound care order | 2026-06-10 | AWAITING SIGNATURE |   | 2026-06-11 | 2026-06-11 |
| THO | Thomasville | 0069611 | Oleander, Robin | MCR | Bunting, Jasper, MD | Magnolia Park Orthopedics | 229-555-0181 | 229-555-0182 | 4419167 | Plan of care - certification | 2026-06-05 | AWAITING SIGNATURE |   | 2026-06-08 | 2026-06-08 |
| THO | Thomasville | 0151947 | Spruce, March | MCR | Bunting, Jasper, MD | Magnolia Park Orthopedics | 229-555-0181 | 229-555-0182 | 4419315 | Plan of care - recertification | 2026-06-09 | AWAITING SIGNATURE |   | 2026-06-11 | 2026-06-11 |
| THO | Thomasville | 0309596 | Heather, Pearl | MCR | Bunting, Jasper, MD | Magnolia Park Orthopedics | 229-555-0181 | 229-555-0182 | 4419362 | Verbal or telephone order | 2026-06-10 | AWAITING SIGNATURE |   | 2026-06-12 | 2026-06-12 |
| THO | Thomasville | 0309596 | Heather, Pearl | MCR | Bunting, Jasper, MD | Magnolia Park Orthopedics | 229-555-0181 | 229-555-0182 | 4419425 | Plan of care - addendum | 2026-06-11 | NOT SENT |   |   |   |
| THO | Thomasville | 0356221 | Yarrow, Eddy | MCR | Finch, Slate, MD | Sandhill Orthopedics | 229-555-0177 | 229-555-0178 | 4419427 | Plan of care - recertification | 2026-06-11 | AWAITING SIGNATURE |   | 2026-06-12 | 2026-06-12 |
| THO | Thomasville | 0183812 | Hickory, Summer | MA | Heron, Vale, MD | Wiregrass Medical Associates | 229-555-0199 | 229-555-0200 | 4418117 | Resumption of care order | 2026-04-26 | DATE MISSING |   | 2026-04-28 | 2026-05-11 |
| THO | Thomasville | 0185499 | Birch, Ridge | MA | Heron, Vale, MD | Wiregrass Medical Associates | 229-555-0199 | 229-555-0200 | 4418430 | Plan of care - recertification | 2026-05-07 | AWAITING SIGNATURE |   | 2026-05-12 | 2026-06-10 |
| THO | Thomasville | 0057844 | Birch, Summer | MCR | Heron, Vale, MD | Wiregrass Medical Associates | 229-555-0199 | 229-555-0200 | 4418926 | Plan of care - recertification | 2026-05-28 | RETURNED | Not under this physician's care | 2026-06-02 | 2026-06-02 |
| THO | Thomasville | 0060173 | Laurel, March | MCR | Heron, Vale, MD | Wiregrass Medical Associates | 229-555-0199 | 229-555-0200 | 4419124 | Verbal or telephone order | 2026-06-04 | AWAITING SIGNATURE |   | 2026-06-08 | 2026-06-08 |
| THO | Thomasville | 0231472 | Oleander, Lake | MCR | Heron, Vale, MD | Wiregrass Medical Associates | 229-555-0199 | 229-555-0200 | 4419170 | Wound care order | 2026-06-05 | AWAITING SIGNATURE |   | 2026-06-09 | 2026-06-09 |
| THO | Thomasville | 0231472 | Oleander, Lake | MCR | Heron, Vale, MD | Wiregrass Medical Associates | 229-555-0199 | 229-555-0200 | 4419172 | Resumption of care order | 2026-06-05 | AWAITING SIGNATURE |   | 2026-06-08 | 2026-06-08 |
| THO | Thomasville | 0158545 | Hickory, Slate | MCR | Heron, Vale, MD | Wiregrass Medical Associates | 229-555-0199 | 229-555-0200 | 4419174 | Discharge order | 2026-06-05 | RETURNED | Illegible or incomplete transmission | 2026-06-08 | 2026-06-08 |
| THO | Thomasville | 0231472 | Oleander, Lake | MCR | Heron, Vale, MD | Wiregrass Medical Associates | 229-555-0199 | 229-555-0200 | 4419196 | Verbal or telephone order | 2026-06-06 | NOT SENT |   |   |   |
| THO | Thomasville | 0183812 | Hickory, Summer | MA | Heron, Vale, MD | Wiregrass Medical Associates | 229-555-0199 | 229-555-0200 | 4419420 | Discharge order | 2026-06-11 | NOT SENT |   |   |   |
| THO | Thomasville | 0383984 | Tansy, Haven | MCD | Lark, Harbor, MD | Sandhill Medical Associates | 229-555-0175 | 229-555-0176 | 4417793 | Plan of care (485) - certification or recertification | 2026-04-10 | AWAITING SIGNATURE |   | 2026-04-14 | 2026-06-12 |
| THO | Thomasville | 0064579 | Linden, Garnet | MCR | Lark, Harbor, MD | Sandhill Medical Associates | 229-555-0175 | 229-555-0176 | 4417852 | Plan of care (485) - certification or recertification | 2026-04-13 | AWAITING SIGNATURE |   | 2026-04-14 | 2026-05-04 |
| THO | Thomasville | 0049275 | Fennel, Ridge | MA | Lark, Harbor, MD | Sandhill Medical Associates | 229-555-0175 | 229-555-0176 | 4418225 | Plan of care - certification | 2026-04-30 | AWAITING SIGNATURE |   | 2026-05-04 | 2026-05-22 |
| THO | Thomasville | 0383984 | Tansy, Haven | MCD | Lark, Harbor, MD | Sandhill Medical Associates | 229-555-0175 | 229-555-0176 | 4418997 | Discharge order | 2026-05-30 | AWAITING SIGNATURE |   | 2026-06-02 | 2026-06-02 |
| THO | Thomasville | 0052222 | Cedar, Vale | MCR | Lark, Harbor, MD | Sandhill Medical Associates | 229-555-0175 | 229-555-0176 | 4419014 | Plan of care - addendum | 2026-05-31 | AWAITING SIGNATURE |   | 2026-06-03 | 2026-06-03 |
| THO | Thomasville | 0285231 | Olive, Beryl | MCD | Lark, Harbor, MD | Sandhill Medical Associates | 229-555-0175 | 229-555-0176 | 4419177 | Plan of care - certification | 2026-06-05 | AWAITING SIGNATURE |   | 2026-06-09 | 2026-06-09 |
| THO | Thomasville | 0285231 | Olive, Beryl | MCD | Lark, Harbor, MD | Sandhill Medical Associates | 229-555-0175 | 229-555-0176 | 4419432 | Resumption of care order | 2026-06-11 | NOT SENT |   |   |   |
| THO | Thomasville | 0052222 | Cedar, Vale | MCR | Lark, Harbor, MD | Sandhill Medical Associates | 229-555-0175 | 229-555-0176 | 4419462 | Verbal or telephone order | 2026-06-12 | NOT SENT |   |   |   |
| THO | Thomasville | 0029264 | Quince, Penny | MCR | Plover, Heath, MD | Sandhill Internal Medicine | 229-555-0185 | 229-555-0186 | 4418958 | Discharge order | 2026-05-29 | AWAITING SIGNATURE |   | 2026-06-01 | 2026-06-01 |
| THO | Thomasville | 0255410 | Moss, Cliff | MCR | Plover, Heath, MD | Sandhill Internal Medicine | 229-555-0185 | 229-555-0186 | 4419430 | Discharge order | 2026-06-11 | NOT SENT |   |   |   |
| THO | Thomasville | 0057844 | Birch, Summer | MCR | Swift, Brook, MD | Azalea Medical Associates | 229-555-0189 | 229-555-0190 | 4417894 | Verbal or telephone order | 2026-04-15 | AWAITING SIGNATURE |   | 2026-04-21 | 2026-05-25 |
| THO | Thomasville | 0119026 | Quince, Lake | MCR | Warbler, Opal, MD | Palmetto Orthopedics | 229-555-0183 | 229-555-0184 | 4418705 | Plan of care - certification | 2026-05-18 | AWAITING SIGNATURE |   | 2026-05-19 | 2026-06-02 |

… (155 more rows and more columns in the original file)

**Sheet: Checks**

| OUTORD-07 version 4.0: test checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change request | CR-2026-0148 |   |   |   |   |   |   |
| Extract | HHREPT\_test\_20260612.db: Region 3 only, orders entered on or after January 1, 2026 |   |   |   |   |   |   |
| Parameters | :as\_of\_date = 2026-06-12   :branch\_id = NULL (all branches) |   |   |   |   |   |   |
| Version 3.2 test | Run on the same extract with 2026-06-12 in place of the current date; library copy not changed |   |   |   |   |   |   |
| 1. Reconciliation of line counts |   |   |   |   |   |   |   |
| CR item | Change | Lines removed | Lines added |   |   |   |   |
|   | Lines from version 3.2 |   | 58 |   |   |   |   |
| 1 | Order types under the new codes listed | 0 | 142 |   |   |   |   |
| 2 | Repeated lines removed | 20 | 0 |   |   |   |   |
| 3 | Not sent, returned and date-missing orders listed | 0 | 17 |   |   |   |   |
| 4 | Age from order date; follow-up step | 0 | 0 |   |   |   |   |
| 5 | Discharged patients included | 0 | 17 |   |   |   |   |
| 5 | Training patients left out | 3 | 0 |   |   |   |   |
| 6 | Homerville orders listed under Valdosta | 0 | 3 |   |   |   |   |
| 7 | Bill status | 0 | 0 |   |   |   |   |
| 8 | Primary office in effect only (repeats counted under item 2) | 0 | 0 |   |   |   |   |
| 9 | Layout and sort order | 0 | 0 |   |   |   |   |
|   | Total removed and added | 23 | 179 |   |   |   |   |
|   | Lines expected: 3.2 less removed plus added |   | 214 |   |   |   |   |
|   | Lines on the Output sheet |   | 214 |   |   |   |   |
| A line to which more than one item applies is counted once, under the lowest item number (LIB-01, section 6). The Reconciliation sheet gives the item for each order. Thirteen Homerville orders are listed under Valdosta in all: 9 are counted under item 1, 1 under item 3 and 3 under item 6. |   |   |   |   |   |   |   |
| 2. Key and exclusions |   |   |   |   |   |   |   |
| Check |   | Result |   |   |   |   |   |
| Order numbers that repeat |   | 0 |   |   |   |   |   |
| Training, hospice or non-admit records listed |   | 0 |   |   |   |   |   |
| Lines with no practice name or fax |   | 0 |   |   |   |   |   |
| Lines with no bill status |   | 0 |   |   |   |   |   |
| Lines when each branch is run by itself, added together |   | 214 |   |   |   |   |   |
| Lines for :branch\_id = HOM (merged into VAL) |   | 0 |   |   |   |   |   |
| Lines that differ from a separate recalculation outside the SQL (all 21 columns) |   | 0 |   |   |   |   |   |
| 3. The seven orders in Luz Ramos's e-mail |   |   |   |   |   |   |   |
| order\_no | Reported | list\_status | times\_sent | age\_days | followup\_step | bill\_status | Result |
| 4419060 | Dr. Kite. Listed four times; two fax numbers | AWAITING SIGNATURE | 2 | 10 | 1 | HOLD | One line. Sent twice, June 3 and June 10. Fax 229-555-0172, the Tifton office |
| 4418136 | Dr. Shrike. Plan of care faxed April 29; not listed | AWAITING SIGNATURE | 1 | 46 | 4 | HOLD | Listed. Plan of care - certification, sent April 29 |
| 4418901 | Dr. Pipit. Listed twice; age should run from May 27 | AWAITING SIGNATURE | 2 | 16 | 2 | N/A | One line. Age runs from the order date, May 27 |
| 4419335 | Trainee record; should not be listed | Not listed |   |   |   |   | Left out |
| 4417294 | Dr. Bittern. Returned June 12, fax unreadable; not listed | RETURNED | 4 | 85 | 4 | N/A | Listed. Reason: Illegible or incomplete transmission (the June 12 return, not the May 5 one) |
| 4418625 | Dr. Sandpiper. Discharge order, patient discharged May 14; not listed | AWAITING SIGNATURE | 1 | 29 | 3 | HOLD | Listed. Discharge order |
| 4417890 | Dr. Thrasher. 485 back May 1 signed, no date; not listed | DATE MISSING | 1 | 58 | 4 | N/A | Listed. Stays on the list until the physician dates it |
| Ages are as of Friday, June 12. The e-mail was written from the list of Monday, June 15, so ages there are three days higher. |   |   |   |   |   |   |   |
| 4. Lines by branch and list status |   |   |   |   |   |   |   |
| branch\_id | NOT SENT | AWAITING SIGNATURE | RETURNED | DATE MISSING | Total |   |   |
| LKC | 5 | 24 | 0 | 1 | 30 |   |   |
| THO | 7 | 25 | 2 | 1 | 35 |   |   |
| TIF | 5 | 28 | 1 | 4 | 38 |   |   |
| VAL | 6 | 54 | 0 | 2 | 62 |   |   |
| WAY | 4 | 36 | 3 | 6 | 49 |   |   |
| Total | 27 | 167 | 6 | 14 | 214 |   |   |
| 5. Lines by branch and follow-up step |   |   |   |   |   |   |   |
| branch\_id | 0 | 1 | 2 | 3 | 4 | Total |   |
| LKC | 16 | 8 | 2 | 2 | 2 | 30 |   |
| THO | 16 | 8 | 2 | 1 | 8 | 35 |   |
| TIF | 11 | 5 | 8 | 7 | 7 | 38 |   |
| VAL | 22 | 10 | 8 | 5 | 17 | 62 |   |
| WAY | 18 | 13 | 6 | 4 | 8 | 49 |   |
| Total | 83 | 44 | 26 | 19 | 42 | 214 |   |
| 6. Lines by payer class and bill status |   |   |   |   |   |   |   |
| payer\_class | BILLED | HOLD | OPEN | N/A | Total |   |   |
| MCR | 11 | 52 | 62 | 0 | 125 |   |   |

… (5 more rows in the original file)

**Sheet: Reconciliation**

| order\_no | Lines in 3.2 | Lines in 4.0 | Repeated lines removed (item 2) | Order | Counted under CR item | Every item that applies |
|---|---|---|---|---|---|---|
| 4416540 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4416663 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4416673 | 0 | 1 | 0 | Added | 3 | Signature date missing (item 3); Discharged patient (item 5) |
| 4417116 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4417294 | 0 | 1 | 0 | Added | 3 | Returned (item 3); Discharged patient (item 5) |
| 4417303 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4417395 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4417428 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4417513 | 0 | 1 | 0 | Added | 6 | Closed branch (Homerville) (item 6) |
| 4417717 | 0 | 1 | 0 | Added | 3 | Signature date missing (item 3); Discharged patient (item 5) |
| 4417793 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4417821 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4417852 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4417890 | 0 | 1 | 0 | Added | 3 | Signature date missing (item 3) |
| 4417894 | 8 | 1 | 7 | Kept |   |   |
| 4417967 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5); Closed branch (Homerville) (item 6) |
| 4417968 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418010 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418017 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418086 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5); Closed branch (Homerville) (item 6) |
| 4418106 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418110 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418117 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Signature date missing (item 3); Discharged patient (item 5) |
| 4418136 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418170 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Returned (item 3) |
| 4418184 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4418225 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418283 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418309 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418388 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418405 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418425 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418430 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418437 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Signature date missing (item 3); Discharged patient (item 5) |
| 4418456 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418500 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418505 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418547 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418562 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4418578 | 0 | 1 | 0 | Added | 3 | Signature date missing (item 3); Discharged patient (item 5) |
| 4418583 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Signature date missing (item 3); Discharged patient (item 5) |
| 4418603 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418625 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418632 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5); Closed branch (Homerville) (item 6) |
| 4418638 | 2 | 1 | 1 | Kept |   |   |
| 4418644 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418653 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4418673 | 0 | 1 | 0 | Added | 3 | Signature date missing (item 3) |
| 4418676 | 1 | 1 | 0 | Kept |   |   |
| 4418681 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4418685 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418701 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418705 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418720 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418735 | 0 | 1 | 0 | Added | 5 | Discharged patient (item 5) |
| 4418749 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418765 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1) |
| 4418772 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |
| 4418790 | 0 | 1 | 0 | Added | 1 | Order type not in the 3.2 code list (item 1); Discharged patient (item 5) |

… (158 more rows in the original file)
