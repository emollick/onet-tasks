# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build.sql

[Open the file](output/build.sql) · SQL code, 57 KB

```
-- =====================================================================
-- YardTicket production database: build script          WO-26-0388
-- Run once on an empty PostgreSQL 16 database, as yt_deploy (which must
-- own the database) or as a superuser:
--
--     createdb -O yt_deploy yardticket
--     psql -d yardticket -f build.sql
--
-- All or nothing: it runs in one transaction and stops at the first error.
-- Logins are created only if they are missing, and without passwords.
-- =====================================================================
\set ON_ERROR_STOP on
\set QUIET on
SET client_min_messages = warning;
BEGIN;

-- ---------------------------------------------------------------------
-- 1. Roles.  yt_owner owns every object and cannot log in. The four
--    application logins own nothing.
-- ---------------------------------------------------------------------
DO $$
DECLARE r text;
BEGIN
  FOREACH r IN ARRAY ARRAY['station_app','portal_app','office_app','report_ro'] LOOP
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = r) THEN
      EXECUTE format('CREATE ROLE %I LOGIN', r);
    END IF;
  END LOOP;
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'yt_owner') THEN
    CREATE ROLE yt_owner NOLOGIN;
  END IF;
  IF NOT (SELECT rolsuper FROM pg_roles WHERE rolname = current_user) THEN
    EXECUTE format('GRANT yt_owner TO %I WITH INHERIT TRUE, SET TRUE', current_user);
  END IF;
  EXECUTE format('REVOKE ALL ON DATABASE %I FROM PUBLIC', current_database());
  EXECUTE format('GRANT CONNECT ON DATABASE %I TO station_app, portal_app, office_app, report_ro', current_database());
  EXECUTE format('GRANT CREATE, TEMPORARY ON DATABASE %I TO yt_owner', current_database());
END $$;

CREATE SCHEMA yt     AUTHORIZATION yt_owner;
CREATE SCHEMA office AUTHORIZATION yt_owner;
CREATE SCHEMA portal AUTHORIZATION yt_owner;
CREATE SCHEMA report AUTHORIZATION yt_owner;

SET ROLE yt_owner;
-- New functions are executable by nobody until granted.
ALTER DEFAULT PRIVILEGES FOR ROLE yt_owner REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;

-- ---------------------------------------------------------------------
-- 2. Small helpers.  Every date that affects money is a Bangor date; the
--    server itself runs in UTC.
-- ---------------------------------------------------------------------
CREATE FUNCTION yt.bangor_today() RETURNS date LANGUAGE sql STABLE
RETURN (now() AT TIME ZONE 'America/New_York')::date;

-- Winter books 1 Nov to 30 Apr (named for the year they end in), summer 1 May to 31 Oct.
CREATE FUNCTION yt.season_of(d date) RETURNS text LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE
RETURN CASE WHEN extract(month FROM d) BETWEEN 5 AND 10 THEN 'S' ELSE 'W' END
       || lpad((mod(extract(year FROM d)::int
                    + CASE WHEN extract(month FROM d) >= 11 THEN 1 ELSE 0 END, 100))::text, 2, '0');

-- Lowest common denominator of a set of deed fractions.
CREATE AGGREGATE yt.lcm_agg(bigint) (SFUNC = pg_catalog.lcm, STYPE = bigint, INITCOND = '1');

-- ---------------------------------------------------------------------
-- 3. Office records
-- ---------------------------------------------------------------------
CREATE TABLE yt.yard (
  yard text PRIMARY KEY CHECK (yard ~ '^[A-Z]{3}$'),
  name text NOT NULL
);
INSERT INTO yt.yard VALUES ('MIL','Milford'),('LIN','Lincoln'),('DOV','Dover-Foxcroft'),('ASH','Ashland');

CREATE TABLE yt.party (
  party_no     integer PRIMARY KEY,
  name         text NOT NULL CHECK (btrim(name) <> ''),
  kinds        text[] NOT NULL CHECK (cardinality(kinds) > 0
                 AND kinds <@ ARRAY['OWNER','CONTRACTOR','TRUCKER','FORESTER']),
  town         text,
  portal_login boolean NOT NULL DEFAULT false
);

-- Kept apart from yt.party so that no view over parties can ever carry a TIN.
CREATE TABLE yt.party_private (
  party_no   integer PRIMARY KEY REFERENCES yt.party,
  tin_last4  text CHECK (tin_last4 ~ '^\d{4}$'),
  tin        text,
  bank_route text,
  bank_acct  text
);
COMMENT ON TABLE yt.party_private IS 'TINs and bank details. Office login only; never station, portal or reporting.';

CREATE TABLE yt.lot (
  lot_no text PRIMARY KEY,
  name   text,
  town   text
);

CREATE TABLE yt.lot_owner (
  lot_no     text    NOT NULL REFERENCES yt.lot,
  owner_no   integer NOT NULL REFERENCES yt.party,
  share_num  integer NOT NULL CHECK (share_num > 0),
  share_den  integer NOT NULL CHECK (share_den BETWEEN 1 AND 100000),
  owned_from date    NOT NULL,
  owned_to   date,
  PRIMARY KEY (lot_no, owner_no, owned_from),
  CHECK (share_num <= share_den),
  CHECK (owned_to >= owned_from)
);
COMMENT ON TABLE yt.lot_owner IS 'Deed interest as the fraction written in the deed. owned_from and owned_to are the first and last day owned.';
CREATE INDEX lot_owner_owner ON yt.lot_owner (owner_no, lot_no);

CREATE TABLE yt.forester_agreement (
  forester_no integer NOT NULL REFERENCES yt.party,
  lot_no      text    NOT NULL REFERENCES yt.lot,
  owner_no    integer NOT NULL REFERENCES yt.party,
  from_date   date    NOT NULL,
  to_date     date,
  PRIMARY KEY (forester_no, lot_no, owner_no, from_date),
  CHECK (to_date >= from_date)
);

CREATE TABLE yt.contract (
  contract_no    text PRIMARY KEY CHECK (contract_no = upper(btrim(contract_no)) AND contract_no <> ''),
  lot_no         text          NOT NULL REFERENCES yt.lot,
  contractor_no  integer       NOT NULL REFERENCES yt.party,
  authorised_mbf numeric(10,3) NOT NULL CHECK (authorised_mbf >= 0),
  prior_net_bf   bigint        NOT NULL DEFAULT 0 CHECK (prior_net_bf >= 0),
  start_date     date,
  end_date       date
);
COMMENT ON COLUMN yt.contract.prior_net_bf IS
  'Net board feet already delivered on the contract before its loads came into YardTicket. Zero for the pilot contracts; needed for every contract already cutting at the October cutover.';
CREATE INDEX contract_lot ON yt.contract (lot_no);

CREATE TABLE yt.contract_amendment (
  amendment_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  contract_no  text NOT NULL REFERENCES yt.contract,
  old_mbf      numeric(10,3) NOT NULL,
  new_mbf      numeric(10,3) NOT NULL,
  signed_on    date NOT NULL,
  entered_by   text NOT NULL,
  entered_at   timestamptz NOT NULL DEFAULT now()
);

-- Two lines that start on the same day are allowed in and stop the loads they
-- touch: which one is right is the controller's decision, not the database's.
CREATE TABLE yt.price (
  price_id    bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  contract_no text NOT NULL REFERENCES yt.contract,
  pay_role    text NOT NULL CHECK (pay_role IN ('STUMPAGE','LOGGING','TRUCKING')),
  species     text NOT NULL CHECK (species = upper(btrim(species)) AND species <> ''),
  product     text NOT NULL CHECK (product = upper(btrim(product)) AND product <> ''),
  rate        numeric(9,2) NOT NULL CHECK (rate >= 0),
  from_date   date NOT NULL,
  through     date,
  note        text,
  CHECK (through >= from_date)
);
CREATE INDEX price_lookup ON yt.price (contract_no, pay_role, species, product, from_date);

-- ---------------------------------------------------------------------
-- 4. Tickets.  contract_no and trucker_no carry no foreign key on purpose:
--    a printed ticket is a fact even when its paperwork has not been keyed.
--    ticket_id is handed out under a per-contract lock, so within a
--    contract it is the order in which loads reached the office.
-- ---------------------------------------------------------------------
CREATE TABLE yt.ticket (
  ticket_id     bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  client_ref    uuid        NOT NULL,
  scaled_at     timestamptz NOT NULL,
  received_at   timestamptz NOT NULL,
  scale_day     date NOT NULL GENERATED ALWAYS AS ((scaled_at AT TIME ZONE 'America/New_York')::date) STORED,
  paid_week     date,
  paper_week    date,
  reversed_week date,
  trucker_no    integer NOT NULL,
  net_bf        integer NOT NULL CHECK (net_bf >= 0),
  yard          text NOT NULL REFERENCES yt.yard,
  season        text NOT NULL GENERATED ALWAYS AS (yt.season_of((scaled_at AT TIME ZONE 'America/New_York')::date)) STORED,
  ticket_no     text NOT NULL CHECK (ticket_no ~ '^\d{5}$'),
  station       text,
  scaler        text,
  contract_no   text,
  status        text NOT NULL DEFAULT 'accepted' CHECK (status IN ('accepted','held','void')),
  hold_reason   text,
  void_reason   text,
  void_by       text,
  void_at       timestamptz,
  CONSTRAINT ticket_client_ref UNIQUE (client_ref),
  CONSTRAINT ticket_number UNIQUE (yard, season, ticket_no),
  CHECK ((status = 'held') = (hold_reason IS NOT NULL)),
  CHECK ((status = 'void') = (void_at IS NOT NULL AND void_reason IS NOT NULL AND void_by IS NOT NULL)),
  CHECK (paid_week IS NULL OR paper_week IS NULL),
  CHECK (reversed_week IS NULL OR (paid_week IS NOT NULL AND status = 'void'))
);
COMMENT ON COLUMN yt.ticket.paper_week IS 'Week the load was settled on paper. YardTicket never pays or reverses these.';
COMMENT ON COLUMN yt.ticket.paid_week  IS 'Week YardTicket paid the load.';
CREATE INDEX ticket_contract ON yt.ticket (contract_no, ticket_id) INCLUDE (net_bf, status);
CREATE INDEX ticket_trucker_held ON yt.ticket (trucker_no) WHERE status = 'held';
CREATE INDEX ticket_scale_day ON yt.ticket (scale_day);
CREATE INDEX ticket_open ON yt.ticket (scale_day)
  WHERE paid_week IS NULL AND paper_week IS NULL AND status <> 'void';
CREATE INDEX ticket_take_back ON yt.ticket (ticket_id)
  WHERE status = 'void' AND paid_week IS NOT NULL AND reversed_week IS NULL;

CREATE TABLE yt.ticket_line (
  ticket_id bigint   NOT NULL REFERENCES yt.ticket,
  log_no    smallint NOT NULL,
  length_ft smallint,
  dia_in    smallint,
  gross_bf  integer,
  defect_bf integer,
  net_bf    integer  NOT NULL CHECK (net_bf >= 0),
  species   text     NOT NULL CHECK (species <> ''),
  product   text     NOT NULL CHECK (product <> ''),
  PRIMARY KEY (ticket_id, log_no)
);

-- Net board feet per ticket by species and product, written once when the
-- ticket is posted. The close, the portal and Power BI read this, not the logs.
CREATE TABLE yt.ticket_volume (
  ticket_id bigint  NOT NULL REFERENCES yt.ticket,
  net_bf    integer NOT NULL,
  species   text    NOT NULL,
  product   text    NOT NULL,
  PRIMARY KEY (ticket_id, species, product)
);

-- Index of who may be able to see which ticket, newest first. It only speeds
-- up the portal: the portal views check the real rule on every row as well,
-- so a stale row here can never show anybody anything.
CREATE TABLE yt.ticket_viewer (
  viewer_no integer     NOT NULL,
  scaled_at timestamptz NOT NULL,
  ticket_id bigint      NOT NULL REFERENCES yt.ticket,
  season    text        NOT NULL,
  PRIMARY KEY (viewer_no, scaled_at, ticket_id) INCLUDE (season)
);
CREATE INDEX ticket_viewer_ticket ON yt.ticket_viewer (ticket_id);

-- Re-sent copies that matched the ticket on file under another client_ref.
CREATE TABLE yt.ticket_copy (
  client_ref  uuid PRIMARY KEY,
  ticket_id   bigint NOT NULL REFERENCES yt.ticket,
  received_at timestamptz NOT NULL
);
CREATE INDEX ticket_copy_ticket ON yt.ticket_copy (ticket_id);

-- Anything received that could not be posted: second versions that do not
-- match the first, and messages that cannot be read as a ticket.
CREATE TABLE yt.ticket_review (
  review_id       bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  received_at     timestamptz NOT NULL,
  yard            text,
  ticket_no       text,
  scaled_at       timestamptz,
  contract_no     text,
  first_ticket_id bigint REFERENCES yt.ticket,
  problem         text  NOT NULL,
  payload         jsonb NOT NULL,
  payload_key     text  NOT NULL UNIQUE,      -- a resend of the same version is one row
  settled_at      timestamptz,
  settled_by      text,
  settled_note    text
);
CREATE INDEX ticket_review_first ON yt.ticket_review (first_ticket_id);

-- ---------------------------------------------------------------------
-- 5. Weeks and statements
-- ---------------------------------------------------------------------
CREATE TABLE yt.week_close (
  week_ending date PRIMARY KEY CHECK (extract(isodow FROM week_ending) = 6),
  on_paper    boolean NOT NULL DEFAULT false,
  closed_by   text NOT NULL,
  closed_at   timestamptz NOT NULL DEFAULT now(),
  statements  integer
);
COMMENT ON TABLE yt.week_close IS 'One row per closed week. The on_paper row marks where Accounting''s paper run ended; nothing on or before it can be closed here.';

-- The only source of statement numbers. A plain row, not a sequence: if a
-- close fails, the numbers roll back with it, so the run has no holes.
CREATE TABLE yt.statement_counter (
  year     integer PRIMARY KEY,
  first_no integer NOT NULL,
  last_no  integer NOT NULL CHECK (last_no >= first_no - 1)
);

CREATE TABLE yt.statement (
  statement_no text PRIMARY KEY CHECK (statement_no ~ '^S\d{4}-\d{6}$'),
  week_ending  date    NOT NULL REFERENCES yt.week_close,
  payee_no     integer NOT NULL REFERENCES yt.party,
  amount       numeric(12,2) NOT NULL,
  UNIQUE (week_ending, payee_no)
);

CREATE TABLE yt.statement_line (
  line_id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  ticket_id        bigint  NOT NULL REFERENCES yt.ticket,
  price_id         bigint  NOT NULL REFERENCES yt.price,
  reverses_line_id bigint  UNIQUE REFERENCES yt.statement_line,
  week_ending      date    NOT NULL,
  payee_no         integer NOT NULL,
  net_bf           integer NOT NULL,
  share_num        integer NOT NULL DEFAULT 1,
  share_den        integer NOT NULL DEFAULT 1,
  rate             numeric(9,2)  NOT NULL,
  amount           numeric(12,2) NOT NULL,
  pay_role         text NOT NULL CHECK (pay_role IN ('STUMPAGE','LOGGING','TRUCKING')),
  lot_no           text NOT NULL,
  species          text NOT NULL,
  product          text NOT NULL,
  FOREIGN KEY (week_ending, payee_no) REFERENCES yt.statement (week_ending, payee_no)
    DEFERRABLE INITIALLY DEFERRED
);
COMMENT ON COLUMN yt.statement_line.net_bf IS 'Board feet on the ticket for this species and product. A co-owner''s line shows the whole load; amount is their share of it.';
-- Last line of defence against paying a load twice.
CREATE UNIQUE INDEX statement_line_paid_once ON yt.statement_line
  (ticket_id, pay_role, species, product, payee_no) WHERE reverses_line_id IS NULL;
-- Every line of one ticket, take-backs too: the audit trail, and the seven-year removal.
CREATE INDEX statement_line_ticket ON yt.statement_line (ticket_id);
CREATE INDEX statement_line_payee ON yt.statement_line (payee_no, week_ending);
CREATE INDEX statement_line_week  ON yt.statement_line (week_ending);
CREATE INDEX statement_line_price ON yt.statement_line (price_id);

-- Numbers of statements removed after seven years, so the run stays accounted for.
CREATE TABLE yt.statement_removed (
  statement_no text PRIMARY KEY,
  week_ending  date NOT NULL,
  removed_at   timestamptz NOT NULL DEFAULT now()
);

-- ---------------------------------------------------------------------
-- 6. Posted records do not change, whoever asks
-- ---------------------------------------------------------------------
CREATE FUNCTION yt.refuse_change() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION '% is a posted record and cannot be changed', TG_TABLE_NAME
    USING ERRCODE = 'restrict_violation', HINT = 'Void the ticket and write a new one.';
END $$;
CREATE TRIGGER ticket_facts_fixed BEFORE UPDATE OF client_ref, scaled_at, received_at, paper_week, trucker_no,
    net_bf, yard, ticket_no, station, scaler, contract_no ON yt.ticket
  FOR EACH ROW EXECUTE FUNCTION yt.refuse_change();
CREATE TRIGGER void_is_final BEFORE UPDATE OF status ON yt.ticket
  FOR EACH ROW WHEN (OLD.status = 'void' AND NEW.status <> 'void') EXECUTE FUNCTION yt.refuse_change();
CREATE TRIGGER fixed BEFORE UPDATE ON yt.ticket_line    FOR EACH ROW EXECUTE FUNCTION yt.refuse_change();
CREATE TRIGGER fixed BEFORE UPDATE ON yt.ticket_volume  FOR EACH ROW EXECUTE FUNCTION yt.refuse_change();
CREATE TRIGGER fixed BEFORE UPDATE ON yt.statement      FOR EACH ROW EXECUTE FUNCTION yt.refuse_change();
CREATE TRIGGER fixed BEFORE UPDATE ON yt.statement_line FOR EACH ROW EXECUTE FUNCTION yt.refuse_change();

-- ---------------------------------------------------------------------
-- 7. Locks.  Transaction-level only, so they are safe behind PgBouncer.
--    Always taken in this order:
--      trucker lock -> only for a load whose trucker is not on file, so that keying
--                      the trucker at the same moment cannot leave it held.
--      settle lock  -> close_week takes it alone; voids and office edits share it.
--                      post_ticket never touches it, so posting runs through a close.
--      contract lock-> one load at a time per contract, so two yards cannot
--                      both use the last of a contract's volume.
--      lot lock     -> keeps the viewer index right when ownership is edited.
-- ---------------------------------------------------------------------
CREATE FUNCTION yt.lock_settle(p_alone boolean) RETURNS void LANGUAGE plpgsql AS $$
BEGIN
  IF p_alone THEN PERFORM pg_advisory_xact_lock(hashtextextended('yt.settle', 0));
  ELSE            PERFORM pg_advisory_xact_lock_shared(hashtextextended('yt.settle', 0));
  END IF;
END $$;
CREATE FUNCTION yt.lock_contract(p_contract_no text) RETURNS void LANGUAGE plpgsql AS $$
BEGIN
  PERFORM pg_advisory_xact_lock(hashtextextended('yt.contract:' || p_contract_no, 0));
END $$;

-- ---------------------------------------------------------------------
-- 8. Holds and the viewer index
-- ---------------------------------------------------------------------

-- The one place that decides accepted or held. Volume is used up in order of
-- arrival by every ticket that is not void, held ones included, so the load
-- that goes over and every load behind it are held. Run for one new ticket
-- when it posts, and for the whole contract when something it depends on changes.
-- The caller must hold the contract lock.
CREATE FUNCTION yt.set_holds(p_contract_no text, p_ticket_id bigint DEFAULT NULL) RETURNS void
LANGUAGE sql SET search_path = pg_catalog, yt, pg_temp AS $$
  WITH used AS (
    SELECT t.ticket_id, sum(t.net_bf) OVER (ORDER BY t.ticket_id) AS run_bf
      FROM yt.ticket t
     WHERE t.contract_no = p_contract_no AND t.status <> 'void'
  ), why AS (
    SELECT t.ticket_id,
           nullif(concat_ws('; ',
             CASE WHEN c.contract_no IS NULL
                  THEN format('Contract %s is not on file', t.contract_no) END,
             CASE WHEN c.prior_net_bf + u.run_bf > c.authorised_mbf * 1000
                  THEN format('Contract %s is over its authorised volume', t.contract_no) END,
             CASE WHEN y.party_no IS NULL
                  THEN format('Trucker %s is not on file', t.trucker_no) END), '') AS reason
      FROM used u
      JOIN yt.ticket t USING (ticket_id)
      LEFT JOIN yt.contract c ON c.contract_no = t.contract_no
      LEFT JOIN yt.party y ON y.party_no = t.trucker_no
     WHERE p_ticket_id IS NULL OR t.ticket_id = p_ticket_id
  )
  UPDATE yt.ticket t
     SET status = CASE WHEN w.reason IS NULL THEN 'accepted' ELSE 'held' END,
         hold_reason = w.reason
    FROM why w
   WHERE t.ticket_id = w.ticket_id
     AND t.status <> 'void' AND t.paid_week IS NULL AND t.paper_week IS NULL
     AND t.hold_reason IS DISTINCT FROM w.reason;
$$;

CREATE FUNCTION yt.index_viewers(p_tickets bigint[]) RETURNS void
LANGUAGE sql SET search_path = pg_catalog, yt, pg_temp AS $$
  INSERT INTO yt.ticket_viewer (viewer_no, scaled_at, ticket_id, season)
  SELECT v.viewer_no, t.scaled_at, t.ticket_id, t.season
    FROM yt.ticket t
    LEFT JOIN yt.contract c USING (contract_no)
    CROSS JOIN LATERAL (
      SELECT t.trucker_no
      UNION SELECT c.contractor_no
      UNION SELECT o.owner_no FROM yt.lot_owner o
             WHERE o.lot_no = c.lot_no

… (the rest is in the original file)
```

