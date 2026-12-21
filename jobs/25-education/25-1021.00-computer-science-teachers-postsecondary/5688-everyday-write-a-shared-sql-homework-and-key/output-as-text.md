# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HW3\_Fall2026.docx

[Open the file](output/HW3_Fall2026.docx) · Word document, 41 KB

CSC 240 Database Systems, Fall 2026, Sections 01, 02 and 90

| **Released**     | Monday, September 28, 2026, 9:00 a.m.                                                 |
|------------------|---------------------------------------------------------------------------------------|
| **Due**          | Friday, October 9, 2026, 11:59 p.m. Eastern                                           |
| **Late work**    | 10 points off per day or part of a day, accepted until Sunday, October 11, 11:59 p.m. |
| **Points**       | 100                                                                                   |
| **Planned time** | About 4 hours                                                                         |
| **Database**     | clinic_fall2026.db, with the data dictionary                                          |
| **Turn in**      | One file, HW3_Lastname.sql, on the course page                                        |

#### What this homework practices

- Summarizing data with aggregates, GROUP BY, HAVING and CASE (CLO 3)

- Keeping or finding rows that have no match in another table (CLO 2, CLO 4)

- Using a subquery to compare a row with its own group (CLO 4)

- Finding the cause of a wrong result and explaining it (CLO 5)

#### Before you start

Use a fresh copy of the database from the course page. Open it and run the line below. You should get 845. If you do not, download the file again.

SELECT COUNT(\*) FROM appointment;

#### Rules for every query

- Use only SQL covered through Week 6. Set operations, WITH and window functions come later.

- Write joins as JOIN … ON or LEFT JOIN … ON. Do not list tables with commas.

- Give every table an alias and put it in front of every column name.

- When a query uses GROUP BY, every column in SELECT that is not inside an aggregate must be in GROUP BY. SQLite does not check this for you.

- Return exactly the columns listed, in the order listed and with those names.

- Type dates as text in the form '2026-06-30'.

- Put a comment with the problem number above each answer. Write explanations as comments too.

Each problem tells you how many rows to expect. Use that number to check yourself. A query can return the right number of rows and still be wrong, so look at the rows too.

#### Problems

Problems 1 to 4 need nothing past Week 5. Problems 5 to 8 use subqueries, which are the Week 6 topic.

##### Problem 1. Potassium results (8 points)

The lab manager is reviewing potassium tests (test code K) ordered from January 1 through June 30, 2026. Report how many were ordered, how many have a result, and the lowest, highest and average result. Round the average to two decimal places.

| **Columns**       | orders, results, lowest, highest, average |
|-------------------|-------------------------------------------|
| **Sort by**       | Not needed for a single row               |
| **Rows expected** | 1                                         |

##### Problem 2. Conditions for patient classes (12 points)

The patient education office will offer a class for each chronic condition that was recorded for at least 15 different patients at visits from April 1 through June 30, 2026. List those conditions and the number of patients for each. Count a diagnosis whether or not it was the main one for the visit.

| **Columns**       | dx_code, description, patients  |
|-------------------|---------------------------------|
| **Sort by**       | patients from highest to lowest |
| **Rows expected** | 5                               |

##### Problem 3. Winter sick visits (12 points)

The medical director is planning same-day illness coverage for next winter. For every family medicine provider hired before January 1, 2026, show how many sick visits the provider completed from January 1 through March 31, 2026. A provider who completed none should still be on the list, with 0.

| **Columns**       | provider_code, sick_visits                             |
|-------------------|--------------------------------------------------------|
| **Sort by**       | sick_visits from highest to lowest, then provider_code |
| **Rows expected** | 13                                                     |

##### Problem 4. No-show rate by clinic (14 points)

Twice a year, Clinic Operations reports a no-show rate for each clinic. The rate is no-shows divided by completed visits plus no-shows, as a percentage to one decimal place. Cancelled appointments are left out, and a visit counts toward the clinic where it was booked. Produce the report for January 1 through June 30, 2026. A clinic with no visits in the period is not listed.

