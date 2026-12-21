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
               AND t.scale_day >= o.owned_from AND (o.owned_to IS NULL OR t.scale_day <= o.owned_to)
      UNION SELECT f.forester_no FROM yt.lot_owner o
              JOIN yt.forester_agreement f ON f.lot_no = o.lot_no AND f.owner_no = o.owner_no
             WHERE o.lot_no = c.lot_no
               AND t.scale_day >= o.owned_from AND (o.owned_to IS NULL OR t.scale_day <= o.owned_to)
    ) v(viewer_no)
   WHERE t.ticket_id = ANY (p_tickets) AND v.viewer_no IS NOT NULL
  ON CONFLICT DO NOTHING;
$$;

-- Office edits that tickets already on file depend on.
CREATE FUNCTION yt.contract_changed() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, yt, pg_temp AS $$
BEGIN
  IF TG_OP = 'UPDATE' THEN
    IF NEW.contract_no <> OLD.contract_no THEN
      RAISE EXCEPTION 'A contract number cannot be changed' USING ERRCODE = 'restrict_violation';
    END IF;
    IF (NEW.lot_no, NEW.contractor_no) IS DISTINCT FROM (OLD.lot_no, OLD.contractor_no)
       AND EXISTS (SELECT FROM yt.ticket WHERE contract_no = OLD.contract_no AND paid_week IS NOT NULL) THEN
      RAISE EXCEPTION 'Contract % has paid loads; its lot and contractor are fixed', OLD.contract_no
        USING ERRCODE = 'restrict_violation';
    END IF;
  END IF;
  PERFORM yt.lock_settle(false);
  PERFORM yt.lock_contract(NEW.contract_no);
  PERFORM pg_advisory_xact_lock_shared(hashtextextended('yt.lot:' || NEW.lot_no, 0));
  PERFORM yt.set_holds(NEW.contract_no);
  PERFORM yt.index_viewers(ARRAY(SELECT ticket_id FROM yt.ticket WHERE contract_no = NEW.contract_no));
  RETURN NULL;
END $$;
CREATE TRIGGER contract_changed AFTER INSERT OR UPDATE ON yt.contract
  FOR EACH ROW EXECUTE FUNCTION yt.contract_changed();

CREATE FUNCTION yt.lot_party_changed() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, yt, pg_temp AS $$
DECLARE v_overlap integer;
BEGIN
  PERFORM yt.lock_settle(false);
  PERFORM pg_advisory_xact_lock(hashtextextended('yt.lot:' || NEW.lot_no, 0));
  -- The same owner, or the same agreement, may not be on file twice for one day.
  -- Checked here under the lot lock: an exclusion constraint would need a GiST
  -- index on lot_no, and the planner then picks it for lookups 100 times slower.
  IF TG_TABLE_NAME = 'lot_owner' THEN
    SELECT count(*) INTO v_overlap FROM yt.lot_owner o
     WHERE o.lot_no = NEW.lot_no AND o.owner_no = NEW.owner_no
       AND daterange(o.owned_from, o.owned_to, '[]') && daterange(NEW.owned_from, NEW.owned_to, '[]');
  ELSE
    SELECT count(*) INTO v_overlap FROM yt.forester_agreement f
     WHERE f.lot_no = NEW.lot_no AND f.owner_no = NEW.owner_no AND f.forester_no = NEW.forester_no
       AND daterange(f.from_date, f.to_date, '[]') && daterange(NEW.from_date, NEW.to_date, '[]');
  END IF;
  IF v_overlap > 1 THEN
    RAISE EXCEPTION 'Lot % already has a line for this party with overlapping dates', NEW.lot_no
      USING ERRCODE = 'exclusion_violation', TABLE = TG_TABLE_NAME;
  END IF;
  PERFORM yt.index_viewers(ARRAY(
    SELECT t.ticket_id FROM yt.contract c JOIN yt.ticket t USING (contract_no) WHERE c.lot_no = NEW.lot_no));
  RETURN NULL;
END $$;
CREATE TRIGGER lot_party_changed AFTER INSERT OR UPDATE ON yt.lot_owner
  FOR EACH ROW EXECUTE FUNCTION yt.lot_party_changed();
CREATE TRIGGER lot_party_changed AFTER INSERT OR UPDATE ON yt.forester_agreement
  FOR EACH ROW EXECUTE FUNCTION yt.lot_party_changed();

CREATE FUNCTION yt.party_added() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, yt, pg_temp AS $$
DECLARE v_contract text;
BEGIN
  PERFORM pg_advisory_xact_lock(hashtextextended('yt.trucker:' || NEW.party_no, 0));
  FOR v_contract IN SELECT DISTINCT contract_no FROM yt.ticket
                     WHERE status = 'held' AND trucker_no = NEW.party_no AND contract_no IS NOT NULL
                     ORDER BY 1 LOOP
    PERFORM yt.lock_settle(false);
    PERFORM yt.lock_contract(v_contract);
    PERFORM yt.set_holds(v_contract);
  END LOOP;
  RETURN NULL;
END $$;
CREATE TRIGGER party_added AFTER INSERT ON yt.party
  FOR EACH ROW EXECUTE FUNCTION yt.party_added();

-- A price that a closed statement was worked from is evidence. It can be given
-- a Through date or a note; a new rate is a new line. (Deleting one is stopped
-- by the foreign key from statement_line.)
CREATE FUNCTION yt.price_used() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, yt, pg_temp AS $$
BEGIN
  IF (NEW.contract_no, NEW.pay_role, NEW.species, NEW.product, NEW.rate, NEW.from_date)
       IS DISTINCT FROM (OLD.contract_no, OLD.pay_role, OLD.species, OLD.product, OLD.rate, OLD.from_date)
     AND EXISTS (SELECT FROM yt.statement_line WHERE price_id = OLD.price_id) THEN
    RAISE EXCEPTION 'This price has been paid on and is fixed. Add a new line instead.'
      USING ERRCODE = 'restrict_violation';
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER price_used BEFORE UPDATE ON yt.price
  FOR EACH ROW EXECUTE FUNCTION yt.price_used();