## data/contracts.csv

[Open the file](output/data/contracts.csv) · CSV table, 1 KB

| contract\_no | lot\_no | contractor\_no | authorised\_mbf | start\_date | end\_date |
|---|---|---|---|---|---|
| C-25-088 | L-104 | 1031 | 189 | 2025-11-03 | 2026-12-31 |
| C-25-091 | L-163 | 1032 | 275 | 2025-11-17 | 2026-10-31 |
| C-25-097 | L-170 | 1034 | 300 | 2025-12-01 | 2026-11-30 |
| C-25-102 | L-126 | 1033 | 350 | 2025-12-08 | 2026-09-30 |
| C-26-003 | L-146 | 1033 | 375 | 2026-01-12 | 2026-12-31 |
| C-26-006 | L-107 | 1035 | 275 | 2026-01-19 | 2027-01-18 |
| C-26-011 | L-118 | 1031 | 200 | 2026-04-20 | 2026-12-31 |
| C-26-014 | L-174 | 1004 | 325 | 2026-04-27 | 2026-12-31 |
| C-26-015 | L-141 | 1035 | 200 | 2026-05-04 | 2027-04-30 |
| C-26-017 | L-133 | 1032 | 225 | 2026-05-04 | 2026-11-30 |
| C-26-019 | L-135 | 1032 | 139 | 2026-05-18 | 2026-11-30 |
| C-26-022 | L-158 | 1033 | 225 | 2026-05-26 | 2026-12-31 |
| C-26-024 | L-152 | 1033 | 275 | 2026-06-01 | 2026-12-31 |
| C-26-027 | L-112 | 1031 | 325 | 2026-06-15 | 2027-06-14 |
| C-26-030 | L-121 | 1035 | 225 | 2026-06-22 | 2026-12-31 |
| C-26-033 | L-181 | 1034 | 250 | 2026-07-06 | 2027-03-31 |

