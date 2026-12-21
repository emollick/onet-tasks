# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HW4\_handout.docx

[Open the file](output/HW4_handout.docx) · Word document, 48 KB

#### Homework 4: When two transactions meet

CIST 2247, section LSM-01, Fall 2026. Proctor Creek Technical College

| **Released**                     | **Due**                       | **Points** | **Planned time**                    |
|----------------------------------|-------------------------------|------------|-------------------------------------|
| Tuesday, October 20, after class | Thursday, November 5, 5:30 pm | 100        | 4 hours 35 minutes, set-up included |

These dates replace the ones in the August syllabus. Your extended shifts start on October 29 and run up to the day before this is due, so plan to finish by Wednesday, October 28. Marked work comes back on Thursday, November 12.

##### Why this homework

On the evening of August 14, four records in a payments ledger came out wrong, although no server failed. You will work out from the trace what happened to each one, reproduce one of them on the lab server, and test four proposed changes to see what each would really do. You will use what we covered in sessions 13 to 19. It works toward these course outcomes:

- CLO2, constraints that protect the data

- CLO4, put interleaved operations in order and draw the precedence graph

- CLO5, predict what a transaction sees at Read Committed and at Repeatable Read

- CLO6, choose a fix for a concurrency fault and show by test that it works

- CLO8, explain a fault in writing to someone who does not write SQL

| **Part of the homework**                                       | **Points** | **Minutes**          |
|----------------------------------------------------------------|------------|----------------------|
| Set-up                                                         | none       | 15                   |
| Problem 1. The reversal that disappeared                       | 14         | 33                   |
| Problem 2. Two payouts that should not both have been approved | 20         | 53                   |
| Problem 3. Reproduce it in the lab                             | 24         | 76                   |
| Problem 4. The payout that was never made                      | 8          | 13                   |
| Problem 5. The report that disagreed with itself               | 8          | 13                   |
| Problem 6. Four proposed changes                               | 12         | 37                   |
| Problem 7. Tell the director                                   | 14         | 35                   |
| **Total**                                                      | **100**    | **275 (4 h 35 min)** |

##### About the records

The amounts, clock times, SQL and error codes are the recorded ones. The names and numbers of merchants, accounts, payouts and servers are invented, and one column has been left out of the ledger entries. If you were working that evening, please do not put real names of merchants, accounts or colleagues in what you hand in. The homework is about what the software did.

##### What you need to know first

Keep the handout for sessions 15 to 17 beside you. The points below add to it, and the first one corrects it.

- **When the snapshot is taken.** The sessions 15 to 17 handout says that at Repeatable Read the snapshot is taken “when the transaction starts”. In PostgreSQL it is taken by the first statement after BEGIN that reads or changes data. BEGIN alone does not take it. Use this rule in every answer.

- **Phantoms in PostgreSQL.** The table of levels in that handout shows the least that the SQL standard asks for. PostgreSQL does more: at Repeatable Read every SELECT uses the same snapshot, so phantoms do not happen either.

- **Graphs with snapshots.** A SELECT at Repeatable Read returns the data as it was when the snapshot was taken. When you draw a graph, place each Repeatable Read SELECT at the time of its snapshot, even if it ran later. Writes stay at the time they ran.

- **One more anomaly, write skew.** Two transactions read the same rows and check a rule that covers all of them. Each then changes a different row. Either change alone respects the rule, but the two together break it.

- **BEGIN with no level.** In the trace, BEGIN with no level means Read Committed, because that was the default on that server. On the lab server your login has a different default, Repeatable Read. So in the lab, always type the level after BEGIN.

- **Two clocks.** Each row of the trace was stamped by the server that sent it. The clock on server cedar was 2.4 seconds ahead of the database. The clock on server birch was right. To get database time, take 2.400 seconds off every cedar time and leave birch times alone.

- **The approval check.** The payout service adds up all of a merchant’s accounts and takes off the payout asked for. It approves if the result is at or above the merchant’s combined minimum and the paying account has enough in it. The check is in the service, so you will not see it in the SQL. A declined payout is recorded as DECLINED and moves no money.

##### Set-up (15 minutes, no points)

**Step 1.** Copy hw4_load.sql to your work folder. Open the web terminal with two windows side by side. The left one is Window A and the right one is Window B.

**Step 2.** Paste these four lines in Window A. Then paste them in Window B, with B in place of A in the first line.

> \set PROMPT1 'A%x\> '  
> \set VERBOSITY verbose  
> SET statement_timeout = '10min';  
> SET idle_in_transaction_session_timeout = '10min';

The first line makes the prompt show which window you are in. The second makes errors show their code. The last two give you time to move between windows. Without them the server stops any statement that waits 20 seconds, and disconnects a window that leaves a transaction open for 60 seconds. They last until you close the window.

**Step 3.** In Window A only, type the line below. You should see a table of five accounts, with 31250.00 and 28400.00 for Tamarack Music Hall, and 0 payouts. Running it again puts everything back to the start.

> \i hw4_load.sql

###### If something goes wrong

| **What you see**                                    | **What it means**                                         | **What to do**                                                                                 |
|-----------------------------------------------------|-----------------------------------------------------------|------------------------------------------------------------------------------------------------|
| The prompt is A\*\> or B\*\>                        | A transaction is open in that window.                     | Nothing. This is normal in the middle of a run.                                                |
| The prompt is A!\> or B!\>                          | The open transaction has failed.                          | In Run 3 this is expected. Anywhere else, type ROLLBACK; and start the run again.              |
| A window does not answer                            | It is waiting for a row that the other window has locked. | Go to the other window and do its next step.                                                   |
| “connection … was lost” or “terminating connection” | The server closed that window’s connection.               | Press Enter until you have a prompt. Paste the four settings lines again. Start the run again. |
| “canceling statement due to statement timeout”      | The settings lines are missing in that window.            | Type ROLLBACK;, paste the settings lines, and start the run again.                             |
| “too many connections”                              | More than two windows are open.                           | Close the extra one.                                                                           |

Whatever happens, running \i hw4_load.sql in Window A gives you a clean start. Lab help is there Monday to Thursday, 1:00 to 8:00 pm, and not at weekends. The server restarts on Sunday, November 1, between 6:00 and 8:00 am.

##### Problem 1. The reversal that disappeared (14 points, 33 minutes)

Account A-9415 belongs to Larkspur Florist. T1 is the adjustment service, adding a chargeback reversal of \$1,275.00. T2 is the fee service, taking a monthly fee of \$312.75. Both ran at Read Committed. The rows are printed in the order of their recorded times.

[TABLE]

Row H took 1,691.9 milliseconds to come back. Every other row took less than 10.

**a.** (6 points, 20 minutes) Put the ten rows in order by database time. Hand in the row letters in order, with the database time for each cedar row.

**b.** (3 points, 5 minutes) What should the balance have been after both transactions? What was it? How far apart are they? Show your working.

**c.** (5 points, 8 minutes) In two to four sentences, name the anomaly, say what row H was doing for 1,691.9 milliseconds, and say why that wait did not save the reversal.

##### Problem 2. Two payouts that should not both have been approved (20 points, 53 minutes)

Tamarack Music Hall has an operating account, A-8301, and a deferred account, A-8302. Its combined minimum is \$35,000.00. Three payouts were asked for within seconds of each other: T1 for \$18,900.00, T2 for \$9,400.00 and T3 for \$16,300.00. T1 and T3 were approved, and T2 was declined.

[TABLE]

**a.** (7 points, 30 minutes) Put the 17 rows in order by database time. Hand in the row letters in order, with the database time for each cedar row.

**b.** (3 points, 5 minutes) Start from the balances in row C. Show that T1 alone passes the approval check, and that T3 alone passes it. Then show what the two together leave, and how far that is from the minimum.

**c.** (5 points, 10 minutes) Make the precedence graph for T1, T2 and T3. Write op for the operating account and df for the deferred account. You may type the edges as a list. For each edge give one conflicting pair, for example “T1 to T2: w1(op) before r2(op)”. Leave out the reads of min_combined and the rows added to payouts. Say whether there is a cycle and what that tells you.

**d.** (5 points, 8 minutes) T2 and T3 both said BEGIN before T1 committed. T2 saw T1’s new balance and T3 did not. In two to four sentences, explain why. Use times from part a.

##### Problem 3. Reproduce it in the lab (24 points, 76 minutes)

Window A plays T1 and Window B plays T3. T2 is left out. You are also the payout service: after each balance check, do the approval sum yourself before you go on. The lab tables have the same columns as the ones in the trace, with hw4\_ in front of the name.

###### Steps for Runs 1 and 2

[TABLE]

**Approve lines**, if the payout passes your sum:

> UPDATE hw4_accounts SET balance = balance - 16300.00 WHERE acct_no = 'A-8302';  
> INSERT INTO hw4_payouts VALUES ('PAY-7013', 'MX-611', 'A-8302', 16300.00,  
> 'PAID', '2026-08-14');  
> COMMIT;

**Decline lines**, if it does not:

> INSERT INTO hw4_payouts VALUES ('PAY-7013', 'MX-611', 'A-8302', 16300.00,  
> 'DECLINED', '2026-08-14');  
> COMMIT;

**a.** (6 points, 25 minutes) **Run 1, as it happened.** Do steps 1 to 8 as printed. Hand in your output from steps 6 and 8, and your approval sum for step 7.

**b.** (4 points, 15 minutes) **Run 2, Read Committed.** Do steps 1 to 8 again, but in steps 2 and 3 type BEGIN ISOLATION LEVEL READ COMMITTED; in place of the BEGIN line shown. Change nothing else. Hand in the same three things.

**c.** (4 points, 8 minutes) In two to four sentences, name the anomaly that Run 1 shows, and say why Window B made a different decision in Run 2. Would Read Committed still have been safe if Window B had done step 6 just before step 5?

**d.** (2 points, 5 minutes) One of the proposed changes, Change B, is to lock the balance check so that a second payout has to wait for the first. This is how it was first written. Type it in Window A, outside any transaction. Hand in the error, and say in one sentence what PostgreSQL will not do.

> SELECT sum(balance) FROM hw4_accounts WHERE merchant_id = 'MX-611' FOR UPDATE;

**e.** (4 points, 15 minutes) **Run 3, row locks.** This run locks the rows first and leaves the adding up to you. Both windows are at Repeatable Read. Hand in Window B’s output from steps 6 to 8, Window A’s from step 10, and your approval sum for step 9.

