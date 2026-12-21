# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CIST2247\_syllabus\_F26\_LSM-01.docx

[Open the file](inputs/CIST2247_syllabus_F26_LSM-01.docx) · Word document, 39 KB

#### CIST 2247: Database Programming and Transactions

Proctor Creek Technical College, Computer Information Systems  
Fall 2026, CRN 41873, section LSM-01 (contract cohort, Luckie Street Merchant Services)  
4 credits. Tuesday and Thursday, 5:30 to 7:45 pm, Building C, room 214

Instructor: Malia Roberts, m.roberts@proctorcreektech.edu. Office hours Tuesday 4:00 to 5:15 pm, C-231.  
Co-instructor: Anita Watson, a.watson@proctorcreektech.edu.  
Program chair: Ruben Rodriguez, r.rodriguez@proctorcreektech.edu.

##### About the course

The course teaches learners to write SQL that stays correct when many people use a database at once. It assumes one earlier course in SQL. It does not assume any other programming language. All lab work uses PostgreSQL 16 on the college lab server.

##### Course outcomes

CLO1. Write queries that join, group and rank data.

CLO2. Design tables with keys and constraints that protect the data.

CLO3. Group statements into transactions, and predict what COMMIT and ROLLBACK leave behind.

CLO4. Put interleaved operations in order, find the conflicts and draw the precedence graph.

CLO5. Predict what a transaction sees at Read Committed and at Repeatable Read, and name the anomaly that results.

CLO6. Choose and apply a fix for a concurrency fault, and show by test that it works.

CLO7. Read a query plan and choose an index.

CLO8. Explain a database fault and its remedy in writing to someone who does not write SQL.

##### Grading

| **Component**             | **Weight** |
|---------------------------|------------|
| Homework, five at 8% each | 40%        |
| Quizzes                   | 10%        |
| Test 1                    | 15%        |
| Test 2                    | 15%        |
| Final exam                | 20%        |

##### Homework policy

- Each homework is worth 100 points.

- A homework is released at the end of a class session, once everything it assesses has been taught in class.

- Learners have at least ten days from release to due date.

- Homework is due at 5:30 pm at the start of a class session.

- Marked homework comes back one week after the due date, and no later than the last class session before the next test.

- Late work loses 10 points a day for up to three days. After that it is not accepted.

- Learners may talk about approaches with each other. What they hand in must be their own writing and their own lab output. AI tools may be used to explain an error message. They may not be used to write answers, and any use must be noted on the cover line.

##### Schedule (as published in August)

| **Session** | **Date**   | **Topic**                                         | **Work**        |
|-------------|------------|---------------------------------------------------|-----------------|
| 1           | Aug 18     | Course start; lab server accounts; SQL review     |                 |
| 2           | Aug 20     | Joins                                             |                 |
| 3           | Aug 25     | Outer joins and NULL                              |                 |
| 4           | Aug 27     | Grouping and HAVING                               | HW1 out         |
| 5           | Sep 1      | Subqueries and CTEs                               |                 |
| 6           | Sep 3      | Window functions 1                                |                 |
| 7           | Sep 8      | Window functions 2                                | HW1 due         |
| 8           | Sep 10     | Table design and keys                             | HW2 out; Quiz 1 |
| 9           | Sep 15     | Constraints                                       |                 |
| 10          | Sep 17     | Ledger tables; money types                        |                 |
| 11          | Sep 22     | Review                                            | HW2 due         |
| 12          | Sep 24     | Test 1                                            | HW3 out         |
| 13          | Sep 29     | Transactions: BEGIN, COMMIT, ROLLBACK, autocommit | Quiz 2          |
| 14          | Oct 1      | Schedules, conflicts, precedence graphs           |                 |
| 15          | Oct 6      | Isolation levels and anomalies                    | HW3 due; Quiz 3 |
| 16          | Oct 8      | Snapshots and Repeatable Read; error 40001        |                 |
| 17          | Oct 13     | Row locks: SELECT ... FOR UPDATE                  |                 |
| 18          | Oct 15     | Deadlock and lock order; Serializable             | HW4 out         |
| 19          | Oct 20     | Query plans 1                                     |                 |
| 20          | Oct 22     | Query plans 2; choosing an index                  |                 |
| 21          | Oct 27     | Stored functions 1 (PL/pgSQL)                     | HW4 due         |
|             | Oct 29     | No class, month-end close                         |                 |
|             | Nov 3      | No class, month-end close                         |                 |
| 22          | Nov 5      | Stored functions 2; triggers                      |                 |
| 23          | Nov 10     | Roles and privileges                              |                 |
| 24          | Nov 12     | Review                                            |                 |
| 25          | Nov 17     | Test 2                                            | HW5 out         |
| 26          | Nov 19     | Partitioning and archiving                        |                 |
|             | Nov 24, 26 | No class, Thanksgiving week                       |                 |
| 27          | Dec 1      | Backup and recovery                               | HW5 due         |
| 28          | Dec 3      | Review                                            |                 |
|             | Dec 8      | Final exam                                        |                 |

##### Accommodations and conduct

Learners who need an accommodation should contact the Office of Accessibility Services, Building A, room 110. The college code of conduct applies to lab work and to homework.

## CIS\_homework\_standards\_2026.pdf

[Open the file](inputs/CIS_homework_standards_2026.pdf) · PDF, 41 KB