## data/forester\_agreements.csv

[Open the file](output/data/forester_agreements.csv) · CSV table, 1 KB

| forester\_no | lot\_no | owner\_no | from\_date | to\_date |
|---|---|---|---|---|
| 1071 | L-104 | 1001 | 2022-01-01 |   |
| 1071 | L-107 | 1001 | 2022-01-01 |   |
| 1071 | L-118 | 1002 | 2025-05-12 |   |
| 1071 | L-141 | 1008 | 2024-04-01 |   |
| 1071 | L-126 | 1005 | 2023-01-01 | 2026-07-31 |
| 1072 | L-126 | 1005 | 2026-08-01 |   |
| 1072 | L-174 | 1015 | 2025-10-06 |   |
| 1072 | L-174 | 1016 | 2025-10-06 |   |
| 1072 | L-135 | 1007 | 2024-06-17 | 2026-09-11 |
| 1073 | L-170 | 1014 | 2024-01-01 |   |
| 1073 | L-181 | 1018 | 2024-01-01 |   |

## data/lot\_owners.csv

[Open the file](output/data/lot_owners.csv) · CSV table, 1 KB

| lot\_no | lot\_name | town | owner\_no | interest\_deed | percent\_old\_program | owned\_from | owned\_to |
|---|---|---|---|---|---|---|---|
| L-104 | Stud Mill North | Greenfield | 1001 | 1/1 | 100.0 | 2019-06-03 |   |
| L-107 | Spring Lake Block | T3 R1 NBPP | 1001 | 1/1 | 100.0 | 2019-06-03 |   |
| L-112 | Cold Stream East | Lowell | 1001 | 1/1 | 100.0 | 2021-02-11 |   |
| L-118 | Dubois Home Lot | Milford | 1002 | 5/12 | 41.67 | 2014-09-22 |   |
| L-118 | Dubois Home Lot | Milford | 1003 | 7/12 | 58.33 | 2014-09-22 |   |
| L-121 | Enfield Horseback | Enfield | 1004 | 1/1 | 100.0 | 2016-04-01 |   |
| L-126 | Sebec Ridge | Dover-Foxcroft | 1005 | 1/1 | 100.0 | 2011-10-14 |   |
| L-133 | Olamon Back Lot | Greenbush | 1006 | 1/1 | 100.0 | 2018-01-09 | 2026-08-25 |
| L-133 | Olamon Back Lot | Greenbush | 1010 | 1/1 | 100.0 | 2026-08-26 |   |
| L-135 | Birch Point | Howland | 1007 | 1/1 | 100.0 | 2020-07-30 |   |
| L-141 | Third Branch | Amherst | 1008 | 1/2 | 50.0 | 2022-03-03 |   |
| L-141 | Third Branch | Amherst | 1009 | 1/4 | 25.0 | 2022-03-03 |   |
| L-141 | Third Branch | Amherst | 1019 | 1/4 | 25.0 | 2022-03-03 |   |
| L-146 | Schoodic View | Brownville | 1009 | 1/1 | 100.0 | 2013-05-06 |   |
| L-152 | Nahma Tract | Milo | 1011 | 1/1 | 100.0 | 2017-08-18 |   |
| L-158 | Boyd Lake | Orneville | 1012 | 1/2 | 50.0 | 2015-12-01 |   |
| L-158 | Boyd Lake | Orneville | 1011 | 1/3 | 33.33 | 2015-12-01 |   |
| L-158 | Boyd Lake | Orneville | 1013 | 1/6 | 16.67 | 2015-12-01 | 2026-08-15 |
| L-163 | Mattamiscon West | Chester | 1013 | 1/1 | 100.0 | 2012-06-29 |   |
| L-170 | Cross Lake | T14 R6 | 1014 | 1/1 | 100.0 | 2023-09-12 |   |
| L-174 | Hathorn Brook | Veazie | 1015 | 1/3 | 33.33 | 2009-03-20 |   |
| L-174 | Hathorn Brook | Veazie | 1016 | 1/3 | 33.33 | 2009-03-20 |   |
| L-174 | Hathorn Brook | Veazie | 1017 | 1/3 | 33.33 | 2009-03-20 |   |
| L-181 | Machias Headwaters | T11 R7 | 1018 | 1/1 | 100.0 | 2020-01-15 |   |

## data/parties.csv

[Open the file](output/data/parties.csv) · CSV table, 2 KB

| party\_no | name | kinds | town | tin\_last4 | portal\_login |
|---|---|---|---|---|---|
| 1001 | Passadumkeag Heritage Timberlands LLC | OWNER | Lincoln | 4185 | Y |
| 1002 | Floyd Dubois | OWNER | Milford | 8684 | Y |
| 1003 | Dubois Family Trust | OWNER | Milford | 7628 | Y |
| 1004 | Cold Stream Pond Woodlots LLC | OWNER;CONTRACTOR | Enfield | 4080 | Y |
| 1005 | Sebec Ridge Land Trust | OWNER | Dover-Foxcroft | 2569 | Y |
| 1006 | Olamon Stream Realty Trust | OWNER | Greenbush | 7685 | N |
| 1007 | Birch Point Woodlands LLC | OWNER | Howland | 6238 | Y |
| 1008 | Third Branch Holdings LLC | OWNER | Bangor | 9403 | Y |
| 1009 | Schoodic View Family LP | OWNER | Brownville | 3550 | Y |
| 1010 | Great Works Forestry Fund LP | OWNER | Portland | 2983 | N |
| 1011 | Nahma Acres Inc | OWNER | Milo | 6380 | Y |
| 1012 | Boyd Lake Trust | OWNER | Orneville | 1178 | Y |
| 1013 | Mattamiscon Land Company | OWNER | Lincoln | 7288 | Y |
| 1014 | Upper Cross Realty | OWNER | Ashland | 0029 | N |
| 1015 | Hathorn Brook Trust No. 1 | OWNER | Veazie | 0087 | Y |
| 1016 | Hathorn Brook Trust No. 2 | OWNER | Veazie | 3530 | N |
| 1017 | Hathorn Brook Trust No. 3 | OWNER | Holden | 2717 | N |
| 1018 | Machias Headwaters LLC | OWNER | Ashland | 4739 | Y |
| 1019 | Ragged Mountain Woodland Co-ownership | OWNER | Hampden | 3258 | Y |
| 1031 | Alder Stream Logging Inc | CONTRACTOR | Corinth | 3355 | Y |
| 1032 | Burnt Land Harvesting LLC | CONTRACTOR | Lee | 3225 | N |
| 1033 | Hardscrabble Timber Harvesting Inc | CONTRACTOR;TRUCKER | Medford | 6278 | Y |
| 1034 | Squa Pan Mechanical Logging | CONTRACTOR | Ashland | 5917 | Y |
| 1035 | Two Rivers Cut-to-Length LLC | CONTRACTOR | Medway | 2387 | Y |
| 1051 | Pea Cove Trucking | TRUCKER | Old Town | 5437 | Y |
| 1052 | Stud Mill Road Haulage LLC | TRUCKER | Greenfield | 9881 | Y |
| 1053 | Northern Tier Log Transport | TRUCKER | Masardis | 9764 | Y |
| 1054 | Black Cap Trucking Inc | TRUCKER | Eddington | 5536 | Y |
| 1071 | Penquis Ridge Forestry Consultants | FORESTER | Bangor | 5822 | Y |
| 1072 | Hemlock Hill Forest Management | FORESTER | Orono | 7876 | Y |
| 1073 | Aroostook Cruising &amp; Appraisal | FORESTER | Presque Isle | 3027 | Y |

## data/prices.csv

[Open the file](output/data/prices.csv) · CSV table, 17 KB