| **Columns**       | clinic_name, completed, no_shows, no_show_rate |
|-------------------|------------------------------------------------|
| **Sort by**       | no_show_rate from highest to lowest            |
| **Rows expected** | 6                                              |

##### Problem 5. Diabetes care gap (14 points)

The diabetes educator wants to call patients who have a diagnosis of type 2 diabetes (E11.9) in the database but have never had an A1C test ordered. An order counts even if the result has not come back. List each patient once. Use everything in the database, with no date condition.

| **Columns**       | patient_id, birth_date |
|-------------------|------------------------|
| **Sort by**       | patient_id             |
| **Rows expected** | 5                      |

Write the query two ways. The second must use a different method to find the patients with no A1C, not the same query with small changes. Both must return the same rows.

\(a\) The first way. (7 points)

\(b\) The second way. (7 points)

##### Problem 6. A1C above the patient’s own average (15 points)

A single A1C value means more next to the patient’s other values. The endocrinology clinic wants every A1C result that is more than 0.5 above that same patient’s average. Average all of the patient’s A1C results in the database, including the one being compared. Show the average rounded to two decimal places, but do not round it before you compare.

| **Columns**       | patient_id, result_date, result_value, patient_avg |
|-------------------|----------------------------------------------------|
| **Sort by**       | patient_id, then result_date                       |
| **Rows expected** | 9                                                  |

##### Problem 7. Visits and minutes by specialty (15 points)

A practice manager asked for the number of completed visits, the total visit minutes and the number of diagnoses recorded for each specialty from April 1 through June 30, 2026. The query below runs without an error and returns one row for each specialty. But its visits column adds up to 363, and only 213 visits were completed in those three months.

SELECT p.specialty,  
COUNT(a.appt_id) AS visits,  
SUM(a.minutes) AS total_minutes,  
COUNT(ad.dx_code) AS diagnoses  
FROM appointment AS a  
JOIN provider AS p ON p.provider_id = a.provider_id  
JOIN appointment_dx AS ad ON ad.appt_id = a.appt_id  
WHERE a.status = 'C'  
AND a.appt_date BETWEEN '2026-04-01' AND '2026-06-30'  
GROUP BY p.specialty  
ORDER BY p.specialty;

\(a\) In two or three sentences, explain what the query is doing wrong. Say which columns are wrong and which, if any, can be trusted. (6 points)

\(b\) Write the corrected query. It should return the same four columns in the same order, sorted by specialty, with 4 rows. (9 points)

##### Problem 8. An empty list (10 points)

The patient access office wants a list of providers who are not the primary care provider for any patient. The query below runs without an error, but it returns no rows. That cannot be right. FM-15, for example, is not the primary care provider for anyone.

SELECT p.provider_code  
FROM provider AS p  
WHERE p.provider_id NOT IN (SELECT t.pcp_id  
FROM patient AS t)  
ORDER BY p.provider_code;

In four to six sentences, explain why the list is empty. Say what in the data causes it, what happens when the WHERE condition is checked for FM-15, and what you would change. You do not need to write the new query.

#### Course statements

**Academic integrity.** Homework in this course is individual work. You may talk with classmates about what a question means and how a clause works. You may not share, show or copy queries. Work that is not your own is reported under the College Honor Code.

**Generative AI.** You may use an AI tool to explain a concept or an error message. You may not give it a homework question or turn in SQL or written answers it produced. If you used an AI tool in any way, say how in a comment at the top of your file.

**Getting help.** Office hours are posted on the course page. The Learning Commons has database tutors Monday through Thursday, 3:00 to 8:00 p.m. Students who use approved accommodations should contact the instructor before the due date if the schedule needs to change.

## HW3\_Fall2026\_Key.docx

[Open the file](output/HW3_Fall2026_Key.docx) · Word document, 42 KB

