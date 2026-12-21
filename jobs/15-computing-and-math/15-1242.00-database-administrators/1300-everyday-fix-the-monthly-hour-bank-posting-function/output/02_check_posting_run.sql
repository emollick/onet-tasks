-- =====================================================================================
-- 02_check_posting_run.sql
-- Checks one monthly hour bank posting against Hour Bank Posting Rules Rev. 6.
--
-- WHEN   Right after each month's posting. First regular use: June work month, July 21, 2026.
-- HOW    psql -q -d <hour bank database> -f 02_check_posting_run.sql
--        (Other SQL clients work too, but show all three result sets, not only the last.)
-- SAFE   Reads only. Nothing in the hb schema is changed. Can be run any time, any number of times.
--
-- WHAT YOU SEE
--   1. One line: PASSED or FAILED, with the run and the totals.
--   2. One line per check. FAIL means a rule was broken. LOOK means the rules were followed
--      but a person should see it; LOOK does not fail the run.
--   3. The members to look at and what is wrong with each. Empty when there are none.
--
-- The checks work each figure out again from the employer reports, the adjustments and the
-- rate table. They do not call post_hour_bank, so a mistake in it will not hide itself.
-- They use the member's plan and closed month as they stand today. An old month checked long
-- after it was posted can show a member whose plan or closed month was changed since.
-- =====================================================================================

BEGIN ISOLATION LEVEL REPEATABLE READ;

-- -------------------------------------------------------------------------------------
-- WHICH MONTH. Leave the quotes empty for the newest posted run.
-- To check an older month put its first day in the quotes, for example '2026-04-01'.
-- -------------------------------------------------------------------------------------
SET LOCAL hb.check_work_month = '';


-- The run being checked. cutoff_end is the first moment after the cutoff (00:00 on the 21st).
CREATE TEMP TABLE chk_run ON COMMIT DROP AS
SELECT r.run_id,
       r.work_month,
       (r.work_month + interval '2 months')::date                         AS coverage_month,
       r.coverage_month                                                   AS coverage_month_on_run,
       (r.work_month - interval '1 month')::date                          AS prev_month,
       r.work_month + interval '1 month' + interval '20 days'             AS cutoff_end,
       r.work_month + interval '20 days'                                  AS prev_cutoff_end
  FROM hb.posting_run r
 WHERE r.status = 'P'
   AND r.work_month = COALESCE(NULLIF(current_setting('hb.check_work_month'), '')::date,
                               (SELECT max(work_month) FROM hb.posting_run WHERE status = 'P'));

CREATE TEMP TABLE chk_list (check_no int PRIMARY KEY, kind text, rule text, what text) ON COMMIT DROP;
INSERT INTO chk_list VALUES
  ( 1, 'FAIL', '2, 3',  'Every report and adjustment that made the cutoff was posted, in the right run'),
  ( 2, 'FAIL', '2, 3',  'Nothing in the run missed the cutoff, is held or replaced, or is for a later month'),
  ( 3, 'FAIL', '4',     'Every member who should have a line has one, new members included'),
  ( 4, 'FAIL', '4',     'No line for a closed account or for anyone with no reason to have one'),
  ( 5, 'FAIL', '4, 5',  'Opening balance is last run''s closing balance, or zero on a first line'),
  ( 6, 'FAIL', '5',     'Work hours equal the member''s hours on all reports in the run'),
  ( 7, 'FAIL', '5',     'Adjustments equal the net of the member''s adjustments in the run'),
  ( 8, 'FAIL', '6, 9',  'Covered or not covered is right'),
  ( 9, 'FAIL', '7, 9',  'Charge is the coverage month''s rate if covered, zero if not'),
  (10, 'FAIL', '8, 9',  'Maximum applied after the charge; over maximum and closing balance are right'),
  (11, 'FAIL', '1, 9',  'Run has the right coverage month, a posted run before it, and rates for every plan'),
  (12, 'LOOK', '4',     'Hours or adjustments came in for a closed account, so they are in nobody''s bank'),
  (13, 'LOOK', '4',     'A member with older lines was restarted at zero (account reopened?)'),
  (14, 'LOOK', '-',     'Bank is below zero');