-- ---------------------------------------------------------------------
-- 9. Receiving tickets
-- ---------------------------------------------------------------------

-- Does the work for post_ticket and for the pilot load, so pilot tickets go
-- through exactly the same checks as live ones.
CREATE FUNCTION yt.receive_ticket(p jsonb, p_received_at timestamptz, p_paper_week date) RETURNS jsonb
LANGUAGE plpgsql
SET search_path = pg_catalog, yt, pg_temp
SET timezone = 'America/New_York'      -- a time sent without an offset is Bangor time
SET lock_timeout = '8s'                -- give up before the station's 10 seconds; it will resend
AS $$
DECLARE
  v_body     jsonb;      -- the ticket without the fields that change when it is sent again or rebuilt
  v_ref      uuid;
  v_yard     text;
  v_no       text;
  v_scaled   timestamptz;
  v_contract text;
  v_trucker  integer;
  v_lot      text;
  v_id       bigint;
  v_first    yt.ticket;
  v_status   text;
  v_reason   text;
  v_problem  text;
  v_state    text;
BEGIN
  v_body := CASE WHEN jsonb_typeof(p) = 'object'
                 THEN p - '{client_ref,attempt,sent_at,queue_depth,app_version}'::text[]
                 ELSE coalesce(p, 'null'::jsonb) END;
  BEGIN
    v_ref      := (p->>'client_ref')::uuid;
    v_yard     := p->>'yard';
    v_no       := p->>'ticket_no';
    v_scaled   := (p->>'scaled_at')::timestamptz;
    v_contract := nullif(upper(btrim(p->>'contract_no')), '');
    v_trucker  := (p->>'trucker_no')::integer;

    IF v_ref IS NULL OR v_scaled IS NULL OR v_trucker IS NULL
       OR v_no IS NULL OR v_no !~ '^\d{5}$'
       OR p->>'scaled_at' !~ '^\d{4}-\d\d-\d\d[T ]\d\d:\d\d'     -- 'now' and 'infinity' are valid to PostgreSQL
       OR NOT EXISTS (SELECT FROM yt.yard WHERE yard = v_yard)
       OR jsonb_typeof(p->'logs') IS DISTINCT FROM 'array' OR jsonb_array_length(p->'logs') = 0 THEN
      RAISE EXCEPTION 'The message is not a complete ticket' USING ERRCODE = 'data_exception';
    END IF;

    IF NOT EXISTS (SELECT FROM yt.party WHERE party_no = v_trucker) THEN
      PERFORM pg_advisory_xact_lock_shared(hashtextextended('yt.trucker:' || v_trucker, 0));
    END IF;
    IF v_contract IS NOT NULL THEN
      PERFORM yt.lock_contract(v_contract);
      SELECT lot_no INTO v_lot FROM yt.contract WHERE contract_no = v_contract;
      IF FOUND THEN
        PERFORM pg_advisory_xact_lock_shared(hashtextextended('yt.lot:' || v_lot, 0));
      END IF;
    END IF;

    -- If this ticket is being posted on another connection right now, the
    -- insert waits for that one to finish and then does nothing.
    INSERT INTO yt.ticket (client_ref, scaled_at, received_at, paper_week, trucker_no, net_bf,
                           yard, ticket_no, station, scaler, contract_no, status, hold_reason)
    SELECT v_ref, v_scaled, coalesce(p_received_at, clock_timestamp()), p_paper_week, v_trucker,
           (SELECT sum((l->>'net_bf')::integer) FROM jsonb_array_elements(p->'logs') l),
           v_yard, v_no, p->>'station', p->>'scaler', v_contract,
           CASE WHEN v_contract IS NULL THEN 'held' ELSE 'accepted' END,
           CASE WHEN v_contract IS NULL THEN 'No contract number on the ticket' END
     WHERE NOT EXISTS (SELECT FROM yt.ticket WHERE client_ref = v_ref)
       AND NOT EXISTS (SELECT FROM yt.ticket WHERE ticket_no = v_no AND yard = v_yard
                          AND season = yt.season_of((v_scaled AT TIME ZONE 'America/New_York')::date))
    ON CONFLICT DO NOTHING
    RETURNING ticket_id INTO v_id;

    IF v_id IS NOT NULL THEN
      INSERT INTO yt.ticket_line (ticket_id, log_no, species, product, length_ft, dia_in, gross_bf, defect_bf, net_bf)
      SELECT v_id, l.log_no, l.species, l.product, l.length_ft, l.dia_in, l.gross_bf, l.defect_bf, l.net_bf
        FROM jsonb_to_recordset(p->'logs') AS l(log_no smallint, species text, product text, length_ft smallint,
                                               dia_in smallint, gross_bf integer, defect_bf integer, net_bf integer);
      INSERT INTO yt.ticket_volume (ticket_id, species, product, net_bf)
      SELECT ticket_id, species, product, sum(net_bf)
        FROM yt.ticket_line WHERE ticket_id = v_id GROUP BY 1, 2, 3;
      PERFORM yt.index_viewers(ARRAY[v_id]);
      IF v_contract IS NOT NULL THEN
        PERFORM yt.set_holds(v_contract, v_id);
      END IF;
      SELECT status, hold_reason INTO v_status, v_reason FROM yt.ticket WHERE ticket_id = v_id;
      RETURN jsonb_build_object('status', v_status, 'ticket_id', v_id, 'message',
        CASE v_status WHEN 'held'
             THEN format('Ticket %s-%s is recorded. It cannot be paid yet: %s.', v_yard, v_no, v_reason)
             ELSE format('Ticket %s-%s is recorded.', v_yard, v_no) END);
    END IF;

    -- Already have this client_ref or this number. Same ticket, or a different one?
    SELECT * INTO STRICT v_first FROM yt.ticket
     WHERE client_ref = v_ref
        OR (yard = v_yard AND ticket_no = v_no
            AND season = yt.season_of((v_scaled AT TIME ZONE 'America/New_York')::date))
     ORDER BY (client_ref = v_ref) DESC LIMIT 1;

    IF (v_first.yard, v_first.ticket_no, v_first.scaled_at, v_first.trucker_no)
         = (v_yard, v_no, v_scaled, v_trucker)
       AND (v_first.contract_no, v_first.station, v_first.scaler)
         IS NOT DISTINCT FROM (v_contract, p->>'station', p->>'scaler')
       AND NOT EXISTS (
         SELECT FROM
           (SELECT log_no, species, product, length_ft, dia_in, gross_bf, defect_bf, net_bf
              FROM yt.ticket_line WHERE ticket_id = v_first.ticket_id) a
           FULL JOIN
           (SELECT * FROM jsonb_to_recordset(p->'logs') AS l(log_no smallint, species text, product text,
                     length_ft smallint, dia_in smallint, gross_bf integer, defect_bf integer, net_bf integer)) b
           USING (log_no)
          WHERE (a.species, a.product, a.length_ft, a.dia_in, a.gross_bf, a.defect_bf, a.net_bf)
                IS DISTINCT FROM (b.species, b.product, b.length_ft, b.dia_in, b.gross_bf, b.defect_bf, b.net_bf))
       AND jsonb_array_length(p->'logs') = (SELECT count(*) FROM yt.ticket_line WHERE ticket_id = v_first.ticket_id)
    THEN
      IF v_first.client_ref <> v_ref THEN
        INSERT INTO yt.ticket_copy VALUES (v_ref, v_first.ticket_id, coalesce(p_received_at, clock_timestamp()))
        ON CONFLICT DO NOTHING;
      END IF;
      RETURN jsonb_build_object('status', 'duplicate', 'ticket_id', v_first.ticket_id,
        'message', format('Ticket %s-%s was already recorded.', v_yard, v_no));
    END IF;
    v_problem := format('Does not match the ticket %s-%s received first', v_first.yard, v_first.ticket_no);

  EXCEPTION WHEN OTHERS THEN
    GET STACKED DIAGNOSTICS v_state = RETURNED_SQLSTATE, v_problem = MESSAGE_TEXT;
    -- Deadlock, lock timeout, disk, shutdown: let the station try again. Anything
    -- else would fail the same way for ever and block the queue, so keep it for review.
    IF left(v_state, 2) IN ('08','25','40','53','55','57','58','XX') THEN
      RAISE;
    END IF;
    v_first := NULL;
    v_problem := 'Could not be read as a ticket: ' || v_problem;
  END;

  INSERT INTO yt.ticket_review (received_at, yard, ticket_no, scaled_at, contract_no,
                                first_ticket_id, problem, payload, payload_key)
  VALUES (coalesce(p_received_at, clock_timestamp()), coalesce(v_yard, p->>'yard'), coalesce(v_no, p->>'ticket_no'),
          v_scaled, coalesce(v_contract, p->>'contract_no'), v_first.ticket_id, v_problem,
          coalesce(p, 'null'::jsonb), md5(v_body::text))
  ON CONFLICT (payload_key) DO NOTHING;
  RETURN jsonb_build_object('status', 'review', 'ticket_id', NULL,
    'message', 'The office has this ticket and will call about it.');
