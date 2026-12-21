# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## course-website-guide.pdf

[Open the file](inputs/course-website-guide.pdf) · PDF, 100 KB

```
--- page 1 of 2 ---
Web Services, webservices@redforktech.edu, 918-555-0143
Page 1
Course website publishing guide
Web Services, Carmen Jacobs. Version 4, August 2025. For sites on courses.redforktech.edu, which
now hosts about 140 courses for our five campuses.
Files and folders
• Put the whole site in one folder named for the course and term, such as it2210-fa25. Zip that
folder under the same name.
• The home page is index.html, at the top of the folder.
• Use lower-case file names with hyphens and no spaces.
• Link between your own pages with relative links, so the site works from a laptop and from the
server.
• Keep the unzipped site under 25 MB.
What the server allows
• Plain HTML, CSS and JavaScript files. There is no PHP or database on this server.
• Everything the page loads has to be in your folder. Fonts, scripts and style sheets from other sites
are blocked.
• Styles and scripts go in their own files. The server also blocks styles and scripts written inside a
page.
• Link to videos on media.redforktech.edu. Do not embed or copy them. Give the transcript link next
to each one.
On every page
• A page title in this pattern: Week 2 | IT 1120 | Red Fork Technology Center.
• The logo, on white or sand, linked to the course home page. The course number and name go next
to it or just below.
• The same menu in the same order, showing which page the reader is on.
• A "Skip to main content" link as the first thing the Tab key reaches.
• The footer text below, then "Page updated" and the date.
Red Fork Technology Center does not discriminate on the basis of race, color, national origin, sex,
disability or age in its programs and activities. Need this page in another format? Contact Arthur
Ryan, Disability Services, aryan@redforktech.edu, 918-555-0144.
Accessibility
We publish to WCAG 2.1 AA. In practice, that mostly comes down to this:
• One main heading on each page, with the headings below it in order.
• Everything works with the keyboard alone, and you can see where the focus is.
• Text contrast of at least 4.5 to 1. Color is never the only signal.
• Tables have marked header cells. Images have alt text.
• Link text says where the link goes. No "click here".

--- page 2 of 2 ---
Web Services, webservices@redforktech.edu, 918-555-0143
Page 2
• Pages fit a screen 320 pixels wide without sideways scrolling. Wide tables and code samples may
scroll inside their own box.
• Code is text, never a screenshot.
Colors and type
Name
Hex
Use
River navy
#14344B
Headings, menu bar, body text on light backgrounds
Fork copper
#A8481F
Links and buttons, on white or sand
Sand
#F6F1E7
Panels and bands
Wheat
#D9A441
Accents, and text on navy. Not for text on white.
Use fonts already on the reader's device. A system sans-serif for text and a system monospace for code
is fine.
Privacy
Course sites are open to anyone. Do not post student names, grades, class lists or answers to graded
work.
Sending it in
Send the zip to Web Services by the end of the working day before it needs to be live. We unzip it,
check it and publish it. Updates during the term work the same way: send a whole new zip, not single
pages.
```

## hangar.sql

[Open the file](inputs/hangar.sql) · SQL code, 7 KB

