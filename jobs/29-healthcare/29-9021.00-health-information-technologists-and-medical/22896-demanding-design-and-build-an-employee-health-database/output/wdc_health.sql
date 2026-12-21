-- =====================================================================
-- wdc_health.sql
-- Western Divide Cooperative: employee hearing and respirator records
-- Built for PostgreSQL 16 against document WDC-SAF-014, revision 3
--
-- HOW TO RUN (once, on an empty database, as the postgres superuser)
--     createdb wdc_health
--     psql -v ON_ERROR_STOP=1 -d wdc_health -f wdc_health.sql
-- The whole script is one transaction. If it stops, nothing is left behind
-- in the database and it can be run again.
--
-- AFTER IT HAS RUN
--     Set passwords for the three logins, which are created without any:
--         \password wdc_app      \password wdc_load      \password wdc_maint
--     Then delete this file, or hold it under lock. It contains employees'
--     health records in readable form.
--
-- WHAT THE APPLICATION DOES (login wdc_app, through PgBouncer)
--     BEGIN;
--     SELECT app.sign_on('jperkins@westerndivide.coop');   -- every transaction
--     SELECT * FROM app.hearing_history(1234);
--     COMMIT;                                              -- always COMMIT, reads too
--     Use bind parameters, so that no health information reaches the server log.
--
-- WHAT THE VAN JOB DOES (login wdc_load)
--     BEGIN;
--     COPY van.van_row (testid, employercode, empno, lastname, firstname, dob,
--          testdate, testtime, site, testtype, hrsquiet, hpdworn, roomok,
--          technician, audserial, caldate, r500, r1000, r2000, r3000, r4000,
--          r6000, r8000, l500, l1000, l2000, l3000, l4000, l6000, l8000)
--          FROM STDIN WITH (FORMAT csv, HEADER true);
--     SELECT * FROM van.load_file('name_of_the_file.csv');
--     COMMIT;
--
-- CONTENTS
--     1  Checks, extensions and roles
--     2  Tables
--     3  Sign-on, logging and the hearing rules
--     4  Functions the application may call
--     5  Van file load
--     6  Converted records
--     7  Row security, change log and privileges
--     8  Self-check
-- =====================================================================

SET client_encoding = 'UTF8';
SET client_min_messages = warning;
SET standard_conforming_strings = on;

BEGIN;

-- ---------------------------------------------------------------------
-- 1  CHECKS, EXTENSIONS AND ROLES
-- ---------------------------------------------------------------------
DO $$
BEGIN
  IF current_setting('server_version_num')::int < 160000 THEN
    RAISE EXCEPTION 'PostgreSQL 16 is required; this server is %', current_setting('server_version');
  END IF;
  IF NOT (SELECT rolsuper FROM pg_roles WHERE rolname = current_user) THEN
    RAISE EXCEPTION 'Run this script as the postgres superuser';
  END IF;
  IF EXISTS (SELECT 1 FROM pg_namespace WHERE nspname IN ('health','core','app','van')) THEN
    RAISE EXCEPTION 'This database already holds the health records. Nothing has been changed.';
  END IF;
END $$;

CREATE EXTENSION IF NOT EXISTS btree_gist;   -- no overlapping periods of employment
CREATE EXTENSION IF NOT EXISTS pg_trgm;      -- search on any part of a name
CREATE EXTENSION IF NOT EXISTS citext;       -- e-mail addresses without regard to case

-- Roles belong to the server, not the database, so one or more may already exist.
DO $$
DECLARE r text;
BEGIN
  FOREACH r IN ARRAY ARRAY['wdc_owner','wdc_api','wdc_app','wdc_load','wdc_maint'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
      EXECUTE format('CREATE ROLE %I', r);
    END IF;
  END LOOP;
END $$;
-- wdc_owner  owns the tables.            Nobody can log in as it.
-- wdc_api    owns the record functions.  Nobody can log in as it; row security binds it.
-- wdc_app    the web application.        May call functions in schema app. No table rights.
-- wdc_load   the nightly van job.        May add rows to one staging table. Reads nothing.
-- wdc_maint  daily server work.          Monitoring only. No right to any health table.
ALTER ROLE wdc_owner NOLOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOREPLICATION;
ALTER ROLE wdc_api   NOLOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOREPLICATION;
ALTER ROLE wdc_app   LOGIN   NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOREPLICATION;
ALTER ROLE wdc_load  LOGIN   NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOREPLICATION;
ALTER ROLE wdc_maint LOGIN   NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOREPLICATION;
GRANT pg_monitor, pg_signal_backend, pg_checkpoint TO wdc_maint;

DO $$
BEGIN
  EXECUTE format('REVOKE ALL ON DATABASE %I FROM PUBLIC', current_database());
  EXECUTE format('GRANT CONNECT ON DATABASE %I TO wdc_app, wdc_load, wdc_maint', current_database());
  EXECUTE format('ALTER DATABASE %I SET timezone = %L', current_database(), 'America/Chicago');
  EXECUTE format('ALTER ROLE wdc_app IN DATABASE %I SET statement_timeout = %L', current_database(), '30s');
  EXECUTE format('ALTER ROLE wdc_app IN DATABASE %I SET idle_in_transaction_session_timeout = %L', current_database(), '60s');
END $$;
REVOKE CREATE ON SCHEMA public FROM PUBLIC;

CREATE SCHEMA health AUTHORIZATION wdc_owner;   -- the records
CREATE SCHEMA core   AUTHORIZATION wdc_owner;   -- rules and logging, internal
CREATE SCHEMA app    AUTHORIZATION wdc_owner;   -- what the application may call
CREATE SCHEMA van    AUTHORIZATION wdc_owner;   -- nightly van file
GRANT USAGE ON SCHEMA health, core TO wdc_api;
GRANT USAGE, CREATE ON SCHEMA app TO wdc_api;
GRANT USAGE ON SCHEMA app TO wdc_app;
GRANT USAGE ON SCHEMA van TO wdc_load;

-- PostgreSQL lets everybody run a new function unless told otherwise.
ALTER DEFAULT PRIVILEGES FOR ROLE wdc_owner REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
ALTER DEFAULT PRIVILEGES FOR ROLE wdc_api   REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;

-- ---------------------------------------------------------------------
-- 2  TABLES
-- ---------------------------------------------------------------------
SET LOCAL ROLE wdc_owner;
SET LOCAL search_path = health, public;

CREATE TABLE health.company (
  company      text PRIMARY KEY,
  name         text NOT NULL,
  joined_on    date
);

CREATE TABLE health.location (
  location     text PRIMARY KEY
);

CREATE TABLE health.job (
  job_code         text PRIMARY KEY,
  title            text NOT NULL,
  hearing_program  boolean NOT NULL
);

-- One row for each human being, however many payroll numbers he has held.
CREATE TABLE health.person (
  person_id    integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  last_name    text NOT NULL,
  first_name   text NOT NULL,
  middle_init  text,
  birth_date   date NOT NULL,
  version      integer NOT NULL DEFAULT 1
);
CREATE INDEX person_last_trgm ON health.person USING gin (last_name gin_trgm_ops);

CREATE TABLE health.former_name (
  person_id    integer NOT NULL REFERENCES health.person,
  last_name    text NOT NULL,
  noted_on     date,
  PRIMARY KEY (person_id, last_name)
);
CREATE INDEX former_last_trgm ON health.former_name USING gin (last_name gin_trgm_ops);

-- Every period of employment, with the number held. Soldier Valley gave the
-- same number to different people at different times, so a number belongs to a
-- person only for a period.
CREATE TABLE health.employment (
  employment_id     integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  person_id         integer NOT NULL REFERENCES health.person,
  company           text NOT NULL REFERENCES health.company,
  employee_no       text NOT NULL,
  hired_on          date NOT NULL,
  separated_on      date,                  -- last day; null while employed
  separation_reason text,
  department        text,                  -- Otter Creek recorded a department, not a job
  source_ref        text,
  CHECK (separated_on IS NULL OR separated_on >= hired_on),
  CONSTRAINT number_held_by_one_person EXCLUDE USING gist
    (company WITH =, employee_no WITH =, daterange(hired_on, separated_on, '[]') WITH &&),
  CONSTRAINT one_employment_at_a_time EXCLUDE USING gist
    (person_id WITH =, daterange(hired_on, separated_on, '[]') WITH &&)
);
CREATE INDEX ON health.employment (employee_no);

-- Location and job over time, at the Cooperative.
CREATE TABLE health.assignment (
  assignment_id  integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  person_id      integer NOT NULL REFERENCES health.person,
  location       text NOT NULL REFERENCES health.location,
  job_code       text NOT NULL REFERENCES health.job,
  from_date      date NOT NULL,
  to_date        date,                     -- last day; null while current
  source_ref     text,
  CHECK (to_date IS NULL OR to_date >= from_date),
  CONSTRAINT one_job_at_a_time EXCLUDE USING gist
    (person_id WITH =, daterange(from_date, to_date, '[]') WITH &&)
);
CREATE INDEX ON health.assignment (location) WHERE to_date IS NULL;

CREATE TABLE health.noise_survey (
  survey_id    integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  survey_date  date NOT NULL,
  location     text NOT NULL REFERENCES health.location,
  job_code     text NOT NULL REFERENCES health.job,
  twa_dba      numeric(4,1) NOT NULL CHECK (twa_dba BETWEEN 40 AND 140),
  dosimeter    text,
  remarks      text,
  source_ref   text,
  UNIQUE (location, job_code, survey_date)
);

-- The particulars 29 CFR 1910.95(m)(2) requires are columns here.
CREATE TABLE health.audiogram (
  audiogram_id      integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  person_id         integer NOT NULL REFERENCES health.person,
  test_date         date NOT NULL,
  test_time         time,
  test_kind         text NOT NULL CHECK (test_kind IN ('annual','retest')),
  tested_by         text NOT NULL,                        -- organization
  examiner          text,
  site              text,
  audiometer        text,
  calibrated_on     date,
  hours_quiet       smallint CHECK (hours_quiet >= 0),    -- hours since workplace noise
  hpd_worn          boolean,                              -- protectors worn all of last shift
  quiet_14h         boolean,                              -- as ticked in the older records
  room_ok           boolean,                              -- null: source is silent
  room_levels       text,                                 -- background levels measured, if supplied
  job_code          text REFERENCES health.job,           -- job held on the day
  job_as_recorded   text,                                 -- older records: what the source says
  location          text REFERENCES health.location,
  noise_survey_id   integer REFERENCES health.noise_survey, -- latest survey on the day
  remarks           text,
  hand_corrected    boolean NOT NULL DEFAULT false,
  version           integer NOT NULL DEFAULT 1,
  CHECK (calibrated_on IS NULL OR calibrated_on <= test_date),
  UNIQUE (person_id, test_date, test_kind),
  UNIQUE (audiogram_id, person_id)
);

CREATE TABLE health.audiogram_level (
  audiogram_id  integer NOT NULL REFERENCES health.audiogram,
  ear           text NOT NULL CHECK (ear IN ('L','R')),
  hz            smallint NOT NULL CHECK (hz IN (500,1000,2000,3000,4000,6000,8000)),
  result        text NOT NULL DEFAULT 'heard'
                CHECK (result IN ('heard','no response','not tested')),
  db            smallint,      -- heard: the level. no response: the audiometer's limit.
  PRIMARY KEY (audiogram_id, ear, hz),
  CHECK (CASE result
           WHEN 'not tested'  THEN db IS NULL
           WHEN 'no response' THEN db = CASE WHEN hz = 8000 THEN 90 ELSE 100 END
           ELSE db IS NOT NULL AND db % 5 = 0
                AND db BETWEEN -10 AND CASE WHEN hz = 8000 THEN 90 ELSE 100 END END)
);

-- Every file row an audiogram came from. An audiogram received twice has two rows here.
CREATE TABLE health.audiogram_source (
  source_id     integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  audiogram_id  integer NOT NULL REFERENCES health.audiogram,
  source_file   text NOT NULL,
  row_ref       text NOT NULL,
  standing      text NOT NULL CHECK (standing IN ('loaded','second copy','correction')),
  van_year      smallint,        -- Prairie Sound numbers start again each January,
  van_test_no   integer,         -- so the year is part of the key
  raw_row       text,
  received_at   timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ON health.audiogram_source (audiogram_id);
CREATE INDEX ON health.audiogram_source (van_year, van_test_no);
CREATE UNIQUE INDEX one_audiogram_per_van_test
  ON health.audiogram_source (van_year, van_test_no) WHERE standing = 'loaded';

-- Dr. Fox's written decisions. Rows are added, never changed. A reference that
-- is revised or withdrawn stays on view with its date and reason.
CREATE TABLE health.reference_decision (
  decision_id   integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  person_id     integer NOT NULL REFERENCES health.person,
  ear           text NOT NULL CHECK (ear IN ('L','R')),
  action        text NOT NULL CHECK (action IN ('revise','keep','withdraw')),
  audiogram_id  integer,                   -- the new reference, when action = revise
  basis         text CHECK (basis IN ('shift','improvement')),
  withdraws_id  integer UNIQUE REFERENCES health.reference_decision,
  decided_on    date NOT NULL,
  decided_by    text NOT NULL,
  reason        text NOT NULL,
  entered_at    timestamptz NOT NULL DEFAULT now(),
  FOREIGN KEY (audiogram_id, person_id) REFERENCES health.audiogram (audiogram_id, person_id),
  CHECK ((action = 'revise') = (audiogram_id IS NOT NULL)),
  CHECK ((action = 'revise') = (basis IS NOT NULL)),
  CHECK ((action = 'withdraw') = (withdraws_id IS NOT NULL))
);
CREATE INDEX ON health.reference_decision (person_id, ear);

-- A finding that a shift is or is not due to noise at work, 29 CFR 1904.10(b)(6).
CREATE TABLE health.work_related_finding (
  finding_id    integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  person_id     integer NOT NULL REFERENCES health.person,
  ear           text NOT NULL CHECK (ear IN ('L','R')),
  audiogram_id  integer NOT NULL,
  work_related  boolean NOT NULL,
  found_on      date NOT NULL,
  found_by      text NOT NULL,
  reason        text NOT NULL,
  entered_at    timestamptz NOT NULL DEFAULT now(),
  FOREIGN KEY (audiogram_id, person_id) REFERENCES health.audiogram (audiogram_id, person_id)
);

-- A working instruction a manager must act on, with no medical reason given.
CREATE TABLE health.protector_instruction (
  instruction_id integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  person_id      integer NOT NULL REFERENCES health.person,
  instruction    text NOT NULL,
  given_on       date NOT NULL,
  given_by       text NOT NULL,
  ended_on       date
);

CREATE TABLE health.osha300_entry (
  entry_id        integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  log_year        smallint NOT NULL,
  establishment   text NOT NULL,
  case_no         text NOT NULL,
  person_id       integer NOT NULL REFERENCES health.person,
  employee_no     text,
  job_title       text,
  onset_date      date NOT NULL,
  where_occurred  text,
  description     text NOT NULL,
  lined_out_on    date,
  lined_out_why   text,
  source_ref      text,
  UNIQUE (log_year, establishment, case_no)
);
CREATE TABLE health.osha300_ear (
  entry_id      integer NOT NULL REFERENCES health.osha300_entry,
  ear           text NOT NULL CHECK (ear IN ('L','R')),
  audiogram_id  integer NOT NULL REFERENCES health.audiogram,   -- the one reflecting the case
  PRIMARY KEY (entry_id, ear)
);

CREATE TABLE health.respirator_evaluation (
  evaluation_no  text PRIMARY KEY,
  person_id      integer NOT NULL REFERENCES health.person,
  eval_date      date NOT NULL,
  eval_type      text NOT NULL CHECK (eval_type IN ('Initial','Review')),
  outcome        text NOT NULL CHECK (outcome IN ('Cleared','Cleared with limits','Not cleared')),
  limits         text,
  next_due       date NOT NULL,
  evaluator      text NOT NULL,
  source_ref     text,
  version        integer NOT NULL DEFAULT 1,
  CHECK (next_due > eval_date),
  CHECK (outcome <> 'Cleared with limits' OR limits IS NOT NULL)
);
CREATE INDEX ON health.respirator_evaluation (person_id, eval_date DESC);

-- Held apart from the evaluation so that only the nurse can be given it.
CREATE TABLE health.respirator_clinical_note (
  evaluation_no  text PRIMARY KEY REFERENCES health.respirator_evaluation,
  note           text NOT NULL
);

-- Family medical history is genetic information under 29 CFR part 1635. What was
-- already collected is kept here, closed. Nothing adds to this table.
CREATE TABLE health.family_history_closed (
  evaluation_no  text PRIMARY KEY REFERENCES health.respirator_evaluation,
  family_history text NOT NULL
);

-- Scans stay on file storage. The database holds the place, the size and a
-- fingerprint that shows whether the file has been altered.
CREATE TABLE health.scan (
  scan_id        integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  audiogram_id   integer REFERENCES health.audiogram,
  evaluation_no  text REFERENCES health.respirator_evaluation,
  file_path      text NOT NULL UNIQUE,
  sha256         text NOT NULL CHECK (sha256 ~ '^[0-9a-f]{64}$'),
  bytes          bigint NOT NULL CHECK (bytes > 0),
  pages          smallint,
  registered_at  timestamptz NOT NULL DEFAULT now(),
  CHECK (num_nonnulls(audiogram_id, evaluation_no) = 1)
);
CREATE INDEX ON health.scan (audiogram_id);
CREATE INDEX ON health.scan (evaluation_no);

-- Audiograms received that could not be placed with a person.
CREATE TABLE health.unplaced_audiogram (
  unplaced_id    integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  source_file    text NOT NULL,
  row_ref        text NOT NULL,
  van_year       smallint,
  van_test_no    integer,
  name_on_row    text,
  birth_on_row   text,
  test_date      date,
  record         jsonb NOT NULL,         -- header particulars and levels, ready to place
  raw_row        text,
  reason         text NOT NULL,
  received_at    timestamptz NOT NULL DEFAULT now(),
  settled_on     date,
  settled_by     text,
  audiogram_id   integer REFERENCES health.audiogram,
  settlement     text
);
CREATE UNIQUE INDEX one_unplaced_per_van_test
  ON health.unplaced_audiogram (van_year, van_test_no) WHERE van_test_no IS NOT NULL;

-- Work list for Ms. Perkins: doubts from the conversion and from each van file.
CREATE TABLE health.check_item (
  item_id       integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  kind          text NOT NULL,
  standing      text NOT NULL CHECK (standing IN ('Not loaded','Loaded with a doubt','For information')),
  person_id     integer REFERENCES health.person,
  audiogram_id  integer REFERENCES health.audiogram,
  source_file   text,
  row_ref       text,
  what          text NOT NULL,
  to_do         text,
  raised_at     timestamptz NOT NULL DEFAULT now(),
  settled_on    date,
  settled_by    text,
  settlement    text
);

CREATE TABLE health.conversion_count (
  seq           smallint PRIMARY KEY,
  source        text NOT NULL,
  records       text NOT NULL,
  received      integer NOT NULL,
  loaded        integer NOT NULL,
  second_copies integer NOT NULL,
  not_loaded    integer NOT NULL,
  remark        text,
  CHECK (received = loaded + second_copies + not_loaded)
);

-- How long each class of record is kept after the last day of employment.
CREATE TABLE health.retention_rule (
  record_class     text PRIMARY KEY,
  years_after_last_separation smallint NOT NULL,
  authority        text NOT NULL
);

-- Who may sign on. A manager's entry lapses when his employment ends.
CREATE TABLE core.app_user (
  email      citext PRIMARY KEY,
  full_name  text NOT NULL,
  role       text NOT NULL CHECK (role IN ('nurse','audiologist','safety','hr','manager')),
  location   text REFERENCES health.location,
  person_id  integer REFERENCES health.person,
  active     boolean NOT NULL DEFAULT true,
  CHECK ((role = 'manager') = (location IS NOT NULL))
);

CREATE TABLE core.access_log (              -- requirement 4.2, viewing
  log_id      bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  at          timestamptz NOT NULL DEFAULT clock_timestamp(),
  user_email  text NOT NULL,
  what        text NOT NULL,
  person_ids  integer[] NOT NULL,
  detail      text
);
CREATE INDEX access_log_person ON core.access_log USING gin (person_ids);

CREATE TABLE core.change_log (              -- requirement 4.2, additions and corrections
  log_id      bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  at          timestamptz NOT NULL DEFAULT clock_timestamp(),
  user_name   text NOT NULL,
  table_name  text NOT NULL,
  action      text NOT NULL,
  person_id   integer,
  reason      text,
  old_row     jsonb,
  new_row     jsonb
);
CREATE INDEX ON core.change_log (person_id);

CREATE TABLE van.van_row (                  -- staging; emptied by van.load_file
  line_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  testid text, employercode text, empno text, lastname text, firstname text, dob text,
  testdate text, testtime text, site text, testtype text, hrsquiet text, hpdworn text,
  roomok text, technician text, audserial text, caldate text,
  r500 text, r1000 text, r2000 text, r3000 text, r4000 text, r6000 text, r8000 text,
  l500 text, l1000 text, l2000 text, l3000 text, l4000 text, l6000 text, l8000 text
);
CREATE TABLE van.file_log (
  file_log_id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  file_name text NOT NULL, loaded_at timestamptz NOT NULL DEFAULT now(),
  received int NOT NULL, added int NOT NULL, already_held int NOT NULL,
  corrected int NOT NULL, set_aside int NOT NULL
);

-- ---------------------------------------------------------------------
-- 3  SIGN-ON, LOGGING AND THE HEARING RULES
-- ---------------------------------------------------------------------
-- The person signed on is kept in a setting that lasts for one transaction only.
-- Under PgBouncer transaction pooling the next transaction may be another person's,
-- so the setting must not outlive the transaction. No sign-on means no access.

CREATE FUNCTION core.me() RETURNS core.app_user
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
  SELECT u FROM core.app_user u
   WHERE u.email = nullif(current_setting('wdc.user', true), '')::citext
     AND u.active
     AND (u.person_id IS NULL OR EXISTS
          (SELECT 1 FROM health.employment e
            WHERE e.person_id = u.person_id
              AND (e.separated_on IS NULL OR e.separated_on >= current_date)));
$$;

CREATE FUNCTION core.my_role() RETURNS text
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
  SELECT (core.me()).role;
$$;

CREATE FUNCTION core.require(VARIADIC p_roles text[]) RETURNS core.app_user
LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE u core.app_user := core.me();
BEGIN
  IF u.role IS NULL THEN
    RAISE EXCEPTION 'Nobody is signed on for this transaction' USING ERRCODE = 'insufficient_privilege';
  END IF;
  IF NOT u.role = ANY (p_roles) THEN
    RAISE EXCEPTION 'This account may not use this function' USING ERRCODE = 'insufficient_privilege';
  END IF;
  RETURN u;
END $$;

CREATE FUNCTION app.sign_on(p_email text) RETURNS text
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM set_config('wdc.user', lower(trim(p_email)), true);      -- true = this transaction only
  IF core.my_role() IS NULL THEN
    RAISE LOG 'wdc_health: sign-on refused for %', p_email;
    RAISE EXCEPTION 'This account is not registered for the health records'
      USING ERRCODE = 'insufficient_privilege';
  END IF;
  RETURN core.my_role();
END $$;

-- Writes who, whose, what and when before any record is handed out. If the row
-- cannot be written, nothing is shown. RAISE LOG also puts the entry in the server
-- log at once, where it stays even if the application rolls the transaction back.
CREATE FUNCTION core.log_view(p_what text, p_persons integer[], p_detail text DEFAULT NULL) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE v_user text := nullif(current_setting('wdc.user', true), '');
BEGIN
  INSERT INTO core.access_log (user_email, what, person_ids, detail)
  VALUES (coalesce(v_user, session_user), p_what, coalesce(p_persons, '{}'), p_detail);
  RAISE LOG 'wdc_health view: user=% what=% persons=% detail=%', v_user, p_what, p_persons, p_detail;
END $$;

-- Each addition, correction and deletion, with the former value.
CREATE FUNCTION core.log_change() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE
  o jsonb := CASE WHEN TG_OP <> 'INSERT' THEN to_jsonb(OLD) END;
  n jsonb := CASE WHEN TG_OP <> 'DELETE' THEN to_jsonb(NEW) END;
  r jsonb := coalesce(n, o);
  v_person integer := (r->>'person_id')::int;
BEGIN
  IF TG_OP = 'UPDATE' AND o = n THEN RETURN NULL; END IF;
  IF v_person IS NULL AND r ? 'audiogram_id' THEN
    SELECT a.person_id INTO v_person FROM health.audiogram a WHERE a.audiogram_id = (r->>'audiogram_id')::int;
  END IF;
  IF v_person IS NULL AND r ? 'evaluation_no' THEN
    SELECT v.person_id INTO v_person FROM health.respirator_evaluation v WHERE v.evaluation_no = r->>'evaluation_no';
  END IF;
  INSERT INTO core.change_log (user_name, table_name, action, person_id, reason, old_row, new_row)
  VALUES (coalesce(nullif(current_setting('wdc.user', true), ''), session_user),
          TG_TABLE_SCHEMA || '.' || TG_TABLE_NAME, TG_OP, v_person,
          nullif(current_setting('wdc.reason', true), ''), o, n);
  RETURN NULL;
END $$;

CREATE FUNCTION core.log_is_permanent() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'The access and change logs may only be added to';
END $$;

-- On a new audiogram, notes the job, the location and the latest noise survey on the day.
CREATE FUNCTION core.fill_particulars() RETURNS trigger
LANGUAGE plpgsql SET search_path = health, core, public, pg_temp AS $$
BEGIN
  IF NEW.job_code IS NULL THEN
    SELECT s.job_code, s.location INTO NEW.job_code, NEW.location
      FROM health.assignment s
     WHERE s.person_id = NEW.person_id AND s.from_date <= NEW.test_date
       AND (s.to_date IS NULL OR s.to_date >= NEW.test_date);
  END IF;
  IF NEW.noise_survey_id IS NULL AND NEW.job_code IS NOT NULL THEN
    SELECT n.survey_id INTO NEW.noise_survey_id FROM health.noise_survey n
     WHERE n.location = NEW.location AND n.job_code = NEW.job_code AND n.survey_date <= NEW.test_date
     ORDER BY n.survey_date DESC LIMIT 1;
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER fill_particulars BEFORE INSERT ON health.audiogram
  FOR EACH ROW EXECUTE FUNCTION core.fill_particulars();

-- One row per audiogram and ear, with the figures the rules use.
-- sum3 is the sum, not the average, of 2000, 3000 and 4000 Hz. Comparing sums in whole
-- numbers (30 for a 10 dB shift, 75 for a 25 dB level) keeps rounding out of the decision.
CREATE VIEW core.ear_result WITH (security_invoker = true) AS
SELECT a.audiogram_id, a.person_id, a.test_date, a.test_kind, l.ear,
       CASE WHEN count(l.db) FILTER (WHERE l.hz IN (2000,3000,4000)) = 3
            THEN sum(l.db) FILTER (WHERE l.hz IN (2000,3000,4000)) END::int           AS sum3,
       coalesce(bool_or(l.result = 'no response') FILTER (WHERE l.hz IN (2000,3000,4000)), false) AS at_least,
       ( -- fit to be a baseline, 29 CFR 1910.95(g)(5) and (h):
         (coalesce(a.hours_quiet >= 14, false)        -- 14 hours away from workplace noise, or
          OR coalesce(a.hpd_worn, false)              -- protectors worn in its place
          OR coalesce(a.quiet_14h, false))            -- (older records: ticked yes)
         AND a.room_ok IS DISTINCT FROM false         -- room not known to have failed
         AND a.calibrated_on >= a.test_date - interval '1 year'
         AND count(l.db) FILTER (WHERE l.hz <= 6000) = 6 )                            AS baseline_ok
  FROM health.audiogram a JOIN health.audiogram_level l USING (audiogram_id)
 GROUP BY a.audiogram_id, l.ear;

-- The reference for one ear at a given test. Dr. Fox's latest decision that has not
-- been withdrawn governs tests later than the audiogram he named. Without one, it is
-- the earliest audiogram on file fit to be a baseline, whoever the employer was.
CREATE FUNCTION core.reference_for(p_person int, p_ear text, p_test_date date, p_as_of date)
RETURNS TABLE (audiogram_id int, decision_id int)
LANGUAGE sql STABLE SET search_path = health, core, public, pg_temp AS $$
  (SELECT d.audiogram_id, d.decision_id
     FROM health.reference_decision d JOIN health.audiogram a USING (audiogram_id)
    WHERE d.person_id = p_person AND d.ear = p_ear AND d.action = 'revise'
      AND d.decided_on <= p_as_of AND a.test_date < p_test_date
      AND NOT EXISTS (SELECT 1 FROM health.reference_decision w
                       WHERE w.withdraws_id = d.decision_id AND w.decided_on <= p_as_of)
    ORDER BY d.decided_on DESC, d.decision_id DESC LIMIT 1)
  UNION ALL
  (SELECT b.audiogram_id, NULL::int
     FROM (SELECT r.audiogram_id, r.test_date FROM core.ear_result r
            WHERE r.person_id = p_person AND r.ear = p_ear AND r.baseline_ok
            ORDER BY r.test_date, r.audiogram_id LIMIT 1) b
    WHERE b.test_date < p_test_date)
  LIMIT 1;
$$;

-- The annual audiogram of each person and ear for a year. A retest within 30 days
-- stands in its place, 29 CFR 1910.95(g)(7)(ii) and Dr. Fox's letter of 11 December 2017.
CREATE FUNCTION core.annual_for(p_year int)
RETURNS TABLE (person_id int, ear text, annual_id int, annual_date date, annual_sum3 int,
               standing_id int, standing_date date, sum3 int, at_least boolean,
               late_retest date, late_sum3 int)
LANGUAGE sql STABLE SET search_path = health, core, public, pg_temp AS $$
  WITH e AS (SELECT * FROM core.ear_result r
              WHERE r.test_date >= make_date(p_year,1,1) AND r.test_date < make_date(p_year+1,2,1)),
  a AS (SELECT DISTINCT ON (e.person_id, e.ear) e.* FROM e
         WHERE e.test_kind = 'annual' AND e.test_date < make_date(p_year+1,1,1)
         ORDER BY e.person_id, e.ear, e.test_date DESC)
  SELECT a.person_id, a.ear, a.audiogram_id, a.test_date, a.sum3,
         coalesce(r.audiogram_id, a.audiogram_id), coalesce(r.test_date, a.test_date),
         CASE WHEN r.audiogram_id IS NULL THEN a.sum3 ELSE r.sum3 END,
         CASE WHEN r.audiogram_id IS NULL THEN a.at_least ELSE r.at_least END,
         late.test_date, late.sum3
    FROM a
    LEFT JOIN LATERAL (SELECT * FROM e WHERE e.person_id = a.person_id AND e.ear = a.ear
                          AND e.test_kind = 'retest' AND e.sum3 IS NOT NULL
                          AND e.test_date - a.test_date BETWEEN 0 AND 30
                        ORDER BY e.test_date DESC LIMIT 1) r ON true
    LEFT JOIN LATERAL (SELECT * FROM e WHERE e.person_id = a.person_id AND e.ear = a.ear
                          AND e.test_kind = 'retest' AND e.test_date - a.test_date > 30
                          AND e.test_date < make_date(p_year+1,1,1)
                        ORDER BY e.test_date DESC LIMIT 1) late ON true;
$$;

-- Every person and ear tested in the year, measured against the reference, with the
-- OSHA 300 Log decision. The reports below take their rows from here.
CREATE FUNCTION core.compare_year(p_year int, p_as_of date)
RETURNS TABLE (person_id int, ear text, reference_id int, reference_date date, ref_sum3 int,
               decision_id int, annual_id int, annual_date date, annual_sum3 int,
               standing_id int, standing_date date, sum3 int, at_least boolean,
               shift3 int, sts boolean, case_id int, case_sum3 int,
               to_record text, why text, late_retest date, late_sum3 int)
LANGUAGE sql STABLE SET search_path = health, core, public, pg_temp AS $$
  SELECT y.person_id, y.ear, ref.audiogram_id, b.test_date, b.sum3, ref.decision_id,
         y.annual_id, y.annual_date, y.annual_sum3, y.standing_id, y.standing_date, y.sum3, y.at_least,
         y.sum3 - b.sum3, (y.sum3 - b.sum3 >= 30), c.entry_id, c.sum3,
         CASE WHEN ref.audiogram_id IS NULL OR y.sum3 - b.sum3 IS NULL THEN 'Cannot be decided'
              WHEN y.sum3 - b.sum3 < 30 THEN NULL
              WHEN y.sum3 < 75                        THEN 'No'
              WHEN f.work_related IS FALSE            THEN 'No'
              WHEN y.sum3 - c.sum3 < 30               THEN 'No'
              ELSE 'Yes' END,
         CASE WHEN ref.audiogram_id IS NULL THEN 'No earlier audiogram fit to be a reference'
              WHEN y.sum3 - b.sum3 IS NULL  THEN 'A level at 2000, 3000 or 4000 Hz is missing'
              WHEN y.sum3 - b.sum3 < 30 THEN NULL
              WHEN y.sum3 < 75 THEN 'Average level is below 25 dB'
              WHEN f.work_related IS FALSE THEN
                   'Found not due to work: ' || f.found_by || ', ' || to_char(f.found_on,'FMDD Mon YYYY')
              WHEN y.sum3 - c.sum3 < 30 THEN
                   'Already recorded: case ' || c.case_no || ' of ' || c.log_year || ', average then '
                   || round(c.sum3/3.0,1) || ' dB; less than 10 dB change since'
              WHEN c.sum3 IS NOT NULL THEN
                   'New case: a further ' || round((y.sum3-c.sum3)/3.0,1) || ' dB since case '
                   || c.case_no || ' of ' || c.log_year || ' (average then ' || round(c.sum3/3.0,1) || ' dB)'
              ELSE 'Shift of 10 dB or more and average level of 25 dB or more' END,
         y.late_retest, y.late_sum3
    FROM core.annual_for(p_year) y
    LEFT JOIN LATERAL core.reference_for(y.person_id, y.ear, y.standing_date, p_as_of) ref ON true
    LEFT JOIN core.ear_result b ON b.audiogram_id = ref.audiogram_id AND b.ear = y.ear
    -- 29 CFR 1904.10(b)(2)(i): once a loss has been recorded, the log compares with the
    -- audiogram that reflected it, even where Dr. Fox has left his reference alone.
    LEFT JOIN LATERAL (SELECT h.entry_id, h.case_no, h.log_year, r.sum3
                         FROM health.osha300_ear oe
                         JOIN health.osha300_entry h USING (entry_id)
                         JOIN core.ear_result r ON r.audiogram_id = oe.audiogram_id AND r.ear = oe.ear
                        WHERE h.person_id = y.person_id AND oe.ear = y.ear
                          AND (h.lined_out_on IS NULL OR h.lined_out_on > p_as_of)
                          AND r.test_date < y.annual_date
                        ORDER BY r.test_date DESC LIMIT 1) c ON true
    LEFT JOIN LATERAL (SELECT w.* FROM health.work_related_finding w
                        WHERE w.person_id = y.person_id AND w.ear = y.ear
                          AND w.audiogram_id IN (y.standing_id, y.annual_id) AND w.found_on <= p_as_of
                        ORDER BY w.found_on DESC, w.finding_id DESC LIMIT 1) f ON true;
$$;

CREATE FUNCTION core.current_no(p_person int) RETURNS text
LANGUAGE sql STABLE SET search_path = health, core, public, pg_temp AS $$
  SELECT CASE WHEN e.company = 'WDC' THEN e.employee_no ELSE e.company || ' ' || e.employee_no END
    FROM health.employment e WHERE e.person_id = p_person
   ORDER BY (e.company = 'WDC') DESC, e.hired_on DESC LIMIT 1;
$$;

-- Active employees in the hearing program: when the next test is due and whether
-- protectors must be worn. Managers receive the answer, never the reason.
CREATE FUNCTION core.program_status(p_as_of date)
RETURNS TABLE (person_id int, location text, job_code text, last_test date, due_on date,
               twa numeric, protectors text, instruction text)
LANGUAGE sql STABLE SET search_path = health, core, public, pg_temp AS $$
  WITH staff AS (
    SELECT s.person_id, s.location, s.job_code, s.from_date,
           (SELECT min(x.from_date) FROM health.assignment x JOIN health.job xj USING (job_code)
             WHERE x.person_id = s.person_id AND xj.hearing_program AND x.from_date >= e.hired_on) AS began
      FROM health.assignment s JOIN health.job j USING (job_code)
      JOIN health.employment e ON e.person_id = s.person_id AND e.company = 'WDC'
       AND e.hired_on <= p_as_of AND (e.separated_on IS NULL OR e.separated_on >= p_as_of)
     WHERE j.hearing_program AND s.from_date <= p_as_of AND (s.to_date IS NULL OR s.to_date >= p_as_of))
  SELECT st.person_id, st.location, st.job_code, t.last_test,
         CASE WHEN t.last_test IS NULL THEN (st.began + interval '6 months')::date
              ELSE greatest((t.last_test + interval '1 year')::date, st.began) END,
         n.twa_dba,
         CASE WHEN n.twa_dba >= 90 THEN 'Required'
              WHEN n.twa_dba >= 85 AND (sh.shifted OR rv.revised OR NOT bl.has_baseline) THEN 'Required'
              WHEN n.twa_dba >= 85 THEN 'To be offered'
              WHEN n.twa_dba IS NULL THEN 'No survey on file'
              ELSE 'Not required' END,
         (SELECT string_agg(i.instruction, '; ') FROM health.protector_instruction i
           WHERE i.person_id = st.person_id AND i.given_on <= p_as_of AND (i.ended_on IS NULL OR i.ended_on > p_as_of))
    FROM staff st
    LEFT JOIN LATERAL (SELECT max(a.test_date) AS last_test FROM health.audiogram a
                        WHERE a.person_id = st.person_id AND a.test_kind = 'annual' AND a.test_date <= p_as_of) t ON true
    LEFT JOIN LATERAL (SELECT v.twa_dba FROM health.noise_survey v
                        WHERE v.location = st.location AND v.job_code = st.job_code AND v.survey_date <= p_as_of
                        ORDER BY v.survey_date DESC LIMIT 1) n ON true
    LEFT JOIN LATERAL (SELECT coalesce(bool_or(q.sum3 - rb.sum3 >= 30), false) AS shifted
                         FROM core.ear_result q
                         CROSS JOIN LATERAL core.reference_for(q.person_id, q.ear, q.test_date, p_as_of) rf
                         JOIN core.ear_result rb ON rb.audiogram_id = rf.audiogram_id AND rb.ear = q.ear
                        WHERE q.person_id = st.person_id
                          AND q.test_date = (SELECT max(z.test_date) FROM health.audiogram z
                                              WHERE z.person_id = st.person_id AND z.test_date <= p_as_of)) sh ON true
    LEFT JOIN LATERAL (SELECT EXISTS (SELECT 1 FROM health.reference_decision d
                                       WHERE d.person_id = st.person_id AND d.action = 'revise' AND d.basis = 'shift'
                                         AND d.decided_on <= p_as_of
                                         AND NOT EXISTS (SELECT 1 FROM health.reference_decision w
                                                          WHERE w.withdraws_id = d.decision_id)) AS revised) rv ON true
    LEFT JOIN LATERAL (SELECT count(DISTINCT r.ear) FILTER (WHERE r.baseline_ok) = 2 AS has_baseline
                         FROM core.ear_result r WHERE r.person_id = st.person_id) bl ON true;
$$;

-- Levels arrive as {"L500":"10", "L3000":"NT", "L4000":"NR", ...}
-- NT = not tested, NR = no response at the limit of the audiometer.
CREATE FUNCTION core.put_levels(p_audiogram int, p_levels jsonb) RETURNS void
LANGUAGE plpgsql SET search_path = health, core, public, pg_temp AS $$
DECLARE k text; v text; e text; f int;
BEGIN
  FOR k, v IN SELECT * FROM jsonb_each_text(p_levels) LOOP
    e := left(k,1); f := substr(k,2)::int;
    INSERT INTO health.audiogram_level AS t (audiogram_id, ear, hz, result, db)
    VALUES (p_audiogram, e, f,
            CASE v WHEN 'NT' THEN 'not tested' WHEN 'NR' THEN 'no response' ELSE 'heard' END,
            CASE v WHEN 'NT' THEN NULL WHEN 'NR' THEN CASE WHEN f = 8000 THEN 90 ELSE 100 END ELSE v::int END)
    ON CONFLICT (audiogram_id, ear, hz) DO UPDATE SET result = EXCLUDED.result, db = EXCLUDED.db
      WHERE (t.result, t.db) IS DISTINCT FROM (EXCLUDED.result, EXCLUDED.db);
  END LOOP;
END $$;

CREATE FUNCTION core.new_audiogram(p_person int, p_head jsonb, p_levels jsonb) RETURNS int
LANGUAGE plpgsql SET search_path = health, core, public, pg_temp AS $$
DECLARE h health.audiogram; v_id int;
BEGIN
  h := jsonb_populate_record(NULL::health.audiogram, p_head);
  IF (SELECT count(*) FROM jsonb_object_keys(p_levels) k
       WHERE k ~ '^[LR](500|1000|2000|3000|4000|6000|8000)$') <> 14 THEN
    RAISE EXCEPTION 'An audiogram needs seven frequencies in each ear; enter NT where one was not tested';
  END IF;
  INSERT INTO health.audiogram (person_id, test_date, test_time, test_kind, tested_by, examiner, site,
         audiometer, calibrated_on, hours_quiet, hpd_worn, quiet_14h, room_ok, room_levels, job_as_recorded, remarks)
  VALUES (p_person, h.test_date, h.test_time, h.test_kind, h.tested_by, h.examiner, h.site,
         h.audiometer, h.calibrated_on, h.hours_quiet, h.hpd_worn, h.quiet_14h, h.room_ok, h.room_levels,
         h.job_as_recorded, h.remarks)
  RETURNING audiogram_id INTO v_id;
  PERFORM core.put_levels(v_id, p_levels);
  RETURN v_id;
END $$;

-- ---------------------------------------------------------------------
-- 4  FUNCTIONS THE APPLICATION MAY CALL
-- ---------------------------------------------------------------------
-- 4a  Reports. Owned by wdc_owner. Each checks the role, holds a manager to his own
--     location, writes the access log, and hands out the report's columns and no others.

CREATE FUNCTION core.location_allowed(u core.app_user, p_location text) RETURNS text
LANGUAGE plpgsql STABLE SET search_path = health, core, public, pg_temp AS $$
BEGIN
  IF u.role = 'manager' THEN
    IF p_location IS NOT NULL AND p_location <> u.location THEN
      RAISE EXCEPTION 'A manager may see only his own location' USING ERRCODE = 'insufficient_privilege';
    END IF;
    RETURN u.location;
  END IF;
  RETURN p_location;                                    -- null = all locations
END $$;

-- 3.3 Shift Report
CREATE FUNCTION app.shift_report(p_year int, p_as_of date DEFAULT current_date)
RETURNS TABLE (person_id int, employee_no text, employee text, location text, job text, ear text,
               reference_date date, reference_taken_by text, reference_set_by text, reference_avg numeric,
               annual_date date, retest_stands boolean, annual_avg numeric, shift_db numeric,
               at_least boolean, enter_on_300_log text, reason text, log_status text)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
DECLARE v_ids int[];
BEGIN
  PERFORM core.require('nurse','audiologist','safety');
  SELECT array_agg(DISTINCT c.person_id) INTO v_ids FROM core.compare_year(p_year, p_as_of) c WHERE c.sts;
  PERFORM core.log_view('Shift Report', v_ids, 'testing year ' || p_year);
  RETURN QUERY
  SELECT c.person_id, core.current_no(c.person_id), p.last_name || ', ' || p.first_name,
         st.location, j.title, CASE c.ear WHEN 'L' THEN 'Left' ELSE 'Right' END,
         c.reference_date, ra.tested_by,
         CASE WHEN c.decision_id IS NULL THEN 'Earliest valid audiogram'
              ELSE 'Dr. Fox, ' || (SELECT to_char(d.decided_on,'FMDD Mon YYYY') FROM health.reference_decision d
                                    WHERE d.decision_id = c.decision_id) END,
         round(c.ref_sum3/3.0,1), c.standing_date, c.standing_id <> c.annual_id,
         round(c.sum3/3.0,1), round(c.shift3/3.0,1), c.at_least, c.to_record, c.why,
         coalesce((SELECT CASE WHEN h.lined_out_on IS NULL THEN 'Entered, case ' || h.case_no
                               ELSE 'Case ' || h.case_no || ', lined out ' || to_char(h.lined_out_on,'FMDD Mon YYYY') END
                     FROM health.osha300_entry h JOIN health.osha300_ear oe USING (entry_id)
                    WHERE h.person_id = c.person_id AND oe.ear = c.ear AND h.log_year = p_year LIMIT 1),
                  CASE WHEN c.to_record = 'Yes' THEN 'Not yet entered' ELSE 'None' END)
    FROM core.compare_year(p_year, p_as_of) c
    JOIN health.person p USING (person_id)
    JOIN health.audiogram ra ON ra.audiogram_id = c.reference_id
    JOIN health.audiogram st ON st.audiogram_id = c.standing_id
    LEFT JOIN health.job j ON j.job_code = st.job_code
   WHERE c.sts
   ORDER BY 3, 6;
END $$;

-- Goes with 3.3: tests of the year that the report cannot decide, and late retests.
CREATE FUNCTION app.shift_report_open_points(p_year int, p_as_of date DEFAULT current_date)
RETURNS TABLE (person_id int, employee_no text, employee text, ear text, annual_date date, point text)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
DECLARE v_ids int[];
BEGIN
  PERFORM core.require('nurse','audiologist','safety');
  SELECT array_agg(DISTINCT c.person_id) INTO v_ids FROM core.compare_year(p_year, p_as_of) c
   WHERE (c.reference_id IS NOT NULL AND c.shift3 IS NULL) OR c.late_retest IS NOT NULL;
  PERFORM core.log_view('Shift Report, open points', v_ids, 'testing year ' || p_year);
  RETURN QUERY
  SELECT c.person_id, core.current_no(c.person_id), p.last_name || ', ' || p.first_name,
         CASE c.ear WHEN 'L' THEN 'Left' ELSE 'Right' END, c.standing_date,
         CASE WHEN c.shift3 IS NULL THEN c.why
              ELSE 'Retest of ' || to_char(c.late_retest,'FMDD Mon YYYY') || ' came '
                   || (c.late_retest - c.annual_date) || ' days after the annual, past the 30 allowed, and does not replace it. Average on retest '
                   || coalesce(round(c.late_sum3/3.0,1)::text,'incomplete') || ' dB' END
    FROM core.compare_year(p_year, p_as_of) c JOIN health.person p USING (person_id)
   WHERE (c.reference_id IS NOT NULL AND c.shift3 IS NULL) OR (c.late_retest IS NOT NULL AND c.sts)
   ORDER BY 3, 4;
END $$;

-- 3.4 Hearing tests due or overdue, and protectors required
CREATE FUNCTION app.hearing_due(p_location text DEFAULT NULL, p_everyone boolean DEFAULT false,
                                p_as_of date DEFAULT current_date)
RETURNS TABLE (location text, employee_no text, employee text, job text, due_on date, status text,
               protectors text, protector_instruction text)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
DECLARE u core.app_user := core.require('nurse','safety','manager');
        v_loc text := core.location_allowed(u, p_location); v_ids int[];
BEGIN
  SELECT array_agg(s.person_id) INTO v_ids FROM core.program_status(p_as_of) s
   WHERE (v_loc IS NULL OR s.location = v_loc) AND (p_everyone OR s.due_on <= p_as_of + 60);
  PERFORM core.log_view('Hearing tests due and protectors', v_ids, coalesce(v_loc,'all locations'));
  RETURN QUERY
  SELECT s.location, core.current_no(s.person_id), p.last_name || ', ' || p.first_name, j.title, s.due_on,
         CASE WHEN s.due_on < p_as_of THEN 'Overdue' WHEN s.due_on <= p_as_of + 60 THEN 'Due within 60 days'
              ELSE 'Not yet due' END,
         s.protectors, s.instruction
    FROM core.program_status(p_as_of) s JOIN health.person p USING (person_id) JOIN health.job j USING (job_code)
   WHERE s.person_id = ANY (v_ids)
   ORDER BY s.location, s.due_on, 3;
END $$;

-- 3.5 Respirator clearance list. Gives the standing and the limits. Does not give the
--     medical reason: 29 CFR 1910.134(e)(6)(i) and 29 CFR 1630.14(c)(1).
CREATE FUNCTION app.respirator_clearance(p_location text DEFAULT NULL, p_as_of date DEFAULT current_date)
RETURNS TABLE (location text, employee_no text, employee text, job text, standing text, limits text,
               evaluated_on date, next_due date)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
DECLARE u core.app_user := core.require('nurse','safety','hr','manager');
        v_loc text := core.location_allowed(u, p_location); v_ids int[];
BEGIN
  SELECT array_agg(s.person_id) INTO v_ids
    FROM health.assignment s
    JOIN health.employment e ON e.person_id = s.person_id AND e.company = 'WDC'
     AND e.hired_on <= p_as_of AND (e.separated_on IS NULL OR e.separated_on >= p_as_of)
   WHERE s.from_date <= p_as_of AND (s.to_date IS NULL OR s.to_date >= p_as_of)
     AND (v_loc IS NULL OR s.location = v_loc);
  PERFORM core.log_view('Respirator clearance list', v_ids, coalesce(v_loc,'all locations'));
  RETURN QUERY
  SELECT s.location, core.current_no(s.person_id), p.last_name || ', ' || p.first_name, j.title,
         CASE WHEN v.evaluation_no IS NULL THEN 'No evaluation on file'
              WHEN v.outcome = 'Not cleared' THEN 'Not cleared'
              WHEN v.next_due < p_as_of THEN 'Expired, evaluation overdue'
              ELSE v.outcome END,
         v.limits, v.eval_date, v.next_due
    FROM health.assignment s JOIN health.person p USING (person_id) JOIN health.job j USING (job_code)
    LEFT JOIN LATERAL (SELECT * FROM health.respirator_evaluation r
                        WHERE r.person_id = s.person_id AND r.eval_date <= p_as_of
                        ORDER BY r.eval_date DESC, r.evaluation_no DESC LIMIT 1) v ON true
   WHERE s.person_id = ANY (v_ids) AND s.from_date <= p_as_of AND (s.to_date IS NULL OR s.to_date >= p_as_of)
   ORDER BY s.location, 3;
END $$;

-- Who has looked at one employee's record. No health information in it.
CREATE FUNCTION app.access_history(p_person int, p_from date DEFAULT '2026-01-01', p_to date DEFAULT current_date)
RETURNS TABLE (at timestamptz, user_email text, what text, detail text)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
BEGIN
  PERFORM core.require('nurse','safety');
  RETURN QUERY SELECT l.at, l.user_email, l.what, l.detail FROM core.access_log l
    WHERE l.person_ids @> ARRAY[p_person] AND l.at >= p_from AND l.at < p_to + 1 ORDER BY l.at;
END $$;

-- Additions and corrections to one employee's record, with former values.
CREATE FUNCTION app.change_history(p_person int)
RETURNS TABLE (at timestamptz, user_name text, table_name text, action text, reason text, former jsonb, present jsonb)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
BEGIN
  PERFORM core.require('nurse');
  PERFORM core.log_view('Change history', ARRAY[p_person]);
  RETURN QUERY SELECT l.at, l.user_name, l.table_name, l.action, l.reason, l.old_row, l.new_row
    FROM core.change_log l WHERE l.person_id = p_person ORDER BY l.log_id;
END $$;

-- The Director of Safety appoints location managers. She can give no other role.
CREATE FUNCTION app.set_manager(p_email text, p_full_name text, p_location text, p_person int, p_active boolean DEFAULT true)
RETURNS void LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('safety');
  IF EXISTS (SELECT 1 FROM core.app_user WHERE email = p_email::citext AND role <> 'manager') THEN
    RAISE EXCEPTION 'That account already holds another role';
  END IF;
  INSERT INTO core.app_user (email, full_name, role, location, person_id, active)
  VALUES (p_email::citext, p_full_name, 'manager', p_location, p_person, p_active)
  ON CONFLICT (email) DO UPDATE SET full_name = EXCLUDED.full_name, location = EXCLUDED.location,
         person_id = EXCLUDED.person_id, active = EXCLUDED.active;
END $$;

-- People whose records of every class have passed their term. A list only. Nothing in
-- this database deletes a health record.
CREATE FUNCTION app.retention_review(p_as_of date DEFAULT current_date)
RETURNS TABLE (person_id int, employee text, last_separation date, earliest_disposal date)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
DECLARE v_years int := (SELECT max(years_after_last_separation) FROM health.retention_rule);
BEGIN
  PERFORM core.require('nurse','safety');
  RETURN QUERY
  SELECT p.person_id, p.last_name || ', ' || p.first_name, x.left_on, (x.left_on + make_interval(years => v_years))::date
    FROM health.person p
    JOIN (SELECT e.person_id, max(e.separated_on) AS left_on FROM health.employment e GROUP BY e.person_id
          HAVING bool_and(e.separated_on IS NOT NULL)) x USING (person_id)
   WHERE x.left_on + make_interval(years => v_years) <= p_as_of ORDER BY 4;
END $$;

-- 4b  Record functions. Owned by wdc_api, which row security binds (section 7). If one
--     of these left out its role check, the tables themselves would still refuse.
RESET ROLE;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA core TO wdc_api;
REVOKE EXECUTE ON FUNCTION core.log_change() FROM wdc_api;
REVOKE EXECUTE ON FUNCTION core.program_status(date) FROM wdc_api;
SET LOCAL ROLE wdc_api;

-- 3.1 Find an employee. Gives names, numbers and places only, no health information.
CREATE FUNCTION app.find_employee(p_text text)
RETURNS TABLE (person_id int, version int, employee text, former_names text, birth_date date, numbers text,
               location text, job text, employed boolean)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
DECLARE q text := '%' || replace(replace(replace(trim(p_text), '\', '\\'), '%', '\%'), '_', '\_') || '%';
BEGIN
  PERFORM core.require('nurse','hr','audiologist');
  IF length(trim(coalesce(p_text,''))) = 0 THEN RETURN; END IF;
  RETURN QUERY
  WITH hit AS (
    SELECT p.person_id FROM health.person p WHERE p.last_name ILIKE q
    UNION SELECT f.person_id FROM health.former_name f WHERE f.last_name ILIKE q
    UNION SELECT e.person_id FROM health.employment e WHERE e.employee_no = trim(p_text))
  SELECT p.person_id, p.version, p.last_name || ', ' || p.first_name || coalesce(' ' || p.middle_init, ''),
         (SELECT string_agg(f.last_name, ', ') FROM health.former_name f WHERE f.person_id = p.person_id),
         p.birth_date,
         (SELECT string_agg(e.company || ' ' || e.employee_no || ' (' || to_char(e.hired_on,'YYYY') || '-'
                 || coalesce(to_char(e.separated_on,'YYYY'),'') || ')', ', ' ORDER BY e.hired_on)
            FROM health.employment e WHERE e.person_id = p.person_id),
         s.location, j.title,
         EXISTS (SELECT 1 FROM health.employment e WHERE e.person_id = p.person_id
                  AND (e.separated_on IS NULL OR e.separated_on >= current_date))
    FROM hit JOIN health.person p USING (person_id)
    LEFT JOIN LATERAL (SELECT * FROM health.assignment a WHERE a.person_id = p.person_id
                        ORDER BY a.from_date DESC LIMIT 1) s ON true
    LEFT JOIN health.job j USING (job_code)
   ORDER BY 3 LIMIT 100;
END $$;

-- 3.2 One employee's hearing history in date order, one row per ear
CREATE FUNCTION app.hearing_history(p_person int, p_as_of date DEFAULT current_date)
RETURNS TABLE (audiogram_id int, version int, test_date date, kind text, tested_by text, examiner text, site text,
               audiometer text, calibrated_on date, hours_quiet smallint, protectors_worn boolean, room_ok boolean,
               job text, latest_noise_dba numeric, ear text, hz500 text, hz1000 text, hz2000 text, hz3000 text,
               hz4000 text, hz6000 text, hz8000 text, average_2_3_4k numeric, fit_to_be_reference boolean,
               reference_date date, shift_db numeric, standard_threshold_shift boolean, remarks text)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
BEGIN
  PERFORM core.require('nurse','audiologist');
  PERFORM core.log_view('Hearing history', ARRAY[p_person]);
  RETURN QUERY
  SELECT a.audiogram_id, a.version, a.test_date, a.test_kind, a.tested_by, a.examiner, a.site, a.audiometer,
         a.calibrated_on, a.hours_quiet, coalesce(a.hpd_worn, NULL), a.room_ok,
         coalesce(j.title, a.job_as_recorded), n.twa_dba,
         CASE r.ear WHEN 'L' THEN 'Left' ELSE 'Right' END,
         x.v[1], x.v[2], x.v[3], x.v[4], x.v[5], x.v[6], x.v[7],
         round(r.sum3/3.0,1), r.baseline_ok, b.test_date,
         round((r.sum3-b.sum3)/3.0,1), r.sum3 - b.sum3 >= 30, a.remarks
    FROM health.audiogram a
    JOIN core.ear_result r USING (audiogram_id)
    JOIN LATERAL (SELECT array_agg(CASE l.result WHEN 'not tested' THEN 'NT' WHEN 'no response' THEN 'NR'
                                   ELSE l.db::text END ORDER BY l.hz) AS v
                    FROM health.audiogram_level l
                   WHERE l.audiogram_id = a.audiogram_id AND l.ear = r.ear) x ON true
    LEFT JOIN health.job j USING (job_code)
    LEFT JOIN health.noise_survey n ON n.survey_id = a.noise_survey_id
    LEFT JOIN LATERAL core.reference_for(a.person_id, r.ear, a.test_date, p_as_of) rf ON true
    LEFT JOIN core.ear_result b ON b.audiogram_id = rf.audiogram_id AND b.ear = r.ear
   WHERE a.person_id = p_person
   ORDER BY a.test_date, a.test_kind, r.ear;
END $$;

-- Dr. Fox's decisions on one employee, revised and withdrawn ones included
CREATE FUNCTION app.reference_history(p_person int)
RETURNS TABLE (decision_id int, ear text, action text, reference_date date, decided_on date, decided_by text,
               reason text, withdrawn_on date, withdrawn_why text)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
BEGIN
  PERFORM core.require('nurse','audiologist');
  PERFORM core.log_view('Reference decisions', ARRAY[p_person]);
  RETURN QUERY
  SELECT d.decision_id, d.ear, d.action, a.test_date, d.decided_on, d.decided_by, d.reason, w.decided_on, w.reason
    FROM health.reference_decision d
    LEFT JOIN health.audiogram a USING (audiogram_id)
    LEFT JOIN health.reference_decision w ON w.withdraws_id = d.decision_id
   WHERE d.person_id = p_person ORDER BY d.ear, d.decided_on, d.decision_id;
END $$;

-- One employee's respirator evaluations with the clinical note. Nurse only.
CREATE FUNCTION app.respirator_history(p_person int)
RETURNS TABLE (evaluation_no text, version int, eval_date date, eval_type text, outcome text, limits text,
               clinical_note text, next_due date, evaluator text)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
BEGIN
  PERFORM core.require('nurse');
  PERFORM core.log_view('Respirator evaluations', ARRAY[p_person]);
  RETURN QUERY
  SELECT r.evaluation_no, r.version, r.eval_date, r.eval_type, r.outcome, r.limits, n.note, r.next_due, r.evaluator
    FROM health.respirator_evaluation r LEFT JOIN health.respirator_clinical_note n USING (evaluation_no)
   WHERE r.person_id = p_person ORDER BY r.eval_date, r.evaluation_no;
END $$;

-- 3.6 A copy of everything held on one employee, for that employee
CREATE FUNCTION app.employee_copy(p_person int) RETURNS jsonb
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE r jsonb;
BEGIN
  PERFORM core.require('nurse');
  PERFORM core.log_view('Copy of whole record for the employee', ARRAY[p_person]);
  SELECT jsonb_build_object(
   'person', to_jsonb(p) - 'version',
   'former_names', (SELECT jsonb_agg(f.last_name) FROM health.former_name f WHERE f.person_id = p.person_id),
   'employment', (SELECT jsonb_agg(to_jsonb(e) - 'person_id' ORDER BY e.hired_on) FROM health.employment e WHERE e.person_id = p.person_id),
   'location_and_job', (SELECT jsonb_agg(to_jsonb(s) - 'person_id' ORDER BY s.from_date) FROM health.assignment s WHERE s.person_id = p.person_id),
   'noise_surveys_for_those_jobs', (SELECT jsonb_agg(DISTINCT to_jsonb(n)) FROM health.assignment s JOIN health.noise_survey n
        USING (location, job_code) WHERE s.person_id = p.person_id AND n.survey_date >= s.from_date - 1500
        AND (s.to_date IS NULL OR n.survey_date <= s.to_date)),
   'audiograms', (SELECT jsonb_agg((to_jsonb(a) - 'person_id') || jsonb_build_object(
        'levels', (SELECT jsonb_object_agg(l.ear || l.hz, CASE l.result WHEN 'heard' THEN l.db::text ELSE l.result END)
                     FROM health.audiogram_level l WHERE l.audiogram_id = a.audiogram_id),
        'came_from', (SELECT jsonb_agg(o.source_file || ', ' || o.row_ref) FROM health.audiogram_source o WHERE o.audiogram_id = a.audiogram_id))
        ORDER BY a.test_date) FROM health.audiogram a WHERE a.person_id = p.person_id),
   'reference_decisions', (SELECT jsonb_agg(to_jsonb(d) - 'person_id' ORDER BY d.decided_on, d.ear) FROM health.reference_decision d WHERE d.person_id = p.person_id),
   'findings_on_cause', (SELECT jsonb_agg(to_jsonb(w) - 'person_id') FROM health.work_related_finding w WHERE w.person_id = p.person_id),
   'protector_instructions', (SELECT jsonb_agg(to_jsonb(i) - 'person_id') FROM health.protector_instruction i WHERE i.person_id = p.person_id),
   'osha_300_entries', (SELECT jsonb_agg(to_jsonb(h) - 'person_id' ORDER BY h.onset_date) FROM health.osha300_entry h WHERE h.person_id = p.person_id),
   'respirator_evaluations', (SELECT jsonb_agg((to_jsonb(v) - 'person_id') || jsonb_build_object('clinical_note', c.note,
        'family_history', g.family_history) ORDER BY v.eval_date) FROM health.respirator_evaluation v
        LEFT JOIN health.respirator_clinical_note c USING (evaluation_no)
        LEFT JOIN health.family_history_closed g USING (evaluation_no) WHERE v.person_id = p.person_id),
   'scans', (SELECT jsonb_agg(s.file_path) FROM health.scan s LEFT JOIN health.audiogram a USING (audiogram_id)
        LEFT JOIN health.respirator_evaluation v USING (evaluation_no)
        WHERE coalesce(a.person_id, v.person_id) = p.person_id),
   'open_questions', (SELECT jsonb_agg(k.what) FROM health.check_item k WHERE k.person_id = p.person_id AND k.settled_on IS NULL))
   INTO r FROM health.person p WHERE p.person_id = p_person;
  RETURN r;
END $$;

-- Nurse: add an audiogram from paper
CREATE FUNCTION app.add_audiogram(p_person int, p_particulars jsonb, p_levels jsonb) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('nurse');
  RETURN core.new_audiogram(p_person, p_particulars, p_levels);
END $$;

-- Nurse: correct an audiogram. p_version is the version the nurse was looking at; if a
-- colleague has changed the record since, the correction is refused and can be redone.
CREATE FUNCTION app.correct_audiogram(p_audiogram int, p_version int, p_particulars jsonb, p_levels jsonb, p_reason text)
RETURNS int LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE a health.audiogram; n health.audiogram; k text;
BEGIN
  PERFORM core.require('nurse');
  IF coalesce(trim(p_reason),'') = '' THEN RAISE EXCEPTION 'A reason is required for a correction'; END IF;
  PERFORM set_config('wdc.reason', p_reason, true);
  SELECT * INTO a FROM health.audiogram WHERE audiogram_id = p_audiogram FOR UPDATE;
  IF NOT FOUND THEN RAISE EXCEPTION 'No such audiogram'; END IF;
  IF a.version <> p_version THEN
    RAISE EXCEPTION 'Someone else has changed this audiogram. Open it again before correcting it.' USING ERRCODE = 'serialization_failure';
  END IF;
  FOR k IN SELECT jsonb_object_keys(coalesce(p_particulars,'{}')) LOOP
    IF k NOT IN ('person_id','test_date','test_time','test_kind','examiner','site','audiometer','calibrated_on','hours_quiet',
                 'hpd_worn','quiet_14h','room_ok','room_levels','job_code','job_as_recorded','location','noise_survey_id','remarks') THEN
      RAISE EXCEPTION '% cannot be corrected here', k;
    END IF;
  END LOOP;
  FOR k IN SELECT jsonb_object_keys(coalesce(p_levels,'{}')) LOOP
    IF k !~ '^[LR](500|1000|2000|3000|4000|6000|8000)$' THEN RAISE EXCEPTION '% is not an ear and frequency', k; END IF;
  END LOOP;
  n := jsonb_populate_record(a, coalesce(p_particulars,'{}'));
  UPDATE health.audiogram SET person_id = n.person_id, test_date = n.test_date, test_time = n.test_time, test_kind = n.test_kind,
         examiner = n.examiner, site = n.site, audiometer = n.audiometer, calibrated_on = n.calibrated_on,
         hours_quiet = n.hours_quiet, hpd_worn = n.hpd_worn, quiet_14h = n.quiet_14h, room_ok = n.room_ok,
         room_levels = n.room_levels, job_code = n.job_code, job_as_recorded = n.job_as_recorded, location = n.location,
         noise_survey_id = n.noise_survey_id, remarks = n.remarks, hand_corrected = true, version = a.version + 1
   WHERE audiogram_id = p_audiogram;
  PERFORM core.put_levels(p_audiogram, coalesce(p_levels,'{}'));
  PERFORM set_config('wdc.reason', '', true);
  RETURN a.version + 1;
END $$;

-- Nurse: audiograms waiting for an owner, and placing one
CREATE FUNCTION app.unplaced_audiograms() RETURNS SETOF health.unplaced_audiogram
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('nurse');
  PERFORM core.log_view('Unplaced audiograms', '{}');
  RETURN QUERY SELECT * FROM health.unplaced_audiogram WHERE settled_on IS NULL ORDER BY unplaced_id;
END $$;

CREATE FUNCTION app.place_audiogram(p_unplaced int, p_person int, p_note text) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE x health.unplaced_audiogram; v_id int;
BEGIN
  PERFORM core.require('nurse');
  SELECT * INTO x FROM health.unplaced_audiogram WHERE unplaced_id = p_unplaced AND settled_on IS NULL FOR UPDATE;
  IF NOT FOUND THEN RAISE EXCEPTION 'No such audiogram is waiting'; END IF;
  v_id := core.new_audiogram(p_person, x.record->'head', x.record->'levels');
  INSERT INTO health.audiogram_source (audiogram_id, source_file, row_ref, standing, van_year, van_test_no, raw_row, received_at)
  VALUES (v_id, x.source_file, x.row_ref, 'loaded', x.van_year, x.van_test_no, x.raw_row, x.received_at);
  UPDATE health.unplaced_audiogram SET settled_on = current_date, settled_by = (core.me()).email,
         audiogram_id = v_id, settlement = p_note WHERE unplaced_id = p_unplaced;
  RETURN v_id;
END $$;

CREATE FUNCTION app.open_checks() RETURNS SETOF health.check_item
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('nurse');
  PERFORM core.log_view('Records to check', (SELECT array_agg(DISTINCT person_id) FROM health.check_item
                                              WHERE settled_on IS NULL AND person_id IS NOT NULL));
  RETURN QUERY SELECT * FROM health.check_item WHERE settled_on IS NULL ORDER BY item_id;
END $$;

CREATE FUNCTION app.settle_check(p_item int, p_settlement text) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('nurse');
  UPDATE health.check_item SET settled_on = current_date, settled_by = (core.me()).email, settlement = p_settlement
   WHERE item_id = p_item AND settled_on IS NULL;
  IF NOT FOUND THEN RAISE EXCEPTION 'No such item is open'; END IF;
END $$;

-- Nurse: respirator evaluations. There is no place to enter family history.
CREATE FUNCTION app.add_evaluation(p_evaluation_no text, p_person int, p_date date, p_type text, p_outcome text,
       p_limits text, p_clinical_note text, p_next_due date, p_evaluator text) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('nurse');
  INSERT INTO health.respirator_evaluation (evaluation_no, person_id, eval_date, eval_type, outcome, limits, next_due, evaluator)
  VALUES (p_evaluation_no, p_person, p_date, p_type, p_outcome, p_limits, p_next_due, p_evaluator);
  IF nullif(trim(p_clinical_note),'') IS NOT NULL THEN
    INSERT INTO health.respirator_clinical_note VALUES (p_evaluation_no, p_clinical_note);
  END IF;
END $$;

CREATE FUNCTION app.correct_evaluation(p_evaluation_no text, p_version int, p_date date, p_type text, p_outcome text,
       p_limits text, p_clinical_note text, p_next_due date, p_evaluator text, p_reason text) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('nurse');
  IF coalesce(trim(p_reason),'') = '' THEN RAISE EXCEPTION 'A reason is required for a correction'; END IF;
  PERFORM set_config('wdc.reason', p_reason, true);
  UPDATE health.respirator_evaluation SET eval_date = p_date, eval_type = p_type, outcome = p_outcome, limits = p_limits,
         next_due = p_next_due, evaluator = p_evaluator, version = version + 1
   WHERE evaluation_no = p_evaluation_no AND version = p_version;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'Not found, or someone else has changed it. Open it again before correcting it.' USING ERRCODE = 'serialization_failure';
  END IF;
  IF nullif(trim(p_clinical_note),'') IS NOT NULL THEN
    INSERT INTO health.respirator_clinical_note AS c VALUES (p_evaluation_no, p_clinical_note)
    ON CONFLICT (evaluation_no) DO UPDATE SET note = EXCLUDED.note WHERE c.note IS DISTINCT FROM EXCLUDED.note;
  END IF;
  PERFORM set_config('wdc.reason', '', true);
  RETURN p_version + 1;
END $$;

-- Nurse: tie a scan on file storage to its record
CREATE FUNCTION app.register_scan(p_audiogram int, p_evaluation_no text, p_path text, p_sha256 text, p_bytes bigint, p_pages int)
RETURNS int LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE v int;
BEGIN
  PERFORM core.require('nurse');
  INSERT INTO health.scan (audiogram_id, evaluation_no, file_path, sha256, bytes, pages)
  VALUES (p_audiogram, p_evaluation_no, p_path, lower(p_sha256), p_bytes, p_pages) RETURNING scan_id INTO v;
  RETURN v;
END $$;

-- Opening a scan is a view of the record and is logged like any other.
CREATE FUNCTION app.open_scan(p_scan int) RETURNS TABLE (file_path text, sha256 text)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
DECLARE v_person int;
BEGIN
  PERFORM core.require('nurse','audiologist');
  SELECT coalesce(a.person_id, v.person_id) INTO v_person FROM health.scan s
    LEFT JOIN health.audiogram a USING (audiogram_id) LEFT JOIN health.respirator_evaluation v USING (evaluation_no)
   WHERE s.scan_id = p_scan;
  IF v_person IS NULL THEN RAISE EXCEPTION 'No such scan for this account'; END IF;
  PERFORM core.log_view('Scan opened', ARRAY[v_person], 'scan ' || p_scan);
  RETURN QUERY SELECT s.file_path, s.sha256 FROM health.scan s WHERE s.scan_id = p_scan;
END $$;

-- Dr. Fox: decisions. A row is added each time; none is changed.
CREATE FUNCTION app.revise_reference(p_person int, p_ear text, p_audiogram int, p_basis text, p_reason text,
       p_decided_on date DEFAULT current_date) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE u core.app_user := core.require('audiologist'); v int;
BEGIN
  INSERT INTO health.reference_decision (person_id, ear, action, audiogram_id, basis, decided_on, decided_by, reason)
  VALUES (p_person, p_ear, 'revise', p_audiogram, p_basis, p_decided_on, u.full_name, p_reason) RETURNING decision_id INTO v;
  RETURN v;
END $$;

CREATE FUNCTION app.keep_reference(p_person int, p_ear text, p_reason text, p_decided_on date DEFAULT current_date) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE u core.app_user := core.require('audiologist'); v int;
BEGIN
  INSERT INTO health.reference_decision (person_id, ear, action, decided_on, decided_by, reason)
  VALUES (p_person, p_ear, 'keep', p_decided_on, u.full_name, p_reason) RETURNING decision_id INTO v;
  RETURN v;
END $$;

CREATE FUNCTION app.withdraw_decision(p_decision int, p_reason text, p_decided_on date DEFAULT current_date) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE u core.app_user := core.require('audiologist'); v int;
BEGIN
  INSERT INTO health.reference_decision (person_id, ear, action, withdraws_id, decided_on, decided_by, reason)
  SELECT d.person_id, d.ear, 'withdraw', d.decision_id, p_decided_on, u.full_name, p_reason
    FROM health.reference_decision d WHERE d.decision_id = p_decision AND d.action = 'revise'
  RETURNING decision_id INTO v;
  IF v IS NULL THEN RAISE EXCEPTION 'No such revision'; END IF;
  RETURN v;
END $$;

CREATE FUNCTION app.record_finding_on_cause(p_audiogram int, p_ear text, p_work_related boolean, p_reason text,
       p_found_on date DEFAULT current_date) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE u core.app_user := core.require('audiologist'); v int;
BEGIN
  INSERT INTO health.work_related_finding (person_id, ear, audiogram_id, work_related, found_on, found_by, reason)
  SELECT a.person_id, p_ear, a.audiogram_id, p_work_related, p_found_on, u.full_name, p_reason
    FROM health.audiogram a WHERE a.audiogram_id = p_audiogram RETURNING finding_id INTO v;
  IF v IS NULL THEN RAISE EXCEPTION 'No such audiogram'; END IF;
  RETURN v;
END $$;

CREATE FUNCTION app.give_protector_instruction(p_person int, p_instruction text, p_given_on date DEFAULT current_date) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE u core.app_user := core.require('nurse','audiologist'); v int;
BEGIN
  INSERT INTO health.protector_instruction (person_id, instruction, given_on, given_by)
  VALUES (p_person, p_instruction, p_given_on, u.full_name) RETURNING instruction_id INTO v;
  RETURN v;
END $$;

CREATE FUNCTION app.end_protector_instruction(p_instruction int, p_ended_on date DEFAULT current_date) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('nurse','audiologist');
  UPDATE health.protector_instruction SET ended_on = p_ended_on WHERE instruction_id = p_instruction AND ended_on IS NULL;
  IF NOT FOUND THEN RAISE EXCEPTION 'No such instruction is in force'; END IF;
END $$;

-- Director of Safety: noise surveys and OSHA 300 entries
CREATE FUNCTION app.noise_surveys(p_location text DEFAULT NULL) RETURNS SETOF health.noise_survey
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('nurse','audiologist','safety');
  RETURN QUERY SELECT * FROM health.noise_survey n WHERE p_location IS NULL OR n.location = p_location
    ORDER BY n.location, n.job_code, n.survey_date;
END $$;

CREATE FUNCTION app.add_noise_survey(p_date date, p_location text, p_job_code text, p_twa numeric, p_dosimeter text, p_remarks text)
RETURNS int LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE v int;
BEGIN
  PERFORM core.require('safety');
  INSERT INTO health.noise_survey (survey_date, location, job_code, twa_dba, dosimeter, remarks)
  VALUES (p_date, p_location, p_job_code, p_twa, p_dosimeter, p_remarks) RETURNING survey_id INTO v;
  RETURN v;
END $$;

CREATE FUNCTION app.osha300_entries(p_year int) RETURNS SETOF health.osha300_entry
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('nurse','audiologist','safety');
  PERFORM core.log_view('OSHA 300 entries', (SELECT array_agg(h.person_id) FROM health.osha300_entry h WHERE h.log_year = p_year), p_year::text);
  RETURN QUERY SELECT * FROM health.osha300_entry h WHERE h.log_year = p_year ORDER BY h.establishment, h.case_no;
END $$;

RESET ROLE;
SET LOCAL ROLE wdc_owner;
-- Owned by wdc_owner because it must find the audiogram behind the case, which the
-- Director's own rights do not reach.
CREATE FUNCTION app.add_osha300_case(p_year int, p_establishment text, p_case_no text, p_person int, p_ears text[], p_description text)
RETURNS int LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE v int; v_n int;
BEGIN
  PERFORM core.require('safety');
  INSERT INTO health.osha300_entry (log_year, establishment, case_no, person_id, employee_no, job_title, onset_date, where_occurred, description)
  SELECT DISTINCT p_year, p_establishment, p_case_no, p_person, core.current_no(p_person), j.title, a.test_date, a.location, p_description
    FROM core.compare_year(p_year, current_date) c JOIN health.audiogram a ON a.audiogram_id = c.standing_id
    LEFT JOIN health.job j USING (job_code)
   WHERE c.person_id = p_person AND c.ear = ANY (p_ears) AND c.sts
  RETURNING entry_id INTO v;
  INSERT INTO health.osha300_ear (entry_id, ear, audiogram_id)
  SELECT v, c.ear, c.standing_id FROM core.compare_year(p_year, current_date) c
   WHERE c.person_id = p_person AND c.ear = ANY (p_ears) AND c.sts;
  GET DIAGNOSTICS v_n = ROW_COUNT;
  IF v IS NULL OR v_n <> cardinality(p_ears) THEN
    RAISE EXCEPTION 'The Shift Report for % shows no shift in that ear for this employee', p_year;
  END IF;
  RETURN v;
END $$;
RESET ROLE;
SET LOCAL ROLE wdc_api;

CREATE FUNCTION app.line_out_osha300(p_entry int, p_on date, p_why text) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('safety');
  UPDATE health.osha300_entry SET lined_out_on = p_on, lined_out_why = p_why WHERE entry_id = p_entry AND lined_out_on IS NULL;
  IF NOT FOUND THEN RAISE EXCEPTION 'No such entry, or already lined out'; END IF;
END $$;

-- Human Resources: employment records
CREATE FUNCTION app.employment_record(p_person int)
RETURNS TABLE (company text, employee_no text, hired_on date, separated_on date, separation_reason text,
               location text, job text, from_date date, to_date date)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
#variable_conflict use_column
BEGIN
  PERFORM core.require('nurse','hr');
  RETURN QUERY
  SELECT e.company, e.employee_no, e.hired_on, e.separated_on, e.separation_reason, s.location, coalesce(j.title, e.department), s.from_date, s.to_date
    FROM health.employment e
    LEFT JOIN health.assignment s ON s.person_id = e.person_id AND e.company = 'WDC' AND s.from_date >= e.hired_on
         AND (e.separated_on IS NULL OR s.from_date <= e.separated_on)
    LEFT JOIN health.job j USING (job_code)
   WHERE e.person_id = p_person ORDER BY e.hired_on, s.from_date;
END $$;

CREATE FUNCTION app.add_employee(p_last text, p_first text, p_mi text, p_birth date, p_employee_no text, p_hired date,
       p_location text, p_job_code text, p_existing_person int DEFAULT NULL) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE v int := p_existing_person;
BEGIN
  PERFORM core.require('hr');
  IF v IS NULL THEN
    -- A returning employee keeps one record. HR is told, and calls again with his person_id.
    IF EXISTS (SELECT 1 FROM health.person p WHERE p.birth_date = p_birth AND lower(p.first_name) = lower(p_first)) THEN
      RAISE EXCEPTION 'Someone with this first name and birth date is already on file. If it is the same person, give his person_id.'
        USING ERRCODE = 'unique_violation';
    END IF;
    INSERT INTO health.person (last_name, first_name, middle_init, birth_date) VALUES (p_last, p_first, p_mi, p_birth) RETURNING person_id INTO v;
  END IF;
  INSERT INTO health.employment (person_id, company, employee_no, hired_on) VALUES (v, 'WDC', p_employee_no, p_hired);
  INSERT INTO health.assignment (person_id, location, job_code, from_date) VALUES (v, p_location, p_job_code, p_hired);
  RETURN v;
END $$;

CREATE FUNCTION app.transfer_employee(p_person int, p_location text, p_job_code text, p_from date) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('hr');
  UPDATE health.assignment SET to_date = p_from - 1 WHERE person_id = p_person AND to_date IS NULL;
  INSERT INTO health.assignment (person_id, location, job_code, from_date) VALUES (p_person, p_location, p_job_code, p_from);
END $$;

CREATE FUNCTION app.separate_employee(p_person int, p_last_day date, p_reason text) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('hr');
  UPDATE health.employment SET separated_on = p_last_day, separation_reason = p_reason WHERE person_id = p_person AND separated_on IS NULL;
  IF NOT FOUND THEN RAISE EXCEPTION 'This person has no open employment'; END IF;
  UPDATE health.assignment SET to_date = p_last_day WHERE person_id = p_person AND to_date IS NULL;
END $$;

-- Corrects a keying error in the person's own particulars. The former value stays in the change log.
CREATE FUNCTION app.correct_person(p_person int, p_version int, p_first text, p_mi text, p_birth date, p_reason text) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('hr');
  IF coalesce(trim(p_reason),'') = '' THEN RAISE EXCEPTION 'A reason is required for a correction'; END IF;
  PERFORM set_config('wdc.reason', p_reason, true);
  UPDATE health.person SET first_name = p_first, middle_init = p_mi, birth_date = p_birth, version = version + 1
   WHERE person_id = p_person AND version = p_version;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'Not found, or someone else has changed it. Open it again before correcting it.' USING ERRCODE = 'serialization_failure';
  END IF;
  PERFORM set_config('wdc.reason', '', true);
  RETURN p_version + 1;
END $$;

CREATE FUNCTION app.change_name(p_person int, p_new_last text, p_on date DEFAULT current_date) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
BEGIN
  PERFORM core.require('hr');
  INSERT INTO health.former_name SELECT person_id, last_name, p_on FROM health.person WHERE person_id = p_person ON CONFLICT DO NOTHING;
  UPDATE health.person SET last_name = p_new_last, version = version + 1 WHERE person_id = p_person;
END $$;

-- ---------------------------------------------------------------------
-- 5  VAN FILE LOAD
-- ---------------------------------------------------------------------
RESET ROLE;
SET LOCAL ROLE wdc_owner;

-- Finds the person a van row belongs to. The number is keyed by hand in the van, so it
-- is believed only when the name agrees.
CREATE FUNCTION van.match_person(p_no text, p_last text, p_first text, p_dob date, OUT person int, OUT doubt text)
LANGUAGE plpgsql STABLE SET search_path = health, core, public, pg_temp AS $$
DECLARE p health.person; v_n int; v_id int; v_holder text;
BEGIN
  SELECT q.* INTO p FROM health.employment e JOIN health.person q USING (person_id)
   WHERE e.company = 'WDC' AND e.employee_no = p_no;
  IF FOUND AND lower(p.first_name) = lower(p_first)
     AND (lower(p.last_name) = lower(p_last) OR EXISTS (SELECT 1 FROM health.former_name f
            WHERE f.person_id = p.person_id AND lower(f.last_name) = lower(p_last))) THEN
    person := p.person_id;
    IF p.birth_date <> p_dob THEN
      doubt := format('Number and name agree. Birth date on the van row is %s; the roster has %s.', p_dob, p.birth_date);
    ELSIF lower(p.last_name) <> lower(p_last) THEN
      doubt := format('Tested under the former name %s.', initcap(p_last));
    END IF;
    RETURN;
  END IF;
  v_holder := p.last_name || ', ' || p.first_name;
  SELECT count(*), min(q.person_id) INTO v_n, v_id FROM health.person q
   WHERE q.birth_date = p_dob AND lower(q.first_name) = lower(p_first)
     AND (lower(q.last_name) = lower(p_last) OR EXISTS (SELECT 1 FROM health.former_name f
            WHERE f.person_id = q.person_id AND lower(f.last_name) = lower(p_last)));
  IF v_n = 1 THEN
    person := v_id;
    doubt := format('Keyed under %s. Placed by name and birth date, which fit one person only (number %s).',
             coalesce('number ' || nullif(p_no,'') || coalesce(', which is ' || v_holder || '''s',''), 'no number'), core.current_no(v_id));
  ELSE
    doubt := CASE WHEN coalesce(p_no,'') = '' THEN 'No employee number, and the name and birth date fit nobody on file.'
                  ELSE 'The number, name and birth date do not fit one person on file.' END;
  END IF;
END $$;

CREATE FUNCTION van.load_file(p_file_name text,
       OUT received int, OUT added int, OUT already_held int, OUT corrected int, OUT set_aside int)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = health, core, public, pg_temp AS $$
DECLARE
  x record; v_raw text; v_head jsonb; v_lev jsonb; v_date date; v_person int; v_doubt text; v_id int;
  s health.audiogram_source; w health.unplaced_audiogram; a health.audiogram; n health.audiogram; v_ref text;
BEGIN
  received := 0; added := 0; already_held := 0; corrected := 0; set_aside := 0;
  PERFORM pg_advisory_xact_lock(hashtext('van.load_file'));
  FOR x IN SELECT r.*, row_number() OVER (ORDER BY r.line_id) + 1 AS file_row FROM van.van_row r ORDER BY r.line_id LOOP
    received := received + 1; v_ref := 'row ' || x.file_row;
    v_raw := concat_ws(',', x.testid, x.employercode, coalesce(x.empno,''), x.lastname, x.firstname, x.dob, x.testdate, x.testtime,
             x.site, x.testtype, x.hrsquiet, x.hpdworn, x.roomok, x.technician, x.audserial, x.caldate,
             x.r500, x.r1000, x.r2000, x.r3000, x.r4000, x.r6000, x.r8000,
             x.l500, x.l1000, x.l2000, x.l3000, x.l4000, x.l6000, x.l8000);
    v_date := NULL; v_head := NULL; v_lev := NULL;
    BEGIN                              -- one bad row must not stop the rest
      v_date := to_date(x.testdate, 'MM/DD/YYYY');
      -- TestID starts again each January: the key is year and number together
      s := NULL; w := NULL;
      SELECT * INTO s FROM health.audiogram_source o WHERE o.van_year = extract(year FROM v_date) AND o.van_test_no = x.testid::int
       ORDER BY o.received_at DESC, o.source_id DESC LIMIT 1;
      SELECT * INTO w FROM health.unplaced_audiogram u WHERE u.van_year = extract(year FROM v_date) AND u.van_test_no = x.testid::int;
      IF s.raw_row = v_raw OR w.raw_row = v_raw THEN
        already_held := already_held + 1; CONTINUE;
      END IF;

      v_head := jsonb_build_object('test_date', v_date, 'test_time', x.testtime,
        'test_kind', CASE WHEN x.testtype = 'R' THEN 'retest' ELSE 'annual' END,   -- B is a new number, not a new baseline
        'tested_by', 'Prairie Sound Mobile Testing', 'examiner', x.technician, 'site', x.site, 'audiometer', x.audserial,
        'calibrated_on', to_date(x.caldate,'MM/DD/YYYY'), 'hours_quiet', x.hrsquiet::int,
        'hpd_worn', x.hpdworn = 'Y', 'room_ok', x.roomok = 'Y');
      SELECT jsonb_object_agg(k, CASE v WHEN '999' THEN 'NR' WHEN '-99' THEN 'NT' ELSE v END) INTO v_lev FROM (VALUES
        ('R500',x.r500),('R1000',x.r1000),('R2000',x.r2000),('R3000',x.r3000),('R4000',x.r4000),('R6000',x.r6000),('R8000',x.r8000),
        ('L500',x.l500),('L1000',x.l1000),('L2000',x.l2000),('L3000',x.l3000),('L4000',x.l4000),('L6000',x.l6000),('L8000',x.l8000)) t(k,v);
      SELECT m.person, m.doubt INTO v_person, v_doubt
        FROM van.match_person(x.empno, x.lastname, x.firstname, to_date(x.dob,'YYYYMMDD')) m;

      IF s.source_id IS NOT NULL THEN                      -- a corrected copy of one we hold
        SELECT * INTO a FROM health.audiogram g WHERE g.audiogram_id = s.audiogram_id FOR UPDATE;
        INSERT INTO health.audiogram_source (audiogram_id, source_file, row_ref, standing, van_year, van_test_no, raw_row)
        VALUES (a.audiogram_id, p_file_name, v_ref, 'correction', s.van_year, s.van_test_no, v_raw);
        IF a.hand_corrected OR v_person IS NULL THEN
          INSERT INTO health.check_item (kind, standing, person_id, audiogram_id, source_file, row_ref, what, to_do)
          VALUES ('Corrected van row', 'Not loaded', a.person_id, a.audiogram_id, p_file_name, v_ref,
                  'Prairie Sound sent a changed row for this test. ' || CASE WHEN a.hand_corrected
                   THEN 'The record had already been corrected here by hand, so it was left alone.' ELSE v_doubt END,
                  'Compare the row with the record and correct the record if needed. Row: ' || v_raw);
          set_aside := set_aside + 1;
        ELSE
          n := jsonb_populate_record(a, v_head);
          PERFORM set_config('wdc.reason', 'Corrected file from Prairie Sound: ' || p_file_name, true);
          UPDATE health.audiogram SET person_id = v_person, test_date = n.test_date, test_time = n.test_time, test_kind = n.test_kind,
                 examiner = n.examiner, site = n.site, audiometer = n.audiometer, calibrated_on = n.calibrated_on,
                 hours_quiet = n.hours_quiet, hpd_worn = n.hpd_worn, room_ok = n.room_ok, version = a.version + 1
           WHERE audiogram_id = a.audiogram_id;
          PERFORM core.put_levels(a.audiogram_id, v_lev);
          PERFORM set_config('wdc.reason', '', true);
          corrected := corrected + 1;
        END IF;
        CONTINUE;
      END IF;

      IF v_person IS NULL THEN RAISE EXCEPTION USING MESSAGE = v_doubt, ERRCODE = 'no_data_found'; END IF;
      v_id := core.new_audiogram(v_person, v_head, v_lev);
      INSERT INTO health.audiogram_source (audiogram_id, source_file, row_ref, standing, van_year, van_test_no, raw_row)
      VALUES (v_id, p_file_name, v_ref, 'loaded', extract(year FROM v_date), x.testid::int, v_raw);
      IF v_doubt IS NOT NULL THEN
        INSERT INTO health.check_item (kind, standing, person_id, audiogram_id, source_file, row_ref, what, to_do)
        VALUES ('Van row', 'Loaded with a doubt', v_person, v_id, p_file_name, v_ref, v_doubt, 'Check against the sign-in sheet.');
      END IF;
      IF w.unplaced_id IS NOT NULL THEN
        UPDATE health.unplaced_audiogram SET settled_on = current_date, settled_by = session_user, audiogram_id = v_id,
               settlement = 'Placed from a corrected van file' WHERE unplaced_id = w.unplaced_id;
      END IF;
      added := added + 1;
    EXCEPTION WHEN OTHERS THEN
      set_aside := set_aside + 1;
      v_doubt := CASE WHEN SQLSTATE = '23505' THEN 'This employee already has a test of this kind on this date.'
                      WHEN SQLSTATE = '23514' THEN 'A figure on the row is outside what the audiometer can give, or is not a multiple of 5.'
                      ELSE SQLERRM END;
      INSERT INTO health.unplaced_audiogram AS u (source_file, row_ref, van_year, van_test_no, name_on_row, birth_on_row, test_date, record, raw_row, reason)
      VALUES (p_file_name, v_ref, extract(year FROM v_date), CASE WHEN x.testid ~ '^\d{1,6}$' AND v_date IS NOT NULL THEN x.testid::int END,
              x.lastname || ', ' || x.firstname, x.dob, v_date,
              jsonb_build_object('head', v_head, 'levels', v_lev), v_raw, v_doubt)
      ON CONFLICT (van_year, van_test_no) WHERE van_test_no IS NOT NULL
      DO UPDATE SET raw_row = EXCLUDED.raw_row, record = EXCLUDED.record, name_on_row = EXCLUDED.name_on_row,
                birth_on_row = EXCLUDED.birth_on_row, reason = EXCLUDED.reason, source_file = EXCLUDED.source_file, row_ref = EXCLUDED.row_ref
            WHERE u.settled_on IS NULL;
    END;
  END LOOP;
  DELETE FROM van.van_row;
  INSERT INTO van.file_log (file_name, received, added, already_held, corrected, set_aside)
  VALUES (p_file_name, received, added, already_held, corrected, set_aside);
END $$;
RESET ROLE;

-- ---------------------------------------------------------------------
-- 6  CONVERTED RECORDS
-- ---------------------------------------------------------------------
SET LOCAL search_path = health, core, public;

COPY health.company (company, name, joined_on) FROM stdin;
WDC	Western Divide Cooperative	\N
SVG	Soldier Valley Grain Co.	2019-09-01
OCF	Otter Creek Farmers Elevator	2021-03-01
\.

COPY health.location (location) FROM stdin;
Holstein
Schleswig
Galva
Cushing
Ricketts
Kiron
Arthur
Battle Creek
\.

COPY health.job (job_code, title, hearing_program) FROM stdin;
ELV	Elevator operator	t
FML	Feed mill operator	t
GRN	Grain handler	t
MNT	Maintenance mechanic	t
DRV	Truck driver	f
AGR	Agronomy applicator	f
OFF	Office	f
SAF	Safety	f
MGR	Location manager	f
GMG	General manager	f
\.

COPY health.person (person_id, last_name, first_name, middle_init, birth_date) FROM stdin;
1001	Andersen	Carlos	S	1975-03-20
1002	Baldwin	Todd	B	1974-04-04
1003	Baldwin	Wayne	\N	1963-02-08
1004	Bengtson	Duane	P	1971-08-27
1005	Bengtson	Linda	S	1984-12-25
1006	Bengtson	Scott	R	1987-06-27
1007	Bengtson	Tony	S	1962-12-15
1008	Bielenberg	Logan	L	1984-09-23
1009	Bockelman	Carlos	E	1980-11-05
1010	Bockelman	Ryan	A	1990-10-01
1011	Boysen	Brian	\N	1978-04-15
1012	Boysen	Glenn	T	1978-07-07
1013	Boysen	Hannah	J	1997-09-27
1014	Boysen	Tyler	T	1993-03-21
1015	Brennan	Mark	P	1973-06-09
1016	Brodersen	Austin	S	1998-05-22
1017	Brodersen	Neil	J	1960-06-07
1018	Brodersen	Russell	W	1967-03-25
1019	Bubke	Russell	G	1972-06-02
1020	Buelt	Craig	A	1983-05-20
1021	Buelt	Pamela	G	1976-11-07
1022	Buelt	Stacy	T	1961-08-08
1023	Carstens	Angela	J	1960-01-11
1024	Carstens	Larry	J	1986-06-25
1025	Carstens	Logan	T	1989-04-08
1026	Carstens	Randy	W	1984-09-23
1027	Carstens	Tony	E	1963-02-10
1028	Castillo	Austin	T	1971-08-01
1029	Castillo	Glenn	D	1982-08-28
1030	Castillo	Luis	S	1981-05-16
1031	Christiansen	Neil	L	1980-03-03
1032	Claussen	Cody	G	1968-03-20
1033	Claussen	Hannah	R	1988-01-13
1034	Claussen	Jeffrey	A	1966-09-24
1035	Conover	Craig	K	1978-09-13
1036	Conover	Heather	K	1984-04-27
1037	Conover	Miguel	A	1960-03-26
1038	Conover	Rosa	M	1974-09-13
1039	Conover	Ryan	P	1957-03-19
1040	Conover	Wade	J	1969-03-19
1041	Crawford	Ryan	E	1975-09-18
1042	Danner	Brent	H	1962-01-12
1043	Dethlefsen	Chad	R	1967-01-09
1044	Dethlefsen	Jorge	B	1991-10-04
1045	Dethlefsen	Luis	K	1969-06-22
1046	Dethlefsen	Russell	R	1959-06-06
1047	Dethlefsen	Wayne	P	1960-02-01
1048	Dose	Bruce	P	1970-09-25
1049	Dose	Cody	E	1955-11-11
1050	Dose	Dennis	P	1974-11-11
1051	Dose	Kenneth	K	1981-12-08
1052	Dose	LaVern	L	1983-05-09
1053	Dose	Marvin	\N	1968-05-20
1054	Doyle	Colton	\N	1982-04-25
1055	Doyle	Megan	H	1959-09-11
1056	Drees	Glenn	\N	1982-01-01
1057	Drees	Ronald	D	1957-08-10
1058	Drees	Russell	\N	1996-09-18
1059	Drees	Steven	C	1968-07-01
1060	Ehlers	Jorge	C	1961-12-06
1061	Ehlers	Merlin	K	1966-08-14
1062	Ehlers	Tony	B	1971-07-21
1063	Eischeid	Glenn	G	1967-01-18
1064	Eischeid	Vernon	H	1975-10-26
1065	Ekstrom	Brittany	J	1979-03-01
1066	Ekstrom	Cheryl	M	1983-02-05
1067	Ekstrom	Corey	H	1975-06-17
1068	Ekstrom	Miguel	E	1993-05-10
1069	Else	Gerald	R	2003-08-16
1070	Else	Randy	G	1961-01-16
1071	Else	Travis	D	1961-10-02
1072	Evers	Clint	K	1980-01-09
1073	Evers	Juan	W	1956-10-08
1074	Evers	Julie	L	1974-08-01
1075	Evers	Kayla	S	1969-08-28
1076	Ferris	Curtis	R	1956-08-11
1077	Ferris	Ronald	C	1959-01-03
1078	Flink	Garrett	H	1976-02-14
1079	Flink	LaVern	E	1955-12-05
1080	Foster	Nancy	A	1968-06-24
1081	Frahm	Darrell	J	1956-08-17
1082	Frahm	Dylan	H	1969-04-19
1083	Frahm	Kayla	\N	1990-01-15
1084	Frahm	Ryan	K	1988-01-18
1085	Frahm	Shane	M	1979-02-11
1086	Friedrichsen	Eric	G	1961-07-26
1087	Friedrichsen	Wade	H	1974-03-14
1088	Goettsch	Juan	P	1980-03-03
1089	Goettsch	Rosa	E	1970-03-22
1090	Gosch	Craig	C	1977-11-13
1091	Gosch	Gerald	S	1977-10-12
1092	Gosch	Kristin	\N	1955-06-03
1093	Gosch	Vernon	E	1959-12-01
1094	Gotto	Craig	D	1979-04-21
1095	Gotto	Hector	G	1974-08-13
1096	Gotto	Larry	K	1972-08-08
1097	Gotto	Stacy	L	1978-06-02
1098	Gotto	Tony	T	1983-08-05
1099	Grell	Chad	A	1961-08-27
1100	Grell	Gerald	G	1987-10-11
1101	Grell	Steven	H	1988-03-06
1102	Gronau	Chad	W	1961-12-05
1103	Haas	Blake	S	1960-10-21
1104	Haas	Lyle	C	1957-08-20
1105	Haas	Mark	P	1994-12-21
1106	Halligan	Carlos	L	1965-06-25
1107	Halligan	Tyler	C	1959-06-14
1108	Halligan	Wade	L	1971-11-03
1109	Hamann	Bruce	M	1974-05-12
1110	Hamann	Dustin	G	1992-10-30
1111	Hamann	Wade	R	1984-12-10
1112	Hansen	Nathan	T	1987-07-26
1113	Hansen	Tony	A	1981-11-09
1114	Harlow	Jason	G	1965-12-06
1115	Harlow	LaVern	G	1959-07-02
1116	Harlow	Maria	\N	1981-08-12
1117	Heiman	Brent	R	1989-03-27
1118	Heiman	Neil	E	1992-04-07
1119	Heiman	Ryan	S	1950-07-21
1120	Hernandez	Eldon	R	1983-08-07
1121	Hernandez	Miguel	H	1956-07-12
1122	Hinrichsen	Kayla	E	1967-03-01
1123	Ingwersen	Logan	\N	1978-09-28
1124	Ingwersen	Russell	T	1986-06-09
1125	Ingwersen	Shane	\N	1963-02-15
1126	Irlbeck	Ronald	B	1975-07-23
1127	Irlbeck	Shane	K	1988-09-17
1128	Jensen	Megan	L	1986-06-23
1129	Jensen	Vernon	B	1967-10-06
1130	Jepsen	Amy	P	1966-11-20
1131	Jepsen	Doug	M	1966-01-17
1132	Jochimsen	Chad	P	1948-11-02
1133	Jochimsen	Heather	\N	1982-04-02
1134	Jochimsen	Megan	G	1966-01-09
1135	Jochimsen	Todd	G	1978-07-23
1136	Kettler	Travis	G	1986-10-12
1137	Kock	Randy	L	1985-12-04
1138	Kock	Trevor	G	1979-03-27
1139	Kohorst	Brittany	P	1981-07-27
1140	Koster	Debra	D	1968-11-28
1141	Koster	Mark	A	1967-08-17
1142	Kruse	Lyle	P	1966-07-09
1143	Kruse	Scott	J	1969-10-20
1144	Kuehl	Merlin	L	1978-01-26
1145	Lahr	Denise	T	1977-07-23
1146	Lahr	Glenn	D	1970-06-23
1147	Lahr	Kevin	P	1982-05-15
1148	Langholdt	Craig	C	1976-12-05
1149	Leinen	Gary	C	1964-10-24
1150	Leinen	Jessica	H	1970-02-18
1151	Lenz	Debra	T	1979-05-12
1152	Lenz	Duane	\N	1979-05-06
1153	Lenz	Julie	A	1964-05-02
1154	Lenz	Russell	T	1985-10-28
1155	Lenz	Travis	J	1985-07-06
1156	Lenz	Wade	K	1996-03-23
1157	Lindgren	Brian	A	1965-05-09
1158	Lindgren	Wade	G	2003-01-05
1159	Lopez	Travis	\N	1956-02-12
1160	Lorenzen	Juan	M	1977-05-01
1161	Lorenzen	Pamela	D	1975-12-18
1162	Lorenzen	Sheila	C	1964-10-14
1163	Ludwig	Adam	W	1993-12-18
1164	Ludwig	Corey	H	1997-02-25
1165	Ludwig	Darrell	L	1962-03-13
1166	Mahnke	Corey	T	1967-09-07
1167	Mahnke	Garrett	\N	1953-08-14
1168	Mahnke	Shane	W	1986-07-19
1169	Meggers	Derek	E	1974-08-06
1170	Meggers	Kyle	E	1958-07-11
1171	Meggers	Leon	J	1963-02-25
1172	Meiners	Heather	D	1988-07-21
1173	Mohr	Glenn	B	1991-07-14
1174	Mohr	Leon	C	1994-08-07
1175	Mohr	Travis	S	1989-04-04
1176	Morales	Brent	T	1957-05-14
1177	Morales	Hector	D	1983-02-02
1178	Morales	Kevin	R	1971-10-21
1179	Morales	Leon	P	1960-01-11
1180	Morales	Mark	S	1993-09-07
1181	Mordhorst	Glenn	D	1964-03-08
1182	Mordhorst	Juan	H	1958-01-14
1183	Mordhorst	Ronald	M	1980-05-26
1184	Mordhorst	Trevor	P	1984-08-26
1185	Muhlbauer	Jorge	R	1997-01-13
1186	Muhlbauer	Rosa	R	1989-03-12
1187	Murphy	Dylan	B	1965-06-24
1188	Murphy	Logan	G	1960-09-05
1189	Murphy	Mark	\N	1957-05-14
1190	Naeve	Colton	M	1990-06-30
1191	Naeve	Hannah	E	1974-06-02
1192	Naeve	Jeffrey	A	1964-06-15
1193	Naeve	Todd	T	1965-12-03
1194	Neppl	Brent	C	1973-09-01
1195	Neppl	Doug	M	1981-05-17
1196	Neppl	Dustin	D	1979-12-01
1197	Neppl	LaVern	M	1954-09-14
1198	Nepple	Dustin	E	1960-06-01
1199	Neumann	Leon	S	1992-07-22
1200	Neumann	Luis	K	1977-05-16
1201	Neumann	Nathan	H	1983-08-27
1202	Neumann	Shane	P	1959-12-05
1203	Nissen	Garrett	C	1998-10-15
1204	Nissen	Kevin	J	1967-03-15
1205	Nissen	Larry	H	1967-03-22
1206	Nissen	Melissa	D	1979-09-09
1207	Nordstrom	Ryan	G	1960-09-17
1208	Nordstrom	Wade	\N	1982-03-09
1209	Ohlendorf	Amy	S	1963-02-06
1210	Ohlendorf	Kevin	M	1961-04-01
1211	Olson	Tammy	K	1966-07-10
1212	Ortiz	Alan	M	1959-01-24
1213	Ortiz	Marvin	E	2002-07-25
1214	Otting	Gerald	\N	1992-06-23
1215	Otting	Kevin	B	1979-02-04
1216	Otting	Roger	T	1985-02-12
1217	Otting	Stacy	J	1966-06-17
1218	Otto	Dennis	C	1970-03-01
1219	Otto	LaVern	C	1957-07-16
1220	Paulsen	Tina	T	1952-01-12
1221	Petersen	Dale	R	1958-11-23
1222	Petersen	Dale	T	1987-06-18
1223	Petersen	Derek	T	1984-01-27
1224	Petersen	Doug	C	1965-12-15
1225	Petersen	LaVern	J	1965-08-01
1226	Petzold	Blake	C	1976-02-11
1227	Pickett	Kristin	E	1991-02-11
1228	Pickett	Todd	D	1979-12-06
1229	Pithan	Shane	D	1984-07-08
1230	Pithan	Tony	D	1986-11-11
1231	Pudenz	Angela	K	1982-11-11
1232	Pudenz	Debra	R	1986-04-21
1233	Ransom	Angela	R	1958-04-17
1234	Ransom	Austin	G	1985-09-02
1235	Ransom	Jessica	S	1964-07-04
1236	Reimers	Cody	S	1989-01-22
1237	Reimers	Eric	J	1992-06-07
1238	Reimers	Julie	P	1987-08-02
1239	Reimers	LaVern	P	1965-06-12
1240	Reimers	Steven	A	1975-09-22
1241	Reyes	Kayla	W	1988-07-20
1242	Reyes	Neil	L	1973-11-24
1243	Reyes	Ryan	\N	1977-04-13
1244	Rickers	Eldon	M	1987-01-02
1245	Rickers	Jorge	E	1983-06-20
1246	Rickers	Larry	S	1959-03-23
1247	Riesberg	Brent	E	1978-08-08
1248	Riesberg	LaVern	G	1958-11-02
1249	Riesberg	Ronald	A	1985-04-27
1250	Roberts	Susan	G	1970-10-09
1251	Rohwer	Juan	D	1959-04-08
1252	Rohwer	Marvin	R	1957-08-31
1253	Santos	Victoria	L	1972-01-30
1254	Schau	Corey	B	1970-04-15
1255	Schau	Dennis	K	1969-12-06
1256	Schau	Jason	W	1986-06-17
1257	Schau	Wade	S	1970-07-13
1258	Schelle	Dale	G	1959-03-11
1259	Schelle	Gerald	E	1990-03-16
1260	Schmitz	Kyle	H	1969-09-03
1261	Schmitz	Ronald	E	1960-02-26
1262	Schroeder	Adam	R	1966-07-10
1263	Schroeder	Duane	W	1961-07-19
1264	Schroeder	Ronald	E	2002-01-25
1265	Segebart	Carlos	P	1989-03-28
1266	Segebart	Eldon	B	1958-07-09
1267	Sievers	Alan	W	1967-09-04
1268	Sievers	Amy	\N	1957-10-13
1269	Sievers	Dale	E	1954-04-25
1270	Sievers	Jeffrey	D	1963-05-11
1271	Sievers	Miguel	P	1962-05-07
1272	Sievers	Steven	M	1994-12-09
1273	Staley	Sheila	W	1994-12-04
1274	Stessman	Vernon	W	1965-09-05
1275	Struck	Garrett	C	1991-02-26
1276	Struck	Gary	M	1965-01-04
1277	Struck	Ronald	E	1981-11-24
1278	Struck	Tina	M	1966-03-01
1279	Suhr	Hector	C	1969-10-07
1280	Suhr	Larry	J	1966-09-05
1281	Teut	Cody	M	1959-06-27
1282	Teut	Kristin	P	1996-06-26
1283	Teut	Randy	R	1965-06-06
1284	Teut	Sheila	R	1978-05-19
1285	Teut	Todd	P	1959-04-22
1286	Thiessen	Austin	W	1980-01-27
1287	Thiessen	Glenn	H	1963-07-10
1288	Thiessen	Roger	E	1969-05-18
1289	Thiessen	Russell	G	1964-03-26
1290	Thiessen	Tina	L	1952-04-20
1291	Tiefenthaler	Alan	\N	1980-01-28
1292	Tiefenthaler	Kevin	K	1971-01-28
1293	Tigges	Corey	S	1951-02-20
1294	Tigges	Nathan	H	1962-07-26
1295	Toft	Marvin	A	1980-02-25
1296	Uhl	Eldon	\N	1951-04-13
1297	Uhl	Gerald	J	2002-09-08
1298	Uhl	Neil	H	1991-06-03
1299	Uhl	Ronald	G	1958-07-13
1300	Uhl	Russell	M	1957-04-02
1301	Umland	Garrett	E	1991-07-07
1302	Umland	Neil	B	1977-11-21
1303	Umland	Randy	H	1963-02-20
1304	Umland	Ryan	D	1965-04-03
1305	Untiedt	Austin	B	1957-12-02
1306	Untiedt	Ronald	J	1962-06-10
1307	Vega	Cody	L	1974-12-03
1308	Vega	Dustin	T	1957-03-23
1309	Vega	Dylan	K	1956-03-06
1310	Vega	Juan	K	1985-12-12
1311	Vega	Scott	R	2002-09-17
1312	Vollmar	Debra	B	1979-05-28
1313	Vollmar	Jason	W	1988-03-14
1314	Vollmar	Nathan	C	1981-08-26
1315	Vonnahme	Eric	P	1978-06-13
1316	Vonnahme	Megan	A	1958-05-17
1317	Vonnahme	Tammy	T	1992-08-22
1318	Vonnahme	Wade	A	1966-09-23
1319	Voss	Cheryl	\N	1971-02-27
1320	Voss	Lyle	\N	1986-08-05
1321	Voss	Randy	G	1994-04-07
1322	Washington	Gloria	P	1974-05-02
1323	Wenger	Austin	H	2005-06-25
1324	Wenger	Mark	B	1954-11-14
1325	Wenger	Ryan	\N	1978-01-03
1326	Wessel	Alan	B	1957-03-28
1327	Wessel	Brent	G	1971-02-26
1328	Wessel	Dustin	\N	1962-11-23
1329	Wessel	Glenn	B	1968-09-16
1330	Wessel	Kenneth	E	1969-10-13
1331	Wiederin	Dennis	H	1968-02-17
1332	Wiederin	Juan	T	1972-08-07
1333	Winter	Chad	L	1994-03-13
1334	Winter	Kevin	A	1966-02-18
1335	Winter	Larry	E	1973-06-09
1336	Winter	Megan	M	1987-05-17
1337	Wulf	Alan	T	1997-07-21
1338	Wulf	Blake	W	1988-07-11
1339	Wulf	Doug	L	1993-01-16
1340	Wulf	Larry	C	1978-10-16
1341	Yost	Curtis	W	1973-05-29
1342	Ziegmann	Nathan	P	1977-06-05
1343	Zobel	Kevin	J	1983-01-08
\.

COPY health.former_name (person_id, last_name) FROM stdin;
1206	Thiessen
\.

COPY health.employment (person_id, company, employee_no, hired_on, separated_on, separation_reason, department, source_ref) FROM stdin;
1001	SVG	26	1997-03-31	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 24
1001	WDC	10219	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 2
1002	OCF	136	2006-08-14	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 2
1002	WDC	10298	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 3
1003	SVG	28	1998-04-13	2015-10-08	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 26
1004	WDC	10373	2023-05-01	2024-07-08	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 4
1005	WDC	10177	2015-10-23	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 5
1006	WDC	10358	2022-03-29	2023-07-04	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 6
1007	WDC	10023	1984-12-10	2015-01-23	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 7
1008	WDC	10180	2016-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 8
1009	WDC	10371	2023-03-27	2024-08-02	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 9
1010	OCF	144	2009-06-29	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Office	OCF_Access_tables.xlsx tblPerson row 3
1010	WDC	10299	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 10
1011	SVG	65	2013-04-29	2017-02-06	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 66
1012	OCF	129	2000-11-08	2015-10-29	\N	Grain	OCF_Access_tables.xlsx tblPerson row 4
1013	SVG	74	2016-08-03	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 75
1013	WDC	10220	2019-09-01	2022-08-04	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 11
1014	WDC	10199	2017-08-14	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 12
1015	WDC	10129	2008-06-10	2023-10-02	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 13
1016	WDC	10388	2024-09-13	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 14
1017	WDC	10074	1998-01-12	2020-04-06	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 15
1018	SVG	43	2003-08-07	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 43
1018	WDC	10221	2019-09-01	2022-03-21	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 16
1019	WDC	10166	2014-10-06	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 17
1020	OCF	159	2018-09-21	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 5
1020	WDC	10300	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 18
1021	WDC	10064	1995-08-11	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 19
1022	SVG	10	1990-08-03	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 9
1022	WDC	10222	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 20
1023	SVG	7	1988-05-25	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 6
1023	WDC	10223	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 21
1024	WDC	10211	2019-01-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 22
1025	WDC	10390	2024-11-19	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 23
1026	WDC	10096	2003-04-14	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 24
1027	WDC	10069	1997-03-10	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 25
1028	WDC	10070	1997-06-10	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 26
1029	WDC	10127	2008-04-25	2019-05-31	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 27
1030	WDC	10179	2016-02-08	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 28
1031	WDC	10146	2012-01-16	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 29
1032	OCF	119	1996-12-25	2016-07-13	\N	Shop	OCF_Access_tables.xlsx tblPerson row 6
1033	SVG	57	2010-05-10	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 58
1033	WDC	10224	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 30
1034	WDC	10062	1995-02-06	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 31
1035	OCF	134	2004-03-22	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Grain	OCF_Access_tables.xlsx tblPerson row 7
1035	WDC	10302	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 32
1036	WDC	10148	2012-06-04	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 33
1037	WDC	10051	1991-03-01	2016-10-13	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 34
1038	WDC	10150	2012-09-17	2025-03-24	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 35
1039	OCF	106	1990-12-05	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 8
1039	WDC	10303	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 36
1040	OCF	132	2003-06-16	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Office	OCF_Access_tables.xlsx tblPerson row 9
1040	WDC	10304	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 37
1041	WDC	10105	2005-02-08	2019-03-19	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 38
1042	SVG	30	1999-06-18	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 28
1042	WDC	10225	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 39
1043	WDC	10108	2005-07-26	2024-07-15	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 40
1044	OCF	146	2010-03-26	2015-04-27	\N	Grain	OCF_Access_tables.xlsx tblPerson row 10
1045	WDC	10037	1988-06-13	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 41
1046	SVG	20	1995-05-16	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 19
1046	WDC	10226	2019-09-01	2022-06-06	Retired	\N	WDC_HR_roster_2026-02-02.csv row 42
1047	WDC	10025	1985-03-12	2024-01-01	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 43
1048	WDC	10085	2001-06-11	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 44
1049	OCF	107	1991-04-02	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Office	OCF_Access_tables.xlsx tblPerson row 11
1049	WDC	10305	2021-03-01	2021-10-27	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 45
1050	WDC	10202	2017-10-10	2024-08-26	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 46
1051	WDC	10283	2019-11-19	2024-10-11	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 47
1052	OCF	149	2011-10-10	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Agronomy	OCF_Access_tables.xlsx tblPerson row 12
1052	WDC	10306	2021-03-01	2022-09-16	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 48
1053	SVG	49	2006-02-02	2017-05-30	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 50
1054	SVG	63	2012-01-17	2016-04-06	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 64
1055	WDC	10027	1985-04-12	2025-04-21	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 49
1056	SVG	59	2011-02-03	2013-03-28	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 60
1057	OCF	114	1994-02-21	2019-11-01	\N	Office	OCF_Access_tables.xlsx tblPerson row 13
1058	SVG	69	2015-02-09	2017-07-21	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 70
1059	WDC	10091	2002-07-23	2014-11-17	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 50
1060	WDC	10140	2010-11-01	2023-06-12	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 51
1061	WDC	10061	1994-04-11	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 52
1062	OCF	122	1997-11-10	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 14
1062	WDC	10307	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 53
1063	OCF	131	2001-10-31	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Mill	OCF_Access_tables.xlsx tblPerson row 15
1063	WDC	10308	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 54
1064	WDC	10078	1999-02-26	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 55
1065	SVG	54	2008-07-21	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 55
1065	WDC	10227	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 56
1066	WDC	10386	2024-07-31	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 57
1067	WDC	10115	2007-04-16	2022-10-06	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 58
1068	WDC	10292	2020-07-29	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 59
1069	WDC	10364	2022-08-29	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 60
1070	SVG	14	1991-09-02	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 13
1070	WDC	10228	2019-09-01	2022-11-02	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 61
1071	WDC	10159	2014-04-24	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 62
1072	SVG	53	2008-07-21	2016-10-14	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 54
1072	WDC	10286	2020-03-09	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 63
1073	WDC	10081	1999-07-28	2024-07-29	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 64
1074	WDC	10185	2016-06-20	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 65
1075	OCF	117	1995-05-29	2016-01-26	\N	Agronomy	OCF_Access_tables.xlsx tblPerson row 16
1076	OCF	137	2007-03-15	2015-08-03	\N	Grain	OCF_Access_tables.xlsx tblPerson row 17
1077	OCF	123	1998-03-20	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Mill	OCF_Access_tables.xlsx tblPerson row 18
1077	WDC	10309	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 66
1078	WDC	10368	2022-11-23	2025-11-11	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 67
1079	OCF	128	2000-10-30	2019-01-11	\N	Trucking	OCF_Access_tables.xlsx tblPerson row 19
1080	WDC	10071	1997-06-16	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 68
1081	WDC	10050	1991-02-18	2017-06-12	Retired	\N	WDC_HR_roster_2026-02-02.csv row 69
1082	OCF	124	1998-06-12	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Office	OCF_Access_tables.xlsx tblPerson row 20
1082	WDC	10311	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 70
1083	SVG	31	2011-06-06	2014-12-19	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 29
1084	OCF	154	2015-03-30	2017-03-02	\N	Elevator	OCF_Access_tables.xlsx tblPerson row 21
1085	WDC	10122	2007-10-08	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 71
1086	WDC	10016	1984-02-20	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 72
1087	OCF	118	1996-04-02	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Office	OCF_Access_tables.xlsx tblPerson row 22
1087	WDC	10312	2021-03-01	2023-05-12	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 73
1088	WDC	10087	2001-12-20	2015-11-09	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 74
1089	SVG	73	2016-01-25	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 74
1089	WDC	10229	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 75
1090	OCF	150	2011-12-12	2018-06-27	\N	Trucking	OCF_Access_tables.xlsx tblPerson row 23
1091	WDC	10182	2016-03-03	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 76
1092	SVG	35	2000-06-02	2016-09-30	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 34
1093	WDC	10014	1983-08-22	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 77
1094	WDC	10294	2020-11-05	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 78
1095	SVG	16	1993-03-26	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 15
1095	WDC	10230	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 79
1096	OCF	141	2008-12-30	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Grain	OCF_Access_tables.xlsx tblPerson row 24
1096	WDC	10313	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 80
1097	SVG	68	2015-02-06	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 69
1097	WDC	10231	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 81
1098	WDC	10093	2002-08-26	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 82
1099	SVG	23	1995-12-25	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 21
1099	WDC	10233	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 83
1100	OCF	139	2008-05-05	2016-03-31	\N	Mill	OCF_Access_tables.xlsx tblPerson row 25
1101	WDC	10144	2011-08-23	2018-03-26	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 84
1101	WDC	10285	2020-02-20	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 85
1102	WDC	10039	1988-11-07	2019-07-17	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 86
1103	WDC	10021	1984-10-26	2018-04-02	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 87
1104	WDC	10132	2008-11-17	2016-05-25	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 88
1104	WDC	10380	2023-10-12	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 89
1105	WDC	10153	2013-11-04	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 90
1106	WDC	10204	2018-01-03	2018-12-20	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 91
1107	WDC	10080	1999-07-05	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 92
1108	OCF	143	2009-05-18	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Mill	OCF_Access_tables.xlsx tblPerson row 26
1108	WDC	10315	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 93
1109	OCF	147	2010-07-29	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 27
1109	WDC	10316	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 94
1110	SVG	77	2019-04-15	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 77
1110	WDC	10234	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 95
1111	WDC	10375	2023-06-23	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 96
1112	WDC	10113	2006-11-27	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 97
1113	WDC	10383	2024-03-25	2025-10-16	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 98
1114	SVG	8	1988-09-08	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 7
1114	WDC	10235	2019-09-01	2023-08-02	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 99
1115	SVG	6	1988-03-07	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 5
1115	WDC	10236	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 100
1116	SVG	45	2005-01-17	2016-11-11	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 45
1117	WDC	10215	2019-05-23	2024-12-09	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 101
1118	WDC	10362	2022-07-11	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 102
1119	WDC	10100	2003-12-12	2018-04-09	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 103
1120	WDC	10158	2014-04-14	2018-12-06	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 104
1121	WDC	10032	1986-11-27	2020-09-30	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 105
1122	WDC	10053	1991-07-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 106
1123	SVG	51	2006-05-02	2019-04-15	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 52
1124	WDC	10168	2015-02-03	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 107
1125	SVG	39	2003-01-01	2016-04-19	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 38
1126	WDC	10141	2011-03-28	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 108
1127	WDC	10152	2013-05-20	2023-08-04	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 109
1128	OCF	156	2015-09-23	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 28
1128	WDC	10317	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 110
1129	OCF	125	1999-08-05	2018-08-13	\N	Mill	OCF_Access_tables.xlsx tblPerson row 29
1130	SVG	12	1991-05-31	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 11
1130	WDC	10238	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 111
1131	SVG	33	2000-03-13	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 32
1131	WDC	10239	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 112
1132	OCF	102	1990-01-30	2016-04-08	\N	Agronomy	OCF_Access_tables.xlsx tblPerson row 30
1133	SVG	52	2006-09-20	2012-07-24	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 53
1134	SVG	25	1996-08-12	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 23
1134	WDC	10241	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 113
1135	WDC	10288	2020-04-01	2023-10-16	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 114
1136	WDC	10154	2013-11-04	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 115
1137	WDC	10369	2023-01-23	2023-08-14	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 116
1138	WDC	10076	1998-08-06	2025-03-20	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 117
1139	WDC	10343	2021-03-24	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 118
1140	SVG	18	1994-02-14	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 17
1140	WDC	10242	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 119
1141	WDC	10048	1990-07-09	2020-08-20	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 120
1142	SVG	38	2002-05-20	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 37
1142	WDC	10243	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 121
1143	WDC	10084	2000-03-27	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 122
1144	WDC	10106	2005-05-23	2016-02-08	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 123
1144	WDC	10297	2021-02-02	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 124
1145	WDC	10138	2010-02-22	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 125
1146	WDC	10135	2009-02-23	2017-02-16	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 126
1146	WDC	10367	2022-10-25	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 127
1147	WDC	10120	2007-10-01	2016-08-01	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 128
1147	WDC	10356	2022-03-04	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 129
1148	WDC	10126	2008-03-10	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 130
1149	WDC	10347	2021-07-05	2022-12-16	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 131
1150	WDC	10133	2009-01-19	2016-05-03	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 132
1150	WDC	10350	2021-08-17	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 133
1151	OCF	148	2010-11-04	2017-01-02	\N	Agronomy	OCF_Access_tables.xlsx tblPerson row 31
1152	SVG	55	2008-12-09	2012-07-09	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 56
1153	WDC	10056	1992-09-21	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 134
1154	WDC	10156	2014-02-14	2016-09-12	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 135
1155	WDC	10365	2022-10-05	2025-10-20	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 136
1156	WDC	10384	2024-04-08	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 137
1157	OCF	113	1992-12-17	2014-03-11	\N	Trucking	OCF_Access_tables.xlsx tblPerson row 32
1158	WDC	10361	2022-04-07	2023-09-06	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 138
1159	SVG	24	1996-07-05	2018-02-20	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 22
1160	WDC	10165	2014-09-24	2017-04-13	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 139
1161	WDC	10119	2007-08-06	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 140
1162	SVG	11	1990-11-19	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 10
1162	WDC	10244	2019-09-01	2024-02-07	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 141
1163	WDC	10282	2019-09-30	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 142
1164	WDC	10217	2019-08-19	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 143
1165	SVG	9	1990-05-16	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 8
1165	WDC	10245	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 144
1166	WDC	10045	1990-02-27	2024-09-05	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 145
1167	SVG	19	1995-04-05	2018-05-07	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 18
1168	SVG	42	2017-10-20	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 42
1168	WDC	10247	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 146
1169	SVG	41	2003-03-27	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 40
1169	WDC	10249	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 147
1170	WDC	10171	2015-04-13	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 148
1171	WDC	10067	1997-01-07	2014-12-24	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 149
1172	WDC	10117	2007-04-23	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 150
1173	OCF	152	2014-07-21	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Office	OCF_Access_tables.xlsx tblPerson row 33
1173	WDC	10318	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 151
1174	WDC	10359	2022-04-04	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 152
1175	WDC	10363	2022-08-10	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 153
1176	OCF	109	1991-10-16	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Office	OCF_Access_tables.xlsx tblPerson row 34
1176	WDC	10319	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 154
1177	SVG	47	2016-08-29	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 48
1177	WDC	10250	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 155
1178	WDC	10089	2002-03-25	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 156
1179	WDC	10178	2015-11-16	2024-04-08	Retired	\N	WDC_HR_roster_2026-02-02.csv row 157
1180	WDC	10357	2022-03-22	2025-09-24	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 158
1181	SVG	29	1999-02-15	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 27
1181	WDC	10251	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 159
1182	SVG	66	2013-07-16	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 67
1182	WDC	10253	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 160
1183	OCF	153	2014-10-10	2017-07-03	\N	Agronomy	OCF_Access_tables.xlsx tblPerson row 35
1184	OCF	145	2009-11-23	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 36
1184	WDC	10320	2021-03-01	2022-06-29	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 161
1185	WDC	10291	2020-06-18	2024-09-19	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 162
1186	WDC	10189	2016-08-22	2024-03-29	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 163
1187	WDC	10035	1988-05-23	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 164
1188	WDC	10049	1991-01-30	2021-03-01	Retired	\N	WDC_HR_roster_2026-02-02.csv row 165
1189	SVG	72	2015-07-27	2018-04-09	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 73
1190	SVG	67	2014-03-24	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 68
1190	WDC	10254	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 166
1191	WDC	10188	2016-08-10	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 167
1192	WDC	10059	1993-02-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 168
1193	WDC	10031	1986-03-24	2014-09-19	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 169
1194	WDC	10209	2018-11-20	2021-09-02	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 170
1195	WDC	10200	2017-08-30	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 171
1196	WDC	10124	2008-02-28	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 172
1197	WDC	10102	2004-09-06	2018-10-04	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 173
1198	WDC	10079	1999-06-23	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 174
1199	WDC	10387	2024-08-19	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 175
1200	WDC	10290	2020-05-06	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 176
1201	WDC	10161	2014-08-20	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 177
1202	OCF	101	1989-11-23	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Mill	OCF_Access_tables.xlsx tblPerson row 37
1202	WDC	10321	2021-03-01	2024-05-16	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 178
1203	WDC	10370	2023-02-06	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 179
1204	OCF	127	2000-08-10	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Mill	OCF_Access_tables.xlsx tblPerson row 38
1204	WDC	10322	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 180
1205	OCF	120	1997-09-01	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Mill	OCF_Access_tables.xlsx tblPerson row 39
1205	WDC	10323	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 181
1206	SVG	62	2011-08-01	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 63
1206	WDC	10255	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 182
1207	WDC	10082	1999-08-30	2020-01-09	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 183
1208	SVG	50	2006-04-25	2016-12-07	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 51
1209	WDC	10057	1992-11-30	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 184
1210	SVG	32	1999-11-05	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 31
1210	WDC	10256	2019-09-01	2021-11-11	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 185
1211	OCF	103	1990-02-26	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Office	OCF_Access_tables.xlsx tblPerson row 40
1211	WDC	10325	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 186
1212	OCF	135	2006-01-11	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Agronomy	OCF_Access_tables.xlsx tblPerson row 41
1212	WDC	10326	2021-03-01	2025-06-16	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 187
1213	WDC	10349	2021-07-21	2022-10-31	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 188
1214	SVG	60	2011-04-11	2013-09-27	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 61
1215	WDC	10175	2015-09-02	2023-04-19	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 189
1216	WDC	10213	2019-04-12	2025-06-09	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 190
1217	OCF	133	2003-12-29	2014-05-13	\N	Shop	OCF_Access_tables.xlsx tblPerson row 42
1218	WDC	10203	2017-11-06	2021-08-04	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 191
1219	SVG	15	1992-07-10	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 14
1219	WDC	10257	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 192
1220	OCF	110	1992-07-22	2020-09-15	\N	Mill	OCF_Access_tables.xlsx tblPerson row 43
1221	SVG	4	1987-03-16	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 3
1221	WDC	10259	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 193
1222	SVG	64	2012-09-10	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 65
1222	WDC	10260	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 194
1223	WDC	10381	2023-12-05	2024-07-29	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 195
1224	WDC	10111	2006-10-09	2016-11-23	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 196
1225	OCF	112	1992-10-26	2019-12-24	\N	Elevator	OCF_Access_tables.xlsx tblPerson row 44
1226	WDC	10287	2020-03-09	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 197
1227	OCF	157	2017-05-08	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 45
1227	WDC	10327	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 198
1228	WDC	10289	2020-04-09	2025-09-01	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 199
1229	OCF	140	2008-08-15	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Grain	OCF_Access_tables.xlsx tblPerson row 46
1229	WDC	10328	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 200
1230	WDC	10170	2015-02-13	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 201
1231	WDC	10143	2011-04-25	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 202
1232	WDC	10187	2016-08-09	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 203
1233	WDC	10060	1993-11-08	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 204
1234	WDC	10360	2022-04-06	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 205
1235	OCF	104	1990-03-16	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Trucking	OCF_Access_tables.xlsx tblPerson row 47
1235	WDC	10329	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 206
1236	WDC	10173	2015-07-06	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 207
1237	WDC	10372	2023-03-27	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 208
1238	WDC	10196	2017-06-19	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 209
1239	SVG	27	1997-11-05	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 25
1239	WDC	10261	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 210
1240	SVG	58	2010-08-03	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 59
1240	WDC	10262	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 211
1241	WDC	10392	2024-12-13	2025-10-28	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 212
1242	WDC	10054	1992-06-04	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 213
1243	SVG	56	2009-11-30	2015-05-08	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 57
1244	OCF	138	2007-08-27	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 48
1244	WDC	10331	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 214
1245	WDC	10352	2021-08-23	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 215
1246	WDC	10046	1990-06-15	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 216
1247	SVG	31	2015-05-11	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 30
1247	WDC	10263	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 217
1248	WDC	10066	1996-12-02	2025-06-23	Retired	\N	WDC_HR_roster_2026-02-02.csv row 218
1249	WDC	10345	2021-05-26	2021-12-13	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 219
1250	WDC	10137	2009-03-02	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 220
1251	WDC	10052	1991-03-11	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 221
1252	WDC	10012	1980-05-05	2020-01-31	Retired	\N	WDC_HR_roster_2026-02-02.csv row 222
1253	WDC	10205	2018-01-15	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 223
1254	SVG	17	1993-07-29	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 16
1254	WDC	10265	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 224
1255	WDC	10123	2007-12-11	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 225
1256	WDC	10155	2014-01-20	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 226
1257	OCF	142	2009-01-30	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Agronomy	OCF_Access_tables.xlsx tblPerson row 49
1257	WDC	10332	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 227
1258	WDC	10139	2010-07-05	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 228
1259	SVG	61	2011-07-14	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 62
1259	WDC	10266	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 229
1260	WDC	10073	1997-08-19	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 230
1261	WDC	10043	1990-01-08	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 231
1262	WDC	10024	1985-01-18	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 232
1263	WDC	10038	1988-10-03	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 233
1264	WDC	10377	2023-08-24	2025-08-11	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 234
1265	WDC	10212	2019-03-18	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 235
1266	WDC	10055	1992-07-07	2017-02-16	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 236
1267	WDC	10075	1998-05-04	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 237
1268	SVG	36	2001-09-26	2017-08-14	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 35
1269	OCF	130	2001-10-08	2020-07-14	\N	Mill	OCF_Access_tables.xlsx tblPerson row 50
1270	SVG	21	1995-11-06	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 20
1270	WDC	10268	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 238
1271	OCF	111	1992-09-14	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Office	OCF_Access_tables.xlsx tblPerson row 51
1271	WDC	10333	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 239
1272	WDC	10293	2020-11-02	2025-02-10	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 240
1273	WDC	10284	2020-01-08	2023-01-17	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 241
1274	OCF	105	1990-08-27	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Agronomy	OCF_Access_tables.xlsx tblPerson row 52
1274	WDC	10335	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 242
1275	OCF	151	2014-05-01	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Mill	OCF_Access_tables.xlsx tblPerson row 53
1275	WDC	10336	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 243
1276	SVG	40	2003-01-15	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 39
1276	WDC	10269	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 244
1277	WDC	10193	2017-01-11	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 245
1278	WDC	10208	2018-11-05	2019-07-05	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 246
1279	WDC	10041	1989-05-11	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 247
1280	OCF	108	1991-06-27	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Agronomy	OCF_Access_tables.xlsx tblPerson row 54
1280	WDC	10337	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 248
1281	OCF	115	1994-06-22	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Elevator	OCF_Access_tables.xlsx tblPerson row 55
1281	WDC	10338	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 249
1282	WDC	10385	2024-04-19	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 250
1283	WDC	10065	1996-09-09	2021-12-30	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 251
1284	WDC	10090	2002-07-01	2015-10-02	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 252
1285	WDC	10029	1986-01-31	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 253
1286	WDC	10194	2017-02-20	2025-11-07	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 254
1287	WDC	10116	2007-04-18	2017-05-22	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 255
1288	WDC	10163	2014-09-15	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 256
1289	SVG	44	2004-12-08	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 44
1289	WDC	10270	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 257
1290	OCF	126	1999-10-05	2017-04-17	\N	Mill	OCF_Access_tables.xlsx tblPerson row 56
1291	SVG	75	2016-11-07	2018-06-12	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 76
1292	WDC	10103	2004-11-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 258
1293	WDC	10028	1985-06-10	2018-02-26	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 259
1294	OCF	121	1997-09-05	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Grain	OCF_Access_tables.xlsx tblPerson row 57
1294	WDC	10339	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 260
1295	WDC	10192	2016-09-26	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 261
1296	SVG	47	1996-03-04	2016-04-29	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 47
1297	WDC	10348	2021-07-15	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 262
1298	WDC	10198	2017-08-02	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 263
1299	SVG	5	1988-03-04	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 4
1299	WDC	10271	2019-09-01	2021-12-23	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 264
1300	OCF	116	1995-03-20	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Grain	OCF_Access_tables.xlsx tblPerson row 58
1300	WDC	10340	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 265
1301	WDC	10176	2015-10-19	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 266
1302	SVG	71	2015-07-24	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 72
1302	WDC	10273	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 267
1303	WDC	10183	2016-05-23	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 268
1304	WDC	10019	1984-10-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 269
1305	WDC	10036	1988-06-06	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 270
1306	SVG	13	1991-07-12	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 12
1306	WDC	10274	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 271
1307	OCF	158	2017-07-24	2018-04-02	\N	Elevator	OCF_Access_tables.xlsx tblPerson row 59
1308	WDC	10034	1988-02-03	2019-01-14	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 272
1309	WDC	10018	1984-08-02	2016-09-13	Retired	\N	WDC_HR_roster_2026-02-02.csv row 273
1310	WDC	10162	2014-09-02	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 274
1311	WDC	10379	2023-10-09	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 275
1312	SVG	46	2005-09-05	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 46
1312	WDC	10275	2019-09-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 276
1313	WDC	10191	2016-09-12	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 277
1314	WDC	10097	2003-06-24	2023-05-15	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 278
1315	OCF	155	2015-04-14	2021-02-28	Joined Western Divide with the merger of 1 Mar 2021	Mill	OCF_Access_tables.xlsx tblPerson row 60
1315	WDC	10342	2021-03-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 279
1316	WDC	10042	1989-10-16	2018-04-27	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 280
1317	WDC	10214	2019-05-22	2021-06-09	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 281
1318	WDC	10040	1989-03-03	2018-11-29	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 282
1319	SVG	70	2015-03-04	2015-11-25	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 71
1320	SVG	48	2005-11-29	2018-05-25	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 49
1321	WDC	10344	2021-05-25	2022-09-26	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 283
1322	WDC	10186	2016-08-01	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 284
1323	WDC	10389	2024-11-05	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 285
1324	WDC	10104	2005-01-10	2021-04-16	Retired	\N	WDC_HR_roster_2026-02-02.csv row 286
1325	SVG	37	2002-05-16	2016-02-22	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 36
1326	WDC	10015	1984-01-02	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 287
1327	WDC	10278	2019-09-20	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 288
1328	SVG	42	2003-07-01	2014-10-16	\N	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 41
1329	SVG	34	2000-04-27	2019-08-31	Joined Western Divide with the merger of 1 Sep 2019	\N	SVG_hearing_book_2012-2019.xlsx sheet Employees row 33
1329	WDC	10276	2019-09-01	2023-08-08	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 289
1330	WDC	10130	2008-07-03	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 290
1331	WDC	10099	2003-09-15	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 291
1332	WDC	10172	2015-04-21	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 292
1333	WDC	10391	2024-12-09	2025-08-15	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 293
1334	WDC	10095	2003-03-14	2017-01-12	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 294
1335	WDC	10107	2005-07-22	2017-03-27	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 295
1336	WDC	10157	2014-03-10	2022-02-28	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 296
1337	WDC	10218	2019-08-30	2024-03-29	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 297
1338	WDC	10280	2019-09-25	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 298
1339	WDC	10160	2014-07-22	2018-03-26	Resigned	\N	WDC_HR_roster_2026-02-02.csv row 299
1339	WDC	10296	2020-12-22	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 300
1340	WDC	10206	2018-02-05	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 301
1341	WDC	10110	2006-04-03	2018-08-17	Discharged	\N	WDC_HR_roster_2026-02-02.csv row 302
1341	WDC	10353	2021-10-11	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 303
1342	WDC	10195	2017-03-10	\N	\N	\N	WDC_HR_roster_2026-02-02.csv row 304
1343	WDC	10354	2022-01-31	2025-06-30	Seasonal end	\N	WDC_HR_roster_2026-02-02.csv row 305
\.

COPY health.assignment (person_id, location, job_code, from_date, to_date, source_ref) FROM stdin;
1001	Kiron	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 174
1002	Battle Creek	ELV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 240
1004	Cushing	ELV	2023-05-01	2024-07-08	WDC_jobs_and_noise.xlsx JobHistory row 307
1005	Holstein	DRV	2015-10-23	\N	WDC_jobs_and_noise.xlsx JobHistory row 140
1006	Cushing	OFF	2022-03-29	2023-07-04	WDC_jobs_and_noise.xlsx JobHistory row 290
1007	Galva	ELV	1984-12-10	2015-01-23	WDC_jobs_and_noise.xlsx JobHistory row 10
1008	Galva	DRV	2016-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 143
1009	Galva	FML	2023-03-27	2024-08-02	WDC_jobs_and_noise.xlsx JobHistory row 305
1010	Arthur	OFF	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 241
1013	Ricketts	DRV	2019-09-01	2022-08-04	WDC_jobs_and_noise.xlsx JobHistory row 175
1014	Holstein	GRN	2017-08-14	\N	WDC_jobs_and_noise.xlsx JobHistory row 158
1015	Holstein	OFF	2008-06-10	2023-10-02	WDC_jobs_and_noise.xlsx JobHistory row 102
1016	Holstein	OFF	2024-09-13	\N	WDC_jobs_and_noise.xlsx JobHistory row 318
1017	Schleswig	AGR	1998-01-12	2020-04-06	WDC_jobs_and_noise.xlsx JobHistory row 56
1018	Ricketts	FML	2019-09-01	2022-03-21	WDC_jobs_and_noise.xlsx JobHistory row 176
1019	Cushing	ELV	2014-10-06	\N	WDC_jobs_and_noise.xlsx JobHistory row 131
1020	Battle Creek	ELV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 242
1021	Cushing	MNT	1995-08-11	2018-10-25	WDC_jobs_and_noise.xlsx JobHistory row 47
1021	Galva	MNT	2018-10-26	\N	WDC_jobs_and_noise.xlsx JobHistory row 48
1022	Ricketts	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 177
1023	Ricketts	GRN	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 178
1024	Cushing	ELV	2019-01-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 167
1025	Holstein	MNT	2024-11-19	\N	WDC_jobs_and_noise.xlsx JobHistory row 320
1026	Holstein	FML	2003-04-14	2017-01-24	WDC_jobs_and_noise.xlsx JobHistory row 73
1026	Holstein	ELV	2017-01-25	\N	WDC_jobs_and_noise.xlsx JobHistory row 74
1027	Galva	MGR	1997-03-10	\N	WDC_jobs_and_noise.xlsx JobHistory row 52
1028	Schleswig	ELV	1997-06-10	\N	WDC_jobs_and_noise.xlsx JobHistory row 53
1029	Cushing	AGR	2008-04-25	2019-05-31	WDC_jobs_and_noise.xlsx JobHistory row 101
1030	Schleswig	ELV	2016-02-08	\N	WDC_jobs_and_noise.xlsx JobHistory row 142
1031	Holstein	ELV	2012-01-16	\N	WDC_jobs_and_noise.xlsx JobHistory row 114
1033	Kiron	FML	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 179
1034	Cushing	MGR	1995-02-06	\N	WDC_jobs_and_noise.xlsx JobHistory row 46
1035	Arthur	GRN	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 243
1036	Schleswig	FML	2012-06-04	\N	WDC_jobs_and_noise.xlsx JobHistory row 115
1037	Holstein	FML	1991-03-01	2016-10-13	WDC_jobs_and_noise.xlsx JobHistory row 36
1038	Galva	OFF	2012-09-17	2025-03-24	WDC_jobs_and_noise.xlsx JobHistory row 116
1039	Battle Creek	ELV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 244
1040	Battle Creek	MGR	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 245
1041	Holstein	MNT	2005-02-08	2019-03-19	WDC_jobs_and_noise.xlsx JobHistory row 82
1042	Kiron	DRV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 180
1043	Holstein	GRN	2005-07-26	2024-07-15	WDC_jobs_and_noise.xlsx JobHistory row 85
1045	Holstein	GRN	1988-06-13	\N	WDC_jobs_and_noise.xlsx JobHistory row 22
1046	Ricketts	ELV	2019-09-01	2022-06-06	WDC_jobs_and_noise.xlsx JobHistory row 181
1047	Holstein	DRV	1985-03-12	2024-01-01	WDC_jobs_and_noise.xlsx JobHistory row 12
1048	Cushing	MNT	2001-06-11	\N	WDC_jobs_and_noise.xlsx JobHistory row 65
1049	Arthur	OFF	2021-03-01	2021-10-27	WDC_jobs_and_noise.xlsx JobHistory row 246
1050	Cushing	DRV	2017-10-10	2024-08-26	WDC_jobs_and_noise.xlsx JobHistory row 160
1051	Galva	MNT	2019-11-19	2024-10-11	WDC_jobs_and_noise.xlsx JobHistory row 225
1052	Battle Creek	AGR	2021-03-01	2022-09-16	WDC_jobs_and_noise.xlsx JobHistory row 247
1055	Schleswig	ELV	1985-04-12	2025-04-21	WDC_jobs_and_noise.xlsx JobHistory row 13
1059	Schleswig	FML	2002-07-23	2014-11-17	WDC_jobs_and_noise.xlsx JobHistory row 69
1060	Schleswig	FML	2010-11-01	2023-06-12	WDC_jobs_and_noise.xlsx JobHistory row 110
1061	Galva	MNT	1994-04-11	\N	WDC_jobs_and_noise.xlsx JobHistory row 45
1062	Arthur	ELV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 248
1063	Battle Creek	FML	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 249
1064	Holstein	GRN	1999-02-26	\N	WDC_jobs_and_noise.xlsx JobHistory row 59
1065	Kiron	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 182
1066	Cushing	FML	2024-07-31	\N	WDC_jobs_and_noise.xlsx JobHistory row 316
1067	Galva	DRV	2007-04-16	2022-10-06	WDC_jobs_and_noise.xlsx JobHistory row 90
1068	Holstein	DRV	2020-07-29	\N	WDC_jobs_and_noise.xlsx JobHistory row 235
1069	Galva	DRV	2022-08-29	\N	WDC_jobs_and_noise.xlsx JobHistory row 297
1070	Ricketts	ELV	2019-09-01	2022-11-02	WDC_jobs_and_noise.xlsx JobHistory row 183
1071	Holstein	DRV	2014-04-24	\N	WDC_jobs_and_noise.xlsx JobHistory row 124
1072	Holstein	FML	2020-03-09	\N	WDC_jobs_and_noise.xlsx JobHistory row 228
1073	Galva	OFF	1999-07-28	2024-07-29	WDC_jobs_and_noise.xlsx JobHistory row 62
1074	Holstein	MNT	2016-06-20	\N	WDC_jobs_and_noise.xlsx JobHistory row 146
1077	Battle Creek	FML	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 250
1078	Schleswig	FML	2022-11-23	2024-07-22	WDC_jobs_and_noise.xlsx JobHistory row 301
1078	Holstein	FML	2024-07-23	2025-11-11	WDC_jobs_and_noise.xlsx JobHistory row 302
1080	Schleswig	MGR	1997-06-16	\N	WDC_jobs_and_noise.xlsx JobHistory row 54
1081	Holstein	OFF	1991-02-18	2017-06-12	WDC_jobs_and_noise.xlsx JobHistory row 35
1082	Arthur	MGR	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 251
1085	Galva	FML	2007-10-08	2020-04-22	WDC_jobs_and_noise.xlsx JobHistory row 95
1085	Galva	MNT	2020-04-23	\N	WDC_jobs_and_noise.xlsx JobHistory row 96
1086	Schleswig	MNT	1984-02-20	\N	WDC_jobs_and_noise.xlsx JobHistory row 5
1087	Arthur	OFF	2021-03-01	2023-05-12	WDC_jobs_and_noise.xlsx JobHistory row 252
1088	Cushing	OFF	2001-12-20	2015-11-09	WDC_jobs_and_noise.xlsx JobHistory row 66
1089	Ricketts	FML	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 184
1091	Cushing	DRV	2016-03-03	\N	WDC_jobs_and_noise.xlsx JobHistory row 144
1093	Schleswig	MNT	1983-08-22	\N	WDC_jobs_and_noise.xlsx JobHistory row 3
1094	Cushing	OFF	2020-11-05	\N	WDC_jobs_and_noise.xlsx JobHistory row 237
1095	Kiron	GRN	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 185
1096	Arthur	GRN	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 253
1097	Kiron	AGR	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 186
1098	Schleswig	ELV	2002-08-26	2022-06-13	WDC_jobs_and_noise.xlsx JobHistory row 70
1098	Cushing	FML	2022-06-14	\N	WDC_jobs_and_noise.xlsx JobHistory row 71
1099	Kiron	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 187
1101	Holstein	FML	2011-08-23	2018-03-26	WDC_jobs_and_noise.xlsx JobHistory row 113
1101	Holstein	FML	2020-02-20	\N	WDC_jobs_and_noise.xlsx JobHistory row 227
1102	Galva	GRN	1988-11-07	2015-10-27	WDC_jobs_and_noise.xlsx JobHistory row 24
1102	Schleswig	ELV	2015-10-28	2019-07-17	WDC_jobs_and_noise.xlsx JobHistory row 25
1103	Holstein	ELV	1984-10-26	2017-04-13	WDC_jobs_and_noise.xlsx JobHistory row 8
1103	Holstein	FML	2017-04-14	2018-04-02	WDC_jobs_and_noise.xlsx JobHistory row 9
1104	Cushing	GRN	2008-11-17	2016-05-25	WDC_jobs_and_noise.xlsx JobHistory row 104
1104	Cushing	GRN	2023-10-12	\N	WDC_jobs_and_noise.xlsx JobHistory row 311
1105	Galva	DRV	2013-11-04	\N	WDC_jobs_and_noise.xlsx JobHistory row 118
1106	Holstein	ELV	2018-01-03	2018-12-20	WDC_jobs_and_noise.xlsx JobHistory row 162
1107	Galva	ELV	1999-07-05	\N	WDC_jobs_and_noise.xlsx JobHistory row 61
1108	Arthur	FML	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 254
1109	Arthur	ELV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 255
1110	Ricketts	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 188
1111	Holstein	ELV	2023-06-23	\N	WDC_jobs_and_noise.xlsx JobHistory row 308
1112	Schleswig	GRN	2006-11-27	2015-02-26	WDC_jobs_and_noise.xlsx JobHistory row 88
1112	Schleswig	MNT	2015-02-27	\N	WDC_jobs_and_noise.xlsx JobHistory row 89
1113	Holstein	OFF	2024-03-25	2025-10-16	WDC_jobs_and_noise.xlsx JobHistory row 313
1114	Kiron	MNT	2019-09-01	2023-08-02	WDC_jobs_and_noise.xlsx JobHistory row 189
1115	Kiron	FML	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 190
1117	Schleswig	FML	2019-05-23	2024-12-09	WDC_jobs_and_noise.xlsx JobHistory row 171
1118	Holstein	GRN	2022-07-11	2025-05-18	WDC_jobs_and_noise.xlsx JobHistory row 294
1118	Holstein	MNT	2025-05-19	\N	WDC_jobs_and_noise.xlsx JobHistory row 295
1119	Cushing	DRV	2003-12-12	2018-04-09	WDC_jobs_and_noise.xlsx JobHistory row 77
1120	Cushing	ELV	2014-04-14	2018-12-06	WDC_jobs_and_noise.xlsx JobHistory row 123
1121	Holstein	GRN	1986-11-27	2020-09-30	WDC_jobs_and_noise.xlsx JobHistory row 17
1122	Holstein	ELV	1991-07-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 38
1124	Galva	ELV	2015-02-03	\N	WDC_jobs_and_noise.xlsx JobHistory row 132
1126	Schleswig	GRN	2011-03-28	\N	WDC_jobs_and_noise.xlsx JobHistory row 111
1127	Galva	ELV	2013-05-20	2023-08-04	WDC_jobs_and_noise.xlsx JobHistory row 117
1128	Arthur	ELV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 256
1130	Kiron	GRN	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 191
1131	Ricketts	FML	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 192
1134	Kiron	MGR	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 193
1135	Galva	ELV	2020-04-01	2023-10-16	WDC_jobs_and_noise.xlsx JobHistory row 230
1136	Galva	FML	2013-11-04	\N	WDC_jobs_and_noise.xlsx JobHistory row 119
1137	Cushing	GRN	2023-01-23	2023-08-14	WDC_jobs_and_noise.xlsx JobHistory row 303
1138	Holstein	ELV	1998-08-06	2025-03-20	WDC_jobs_and_noise.xlsx JobHistory row 58
1139	Cushing	DRV	2021-03-24	\N	WDC_jobs_and_noise.xlsx JobHistory row 278
1140	Kiron	AGR	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 194
1141	Cushing	AGR	1990-07-09	2020-08-20	WDC_jobs_and_noise.xlsx JobHistory row 33
1142	Ricketts	MGR	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 195
1143	Schleswig	ELV	2000-03-27	\N	WDC_jobs_and_noise.xlsx JobHistory row 64
1144	Galva	GRN	2005-05-23	2016-02-08	WDC_jobs_and_noise.xlsx JobHistory row 83
1144	Galva	GRN	2021-02-02	\N	WDC_jobs_and_noise.xlsx JobHistory row 239
1145	Schleswig	FML	2010-02-22	\N	WDC_jobs_and_noise.xlsx JobHistory row 108
1146	Holstein	MNT	2009-02-23	2017-02-16	WDC_jobs_and_noise.xlsx JobHistory row 106
1146	Holstein	MNT	2022-10-25	\N	WDC_jobs_and_noise.xlsx JobHistory row 300
1147	Cushing	FML	2007-10-01	2016-08-01	WDC_jobs_and_noise.xlsx JobHistory row 94
1147	Cushing	FML	2022-03-04	\N	WDC_jobs_and_noise.xlsx JobHistory row 288
1148	Holstein	FML	2008-03-10	\N	WDC_jobs_and_noise.xlsx JobHistory row 100
1149	Cushing	AGR	2021-07-05	2022-12-16	WDC_jobs_and_noise.xlsx JobHistory row 281
1150	Cushing	ELV	2009-01-19	2016-05-03	WDC_jobs_and_noise.xlsx JobHistory row 105
1150	Cushing	ELV	2021-08-17	\N	WDC_jobs_and_noise.xlsx JobHistory row 284
1153	Cushing	GRN	1992-09-21	\N	WDC_jobs_and_noise.xlsx JobHistory row 41
1154	Galva	FML	2014-02-14	2016-09-12	WDC_jobs_and_noise.xlsx JobHistory row 121
1155	Schleswig	ELV	2022-10-05	2023-08-30	WDC_jobs_and_noise.xlsx JobHistory row 298
1155	Holstein	ELV	2023-08-31	2025-10-20	WDC_jobs_and_noise.xlsx JobHistory row 299
1156	Cushing	AGR	2024-04-08	\N	WDC_jobs_and_noise.xlsx JobHistory row 314
1158	Holstein	ELV	2022-04-07	2023-09-06	WDC_jobs_and_noise.xlsx JobHistory row 293
1160	Schleswig	FML	2014-09-24	2016-06-12	WDC_jobs_and_noise.xlsx JobHistory row 129
1160	Cushing	ELV	2016-06-13	2017-04-13	WDC_jobs_and_noise.xlsx JobHistory row 130
1161	Schleswig	FML	2007-08-06	\N	WDC_jobs_and_noise.xlsx JobHistory row 93
1162	Kiron	GRN	2019-09-01	2024-02-07	WDC_jobs_and_noise.xlsx JobHistory row 196
1163	Galva	AGR	2019-09-30	\N	WDC_jobs_and_noise.xlsx JobHistory row 224
1164	Holstein	DRV	2019-08-19	\N	WDC_jobs_and_noise.xlsx JobHistory row 172
1165	Ricketts	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 197
1166	Holstein	GRN	1990-02-27	2024-09-05	WDC_jobs_and_noise.xlsx JobHistory row 31
1168	Kiron	GRN	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 198
1169	Kiron	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 199
1170	Galva	MNT	2015-04-13	\N	WDC_jobs_and_noise.xlsx JobHistory row 134
1171	Holstein	ELV	1997-01-07	2014-12-24	WDC_jobs_and_noise.xlsx JobHistory row 51
1172	Cushing	AGR	2007-04-23	\N	WDC_jobs_and_noise.xlsx JobHistory row 92
1173	Arthur	OFF	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 257
1174	Galva	GRN	2022-04-04	\N	WDC_jobs_and_noise.xlsx JobHistory row 291
1175	Holstein	MNT	2022-08-10	\N	WDC_jobs_and_noise.xlsx JobHistory row 296
1176	Battle Creek	OFF	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 258
1177	Ricketts	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 200
1178	Schleswig	FML	2002-03-25	\N	WDC_jobs_and_noise.xlsx JobHistory row 67
1179	Schleswig	MNT	2015-11-16	2024-04-08	WDC_jobs_and_noise.xlsx JobHistory row 141
1180	Cushing	OFF	2022-03-22	2025-09-24	WDC_jobs_and_noise.xlsx JobHistory row 289
1181	Ricketts	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 201
1182	Kiron	GRN	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 202
1184	Arthur	ELV	2021-03-01	2022-06-29	WDC_jobs_and_noise.xlsx JobHistory row 259
1185	Schleswig	GRN	2020-06-18	2024-09-19	WDC_jobs_and_noise.xlsx JobHistory row 234
1186	Schleswig	DRV	2016-08-22	2024-03-29	WDC_jobs_and_noise.xlsx JobHistory row 150
1187	Cushing	ELV	1988-05-23	\N	WDC_jobs_and_noise.xlsx JobHistory row 19
1188	Cushing	FML	1991-01-30	2021-03-01	WDC_jobs_and_noise.xlsx JobHistory row 34
1190	Kiron	GRN	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 203
1191	Schleswig	ELV	2016-08-10	\N	WDC_jobs_and_noise.xlsx JobHistory row 149
1192	Holstein	MGR	1993-02-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 43
1193	Galva	FML	1986-03-24	2014-09-19	WDC_jobs_and_noise.xlsx JobHistory row 16
1194	Schleswig	DRV	2018-11-20	2021-09-02	WDC_jobs_and_noise.xlsx JobHistory row 166
1195	Cushing	ELV	2017-08-30	\N	WDC_jobs_and_noise.xlsx JobHistory row 159
1196	Holstein	GRN	2008-02-28	2023-09-24	WDC_jobs_and_noise.xlsx JobHistory row 98
1196	Schleswig	MNT	2023-09-25	\N	WDC_jobs_and_noise.xlsx JobHistory row 99
1197	Cushing	ELV	2004-09-06	2015-11-23	WDC_jobs_and_noise.xlsx JobHistory row 78
1197	Schleswig	ELV	2015-11-24	2018-10-04	WDC_jobs_and_noise.xlsx JobHistory row 79
1198	Holstein	DRV	1999-06-23	\N	WDC_jobs_and_noise.xlsx JobHistory row 60
1199	Schleswig	ELV	2024-08-19	\N	WDC_jobs_and_noise.xlsx JobHistory row 317
1200	Galva	ELV	2020-05-06	\N	WDC_jobs_and_noise.xlsx JobHistory row 233
1201	Holstein	AGR	2014-08-20	\N	WDC_jobs_and_noise.xlsx JobHistory row 126
1202	Arthur	FML	2021-03-01	2024-05-16	WDC_jobs_and_noise.xlsx JobHistory row 260
1203	Schleswig	DRV	2023-02-06	\N	WDC_jobs_and_noise.xlsx JobHistory row 304
1204	Arthur	FML	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 261
1205	Battle Creek	FML	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 262
1206	Ricketts	FML	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 204
1207	Holstein	GRN	1999-08-30	2020-01-09	WDC_jobs_and_noise.xlsx JobHistory row 63
1209	Cushing	MNT	1992-11-30	\N	WDC_jobs_and_noise.xlsx JobHistory row 42
1210	Kiron	GRN	2019-09-01	2021-11-11	WDC_jobs_and_noise.xlsx JobHistory row 205
1211	Battle Creek	OFF	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 263
1212	Arthur	AGR	2021-03-01	2025-06-16	WDC_jobs_and_noise.xlsx JobHistory row 264
1213	Schleswig	FML	2021-07-21	2022-10-31	WDC_jobs_and_noise.xlsx JobHistory row 283
1215	Galva	ELV	2015-09-02	2021-07-20	WDC_jobs_and_noise.xlsx JobHistory row 137
1215	Galva	GRN	2021-07-21	2023-04-19	WDC_jobs_and_noise.xlsx JobHistory row 138
1216	Schleswig	OFF	2019-04-12	2025-06-09	WDC_jobs_and_noise.xlsx JobHistory row 169
1218	Holstein	DRV	2017-11-06	2021-08-04	WDC_jobs_and_noise.xlsx JobHistory row 161
1219	Ricketts	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 206
1221	Kiron	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 207
1222	Kiron	GRN	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 208
1223	Cushing	GRN	2023-12-05	2024-07-29	WDC_jobs_and_noise.xlsx JobHistory row 312
1224	Cushing	FML	2006-10-09	2016-11-23	WDC_jobs_and_noise.xlsx JobHistory row 87
1226	Cushing	ELV	2020-03-09	\N	WDC_jobs_and_noise.xlsx JobHistory row 229
1227	Arthur	ELV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 265
1228	Holstein	GRN	2020-04-09	2024-05-07	WDC_jobs_and_noise.xlsx JobHistory row 231
1228	Holstein	MNT	2024-05-08	2025-09-01	WDC_jobs_and_noise.xlsx JobHistory row 232
1229	Battle Creek	GRN	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 266
1230	Cushing	FML	2015-02-13	\N	WDC_jobs_and_noise.xlsx JobHistory row 133
1231	Holstein	FML	2011-04-25	\N	WDC_jobs_and_noise.xlsx JobHistory row 112
1232	Schleswig	ELV	2016-08-09	\N	WDC_jobs_and_noise.xlsx JobHistory row 148
1233	Holstein	AGR	1993-11-08	\N	WDC_jobs_and_noise.xlsx JobHistory row 44
1234	Cushing	AGR	2022-04-06	\N	WDC_jobs_and_noise.xlsx JobHistory row 292
1235	Battle Creek	DRV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 267
1236	Cushing	ELV	2015-07-06	\N	WDC_jobs_and_noise.xlsx JobHistory row 136
1237	Schleswig	FML	2023-03-27	\N	WDC_jobs_and_noise.xlsx JobHistory row 306
1238	Holstein	ELV	2017-06-19	\N	WDC_jobs_and_noise.xlsx JobHistory row 156
1239	Kiron	FML	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 209
1240	Ricketts	DRV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 210
1241	Schleswig	ELV	2024-12-13	2025-10-28	WDC_jobs_and_noise.xlsx JobHistory row 322
1242	Holstein	FML	1992-06-04	\N	WDC_jobs_and_noise.xlsx JobHistory row 39
1244	Battle Creek	ELV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 268
1245	Schleswig	ELV	2021-08-23	\N	WDC_jobs_and_noise.xlsx JobHistory row 285
1246	Schleswig	FML	1990-06-15	\N	WDC_jobs_and_noise.xlsx JobHistory row 32
1247	Kiron	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 211
1248	Galva	GRN	1996-12-02	2025-06-23	WDC_jobs_and_noise.xlsx JobHistory row 50
1249	Schleswig	MNT	2021-05-26	2021-12-13	WDC_jobs_and_noise.xlsx JobHistory row 280
1250	Holstein	OFF	2009-03-02	\N	WDC_jobs_and_noise.xlsx JobHistory row 107
1251	Holstein	ELV	1991-03-11	\N	WDC_jobs_and_noise.xlsx JobHistory row 37
1252	Holstein	GRN	1980-05-05	2020-01-31	WDC_jobs_and_noise.xlsx JobHistory row 2
1253	Holstein	GMG	2018-01-15	\N	WDC_jobs_and_noise.xlsx JobHistory row 163
1254	Ricketts	OFF	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 212
1255	Holstein	OFF	2007-12-11	\N	WDC_jobs_and_noise.xlsx JobHistory row 97
1256	Schleswig	ELV	2014-01-20	\N	WDC_jobs_and_noise.xlsx JobHistory row 120
1257	Arthur	AGR	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 269
1258	Schleswig	DRV	2010-07-05	\N	WDC_jobs_and_noise.xlsx JobHistory row 109
1259	Ricketts	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 213
1260	Cushing	OFF	1997-08-19	\N	WDC_jobs_and_noise.xlsx JobHistory row 55
1261	Holstein	MNT	1990-01-08	\N	WDC_jobs_and_noise.xlsx JobHistory row 30
1262	Schleswig	GRN	1985-01-18	\N	WDC_jobs_and_noise.xlsx JobHistory row 11
1263	Holstein	GRN	1988-10-03	\N	WDC_jobs_and_noise.xlsx JobHistory row 23
1264	Schleswig	MNT	2023-08-24	2025-08-11	WDC_jobs_and_noise.xlsx JobHistory row 309
1265	Schleswig	ELV	2019-03-18	\N	WDC_jobs_and_noise.xlsx JobHistory row 168
1266	Cushing	AGR	1992-07-07	2017-02-16	WDC_jobs_and_noise.xlsx JobHistory row 40
1267	Galva	ELV	1998-05-04	\N	WDC_jobs_and_noise.xlsx JobHistory row 57
1270	Ricketts	MNT	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 214
1271	Arthur	OFF	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 270
1272	Schleswig	GRN	2020-11-02	2025-02-10	WDC_jobs_and_noise.xlsx JobHistory row 236
1273	Holstein	AGR	2020-01-08	2023-01-17	WDC_jobs_and_noise.xlsx JobHistory row 226
1274	Battle Creek	AGR	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 271
1275	Arthur	FML	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 272
1276	Kiron	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 215
1277	Galva	FML	2017-01-11	\N	WDC_jobs_and_noise.xlsx JobHistory row 153
1278	Galva	MNT	2018-11-05	2019-07-05	WDC_jobs_and_noise.xlsx JobHistory row 165
1279	Holstein	DRV	1989-05-11	\N	WDC_jobs_and_noise.xlsx JobHistory row 27
1280	Battle Creek	AGR	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 273
1281	Arthur	ELV	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 274
1282	Holstein	DRV	2024-04-19	\N	WDC_jobs_and_noise.xlsx JobHistory row 315
1283	Cushing	ELV	1996-09-09	2021-12-30	WDC_jobs_and_noise.xlsx JobHistory row 49
1284	Holstein	AGR	2002-07-01	2015-10-02	WDC_jobs_and_noise.xlsx JobHistory row 68
1285	Galva	ELV	1986-01-31	\N	WDC_jobs_and_noise.xlsx JobHistory row 15
1286	Schleswig	ELV	2017-02-20	2025-11-07	WDC_jobs_and_noise.xlsx JobHistory row 154
1287	Schleswig	GRN	2007-04-18	2017-05-22	WDC_jobs_and_noise.xlsx JobHistory row 91
1288	Holstein	ELV	2014-09-15	\N	WDC_jobs_and_noise.xlsx JobHistory row 128
1289	Ricketts	FML	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 216
1292	Galva	FML	2004-11-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 80
1293	Holstein	GRN	1985-06-10	2018-02-26	WDC_jobs_and_noise.xlsx JobHistory row 14
1294	Battle Creek	GRN	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 275
1295	Cushing	DRV	2016-09-26	\N	WDC_jobs_and_noise.xlsx JobHistory row 152
1297	Holstein	GRN	2021-07-15	\N	WDC_jobs_and_noise.xlsx JobHistory row 282
1298	Holstein	OFF	2017-08-02	\N	WDC_jobs_and_noise.xlsx JobHistory row 157
1299	Kiron	GRN	2019-09-01	2021-12-23	WDC_jobs_and_noise.xlsx JobHistory row 217
1300	Arthur	GRN	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 276
1301	Schleswig	ELV	2015-10-19	\N	WDC_jobs_and_noise.xlsx JobHistory row 139
1302	Kiron	FML	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 218
1303	Holstein	GRN	2016-05-23	\N	WDC_jobs_and_noise.xlsx JobHistory row 145
1304	Galva	ELV	1984-10-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 7
1305	Schleswig	FML	1988-06-06	2017-08-21	WDC_jobs_and_noise.xlsx JobHistory row 20
1305	Schleswig	GRN	2017-08-22	\N	WDC_jobs_and_noise.xlsx JobHistory row 21
1306	Ricketts	MNT	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 219
1308	Galva	ELV	1988-02-03	2019-01-14	WDC_jobs_and_noise.xlsx JobHistory row 18
1309	Galva	ELV	1984-08-02	2016-09-13	WDC_jobs_and_noise.xlsx JobHistory row 6
1310	Galva	GRN	2014-09-02	\N	WDC_jobs_and_noise.xlsx JobHistory row 127
1311	Cushing	ELV	2023-10-09	\N	WDC_jobs_and_noise.xlsx JobHistory row 310
1312	Kiron	ELV	2019-09-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 220
1313	Galva	GRN	2016-09-12	\N	WDC_jobs_and_noise.xlsx JobHistory row 151
1314	Cushing	DRV	2003-06-24	2023-05-15	WDC_jobs_and_noise.xlsx JobHistory row 75
1315	Battle Creek	FML	2021-03-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 277
1316	Holstein	FML	1989-10-16	2014-12-24	WDC_jobs_and_noise.xlsx JobHistory row 28
1316	Schleswig	FML	2014-12-25	2018-04-27	WDC_jobs_and_noise.xlsx JobHistory row 29
1317	Galva	OFF	2019-05-22	2021-06-09	WDC_jobs_and_noise.xlsx JobHistory row 170
1318	Cushing	ELV	1989-03-03	2018-11-29	WDC_jobs_and_noise.xlsx JobHistory row 26
1321	Galva	FML	2021-05-25	2022-09-26	WDC_jobs_and_noise.xlsx JobHistory row 279
1322	Holstein	SAF	2016-08-01	\N	WDC_jobs_and_noise.xlsx JobHistory row 147
1323	Schleswig	FML	2024-11-05	\N	WDC_jobs_and_noise.xlsx JobHistory row 319
1324	Cushing	ELV	2005-01-10	2021-04-16	WDC_jobs_and_noise.xlsx JobHistory row 81
1326	Galva	DRV	1984-01-02	\N	WDC_jobs_and_noise.xlsx JobHistory row 4
1327	Schleswig	OFF	2019-09-20	\N	WDC_jobs_and_noise.xlsx JobHistory row 222
1329	Ricketts	ELV	2019-09-01	2023-08-08	WDC_jobs_and_noise.xlsx JobHistory row 221
1330	Galva	GRN	2008-07-03	\N	WDC_jobs_and_noise.xlsx JobHistory row 103
1331	Holstein	ELV	2003-09-15	\N	WDC_jobs_and_noise.xlsx JobHistory row 76
1332	Cushing	FML	2015-04-21	\N	WDC_jobs_and_noise.xlsx JobHistory row 135
1333	Holstein	FML	2024-12-09	2025-08-15	WDC_jobs_and_noise.xlsx JobHistory row 321
1334	Holstein	GRN	2003-03-14	2017-01-12	WDC_jobs_and_noise.xlsx JobHistory row 72
1335	Galva	OFF	2005-07-22	2017-03-27	WDC_jobs_and_noise.xlsx JobHistory row 84
1336	Schleswig	DRV	2014-03-10	2022-02-28	WDC_jobs_and_noise.xlsx JobHistory row 122
1337	Galva	AGR	2019-08-30	2024-03-29	WDC_jobs_and_noise.xlsx JobHistory row 173
1338	Cushing	ELV	2019-09-25	\N	WDC_jobs_and_noise.xlsx JobHistory row 223
1339	Galva	ELV	2014-07-22	2018-03-26	WDC_jobs_and_noise.xlsx JobHistory row 125
1339	Galva	ELV	2020-12-22	\N	WDC_jobs_and_noise.xlsx JobHistory row 238
1340	Cushing	FML	2018-02-05	\N	WDC_jobs_and_noise.xlsx JobHistory row 164
1341	Holstein	MNT	2006-04-03	2018-08-17	WDC_jobs_and_noise.xlsx JobHistory row 86
1341	Holstein	MNT	2021-10-11	\N	WDC_jobs_and_noise.xlsx JobHistory row 286
1342	Schleswig	AGR	2017-03-10	\N	WDC_jobs_and_noise.xlsx JobHistory row 155
1343	Galva	FML	2022-01-31	2025-06-30	WDC_jobs_and_noise.xlsx JobHistory row 287
\.

COPY health.noise_survey (survey_id, survey_date, location, job_code, twa_dba, dosimeter, remarks, source_ref) FROM stdin;
1	2016-07-08	Holstein	ELV	87.3	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 2
2	2016-07-08	Holstein	FML	90.3	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 3
3	2016-07-08	Holstein	GRN	90.5	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 4
4	2016-07-08	Holstein	MNT	88.9	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 5
5	2016-07-08	Holstein	DRV	77.7	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 6
6	2016-07-08	Holstein	AGR	80.1	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 7
7	2016-07-09	Schleswig	ELV	90.4	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 8
8	2016-07-09	Schleswig	FML	92.9	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 9
9	2016-07-09	Schleswig	GRN	88.7	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 10
10	2016-07-09	Schleswig	MNT	87.5	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 11
11	2016-07-09	Schleswig	DRV	78.4	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 12
12	2016-07-09	Schleswig	AGR	79.9	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 13
13	2016-07-10	Galva	ELV	87.5	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 14
14	2016-07-10	Galva	FML	92.5	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 15
15	2016-07-10	Galva	GRN	88.1	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 16
16	2016-07-10	Galva	MNT	87.7	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 17
17	2016-07-10	Galva	DRV	77.7	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 18
18	2016-07-10	Galva	AGR	83.1	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 19
19	2016-07-11	Cushing	ELV	90.3	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 20
20	2016-07-11	Cushing	FML	90.2	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 21
21	2016-07-11	Cushing	GRN	90.2	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 22
22	2016-07-11	Cushing	MNT	86.8	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 23
23	2016-07-11	Cushing	DRV	78.2	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 24
24	2016-07-11	Cushing	AGR	82.1	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 25
25	2020-08-08	Holstein	ELV	88.3	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 26
26	2020-08-08	Holstein	FML	92.9	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 27
27	2020-08-08	Holstein	GRN	90.1	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 28
28	2020-08-08	Holstein	MNT	88.1	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 29
29	2020-08-08	Holstein	DRV	81.6	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 30
30	2020-08-08	Holstein	AGR	82.6	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 31
31	2020-08-09	Schleswig	ELV	91.2	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 32
32	2020-08-09	Schleswig	FML	92.8	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 33
33	2020-08-09	Schleswig	GRN	90.3	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 34
34	2020-08-09	Schleswig	MNT	87.1	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 35
35	2020-08-09	Schleswig	DRV	80.9	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 36
36	2020-08-09	Schleswig	AGR	82.8	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 37
37	2020-08-10	Galva	ELV	89.3	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 38
38	2020-08-10	Galva	FML	90.3	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 39
39	2020-08-10	Galva	GRN	90.5	Noise badge 4	leg auger down, repeated 8/2	WDC_jobs_and_noise.xlsx NoiseSurveys row 40
40	2020-08-10	Galva	MNT	87.2	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 41
41	2020-08-10	Galva	DRV	79.5	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 42
42	2020-08-10	Galva	AGR	80.1	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 43
43	2020-08-11	Cushing	ELV	91.0	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 44
44	2020-08-11	Cushing	FML	89.2	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 45
45	2020-08-11	Cushing	GRN	89.5	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 46
46	2020-08-11	Cushing	MNT	88.7	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 47
47	2020-08-11	Cushing	DRV	79.5	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 48
48	2020-08-11	Cushing	AGR	80.0	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 49
49	2020-08-12	Ricketts	ELV	91.0	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 50
50	2020-08-12	Ricketts	FML	91.7	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 51
51	2020-08-12	Ricketts	GRN	87.7	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 52
52	2020-08-12	Ricketts	MNT	86.4	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 53
53	2020-08-12	Ricketts	DRV	80.4	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 54
54	2020-08-12	Ricketts	AGR	82.5	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 55
55	2020-08-13	Kiron	ELV	87.2	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 56
56	2020-08-13	Kiron	FML	90.1	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 57
57	2020-08-13	Kiron	GRN	90.4	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 58
58	2020-08-13	Kiron	MNT	87.8	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 59
59	2020-08-13	Kiron	DRV	77.7	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 60
60	2020-08-13	Kiron	AGR	79.8	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 61
61	2024-07-08	Holstein	ELV	87.6	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 62
62	2024-07-08	Holstein	FML	92.6	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 63
63	2024-07-08	Holstein	GRN	86.8	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 64
64	2024-07-08	Holstein	MNT	88.4	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 65
65	2024-07-08	Holstein	DRV	79.1	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 66
66	2024-07-08	Holstein	AGR	83.2	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 67
67	2024-07-09	Schleswig	ELV	88.0	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 68
68	2024-07-09	Schleswig	FML	92.6	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 69
69	2024-07-09	Schleswig	GRN	86.7	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 70
70	2024-07-09	Schleswig	MNT	86.6	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 71
71	2024-07-09	Schleswig	DRV	80.8	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 72
72	2024-07-09	Schleswig	AGR	81.3	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 73
73	2024-07-10	Galva	ELV	90.1	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 74
74	2024-07-10	Galva	FML	90.2	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 75
75	2024-07-10	Galva	GRN	88.4	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 76
76	2024-07-10	Galva	MNT	86.1	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 77
77	2024-07-10	Galva	DRV	81.3	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 78
78	2024-07-10	Galva	AGR	82.6	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 79
79	2024-07-11	Cushing	ELV	91.0	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 80
80	2024-07-11	Cushing	FML	90.6	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 81
81	2024-07-11	Cushing	GRN	89.5	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 82
82	2024-07-11	Cushing	MNT	86.8	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 83
83	2024-07-11	Cushing	DRV	77.9	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 84
84	2024-07-11	Cushing	AGR	80.0	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 85
85	2024-07-12	Ricketts	ELV	89.4	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 86
86	2024-07-12	Ricketts	FML	89.3	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 87
87	2024-07-12	Ricketts	GRN	86.7	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 88
88	2024-07-12	Ricketts	MNT	85.4	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 89
89	2024-07-12	Ricketts	DRV	78.7	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 90
90	2024-07-12	Ricketts	AGR	80.1	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 91
91	2024-07-13	Kiron	ELV	90.7	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 92
92	2024-07-13	Kiron	FML	89.9	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 93
93	2024-07-13	Kiron	GRN	89.6	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 94
94	2024-07-13	Kiron	MNT	88.4	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 95
95	2024-07-13	Kiron	DRV	80.9	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 96
96	2024-07-13	Kiron	AGR	79.3	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 97
97	2024-07-14	Arthur	ELV	90.3	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 98
98	2024-07-14	Arthur	FML	92.5	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 99
99	2024-07-14	Arthur	GRN	89.2	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 100
100	2024-07-14	Arthur	MNT	89.6	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 101
101	2024-07-14	Arthur	DRV	77.3	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 102
102	2024-07-14	Arthur	AGR	79.7	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 103
103	2024-07-15	Battle Creek	ELV	89.8	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 104
104	2024-07-15	Battle Creek	FML	92.1	Noise badge 2	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 105
105	2024-07-15	Battle Creek	GRN	87.5	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 106
106	2024-07-15	Battle Creek	MNT	88.3	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 107
107	2024-07-15	Battle Creek	DRV	79.9	Noise badge 4	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 108
108	2024-07-15	Battle Creek	AGR	82.4	Edge 5	\N	WDC_jobs_and_noise.xlsx NoiseSurveys row 109
\.

-- Audiograms arrive one to a line, left ear then right, and are spread into levels below.
-- NR = no response at the limit of the audiometer. NT = could not be tested.
CREATE TEMP TABLE conv (audiogram_id int, person_id int, test_date date, test_time time, test_kind text, tested_by text, examiner text,
  site text, audiometer text, calibrated_on date, hours_quiet smallint, hpd_worn boolean, quiet_14h boolean, room_ok boolean,
  job_as_recorded text, remarks text, l500 text, l1000 text, l2000 text, l3000 text, l4000 text, l6000 text, l8000 text, r500 text, r1000 text, r2000 text, r3000 text, r4000 text, r6000 text, r8000 text) ON COMMIT DROP;
COPY conv (audiogram_id, person_id, test_date, test_time, test_kind, tested_by, examiner, site, audiometer, calibrated_on, hours_quiet, hpd_worn, quiet_14h, room_ok, job_as_recorded, remarks, l500, l1000, l2000, l3000, l4000, l6000, l8000, r500, r1000, r2000, r3000, r4000, r6000, r8000) FROM stdin;
1	1026	2014-04-11	06:43	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2014-01-15	14	t	\N	t	\N	\N	5	10	0	10	25	5	5	0	10	-5	5	10	20	15
2	1031	2014-04-11	06:49	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	15	0	5	15	15	5	10	5	5	0	20	15	25	25
3	1037	2014-04-11	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	10	10	10	20	30	40	40	10	5	5	20	15	40	45
4	1041	2014-04-11	06:59	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	24	f	\N	t	\N	\N	10	5	0	5	15	30	25	15	5	5	15	10	35	35
5	1043	2014-04-11	07:08	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	16	f	\N	t	\N	\N	5	5	5	15	20	35	35	10	5	5	20	15	35	35
6	1045	2014-04-11	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	0	5	20	20	40	45	5	10	5	10	20	35	40
7	1064	2014-04-11	07:20	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	5	5	15	20	15	15	10	10	5	20	15	20	15
8	1101	2014-04-11	07:25	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	0	10	-5	0	10	10	5	5	10	-5	5	5	5	5
9	1103	2014-04-11	07:28	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2014-01-15	14	t	\N	t	\N	\N	0	10	10	15	25	55	55	10	5	10	25	20	30	35
10	1121	2014-04-11	07:36	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	10	5	0	5	15	35	40	5	5	10	20	25	45	45
11	1122	2014-04-11	07:41	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2014-01-15	3	t	\N	t	\N	\N	5	5	5	15	30	20	20	10	5	5	15	25	35	35
12	1138	2014-04-11	07:50	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	15	5	0	15	10	20	25	15	0	-5	15	10	30	30
13	1146	2014-04-11	07:55	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	0	10	0	20	15	35	30	0	10	5	20	25	35	35
14	1148	2014-04-11	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	10	0	0	10	15	35	35	15	5	5	15	25	20	20
15	1166	2014-04-11	08:04	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	0	0	15	15	20	15	5	10	0	10	25	35	30
16	1171	2014-04-11	08:14	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	14	t	\N	t	\N	\N	0	5	5	15	20	20	25	5	0	5	20	15	15	15
17	1196	2014-04-11	08:17	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	14	t	\N	t	\N	\N	15	10	0	10	5	15	10	15	10	0	0	5	30	30
18	1207	2014-04-11	08:24	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	3	t	\N	t	\N	\N	15	5	10	15	20	45	40	5	10	10	25	30	45	50
19	1231	2014-04-11	08:28	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	10	0	5	25	15	25	25	0	5	0	15	15	20	25
20	1242	2014-04-11	08:35	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	10	10	0	10	15	30	25	10	10	-5	10	15	35	35
21	1251	2014-04-11	08:41	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	10	5	0	15	10	40	35	10	5	15	30	25	40	40
22	1252	2014-04-11	08:50	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	10	5	20	20	35	40	5	5	20	25	30	25	30
23	1261	2014-04-11	08:54	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2014-01-15	14	t	\N	t	\N	\N	5	10	10	25	25	45	50	5	5	0	20	15	25	25
24	1263	2014-04-11	08:58	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	0	10	15	20	25	30	25	10	0	5	30	15	40	45
25	1293	2014-04-11	09:07	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	3	t	\N	t	\N	\N	0	10	20	25	35	35	35	10	5	15	25	25	45	40
26	1316	2014-04-11	09:10	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	0	10	20	20	55	50	10	0	15	25	25	35	30
27	1331	2014-04-11	09:18	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	16	f	\N	t	\N	\N	0	10	15	20	20	20	15	15	10	5	20	20	25	20
28	1334	2014-04-11	09:24	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2014-01-15	2	t	\N	t	\N	\N	10	5	10	25	20	30	25	5	5	5	20	20	35	35
29	1341	2014-04-11	09:31	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2014-01-15	15	t	\N	t	\N	\N	5	0	10	10	15	20	20	5	10	5	20	20	40	35
30	1028	2014-04-15	06:41	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2014-01-15	1	t	\N	t	\N	\N	5	10	15	25	35	35	30	15	0	5	10	15	30	30
31	1036	2014-04-15	06:47	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2014-01-15	24	f	\N	t	\N	\N	5	0	5	20	20	30	25	5	5	5	25	15	10	5
32	1055	2014-04-15	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	10	0	0	10	15	40	35	10	5	10	25	20	30	25
33	1059	2014-04-15	06:59	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2014-01-15	24	f	\N	t	\N	\N	10	0	0	15	20	50	55	10	10	5	20	15	35	30
34	1060	2014-04-15	07:04	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	2	t	\N	t	\N	\N	5	0	5	25	20	45	45	0	5	0	25	10	25	20
35	1086	2014-04-15	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	10	0	5	15	30	45	50	0	5	0	20	15	25	30
36	1093	2014-04-15	07:17	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	0	5	40	65	75	40	35	5	10	10	25	30	60	55
37	1098	2014-04-15	07:25	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	5	5	5	5	20	15	5	0	0	10	15	10	5
38	1112	2014-04-15	07:30	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	0	10	0	5	10	5	0	10	5	0	5	15	15	10
39	1126	2014-04-15	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	5	10	5	15	20	5	10	5	0	0	10	15	25	30
40	1143	2014-04-15	07:42	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2014-01-15	14	t	\N	t	\N	\N	15	5	5	25	20	25	25	5	10	15	15	20	45	40
41	1145	2014-04-15	07:46	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	10	0	0	15	10	35	40	5	5	0	15	10	20	15
42	1161	2014-04-15	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	16	f	\N	t	\N	\N	15	5	-5	10	15	30	30	10	10	5	15	20	25	30
43	1178	2014-04-15	08:00	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	5	10	10	15	15	30	25	10	0	-5	10	10	30	25
44	1246	2014-04-15	08:06	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	0	5	10	20	30	45	40	10	10	10	30	20	35	40
45	1256	2014-04-15	08:12	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	0	-5	0	10	15	10	10	5	-5	10	10	15	10
46	1262	2014-04-15	08:17	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	5	0	5	15	25	35	35	15	5	5	15	20	40	35
47	1287	2014-04-15	08:25	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	15	t	\N	t	\N	\N	5	10	5	15	20	40	40	5	5	0	10	20	30	30
48	1305	2014-04-15	08:32	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2014-01-15	2	t	\N	t	\N	\N	0	0	5	25	20	25	25	10	10	5	15	25	30	35
49	1007	2014-04-22	06:44	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	5	10	5	15	10	35	30	10	5	0	20	15	20	15
50	1061	2014-04-22	06:48	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2014-01-15	14	t	\N	t	\N	\N	10	5	10	25	25	35	40	15	5	5	25	20	35	35
51	1085	2014-04-22	06:54	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2014-01-15	24	t	\N	t	\N	\N	10	5	5	15	20	5	0	0	10	0	5	10	35	40
52	1102	2014-04-22	07:02	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	0	0	15	20	15	35	40	5	5	10	25	20	50	45
53	1107	2014-04-22	07:04	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2014-01-15	14	t	\N	t	\N	\N	0	0	0	10	15	60	60	10	0	5	15	20	35	30
54	1127	2014-04-22	07:12	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2014-01-15	2	t	\N	t	\N	\N	5	10	0	15	10	15	10	10	10	0	5	15	20	25
55	1136	2014-04-22	07:18	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2014-01-15	2	t	\N	t	\N	\N	15	10	5	10	15	5	10	5	5	-5	5	5	10	5
56	1144	2014-04-22	07:22	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	5	0	-5	5	20	20	25	10	5	5	15	25	40	35
57	1154	2014-04-22	07:28	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	0	5	10	10	20	15	15	10	-5	10	5	15	20
58	1193	2014-04-22	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2014-01-15	16	f	\N	t	\N	\N	10	0	5	20	15	35	35	10	5	0	15	15	30	35
59	1248	2014-04-22	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	10	10	10	15	15	50	45	15	0	10	25	25	45	45
60	1267	2014-04-22	07:47	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	15	5	5	20	25	30	30	5	0	10	15	15	25	25
61	1285	2014-04-22	07:53	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	15	10	5	25	15	55	55	10	10	10	20	30	50	55
62	1292	2014-04-22	08:02	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	10	5	5	25	15	20	15	0	5	10	10	15	40	40
63	1304	2014-04-22	08:07	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	15	10	10	25	25	45	50	0	10	5	20	20	20	15
64	1308	2014-04-22	08:13	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	15	5	10	25	20	50	55	10	5	5	25	20	35	40
65	1309	2014-04-22	08:20	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2014-01-15	16	f	\N	t	\N	\N	5	10	5	20	25	50	55	0	5	10	25	20	65	65
66	1330	2014-04-22	08:22	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2014-01-15	24	t	\N	t	\N	\N	0	5	5	15	20	40	45	10	5	5	10	15	30	35
67	1021	2014-04-30	06:43	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	15	10	5	20	15	20	25	15	5	0	20	15	45	45
68	1048	2014-04-30	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	5	10	10	15	25	45	50	5	5	-5	10	5	25	25
69	1104	2014-04-30	06:54	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	10	10	20	25	45	45	5	10	10	25	15	55	55
70	1120	2014-04-30	07:01	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	10	0	15	10	25	20	5	0	5	5	5	10	5
71	1147	2014-04-30	07:05	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2014-01-15	24	t	\N	t	\N	\N	10	10	10	15	10	10	5	5	0	5	0	0	15	10
72	1150	2014-04-30	07:12	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	15	5	0	25	10	40	45	0	0	-5	5	20	30	35
73	1153	2014-04-30	07:17	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	15	10	0	20	15	45	50	15	0	10	20	20	45	40
74	1187	2014-04-30	07:26	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	15	10	10	15	15	25	20	5	5	5	15	20	50	50
75	1188	2014-04-30	07:31	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2014-01-15	16	f	\N	t	\N	\N	5	5	15	20	20	40	45	0	5	10	20	15	45	50
76	1197	2014-04-30	07:37	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	0	15	30	35	45	45	10	10	10	25	20	55	50
77	1209	2014-04-30	07:40	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	5	10	5	20	20	35	35	5	5	-5	10	15	35	35
78	1224	2014-04-30	07:50	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2014-01-15	15	f	\N	t	\N	\N	0	0	5	20	15	45	45	5	10	5	20	25	40	40
79	1283	2014-04-30	07:56	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2014-01-15	3	t	\N	t	\N	\N	15	5	10	25	20	35	40	15	5	0	10	15	40	45
80	1318	2014-04-30	08:02	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2014-01-15	14	f	\N	t	\N	\N	5	10	5	15	20	20	15	15	10	10	25	30	30	25
81	1324	2014-04-30	08:07	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2014-01-15	16	f	\N	t	\N	\N	10	0	10	20	20	35	35	5	5	15	25	25	55	60
82	1026	2015-04-10	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	5	10	0	10	25	5	10	0	5	-5	0	10	15	15
83	1031	2015-04-10	06:48	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	1	f	\N	t	\N	\N	15	0	5	15	15	5	15	5	5	0	25	15	30	30
84	1037	2015-04-10	06:54	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2015-01-16	15	t	\N	t	\N	\N	5	5	10	20	30	40	40	10	5	5	20	15	45	45
85	1041	2015-04-10	07:01	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2015-01-16	0	t	\N	t	\N	\N	5	0	0	5	15	30	20	10	10	5	15	10	40	30
86	1043	2015-04-10	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	4	f	\N	t	\N	\N	0	5	10	15	20	40	35	10	5	5	20	20	40	35
87	1045	2015-04-10	07:14	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2015-01-16	4	t	\N	t	\N	\N	5	0	10	20	25	35	40	5	5	5	15	20	30	35
88	1064	2015-04-10	07:19	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2015-01-16	2	t	\N	t	\N	\N	5	5	10	15	20	15	15	10	10	5	25	15	20	15
89	1101	2015-04-10	07:26	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	-5	15	0	0	10	10	10	5	15	-5	10	5	5	0
90	1103	2015-04-10	07:31	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	5	10	10	15	20	60	55	10	5	10	25	25	30	30
91	1122	2015-04-10	07:38	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	3	f	\N	t	\N	\N	5	5	5	20	30	20	25	10	5	5	10	25	30	35
92	1138	2015-04-10	07:44	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	4	t	\N	t	\N	\N	20	5	0	15	10	20	25	15	-5	0	15	10	30	25
93	1146	2015-04-10	07:48	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	1	f	\N	t	\N	\N	0	10	0	30	15	35	30	0	10	5	20	25	40	35
94	1148	2015-04-10	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	1	f	\N	t	\N	\N	10	5	0	10	15	35	30	15	10	5	15	25	20	20
95	1166	2015-04-10	08:01	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	0	0	0	15	10	20	15	5	10	0	10	30	40	35
96	1196	2015-04-10	08:07	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	3	t	\N	t	\N	\N	10	10	0	15	10	15	10	15	10	0	0	5	35	35
97	1207	2015-04-10	08:13	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	14	t	\N	t	\N	\N	15	10	10	15	20	45	35	10	10	10	30	30	50	55
98	1231	2015-04-10	08:19	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2015-01-16	4	t	\N	t	\N	\N	10	5	5	25	15	25	30	0	0	0	15	15	20	25
99	1242	2015-04-10	08:26	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2015-01-16	2	f	\N	t	\N	\N	10	10	0	10	20	30	25	5	15	-5	10	20	35	30
100	1251	2015-04-10	08:29	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2015-01-16	0	t	\N	t	\N	\N	10	5	0	15	15	40	40	10	10	15	30	30	45	40
101	1252	2015-04-10	08:35	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	14	t	\N	t	\N	\N	5	5	5	20	20	40	35	5	5	20	25	30	25	30
102	1261	2015-04-10	08:41	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2015-01-16	14	t	\N	t	\N	\N	5	10	10	30	30	45	45	10	5	0	25	20	25	30
103	1263	2015-04-10	08:46	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2015-01-16	1	t	\N	t	\N	\N	5	10	15	20	25	35	30	5	0	5	30	20	40	50
104	1288	2015-04-10	08:54	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2015-01-16	2	t	\N	t	\N	\N	10	0	5	20	15	45	45	15	10	10	10	15	30	35
105	1293	2015-04-10	08:58	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2015-01-16	14	f	\N	t	\N	\N	5	10	20	30	35	35	40	5	5	15	25	25	40	40
106	1331	2015-04-10	09:08	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2015-01-16	1	f	\N	t	\N	\N	0	15	15	25	25	25	15	15	15	5	20	20	25	15
107	1334	2015-04-10	09:14	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2015-01-16	3	f	\N	t	\N	\N	10	0	10	25	20	30	25	0	5	5	15	20	40	35
108	1341	2015-04-10	09:16	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2015-01-16	2	f	\N	t	\N	\N	5	0	10	10	15	25	25	10	10	5	20	20	45	40
109	1036	2015-04-15	06:44	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	1	f	\N	t	\N	\N	5	-5	5	15	20	30	25	5	5	5	25	10	15	0
110	1055	2015-04-15	06:47	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2015-01-16	3	f	\N	t	\N	\N	5	5	0	15	15	35	35	5	5	10	25	15	25	20
111	1060	2015-04-15	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	0	t	\N	t	\N	\N	0	0	5	25	25	45	45	5	5	0	25	10	20	20
112	1086	2015-04-15	06:58	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2015-01-16	4	t	\N	t	\N	\N	10	0	5	15	30	50	50	0	5	0	20	15	30	35
113	1093	2015-04-15	07:08	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2015-01-16	4	t	\N	t	\N	\N	5	0	40	65	75	40	35	5	10	10	20	30	60	55
114	1098	2015-04-15	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	1	t	\N	t	\N	\N	10	10	5	5	0	15	20	5	0	0	15	15	10	0
115	1112	2015-04-15	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	3	f	\N	t	\N	\N	0	5	0	5	10	5	0	10	5	0	5	15	15	10
116	1126	2015-04-15	07:23	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	1	t	\N	t	\N	\N	10	10	5	15	20	5	10	0	0	0	10	15	20	35
117	1143	2015-04-15	07:32	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2015-01-16	1	t	\N	t	\N	\N	15	0	5	30	20	20	25	5	5	15	20	20	50	45
118	1145	2015-04-15	07:37	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2015-01-16	2	f	\N	t	\N	\N	15	0	0	15	10	40	40	10	5	0	15	10	15	20
119	1160	2015-04-15	07:44	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	14	f	\N	t	\N	\N	0	5	5	15	20	30	30	10	0	5	15	20	25	25
120	1161	2015-04-15	07:46	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	15	0	-5	10	15	35	30	10	5	5	15	20	25	35
121	1178	2015-04-15	07:55	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	3	t	\N	t	\N	\N	5	15	10	15	10	30	30	10	0	-5	15	10	35	25
122	1246	2015-04-15	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	0	0	10	20	35	50	45	5	10	10	25	20	40	45
123	1256	2015-04-15	08:08	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2015-01-16	1	f	\N	t	\N	\N	0	0	-5	0	10	10	10	10	5	0	10	15	20	10
124	1262	2015-04-15	08:13	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	4	f	\N	t	\N	\N	5	0	5	15	20	40	35	10	5	5	20	25	40	35
125	1287	2015-04-15	08:20	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	14	t	\N	t	\N	\N	5	10	5	15	20	40	35	0	5	0	10	25	30	30
126	1305	2015-04-15	08:24	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	0	t	\N	t	\N	\N	5	0	5	25	25	20	20	10	5	5	15	30	30	30
127	1316	2015-04-15	08:29	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2015-01-16	15	t	\N	t	\N	\N	0	-5	10	25	20	55	55	10	0	15	20	25	40	35
128	1061	2015-04-23	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2015-01-16	3	t	\N	t	\N	\N	10	5	10	25	25	35	40	15	0	5	25	20	35	40
129	1085	2015-04-23	06:46	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2015-01-16	2	f	\N	t	\N	\N	5	5	5	15	25	5	0	0	10	0	5	20	35	40
130	1102	2015-04-23	06:53	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	0	-5	10	20	15	40	40	0	5	10	25	25	55	50
131	1107	2015-04-23	07:02	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2015-01-16	4	t	\N	t	\N	\N	-5	0	0	5	15	60	65	10	-5	5	10	20	30	25
132	1124	2015-04-23	07:04	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	15	5	-5	0	10	5	10	0	0	-5	5	15	15	15
133	1127	2015-04-23	07:12	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2015-01-16	4	f	\N	t	\N	\N	5	10	0	20	10	10	15	10	10	0	10	15	25	25
134	1136	2015-04-23	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2015-01-16	14	t	\N	t	\N	\N	20	10	5	10	15	10	10	10	5	-5	5	5	15	5
135	1144	2015-04-23	07:23	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2015-01-16	15	t	\N	t	\N	\N	0	0	-5	5	25	15	25	10	0	5	15	20	45	35
136	1154	2015-04-23	07:29	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2015-01-16	0	f	\N	t	\N	\N	0	5	5	10	10	25	20	20	10	-5	15	5	10	25
137	1170	2015-04-23	07:37	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2015-01-16	16	f	\N	t	\N	\N	15	5	15	25	30	40	45	5	10	0	10	25	40	35
138	1248	2015-04-23	07:41	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2015-01-16	2	t	\N	t	\N	\N	5	15	10	20	15	55	45	20	-5	10	25	30	45	50
139	1267	2015-04-23	07:50	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2015-01-16	14	t	\N	t	\N	\N	15	10	5	20	25	30	30	0	0	20	15	15	30	30
140	1285	2015-04-23	07:54	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2015-01-16	3	t	\N	t	\N	\N	15	10	5	25	20	60	60	10	10	10	25	35	55	55
141	1292	2015-04-23	08:00	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2015-01-16	4	t	\N	t	\N	\N	10	10	5	25	15	25	15	-5	0	10	10	15	35	40
142	1304	2015-04-23	08:07	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2015-01-16	0	t	\N	t	\N	\N	15	10	10	30	25	45	50	0	10	5	20	20	20	15
143	1308	2015-04-23	08:14	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2015-01-16	15	t	\N	t	\N	\N	15	10	10	25	15	55	55	5	5	5	30	20	35	45
144	1309	2015-04-23	08:16	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2015-01-16	4	t	\N	t	\N	\N	0	10	5	20	25	50	60	0	5	10	25	20	70	65
145	1310	2015-04-23	08:23	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2015-01-16	24	f	\N	t	\N	\N	15	10	5	10	20	15	15	5	10	5	10	10	15	20
146	1330	2015-04-23	08:29	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2015-01-16	4	t	\N	t	\N	\N	0	5	10	20	20	45	45	5	5	5	10	15	30	35
147	1339	2015-04-23	08:38	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2015-01-16	14	f	\N	t	\N	\N	10	10	-5	10	15	15	15	10	0	-5	10	5	15	15
148	1019	2015-05-04	06:43	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	24	f	\N	t	\N	\N	5	10	5	15	20	45	45	0	5	0	15	20	40	45
149	1021	2015-05-04	06:50	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	15	t	\N	t	\N	\N	20	10	5	20	15	15	25	20	5	0	25	15	50	45
150	1048	2015-05-04	06:54	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	14	t	\N	t	\N	\N	0	10	10	15	25	45	55	5	0	-5	10	10	30	20
151	1104	2015-05-04	06:59	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	0	10	10	20	25	45	50	10	10	10	25	15	55	60
152	1147	2015-05-04	07:07	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	0	f	\N	t	\N	\N	15	15	10	15	15	5	5	5	-5	5	-5	0	10	10
153	1150	2015-05-04	07:12	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	1	t	\N	t	\N	\N	15	5	0	25	15	45	50	0	0	-5	10	20	35	30
154	1153	2015-05-04	07:16	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2015-01-16	0	t	\N	t	\N	\N	15	5	0	20	15	50	55	15	0	10	20	15	50	45
155	1187	2015-05-04	07:23	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2015-01-16	1	t	\N	t	\N	\N	15	10	10	10	15	30	20	0	0	5	10	20	50	45
156	1188	2015-05-04	07:29	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2015-01-16	15	t	\N	t	\N	\N	5	10	15	25	20	40	45	0	0	10	20	15	50	55
157	1197	2015-05-04	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	0	t	\N	t	\N	\N	5	5	15	30	40	45	40	10	15	10	25	20	60	55
158	1209	2015-05-04	07:40	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	1	t	\N	t	\N	\N	0	10	5	20	25	40	30	5	5	-10	10	15	40	35
159	1224	2015-05-04	07:47	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2015-01-16	2	t	\N	t	\N	\N	0	0	5	20	15	45	45	10	5	5	20	25	35	35
160	1230	2015-05-04	07:56	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	16	f	\N	t	\N	\N	0	0	0	15	20	20	15	10	0	-5	5	10	30	30
161	1283	2015-05-04	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	14	t	\N	t	\N	\N	15	5	10	25	25	30	45	10	0	0	15	15	45	50
162	1318	2015-05-04	08:05	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2015-01-16	1	t	\N	t	\N	\N	5	5	5	15	20	20	10	15	10	10	25	30	30	25
163	1324	2015-05-04	08:14	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2015-01-16	3	t	\N	t	\N	\N	5	0	10	20	15	35	35	10	5	15	25	25	60	60
164	1332	2015-05-04	08:18	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2015-01-16	15	f	\N	t	\N	\N	0	5	0	15	10	25	30	15	10	0	10	20	5	5
165	1026	2016-04-07	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	5	5	0	10	30	5	15	0	0	0	5	10	20	20
166	1031	2016-04-07	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	15	0	5	15	20	5	20	5	0	-5	25	15	30	25
167	1037	2016-04-07	06:54	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	5	10	10	25	35	40	45	5	0	5	20	15	50	45
168	1041	2016-04-07	07:01	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	10	0	0	10	20	30	20	5	5	5	20	10	40	35
169	1043	2016-04-07	07:07	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2016-01-08	0	t	\N	t	\N	\N	-5	5	10	15	20	35	35	5	5	0	20	20	40	35
170	1045	2016-04-07	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	4	f	\N	t	\N	\N	5	0	10	20	25	35	45	5	5	5	20	20	30	35
171	1064	2016-04-07	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	10	5	20	15	20	15	20	10	10	5	25	15	20	20
172	1101	2016-04-07	07:26	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	0	15	0	0	15	10	15	10	15	-5	10	0	0	0
173	1103	2016-04-07	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	10	10	10	15	25	55	60	10	5	15	25	25	30	30
174	1121	2016-04-07	07:37	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2016-01-08	3	t	\N	t	\N	\N	5	5	0	5	10	35	45	5	0	10	20	25	45	50
175	1122	2016-04-07	07:42	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	1	t	\N	t	\N	\N	5	10	5	20	30	20	20	15	5	5	10	30	25	30
176	1138	2016-04-07	07:47	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	20	5	0	15	15	25	20	10	-5	0	20	10	35	30
177	1146	2016-04-07	07:56	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2016-01-08	1	f	\N	t	\N	\N	0	10	-5	30	15	40	35	0	10	5	25	30	45	35
178	1148	2016-04-07	08:02	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2016-01-08	3	t	\N	t	\N	\N	10	5	0	10	20	40	25	15	10	5	15	30	25	25
179	1166	2016-04-07	08:06	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	0	0	0	15	10	20	20	5	10	0	10	30	40	40
180	1196	2016-04-07	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	15	f	\N	t	\N	\N	15	5	0	10	10	15	15	20	10	0	5	5	35	30
181	1207	2016-04-07	08:19	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	1	t	\N	t	\N	\N	15	10	10	15	20	45	40	10	10	10	35	30	50	50
182	1231	2016-04-07	08:22	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	15	0	5	25	15	20	35	0	0	0	15	20	15	30
183	1242	2016-04-07	08:31	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	15	10	0	10	20	35	25	10	15	-5	10	20	40	35
184	1251	2016-04-07	08:36	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2016-01-08	3	t	\N	t	\N	\N	10	5	0	15	10	40	35	10	10	15	30	30	45	35
185	1252	2016-04-07	08:40	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	2	f	\N	t	\N	\N	5	5	5	20	30	35	35	0	0	20	25	35	30	30
186	1261	2016-04-07	08:46	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	5	5	10	40	45	50	40	10	5	0	20	15	30	35
187	1263	2016-04-07	08:53	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2016-01-08	2	f	\N	t	\N	\N	0	10	15	20	30	40	25	0	5	5	30	15	45	45
188	1288	2016-04-07	09:01	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	10	5	5	20	20	40	40	15	5	10	15	15	35	40
189	1293	2016-04-07	09:04	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2016-01-08	0	t	\N	t	\N	\N	5	15	20	30	35	30	40	5	0	15	25	25	35	35
190	1331	2016-04-07	09:13	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	3	t	\N	t	\N	\N	-5	15	15	20	25	20	20	20	15	10	20	20	30	20
191	1334	2016-04-07	09:20	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	10	0	10	30	25	35	25	-5	0	5	20	20	40	40
192	1341	2016-04-07	09:26	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	5	0	10	10	15	30	30	15	10	5	20	25	45	40
193	1028	2016-04-18	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	5	5	15	30	35	35	35	15	0	5	5	15	25	25
194	1030	2016-04-18	06:47	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	24	f	\N	t	\N	\N	5	5	10	15	15	40	40	5	10	-5	10	10	20	15
195	1036	2016-04-18	06:56	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	5	-10	5	10	20	25	25	0	5	5	25	5	20	5
196	1055	2016-04-18	07:01	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	0	5	-5	15	15	35	35	5	10	15	25	20	25	15
197	1060	2016-04-18	07:08	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	0	0	5	25	25	40	40	10	5	0	30	10	20	20
198	1086	2016-04-18	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	10	0	5	10	30	50	45	0	5	0	20	15	35	30
199	1093	2016-04-18	07:18	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	15	f	\N	t	\N	\N	5	5	40	65	80	40	NR	0	10	10	30	30	65	60
200	1098	2016-04-18	07:22	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	10	10	5	10	0	10	20	0	-5	-5	10	15	15	0
201	1102	2016-04-18	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	0	0	10	25	15	45	40	0	5	10	25	15	60	55
202	1112	2016-04-18	07:36	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2016-01-08	1	t	\N	t	\N	\N	0	5	0	10	10	5	5	10	0	0	5	15	15	15
203	1126	2016-04-18	07:41	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	10	15	5	15	20	10	5	0	5	0	10	15	25	40
204	1143	2016-04-18	07:49	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	15	-5	5	30	25	20	25	5	5	15	20	25	45	50
205	1145	2016-04-18	07:52	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	10	-5	0	20	10	45	35	15	10	0	15	15	20	15
206	1160	2016-04-18	08:02	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	5	5	5	15	25	30	25	10	5	5	20	20	25	25
207	1161	2016-04-18	08:05	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	1	t	\N	t	\N	\N	15	0	-5	10	15	30	35	10	5	5	15	20	20	35
208	1178	2016-04-18	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	3	f	\N	t	\N	\N	10	15	10	20	20	25	35	5	-5	-5	10	10	35	30
209	1179	2016-04-18	08:19	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	16	f	\N	t	\N	\N	10	10	5	20	20	20	15	10	10	5	15	30	20	15
210	1197	2016-04-18	08:22	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	0	t	\N	t	\N	\N	10	5	15	30	45	45	40	5	15	10	25	25	60	50
211	1246	2016-04-18	08:30	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	1	t	\N	t	\N	\N	0	0	10	20	35	55	45	5	10	10	25	20	40	45
212	1262	2016-04-18	08:36	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	5	0	5	15	25	45	40	15	0	5	20	20	45	40
213	1287	2016-04-18	08:41	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	15	f	\N	t	\N	\N	10	15	5	15	15	45	40	0	0	-5	5	25	35	30
214	1301	2016-04-18	08:48	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	1	f	\N	t	\N	\N	10	10	15	25	20	10	15	10	5	15	30	30	15	10
215	1305	2016-04-18	08:55	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	14	f	\N	t	\N	\N	5	5	5	25	20	20	15	10	5	0	15	30	35	30
216	1316	2016-04-18	08:58	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2016-01-08	0	f	\N	t	\N	\N	0	-10	10	20	20	60	60	5	0	15	20	30	40	30
217	1061	2016-04-25	06:44	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	5	5	15	25	25	35	40	20	5	5	30	20	35	45
218	1085	2016-04-25	06:47	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	2	f	\N	t	\N	\N	5	10	5	15	25	5	-5	0	10	0	5	20	40	40
219	1107	2016-04-25	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	-5	-5	0	10	15	60	70	15	-10	5	10	25	35	25
220	1124	2016-04-25	06:59	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	3	t	\N	t	\N	\N	20	5	-5	10	10	5	15	-5	5	-5	5	15	15	15
221	1127	2016-04-25	07:06	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2016-01-08	3	t	\N	t	\N	\N	5	5	0	20	5	15	15	10	15	0	10	15	25	25
222	1136	2016-04-25	07:10	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	20	5	5	10	15	10	10	5	5	-5	10	5	15	0
223	1154	2016-04-25	07:19	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	3	t	\N	t	\N	\N	0	10	5	15	10	30	20	20	10	-5	15	5	10	30
224	1170	2016-04-25	07:26	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2016-01-08	3	f	\N	t	\N	\N	15	0	15	25	25	45	50	5	10	0	15	25	40	35
225	1215	2016-04-25	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	15	f	\N	t	\N	\N	10	0	0	20	15	20	25	10	5	0	15	5	25	25
226	1248	2016-04-25	07:37	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2016-01-08	1	t	\N	t	\N	\N	5	15	10	20	15	60	40	20	-5	10	30	30	45	50
227	1267	2016-04-25	07:41	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	20	10	5	20	30	30	35	0	0	20	15	15	30	25
228	1285	2016-04-25	07:48	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	2	f	\N	t	\N	\N	20	10	5	30	20	60	60	10	5	10	20	35	60	60
229	1292	2016-04-25	07:52	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2016-01-08	3	t	\N	t	\N	\N	5	10	10	25	15	25	10	-5	-5	10	15	20	40	35
230	1304	2016-04-25	08:01	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	15	15	10	30	25	45	45	0	10	5	20	20	20	15
231	1308	2016-04-25	08:07	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	15	15	10	25	15	50	60	5	10	5	30	15	30	45
232	1309	2016-04-25	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	0	15	5	20	25	45	55	0	5	15	25	20	70	70
233	1310	2016-04-25	08:19	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	10	15	5	10	20	10	10	10	10	5	5	10	20	20
234	1330	2016-04-25	08:26	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	0	5	10	15	20	50	45	5	0	10	15	15	35	40
235	1339	2016-04-25	08:31	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2016-01-08	2	t	\N	t	\N	\N	15	10	-5	10	15	15	20	10	0	-5	10	5	15	20
236	1019	2016-05-02	06:40	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	0	5	5	15	25	40	45	5	5	0	20	20	45	40
237	1021	2016-05-02	06:46	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	0	f	\N	t	\N	\N	20	5	5	20	25	20	30	15	5	-5	25	15	45	40
238	1048	2016-05-02	06:54	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	5	15	10	15	30	45	55	5	5	-5	10	10	30	20
239	1104	2016-05-02	06:59	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	0	5	15	20	25	50	55	5	15	10	25	20	55	60
240	1120	2016-05-02	07:06	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	10	10	0	10	10	20	25	10	0	5	0	5	15	10
241	1147	2016-05-02	07:14	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	15	20	10	15	10	10	0	10	-5	5	-5	10	5	10
242	1150	2016-05-02	07:20	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2016-01-08	1	t	\N	t	\N	\N	15	5	0	25	15	50	55	-5	0	-5	10	20	40	35
243	1153	2016-05-02	07:25	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	1	f	\N	t	\N	\N	10	0	0	20	20	45	50	10	0	10	30	15	50	45
244	1187	2016-05-02	07:28	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	10	10	10	10	25	35	20	5	0	5	10	25	50	45
245	1188	2016-05-02	07:38	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	10	15	15	25	20	35	40	0	0	10	25	20	50	60
246	1209	2016-05-02	07:41	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	0	15	5	20	25	45	30	5	5	-10	10	20	40	30
247	1224	2016-05-02	07:48	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	-5	-5	5	20	20	40	45	15	0	5	30	25	40	35
248	1230	2016-05-02	07:52	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	0	5	0	15	20	25	20	5	0	-5	10	10	35	35
249	1236	2016-05-02	08:01	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2016-01-08	16	f	\N	t	\N	\N	5	10	5	15	15	20	15	15	5	5	15	15	5	5
250	1283	2016-05-02	08:05	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2016-01-08	14	t	\N	t	\N	\N	10	5	10	25	25	25	40	5	0	0	20	20	45	50
251	1318	2016-05-02	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	5	5	5	15	20	15	15	15	10	10	25	35	25	30
252	1324	2016-05-02	08:17	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2016-01-08	4	t	\N	t	\N	\N	10	-5	10	20	15	40	30	5	10	20	35	25	55	60
253	1332	2016-05-02	08:25	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2016-01-08	15	t	\N	t	\N	\N	0	10	0	20	10	20	35	20	10	0	10	20	10	5
254	1031	2017-04-10	06:44	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	15	0	5	15	20	0	20	5	-5	-5	35	15	35	30
255	1041	2017-04-10	06:49	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2017-01-09	3	f	\N	t	\N	\N	10	5	0	5	20	30	15	0	5	5	20	10	40	35
256	1064	2017-04-10	06:54	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2017-01-09	2	t	\N	t	\N	\N	10	10	20	10	15	15	25	15	10	5	30	15	20	15
257	1074	2017-04-10	06:59	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	16	f	\N	t	\N	\N	0	0	5	15	20	35	35	10	10	5	10	10	55	60
258	1101	2017-04-10	07:06	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	2	f	\N	t	\N	\N	5	15	0	0	15	15	20	10	10	-5	15	5	-5	-5
259	1103	2017-04-10	07:10	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	10	10	10	15	25	55	60	5	5	15	25	25	35	35
260	1121	2017-04-10	07:18	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	5	5	0	5	15	35	45	10	0	10	20	35	40	45
261	1122	2017-04-10	07:26	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2017-01-09	14	f	\N	t	\N	\N	5	5	5	20	35	25	15	15	5	5	10	25	25	35
262	1138	2017-04-10	07:31	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	14	f	\N	t	\N	\N	25	5	0	15	15	20	20	10	0	0	20	10	35	30
263	1148	2017-04-10	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	14	t	\N	t	\N	\N	5	5	0	10	20	45	20	15	5	5	15	30	25	20
264	1166	2017-04-10	07:41	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	5	0	0	20	20	20	20	5	5	5	10	30	40	40
265	1196	2017-04-10	07:48	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	10	0	0	15	10	15	15	20	10	0	5	10	35	30
266	1207	2017-04-10	07:56	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	4	f	\N	t	\N	\N	15	15	10	15	20	50	40	10	5	15	35	30	55	45
267	1231	2017-04-10	07:59	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	0	t	\N	t	\N	\N	10	-5	5	25	15	15	35	-5	0	0	15	20	15	30
268	1242	2017-04-10	08:05	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	15	5	0	10	20	40	25	5	10	-5	10	30	40	35
269	1251	2017-04-10	08:13	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2017-01-09	15	f	\N	t	\N	\N	10	10	0	20	15	40	40	15	10	15	30	30	40	35
270	1252	2017-04-10	08:16	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2017-01-09	0	f	\N	t	\N	\N	5	5	5	15	30	40	40	5	0	25	25	35	30	30
271	1261	2017-04-10	08:25	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	10	5	10	40	45	50	40	10	10	0	20	15	25	35
272	1263	2017-04-10	08:28	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	3	f	\N	t	\N	\N	0	5	15	20	30	40	20	5	0	15	30	15	45	40
273	1288	2017-04-10	08:34	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	2	t	\N	t	\N	\N	10	5	5	20	20	45	45	20	5	10	10	15	30	40
274	1293	2017-04-10	08:40	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	2	t	\N	t	\N	\N	5	15	20	30	35	30	35	5	0	15	30	25	40	40
275	1303	2017-04-10	08:48	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	2	t	\N	t	\N	\N	10	10	5	20	25	50	45	5	0	5	20	15	30	35
276	1331	2017-04-10	08:54	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	0	15	15	20	30	15	15	15	15	10	20	20	30	20
277	1341	2017-04-10	08:58	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2017-01-09	4	f	\N	t	\N	\N	5	0	10	10	15	30	30	10	10	5	20	25	50	35
278	1028	2017-04-17	06:40	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2017-01-09	2	t	\N	t	\N	\N	5	0	10	30	35	30	35	15	5	5	5	25	30	20
279	1030	2017-04-17	06:50	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2017-01-09	1	f	\N	t	\N	\N	5	10	10	15	15	40	35	10	15	0	10	10	15	20
280	1036	2017-04-17	06:54	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	0	-10	5	5	20	25	30	-5	0	5	20	5	20	10
281	1055	2017-04-17	07:02	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2017-01-09	14	t	\N	t	\N	\N	-5	5	-5	15	25	40	35	5	10	15	25	20	30	20
282	1060	2017-04-17	07:07	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	-5	5	5	25	20	45	35	10	5	0	25	10	25	20
283	1086	2017-04-17	07:13	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2017-01-09	4	t	\N	t	\N	\N	10	0	5	10	35	55	45	0	0	0	25	15	30	30
284	1093	2017-04-17	07:18	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2017-01-09	15	f	\N	t	\N	\N	0	5	40	65	80	45	NR	-5	5	10	30	30	65	60
285	1098	2017-04-17	07:23	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2017-01-09	1	f	\N	t	\N	\N	10	10	5	10	0	10	20	-5	0	-5	10	20	10	0
286	1102	2017-04-17	07:28	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	0	0	10	25	15	45	40	0	0	15	25	15	60	55
287	1112	2017-04-17	07:35	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	0	5	5	10	10	5	5	15	-5	0	10	15	20	20
288	1143	2017-04-17	07:40	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2017-01-09	1	f	\N	t	\N	\N	15	-5	5	40	35	20	30	5	5	30	30	25	45	50
289	1145	2017-04-17	07:47	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2017-01-09	1	f	\N	t	\N	\N	5	-5	0	20	10	50	35	10	5	0	15	15	25	20
290	1161	2017-04-17	07:55	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2017-01-09	4	t	\N	t	\N	\N	15	0	-5	10	10	30	40	10	5	5	15	25	20	40
291	1178	2017-04-17	08:01	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2017-01-09	15	f	\N	t	\N	\N	5	15	0	20	20	30	35	5	0	-5	10	15	40	30
292	1179	2017-04-17	08:04	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2017-01-09	2	t	\N	t	\N	\N	5	5	5	15	20	20	15	5	15	5	15	30	15	15
293	1191	2017-04-17	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	0	5	5	20	15	40	45	5	5	0	10	15	10	10
294	1197	2017-04-17	08:16	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2017-01-09	2	f	\N	t	\N	\N	10	5	15	30	50	40	45	0	15	10	30	30	55	50
295	1232	2017-04-17	08:25	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2017-01-09	14	f	\N	t	\N	\N	15	5	0	15	10	25	25	15	0	0	15	10	25	20
296	1246	2017-04-17	08:29	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2017-01-09	15	f	\N	t	\N	\N	0	5	10	15	35	55	50	5	5	10	25	25	35	45
297	1256	2017-04-17	08:34	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2017-01-09	1	t	\N	t	\N	\N	0	5	0	0	10	5	5	5	5	0	5	10	25	15
298	1262	2017-04-17	08:40	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2017-01-09	14	t	\N	t	\N	\N	10	0	5	20	25	45	40	15	0	10	25	20	40	45
299	1286	2017-04-17	08:50	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2017-01-09	1	t	\N	t	\N	\N	15	5	0	15	15	5	0	15	10	0	15	10	15	15
300	1287	2017-04-17	08:55	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	10	15	5	15	20	50	45	0	-5	-5	5	35	35	35
301	1301	2017-04-17	08:58	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2017-01-09	15	f	\N	t	\N	\N	10	10	15	15	10	15	15	10	5	5	25	15	10	10
302	1305	2017-04-17	09:05	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2017-01-09	4	t	\N	t	\N	\N	5	0	20	25	20	20	15	10	5	0	15	25	35	30
303	1316	2017-04-17	09:11	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	0	-10	10	25	20	65	65	5	-5	15	20	30	35	25
304	1061	2017-04-24	06:43	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2017-01-09	14	t	\N	t	\N	\N	10	5	15	25	25	30	45	25	0	5	30	20	40	50
305	1085	2017-04-24	06:50	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2017-01-09	14	t	\N	t	\N	\N	5	5	5	15	25	5	-10	-5	10	0	10	20	40	35
306	1107	2017-04-24	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2017-01-09	14	f	\N	t	\N	\N	0	-5	0	15	20	65	75	10	-5	5	15	25	35	25
307	1124	2017-04-24	07:00	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2017-01-09	1	t	\N	t	\N	\N	20	0	-10	10	5	10	15	-5	10	0	5	15	10	20
308	1127	2017-04-24	07:06	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2017-01-09	1	f	\N	t	\N	\N	5	10	0	25	5	15	10	10	15	5	10	15	20	25
309	1136	2017-04-24	07:10	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2017-01-09	14	f	\N	t	\N	\N	20	5	5	10	20	10	15	0	5	-5	15	5	10	0
310	1170	2017-04-24	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	15	-5	15	25	35	50	50	5	10	0	15	25	35	40
311	1215	2017-04-24	07:25	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2017-01-09	3	f	\N	t	\N	\N	10	5	0	20	20	20	25	5	5	0	20	5	30	30
312	1248	2017-04-24	07:32	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2017-01-09	15	f	\N	t	\N	\N	10	15	10	15	15	55	45	20	-5	10	25	30	40	45
313	1267	2017-04-24	07:34	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	20	10	5	20	30	35	30	0	-5	20	15	10	35	25
314	1277	2017-04-24	07:42	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2017-01-09	15	f	\N	t	\N	\N	10	5	-5	10	5	25	30	15	0	0	15	10	15	20
315	1285	2017-04-24	07:46	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2017-01-09	4	t	\N	t	\N	\N	25	10	5	30	20	60	55	10	0	10	25	35	65	60
316	1292	2017-04-24	07:56	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	0	15	10	25	15	25	15	-5	0	10	10	20	45	30
317	1304	2017-04-24	07:59	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2017-01-09	2	f	\N	t	\N	\N	10	15	10	35	30	40	45	0	10	10	20	20	20	20
318	1308	2017-04-24	08:08	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2017-01-09	0	f	\N	t	\N	\N	15	15	10	30	25	55	60	10	15	5	30	15	25	50
319	1310	2017-04-24	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2017-01-09	4	t	\N	t	\N	\N	15	10	10	10	20	10	5	10	5	5	5	10	15	25
320	1313	2017-04-24	08:18	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2017-01-09	24	f	\N	t	\N	\N	15	5	-5	10	10	25	25	0	5	0	5	10	15	10
321	1330	2017-04-24	08:22	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	5	5	10	15	20	45	45	0	-5	10	15	10	40	40
322	1339	2017-04-24	08:28	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2017-01-09	4	f	\N	t	\N	\N	15	10	-5	10	15	15	25	15	0	-5	10	5	20	25
323	1019	2017-04-28	06:41	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2017-01-09	4	t	\N	t	\N	\N	5	5	5	15	25	35	50	5	5	0	20	20	50	40
324	1021	2017-04-28	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2017-01-09	0	t	\N	t	\N	\N	15	5	5	10	25	25	25	15	5	0	25	15	50	45
325	1048	2017-04-28	06:56	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2017-01-09	15	t	\N	t	\N	\N	5	20	10	15	30	50	60	5	5	-5	10	15	35	25
326	1120	2017-04-28	06:59	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2017-01-09	14	f	\N	t	\N	\N	5	15	0	15	15	15	30	10	0	5	5	10	20	5
327	1153	2017-04-28	07:06	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2017-01-09	1	f	\N	t	\N	\N	10	0	0	15	20	40	55	15	0	10	30	15	50	50
328	1187	2017-04-28	07:14	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	10	10	10	10	30	35	20	0	0	5	10	25	45	50
329	1188	2017-04-28	07:18	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2017-01-09	15	f	\N	t	\N	\N	10	20	15	25	20	35	45	0	0	10	25	25	45	65
330	1209	2017-04-28	07:22	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2017-01-09	3	t	\N	t	\N	\N	0	10	5	25	25	50	35	0	10	-5	10	20	35	25
331	1230	2017-04-28	07:32	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2017-01-09	2	t	\N	t	\N	\N	0	0	0	15	20	25	20	5	5	-5	10	10	40	35
332	1236	2017-04-28	07:34	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2017-01-09	4	f	\N	t	\N	\N	10	10	5	15	15	25	15	15	5	5	15	10	0	10
333	1283	2017-04-28	07:41	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2017-01-09	2	t	\N	t	\N	\N	10	10	15	25	30	30	45	0	0	0	20	20	50	55
334	1318	2017-04-28	07:48	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2017-01-09	2	f	\N	t	\N	\N	0	0	5	15	25	10	20	15	10	10	25	35	30	25
335	1324	2017-04-28	07:53	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2017-01-09	2	f	\N	t	\N	\N	10	-5	10	20	15	40	30	5	5	20	35	20	55	55
336	1332	2017-04-28	08:00	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2017-01-09	0	t	\N	t	\N	\N	0	5	0	20	10	25	40	15	5	0	10	25	5	10
337	1014	2018-04-09	06:41	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2018-01-10	16	f	\N	t	\N	\N	5	0	10	20	25	5	0	15	5	0	10	15	20	20
338	1026	2018-04-09	06:46	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2018-01-10	3	t	\N	t	\N	\N	5	0	0	10	30	5	15	5	0	0	10	10	15	20
339	1031	2018-04-09	06:53	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	15	t	\N	t	\N	\N	15	0	5	15	25	5	25	10	-5	-5	35	15	35	25
340	1041	2018-04-09	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	10	5	5	5	20	30	15	5	5	5	20	10	40	40
341	1043	2018-04-09	07:08	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2018-01-10	15	f	\N	t	\N	\N	-5	10	10	15	20	40	35	5	10	0	20	25	40	40
342	1045	2018-04-09	07:10	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2018-01-10	3	t	\N	t	\N	\N	0	0	10	20	25	40	40	5	5	5	15	20	35	35
343	1064	2018-04-09	07:17	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	15	5	20	10	20	15	25	15	15	5	30	10	25	20
344	1074	2018-04-09	07:25	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2018-01-10	15	f	\N	t	\N	\N	0	5	5	20	20	40	35	10	10	5	10	5	50	60
345	1106	2018-04-09	07:29	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	14	t	\N	t	\N	\N	10	5	5	15	15	45	50	5	5	15	15	20	45	40
346	1121	2018-04-09	07:34	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2018-01-10	4	t	\N	t	\N	\N	5	5	5	5	20	40	40	15	0	10	20	40	45	45
347	1138	2018-04-09	07:44	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2018-01-10	4	f	\N	t	\N	\N	25	0	0	15	15	25	25	15	0	0	20	15	40	35
348	1148	2018-04-09	07:49	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	15	t	\N	t	\N	\N	5	5	0	15	20	45	20	20	5	5	15	30	30	20
349	1166	2018-04-09	07:52	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	5	0	0	15	15	25	15	5	10	5	10	30	35	35
350	1196	2018-04-09	08:01	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	3	t	\N	t	\N	\N	5	0	0	15	5	20	15	25	10	0	5	10	35	30
351	1207	2018-04-09	08:05	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	15	10	10	15	20	55	40	10	5	15	35	25	60	45
352	1231	2018-04-09	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	14	t	\N	t	\N	\N	10	-10	5	25	20	20	35	-10	0	0	15	20	10	30
353	1238	2018-04-09	08:16	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	24	f	\N	t	\N	\N	0	10	0	10	15	15	20	0	10	0	20	15	30	30
354	1242	2018-04-09	08:22	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2018-01-10	4	f	\N	t	\N	\N	10	5	0	10	25	35	20	10	10	-5	10	30	40	35
355	1251	2018-04-09	08:31	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2018-01-10	15	f	\N	t	\N	\N	15	5	0	20	15	40	40	15	5	15	30	30	40	35
356	1252	2018-04-09	08:36	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	0	t	\N	t	\N	\N	5	5	5	15	35	45	40	5	0	25	25	40	30	35
357	1261	2018-04-09	08:43	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2018-01-10	15	f	\N	t	\N	\N	15	5	10	40	45	50	45	10	15	0	20	20	20	40
358	1263	2018-04-09	08:47	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	5	10	15	20	30	35	25	5	0	15	30	15	45	40
359	1288	2018-04-09	08:52	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	2	t	\N	t	\N	\N	15	5	0	20	20	45	50	25	0	10	15	15	30	45
360	1303	2018-04-09	08:58	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2018-01-10	4	t	\N	t	\N	\N	5	10	5	25	25	50	45	0	0	10	20	15	30	40
361	1331	2018-04-09	09:06	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2018-01-10	14	t	\N	t	\N	\N	0	10	15	20	30	15	20	10	10	10	25	20	25	15
362	1341	2018-04-09	09:12	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2018-01-10	2	f	\N	t	\N	\N	5	0	10	10	15	25	25	10	10	5	20	30	50	35
363	1028	2018-04-16	06:43	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	5	0	15	30	35	25	35	15	5	5	5	25	25	20
364	1030	2018-04-16	06:48	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2018-01-10	1	f	\N	t	\N	\N	5	10	10	20	15	35	40	10	15	0	10	10	20	15
365	1036	2018-04-16	06:54	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	0	-10	5	5	15	25	35	-5	0	5	15	5	25	5
366	1055	2018-04-16	06:58	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	0	f	\N	t	\N	\N	-5	0	-5	15	25	45	30	5	10	15	25	20	30	15
367	1060	2018-04-16	07:04	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	-5	5	5	25	20	45	40	10	10	0	35	10	30	20
368	1086	2018-04-16	07:13	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	1	f	\N	t	\N	\N	15	0	10	10	35	55	45	0	-5	0	20	15	30	25
369	1093	2018-04-16	07:19	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	3	t	\N	t	\N	\N	0	5	40	65	80	50	NR	-10	5	10	30	35	65	60
370	1102	2018-04-16	07:25	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	1	f	\N	t	\N	\N	0	0	10	25	15	45	35	-5	-5	15	25	25	55	60
371	1112	2018-04-16	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	0	t	\N	t	\N	\N	5	0	5	10	10	5	5	15	-5	0	15	15	20	25
372	1126	2018-04-16	07:37	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	15	f	\N	t	\N	\N	10	15	5	25	25	15	5	0	5	0	10	10	20	35
373	1143	2018-04-16	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	0	t	\N	t	\N	\N	20	-5	5	40	35	25	30	5	5	30	30	25	50	45
374	1145	2018-04-16	07:47	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	0	t	\N	t	\N	\N	0	-5	0	20	10	55	35	10	10	0	15	15	25	20
375	1161	2018-04-16	07:52	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2018-01-10	14	f	\N	t	\N	\N	15	0	-5	15	15	35	35	10	5	5	15	25	25	35
376	1178	2018-04-16	08:00	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	5	15	0	20	20	35	35	0	-5	-5	10	15	45	25
377	1179	2018-04-16	08:07	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	0	5	5	20	20	25	10	0	10	5	20	30	10	20
378	1191	2018-04-16	08:13	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2018-01-10	15	t	\N	t	\N	\N	-5	10	0	20	15	40	40	10	5	5	10	15	10	10
379	1197	2018-04-16	08:17	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	4	t	\N	t	\N	\N	10	5	15	20	50	40	50	-5	15	10	25	25	55	45
380	1232	2018-04-16	08:26	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2018-01-10	14	t	\N	t	\N	\N	15	5	0	15	15	30	25	10	0	-5	15	10	25	15
381	1246	2018-04-16	08:28	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	14	t	\N	t	\N	\N	0	5	10	20	40	50	45	5	10	10	40	25	35	50
382	1256	2018-04-16	08:36	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	14	t	\N	t	\N	\N	-5	5	0	0	10	0	5	5	10	0	15	10	30	15
383	1262	2018-04-16	08:41	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	4	t	\N	t	\N	\N	15	0	5	25	25	50	45	15	0	10	25	15	40	50
384	1286	2018-04-16	08:46	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	3	t	\N	t	\N	\N	15	5	0	15	20	10	5	15	10	0	15	10	15	15
385	1301	2018-04-16	08:55	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2018-01-10	2	f	\N	t	\N	\N	5	10	15	15	10	10	10	10	5	5	25	20	10	15
386	1305	2018-04-16	09:02	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2018-01-10	4	f	\N	t	\N	\N	5	0	20	20	20	20	15	5	5	5	15	30	35	30
387	1316	2018-04-16	09:07	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2018-01-10	2	f	\N	t	\N	\N	0	-5	10	30	20	60	70	5	-10	15	30	30	40	25
388	1061	2018-04-23	06:41	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2018-01-10	0	f	\N	t	\N	\N	10	5	15	25	25	30	45	25	-5	5	35	20	35	55
389	1085	2018-04-23	06:48	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2018-01-10	0	t	\N	t	\N	\N	5	5	5	15	25	10	-10	0	10	0	10	10	45	35
390	1107	2018-04-23	06:55	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2018-01-10	4	t	\N	t	\N	\N	-5	-10	-5	15	20	60	70	5	0	10	20	25	40	20
391	1124	2018-04-23	06:58	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2018-01-10	0	f	\N	t	\N	\N	15	5	-5	10	5	10	20	-5	10	0	5	15	10	20
392	1127	2018-04-23	07:07	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2018-01-10	4	f	\N	t	\N	\N	0	10	0	25	0	20	5	5	15	5	15	15	25	30
393	1136	2018-04-23	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2018-01-10	4	f	\N	t	\N	\N	25	5	5	10	20	10	20	0	10	-5	15	5	15	5
394	1170	2018-04-23	07:20	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2018-01-10	3	t	\N	t	\N	\N	10	-5	15	20	35	55	45	5	10	0	15	30	35	40
395	1215	2018-04-23	07:24	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2018-01-10	2	t	\N	t	\N	\N	10	0	0	20	15	15	25	5	0	0	20	5	25	25
396	1248	2018-04-23	07:31	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2018-01-10	14	f	\N	t	\N	\N	5	15	15	20	15	60	50	15	-5	15	25	30	40	45
397	1267	2018-04-23	07:38	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2018-01-10	4	t	\N	t	\N	\N	20	10	5	20	35	40	30	5	0	10	20	25	40	20
398	1277	2018-04-23	07:43	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2018-01-10	15	t	\N	t	\N	\N	10	5	-5	10	10	30	35	10	0	0	10	10	10	25
399	1285	2018-04-23	07:47	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2018-01-10	14	t	\N	t	\N	\N	25	10	5	35	20	60	60	5	0	10	25	40	65	60
400	1292	2018-04-23	07:54	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	5	10	10	25	20	25	20	-5	0	10	10	20	45	35
401	1304	2018-04-23	07:59	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2018-01-10	4	t	\N	t	\N	\N	15	15	10	35	30	35	45	0	15	10	20	20	25	20
402	1308	2018-04-23	08:04	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2018-01-10	1	f	\N	t	\N	\N	20	15	10	30	20	60	55	10	20	5	35	20	25	50
403	1310	2018-04-23	08:10	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2018-01-10	2	t	\N	t	\N	\N	10	15	10	10	20	10	10	10	5	5	5	20	15	25
404	1313	2018-04-23	08:20	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2018-01-10	15	f	\N	t	\N	\N	15	5	-5	10	10	20	20	0	10	0	5	10	10	15
405	1330	2018-04-23	08:25	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2018-01-10	0	f	\N	t	\N	\N	5	5	10	15	20	45	40	0	-5	10	25	10	40	40
406	1019	2018-04-30	06:42	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2018-01-10	4	f	\N	t	\N	\N	5	5	5	20	25	40	55	0	0	0	20	15	55	40
407	1021	2018-04-30	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2018-01-10	2	t	\N	t	\N	\N	15	5	5	15	25	20	30	15	10	0	25	20	55	45
408	1048	2018-04-30	06:56	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2018-01-10	2	t	\N	t	\N	\N	0	20	10	15	30	45	65	5	0	-5	15	15	30	20
409	1120	2018-04-30	07:00	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	5	15	0	15	15	20	25	10	-5	5	5	10	20	5
410	1153	2018-04-30	07:07	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2018-01-10	4	f	\N	t	\N	\N	10	0	0	15	25	40	60	15	0	10	30	20	45	50
411	1187	2018-04-30	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2018-01-10	4	t	\N	t	\N	\N	5	10	10	5	30	40	20	0	0	10	10	25	50	55
412	1188	2018-04-30	07:18	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2018-01-10	1	f	\N	t	\N	\N	10	20	15	25	20	35	50	0	5	10	25	25	50	60
413	1195	2018-04-30	07:26	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2018-01-10	16	f	\N	t	\N	\N	10	10	0	15	15	20	15	5	5	0	15	10	35	30
414	1209	2018-04-30	07:32	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2018-01-10	4	f	\N	t	\N	\N	-5	5	5	30	25	55	40	0	10	0	10	20	30	25
415	1230	2018-04-30	07:37	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2018-01-10	15	t	\N	t	\N	\N	-5	0	0	15	25	25	20	10	5	-5	10	10	40	30
416	1236	2018-04-30	07:40	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2018-01-10	1	t	\N	t	\N	\N	15	10	5	20	15	30	20	20	5	5	20	15	-5	15
417	1283	2018-04-30	07:49	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2018-01-10	3	t	\N	t	\N	\N	10	10	15	40	35	30	50	0	0	0	10	20	50	60
418	1318	2018-04-30	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2018-01-10	14	f	\N	t	\N	\N	-5	0	10	15	25	10	25	10	15	15	25	35	25	20
419	1324	2018-04-30	07:59	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2018-01-10	3	t	\N	t	\N	\N	10	0	10	20	25	40	30	5	0	20	35	20	50	55
420	1332	2018-04-30	08:05	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2018-01-10	2	t	\N	t	\N	\N	-5	5	0	20	15	25	40	15	5	0	10	25	5	15
421	1340	2018-04-30	08:11	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2018-01-10	24	f	\N	t	\N	\N	10	5	0	15	10	20	15	10	10	10	15	15	20	15
422	1014	2019-04-09	06:43	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2019-01-11	3	f	\N	t	\N	\N	5	5	10	20	25	5	-5	15	5	0	15	15	25	15
423	1026	2019-04-09	06:49	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2019-01-11	15	f	\N	t	\N	\N	5	-5	0	10	35	5	15	5	0	0	15	10	20	20
424	1031	2019-04-09	06:56	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2019-01-11	1	f	\N	t	\N	\N	15	-5	10	20	35	10	30	10	-5	-5	35	20	30	30
425	1043	2019-04-09	07:02	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	0	15	10	15	15	35	35	5	5	0	20	30	35	45
426	1045	2019-04-09	07:04	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	0	0	10	20	30	40	35	5	0	5	15	15	30	40
427	1064	2019-04-09	07:12	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2019-01-11	0	f	\N	t	\N	\N	15	5	20	15	25	20	25	15	20	5	30	15	30	20
428	1074	2019-04-09	07:20	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	5	5	5	20	15	45	35	10	15	10	15	10	55	60
429	1121	2019-04-09	07:24	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2019-01-11	0	t	\N	t	\N	\N	0	5	5	5	20	40	40	15	5	10	20	35	45	50
430	1122	2019-04-09	07:32	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	5	5	5	20	35	25	20	15	5	5	10	25	25	35
431	1138	2019-04-09	07:37	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2019-01-11	3	f	\N	t	\N	\N	25	-5	0	20	15	20	30	15	0	0	15	15	45	35
432	1148	2019-04-09	07:44	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	5	5	0	15	20	45	25	25	5	5	15	35	25	15
433	1166	2019-04-09	07:47	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	5	5	0	15	20	25	15	10	15	5	10	35	40	30
434	1207	2019-04-09	07:54	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	20	10	10	15	20	60	40	5	0	15	35	25	55	50
435	1231	2019-04-09	08:02	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	10	-10	5	25	20	25	40	-5	0	0	25	20	15	25
436	1238	2019-04-09	08:05	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	0	10	0	15	15	15	25	0	10	0	20	20	35	30
437	1251	2019-04-09	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	10	5	0	25	15	45	35	15	0	15	35	30	45	40
438	1252	2019-04-09	08:20	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	5	5	0	15	35	50	40	0	0	25	30	55	25	40
439	1261	2019-04-09	08:24	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	15	10	10	40	45	45	50	10	15	0	25	20	25	45
440	1263	2019-04-09	08:32	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	5	10	20	20	30	35	30	5	0	15	30	10	40	35
441	1288	2019-04-09	08:36	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2019-01-11	3	f	\N	t	\N	\N	20	5	0	25	25	50	50	30	0	15	15	15	30	45
442	1303	2019-04-09	08:43	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	10	10	5	25	25	45	40	0	5	10	20	15	35	45
443	1331	2019-04-09	08:47	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	MA41-20877	2019-01-11	1	f	\N	t	\N	\N	5	10	15	20	30	15	20	10	15	10	25	15	30	15
444	1028	2019-04-18	06:43	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	5	0	15	35	35	30	35	10	0	5	5	25	20	25
445	1030	2019-04-18	06:50	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	0	t	\N	t	\N	\N	5	10	10	20	15	40	35	10	20	0	10	10	20	15
446	1036	2019-04-18	06:54	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	5	-10	5	0	15	30	40	-5	0	5	15	0	25	10
447	1055	2019-04-18	06:58	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	-5	0	-5	20	25	50	25	5	10	15	30	20	25	20
448	1060	2019-04-18	07:04	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	-10	10	5	25	25	50	35	10	15	0	30	10	30	15
449	1093	2019-04-18	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	-5	5	40	70	80	55	NR	-10	0	10	30	35	70	65
450	1098	2019-04-18	07:20	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	10	5	5	10	5	15	15	0	-5	-5	15	25	10	0
451	1102	2019-04-18	07:23	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	0	t	\N	t	\N	\N	0	5	10	30	20	40	35	-5	-10	15	25	20	55	65
452	1112	2019-04-18	07:28	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2019-01-11	0	t	\N	t	\N	\N	5	5	5	10	0	10	10	20	-5	0	15	15	25	25
453	1126	2019-04-18	07:34	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2019-01-11	14	f	\N	t	\N	\N	5	15	5	25	25	20	5	0	0	5	15	10	20	40
454	1143	2019-04-18	07:43	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	20	-10	5	40	35	30	30	5	0	30	30	25	55	40
455	1145	2019-04-18	07:49	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	0	-5	0	20	15	55	35	15	10	0	15	20	25	25
456	1161	2019-04-18	07:53	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	20	0	-5	15	15	40	40	10	5	5	15	25	20	40
457	1178	2019-04-18	07:59	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	5	20	5	25	20	40	40	0	-10	-5	15	20	40	25
458	1179	2019-04-18	08:08	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	5	0	5	20	20	25	10	0	10	5	20	30	15	20
459	1191	2019-04-18	08:13	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	-5	10	0	20	15	45	45	10	5	5	10	10	15	10
460	1232	2019-04-18	08:17	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	15	5	0	10	15	30	30	5	0	-5	15	10	30	10
461	1246	2019-04-18	08:24	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	-5	5	10	30	40	55	50	5	10	10	40	20	35	50
462	1256	2019-04-18	08:28	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	1	f	\N	t	\N	\N	-5	10	0	0	10	-5	10	5	10	0	20	10	30	15
463	1262	2019-04-18	08:37	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	MA41-20877	2019-01-11	0	f	\N	t	\N	\N	15	5	5	25	30	50	50	10	0	10	25	15	40	50
464	1265	2019-04-18	08:43	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	10	0	-5	5	20	15	20	10	0	0	15	15	10	15
465	1286	2019-04-18	08:49	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	0	t	\N	t	\N	\N	20	10	0	15	20	15	5	20	15	0	15	15	15	20
466	1301	2019-04-18	08:55	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	0	t	\N	t	\N	\N	5	15	15	15	10	10	5	10	5	5	25	20	10	15
467	1305	2019-04-18	09:01	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	5	0	20	20	20	20	10	10	5	5	15	35	35	35
468	1021	2019-04-24	06:43	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2019-01-11	1	f	\N	t	\N	\N	15	5	5	15	30	20	25	15	10	0	20	20	50	50
469	1061	2019-04-24	06:48	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	15	5	15	25	25	35	40	20	-5	0	35	20	35	55
470	1085	2019-04-24	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	5	5	5	15	25	15	-10	-5	10	5	15	10	40	30
471	1107	2019-04-24	06:59	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	4	f	\N	t	\N	\N	0	-10	-5	15	15	55	70	5	5	10	15	20	45	20
472	1124	2019-04-24	07:04	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	0	t	\N	t	\N	\N	15	5	0	10	5	10	20	-5	10	0	5	15	10	20
473	1127	2019-04-24	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	-5	5	0	25	0	25	10	5	20	5	15	35	25	25
474	1136	2019-04-24	07:18	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	25	0	5	10	20	15	20	0	10	-5	15	5	15	10
475	1170	2019-04-24	07:24	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	10	-5	15	20	35	60	40	5	10	0	15	30	35	45
476	1215	2019-04-24	07:29	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	3	f	\N	t	\N	\N	10	0	0	20	15	15	25	0	5	0	25	5	20	25
477	1248	2019-04-24	07:38	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	0	15	15	15	15	65	55	15	-5	15	25	25	45	50
478	1267	2019-04-24	07:42	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	2	f	\N	t	\N	\N	20	10	15	25	40	45	25	5	0	10	15	25	45	25
479	1277	2019-04-24	07:48	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	10	0	-5	10	10	30	35	5	5	5	10	15	10	25
480	1278	2019-04-24	07:56	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	15	10	5	20	10	35	40	10	10	5	15	20	35	40
481	1285	2019-04-24	08:00	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	30	10	5	35	15	65	60	0	0	10	25	40	70	65
482	1292	2019-04-24	08:08	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	10	10	10	25	15	30	20	0	0	10	10	25	45	40
483	1304	2019-04-24	08:10	annual	Prairie Sound Mobile Testing	T ROOS	Galva	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	15	15	5	35	30	40	45	5	10	10	20	20	25	20
484	1310	2019-04-24	08:18	annual	Prairie Sound Mobile Testing	J CLARK	Galva	MA41-20877	2019-01-11	0	f	\N	t	\N	\N	10	15	10	10	25	5	10	10	5	10	5	20	20	30
485	1313	2019-04-24	08:25	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2019-01-11	3	f	\N	t	\N	\N	10	0	-5	10	10	20	25	5	10	0	5	10	15	10
486	1330	2019-04-24	08:32	annual	Prairie Sound Mobile Testing	M DAHL	Galva	MA41-20877	2019-01-11	15	f	\N	t	\N	\N	5	10	10	15	30	45	40	0	-5	10	25	10	35	35
487	1031	2019-04-25	06:40	retest	Prairie Sound Mobile Testing	M DAHL	Clinic	GSI-18114	2019-01-11	16	f	\N	t	\N	\N	10	-5	5	5	35	10	30	10	-5	-5	35	20	30	30
488	1019	2019-04-30	06:41	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2019-01-11	2	f	\N	t	\N	\N	5	5	5	25	25	45	50	5	-5	0	15	15	55	45
489	1024	2019-04-30	06:50	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2019-01-11	15	f	\N	t	\N	\N	10	5	0	10	15	15	10	5	10	-5	10	10	15	15
490	1048	2019-04-30	06:56	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	0	25	10	15	30	50	65	5	0	-5	15	20	30	20
491	1153	2019-04-30	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2019-01-11	14	f	\N	t	\N	\N	10	-5	5	15	25	40	55	15	0	10	30	15	50	50
492	1187	2019-04-30	07:07	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	0	10	10	5	30	45	25	0	0	10	10	30	50	60
493	1188	2019-04-30	07:10	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	10	15	15	25	15	30	55	0	5	10	20	20	55	55
494	1195	2019-04-30	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2019-01-11	2	f	\N	t	\N	\N	10	10	0	15	15	20	20	5	5	0	20	15	35	30
495	1209	2019-04-30	07:25	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	-5	5	5	30	25	60	45	0	15	0	5	15	30	30
496	1230	2019-04-30	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	-10	0	-5	15	25	30	15	10	0	-5	15	10	45	30
497	1236	2019-04-30	07:38	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	MA41-20877	2019-01-11	0	t	\N	t	\N	\N	15	10	5	20	15	30	20	25	5	5	20	15	0	15
498	1283	2019-04-30	07:41	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	5	10	15	40	35	35	55	-5	5	0	15	20	45	55
499	1324	2019-04-30	07:46	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2019-01-11	15	f	\N	t	\N	\N	5	0	10	15	25	35	35	5	0	20	40	20	50	60
500	1332	2019-04-30	07:56	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	MA41-20877	2019-01-11	14	f	\N	t	\N	\N	-5	5	0	20	10	20	35	15	0	0	10	20	5	15
501	1340	2019-04-30	08:01	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	MA41-20877	2019-01-11	2	f	\N	t	\N	\N	10	0	0	15	10	20	20	10	5	10	15	20	20	20
502	1018	2019-10-07	06:44	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	5	5	10	20	35	20	60	10	-5	20	20	15	30	45
503	1022	2019-10-07	06:49	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	10	5	20	35	30	40	25	5	15	15	30	15	30	35
504	1023	2019-10-07	06:56	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	0	5	25	35	15	55	35	5	0	10	35	25	40	50
505	1046	2019-10-07	06:58	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	MA41-20877	2019-01-11	1	f	\N	t	\N	\N	0	15	5	25	20	65	50	10	10	5	15	20	50	35
506	1070	2019-10-07	07:08	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	15	5	15	20	35	30	35	0	0	10	15	25	35	45
507	1089	2019-10-07	07:12	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	10	10	5	20	35	30	25	10	15	5	20	20	30	30
508	1110	2019-10-07	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	MA41-20877	2019-01-11	16	t	\N	t	\N	\N	10	0	10	25	30	20	25	15	10	-5	15	10	20	25
509	1131	2019-10-07	07:22	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	10	-5	10	10	20	15	0	15	0	5	10	30	50	45
510	1165	2019-10-07	07:28	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	10	0	20	30	15	65	50	5	5	5	25	35	55	55
511	1177	2019-10-07	07:34	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	10	5	5	15	30	15	10	20	10	5	10	15	30	25
512	1181	2019-10-07	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	-5	15	0	20	20	25	10	-5	5	10	25	50	45	45
513	1206	2019-10-07	07:46	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	10	0	5	5	20	35	55	5	15	10	35	15	40	45
514	1219	2019-10-07	07:53	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	MA41-20877	2019-01-11	3	t	\N	t	\N	\N	15	15	10	10	25	45	35	20	5	15	20	25	45	40
515	1270	2019-10-07	07:59	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	25	10	0	15	30	45	75	10	10	15	20	40	35	40
516	1306	2019-10-07	08:08	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	10	0	-5	20	35	65	45	25	-10	10	25	25	40	35
517	1329	2019-10-07	08:13	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	MA41-20877	2019-01-11	2	f	\N	t	\N	\N	0	0	0	30	20	45	45	20	20	0	10	25	50	40
518	1001	2019-10-09	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	10	20	10	5	20	25	50	20	-5	-10	20	25	40	30
519	1033	2019-10-09	06:46	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	MA41-20877	2019-01-11	0	t	\N	t	\N	\N	15	15	5	5	15	35	25	15	25	-10	20	5	20	25
520	1065	2019-10-09	06:52	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	10	10	-10	15	20	30	25	20	5	0	20	20	25	10
521	1095	2019-10-09	07:00	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	-5	-10	0	10	20	45	35	0	-5	-5	20	25	25	20
522	1099	2019-10-09	07:06	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	20	15	15	30	20	50	55	20	-10	10	30	15	25	40
523	1115	2019-10-09	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	MA41-20877	2019-01-11	2	f	\N	t	\N	\N	0	-5	15	20	35	65	40	20	5	0	25	25	50	75
524	1130	2019-10-09	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	MA41-20877	2019-01-11	1	f	\N	t	\N	\N	0	10	5	0	25	50	35	-5	0	10	20	10	35	35
525	1168	2019-10-09	07:23	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	MA41-20877	2019-01-11	3	f	\N	t	\N	\N	5	5	-10	5	20	25	30	5	0	0	5	10	35	50
526	1169	2019-10-09	07:29	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	MA41-20877	2019-01-11	2	t	\N	t	\N	\N	0	10	5	10	25	25	50	10	-10	5	20	15	35	45
527	1182	2019-10-09	07:36	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	MA41-20877	2019-01-11	15	f	\N	t	\N	\N	5	5	10	30	35	35	50	5	5	5	35	35	50	50
528	1190	2019-10-09	07:40	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	MA41-20877	2019-01-11	1	f	\N	t	\N	\N	10	5	10	20	15	20	0	5	5	-10	10	5	30	35
529	1210	2019-10-09	07:48	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	20	0	10	25	30	35	35	0	0	20	20	20	15	35
530	1221	2019-10-09	07:56	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	10	0	25	50	35	45	60	10	0	25	40	40	35	50
531	1222	2019-10-09	08:00	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	MA41-20877	2019-01-11	4	t	\N	t	\N	\N	0	5	0	10	15	10	10	5	10	-5	15	15	10	25
532	1239	2019-10-09	08:07	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	MA41-20877	2019-01-11	2	f	\N	t	\N	\N	10	15	15	10	35	20	35	5	20	5	25	35	55	50
533	1247	2019-10-09	08:10	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	MA41-20877	2019-01-11	15	f	\N	t	\N	\N	0	5	5	25	25	30	35	-5	20	15	20	20	30	25
534	1276	2019-10-09	08:18	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	MA41-20877	2019-01-11	15	t	\N	t	\N	\N	10	10	10	35	40	0	10	-10	10	5	25	5	20	40
535	1299	2019-10-09	08:26	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	-5	5	-5	30	15	40	15	-10	5	20	20	40	45	30
536	1302	2019-10-09	08:31	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	MA41-20877	2019-01-11	14	t	\N	t	\N	\N	10	5	5	15	25	20	25	5	0	0	20	25	35	55
537	1312	2019-10-09	08:36	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	MA41-20877	2019-01-11	1	t	\N	t	\N	\N	5	15	0	25	5	25	10	10	-5	0	15	20	10	5
538	1014	2020-04-09	06:40	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2020-01-12	1	t	\N	t	\N	\N	0	10	10	20	25	5	0	20	5	0	15	20	30	15
539	1026	2020-04-09	06:50	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	5	-10	0	15	35	5	20	5	5	0	15	10	20	20
540	1031	2020-04-09	06:54	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	15	0	10	20	20	10	25	10	-5	-5	35	20	35	25
541	1043	2020-04-09	07:01	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2020-01-12	15	f	\N	t	\N	\N	0	20	10	20	20	40	40	10	0	0	20	30	35	45
542	1045	2020-04-09	07:06	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2020-01-12	3	f	\N	t	\N	\N	0	5	10	20	30	40	40	5	0	5	20	15	25	40
543	1064	2020-04-09	07:12	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	15	5	20	10	25	20	25	15	15	5	35	15	35	15
544	1072	2020-04-09	07:16	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2020-01-12	15	t	\N	t	\N	\N	5	5	10	30	25	30	25	15	10	-10	15	25	15	15
545	1101	2020-04-09	07:23	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	0	15	0	0	20	20	25	15	10	-5	15	5	-10	0
546	1121	2020-04-09	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	15	f	\N	t	\N	\N	0	5	5	5	20	35	45	15	5	10	20	35	45	55
547	1122	2020-04-09	07:35	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	5	5	5	20	35	30	20	15	5	5	15	30	25	30
548	1148	2020-04-09	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	5	10	0	15	25	50	25	25	5	5	15	40	25	15
549	1166	2020-04-09	07:50	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2020-01-12	15	t	\N	t	\N	\N	0	5	0	15	25	30	10	5	15	5	10	30	45	25
550	1228	2020-04-09	07:55	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2020-01-12	16	f	\N	t	\N	\N	0	5	5	20	15	25	25	0	10	5	25	15	15	10
551	1231	2020-04-09	08:02	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	1	t	\N	t	\N	\N	10	-10	5	25	20	30	45	-5	0	0	25	15	20	25
552	1238	2020-04-09	08:04	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	-5	10	0	10	15	20	25	0	5	0	15	20	40	35
553	1242	2020-04-09	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	2	f	\N	t	\N	\N	5	5	0	10	20	40	25	15	5	-5	10	25	40	35
554	1251	2020-04-09	08:18	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	3	f	\N	t	\N	\N	10	5	0	20	10	45	40	20	-5	20	35	30	40	40
555	1261	2020-04-09	08:23	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	15	15	10	40	50	50	45	10	15	0	25	15	30	40
556	1263	2020-04-09	08:28	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	15	f	\N	t	\N	\N	0	15	20	25	30	30	25	5	5	15	30	15	40	40
557	1288	2020-04-09	08:34	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	15	5	0	25	20	55	50	30	0	15	15	15	30	40
558	1331	2020-04-09	08:44	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2020-01-12	14	t	\N	t	\N	\N	5	10	20	20	35	15	15	10	20	15	25	15	35	20
559	1028	2020-04-16	06:40	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2020-01-12	4	f	\N	t	\N	\N	5	5	15	35	35	30	40	5	5	5	5	35	25	25
560	1030	2020-04-16	06:50	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	10	10	10	20	20	40	35	10	20	0	10	5	20	15
561	1036	2020-04-16	06:56	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	10	-10	10	0	15	35	35	-10	0	5	15	0	30	5
562	1055	2020-04-16	07:00	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2020-01-12	1	t	\N	t	\N	\N	-5	-5	-5	20	25	55	20	5	10	15	30	15	20	20
563	1060	2020-04-16	07:05	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	-10	5	5	30	25	50	40	10	10	0	30	10	30	20
564	1086	2020-04-16	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	15	f	\N	t	\N	\N	10	0	10	10	35	55	40	5	0	-5	20	15	25	30
565	1093	2020-04-16	07:20	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	1	t	\N	t	\N	\N	-5	5	40	70	85	50	NR	-10	0	10	25	35	70	65
566	1098	2020-04-16	07:22	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2020-01-12	1	t	\N	t	\N	\N	10	5	5	15	5	15	10	-5	-5	-5	15	25	15	0
567	1112	2020-04-16	07:29	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	5	5	5	10	5	10	15	20	-5	0	15	15	25	30
568	1117	2020-04-16	07:36	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2020-01-12	15	f	\N	t	\N	\N	10	5	5	15	20	20	15	0	10	5	5	10	25	20
569	1126	2020-04-16	07:41	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	5	10	5	30	25	15	0	0	5	5	15	10	15	45
570	1143	2020-04-16	07:49	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	20	-10	5	40	40	35	30	5	0	30	35	25	50	40
571	1145	2020-04-16	07:56	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2020-01-12	4	f	\N	t	\N	\N	0	-5	0	20	15	60	40	15	10	5	15	20	25	30
572	1161	2020-04-16	08:02	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	14	f	\N	t	\N	\N	20	0	-5	15	15	35	45	10	0	5	15	25	25	35
573	1178	2020-04-16	08:06	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	5	25	5	30	20	40	40	0	-10	-10	15	15	45	30
574	1179	2020-04-16	08:11	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	5	0	5	25	20	25	5	-5	15	5	20	35	10	25
575	1191	2020-04-16	08:17	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2020-01-12	15	t	\N	t	\N	\N	0	10	0	30	15	50	50	5	10	10	10	10	10	5
576	1232	2020-04-16	08:25	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2020-01-12	15	t	\N	t	\N	\N	20	5	0	10	20	30	35	0	-5	-5	20	10	35	10
577	1246	2020-04-16	08:28	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	0	5	5	30	40	50	50	5	15	10	40	20	30	50
578	1256	2020-04-16	08:34	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	-5	10	0	0	10	0	15	5	15	0	20	10	35	15
579	1262	2020-04-16	08:42	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	10	5	5	25	30	45	55	10	0	10	30	15	35	50
580	1286	2020-04-16	08:49	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	15	10	0	15	20	10	5	25	15	0	15	15	15	25
581	1301	2020-04-16	08:52	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	5	20	15	20	10	5	0	15	10	5	30	20	5	20
582	1305	2020-04-16	09:02	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	0	-5	20	20	20	25	10	15	5	5	15	40	35	40
583	1021	2020-04-24	06:43	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2020-01-12	14	t	\N	t	\N	\N	15	5	5	15	30	15	30	10	15	0	30	20	45	45
584	1051	2020-04-24	06:49	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2020-01-12	16	t	\N	t	\N	\N	0	10	-5	10	10	25	25	0	5	0	10	10	25	25
585	1061	2020-04-24	06:55	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2020-01-12	0	f	\N	t	\N	\N	10	5	15	30	25	40	45	20	0	0	35	20	30	55
586	1085	2020-04-24	07:02	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	0	0	5	15	30	15	-10	-5	10	10	15	15	35	35
587	1107	2020-04-24	07:04	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	5	-5	-5	15	15	60	75	5	5	10	25	20	45	15
588	1124	2020-04-24	07:14	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2020-01-12	1	t	\N	t	\N	\N	15	5	0	10	5	10	25	-5	10	0	0	15	15	20
589	1127	2020-04-24	07:19	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	-10	5	0	30	5	25	10	10	20	5	15	35	30	30
590	1135	2020-04-24	07:22	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2020-01-12	15	f	\N	t	\N	\N	10	10	0	10	15	10	15	10	10	5	20	20	25	20
591	1136	2020-04-24	07:32	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2020-01-12	15	t	\N	t	\N	\N	25	5	5	10	20	20	25	0	15	-5	15	5	20	15
592	1170	2020-04-24	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	10	-10	15	20	35	65	40	5	10	0	15	30	30	50
593	1215	2020-04-24	07:44	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	10	0	0	20	25	20	20	-5	0	0	25	5	20	25
594	1248	2020-04-24	07:49	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	0	15	20	15	20	70	60	15	0	15	25	30	50	45
595	1267	2020-04-24	07:52	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2020-01-12	0	f	\N	t	\N	\N	20	10	15	20	30	45	30	5	0	10	15	30	45	20
596	1285	2020-04-24	08:01	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2020-01-12	1	t	\N	t	\N	\N	30	10	5	35	15	65	60	0	0	10	25	35	70	65
597	1292	2020-04-24	08:07	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	15	15	10	30	15	35	20	0	0	10	10	25	40	40
598	1304	2020-04-24	08:10	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	15	15	10	35	35	40	50	10	5	5	20	20	25	25
599	1310	2020-04-24	08:19	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2020-01-12	14	t	\N	t	\N	\N	10	10	10	10	25	0	15	10	5	10	5	20	25	30
600	1313	2020-04-24	08:23	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2020-01-12	15	t	\N	t	\N	\N	5	-5	-5	15	10	25	25	0	10	0	5	15	20	5
601	1330	2020-04-24	08:31	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	10	5	5	15	30	50	40	-5	-5	15	30	10	40	40
602	1019	2020-05-04	06:44	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	5	5	5	30	35	50	55	5	-5	0	15	20	60	50
603	1024	2020-05-04	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2020-01-12	14	t	\N	t	\N	\N	15	5	0	10	15	15	10	5	10	-5	10	15	15	15
604	1048	2020-05-04	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2020-01-12	3	f	\N	t	\N	\N	-5	25	10	20	30	55	70	10	0	-5	15	20	25	20
605	1153	2020-05-04	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	10	-10	5	15	25	45	60	15	-5	10	35	15	50	50
606	1187	2020-05-04	07:06	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2020-01-12	15	t	\N	t	\N	\N	5	5	10	5	30	50	30	0	0	5	10	30	50	65
607	1188	2020-05-04	07:12	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	15	20	15	30	15	30	60	0	5	15	25	25	60	55
608	1195	2020-05-04	07:18	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2020-01-12	14	t	\N	t	\N	\N	10	10	0	15	20	20	25	5	0	0	20	5	40	30
609	1209	2020-05-04	07:25	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	-5	5	5	30	30	60	50	0	15	0	10	25	35	25
610	1226	2020-05-04	07:29	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2020-01-12	14	f	\N	t	\N	\N	10	0	10	20	20	30	30	0	5	5	20	25	35	30
611	1230	2020-05-04	07:35	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	-10	5	-5	20	25	30	20	5	5	-5	15	10	50	30
612	1236	2020-05-04	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	10	10	10	20	15	30	25	25	5	5	15	15	0	10
613	1283	2020-05-04	07:50	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	5	10	15	40	35	35	55	-5	5	0	15	20	45	55
614	1324	2020-05-04	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	10	0	10	15	25	35	40	5	5	20	40	15	50	55
615	1332	2020-05-04	07:58	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	-5	10	0	20	15	20	40	15	0	0	10	20	10	10
616	1338	2020-05-04	08:07	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2020-01-12	14	f	\N	t	\N	\N	10	0	0	10	15	30	30	5	5	-5	10	5	25	25
617	1018	2020-05-12	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2020-01-12	0	f	\N	t	\N	\N	5	5	10	20	35	25	60	10	-10	20	30	15	30	50
618	1022	2020-05-12	06:49	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	5	5	15	35	25	45	25	5	15	15	35	20	30	30
619	1023	2020-05-12	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2020-01-12	2	f	\N	t	\N	\N	0	5	10	25	35	50	35	10	-5	10	35	30	40	45
620	1046	2020-05-12	06:59	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	0	15	5	25	25	70	55	15	5	5	15	30	50	35
621	1070	2020-05-12	07:07	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2020-01-12	2	f	\N	t	\N	\N	10	10	15	20	30	30	35	-5	-5	10	15	30	30	50
622	1089	2020-05-12	07:10	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	10	10	5	20	35	35	30	10	15	5	20	20	30	35
623	1110	2020-05-12	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	10	0	10	25	30	20	25	15	15	-5	15	15	20	30
624	1165	2020-05-12	07:26	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2020-01-12	4	f	\N	t	\N	\N	5	5	20	30	15	70	50	10	5	10	25	35	55	55
625	1177	2020-05-12	07:28	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	10	0	5	20	30	20	5	20	10	5	5	15	35	20
626	1181	2020-05-12	07:38	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2020-01-12	4	f	\N	t	\N	\N	0	10	0	20	25	30	10	-5	0	10	30	50	45	50
627	1206	2020-05-12	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2020-01-12	3	f	\N	t	\N	\N	10	0	5	5	15	40	55	0	15	10	35	15	35	50
628	1219	2020-05-12	07:50	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	15	15	15	15	25	45	35	15	5	15	20	30	40	40
629	1259	2020-05-12	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2020-01-12	14	t	\N	t	\N	\N	10	20	-5	10	5	35	10	0	10	0	10	10	15	15
630	1270	2020-05-12	08:00	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2020-01-12	15	f	\N	t	\N	\N	20	10	0	15	45	50	75	10	10	15	20	45	35	45
631	1289	2020-05-12	08:08	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	-10	25	5	20	25	40	30	15	10	20	15	25	60	40
632	1306	2020-05-12	08:10	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	10	0	-5	25	35	65	50	20	-10	10	25	25	40	30
633	1329	2020-05-12	08:19	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2020-01-12	4	f	\N	t	\N	\N	0	0	0	30	15	45	50	15	20	0	10	25	55	45
634	1001	2020-05-18	06:42	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2020-01-12	15	t	\N	t	\N	\N	15	20	10	5	20	20	50	20	-5	-5	25	25	40	30
635	1033	2020-05-18	06:47	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	20	15	5	5	15	35	30	10	20	-10	20	5	20	25
636	1065	2020-05-18	06:54	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	1	f	\N	t	\N	\N	15	10	-10	15	20	30	25	20	0	-5	20	20	30	10
637	1095	2020-05-18	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	0	-5	0	15	20	50	40	5	-5	-5	20	20	30	25
638	1099	2020-05-18	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	3	f	\N	t	\N	\N	25	20	15	35	25	50	55	15	-10	10	25	15	30	45
639	1114	2020-05-18	07:11	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	5	10	0	20	20	40	20	-5	5	25	10	25	45	30
640	1115	2020-05-18	07:18	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	2	f	\N	t	\N	\N	0	-10	20	20	35	70	40	15	0	0	25	25	50	75
641	1130	2020-05-18	07:22	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	0	10	10	5	30	45	40	-10	0	10	20	10	35	35
642	1162	2020-05-18	07:30	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2020-01-12	4	f	\N	t	\N	\N	0	5	0	30	25	15	35	10	-5	10	30	20	25	45
643	1168	2020-05-18	07:38	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	2	f	\N	t	\N	\N	5	0	0	5	20	20	35	10	0	0	5	10	30	50
644	1169	2020-05-18	07:42	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2020-01-12	0	t	\N	t	\N	\N	0	10	5	15	25	25	50	10	-10	5	20	15	40	45
645	1182	2020-05-18	07:50	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	15	f	\N	t	\N	\N	5	5	10	30	35	40	45	5	5	5	35	40	55	55
646	1190	2020-05-18	07:52	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	15	t	\N	t	\N	\N	10	5	10	20	15	25	-5	5	5	-5	15	5	35	30
647	1210	2020-05-18	08:00	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	25	0	10	30	30	30	30	0	0	20	20	20	10	35
648	1221	2020-05-18	08:06	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2020-01-12	3	t	\N	t	\N	\N	15	5	25	50	35	50	65	15	0	25	35	40	35	50
649	1222	2020-05-18	08:10	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2020-01-12	4	t	\N	t	\N	\N	5	5	0	10	15	10	10	5	10	-5	15	15	15	30
650	1239	2020-05-18	08:18	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	14	f	\N	t	\N	\N	5	15	15	15	35	15	35	5	15	5	20	35	50	50
651	1247	2020-05-18	08:23	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	0	5	5	25	25	35	30	-5	20	15	20	20	25	20
652	1276	2020-05-18	08:28	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	0	f	\N	t	\N	\N	10	15	10	35	40	-5	10	-10	10	5	20	5	25	45
653	1299	2020-05-18	08:35	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2020-01-12	14	t	\N	t	\N	\N	-5	0	-10	30	15	35	20	-5	5	20	20	45	40	30
654	1302	2020-05-18	08:42	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	4	f	\N	t	\N	\N	5	10	10	15	30	25	20	5	-5	0	30	25	40	50
655	1312	2020-05-18	08:50	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2020-01-12	2	t	\N	t	\N	\N	5	10	0	25	5	20	10	15	0	0	15	20	15	10
656	1014	2021-04-09	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2021-01-13	15	f	\N	t	\N	\N	5	10	10	20	30	5	5	25	5	0	15	20	30	15
657	1026	2021-04-09	06:48	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2021-01-13	0	f	\N	t	\N	\N	10	-10	0	20	35	10	20	5	5	5	15	15	15	25
658	1031	2021-04-09	06:56	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	20	0	10	20	20	5	25	10	-5	-5	35	25	35	25
659	1043	2021-04-09	07:00	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	0	25	10	15	20	40	40	10	5	0	25	30	30	45
660	1045	2021-04-09	07:06	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	0	10	10	25	30	45	40	0	0	5	25	15	25	40
661	1064	2021-04-09	07:13	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2021-01-13	1	f	\N	t	\N	\N	20	5	20	15	25	15	25	20	15	5	35	15	35	20
662	1072	2021-04-09	07:17	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	10	5	10	30	25	30	30	15	10	-10	20	30	15	10
663	1074	2021-04-09	07:22	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	10	5	5	25	15	50	40	10	10	5	10	10	55	65
664	1122	2021-04-09	07:31	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2021-01-13	1	t	\N	t	\N	\N	5	10	5	20	35	30	15	15	5	5	15	30	30	35
665	1138	2021-04-09	07:36	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	25	-5	0	10	15	20	35	15	5	0	15	15	50	35
666	1148	2021-04-09	07:41	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	5	15	5	20	35	55	25	25	5	5	15	40	25	10
667	1166	2021-04-09	07:52	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	0	5	0	20	25	30	10	0	15	5	10	25	40	25
668	1196	2021-04-09	08:01	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	5	5	0	15	10	25	15	30	5	0	5	10	40	30
669	1228	2021-04-09	08:04	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	-5	0	5	15	15	25	25	0	10	5	25	20	10	15
670	1231	2021-04-09	08:14	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2021-01-13	4	f	\N	t	\N	\N	10	-10	5	25	20	35	45	-5	5	0	25	15	25	25
671	1238	2021-04-09	08:19	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2021-01-13	15	f	\N	t	\N	\N	-5	10	5	10	15	20	30	0	5	0	15	25	45	35
672	1242	2021-04-09	08:26	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2021-01-13	3	f	\N	t	\N	\N	5	5	5	10	20	35	25	15	5	0	10	25	40	35
673	1261	2021-04-09	08:28	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	10	10	10	40	50	55	45	5	10	0	35	20	25	40
674	1263	2021-04-09	08:34	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2021-01-13	3	f	\N	t	\N	\N	-5	20	20	35	40	25	30	10	10	15	30	20	45	45
675	1288	2021-04-09	08:41	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	20	0	0	25	20	60	45	30	0	15	15	15	35	40
676	1331	2021-04-09	08:55	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2021-01-13	3	f	\N	t	\N	\N	5	10	20	20	35	20	20	5	25	15	25	15	35	25
677	1028	2021-04-19	06:43	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	15	f	\N	t	\N	\N	5	10	15	35	35	35	45	5	5	5	5	35	30	25
678	1030	2021-04-19	06:49	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	10	15	10	20	20	45	40	5	25	0	15	10	20	20
679	1036	2021-04-19	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	10	-5	10	5	15	35	40	-10	5	5	15	0	30	10
680	1055	2021-04-19	07:01	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	15	f	\N	t	\N	\N	-5	-5	-5	20	25	60	15	5	10	15	35	20	25	20
681	1060	2021-04-19	07:07	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	1	t	\N	t	\N	\N	-10	5	5	30	25	45	45	5	10	0	30	10	35	25
682	1086	2021-04-19	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	10	5	10	10	30	55	45	5	0	0	25	15	25	35
683	1093	2021-04-19	07:20	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2021-01-13	14	f	\N	t	\N	\N	0	0	40	70	85	45	NR	-5	0	10	25	40	70	65
684	1098	2021-04-19	07:24	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	10	5	10	15	5	15	15	-5	-5	-5	15	30	20	5
685	1112	2021-04-19	07:31	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	5	0	10	10	5	15	15	20	-5	0	15	10	25	30
686	1117	2021-04-19	07:36	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2021-01-13	1	t	\N	t	\N	\N	10	5	5	15	20	25	10	5	10	5	5	15	30	20
687	1126	2021-04-19	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	5	5	5	30	25	15	0	0	5	0	15	10	20	45
688	1143	2021-04-19	07:49	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	4	f	\N	t	\N	\N	15	-10	5	40	40	30	25	10	5	30	35	25	50	35
689	1145	2021-04-19	07:54	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	0	-5	0	20	20	60	40	20	10	5	15	20	30	35
690	1161	2021-04-19	08:02	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	20	0	-10	15	15	30	45	10	-5	5	20	25	25	30
691	1178	2021-04-19	08:08	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	2	f	\N	t	\N	\N	5	25	5	35	20	45	35	5	-10	-10	15	25	45	25
692	1179	2021-04-19	08:13	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	5	-5	5	20	20	30	0	0	15	5	20	35	15	30
693	1185	2021-04-19	08:20	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	14	f	\N	t	\N	\N	0	5	-5	5	5	5	0	0	0	-5	15	10	25	25
694	1191	2021-04-19	08:26	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	-5	10	0	30	15	50	55	5	10	15	15	10	15	0
695	1232	2021-04-19	08:29	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	20	5	0	10	25	25	35	0	-10	-5	20	10	40	10
696	1246	2021-04-19	08:34	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	0	0	5	30	45	50	55	5	20	10	40	25	30	45
697	1256	2021-04-19	08:43	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	-5	10	0	0	10	0	15	5	15	0	20	5	40	15
698	1262	2021-04-19	08:48	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	15	5	5	30	30	45	60	5	-5	10	30	15	30	55
699	1265	2021-04-19	08:54	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	3	f	\N	t	\N	\N	10	5	-5	5	20	15	25	10	5	0	20	15	10	20
700	1272	2021-04-19	09:01	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2021-01-13	15	f	\N	t	\N	\N	10	5	-5	10	5	20	15	10	10	0	0	5	15	15
701	1286	2021-04-19	09:08	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	10	10	0	20	25	10	5	25	20	0	15	20	15	20
702	1301	2021-04-19	09:11	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2021-01-13	4	f	\N	t	\N	\N	5	20	15	20	10	5	0	20	5	5	30	20	5	20
703	1305	2021-04-19	09:16	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	0	-5	20	20	20	20	10	15	10	5	15	35	35	45
704	1021	2021-04-22	06:41	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2021-01-13	0	f	\N	t	\N	\N	15	0	5	15	35	20	30	15	20	0	25	20	40	50
705	1051	2021-04-22	06:47	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	15	f	\N	t	\N	\N	5	10	-5	10	10	25	25	5	10	0	10	10	25	30
706	1061	2021-04-22	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	15	f	\N	t	\N	\N	15	10	20	30	25	45	45	15	0	0	35	25	30	55
707	1107	2021-04-22	07:01	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	1	f	\N	t	\N	\N	0	-5	-5	20	20	65	75	10	5	10	20	15	50	10
708	1124	2021-04-22	07:05	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2021-01-13	2	f	\N	t	\N	\N	10	5	0	5	5	15	25	-5	10	0	0	25	15	25
709	1127	2021-04-22	07:13	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	-5	10	0	25	5	25	5	10	20	5	15	35	25	35
710	1135	2021-04-22	07:18	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2021-01-13	3	f	\N	t	\N	\N	5	5	0	10	15	10	10	15	10	10	20	20	20	25
711	1136	2021-04-22	07:26	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	20	5	10	10	20	25	20	5	15	-5	15	0	25	20
712	1144	2021-04-22	07:28	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	0	0	-5	5	30	20	30	10	0	10	15	25	45	40
713	1170	2021-04-22	07:38	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2021-01-13	0	f	\N	t	\N	\N	15	-5	15	25	45	65	35	5	10	0	15	30	30	45
714	1200	2021-04-22	07:42	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	15	f	\N	t	\N	\N	15	0	5	10	15	55	55	10	0	10	25	25	30	25
715	1215	2021-04-22	07:49	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	5	0	-5	20	25	20	25	-10	-5	0	25	5	25	30
716	1248	2021-04-22	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	0	15	20	10	20	70	60	20	-5	15	25	30	55	45
717	1267	2021-04-22	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	20	10	15	20	30	50	35	5	0	10	20	30	45	15
718	1277	2021-04-22	08:05	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	10	5	-5	10	10	35	35	5	5	5	10	20	10	30
719	1285	2021-04-22	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	4	f	\N	t	\N	\N	25	10	5	40	15	65	65	5	0	10	25	40	75	65
720	1292	2021-04-22	08:16	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	2	f	\N	t	\N	\N	15	15	10	30	20	30	20	5	0	10	10	25	40	45
721	1304	2021-04-22	08:22	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	14	f	\N	t	\N	\N	15	10	10	30	35	45	55	10	10	5	20	25	30	30
722	1310	2021-04-22	08:30	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2021-01-13	1	t	\N	t	\N	\N	5	5	10	10	30	5	15	10	5	10	10	20	25	25
723	1313	2021-04-22	08:35	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	5	-5	-5	15	10	30	25	0	10	0	5	15	20	5
724	1330	2021-04-22	08:42	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	1	t	\N	t	\N	\N	10	5	5	20	30	45	45	-5	-5	15	25	10	35	45
725	1339	2021-04-22	08:48	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2021-01-13	2	f	\N	t	\N	\N	10	10	-5	10	15	15	25	15	0	-5	15	5	20	30
726	1019	2021-04-30	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	5	5	5	25	30	55	55	5	-5	0	15	30	55	45
727	1024	2021-04-30	06:50	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2021-01-13	2	f	\N	t	\N	\N	15	5	5	10	20	20	5	5	5	-5	5	15	20	10
728	1048	2021-04-30	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	-10	25	10	20	30	50	75	10	0	-5	15	20	25	25
729	1153	2021-04-30	07:01	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	10	-10	5	20	25	40	55	15	-10	10	35	15	50	45
730	1195	2021-04-30	07:08	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	10	5	0	10	15	20	30	0	0	0	20	5	40	25
731	1209	2021-04-30	07:12	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	-10	0	5	30	30	65	55	5	15	0	10	25	30	25
732	1226	2021-04-30	07:18	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2021-01-13	4	f	\N	t	\N	\N	10	0	10	20	30	35	35	-5	5	0	20	25	35	35
733	1230	2021-04-30	07:24	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2021-01-13	2	f	\N	t	\N	\N	-10	5	-5	20	30	30	20	0	5	-5	10	10	50	35
734	1236	2021-04-30	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2021-01-13	1	t	\N	t	\N	\N	10	15	10	20	15	35	25	25	10	5	15	20	5	5
735	1283	2021-04-30	07:35	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	0	15	15	45	35	40	55	0	5	0	15	25	45	60
736	1332	2021-04-30	07:41	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	-10	15	0	20	20	25	45	15	0	0	10	20	5	15
737	1338	2021-04-30	07:49	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	10	0	0	15	15	30	35	5	5	-5	10	10	30	30
738	1340	2021-04-30	07:54	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2021-01-13	3	f	\N	t	\N	\N	5	5	0	15	10	20	25	10	5	10	15	20	20	25
739	1018	2021-05-12	06:43	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2021-01-13	14	f	\N	t	\N	\N	5	5	10	20	40	30	65	10	-10	15	30	15	30	45
740	1022	2021-05-12	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	5	10	15	40	30	40	30	5	20	15	30	20	30	35
741	1046	2021-05-12	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	5	20	5	20	25	65	60	15	10	5	20	30	50	35
742	1070	2021-05-12	07:01	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	10	5	15	20	30	35	40	0	0	10	15	30	35	55
743	1089	2021-05-12	07:08	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	10	10	5	20	35	40	30	5	15	5	25	20	25	40
744	1110	2021-05-12	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	10	5	10	25	30	25	25	15	15	-5	15	15	25	30
745	1131	2021-05-12	07:19	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	5	-10	5	10	20	20	5	15	-5	5	10	30	45	50
746	1165	2021-05-12	07:22	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	5	0	20	30	10	75	55	10	5	10	25	25	50	50
747	1177	2021-05-12	07:29	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2021-01-13	14	f	\N	t	\N	\N	5	0	5	20	30	25	5	20	10	5	10	15	40	20
748	1181	2021-05-12	07:35	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	0	10	5	20	25	30	5	-5	5	10	30	50	50	45
749	1206	2021-05-12	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	3	f	\N	t	\N	\N	10	5	5	5	15	35	55	0	15	10	35	15	40	45
750	1219	2021-05-12	07:50	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	15	15	15	10	25	40	30	20	10	15	20	35	40	35
751	1259	2021-05-12	07:56	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	10	25	-5	10	0	40	15	5	10	0	10	5	20	15
752	1270	2021-05-12	07:59	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	14	f	\N	t	\N	\N	20	15	-5	10	45	45	75	10	10	15	20	45	40	40
753	1306	2021-05-12	08:05	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	10	0	0	25	40	70	50	15	-10	10	25	25	45	25
754	1329	2021-05-12	08:11	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2021-01-13	0	f	\N	t	\N	\N	0	5	0	35	15	50	55	15	20	0	15	25	60	40
755	1001	2021-05-17	06:43	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	15	f	\N	t	\N	\N	15	20	10	5	20	25	50	20	-5	-5	25	25	45	30
756	1033	2021-05-17	06:50	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	15	15	5	0	15	35	30	15	20	-10	25	5	20	30
757	1065	2021-05-17	06:56	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	20	10	-10	15	25	30	30	20	0	-5	20	20	35	15
758	1095	2021-05-17	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	0	-5	0	15	20	50	35	5	0	-5	25	20	30	30
759	1114	2021-05-17	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	2	f	\N	t	\N	\N	5	5	0	20	15	45	25	-5	5	25	15	30	45	30
760	1115	2021-05-17	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	0	-5	20	20	35	70	35	15	-5	0	25	30	45	80
761	1130	2021-05-17	07:16	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	0	15	10	-5	30	50	45	-10	0	10	25	10	40	30
762	1162	2021-05-17	07:25	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	0	5	0	30	25	20	40	5	0	10	30	25	30	45
763	1168	2021-05-17	07:32	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2021-01-13	0	f	\N	t	\N	\N	5	0	0	5	20	20	35	10	0	0	5	5	30	45
764	1169	2021-05-17	07:36	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2021-01-13	1	t	\N	t	\N	\N	-5	5	5	15	25	25	45	10	-10	5	20	20	45	50
765	1182	2021-05-17	07:44	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	1	t	\N	t	\N	\N	5	5	10	35	35	40	40	5	0	5	40	40	50	60
766	1190	2021-05-17	07:46	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	10	5	10	20	15	20	0	5	5	-5	15	10	35	35
767	1210	2021-05-17	07:54	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	30	5	10	30	25	35	35	0	0	20	20	15	15	30
768	1221	2021-05-17	07:59	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	15	5	25	50	40	45	70	20	0	25	35	45	40	55
769	1222	2021-05-17	08:05	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	0	5	0	10	15	10	15	10	10	-5	15	15	15	35
770	1239	2021-05-17	08:14	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	10	10	15	10	30	15	40	10	10	5	25	35	50	45
771	1247	2021-05-17	08:18	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	5	0	5	25	25	40	35	-5	15	15	20	20	20	20
772	1276	2021-05-17	08:23	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	5	15	5	35	40	-5	10	-10	10	5	20	-5	20	50
773	1302	2021-05-17	08:32	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2021-01-13	4	f	\N	t	\N	\N	5	10	10	15	30	20	20	0	-5	0	30	25	45	55
774	1312	2021-05-17	08:38	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	5	10	5	30	5	15	15	10	5	0	15	20	10	10
775	1035	2021-05-24	06:44	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	15	20	10	30	20	40	35	15	30	0	20	10	35	25
776	1062	2021-05-24	06:46	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2021-01-13	1	t	\N	t	\N	\N	10	10	5	30	35	45	55	25	0	5	20	25	35	30
777	1096	2021-05-24	06:54	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	10	5	0	30	25	40	35	10	0	20	30	15	40	45
778	1108	2021-05-24	06:59	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	0	-10	15	20	20	10	20	0	5	20	25	30	10	25
779	1109	2021-05-24	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	-10	0	5	20	40	55	30	5	-10	0	20	20	45	45
780	1128	2021-05-24	07:11	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	-5	15	10	5	25	30	30	20	5	5	5	10	45	40
781	1184	2021-05-24	07:20	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2021-01-13	3	f	\N	t	\N	\N	5	-10	-5	15	25	45	40	30	20	0	5	25	20	5
782	1204	2021-05-24	07:23	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	15	-10	5	15	30	15	40	15	10	0	30	15	40	70
783	1227	2021-05-24	07:32	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2021-01-13	2	f	\N	t	\N	\N	0	10	5	5	0	10	5	-5	10	10	10	5	30	50
784	1275	2021-05-24	07:37	annual	Prairie Sound Mobile Testing	M DAHL	Arthur	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	5	-10	0	5	20	30	10	15	15	5	15	-5	30	40
785	1281	2021-05-24	07:44	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2021-01-13	0	t	\N	t	\N	\N	0	15	10	10	25	35	35	-5	20	30	15	30	75	55
786	1300	2021-05-24	07:49	annual	Prairie Sound Mobile Testing	M DAHL	Arthur	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	10	20	15	15	30	45	40	15	5	20	15	30	35	30
787	1002	2021-05-27	06:43	annual	Prairie Sound Mobile Testing	M DAHL	Battle Creek	OTO-5531	2021-01-13	14	t	\N	t	\N	\N	0	-10	-10	20	30	5	0	15	10	15	15	30	30	35
788	1020	2021-05-27	06:48	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	10	5	5	30	10	40	20	5	10	0	15	20	20	10
789	1039	2021-05-27	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	15	5	25	30	30	50	30	10	0	10	35	30	55	65
790	1063	2021-05-27	07:01	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2021-01-13	3	t	\N	t	\N	\N	15	5	0	10	25	45	60	25	0	10	30	30	30	20
791	1077	2021-05-27	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	-5	-5	10	10	35	65	55	-5	10	15	25	30	15	35
792	1205	2021-05-27	07:10	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2021-01-13	15	t	\N	t	\N	\N	15	5	0	20	30	55	45	-5	5	0	25	35	50	50
793	1229	2021-05-27	07:17	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2021-01-13	0	f	\N	t	\N	\N	0	-10	5	25	25	30	50	-10	20	-5	15	25	10	25
794	1244	2021-05-27	07:25	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2021-01-13	2	t	\N	t	\N	\N	15	5	0	10	10	25	30	10	15	-5	10	10	35	-10
795	1294	2021-05-27	07:28	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2021-01-13	4	t	\N	t	\N	\N	-10	15	10	15	25	5	20	5	10	15	25	50	60	45
796	1315	2021-05-27	07:35	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2021-01-13	4	f	\N	t	\N	\N	5	5	15	15	15	60	55	10	0	0	15	5	20	30
797	1014	2022-04-11	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	0	10	10	25	25	0	10	25	10	0	10	20	35	15
798	1026	2022-04-11	06:47	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	10	-10	0	15	35	15	15	5	0	5	10	10	15	30
799	1031	2022-04-11	06:56	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2022-01-14	3	f	\N	t	\N	\N	20	-5	10	20	20	10	30	15	-5	-5	30	20	40	20
800	1043	2022-04-11	06:59	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	0	30	10	20	25	40	45	10	0	0	25	25	35	45
801	1045	2022-04-11	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	0	15	10	25	35	50	45	-5	0	5	25	15	25	45
802	1064	2022-04-11	07:11	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	20	5	20	15	25	10	20	20	15	10	35	15	40	20
803	1072	2022-04-11	07:16	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2022-01-14	3	f	\N	t	\N	\N	10	5	10	30	25	35	25	15	5	-10	20	30	20	10
804	1074	2022-04-11	07:23	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2022-01-14	2	f	\N	t	\N	\N	10	5	5	25	20	50	40	10	10	10	10	15	60	60
805	1101	2022-04-11	07:28	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	0	15	-5	0	20	20	25	10	10	0	15	5	-10	0
806	1122	2022-04-11	07:36	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	5	10	0	15	35	35	20	15	0	5	15	25	30	40
807	1138	2022-04-11	07:42	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	25	-5	0	10	25	15	35	10	5	0	15	15	45	35
808	1148	2022-04-11	07:47	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	5	15	5	20	35	60	25	30	0	5	15	40	25	15
809	1158	2022-04-11	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	24	f	\N	t	\N	\N	15	10	-5	0	10	5	0	5	5	0	0	5	5	5
810	1166	2022-04-11	08:00	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	0	10	-10	20	25	30	15	0	20	10	15	25	45	25
811	1196	2022-04-11	08:05	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	10	5	0	15	15	25	15	30	5	0	5	10	45	25
812	1228	2022-04-11	08:14	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2022-01-14	3	f	\N	t	\N	\N	-5	0	5	20	25	30	25	-5	10	5	25	20	10	10
813	1231	2022-04-11	08:18	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	14	f	\N	t	\N	\N	5	-10	5	25	20	30	40	-5	0	0	25	15	30	25
814	1242	2022-04-11	08:23	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2022-01-14	1	f	\N	t	\N	\N	5	5	5	20	20	40	25	20	5	0	10	25	45	40
815	1251	2022-04-11	08:31	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	2	f	\N	t	\N	\N	10	5	5	30	10	50	40	20	-5	20	35	30	40	45
816	1261	2022-04-11	08:36	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	15	10	10	40	50	55	50	10	5	0	35	15	30	35
817	1263	2022-04-11	08:40	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	-5	20	20	35	40	30	30	5	10	15	30	25	40	50
818	1288	2022-04-11	08:50	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	25	0	0	30	30	60	50	30	-5	15	20	15	35	40
819	1297	2022-04-11	08:53	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2022-01-14	14	f	\N	t	\N	\N	5	10	-5	5	5	5	10	5	10	-5	5	15	25	25
820	1303	2022-04-11	09:01	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2022-01-14	15	f	\N	t	\N	\N	5	15	5	30	25	45	45	5	5	10	20	15	30	50
821	1331	2022-04-11	09:05	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	5	10	20	20	35	15	20	5	30	15	30	15	40	25
822	1341	2022-04-11	09:14	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	5	-5	10	10	25	25	30	15	5	5	25	35	50	35
823	1028	2022-04-18	06:40	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	5	15	15	35	35	30	45	5	5	5	0	35	30	30
824	1030	2022-04-18	06:46	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	15	20	10	20	20	45	45	5	25	0	20	10	25	25
825	1036	2022-04-18	06:54	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	10	-5	10	5	15	30	40	-10	10	5	15	5	25	10
826	1055	2022-04-18	07:00	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	-10	-5	-5	15	25	60	10	10	15	15	35	20	25	20
827	1060	2022-04-18	07:04	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	-10	10	5	30	25	40	45	10	10	0	30	15	35	20
828	1086	2022-04-18	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	10	5	10	10	30	55	40	0	0	0	25	15	25	35
829	1093	2022-04-18	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	0	0	40	70	90	50	NR	0	0	10	25	50	75	70
830	1098	2022-04-18	07:23	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	10	5	5	15	5	15	10	-5	-5	-5	10	30	15	5
831	1112	2022-04-18	07:31	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	5	5	10	15	5	15	20	20	-10	0	15	20	25	35
832	1117	2022-04-18	07:37	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	10	5	5	15	20	25	10	5	5	5	5	20	35	25
833	1126	2022-04-18	07:44	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	5	5	5	25	25	20	0	5	5	0	15	10	20	50
834	1143	2022-04-18	07:50	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	20	-10	5	40	40	35	20	10	5	30	35	30	55	35
835	1145	2022-04-18	07:52	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	5	0	5	30	25	60	45	20	10	5	15	25	35	40
836	1161	2022-04-18	08:02	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	25	0	-10	15	20	30	50	10	-5	10	30	30	30	30
837	1178	2022-04-18	08:07	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2022-01-14	2	f	\N	t	\N	\N	5	20	5	35	20	45	40	5	-10	-10	10	25	50	20
838	1179	2022-04-18	08:12	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	10	-10	10	25	20	25	5	-5	20	5	20	40	15	30
839	1185	2022-04-18	08:18	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	-5	10	-5	5	5	0	5	5	-5	-5	15	10	25	25
840	1191	2022-04-18	08:23	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	-5	10	0	30	15	55	55	5	5	10	15	10	10	5
841	1213	2022-04-18	08:31	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	24	f	\N	t	\N	\N	0	5	5	0	0	5	0	5	5	-5	5	10	15	10
842	1245	2022-04-18	08:36	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	0	0	5	15	15	25	30	10	0	-5	5	20	30	30
843	1246	2022-04-18	08:43	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	0	-5	5	25	45	50	55	5	15	10	40	25	30	50
844	1256	2022-04-18	08:46	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	0	10	0	0	10	5	10	5	15	0	25	5	35	20
845	1265	2022-04-18	08:54	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	10	10	0	10	20	20	25	10	5	0	15	10	5	25
846	1272	2022-04-18	09:02	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	5	10	-5	10	5	25	20	10	10	0	0	5	10	10
847	1286	2022-04-18	09:07	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	1	f	\N	t	\N	\N	15	10	0	20	25	5	10	20	20	0	15	25	20	20
848	1301	2022-04-18	09:11	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	5	15	15	20	10	10	5	20	10	5	30	20	5	25
849	1305	2022-04-18	09:16	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	5	0	20	15	20	20	10	15	10	5	10	35	40	50
850	1021	2022-04-21	06:40	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	10	0	5	15	35	25	35	10	15	5	25	25	40	50
851	1051	2022-04-21	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	5	15	0	15	10	30	25	5	10	0	10	10	25	30
852	1061	2022-04-21	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2022-01-14	15	f	\N	t	\N	\N	15	10	20	30	25	50	50	15	0	0	35	25	35	60
853	1085	2022-04-21	07:01	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	-5	-5	10	15	30	10	-10	-5	10	10	15	15	40	35
854	1107	2022-04-21	07:04	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	0	-10	-5	20	20	70	70	15	5	10	25	25	50	15
855	1124	2022-04-21	07:13	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	15	5	0	5	5	10	20	0	10	0	5	30	10	25
856	1127	2022-04-21	07:20	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2022-01-14	3	f	\N	t	\N	\N	-10	10	0	30	5	25	10	15	20	5	15	40	20	40
857	1135	2022-04-21	07:24	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	10	0	0	10	20	5	5	10	10	10	15	20	15	25
858	1136	2022-04-21	07:30	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2022-01-14	0	f	\N	t	\N	\N	25	5	10	10	20	30	20	0	15	-5	15	10	30	25
859	1144	2022-04-21	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2022-01-14	15	f	\N	t	\N	\N	0	0	-5	0	30	20	30	5	-5	10	15	25	50	45
860	1170	2022-04-21	07:44	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2022-01-14	2	f	\N	t	\N	\N	15	-10	15	25	45	65	35	5	10	0	15	30	35	45
861	1174	2022-04-21	07:46	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2022-01-14	15	f	\N	t	\N	\N	10	10	5	15	15	15	15	10	5	-5	15	10	15	10
862	1200	2022-04-21	07:56	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	15	-5	0	10	15	60	60	15	0	10	25	25	35	25
863	1215	2022-04-21	08:02	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	0	0	0	20	30	20	20	-10	-5	0	25	10	20	35
864	1267	2022-04-21	08:04	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	20	10	15	20	30	55	40	5	0	5	20	30	45	10
865	1277	2022-04-21	08:12	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	15	10	-5	10	10	35	30	0	5	0	10	15	15	30
866	1285	2022-04-21	08:18	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	25	5	5	40	15	70	60	5	0	10	25	45	70	70
867	1292	2022-04-21	08:22	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2022-01-14	2	f	\N	t	\N	\N	15	10	10	35	35	35	25	0	0	15	10	25	45	50
868	1304	2022-04-21	08:29	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2022-01-14	15	f	\N	t	\N	\N	20	5	10	30	35	50	60	10	15	5	25	25	35	25
869	1310	2022-04-21	08:34	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	5	0	10	5	30	10	15	10	10	10	10	20	30	25
870	1313	2022-04-21	08:44	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	5	-5	-5	15	10	30	30	0	10	0	5	15	25	10
871	1321	2022-04-21	08:47	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2022-01-14	14	f	\N	t	\N	\N	5	5	-5	5	10	20	15	5	0	-5	5	5	25	30
872	1330	2022-04-21	08:56	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	10	5	5	15	30	45	50	-5	-5	15	25	5	40	50
873	1343	2022-04-21	09:01	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2022-01-14	14	f	\N	t	\N	\N	5	10	0	10	15	15	10	0	5	5	20	25	20	25
874	1019	2022-05-02	06:40	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	10	5	5	25	30	60	55	5	0	0	15	30	50	50
875	1024	2022-05-02	06:47	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	10	10	5	10	20	20	5	5	5	-5	5	25	25	10
876	1048	2022-05-02	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	-10	30	10	20	30	50	70	15	0	-5	15	20	25	30
877	1147	2022-05-02	07:02	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	20	15	15	20	10	15	0	15	-5	5	-5	10	5	10
878	1150	2022-05-02	07:07	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	20	5	0	25	10	50	55	-10	0	-5	10	20	35	35
879	1153	2022-05-02	07:12	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	15	-5	5	20	25	40	55	15	-5	10	40	20	50	45
880	1187	2022-05-02	07:18	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	5	5	15	5	35	55	30	0	-5	5	10	35	55	70
881	1195	2022-05-02	07:24	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	10	5	5	10	20	15	30	5	5	0	25	5	45	20
882	1209	2022-05-02	07:31	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	-10	0	5	30	30	65	60	5	15	0	10	25	35	30
883	1226	2022-05-02	07:36	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	10	0	10	20	30	40	40	-5	10	10	20	25	35	30
884	1230	2022-05-02	07:42	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	-10	0	-5	25	30	30	20	0	5	-5	10	20	50	35
885	1236	2022-05-02	07:48	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	15	20	10	20	15	40	20	25	5	5	25	20	5	5
886	1332	2022-05-02	07:55	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2022-01-14	2	f	\N	t	\N	\N	-10	15	-5	20	15	30	45	15	-5	0	10	25	5	10
887	1340	2022-05-02	08:00	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	5	5	0	15	10	15	30	10	5	10	15	15	25	30
888	1161	2022-05-12	06:40	retest	Prairie Sound Mobile Testing	M DAHL	Clinic	GSI-18114	2022-01-14	15	f	\N	t	\N	\N	25	0	-10	15	20	30	50	5	-5	5	25	20	30	30
889	1022	2022-05-13	06:44	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	0	10	15	40	35	45	35	0	15	15	30	20	35	40
890	1023	2022-05-13	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	2	f	\N	t	\N	\N	5	5	10	25	35	45	35	15	-5	10	35	35	45	45
891	1046	2022-05-13	06:53	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2022-01-14	0	f	\N	t	\N	\N	5	15	5	20	30	70	65	15	10	5	20	30	50	40
892	1070	2022-05-13	06:58	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	10	5	15	20	35	30	45	0	0	10	15	30	35	60
893	1089	2022-05-13	07:06	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	10	10	5	25	35	35	30	5	20	5	25	20	25	35
894	1110	2022-05-13	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	15	0	10	30	30	20	25	15	15	-5	15	20	30	30
895	1131	2022-05-13	07:17	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	5	-10	10	10	25	25	5	15	-5	5	10	30	50	55
896	1165	2022-05-13	07:24	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	0	0	20	30	10	75	55	15	0	15	25	25	45	50
897	1177	2022-05-13	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	5	0	5	20	30	30	5	20	5	5	10	20	35	20
898	1181	2022-05-13	07:37	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	-5	10	5	20	20	30	10	-10	5	10	30	55	55	45
899	1206	2022-05-13	07:44	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	10	5	5	10	15	35	55	0	15	10	35	20	40	40
900	1219	2022-05-13	07:46	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2022-01-14	14	f	\N	t	\N	\N	10	20	15	15	25	45	30	20	10	15	20	40	45	30
901	1259	2022-05-13	07:56	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	10	25	0	10	0	40	20	10	5	0	15	10	15	20
902	1270	2022-05-13	08:01	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	15	15	0	10	50	45	70	10	15	15	20	45	40	45
903	1306	2022-05-13	08:06	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	15	0	0	25	40	75	55	10	-5	10	25	30	40	25
904	1329	2022-05-13	08:10	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	0	5	0	30	15	50	50	15	20	0	15	25	65	45
905	1001	2022-05-18	06:41	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2022-01-14	1	f	\N	t	\N	\N	10	15	10	5	20	25	55	20	-5	-5	25	25	40	30
906	1033	2022-05-18	06:50	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	15	10	5	0	20	40	30	10	25	-10	25	10	20	35
907	1065	2022-05-18	06:53	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	15	10	-10	10	25	30	25	20	5	-5	20	25	35	10
908	1095	2022-05-18	07:00	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	-5	-10	0	15	25	50	40	5	0	-5	25	15	30	30
909	1099	2022-05-18	07:05	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	25	15	15	30	20	55	60	15	-5	15	25	15	35	50
910	1114	2022-05-18	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	3	f	\N	t	\N	\N	10	5	0	20	15	40	20	-5	5	25	15	25	40	30
911	1115	2022-05-18	07:20	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	-5	-5	20	15	35	70	30	15	0	0	25	40	40	75
912	1130	2022-05-18	07:25	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2022-01-14	3	f	\N	t	\N	\N	5	10	10	0	30	55	50	-10	0	10	25	5	35	25
913	1162	2022-05-18	07:30	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	0	10	0	35	30	15	35	5	5	10	25	25	35	50
914	1168	2022-05-18	07:35	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	0	0	0	5	20	25	35	10	0	0	5	10	30	50
915	1169	2022-05-18	07:42	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	0	0	5	15	25	25	50	5	-10	5	25	20	50	50
916	1182	2022-05-18	07:48	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	10	5	10	40	35	45	40	5	-5	5	40	40	50	60
917	1190	2022-05-18	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	1	f	\N	t	\N	\N	10	5	10	20	20	25	0	0	5	-10	15	5	30	40
918	1221	2022-05-18	08:02	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	3	f	\N	t	\N	\N	20	10	25	50	40	50	75	20	0	25	35	45	40	60
919	1222	2022-05-18	08:07	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2022-01-14	3	f	\N	t	\N	\N	0	5	0	10	15	15	20	15	10	-5	15	20	15	40
920	1239	2022-05-18	08:13	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	10	10	15	15	30	10	35	10	15	5	25	40	45	45
921	1247	2022-05-18	08:16	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	5	5	5	30	25	40	35	-5	10	15	20	20	25	20
922	1276	2022-05-18	08:25	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2022-01-14	15	t	\N	t	\N	\N	5	10	5	35	40	-5	15	-10	5	-5	10	20	25	55
923	1302	2022-05-18	08:30	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2022-01-14	1	f	\N	t	\N	\N	0	10	10	15	30	25	20	0	-5	0	30	25	50	55
924	1312	2022-05-18	08:36	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	0	10	5	30	5	10	15	10	5	0	15	25	10	15
925	1035	2022-05-23	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	15	15	10	30	20	40	35	10	30	5	20	15	30	30
926	1062	2022-05-23	06:48	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	15	15	5	25	35	50	60	25	5	5	25	25	40	30
927	1096	2022-05-23	06:53	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	5	0	0	30	25	40	35	10	0	15	30	15	45	45
928	1108	2022-05-23	07:02	annual	Prairie Sound Mobile Testing	M DAHL	Arthur	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	-5	-5	15	20	15	15	25	0	5	20	25	30	5	30
929	1109	2022-05-23	07:07	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	-10	-5	5	15	40	55	30	5	-10	5	20	20	45	50
930	1128	2022-05-23	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	-5	15	10	5	25	30	35	20	10	5	10	15	45	45
931	1184	2022-05-23	07:16	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	5	-10	-5	15	25	50	45	30	25	0	10	25	25	10
932	1202	2022-05-23	07:26	annual	Prairie Sound Mobile Testing	M DAHL	Arthur	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	15	0	-10	20	30	40	45	-10	0	5	25	40	40	50
933	1204	2022-05-23	07:31	annual	Prairie Sound Mobile Testing	M DAHL	Arthur	OTO-5531	2022-01-14	4	f	\N	t	\N	\N	10	-10	5	15	35	20	35	15	15	0	30	15	40	70
934	1227	2022-05-23	07:35	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2022-01-14	14	f	\N	t	\N	\N	5	15	10	5	10	15	5	-10	10	10	10	5	35	45
935	1275	2022-05-23	07:43	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	5	-10	0	15	20	35	5	15	15	-5	15	15	35	40
936	1281	2022-05-23	07:46	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2022-01-14	14	f	\N	t	\N	\N	0	10	10	10	25	30	30	-5	15	30	15	30	75	55
937	1300	2022-05-23	07:55	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	15	20	15	25	30	40	45	20	5	20	15	30	40	25
938	1002	2022-05-30	06:40	annual	Prairie Sound Mobile Testing	M DAHL	Battle Creek	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	0	-5	-10	20	40	10	5	15	15	15	20	30	35	35
939	1020	2022-05-30	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2022-01-14	1	f	\N	t	\N	\N	10	5	5	25	10	40	25	5	10	0	15	20	15	5
940	1039	2022-05-30	06:56	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	10	5	25	30	35	55	35	10	0	10	35	25	55	65
941	1063	2022-05-30	07:00	annual	Prairie Sound Mobile Testing	M DAHL	Battle Creek	OTO-5531	2022-01-14	4	t	\N	t	\N	\N	15	5	0	10	25	40	55	25	0	10	30	25	35	25
942	1077	2022-05-30	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2022-01-14	14	t	\N	t	\N	\N	-5	-5	10	15	40	70	55	0	10	10	25	30	15	40
943	1205	2022-05-30	07:13	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2022-01-14	1	t	\N	t	\N	\N	20	5	0	20	30	60	45	-5	5	0	25	35	45	50
944	1229	2022-05-30	07:17	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2022-01-14	2	t	\N	t	\N	\N	0	-10	5	25	30	35	55	-5	20	-5	15	25	10	30
945	1294	2022-05-30	07:26	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2022-01-14	3	t	\N	t	\N	\N	-10	15	10	15	25	0	15	5	5	15	25	50	65	45
946	1315	2022-05-30	07:31	annual	Prairie Sound Mobile Testing	M DAHL	Battle Creek	OTO-5531	2022-01-14	0	t	\N	t	\N	\N	5	5	15	10	15	60	55	10	5	0	15	5	20	35
947	1014	2023-04-10	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	0	15	10	25	30	-5	10	25	10	10	10	20	40	15
948	1026	2023-04-10	06:47	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2023-01-15	14	t	\N	t	\N	\N	10	-10	0	15	35	15	15	5	-5	5	10	15	15	30
949	1031	2023-04-10	06:54	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	1	f	\N	t	\N	\N	20	-5	10	25	20	10	25	15	-10	5	30	25	40	20
950	1043	2023-04-10	06:59	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2023-01-15	14	f	\N	t	\N	\N	0	30	10	25	25	40	50	15	5	0	30	30	35	50
951	1045	2023-04-10	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	0	15	5	25	30	50	40	-5	5	5	25	20	30	50
952	1064	2023-04-10	07:10	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	20	5	20	15	25	5	20	15	10	10	35	15	45	25
953	1072	2023-04-10	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	15	f	\N	t	\N	\N	15	5	10	30	25	40	25	15	5	-10	20	30	25	10
954	1074	2023-04-10	07:26	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	10	0	5	20	20	50	35	5	10	10	10	15	65	60
955	1101	2023-04-10	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	-5	10	-5	0	20	20	25	5	10	0	15	5	-10	0
956	1118	2023-04-10	07:38	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2023-01-15	16	f	\N	t	\N	\N	15	0	5	10	10	15	15	0	5	0	5	10	5	5
957	1122	2023-04-10	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	5	10	5	20	40	40	25	15	-5	10	15	30	30	35
958	1138	2023-04-10	07:47	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	14	f	\N	t	\N	\N	25	-10	-5	10	25	10	40	10	0	0	15	15	40	35
959	1146	2023-04-10	07:54	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2023-01-15	4	t	\N	t	\N	\N	5	10	-5	30	15	35	30	0	10	5	25	30	50	30
960	1148	2023-04-10	07:58	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	10	20	10	20	35	65	30	30	0	5	15	40	20	10
961	1158	2023-04-10	08:05	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	15	10	-5	0	10	5	5	5	5	0	0	5	10	0
962	1166	2023-04-10	08:14	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	-5	15	-10	25	30	25	20	0	15	10	15	25	45	25
963	1175	2023-04-10	08:20	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	24	t	\N	t	\N	\N	10	5	0	10	5	45	40	10	5	0	10	15	35	35
964	1196	2023-04-10	08:23	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	0	t	\N	t	\N	\N	10	5	0	15	25	25	15	30	5	0	15	10	45	25
965	1228	2023-04-10	08:29	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2023-01-15	0	t	\N	t	\N	\N	0	0	5	15	25	30	20	-5	10	5	25	20	15	15
966	1231	2023-04-10	08:37	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	5	-10	5	25	20	25	45	-10	5	0	25	20	35	30
967	1238	2023-04-10	08:43	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	14	f	\N	t	\N	\N	-10	10	5	10	15	20	30	-5	5	0	10	25	45	40
968	1242	2023-04-10	08:50	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	5	5	10	20	20	40	30	15	5	0	15	25	50	45
969	1251	2023-04-10	08:56	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	10	5	5	30	10	45	35	20	-5	20	35	30	40	40
970	1261	2023-04-10	08:59	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	10	10	10	40	55	60	50	10	0	0	35	15	30	35
971	1263	2023-04-10	09:07	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	4	f	\N	t	\N	\N	-10	20	20	35	45	30	35	5	10	20	30	25	45	55
972	1288	2023-04-10	09:14	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	25	5	0	25	30	65	50	30	-5	15	20	15	35	35
973	1297	2023-04-10	09:20	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2023-01-15	15	f	\N	t	\N	\N	0	5	-5	10	5	10	15	10	5	-5	10	15	30	30
974	1303	2023-04-10	09:25	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	5	20	5	35	25	45	50	5	5	10	20	20	30	55
975	1331	2023-04-10	09:31	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2023-01-15	4	t	\N	t	\N	\N	5	10	20	20	40	15	15	5	30	15	35	15	40	30
976	1341	2023-04-10	09:38	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	5	-5	10	10	30	30	30	15	5	5	25	35	50	40
977	1028	2023-04-18	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	1	f	\N	t	\N	\N	0	20	15	35	40	30	40	5	10	10	0	40	35	30
978	1030	2023-04-18	06:47	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	20	20	10	20	20	40	50	5	25	5	20	10	30	20
979	1036	2023-04-18	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	15	f	\N	t	\N	\N	5	-10	10	5	20	35	40	-10	10	5	15	5	30	15
980	1055	2023-04-18	06:59	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	-10	-5	-5	15	25	65	15	10	20	15	25	20	30	20
981	1060	2023-04-18	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	-10	10	5	30	30	45	50	10	10	0	35	15	40	20
982	1078	2023-04-18	07:10	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	14	f	\N	t	\N	\N	5	5	5	20	15	35	40	5	5	0	10	20	25	20
983	1086	2023-04-18	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	10	0	10	10	30	50	35	0	0	0	30	15	30	35
984	1093	2023-04-18	07:22	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	0	0	40	70	90	45	NR	0	5	5	25	50	75	75
985	1112	2023-04-18	07:28	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	4	t	\N	t	\N	\N	0	5	10	15	0	15	25	25	-5	0	20	25	30	40
986	1117	2023-04-18	07:36	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	1	f	\N	t	\N	\N	15	5	5	20	20	30	10	10	5	5	5	20	30	30
987	1126	2023-04-18	07:43	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	10	0	5	25	30	25	-5	5	5	0	20	10	25	55
988	1143	2023-04-18	07:49	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	20	-10	5	40	45	40	20	10	10	30	35	30	60	30
989	1145	2023-04-18	07:56	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	0	t	\N	t	\N	\N	0	0	5	30	25	60	45	25	15	5	15	25	35	40
990	1155	2023-04-18	07:59	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	5	10	5	10	15	20	20	5	5	5	20	10	35	35
991	1161	2023-04-18	08:04	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	4	f	\N	t	\N	\N	30	-5	-10	15	20	35	55	15	-5	5	30	20	35	35
992	1178	2023-04-18	08:12	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	10	20	5	35	15	45	45	0	-10	-10	10	30	55	25
993	1179	2023-04-18	08:18	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	10	-10	10	25	20	25	5	-5	20	5	20	40	10	35
994	1185	2023-04-18	08:22	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	4	t	\N	t	\N	\N	-5	5	-5	5	0	-5	5	0	-5	-5	15	10	25	25
995	1191	2023-04-18	08:30	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	3	f	\N	t	\N	\N	0	15	0	30	10	55	55	0	5	10	15	10	15	10
996	1232	2023-04-18	08:36	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	25	0	0	10	25	25	35	0	-10	-5	30	10	40	10
997	1237	2023-04-18	08:43	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	24	t	\N	t	\N	\N	5	5	0	10	10	20	25	10	5	-5	10	10	20	15
998	1245	2023-04-18	08:46	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	4	f	\N	t	\N	\N	0	0	5	15	25	20	35	15	0	-5	5	15	35	30
999	1246	2023-04-18	08:56	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	-5	-10	5	25	45	50	55	0	20	10	50	25	35	55
1000	1256	2023-04-18	09:01	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2023-01-15	4	t	\N	t	\N	\N	-5	10	0	0	10	5	15	5	15	5	30	5	35	15
1001	1262	2023-04-18	09:08	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	15	5	5	30	30	45	60	0	-10	15	35	15	35	50
1002	1265	2023-04-18	09:10	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	4	f	\N	t	\N	\N	15	15	0	10	20	25	25	10	5	0	20	10	10	25
1003	1272	2023-04-18	09:16	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	0	5	-5	15	5	20	25	5	10	0	0	10	15	10
1004	1286	2023-04-18	09:23	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	20	10	0	20	25	0	5	25	20	0	20	25	20	25
1005	1301	2023-04-18	09:29	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2023-01-15	3	f	\N	t	\N	\N	5	15	15	20	15	10	5	15	15	5	30	25	5	30
1006	1305	2023-04-18	09:37	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	5	-5	20	15	30	20	10	20	15	5	15	35	40	50
1007	1009	2023-04-25	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	10	10	0	15	10	20	15	15	10	0	10	15	30	35
1008	1021	2023-04-25	06:48	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	5	5	5	20	35	30	35	10	20	5	20	25	45	55
1009	1051	2023-04-25	06:54	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	10	10	-5	15	10	35	25	10	10	0	20	10	25	30
1010	1061	2023-04-25	07:01	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	10	5	20	30	25	50	55	20	0	0	35	30	40	65
1011	1124	2023-04-25	07:04	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	20	10	5	5	10	10	15	5	10	0	5	25	10	20
1012	1127	2023-04-25	07:10	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	15	f	\N	t	\N	\N	-10	10	0	30	15	20	15	15	20	5	15	40	20	45
1013	1135	2023-04-25	07:16	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2023-01-15	0	t	\N	t	\N	\N	10	5	0	10	25	5	10	10	5	10	15	20	20	25
1014	1136	2023-04-25	07:22	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	20	5	10	10	20	35	20	0	15	-5	15	10	35	20
1015	1144	2023-04-25	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	5	-5	-5	0	30	25	35	0	-10	10	10	25	55	40
1016	1170	2023-04-25	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	14	t	\N	t	\N	\N	15	-10	15	25	40	70	40	5	10	0	15	35	40	50
1017	1174	2023-04-25	07:40	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	10	10	10	15	15	20	20	10	5	-5	20	10	10	10
1018	1200	2023-04-25	07:48	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	10	-5	0	10	25	65	60	15	5	5	25	25	35	30
1019	1248	2023-04-25	07:54	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	0	15	20	10	15	70	60	20	-5	15	20	30	55	50
1020	1267	2023-04-25	07:59	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	15	5	15	20	35	50	40	5	-5	5	25	30	40	15
1021	1277	2023-04-25	08:05	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	14	t	\N	t	\N	\N	15	5	-5	10	10	40	25	5	0	0	10	20	10	25
1022	1285	2023-04-25	08:14	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	25	5	5	40	25	70	65	5	5	10	25	45	75	75
1023	1292	2023-04-25	08:19	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2023-01-15	3	f	\N	t	\N	\N	20	10	10	35	35	35	30	0	5	15	10	35	50	55
1024	1304	2023-04-25	08:26	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	25	10	10	35	40	50	60	15	10	5	25	25	30	20
1025	1310	2023-04-25	08:29	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	0	-5	10	10	30	15	15	5	10	10	10	20	35	20
1026	1313	2023-04-25	08:34	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	5	-5	-5	15	15	35	25	0	10	0	5	15	25	15
1027	1330	2023-04-25	08:40	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	15	5	5	15	30	45	50	-5	0	15	25	5	45	55
1028	1339	2023-04-25	08:50	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2023-01-15	3	f	\N	t	\N	\N	10	5	-5	10	20	20	30	15	5	-5	10	5	25	30
1029	1343	2023-04-25	08:53	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	5	10	0	10	20	15	5	0	5	5	20	30	15	30
1030	1004	2023-05-02	06:44	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	14	f	\N	t	\N	\N	0	10	20	30	25	35	35	15	10	10	20	25	55	55
1031	1019	2023-05-02	06:49	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2023-01-15	15	f	\N	t	\N	\N	10	5	5	25	30	55	60	5	0	0	15	30	50	55
1032	1024	2023-05-02	06:55	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	10	15	5	10	20	15	5	5	0	-5	5	25	25	5
1033	1048	2023-05-02	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	-10	30	10	20	30	50	70	15	5	-5	15	20	25	25
1034	1098	2023-05-02	07:05	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2023-01-15	15	f	\N	t	\N	\N	15	0	5	25	5	10	15	0	-10	-5	15	40	20	10
1035	1137	2023-05-02	07:12	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2023-01-15	16	f	\N	t	\N	\N	0	10	0	15	15	25	20	10	10	0	15	10	20	20
1036	1147	2023-05-02	07:18	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	4	t	\N	t	\N	\N	20	15	15	20	10	20	-5	20	-5	5	-5	15	10	15
1037	1150	2023-05-02	07:23	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	25	0	5	25	10	50	55	-10	-5	-5	10	20	35	35
1038	1153	2023-05-02	07:31	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	15	-10	5	15	25	45	55	15	-10	10	40	20	50	45
1039	1187	2023-05-02	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	3	f	\N	t	\N	\N	0	5	15	5	40	60	30	5	-10	5	10	30	60	70
1040	1195	2023-05-02	07:44	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	10	5	5	10	20	10	30	0	5	0	30	5	45	20
1041	1209	2023-05-02	07:47	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	-10	5	5	30	30	70	65	5	15	5	10	25	35	30
1042	1226	2023-05-02	07:55	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	5	0	10	25	30	45	45	-5	10	10	15	25	40	30
1043	1230	2023-05-02	07:59	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2023-01-15	14	t	\N	t	\N	\N	-10	0	-5	20	25	25	15	-5	10	-5	10	20	45	40
1044	1236	2023-05-02	08:08	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	10	15	10	20	15	35	25	25	10	5	25	20	10	0
1045	1332	2023-05-02	08:10	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	-10	10	0	25	15	35	40	15	-5	5	10	25	0	10
1046	1338	2023-05-02	08:17	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	5	0	0	20	15	30	35	5	5	-5	10	10	35	35
1047	1340	2023-05-02	08:24	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	10	5	0	15	10	15	35	10	0	10	20	20	20	30
1048	1022	2023-05-15	06:40	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	-5	10	15	40	25	45	40	0	15	15	30	25	40	40
1049	1023	2023-05-15	06:50	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	0	t	\N	t	\N	\N	5	5	15	25	45	45	35	10	-5	10	30	30	45	40
1050	1089	2023-05-15	06:56	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	5	10	5	20	35	30	25	10	15	5	20	20	25	30
1051	1110	2023-05-15	07:01	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	10	0	10	30	30	25	20	20	15	-5	15	20	35	30
1052	1131	2023-05-15	07:04	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2023-01-15	14	t	\N	t	\N	\N	0	-10	10	10	25	20	0	15	-5	5	15	30	55	50
1053	1165	2023-05-15	07:13	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	0	5	20	30	15	75	60	10	-5	15	25	25	40	50
1054	1177	2023-05-15	07:17	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	5	-5	5	20	35	35	5	20	0	5	10	15	40	20
1055	1181	2023-05-15	07:22	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2023-01-15	0	t	\N	t	\N	\N	-5	10	5	20	20	30	15	-10	5	10	30	55	60	45
1056	1206	2023-05-15	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	0	t	\N	t	\N	\N	10	5	5	10	15	40	55	0	15	10	35	20	35	45
1057	1219	2023-05-15	07:35	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	5	25	15	10	25	50	35	20	15	15	20	40	40	35
1058	1259	2023-05-15	07:41	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	10	25	0	10	0	45	25	10	10	0	15	10	20	15
1059	1270	2023-05-15	07:47	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	20	15	5	10	50	45	70	15	20	15	20	45	40	40
1060	1289	2023-05-15	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	4	t	\N	t	\N	\N	-5	25	5	20	25	35	25	15	15	20	15	30	65	45
1061	1306	2023-05-15	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	10	-5	0	25	35	70	60	15	0	10	20	30	40	30
1062	1329	2023-05-15	08:05	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2023-01-15	4	t	\N	t	\N	\N	-5	5	0	30	25	55	50	15	25	0	15	30	70	45
1063	1001	2023-05-17	06:44	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	10	15	10	10	25	30	60	20	-10	0	25	25	40	30
1064	1033	2023-05-17	06:46	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2023-01-15	14	t	\N	t	\N	\N	15	10	5	0	20	45	30	5	25	-10	25	15	25	30
1065	1065	2023-05-17	06:56	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2023-01-15	1	f	\N	t	\N	\N	15	10	-10	10	30	25	25	25	0	-10	20	25	35	15
1066	1095	2023-05-17	06:58	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2023-01-15	14	t	\N	t	\N	\N	-5	-10	0	15	25	45	40	5	5	0	30	15	30	30
1067	1099	2023-05-17	07:06	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2023-01-15	4	f	\N	t	\N	\N	25	15	20	30	25	60	60	15	-5	15	25	15	40	55
1068	1114	2023-05-17	07:11	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	15	0	0	20	15	40	25	-5	10	25	15	30	45	30
1069	1115	2023-05-17	07:18	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	-10	-5	20	20	35	70	30	15	5	0	20	35	35	75
1070	1130	2023-05-17	07:25	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	10	10	10	0	40	50	55	-10	0	10	25	5	35	30
1071	1162	2023-05-17	07:31	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2023-01-15	4	f	\N	t	\N	\N	0	5	0	35	30	20	35	10	5	10	35	30	40	45
1072	1168	2023-05-17	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	0	-5	0	0	20	25	30	5	0	0	5	10	30	50
1073	1169	2023-05-17	07:42	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2023-01-15	14	t	\N	t	\N	\N	0	-5	5	15	25	20	55	0	-10	5	30	20	50	50
1074	1182	2023-05-17	07:46	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	10	0	10	35	35	45	45	5	-10	5	40	40	50	65
1075	1190	2023-05-17	07:52	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	10	5	10	20	20	25	0	0	5	-10	15	15	35	40
1076	1221	2023-05-17	07:58	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2023-01-15	15	f	\N	t	\N	\N	15	5	25	50	40	55	75	15	5	25	35	50	40	65
1077	1222	2023-05-17	08:08	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2023-01-15	3	f	\N	t	\N	\N	0	5	0	10	15	15	15	15	15	-5	10	20	10	40
1078	1239	2023-05-17	08:11	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2023-01-15	0	t	\N	t	\N	\N	5	5	15	15	30	5	35	15	15	5	25	40	45	50
1079	1247	2023-05-17	08:18	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2023-01-15	3	f	\N	t	\N	\N	5	10	5	35	25	45	40	0	10	15	20	20	30	15
1080	1276	2023-05-17	08:25	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	5	10	5	35	45	-5	15	-10	0	-5	15	25	20	55
1081	1302	2023-05-17	08:28	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	0	10	15	15	30	25	25	-5	-5	0	35	30	50	50
1082	1312	2023-05-17	08:38	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2023-01-15	3	t	\N	t	\N	\N	0	5	5	30	5	10	20	10	5	0	15	25	15	20
1083	1035	2023-05-23	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	20	15	10	30	15	45	40	10	30	5	20	10	25	35
1084	1062	2023-05-23	06:46	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	15	15	5	25	35	50	65	30	0	5	30	30	45	35
1085	1096	2023-05-23	06:52	annual	Prairie Sound Mobile Testing	M DAHL	Arthur	OTO-5531	2023-01-15	3	f	\N	t	\N	\N	5	0	0	30	25	35	35	10	5	20	30	20	50	45
1086	1108	2023-05-23	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	-10	-5	20	25	15	10	20	5	0	20	25	35	10	30
1087	1128	2023-05-23	07:04	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	-5	15	5	0	25	35	35	15	10	5	10	20	45	45
1088	1202	2023-05-23	07:11	annual	Prairie Sound Mobile Testing	M DAHL	Arthur	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	15	-5	-10	25	35	35	40	-10	0	5	20	40	40	50
1089	1204	2023-05-23	07:16	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2023-01-15	15	f	\N	t	\N	\N	15	-10	5	15	30	25	40	15	15	0	30	15	45	70
1090	1227	2023-05-23	07:23	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2023-01-15	2	t	\N	t	\N	\N	0	10	10	0	10	20	5	-10	5	-5	10	10	40	40
1091	1275	2023-05-23	07:36	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2023-01-15	1	f	\N	t	\N	\N	10	-10	0	10	15	40	10	15	10	-5	15	10	35	45
1092	1281	2023-05-23	07:41	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2023-01-15	1	f	\N	t	\N	\N	0	15	10	10	25	35	30	-5	15	30	15	30	80	60
1093	1300	2023-05-23	07:50	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	15	15	15	25	30	45	40	15	5	20	20	35	45	25
1094	1002	2023-05-29	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	0	-10	-10	25	40	15	0	15	15	15	20	45	40	30
1095	1020	2023-05-29	06:50	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2023-01-15	0	f	\N	t	\N	\N	10	10	5	30	10	40	30	10	10	0	20	20	10	0
1096	1039	2023-05-29	06:56	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2023-01-15	14	f	\N	t	\N	\N	5	10	25	30	25	60	40	5	0	10	35	25	60	70
1097	1063	2023-05-29	06:58	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	15	0	0	10	25	35	55	30	0	10	30	35	40	25
1098	1077	2023-05-29	07:05	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2023-01-15	15	t	\N	t	\N	\N	-5	-5	10	10	40	75	55	-5	5	10	25	35	15	35
1099	1205	2023-05-29	07:14	annual	Prairie Sound Mobile Testing	M DAHL	Battle Creek	OTO-5531	2023-01-15	3	f	\N	t	\N	\N	20	10	0	15	30	60	50	0	5	0	25	35	50	50
1100	1229	2023-05-29	07:18	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2023-01-15	0	t	\N	t	\N	\N	-5	-10	5	25	30	35	55	-5	20	-5	15	25	15	25
1101	1244	2023-05-29	07:23	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	10	0	0	10	10	30	35	10	15	-5	15	10	40	-10
1102	1294	2023-05-29	07:30	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2023-01-15	2	f	\N	t	\N	\N	-10	15	10	15	30	0	15	5	10	15	25	50	65	40
1103	1315	2023-05-29	07:38	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2023-01-15	1	t	\N	t	\N	\N	10	5	15	10	20	60	60	10	10	0	15	5	25	30
1104	1014	2024-04-10	06:44	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	0	15	15	25	30	-5	10	30	10	10	15	20	40	15
1105	1031	2024-04-10	06:46	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	15	0	10	25	20	15	25	15	-10	5	30	25	40	20
1106	1043	2024-04-10	06:54	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	1	f	\N	t	\N	\N	5	25	10	25	25	40	45	15	5	5	30	30	35	50
1107	1045	2024-04-10	07:01	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	5	20	10	25	30	55	40	-5	5	5	25	20	25	45
1108	1064	2024-04-10	07:06	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	20	5	20	10	25	0	25	20	10	10	40	15	50	25
1109	1072	2024-04-10	07:11	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	3	f	\N	t	\N	\N	15	10	10	35	25	35	25	15	5	-10	20	30	20	15
1110	1074	2024-04-10	07:16	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	10	0	5	20	25	55	40	5	15	10	10	20	60	65
1111	1101	2024-04-10	07:23	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	0	10	-5	0	25	20	20	5	10	0	10	5	-10	5
1112	1111	2024-04-10	07:31	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	10	5	5	10	15	20	15	10	10	0	15	15	35	35
1113	1118	2024-04-10	07:36	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	15	5	5	10	15	20	20	0	0	0	5	5	5	10
1114	1122	2024-04-10	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	5	15	5	15	40	45	30	10	0	10	15	35	30	40
1115	1138	2024-04-10	07:48	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2024-01-16	3	f	\N	t	\N	\N	30	-10	-5	10	25	15	45	10	0	0	25	15	45	35
1116	1146	2024-04-10	07:52	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	0	5	-5	30	15	35	35	-5	10	5	25	30	55	35
1117	1148	2024-04-10	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	4	t	\N	t	\N	\N	15	20	10	20	35	60	30	30	0	5	15	45	15	10
1118	1155	2024-04-10	08:08	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	14	f	\N	t	\N	\N	5	15	5	10	15	25	15	0	5	5	20	15	30	35
1119	1166	2024-04-10	08:14	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	4	t	\N	t	\N	\N	-5	15	-10	25	30	30	20	0	20	10	10	25	50	30
1120	1175	2024-04-10	08:16	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	10	5	5	10	5	45	45	10	5	0	10	20	40	35
1121	1228	2024-04-10	08:25	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	-5	0	5	15	25	35	20	-10	10	5	25	20	20	15
1122	1231	2024-04-10	08:29	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	4	t	\N	t	\N	\N	5	-10	5	25	25	25	45	-10	5	0	25	25	40	30
1123	1238	2024-04-10	08:37	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	-10	10	5	20	20	15	35	-5	10	0	15	30	45	40
1124	1242	2024-04-10	08:43	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	5	5	5	20	20	45	35	20	5	0	15	30	45	50
1125	1251	2024-04-10	08:47	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	5	0	5	30	10	50	35	25	-5	20	35	30	40	40
1126	1261	2024-04-10	08:52	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	4	t	\N	t	\N	\N	10	10	10	40	55	60	55	10	0	0	30	15	30	30
1127	1263	2024-04-10	08:58	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	-10	25	20	30	45	30	35	10	5	15	30	25	50	60
1128	1288	2024-04-10	09:04	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2024-01-16	4	f	\N	t	\N	\N	25	5	0	25	40	70	55	30	0	15	25	20	30	35
1129	1297	2024-04-10	09:14	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	14	f	\N	t	\N	\N	5	10	-5	10	5	15	10	10	0	-5	5	15	30	25
1130	1303	2024-04-10	09:19	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	5	20	5	30	20	45	50	5	5	10	20	25	30	60
1131	1331	2024-04-10	09:26	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	5	10	20	20	40	15	15	10	30	15	35	15	45	25
1132	1341	2024-04-10	09:29	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2024-01-16	14	f	\N	t	\N	\N	10	-10	10	10	25	30	35	15	5	5	25	40	50	45
1133	1028	2024-04-16	06:44	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2024-01-16	1	f	\N	t	\N	\N	-5	25	15	30	40	25	35	5	10	10	0	45	35	35
1134	1030	2024-04-16	06:48	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2024-01-16	0	f	\N	t	\N	\N	20	20	15	25	20	45	55	5	25	5	20	0	30	15
1135	1036	2024-04-16	06:53	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	5	-10	10	10	20	40	40	-10	10	5	15	10	25	20
1136	1055	2024-04-16	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	-10	0	-5	20	25	65	20	5	20	15	30	20	30	15
1137	1078	2024-04-16	07:08	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	5	5	5	20	15	40	45	5	5	0	15	20	20	25
1138	1086	2024-04-16	07:10	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	10	5	15	10	30	50	35	0	-5	0	30	15	30	40
1139	1093	2024-04-16	07:17	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	0	0	40	70	90	50	NR	5	10	15	25	50	70	70
1140	1112	2024-04-16	07:25	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	5	5	0	15	20	15	30	25	-5	0	20	20	35	45
1141	1117	2024-04-16	07:32	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	20	10	5	20	20	25	10	15	0	5	10	20	30	35
1142	1126	2024-04-16	07:37	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	5	0	5	25	35	20	-5	5	0	0	20	10	30	55
1143	1143	2024-04-16	07:40	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	0	f	\N	t	\N	\N	20	-10	5	45	45	40	20	5	10	30	40	30	60	35
1144	1145	2024-04-16	07:47	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	5	-5	5	30	30	60	45	25	20	5	10	20	35	45
1145	1161	2024-04-16	07:54	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	25	-5	-10	15	20	40	55	15	0	5	30	20	40	30
1146	1178	2024-04-16	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	15	20	5	40	15	40	50	0	-10	-10	15	35	55	25
1147	1185	2024-04-16	08:07	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	-5	5	0	5	5	0	0	0	0	-5	15	15	30	30
1148	1196	2024-04-16	08:11	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	4	t	\N	t	\N	\N	5	5	0	15	20	30	20	30	5	-5	15	5	45	30
1149	1232	2024-04-16	08:16	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	30	0	-5	10	25	25	35	5	-10	-5	30	10	35	10
1150	1237	2024-04-16	08:24	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	5	5	0	10	10	20	30	10	5	-5	10	10	20	15
1151	1245	2024-04-16	08:28	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	0	-5	5	10	20	20	40	15	5	-5	15	15	40	35
1152	1246	2024-04-16	08:34	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	-5	-10	5	25	45	55	50	0	25	10	45	15	30	60
1153	1256	2024-04-16	08:43	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2024-01-16	0	f	\N	t	\N	\N	-10	5	0	5	20	10	15	5	10	5	30	0	35	15
1154	1262	2024-04-16	08:46	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	14	f	\N	t	\N	\N	15	5	5	25	30	45	65	-5	-10	15	30	10	30	50
1155	1264	2024-04-16	08:52	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	16	f	\N	t	\N	\N	10	5	-5	15	5	20	20	0	10	0	0	5	5	5
1156	1265	2024-04-16	09:02	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	15	f	\N	t	\N	\N	15	20	0	10	15	25	25	10	0	0	25	10	15	30
1157	1272	2024-04-16	09:06	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2024-01-16	1	f	\N	t	\N	\N	0	5	-5	15	10	15	30	5	10	5	0	10	20	5
1158	1286	2024-04-16	09:11	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	15	5	0	20	25	5	10	25	15	0	20	20	25	25
1159	1301	2024-04-16	09:16	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	5	15	15	20	20	10	5	15	15	5	30	30	5	30
1160	1305	2024-04-16	09:23	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	5	-5	20	10	30	25	15	20	10	5	15	45	45	55
1161	1009	2024-04-23	06:46	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	10	10	0	20	15	25	15	15	10	0	10	15	35	35
1162	1021	2024-04-23	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	3	f	\N	t	\N	\N	5	5	5	20	35	35	40	10	15	5	20	35	45	60
1163	1051	2024-04-23	06:58	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	5	10	-5	15	10	35	20	15	15	0	15	10	20	30
1164	1061	2024-04-23	07:05	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	5	0	20	35	25	55	55	20	0	0	35	35	35	65
1165	1085	2024-04-23	07:12	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	0	f	\N	t	\N	\N	-5	0	10	10	25	10	-10	-5	5	10	15	15	35	35
1166	1107	2024-04-23	07:19	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	5	-10	-5	20	25	70	70	15	10	10	25	20	55	15
1167	1124	2024-04-23	07:26	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	14	f	\N	t	\N	\N	20	5	5	5	10	15	20	10	15	5	5	30	15	15
1168	1136	2024-04-23	07:28	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	25	0	10	15	20	35	25	-5	15	-5	10	10	40	20
1169	1144	2024-04-23	07:34	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	5	-5	-5	0	30	25	40	0	-5	10	15	30	55	35
1170	1170	2024-04-23	07:40	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	15	-5	15	25	40	70	40	0	15	0	15	30	45	50
1171	1174	2024-04-23	07:48	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2024-01-16	2	f	\N	t	\N	\N	10	5	10	15	15	25	20	10	5	-5	20	5	15	10
1172	1200	2024-04-23	07:55	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	5	-5	0	15	25	65	60	15	5	5	30	35	35	30
1173	1248	2024-04-23	08:01	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	-5	15	25	15	15	65	55	20	-5	15	20	35	55	45
1174	1267	2024-04-23	08:06	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	20	5	15	20	35	45	45	10	-10	5	30	30	40	15
1175	1277	2024-04-23	08:13	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	10	0	-5	5	10	45	30	5	0	0	10	20	5	25
1176	1285	2024-04-23	08:16	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	25	5	5	40	25	75	70	10	0	10	25	50	70	80
1177	1292	2024-04-23	08:26	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	1	f	\N	t	\N	\N	20	10	10	35	40	40	35	-5	5	15	10	35	45	60
1178	1304	2024-04-23	08:28	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2024-01-16	14	f	\N	t	\N	\N	25	15	10	35	35	55	65	20	10	5	25	30	30	20
1179	1310	2024-04-23	08:37	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	0	f	\N	t	\N	\N	0	0	15	10	30	10	20	10	10	10	10	20	40	20
1180	1313	2024-04-23	08:44	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	15	f	\N	t	\N	\N	10	-5	-5	15	15	40	30	0	10	0	5	20	25	20
1181	1330	2024-04-23	08:50	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	15	5	5	20	40	50	45	0	0	15	25	10	40	50
1182	1339	2024-04-23	08:56	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	5	5	-5	10	20	20	35	15	5	-5	10	5	25	25
1183	1343	2024-04-23	08:58	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	10	10	0	10	20	15	10	0	0	5	20	30	20	35
1184	1004	2024-05-02	06:43	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	0	10	20	30	25	40	40	15	10	5	20	25	55	55
1185	1019	2024-05-02	06:47	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	3	f	\N	t	\N	\N	15	5	10	25	30	50	60	0	5	5	15	30	55	55
1186	1024	2024-05-02	06:54	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	4	t	\N	t	\N	\N	15	15	5	10	20	15	10	5	0	-5	5	25	25	0
1187	1048	2024-05-02	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	1	f	\N	t	\N	\N	-5	25	10	25	30	45	70	15	0	-5	15	20	30	25
1188	1098	2024-05-02	07:06	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	15	-5	5	25	5	5	15	-5	-10	-5	15	30	25	5
1189	1104	2024-05-02	07:12	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2024-01-16	4	t	\N	t	\N	\N	5	5	15	20	25	55	60	5	15	10	25	25	55	55
1190	1147	2024-05-02	07:19	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	20	10	20	20	10	25	0	20	-5	5	-10	10	15	15
1191	1150	2024-05-02	07:22	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	15	f	\N	t	\N	\N	20	0	5	25	15	45	50	-10	-5	-5	10	20	40	30
1192	1153	2024-05-02	07:32	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	15	-10	5	20	30	50	55	15	-10	10	40	20	50	50
1193	1187	2024-05-02	07:37	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	0	5	15	5	40	60	25	10	-10	10	10	35	65	75
1194	1195	2024-05-02	07:40	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	10	10	5	5	20	10	30	0	10	0	30	15	40	25
1195	1209	2024-05-02	07:50	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	-10	5	5	35	30	70	70	5	15	5	10	25	40	25
1196	1223	2024-05-02	07:54	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2024-01-16	15	f	\N	t	\N	\N	0	10	5	10	15	15	20	5	0	0	15	10	15	10
1197	1226	2024-05-02	07:58	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	5	0	10	25	20	40	40	-10	5	10	20	25	35	30
1198	1230	2024-05-02	08:07	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	14	f	\N	t	\N	\N	-10	0	-5	20	25	25	10	0	10	-10	10	20	45	45
1199	1236	2024-05-02	08:11	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2024-01-16	0	f	\N	t	\N	\N	10	20	10	25	20	30	25	25	10	10	25	25	10	5
1200	1311	2024-05-02	08:19	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	10	10	-5	10	5	10	15	10	5	0	10	15	5	10
1201	1332	2024-05-02	08:25	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	-10	10	5	25	20	40	45	15	-5	5	10	30	0	10
1202	1338	2024-05-02	08:28	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	0	0	0	15	10	30	40	10	0	-5	10	10	35	40
1203	1340	2024-05-02	08:37	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	5	5	0	15	10	20	35	10	0	15	20	20	20	35
1204	1022	2024-05-13	06:44	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2024-01-16	4	t	\N	t	\N	\N	-5	15	15	45	25	40	45	-5	20	15	30	30	45	45
1205	1089	2024-05-13	06:48	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	5	15	5	20	40	30	25	10	15	5	20	20	20	35
1206	1110	2024-05-13	06:56	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	10	5	10	30	35	25	20	25	15	-5	15	15	35	35
1207	1131	2024-05-13	06:58	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	-5	-10	0	10	25	20	5	20	0	5	10	30	55	45
1208	1165	2024-05-13	07:05	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2024-01-16	2	f	\N	t	\N	\N	0	5	5	20	30	75	60	5	0	15	25	25	40	50
1209	1177	2024-05-13	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	10	-10	5	20	40	40	10	20	5	5	10	20	35	20
1210	1181	2024-05-13	07:17	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2024-01-16	3	f	\N	t	\N	\N	-5	15	5	20	25	25	15	-10	5	10	30	60	60	40
1211	1206	2024-05-13	07:23	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2024-01-16	15	f	\N	t	\N	\N	10	5	5	10	10	45	55	5	15	10	35	25	40	50
1212	1219	2024-05-13	07:30	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2024-01-16	15	f	\N	t	\N	\N	10	25	15	15	25	45	30	25	15	15	15	35	45	40
1213	1259	2024-05-13	07:37	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	10	30	5	10	5	50	25	15	10	0	15	10	25	15
1214	1270	2024-05-13	07:41	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	15	15	5	10	45	45	75	20	20	15	15	45	45	45
1215	1289	2024-05-13	07:47	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2024-01-16	0	f	\N	t	\N	\N	-10	25	5	30	25	40	25	15	20	25	15	30	70	45
1216	1306	2024-05-13	07:54	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	15	-5	5	30	35	70	60	20	0	10	20	30	40	35
1217	1001	2024-05-17	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2024-01-16	0	f	\N	t	\N	\N	15	20	5	5	25	35	60	20	-10	0	25	20	45	25
1218	1033	2024-05-17	06:50	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	15	10	5	5	20	50	35	5	25	-10	25	15	25	35
1219	1065	2024-05-17	06:55	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	15	5	-5	10	30	25	20	25	5	-10	20	30	40	15
1220	1095	2024-05-17	07:00	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	-5	-10	0	15	25	45	35	10	0	0	30	15	25	30
1221	1115	2024-05-17	07:06	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	-5	-5	20	20	35	70	35	15	5	-5	20	35	40	80
1222	1130	2024-05-17	07:11	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	10	10	10	-5	40	55	55	-5	-5	10	30	10	35	30
1223	1169	2024-05-17	07:20	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	0	-5	5	20	25	25	60	5	-10	5	30	20	55	45
1224	1182	2024-05-17	07:26	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	10	0	10	35	35	45	50	5	-10	10	40	40	55	60
1225	1190	2024-05-17	07:30	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	10	5	10	20	20	20	5	0	5	-10	15	20	35	35
1226	1221	2024-05-17	07:37	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	15	0	25	55	40	60	75	15	10	25	35	50	45	70
1227	1222	2024-05-17	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	0	10	0	15	15	15	15	15	20	-5	10	25	10	35
1228	1239	2024-05-17	07:49	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	10	5	15	15	30	10	35	10	10	5	25	40	50	45
1229	1247	2024-05-17	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	5	10	5	35	25	40	45	0	15	20	20	20	35	15
1230	1276	2024-05-17	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	5	10	5	30	40	-5	15	-10	-5	-5	15	25	25	55
1231	1302	2024-05-17	08:08	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	5	10	15	15	30	25	30	-10	-10	0	35	30	45	55
1232	1312	2024-05-17	08:14	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	-5	5	10	30	5	15	15	10	5	0	15	20	20	25
1233	1035	2024-05-24	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	20	10	5	30	15	45	40	15	25	5	20	15	30	35
1234	1062	2024-05-24	06:48	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2024-01-16	4	f	\N	t	\N	\N	15	15	5	25	35	55	70	30	-5	5	30	30	45	35
1235	1096	2024-05-24	06:53	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2024-01-16	2	t	\N	t	\N	\N	5	0	0	30	30	40	35	10	0	20	30	20	55	50
1236	1108	2024-05-24	06:59	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2024-01-16	4	f	\N	t	\N	\N	-10	-5	20	30	15	10	20	5	5	20	25	35	10	30
1237	1109	2024-05-24	07:06	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2024-01-16	2	f	\N	t	\N	\N	-10	0	5	15	40	55	30	5	-10	5	20	20	40	50
1238	1128	2024-05-24	07:12	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	-5	15	5	5	30	40	40	15	10	5	10	20	40	45
1239	1204	2024-05-24	07:16	annual	Prairie Sound Mobile Testing	M DAHL	Arthur	OTO-5531	2024-01-16	4	t	\N	t	\N	\N	15	-10	15	15	30	30	40	20	20	0	30	15	50	65
1240	1227	2024-05-24	07:26	annual	Prairie Sound Mobile Testing	M DAHL	Arthur	OTO-5531	2024-01-16	0	f	\N	t	\N	\N	0	10	10	10	10	20	5	-10	5	0	20	10	40	35
1241	1275	2024-05-24	07:32	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2024-01-16	3	f	\N	t	\N	\N	10	-10	0	20	15	40	15	20	10	-5	15	10	35	50
1242	1281	2024-05-24	07:35	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2024-01-16	0	t	\N	t	\N	\N	0	15	10	10	25	35	30	-5	15	30	15	35	80	55
1243	1300	2024-05-24	07:42	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2024-01-16	4	f	\N	t	\N	\N	10	15	15	20	30	45	40	20	5	15	20	30	40	20
1244	1002	2024-05-29	06:43	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	0	-5	-10	25	40	15	-5	15	15	15	20	45	40	25
1245	1020	2024-05-29	06:46	annual	Prairie Sound Mobile Testing	M DAHL	Battle Creek	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	10	15	5	35	15	35	30	10	15	0	20	25	5	0
1246	1039	2024-05-29	06:56	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	0	15	25	30	30	55	45	5	5	10	35	25	60	70
1247	1063	2024-05-29	06:59	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	15	5	0	10	30	35	50	30	5	10	30	40	45	25
1248	1077	2024-05-29	07:07	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2024-01-16	1	t	\N	t	\N	\N	-10	-5	10	10	45	80	55	-10	5	10	30	35	20	40
1249	1205	2024-05-29	07:13	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	25	10	0	20	30	55	45	0	5	0	25	35	50	55
1250	1229	2024-05-29	07:19	annual	Prairie Sound Mobile Testing	M DAHL	Battle Creek	OTO-5531	2024-01-16	14	t	\N	t	\N	\N	-5	-5	5	25	35	35	55	-10	20	-5	15	30	15	25
1251	1244	2024-05-29	07:24	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2024-01-16	3	t	\N	t	\N	\N	5	0	0	10	15	30	35	15	15	-5	20	15	45	-5
1252	1294	2024-05-29	07:29	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2024-01-16	15	t	\N	t	\N	\N	-10	10	10	15	25	0	15	10	10	15	25	50	70	35
1253	1315	2024-05-29	07:37	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2024-01-16	3	f	\N	t	\N	\N	10	5	15	10	15	60	65	10	5	5	15	5	25	25
1254	1014	2025-04-11	06:40	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	0	10	15	NT	35	-10	15	30	10	10	15	10	35	20
1255	1025	2025-04-11	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	14	f	\N	t	\N	\N	5	10	5	10	15	15	20	15	0	5	15	15	40	40
1256	1026	2025-04-11	06:54	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	10	-10	0	20	40	20	10	5	-5	5	15	15	10	25
1257	1031	2025-04-11	06:58	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2025-01-08	2	f	\N	t	\N	\N	10	0	10	25	20	20	25	15	-5	5	30	25	40	25
1258	1045	2025-04-11	07:08	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	0	15	10	25	25	60	40	-5	5	5	25	20	25	50
1259	1064	2025-04-11	07:14	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	20	5	20	10	35	0	25	20	10	10	40	10	55	30
1260	1072	2025-04-11	07:18	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	3	f	\N	t	\N	\N	20	5	15	35	30	40	30	15	5	-10	20	30	25	15
1261	1074	2025-04-11	07:26	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2025-01-08	0	f	\N	t	\N	\N	10	0	5	15	25	55	40	5	10	10	10	25	65	70
1262	1078	2025-04-11	07:32	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	5	5	5	25	15	35	50	5	10	0	15	20	25	25
1263	1101	2025-04-11	07:36	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	0	10	-5	0	25	20	25	5	10	5	10	5	-5	5
1264	1111	2025-04-11	07:41	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2025-01-08	4	f	\N	t	\N	\N	10	5	5	15	15	20	15	10	10	0	15	15	40	30
1265	1118	2025-04-11	07:46	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	10	5	5	10	15	20	25	0	0	0	15	5	5	5
1266	1122	2025-04-11	07:52	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	10	20	5	15	45	40	35	15	-5	5	15	30	30	40
1267	1146	2025-04-11	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	2	f	\N	t	\N	\N	5	5	-5	35	15	40	40	0	15	5	25	30	55	35
1268	1148	2025-04-11	08:08	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2025-01-08	3	f	\N	t	\N	\N	15	25	10	25	35	60	30	25	-5	5	25	50	15	15
1269	1155	2025-04-11	08:11	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	4	t	\N	t	\N	\N	5	20	5	10	15	20	20	5	5	0	15	15	35	35
1270	1175	2025-04-11	08:17	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	15	5	5	10	5	45	50	10	10	0	10	25	40	30
1271	1228	2025-04-11	08:25	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	-10	0	5	15	30	35	20	-10	5	5	20	20	20	15
1272	1231	2025-04-11	08:29	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	5	-10	20	35	45	30	50	-5	5	0	25	25	45	30
1273	1238	2025-04-11	08:35	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	-5	10	0	10	20	10	40	-5	10	0	15	30	45	45
1274	1242	2025-04-11	08:44	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2025-01-08	4	t	\N	t	\N	\N	10	0	5	20	20	50	30	25	5	0	15	25	45	50
1275	1251	2025-04-11	08:46	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	5	5	5	35	10	50	40	20	0	20	40	30	45	40
1276	1261	2025-04-11	08:53	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	10	5	15	40	55	55	60	10	5	0	30	30	35	25
1277	1263	2025-04-11	09:00	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	-10	30	20	30	50	30	40	10	10	15	30	25	50	60
1278	1288	2025-04-11	09:05	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	4	t	\N	t	\N	\N	25	0	0	25	40	75	50	30	0	15	25	20	25	40
1279	1297	2025-04-11	09:10	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	0	10	-10	10	5	15	15	10	0	0	5	20	35	30
1280	1303	2025-04-11	09:18	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	0	15	10	30	25	40	50	10	5	10	20	25	30	55
1281	1331	2025-04-11	09:23	annual	Prairie Sound Mobile Testing	J CLARK	Holstein	OTO-5531	2025-01-08	4	t	\N	t	\N	\N	5	10	20	20	40	15	15	10	30	20	40	15	45	25
1282	1333	2025-04-11	09:31	annual	Prairie Sound Mobile Testing	M DAHL	Holstein	OTO-5531	2025-01-08	14	f	\N	t	\N	\N	5	0	0	10	5	5	5	15	0	-5	5	5	20	25
1283	1341	2025-04-11	09:37	annual	Prairie Sound Mobile Testing	T ROOS	Holstein	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	10	-10	10	10	30	25	40	20	0	5	30	45	55	50
1284	1028	2025-04-18	06:40	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2025-01-08	2	f	\N	t	\N	\N	-5	25	15	30	35	20	40	5	15	10	-5	45	40	35
1285	1030	2025-04-18	06:46	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	15	20	20	30	20	50	55	5	30	5	35	0	35	20
1286	1036	2025-04-18	06:55	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	5	-5	15	15	25	40	35	-10	15	10	15	10	20	20
1287	1055	2025-04-18	07:02	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2025-01-08	14	f	\N	t	\N	\N	-10	5	-5	20	25	65	25	5	25	15	30	20	35	15
1288	1086	2025-04-18	07:08	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	10	0	20	10	30	50	40	-5	0	0	30	15	30	35
1289	1093	2025-04-18	07:14	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	0	-5	45	75	NR	95	NR	0	10	15	25	50	70	70
1290	1112	2025-04-18	07:18	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	0	5	0	15	20	15	35	30	-5	0	20	20	30	50
1291	1126	2025-04-18	07:24	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2025-01-08	1	f	\N	t	\N	\N	5	0	5	25	35	25	0	5	0	0	25	20	35	55
1292	1143	2025-04-18	07:30	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2025-01-08	4	f	\N	t	\N	\N	20	-5	5	45	45	40	20	0	10	30	40	30	55	35
1293	1145	2025-04-18	07:37	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	5	0	5	30	30	65	50	25	20	5	15	20	35	50
1294	1161	2025-04-18	07:43	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	20	-10	-10	20	20	35	55	10	-5	10	30	20	40	30
1295	1178	2025-04-18	07:48	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2025-01-08	1	f	\N	t	\N	\N	10	15	5	40	15	45	50	-5	-10	-10	15	35	60	30
1296	1191	2025-04-18	07:56	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	0	15	0	35	15	60	60	0	10	10	20	20	20	15
1297	1199	2025-04-18	08:02	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	15	5	10	15	20	20	20	10	10	-5	5	20	30	35
1298	1232	2025-04-18	08:04	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	25	0	-5	10	30	30	40	0	-5	-5	30	10	30	10
1299	1237	2025-04-18	08:11	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2025-01-08	0	f	\N	t	\N	\N	5	10	0	15	10	20	30	10	5	-5	10	5	20	10
1300	1241	2025-04-18	08:17	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	5	5	5	20	15	25	25	15	10	0	15	10	25	20
1301	1245	2025-04-18	08:25	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	5	-5	5	15	20	15	45	15	5	-5	20	15	45	40
1302	1246	2025-04-18	08:29	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	-5	-10	5	25	50	55	55	5	25	10	45	20	30	55
1303	1256	2025-04-18	08:35	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	-10	10	0	5	20	10	15	5	5	5	30	0	40	10
1304	1262	2025-04-18	08:40	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	10	5	10	25	30	50	65	-5	-10	15	30	15	30	55
1305	1264	2025-04-18	08:48	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2025-01-08	0	f	\N	t	\N	\N	10	5	-5	15	5	20	15	-5	5	0	0	5	5	10
1306	1265	2025-04-18	08:52	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	15	15	0	10	15	30	25	10	-5	0	25	15	10	30
1307	1286	2025-04-18	09:00	annual	Prairie Sound Mobile Testing	J CLARK	Schleswig	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	15	10	0	20	30	5	5	30	15	5	20	20	30	20
1308	1301	2025-04-18	09:05	annual	Prairie Sound Mobile Testing	M DAHL	Schleswig	OTO-5531	2025-01-08	4	f	\N	t	\N	\N	5	15	15	20	20	15	10	15	15	5	35	40	10	35
1309	1305	2025-04-18	09:13	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	5	-5	20	10	30	30	15	20	10	5	15	45	50	50
1310	1323	2025-04-18	09:17	annual	Prairie Sound Mobile Testing	T ROOS	Schleswig	OTO-5531	2025-01-08	14	f	\N	t	\N	\N	10	5	0	10	15	5	0	10	10	-5	5	5	10	5
1311	1021	2025-04-21	06:40	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	0	10	5	20	30	35	45	15	20	5	20	30	50	55
1312	1061	2025-04-21	06:49	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	5	-5	25	35	40	60	55	15	0	0	35	50	30	70
1313	1085	2025-04-21	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	-5	0	10	10	25	5	-5	-5	0	10	15	10	35	40
1314	1107	2025-04-21	06:58	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	5	-10	-10	20	25	65	70	20	10	10	25	20	60	15
1315	1124	2025-04-21	07:06	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	20	10	5	5	15	20	15	10	15	5	5	30	10	15
1316	1136	2025-04-21	07:12	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2025-01-08	14	f	\N	t	\N	\N	25	-5	10	25	30	35	30	0	15	0	15	10	35	20
1317	1144	2025-04-21	07:19	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	5	0	0	0	35	30	40	-5	0	15	15	30	50	35
1318	1174	2025-04-21	07:25	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	10	5	10	15	10	25	15	5	10	-5	20	5	20	5
1319	1248	2025-04-21	07:32	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2025-01-08	4	f	\N	t	\N	\N	-5	10	25	10	15	65	55	20	-5	15	20	40	60	40
1320	1267	2025-04-21	07:37	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2025-01-08	2	f	\N	t	\N	\N	25	5	25	20	40	45	50	10	-10	5	30	30	40	20
1321	1277	2025-04-21	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	2	f	\N	t	\N	\N	5	-5	-5	5	15	45	30	5	-5	0	10	20	10	25
1322	1285	2025-04-21	07:47	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	25	5	0	40	20	80	75	5	0	10	20	50	65	80
1323	1292	2025-04-21	07:53	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	20	10	10	35	45	45	35	-10	5	15	5	30	50	65
1324	1304	2025-04-21	07:58	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	30	15	15	35	35	55	70	15	15	10	25	30	30	15
1325	1310	2025-04-21	08:04	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	5	0	15	10	40	10	25	10	15	10	5	20	40	20
1326	1313	2025-04-21	08:10	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	5	-5	-5	15	15	35	30	5	10	0	5	20	20	20
1327	1330	2025-04-21	08:16	annual	Prairie Sound Mobile Testing	M DAHL	Galva	OTO-5531	2025-01-08	4	t	\N	t	\N	\N	15	5	5	15	40	45	45	5	0	15	25	10	40	45
1328	1339	2025-04-21	08:22	annual	Prairie Sound Mobile Testing	J CLARK	Galva	OTO-5531	2025-01-08	0	f	\N	t	\N	\N	5	10	-5	10	20	25	30	15	5	-5	10	15	25	20
1329	1343	2025-04-21	08:31	annual	Prairie Sound Mobile Testing	T ROOS	Galva	OTO-5531	2025-01-08	4	t	\N	t	\N	\N	10	10	0	5	20	10	10	0	0	5	20	30	25	35
1330	1019	2025-04-28	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	15	5	15	30	30	55	65	5	5	5	15	30	60	60
1331	1024	2025-04-28	06:49	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2025-01-08	14	f	\N	t	\N	\N	20	10	5	10	20	15	15	0	-5	-5	5	25	30	-5
1332	1048	2025-04-28	06:56	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	0	25	15	25	45	45	75	15	5	-5	15	20	35	25
1333	1066	2025-04-28	07:00	annual	Prairie Sound Mobile Testing	T ROOS	Cushing	OTO-5531	2025-01-08	14	f	\N	t	\N	\N	10	10	-5	5	15	20	25	5	5	0	10	15	40	35
1334	1098	2025-04-28	07:06	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2025-01-08	3	f	\N	t	\N	\N	10	0	5	25	-5	5	15	0	-10	-5	15	30	25	10
1335	1104	2025-04-28	07:10	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	5	5	15	10	25	55	65	5	15	10	25	25	55	55
1336	1147	2025-04-28	07:16	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	20	10	20	20	10	25	0	15	-10	10	-5	10	20	15
1337	1150	2025-04-28	07:22	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2025-01-08	4	t	\N	t	\N	\N	20	0	0	25	10	50	55	-10	-10	-5	10	20	45	35
1338	1153	2025-04-28	07:31	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	15	-10	5	20	30	55	55	15	-10	10	40	20	55	55
1339	1187	2025-04-28	07:35	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	5	5	10	0	40	60	25	10	-10	10	5	35	70	75
1340	1195	2025-04-28	07:43	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	5	10	5	10	30	5	35	-5	15	-5	30	15	40	25
1341	1209	2025-04-28	07:48	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	-10	5	5	30	30	65	65	5	15	5	10	30	40	20
1342	1230	2025-04-28	07:54	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	-10	0	-5	30	30	25	10	0	5	-10	15	25	45	40
1343	1236	2025-04-28	08:00	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	15	25	10	30	25	30	30	25	10	10	25	25	10	5
1344	1311	2025-04-28	08:08	annual	Prairie Sound Mobile Testing	M DAHL	Cushing	OTO-5531	2025-01-08	3	f	\N	t	\N	\N	10	10	-5	10	10	15	20	10	5	0	15	15	0	15
1345	1332	2025-04-28	08:14	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	-10	15	5	25	15	40	45	15	-5	5	5	25	0	5
1346	1338	2025-04-28	08:19	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	0	0	0	20	15	25	35	10	-5	-5	15	15	30	45
1347	1340	2025-04-28	08:23	annual	Prairie Sound Mobile Testing	J CLARK	Cushing	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	5	0	10	15	10	20	30	10	0	15	20	25	20	40
1348	1030	2025-05-07	06:42	retest	Prairie Sound Mobile Testing	T ROOS	Clinic	GSI-18114	2025-01-08	16	f	\N	t	\N	\N	10	20	20	35	25	50	55	5	30	5	35	0	35	20
1349	1022	2025-05-12	06:42	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	-5	15	15	45	25	40	45	0	25	15	30	30	40	50
1350	1089	2025-05-12	06:48	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2025-01-08	2	f	\N	t	\N	\N	5	15	5	25	40	30	30	10	15	10	20	20	25	35
1351	1110	2025-05-12	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2025-01-08	14	f	\N	t	\N	\N	5	0	10	30	40	25	15	25	15	-5	20	15	30	35
1352	1131	2025-05-12	07:02	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2025-01-08	1	f	\N	t	\N	\N	-10	-10	5	10	25	25	5	20	-5	5	10	40	55	50
1353	1165	2025-05-12	07:06	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	0	5	5	25	30	75	65	0	0	15	30	30	40	55
1354	1177	2025-05-12	07:12	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	10	-10	10	20	50	40	10	20	5	5	10	15	40	25
1355	1181	2025-05-12	07:17	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	-5	20	5	20	25	25	20	-10	5	10	35	70	65	45
1356	1206	2025-05-12	07:25	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	10	0	10	10	15	45	55	10	10	15	35	30	45	50
1357	1219	2025-05-12	07:32	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	10	25	15	20	25	50	30	30	15	15	15	40	50	40
1358	1259	2025-05-12	07:37	annual	Prairie Sound Mobile Testing	T ROOS	Ricketts	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	10	30	5	10	5	50	30	20	10	0	20	10	30	20
1359	1270	2025-05-12	07:42	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2025-01-08	3	f	\N	t	\N	\N	15	15	5	10	40	50	80	20	15	15	15	50	50	50
1360	1289	2025-05-12	07:47	annual	Prairie Sound Mobile Testing	M DAHL	Ricketts	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	-10	25	5	30	25	45	25	15	15	25	10	25	65	45
1361	1306	2025-05-12	07:54	annual	Prairie Sound Mobile Testing	J CLARK	Ricketts	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	20	0	5	30	30	65	60	20	0	10	20	35	40	40
1362	1136	2025-05-13	06:41	retest	Prairie Sound Mobile Testing	T ROOS	Clinic	GSI-18114	2025-01-08	14	f	\N	t	\N	\N	20	-5	0	20	25	35	30	0	15	0	15	10	35	20
1363	1001	2025-05-19	06:40	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	3	f	\N	t	\N	\N	15	20	5	10	30	40	60	15	-5	0	30	20	45	20
1364	1065	2025-05-19	06:47	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	15	5	-5	10	30	30	20	25	10	-10	20	30	35	15
1365	1095	2025-05-19	06:56	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	-10	-10	0	15	25	50	40	15	0	0	25	15	25	35
1366	1099	2025-05-19	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	2	f	\N	t	\N	\N	25	15	20	35	25	65	60	15	-5	15	25	15	45	50
1367	1130	2025-05-19	07:05	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	15	15	10	-5	45	60	55	-10	-10	10	20	10	30	30
1368	1168	2025-05-19	07:12	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	-5	-5	5	0	20	25	30	0	5	0	10	10	30	45
1369	1169	2025-05-19	07:18	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	3	f	\N	t	\N	\N	0	-5	5	20	25	20	60	5	-10	5	25	20	60	50
1370	1182	2025-05-19	07:23	annual	Prairie Sound Mobile Testing	T ROOS	Kiron	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	10	5	10	35	35	40	50	5	-10	10	40	40	50	55
1371	1190	2025-05-19	07:29	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	10	5	10	30	30	20	5	0	5	-10	15	20	30	35
1372	1221	2025-05-19	07:38	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	20	0	25	55	40	55	80	10	10	25	35	50	45	65
1373	1222	2025-05-19	07:42	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	0	5	0	15	20	20	15	20	25	-5	10	25	15	35
1374	1239	2025-05-19	07:48	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	10	10	15	15	30	15	40	5	5	5	25	40	50	50
1375	1247	2025-05-19	07:54	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	0	15	5	35	25	35	40	-5	15	20	20	25	40	20
1376	1276	2025-05-19	08:02	annual	Prairie Sound Mobile Testing	M DAHL	Kiron	OTO-5531	2025-01-08	14	f	\N	t	\N	\N	5	10	5	30	45	-5	15	-10	-5	-5	15	25	20	50
1377	1302	2025-05-19	08:08	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	5	10	15	15	30	20	30	-10	-10	0	35	30	50	60
1378	1312	2025-05-19	08:10	annual	Prairie Sound Mobile Testing	J CLARK	Kiron	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	0	0	10	30	0	20	15	10	5	0	15	30	25	25
1379	1035	2025-05-23	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2025-01-08	4	t	\N	t	\N	\N	25	10	5	30	25	45	45	15	30	5	15	15	35	35
1380	1062	2025-05-23	06:50	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	15	15	5	25	35	60	65	30	-10	5	30	30	45	40
1381	1096	2025-05-23	06:52	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	5	0	0	30	30	45	40	15	0	20	30	20	60	45
1382	1108	2025-05-23	07:00	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	-5	-5	20	25	15	15	25	5	5	20	30	40	15	35
1383	1128	2025-05-23	07:07	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2025-01-08	4	t	\N	t	\N	\N	0	20	5	10	30	40	35	20	5	0	10	20	45	40
1384	1204	2025-05-23	07:12	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2025-01-08	0	t	\N	t	\N	\N	10	-10	15	15	35	35	40	15	15	0	25	15	50	65
1385	1227	2025-05-23	07:18	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2025-01-08	4	f	\N	t	\N	\N	0	10	10	5	10	25	10	-10	5	0	20	5	40	30
1386	1275	2025-05-23	07:25	annual	Prairie Sound Mobile Testing	T ROOS	Arthur	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	10	-10	0	15	15	35	20	20	10	5	15	10	40	50
1387	1281	2025-05-23	07:29	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2025-01-08	0	f	\N	t	\N	\N	5	15	10	10	25	35	30	0	15	30	15	35	75	60
1388	1300	2025-05-23	07:38	annual	Prairie Sound Mobile Testing	J CLARK	Arthur	OTO-5531	2025-01-08	2	f	\N	t	\N	\N	15	15	15	20	35	45	40	20	10	20	25	30	45	20
1389	1002	2025-05-29	06:41	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2025-01-08	3	f	\N	t	\N	\N	0	-5	-10	25	40	20	0	15	10	15	20	50	40	30
1390	1020	2025-05-29	06:50	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2025-01-08	15	t	\N	t	\N	\N	10	20	5	30	15	40	35	5	20	0	20	20	5	0
1391	1063	2025-05-29	06:52	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2025-01-08	14	t	\N	t	\N	\N	15	0	0	10	30	40	45	30	5	10	30	40	40	30
1392	1077	2025-05-29	07:02	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	-10	0	10	10	45	75	55	-10	0	10	30	30	15	45
1393	1205	2025-05-29	07:07	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2025-01-08	15	f	\N	t	\N	\N	25	10	0	15	30	55	50	-5	5	0	30	35	55	60
1394	1244	2025-05-29	07:13	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2025-01-08	1	t	\N	t	\N	\N	0	5	-5	5	15	25	40	15	10	-5	15	15	40	-10
1395	1294	2025-05-29	07:18	annual	Prairie Sound Mobile Testing	T ROOS	Battle Creek	OTO-5531	2025-01-08	2	t	\N	t	\N	\N	-10	10	10	20	25	-5	20	10	10	15	30	50	65	40
1396	1315	2025-05-29	07:24	annual	Prairie Sound Mobile Testing	J CLARK	Battle Creek	OTO-5531	2025-01-08	3	t	\N	t	\N	\N	10	5	20	15	15	65	65	15	10	5	15	10	30	25
1397	1048	2025-06-05	06:44	retest	Prairie Sound Mobile Testing	J CLARK	Clinic	GSI-18114	2025-01-08	16	f	\N	t	\N	\N	0	25	15	10	40	45	75	15	5	-5	15	20	35	25
1398	1018	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	10	10	20	25	25	30	5	0	10	15	15	30	30
1399	1022	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	0	15	25	30	40	35	10	10	10	25	20	20	25
1400	1023	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	10	15	20	25	40	35	10	0	10	25	25	35	40
1401	1046	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	0	5	20	15	45	45	10	10	5	15	20	35	35
1402	1053	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	5	5	15	20	20	15	0	0	5	10	10	45	50
1403	1056	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	10	-5	5	5	15	15	10	5	0	15	15	20	25
1404	1070	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	0	10	20	25	30	25	10	10	0	15	20	25	25
1405	1072	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	0	10	5	15	25	25	20	5	10	-5	10	15	20	25
1406	1092	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	5	15	25	30	45	50	5	5	10	20	15	45	50
1407	1131	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	5	0	10	10	20	15	10	5	0	10	25	35	40
1408	1152	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	0	0	-5	5	20	30	25	5	0	0	10	25	20	25
1409	1165	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	10	5	15	20	40	45	10	5	10	20	25	30	35
1410	1181	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	0	10	0	15	10	30	30	0	5	5	15	25	25	25
1411	1206	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	0	-5	5	10	25	30	5	5	10	20	15	30	30
1412	1208	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	5	-5	10	15	10	5	0	10	0	10	15	15	20
1413	1219	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	0	5	20	15	40	35	10	10	5	20	25	35	30
1414	1259	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	10	-5	5	5	10	5	5	10	0	10	5	10	10
1415	1268	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	0	10	25	20	40	40	10	0	5	25	20	45	40
1416	1270	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	5	5	20	15	45	50	10	5	10	20	30	30	30
1417	1289	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	10	5	20	20	30	30	5	5	10	20	25	45	45
1418	1296	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	10	15	35	30	30	30	0	5	15	30	30	65	70
1419	1306	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	5	5	20	20	55	50	15	0	10	20	20	40	35
1420	1320	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	10	0	5	10	15	10	5	10	0	0	5	20	25
1421	1325	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	5	-5	5	10	30	35	15	10	-5	10	5	35	30
1422	1329	2012-02-10	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	0	0	15	15	35	30	15	10	0	10	10	40	40
1423	1001	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	0	5	0	10	15	35	30	15	0	0	15	15	30	25
1424	1033	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	5	-5	10	10	25	25	10	10	-5	10	5	15	20
1425	1054	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	5	0	10	10	15	15	5	5	-5	5	20	25	20
1426	1065	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	5	-5	5	10	20	20	5	5	-5	20	5	15	10
1427	1083	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	5	-5	10	10	5	5	10	0	-5	5	15	5	0
1428	1095	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	0	0	0	15	10	35	35	0	5	-5	10	15	20	25
1429	1099	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	5	10	25	20	45	50	5	5	5	15	20	35	35
1430	1114	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	10	0	10	10	25	20	5	5	10	15	20	25	25
1431	1115	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	5	10	20	25	40	40	5	10	5	25	20	45	50
1432	1123	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	5	5	10	10	35	40	10	10	15	15	20	20	20
1433	1130	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	5	5	5	10	10	35	35	0	10	5	10	10	30	30
1434	1133	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	0	5	-5	5	10	15	15	10	10	-5	5	10	15	20
1435	1159	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	10	15	20	20	40	40	5	5	15	20	20	20	20
1436	1162	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	0	10	5	25	20	20	15	10	0	10	20	25	25	30
1437	1169	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	10	0	10	25	25	30	10	5	0	15	15	25	25
1438	1210	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	5	10	25	20	20	15	10	5	5	15	20	25	30
1439	1214	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	5	-5	5	10	5	0	5	5	0	0	5	5	0
1440	1221	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	5	25	45	35	35	40	10	5	25	35	35	30	30
1441	1239	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	15	10	5	15	20	20	15	0	10	10	20	15	35	30
1442	1276	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	0	10	25	25	15	10	5	10	0	10	5	20	15
1443	1299	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	0	0	15	15	35	35	5	5	15	25	30	40	35
1444	1312	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	5	-5	15	10	10	5	0	0	0	5	15	15	10
1445	1328	2012-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2012-01-09	\N	\N	t	\N	\N	\N	10	0	15	20	15	35	30	0	0	5	20	25	35	30
1446	1018	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	10	10	20	25	25	35	5	5	10	15	10	35	35
1447	1022	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	0	15	25	30	45	30	10	10	10	25	15	25	20
1448	1023	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	5	15	25	25	45	35	10	5	10	35	25	35	40
1449	1046	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	5	5	15	15	45	45	10	10	5	15	20	35	35
1450	1053	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	5	5	15	20	25	15	0	-5	5	10	10	40	55
1451	1056	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	10	-5	5	10	20	10	15	5	0	20	15	20	25
1452	1070	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	0	10	20	30	30	25	5	10	5	15	20	25	30
1453	1072	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	0	10	5	15	25	25	25	5	5	-5	10	25	15	30
1454	1092	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	0	20	25	30	50	50	5	5	10	20	15	40	50
1455	1131	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	5	0	10	15	15	15	10	5	0	10	30	40	40
1456	1165	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	5	5	10	20	45	45	10	0	10	20	25	25	35
1457	1181	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	0	10	0	15	15	25	25	0	0	5	20	25	25	30
1458	1206	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	0	-5	5	15	25	35	0	5	10	20	15	30	30
1459	1208	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	10	-5	10	15	10	5	0	10	0	10	15	10	15
1460	1219	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	5	5	25	20	35	30	15	10	5	20	30	35	35
1461	1259	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	15	-5	5	5	15	10	0	10	0	10	5	10	10
1462	1268	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	5	10	25	20	45	40	5	0	10	25	20	45	45
1463	1270	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	5	5	20	15	45	55	10	10	10	25	30	30	25
1464	1289	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	0	15	5	20	15	30	35	0	10	10	20	25	50	45
1465	1296	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	10	15	35	30	35	35	0	5	15	30	30	70	75
1466	1306	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	5	5	20	30	60	50	15	0	10	20	25	45	30
1467	1320	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	10	0	5	10	15	10	0	10	-5	0	5	25	25
1468	1325	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	0	-5	5	5	35	30	15	10	-5	10	5	35	30
1469	1329	2013-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	0	0	0	15	10	30	35	15	15	0	5	10	40	40
1470	1001	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	10	5	10	15	40	35	15	0	0	20	20	35	25
1471	1033	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	20	5	-5	5	10	25	25	10	15	0	10	5	15	20
1472	1054	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	5	0	10	15	20	10	0	5	-5	5	25	25	20
1473	1065	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	5	-5	5	15	25	20	10	5	-5	20	10	20	10
1474	1083	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	5	-5	10	10	0	5	15	0	-5	5	15	10	0
1475	1095	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	0	0	0	15	10	35	35	5	5	-5	15	15	25	30
1476	1099	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	5	10	25	20	50	50	10	10	5	15	20	30	35
1477	1114	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	15	0	15	15	30	15	5	10	10	10	20	30	25
1478	1115	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	10	10	20	25	45	45	10	10	5	25	20	50	55
1479	1123	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	5	0	10	10	35	40	5	10	15	10	20	25	20
1480	1130	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	5	5	10	15	30	30	5	5	5	10	10	30	30
1481	1159	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	10	20	20	25	35	40	5	5	15	20	15	25	20
1482	1162	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	-5	5	5	25	25	15	20	10	0	10	25	25	30	30
1483	1169	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	5	0	10	35	30	35	10	5	0	15	15	30	30
1484	1210	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	10	10	25	25	20	20	5	5	10	15	20	20	35
1485	1214	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	0	-5	0	10	10	0	5	0	0	-5	5	10	0
1486	1221	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	0	25	45	35	40	45	10	5	25	35	35	35	35
1487	1222	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	5	10	0	10	10	5	10	0	10	-5	15	10	5	10
1488	1239	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	5	5	15	30	25	20	5	15	10	25	20	40	30
1489	1276	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	0	10	30	25	10	15	0	15	0	10	0	20	15
1490	1299	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	-5	0	15	10	35	35	5	5	15	25	35	40	35
1491	1312	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	10	5	0	15	10	5	0	0	0	0	5	10	15	5
1492	1328	2013-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2013-01-10	\N	\N	t	\N	\N	\N	15	0	15	20	10	40	25	0	5	5	20	25	35	25
1493	1018	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	5	10	20	25	25	40	5	5	10	25	10	40	35
1494	1022	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	cold, retest if needed	10	-5	20	35	30	40	25	5	10	10	30	15	20	20
1495	1023	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	5	15	25	20	50	40	5	5	10	35	25	30	45
1496	1046	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	5	10	20	15	50	40	15	15	5	15	20	35	30
1497	1053	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	5	5	15	20	30	20	0	-5	5	10	10	45	60
1498	1070	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	15	0	10	15	25	30	30	0	5	10	15	20	30	35
1499	1072	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	0	10	5	20	25	30	20	10	5	-10	10	25	10	25
1500	1092	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	0	20	25	30	55	50	10	5	10	20	15	40	50
1501	1131	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	5	0	10	20	15	10	5	0	-5	10	30	45	45
1502	1165	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	5	10	15	20	50	50	10	0	10	20	25	30	40
1503	1181	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	0	10	0	15	20	30	20	0	0	5	20	30	30	35
1504	1206	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	0	-5	0	15	25	40	0	5	10	25	15	25	35
1505	1208	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	10	-5	10	25	5	0	-5	15	0	10	15	15	20
1506	1219	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	15	10	5	25	20	40	30	15	10	10	20	30	40	40
1507	1270	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	15	10	5	20	20	50	60	10	15	10	25	30	35	30
1508	1289	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	0	15	5	20	15	35	30	-5	5	10	20	20	45	40
1509	1296	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	0	15	15	35	35	40	30	0	5	15	30	35	70	75
1510	1306	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	5	0	20	30	60	55	15	-5	10	20	25	45	35
1511	1320	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	5	5	5	10	10	5	0	10	0	5	5	20	25
1512	1325	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	0	-5	5	10	30	35	10	10	-5	15	5	35	25
1513	1329	2014-02-17	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	-5	0	0	15	15	35	35	15	15	0	5	10	35	40
1514	1001	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	10	10	10	15	40	40	15	0	-5	20	20	35	30
1515	1011	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	10	0	10	15	30	30	5	10	5	15	15	10	5
1516	1033	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	20	10	-5	5	10	30	25	10	15	-5	10	5	15	25
1517	1054	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	5	-5	10	10	20	15	0	5	-5	5	20	30	20
1518	1065	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	15	5	-10	5	15	30	20	5	5	-5	20	15	20	10
1519	1083	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	10	-5	10	10	5	10	15	-5	-5	5	20	15	5
1520	1095	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	-5	-5	0	15	15	40	35	5	0	-5	15	15	25	25
1521	1114	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	10	0	15	15	30	20	0	10	10	10	20	35	20
1522	1115	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	5	10	20	25	50	50	10	10	5	25	20	50	60
1523	1123	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	5	0	20	15	35	35	5	10	15	10	30	25	20
1524	1130	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	0	10	5	10	20	35	30	0	0	5	15	10	35	35
1525	1159	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	15	10	20	15	25	40	45	5	5	20	30	15	30	25
1526	1169	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	0	5	0	10	30	25	35	15	5	0	15	20	30	35
1527	1182	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	15	0	10	25	25	35	30	10	0	15	25	30	35	40
1528	1210	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	15	5	10	20	25	20	20	5	5	10	15	20	20	40
1529	1221	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	5	25	45	35	45	50	10	5	25	35	35	40	40
1530	1222	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	10	0	10	10	10	10	0	10	-5	15	10	10	15
1531	1239	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	15	5	5	10	30	20	15	5	20	5	25	20	40	35
1532	1276	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	-5	10	25	25	10	10	0	15	5	15	0	20	15
1533	1299	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	5	-5	0	25	15	30	35	0	10	15	25	35	40	40
1534	1312	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	10	5	0	15	10	10	0	-5	0	0	5	15	20	5
1535	1328	2014-02-21	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2014-01-11	\N	\N	t	\N	\N	\N	20	0	15	20	10	45	30	0	10	10	20	30	35	25
1536	1022	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	0	20	35	20	40	20	5	10	10	30	20	25	20
1537	1023	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	5	15	30	20	50	40	0	5	10	35	20	35	50
1538	1046	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	10	10	20	15	55	40	15	10	5	15	20	40	30
1539	1053	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	5	10	20	20	25	20	5	-5	5	10	15	50	65
1540	1058	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	10	-5	5	10	5	5	5	10	0	5	0	15	10
1541	1070	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	15	0	15	15	25	30	35	0	0	10	15	20	25	35
1542	1072	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	10	5	20	25	25	25	10	5	-10	15	30	5	25
1543	1092	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	0	20	25	25	60	50	5	10	10	30	15	35	50
1544	1131	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	15	0	0	10	10	15	10	10	0	-5	15	30	45	45
1545	1165	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	5	10	15	15	55	50	10	-5	10	25	30	35	40
1546	1181	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	0	15	0	15	20	30	15	0	0	5	20	30	35	30
1547	1206	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	0	0	0	15	30	40	5	5	10	25	15	30	30
1548	1208	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	10	-10	10	25	10	0	0	20	5	10	15	15	25
1549	1219	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	15	10	5	15	20	35	30	15	5	10	20	25	35	40
1550	1259	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	10	-5	5	5	20	10	0	5	0	10	5	5	10
1551	1268	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	10	15	25	25	45	35	5	-5	10	25	20	45	50
1552	1270	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	15	10	5	20	20	55	65	10	15	10	25	35	30	35
1553	1289	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	-5	15	5	25	20	40	30	0	5	10	20	20	45	35
1554	1296	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	20	15	35	35	40	30	-5	10	15	30	35	75	70
1555	1306	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	0	0	20	30	60	55	15	-10	10	25	25	40	40
1556	1320	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	10	5	10	10	10	10	5	10	0	5	5	20	30
1557	1325	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	0	-5	5	15	30	40	15	10	-5	15	-5	40	25
1558	1329	2015-02-16	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	0	0	0	25	15	30	40	15	15	0	10	15	40	35
1559	1001	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	15	10	10	10	10	35	40	15	0	-5	25	20	30	35
1560	1011	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	0	10	0	15	15	35	30	5	5	5	15	15	5	10
1561	1033	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	25	10	-5	5	20	35	20	10	20	-5	5	5	15	30
1562	1054	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	0	-5	10	15	15	10	0	10	-5	10	25	35	20
1563	1065	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	15	5	-10	5	15	25	25	10	10	-5	10	15	20	10
1564	1095	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	-5	-5	0	15	15	35	35	5	0	-5	15	15	20	20
1565	1099	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	15	0	10	25	20	50	55	5	5	5	15	15	35	30
1566	1114	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	10	0	10	15	25	20	-5	10	15	10	20	35	25
1567	1115	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	0	5	10	20	35	50	45	10	10	0	25	20	50	65
1568	1123	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	5	-5	20	10	30	35	5	5	15	20	30	30	15
1569	1130	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	-5	10	5	5	20	40	30	0	-5	5	20	10	30	30
1570	1159	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	10	20	20	25	35	50	0	0	20	30	15	35	25
1571	1162	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	0	10	5	25	25	15	25	10	0	10	25	20	30	35
1572	1169	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	0	5	0	10	30	25	35	15	5	0	15	20	35	35
1573	1182	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	5	10	30	25	40	35	10	-5	15	25	30	40	40
1574	1190	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	5	5	10	10	10	5	10	5	-5	10	5	30	35
1575	1210	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	15	5	10	20	25	25	25	5	5	10	15	20	20	40
1576	1221	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	5	25	50	35	45	50	5	0	25	40	35	35	45
1577	1222	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	10	0	10	10	10	15	0	5	-5	15	10	10	15
1578	1239	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	15	5	10	10	30	15	20	5	20	0	25	20	40	40
1579	1276	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	0	10	25	35	10	5	0	15	5	15	0	25	20
1580	1299	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	5	0	0	25	15	35	30	-5	10	15	25	45	35	35
1581	1312	2015-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2015-01-12	\N	\N	t	\N	\N	\N	10	10	0	15	5	10	5	-5	-5	0	10	15	15	10
1582	1018	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	5	5	10	20	25	20	45	10	0	15	25	10	40	40
1583	1023	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	5	5	15	30	15	50	40	0	5	10	35	20	35	50
1584	1053	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	5	5	10	20	20	25	25	5	-5	10	10	15	50	60
1585	1058	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	10	-5	5	10	0	0	10	10	0	5	0	15	15
1586	1070	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	0	15	15	30	35	35	0	0	10	10	20	25	40
1587	1072	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	wax removed by Dr. before test	0	10	10	20	25	25	20	10	5	-10	15	25	10	20
1588	1089	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	10	5	20	25	20	20	15	10	5	20	15	35	30
1589	1092	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	0	20	25	25	55	50	0	10	10	30	15	35	55
1590	1131	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	0	10	10	10	10	5	10	0	0	15	30	40	50
1591	1165	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	5	0	10	20	15	60	50	10	-5	10	20	30	40	45
1592	1181	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	0	15	5	20	20	30	20	0	0	10	20	30	40	35
1593	1206	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	0	0	0	20	30	45	5	10	10	30	15	35	35
1594	1208	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	10	-10	10	25	15	0	0	15	5	15	15	20	25
1595	1219	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	10	10	15	20	35	25	20	0	10	20	25	40	35
1596	1259	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	15	-5	10	5	20	10	0	10	0	10	10	10	15
1597	1268	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	15	15	25	20	50	35	5	-5	15	25	20	50	45
1598	1270	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	10	5	20	30	55	70	5	15	10	25	40	35	35
1599	1296	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	20	20	35	35	40	35	-10	15	15	35	35	70	65
1600	1306	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	5	0	0	20	30	60	55	20	-10	10	25	25	35	40
1601	1320	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	5	5	5	10	15	10	10	5	10	0	5	0	25	25
1602	1325	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	5	5	-5	10	15	35	40	15	5	5	15	-5	40	25
1603	1329	2016-02-11	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	-5	5	0	20	15	30	45	15	20	0	5	15	40	35
1604	1001	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	15	10	10	20	30	45	15	0	-5	25	20	30	35
1605	1011	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	-5	10	0	10	15	30	35	0	0	5	15	15	10	15
1606	1033	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	20	10	-5	5	15	40	20	5	25	-5	15	5	20	30
1607	1054	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	-5	-10	10	15	15	10	0	10	-5	10	25	40	20
1608	1065	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	10	-10	5	20	25	30	15	5	-5	15	20	25	10
1609	1095	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	-10	0	0	10	15	35	40	5	0	-5	15	20	15	20
1610	1099	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	0	10	30	20	45	50	10	0	5	15	15	35	35
1611	1114	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	10	0	15	20	30	15	-5	10	20	10	20	40	25
1612	1115	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	0	5	15	20	35	55	40	15	10	0	25	25	50	60
1613	1123	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	5	-5	25	10	25	40	5	5	15	15	30	35	15
1614	1159	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	15	20	20	25	40	55	5	-5	20	30	15	35	20
1615	1169	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	0	0	0	10	30	20	40	15	0	0	15	15	35	40
1616	1182	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	5	5	10	30	20	45	40	10	0	15	25	30	45	45
1617	1190	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	10	5	15	10	10	5	10	5	-5	10	10	30	30
1618	1210	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	0	10	25	25	25	30	0	5	10	15	15	15	40
1619	1221	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	5	25	50	35	50	50	5	0	25	40	35	30	45
1620	1222	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	5	5	0	10	10	10	10	0	10	-5	15	10	10	20
1621	1239	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	5	10	10	25	20	25	5	20	0	25	25	45	45
1622	1247	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	10	5	25	20	20	25	0	10	10	20	20	25	20
1623	1276	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	0	10	30	35	15	10	0	15	5	15	0	20	25
1624	1299	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	0	0	-5	25	15	40	25	-10	10	15	20	40	40	35
1625	1302	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	15	10	5	15	25	20	25	10	0	5	15	20	40	45
1626	1312	2016-02-22	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2016-01-06	\N	\N	t	\N	\N	\N	10	15	0	15	5	15	10	0	-10	0	15	15	20	5
1627	1018	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	5	5	10	20	30	25	50	10	-5	15	25	15	35	45
1628	1022	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	5	20	35	25	40	25	10	10	10	30	20	30	25
1629	1023	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	5	5	20	30	15	55	40	0	5	10	35	20	30	50
1630	1046	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	5	10	10	20	20	60	45	15	10	5	15	25	45	30
1631	1053	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	5	10	10	20	30	25	25	5	-5	10	10	15	45	60
1632	1058	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	10	-5	5	10	0	5	5	15	0	10	0	10	20
1633	1070	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	0	15	15	30	30	35	-5	0	10	10	20	30	40
1634	1131	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	15	0	10	10	10	10	5	15	0	5	15	30	40	50
1635	1165	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	5	5	15	20	15	65	45	5	0	10	25	35	45	50
1636	1177	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	5	5	15	25	15	10	10	10	0	10	15	25	25
1637	1181	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	0	15	5	25	20	30	15	0	0	10	25	30	40	40
1638	1206	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	0	0	0	15	35	50	10	10	10	30	15	35	35
1639	1219	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	15	15	10	15	20	40	25	20	0	10	20	25	45	35
1640	1259	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	20	-5	10	0	25	15	0	10	0	10	10	15	10
1641	1268	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	15	15	15	35	20	50	40	5	-5	10	25	20	50	45
1642	1270	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	20	10	5	20	30	55	70	10	15	10	20	40	35	30
1643	1289	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	-5	20	5	20	20	40	30	5	5	20	20	25	50	35
1644	1306	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	5	-5	0	20	35	60	50	20	-10	10	25	25	40	40
1645	1320	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	0	5	5	10	15	15	10	5	10	0	5	0	25	30
1646	1329	2017-02-13	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	-5	5	0	25	15	35	45	15	20	0	10	25	40	40
1647	1001	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	10	10	10	20	30	40	20	0	-10	20	20	30	30
1648	1033	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	20	10	0	5	15	35	25	10	25	-10	15	5	25	35
1649	1065	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	5	10	-10	5	20	30	30	20	10	-5	15	20	25	10
1650	1095	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	-10	-5	0	10	20	40	35	5	0	-5	15	20	20	20
1651	1099	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	15	5	10	35	20	50	55	15	-5	5	15	15	30	35
1652	1114	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	10	0	20	20	30	20	-5	10	20	10	20	40	25
1653	1115	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	0	0	15	20	35	60	45	15	15	0	25	25	50	65
1654	1123	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	15	10	-5	25	15	25	35	5	5	15	15	35	30	15
1655	1130	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	0	5	5	5	20	45	35	0	-5	5	15	5	35	35
1656	1169	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	0	5	5	10	30	25	45	15	-5	0	15	15	35	40
1657	1182	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	5	10	35	25	40	45	10	5	10	25	30	50	45
1658	1190	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	15	10	10	15	10	15	0	5	5	-5	10	10	30	30
1659	1210	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	15	0	10	30	25	30	25	5	0	15	20	15	20	35
1660	1221	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	0	25	50	35	50	55	5	0	25	40	35	35	45
1661	1222	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	0	5	0	10	15	15	10	0	10	-5	15	15	5	20
1662	1239	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	15	10	15	10	25	20	30	5	20	0	25	30	45	45
1663	1247	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	5	10	5	25	20	25	30	0	15	10	20	20	25	25
1664	1276	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	0	10	30	35	10	10	-5	15	5	15	0	20	30
1665	1299	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	0	0	-5	25	15	45	20	-10	5	20	20	40	45	35
1666	1302	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	15	10	5	15	25	20	25	10	0	0	15	20	40	45
1667	1312	2017-02-27	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2017-01-07	\N	\N	t	\N	\N	\N	10	15	0	20	5	20	15	5	-10	0	15	15	15	5
1668	1018	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	5	5	10	20	35	25	55	10	-5	15	20	15	30	45
1669	1022	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	5	20	35	25	45	25	10	15	10	30	15	30	30
1670	1023	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	5	5	20	35	15	60	40	5	5	15	35	25	35	55
1671	1046	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	0	15	5	20	20	65	45	15	10	5	15	25	50	30
1672	1070	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	0	15	15	35	30	30	-5	0	10	10	25	30	40
1673	1089	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	5	5	20	35	25	20	10	10	5	20	15	30	30
1674	1131	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	-5	10	10	15	15	0	15	5	5	15	30	45	45
1675	1165	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	0	15	25	15	65	50	5	0	5	20	35	50	55
1676	1177	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	5	5	15	25	10	15	15	10	5	10	15	30	25
1677	1181	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	-5	15	5	20	20	25	10	0	5	10	25	45	45	40
1678	1206	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	0	0	5	20	35	55	10	10	10	30	15	35	40
1679	1219	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	15	15	10	15	25	45	30	20	0	10	20	25	45	35
1680	1259	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	20	-5	10	0	30	15	0	10	0	10	10	15	15
1681	1270	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	25	10	5	25	30	50	75	5	15	15	20	40	40	35
1682	1289	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	-10	20	5	20	25	40	25	10	10	20	15	25	55	35
1683	1320	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	-5	5	5	10	15	15	10	10	10	0	5	5	30	30
1684	1329	2018-02-12	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	-5	5	0	25	15	40	40	15	20	0	10	25	45	45
1685	1001	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	15	10	5	20	25	45	20	-5	-10	20	25	35	30
1686	1033	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	15	15	5	5	15	40	30	15	25	-10	15	5	25	30
1687	1065	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	5	10	-10	15	20	30	25	20	10	-5	15	20	25	5
1688	1095	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	-10	-10	0	10	20	45	40	5	0	-5	15	25	25	15
1689	1099	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	15	10	15	35	20	45	55	20	-10	5	30	15	30	35
1690	1114	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	15	0	20	15	35	20	-10	5	20	10	25	45	25
1691	1115	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	-5	-5	15	20	40	60	45	20	10	0	25	30	55	70
1692	1123	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	15	10	0	25	15	20	30	5	5	15	15	30	25	10
1693	1130	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	0	10	5	5	25	45	35	-5	0	5	20	10	35	35
1694	1162	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	0	5	5	30	25	15	30	15	0	10	30	20	25	40
1695	1168	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	5	5	-5	5	20	30	30	5	0	0	5	5	40	45
1696	1169	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	0	5	5	10	25	25	50	10	-10	5	20	15	35	40
1697	1182	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	0	10	30	25	35	45	5	5	10	35	35	55	45
1698	1190	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	15	5	10	20	10	20	0	10	10	-10	10	5	25	30
1699	1210	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	20	0	10	25	25	30	30	0	0	15	20	20	15	35
1700	1239	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	10	15	15	10	25	20	35	5	15	5	25	30	50	50
1701	1247	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	5	5	5	25	20	25	30	0	20	10	20	20	25	25
1702	1276	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	15	5	10	30	35	5	10	-10	10	5	20	0	25	35
1703	1299	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	-5	0	-5	30	15	40	15	-10	5	20	20	40	50	30
1704	1302	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	15	5	5	15	25	20	30	10	5	0	20	30	40	50
1705	1312	2018-02-23	\N	annual	Crawford Co. Public Health	R. Thoms RN	\N	Maico MA-27 #11940	2018-01-08	\N	\N	t	\N	\N	\N	5	15	0	15	5	25	15	10	-5	0	15	20	15	5
1706	1035	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Grain	\N	15	5	10	15	10	25	25	10	10	-5	10	10	15	20
1707	1062	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Elevator	\N	5	0	10	20	25	45	40	5	5	5	15	25	20	20
1708	1076	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Grain	\N	5	10	15	25	25	45	50	15	10	5	25	15	40	35
1709	1096	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Grain	\N	5	10	0	15	20	35	35	10	5	15	20	15	30	25
1710	1108	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	10	0	15	20	15	15	10	5	0	10	20	25	15	10
1711	1109	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Elevator	\N	0	5	5	15	25	35	40	0	5	0	15	15	35	30
1712	1129	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	15	0	5	20	20	35	35	10	0	5	20	20	35	30
1713	1184	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Elevator	\N	10	0	-5	10	15	25	25	15	10	0	10	5	5	5
1714	1202	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	0	5	0	10	25	35	30	0	5	10	20	25	45	45
1715	1204	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	10	0	10	15	15	20	20	5	10	0	20	10	35	35
1716	1217	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Shop	\N	5	10	5	20	20	40	35	0	0	0	15	15	40	45
1717	1220	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	5	10	15	30	30	45	40	10	5	10	25	25	35	40
1718	1269	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	10	10	5	25	20	30	35	5	10	15	20	25	50	45
1719	1281	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Elevator	\N	5	0	0	20	10	40	35	10	10	15	20	25	55	55
1720	1290	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	0	5	0	10	15	35	30	0	10	5	25	20	35	30
1721	1300	2013-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Grain	\N	5	10	10	20	20	40	35	5	0	10	20	25	35	35
1722	1002	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Elevator	\N	0	10	0	10	25	15	10	10	10	5	15	25	20	15
1723	1012	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Grain	\N	0	5	5	15	10	25	30	15	5	5	15	30	40	45
1724	1032	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Shop	\N	10	5	5	15	20	50	50	10	10	15	25	20	40	40
1725	1039	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Elevator	\N	10	5	15	30	25	40	35	5	5	10	25	25	50	45
1726	1044	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Grain	\N	10	0	-5	5	5	10	5	5	10	0	0	5	5	5
1727	1063	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	0	0	0	5	10	30	25	15	5	10	25	20	30	25
1728	1077	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	5	5	5	20	25	50	50	5	5	15	15	20	25	25
1729	1100	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	5	0	0	15	15	15	15	10	0	0	0	5	5	5
1730	1205	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Mill	\N	5	10	5	15	20	40	35	0	0	5	15	25	30	35
1731	1225	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Elevator	\N	5	5	10	25	25	15	10	0	10	5	20	20	30	30
1732	1229	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Grain	\N	0	0	5	15	20	25	25	0	10	0	10	10	15	15
1733	1244	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Elevator	\N	10	10	-5	10	5	15	15	5	10	-5	10	5	15	10
1734	1294	2013-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2013-08-17	\N	\N	t	\N	Grain	\N	5	5	5	10	20	15	15	15	5	15	25	30	45	40
1735	1035	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Grain	\N	15	5	10	20	15	25	25	15	10	0	10	10	15	20
1736	1062	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Elevator	\N	5	5	10	20	30	45	40	10	10	5	15	25	25	20
1737	1076	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Grain	\N	5	5	15	25	30	40	50	15	5	5	25	25	40	35
1738	1096	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Grain	\N	10	10	0	25	20	30	30	10	5	20	20	15	35	30
1739	1108	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	10	0	10	20	15	10	15	5	5	10	20	25	15	10
1740	1109	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Elevator	\N	0	10	5	15	20	40	45	5	0	0	20	15	35	30
1741	1129	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	20	-5	5	15	20	30	40	10	0	5	20	20	40	35
1742	1184	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Elevator	\N	10	0	-5	10	15	30	25	15	10	0	5	5	10	0
1743	1202	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	5	0	0	10	30	35	30	0	0	10	20	30	45	50
1744	1204	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	10	0	10	15	15	15	25	5	5	0	15	10	30	40
1745	1220	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	10	5	15	30	30	50	45	15	5	10	25	25	30	45
1746	1269	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	10	5	5	25	20	35	35	5	5	15	20	30	45	45
1747	1275	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	10	0	-5	10	10	10	5	10	10	0	5	0	35	40
1748	1281	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Elevator	\N	5	5	0	20	10	45	40	5	15	15	15	25	55	60
1749	1290	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	0	5	0	15	15	35	25	5	10	5	25	20	35	30
1750	1300	2014-11-05	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Grain	\N	0	10	15	25	20	45	30	5	5	10	20	30	40	30
1751	1002	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Elevator	\N	-5	5	0	10	30	15	5	15	10	5	15	25	20	10
1752	1012	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Grain	\N	-5	5	5	20	10	30	30	15	5	5	10	30	40	45
1753	1032	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Shop	\N	10	0	5	15	20	50	50	5	10	15	25	15	40	45
1754	1039	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Elevator	\N	10	5	15	25	25	35	35	5	5	10	25	25	45	45
1755	1077	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	5	5	5	20	30	50	55	5	5	15	15	20	30	25
1756	1100	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Mill	\N	0	5	0	10	15	15	20	10	5	0	5	5	5	5
1757	1225	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Elevator	\N	5	5	10	30	25	15	5	-5	10	5	25	20	25	30
1758	1229	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Grain	\N	5	-5	5	20	20	30	25	-5	15	0	10	10	10	15
1759	1244	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Elevator	\N	10	10	-5	10	5	15	20	0	15	-5	15	5	20	10
1760	1294	2014-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2014-08-16	\N	\N	t	\N	Grain	\N	0	5	5	10	20	15	20	20	5	15	25	35	40	40
1761	1035	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Grain	\N	10	10	5	20	10	20	30	15	10	0	15	10	20	25
1762	1062	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	5	5	10	20	30	50	35	10	5	5	20	25	25	25
1763	1084	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	5	5	-5	10	0	10	10	5	5	0	5	0	15	10
1764	1096	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Grain	\N	10	5	0	20	20	30	30	5	5	20	20	15	40	30
1765	1108	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	5	-5	15	20	20	10	15	0	5	10	20	25	10	10
1766	1109	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	0	5	5	20	30	45	45	0	-5	0	20	15	40	35
1767	1129	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	20	-10	10	15	25	30	35	15	5	5	25	20	45	35
1768	1128	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	5	10	5	10	10	15	10	10	0	-5	5	15	30	30
1769	1184	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	10	-5	-5	10	15	25	30	20	10	0	5	10	10	-5
1770	1202	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	5	5	-5	10	25	40	30	0	5	10	20	30	45	50
1771	1204	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	10	0	10	15	20	15	30	5	10	0	15	10	35	45
1772	1220	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	15	5	15	30	35	50	45	15	5	10	20	25	30	50
1773	1269	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	10	5	5	30	20	40	35	5	5	15	20	30	50	40
1774	1275	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	10	-5	-5	5	10	10	10	15	10	0	5	5	30	35
1775	1281	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	0	5	0	15	10	40	40	0	15	15	20	30	55	55
1776	1290	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	0	5	0	15	15	35	20	10	5	5	25	25	40	35
1777	1300	2015-11-04	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Grain	\N	0	15	15	20	20	50	30	0	0	10	20	25	40	30
1778	1002	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	-10	0	0	10	30	15	5	20	15	5	15	30	25	15
1779	1032	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Shop	\N	5	0	0	15	20	45	50	5	15	25	25	15	40	40
1780	1039	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	5	0	15	30	25	40	30	10	5	10	30	25	50	50
1781	1063	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	5	0	0	5	10	25	30	20	0	10	25	20	35	30
1782	1077	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	5	5	5	15	30	50	55	5	10	15	20	25	25	20
1783	1100	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	0	0	0	15	15	15	20	10	0	0	5	5	5	5
1784	1225	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	5	5	5	30	25	15	5	-10	10	5	25	15	25	25
1785	1229	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Grain	\N	5	-5	5	20	15	35	25	-5	15	0	10	15	10	20
1786	1244	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Elevator	\N	15	10	0	10	5	20	20	0	20	-5	15	5	20	5
1787	1294	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Grain	\N	0	5	5	10	20	20	25	20	10	15	25	35	45	45
1788	1315	2015-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2015-08-15	\N	\N	t	\N	Mill	\N	0	10	5	10	15	45	45	5	10	-5	10	10	25	25
1789	1035	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Grain	\N	10	10	10	25	15	20	25	10	15	0	15	10	15	25
1790	1062	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	10	10	10	20	30	50	40	15	5	5	20	25	30	30
1791	1084	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	10	5	-5	10	0	15	10	0	10	5	5	0	10	5
1792	1096	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Grain	\N	15	5	0	20	20	30	35	5	5	20	20	15	35	30
1793	1108	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	5	-10	15	15	15	10	15	0	5	15	20	25	15	15
1794	1109	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	-5	5	5	15	30	40	40	5	-5	0	15	10	35	35
1795	1129	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	15	-5	15	15	25	35	35	10	5	5	20	20	50	35
1796	1128	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	5	15	5	10	10	20	10	15	5	-5	5	10	30	25
1797	1184	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	10	0	-5	10	15	30	35	20	15	0	5	10	15	0
1798	1202	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	10	10	-5	15	30	35	35	5	0	10	20	35	40	45
1799	1204	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	15	0	10	15	20	15	35	10	10	0	15	10	30	50
1800	1220	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	10	5	15	30	35	55	40	15	10	10	20	25	25	45
1801	1269	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	10	5	5	30	20	40	30	5	5	15	20	35	50	40
1802	1281	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	5	5	5	15	15	35	35	-5	20	20	20	30	55	55
1803	1290	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	0	5	0	15	20	35	20	10	5	10	30	25	40	35
1804	1300	2016-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Grain	\N	5	10	10	20	20	45	30	0	0	10	20	25	35	30
1805	1002	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	-10	-5	-5	10	25	10	5	25	15	5	15	30	25	20
1806	1039	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	10	5	15	30	30	40	30	5	0	15	30	25	50	55
1807	1063	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	10	0	0	5	15	30	35	25	0	10	25	20	35	30
1808	1077	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	0	5	5	10	30	50	55	5	10	15	20	25	20	20
1809	1205	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	5	10	0	15	20	45	40	0	0	5	15	20	35	35
1810	1225	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	5	5	5	40	25	15	5	-10	15	5	20	15	25	25
1811	1229	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Grain	\N	0	-5	5	20	20	35	30	-5	20	-5	10	15	5	20
1812	1244	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Elevator	\N	15	15	0	10	10	15	25	5	20	-5	15	10	25	5
1813	1294	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Grain	\N	-5	5	5	10	20	15	25	15	10	20	25	40	50	45
1814	1315	2016-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2016-08-20	\N	\N	t	\N	Mill	\N	-5	10	5	10	15	50	50	5	5	-5	10	5	20	20
1815	1035	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Grain	\N	15	10	10	20	15	20	30	10	20	0	15	10	20	30
1816	1062	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	10	10	10	25	30	50	45	15	5	5	20	25	30	30
1817	1096	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Grain	\N	15	5	0	20	20	30	35	5	5	20	25	15	30	35
1818	1108	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	5	-10	15	20	20	5	20	5	10	15	20	25	10	10
1819	1109	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	-5	0	5	20	35	45	35	5	-5	0	15	20	40	40
1820	1129	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	20	-5	15	15	25	40	35	5	10	5	25	25	50	35
1821	1128	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	5	20	10	10	15	25	10	15	5	0	5	10	35	30
1822	1184	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	10	0	-5	10	15	35	35	20	20	0	5	10	20	-5
1823	1202	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	10	10	-10	15	25	30	40	0	0	5	20	30	35	45
1824	1204	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	15	0	10	15	20	15	40	10	10	5	25	10	35	55
1825	1220	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	10	5	15	35	35	55	45	15	10	15	20	25	30	45
1826	1227	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	10	10	0	5	5	5	10	5	5	0	5	0	30	30
1827	1269	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	10	5	5	30	20	35	25	5	5	15	20	35	50	40
1828	1275	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	5	-5	-5	5	15	15	10	15	10	0	5	-5	35	30
1829	1281	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	0	10	5	15	20	40	30	-5	20	20	20	30	60	50
1830	1300	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Grain	\N	5	15	10	20	30	40	35	0	0	15	20	30	30	30
1831	1307	2017-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	5	10	5	20	15	30	25	15	5	5	15	25	30	25
1832	1002	2017-11-13	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	-5	-5	-5	20	25	5	0	25	15	5	15	30	30	25
1833	1063	2017-11-13	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	5	0	0	10	15	25	40	25	0	5	25	20	35	25
1834	1077	2017-11-13	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	-5	5	10	10	30	55	60	0	5	15	20	25	25	20
1835	1205	2017-11-13	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	10	5	0	20	30	50	35	-5	5	5	20	25	40	40
1836	1225	2017-11-13	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	5	5	5	35	20	20	10	-5	10	5	20	15	20	25
1837	1229	2017-11-13	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Grain	\N	0	-5	5	20	25	35	35	-5	20	-5	15	25	0	25
1838	1244	2017-11-13	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Elevator	\N	15	10	0	10	5	20	25	5	20	-5	10	10	25	0
1839	1294	2017-11-13	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Grain	\N	0	5	5	10	25	10	20	10	10	15	25	40	50	40
1840	1315	2017-11-13	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2017-08-19	\N	\N	t	\N	Mill	\N	-5	10	10	10	20	55	55	5	5	0	10	10	25	15
1841	1035	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Grain	\N	15	15	10	20	15	25	30	10	20	0	15	10	25	30
1842	1062	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	10	5	5	25	30	50	50	20	0	5	15	25	35	25
1843	1096	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Grain	\N	15	0	0	25	25	30	35	5	5	20	25	15	35	40
1844	1108	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	5	-10	15	20	15	5	20	5	5	15	20	25	10	15
1845	1109	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	0	0	5	15	35	45	35	10	-5	0	20	20	35	40
1846	1128	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	5	15	10	5	15	30	15	20	5	5	5	10	30	35
1847	1184	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	10	-5	-5	10	25	40	40	25	20	0	5	20	25	0
1848	1202	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	15	5	-10	15	25	35	40	0	5	5	25	30	35	45
1849	1204	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	20	-5	10	15	30	15	35	10	10	5	25	10	35	60
1850	1220	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	10	5	10	35	30	55	50	20	10	20	20	25	30	45
1851	1227	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	5	10	5	5	10	10	10	5	5	0	5	5	30	35
1852	1269	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	10	5	10	30	20	40	25	5	5	15	25	35	45	35
1853	1275	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	5	-10	-5	5	15	15	15	15	15	5	10	-5	30	35
1854	1281	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	5	10	5	5	20	35	35	-5	20	20	20	25	65	50
1855	1300	2018-11-06	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Grain	\N	0	15	10	20	25	40	35	0	5	15	15	30	35	30
1856	1002	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	0	-10	-5	20	25	0	-5	25	15	10	15	30	25	25
1857	1020	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	5	10	5	20	15	30	25	5	5	0	10	20	15	20
1858	1039	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	10	5	15	30	30	45	35	5	-5	10	30	25	55	55
1859	1063	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	10	5	0	10	15	30	45	25	0	5	25	25	30	25
1860	1077	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	-10	5	10	10	30	60	60	0	5	15	20	30	20	25
1861	1205	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	10	5	-5	20	30	50	40	-5	5	0	20	25	40	40
1862	1225	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Elevator	\N	5	5	5	40	25	25	15	-10	15	5	30	15	25	30
1863	1229	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Grain	\N	0	-5	5	20	30	30	40	-5	20	-5	15	25	5	25
1864	1294	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Grain	\N	0	5	5	10	25	5	15	10	10	15	20	40	55	40
1865	1315	2018-11-14	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2018-08-18	\N	\N	t	\N	Mill	\N	0	10	10	10	15	60	50	5	5	0	10	10	20	20
1866	1035	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Grain	\N	15	20	10	25	20	30	35	15	20	0	15	10	30	30
1867	1096	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Grain	\N	10	0	0	25	25	35	35	10	10	20	25	15	30	40
1868	1108	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	10	-10	15	20	15	10	25	5	0	15	20	25	15	20
1869	1109	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	-5	0	5	20	35	45	30	10	-5	0	20	25	40	35
1870	1128	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	0	20	10	5	15	35	20	25	5	5	0	10	35	30
1871	1184	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	10	-5	-10	10	25	40	45	25	20	0	5	20	20	0
1872	1202	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	15	5	-10	20	25	40	35	-5	5	5	25	35	40	45
1873	1204	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	15	-5	10	10	30	20	40	10	5	0	25	10	35	65
1874	1220	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	10	5	15	40	30	50	55	25	10	20	20	25	25	45
1875	1227	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	5	10	5	5	10	15	5	5	5	5	5	5	30	40
1876	1269	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	15	5	10	35	20	35	25	5	5	15	20	35	45	30
1877	1275	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	5	-10	0	5	20	20	15	15	15	5	10	-5	35	40
1878	1281	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	5	15	10	10	20	35	40	-5	15	25	20	30	70	55
1879	1300	2019-11-07	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Grain	\N	0	15	15	20	25	40	35	5	5	20	15	35	35	30
1880	1002	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	0	-10	-5	20	25	5	0	20	10	10	15	30	30	30
1881	1020	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	5	5	5	20	10	35	30	5	10	0	15	20	15	15
1882	1039	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	10	5	20	35	30	50	35	10	-5	10	35	25	60	60
1883	1063	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	5	0	0	10	20	35	50	30	0	5	30	30	30	25
1884	1077	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	-10	5	10	5	30	60	60	0	5	15	20	25	20	25
1885	1205	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	15	5	-5	20	30	50	35	-5	10	0	20	30	45	45
1886	1225	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	0	5	5	40	20	25	20	-10	10	5	30	10	25	25
1887	1229	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Grain	\N	0	-10	5	20	25	35	40	-10	20	-5	15	25	0	20
1888	1244	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Elevator	\N	10	5	0	10	5	20	25	5	15	-5	10	10	25	-5
1889	1294	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Grain	\N	-5	5	5	10	30	5	10	10	10	15	25	50	60	45
1890	1315	2019-11-12	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2019-08-17	\N	\N	t	\N	Mill	\N	0	10	5	10	15	60	55	10	5	0	10	5	15	25
1891	1035	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Grain	\N	15	20	10	25	20	35	30	20	25	0	15	10	35	30
1892	1096	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Grain	\N	10	5	0	30	25	40	35	10	5	20	25	15	35	40
1893	1108	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Mill	\N	5	-10	15	20	15	15	25	0	0	15	20	30	10	25
1894	1109	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Elevator	\N	-5	0	5	20	35	50	35	5	-5	0	20	20	45	40
1895	1128	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Elevator	\N	0	20	10	5	15	30	25	20	5	5	0	10	40	35
1896	1184	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Elevator	\N	5	-10	-10	10	25	45	45	30	20	0	5	25	20	5
1897	1202	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Mill	\N	20	5	-10	20	30	45	40	-10	5	5	25	30	45	45
1898	1204	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Mill	\N	15	-5	10	15	30	15	35	10	10	0	25	10	40	70
1899	1227	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Elevator	\N	5	10	5	0	0	15	0	0	5	5	5	5	30	45
1900	1275	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Mill	\N	5	-10	0	5	20	25	10	15	10	5	10	-5	35	35
1901	1281	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Elevator	\N	5	15	10	10	20	30	35	-5	20	25	15	30	75	50
1902	1300	2020-11-09	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Grain	\N	5	20	15	20	30	45	40	10	5	20	15	30	35	35
1903	1002	2020-11-11	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Elevator	\N	0	-10	-5	20	30	10	-5	20	10	15	15	30	25	30
1904	1020	2020-11-11	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Elevator	\N	5	5	5	25	10	35	25	5	10	0	15	20	20	15
1905	1039	2020-11-11	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Elevator	\N	15	5	25	35	30	50	35	5	-5	10	35	30	60	65
1906	1063	2020-11-11	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Mill	\N	10	0	0	10	25	40	55	30	0	5	30	30	30	25
1907	1077	2020-11-11	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Mill	\N	-5	0	10	10	35	65	60	0	5	15	25	30	20	30
1908	1205	2020-11-11	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Mill	\N	15	0	0	20	30	55	40	-5	5	0	25	30	50	50
1909	1229	2020-11-11	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Grain	\N	0	-10	5	25	25	30	45	-10	15	-5	15	25	5	20
1910	1244	2020-11-11	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Elevator	\N	10	5	0	10	5	20	30	10	15	-5	15	10	30	-5
1911	1294	2020-11-11	\N	annual	Otter Creek Farmers Elevator	K. Dirksen COHC	\N	Tremetrics RA300 #3307	2020-08-16	\N	\N	t	\N	Grain	\N	-10	10	5	10	25	5	15	5	10	15	25	50	60	45
\.

INSERT INTO health.audiogram (audiogram_id, person_id, test_date, test_time, test_kind, tested_by, examiner, site, audiometer, calibrated_on, hours_quiet, hpd_worn, quiet_14h, room_ok, job_as_recorded, remarks)
SELECT audiogram_id, person_id, test_date, test_time, test_kind, tested_by, examiner, site, audiometer, calibrated_on, hours_quiet, hpd_worn, quiet_14h, room_ok, job_as_recorded, remarks FROM conv ORDER BY audiogram_id;
INSERT INTO health.audiogram_level (audiogram_id, ear, hz, result, db)
SELECT c.audiogram_id, v.ear, v.hz,
       CASE v.x WHEN 'NT' THEN 'not tested' WHEN 'NR' THEN 'no response' ELSE 'heard' END,
       CASE v.x WHEN 'NT' THEN NULL WHEN 'NR' THEN CASE WHEN v.hz = 8000 THEN 90 ELSE 100 END ELSE v.x::int END
  FROM conv c CROSS JOIN LATERAL (VALUES
   ('L',500,c.l500),
   ('L',1000,c.l1000),
   ('L',2000,c.l2000),
   ('L',3000,c.l3000),
   ('L',4000,c.l4000),
   ('L',6000,c.l6000),
   ('L',8000,c.l8000),
   ('R',500,c.r500),
   ('R',1000,c.r1000),
   ('R',2000,c.r2000),
   ('R',3000,c.r3000),
   ('R',4000,c.r4000),
   ('R',6000,c.r6000),
   ('R',8000,c.r8000)) v(ear,hz,x);

COPY health.audiogram_source (audiogram_id, source_file, row_ref, standing, van_year, van_test_no, raw_row) FROM stdin;
1	PSMT_export_2014-2025.csv	row 2	loaded	2014	1	1,WDCOOP,10096,CARSTENS,RANDY,19840923,04/11/2014,06:43,Holstein,B,14,Y,Y,T ROOS,MA41-20877,01/15/2014,0,10,-5,5,10,20,15,5,10,0,10,25,5,5
2	PSMT_export_2014-2025.csv	row 3	loaded	2014	2	2,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/11/2014,06:49,Holstein,B,15,N,Y,M DAHL,MA41-20877,01/15/2014,5,5,0,20,15,25,25,15,0,5,15,15,5,10
3	PSMT_export_2014-2025.csv	row 4	loaded	2014	3	3,WDCOOP,10051,CONOVER,MIGUEL,19600326,04/11/2014,06:55,Holstein,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,10,5,5,20,15,40,45,10,10,10,20,30,40,40
4	PSMT_export_2014-2025.csv	row 5	loaded	2014	4	4,WDCOOP,10105,CRAWFORD,RYAN,19750918,04/11/2014,06:59,Holstein,B,24,N,Y,J CLARK,MA41-20877,01/15/2014,15,5,5,15,10,35,35,10,5,0,5,15,30,25
5	PSMT_export_2014-2025.csv	row 6	loaded	2014	5	5,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/11/2014,07:08,Holstein,B,16,N,Y,J CLARK,MA41-20877,01/15/2014,10,5,5,20,15,35,35,5,5,5,15,20,35,35
6	PSMT_export_2014-2025.csv	row 7	loaded	2014	6	6,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/11/2014,07:11,Holstein,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,5,10,5,10,20,35,40,5,0,5,20,20,40,45
7	PSMT_export_2014-2025.csv	row 8	loaded	2014	7	7,WDCOOP,10078,EISCHEID,VERNON,19751026,04/11/2014,07:20,Holstein,B,15,N,Y,M DAHL,MA41-20877,01/15/2014,10,10,5,20,15,20,15,5,5,5,15,20,15,15
8	PSMT_export_2014-2025.csv	row 9	loaded	2014	8	8,WDCOOP,10144,GRELL,STEVEN,19880306,04/11/2014,07:25,Holstein,B,15,N,Y,M DAHL,MA41-20877,01/15/2014,5,10,-5,5,5,5,5,0,10,-5,0,10,10,5
9	PSMT_export_2014-2025.csv	row 10	loaded	2014	9	9,WDCOOP,10021,HAAS,BLAKE,19601021,04/11/2014,07:28,Holstein,B,14,Y,Y,M DAHL,MA41-20877,01/15/2014,10,5,10,25,20,30,35,0,10,10,15,25,55,55
10	PSMT_export_2014-2025.csv	row 11	loaded	2014	10	10,WDCOOP,10032,HERNANDEZ,MIGUEL,19560712,04/11/2014,07:36,Holstein,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,5,5,10,20,25,45,45,10,5,0,5,15,35,40
11	PSMT_export_2014-2025.csv	row 12	loaded	2014	11	11,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/11/2014,07:41,Holstein,B,3,Y,Y,T ROOS,MA41-20877,01/15/2014,10,5,5,15,25,35,35,5,5,5,15,30,20,20
12	PSMT_export_2014-2025.csv	row 13	loaded	2014	12	12,WDCOOP,10076,KOCK,TREVOR,19790327,04/11/2014,07:50,Holstein,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,15,0,-5,15,10,30,30,15,5,0,15,10,20,25
13	PSMT_export_2014-2025.csv	row 14	loaded	2014	13	13,WDCOOP,10135,LAHR,GLENN,19700623,04/11/2014,07:55,Holstein,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,0,10,5,20,25,35,35,0,10,0,20,15,35,30
14	PSMT_export_2014-2025.csv	row 15	loaded	2014	14	14,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/11/2014,07:58,Holstein,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,15,5,5,15,25,20,20,10,0,0,10,15,35,35
15	PSMT_export_2014-2025.csv	row 16	loaded	2014	15	15,WDCOOP,10045,MAHNKE,COREY,19670907,04/11/2014,08:04,Holstein,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,5,10,0,10,25,35,30,5,0,0,15,15,20,15
16	PSMT_export_2014-2025.csv	row 17	loaded	2014	16	16,WDCOOP,10067,MEGGERS,LEON,19630225,04/11/2014,08:14,Holstein,B,14,Y,Y,J CLARK,MA41-20877,01/15/2014,5,0,5,20,15,15,15,0,5,5,15,20,20,25
17	PSMT_export_2014-2025.csv	row 18	loaded	2014	17	17,WDCOOP,10124,NEPPL,DUSTIN,19791201,04/11/2014,08:17,Holstein,B,14,Y,Y,J CLARK,MA41-20877,01/15/2014,15,10,0,0,5,30,30,15,10,0,10,5,15,10
18	PSMT_export_2014-2025.csv	row 19	loaded	2014	18	18,WDCOOP,10082,NORDSTROM,RYAN,19600917,04/11/2014,08:24,Holstein,B,3,Y,Y,J CLARK,MA41-20877,01/15/2014,5,10,10,25,30,45,50,15,5,10,15,20,45,40
19	PSMT_export_2014-2025.csv	row 20	loaded	2014	19	19,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/11/2014,08:28,Holstein,B,14,N,Y,M DAHL,MA41-20877,01/15/2014,0,5,0,15,15,20,25,10,0,5,25,15,25,25
20	PSMT_export_2014-2025.csv	row 21	loaded	2014	20	20,WDCOOP,10054,REYES,NEIL,19731124,04/11/2014,08:35,Holstein,B,14,N,Y,M DAHL,MA41-20877,01/15/2014,10,10,-5,10,15,35,35,10,10,0,10,15,30,25
21	PSMT_export_2014-2025.csv	row 22	loaded	2014	21	21,WDCOOP,10052,ROHWER,JUAN,19590408,04/11/2014,08:41,Holstein,B,15,N,Y,T ROOS,MA41-20877,01/15/2014,10,5,15,30,25,40,40,10,5,0,15,10,40,35
22	PSMT_export_2014-2025.csv	row 23	loaded	2014	22	22,WDCOOP,10012,ROHWER,MARVIN,19570831,04/11/2014,08:50,Holstein,B,15,N,Y,M DAHL,MA41-20877,01/15/2014,5,5,20,25,30,25,30,5,10,5,20,20,35,40
23	PSMT_export_2014-2025.csv	row 24	loaded	2014	23	23,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/11/2014,08:54,Holstein,B,14,Y,Y,T ROOS,MA41-20877,01/15/2014,5,5,0,20,15,25,25,5,10,10,25,25,45,50
24	PSMT_export_2014-2025.csv	row 25	loaded	2014	24	24,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/11/2014,08:58,Holstein,B,14,N,Y,M DAHL,MA41-20877,01/15/2014,10,0,5,30,15,40,45,0,10,15,20,25,30,25
25	PSMT_export_2014-2025.csv	row 26	loaded	2014	25	25,WDCOOP,10028,TIGGES,COREY,19510220,04/11/2014,09:07,Holstein,B,3,Y,Y,J CLARK,MA41-20877,01/15/2014,10,5,15,25,25,45,40,0,10,20,25,35,35,35
26	PSMT_export_2014-2025.csv	row 27	loaded	2014	26	26,WDCOOP,10042,VONNAHME,MEGAN,19580517,04/11/2014,09:10,Holstein,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,10,0,15,25,25,35,30,5,0,10,20,20,55,50
27	PSMT_export_2014-2025.csv	row 28	loaded	2014	27	27,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/11/2014,09:18,Holstein,B,16,N,Y,J CLARK,MA41-20877,01/15/2014,15,10,5,20,20,25,20,0,10,15,20,20,20,15
28	PSMT_export_2014-2025.csv	row 29	loaded	2014	28	28,WDCOOP,10095,WINTER,KEVIN,19660218,04/11/2014,09:24,Holstein,B,2,Y,Y,J CLARK,MA41-20877,01/15/2014,5,5,5,20,20,35,35,10,5,10,25,20,30,25
29	PSMT_export_2014-2025.csv	row 30	loaded	2014	29	29,WDCOOP,10110,YOST,CURTIS,19730529,04/11/2014,09:31,Holstein,B,15,Y,Y,M DAHL,MA41-20877,01/15/2014,5,10,5,20,20,40,35,5,0,10,10,15,20,20
30	PSMT_export_2014-2025.csv	row 31	loaded	2014	30	30,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/15/2014,06:41,Schleswig,B,1,Y,Y,T ROOS,MA41-20877,01/15/2014,15,0,5,10,15,30,30,5,10,15,25,35,35,30
31	PSMT_export_2014-2025.csv	row 32	loaded	2014	31	31,WDCOOP,10148,CONOVER,HEATHER,19840427,04/15/2014,06:47,Schleswig,B,24,N,Y,M DAHL,MA41-20877,01/15/2014,5,5,5,25,15,10,5,5,0,5,20,20,30,25
32	PSMT_export_2014-2025.csv	row 33	loaded	2014	32	32,WDCOOP,10027,DOYLE,MEGAN,19590911,04/15/2014,06:55,Schleswig,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,10,5,10,25,20,30,25,10,0,0,10,15,40,35
33	PSMT_export_2014-2025.csv	row 34	loaded	2014	33	33,WDCOOP,10091,DREES,STEVEN,19680701,04/15/2014,06:59,Schleswig,B,24,N,Y,T ROOS,MA41-20877,01/15/2014,10,10,5,20,15,35,30,10,0,0,15,20,50,55
34	PSMT_export_2014-2025.csv	row 35	loaded	2014	34	34,WDCOOP,10140,EHLERS,JORGE,19611206,04/15/2014,07:04,Schleswig,B,2,Y,Y,J CLARK,MA41-20877,01/15/2014,0,5,0,25,10,25,20,5,0,5,25,20,45,45
35	PSMT_export_2014-2025.csv	row 36	loaded	2014	35	35,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/15/2014,07:14,Schleswig,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,0,5,0,20,15,25,30,10,0,5,15,30,45,50
36	PSMT_export_2014-2025.csv	row 37	loaded	2014	36	36,WDCOOP,10014,GOSCH,VERNON,19591201,04/15/2014,07:17,Schleswig,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,5,10,10,25,30,60,55,0,5,40,65,75,40,35
37	PSMT_export_2014-2025.csv	row 38	loaded	2014	37	37,WDCOOP,10093,GOTTO,TONY,19830805,04/15/2014,07:25,Schleswig,B,15,N,Y,M DAHL,MA41-20877,01/15/2014,5,0,0,10,15,10,5,5,5,5,5,5,20,15
38	PSMT_export_2014-2025.csv	row 39	loaded	2014	38	38,WDCOOP,10113,HANSEN,NATHAN,19870726,04/15/2014,07:30,Schleswig,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,10,5,0,5,15,15,10,0,10,0,5,10,5,0
39	PSMT_export_2014-2025.csv	row 40	loaded	2014	39	39,WDCOOP,10141,IRLBECK,RONALD,19750723,04/15/2014,07:34,Schleswig,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,5,0,0,10,15,25,30,5,10,5,15,20,5,10
40	PSMT_export_2014-2025.csv	row 41	loaded	2014	40	40,WDCOOP,10084,KRUSE,SCOTT,19691020,04/15/2014,07:42,Schleswig,B,14,Y,Y,M DAHL,MA41-20877,01/15/2014,5,10,15,15,20,45,40,15,5,5,25,20,25,25
41	PSMT_export_2014-2025.csv	row 42	loaded	2014	41	41,WDCOOP,10138,LAHR,DENISE,19770723,04/15/2014,07:46,Schleswig,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,5,5,0,15,10,20,15,10,0,0,15,10,35,40
42	PSMT_export_2014-2025.csv	row 43	loaded	2014	42	42,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/15/2014,07:53,Schleswig,B,16,N,Y,J CLARK,MA41-20877,01/15/2014,10,10,5,15,20,25,30,15,5,-5,10,15,30,30
43	PSMT_export_2014-2025.csv	row 44	loaded	2014	43	43,WDCOOP,10089,MORALES,KEVIN,19711021,04/15/2014,08:00,Schleswig,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,10,0,-5,10,10,30,25,5,10,10,15,15,30,25
44	PSMT_export_2014-2025.csv	row 45	loaded	2014	44	44,WDCOOP,10046,RICKERS,LARRY,19590323,04/15/2014,08:06,Schleswig,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,10,10,10,30,20,35,40,0,5,10,20,30,45,40
45	PSMT_export_2014-2025.csv	row 46	loaded	2014	45	45,WDCOOP,10155,SCHAU,JASON,19860617,04/15/2014,08:12,Schleswig,B,15,N,Y,M DAHL,MA41-20877,01/15/2014,10,5,-5,10,10,15,10,5,0,-5,0,10,15,10
46	PSMT_export_2014-2025.csv	row 47	loaded	2014	46	46,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/15/2014,08:17,Schleswig,B,14,N,Y,M DAHL,MA41-20877,01/15/2014,15,5,5,15,20,40,35,5,0,5,15,25,35,35
47	PSMT_export_2014-2025.csv	row 48	loaded	2014	47	47,WDCOOP,10116,THIESSEN,GLENN,19630710,04/15/2014,08:25,Schleswig,B,15,Y,Y,J CLARK,MA41-20877,01/15/2014,5,5,0,10,20,30,30,5,10,5,15,20,40,40
48	PSMT_export_2014-2025.csv	row 49	loaded	2014	48	48,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/15/2014,08:32,Schleswig,B,2,Y,Y,J CLARK,MA41-20877,01/15/2014,10,10,5,15,25,30,35,0,0,5,25,20,25,25
49	PSMT_export_2014-2025.csv	row 50	loaded	2014	49	49,WDCOOP,10023,BENGTSON,TONY,19621215,04/22/2014,06:44,Galva,B,14,N,Y,T ROOS,MA41-20877,01/15/2014,10,5,0,20,15,20,15,5,10,5,15,10,35,30
50	PSMT_export_2014-2025.csv	row 51	loaded	2014	50	50,WDCOOP,10061,EHLERS,MERLIN,19660814,04/22/2014,06:48,Galva,B,14,Y,Y,J CLARK,MA41-20877,01/15/2014,15,5,5,25,20,35,35,10,5,10,25,25,35,40
51	PSMT_export_2014-2025.csv	row 52	loaded	2014	51	51,WDCOOP,10122,FRAHM,SHANE,19790211,04/22/2014,06:54,Galva,B,24,Y,Y,M DAHL,MA41-20877,01/15/2014,0,10,0,5,10,35,40,10,5,5,15,20,5,0
52	PSMT_export_2014-2025.csv	row 53	loaded	2014	52	52,WDCOOP,10039,GRONAU,CHAD,19611205,04/22/2014,07:02,Galva,B,15,N,Y,T ROOS,MA41-20877,01/15/2014,5,5,10,25,20,50,45,0,0,15,20,15,35,40
53	PSMT_export_2014-2025.csv	row 54	loaded	2014	53	53,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/22/2014,07:04,Galva,B,14,Y,Y,J CLARK,MA41-20877,01/15/2014,10,0,5,15,20,35,30,0,0,0,10,15,60,60
54	PSMT_export_2014-2025.csv	row 55	loaded	2014	54	54,WDCOOP,10152,IRLBECK,SHANE,19880917,04/22/2014,07:12,Galva,B,2,Y,Y,M DAHL,MA41-20877,01/15/2014,10,10,0,5,15,20,25,5,10,0,15,10,15,10
55	PSMT_export_2014-2025.csv	row 56	loaded	2014	55	55,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/22/2014,07:18,Galva,B,2,Y,Y,J CLARK,MA41-20877,01/15/2014,5,5,-5,5,5,10,5,15,10,5,10,15,5,10
56	PSMT_export_2014-2025.csv	row 57	loaded	2014	56	56,WDCOOP,10106,KUEHL,MERLIN,19780126,04/22/2014,07:22,Galva,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,10,5,5,15,25,40,35,5,0,-5,5,20,20,25
57	PSMT_export_2014-2025.csv	row 58	loaded	2014	57	57,WDCOOP,10156,LENZ,RUSSELL,19851028,04/22/2014,07:28,Galva,B,15,N,Y,M DAHL,MA41-20877,01/15/2014,15,10,-5,10,5,15,20,5,0,5,10,10,20,15
58	PSMT_export_2014-2025.csv	row 59	loaded	2014	58	58,WDCOOP,10031,NAEVE,TODD,19651203,04/22/2014,07:34,Galva,B,16,N,Y,J CLARK,MA41-20877,01/15/2014,10,5,0,15,15,30,35,10,0,5,20,15,35,35
59	PSMT_export_2014-2025.csv	row 60	loaded	2014	59	59,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/22/2014,07:43,Galva,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,15,0,10,25,25,45,45,10,10,10,15,15,50,45
60	PSMT_export_2014-2025.csv	row 61	loaded	2014	60	60,WDCOOP,10075,SIEVERS,ALAN,19670904,04/22/2014,07:47,Galva,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,5,0,10,15,15,25,25,15,5,5,20,25,30,30
61	PSMT_export_2014-2025.csv	row 62	loaded	2014	61	61,WDCOOP,10029,TEUT,TODD,19590422,04/22/2014,07:53,Galva,B,14,N,Y,T ROOS,MA41-20877,01/15/2014,10,10,10,20,30,50,55,15,10,5,25,15,55,55
62	PSMT_export_2014-2025.csv	row 63	loaded	2014	62	62,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/22/2014,08:02,Galva,B,14,N,Y,T ROOS,MA41-20877,01/15/2014,0,5,10,10,15,40,40,10,5,5,25,15,20,15
63	PSMT_export_2014-2025.csv	row 64	loaded	2014	63	63,WDCOOP,10019,UMLAND,RYAN,19650403,04/22/2014,08:07,Galva,B,14,N,Y,T ROOS,MA41-20877,01/15/2014,0,10,5,20,20,20,15,15,10,10,25,25,45,50
64	PSMT_export_2014-2025.csv	row 65	loaded	2014	64	64,WDCOOP,10034,VEGA,DUSTIN,19570323,04/22/2014,08:13,Galva,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,10,5,5,25,20,35,40,15,5,10,25,20,50,55
65	PSMT_export_2014-2025.csv	row 66	loaded	2014	65	65,WDCOOP,10018,VEGA,DYLAN,19560306,04/22/2014,08:20,Galva,B,16,N,Y,T ROOS,MA41-20877,01/15/2014,0,5,10,25,20,65,65,5,10,5,20,25,50,55
66	PSMT_export_2014-2025.csv	row 67	loaded	2014	66	66,WDCOOP,10130,WESSEL,KENNETH,19691013,04/22/2014,08:22,Galva,B,24,Y,Y,J CLARK,MA41-20877,01/15/2014,10,5,5,10,15,30,35,0,5,5,15,20,40,45
67	PSMT_export_2014-2025.csv	row 68	loaded	2014	67	67,WDCOOP,10064,BUELT,PAMELA,19761107,04/30/2014,06:43,Cushing,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,15,5,0,20,15,45,45,15,10,5,20,15,20,25
68	PSMT_export_2014-2025.csv	row 69	loaded	2014	68	68,WDCOOP,10085,DOSE,BRUCE,19700925,04/30/2014,06:49,Cushing,B,14,N,Y,J CLARK,MA41-20877,01/15/2014,5,5,-5,10,5,25,25,5,10,10,15,25,45,50
69	PSMT_export_2014-2025.csv	row 70	loaded	2014	69	69,WDCOOP,10132,HAAS,LYLE,19570820,04/30/2014,06:54,Cushing,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,5,10,10,25,15,55,55,5,10,10,20,25,45,45
70	PSMT_export_2014-2025.csv	row 71	loaded	2014	70	70,WDCOOP,10158,HERNANDEZ,ELDON,19830807,04/30/2014,07:01,Cushing,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,5,0,5,5,5,10,5,5,10,0,15,10,25,20
71	PSMT_export_2014-2025.csv	row 72	loaded	2014	71	71,WDCOOP,10120,LAHR,KEVIN,19820515,04/30/2014,07:05,Cushing,B,24,Y,Y,M DAHL,MA41-20877,01/15/2014,5,0,5,0,0,15,10,10,10,10,15,10,10,5
72	PSMT_export_2014-2025.csv	row 73	loaded	2014	72	72,WDCOOP,10133,LEINEN,JESSICA,19700218,04/30/2014,07:12,Cushing,B,15,N,Y,M DAHL,MA41-20877,01/15/2014,0,0,-5,5,20,30,35,15,5,0,25,10,40,45
73	PSMT_export_2014-2025.csv	row 74	loaded	2014	73	73,WDCOOP,10056,LENZ,JULIE,19640502,04/30/2014,07:17,Cushing,B,14,N,Y,M DAHL,MA41-20877,01/15/2014,15,0,10,20,20,45,40,15,10,0,20,15,45,50
74	PSMT_export_2014-2025.csv	row 75	loaded	2014	74	74,WDCOOP,10035,MURPHY,DYLAN,19650624,04/30/2014,07:26,Cushing,B,14,N,Y,T ROOS,MA41-20877,01/15/2014,5,5,5,15,20,50,50,15,10,10,15,15,25,20
75	PSMT_export_2014-2025.csv	row 76	loaded	2014	75	75,WDCOOP,10049,MURPHY,LOGAN,19600905,04/30/2014,07:31,Cushing,B,16,N,Y,M DAHL,MA41-20877,01/15/2014,0,5,10,20,15,45,50,5,5,15,20,20,40,45
76	PSMT_export_2014-2025.csv	row 77	loaded	2014	76	76,WDCOOP,10102,NEPPL,LAVERN,19540914,04/30/2014,07:37,Cushing,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,10,10,10,25,20,55,50,5,0,15,30,35,45,45
77	PSMT_export_2014-2025.csv	row 78	loaded	2014	77	77,WDCOOP,10057,OHLENDORF,AMY,19630206,04/30/2014,07:40,Cushing,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,5,5,-5,10,15,35,35,5,10,5,20,20,35,35
78	PSMT_export_2014-2025.csv	row 79	loaded	2014	78	78,WDCOOP,10111,PETERSEN,DOUG,19651215,04/30/2014,07:50,Cushing,B,15,N,Y,J CLARK,MA41-20877,01/15/2014,5,10,5,20,25,40,40,0,0,5,20,15,45,45
79	PSMT_export_2014-2025.csv	row 80	loaded	2014	79	79,WDCOOP,10065,TEUT,RANDY,19650606,04/30/2014,07:56,Cushing,B,3,Y,Y,M DAHL,MA41-20877,01/15/2014,15,5,0,10,15,40,45,15,5,10,25,20,35,40
80	PSMT_export_2014-2025.csv	row 81	loaded	2014	80	80,WDCOOP,10040,VONNAHME,WADE,19660923,04/30/2014,08:02,Cushing,B,14,N,Y,M DAHL,MA41-20877,01/15/2014,15,10,10,25,30,30,25,5,10,5,15,20,20,15
81	PSMT_export_2014-2025.csv	row 82	loaded	2014	81	81,WDCOOP,10104,WENGER,MARK,19541114,04/30/2014,08:07,Cushing,B,16,N,Y,T ROOS,MA41-20877,01/15/2014,5,5,15,25,25,55,60,10,0,10,20,20,35,35
82	PSMT_export_2014-2025.csv	row 83	loaded	2015	1	1,WDCOOP,10096,CARSTENS,RANDY,19840923,04/10/2015,06:41,Holstein,A,15,N,Y,J CLARK,MA41-20877,01/16/2015,0,5,-5,0,10,15,15,5,10,0,10,25,5,10
83	PSMT_export_2014-2025.csv	row 84	loaded	2015	2	2,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/10/2015,06:48,Holstein,A,1,N,Y,J CLARK,MA41-20877,01/16/2015,5,5,0,25,15,30,30,15,0,5,15,15,5,15
84	PSMT_export_2014-2025.csv	row 85	loaded	2015	3	3,WDCOOP,10051,CONOVER,MIGUEL,19600326,04/10/2015,06:54,Holstein,A,15,Y,Y,M DAHL,MA41-20877,01/16/2015,10,5,5,20,15,45,45,5,5,10,20,30,40,40
85	PSMT_export_2014-2025.csv	row 86	loaded	2015	4	4,WDCOOP,10105,CRAWFORD,RYAN,19750918,04/10/2015,07:01,Holstein,A,0,Y,Y,T ROOS,MA41-20877,01/16/2015,10,10,5,15,10,40,30,5,0,0,5,15,30,20
86	PSMT_export_2014-2025.csv	row 87	loaded	2015	5	5,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/10/2015,07:05,Holstein,A,4,N,Y,J CLARK,MA41-20877,01/16/2015,10,5,5,20,20,40,35,0,5,10,15,20,40,35
87	PSMT_export_2014-2025.csv	row 88	loaded	2015	6	6,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/10/2015,07:14,Holstein,A,4,Y,Y,M DAHL,MA41-20877,01/16/2015,5,5,5,15,20,30,35,5,0,10,20,25,35,40
88	PSMT_export_2014-2025.csv	row 89	loaded	2015	7	7,WDCOOP,10078,EISCHEID,VERNON,19751026,04/10/2015,07:19,Holstein,A,2,Y,Y,T ROOS,MA41-20877,01/16/2015,10,10,5,25,15,20,15,5,5,10,15,20,15,15
89	PSMT_export_2014-2025.csv	row 90	loaded	2015	8	8,WDCOOP,10144,GRELL,STEVEN,19880306,04/10/2015,07:26,Holstein,A,15,N,Y,T ROOS,MA41-20877,01/16/2015,5,15,-5,10,5,5,0,-5,15,0,0,10,10,10
90	PSMT_export_2014-2025.csv	row 91	loaded	2015	9	9,WDCOOP,10021,HAAS,BLAKE,19601021,04/10/2015,07:31,Holstein,A,15,N,Y,J CLARK,MA41-20877,01/16/2015,10,5,10,25,25,30,30,5,10,10,15,20,60,55
91	PSMT_export_2014-2025.csv	row 92	loaded	2015	10	10,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/10/2015,07:38,Holstein,A,3,N,Y,J CLARK,MA41-20877,01/16/2015,10,5,5,10,25,30,35,5,5,5,20,30,20,25
92	PSMT_export_2014-2025.csv	row 93	loaded	2015	11	11,WDCOOP,10076,KOCK,TREVOR,19790327,04/10/2015,07:44,Holstein,A,4,Y,Y,J CLARK,MA41-20877,01/16/2015,15,-5,0,15,10,30,25,20,5,0,15,10,20,25
93	PSMT_export_2014-2025.csv	row 94	loaded	2015	12	12,WDCOOP,10135,LAHR,GLENN,19700623,04/10/2015,07:48,Holstein,A,1,N,Y,J CLARK,MA41-20877,01/16/2015,0,10,5,20,25,40,35,0,10,0,30,15,35,30
94	PSMT_export_2014-2025.csv	row 95	loaded	2015	13	13,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/10/2015,07:53,Holstein,A,1,N,Y,J CLARK,MA41-20877,01/16/2015,15,10,5,15,25,20,20,10,5,0,10,15,35,30
95	PSMT_export_2014-2025.csv	row 96	loaded	2015	14	14,WDCOOP,10045,MAHNKE,COREY,19670907,04/10/2015,08:01,Holstein,A,15,N,Y,J CLARK,MA41-20877,01/16/2015,5,10,0,10,30,40,35,0,0,0,15,10,20,15
96	PSMT_export_2014-2025.csv	row 97	loaded	2015	15	15,WDCOOP,10124,NEPPL,DUSTIN,19791201,04/10/2015,08:07,Holstein,A,3,Y,Y,J CLARK,MA41-20877,01/16/2015,15,10,0,0,5,35,35,10,10,0,15,10,15,10
97	PSMT_export_2014-2025.csv	row 98	loaded	2015	16	16,WDCOOP,10082,NORDSTROM,RYAN,19600917,04/10/2015,08:13,Holstein,A,14,Y,Y,J CLARK,MA41-20877,01/16/2015,10,10,10,30,30,50,55,15,10,10,15,20,45,35
98	PSMT_export_2014-2025.csv	row 99	loaded	2015	17	17,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/10/2015,08:19,Holstein,A,4,Y,Y,M DAHL,MA41-20877,01/16/2015,0,0,0,15,15,20,25,10,5,5,25,15,25,30
99	PSMT_export_2014-2025.csv	row 100	loaded	2015	18	18,WDCOOP,10054,REYES,NEIL,19731124,04/10/2015,08:26,Holstein,A,2,N,Y,T ROOS,MA41-20877,01/16/2015,5,15,-5,10,20,35,30,10,10,0,10,20,30,25
100	PSMT_export_2014-2025.csv	row 101	loaded	2015	19	19,WDCOOP,10052,ROHWER,JUAN,19590408,04/10/2015,08:29,Holstein,A,0,Y,Y,M DAHL,MA41-20877,01/16/2015,10,10,15,30,30,45,40,10,5,0,15,15,40,40
101	PSMT_export_2014-2025.csv	row 102	loaded	2015	20	20,WDCOOP,10012,ROHWER,MARVIN,19570831,04/10/2015,08:35,Holstein,A,14,Y,Y,J CLARK,MA41-20877,01/16/2015,5,5,20,25,30,25,30,5,5,5,20,20,40,35
102	PSMT_export_2014-2025.csv	row 103	loaded	2015	21	21,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/10/2015,08:41,Holstein,A,14,Y,Y,M DAHL,MA41-20877,01/16/2015,10,5,0,25,20,25,30,5,10,10,30,30,45,45
103	PSMT_export_2014-2025.csv	row 104	loaded	2015	22	22,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/10/2015,08:46,Holstein,A,1,Y,Y,T ROOS,MA41-20877,01/16/2015,5,0,5,30,20,40,50,5,10,15,20,25,35,30
104	PSMT_export_2014-2025.csv	row 105	loaded	2015	23	23,WDCOOP,10163,THIESSEN,ROGER,19690518,04/10/2015,08:54,Holstein,B,2,Y,Y,J CLARK,MA41-20877,01/16/2015,15,10,10,10,15,30,35,10,0,5,20,15,45,45
105	PSMT_export_2014-2025.csv	row 106	loaded	2015	24	24,WDCOOP,10028,TIGGES,COREY,19510220,04/10/2015,08:58,Holstein,A,14,N,Y,M DAHL,MA41-20877,01/16/2015,5,5,15,25,25,40,40,5,10,20,30,35,35,40
106	PSMT_export_2014-2025.csv	row 107	loaded	2015	25	25,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/10/2015,09:08,Holstein,A,1,N,Y,M DAHL,MA41-20877,01/16/2015,15,15,5,20,20,25,15,0,15,15,25,25,25,15
107	PSMT_export_2014-2025.csv	row 108	loaded	2015	26	26,WDCOOP,10095,WINTER,KEVIN,19660218,04/10/2015,09:14,Holstein,A,3,N,Y,T ROOS,MA41-20877,01/16/2015,0,5,5,15,20,40,35,10,0,10,25,20,30,25
108	PSMT_export_2014-2025.csv	row 109	loaded	2015	27	27,WDCOOP,10110,YOST,CURTIS,19730529,04/10/2015,09:16,Holstein,A,2,N,Y,M DAHL,MA41-20877,01/16/2015,10,10,5,20,20,45,40,5,0,10,10,15,25,25
109	PSMT_export_2014-2025.csv	row 110	loaded	2015	28	28,WDCOOP,10148,CONOVER,HEATHER,19840427,04/15/2015,06:44,Schleswig,A,1,N,Y,J CLARK,MA41-20877,01/16/2015,5,5,5,25,10,15,0,5,-5,5,15,20,30,25
110	PSMT_export_2014-2025.csv	row 111	loaded	2015	29	29,WDCOOP,10027,DOYLE,MEGAN,19590911,04/15/2015,06:47,Schleswig,A,3,N,Y,T ROOS,MA41-20877,01/16/2015,5,5,10,25,15,25,20,5,5,0,15,15,35,35
111	PSMT_export_2014-2025.csv	row 112	loaded	2015	30	30,WDCOOP,10140,EHLERS,JORGE,19611206,04/15/2015,06:55,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/16/2015,5,5,0,25,10,20,20,0,0,5,25,25,45,45
112	PSMT_export_2014-2025.csv	row 113	loaded	2015	31	31,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/15/2015,06:58,Schleswig,A,4,Y,Y,M DAHL,MA41-20877,01/16/2015,0,5,0,20,15,30,35,10,0,5,15,30,50,50
113	PSMT_export_2014-2025.csv	row 114	loaded	2015	32	32,WDCOOP,10014,GOSCH,VERNON,19591201,04/15/2015,07:08,Schleswig,A,4,Y,Y,T ROOS,MA41-20877,01/16/2015,5,10,10,20,30,60,55,5,0,40,65,75,40,35
114	PSMT_export_2014-2025.csv	row 115	loaded	2015	33	33,WDCOOP,10093,GOTTO,TONY,19830805,04/15/2015,07:14,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/16/2015,5,0,0,15,15,10,0,10,10,5,5,0,15,20
115	PSMT_export_2014-2025.csv	row 116	loaded	2015	34	34,WDCOOP,10113,HANSEN,NATHAN,19870726,04/15/2015,07:16,Schleswig,A,3,N,Y,J CLARK,MA41-20877,01/16/2015,10,5,0,5,15,15,10,0,5,0,5,10,5,0
116	PSMT_export_2014-2025.csv	row 117	loaded	2015	35	35,WDCOOP,10141,IRLBECK,RONALD,19750723,04/15/2015,07:23,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/16/2015,0,0,0,10,15,20,35,10,10,5,15,20,5,10
117	PSMT_export_2014-2025.csv	row 118	loaded	2015	36	36,WDCOOP,10084,KRUSE,SCOTT,19691020,04/15/2015,07:32,Schleswig,A,1,Y,Y,T ROOS,MA41-20877,01/16/2015,5,5,15,20,20,50,45,15,0,5,30,20,20,25
118	PSMT_export_2014-2025.csv	row 119	loaded	2015	37	37,WDCOOP,10138,LAHR,DENISE,19770723,04/15/2015,07:37,Schleswig,A,2,N,Y,T ROOS,MA41-20877,01/16/2015,10,5,0,15,10,15,20,15,0,0,15,10,40,40
119	PSMT_export_2014-2025.csv	row 120	loaded	2015	38	38,WDCOOP,10165,LORENZEN,JUAN,19770501,04/15/2015,07:44,Schleswig,B,14,N,Y,J CLARK,MA41-20877,01/16/2015,10,0,5,15,20,25,25,0,5,5,15,20,30,30
120	PSMT_export_2014-2025.csv	row 121	loaded	2015	39	39,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/15/2015,07:46,Schleswig,A,15,N,Y,T ROOS,MA41-20877,01/16/2015,10,5,5,15,20,25,35,15,0,-5,10,15,35,30
121	PSMT_export_2014-2025.csv	row 122	loaded	2015	40	40,WDCOOP,10089,MORALES,KEVIN,19711021,04/15/2015,07:55,Schleswig,A,3,Y,Y,J CLARK,MA41-20877,01/16/2015,10,0,-5,15,10,35,25,5,15,10,15,10,30,30
122	PSMT_export_2014-2025.csv	row 123	loaded	2015	41	41,WDCOOP,10046,RICKERS,LARRY,19590323,04/15/2015,07:58,Schleswig,A,15,N,Y,J CLARK,MA41-20877,01/16/2015,5,10,10,25,20,40,45,0,0,10,20,35,50,45
123	PSMT_export_2014-2025.csv	row 124	loaded	2015	42	42,WDCOOP,10155,SCHAU,JASON,19860617,04/15/2015,08:08,Schleswig,A,1,N,Y,T ROOS,MA41-20877,01/16/2015,10,5,0,10,15,20,10,0,0,-5,0,10,10,10
124	PSMT_export_2014-2025.csv	row 125	loaded	2015	43	43,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/15/2015,08:13,Schleswig,A,4,N,Y,J CLARK,MA41-20877,01/16/2015,10,5,5,20,25,40,35,5,0,5,15,20,40,35
125	PSMT_export_2014-2025.csv	row 126	loaded	2015	44	44,WDCOOP,10116,THIESSEN,GLENN,19630710,04/15/2015,08:20,Schleswig,A,14,Y,Y,J CLARK,MA41-20877,01/16/2015,0,5,0,10,25,30,30,5,10,5,15,20,40,35
126	PSMT_export_2014-2025.csv	row 127	loaded	2015	45	45,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/15/2015,08:24,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/16/2015,10,5,5,15,30,30,30,5,0,5,25,25,20,20
127	PSMT_export_2014-2025.csv	row 128	loaded	2015	46	46,WDCOOP,10042,VONNAHME,MEGAN,19580517,04/15/2015,08:29,Schleswig,A,15,Y,Y,J CLARK,MA41-20877,01/16/2015,10,0,15,20,25,40,35,0,-5,10,25,20,55,55
128	PSMT_export_2014-2025.csv	row 129	loaded	2015	47	47,WDCOOP,10061,EHLERS,MERLIN,19660814,04/23/2015,06:41,Galva,A,3,Y,Y,J CLARK,MA41-20877,01/16/2015,15,0,5,25,20,35,40,10,5,10,25,25,35,40
129	PSMT_export_2014-2025.csv	row 130	loaded	2015	48	48,WDCOOP,10122,FRAHM,SHANE,19790211,04/23/2015,06:46,Galva,A,2,N,Y,J CLARK,MA41-20877,01/16/2015,0,10,0,5,20,35,40,5,5,5,15,25,5,0
130	PSMT_export_2014-2025.csv	row 131	loaded	2015	49	49,WDCOOP,10039,GRONAU,CHAD,19611205,04/23/2015,06:53,Galva,A,15,N,Y,M DAHL,MA41-20877,01/16/2015,0,5,10,25,25,55,50,0,-5,10,20,15,40,40
131	PSMT_export_2014-2025.csv	row 132	loaded	2015	50	50,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/23/2015,07:02,Galva,A,4,Y,Y,M DAHL,MA41-20877,01/16/2015,10,-5,5,10,20,30,25,-5,0,0,5,15,60,65
132	PSMT_export_2014-2025.csv	row 133	loaded	2015	51	51,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/23/2015,07:04,Galva,B,15,N,Y,T ROOS,MA41-20877,01/16/2015,0,0,-5,5,15,15,15,15,5,-5,0,10,5,10
133	PSMT_export_2014-2025.csv	row 134	loaded	2015	52	52,WDCOOP,10152,IRLBECK,SHANE,19880917,04/23/2015,07:12,Galva,A,4,N,Y,T ROOS,MA41-20877,01/16/2015,10,10,0,10,15,25,25,5,10,0,20,10,10,15
134	PSMT_export_2014-2025.csv	row 135	loaded	2015	53	53,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/23/2015,07:16,Galva,A,14,Y,Y,J CLARK,MA41-20877,01/16/2015,10,5,-5,5,5,15,5,20,10,5,10,15,10,10
135	PSMT_export_2014-2025.csv	row 136	loaded	2015	54	54,WDCOOP,10106,KUEHL,MERLIN,19780126,04/23/2015,07:23,Galva,A,15,Y,Y,T ROOS,MA41-20877,01/16/2015,10,0,5,15,20,45,35,0,0,-5,5,25,15,25
136	PSMT_export_2014-2025.csv	row 137	loaded	2015	55	55,WDCOOP,10156,LENZ,RUSSELL,19851028,04/23/2015,07:29,Galva,A,0,N,Y,J CLARK,MA41-20877,01/16/2015,20,10,-5,15,5,10,25,0,5,5,10,10,25,20
137	PSMT_export_2014-2025.csv	row 138	loaded	2015	56	56,WDCOOP,10171,MEGGERS,KYLE,19580711,04/23/2015,07:37,Galva,B,16,N,Y,T ROOS,MA41-20877,01/16/2015,5,10,0,10,25,40,35,15,5,15,25,30,40,45
138	PSMT_export_2014-2025.csv	row 139	loaded	2015	57	57,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/23/2015,07:41,Galva,A,2,Y,Y,M DAHL,MA41-20877,01/16/2015,20,-5,10,25,30,45,50,5,15,10,20,15,55,45
139	PSMT_export_2014-2025.csv	row 140	loaded	2015	58	58,WDCOOP,10075,SIEVERS,ALAN,19670904,04/23/2015,07:50,Galva,A,14,Y,Y,J CLARK,MA41-20877,01/16/2015,0,0,20,15,15,30,30,15,10,5,20,25,30,30
140	PSMT_export_2014-2025.csv	row 141	loaded	2015	59	59,WDCOOP,10029,TEUT,TODD,19590422,04/23/2015,07:54,Galva,A,3,Y,Y,M DAHL,MA41-20877,01/16/2015,10,10,10,25,35,55,55,15,10,5,25,20,60,60
141	PSMT_export_2014-2025.csv	row 142	loaded	2015	60	60,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/23/2015,08:00,Galva,A,4,Y,Y,J CLARK,MA41-20877,01/16/2015,-5,0,10,10,15,35,40,10,10,5,25,15,25,15
142	PSMT_export_2014-2025.csv	row 143	loaded	2015	61	61,WDCOOP,10019,UMLAND,RYAN,19650403,04/23/2015,08:07,Galva,A,0,Y,Y,J CLARK,MA41-20877,01/16/2015,0,10,5,20,20,20,15,15,10,10,30,25,45,50
143	PSMT_export_2014-2025.csv	row 144	loaded	2015	62	62,WDCOOP,10034,VEGA,DUSTIN,19570323,04/23/2015,08:14,Galva,A,15,Y,Y,T ROOS,MA41-20877,01/16/2015,5,5,5,30,20,35,45,15,10,10,25,15,55,55
144	PSMT_export_2014-2025.csv	row 145	loaded	2015	63	63,WDCOOP,10018,VEGA,DYLAN,19560306,04/23/2015,08:16,Galva,A,4,Y,Y,T ROOS,MA41-20877,01/16/2015,0,5,10,25,20,70,65,0,10,5,20,25,50,60
145	PSMT_export_2014-2025.csv	row 146	loaded	2015	64	64,WDCOOP,10162,VEGA,JUAN,19851212,04/23/2015,08:23,Galva,B,24,N,Y,J CLARK,MA41-20877,01/16/2015,5,10,5,10,10,15,20,15,10,5,10,20,15,15
146	PSMT_export_2014-2025.csv	row 147	loaded	2015	65	65,WDCOOP,10130,WESSEL,KENNETH,19691013,04/23/2015,08:29,Galva,A,4,Y,Y,T ROOS,MA41-20877,01/16/2015,5,5,5,10,15,30,35,0,5,10,20,20,45,45
147	PSMT_export_2014-2025.csv	row 148	loaded	2015	66	66,WDCOOP,10160,WULF,DOUG,19930116,04/23/2015,08:38,Galva,B,14,N,Y,J CLARK,MA41-20877,01/16/2015,10,0,-5,10,5,15,15,10,10,-5,10,15,15,15
148	PSMT_export_2014-2025.csv	row 149	loaded	2015	67	67,WDCOOP,10166,BUBKE,RUSSELL,19720602,05/04/2015,06:43,Cushing,B,24,N,Y,J CLARK,MA41-20877,01/16/2015,0,5,0,15,20,40,45,5,10,5,15,20,45,45
149	PSMT_export_2014-2025.csv	row 150	loaded	2015	68	68,WDCOOP,10064,BUELT,PAMELA,19761107,05/04/2015,06:50,Cushing,A,15,Y,Y,J CLARK,MA41-20877,01/16/2015,20,5,0,25,15,50,45,20,10,5,20,15,15,25
150	PSMT_export_2014-2025.csv	row 151	loaded	2015	69	69,WDCOOP,10085,DOSE,BRUCE,19700925,05/04/2015,06:54,Cushing,A,14,Y,Y,J CLARK,MA41-20877,01/16/2015,5,0,-5,10,10,30,20,0,10,10,15,25,45,55
151	PSMT_export_2014-2025.csv	row 152	loaded	2015	70	70,WDCOOP,10132,HAAS,LYLE,19570820,05/04/2015,06:59,Cushing,A,15,N,Y,T ROOS,MA41-20877,01/16/2015,10,10,10,25,15,55,60,0,10,10,20,25,45,50
152	PSMT_export_2014-2025.csv	row 153	loaded	2015	71	71,WDCOOP,10120,LAHR,KEVIN,19820515,05/04/2015,07:07,Cushing,A,0,N,Y,J CLARK,MA41-20877,01/16/2015,5,-5,5,-5,0,10,10,15,15,10,15,15,5,5
153	PSMT_export_2014-2025.csv	row 154	loaded	2015	72	72,WDCOOP,10133,LEINEN,JESSICA,19700218,05/04/2015,07:12,Cushing,A,1,Y,Y,J CLARK,MA41-20877,01/16/2015,0,0,-5,10,20,35,30,15,5,0,25,15,45,50
154	PSMT_export_2014-2025.csv	row 155	loaded	2015	73	73,WDCOOP,10056,LENZ,JULIE,19640502,05/04/2015,07:16,Cushing,A,0,Y,Y,M DAHL,MA41-20877,01/16/2015,15,0,10,20,15,50,45,15,5,0,20,15,50,55
155	PSMT_export_2014-2025.csv	row 156	loaded	2015	74	74,WDCOOP,10035,MURPHY,DYLAN,19650624,05/04/2015,07:23,Cushing,A,1,Y,Y,T ROOS,MA41-20877,01/16/2015,0,0,5,10,20,50,45,15,10,10,10,15,30,20
156	PSMT_export_2014-2025.csv	row 157	loaded	2015	75	75,WDCOOP,10049,MURPHY,LOGAN,19600905,05/04/2015,07:29,Cushing,A,15,Y,Y,T ROOS,MA41-20877,01/16/2015,0,0,10,20,15,50,55,5,10,15,25,20,40,45
157	PSMT_export_2014-2025.csv	row 158	loaded	2015	76	76,WDCOOP,10102,NEPPL,LAVERN,19540914,05/04/2015,07:34,Cushing,A,0,Y,Y,J CLARK,MA41-20877,01/16/2015,10,15,10,25,20,60,55,5,5,15,30,40,45,40
158	PSMT_export_2014-2025.csv	row 159	loaded	2015	77	77,WDCOOP,10057,OHLENDORF,AMY,19630206,05/04/2015,07:40,Cushing,A,1,Y,Y,J CLARK,MA41-20877,01/16/2015,5,5,-10,10,15,40,35,0,10,5,20,25,40,30
159	PSMT_export_2014-2025.csv	row 160	loaded	2015	78	78,WDCOOP,10111,PETERSEN,DOUG,19651215,05/04/2015,07:47,Cushing,A,2,Y,Y,T ROOS,MA41-20877,01/16/2015,10,5,5,20,25,35,35,0,0,5,20,15,45,45
160	PSMT_export_2014-2025.csv	row 161	loaded	2015	79	79,WDCOOP,10170,PITHAN,TONY,19861111,05/04/2015,07:56,Cushing,B,16,N,Y,J CLARK,MA41-20877,01/16/2015,10,0,-5,5,10,30,30,0,0,0,15,20,20,15
161	PSMT_export_2014-2025.csv	row 162	loaded	2015	80	80,WDCOOP,10065,TEUT,RANDY,19650606,05/04/2015,07:58,Cushing,A,14,Y,Y,J CLARK,MA41-20877,01/16/2015,10,0,0,15,15,45,50,15,5,10,25,25,30,45
162	PSMT_export_2014-2025.csv	row 163	loaded	2015	81	81,WDCOOP,10040,VONNAHME,WADE,19660923,05/04/2015,08:05,Cushing,A,1,Y,Y,T ROOS,MA41-20877,01/16/2015,15,10,10,25,30,30,25,5,5,5,15,20,20,10
163	PSMT_export_2014-2025.csv	row 164	loaded	2015	82	82,WDCOOP,10104,WENGER,MARK,19541114,05/04/2015,08:14,Cushing,A,3,Y,Y,J CLARK,MA41-20877,01/16/2015,10,5,15,25,25,60,60,5,0,10,20,15,35,35
164	PSMT_export_2014-2025.csv	row 165	loaded	2015	83	83,WDCOOP,10172,WIEDERIN,JUAN,19720807,05/04/2015,08:18,Cushing,B,15,N,Y,T ROOS,MA41-20877,01/16/2015,15,10,0,10,20,5,5,0,5,0,15,10,25,30
165	PSMT_export_2014-2025.csv	row 166	loaded	2016	1	1,WDCOOP,10096,CARSTENS,RANDY,19840923,04/07/2016,06:41,Holstein,A,15,Y,Y,J CLARK,MA41-20877,01/08/2016,0,0,0,5,10,20,20,5,5,0,10,30,5,15
166	PSMT_export_2014-2025.csv	row 167	loaded	2016	2	2,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/07/2016,06:49,Holstein,A,2,Y,Y,J CLARK,MA41-20877,01/08/2016,5,0,-5,25,15,30,25,15,0,5,15,20,5,20
167	PSMT_export_2014-2025.csv	row 168	loaded	2016	3	3,WDCOOP,10051,CONOVER,MIGUEL,19600326,04/07/2016,06:54,Holstein,A,15,Y,Y,M DAHL,MA41-20877,01/08/2016,5,0,5,20,15,50,45,5,10,10,25,35,40,45
168	PSMT_export_2014-2025.csv	row 169	loaded	2016	4	4,WDCOOP,10105,CRAWFORD,RYAN,19750918,04/07/2016,07:01,Holstein,A,15,Y,Y,M DAHL,MA41-20877,01/08/2016,5,5,5,20,10,40,35,10,0,0,10,20,30,20
169	PSMT_export_2014-2025.csv	row 170	loaded	2016	5	5,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/07/2016,07:07,Holstein,A,0,Y,Y,T ROOS,MA41-20877,01/08/2016,5,5,0,20,20,40,35,-5,5,10,15,20,35,35
170	PSMT_export_2014-2025.csv	row 171	loaded	2016	6	6,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/07/2016,07:11,Holstein,A,4,N,Y,J CLARK,MA41-20877,01/08/2016,5,5,5,20,20,30,35,5,0,10,20,25,35,45
171	PSMT_export_2014-2025.csv	row 172	loaded	2016	7	7,WDCOOP,10078,EISCHEID,VERNON,19751026,04/07/2016,07:16,Holstein,A,14,Y,Y,J CLARK,MA41-20877,01/08/2016,10,10,5,25,15,20,20,10,5,20,15,20,15,20
172	PSMT_export_2014-2025.csv	row 173	loaded	2016	8	8,WDCOOP,10144,GRELL,STEVEN,19880306,04/07/2016,07:26,Holstein,A,2,Y,Y,T ROOS,MA41-20877,01/08/2016,10,15,-5,10,0,0,0,0,15,0,0,15,10,15
173	PSMT_export_2014-2025.csv	row 174	loaded	2016	9	9,WDCOOP,10021,HAAS,BLAKE,19601021,04/07/2016,07:32,Holstein,A,14,Y,Y,J CLARK,MA41-20877,01/08/2016,10,5,15,25,25,30,30,10,10,10,15,25,55,60
174	PSMT_export_2014-2025.csv	row 175	loaded	2016	10	10,WDCOOP,10032,HERNANDEZ,MIGUEL,19560712,04/07/2016,07:37,Holstein,A,3,Y,Y,T ROOS,MA41-20877,01/08/2016,5,0,10,20,25,45,50,5,5,0,5,10,35,45
175	PSMT_export_2014-2025.csv	row 176	loaded	2016	11	11,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/07/2016,07:42,Holstein,A,1,Y,Y,J CLARK,MA41-20877,01/08/2016,15,5,5,10,30,25,30,5,10,5,20,30,20,20
176	PSMT_export_2014-2025.csv	row 177	loaded	2016	12	12,WDCOOP,10076,KOCK,TREVOR,19790327,04/07/2016,07:47,Holstein,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,10,-5,0,20,10,35,30,20,5,0,15,15,25,20
177	PSMT_export_2014-2025.csv	row 178	loaded	2016	13	13,WDCOOP,10135,LAHR,GLENN,19700623,04/07/2016,07:56,Holstein,A,1,N,Y,T ROOS,MA41-20877,01/08/2016,0,10,5,25,30,45,35,0,10,-5,30,15,40,35
178	PSMT_export_2014-2025.csv	row 179	loaded	2016	14	14,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/07/2016,08:02,Holstein,A,3,Y,Y,M DAHL,MA41-20877,01/08/2016,15,10,5,15,30,25,25,10,5,0,10,20,40,25
179	PSMT_export_2014-2025.csv	row 180	loaded	2016	15	15,WDCOOP,10045,MAHNKE,COREY,19670907,04/07/2016,08:06,Holstein,A,15,Y,Y,J CLARK,MA41-20877,01/08/2016,5,10,0,10,30,40,40,0,0,0,15,10,20,20
180	PSMT_export_2014-2025.csv	row 181	loaded	2016	16	16,WDCOOP,10124,NEPPL,DUSTIN,19791201,04/07/2016,08:12,Holstein,A,15,N,Y,J CLARK,MA41-20877,01/08/2016,20,10,0,5,5,35,30,15,5,0,10,10,15,15
181	PSMT_export_2014-2025.csv	row 182	loaded	2016	17	17,WDCOOP,10082,NORDSTROM,RYAN,19600917,04/07/2016,08:19,Holstein,A,1,Y,Y,J CLARK,MA41-20877,01/08/2016,10,10,10,35,30,50,50,15,10,10,15,20,45,40
182	PSMT_export_2014-2025.csv	row 183	loaded	2016	18	18,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/07/2016,08:22,Holstein,A,4,Y,Y,M DAHL,MA41-20877,01/08/2016,0,0,0,15,20,15,30,15,0,5,25,15,20,35
183	PSMT_export_2014-2025.csv	row 184	loaded	2016	19	19,WDCOOP,10054,REYES,NEIL,19731124,04/07/2016,08:31,Holstein,A,4,Y,Y,M DAHL,MA41-20877,01/08/2016,10,15,-5,10,20,40,35,15,10,0,10,20,35,25
184	PSMT_export_2014-2025.csv	row 185	loaded	2016	20	20,WDCOOP,10052,ROHWER,JUAN,19590408,04/07/2016,08:36,Holstein,A,3,Y,Y,M DAHL,MA41-20877,01/08/2016,10,10,15,30,30,45,35,10,5,0,15,10,40,35
185	PSMT_export_2014-2025.csv	row 186	loaded	2016	21	21,WDCOOP,10012,ROHWER,MARVIN,19570831,04/07/2016,08:40,Holstein,A,2,N,Y,J CLARK,MA41-20877,01/08/2016,0,0,20,25,35,30,30,5,5,5,20,30,35,35
186	PSMT_export_2014-2025.csv	row 187	loaded	2016	22	22,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/07/2016,08:46,Holstein,A,4,Y,Y,T ROOS,MA41-20877,01/08/2016,10,5,0,20,15,30,35,5,5,10,40,45,50,40
187	PSMT_export_2014-2025.csv	row 188	loaded	2016	23	23,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/07/2016,08:53,Holstein,A,2,N,Y,T ROOS,MA41-20877,01/08/2016,0,5,5,30,15,45,45,0,10,15,20,30,40,25
188	PSMT_export_2014-2025.csv	row 189	loaded	2016	24	24,WDCOOP,10163,THIESSEN,ROGER,19690518,04/07/2016,09:01,Holstein,A,14,Y,Y,T ROOS,MA41-20877,01/08/2016,15,5,10,15,15,35,40,10,5,5,20,20,40,40
189	PSMT_export_2014-2025.csv	row 190	loaded	2016	25	25,WDCOOP,10028,TIGGES,COREY,19510220,04/07/2016,09:04,Holstein,A,0,Y,Y,T ROOS,MA41-20877,01/08/2016,5,0,15,25,25,35,35,5,15,20,30,35,30,40
190	PSMT_export_2014-2025.csv	row 191	loaded	2016	26	26,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/07/2016,09:13,Holstein,A,3,Y,Y,J CLARK,MA41-20877,01/08/2016,20,15,10,20,20,30,20,-5,15,15,20,25,20,20
191	PSMT_export_2014-2025.csv	row 192	loaded	2016	27	27,WDCOOP,10095,WINTER,KEVIN,19660218,04/07/2016,09:20,Holstein,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,-5,0,5,20,20,40,40,10,0,10,30,25,35,25
192	PSMT_export_2014-2025.csv	row 193	loaded	2016	28	28,WDCOOP,10110,YOST,CURTIS,19730529,04/07/2016,09:26,Holstein,A,15,Y,Y,J CLARK,MA41-20877,01/08/2016,15,10,5,20,25,45,40,5,0,10,10,15,30,30
193	PSMT_export_2014-2025.csv	row 194	loaded	2016	29	29,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/18/2016,06:41,Schleswig,A,2,Y,Y,J CLARK,MA41-20877,01/08/2016,15,0,5,5,15,25,25,5,5,15,30,35,35,35
194	PSMT_export_2014-2025.csv	row 195	loaded	2016	30	30,WDCOOP,10179,CASTILLO,LUIS,19810516,04/18/2016,06:47,Schleswig,B,24,N,Y,J CLARK,MA41-20877,01/08/2016,5,10,-5,10,10,20,15,5,5,10,15,15,40,40
195	PSMT_export_2014-2025.csv	row 196	loaded	2016	31	31,WDCOOP,10148,CONOVER,HEATHER,19840427,04/18/2016,06:56,Schleswig,A,2,Y,Y,J CLARK,MA41-20877,01/08/2016,0,5,5,25,5,20,5,5,-10,5,10,20,25,25
196	PSMT_export_2014-2025.csv	row 197	loaded	2016	32	32,WDCOOP,10027,DOYLE,MEGAN,19590911,04/18/2016,07:01,Schleswig,A,15,Y,Y,M DAHL,MA41-20877,01/08/2016,5,10,15,25,20,25,15,0,5,-5,15,15,35,35
197	PSMT_export_2014-2025.csv	row 198	loaded	2016	33	33,WDCOOP,10140,EHLERS,JORGE,19611206,04/18/2016,07:08,Schleswig,A,2,Y,Y,J CLARK,MA41-20877,01/08/2016,10,5,0,30,10,20,20,0,0,5,25,25,40,40
198	PSMT_export_2014-2025.csv	row 199	loaded	2016	34	34,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/18/2016,07:11,Schleswig,A,14,Y,Y,J CLARK,MA41-20877,01/08/2016,0,5,0,20,15,35,30,10,0,5,10,30,50,45
199	PSMT_export_2014-2025.csv	row 200	loaded	2016	35	35,WDCOOP,10014,GOSCH,VERNON,19591201,04/18/2016,07:18,Schleswig,A,15,N,Y,J CLARK,MA41-20877,01/08/2016,0,10,10,30,30,65,60,5,5,40,65,80,40,999
200	PSMT_export_2014-2025.csv	row 201	loaded	2016	36	36,WDCOOP,10093,GOTTO,TONY,19830805,04/18/2016,07:22,Schleswig,A,14,Y,Y,J CLARK,MA41-20877,01/08/2016,0,-5,-5,10,15,15,0,10,10,5,10,0,10,20
201	PSMT_export_2014-2025.csv	row 202	loaded	2016	37	37,WDCOOP,10039,GRONAU,CHAD,19610512,04/18/2016,07:32,Schleswig,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,0,5,10,25,15,60,55,0,0,10,25,15,45,40
202	PSMT_export_2014-2025.csv	row 203	loaded	2016	38	38,WDCOOP,10113,HANSEN,NATHAN,19870726,04/18/2016,07:36,Schleswig,A,1,Y,Y,T ROOS,MA41-20877,01/08/2016,10,0,0,5,15,15,15,0,5,0,10,10,5,5
203	PSMT_export_2014-2025.csv	row 204	loaded	2016	39	39,WDCOOP,10141,IRLBECK,RONALD,19750723,04/18/2016,07:41,Schleswig,A,2,Y,Y,J CLARK,MA41-20877,01/08/2016,0,5,0,10,15,25,40,10,15,5,15,20,10,5
204	PSMT_export_2014-2025.csv	row 205	loaded	2016	40	40,WDCOOP,10084,KRUSE,SCOTT,19691020,04/18/2016,07:49,Schleswig,A,14,Y,Y,T ROOS,MA41-20877,01/08/2016,5,5,15,20,25,45,50,15,-5,5,30,25,20,25
205	PSMT_export_2014-2025.csv	row 206	loaded	2016	41	41,WDCOOP,10138,LAHR,DENISE,19770723,04/18/2016,07:52,Schleswig,A,2,Y,Y,M DAHL,MA41-20877,01/08/2016,15,10,0,15,15,20,15,10,-5,0,20,10,45,35
206	PSMT_export_2014-2025.csv	row 207	loaded	2016	42	42,WDCOOP,10165,LORENZEN,JUAN,19770501,04/18/2016,08:02,Schleswig,A,2,Y,Y,M DAHL,MA41-20877,01/08/2016,10,5,5,20,20,25,25,5,5,5,15,25,30,25
207	PSMT_export_2014-2025.csv	row 208	loaded	2016	43	43,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/18/2016,08:05,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/08/2016,10,5,5,15,20,20,35,15,0,-5,10,15,30,35
208	PSMT_export_2014-2025.csv	row 209	loaded	2016	44	44,WDCOOP,10089,MORALES,KEVIN,19711021,04/18/2016,08:12,Schleswig,A,3,N,Y,J CLARK,MA41-20877,01/08/2016,5,-5,-5,10,10,35,30,10,15,10,20,20,25,35
209	PSMT_export_2014-2025.csv	row 210	loaded	2016	45	45,WDCOOP,10178,MORALES,LEON,19600111,04/18/2016,08:19,Schleswig,B,16,N,Y,J CLARK,MA41-20877,01/08/2016,10,10,5,15,30,20,15,10,10,5,20,20,20,15
210	PSMT_export_2014-2025.csv	row 211	loaded	2016	46	46,WDCOOP,10102,NEPPL,LAVERN,19540914,04/18/2016,08:22,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/08/2016,5,15,10,25,25,60,50,10,5,15,30,45,45,40
211	PSMT_export_2014-2025.csv	row 212	loaded	2016	47	47,WDCOOP,10046,RICKERS,LARRY,19590323,04/18/2016,08:30,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/08/2016,5,10,10,25,20,40,45,0,0,10,20,35,55,45
212	PSMT_export_2014-2025.csv	row 213	loaded	2016	48	48,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/18/2016,08:36,Schleswig,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,15,0,5,20,20,45,40,5,0,5,15,25,45,40
213	PSMT_export_2014-2025.csv	row 214	loaded	2016	49	49,WDCOOP,10116,THIESSEN,GLENN,19630710,04/18/2016,08:41,Schleswig,A,15,N,Y,J CLARK,MA41-20877,01/08/2016,0,0,-5,5,25,35,30,10,15,5,15,15,45,40
214	PSMT_export_2014-2025.csv	row 215	loaded	2016	50	50,WDCOOP,10176,UMLAND,GARRETT,19910707,04/18/2016,08:48,Schleswig,B,1,N,Y,J CLARK,MA41-20877,01/08/2016,10,5,15,30,30,15,10,10,10,15,25,20,10,15
215	PSMT_export_2014-2025.csv	row 216	loaded	2016	51	51,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/18/2016,08:55,Schleswig,A,14,N,Y,J CLARK,MA41-20877,01/08/2016,10,5,0,15,30,35,30,5,5,5,25,20,20,15
216	PSMT_export_2014-2025.csv	row 217	loaded	2016	52	52,WDCOOP,10042,VONNAHME,MEGAN,19580517,04/18/2016,08:58,Schleswig,A,0,N,Y,J CLARK,MA41-20877,01/08/2016,5,0,15,20,30,40,30,0,-10,10,20,20,60,60
217	PSMT_export_2014-2025.csv	row 218	loaded	2016	53	53,WDCOOP,10061,EHLERS,MERLIN,19660814,04/25/2016,06:44,Galva,A,15,Y,Y,T ROOS,MA41-20877,01/08/2016,20,5,5,30,20,35,45,5,5,15,25,25,35,40
218	PSMT_export_2014-2025.csv	row 219	loaded	2016	54	54,WDCOOP,10122,FRAHM,SHANE,19790211,04/25/2016,06:47,Galva,A,2,N,Y,J CLARK,MA41-20877,01/08/2016,0,10,0,5,20,40,40,5,10,5,15,25,5,-5
219	PSMT_export_2014-2025.csv	row 220	loaded	2016	55	55,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/25/2016,06:55,Galva,A,14,Y,Y,J CLARK,MA41-20877,01/08/2016,15,-10,5,10,25,35,25,-5,-5,0,10,15,60,70
220	PSMT_export_2014-2025.csv	row 221	loaded	2016	56	56,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/25/2016,06:59,Galva,A,3,Y,Y,J CLARK,MA41-20877,01/08/2016,-5,5,-5,5,15,15,15,20,5,-5,10,10,5,15
221	PSMT_export_2014-2025.csv	row 222	loaded	2016	57	57,WDCOOP,10152,IRLBECK,SHANE,19880917,04/25/2016,07:06,Galva,A,3,Y,Y,M DAHL,MA41-20877,01/08/2016,10,15,0,10,15,25,25,5,5,0,20,5,15,15
222	PSMT_export_2014-2025.csv	row 223	loaded	2016	58	58,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/25/2016,07:10,Galva,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,5,5,-5,10,5,15,0,20,5,5,10,15,10,10
223	PSMT_export_2014-2025.csv	row 224	loaded	2016	59	59,WDCOOP,10156,LENZ,RUSSELL,19851028,04/25/2016,07:19,Galva,A,3,Y,Y,J CLARK,MA41-20877,01/08/2016,20,10,-5,15,5,10,30,0,10,5,15,10,30,20
224	PSMT_export_2014-2025.csv	row 225	loaded	2016	60	60,WDCOOP,10171,MEGGERS,KYLE,19580711,04/25/2016,07:26,Galva,A,3,N,Y,M DAHL,MA41-20877,01/08/2016,5,10,0,15,25,40,35,15,0,15,25,25,45,50
225	PSMT_export_2014-2025.csv	row 226	loaded	2016	61	61,WDCOOP,10175,OTTING,KEVIN,19790204,04/25/2016,07:32,Galva,B,15,N,Y,J CLARK,MA41-20877,01/08/2016,10,5,0,15,5,25,25,10,0,0,20,15,20,25
226	PSMT_export_2014-2025.csv	row 227	loaded	2016	62	62,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/25/2016,07:37,Galva,A,1,Y,Y,M DAHL,MA41-20877,01/08/2016,20,-5,10,30,30,45,50,5,15,10,20,15,60,40
227	PSMT_export_2014-2025.csv	row 228	loaded	2016	63	63,WDCOOP,10075,SIEVERS,ALAN,19670904,04/25/2016,07:41,Galva,A,2,Y,Y,T ROOS,MA41-20877,01/08/2016,0,0,20,15,15,30,25,20,10,5,20,30,30,35
228	PSMT_export_2014-2025.csv	row 229	loaded	2016	64	64,WDCOOP,10029,TEUT,TODD,19590422,04/25/2016,07:48,Galva,A,2,N,Y,J CLARK,MA41-20877,01/08/2016,10,5,10,20,35,60,60,20,10,5,30,20,60,60
229	PSMT_export_2014-2025.csv	row 230	loaded	2016	65	65,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/25/2016,07:52,Galva,A,3,Y,Y,T ROOS,MA41-20877,01/08/2016,-5,-5,10,15,20,40,35,5,10,10,25,15,25,10
230	PSMT_export_2014-2025.csv	row 231	loaded	2016	66	66,WDCOOP,10019,UMLAND,RYAN,19650403,04/25/2016,08:01,Galva,A,14,Y,Y,J CLARK,MA41-20877,01/08/2016,0,10,5,20,20,20,15,15,15,10,30,25,45,45
231	PSMT_export_2014-2025.csv	row 232	loaded	2016	67	67,WDCOOP,10034,VEGA,DUSTIN,19570323,04/25/2016,08:07,Galva,A,15,Y,Y,J CLARK,MA41-20877,01/08/2016,5,10,5,30,15,30,45,15,15,10,25,15,50,60
232	PSMT_export_2014-2025.csv	row 233	loaded	2016	68	68,WDCOOP,10018,VEGA,DYLAN,19560306,04/25/2016,08:12,Galva,A,2,Y,Y,J CLARK,MA41-20877,01/08/2016,0,5,15,25,20,70,70,0,15,5,20,25,45,55
233	PSMT_export_2014-2025.csv	row 234	loaded	2016	69	69,WDCOOP,10162,VEGA,JUAN,19851212,04/25/2016,08:19,Galva,A,15,Y,Y,J CLARK,MA41-20877,01/08/2016,10,10,5,5,10,20,20,10,15,5,10,20,10,10
234	PSMT_export_2014-2025.csv	row 235	loaded	2016	70	70,WDCOOP,10130,WESSEL,KENNETH,19691013,04/25/2016,08:26,Galva,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,5,0,10,15,15,35,40,0,5,10,15,20,50,45
235	PSMT_export_2014-2025.csv	row 236	loaded	2016	71	71,WDCOOP,10160,WULF,DOUG,19930116,04/25/2016,08:31,Galva,A,2,Y,Y,J CLARK,MA41-20877,01/08/2016,10,0,-5,10,5,15,20,15,10,-5,10,15,15,20
236	PSMT_export_2014-2025.csv	row 237	loaded	2016	72	72,WDCOOP,10166,BUBKE,RUSSELL,19720602,05/02/2016,06:40,Cushing,A,14,Y,Y,J CLARK,MA41-20877,01/08/2016,5,5,0,20,20,45,40,0,5,5,15,25,40,45
237	PSMT_export_2014-2025.csv	row 238	loaded	2016	73	73,WDCOOP,10064,BUELT,PAMELA,19761107,05/02/2016,06:46,Cushing,A,0,N,Y,J CLARK,MA41-20877,01/08/2016,15,5,-5,25,15,45,40,20,5,5,20,25,20,30
238	PSMT_export_2014-2025.csv	row 239	loaded	2016	74	74,WDCOOP,10085,DOSE,BRUCE,19700925,05/02/2016,06:54,Cushing,A,4,Y,Y,T ROOS,MA41-20877,01/08/2016,5,5,-5,10,10,30,20,5,15,10,15,30,45,55
239	PSMT_export_2014-2025.csv	row 240	loaded	2016	75	75,WDCOOP,10132,HAAS,LYLE,19570820,05/02/2016,06:59,Cushing,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,5,15,10,25,20,55,60,0,5,15,20,25,50,55
240	PSMT_export_2014-2025.csv	row 241	loaded	2016	76	76,WDCOOP,10158,HERNANDEZ,ELDON,19830807,05/02/2016,07:06,Cushing,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,10,0,5,0,5,15,10,10,10,0,10,10,20,25
241	PSMT_export_2014-2025.csv	row 242	loaded	2016	77	77,WDCOOP,10120,LAHR,KEVIN,19820515,05/02/2016,07:14,Cushing,A,15,Y,Y,M DAHL,MA41-20877,01/08/2016,10,-5,5,-5,10,5,10,15,20,10,15,10,10,0
242	PSMT_export_2014-2025.csv	row 243	loaded	2016	78	78,WDCOOP,10133,LEINEN,JESSICA,19700218,05/02/2016,07:20,Cushing,A,1,Y,Y,M DAHL,MA41-20877,01/08/2016,-5,0,-5,10,20,40,35,15,5,0,25,15,50,55
243	PSMT_export_2014-2025.csv	row 244	loaded	2016	79	79,WDCOOP,10056,LENZ,JULIE,19640502,05/02/2016,07:25,Cushing,A,1,N,Y,J CLARK,MA41-20877,01/08/2016,10,0,10,30,15,50,45,10,0,0,20,20,45,50
244	PSMT_export_2014-2025.csv	row 245	loaded	2016	80	80,WDCOOP,10035,MURPHY,DYLAN,19650624,05/02/2016,07:28,Cushing,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,5,0,5,10,25,50,45,10,10,10,10,25,35,20
245	PSMT_export_2014-2025.csv	row 246	loaded	2016	81	81,WDCOOP,10049,MURPHY,LOGAN,19600905,05/02/2016,07:38,Cushing,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,0,0,10,25,20,50,60,10,15,15,25,20,35,40
246	PSMT_export_2014-2025.csv	row 247	loaded	2016	82	82,WDCOOP,10057,OHLENDORF,AMY,19630206,05/02/2016,07:41,Cushing,A,14,Y,Y,J CLARK,MA41-20877,01/08/2016,5,5,-10,10,20,40,30,0,15,5,20,25,45,30
247	PSMT_export_2014-2025.csv	row 248	loaded	2016	83	83,WDCOOP,10111,PETERSEN,DOUG,19651215,05/02/2016,07:48,Cushing,A,14,Y,Y,T ROOS,MA41-20877,01/08/2016,15,0,5,30,25,40,35,-5,-5,5,20,20,40,45
248	PSMT_export_2014-2025.csv	row 249	loaded	2016	84	84,WDCOOP,10170,PITHAN,TONY,19861111,05/02/2016,07:52,Cushing,A,15,Y,Y,J CLARK,MA41-20877,01/08/2016,5,0,-5,10,10,35,35,0,5,0,15,20,25,20
249	PSMT_export_2014-2025.csv	row 250	loaded	2016	85	85,WDCOOP,10173,REIMERS,CODY,19890122,05/02/2016,08:01,Cushing,B,16,N,Y,T ROOS,MA41-20877,01/08/2016,15,5,5,15,15,5,5,5,10,5,15,15,20,15
250	PSMT_export_2014-2025.csv	row 251	loaded	2016	86	86,WDCOOP,10065,TEUT,RANDY,19650606,05/02/2016,08:05,Cushing,A,14,Y,Y,M DAHL,MA41-20877,01/08/2016,5,0,0,20,20,45,50,10,5,10,25,25,25,40
251	PSMT_export_2014-2025.csv	row 252	loaded	2016	87	87,WDCOOP,10040,VONNAHME,WADE,19660923,05/02/2016,08:12,Cushing,A,4,Y,Y,J CLARK,MA41-20877,01/08/2016,15,10,10,25,35,25,30,5,5,5,15,20,15,15
252	PSMT_export_2014-2025.csv	row 253	loaded	2016	88	88,WDCOOP,10104,WENGER,MARK,19541114,05/02/2016,08:17,Cushing,A,4,Y,Y,T ROOS,MA41-20877,01/08/2016,5,10,20,35,25,55,60,10,-5,10,20,15,40,30
253	PSMT_export_2014-2025.csv	row 254	loaded	2016	89	89,WDCOOP,10172,WIEDERIN,JUAN,19720807,05/02/2016,08:25,Cushing,A,15,Y,Y,M DAHL,MA41-20877,01/08/2016,20,10,0,10,20,10,5,0,10,0,20,10,20,35
254	PSMT_export_2014-2025.csv	row 255	loaded	2017	1	1,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/10/2017,06:44,Holstein,A,15,Y,Y,T ROOS,MA41-20877,01/09/2017,5,-5,-5,35,15,35,30,15,0,5,15,20,0,20
255	PSMT_export_2014-2025.csv	row 256	loaded	2017	2	2,WDCOOP,10105,CRAWFORD,RYAN,19750918,04/10/2017,06:49,Holstein,A,3,N,Y,T ROOS,MA41-20877,01/09/2017,0,5,5,20,10,40,35,10,5,0,5,20,30,15
256	PSMT_export_2014-2025.csv	row 257	loaded	2017	3	3,WDCOOP,10078,EISCHEID,VERNON,19751026,04/10/2017,06:54,Holstein,A,2,Y,Y,T ROOS,MA41-20877,01/09/2017,15,10,5,30,15,20,15,10,10,20,10,15,15,25
257	PSMT_export_2014-2025.csv	row 258	loaded	2017	4	4,WDCOOP,10185,EVERS,JULIE,19740801,04/10/2017,06:59,Holstein,B,16,N,Y,J CLARK,MA41-20877,01/09/2017,10,10,5,10,10,55,60,0,0,5,15,20,35,35
258	PSMT_export_2014-2025.csv	row 259	loaded	2017	5	5,WDCOOP,10144,GRELL,STEVEN,19880306,04/10/2017,07:06,Holstein,A,2,N,Y,J CLARK,MA41-20877,01/09/2017,10,10,-5,15,5,-5,-5,5,15,0,0,15,15,20
259	PSMT_export_2014-2025.csv	row 260	loaded	2017	6	6,WDCOOP,10021,HAAS,BLAKE,19601021,04/10/2017,07:10,Holstein,A,3,Y,Y,M DAHL,MA41-20877,01/09/2017,5,5,15,25,25,35,35,10,10,10,15,25,55,60
260	PSMT_export_2014-2025.csv	row 261	loaded	2017	7	7,WDCOOP,10032,HERNANDEZ,MIGUEL,19560712,04/10/2017,07:18,Holstein,A,15,Y,Y,M DAHL,MA41-20877,01/09/2017,10,0,10,20,35,40,45,5,5,0,5,15,35,45
261	PSMT_export_2014-2025.csv	row 262	loaded	2017	8	8,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/10/2017,07:26,Holstein,A,14,N,Y,T ROOS,MA41-20877,01/09/2017,15,5,5,10,25,25,35,5,5,5,20,35,25,15
262	PSMT_export_2014-2025.csv	row 263	loaded	2017	9	9,WDCOOP,10076,KOCK,TREVOR,19790327,04/10/2017,07:31,Holstein,A,14,N,Y,J CLARK,MA41-20877,01/09/2017,10,0,0,20,10,35,30,25,5,0,15,15,20,20
263	PSMT_export_2014-2025.csv	row 264	loaded	2017	10	10,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/10/2017,07:34,Holstein,A,14,Y,Y,J CLARK,MA41-20877,01/09/2017,15,5,5,15,30,25,20,5,5,0,10,20,45,20
264	PSMT_export_2014-2025.csv	row 265	loaded	2017	11	11,WDCOOP,10045,MAHNKE,COREY,19670907,04/10/2017,07:41,Holstein,A,15,Y,Y,J CLARK,MA41-20877,01/09/2017,5,5,5,10,30,40,40,5,0,0,20,20,20,20
265	PSMT_export_2014-2025.csv	row 266	loaded	2017	12	12,WDCOOP,10124,NEPPL,DUSTIN,19791201,04/10/2017,07:48,Holstein,A,3,Y,Y,J CLARK,MA41-20877,01/09/2017,20,10,0,5,10,35,30,10,0,0,15,10,15,15
266	PSMT_export_2014-2025.csv	row 267	loaded	2017	13	13,WDCOOP,10082,NORDSTROM,RYAN,19600917,04/10/2017,07:56,Holstein,A,4,N,Y,J CLARK,MA41-20877,01/09/2017,10,5,15,35,30,55,45,15,15,10,15,20,50,40
267	PSMT_export_2014-2025.csv	row 268	loaded	2017	14	14,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/10/2017,07:59,Holstein,A,0,Y,Y,J CLARK,MA41-20877,01/09/2017,-5,0,0,15,20,15,30,10,-5,5,25,15,15,35
268	PSMT_export_2014-2025.csv	row 269	loaded	2017	15	15,WDCOOP,10054,REYES,NEIL,19731124,04/10/2017,08:05,Holstein,A,3,Y,Y,J CLARK,MA41-20877,01/09/2017,5,10,-5,10,30,40,35,15,5,0,10,20,40,25
269	PSMT_export_2014-2025.csv	row 270	loaded	2017	16	16,WDCOOP,10053,ROHWER,JUAN,19590408,04/10/2017,08:13,Holstein,A,15,N,Y,T ROOS,MA41-20877,01/09/2017,15,10,15,30,30,40,35,10,10,0,20,15,40,40
270	PSMT_export_2014-2025.csv	row 271	loaded	2017	17	17,WDCOOP,10012,ROHWER,MARVIN,19570831,04/10/2017,08:16,Holstein,A,0,N,Y,T ROOS,MA41-20877,01/09/2017,5,0,25,25,35,30,30,5,5,5,15,30,40,40
271	PSMT_export_2014-2025.csv	row 272	loaded	2017	18	18,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/10/2017,08:25,Holstein,A,15,Y,Y,T ROOS,MA41-20877,01/09/2017,10,10,0,20,15,25,35,10,5,10,40,45,50,40
272	PSMT_export_2014-2025.csv	row 273	loaded	2017	19	19,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/10/2017,08:28,Holstein,A,3,N,Y,J CLARK,MA41-20877,01/09/2017,5,0,15,30,15,45,40,0,5,15,20,30,40,20
273	PSMT_export_2014-2025.csv	row 274	loaded	2017	20	20,WDCOOP,10163,THIESSEN,ROGER,19690518,04/10/2017,08:34,Holstein,A,2,Y,Y,J CLARK,MA41-20877,01/09/2017,20,5,10,10,15,30,40,10,5,5,20,20,45,45
274	PSMT_export_2014-2025.csv	row 275	loaded	2017	21	21,WDCOOP,10028,TIGGES,COREY,19510220,04/10/2017,08:40,Holstein,A,2,Y,Y,J CLARK,MA41-20877,01/09/2017,5,0,15,30,25,40,40,5,15,20,30,35,30,35
275	PSMT_export_2014-2025.csv	row 276	loaded	2017	22	22,WDCOOP,10183,UMLAND,RANDY,19630220,04/10/2017,08:48,Holstein,B,2,Y,Y,J CLARK,MA41-20877,01/09/2017,5,0,5,20,15,30,35,10,10,5,20,25,50,45
276	PSMT_export_2014-2025.csv	row 277	loaded	2017	23	23,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/10/2017,08:54,Holstein,A,15,Y,Y,J CLARK,MA41-20877,01/09/2017,15,15,10,20,20,30,20,0,15,15,20,30,15,15
277	PSMT_export_2014-2025.csv	row 278	loaded	2017	24	24,WDCOOP,10110,YOST,CURTIS,19730529,04/10/2017,08:58,Holstein,A,4,N,Y,J CLARK,MA41-20877,01/09/2017,10,10,5,20,25,50,35,5,0,10,10,15,30,30
278	PSMT_export_2014-2025.csv	row 279	loaded	2017	25	25,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/17/2017,06:40,Schleswig,A,2,Y,Y,M DAHL,MA41-20877,01/09/2017,15,5,5,5,25,30,20,5,0,10,30,35,30,35
279	PSMT_export_2014-2025.csv	row 280	loaded	2017	26	26,WDCOOP,10179,CASTILLO,LUIS,19810516,04/17/2017,06:50,Schleswig,A,1,N,Y,M DAHL,MA41-20877,01/09/2017,10,15,0,10,10,15,20,5,10,10,15,15,40,35
280	PSMT_export_2014-2025.csv	row 281	loaded	2017	27	27,WDCOOP,10148,CONOVER,HEATHER,19840427,04/17/2017,06:54,Schleswig,A,3,Y,Y,T ROOS,MA41-20877,01/09/2017,-5,0,5,20,5,20,10,0,-10,5,5,20,25,30
281	PSMT_export_2014-2025.csv	row 282	loaded	2017	28	28,WDCOOP,10027,DOYLE,MEGAN,19590911,04/17/2017,07:02,Schleswig,A,14,Y,Y,M DAHL,MA41-20877,01/09/2017,5,10,15,25,20,30,20,-5,5,-5,15,25,40,35
282	PSMT_export_2014-2025.csv	row 283	loaded	2017	29	29,WDCOOP,10140,EHLERS,JORGE,19611206,04/17/2017,07:07,Schleswig,A,15,Y,Y,T ROOS,MA41-20877,01/09/2017,10,5,0,25,10,25,20,-5,5,5,25,20,45,35
283	PSMT_export_2014-2025.csv	row 284	loaded	2017	30	30,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/17/2017,07:13,Schleswig,A,4,Y,Y,J CLARK,MA41-20877,01/09/2017,0,0,0,25,15,30,30,10,0,5,10,35,55,45
284	PSMT_export_2014-2025.csv	row 285	loaded	2017	31	31,WDCOOP,10014,GOSCH,VERNON,19591201,04/17/2017,07:18,Schleswig,A,15,N,Y,J CLARK,MA41-20877,01/09/2017,-5,5,10,30,30,65,60,0,5,40,65,80,45,999
285	PSMT_export_2014-2025.csv	row 286	loaded	2017	32	32,WDCOOP,10093,GOTTO,TONY,19830805,04/17/2017,07:23,Schleswig,A,1,N,Y,J CLARK,MA41-20877,01/09/2017,-5,0,-5,10,20,10,0,10,10,5,10,0,10,20
286	PSMT_export_2014-2025.csv	row 287	loaded	2017	33	33,WDCOOP,10039,GRONAU,CHAD,19611205,04/17/2017,07:28,Schleswig,A,15,Y,Y,T ROOS,MA41-20877,01/09/2017,0,0,15,25,15,60,55,0,0,10,25,15,45,40
287	PSMT_export_2014-2025.csv	row 288	loaded	2017	34	34,WDCOOP,10113,HANSEN,NATHAN,19870726,04/17/2017,07:35,Schleswig,A,15,Y,Y,M DAHL,MA41-20877,01/09/2017,15,-5,0,10,15,20,20,0,5,5,10,10,5,5
288	PSMT_export_2014-2025.csv	row 289	loaded	2017	35	35,WDCOOP,10084,KRUSE,SCOTT,19691020,04/17/2017,07:40,Schleswig,A,1,N,Y,T ROOS,MA41-20877,01/09/2017,5,5,30,30,25,45,50,15,-5,5,40,35,20,30
289	PSMT_export_2014-2025.csv	row 290	loaded	2017	36	36,WDCOOP,10138,LAHR,DENISE,19770723,04/17/2017,07:47,Schleswig,A,1,N,Y,T ROOS,MA41-20877,01/09/2017,10,5,0,15,15,25,20,5,-5,0,20,10,50,35
290	PSMT_export_2014-2025.csv	row 291	loaded	2017	37	37,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/17/2017,07:55,Schleswig,A,4,Y,Y,J CLARK,MA41-20877,01/09/2017,10,5,5,15,25,20,40,15,0,-5,10,10,30,40
291	PSMT_export_2014-2025.csv	row 292	loaded	2017	38	38,WDCOOP,10089,MORALES,KEVIN,19711021,04/17/2017,08:01,Schleswig,A,15,N,Y,T ROOS,MA41-20877,01/09/2017,5,0,-5,10,15,40,30,5,15,0,20,20,30,35
292	PSMT_export_2014-2025.csv	row 293	loaded	2017	39	39,WDCOOP,10178,MORALES,LEON,19600111,04/17/2017,08:04,Schleswig,A,2,Y,Y,M DAHL,MA41-20877,01/09/2017,5,15,5,15,30,15,15,5,5,5,15,20,20,15
293	PSMT_export_2014-2025.csv	row 294	loaded	2017	40	40,WDCOOP,10188,NAEVE,HANNAH,19740602,04/17/2017,08:12,Schleswig,B,3,Y,Y,J CLARK,MA41-20877,01/09/2017,5,5,0,10,15,10,10,0,5,5,20,15,40,45
294	PSMT_export_2014-2025.csv	row 295	loaded	2017	41	41,WDCOOP,10102,NEPPL,LAVERN,19540914,04/17/2017,08:16,Schleswig,A,2,N,Y,J CLARK,MA41-20877,01/09/2017,0,15,10,30,30,55,50,10,5,15,30,50,40,45
295	PSMT_export_2014-2025.csv	row 296	loaded	2017	42	42,WDCOOP,10187,PUDENZ,DEBRA,19860421,04/17/2017,08:25,Schleswig,B,14,N,Y,M DAHL,MA41-20877,01/09/2017,15,0,0,15,10,25,20,15,5,0,15,10,25,25
296	PSMT_export_2014-2025.csv	row 297	loaded	2017	43	43,WDCOOP,10046,RICKERS,LARRY,19590323,04/17/2017,08:29,Schleswig,A,15,N,Y,M DAHL,MA41-20877,01/09/2017,5,5,10,25,25,35,45,0,5,10,15,35,55,50
297	PSMT_export_2014-2025.csv	row 298	loaded	2017	44	44,WDCOOP,10155,SCHAU,JASON,19860617,04/17/2017,08:34,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/09/2017,5,5,0,5,10,25,15,0,5,0,0,10,5,5
298	PSMT_export_2014-2025.csv	row 299	loaded	2017	45	45,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/17/2017,08:40,Schleswig,A,14,Y,Y,T ROOS,MA41-20877,01/09/2017,15,0,10,25,20,40,45,10,0,5,20,25,45,40
299	PSMT_export_2014-2025.csv	row 300	loaded	2017	46	46,WDCOOP,10194,THIESSEN,AUSTIN,19800127,04/17/2017,08:50,Schleswig,B,1,Y,Y,J CLARK,MA41-20877,01/09/2017,15,10,0,15,10,15,15,15,5,0,15,15,5,0
300	PSMT_export_2014-2025.csv	row 301	loaded	2017	47	47,WDCOOP,10116,THIESSEN,GLENN,19630710,04/17/2017,08:55,Schleswig,A,15,Y,Y,J CLARK,MA41-20877,01/09/2017,0,-5,-5,5,35,35,35,10,15,5,15,20,50,45
301	PSMT_export_2014-2025.csv	row 302	loaded	2017	48	48,WDCOOP,10176,UMLAND,GARRETT,19910707,04/17/2017,08:58,Schleswig,A,15,N,Y,M DAHL,MA41-20877,01/09/2017,10,5,5,25,15,10,10,10,10,15,15,10,15,15
302	PSMT_export_2014-2025.csv	row 303	loaded	2017	49	49,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/17/2017,09:05,Schleswig,A,4,Y,Y,M DAHL,MA41-20877,01/09/2017,10,5,0,15,25,35,30,5,0,20,25,20,20,15
303	PSMT_export_2014-2025.csv	row 304	loaded	2017	50	50,WDCOOP,10042,VONNAHME,MEGAN,19580517,04/17/2017,09:11,Schleswig,A,3,Y,Y,T ROOS,MA41-20877,01/09/2017,5,-5,15,20,30,35,25,0,-10,10,25,20,65,65
304	PSMT_export_2014-2025.csv	row 305	loaded	2017	51	51,WDCOOP,10061,EHLERS,MERLIN,19660814,04/24/2017,06:43,Galva,A,14,Y,Y,M DAHL,MA41-20877,01/09/2017,25,0,5,30,20,40,50,10,5,15,25,25,30,45
305	PSMT_export_2014-2025.csv	row 306	loaded	2017	52	52,WDCOOP,10122,FRAHM,SHANE,19790211,04/24/2017,06:50,Galva,A,14,Y,Y,M DAHL,MA41-20877,01/09/2017,-5,10,0,10,20,40,35,5,5,5,15,25,5,-10
306	PSMT_export_2014-2025.csv	row 307	loaded	2017	53	53,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/24/2017,06:55,Galva,A,14,N,Y,J CLARK,MA41-20877,01/09/2017,10,-5,5,15,25,35,25,0,-5,0,15,20,65,75
307	PSMT_export_2014-2025.csv	row 308	loaded	2017	54	54,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/24/2017,07:00,Galva,A,1,Y,Y,M DAHL,MA41-20877,01/09/2017,-5,10,0,5,15,10,20,20,0,-10,10,5,10,15
308	PSMT_export_2014-2025.csv	row 309	loaded	2017	55	55,WDCOOP,10152,IRLBECK,SHANE,19880917,04/24/2017,07:06,Galva,A,1,N,Y,T ROOS,MA41-20877,01/09/2017,10,15,5,10,15,20,25,5,10,0,25,5,15,10
309	PSMT_export_2014-2025.csv	row 310	loaded	2017	56	56,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/24/2017,07:10,Galva,A,14,N,Y,J CLARK,MA41-20877,01/09/2017,0,5,-5,15,5,10,0,20,5,5,10,20,10,15
310	PSMT_export_2014-2025.csv	row 311	loaded	2017	57	57,WDCOOP,10171,MEGGERS,KYLE,19580711,04/24/2017,07:16,Galva,A,3,Y,Y,J CLARK,MA41-20877,01/09/2017,5,10,0,15,25,35,40,15,-5,15,25,35,50,50
311	PSMT_export_2014-2025.csv	row 312	loaded	2017	58	58,WDCOOP,10175,OTTING,KEVIN,19790204,04/24/2017,07:25,Galva,A,3,N,Y,J CLARK,MA41-20877,01/09/2017,5,5,0,20,5,30,30,10,5,0,20,20,20,25
312	PSMT_export_2014-2025.csv	row 313	loaded	2017	59	59,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/24/2017,07:32,Galva,A,15,N,Y,M DAHL,MA41-20877,01/09/2017,20,-5,10,25,30,40,45,10,15,10,15,15,55,45
313	PSMT_export_2014-2025.csv	row 314	loaded	2017	60	60,WDCOOP,10075,SIEVERS,ALAN,19670904,04/24/2017,07:34,Galva,A,15,Y,Y,M DAHL,MA41-20877,01/09/2017,0,-5,20,15,10,35,25,20,10,5,20,30,35,30
314	PSMT_export_2014-2025.csv	row 315	loaded	2017	61	61,WDCOOP,10193,STRUCK,RONALD,19811124,04/24/2017,07:42,Galva,B,15,N,Y,J CLARK,MA41-20877,01/09/2017,15,0,0,15,10,15,20,10,5,-5,10,5,25,30
315	PSMT_export_2014-2025.csv	row 316	loaded	2017	62	62,WDCOOP,10029,TEUT,TODD,19590422,04/24/2017,07:46,Galva,A,4,Y,Y,J CLARK,MA41-20877,01/09/2017,10,0,10,25,35,65,60,25,10,5,30,20,60,55
316	PSMT_export_2014-2025.csv	row 317	loaded	2017	63	63,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/24/2017,07:56,Galva,A,15,Y,Y,M DAHL,MA41-20877,01/09/2017,-5,0,10,10,20,45,30,0,15,10,25,15,25,15
317	PSMT_export_2014-2025.csv	row 318	loaded	2017	64	64,WDCOOP,10019,UMLAND,RYAN,19650403,04/24/2017,07:59,Galva,A,2,N,Y,T ROOS,MA41-20877,01/09/2017,0,10,10,20,20,20,20,10,15,10,35,30,40,45
318	PSMT_export_2014-2025.csv	row 319	loaded	2017	65	65,WDCOOP,10034,VEGA,DUSTIN,19570323,04/24/2017,08:08,Galva,A,0,N,Y,T ROOS,MA41-20877,01/09/2017,10,15,5,30,15,25,50,15,15,10,30,25,55,60
319	PSMT_export_2014-2025.csv	row 320	loaded	2017	66	66,WDCOOP,10162,VEGA,JUAN,19851212,04/24/2017,08:12,Galva,A,4,Y,Y,J CLARK,MA41-20877,01/09/2017,10,5,5,5,10,15,25,15,10,10,10,20,10,5
320	PSMT_export_2014-2025.csv	row 321	loaded	2017	67	67,WDCOOP,10191,VOLLMAR,JASON,19880314,04/24/2017,08:18,Galva,B,24,N,Y,J CLARK,MA41-20877,01/09/2017,0,5,0,5,10,15,10,15,5,-5,10,10,25,25
321	PSMT_export_2014-2025.csv	row 322	loaded	2017	68	68,WDCOOP,10130,WESSEL,KENNETH,19691013,04/24/2017,08:22,Galva,A,3,Y,Y,T ROOS,MA41-20877,01/09/2017,0,-5,10,15,10,40,40,5,5,10,15,20,45,45
322	PSMT_export_2014-2025.csv	row 323	loaded	2017	69	69,WDCOOP,10160,WULF,DOUG,19930116,04/24/2017,08:28,Galva,A,4,N,Y,J CLARK,MA41-20877,01/09/2017,15,0,-5,10,5,20,25,15,10,-5,10,15,15,25
323	PSMT_export_2014-2025.csv	row 324	loaded	2017	70	70,WDCOOP,10166,BUBKE,RUSSELL,19720602,04/28/2017,06:41,Cushing,A,4,Y,Y,M DAHL,MA41-20877,01/09/2017,5,5,0,20,20,50,40,5,5,5,15,25,35,50
324	PSMT_export_2014-2025.csv	row 325	loaded	2017	71	71,WDCOOP,10064,BUELT,PAMELA,19761107,04/28/2017,06:49,Cushing,A,0,Y,Y,J CLARK,MA41-20877,01/09/2017,15,5,0,25,15,50,45,15,5,5,10,25,25,25
325	PSMT_export_2014-2025.csv	row 326	loaded	2017	72	72,WDCOOP,10085,DOSE,BRUCE,19700925,04/28/2017,06:56,Cushing,A,15,Y,Y,J CLARK,MA41-20877,01/09/2017,5,5,-5,10,15,35,25,5,20,10,15,30,50,60
326	PSMT_export_2014-2025.csv	row 327	loaded	2017	73	73,WDCOOP,10158,HERNANDEZ,ELDON,19830807,04/28/2017,06:59,Cushing,A,14,N,Y,J CLARK,MA41-20877,01/09/2017,10,0,5,5,10,20,5,5,15,0,15,15,15,30
327	PSMT_export_2014-2025.csv	row 328	loaded	2017	74	74,WDCOOP,10056,LENZ,JULIE,19640502,04/28/2017,07:06,Cushing,A,1,N,Y,M DAHL,MA41-20877,01/09/2017,15,0,10,30,15,50,50,10,0,0,15,20,40,55
328	PSMT_export_2014-2025.csv	row 329	loaded	2017	75	75,WDCOOP,10035,MURPHY,DYLAN,19650624,04/28/2017,07:14,Cushing,A,3,Y,Y,T ROOS,MA41-20877,01/09/2017,0,0,5,10,25,45,50,10,10,10,10,30,35,20
329	PSMT_export_2014-2025.csv	row 330	loaded	2017	76	76,WDCOOP,10049,MURPHY,LOGAN,19600905,04/28/2017,07:18,Cushing,A,15,N,Y,M DAHL,MA41-20877,01/09/2017,0,0,10,25,25,45,65,10,20,15,25,20,35,45
330	PSMT_export_2014-2025.csv	row 331	loaded	2017	77	77,WDCOOP,10057,OHLENDORF,AMY,19630206,04/28/2017,07:22,Cushing,A,3,Y,Y,M DAHL,MA41-20877,01/09/2017,0,10,-5,10,20,35,25,0,10,5,25,25,50,35
331	PSMT_export_2014-2025.csv	row 332	loaded	2017	78	78,WDCOOP,10170,PITHAN,TONY,19861111,04/28/2017,07:32,Cushing,A,2,Y,Y,T ROOS,MA41-20877,01/09/2017,5,5,-5,10,10,40,35,0,0,0,15,20,25,20
332	PSMT_export_2014-2025.csv	row 333	loaded	2017	79	79,WDCOOP,10173,REIMERS,CODY,19890122,04/28/2017,07:34,Cushing,A,4,N,Y,M DAHL,MA41-20877,01/09/2017,15,5,5,15,10,0,10,10,10,5,15,15,25,15
333	PSMT_export_2014-2025.csv	row 334	loaded	2017	80	80,WDCOOP,10065,TEUT,RANDY,19650606,04/28/2017,07:41,Cushing,A,2,Y,Y,T ROOS,MA41-20877,01/09/2017,0,0,0,20,20,50,55,10,10,15,25,30,30,45
334	PSMT_export_2014-2025.csv	row 335	loaded	2017	81	81,WDCOOP,10040,VONNAHME,WADE,19660923,04/28/2017,07:48,Cushing,A,2,N,Y,J CLARK,MA41-20877,01/09/2017,15,10,10,25,35,30,25,0,0,5,15,25,10,20
335	PSMT_export_2014-2025.csv	row 336	loaded	2017	82	82,WDCOOP,10104,WENGER,MARK,19541114,04/28/2017,07:53,Cushing,A,2,N,Y,T ROOS,MA41-20877,01/09/2017,5,5,20,35,20,55,55,10,-5,10,20,15,40,30
336	PSMT_export_2014-2025.csv	row 337	loaded	2017	83	83,WDCOOP,10172,WIEDERIN,JUAN,19720807,04/28/2017,08:00,Cushing,A,0,Y,Y,J CLARK,MA41-20877,01/09/2017,15,5,0,10,25,5,10,0,5,0,20,10,25,40
337	PSMT_export_2014-2025.csv	row 338	loaded	2018	1	1,WDCOOP,10199,BOYSEN,TYLER,19930321,04/09/2018,06:41,Holstein,B,16,N,Y,M DAHL,MA41-20877,01/10/2018,15,5,0,10,15,20,20,5,0,10,20,25,5,0
338	PSMT_export_2014-2025.csv	row 339	loaded	2018	2	2,WDCOOP,10096,CARSTENS,RANDY,19840923,04/09/2018,06:46,Holstein,A,3,Y,Y,T ROOS,MA41-20877,01/10/2018,5,0,0,10,10,15,20,5,0,0,10,30,5,15
339	PSMT_export_2014-2025.csv	row 340	loaded	2018	3	3,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/09/2018,06:53,Holstein,A,15,Y,Y,J CLARK,MA41-20877,01/10/2018,10,-5,-5,35,15,35,25,15,0,5,15,25,5,25
340	PSMT_export_2014-2025.csv	row 341	loaded	2018	4	4,WDCOOP,10105,CRAWFORD,RYAN,19750918,04/09/2018,07:02,Holstein,A,1,Y,Y,J CLARK,MA41-20877,01/10/2018,5,5,5,20,10,40,40,10,5,5,5,20,30,15
341	PSMT_export_2014-2025.csv	row 342	loaded	2018	5	5,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/09/2018,07:08,Holstein,A,15,N,Y,M DAHL,MA41-20877,01/10/2018,5,10,0,20,25,40,40,-5,10,10,15,20,40,35
342	PSMT_export_2014-2025.csv	row 343	loaded	2018	6	6,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/09/2018,07:10,Holstein,A,3,Y,Y,T ROOS,MA41-20877,01/10/2018,5,5,5,15,20,35,35,0,0,10,20,25,40,40
343	PSMT_export_2014-2025.csv	row 344	loaded	2018	7	7,WDCOOP,10078,EISCHEID,VERNON,19751026,04/09/2018,07:17,Holstein,A,1,Y,Y,J CLARK,MA41-20877,01/10/2018,15,15,5,30,10,25,20,15,5,20,10,20,15,25
344	PSMT_export_2014-2025.csv	row 345	loaded	2018	8	8,WDCOOP,10185,EVERS,JULIE,19740108,04/09/2018,07:25,Holstein,A,15,N,Y,T ROOS,MA41-20877,01/10/2018,10,10,5,10,5,50,60,0,5,5,20,20,40,35
345	PSMT_export_2014-2025.csv	row 346	loaded	2018	9	9,WDCOOP,10204,HALLIGAN,CARLOS,19650625,04/09/2018,07:29,Holstein,B,14,Y,Y,J CLARK,MA41-20877,01/10/2018,5,5,15,15,20,45,40,10,5,5,15,15,45,50
346	PSMT_export_2014-2025.csv	row 347	loaded	2018	10	10,WDCOOP,10032,HERNANDEZ,MIGUEL,19560712,04/09/2018,07:34,Holstein,A,4,Y,Y,M DAHL,MA41-20877,01/10/2018,15,0,10,20,40,45,45,5,5,5,5,20,40,40
347	PSMT_export_2014-2025.csv	row 348	loaded	2018	11	11,WDCOOP,10076,KOCK,TREVOR,19790327,04/09/2018,07:44,Holstein,A,4,N,Y,T ROOS,MA41-20877,01/10/2018,15,0,0,20,15,40,35,25,0,0,15,15,25,25
348	PSMT_export_2014-2025.csv	row 349	loaded	2018	12	12,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/09/2018,07:49,Holstein,A,15,Y,Y,J CLARK,MA41-20877,01/10/2018,20,5,5,15,30,30,20,5,5,0,15,20,45,20
349	PSMT_export_2014-2025.csv	row 350	loaded	2018	13	13,WDCOOP,10045,MAHNKE,COREY,19670907,04/09/2018,07:52,Holstein,A,1,Y,Y,T ROOS,MA41-20877,01/10/2018,5,10,5,10,30,35,35,5,0,0,15,15,25,15
350	PSMT_export_2014-2025.csv	row 351	loaded	2018	14	14,WDCOOP,10124,NEPPL,DUSTIN,19791201,04/09/2018,08:01,Holstein,A,3,Y,Y,J CLARK,MA41-20877,01/10/2018,25,10,0,5,10,35,30,5,0,0,15,5,20,15
351	PSMT_export_2014-2025.csv	row 352	loaded	2018	15	15,WDCOOP,10082,NORDSTROM,RYAN,19600917,04/09/2018,08:05,Holstein,A,1,Y,Y,J CLARK,MA41-20877,01/10/2018,10,5,15,35,25,60,45,15,10,10,15,20,55,40
352	PSMT_export_2014-2025.csv	row 353	loaded	2018	16	16,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/09/2018,08:12,Holstein,A,14,Y,Y,J CLARK,MA41-20877,01/10/2018,-10,0,0,15,20,10,30,10,-10,5,25,20,20,35
353	PSMT_export_2014-2025.csv	row 354	loaded	2018	17	17,WDCOOP,10196,REIMERS,JULIE,19870802,04/09/2018,08:16,Holstein,B,24,N,Y,J CLARK,MA41-20877,01/10/2018,0,10,0,20,15,30,30,0,10,0,10,15,15,20
354	PSMT_export_2014-2025.csv	row 355	loaded	2018	18	18,WDCOOP,10054,REYES,NEIL,19731124,04/09/2018,08:22,Holstein,A,4,N,Y,M DAHL,MA41-20877,01/10/2018,10,10,-5,10,30,40,35,10,5,0,10,25,35,20
355	PSMT_export_2014-2025.csv	row 356	loaded	2018	19	19,WDCOOP,10052,ROHWER,JUAN,19590408,04/09/2018,08:31,Holstein,A,15,N,Y,M DAHL,MA41-20877,01/10/2018,15,5,15,30,30,40,35,15,5,0,20,15,40,40
356	PSMT_export_2014-2025.csv	row 357	loaded	2018	20	20,WDCOOP,10012,ROHWER,MARVIN,19570831,04/09/2018,08:36,Holstein,A,0,Y,Y,J CLARK,MA41-20877,01/10/2018,5,0,25,25,40,30,35,5,5,5,15,35,45,40
357	PSMT_export_2014-2025.csv	row 358	loaded	2018	21	21,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/09/2018,08:43,Holstein,A,15,N,Y,M DAHL,MA41-20877,01/10/2018,10,15,0,20,20,20,40,15,5,10,40,45,50,45
358	PSMT_export_2014-2025.csv	row 359	loaded	2018	22	22,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/09/2018,08:47,Holstein,A,1,Y,Y,J CLARK,MA41-20877,01/10/2018,5,0,15,30,15,45,40,5,10,15,20,30,35,25
359	PSMT_export_2014-2025.csv	row 360	loaded	2018	23	23,WDCOOP,10163,THIESSEN,ROGER,19690518,04/09/2018,08:52,Holstein,A,2,Y,Y,J CLARK,MA41-20877,01/10/2018,25,0,10,15,15,30,45,15,5,0,20,20,45,50
360	PSMT_export_2014-2025.csv	row 361	loaded	2018	24	24,WDCOOP,10183,UMLAND,RANDY,19630220,04/09/2018,08:58,Holstein,A,4,Y,Y,J CLARK,MA41-20877,01/10/2018,0,0,10,20,15,30,40,5,10,5,25,25,50,45
361	PSMT_export_2014-2025.csv	row 362	loaded	2018	25	25,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/09/2018,09:06,Holstein,A,14,Y,Y,M DAHL,MA41-20877,01/10/2018,10,10,10,25,20,25,15,0,10,15,20,30,15,20
362	PSMT_export_2014-2025.csv	row 363	loaded	2018	26	26,WDCOOP,10110,YOST,CURTIS,19730529,04/09/2018,09:12,Holstein,A,2,N,Y,M DAHL,MA41-20877,01/10/2018,10,10,5,20,30,50,35,5,0,10,10,15,25,25
363	PSMT_export_2014-2025.csv	row 364	loaded	2018	27	27,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/16/2018,06:43,Schleswig,A,1,Y,Y,T ROOS,MA41-20877,01/10/2018,15,5,5,5,25,25,20,5,0,15,30,35,25,35
364	PSMT_export_2014-2025.csv	row 365	loaded	2018	28	28,WDCOOP,10179,CASTILLO,LUIS,19810516,04/16/2018,06:48,Schleswig,A,1,N,Y,T ROOS,MA41-20877,01/10/2018,10,15,0,10,10,20,15,5,10,10,20,15,35,40
365	PSMT_export_2014-2025.csv	row 366	loaded	2018	29	29,WDCOOP,10148,CONOVER,HEATHER,19840427,04/16/2018,06:54,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/10/2018,-5,0,5,15,5,25,5,0,-10,5,5,15,25,35
366	PSMT_export_2014-2025.csv	row 367	loaded	2018	30	30,WDCOOP,10027,DOYLE,MEGAN,19590911,04/16/2018,06:58,Schleswig,A,0,N,Y,J CLARK,MA41-20877,01/10/2018,5,10,15,25,20,30,15,-5,0,-5,15,25,45,30
367	PSMT_export_2014-2025.csv	row 368	loaded	2018	31	31,WDCOOP,10140,EHLERS,JORGE,19611206,04/16/2018,07:04,Schleswig,A,1,Y,Y,T ROOS,MA41-20877,01/10/2018,10,10,0,35,10,30,20,-5,5,5,25,20,45,40
368	PSMT_export_2014-2025.csv	row 369	loaded	2018	32	32,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/16/2018,07:13,Schleswig,A,1,N,Y,J CLARK,MA41-20877,01/10/2018,0,-5,0,20,15,30,25,15,0,10,10,35,55,45
369	PSMT_export_2014-2025.csv	row 370	loaded	2018	33	33,WDCOOP,10014,GOSCH,VERNON,19591201,04/16/2018,07:19,Schleswig,A,3,Y,Y,J CLARK,MA41-20877,01/10/2018,-10,5,10,30,35,65,60,0,5,40,65,80,50,999
370	PSMT_export_2014-2025.csv	row 371	loaded	2018	34	34,WDCOOP,10039,GRONAU,CHAD,19610512,04/16/2018,07:25,Schleswig,A,1,N,Y,J CLARK,MA41-20877,01/10/2018,-5,-5,15,25,25,55,60,0,0,10,25,15,45,35
371	PSMT_export_2014-2025.csv	row 372	loaded	2018	35	35,WDCOOP,10113,HANSEN,NATHAN,19870726,04/16/2018,07:32,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/10/2018,15,-5,0,15,15,20,25,5,0,5,10,10,5,5
372	PSMT_export_2014-2025.csv	row 373	loaded	2018	36	36,WDCOOP,10141,IRLBECK,RONALD,19750723,04/16/2018,07:37,Schleswig,A,15,N,Y,J CLARK,MA41-20877,01/10/2018,0,5,0,10,10,20,35,10,15,5,25,25,15,5
373	PSMT_export_2014-2025.csv	row 374	loaded	2018	37	37,WDCOOP,10084,KRUSE,SCOTT,19691020,04/16/2018,07:43,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/10/2018,5,5,30,30,25,50,45,20,-5,5,40,35,25,30
374	PSMT_export_2014-2025.csv	row 375	loaded	2018	38	38,WDCOOP,10138,LAHR,DENISE,19770723,04/16/2018,07:47,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/10/2018,10,10,0,15,15,25,20,0,-5,0,20,10,55,35
375	PSMT_export_2014-2025.csv	row 376	loaded	2018	39	39,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/16/2018,07:52,Schleswig,A,14,N,Y,T ROOS,MA41-20877,01/10/2018,10,5,5,15,25,25,35,15,0,-5,15,15,35,35
376	PSMT_export_2014-2025.csv	row 377	loaded	2018	40	40,WDCOOP,10089,MORALES,KEVIN,19711021,04/16/2018,08:00,Schleswig,A,1,Y,Y,M DAHL,MA41-20877,01/10/2018,0,-5,-5,10,15,45,25,5,15,0,20,20,35,35
377	PSMT_export_2014-2025.csv	row 378	loaded	2018	41	41,WDCOOP,10178,MORALES,LEON,19600111,04/16/2018,08:07,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/10/2018,0,10,5,20,30,10,20,0,5,5,20,20,25,10
378	PSMT_export_2014-2025.csv	row 379	loaded	2018	42	42,WDCOOP,10188,NAEVE,HANNAH,19740602,04/16/2018,08:13,Schleswig,A,15,Y,Y,M DAHL,MA41-20877,01/10/2018,10,5,5,10,15,10,10,-5,10,0,20,15,40,40
379	PSMT_export_2014-2025.csv	row 380	loaded	2018	43	43,WDCOOP,10102,NEPPL,LAVERN,19540914,04/16/2018,08:17,Schleswig,A,4,Y,Y,J CLARK,MA41-20877,01/10/2018,-5,15,10,25,25,55,45,10,5,15,20,50,40,50
380	PSMT_export_2014-2025.csv	row 381	loaded	2018	44	44,WDCOOP,10187,PUDENZ,DEBRA,19860421,04/16/2018,08:26,Schleswig,A,14,Y,Y,T ROOS,MA41-20877,01/10/2018,10,0,-5,15,10,25,15,15,5,0,15,15,30,25
381	PSMT_export_2014-2025.csv	row 382	loaded	2018	45	45,WDCOOP,10046,RICKERS,LARRY,19590323,04/16/2018,08:28,Schleswig,A,14,Y,Y,J CLARK,MA41-20877,01/10/2018,5,10,10,40,25,35,50,0,5,10,20,40,50,45
382	PSMT_export_2014-2025.csv	row 383	loaded	2018	46	46,WDCOOP,10155,SCHAU,JASON,19860617,04/16/2018,08:36,Schleswig,A,14,Y,Y,J CLARK,MA41-20877,01/10/2018,5,10,0,15,10,30,15,-5,5,0,0,10,0,5
383	PSMT_export_2014-2025.csv	row 384	loaded	2018	47	47,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/16/2018,08:41,Schleswig,A,4,Y,Y,J CLARK,MA41-20877,01/10/2018,15,0,10,25,15,40,50,15,0,5,25,25,50,45
384	PSMT_export_2014-2025.csv	row 385	loaded	2018	48	48,WDCOOP,10194,THIESSEN,AUSTIN,19800127,04/16/2018,08:46,Schleswig,A,3,Y,Y,J CLARK,MA41-20877,01/10/2018,15,10,0,15,10,15,15,15,5,0,15,20,10,5
385	PSMT_export_2014-2025.csv	row 386	loaded	2018	49	49,WDCOOP,10176,UMLAND,GARRETT,19910707,04/16/2018,08:55,Schleswig,A,2,N,Y,J CLARK,MA41-20877,01/10/2018,10,5,5,25,20,10,15,5,10,15,15,10,10,10
386	PSMT_export_2014-2025.csv	row 387	loaded	2018	50	50,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/16/2018,09:02,Schleswig,A,4,N,Y,M DAHL,MA41-20877,01/10/2018,5,5,5,15,30,35,30,5,0,20,20,20,20,15
387	PSMT_export_2014-2025.csv	row 388	loaded	2018	51	51,WDCOOP,10042,VONNAHME,MEGAN,19580517,04/16/2018,09:07,Schleswig,A,2,N,Y,M DAHL,MA41-20877,01/10/2018,5,-10,15,30,30,40,25,0,-5,10,30,20,60,70
388	PSMT_export_2014-2025.csv	row 389	loaded	2018	52	52,WDCOOP,10061,EHLERS,MERLIN,19660814,04/23/2018,06:41,Galva,A,0,N,Y,T ROOS,MA41-20877,01/10/2018,25,-5,5,35,20,35,55,10,5,15,25,25,30,45
389	PSMT_export_2014-2025.csv	row 390	loaded	2018	53	53,WDCOOP,10122,FRAHM,SHANE,19790211,04/23/2018,06:48,Galva,A,0,Y,Y,M DAHL,MA41-20877,01/10/2018,0,10,0,10,10,45,35,5,5,5,15,25,10,-10
390	PSMT_export_2014-2025.csv	row 391	loaded	2018	54	54,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/23/2018,06:55,Galva,A,4,Y,Y,M DAHL,MA41-20877,01/10/2018,5,0,10,20,25,40,20,-5,-10,-5,15,20,60,70
391	PSMT_export_2014-2025.csv	row 392	loaded	2018	55	55,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/23/2018,06:58,Galva,A,0,N,Y,M DAHL,MA41-20877,01/10/2018,-5,10,0,5,15,10,20,15,5,-5,10,5,10,20
392	PSMT_export_2014-2025.csv	row 393	loaded	2018	56	56,WDCOOP,10152,IRLBECK,SHANE,19880917,04/23/2018,07:07,Galva,A,4,N,Y,J CLARK,MA41-20877,01/10/2018,5,15,5,15,15,25,30,0,10,0,25,0,20,5
393	PSMT_export_2014-2025.csv	row 394	loaded	2018	57	57,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/23/2018,07:14,Galva,A,4,N,Y,J CLARK,MA41-20877,01/10/2018,0,10,-5,15,5,15,5,25,5,5,10,20,10,20
394	PSMT_export_2014-2025.csv	row 395	loaded	2018	58	58,WDCOOP,10171,MEGGERS,KYLE,19580711,04/23/2018,07:20,Galva,A,3,Y,Y,T ROOS,MA41-20877,01/10/2018,5,10,0,15,30,35,40,10,-5,15,20,35,55,45
395	PSMT_export_2014-2025.csv	row 396	loaded	2018	59	59,WDCOOP,10175,OTTING,KEVIN,19790204,04/23/2018,07:24,Galva,A,2,Y,Y,M DAHL,MA41-20877,01/10/2018,5,0,0,20,5,25,25,10,0,0,20,15,15,25
396	PSMT_export_2014-2025.csv	row 397	loaded	2018	60	60,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/23/2018,07:31,Galva,A,14,N,Y,J CLARK,MA41-20877,01/10/2018,15,-5,15,25,30,40,45,5,15,15,20,15,60,50
397	PSMT_export_2014-2025.csv	row 398	loaded	2018	61	61,WDCOOP,10075,SIEVERS,ALAN,19670904,04/23/2018,07:38,Galva,A,4,Y,Y,J CLARK,MA41-20877,01/10/2018,5,0,10,20,25,40,20,20,10,5,20,35,40,30
398	PSMT_export_2014-2025.csv	row 399	loaded	2018	62	62,WDCOOP,10193,STRUCK,RONALD,19811124,04/23/2018,07:43,Galva,A,15,Y,Y,T ROOS,MA41-20877,01/10/2018,10,0,0,10,10,10,25,10,5,-5,10,10,30,35
399	PSMT_export_2014-2025.csv	row 400	loaded	2018	63	63,WDCOOP,10029,TEUT,TODD,19590422,04/23/2018,07:47,Galva,A,14,Y,Y,M DAHL,MA41-20877,01/10/2018,5,0,10,25,40,65,60,25,10,5,35,20,60,60
400	PSMT_export_2014-2025.csv	row 401	loaded	2018	64	64,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/23/2018,07:54,Galva,A,1,Y,Y,J CLARK,MA41-20877,01/10/2018,-5,0,10,10,20,45,35,5,10,10,25,20,25,20
401	PSMT_export_2014-2025.csv	row 402	loaded	2018	65	65,WDCOOP,10019,UMLAND,RYAN,19650403,04/23/2018,07:59,Galva,A,4,Y,Y,J CLARK,MA41-20877,01/10/2018,0,15,10,20,20,25,20,15,15,10,35,30,35,45
402	PSMT_export_2014-2025.csv	row 403	loaded	2018	66	66,WDCOOP,10034,VEGA,DUSTIN,19570323,04/23/2018,08:04,Galva,A,1,N,Y,M DAHL,MA41-20877,01/10/2018,10,20,5,35,20,25,50,20,15,10,30,20,60,55
403	PSMT_export_2014-2025.csv	row 404	loaded	2018	67	67,WDCOOP,10162,VEGA,JUAN,19851212,04/23/2018,08:10,Galva,A,2,Y,Y,T ROOS,MA41-20877,01/10/2018,10,5,5,5,20,15,25,10,15,10,10,20,10,10
404	PSMT_export_2014-2025.csv	row 405	loaded	2018	68	68,WDCOOP,10191,VOLLMAR,JASON,19880314,04/23/2018,08:20,Galva,A,15,N,Y,M DAHL,MA41-20877,01/10/2018,0,10,0,5,10,10,15,15,5,-5,10,10,20,20
405	PSMT_export_2014-2025.csv	row 406	loaded	2018	69	69,WDCOOP,10130,WESSEL,KENNETH,19691013,04/23/2018,08:25,Galva,A,0,N,Y,T ROOS,MA41-20877,01/10/2018,0,-5,10,25,10,40,40,5,5,10,15,20,45,40
406	PSMT_export_2014-2025.csv	row 407	loaded	2018	70	70,WDCOOP,10166,BUBKE,RUSSELL,19720602,04/30/2018,06:42,Cushing,A,4,N,Y,T ROOS,MA41-20877,01/10/2018,0,0,0,20,15,55,40,5,5,5,20,25,40,55
407	PSMT_export_2014-2025.csv	row 408	loaded	2018	71	71,WDCOOP,10064,BUELT,PAMELA,19761107,04/30/2018,06:49,Cushing,A,2,Y,Y,J CLARK,MA41-20877,01/10/2018,15,10,0,25,20,55,45,15,5,5,15,25,20,30
408	PSMT_export_2014-2025.csv	row 409	loaded	2018	72	72,WDCOOP,10085,DOSE,BRUCE,19700925,04/30/2018,06:56,Cushing,A,2,Y,Y,M DAHL,MA41-20877,01/10/2018,5,0,-5,15,15,30,20,0,20,10,15,30,45,65
409	PSMT_export_2014-2025.csv	row 410	loaded	2018	73	73,WDCOOP,10158,HERNANDEZ,ELDON,19830807,04/30/2018,07:00,Cushing,A,1,Y,Y,T ROOS,MA41-20877,01/10/2018,10,-5,5,5,10,20,5,5,15,0,15,15,20,25
410	PSMT_export_2014-2025.csv	row 411	loaded	2018	74	74,WDCOOP,10056,LENZ,JULIE,19640502,04/30/2018,07:07,Cushing,A,4,N,Y,J CLARK,MA41-20877,01/10/2018,15,0,10,30,20,45,50,10,0,0,15,25,40,60
411	PSMT_export_2014-2025.csv	row 412	loaded	2018	75	75,WDCOOP,10035,MURPHY,DYLAN,19650624,04/30/2018,07:14,Cushing,A,4,Y,Y,J CLARK,MA41-20877,01/10/2018,0,0,10,10,25,50,55,5,10,10,5,30,40,20
412	PSMT_export_2014-2025.csv	row 413	loaded	2018	76	76,WDCOOP,10049,MURPHY,LOGAN,19600905,04/30/2018,07:18,Cushing,A,1,N,Y,M DAHL,MA41-20877,01/10/2018,0,5,10,25,25,50,60,10,20,15,25,20,35,50
413	PSMT_export_2014-2025.csv	row 414	loaded	2018	77	77,WDCOOP,10200,NEPPL,DOUG,19810517,04/30/2018,07:26,Cushing,B,16,N,Y,T ROOS,MA41-20877,01/10/2018,5,5,0,15,10,35,30,10,10,0,15,15,20,15
414	PSMT_export_2014-2025.csv	row 415	loaded	2018	78	78,WDCOOP,10057,OHLENDORF,AMY,19630206,04/30/2018,07:32,Cushing,A,4,N,Y,T ROOS,MA41-20877,01/10/2018,0,10,0,10,20,30,25,-5,5,5,30,25,55,40
415	PSMT_export_2014-2025.csv	row 416	loaded	2018	79	79,WDCOOP,10170,PITHAN,TONY,19861111,04/30/2018,07:37,Cushing,A,15,Y,Y,J CLARK,MA41-20877,01/10/2018,10,5,-5,10,10,40,30,-5,0,0,15,25,25,20
416	PSMT_export_2014-2025.csv	row 417	loaded	2018	80	80,WDCOOP,10173,REIMERS,CODY,19890122,04/30/2018,07:40,Cushing,A,1,Y,Y,T ROOS,MA41-20877,01/10/2018,20,5,5,20,15,-5,15,15,10,5,20,15,30,20
417	PSMT_export_2014-2025.csv	row 418	loaded	2018	81	81,WDCOOP,10065,TEUT,RANDY,19650606,04/30/2018,07:49,Cushing,A,3,Y,Y,T ROOS,MA41-20877,01/10/2018,0,0,0,10,20,50,60,10,10,15,40,35,30,50
418	PSMT_export_2014-2025.csv	row 419	loaded	2018	82	82,WDCOOP,10040,VONNAHME,WADE,19660923,04/30/2018,07:53,Cushing,A,14,N,Y,J CLARK,MA41-20877,01/10/2018,10,15,15,25,35,25,20,-5,0,10,15,25,10,25
419	PSMT_export_2014-2025.csv	row 420	loaded	2018	83	83,WDCOOP,10104,WENGER,MARK,19541114,04/30/2018,07:59,Cushing,A,3,Y,Y,J CLARK,MA41-20877,01/10/2018,5,0,20,35,20,50,55,10,0,10,20,25,40,30
420	PSMT_export_2014-2025.csv	row 421	loaded	2018	84	84,WDCOOP,10172,WIEDERIN,JUAN,19720807,04/30/2018,08:05,Cushing,A,2,Y,Y,J CLARK,MA41-20877,01/10/2018,15,5,0,10,25,5,15,-5,5,0,20,15,25,40
421	PSMT_export_2014-2025.csv	row 422	loaded	2018	85	85,WDCOOP,10206,WULF,LARRY,19781016,04/30/2018,08:11,Cushing,B,24,N,Y,M DAHL,MA41-20877,01/10/2018,10,10,10,15,15,20,15,10,5,0,15,10,20,15
422	PSMT_export_2014-2025.csv	row 423	loaded	2019	1	1,WDCOOP,10199,BOYSEN,TYLER,19930321,04/09/2019,06:43,Holstein,A,3,N,Y,T ROOS,MA41-20877,01/11/2019,15,5,0,15,15,25,15,5,5,10,20,25,5,-5
423	PSMT_export_2014-2025.csv	row 424	loaded	2019	2	2,WDCOOP,10096,CARSTENS,RANDY,19840923,04/09/2019,06:49,Holstein,A,15,N,Y,T ROOS,MA41-20877,01/11/2019,5,0,0,15,10,20,20,5,-5,0,10,35,5,15
424	PSMT_export_2014-2025.csv	row 425	loaded	2019	3	3,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/09/2019,06:56,Holstein,A,1,N,Y,T ROOS,MA41-20877,01/11/2019,10,-5,-5,35,20,30,30,15,-5,10,20,35,10,30
425	PSMT_export_2014-2025.csv	row 426	loaded	2019	4	4,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/09/2019,07:02,Holstein,A,3,Y,Y,M DAHL,MA41-20877,01/11/2019,5,5,0,20,30,35,45,0,15,10,15,15,35,35
426	PSMT_export_2014-2025.csv	row 427	loaded	2019	5	5,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/09/2019,07:04,Holstein,A,14,Y,Y,M DAHL,MA41-20877,01/11/2019,5,0,5,15,15,30,40,0,0,10,20,30,40,35
427	PSMT_export_2014-2025.csv	row 428	loaded	2019	6	6,WDCOOP,10078,EISCHEID,VERNON,19751026,04/09/2019,07:12,Holstein,A,0,N,Y,T ROOS,MA41-20877,01/11/2019,15,20,5,30,15,30,20,15,5,20,15,25,20,25
428	PSMT_export_2014-2025.csv	row 429	loaded	2019	7	7,WDCOOP,10185,EVERS,JULIE,19740801,04/09/2019,07:20,Holstein,A,15,Y,Y,T ROOS,MA41-20877,01/11/2019,10,15,10,15,10,55,60,5,5,5,20,15,45,35
429	PSMT_export_2014-2025.csv	row 430	loaded	2019	8	8,WDCOOP,10032,HERNANDEZ,MIGUEL,19560712,04/09/2019,07:24,Holstein,A,0,Y,Y,J CLARK,MA41-20877,01/11/2019,15,5,10,20,35,45,50,0,5,5,5,20,40,40
430	PSMT_export_2014-2025.csv	row 431	loaded	2019	9	9,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/09/2019,07:32,Holstein,A,4,Y,Y,M DAHL,MA41-20877,01/11/2019,15,5,5,10,25,25,35,5,5,5,20,35,25,20
431	PSMT_export_2014-2025.csv	row 432	loaded	2019	10	10,WDCOOP,10076,KOCK,TREVOR,19790327,04/09/2019,07:37,Holstein,A,3,N,Y,J CLARK,MA41-20877,01/11/2019,15,0,0,15,15,45,35,25,-5,0,20,15,20,30
432	PSMT_export_2014-2025.csv	row 433	loaded	2019	11	11,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/09/2019,07:44,Holstein,A,14,Y,Y,J CLARK,MA41-20877,01/11/2019,25,5,5,15,35,25,15,5,5,0,15,20,45,25
433	PSMT_export_2014-2025.csv	row 434	loaded	2019	12	12,WDCOOP,10045,MAHNKE,COREY,19670907,04/09/2019,07:47,Holstein,A,1,Y,Y,T ROOS,MA41-20877,01/11/2019,10,15,5,10,35,40,30,5,5,0,15,20,25,15
434	PSMT_export_2014-2025.csv	row 435	loaded	2019	13	13,WDCOOP,10082,NORDSTROM,RYAN,19600917,04/09/2019,07:54,Holstein,A,4,Y,Y,J CLARK,MA41-20877,01/11/2019,5,0,15,35,25,55,50,20,10,10,15,20,60,40
435	PSMT_export_2014-2025.csv	row 436	loaded	2019	14	14,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/09/2019,08:02,Holstein,A,14,Y,Y,T ROOS,MA41-20877,01/11/2019,-5,0,0,25,20,15,25,10,-10,5,25,20,25,40
436	PSMT_export_2014-2025.csv	row 437	loaded	2019	15	15,WDCOOP,10196,REIMERS,JULIE,19870802,04/09/2019,08:05,Holstein,A,3,Y,Y,J CLARK,MA41-20877,01/11/2019,0,10,0,20,20,35,30,0,10,0,15,15,15,25
437	PSMT_export_2014-2025.csv	row 438	loaded	2019	16	16,WDCOOP,10052,ROHWER,JUAN,19590408,04/09/2019,08:12,Holstein,A,3,Y,Y,J CLARK,MA41-20877,01/11/2019,15,0,15,35,30,45,40,10,5,0,25,15,45,35
438	PSMT_export_2014-2025.csv	row 439	loaded	2019	17	17,WDCOOP,10012,ROHWER,MARVIN,19570831,04/09/2019,08:20,Holstein,A,2,Y,Y,M DAHL,MA41-20877,01/11/2019,0,0,25,30,55,25,40,5,5,0,15,35,50,40
439	PSMT_export_2014-2025.csv	row 440	loaded	2019	18	18,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/09/2019,08:24,Holstein,A,14,Y,Y,T ROOS,MA41-20877,01/11/2019,10,15,0,25,20,25,45,15,10,10,40,45,45,50
440	PSMT_export_2014-2025.csv	row 441	loaded	2019	19	19,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/09/2019,08:32,Holstein,A,1,Y,Y,J CLARK,MA41-20877,01/11/2019,5,0,15,30,10,40,35,5,10,20,20,30,35,30
441	PSMT_export_2014-2025.csv	row 442	loaded	2019	20	20,WDCOOP,10163,THIESSEN,ROGER,19690518,04/09/2019,08:36,Holstein,A,3,N,Y,J CLARK,MA41-20877,01/11/2019,30,0,15,15,15,30,45,20,5,0,25,25,50,50
442	PSMT_export_2014-2025.csv	row 443	loaded	2019	21	21,WDCOOP,10183,UMLAND,RANDY,19630220,04/09/2019,08:43,Holstein,A,4,Y,Y,T ROOS,MA41-20877,01/11/2019,0,5,10,20,15,35,45,10,10,5,25,25,45,40
443	PSMT_export_2014-2025.csv	row 444	loaded	2019	22	22,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/09/2019,08:47,Holstein,A,1,N,Y,J CLARK,MA41-20877,01/11/2019,10,15,10,25,15,30,15,5,10,15,20,30,15,20
444	PSMT_export_2014-2025.csv	row 445	loaded	2019	23	23,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/18/2019,06:43,Schleswig,A,14,Y,Y,J CLARK,MA41-20877,01/11/2019,10,0,5,5,25,20,25,5,0,15,35,35,30,35
445	PSMT_export_2014-2025.csv	row 446	loaded	2019	24	24,WDCOOP,10179,CASTILLO,LUIS,19810516,04/18/2019,06:50,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/11/2019,10,20,0,10,10,20,15,5,10,10,20,15,40,35
446	PSMT_export_2014-2025.csv	row 447	loaded	2019	25	25,WDCOOP,10148,CONOVER,HEATHER,19840427,04/18/2019,06:54,Schleswig,A,15,Y,Y,T ROOS,MA41-20877,01/11/2019,-5,0,5,15,0,25,10,5,-10,5,0,15,30,40
447	PSMT_export_2014-2025.csv	row 448	loaded	2019	26	26,WDCOOP,10027,DOYLE,MEGAN,19590911,04/18/2019,06:58,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/11/2019,5,10,15,30,20,25,20,-5,0,-5,20,25,50,25
448	PSMT_export_2014-2025.csv	row 449	loaded	2019	27	27,WDCOOP,10140,EHLERS,JORGE,19611206,04/18/2019,07:04,Schleswig,A,14,Y,Y,M DAHL,MA41-20877,01/11/2019,10,15,0,30,10,30,15,-10,10,5,25,25,50,35
449	PSMT_export_2014-2025.csv	row 450	loaded	2019	28	28,WDCOOP,10014,GOSCH,VERNON,19591201,04/18/2019,07:14,Schleswig,A,2,Y,Y,J CLARK,MA41-20877,01/11/2019,-10,0,10,30,35,70,65,-5,5,40,70,80,55,999
450	PSMT_export_2014-2025.csv	row 451	loaded	2019	29	29,WDCOOP,10093,GOTTO,TONY,19830805,04/18/2019,07:20,Schleswig,A,14,Y,Y,M DAHL,MA41-20877,01/11/2019,0,-5,-5,15,25,10,0,10,5,5,10,5,15,15
451	PSMT_export_2014-2025.csv	row 452	loaded	2019	30	30,WDCOOP,10039,GRONAU,CHAD,19611205,04/18/2019,07:23,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/11/2019,-5,-10,15,25,20,55,65,0,5,10,30,20,40,35
452	PSMT_export_2014-2025.csv	row 453	loaded	2019	31	31,WDCOOP,10113,HANSEN,NATHAN,19870726,04/18/2019,07:28,Schleswig,A,0,Y,Y,T ROOS,MA41-20877,01/11/2019,20,-5,0,15,15,25,25,5,5,5,10,0,10,10
453	PSMT_export_2014-2025.csv	row 454	loaded	2019	32	32,WDCOOP,10141,IRLBECK,RONALD,19750723,04/18/2019,07:34,Schleswig,A,14,N,Y,M DAHL,MA41-20877,01/11/2019,0,0,5,15,10,20,40,5,15,5,25,25,20,5
454	PSMT_export_2014-2025.csv	row 455	loaded	2019	33	33,WDCOOP,10084,KRUSE,SCOTT,19691020,04/18/2019,07:43,Schleswig,A,15,Y,Y,T ROOS,MA41-20877,01/11/2019,5,0,30,30,25,55,40,20,-10,5,40,35,30,30
455	PSMT_export_2014-2025.csv	row 456	loaded	2019	34	34,WDCOOP,10138,LAHR,DENISE,19770723,04/18/2019,07:49,Schleswig,A,14,Y,Y,M DAHL,MA41-20877,01/11/2019,15,10,0,15,20,25,25,0,-5,0,20,15,55,35
456	PSMT_export_2014-2025.csv	row 457	loaded	2019	35	35,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/18/2019,07:53,Schleswig,A,3,Y,Y,T ROOS,MA41-20877,01/11/2019,10,5,5,15,25,20,40,20,0,-5,15,15,40,40
457	PSMT_export_2014-2025.csv	row 458	loaded	2019	36	36,WDCOOP,10089,MORALES,KEVIN,19711021,04/18/2019,07:59,Schleswig,A,3,Y,Y,J CLARK,MA41-20877,01/11/2019,0,-10,-5,15,20,40,25,5,20,5,25,20,40,40
458	PSMT_export_2014-2025.csv	row 459	loaded	2019	37	37,WDCOOP,10178,MORALES,LEON,19600111,04/18/2019,08:08,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/11/2019,0,10,5,20,30,15,20,5,0,5,20,20,25,10
459	PSMT_export_2014-2025.csv	row 460	loaded	2019	38	38,WDCOOP,10188,NAEVE,HANNAH,19740602,04/18/2019,08:13,Schleswig,A,14,Y,Y,T ROOS,MA41-20877,01/11/2019,10,5,5,10,10,15,10,-5,10,0,20,15,45,45
460	PSMT_export_2014-2025.csv	row 461	loaded	2019	39	39,WDCOOP,10187,PUDENZ,DEBRA,19860421,04/18/2019,08:17,Schleswig,A,3,Y,Y,J CLARK,MA41-20877,01/11/2019,5,0,-5,15,10,30,10,15,5,0,10,15,30,30
461	PSMT_export_2014-2025.csv	row 462	loaded	2019	40	40,WDCOOP,10046,RICKERS,LARRY,19590323,04/18/2019,08:24,Schleswig,A,1,Y,Y,J CLARK,MA41-20877,01/11/2019,5,10,10,40,20,35,50,-5,5,10,30,40,55,50
462	PSMT_export_2014-2025.csv	row 463	loaded	2019	41	41,WDCOOP,10155,SCHAU,JASON,19860617,04/18/2019,08:28,Schleswig,A,1,N,Y,J CLARK,MA41-20877,01/11/2019,5,10,0,20,10,30,15,-5,10,0,0,10,-5,10
463	PSMT_export_2014-2025.csv	row 464	loaded	2019	42	42,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/18/2019,08:37,Schleswig,A,0,N,Y,M DAHL,MA41-20877,01/11/2019,10,0,10,25,15,40,50,15,5,5,25,30,50,50
464	PSMT_export_2014-2025.csv	row 465	loaded	2019	43	43,WDCOOP,10212,SEGEBART,CARLOS,19890328,04/18/2019,08:43,Schleswig,B,15,Y,Y,J CLARK,MA41-20877,01/11/2019,10,0,0,15,15,10,15,10,0,-5,5,20,15,20
465	PSMT_export_2014-2025.csv	row 466	loaded	2019	44	44,WDCOOP,10194,THIESSEN,AUSTIN,19800127,04/18/2019,08:49,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/11/2019,20,15,0,15,15,15,20,20,10,0,15,20,15,5
466	PSMT_export_2014-2025.csv	row 467	loaded	2019	45	45,WDCOOP,10176,UMLAND,GARRETT,19910707,04/18/2019,08:55,Schleswig,A,0,Y,Y,J CLARK,MA41-20877,01/11/2019,10,5,5,25,20,10,15,5,15,15,15,10,10,5
467	PSMT_export_2014-2025.csv	row 468	loaded	2019	46	46,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/18/2019,09:01,Schleswig,A,4,Y,Y,J CLARK,MA41-20877,01/11/2019,10,5,5,15,35,35,35,5,0,20,20,20,20,10
468	PSMT_export_2014-2025.csv	row 469	loaded	2019	47	47,WDCOOP,10064,BUELT,PAMELA,19761107,04/24/2019,06:43,Galva,A,1,N,Y,M DAHL,MA41-20877,01/11/2019,15,10,0,20,20,50,50,15,5,5,15,30,20,25
469	PSMT_export_2014-2025.csv	row 470	loaded	2019	48	48,WDCOOP,10061,EHLERS,MERLIN,19660814,04/24/2019,06:48,Galva,A,14,Y,Y,M DAHL,MA41-20877,01/11/2019,20,-5,0,35,20,35,55,15,5,15,25,25,35,40
470	PSMT_export_2014-2025.csv	row 471	loaded	2019	49	49,WDCOOP,10122,FRAHM,SHANE,19790211,04/24/2019,06:52,Galva,A,2,Y,Y,J CLARK,MA41-20877,01/11/2019,-5,10,5,15,10,40,30,5,5,5,15,25,15,-10
471	PSMT_export_2014-2025.csv	row 472	loaded	2019	50	50,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/24/2019,06:59,Galva,A,4,N,Y,J CLARK,MA41-20877,01/11/2019,5,5,10,15,20,45,20,0,-10,-5,15,15,55,70
472	PSMT_export_2014-2025.csv	row 473	loaded	2019	51	51,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/24/2019,07:04,Galva,A,0,Y,Y,J CLARK,MA41-20877,01/11/2019,-5,10,0,5,15,10,20,15,5,0,10,5,10,20
473	PSMT_export_2014-2025.csv	row 474	loaded	2019	52	52,WDCOOP,10152,IRLBECK,SHANE,19880917,04/24/2019,07:14,Galva,A,2,Y,Y,J CLARK,MA41-20877,01/11/2019,5,20,5,15,35,25,25,-5,5,0,25,0,25,10
474	PSMT_export_2014-2025.csv	row 475	loaded	2019	53	53,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/24/2019,07:18,Galva,A,1,Y,Y,M DAHL,MA41-20877,01/11/2019,0,10,-5,15,5,15,10,25,0,5,10,20,15,20
475	PSMT_export_2014-2025.csv	row 476	loaded	2019	54	54,WDCOOP,10171,MEGGERS,KYLE,19580711,04/24/2019,07:24,Galva,A,2,Y,Y,J CLARK,MA41-20877,01/11/2019,5,10,0,15,30,35,45,10,-5,15,20,35,60,40
476	PSMT_export_2014-2025.csv	row 477	loaded	2019	55	55,WDCOOP,10175,OTTING,KEVIN,19790204,04/24/2019,07:29,Galva,A,3,N,Y,J CLARK,MA41-20877,01/11/2019,0,5,0,25,5,20,25,10,0,0,20,15,15,25
477	PSMT_export_2014-2025.csv	row 478	loaded	2019	56	56,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/24/2019,07:38,Galva,A,15,Y,Y,J CLARK,MA41-20877,01/11/2019,15,-5,15,25,25,45,50,0,15,15,15,15,65,55
478	PSMT_export_2014-2025.csv	row 479	loaded	2019	57	57,WDCOOP,10075,SIEVERS,ALAN,19670904,04/24/2019,07:42,Galva,A,2,N,Y,J CLARK,MA41-20877,01/11/2019,5,0,10,15,25,45,25,20,10,15,25,40,45,25
479	PSMT_export_2014-2025.csv	row 480	loaded	2019	58	58,WDCOOP,10193,STRUCK,RONALD,19811124,04/24/2019,07:48,Galva,A,15,Y,Y,J CLARK,MA41-20877,01/11/2019,5,5,5,10,15,10,25,10,0,-5,10,10,30,35
480	PSMT_export_2014-2025.csv	row 481	loaded	2019	59	59,WDCOOP,10208,STRUCK,TINA,19660301,04/24/2019,07:56,Galva,B,3,Y,Y,T ROOS,MA41-20877,01/11/2019,10,10,5,15,20,35,40,15,10,5,20,10,35,40
481	PSMT_export_2014-2025.csv	row 482	loaded	2019	60	60,WDCOOP,10029,TEUT,TODD,19590422,04/24/2019,08:00,Galva,A,15,Y,Y,J CLARK,MA41-20877,01/11/2019,0,0,10,25,40,70,65,30,10,5,35,15,65,60
482	PSMT_export_2014-2025.csv	row 483	loaded	2019	61	61,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/24/2019,08:08,Galva,A,15,Y,Y,T ROOS,MA41-20877,01/11/2019,0,0,10,10,25,45,40,10,10,10,25,15,30,20
483	PSMT_export_2014-2025.csv	row 484	loaded	2019	62	62,WDCOOP,10019,UMLAND,RYAN,19650403,04/24/2019,08:10,Galva,A,1,Y,Y,T ROOS,MA41-20877,01/11/2019,5,10,10,20,20,25,20,15,15,5,35,30,40,45
484	PSMT_export_2014-2025.csv	row 485	loaded	2019	63	63,WDCOOP,10162,VEGA,JUAN,19851212,04/24/2019,08:18,Galva,A,0,N,Y,J CLARK,MA41-20877,01/11/2019,10,5,10,5,20,20,30,10,15,10,10,25,5,10
485	PSMT_export_2014-2025.csv	row 486	loaded	2019	64	64,WDCOOP,10191,VOLLMAR,JASON,19880314,04/24/2019,08:25,Galva,A,3,N,Y,M DAHL,MA41-20877,01/11/2019,5,10,0,5,10,15,10,10,0,-5,10,10,20,25
486	PSMT_export_2014-2025.csv	row 487	loaded	2019	65	65,WDCOOP,10130,WESSEL,KENNETH,19691013,04/24/2019,08:32,Galva,A,15,N,Y,M DAHL,MA41-20877,01/11/2019,0,-5,10,25,10,35,35,5,10,10,15,30,45,40
487	PSMT_export_2014-2025.csv	row 488	loaded	2019	66	66,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/25/2019,06:40,Clinic,R,16,N,Y,M DAHL,GSI-18114,01/11/2019,10,-5,-5,35,20,30,30,10,-5,5,5,35,10,30
488	PSMT_export_2014-2025.csv	row 489	loaded	2019	67	67,WDCOOP,10166,BUBKE,RUSSELL,19720602,04/30/2019,06:41,Cushing,A,2,N,Y,T ROOS,MA41-20877,01/11/2019,5,-5,0,15,15,55,45,5,5,5,25,25,45,50
489	PSMT_export_2014-2025.csv	row 490	loaded	2019	68	68,WDCOOP,10211,CARSTENS,LARRY,19860625,04/30/2019,06:50,Cushing,B,15,N,Y,J CLARK,MA41-20877,01/11/2019,5,10,-5,10,10,15,15,10,5,0,10,15,15,10
490	PSMT_export_2014-2025.csv	row 491	loaded	2019	69	69,WDCOOP,10085,DOSE,BRUCE,19700925,04/30/2019,06:56,Cushing,A,14,Y,Y,T ROOS,MA41-20877,01/11/2019,5,0,-5,15,20,30,20,0,25,10,15,30,50,65
491	PSMT_export_2014-2025.csv	row 492	loaded	2019	70	70,WDCOOP,10056,LENZ,JULIE,19640502,04/30/2019,07:02,Cushing,A,14,N,Y,J CLARK,MA41-20877,01/11/2019,15,0,10,30,15,50,50,10,-5,5,15,25,40,55
492	PSMT_export_2014-2025.csv	row 493	loaded	2019	71	71,WDCOOP,10035,MURPHY,DYLAN,19650624,04/30/2019,07:07,Cushing,A,4,Y,Y,J CLARK,MA41-20877,01/11/2019,0,0,10,10,30,50,60,0,10,10,5,30,45,25
493	PSMT_export_2014-2025.csv	row 494	loaded	2019	72	72,WDCOOP,10049,MURPHY,LOGAN,19600905,04/30/2019,07:10,Cushing,A,3,Y,Y,T ROOS,MA41-20877,01/11/2019,0,5,10,20,20,55,55,10,15,15,25,15,30,55
494	PSMT_export_2014-2025.csv	row 495	loaded	2019	73	73,WDCOOP,10200,NEPPL,DOUG,19810517,04/30/2019,07:16,Cushing,A,2,N,Y,J CLARK,MA41-20877,01/11/2019,5,5,0,20,15,35,30,10,10,0,15,15,20,20
495	PSMT_export_2014-2025.csv	row 496	loaded	2019	74	74,WDCOOP,10057,OHLENDORF,AMY,19630206,04/30/2019,07:25,Cushing,A,3,Y,Y,T ROOS,MA41-20877,01/11/2019,0,15,0,5,15,30,30,-5,5,5,30,25,60,45
496	PSMT_export_2014-2025.csv	row 497	loaded	2019	75	75,WDCOOP,10170,PITHAN,TONY,19861111,04/30/2019,07:32,Cushing,A,15,Y,Y,J CLARK,MA41-20877,01/11/2019,10,0,-5,15,10,45,30,-10,0,-5,15,25,30,15
497	PSMT_export_2014-2025.csv	row 498	loaded	2019	76	76,WDCOOP,10173,REIMERS,CODY,19890122,04/30/2019,07:38,Cushing,A,0,Y,Y,T ROOS,MA41-20877,01/11/2019,25,5,5,20,15,0,15,15,10,5,20,15,30,20
498	PSMT_export_2014-2025.csv	row 499	loaded	2019	77	77,WDCOOP,10065,TEUT,RANDY,19650606,04/30/2019,07:41,Cushing,A,4,Y,Y,J CLARK,MA41-20877,01/11/2019,-5,5,0,15,20,45,55,5,10,15,40,35,35,55
499	PSMT_export_2014-2025.csv	row 500	loaded	2019	78	78,WDCOOP,10104,WENGER,MARK,19541114,04/30/2019,07:46,Cushing,A,15,N,Y,M DAHL,MA41-20877,01/11/2019,5,0,20,40,20,50,60,5,0,10,15,25,35,35
500	PSMT_export_2014-2025.csv	row 501	loaded	2019	79	79,WDCOOP,10172,WIEDERIN,JUAN,19720807,04/30/2019,07:56,Cushing,A,14,N,Y,J CLARK,MA41-20877,01/11/2019,15,0,0,10,20,5,15,-5,5,0,20,10,20,35
501	PSMT_export_2014-2025.csv	row 502	loaded	2019	80	80,WDCOOP,10206,WULF,LARRY,19781016,04/30/2019,08:01,Cushing,A,2,N,Y,M DAHL,MA41-20877,01/11/2019,10,5,10,15,20,20,20,10,0,0,15,10,20,20
502	PSMT_export_2014-2025.csv	row 503	loaded	2019	81	81,WDCOOP,10221,BRODERSEN,RUSSELL,19670325,10/07/2019,06:44,Ricketts,B,1,Y,Y,J CLARK,MA41-20877,01/11/2019,10,-5,20,20,15,30,45,5,5,10,20,35,20,60
503	PSMT_export_2014-2025.csv	row 504	loaded	2019	82	82,WDCOOP,10222,BUELT,STACY,19610808,10/07/2019,06:49,Ricketts,B,3,Y,Y,T ROOS,MA41-20877,01/11/2019,5,15,15,30,15,30,35,10,5,20,35,30,40,25
504	PSMT_export_2014-2025.csv	row 505	loaded	2019	83	83,WDCOOP,10223,CARSTENS,ANGELA,19600111,10/07/2019,06:56,Ricketts,B,4,Y,Y,J CLARK,MA41-20877,01/11/2019,5,0,10,35,25,40,50,0,5,25,35,15,55,35
505	PSMT_export_2014-2025.csv	row 506	loaded	2019	84	84,WDCOOP,10226,DETHLEFSEN,RUSSELL,19590606,10/07/2019,06:58,Ricketts,B,1,N,Y,M DAHL,MA41-20877,01/11/2019,10,10,5,15,20,50,35,0,15,5,25,20,65,50
506	PSMT_export_2014-2025.csv	row 507	loaded	2019	85	85,WDCOOP,10228,ELSE,RANDY,19610116,10/07/2019,07:08,Ricketts,B,4,Y,Y,M DAHL,MA41-20877,01/11/2019,0,0,10,15,25,35,45,15,5,15,20,35,30,35
507	PSMT_export_2014-2025.csv	row 508	loaded	2019	86	86,WDCOOP,10229,GOETTSCH,ROSA,19700322,10/07/2019,07:12,Ricketts,B,15,Y,Y,J CLARK,MA41-20877,01/11/2019,10,15,5,20,20,30,30,10,10,5,20,35,30,25
508	PSMT_export_2014-2025.csv	row 509	loaded	2019	87	87,WDCOOP,10234,HAMANN,DUSTIN,19921030,10/07/2019,07:16,Ricketts,B,16,Y,Y,J CLARK,MA41-20877,01/11/2019,15,10,-5,15,10,20,25,10,0,10,25,30,20,25
509	PSMT_export_2014-2025.csv	row 510	loaded	2019	88	88,WDCOOP,10239,JEPSEN,DOUG,19660117,10/07/2019,07:22,Ricketts,B,2,Y,Y,J CLARK,MA41-20877,01/11/2019,15,0,5,10,30,50,45,10,-5,10,10,20,15,0
510	PSMT_export_2014-2025.csv	row 511	loaded	2019	89	89,WDCOOP,10245,LUDWIG,DARRELL,19620313,10/07/2019,07:28,Ricketts,B,2,Y,Y,M DAHL,MA41-20877,01/11/2019,5,5,5,25,35,55,55,10,0,20,30,15,65,50
511	PSMT_export_2014-2025.csv	row 512	loaded	2019	90	90,WDCOOP,10250,MORALES,HECTOR,19830202,10/07/2019,07:34,Ricketts,B,1,Y,Y,M DAHL,MA41-20877,01/11/2019,20,10,5,10,15,30,25,10,5,5,15,30,15,10
512	PSMT_export_2014-2025.csv	row 513	loaded	2019	91	91,WDCOOP,10251,MORDHORST,GLENN,19640308,10/07/2019,07:43,Ricketts,B,15,Y,Y,J CLARK,MA41-20877,01/11/2019,-5,5,10,25,50,45,45,-5,15,0,20,20,25,10
513	PSMT_export_2014-2025.csv	row 514	loaded	2019	92	92,WDCOOP,10255,THIESSEN,MELISSA,19790909,10/07/2019,07:46,Ricketts,B,15,Y,Y,J CLARK,MA41-20877,01/11/2019,5,15,10,35,15,40,45,10,0,5,5,20,35,55
514	PSMT_export_2014-2025.csv	row 515	loaded	2019	93	93,WDCOOP,10257,OTTO,LAVERN,19570716,10/07/2019,07:53,Ricketts,B,3,Y,Y,M DAHL,MA41-20877,01/11/2019,20,5,15,20,25,45,40,15,15,10,10,25,45,35
515	PSMT_export_2014-2025.csv	row 516	loaded	2019	94	94,WDCOOP,10268,SIEVERS,JEFFREY,19630511,10/07/2019,07:59,Ricketts,B,15,Y,Y,M DAHL,MA41-20877,01/11/2019,10,10,15,20,40,35,40,25,10,0,15,30,45,75
516	PSMT_export_2014-2025.csv	row 517	loaded	2019	95	95,WDCOOP,10274,UNTIEDT,RONALD,19620610,10/07/2019,08:08,Ricketts,B,4,Y,Y,J CLARK,MA41-20877,01/11/2019,25,-10,10,25,25,40,35,10,0,-5,20,35,65,45
517	PSMT_export_2014-2025.csv	row 518	loaded	2019	96	96,WDCOOP,10276,WESSEL,GLENN,19680916,10/07/2019,08:13,Ricketts,B,2,N,Y,J CLARK,MA41-20877,01/11/2019,20,20,0,10,25,50,40,0,0,0,30,20,45,45
518	PSMT_export_2014-2025.csv	row 519	loaded	2019	97	97,WDCOOP,10219,ANDERSEN,CARLOS,19750320,10/09/2019,06:41,Kiron,B,15,Y,Y,J CLARK,MA41-20877,01/11/2019,20,-5,-10,20,25,40,30,10,20,10,5,20,25,50
519	PSMT_export_2014-2025.csv	row 520	loaded	2019	98	98,WDCOOP,10224,CLAUSSEN,HANNAH,19880113,10/09/2019,06:46,Kiron,B,0,Y,Y,J CLARK,MA41-20877,01/11/2019,15,25,-10,20,5,20,25,15,15,5,5,15,35,25
520	PSMT_export_2014-2025.csv	row 521	loaded	2019	99	99,WDCOOP,10227,EKSTROM,BRITTANY,19790301,10/09/2019,06:52,Kiron,B,2,Y,Y,M DAHL,MA41-20877,01/11/2019,20,5,0,20,20,25,10,10,10,-10,15,20,30,25
521	PSMT_export_2014-2025.csv	row 522	loaded	2019	100	100,WDCOOP,10230,GOTTO,HECTOR,19740813,10/09/2019,07:00,Kiron,B,2,Y,Y,T ROOS,MA41-20877,01/11/2019,0,-5,-5,20,25,25,20,-5,-10,0,10,20,45,35
522	PSMT_export_2014-2025.csv	row 523	loaded	2019	101	101,WDCOOP,10233,GRELL,CHAD,19610827,10/09/2019,07:06,Kiron,B,1,Y,Y,M DAHL,MA41-20877,01/11/2019,20,-10,10,30,15,25,40,20,15,15,30,20,50,55
523	PSMT_export_2014-2025.csv	row 524	loaded	2019	102	102,WDCOOP,10236,HARLOW,LAVERN,19590702,10/09/2019,07:14,Kiron,B,2,N,Y,J CLARK,MA41-20877,01/11/2019,20,5,0,25,25,50,75,0,-5,15,20,35,65,40
524	PSMT_export_2014-2025.csv	row 525	loaded	2019	103	103,WDCOOP,10238,JEPSEN,AMY,19661120,10/09/2019,07:16,Kiron,B,1,N,Y,J CLARK,MA41-20877,01/11/2019,-5,0,10,20,10,35,35,0,10,5,0,25,50,35
525	PSMT_export_2014-2025.csv	row 526	loaded	2019	104	104,WDCOOP,10247,MAHNKE,SHANE,19860719,10/09/2019,07:23,Kiron,B,3,N,Y,J CLARK,MA41-20877,01/11/2019,5,0,0,5,10,35,50,5,5,-10,5,20,25,30
526	PSMT_export_2014-2025.csv	row 527	loaded	2019	105	105,WDCOOP,10249,MEGGERS,DEREK,19740806,10/09/2019,07:29,Kiron,B,2,Y,Y,M DAHL,MA41-20877,01/11/2019,10,-10,5,20,15,35,45,0,10,5,10,25,25,50
527	PSMT_export_2014-2025.csv	row 528	loaded	2019	106	106,WDCOOP,10253,MORDHORST,JUAN,19580114,10/09/2019,07:36,Kiron,B,15,N,Y,M DAHL,MA41-20877,01/11/2019,5,5,5,35,35,50,50,5,5,10,30,35,35,50
528	PSMT_export_2014-2025.csv	row 529	loaded	2019	107	107,WDCOOP,10254,NAEVE,COLTON,19900630,10/09/2019,07:40,Kiron,B,1,N,Y,J CLARK,MA41-20877,01/11/2019,5,5,-10,10,5,30,35,10,5,10,20,15,20,0
529	PSMT_export_2014-2025.csv	row 530	loaded	2019	108	108,WDCOOP,10256,OHLENDORF,KEVIN,19610401,10/09/2019,07:48,Kiron,B,14,Y,Y,M DAHL,MA41-20877,01/11/2019,0,0,20,20,20,15,35,20,0,10,25,30,35,35
530	PSMT_export_2014-2025.csv	row 531	loaded	2019	109	109,WDCOOP,10259,PETERSEN,DALE,19581123,10/09/2019,07:56,Kiron,B,1,Y,Y,J CLARK,MA41-20877,01/11/2019,10,0,25,40,40,35,50,10,0,25,50,35,45,60
531	PSMT_export_2014-2025.csv	row 532	loaded	2019	110	110,WDCOOP,10260,PETERSEN,DALE,19870618,10/09/2019,08:00,Kiron,B,4,Y,Y,M DAHL,MA41-20877,01/11/2019,5,10,-5,15,15,10,25,0,5,0,10,15,10,10
532	PSMT_export_2014-2025.csv	row 533	loaded	2019	111	111,WDCOOP,10261,REIMERS,LAVERN,19650612,10/09/2019,08:07,Kiron,B,2,N,Y,T ROOS,MA41-20877,01/11/2019,5,20,5,25,35,55,50,10,15,15,10,35,20,35
533	PSMT_export_2014-2025.csv	row 534	loaded	2019	112	112,WDCOOP,10263,RIESBERG,BRENT,19780808,10/09/2019,08:10,Kiron,B,15,N,Y,M DAHL,MA41-20877,01/11/2019,-5,20,15,20,20,30,25,0,5,5,25,25,30,35
534	PSMT_export_2014-2025.csv	row 535	loaded	2019	113	113,WDCOOP,10269,STRUCK,GARY,19650104,10/09/2019,08:18,Kiron,B,15,Y,Y,M DAHL,MA41-20877,01/11/2019,-10,10,5,25,5,20,40,10,10,10,35,40,0,10
535	PSMT_export_2014-2025.csv	row 536	loaded	2019	114	114,WDCOOP,10271,UHL,RONALD,19580713,10/09/2019,08:26,Kiron,B,1,Y,Y,J CLARK,MA41-20877,01/11/2019,-10,5,20,20,40,45,30,-5,5,-5,30,15,40,15
536	PSMT_export_2014-2025.csv	row 537	loaded	2019	115	115,WDCOOP,10273,UMLAND,NEIL,19771121,10/09/2019,08:31,Kiron,B,14,Y,Y,T ROOS,MA41-20877,01/11/2019,5,0,0,20,25,35,55,10,5,5,15,25,20,25
537	PSMT_export_2014-2025.csv	row 538	loaded	2019	116	116,WDCOOP,10275,VOLLMAR,DEBRA,19790528,10/09/2019,08:36,Kiron,B,1,Y,Y,M DAHL,MA41-20877,01/11/2019,10,-5,0,15,20,10,5,5,15,0,25,5,25,10
538	PSMT_export_2014-2025.csv	row 539	loaded	2020	1	1,WDCOOP,10199,BOYSEN,TYLER,19930321,04/09/2020,06:40,Holstein,A,1,Y,Y,T ROOS,OTO-5531,01/12/2020,20,5,0,15,20,30,15,0,10,10,20,25,5,0
539	PSMT_export_2014-2025.csv	row 540	loaded	2020	2	2,WDCOOP,10096,CARSTENS,RANDY,19840923,04/09/2020,06:50,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/12/2020,5,5,0,15,10,20,20,5,-10,0,15,35,5,20
540	PSMT_export_2014-2025.csv	row 541	loaded	2020	3	3,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/09/2020,06:54,Holstein,A,3,Y,Y,T ROOS,OTO-5531,01/12/2020,10,-5,-5,35,20,35,25,15,0,10,20,20,10,25
541	PSMT_export_2014-2025.csv	row 542	loaded	2020	4	4,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/09/2020,07:01,Holstein,A,15,N,Y,M DAHL,OTO-5531,01/12/2020,10,0,0,20,30,35,45,0,20,10,20,20,40,40
542	PSMT_export_2014-2025.csv	row 543	loaded	2020	5	5,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/09/2020,07:06,Holstein,A,3,N,Y,T ROOS,OTO-5531,01/12/2020,5,0,5,20,15,25,40,0,5,10,20,30,40,40
543	PSMT_export_2014-2025.csv	row 544	loaded	2020	6	6,WDCOOP,10078,EISCHEID,VERNON,19751026,04/09/2020,07:12,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,15,15,5,35,15,35,15,15,5,20,10,25,20,25
544	PSMT_export_2014-2025.csv	row 545	loaded	2020	7	7,WDCOOP,10286,EVERS,CLINT,19800109,04/09/2020,07:16,Holstein,B,15,Y,Y,M DAHL,OTO-5531,01/12/2020,15,10,-10,15,25,15,15,5,5,10,30,25,30,25
545	PSMT_export_2014-2025.csv	row 546	loaded	2020	8	8,WDCOOP,10285,GRELL,STEVEN,19880306,04/09/2020,07:23,Holstein,B,1,N,Y,M DAHL,OTO-5531,01/12/2020,15,10,-5,15,5,-10,0,0,15,0,0,20,20,25
546	PSMT_export_2014-2025.csv	row 547	loaded	2020	9	9,WDCOOP,10032,HERNANDEZ,MIGUEL,19560712,04/09/2020,07:32,Holstein,A,15,N,Y,J CLARK,OTO-5531,01/12/2020,15,5,10,20,35,45,55,0,5,5,5,20,35,45
547	PSMT_export_2014-2025.csv	row 548	loaded	2020	10	10,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/09/2020,07:35,Holstein,A,3,Y,Y,J CLARK,OTO-5531,01/12/2020,15,5,5,15,30,25,30,5,5,5,20,35,30,20
548	PSMT_export_2014-2025.csv	row 549	loaded	2020	11	11,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/09/2020,07:43,Holstein,A,1,N,Y,J CLARK,OTO-5531,01/12/2020,25,5,5,15,40,25,15,5,10,0,15,25,50,25
549	PSMT_export_2014-2025.csv	row 550	loaded	2020	12	12,WDCOOP,10045,MAHNKE,COREY,19670907,04/09/2020,07:50,Holstein,A,15,Y,Y,T ROOS,OTO-5531,01/12/2020,5,15,5,10,30,45,25,0,5,0,15,25,30,10
550	PSMT_export_2014-2025.csv	row 551	loaded	2020	13	13,WDCOOP,10289,PICKETT,TODD,19791206,04/09/2020,07:55,Holstein,B,16,N,Y,M DAHL,OTO-5531,01/12/2020,0,10,5,25,15,15,10,0,5,5,20,15,25,25
551	PSMT_export_2014-2025.csv	row 552	loaded	2020	14	14,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/09/2020,08:02,Holstein,A,1,Y,Y,J CLARK,OTO-5531,01/12/2020,-5,0,0,25,15,20,25,10,-10,5,25,20,30,45
552	PSMT_export_2014-2025.csv	row 553	loaded	2020	15	15,WDCOOP,10196,REIMERS,JULIE,19870802,04/09/2020,08:04,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,0,5,0,15,20,40,35,-5,10,0,10,15,20,25
553	PSMT_export_2014-2025.csv	row 554	loaded	2020	16	16,WDCOOP,10054,REYES,NEIL,19731124,04/09/2020,08:12,Holstein,A,2,N,Y,J CLARK,OTO-5531,01/12/2020,15,5,-5,10,25,40,35,5,5,0,10,20,40,25
554	PSMT_export_2014-2025.csv	row 555	loaded	2020	17	17,WDCOOP,10052,ROHWER,JUAN,19590408,04/09/2020,08:18,Holstein,A,3,N,Y,J CLARK,OTO-5531,01/12/2020,20,-5,20,35,30,40,40,10,5,0,20,10,45,40
555	PSMT_export_2014-2025.csv	row 556	loaded	2020	18	18,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/09/2020,08:23,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,10,15,0,25,15,30,40,15,15,10,40,50,50,45
556	PSMT_export_2014-2025.csv	row 557	loaded	2020	19	19,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/09/2020,08:28,Holstein,A,15,N,Y,J CLARK,OTO-5531,01/12/2020,5,5,15,30,15,40,40,0,15,20,25,30,30,25
557	PSMT_export_2014-2025.csv	row 558	loaded	2020	20	20,WDCOOP,10163,THIESSEN,ROGER,19690518,04/09/2020,08:34,Holstein,A,0,Y,Y,J CLARK,OTO-5531,01/12/2020,30,0,15,15,15,30,40,15,5,0,25,20,55,50
558	PSMT_export_2014-2025.csv	row 559	loaded	2020	21	21,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/09/2020,08:44,Holstein,A,14,Y,Y,J CLARK,OTO-5531,01/12/2020,10,20,15,25,15,35,20,5,10,20,20,35,15,15
559	PSMT_export_2014-2025.csv	row 560	loaded	2020	22	22,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/16/2020,06:40,Schleswig,A,4,N,Y,T ROOS,OTO-5531,01/12/2020,5,5,5,5,35,25,25,5,5,15,35,35,30,40
560	PSMT_export_2014-2025.csv	row 561	loaded	2020	23	23,WDCOOP,10179,CASTILLO,LUIS,19810516,04/16/2020,06:50,Schleswig,A,4,Y,Y,J CLARK,OTO-5531,01/12/2020,10,20,0,10,5,20,15,10,10,10,20,20,40,35
561	PSMT_export_2014-2025.csv	row 562	loaded	2020	24	24,WDCOOP,10148,CONOVER,HEATHER,19840427,04/16/2020,06:56,Schleswig,A,0,Y,Y,M DAHL,OTO-5531,01/12/2020,-10,0,5,15,0,30,5,10,-10,10,0,15,35,35
562	PSMT_export_2014-2025.csv	row 563	loaded	2020	25	25,WDCOOP,10027,DOYLE,MEGAN,19590911,04/16/2020,07:00,Schleswig,A,1,Y,Y,T ROOS,OTO-5531,01/12/2020,5,10,15,30,15,20,20,-5,-5,-5,20,25,55,20
563	PSMT_export_2014-2025.csv	row 564	loaded	2020	26	26,WDCOOP,10140,EHLERS,JORGE,19611206,04/16/2020,07:05,Schleswig,A,4,Y,Y,M DAHL,OTO-5531,01/12/2020,10,10,0,30,10,30,20,-10,5,5,30,25,50,40
564	PSMT_export_2014-2025.csv	row 565	loaded	2020	27	27,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/16/2020,07:11,Schleswig,A,15,N,Y,J CLARK,OTO-5531,01/12/2020,5,0,-5,20,15,25,30,10,0,10,10,35,55,40
565	PSMT_export_2014-2025.csv	row 566	loaded	2020	28	28,WDCOOP,10014,GOSCH,VERNON,19591201,04/16/2020,07:20,Schleswig,A,1,Y,Y,J CLARK,OTO-5531,01/12/2020,-10,0,10,25,35,70,65,-5,5,40,70,85,50,999
566	PSMT_export_2014-2025.csv	row 567	loaded	2020	29	29,WDCOOP,10093,GOTTO,TONY,19830805,04/16/2020,07:22,Schleswig,A,1,Y,Y,T ROOS,OTO-5531,01/12/2020,-5,-5,-5,15,25,15,0,10,5,5,15,5,15,10
567	PSMT_export_2014-2025.csv	row 568	loaded	2020	30	30,WDCOOP,10113,HANSEN,NATHAN,19870726,04/16/2020,07:29,Schleswig,A,1,N,Y,J CLARK,OTO-5531,01/12/2020,20,-5,0,15,15,25,30,5,5,5,10,5,10,15
568	PSMT_export_2014-2025.csv	row 569	loaded	2020	31	31,WDCOOP,10215,HEIMAN,BRENT,19890327,04/16/2020,07:36,Schleswig,B,15,N,Y,T ROOS,OTO-5531,01/12/2020,0,10,5,5,10,25,20,10,5,5,15,20,20,15
569	PSMT_export_2014-2025.csv	row 570	loaded	2020	32	32,WDCOOP,10141,IRLBECK,RONALD,19750723,04/16/2020,07:41,Schleswig,A,1,N,Y,J CLARK,OTO-5531,01/12/2020,0,5,5,15,10,15,45,5,10,5,30,25,15,0
570	PSMT_export_2014-2025.csv	row 571	loaded	2020	33	33,WDCOOP,10084,KRUSE,SCOTT,19691020,04/16/2020,07:49,Schleswig,A,0,Y,Y,M DAHL,OTO-5531,01/12/2020,5,0,30,35,25,50,40,20,-10,5,40,40,35,30
571	PSMT_export_2014-2025.csv	row 572	loaded	2020	34	34,WDCOOP,10138,LAHR,DENISE,19770723,04/16/2020,07:56,Schleswig,A,4,N,Y,T ROOS,OTO-5531,01/12/2020,15,10,5,15,20,25,30,0,-5,0,20,15,60,40
572	PSMT_export_2014-2025.csv	row 573	loaded	2020	35	35,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/16/2020,08:02,Schleswig,A,14,N,Y,J CLARK,OTO-5531,01/12/2020,10,0,5,15,25,25,35,20,0,-5,15,15,35,45
573	PSMT_export_2014-2025.csv	row 574	loaded	2020	36	36,WDCOOP,10089,MORALES,KEVIN,19711021,04/16/2020,08:06,Schleswig,A,4,Y,Y,T ROOS,OTO-5531,01/12/2020,0,-10,-10,15,15,45,30,5,25,5,30,20,40,40
574	PSMT_export_2014-2025.csv	row 575	loaded	2020	37	37,WDCOOP,10178,MORALES,LEON,19600111,04/16/2020,08:11,Schleswig,A,2,Y,Y,T ROOS,OTO-5531,01/12/2020,-5,15,5,20,35,10,25,5,0,5,25,20,25,5
575	PSMT_export_2014-2025.csv	row 576	loaded	2020	38	38,WDCOOP,10188,NAEVE,HANNAH,19740602,04/16/2020,08:17,Schleswig,A,15,Y,Y,M DAHL,OTO-5531,01/12/2020,5,10,10,10,10,10,5,0,10,0,30,15,50,50
576	PSMT_export_2014-2025.csv	row 577	loaded	2020	39	39,WDCOOP,10187,PUDENZ,DEBRA,19860421,04/16/2020,08:25,Schleswig,A,15,Y,Y,T ROOS,OTO-5531,01/12/2020,0,-5,-5,20,10,35,10,20,5,0,10,20,30,35
577	PSMT_export_2014-2025.csv	row 578	loaded	2020	40	40,WDCOOP,10046,RICKERS,LARRY,19590323,04/16/2020,08:28,Schleswig,A,0,Y,Y,M DAHL,OTO-5531,01/12/2020,5,15,10,40,20,30,50,0,5,5,30,40,50,50
578	PSMT_export_2014-2025.csv	row 579	loaded	2020	41	41,WDCOOP,10155,SCHAU,JASON,19860617,04/16/2020,08:34,Schleswig,A,1,N,Y,J CLARK,OTO-5531,01/12/2020,5,15,0,20,10,35,15,-5,10,0,0,10,0,15
579	PSMT_export_2014-2025.csv	row 580	loaded	2020	42	42,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/16/2020,08:42,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,10,0,10,30,15,35,50,10,5,5,25,30,45,55
580	PSMT_export_2014-2025.csv	row 581	loaded	2020	43	43,WDCOOP,10194,THIESSEN,AUSTIN,19800127,04/16/2020,08:49,Schleswig,A,3,Y,Y,J CLARK,OTO-5531,01/12/2020,25,15,0,15,15,15,25,15,10,0,15,20,10,5
581	PSMT_export_2014-2025.csv	row 582	loaded	2020	44	44,WDCOOP,10176,UMLAND,GARRETT,19910707,04/16/2020,08:52,Schleswig,A,3,Y,Y,J CLARK,OTO-5531,01/12/2020,15,10,5,30,20,5,20,5,20,15,20,10,5,0
582	PSMT_export_2014-2025.csv	row 583	loaded	2020	45	45,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/16/2020,09:02,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,15,5,5,15,40,35,40,0,-5,20,20,20,25,10
583	PSMT_export_2014-2025.csv	row 584	loaded	2020	46	46,WDCOOP,10064,BUELT,PAMELA,19761107,04/24/2020,06:43,Galva,A,14,Y,Y,M DAHL,OTO-5531,01/12/2020,10,15,0,30,20,45,45,15,5,5,15,30,15,30
584	PSMT_export_2014-2025.csv	row 585	loaded	2020	47	47,WDCOOP,10283,DOSE,KENNETH,19811208,04/24/2020,06:49,Galva,B,16,Y,Y,T ROOS,OTO-5531,01/12/2020,0,5,0,10,10,25,25,0,10,-5,10,10,25,25
585	PSMT_export_2014-2025.csv	row 586	loaded	2020	48	48,WDCOOP,10061,EHLERS,MERLIN,19660814,04/24/2020,06:55,Galva,A,0,N,Y,M DAHL,OTO-5531,01/12/2020,20,0,0,35,20,30,55,10,5,15,30,25,40,45
586	PSMT_export_2014-2025.csv	row 587	loaded	2020	49	49,WDCOOP,10122,FRAHM,SHANE,19790211,04/24/2020,07:02,Galva,A,3,Y,Y,T ROOS,OTO-5531,01/12/2020,-5,10,10,15,15,35,35,0,0,5,15,30,15,-10
587	PSMT_export_2014-2025.csv	row 588	loaded	2020	50	50,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/24/2020,07:04,Galva,A,4,Y,Y,J CLARK,OTO-5531,01/12/2020,5,5,10,25,20,45,15,5,-5,-5,15,15,60,75
588	PSMT_export_2014-2025.csv	row 589	loaded	2020	51	51,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/24/2020,07:14,Galva,A,1,Y,Y,M DAHL,OTO-5531,01/12/2020,-5,10,0,0,15,15,20,15,5,0,10,5,10,25
589	PSMT_export_2014-2025.csv	row 590	loaded	2020	52	52,WDCOOP,10152,IRLBECK,SHANE,19880917,04/24/2020,07:19,Galva,A,3,Y,Y,M DAHL,OTO-5531,01/12/2020,10,20,5,15,35,30,30,-10,5,0,30,5,25,10
590	PSMT_export_2014-2025.csv	row 591	loaded	2020	53	53,WDCOOP,10288,JOCHIMSEN,TODD,19780723,04/24/2020,07:22,Galva,B,15,N,Y,M DAHL,OTO-5531,01/12/2020,10,10,5,20,20,25,20,10,10,0,10,15,10,15
591	PSMT_export_2014-2025.csv	row 592	loaded	2020	54	54,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/24/2020,07:32,Galva,A,15,Y,Y,T ROOS,OTO-5531,01/12/2020,0,15,-5,15,5,20,15,25,5,5,10,20,20,25
592	PSMT_export_2014-2025.csv	row 593	loaded	2020	55	55,WDCOOP,10171,MEGGERS,KYLE,19580711,04/24/2020,07:34,Galva,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,5,10,0,15,30,30,50,10,-10,15,20,35,65,40
593	PSMT_export_2014-2025.csv	row 594	loaded	2020	56	56,WDCOOP,10175,OTTING,KEVIN,19790204,04/24/2020,07:44,Galva,A,3,Y,Y,T ROOS,OTO-5531,01/12/2020,-5,0,0,25,5,20,25,10,0,0,20,25,20,20
594	PSMT_export_2014-2025.csv	row 595	loaded	2020	57	57,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/24/2020,07:49,Galva,A,3,Y,Y,J CLARK,OTO-5531,01/12/2020,15,0,15,25,30,50,45,0,15,20,15,20,70,60
595	PSMT_export_2014-2025.csv	row 596	loaded	2020	58	58,WDCOOP,10075,SIEVERS,ALAN,19670904,04/24/2020,07:52,Galva,A,0,N,Y,J CLARK,OTO-5531,01/12/2020,5,0,10,15,30,45,20,20,10,15,20,30,45,30
596	PSMT_export_2014-2025.csv	row 597	loaded	2020	59	59,WDCOOP,10029,TEUT,TODD,19590422,04/24/2020,08:01,Galva,A,1,Y,Y,J CLARK,OTO-5531,01/12/2020,0,0,10,25,35,70,65,30,10,5,35,15,65,60
597	PSMT_export_2014-2025.csv	row 598	loaded	2020	60	60,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/24/2020,08:07,Galva,A,4,Y,Y,M DAHL,OTO-5531,01/12/2020,0,0,10,10,25,40,40,15,15,10,30,15,35,20
598	PSMT_export_2014-2025.csv	row 599	loaded	2020	61	61,WDCOOP,10019,UMLAND,RYAN,19650403,04/24/2020,08:10,Galva,A,3,Y,Y,M DAHL,OTO-5531,01/12/2020,10,5,5,20,20,25,25,15,15,10,35,35,40,50
599	PSMT_export_2014-2025.csv	row 600	loaded	2020	62	62,WDCOOP,10162,VEGA,JUAN,19851212,04/24/2020,08:19,Galva,A,14,Y,Y,M DAHL,OTO-5531,01/12/2020,10,5,10,5,20,25,30,10,10,10,10,25,0,15
600	PSMT_export_2014-2025.csv	row 601	loaded	2020	63	63,WDCOOP,10191,VOLLMAR,JASON,19880314,04/24/2020,08:23,Galva,A,15,Y,Y,T ROOS,OTO-5531,01/12/2020,0,10,0,5,15,20,5,5,-5,-5,15,10,25,25
601	PSMT_export_2014-2025.csv	row 602	loaded	2020	64	64,WDCOOP,10130,WESSEL,KENNETH,19691013,04/24/2020,08:31,Galva,A,1,N,Y,M DAHL,OTO-5531,01/12/2020,-5,-5,15,30,10,40,40,10,5,5,15,30,50,40
602	PSMT_export_2014-2025.csv	row 603	loaded	2020	65	65,WDCOOP,10166,BUBKE,RUSSELL,19720602,05/04/2020,06:44,Cushing,A,1,N,Y,J CLARK,OTO-5531,01/12/2020,5,-5,0,15,20,60,50,5,5,5,30,35,50,55
603	PSMT_export_2014-2025.csv	row 604	loaded	2020	66	66,WDCOOP,10211,CARSTENS,LARRY,19860625,05/04/2020,06:49,Cushing,A,14,Y,Y,J CLARK,OTO-5531,01/12/2020,5,10,-5,10,15,15,15,15,5,0,10,15,15,10
604	PSMT_export_2014-2025.csv	row 605	loaded	2020	67	67,WDCOOP,10085,DOSE,BRUCE,19700925,05/04/2020,06:52,Cushing,A,3,N,Y,J CLARK,OTO-5531,01/12/2020,10,0,-5,15,20,25,20,-5,25,10,20,30,55,70
605	PSMT_export_2014-2025.csv	row 606	loaded	2020	68	68,WDCOOP,10056,LENZ,JULIE,19640502,05/04/2020,07:02,Cushing,A,0,Y,Y,J CLARK,OTO-5531,01/12/2020,15,-5,10,35,15,50,50,10,-10,5,15,25,45,60
606	PSMT_export_2014-2025.csv	row 607	loaded	2020	69	69,WDCOOP,10035,MURPHY,DYLAN,19650624,05/04/2020,07:06,Cushing,A,15,Y,Y,T ROOS,OTO-5531,01/12/2020,0,0,5,10,30,50,65,5,5,10,5,30,50,30
607	PSMT_export_2014-2025.csv	row 608	loaded	2020	70	70,WDCOOP,10049,MURPHY,LOGAN,19600905,05/04/2020,07:12,Cushing,A,2,Y,Y,M DAHL,OTO-5531,01/12/2020,0,5,15,25,25,60,55,15,20,15,30,15,30,60
608	PSMT_export_2014-2025.csv	row 609	loaded	2020	71	71,WDCOOP,10200,NEPPL,DOUG,19810517,05/04/2020,07:18,Cushing,A,14,Y,Y,M DAHL,OTO-5531,01/12/2020,5,0,0,20,5,40,30,10,10,0,15,20,20,25
609	PSMT_export_2014-2025.csv	row 610	loaded	2020	72	72,WDCOOP,10057,OHLENDORF,AMY,19630206,05/04/2020,07:25,Cushing,A,4,Y,Y,M DAHL,OTO-5531,01/12/2020,0,15,0,10,25,35,25,-5,5,5,30,30,60,50
610	PSMT_export_2014-2025.csv	row 611	loaded	2020	73	73,WDCOOP,10287,PETZOLD,BLAKE,19760211,05/04/2020,07:29,Cushing,B,14,N,Y,J CLARK,OTO-5531,01/12/2020,0,5,5,20,25,35,30,10,0,10,20,20,30,30
611	PSMT_export_2014-2025.csv	row 612	loaded	2020	74	74,WDCOOP,10170,PITHAN,TONY,19861111,05/04/2020,07:35,Cushing,A,0,Y,Y,J CLARK,OTO-5531,01/12/2020,5,5,-5,15,10,50,30,-10,5,-5,20,25,30,20
612	PSMT_export_2014-2025.csv	row 613	loaded	2020	75	75,WDCOOP,10173,REIMERS,CODY,19890122,05/04/2020,07:43,Cushing,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,25,5,5,15,15,0,10,10,10,10,20,15,30,25
613	PSMT_export_2014-2025.csv	row 614	loaded	2020	76	76,WDCOOP,10065,TEUT,RANDY,19650606,05/04/2020,07:50,Cushing,A,1,N,Y,T ROOS,OTO-5531,01/12/2020,-5,5,0,15,20,45,55,5,10,15,40,35,35,55
614	PSMT_export_2014-2025.csv	row 615	loaded	2020	77	77,WDCOOP,10104,WENGER,MARK,19541114,05/04/2020,07:53,Cushing,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,5,5,20,40,15,50,55,10,0,10,15,25,35,40
615	PSMT_export_2014-2025.csv	row 616	loaded	2020	78	78,WDCOOP,10172,WIEDERIN,JUAN,19720807,05/04/2020,07:58,Cushing,A,3,Y,Y,M DAHL,OTO-5531,01/12/2020,15,0,0,10,20,10,10,-5,10,0,20,15,20,40
616	PSMT_export_2014-2025.csv	row 617	loaded	2020	79	79,WDCOOP,10280,WULF,BLAKE,19880711,05/04/2020,08:07,Cushing,B,14,N,Y,J CLARK,OTO-5531,01/12/2020,5,5,-5,10,5,25,25,10,0,0,10,15,30,30
617	PSMT_export_2014-2025.csv	row 618	loaded	2020	80	80,WDCOOP,10221,BRODERSEN,RUSSELL,19670325,05/12/2020,06:42,Ricketts,A,0,N,Y,J CLARK,OTO-5531,01/12/2020,10,-10,20,30,15,30,50,5,5,10,20,35,25,60
618	PSMT_export_2014-2025.csv	row 619	loaded	2020	81	81,WDCOOP,10222,BUELT,STACY,19610808,05/12/2020,06:49,Ricketts,A,0,Y,Y,M DAHL,OTO-5531,01/12/2020,5,15,15,35,20,30,30,5,5,15,35,25,45,25
619	PSMT_export_2014-2025.csv	row 620	loaded	2020	82	82,WDCOOP,10223,CARSTENS,ANGELA,19600111,05/12/2020,06:55,Ricketts,A,2,N,Y,J CLARK,OTO-5531,01/12/2020,10,-5,10,35,30,40,45,0,5,10,25,35,50,35
620	PSMT_export_2014-2025.csv	row 621	loaded	2020	83	83,WDCOOP,10226,DETHLEFSEN,RUSSELL,19590606,05/12/2020,06:59,Ricketts,A,1,N,Y,M DAHL,OTO-5531,01/12/2020,15,5,5,15,30,50,35,0,15,5,25,25,70,55
621	PSMT_export_2014-2025.csv	row 622	loaded	2020	84	84,WDCOOP,10228,ELSE,RANDY,19610116,05/12/2020,07:07,Ricketts,A,2,N,Y,T ROOS,OTO-5531,01/12/2020,-5,-5,10,15,30,30,50,10,10,15,20,30,30,35
622	PSMT_export_2014-2025.csv	row 623	loaded	2020	85	85,WDCOOP,10229,GOETTSCH,ROSA,19700322,05/12/2020,07:10,Ricketts,A,0,Y,Y,T ROOS,OTO-5531,01/12/2020,10,15,5,20,20,30,35,10,10,5,20,35,35,30
623	PSMT_export_2014-2025.csv	row 624	loaded	2020	86	86,WDCOOP,10234,HAMANN,DUSTIN,19921030,05/12/2020,07:16,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,15,15,-5,15,15,20,30,10,0,10,25,30,20,25
624	PSMT_export_2014-2025.csv	row 625	loaded	2020	87	87,WDCOOP,10245,LUDWIG,DARRELL,19620313,05/12/2020,07:26,Ricketts,A,4,N,Y,T ROOS,OTO-5531,01/12/2020,10,5,10,25,35,55,55,5,5,20,30,15,70,50
625	PSMT_export_2014-2025.csv	row 626	loaded	2020	88	88,WDCOOP,10250,MORALES,HECTOR,19830202,05/12/2020,07:28,Ricketts,A,4,Y,Y,T ROOS,OTO-5531,01/12/2020,20,10,5,5,15,35,20,10,0,5,20,30,20,5
626	PSMT_export_2014-2025.csv	row 627	loaded	2020	89	89,WDCOOP,10251,MORDHORST,GLENN,19640308,05/12/2020,07:38,Ricketts,A,4,N,Y,J CLARK,OTO-5531,01/12/2020,-5,0,10,30,50,45,50,0,10,0,20,25,30,10
627	PSMT_export_2014-2025.csv	row 628	loaded	2020	90	90,WDCOOP,10255,THIESSEN,MELISSA,19790909,05/12/2020,07:43,Ricketts,A,3,N,Y,J CLARK,OTO-5531,01/12/2020,0,15,10,35,15,35,50,10,0,5,5,15,40,55
628	PSMT_export_2014-2025.csv	row 629	loaded	2020	91	91,WDCOOP,10257,OTTO,LAVERN,19570716,05/12/2020,07:50,Ricketts,A,4,Y,Y,T ROOS,OTO-5531,01/12/2020,15,5,15,20,30,40,40,15,15,15,15,25,45,35
629	PSMT_export_2014-2025.csv	row 630	loaded	2020	92	92,WDCOOP,10266,SCHELLE,GERALD,19900316,05/12/2020,07:53,Ricketts,B,14,Y,Y,J CLARK,OTO-5531,01/12/2020,0,10,0,10,10,15,15,10,20,-5,10,5,35,10
630	PSMT_export_2014-2025.csv	row 631	loaded	2020	93	93,WDCOOP,10268,SIEVERS,JEFFREY,19630511,05/12/2020,08:00,Ricketts,A,15,N,Y,T ROOS,OTO-5531,01/12/2020,10,10,15,20,45,35,45,20,10,0,15,45,50,75
631	PSMT_export_2014-2025.csv	row 632	loaded	2020	94	94,WDCOOP,10270,THIESSEN,RUSSELL,19640326,05/12/2020,08:08,Ricketts,B,0,Y,Y,T ROOS,OTO-5531,01/12/2020,15,10,20,15,25,60,40,-10,25,5,20,25,40,30
632	PSMT_export_2014-2025.csv	row 633	loaded	2020	95	95,WDCOOP,10274,UNTIEDT,RONALD,19620610,05/12/2020,08:10,Ricketts,A,0,Y,Y,M DAHL,OTO-5531,01/12/2020,20,-10,10,25,25,40,30,10,0,-5,25,35,65,50
633	PSMT_export_2014-2025.csv	row 634	loaded	2020	96	96,WDCOOP,10276,WESSEL,GLENN,19680916,05/12/2020,08:19,Ricketts,A,4,N,Y,M DAHL,OTO-5531,01/12/2020,15,20,0,10,25,55,45,0,0,0,30,15,45,50
634	PSMT_export_2014-2025.csv	row 635	loaded	2020	97	97,WDCOOP,10219,ANDERSEN,CARLOS,19750320,05/18/2020,06:42,Kiron,A,15,Y,Y,T ROOS,OTO-5531,01/12/2020,20,-5,-5,25,25,40,30,15,20,10,5,20,20,50
635	PSMT_export_2014-2025.csv	row 636	loaded	2020	98	98,WDCOOP,10224,CLAUSSEN,HANNAH,19880113,05/18/2020,06:47,Kiron,A,0,Y,Y,T ROOS,OTO-5531,01/12/2020,10,20,-10,20,5,20,25,20,15,5,5,15,35,30
636	PSMT_export_2014-2025.csv	row 637	loaded	2020	99	99,WDCOOP,10227,EKSTROM,BRITTANY,19790301,05/18/2020,06:54,Kiron,A,1,N,Y,J CLARK,OTO-5531,01/12/2020,20,0,-5,20,20,30,10,15,10,-10,15,20,30,25
637	PSMT_export_2014-2025.csv	row 638	loaded	2020	100	100,WDCOOP,10230,GOTTO,HECTOR,19740813,05/18/2020,07:02,Kiron,A,4,Y,Y,J CLARK,OTO-5531,01/12/2020,5,-5,-5,20,20,30,25,0,-5,0,15,20,50,40
638	PSMT_export_2014-2025.csv	row 639	loaded	2020	101	101,WDCOOP,10233,GRELL,CHAD,19610827,05/18/2020,07:05,Kiron,A,3,N,Y,J CLARK,OTO-5531,01/12/2020,15,-10,10,25,15,30,45,25,20,15,35,25,50,55
639	PSMT_export_2014-2025.csv	row 640	loaded	2020	102	102,WDCOOP,10235,HARLOW,JASON,19651206,05/18/2020,07:11,Kiron,B,2,Y,Y,T ROOS,OTO-5531,01/12/2020,-5,5,25,10,25,45,30,5,10,0,20,20,40,20
640	PSMT_export_2014-2025.csv	row 641	loaded	2020	103	103,WDCOOP,10236,HARLOW,LAVERN,19590702,05/18/2020,07:18,Kiron,A,2,N,Y,J CLARK,OTO-5531,01/12/2020,15,0,0,25,25,50,75,0,-10,20,20,35,70,40
641	PSMT_export_2014-2025.csv	row 642	loaded	2020	104	104,WDCOOP,10238,JEPSEN,AMY,19661120,05/18/2020,07:22,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,-10,0,10,20,10,35,35,0,10,10,5,30,45,40
642	PSMT_export_2014-2025.csv	row 643	loaded	2020	105	105,WDCOOP,10244,LORENZEN,SHEILA,19641014,05/18/2020,07:30,Kiron,B,4,N,Y,T ROOS,OTO-5531,01/12/2020,10,-5,10,30,20,25,45,0,5,0,30,25,15,35
643	PSMT_export_2014-2025.csv	row 644	loaded	2020	106	106,WDCOOP,10247,MAHNKE,SHANE,19860719,05/18/2020,07:38,Kiron,A,2,N,Y,J CLARK,OTO-5531,01/12/2020,10,0,0,5,10,30,50,5,0,0,5,20,20,35
644	PSMT_export_2014-2025.csv	row 645	loaded	2020	107	107,WDCOOP,10249,MEGGERS,DEREK,19740806,05/18/2020,07:42,Kiron,A,0,Y,Y,T ROOS,OTO-5531,01/12/2020,10,-10,5,20,15,40,45,0,10,5,15,25,25,50
645	PSMT_export_2014-2025.csv	row 646	loaded	2020	108	108,WDCOOP,10253,MORDHORST,JUAN,19580114,05/18/2020,07:50,Kiron,A,15,N,Y,J CLARK,OTO-5531,01/12/2020,5,5,5,35,40,55,55,5,5,10,30,35,40,45
646	PSMT_export_2014-2025.csv	row 647	loaded	2020	109	109,WDCOOP,10254,NAEVE,COLTON,19900630,05/18/2020,07:52,Kiron,A,15,Y,Y,J CLARK,OTO-5531,01/12/2020,5,5,-5,15,5,35,30,10,5,10,20,15,25,-5
647	PSMT_export_2014-2025.csv	row 648	loaded	2020	110	110,WDCOOP,10256,OHLENDORF,KEVIN,19610401,05/18/2020,08:00,Kiron,A,3,Y,Y,M DAHL,OTO-5531,01/12/2020,0,0,20,20,20,10,35,25,0,10,30,30,30,30
648	PSMT_export_2014-2025.csv	row 649	loaded	2020	111	111,WDCOOP,10259,PETERSEN,DALE,19581123,05/18/2020,08:06,Kiron,A,3,Y,Y,M DAHL,OTO-5531,01/12/2020,15,0,25,35,40,35,50,15,5,25,50,35,50,65
649	PSMT_export_2014-2025.csv	row 650	loaded	2020	112	112,WDCOOP,10260,PETERSEN,DALE,19870618,05/18/2020,08:10,Kiron,A,4,Y,Y,M DAHL,OTO-5531,01/12/2020,5,10,-5,15,15,15,30,5,5,0,10,15,10,10
650	PSMT_export_2014-2025.csv	row 651	loaded	2020	113	113,WDCOOP,10261,REIMERS,LAVERN,19650612,05/18/2020,08:18,Kiron,A,14,N,Y,J CLARK,OTO-5531,01/12/2020,5,15,5,20,35,50,50,5,15,15,15,35,15,35
651	PSMT_export_2014-2025.csv	row 652	loaded	2020	114	114,WDCOOP,10263,RIESBERG,BRENT,19780808,05/18/2020,08:23,Kiron,A,2,Y,Y,T ROOS,OTO-5531,01/12/2020,-5,20,15,20,20,25,20,0,5,5,25,25,35,30
652	PSMT_export_2014-2025.csv	row 653	loaded	2020	115	115,WDCOOP,10269,STRUCK,GARY,19650104,05/18/2020,08:28,Kiron,A,0,N,Y,J CLARK,OTO-5531,01/12/2020,-10,10,5,20,5,25,45,10,15,10,35,40,-5,10
653	PSMT_export_2014-2025.csv	row 654	loaded	2020	116	116,WDCOOP,10271,UHL,RONALD,19580713,05/18/2020,08:35,Kiron,A,14,Y,Y,M DAHL,OTO-5531,01/12/2020,-5,5,20,20,45,40,30,-5,0,-10,30,15,35,20
654	PSMT_export_2014-2025.csv	row 655	loaded	2020	117	117,WDCOOP,10273,UMLAND,NEIL,19771121,05/18/2020,08:42,Kiron,A,4,N,Y,J CLARK,OTO-5531,01/12/2020,5,-5,0,30,25,40,50,5,10,10,15,30,25,20
655	PSMT_export_2014-2025.csv	row 656	loaded	2020	118	118,WDCOOP,10275,VOLLMAR,DEBRA,19790528,05/18/2020,08:50,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/12/2020,15,0,0,15,20,15,10,5,10,0,25,5,20,10
656	PSMT_export_2014-2025.csv	row 657	loaded	2021	1	1,WDCOOP,10199,BOYSEN,TYLER,19930321,04/09/2021,06:42,Holstein,A,15,N,Y,J CLARK,OTO-5531,01/13/2021,25,5,0,15,20,30,15,5,10,10,20,30,5,5
657	PSMT_export_2014-2025.csv	row 658	loaded	2021	2	2,WDCOOP,10096,CARSTENS,RANDY,19840923,04/09/2021,06:48,Holstein,A,0,N,Y,J CLARK,OTO-5531,01/13/2021,5,5,5,15,15,15,25,10,-10,0,20,35,10,20
658	PSMT_export_2014-2025.csv	row 659	loaded	2021	3	3,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/09/2021,06:56,Holstein,A,2,Y,Y,M DAHL,OTO-5531,01/13/2021,10,-5,-5,35,25,35,25,20,0,10,20,20,5,25
659	PSMT_export_2014-2025.csv	row 660	loaded	2021	4	4,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/09/2021,07:00,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/13/2021,10,5,0,25,30,30,45,0,25,10,15,20,40,40
660	PSMT_export_2014-2025.csv	row 661	loaded	2021	5	5,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/09/2021,07:06,Holstein,A,4,Y,Y,M DAHL,OTO-5531,01/13/2021,0,0,5,25,15,25,40,0,10,10,25,30,45,40
661	PSMT_export_2014-2025.csv	row 662	loaded	2021	6	6,WDCOOP,10078,EISCHEID,VERNON,19751026,04/09/2021,07:13,Holstein,A,1,N,Y,M DAHL,OTO-5531,01/13/2021,20,15,5,35,15,35,20,20,5,20,15,25,15,25
662	PSMT_export_2014-2025.csv	row 663	loaded	2021	7	7,WDCOOP,10286,EVERS,CLINT,19800109,04/09/2021,07:17,Holstein,A,14,Y,Y,J CLARK,OTO-5531,01/13/2021,15,10,-10,20,30,15,10,10,5,10,30,25,30,30
663	PSMT_export_2014-2025.csv	row 664	loaded	2021	8	8,WDCOOP,10185,EVERS,JULIE,19740801,04/09/2021,07:22,Holstein,A,15,Y,Y,M DAHL,OTO-5531,01/13/2021,10,10,5,10,10,55,65,10,5,5,25,15,50,40
664	PSMT_export_2014-2025.csv	row 665	loaded	2021	9	9,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/09/2021,07:31,Holstein,A,1,Y,Y,M DAHL,OTO-5531,01/13/2021,15,5,5,15,30,30,35,5,10,5,20,35,30,15
665	PSMT_export_2014-2025.csv	row 666	loaded	2021	10	10,WDCOOP,10076,KOCK,TREVOR,19790327,04/09/2021,07:36,Holstein,A,4,Y,Y,M DAHL,OTO-5531,01/13/2021,15,5,0,15,15,50,35,25,-5,0,10,15,20,35
666	PSMT_export_2014-2025.csv	row 667	loaded	2021	11	11,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/09/2021,07:41,Holstein,A,15,Y,Y,M DAHL,OTO-5531,01/13/2021,25,5,5,15,40,25,10,5,15,5,20,35,55,25
667	PSMT_export_2014-2025.csv	row 669	loaded	2021	13	13,WDCOOP,10045,MAHNKE,COREY,19670907,04/09/2021,07:52,Holstein,A,15,Y,Y,T ROOS,OTO-5531,01/13/2021,0,15,5,10,25,40,25,0,5,0,20,25,30,10
668	PSMT_export_2014-2025.csv	row 670	loaded	2021	14	14,WDCOOP,10124,NEPPL,DUSTIN,19791201,04/09/2021,08:01,Holstein,A,15,Y,Y,M DAHL,OTO-5531,01/13/2021,30,5,0,5,10,40,30,5,5,0,15,10,25,15
669	PSMT_export_2014-2025.csv	row 671	loaded	2021	15	15,WDCOOP,10289,PICKETT,TODD,19791206,04/09/2021,08:04,Holstein,A,14,Y,Y,J CLARK,OTO-5531,01/13/2021,0,10,5,25,20,10,15,-5,0,5,15,15,25,25
670	PSMT_export_2014-2025.csv	row 672	loaded	2021	16	16,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/09/2021,08:14,Holstein,A,4,N,Y,J CLARK,OTO-5531,01/13/2021,-5,5,0,25,15,25,25,10,-10,5,25,20,35,45
671	PSMT_export_2014-2025.csv	row 673	loaded	2021	17	17,WDCOOP,10196,REIMERS,JULIE,19870802,04/09/2021,08:19,Holstein,A,15,N,Y,J CLARK,OTO-5531,01/13/2021,0,5,0,15,25,45,35,-5,10,5,10,15,20,30
672	PSMT_export_2014-2025.csv	row 674	loaded	2021	18	18,WDCOOP,10054,REYES,NEIL,19731124,04/09/2021,08:26,Holstein,A,3,N,Y,T ROOS,OTO-5531,01/13/2021,15,5,0,10,25,40,35,5,5,5,10,20,35,25
673	PSMT_export_2014-2025.csv	row 675	loaded	2021	19	19,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/09/2021,08:28,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/13/2021,5,10,0,35,20,25,40,10,10,10,40,50,55,45
674	PSMT_export_2014-2025.csv	row 676	loaded	2021	20	20,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/09/2021,08:34,Holstein,A,3,N,Y,J CLARK,OTO-5531,01/13/2021,10,10,15,30,20,45,45,-5,20,20,35,40,25,30
675	PSMT_export_2014-2025.csv	row 677	loaded	2021	21	21,WDCOOP,10163,THIESSEN,ROGER,19690518,04/09/2021,08:41,Holstein,A,3,Y,Y,T ROOS,OTO-5531,01/13/2021,30,0,15,15,15,35,40,20,0,0,25,20,60,45
676	PSMT_export_2014-2025.csv	row 679	loaded	2021	23	23,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/09/2021,08:55,Holstein,A,3,N,Y,T ROOS,OTO-5531,01/13/2021,5,25,15,25,15,35,25,5,10,20,20,35,20,20
677	PSMT_export_2014-2025.csv	row 680	loaded	2021	24	24,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/19/2021,06:43,Schleswig,A,15,N,Y,J CLARK,OTO-5531,01/13/2021,5,5,5,5,35,30,25,5,10,15,35,35,35,45
678	PSMT_export_2014-2025.csv	row 681	loaded	2021	25	25,WDCOOP,10179,CASTILLO,LUIS,19810516,04/19/2021,06:49,Schleswig,A,2,Y,Y,T ROOS,OTO-5531,01/13/2021,5,25,0,15,10,20,20,10,15,10,20,20,45,40
679	PSMT_export_2014-2025.csv	row 682	loaded	2021	26	26,WDCOOP,10148,CONOVER,HEATHER,19840427,04/19/2021,06:52,Schleswig,A,14,Y,Y,J CLARK,OTO-5531,01/13/2021,-10,5,5,15,0,30,10,10,-5,10,5,15,35,40
680	PSMT_export_2014-2025.csv	row 683	loaded	2021	27	27,WDCOOP,10027,DOYLE,MEGAN,19590911,04/19/2021,07:01,Schleswig,A,15,N,Y,J CLARK,OTO-5531,01/13/2021,5,10,15,35,20,25,20,-5,-5,-5,20,25,60,15
681	PSMT_export_2014-2025.csv	row 684	loaded	2021	28	28,WDCOOP,10140,EHLERS,JORGE,19611206,04/19/2021,07:07,Schleswig,A,1,Y,Y,J CLARK,OTO-5531,01/13/2021,5,10,0,30,10,35,25,-10,5,5,30,25,45,45
682	PSMT_export_2014-2025.csv	row 685	loaded	2021	29	29,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/19/2021,07:11,Schleswig,A,4,Y,Y,J CLARK,OTO-5531,01/13/2021,5,0,0,25,15,25,35,10,5,10,10,30,55,45
683	PSMT_export_2014-2025.csv	row 686	loaded	2021	30	30,WDCOOP,10014,GOSCH,VERNON,19591201,04/19/2021,07:20,Schleswig,A,14,N,Y,M DAHL,OTO-5531,01/13/2021,-5,0,10,25,40,70,65,0,0,40,70,85,45,999
684	PSMT_export_2014-2025.csv	row 687	loaded	2021	31	31,WDCOOP,10093,GOTTO,TONY,19830805,04/19/2021,07:24,Schleswig,A,15,Y,Y,T ROOS,OTO-5531,01/13/2021,-5,-5,-5,15,30,20,5,10,5,10,15,5,15,15
685	PSMT_export_2014-2025.csv	row 688	loaded	2021	32	32,WDCOOP,10113,HANSEN,NATHAN,19870726,04/19/2021,07:31,Schleswig,A,2,Y,Y,T ROOS,OTO-5531,01/13/2021,20,-5,0,15,10,25,30,5,0,10,10,5,15,15
686	PSMT_export_2014-2025.csv	row 689	loaded	2021	33	33,WDCOOP,10215,HEIMAN,BRENT,19890327,04/19/2021,07:36,Schleswig,A,1,Y,Y,T ROOS,OTO-5531,01/13/2021,5,10,5,5,15,30,20,10,5,5,15,20,25,10
687	PSMT_export_2014-2025.csv	row 690	loaded	2021	34	34,WDCOOP,10141,IRLBECK,RONALD,19750723,04/19/2021,07:43,Schleswig,A,15,Y,Y,J CLARK,OTO-5531,01/13/2021,0,5,0,15,10,20,45,5,5,5,30,25,15,0
688	PSMT_export_2014-2025.csv	row 691	loaded	2021	35	35,WDCOOP,10084,KRUSE,SCOTT,19691020,04/19/2021,07:49,Schleswig,A,4,N,Y,J CLARK,OTO-5531,01/13/2021,10,5,30,35,25,50,35,15,-10,5,40,40,30,25
689	PSMT_export_2014-2025.csv	row 692	loaded	2021	36	36,WDCOOP,10138,LAHR,DENISE,19770723,04/19/2021,07:54,Schleswig,A,0,Y,Y,J CLARK,OTO-5531,01/13/2021,20,10,5,15,20,30,35,0,-5,0,20,20,60,40
690	PSMT_export_2014-2025.csv	row 693	loaded	2021	37	37,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/19/2021,08:02,Schleswig,A,2,Y,Y,M DAHL,OTO-5531,01/13/2021,10,-5,5,20,25,25,30,20,0,-10,15,15,30,45
691	PSMT_export_2014-2025.csv	row 694	loaded	2021	38	38,WDCOOP,10089,MORALES,KEVIN,19711021,04/19/2021,08:08,Schleswig,A,2,N,Y,J CLARK,OTO-5531,01/13/2021,5,-10,-10,15,25,45,25,5,25,5,35,20,45,35
692	PSMT_export_2014-2025.csv	row 695	loaded	2021	39	39,WDCOOP,10178,MORALES,LEON,19600111,04/19/2021,08:13,Schleswig,A,15,Y,Y,J CLARK,OTO-5531,01/13/2021,0,15,5,20,35,15,30,5,-5,5,20,20,30,0
693	PSMT_export_2014-2025.csv	row 696	loaded	2021	40	40,WDCOOP,10291,MUHLBAUER,JORGE,19970113,04/19/2021,08:20,Schleswig,B,14,N,Y,J CLARK,OTO-5531,01/13/2021,0,0,-5,15,10,25,25,0,5,-5,5,5,5,0
694	PSMT_export_2014-2025.csv	row 697	loaded	2021	41	41,WDCOOP,10188,NAEVE,HANNAH,19740602,04/19/2021,08:26,Schleswig,A,4,Y,Y,M DAHL,OTO-5531,01/13/2021,5,10,15,15,10,15,0,-5,10,0,30,15,50,55
695	PSMT_export_2014-2025.csv	row 698	loaded	2021	42	42,WDCOOP,10187,PUDENZ,DEBRA,19860421,04/19/2021,08:29,Schleswig,A,3,Y,Y,T ROOS,OTO-5531,01/13/2021,0,-10,-5,20,10,40,10,20,5,0,10,25,25,35
696	PSMT_export_2014-2025.csv	row 699	loaded	2021	43	43,WDCOOP,10046,RICKERS,LARRY,19590323,04/19/2021,08:34,Schleswig,A,0,Y,Y,M DAHL,OTO-5531,01/13/2021,5,20,10,40,25,30,45,0,0,5,30,45,50,55
697	PSMT_export_2014-2025.csv	row 700	loaded	2021	44	44,WDCOOP,10155,SCHAU,JASON,19860617,04/19/2021,08:43,Schleswig,A,2,Y,Y,M DAHL,OTO-5531,01/13/2021,5,15,0,20,5,40,15,-5,10,0,0,10,0,15
698	PSMT_export_2014-2025.csv	row 701	loaded	2021	45	45,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/19/2021,08:48,Schleswig,A,14,Y,Y,J CLARK,OTO-5531,01/13/2021,5,-5,10,30,15,30,55,15,5,5,30,30,45,60
699	PSMT_export_2014-2025.csv	row 702	loaded	2021	46	46,WDCOOP,10212,SEGEBART,CARLOS,19890328,04/19/2021,08:54,Schleswig,A,3,N,Y,J CLARK,OTO-5531,01/13/2021,10,5,0,20,15,10,20,10,5,-5,5,20,15,25
700	PSMT_export_2014-2025.csv	row 703	loaded	2021	47	47,WDCOOP,10293,SIEVERS,STEVEN,19941209,04/19/2021,09:01,Schleswig,B,15,N,Y,J CLARK,OTO-5531,01/13/2021,10,10,0,0,5,15,15,10,5,-5,10,5,20,15
701	PSMT_export_2014-2025.csv	row 704	loaded	2021	48	48,WDCOOP,10194,THIESSEN,AUSTIN,19800127,04/19/2021,09:08,Schleswig,A,2,Y,Y,T ROOS,OTO-5531,01/13/2021,25,20,0,15,20,15,20,10,10,0,20,25,10,5
702	PSMT_export_2014-2025.csv	row 705	loaded	2021	49	49,WDCOOP,10176,UMLAND,GARRETT,19910707,04/19/2021,09:11,Schleswig,A,4,N,Y,T ROOS,OTO-5531,01/13/2021,20,5,5,30,20,5,20,5,20,15,20,10,5,0
703	PSMT_export_2014-2025.csv	row 706	loaded	2021	50	50,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/19/2021,09:16,Schleswig,A,2,Y,Y,M DAHL,OTO-5531,01/13/2021,15,10,5,15,35,35,45,0,-5,20,20,20,20,10
704	PSMT_export_2014-2025.csv	row 707	loaded	2021	51	51,WDCOOP,10064,BUELT,PAMELA,19761107,04/22/2021,06:41,Galva,A,0,N,Y,T ROOS,OTO-5531,01/13/2021,15,20,0,25,20,40,50,15,0,5,15,35,20,30
705	PSMT_export_2014-2025.csv	row 708	loaded	2021	52	52,WDCOOP,10283,DOSE,KENNETH,19811208,04/22/2021,06:47,Galva,A,15,N,Y,J CLARK,OTO-5531,01/13/2021,5,10,0,10,10,25,30,5,10,-5,10,10,25,25
706	PSMT_export_2014-2025.csv	row 709	loaded	2021	53	53,WDCOOP,10061,EHLERS,MERLIN,19660814,04/22/2021,06:52,Galva,A,15,N,Y,J CLARK,OTO-5531,01/13/2021,15,0,0,35,25,30,55,15,10,20,30,25,45,45
707	PSMT_export_2014-2025.csv	row 710	loaded	2021	54	54,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/22/2021,07:01,Galva,A,1,N,Y,J CLARK,OTO-5531,01/13/2021,10,5,10,20,15,50,10,0,-5,-5,20,20,65,75
708	PSMT_export_2014-2025.csv	row 711	loaded	2021	55	55,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/22/2021,07:05,Galva,A,2,N,Y,T ROOS,OTO-5531,01/13/2021,-5,10,0,0,25,15,25,10,5,0,5,5,15,25
709	PSMT_export_2014-2025.csv	row 712	loaded	2021	56	56,WDCOOP,10152,IRLBECK,SHANE,19880917,04/22/2021,07:13,Galva,A,0,Y,Y,T ROOS,OTO-5531,01/13/2021,10,20,5,15,35,25,35,-5,10,0,25,5,25,5
710	PSMT_export_2014-2025.csv	row 713	loaded	2021	57	57,WDCOOP,10288,JOCHIMSEN,TODD,19780723,04/22/2021,07:18,Galva,A,3,N,Y,M DAHL,OTO-5531,01/13/2021,15,10,10,20,20,20,25,5,5,0,10,15,10,10
711	PSMT_export_2014-2025.csv	row 714	loaded	2021	58	58,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/22/2021,07:26,Galva,A,3,Y,Y,J CLARK,OTO-5531,01/13/2021,5,15,-5,15,0,25,20,20,5,10,10,20,25,20
712	PSMT_export_2014-2025.csv	row 715	loaded	2021	59	59,WDCOOP,10297,KUEHL,MERLIN,19780126,04/22/2021,07:28,Galva,B,15,Y,Y,T ROOS,OTO-5531,01/13/2021,10,0,10,15,25,45,40,0,0,-5,5,30,20,30
713	PSMT_export_2014-2025.csv	row 716	loaded	2021	60	60,WDCOOP,10171,MEGGERS,KYLE,19580711,04/22/2021,07:38,Galva,A,0,N,Y,T ROOS,OTO-5531,01/13/2021,5,10,0,15,30,30,45,15,-5,15,25,45,65,35
714	PSMT_export_2014-2025.csv	row 717	loaded	2021	61	61,WDCOOP,10290,NEUMANN,LUIS,19770516,04/22/2021,07:42,Galva,B,15,N,Y,J CLARK,OTO-5531,01/13/2021,10,0,10,25,25,30,25,15,0,5,10,15,55,55
715	PSMT_export_2014-2025.csv	row 718	loaded	2021	62	62,WDCOOP,10175,OTTING,KEVIN,19790204,04/22/2021,07:49,Galva,A,14,Y,Y,J CLARK,OTO-5531,01/13/2021,-10,-5,0,25,5,25,30,5,0,-5,20,25,20,25
716	PSMT_export_2014-2025.csv	row 719	loaded	2021	63	63,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/22/2021,07:53,Galva,A,14,Y,Y,J CLARK,OTO-5531,01/13/2021,20,-5,15,25,30,55,45,0,15,20,10,20,70,60
717	PSMT_export_2014-2025.csv	row 720	loaded	2021	64	64,WDCOOP,10075,SIEVERS,ALAN,19670904,04/22/2021,07:58,Galva,A,0,Y,Y,J CLARK,OTO-5531,01/13/2021,5,0,10,20,30,45,15,20,10,15,20,30,50,35
718	PSMT_export_2014-2025.csv	row 721	loaded	2021	65	65,WDCOOP,10193,STRUCK,RONALD,19811124,04/22/2021,08:05,Galva,A,14,Y,Y,M DAHL,OTO-5531,01/13/2021,5,5,5,10,20,10,30,10,5,-5,10,10,35,35
719	PSMT_export_2014-2025.csv	row 722	loaded	2021	66	66,WDCOOP,10029,TEUT,TODD,19590422,04/22/2021,08:12,Galva,A,4,N,Y,J CLARK,OTO-5531,01/13/2021,5,0,10,25,40,75,65,25,10,5,40,15,65,65
720	PSMT_export_2014-2025.csv	row 723	loaded	2021	67	67,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/22/2021,08:16,Galva,A,2,N,Y,J CLARK,OTO-5531,01/13/2021,5,0,10,10,25,40,45,15,15,10,30,20,30,20
721	PSMT_export_2014-2025.csv	row 724	loaded	2021	68	68,WDCOOP,10019,UMLAND,RYAN,19650403,04/22/2021,08:22,Galva,A,14,N,Y,J CLARK,OTO-5531,01/13/2021,10,10,5,20,25,30,30,15,10,10,30,35,45,55
722	PSMT_export_2014-2025.csv	row 725	loaded	2021	69	69,WDCOOP,10162,VEGA,JUAN,19851212,04/22/2021,08:30,Galva,A,1,Y,Y,T ROOS,OTO-5531,01/13/2021,10,5,10,10,20,25,25,5,5,10,10,30,5,15
723	PSMT_export_2014-2025.csv	row 726	loaded	2021	70	70,WDCOOP,10191,VOLLMAR,JASON,19880314,04/22/2021,08:35,Galva,A,0,Y,Y,M DAHL,OTO-5531,01/13/2021,0,10,0,5,15,20,5,5,-5,-5,15,10,30,25
724	PSMT_export_2014-2025.csv	row 727	loaded	2021	71	71,WDCOOP,10130,WESSEL,KENNETH,19691013,04/22/2021,08:42,Galva,A,1,Y,Y,J CLARK,OTO-5531,01/13/2021,-5,-5,15,25,10,35,45,10,5,5,20,30,45,45
725	PSMT_export_2014-2025.csv	row 728	loaded	2021	72	72,WDCOOP,10296,WULF,DOUG,19930116,04/22/2021,08:48,Galva,B,2,N,Y,J CLARK,OTO-5531,01/13/2021,15,0,-5,15,5,20,30,10,10,-5,10,15,15,25
726	PSMT_export_2014-2025.csv	row 729	loaded	2021	73	73,WDCOOP,10166,BUBKE,RUSSELL,19720602,04/30/2021,06:41,Cushing,A,4,Y,Y,J CLARK,OTO-5531,01/13/2021,5,-5,0,15,30,55,45,5,5,5,25,30,55,55
727	PSMT_export_2014-2025.csv	row 730	loaded	2021	74	74,WDCOOP,10211,CARSTENS,LARRY,19860625,04/30/2021,06:50,Cushing,A,2,N,Y,T ROOS,OTO-5531,01/13/2021,5,5,-5,5,15,20,10,15,5,5,10,20,20,5
728	PSMT_export_2014-2025.csv	row 731	loaded	2021	75	75,WDCOOP,10085,DOSE,BRUCE,19700925,04/30/2021,06:55,Cushing,A,15,Y,Y,J CLARK,OTO-5531,01/13/2021,10,0,-5,15,20,25,25,-10,25,10,20,30,50,75
729	PSMT_export_2014-2025.csv	row 732	loaded	2021	76	76,WDCOOP,10056,LENZ,JULIE,19640502,04/30/2021,07:01,Cushing,A,14,Y,Y,J CLARK,OTO-5531,01/13/2021,15,-10,10,35,15,50,45,10,-10,5,20,25,40,55
730	PSMT_export_2014-2025.csv	row 733	loaded	2021	77	77,WDCOOP,10200,NEPPL,DOUG,19810517,04/30/2021,07:08,Cushing,A,3,Y,Y,M DAHL,OTO-5531,01/13/2021,0,0,0,20,5,40,25,10,5,0,10,15,20,30
731	PSMT_export_2014-2025.csv	row 734	loaded	2021	78	78,WDCOOP,10057,OHLENDORF,AMY,19630206,04/30/2021,07:12,Cushing,A,3,Y,Y,J CLARK,OTO-5531,01/13/2021,5,15,0,10,25,30,25,-10,0,5,30,30,65,55
732	PSMT_export_2014-2025.csv	row 735	loaded	2021	79	79,WDCOOP,10287,PETZOLD,BLAKE,19760211,04/30/2021,07:18,Cushing,A,4,N,Y,T ROOS,OTO-5531,01/13/2021,-5,5,0,20,25,35,35,10,0,10,20,30,35,35
733	PSMT_export_2014-2025.csv	row 736	loaded	2021	80	80,WDCOOP,10170,PITHAN,TONY,19861111,04/30/2021,07:24,Cushing,A,2,N,Y,T ROOS,OTO-5531,01/13/2021,0,5,-5,10,10,50,35,-10,5,-5,20,30,30,20
734	PSMT_export_2014-2025.csv	row 737	loaded	2021	81	81,WDCOOP,10173,REIMERS,CODY,19890122,04/30/2021,07:32,Cushing,A,1,Y,Y,J CLARK,OTO-5531,01/13/2021,25,10,5,15,20,5,5,10,15,10,20,15,35,25
735	PSMT_export_2014-2025.csv	row 738	loaded	2021	82	82,WDCOOP,10065,TEUT,RANDY,19650606,04/30/2021,07:35,Cushing,A,15,Y,Y,M DAHL,OTO-5531,01/13/2021,0,5,0,15,25,45,60,0,15,15,45,35,40,55
736	PSMT_export_2014-2025.csv	row 739	loaded	2021	83	83,WDCOOP,10172,WIEDERIN,JUAN,19720807,04/30/2021,07:41,Cushing,A,4,Y,Y,M DAHL,OTO-5531,01/13/2021,15,0,0,10,20,5,15,-10,15,0,20,20,25,45
737	PSMT_export_2014-2025.csv	row 740	loaded	2021	84	84,WDCOOP,10280,WULF,BLAKE,19880711,04/30/2021,07:49,Cushing,A,3,Y,Y,J CLARK,OTO-5531,01/13/2021,5,5,-5,10,10,30,30,10,0,0,15,15,30,35
738	PSMT_export_2014-2025.csv	row 741	loaded	2021	85	85,WDCOOP,10206,WULF,LARRY,19781016,04/30/2021,07:54,Cushing,A,3,N,Y,T ROOS,OTO-5531,01/13/2021,10,5,10,15,20,20,25,5,5,0,15,10,20,25
739	PSMT_export_2014-2025.csv	row 742	loaded	2021	86	86,WDCOOP,10221,BRODERSEN,RUSSELL,19670325,05/12/2021,06:43,Ricketts,A,14,N,Y,M DAHL,OTO-5531,01/13/2021,10,-10,15,30,15,30,45,5,5,10,20,40,30,65
740	PSMT_export_2014-2025.csv	row 743	loaded	2021	87	87,WDCOOP,10222,BUELT,STACY,19610808,05/12/2021,06:49,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/13/2021,5,20,15,30,20,30,35,5,10,15,40,30,40,30
741	PSMT_export_2014-2025.csv	row 744	loaded	2021	88	88,WDCOOP,10226,DETHLEFSEN,RUSSELL,19590606,05/12/2021,06:55,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/13/2021,15,10,5,20,30,50,35,5,20,5,20,25,65,60
742	PSMT_export_2014-2025.csv	row 745	loaded	2021	89	89,WDCOOP,10228,ELSE,RANDY,19610116,05/12/2021,07:01,Ricketts,A,3,Y,Y,J CLARK,OTO-5531,01/13/2021,0,0,10,15,30,35,55,10,5,15,20,30,35,40
743	PSMT_export_2014-2025.csv	row 746	loaded	2021	90	90,WDCOOP,10229,GOETTSCH,ROSA,19700322,05/12/2021,07:08,Ricketts,A,0,Y,Y,J CLARK,OTO-5531,01/13/2021,5,15,5,25,20,25,40,10,10,5,20,35,40,30
744	PSMT_export_2014-2025.csv	row 747	loaded	2021	91	91,WDCOOP,10234,HAMANN,DUSTIN,19921030,05/12/2021,07:14,Ricketts,A,3,Y,Y,J CLARK,OTO-5531,01/13/2021,15,15,-5,15,15,25,30,10,5,10,25,30,25,25
745	PSMT_export_2014-2025.csv	row 748	loaded	2021	92	92,WDCOOP,10239,JEPSEN,DOUG,19660117,05/12/2021,07:19,Ricketts,A,3,Y,Y,M DAHL,OTO-5531,01/13/2021,15,-5,5,10,30,45,50,5,-10,5,10,20,20,5
746	PSMT_export_2014-2025.csv	row 749	loaded	2021	93	93,WDCOOP,10245,LUDWIG,DARRELL,19620313,05/12/2021,07:22,Ricketts,A,14,Y,Y,M DAHL,OTO-5531,01/13/2021,10,5,10,25,25,50,50,5,0,20,30,10,75,55
747	PSMT_export_2014-2025.csv	row 750	loaded	2021	94	94,WDCOOP,10250,MORALES,HECTOR,19830202,05/12/2021,07:29,Ricketts,A,14,N,Y,M DAHL,OTO-5531,01/13/2021,20,10,5,10,15,40,20,5,0,5,20,30,25,5
748	PSMT_export_2014-2025.csv	row 751	loaded	2021	95	95,WDCOOP,10251,MORDHORST,GLENN,19640308,05/12/2021,07:35,Ricketts,A,2,Y,Y,M DAHL,OTO-5531,01/13/2021,-5,5,10,30,50,50,45,0,10,5,20,25,30,5
749	PSMT_export_2014-2025.csv	row 752	loaded	2021	96	96,WDCOOP,10255,NISSEN,MELISSA,19790909,05/12/2021,07:43,Ricketts,A,3,N,Y,J CLARK,OTO-5531,01/13/2021,0,15,10,35,15,40,45,10,5,5,5,15,35,55
750	PSMT_export_2014-2025.csv	row 753	loaded	2021	97	97,WDCOOP,10257,OTTO,LAVERN,19570716,05/12/2021,07:50,Ricketts,A,15,Y,Y,J CLARK,OTO-5531,01/13/2021,20,10,15,20,35,40,35,15,15,15,10,25,40,30
751	PSMT_export_2014-2025.csv	row 754	loaded	2021	98	98,WDCOOP,10266,SCHELLE,GERALD,19900316,05/12/2021,07:56,Ricketts,A,0,Y,Y,J CLARK,OTO-5531,01/13/2021,5,10,0,10,5,20,15,10,25,-5,10,0,40,15
752	PSMT_export_2014-2025.csv	row 755	loaded	2021	99	99,WDCOOP,10268,SIEVERS,JEFFREY,19630511,05/12/2021,07:59,Ricketts,A,14,N,Y,J CLARK,OTO-5531,01/13/2021,10,10,15,20,45,40,40,20,15,-5,10,45,45,75
753	PSMT_export_2014-2025.csv	row 756	loaded	2021	100	100,WDCOOP,10274,UNTIEDT,RONALD,19620610,05/12/2021,08:05,Ricketts,A,15,Y,Y,J CLARK,OTO-5531,01/13/2021,15,-10,10,25,25,45,25,10,0,0,25,40,70,50
754	PSMT_export_2014-2025.csv	row 757	loaded	2021	101	101,WDCOOP,10276,WESSEL,GLENN,19680916,05/12/2021,08:11,Ricketts,A,0,N,Y,M DAHL,OTO-5531,01/13/2021,15,20,0,15,25,60,40,0,5,0,35,15,50,55
755	PSMT_export_2014-2025.csv	row 758	loaded	2021	102	102,WDCOOP,10219,ANDERSEN,CARLOS,19750320,05/17/2021,06:43,Kiron,A,15,N,Y,J CLARK,OTO-5531,01/13/2021,20,-5,-5,25,25,45,30,15,20,10,5,20,25,50
756	PSMT_export_2014-2025.csv	row 759	loaded	2021	103	103,WDCOOP,10224,CLAUSSEN,HANNAH,19880113,05/17/2021,06:50,Kiron,A,3,Y,Y,M DAHL,OTO-5531,01/13/2021,15,20,-10,25,5,20,30,15,15,5,0,15,35,30
757	PSMT_export_2014-2025.csv	row 760	loaded	2021	104	104,WDCOOP,10227,EKSTROM,BRITTANY,19790301,05/17/2021,06:56,Kiron,A,0,Y,Y,J CLARK,OTO-5531,01/13/2021,20,0,-5,20,20,35,15,20,10,-10,15,25,30,30
758	PSMT_export_2014-2025.csv	row 761	loaded	2021	105	105,WDCOOP,10230,GOTTO,HECTOR,19740813,05/17/2021,07:02,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/13/2021,5,0,-5,25,20,30,30,0,-5,0,15,20,50,35
759	PSMT_export_2014-2025.csv	row 762	loaded	2021	106	106,WDCOOP,10235,HARLOW,JASON,19651206,05/17/2021,07:05,Kiron,A,2,N,Y,J CLARK,OTO-5531,01/13/2021,-5,5,25,15,30,45,30,5,5,0,20,15,45,25
760	PSMT_export_2014-2025.csv	row 763	loaded	2021	107	107,WDCOOP,10236,HARLOW,LAVERN,19590702,05/17/2021,07:14,Kiron,A,14,Y,Y,J CLARK,OTO-5531,01/13/2021,15,-5,0,25,30,45,80,0,-5,20,20,35,70,35
761	PSMT_export_2014-2025.csv	row 764	loaded	2021	108	108,WDCOOP,10238,JEPSEN,AMY,19661120,05/17/2021,07:16,Kiron,A,0,Y,Y,T ROOS,OTO-5531,01/13/2021,-10,0,10,25,10,40,30,0,15,10,-5,30,50,45
762	PSMT_export_2014-2025.csv	row 765	loaded	2021	109	109,WDCOOP,10244,LORENZEN,SHEILA,19641014,05/17/2021,07:25,Kiron,A,14,Y,Y,M DAHL,OTO-5531,01/13/2021,5,0,10,30,25,30,45,0,5,0,30,25,20,40
763	PSMT_export_2014-2025.csv	row 766	loaded	2021	110	110,WDCOOP,10247,MAHNKE,SHANE,19860719,05/17/2021,07:32,Kiron,A,0,N,Y,T ROOS,OTO-5531,01/13/2021,10,0,0,5,5,30,45,5,0,0,5,20,20,35
764	PSMT_export_2014-2025.csv	row 767	loaded	2021	111	111,WDCOOP,10249,MEGGERS,DEREK,19740806,05/17/2021,07:36,Kiron,A,1,Y,Y,M DAHL,OTO-5531,01/13/2021,10,-10,5,20,20,45,50,-5,5,5,15,25,25,45
765	PSMT_export_2014-2025.csv	row 768	loaded	2021	112	112,WDCOOP,10253,MORDHORST,JUAN,19580114,05/17/2021,07:44,Kiron,A,1,Y,Y,J CLARK,OTO-5531,01/13/2021,5,0,5,40,40,50,60,5,5,10,35,35,40,40
766	PSMT_export_2014-2025.csv	row 769	loaded	2021	113	113,WDCOOP,10254,NAEVE,COLTON,19900630,05/17/2021,07:46,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/13/2021,5,5,-5,15,10,35,35,10,5,10,20,15,20,0
767	PSMT_export_2014-2025.csv	row 770	loaded	2021	114	114,WDCOOP,10256,OHLENDORF,KEVIN,19610401,05/17/2021,07:54,Kiron,A,3,Y,Y,J CLARK,OTO-5531,01/13/2021,0,0,20,20,15,15,30,30,5,10,30,25,35,35
768	PSMT_export_2014-2025.csv	row 771	loaded	2021	115	115,WDCOOP,10259,PETERSEN,DALE,19581123,05/17/2021,07:59,Kiron,A,4,Y,Y,J CLARK,OTO-5531,01/13/2021,20,0,25,35,45,40,55,15,5,25,50,40,45,70
769	PSMT_export_2014-2025.csv	row 772	loaded	2021	116	116,WDCOOP,10260,PETERSEN,DALE,19870618,05/17/2021,08:05,Kiron,A,0,Y,Y,T ROOS,OTO-5531,01/13/2021,10,10,-5,15,15,15,35,0,5,0,10,15,10,15
770	PSMT_export_2014-2025.csv	row 773	loaded	2021	117	117,WDCOOP,10261,REIMERS,LAVERN,19650612,05/17/2021,08:14,Kiron,A,4,Y,Y,M DAHL,OTO-5531,01/13/2021,10,10,5,25,35,50,45,10,10,15,10,30,15,40
771	PSMT_export_2014-2025.csv	row 774	loaded	2021	118	118,WDCOOP,10263,RIESBERG,BRENT,19780808,05/17/2021,08:18,Kiron,A,0,Y,Y,M DAHL,OTO-5531,01/13/2021,-5,15,15,20,20,20,20,5,0,5,25,25,40,35
772	PSMT_export_2014-2025.csv	row 775	loaded	2021	119	119,WDCOOP,10269,STRUCK,GARY,19650104,05/17/2021,08:23,Kiron,A,14,Y,Y,J CLARK,OTO-5531,01/13/2021,-10,10,5,20,-5,20,50,5,15,5,35,40,-5,10
773	PSMT_export_2014-2025.csv	row 776	loaded	2021	120	120,WDCOOP,10273,UMLAND,NEIL,19771121,05/17/2021,08:32,Kiron,A,4,N,Y,M DAHL,OTO-5531,01/13/2021,0,-5,0,30,25,45,55,5,10,10,15,30,20,20
774	PSMT_export_2014-2025.csv	row 777	loaded	2021	121	121,WDCOOP,10275,VOLLMAR,DEBRA,19790528,05/17/2021,08:38,Kiron,A,15,Y,Y,M DAHL,OTO-5531,01/13/2021,10,5,0,15,20,10,10,5,10,5,30,5,15,15
775	PSMT_export_2014-2025.csv	row 778	loaded	2021	122	122,WDCOOP,10302,CONOVER,CRAIG,19780913,05/24/2021,06:44,Arthur,B,14,Y,Y,J CLARK,OTO-5531,01/13/2021,15,30,0,20,10,35,25,15,20,10,30,20,40,35
776	PSMT_export_2014-2025.csv	row 779	loaded	2021	123	123,WDCOOP,10307,EHLERS,TONY,19710721,05/24/2021,06:46,Arthur,B,1,Y,Y,J CLARK,OTO-5531,01/13/2021,25,0,5,20,25,35,30,10,10,5,30,35,45,55
777	PSMT_export_2014-2025.csv	row 780	loaded	2021	124	124,WDCOOP,10313,GOTTO,LARRY,19720808,05/24/2021,06:54,Arthur,B,2,Y,Y,J CLARK,OTO-5531,01/13/2021,10,0,20,30,15,40,45,10,5,0,30,25,40,35
778	PSMT_export_2014-2025.csv	row 781	loaded	2021	125	125,WDCOOP,10315,HALLIGAN,WADE,19711103,05/24/2021,06:59,Arthur,B,4,Y,Y,J CLARK,OTO-5531,01/13/2021,0,5,20,25,30,10,25,0,-10,15,20,20,10,20
779	PSMT_export_2014-2025.csv	row 782	loaded	2021	126	126,WDCOOP,10316,HAMANN,BRUCE,19740512,05/24/2021,07:05,Arthur,B,2,Y,Y,J CLARK,OTO-5531,01/13/2021,5,-10,0,20,20,45,45,-10,0,5,20,40,55,30
780	PSMT_export_2014-2025.csv	row 783	loaded	2021	127	127,WDCOOP,10317,JENSEN,MEGAN,19860623,05/24/2021,07:11,Arthur,B,14,Y,Y,T ROOS,OTO-5531,01/13/2021,20,5,5,5,10,45,40,-5,15,10,5,25,30,30
781	PSMT_export_2014-2025.csv	row 784	loaded	2021	128	128,WDCOOP,10320,MORDHORST,TREVOR,19840826,05/24/2021,07:20,Arthur,B,3,N,Y,J CLARK,OTO-5531,01/13/2021,30,20,0,5,25,20,5,5,-10,-5,15,25,45,40
782	PSMT_export_2014-2025.csv	row 785	loaded	2021	129	129,WDCOOP,10322,NISSEN,KEVIN,19670315,05/24/2021,07:23,Arthur,B,4,Y,Y,T ROOS,OTO-5531,01/13/2021,15,10,0,30,15,40,70,15,-10,5,15,30,15,40
783	PSMT_export_2014-2025.csv	row 786	loaded	2021	130	130,WDCOOP,10327,PICKETT,KRISTIN,19910211,05/24/2021,07:32,Arthur,B,2,N,Y,T ROOS,OTO-5531,01/13/2021,-5,10,10,10,5,30,50,0,10,5,5,0,10,5
784	PSMT_export_2014-2025.csv	row 787	loaded	2021	131	131,WDCOOP,10336,STRUCK,GARRETT,19910226,05/24/2021,07:37,Arthur,B,2,Y,Y,M DAHL,OTO-5531,01/13/2021,15,15,5,15,-5,30,40,5,-10,0,5,20,30,10
785	PSMT_export_2014-2025.csv	row 788	loaded	2021	132	132,WDCOOP,10338,TEUT,CODY,19590627,05/24/2021,07:44,Arthur,B,0,Y,Y,J CLARK,OTO-5531,01/13/2021,-5,20,30,15,30,75,55,0,15,10,10,25,35,35
786	PSMT_export_2014-2025.csv	row 789	loaded	2021	133	133,WDCOOP,10340,UHL,RUSSELL,19570402,05/24/2021,07:49,Arthur,B,15,Y,Y,M DAHL,OTO-5531,01/13/2021,15,5,20,15,30,35,30,10,20,15,15,30,45,40
787	PSMT_export_2014-2025.csv	row 790	loaded	2021	134	134,WDCOOP,10298,BALDWIN,TODD,19740404,05/27/2021,06:43,Battle Creek,B,14,Y,Y,M DAHL,OTO-5531,01/13/2021,15,10,15,15,30,30,35,0,-10,-10,20,30,5,0
788	PSMT_export_2014-2025.csv	row 791	loaded	2021	135	135,WDCOOP,10300,BUELT,CRAIG,19830520,05/27/2021,06:48,Battle Creek,B,3,Y,Y,J CLARK,OTO-5531,01/13/2021,5,10,0,15,20,20,10,10,5,5,30,10,40,20
789	PSMT_export_2014-2025.csv	row 792	loaded	2021	136	136,WDCOOP,10303,CONOVER,RYAN,19570319,05/27/2021,06:55,Battle Creek,B,4,Y,Y,J CLARK,OTO-5531,01/13/2021,10,0,10,35,30,55,65,15,5,25,30,30,50,30
790	PSMT_export_2014-2025.csv	row 793	loaded	2021	137	137,WDCOOP,10308,EISCHEID,GLENN,19670118,05/27/2021,07:01,Battle Creek,B,3,Y,Y,T ROOS,OTO-5531,01/13/2021,25,0,10,30,30,30,20,15,5,0,10,25,45,60
791	PSMT_export_2014-2025.csv	row 794	loaded	2021	138	138,WDCOOP,10309,FERRIS,RONALD,19590103,05/27/2021,07:05,Battle Creek,B,2,Y,Y,J CLARK,OTO-5531,01/13/2021,-5,10,15,25,30,15,35,-5,-5,10,10,35,65,55
792	PSMT_export_2014-2025.csv	row 795	loaded	2021	139	139,WDCOOP,10323,NISSEN,LARRY,19670322,05/27/2021,07:10,Battle Creek,B,15,Y,Y,J CLARK,OTO-5531,01/13/2021,-5,5,0,25,35,50,50,15,5,0,20,30,55,45
793	PSMT_export_2014-2025.csv	row 796	loaded	2021	140	140,WDCOOP,10328,PITHAN,SHANE,19840708,05/27/2021,07:17,Battle Creek,B,0,N,Y,J CLARK,OTO-5531,01/13/2021,-10,20,-5,15,25,10,25,0,-10,5,25,25,30,50
794	PSMT_export_2014-2025.csv	row 797	loaded	2021	141	141,WDCOOP,10331,RICKERS,ELDON,19870102,05/27/2021,07:25,Battle Creek,B,2,Y,Y,T ROOS,OTO-5531,01/13/2021,10,15,-5,10,10,35,-10,15,5,0,10,10,25,30
795	PSMT_export_2014-2025.csv	row 798	loaded	2021	142	142,WDCOOP,10339,TIGGES,NATHAN,19620726,05/27/2021,07:28,Battle Creek,B,4,Y,Y,J CLARK,OTO-5531,01/13/2021,5,10,15,25,50,60,45,-10,15,10,15,25,5,20
796	PSMT_export_2014-2025.csv	row 799	loaded	2021	143	143,WDCOOP,10342,VONNAHME,ERIC,19780613,05/27/2021,07:35,Battle Creek,B,4,N,Y,T ROOS,OTO-5531,01/13/2021,10,0,0,15,5,20,30,5,5,15,15,15,60,55
797	PSMT_export_2014-2025.csv	row 800	loaded	2022	1	1,WDCOOP,10199,BOYSEN,TYLER,19930321,04/11/2022,06:41,Holstein,A,15,Y,Y,J CLARK,OTO-5531,01/14/2022,25,10,0,10,20,35,15,0,10,10,25,25,0,10
798	PSMT_export_2014-2025.csv	row 801	loaded	2022	2	2,WDCOOP,10096,CARSTENS,RANDY,19840923,04/11/2022,06:47,Holstein,A,0,Y,Y,T ROOS,OTO-5531,01/14/2022,5,0,5,10,10,15,30,10,-10,0,15,35,15,15
799	PSMT_export_2014-2025.csv	row 802	loaded	2022	3	3,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/11/2022,06:56,Holstein,A,3,N,Y,M DAHL,OTO-5531,01/14/2022,15,-5,-5,30,20,40,20,20,-5,10,20,20,10,30
800	PSMT_export_2014-2025.csv	row 803	loaded	2022	4	4,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/11/2022,06:59,Holstein,A,14,Y,Y,T ROOS,OTO-5531,01/14/2022,10,0,0,25,25,35,45,0,30,10,20,25,40,45
801	PSMT_export_2014-2025.csv	row 804	loaded	2022	5	5,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/11/2022,07:05,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,-5,0,5,25,15,25,45,0,15,10,25,35,50,45
802	PSMT_export_2014-2025.csv	row 805	loaded	2022	6	6,WDCOOP,10078,EISCHEID,VERNON,19751026,04/11/2022,07:11,Holstein,A,0,Y,Y,T ROOS,OTO-5531,01/14/2022,20,15,10,35,15,40,20,20,5,20,15,25,10,20
803	PSMT_export_2014-2025.csv	row 806	loaded	2022	7	7,WDCOOP,10286,EVERS,CLINT,19800109,04/11/2022,07:16,Holstein,A,3,N,Y,T ROOS,OTO-5531,01/14/2022,15,5,-10,20,30,20,10,10,5,10,30,25,35,25
804	PSMT_export_2014-2025.csv	row 807	loaded	2022	8	8,WDCOOP,10185,EVERS,JULIE,19740108,04/11/2022,07:23,Holstein,A,2,N,Y,T ROOS,OTO-5531,01/14/2022,10,10,10,10,15,60,60,10,5,5,25,20,50,40
805	PSMT_export_2014-2025.csv	row 808	loaded	2022	9	9,WDCOOP,10285,GRELL,STEVEN,19880306,04/11/2022,07:28,Holstein,A,4,Y,Y,T ROOS,OTO-5531,01/14/2022,10,10,0,15,5,-10,0,0,15,-5,0,20,20,25
806	PSMT_export_2014-2025.csv	row 809	loaded	2022	10	10,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/11/2022,07:36,Holstein,A,15,Y,Y,J CLARK,OTO-5531,01/14/2022,15,0,5,15,25,30,40,5,10,0,15,35,35,20
807	PSMT_export_2014-2025.csv	row 810	loaded	2022	11	11,WDCOOP,10076,KOCK,TREVOR,19790327,04/11/2022,07:42,Holstein,A,15,Y,Y,J CLARK,OTO-5531,01/14/2022,10,5,0,15,15,45,35,25,-5,0,10,25,15,35
808	PSMT_export_2014-2025.csv	row 811	loaded	2022	12	12,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/11/2022,07:47,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,30,0,5,15,40,25,15,5,15,5,20,35,60,25
809	PSMT_export_2014-2025.csv	row 812	loaded	2022	13	13,WDCOOP,10361,LINDGREN,WADE,20030105,04/11/2022,07:53,Holstein,B,24,N,Y,J CLARK,OTO-5531,01/14/2022,5,5,0,0,5,5,5,15,10,-5,0,10,5,0
810	PSMT_export_2014-2025.csv	row 813	loaded	2022	14	14,WDCOOP,10045,MAHNKE,COREY,19670907,04/11/2022,08:00,Holstein,A,14,Y,Y,T ROOS,OTO-5531,01/14/2022,0,20,10,15,25,45,25,0,10,-10,20,25,30,15
811	PSMT_export_2014-2025.csv	row 814	loaded	2022	15	15,WDCOOP,10124,NEPPL,DUSTIN,19791201,04/11/2022,08:05,Holstein,A,1,Y,Y,T ROOS,OTO-5531,01/14/2022,30,5,0,5,10,45,25,10,5,0,15,15,25,15
812	PSMT_export_2014-2025.csv	row 815	loaded	2022	16	16,WDCOOP,10289,PICKETT,TODD,19791206,04/11/2022,08:14,Holstein,A,3,N,Y,T ROOS,OTO-5531,01/14/2022,-5,10,5,25,20,10,10,-5,0,5,20,25,30,25
813	PSMT_export_2014-2025.csv	row 816	loaded	2022	17	17,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/11/2022,08:18,Holstein,A,14,N,Y,J CLARK,OTO-5531,01/14/2022,-5,0,0,25,15,30,25,5,-10,5,25,20,30,40
814	PSMT_export_2014-2025.csv	row 817	loaded	2022	18	18,WDCOOP,10054,REYES,NEIL,19731124,04/11/2022,08:23,Holstein,A,1,N,Y,M DAHL,OTO-5531,01/14/2022,20,5,0,10,25,45,40,5,5,5,20,20,40,25
815	PSMT_export_2014-2025.csv	row 818	loaded	2022	19	19,WDCOOP,10052,ROHWER,JUAN,19590408,04/11/2022,08:31,Holstein,A,2,N,Y,J CLARK,OTO-5531,01/14/2022,20,-5,20,35,30,40,45,10,5,5,30,10,50,40
816	PSMT_export_2014-2025.csv	row 819	loaded	2022	20	20,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/11/2022,08:36,Holstein,A,4,Y,Y,M DAHL,OTO-5531,01/14/2022,10,5,0,35,15,30,35,15,10,10,40,50,55,50
817	PSMT_export_2014-2025.csv	row 820	loaded	2022	21	21,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/11/2022,08:40,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,5,10,15,30,25,40,50,-5,20,20,35,40,30,30
818	PSMT_export_2014-2025.csv	row 821	loaded	2022	22	22,WDCOOP,10163,THIESSEN,ROGER,19690518,04/11/2022,08:50,Holstein,A,0,Y,Y,M DAHL,OTO-5531,01/14/2022,30,-5,15,20,15,35,40,25,0,0,30,30,60,50
819	PSMT_export_2014-2025.csv	row 822	loaded	2022	23	23,WDCOOP,10348,UHL,GERALD,20020908,04/11/2022,08:53,Holstein,B,14,N,Y,M DAHL,OTO-5531,01/14/2022,5,10,-5,5,15,25,25,5,10,-5,5,5,5,10
820	PSMT_export_2014-2025.csv	row 823	loaded	2022	24	24,WDCOOP,10183,UMLAND,RANDY,19630220,04/11/2022,09:01,Holstein,A,15,N,Y,M DAHL,OTO-5531,01/14/2022,5,5,10,20,15,30,50,5,15,5,30,25,45,45
821	PSMT_export_2014-2025.csv	row 824	loaded	2022	25	25,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/11/2022,09:05,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,5,30,15,30,15,40,25,5,10,20,20,35,15,20
822	PSMT_export_2014-2025.csv	row 825	loaded	2022	26	26,WDCOOP,10353,YOST,CURTIS,19730529,04/11/2022,09:14,Holstein,B,3,Y,Y,J CLARK,OTO-5531,01/14/2022,15,5,5,25,35,50,35,5,-5,10,10,25,25,30
823	PSMT_export_2014-2025.csv	row 826	loaded	2022	27	27,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/18/2022,06:40,Schleswig,A,14,Y,Y,J CLARK,OTO-5531,01/14/2022,5,5,5,0,35,30,30,5,15,15,35,35,30,45
824	PSMT_export_2014-2025.csv	row 827	loaded	2022	28	28,WDCOOP,10179,CASTILLO,LUIS,19810516,04/18/2022,06:46,Schleswig,A,1,Y,Y,M DAHL,OTO-5531,01/14/2022,5,25,0,20,10,25,25,15,20,10,20,20,45,45
825	PSMT_export_2014-2025.csv	row 828	loaded	2022	29	29,WDCOOP,10148,CONOVER,HEATHER,19840427,04/18/2022,06:54,Schleswig,A,4,N,Y,T ROOS,OTO-5531,01/14/2022,-10,10,5,15,5,25,10,10,-5,10,5,15,30,40
826	PSMT_export_2014-2025.csv	row 829	loaded	2022	30	30,WDCOOP,10027,DOYLE,MEGAN,19590911,04/18/2022,07:00,Schleswig,A,4,Y,Y,T ROOS,OTO-5531,01/14/2022,10,15,15,35,20,25,20,-10,-5,-5,15,25,60,10
827	PSMT_export_2014-2025.csv	row 830	loaded	2022	31	31,WDCOOP,10140,EHLERS,JORGE,19611206,04/18/2022,07:04,Schleswig,A,14,Y,Y,J CLARK,OTO-5531,01/14/2022,10,10,0,30,15,35,20,-10,10,5,30,25,40,45
828	PSMT_export_2014-2025.csv	row 831	loaded	2022	32	32,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/18/2022,07:11,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,0,0,0,25,15,25,35,10,5,10,10,30,55,40
829	PSMT_export_2014-2025.csv	row 832	loaded	2022	33	33,WDCOOP,10014,GOSCH,VERNON,19591201,04/18/2022,07:16,Schleswig,A,1,Y,Y,J CLARK,OTO-5531,01/14/2022,0,0,10,25,50,75,70,0,0,40,70,90,50,999
830	PSMT_export_2014-2025.csv	row 833	loaded	2022	34	34,WDCOOP,10093,GOTTO,TONY,19830805,04/18/2022,07:23,Schleswig,A,14,Y,Y,J CLARK,OTO-5531,01/14/2022,-5,-5,-5,10,30,15,5,10,5,5,15,5,15,10
831	PSMT_export_2014-2025.csv	row 834	loaded	2022	35	35,WDCOOP,10113,HANSEN,NATHAN,19870726,04/18/2022,07:31,Schleswig,A,1,Y,Y,M DAHL,OTO-5531,01/14/2022,20,-10,0,15,20,25,35,5,5,10,15,5,15,20
832	PSMT_export_2014-2025.csv	row 835	loaded	2022	36	36,WDCOOP,10215,HEIMAN,BRENT,19890327,04/18/2022,07:37,Schleswig,A,3,Y,Y,M DAHL,OTO-5531,01/14/2022,5,5,5,5,20,35,25,10,5,5,15,20,25,10
833	PSMT_export_2014-2025.csv	row 836	loaded	2022	37	37,WDCOOP,10141,IRLBECK,RONALD,19750723,04/18/2022,07:44,Schleswig,A,4,N,Y,J CLARK,OTO-5531,01/14/2022,5,5,0,15,10,20,50,5,5,5,25,25,20,0
834	PSMT_export_2014-2025.csv	row 837	loaded	2022	38	38,WDCOOP,10084,KRUSE,SCOTT,19691020,04/18/2022,07:50,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,10,5,30,35,30,55,35,20,-10,5,40,40,35,20
835	PSMT_export_2014-2025.csv	row 838	loaded	2022	39	39,WDCOOP,10138,LAHR,DENISE,19770723,04/18/2022,07:52,Schleswig,A,0,Y,Y,J CLARK,OTO-5531,01/14/2022,20,10,5,15,25,35,40,5,0,5,30,25,60,45
836	PSMT_export_2014-2025.csv	row 839	loaded	2022	40	40,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/18/2022,08:02,Schleswig,A,15,Y,Y,T ROOS,OTO-5531,01/14/2022,10,-5,10,30,30,30,30,25,0,-10,15,20,30,50
837	PSMT_export_2014-2025.csv	row 840	loaded	2022	41	41,WDCOOP,10089,MORALES,KEVIN,19711021,04/18/2022,08:07,Schleswig,A,2,N,Y,M DAHL,OTO-5531,01/14/2022,5,-10,-10,10,25,50,20,5,20,5,35,20,45,40
838	PSMT_export_2014-2025.csv	row 841	loaded	2022	42	42,WDCOOP,10178,MORALES,LEON,19600111,04/18/2022,08:12,Schleswig,A,15,Y,Y,T ROOS,OTO-5531,01/14/2022,-5,20,5,20,40,15,30,10,-10,10,25,20,25,5
839	PSMT_export_2014-2025.csv	row 842	loaded	2022	43	43,WDCOOP,10291,MUHLBAUER,JORGE,19970113,04/18/2022,08:18,Schleswig,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,5,-5,-5,15,10,25,25,-5,10,-5,5,5,0,5
840	PSMT_export_2014-2025.csv	row 843	loaded	2022	44	44,WDCOOP,10188,NAEVE,HANNAH,19740602,04/18/2022,08:23,Schleswig,A,2,Y,Y,M DAHL,OTO-5531,01/14/2022,5,5,10,15,10,10,5,-5,10,0,30,15,55,55
841	PSMT_export_2014-2025.csv	row 844	loaded	2022	45	45,WDCOOP,10349,ORTIZ,MARVIN,20020725,04/18/2022,08:31,Schleswig,B,24,N,Y,J CLARK,OTO-5531,01/14/2022,5,5,-5,5,10,15,10,0,5,5,0,0,5,0
842	PSMT_export_2014-2025.csv	row 845	loaded	2022	46	46,WDCOOP,10352,RICKERS,JORGE,19830620,04/18/2022,08:36,Schleswig,B,15,Y,Y,J CLARK,OTO-5531,01/14/2022,10,0,-5,5,20,30,30,0,0,5,15,15,25,30
843	PSMT_export_2014-2025.csv	row 846	loaded	2022	47	47,WDCOOP,10046,RICKERS,LARRY,19590323,04/18/2022,08:43,Schleswig,A,3,Y,Y,T ROOS,OTO-5531,01/14/2022,5,15,10,40,25,30,50,0,-5,5,25,45,50,55
844	PSMT_export_2014-2025.csv	row 847	loaded	2022	48	48,WDCOOP,10155,SCHAU,JASON,19860617,04/18/2022,08:46,Schleswig,A,15,Y,Y,J CLARK,OTO-5531,01/14/2022,5,15,0,25,5,35,20,0,10,0,0,10,5,10
845	PSMT_export_2014-2025.csv	row 848	loaded	2022	49	49,WDCOOP,10212,SEGEBART,CARLOS,19890328,04/18/2022,08:54,Schleswig,A,3,Y,Y,T ROOS,OTO-5531,01/14/2022,10,5,0,15,10,5,25,10,10,0,10,20,20,25
846	PSMT_export_2014-2025.csv	row 849	loaded	2022	50	50,WDCOOP,10293,SIEVERS,STEVEN,19941209,04/18/2022,09:02,Schleswig,A,3,Y,Y,M DAHL,OTO-5531,01/14/2022,10,10,0,0,5,10,10,5,10,-5,10,5,25,20
847	PSMT_export_2014-2025.csv	row 850	loaded	2022	51	51,WDCOOP,10194,THIESSEN,AUSTIN,19800127,04/18/2022,09:07,Schleswig,A,1,N,Y,J CLARK,OTO-5531,01/14/2022,20,20,0,15,25,20,20,15,10,0,20,25,5,10
848	PSMT_export_2014-2025.csv	row 851	loaded	2022	52	52,WDCOOP,10176,UMLAND,GARRETT,19910707,04/18/2022,09:11,Schleswig,A,3,Y,Y,J CLARK,OTO-5531,01/14/2022,20,10,5,30,20,5,25,5,15,15,20,10,10,5
849	PSMT_export_2014-2025.csv	row 852	loaded	2022	53	53,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/18/2022,09:16,Schleswig,A,4,N,Y,M DAHL,OTO-5531,01/14/2022,15,10,5,10,35,40,50,5,0,20,15,20,20,10
850	PSMT_export_2014-2025.csv	row 853	loaded	2022	54	54,WDCOOP,10064,BUELT,PAMELA,19761107,04/21/2022,06:40,Galva,A,0,Y,Y,M DAHL,OTO-5531,01/14/2022,10,15,5,25,25,40,50,10,0,5,15,35,25,35
851	PSMT_export_2014-2025.csv	row 854	loaded	2022	55	55,WDCOOP,10283,DOSE,KENNETH,19811208,04/21/2022,06:49,Galva,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,5,10,0,10,10,25,30,5,15,0,15,10,30,25
852	PSMT_export_2014-2025.csv	row 855	loaded	2022	56	56,WDCOOP,10061,EHLERS,MERLIN,19660814,04/21/2022,06:55,Galva,A,15,N,Y,J CLARK,OTO-5531,01/14/2022,15,0,0,35,25,35,60,15,10,20,30,25,50,50
853	PSMT_export_2014-2025.csv	row 856	loaded	2022	57	57,WDCOOP,10122,FRAHM,SHANE,19790211,04/21/2022,07:01,Galva,A,15,Y,Y,M DAHL,OTO-5531,01/14/2022,-5,10,10,15,15,40,35,-5,-5,10,15,30,10,-10
854	PSMT_export_2014-2025.csv	row 857	loaded	2022	58	58,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/21/2022,07:04,Galva,A,0,Y,Y,T ROOS,OTO-5531,01/14/2022,15,5,10,25,25,50,15,0,-10,-5,20,20,70,70
855	PSMT_export_2014-2025.csv	row 858	loaded	2022	59	59,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/21/2022,07:13,Galva,A,4,Y,Y,T ROOS,OTO-5531,01/14/2022,0,10,0,5,30,10,25,15,5,0,5,5,10,20
856	PSMT_export_2014-2025.csv	row 859	loaded	2022	60	60,WDCOOP,10152,IRLBECK,SHANE,19880917,04/21/2022,07:20,Galva,A,3,N,Y,M DAHL,OTO-5531,01/14/2022,15,20,5,15,40,20,40,-10,10,0,30,5,25,10
857	PSMT_export_2014-2025.csv	row 860	loaded	2022	61	61,WDCOOP,10288,JOCHIMSEN,TODD,19780723,04/21/2022,07:24,Galva,A,3,Y,Y,M DAHL,OTO-5531,01/14/2022,10,10,10,15,20,15,25,10,0,0,10,20,5,5
858	PSMT_export_2014-2025.csv	row 861	loaded	2022	62	62,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/21/2022,07:30,Galva,A,0,N,Y,J CLARK,OTO-5531,01/14/2022,0,15,-5,15,10,30,25,25,5,10,10,20,30,20
859	PSMT_export_2014-2025.csv	row 862	loaded	2022	63	63,WDCOOP,10297,KUEHL,MERLIN,19780126,04/21/2022,07:34,Galva,A,15,N,Y,J CLARK,OTO-5531,01/14/2022,5,-5,10,15,25,50,45,0,0,-5,0,30,20,30
860	PSMT_export_2014-2025.csv	row 863	loaded	2022	64	64,WDCOOP,10171,MEGGERS,KYLE,19580711,04/21/2022,07:44,Galva,A,2,N,Y,T ROOS,OTO-5531,01/14/2022,5,10,0,15,30,35,45,15,-10,15,25,45,65,35
861	PSMT_export_2014-2025.csv	row 864	loaded	2022	65	65,WDCOOP,10359,MOHR,LEON,19940807,04/21/2022,07:46,Galva,B,15,N,Y,T ROOS,OTO-5531,01/14/2022,10,5,-5,15,10,15,10,10,10,5,15,15,15,15
862	PSMT_export_2014-2025.csv	row 865	loaded	2022	66	66,WDCOOP,10290,NEUMANN,LUIS,19770516,04/21/2022,07:56,Galva,A,4,Y,Y,M DAHL,OTO-5531,01/14/2022,15,0,10,25,25,35,25,15,-5,0,10,15,60,60
863	PSMT_export_2014-2025.csv	row 866	loaded	2022	67	67,WDCOOP,10175,OTTING,KEVIN,19790204,04/21/2022,08:02,Galva,A,14,Y,Y,M DAHL,OTO-5531,01/14/2022,-10,-5,0,25,10,20,35,0,0,0,20,30,20,20
864	PSMT_export_2014-2025.csv	row 867	loaded	2022	68	68,WDCOOP,10075,SIEVERS,ALAN,19670904,04/21/2022,08:04,Galva,A,0,Y,Y,J CLARK,OTO-5531,01/14/2022,5,0,5,20,30,45,10,20,10,15,20,30,55,40
865	PSMT_export_2014-2025.csv	row 868	loaded	2022	69	69,WDCOOP,10193,STRUCK,RONALD,19811124,04/21/2022,08:12,Galva,A,4,Y,Y,T ROOS,OTO-5531,01/14/2022,0,5,0,10,15,15,30,15,10,-5,10,10,35,30
866	PSMT_export_2014-2025.csv	row 869	loaded	2022	70	70,WDCOOP,10029,TEUT,TODD,19590422,04/21/2022,08:18,Galva,A,1,Y,Y,J CLARK,OTO-5531,01/14/2022,5,0,10,25,45,70,70,25,5,5,40,15,70,60
867	PSMT_export_2014-2025.csv	row 870	loaded	2022	71	71,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/21/2022,08:22,Galva,A,2,N,Y,J CLARK,OTO-5531,01/14/2022,0,0,15,10,25,45,50,15,10,10,35,35,35,25
868	PSMT_export_2014-2025.csv	row 871	loaded	2022	72	72,WDCOOP,10019,UMLAND,RYAN,19650403,04/21/2022,08:29,Galva,A,15,N,Y,T ROOS,OTO-5531,01/14/2022,10,15,5,25,25,35,25,20,5,10,30,35,50,60
869	PSMT_export_2014-2025.csv	row 872	loaded	2022	73	73,WDCOOP,10162,VEGA,JUAN,19851212,04/21/2022,08:34,Galva,A,14,Y,Y,J CLARK,OTO-5531,01/14/2022,10,10,10,10,20,30,25,5,0,10,5,30,10,15
870	PSMT_export_2014-2025.csv	row 873	loaded	2022	74	74,WDCOOP,10191,VOLLMAR,JASON,19880314,04/21/2022,08:44,Galva,A,1,Y,Y,T ROOS,OTO-5531,01/14/2022,0,10,0,5,15,25,10,5,-5,-5,15,10,30,30
871	PSMT_export_2014-2025.csv	row 874	loaded	2022	75	75,WDCOOP,10344,VOSS,RANDY,19940407,04/21/2022,08:47,Galva,B,14,N,Y,M DAHL,OTO-5531,01/14/2022,5,0,-5,5,5,25,30,5,5,-5,5,10,20,15
872	PSMT_export_2014-2025.csv	row 875	loaded	2022	76	76,WDCOOP,10130,WESSEL,KENNETH,19691013,04/21/2022,08:56,Galva,A,3,Y,Y,M DAHL,OTO-5531,01/14/2022,-5,-5,15,25,5,40,50,10,5,5,15,30,45,50
873	PSMT_export_2014-2025.csv	row 876	loaded	2022	77	77,WDCOOP,10354,ZOBEL,KEVIN,19830108,04/21/2022,09:01,Galva,B,14,N,Y,J CLARK,OTO-5531,01/14/2022,0,5,5,20,25,20,25,5,10,0,10,15,15,10
850	PSMT_export_2014-2025.csv	row 877	second copy	2022	54	54,WDCOOP,10064,BUELT,PAMELA,19761107,04/21/2022,06:40,Galva,A,0,Y,Y,M DAHL,OTO-5531,01/14/2022,10,15,5,25,25,40,50,10,0,5,15,35,25,35
851	PSMT_export_2014-2025.csv	row 878	second copy	2022	55	55,WDCOOP,10283,DOSE,KENNETH,19811208,04/21/2022,06:49,Galva,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,5,10,0,10,10,25,30,5,15,0,15,10,30,25
852	PSMT_export_2014-2025.csv	row 879	second copy	2022	56	56,WDCOOP,10061,EHLERS,MERLIN,19660814,04/21/2022,06:55,Galva,A,15,N,Y,J CLARK,OTO-5531,01/14/2022,15,0,0,35,25,35,60,15,10,20,30,25,50,50
853	PSMT_export_2014-2025.csv	row 880	second copy	2022	57	57,WDCOOP,10122,FRAHM,SHANE,19790211,04/21/2022,07:01,Galva,A,15,Y,Y,M DAHL,OTO-5531,01/14/2022,-5,10,10,15,15,40,35,-5,-5,10,15,30,10,-10
854	PSMT_export_2014-2025.csv	row 881	second copy	2022	58	58,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/21/2022,07:04,Galva,A,0,Y,Y,T ROOS,OTO-5531,01/14/2022,15,5,10,25,25,50,15,0,-10,-5,20,20,70,70
855	PSMT_export_2014-2025.csv	row 882	second copy	2022	59	59,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/21/2022,07:13,Galva,A,4,Y,Y,T ROOS,OTO-5531,01/14/2022,0,10,0,5,30,10,25,15,5,0,5,5,10,20
856	PSMT_export_2014-2025.csv	row 883	second copy	2022	60	60,WDCOOP,10152,IRLBECK,SHANE,19880917,04/21/2022,07:20,Galva,A,3,N,Y,M DAHL,OTO-5531,01/14/2022,15,20,5,15,40,20,40,-10,10,0,30,5,25,10
857	PSMT_export_2014-2025.csv	row 884	second copy	2022	61	61,WDCOOP,10288,JOCHIMSEN,TODD,19780723,04/21/2022,07:24,Galva,A,3,Y,Y,M DAHL,OTO-5531,01/14/2022,10,10,10,15,20,15,25,10,0,0,10,20,5,5
858	PSMT_export_2014-2025.csv	row 885	second copy	2022	62	62,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/21/2022,07:30,Galva,A,0,N,Y,J CLARK,OTO-5531,01/14/2022,0,15,-5,15,10,30,25,25,5,10,10,20,30,20
859	PSMT_export_2014-2025.csv	row 886	second copy	2022	63	63,WDCOOP,10297,KUEHL,MERLIN,19780126,04/21/2022,07:34,Galva,A,15,N,Y,J CLARK,OTO-5531,01/14/2022,5,-5,10,15,25,50,45,0,0,-5,0,30,20,30
860	PSMT_export_2014-2025.csv	row 887	second copy	2022	64	64,WDCOOP,10171,MEGGERS,KYLE,19580711,04/21/2022,07:44,Galva,A,2,N,Y,T ROOS,OTO-5531,01/14/2022,5,10,0,15,30,35,45,15,-10,15,25,45,65,35
861	PSMT_export_2014-2025.csv	row 888	second copy	2022	65	65,WDCOOP,10359,MOHR,LEON,19940807,04/21/2022,07:46,Galva,B,15,N,Y,T ROOS,OTO-5531,01/14/2022,10,5,-5,15,10,15,10,10,10,5,15,15,15,15
862	PSMT_export_2014-2025.csv	row 889	second copy	2022	66	66,WDCOOP,10290,NEUMANN,LUIS,19770516,04/21/2022,07:56,Galva,A,4,Y,Y,M DAHL,OTO-5531,01/14/2022,15,0,10,25,25,35,25,15,-5,0,10,15,60,60
863	PSMT_export_2014-2025.csv	row 890	second copy	2022	67	67,WDCOOP,10175,OTTING,KEVIN,19790204,04/21/2022,08:02,Galva,A,14,Y,Y,M DAHL,OTO-5531,01/14/2022,-10,-5,0,25,10,20,35,0,0,0,20,30,20,20
864	PSMT_export_2014-2025.csv	row 891	second copy	2022	68	68,WDCOOP,10075,SIEVERS,ALAN,19670904,04/21/2022,08:04,Galva,A,0,Y,Y,J CLARK,OTO-5531,01/14/2022,5,0,5,20,30,45,10,20,10,15,20,30,55,40
865	PSMT_export_2014-2025.csv	row 892	second copy	2022	69	69,WDCOOP,10193,STRUCK,RONALD,19811124,04/21/2022,08:12,Galva,A,4,Y,Y,T ROOS,OTO-5531,01/14/2022,0,5,0,10,15,15,30,15,10,-5,10,10,35,30
866	PSMT_export_2014-2025.csv	row 893	second copy	2022	70	70,WDCOOP,10029,TEUT,TODD,19590422,04/21/2022,08:18,Galva,A,1,Y,Y,J CLARK,OTO-5531,01/14/2022,5,0,10,25,45,70,70,25,5,5,40,15,70,60
867	PSMT_export_2014-2025.csv	row 894	second copy	2022	71	71,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/21/2022,08:22,Galva,A,2,N,Y,J CLARK,OTO-5531,01/14/2022,0,0,15,10,25,45,50,15,10,10,35,35,35,25
868	PSMT_export_2014-2025.csv	row 895	second copy	2022	72	72,WDCOOP,10019,UMLAND,RYAN,19650403,04/21/2022,08:29,Galva,A,15,N,Y,T ROOS,OTO-5531,01/14/2022,10,15,5,25,25,35,25,20,5,10,30,35,50,60
869	PSMT_export_2014-2025.csv	row 896	second copy	2022	73	73,WDCOOP,10162,VEGA,JUAN,19851212,04/21/2022,08:34,Galva,A,14,Y,Y,J CLARK,OTO-5531,01/14/2022,10,10,10,10,20,30,25,5,0,10,5,30,10,15
870	PSMT_export_2014-2025.csv	row 897	second copy	2022	74	74,WDCOOP,10191,VOLLMAR,JASON,19880314,04/21/2022,08:44,Galva,A,1,Y,Y,T ROOS,OTO-5531,01/14/2022,0,10,0,5,15,25,10,5,-5,-5,15,10,30,30
871	PSMT_export_2014-2025.csv	row 898	second copy	2022	75	75,WDCOOP,10344,VOSS,RANDY,19940407,04/21/2022,08:47,Galva,B,14,N,Y,M DAHL,OTO-5531,01/14/2022,5,0,-5,5,5,25,30,5,5,-5,5,10,20,15
872	PSMT_export_2014-2025.csv	row 899	second copy	2022	76	76,WDCOOP,10130,WESSEL,KENNETH,19691013,04/21/2022,08:56,Galva,A,3,Y,Y,M DAHL,OTO-5531,01/14/2022,-5,-5,15,25,5,40,50,10,5,5,15,30,45,50
873	PSMT_export_2014-2025.csv	row 900	second copy	2022	77	77,WDCOOP,10354,ZOBEL,KEVIN,19830108,04/21/2022,09:01,Galva,B,14,N,Y,J CLARK,OTO-5531,01/14/2022,0,5,5,20,25,20,25,5,10,0,10,15,15,10
874	PSMT_export_2014-2025.csv	row 901	loaded	2022	78	78,WDCOOP,10166,BUBKE,RUSSELL,19720602,05/02/2022,06:40,Cushing,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,5,0,0,15,30,50,50,10,5,5,25,30,60,55
875	PSMT_export_2014-2025.csv	row 902	loaded	2022	79	79,WDCOOP,10211,CARSTENS,LARRY,19860625,05/02/2022,06:47,Cushing,A,15,Y,Y,J CLARK,OTO-5531,01/14/2022,5,5,-5,5,25,25,10,10,10,5,10,20,20,5
876	PSMT_export_2014-2025.csv	row 903	loaded	2022	80	80,WDCOOP,10085,DOSE,BRUCE,19700925,05/02/2022,06:52,Cushing,A,1,Y,Y,J CLARK,OTO-5531,01/14/2022,15,0,-5,15,20,25,30,-10,30,10,20,30,50,70
877	PSMT_export_2014-2025.csv	row 904	loaded	2022	81	81,WDCOOP,10356,LAHR,KEVIN,19820515,05/02/2022,07:02,Cushing,B,2,Y,Y,M DAHL,OTO-5531,01/14/2022,15,-5,5,-5,10,5,10,20,15,15,20,10,15,0
878	PSMT_export_2014-2025.csv	row 905	loaded	2022	82	82,WDCOOP,10350,LEINEN,JESSICA,19700218,05/02/2022,07:07,Cushing,B,15,Y,Y,T ROOS,OTO-5531,01/14/2022,-10,0,-5,10,20,35,35,20,5,0,25,10,50,55
879	PSMT_export_2014-2025.csv	row 906	loaded	2022	83	83,WDCOOP,10056,LENZ,JULIE,19640502,05/02/2022,07:12,Cushing,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,15,-5,10,40,20,50,45,15,-5,5,20,25,40,55
880	PSMT_export_2014-2025.csv	row 907	loaded	2022	84	84,WDCOOP,10035,MURPHY,DYLAN,19650624,05/02/2022,07:18,Cushing,A,14,Y,Y,M DAHL,OTO-5531,01/14/2022,0,-5,5,10,35,55,70,5,5,15,5,35,55,30
881	PSMT_export_2014-2025.csv	row 908	loaded	2022	85	85,WDCOOP,10200,NEPPL,DOUG,19810517,05/02/2022,07:24,Cushing,A,14,Y,Y,T ROOS,OTO-5531,01/14/2022,5,5,0,25,5,45,20,10,5,5,10,20,15,30
882	PSMT_export_2014-2025.csv	row 909	loaded	2022	86	86,WDCOOP,10057,OHLENDORF,AMY,19630206,05/02/2022,07:31,Cushing,A,14,Y,Y,T ROOS,OTO-5531,01/14/2022,5,15,0,10,25,35,30,-10,0,5,30,30,65,60
883	PSMT_export_2014-2025.csv	row 910	loaded	2022	87	87,WDCOOP,10287,PETZOLD,BLAKE,19760211,05/02/2022,07:36,Cushing,A,14,Y,Y,T ROOS,OTO-5531,01/14/2022,-5,10,10,20,25,35,30,10,0,10,20,30,40,40
884	PSMT_export_2014-2025.csv	row 911	loaded	2022	88	88,WDCOOP,10170,PITHAN,TONY,19861111,05/02/2022,07:42,Cushing,A,15,Y,Y,M DAHL,OTO-5531,01/14/2022,0,5,-5,10,20,50,35,-10,0,-5,25,30,30,20
885	PSMT_export_2014-2025.csv	row 912	loaded	2022	89	89,WDCOOP,10173,REIMERS,CODY,19890122,05/02/2022,07:48,Cushing,A,4,N,Y,M DAHL,OTO-5531,01/14/2022,25,5,5,25,20,5,5,15,20,10,20,15,40,20
886	PSMT_export_2014-2025.csv	row 913	loaded	2022	90	90,WDCOOP,10172,WIEDERIN,JUAN,19720807,05/02/2022,07:55,Cushing,A,2,N,Y,M DAHL,OTO-5531,01/14/2022,15,-5,0,10,25,5,10,-10,15,-5,20,15,30,45
887	PSMT_export_2014-2025.csv	row 914	loaded	2022	91	91,WDCOOP,10206,WULF,LARRY,19781016,05/02/2022,08:00,Cushing,A,15,Y,Y,M DAHL,OTO-5531,01/14/2022,10,5,10,15,15,25,30,5,5,0,15,10,15,30
888	PSMT_export_2014-2025.csv	row 915	loaded	2022	92	92,WDCOOP,10119,LORENZEN,PAMELA,19751218,05/12/2022,06:40,Clinic,R,15,N,Y,M DAHL,GSI-18114,01/14/2022,5,-5,5,25,20,30,30,25,0,-10,15,20,30,50
889	PSMT_export_2014-2025.csv	row 916	loaded	2022	93	93,WDCOOP,10222,BUELT,STACY,19610808,05/13/2022,06:44,Ricketts,A,0,Y,Y,T ROOS,OTO-5531,01/14/2022,0,15,15,30,20,35,40,0,10,15,40,35,45,35
890	PSMT_export_2014-2025.csv	row 917	loaded	2022	94	94,WDCOOP,10223,CARSTENS,ANGELA,19600111,05/13/2022,06:49,Ricketts,A,2,N,Y,J CLARK,OTO-5531,01/14/2022,15,-5,10,35,35,45,45,5,5,10,25,35,45,35
891	PSMT_export_2014-2025.csv	row 918	loaded	2022	95	95,WDCOOP,10226,DETHLEFSEN,RUSSELL,19590606,05/13/2022,06:53,Ricketts,A,0,N,Y,M DAHL,OTO-5531,01/14/2022,15,10,5,20,30,50,40,5,15,5,20,30,70,65
892	PSMT_export_2014-2025.csv	row 919	loaded	2022	96	96,WDCOOP,10228,ELSE,RANDY,19610116,05/13/2022,06:58,Ricketts,A,4,N,Y,J CLARK,OTO-5531,01/14/2022,0,0,10,15,30,35,60,10,5,15,20,35,30,45
893	PSMT_export_2014-2025.csv	row 920	loaded	2022	97	97,WDCOOP,10229,GOETTSCH,ROSA,19700322,05/13/2022,07:06,Ricketts,A,4,Y,Y,M DAHL,OTO-5531,01/14/2022,5,20,5,25,20,25,35,10,10,5,25,35,35,30
894	PSMT_export_2014-2025.csv	row 921	loaded	2022	98	98,WDCOOP,10234,HAMANN,DUSTIN,19921030,05/13/2022,07:11,Ricketts,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,15,15,-5,15,20,30,30,15,0,10,30,30,20,25
895	PSMT_export_2014-2025.csv	row 922	loaded	2022	99	99,WDCOOP,10239,JEPSEN,DOUG,19660117,05/13/2022,07:17,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,15,-5,5,10,30,50,55,5,-10,10,10,25,25,5
896	PSMT_export_2014-2025.csv	row 923	loaded	2022	100	100,WDCOOP,10245,LUDWIG,DARRELL,19620313,05/13/2022,07:24,Ricketts,A,3,Y,Y,J CLARK,OTO-5531,01/14/2022,15,0,15,25,25,45,50,0,0,20,30,10,75,55
897	PSMT_export_2014-2025.csv	row 924	loaded	2022	101	101,WDCOOP,10250,MORALES,HECTOR,19830202,05/13/2022,07:32,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,20,5,5,10,20,35,20,5,0,5,20,30,30,5
898	PSMT_export_2014-2025.csv	row 925	loaded	2022	102	102,WDCOOP,10251,MORDHORST,GLENN,19640308,05/13/2022,07:37,Ricketts,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,-10,5,10,30,55,55,45,-5,10,5,20,20,30,10
899	PSMT_export_2014-2025.csv	row 926	loaded	2022	103	103,WDCOOP,10255,NISSEN,MELISSA,19790909,05/13/2022,07:44,Ricketts,A,1,Y,Y,M DAHL,OTO-5531,01/14/2022,0,15,10,35,20,40,40,10,5,5,10,15,35,55
900	PSMT_export_2014-2025.csv	row 927	loaded	2022	104	104,WDCOOP,10257,OTTO,LAVERN,19570716,05/13/2022,07:46,Ricketts,A,14,N,Y,M DAHL,OTO-5531,01/14/2022,20,10,15,20,40,45,30,10,20,15,15,25,45,30
901	PSMT_export_2014-2025.csv	row 928	loaded	2022	105	105,WDCOOP,10266,SCHELLE,GERALD,19900316,05/13/2022,07:56,Ricketts,A,15,Y,Y,M DAHL,OTO-5531,01/14/2022,10,5,0,15,10,15,20,10,25,0,10,0,40,20
902	PSMT_export_2014-2025.csv	row 929	loaded	2022	106	106,WDCOOP,10268,SIEVERS,JEFFREY,19630511,05/13/2022,08:01,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,10,15,15,20,45,40,45,15,15,0,10,50,45,70
903	PSMT_export_2014-2025.csv	row 930	loaded	2022	107	107,WDCOOP,10274,UNTIEDT,RONALD,19620610,05/13/2022,08:06,Ricketts,A,14,Y,Y,J CLARK,OTO-5531,01/14/2022,10,-5,10,25,30,40,25,15,0,0,25,40,75,55
904	PSMT_export_2014-2025.csv	row 931	loaded	2022	108	108,WDCOOP,10276,WESSEL,GLENN,19680916,05/13/2022,08:10,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,15,20,0,15,25,65,45,0,5,0,30,15,50,50
905	PSMT_export_2014-2025.csv	row 932	loaded	2022	109	109,WDCOOP,10219,ANDERSEN,CARLOS,19750320,05/18/2022,06:41,Kiron,A,1,N,Y,M DAHL,OTO-5531,01/14/2022,20,-5,-5,25,25,40,30,10,15,10,5,20,25,55
906	PSMT_export_2014-2025.csv	row 933	loaded	2022	110	110,WDCOOP,10224,CLAUSSEN,HANNAH,19880113,05/18/2022,06:50,Kiron,A,0,Y,Y,J CLARK,OTO-5531,01/14/2022,10,25,-10,25,10,20,35,15,10,5,0,20,40,30
907	PSMT_export_2014-2025.csv	row 934	loaded	2022	111	111,WDCOOP,10227,EKSTROM,BRITTANY,19790301,05/18/2022,06:53,Kiron,A,4,N,Y,J CLARK,OTO-5531,01/14/2022,20,5,-5,20,25,35,10,15,10,-10,10,25,30,25
908	PSMT_export_2014-2025.csv	row 935	loaded	2022	112	112,WDCOOP,10230,GOTTO,HECTOR,19740813,05/18/2022,07:00,Kiron,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,5,0,-5,25,15,30,30,-5,-10,0,15,25,50,40
909	PSMT_export_2014-2025.csv	row 936	loaded	2022	113	113,WDCOOP,10233,GRELL,CHAD,19610827,05/18/2022,07:05,Kiron,A,15,Y,Y,M DAHL,OTO-5531,01/14/2022,15,-5,15,25,15,35,50,25,15,15,30,20,55,60
910	PSMT_export_2014-2025.csv	row 937	loaded	2022	114	114,WDCOOP,10235,HARLOW,JASON,19651206,05/18/2022,07:14,Kiron,A,3,N,Y,J CLARK,OTO-5531,01/14/2022,-5,5,25,15,25,40,30,10,5,0,20,15,40,20
911	PSMT_export_2014-2025.csv	row 938	loaded	2022	115	115,WDCOOP,10236,HARLOW,LAVERN,19590702,05/18/2022,07:20,Kiron,A,4,N,Y,T ROOS,OTO-5531,01/14/2022,15,0,0,25,40,40,75,-5,-5,20,15,35,70,30
912	PSMT_export_2014-2025.csv	row 939	loaded	2022	116	116,WDCOOP,10238,JEPSEN,AMY,19661120,05/18/2022,07:25,Kiron,A,3,N,Y,M DAHL,OTO-5531,01/14/2022,-10,0,10,25,5,35,25,5,10,10,0,30,55,50
913	PSMT_export_2014-2025.csv	row 940	loaded	2022	117	117,WDCOOP,10244,LORENZEN,SHEILA,19641014,05/18/2022,07:30,Kiron,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,5,5,10,25,25,35,50,0,10,0,35,30,15,35
914	PSMT_export_2014-2025.csv	row 941	loaded	2022	118	118,WDCOOP,10247,MAHNKE,SHANE,19860719,05/18/2022,07:35,Kiron,A,3,Y,Y,T ROOS,OTO-5531,01/14/2022,10,0,0,5,10,30,50,0,0,0,5,20,25,35
915	PSMT_export_2014-2025.csv	row 942	loaded	2022	119	119,WDCOOP,10249,MEGGERS,DEREK,19740806,05/18/2022,07:42,Kiron,A,3,Y,Y,T ROOS,OTO-5531,01/14/2022,5,-10,5,25,20,50,50,0,0,5,15,25,25,50
916	PSMT_export_2014-2025.csv	row 943	loaded	2022	120	120,WDCOOP,10253,MORDHORST,JUAN,19580114,05/18/2022,07:48,Kiron,A,0,Y,Y,J CLARK,OTO-5531,01/14/2022,5,-5,5,40,40,50,60,10,5,10,40,35,45,40
917	PSMT_export_2014-2025.csv	row 944	loaded	2022	121	121,WDCOOP,10254,NAEVE,COLTON,19900630,05/18/2022,07:53,Kiron,A,1,N,Y,J CLARK,OTO-5531,01/14/2022,0,5,-10,15,5,30,40,10,5,10,20,20,25,0
918	PSMT_export_2014-2025.csv	row 945	loaded	2022	122	122,WDCOOP,10259,PETERSEN,DALE,19581123,05/18/2022,08:02,Kiron,A,3,N,Y,J CLARK,OTO-5531,01/14/2022,20,0,25,35,45,40,60,20,10,25,50,40,50,75
919	PSMT_export_2014-2025.csv	row 946	loaded	2022	123	123,WDCOOP,10260,PETERSEN,DALE,19870618,05/18/2022,08:07,Kiron,A,3,N,Y,T ROOS,OTO-5531,01/14/2022,15,10,-5,15,20,15,40,0,5,0,10,15,15,20
920	PSMT_export_2014-2025.csv	row 947	loaded	2022	124	124,WDCOOP,10261,REIMERS,LAVERN,19650612,05/18/2022,08:13,Kiron,A,4,N,Y,T ROOS,OTO-5531,01/14/2022,10,15,5,25,40,45,45,10,10,15,15,30,10,35
921	PSMT_export_2014-2025.csv	row 948	loaded	2022	125	125,WDCOOP,10263,RIESBERG,BRENT,19780808,05/18/2022,08:16,Kiron,A,1,Y,Y,J CLARK,OTO-5531,01/14/2022,-5,10,15,20,20,25,20,5,5,5,30,25,40,35
922	PSMT_export_2014-2025.csv	row 949	loaded	2022	126	126,WDCOOP,10269,STRUCK,GARY,19650104,05/18/2022,08:25,Kiron,A,15,Y,Y,T ROOS,OTO-5531,01/14/2022,-10,5,-5,10,20,25,55,5,10,5,35,40,-5,15
923	PSMT_export_2014-2025.csv	row 950	loaded	2022	127	127,WDCOOP,10273,UMLAND,NEIL,19771121,05/18/2022,08:30,Kiron,A,1,N,Y,T ROOS,OTO-5531,01/14/2022,0,-5,0,30,25,50,55,0,10,10,15,30,25,20
924	PSMT_export_2014-2025.csv	row 951	loaded	2022	128	128,WDCOOP,10275,VOLLMAR,DEBRA,19790528,05/18/2022,08:36,Kiron,A,1,Y,Y,J CLARK,OTO-5531,01/14/2022,10,5,0,15,25,10,15,0,10,5,30,5,10,15
925	PSMT_export_2014-2025.csv	row 952	loaded	2022	129	129,WDCOOP,10302,CONOVER,CRAIG,19780913,05/23/2022,06:42,Arthur,A,4,N,Y,J CLARK,OTO-5531,01/14/2022,10,30,5,20,15,30,30,15,15,10,30,20,40,35
926	PSMT_export_2014-2025.csv	row 953	loaded	2022	130	130,WDCOOP,10307,EHLERS,TONY,19710721,05/23/2022,06:48,Arthur,A,4,N,Y,J CLARK,OTO-5531,01/14/2022,25,5,5,25,25,40,30,15,15,5,25,35,50,60
927	PSMT_export_2014-2025.csv	row 954	loaded	2022	131	131,WDCOOP,10313,GOTTO,LARRY,19720808,05/23/2022,06:53,Arthur,A,4,N,Y,T ROOS,OTO-5531,01/14/2022,10,0,15,30,15,45,45,5,0,0,30,25,40,35
928	PSMT_export_2014-2025.csv	row 955	loaded	2022	132	132,WDCOOP,10315,HALLIGAN,WADE,19711103,05/23/2022,07:02,Arthur,A,3,Y,Y,M DAHL,OTO-5531,01/14/2022,0,5,20,25,30,5,30,-5,-5,15,20,15,15,25
929	PSMT_export_2014-2025.csv	row 956	loaded	2022	133	133,WDCOOP,10316,HAMANN,BRUCE,19740512,05/23/2022,07:07,Arthur,A,0,Y,Y,T ROOS,OTO-5531,01/14/2022,5,-10,5,20,20,45,50,-10,-5,5,15,40,55,30
930	PSMT_export_2014-2025.csv	row 957	loaded	2022	134	134,WDCOOP,10317,JENSEN,MEGAN,19860623,05/23/2022,07:11,Arthur,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,20,10,5,10,15,45,45,-5,15,10,5,25,30,35
931	PSMT_export_2014-2025.csv	row 958	loaded	2022	135	135,WDCOOP,10320,MORDHORST,TREVOR,19840826,05/23/2022,07:16,Arthur,A,4,Y,Y,T ROOS,OTO-5531,01/14/2022,30,25,0,10,25,25,10,5,-10,-5,15,25,50,45
932	PSMT_export_2014-2025.csv	row 959	loaded	2022	136	136,WDCOOP,10321,NEUMANN,SHANE,19591205,05/23/2022,07:26,Arthur,B,4,Y,Y,M DAHL,OTO-5531,01/14/2022,-10,0,5,25,40,40,50,15,0,-10,20,30,40,45
933	PSMT_export_2014-2025.csv	row 960	loaded	2022	137	137,WDCOOP,10322,NISSEN,KEVIN,19670315,05/23/2022,07:31,Arthur,A,4,N,Y,M DAHL,OTO-5531,01/14/2022,15,15,0,30,15,40,70,10,-10,5,15,35,20,35
934	PSMT_export_2014-2025.csv	row 961	loaded	2022	138	138,WDCOOP,10327,PICKETT,KRISTIN,19910211,05/23/2022,07:35,Arthur,A,14,N,Y,J CLARK,OTO-5531,01/14/2022,-10,10,10,10,5,35,45,5,15,10,5,10,15,5
935	PSMT_export_2014-2025.csv	row 962	loaded	2022	139	139,WDCOOP,10336,STRUCK,GARRETT,19910226,05/23/2022,07:43,Arthur,A,3,Y,Y,T ROOS,OTO-5531,01/14/2022,15,15,-5,15,15,35,40,5,-10,0,15,20,35,5
936	PSMT_export_2014-2025.csv	row 963	loaded	2022	140	140,WDCOOP,10338,TEUT,CODY,19590627,05/23/2022,07:46,Arthur,A,14,N,Y,T ROOS,OTO-5531,01/14/2022,-5,15,30,15,30,75,55,0,10,10,10,25,30,30
937	PSMT_export_2014-2025.csv	row 964	loaded	2022	141	141,WDCOOP,10340,UHL,RUSSELL,19570402,05/23/2022,07:55,Arthur,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,20,5,20,15,30,40,25,15,20,15,25,30,40,45
938	PSMT_export_2014-2025.csv	row 965	loaded	2022	142	142,WDCOOP,10298,BALDWIN,TODD,19740404,05/30/2022,06:40,Battle Creek,A,0,Y,Y,M DAHL,OTO-5531,01/14/2022,15,15,15,20,30,35,35,0,-5,-10,20,40,10,5
939	PSMT_export_2014-2025.csv	row 966	loaded	2022	143	143,WDCOOP,10300,BUELT,CRAIG,19830520,05/30/2022,06:49,Battle Creek,A,1,N,Y,J CLARK,OTO-5531,01/14/2022,5,10,0,15,20,15,5,10,5,5,25,10,40,25
940	PSMT_export_2014-2025.csv	row 967	loaded	2022	144	144,WDCOOP,10303,CONOVER,RYAN,19570319,05/30/2022,06:56,Battle Creek,A,4,Y,Y,J CLARK,OTO-5531,01/14/2022,10,0,10,35,25,55,65,10,5,25,30,35,55,35
941	PSMT_export_2014-2025.csv	row 968	loaded	2022	145	145,WDCOOP,10308,EISCHEID,GLENN,19670118,05/30/2022,07:00,Battle Creek,A,4,Y,Y,M DAHL,OTO-5531,01/14/2022,25,0,10,30,25,35,25,15,5,0,10,25,40,55
942	PSMT_export_2014-2025.csv	row 969	loaded	2022	146	146,WDCOOP,10309,FERRIS,RONALD,19590103,05/30/2022,07:05,Battle Creek,A,14,Y,Y,J CLARK,OTO-5531,01/14/2022,0,10,10,25,30,15,40,-5,-5,10,15,40,70,55
943	PSMT_export_2014-2025.csv	row 970	loaded	2022	147	147,WDCOOP,10323,NISSEN,LARRY,19670322,05/30/2022,07:13,Battle Creek,A,1,Y,Y,J CLARK,OTO-5531,01/14/2022,-5,5,0,25,35,45,50,20,5,0,20,30,60,45
944	PSMT_export_2014-2025.csv	row 971	loaded	2022	148	148,WDCOOP,10328,PITHAN,SHANE,19840708,05/30/2022,07:17,Battle Creek,A,2,Y,Y,J CLARK,OTO-5531,01/14/2022,-5,20,-5,15,25,10,30,0,-10,5,25,30,35,55
945	PSMT_export_2014-2025.csv	row 972	loaded	2022	149	149,WDCOOP,10339,TIGGES,NATHAN,19620726,05/30/2022,07:26,Battle Creek,A,3,Y,Y,J CLARK,OTO-5531,01/14/2022,5,5,15,25,50,65,45,-10,15,10,15,25,0,15
946	PSMT_export_2014-2025.csv	row 973	loaded	2022	150	150,WDCOOP,10342,VONNAHME,ERIC,19780613,05/30/2022,07:31,Battle Creek,A,0,Y,Y,M DAHL,OTO-5531,01/14/2022,10,5,0,15,5,20,35,5,5,15,10,15,60,55
947	PSMT_export_2014-2025.csv	row 974	loaded	2023	1	1,WDCOOP,10199,BOYSEN,TYLER,19930321,04/10/2023,06:41,Holstein,A,0,N,Y,J CLARK,OTO-5531,01/15/2023,25,10,10,10,20,40,15,0,15,10,25,30,-5,10
948	PSMT_export_2014-2025.csv	row 975	loaded	2023	2	2,WDCOOP,10096,CARSTENS,RANDY,19840923,04/10/2023,06:47,Holstein,A,14,Y,Y,M DAHL,OTO-5531,01/15/2023,5,-5,5,10,15,15,30,10,-10,0,15,35,15,15
949	PSMT_export_2014-2025.csv	row 976	loaded	2023	3	3,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/10/2023,06:54,Holstein,A,1,N,Y,J CLARK,OTO-5531,01/15/2023,15,-10,5,30,25,40,20,20,-5,10,25,20,10,25
950	PSMT_export_2014-2025.csv	row 977	loaded	2023	4	4,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/10/2023,06:59,Holstein,A,14,N,Y,M DAHL,OTO-5531,01/15/2023,15,5,0,30,30,35,50,0,30,10,25,25,40,50
951	PSMT_export_2014-2025.csv	row 978	loaded	2023	5	5,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/10/2023,07:05,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,-5,5,5,25,20,30,50,0,15,5,25,30,50,40
952	PSMT_export_2014-2025.csv	row 979	loaded	2023	6	6,WDCOOP,10078,EISCHEID,VERNON,19751026,04/10/2023,07:10,Holstein,A,2,Y,Y,M DAHL,OTO-5531,01/15/2023,15,10,10,35,15,45,25,20,5,20,15,25,5,20
953	PSMT_export_2014-2025.csv	row 980	loaded	2023	7	7,WDCOOP,10286,EVERS,CLINT,19800109,04/10/2023,07:16,Holstein,A,15,N,Y,J CLARK,OTO-5531,01/15/2023,15,5,-10,20,30,25,10,15,5,10,30,25,40,25
954	PSMT_export_2014-2025.csv	row 981	loaded	2023	8	8,WDCOOP,10185,EVERS,JULIE,19740801,04/10/2023,07:26,Holstein,A,2,N,Y,J CLARK,OTO-5531,01/15/2023,5,10,10,10,15,65,60,10,0,5,20,20,50,35
955	PSMT_export_2014-2025.csv	row 982	loaded	2023	9	9,WDCOOP,10285,GRELL,STEVEN,19880306,04/10/2023,07:32,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,5,10,0,15,5,-10,0,-5,10,-5,0,20,20,25
956	PSMT_export_2014-2025.csv	row 983	loaded	2023	10	10,WDCOOP,10362,HEIMAN,NEIL,19920407,04/10/2023,07:38,Holstein,B,16,N,Y,M DAHL,OTO-5531,01/15/2023,0,5,0,5,10,5,5,15,0,5,10,10,15,15
957	PSMT_export_2014-2025.csv	row 984	loaded	2023	11	11,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/10/2023,07:43,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,15,-5,10,15,30,30,35,5,10,5,20,40,40,25
958	PSMT_export_2014-2025.csv	row 985	loaded	2023	12	12,WDCOOP,10076,KOCK,TREVOR,19790327,04/10/2023,07:47,Holstein,A,14,N,Y,J CLARK,OTO-5531,01/15/2023,10,0,0,15,15,40,35,25,-10,-5,10,25,10,40
959	PSMT_export_2014-2025.csv	row 986	loaded	2023	13	13,WDCOOP,10367,LAHR,GLENN,19700623,04/10/2023,07:54,Holstein,B,4,Y,Y,M DAHL,OTO-5531,01/15/2023,0,10,5,25,30,50,30,5,10,-5,30,15,35,30
960	PSMT_export_2014-2025.csv	row 987	loaded	2023	14	14,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/10/2023,07:58,Holstein,A,0,N,Y,M DAHL,OTO-5531,01/15/2023,30,0,5,15,40,20,10,10,20,10,20,35,65,30
961	PSMT_export_2014-2025.csv	row 988	loaded	2023	15	15,WDCOOP,10361,LINDGREN,WADE,20030105,04/10/2023,08:05,Holstein,A,2,N,Y,M DAHL,OTO-5531,01/15/2023,5,5,0,0,5,10,0,15,10,-5,0,10,5,5
962	PSMT_export_2014-2025.csv	row 989	loaded	2023	16	16,WDCOOP,10045,MAHNKE,COREY,19670907,04/10/2023,08:14,Holstein,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,0,15,10,15,25,45,25,-5,15,-10,25,30,25,20
963	PSMT_export_2014-2025.csv	row 990	loaded	2023	17	17,WDCOOP,10363,MOHR,TRAVIS,19890404,04/10/2023,08:20,Holstein,B,24,Y,Y,J CLARK,OTO-5531,01/15/2023,10,5,0,10,15,35,35,10,5,0,10,5,45,40
964	PSMT_export_2014-2025.csv	row 991	loaded	2023	18	18,WDCOOP,10124,NEPPL,DUSTIN,19791201,04/10/2023,08:23,Holstein,A,0,Y,Y,J CLARK,OTO-5531,01/15/2023,30,5,0,15,10,45,25,10,5,0,15,25,25,15
965	PSMT_export_2014-2025.csv	row 992	loaded	2023	19	19,WDCOOP,10289,PICKETT,TODD,19791206,04/10/2023,08:29,Holstein,A,0,Y,Y,M DAHL,OTO-5531,01/15/2023,-5,10,5,25,20,15,15,0,0,5,15,25,30,20
966	PSMT_export_2014-2025.csv	row 993	loaded	2023	20	20,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/10/2023,08:37,Holstein,A,3,Y,Y,J CLARK,OTO-5531,01/15/2023,-10,5,0,25,20,35,30,5,-10,5,25,20,25,45
967	PSMT_export_2014-2025.csv	row 994	loaded	2023	21	21,WDCOOP,10196,REIMERS,JULIE,19870802,04/10/2023,08:43,Holstein,A,14,N,Y,J CLARK,OTO-5531,01/15/2023,-5,5,0,10,25,45,40,-10,10,5,10,15,20,30
968	PSMT_export_2014-2025.csv	row 995	loaded	2023	22	22,WDCOOP,10054,REYES,NEIL,19731124,04/10/2023,08:50,Holstein,A,2,N,Y,J CLARK,OTO-5531,01/15/2023,15,5,0,15,25,50,45,5,5,10,20,20,40,30
969	PSMT_export_2014-2025.csv	row 996	loaded	2023	23	23,WDCOOP,10052,ROHWER,JUAN,19590408,04/10/2023,08:56,Holstein,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,20,-5,20,35,30,40,40,10,5,5,30,10,45,35
970	PSMT_export_2014-2025.csv	row 997	loaded	2023	24	24,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/10/2023,08:59,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,10,0,0,35,15,30,35,10,10,10,40,55,60,50
971	PSMT_export_2014-2025.csv	row 998	loaded	2023	25	25,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/10/2023,09:07,Holstein,A,4,N,Y,J CLARK,OTO-5531,01/15/2023,5,10,20,30,25,45,55,-10,20,20,35,45,30,35
972	PSMT_export_2014-2025.csv	row 999	loaded	2023	26	26,WDCOOP,10163,THIESSEN,ROGER,19690518,04/10/2023,09:14,Holstein,A,0,N,Y,T ROOS,OTO-5531,01/15/2023,30,-5,15,20,15,35,35,25,5,0,25,30,65,50
973	PSMT_export_2014-2025.csv	row 1000	loaded	2023	27	27,WDCOOP,10348,UHL,GERALD,20020908,04/10/2023,09:20,Holstein,A,15,N,Y,T ROOS,OTO-5531,01/15/2023,10,5,-5,10,15,30,30,0,5,-5,10,5,10,15
974	PSMT_export_2014-2025.csv	row 1001	loaded	2023	28	28,WDCOOP,10183,UMLAND,RANDY,19630220,04/10/2023,09:25,Holstein,A,2,N,Y,J CLARK,OTO-5531,01/15/2023,5,5,10,20,20,30,55,5,20,5,35,25,45,50
975	PSMT_export_2014-2025.csv	row 1002	loaded	2023	29	29,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/10/2023,09:31,Holstein,A,4,Y,Y,M DAHL,OTO-5531,01/15/2023,5,30,15,35,15,40,30,5,10,20,20,40,15,15
976	PSMT_export_2014-2025.csv	row 1003	loaded	2023	30	30,WDCOOP,10353,YOST,CURTIS,19730529,04/10/2023,09:38,Holstein,A,3,Y,Y,T ROOS,OTO-5531,01/15/2023,15,5,5,25,35,50,40,5,-5,10,10,30,30,30
977	PSMT_export_2014-2025.csv	row 1004	loaded	2023	31	31,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/18/2023,06:42,Schleswig,A,1,N,Y,J CLARK,OTO-5531,01/15/2023,5,10,10,0,40,35,30,0,20,15,35,40,30,40
978	PSMT_export_2014-2025.csv	row 1005	loaded	2023	32	32,WDCOOP,10179,CASTILLO,LUIS,19810516,04/18/2023,06:47,Schleswig,A,2,Y,Y,M DAHL,OTO-5531,01/15/2023,5,25,5,20,10,30,20,20,20,10,20,20,40,50
979	PSMT_export_2014-2025.csv	row 1006	loaded	2023	33	33,WDCOOP,10148,CONOVER,HEATHER,19840427,04/18/2023,06:52,Schleswig,A,15,N,Y,J CLARK,OTO-5531,01/15/2023,-10,10,5,15,5,30,15,5,-10,10,5,20,35,40
980	PSMT_export_2014-2025.csv	row 1007	loaded	2023	34	34,WDCOOP,10027,DOYLE,MEGAN,19590911,04/18/2023,06:59,Schleswig,A,3,Y,Y,M DAHL,OTO-5531,01/15/2023,10,20,15,25,20,30,20,-10,-5,-5,15,25,65,15
981	PSMT_export_2014-2025.csv	row 1008	loaded	2023	35	35,WDCOOP,10140,EHLERS,JORGE,19611206,04/18/2023,07:05,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,10,10,0,35,15,40,20,-10,10,5,30,30,45,50
982	PSMT_export_2014-2025.csv	row 1009	loaded	2023	36	36,WDCOOP,10368,FLINK,GARRETT,19760214,04/18/2023,07:10,Schleswig,B,14,N,Y,J CLARK,OTO-5531,01/15/2023,5,5,0,10,20,25,20,5,5,5,20,15,35,40
983	PSMT_export_2014-2025.csv	row 1010	loaded	2023	37	37,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/18/2023,07:16,Schleswig,A,2,N,Y,J CLARK,OTO-5531,01/15/2023,0,0,0,30,15,30,35,10,0,10,10,30,50,35
984	PSMT_export_2014-2025.csv	row 1011	loaded	2023	38	38,WDCOOP,10014,GOSCH,VERNON,19591201,04/18/2023,07:22,Schleswig,A,1,Y,Y,T ROOS,OTO-5531,01/15/2023,0,5,5,25,50,75,75,0,0,40,70,90,45,999
985	PSMT_export_2014-2025.csv	row 1012	loaded	2023	39	39,WDCOOP,10113,HANSEN,NATHAN,19870726,04/18/2023,07:28,Schleswig,A,4,Y,Y,J CLARK,OTO-5531,01/15/2023,25,-5,0,20,25,30,40,0,5,10,15,0,15,25
986	PSMT_export_2014-2025.csv	row 1013	loaded	2023	40	40,WDCOOP,10215,HEIMAN,BRENT,19890327,04/18/2023,07:36,Schleswig,A,1,N,Y,J CLARK,OTO-5531,01/15/2023,10,5,5,5,20,30,30,15,5,5,20,20,30,10
987	PSMT_export_2014-2025.csv	row 1014	loaded	2023	41	41,WDCOOP,10141,IRLBECK,RONALD,19750723,04/18/2023,07:43,Schleswig,A,3,Y,Y,M DAHL,OTO-5531,01/15/2023,5,5,0,20,10,25,55,10,0,5,25,30,25,-5
988	PSMT_export_2014-2025.csv	row 1015	loaded	2023	42	42,WDCOOP,10084,KRUSE,SCOTT,19691020,04/18/2023,07:49,Schleswig,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,10,10,30,35,30,60,30,20,-10,5,40,45,40,20
989	PSMT_export_2014-2025.csv	row 1016	loaded	2023	43	43,WDCOOP,10138,LAHR,DENISE,19770723,04/18/2023,07:56,Schleswig,A,0,Y,Y,J CLARK,OTO-5531,01/15/2023,25,15,5,15,25,35,40,0,0,5,30,25,60,45
990	PSMT_export_2014-2025.csv	row 1017	loaded	2023	44	44,WDCOOP,10365,LENZ,TRAVIS,19850706,04/18/2023,07:59,Schleswig,B,15,Y,Y,T ROOS,OTO-5531,01/15/2023,5,5,5,20,10,35,35,5,10,5,10,15,20,20
991	PSMT_export_2014-2025.csv	row 1018	loaded	2023	45	45,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/18/2023,08:04,Schleswig,A,4,N,Y,J CLARK,OTO-5531,01/15/2023,15,-5,5,30,20,35,35,30,-5,-10,15,20,35,55
992	PSMT_export_2014-2025.csv	row 1019	loaded	2023	46	46,WDCOOP,10089,MORALES,KEVIN,19711021,04/18/2023,08:12,Schleswig,A,1,Y,Y,J CLARK,OTO-5531,01/15/2023,0,-10,-10,10,30,55,25,10,20,5,35,15,45,45
993	PSMT_export_2014-2025.csv	row 1020	loaded	2023	47	47,WDCOOP,10178,MORALES,LEON,19600111,04/18/2023,08:18,Schleswig,A,15,Y,Y,T ROOS,OTO-5531,01/15/2023,-5,20,5,20,40,10,35,10,-10,10,25,20,25,5
994	PSMT_export_2014-2025.csv	row 1021	loaded	2023	48	48,WDCOOP,10291,MUHLBAUER,JORGE,19970113,04/18/2023,08:22,Schleswig,A,4,Y,Y,M DAHL,OTO-5531,01/15/2023,0,-5,-5,15,10,25,25,-5,5,-5,5,0,-5,5
995	PSMT_export_2014-2025.csv	row 1022	loaded	2023	49	49,WDCOOP,10188,NAEVE,HANNAH,19740602,04/18/2023,08:30,Schleswig,A,3,N,Y,M DAHL,OTO-5531,01/15/2023,0,5,10,15,10,15,10,0,15,0,30,10,55,55
996	PSMT_export_2014-2025.csv	row 1023	loaded	2023	50	50,WDCOOP,10187,PUDENZ,DEBRA,19860421,04/18/2023,08:36,Schleswig,A,3,Y,Y,M DAHL,OTO-5531,01/15/2023,0,-10,-5,30,10,40,10,25,0,0,10,25,25,35
997	PSMT_export_2014-2025.csv	row 1024	loaded	2023	51	51,WDCOOP,10372,REIMERS,ERIC,19920607,04/18/2023,08:43,Schleswig,B,24,Y,Y,M DAHL,OTO-5531,01/15/2023,10,5,-5,10,10,20,15,5,5,0,10,10,20,25
998	PSMT_export_2014-2025.csv	row 1025	loaded	2023	52	52,WDCOOP,10352,RICKERS,JORGE,19830620,04/18/2023,08:46,Schleswig,A,4,N,Y,J CLARK,OTO-5531,01/15/2023,15,0,-5,5,15,35,30,0,0,5,15,25,20,35
999	PSMT_export_2014-2025.csv	row 1026	loaded	2023	53	53,WDCOOP,10046,RICKERS,LARRY,19590323,04/18/2023,08:56,Schleswig,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,0,20,10,50,25,35,55,-5,-10,5,25,45,50,55
1000	PSMT_export_2014-2025.csv	row 1027	loaded	2023	54	54,WDCOOP,10155,SCHAU,JASON,19860617,04/18/2023,09:01,Schleswig,A,4,Y,Y,T ROOS,OTO-5531,01/15/2023,5,15,5,30,5,35,15,-5,10,0,0,10,5,15
1001	PSMT_export_2014-2025.csv	row 1028	loaded	2023	55	55,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/18/2023,09:08,Schleswig,A,1,Y,Y,M DAHL,OTO-5531,01/15/2023,0,-10,15,35,15,35,50,15,5,5,30,30,45,60
1002	PSMT_export_2014-2025.csv	row 1029	loaded	2023	56	56,WDCOOP,10212,SEGEBART,CARLOS,19890328,04/18/2023,09:10,Schleswig,A,4,N,Y,M DAHL,OTO-5531,01/15/2023,10,5,0,20,10,10,25,15,15,0,10,20,25,25
1003	PSMT_export_2014-2025.csv	row 1030	loaded	2023	57	57,WDCOOP,10293,SIEVERS,STEVEN,19941209,04/18/2023,09:16,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,5,10,0,0,10,15,10,0,5,-5,15,5,20,25
1004	PSMT_export_2014-2025.csv	row 1031	loaded	2023	58	58,WDCOOP,10194,THIESSEN,AUSTIN,19800127,04/18/2023,09:23,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,25,20,0,20,25,20,25,20,10,0,20,25,0,5
1005	PSMT_export_2014-2025.csv	row 1032	loaded	2023	59	59,WDCOOP,10176,UMLAND,GARRETT,19910707,04/18/2023,09:29,Schleswig,A,3,N,Y,T ROOS,OTO-5531,01/15/2023,15,15,5,30,25,5,30,5,15,15,20,15,10,5
1006	PSMT_export_2014-2025.csv	row 1033	loaded	2023	60	60,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/18/2023,09:37,Schleswig,A,2,Y,Y,M DAHL,OTO-5531,01/15/2023,20,15,5,15,35,40,50,5,-5,20,15,30,20,10
1007	PSMT_export_2014-2025.csv	row 1034	loaded	2023	61	61,WDCOOP,10371,BOCKELMAN,CARLOS,19801105,04/25/2023,06:42,Galva,B,1,Y,Y,J CLARK,OTO-5531,01/15/2023,15,10,0,10,15,30,35,10,10,0,15,10,20,15
1008	PSMT_export_2014-2025.csv	row 1035	loaded	2023	62	62,WDCOOP,10064,BUELT,PAMELA,19761107,04/25/2023,06:48,Galva,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,10,20,5,20,25,45,55,5,5,5,20,35,30,35
1009	PSMT_export_2014-2025.csv	row 1036	loaded	2023	63	63,WDCOOP,10288,DOSE,KENNETH,19811208,04/25/2023,06:54,Galva,A,2,Y,Y,M DAHL,OTO-5531,01/15/2023,10,10,0,20,10,25,30,10,10,-5,15,10,35,25
1010	PSMT_export_2014-2025.csv	row 1037	loaded	2023	64	64,WDCOOP,10061,EHLERS,MERLIN,19660814,04/25/2023,07:01,Galva,A,2,Y,Y,M DAHL,OTO-5531,01/15/2023,20,0,0,35,30,40,65,10,5,20,30,25,50,55
1011	PSMT_export_2014-2025.csv	row 1038	loaded	2023	65	65,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/25/2023,07:04,Galva,A,2,N,Y,J CLARK,OTO-5531,01/15/2023,5,10,0,5,25,10,20,20,10,5,5,10,10,15
1012	PSMT_export_2014-2025.csv	row 1039	loaded	2023	66	66,WDCOOP,10152,IRLBECK,SHANE,19880917,04/25/2023,07:10,Galva,A,15,N,Y,J CLARK,OTO-5531,01/15/2023,15,20,5,15,40,20,45,-10,10,0,30,15,20,15
1013	PSMT_export_2014-2025.csv	row 1040	loaded	2023	67	67,WDCOOP,10288,JOCHIMSEN,TODD,19780723,04/25/2023,07:16,Galva,A,0,Y,Y,M DAHL,OTO-5531,01/15/2023,10,5,10,15,20,20,25,10,5,0,10,25,5,10
1014	PSMT_export_2014-2025.csv	row 1041	loaded	2023	68	68,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/25/2023,07:22,Galva,A,2,N,Y,T ROOS,OTO-5531,01/15/2023,0,15,-5,15,10,35,20,20,5,10,10,20,35,20
1015	PSMT_export_2014-2025.csv	row 1042	loaded	2023	69	69,WDCOOP,10297,KUEHL,MERLIN,19780126,04/25/2023,07:32,Galva,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,0,-10,10,10,25,55,40,5,-5,-5,0,30,25,35
1016	PSMT_export_2014-2025.csv	row 1043	loaded	2023	70	70,WDCOOP,10171,MEGGERS,KYLE,19580711,04/25/2023,07:34,Galva,A,14,Y,Y,J CLARK,OTO-5531,01/15/2023,5,10,0,15,35,40,50,15,-10,15,25,40,70,40
1017	PSMT_export_2014-2025.csv	row 1044	loaded	2023	71	71,WDCOOP,10359,MOHR,LEON,19940807,04/25/2023,07:40,Galva,A,1,Y,Y,T ROOS,OTO-5531,01/15/2023,10,5,-5,20,10,10,10,10,10,10,15,15,20,20
1018	PSMT_export_2014-2025.csv	row 1045	loaded	2023	72	72,WDCOOP,10290,NEUMANN,LUIS,19770516,04/25/2023,07:48,Galva,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,15,5,5,25,25,35,30,10,-5,0,10,25,65,60
1019	PSMT_export_2014-2025.csv	row 1046	loaded	2023	73	73,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/25/2023,07:54,Galva,A,2,N,Y,J CLARK,OTO-5531,01/15/2023,20,-5,15,20,30,55,50,0,15,20,10,15,70,60
1020	PSMT_export_2014-2025.csv	row 1047	loaded	2023	74	74,WDCOOP,10075,SIEVERS,ALAN,19670904,04/25/2023,07:59,Galva,A,2,Y,Y,T ROOS,OTO-5531,01/15/2023,5,-5,5,25,30,40,15,15,5,15,20,35,50,40
1021	PSMT_export_2014-2025.csv	row 1048	loaded	2023	75	75,WDCOOP,10193,STRUCK,RONALD,19811124,04/25/2023,08:05,Galva,A,14,Y,Y,J CLARK,OTO-5531,01/15/2023,5,0,0,10,20,10,25,15,5,-5,10,10,40,25
1022	PSMT_export_2014-2025.csv	row 1049	loaded	2023	76	76,WDCOOP,10029,TEUT,TODD,19590422,04/25/2023,08:14,Galva,A,0,N,Y,T ROOS,OTO-5531,01/15/2023,5,5,10,25,45,75,75,25,5,5,40,25,70,65
1023	PSMT_export_2014-2025.csv	row 1050	loaded	2023	77	77,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/25/2023,08:19,Galva,A,3,N,Y,T ROOS,OTO-5531,01/15/2023,0,5,15,10,35,50,55,20,10,10,35,35,35,30
1024	PSMT_export_2014-2025.csv	row 1051	loaded	2023	78	78,WDCOOP,10019,UMLAND,RYAN,19650403,04/25/2023,08:26,Galva,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,15,10,5,25,25,30,20,25,10,10,35,40,50,60
1025	PSMT_export_2014-2025.csv	row 1052	loaded	2023	79	79,WDCOOP,10162,VEGA,JUAN,19851212,04/25/2023,08:29,Galva,A,1,Y,Y,J CLARK,OTO-5531,01/15/2023,5,10,10,10,20,35,20,0,-5,10,10,30,15,15
1026	PSMT_export_2014-2025.csv	row 1053	loaded	2023	80	80,WDCOOP,10191,VOLLMAR,JASON,19880314,04/25/2023,08:34,Galva,A,0,N,Y,M DAHL,OTO-5531,01/15/2023,0,10,0,5,15,25,15,5,-5,-5,15,15,35,25
1027	PSMT_export_2014-2025.csv	row 1054	loaded	2023	81	81,WDCOOP,10130,WESSEL,KENNETH,19691013,04/25/2023,08:40,Galva,A,2,Y,Y,T ROOS,OTO-5531,01/15/2023,-5,0,15,25,5,45,55,15,5,5,15,30,45,50
1028	PSMT_export_2014-2025.csv	row 1055	loaded	2023	82	82,WDCOOP,10296,WULF,DOUG,19930116,04/25/2023,08:50,Galva,A,3,N,Y,T ROOS,OTO-5531,01/15/2023,15,5,-5,10,5,25,30,10,5,-5,10,20,20,30
1029	PSMT_export_2014-2025.csv	row 1056	loaded	2023	83	83,WDCOOP,10354,ZOBEL,KEVIN,19830108,04/25/2023,08:53,Galva,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,0,5,5,20,30,15,30,5,10,0,10,20,15,5
1030	PSMT_export_2014-2025.csv	row 1057	loaded	2023	84	84,WDCOOP,10373,BENGTSON,DUANE,19710827,05/02/2023,06:44,Cushing,B,14,N,Y,J CLARK,OTO-5531,01/15/2023,15,10,10,20,25,55,55,0,10,20,30,25,35,35
1031	PSMT_export_2014-2025.csv	row 1058	loaded	2023	85	85,WDCOOP,10166,BUBKE,RUSSELL,19720602,05/02/2023,06:49,Cushing,A,15,N,Y,T ROOS,OTO-5531,01/15/2023,5,0,0,15,30,50,55,10,5,5,25,30,55,60
1032	PSMT_export_2014-2025.csv	row 1059	loaded	2023	86	86,WDCOOP,10211,CARSTENS,LARRY,19860625,05/02/2023,06:55,Cushing,A,3,Y,Y,T ROOS,OTO-5531,01/15/2023,5,0,-5,5,25,25,5,10,15,5,10,20,15,5
1033	PSMT_export_2014-2025.csv	row 1060	loaded	2023	87	87,WDCOOP,10085,DOSE,BRUCE,19700925,05/02/2023,07:02,Cushing,A,1,Y,Y,J CLARK,OTO-5531,01/15/2023,15,5,-5,15,20,25,25,-10,30,10,20,30,50,70
1034	PSMT_export_2014-2025.csv	row 1061	loaded	2023	88	88,WDCOOP,10093,GOTTO,TONY,19830805,05/02/2023,07:05,Cushing,A,15,N,Y,M DAHL,OTO-5531,01/15/2023,0,-10,-5,15,40,20,10,15,0,5,25,5,10,15
1035	PSMT_export_2014-2025.csv	row 1062	loaded	2023	89	89,WDCOOP,10369,KOCK,RANDY,19851204,05/02/2023,07:12,Cushing,B,16,N,Y,T ROOS,OTO-5531,01/15/2023,10,10,0,15,10,20,20,0,10,0,15,15,25,20
1036	PSMT_export_2014-2025.csv	row 1063	loaded	2023	90	90,WDCOOP,10356,LAHR,KEVIN,19820515,05/02/2023,07:18,Cushing,A,4,Y,Y,J CLARK,OTO-5531,01/15/2023,20,-5,5,-5,15,10,15,20,15,15,20,10,20,-5
1037	PSMT_export_2014-2025.csv	row 1064	loaded	2023	91	91,WDCOOP,10350,LEINEN,JESSICA,19700218,05/02/2023,07:23,Cushing,A,2,Y,Y,M DAHL,OTO-5531,01/15/2023,-10,-5,-5,10,20,35,35,25,0,5,25,10,50,55
1038	PSMT_export_2014-2025.csv	row 1065	loaded	2023	92	92,WDCOOP,10056,LENZ,JULIE,19640502,05/02/2023,07:31,Cushing,A,0,N,Y,J CLARK,OTO-5531,01/15/2023,15,-10,10,40,20,50,45,15,-10,5,15,25,45,55
1039	PSMT_export_2014-2025.csv	row 1066	loaded	2023	93	93,WDCOOP,10035,MURPHY,DYLAN,19650624,05/02/2023,07:34,Cushing,A,3,N,Y,J CLARK,OTO-5531,01/15/2023,5,-10,5,10,30,60,70,0,5,15,5,40,60,30
1040	PSMT_export_2014-2025.csv	row 1067	loaded	2023	94	94,WDCOOP,10200,NEPPL,DOUG,19810517,05/02/2023,07:44,Cushing,A,3,Y,Y,T ROOS,OTO-5531,01/15/2023,0,5,0,30,5,45,20,10,5,5,10,20,10,30
1041	PSMT_export_2014-2025.csv	row 1068	loaded	2023	95	95,WDCOOP,10057,OHLENDORF,AMY,19630206,05/02/2023,07:47,Cushing,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,5,15,5,10,25,35,30,-10,5,5,30,30,70,65
1042	PSMT_export_2014-2025.csv	row 1069	loaded	2023	96	96,WDCOOP,10287,PETZOLD,BLAKE,19760211,05/02/2023,07:55,Cushing,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,-5,10,10,15,25,40,30,5,0,10,25,30,45,45
1043	PSMT_export_2014-2025.csv	row 1070	loaded	2023	97	97,WDCOOP,10170,PITHAN,TONY,19861111,05/02/2023,07:59,Cushing,A,14,Y,Y,T ROOS,OTO-5531,01/15/2023,-5,10,-5,10,20,45,40,-10,0,-5,20,25,25,15
1044	PSMT_export_2014-2025.csv	row 1071	loaded	2023	98	98,WDCOOP,10173,REIMERS,CODY,19890122,05/02/2023,08:08,Cushing,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,25,10,5,25,20,10,0,10,15,10,20,15,35,25
1045	PSMT_export_2014-2025.csv	row 1072	loaded	2023	99	99,WDCOOP,10172,WIEDERIN,JUAN,19720807,05/02/2023,08:10,Cushing,A,3,Y,Y,J CLARK,OTO-5531,01/15/2023,15,-5,5,10,25,0,10,-10,10,0,25,15,35,40
1046	PSMT_export_2014-2025.csv	row 1073	loaded	2023	100	100,WDCOOP,10280,WULF,BLAKE,19880711,05/02/2023,08:17,Cushing,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,5,5,-5,10,10,35,35,5,0,0,20,15,30,35
1047	PSMT_export_2014-2025.csv	row 1074	loaded	2023	101	101,WDCOOP,10206,WULF,LARRY,19781016,05/02/2023,08:24,Cushing,A,0,N,Y,T ROOS,OTO-5531,01/15/2023,10,0,10,20,20,20,30,10,5,0,15,10,15,35
1048	PSMT_export_2014-2025.csv	row 1075	loaded	2023	102	102,WDCOOP,10222,BUELT,STACY,19610808,05/15/2023,06:40,Ricketts,A,2,N,Y,M DAHL,OTO-5531,01/15/2023,0,15,15,30,25,40,40,-5,10,15,40,25,45,40
1049	PSMT_export_2014-2025.csv	row 1076	loaded	2023	103	103,WDCOOP,10223,CARSTENS,ANGELA,19600111,05/15/2023,06:50,Ricketts,A,0,Y,Y,J CLARK,OTO-5531,01/15/2023,10,-5,10,30,30,45,40,5,5,15,25,45,45,35
1050	PSMT_export_2014-2025.csv	row 1077	loaded	2023	104	104,WDCOOP,10229,GOETTSCH,ROSA,19700322,05/15/2023,06:56,Ricketts,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,10,15,5,20,20,25,30,5,10,5,20,35,30,25
1051	PSMT_export_2014-2025.csv	row 1078	loaded	2023	105	105,WDCOOP,10234,HAMANN,DUSTIN,19921030,05/15/2023,07:01,Ricketts,A,3,Y,Y,J CLARK,OTO-5531,01/15/2023,20,15,-5,15,20,35,30,10,0,10,30,30,25,20
1052	PSMT_export_2014-2025.csv	row 1079	loaded	2023	106	106,WDCOOP,10239,JEPSEN,DOUG,19660117,05/15/2023,07:04,Ricketts,A,14,Y,Y,M DAHL,OTO-5531,01/15/2023,15,-5,5,15,30,55,50,0,-10,10,10,25,20,0
1053	PSMT_export_2014-2025.csv	row 1080	loaded	2023	107	107,WDCOOP,10245,LUDWIG,DARRELL,19620313,05/15/2023,07:13,Ricketts,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,10,-5,15,25,25,40,50,0,5,20,30,15,75,60
1054	PSMT_export_2014-2025.csv	row 1081	loaded	2023	108	108,WDCOOP,10250,MORALES,HECTOR,19830202,05/15/2023,07:17,Ricketts,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,20,0,5,10,15,40,20,5,-5,5,20,35,35,5
1055	PSMT_export_2014-2025.csv	row 1082	loaded	2023	109	109,WDCOOP,10251,MORDHORST,GLENN,19640308,05/15/2023,07:22,Ricketts,A,0,Y,Y,T ROOS,OTO-5531,01/15/2023,-10,5,10,30,55,60,45,-5,10,5,20,20,30,15
1056	PSMT_export_2014-2025.csv	row 1083	loaded	2023	110	110,WDCOOP,10255,NISSEN,MELISSA,19790909,05/15/2023,07:32,Ricketts,A,0,Y,Y,J CLARK,OTO-5531,01/15/2023,0,15,10,35,20,35,45,10,5,5,10,15,40,55
1057	PSMT_export_2014-2025.csv	row 1084	loaded	2023	111	111,WDCOOP,10257,OTTO,LAVERN,19570716,05/15/2023,07:35,Ricketts,A,1,Y,Y,M DAHL,OTO-5531,01/15/2023,20,15,15,20,40,40,35,5,25,15,10,25,50,35
1058	PSMT_export_2014-2025.csv	row 1085	loaded	2023	112	112,WDCOOP,10266,SCHELLE,GERALD,19900316,05/15/2023,07:41,Ricketts,A,1,Y,Y,M DAHL,OTO-5531,01/15/2023,10,10,0,15,10,20,15,10,25,0,10,0,45,25
1059	PSMT_export_2014-2025.csv	row 1086	loaded	2023	113	113,WDCOOP,10268,SIEVERS,JEFFREY,19630511,05/15/2023,07:47,Ricketts,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,15,20,15,20,45,40,40,20,15,5,10,50,45,70
1060	PSMT_export_2014-2025.csv	row 1087	loaded	2023	114	114,WDCOOP,10270,THIESSEN,RUSSELL,19640326,05/15/2023,07:53,Ricketts,A,4,Y,Y,J CLARK,OTO-5531,01/15/2023,15,15,20,15,30,65,45,-5,25,5,20,25,35,25
1061	PSMT_export_2014-2025.csv	row 1088	loaded	2023	115	115,WDCOOP,10274,UNTIEDT,RONALD,19620610,05/15/2023,07:58,Ricketts,A,3,Y,Y,J CLARK,OTO-5531,01/15/2023,15,0,10,20,30,40,30,10,-5,0,25,35,70,60
1062	PSMT_export_2014-2025.csv	row 1089	loaded	2023	116	116,WDCOOP,10276,WESSEL,GLENN,19680916,05/15/2023,08:05,Ricketts,A,4,Y,Y,J CLARK,OTO-5531,01/15/2023,15,25,0,15,30,70,45,-5,5,0,30,25,55,50
1063	PSMT_export_2014-2025.csv	row 1090	loaded	2023	117	117,WDCOOP,10219,ANDERSEN,CARLOS,19750320,05/17/2023,06:44,Kiron,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,20,-10,0,25,25,40,30,10,15,10,10,25,30,60
1064	PSMT_export_2014-2025.csv	row 1091	loaded	2023	118	118,WDCOOP,10224,CLAUSSEN,HANNAH,19880113,05/17/2023,06:46,Kiron,A,14,Y,Y,M DAHL,OTO-5531,01/15/2023,5,25,-10,25,15,25,30,15,10,5,0,20,45,30
1065	PSMT_export_2014-2025.csv	row 1092	loaded	2023	119	119,WDCOOP,10227,EKSTROM,BRITTANY,19790301,05/17/2023,06:56,Kiron,A,1,N,Y,T ROOS,OTO-5531,01/15/2023,25,0,-10,20,25,35,15,15,10,-10,10,30,25,25
1066	PSMT_export_2014-2025.csv	row 1093	loaded	2023	120	120,WDCOOP,10230,GOTTO,HECTOR,19740813,05/17/2023,06:58,Kiron,A,14,Y,Y,J CLARK,OTO-5531,01/15/2023,5,5,0,30,15,30,30,-5,-10,0,15,25,45,40
1067	PSMT_export_2014-2025.csv	row 1094	loaded	2023	121	121,WDCOOP,10233,GRELL,CHAD,19610827,05/17/2023,07:06,Kiron,A,4,N,Y,J CLARK,OTO-5531,01/15/2023,15,-5,15,25,15,40,55,25,15,20,30,25,60,60
1068	PSMT_export_2014-2025.csv	row 1095	loaded	2023	122	122,WDCOOP,10235,HARLOW,JASON,19651206,05/17/2023,07:11,Kiron,A,1,Y,Y,T ROOS,OTO-5531,01/15/2023,-5,10,25,15,30,45,30,15,0,0,20,15,40,25
1069	PSMT_export_2014-2025.csv	row 1096	loaded	2023	123	123,WDCOOP,10236,HARLOW,LAVERN,19590702,05/17/2023,07:18,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,15,5,0,20,35,35,75,-10,-5,20,20,35,70,30
1070	PSMT_export_2014-2025.csv	row 1097	loaded	2023	124	124,WDCOOP,10238,JEPSEN,AMY,19661120,05/17/2023,07:25,Kiron,A,1,Y,Y,J CLARK,OTO-5531,01/15/2023,-10,0,10,25,5,35,30,10,10,10,0,40,50,55
1071	PSMT_export_2014-2025.csv	row 1098	loaded	2023	125	125,WDCOOP,10244,LORENZEN,SHEILA,19641014,05/17/2023,07:31,Kiron,A,4,N,Y,M DAHL,OTO-5531,01/15/2023,10,5,10,35,30,40,45,0,5,0,35,30,20,35
1072	PSMT_export_2014-2025.csv	row 1099	loaded	2023	126	126,WDCOOP,10247,MAHNKE,SHANE,19860719,05/17/2023,07:34,Kiron,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,5,0,0,5,10,30,50,0,-5,0,0,20,25,30
1073	PSMT_export_2014-2025.csv	row 1100	loaded	2023	127	127,WDCOOP,10249,MEGGERS,DEREK,19740806,05/17/2023,07:42,Kiron,A,14,Y,Y,T ROOS,OTO-5531,01/15/2023,0,-10,5,30,20,50,50,0,-5,5,15,25,20,55
1074	PSMT_export_2014-2025.csv	row 1101	loaded	2023	128	128,WDCOOP,10253,MORDHORST,JUAN,19580114,05/17/2023,07:46,Kiron,A,2,Y,Y,T ROOS,OTO-5531,01/15/2023,5,-10,5,40,40,50,65,10,0,10,35,35,45,45
1075	PSMT_export_2014-2025.csv	row 1102	loaded	2023	129	129,WDCOOP,10254,NAEVE,COLTON,19900630,05/17/2023,07:52,Kiron,A,2,Y,Y,T ROOS,OTO-5531,01/15/2023,0,5,-10,15,15,35,40,10,5,10,20,20,25,0
1076	PSMT_export_2014-2025.csv	row 1103	loaded	2023	130	130,WDCOOP,10259,PETERSEN,DALE,19581123,05/17/2023,07:58,Kiron,A,15,N,Y,M DAHL,OTO-5531,01/15/2023,15,5,25,35,50,40,65,15,5,25,50,40,55,75
1077	PSMT_export_2014-2025.csv	row 1104	loaded	2023	131	131,WDCOOP,10260,PETERSEN,DALE,19870618,05/17/2023,08:08,Kiron,A,3,N,Y,J CLARK,OTO-5531,01/15/2023,15,15,-5,10,20,10,40,0,5,0,10,15,15,15
1078	PSMT_export_2014-2025.csv	row 1105	loaded	2023	132	132,WDCOOP,10261,REIMERS,LAVERN,19650612,05/17/2023,08:11,Kiron,A,0,Y,Y,M DAHL,OTO-5531,01/15/2023,15,15,5,25,40,45,50,5,5,15,15,30,5,35
1079	PSMT_export_2014-2025.csv	row 1106	loaded	2023	133	133,WDCOOP,10263,RIESBERG,BRENT,19780808,05/17/2023,08:18,Kiron,A,3,N,Y,M DAHL,OTO-5531,01/15/2023,0,10,15,20,20,30,15,5,10,5,35,25,45,40
1080	PSMT_export_2014-2025.csv	row 1107	loaded	2023	134	134,WDCOOP,10269,STRUCK,GARY,19650104,05/17/2023,08:25,Kiron,A,3,Y,Y,J CLARK,OTO-5531,01/15/2023,-10,0,-5,15,25,20,55,5,10,5,35,45,-5,15
1081	PSMT_export_2014-2025.csv	row 1108	loaded	2023	135	135,WDCOOP,10273,UMLAND,NEIL,19771121,05/17/2023,08:28,Kiron,A,3,Y,Y,M DAHL,OTO-5531,01/15/2023,-5,-5,0,35,30,50,50,0,10,15,15,30,25,25
1082	PSMT_export_2014-2025.csv	row 1109	loaded	2023	136	136,WDCOOP,10275,VOLLMAR,DEBRA,19790528,05/17/2023,08:38,Kiron,A,3,Y,Y,J CLARK,OTO-5531,01/15/2023,10,5,0,15,25,15,20,0,5,5,30,5,10,20
1083	PSMT_export_2014-2025.csv	row 1110	loaded	2023	137	137,WDCOOP,10302,CONOVER,CRAIG,19780913,05/23/2023,06:42,Arthur,A,1,Y,Y,J CLARK,OTO-5531,01/15/2023,10,30,5,20,10,25,35,20,15,10,30,15,45,40
1084	PSMT_export_2014-2025.csv	row 1111	loaded	2023	138	138,WDCOOP,10307,EHLERS,TONY,19710721,05/23/2023,06:46,Arthur,A,2,N,Y,T ROOS,OTO-5531,01/15/2023,30,0,5,30,30,45,35,15,15,5,25,35,50,65
1085	PSMT_export_2014-2025.csv	row 1112	loaded	2023	139	139,WDCOOP,10313,GOTTO,LARRY,19720808,05/23/2023,06:52,Arthur,A,3,N,Y,M DAHL,OTO-5531,01/15/2023,10,5,20,30,20,50,45,5,0,0,30,25,35,35
1086	PSMT_export_2014-2025.csv	row 1113	loaded	2023	140	140,WDCOOP,10315,HALLIGAN,WADE,19711103,05/23/2023,07:02,Arthur,A,0,N,Y,J CLARK,OTO-5531,01/15/2023,5,0,20,25,35,10,30,-10,-5,20,25,15,10,20
1087	PSMT_export_2014-2025.csv	row 1114	loaded	2023	141	141,WDCOOP,10317,JENSEN,MEGAN,19860623,05/23/2023,07:04,Arthur,A,2,Y,Y,J CLARK,OTO-5531,01/15/2023,15,10,5,10,20,45,45,-5,15,5,0,25,35,35
1088	PSMT_export_2014-2025.csv	row 1115	loaded	2023	142	142,WDCOOP,10321,NEUMANN,SHANE,19591205,05/23/2023,07:11,Arthur,A,0,N,Y,M DAHL,OTO-5531,01/15/2023,-10,0,5,20,40,40,50,15,-5,-10,25,35,35,40
1089	PSMT_export_2014-2025.csv	row 1116	loaded	2023	143	143,WDCOOP,10322,NISSEN,KEVIN,19670315,05/23/2023,07:16,Arthur,A,15,N,Y,T ROOS,OTO-5531,01/15/2023,15,15,0,30,15,45,70,15,-10,5,15,30,25,40
1090	PSMT_export_2014-2025.csv	row 1117	loaded	2023	144	144,WDCOOP,10327,PICKETT,KRISTIN,19910211,05/23/2023,07:23,Arthur,A,2,Y,Y,T ROOS,OTO-5531,01/15/2023,-10,5,-5,10,10,40,40,0,10,10,0,10,20,5
1091	PSMT_export_2014-2025.csv	row 1119	loaded	2023	146	146,WDCOOP,10336,STRUCK,GARRETT,19910226,05/23/2023,07:36,Arthur,A,1,N,Y,T ROOS,OTO-5531,01/15/2023,15,10,-5,15,10,35,45,10,-10,0,10,15,40,10
1092	PSMT_export_2014-2025.csv	row 1120	loaded	2023	147	147,WDCOOP,10338,TEUT,CODY,19590627,05/23/2023,07:41,Arthur,A,1,N,Y,T ROOS,OTO-5531,01/15/2023,-5,15,30,15,30,80,60,0,15,10,10,25,35,30
1093	PSMT_export_2014-2025.csv	row 1121	loaded	2023	148	148,WDCOOP,10340,UHL,RUSSELL,19570402,05/23/2023,07:50,Arthur,A,1,Y,Y,J CLARK,OTO-5531,01/15/2023,15,5,20,20,35,45,25,15,15,15,25,30,45,40
1094	PSMT_export_2014-2025.csv	row 1122	loaded	2023	149	149,WDCOOP,10298,BALDWIN,TODD,19740404,05/29/2023,06:42,Battle Creek,A,1,Y,Y,J CLARK,OTO-5531,01/15/2023,15,15,15,20,45,40,30,0,-10,-10,25,40,15,0
1095	PSMT_export_2014-2025.csv	row 1123	loaded	2023	150	150,WDCOOP,10300,BUELT,CRAIG,19830520,05/29/2023,06:50,Battle Creek,A,0,N,Y,T ROOS,OTO-5531,01/15/2023,10,10,0,20,20,10,0,10,10,5,30,10,40,30
1096	PSMT_export_2014-2025.csv	row 1124	loaded	2023	151	151,WDCOOP,10303,CONOVER,RYAN,19570319,05/29/2023,06:56,Battle Creek,A,14,N,Y,T ROOS,OTO-5531,01/15/2023,5,0,10,35,25,60,70,5,10,25,30,25,60,40
1097	PSMT_export_2014-2025.csv	row 1125	loaded	2023	152	152,WDCOOP,10308,EISCHEID,GLENN,19670118,05/29/2023,06:58,Battle Creek,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,30,0,10,30,35,40,25,15,0,0,10,25,35,55
1098	PSMT_export_2014-2025.csv	row 1126	loaded	2023	153	153,WDCOOP,10309,FERRIS,RONALD,19590103,05/29/2023,07:05,Battle Creek,A,15,Y,Y,J CLARK,OTO-5531,01/15/2023,-5,5,10,25,35,15,35,-5,-5,10,10,40,75,55
1099	PSMT_export_2014-2025.csv	row 1127	loaded	2023	154	154,WDCOOP,10323,NISSEN,LARRY,19670322,05/29/2023,07:14,Battle Creek,A,3,N,Y,M DAHL,OTO-5531,01/15/2023,0,5,0,25,35,50,50,20,10,0,15,30,60,50
1100	PSMT_export_2014-2025.csv	row 1128	loaded	2023	155	155,WDCOOP,10328,PITHAN,SHANE,19840708,05/29/2023,07:18,Battle Creek,A,0,Y,Y,T ROOS,OTO-5531,01/15/2023,-5,20,-5,15,25,15,25,-5,-10,5,25,30,35,55
1101	PSMT_export_2014-2025.csv	row 1129	loaded	2023	156	156,WDCOOP,10331,RICKERS,ELDON,19870102,05/29/2023,07:23,Battle Creek,A,1,Y,Y,T ROOS,OTO-5531,01/15/2023,10,15,-5,15,10,40,-10,10,0,0,10,10,30,35
1102	PSMT_export_2014-2025.csv	row 1130	loaded	2023	157	157,WDCOOP,10339,TIGGES,NATHAN,19620726,05/29/2023,07:30,Battle Creek,A,2,N,Y,J CLARK,OTO-5531,01/15/2023,5,10,15,25,50,65,40,-10,15,10,15,30,0,15
1103	PSMT_export_2014-2025.csv	row 1131	loaded	2023	158	158,WDCOOP,10342,VONNAHME,ERIC,19780613,05/29/2023,07:38,Battle Creek,A,1,Y,Y,J CLARK,OTO-5531,01/15/2023,10,10,0,15,5,25,30,10,5,15,10,20,60,60
1104	PSMT_export_2014-2025.csv	row 1132	loaded	2024	1	1,WDCOOP,10199,BOYSEN,TYLER,19930321,04/10/2024,06:44,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,30,10,10,15,20,40,15,0,15,15,25,30,-5,10
1105	PSMT_export_2014-2025.csv	row 1133	loaded	2024	2	2,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/10/2024,06:46,Holstein,A,14,Y,Y,T ROOS,OTO-5531,01/16/2024,15,-10,5,30,25,40,20,15,0,10,25,20,15,25
1106	PSMT_export_2014-2025.csv	row 1134	loaded	2024	3	3,WDCOOP,10108,DETHLEFSEN,CHAD,19670109,04/10/2024,06:54,Holstein,A,1,N,Y,T ROOS,OTO-5531,01/16/2024,15,5,5,30,30,35,50,5,25,10,25,25,40,45
1107	PSMT_export_2014-2025.csv	row 1135	loaded	2024	4	4,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/10/2024,07:01,Holstein,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,-5,5,5,25,20,25,45,5,20,10,25,30,55,40
1108	PSMT_export_2014-2025.csv	row 1136	loaded	2024	5	5,WDCOOP,10078,EISCHEID,VERNON,19751026,04/10/2024,07:06,Holstein,A,0,Y,Y,M DAHL,OTO-5531,01/16/2024,20,10,10,40,15,50,25,20,5,20,10,25,0,25
1109	PSMT_export_2014-2025.csv	row 1137	loaded	2024	6	6,WDCOOP,10286,EVERS,CLINT,19800109,04/10/2024,07:11,Holstein,A,3,N,Y,T ROOS,OTO-5531,01/16/2024,15,5,-10,20,30,20,15,15,10,10,35,25,35,25
1110	PSMT_export_2014-2025.csv	row 1138	loaded	2024	7	7,WDCOOP,10185,EVERS,JULIE,19740108,04/10/2024,07:16,Holstein,A,1,Y,Y,J CLARK,OTO-5531,01/16/2024,5,15,10,10,20,60,65,10,0,5,20,25,55,40
1111	PSMT_export_2014-2025.csv	row 1139	loaded	2024	8	8,WDCOOP,10285,GRELL,STEVEN,19880306,04/10/2024,07:23,Holstein,A,0,Y,Y,T ROOS,OTO-5531,01/16/2024,5,10,0,10,5,-10,5,0,10,-5,0,25,20,20
1112	PSMT_export_2014-2025.csv	row 1140	loaded	2024	9	9,WDCOOP,10375,HAMANN,WADE,19841210,04/10/2024,07:31,Holstein,B,2,Y,Y,J CLARK,OTO-5531,01/16/2024,10,10,0,15,15,35,35,10,5,5,10,15,20,15
1113	PSMT_export_2014-2025.csv	row 1141	loaded	2024	10	10,WDCOOP,10362,HEIMAN,NEIL,19920407,04/10/2024,07:36,Holstein,A,14,Y,Y,M DAHL,OTO-5531,01/16/2024,0,0,0,5,5,5,10,15,5,5,10,15,20,20
1114	PSMT_export_2014-2025.csv	row 1142	loaded	2024	11	11,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/10/2024,07:43,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,10,0,10,15,35,30,40,5,15,5,15,40,45,30
1115	PSMT_export_2014-2025.csv	row 1143	loaded	2024	12	12,WDCOOP,10076,KOCK,TREVOR,19790327,04/10/2024,07:48,Holstein,A,3,N,Y,M DAHL,OTO-5531,01/16/2024,10,0,0,25,15,45,35,30,-10,-5,10,25,15,45
1116	PSMT_export_2014-2025.csv	row 1144	loaded	2024	13	13,WDCOOP,10367,LAHR,GLENN,19700623,04/10/2024,07:52,Holstein,A,3,Y,Y,T ROOS,OTO-5531,01/16/2024,-5,10,5,25,30,55,35,0,5,-5,30,15,35,35
1117	PSMT_export_2014-2025.csv	row 1145	loaded	2024	14	14,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/10/2024,07:58,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/16/2024,30,0,5,15,45,15,10,15,20,10,20,35,60,30
1118	PSMT_export_2014-2025.csv	row 1146	loaded	2024	15	15,WDCOOP,10365,LENZ,TRAVIS,19850706,04/10/2024,08:08,Holstein,A,14,N,Y,T ROOS,OTO-5531,01/16/2024,0,5,5,20,15,30,35,5,15,5,10,15,25,15
1119	PSMT_export_2014-2025.csv	row 1147	loaded	2024	16	16,WDCOOP,10045,MAHNKE,COREY,19670907,04/10/2024,08:14,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/16/2024,0,20,10,10,25,50,30,-5,15,-10,25,30,30,20
1120	PSMT_export_2014-2025.csv	row 1148	loaded	2024	17	17,WDCOOP,10363,MOHR,TRAVIS,19890404,04/10/2024,08:16,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,10,5,0,10,20,40,35,10,5,5,10,5,45,45
1121	PSMT_export_2014-2025.csv	row 1149	loaded	2024	18	18,WDCOOP,10289,PICKETT,TODD,19791206,04/10/2024,08:25,Holstein,A,1,Y,Y,J CLARK,OTO-5531,01/16/2024,-10,10,5,25,20,20,15,-5,0,5,15,25,35,20
1122	PSMT_export_2014-2025.csv	row 1150	loaded	2024	19	19,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/10/2024,08:29,Holstein,A,4,Y,Y,T ROOS,OTO-5531,01/16/2024,-10,5,0,25,25,40,30,5,-10,5,25,25,25,45
1123	PSMT_export_2014-2025.csv	row 1151	loaded	2024	20	20,WDCOOP,10196,REIMERS,JULIE,19870802,04/10/2024,08:37,Holstein,A,1,Y,Y,T ROOS,OTO-5531,01/16/2024,-5,10,0,15,30,45,40,-10,10,5,20,20,15,35
1124	PSMT_export_2014-2025.csv	row 1152	loaded	2024	21	21,WDCOOP,10054,REYES,NEIL,19731124,04/10/2024,08:43,Holstein,A,0,Y,Y,T ROOS,OTO-5531,01/16/2024,20,5,0,15,30,45,50,5,5,5,20,20,45,35
1125	PSMT_export_2014-2025.csv	row 1153	loaded	2024	22	22,WDCOOP,10052,ROHWER,JUAN,19590408,04/10/2024,08:47,Holstein,A,1,Y,Y,J CLARK,OTO-5531,01/16/2024,25,-5,20,35,30,40,40,5,0,5,30,10,50,35
1126	PSMT_export_2014-2025.csv	row 1154	loaded	2024	23	23,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/10/2024,08:52,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/16/2024,10,0,0,30,15,30,30,10,10,10,40,55,60,55
1127	PSMT_export_2014-2025.csv	row 1155	loaded	2024	24	24,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/10/2024,08:58,Holstein,A,15,Y,Y,J CLARK,OTO-5531,01/16/2024,10,5,15,30,25,50,60,-10,25,20,30,45,30,35
1128	PSMT_export_2014-2025.csv	row 1156	loaded	2024	25	25,WDCOOP,10163,THIESSEN,ROGER,19690518,04/10/2024,09:04,Holstein,A,4,N,Y,T ROOS,OTO-5531,01/16/2024,30,0,15,25,20,30,35,25,5,0,25,40,70,55
1129	PSMT_export_2014-2025.csv	row 1157	loaded	2024	26	26,WDCOOP,10348,UHL,GERALD,20020908,04/10/2024,09:14,Holstein,A,14,N,Y,J CLARK,OTO-5531,01/16/2024,10,0,-5,5,15,30,25,5,10,-5,10,5,15,10
1130	PSMT_export_2014-2025.csv	row 1158	loaded	2024	27	27,WDCOOP,10183,UMLAND,RANDY,19630220,04/10/2024,09:19,Holstein,A,3,Y,Y,J CLARK,OTO-5531,01/16/2024,5,5,10,20,25,30,60,5,20,5,30,20,45,50
1131	PSMT_export_2014-2025.csv	row 1159	loaded	2024	28	28,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/10/2024,09:26,Holstein,A,14,Y,Y,J CLARK,OTO-5531,01/16/2024,10,30,15,35,15,45,25,5,10,20,20,40,15,15
1132	PSMT_export_2014-2025.csv	row 1160	loaded	2024	29	29,WDCOOP,10353,YOST,CURTIS,19730529,04/10/2024,09:29,Holstein,A,14,N,Y,M DAHL,OTO-5531,01/16/2024,15,5,5,25,40,50,45,10,-10,10,10,25,30,35
1133	PSMT_export_2014-2025.csv	row 1161	loaded	2024	30	30,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/16/2024,06:44,Schleswig,A,1,N,Y,M DAHL,OTO-5531,01/16/2024,5,10,10,0,45,35,35,-5,25,15,30,40,25,35
1134	PSMT_export_2014-2025.csv	row 1162	loaded	2024	31	31,WDCOOP,10179,CASTILLO,LUIS,19810516,04/16/2024,06:48,Schleswig,A,0,N,Y,M DAHL,OTO-5531,01/16/2024,5,25,5,20,0,30,15,20,20,15,25,20,45,55
1135	PSMT_export_2014-2025.csv	row 1163	loaded	2024	32	32,WDCOOP,10148,CONOVER,HEATHER,19840427,04/16/2024,06:53,Schleswig,A,3,Y,Y,J CLARK,OTO-5531,01/16/2024,-10,10,5,15,10,25,20,5,-10,10,10,20,40,40
1136	PSMT_export_2014-2025.csv	row 1164	loaded	2024	33	33,WDCOOP,10027,DOYLE,MEGAN,19590911,04/16/2024,07:02,Schleswig,A,3,Y,Y,J CLARK,OTO-5531,01/16/2024,5,20,15,30,20,30,15,-10,0,-5,20,25,65,20
1137	PSMT_export_2014-2025.csv	row 1165	loaded	2024	34	34,WDCOOP,10368,FLINK,GARRETT,19760214,04/16/2024,07:08,Schleswig,A,2,Y,Y,M DAHL,OTO-5531,01/16/2024,5,5,0,15,20,20,25,5,5,5,20,15,40,45
1138	PSMT_export_2014-2025.csv	row 1166	loaded	2024	35	35,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/16/2024,07:10,Schleswig,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,0,-5,0,30,15,30,40,10,5,15,10,30,50,35
1139	PSMT_export_2014-2025.csv	row 1167	loaded	2024	36	36,WDCOOP,10014,GOSCH,VERNON,19591201,04/16/2024,07:17,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,5,10,15,25,50,70,70,0,0,40,70,90,50,999
1140	PSMT_export_2014-2025.csv	row 1168	loaded	2024	37	37,WDCOOP,10113,HANSEN,NATHAN,19870726,04/16/2024,07:25,Schleswig,A,0,Y,Y,M DAHL,OTO-5531,01/16/2024,25,-5,0,20,20,35,45,5,5,0,15,20,15,30
1141	PSMT_export_2014-2025.csv	row 1169	loaded	2024	38	38,WDCOOP,10215,HEIMAN,BRENT,19890327,04/16/2024,07:32,Schleswig,A,15,Y,Y,T ROOS,OTO-5531,01/16/2024,15,0,5,10,20,30,35,20,10,5,20,20,25,10
1142	PSMT_export_2014-2025.csv	row 1170	loaded	2024	39	39,WDCOOP,10141,IRLBECK,RONALD,19750723,04/16/2024,07:37,Schleswig,A,14,Y,Y,M DAHL,OTO-5531,01/16/2024,5,0,0,20,10,30,55,5,0,5,25,35,20,-5
1143	PSMT_export_2014-2025.csv	row 1171	loaded	2024	40	40,WDCOOP,10084,KRUSE,SCOTT,19691020,04/16/2024,07:40,Schleswig,A,0,N,Y,J CLARK,OTO-5531,01/16/2024,5,10,30,40,30,60,35,20,-10,5,45,45,40,20
1144	PSMT_export_2014-2025.csv	row 1172	loaded	2024	41	41,WDCOOP,10138,LAHR,DENISE,19770723,04/16/2024,07:47,Schleswig,A,3,Y,Y,T ROOS,OTO-5531,01/16/2024,25,20,5,10,20,35,45,5,-5,5,30,30,60,45
1145	PSMT_export_2014-2025.csv	row 1173	loaded	2024	42	42,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/16/2024,07:54,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,15,0,5,30,20,40,30,25,-5,-10,15,20,40,55
1146	PSMT_export_2014-2025.csv	row 1174	loaded	2024	43	43,WDCOOP,10089,MORALES,KEVIN,19711021,04/16/2024,07:58,Schleswig,A,14,Y,Y,J CLARK,OTO-5531,01/16/2024,0,-10,-10,15,35,55,25,15,20,5,40,15,40,50
1147	PSMT_export_2014-2025.csv	row 1175	loaded	2024	44	44,WDCOOP,10291,MUHLBAUER,JORGE,19970113,04/16/2024,08:07,Schleswig,A,1,Y,Y,T ROOS,OTO-5531,01/16/2024,0,0,-5,15,15,30,30,-5,5,0,5,5,0,0
1148	PSMT_export_2014-2025.csv	row 1176	loaded	2024	45	45,WDCOOP,10124,NEPPL,DUSTIN,19791201,04/16/2024,08:11,Schleswig,A,4,Y,Y,J CLARK,OTO-5531,01/16/2024,30,5,-5,15,5,45,30,5,5,0,15,20,30,20
1149	PSMT_export_2014-2025.csv	row 1177	loaded	2024	46	46,WDCOOP,10187,PUDENZ,DEBRA,19860421,04/16/2024,08:16,Schleswig,A,0,Y,Y,M DAHL,OTO-5531,01/16/2024,5,-10,-5,30,10,35,10,30,0,-5,10,25,25,35
1150	PSMT_export_2014-2025.csv	row 1178	loaded	2024	47	47,WDCOOP,10372,REIMERS,ERIC,19920607,04/16/2024,08:24,Schleswig,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,10,5,-5,10,10,20,15,5,5,0,10,10,20,30
1151	PSMT_export_2014-2025.csv	row 1179	loaded	2024	48	48,WDCOOP,10352,RICKERS,JORGE,19830620,04/16/2024,08:28,Schleswig,A,1,Y,Y,T ROOS,OTO-5531,01/16/2024,15,5,-5,15,15,40,35,0,-5,5,10,20,20,40
1152	PSMT_export_2014-2025.csv	row 1180	loaded	2024	49	49,WDCOOP,10046,RICKERS,LARRY,19590323,04/16/2024,08:34,Schleswig,A,3,Y,Y,J CLARK,OTO-5531,01/16/2024,0,25,10,45,15,30,60,-5,-10,5,25,45,55,50
1153	PSMT_export_2014-2025.csv	row 1181	loaded	2024	50	50,WDCOOP,10155,SCHAU,JASON,19860617,04/16/2024,08:43,Schleswig,A,0,N,Y,M DAHL,OTO-5531,01/16/2024,5,10,5,30,0,35,15,-10,5,0,5,20,10,15
1154	PSMT_export_2014-2025.csv	row 1182	loaded	2024	51	51,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/16/2024,08:46,Schleswig,A,14,N,Y,J CLARK,OTO-5531,01/16/2024,-5,-10,15,30,10,30,50,15,5,5,25,30,45,65
1155	PSMT_export_2014-2025.csv	row 1183	loaded	2024	52	52,WDCOOP,10377,SCHROEDER,RONALD,20020125,04/16/2024,08:52,Schleswig,B,16,N,Y,J CLARK,OTO-5531,01/16/2024,0,10,0,0,5,5,5,10,5,-5,15,5,20,20
1156	PSMT_export_2014-2025.csv	row 1184	loaded	2024	53	53,WDCOOP,10212,SEGEBART,CARLOS,19890328,04/16/2024,09:02,Schleswig,A,15,N,Y,J CLARK,OTO-5531,01/16/2024,10,0,0,25,10,15,30,15,20,0,10,15,25,25
1157	PSMT_export_2014-2025.csv	row 1185	loaded	2024	54	54,WDCOOP,10293,SIEVERS,STEVEN,19941209,04/16/2024,09:06,Schleswig,A,1,N,Y,M DAHL,OTO-5531,01/16/2024,5,10,5,0,10,20,5,0,5,-5,15,10,15,30
1158	PSMT_export_2014-2025.csv	row 1186	loaded	2024	55	55,WDCOOP,10194,THIESSEN,AUSTIN,19800127,04/16/2024,09:11,Schleswig,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,25,15,0,20,20,25,25,15,5,0,20,25,5,10
1159	PSMT_export_2014-2025.csv	row 1187	loaded	2024	56	56,WDCOOP,10176,UMLAND,GARRETT,19910707,04/16/2024,09:16,Schleswig,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,15,15,5,30,30,5,30,5,15,15,20,20,10,5
1160	PSMT_export_2014-2025.csv	row 1188	loaded	2024	57	57,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/16/2024,09:23,Schleswig,A,1,Y,Y,M DAHL,OTO-5531,01/16/2024,20,10,5,15,45,45,55,5,-5,20,10,30,25,15
1161	PSMT_export_2014-2025.csv	row 1190	loaded	2024	59	59,WDCOOP,10371,BOCKELMAN,CARLOS,19801105,04/23/2024,06:46,Galva,A,3,Y,Y,T ROOS,OTO-5531,01/16/2024,15,10,0,10,15,35,35,10,10,0,20,15,25,15
1162	PSMT_export_2014-2025.csv	row 1191	loaded	2024	60	60,WDCOOP,10064,BUELT,PAMELA,19761107,04/23/2024,06:52,Galva,A,3,N,Y,J CLARK,OTO-5531,01/16/2024,10,15,5,20,35,45,60,5,5,5,20,35,35,40
1163	PSMT_export_2014-2025.csv	row 1192	loaded	2024	61	61,WDCOOP,10283,DOSE,KENNETH,19811208,04/23/2024,06:58,Galva,A,3,Y,Y,M DAHL,OTO-5531,01/16/2024,15,15,0,15,10,20,30,5,10,-5,15,10,35,20
1164	PSMT_export_2014-2025.csv	row 1193	loaded	2024	62	62,WDCOOP,10061,EHLERS,MERLIN,19660814,04/23/2024,07:05,Galva,A,14,Y,Y,M DAHL,OTO-5531,01/16/2024,20,0,0,35,35,35,65,5,0,20,35,25,55,55
1165	PSMT_export_2014-2025.csv	row 1194	loaded	2024	63	63,WDCOOP,10122,FRAHM,SHANE,19790211,04/23/2024,07:12,Galva,A,0,N,Y,J CLARK,OTO-5531,01/16/2024,-5,5,10,15,15,35,35,-5,0,10,10,25,10,-10
1166	PSMT_export_2014-2025.csv	row 1195	loaded	2024	64	64,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/23/2024,07:19,Galva,A,3,Y,Y,T ROOS,OTO-5531,01/16/2024,15,10,10,25,20,55,15,5,-10,-5,20,25,70,70
1167	PSMT_export_2014-2025.csv	row 1196	loaded	2024	65	65,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/23/2024,07:26,Galva,A,14,N,Y,J CLARK,OTO-5531,01/16/2024,10,15,5,5,30,15,15,20,5,5,5,10,15,20
1168	PSMT_export_2014-2025.csv	row 1197	loaded	2024	66	66,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/23/2024,07:28,Galva,A,14,Y,Y,J CLARK,OTO-5531,01/16/2024,-5,15,-5,10,10,40,20,25,0,10,15,20,35,25
1169	PSMT_export_2014-2025.csv	row 1198	loaded	2024	67	67,WDCOOP,10297,KUEHL,MERLIN,19780126,04/23/2024,07:34,Galva,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,0,-5,10,15,30,55,35,5,-5,-5,0,30,25,40
1170	PSMT_export_2014-2025.csv	row 1199	loaded	2024	68	68,WDCOOP,10171,MEGGERS,KYLE,19580711,04/23/2024,07:40,Galva,A,14,Y,Y,T ROOS,OTO-5531,01/16/2024,0,15,0,15,30,45,50,15,-5,15,25,40,70,40
1171	PSMT_export_2014-2025.csv	row 1200	loaded	2024	69	69,WDCOOP,10359,MOHR,LEON,19940807,04/23/2024,07:48,Galva,A,2,N,Y,M DAHL,OTO-5531,01/16/2024,10,5,-5,20,5,15,10,10,5,10,15,15,25,20
1172	PSMT_export_2014-2025.csv	row 1201	loaded	2024	70	70,WDCOOP,10290,NEUMANN,LUIS,19770516,04/23/2024,07:55,Galva,A,1,Y,Y,T ROOS,OTO-5531,01/16/2024,15,5,5,30,35,35,30,5,-5,0,15,25,65,60
1173	PSMT_export_2014-2025.csv	row 1202	loaded	2024	71	71,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/23/2024,08:01,Galva,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,20,-5,15,20,35,55,45,-5,15,25,15,15,65,55
1174	PSMT_export_2014-2025.csv	row 1203	loaded	2024	72	72,WDCOOP,10075,SIEVERS,ALAN,19670904,04/23/2024,08:06,Galva,A,0,Y,Y,M DAHL,OTO-5531,01/16/2024,10,-10,5,30,30,40,15,20,5,15,20,35,45,45
1175	PSMT_export_2014-2025.csv	row 1204	loaded	2024	73	73,WDCOOP,10193,STRUCK,RONALD,19811124,04/23/2024,08:13,Galva,A,1,Y,Y,T ROOS,OTO-5531,01/16/2024,5,0,0,10,20,5,25,10,0,-5,5,10,45,30
1176	PSMT_export_2014-2025.csv	row 1205	loaded	2024	74	74,WDCOOP,10029,TEUT,TODD,19590422,04/23/2024,08:16,Galva,A,3,Y,Y,J CLARK,OTO-5531,01/16/2024,10,0,10,25,50,70,80,25,5,5,40,25,75,70
1177	PSMT_export_2014-2025.csv	row 1206	loaded	2024	75	75,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/23/2024,08:26,Galva,A,1,N,Y,J CLARK,OTO-5531,01/16/2024,-5,5,15,10,35,45,60,20,10,10,35,40,40,35
1178	PSMT_export_2014-2025.csv	row 1207	loaded	2024	76	76,WDCOOP,10019,UMLAND,RYAN,19650403,04/23/2024,08:28,Galva,A,14,N,Y,M DAHL,OTO-5531,01/16/2024,20,10,5,25,30,30,20,25,15,10,35,35,55,65
1179	PSMT_export_2014-2025.csv	row 1208	loaded	2024	77	77,WDCOOP,10162,VEGA,JUAN,19851212,04/23/2024,08:37,Galva,A,0,N,Y,J CLARK,OTO-5531,01/16/2024,10,10,10,10,20,40,20,0,0,15,10,30,10,20
1180	PSMT_export_2014-2025.csv	row 1209	loaded	2024	78	78,WDCOOP,10191,VOLLMAR,JASON,19880314,04/23/2024,08:44,Galva,A,15,N,Y,J CLARK,OTO-5531,01/16/2024,0,10,0,5,20,25,20,10,-5,-5,15,15,40,30
1181	PSMT_export_2014-2025.csv	row 1210	loaded	2024	79	79,WDCOOP,10130,WESSEL,KENNETH,19691013,04/23/2024,08:50,Galva,A,15,Y,Y,J CLARK,OTO-5531,01/16/2024,0,0,15,25,10,40,50,15,5,5,20,40,50,45
1182	PSMT_export_2014-2025.csv	row 1211	loaded	2024	80	80,WDCOOP,10296,WULF,DOUG,19930116,04/23/2024,08:56,Galva,A,1,Y,Y,T ROOS,OTO-5531,01/16/2024,15,5,-5,10,5,25,25,5,5,-5,10,20,20,35
1183	PSMT_export_2014-2025.csv	row 1212	loaded	2024	81	81,WDCOOP,10354,ZOBEL,KEVIN,19830108,04/23/2024,08:58,Galva,A,1,Y,Y,J CLARK,OTO-5531,01/16/2024,0,0,5,20,30,20,35,10,10,0,10,20,15,10
1184	PSMT_export_2014-2025.csv	row 1213	loaded	2024	82	82,WDCOOP,10373,BENGTSON,DUANE,19710827,05/02/2024,06:43,Cushing,A,0,Y,Y,T ROOS,OTO-5531,01/16/2024,15,10,5,20,25,55,55,0,10,20,30,25,40,40
1185	PSMT_export_2014-2025.csv	row 1214	loaded	2024	83	83,WDCOOP,10166,BUBKE,RUSSELL,19720602,05/02/2024,06:47,Cushing,A,3,N,Y,J CLARK,OTO-5531,01/16/2024,0,5,5,15,30,55,55,15,5,10,25,30,50,60
1186	PSMT_export_2014-2025.csv	row 1215	loaded	2024	84	84,WDCOOP,10211,CARSTENS,LARRY,19860625,05/02/2024,06:54,Cushing,A,4,Y,Y,J CLARK,OTO-5531,01/16/2024,5,0,-5,5,25,25,0,15,15,5,10,20,15,10
1187	PSMT_export_2014-2025.csv	row 1216	loaded	2024	85	85,WDCOOP,10085,DOSE,BRUCE,19700925,05/02/2024,07:02,Cushing,A,1,N,Y,J CLARK,OTO-5531,01/16/2024,15,0,-5,15,20,30,25,-5,25,10,25,30,45,70
1188	PSMT_export_2014-2025.csv	row 1217	loaded	2024	86	86,WDCOOP,10093,GOTTO,TONY,19830805,05/02/2024,07:06,Cushing,A,2,Y,Y,M DAHL,OTO-5531,01/16/2024,-5,-10,-5,15,30,25,5,15,-5,5,25,5,5,15
1189	PSMT_export_2014-2025.csv	row 1218	loaded	2024	87	87,WDCOOP,10380,HAAS,LYLE,19570820,05/02/2024,07:12,Cushing,B,4,Y,Y,T ROOS,OTO-5531,01/16/2024,5,15,10,25,25,55,55,5,5,15,20,25,55,60
1190	PSMT_export_2014-2025.csv	row 1219	loaded	2024	88	88,WDCOOP,10356,LAHR,KEVIN,19820515,05/02/2024,07:19,Cushing,A,3,Y,Y,J CLARK,OTO-5531,01/16/2024,20,-5,5,-10,10,15,15,20,10,20,20,10,25,0
1191	PSMT_export_2014-2025.csv	row 1220	loaded	2024	89	89,WDCOOP,10350,LEINEN,JESSICA,19700218,05/02/2024,07:22,Cushing,A,15,N,Y,J CLARK,OTO-5531,01/16/2024,-10,-5,-5,10,20,40,30,20,0,5,25,15,45,50
1192	PSMT_export_2014-2025.csv	row 1221	loaded	2024	90	90,WDCOOP,10056,LENZ,JULIE,19640502,05/02/2024,07:32,Cushing,A,0,Y,Y,M DAHL,OTO-5531,01/16/2024,15,-10,10,40,20,50,50,15,-10,5,20,30,50,55
1193	PSMT_export_2014-2025.csv	row 1222	loaded	2024	91	91,WDCOOP,10035,MURPHY,DYLAN,19650624,05/02/2024,07:37,Cushing,A,14,Y,Y,J CLARK,OTO-5531,01/16/2024,10,-10,10,10,35,65,75,0,5,15,5,40,60,25
1194	PSMT_export_2014-2025.csv	row 1223	loaded	2024	92	92,WDCOOP,10200,NEPPL,DOUG,19810517,05/02/2024,07:40,Cushing,A,14,Y,Y,J CLARK,OTO-5531,01/16/2024,0,10,0,30,15,40,25,10,10,5,5,20,10,30
1195	PSMT_export_2014-2025.csv	row 1224	loaded	2024	93	93,WDCOOP,10057,OHLENDORF,AMY,19630206,05/02/2024,07:50,Cushing,A,15,Y,Y,J CLARK,OTO-5531,01/16/2024,5,15,5,10,25,40,25,-10,5,5,35,30,70,70
1196	PSMT_export_2014-2025.csv	row 1225	loaded	2024	94	94,WDCOOP,10381,PETERSEN,DEREK,19840127,05/02/2024,07:54,Cushing,B,15,N,Y,M DAHL,OTO-5531,01/16/2024,5,0,0,15,10,15,10,0,10,5,10,15,15,20
1197	PSMT_export_2014-2025.csv	row 1226	loaded	2024	95	95,WDCOOP,10287,PETZOLD,BLAKE,19760211,05/02/2024,07:58,Cushing,A,3,Y,Y,T ROOS,OTO-5531,01/16/2024,-10,5,10,20,25,35,30,5,0,10,25,20,40,40
1198	PSMT_export_2014-2025.csv	row 1227	loaded	2024	96	96,WDCOOP,10170,PITHAN,TONY,19861111,05/02/2024,08:07,Cushing,A,14,N,Y,J CLARK,OTO-5531,01/16/2024,0,10,-10,10,20,45,45,-10,0,-5,20,25,25,10
1199	PSMT_export_2014-2025.csv	row 1228	loaded	2024	97	97,WDCOOP,10173,REIMERS,CODY,19890122,05/02/2024,08:11,Cushing,A,0,N,Y,T ROOS,OTO-5531,01/16/2024,25,10,10,25,25,10,5,10,20,10,25,20,30,25
1200	PSMT_export_2014-2025.csv	row 1229	loaded	2024	98	98,WDCOOP,10379,VEGA,SCOTT,20020917,05/02/2024,08:19,Cushing,B,15,Y,Y,J CLARK,OTO-5531,01/16/2024,10,5,0,10,15,5,10,10,10,-5,10,5,10,15
1201	PSMT_export_2014-2025.csv	row 1230	loaded	2024	99	99,WDCOOP,10172,WIEDERIN,JUAN,19720807,05/02/2024,08:25,Cushing,A,3,Y,Y,M DAHL,OTO-5531,01/16/2024,15,-5,5,10,30,0,10,-10,10,5,25,20,40,45
1202	PSMT_export_2014-2025.csv	row 1231	loaded	2024	100	100,WDCOOP,10280,WULF,BLAKE,19880711,05/02/2024,08:28,Cushing,A,15,Y,Y,J CLARK,OTO-5531,01/16/2024,10,0,-5,10,10,35,40,0,0,0,15,10,30,40
1203	PSMT_export_2014-2025.csv	row 1232	loaded	2024	101	101,WDCOOP,10206,WULF,LARRY,19781016,05/02/2024,08:37,Cushing,A,2,Y,Y,T ROOS,OTO-5531,01/16/2024,10,0,15,20,20,20,35,5,5,0,15,10,20,35
1204	PSMT_export_2014-2025.csv	row 1233	loaded	2024	102	102,WDCOOP,10222,BUELT,STACY,19610808,05/13/2024,06:44,Ricketts,A,4,Y,Y,J CLARK,OTO-5531,01/16/2024,-5,20,15,30,30,45,45,-5,15,15,45,25,40,45
1205	PSMT_export_2014-2025.csv	row 1234	loaded	2024	103	103,WDCOOP,10229,GOETTSCH,ROSA,19700322,05/13/2024,06:48,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,10,15,5,20,20,20,35,5,15,5,20,40,30,25
1206	PSMT_export_2014-2025.csv	row 1235	loaded	2024	104	104,WDCOOP,10234,HAMANN,DUSTIN,19921030,05/13/2024,06:56,Ricketts,A,3,Y,Y,M DAHL,OTO-5531,01/16/2024,25,15,-5,15,15,35,35,10,5,10,30,35,25,20
1207	PSMT_export_2014-2025.csv	row 1236	loaded	2024	105	105,WDCOOP,10239,JEPSEN,DOUG,19660117,05/13/2024,06:58,Ricketts,A,14,Y,Y,J CLARK,OTO-5531,01/16/2024,20,0,5,10,30,55,45,-5,-10,0,10,25,20,5
1208	PSMT_export_2014-2025.csv	row 1237	loaded	2024	106	106,WDCOOP,10245,LUDWIG,DARRELL,19620313,05/13/2024,07:05,Ricketts,A,2,N,Y,M DAHL,OTO-5531,01/16/2024,5,0,15,25,25,40,50,0,5,5,20,30,75,60
1209	PSMT_export_2014-2025.csv	row 1238	loaded	2024	107	107,WDCOOP,10250,MORALES,HECTOR,19830202,05/13/2024,07:11,Ricketts,A,14,Y,Y,J CLARK,OTO-5531,01/16/2024,20,5,5,10,20,35,20,10,-10,5,20,40,40,10
1210	PSMT_export_2014-2025.csv	row 1239	loaded	2024	108	108,WDCOOP,10251,MORDHORST,GLENN,19640308,05/13/2024,07:17,Ricketts,A,3,N,Y,M DAHL,OTO-5531,01/16/2024,-10,5,10,30,60,60,40,-5,15,5,20,25,25,15
1211	PSMT_export_2014-2025.csv	row 1240	loaded	2024	109	109,WDCOOP,10255,NISSEN,MELISSA,19790909,05/13/2024,07:23,Ricketts,A,15,N,Y,J CLARK,OTO-5531,01/16/2024,5,15,10,35,25,40,50,10,5,5,10,10,45,55
1212	PSMT_export_2014-2025.csv	row 1241	loaded	2024	110	110,WDCOOP,10257,OTTO,LAVERN,19570716,05/13/2024,07:30,Ricketts,A,15,N,Y,J CLARK,OTO-5531,01/16/2024,25,15,15,15,35,45,40,10,25,15,15,25,45,30
1213	PSMT_export_2014-2025.csv	row 1242	loaded	2024	111	111,WDCOOP,10266,SCHELLE,GERALD,19900316,05/13/2024,07:37,Ricketts,A,1,Y,Y,T ROOS,OTO-5531,01/16/2024,15,10,0,15,10,25,15,10,30,5,10,5,50,25
1214	PSMT_export_2014-2025.csv	row 1243	loaded	2024	112	112,WDCOOP,10268,SIEVERS,JEFFREY,19630511,05/13/2024,07:41,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,20,20,15,15,45,45,45,15,15,5,10,45,45,75
1215	PSMT_export_2014-2025.csv	row 1244	loaded	2024	113	113,WDCOOP,10270,THIESSEN,RUSSELL,19640326,05/13/2024,07:47,Ricketts,A,0,N,Y,J CLARK,OTO-5531,01/16/2024,15,20,25,15,30,70,45,-10,25,5,30,25,40,25
1216	PSMT_export_2014-2025.csv	row 1245	loaded	2024	114	114,WDCOOP,10274,UNTIEDT,RONALD,19620610,05/13/2024,07:54,Ricketts,A,0,Y,Y,M DAHL,OTO-5531,01/16/2024,20,0,10,20,30,40,35,15,-5,5,30,35,70,60
1217	PSMT_export_2014-2025.csv	row 1246	loaded	2024	115	115,WDCOOP,10219,ANDERSEN,CARLOS,19750320,05/17/2024,06:42,Kiron,A,0,N,Y,J CLARK,OTO-5531,01/16/2024,20,-10,0,25,20,45,25,15,20,5,5,25,35,60
1218	PSMT_export_2014-2025.csv	row 1247	loaded	2024	116	116,WDCOOP,10224,CLAUSSEN,HANNAH,19880113,05/17/2024,06:50,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,5,25,-10,25,15,25,35,15,10,5,5,20,50,35
1219	PSMT_export_2014-2025.csv	row 1248	loaded	2024	117	117,WDCOOP,10227,EKSTROM,BRITTANY,19790301,05/17/2024,06:55,Kiron,A,0,Y,Y,T ROOS,OTO-5531,01/16/2024,25,5,-10,20,30,40,15,15,5,-5,10,30,25,20
1220	PSMT_export_2014-2025.csv	row 1249	loaded	2024	118	118,WDCOOP,10230,GOTTO,HECTOR,19740813,05/17/2024,07:00,Kiron,A,0,Y,Y,T ROOS,OTO-5531,01/16/2024,10,0,0,30,15,25,30,-5,-10,0,15,25,45,35
1221	PSMT_export_2014-2025.csv	row 1250	loaded	2024	119	119,WDCOOP,10236,HARLOW,LAVERN,19590702,05/17/2024,07:06,Kiron,A,2,Y,Y,M DAHL,OTO-5531,01/16/2024,15,5,-5,20,35,40,80,-5,-5,20,20,35,70,35
1222	PSMT_export_2014-2025.csv	row 1251	loaded	2024	120	120,WDCOOP,10238,JEPSEN,AMY,19661120,05/17/2024,07:11,Kiron,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,-5,-5,10,30,10,35,30,10,10,10,-5,40,55,55
1223	PSMT_export_2014-2025.csv	row 1252	loaded	2024	121	121,WDCOOP,10249,MEGGERS,DEREK,19740806,05/17/2024,07:20,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,5,-10,5,30,20,55,45,0,-5,5,20,25,25,60
1224	PSMT_export_2014-2025.csv	row 1253	loaded	2024	122	122,WDCOOP,10253,MORDHORST,JUAN,19580114,05/17/2024,07:26,Kiron,A,1,Y,Y,T ROOS,OTO-5531,01/16/2024,5,-10,10,40,40,55,60,10,0,10,35,35,45,50
1225	PSMT_export_2014-2025.csv	row 1254	loaded	2024	123	123,WDCOOP,10254,NAEVE,COLTON,19900630,05/17/2024,07:30,Kiron,A,3,Y,Y,J CLARK,OTO-5531,01/16/2024,0,5,-10,15,20,35,35,10,5,10,20,20,20,5
1226	PSMT_export_2014-2025.csv	row 1255	loaded	2024	124	124,WDCOOP,10259,PETERSEN,DALE,19581123,05/17/2024,07:37,Kiron,A,15,Y,Y,T ROOS,OTO-5531,01/16/2024,15,10,25,35,50,45,70,15,0,25,55,40,60,75
1227	PSMT_export_2014-2025.csv	row 1256	loaded	2024	125	125,WDCOOP,10260,PETERSEN,DALE,19870618,05/17/2024,07:43,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,15,20,-5,10,25,10,35,0,10,0,15,15,15,15
1228	PSMT_export_2014-2025.csv	row 1257	loaded	2024	126	126,WDCOOP,10261,REIMERS,LAVERN,19650612,05/17/2024,07:49,Kiron,A,14,Y,Y,M DAHL,OTO-5531,01/16/2024,10,10,5,25,40,50,45,10,5,15,15,30,10,35
1229	PSMT_export_2014-2025.csv	row 1258	loaded	2024	127	127,WDCOOP,10263,RIESBERG,BRENT,19780808,05/17/2024,07:53,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,0,15,20,20,20,35,15,5,10,5,35,25,40,45
1230	PSMT_export_2014-2025.csv	row 1259	loaded	2024	128	128,WDCOOP,10269,STRUCK,GARY,19650104,05/17/2024,07:58,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,-10,-5,-5,15,25,25,55,5,10,5,30,40,-5,15
1231	PSMT_export_2014-2025.csv	row 1260	loaded	2024	129	129,WDCOOP,10273,UMLAND,NEIL,19771121,05/17/2024,08:08,Kiron,A,1,Y,Y,J CLARK,OTO-5531,01/16/2024,-10,-10,0,35,30,45,55,5,10,15,15,30,25,30
1232	PSMT_export_2014-2025.csv	row 1261	loaded	2024	130	130,WDCOOP,10275,VOLLMAR,DEBRA,19790528,05/17/2024,08:14,Kiron,A,2,Y,Y,M DAHL,OTO-5531,01/16/2024,10,5,0,15,20,20,25,-5,5,10,30,5,15,15
1233	PSMT_export_2014-2025.csv	row 1262	loaded	2024	131	131,WDCOOP,10302,CONOVER,CRAIG,19780913,05/24/2024,06:42,Arthur,A,14,Y,Y,J CLARK,OTO-5531,01/16/2024,15,25,5,20,15,30,35,20,10,5,30,15,45,40
1234	PSMT_export_2014-2025.csv	row 1263	loaded	2024	132	132,WDCOOP,10307,EHLERS,TONY,19710721,05/24/2024,06:48,Arthur,A,4,N,Y,J CLARK,OTO-5531,01/16/2024,30,-5,5,30,30,45,35,15,15,5,25,35,55,70
1235	PSMT_export_2014-2025.csv	row 1264	loaded	2024	133	133,WDCOOP,10313,GOTTO,LARRY,19720808,05/24/2024,06:53,Arthur,A,2,Y,Y,J CLARK,OTO-5531,01/16/2024,10,0,20,30,20,55,50,5,0,0,30,30,40,35
1236	PSMT_export_2014-2025.csv	row 1265	loaded	2024	134	134,WDCOOP,10315,HALLIGAN,WADE,19711103,05/24/2024,06:59,Arthur,A,4,N,Y,J CLARK,OTO-5531,01/16/2024,5,5,20,25,35,10,30,-10,-5,20,30,15,10,20
1237	PSMT_export_2014-2025.csv	row 1266	loaded	2024	135	135,WDCOOP,10316,HAMANN,BRUCE,19740512,05/24/2024,07:06,Arthur,A,2,N,Y,J CLARK,OTO-5531,01/16/2024,5,-10,5,20,20,40,50,-10,0,5,15,40,55,30
1238	PSMT_export_2014-2025.csv	row 1267	loaded	2024	136	136,WDCOOP,10317,JENSEN,MEGAN,19860623,05/24/2024,07:12,Arthur,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,15,10,5,10,20,40,45,-5,15,5,5,30,40,40
1239	PSMT_export_2014-2025.csv	row 1268	loaded	2024	137	137,WDCOOP,10322,NISSEN,KEVIN,19670315,05/24/2024,07:16,Arthur,A,4,Y,Y,M DAHL,OTO-5531,01/16/2024,20,20,0,30,15,50,65,15,-10,15,15,30,30,40
1240	PSMT_export_2014-2025.csv	row 1269	loaded	2024	138	138,WDCOOP,10327,PICKETT,KRISTIN,19910211,05/24/2024,07:26,Arthur,A,0,N,Y,M DAHL,OTO-5531,01/16/2024,-10,5,0,20,10,40,35,0,10,10,10,10,20,5
1241	PSMT_export_2014-2025.csv	row 1270	loaded	2024	139	139,WDCOOP,10336,STRUCK,GARRETT,19910226,05/24/2024,07:32,Arthur,A,3,N,Y,J CLARK,OTO-5531,01/16/2024,20,10,-5,15,10,35,50,10,-10,0,20,15,40,15
1242	PSMT_export_2014-2025.csv	row 1271	loaded	2024	140	140,WDCOOP,10338,TEUT,CODY,19590627,05/24/2024,07:35,Arthur,A,0,Y,Y,J CLARK,OTO-5531,01/16/2024,-5,15,30,15,35,80,55,0,15,10,10,25,35,30
1243	PSMT_export_2014-2025.csv	row 1272	loaded	2024	141	141,WDCOOP,10340,UHL,RUSSELL,19570402,05/24/2024,07:42,Arthur,A,4,N,Y,J CLARK,OTO-5531,01/16/2024,20,5,15,20,30,40,20,10,15,15,20,30,45,40
1244	PSMT_export_2014-2025.csv	row 1273	loaded	2024	142	142,WDCOOP,10298,BALDWIN,TODD,19740404,05/29/2024,06:43,Battle Creek,A,3,Y,Y,T ROOS,OTO-5531,01/16/2024,15,15,15,20,45,40,25,0,-5,-10,25,40,15,-5
1245	PSMT_export_2014-2025.csv	row 1274	loaded	2024	143	143,WDCOOP,10300,BUELT,CRAIG,19830520,05/29/2024,06:46,Battle Creek,A,3,Y,Y,M DAHL,OTO-5531,01/16/2024,10,15,0,20,25,5,0,10,15,5,35,15,35,30
1246	PSMT_export_2014-2025.csv	row 1275	loaded	2024	144	144,WDCOOP,10303,CONOVER,RYAN,19570319,05/29/2024,06:56,Battle Creek,A,15,Y,Y,J CLARK,OTO-5531,01/16/2024,5,5,10,35,25,60,70,0,15,25,30,30,55,45
1247	PSMT_export_2014-2025.csv	row 1276	loaded	2024	145	145,WDCOOP,10308,EISCHEID,GLENN,19670118,05/29/2024,06:59,Battle Creek,A,15,Y,Y,T ROOS,OTO-5531,01/16/2024,30,5,10,30,40,45,25,15,5,0,10,30,35,50
1248	PSMT_export_2014-2025.csv	row 1277	loaded	2024	146	146,WDCOOP,10309,FERRIS,RONALD,19590103,05/29/2024,07:07,Battle Creek,A,1,Y,Y,T ROOS,OTO-5531,01/16/2024,-10,5,10,30,35,20,40,-10,-5,10,10,45,80,55
1249	PSMT_export_2014-2025.csv	row 1278	loaded	2024	147	147,WDCOOP,10323,NISSEN,LARRY,19670322,05/29/2024,07:13,Battle Creek,A,3,Y,Y,J CLARK,OTO-5531,01/16/2024,0,5,0,25,35,50,55,25,10,0,20,30,55,45
1250	PSMT_export_2014-2025.csv	row 1279	loaded	2024	148	148,WDCOOP,10328,PITHAN,SHANE,19840708,05/29/2024,07:19,Battle Creek,A,14,Y,Y,M DAHL,OTO-5531,01/16/2024,-10,20,-5,15,30,15,25,-5,-5,5,25,35,35,55
1251	PSMT_export_2014-2025.csv	row 1280	loaded	2024	149	149,WDCOOP,10331,RICKERS,ELDON,19870102,05/29/2024,07:24,Battle Creek,A,3,Y,Y,J CLARK,OTO-5531,01/16/2024,15,15,-5,20,15,45,-5,5,0,0,10,15,30,35
1252	PSMT_export_2014-2025.csv	row 1281	loaded	2024	150	150,WDCOOP,10339,TIGGES,NATHAN,19620726,05/29/2024,07:29,Battle Creek,A,15,Y,Y,J CLARK,OTO-5531,01/16/2024,10,10,15,25,50,70,35,-10,10,10,15,25,0,15
1253	PSMT_export_2014-2025.csv	row 1282	loaded	2024	151	151,WDCOOP,10342,VONNAHME,ERIC,19780613,05/29/2024,07:37,Battle Creek,A,3,N,Y,T ROOS,OTO-5531,01/16/2024,10,5,5,15,5,25,25,10,5,15,10,15,60,65
1254	PSMT_export_2014-2025.csv	row 1283	loaded	2025	1	1,WDCOOP,10199,BOYSEN,TYLER,19930321,04/11/2025,06:40,Holstein,A,1,Y,Y,M DAHL,OTO-5531,01/08/2025,30,10,10,15,10,35,20,0,10,15,-99,35,-10,15
1255	PSMT_export_2014-2025.csv	row 1284	loaded	2025	2	2,WDCOOP,10390,CARSTENS,LOGAN,19890408,04/11/2025,06:49,Holstein,B,14,N,Y,J CLARK,OTO-5531,01/08/2025,15,0,5,15,15,40,40,5,10,5,10,15,15,20
1256	PSMT_export_2014-2025.csv	row 1285	loaded	2025	3	3,WDCOOP,10096,CARSTENS,RANDY,19840923,04/11/2025,06:54,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/08/2025,5,-5,5,15,15,10,25,10,-10,0,20,40,20,10
1257	PSMT_export_2014-2025.csv	row 1286	loaded	2025	4	4,WDCOOP,10146,CHRISTIANSEN,NEIL,19800303,04/11/2025,06:58,Holstein,A,2,N,Y,T ROOS,OTO-5531,01/08/2025,15,-5,5,30,25,40,25,10,0,10,25,20,20,25
1258	PSMT_export_2014-2025.csv	row 1287	loaded	2025	5	5,WDCOOP,10037,DETHLEFSEN,LUIS,19690622,04/11/2025,07:08,Holstein,A,0,Y,Y,J CLARK,OTO-5531,01/08/2025,-5,5,5,25,20,25,50,0,15,10,25,25,60,40
1259	PSMT_export_2014-2025.csv	row 1288	loaded	2025	6	6,WDCOOP,10078,EISCHEID,VERNON,19751026,04/11/2025,07:14,Holstein,A,0,Y,Y,J CLARK,OTO-5531,01/08/2025,20,10,10,40,10,55,30,20,5,20,10,35,0,25
1260	PSMT_export_2014-2025.csv	row 1289	loaded	2025	7	7,WDCOOP,10286,EVERS,CLINT,19800109,04/11/2025,07:18,Holstein,A,3,N,Y,J CLARK,OTO-5531,01/08/2025,15,5,-10,20,30,25,15,20,5,15,35,30,40,30
1261	PSMT_export_2014-2025.csv	row 1290	loaded	2025	8	8,WDCOOP,10185,EVERS,JULIE,19740801,04/11/2025,07:26,Holstein,A,0,N,Y,T ROOS,OTO-5531,01/08/2025,5,10,10,10,25,65,70,10,0,5,15,25,55,40
1262	PSMT_export_2014-2025.csv	row 1291	loaded	2025	9	9,WDCOOP,10368,FLINK,GARRETT,19760214,04/11/2025,07:32,Holstein,A,1,Y,Y,T ROOS,OTO-5531,01/08/2025,5,10,0,15,20,25,25,5,5,5,25,15,35,50
1263	PSMT_export_2014-2025.csv	row 1292	loaded	2025	10	10,WDCOOP,10285,GRELL,STEVEN,19880306,04/11/2025,07:36,Holstein,A,0,Y,Y,J CLARK,OTO-5531,01/08/2025,5,10,5,10,5,-5,5,0,10,-5,0,25,20,25
1264	PSMT_export_2014-2025.csv	row 1293	loaded	2025	11	11,WDCOOP,10375,HAMANN,WADE,19841210,04/11/2025,07:41,Holstein,A,4,N,Y,M DAHL,OTO-5531,01/08/2025,10,10,0,15,15,40,30,10,5,5,15,15,20,15
1265	PSMT_export_2014-2025.csv	row 1294	loaded	2025	12	12,WDCOOP,10362,HEIMAN,NEIL,19920407,04/11/2025,07:46,Holstein,A,1,Y,Y,T ROOS,OTO-5531,01/08/2025,0,0,0,15,5,5,5,10,5,5,10,15,20,25
1266	PSMT_export_2014-2025.csv	row 1295	loaded	2025	13	13,WDCOOP,10053,HINRICHSEN,KAYLA,19670301,04/11/2025,07:52,Holstein,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,15,-5,5,15,30,30,40,10,20,5,15,45,40,35
1267	PSMT_export_2014-2025.csv	row 1296	loaded	2025	14	14,WDCOOP,10367,LAHR,GLENN,19700623,04/11/2025,07:58,Holstein,A,2,N,Y,J CLARK,OTO-5531,01/08/2025,0,15,5,25,30,55,35,5,5,-5,35,15,40,40
1268	PSMT_export_2014-2025.csv	row 1297	loaded	2025	15	15,WDCOOP,10126,LANGHOLDT,CRAIG,19761205,04/11/2025,08:08,Holstein,A,3,N,Y,M DAHL,OTO-5531,01/08/2025,25,-5,5,25,50,15,15,15,25,10,25,35,60,30
1269	PSMT_export_2014-2025.csv	row 1298	loaded	2025	16	16,WDCOOP,10365,LENZ,TRAVIS,19850706,04/11/2025,08:11,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/08/2025,5,5,0,15,15,35,35,5,20,5,10,15,20,20
1270	PSMT_export_2014-2025.csv	row 1299	loaded	2025	17	17,WDCOOP,10363,MOHR,TRAVIS,19890404,04/11/2025,08:17,Holstein,A,15,N,Y,J CLARK,OTO-5531,01/08/2025,10,10,0,10,25,40,30,15,5,5,10,5,45,50
1271	PSMT_export_2014-2025.csv	row 1300	loaded	2025	18	18,WDCOOP,10289,PICKETT,TODD,19791206,04/11/2025,08:25,Holstein,A,15,Y,Y,J CLARK,OTO-5531,01/08/2025,-10,5,5,20,20,20,15,-10,0,5,15,30,35,20
1272	PSMT_export_2014-2025.csv	row 1301	loaded	2025	19	19,WDCOOP,10143,PUDENZ,ANGELA,19821111,04/11/2025,08:29,Holstein,A,0,Y,Y,J CLARK,OTO-5531,01/08/2025,-5,5,0,25,25,45,30,5,-10,20,35,45,30,50
1273	PSMT_export_2014-2025.csv	row 1302	loaded	2025	20	20,WDCOOP,10196,REIMERS,JULIE,19870802,04/11/2025,08:35,Holstein,A,2,Y,Y,J CLARK,OTO-5531,01/08/2025,-5,10,0,15,30,45,45,-5,10,0,10,20,10,40
1274	PSMT_export_2014-2025.csv	row 1303	loaded	2025	21	21,WDCOOP,10054,REYES,NEIL,19731124,04/11/2025,08:44,Holstein,A,4,Y,Y,M DAHL,OTO-5531,01/08/2025,25,5,0,15,25,45,50,10,0,5,20,20,50,30
1275	PSMT_export_2014-2025.csv	row 1304	loaded	2025	22	22,WDCOOP,10052,ROHWER,JUAN,19590408,04/11/2025,08:46,Holstein,A,1,Y,Y,M DAHL,OTO-5531,01/08/2025,20,0,20,40,30,45,40,5,5,5,35,10,50,40
1276	PSMT_export_2014-2025.csv	row 1305	loaded	2025	23	23,WDCOOP,10043,SCHMITZ,RONALD,19600226,04/11/2025,08:53,Holstein,A,14,Y,Y,J CLARK,OTO-5531,01/08/2025,10,5,0,30,30,35,25,10,5,15,40,55,55,60
1277	PSMT_export_2014-2025.csv	row 1306	loaded	2025	24	24,WDCOOP,10038,SCHROEDER,DUANE,19610719,04/11/2025,09:00,Holstein,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,10,10,15,30,25,50,60,-10,30,20,30,50,30,40
1278	PSMT_export_2014-2025.csv	row 1307	loaded	2025	25	25,WDCOOP,10163,THIESSEN,ROGER,19690518,04/11/2025,09:05,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/08/2025,30,0,15,25,20,25,40,25,0,0,25,40,75,50
1279	PSMT_export_2014-2025.csv	row 1308	loaded	2025	26	26,WDCOOP,10348,UHL,GERALD,20020908,04/11/2025,09:10,Holstein,A,1,Y,Y,M DAHL,OTO-5531,01/08/2025,10,0,0,5,20,35,30,0,10,-10,10,5,15,15
1280	PSMT_export_2014-2025.csv	row 1309	loaded	2025	27	27,WDCOOP,10183,UMLAND,RANDY,19630220,04/11/2025,09:18,Holstein,A,1,Y,Y,T ROOS,OTO-5531,01/08/2025,10,5,10,20,25,30,55,0,15,10,30,25,40,50
1281	PSMT_export_2014-2025.csv	row 1310	loaded	2025	28	28,WDCOOP,10099,WIEDERIN,DENNIS,19680217,04/11/2025,09:23,Holstein,A,4,Y,Y,J CLARK,OTO-5531,01/08/2025,10,30,20,40,15,45,25,5,10,20,20,40,15,15
1282	PSMT_export_2014-2025.csv	row 1311	loaded	2025	29	29,WDCOOP,10391,WINTER,CHAD,19940313,04/11/2025,09:31,Holstein,B,14,N,Y,M DAHL,OTO-5531,01/08/2025,15,0,-5,5,5,20,25,5,0,0,10,5,5,5
1283	PSMT_export_2014-2025.csv	row 1312	loaded	2025	30	30,WDCOOP,10353,YOST,CURTIS,19730529,04/11/2025,09:37,Holstein,A,15,Y,Y,T ROOS,OTO-5531,01/08/2025,20,0,5,30,45,55,50,10,-10,10,10,30,25,40
1284	PSMT_export_2014-2025.csv	row 1313	loaded	2025	31	31,WDCOOP,10070,CASTILLO,AUSTIN,19710801,04/18/2025,06:40,Schleswig,A,2,N,Y,M DAHL,OTO-5531,01/08/2025,5,15,10,-5,45,40,35,-5,25,15,30,35,20,40
1285	PSMT_export_2014-2025.csv	row 1314	loaded	2025	32	32,WDCOOP,10179,CASTILLO,LUIS,19810516,04/18/2025,06:46,Schleswig,A,1,Y,Y,J CLARK,OTO-5531,01/08/2025,5,30,5,35,0,35,20,15,20,20,30,20,50,55
1286	PSMT_export_2014-2025.csv	row 1315	loaded	2025	33	33,WDCOOP,10148,CONOVER,HEATHER,19840427,04/18/2025,06:55,Schleswig,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,-10,15,10,15,10,20,20,5,-5,15,15,25,40,35
1287	PSMT_export_2014-2025.csv	row 1316	loaded	2025	34	34,WDCOOP,10027,DOYLE,MEGAN,19590911,04/18/2025,07:02,Schleswig,A,14,N,Y,M DAHL,OTO-5531,01/08/2025,5,25,15,30,20,35,15,-10,5,-5,20,25,65,25
1288	PSMT_export_2014-2025.csv	row 1317	loaded	2025	35	35,WDCOOP,10016,FRIEDRICHSEN,ERIC,19610726,04/18/2025,07:08,Schleswig,A,15,Y,Y,J CLARK,OTO-5531,01/08/2025,-5,0,0,30,15,30,35,10,0,20,10,30,50,40
1289	PSMT_export_2014-2025.csv	row 1318	loaded	2025	36	36,WDCOOP,10014,GOSCH,VERNON,19591201,04/18/2025,07:14,Schleswig,A,15,Y,Y,M DAHL,OTO-5531,01/08/2025,0,10,15,25,50,70,70,0,-5,45,75,999,95,999
1290	PSMT_export_2014-2025.csv	row 1319	loaded	2025	37	37,WDCOOP,10113,HANSEN,NATHAN,19870726,04/18/2025,07:18,Schleswig,A,1,Y,Y,M DAHL,OTO-5531,01/08/2025,30,-5,0,20,20,30,50,0,5,0,15,20,15,35
1291	PSMT_export_2014-2025.csv	row 1320	loaded	2025	38	38,WDCOOP,10141,IRLBECK,RONALD,19750723,04/18/2025,07:24,Schleswig,A,1,N,Y,T ROOS,OTO-5531,01/08/2025,5,0,0,25,20,35,55,5,0,5,25,35,25,0
1292	PSMT_export_2014-2025.csv	row 1321	loaded	2025	39	39,WDCOOP,10084,KRUSE,SCOTT,19691020,04/18/2025,07:30,Schleswig,A,4,N,Y,J CLARK,OTO-5531,01/08/2025,0,10,30,40,30,55,35,20,-5,5,45,45,40,20
1293	PSMT_export_2014-2025.csv	row 1322	loaded	2025	40	40,WDCOOP,10138,LAHR,DENISE,19770723,04/18/2025,07:37,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/08/2025,25,20,5,15,20,35,50,5,0,5,30,30,65,50
1294	PSMT_export_2014-2025.csv	row 1323	loaded	2025	41	41,WDCOOP,10119,LORENZEN,PAMELA,19751218,04/18/2025,07:43,Schleswig,A,15,N,Y,T ROOS,OTO-5531,01/08/2025,10,-5,10,30,20,40,30,20,-10,-10,20,20,35,55
1295	PSMT_export_2014-2025.csv	row 1324	loaded	2025	42	42,WDCOOP,10089,MORALES,KEVIN,19711021,04/18/2025,07:48,Schleswig,A,1,N,Y,M DAHL,OTO-5531,01/08/2025,-5,-10,-10,15,35,60,30,10,15,5,40,15,45,50
1296	PSMT_export_2014-2025.csv	row 1325	loaded	2025	43	43,WDCOOP,10188,NAEVE,HANNAH,19740602,04/18/2025,07:56,Schleswig,A,15,Y,Y,T ROOS,OTO-5531,01/08/2025,0,10,10,20,20,20,15,0,15,0,35,15,60,60
1297	PSMT_export_2014-2025.csv	row 1326	loaded	2025	44	44,WDCOOP,10387,NEUMANN,LEON,19920722,04/18/2025,08:02,Schleswig,B,15,N,Y,M DAHL,OTO-5531,01/08/2025,10,10,-5,5,20,30,35,15,5,10,15,20,20,20
1298	PSMT_export_2014-2025.csv	row 1327	loaded	2025	45	45,WDCOOP,10187,PUDENZ,DEBRA,19860421,04/18/2025,08:04,Schleswig,A,15,Y,Y,T ROOS,OTO-5531,01/08/2025,0,-5,-5,30,10,30,10,25,0,-5,10,30,30,40
1299	PSMT_export_2014-2025.csv	row 1328	loaded	2025	46	46,WDCOOP,10372,REIMERS,ERIC,19920607,04/18/2025,08:11,Schleswig,A,0,N,Y,J CLARK,OTO-5531,01/08/2025,10,5,-5,10,5,20,10,5,10,0,15,10,20,30
1300	PSMT_export_2014-2025.csv	row 1329	loaded	2025	47	47,WDCOOP,10392,REYES,KAYLA,19880720,04/18/2025,08:17,Schleswig,B,14,Y,Y,T ROOS,OTO-5531,01/08/2025,15,10,0,15,10,25,20,5,5,5,20,15,25,25
1301	PSMT_export_2014-2025.csv	row 1330	loaded	2025	48	48,WDCOOP,10352,RICKERS,JORGE,19830620,04/18/2025,08:25,Schleswig,A,15,Y,Y,M DAHL,OTO-5531,01/08/2025,15,5,-5,20,15,45,40,5,-5,5,15,20,15,45
1302	PSMT_export_2014-2025.csv	row 1331	loaded	2025	49	49,WDCOOP,10046,RICKERS,LARRY,19590323,04/18/2025,08:29,Schleswig,A,2,Y,Y,J CLARK,OTO-5531,01/08/2025,5,25,10,45,20,30,55,-5,-10,5,25,50,55,55
1303	PSMT_export_2014-2025.csv	row 1332	loaded	2025	50	50,WDCOOP,10155,SCHAU,JASON,19860617,04/18/2025,08:35,Schleswig,A,1,Y,Y,T ROOS,OTO-5531,01/08/2025,5,5,5,30,0,40,10,-10,10,0,5,20,10,15
1304	PSMT_export_2014-2025.csv	row 1333	loaded	2025	51	51,WDCOOP,10024,SCHROEDER,ADAM,19660710,04/18/2025,08:40,Schleswig,A,2,Y,Y,T ROOS,OTO-5531,01/08/2025,-5,-10,15,30,15,30,55,10,5,10,25,30,50,65
1305	PSMT_export_2014-2025.csv	row 1334	loaded	2025	52	52,WDCOOP,10377,SCHROEDER,RONALD,20020125,04/18/2025,08:48,Schleswig,A,0,N,Y,J CLARK,OTO-5531,01/08/2025,-5,5,0,0,5,5,10,10,5,-5,15,5,20,15
1306	PSMT_export_2014-2025.csv	row 1335	loaded	2025	53	53,WDCOOP,10212,SEGEBART,CARLOS,19890328,04/18/2025,08:52,Schleswig,A,0,Y,Y,M DAHL,OTO-5531,01/08/2025,10,-5,0,25,15,10,30,15,15,0,10,15,30,25
1307	PSMT_export_2014-2025.csv	row 1336	loaded	2025	54	54,WDCOOP,10194,THIESSEN,AUSTIN,19800127,04/18/2025,09:00,Schleswig,A,14,Y,Y,J CLARK,OTO-5531,01/08/2025,30,15,5,20,20,30,20,15,10,0,20,30,5,5
1308	PSMT_export_2014-2025.csv	row 1337	loaded	2025	55	55,WDCOOP,10176,UMLAND,GARRETT,19910707,04/18/2025,09:05,Schleswig,A,4,N,Y,M DAHL,OTO-5531,01/08/2025,15,15,5,35,40,10,35,5,15,15,20,20,15,10
1309	PSMT_export_2014-2025.csv	row 1338	loaded	2025	56	56,WDCOOP,10036,UNTIEDT,AUSTIN,19571202,04/18/2025,09:13,Schleswig,A,1,Y,Y,T ROOS,OTO-5531,01/08/2025,20,10,5,15,45,50,50,5,-5,20,10,30,30,15
1310	PSMT_export_2014-2025.csv	row 1339	loaded	2025	57	57,WDCOOP,10389,WENGER,AUSTIN,20050625,04/18/2025,09:17,Schleswig,B,14,N,Y,T ROOS,OTO-5531,01/08/2025,10,10,-5,5,5,10,5,10,5,0,10,15,5,0
1311	PSMT_export_2014-2025.csv	row 1340	loaded	2025	58	58,WDCOOP,10064,BUELT,PAMELA,19761107,04/21/2025,06:40,Galva,A,15,Y,Y,J CLARK,OTO-5531,01/08/2025,15,20,5,20,30,50,55,0,10,5,20,30,35,45
1312	PSMT_export_2014-2025.csv	row 1341	loaded	2025	59	59,WDCOOP,10061,EHLERS,MERLIN,19660814,04/21/2025,06:49,Galva,A,2,Y,Y,J CLARK,OTO-5531,01/08/2025,15,0,0,35,50,30,70,5,-5,25,35,40,60,55
1313	PSMT_export_2014-2025.csv	row 1342	loaded	2025	60	60,WDCOOP,10122,FRAHM,SHANE,19790211,04/21/2025,06:52,Galva,A,0,Y,Y,J CLARK,OTO-5531,01/08/2025,-5,0,10,15,10,35,40,-5,0,10,10,25,5,-5
1314	PSMT_export_2014-2025.csv	row 1343	loaded	2025	61	61,WDCOOP,10080,HALLIGAN,TYLER,19590614,04/21/2025,06:58,Galva,A,0,Y,Y,T ROOS,OTO-5531,01/08/2025,20,10,10,25,20,60,15,5,-10,-10,20,25,65,70
1315	PSMT_export_2014-2025.csv	row 1344	loaded	2025	62	62,WDCOOP,10168,INGWERSEN,RUSSELL,19860609,04/21/2025,07:06,Galva,A,0,Y,Y,J CLARK,OTO-5531,01/08/2025,10,15,5,5,30,10,15,20,10,5,5,15,20,15
1316	PSMT_export_2014-2025.csv	row 1345	loaded	2025	63	63,WDCOOP,10154,KETTLER,TRAVIS,19861012,04/21/2025,07:12,Galva,A,14,N,Y,M DAHL,OTO-5531,01/08/2025,0,15,0,15,10,35,20,25,-5,10,25,30,35,30
1317	PSMT_export_2014-2025.csv	row 1346	loaded	2025	64	64,WDCOOP,10297,KUEHL,MERLIN,19780126,04/21/2025,07:19,Galva,A,15,Y,Y,J CLARK,OTO-5531,01/08/2025,-5,0,15,15,30,50,35,5,0,0,0,35,30,40
1318	PSMT_export_2014-2025.csv	row 1347	loaded	2025	65	65,WDCOOP,10359,MOHR,LEON,19940807,04/21/2025,07:25,Galva,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,5,10,-5,20,5,20,5,10,5,10,15,10,25,15
1319	PSMT_export_2014-2025.csv	row 1348	loaded	2025	66	66,WDCOOP,10066,RIESBERG,LAVERN,19581102,04/21/2025,07:32,Galva,A,4,N,Y,T ROOS,OTO-5531,01/08/2025,20,-5,15,20,40,60,40,-5,10,25,10,15,65,55
1320	PSMT_export_2014-2025.csv	row 1349	loaded	2025	67	67,WDCOOP,10075,SIEVERS,ALAN,19670904,04/21/2025,07:37,Galva,A,2,N,Y,M DAHL,OTO-5531,01/08/2025,10,-10,5,30,30,40,20,25,5,25,20,40,45,50
1321	PSMT_export_2014-2025.csv	row 1350	loaded	2025	68	68,WDCOOP,10193,STRUCK,RONALD,19811124,04/21/2025,07:43,Galva,A,2,N,Y,J CLARK,OTO-5531,01/08/2025,5,-5,0,10,20,10,25,5,-5,-5,5,15,45,30
1322	PSMT_export_2014-2025.csv	row 1351	loaded	2025	69	69,WDCOOP,10029,TEUT,TODD,19590422,04/21/2025,07:47,Galva,A,1,Y,Y,T ROOS,OTO-5531,01/08/2025,5,0,10,20,50,65,80,25,5,0,40,20,80,75
1323	PSMT_export_2014-2025.csv	row 1352	loaded	2025	70	70,WDCOOP,10103,TIEFENTHALER,KEVIN,19710128,04/21/2025,07:53,Galva,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,-10,5,15,5,30,50,65,20,10,10,35,45,45,35
1324	PSMT_export_2014-2025.csv	row 1353	loaded	2025	71	71,WDCOOP,10019,UMLAND,RYAN,19650403,04/21/2025,07:58,Galva,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,15,15,10,25,30,30,15,30,15,15,35,35,55,70
1325	PSMT_export_2014-2025.csv	row 1354	loaded	2025	72	72,WDCOOP,10191,VEGA,JUAN,19851212,04/21/2025,08:04,Galva,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,10,15,10,5,20,40,20,5,0,15,10,40,10,25
1326	PSMT_export_2014-2025.csv	row 1355	loaded	2025	73	73,WDCOOP,10191,VOLLMAR,JASON,19880314,04/21/2025,08:10,Galva,A,15,Y,Y,J CLARK,OTO-5531,01/08/2025,5,10,0,5,20,20,20,5,-5,-5,15,15,35,30
1327	PSMT_export_2014-2025.csv	row 1356	loaded	2025	74	74,WDCOOP,10130,WESSEL,KENNETH,19691013,04/21/2025,08:16,Galva,A,4,Y,Y,M DAHL,OTO-5531,01/08/2025,5,0,15,25,10,40,45,15,5,5,15,40,45,45
1328	PSMT_export_2014-2025.csv	row 1357	loaded	2025	75	75,WDCOOP,10296,WULF,DOUG,19930116,04/21/2025,08:22,Galva,A,0,N,Y,J CLARK,OTO-5531,01/08/2025,15,5,-5,10,15,25,20,5,10,-5,10,20,25,30
1329	PSMT_export_2014-2025.csv	row 1358	loaded	2025	76	76,WDCOOP,10354,ZOBEL,KEVIN,19830108,04/21/2025,08:31,Galva,A,4,Y,Y,T ROOS,OTO-5531,01/08/2025,0,0,5,20,30,25,35,10,10,0,5,20,10,10
1330	PSMT_export_2014-2025.csv	row 1359	loaded	2025	77	77,WDCOOP,10166,BUBKE,RUSSELL,19720602,04/28/2025,06:41,Cushing,A,1,Y,Y,J CLARK,OTO-5531,01/08/2025,5,5,5,15,30,60,60,15,5,15,30,30,55,65
1331	PSMT_export_2014-2025.csv	row 1360	loaded	2025	78	78,WDCOOP,10211,CARSTENS,LARRY,19860625,04/28/2025,06:49,Cushing,A,14,N,Y,M DAHL,OTO-5531,01/08/2025,0,-5,-5,5,25,30,-5,20,10,5,10,20,15,15
1332	PSMT_export_2014-2025.csv	row 1361	loaded	2025	79	79,WDCOOP,10085,DOSE,BRUCE,19700925,04/28/2025,06:56,Cushing,A,15,N,Y,T ROOS,OTO-5531,01/08/2025,15,5,-5,15,20,35,25,0,25,15,25,45,45,75
1333	PSMT_export_2014-2025.csv	row 1362	loaded	2025	80	80,WDCOOP,10386,EKSTROM,CHERYL,19830205,04/28/2025,07:00,Cushing,B,14,N,Y,T ROOS,OTO-5531,01/08/2025,5,5,0,10,15,40,35,10,10,-5,5,15,20,25
1334	PSMT_export_2014-2025.csv	row 1363	loaded	2025	81	81,WDCOOP,10093,GOTTO,TONY,19830805,04/28/2025,07:06,Cushing,A,3,N,Y,M DAHL,OTO-5531,01/08/2025,0,-10,-5,15,30,25,10,10,0,5,25,-5,5,15
1335	PSMT_export_2014-2025.csv	row 1364	loaded	2025	82	82,WDCOOP,10380,HAAS,LYLE,19570820,04/28/2025,07:10,Cushing,A,0,Y,Y,M DAHL,OTO-5531,01/08/2025,5,15,10,25,25,55,55,5,5,15,10,25,55,65
1336	PSMT_export_2014-2025.csv	row 1365	loaded	2025	83	83,WDCOOP,10356,LAHR,KEVIN,19820515,04/28/2025,07:16,Cushing,A,15,N,Y,M DAHL,OTO-5531,01/08/2025,15,-10,10,-5,10,20,15,20,10,20,20,10,25,0
1337	PSMT_export_2014-2025.csv	row 1366	loaded	2025	84	84,WDCOOP,10350,LEINEN,JESSICA,19700218,04/28/2025,07:22,Cushing,A,4,Y,Y,M DAHL,OTO-5531,01/08/2025,-10,-10,-5,10,20,45,35,20,0,0,25,10,50,55
1338	PSMT_export_2014-2025.csv	row 1367	loaded	2025	85	85,WDCOOP,10056,LENZ,JULIE,19640502,04/28/2025,07:31,Cushing,A,15,N,Y,M DAHL,OTO-5531,01/08/2025,15,-10,10,40,20,55,55,15,-10,5,20,30,55,55
1339	PSMT_export_2014-2025.csv	row 1368	loaded	2025	86	86,WDCOOP,10035,MURPHY,DYLAN,19650624,04/28/2025,07:35,Cushing,A,2,Y,Y,M DAHL,OTO-5531,01/08/2025,10,-10,10,5,35,70,75,5,5,10,0,40,60,25
1340	PSMT_export_2014-2025.csv	row 1369	loaded	2025	87	87,WDCOOP,10200,NEPPL,DOUG,19810517,04/28/2025,07:43,Cushing,A,2,Y,Y,J CLARK,OTO-5531,01/08/2025,-5,15,-5,30,15,40,25,5,10,5,10,30,5,35
1341	PSMT_export_2014-2025.csv	row 1370	loaded	2025	88	88,WDCOOP,10057,OHLENDORF,AMY,19630206,04/28/2025,07:48,Cushing,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,5,15,5,10,30,40,20,-10,5,5,30,30,65,65
1342	PSMT_export_2014-2025.csv	row 1371	loaded	2025	89	89,WDCOOP,10170,PITHAN,TONY,19861111,04/28/2025,07:54,Cushing,A,15,N,Y,J CLARK,OTO-5531,01/08/2025,0,5,-10,15,25,45,40,-10,0,-5,30,30,25,10
1343	PSMT_export_2014-2025.csv	row 1372	loaded	2025	90	90,WDCOOP,10173,REIMERS,CODY,19890122,04/28/2025,08:00,Cushing,A,3,Y,Y,M DAHL,OTO-5531,01/08/2025,25,10,10,25,25,10,5,15,25,10,30,25,30,30
1344	PSMT_export_2014-2025.csv	row 1373	loaded	2025	91	91,WDCOOP,10379,VEGA,SCOTT,20020917,04/28/2025,08:08,Cushing,A,3,N,Y,M DAHL,OTO-5531,01/08/2025,10,5,0,15,15,0,15,10,10,-5,10,10,15,20
1345	PSMT_export_2014-2025.csv	row 1374	loaded	2025	92	92,WDCOOP,10172,WIEDERIN,JUAN,19720807,04/28/2025,08:14,Cushing,A,1,Y,Y,J CLARK,OTO-5531,01/08/2025,15,-5,5,5,25,0,5,-10,15,5,25,15,40,45
1346	PSMT_export_2014-2025.csv	row 1375	loaded	2025	93	93,WDCOOP,10280,WULF,BLAKE,19880711,04/28/2025,08:19,Cushing,A,1,Y,Y,J CLARK,OTO-5531,01/08/2025,10,-5,-5,15,15,30,45,0,0,0,20,15,25,35
1347	PSMT_export_2014-2025.csv	row 1376	loaded	2025	94	94,WDCOOP,10206,WULF,LARRY,19781016,04/28/2025,08:23,Cushing,A,14,Y,Y,J CLARK,OTO-5531,01/08/2025,10,0,15,20,25,20,40,5,0,10,15,10,20,30
1348	PSMT_export_2014-2025.csv	row 1377	loaded	2025	95	95,WDCOOP,10179,CASTILLO,LUIS,19810516,05/07/2025,06:42,Clinic,R,16,N,Y,T ROOS,GSI-18114,01/08/2025,5,30,5,35,0,35,20,10,20,20,35,25,50,55
1349	PSMT_export_2014-2025.csv	row 1378	loaded	2025	96	96,WDCOOP,10222,BUELT,STACY,19610808,05/12/2025,06:42,Ricketts,A,1,Y,Y,J CLARK,OTO-5531,01/08/2025,0,25,15,30,30,40,50,-5,15,15,45,25,40,45
1350	PSMT_export_2014-2025.csv	row 1379	loaded	2025	97	97,WDCOOP,10229,GOETTSCH,ROSA,19700322,05/12/2025,06:48,Ricketts,A,2,N,Y,M DAHL,OTO-5531,01/08/2025,10,15,10,20,20,25,35,5,15,5,25,40,30,30
1351	PSMT_export_2014-2025.csv	row 1380	loaded	2025	98	98,WDCOOP,10234,HAMANN,DUSTIN,19921030,05/12/2025,06:52,Ricketts,A,14,N,Y,J CLARK,OTO-5531,01/08/2025,25,15,-5,20,15,30,35,5,0,10,30,40,25,15
1352	PSMT_export_2014-2025.csv	row 1381	loaded	2025	99	99,WDCOOP,10239,JEPSEN,DOUG,19660117,05/12/2025,07:02,Ricketts,A,1,N,Y,T ROOS,OTO-5531,01/08/2025,20,-5,5,10,40,55,50,-10,-10,5,10,25,25,5
1353	PSMT_export_2014-2025.csv	row 1382	loaded	2025	100	100,WDCOOP,10245,LUDWIG,DARRELL,19620313,05/12/2025,07:06,Ricketts,A,1,Y,Y,J CLARK,OTO-5531,01/08/2025,0,0,15,30,30,40,55,0,5,5,25,30,75,65
1354	PSMT_export_2014-2025.csv	row 1383	loaded	2025	101	101,WDCOOP,10250,MORALES,HECTOR,19830202,05/12/2025,07:12,Ricketts,A,14,Y,Y,T ROOS,OTO-5531,01/08/2025,20,5,5,10,15,40,25,10,-10,10,20,50,40,10
1355	PSMT_export_2014-2025.csv	row 1384	loaded	2025	102	102,WDCOOP,10251,MORDHORST,GLENN,19640308,05/12/2025,07:17,Ricketts,A,2,Y,Y,J CLARK,OTO-5531,01/08/2025,-10,5,10,35,70,65,45,-5,20,5,20,25,25,20
1356	PSMT_export_2014-2025.csv	row 1385	loaded	2025	103	103,WDCOOP,10255,NISSEN,MELISSA,19790909,05/12/2025,07:25,Ricketts,A,2,Y,Y,M DAHL,OTO-5531,01/08/2025,10,10,15,35,30,45,50,10,0,10,10,15,45,55
1357	PSMT_export_2014-2025.csv	row 1386	loaded	2025	104	104,WDCOOP,10257,OTTO,LAVERN,19570716,05/12/2025,07:32,Ricketts,A,1,Y,Y,M DAHL,OTO-5531,01/08/2025,30,15,15,15,40,50,40,10,25,15,20,25,50,30
1358	PSMT_export_2014-2025.csv	row 1387	loaded	2025	105	105,WDCOOP,10266,SCHELLE,GERALD,19900316,05/12/2025,07:37,Ricketts,A,0,Y,Y,T ROOS,OTO-5531,01/08/2025,20,10,0,20,10,30,20,10,30,5,10,5,50,30
1359	PSMT_export_2014-2025.csv	row 1388	loaded	2025	106	106,WDCOOP,10268,SIEVERS,JEFFREY,19630511,05/12/2025,07:42,Ricketts,A,3,N,Y,M DAHL,OTO-5531,01/08/2025,20,15,15,15,50,50,50,15,15,5,10,40,50,80
1360	PSMT_export_2014-2025.csv	row 1389	loaded	2025	107	107,WDCOOP,10270,THIESSEN,RUSSELL,19640326,05/12/2025,07:47,Ricketts,A,3,Y,Y,M DAHL,OTO-5531,01/08/2025,15,15,25,10,25,65,45,-10,25,5,30,25,45,25
1361	PSMT_export_2014-2025.csv	row 1390	loaded	2025	108	108,WDCOOP,10274,UNTIEDT,RONALD,19620610,05/12/2025,07:54,Ricketts,A,1,Y,Y,J CLARK,OTO-5531,01/08/2025,20,0,10,20,35,40,40,20,0,5,30,30,65,60
1362	PSMT_export_2014-2025.csv	row 1391	loaded	2025	109	109,WDCOOP,10154,KETTLER,TRAVIS,19861012,05/13/2025,06:41,Clinic,R,14,N,Y,T ROOS,GSI-18114,01/08/2025,0,15,0,15,10,35,20,20,-5,0,20,25,35,30
1363	PSMT_export_2014-2025.csv	row 1392	loaded	2025	110	110,WDCOOP,10219,ANDERSEN,CARLOS,19750320,05/19/2025,06:40,Kiron,A,3,N,Y,J CLARK,OTO-5531,01/08/2025,15,-5,0,30,20,45,20,15,20,5,10,30,40,60
1364	PSMT_export_2014-2025.csv	row 1393	loaded	2025	111	111,WDCOOP,10227,EKSTROM,BRITTANY,19790301,05/19/2025,06:47,Kiron,A,1,Y,Y,J CLARK,OTO-5531,01/08/2025,25,10,-10,20,30,35,15,15,5,-5,10,30,30,20
1365	PSMT_export_2014-2025.csv	row 1394	loaded	2025	112	112,WDCOOP,10230,GOTTO,HECTOR,19740813,05/19/2025,06:56,Kiron,A,15,N,Y,T ROOS,OTO-5531,01/08/2025,15,0,0,25,15,25,35,-10,-10,0,15,25,50,40
1366	PSMT_export_2014-2025.csv	row 1395	loaded	2025	113	113,WDCOOP,10233,GRELL,CHAD,19610827,05/19/2025,07:02,Kiron,A,2,N,Y,J CLARK,OTO-5531,01/08/2025,15,-5,15,25,15,45,50,25,15,20,35,25,65,60
1367	PSMT_export_2014-2025.csv	row 1396	loaded	2025	114	114,WDCOOP,10238,JEPSEN,AMY,19661120,05/19/2025,07:05,Kiron,A,1,Y,Y,M DAHL,OTO-5531,01/08/2025,-10,-10,10,20,10,30,30,15,15,10,-5,45,60,55
1368	PSMT_export_2014-2025.csv	row 1397	loaded	2025	115	115,WDCOOP,10247,MAHNKE,SHANE,19860719,05/19/2025,07:12,Kiron,A,14,Y,Y,J CLARK,OTO-5531,01/08/2025,0,5,0,10,10,30,45,-5,-5,5,0,20,25,30
1369	PSMT_export_2014-2025.csv	row 1398	loaded	2025	116	116,WDCOOP,10249,MEGGERS,DEREK,19740806,05/19/2025,07:18,Kiron,A,3,N,Y,J CLARK,OTO-5531,01/08/2025,5,-10,5,25,20,60,50,0,-5,5,20,25,20,60
1370	PSMT_export_2014-2025.csv	row 1399	loaded	2025	117	117,WDCOOP,10253,MORDHORST,JUAN,19580114,05/19/2025,07:23,Kiron,A,14,Y,Y,T ROOS,OTO-5531,01/08/2025,5,-10,10,40,40,50,55,10,5,10,35,35,40,50
1371	PSMT_export_2014-2025.csv	row 1400	loaded	2025	118	118,WDCOOP,10254,NAEVE,COLTON,19900630,05/19/2025,07:29,Kiron,A,15,Y,Y,J CLARK,OTO-5531,01/08/2025,0,5,-10,15,20,30,35,10,5,10,30,30,20,5
1372	PSMT_export_2014-2025.csv	row 1401	loaded	2025	119	119,WDCOOP,10259,PETERSEN,DALE,19581123,05/19/2025,07:38,Kiron,A,2,Y,Y,J CLARK,OTO-5531,01/08/2025,10,10,25,35,50,45,65,20,0,25,55,40,55,80
1373	PSMT_export_2014-2025.csv	row 1402	loaded	2025	120	120,WDCOOP,10260,PETERSEN,DALE,19870618,05/19/2025,07:42,Kiron,A,14,Y,Y,J CLARK,OTO-5531,01/08/2025,20,25,-5,10,25,15,35,0,5,0,15,20,20,15
1374	PSMT_export_2014-2025.csv	row 1403	loaded	2025	121	121,WDCOOP,10261,REIMERS,LAVERN,19650612,05/19/2025,07:48,Kiron,A,2,Y,Y,M DAHL,OTO-5531,01/08/2025,5,5,5,25,40,50,50,10,10,15,15,30,15,40
1375	PSMT_export_2014-2025.csv	row 1404	loaded	2025	122	122,WDCOOP,10263,RIESBERG,BRENT,19780808,05/19/2025,07:54,Kiron,A,0,Y,Y,J CLARK,OTO-5531,01/08/2025,-5,15,20,20,25,40,20,0,15,5,35,25,35,40
1376	PSMT_export_2014-2025.csv	row 1405	loaded	2025	123	123,WDCOOP,10269,STRUCK,GARY,19650104,05/19/2025,08:02,Kiron,A,14,N,Y,M DAHL,OTO-5531,01/08/2025,-10,-5,-5,15,25,20,50,5,10,5,30,45,-5,15
1377	PSMT_export_2014-2025.csv	row 1406	loaded	2025	124	124,WDCOOP,10273,UMLAND,NEIL,19771121,05/19/2025,08:08,Kiron,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,-10,-10,0,35,30,50,60,5,10,15,15,30,20,30
1378	PSMT_export_2014-2025.csv	row 1407	loaded	2025	125	125,WDCOOP,10275,VOLLMAR,DEBRA,19790528,05/19/2025,08:10,Kiron,A,0,Y,Y,J CLARK,OTO-5531,01/08/2025,10,5,0,15,30,25,25,0,0,10,30,0,20,15
1379	PSMT_export_2014-2025.csv	row 1408	loaded	2025	126	126,WDCOOP,10302,CONOVER,CRAIG,19780913,05/23/2025,06:41,Arthur,A,4,Y,Y,J CLARK,OTO-5531,01/08/2025,15,30,5,15,15,35,35,25,10,5,30,25,45,45
1380	PSMT_export_2014-2025.csv	row 1409	loaded	2025	127	127,WDCOOP,10307,EHLERS,TONY,19710721,05/23/2025,06:50,Arthur,A,14,Y,Y,T ROOS,OTO-5531,01/08/2025,30,-10,5,30,30,45,40,15,15,5,25,35,60,65
1381	PSMT_export_2014-2025.csv	row 1410	loaded	2025	128	128,WDCOOP,10313,GOTTO,LARRY,19720808,05/23/2025,06:52,Arthur,A,14,Y,Y,T ROOS,OTO-5531,01/08/2025,15,0,20,30,20,60,45,5,0,0,30,30,45,40
1382	PSMT_export_2014-2025.csv	row 1411	loaded	2025	129	129,WDCOOP,10315,HALLIGAN,WADE,19711103,05/23/2025,07:00,Arthur,A,2,Y,Y,J CLARK,OTO-5531,01/08/2025,5,5,20,30,40,15,35,-5,-5,20,25,15,15,25
1383	PSMT_export_2014-2025.csv	row 1412	loaded	2025	130	130,WDCOOP,10317,JENSEN,MEGAN,19860623,05/23/2025,07:07,Arthur,A,4,Y,Y,J CLARK,OTO-5531,01/08/2025,20,5,0,10,20,45,40,0,20,5,10,30,40,35
1384	PSMT_export_2014-2025.csv	row 1413	loaded	2025	131	131,WDCOOP,10322,NISSEN,KEVIN,19670315,05/23/2025,07:12,Arthur,A,0,Y,Y,T ROOS,OTO-5531,01/08/2025,15,15,0,25,15,50,65,10,-10,15,15,35,35,40
1385	PSMT_export_2014-2025.csv	row 1414	loaded	2025	132	132,WDCOOP,10327,PICKETT,KRISTIN,19910211,05/23/2025,07:18,Arthur,A,4,N,Y,T ROOS,OTO-5531,01/08/2025,-10,5,0,20,5,40,30,0,10,10,5,10,25,10
1386	PSMT_export_2014-2025.csv	row 1415	loaded	2025	133	133,WDCOOP,10336,STRUCK,GARRETT,19910226,05/23/2025,07:25,Arthur,A,2,Y,Y,T ROOS,OTO-5531,01/08/2025,20,10,5,15,10,40,50,10,-10,0,15,15,35,20
1387	PSMT_export_2014-2025.csv	row 1416	loaded	2025	134	134,WDCOOP,10338,TEUT,CODY,19590627,05/23/2025,07:29,Arthur,A,0,N,Y,J CLARK,OTO-5531,01/08/2025,0,15,30,15,35,75,60,5,15,10,10,25,35,30
1388	PSMT_export_2014-2025.csv	row 1417	loaded	2025	135	135,WDCOOP,10340,UHL,RUSSELL,19570402,05/23/2025,07:38,Arthur,A,2,N,Y,J CLARK,OTO-5531,01/08/2025,20,10,20,25,30,45,20,15,15,15,20,35,45,40
1389	PSMT_export_2014-2025.csv	row 1418	loaded	2025	136	136,WDCOOP,10298,BALDWIN,TODD,19740404,05/29/2025,06:41,Battle Creek,A,3,N,Y,J CLARK,OTO-5531,01/08/2025,15,10,15,20,50,40,30,0,-5,-10,25,40,20,0
1390	PSMT_export_2014-2025.csv	row 1419	loaded	2025	137	137,WDCOOP,10300,BUELT,CRAIG,19830520,05/29/2025,06:50,Battle Creek,A,15,Y,Y,T ROOS,OTO-5531,01/08/2025,5,20,0,20,20,5,0,10,20,5,30,15,40,35
1391	PSMT_export_2014-2025.csv	row 1420	loaded	2025	138	138,WDCOOP,10308,EISCHEID,GLENN,19670118,05/29/2025,06:52,Battle Creek,A,14,Y,Y,J CLARK,OTO-5531,01/08/2025,30,5,10,30,40,40,30,15,0,0,10,30,40,45
1392	PSMT_export_2014-2025.csv	row 1421	loaded	2025	139	139,WDCOOP,10309,FERRIS,RONALD,19590103,05/29/2025,07:02,Battle Creek,A,15,N,Y,J CLARK,OTO-5531,01/08/2025,-10,0,10,30,30,15,45,-10,0,10,10,45,75,55
1393	PSMT_export_2014-2025.csv	row 1422	loaded	2025	140	140,WDCOOP,10323,NISSEN,LARRY,19670322,05/29/2025,07:07,Battle Creek,A,15,N,Y,T ROOS,OTO-5531,01/08/2025,-5,5,0,30,35,55,60,25,10,0,15,30,55,50
1394	PSMT_export_2014-2025.csv	row 1423	loaded	2025	141	141,WDCOOP,10331,RICKERS,ELDON,19870102,05/29/2025,07:13,Battle Creek,A,1,Y,Y,J CLARK,OTO-5531,01/08/2025,15,10,-5,15,15,40,-10,0,5,-5,5,15,25,40
1395	PSMT_export_2014-2025.csv	row 1424	loaded	2025	142	142,WDCOOP,10339,TIGGES,NATHAN,19620726,05/29/2025,07:18,Battle Creek,A,2,Y,Y,T ROOS,OTO-5531,01/08/2025,10,10,15,30,50,65,40,-10,10,10,20,25,-5,20
1396	PSMT_export_2014-2025.csv	row 1425	loaded	2025	143	143,WDCOOP,10342,VONNAHME,ERIC,19780613,05/29/2025,07:24,Battle Creek,A,3,Y,Y,J CLARK,OTO-5531,01/08/2025,15,10,5,15,10,30,25,10,5,20,15,15,65,65
1397	PSMT_export_2014-2025.csv	row 1426	loaded	2025	144	144,WDCOOP,10085,DOSE,BRUCE,19700925,06/05/2025,06:44,Clinic,R,16,N,Y,J CLARK,GSI-18114,01/08/2025,15,5,-5,15,20,35,25,0,25,15,10,40,45,75
1398	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 4	loaded	\N	\N	\N
1399	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 5	loaded	\N	\N	\N
1400	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 6	loaded	\N	\N	\N
1401	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 7	loaded	\N	\N	\N
1402	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 8	loaded	\N	\N	\N
1403	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 9	loaded	\N	\N	\N
1404	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 10	loaded	\N	\N	\N
1405	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 11	loaded	\N	\N	\N
1406	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 12	loaded	\N	\N	\N
1407	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 13	loaded	\N	\N	\N
1408	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 14	loaded	\N	\N	\N
1409	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 15	loaded	\N	\N	\N
1410	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 16	loaded	\N	\N	\N
1411	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 17	loaded	\N	\N	\N
1412	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 18	loaded	\N	\N	\N
1413	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 19	loaded	\N	\N	\N
1414	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 20	loaded	\N	\N	\N
1415	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 21	loaded	\N	\N	\N
1416	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 22	loaded	\N	\N	\N
1417	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 23	loaded	\N	\N	\N
1418	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 24	loaded	\N	\N	\N
1419	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 25	loaded	\N	\N	\N
1420	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 26	loaded	\N	\N	\N
1421	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 27	loaded	\N	\N	\N
1422	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 28	loaded	\N	\N	\N
1423	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 29	loaded	\N	\N	\N
1424	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 30	loaded	\N	\N	\N
1425	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 31	loaded	\N	\N	\N
1426	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 32	loaded	\N	\N	\N
1427	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 33	loaded	\N	\N	\N
1428	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 34	loaded	\N	\N	\N
1429	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 35	loaded	\N	\N	\N
1430	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 36	loaded	\N	\N	\N
1431	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 37	loaded	\N	\N	\N
1432	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 38	loaded	\N	\N	\N
1433	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 39	loaded	\N	\N	\N
1434	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 40	loaded	\N	\N	\N
1435	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 41	loaded	\N	\N	\N
1436	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 42	loaded	\N	\N	\N
1437	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 43	loaded	\N	\N	\N
1438	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 44	loaded	\N	\N	\N
1439	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 45	loaded	\N	\N	\N
1440	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 46	loaded	\N	\N	\N
1441	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 47	loaded	\N	\N	\N
1442	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 48	loaded	\N	\N	\N
1443	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 49	loaded	\N	\N	\N
1444	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 50	loaded	\N	\N	\N
1445	SVG_hearing_book_2012-2019.xlsx	sheet 2012 row 51	loaded	\N	\N	\N
1446	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 4	loaded	\N	\N	\N
1447	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 5	loaded	\N	\N	\N
1448	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 6	loaded	\N	\N	\N
1449	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 7	loaded	\N	\N	\N
1450	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 8	loaded	\N	\N	\N
1451	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 9	loaded	\N	\N	\N
1452	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 10	loaded	\N	\N	\N
1453	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 11	loaded	\N	\N	\N
1454	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 12	loaded	\N	\N	\N
1455	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 13	loaded	\N	\N	\N
1456	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 14	loaded	\N	\N	\N
1457	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 15	loaded	\N	\N	\N
1458	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 16	loaded	\N	\N	\N
1459	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 17	loaded	\N	\N	\N
1460	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 18	loaded	\N	\N	\N
1461	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 19	loaded	\N	\N	\N
1462	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 20	loaded	\N	\N	\N
1463	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 21	loaded	\N	\N	\N
1464	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 22	loaded	\N	\N	\N
1465	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 23	loaded	\N	\N	\N
1466	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 24	loaded	\N	\N	\N
1467	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 25	loaded	\N	\N	\N
1468	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 26	loaded	\N	\N	\N
1469	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 27	loaded	\N	\N	\N
1470	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 28	loaded	\N	\N	\N
1471	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 29	loaded	\N	\N	\N
1472	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 30	loaded	\N	\N	\N
1473	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 31	loaded	\N	\N	\N
1474	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 32	loaded	\N	\N	\N
1475	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 33	loaded	\N	\N	\N
1476	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 34	loaded	\N	\N	\N
1477	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 35	loaded	\N	\N	\N
1478	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 36	loaded	\N	\N	\N
1479	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 37	loaded	\N	\N	\N
1480	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 38	loaded	\N	\N	\N
1481	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 39	loaded	\N	\N	\N
1482	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 40	loaded	\N	\N	\N
1483	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 41	loaded	\N	\N	\N
1484	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 42	loaded	\N	\N	\N
1485	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 43	loaded	\N	\N	\N
1486	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 44	loaded	\N	\N	\N
1487	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 45	loaded	\N	\N	\N
1488	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 46	loaded	\N	\N	\N
1489	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 47	loaded	\N	\N	\N
1490	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 48	loaded	\N	\N	\N
1491	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 49	loaded	\N	\N	\N
1492	SVG_hearing_book_2012-2019.xlsx	sheet 2013 row 50	loaded	\N	\N	\N
1493	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 4	loaded	\N	\N	\N
1494	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 5	loaded	\N	\N	\N
1495	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 6	loaded	\N	\N	\N
1496	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 7	loaded	\N	\N	\N
1497	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 8	loaded	\N	\N	\N
1498	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 9	loaded	\N	\N	\N
1499	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 10	loaded	\N	\N	\N
1500	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 11	loaded	\N	\N	\N
1501	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 12	loaded	\N	\N	\N
1502	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 13	loaded	\N	\N	\N
1503	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 14	loaded	\N	\N	\N
1504	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 15	loaded	\N	\N	\N
1505	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 16	loaded	\N	\N	\N
1506	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 17	loaded	\N	\N	\N
1507	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 18	loaded	\N	\N	\N
1508	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 19	loaded	\N	\N	\N
1509	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 20	loaded	\N	\N	\N
1510	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 21	loaded	\N	\N	\N
1511	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 22	loaded	\N	\N	\N
1512	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 23	loaded	\N	\N	\N
1513	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 24	loaded	\N	\N	\N
1514	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 25	loaded	\N	\N	\N
1515	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 26	loaded	\N	\N	\N
1516	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 27	loaded	\N	\N	\N
1517	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 28	loaded	\N	\N	\N
1518	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 29	loaded	\N	\N	\N
1519	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 30	loaded	\N	\N	\N
1520	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 31	loaded	\N	\N	\N
1521	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 32	loaded	\N	\N	\N
1522	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 33	loaded	\N	\N	\N
1523	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 34	loaded	\N	\N	\N
1524	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 35	loaded	\N	\N	\N
1525	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 36	loaded	\N	\N	\N
1526	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 37	loaded	\N	\N	\N
1527	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 38	loaded	\N	\N	\N
1528	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 39	loaded	\N	\N	\N
1529	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 40	loaded	\N	\N	\N
1530	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 41	loaded	\N	\N	\N
1531	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 42	loaded	\N	\N	\N
1532	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 43	loaded	\N	\N	\N
1533	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 44	loaded	\N	\N	\N
1534	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 45	loaded	\N	\N	\N
1535	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 46	loaded	\N	\N	\N
1536	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 4	loaded	\N	\N	\N
1537	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 5	loaded	\N	\N	\N
1538	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 6	loaded	\N	\N	\N
1539	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 7	loaded	\N	\N	\N
1540	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 8	loaded	\N	\N	\N
1541	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 9	loaded	\N	\N	\N
1542	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 10	loaded	\N	\N	\N
1543	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 11	loaded	\N	\N	\N
1544	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 12	loaded	\N	\N	\N
1545	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 13	loaded	\N	\N	\N
1546	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 14	loaded	\N	\N	\N
1547	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 15	loaded	\N	\N	\N
1548	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 16	loaded	\N	\N	\N
1549	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 17	loaded	\N	\N	\N
1550	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 18	loaded	\N	\N	\N
1551	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 19	loaded	\N	\N	\N
1552	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 20	loaded	\N	\N	\N
1553	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 21	loaded	\N	\N	\N
1554	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 22	loaded	\N	\N	\N
1555	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 23	loaded	\N	\N	\N
1556	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 24	loaded	\N	\N	\N
1557	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 25	loaded	\N	\N	\N
1558	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 26	loaded	\N	\N	\N
1559	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 27	loaded	\N	\N	\N
1560	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 28	loaded	\N	\N	\N
1561	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 29	loaded	\N	\N	\N
1562	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 30	loaded	\N	\N	\N
1563	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 31	loaded	\N	\N	\N
1564	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 32	loaded	\N	\N	\N
1565	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 33	loaded	\N	\N	\N
1566	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 34	loaded	\N	\N	\N
1567	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 35	loaded	\N	\N	\N
1568	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 36	loaded	\N	\N	\N
1569	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 37	loaded	\N	\N	\N
1570	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 38	loaded	\N	\N	\N
1571	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 39	loaded	\N	\N	\N
1572	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 40	loaded	\N	\N	\N
1573	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 41	loaded	\N	\N	\N
1574	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 42	loaded	\N	\N	\N
1575	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 43	loaded	\N	\N	\N
1576	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 44	loaded	\N	\N	\N
1577	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 45	loaded	\N	\N	\N
1578	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 46	loaded	\N	\N	\N
1579	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 47	loaded	\N	\N	\N
1580	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 48	loaded	\N	\N	\N
1581	SVG_hearing_book_2012-2019.xlsx	sheet 2015 row 49	loaded	\N	\N	\N
1582	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 4	loaded	\N	\N	\N
1583	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 5	loaded	\N	\N	\N
1584	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 6	loaded	\N	\N	\N
1585	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 7	loaded	\N	\N	\N
1586	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 8	loaded	\N	\N	\N
1587	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 9	loaded	\N	\N	\N
1588	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 10	loaded	\N	\N	\N
1589	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 11	loaded	\N	\N	\N
1590	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 12	loaded	\N	\N	\N
1591	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 13	loaded	\N	\N	\N
1592	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 14	loaded	\N	\N	\N
1593	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 15	loaded	\N	\N	\N
1594	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 16	loaded	\N	\N	\N
1595	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 17	loaded	\N	\N	\N
1596	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 18	loaded	\N	\N	\N
1597	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 19	loaded	\N	\N	\N
1598	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 20	loaded	\N	\N	\N
1599	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 21	loaded	\N	\N	\N
1600	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 22	loaded	\N	\N	\N
1601	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 23	loaded	\N	\N	\N
1602	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 24	loaded	\N	\N	\N
1603	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 25	loaded	\N	\N	\N
1604	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 26	loaded	\N	\N	\N
1605	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 27	loaded	\N	\N	\N
1606	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 28	loaded	\N	\N	\N
1607	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 29	loaded	\N	\N	\N
1608	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 30	loaded	\N	\N	\N
1609	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 31	loaded	\N	\N	\N
1610	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 32	loaded	\N	\N	\N
1611	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 33	loaded	\N	\N	\N
1612	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 34	loaded	\N	\N	\N
1613	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 35	loaded	\N	\N	\N
1614	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 36	loaded	\N	\N	\N
1615	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 37	loaded	\N	\N	\N
1616	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 38	loaded	\N	\N	\N
1617	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 39	loaded	\N	\N	\N
1618	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 40	loaded	\N	\N	\N
1619	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 41	loaded	\N	\N	\N
1620	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 42	loaded	\N	\N	\N
1621	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 43	loaded	\N	\N	\N
1622	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 44	loaded	\N	\N	\N
1623	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 45	loaded	\N	\N	\N
1624	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 46	loaded	\N	\N	\N
1625	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 47	loaded	\N	\N	\N
1626	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 48	loaded	\N	\N	\N
1627	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 4	loaded	\N	\N	\N
1628	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 5	loaded	\N	\N	\N
1629	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 6	loaded	\N	\N	\N
1630	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 7	loaded	\N	\N	\N
1631	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 8	loaded	\N	\N	\N
1632	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 9	loaded	\N	\N	\N
1633	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 10	loaded	\N	\N	\N
1634	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 11	loaded	\N	\N	\N
1635	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 12	loaded	\N	\N	\N
1636	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 13	loaded	\N	\N	\N
1637	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 14	loaded	\N	\N	\N
1638	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 15	loaded	\N	\N	\N
1639	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 16	loaded	\N	\N	\N
1640	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 17	loaded	\N	\N	\N
1641	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 18	loaded	\N	\N	\N
1642	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 19	loaded	\N	\N	\N
1643	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 20	loaded	\N	\N	\N
1644	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 21	loaded	\N	\N	\N
1645	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 22	loaded	\N	\N	\N
1646	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 23	loaded	\N	\N	\N
1647	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 24	loaded	\N	\N	\N
1648	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 25	loaded	\N	\N	\N
1649	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 26	loaded	\N	\N	\N
1650	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 27	loaded	\N	\N	\N
1651	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 28	loaded	\N	\N	\N
1652	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 29	loaded	\N	\N	\N
1653	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 30	loaded	\N	\N	\N
1654	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 31	loaded	\N	\N	\N
1655	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 32	loaded	\N	\N	\N
1656	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 33	loaded	\N	\N	\N
1657	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 34	loaded	\N	\N	\N
1658	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 35	loaded	\N	\N	\N
1659	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 36	loaded	\N	\N	\N
1660	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 37	loaded	\N	\N	\N
1661	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 38	loaded	\N	\N	\N
1662	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 39	loaded	\N	\N	\N
1663	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 40	loaded	\N	\N	\N
1664	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 41	loaded	\N	\N	\N
1665	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 42	loaded	\N	\N	\N
1666	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 43	loaded	\N	\N	\N
1667	SVG_hearing_book_2012-2019.xlsx	sheet 2017 row 44	loaded	\N	\N	\N
1668	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 4	loaded	\N	\N	\N
1669	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 5	loaded	\N	\N	\N
1670	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 6	loaded	\N	\N	\N
1671	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 7	loaded	\N	\N	\N
1672	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 8	loaded	\N	\N	\N
1673	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 9	loaded	\N	\N	\N
1674	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 10	loaded	\N	\N	\N
1675	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 11	loaded	\N	\N	\N
1676	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 12	loaded	\N	\N	\N
1677	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 13	loaded	\N	\N	\N
1678	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 14	loaded	\N	\N	\N
1679	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 15	loaded	\N	\N	\N
1680	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 16	loaded	\N	\N	\N
1681	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 17	loaded	\N	\N	\N
1682	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 18	loaded	\N	\N	\N
1683	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 19	loaded	\N	\N	\N
1684	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 20	loaded	\N	\N	\N
1685	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 21	loaded	\N	\N	\N
1686	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 22	loaded	\N	\N	\N
1687	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 23	loaded	\N	\N	\N
1688	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 24	loaded	\N	\N	\N
1689	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 25	loaded	\N	\N	\N
1690	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 26	loaded	\N	\N	\N
1691	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 27	loaded	\N	\N	\N
1692	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 28	loaded	\N	\N	\N
1693	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 29	loaded	\N	\N	\N
1694	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 30	loaded	\N	\N	\N
1695	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 31	loaded	\N	\N	\N
1696	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 32	loaded	\N	\N	\N
1697	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 33	loaded	\N	\N	\N
1698	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 34	loaded	\N	\N	\N
1699	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 35	loaded	\N	\N	\N
1700	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 37	loaded	\N	\N	\N
1701	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 38	loaded	\N	\N	\N
1702	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 39	loaded	\N	\N	\N
1703	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 40	loaded	\N	\N	\N
1704	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 41	loaded	\N	\N	\N
1705	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 42	loaded	\N	\N	\N
502	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 4	second copy	\N	\N	\N
503	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 5	second copy	\N	\N	\N
504	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 6	second copy	\N	\N	\N
505	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 7	second copy	\N	\N	\N
506	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 8	second copy	\N	\N	\N
507	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 9	second copy	\N	\N	\N
508	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 10	second copy	\N	\N	\N
509	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 11	second copy	\N	\N	\N
510	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 12	second copy	\N	\N	\N
511	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 13	second copy	\N	\N	\N
512	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 14	second copy	\N	\N	\N
513	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 15	second copy	\N	\N	\N
514	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 16	second copy	\N	\N	\N
515	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 17	second copy	\N	\N	\N
516	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 18	second copy	\N	\N	\N
517	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 19	second copy	\N	\N	\N
518	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 20	second copy	\N	\N	\N
519	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 21	second copy	\N	\N	\N
520	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 22	second copy	\N	\N	\N
521	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 23	second copy	\N	\N	\N
522	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 24	second copy	\N	\N	\N
523	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 25	second copy	\N	\N	\N
524	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 26	second copy	\N	\N	\N
525	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 27	second copy	\N	\N	\N
526	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 28	second copy	\N	\N	\N
527	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 29	second copy	\N	\N	\N
528	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 30	second copy	\N	\N	\N
529	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 31	second copy	\N	\N	\N
530	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 32	second copy	\N	\N	\N
531	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 33	second copy	\N	\N	\N
532	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 34	second copy	\N	\N	\N
533	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 35	second copy	\N	\N	\N
534	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 36	second copy	\N	\N	\N
535	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 37	second copy	\N	\N	\N
536	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 38	second copy	\N	\N	\N
537	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 39	second copy	\N	\N	\N
1706	OCF_Access_tables.xlsx	tblTest row 2, AudID 201	loaded	\N	\N	\N
1707	OCF_Access_tables.xlsx	tblTest row 3, AudID 202	loaded	\N	\N	\N
1708	OCF_Access_tables.xlsx	tblTest row 4, AudID 203	loaded	\N	\N	\N
1709	OCF_Access_tables.xlsx	tblTest row 5, AudID 204	loaded	\N	\N	\N
1710	OCF_Access_tables.xlsx	tblTest row 6, AudID 206	loaded	\N	\N	\N
1711	OCF_Access_tables.xlsx	tblTest row 7, AudID 207	loaded	\N	\N	\N
1712	OCF_Access_tables.xlsx	tblTest row 8, AudID 208	loaded	\N	\N	\N
1713	OCF_Access_tables.xlsx	tblTest row 9, AudID 210	loaded	\N	\N	\N
1714	OCF_Access_tables.xlsx	tblTest row 10, AudID 212	loaded	\N	\N	\N
1715	OCF_Access_tables.xlsx	tblTest row 11, AudID 213	loaded	\N	\N	\N
1716	OCF_Access_tables.xlsx	tblTest row 12, AudID 214	loaded	\N	\N	\N
1717	OCF_Access_tables.xlsx	tblTest row 13, AudID 215	loaded	\N	\N	\N
1718	OCF_Access_tables.xlsx	tblTest row 14, AudID 216	loaded	\N	\N	\N
1719	OCF_Access_tables.xlsx	tblTest row 15, AudID 217	loaded	\N	\N	\N
1720	OCF_Access_tables.xlsx	tblTest row 16, AudID 218	loaded	\N	\N	\N
1721	OCF_Access_tables.xlsx	tblTest row 17, AudID 220	loaded	\N	\N	\N
1722	OCF_Access_tables.xlsx	tblTest row 18, AudID 221	loaded	\N	\N	\N
1723	OCF_Access_tables.xlsx	tblTest row 19, AudID 222	loaded	\N	\N	\N
1724	OCF_Access_tables.xlsx	tblTest row 20, AudID 223	loaded	\N	\N	\N
1725	OCF_Access_tables.xlsx	tblTest row 21, AudID 224	loaded	\N	\N	\N
1726	OCF_Access_tables.xlsx	tblTest row 22, AudID 225	loaded	\N	\N	\N
1727	OCF_Access_tables.xlsx	tblTest row 23, AudID 227	loaded	\N	\N	\N
1728	OCF_Access_tables.xlsx	tblTest row 24, AudID 229	loaded	\N	\N	\N
1729	OCF_Access_tables.xlsx	tblTest row 25, AudID 230	loaded	\N	\N	\N
1730	OCF_Access_tables.xlsx	tblTest row 26, AudID 231	loaded	\N	\N	\N
1731	OCF_Access_tables.xlsx	tblTest row 27, AudID 232	loaded	\N	\N	\N
1732	OCF_Access_tables.xlsx	tblTest row 28, AudID 234	loaded	\N	\N	\N
1733	OCF_Access_tables.xlsx	tblTest row 29, AudID 235	loaded	\N	\N	\N
1734	OCF_Access_tables.xlsx	tblTest row 30, AudID 236	loaded	\N	\N	\N
1735	OCF_Access_tables.xlsx	tblTest row 31, AudID 237	loaded	\N	\N	\N
1736	OCF_Access_tables.xlsx	tblTest row 32, AudID 238	loaded	\N	\N	\N
1737	OCF_Access_tables.xlsx	tblTest row 33, AudID 239	loaded	\N	\N	\N
1738	OCF_Access_tables.xlsx	tblTest row 34, AudID 241	loaded	\N	\N	\N
1739	OCF_Access_tables.xlsx	tblTest row 35, AudID 243	loaded	\N	\N	\N
1740	OCF_Access_tables.xlsx	tblTest row 36, AudID 245	loaded	\N	\N	\N
1741	OCF_Access_tables.xlsx	tblTest row 37, AudID 246	loaded	\N	\N	\N
1742	OCF_Access_tables.xlsx	tblTest row 38, AudID 248	loaded	\N	\N	\N
1743	OCF_Access_tables.xlsx	tblTest row 39, AudID 250	loaded	\N	\N	\N
1744	OCF_Access_tables.xlsx	tblTest row 40, AudID 251	loaded	\N	\N	\N
1745	OCF_Access_tables.xlsx	tblTest row 41, AudID 252	loaded	\N	\N	\N
1746	OCF_Access_tables.xlsx	tblTest row 42, AudID 253	loaded	\N	\N	\N
1747	OCF_Access_tables.xlsx	tblTest row 43, AudID 254	loaded	\N	\N	\N
1748	OCF_Access_tables.xlsx	tblTest row 44, AudID 255	loaded	\N	\N	\N
1749	OCF_Access_tables.xlsx	tblTest row 45, AudID 256	loaded	\N	\N	\N
1750	OCF_Access_tables.xlsx	tblTest row 46, AudID 258	loaded	\N	\N	\N
1751	OCF_Access_tables.xlsx	tblTest row 47, AudID 260	loaded	\N	\N	\N
1752	OCF_Access_tables.xlsx	tblTest row 48, AudID 261	loaded	\N	\N	\N
1753	OCF_Access_tables.xlsx	tblTest row 49, AudID 262	loaded	\N	\N	\N
1754	OCF_Access_tables.xlsx	tblTest row 50, AudID 264	loaded	\N	\N	\N
1755	OCF_Access_tables.xlsx	tblTest row 51, AudID 265	loaded	\N	\N	\N
1756	OCF_Access_tables.xlsx	tblTest row 52, AudID 266	loaded	\N	\N	\N
1757	OCF_Access_tables.xlsx	tblTest row 53, AudID 267	loaded	\N	\N	\N
1758	OCF_Access_tables.xlsx	tblTest row 54, AudID 269	loaded	\N	\N	\N
1759	OCF_Access_tables.xlsx	tblTest row 55, AudID 270	loaded	\N	\N	\N
1760	OCF_Access_tables.xlsx	tblTest row 56, AudID 271	loaded	\N	\N	\N
1761	OCF_Access_tables.xlsx	tblTest row 57, AudID 272	loaded	\N	\N	\N
1762	OCF_Access_tables.xlsx	tblTest row 58, AudID 273	loaded	\N	\N	\N
1763	OCF_Access_tables.xlsx	tblTest row 59, AudID 275	loaded	\N	\N	\N
1764	OCF_Access_tables.xlsx	tblTest row 60, AudID 277	loaded	\N	\N	\N
1765	OCF_Access_tables.xlsx	tblTest row 61, AudID 279	loaded	\N	\N	\N
1766	OCF_Access_tables.xlsx	tblTest row 62, AudID 280	loaded	\N	\N	\N
1767	OCF_Access_tables.xlsx	tblTest row 63, AudID 281	loaded	\N	\N	\N
1768	OCF_Access_tables.xlsx	tblTest row 64, AudID 282	loaded	\N	\N	\N
1769	OCF_Access_tables.xlsx	tblTest row 65, AudID 283	loaded	\N	\N	\N
1770	OCF_Access_tables.xlsx	tblTest row 66, AudID 285	loaded	\N	\N	\N
1771	OCF_Access_tables.xlsx	tblTest row 67, AudID 286	loaded	\N	\N	\N
1772	OCF_Access_tables.xlsx	tblTest row 68, AudID 287	loaded	\N	\N	\N
1773	OCF_Access_tables.xlsx	tblTest row 69, AudID 289	loaded	\N	\N	\N
1774	OCF_Access_tables.xlsx	tblTest row 70, AudID 290	loaded	\N	\N	\N
1775	OCF_Access_tables.xlsx	tblTest row 71, AudID 292	loaded	\N	\N	\N
1776	OCF_Access_tables.xlsx	tblTest row 72, AudID 294	loaded	\N	\N	\N
1777	OCF_Access_tables.xlsx	tblTest row 73, AudID 296	loaded	\N	\N	\N
1778	OCF_Access_tables.xlsx	tblTest row 74, AudID 297	loaded	\N	\N	\N
1779	OCF_Access_tables.xlsx	tblTest row 75, AudID 298	loaded	\N	\N	\N
1780	OCF_Access_tables.xlsx	tblTest row 76, AudID 300	loaded	\N	\N	\N
1781	OCF_Access_tables.xlsx	tblTest row 77, AudID 301	loaded	\N	\N	\N
1782	OCF_Access_tables.xlsx	tblTest row 78, AudID 302	loaded	\N	\N	\N
1783	OCF_Access_tables.xlsx	tblTest row 79, AudID 304	loaded	\N	\N	\N
1784	OCF_Access_tables.xlsx	tblTest row 80, AudID 305	loaded	\N	\N	\N
1785	OCF_Access_tables.xlsx	tblTest row 81, AudID 306	loaded	\N	\N	\N
1786	OCF_Access_tables.xlsx	tblTest row 82, AudID 307	loaded	\N	\N	\N
1787	OCF_Access_tables.xlsx	tblTest row 83, AudID 308	loaded	\N	\N	\N
1788	OCF_Access_tables.xlsx	tblTest row 84, AudID 309	loaded	\N	\N	\N
1789	OCF_Access_tables.xlsx	tblTest row 85, AudID 310	loaded	\N	\N	\N
1790	OCF_Access_tables.xlsx	tblTest row 86, AudID 311	loaded	\N	\N	\N
1791	OCF_Access_tables.xlsx	tblTest row 87, AudID 312	loaded	\N	\N	\N
1792	OCF_Access_tables.xlsx	tblTest row 88, AudID 313	loaded	\N	\N	\N
1793	OCF_Access_tables.xlsx	tblTest row 89, AudID 315	loaded	\N	\N	\N
1794	OCF_Access_tables.xlsx	tblTest row 90, AudID 316	loaded	\N	\N	\N
1795	OCF_Access_tables.xlsx	tblTest row 91, AudID 317	loaded	\N	\N	\N
1796	OCF_Access_tables.xlsx	tblTest row 92, AudID 319	loaded	\N	\N	\N
1797	OCF_Access_tables.xlsx	tblTest row 93, AudID 320	loaded	\N	\N	\N
1798	OCF_Access_tables.xlsx	tblTest row 94, AudID 321	loaded	\N	\N	\N
1799	OCF_Access_tables.xlsx	tblTest row 95, AudID 322	loaded	\N	\N	\N
1800	OCF_Access_tables.xlsx	tblTest row 96, AudID 323	loaded	\N	\N	\N
1801	OCF_Access_tables.xlsx	tblTest row 97, AudID 324	loaded	\N	\N	\N
1802	OCF_Access_tables.xlsx	tblTest row 98, AudID 325	loaded	\N	\N	\N
1803	OCF_Access_tables.xlsx	tblTest row 99, AudID 326	loaded	\N	\N	\N
1804	OCF_Access_tables.xlsx	tblTest row 100, AudID 327	loaded	\N	\N	\N
1805	OCF_Access_tables.xlsx	tblTest row 101, AudID 328	loaded	\N	\N	\N
1806	OCF_Access_tables.xlsx	tblTest row 102, AudID 329	loaded	\N	\N	\N
1807	OCF_Access_tables.xlsx	tblTest row 103, AudID 331	loaded	\N	\N	\N
1808	OCF_Access_tables.xlsx	tblTest row 104, AudID 333	loaded	\N	\N	\N
1809	OCF_Access_tables.xlsx	tblTest row 105, AudID 334	loaded	\N	\N	\N
1810	OCF_Access_tables.xlsx	tblTest row 106, AudID 335	loaded	\N	\N	\N
1811	OCF_Access_tables.xlsx	tblTest row 107, AudID 336	loaded	\N	\N	\N
1812	OCF_Access_tables.xlsx	tblTest row 108, AudID 337	loaded	\N	\N	\N
1813	OCF_Access_tables.xlsx	tblTest row 109, AudID 338	loaded	\N	\N	\N
1814	OCF_Access_tables.xlsx	tblTest row 110, AudID 339	loaded	\N	\N	\N
1815	OCF_Access_tables.xlsx	tblTest row 111, AudID 341	loaded	\N	\N	\N
1816	OCF_Access_tables.xlsx	tblTest row 112, AudID 343	loaded	\N	\N	\N
1817	OCF_Access_tables.xlsx	tblTest row 113, AudID 345	loaded	\N	\N	\N
1818	OCF_Access_tables.xlsx	tblTest row 114, AudID 346	loaded	\N	\N	\N
1819	OCF_Access_tables.xlsx	tblTest row 115, AudID 347	loaded	\N	\N	\N
1820	OCF_Access_tables.xlsx	tblTest row 116, AudID 348	loaded	\N	\N	\N
1821	OCF_Access_tables.xlsx	tblTest row 117, AudID 350	loaded	\N	\N	\N
1822	OCF_Access_tables.xlsx	tblTest row 118, AudID 351	loaded	\N	\N	\N
1823	OCF_Access_tables.xlsx	tblTest row 119, AudID 352	loaded	\N	\N	\N
1824	OCF_Access_tables.xlsx	tblTest row 120, AudID 353	loaded	\N	\N	\N
1825	OCF_Access_tables.xlsx	tblTest row 121, AudID 354	loaded	\N	\N	\N
1826	OCF_Access_tables.xlsx	tblTest row 122, AudID 355	loaded	\N	\N	\N
1827	OCF_Access_tables.xlsx	tblTest row 123, AudID 357	loaded	\N	\N	\N
1828	OCF_Access_tables.xlsx	tblTest row 124, AudID 358	loaded	\N	\N	\N
1829	OCF_Access_tables.xlsx	tblTest row 125, AudID 360	loaded	\N	\N	\N
1830	OCF_Access_tables.xlsx	tblTest row 126, AudID 361	loaded	\N	\N	\N
1831	OCF_Access_tables.xlsx	tblTest row 127, AudID 362	loaded	\N	\N	\N
1832	OCF_Access_tables.xlsx	tblTest row 128, AudID 364	loaded	\N	\N	\N
1833	OCF_Access_tables.xlsx	tblTest row 129, AudID 365	loaded	\N	\N	\N
1834	OCF_Access_tables.xlsx	tblTest row 130, AudID 367	loaded	\N	\N	\N
1835	OCF_Access_tables.xlsx	tblTest row 131, AudID 368	loaded	\N	\N	\N
1836	OCF_Access_tables.xlsx	tblTest row 132, AudID 370	loaded	\N	\N	\N
1837	OCF_Access_tables.xlsx	tblTest row 133, AudID 371	loaded	\N	\N	\N
1838	OCF_Access_tables.xlsx	tblTest row 134, AudID 372	loaded	\N	\N	\N
1839	OCF_Access_tables.xlsx	tblTest row 135, AudID 373	loaded	\N	\N	\N
1840	OCF_Access_tables.xlsx	tblTest row 136, AudID 375	loaded	\N	\N	\N
1841	OCF_Access_tables.xlsx	tblTest row 137, AudID 377	loaded	\N	\N	\N
1842	OCF_Access_tables.xlsx	tblTest row 138, AudID 379	loaded	\N	\N	\N
1843	OCF_Access_tables.xlsx	tblTest row 139, AudID 381	loaded	\N	\N	\N
1844	OCF_Access_tables.xlsx	tblTest row 140, AudID 382	loaded	\N	\N	\N
1845	OCF_Access_tables.xlsx	tblTest row 141, AudID 383	loaded	\N	\N	\N
1846	OCF_Access_tables.xlsx	tblTest row 142, AudID 384	loaded	\N	\N	\N
1847	OCF_Access_tables.xlsx	tblTest row 143, AudID 385	loaded	\N	\N	\N
1848	OCF_Access_tables.xlsx	tblTest row 144, AudID 386	loaded	\N	\N	\N
1849	OCF_Access_tables.xlsx	tblTest row 145, AudID 388	loaded	\N	\N	\N
1850	OCF_Access_tables.xlsx	tblTest row 146, AudID 390	loaded	\N	\N	\N
1851	OCF_Access_tables.xlsx	tblTest row 147, AudID 391	loaded	\N	\N	\N
1852	OCF_Access_tables.xlsx	tblTest row 148, AudID 392	loaded	\N	\N	\N
1853	OCF_Access_tables.xlsx	tblTest row 149, AudID 393	loaded	\N	\N	\N
1854	OCF_Access_tables.xlsx	tblTest row 150, AudID 394	loaded	\N	\N	\N
1855	OCF_Access_tables.xlsx	tblTest row 151, AudID 395	loaded	\N	\N	\N
1856	OCF_Access_tables.xlsx	tblTest row 152, AudID 397	loaded	\N	\N	\N
1857	OCF_Access_tables.xlsx	tblTest row 153, AudID 398	loaded	\N	\N	\N
1858	OCF_Access_tables.xlsx	tblTest row 154, AudID 399	loaded	\N	\N	\N
1859	OCF_Access_tables.xlsx	tblTest row 155, AudID 401	loaded	\N	\N	\N
1860	OCF_Access_tables.xlsx	tblTest row 156, AudID 402	loaded	\N	\N	\N
1861	OCF_Access_tables.xlsx	tblTest row 157, AudID 403	loaded	\N	\N	\N
1862	OCF_Access_tables.xlsx	tblTest row 158, AudID 405	loaded	\N	\N	\N
1863	OCF_Access_tables.xlsx	tblTest row 159, AudID 406	loaded	\N	\N	\N
1864	OCF_Access_tables.xlsx	tblTest row 160, AudID 407	loaded	\N	\N	\N
1865	OCF_Access_tables.xlsx	tblTest row 161, AudID 409	loaded	\N	\N	\N
1866	OCF_Access_tables.xlsx	tblTest row 162, AudID 410	loaded	\N	\N	\N
1867	OCF_Access_tables.xlsx	tblTest row 163, AudID 412	loaded	\N	\N	\N
1868	OCF_Access_tables.xlsx	tblTest row 164, AudID 413	loaded	\N	\N	\N
1869	OCF_Access_tables.xlsx	tblTest row 165, AudID 415	loaded	\N	\N	\N
1870	OCF_Access_tables.xlsx	tblTest row 166, AudID 417	loaded	\N	\N	\N
1871	OCF_Access_tables.xlsx	tblTest row 167, AudID 418	loaded	\N	\N	\N
1872	OCF_Access_tables.xlsx	tblTest row 168, AudID 419	loaded	\N	\N	\N
1873	OCF_Access_tables.xlsx	tblTest row 169, AudID 420	loaded	\N	\N	\N
1874	OCF_Access_tables.xlsx	tblTest row 170, AudID 422	loaded	\N	\N	\N
1875	OCF_Access_tables.xlsx	tblTest row 171, AudID 424	loaded	\N	\N	\N
1876	OCF_Access_tables.xlsx	tblTest row 172, AudID 425	loaded	\N	\N	\N
1877	OCF_Access_tables.xlsx	tblTest row 173, AudID 427	loaded	\N	\N	\N
1878	OCF_Access_tables.xlsx	tblTest row 174, AudID 428	loaded	\N	\N	\N
1879	OCF_Access_tables.xlsx	tblTest row 175, AudID 429	loaded	\N	\N	\N
1880	OCF_Access_tables.xlsx	tblTest row 176, AudID 430	loaded	\N	\N	\N
1881	OCF_Access_tables.xlsx	tblTest row 177, AudID 431	loaded	\N	\N	\N
1882	OCF_Access_tables.xlsx	tblTest row 178, AudID 432	loaded	\N	\N	\N
1883	OCF_Access_tables.xlsx	tblTest row 179, AudID 434	loaded	\N	\N	\N
1884	OCF_Access_tables.xlsx	tblTest row 180, AudID 435	loaded	\N	\N	\N
1885	OCF_Access_tables.xlsx	tblTest row 181, AudID 437	loaded	\N	\N	\N
1886	OCF_Access_tables.xlsx	tblTest row 182, AudID 439	loaded	\N	\N	\N
1887	OCF_Access_tables.xlsx	tblTest row 183, AudID 440	loaded	\N	\N	\N
1888	OCF_Access_tables.xlsx	tblTest row 184, AudID 441	loaded	\N	\N	\N
1889	OCF_Access_tables.xlsx	tblTest row 185, AudID 443	loaded	\N	\N	\N
1890	OCF_Access_tables.xlsx	tblTest row 186, AudID 444	loaded	\N	\N	\N
1891	OCF_Access_tables.xlsx	tblTest row 187, AudID 445	loaded	\N	\N	\N
1892	OCF_Access_tables.xlsx	tblTest row 188, AudID 447	loaded	\N	\N	\N
1893	OCF_Access_tables.xlsx	tblTest row 189, AudID 449	loaded	\N	\N	\N
1894	OCF_Access_tables.xlsx	tblTest row 190, AudID 451	loaded	\N	\N	\N
1895	OCF_Access_tables.xlsx	tblTest row 191, AudID 452	loaded	\N	\N	\N
1896	OCF_Access_tables.xlsx	tblTest row 192, AudID 453	loaded	\N	\N	\N
1897	OCF_Access_tables.xlsx	tblTest row 193, AudID 454	loaded	\N	\N	\N
1898	OCF_Access_tables.xlsx	tblTest row 194, AudID 456	loaded	\N	\N	\N
1899	OCF_Access_tables.xlsx	tblTest row 195, AudID 457	loaded	\N	\N	\N
1900	OCF_Access_tables.xlsx	tblTest row 196, AudID 458	loaded	\N	\N	\N
1901	OCF_Access_tables.xlsx	tblTest row 197, AudID 460	loaded	\N	\N	\N
1902	OCF_Access_tables.xlsx	tblTest row 198, AudID 461	loaded	\N	\N	\N
1903	OCF_Access_tables.xlsx	tblTest row 199, AudID 463	loaded	\N	\N	\N
1904	OCF_Access_tables.xlsx	tblTest row 200, AudID 465	loaded	\N	\N	\N
1905	OCF_Access_tables.xlsx	tblTest row 201, AudID 467	loaded	\N	\N	\N
1906	OCF_Access_tables.xlsx	tblTest row 202, AudID 468	loaded	\N	\N	\N
1907	OCF_Access_tables.xlsx	tblTest row 203, AudID 469	loaded	\N	\N	\N
1908	OCF_Access_tables.xlsx	tblTest row 204, AudID 470	loaded	\N	\N	\N
1909	OCF_Access_tables.xlsx	tblTest row 205, AudID 472	loaded	\N	\N	\N
1910	OCF_Access_tables.xlsx	tblTest row 206, AudID 474	loaded	\N	\N	\N
1911	OCF_Access_tables.xlsx	tblTest row 207, AudID 475	loaded	\N	\N	\N
\.

COPY health.reference_decision (decision_id, person_id, ear, action, audiogram_id, basis, withdraws_id, decided_on, decided_by, reason) FROM stdin;
1	1261	L	revise	186	shift	\N	2017-12-11	Dmitri Fox, Au.D.	The left-ear shift recorded in 2016 was there again this year. (Letter of 11 Dec 2017.)
2	1261	R	keep	\N	\N	\N	2017-12-11	Dmitri Fox, Au.D.	The right is unchanged. (Letter of 11 Dec 2017.)
3	1143	L	revise	288	shift	\N	2017-12-11	Dmitri Fox, Au.D.	Both ears have shifted. No prospect of recovery at his age and exposure. (Letter of 11 Dec 2017.)
4	1143	R	revise	288	shift	\N	2017-12-11	Dmitri Fox, Au.D.	Both ears have shifted. No prospect of recovery at his age and exposure. (Letter of 11 Dec 2017.)
5	1283	L	revise	417	shift	\N	2018-12-14	Dmitri Fox, Au.D.	Left-ear shift, recorded on the log. (Letter of 14 Dec 2018.)
6	1283	R	keep	\N	\N	\N	2018-12-14	Dmitri Fox, Au.D.	The right ear is steady and keeps its reference. (Letter of 14 Dec 2018.)
7	1261	L	keep	\N	\N	\N	2018-12-14	Dmitri Fox, Au.D.	Looked at again. Has not moved since. No change. (Letter of 14 Dec 2018.)
8	1261	R	keep	\N	\N	\N	2018-12-14	Dmitri Fox, Au.D.	Looked at again. Has not moved since. No change. (Letter of 14 Dec 2018.)
9	1143	L	keep	\N	\N	\N	2018-12-14	Dmitri Fox, Au.D.	Looked at again. Has not moved since. No change. (Letter of 14 Dec 2018.)
10	1143	R	keep	\N	\N	\N	2018-12-14	Dmitri Fox, Au.D.	Looked at again. Has not moved since. No change. (Letter of 14 Dec 2018.)
11	1036	L	revise	446	improvement	\N	2019-12-12	Dmitri Fox, Au.D.	Hearing is a good deal better than in 2014; fluid behind both drums has cleared. The old chart would hide any new loss. (Letter of 12 Dec 2019.)
12	1036	R	revise	446	improvement	\N	2019-12-12	Dmitri Fox, Au.D.	Hearing is a good deal better than in 2014; fluid behind both drums has cleared. The old chart would hide any new loss. (Letter of 12 Dec 2019.)
13	1252	R	revise	438	shift	\N	2019-12-12	Dmitri Fox, Au.D.	Right-ear shift, on the log. (Letter of 12 Dec 2019.)
14	1127	R	revise	473	shift	\N	2019-12-12	Dmitri Fox, Au.D.	Right-ear shift, hearing still well within normal limits and rightly not logged. (Letter of 12 Dec 2019.)
15	1031	L	keep	\N	\N	\N	2019-12-12	Dmitri Fox, Au.D.	The shift in the spring did not appear on the retest sixteen days later. Nothing further needed. (Letter of 12 Dec 2019.)
16	1267	L	keep	\N	\N	\N	2019-12-12	Dmitri Fox, Au.D.	Left-ear shift, on the log, with a heavy cold and hunting the weekend before. Reference left alone until next year's test. (Letter of 12 Dec 2019.)
17	1267	L	keep	\N	\N	\N	2020-12-10	Dmitri Fox, Au.D.	The 2019 shift has not persisted. Striking the entry from the log was right. Reference never changed and stays as it was. (Letter of 10 Dec 2020.)
18	1019	L	revise	602	shift	\N	2020-12-10	Dmitri Fox, Au.D.	Left-ear shift, average level below the recording threshold. (Letter of 10 Dec 2020.)
19	1148	L	revise	666	shift	\N	2021-12-09	Dmitri Fox, Au.D.	Left-ear shift, level still low. (Letter of 9 Dec 2021.)
20	1148	R	keep	\N	\N	\N	2021-12-09	Dmitri Fox, Au.D.	No change to the right. (Letter of 9 Dec 2021.)
21	1263	L	keep	\N	\N	\N	2021-12-09	Dmitri Fox, Au.D.	Left-ear shift, on the log. Not revised, to see whether any of it comes back now that he fits protectors properly. He will go on showing a shift each year and should go on having the follow-up that goes with it. (Letter of 9 Dec 2021.)
22	1292	L	revise	867	shift	\N	2022-12-15	Dmitri Fox, Au.D.	Left-ear shift, on the log. (Letter of 15 Dec 2022.)
23	1145	L	revise	835	shift	\N	2022-12-15	Dmitri Fox, Au.D.	Left-ear shift, not at a level to record. (Letter of 15 Dec 2022.)
24	1161	R	keep	\N	\N	\N	2022-12-15	Dmitri Fox, Au.D.	The retest at twenty-four days was clear. No action. (Letter of 15 Dec 2022.)
25	1019	L	withdraw	\N	\N	18	2022-12-15	Dmitri Fox, Au.D.	The 2021 and 2022 tests have both come most of the way back. The revision was too quick and is withdrawn; he is to be measured from his earlier reference, as though it had not been written. (Letter of 15 Dec 2022.)
26	1002	R	revise	1094	shift	\N	2023-12-13	Dmitri Fox, Au.D.	Right-ear shift measured from his Otter Creek chart of 2013, on the log. (Letter of 13 Dec 2023.)
27	1148	L	keep	\N	\N	\N	2023-12-13	Dmitri Fox, Au.D.	Reference changed in the last two years; holding steady. (Letter of 13 Dec 2023.)
28	1145	L	keep	\N	\N	\N	2023-12-13	Dmitri Fox, Au.D.	Reference changed in the last two years; holding steady. (Letter of 13 Dec 2023.)
29	1292	L	keep	\N	\N	\N	2023-12-13	Dmitri Fox, Au.D.	Reference changed in the last two years; holding steady. (Letter of 13 Dec 2023.)
30	1231	L	keep	\N	\N	\N	2025-10-06	Dmitri Fox, Au.D.	The fall in the left ear since last year is conductive. Her reference stays as it is. (Letter of 6 Oct 2025.)
\.

COPY health.work_related_finding (finding_id, person_id, ear, audiogram_id, work_related, found_on, found_by, reason) FROM stdin;
1	1231	L	1272	f	2025-10-06	Dmitri Fox, Au.D.	Conductive loss: perforated drum and damage to the small bones behind it after an infection in February 2025. Neither caused nor made worse by noise at work. (Letter of 6 Oct 2025.)
\.

COPY health.protector_instruction (instruction_id, person_id, instruction, given_on, given_by, ended_on) FROM stdin;
1	1231	Muffs only, no plugs	2025-10-06	Dmitri Fox, Au.D.	\N
\.

COPY health.osha300_entry (entry_id, log_year, establishment, case_no, person_id, employee_no, job_title, onset_date, where_occurred, description, lined_out_on, lined_out_why, source_ref) FROM stdin;
1	2016	Western Divide Cooperative	10	1261	10043	Maintenance mechanic	2016-04-07	Holstein	left ear hearing loss; avg 2-3-4 kHz 31.7 dB	\N	\N	OSHA300_hearing_entries_2016-2024.csv row 2
2	2017	Western Divide Cooperative	9	1143	10084	Elevator operator	2017-04-17	Schleswig	left ear & right ear hearing loss; avg 2-3-4 kHz 26.7 / 28.3 dB	\N	\N	OSHA300_hearing_entries_2016-2024.csv row 3
3	2018	Western Divide Cooperative	18	1283	10065	Elevator operator	2018-04-30	Cushing	left ear hearing loss; avg 2-3-4 kHz 30.0 dB	\N	\N	OSHA300_hearing_entries_2016-2024.csv row 4
4	2018	Soldier Valley Grain Co.	15	1181	29	Elevator operator	2018-02-12	Ricketts	right ear hearing loss; avg 2-3-4 kHz 26.7 dB	\N	\N	OSHA300_hearing_entries_2016-2024.csv row 5
5	2019	Western Divide Cooperative	7	1252	10012	Grain handler	2019-04-09	Holstein	right ear hearing loss; avg 2-3-4 kHz 36.7 dB	\N	\N	OSHA300_hearing_entries_2016-2024.csv row 6
6	2019	Western Divide Cooperative	4	1267	10075	Elevator operator	2019-04-24	Galva	left ear hearing loss; avg 2-3-4 kHz 26.7 dB	2020-06-30	Subsequent test: the shift did not persist (Dr. Fox, letter of 10 Dec 2020)	OSHA300_hearing_entries_2016-2024.csv row 7
7	2021	Western Divide Cooperative	15	1263	10038	Grain handler	2021-04-09	Holstein	left ear hearing loss; avg 2-3-4 kHz 31.7 dB	\N	\N	OSHA300_hearing_entries_2016-2024.csv row 8
8	2022	Western Divide Cooperative	16	1292	10103	Feed mill operator	2022-04-21	Galva	left ear hearing loss; avg 2-3-4 kHz 26.7 dB	\N	\N	OSHA300_hearing_entries_2016-2024.csv row 9
9	2023	Western Divide Cooperative	6	1002	10298	Elevator operator	2023-05-29	Battle Creek	right ear hearing loss; avg 2-3-4 kHz 26.7 dB	\N	\N	OSHA300_hearing_entries_2016-2024.csv row 10
\.

COPY health.osha300_ear (entry_id, ear, audiogram_id) FROM stdin;
1	L	186
2	L	288
2	R	288
3	L	417
4	R	1677
5	R	438
6	L	478
7	L	674
8	L	867
9	R	1094
\.

COPY health.respirator_evaluation (evaluation_no, person_id, eval_date, eval_type, outcome, limits, next_due, evaluator, source_ref) FROM stdin;
RE-0001	1261	2014-02-11	Initial	Cleared with limits	No entry above 85 F	2017-02-10	M. Albers PA-C	Respirator_evaluations.xlsx row 2
RE-0002	1021	2014-02-11	Initial	Cleared	\N	2017-02-10	M. Albers PA-C	Respirator_evaluations.xlsx row 3
RE-0003	1085	2014-02-11	Initial	Cleared	\N	2017-02-10	M. Albers PA-C	Respirator_evaluations.xlsx row 4
RE-0004	1285	2014-02-12	Initial	Cleared	\N	2017-02-11	M. Albers PA-C	Respirator_evaluations.xlsx row 5
RE-0005	1055	2014-02-13	Initial	Cleared	\N	2017-02-12	M. Albers PA-C	Respirator_evaluations.xlsx row 6
RE-0006	1304	2014-02-14	Initial	Cleared	\N	2017-02-13	M. Albers PA-C	Respirator_evaluations.xlsx row 7
RE-0007	1287	2014-02-14	Initial	Cleared	\N	2017-02-13	M. Albers PA-C	Respirator_evaluations.xlsx row 8
RE-0008	1330	2014-02-17	Initial	Cleared	\N	2017-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 9
RE-0009	1251	2014-02-17	Initial	Cleared	\N	2017-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 10
RE-0010	1059	2014-02-17	Initial	Cleared	\N	2017-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 11
RE-0011	1196	2014-02-17	Initial	Cleared	\N	2017-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 12
RE-0012	1029	2014-02-17	Initial	Cleared with limits	Half-mask only	2017-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 13
RE-0013	1126	2014-02-17	Initial	Cleared	\N	2017-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 14
RE-0014	1048	2014-02-19	Initial	Cleared	\N	2017-02-18	M. Albers PA-C	Respirator_evaluations.xlsx row 15
RE-0015	1172	2014-02-19	Initial	Cleared	\N	2017-02-18	M. Albers PA-C	Respirator_evaluations.xlsx row 16
RE-0016	1086	2014-02-20	Initial	Cleared	\N	2017-02-19	M. Albers PA-C	Respirator_evaluations.xlsx row 17
RE-0017	1193	2014-02-20	Initial	Cleared	\N	2017-02-19	M. Albers PA-C	Respirator_evaluations.xlsx row 18
RE-0018	1233	2014-02-20	Initial	Cleared	\N	2017-02-19	M. Albers PA-C	Respirator_evaluations.xlsx row 19
RE-0019	1283	2014-02-20	Initial	Cleared	\N	2017-02-19	M. Albers PA-C	Respirator_evaluations.xlsx row 20
RE-0020	1178	2014-02-21	Initial	Cleared	\N	2017-02-20	M. Albers PA-C	Respirator_evaluations.xlsx row 21
RE-0021	1224	2014-02-21	Initial	Cleared	\N	2017-02-20	M. Albers PA-C	Respirator_evaluations.xlsx row 22
RE-0022	1045	2014-02-24	Initial	Cleared	\N	2017-02-23	M. Albers PA-C	Respirator_evaluations.xlsx row 23
RE-0023	1061	2014-02-25	Initial	Cleared	\N	2017-02-24	M. Albers PA-C	Respirator_evaluations.xlsx row 24
RE-0024	1107	2014-02-26	Initial	Cleared	\N	2017-02-25	M. Albers PA-C	Respirator_evaluations.xlsx row 25
RE-0025	1324	2014-02-26	Initial	Cleared	\N	2017-02-25	M. Albers PA-C	Respirator_evaluations.xlsx row 26
RE-0026	1231	2014-02-26	Initial	Cleared	\N	2017-02-25	M. Albers PA-C	Respirator_evaluations.xlsx row 27
RE-0027	1187	2014-02-28	Initial	Not cleared	\N	2014-06-28	M. Albers PA-C	Respirator_evaluations.xlsx row 28
RE-0028	1263	2014-03-03	Initial	Cleared	\N	2017-03-02	M. Albers PA-C	Respirator_evaluations.xlsx row 29
RE-0029	1171	2014-03-03	Initial	Cleared	\N	2017-03-02	M. Albers PA-C	Respirator_evaluations.xlsx row 30
RE-0030	1305	2014-03-03	Initial	Cleared	\N	2017-03-02	M. Albers PA-C	Respirator_evaluations.xlsx row 31
RE-0031	1166	2014-03-03	Initial	Cleared	\N	2017-03-02	M. Albers PA-C	Respirator_evaluations.xlsx row 32
RE-0032	1197	2014-03-03	Initial	Not cleared	\N	2014-07-01	M. Albers PA-C	Respirator_evaluations.xlsx row 33
RE-0033	1308	2014-03-03	Initial	Cleared	\N	2017-03-02	M. Albers PA-C	Respirator_evaluations.xlsx row 34
RE-0034	1284	2014-03-05	Initial	Cleared	\N	2017-03-04	M. Albers PA-C	Respirator_evaluations.xlsx row 35
RE-0035	1041	2014-03-06	Initial	Cleared	\N	2017-03-05	M. Albers PA-C	Respirator_evaluations.xlsx row 36
RE-0036	1248	2014-03-07	Initial	Cleared	\N	2017-03-06	M. Albers PA-C	Respirator_evaluations.xlsx row 37
RE-0037	1064	2014-03-10	Initial	Cleared	\N	2017-03-09	M. Albers PA-C	Respirator_evaluations.xlsx row 38
RE-0038	1121	2014-03-10	Initial	Cleared with limits	No entry above 85 F	2017-03-09	M. Albers PA-C	Respirator_evaluations.xlsx row 39
RE-0039	1318	2014-03-11	Initial	Cleared	\N	2017-03-10	M. Albers PA-C	Respirator_evaluations.xlsx row 40
RE-0040	1246	2014-03-11	Initial	Cleared	\N	2017-03-10	M. Albers PA-C	Respirator_evaluations.xlsx row 41
RE-0041	1267	2014-03-11	Initial	Cleared	\N	2017-03-10	M. Albers PA-C	Respirator_evaluations.xlsx row 42
RE-0042	1102	2014-03-12	Initial	Cleared	\N	2017-03-11	M. Albers PA-C	Respirator_evaluations.xlsx row 43
RE-0043	1138	2014-03-12	Initial	Cleared	\N	2017-03-11	M. Albers PA-C	Respirator_evaluations.xlsx row 44
RE-0044	1098	2014-03-13	Initial	Cleared	\N	2017-03-12	M. Albers PA-C	Respirator_evaluations.xlsx row 45
RE-0045	1153	2014-03-14	Initial	Cleared	\N	2017-03-13	M. Albers PA-C	Respirator_evaluations.xlsx row 46
RE-0046	1017	2014-03-14	Initial	Cleared	\N	2017-03-13	M. Albers PA-C	Respirator_evaluations.xlsx row 47
RE-0047	1146	2014-03-17	Initial	Cleared	\N	2017-03-16	M. Albers PA-C	Respirator_evaluations.xlsx row 48
RE-0048	1026	2014-03-19	Initial	Cleared with limits	PAPR only	2017-03-18	M. Albers PA-C	Respirator_evaluations.xlsx row 49
RE-0049	1188	2014-03-20	Initial	Cleared	\N	2017-03-19	M. Albers PA-C	Respirator_evaluations.xlsx row 50
RE-0050	1262	2014-03-24	Initial	Not cleared	\N	2014-07-22	M. Albers PA-C	Respirator_evaluations.xlsx row 51
RE-0051	1161	2014-03-24	Initial	Cleared	\N	2017-03-23	M. Albers PA-C	Respirator_evaluations.xlsx row 52
RE-0052	1127	2014-03-24	Initial	Not cleared	\N	2014-07-22	M. Albers PA-C	Respirator_evaluations.xlsx row 53
RE-0053	1256	2014-03-24	Initial	Cleared	\N	2017-03-23	M. Albers PA-C	Respirator_evaluations.xlsx row 54
RE-0054	1309	2014-03-24	Initial	Cleared	\N	2017-03-23	M. Albers PA-C	Respirator_evaluations.xlsx row 55
RE-0055	1031	2014-03-24	Initial	Cleared	\N	2017-03-23	M. Albers PA-C	Respirator_evaluations.xlsx row 56
RE-0056	1331	2014-03-25	Initial	Cleared with limits	PAPR only	2017-03-24	M. Albers PA-C	Respirator_evaluations.xlsx row 57
RE-0057	1341	2014-03-25	Initial	Cleared	\N	2017-03-24	M. Albers PA-C	Respirator_evaluations.xlsx row 58
RE-0058	1037	2014-03-27	Initial	Cleared	\N	2017-03-26	M. Albers PA-C	Respirator_evaluations.xlsx row 59
RE-0059	1122	2014-03-27	Initial	Cleared	\N	2017-03-26	M. Albers PA-C	Respirator_evaluations.xlsx row 60
RE-0060	1143	2014-03-27	Initial	Cleared with limits	PAPR only	2017-03-26	M. Albers PA-C	Respirator_evaluations.xlsx row 61
RE-0061	1112	2014-03-27	Initial	Cleared	\N	2017-03-26	M. Albers PA-C	Respirator_evaluations.xlsx row 62
RE-0062	1103	2014-03-28	Initial	Not cleared	\N	2014-07-26	M. Albers PA-C	Respirator_evaluations.xlsx row 63
RE-0063	1207	2014-03-28	Initial	Cleared	\N	2017-03-27	M. Albers PA-C	Respirator_evaluations.xlsx row 64
RE-0064	1007	2014-03-31	Initial	Cleared	\N	2017-03-30	M. Albers PA-C	Respirator_evaluations.xlsx row 65
RE-0065	1334	2014-03-31	Initial	Cleared	\N	2017-03-30	M. Albers PA-C	Respirator_evaluations.xlsx row 66
RE-0066	1101	2014-03-31	Initial	Cleared with limits	PAPR only	2017-03-30	M. Albers PA-C	Respirator_evaluations.xlsx row 67
RE-0067	1141	2014-03-31	Initial	Cleared	\N	2017-03-30	M. Albers PA-C	Respirator_evaluations.xlsx row 68
RE-0068	1028	2014-03-31	Initial	Cleared with limits	No entry above 85 F	2017-03-30	M. Albers PA-C	Respirator_evaluations.xlsx row 69
RE-0069	1293	2014-04-01	Initial	Cleared	\N	2017-03-31	M. Albers PA-C	Respirator_evaluations.xlsx row 70
RE-0070	1148	2014-04-01	Initial	Cleared	\N	2017-03-31	M. Albers PA-C	Respirator_evaluations.xlsx row 71
RE-0071	1120	2014-05-26	Initial	Cleared	\N	2017-05-25	M. Albers PA-C	Respirator_evaluations.xlsx row 72
RE-0072	1187	2014-06-30	Review	Cleared with limits	PAPR only	2017-06-29	M. Albers PA-C	Respirator_evaluations.xlsx row 73
RE-0073	1197	2014-06-30	Review	Cleared	\N	2017-06-29	M. Albers PA-C	Respirator_evaluations.xlsx row 74
RE-0074	1262	2014-07-21	Review	Cleared with limits	PAPR only	2017-07-20	M. Albers PA-C	Respirator_evaluations.xlsx row 75
RE-0075	1127	2014-07-21	Review	Cleared	\N	2017-07-20	M. Albers PA-C	Respirator_evaluations.xlsx row 76
RE-0076	1103	2014-07-28	Review	Cleared	\N	2017-07-27	M. Albers PA-C	Respirator_evaluations.xlsx row 77
RE-0077	1339	2014-09-08	Initial	Not cleared	\N	2015-01-06	M. Albers PA-C	Respirator_evaluations.xlsx row 78
RE-0078	1288	2014-10-13	Initial	Cleared	\N	2017-10-12	M. Albers PA-C	Respirator_evaluations.xlsx row 79
RE-0079	1310	2014-10-21	Initial	Cleared	\N	2017-10-20	M. Albers PA-C	Respirator_evaluations.xlsx row 80
RE-0080	1019	2014-10-30	Initial	Cleared	\N	2017-10-29	M. Albers PA-C	Respirator_evaluations.xlsx row 81
RE-0081	1160	2014-11-13	Initial	Cleared	\N	2017-11-12	M. Albers PA-C	Respirator_evaluations.xlsx row 82
RE-0082	1339	2015-01-05	Review	Cleared	\N	2018-01-04	M. Albers PA-C	Respirator_evaluations.xlsx row 83
RE-0083	1124	2015-02-17	Initial	Cleared	\N	2018-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 84
RE-0084	1230	2015-04-08	Initial	Cleared	\N	2018-04-07	M. Albers PA-C	Respirator_evaluations.xlsx row 85
RE-0085	1170	2015-04-23	Initial	Cleared	\N	2018-04-22	M. Albers PA-C	Respirator_evaluations.xlsx row 86
RE-0086	1332	2015-06-11	Initial	Cleared	\N	2018-06-10	M. Albers PA-C	Respirator_evaluations.xlsx row 87
RE-0087	1236	2015-08-24	Initial	Cleared	\N	2018-08-23	M. Albers PA-C	Respirator_evaluations.xlsx row 88
RE-0088	1215	2015-09-25	Initial	Cleared	\N	2018-09-24	M. Albers PA-C	Respirator_evaluations.xlsx row 89
RE-0089	1179	2015-11-30	Initial	Cleared	\N	2018-11-29	M. Albers PA-C	Respirator_evaluations.xlsx row 90
RE-0090	1030	2016-03-21	Initial	Cleared	\N	2019-03-21	M. Albers PA-C	Respirator_evaluations.xlsx row 91
RE-0091	1303	2016-06-28	Initial	Cleared	\N	2019-06-28	M. Albers PA-C	Respirator_evaluations.xlsx row 92
RE-0092	1074	2016-07-04	Initial	Cleared	\N	2019-07-04	M. Albers PA-C	Respirator_evaluations.xlsx row 93
RE-0093	1232	2016-09-14	Initial	Cleared	\N	2019-09-14	M. Albers PA-C	Respirator_evaluations.xlsx row 94
RE-0094	1191	2016-09-29	Initial	Cleared	\N	2019-09-29	M. Albers PA-C	Respirator_evaluations.xlsx row 95
RE-0095	1313	2016-10-10	Initial	Cleared	\N	2019-10-10	M. Albers PA-C	Respirator_evaluations.xlsx row 96
RE-0096	1021	2017-01-06	Review	Cleared	\N	2020-01-06	M. Albers PA-C	Respirator_evaluations.xlsx row 97
RE-0097	1029	2017-01-12	Review	Cleared with limits	PAPR only	2020-01-12	M. Albers PA-C	Respirator_evaluations.xlsx row 98
RE-0098	1086	2017-01-16	Review	Cleared	\N	2020-01-16	M. Albers PA-C	Respirator_evaluations.xlsx row 99
RE-0099	1283	2017-01-16	Review	Cleared	\N	2020-01-16	M. Albers PA-C	Respirator_evaluations.xlsx row 100
RE-0100	1064	2017-01-31	Review	Cleared	\N	2020-01-31	M. Albers PA-C	Respirator_evaluations.xlsx row 101
RE-0101	1017	2017-02-06	Review	Cleared	\N	2020-02-06	M. Albers PA-C	Respirator_evaluations.xlsx row 102
RE-0102	1261	2017-02-10	Review	Not cleared	\N	2017-06-10	M. Albers PA-C	Respirator_evaluations.xlsx row 103
RE-0103	1085	2017-02-10	Review	Cleared	\N	2020-02-10	M. Albers PA-C	Respirator_evaluations.xlsx row 104
RE-0104	1285	2017-02-13	Review	Cleared with limits	PAPR only	2020-02-13	M. Albers PA-C	Respirator_evaluations.xlsx row 105
RE-0105	1026	2017-02-13	Review	Cleared	\N	2020-02-13	M. Albers PA-C	Respirator_evaluations.xlsx row 106
RE-0106	1055	2017-02-13	Review	Cleared	\N	2020-02-13	M. Albers PA-C	Respirator_evaluations.xlsx row 107
RE-0107	1188	2017-02-13	Review	Cleared	\N	2020-02-13	M. Albers PA-C	Respirator_evaluations.xlsx row 108
RE-0108	1304	2017-02-13	Review	Cleared	\N	2020-02-13	M. Albers PA-C	Respirator_evaluations.xlsx row 109
RE-0109	1251	2017-02-16	Review	Cleared	\N	2020-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 110
RE-0110	1196	2017-02-16	Review	Cleared	\N	2020-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 111
RE-0111	1126	2017-02-16	Review	Cleared with limits	No entry above 85 F	2020-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 112
RE-0112	1031	2017-02-16	Review	Cleared	\N	2020-02-16	M. Albers PA-C	Respirator_evaluations.xlsx row 113
RE-0113	1341	2017-02-17	Review	Cleared	\N	2020-02-17	M. Albers PA-C	Respirator_evaluations.xlsx row 114
RE-0114	1048	2017-02-20	Review	Cleared	\N	2020-02-20	M. Albers PA-C	Respirator_evaluations.xlsx row 115
RE-0115	1045	2017-02-23	Review	Cleared with limits	No entry above 85 F	2020-02-23	M. Albers PA-C	Respirator_evaluations.xlsx row 116
RE-0116	1141	2017-02-23	Review	Cleared	\N	2020-02-23	M. Albers PA-C	Respirator_evaluations.xlsx row 117
RE-0117	1293	2017-02-24	Review	Cleared	\N	2020-02-24	M. Albers PA-C	Respirator_evaluations.xlsx row 118
RE-0118	1061	2017-02-24	Review	Cleared	\N	2020-02-24	M. Albers PA-C	Respirator_evaluations.xlsx row 119
RE-0119	1107	2017-02-27	Review	Cleared	\N	2020-02-27	M. Albers PA-C	Respirator_evaluations.xlsx row 120
RE-0120	1324	2017-02-27	Review	Cleared	\N	2020-02-27	M. Albers PA-C	Respirator_evaluations.xlsx row 121
RE-0121	1166	2017-03-01	Review	Not cleared	\N	2017-06-29	M. Albers PA-C	Respirator_evaluations.xlsx row 122
RE-0122	1308	2017-03-02	Review	Cleared	\N	2020-03-01	M. Albers PA-C	Respirator_evaluations.xlsx row 123
RE-0123	1041	2017-03-06	Review	Cleared with limits	PAPR only	2020-03-05	M. Albers PA-C	Respirator_evaluations.xlsx row 124
RE-0124	1286	2017-03-06	Initial	Cleared	\N	2020-03-05	M. Albers PA-C	Respirator_evaluations.xlsx row 125
RE-0125	1121	2017-03-08	Review	Cleared	\N	2020-03-07	M. Albers PA-C	Respirator_evaluations.xlsx row 126
RE-0126	1318	2017-03-10	Review	Cleared	\N	2020-03-09	M. Albers PA-C	Respirator_evaluations.xlsx row 127
RE-0127	1267	2017-03-10	Review	Cleared	\N	2020-03-09	M. Albers PA-C	Respirator_evaluations.xlsx row 128
RE-0128	1287	2017-03-10	Review	Cleared	\N	2020-03-09	M. Albers PA-C	Respirator_evaluations.xlsx row 129
RE-0129	1102	2017-03-13	Review	Cleared	\N	2020-03-12	M. Albers PA-C	Respirator_evaluations.xlsx row 130
RE-0130	1138	2017-03-13	Review	Cleared	\N	2020-03-12	M. Albers PA-C	Respirator_evaluations.xlsx row 131
RE-0131	1098	2017-03-13	Review	Cleared	\N	2020-03-12	M. Albers PA-C	Respirator_evaluations.xlsx row 132
RE-0132	1330	2017-03-13	Review	Not cleared	\N	2017-07-11	M. Albers PA-C	Respirator_evaluations.xlsx row 133
RE-0133	1172	2017-03-15	Review	Cleared	\N	2020-03-14	M. Albers PA-C	Respirator_evaluations.xlsx row 134
RE-0134	1233	2017-03-16	Review	Cleared	\N	2020-03-15	M. Albers PA-C	Respirator_evaluations.xlsx row 135
RE-0135	1178	2017-03-17	Review	Cleared	\N	2020-03-16	M. Albers PA-C	Respirator_evaluations.xlsx row 136
RE-0136	1231	2017-03-22	Review	Cleared	\N	2020-03-21	M. Albers PA-C	Respirator_evaluations.xlsx row 137
RE-0137	1256	2017-03-22	Review	Cleared	\N	2020-03-21	M. Albers PA-C	Respirator_evaluations.xlsx row 138
RE-0138	1342	2017-03-23	Initial	Cleared	\N	2020-03-22	M. Albers PA-C	Respirator_evaluations.xlsx row 139
RE-0139	1331	2017-03-24	Review	Cleared	\N	2020-03-23	M. Albers PA-C	Respirator_evaluations.xlsx row 140
RE-0140	1263	2017-03-27	Review	Cleared	\N	2020-03-26	M. Albers PA-C	Respirator_evaluations.xlsx row 141
RE-0141	1305	2017-03-27	Review	Cleared	\N	2020-03-26	M. Albers PA-C	Respirator_evaluations.xlsx row 142
RE-0142	1207	2017-03-27	Review	Cleared	\N	2020-03-26	M. Albers PA-C	Respirator_evaluations.xlsx row 143
RE-0143	1028	2017-03-30	Review	Cleared	\N	2020-03-29	M. Albers PA-C	Respirator_evaluations.xlsx row 144
RE-0144	1248	2017-03-31	Review	Cleared	\N	2020-03-30	M. Albers PA-C	Respirator_evaluations.xlsx row 145
RE-0145	1246	2017-04-04	Review	Cleared	\N	2020-04-03	M. Albers PA-C	Respirator_evaluations.xlsx row 146
RE-0146	1153	2017-04-07	Review	Cleared	\N	2020-04-06	M. Albers PA-C	Respirator_evaluations.xlsx row 147
RE-0147	1161	2017-04-17	Review	Cleared	\N	2020-04-16	M. Albers PA-C	Respirator_evaluations.xlsx row 148
RE-0148	1122	2017-04-20	Review	Cleared	\N	2020-04-19	M. Albers PA-C	Respirator_evaluations.xlsx row 149
RE-0149	1143	2017-04-20	Review	Cleared	\N	2020-04-19	M. Albers PA-C	Respirator_evaluations.xlsx row 150
RE-0150	1112	2017-04-20	Review	Cleared	\N	2020-04-19	M. Albers PA-C	Respirator_evaluations.xlsx row 151
RE-0151	1101	2017-04-24	Review	Cleared	\N	2020-04-23	M. Albers PA-C	Respirator_evaluations.xlsx row 152
RE-0152	1148	2017-04-25	Review	Cleared with limits	No entry above 85 F	2020-04-24	M. Albers PA-C	Respirator_evaluations.xlsx row 153
RE-0153	1120	2017-05-23	Review	Cleared	\N	2020-05-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 154
RE-0154	1197	2017-05-25	Review	Cleared with limits	PAPR only	2020-05-24	J. Perkins RN COHN	Respirator_evaluations.xlsx row 155
RE-0155	1261	2017-06-12	Review	Cleared	\N	2020-06-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 156
RE-0156	1262	2017-06-14	Review	Cleared	\N	2020-06-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 157
RE-0157	1127	2017-06-15	Review	Cleared	\N	2020-06-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 158
RE-0158	1103	2017-06-20	Review	Cleared	\N	2020-06-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 159
RE-0159	1166	2017-06-29	Review	Cleared	\N	2020-06-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 160
RE-0160	1330	2017-07-10	Review	Cleared	\N	2020-07-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 161
RE-0161	1238	2017-07-17	Initial	Cleared	\N	2020-07-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 162
RE-0162	1187	2017-07-24	Review	Cleared	\N	2020-07-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 163
RE-0163	1310	2017-09-15	Review	Cleared with limits	PAPR only	2020-09-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 164
RE-0164	1195	2017-09-20	Initial	Cleared	\N	2020-09-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 165
RE-0165	1288	2017-10-11	Review	Cleared	\N	2020-10-10	J. Perkins RN COHN	Respirator_evaluations.xlsx row 166
RE-0166	1019	2017-11-23	Review	Cleared	\N	2020-11-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 167
RE-0167	1106	2018-01-15	Initial	Cleared	\N	2021-01-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 168
RE-0168	1339	2018-01-29	Review	Cleared	\N	2021-01-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 169
RE-0169	1124	2018-02-16	Review	Cleared	\N	2021-02-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 170
RE-0170	1230	2018-03-05	Review	Cleared	\N	2021-03-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 171
RE-0171	1170	2018-04-23	Review	Not cleared	\N	2018-08-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 172
RE-0172	1332	2018-05-07	Review	Cleared	\N	2021-05-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 173
RE-0173	1170	2018-08-20	Review	Cleared	\N	2021-08-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 174
RE-0174	1236	2018-08-23	Review	Cleared	\N	2021-08-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 175
RE-0175	1215	2018-09-24	Review	Cleared with limits	Half-mask only	2021-09-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 176
RE-0176	1179	2018-11-28	Review	Cleared with limits	Max 1 hour continuous	2021-11-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 177
RE-0177	1024	2019-02-13	Initial	Cleared	\N	2022-02-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 178
RE-0178	1030	2019-03-20	Review	Cleared	\N	2022-03-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 179
RE-0179	1265	2019-04-22	Initial	Cleared	\N	2022-04-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 180
RE-0180	1303	2019-06-28	Review	Cleared	\N	2022-06-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 181
RE-0181	1074	2019-07-02	Review	Cleared	\N	2022-07-01	J. Perkins RN COHN	Respirator_evaluations.xlsx row 182
RE-0182	1313	2019-09-04	Review	Cleared	\N	2022-09-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 183
RE-0183	1337	2019-09-09	Initial	Cleared	\N	2022-09-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 184
RE-0184	1115	2019-09-12	Initial	Cleared	\N	2022-09-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 185
RE-0185	1140	2019-09-13	Initial	Cleared	\N	2022-09-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 186
RE-0186	1033	2019-09-16	Initial	Cleared	\N	2022-09-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 187
RE-0187	1190	2019-09-16	Initial	Not cleared	\N	2020-01-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 188
RE-0188	1299	2019-09-16	Initial	Cleared	\N	2022-09-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 189
RE-0189	1089	2019-09-19	Initial	Cleared	\N	2022-09-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 190
RE-0190	1239	2019-09-23	Initial	Cleared	\N	2022-09-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 191
RE-0191	1099	2019-09-23	Initial	Cleared	\N	2022-09-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 192
RE-0192	1181	2019-09-24	Initial	Cleared	\N	2022-09-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 193
RE-0193	1182	2019-09-24	Initial	Cleared	\N	2022-09-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 194
RE-0194	1221	2019-09-26	Initial	Cleared	\N	2022-09-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 195
RE-0195	1329	2019-09-26	Initial	Cleared	\N	2022-09-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 196
RE-0196	1306	2019-09-27	Initial	Cleared	\N	2022-09-26	J. Perkins RN COHN	Respirator_evaluations.xlsx row 197
RE-0197	1191	2019-09-30	Review	Cleared	\N	2022-09-29	J. Perkins RN COHN	Respirator_evaluations.xlsx row 198
RE-0198	1046	2019-09-30	Initial	Cleared	\N	2022-09-29	J. Perkins RN COHN	Respirator_evaluations.xlsx row 199
RE-0199	1206	2019-09-30	Initial	Cleared	\N	2022-09-29	J. Perkins RN COHN	Respirator_evaluations.xlsx row 200
RE-0200	1210	2019-09-30	Initial	Cleared with limits	Half-mask only	2022-09-29	J. Perkins RN COHN	Respirator_evaluations.xlsx row 201
RE-0201	1095	2019-10-02	Initial	Cleared	\N	2022-10-01	J. Perkins RN COHN	Respirator_evaluations.xlsx row 202
RE-0202	1259	2019-10-07	Initial	Cleared	\N	2022-10-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 203
RE-0203	1302	2019-10-07	Initial	Cleared	\N	2022-10-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 204
RE-0204	1232	2019-10-09	Review	Cleared	\N	2022-10-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 205
RE-0205	1289	2019-10-11	Initial	Cleared	\N	2022-10-10	J. Perkins RN COHN	Respirator_evaluations.xlsx row 206
RE-0206	1001	2019-10-14	Initial	Cleared	\N	2022-10-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 207
RE-0207	1110	2019-10-14	Initial	Cleared	\N	2022-10-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 208
RE-0208	1177	2019-10-14	Initial	Cleared	\N	2022-10-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 209
RE-0209	1114	2019-10-14	Initial	Cleared	\N	2022-10-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 210
RE-0210	1169	2019-10-14	Initial	Cleared	\N	2022-10-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 211
RE-0211	1312	2019-10-15	Initial	Cleared	\N	2022-10-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 212
RE-0212	1022	2019-10-17	Initial	Cleared	\N	2022-10-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 213
RE-0213	1168	2019-10-21	Initial	Cleared	\N	2022-10-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 214
RE-0214	1018	2019-10-24	Initial	Cleared	\N	2022-10-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 215
RE-0215	1023	2019-10-28	Initial	Cleared	\N	2022-10-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 216
RE-0216	1222	2019-10-28	Initial	Cleared	\N	2022-10-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 217
RE-0217	1338	2019-11-04	Initial	Cleared	\N	2022-11-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 218
RE-0218	1086	2019-12-11	Review	Cleared	\N	2022-12-10	J. Perkins RN COHN	Respirator_evaluations.xlsx row 219
RE-0219	1051	2019-12-16	Initial	Cleared	\N	2022-12-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 220
RE-0220	1017	2020-01-02	Review	Cleared	\N	2023-01-01	J. Perkins RN COHN	Respirator_evaluations.xlsx row 221
RE-0221	1021	2020-01-06	Review	Cleared	\N	2023-01-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 222
RE-0222	1285	2020-01-07	Review	Cleared	\N	2023-01-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 223
RE-0223	1026	2020-01-07	Review	Cleared	\N	2023-01-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 224
RE-0224	1188	2020-01-08	Review	Cleared with limits	Half-mask only	2023-01-07	J. Perkins RN COHN	Respirator_evaluations.xlsx row 225
RE-0225	1196	2020-01-13	Review	Cleared	\N	2023-01-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 226
RE-0226	1126	2020-01-13	Review	Cleared	\N	2023-01-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 227
RE-0227	1048	2020-01-14	Review	Cleared	\N	2023-01-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 228
RE-0228	1190	2020-01-14	Review	Cleared	\N	2023-01-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 229
RE-0229	1141	2020-01-20	Review	Cleared	\N	2023-01-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 230
RE-0230	1107	2020-01-21	Review	Cleared	\N	2023-01-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 231
RE-0231	1286	2020-01-29	Review	Cleared	\N	2023-01-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 232
RE-0232	1121	2020-02-03	Review	Cleared	\N	2023-02-02	J. Perkins RN COHN	Respirator_evaluations.xlsx row 233
RE-0233	1098	2020-02-05	Review	Cleared	\N	2023-02-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 234
RE-0234	1283	2020-02-10	Review	Cleared	\N	2023-02-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 235
RE-0235	1273	2020-02-10	Initial	Not cleared	\N	2020-06-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 236
RE-0236	1178	2020-02-10	Review	Cleared	\N	2023-02-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 237
RE-0237	1085	2020-02-10	Review	Cleared	\N	2023-02-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 238
RE-0238	1055	2020-02-12	Review	Cleared	\N	2023-02-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 239
RE-0239	1304	2020-02-13	Review	Cleared	\N	2023-02-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 240
RE-0240	1256	2020-02-17	Review	Cleared	\N	2023-02-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 241
RE-0241	1251	2020-02-17	Review	Cleared with limits	No entry above 85 F	2023-02-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 242
RE-0242	1248	2020-02-24	Review	Cleared with limits	Half-mask only	2023-02-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 243
RE-0243	1064	2020-02-25	Review	Cleared	\N	2023-02-24	J. Perkins RN COHN	Respirator_evaluations.xlsx row 244
RE-0244	1324	2020-02-25	Review	Cleared	\N	2023-02-24	J. Perkins RN COHN	Respirator_evaluations.xlsx row 245
RE-0245	1267	2020-03-09	Review	Cleared	\N	2023-03-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 246
RE-0246	1138	2020-03-10	Review	Cleared	\N	2023-03-10	J. Perkins RN COHN	Respirator_evaluations.xlsx row 247
RE-0247	1031	2020-03-12	Review	Cleared with limits	No entry above 85 F	2023-03-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 248
RE-0248	1045	2020-03-19	Review	Cleared	\N	2023-03-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 249
RE-0249	1061	2020-03-20	Review	Cleared	\N	2023-03-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 250
RE-0250	1148	2020-03-20	Review	Cleared	\N	2023-03-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 251
RE-0251	1331	2020-03-23	Review	Cleared	\N	2023-03-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 252
RE-0252	1263	2020-03-24	Review	Cleared	\N	2023-03-24	J. Perkins RN COHN	Respirator_evaluations.xlsx row 253
RE-0253	1226	2020-03-30	Initial	Cleared	\N	2023-03-30	J. Perkins RN COHN	Respirator_evaluations.xlsx row 254
RE-0254	1246	2020-04-03	Review	Cleared	\N	2023-04-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 255
RE-0255	1101	2020-04-06	Initial	Cleared	\N	2023-04-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 256
RE-0256	1153	2020-04-06	Review	Cleared	\N	2023-04-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 257
RE-0257	1172	2020-04-08	Review	Cleared	\N	2023-04-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 258
RE-0258	1233	2020-04-09	Review	Cleared	\N	2023-04-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 259
RE-0259	1231	2020-04-15	Review	Cleared	\N	2023-04-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 260
RE-0260	1342	2020-04-16	Review	Not cleared	\N	2020-08-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 261
RE-0261	1305	2020-04-20	Review	Cleared	\N	2023-04-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 262
RE-0262	1112	2020-04-20	Review	Cleared with limits	PAPR only	2023-04-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 263
RE-0263	1028	2020-04-23	Review	Not cleared	\N	2020-08-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 264
RE-0264	1072	2020-04-30	Initial	Cleared	\N	2023-04-30	J. Perkins RN COHN	Respirator_evaluations.xlsx row 265
RE-0265	1262	2020-05-11	Review	Cleared	\N	2023-05-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 266
RE-0266	1161	2020-05-11	Review	Cleared	\N	2023-05-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 267
RE-0267	1122	2020-05-14	Review	Cleared	\N	2023-05-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 268
RE-0268	1143	2020-05-14	Review	Cleared	\N	2023-05-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 269
RE-0269	1273	2020-06-08	Review	Cleared	\N	2023-06-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 270
RE-0270	1261	2020-06-09	Review	Cleared	\N	2023-06-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 271
RE-0271	1238	2020-06-11	Review	Cleared	\N	2023-06-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 272
RE-0272	1200	2020-06-18	Initial	Cleared with limits	No entry above 85 F	2023-06-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 273
RE-0273	1166	2020-06-29	Review	Not cleared	\N	2020-10-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 274
RE-0274	1127	2020-07-09	Review	Cleared	\N	2023-07-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 275
RE-0275	1187	2020-07-21	Review	Cleared	\N	2023-07-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 276
RE-0276	1330	2020-08-03	Review	Cleared	\N	2023-08-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 277
RE-0277	1342	2020-08-14	Review	Cleared	\N	2023-08-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 278
RE-0278	1028	2020-08-21	Review	Cleared	\N	2023-08-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 279
RE-0279	1288	2020-09-07	Review	Cleared	\N	2023-09-07	J. Perkins RN COHN	Respirator_evaluations.xlsx row 280
RE-0280	1195	2020-09-21	Review	Cleared	\N	2023-09-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 281
RE-0281	1310	2020-10-09	Review	Cleared with limits	Half-mask only	2023-10-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 282
RE-0282	1166	2020-10-26	Review	Cleared with limits	Half-mask only	2023-10-26	J. Perkins RN COHN	Respirator_evaluations.xlsx row 283
RE-0283	1019	2020-12-17	Review	Not cleared	\N	2021-04-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 284
RE-0284	1272	2020-12-21	Initial	Cleared	\N	2023-12-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 285
RE-0285	1124	2021-01-11	Review	Cleared	\N	2024-01-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 286
RE-0286	1339	2021-01-21	Initial	Cleared	\N	2024-01-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 287
RE-0287	1230	2021-01-26	Review	Cleared	\N	2024-01-26	J. Perkins RN COHN	Respirator_evaluations.xlsx row 288
RE-0288	1144	2021-03-04	Initial	Cleared	\N	2024-03-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 289
RE-0289	1275	2021-03-15	Initial	Cleared	\N	2024-03-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 290
RE-0290	1077	2021-03-16	Initial	Cleared with limits	Half-mask only	2024-03-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 291
RE-0291	1096	2021-03-16	Initial	Cleared	\N	2024-03-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 292
RE-0292	1052	2021-03-22	Initial	Cleared	\N	2024-03-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 293
RE-0293	1202	2021-03-22	Initial	Cleared	\N	2024-03-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 294
RE-0294	1212	2021-03-24	Initial	Cleared	\N	2024-03-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 295
RE-0295	1020	2021-03-25	Initial	Cleared	\N	2024-03-24	J. Perkins RN COHN	Respirator_evaluations.xlsx row 296
RE-0296	1204	2021-03-29	Initial	Cleared	\N	2024-03-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 297
RE-0297	1109	2021-03-30	Initial	Not cleared	\N	2021-07-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 298
RE-0298	1128	2021-04-01	Initial	Cleared	\N	2024-03-31	J. Perkins RN COHN	Respirator_evaluations.xlsx row 299
RE-0299	1229	2021-04-02	Initial	Cleared	\N	2024-04-01	J. Perkins RN COHN	Respirator_evaluations.xlsx row 300
RE-0300	1281	2021-04-05	Initial	Cleared	\N	2024-04-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 301
RE-0301	1244	2021-04-05	Initial	Not cleared	\N	2021-08-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 302
RE-0302	1205	2021-04-09	Initial	Cleared	\N	2024-04-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 303
RE-0303	1280	2021-04-09	Initial	Cleared	\N	2024-04-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 304
RE-0304	1184	2021-04-13	Initial	Cleared	\N	2024-04-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 305
RE-0305	1035	2021-04-15	Initial	Cleared	\N	2024-04-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 306
RE-0306	1019	2021-04-16	Review	Cleared	\N	2024-04-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 307
RE-0307	1063	2021-04-19	Initial	Cleared	\N	2024-04-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 308
RE-0308	1315	2021-04-19	Initial	Cleared	\N	2024-04-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 309
RE-0309	1227	2021-04-21	Initial	Cleared	\N	2024-04-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 310
RE-0310	1039	2021-04-22	Initial	Cleared	\N	2024-04-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 311
RE-0311	1300	2021-04-26	Initial	Cleared	\N	2024-04-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 312
RE-0312	1294	2021-04-28	Initial	Cleared	\N	2024-04-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 313
RE-0313	1332	2021-05-05	Review	Cleared	\N	2024-05-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 314
RE-0314	1321	2021-06-29	Initial	Cleared	\N	2024-06-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 315
RE-0315	1297	2021-07-26	Initial	Cleared	\N	2024-07-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 316
RE-0316	1109	2021-07-28	Review	Cleared	\N	2024-07-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 317
RE-0317	1244	2021-08-03	Review	Cleared	\N	2024-08-02	J. Perkins RN COHN	Respirator_evaluations.xlsx row 318
RE-0318	1149	2021-08-19	Initial	Cleared	\N	2024-08-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 319
RE-0319	1150	2021-08-27	Initial	Cleared	\N	2024-08-26	J. Perkins RN COHN	Respirator_evaluations.xlsx row 320
RE-0320	1170	2021-09-13	Review	Cleared	\N	2024-09-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 321
RE-0321	1236	2021-09-16	Review	Cleared	\N	2024-09-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 322
RE-0322	1215	2021-09-23	Review	Cleared	\N	2024-09-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 323
RE-0323	1179	2021-10-25	Review	Cleared	\N	2024-10-24	J. Perkins RN COHN	Respirator_evaluations.xlsx row 324
RE-0324	1024	2022-02-14	Review	Cleared with limits	No entry above 85 F	2025-02-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 325
RE-0325	1343	2022-03-28	Initial	Cleared	\N	2025-03-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 326
RE-0326	1030	2022-04-13	Review	Cleared	\N	2025-04-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 327
RE-0327	1147	2022-04-25	Initial	Cleared	\N	2025-04-24	J. Perkins RN COHN	Respirator_evaluations.xlsx row 328
RE-0328	1265	2022-05-16	Review	Cleared	\N	2025-05-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 329
RE-0329	1158	2022-05-16	Initial	Cleared	\N	2025-05-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 330
RE-0330	1234	2022-05-17	Initial	Cleared	\N	2025-05-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 331
RE-0331	1303	2022-05-23	Review	Cleared	\N	2025-05-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 332
RE-0332	1174	2022-05-23	Initial	Cleared	\N	2025-05-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 333
RE-0333	1074	2022-07-01	Review	Cleared	\N	2025-06-30	J. Perkins RN COHN	Respirator_evaluations.xlsx row 334
RE-0334	1313	2022-08-01	Review	Cleared with limits	PAPR only	2025-07-31	J. Perkins RN COHN	Respirator_evaluations.xlsx row 335
RE-0335	1118	2022-08-02	Initial	Cleared	\N	2025-08-01	J. Perkins RN COHN	Respirator_evaluations.xlsx row 336
RE-0336	1089	2022-08-15	Review	Cleared	\N	2025-08-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 337
RE-0337	1182	2022-08-19	Review	Cleared	\N	2025-08-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 338
RE-0338	1302	2022-08-31	Review	Cleared	\N	2025-08-30	J. Perkins RN COHN	Respirator_evaluations.xlsx row 339
RE-0339	1289	2022-09-05	Review	Cleared with limits	Half-mask only	2025-09-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 340
RE-0340	1001	2022-09-06	Review	Cleared	\N	2025-09-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 341
RE-0341	1110	2022-09-06	Review	Cleared	\N	2025-09-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 342
RE-0342	1177	2022-09-06	Review	Cleared	\N	2025-09-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 343
RE-0343	1175	2022-09-06	Initial	Cleared	\N	2025-09-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 344
RE-0344	1312	2022-09-09	Review	Cleared	\N	2025-09-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 345
RE-0345	1115	2022-09-12	Review	Cleared	\N	2025-09-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 346
RE-0346	1140	2022-09-12	Review	Cleared	\N	2025-09-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 347
RE-0347	1033	2022-09-15	Review	Cleared	\N	2025-09-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 348
RE-0348	1239	2022-09-20	Review	Cleared	\N	2025-09-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 349
RE-0349	1329	2022-09-26	Review	Cleared	\N	2025-09-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 350
RE-0350	1306	2022-09-26	Review	Cleared	\N	2025-09-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 351
RE-0351	1191	2022-09-28	Review	Cleared	\N	2025-09-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 352
RE-0352	1206	2022-09-29	Review	Cleared with limits	Half-mask only	2025-09-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 353
RE-0353	1338	2022-09-29	Review	Not cleared	\N	2023-01-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 354
RE-0354	1095	2022-10-03	Review	Cleared	\N	2025-10-02	J. Perkins RN COHN	Respirator_evaluations.xlsx row 355
RE-0355	1337	2022-10-03	Review	Cleared	\N	2025-10-02	J. Perkins RN COHN	Respirator_evaluations.xlsx row 356
RE-0356	1259	2022-10-05	Review	Cleared	\N	2025-10-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 357
RE-0357	1022	2022-10-17	Review	Cleared	\N	2025-10-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 358
RE-0358	1099	2022-10-17	Review	Cleared	\N	2025-10-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 359
RE-0359	1181	2022-10-18	Review	Cleared	\N	2025-10-17	J. Perkins RN COHN	Respirator_evaluations.xlsx row 360
RE-0360	1168	2022-10-20	Review	Cleared	\N	2025-10-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 361
RE-0361	1221	2022-10-20	Review	Cleared	\N	2025-10-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 362
RE-0362	1023	2022-10-26	Review	Cleared with limits	Half-mask only	2025-10-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 363
RE-0363	1232	2022-11-02	Review	Cleared	\N	2025-11-01	J. Perkins RN COHN	Respirator_evaluations.xlsx row 364
RE-0364	1114	2022-11-07	Review	Cleared	\N	2025-11-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 365
RE-0365	1169	2022-11-07	Review	Cleared with limits	No entry above 85 F	2025-11-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 366
RE-0366	1222	2022-11-21	Review	Not cleared	\N	2023-03-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 367
RE-0367	1155	2022-11-28	Initial	Cleared	\N	2025-11-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 368
RE-0368	1146	2022-12-02	Initial	Cleared	\N	2025-12-01	J. Perkins RN COHN	Respirator_evaluations.xlsx row 369
RE-0369	1078	2022-12-05	Initial	Cleared	\N	2025-12-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 370
RE-0370	1086	2022-12-12	Review	Cleared	\N	2025-12-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 371
RE-0371	1107	2022-12-16	Review	Cleared with limits	Max 1 hour continuous	2025-12-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 372
RE-0372	1085	2023-01-05	Review	Cleared	\N	2026-01-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 373
RE-0373	1285	2023-01-06	Review	Cleared	\N	2026-01-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 374
RE-0374	1026	2023-01-06	Review	Cleared	\N	2026-01-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 375
RE-0375	1304	2023-01-09	Review	Cleared	\N	2026-01-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 376
RE-0376	1051	2023-01-09	Review	Cleared	\N	2026-01-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 377
RE-0377	1126	2023-01-11	Review	Cleared	\N	2026-01-10	J. Perkins RN COHN	Respirator_evaluations.xlsx row 378
RE-0378	1190	2023-01-13	Review	Cleared	\N	2026-01-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 379
RE-0379	1338	2023-01-27	Review	Cleared	\N	2026-01-26	J. Perkins RN COHN	Respirator_evaluations.xlsx row 380
RE-0380	1021	2023-01-30	Review	Cleared	\N	2026-01-29	J. Perkins RN COHN	Respirator_evaluations.xlsx row 381
RE-0381	1196	2023-02-06	Review	Cleared	\N	2026-02-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 382
RE-0382	1048	2023-02-07	Review	Cleared with limits	Max 1 hour continuous	2026-02-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 383
RE-0383	1055	2023-02-13	Review	Cleared	\N	2026-02-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 384
RE-0384	1045	2023-02-13	Review	Cleared	\N	2026-02-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 385
RE-0385	1226	2023-02-21	Review	Cleared	\N	2026-02-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 386
RE-0386	1286	2023-02-22	Review	Cleared	\N	2026-02-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 387
RE-0387	1064	2023-02-24	Review	Cleared	\N	2026-02-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 388
RE-0388	1098	2023-03-01	Review	Cleared	\N	2026-02-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 389
RE-0389	1178	2023-03-06	Review	Cleared with limits	Half-mask only	2026-03-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 390
RE-0390	1231	2023-03-13	Review	Cleared	\N	2026-03-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 391
RE-0391	1256	2023-03-13	Review	Cleared	\N	2026-03-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 392
RE-0392	1251	2023-03-13	Review	Cleared	\N	2026-03-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 393
RE-0393	1112	2023-03-15	Review	Cleared	\N	2026-03-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 394
RE-0394	1061	2023-03-20	Review	Cleared with limits	PAPR only	2026-03-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 395
RE-0395	1248	2023-03-20	Review	Cleared with limits	PAPR only	2026-03-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 396
RE-0396	1148	2023-03-20	Review	Cleared	\N	2026-03-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 397
RE-0397	1222	2023-03-21	Review	Cleared	\N	2026-03-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 398
RE-0398	1263	2023-03-24	Review	Cleared	\N	2026-03-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 399
RE-0399	1246	2023-04-03	Review	Cleared	\N	2026-04-02	J. Perkins RN COHN	Respirator_evaluations.xlsx row 400
RE-0400	1267	2023-04-03	Review	Cleared	\N	2026-04-02	J. Perkins RN COHN	Respirator_evaluations.xlsx row 401
RE-0401	1262	2023-04-04	Review	Cleared	\N	2026-04-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 402
RE-0402	1138	2023-04-04	Review	Cleared	\N	2026-04-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 403
RE-0403	1101	2023-04-05	Review	Cleared	\N	2026-04-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 404
RE-0404	1153	2023-04-06	Review	Cleared	\N	2026-04-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 405
RE-0405	1031	2023-04-06	Review	Cleared	\N	2026-04-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 406
RE-0406	1122	2023-04-10	Review	Cleared	\N	2026-04-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 407
RE-0407	1233	2023-04-10	Review	Cleared	\N	2026-04-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 408
RE-0408	1009	2023-04-10	Initial	Cleared with limits	No entry above 85 F	2026-04-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 409
RE-0409	1331	2023-04-17	Review	Not cleared	\N	2023-08-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 410
RE-0410	1072	2023-05-01	Review	Cleared	\N	2026-04-30	J. Perkins RN COHN	Respirator_evaluations.xlsx row 411
RE-0411	1237	2023-05-01	Initial	Cleared	\N	2026-04-30	J. Perkins RN COHN	Respirator_evaluations.xlsx row 412
RE-0412	1172	2023-05-03	Review	Cleared	\N	2026-05-02	J. Perkins RN COHN	Respirator_evaluations.xlsx row 413
RE-0413	1305	2023-05-15	Review	Cleared	\N	2026-05-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 414
RE-0414	1143	2023-05-15	Review	Cleared	\N	2026-05-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 415
RE-0415	1200	2023-05-15	Review	Cleared	\N	2026-05-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 416
RE-0416	1161	2023-06-05	Review	Cleared	\N	2026-06-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 417
RE-0417	1004	2023-06-09	Initial	Cleared	\N	2026-06-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 418
RE-0418	1261	2023-07-04	Review	Cleared	\N	2026-07-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 419
RE-0419	1238	2023-07-06	Review	Cleared	\N	2026-07-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 420
RE-0420	1127	2023-07-10	Review	Cleared	\N	2026-07-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 421
RE-0421	1187	2023-07-21	Review	Cleared	\N	2026-07-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 422
RE-0422	1330	2023-08-03	Review	Cleared	\N	2026-08-02	J. Perkins RN COHN	Respirator_evaluations.xlsx row 423
RE-0423	1111	2023-08-09	Initial	Cleared	\N	2026-08-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 424
RE-0424	1331	2023-08-15	Review	Not cleared	\N	2023-12-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 425
RE-0425	1288	2023-09-05	Review	Cleared	\N	2026-09-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 426
RE-0426	1342	2023-09-08	Review	Cleared with limits	PAPR only	2026-09-07	J. Perkins RN COHN	Respirator_evaluations.xlsx row 427
RE-0427	1264	2023-09-14	Initial	Cleared	\N	2026-09-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 428
RE-0428	1028	2023-09-15	Review	Cleared	\N	2026-09-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 429
RE-0429	1195	2023-09-19	Review	Cleared	\N	2026-09-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 430
RE-0430	1310	2023-10-09	Review	Cleared	\N	2026-10-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 431
RE-0431	1166	2023-10-26	Review	Cleared with limits	No entry above 85 F	2026-10-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 432
RE-0432	1311	2023-11-13	Initial	Cleared	\N	2026-11-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 433
RE-0433	1104	2023-11-17	Initial	Cleared	\N	2026-11-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 434
RE-0434	1331	2023-12-13	Review	Cleared	\N	2026-12-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 435
RE-0435	1124	2024-01-11	Review	Cleared	\N	2027-01-10	J. Perkins RN COHN	Respirator_evaluations.xlsx row 436
RE-0436	1272	2024-01-15	Review	Cleared with limits	No entry above 85 F	2027-01-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 437
RE-0437	1339	2024-01-22	Review	Cleared	\N	2027-01-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 438
RE-0438	1230	2024-01-26	Review	Cleared	\N	2027-01-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 439
RE-0439	1144	2024-01-29	Review	Cleared	\N	2027-01-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 440
RE-0440	1223	2024-01-30	Initial	Cleared	\N	2027-01-29	J. Perkins RN COHN	Respirator_evaluations.xlsx row 441
RE-0441	1077	2024-02-09	Review	Cleared with limits	No entry above 85 F	2027-02-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 442
RE-0442	1212	2024-02-19	Review	Cleared	\N	2027-02-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 443
RE-0443	1019	2024-03-11	Review	Cleared	\N	2027-03-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 444
RE-0444	1315	2024-03-12	Review	Cleared	\N	2027-03-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 445
RE-0445	1039	2024-03-18	Review	Cleared	\N	2027-03-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 446
RE-0446	1300	2024-03-21	Review	Cleared	\N	2027-03-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 447
RE-0447	1204	2024-03-28	Review	Cleared	\N	2027-03-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 448
RE-0448	1229	2024-04-01	Review	Cleared with limits	Half-mask only	2027-04-01	J. Perkins RN COHN	Respirator_evaluations.xlsx row 449
RE-0449	1275	2024-04-08	Review	Cleared	\N	2027-04-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 450
RE-0450	1205	2024-04-08	Review	Cleared with limits	PAPR only	2027-04-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 451
RE-0451	1096	2024-04-09	Review	Cleared	\N	2027-04-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 452
RE-0452	1202	2024-04-15	Review	Cleared	\N	2027-04-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 453
RE-0453	1020	2024-04-18	Review	Not cleared	\N	2024-08-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 454
RE-0454	1227	2024-04-22	Review	Cleared	\N	2027-04-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 455
RE-0455	1128	2024-04-25	Review	Cleared	\N	2027-04-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 456
RE-0456	1281	2024-04-29	Review	Not cleared	\N	2024-08-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 457
RE-0457	1294	2024-04-29	Review	Cleared	\N	2027-04-29	J. Perkins RN COHN	Respirator_evaluations.xlsx row 458
RE-0458	1280	2024-05-03	Review	Cleared	\N	2027-05-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 459
RE-0459	1332	2024-05-06	Review	Cleared	\N	2027-05-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 460
RE-0460	1156	2024-05-06	Initial	Cleared	\N	2027-05-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 461
RE-0461	1035	2024-05-09	Review	Cleared with limits	Max 1 hour continuous	2027-05-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 462
RE-0462	1063	2024-05-13	Review	Cleared	\N	2027-05-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 463
RE-0463	1109	2024-07-29	Review	Not cleared	\N	2024-11-26	J. Perkins RN COHN	Respirator_evaluations.xlsx row 464
RE-0464	1236	2024-08-12	Review	Cleared	\N	2027-08-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 465
RE-0465	1020	2024-08-16	Review	Cleared	\N	2027-08-16	J. Perkins RN COHN	Respirator_evaluations.xlsx row 466
RE-0466	1297	2024-08-19	Review	Cleared	\N	2027-08-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 467
RE-0467	1066	2024-08-22	Initial	Cleared	\N	2027-08-22	J. Perkins RN COHN	Respirator_evaluations.xlsx row 468
RE-0468	1281	2024-08-26	Review	Cleared	\N	2027-08-26	J. Perkins RN COHN	Respirator_evaluations.xlsx row 469
RE-0469	1244	2024-08-27	Review	Cleared	\N	2027-08-27	J. Perkins RN COHN	Respirator_evaluations.xlsx row 470
RE-0470	1199	2024-09-09	Initial	Cleared with limits	PAPR only	2027-09-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 471
RE-0471	1150	2024-09-20	Review	Cleared	\N	2027-09-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 472
RE-0472	1170	2024-10-07	Review	Cleared	\N	2027-10-07	J. Perkins RN COHN	Respirator_evaluations.xlsx row 473
RE-0473	1323	2024-11-20	Initial	Cleared	\N	2027-11-20	J. Perkins RN COHN	Respirator_evaluations.xlsx row 474
RE-0474	1109	2024-11-25	Review	Cleared	\N	2027-11-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 475
RE-0475	1025	2024-12-02	Initial	Cleared	\N	2027-12-02	J. Perkins RN COHN	Respirator_evaluations.xlsx row 476
RE-0476	1241	2024-12-30	Initial	Not cleared	\N	2025-04-29	J. Perkins RN COHN	Respirator_evaluations.xlsx row 477
RE-0477	1024	2025-01-07	Review	Cleared	\N	2028-01-07	J. Perkins RN COHN	Respirator_evaluations.xlsx row 478
RE-0478	1333	2025-01-28	Initial	Cleared	\N	2028-01-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 479
RE-0479	1343	2025-02-18	Review	Cleared	\N	2028-02-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 480
RE-0480	1147	2025-03-19	Review	Cleared	\N	2028-03-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 481
RE-0481	1234	2025-04-11	Review	Cleared	\N	2028-04-10	J. Perkins RN COHN	Respirator_evaluations.xlsx row 482
RE-0482	1030	2025-04-14	Review	Cleared	\N	2028-04-13	J. Perkins RN COHN	Respirator_evaluations.xlsx row 483
RE-0483	1241	2025-04-29	Review	Cleared	\N	2028-04-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 484
RE-0484	1174	2025-05-22	Review	Cleared	\N	2028-05-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 485
RE-0485	1074	2025-05-26	Review	Cleared	\N	2028-05-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 486
RE-0486	1265	2025-06-09	Review	Cleared	\N	2028-06-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 487
RE-0487	1303	2025-06-16	Review	Cleared	\N	2028-06-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 488
RE-0488	1313	2025-06-24	Review	Cleared	\N	2028-06-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 489
RE-0489	1089	2025-07-09	Review	Cleared	\N	2028-07-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 490
RE-0490	1110	2025-08-01	Review	Cleared	\N	2028-07-31	J. Perkins RN COHN	Respirator_evaluations.xlsx row 491
RE-0491	1239	2025-08-15	Review	Cleared	\N	2028-08-14	J. Perkins RN COHN	Respirator_evaluations.xlsx row 492
RE-0492	1191	2025-08-25	Review	Cleared	\N	2028-08-24	J. Perkins RN COHN	Respirator_evaluations.xlsx row 493
RE-0493	1206	2025-08-25	Review	Not cleared	\N	2025-12-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 494
RE-0494	1118	2025-08-26	Review	Cleared	\N	2028-08-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 495
RE-0495	1289	2025-09-04	Review	Cleared	\N	2028-09-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 496
RE-0496	1001	2025-09-05	Review	Cleared	\N	2028-09-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 497
RE-0497	1177	2025-09-05	Review	Not cleared	\N	2026-01-03	J. Perkins RN COHN	Respirator_evaluations.xlsx row 498
RE-0498	1175	2025-09-05	Review	Cleared	\N	2028-09-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 499
RE-0499	1312	2025-09-08	Review	Cleared with limits	PAPR only	2028-09-07	J. Perkins RN COHN	Respirator_evaluations.xlsx row 500
RE-0500	1022	2025-09-10	Review	Cleared	\N	2028-09-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 501
RE-0501	1115	2025-09-10	Review	Not cleared	\N	2026-01-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 502
RE-0502	1140	2025-09-11	Review	Cleared	\N	2028-09-10	J. Perkins RN COHN	Respirator_evaluations.xlsx row 503
RE-0503	1181	2025-09-12	Review	Cleared	\N	2028-09-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 504
RE-0504	1182	2025-09-12	Review	Cleared	\N	2028-09-11	J. Perkins RN COHN	Respirator_evaluations.xlsx row 505
RE-0505	1023	2025-09-22	Review	Cleared	\N	2028-09-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 506
RE-0506	1302	2025-09-24	Review	Cleared	\N	2028-09-23	J. Perkins RN COHN	Respirator_evaluations.xlsx row 507
RE-0507	1095	2025-09-30	Review	Cleared	\N	2028-09-29	J. Perkins RN COHN	Respirator_evaluations.xlsx row 508
RE-0508	1169	2025-10-02	Review	Cleared	\N	2028-10-01	J. Perkins RN COHN	Respirator_evaluations.xlsx row 509
RE-0509	1033	2025-10-09	Review	Cleared	\N	2028-10-08	J. Perkins RN COHN	Respirator_evaluations.xlsx row 510
RE-0510	1099	2025-10-16	Review	Cleared	\N	2028-10-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 511
RE-0511	1306	2025-10-20	Review	Cleared	\N	2028-10-19	J. Perkins RN COHN	Respirator_evaluations.xlsx row 512
RE-0512	1146	2025-10-27	Review	Cleared	\N	2028-10-26	J. Perkins RN COHN	Respirator_evaluations.xlsx row 513
RE-0513	1078	2025-10-28	Review	Not cleared	\N	2026-02-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 514
RE-0514	1259	2025-10-29	Review	Cleared	\N	2028-10-28	J. Perkins RN COHN	Respirator_evaluations.xlsx row 515
RE-0515	1107	2025-11-10	Review	Cleared	\N	2028-11-09	J. Perkins RN COHN	Respirator_evaluations.xlsx row 516
RE-0516	1168	2025-11-13	Review	Cleared	\N	2028-11-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 517
RE-0517	1221	2025-11-13	Review	Cleared	\N	2028-11-12	J. Perkins RN COHN	Respirator_evaluations.xlsx row 518
RE-0518	1232	2025-11-26	Review	Cleared	\N	2028-11-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 519
RE-0519	1085	2025-12-01	Review	Cleared	\N	2028-11-30	J. Perkins RN COHN	Respirator_evaluations.xlsx row 520
RE-0520	1206	2025-12-22	Review	Cleared with limits	Max 1 hour continuous	2028-12-21	J. Perkins RN COHN	Respirator_evaluations.xlsx row 521
RE-0521	1021	2025-12-25	Review	Cleared	\N	2028-12-24	J. Perkins RN COHN	Respirator_evaluations.xlsx row 522
RE-0522	1196	2025-12-31	Review	Cleared with limits	No entry above 85 F	2028-12-30	J. Perkins RN COHN	Respirator_evaluations.xlsx row 523
RE-0523	1086	2026-01-05	Review	Cleared	\N	2029-01-04	J. Perkins RN COHN	Respirator_evaluations.xlsx row 524
RE-0524	1177	2026-01-05	Review	Not cleared	\N	2026-05-05	J. Perkins RN COHN	Respirator_evaluations.xlsx row 525
RE-0525	1304	2026-01-07	Review	Cleared	\N	2029-01-06	J. Perkins RN COHN	Respirator_evaluations.xlsx row 526
RE-0526	1115	2026-01-08	Review	Cleared	\N	2029-01-07	J. Perkins RN COHN	Respirator_evaluations.xlsx row 527
RE-0527	1226	2026-01-16	Review	Cleared	\N	2029-01-15	J. Perkins RN COHN	Respirator_evaluations.xlsx row 528
RE-0528	1064	2026-01-19	Review	Cleared with limits	Half-mask only	2029-01-18	J. Perkins RN COHN	Respirator_evaluations.xlsx row 529
RE-0529	1338	2026-01-26	Review	Cleared	\N	2029-01-25	J. Perkins RN COHN	Respirator_evaluations.xlsx row 530
\.

COPY health.respirator_clinical_note (evaluation_no, note) FROM stdin;
RE-0001	Hypertension on two medications
RE-0012	Mild asthma, stable on controller
RE-0027	Uncontrolled hypertension 168/104, referred to own physician
RE-0032	Insulin-treated diabetes with recent lows
RE-0038	Hypertension on two medications
RE-0048	Claustrophobia, tolerates loose-fitting hood
RE-0050	Recent stent (4 mo.), awaiting cardiology letter
RE-0052	Asthma, inhaler daily; spirometry FEV1 64% predicted
RE-0056	Claustrophobia, tolerates loose-fitting hood
RE-0060	Claustrophobia, tolerates loose-fitting hood
RE-0062	Asthma, inhaler daily; spirometry FEV1 64% predicted
RE-0066	Claustrophobia, tolerates loose-fitting hood
RE-0068	Hypertension on two medications
RE-0072	Claustrophobia, tolerates loose-fitting hood
RE-0074	Claustrophobia, tolerates loose-fitting hood
RE-0077	Insulin-treated diabetes with recent lows
RE-0097	Claustrophobia, tolerates loose-fitting hood
RE-0102	Uncontrolled hypertension 168/104, referred to own physician
RE-0104	Claustrophobia, tolerates loose-fitting hood
RE-0111	Hypertension on two medications
RE-0115	Hypertension on two medications
RE-0121	Uncontrolled hypertension 168/104, referred to own physician
RE-0123	Claustrophobia, tolerates loose-fitting hood
RE-0132	Recent stent (4 mo.), awaiting cardiology letter
RE-0152	Hypertension on two medications
RE-0154	Claustrophobia, tolerates loose-fitting hood
RE-0163	Claustrophobia, tolerates loose-fitting hood
RE-0171	Seizure last winter, medication being adjusted
RE-0175	Mild asthma, stable on controller
RE-0176	Old MI 2011, cleared by cardiologist
RE-0187	Seizure last winter, medication being adjusted
RE-0200	Mild asthma, stable on controller
RE-0224	Mild asthma, stable on controller
RE-0235	Insulin-treated diabetes with recent lows
RE-0241	Hypertension on two medications
RE-0242	Mild asthma, stable on controller
RE-0247	Hypertension on two medications
RE-0260	Recent stent (4 mo.), awaiting cardiology letter
RE-0262	Claustrophobia, tolerates loose-fitting hood
RE-0263	Insulin-treated diabetes with recent lows
RE-0272	Hypertension on two medications
RE-0273	COPD, FEV1/FVC 0.58
RE-0281	Mild asthma, stable on controller
RE-0282	Mild asthma, stable on controller
RE-0283	Seizure last winter, medication being adjusted
RE-0290	Mild asthma, stable on controller
RE-0297	Uncontrolled hypertension 168/104, referred to own physician
RE-0301	Severe claustrophobia, panic episode in mask
RE-0324	Hypertension on two medications
RE-0334	Claustrophobia, tolerates loose-fitting hood
RE-0339	Mild asthma, stable on controller
RE-0352	Mild asthma, stable on controller
RE-0353	COPD, FEV1/FVC 0.58
RE-0362	Mild asthma, stable on controller
RE-0365	Hypertension on two medications
RE-0366	Recent stent (4 mo.), awaiting cardiology letter
RE-0371	Old MI 2011, cleared by cardiologist
RE-0382	Old MI 2011, cleared by cardiologist
RE-0389	Mild asthma, stable on controller
RE-0394	Claustrophobia, tolerates loose-fitting hood
RE-0395	Claustrophobia, tolerates loose-fitting hood
RE-0408	Hypertension on two medications
RE-0409	Seizure last winter, medication being adjusted
RE-0424	Insulin-treated diabetes with recent lows
RE-0426	Claustrophobia, tolerates loose-fitting hood
RE-0431	Hypertension on two medications
RE-0436	Hypertension on two medications
RE-0441	Hypertension on two medications
RE-0448	Mild asthma, stable on controller
RE-0450	Claustrophobia, tolerates loose-fitting hood
RE-0453	COPD, FEV1/FVC 0.58
RE-0456	Recent stent (4 mo.), awaiting cardiology letter
RE-0461	Old MI 2011, cleared by cardiologist
RE-0463	COPD, FEV1/FVC 0.58
RE-0470	Claustrophobia, tolerates loose-fitting hood
RE-0476	Asthma, inhaler daily; spirometry FEV1 64% predicted
RE-0493	Seizure last winter, medication being adjusted
RE-0497	Severe claustrophobia, panic episode in mask
RE-0499	Claustrophobia, tolerates loose-fitting hood
RE-0501	Seizure last winter, medication being adjusted
RE-0513	Uncontrolled hypertension 168/104, referred to own physician
RE-0520	Old MI 2011, cleared by cardiologist
RE-0522	Hypertension on two medications
RE-0524	Asthma, inhaler daily; spirometry FEV1 64% predicted
RE-0528	Mild asthma, stable on controller
\.

COPY health.family_history_closed (evaluation_no, family_history) FROM stdin;
RE-0001	none known
RE-0002	Brother emphysema
RE-0003	none known
RE-0004	none known
RE-0005	none known
RE-0006	None
RE-0008	None
RE-0010	none known
RE-0012	none known
RE-0013	none known
RE-0014	Sister pulmonary fibrosis
RE-0015	none known
RE-0018	None
RE-0019	Sister pulmonary fibrosis
RE-0022	None
RE-0026	Father MI at 52
RE-0028	Sister pulmonary fibrosis
RE-0029	Father bypass 1998
RE-0030	none known
RE-0031	Mother COPD
RE-0032	None
RE-0034	none known
RE-0035	None
RE-0037	none known
RE-0038	None
RE-0039	none known
RE-0041	none known
RE-0044	None
RE-0045	none known
RE-0046	None
RE-0047	Sister pulmonary fibrosis
RE-0049	none known
RE-0051	Father bypass 1998
RE-0052	None
RE-0053	none known
RE-0054	None
RE-0055	None
RE-0058	None
RE-0059	none known
RE-0061	Mother asthma
RE-0063	none known
RE-0066	None
RE-0067	none known
RE-0068	None
RE-0069	None
RE-0071	none known
RE-0073	None
RE-0075	None
RE-0077	None
RE-0078	none known
RE-0082	None
RE-0085	Father bypass 1998
RE-0086	Mother asthma
RE-0087	none known
RE-0088	none known
RE-0089	Father bypass 1998
RE-0090	none known
RE-0091	none known
RE-0093	Father bypass 1998
RE-0094	Mother asthma
RE-0096	Brother emphysema
RE-0097	none known
RE-0099	Sister pulmonary fibrosis
RE-0100	none known
RE-0101	None
RE-0102	none known
RE-0103	none known
RE-0104	none known
RE-0106	none known
RE-0107	none known
RE-0108	None
RE-0111	none known
RE-0112	None
RE-0114	Sister pulmonary fibrosis
RE-0115	None
RE-0116	none known
RE-0117	None
RE-0121	Mother COPD
RE-0123	None
RE-0125	None
RE-0126	none known
RE-0127	none known
RE-0131	None
RE-0132	None
RE-0133	none known
RE-0134	None
RE-0136	Father MI at 52
RE-0137	none known
RE-0138	Mother COPD
RE-0140	Sister pulmonary fibrosis
RE-0141	none known
RE-0142	none known
RE-0143	None
RE-0146	none known
RE-0147	Father bypass 1998
RE-0148	none known
RE-0150	Mother asthma
RE-0151	None
RE-0153	none known
RE-0154	None
RE-0155	none known
RE-0157	None
RE-0159	Mother COPD
RE-0160	None
RE-0161	None
RE-0164	Father MI at 52
RE-0165	none known
RE-0167	None
RE-0168	None
RE-0171	Father bypass 1998
RE-0172	Mother asthma
RE-0173	Father bypass 1998
RE-0174	none known
RE-0175	none known
RE-0176	Father bypass 1998
RE-0177	None
RE-0178	none known
RE-0180	none known
RE-0183	None
RE-0184	none known
RE-0185	None
RE-0186	none known
RE-0187	Sister pulmonary fibrosis
RE-0188	none known
RE-0189	none known
RE-0190	none known
RE-0191	None
RE-0193	Father bypass 1998
RE-0194	None
RE-0195	None
RE-0197	Mother asthma
RE-0199	None
RE-0200	none known
RE-0201	None
RE-0203	Father and uncle heart attacks before 60
RE-0204	Father bypass 1998
RE-0206	none known
RE-0207	none known
RE-0208	None
RE-0209	none known
RE-0210	Mother COPD
RE-0211	none known
RE-0212	none known
RE-0213	None
RE-0214	None
RE-0215	None
RE-0217	none known
RE-0220	None
RE-0221	Brother emphysema
RE-0222	none known
RE-0224	none known
RE-0226	none known
RE-0227	Sister pulmonary fibrosis
RE-0228	Sister pulmonary fibrosis
RE-0229	none known
RE-0232	None
RE-0233	None
RE-0234	Sister pulmonary fibrosis
RE-0235	none known
RE-0237	none known
RE-0238	none known
RE-0239	None
RE-0240	none known
RE-0243	none known
RE-0245	none known
RE-0247	None
RE-0248	None
RE-0252	Sister pulmonary fibrosis
RE-0253	Mother COPD
RE-0255	None
RE-0256	none known
RE-0257	none known
RE-0258	None
RE-0259	Father MI at 52
RE-0260	Mother COPD
RE-0261	none known
RE-0262	Mother asthma
RE-0263	None
RE-0266	Father bypass 1998
RE-0267	none known
RE-0269	none known
RE-0270	none known
RE-0271	None
RE-0272	none known
RE-0273	Mother COPD
RE-0274	None
RE-0276	None
RE-0277	Mother COPD
RE-0278	None
RE-0279	none known
RE-0280	Father MI at 52
RE-0282	Mother COPD
RE-0284	None
RE-0286	None
RE-0288	None
RE-0289	none known
RE-0290	None
RE-0291	none known
RE-0292	none known
RE-0293	None
RE-0296	Mother COPD
RE-0297	None
RE-0298	None
RE-0299	none known
RE-0300	none known
RE-0301	None
RE-0302	None
RE-0303	None
RE-0304	none known
RE-0305	none known
RE-0307	Father bypass 1998
RE-0308	none known
RE-0309	Sister pulmonary fibrosis
RE-0312	none known
RE-0313	Mother asthma
RE-0315	none known
RE-0316	None
RE-0317	None
RE-0318	none known
RE-0319	None
RE-0320	Father bypass 1998
RE-0321	none known
RE-0322	none known
RE-0323	Father bypass 1998
RE-0324	None
RE-0325	none known
RE-0326	none known
RE-0327	None
RE-0329	none known
RE-0330	Father and uncle heart attacks before 60
RE-0331	none known
RE-0332	None
RE-0335	none known
RE-0336	none known
RE-0337	Father bypass 1998
RE-0338	Father and uncle heart attacks before 60
RE-0340	none known
RE-0341	none known
RE-0342	None
RE-0343	None
RE-0344	none known
RE-0345	none known
RE-0346	None
RE-0347	none known
RE-0348	none known
RE-0349	None
RE-0351	Mother asthma
RE-0352	None
RE-0353	none known
RE-0354	None
RE-0355	None
RE-0357	none known
RE-0358	None
RE-0360	None
RE-0361	None
RE-0362	None
RE-0363	Father bypass 1998
RE-0364	none known
RE-0365	Mother COPD
RE-0367	Father bypass 1998
RE-0368	Sister pulmonary fibrosis
RE-0369	none known
RE-0372	none known
RE-0373	none known
RE-0375	None
RE-0377	none known
RE-0378	Sister pulmonary fibrosis
RE-0379	none known
RE-0380	Brother emphysema
RE-0382	Sister pulmonary fibrosis
RE-0383	none known
RE-0384	None
RE-0385	Mother COPD
RE-0387	none known
RE-0388	None
RE-0390	Father MI at 52
RE-0391	none known
RE-0393	Mother asthma
RE-0398	Sister pulmonary fibrosis
RE-0400	none known
RE-0403	None
RE-0404	none known
RE-0405	None
RE-0406	none known
RE-0407	None
RE-0408	Father and uncle heart attacks before 60
RE-0412	none known
RE-0413	none known
RE-0415	none known
RE-0416	Father bypass 1998
RE-0417	None
RE-0418	none known
RE-0419	None
RE-0420	None
RE-0422	None
RE-0423	none known
RE-0425	none known
RE-0426	Mother COPD
RE-0427	None
RE-0428	None
RE-0429	Father MI at 52
RE-0431	Mother COPD
RE-0432	Father bypass 1998
RE-0433	none known
RE-0436	None
RE-0437	None
RE-0439	None
RE-0441	None
RE-0444	none known
RE-0447	Mother COPD
RE-0448	none known
RE-0449	none known
RE-0450	None
RE-0451	none known
RE-0452	None
RE-0454	Sister pulmonary fibrosis
RE-0455	None
RE-0456	none known
RE-0457	none known
RE-0458	None
RE-0459	Mother asthma
RE-0460	none known
RE-0461	none known
RE-0462	Father bypass 1998
RE-0463	None
RE-0464	none known
RE-0466	none known
RE-0467	None
RE-0468	none known
RE-0469	None
RE-0471	None
RE-0472	Father bypass 1998
RE-0474	None
RE-0475	None
RE-0476	none known
RE-0477	None
RE-0478	none known
RE-0479	none known
RE-0480	None
RE-0481	Father and uncle heart attacks before 60
RE-0482	none known
RE-0483	none known
RE-0484	None
RE-0487	none known
RE-0489	none known
RE-0490	none known
RE-0491	none known
RE-0492	Mother asthma
RE-0493	None
RE-0494	none known
RE-0496	none known
RE-0497	None
RE-0498	None
RE-0499	none known
RE-0500	none known
RE-0501	none known
RE-0502	None
RE-0504	Father bypass 1998
RE-0505	None
RE-0506	Father and uncle heart attacks before 60
RE-0507	None
RE-0508	Mother COPD
RE-0509	none known
RE-0510	None
RE-0512	Sister pulmonary fibrosis
RE-0513	none known
RE-0516	None
RE-0517	None
RE-0518	Father bypass 1998
RE-0519	none known
RE-0520	None
RE-0521	Brother emphysema
RE-0524	None
RE-0525	None
RE-0526	none known
RE-0527	Mother COPD
RE-0528	none known
RE-0529	none known
\.

COPY health.unplaced_audiogram (source_file, row_ref, van_year, van_test_no, name_on_row, birth_on_row, test_date, record, raw_row, reason) FROM stdin;
PSMT_export_2014-2025.csv	row 668	2021	12	Mabry, Deshawn	20 Dec 1995	2021-04-09	{"head": {"test_date": "2021-04-09", "test_time": "07:46", "test_kind": "annual", "tested_by": "Prairie Sound Mobile Testing", "examiner": "T ROOS", "site": "Holstein", "audiometer": "OTO-5531", "calibrated_on": "2021-01-13", "hours_quiet": 14, "hpd_worn": true, "room_ok": true}, "levels": {"L500": "10", "L1000": "5", "L2000": "0", "L3000": "5", "L4000": "10", "L6000": "5", "L8000": "5", "R500": "5", "R1000": "0", "R2000": "5", "R3000": "0", "R4000": "0", "R6000": "5", "R8000": "10"}}	12,WDCOOP,,MABRY,DESHAWN,19951220,04/09/2021,07:46,Holstein,B,14,Y,Y,T ROOS,OTO-5531,01/13/2021,5,0,5,0,0,5,10,10,5,0,5,10,5,5	No employee number on the row. The name and birth date fit nobody on the roster, past or present.
PSMT_export_2014-2025.csv	row 678	2021	22	Trevino, Ramon	2 Apr 1998	2021-04-09	{"head": {"test_date": "2021-04-09", "test_time": "08:47", "test_kind": "annual", "tested_by": "Prairie Sound Mobile Testing", "examiner": "M DAHL", "site": "Holstein", "audiometer": "OTO-5531", "calibrated_on": "2021-01-13", "hours_quiet": 14, "hpd_worn": true, "room_ok": true}, "levels": {"L500": "10", "L1000": "5", "L2000": "5", "L3000": "10", "L4000": "10", "L6000": "10", "L8000": "5", "R500": "5", "R1000": "10", "R2000": "5", "R3000": "0", "R4000": "0", "R6000": "0", "R8000": "5"}}	22,WDCOOP,,TREVINO,RAMON,19980402,04/09/2021,08:47,Holstein,B,14,Y,Y,M DAHL,OTO-5531,01/13/2021,5,10,5,0,0,0,5,10,5,5,10,10,10,5	No employee number on the row. The name and birth date fit nobody on the roster, past or present.
PSMT_export_2014-2025.csv	row 1118	2023	145	Solis, Ignacio	11 Feb 2001	2023-05-23	{"head": {"test_date": "2023-05-23", "test_time": "07:32", "test_kind": "annual", "tested_by": "Prairie Sound Mobile Testing", "examiner": "J CLARK", "site": "Arthur", "audiometer": "OTO-5531", "calibrated_on": "2023-01-15", "hours_quiet": 24, "hpd_worn": false, "room_ok": true}, "levels": {"L500": "10", "L1000": "0", "L2000": "5", "L3000": "10", "L4000": "0", "L6000": "0", "L8000": "10", "R500": "0", "R1000": "5", "R2000": "0", "R3000": "0", "R4000": "10", "R6000": "5", "R8000": "5"}}	145,WDCOOP,,SOLIS,IGNACIO,20010211,05/23/2023,07:32,Arthur,B,24,N,Y,J CLARK,OTO-5531,01/15/2023,0,5,0,0,10,5,5,10,0,5,10,0,0,10	No employee number on the row. The name and birth date fit nobody on the roster, past or present.
PSMT_export_2014-2025.csv	row 1189	2024	58	Amdahl, Kelsey	5 Aug 1999	2024-04-23	{"head": {"test_date": "2024-04-23", "test_time": "06:40", "test_kind": "annual", "tested_by": "Prairie Sound Mobile Testing", "examiner": "J CLARK", "site": "Galva", "audiometer": "OTO-5531", "calibrated_on": "2024-01-16", "hours_quiet": 15, "hpd_worn": true, "room_ok": true}, "levels": {"L500": "0", "L1000": "0", "L2000": "5", "L3000": "10", "L4000": "0", "L6000": "5", "L8000": "0", "R500": "0", "R1000": "5", "R2000": "0", "R3000": "10", "R4000": "0", "R6000": "10", "R8000": "5"}}	58,WDCOOP,,AMDAHL,KELSEY,19990805,04/23/2024,06:40,Galva,B,15,Y,Y,J CLARK,OTO-5531,01/16/2024,0,5,0,10,0,10,5,0,0,5,10,0,5,0	No employee number on the row. The name and birth date fit nobody on the roster, past or present.
SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 36	\N	\N	Petersen, Dale	\N	2018-02-23	{"head": {"test_date": "2018-02-23", "test_kind": "annual", "tested_by": "Crawford Co. Public Health", "examiner": "R. Thoms RN", "audiometer": "Maico MA-27 #11940", "calibrated_on": "2018-01-08", "quiet_14h": true, "remarks": null}, "levels": {"L500": "15", "L1000": "20", "L2000": "25", "L3000": "40", "L4000": "50", "L6000": "55", "L8000": "60", "R500": "15", "R1000": "15", "R2000": "20", "R3000": "35", "R4000": "50", "R6000": "50", "R8000": "55"}}	\N	No number or birth year on the row. Two men named Dale Petersen (R., no. 4, and T., no. 64) were on the books that day.
\.

COPY health.check_item (kind, standing, person_id, audiogram_id, source_file, row_ref, what, to_do) FROM stdin;
Cannot be placed	Not loaded	\N	\N	PSMT_export_2014-2025.csv	row 668	Deshawn Mabry, born 20 Dec 1995, tested 9 Apr 2021 at Holstein. No employee number on the row, and no such name or birth date on the roster, past or present.	Find out who this was (temporary or agency help?) and place it, or send the record to the right employer.
Cannot be placed	Not loaded	\N	\N	PSMT_export_2014-2025.csv	row 678	Ramon Trevino, born 2 Apr 1998, tested 9 Apr 2021 at Holstein. No employee number on the row, and no such name or birth date on the roster, past or present.	Find out who this was (temporary or agency help?) and place it, or send the record to the right employer.
Cannot be placed	Not loaded	\N	\N	PSMT_export_2014-2025.csv	row 1118	Ignacio Solis, born 11 Feb 2001, tested 23 May 2023 at Arthur. No employee number on the row, and no such name or birth date on the roster, past or present.	Find out who this was (temporary or agency help?) and place it, or send the record to the right employer.
Cannot be placed	Not loaded	\N	\N	PSMT_export_2014-2025.csv	row 1189	Kelsey Amdahl, born 5 Aug 1999, tested 23 Apr 2024 at Galva. No employee number on the row, and no such name or birth date on the roster, past or present.	Find out who this was (temporary or agency help?) and place it, or send the record to the right employer.
Cannot be placed	Not loaded	\N	\N	SVG_hearing_book_2012-2019.xlsx	sheet 2018 row 36	"Petersen, Dale", tested 23 Feb 2018, with no number and no birth year. Dale R. (no. 4, born 1958) and Dale T. (no. 64, born 1987) both worked there, and neither has another test in 2018. The levels look like Dale R.'s other tests and unlike Dale T.'s, but levels do not identify a man.	Look for the 2018 paper chart. Neither man's reference nor his 2025 result depends on it.
Birth date	Loaded with a doubt	1102	201	PSMT_export_2014-2025.csv	row 202	Test of 18 Apr 2016. Number and name agree. The van sheet has birth date 12 May 1961; the roster has 5 Dec 1961. Day and month look exchanged.	Confirm the birth date.
Wrong number keyed	Loaded with a doubt	1251	269	PSMT_export_2014-2025.csv	row 270	Test of 10 Apr 2017. The van keyed number 10053, which is Kayla Hinrichsen's. Name and birth date fit only Juan Rohwer, number 10052, who worked at Holstein and has no other test that year. Loaded to Juan Rohwer.	Confirm against the sign-in sheet.
Birth date	Loaded with a doubt	1074	344	PSMT_export_2014-2025.csv	row 345	Test of 9 Apr 2018. Number and name agree. The van sheet has birth date 8 Jan 1974; the roster has 1 Aug 1974. Day and month look exchanged.	Confirm the birth date.
Birth date	Loaded with a doubt	1102	370	PSMT_export_2014-2025.csv	row 371	Test of 16 Apr 2018. Number and name agree. The van sheet has birth date 12 May 1961; the roster has 5 Dec 1961. Day and month look exchanged.	Confirm the birth date.
Birth date	Loaded with a doubt	1074	804	PSMT_export_2014-2025.csv	row 807	Test of 11 Apr 2022. Number and name agree. The van sheet has birth date 8 Jan 1974; the roster has 1 Aug 1974. Day and month look exchanged.	Confirm the birth date.
Wrong number keyed	Loaded with a doubt	1051	1009	PSMT_export_2014-2025.csv	row 1036	Test of 25 Apr 2023. The van keyed number 10288, which is Todd Jochimsen's. Name and birth date fit only Kenneth Dose, number 10283, who worked at Galva and has no other test that year. Loaded to Kenneth Dose.	Confirm against the sign-in sheet.
Birth date	Loaded with a doubt	1074	1110	PSMT_export_2014-2025.csv	row 1138	Test of 10 Apr 2024. Number and name agree. The van sheet has birth date 8 Jan 1974; the roster has 1 Aug 1974. Day and month look exchanged.	Confirm the birth date.
Wrong number keyed	Loaded with a doubt	1310	1325	PSMT_export_2014-2025.csv	row 1354	Test of 21 Apr 2025. The van keyed number 10191, which is Jason Vollmar's. Name and birth date fit only Juan Vega, number 10162, who worked at Galva and has no other test that year. Loaded to Juan Vega.	Confirm against the sign-in sheet.
Copies differ	Loaded with a doubt	1018	502	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 4	Test of 7 Oct 2019. The Soldier Valley book was typed from the van's printout and differs from the van's own file at R 6000 Hz: book 35, van file 30. The van file was used.	Compare with the printout. No reference depends on it.
Copies differ	Loaded with a doubt	1110	508	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 10	Test of 7 Oct 2019. The Soldier Valley book was typed from the van's printout and differs from the van's own file at L 4000 Hz: book 10, van file 30. The van file was used.	Look at the printout for this one first. It is Dustin Hamann's left reference. If the book were right he would have a recordable shift in 2025. His six later tests all read 30 dB or more at 4000 Hz, so the van file is almost certainly right.
Copies differ	Loaded with a doubt	1131	509	SVG_hearing_book_2012-2019.xlsx	sheet 2019 row 11	Test of 7 Oct 2019. The Soldier Valley book was typed from the van's printout and differs from the van's own file at L 1000 Hz: book 5, van file -5. The van file was used.	Compare with the printout. No reference depends on it.
Two numbers, one person	Loaded with a doubt	1101	\N	WDC_HR_roster_2026-02-02.csv	row 84, row 85	Steven Grell left as number 10144 on 26 Mar 2018 and came back as number 10285 on 20 Feb 2020. Same full name, initial and birth date, so treated as one person with one reference.	Confirm it is the same person.
Two numbers, one person	Loaded with a doubt	1104	\N	WDC_HR_roster_2026-02-02.csv	row 88, row 89	Lyle Haas left as number 10132 on 25 May 2016 and came back as number 10380 on 12 Oct 2023. Same full name, initial and birth date, so treated as one person with one reference.	Confirm it is the same person.
Two numbers, one person	Loaded with a doubt	1144	\N	WDC_HR_roster_2026-02-02.csv	row 123, row 124	Merlin Kuehl left as number 10106 on 8 Feb 2016 and came back as number 10297 on 2 Feb 2021. Same full name, initial and birth date, so treated as one person with one reference.	Confirm it is the same person.
Two numbers, one person	Loaded with a doubt	1146	\N	WDC_HR_roster_2026-02-02.csv	row 126, row 127	Glenn Lahr left as number 10135 on 16 Feb 2017 and came back as number 10367 on 25 Oct 2022. Same full name, initial and birth date, so treated as one person with one reference.	Confirm it is the same person.
Two numbers, one person	Loaded with a doubt	1147	\N	WDC_HR_roster_2026-02-02.csv	row 128, row 129	Kevin Lahr left as number 10120 on 1 Aug 2016 and came back as number 10356 on 4 Mar 2022. Same full name, initial and birth date, so treated as one person with one reference.	Confirm it is the same person.
Two numbers, one person	Loaded with a doubt	1150	\N	WDC_HR_roster_2026-02-02.csv	row 132, row 133	Jessica Leinen left as number 10133 on 3 May 2016 and came back as number 10350 on 17 Aug 2021. Same full name, initial and birth date, so treated as one person with one reference.	Confirm it is the same person.
Two numbers, one person	Loaded with a doubt	1339	\N	WDC_HR_roster_2026-02-02.csv	row 299, row 300	Doug Wulf left as number 10160 on 26 Mar 2018 and came back as number 10296 on 22 Dec 2020. Same full name, initial and birth date, so treated as one person with one reference.	Confirm it is the same person.
Two numbers, one person	Loaded with a doubt	1341	\N	WDC_HR_roster_2026-02-02.csv	row 302, row 303	Curtis Yost left as number 10110 on 17 Aug 2018 and came back as number 10353 on 11 Oct 2021. Same full name, initial and birth date, so treated as one person with one reference.	Confirm it is the same person.
Two employers, one person	Loaded with a doubt	1072	\N	WDC_HR_roster_2026-02-02.csv	row 63	Clint Evers, number 10286, hired 9 Mar 2020, has the same name and birth date (9 Jan 1980) as Clint Evers, Soldier Valley number 53, who left on 14 Oct 2016. The roster does not show the earlier employment. Treated as one person, so his reference is the Soldier Valley audiogram of 10 Feb 2012.	Ask him or HR to confirm. His 2025 shift and its log entry depend on it.
No response	Loaded with a doubt	1093	1289	PSMT_export_2014-2025.csv	row 1318	Vernon Gosch gave no response at 4000 Hz in the left ear on 18 Apr 2025 at the limit of the audiometer (100 dB). It is held as "no response" and counted as 100 dB, so his average of 73.3 dB and shift of 13.3 dB are the least they can be. He has also given no response at 8000 Hz in that ear at every test since 2016.	Nothing to settle for the report. Dr. Fox should see the chart.
Frequency not tested	Loaded with a doubt	1014	1254	PSMT_export_2014-2025.csv	row 1283	Tyler Boysen could not be tested at 3000 Hz in the left ear on 11 Apr 2025. Without it no average can be struck and the left ear cannot be judged for 2025. A level of 35 dB or more there would make a shift; it was 25 dB in 2024.	Have the left ear tested again.
Late retest	Loaded with a doubt	1048	1397	PSMT_export_2014-2025.csv	row 1426	Bruce Dose was retested on 5 Jun 2025, 38 days after his annual test of 28 Apr. The standard allows 30, so the annual test stands. The retest averaged 21.7 dB in the left ear, a shift of 5.0 dB.	Dr. Fox to say whether the shift has gone. If so, the log entry may be lined out.
Meaning of a field	Loaded with a doubt	\N	\N	OCF_Access_tables.xlsx	tblTest, all 206 rows	"QuietOK" is ticked on every Otter Creek test. It was read as "14 hours away from noise before the test", which makes the first test a valid reference. It may have meant only that the room was quiet.	Ask K. Dirksen what was meant. Wade Halligan's 2025 shift is measured from one of these tests. If they do not count, he is measured from his 2021 van test, shows 5 dB, and has no 2025 shift or log entry.
Former name	For information	1206	513	PSMT_export_2014-2025.csv	row 514	Test of 7 Oct 2019. Tested as Thiessen; now Nissen. Number and birth date agree with the roster, which gives the former name.	\N
Former name	For information	1206	627	PSMT_export_2014-2025.csv	row 628	Test of 12 May 2020. Tested as Thiessen; now Nissen. Number and birth date agree with the roster, which gives the former name.	\N
Remark in the book	For information	1022	1494	SVG_hearing_book_2012-2019.xlsx	sheet 2014 row 5	Test of 17 Feb 2014 carries the remark "cold, retest if needed". Kept with the record.	\N
Remark in the book	For information	1072	1587	SVG_hearing_book_2012-2019.xlsx	sheet 2016 row 9	Test of 11 Feb 2016 carries the remark "wax removed by Dr. before test". Kept with the record.	\N
Number used twice	For information	\N	\N	SVG_hearing_book_2012-2019.xlsx	sheet Employees	Soldier Valley gave number 31 to Kayla Frahm (left 19 Dec 2014) and later to Brent Riesberg (hired 11 May 2015). Tests were placed by the date and checked by name and birth year; all agree.	\N
Number used twice	For information	\N	\N	SVG_hearing_book_2012-2019.xlsx	sheet Employees	Soldier Valley gave number 42 to Dustin Wessel (left 16 Oct 2014) and later to Shane Mahnke (hired 20 Oct 2017). Tests were placed by the date and checked by name and birth year; all agree.	\N
Number used twice	For information	\N	\N	SVG_hearing_book_2012-2019.xlsx	sheet Employees	Soldier Valley gave number 47 to Eldon Uhl (left 29 Apr 2016) and later to Hector Morales (hired 29 Aug 2016). Tests were placed by the date and checked by name and birth year; all agree.	\N
Shift not seen by Dr. Fox	For information	1181	1355	PSMT_export_2014-2025.csv	row 1384	Glenn Mordhorst's right ear has shown a shift from his 2012 Soldier Valley audiogram at every test since 2018. None of Dr. Fox's letters mentions him; Dr. Fox wrote in 2019 that he did not have the Soldier Valley book. Soldier Valley put the 2018 loss on its own log, case 15.	Send the whole chart to Dr. Fox. Check whether he was told of the shifts of 2019 to 2024.
Gaps in numbering	For information	\N	\N	OCF_Access_tables.xlsx	tblTest	69 test numbers between 201 and 475 are missing from the Otter Creek file (for example 205, 209 and 211). No levels are left over without a test. Access leaves such gaps when a new record is abandoned, but tests may have been deleted.	Count the Otter Creek paper charts by year: 2013, 29; 2014, 26; 2015, 28; 2016, 26; 2017, 26; 2018, 25; 2019, 25; 2020, 21.
Particulars missing	For information	\N	\N	SVG_hearing_book_2012-2019.xlsx; OCF_Access_tables.xlsx	all tests	The older books do not say whether the room passed a noise check, and Soldier Valley's does not give the job. These are marked "not recorded". No source gives measured background levels for any test room; Prairie Sound's file says only that the check was passed. 29 CFR 1910.95(m)(2) asks for both the job and the room measurements.	Ask Prairie Sound for its room measurements by date.
Noise survey remark	For information	\N	\N	WDC_jobs_and_noise.xlsx	NoiseSurveys row 40	Galva, grain handler, dated 10 Aug 2020: remark reads "leg auger down, repeated 8/2", a date before the survey. Reading of 90.5 dBA loaded as given.	Ms. Washington to check the date.
Received twice	For information	\N	\N	PSMT_export_2014-2025.csv	rows 877 to 900	The Galva day of 21 Apr 2022 is in the file twice, 24 rows each time, alike in every figure. Each test was loaded once. Both row numbers are kept.	\N
Received twice	For information	\N	\N	SVG_hearing_book_2012-2019.xlsx	sheet 2019, rows 4 to 39	The 36 tests of October 2019 in the Soldier Valley book are the van's tests typed in again. Each was loaded once, from the van file, with both row numbers kept.	\N
\.

COPY health.conversion_count (seq, source, records, received, loaded, second_copies, not_loaded, remark) FROM stdin;
1	Prairie Sound export	Audiograms	1425	1397	24	4	Second copies: the Galva day of 21 Apr 2022
2	Soldier Valley hearing book	Audiograms	345	308	36	1	Second copies: October 2019, already in the Prairie Sound export
3	Otter Creek Access tables	Audiograms (tblTest)	206	206	0	0	\N
4	Otter Creek Access tables	Hearing levels (tblLevel)	2884	2884	0	0	14 for each audiogram
5	HR roster	Employment rows	304	304	0	0	296 people; 8 of them have held two numbers
6	Soldier Valley hearing book	Employment rows	75	75	0	0	26 people who never worked for Western Divide; 49 who did
7	Otter Creek Access tables	Employment rows (tblPerson)	59	59	0	0	21 people who left before the merger; 38 who did not
8	Jobs and noise workbook	Job codes	10	10	0	0	\N
9	Jobs and noise workbook	Location and job rows	321	321	0	0	\N
10	Jobs and noise workbook	Noise surveys	108	108	0	0	\N
11	Respirator evaluations	Evaluations	529	529	0	0	85 clinical notes held for the nurse only
12	Respirator evaluations	Family history answers	378	378	0	0	Held closed. See the design paper
13	OSHA 300 entries	Log entries	9	9	0	0	One of the nine is lined out
14	Dr. Fox's letters	Written decisions, by ear	31	31	0	0	30 on references and 1 on cause, from nine letters
\.

COPY health.retention_rule (record_class, years_after_last_separation, authority) FROM stdin;
Respirator evaluations	30	29 CFR 1910.134(m)(1) and 1910.1020(d)(1)(i): employment plus 30 years
Audiograms and decisions on them	30	29 CFR 1910.95(m)(3)(ii) requires the length of employment; kept 30 years as medical records under 1910.1020
Noise surveys	30	29 CFR 1910.1020(d)(1)(ii): exposure records, 30 years
OSHA 300 entries	30	29 CFR 1904.33(a) requires 5 years after the log year; kept with the audiograms that support them
\.

COPY core.app_user (email, full_name, role, location, person_id) FROM stdin;
jperkins@westerndivide.coop	Jean Perkins, RN, COHN	nurse	\N	\N
dfox@westerndivide.coop	Dmitri Fox, Au.D.	audiologist	\N	\N
gwashington@westerndivide.coop	Gloria Washington	safety	\N	1322
sroberts@westerndivide.coop	Susan Roberts	hr	\N	1250
tcarstens@westerndivide.coop	Tony Carstens	manager	Galva	1027
jclaussen@westerndivide.coop	Jeffrey Claussen	manager	Cushing	1034
wconover@westerndivide.coop	Wade Conover	manager	Battle Creek	1040
nfoster@westerndivide.coop	Nancy Foster	manager	Schleswig	1080
dfrahm@westerndivide.coop	Dylan Frahm	manager	Arthur	1082
mjochimsen@westerndivide.coop	Megan Jochimsen	manager	Kiron	1134
lkruse@westerndivide.coop	Lyle Kruse	manager	Ricketts	1142
jnaeve@westerndivide.coop	Jeffrey Naeve	manager	Holstein	1192
\.


-- Numbering of new records goes on from the last one loaded.
DO $$
DECLARE r record;
BEGIN
  FOR r IN SELECT table_schema || '.' || table_name AS t, column_name AS c FROM information_schema.columns
            WHERE table_schema = 'health' AND is_identity = 'YES' LOOP
    EXECUTE format('SELECT setval(pg_get_serial_sequence(%L, %L), (SELECT coalesce(max(%I), 0) + 1 FROM %s), false)', r.t, r.c, r.c, r.t);
  END LOOP;
END $$;

-- ---------------------------------------------------------------------
-- 7  ROW SECURITY, CHANGE LOG AND PRIVILEGES
-- ---------------------------------------------------------------------
SET LOCAL ROLE wdc_owner;

-- Row security on every table of records. With no policy a table refuses. Policies name
-- wdc_api, the owner of the record functions, and ask who is signed on.
DO $$
DECLARE r record; p record;
BEGIN
  FOR r IN SELECT schemaname, tablename FROM pg_tables WHERE schemaname IN ('health','core') LOOP
    EXECUTE format('ALTER TABLE %I.%I ENABLE ROW LEVEL SECURITY', r.schemaname, r.tablename);
  END LOOP;
  FOR p IN SELECT * FROM (VALUES
      -- table                    may read                        may add              may correct
      ('company',                 'nurse,hr,audiologist,safety',  NULL,                NULL),
      ('location',                'nurse,hr,audiologist,safety',  NULL,                NULL),
      ('job',                     'nurse,hr,audiologist,safety',  NULL,                NULL),
      ('person',                  'nurse,hr,audiologist,safety',  'hr',                'hr'),
      ('former_name',             'nurse,hr,audiologist,safety',  'hr',                NULL),
      ('employment',              'nurse,hr,audiologist,safety',  'hr',                'hr'),
      ('assignment',              'nurse,hr,audiologist,safety',  'hr',                'hr'),
      ('noise_survey',            'nurse,audiologist,safety',     'safety',            NULL),
      ('audiogram',               'nurse,audiologist',            'nurse',             'nurse'),
      ('audiogram_level',         'nurse,audiologist',            'nurse',             'nurse'),
      ('audiogram_source',        'nurse,audiologist',            'nurse',             NULL),
      ('reference_decision',      'nurse,audiologist',            'audiologist',       NULL),
      ('work_related_finding',    'nurse,audiologist',            'audiologist',       NULL),
      ('protector_instruction',   'nurse,audiologist',            'nurse,audiologist', 'nurse,audiologist'),
      ('osha300_entry',           'nurse,audiologist,safety',     NULL,                'safety'),
      ('osha300_ear',             'nurse,audiologist,safety',     NULL,                NULL),
      ('respirator_evaluation',   'nurse',                        'nurse',             'nurse'),
      ('respirator_clinical_note','nurse',                        'nurse',             'nurse'),
      ('family_history_closed',   'nurse',                        NULL,                NULL),
      ('scan',                    'nurse,audiologist',            'nurse',             NULL),
      ('unplaced_audiogram',      'nurse',                        NULL,                'nurse'),
      ('check_item',              'nurse',                        NULL,                'nurse')
    ) v(t, may_read, may_add, may_correct) LOOP
    EXECUTE format('GRANT SELECT ON health.%I TO wdc_api', p.t);
    EXECUTE format('CREATE POLICY may_read ON health.%I FOR SELECT TO wdc_api USING ((SELECT core.my_role()) = ANY (%L::text[]))',
                   p.t, '{' || p.may_read || '}');
    IF p.may_add IS NOT NULL THEN
      EXECUTE format('GRANT INSERT ON health.%I TO wdc_api', p.t);
      EXECUTE format('CREATE POLICY may_add ON health.%I FOR INSERT TO wdc_api WITH CHECK ((SELECT core.my_role()) = ANY (%L::text[]))',
                     p.t, '{' || p.may_add || '}');
    END IF;
    IF p.may_correct IS NOT NULL THEN
      EXECUTE format('GRANT UPDATE ON health.%I TO wdc_api', p.t);
      EXECUTE format('CREATE POLICY may_correct ON health.%I FOR UPDATE TO wdc_api USING ((SELECT core.my_role()) = ANY (%L::text[]))',
                     p.t, '{' || p.may_correct || '}');
    END IF;
    -- nobody is given DELETE on anything
    EXECUTE format('CREATE TRIGGER log_change AFTER INSERT OR UPDATE OR DELETE ON health.%I FOR EACH ROW EXECUTE FUNCTION core.log_change()', p.t);
  END LOOP;
END $$;
-- Dr. Fox sees scans of audiograms, not of respirator evaluations.
CREATE POLICY hearing_scans_only ON health.scan AS RESTRICTIVE FOR SELECT TO wdc_api
  USING (evaluation_no IS NULL OR (SELECT core.my_role()) = 'nurse');
CREATE TRIGGER log_change AFTER INSERT OR UPDATE OR DELETE ON core.app_user FOR EACH ROW EXECUTE FUNCTION core.log_change();
GRANT SELECT ON core.ear_result TO wdc_api;

INSERT INTO core.change_log (user_name, table_name, action, reason, new_row)
SELECT 'conversion', 'all', 'LOAD', 'First load of the converted records',
       jsonb_agg(jsonb_build_object('source', source, 'records', records, 'received', received, 'loaded', loaded,
                                    'second copies', second_copies, 'not loaded', not_loaded) ORDER BY seq)
  FROM health.conversion_count;
CREATE TRIGGER permanent BEFORE UPDATE OR DELETE OR TRUNCATE ON core.access_log FOR EACH STATEMENT EXECUTE FUNCTION core.log_is_permanent();
CREATE TRIGGER permanent BEFORE UPDATE OR DELETE OR TRUNCATE ON core.change_log FOR EACH STATEMENT EXECUTE FUNCTION core.log_is_permanent();

-- The van job: add rows to the staging table, run the load, nothing else.
GRANT INSERT ON van.van_row TO wdc_load;
REVOKE INSERT (line_id) ON van.van_row FROM wdc_load;
GRANT EXECUTE ON FUNCTION van.load_file(text) TO wdc_load;
RESET ROLE;

-- The application: the functions in schema app, and no table anywhere.
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA app TO wdc_app;
REVOKE CREATE ON SCHEMA app FROM wdc_api;

-- ---------------------------------------------------------------------
-- 8  SELF-CHECK. A failure here undoes the whole script.
-- ---------------------------------------------------------------------
DO $$
DECLARE r record; n int;
BEGIN
  FOR r IN SELECT * FROM (VALUES
      ('people',                (SELECT count(*) FROM health.person),                 343),
      ('employment periods',    (SELECT count(*) FROM health.employment),             438),
      ('audiograms',            (SELECT count(*) FROM health.audiogram),              1911),
      ('hearing levels',        (SELECT count(*) FROM health.audiogram_level),        26754),
      ('source rows',           (SELECT count(*) FROM health.audiogram_source),       1971),
      ('unplaced audiograms',   (SELECT count(*) FROM health.unplaced_audiogram),     5),
      ('respirator evaluations',(SELECT count(*) FROM health.respirator_evaluation),  529),
      ('reference decisions',   (SELECT count(*) FROM health.reference_decision),     30)) v(what, found, expected) LOOP
    IF r.found <> r.expected THEN RAISE EXCEPTION 'Self-check: % % loaded, % expected', r.found, r.what, r.expected; END IF;
  END LOOP;
  -- every audiogram can be traced to a file and row
  SELECT count(*) INTO n FROM health.audiogram a WHERE NOT EXISTS
    (SELECT 1 FROM health.audiogram_source s WHERE s.audiogram_id = a.audiogram_id AND s.standing = 'loaded');
  IF n > 0 THEN RAISE EXCEPTION 'Self-check: % audiograms have no source row', n; END IF;
  -- the rules find, year by year, every hearing loss that is on the OSHA 300 Logs of 2016 to 2023
  SELECT count(*) INTO n FROM health.osha300_entry h JOIN health.osha300_ear e USING (entry_id)
   WHERE NOT EXISTS (SELECT 1 FROM core.compare_year(h.log_year, make_date(h.log_year,12,31)) c
                      WHERE c.person_id = h.person_id AND c.ear = e.ear AND c.sts AND c.to_record = 'Yes');
  IF n > 0 THEN RAISE EXCEPTION 'Self-check: % logged hearing losses are not found by the shift rules', n; END IF;
  -- the application and the van job hold no right to read any table
  SELECT count(*) INTO n FROM pg_class c JOIN pg_namespace s ON s.oid = c.relnamespace
   WHERE s.nspname IN ('health','core','app','van') AND c.relkind IN ('r','v','m')
     AND (has_table_privilege('wdc_app', c.oid, 'SELECT') OR has_table_privilege('wdc_load', c.oid, 'SELECT')
          OR has_table_privilege('wdc_maint', c.oid, 'SELECT'));
  IF n > 0 THEN RAISE EXCEPTION 'Self-check: a login can read % tables directly', n; END IF;
END $$;

COMMIT;

ANALYZE;
\echo 'wdc_health.sql has run to the end. 343 people, 1911 audiograms and 529 respirator evaluations are loaded.'
\echo 'Now set passwords for wdc_app, wdc_load and wdc_maint, then remove or lock away this file. It holds health records.'