END $$;

CREATE FUNCTION yt.post_ticket(p jsonb) RETURNS jsonb
LANGUAGE sql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, yt, pg_temp AS $$
  SELECT yt.receive_ticket(p, NULL, NULL);
$$;

-- ---------------------------------------------------------------------
-- 10. Pricing and splitting what has not been paid yet
-- ---------------------------------------------------------------------
CREATE VIEW yt.open_ticket AS
SELECT t.ticket_id, t.yard, t.season, t.ticket_no, t.scaled_at, t.scale_day, t.contract_no, t.trucker_no,
       t.status, t.hold_reason, c.lot_no, c.contractor_no
  FROM yt.ticket t LEFT JOIN yt.contract c USING (contract_no)
 WHERE t.status <> 'void' AND t.paid_week IS NULL AND t.paper_week IS NULL;

-- One row per open ticket, species, product and kind of payment. The price is
-- the newest line that had started by the scale day.
CREATE VIEW yt.open_line AS
SELECT t.ticket_id, t.lot_no, t.contractor_no, t.trucker_no, v.species, v.product, v.net_bf,
       r.pay_role, p.price_id, p.rate,
       round(v.net_bf * p.rate / 1000, 2) AS amount,
       CASE WHEN p.n = 0 THEN format('No %s price for %s %s on %s', r.pay_role, v.species, v.product, t.scale_day)
            WHEN p.n > 1 THEN format('%s %s prices for %s %s start on the same day (%s)',
                                     p.n, r.pay_role, v.species, v.product, s.from_date)
            WHEN p.through < t.scale_day THEN format('%s price for %s %s ran out on %s',
                                     r.pay_role, v.species, v.product, p.through)
       END AS problem
  FROM yt.open_ticket t
  JOIN yt.ticket_volume v USING (ticket_id)
  CROSS JOIN (VALUES ('STUMPAGE'), ('LOGGING'), ('TRUCKING')) r(pay_role)
  CROSS JOIN LATERAL (
    SELECT max(q.from_date) AS from_date FROM yt.price q
     WHERE q.contract_no = t.contract_no AND q.pay_role = r.pay_role
       AND q.species = v.species AND q.product = v.product AND q.from_date <= t.scale_day) s
  CROSS JOIN LATERAL (
    SELECT count(*) AS n, min(q.price_id) AS price_id, min(q.rate) AS rate, min(q.through) AS through
      FROM yt.price q
     WHERE q.contract_no = t.contract_no AND q.pay_role = r.pay_role
       AND q.species = v.species AND q.product = v.product AND q.from_date = s.from_date) p
 WHERE t.lot_no IS NOT NULL;