[TABLE]

**f.** (4 points, 8 minutes) In two to four sentences, say why Window B got an error after its wait, and why its second attempt reached the right decision.

##### Problem 4. The payout that was never made (8 points, 13 minutes)

Quillfeather Books asked for a payout of \$6,480.00 from account A-6207. Its combined minimum is \$8,000.00. T1 is the payout service and T2 is the fee service. These rows are **already in database time and in order**.

[TABLE]

Row G took 523.3 milliseconds to come back, and its code was 40001. At 18:13:40 a check compared the balances with the ledger entries. For A-6207 both said \$22,215.00. For A-6208 both said \$4,905.00.

**a.** (5 points, 8 minutes) One explanation of this record is: “The fee overwrote the payout, and the 40001 shows that data was damaged.” In two to four sentences, say what happened instead and what the payout service should have done next. Use the trace and the 18:13:40 figures.

**b.** (3 points, 5 minutes) Suppose the payout had been run again from BEGIN straight after row J. Would it have been approved? What would the merchant’s combined balance have been? Show your working.

##### Problem 5. The report that disagreed with itself (8 points, 13 minutes)

The payout report runs two SELECTs in one transaction at Read Committed. The first makes the header, and the second makes the detail list. These events are **already in database time and in order**.

| **Database time** | **What happened**                | **Payouts** | **Amount**   |
|-------------------|----------------------------------|-------------|--------------|
| 18:11:16.250      | The report reads its header      | 208         | \$676,050.29 |
| 18:11:17.670      | Payout PAY-7046 commits          | 1           | \$3,115.40   |
| 18:11:22.393      | Payout PAY-7047 commits          | 1           | \$7,860.00   |
| 18:11:25.300      | The report reads its detail list | 210         | \$687,025.69 |
| 18:11:26.470      | Payout PAY-7048 commits          | 1           | \$1,940.25   |

**a.** (3 points, 5 minutes) Which payouts make up the whole difference between the header and the detail list? Show that the amounts agree to the cent.

**b.** (5 points, 8 minutes) In two to four sentences, name the anomaly, say why PAY-7048 is in neither the header nor the list, and say what the header and the list would each have shown at Repeatable Read in PostgreSQL.

##### Problem 6. Four proposed changes (12 points, 37 minutes)

Four changes have been proposed to stop this happening again.

| **Change** | **What it would do**                                                                                                                                              |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A          | Make Repeatable Read the default level. This reaches every service that sends BEGIN with no level.                                                                |
| B          | Lock the balance check with FOR UPDATE. You have tested this in Problem 3, so there is nothing more to do on it here.                                             |
| C          | When a payout gets a 40001, catch the error inside the database and do the balance check and the update again, up to three times, without ending the transaction. |
| D          | Add CHECK (balance \>= 0) to the accounts table.                                                                                                                  |

**a.** (6 points, 16 minutes) Someone says: “Change A would have prevented all four.” Test that claim. Copy this table and fill it in. Under it, say in one or two sentences what would have happened to the Larkspur fee under Change A, and what the fee service would then have to do.

| **Record**                            | **Level it ran at that evening** | **Would Change A have prevented it? (yes or no)** | **Your evidence, in one line** |
|---------------------------------------|----------------------------------|---------------------------------------------------|--------------------------------|
| Larkspur, the lost reversal (T2)      |                                  |                                                   |                                |
| Tamarack, the two payouts             |                                  |                                                   |                                |
| Quillfeather, the missing payout (T1) |                                  |                                                   |                                |
| The payout report                     |                                  |                                                   |                                |

**b.** (3 points, 8 minutes) You saw in Run 3 that a transaction accepts nothing more after a 40001. Change C gets round that with a stored function, which we reach in November. You do not need its code. You only need to know that a function can catch the error and carry on in the same transaction, and that the transaction keeps the same snapshot. In two to four sentences, say what the second and third tries would see in the Quillfeather case, how they would end, and where “try again” has to start from instead.

**c.** (3 points, 13 minutes) Write down the lowest balance that each Tamarack account reached. Would Change D have refused either payout? In two to four sentences, say why a CHECK on one row cannot protect the combined minimum.

##### Problem 7. Tell the director (14 points, 35 minutes)

Write half a page, 150 to 200 words, to the director of merchant operations. The director is responsible for these merchants and does not read SQL. Use the invented merchant names. Use no SQL, no error codes and no names of isolation levels. Cover these three things:

- How two payouts could each be approved correctly and still leave Tamarack Music Hall below its minimum.

- Which of the four records one new database setting would have prevented, and which it would not.

- One thing the director should ask to see tested before any change goes live, and why.

##### What to hand in

Hand in one .docx or .pdf file named hw4_yourlogin, uploaded to the course page by 5:30 pm on Thursday, November 5. Paste output as text, not as screenshots. Label each answer with its problem and part.

| **Problem** | **Hand in**                                                                                                                                                        |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Cover line  | Your name and login. If you used an AI tool to explain an error message, say which message. If you did not, write “AI: none”.                                      |
| 1           | a: row letters in order, with times for cedar rows. b: three figures with working. c: two to four sentences.                                                       |
| 2           | a: row letters in order, with times for cedar rows. b: figures with working. c: list or drawing of edges, and one sentence on the cycle. d: two to four sentences. |
| 3           | a, b and e: pasted output and your approval sum. c and f: two to four sentences. d: the error and one sentence.                                                    |
| 4           | a: two to four sentences. b: yes or no, with working.                                                                                                              |
| 5           | a: payout numbers with working. b: two to four sentences.                                                                                                          |
| 6           | a: the filled table and one or two sentences. b: two to four sentences. c: two balances, yes or no, and two to four sentences.                                     |
| 7           | 150 to 200 words.                                                                                                                                                  |

You may talk about approaches with each other. What you hand in must be your own writing and your own lab output. Late work loses 10 points a day for up to three days, and after that it is not accepted.

## hw4\_instructor.sql

[Open the file](output/hw4_instructor.sql) · SQL code, 24 KB