```
-- hangar.sql
-- Practice database for IT 1120, SQL and Relational Databases
-- Red Fork Technology Center, IT Programs
-- Mohawk Field Aero Services is a made-up repair shop. So are its customers, tail numbers and prices.
-- Load it in DB Browser for SQLite: File > Import > Database from SQL file...

BEGIN TRANSACTION;

DROP TABLE IF EXISTS wo_parts;
DROP TABLE IF EXISTS work_orders;
DROP TABLE IF EXISTS parts;
DROP TABLE IF EXISTS aircraft;
DROP TABLE IF EXISTS technicians;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
  customer_id  INTEGER PRIMARY KEY,
  name         TEXT NOT NULL,
  city         TEXT NOT NULL,
  state        TEXT NOT NULL,
  phone        TEXT
);

CREATE TABLE technicians (
  tech_id      INTEGER PRIMARY KEY,
  name         TEXT NOT NULL,
  cert         TEXT,              -- A&P, IA, Avionics, or NULL for apprentices
  hire_date    TEXT NOT NULL,     -- YYYY-MM-DD
  hourly_rate  REAL NOT NULL
);

CREATE TABLE aircraft (
  tail_no      TEXT PRIMARY KEY,
  customer_id  INTEGER NOT NULL REFERENCES customers(customer_id),
  make         TEXT NOT NULL,
  model        TEXT NOT NULL,
  year_built   INTEGER,
  total_hours  REAL
);

CREATE TABLE work_orders (
  wo_id        INTEGER PRIMARY KEY,
  tail_no      TEXT NOT NULL REFERENCES aircraft(tail_no),
  tech_id      INTEGER REFERENCES technicians(tech_id),   -- NULL until assigned
  opened       TEXT NOT NULL,
  closed       TEXT,                                      -- NULL while still in the shop
  description  TEXT NOT NULL,
  labor_hours  REAL
);

CREATE TABLE parts (
  part_no        TEXT PRIMARY KEY,
  description    TEXT NOT NULL,
  unit_cost      REAL NOT NULL,
  qty_on_hand    INTEGER NOT NULL,
  reorder_point  INTEGER NOT NULL
);

CREATE TABLE wo_parts (
  wo_id    INTEGER NOT NULL REFERENCES work_orders(wo_id),
  part_no  TEXT NOT NULL REFERENCES parts(part_no),
  qty      INTEGER NOT NULL CHECK (qty > 0),
  PRIMARY KEY (wo_id, part_no)
);

INSERT INTO customers VALUES
  (1, 'Osage Air Charter', 'Tulsa', 'OK', '918-555-0161'),
  (2, 'Verdigris Crop Care', 'Claremore', 'OK', '918-555-0162'),
  (3, 'Green Country Flight School', 'Jenks', 'OK', '918-555-0163'),
  (4, 'Delaney Ranch LLC', 'Pawhuska', 'OK', NULL),
  (5, 'Ozark Medflight', 'Fayetteville', 'AR', '479-555-0164'),
  (6, 'Prairie Survey Group', 'Wichita', 'KS', '316-555-0165'),
  (7, 'Turnpike Skydiving', 'Cushing', 'OK', '918-555-0166'),
  (8, 'Kaw Lake Flying Club', 'Ponca City', 'OK', '580-555-0167');

INSERT INTO technicians VALUES
  (1, 'Rosa', 'IA', '2009-04-13', 46.5),
  (2, 'Walt', 'A&P', '2014-08-04', 41.0),
  (3, 'Priya', 'Avionics', '2018-01-22', 43.25),
  (4, 'Otis', 'A&P', '2019-06-10', 37.5),
  (5, 'June', 'A&P', '2022-03-07', 34.0),
  (6, 'Hank', NULL, '2025-05-19', 22.0),
  (7, 'Dee', 'IA', '2025-12-15', 45.0);

INSERT INTO aircraft VALUES
  ('N118RF', 1, 'Beechcraft', 'King Air 350', 2008, 6240.5),
  ('N226RF', 1, 'Pilatus', 'PC-12', 2014, 4105.2),
  ('N301RF', 2, 'Air Tractor', 'AT-502B', 2011, 5120.0),
  ('N302RF', 2, 'Air Tractor', 'AT-502B', 2016, 3377.8),
  ('N410RF', 3, 'Cessna', '172S', 2004, 11890.3),
  ('N411RF', 3, 'Cessna', '172S', 2006, 10412.6),
  ('N412RF', 3, 'Piper', 'PA-28-181', 1998, 9975.1),
  ('N413RF', 3, 'Piper', 'PA-44-180', 1980, 8460.0),
  ('N507RF', 4, 'Cessna', '182T', 2007, 1288.4),
  ('N615RF', 5, 'Beechcraft', 'King Air 350', 2012, 7033.9),
  ('N722RF', 6, 'Cessna', 'T206H', 2001, 6650.7),
  ('N809RF', 7, 'Cessna', '208B', 1996, 14205.5);

INSERT INTO work_orders VALUES
  (1001, 'N410RF', 2, '2025-09-02', '2025-09-03', '100-hour inspection', 9.5),
  (1002, 'N301RF', 4, '2025-09-04', '2025-09-09', 'Replace left brake assembly', 6.0),
  (1003, 'N118RF', 1, '2025-09-08', '2025-09-19', 'Phase 2 inspection', 42.0),
  (1004, 'N411RF', 5, '2025-09-10', '2025-09-10', 'Oil and filter change', 1.5),
  (1005, 'N722RF', 3, '2025-09-15', '2025-09-18', 'Transponder fault, squawk 7', 5.5),
  (1006, 'N809RF', 2, '2025-09-22', '2025-09-24', 'Replace main tires', 4.0),
  (1007, 'N412RF', 5, '2025-09-25', '2025-09-29', '100-hour inspection', 10.0),
  (1008, 'N615RF', 1, '2025-10-01', '2025-10-10', 'Phase 1 inspection', 38.5),
  (1009, 'N226RF', 3, '2025-10-03', '2025-10-07', 'Autopilot drops off in climb', 8.0),
  (1010, 'N410RF', 2, '2025-10-06', '2025-10-07', '100-hour inspection', 9.0),
  (1011, 'N302RF', 4, '2025-10-09', '2025-10-15', 'End of season inspection', 16.0),
  (1012, 'N301RF', 4, '2025-10-13', '2025-10-20', 'End of season inspection', 18.5),
  (1013, 'N413RF', 5, '2025-10-16', '2025-10-17', 'Replace landing light', 1.0),
  (1014, 'N507RF', 2, '2025-10-21', '2025-10-31', 'Annual inspection', 21.0),
  (1015, 'N411RF', 5, '2025-10-27', '2025-10-28', '100-hour inspection', 9.5),
  (1016, 'N809RF', 4, '2025-11-03', '2025-11-06', 'Jump door roller binding', 3.5),
  (1017, 'N118RF', 3, '2025-11-05', '2025-11-12', 'Replace weather radar display', 12.0),
  (1018, 'N412RF', 5, '2025-11-10', '2025-11-10', 'Oil and filter change', 1.5),
  (1019, 'N410RF', 2, '2025-11-12', '2025-11-13', '100-hour inspection', 8.5),
  (1020, 'N722RF', 1, '2025-11-17', '2025-12-05', 'Annual inspection', 26.0),
  (1021, 'N615RF', 4, '2025-11-20', '2025-11-21', 'Replace main tires', 4.5),
  (1022, 'N413RF', 1, '2025-12-01', '2025-12-12', 'Annual inspection', 29.5),
  (1023, 'N226RF', 2, '2025-12-04', '2025-12-05', 'Oil and filter change', 2.0),
  (1024, 'N809RF', 5, '2025-12-08', NULL, 'Fuel smell in cabin, squawk 2', 7.0),
  (1025, 'N411RF', 2, '2025-12-10', NULL, 'Replace left brake assembly', 2.5),
  (1026, 'N302RF', 3, '2025-12-11', NULL, 'GPS will not hold a fix', 3.0),
  (1027, 'N118RF', NULL, '2025-12-17', NULL, 'Phase 3 inspection', NULL),
  (1028, 'N410RF', NULL, '2025-12-18', NULL, 'Nose strut leaking', NULL);

INSERT INTO parts VALUES
  ('OF-110', 'Oil filter, spin-on', 38.5, 22, 10),
  ('OIL-15W50', 'Engine oil, 15W-50, quart', 11.25, 96, 48),
  ('BRK-320L', 'Brake assembly, left', 685.0, 1, 2),
  ('BRK-LIN8', 'Brake lining set', 74.0, 6, 6),
  ('TIR-600', 'Tire, 6.00-6', 189.0, 8, 4),
  ('TIR-850', 'Tire, 8.50-10', 412.0, 3, 4),
  ('TUB-600', 'Tube, 6.00-6', 96.5, 7, 4),
  ('LMP-LED4', 'Landing light, LED', 248.0, 2, 2),
  ('SPK-38', 'Spark plug, fine wire', 92.0, 40, 24),
  ('STR-OR2', 'Strut O-ring kit', 17.75, 9, 5),
  ('FUL-GSK', 'Fuel selector gasket', 8.4, 3, 6),
  ('RLR-J12', 'Door roller, jump kit', 56.0, 0, 2),
  ('AVN-GPSA', 'GPS antenna', 575.0, 1, 1),
  ('RAD-DSP7', 'Radar display, 7 in', 6890.0, 0, 0),
  ('FLT-AIR3', 'Induction air filter', 64.0, 11, 6);

INSERT INTO wo_parts VALUES
  (1001, 'OF-110', 1),
  (1001, 'OIL-15W50', 8),
  (1001, 'FLT-AIR3', 1),
  (1002, 'BRK-320L', 1),
  (1002, 'BRK-LIN8', 1),
  (1003, 'FLT-AIR3', 2),
  (1004, 'OF-110', 1),
  (1004, 'OIL-15W50', 8),
  (1006, 'TIR-850', 2),
  (1007, 'OF-110', 1),
  (1007, 'OIL-15W50', 8),
  (1007, 'SPK-38', 8),
  (1010, 'OF-110', 1),
  (1010, 'OIL-15W50', 8),
  (1011, 'BRK-LIN8', 2),
  (1012, 'BRK-LIN8', 2),
  (1012, 'FUL-GSK', 1),
  (1013, 'LMP-LED4', 1),
  (1014, 'OF-110', 1),
  (1014, 'OIL-15W50', 9),
  (1014, 'TIR-600', 2),
  (1014, 'TUB-600', 2),
  (1015, 'OF-110', 1),
  (1015, 'OIL-15W50', 8),
  (1016, 'RLR-J12', 4),
  (1017, 'RAD-DSP7', 1),
  (1018, 'OF-110', 1),
  (1018, 'OIL-15W50', 8),
  (1019, 'OF-110', 1),
  (1019, 'OIL-15W50', 8),
  (1019, 'FLT-AIR3', 1),
  (1020, 'OF-110', 1),
  (1020, 'OIL-15W50', 11),
  (1020, 'SPK-38', 12),
  (1021, 'TIR-850', 4),
  (1022, 'OF-110', 2),
  (1022, 'OIL-15W50', 16),
  (1022, 'STR-OR2', 1),
  (1023, 'OIL-15W50', 6),
  (1024, 'FUL-GSK', 2),
  (1025, 'BRK-320L', 1);

COMMIT;
```