-- Owners on the scale day. part/whole is the deed fraction over the lot's common
-- denominator, so the arithmetic stays in whole numbers and 1/3 is exactly 1/3.
CREATE VIEW yt.open_owner AS
SELECT t.ticket_id, o.owner_no, o.share_num, o.share_den,
       o.share_num * (w.whole / o.share_den) AS part, w.whole
  FROM yt.open_ticket t
  JOIN yt.lot_owner o ON o.lot_no = t.lot_no
       AND t.scale_day >= o.owned_from AND (o.owned_to IS NULL OR t.scale_day <= o.owned_to)
  CROSS JOIN LATERAL (
    SELECT yt.lcm_agg(x.share_den) AS whole FROM yt.lot_owner x
     WHERE x.lot_no = t.lot_no
       AND t.scale_day >= x.owned_from AND (x.owned_to IS NULL OR t.scale_day <= x.owned_to)) w;

-- Why an open ticket cannot be paid. No row here means it can.
CREATE VIEW yt.open_problem AS
SELECT ticket_id, string_agg(reason, '; ' ORDER BY n, reason) AS reason
  FROM (
    SELECT ticket_id, 1 AS n, hold_reason AS reason FROM yt.open_ticket WHERE status = 'held'
    UNION ALL
    SELECT ticket_id, 2, problem FROM yt.open_line WHERE problem IS NOT NULL
    UNION ALL
    SELECT t.ticket_id, 3,
           CASE WHEN o.ticket_id IS NULL
                THEN format('Lot %s has no owner on file for %s', t.lot_no, t.scale_day)
                ELSE format('Lot %s owners on file for %s add up to %s/%s, not the whole lot', t.lot_no, t.scale_day,
                            o.held / gcd(o.held, o.whole), o.whole / gcd(o.held, o.whole)) END
      FROM yt.open_ticket t
      LEFT JOIN (SELECT ticket_id, sum(part)::bigint AS held, min(whole) AS whole
                   FROM yt.open_owner GROUP BY ticket_id) o USING (ticket_id)
     WHERE t.lot_no IS NOT NULL AND o.held IS DISTINCT FROM o.whole
        OR t.lot_no IS NOT NULL AND o.ticket_id IS NULL
  ) x
 GROUP BY ticket_id;

-- ---------------------------------------------------------------------
-- 11. Void and close
-- ---------------------------------------------------------------------
CREATE FUNCTION yt.void_ticket(p_ticket_id bigint, p_reason text, p_by text) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, yt, pg_temp AS $$
DECLARE v_contract text;
BEGIN
  IF nullif(btrim(p_reason), '') IS NULL OR nullif(btrim(p_by), '') IS NULL THEN
    RAISE EXCEPTION 'A void needs a reason and a name' USING ERRCODE = 'invalid_parameter_value';
  END IF;
  SELECT contract_no INTO v_contract FROM yt.ticket WHERE ticket_id = p_ticket_id;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'There is no ticket with id %', p_ticket_id USING ERRCODE = 'no_data_found';
  END IF;
  PERFORM yt.lock_settle(false);
  IF v_contract IS NOT NULL THEN PERFORM yt.lock_contract(v_contract); END IF;
  -- A second void of the same ticket changes nothing: the first reason and name stand.
  UPDATE yt.ticket SET status = 'void', hold_reason = NULL,
         void_reason = btrim(p_reason), void_by = btrim(p_by), void_at = now()
   WHERE ticket_id = p_ticket_id AND status <> 'void';
  IF FOUND AND v_contract IS NOT NULL THEN
    PERFORM yt.set_holds(v_contract);       -- the volume it used is free again
  END IF;
END $$;

CREATE FUNCTION yt.close_week(p_week_ending date, p_by text) RETURNS integer
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, yt, pg_temp AS $$
DECLARE
  v_year  integer := extract(year FROM p_week_ending);
  v_last  integer;
  v_count integer;