```
-- ---------------------------------------------------------------------
-- CIST 2247, section LSM-01, Fall 2026.  Homework 4 INSTRUCTOR script.
-- Not for learners: it contains the answers to Problems 3 and 6.
--
-- WHAT IT DOES
--   Runs both sides of every lab run and prints each result.
--     Part 1  the lab answers: Problem 3, parts a, b, d and e
--     Part 2  checks behind the written answers: Problems 1, 2, 4, 5 and 6
--   After each run Window A prints a line that says whether the outcome is
--   the one in the key.
--
-- HOW TO RUN IT (less than a minute, ordinary lab login)
--   1. Put this file and hw4_load.sql in the same work folder.
--   2. Open the web terminal with two new windows side by side.
--   3. Window A:   \set w A
--                  \i hw4_instructor.sql
--   4. Window B:   \set w B
--                  \i hw4_instructor.sql
--   The windows wait for each other. To run it again, repeat steps 3 and 4.
--   If you stop it halfway, close both windows and open new ones first.
--
-- HOW TO READ IT
--   Lines inside  \if :isA  are typed in Window A, lines inside  \if :isB
--   in Window B, from top to bottom. CALL hw4_mark(n) says "I have got this
--   far" and CALL hw4_wait(n) waits for the other window to get that far.
--   They only keep the windows in step. Leave them out if you type by hand.
--   ERROR lines marked "expected" in the output are part of the answer.
-- ---------------------------------------------------------------------

\set ON_ERROR_STOP off
\set VERBOSITY verbose
\set isA false
\set isB false
\if :{?w}
SELECT :'w' = 'A' AS "isA", :'w' = 'B' AS "isB" \gset
\endif
\if :isA
\elif :isB
\else
  \echo 'First say which window this is:  \\set w A   or   \\set w B   then run the script again.'
  \q
\endif

\set QUIET on
\pset footer off
SET statement_timeout = '10min';
SET idle_in_transaction_session_timeout = '10min';
DO $$ BEGIN PERFORM pg_advisory_unlock_all(); END $$;

\if :isA
\i hw4_load.sql
\set QUIET on
SET client_min_messages = warning;
DROP PROCEDURE IF EXISTS hw4_mark(int);
DROP PROCEDURE IF EXISTS hw4_wait(int);
DROP PROCEDURE IF EXISTS hw4_wait_blocked();
DROP PROCEDURE IF EXISTS hw4_reset();
DROP FUNCTION  IF EXISTS hw4_post_payout(text, text, numeric);
DROP TABLE     IF EXISTS hw4_gate;
CREATE TABLE hw4_gate (x int);

CREATE PROCEDURE hw4_mark(n int) LANGUAGE plpgsql AS $$
BEGIN
  PERFORM pg_advisory_lock(hashtext('hw4' || current_user), n);
END $$;

CREATE PROCEDURE hw4_wait(n int) LANGUAGE plpgsql AS $$
BEGIN
  FOR i IN 1..3000 LOOP
    IF EXISTS (SELECT 1 FROM pg_locks
                WHERE locktype = 'advisory' AND granted
                  AND classid::bigint = (hashtext('hw4' || current_user)::bigint & 4294967295)
                  AND objid::bigint = n AND pid <> pg_backend_pid()) THEN
      RETURN;
    END IF;
    PERFORM pg_sleep(0.1);
  END LOOP;
  RAISE EXCEPTION 'The other window did not reach step %. Close both windows and start again.', n;
END $$;

-- waits until the other window is stuck behind a row lock
CREATE PROCEDURE hw4_wait_blocked() LANGUAGE plpgsql AS $$
BEGIN
  FOR i IN 1..300 LOOP
    IF EXISTS (SELECT 1 FROM pg_locks w
                WHERE NOT w.granted AND pg_backend_pid() = ANY (pg_blocking_pids(w.pid))) THEN
      RETURN;
    END IF;
    PERFORM pg_sleep(0.1);
  END LOOP;
  RAISE EXCEPTION 'The other window did not have to wait, and it should have.';
END $$;

CREATE PROCEDURE hw4_reset() LANGUAGE sql AS $$
  DELETE FROM hw4_payouts;
  DELETE FROM hw4_ledger_entries WHERE kind <> 'OPENING';
  UPDATE hw4_accounts a SET balance = e.amount
    FROM hw4_ledger_entries e WHERE e.acct_no = a.acct_no AND e.kind = 'OPENING';
$$;
RESET client_min_messages;
CALL hw4_mark(1);
\else
\echo 'Window B is ready and waiting for Window A.'
-- Window A makes the procedures, so this first wait is written out.
DO $$
BEGIN
  FOR i IN 1..3000 LOOP
    EXIT WHEN EXISTS (SELECT 1 FROM pg_locks
                WHERE locktype = 'advisory' AND granted
                  AND classid::bigint = (hashtext('hw4' || current_user)::bigint & 4294967295)
                  AND objid::bigint = 1 AND pid <> pg_backend_pid());
    PERFORM pg_sleep(0.1);
  END LOOP;
END $$;
CALL hw4_mark(2);
\endif
\if :isA
CALL hw4_wait(2);
\endif
\set QUIET off
\set ECHO queries


-- =====================================================================
-- PART 1.  THE LAB ANSWERS
-- =====================================================================

-- ---------------------------------------------------------------------
-- RUN 1. Problem 3 part a. Both windows at Repeatable Read, as on August 14.
-- ---------------------------------------------------------------------
\echo
\echo 'RUN 1. Problem 3 part a. Both windows at Repeatable Read, as on August 14.'

\if :isA
CALL hw4_reset();
CALL hw4_mark(11);
\endif

\if :isA
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT min_combined FROM hw4_merchants WHERE merchant_id = 'MX-611';
CALL hw4_mark(12);
\endif

\if :isB
CALL hw4_wait(12);
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT min_combined FROM hw4_merchants WHERE merchant_id = 'MX-611';
CALL hw4_mark(13);
\endif

\if :isA
CALL hw4_wait(13);
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no;
\echo '   >> 59,650.00 - 18,900.00 = 40,750.00, which is not below 35,000.00: approve'
UPDATE hw4_accounts SET balance = balance - 18900.00 WHERE acct_no = 'A-8301';
INSERT INTO hw4_payouts VALUES ('PAY-7011', 'MX-611', 'A-8301', 18900.00, 'PAID', '2026-08-14');
COMMIT;
CALL hw4_mark(14);
\endif

\if :isB
CALL hw4_wait(14);
\echo '   >> A has committed. B still sees the old figures.'
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no;
\echo '   >> 59,650.00 - 16,300.00 = 43,350.00, which is not below 35,000.00: approve'
UPDATE hw4_accounts SET balance = balance - 16300.00 WHERE acct_no = 'A-8302';
INSERT INTO hw4_payouts VALUES ('PAY-7013', 'MX-611', 'A-8302', 16300.00, 'PAID', '2026-08-14');
COMMIT;
CALL hw4_mark(15);
\endif

\if :isA
CALL hw4_wait(15);
SELECT 'Run 1' AS run, sum(balance) AS combined,
       CASE WHEN sum(balance) = 24450.00 THEN 'as in the key' ELSE 'NOT AS IN THE KEY' END AS outcome
  FROM hw4_accounts WHERE merchant_id = 'MX-611';
SELECT payout_id, amount, status FROM hw4_payouts ORDER BY payout_id;
CALL hw4_mark(16);
\endif

-- ---------------------------------------------------------------------
-- RUN 2. Problem 3 part b. Same order, both windows at Read Committed.
-- ---------------------------------------------------------------------
\echo
\echo 'RUN 2. Problem 3 part b. Same order, both windows at Read Committed.'

\if :isA
CALL hw4_reset();
CALL hw4_mark(17);
\endif

\if :isA
BEGIN ISOLATION LEVEL READ COMMITTED;
SELECT min_combined FROM hw4_merchants WHERE merchant_id = 'MX-611';
CALL hw4_mark(18);
\endif

\if :isB
CALL hw4_wait(18);
BEGIN ISOLATION LEVEL READ COMMITTED;
SELECT min_combined FROM hw4_merchants WHERE merchant_id = 'MX-611';
CALL hw4_mark(19);
\endif

\if :isA
CALL hw4_wait(19);
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no;
UPDATE hw4_accounts SET balance = balance - 18900.00 WHERE acct_no = 'A-8301';
INSERT INTO hw4_payouts VALUES ('PAY-7011', 'MX-611', 'A-8301', 18900.00, 'PAID', '2026-08-14');
COMMIT;
CALL hw4_mark(20);
\endif

\if :isB
CALL hw4_wait(20);
\echo '   >> This SELECT starts after A''s commit, so it sees the new figure.'
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no;
\echo '   >> 40,750.00 - 16,300.00 = 24,450.00, which is below 35,000.00: decline'
INSERT INTO hw4_payouts VALUES ('PAY-7013', 'MX-611', 'A-8302', 16300.00, 'DECLINED', '2026-08-14');
COMMIT;
CALL hw4_mark(21);
\endif

\if :isA
CALL hw4_wait(21);
SELECT 'Run 2' AS run, sum(balance) AS combined,
       CASE WHEN sum(balance) = 40750.00 THEN 'as in the key' ELSE 'NOT AS IN THE KEY' END AS outcome
  FROM hw4_accounts WHERE merchant_id = 'MX-611';
SELECT payout_id, amount, status FROM hw4_payouts ORDER BY payout_id;
CALL hw4_mark(22);
\endif

-- ---------------------------------------------------------------------
-- CHANGE B AS FIRST WRITTEN. Problem 3 part d. Expected: ERROR 0A000.
-- ---------------------------------------------------------------------
\echo
\echo 'CHANGE B AS FIRST WRITTEN. Problem 3 part d. Expected: ERROR 0A000.'

\if :isA
CALL hw4_reset();
CALL hw4_mark(23);
\endif

\if :isA
SELECT sum(balance) FROM hw4_accounts WHERE merchant_id = 'MX-611' FOR UPDATE;
CALL hw4_mark(24);
\endif

-- ---------------------------------------------------------------------
-- RUN 3. Problem 3 part e. Row locks at Repeatable Read, then run again.
-- Expected in Window B: ERROR 40001, then ERROR 25P02.
-- ---------------------------------------------------------------------
\echo
\echo 'RUN 3. Problem 3 part e. Row locks at Repeatable Read, then run again.'
\echo 'Expected in Window B: ERROR 40001, then ERROR 25P02.'

\if :isA
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT min_combined FROM hw4_merchants WHERE merchant_id = 'MX-611';
CALL hw4_mark(25);
\endif

\if :isB
CALL hw4_wait(25);
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT min_combined FROM hw4_merchants WHERE merchant_id = 'MX-611';
CALL hw4_mark(26);
\endif

\if :isA
CALL hw4_wait(26);
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no
   FOR UPDATE;
CALL hw4_mark(27);
\endif

\if :isB
CALL hw4_wait(27);
\echo '   >> B waits here until A commits, then gets 40001.'
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no
   FOR UPDATE;
\echo '   >> Still inside the same transaction: nothing more is accepted (25P02).'
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no;
ROLLBACK;
CALL hw4_mark(28);
\endif

\if :isA
CALL hw4_wait_blocked();
UPDATE hw4_accounts SET balance = balance - 18900.00 WHERE acct_no = 'A-8301';
INSERT INTO hw4_payouts VALUES ('PAY-7011', 'MX-611', 'A-8301', 18900.00, 'PAID', '2026-08-14');
COMMIT;
CALL hw4_mark(29);
\endif

\if :isB
CALL hw4_wait(29);
\echo '   >> Run again from BEGIN: a new transaction, so a new snapshot.'
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT min_combined FROM hw4_merchants WHERE merchant_id = 'MX-611';
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no
   FOR UPDATE;
\echo '   >> 40,750.00 - 16,300.00 = 24,450.00, which is below 35,000.00: decline'
INSERT INTO hw4_payouts VALUES ('PAY-7013', 'MX-611', 'A-8302', 16300.00, 'DECLINED', '2026-08-14');
COMMIT;
CALL hw4_mark(30);
\endif

\if :isA
CALL hw4_wait(30);
SELECT 'Run 3' AS run, sum(balance) AS combined,
       CASE WHEN sum(balance) = 40750.00 THEN 'as in the key' ELSE 'NOT AS IN THE KEY' END AS outcome
  FROM hw4_accounts WHERE merchant_id = 'MX-611';
SELECT payout_id, amount, status FROM hw4_payouts ORDER BY payout_id;
CALL hw4_mark(31);
\endif


-- =====================================================================
-- PART 2.  CHECKS BEHIND THE WRITTEN ANSWERS
-- =====================================================================

-- ---------------------------------------------------------------------
-- CHECK 1. Problem 2 part d. B says BEGIN before A commits but first reads after.
-- Expected: B sees the NEW balance. The snapshot is taken at the first read, not at BEGIN.
-- ---------------------------------------------------------------------
\echo
\echo 'CHECK 1. Problem 2 part d. B says BEGIN before A commits but first reads after.'
\echo 'Expected: B sees the NEW balance. The snapshot is taken at the first read, not at BEGIN.'

\if :isA
CALL hw4_reset();
CALL hw4_mark(32);
\endif

\if :isA
BEGIN;
LOCK TABLE hw4_gate;   -- holds B back without B having to read anything
UPDATE hw4_accounts SET balance = balance - 18900.00 WHERE acct_no = 'A-8301';
CALL hw4_mark(33);
\endif

\if :isB
CALL hw4_wait(33);
BEGIN ISOLATION LEVEL REPEATABLE READ;
LOCK TABLE hw4_gate;   -- waits for A's commit; LOCK does not take a snapshot
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no;
COMMIT;
CALL hw4_mark(34);
\endif

\if :isA
CALL hw4_wait_blocked();
COMMIT;
CALL hw4_wait(34);
CALL hw4_mark(35);
\endif

-- ---------------------------------------------------------------------
-- CHECK 2. Problem 1. Larkspur at Read Committed, as on August 14.
-- Expected: balance 14,507.75 against entries of 15,782.75. The reversal is lost.
-- ---------------------------------------------------------------------
\echo
\echo 'CHECK 2. Problem 1. Larkspur at Read Committed, as on August 14.'
\echo 'Expected: balance 14,507.75 against entries of 15,782.75. The reversal is lost.'

\if :isA
CALL hw4_reset();
CALL hw4_mark(36);
\endif

\if :isA
BEGIN ISOLATION LEVEL READ COMMITTED;
SELECT balance FROM hw4_accounts WHERE acct_no = 'A-9415';
CALL hw4_mark(37);
\endif

\if :isB
CALL hw4_wait(37);
BEGIN ISOLATION LEVEL READ COMMITTED;
SELECT balance FROM hw4_accounts WHERE acct_no = 'A-9415';
CALL hw4_mark(38);
\endif

\if :isA
CALL hw4_wait(38);
UPDATE hw4_accounts SET balance = 16095.50 WHERE acct_no = 'A-9415';
INSERT INTO hw4_ledger_entries (acct_no, amount, kind) VALUES ('A-9415', 1275.00, 'CHARGEBACK_REV');
CALL hw4_mark(39);
\endif

\if :isB
CALL hw4_wait(39);
\echo '   >> B waits here for A''s row lock.'
UPDATE hw4_accounts SET balance = 14507.75 WHERE acct_no = 'A-9415';
INSERT INTO hw4_ledger_entries (acct_no, amount, kind) VALUES ('A-9415', -312.75, 'MONTHLY_FEE');
COMMIT;
CALL hw4_mark(40);
\endif

\if :isA
CALL hw4_wait_blocked();
COMMIT;
CALL hw4_wait(40);
SELECT 'Check 2' AS run, a.balance, (SELECT sum(amount) FROM hw4_ledger_entries e WHERE e.acct_no = a.acct_no) AS entries,
       CASE WHEN a.balance = 14507.75 THEN 'as in the key' ELSE 'NOT AS IN THE KEY' END AS outcome
  FROM hw4_accounts a WHERE acct_no = 'A-9415';
CALL hw4_mark(41);
\endif

-- ---------------------------------------------------------------------
-- CHECK 3. Problem 6 part a. Larkspur with Change A (Repeatable Read).
-- Expected: B gets 40001. The reversal is kept, but the fee is NOT posted until it is run again.
-- ---------------------------------------------------------------------
\echo
\echo 'CHECK 3. Problem 6 part a. Larkspur with Change A (Repeatable Read).'
\echo 'Expected: B gets 40001. The reversal is kept, but the fee is NOT posted until it is run again.'

\if :isA
CALL hw4_reset();
CALL hw4_mark(42);
\endif

\if :isA
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT balance FROM hw4_accounts WHERE acct_no = 'A-9415';
CALL hw4_mark(43);
\endif

\if :isB
CALL hw4_wait(43);
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT balance FROM hw4_accounts WHERE acct_no = 'A-9415';
CALL hw4_mark(44);
\endif

\if :isA
CALL hw4_wait(44);
UPDATE hw4_accounts SET balance = 16095.50 WHERE acct_no = 'A-9415';
INSERT INTO hw4_ledger_entries (acct_no, amount, kind) VALUES ('A-9415', 1275.00, 'CHARGEBACK_REV');
CALL hw4_mark(45);
\endif

\if :isB
CALL hw4_wait(45);
\echo '   >> B waits here for A''s row lock.'
UPDATE hw4_accounts SET balance = 14507.75 WHERE acct_no = 'A-9415';
INSERT INTO hw4_ledger_entries (acct_no, amount, kind) VALUES ('A-9415', -312.75, 'MONTHLY_FEE');
COMMIT;
CALL hw4_mark(46);
\endif

\if :isA
CALL hw4_wait_blocked();
COMMIT;
CALL hw4_wait(46);
SELECT 'Check 3' AS run, a.balance, (SELECT sum(amount) FROM hw4_ledger_entries e WHERE e.acct_no = a.acct_no) AS entries,
       CASE WHEN a.balance = 16095.50 THEN 'as in the key' ELSE 'NOT AS IN THE KEY' END AS outcome
  FROM hw4_accounts a WHERE acct_no = 'A-9415';
CALL hw4_mark(47);
\endif

-- ---------------------------------------------------------------------
-- CHECK 4. Problem 4. Quillfeather as on August 14, then run again from BEGIN.
-- Expected: 40001 and nothing posted, then PAID. Combined balance 20,640.00.
-- ---------------------------------------------------------------------
\echo
\echo 'CHECK 4. Problem 4. Quillfeather as on August 14, then run again from BEGIN.'
\echo 'Expected: 40001 and nothing posted, then PAID. Combined balance 20,640.00.'

\if :isA
CALL hw4_reset();
CALL hw4_mark(48);
\endif

\if :isB
CALL hw4_wait(48);
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT min_combined FROM hw4_merchants WHERE merchant_id = 'MX-582';
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-582' ORDER BY acct_no;
CALL hw4_mark(49);
\endif

\if :isA
CALL hw4_wait(49);
BEGIN ISOLATION LEVEL READ COMMITTED;
SELECT balance FROM hw4_accounts WHERE acct_no = 'A-6207';
UPDATE hw4_accounts SET balance = 22215.00 WHERE acct_no = 'A-6207';
INSERT INTO hw4_ledger_entries (acct_no, amount, kind) VALUES ('A-6207', -95.00, 'MONTHLY_FEE');
CALL hw4_mark(50);
\endif

\if :isB
CALL hw4_wait(50);
\echo '   >> B waits here for the fee, then gets 40001.'
UPDATE hw4_accounts SET balance = balance - 6480.00 WHERE acct_no = 'A-6207';
ROLLBACK;
\echo '   >> The step that was missing on August 14: run it again from BEGIN.'
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-582' ORDER BY acct_no;
\echo '   >> 27,120.00 - 6,480.00 = 20,640.00, which is not below 8,000.00: approve'
UPDATE hw4_accounts SET balance = balance - 6480.00 WHERE acct_no = 'A-6207';
INSERT INTO hw4_payouts VALUES ('PAY-7029', 'MX-582', 'A-6207', 6480.00, 'PAID', '2026-08-14');
COMMIT;
CALL hw4_mark(51);
\endif

\if :isA
CALL hw4_wait_blocked();
COMMIT;
CALL hw4_wait(51);
SELECT 'Check 4' AS run, sum(balance) AS combined,
       CASE WHEN sum(balance) = 20640.00 THEN 'as in the key' ELSE 'NOT AS IN THE KEY' END AS outcome
  FROM hw4_accounts WHERE merchant_id = 'MX-582';
CALL hw4_mark(52);
\endif

-- ---------------------------------------------------------------------
-- CHECK 5. Problem 6 part b. Change C: try again inside the same transaction.
-- Expected: 40001 on all three tries, then ERROR P0001, and no payout.
-- ---------------------------------------------------------------------
\echo
\echo 'CHECK 5. Problem 6 part b. Change C: try again inside the same transaction.'
\echo 'Expected: 40001 on all three tries, then ERROR P0001, and no payout.'

\if :isA
CREATE FUNCTION hw4_post_payout(p_merchant text, p_acct text, p_amount numeric)
RETURNS text LANGUAGE plpgsql AS $$
DECLARE
  v_min   numeric;
  v_total numeric;
BEGIN
  FOR attempt IN 1..3 LOOP
    BEGIN
      SELECT min_combined INTO v_min   FROM hw4_merchants WHERE merchant_id = p_merchant;
      SELECT sum(balance) INTO v_total FROM hw4_accounts  WHERE merchant_id = p_merchant;
      RAISE NOTICE 'try %: combined balance seen is %', attempt, v_total;
      IF v_total - p_amount < v_min THEN
        RETURN 'DECLINED';
      END IF;
      UPDATE hw4_accounts SET balance = balance - p_amount WHERE acct_no = p_acct;
      RETURN 'PAID';
    EXCEPTION WHEN serialization_failure THEN
      RAISE NOTICE 'try % got 40001', attempt;   -- the two NOTICE lines are added so that you can see it
      PERFORM pg_sleep(0.1);
    END;
  END LOOP;
  RAISE EXCEPTION 'payout not posted after 3 attempts';
END $$;
CALL hw4_reset();
BEGIN ISOLATION LEVEL READ COMMITTED;
UPDATE hw4_accounts SET balance = 22215.00 WHERE acct_no = 'A-6207';
CALL hw4_mark(53);
\endif

\if :isB
CALL hw4_wait(53);
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT hw4_post_payout('MX-582', 'A-6207', 6480.00);
ROLLBACK;
CALL hw4_mark(54);
\endif

\if :isA
CALL hw4_wait_blocked();
COMMIT;
CALL hw4_wait(54);
SELECT 'Check 5' AS run, sum(balance) AS combined,
       CASE WHEN sum(balance) = 27120.00 THEN 'as in the key' ELSE 'NOT AS IN THE KEY' END AS outcome
  FROM hw4_accounts WHERE merchant_id = 'MX-582';
CALL hw4_mark(55);
\endif

-- ---------------------------------------------------------------------
-- CHECK 6. Problem 6 part c. Change D: CHECK (balance >= 0), then Run 1 again.
-- Expected: the constraint is accepted and refuses nothing. Combined balance 24,450.00 again.
-- ---------------------------------------------------------------------
\echo
\echo 'CHECK 6. Problem 6 part c. Change D: CHECK (balance >= 0), then Run 1 again.'
\echo 'Expected: the constraint is accepted and refuses nothing. Combined balance 24,450.00 again.'

\if :isA
CALL hw4_reset();
ALTER TABLE hw4_accounts
  ADD CONSTRAINT balance_not_negative CHECK (balance >= 0);
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no;
CALL hw4_mark(56);
\endif

\if :isB
CALL hw4_wait(56);
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no;
CALL hw4_mark(57);
\endif

\if :isA
CALL hw4_wait(57);
UPDATE hw4_accounts SET balance = balance - 18900.00 WHERE acct_no = 'A-8301';
INSERT INTO hw4_payouts VALUES ('PAY-7011', 'MX-611', 'A-8301', 18900.00, 'PAID', '2026-08-14');
COMMIT;
CALL hw4_mark(58);
\endif

\if :isB
CALL hw4_wait(58);
UPDATE hw4_accounts SET balance = balance - 16300.00 WHERE acct_no = 'A-8302';
INSERT INTO hw4_payouts VALUES ('PAY-7013', 'MX-611', 'A-8302', 16300.00, 'PAID', '2026-08-14');
COMMIT;
CALL hw4_mark(59);
\endif

\if :isA
CALL hw4_wait(59);
SELECT 'Check 6' AS run, sum(balance) AS combined,
       CASE WHEN sum(balance) = 24450.00 THEN 'as in the key' ELSE 'NOT AS IN THE KEY' END AS outcome
  FROM hw4_accounts WHERE merchant_id = 'MX-611';
SELECT acct_no, balance FROM hw4_accounts
 WHERE merchant_id = 'MX-611' ORDER BY acct_no;
ALTER TABLE hw4_accounts DROP CONSTRAINT balance_not_negative;
CALL hw4_mark(60);
\endif

-- ---------------------------------------------------------------------
-- CHECK 7. Problem 5. The report at Read Committed, on an empty payouts table.
-- Expected: the header counts 0 payouts and the detail lists 2.
-- ---------------------------------------------------------------------
\echo
\echo 'CHECK 7. Problem 5. The report at Read Committed, on an empty payouts table.'
\echo 'Expected: the header counts 0 payouts and the detail lists 2.'

\if :isA
CALL hw4_reset();
CALL hw4_mark(61);
\endif

\if :isA
BEGIN ISOLATION LEVEL READ COMMITTED;
SELECT count(*), sum(amount) FROM hw4_payouts WHERE status = 'PAID';   -- header
CALL hw4_mark(62);
\endif

\if :isB
CALL hw4_wait(62);
INSERT INTO hw4_payouts VALUES ('PAY-7046', 'MX-582', 'A-6207', 3115.40, 'PAID', '2026-08-14');
INSERT INTO hw4_payouts VALUES ('PAY-7047', 'MX-582', 'A-6207', 7860.00, 'PAID', '2026-08-14');
CALL hw4_mark(63);
\endif

\if :isA
CALL hw4_wait(63);
SELECT payout_id, amount FROM hw4_payouts WHERE status = 'PAID' ORDER BY payout_id;   -- detail
COMMIT;
CALL hw4_mark(64);
\endif

-- ---------------------------------------------------------------------
-- CHECK 8. Problems 5 and 6 part a. The same report at Repeatable Read.
-- Expected: the header counts 0 and the detail lists 0. The two agree.
-- ---------------------------------------------------------------------
\echo
\echo 'CHECK 8. Problems 5 and 6 part a. The same report at Repeatable Read.'
\echo 'Expected: the header counts 0 and the detail lists 0. The two agree.'

\if :isA
CALL hw4_reset();
CALL hw4_mark(65);
\endif

\if :isA
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT count(*), sum(amount) FROM hw4_payouts WHERE status = 'PAID';   -- header
CALL hw4_mark(66);
\endif

\if :isB
CALL hw4_wait(66);
INSERT INTO hw4_payouts VALUES ('PAY-7046', 'MX-582', 'A-6207', 3115.40, 'PAID', '2026-08-14');
INSERT INTO hw4_payouts VALUES ('PAY-7047', 'MX-582', 'A-6207', 7860.00, 'PAID', '2026-08-14');
CALL hw4_mark(67);
\endif

\if :isA
CALL hw4_wait(67);
SELECT payout_id, amount FROM hw4_payouts WHERE status = 'PAID' ORDER BY payout_id;   -- detail
COMMIT;
CALL hw4_mark(68);
\endif

-- ---------------------------------------------------------------------
-- Tidy up. Tables go back to the start; the extra objects are removed.
-- ---------------------------------------------------------------------
\set ECHO none
\set QUIET on
\if :isB
CALL hw4_wait(68);
CALL hw4_mark(900);
DO $$ BEGIN PERFORM pg_sleep(1.5); PERFORM pg_advisory_unlock_all(); END $$;
\else
CALL hw4_wait(900);
CALL hw4_reset();
DROP PROCEDURE hw4_mark(int);
DROP PROCEDURE hw4_wait(int);
DROP PROCEDURE hw4_wait_blocked();
DROP PROCEDURE hw4_reset();
DROP FUNCTION  hw4_post_payout(text, text, numeric);
DROP TABLE     hw4_gate;
DO $$ BEGIN PERFORM pg_advisory_unlock_all(); END $$;
\endif
\unset w
\set VERBOSITY default
\pset footer on
RESET statement_timeout;
RESET idle_in_transaction_session_timeout;
\set QUIET off
\echo
\echo 'Instructor script finished in this window.'
```

