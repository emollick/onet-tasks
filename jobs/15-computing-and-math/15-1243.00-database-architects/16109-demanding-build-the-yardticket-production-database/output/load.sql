-- =====================================================================
-- YardTicket: pilot load                               WO-26-0388
-- Run once, straight after build.sql, as the same user, from the folder
-- that holds this file (it reads ./data/*.csv):
--
--     psql -d yardticket -f load.sql
--
-- Tickets go through the same function live tickets use, in the order they
-- reached the office. It does not close any week. All or nothing.
-- =====================================================================
\set ON_ERROR_STOP on
\set QUIET on
SET client_min_messages = warning;
BEGIN;
SET ROLE yt_owner;

DO $$ BEGIN
  IF EXISTS (SELECT FROM yt.ticket) OR EXISTS (SELECT FROM yt.party) THEN
    RAISE EXCEPTION 'This database already holds data. load.sql runs once, on a freshly built database.';
  END IF;
END $$;

-- ---- office records, pulled 11 Sept 2026 ----------------------------
CREATE TEMP TABLE in_party (party_no int, name text, kinds text, town text, tin_last4 text, portal_login text) ON COMMIT DROP;
CREATE TEMP TABLE in_owner (lot_no text, lot_name text, town text, owner_no int, interest_deed text,
                            percent_old_program numeric, owned_from date, owned_to date) ON COMMIT DROP;
\copy in_party from 'data/parties.csv' with (format csv, header match)
\copy in_owner from 'data/lot_owners.csv' with (format csv, header match)

INSERT INTO yt.party (party_no, name, kinds, town, portal_login)
SELECT party_no, btrim(name), string_to_array(kinds, ';'), town, portal_login = 'Y' FROM in_party;
INSERT INTO yt.party_private (party_no, tin_last4) SELECT party_no, tin_last4 FROM in_party;

INSERT INTO yt.lot (lot_no, name, town) SELECT DISTINCT lot_no, lot_name, town FROM in_owner;
-- The deed fraction is loaded. The old program's rounded percent is left behind.
INSERT INTO yt.lot_owner (lot_no, owner_no, share_num, share_den, owned_from, owned_to)
SELECT lot_no, owner_no, split_part(interest_deed, '/', 1)::int, split_part(interest_deed, '/', 2)::int,
       owned_from, owned_to FROM in_owner;

\copy yt.forester_agreement (forester_no, lot_no, owner_no, from_date, to_date) from 'data/forester_agreements.csv' with (format csv, header match)
\copy yt.contract (contract_no, lot_no, contractor_no, authorised_mbf, start_date, end_date) from 'data/contracts.csv' with (format csv, header match)
\copy yt.price (contract_no, pay_role, species, product, rate, from_date, through, note) from 'data/prices.csv' with (format csv, header match)

-- ---- where paper stopped ---------------------------------------------
-- Last paper week 22 Aug 2026, last paper statement S2026-000871.
INSERT INTO yt.week_close (week_ending, on_paper, closed_by) VALUES ('2026-08-22', true, 'Accounting, on paper');
INSERT INTO yt.statement_counter (year, first_no, last_no) VALUES (2026, 872, 871);

-- ---- pilot tickets -----------------------------------------------------
CREATE TEMP TABLE in_ticket (seq int GENERATED ALWAYS AS IDENTITY, client_ref uuid PRIMARY KEY, received_at timestamptz,
  yard text, ticket_no text, scaled_at text, station text, scaler text, contract_no text, trucker_no int,
  log_count int, paper_week date) ON COMMIT DROP;
CREATE TEMP TABLE in_line (client_ref uuid, log_no int, species text, product text, length_ft int, dia_in int,
  gross_bf int, defect_bf int, net_bf int) ON COMMIT DROP;
\copy in_ticket (client_ref, received_at, yard, ticket_no, scaled_at, station, scaler, contract_no, trucker_no, log_count, paper_week) from 'data/tickets.csv' with (format csv, header match)
\copy in_line from 'data/ticket_lines.csv' with (format csv, header match)
CREATE INDEX ON in_line (client_ref);
ANALYZE in_ticket;
ANALYZE in_line;

CREATE TEMP TABLE load_result (client_ref uuid, answer jsonb) ON COMMIT DROP;
DO $$
DECLARE t record; n int;
BEGIN
  SELECT count(*) INTO n FROM in_ticket i
   WHERE i.log_count <> (SELECT count(*) FROM in_line l WHERE l.client_ref = i.client_ref);
  IF n > 0 THEN RAISE EXCEPTION '% tickets do not have the log lines their log_count says', n; END IF;
  SELECT count(*) INTO n FROM in_line l WHERE NOT EXISTS (SELECT FROM in_ticket i WHERE i.client_ref = l.client_ref);
  IF n > 0 THEN RAISE EXCEPTION '% log lines belong to no ticket', n; END IF;

  FOR t IN SELECT * FROM in_ticket ORDER BY received_at, seq LOOP
    INSERT INTO load_result
    SELECT t.client_ref, yt.receive_ticket(jsonb_build_object(
             'client_ref', t.client_ref, 'yard', t.yard, 'ticket_no', t.ticket_no, 'scaled_at', t.scaled_at,
             'station', t.station, 'scaler', t.scaler, 'contract_no', t.contract_no, 'trucker_no', t.trucker_no,
             'logs', (SELECT jsonb_agg(to_jsonb(l) - 'client_ref' ORDER BY l.log_no)
                        FROM in_line l WHERE l.client_ref = t.client_ref)),
             t.received_at, t.paper_week);
  END LOOP;

  -- Everything that came in has to be somewhere.
  SELECT (SELECT count(*) FROM in_ticket) - (SELECT count(*) FROM yt.ticket)
       - (SELECT count(*) FROM yt.ticket_copy) - (SELECT count(*) FROM yt.ticket_review) INTO n;
  IF n <> 0 THEN RAISE EXCEPTION 'Load does not add up: % tickets unaccounted for', n; END IF;
END $$;

\pset footer off
\echo
\echo What the database answered for each pilot ticket:
SELECT answer->>'status' AS answer, count(*) AS tickets FROM load_result GROUP BY 1 ORDER BY 2 DESC;
\echo Tickets on file:
SELECT CASE WHEN paper_week IS NOT NULL THEN 'paid on paper, never paid here'
            WHEN status = 'held' THEN 'held'
            WHEN p.ticket_id IS NOT NULL THEN 'waiting on a price or an owner'
            ELSE 'ready to pay' END AS state, count(*) AS tickets, sum(net_bf) AS net_bf
  FROM yt.ticket t LEFT JOIN yt.open_problem p USING (ticket_id) GROUP BY 1 ORDER BY 1;

SELECT format('ANALYZE yt.%I', tablename) FROM pg_tables WHERE schemaname = 'yt' \gexec
RESET ROLE;
COMMIT;
\echo Pilot data loaded.
