-- HW3_Fall2026_Key.sql
-- CSC 240 Database Systems, Fall 2026, Homework 3 instructor key
-- Not for release before Monday, October 12, 2026
-- Run on clinic_fall2026.db, for example:  sqlite3 clinic_fall2026.db < HW3_Fall2026_Key.sql

-- Problem 1. Potassium results
-- Rows: 1
SELECT COUNT(*) AS orders,
       COUNT(l.result_value) AS results,
       MIN(l.result_value) AS lowest,
       MAX(l.result_value) AS highest,
       ROUND(AVG(l.result_value), 2) AS average
FROM lab_order AS l
WHERE l.test_code = 'K'
  AND l.ordered_date BETWEEN '2026-01-01' AND '2026-06-30';

-- Problem 2. Conditions for patient classes
-- Rows: 5
SELECT d.dx_code, d.description,
       COUNT(DISTINCT a.patient_id) AS patients
FROM appointment AS a
JOIN appointment_dx AS ad ON ad.appt_id = a.appt_id
JOIN diagnosis      AS d  ON d.dx_code  = ad.dx_code
WHERE d.is_chronic = 1
  AND a.appt_date BETWEEN '2026-04-01' AND '2026-06-30'
GROUP BY d.dx_code, d.description
HAVING COUNT(DISTINCT a.patient_id) >= 15
ORDER BY patients DESC;

-- Problem 3. Winter sick visits
-- Rows: 13
SELECT p.provider_code, COUNT(a.appt_id) AS sick_visits
FROM provider AS p
LEFT JOIN appointment AS a
       ON a.provider_id = p.provider_id
      AND a.visit_type = 'SICK'
      AND a.status = 'C'
      AND a.appt_date BETWEEN '2026-01-01' AND '2026-03-31'
WHERE p.specialty = 'Family Medicine'
  AND p.hire_date < '2026-01-01'
GROUP BY p.provider_code
ORDER BY sick_visits DESC, p.provider_code;

-- Problem 4. No-show rate by clinic
-- Rows: 6
SELECT c.clinic_name,
       SUM(CASE WHEN a.status = 'C' THEN 1 ELSE 0 END) AS completed,
       SUM(CASE WHEN a.status = 'N' THEN 1 ELSE 0 END) AS no_shows,
       ROUND(100.0 * SUM(CASE WHEN a.status = 'N' THEN 1 ELSE 0 END)
             / SUM(CASE WHEN a.status IN ('C', 'N') THEN 1 ELSE 0 END),
             1) AS no_show_rate
FROM appointment AS a
JOIN clinic AS c ON c.clinic_id = a.clinic_id
WHERE a.appt_date BETWEEN '2026-01-01' AND '2026-06-30'
GROUP BY c.clinic_name
ORDER BY no_show_rate DESC;

-- Problem 5, part (a), with NOT EXISTS. Diabetes care gap
-- Rows: 5
SELECT DISTINCT p.patient_id, p.birth_date
FROM patient AS p
JOIN appointment    AS a  ON a.patient_id = p.patient_id
JOIN appointment_dx AS ad ON ad.appt_id   = a.appt_id
WHERE ad.dx_code = 'E11.9'
  AND NOT EXISTS (SELECT 1
                  FROM appointment AS a2
                  JOIN lab_order AS l ON l.appt_id = a2.appt_id
                  WHERE a2.patient_id = p.patient_id
                    AND l.test_code = 'A1C')
ORDER BY p.patient_id;

-- Problem 5, part (b), with NOT IN. Diabetes care gap
-- Rows: 5
SELECT DISTINCT p.patient_id, p.birth_date
FROM patient AS p
JOIN appointment    AS a  ON a.patient_id = p.patient_id
JOIN appointment_dx AS ad ON ad.appt_id   = a.appt_id
WHERE ad.dx_code = 'E11.9'
  AND p.patient_id NOT IN (SELECT a2.patient_id
                           FROM appointment AS a2
                           JOIN lab_order AS l ON l.appt_id = a2.appt_id
                           WHERE l.test_code = 'A1C')
ORDER BY p.patient_id;

-- Problem 6. A1C above the patient's own average
-- Rows: 9
SELECT a.patient_id, l.result_date, l.result_value,
       ROUND(pa.avg_value, 2) AS patient_avg
FROM lab_order AS l
JOIN appointment AS a ON a.appt_id = l.appt_id
JOIN (SELECT a2.patient_id, AVG(l2.result_value) AS avg_value
      FROM lab_order AS l2
      JOIN appointment AS a2 ON a2.appt_id = l2.appt_id
      WHERE l2.test_code = 'A1C'
      GROUP BY a2.patient_id) AS pa ON pa.patient_id = a.patient_id
WHERE l.test_code = 'A1C'
  AND l.result_value > pa.avg_value + 0.5
ORDER BY a.patient_id, l.result_date;

-- Problem 7, part (a): written answer, in HW3_Fall2026_Key.docx

-- Problem 7, part (b), corrected query. Visits and minutes by specialty
-- Rows: 4
SELECT p.specialty,
       COUNT(a.appt_id) AS visits,
       SUM(a.minutes) AS total_minutes,
       SUM(dc.dx_count) AS diagnoses
FROM appointment AS a
JOIN provider AS p ON p.provider_id = a.provider_id
JOIN (SELECT ad.appt_id, COUNT(*) AS dx_count
      FROM appointment_dx AS ad
      GROUP BY ad.appt_id) AS dc ON dc.appt_id = a.appt_id
WHERE a.status = 'C'
  AND a.appt_date BETWEEN '2026-04-01' AND '2026-06-30'
GROUP BY p.specialty
ORDER BY p.specialty;

-- Problem 8. An empty list
-- Written answer, in HW3_Fall2026_Key.docx. There is no query to write.