## HW4\_instructor\_key.docx

[Open the file](output/HW4_instructor_key.docx) · Word document, 155 KB

#### Homework 4 instructor key: When two transactions meet

CIST 2247, section LSM-01, Fall 2026. **Instructors only. Do not post or forward to learners:** it holds the answers, and it links the invented names to real ones.

| **Released**                     | **Due**                       | **Return marked by**                             | **Points** | **Planned time**   |
|----------------------------------|-------------------------------|--------------------------------------------------|------------|--------------------|
| Tuesday, October 20, after class | Thursday, November 5, 5:30 pm | Thursday, November 12 (last class before Test 2) | 100        | 4 hours 35 minutes |

##### Answers at a glance

| **Part** | **Points** | **Minutes** | **Short answer**                                                                                |
|----------|------------|-------------|-------------------------------------------------------------------------------------------------|
| 1a       | 6          | 20          | A B E F C D H G I J                                                                             |
| 1b       | 3          | 5           | Should be 15,782.75. Was 14,507.75. Short by 1,275.00                                           |
| 1c       | 5          | 8           | Lost update. T2 waited for T1’s row lock, then wrote a figure worked out before the reversal    |
| 2a       | 7          | 30          | A B L M C D E F G H I J K N O P Q                                                               |
| 2b       | 3          | 5           | 40,750.00 passes. 43,350.00 passes. Both leave 24,450.00, which is 10,550.00 below              |
| 2c       | 5          | 10          | T1 to T2, T2 to T3, T1 to T3, T3 to T1. There is a cycle                                        |
| 2d       | 5          | 8           | T3’s first SELECT ran before T1 committed, and T2’s ran after                                   |
| 3a       | 6          | 25          | B sees 31,250.00 and approves. Combined 24,450.00                                               |
| 3b       | 4          | 15          | B sees 12,350.00 and declines. Combined 40,750.00                                               |
| 3c       | 4          | 8           | Write skew. At Read Committed each statement sees the latest commits. Not safe if B reads first |
| 3d       | 2          | 5           | 0A000: FOR UPDATE is not allowed with aggregate functions                                       |
| 3e       | 4          | 15          | 40001, then 25P02, then 12,350.00 and decline. Combined 40,750.00                               |
| 3f       | 4          | 8           | A locked row had changed since B’s snapshot. A new BEGIN gives a new snapshot                   |
| 4a       | 5          | 8           | Nothing was overwritten. The payout was refused and should have been run again from BEGIN       |
| 4b       | 3          | 5           | Approved. Combined balance 20,640.00                                                            |
| 5a       | 3          | 5           | PAY-7046 and PAY-7047: 3,115.40 + 7,860.00 = 10,975.40                                          |
| 5b       | 5          | 8           | Phantom. PAY-7048 committed after the list was read. Both would show 208 and 676,050.29         |
| 6a       | 6          | 16          | Larkspur yes, Tamarack no, Quillfeather no, report yes                                          |
| 6b       | 3          | 8           | Every try sees the same old snapshot and fails. Start again from BEGIN                          |
| 6c       | 3          | 13          | 12,350.00 and 12,100.00. Refuses nothing. The rule covers two rows                              |
| 7        | 14         | 35          | See the scheme                                                                                  |