BEGIN
  IF p_week_ending IS NULL OR extract(isodow FROM p_week_ending) <> 6 THEN
    RAISE EXCEPTION 'A settlement week ends on a Saturday; % is not one', coalesce(p_week_ending::text, 'a blank date')
      USING ERRCODE = 'invalid_parameter_value';
  END IF;
  IF nullif(btrim(p_by), '') IS NULL THEN
    RAISE EXCEPTION 'A close needs a name' USING ERRCODE = 'invalid_parameter_value';
  END IF;
  PERFORM yt.lock_settle(true);             -- a second click waits here, then finds the week closed
  IF EXISTS (SELECT FROM yt.week_close
              WHERE week_ending = p_week_ending OR (on_paper AND week_ending >= p_week_ending)) THEN
    RETURN 0;
  END IF;
  INSERT INTO yt.week_close (week_ending, closed_by) VALUES (p_week_ending, btrim(p_by));

  -- Pay every ticket that can be paid. One statement, so one view of tickets,
  -- prices and owners; a load that posts while this runs goes on the next close.
  WITH payable AS MATERIALIZED (
    SELECT t.ticket_id FROM yt.open_ticket t
     WHERE t.status = 'accepted' AND t.scale_day <= p_week_ending
       AND NOT EXISTS (SELECT FROM yt.open_problem x WHERE x.ticket_id = t.ticket_id)
  ), line AS MATERIALIZED (
    SELECT l.* FROM yt.open_line l JOIN payable USING (ticket_id)
  ), piece AS (
    SELECT l.*, o.owner_no, o.share_num, o.share_den,
           (l.amount * 100)::bigint AS cents,
           (l.amount * 100)::bigint * o.part / o.whole AS own_cents,       -- whole cents, rounded down
           row_number() OVER (PARTITION BY l.ticket_id, l.species, l.product
                              ORDER BY o.part DESC, o.owner_no) AS rank
      FROM line l JOIN yt.open_owner o USING (ticket_id)
     WHERE l.pay_role = 'STUMPAGE'
  ), due AS (
    SELECT ticket_id, price_id, owner_no AS payee_no, net_bf, share_num, share_den, rate,
           (own_cents + CASE WHEN rank = 1
              THEN cents - sum(own_cents) OVER (PARTITION BY ticket_id, species, product) ELSE 0 END) / 100.0 AS amount,
           pay_role, lot_no, species, product
      FROM piece
    UNION ALL
    SELECT ticket_id, price_id, CASE pay_role WHEN 'LOGGING' THEN contractor_no ELSE trucker_no END,
           net_bf, 1, 1, rate, amount, pay_role, lot_no, species, product
      FROM line WHERE pay_role <> 'STUMPAGE'
  )
  INSERT INTO yt.statement_line (ticket_id, price_id, week_ending, payee_no, net_bf, share_num, share_den,
                                 rate, amount, pay_role, lot_no, species, product)
  SELECT ticket_id, price_id, p_week_ending, payee_no, net_bf, share_num, share_den, rate, amount,
         pay_role, lot_no, species, product
    FROM due ORDER BY payee_no, ticket_id, pay_role, species, product;

  UPDATE yt.ticket SET paid_week = p_week_ending
   WHERE ticket_id IN (SELECT ticket_id FROM yt.statement_line WHERE week_ending = p_week_ending);

  -- Take back, line for line, what was paid on tickets voided since.
  INSERT INTO yt.statement_line (ticket_id, price_id, reverses_line_id, week_ending, payee_no, net_bf,
                                 share_num, share_den, rate, amount, pay_role, lot_no, species, product)
  SELECT l.ticket_id, l.price_id, l.line_id, p_week_ending, l.payee_no, -l.net_bf,
         l.share_num, l.share_den, l.rate, -l.amount, l.pay_role, l.lot_no, l.species, l.product
    FROM yt.ticket t JOIN yt.statement_line l USING (ticket_id)
   WHERE t.status = 'void' AND t.paid_week IS NOT NULL AND t.reversed_week IS NULL
     AND l.reverses_line_id IS NULL
   ORDER BY l.line_id;
  UPDATE yt.ticket SET reversed_week = p_week_ending
   WHERE status = 'void' AND paid_week IS NOT NULL AND reversed_week IS NULL;

  -- Number the statements, in party number order.
  INSERT INTO yt.statement_counter VALUES (v_year, 1, 0) ON CONFLICT DO NOTHING;
  SELECT last_no INTO v_last FROM yt.statement_counter WHERE year = v_year FOR UPDATE;
  INSERT INTO yt.statement (statement_no, week_ending, payee_no, amount)
  SELECT format('S%s-%s', v_year, lpad((v_last + row_number() OVER (ORDER BY payee_no))::text, 6, '0')),
         p_week_ending, payee_no, sum(amount)
    FROM yt.statement_line WHERE week_ending = p_week_ending GROUP BY payee_no;
  GET DIAGNOSTICS v_count = ROW_COUNT;
  UPDATE yt.statement_counter SET last_no = v_last + v_count WHERE year = v_year;
  UPDATE yt.week_close SET statements = v_count WHERE week_ending = p_week_ending;
  RETURN v_count;
END $$;

-- ---------------------------------------------------------------------
-- 12. By-hand tools until the phase 2 screens exist. Not granted to any
--     application login; run them as yt_deploy (psql, SET ROLE yt_owner).
-- ---------------------------------------------------------------------
CREATE FUNCTION yt.amend_contract(p_contract_no text, p_new_mbf numeric, p_signed_on date, p_by text) RETURNS integer
LANGUAGE plpgsql SET search_path = pg_catalog, yt, pg_temp AS $$
DECLARE v_old numeric; v_before integer; v_after integer;
BEGIN
  IF p_signed_on IS NULL OR nullif(btrim(p_by), '') IS NULL THEN
    RAISE EXCEPTION 'An amendment needs the date it was signed and a name';
  END IF;
  PERFORM yt.lock_settle(false);
  PERFORM yt.lock_contract(p_contract_no);
  SELECT authorised_mbf INTO v_old FROM yt.contract WHERE contract_no = p_contract_no;
  IF NOT FOUND THEN RAISE EXCEPTION 'Contract % is not on file', p_contract_no; END IF;
  SELECT count(*) INTO v_before FROM yt.ticket WHERE contract_no = p_contract_no AND status = 'held';
  INSERT INTO yt.contract_amendment (contract_no, old_mbf, new_mbf, signed_on, entered_by)
  VALUES (p_contract_no, v_old, p_new_mbf, p_signed_on, btrim(p_by));
  UPDATE yt.contract SET authorised_mbf = p_new_mbf WHERE contract_no = p_contract_no;   -- trigger resets the holds
  SELECT count(*) INTO v_after FROM yt.ticket WHERE contract_no = p_contract_no AND status = 'held';
  RETURN v_before - v_after;
END $$;
COMMENT ON FUNCTION yt.amend_contract IS 'Records a signed amendment, sets the new total MBF and releases the loads it covers, in arrival order. Returns the number released.';