## it1120-course-outline.docx

[Open the file](inputs/it1120-course-outline.docx) · Word document, 81 KB

(picture)

IT 1120: SQL and Relational Databases

Course outline, Section 801 (online). Approved January 9, 2026, Tiffany Stephens, Coordinator, IT Programs.

| **Item**         | **Details**                                                                                                |
|------------------|------------------------------------------------------------------------------------------------------------|
| Dates            | Monday, January 26 to Sunday, March 8, 2026                                                                |
| Length           | 6 weeks, 45 clock hours. Plan on about 7.5 hours a week.                                                   |
| Meetings         | None. Work at any time within each week. Two live office hours a week are optional.                        |
| Enrollment limit | 28                                                                                                         |
| Tuition          | \$295. No textbook to buy.                                                                                 |
| Before you start | You can install a program, find a file you saved, and use a spreadsheet. No programming experience needed. |
| Credential       | Certificate of completion with 70 points or more                                                           |

#### Description

Nearly every business keeps its records in a relational database, and SQL is how you ask those records a question. In six weeks you will go from your first query to designing and building a database of your own. All practice uses the records of a made-up aircraft repair shop.

#### By the end you will be able to

- Explain how tables, primary keys and foreign keys fit together.

- Write queries that filter, sort and calculate.

- Summarize data with aggregate functions and groups.

- Combine tables with inner and left joins, and check that the result is right.

- Add, change and delete data without losing any by accident.

- Design and build a small database with sensible tables and constraints.

#### Your instructor

Samir Hudson, Instructor, IT Programs. Samir spent eleven years as a database administrator for a Tulsa pipeline company before he started teaching at Red Fork in 2021. He keeps bees, and yes, there is a database for the hives.

- Email: shudson@redforktech.edu. Expect a reply within one working day.

- Phone: 918-555-0147

- Office hours online: Mondays 6:00 to 7:00 pm and Thursdays 12:00 to 1:00 pm, at https://meet.redforktech.edu/shudson. The schedule shows one change, in week 4.

#### What you need

- A Windows, Mac or Linux computer for the labs. You can read and watch on a phone or tablet, but the database program will not run on one.

- DB Browser for SQLite, free from https://sqlitebrowser.org/dl/

- The practice database, hangar.sql, from the course website

- A Canvas login for quizzes, uploads and grades: https://canvas.redforktech.edu/courses/20418

No computer at home? The open labs at the Southwest Boulevard campus have DB Browser installed. Hours are Monday to Thursday 8:00 am to 9:00 pm and Friday 8:00 am to 4:00 pm. The campus is closed on Monday, February 16.

#### How your grade adds up

| **Work**           | **How many** | **Points each** | **Total** |
|--------------------|--------------|-----------------|-----------|
| Introduce yourself | 1            | 5               | 5         |
| Quizzes            | 5            | 5               | 25        |
| Labs               | 5            | 10              | 50        |
| Project plan       | 1            | 5               | 5         |
| Final project      | 1            | 15              | 15        |
| Total              |              |                 | 100       |

You need 70 points to pass. Quizzes have ten questions, and you get two tries at each. The better one counts.

#### Policies

##### Late work

Your introduction, the labs and the project plan lose 1 point for each day late, up to three days. After that they are not accepted. Quizzes close at the deadline. The final project cannot be late, because certificates are issued on Friday, March 13. If life happens, write to Samir before the due date and not after.

##### Your own work

Talk to each other about the labs as much as you like, then write your own queries. You may use an AI assistant to explain an error or an idea. Do not turn in queries it wrote for you. If you used one, say how in a comment at the top of your file. Samir may ask you to walk him through any query you turn in.

##### Refunds and withdrawal

Withdraw by Friday, January 23 for a full refund. The last day to withdraw without a grade is Friday, February 13. Call Student Services at 918-555-0141.

##### Accommodations

Arthur Ryan in Disability Services arranges extra time, captioning and other support. Reach him at aryan@redforktech.edu or 918-555-0144. Earlier is better, but any time is fine.

##### Tech help

For trouble with Canvas, passwords or the website, contact the Help Desk: helpdesk@redforktech.edu, 918-555-0142, Monday to Friday 7:30 am to 8:00 pm. For trouble with a query, ask Samir.

#### Good places to look things up

- SQLite SELECT reference: https://www.sqlite.org/lang_select.html

- SQLite date and time functions: https://www.sqlite.org/lang_datefunc.html

- SQLite foreign keys: https://www.sqlite.org/foreignkeys.html

## it1120-labs-and-project.docx

[Open the file](inputs/it1120-labs-and-project.docx) · Word document, 40 KB

Approved for the online section, January 8, 2026. Due dates are in the schedule workbook.

##### How every lab works

- Write your queries in one .sql file, in task order, with a comment such as -- Task 1 above each one.

- Run the whole file from top to bottom before you turn it in.

- Name it with the lab number and your last name, for example lab1_lastname.sql, and upload it in Canvas.

- You may turn in a lab as often as you like before the due date. The last one counts.

#### Introduce yourself

Week 1, 5 points.

In the week 1 discussion in Canvas, tell us your name, what you do or want to do, and one list, log or spreadsheet you deal with that has gotten out of hand. Then reply to two classmates. Your own post is due Thursday night. Replies count through Sunday night.