```
CIS Department homework standards, August 2026
Page 1
Homework standards for CIS courses
Computer Information Systems, Proctor Creek Technical College. Issued by Ruben Rodriguez, program
chair, August 2026. These apply to every homework in the department, including contract sections.
1. The learner handout
• Starts with the course, section, homework number, release date, due date and time, points, and
planned time.
• Says in a short paragraph what the homework is for, and names the course outcomes it serves.
• Numbers every problem and part. Each shows its points. Each problem shows its planned minutes.
• Asks nothing that has not been taught in class by the release date. If a problem needs something new,
the handout teaches it, and does not mark learners on having known it.
• Can be followed by a learner working alone at night with no one to ask.
• Says exactly what to hand in and in what form.
• Uses real headings, real tables with a header row, and alternative text on any picture.
2. The instructor key
• Gives a complete worked answer for every part.
• Says how the points for each part are earned, and what earns part credit.
• Is written so that a colleague who did not write the homework can mark with it.
3. Planned time
Planned time is what a typical learner in the section needs, not what the instructor needs. Add the
minutes for every problem and for set-up, and print the total. In a contract section the total may not be
more than the study time in the agreement.
Use these figures for evening contract sections. They come from learner time reports on database
homework, Fall 2024 to Summer 2026.
Work
Minutes
Loading a script and checking that it ran
15
Putting a trace excerpt in order
10 for each transaction in it
Drawing and reading a precedence graph
10
First two-window lab run of a scenario
25
Each further run of that scenario with something changed
15
Figure with working shown
5
Explanation of two to four sentences
8
Writing for a reader outside the subject, half a page
35
4. Lab scripts
• A script can be run again at any time and puts everything back to the start.
• A script runs on the lab server with an ordinary learner login.
• Learner scripts and instructor scripts are separate files.
```

## HW3\_handout\_as\_issued.docx

[Open the file](inputs/HW3_handout_as_issued.docx) · Word document, 38 KB

#### Homework 3: Ranking and running totals

CIST 2247, section LSM-01, Fall 2026. Proctor Creek Technical College

| **Released**                        | **Due**                     | **Points** | **Planned time**   |
|-------------------------------------|-----------------------------|------------|--------------------|
| Thursday, September 24, after class | Tuesday, October 6, 5:30 pm | 100        | 4 hours 10 minutes |

##### Why this homework

A merchant statement is a running total with a story attached. In this homework you build one, find out what happens when two entries share a date, and explain the result to someone who only sees the printed page. You will use what we covered in sessions 5 to 10. It works toward CLO1 and CLO2.

##### Before you start

Copy hw3_load.sql to your work folder on the lab server and run it once with \i hw3_load.sql. It makes one table, entries, with 48 rows. Running it again puts the table back as it was. (15 minutes)

##### Problem 1. A running balance (25 points, 60 minutes)

a\. (10 points) Write a query that lists every entry for account 1004 in date order with a running balance. Hand in the query and the first five rows.

b\. (5 points) What is the balance after the last entry on September 3?

c\. (10 points) Two entries on September 9 show the same running balance. Say why, in two or three sentences, and change the query so that they differ.

##### Problem 2. Largest three (30 points, 75 minutes)

a\. (12 points) For each account, list the three largest fees. Where fees tie for third place, list all of them.

b\. (8 points) Account 1007 has four rows in your answer. Explain which ranking function gives that result and what the other two would have given.

c\. (10 points) Rewrite part a so that each account has exactly three rows. State the rule you used to break ties.

##### Problem 3. A constraint that catches it (25 points, 60 minutes)

a\. (10 points) Row 31 has a fee with the wrong sign. Write the constraint that would have refused it.

b\. (5 points) Add the constraint. Paste the message PostgreSQL gives and say what you must do first.

c\. (10 points) Name one wrong fee in the table that your constraint would still accept, and say why a constraint on one row cannot catch it.

##### Problem 4. Tell the merchant (20 points, 40 minutes)

Write to the owner of account 1004 in no more than 150 words. Explain why two lines on the September statement show the same balance. The owner does not know SQL and should not have to.

##### What to hand in

One .docx or .pdf file named hw3_yourlogin, uploaded to the course page. Paste queries and output as text, not as screenshots.

## IR-2026-031\_incident\_review.docx

[Open the file](inputs/IR-2026-031_incident_review.docx) · Word document, 39 KB

#### Incident review IR-2026-031: ledger discrepancies, 14 August 2026

Luckie Street Merchant Services, Payments Platform  
Author: Jose Williamson, platform lead  
Status: final, 21 August 2026. Distribution: Glenda Lindqvist (Merchant Operations), Guadalupe Garcia (Data Governance), Karen Armstrong (Learning and Development)

##### Summary

On Friday 14 August, between 18:02 and 18:14, four merchant records came out wrong. No hardware failed and no service was restarted. All four have the same root cause: our services run at PostgreSQL’s default isolation level, Read Committed, which lets one transaction work from data that another has already changed. I checked the setting on the primary on 17 August and default_transaction_isolation is read committed. Moving the ledger to Repeatable Read would have prevented all four.

##### What went wrong

| **No.** | **Merchant**                      | **What we found**                                                                                                                 | **Amount**                |
|---------|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| 1       | Cabbagetown Cycle Works (M-20417) | Two payouts, PO-884242 and PO-884244, were both approved. Together they took the merchant below its \$35,000.00 combined minimum. | \$10,550.00 below minimum |
| 2       | Old Fourth Dental Group (M-20388) | A chargeback reversal was entered and then disappeared from the balance. The ledger entry for it exists.                          | \$1,275.00 short          |
| 3       | Westview Print & Sign (M-20455)   | A requested payout was never made. The merchant called on Monday.                                                                 | \$6,480.00 not paid       |
| 4       | Payout report, 18:11 run          | The detail listing has two more payouts than the header count, and a higher total.                                                | \$10,975.40 difference    |

##### Timeline

Times are from the driver trace.