-- Total hours per member from the source records in this run.
CREATE TEMP TABLE chk_worked ON COMMIT DROP AS
SELECT l.member_id, sum(l.hours) AS hours, count(DISTINCT r.remit_id) AS reports
  FROM chk_run c
  JOIN hb.remittance r      ON r.posted_run_id = c.run_id
  JOIN hb.remittance_line l ON l.remit_id = r.remit_id
 GROUP BY l.member_id;

CREATE TEMP TABLE chk_adjusted ON COMMIT DROP AS
SELECT a.member_id, sum(a.hours) AS hours, count(*) AS adjustments
  FROM chk_run c
  JOIN hb.hour_adjustment a ON a.posted_run_id = c.run_id
 GROUP BY a.member_id;

-- What each member's line should be built from, whether or not the line exists.
CREATE TEMP TABLE chk_expect ON COMMIT DROP AS
SELECT b.*,
       b.opening + b.worked + b.adjusted                                     AS available,
       CASE WHEN b.recent THEN b.monthly_charge ELSE b.initial_hours END     AS needed
  FROM (SELECT m.member_id,
               c.coverage_month,
               p.member_id IS NOT NULL                                       AS had_line,
               w.member_id IS NOT NULL OR a.member_id IS NOT NULL            AS has_activity,
               m.closed_month IS NOT NULL AND m.closed_month <= c.coverage_month AS closed,
               m.closed_month,
               COALESCE(p.closing_hrs, 0)                                    AS opening,
               COALESCE(w.hours, 0)                                          AS worked,
               COALESCE(w.reports, 0)                                        AS reports,
               COALESCE(a.hours, 0)                                          AS adjusted,
               COALESCE(a.adjustments, 0)                                    AS adjustments,
               (SELECT x.monthly_charge FROM hb.plan_rate x
                 WHERE x.plan_code = m.plan_code AND x.effective_month <= c.coverage_month
                 ORDER BY x.effective_month DESC LIMIT 1)                    AS monthly_charge,
               (SELECT x.max_bank FROM hb.plan_rate x
                 WHERE x.plan_code = m.plan_code AND x.effective_month <= c.coverage_month
                 ORDER BY x.effective_month DESC LIMIT 1)                    AS max_bank,
               (SELECT x.initial_hours FROM hb.plan_rate x
                 WHERE x.plan_code = m.plan_code AND x.effective_month <= c.coverage_month
                 ORDER BY x.effective_month DESC LIMIT 1)                    AS initial_hours,
               EXISTS (SELECT 1 FROM hb.v_ledger v
                        WHERE v.member_id = m.member_id AND v.cover_status = 'C'
                          AND v.coverage_month BETWEEN c.coverage_month - interval '12 months'
                                                   AND c.coverage_month - interval '1 month') AS recent
          FROM chk_run c
         CROSS JOIN hb.member m
          LEFT JOIN hb.v_ledger   p ON p.member_id = m.member_id AND p.work_month = c.prev_month
          LEFT JOIN chk_worked    w ON w.member_id = m.member_id
          LEFT JOIN chk_adjusted  a ON a.member_id = m.member_id) b;

CREATE TEMP TABLE chk_line ON COMMIT DROP AS
SELECT l.* FROM chk_run c JOIN hb.hour_bank_ledger l ON l.run_id = c.run_id;

CREATE TEMP TABLE chk_found (check_no int, member_id int, problem text) ON COMMIT DROP;


-- 1  Made the cutoff but was not posted in time
INSERT INTO chk_found
SELECT 1, l.member_id,
       format('Report %s, %s, %s work month, %s hours, accepted %s: %s',
              r.remit_id, e.employer_name, to_char(r.work_month, 'Mon YYYY'), l.hours,
              to_char(r.accepted_at, 'MM/DD/YYYY HH24:MI'),
              CASE WHEN r.posted_run_id IS NULL THEN 'made the cutoff but is not posted'
                   WHEN r.posted_run_id = c.run_id THEN 'made the cutoff for an earlier run but was posted in this one'
                   ELSE 'made the cutoff but is posted under run ' || r.posted_run_id END)
  FROM chk_run c
  JOIN hb.remittance r      ON r.status = 'A' AND r.work_month <= c.work_month AND r.accepted_at < c.cutoff_end
  JOIN hb.employer e        ON e.employer_id = r.employer_id
  JOIN hb.remittance_line l ON l.remit_id = r.remit_id
  LEFT JOIN hb.posting_run p ON p.run_id = r.posted_run_id
 WHERE p.run_id IS NULL
    OR p.status <> 'P'
    OR p.work_month > c.work_month
    OR (p.run_id = c.run_id AND r.work_month <= c.prev_month AND r.accepted_at < c.prev_cutoff_end);