Scoring: Your post is 3 points and the two replies are 1 point each.

#### Lab 1: Look around the hangar

Week 1, 10 points.

Get the database loaded and prove to yourself that you can get data out of it.

> 1\. List every customer's name, city and phone.
>
> 2\. List every aircraft's tail number, make, model and year built.
>
> 3\. For each part, show the description, unit cost, quantity on hand, and the cost of everything on the shelf. Head the last column shelf_value.
>
> 4\. For each aircraft, show the tail number, total hours, and total hours divided by 100, rounded to one decimal. Head the last column hundreds.
>
> 5\. List the different job descriptions in work_orders, each one once.
>
> 6\. In a comment, name the primary key of each of the six tables. Then list every foreign key and say which table it points to.

Scoring: Tasks 1 to 5 are 1 point each. Task 6 is 3 points. The file running from top to bottom without an error is 2 points.

#### Lab 2: Ask better questions

Week 2, 10 points.

The front desk has questions. Answer each one with a single query.

> 1\. Which technicians earn more than \$40 an hour? Highest rate first.
>
> 2\. Which work orders were opened in October 2025? Oldest first.
>
> 3\. Which jobs had to do with brakes or tires? Search the descriptions.
>
> 4\. Which finished work orders took more than 20 labor hours?
>
> 5\. Which customers have no phone number on file?
>
> 6\. What are the three highest-time aircraft? Show the tail number, model and total hours.
>
> 7\. Which Cessna and Piper aircraft were built before 2005? In a comment, say what your query would return if you took the parentheses out.

Scoring: Tasks 1 to 6 are 1 point each. Task 7 is 2 points. The file running without an error is 2 points.

#### Lab 3: Monthly numbers

Week 3, 10 points.

The shop manager wants a page of numbers for the Monday meeting.

> 1\. How many work orders has each aircraft had? Most first.
>
> 2\. How many of each part number has gone out on work orders? Use wo_parts, most first.
>
> 3\. What are the shortest, longest and average labor hours on finished work orders? Round the average to one decimal.
>
> 4\. How many customers do we have in each state?
>
> 5\. Which job descriptions appear on three or more work orders?
>
> 6\. For finished work orders only, show the number of jobs and the total labor hours by the month they were opened. In a comment, compare your December row with the one in the notes and explain the difference.

Scoring: Tasks 1 to 4 are 1 point each. Tasks 5 and 6 are 2 points each. The file running without an error is 2 points.

#### Lab 4: Put it back together

Week 4, 10 points.

Every task here needs at least two tables. Use aliases throughout.

> 1\. List each aircraft with its owner's name and city.
>
> 2\. List every work order with its number, the aircraft model and the technician's name. All 28 must appear, including the ones nobody has been assigned to.
>
> 3\. Show the total labor hours on finished work for each customer, most first.
>
> 4\. Which technicians have no work orders at all?
>
> 5\. Show the total cost of parts for each work order that used parts, highest first.
>
> 6\. The query below was meant to give each technician's total labor hours. It says Walt has worked 164.5 hours, when he has worked 56.5. It also leaves out some of Priya's hours. In a comment, explain both problems. Then write a query that gets it right.

SELECT t.name, SUM(w.labor_hours) AS hours  
FROM technicians AS t  
JOIN work_orders AS w ON w.tech_id = t.tech_id  
JOIN wo_parts AS wp ON wp.wo_id = w.wo_id  
GROUP BY t.tech_id, t.name;

Scoring: Tasks 1 to 4 are 1 point each. Tasks 5 and 6 are 2 points each. The file running without an error is 2 points.

#### Lab 5: Make changes, safely

Week 5, 10 points.

Work on a copy of hangar.db. For every UPDATE and DELETE, leave the SELECT you used to check it in your file, just above.

> 1\. Add a new customer, number 10: Grand Lake Air Tours, Grove, OK, 918-555-0169. Then add their aircraft: N930RF, a Robinson R44 built in 2013 with 1,944.6 hours.
>
> 2\. Assign work order 1027 to Rosa.
>
> 3\. Raise the unit cost of both tires by 5 percent. Leave the tube alone.
>
> 4\. Work order 1023 was billed for oil by mistake. Remove that line from wo_parts.
>
> 5\. Create the tables for the tool sign-out sheet in this week's notes. Use technicians as it is. Give every new table a primary key, and use at least three kinds of constraint.
>
> 6\. Add two tools and three sign-outs.
>
> 7\. Write one INSERT that your constraints refuse. Leave it in the file as a comment, with the error message you got.

Scoring: Tasks 1 to 4 are 1 point each. Task 5 is 3 points. Tasks 6 and 7 are 1 point each. The file running without an error is 1 point.

#### Project plan

Due in week 5. One page, as a PDF or Word file. Tell me:

> 1\. What your database is for and who would use it.
>
> 2\. Your tables, with the columns in each. Mark the primary keys and foreign keys.
>
> 3\. Five questions somebody would want it to answer, in plain English.

Scoring: The plan is 5 points: tables and keys 3, questions 2. You will get comments back by Tuesday night of week 6, so you have time to change course.

#### Final project: a database of your own

Build a small database for something you know: your job, your church, a softball league, a food pantry, a record collection. Keep it small enough to finish. Use made-up names and phone numbers for real people.

##### What it needs

- At least three tables, linked by foreign keys.

- At least five rows in every table, and ten in at least one.

- Five queries that answer the questions in your plan. Between them, use a join, a left join, a GROUP BY and a subquery or WITH.

- One view that the person using your database would open every day.

- A one-page write-up: what it is for, one design choice you changed your mind about, and what you would add next.

##### What to turn in

- One .sql file that builds the tables, loads the data, creates the view and runs the queries. Put a comment above each query saying which question it answers.

- The write-up, as a PDF or Word file.

##### How it is scored (15 points)

| **Part**        | **Full marks look like**                                                        | **Points** |
|-----------------|---------------------------------------------------------------------------------|------------|
| Tables and keys | Each table is about one thing. Keys and constraints are in place.               | 4          |
| Data            | Loads into an empty database without an error. Enough rows to test the queries. | 2          |
| Queries         | All five answer their question correctly. The four required features are there. | 5          |
| View            | Runs, and is useful to somebody.                                                | 2          |
| Write-up        | Clear and specific. One page.                                                   | 2          |

## it1120-lesson-notes.docx

[Open the file](inputs/it1120-lesson-notes.docx) · Word document, 49 KB

SQL and Relational Databases. Lucas Reid, IT Programs. Fall 2025 classroom section, updated December 16, 2025. All results come from hangar.sql as it stands now.

