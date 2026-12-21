# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CSC240\_Syllabus\_Fall2026.docx

[Open the file](inputs/CSC240_Syllabus_Fall2026.docx) · Word document, 41 KB

Fall 2026 \| 3 credits \| B.S. in Health Informatics  
Fall Line College of Health Sciences, a division of Fall Line Health, Richmond, Virginia

#### 1. Sections and instructors

| **Section** | **Meets**                | **Room** | **Instructor** | **Email**                    |
|-------------|--------------------------|----------|----------------|------------------------------|
| 01          | Mon/Wed 10:00–11:15 a.m. | Byrd 214 | Noah Daniels   | ndaniels@falllinecollege.edu |
| 02          | Tue/Thu 1:00–2:15 p.m.   | Byrd 214 | Noah Daniels   | ndaniels@falllinecollege.edu |
| 90          | Wed 6:00–8:45 p.m.       | Byrd 110 | Thomas Walker  | twalker@falllinecollege.edu  |

Course coordinator: Rebecca Mendoza, rmendoza@falllinecollege.edu. All three sections share the same syllabus, homework, due dates and exams.

#### 2. Description

Relational databases and SQL for students who will work with clinical and operational data. The first half of the course is about asking questions of a database that already exists. The second half is about designing one. Prerequisite: CSC 120 Introduction to Programming or HIN 150 Health Data Fundamentals, with a C or better.

#### 3. Course learning outcomes

By the end of the course a student can:

> **CLO 1.** Explain tables, keys and relationships in a relational database.
>
> **CLO 2.** Write SQL queries that filter, sort and combine data from several tables.
>
> **CLO 3.** Summarize data with aggregate functions, grouping and conditional expressions.
>
> **CLO 4.** Use subqueries, common table expressions and window functions to answer multi-step questions.
>
> **CLO 5.** Find and correct errors in queries, and check results against the data.
>
> **CLO 6.** Design a normalized schema from a description of an organization’s work.
>
> **CLO 7.** Apply constraints, transactions and access controls that protect health data.

#### 4. Materials

- Alan Beaulieu, Learning SQL, 3rd edition (O’Reilly, 2020). Available free through the College library.

- SQLite 3.39 or later, and DB Browser for SQLite. Both are free and are installed in Byrd 110 and Byrd 214.

- The course database, clinic_fall2026.db, and its data dictionary, posted on the course page. The data are synthetic.

#### 5. Grading

| **Component**              | **Weight** |
|----------------------------|------------|
| Homework (5, equal weight) | 35%        |
| In-class labs              | 10%        |
| Midterm exam               | 20%        |
| Design project             | 15%        |
| Final exam                 | 20%        |

A 93–100, A− 90–92, B+ 87–89, B 83–86, B− 80–82, C+ 77–79, C 73–76, C− 70–72, D 60–69, F below 60.

#### 6. Weekly schedule

| **Week** | **Week of** | **Topics**                                                                                                    | **Reading**   |
|----------|-------------|---------------------------------------------------------------------------------------------------------------|---------------|
| 1        | Aug 24      | Relational model, keys, relationships; tour of the clinic database                                            | Ch. 1–2       |
| 2        | Aug 31      | SELECT, WHERE, ORDER BY, DISTINCT; LIKE, BETWEEN, IN lists; NULL and IS NULL; date(), strftime(), julianday() | Ch. 3–4, 7    |
| 3        | Sep 7       | Inner joins: JOIN … ON, table aliases. No class Mon Sep 7 (Labor Day)                                         | Ch. 5         |
| 4        | Sep 14      | Joins across three or more tables; self-joins; LEFT JOIN, and conditions in ON compared with WHERE            | Ch. 5, 10     |
| 5        | Sep 21      | COUNT, SUM, AVG, MIN, MAX; COUNT(DISTINCT); GROUP BY and HAVING; CASE; COALESCE, ROUND, CAST                  | Ch. 8, 11     |
| 6        | Sep 28      | Subqueries: scalar, IN and NOT IN, EXISTS and NOT EXISTS, correlated; subqueries in FROM                      | Ch. 9         |
| 7        | Oct 5       | Set operations: UNION, INTERSECT, EXCEPT. Midterm review                                                      | Ch. 6         |
| 8        | Oct 12      | Fall break Mon–Tue Oct 12–13. Midterm: Wed Oct 14 (01, 90), Thu Oct 15 (02). Covers Weeks 1–7                 | —             |
| 9        | Oct 19      | Common table expressions (WITH); views                                                                        | Ch. 9, 14     |
| 10       | Oct 26      | Window functions: ranking, running totals, LAG and LEAD                                                       | Ch. 16        |
| 11       | Nov 2       | Entity-relationship modeling                                                                                  | Handout       |
| 12       | Nov 9       | Normalization to third normal form                                                                            | Handout       |
| 13       | Nov 16      | CREATE TABLE, constraints, transactions                                                                       | Ch. 2, 12, 13 |
| 14       | Nov 23      | Indexes; access control and audit for health data. No class Wed–Fri Nov 25–27 (Thanksgiving)                  | Ch. 13        |
| 15       | Nov 30      | Design project presentations; review. Last day of classes Fri Dec 4                                           | —             |
| —        | Dec 7       | Final exams, Dec 7–11                                                                                         | —             |

#### 7. Homework

| **No.** | **Covers**                                   | **Released (9:00 a.m.)** | **Due (11:59 p.m.)** | **Key posted** |
|---------|----------------------------------------------|--------------------------|----------------------|----------------|
| HW1     | Weeks 1–2: selecting and filtering           | Mon Aug 31               | Fri Sep 11           | Mon Sep 14     |
| HW2     | Weeks 3–4: inner joins and self-joins        | Mon Sep 14               | Fri Sep 25           | Mon Sep 28     |
| HW3     | Weeks 4–6: outer joins, grouping, subqueries | Mon Sep 28               | Fri Oct 9            | Mon Oct 12     |
| HW4     | Weeks 9–10: CTEs and window functions        | Mon Oct 26               | Fri Nov 6            | Mon Nov 9      |
| HW5     | Weeks 11–12: modeling and normalization      | Mon Nov 9                | Fri Nov 20           | Mon Nov 23     |

- Homework is released and turned in on the course page. Times are Eastern. Every section has the same due date.

- Each homework is worth 100 points and is planned for about four hours of work, or somewhat less for HW1 and HW2.

- SQL homework is turned in as one plain text file named with the homework number and your last name, for example HW2_Lastname.sql. Put written answers in the same file as comments. The file must run from top to bottom in SQLite without errors.

- Late work loses 10 points for each day or part of a day, for up to 48 hours. Nothing is accepted after that because the key is posted the next morning.

- A homework uses only SQL that has been covered by the end of the weeks it lists.

#### 8. Course statements

These three statements apply to all work in the course and are printed on every homework handout.

**Academic integrity.** Homework in this course is individual work. You may talk with classmates about what a question means and how a clause works. You may not share, show or copy queries. Work that is not your own is reported under the College Honor Code.

**Generative AI.** You may use an AI tool to explain a concept or an error message. You may not give it a homework question or turn in SQL or written answers it produced. If you used an AI tool in any way, say how in a comment at the top of your file.

**Getting help.** Office hours are posted on the course page. The Learning Commons has database tutors Monday through Thursday, 3:00 to 8:00 p.m. Students who use approved accommodations should contact the instructor before the due date if the schedule needs to change.

#### 9. Attendance and communication

Labs happen in class and cannot be made up, but the two lowest lab scores are dropped. Students on clinical rotation should send their schedule to the instructor in the first two weeks. Instructors answer email within one business day.

Accessibility Services: Nicole Arnold, narnold@falllinecollege.edu, Byrd 031. Course page and login problems: Stephanie Mills, smills@falllinecollege.edu.

## HW2\_Fall2026.docx

[Open the file](inputs/HW2_Fall2026.docx) · Word document, 40 KB

CSC 240 Database Systems, Fall 2026, Sections 01, 02 and 90

| **Released**     | Monday, September 14, 2026, 9:00 a.m.                                                   |
|------------------|-----------------------------------------------------------------------------------------|
| **Due**          | Friday, September 25, 2026, 11:59 p.m. Eastern                                          |
| **Late work**    | 10 points off per day or part of a day, accepted until Sunday, September 27, 11:59 p.m. |
| **Points**       | 100                                                                                     |
| **Planned time** | About 3 and a half hours                                                                |
| **Database**     | clinic_fall2026.db, with the data dictionary                                            |
| **Turn in**      | One file, HW2_Lastname.sql, on the course page                                          |

#### What this homework practices

- Joining two or more tables with JOIN … ON (CLO 2)

- Joining a table to itself, and using one table twice in a query (CLO 2)

- Finding the cause of a wrong result and fixing it (CLO 5)

#### Before you start

Use a fresh copy of the database from the course page. Open it and run the line below. You should get 845. If you do not, download the file again.

SELECT COUNT(\*) FROM appointment;

#### Rules for every query

- Use only SQL covered through Week 4.

- Write joins as JOIN … ON. Do not list tables with commas.