CREATE FUNCTION yt.settle_review(p_review_id bigint, p_note text, p_by text) RETURNS void
LANGUAGE plpgsql SET search_path = pg_catalog, yt, pg_temp AS $$
BEGIN
  IF nullif(btrim(p_note), '') IS NULL OR nullif(btrim(p_by), '') IS NULL THEN
    RAISE EXCEPTION 'Say what the paper showed, and who looked';
  END IF;
  UPDATE yt.ticket_review SET settled_at = now(), settled_by = btrim(p_by), settled_note = btrim(p_note)
   WHERE review_id = p_review_id AND settled_at IS NULL;
  IF NOT FOUND THEN RAISE EXCEPTION 'No open review item %', p_review_id; END IF;
END $$;

-- Housekeeping. Run nightly from the infrastructure scheduler.
-- 1. Seven-year removal: a statement goes seven years after its week ends, a ticket
--    seven years after it was scaled once no statement still on file refers to it.
--    The statement numbers stay, in yt.statement_removed.
-- 2. Viewer-index rows of foresters whose agreement has ended. The portal has
--    already stopped showing them; this only spares it stepping over them.
CREATE FUNCTION yt.nightly(p_today date DEFAULT yt.bangor_today())
RETURNS TABLE (statements bigint, tickets bigint)
LANGUAGE plpgsql SET search_path = pg_catalog, yt, pg_temp AS $$
DECLARE
  v_cutoff date := (least(p_today, yt.bangor_today()) - interval '7 years')::date;
  v_lines  bigint[];
  v_ids    bigint[];
BEGIN
  PERFORM yt.lock_settle(true);
  CREATE TEMP TABLE gone ON COMMIT DROP AS
  SELECT s.week_ending, s.payee_no, s.statement_no FROM yt.statement s
   WHERE s.week_ending < v_cutoff
     AND NOT EXISTS (                        -- keep it while a newer statement takes one of its lines back
       SELECT FROM yt.statement_line l JOIN yt.statement_line r ON r.reverses_line_id = l.line_id
        WHERE l.week_ending = s.week_ending AND l.payee_no = s.payee_no AND r.week_ending >= v_cutoff);
  DELETE FROM yt.statement_line l USING gone g
   WHERE l.week_ending = g.week_ending AND l.payee_no = g.payee_no;
  INSERT INTO yt.statement_removed (statement_no, week_ending) SELECT g.statement_no, g.week_ending FROM gone g;
  DELETE FROM yt.statement s USING gone g WHERE s.statement_no = g.statement_no;
  GET DIAGNOSTICS statements = ROW_COUNT;

  v_ids := ARRAY(SELECT t.ticket_id FROM yt.ticket t WHERE t.scale_day < v_cutoff
                    AND NOT EXISTS (SELECT FROM yt.statement_line l WHERE l.ticket_id = t.ticket_id));
  DELETE FROM yt.ticket_viewer WHERE ticket_id = ANY (v_ids);
  DELETE FROM yt.ticket_copy   WHERE ticket_id = ANY (v_ids);
  DELETE FROM yt.ticket_review WHERE first_ticket_id = ANY (v_ids)
     OR (first_ticket_id IS NULL AND settled_at IS NOT NULL AND coalesce(scaled_at, received_at) < v_cutoff);
  DELETE FROM yt.ticket_volume WHERE ticket_id = ANY (v_ids);
  DELETE FROM yt.ticket_line   WHERE ticket_id = ANY (v_ids);
  DELETE FROM yt.ticket        WHERE ticket_id = ANY (v_ids);
  GET DIAGNOSTICS tickets = ROW_COUNT;
  DROP TABLE gone;

  DELETE FROM yt.ticket_viewer v
   USING yt.forester_agreement e, yt.contract c, yt.ticket t
   WHERE e.to_date < yt.bangor_today()
     AND c.lot_no = e.lot_no AND t.contract_no = c.contract_no
     AND v.viewer_no = e.forester_no AND v.ticket_id = t.ticket_id
     AND v.viewer_no <> t.trucker_no AND v.viewer_no <> c.contractor_no
     AND NOT EXISTS (SELECT FROM yt.lot_owner o WHERE o.lot_no = c.lot_no AND o.owner_no = v.viewer_no)
     AND NOT EXISTS (SELECT FROM yt.forester_agreement f
                      WHERE f.forester_no = e.forester_no AND f.lot_no = e.lot_no
                        AND (f.to_date IS NULL OR f.to_date >= yt.bangor_today()));
  RETURN NEXT;
END $$;

-- ---------------------------------------------------------------------
-- 13. Portal.  Views run with yt_owner's rights; portal_app has no access to
--     any table. security_barrier stops a badly written portal query from
--     seeing rows before the viewer rule has been applied.
-- ---------------------------------------------------------------------

-- Lasts for the current transaction only. Behind a transaction-mode pool a
-- session setting would be left on the connection for the next person.
CREATE FUNCTION yt.set_viewer(p_party_no integer) RETURNS void LANGUAGE plpgsql AS $$
BEGIN
  PERFORM set_config('yt.viewer', coalesce(p_party_no::text, ''), true);
END $$;

CREATE FUNCTION yt.viewer() RETURNS integer LANGUAGE sql STABLE
RETURN nullif(current_setting('yt.viewer', true), '')::integer;