#### Week 1: Tables, keys and your first SELECT

A spreadsheet is happy to let you type anything anywhere. A database is not, and that is why people trust it with payroll, parts and patient records. This week we load a small one, look around, and pull data out of it with SELECT.

##### Meet Mohawk Field Aero

All six weeks use one database, hangar.sql. It belongs to a made-up aircraft repair shop here in Tulsa. It has six tables:

| **Table**   | **One row is**                         | **Rows** |
|-------------|----------------------------------------|----------|
| customers   | one company that owns aircraft         | 8        |
| aircraft    | one airplane, known by its tail number | 12       |
| technicians | one person who turns wrenches          | 7        |
| work_orders | one job on one aircraft                | 28       |
| parts       | one part number on the shelf           | 15       |
| wo_parts    | one part used on one work order        | 41       |

(Room 214: get DB Browser open on every machine before you go further. Walk the room.)

##### Load it into DB Browser

> 1\. Download hangar.sql and save it somewhere you can find again.
>
> 2\. Open DB Browser for SQLite.
>
> 3\. Choose File \> Import \> Database from SQL file... and pick hangar.sql.
>
> 4\. It asks for a name for the new database file. Call it hangar.db.
>
> 5\. Click the Browse Data tab and pick customers from the table list. You should see eight rows.

Queries go in the Execute SQL tab. Type one, then press Ctrl+Enter (Cmd+Return on a Mac).

##### Rows, columns and keys

Every table has a primary key: a column whose value is never repeated and never missing. In aircraft it is tail_no. In work_orders it is wo_id. If you can say "give me the one where..." and always get exactly one row, you have found a key.

A foreign key is a column that holds some other table's primary key. aircraft.customer_id holds a number from customers.customer_id, and that is how the database knows who owns N722RF. We store the customer's phone number once, in customers. When it changes, we change it once.

##### SELECT, FROM

Name the columns you want, then the table they live in:

SELECT name, cert, hourly_rate  
FROM technicians;

| **name** | **cert** | **hourly_rate** |
|----------|----------|-----------------|
| Rosa     | IA       | 46.5            |
| Walt     | A&P      | 41.0            |
| Priya    | Avionics | 43.25           |
| Otis     | A&P      | 37.5            |
| June     | A&P      | 34.0            |
| Hank     | NULL     | 22.0            |
| Dee      | IA       | 45.0            |

Hank has no certificate yet, so his cert is NULL. NULL means "no value here". It is not zero and it is not an empty string. It will matter a great deal next week.

SELECT \* gives you every column. It is fine for looking around and lazy in anything you plan to keep, because the result changes whenever somebody adds a column.

##### Doing arithmetic and renaming

You can calculate in the select list, and AS gives the result a readable heading:

SELECT name,  
hourly_rate,  
ROUND(hourly_rate \* 1.5, 2) AS overtime_rate  
FROM technicians;

| **name** | **hourly_rate** | **overtime_rate** |
|----------|-----------------|-------------------|
| Rosa     | 46.5            | 69.75             |
| Walt     | 41.0            | 61.5              |
| Priya    | 43.25           | 64.88             |
| Otis     | 37.5            | 56.25             |
| June     | 34.0            | 51.0              |
| Hank     | 22.0            | 33.0              |
| Dee      | 45.0            | 67.5              |

##### DISTINCT

DISTINCT drops repeated rows from a result. There are twelve aircraft, but how many makes?

SELECT DISTINCT make  
FROM aircraft;

| **make**    |
|-------------|
| Beechcraft  |
| Pilatus     |
| Air Tractor |
| Cessna      |
| Piper       |

##### Check yourself

**1.** Which column is the primary key of parts?

**Answer:** part_no. Two different parts could share a description or a price, but never a part number.

**2.** Write a query that lists every part's description and unit cost.

SELECT description, unit_cost  
FROM parts;

**Answer:** Fifteen rows.

**3.** aircraft has a customer_id column. Is it a primary key or a foreign key there?

**Answer:** A foreign key. The same customer can own several aircraft, so the value repeats in aircraft. It is the primary key over in customers.

#### Week 2: Filtering and sorting

Most questions are about some of the rows, not all of them. WHERE picks the rows and ORDER BY puts them in a sensible order.

(Ask the room: who has used the filter arrows in Excel? Same idea.)

##### WHERE

SELECT tail_no, model, total_hours  
FROM aircraft  
WHERE total_hours \> 9000  
ORDER BY total_hours DESC;

| **tail_no** | **model** | **total_hours** |
|-------------|-----------|-----------------|
| N809RF      | 208B      | 14205.5         |
| N410RF      | 172S      | 11890.3         |
| N411RF      | 172S      | 10412.6         |
| N412RF      | PA-28-181 | 9975.1          |

The comparison signs are =, \<\> (not equal), \<, \<=, \> and \>=. Text goes in single quotes: 'Cessna'. Numbers do not. ORDER BY sorts low to high unless you add DESC.

##### AND, OR and parentheses

AND is worked out before OR, the same way multiplication comes before addition. Say we want the Cessna and Piper aircraft built before 2000. This looks right and is not:

SELECT tail_no, make, year_built  
FROM aircraft  
WHERE make = 'Cessna' OR make = 'Piper' AND year_built \< 2000;

| **tail_no** | **make** | **year_built** |
|-------------|----------|----------------|
| N410RF      | Cessna   | 2004           |
| N411RF      | Cessna   | 2006           |
| N412RF      | Piper    | 1998           |
| N413RF      | Piper    | 1980           |
| N507RF      | Cessna   | 2007           |
| N722RF      | Cessna   | 2001           |
| N809RF      | Cessna   | 1996           |

It returned every Cessna, whatever its age, plus the old Pipers. Parentheses fix it:

SELECT tail_no, make, year_built  
FROM aircraft  
WHERE (make = 'Cessna' OR make = 'Piper') AND year_built \< 2000;

| **tail_no** | **make** | **year_built** |
|-------------|----------|----------------|
| N412RF      | Piper    | 1998           |
| N413RF      | Piper    | 1980           |
| N809RF      | Cessna   | 1996           |

My habit: whenever AND and OR are in the same WHERE, I put the parentheses in even if I do not need them.

##### IN, BETWEEN and LIKE

- make IN ('Cessna', 'Piper') is a shorter way to write the OR above.

- unit_cost BETWEEN 50 AND 100 includes both 50 and 100.

- description LIKE '%inspection%' finds the word anywhere. % stands for any run of characters, including none. \_ stands for exactly one.