##### How to mark

- Give whole points only. The points in each table add up to the part.

- Follow errors through. If a wrong figure from one part is used correctly in a later part, give the later points.

- Accept any wording that says the same thing. The worked answers are fuller than you should expect.

- Mark from the evidence in the handout. Some learners were working that evening, and some may have heard the headline that Repeatable Read would have prevented everything. Give no points for that claim on its own, and take none off if they raise it and test it.

- Learners were taught the snapshot rule on October 15 from a handout that says the snapshot is taken “when the transaction starts”. Homework 4 corrects this on its first page, so mark to the corrected rule. Correct the mistake in your comment without being hard on it.

- If a learner writes a real merchant, account or colleague’s name, cross it out, take no points off, and do not repeat it in your comment.

- Late work loses 10 points a day for up to three days (November 6, 7 and 8). After that it is not accepted.

##### The evidence, with trace line numbers

The homework gives a different account from incident review IR-2026-031 in several places. This table lets you and Luckie Street check why. Line numbers refer to the production trace. “Corrected” means 2.4 seconds have been taken off times from lsp-app-02, whose clock was ahead (OPS-5521, in the trace notes).

| **Record**                  | **What the review says**                                                    | **What the trace shows**                                                                                                                                                                                           | **Lines**               |
|-----------------------------|-----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| 1\. Tamarack (Cabbagetown)  | The payouts did not overlap. Read Committed returned old data.              | Corrected, the second payout began at 18:05:41.420, and the first committed at 18:05:42.200. They overlapped. All payouts begin with ISOLATION LEVEL REPEATABLE READ. This is write skew, which that level allows. | 190, 196, 201 to 206    |
| 2\. Larkspur (Old Fourth)   | Lost update at Read Committed.                                              | Agreed. The fee’s UPDATE waited 1,691.9 ms, until the adjustment committed, and then wrote over it.                                                                                                                | 80 to 94                |
| 3\. Quillfeather (Westview) | Lost update. The fee overwrote the payout.                                  | Nothing was overwritten. The payout was refused with 40001, rolled back, and not run again. At 18:13:40 balances and ledger entries agree.                                                                         | 368 to 379, 644, 645    |
| 4\. Payout report           | Two payouts explain 9,800.25. The other 1,175.15 is put down to fee timing. | Corrected, the payouts between header and list are PO-884304 (3,115.40) and PO-884305 (7,860.00). They make the whole 10,975.40. PO-884307 committed after the list was read.                                      | 509, 511, 522, 528, 529 |

All four changes were run against these figures on PostgreSQL 16.15 set up with the learner login settings. Production is 16.3 and the lab is 16.4. hw4_instructor.sql repeats every test on the lab server.

##### Problem 1. The reversal that disappeared (14 points)

###### 1a. Order the rows (6 points, 20 minutes)

**A, B, E, F, C, D, H, G, I, J.** Cedar rows in database time: E 18:03:39.100, F 18:03:39.150, H 18:03:40.220, I 18:03:42.000, J 18:03:42.050.

| **Points** | **Earned for**                                                                              |
|------------|---------------------------------------------------------------------------------------------|
| 3          | The five cedar times, each 2.400 seconds earlier. Take off 1 for each wrong time, down to 0 |
| 3          | The order. Take off 1 for each row out of place, down to 0                                  |

**Part credit and what to watch for.** If the order is A B C D E F G H I J, the learner sorted by recorded time. Give 0 for the order, and the points for any cedar times that are right.