| contract\_no | pay\_role | species | product | rate | from\_date | through | note |
|---|---|---|---|---|---|---|---|
| C-25-088 | STUMPAGE | BF | SAW | 162.75 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | BF | SAW | 166.75 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | BF | STUD | 115.25 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | BF | STUD | 118.5 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | RS | SAW | 179.25 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | RS | SAW | 191.0 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | RS | STUD | 122.5 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | RS | STUD | 122.0 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | WP | PAL | 84.25 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | WP | PAL | 86.75 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | WP | SAW | 227.0 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | WP | SAW | 239.25 | 2026-05-01 |   |   |
| C-25-088 | LOGGING | BF | SAW | 168.25 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | BF | STUD | 149.75 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | RS | SAW | 166.0 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | RS | STUD | 165.0 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | WP | PAL | 178.5 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | WP | SAW | 190.0 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | BF | SAW | 77.86 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | BF | SAW | 81.2 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | BF | STUD | 73.9 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | BF | STUD | 76.51 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | RS | SAW | 54.74 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | RS | SAW | 57.02 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | RS | STUD | 60.09 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | RS | STUD | 61.68 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | WP | PAL | 81.7 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | WP | PAL | 85.52 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | WP | SAW | 80.82 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | WP | SAW | 84.24 | 2026-07-01 |   |   |
| C-25-091 | STUMPAGE | BF | SAW | 164.25 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | BF | SAW | 164.0 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | BF | SAW | 175.5 | 2026-08-27 |   |   |
| C-25-091 | STUMPAGE | BF | STUD | 116.25 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | BF | STUD | 112.25 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | BF | STUD | 119.5 | 2026-08-27 |   |   |
| C-25-091 | STUMPAGE | EH | SAW | 68.25 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | EH | SAW | 71.5 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | EH | SAW | 74.0 | 2026-08-27 |   |   |
| C-25-091 | STUMPAGE | RS | SAW | 180.75 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | RS | SAW | 177.5 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | RS | SAW | 184.5 | 2026-08-27 |   |   |
| C-25-091 | STUMPAGE | RS | STUD | 123.5 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | RS | STUD | 122.5 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | RS | STUD | 127.75 | 2026-08-27 |   |   |
| C-25-091 | LOGGING | BF | SAW | 177.75 | 2025-11-17 |   |   |
| C-25-091 | LOGGING | BF | STUD | 188.5 | 2025-11-17 |   |   |
| C-25-091 | LOGGING | EH | SAW | 182.25 | 2025-11-17 |   |   |
| C-25-091 | LOGGING | RS | SAW | 189.5 | 2025-11-17 |   |   |
| C-25-091 | LOGGING | RS | STUD | 165.75 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | BF | SAW | 72.13 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | BF | SAW | 75.65 | 2026-07-01 |   |   |
| C-25-091 | TRUCKING | BF | STUD | 55.95 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | BF | STUD | 58.12 | 2026-07-01 |   |   |
| C-25-091 | TRUCKING | EH | SAW | 53.34 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | EH | SAW | 55.3 | 2026-07-01 |   |   |
| C-25-091 | TRUCKING | RS | SAW | 61.8 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | RS | SAW | 64.77 | 2026-07-01 |   |   |
| C-25-091 | TRUCKING | RS | STUD | 73.14 | 2025-11-17 |   |   |

… (325 more rows in the original file)

## data/ticket\_lines.csv

[Open the file](output/data/ticket_lines.csv) · CSV table, 2.2 MB

| client\_ref | log\_no | species | product | length\_ft | dia\_in | gross\_bf | defect\_bf | net\_bf |
|---|---|---|---|---|---|---|---|---|
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 1 | BF | SAW | 12 | 12 | 70 | 0 | 70 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 2 | BF | SAW | 16 | 16 | 180 | 0 | 180 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 3 | RS | SAW | 12 | 16 | 130 | 0 | 130 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 4 | RS | SAW | 8 | 16 | 85 | 0 | 85 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 5 | BF | SAW | 16 | 16 | 180 | 10 | 170 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 6 | BF | SAW | 12 | 15 | 115 | 15 | 100 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 7 | RS | SAW | 12 | 11 | 55 | 10 | 45 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 8 | RS | SAW | 16 | 15 | 155 | 0 | 155 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 9 | RS | SAW | 8 | 10 | 30 | 0 | 30 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 10 | RS | SAW | 12 | 17 | 150 | 5 | 145 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 11 | BF | SAW | 8 | 12 | 45 | 0 | 45 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 12 | RS | SAW | 12 | 13 | 85 | 0 | 85 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 13 | BF | SAW | 16 | 10 | 65 | 0 | 65 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 14 | RS | STUD | 16 | 6 | 20 | 0 | 20 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 15 | BF | SAW | 16 | 9 | 50 | 0 | 50 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 16 | RS | SAW | 12 | 14 | 100 | 0 | 100 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 17 | BF | STUD | 8 | 7 | 10 | 0 | 10 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 18 | RS | SAW | 16 | 15 | 155 | 0 | 155 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 19 | BF | SAW | 12 | 16 | 130 | 15 | 115 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 20 | BF | SAW | 16 | 9 | 50 | 15 | 35 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 21 | BF | SAW | 12 | 14 | 100 | 0 | 100 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 22 | RS | SAW | 12 | 17 | 150 | 15 | 135 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 23 | BF | STUD | 12 | 6 | 15 | 0 | 15 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 24 | BF | SAW | 16 | 17 | 205 | 0 | 205 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 25 | BF | SAW | 16 | 9 | 50 | 0 | 50 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 26 | RS | STUD | 8 | 7 | 10 | 0 | 10 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 27 | RS | STUD | 12 | 9 | 35 | 0 | 35 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 28 | BF | STUD | 12 | 6 | 15 | 0 | 15 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 29 | RS | SAW | 16 | 13 | 115 | 0 | 115 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 30 | RS | SAW | 16 | 13 | 115 | 10 | 105 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 31 | BF | SAW | 12 | 13 | 85 | 0 | 85 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 32 | RS | STUD | 16 | 8 | 40 | 15 | 25 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 33 | BF | SAW | 16 | 10 | 65 | 0 | 65 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 34 | RS | SAW | 8 | 15 | 75 | 0 | 75 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 35 | BF | SAW | 12 | 16 | 130 | 0 | 130 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 36 | BF | SAW | 12 | 9 | 35 | 0 | 35 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 37 | RS | SAW | 8 | 12 | 45 | 5 | 40 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 38 | RS | SAW | 8 | 11 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 1 | RS | SAW | 16 | 10 | 65 | 0 | 65 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 2 | RS | SAW | 8 | 16 | 85 | 10 | 75 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 3 | EH | SAW | 12 | 12 | 70 | 0 | 70 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 4 | RS | SAW | 12 | 16 | 130 | 15 | 115 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 5 | EH | SAW | 16 | 17 | 205 | 15 | 190 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 6 | RS | SAW | 16 | 16 | 180 | 10 | 170 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 7 | RS | SAW | 12 | 16 | 130 | 5 | 125 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 8 | EH | SAW | 8 | 11 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 9 | RS | SAW | 16 | 9 | 50 | 15 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 10 | RS | SAW | 8 | 10 | 30 | 0 | 30 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 11 | EH | SAW | 16 | 13 | 115 | 15 | 100 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 12 | EH | SAW | 16 | 11 | 80 | 15 | 65 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 13 | RS | SAW | 16 | 10 | 65 | 0 | 65 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 14 | RS | SAW | 8 | 11 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 15 | EH | SAW | 12 | 10 | 45 | 0 | 45 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 16 | EH | SAW | 8 | 11 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 17 | EH | SAW | 16 | 9 | 50 | 15 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 18 | RS | SAW | 12 | 9 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 19 | EH | SAW | 16 | 17 | 205 | 0 | 205 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 20 | RS | SAW | 12 | 12 | 70 | 15 | 55 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 21 | EH | SAW | 8 | 11 | 35 | 0 | 35 |

… (37,328 more rows in the original file)

## data/tickets.csv

[Open the file](output/data/tickets.csv) · CSV table, 88 KB