SELECT wo_id, tail_no, description  
FROM work_orders  
WHERE description LIKE '%inspection%'  
AND opened BETWEEN '2025-12-01' AND '2025-12-31'  
ORDER BY opened;

| **wo_id** | **tail_no** | **description**    |
|-----------|-------------|--------------------|
| 1022      | N413RF      | Annual inspection  |
| 1027      | N118RF      | Phase 3 inspection |

Dates in this database are text in the form YYYY-MM-DD. Written that way, alphabetical order and date order are the same thing, so \<, \> and BETWEEN all behave.

##### The NULL problem

An open work order has no closing date. You might try WHERE closed = NULL. You will get no rows and no error message, which is the worst kind of wrong. NULL means "unknown", and nothing can be equal to unknown, not even another NULL. Use IS NULL:

SELECT wo_id, tail_no, opened, description  
FROM work_orders  
WHERE closed IS NULL  
ORDER BY opened;

| **wo_id** | **tail_no** | **opened** | **description**               |
|-----------|-------------|------------|-------------------------------|
| 1024      | N809RF      | 2025-12-08 | Fuel smell in cabin, squawk 2 |
| 1025      | N411RF      | 2025-12-10 | Replace left brake assembly   |
| 1026      | N302RF      | 2025-12-11 | GPS will not hold a fix       |
| 1027      | N118RF      | 2025-12-17 | Phase 3 inspection            |
| 1028      | N410RF      | 2025-12-18 | Nose strut leaking            |

The opposite is IS NOT NULL. The same thing bites with \<\>. WHERE cert \<\> 'IA' leaves Hank out, because his cert is NULL and the comparison is neither true nor false.

##### LIMIT

LIMIT keeps only the first rows of the sorted result. It is handy for "top three" questions, and it only makes sense with an ORDER BY.

SELECT part_no, description, unit_cost  
FROM parts  
ORDER BY unit_cost DESC  
LIMIT 3;

| **part_no** | **description**      | **unit_cost** |
|-------------|----------------------|---------------|
| RAD-DSP7    | Radar display, 7 in  | 6890.0        |
| BRK-320L    | Brake assembly, left | 685.0         |
| AVN-GPSA    | GPS antenna          | 575.0         |

##### Check yourself

**1.** List the customers who are not in Oklahoma.

SELECT name, city, state  
FROM customers  
WHERE state \<\> 'OK';

**Answer:** Two rows: Ozark Medflight and Prairie Survey Group.

**2.** Which parts are at or below their reorder point?

SELECT part_no, qty_on_hand, reorder_point  
FROM parts  
WHERE qty_on_hand \<= reorder_point  
ORDER BY part_no;

**Answer:** Eight rows. You can compare one column with another. The right-hand side does not have to be a fixed value.

**3.** Why does WHERE tech_id = NULL never find the unassigned work orders?

**Answer:** Because a comparison with NULL is never true. WHERE tech_id IS NULL finds both of them, 1027 and 1028.

#### Week 3: Counting, totals and groups

So far each row of the answer was a row in a table. This week the answer is a summary: how many, how much, on average.

##### Aggregate functions

COUNT, SUM, AVG, MIN and MAX each boil many rows down to one value.

SELECT COUNT(\*) AS orders,  
COUNT(closed) AS finished,  
SUM(labor_hours) AS total_hours  
FROM work_orders;

| **orders** | **finished** | **total_hours** |
|------------|--------------|-----------------|
| 28         | 23           | 300.0           |

Look at the first two columns. COUNT(\*) counts rows. COUNT(closed) counts rows where closed is not NULL. The difference, five, is the number of jobs still in the shop. SUM and AVG skip NULLs as well.

##### GROUP BY

GROUP BY sorts the rows into piles and runs the aggregate once for each pile.

(Deal out the index cards from the box and have the tables sort them by make. Then do it in SQL.)

SELECT make,  
COUNT(\*) AS aircraft,  
ROUND(AVG(total_hours), 1) AS avg_hours  
FROM aircraft  
GROUP BY make  
ORDER BY aircraft DESC, make;

| **make**    | **aircraft** | **avg_hours** |
|-------------|--------------|---------------|
| Cessna      | 5            | 8889.5        |
| Air Tractor | 2            | 4248.9        |
| Beechcraft  | 2            | 6637.2        |
| Piper       | 2            | 9217.5        |
| Pilatus     | 1            | 4105.2        |

The rule to remember: every column in the select list is either in the GROUP BY or inside an aggregate. SQLite will let you break this rule and quietly hand you a value from some row in the pile. Most other databases refuse. Follow the rule and your queries will work in both.

##### Grouping by month

strftime is SQLite's tool for pulling a date apart. '%Y-%m' keeps the year and month.

SELECT strftime('%Y-%m', opened) AS month,  
COUNT(\*) AS orders,  
SUM(labor_hours) AS hours  
FROM work_orders  
GROUP BY month  
ORDER BY month;

| **month** | **orders** | **hours** |
|-----------|------------|-----------|
| 2025-09   | 7          | 78.5      |
| 2025-10   | 8          | 121.5     |
| 2025-11   | 6          | 56.0      |
| 2025-12   | 7          | 44.0      |

Careful with December. Its hours are still climbing, because some of those jobs are not finished. A correct query can still mislead a reader who does not know that.

##### WHERE or HAVING?

WHERE throws out rows before the piles are made. HAVING throws out whole piles afterwards. This asks which aircraft have been in at least three times for finished work:

SELECT tail_no, COUNT(\*) AS visits  
FROM work_orders  
WHERE closed IS NOT NULL  
GROUP BY tail_no  
HAVING COUNT(\*) \>= 3  
ORDER BY tail_no;

| **tail_no** | **visits** |
|-------------|------------|
| N410RF      | 3          |

You write the clauses in the order SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT. The database works through them in a different order: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, LIMIT. When a query puzzles you, read it in the second order.

##### Check yourself

**1.** What is the total value of the parts on the shelf?

SELECT ROUND(SUM(unit_cost \* qty_on_hand), 2) AS shelf_value  
FROM parts;

**Answer:** \$12,119.45. The multiplication happens row by row, and then SUM adds it all up.

**2.** How many work orders has each technician number been given? Leave out the unassigned ones.

SELECT tech_id, COUNT(\*) AS orders  
FROM work_orders  
WHERE tech_id IS NOT NULL  
GROUP BY tech_id;

**Answer:** Five rows. Technicians 6 and 7 are missing because they have no work orders to count. Next week we fix that.

**3.** A classmate writes WHERE COUNT(\*) \> 2 and gets an error. Why?

**Answer:** WHERE runs before the groups exist, so there is nothing to count yet. A condition on a count belongs in HAVING.

