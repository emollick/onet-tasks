/* =====================================================================
   QUERY ID     : OUTORD-07
   TITLE        : Outstanding Physician Orders
   VERSION      : 3.2
   STATUS       : Active
   OWNER        : Health Information Management
   AUTHOR       : A. Jenkins
   EFFECTIVE    : 2023-03-06
   SOURCE       : HHREPT reporting extract
   PARAMETERS   : none
   OUTPUT       : one line per outstanding order, by branch
   ---------------------------------------------------------------------
   REVISION HISTORY
   1.0  2018-08-20  L. Stevens   First release
   2.0  2020-01-06  L. Stevens   Physician fax added; 485 addendum included
   3.0  2021-11-15  A. Jenkins   Moved to HHREPT extract; aging groups added
   3.1  2022-06-13  A. Jenkins   ZZ training records removed
   3.2  2023-03-06  A. Jenkins   Hospice orders moved to HSPORD-02
   ===================================================================== */
SELECT b.branch_id,
       b.branch_name,
       p.mrn,
       p.last_name || ', ' || p.first_name                     AS patient_name,
       d.last_name || ', ' || d.first_name || ', ' || d.credential AS physician_name,
       f.practice_name,
       f.phone                                                 AS office_phone,
       f.fax                                                   AS office_fax,
       o.order_no,
       CASE o.type_code
            WHEN '485'  THEN 'Plan of care'
            WHEN '485A' THEN 'Plan of care addendum'
            WHEN 'VO'   THEN 'Verbal order'
            WHEN 'SUP'  THEN 'Supplemental order'
       END                                                     AS order_type,
       o.order_date,
       date(e.event_ts)                                        AS sent_date,
       CAST(julianday(date('now','localtime'))
            - julianday(date(e.event_ts)) AS INTEGER)          AS days_out,
       CASE WHEN julianday(date('now','localtime')) - julianday(date(e.event_ts)) <= 30 THEN '0-30'
            WHEN julianday(date('now','localtime')) - julianday(date(e.event_ts)) <= 60 THEN '31-60'
            ELSE 'Over 60'
       END                                                     AS aging_group
FROM   order_hdr o,
       admission a,
       patient p,
       branch b,
       physician d,
       physician_office f,
       order_event e
WHERE  a.admission_id = o.admission_id
AND    p.patient_id   = a.patient_id
AND    b.branch_id    = a.branch_id
AND    d.physician_id = o.physician_id
AND    f.physician_id = d.physician_id
AND    e.order_no     = o.order_no
AND    b.active       = 1
AND    a.service_line = 'HH'
AND    a.status       = 'A'
AND    p.mrn NOT LIKE 'ZZ%'
AND    o.type_code IN ('485','485A','VO','SUP')
AND    o.status_code  = 'SN'
AND    e.event_code IN ('SNT','RSN')
ORDER BY b.branch_id, days_out DESC;