| client\_ref | received\_at | yard | ticket\_no | scaled\_at | station | scaler | contract\_no | trucker\_no | log\_count | paper\_week |
|---|---|---|---|---|---|---|---|---|---|---|
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 2026-02-02T10:45:18-05:00 | ASH | 01914 | 2026-02-02T10:41:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 38 | 2026-02-07 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 2026-02-02T14:11:05-05:00 | LIN | 01119 | 2026-02-02T13:49:00-05:00 | LIN-2 | SC-15 | C-26-006 | 1052 | 69 | 2026-02-07 |
| 363da6fb-ae23-4eba-a5d8-efc7921ac66a | 2026-02-02T14:29:29-05:00 | LIN | 01171 | 2026-02-02T14:13:00-05:00 | LIN-1 | SC-15 | C-26-006 | 1052 | 62 | 2026-02-07 |
| d46b911c-43de-4732-b1af-5b3ff468d3b8 | 2026-02-03T08:12:51-05:00 | MIL | 01491 | 2026-02-03T08:08:00-05:00 | MIL-2 | SC-12 | C-25-088 | 1051 | 54 | 2026-02-07 |
| e057f536-5f98-4dd6-88dd-011459dc0dd7 | 2026-02-03T09:32:23-05:00 | MIL | 01568 | 2026-02-03T09:26:00-05:00 | MIL-2 | SC-07 | C-26-006 | 1054 | 63 | 2026-02-07 |
| 3a94981a-f3cf-494f-9e4e-3665f0e95746 | 2026-02-03T10:00:30-05:00 | LIN | 01223 | 2026-02-03T09:42:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1032 | 40 | 2026-02-07 |
| d8d887bd-4e02-42cd-be99-45220a26b391 | 2026-02-03T12:25:31-05:00 | DOV | 01001 | 2026-02-03T12:15:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 50 | 2026-02-07 |
| c332d82a-7c8c-4b6b-afd5-2f7e5f9a33bb | 2026-02-03T13:37:25-05:00 | LIN | 01275 | 2026-02-03T13:19:00-05:00 | LIN-1 | SC-03 | C-25-091 | 1054 | 39 | 2026-02-07 |
| 784a951b-69ff-4f8f-a78c-b80a7609ef25 | 2026-02-03T19:43:24-05:00 | LIN | 01328 | 2026-02-03T19:25:00-05:00 | LIN-2 | SC-15 | C-25-091 | 1032 | 73 | 2026-02-07 |
| 459a76aa-20f2-4c54-8a2f-0a5c82f540ac | 2026-02-04T08:16:34-05:00 | LIN | 01415 | 2026-02-04T08:02:00-05:00 | LIN-2 | SC-15 | C-25-091 | 1054 | 44 | 2026-02-07 |
| d7cc5506-91cc-4644-8e80-875e1403834f | 2026-02-04T13:09:29-05:00 | DOV | 01050 | 2026-02-04T13:04:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1033 | 46 | 2026-02-07 |
| c1f3493d-68d7-4381-a3bd-d1fe8fd72b1d | 2026-02-05T09:15:37-05:00 | ASH | 01937 | 2026-02-04T08:55:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 50 | 2026-02-07 |
| c569ba84-9ae8-4b7a-9888-c2d2e4945aec | 2026-02-05T09:20:39-05:00 | MIL | 01643 | 2026-02-05T09:03:00-05:00 | MIL-2 | SC-07 | C-25-088 | 1051 | 56 | 2026-02-07 |
| 77d36d8a-89f9-4112-a7ed-8d70f2f9354c | 2026-02-06T12:06:31-05:00 | DOV | 01096 | 2026-02-06T11:51:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1033 | 69 | 2026-02-07 |
| 6138a429-0b7c-4bbc-b126-fc6d03dc9e9a | 2026-02-06T12:26:09-05:00 | ASH | 01952 | 2026-02-04T16:00:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 64 | 2026-02-07 |
| ce6d0ab9-6b6a-4974-b2f6-68cb015c24a3 | 2026-02-07T07:52:50-05:00 | MIL | 01720 | 2026-02-07T07:45:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1052 | 45 | 2026-02-07 |
| f3a1470c-d351-4ad3-bfa3-69f1b3830a1b | 2026-02-07T12:25:19-05:00 | DOV | 01186 | 2026-02-07T12:09:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 48 | 2026-02-07 |
| 86b02bd8-52c6-492d-b5b0-62df6760a231 | 2026-02-07T17:56:26-05:00 | DOV | 01142 | 2026-02-06T15:00:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 66 | 2026-02-07 |
| ddef2c67-0fb0-47fd-a622-553f31ffee7e | 2026-02-09T14:00:45-05:00 | MIL | 01826 | 2026-02-09T13:45:00-05:00 | MIL-1 | SC-07 | C-25-088 | 1051 | 63 | 2026-02-14 |
| f4839674-e119-4c05-a102-0cf867b562da | 2026-02-09T15:38:40-05:00 | DOV | 01231 | 2026-02-09T15:27:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 63 | 2026-02-14 |
| fe359112-5518-4ba2-adab-0d9689f74248 | 2026-02-10T11:28:31-05:00 | MIL | 01877 | 2026-02-10T11:10:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1052 | 53 | 2026-02-14 |
| 413bd22c-890b-41f2-b3ea-c5195c71da74 | 2026-02-10T12:33:54-05:00 | LIN | 01432 | 2026-02-10T12:23:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 45 | 2026-02-14 |
| 6e5d7d13-8dbf-4ae1-b18d-57d80096a8e4 | 2026-02-10T19:25:39-05:00 | ASH | 01976 | 2026-02-10T19:02:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 69 | 2026-02-14 |
| 74629e1f-54d9-4dd0-95d0-26e459e1257e | 2026-02-11T06:53:39-05:00 | DOV | 01280 | 2026-02-11T06:41:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 48 | 2026-02-14 |
| 550b051d-663a-41f2-81f6-dd4c8bdcc0ee | 2026-02-11T14:53:34-05:00 | LIN | 01482 | 2026-02-11T14:40:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 46 | 2026-02-14 |
| bda2ea21-df37-495e-b1ba-adc731ffb018 | 2026-02-12T07:29:01-05:00 | LIN | 01535 | 2026-02-12T07:22:00-05:00 | LIN-1 | SC-03 | C-26-006 | 1052 | 49 | 2026-02-14 |
| 222ffcc1-c2e9-4973-9c19-959db5a6691f | 2026-02-12T08:38:13-05:00 | DOV | 01328 | 2026-02-12T08:27:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 69 | 2026-02-14 |
| 61c11edc-5799-4003-baf8-ee8ab4b9e822 | 2026-02-12T15:54:44-05:00 | LIN | 01590 | 2026-02-12T15:46:00-05:00 | LIN-2 | SC-15 | C-25-091 | 1032 | 55 | 2026-02-14 |
| 4113491c-d18e-41d7-811e-f094ca409512 | 2026-02-13T08:54:27-05:00 | MIL | 01950 | 2026-02-13T08:50:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1051 | 63 | 2026-02-14 |
| 7a1f986e-88ae-4124-b886-28cf112b1d61 | 2026-02-13T15:38:11-05:00 | LIN | 01640 | 2026-02-13T15:33:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 59 | 2026-02-14 |
| 917b8f1f-bfa4-45d3-84fb-456550631f42 | 2026-02-16T13:36:00-05:00 | MIL | 02029 | 2026-02-16T13:25:00-05:00 | MIL-1 | SC-07 | C-25-088 | 1052 | 61 | 2026-02-21 |
| db82227b-9458-4380-855c-cb5abbf503f6 | 2026-02-16T15:50:21-05:00 | MIL | 02074 | 2026-02-16T15:31:00-05:00 | MIL-1 | SC-07 | C-25-088 | 1052 | 48 | 2026-02-21 |
| 63d822be-901e-4366-b90e-c8ef31e4a2a3 | 2026-02-17T08:47:00-05:00 | DOV | 01378 | 2026-02-17T08:24:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 49 | 2026-02-21 |
| ad676dac-ba57-4879-805a-b3acf76cea4f | 2026-02-17T20:55:16-05:00 | ASH | 02013 | 2026-02-17T20:33:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 65 | 2026-02-21 |
| a03d7fac-dca0-4872-a0da-180eac9f112a | 2026-02-18T17:53:18-05:00 | MIL | 02184 | 2026-02-18T17:38:00-05:00 | MIL-2 | SC-07 | C-25-088 | 1052 | 64 | 2026-02-21 |
| c8c8c109-2886-4d96-9df5-27ba17513972 | 2026-02-19T03:45:19-05:00 | DOV | 01420 | 2026-02-18T11:31:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1033 | 59 | 2026-02-21 |
| 0d28c826-b22f-41f8-8140-3564e7b8197c | 2026-02-19T09:25:43-05:00 | LIN | 01644 | 2026-02-19T09:12:00-05:00 | LIN-2 | SC-03 | C-26-006 | 1054 | 61 | 2026-02-21 |
| dd7248cd-c3f0-4b20-97b2-0fd85d31919b | 2026-02-20T07:14:28-05:00 | MIL | 02263 | 2026-02-20T07:00:00-05:00 | MIL-2 | SC-12 | C-25-088 | 1052 | 50 | 2026-02-21 |
| c9f924bd-bf95-4cce-a6fc-c533200f233c | 2026-02-20T14:05:02-05:00 | ASH | 02044 | 2026-02-19T11:46:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 69 | 2026-02-21 |
| 2e7b51ef-4846-48b0-a0bd-c203c3d794c1 | 2026-02-20T14:44:21-05:00 | DOV | 01466 | 2026-02-18T12:56:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 64 | 2026-02-21 |
| 144a892f-f0a5-4cd6-98b2-076617dfa1a5 | 2026-02-20T20:09:14-05:00 | DOV | 01512 | 2026-02-20T19:55:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 53 | 2026-02-21 |
| 39bbf81c-edd5-463e-865e-993ae86c4f13 | 2026-02-21T10:41:58-05:00 | DOV | 01556 | 2026-02-21T10:29:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 73 | 2026-02-21 |
| 5965f062-b459-4314-8498-16f7ed5e18e3 | 2026-02-23T10:49:38-05:00 | LIN | 01745 | 2026-02-23T10:24:00-05:00 | LIN-2 | SC-15 | C-25-091 | 1054 | 38 | 2026-02-28 |
| 76992cd4-10be-48a7-bf43-c6aeb7691080 | 2026-02-23T11:38:28-05:00 | MIL | 02339 | 2026-02-23T11:27:00-05:00 | MIL-1 | SC-07 | C-26-006 | 1052 | 40 | 2026-02-28 |
| ae5cabd0-718b-4f7c-bf3e-dba671632064 | 2026-02-23T14:22:11-05:00 | LIN | 01800 | 2026-02-23T14:15:00-05:00 | LIN-2 | SC-15 | C-26-006 | 1054 | 62 | 2026-02-28 |
| bb9433b7-1e33-4b19-b9e9-031a05c5f255 | 2026-02-24T15:18:58-05:00 | MIL | 02342 | 2026-02-24T14:58:00-05:00 | MIL-2 | SC-12 | C-25-088 | 1051 | 73 | 2026-02-28 |
| 43ed427b-7404-45de-a826-4051b7ae1ac0 | 2026-02-25T01:38:33-05:00 | DOV | 01605 | 2026-02-23T11:58:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 70 | 2026-02-28 |
| bf4b1344-c0dc-4118-a8c8-82632ea5b0fa | 2026-02-25T08:10:41-05:00 | MIL | 02492 | 2026-02-25T08:03:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1051 | 72 | 2026-02-28 |
| ab7d9c20-f918-400d-8464-b2332475e5de | 2026-02-25T08:32:31-05:00 | MIL | 02568 | 2026-02-25T08:11:00-05:00 | MIL-2 | SC-07 | C-26-006 | 1054 | 66 | 2026-02-28 |
| da1a9f0c-4a08-4e17-b4ef-0a78f69997fb | 2026-02-25T10:10:53-05:00 | LIN | 01851 | 2026-02-25T09:54:00-05:00 | LIN-1 | SC-03 | C-25-091 | 1032 | 56 | 2026-02-28 |
| cc98c621-21a7-45a8-bdd3-54b66fc305ce | 2026-02-25T11:37:42-05:00 | LIN | 01900 | 2026-02-25T11:18:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1032 | 42 | 2026-02-28 |
| e535f6aa-d3c5-46b1-b539-1e9d82a6fef1 | 2026-02-25T12:25:20-05:00 | ASH | 02071 | 2026-02-24T11:57:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 61 | 2026-02-28 |
| 7dba346a-9b98-48cf-8b84-0b415703c818 | 2026-02-25T13:41:05-05:00 | LIN | 01955 | 2026-02-25T13:30:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 40 | 2026-02-28 |
| 2218b7f4-fc50-4d30-acb4-aa612fcb53d8 | 2026-02-25T15:05:22-05:00 | DOV | 01695 | 2026-02-25T14:48:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1033 | 61 | 2026-02-28 |
| 0bc34e15-34e3-4f8e-bd90-aa42e15c9af5 | 2026-02-26T15:18:30-05:00 | MIL | 02648 | 2026-02-26T14:55:00-05:00 | MIL-1 | SC-12 | C-26-006 | 1054 | 39 | 2026-02-28 |
| 48e21082-2f3c-4a89-b521-cea911eb36da | 2026-02-27T05:15:32-05:00 | ASH | 02099 | 2026-02-25T07:39:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 72 | 2026-02-28 |
| 22410c63-1feb-47e0-9384-bd4fc4df16c1 | 2026-02-27T07:04:42-05:00 | DOV | 01649 | 2026-02-25T10:05:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 53 | 2026-02-28 |
| 532047c4-1f10-41a8-8f30-2275f3a3dd5d | 2026-02-27T08:06:00-05:00 | LIN | 02052 | 2026-02-27T07:49:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 73 | 2026-02-28 |
| 3ebe3a02-f290-4453-8505-7467c272c791 | 2026-02-27T08:22:16-05:00 | MIL | 02767 | 2026-02-27T07:58:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1052 | 69 | 2026-02-28 |