#### Week 4: Joining tables

We split the data into six tables so that each fact is stored once. A join puts the facts back side by side when you need them. If one week of this course pays for the rest, it is this one.

##### INNER JOIN

Say which tables, and say which columns have to match:

SELECT a.tail_no, a.model, c.name AS owner  
FROM aircraft AS a  
JOIN customers AS c ON c.customer_id = a.customer_id  
WHERE c.state \<\> 'OK'  
ORDER BY a.tail_no;

| **tail_no** | **model**    | **owner**            |
|-------------|--------------|----------------------|
| N615RF      | King Air 350 | Ozark Medflight      |
| N722RF      | T206H        | Prairie Survey Group |

The short names a and c are aliases. Once two tables are involved, put the alias in front of every column so the reader knows where it came from. JOIN on its own means INNER JOIN.

(Draw the two circles on the whiteboard here.)

##### What an inner join leaves out

An inner join keeps only the rows that found a match. There are 28 work orders, and two have no technician yet:

SELECT COUNT(\*) AS joined_rows  
FROM work_orders AS w  
JOIN technicians AS t ON t.tech_id = w.tech_id;

| **joined_rows** |
|-----------------|
| 26              |

Twenty-six. Nothing warned us. Get in the habit of counting rows before and after a join.

##### LEFT JOIN

A left join keeps every row of the first table. Where there is no match, the columns from the second table come back as NULL.

SELECT t.name, COUNT(w.wo_id) AS orders  
FROM technicians AS t  
LEFT JOIN work_orders AS w ON w.tech_id = t.tech_id  
GROUP BY t.tech_id, t.name  
ORDER BY orders DESC, t.name;

| **name** | **orders** |
|----------|------------|
| Walt     | 7          |
| June     | 6          |
| Otis     | 5          |
| Priya    | 4          |
| Rosa     | 4          |
| Dee      | 0          |
| Hank     | 0          |

Hank and Dee are there with a zero. Notice COUNT(w.wo_id) and not COUNT(\*). Hank still gets one row in the joined result, full of NULLs, and COUNT(\*) would have credited him with a job he never did.

Left join plus IS NULL answers "which ones have none?":

SELECT c.name, c.city  
FROM customers AS c  
LEFT JOIN aircraft AS a ON a.customer_id = c.customer_id  
WHERE a.tail_no IS NULL;

| **name**             | **city**   |
|----------------------|------------|
| Kaw Lake Flying Club | Ponca City |

##### Three tables and more

Add joins one at a time, running the query after each. wo_parts sits between work orders and parts, because one job uses many parts and one part goes on many jobs. A table like that is called a junction table.

SELECT w.wo_id, p.description, wp.qty,  
ROUND(wp.qty \* p.unit_cost, 2) AS cost  
FROM work_orders AS w  
JOIN wo_parts AS wp ON wp.wo_id = w.wo_id  
JOIN parts AS p ON p.part_no = wp.part_no  
WHERE w.wo_id = 1014  
ORDER BY cost DESC;

| **wo_id** | **description**           | **qty** | **cost** |
|-----------|---------------------------|---------|----------|
| 1014      | Tire, 6.00-6              | 2       | 378.0    |
| 1014      | Tube, 6.00-6              | 2       | 193.0    |
| 1014      | Engine oil, 15W-50, quart | 9       | 101.25   |
| 1014      | Oil filter, spin-on       | 1       | 38.5     |

##### Do not count the same thing twice

Join work orders to wo_parts and a job that used four parts becomes four rows. Its labor_hours is now in the result four times, and a SUM would add it four times. Total the labor and the parts in separate queries, or total one of them first. Week 6 shows a tidy way to do that.

##### Check yourself

**1.** List each open work order with the owner's name.

SELECT w.wo_id, a.tail_no, c.name  
FROM work_orders AS w  
JOIN aircraft AS a ON a.tail_no = w.tail_no  
JOIN customers AS c ON c.customer_id = a.customer_id  
WHERE w.closed IS NULL  
ORDER BY w.wo_id;

**Answer:** Five rows. There is no customer column in work_orders, so you go through aircraft to get there.

**2.** Which parts have never been used on a work order?

SELECT p.part_no, p.description  
FROM parts AS p  
LEFT JOIN wo_parts AS wp ON wp.part_no = p.part_no  
WHERE wp.part_no IS NULL;

**Answer:** One row: the GPS antenna, AVN-GPSA.

**3.** You join two tables and get far more rows than either one has. What did you probably forget?

**Answer:** The ON condition, or part of it. Without one, every row of the first table is paired with every row of the second.

#### Week 5: Changing data and designing tables

Reading data is safe. This week we write it, and then we build tables of our own. Before you start, make a copy of hangar.db so you can always go back.

##### INSERT

Name the columns. If you leave the list out, the statement breaks the day somebody adds a column.

INSERT INTO customers (customer_id, name, city, state, phone)  
VALUES (9, 'Cherokee Turnpike Helicopters', 'Catoosa', 'OK', '918-555-0168');

##### UPDATE and DELETE

Both take a WHERE. Both will run perfectly well without one, on every row in the table.

-- Dee picks up the nose strut job  
UPDATE work_orders  
SET tech_id = 7  
WHERE wo_id = 1028;

Here is the habit that will save you. Write it as a SELECT first. Check that you get the rows you expect. Then change the first line to UPDATE or DELETE and leave the WHERE alone.

SELECT \* FROM wo_parts WHERE wo_id = 1024; -- look first  
DELETE FROM wo_parts WHERE wo_id = 1024; -- then delete

##### Taking it back

DB Browser holds your changes until you click Write Changes (Ctrl+S). Until then, Revert Changes undoes them all. Most other database tools use commands for the same job:

BEGIN;  
UPDATE parts SET unit_cost = unit_cost \* 1.04;  
-- look at the result, then one or the other:  
COMMIT; -- keep it  
ROLLBACK; -- undo it

Everything between BEGIN and COMMIT is one transaction. It all happens or none of it does.

##### CREATE TABLE

The shop wants to track tool calibration. Each tool gets a row, and each calibration of that tool gets a row of its own:

CREATE TABLE tools (  
tool_id INTEGER PRIMARY KEY,  
description TEXT NOT NULL,  
serial_no TEXT UNIQUE  
);  
  
CREATE TABLE calibrations (  
cal_id INTEGER PRIMARY KEY,  
tool_id INTEGER NOT NULL REFERENCES tools(tool_id),  
cal_date TEXT NOT NULL,  
result TEXT NOT NULL CHECK (result IN ('pass', 'fail'))  
);