CSC 240 Database Systems, Fall 2026, Sections 01, 02 and 90

Results are from clinic_fall2026.db, run in SQLite. Other queries that return the same rows by a correct method are also right.

##### Problem 1. Potassium results (8 points)

SELECT COUNT(\*) AS orders,  
COUNT(l.result_value) AS results,  
MIN(l.result_value) AS lowest,  
MAX(l.result_value) AS highest,  
ROUND(AVG(l.result_value), 2) AS average  
FROM lab_order AS l  
WHERE l.test_code = 'K'  
AND l.ordered_date BETWEEN '2026-01-01' AND '2026-06-30';

**Result** (1 row)

| **orders** | **results** | **lowest** | **highest** | **average** |
|------------|-------------|------------|-------------|-------------|
| 42         | 34          | 3.5        | 4.8         | 4.25        |

**Common mistake.** Using COUNT(\*) for both counts. It returns 42 in the results column, because COUNT(\*) counts the 8 orders that have no result yet. The other columns do not change, since MIN, MAX and AVG skip NULL.

##### Problem 2. Conditions for patient classes (12 points)

SELECT d.dx_code, d.description,  
COUNT(DISTINCT a.patient_id) AS patients  
FROM appointment AS a  
JOIN appointment_dx AS ad ON ad.appt_id = a.appt_id  
JOIN diagnosis AS d ON d.dx_code = ad.dx_code  
WHERE d.is_chronic = 1  
AND a.appt_date BETWEEN '2026-04-01' AND '2026-06-30'  
GROUP BY d.dx_code, d.description  
HAVING COUNT(DISTINCT a.patient_id) \>= 15  
ORDER BY patients DESC;

**Result** (5 rows)

| **dx_code** | **description**                                      | **patients** |
|-------------|------------------------------------------------------|--------------|
| I10         | Essential (primary) hypertension                     | 49           |
| E78.5       | Hyperlipidemia, unspecified                          | 36           |
| E11.9       | Type 2 diabetes mellitus without complications       | 31           |
| E66.9       | Obesity, unspecified                                 | 17           |
| K21.9       | Gastro-esophageal reflux disease without esophagitis | 15           |

**Common mistake.** Counting rows with COUNT(\*) instead of different patients. A patient seen three times is counted three times. Hypertension goes from 49 to 74, and the query returns 7 rows, because depression (F32.A) and anxiety (F41.1) now pass the cutoff.

##### Problem 3. Winter sick visits (12 points)

SELECT p.provider_code, COUNT(a.appt_id) AS sick_visits  
FROM provider AS p  
LEFT JOIN appointment AS a  
ON a.provider_id = p.provider_id  
AND a.visit_type = 'SICK'  
AND a.status = 'C'  
AND a.appt_date BETWEEN '2026-01-01' AND '2026-03-31'  
WHERE p.specialty = 'Family Medicine'  
AND p.hire_date \< '2026-01-01'  
GROUP BY p.provider_code  
ORDER BY sick_visits DESC, p.provider_code;

**Result** (13 rows)

| **provider_code** | **sick_visits** |
|-------------------|-----------------|
| FM-02             | 4               |
| FM-01             | 3               |
| FM-03             | 2               |
| FM-04             | 2               |
| FM-07             | 2               |
| FM-11             | 2               |
| FM-05             | 1               |
| FM-06             | 1               |
| FM-08             | 1               |
| FM-10             | 1               |
| FM-09             | 0               |
| FM-12             | 0               |
| FM-13             | 0               |

**Common mistake.** Putting the visit type, status and date conditions in WHERE. WHERE runs after the join, so it removes every provider who had no completed sick visit that winter. The query returns 10 rows, without FM-09, FM-12 and FM-13. A second mistake is COUNT(\*), which returns 13 rows but shows 1 for those three providers.

##### Problem 4. No-show rate by clinic (14 points)