| **Time**     | **Event**                                                                                                                              |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------|
| 18:03:39.720 | Adjustment service writes 16,095.50 to the Old Fourth account. Commits at 18:03:41.910.                                                |
| 18:03:42.620 | Fee service writes 14,507.75 to the same account, from a balance it had read before the adjustment.                                    |
| 18:05:42.200 | PO-884242 (\$18,900.00, operating account) commits for Cabbagetown.                                                                    |
| 18:05:42.750 | PO-884245 (\$9,400.00) is declined for Cabbagetown. Correct.                                                                           |
| 18:05:43.820 | Transaction for PO-884244 (\$16,300.00, deferred account) begins. It reads the old balances, is approved, and commits at 18:05:45.480. |
| 18:08:43.580 | Fee service commits a \$95.00 fee for Westview.                                                                                        |
| 18:08:45.460 | Payout service tries to post \$6,480.00 for Westview. The driver returns SQLSTATE 40001 and the payout is gone.                        |
| 18:11:18.650 | Payout report prints its header: 208 payouts, \$676,050.29.                                                                            |
| 18:11:27.700 | Payout report prints its detail: 210 payouts, \$687,025.69.                                                                            |

##### Analysis

Discrepancy 1. The two payouts did not overlap. The first had committed 1.6 seconds before the second began, and the second still approved against the old balances. The request in between was declined properly, so the approval check itself works. We read this as Read Committed returning out-of-date data under load.

Discrepancy 2. A classic lost update. The fee service overwrote the adjustment.

Discrepancy 3. Also a lost update. The fee for Westview overwrote the payout. The 40001 error is a symptom of the weak isolation level.

Discrepancy 4. Phantom rows. PO-884305 (\$7,860.00) and PO-884307 (\$1,940.25) were committed while the report was running. They account for \$9,800.25. We put the remaining \$1,175.15 down to fee timing and have not pursued it.

##### Changes planned for release 26.11

The release is scheduled for the week of 9 November, after month-end close.

Change A. Make Repeatable Read the default for the ledger database.

> ALTER DATABASE ledger SET default_transaction_isolation = 'repeatable read';

Change B. Lock the balance check, so that a second payout has to wait for the first.

> SELECT sum(balance) FROM accounts WHERE merchant_id = \$1 FOR UPDATE;

Change C. Retry inside the database, so that a 40001 never reaches the payout service.

> CREATE FUNCTION post_payout(p_merchant text, p_acct text, p_amount numeric)  
> RETURNS text LANGUAGE plpgsql AS \$\$  
> DECLARE  
> v_min numeric;  
> v_total numeric;  
> BEGIN  
> FOR attempt IN 1..3 LOOP  
> BEGIN  
> SELECT min_combined INTO v_min FROM merchants WHERE merchant_id = p_merchant;  
> SELECT sum(balance) INTO v_total FROM accounts WHERE merchant_id = p_merchant;  
> IF v_total - p_amount \< v_min THEN  
> RETURN 'DECLINED';  
> END IF;  
> UPDATE accounts SET balance = balance - p_amount WHERE acct_no = p_acct;  
> RETURN 'PAID';  
> EXCEPTION WHEN serialization_failure THEN  
> PERFORM pg_sleep(0.1);  
> END;  
> END LOOP;  
> RAISE EXCEPTION 'payout not posted after 3 attempts';  
> END \$\$;

Change D. Add a constraint as a backstop, so that an account can never be overdrawn by a race like this one.

> ALTER TABLE accounts  
> ADD CONSTRAINT balance_not_negative CHECK (balance \>= 0);

A and D are scripted. B and C are written and reviewed but have not been run against the test ledger yet.

## agreement\_C-2026-118\_schedule\_B.pdf

[Open the file](inputs/agreement_C-2026-118_schedule_B.pdf) · PDF, 41 KB

```
Agreement C-2026-118, Schedule B, signed July 28, 2026
Page 1
Agreement C-2026-118, Schedule B: course delivery terms
Between Proctor Creek Technical College, Contract Education (Kathryn Davis, coordinator) and Luckie
Street Merchant Services, LLC, Atlanta (Karen Armstrong, Learning and Development; Guadalupe
Garcia, Data Governance). Signed July 28, 2026.
B1. Course and learners
CIST 2247, section LSM-01, Fall 2026. Up to 22 employees of Luckie Street, drawn from merchant
operations, chargebacks and settlement. The college decides course content, marks and teaching
methods.
B2. Paid study time
Luckie Street releases each learner for five hours of paid study for each homework, set-up included.
Homework is planned to fit within it. Overtime is not approved for coursework.
B3. Month-end close
Learners work extended shifts from the second-to-last business day of each month through the third
business day of the next. No class meets, and no graded work is due, on those days.
B4. Use of Luckie Street data
• Luckie Street may supply records for use in coursework. They stay in the instructor’s hands.
• In anything given to learners, amounts, clock times, SQL text and error codes may be used as they
are.
• In anything given to learners, the following must be replaced with invented ones, not masked or
shortened: merchant names and IDs, account numbers, payout IDs, employee names and IDs, host
names and connection numbers.
• Learner materials do not show or suggest who keyed an entry. Some learners were on shift for events
that may be used.
• Instructor-only documents may cite trace line numbers, so that Luckie Street can check them.
B5. Review
Luckie Street may read homework before release and may ask for corrections of fact about its own
systems. Release is the college’s decision.
```

## handout\_sessions\_15-17\_isolation.pdf

[Open the file](inputs/handout_sessions_15-17_isolation.pdf) · PDF, 63 KB