-- OFFSET 0 keeps the inner query whole, so the plan is always the same: walk the
-- viewer's own rows newest first, look each ticket up and check the rule. "Newest
-- 50" then stops after 50 for the largest owner and the smallest alike.
CREATE VIEW yt.visible_ticket AS
SELECT v.ticket_id, t.yard, v.season, t.ticket_no, v.scaled_at, t.lot_no, t.contract_no, t.trucker_no, t.net_bf, t.status
  FROM yt.ticket_viewer v
  CROSS JOIN LATERAL (
    SELECT k.yard, k.ticket_no, c.lot_no, k.contract_no, k.trucker_no, k.net_bf, k.status
      FROM yt.ticket k
      LEFT JOIN yt.contract c ON c.contract_no = k.contract_no
     WHERE k.ticket_id = v.ticket_id
       AND (   k.trucker_no = v.viewer_no
            OR c.contractor_no = v.viewer_no
            OR EXISTS (SELECT FROM yt.lot_owner o
                        WHERE o.lot_no = c.lot_no AND o.owner_no = v.viewer_no
                          AND k.scale_day >= o.owned_from AND (o.owned_to IS NULL OR k.scale_day <= o.owned_to))
            OR EXISTS (SELECT FROM yt.forester_agreement f
                         JOIN yt.lot_owner o ON o.lot_no = f.lot_no AND o.owner_no = f.owner_no
                        WHERE f.forester_no = v.viewer_no AND f.lot_no = c.lot_no
                          AND yt.bangor_today() >= f.from_date AND (f.to_date IS NULL OR yt.bangor_today() <= f.to_date)
                          AND k.scale_day >= o.owned_from AND (o.owned_to IS NULL OR k.scale_day <= o.owned_to)))
    OFFSET 0) t
 WHERE v.viewer_no = yt.viewer();

CREATE VIEW portal.my_tickets WITH (security_barrier) AS
SELECT ticket_id, yard, season, ticket_no, scaled_at, lot_no, contract_no, trucker_no, net_bf, status
  FROM yt.visible_ticket
 ORDER BY scaled_at DESC;       -- so that the order is known behind the barrier too

CREATE VIEW portal.my_statement_lines WITH (security_barrier) AS
SELECT s.statement_no, l.week_ending, l.payee_no, l.pay_role, l.ticket_id, l.lot_no,
       l.species, l.product, l.net_bf, l.rate, l.amount
  FROM (
    SELECT week_ending, payee_no, pay_role, ticket_id, lot_no, species, product, net_bf, rate, amount
      FROM yt.statement_line
     WHERE payee_no = yt.viewer()
    UNION ALL
    SELECT n.week_ending, n.payee_no, n.pay_role, n.ticket_id, n.lot_no, n.species, n.product, n.net_bf, n.rate, n.amount
      FROM yt.forester_agreement f
      JOIN yt.statement_line n ON n.payee_no = f.owner_no AND n.lot_no = f.lot_no AND n.pay_role = 'STUMPAGE'
     WHERE f.forester_no = yt.viewer() AND f.owner_no <> f.forester_no
       AND yt.bangor_today() >= f.from_date AND (f.to_date IS NULL OR yt.bangor_today() <= f.to_date)
  ) l
  JOIN yt.statement s ON s.week_ending = l.week_ending AND s.payee_no = l.payee_no;

CREATE VIEW portal.my_lot_volume WITH (security_barrier) AS
SELECT t.lot_no, t.season, v.species, v.product, sum(v.net_bf)::bigint AS net_bf, count(*) AS loads
  FROM yt.visible_ticket t JOIN yt.ticket_volume v USING (ticket_id)
 WHERE t.status <> 'void'
 GROUP BY t.lot_no, t.season, v.species, v.product;

-- ---------------------------------------------------------------------
-- 14. Office
-- ---------------------------------------------------------------------
CREATE VIEW office.waiting_tickets AS
SELECT t.yard, t.ticket_no, t.scaled_at, t.contract_no, p.reason
  FROM yt.open_problem p JOIN yt.open_ticket t USING (ticket_id)
UNION ALL
SELECT r.yard, r.ticket_no, r.scaled_at, r.contract_no, r.problem
  FROM yt.ticket_review r WHERE r.settled_at IS NULL;

CREATE VIEW office.statements AS
SELECT statement_no, week_ending, payee_no, amount FROM yt.statement;

CREATE VIEW office.statement_lines AS
SELECT s.statement_no, l.week_ending, l.payee_no, l.pay_role, l.ticket_id, l.lot_no,
       l.species, l.product, l.net_bf, l.rate, l.amount
  FROM yt.statement_line l
  JOIN yt.statement s ON s.week_ending = l.week_ending AND s.payee_no = l.payee_no;

-- Not in the interface document; the office needs them to find a ticket_id to
-- void, to see both versions of a disputed ticket, and to answer an auditor.
CREATE VIEW office.tickets AS
SELECT t.ticket_id, t.yard, t.season, t.ticket_no, t.scaled_at, t.scale_day, t.received_at, t.station, t.scaler,
       c.lot_no, t.contract_no, t.trucker_no, t.net_bf, t.status, t.hold_reason, t.paid_week, t.paper_week,
       t.reversed_week, t.void_reason, t.void_by, t.void_at
  FROM yt.ticket t LEFT JOIN yt.contract c USING (contract_no);

CREATE VIEW office.ticket_logs AS
SELECT ticket_id, log_no, species, product, length_ft, dia_in, gross_bf, defect_bf, net_bf FROM yt.ticket_line;

CREATE VIEW office.review_list AS
SELECT r.review_id, r.received_at, r.yard, r.ticket_no, r.problem, r.first_ticket_id,
       (SELECT jsonb_build_object('scaled_at', t.scaled_at, 'station', t.station, 'scaler', t.scaler,
                 'contract_no', t.contract_no, 'trucker_no', t.trucker_no, 'net_bf', t.net_bf, 'logs',
                 (SELECT jsonb_agg(to_jsonb(l) - 'ticket_id' ORDER BY l.log_no)
                    FROM yt.ticket_line l WHERE l.ticket_id = t.ticket_id))
          FROM yt.ticket t WHERE t.ticket_id = r.first_ticket_id) AS first_version,
       r.payload AS second_version, r.settled_at, r.settled_by, r.settled_note
  FROM yt.ticket_review r;