… (the rest is in the original file)

## it1120-schedule-sp26.xlsx

[Open the file](inputs/it1120-schedule-sp26.xlsx) · Excel workbook, 8 KB

**Sheet: Weeks**

| IT 1120-801 online, spring 2026: weeks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Week | Opens (Mon) | Ends (Sun) | Topic | Monday office hour | Thursday office hour | Notes |
| 1 | 2026-01-26 | 2026-02-01 | Tables, keys and your first SELECT | Mon Jan 26, 6:00-7:00 pm | Thu Jan 29, 12:00-1:00 pm | Canvas and hangar.sql walk-through at the Monday office hour |
| 2 | 2026-02-02 | 2026-02-08 | Filtering and sorting | Mon Feb 2, 6:00-7:00 pm | Thu Feb 5, 12:00-1:00 pm |   |
| 3 | 2026-02-09 | 2026-02-15 | Counting, totals and groups | Mon Feb 9, 6:00-7:00 pm | Thu Feb 12, 12:00-1:00 pm |   |
| 4 | 2026-02-16 | 2026-02-22 | Joining tables | Tue Feb 17, 6:00-7:00 pm | Thu Feb 19, 12:00-1:00 pm | Closed Monday, February 16, Presidents' Day. Office hour moves to Tuesday. |
| 5 | 2026-02-23 | 2026-03-01 | Changing data and designing tables | Mon Feb 23, 6:00-7:00 pm | Thu Feb 26, 12:00-1:00 pm | Project plan due with the lab and quiz |
| 6 | 2026-03-02 | 2026-03-08 | Subqueries, views and your project | Mon Mar 2, 6:00-7:00 pm | Thu Mar 5, 12:00-1:00 pm | No lab or quiz. Project only. |
| All times are Central. Every week is visible from the first day. Students can read ahead. |   |   |   |   |   |   |

**Sheet: Graded work**

| IT 1120-801 online, spring 2026: graded work |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Week | Item | Type | Points | Due date | Due time | Canvas link |
| 1 | Introduce yourself | Discussion | 5 | 2026-01-29 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/discussion\_topics/88102 |
| 1 | Quiz 1 | Quiz | 5 | 2026-02-01 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/quizzes/51333 |
| 1 | Lab 1: Look around the hangar | Lab | 10 | 2026-02-01 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/assignments/70414 |
| 2 | Quiz 2 | Quiz | 5 | 2026-02-08 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/quizzes/51336 |
| 2 | Lab 2: Ask better questions | Lab | 10 | 2026-02-08 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/assignments/70418 |
| 3 | Quiz 3 | Quiz | 5 | 2026-02-15 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/quizzes/51339 |
| 3 | Lab 3: Monthly numbers | Lab | 10 | 2026-02-15 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/assignments/70422 |
| 4 | Quiz 4 | Quiz | 5 | 2026-02-22 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/quizzes/51342 |
| 4 | Lab 4: Put it back together | Lab | 10 | 2026-02-22 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/assignments/70426 |
| 5 | Quiz 5 | Quiz | 5 | 2026-03-01 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/quizzes/51345 |
| 5 | Lab 5: Make changes, safely | Lab | 10 | 2026-03-01 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/assignments/70430 |
| 5 | Project plan | Project | 5 | 2026-03-01 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/assignments/70437 |
| 6 | Final project | Project | 15 | 2026-03-08 | 11:59 pm | https://canvas.redforktech.edu/courses/20418/assignments/70440 |
|   | Total |   | 100 |   |   |   |

## it1120-videos.csv

[Open the file](inputs/it1120-videos.csv) · CSV table, 2 KB

| week | order | title | length | watch\_url | transcript\_url | captions | note |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Setting up DB Browser and loading the hangar | 6:42 | https://media.redforktech.edu/watch/it1120-w1-1 | https://media.redforktech.edu/transcripts/it1120-w1-1.txt | yes | Follow along on Windows or Mac |
| 1 | 2 | What a key is and why you need one | 8:15 | https://media.redforktech.edu/watch/it1120-w1-2 | https://media.redforktech.edu/transcripts/it1120-w1-2.txt | yes |   |
| 1 | 3 | Your first SELECT | 9:08 | https://media.redforktech.edu/watch/it1120-w1-3 | https://media.redforktech.edu/transcripts/it1120-w1-3.txt | yes |   |
| 2 | 1 | WHERE, AND and OR | 10:21 | https://media.redforktech.edu/watch/it1120-w2-1 | https://media.redforktech.edu/transcripts/it1120-w2-1.txt | yes |   |
| 2 | 2 | NULL is not zero | 7:34 | https://media.redforktech.edu/watch/it1120-w2-2 | https://media.redforktech.edu/transcripts/it1120-w2-2.txt | yes |   |
| 3 | 1 | Counting and adding up | 8:50 | https://media.redforktech.edu/watch/it1120-w3-1 | https://media.redforktech.edu/transcripts/it1120-w3-1.txt | yes |   |
| 3 | 2 | GROUP BY with index cards | 11:12 | https://media.redforktech.edu/watch/it1120-w3-2 | https://media.redforktech.edu/transcripts/it1120-w3-2.txt | yes | Shows the card sort from class |
| 4 | 1 | Your first join | 10:47 | https://media.redforktech.edu/watch/it1120-w4-1 | https://media.redforktech.edu/transcripts/it1120-w4-1.txt | yes |   |
| 4 | 2 | Left joins and missing rows | 9:26 | https://media.redforktech.edu/watch/it1120-w4-2 | https://media.redforktech.edu/transcripts/it1120-w4-2.txt | yes |   |
| 4 | 3 | Why your total is too big | 7:58 | https://media.redforktech.edu/watch/it1120-w4-3 | https://media.redforktech.edu/transcripts/it1120-w4-3.txt | yes | Good one to watch before Lab 4 |
| 5 | 1 | Changing data without regret | 9:40 | https://media.redforktech.edu/watch/it1120-w5-1 | https://media.redforktech.edu/transcripts/it1120-w5-1.txt | yes |   |
| 5 | 2 | Splitting one messy sheet into tables | 12:33 | https://media.redforktech.edu/watch/it1120-w5-2 | https://media.redforktech.edu/transcripts/it1120-w5-2.txt | yes |   |
| 6 | 1 | Subqueries, WITH and views | 11:05 | https://media.redforktech.edu/watch/it1120-w6-1 | https://media.redforktech.edu/transcripts/it1120-w6-1.txt | yes |   |

## rftc-logo.png

[Open the file](inputs/rftc-logo.png) · picture, 43 KB

Picture, 740 x 240 pixels (43 KB).