INSERT INTO chk_found
SELECT 1, a.member_id,
       format('Adjustment %s, %s %s, %s work month, entered %s: %s',
              a.adj_id, a.adj_type, a.hours, to_char(a.work_month, 'Mon YYYY'),
              to_char(a.entered_at, 'MM/DD/YYYY HH24:MI'),
              CASE WHEN a.posted_run_id IS NULL THEN 'made the cutoff but is not posted'
                   WHEN a.posted_run_id = c.run_id THEN 'made the cutoff for an earlier run but was posted in this one'
                   ELSE 'made the cutoff but is posted under run ' || a.posted_run_id END)
  FROM chk_run c
  JOIN hb.hour_adjustment a ON a.work_month <= c.work_month AND a.entered_at < c.cutoff_end
  LEFT JOIN hb.posting_run p ON p.run_id = a.posted_run_id
 WHERE p.run_id IS NULL
    OR p.status <> 'P'
    OR p.work_month > c.work_month
    OR (p.run_id = c.run_id AND a.work_month <= c.prev_month AND a.entered_at < c.prev_cutoff_end);

-- 2  In the run but should not be
INSERT INTO chk_found
SELECT 2, l.member_id,
       format('Report %s, %s, %s work month, %s hours: %s',
              r.remit_id, e.employer_name, to_char(r.work_month, 'Mon YYYY'), l.hours,
              CASE WHEN r.status = 'H' THEN 'is held'
                   WHEN r.status = 'X' THEN 'was replaced by a later report'
                   WHEN r.work_month > c.work_month THEN 'is for a later work month'
                   ELSE 'missed the cutoff, accepted ' || to_char(r.accepted_at, 'MM/DD/YYYY HH24:MI') END)
  FROM chk_run c
  JOIN hb.remittance r      ON r.posted_run_id = c.run_id
  JOIN hb.employer e        ON e.employer_id = r.employer_id
  JOIN hb.remittance_line l ON l.remit_id = r.remit_id
 WHERE r.status <> 'A' OR r.work_month > c.work_month OR r.accepted_at >= c.cutoff_end;

INSERT INTO chk_found
SELECT 2, a.member_id,
       format('Adjustment %s, %s %s, %s work month: %s',
              a.adj_id, a.adj_type, a.hours, to_char(a.work_month, 'Mon YYYY'),
              CASE WHEN a.work_month > c.work_month THEN 'is for a later work month'
                   ELSE 'missed the cutoff, entered ' || to_char(a.entered_at, 'MM/DD/YYYY HH24:MI') END)
  FROM chk_run c
  JOIN hb.hour_adjustment a ON a.posted_run_id = c.run_id
 WHERE a.work_month > c.work_month OR a.entered_at >= c.cutoff_end;

-- 3  No line, should have one
INSERT INTO chk_found
SELECT 3, x.member_id,
       CASE WHEN x.had_line
            THEN format('No line. Had %s hours at the close of the last run', x.opening)
            ELSE format('No line. First hours are in this run (%s worked, %s adjustments) but no bank was opened',
                        x.worked, x.adjusted) END
  FROM chk_expect x
  LEFT JOIN chk_line l ON l.member_id = x.member_id
 WHERE (x.had_line OR x.has_activity) AND NOT x.closed AND l.member_id IS NULL;

-- 4  Line, should not have one
INSERT INTO chk_found
SELECT 4, l.member_id,
       CASE WHEN x.closed THEN format('Has a line but the account closed with coverage month %s',
                                      to_char(x.closed_month, 'Mon YYYY'))
            ELSE 'Has a line but had none in the last run and nothing came in' END
  FROM chk_line l
  JOIN chk_expect x ON x.member_id = l.member_id
 WHERE x.closed OR NOT (x.had_line OR x.has_activity);