```
--- page 1 of 2 ---
CIST 2247, handout for sessions 15 to 17. A. Watson, rev. Spring 2026
Page 1
Isolation, snapshots and row locks
CIST 2247 handout for sessions 15 to 17, Anita Watson. The examples use a library that lends study
rooms.
Part 1. Notation and graphs (review)
We write r1(x) when transaction T1 reads item x, w1(x) when it writes x, and c1 or a1 when it commits or
aborts. A schedule lists the operations of all the transactions in the order they happened.
Two operations conflict when they belong to different transactions, touch the same item, and at least one
is a write. To draw the precedence graph:
• make one node for each committed transaction,
• take each conflicting pair and draw an edge from the transaction whose operation came first to the
other,
• look for a cycle. If there is none, the schedule is conflict serializable, and the edges give the serial
order. If there is one, no serial order matches.
Example. r1(room4) r2(room4) w1(room4) c1 w2(room4) c2. The pairs r2 then w1, r1 then w2, and w1
then w2 give edges in both directions, so there is a cycle. One of the two bookings is lost.
Part 2. Anomalies and the standard levels
Anomaly
What it looks like
Dirty read
You read a row that another transaction changed and has not committed.
Nonrepeatable read
You read a row twice and it has changed in between.
Phantom
You run the same search twice and the second time there are more or fewer rows.
Lost update
Two transactions read a value, both work out a new one, and the second write wipes out the
first.
The SQL standard defines its levels by which anomalies they allow.
Level
Dirty read
Nonrepeatable read
Phantom
Read Uncommitted
possible
possible
possible
Read Committed
not possible
possible
possible
Repeatable Read
not possible
not possible
possible
Serializable
not possible
not possible
not possible
At Read Committed every statement sees the data that was committed when that statement started.
Part 3. Snapshots at Repeatable Read
At Repeatable Read a transaction reads from one snapshot, taken when the transaction starts. Every
SELECT in the transaction sees that snapshot, plus the transaction’s own changes.
If the transaction tries to update or delete a row that another transaction has changed and committed since
the snapshot, PostgreSQL stops it with SQLSTATE 40001, could not serialize access due to concurrent
update. If the other transaction is still open, the second one waits to see how it ends.

--- page 2 of 2 ---
CIST 2247, handout for sessions 15 to 17. A. Watson, rev. Spring 2026
Page 2
After a 40001 the transaction can do nothing more. Roll it back.
Part 4. Row locks
BEGIN;
SELECT seats_free FROM rooms WHERE room_id = 4 FOR UPDATE;
UPDATE rooms SET seats_free = seats_free - 1 WHERE room_id = 4;
COMMIT;
FOR UPDATE locks the rows it returns until the transaction ends. Another transaction that wants to
change those rows, or lock them, has to wait. A plain SELECT does not wait. Use it when you read a
value in order to decide what to write.
Keep the lock for as short a time as you can.
```

## lab\_server\_guide\_fall2026.pdf

[Open the file](inputs/lab_server_guide_fall2026.pdf) · PDF, 41 KB

```
CIS lab systems, guide for instructors, Fall 2026, rev. 3 (August 24)
Page 1
Lab database server: guide for instructors
Folake Lawrence, CIS lab systems, f.lawrence@proctorcreektech.edu. Fall 2026, revision 3, August 24.
What learners get
• PostgreSQL 16.4 on labdb.proctorcreektech.edu, reached through the web terminal. The terminal
opens psql in one window or two side by side.
• One database, coursework, shared by all sections. Each learner has a schema with the same name
as the login and owns it. Learners cannot create anything outside it.
• At most two connections for each login. A third is refused.
• A work folder. Files uploaded there can be run with \i filename.sql.
• No superuser rights, no extensions, no access to server settings or logs. No other client program and
no other language is installed.
Settings on learner logins
Setting
Value
Why
search_path
"$user", public
A table named without a schema goes in the
learner’s own schema.
default_transaction_isolation
repeatable read
Set August 24 for the CIST 2260 reporting
labs. Applies to all learner logins.
statement_timeout
20s
Counts time spent waiting for a lock.
idle_in_transaction_session_timeout
60s
Ends the connection. Open work is rolled
back.
lock_timeout
0
Off.
autocommit in psql
on
The psql default.
These are defaults. A learner may change any of them for one connection with SET. Please keep both
timeouts at 15 minutes or less. A sweep ends any transaction older than that.
Support
Lab help is staffed Monday to Thursday, 1:00 to 8:00 pm, and not at weekends. The server is restarted
for updates on the first Sunday of the month between 6:00 and 8:00 am.
```

## ledger\_schema.sql

[Open the file](inputs/ledger_schema.sql) · SQL code, 2 KB

```
-- Luckie Street Merchant Services
-- ledger database, tables used by the payout path
-- dumped 18 August 2026, server PostgreSQL 16.3, comments added by Platform

CREATE TABLE merchants (
    merchant_id   text          PRIMARY KEY,
    dba_name      text          NOT NULL,
    min_combined  numeric(12,2) NOT NULL DEFAULT 0   -- lowest total allowed across the merchant's accounts
);

CREATE TABLE accounts (
    acct_no       text          PRIMARY KEY,
    merchant_id   text          NOT NULL REFERENCES merchants,
    kind          text          NOT NULL CHECK (kind IN ('OPERATING', 'DEFERRED')),
    balance       numeric(12,2) NOT NULL
);
CREATE INDEX accounts_merchant_idx ON accounts (merchant_id);

CREATE TABLE payouts (
    payout_id     text          PRIMARY KEY,
    merchant_id   text          NOT NULL REFERENCES merchants,
    acct_no       text          NOT NULL REFERENCES accounts,
    amount        numeric(12,2) NOT NULL CHECK (amount > 0),
    status        text          NOT NULL CHECK (status IN ('PAID', 'DECLINED', 'REVERSED')),
    settle_date   date          NOT NULL
);
CREATE INDEX payouts_settle_idx ON payouts (settle_date, status);

CREATE TABLE ledger_entries (
    entry_id      bigserial     PRIMARY KEY,
    acct_no       text          NOT NULL REFERENCES accounts,
    amount        numeric(12,2) NOT NULL,
    kind          text          NOT NULL,            -- OPENING, MONTHLY_FEE, CHARGEBACK_REV, REFUND
    entered_by    text          NOT NULL,            -- 'batch' or employee ID
    entered_at    timestamptz   NOT NULL DEFAULT now()
);

-- Account numbers ending in 1 more than the operating account are the deferred account.
```