-- One statement line back to its ticket, deed share and price. The logs are in
-- office.ticket_logs under the same ticket_id, species and product.
CREATE VIEW office.statement_audit AS
SELECT s.statement_no, l.line_id, l.week_ending, l.payee_no, y.name AS payee, l.pay_role, l.amount,
       l.net_bf, l.rate, round(l.net_bf * l.rate / 1000, 2) AS amount_before_split,
       l.share_num || '/' || l.share_den AS share,
       l.ticket_id, t.yard, t.season, t.ticket_no, t.scaled_at, t.contract_no, l.lot_no, l.species, l.product,
       l.price_id, p.from_date AS price_from, p.through AS price_through, p.note AS price_note,
       l.reverses_line_id, t.void_reason, t.void_by
  FROM yt.statement_line l
  JOIN yt.statement s ON s.week_ending = l.week_ending AND s.payee_no = l.payee_no
  JOIN yt.party  y ON y.party_no = l.payee_no
  JOIN yt.ticket t ON t.ticket_id = l.ticket_id
  JOIN yt.price  p ON p.price_id = l.price_id;

-- Every number issued, year by year. "missing" must always be zero.
CREATE VIEW office.statement_run AS
SELECT c.year, c.first_no, c.last_no,
       c.last_no - c.first_no + 1 AS issued,
       coalesce(s.n, 0) AS on_file, coalesce(r.n, 0) AS removed_after_7_years,
       c.last_no - c.first_no + 1 - coalesce(s.n, 0) - coalesce(r.n, 0) AS missing
  FROM yt.statement_counter c
  LEFT JOIN (SELECT substr(statement_no, 2, 4)::int AS year, count(*) AS n FROM yt.statement GROUP BY 1) s USING (year)
  LEFT JOIN (SELECT substr(statement_no, 2, 4)::int AS year, count(*) AS n FROM yt.statement_removed GROUP BY 1) r USING (year);

-- ---------------------------------------------------------------------
-- 15. Reporting (Power BI).  Views only, none of which can reach a TIN.
-- ---------------------------------------------------------------------
CREATE VIEW report.tickets AS
SELECT ticket_id, yard, season, ticket_no, scaled_at, scale_day, received_at, lot_no, contract_no, trucker_no,
       net_bf, status, hold_reason, paid_week, paper_week FROM office.tickets;
CREATE VIEW report.ticket_logs AS SELECT * FROM office.ticket_logs;
CREATE VIEW report.ticket_volumes AS
SELECT v.ticket_id, t.yard, t.season, t.scale_day, t.contract_no, t.status, v.species, v.product, v.net_bf
  FROM yt.ticket_volume v JOIN yt.ticket t USING (ticket_id);
CREATE VIEW report.volume_by_month AS
SELECT t.yard, date_trunc('month', t.scale_day::timestamp)::date AS month, v.species, v.product,
       sum(v.net_bf)::bigint AS net_bf, count(*) AS loads
  FROM yt.ticket t JOIN yt.ticket_volume v USING (ticket_id)
 WHERE t.status <> 'void'
 GROUP BY 1, 2, 3, 4;
CREATE VIEW report.statements AS
SELECT s.statement_no, s.week_ending, s.payee_no, p.name AS payee, s.amount
  FROM yt.statement s JOIN yt.party p ON p.party_no = s.payee_no;
CREATE VIEW report.statement_lines AS SELECT * FROM office.statement_lines;
CREATE VIEW report.statement_audit AS SELECT * FROM office.statement_audit;
CREATE VIEW report.contract_volume AS
SELECT c.contract_no, c.lot_no, c.contractor_no, c.authorised_mbf,
       (c.prior_net_bf + coalesce(t.bf, 0)) / 1000.0 AS used_mbf, c.start_date, c.end_date
  FROM yt.contract c
  LEFT JOIN (SELECT contract_no, sum(net_bf) AS bf FROM yt.ticket WHERE status <> 'void' GROUP BY 1) t USING (contract_no);

-- ---------------------------------------------------------------------
-- 16. Who may do what
-- ---------------------------------------------------------------------
GRANT USAGE ON SCHEMA yt TO station_app, portal_app, office_app;

GRANT EXECUTE ON FUNCTION yt.post_ticket(jsonb) TO station_app;

GRANT USAGE ON SCHEMA portal TO portal_app;
GRANT SELECT ON portal.my_tickets, portal.my_statement_lines, portal.my_lot_volume TO portal_app;
GRANT EXECUTE ON FUNCTION yt.set_viewer(integer), yt.viewer(), yt.bangor_today() TO portal_app;

GRANT USAGE ON SCHEMA office TO office_app;
GRANT SELECT ON ALL TABLES IN SCHEMA office TO office_app;
GRANT EXECUTE ON FUNCTION yt.void_ticket(bigint, text, text), yt.close_week(date, text),
                          yt.lcm_agg(bigint), yt.bangor_today() TO office_app;
GRANT SELECT, INSERT, UPDATE ON yt.party, yt.party_private, yt.lot TO office_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON yt.lot_owner, yt.forester_agreement, yt.price TO office_app;
-- The authorised volume is set when the contract is keyed and moves only by a signed amendment.
GRANT SELECT, INSERT ON yt.contract TO office_app;
GRANT UPDATE (lot_no, contractor_no, start_date, end_date) ON yt.contract TO office_app;
GRANT SELECT ON yt.yard, yt.contract_amendment, yt.week_close TO office_app;

GRANT USAGE ON SCHEMA report TO report_ro;
GRANT SELECT ON ALL TABLES IN SCHEMA report TO report_ro;

RESET ROLE;
COMMIT;
\echo YardTicket database built.