###### 1b. The figures (3 points, 5 minutes)

Should be 14,820.50 + 1,275.00 − 312.75 = **15,782.75**. Was **14,507.75**. The difference is **1,275.00**, the whole reversal.

| **Points** | **Earned for**         |
|------------|------------------------|
| 1          | 15,782.75 with working |
| 1          | 14,507.75              |
| 1          | 1,275.00               |

###### 1c. The anomaly and the wait (5 points, 8 minutes)

This is a lost update. T1 had changed the row at 18:03:39.720 and still held its lock, so row H waited from 18:03:40.220 until T1 committed at 18:03:41.910. But T2 had already worked out 14,507.75 from the balance it read at 18:03:39.150, before the reversal. When the wait ended it wrote that fixed figure over 16,095.50.

| **Points** | **Earned for**                                                                               |
|------------|----------------------------------------------------------------------------------------------|
| 1          | Names a lost update                                                                          |
| 2          | Row H was waiting for T1’s row lock, until T1 committed                                      |
| 2          | The figure written came from a read made before the reversal, so waiting could not change it |

**Part credit and what to watch for.** “It was slow” or “the server was busy” earns nothing for the wait. A learner may suggest SET balance = balance - 312.75. That is right, and worth praise, though it earns no extra points. The refund at trace lines 276 to 282 had to wait for a fee in the same way that evening, was written in that form, and came out right.

##### Problem 2. Two payouts that should not both have been approved (20 points)

###### 2a. Order the rows (7 points, 30 minutes)

**A, B, L, M, C, D, E, F, G, H, I, J, K, N, O, P, Q.** Only rows L to Q are from cedar: L 18:05:41.420, M 18:05:41.470, N 18:05:42.840, O 18:05:42.950, P 18:05:43.000, Q 18:05:43.080.

| **Points** | **Earned for**                                                      |
|------------|---------------------------------------------------------------------|
| 3          | The six cedar times. Take off 1 for each wrong time, down to 0      |
| 2          | L and M come after B and before C, so before T1 commits (row G)     |
| 2          | N comes after T1’s commit and T2’s, and the other rows are in order |

**Part credit and what to watch for.** If L to Q are left at the end, the learner did not correct the clock, or worked out the times and did not use them. Give the time points only. This is the mistake that makes the payouts look as if they did not overlap.

###### 2b. The figures (3 points, 5 minutes)

31,250.00 + 28,400.00 = 59,650.00. T1 alone: 59,650.00 − 18,900.00 = **40,750.00**, at or above 35,000.00. T3 alone: 59,650.00 − 16,300.00 = **43,350.00**, at or above 35,000.00. Both: 59,650.00 − 18,900.00 − 16,300.00 = **24,450.00**, which is **10,550.00** below the minimum. Each paying account had enough in it (31,250.00 and 28,400.00).

| **Points** | **Earned for**                   |
|------------|----------------------------------|
| 1          | T1 alone passes, with the figure |
| 1          | T3 alone passes, with the figure |
| 1          | 24,450.00 and 10,550.00          |

###### 2c. The precedence graph (5 points, 10 minutes)

(picture: Precedence graph with three nodes. Edges run from T1 to T2, from T2 to T3 and from T1 to T3. A fourth edge, in red, runs from T3 back to T1, because T3 read the operating account as of its snapshot before T1 wrote it. T1 and T3 therefore form a cycle.)

T3 read both accounts in row N at 18:05:42.840, but it saw its snapshot from row M, 18:05:41.470. So its reads are placed there, before T1’s write in row D. There is a cycle, T1 to T3 and back, so the schedule matches no serial order. If the payouts had run one after the other, in either order, the second would have been declined.

| **Points** | **Earned for**                                      |
|------------|-----------------------------------------------------|
| 1          | T1 to T3: r1(df) before w3(df)                      |
| 2          | T3 to T1: r3(op), as of the snapshot, before w1(op) |
| 1          | T1 to T2 and T2 to T3, each with a pair             |
| 1          | There is a cycle, so no serial order matches        |

**Part credit and what to watch for.** A learner who places row N at the time it ran gets no T3 to T1 edge and finds no cycle. Give the two points for the other edges, and 1 more if they say “no cycle, so serializable”, for 3 of 5. The longer cycle T1, T2, T3, T1 is also right. “A cycle means a deadlock” or “an error” loses the last point.

###### 2d. Why T2 saw the new balance and T3 did not (5 points, 8 minutes)

At Repeatable Read, PostgreSQL takes the snapshot at the first statement that reads or changes data, not at BEGIN. T3’s first SELECT was at 18:05:41.470, before T1 committed at 18:05:42.200, so T3 saw the old balances for the rest of its life. T2 said BEGIN at 18:05:42.000, also before the commit, but its first SELECT was at 18:05:42.460. Its snapshot includes T1’s payout.

| **Points** | **Earned for**                                                          |
|------------|-------------------------------------------------------------------------|
| 2          | The first statement that reads takes the snapshot, not BEGIN            |
| 2          | Sets both first SELECTs (41.470 and 42.460) against the commit (42.200) |
| 1          | T3 keeps that snapshot, so its later SELECT still shows 31,250.00       |

**Part credit and what to watch for.** “T3 began earlier” with nothing about the first SELECT earns 1. If snapshots had been taken at BEGIN, T2 would have seen the old balance too. That is a good comment to write back. Check 1 in the instructor script shows the rule working.

##### Problem 3. Reproduce it in the lab (24 points)

Expected output, copied from a run of the handout’s steps. Layout may differ a little. The LOCATION lines under errors do not matter.

###### 3a. Run 1, as it happened (6 points, 25 minutes)

> Step 6, Window B Step 8, Window A  
> acct_no \| balance combined  
> ---------+---------- ----------  
> A-8301 \| 31250.00 24450.00  
> A-8302 \| 28400.00  
> payout_id \| amount \| status  
> -----------+----------+--------  
> PAY-7011 \| 18900.00 \| PAID  
> PAY-7013 \| 16300.00 \| PAID

Sum for step 7: 59,650.00 − 16,300.00 = 43,350.00, at or above 35,000.00, so approve.

| **Points** | **Earned for**                                         |
|------------|--------------------------------------------------------|
| 2          | Step 6 output: B still sees 31,250.00 after A’s commit |
| 2          | The approval sum, and the decision to approve          |
| 2          | Step 8 output: 24,450.00 with two PAID rows            |

**Part credit and what to watch for.** If B saw 12,350.00, the learner probably ran step 3 after step 5, or did not type the level. Give up to 3 for a sum and final output that fit what they saw.

###### 3b. Run 2, Read Committed (4 points, 15 minutes)

> Step 6, Window B Step 8, Window A  
> acct_no \| balance combined  
> ---------+---------- ----------  
> A-8301 \| 12350.00 40750.00  
> A-8302 \| 28400.00  
> payout_id \| amount \| status  
> -----------+----------+----------  
> PAY-7011 \| 18900.00 \| PAID  
> PAY-7013 \| 16300.00 \| DECLINED

Sum for step 7: 40,750.00 − 16,300.00 = 24,450.00, below 35,000.00, so decline.

| **Points** | **Earned for**                                |
|------------|-----------------------------------------------|
| 1          | B sees 12,350.00 and 28,400.00                |
| 1          | The approval sum, and the decision to decline |
| 2          | 40,750.00 with one PAID and one DECLINED row  |

**Part credit and what to watch for.** Output the same as Run 1 means that the level was not changed in step 3. A plain BEGIN on a learner login is Repeatable Read. Give 1, and say so in the comment.

###### 3c. Why the decisions differ (4 points, 8 minutes)

Run 1 shows write skew. At Read Committed, each statement sees what was committed when that statement started. B’s balance check ran after A’s commit, so it saw 12,350.00 and the payout failed the check. It would not have been safe with step 6 before step 5: B would have seen the old balances, and both payouts would have been approved. Read Committed gave the right answer because of the timing.

| **Points** | **Earned for**                                                                |
|------------|-------------------------------------------------------------------------------|
| 1          | Names write skew                                                              |
| 2          | At Read Committed each statement sees the latest commits, so B saw A’s payout |
| 1          | Not safe if B checks first, with a reason                                     |

**Part credit and what to watch for.** Most of the class agreed in the October 8 poll that a higher level is always safer (18 of 21). A learner who now concludes that Read Committed is always safer has made the opposite mistake. Withhold the last point.

###### 3d. Change B as first written (2 points, 5 minutes)

> ERROR: 0A000: FOR UPDATE is not allowed with aggregate functions

PostgreSQL will not lock rows in a query that returns a total. FOR UPDATE locks the rows a query returns, and a sum is not one of the table’s rows.

| **Points** | **Earned for**                                                                    |
|------------|-----------------------------------------------------------------------------------|
| 1          | The error                                                                         |
| 1          | A sentence saying that it will not combine FOR UPDATE with a sum, or with a total |

###### 3e. Run 3, row locks (4 points, 15 minutes)

> Step 6, Window B: ERROR: 40001: could not serialize access due to concurrent update  
> Step 7, Window B: ERROR: 25P02: current transaction is aborted, commands ignored  
> until end of transaction block  
> Step 8, Window B: A-8301 \| 12350.00  
> A-8302 \| 28400.00  
> Step 10, Window A: combined 40750.00; PAY-7011 PAID, PAY-7013 DECLINED

Sum for step 9: 40,750.00 − 16,300.00 = 24,450.00, below 35,000.00, so decline.

| **Points** | **Earned for**                                            |
|------------|-----------------------------------------------------------|
| 1          | 40001 in step 6                                           |
| 1          | 25P02 in step 7                                           |
| 1          | 12,350.00 in step 8, the sum, and the decision to decline |
| 1          | 40,750.00 in step 10                                      |

**Part credit and what to watch for.** If step 6 shows a statement timeout (57014), the learner left out the settings lines. Give the points for whatever else is there.

###### 3f. Why the error, and why the second attempt worked (4 points, 8 minutes)

B had to wait because A had locked the rows. While B waited, A changed the operating account and committed. B’s snapshot was older than that change, and at Repeatable Read PostgreSQL will not lock a row that has changed since the snapshot, so it stopped B with 40001. After ROLLBACK, the new BEGIN led to a new snapshot that included A’s payout. The sum was then done on the true balances.