## ledger\_trace\_20260814\_1802-1814.csv

[Open the file](inputs/ledger_trace_20260814_1802-1814.csv) · CSV table, 82 KB

| line | ts | host | pid | service | statement | result | ms | sqlstate |
|---|---|---|---|---|---|---|---|---|
| 1 | 18:02:06.400 | lsp-app-02 | 23775 | payout | BEGIN ISOLATION LEVEL REPEATABLE READ | BEGIN | 4.4 | 00000 |
| 2 | 18:02:06.461 | lsp-app-02 | 23775 | payout | SELECT min\_combined FROM merchants WHERE merchant\_id = 'M-20256' | 5000.00 | 5.4 | 00000 |
| 3 | 18:02:07.410 | lsp-app-02 | 23775 | payout | SELECT acct\_no, balance FROM accounts WHERE merchant\_id = 'M-20256' ORDER BY acct\_no | 7710-02671=21288.74 | 4.5 | 00000 |
| 4 | 18:02:07.523 | lsp-app-02 | 23775 | payout | UPDATE accounts SET balance = balance - 865.11 WHERE acct\_no = '7710-02671' | UPDATE 1 | 5.2 | 00000 |
| 5 | 18:02:07.562 | lsp-app-02 | 23775 | payout | INSERT INTO payouts VALUES ('PO-884211', 'M-20256', '7710-02671', 865.11, 'PAID', '2026-08-14') | INSERT 0 1 | 5.8 | 00000 |
| 6 | 18:02:07.612 | lsp-app-02 | 23775 | payout | COMMIT | COMMIT | 1.6 | 00000 |
| 7 | 18:02:10.698 | lsp-app-01 | 2406 | payout | BEGIN ISOLATION LEVEL REPEATABLE READ | BEGIN | 6.1 | 00000 |
| 8 | 18:02:10.728 | lsp-app-01 | 2406 | payout | SELECT min\_combined FROM merchants WHERE merchant\_id = 'M-20119' | 10000.00 | 1.8 | 00000 |
| 9 | 18:02:11.215 | lsp-app-01 | 2406 | payout | SELECT acct\_no, balance FROM accounts WHERE merchant\_id = 'M-20119' ORDER BY acct\_no | 7710-01388=51519.16 | 5.0 | 00000 |
| 10 | 18:02:11.319 | lsp-app-01 | 2406 | payout | UPDATE accounts SET balance = balance - 4048.28 WHERE acct\_no = '7710-01388' | UPDATE 1 | 6.5 | 00000 |
| 11 | 18:02:11.352 | lsp-app-01 | 2406 | payout | INSERT INTO payouts VALUES ('PO-884213', 'M-20119', '7710-01388', 4048.28, 'PAID', '2026-08-14') | INSERT 0 1 | 4.6 | 00000 |
| 12 | 18:02:11.398 | lsp-app-01 | 2406 | payout | COMMIT | COMMIT | 2.4 | 00000 |
| 13 | 18:02:17.827 | lsp-app-01 | 2406 | payout | BEGIN ISOLATION LEVEL REPEATABLE READ | BEGIN | 0.8 | 00000 |
| 14 | 18:02:17.880 | lsp-app-01 | 2406 | payout | SELECT min\_combined FROM merchants WHERE merchant\_id = 'M-20362' | 1000.00 | 2.0 | 00000 |
| 15 | 18:02:18.434 | lsp-app-01 | 2406 | payout | SELECT acct\_no, balance FROM accounts WHERE merchant\_id = 'M-20362' ORDER BY acct\_no | 7710-03677=9348.00 | 5.8 | 00000 |
| 16 | 18:02:18.493 | lsp-app-01 | 2406 | payout | UPDATE accounts SET balance = balance - 639.62 WHERE acct\_no = '7710-03677' | UPDATE 1 | 6.0 | 00000 |
| 17 | 18:02:18.528 | lsp-app-01 | 2406 | payout | INSERT INTO payouts VALUES ('PO-884215', 'M-20362', '7710-03677', 639.62, 'PAID', '2026-08-14') | INSERT 0 1 | 3.6 | 00000 |
| 18 | 18:02:18.565 | lsp-app-01 | 2406 | payout | COMMIT | COMMIT | 3.3 | 00000 |
| 19 | 18:02:25.235 | lsp-app-02 | 22869 | feepost | BEGIN | BEGIN | 1.6 | 00000 |
| 20 | 18:02:25.262 | lsp-app-02 | 22869 | feepost | SELECT balance FROM accounts WHERE acct\_no = '7710-01502' | 17166.12 | 6.5 | 00000 |
| 21 | 18:02:25.342 | lsp-app-02 | 22869 | feepost | UPDATE accounts SET balance = 17071.86 WHERE acct\_no = '7710-01502' | UPDATE 1 | 3.1 | 00000 |
| 22 | 18:02:25.382 | lsp-app-02 | 22869 | feepost | INSERT INTO ledger\_entries (acct\_no, amount, kind, entered\_by) VALUES ('7710-01502', -94.26, 'MONTHLY\_FEE', 'batch') | INSERT 0 1 | 0.7 | 00000 |
| 23 | 18:02:25.432 | lsp-app-02 | 22869 | feepost | COMMIT | COMMIT | 6.3 | 00000 |
| 24 | 18:02:33.501 | lsp-app-02 | 24732 | adjust | BEGIN | BEGIN | 4.9 | 00000 |
| 25 | 18:02:33.552 | lsp-app-02 | 24732 | adjust | SELECT balance FROM accounts WHERE acct\_no = '7710-03110' | 12138.91 | 3.5 | 00000 |
| 26 | 18:02:34.312 | lsp-app-02 | 24732 | adjust | UPDATE accounts SET balance = 12522.79 WHERE acct\_no = '7710-03110' | UPDATE 1 | 2.9 | 00000 |
| 27 | 18:02:34.352 | lsp-app-02 | 24732 | adjust | INSERT INTO ledger\_entries (acct\_no, amount, kind, entered\_by) VALUES ('7710-03110', 383.88, 'CHARGEBACK\_REV', 'E-1093') | INSERT 0 1 | 6.0 | 00000 |
| 28 | 18:02:34.402 | lsp-app-02 | 24732 | adjust | COMMIT | COMMIT | 2.5 | 00000 |
| 29 | 18:02:40.201 | lsp-app-02 | 24732 | adjust | BEGIN | BEGIN | 1.6 | 00000 |
| 30 | 18:02:40.241 | lsp-app-02 | 24732 | adjust | SELECT balance FROM accounts WHERE acct\_no = '7710-01388' | 47470.88 | 6.4 | 00000 |
| 31 | 18:02:41.425 | lsp-app-02 | 24732 | adjust | UPDATE accounts SET balance = 47632.41 WHERE acct\_no = '7710-01388' | UPDATE 1 | 6.4 | 00000 |
| 32 | 18:02:41.465 | lsp-app-02 | 24732 | adjust | INSERT INTO ledger\_entries (acct\_no, amount, kind, entered\_by) VALUES ('7710-01388', 161.53, 'CHARGEBACK\_REV', 'E-1093') | INSERT 0 1 | 2.5 | 00000 |
| 33 | 18:02:41.515 | lsp-app-02 | 24732 | adjust | COMMIT | COMMIT | 1.2 | 00000 |
| 34 | 18:02:46.220 | lsp-app-02 | 23775 | payout | BEGIN ISOLATION LEVEL REPEATABLE READ | BEGIN | 2.0 | 00000 |
| 35 | 18:02:46.260 | lsp-app-02 | 23775 | payout | SELECT min\_combined FROM merchants WHERE merchant\_id = 'M-20231' | 15000.00 | 4.5 | 00000 |
| 36 | 18:02:46.863 | lsp-app-02 | 23775 | payout | SELECT acct\_no, balance FROM accounts WHERE merchant\_id = 'M-20231' ORDER BY acct\_no | 7710-02440=87799.29; 7710-02441=37620.00 | 5.9 | 00000 |
| 37 | 18:02:46.937 | lsp-app-02 | 23775 | payout | UPDATE accounts SET balance = balance - 20199.94 WHERE acct\_no = '7710-02440' | UPDATE 1 | 3.2 | 00000 |
| 38 | 18:02:46.986 | lsp-app-02 | 23775 | payout | INSERT INTO payouts VALUES ('PO-884216', 'M-20231', '7710-02440', 20199.94, 'PAID', '2026-08-14') | INSERT 0 1 | 3.5 | 00000 |
| 39 | 18:02:47.021 | lsp-app-02 | 23775 | payout | COMMIT | COMMIT | 5.1 | 00000 |
| 40 | 18:02:53.073 | lsp-app-02 | 29326 | payout | BEGIN ISOLATION LEVEL REPEATABLE READ | BEGIN | 5.5 | 00000 |
| 41 | 18:02:53.118 | lsp-app-02 | 29326 | payout | SELECT min\_combined FROM merchants WHERE merchant\_id = 'M-20476' | 2000.00 | 3.8 | 00000 |
| 42 | 18:02:53.645 | lsp-app-02 | 29326 | payout | SELECT acct\_no, balance FROM accounts WHERE merchant\_id = 'M-20476' ORDER BY acct\_no | 7710-05344=14917.47 | 5.9 | 00000 |
| 43 | 18:02:53.759 | lsp-app-02 | 29326 | payout | UPDATE accounts SET balance = balance - 1260.67 WHERE acct\_no = '7710-05344' | UPDATE 1 | 2.7 | 00000 |
| 44 | 18:02:53.797 | lsp-app-02 | 29326 | payout | INSERT INTO payouts VALUES ('PO-884219', 'M-20476', '7710-05344', 1260.67, 'PAID', '2026-08-14') | INSERT 0 1 | 5.2 | 00000 |
| 45 | 18:02:53.833 | lsp-app-02 | 29326 | payout | COMMIT | COMMIT | 0.9 | 00000 |
| 46 | 18:03:00.389 | lsp-app-02 | 22472 | payout | BEGIN ISOLATION LEVEL REPEATABLE READ | BEGIN | 3.4 | 00000 |
| 47 | 18:03:00.431 | lsp-app-02 | 22472 | payout | SELECT min\_combined FROM merchants WHERE merchant\_id = 'M-20290' | 4000.00 | 1.5 | 00000 |
| 48 | 18:03:01.418 | lsp-app-02 | 22472 | payout | SELECT acct\_no, balance FROM accounts WHERE merchant\_id = 'M-20290' ORDER BY acct\_no | 7710-03015=33535.47 | 5.2 | 00000 |
| 49 | 18:03:01.529 | lsp-app-02 | 22472 | payout | UPDATE accounts SET balance = balance - 1889.38 WHERE acct\_no = '7710-03015' | UPDATE 1 | 5.2 | 00000 |
| 50 | 18:03:01.567 | lsp-app-02 | 22472 | payout | INSERT INTO payouts VALUES ('PO-884221', 'M-20290', '7710-03015', 1889.38, 'PAID', '2026-08-14') | INSERT 0 1 | 3.2 | 00000 |
| 51 | 18:03:01.606 | lsp-app-02 | 22472 | payout | COMMIT | COMMIT | 3.1 | 00000 |
| 52 | 18:03:06.031 | lsp-app-02 | 22517 | feepost | BEGIN | BEGIN | 2.5 | 00000 |
| 53 | 18:03:06.090 | lsp-app-02 | 22517 | feepost | SELECT balance FROM accounts WHERE acct\_no = '7710-02441' | 37620.00 | 4.4 | 00000 |
| 54 | 18:03:06.144 | lsp-app-02 | 22517 | feepost | UPDATE accounts SET balance = 37523.17 WHERE acct\_no = '7710-02441' | UPDATE 1 | 4.6 | 00000 |
| 55 | 18:03:06.184 | lsp-app-02 | 22517 | feepost | INSERT INTO ledger\_entries (acct\_no, amount, kind, entered\_by) VALUES ('7710-02441', -96.83, 'MONTHLY\_FEE', 'batch') | INSERT 0 1 | 1.2 | 00000 |
| 56 | 18:03:06.234 | lsp-app-02 | 22517 | feepost | COMMIT | COMMIT | 2.0 | 00000 |
| 57 | 18:03:09.084 | lsp-app-01 | 2406 | payout | BEGIN ISOLATION LEVEL REPEATABLE READ | BEGIN | 0.7 | 00000 |
| 58 | 18:03:09.119 | lsp-app-01 | 2406 | payout | SELECT min\_combined FROM merchants WHERE merchant\_id = 'M-20204' | 10000.00 | 6.4 | 00000 |
| 59 | 18:03:09.850 | lsp-app-01 | 2406 | payout | SELECT acct\_no, balance FROM accounts WHERE merchant\_id = 'M-20204' ORDER BY acct\_no | 7710-02216=64426.57 | 4.2 | 00000 |