… (601 more rows in the original file)

## design\_memo.docx

[Open the file](output/design_memo.docx) · Word document, 43 KB

**To:** Rachel Martin **Copy:** Tunde Jones **Work order:** WO-26-0388 **Needed by:** 22 September 2026

The database is built, the pilot tickets and office records load into it, and I have run the August 29 close on a test copy. Tunde can point the app at it once he makes **one change to the portal**, which he needs to know about by September 25 (page 2).

**August 29 close: 27 statements, S2026-000872 to S2026-000898, \$219,424.19 for 117 loads.** A second calculation, written separately from the database code, gave the same amount for every party. Another **20 loads scaled that week are not paid** because of the four problems marked below.

#### Where I said yes and no

| **Who asked**                                     | **Decision**                                           | **Why**                                                                                                                                                                                                                                |
|---------------------------------------------------|--------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Winona: refuse any load that goes over a contract | **No to refusing the ticket. Yes to never paying it.** | The wood is on the ground and the truck has gone. A refused ticket also stays at the front of the station’s queue and blocks every load behind it. The load is recorded as held, and no close can pay it until an amendment is signed. |
| Randy: an overnight summary for the portal        | **No.**                                                | Live pages are fast enough at seven years of loads: under 0.3 seconds for the largest owner. An overnight copy would also show members held or voided loads as they stood the day before.                                              |
| Randy: Floyd Dubois and the trust kept separate   | **Yes for money. Not for loads.**                      | Each sees only their own payments. Both see every load off the lot, because both own it. Randy should tell Floyd that.                                                                                                                 |
| Margaret: every statement number accounted for    | **Yes.**                                               | A number is used only if its statement is saved. A failed or repeated close uses none. One office screen query shows the count missing, which should always be zero.                                                                   |
| Winona: do not pick between two prices            | **Yes.**                                               | The load waits and shows her why. Nobody else is held up.                                                                                                                                                                              |
| Marvin’s draft                                    | **Kept the names and basic tables.**                   | Dropped four things: the refusal rule (jams the stations), monthly partitions (cannot stop a load being paid twice), rounded ownership percents (mis-split stumpage) and the portal sign-on (could show one member another’s figures). |

#### Who has to sort out what

| **Who** | **What**                                                                                                                                  | **Loads missed Aug 29** | **Loads waiting in all** |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|--------------------------|
| Ann     | Lot L-158: nobody is recorded for Mattamiscon’s 1/6 since August 16                                                                       | **7**                   | 11                       |
| Ann     | Contract C-26-035 has not been keyed                                                                                                      | **2**                   | 2                        |
| Ann     | C-25-088 is over: 223.845 MBF delivered, 189 authorised. C-26-019 is over: 153.040 delivered, 139 authorised. Both need signed amendments | **4** and 0             | 9 and 3                  |
| Winona  | C-26-027: two logging prices for RS SAW start August 24, \$155.25 and \$157.75                                                            | **7**                   | 11                       |
| Brandon | MIL-02086 arrived twice with different species on six logs. The first version is paid; somebody has to look at the paper                  | 0                       | 1                        |

**Order matters.** Run the August 29 close on production and let Winona check it before anyone fixes these. Otherwise more loads become payable and her figures will not match first_close.csv.

**If Winona’s figures differ,** check first whether she has nine loads that arrived late. Five were scaled the week before but came in after it was paid on paper (\$8,650.77). Four came in on Monday the 31st (\$6,735.67). YardTicket pays all nine in this close. They are listed on page 3.

**Before October 5** we also need: (1) from Ann and Winona, the records for every other contract, including board feet already delivered on each, or the over-volume check will be wrong; (2) from Tunde, the pilot tickets received after September 5, 4:31 pm, which are not in the folder; (3) from infrastructure, passwords and one nightly job.

#### For Tunde: what you have to change

**The portal must run each page inside one transaction.** PgBouncer is in transaction mode, so with autocommit on, set_viewer and the queries after it can each land on a different connection. If the viewer were remembered on the connection, the next person to get it would see somebody else’s figures. So the viewer now lasts only until the transaction ends:

> BEGIN;  
> SELECT yt.set_viewer(:party_no);  
> -- the page’s two or three queries  
> COMMIT;

If you miss a place, that page comes back empty. It never shows the wrong party. No names, arguments or columns have changed. The stations need no change.

Smaller things to know:

- **Close button.** Double clicks are safe: the second returns 0. But the database will close any Saturday it is given, including one that has not happened yet, and a close is final. Offer only the last finished week.

- **Dates in filters.** The server runs in UTC. Send an offset with scaled_at filters (2026-08-01T00:00-04:00) or evening loads fall on the wrong day.

- **Co-owners’ lines.** net_bf on a statement line is the whole load for that species and product. Do not add it up across co-owners. amount is the owner’s share.

- **Voiding.** office.waiting_tickets has no ticket_id, as you specified. office.tickets has one. office.review_list shows both versions of a disputed ticket.

- **Pilot tickets since September 5.** Send them through yt.post_ticket in the order they were first received, after load.sql. Overlap does no harm: anything already loaded comes back duplicate.

#### Setting it up

> createdb -O yt_deploy yardticket  
> psql -U yt_deploy -d yardticket -f build.sql  
> psql -U yt_deploy -d yardticket -f load.sql  
> psql -U office_app -d yardticket -c "SELECT yt.close_week('2026-08-29', 'W. Taylor')"

Run them from the folder that holds load.sql and data. Each script finishes or leaves nothing behind. The last line is the close, and returns 27.

#### Until the phase 2 screens exist

Run these in psql as yt_deploy. No application login can.

> SET ROLE yt_owner;  
> -- contract, new total MBF, date signed, who entered it  
> SELECT yt.amend_contract('C-25-088', 240, '2026-09-21', 'T. Jones');  
> -- the review number comes from office.review_list  
> SELECT yt.settle_review(1, 'Paper shows RS. First version stands.', 'B. Arnold');

The figures are examples. The first records the amendment, releases the loads it covers in the order they arrived, and returns how many. Contracts, owners, prices and truckers are keyed as office_app. Loads waiting on them are rechecked at once and go on the next close. The office cannot change an authorised volume, only enter it when the contract is first keyed.

#### What happens to a ticket

| **What arrives**                                                     | **Answer** | **What is kept**                                                                                                         |
|----------------------------------------------------------------------|------------|--------------------------------------------------------------------------------------------------------------------------|
| A new ticket                                                         | accepted   | Posted, and paid on the next close if it can be priced and split                                                         |
| Contract not keyed, trucker not on file, or contract over its volume | held       | Posted and counted against volume. Released when the cause is fixed                                                      |
| The same ticket again, even with a new client_ref                    | duplicate  | Nothing new. The content is compared, not the whole message, since attempt, sent_at and queue_depth differ on every send |
| A ticket number already used, with different content                 | review     | The first stands and can be paid. The second is kept in full beside it                                                   |
| Something that cannot be read as a ticket                            | review     | The whole message, with the reason. An error here would jam the queue for good                                           |

In August, 61 of the 299 pilot tickets in the gateway log were sent more than once, up to four times, and 15 came back under new references after the two tablets were rebuilt. Only a deadlock, a lock wait over 8 seconds or a server fault raises an error, and a retry is right for those. Loads on one contract are posted one at a time, so Milford and Lincoln cannot both use the last of its volume.

#### How the money is worked

- Scale day, season, price day and settlement week are all Bangor dates. In UTC, 24 pilot tickets change day.

- Ownership is stored as the deed fraction. The old percent column is not used: three owners at 33.33 do not make 100.

- The newest price that has started by the scale day applies. If it has a Through date that has passed, the load waits. It does not fall back to an older price. No pilot load is affected, but Winona should know it works this way.

- Every statement line keeps the price, rate and deed share used. office.statement_audit takes it back to the ticket and price, and office.ticket_logs to the logs. Power BI can read both, so an auditor does not need IT.

- Voiding a paid ticket takes back each line exactly on the next close. Tickets paid on paper are never paid or reversed. Voiding also gives the volume back, which can release held loads.

#### Who can see what

The portal has no access to any table, only the three views, and each view checks every row against the rules in section 6. A forester’s agreement is checked against today’s Bangor date, so access ends the day after it does. TINs and bank details sit in a separate table that only office_app can read. No application login can change or delete a posted ticket, log line or statement.

#### Seven years of loads, measured

I filled a copy with made-up loads to the expected size: **594,868 loads, 36.9 million log lines, 5.7 million statement lines**, which is seven years starting at 74,880 a year and growing 4%. It takes 5.6 GB of your 600 GB. The test machine had 1 CPU and a 2 GB database cache, against 8 and 8 GB on db-bgr-02, so production should be no slower. “First” is the first run after a restart with nothing in memory. For posting it is the slowest load.

| **What**                                                              | **Target**    | **First**      | **Typical**  |
|-----------------------------------------------------------------------|---------------|----------------|--------------|
| my_tickets, newest 50: largest owner, 130,806 loads                   | 300 ms        | 26 ms          | 3 ms         |
| my_tickets, newest 50: largest forester, 290 agreements, 65,426 loads | 300 ms        | 9 ms           | 1 ms         |
| my_tickets, newest 50: small owner, 30 loads from 2021–22             | 300 ms        | 8 ms           | 1 ms         |
| my_lot_volume, one season: largest owner                              | 1 second      | 249 ms         | 141 ms       |
| my_lot_volume, one season: largest forester                           | 1 second      | 65 ms          | 59 ms        |
| my_statement_lines, one week: largest owner, 1,107 lines              | none set      | 23 ms          | 10 ms        |
| post_ticket: 120 loads from two yards, done in 0.5 seconds            | 1 second each | 97 ms slowest  | 7 ms         |
| close_week: 4,870 loads, 617 statements                               | 2 minutes     | 3.9 seconds    | —            |
| post_ticket while that close ran, 1,050 loads                         | keeps going   | 376 ms slowest | 7 ms         |
| office.waiting_tickets, with a full week not yet closed               | none set      | 446 ms         | about 450 ms |
| Power BI: volume by yard, species and month, all seven years          | none set      | 761 ms         | about 750 ms |