SELECT c.clinic_name,  
SUM(CASE WHEN a.status = 'C' THEN 1 ELSE 0 END) AS completed,  
SUM(CASE WHEN a.status = 'N' THEN 1 ELSE 0 END) AS no_shows,  
ROUND(100.0 \* SUM(CASE WHEN a.status = 'N' THEN 1 ELSE 0 END)  
/ SUM(CASE WHEN a.status IN ('C', 'N') THEN 1 ELSE 0 END),  
1) AS no_show_rate  
FROM appointment AS a  
JOIN clinic AS c ON c.clinic_id = a.clinic_id  
WHERE a.appt_date BETWEEN '2026-01-01' AND '2026-06-30'  
GROUP BY c.clinic_name  
ORDER BY no_show_rate DESC;

**Result** (6 rows)

| **clinic_name** | **completed** | **no_shows** | **no_show_rate** |
|-----------------|---------------|--------------|------------------|
| Church Hill     | 89            | 20           | 18.3             |
| Mechanicsville  | 49            | 9            | 15.5             |
| Manchester      | 37            | 4            | 9.8              |
| Short Pump      | 113           | 12           | 9.6              |
| Midlothian      | 115           | 11           | 8.7              |
| Chester         | 24            | 2            | 7.7              |

**Common mistake.** Dividing one whole number by another. SQLite drops the fraction, so no-shows / (completed + no-shows) is 0 and every rate comes out as 0.0. If 100 (not 100.0) is multiplied in first, the rates lose their decimals, and Church Hill shows 18.0. A second mistake is dividing by all appointments, cancelled ones included. Church Hill drops from 18.3 to 16.9, and Mechanicsville from 15.5 to 12.9.

##### Problem 5. Diabetes care gap (14 points)

**(a)** With NOT EXISTS (7 points)

SELECT DISTINCT p.patient_id, p.birth_date  
FROM patient AS p  
JOIN appointment AS a ON a.patient_id = p.patient_id  
JOIN appointment_dx AS ad ON ad.appt_id = a.appt_id  
WHERE ad.dx_code = 'E11.9'  
AND NOT EXISTS (SELECT 1  
FROM appointment AS a2  
JOIN lab_order AS l ON l.appt_id = a2.appt_id  
WHERE a2.patient_id = p.patient_id  
AND l.test_code = 'A1C')  
ORDER BY p.patient_id;

**(b)** With NOT IN (7 points)

SELECT DISTINCT p.patient_id, p.birth_date  
FROM patient AS p  
JOIN appointment AS a ON a.patient_id = p.patient_id  
JOIN appointment_dx AS ad ON ad.appt_id = a.appt_id  
WHERE ad.dx_code = 'E11.9'  
AND p.patient_id NOT IN (SELECT a2.patient_id  
FROM appointment AS a2  
JOIN lab_order AS l ON l.appt_id = a2.appt_id  
WHERE l.test_code = 'A1C')  
ORDER BY p.patient_id;

Both queries return the rows below. Any two of NOT EXISTS, NOT IN and LEFT JOIN with IS NULL earn full credit, in either order. NOT IN is safe here because appointment.patient_id is never NULL.

**Result** (5 rows)

| **patient_id** | **birth_date** |
|----------------|----------------|
| 1004           | 1964-06-26     |
| 1067           | 1942-07-23     |
| 1086           | 1968-01-04     |
| 1098           | 1950-11-10     |
| 1107           | 1986-09-04     |

**Common mistake.** Checking the visit instead of the patient, for example with l.appt_id = a.appt_id in the subquery. That finds diabetes visits where no A1C was ordered that day. It returns 21 patients, and 16 of them had an A1C ordered at another visit.

##### Problem 6. A1C above the patient’s own average (15 points)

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
AND l.result_value \> pa.avg_value + 0.5  
ORDER BY a.patient_id, l.result_date;

**Result** (9 rows)