… (618 more rows in the original file)

## quiz3\_and\_entry\_poll.xlsx

[Open the file](inputs/quiz3_and_entry_poll.xlsx) · Excel workbook, 7 KB

**Sheet: Quiz 3**

| Quiz 3, October 8, 2026. 21 learners. Number choosing each answer; the right answer is in column G |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Item | Question | A | B | C | D | Right answer | Share right |
| 1 | After ROLLBACK, which changes made since BEGIN remain? | All: 0 | Only the first: 1 | None: 20 | Only committed ones in other tables: 0 | C | 0.9524 |
| 2 | With autocommit on and no BEGIN, how long does one UPDATE’s transaction last? | Until COMMIT: 2 | That one statement: 18 | Until the window closes: 0 | There is no transaction: 1 | B | 0.8571 |
| 3 | Two operations conflict when they are in different transactions, touch the same item, and | both are reads: 0 | at least one is a write: 19 | both are writes: 2 | they run at the same second: 0 | B | 0.9048 |
| 4 | r1(x) r2(x) w1(x) w2(x). How many conflicting pairs? | 1: 1 | 2: 4 | 3: 15 | 4: 1 | C | 0.7143 |
| 5 | For item 4, the precedence graph is | T1 to T2 only: 3 | T2 to T1 only: 1 | a cycle: 16 | no edges: 1 | C | 0.7619 |
| 6 | A graph with a cycle tells you that the schedule | will raise an error: 4 | matches no serial order: 15 | deadlocks: 1 | lost data: 1 | B | 0.7143 |
| 7 | w1(x) c1 r2(x) c2. Which edge? | T1 to T2: 20 | T2 to T1: 0 | both: 0 | none: 1 | A | 0.9524 |
| 8 | One account starts at 500. T1 adds 100 and T2 takes 50, in either serial order. The result is | 450: 0 | 550: 20 | 600: 0 | cannot tell: 1 | B | 0.9524 |

