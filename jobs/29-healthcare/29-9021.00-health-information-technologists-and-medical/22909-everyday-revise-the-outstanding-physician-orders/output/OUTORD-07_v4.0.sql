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