| **Points** | **Earned for**                                                               |
|------------|------------------------------------------------------------------------------|
| 2          | The row had been changed and committed since B’s snapshot                    |
| 2          | The new transaction took a new snapshot, so the check used the true balances |

**Part credit and what to watch for.** “The lock stopped it” alone earns 1. The lock made B wait, and the level turned the wait into an error.

##### Problem 4. The payout that was never made (8 points)

###### 4a. What really happened (5 points, 8 minutes)

Nothing was overwritten. The payout’s snapshot was taken at 18:08:42.200. The fee changed the same row and committed at 18:08:43.580. When the payout’s UPDATE had finished waiting, PostgreSQL refused it with 40001, because the row had changed since the snapshot. The payout wrote nothing. The balances and the ledger entries agree (22,215.00 and 4,905.00), so no data was damaged. The service should have rolled back and run the payout again from BEGIN.

| **Points** | **Earned for**                                                        |
|------------|-----------------------------------------------------------------------|
| 2          | Nothing was overwritten or damaged, shown by the figures that agree   |
| 1          | The update was refused because the row had changed since the snapshot |
| 2          | Roll back, then run the whole transaction again from BEGIN            |

**Part credit and what to watch for.** “Run the UPDATE again” without a new transaction earns 1 of the last 2. In the poll 11 of 21 thought a serialization error means damage, and only 6 knew that the work should be run again.

###### 4b. If it had been run again (3 points, 5 minutes)

22,215.00 + 4,905.00 = 27,120.00. Then 27,120.00 − 6,480.00 = **20,640.00**, at or above 8,000.00, and A-6207 covers 6,480.00. It would have been **approved**, leaving 20,640.00 combined.

| **Points** | **Earned for**                                   |
|------------|--------------------------------------------------|
| 1          | Starts from 22,215.00, the balance after the fee |
| 1          | 20,640.00                                        |
| 1          | Approved, because that is at or above 8,000.00   |

**Part credit and what to watch for.** Starting from 22,310.00 gives 20,735.00. Give 2.

##### Problem 5. The report that disagreed with itself (8 points)

###### 5a. Which payouts (3 points, 5 minutes)

687,025.69 − 676,050.29 = **10,975.40**, and 210 − 208 = 2 payouts. **PAY-7046 and PAY-7047**: 3,115.40 + 7,860.00 = 10,975.40. Nothing is left over.

| **Points** | **Earned for**              |
|------------|-----------------------------|
| 1          | 10,975.40                   |
| 1          | Names PAY-7046 and PAY-7047 |
| 1          | The sum agrees to the cent  |

###### 5b. The anomaly (5 points, 8 minutes)

These are phantoms: the same search found two more rows the second time. PAY-7048 committed at 18:11:26.470, after the list had been read at 18:11:25.300, so neither SELECT could see it. At Repeatable Read both SELECTs would have used the snapshot taken at the header, and both would have shown 208 payouts and \$676,050.29.

| **Points** | **Earned for**                                             |
|------------|------------------------------------------------------------|
| 1          | Names phantoms                                             |
| 1          | PAY-7048 committed after both SELECTs                      |
| 2          | At Repeatable Read both show 208 and 676,050.29            |
| 1          | Because both use one snapshot, the one taken at the header |

**Part credit and what to watch for.** A learner using the table in the sessions 15 to 17 handout may say that Repeatable Read still allows phantoms. The homework says otherwise for PostgreSQL. Give 2 for the rest. “Both show 210” earns 1 of the 2 for agreeing with each other.

##### Problem 6. Four proposed changes (12 points)

###### 6a. Change A (6 points, 16 minutes)

| **Record**   | **Level it ran at** | **Prevented?** | **Evidence**                                                                                      |
|--------------|---------------------|----------------|---------------------------------------------------------------------------------------------------|
| Larkspur     | Read Committed      | Yes            | T1 changed the row after T2’s snapshot, so T2’s UPDATE (row H) would have been refused with 40001 |
| Tamarack     | Repeatable Read     | No             | Every BEGIN in Problem 2 already names the level. Run 1 gives 24,450.00 at that level             |
| Quillfeather | Repeatable Read     | No             | Row A already names the level. The 40001 comes from that level                                    |
| Report       | Read Committed      | Yes            | One snapshot for both SELECTs: 208 and 676,050.29 in each                                         |

The Larkspur fee would have been refused, so the reversal would be safe but the \$312.75 would not have been taken. The fee service would have to roll back and run again from BEGIN, reading the new balance: 16,095.50 − 312.75 = 15,782.75.

| **Points** | **Earned for**                                                                 |
|------------|--------------------------------------------------------------------------------|
| 4          | One for each record, when the level, the answer and the evidence are all right |
| 1          | The fee would be refused, and not posted                                       |
| 1          | The fee service has to run it again from BEGIN                                 |

**Part credit and what to watch for.** For a record with the right level and answer and no evidence, give the point if evidence for it appears elsewhere in the homework. “Yes” for Quillfeather is the commonest slip to expect.

###### 6b. Change C (3 points, 8 minutes)

The second and third tries would be in the same transaction, so they would see the same snapshot: 22,310.00, the balance before the fee. Each would be refused with 40001 again, and after the third the function gives up and the payout is still not made. “Try again” has to start from a new BEGIN, outside the function.

| **Points** | **Earned for**                                           |
|------------|----------------------------------------------------------|
| 1          | Every try sees the same old balance                      |
| 1          | Every try fails the same way, and the payout is not made |
| 1          | It must start again from BEGIN, in a new transaction     |

**Part credit and what to watch for.** Learners have not been taught stored functions and should not be marked on them. Check 5 in the instructor script runs the real function: three 40001s, then “payout not posted after 3 attempts” (P0001).

###### 6c. Change D (3 points, 13 minutes)

The lowest balances were **12,350.00** in A-8301 and **12,100.00** in A-8302 (28,400.00 − 16,300.00). Neither is below zero, so Change D would have refused neither payout. A CHECK looks at one row at a time. The combined minimum is about the total of two rows, and when either row is checked, nothing tells the constraint what the other holds.

| **Points** | **Earned for**                                           |
|------------|----------------------------------------------------------|
| 1          | 12,350.00 and 12,100.00                                  |
| 1          | No payout refused, because neither balance is below zero |
| 1          | A row CHECK sees one row, and the rule covers two        |

**Part credit and what to watch for.** A learner may say Change D is still worth having as a guard against a plain overdraft. That is fair.

##### Problem 7. Tell the director (14 points, 35 minutes)

| **Points** | **Earned for**                                                                                                                                                           |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4          | **Tamarack.** Both payouts started from the same total (1). Each was fine alone (1). Together they broke the minimum (1). Says by how much, or gives the two payouts (1) |
| 4          | **The setting.** One point for each record placed right: it would have prevented Larkspur and the report, and not Tamarack or Quillfeather                               |
| 3          | **What to ask for.** A test the director could really ask to see (2), with the reason in business terms (1)                                                              |
| 3          | **The reader.** No SQL, error codes or level names (1). 150 to 200 words (1). Clear to someone who knows merchants and not databases (1)                                 |

**Part credit and what to watch for.** Any sensible test earns the 2 points: two payouts for one merchant sent at the same moment, a payout that is refused and then goes through on the second try, or the four August records replayed. “Test it thoroughly” earns 0 of 2. Allow 140 to 220 words before taking the length point.

###### Model answer

> On August 14 two payouts for Tamarack Music Hall, \$18,900.00 and \$16,300.00, were checked at almost the same moment. Each check looked at the same starting total of \$59,650.00, and each payout alone would have left enough. Neither check knew about the other. Together they left \$24,450.00, which is \$10,550.00 below the minimum.
>
> A new database setting has been proposed. It would have prevented two of the four problems: the Larkspur Florist reversal that was written over, and the payout report whose header and list disagreed. It would not have prevented the other two. Payouts were already using that setting when Tamarack went below its minimum. The Quillfeather Books payout was safely refused because a fee reached the account first, and nothing tried it again. No money was lost, but the merchant was not paid.
>
> Before any change goes live, please ask to see two payouts for one merchant sent at the same moment. One should be paid. The other should be checked again against the new balance and declined if it no longer fits. That would show that the minimum holds on a busy evening.

(186 words)

##### What learners are likely to get wrong

From the entry poll of October 8, taken before the topic was taught. 21 learners.

| **Belief in the poll**                                               | **How many**         | **Where it is tested** |
|----------------------------------------------------------------------|----------------------|------------------------|
| Rows I have read at Repeatable Read cannot be changed by anyone else | 15 agree             | 1c, 3a, 4a             |
| My view of the data is fixed at BEGIN                                | 17 agree             | 2d, 3a                 |
| A higher level is always safer                                       | 18 agree             | 3b, 3c, 6a             |
| A serialization error means damaged data                             | 11 agree, 6 not sure | 4a                     |
| Transactions that change different rows cannot interfere             | 16 agree             | 2c, 3a                 |
| A successful COMMIT means the business rule was kept                 | 14 agree             | 2b, 3a, 6c             |

##### The instructor script

hw4_instructor.sql plays both windows. Part 1 runs the answers to 3a, 3b, 3d and 3e. Part 2 runs eight checks behind 1, 2d, 4, 5 and 6, including Change C’s real function and Change D’s constraint. It takes less than a minute and prints “as in the key” after each run that ends in a balance. The start of the file says how to run it. It needs two new windows on an ordinary lab login.

##### What was left for later

- **Deadlock.** It is taught on November 5, the day this homework is due, so it goes into Homework 5 (released November 17).

- **The code of Change C.** Stored functions are taught on November 10. Problem 6b covers the idea without the code.

##### Planned time against the department figures

| **Work**                             | **Standard**       | **In this homework**                                | **Minutes** |
|--------------------------------------|--------------------|-----------------------------------------------------|-------------|
| Load a script and check it           | 15                 | Set-up                                              | 15          |
| Put a trace excerpt in order         | 10 a transaction   | 1a (2), 2a (3)                                      | 50          |
| Precedence graph                     | 10                 | 2c                                                  | 10          |
| First two-window run                 | 25                 | 3a                                                  | 25          |
| Further runs, something changed      | 15 each            | 3b, 3e                                              | 30          |
| Figure with working                  | 5 each             | 1b, 2b, 4b, 5a, 6c                                  | 25          |
| Explanation of two to four sentences | 8 each             | 1c, 2d, 3c, 3f, 4a, 5b, 6a (counted as two), 6b, 6c | 80          |
| One statement and its error          | no standard figure | 3d (estimate)                                       | 5           |
| Writing for an outside reader        | 35                 | 7                                                   | 35          |
| **Total**                            |                    | **The agreement allows 300**                        | **275**     |

