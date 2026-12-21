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