- Give every table an alias and put it in front of every column name.

- Return exactly the columns listed, in the order listed and with those names.

- Type dates as text in the form '2026-06-30'.

- Put a comment with the problem number above each answer.

Each problem tells you how many rows to expect. Use that number to check yourself. A query can return the right number of rows and still be wrong, so look at the rows too.

#### Problems

##### Problem 1. Internal medicine roster (10 points)

The scheduling office is updating its phone tree and needs to know where each internal medicine provider is based.

| **Columns**       | provider_code, credential, clinic_name |
|-------------------|----------------------------------------|
| **Sort by**       | clinic_name, then provider_code        |
| **Rows expected** | 5                                      |

##### Problem 2. Cancelled annual exams (14 points)

A quality nurse wants to call patients whose annual exam was cancelled between January 1 and July 31, 2026. List each cancelled annual exam with the clinic where it was booked and the provider who would have seen the patient.

| **Columns**       | appt_date, appt_time, clinic_name, provider_code |
|-------------------|--------------------------------------------------|
| **Sort by**       | appt_date, then appt_time                        |
| **Rows expected** | 4                                                |

##### Problem 3. LDL results above range (16 points)

The lipid clinic reviews every LDL result that comes back above the upper reference limit. List the ones resulted in June 2026. Take the limit from the lab_test table. Do not type the number into your query.

| **Columns**       | patient_id, result_date, result_value, ref_high |
|-------------------|-------------------------------------------------|
| **Sort by**       | result_value from highest to lowest             |
| **Rows expected** | 6                                               |

##### Problem 4. Supervision across clinics (18 points)

Nurse practitioners and physician assistants work under a supervising physician. Compliance wants a list of those whose supervisor is based at a different clinic.

| **Columns**       | provider_code, credential, home_clinic_id, supervisor_code, supervisor_clinic_id |
|-------------------|----------------------------------------------------------------------------------|
| **Sort by**       | provider_code                                                                    |
| **Rows expected** | 3                                                                                |

##### Problem 5. Float coverage in May and June (20 points)

Providers sometimes cover at a clinic other than their own. List every completed visit in May and June 2026 where that happened, showing the provider’s home clinic and the clinic where the visit took place. You will need the clinic table twice.

| **Columns**       | appt_date, provider_code, home_clinic, visit_clinic |
|-------------------|-----------------------------------------------------|
| **Sort by**       | appt_date, then provider_code                       |
| **Rows expected** | 5                                                   |

##### Problem 6. Too many infections (22 points)

A student worker was asked for every visit from January through March 2026 with a diagnosis of acute pharyngitis (J02.9) or urinary tract infection (N39.0). The query below runs without an error, but it returns 6,625 rows.

SELECT a.appt_date, a.appt_time, a.patient_id, d.description  
FROM appointment AS a  
JOIN appointment_dx AS ad  
JOIN diagnosis AS d ON d.dx_code = ad.dx_code  
WHERE d.dx_code IN ('J02.9', 'N39.0')  
AND a.appt_date BETWEEN '2026-01-01' AND '2026-03-31'  
ORDER BY a.appt_date, a.appt_time;

\(a\) In two or three sentences, explain what the query is doing wrong and where the extra rows come from. (10 points)

\(b\) Write the corrected query. It should return the same four columns in the same order, with 11 rows. (12 points)

#### Course statements

**Academic integrity.** Homework in this course is individual work. You may talk with classmates about what a question means and how a clause works. You may not share, show or copy queries. Work that is not your own is reported under the College Honor Code.

**Generative AI.** You may use an AI tool to explain a concept or an error message. You may not give it a homework question or turn in SQL or written answers it produced. If you used an AI tool in any way, say how in a comment at the top of your file.

**Getting help.** Office hours are posted on the course page. The Learning Commons has database tutors Monday through Thursday, 3:00 to 8:00 p.m. Students who use approved accommodations should contact the instructor before the due date if the schedule needs to change.

## HW2\_Fall2026\_Key.docx

[Open the file](inputs/HW2_Fall2026_Key.docx) · Word document, 40 KB

CSC 240 Database Systems, Fall 2026, Sections 01, 02 and 90

Results are from clinic_fall2026.db, run in SQLite. Other queries that return the same rows by a correct method are also right.

##### Problem 1. Internal medicine roster (10 points)

SELECT p.provider_code, p.credential, c.clinic_name  
FROM provider AS p  
JOIN clinic AS c ON c.clinic_id = p.home_clinic_id  
WHERE p.specialty = 'Internal Medicine'  
ORDER BY c.clinic_name, p.provider_code;

**Result** (5 rows)

| **provider_code** | **credential** | **clinic_name** |
|-------------------|----------------|-----------------|
| IM-04             | MD             | Church Hill     |
| IM-05             | PA             | Church Hill     |
| IM-03             | MD             | Mechanicsville  |
| IM-01             | MD             | Short Pump      |
| IM-02             | NP             | Short Pump      |

**Common mistake.** Joining on provider_id = clinic_id. Both are integers, so the query runs, but it pairs providers with clinics by accident of numbering and returns a single row.

##### Problem 2. Cancelled annual exams (14 points)

SELECT a.appt_date, a.appt_time, c.clinic_name, p.provider_code  
FROM appointment AS a  
JOIN clinic AS c ON c.clinic_id = a.clinic_id  
JOIN provider AS p ON p.provider_id = a.provider_id  
WHERE a.visit_type = 'ANNUAL'  
AND a.status = 'X'  
AND a.appt_date BETWEEN '2026-01-01' AND '2026-07-31'  
ORDER BY a.appt_date, a.appt_time;

**Result** (4 rows)

| **appt_date** | **appt_time** | **clinic_name** | **provider_code** |
|---------------|---------------|-----------------|-------------------|
| 2026-04-10    | 09:20         | Short Pump      | IM-01             |
| 2026-04-13    | 11:20         | Manchester      | FM-04             |
| 2026-06-15    | 11:00         | Mechanicsville  | FM-07             |
| 2026-07-24    | 15:00         | Short Pump      | FM-10             |

**Common mistake.** Filtering on status = 'N'. Those are no-shows, not cancellations, and there are 14 of them.

##### Problem 3. LDL results above range (16 points)

SELECT a.patient_id, l.result_date, l.result_value, t.ref_high  
FROM lab_order AS l  
JOIN appointment AS a ON a.appt_id = l.appt_id  
JOIN lab_test AS t ON t.test_code = l.test_code  
WHERE l.test_code = 'LDL'  
AND l.result_value \> t.ref_high  
AND l.result_date BETWEEN '2026-06-01' AND '2026-06-30'  
ORDER BY l.result_value DESC;

**Result** (6 rows)

| **patient_id** | **result_date** | **result_value** | **ref_high** |
|----------------|-----------------|------------------|--------------|
| 1126           | 2026-06-12      | 148.0            | 130.0        |
| 1185           | 2026-06-26      | 147.0            | 130.0        |
| 1055           | 2026-06-10      | 141.0            | 130.0        |
| 1123           | 2026-06-02      | 140.0            | 130.0        |
| 1075           | 2026-06-01      | 136.0            | 130.0        |
| 1091           | 2026-06-14      | 133.0            | 130.0        |

**Common mistake.** Filtering on ordered_date instead of result_date. That returns 4 rows, because some tests ordered in one month result in the next.

##### Problem 4. Supervision across clinics (18 points)

SELECT p.provider_code, p.credential, p.home_clinic_id,  
s.provider_code AS supervisor_code,  
s.home_clinic_id AS supervisor_clinic_id  
FROM provider AS p  
JOIN provider AS s ON s.provider_id = p.supervisor_id  
WHERE p.home_clinic_id \<\> s.home_clinic_id  
ORDER BY p.provider_code;

**Result** (3 rows)

| **provider_code** | **credential** | **home_clinic_id** | **supervisor_code** | **supervisor_clinic_id** |
|-------------------|----------------|--------------------|---------------------|--------------------------|
| CA-02             | NP             | 4                  | CA-01               | 3                        |
| EN-02             | NP             | 5                  | EN-01               | 3                        |
| FM-14             | PA             | 7                  | FM-11               | 5                        |

**Common mistake.** Reversing the join, ON p.provider_id = s.supervisor_id. It still returns 3 rows, but the supervisors appear in the provider column.

##### Problem 5. Float coverage in May and June (20 points)

SELECT a.appt_date, p.provider_code,  
h.clinic_name AS home_clinic,  
v.clinic_name AS visit_clinic  
FROM appointment AS a  
JOIN provider AS p ON p.provider_id = a.provider_id  
JOIN clinic AS h ON h.clinic_id = p.home_clinic_id  
JOIN clinic AS v ON v.clinic_id = a.clinic_id  
WHERE a.clinic_id \<\> p.home_clinic_id  
AND a.status = 'C'  
AND a.appt_date BETWEEN '2026-05-01' AND '2026-06-30'  
ORDER BY a.appt_date, p.provider_code;

**Result** (5 rows)