The excerpts in Problems 4 and 5 are printed already in order to stay inside the five hours. Ordering them as well would have added 20 minutes and 40 minutes.

##### Invented names and what they stand for

Agreement C-2026-118, Schedule B4, requires the replacement. Keep this table away from learners.

| **In the homework**              | **In the trace**                                       | **Where**           |
|----------------------------------|--------------------------------------------------------|---------------------|
| Tamarack Music Hall, MX-611      | Cabbagetown Cycle Works, M-20417                       | Problems 2, 3, 6, 7 |
| A-8301 and A-8302                | 7710-04417 and 7710-04418                              | Problems 2, 3, 6    |
| PAY-7011, PAY-7012, PAY-7013     | PO-884242, PO-884245, PO-884244                        | Problems 2, 3       |
| Larkspur Florist, MX-734, A-9415 | Old Fourth Dental Group, M-20388, 7710-03902           | Problems 1, 6, 7    |
| Quillfeather Books, MX-582       | Westview Print & Sign, M-20455                         | Problems 4, 6, 7    |
| A-6207 and A-6208                | 7710-05120 and 7710-05121                              | Problem 4           |
| PAY-7046, PAY-7047, PAY-7048     | PO-884304, PO-884305, PO-884307                        | Problem 5           |
| Servers birch and cedar          | lsp-app-01 and lsp-app-02                              | Problems 1, 2, 4    |
| Problem 1, rows A to J           | Lines 80, 81, 84, 85, 89 to 94                         | Problem 1           |
| Problem 2, rows A to Q           | Lines 190 to 206                                       | Problem 2           |
| Problem 4, rows A to J           | Lines 373, 374, 375, 368, 369, 370, 376, 371, 372, 379 | Problem 4           |

The entered_by column was left out of the learner excerpts and the lab tables, because it identifies who keyed an entry. PAY-7029 appears only in the instructor script, for the Quillfeather payout that was never made. Larkspur’s minimum shows as 0.00 in the lab tables because the trace does not give one.

## hw4\_load.sql

[Open the file](output/hw4_load.sql) · SQL code, 4 KB

```
-- ---------------------------------------------------------------------
-- CIST 2247, section LSM-01, Fall 2026.  Homework 4 load script.
--
-- Run it in Window A with:   \i hw4_load.sql
--
-- It makes four small tables in your own schema and fills them. You can run
-- it again at any time, and it puts everything back to the start.
-- All the tables begin with hw4_, so nothing from earlier homework is touched.
--
-- Names and numbers of merchants, accounts and payouts are invented.
-- ---------------------------------------------------------------------

\set ON_ERROR_STOP off
\set QUIET on

-- End any transaction left open in this window.
SET client_min_messages = error;
ROLLBACK;
SET client_min_messages = warning;

-- If your other window still has a transaction open on these tables, this
-- block disconnects it. Its unfinished work is rolled back by the server.
-- You do not need to read or change this block.
DO $$
DECLARE
  t text;
BEGIN
  PERFORM set_config('lock_timeout', '2s', true);
  FOREACH t IN ARRAY ARRAY['hw4_ledger_entries', 'hw4_payouts', 'hw4_accounts', 'hw4_merchants'] LOOP
    IF to_regclass(t) IS NOT NULL THEN
      EXECUTE format('LOCK TABLE %I IN ACCESS EXCLUSIVE MODE', t);
    END IF;
  END LOOP;
EXCEPTION WHEN lock_not_available THEN
  PERFORM pg_terminate_backend(pid)
     FROM pg_stat_activity
    WHERE usename = current_user
      AND pid <> pg_backend_pid();
  PERFORM pg_sleep(0.5);
  RAISE WARNING 'Your other window had a transaction open, so it was disconnected. Press Enter there until you see a prompt, then paste its settings again (Set-up, step 2).';
END $$;

\set ON_ERROR_STOP on

BEGIN;

DROP TABLE IF EXISTS hw4_ledger_entries, hw4_payouts, hw4_accounts, hw4_merchants;

CREATE TABLE hw4_merchants (
    merchant_id   text          PRIMARY KEY,
    dba_name      text          NOT NULL,
    min_combined  numeric(12,2) NOT NULL DEFAULT 0   -- lowest total allowed across the merchant's accounts
);

CREATE TABLE hw4_accounts (
    acct_no       text          PRIMARY KEY,
    merchant_id   text          NOT NULL REFERENCES hw4_merchants,
    kind          text          NOT NULL CHECK (kind IN ('OPERATING', 'DEFERRED')),
    balance       numeric(12,2) NOT NULL
);

CREATE TABLE hw4_payouts (
    payout_id     text          PRIMARY KEY,
    merchant_id   text          NOT NULL REFERENCES hw4_merchants,
    acct_no       text          NOT NULL REFERENCES hw4_accounts,
    amount        numeric(12,2) NOT NULL CHECK (amount > 0),
    status        text          NOT NULL CHECK (status IN ('PAID', 'DECLINED', 'REVERSED')),
    settle_date   date          NOT NULL
);

CREATE TABLE hw4_ledger_entries (
    entry_id      bigint        GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    acct_no       text          NOT NULL REFERENCES hw4_accounts,
    amount        numeric(12,2) NOT NULL,
    kind          text          NOT NULL             -- OPENING, MONTHLY_FEE, CHARGEBACK_REV
);

INSERT INTO hw4_merchants VALUES
    ('MX-611', 'Tamarack Music Hall', 35000.00),
    ('MX-734', 'Larkspur Florist',        0.00),
    ('MX-582', 'Quillfeather Books',   8000.00);

INSERT INTO hw4_accounts VALUES
    ('A-8301', 'MX-611', 'OPERATING', 31250.00),
    ('A-8302', 'MX-611', 'DEFERRED',  28400.00),
    ('A-9415', 'MX-734', 'OPERATING', 14820.50),
    ('A-6207', 'MX-582', 'OPERATING', 22310.00),
    ('A-6208', 'MX-582', 'DEFERRED',   4905.00);

INSERT INTO hw4_ledger_entries (acct_no, amount, kind)
SELECT acct_no, balance, 'OPENING' FROM hw4_accounts ORDER BY acct_no;

COMMIT;

\set ON_ERROR_STOP off
RESET client_min_messages;

\echo
\echo 'Homework 4 is loaded. Check that you see the five accounts below, and 0 payouts.'
\echo
SELECT m.dba_name, a.merchant_id, a.acct_no, a.kind, a.balance, m.min_combined
  FROM hw4_accounts a JOIN hw4_merchants m USING (merchant_id)
 ORDER BY a.merchant_id, a.acct_no;
SELECT count(*) AS payouts FROM hw4_payouts;
\set QUIET off
```

## Reply\_to\_Karen\_Armstrong.docx

[Open the file](output/Reply_to_Karen_Armstrong.docx) · Word document, 39 KB

#### Homework 4 and what it will say about August 14

**To:** Karen Armstrong **From:** Malia Roberts **Cc:** Kathryn Davis

Karen, Homework 4 is ready. It goes out on Tuesday, October 20, and is due on Thursday, November 5. The figures match what happened on August 14. Two things differ from what you asked. Learners will not conclude that Repeatable Read would have prevented all four discrepancies, because the trace shows it **would have prevented two**. And they will test each of Jose’s four changes instead of showing that each one closes the gap, because as written only Change A closes any of them.

##### What learners will conclude

Repeatable Read is a database setting. It gives each piece of work one fixed view of the data from start to finish.

| **Record**                                 | **What happened**                                                                                      | **Would the setting have prevented it?**                                    |
|--------------------------------------------|--------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| 1\. Cabbagetown, \$10,550.00 below minimum | Two payouts were checked against the same starting total. Each was fine alone. Together they were not. | **No.** Payouts already used this setting.                                  |
| 2\. Old Fourth, \$1,275.00 short           | The fee was worked out before the reversal went in, then written over it.                              | **Yes,** but the fee is then refused and must be run again.                 |
| 3\. Westview, \$6,480.00 not paid          | Nothing was overwritten. The database safely refused the payout, and nothing tried it again.           | **No.** The setting causes these refusals, and there would be more of them. |
| 4\. Payout report, \$10,975.40 apart       | Two payouts landed between the header and the list. They explain the whole difference.                 | **Yes.**                                                                    |

Two details in the trace change the review’s findings. First, the default was Read Committed, as Jose found, but the payout service asks for Repeatable Read itself at the start of every payout (for example lines 190, 201 and 373). Second, the clock on lsp-app-02 was 2.4 seconds ahead that evening (OPS-5521), and the review uses its times as recorded. Once they are corrected, the two Cabbagetown payouts overlapped (trace lines 190 to 206). The report’s two payouts are PO-884304 and PO-884305, which leaves nothing over (lines 508 to 529).

##### For Jose, before the November 9 release

All four changes were tested on PostgreSQL 16 with the August figures. Learners will reach the same results.

- **A, the new default:** worth doing for records 2 and 4. The fee and adjustment services must then be able to run a refused transaction again.

- **B, the lock:** the right idea, but PostgreSQL rejects it as written: “FOR UPDATE is not allowed with aggregate functions”. Locking the account rows first and then adding them up works. At Repeatable Read the second payout is refused, and is declined correctly when run again.

- **C, the retry:** does not work. All three tries share one transaction, so they see the same old balance and fail. The retry has to start a new transaction, from the payout service.

- **D, the constraint:** harmless, but it would have stopped none of the four. No account went below zero.

##### What has to wait

**The deadlock problem** moves to Homework 5, out on November 17. The campus closure on October 6 moved that class to November 5, the day Homework 4 is due. **The code for Change C** also waits, because stored functions are taught on November 10. Homework 4 covers the idea in words.

##### Before learners start

- Amounts and times are real. Names and numbers of merchants, accounts, payouts and servers are invented, as Schedule B requires. Nothing shows who keyed an entry.

- Some times will be 2.4 seconds earlier than in the review. The handout explains why.

- The half page is addressed to “the director of merchant operations”, not to Glenda by name. The four changes are called “proposed”, with no author.

- If Jose sees an error of fact about your systems, please tell me by noon on Tuesday, October 20.

Malia