-- 5  Opening balance
INSERT INTO chk_found
SELECT 5, l.member_id, format('Opening is %s, should be %s', l.opening_hrs, x.opening)
  FROM chk_line l JOIN chk_expect x ON x.member_id = l.member_id
 WHERE l.opening_hrs <> x.opening;

-- 6  Work hours
INSERT INTO chk_found
SELECT 6, l.member_id, format('Work hours are %s, the %s report(s) in the run add to %s', l.work_hrs, x.reports, x.worked)
  FROM chk_line l JOIN chk_expect x ON x.member_id = l.member_id
 WHERE l.work_hrs <> x.worked;

-- 7  Adjustments
INSERT INTO chk_found
SELECT 7, l.member_id, format('Adjustments are %s, the %s adjustment(s) in the run net to %s', l.adj_hrs, x.adjustments, x.adjusted)
  FROM chk_line l JOIN chk_expect x ON x.member_id = l.member_id
 WHERE l.adj_hrs <> x.adjusted;

-- 8  Covered or not, decided again from the source records
INSERT INTO chk_found
SELECT 8, l.member_id,
       format('Shows %s. Has %s hours and needs %s (%s), so should be %s',
              CASE l.cover_status WHEN 'C' THEN 'covered' ELSE 'not covered' END,
              x.available, x.needed,
              CASE WHEN x.recent THEN 'monthly charge' ELSE 'initial requirement, no coverage in the 12 months before' END,
              CASE WHEN x.available >= x.needed THEN 'covered' ELSE 'not covered' END)
  FROM chk_line l JOIN chk_expect x ON x.member_id = l.member_id
 WHERE l.cover_status <> CASE WHEN x.available >= x.needed THEN 'C' ELSE 'N' END;

-- 9  Charge
INSERT INTO chk_found
SELECT 9, l.member_id,
       format('Charged %s, should be %s for %s', l.charge_hrs,
              CASE WHEN l.cover_status = 'C' THEN x.monthly_charge ELSE 0 END,
              CASE WHEN l.cover_status = 'C' THEN 'a covered month' ELSE 'a month not covered' END)
  FROM chk_line l JOIN chk_expect x ON x.member_id = l.member_id
 WHERE l.charge_hrs IS DISTINCT FROM CASE WHEN l.cover_status = 'C' THEN x.monthly_charge ELSE 0 END;

-- 10  Maximum and closing balance, from the figures on the line itself
INSERT INTO chk_found
SELECT 10, l.member_id,
       format('%s left after the charge, maximum %s. Over maximum is %s, should be %s. Closing is %s, should be %s',
              v.after_charge, x.max_bank,
              l.over_max_hrs, GREATEST(v.after_charge - x.max_bank, 0),
              l.closing_hrs,  LEAST(v.after_charge, x.max_bank))
  FROM chk_line l
  JOIN chk_expect x ON x.member_id = l.member_id
 CROSS JOIN LATERAL (SELECT l.opening_hrs + l.work_hrs + l.adj_hrs - l.charge_hrs AS after_charge) v
 WHERE l.over_max_hrs IS DISTINCT FROM GREATEST(v.after_charge - x.max_bank, 0)
    OR l.closing_hrs  IS DISTINCT FROM LEAST(v.after_charge, x.max_bank);

-- 11  The run itself
INSERT INTO chk_found
SELECT 11, NULL, format('Coverage month on the run is %s, should be %s', c.coverage_month_on_run, c.coverage_month)
  FROM chk_run c WHERE c.coverage_month_on_run <> c.coverage_month;
INSERT INTO chk_found
SELECT 11, NULL, format('Work month %s has no posted run, so opening balances cannot be checked', to_char(c.prev_month, 'Mon YYYY'))
  FROM chk_run c
 WHERE NOT EXISTS (SELECT 1 FROM hb.posting_run p WHERE p.status = 'P' AND p.work_month = c.prev_month);
INSERT INTO chk_found
SELECT 11, NULL, format('Plan %s has no rates in effect for the coverage month', p.plan_name)
  FROM chk_run c CROSS JOIN hb.plan p
 WHERE NOT EXISTS (SELECT 1 FROM hb.plan_rate x WHERE x.plan_code = p.plan_code AND x.effective_month <= c.coverage_month);