| **patient_id** | **result_date** | **result_value** | **patient_avg** |
|----------------|-----------------|------------------|-----------------|
| 1002           | 2026-04-05      | 8.9              | 8.13            |
| 1029           | 2026-03-07      | 8.6              | 7.1             |
| 1029           | 2026-06-30      | 9.0              | 7.1             |
| 1072           | 2026-04-10      | 8.2              | 7.6             |
| 1089           | 2026-02-06      | 9.2              | 8.07            |
| 1091           | 2026-04-11      | 9.0              | 7.43            |
| 1121           | 2026-04-24      | 8.1              | 6.76            |
| 1137           | 2026-04-14      | 8.2              | 7.15            |
| 1165           | 2026-01-12      | 9.6              | 8.2             |

A correlated subquery that averages the same patient’s A1C results returns the same rows.

**Common mistake.** Comparing with the average of all A1C results instead of the patient’s own. That average is 7.35, and the query returns 23 rows. They include the 9 correct rows and 14 others that are high overall but not more than 0.5 above that patient’s own average.

##### Problem 7. Visits and minutes by specialty (15 points)

**(a)** The join to appointment_dx makes one row for each diagnosis, so a visit with three diagnoses appears three times. That visit is counted three times and its minutes are added three times, so visits and total_minutes are too high. In Cardiology, for example, 7 visits and 180 minutes become 10 visits and 253 minutes, while the diagnoses column is right because each joined row is one diagnosis. (6 points: 3 for the repeated visit rows, 3 for saying that visits and total_minutes are wrong and diagnoses is right.)

**(b)** (9 points)

SELECT p.specialty,  
COUNT(a.appt_id) AS visits,  
SUM(a.minutes) AS total_minutes,  
SUM(dc.dx_count) AS diagnoses  
FROM appointment AS a  
JOIN provider AS p ON p.provider_id = a.provider_id  
JOIN (SELECT ad.appt_id, COUNT(\*) AS dx_count  
FROM appointment_dx AS ad  
GROUP BY ad.appt_id) AS dc ON dc.appt_id = a.appt_id  
WHERE a.status = 'C'  
AND a.appt_date BETWEEN '2026-04-01' AND '2026-06-30'  
GROUP BY p.specialty  
ORDER BY p.specialty;

**Result** (4 rows)

| **specialty**     | **visits** | **total_minutes** | **diagnoses** |
|-------------------|------------|-------------------|---------------|
| Cardiology        | 7          | 180               | 10            |
| Endocrinology     | 11         | 220               | 12            |
| Family Medicine   | 129        | 2821              | 222           |
| Internal Medicine | 66         | 1520              | 119           |

**Common mistake.** Changing only the count, to COUNT(DISTINCT a.appt_id). The visits column is then right, but total_minutes is not. Family Medicine still shows 4,937 instead of 2,821. SUM(DISTINCT a.minutes) is also wrong. It adds each different length once and returns 874.

##### Problem 8. An empty list (10 points)

**Model answer.** The subquery returns the pcp_id of every patient, and 19 of the 190 patients have not chosen a primary care provider, so the list contains NULL. NOT IN is true only when provider_id is different from every value in the list. For FM-15 the comparisons with real numbers are all true, but the comparison with NULL is unknown, because NULL is a missing value. That makes the whole condition unknown, and WHERE keeps a row only when the condition is true, so FM-15 is dropped. A provider who does have patients fails too, because a match makes NOT IN false, so no provider can pass. I would add WHERE t.pcp_id IS NOT NULL inside the subquery, or use NOT EXISTS instead.

Either change returns 7 providers: CA-01, CA-02, EN-01, EN-02, FM-13, FM-14 and FM-15.

**Common mistake.** Adding IS NOT NULL to the outer query, on p.provider_id. That column has no NULLs. The NULLs are still in the list, and the query still returns no rows.

## HW3\_Fall2026\_Key.sql

[Open the file](output/HW3_Fall2026_Key.sql) · SQL code, 4 KB

```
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
```