**Not tested:** PgBouncer itself, which I did not have. I tested the portal rules on ordinary connections, with and without a transaction. Try one portal page through port 6432 before October 5.

#### Keeping seven years and no more

Infrastructure should schedule SET ROLE yt_owner; SELECT \* FROM yt.nightly(); as yt_deploy. It removes statements and tickets past seven years and keeps the list of removed statement numbers, so Margaret’s run stays complete. A ticket stays until the last statement that mentions it can go. Clearing a three-month backlog of 18,817 loads took 5 seconds. Marvin split the tables by month to make this easy. PostgreSQL cannot then enforce one ticket number per yard and season across the months, and that rule stops a load being paid twice.

#### If Winona’s figures differ from mine

- **Five loads scaled August 20–21 reached us August 25**, after that week was paid on paper: ASH-01013, ASH-01048, LIN-01335, LIN-01384, LIN-01395. They are in this close, \$8,650.77 in all.

- **Four loads scaled August 29 reached us on Monday the 31st.** LIN-01965 at 4:23 pm and LIN-02052 at 8:04 pm may be after she worked the week (\$3,509.95). ASH-01323 and ASH-01336 came before 5 am (\$3,225.72).

- **A few cents between co-owners** means the percent column was used, not the deed fraction. **L-133** changed hands: Olamon Stream is paid for loads to August 25, Great Works from the 26th.

## exceptions.csv

[Open the file](output/exceptions.csv) · CSV table, 19 KB

| yard | ticket\_no | season | scaled\_at | received\_at | contract\_no | net\_bf | what\_happened | reason | who\_sorts\_it\_out | what\_they\_do | missed\_aug\_29\_close | client\_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DOV | 01395 | S26 | 2026-08-24 09:23 | 2026-08-25 23:28 | C-26-022 | 5605 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | Yes | ddfb998e-cc83-4d45-8872-c9d2b007dfea |
| DOV | 01419 | S26 | 2026-08-24 11:10 | 2026-08-26 09:11 | C-26-022 | 4245 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | Yes | 56c0ff59-6a42-443e-882d-b8757c10d6db |
| DOV | 01586 | S26 | 2026-08-26 16:05 | 2026-08-26 16:29 | C-26-022 | 3680 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | Yes | 880b2e3b-251f-496a-95db-559c72e9cecc |
| DOV | 01604 | S26 | 2026-08-26 19:06 | 2026-08-26 19:22 | C-26-022 | 3545 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | Yes | 427110a2-9d2a-4624-ba8f-373559176afb |
| DOV | 01767 | S26 | 2026-08-28 11:31 | 2026-08-28 11:51 | C-26-022 | 4630 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | Yes | cff200f1-2b23-4c26-b19e-3ba6d3cf8ec0 |
| DOV | 01755 | S26 | 2026-08-28 10:06 | 2026-08-29 00:16 | C-26-022 | 5270 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | Yes | 89ef0e94-f3b4-452a-aa3f-1559724781dd |
| DOV | 01828 | S26 | 2026-08-29 07:17 | 2026-08-29 07:38 | C-26-022 | 4470 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | Yes | b865ce5f-4489-48cd-b8c4-3b3f474453c5 |
| ASH | 01196 | S26 | 2026-08-27 10:06 | 2026-08-27 10:27 | C-26-035 | 4180 | Posted, held | Contract C-26-035 has not been keyed. Lot, owner, contractor and prices are unknown. | Ann Stephens, landowner services | Key the contract, and its prices with Accounting. The load goes on the next close. | Yes | ea1a7de1-e2a6-401e-91c3-466c8ca4dcdb |
| ASH | 01272 | S26 | 2026-08-28 14:07 | 2026-08-28 14:31 | C-26-035 | 4895 | Posted, held | Contract C-26-035 has not been keyed. Lot, owner, contractor and prices are unknown. | Ann Stephens, landowner services | Key the contract, and its prices with Accounting. The load goes on the next close. | Yes | ae987f3d-970d-4ac9-8f57-299b44842cac |
| MIL | 02541 | S26 | 2026-08-29 12:25 | 2026-08-29 12:50 | C-25-088 | 2540 | Posted, held | C-25-088 is over its authorised volume of 189 MBF. This load brings it to 191.420 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | Yes | 5fe0d3a0-0520-497a-9049-3b0b6ae86726 |
| MIL | 02580 | S26 | 2026-08-29 16:19 | 2026-08-29 16:37 | C-25-088 | 3370 | Posted, held | C-25-088 is over its authorised volume of 189 MBF. This load brings it to 194.790 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | Yes | 989d3200-134b-4b8e-b1c1-42e5ac100119 |
| MIL | 02617 | S26 | 2026-08-29 20:14 | 2026-08-29 20:33 | C-25-088 | 5290 | Posted, held | C-25-088 is over its authorised volume of 189 MBF. This load brings it to 200.080 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | Yes | b41cf1b6-a150-4e40-a31f-1fc4b6404ba5 |
| MIL | 02139 | S26 | 2026-08-27 07:00 | 2026-08-31 06:52 | C-25-088 | 4270 | Posted, held | C-25-088 is over its authorised volume of 189 MBF. This load brings it to 204.350 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | Yes | e6ffe8f6-9cdc-413c-bf23-18bb862931cd |
| LIN | 01664 | S26 | 2026-08-25 11:56 | 2026-08-25 12:08 | C-26-027 | 4395 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | Yes | 7e8bce80-f20a-4137-8536-cd1012e45623 |
| LIN | 01644 | S26 | 2026-08-25 11:49 | 2026-08-27 11:07 | C-26-027 | 5705 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | Yes | cc03699c-218c-49c9-8449-935c8f99bfcb |
| MIL | 02302 | S26 | 2026-08-27 19:55 | 2026-08-27 19:59 | C-26-027 | 4180 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | Yes | 261f9696-0c4b-4b9d-8c82-d0bb6e24f62a |
| MIL | 02210 | S26 | 2026-08-27 10:56 | 2026-08-27 21:26 | C-26-027 | 5845 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | Yes | 5b6959c2-df22-4726-ae98-0e5e1b478850 |
| LIN | 01879 | S26 | 2026-08-28 12:39 | 2026-08-28 12:46 | C-26-027 | 4105 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | Yes | 8a0313a3-55ec-44b3-805b-4a7a9944c5dd |
| LIN | 01925 | S26 | 2026-08-29 06:11 | 2026-08-29 06:19 | C-26-027 | 5740 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | Yes | 546ae553-e53f-4142-84a2-7c04522a7799 |
| LIN | 01958 | S26 | 2026-08-29 10:53 | 2026-08-29 11:13 | C-26-027 | 4305 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | Yes | 42432384-12a3-453d-919e-f6b4b66762b2 |
| MIL | 02086 | S26 | 2026-08-26 10:21 | 2026-08-28 07:41 | C-26-015 | 5245 | Not posted: on the review list | Second version of a ticket already on file. Logs 4, 7, 8, 9, 10 and 12 are BF here and RS on the first version; board feet are the same. The first version stands and is paid on the Aug 29 close. | Brandon Arnold, yard operations | Check the printed ticket. If the first version is wrong, void it and write a new ticket; the next close takes the payment back. Then tell Tunde to clear the review item. | No | 44876b74-0b65-4d39-ae6e-ae9d1f8dd00e |
| DOV | 01908 | S26 | 2026-09-01 08:10 | 2026-09-01 08:33 | C-26-022 | 4900 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | No, scaled after Aug 29 | 9186d356-6eb2-4dbc-ad1e-657899eaae42 |
| DOV | 01928 | S26 | 2026-09-01 13:33 | 2026-09-01 13:49 | C-26-022 | 5100 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | No, scaled after Aug 29 | f0809d49-9c84-461d-9dcc-58107c082dac |
| DOV | 02050 | S26 | 2026-09-03 07:41 | 2026-09-03 07:46 | C-26-022 | 3030 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | No, scaled after Aug 29 | 642ea38e-8fa7-4c33-88b2-896518fbdcdf |
| DOV | 01998 | S26 | 2026-09-02 15:20 | 2026-09-03 10:22 | C-26-022 | 5240 | Posted, waiting | Owners on file for lot L-158 add up to 5/6 from 2026-08-16. Mattamiscon Land Company (1013) held 1/6 through 2026-08-15 and nobody is recorded after. | Ann Stephens, landowner services | Record who has held the missing 1/6 since 2026-08-16. The load goes on the next close. | No, scaled after Aug 29 | 5539b0b7-f73a-44da-9e36-ebef9c8c0acd |
| MIL | 02680 | S26 | 2026-08-31 08:44 | 2026-08-31 08:59 | C-25-088 | 4190 | Posted, held | C-25-088 is over its authorised volume of 189 MBF. This load brings it to 208.540 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | No, scaled after Aug 29 | 55300ba8-12e1-4299-afde-68480cce30b4 |
| MIL | 02883 | S26 | 2026-09-03 07:26 | 2026-09-03 07:40 | C-25-088 | 3770 | Posted, held | C-25-088 is over its authorised volume of 189 MBF. This load brings it to 212.310 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | No, scaled after Aug 29 | dfe2e0b8-fdf3-46b7-aef5-8b1d1eeee168 |
| MIL | 02958 | S26 | 2026-09-03 13:05 | 2026-09-03 13:28 | C-25-088 | 3100 | Posted, held | C-25-088 is over its authorised volume of 189 MBF. This load brings it to 215.410 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | No, scaled after Aug 29 | 60fb8c5c-48e2-486b-b4b8-dedc7ebb433e |
| MIL | 02990 | S26 | 2026-09-03 17:17 | 2026-09-03 17:25 | C-25-088 | 4530 | Posted, held | C-25-088 is over its authorised volume of 189 MBF. This load brings it to 219.940 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | No, scaled after Aug 29 | 5cdf0e4a-a787-4158-9506-565265d54449 |
| MIL | 03003 | S26 | 2026-09-03 20:56 | 2026-09-03 21:00 | C-25-088 | 3905 | Posted, held | C-25-088 is over its authorised volume of 189 MBF. This load brings it to 223.845 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | No, scaled after Aug 29 | e281644f-9af6-48f9-b144-d4cff6361ce1 |
| LIN | 02236 | S26 | 2026-09-02 12:00 | 2026-09-02 12:19 | C-26-019 | 3570 | Posted, held | C-26-019 is over its authorised volume of 139 MBF. This load brings it to 142.390 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | No, scaled after Aug 29 | 1ad9cca0-58fd-432a-9273-0a9b79a1f3d7 |
| LIN | 02261 | S26 | 2026-09-02 19:14 | 2026-09-02 19:30 | C-26-019 | 5875 | Posted, held | C-26-019 is over its authorised volume of 139 MBF. This load brings it to 148.265 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | No, scaled after Aug 29 | 1a532b07-7c8d-43e4-94d1-5ddf54c1f05f |
| LIN | 02279 | S26 | 2026-09-04 07:17 | 2026-09-04 07:32 | C-26-019 | 4775 | Posted, held | C-26-019 is over its authorised volume of 139 MBF. This load brings it to 153.040 MBF in order received. | Ann Stephens, landowner services; then Tunde Jones | Get an amendment signed and send it to Tunde, who enters it. The loads it covers go on the next close. | No, scaled after Aug 29 | b826f2e4-940f-4539-be7b-a4d3c990a175 |
| LIN | 02131 | S26 | 2026-08-31 17:30 | 2026-08-31 17:36 | C-26-027 | 4170 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | No, scaled after Aug 29 | a4ebe060-f007-4837-89f2-c098f9f29f81 |
| MIL | 02774 | S26 | 2026-09-01 13:17 | 2026-09-01 13:34 | C-26-027 | 5900 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | No, scaled after Aug 29 | 7bc4f95d-64ac-4ba5-8c6b-3bd84e0c9977 |
| MIL | 02809 | S26 | 2026-09-02 07:36 | 2026-09-02 08:00 | C-26-027 | 5600 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | No, scaled after Aug 29 | 9dc389cb-b208-4f98-a1cc-ff66ba62f62a |
| MIL | 03034 | S26 | 2026-09-04 13:53 | 2026-09-04 14:16 | C-26-027 | 5570 | Posted, waiting | Two LOGGING prices for RS SAW on C-26-027 both start 2026-08-24: \$155.25 (fuel adj) and \$157.75 (per 8/21 call). Neither has been picked. | Winona Taylor, controller | Delete the wrong price line. The load goes on the next close. | No, scaled after Aug 29 | 08947d50-a4b4-4114-bea1-59ea4bec0db6 |
| MIL | 02199 | S26 | 2026-08-27 09:14 | 2026-08-28 07:41 | C-25-088 | 3880 | Not posted: second copy | Re-sent when the Milford tablet was re-imaged on Aug 28. Same in every particular as the copy received Aug 27, which is paid on the Aug 29 close. | Nobody | Nothing. The load is counted once. | No | f2eaf373-aedf-4b30-bfde-935bcccee982 |
| MIL | 02157 | S26 | 2026-08-27 07:22 | 2026-08-28 07:41 | C-26-011 | 3075 | Not posted: second copy | Re-sent when the Milford tablet was re-imaged on Aug 28. Same in every particular as the copy received Aug 27, which is paid on the Aug 29 close. | Nobody | Nothing. The load is counted once. | No | 1c8f68bb-6eef-4832-ad54-0574c53c079e |
| MIL | 02236 | S26 | 2026-08-27 13:43 | 2026-08-28 07:41 | C-26-011 | 4835 | Not posted: second copy | Re-sent when the Milford tablet was re-imaged on Aug 28. Same in every particular as the copy received Aug 27, which is paid on the Aug 29 close. | Nobody | Nothing. The load is counted once. | No | be5f6d8a-bffa-49c1-9bd7-cac0e4d81c02 |
| MIL | 02108 | S26 | 2026-08-26 10:32 | 2026-08-28 07:41 | C-26-014 | 4580 | Not posted: second copy | Re-sent when the Milford tablet was re-imaged on Aug 28. Same in every particular as the copy received Aug 26, which is paid on the Aug 29 close. | Nobody | Nothing. The load is counted once. | No | 965beb3f-7042-4423-8c8c-0db19fac5053 |
| MIL | 02248 | S26 | 2026-08-27 15:52 | 2026-08-28 07:42 | C-26-015 | 4270 | Not posted: second copy | Re-sent when the Milford tablet was re-imaged on Aug 28. Same in every particular as the copy received Aug 27, which is paid on the Aug 29 close. | Nobody | Nothing. The load is counted once. | No | d1864f76-88be-416a-b6a6-7268d50bbfac |
| MIL | 02269 | S26 | 2026-08-27 17:14 | 2026-08-28 07:42 | C-26-015 | 2800 | Not posted: second copy | Re-sent when the Milford tablet was re-imaged on Aug 28. Same in every particular as the copy received Aug 27, which is paid on the Aug 29 close. | Nobody | Nothing. The load is counted once. | No | c82b4b83-bd18-4747-a159-992bedb4856c |
| LIN | 01271 | S26 | 2026-08-19 09:57 | 2026-08-25 13:04 | C-26-017 | 5750 | Not posted: second copy | Re-sent when the Lincoln tablet was re-imaged on Aug 25. Same in every particular as the copy received Aug 19, which was paid on paper for week ending 2026-08-22. | Nobody | Nothing. The load is counted once. | No | 739c6131-1790-4a15-9ae0-1f1bf5d688d7 |
| LIN | 01301 | S26 | 2026-08-20 08:05 | 2026-08-25 13:04 | C-26-017 | 4405 | Not posted: second copy | Re-sent when the Lincoln tablet was re-imaged on Aug 25. Same in every particular as the copy received Aug 20, which was paid on paper for week ending 2026-08-22. | Nobody | Nothing. The load is counted once. | No | 8efd1939-9a65-45be-91f9-6cc1439e630e |
| LIN | 01348 | S26 | 2026-08-21 06:42 | 2026-08-25 13:05 | C-26-019 | 3545 | Not posted: second copy | Re-sent when the Lincoln tablet was re-imaged on Aug 25. Same in every particular as the copy received Aug 21, which was paid on paper for week ending 2026-08-22. | Nobody | Nothing. The load is counted once. | No | 9c01ae4e-5598-4ca3-9c44-df7f0a8efef9 |
| LIN | 01453 | S26 | 2026-08-22 11:10 | 2026-08-25 13:05 | C-26-019 | 3965 | Not posted: second copy | Re-sent when the Lincoln tablet was re-imaged on Aug 25. Same in every particular as the copy received Aug 22, which was paid on paper for week ending 2026-08-22. | Nobody | Nothing. The load is counted once. | No | 39f124d5-f2a8-4e20-9603-2f7943238c3c |
| LIN | 01325 | S26 | 2026-08-20 12:05 | 2026-08-25 13:05 | C-26-027 | 6085 | Not posted: second copy | Re-sent when the Lincoln tablet was re-imaged on Aug 25. Same in every particular as the copy received Aug 20, which was paid on paper for week ending 2026-08-22. | Nobody | Nothing. The load is counted once. | No | 3ab59588-283c-4e49-b43a-04ce60c5fb24 |
| LIN | 01249 | S26 | 2026-08-19 09:38 | 2026-08-25 13:05 | C-26-027 | 5790 | Not posted: second copy | Re-sent when the Lincoln tablet was re-imaged on Aug 25. Same in every particular as the copy received Aug 20, which was paid on paper for week ending 2026-08-22. | Nobody | Nothing. The load is counted once. | No | f701ec72-33ca-465f-b91c-eaa15096e367 |
| MIL | 02302 | S26 | 2026-08-27 19:55 | 2026-08-28 07:42 | C-26-027 | 4180 | Not posted: second copy | Re-sent when the Milford tablet was re-imaged on Aug 28. Same in every particular as the copy received Aug 27, which is listed separately as waiting. | Nobody | Nothing. The load is counted once. | No | 0d2754a7-3a2a-46e9-bbc4-d37e66e11f5d |