-- 12-14  Worth a look
INSERT INTO chk_found
SELECT 12, x.member_id, format('Account closed with coverage month %s. %s work hours and %s adjustments came in with this run',
                               to_char(x.closed_month, 'Mon YYYY'), x.worked, x.adjusted)
  FROM chk_expect x WHERE x.closed AND x.has_activity;
INSERT INTO chk_found
SELECT 13, l.member_id, format('Opened at %s. Last line before this was coverage month %s with %s hours',
                               l.opening_hrs, to_char(o.coverage_month, 'Mon YYYY'), o.closing_hrs)
  FROM chk_line l
  JOIN chk_expect x ON x.member_id = l.member_id AND NOT x.had_line
  JOIN LATERAL (SELECT v.coverage_month, v.closing_hrs FROM hb.v_ledger v
                 WHERE v.member_id = l.member_id AND v.coverage_month < x.coverage_month
                 ORDER BY v.coverage_month DESC LIMIT 1) o ON true;
INSERT INTO chk_found
SELECT 14, l.member_id, format('Closing balance is %s', l.closing_hrs) FROM chk_line l WHERE l.closing_hrs < 0;


-- =============================== RESULT 1: PASSED OR FAILED ===============================
SELECT CASE WHEN c.run_id IS NULL
            THEN '*** NOT POSTED *** There is no posted run for that work month'
            ELSE CASE WHEN f.members + f.other > 0
                      THEN format('*** FAILED *** %s work month, run %s: %s member(s) to look at%s',
                                  to_char(c.work_month, 'Mon YYYY'), c.run_id, f.members,
                                  CASE WHEN f.other > 0 THEN ', and a problem with the run itself (check 11)' ELSE '' END)
                      ELSE format('PASSED: %s work month, run %s', to_char(c.work_month, 'Mon YYYY'), c.run_id) END
              || CASE WHEN n.due > c.work_month AND current_setting('hb.check_work_month') = ''
                      THEN format('. NOTE: %s is due and has not been posted', to_char(n.due, 'Mon YYYY'))
                      ELSE '' END
       END                                                                    AS "RESULT",
       to_char(c.coverage_month, 'Mon YYYY')                                  AS "Coverage month",
       t.lines AS "Lines", t.covered AS "Covered", t.lines - t.covered        AS "Not covered",
       t.work_hrs AS "Work hours", t.adj_hrs AS "Adjustments", t.closing_hrs  AS "Closing hours"
  FROM (SELECT 1) one
  LEFT JOIN chk_run c ON true
 CROSS JOIN (SELECT count(DISTINCT member_id) AS members, count(*) FILTER (WHERE member_id IS NULL) AS other
               FROM chk_found JOIN chk_list USING (check_no) WHERE kind = 'FAIL') f
 CROSS JOIN (SELECT count(*) AS lines, count(*) FILTER (WHERE cover_status = 'C') AS covered,
                    sum(work_hrs) AS work_hrs, sum(adj_hrs) AS adj_hrs, sum(closing_hrs) AS closing_hrs
               FROM chk_line) t
 -- newest work month whose cutoff has passed as of today
 CROSS JOIN (SELECT (date_trunc('month', current_date - 20) - interval '1 month')::date AS due) n;

-- =============================== RESULT 2: CHECK BY CHECK =================================
SELECT l.check_no AS "Check", l.what AS "What is checked", l.rule AS "Rule",
       CASE WHEN NOT EXISTS (SELECT 1 FROM chk_run) THEN 'NOT RUN'
            WHEN count(f.check_no) = 0 THEN 'ok' ELSE l.kind END               AS "Result",
       count(DISTINCT f.member_id)                                            AS "Members"
  FROM chk_list l LEFT JOIN chk_found f USING (check_no)
 GROUP BY l.check_no, l.what, l.rule, l.kind
 ORDER BY l.check_no;

-- =============================== RESULT 3: MEMBERS TO LOOK AT =============================
SELECT l.kind AS "Result", f.check_no AS "Check", f.member_id AS "Member ID",
       m.last_name || ', ' || m.first_name AS "Member", f.problem AS "What is wrong"
  FROM chk_found f
  JOIN chk_list l USING (check_no)
  LEFT JOIN hb.member m USING (member_id)
 ORDER BY l.kind, f.member_id NULLS FIRST, f.check_no, f.problem;

COMMIT;