| **appt_date** | **provider_code** | **home_clinic** | **visit_clinic** |
|---------------|-------------------|-----------------|------------------|
| 2026-05-05    | IM-01             | Short Pump      | Church Hill      |
| 2026-05-13    | EN-01             | Short Pump      | Manchester       |
| 2026-05-27    | IM-04             | Church Hill     | Midlothian       |
| 2026-06-03    | FM-02             | Midlothian      | Church Hill      |
| 2026-06-03    | FM-10             | Short Pump      | Church Hill      |

**Common mistake.** Leaving out the status condition. That counts visits that were cancelled or missed and returns 8 rows.

##### Problem 6. Too many infections (22 points)

**(a)** The join to appointment_dx has no ON condition, so every appointment is paired with every diagnosis row. From January through March there are 265 appointments, and in the whole table there are 25 diagnosis rows with one of the two codes. 265 × 25 = 6,625. Each infection is listed against every visit in the quarter, including visits by other patients. (10 points: 5 for naming the missing condition, 5 for explaining the pairing.)

**(b)**

SELECT a.appt_date, a.appt_time, a.patient_id, d.description  
FROM appointment AS a  
JOIN appointment_dx AS ad ON ad.appt_id = a.appt_id  
JOIN diagnosis AS d ON d.dx_code = ad.dx_code  
WHERE d.dx_code IN ('J02.9', 'N39.0')  
AND a.appt_date BETWEEN '2026-01-01' AND '2026-03-31'  
ORDER BY a.appt_date, a.appt_time;

**Result** (11 rows)

| **appt_date** | **appt_time** | **patient_id** | **description**                             |
|---------------|---------------|----------------|---------------------------------------------|
| 2026-01-26    | 13:20         | 1038           | Urinary tract infection, site not specified |
| 2026-01-29    | 08:00         | 1064           | Urinary tract infection, site not specified |
| 2026-01-30    | 08:00         | 1139           | Acute pharyngitis, unspecified              |
| 2026-02-27    | 09:40         | 1088           | Acute pharyngitis, unspecified              |
| 2026-03-04    | 14:40         | 1114           | Acute pharyngitis, unspecified              |
| 2026-03-12    | 10:20         | 1129           | Urinary tract infection, site not specified |
| 2026-03-13    | 09:20         | 1103           | Urinary tract infection, site not specified |
| 2026-03-18    | 09:00         | 1003           | Urinary tract infection, site not specified |
| 2026-03-18    | 15:20         | 1087           | Urinary tract infection, site not specified |
| 2026-03-18    | 16:40         | 1004           | Urinary tract infection, site not specified |
| 2026-03-19    | 16:20         | 1158           | Urinary tract infection, site not specified |

**Common mistake.** Adding DISTINCT to the original query. It removes repeated rows but leaves visits that had neither diagnosis.

## HW3\_Blueprint\_Fall2026.xlsx

[Open the file](inputs/HW3_Blueprint_Fall2026.xlsx) · Excel workbook, 9 KB

**Sheet: HW3**

| CSC 240 Homework 3 blueprint, Fall 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Outer joins, grouping, subqueries (Weeks 4–6). R. Mendoza, rev. 8/17/2026 |   |   |   |   |   |   |
| Slot | Skill | CLO | Points | Minutes | Result size | Notes |
| 1 | Aggregates over one table, with a WHERE | 3 | 8 | 10 | 1 row | Warm-up. At least three aggregates. |
| 2 | Join, GROUP BY, HAVING | 2, 3 | 12 | 25 | 3–15 rows | Needs both a WHERE condition and a HAVING condition. |
| 3 | LEFT JOIN that keeps rows with a count of zero | 2, 3 | 12 | 25 | 3–15 rows | Put a filter on the right-hand table, so that ON or WHERE matters. At least one zero in the result. |
| 4 | Conditional counts with CASE | 3 | 14 | 30 | one row per clinic with visits | No-show rate by clinic. Carried over from Fall 2025, slot 4. First half of 2026. |
| 5 | Rows with no match | 2, 4 | 14 | 30 | 3–15 rows | Students write it two ways and get the same rows. Points split between the two. |
| 6 | Comparison with the average of the row’s own group | 4 | 15 | 40 | 3–15 rows | Subquery required. The average is per group, not overall. |
| 7 | Debugging | 5 | 15 | 40 | 3–15 rows | Joining to a detail table inflates a count or sum. We print a query that runs but gives wrong numbers. Students explain, then fix. |
| 8 | Written answer on NULL | 5 | 10 | 20 | no query to write | NULL in one of the Week 4–6 topics. Print a short query to reason about. 4–6 sentences. |
|   | Total |   | 100 | 220 |   | Plus about 20 minutes to read and set up: 4 hours. |

**Sheet: Rules for all homework**

| Rules for all CSC 240 homework |   |
|---|---|
| Rule | Detail |
| Scope | Students must be able to finish with SQL taught by the end of the weeks the homework covers. The key stays inside that too. |
| Real questions | Each problem is something a clinic, lab or office would ask. State the question, not the clause to use, unless the slot calls for a method. |
| Printed check | Every query problem lists the output columns, the sort order and the number of rows. The handout shows no answers. |
| Sort order | The sort must settle every row. No ties left over on this database. |
| The mistake must show | Choose each question so that the most likely mistake changes the result on this database. The key names the mistake and says what it returns. |
| Spread | Use at least six of the eight tables across the homework. |
| Dates | Fixed dates only. Nothing that depends on the day it is run. |
| GROUP BY | Every column in SELECT that is not inside an aggregate is in GROUP BY. SQLite will not enforce this, so the handout says it. |
| Sound key | Every result table in the key is output from the posted database. |
| Statements | The three course statements in syllabus section 8 are printed word for word. |

## HW3\_Fall2025.pdf