… (the rest is in the original file)

## first\_close.csv

[Open the file](output/first_close.csv) · CSV table, 1 KB

| statement\_no | party\_no | name | amount |
|---|---|---|---|
| S2026-000872 | 1001 | Passadumkeag Heritage Timberlands LLC | 12806.30 |
| S2026-000873 | 1002 | Floyd Dubois | 3848.73 |
| S2026-000874 | 1003 | Dubois Family Trust | 5388.53 |
| S2026-000875 | 1004 | Cold Stream Pond Woodlots LLC | 12345.98 |
| S2026-000876 | 1005 | Sebec Ridge Land Trust | 8666.62 |
| S2026-000877 | 1006 | Olamon Stream Realty Trust | 956.01 |
| S2026-000878 | 1007 | Birch Point Woodlands LLC | 7192.32 |
| S2026-000879 | 1008 | Third Branch Holdings LLC | 3057.66 |
| S2026-000880 | 1009 | Schoodic View Family LP | 9161.46 |
| S2026-000881 | 1010 | Great Works Forestry Fund LP | 4922.82 |
| S2026-000882 | 1011 | Nahma Acres Inc | 10506.15 |
| S2026-000883 | 1013 | Mattamiscon Land Company | 4938.74 |
| S2026-000884 | 1014 | Upper Cross Realty | 7912.58 |
| S2026-000885 | 1015 | Hathorn Brook Trust No. 1 | 2044.38 |
| S2026-000886 | 1016 | Hathorn Brook Trust No. 2 | 2044.22 |
| S2026-000887 | 1017 | Hathorn Brook Trust No. 3 | 2044.22 |
| S2026-000888 | 1018 | Machias Headwaters LLC | 5736.54 |
| S2026-000889 | 1019 | Ragged Mountain Woodland Co-ownership | 1528.64 |
| S2026-000890 | 1031 | Alder Stream Logging Inc | 11247.78 |
| S2026-000891 | 1032 | Burnt Land Harvesting LLC | 20896.87 |
| S2026-000892 | 1033 | Hardscrabble Timber Harvesting Inc | 23006.14 |
| S2026-000893 | 1034 | Squa Pan Mechanical Logging | 12059.10 |
| S2026-000894 | 1035 | Two Rivers Cut-to-Length LLC | 18677.52 |
| S2026-000895 | 1051 | Pea Cove Trucking | 4735.30 |
| S2026-000896 | 1052 | Stud Mill Road Haulage LLC | 4420.54 |
| S2026-000897 | 1053 | Northern Tier Log Transport | 4582.22 |
| S2026-000898 | 1054 | Black Cap Trucking Inc | 14696.82 |

## load.sql

[Open the file](output/load.sql) · SQL code, 6 KB

```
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
```