**Sheet: Entry poll**

| Entry poll on isolation, October 8, 2026, before the topic was taught. 21 learners. Agree or disagree, ungraded |   |   |   |   |
|---|---|---|---|---|
| Item | Statement | Agree | Disagree | Not sure |
| 1 | At Repeatable Read, rows I have read cannot be changed by anyone else until I finish. | 15 | 2 | 4 |
| 2 | A transaction’s view of the data is fixed at the moment it says BEGIN. | 17 | 1 | 3 |
| 3 | A higher isolation level is always the safer choice. | 18 | 1 | 2 |
| 4 | If the database returns a serialization error, data has been damaged. | 11 | 4 | 6 |
| 5 | A serialization error means the work was not done and should be run again. | 6 | 7 | 8 |
| 6 | If two transactions update different rows, they cannot interfere with each other. | 16 | 3 | 2 |
| 7 | A COMMIT that succeeds means the business rule was respected. | 14 | 4 | 3 |
| 8 | Writing SET balance = balance - 50 is safer than writing in a figure I worked out from an earlier SELECT. | 10 | 5 | 6 |

## session\_log\_LSM-01.xlsx

[Open the file](inputs/session_log_LSM-01.xlsx) · Excel workbook, 7 KB

**Sheet: Session log**

| CIST 2247 LSM-01 session log, kept by Anita Watson. Last entry Friday, October 9, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Session | Date | Published topic | What we did or will do | Status | Present | Notes |
| 1 | 2026-08-18 | Course start; lab server accounts; SQL review | As published | Taught | 21 | Everyone logged in by 6:40. |
| 2 | 2026-08-20 | Joins | As published | Taught | 21 |   |
| 3 | 2026-08-25 | Outer joins and NULL | As published | Taught | 20 |   |
| 4 | 2026-08-27 | Grouping and HAVING | As published | Taught | 21 | HW1 out. |
| 5 | 2026-09-01 | Subqueries and CTEs | As published | Taught | 19 |   |
| 6 | 2026-09-03 | Window functions 1 | As published | Taught | 20 |   |
| 7 | 2026-09-08 | Window functions 2 | As published | Taught | 21 | HW1 in. |
| 8 | 2026-09-10 | Table design and keys | As published | Taught | 21 | Quiz 1. HW2 out. |
| 9 | 2026-09-15 | Constraints | As published | Taught | 21 | Column and row CHECKs only. |
| 10 | 2026-09-17 | Ledger tables; money types | As published | Taught | 20 |   |
| 11 | 2026-09-22 | Review | As published | Taught | 21 | HW2 in. |
| 12 | 2026-09-24 | Test 1 | As published | Taught | 21 | HW3 out. |
| 13 | 2026-09-29 | Transactions: BEGIN, COMMIT, ROLLBACK, autocommit | As published | Taught | 21 | Quiz 2. First time with two psql windows. Slow, about 20 minutes to get everyone in step. Several sat too long and the server dropped them. |
| 14 | 2026-10-01 | Schedules, conflicts, precedence graphs | Schedules and conflicts only | Part taught | 20 | Web terminal down until 6:50. Graphs not reached. |
| 15 | 2026-10-06 | Isolation levels and anomalies | Nothing | Cancelled |   | Campus closed at 3:00, power out. HW3 taken by upload on October 8 instead. |
| 16 | 2026-10-08 | Snapshots and Repeatable Read; error 40001 | Precedence graphs (rest of session 14). Quiz 3. Entry poll on isolation. | Taught | 21 | Quiz and poll results are in their own file. |
| 17 | 2026-10-13 | Row locks: SELECT ... FOR UPDATE | Isolation levels and anomalies; Read Committed | Planned |   | From the sessions 15 to 17 handout, parts 1 and 2. |
| 18 | 2026-10-15 | Deadlock and lock order; Serializable | Snapshots and Repeatable Read; error 40001, roll back and run again | Planned |   | Handout part 3. |
| 19 | 2026-10-20 | Query plans 1 | Row locks: SELECT ... FOR UPDATE | Planned |   | Handout part 4. |
| 20 | 2026-10-22 | Query plans 2; choosing an index | Query plans 1 | Planned |   | Guest from Luckie Street is booked for October 22 and 27, so these two stay put. |
| 21 | 2026-10-27 | Stored functions 1 (PL/pgSQL) | Query plans 2; choosing an index | Planned |   | Same guest. |
|   | 2026-10-29 | No class, month-end close | No class |   |   |   |
|   | 2026-11-03 | No class, month-end close | No class |   |   |   |
| 22 | 2026-11-05 | Stored functions 2; triggers | Deadlock and lock order; Serializable | Planned |   | Moved here from October 15. |
| 23 | 2026-11-10 | Roles and privileges | Stored functions (one session, PL/pgSQL basics) | Planned |   | Triggers dropped. Roles becomes a reading. |
| 24 | 2026-11-12 | Review | Review | Planned |   |   |
| 25 | 2026-11-17 | Test 2 | Test 2 | Planned |   | Date fixed, room and proctor booked. |
| 26 | 2026-11-19 | Partitioning and archiving | As published | Planned |   |   |
| 27 | 2026-12-01 | Backup and recovery | As published | Planned |   |   |
| 28 | 2026-12-03 | Review | As published | Planned |   |   |