[Open the file](inputs/HW3_Fall2025.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
CSC 240 Database Systems  |  Homework 3, Fall 2025
Homework 3: Grouping and Subqueries
CSC 240 Database Systems, Fall 2025, Sections 01 and 90
Due Friday, October 10, 2025, 11:59 p.m.  |  100 points  |  Database: clinic_fall2025.db
Turn in one file, HW3_Lastname.sql. Put written answers in comments. Number each answer.
1. Completed visits, first quarter (10 points)
How many visits were completed from January through March 2025, and what was their average length 
in minutes? Return one row with the columns visits and avg_minutes, rounded to one decimal place.
2. Busy providers (12 points)
List each provider with at least 40 completed visits. Show provider_code and completed_visits, busiest 
first. (7 rows)
3. Use of the lab menu (12 points)
The lab wants to know how often each test on its menu is ordered. Show every test in lab_test with the 
number of orders, including tests that were never ordered. Columns: test_code, orders. Most ordered 
first, then test_code. (14 rows)
4. No-show rate by clinic (14 points)
Clinic Operations reports a no-show rate for each clinic twice a year. For January 1 through June 30, 
2025, show each clinic with its completed visits, its no-shows and its no-show rate. The rate is no-shows 
divided by completed visits plus no-shows, as a percentage rounded to one decimal place. Leave out 
cancelled visits. Count each visit at the clinic where it was booked. Columns: clinic_name, completed, 
no_shows, no_show_rate. Highest rate first. (6 rows)
5. Registered but never booked (14 points)
List the patients who have never had an appointment of any kind. Show patient_id and registered_date, 
sorted by patient_id. Write the query two ways. (11 rows)
6. Longer than usual (14 points)
List completed visits in June 2025 that ran more than 15 minutes over the average for their visit type. 
Show appt_id, visit_type and minutes, longest first. (9 rows)
7. Providers at each clinic (14 points)
The query below should show how many providers are based at each clinic, with 0 for a clinic that has 
none. It shows 1 for the new Chester annex, which has no providers yet. Explain why, and fix it.
SELECT c.clinic_name, COUNT(*) AS providers
FROM clinic AS c
LEFT JOIN provider AS p ON p.home_clinic_id = c.clinic_id
GROUP BY c.clinic_name
ORDER BY c.clinic_name;
Fall Line College of Health Sciences  |  Page 1

--- page 2 of 2 ---
CSC 240 Database Systems  |  Homework 3, Fall 2025
8. WHERE or HAVING? (10 points)
In four or five sentences, explain the difference between WHERE and HAVING. Use problem 2 as your 
example. Say what would happen if you moved the condition on completed visits into WHERE.
Fall Line College of Health Sciences  |  Page 2
```

## clinic\_data\_dictionary.pdf

[Open the file](inputs/clinic_data_dictionary.pdf) · PDF, 224 KB

```
--- page 1 of 3 ---
CSC 240 Database Systems  |  Data dictionary, clinic_fall2026
Clinic Teaching Database: Data Dictionary
Version 2026.2, August 7, 2026. Prepared by Anthony Perez, Clinic Operations Analytics, Fall Line Health, 
for CSC 240.
The database imitates a stretch of scheduling, diagnosis and lab activity in the system’s community 
clinics. All records are synthetic. No row describes a real patient or employee, and by policy the teaching 
copy holds no names. Appointments run from January 2 to September 30, 2026. Statuses and lab results 
are as of the close of business on July 31, 2026, so later appointments are still scheduled or have been 
cancelled in advance.
clinic (7 rows)
One row per community clinic. Ashland opens September 14, 2026 and has no visits yet.
Column
Type
Notes
clinic_id
INTEGER
Primary key
clinic_name
TEXT
Unique
city
TEXT
opened_date
TEXT
First day open to patients
exam_rooms
INTEGER
provider (24 rows)
One row per physician, nurse practitioner or physician assistant, including those hired for Ashland.
Column
Type
Notes
provider_id
INTEGER
Primary key
provider_code
TEXT
Unique. Specialty prefix and number, such as FM-03
credential
TEXT
MD, DO, NP or PA
specialty
TEXT
Family Medicine, Internal Medicine, Endocrinology or Cardiology
Fall Line College of Health Sciences  |  Page 1

--- page 2 of 3 ---
CSC 240 Database Systems  |  Data dictionary, clinic_fall2026
Column
Type
Notes
home_clinic_id
INTEGER
Clinic where the provider is based. Providers sometimes cover elsewhere
hire_date
TEXT
Date hired into the system
supervisor_id
INTEGER
Supervising physician, for NPs and PAs. NULL for MDs and DOs
patient (190 rows)
One row per registered patient. Some have registered but never booked.
Column
Type
Notes
patient_id
INTEGER
Primary key
birth_date
TEXT
sex
TEXT
F or M
zip
TEXT
Five digits, stored as text
registered_date
TEXT
pcp_id
INTEGER
Primary care provider. NULL if none has been chosen
appointment (845 rows)
One row per booked appointment, whatever became of it.
Column
Type
Notes
appt_id
INTEGER
Primary key. Numbers have gaps
patient_id
INTEGER
Refers to patient
provider_id
INTEGER
Refers to provider
clinic_id
INTEGER
Clinic where the visit was booked. Can differ from the provider’s home 
clinic
appt_date
TEXT
appt_time
TEXT
24-hour, HH:MM
visit_type
TEXT
NEW new patient, FOLLOWUP, ANNUAL annual exam, SICK same-day 
illness, TELE telehealth
status
TEXT
C completed, N no-show, X cancelled, S scheduled and not yet held
minutes
INTEGER
Length of the visit. NULL unless status is C
diagnosis (17 rows)
ICD-10-CM codes used in the teaching data.
Column
Type
Notes
dx_code
TEXT
Primary key
description
TEXT
is_chronic
INTEGER
1 chronic, 0 not
Fall Line College of Health Sciences  |  Page 2

--- page 3 of 3 ---
CSC 240 Database Systems  |  Data dictionary, clinic_fall2026
appointment_dx (838 rows)
Diagnoses recorded at completed visits. A visit can have several.
Column
Type
Notes
appt_id
INTEGER
Primary key with dx_code. Refers to appointment
dx_code
TEXT
Refers to diagnosis
dx_rank
INTEGER
1 is the main diagnosis for the visit
lab_test (14 rows)
The lab menu. Not every test has been ordered.
Column
Type
Notes
test_code
TEXT
Primary key
test_name
TEXT
unit
TEXT
ref_low
REAL
Lower reference limit. NULL if the test has only an upper limit
ref_high
REAL
Upper reference limit
lab_order (443 rows)
Tests ordered at completed visits. One row per test, so a visit can have none, one or several.
Column
Type
Notes
order_id
INTEGER
Primary key. Numbers have gaps
appt_id
INTEGER
Refers to appointment
test_code
TEXT
Refers to lab_test
priority
TEXT
R routine, S stat
ordered_date
TEXT
Same as the visit date
result_date
TEXT
NULL if not resulted
result_value
REAL
NULL if not resulted
Conventions

Dates are text in the form YYYY-MM-DD, so they sort and compare correctly.

No-show rate, as Clinic Operations reports it: no-shows divided by completed visits plus no-shows, 
as a percentage to one decimal place. Cancelled and still-scheduled appointments are left out. A visit 
counts toward the clinic where it was booked.

Foreign keys are declared. SQLite enforces them only after PRAGMA foreign_keys = ON.
Questions about the data: Anthony Perez, aperez@falllinehealth.org.
Fall Line College of Health Sciences  |  Page 3
```

## clinic\_fall2026.db

[Open the file](inputs/clinic_fall2026.db) · SQLite database, 152 KB

**Table: clinic** (7 rows)

| clinic\_id | clinic\_name | city | opened\_date | exam\_rooms |
|---|---|---|---|---|
| 1 | Church Hill | Richmond | 2009-04-06 | 10 |
| 2 | Manchester | Richmond | 2012-09-10 | 8 |
| 3 | Short Pump | Henrico | 2014-06-02 | 14 |
| 4 | Mechanicsville | Mechanicsville | 2016-01-11 | 9 |
| 5 | Midlothian | Midlothian | 2017-08-21 | 12 |
| 6 | Chester | Chester | 2021-03-15 | 6 |
| 7 | Ashland | Ashland | 2026-09-14 | 6 |

**Table: provider** (24 rows)

| provider\_id | provider\_code | credential | specialty | home\_clinic\_id | hire\_date | supervisor\_id |
|---|---|---|---|---|---|---|
| 1 | FM-01 | MD | Family Medicine | 1 | 2010-02-15 |   |
| 2 | IM-01 | MD | Internal Medicine | 3 | 2014-06-02 |   |
| 3 | FM-02 | DO | Family Medicine | 5 | 2017-08-21 |   |
| 4 | FM-03 | NP | Family Medicine | 1 | 2015-10-05 | 1 |
| 5 | FM-04 | MD | Family Medicine | 2 | 2012-09-10 |   |
| 6 | FM-05 | PA | Family Medicine | 2 | 2018-03-19 | 5 |
| 7 | CA-01 | MD | Cardiology | 3 | 2015-01-12 |   |
| 8 | IM-02 | NP | Internal Medicine | 3 | 2019-07-08 | 2 |
| 9 | IM-03 | MD | Internal Medicine | 4 | 2016-01-11 |   |
| 10 | FM-06 | NP | Family Medicine | 4 | 2020-11-02 | 9 |
| 11 | FM-07 | PA | Family Medicine | 5 | 2018-05-14 | 3 |
| 12 | EN-01 | MD | Endocrinology | 3 | 2019-09-03 |   |
| 13 | EN-02 | NP | Endocrinology | 5 | 2021-06-21 | 12 |
| 14 | FM-08 | DO | Family Medicine | 6 | 2021-03-15 |   |
| 15 | FM-09 | NP | Family Medicine | 6 | 2016-08-22 | 14 |

… (9 more rows in the original file)

**Table: patient** (190 rows)

| patient\_id | birth\_date | sex | zip | registered\_date | pcp\_id |
|---|---|---|---|---|---|
| 1001 | 1977-06-13 | F | 23238 | 2025-12-04 | 2 |
| 1002 | 1959-07-18 | F | 23234 | 2016-09-09 | 5 |
| 1003 | 1963-02-05 | F | 23059 | 2016-08-26 | 2 |
| 1004 | 1964-06-26 | F | 23114 | 2018-05-21 | 3 |
| 1005 | 2006-06-15 | M | 23223 | 2015-05-01 | 1 |
| 1006 | 1965-05-10 | M | 23224 | 2023-11-16 | 6 |
| 1007 | 1982-10-20 | M | 23113 | 2023-07-14 |   |
| 1008 | 1986-04-18 | F | 23219 | 2015-03-20 | 1 |
| 1009 | 1953-09-02 | F | 23113 | 2023-07-05 | 3 |
| 1010 | 1948-08-26 | M | 23113 | 2019-10-22 | 3 |
| 1011 | 1965-05-04 | F | 23224 | 2015-02-03 | 5 |
| 1012 | 1985-11-05 | F | 23238 | 2017-04-20 | 2 |
| 1013 | 1986-04-19 | F | 23114 | 2025-08-15 | 11 |
| 1014 | 1953-05-28 | F | 23231 | 2022-04-07 | 1 |
| 1015 | 1996-05-20 | F | 23060 | 2016-09-22 | 2 |

… (175 more rows in the original file)

**Table: appointment** (845 rows)

| appt\_id | patient\_id | provider\_id | clinic\_id | appt\_date | appt\_time | visit\_type | status | minutes |
|---|---|---|---|---|---|---|---|---|
| 50213 | 1075 | 4 | 1 | 2026-01-02 | 11:20 | ANNUAL | C | 43 |
| 50214 | 1156 | 3 | 5 | 2026-01-05 | 09:40 | ANNUAL | N |   |
| 50215 | 1150 | 20 | 5 | 2026-01-05 | 10:00 | FOLLOWUP | X |   |
| 50217 | 1047 | 11 | 5 | 2026-01-06 | 08:40 | ANNUAL | C | 35 |
| 50218 | 1099 | 16 | 1 | 2026-01-06 | 10:20 | FOLLOWUP | C | 22 |
| 50219 | 1026 | 9 | 4 | 2026-01-06 | 14:40 | FOLLOWUP | C | 20 |
| 50222 | 1154 | 1 | 1 | 2026-01-06 | 15:40 | FOLLOWUP | C | 24 |
| 50225 | 1169 | 11 | 5 | 2026-01-06 | 16:20 | NEW | C | 28 |
| 50227 | 1069 | 1 | 1 | 2026-01-06 | 16:40 | TELE | C | 8 |
| 50230 | 1161 | 9 | 1 | 2026-01-07 | 10:20 | FOLLOWUP | X |   |
| 50232 | 1169 | 3 | 5 | 2026-01-07 | 11:40 | SICK | C | 18 |
| 50235 | 1090 | 5 | 2 | 2026-01-07 | 11:40 | FOLLOWUP | C | 25 |
| 50237 | 1096 | 19 | 3 | 2026-01-07 | 14:00 | TELE | C | 10 |
| 50238 | 1141 | 14 | 6 | 2026-01-07 | 14:40 | FOLLOWUP | C | 32 |
| 50239 | 1032 | 16 | 1 | 2026-01-07 | 16:20 | TELE | C | 14 |

… (830 more rows in the original file)

**Table: diagnosis** (17 rows)

| dx\_code | description | is\_chronic |
|---|---|---|
| E03.9 | Hypothyroidism, unspecified | 1 |
| E11.9 | Type 2 diabetes mellitus without complications | 1 |
| E66.9 | Obesity, unspecified | 1 |
| E78.5 | Hyperlipidemia, unspecified | 1 |
| F32.A | Depression, unspecified | 1 |
| F41.1 | Generalized anxiety disorder | 1 |
| I10 | Essential (primary) hypertension | 1 |
| I48.91 | Unspecified atrial fibrillation | 1 |
| J02.9 | Acute pharyngitis, unspecified | 0 |
| J06.9 | Acute upper respiratory infection, unspecified | 0 |
| J45.909 | Unspecified asthma, uncomplicated | 1 |
| K21.9 | Gastro-esophageal reflux disease without esophagitis | 1 |
| M54.50 | Low back pain, unspecified | 0 |
| N39.0 | Urinary tract infection, site not specified | 0 |
| R53.83 | Other fatigue | 0 |

… (2 more rows in the original file)

**Table: appointment\_dx** (838 rows)

| appt\_id | dx\_code | dx\_rank |
|---|---|---|
| 50213 | Z00.00 | 1 |
| 50213 | I10 | 2 |
| 50213 | Z23 | 3 |
| 50217 | Z00.00 | 1 |
| 50217 | Z23 | 2 |
| 50218 | I10 | 1 |
| 50219 | F41.1 | 1 |
| 50222 | K21.9 | 1 |
| 50225 | E66.9 | 1 |
| 50227 | F41.1 | 1 |
| 50227 | E66.9 | 2 |
| 50232 | M54.50 | 1 |
| 50232 | I10 | 2 |
| 50235 | E11.9 | 1 |
| 50237 | F41.1 | 1 |

… (823 more rows in the original file)

**Table: lab\_test** (14 rows)

| test\_code | test\_name | unit | ref\_low | ref\_high |
|---|---|---|---|---|
| A1C | Hemoglobin A1c | % | 4 | 5.6 |
| ALT | Alanine aminotransferase | U/L | 7 | 55 |
| BNP | B-type natriuretic peptide | pg/mL |   | 100 |
| CRE | Creatinine, serum | mg/dL | 0.6 | 1.3 |
| FER | Ferritin | ng/mL | 20 | 250 |
| GLU | Glucose, fasting | mg/dL | 70 | 99 |
| HGB | Hemoglobin | g/dL | 12 | 17.5 |
| INR | Prothrombin time, INR | ratio | 0.8 | 1.2 |
| K | Potassium, serum | mmol/L | 3.5 | 5.1 |
| LDL | LDL cholesterol | mg/dL |   | 130 |
| PSA | Prostate-specific antigen | ng/mL |   | 4 |
| TSH | Thyroid-stimulating hormone | mIU/L | 0.4 | 4.5 |
| UA | Urinalysis, specific gravity | ratio | 1.005 | 1.03 |
| VITD | Vitamin D, 25-hydroxy | ng/mL | 30 | 100 |

**Table: lab\_order** (443 rows)

| order\_id | appt\_id | test\_code | priority | ordered\_date | result\_date | result\_value |
|---|---|---|---|---|---|---|
| 88102 | 50213 | LDL | R | 2026-01-02 | 2026-01-04 | 127 |
| 88103 | 50213 | GLU | R | 2026-01-02 | 2026-01-04 | 83 |
| 88105 | 50217 | LDL | R | 2026-01-06 | 2026-01-12 | 144 |
| 88106 | 50217 | GLU | R | 2026-01-06 | 2026-01-08 | 80 |
| 88107 | 50217 | HGB | R | 2026-01-06 | 2026-01-08 | 12.9 |
| 88108 | 50218 | K | R | 2026-01-06 |   |   |
| 88109 | 50218 | CRE | R | 2026-01-06 | 2026-01-07 | 1 |
| 88111 | 50238 | LDL | R | 2026-01-07 |   |   |
| 88113 | 50238 | ALT | R | 2026-01-07 | 2026-01-09 | 52 |
| 88114 | 50240 | LDL | R | 2026-01-08 | 2026-01-10 | 138 |
| 88115 | 50240 | GLU | R | 2026-01-08 | 2026-01-10 | 91 |
| 88116 | 50242 | K | S | 2026-01-08 | 2026-01-08 | 3.6 |
| 88117 | 50242 | CRE | R | 2026-01-08 | 2026-01-10 | 1.2 |
| 88118 | 50244 | A1C | R | 2026-01-08 | 2026-01-10 | 8.1 |
| 88120 | 50244 | GLU | R | 2026-01-08 |   |   |

… (428 more rows in the original file)

## clinic\_fall2026.sql

[Open the file](inputs/clinic_fall2026.sql) · SQL code, 119 KB

```
-- clinic_fall2026.sql
-- CSC 240 Database Systems, Fall 2026 teaching database
-- Synthetic data. Appointments 2026-01-02 through 2026-09-30, statuses as of 2026-07-31.
-- Rebuild:  sqlite3 clinic_fall2026.db < clinic_fall2026.sql

PRAGMA foreign_keys = OFF;
BEGIN TRANSACTION;

CREATE TABLE clinic (
    clinic_id     INTEGER PRIMARY KEY,
    clinic_name   TEXT    NOT NULL UNIQUE,
    city          TEXT    NOT NULL,
    opened_date   TEXT    NOT NULL,
    exam_rooms    INTEGER NOT NULL
);

CREATE TABLE provider (
    provider_id    INTEGER PRIMARY KEY,
    provider_code  TEXT    NOT NULL UNIQUE,
    credential     TEXT    NOT NULL CHECK (credential IN ('MD','DO','NP','PA')),
    specialty      TEXT    NOT NULL,
    home_clinic_id INTEGER NOT NULL REFERENCES clinic(clinic_id),
    hire_date      TEXT    NOT NULL,
    supervisor_id  INTEGER REFERENCES provider(provider_id)
);

CREATE TABLE patient (
    patient_id      INTEGER PRIMARY KEY,
    birth_date      TEXT    NOT NULL,
    sex             TEXT    NOT NULL CHECK (sex IN ('F','M')),
    zip             TEXT    NOT NULL,
    registered_date TEXT    NOT NULL,
    pcp_id          INTEGER REFERENCES provider(provider_id)
);

CREATE TABLE appointment (
    appt_id      INTEGER PRIMARY KEY,
    patient_id   INTEGER NOT NULL REFERENCES patient(patient_id),
    provider_id  INTEGER NOT NULL REFERENCES provider(provider_id),
    clinic_id    INTEGER NOT NULL REFERENCES clinic(clinic_id),
    appt_date    TEXT    NOT NULL,
    appt_time    TEXT    NOT NULL,
    visit_type   TEXT    NOT NULL CHECK (visit_type IN ('NEW','FOLLOWUP','ANNUAL','SICK','TELE')),
    status       TEXT    NOT NULL CHECK (status IN ('C','N','X','S')),
    minutes      INTEGER
);

CREATE TABLE diagnosis (
    dx_code      TEXT PRIMARY KEY,
    description  TEXT NOT NULL,
    is_chronic   INTEGER NOT NULL CHECK (is_chronic IN (0,1))
);

CREATE TABLE appointment_dx (
    appt_id   INTEGER NOT NULL REFERENCES appointment(appt_id),
    dx_code   TEXT    NOT NULL REFERENCES diagnosis(dx_code),
    dx_rank   INTEGER NOT NULL,
    PRIMARY KEY (appt_id, dx_code)
);

CREATE TABLE lab_test (
    test_code   TEXT PRIMARY KEY,
    test_name   TEXT NOT NULL,
    unit        TEXT NOT NULL,
    ref_low     REAL,
    ref_high    REAL
);

CREATE TABLE lab_order (
    order_id      INTEGER PRIMARY KEY,
    appt_id       INTEGER NOT NULL REFERENCES appointment(appt_id),
    test_code     TEXT    NOT NULL REFERENCES lab_test(test_code),
    priority      TEXT    NOT NULL CHECK (priority IN ('R','S')),
    ordered_date  TEXT    NOT NULL,
    result_date   TEXT,
    result_value  REAL
);

-- clinic: 7 rows
INSERT INTO clinic VALUES
  (1, 'Church Hill', 'Richmond', '2009-04-06', 10),
  (2, 'Manchester', 'Richmond', '2012-09-10', 8),
  (3, 'Short Pump', 'Henrico', '2014-06-02', 14),
  (4, 'Mechanicsville', 'Mechanicsville', '2016-01-11', 9),
  (5, 'Midlothian', 'Midlothian', '2017-08-21', 12),
  (6, 'Chester', 'Chester', '2021-03-15', 6),
  (7, 'Ashland', 'Ashland', '2026-09-14', 6);

-- provider: 24 rows
INSERT INTO provider VALUES
  (1, 'FM-01', 'MD', 'Family Medicine', 1, '2010-02-15', NULL),
  (2, 'IM-01', 'MD', 'Internal Medicine', 3, '2014-06-02', NULL),
  (3, 'FM-02', 'DO', 'Family Medicine', 5, '2017-08-21', NULL),
  (4, 'FM-03', 'NP', 'Family Medicine', 1, '2015-10-05', 1),
  (5, 'FM-04', 'MD', 'Family Medicine', 2, '2012-09-10', NULL),
  (6, 'FM-05', 'PA', 'Family Medicine', 2, '2018-03-19', 5),
  (7, 'CA-01', 'MD', 'Cardiology', 3, '2015-01-12', NULL),
  (8, 'IM-02', 'NP', 'Internal Medicine', 3, '2019-07-08', 2),
  (9, 'IM-03', 'MD', 'Internal Medicine', 4, '2016-01-11', NULL),
  (10, 'FM-06', 'NP', 'Family Medicine', 4, '2020-11-02', 9),
  (11, 'FM-07', 'PA', 'Family Medicine', 5, '2018-05-14', 3),
  (12, 'EN-01', 'MD', 'Endocrinology', 3, '2019-09-03', NULL),
  (13, 'EN-02', 'NP', 'Endocrinology', 5, '2021-06-21', 12),
  (14, 'FM-08', 'DO', 'Family Medicine', 6, '2021-03-15', NULL),
  (15, 'FM-09', 'NP', 'Family Medicine', 6, '2016-08-22', 14),
  (16, 'IM-04', 'MD', 'Internal Medicine', 1, '2022-07-11', NULL),
  (17, 'IM-05', 'PA', 'Internal Medicine', 1, '2020-02-03', 16),
  (18, 'CA-02', 'NP', 'Cardiology', 4, '2022-10-17', 7),
  (19, 'FM-10', 'PA', 'Family Medicine', 3, '2023-04-24', 2),
  (20, 'FM-11', 'MD', 'Family Medicine', 5, '2023-08-14', NULL),
  (21, 'FM-12', 'NP', 'Family Medicine', 2, '2024-06-10', 5),
  (22, 'FM-13', 'NP', 'Family Medicine', 6, '2025-01-27', 14),
  (23, 'FM-14', 'PA', 'Family Medicine', 7, '2026-07-20', 20),
  (24, 'FM-15', 'MD', 'Family Medicine', 7, '2026-08-03', NULL);

-- patient: 190 rows
INSERT INTO patient VALUES
  (1001, '1977-06-13', 'F', '23238', '2025-12-04', 2),
  (1002, '1959-07-18', 'F', '23234', '2016-09-09', 5),
  (1003, '1963-02-05', 'F', '23059', '2016-08-26', 2),
  (1004, '1964-06-26', 'F', '23114', '2018-05-21', 3),
  (1005, '2006-06-15', 'M', '23223', '2015-05-01', 1),
  (1006, '1965-05-10', 'M', '23224', '2023-11-16', 6),
  (1007, '1982-10-20', 'M', '23113', '2023-07-14', NULL),
  (1008, '1986-04-18', 'F', '23219', '2015-03-20', 1),
  (1009, '1953-09-02', 'F', '23113', '2023-07-05', 3),
  (1010, '1948-08-26', 'M', '23113', '2019-10-22', 3),
  (1011, '1965-05-04', 'F', '23224', '2015-02-03', 5),
  (1012, '1985-11-05', 'F', '23238', '2017-04-20', 2),
  (1013, '1986-04-19', 'F', '23114', '2025-08-15', 11),
  (1014, '1953-05-28', 'F', '23231', '2022-04-07', 1),
  (1015, '1996-05-20', 'F', '23060', '2016-09-22', 2),
  (1016, '1957-09-26', 'F', '23114', '2018-11-01', 3),
  (1017, '1977-07-05', 'M', '23238', '2025-08-15', 19),
  (1018, '1992-05-07', 'F', '23233', '2018-04-18', 2),
  (1019, '1944-05-16', 'F', '23112', '2019-01-03', 3),
  (1020, '1966-05-05', 'M', '23219', '2022-04-27', 17),
  (1021, '1969-03-15', 'F', '23836', '2024-08-23', 15),
  (1022, '1955-05-25', 'M', '23116', '2020-04-14', 9),
  (1023, '1968-10-04', 'F', '23114', '2024-04-12', 11),
  (1024, '1998-05-25', 'F', '23234', '2017-01-27', 5),
  (1025, '1985-08-03', 'F', '23114', '2020-06-10', 11),
  (1026, '1939-05-04', 'F', '23111', '2019-09-02', 9),
  (1027, '2007-07-23', 'F', '23224', '2020-01-28', 6),
  (1028, '1958-07-05', 'M', '23114', '2019-12-24', NULL),
  (1029, '1977-08-02', 'M', '23234', '2025-12-11', 21),
  (1030, '1958-11-05', 'F', '23219', '2015-01-22', 1),
  (1031, '1950-07-27', 'M', '23233', '2015-04-21', 2),
  (1032, '2005-10-17', 'F', '23219', '2024-11-28', 17),
  (1033, '1988-04-21', 'M', '23112', '2023-05-10', 11),
  (1034, '1976-09-28', 'M', '23238', '2017-02-10', 2),
  (1035, '1984-03-28', 'F', '23231', '2016-09-06', 1),
  (1036, '1942-11-28', 'M', '23234', '2015-06-01', 5),
  (1037, '1982-08-18', 'M', '23238', '2015-11-19', 2),
  (1038, '1978-05-17', 'F', '23238', '2025-12-25', 8),
  (1039, '1989-04-23', 'M', '23111', '2017-10-23', 9),
  (1040, '1986-06-18', 'F', '23116', '2017-07-28', 9),
  (1041, '1971-08-02', 'M', '23225', '2018-04-04', 5),
  (1042, '1950-05-10', 'M', '23836', '2025-02-14', 14),
  (1043, '1963-12-16', 'M', '23238', '2023-09-06', 19),
  (1044, '1960-04-25', 'F', '23113', '2020-04-03', 3),
  (1045, '1983-04-09', 'F', '23831', '2024-10-07', 14),
  (1046, '1987-09-16', 'F', '23225', '2016-06-15', 5),
  (1047, '1973-07-26', 'F', '23112', '2024-08-08', 11),
  (1048, '1988-04-22', 'F', '23113', '2021-03-08', NULL),
  (1049, '1957-07-17', 'F', '23114', '2018-08-24', 3),
  (1050, '1986-07-12', 'M', '23238', '2015-12-04', 2);
INSERT INTO patient VALUES
  (1051, '2005-03-07', 'F', '23112', '2019-08-02', 3),
  (1052, '1975-12-10', 'F', '23225', '2016-11-18', 5),
  (1053, '1952-05-08', 'F', '23059', '2015-03-13', 2),
  (1054, '1974-03-14', 'F', '23233', '2018-01-26', NULL),
  (1055, '1988-06-06', 'M', '23113', '2022-08-15', 3),
  (1056, '1990-03-14', 'M', '23233', '2022-04-22', 2),
  (1057, '1986-01-28', 'M', '23111', '2020-12-08', 9),
  (1058, '1954-04-09', 'F', '23219', '2018-05-02', 4),
  (1059, '1983-05-28', 'F', '23231', '2020-05-15', 1),
  (1060, '1981-06-26', 'M', '23219', '2025-01-16', 16),
  (1061, '1973-03-18', 'M', '23112', '2025-10-22', 20),
  (1062, '1985-07-09', 'F', '23111', '2017-02-16', 9),
  (1063, '1962-03-27', 'F', '23224', '2021-09-03', 6),
  (1064, '1964-06-04', 'M', '23114', '2019-08-02', 11),
  (1065, '1986-01-26', 'F', '23233', '2024-06-20', NULL),
  (1066, '1971-12-09', 'M', '23219', '2020-04-23', 4),
  (1067, '1942-07-23', 'F', '23234', '2021-07-08', 6),
  (1068, '1966-05-14', 'M', '23113', '2021-11-23', 3),
  (1069, '2000-01-12', 'F', '23219', '2018-11-21', 1),
  (1070, '2006-05-06', 'M', '23219', '2025-08-06', 4),
  (1071, '1941-08-06', 'M', '23238', '2020-01-24', 8),
  (1072, '1970-05-22', 'F', '23831', '2024-10-22', 15),
  (1073, '1962-05-08', 'M', '23112', '2021-05-25', 3),
  (1074, '1951-07-03', 'F', '23059', '2023-07-21', 2),
  (1075, '1981-05-23', 'F', '23219', '2021-01-08', NULL),
  (1076, '1964-05-07', 'F', '23223', '2016-01-06', 1),
  (1077, '1987-09-01', 'F', '23112', '2020-04-28', 3),
  (1078, '1967-10-12', 'F', '23114', '2023-07-24', NULL),
  (1079, '1976-02-10', 'F', '23111', '2017-09-20', 9),
  (1080, '1970-06-28', 'F', '23231', '2022-10-19', 16),
  (1081, '1968-01-12', 'M', '23114', '2023-04-26', 3),
  (1082, '1958-05-14', 'M', '23116', '2025-10-09', 9),
  (1083, '1969-04-15', 'F', '23060', '2024-01-02', 19),
  (1084, '1971-01-27', 'F', '23225', '2025-05-12', 5),
  (1085, '2007-01-14', 'F', '23233', '2022-05-23', 2),
  (1086, '1968-01-04', 'F', '23059', '2019-10-03', 8),
  (1087, '1953-07-09', 'M', '23233', '2021-12-03', 2),
  (1088, '1966-06-13', 'F', '23224', '2018-07-10', NULL),
  (1089, '1963-04-02', 'F', '23114', '2025-02-07', NULL),
  (1090, '1974-10-09', 'M', '23234', '2023-12-27', NULL),
  (1091, '1978-01-23', 'M', '23234', '2016-04-01', 5),
  (1092, '1998-11-16', 'F', '23111', '2022-05-04', 10),
  (1093, '1950-05-10', 'F', '23060', '2022-05-05', 2),
  (1094, '1984-12-14', 'M', '23114', '2023-01-19', 3),
  (1095, '1965-04-20', 'M', '23223', '2022-03-28', 4),
  (1096, '1957-03-09', 'M', '23059', '2019-11-21', 2),
  (1097, '1989-01-09', 'F', '23225', '2015-07-20', 5),
  (1098, '1950-11-10', 'M', '23113', '2020-05-18', 3),
  (1099, '1972-05-20', 'F', '23223', '2017-12-13', NULL),
  (1100, '1991-07-13', 'M', '23116', '2017-12-13', 9);
INSERT INTO patient VALUES
  (1101, '1973-08-22', 'M', '23223', '2018-08-22', 1),
  (1102, '1988-09-02', 'M', '23219', '2025-07-24', 16),
  (1103, '1984-01-22', 'F', '23219', '2019-07-17', 1),
  (1104, '1960-04-10', 'F', '23224', '2019-11-01', 6),
  (1105, '1973-05-05', 'M', '23113', '2020-12-10', 3),
  (1106, '1949-03-06', 'M', '23060', '2025-05-02', 2),
  (1107, '1986-09-04', 'F', '23219', '2024-08-13', 16),
  (1108, '1949-11-07', 'F', '23116', '2017-10-24', 9),
  (1109, '1982-07-17', 'F', '23114', '2021-06-10', 3),
  (1110, '1959-02-22', 'F', '23234', '2024-02-27', 5),
  (1111, '1965-12-23', 'M', '23233', '2023-12-13', NULL),
  (1112, '1995-08-08', 'F', '23231', '2024-05-13', 1),
  (1113, '1973-05-09', 'M', '23831', '2022-11-25', NULL),
  (1114, '1981-09-03', 'F', '23114', '2023-09-11', 3),
  (1115, '2007-10-25', 'F', '23233', '2023-07-06', 8),
  (1116, '1965-07-19', 'F', '23112', '2021-04-26', 3),
  (1117, '1954-03-05', 'M', '23223', '2022-03-17', 4),
  (1118, '1966-12-06', 'F', '23224', '2018-09-07', 5),
  (1119, '1960-09-15', 'F', '23831', '2023-01-11', 15),
  (1120, '1953-06-18', 'M', '23060', '2015-09-24', 2),
  (1121, '1958-06-08', 'F', '23233', '2017-09-04', 2),
  (1122, '1986-04-02', 'M', '23233', '2016-06-23', 2),
  (1123, '1959-06-02', 'M', '23231', '2025-09-23', NULL),
  (1124, '1979-10-07', 'M', '23059', '2017-09-14', 2),
  (1125, '1976-11-01', 'F', '23233', '2019-12-24', 8),
  (1126, '1970-02-27', 'F', '23223', '2023-06-01', 4),
  (1127, '1976-06-04', 'M', '23111', '2024-02-26', 10),
  (1128, '1991-01-04', 'F', '23238', '2017-12-04', 2),
  (1129, '1965-08-04', 'F', '23238', '2017-05-02', 2),
  (1130, '2005-11-18', 'F', '23113', '2025-10-09', 20),
  (1131, '1992-03-26', 'F', '23238', '2019-10-23', 8),
  (1132, '1949-06-20', 'F', '23231', '2018-08-16', 1),
  (1133, '2007-03-05', 'F', '23111', '2023-04-06', 10),
  (1134, '1959-06-24', 'M', '23113', '2023-01-03', 3),
  (1135, '1976-07-26', 'F', '23219', '2020-08-14', 1),
  (1136, '1960-12-06', 'F', '23233', '2017-05-15', 2),
  (1137, '1994-10-12', 'M', '23238', '2022-06-09', NULL),
  (1138, '1956-10-28', 'F', '23111', '2020-01-16', 9),
  (1139, '1971-01-10', 'F', '23231', '2017-12-21', 1),
  (1140, '1968-10-17', 'F', '23112', '2023-12-21', 20),
  (1141, '1954-10-05', 'F', '23836', '2025-03-10', 14),
  (1142, '1959-12-07', 'F', '23831', '2025-04-24', 14),
  (1143, '1969-02-02', 'F', '23223', '2018-03-30', 4),
  (1144, '1935-07-27', 'F', '23113', '2025-01-20', 3),
  (1145, '1942-05-20', 'F', '23112', '2019-12-17', 3),
  (1146, '2007-03-16', 'M', '23113', '2020-08-07', 3),
  (1147, '1960-11-23', 'F', '23114', '2020-09-03', 3),
  (1148, '1983-11-05', 'F', '23238', '2018-09-10', 2),
  (1149, '1965-06-24', 'M', '23234', '2021-07-16', 5),
  (1150, '1958-08-01', 'M', '23112', '2025-05-13', 20);
INSERT INTO patient VALUES
  (1151, '1967-02-24', 'F', '23111', '2018-05-02', 9),
  (1152, '2000-08-27', 'F', '23113', '2019-03-22', 3),
  (1153, '1964-09-17', 'F', '23116', '2019-06-25', 9),
  (1154, '1960-04-13', 'F', '23223', '2019-09-13', 1),
  (1155, '1963-03-18', 'F', '23116', '2025-06-24', 9),
  (1156, '1967-04-13', 'M', '23113', '2018-04-20', 3),
  (1157, '1969-01-27', 'M', '23836', '2024-10-03', 15),
  (1158, '1964-11-06', 'F', '23116', '2023-09-21', 9),
  (1159, '1952-08-10', 'F', '23111', '2019-07-16', 9),
  (1160, '1981-09-19', 'F', '23219', '2016-06-17', 4),
  (1161, '1936-08-12', 'M', '23111', '2018-02-01', 9),
  (1162, '1935-05-07', 'F', '23111', '2017-11-10', 9),
  (1163, '1980-12-07', 'F', '23113', '2018-07-13', NULL),
  (1164, '1980-07-08', 'F', '23112', '2022-02-14', 11),
  (1165, '1954-12-19', 'M', '23060', '2021-02-17', 8),
  (1166, '1935-11-11', 'M', '23116', '2022-06-02', 9),
  (1167, '1959-02-08', 'F', '23111', '2025-09-22', 10),
  (1168, '1994-11-20', 'M', '23060', '2022-08-03', NULL),
  (1169, '1965-04-01', 'F', '23114', '2026-01-05', 11),
  (1170, '1968-08-07', 'F', '23225', '2026-01-14', 6),
  (1171, '1997-03-22', 'F', '23238', '2026-01-23', 19),
  (1172, '1970-12-19', 'M', '23060', '2026-01-30', 19),
  (1173, '1937-10-13', 'M', '23219', '2026-02-10', 1),
  (1174, '1967-08-12', 'M', '23231', '2026-02-19', 1),
  (1175, '1981-03-19', 'F', '23223', '2026-02-26', 17),
  (1176, '1956-03-18', 'F', '23113', '2026-03-09', 20),
  (1177, '1958-09-21', 'F', '23224', '2026-03-18', 6),
  (1178, '1961-04-25', 'F', '23060', '2026-03-27', 2),
  (1179, '1961-04-07', 'M', '23114', '2026-04-03', 3),
  (1180, '1958-12-04', 'M', '23831', '2026-04-14', 15),
  (1181, '1955-09-05', 'F', '23231', '2026-04-23', 1),
  (1182, '1975-05-25', 'F', '23116', '2026-04-30', 9),
  (1183, '1975-01-08', 'M', '23223', '2026-05-11', NULL),
  (1184, '1958-12-03', 'F', '23223', '2026-05-20', 16),
  (1185, '2005-05-07', 'F', '23116', '2026-05-29', 10),
  (1186, '1977-10-24', 'M', '23219', '2026-06-05', 4),
  (1187, '1955-07-13', 'M', '23223', '2026-06-16', 17),
  (1188, '1994-01-15', 'F', '23238', '2026-06-25', 8),
  (1189, '1979-06-02', 'F', '23224', '2026-07-02', 6),
  (1190, '1977-07-16', 'F', '23231', '2026-07-13', NULL);

-- appointment: 845 rows
INSERT INTO appointment VALUES
  (50213, 1075, 4, 1, '2026-01-02', '11:20', 'ANNUAL', 'C', 43),
  (50214, 1156, 3, 5, '2026-01-05', '09:40', 'ANNUAL', 'N', NULL),
  (50215, 1150, 20, 5, '2026-01-05', '10:00', 'FOLLOWUP', 'X', NULL),
  (50217, 1047, 11, 5, '2026-01-06', '08:40', 'ANNUAL', 'C', 35),
  (50218, 1099, 16, 1, '2026-01-06', '10:20', 'FOLLOWUP', 'C', 22),
  (50219, 1026, 9, 4, '2026-01-06', '14:40', 'FOLLOWUP', 'C', 20),
  (50222, 1154, 1, 1, '2026-01-06', '15:40', 'FOLLOWUP', 'C', 24),
  (50225, 1169, 11, 5, '2026-01-06', '16:20', 'NEW', 'C', 28),
  (50227, 1069, 1, 1, '2026-01-06', '16:40', 'TELE', 'C', 8),
  (50230, 1161, 9, 1, '2026-01-07', '10:20', 'FOLLOWUP', 'X', NULL),
  (50232, 1169, 3, 5, '2026-01-07', '11:40', 'SICK', 'C', 18),
  (50235, 1090, 5, 2, '2026-01-07', '11:40', 'FOLLOWUP', 'C', 25),
  (50237, 1096, 19, 3, '2026-01-07', '14:00', 'TELE', 'C', 10),
  (50238, 1141, 14, 6, '2026-01-07', '14:40', 'FOLLOWUP', 'C', 32),
  (50239, 1032, 16, 1, '2026-01-07', '16:20', 'TELE', 'C', 14),
  (50240, 1035, 16, 1, '2026-01-08', '08:00', 'ANNUAL', 'C', 29),
  (50241, 1151, 9, 4, '2026-01-08', '11:20', 'FOLLOWUP', 'N', NULL),
  (50242, 1007, 20, 5, '2026-01-08', '11:40', 'FOLLOWUP', 'C', 14),
  (50244, 1002, 5, 2, '2026-01-08', '13:20', 'FOLLOWUP', 'C', 22),
  (50246, 1136, 2, 3, '2026-01-08', '13:40', 'TELE', 'C', 13),
  (50249, 1164, 11, 5, '2026-01-08', '16:20', 'ANNUAL', 'C', 28),
  (50250, 1082, 10, 4, '2026-01-09', '08:00', 'TELE', 'X', NULL),
  (50251, 1068, 3, 5, '2026-01-09', '08:40', 'FOLLOWUP', 'N', NULL),
  (50253, 1099, 18, 4, '2026-01-09', '09:20', 'TELE', 'N', NULL),
  (50254, 1032, 17, 1, '2026-01-09', '10:20', 'FOLLOWUP', 'C', 18),
  (50256, 1157, 15, 6, '2026-01-09', '10:40', 'FOLLOWUP', 'C', 18),
  (50257, 1048, 3, 5, '2026-01-09', '14:00', 'FOLLOWUP', 'C', 25),
  (50260, 1102, 16, 1, '2026-01-12', '09:00', 'ANNUAL', 'C', 43),
  (50263, 1165, 8, 3, '2026-01-12', '09:40', 'FOLLOWUP', 'C', 20),
  (50266, 1096, 2, 3, '2026-01-12', '11:00', 'FOLLOWUP', 'C', 37),
  (50268, 1112, 1, 1, '2026-01-12', '11:40', 'FOLLOWUP', 'N', NULL),
  (50271, 1007, 20, 5, '2026-01-13', '09:40', 'FOLLOWUP', 'C', 22),
  (50272, 1169, 11, 5, '2026-01-13', '16:00', 'TELE', 'C', 19),
  (50273, 1025, 20, 5, '2026-01-14', '11:40', 'ANNUAL', 'C', 37),
  (50276, 1050, 2, 3, '2026-01-14', '13:00', 'FOLLOWUP', 'C', 32),
  (50277, 1039, 10, 4, '2026-01-14', '16:20', 'FOLLOWUP', 'X', NULL),
  (50278, 1045, 14, 6, '2026-01-15', '08:20', 'SICK', 'X', NULL),
  (50279, 1010, 3, 5, '2026-01-15', '09:20', 'FOLLOWUP', 'C', 22),
  (50280, 1160, 4, 1, '2026-01-15', '13:40', 'TELE', 'C', 15),
  (50281, 1086, 8, 3, '2026-01-15', '13:40', 'FOLLOWUP', 'C', 22),
  (50282, 1014, 1, 1, '2026-01-15', '14:00', 'SICK', 'C', 12),
  (50284, 1093, 2, 3, '2026-01-15', '14:20', 'FOLLOWUP', 'C', 21),
  (50287, 1122, 2, 3, '2026-01-15', '16:00', 'FOLLOWUP', 'C', 15),
  (50288, 1141, 15, 6, '2026-01-16', '08:20', 'FOLLOWUP', 'C', 24),
  (50289, 1050, 2, 3, '2026-01-16', '10:00', 'FOLLOWUP', 'C', 15),
  (50290, 1025, 11, 5, '2026-01-16', '11:20', 'FOLLOWUP', 'C', 17),
  (50291, 1145, 7, 5, '2026-01-16', '13:00', 'TELE', 'C', 16),
  (50294, 1111, 2, 3, '2026-01-20', '10:20', 'FOLLOWUP', 'C', 18),
  (50297, 1141, 14, 6, '2026-01-20', '11:00', 'SICK', 'C', 16),
  (50298, 1002, 5, 2, '2026-01-20', '15:00', 'FOLLOWUP', 'C', 16);
INSERT INTO appointment VALUES
  (50299, 1019, 3, 5, '2026-01-21', '09:00', 'FOLLOWUP', 'N', NULL),
  (50302, 1154, 1, 1, '2026-01-21', '10:20', 'TELE', 'C', 16),
  (50304, 1024, 5, 2, '2026-01-21', '11:40', 'TELE', 'X', NULL),
  (50306, 1030, 7, 3, '2026-01-21', '14:00', 'FOLLOWUP', 'C', 19),
  (50308, 1141, 14, 6, '2026-01-21', '16:00', 'FOLLOWUP', 'X', NULL),
  (50309, 1056, 2, 3, '2026-01-22', '11:40', 'FOLLOWUP', 'N', NULL),
  (50311, 1034, 2, 3, '2026-01-23', '08:40', 'FOLLOWUP', 'C', 23),
  (50313, 1162, 10, 4, '2026-01-23', '14:20', 'FOLLOWUP', 'X', NULL),
  (50314, 1116, 3, 5, '2026-01-23', '15:00', 'FOLLOWUP', 'C', 19),
  (50316, 1016, 3, 5, '2026-01-23', '15:40', 'TELE', 'C', 15),
  (50317, 1018, 2, 3, '2026-01-26', '09:00', 'TELE', 'C', 12),
  (50320, 1056, 2, 3, '2026-01-26', '09:20', 'FOLLOWUP', 'C', 18),
  (50321, 1095, 4, 1, '2026-01-26', '10:00', 'FOLLOWUP', 'C', 30),
  (50322, 1030, 1, 1, '2026-01-26', '10:40', 'SICK', 'C', 23),
  (50323, 1154, 17, 1, '2026-01-26', '11:40', 'ANNUAL', 'N', NULL),
  (50324, 1038, 8, 3, '2026-01-26', '13:20', 'SICK', 'C', 21),
  (50327, 1064, 11, 5, '2026-01-26', '13:40', 'FOLLOWUP', 'C', 23),
  (50330, 1091, 5, 2, '2026-01-26', '15:00', 'FOLLOWUP', 'C', 29),
  (50331, 1129, 7, 3, '2026-01-27', '09:00', 'FOLLOWUP', 'N', NULL),

… (the rest is in the original file)
```
