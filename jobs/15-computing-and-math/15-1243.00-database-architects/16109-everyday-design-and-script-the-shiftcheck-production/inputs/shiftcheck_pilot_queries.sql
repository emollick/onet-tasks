-- ShiftCheck query workload
-- Igor Hart, Application Development     7 Aug 2026
--
-- Pulled from pg_stat_statements on the pilot (12 sites, 16 Feb - 7 Aug 2026)
-- and tidied by hand. Table and column names are the pilot's. We will move the
-- data layer to the production names once the build script is out.
--
-- calls/day = expected with all 372 sites live. Roughly 45% of the day's
-- inspections arrive between 05:00 and 07:30 Central.
-- target    = 95th percentile at the database, agreed with Safety.
-- pilot     = mean on the pilot server last week.


-- Q1  Tablet sync: has this inspection already been received?
--     :client_id is the uuid the tablet made when the operator tapped Start.
--     calls/day 9,500    target 20 ms    pilot 1 ms
SELECT id, submitted_at
FROM   inspections
WHERE  id = :client_id;


-- Q2  Shift board: every inspection at one site for a shift. Refreshes each
--     minute on the supervisor's screen. Joined in the app to the site's units
--     to show which have not been inspected yet.
--     calls/day 142,000    target 100 ms    pilot 310 ms
SELECT i.id, i.equipment_id, i.result, i.submitted_at
FROM   inspections i
WHERE  i.site_id = :site_id
AND    i.shift_date = :shift_date
AND    i.shift = :shift;


-- Q3  Last inspection on a unit, shown when the operator scans the unit tag.
--     calls/day 8,800    target 50 ms    pilot 240 ms
SELECT i.id, i.submitted_at, i.result, i.meter
FROM   inspections i
WHERE  i.equipment_id = :equipment_id
ORDER  BY i.submitted_at DESC
LIMIT  1;


-- Q4  Open one inspection with all of its answers.
--     calls/day 3,200    target 100 ms    pilot 12 ms
SELECT i.*, a.item_text, a.answer, a.comment
FROM   inspections i
JOIN   inspection_answers a ON a.inspection_id = i.id
JOIN   checklist_items c    ON c.id = a.item_id
WHERE  i.id = :inspection_id
ORDER  BY c.seq;


-- Q5  Open defects at a site, worst first, oldest first within severity.
--     calls/day 21,000    target 100 ms    pilot 35 ms
SELECT d.id, d.equipment_id, d.severity, d.status, d.description,
       d.reported_at, d.sap_order_no
FROM   defects d
WHERE  d.site_id = :site_id
AND    d.status <> 'Closed'
ORDER  BY d.severity, d.reported_at;


-- Q6  Open defects on one unit. The operator has to see these before starting
--     a new inspection.
--     calls/day 8,800    target 50 ms    pilot 33 ms
SELECT d.id, d.severity, d.description, d.reported_at
FROM   defects d
WHERE  d.equipment_id = :equipment_id
AND    d.status <> 'Closed';


-- Q7  Workplace exam board: which areas at the site are done for this shift.
--     calls/day 96,000    target 100 ms    pilot 190 ms
SELECT e.work_area_id, e.submitted_at, e.user_name
FROM   exams e
WHERE  e.site_id = :site_id
AND    e.shift_date = :shift_date
AND    e.shift = :shift;


-- Q8  Inspector's records request: all exams at one site for a date range, with
--     any conditions found. Range is nearly always the last 12 months. The same
--     request is also run for inspections.
--     calls/month 60    target 10 s    pilot 2.4 s
SELECT e.shift_date, e.shift, w.name AS work_area, e.user_name,
       c.description, c.corrected_at
FROM   exams e
JOIN   work_areas w           ON w.id = e.work_area_id
LEFT   JOIN exam_conditions c ON c.exam_id = e.id
WHERE  e.site_id = :site_id
AND    e.shift_date BETWEEN :from_date AND :to_date
ORDER  BY e.shift_date, e.shift, w.name;


-- Q9  SAP interface: open defects of severity A or B with no order yet, all
--     sites. Runs every 5 minutes.
--     calls/day 288    target 500 ms    pilot 28 ms
SELECT d.id, d.equipment_id, d.severity, d.description, d.reported_at
FROM   defects d
WHERE  d.status <> 'Closed'
AND    d.severity IN ('A', 'B')
AND    d.sap_order_no IS NULL
ORDER  BY d.reported_at;


-- Q10 Monthly defect rate by checklist item, all sites, one calendar month.
--     Power BI, against the read replica.
--     calls/month 40    target 2 min    pilot 6 s
SELECT a.item_id, count(*) AS defects_found
FROM   inspection_answers a
JOIN   inspections i ON i.id = a.inspection_id
WHERE  a.answer = 'DEF'
AND    i.shift_date BETWEEN :from_date AND :to_date
GROUP  BY a.item_id;