## trace\_readme.txt

[Open the file](inputs/trace_readme.txt) · text, 2 KB

```
ledger_trace_20260814_1802-1814.csv
Driver trace, production ledger, Friday 14 August 2026
Exported 18 August 2026 for IR-2026-031

The trace is written by the database driver on each application host. One row
per statement. Rows are sorted by ts.

line       row number in this export
ts         when the host sent the statement, by that host's own clock
host       application host, lsp-app-01 or lsp-app-02
pid        database connection. Connections are pooled, so one pid carries many
           transactions, one after another. A transaction runs from BEGIN to
           COMMIT or ROLLBACK on one pid.
service    payout   approves and posts merchant payouts
           adjust   chargeback reversals keyed by staff
           feepost  monthly fees
           refund   cardholder refunds
           report   payout report
           recon    end-of-window check of balances and ledger entries
statement  the SQL with its values filled in
result     what came back. Columns are joined with "=", rows with ";". A result
           of more than five rows is shown as a row count and the total of its
           amount column.
ms         time from sending the statement to getting the answer
sqlstate   00000 is success

Notes
- The payout service makes a call to the risk vendor between its first and
  second SELECT. The call is not in the trace.
- The payout service approves a request when the merchant's combined balance
  less the request is at or above min_combined, and the paying account covers
  it. The check is in the service, not in SQL. A declined request is recorded
  with status DECLINED and moves no money.
- Payouts are kept in the payouts table only. They do not make a row in
  ledger_entries, so recon's two figures differ by the day's payouts.
- Where a service sends BEGIN with no isolation level, it gets the database
  default.
- OPS-5521, closed 17 August: clock on lsp-app-02 was 2.4 seconds ahead of
  lsp-app-01 and the database server. It had drifted since the 9 August
  maintenance. Set right the same evening. This export has not been adjusted.
```
