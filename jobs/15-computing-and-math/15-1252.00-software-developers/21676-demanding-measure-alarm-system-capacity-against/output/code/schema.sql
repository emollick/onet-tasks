-- Tables. All times are UTC text 'YYYY-MM-DD HH:MM:SS' unless the column name says _local (Eastern).
PRAGMA foreign_keys = ON;

CREATE TABLE source_file (file TEXT PRIMARY KEY, sha256 TEXT NOT NULL, table_name TEXT, rows_loaded INTEGER);

CREATE TABLE utc_offset (            -- Eastern clock changes, so SQL can turn UTC into local time
  from_utc TEXT PRIMARY KEY, to_utc TEXT NOT NULL, offset_h INTEGER NOT NULL);

CREATE TABLE setting (key TEXT PRIMARY KEY, value TEXT NOT NULL);            -- dispatcher.yaml, flattened
CREATE TABLE release_note (release TEXT, released_on TEXT, who TEXT, note TEXT);  -- CHANGELOG.md

CREATE TABLE farm (
  farm_id TEXT PRIMARY KEY, farm_name TEXT, county TEXT,
  premises_id TEXT UNIQUE,           -- upper case, trimmed
  type TEXT, status TEXT CHECK (status IN ('active','cancelled')), enrolled_on TEXT);
CREATE TABLE farm_contact (
  farm_id TEXT REFERENCES farm, contact_no INTEGER, name TEXT, phone TEXT,
  PRIMARY KEY (farm_id, contact_no));
CREATE TABLE house (
  controller_id TEXT PRIMARY KEY, farm_id TEXT NOT NULL REFERENCES farm, house_no INTEGER, model TEXT,
  link TEXT CHECK (link IN ('wired','cell')), power_delay_s INTEGER, other_delay_s INTEGER,
  heartbeat_min INTEGER);

CREATE TABLE alarm_message (         -- alarm_log.csv, every row, resends included
  log_id INTEGER PRIMARY KEY, received_at TEXT NOT NULL,
  controller_id TEXT NOT NULL REFERENCES house, boot INTEGER, seq INTEGER,
  msg TEXT CHECK (msg IN ('ALARM','CLEAR')), kind TEXT,
  raised_at TEXT,                    -- NULL where the controller clock was dead (read 2000-01-01)
  raised_at_as_logged TEXT,
  incident_id INTEGER,
  is_resend INTEGER NOT NULL);       -- 1 = same controller, boot and seq came in before
CREATE INDEX ix_msg_incident ON alarm_message (incident_id);
CREATE INDEX ix_msg_seq ON alarm_message (controller_id, boot, seq);

CREATE TABLE dial_attempt (
  call_ref TEXT PRIMARY KEY, incident_id INTEGER NOT NULL, farm_id TEXT NOT NULL REFERENCES farm,
  contact_no INTEGER, pass_no INTEGER, phone TEXT,
  queued_at TEXT, started_at TEXT, outcome TEXT, ack_at TEXT,
  queued_at_local TEXT, started_at_local TEXT, ack_at_local TEXT);
CREATE INDEX ix_dial_incident ON dial_attempt (incident_id);

CREATE TABLE trunk_call (
  cdr_id INTEGER PRIMARY KEY, trunk_group TEXT, call_ref TEXT UNIQUE,   -- NULL = desk call
  from_number TEXT, to_number TEXT, invite_at TEXT, ring_at TEXT, answer_at TEXT, end_at TEXT,
  sip_code INTEGER, bill_sec INTEGER);
CREATE INDEX ix_trunk_time ON trunk_call (invite_at, end_at);

CREATE TABLE loadtest_call (
  test_incident TEXT PRIMARY KEY, dest_ext TEXT, opened_at_local TEXT, dial_at_local TEXT,
  answer_at_local TEXT, ack_at_local TEXT, hangup_at_local TEXT);

-- A customer who is thinking of joining. Keyed by customer, so the next list loads beside this one.
CREATE TABLE prospect_farm (
  customer TEXT, farm_no INTEGER, farm_name TEXT, county TEXT, complex TEXT,
  premises_id TEXT,                  -- upper case, trimmed; matches farm.premises_id
  houses_stated INTEGER, our_farm_id TEXT REFERENCES farm,   -- filled in when we already have it
  PRIMARY KEY (customer, farm_no));
CREATE TABLE prospect_contact (
  customer TEXT, farm_no INTEGER, contact_no INTEGER, name TEXT, phone TEXT,
  PRIMARY KEY (customer, farm_no, contact_no),
  FOREIGN KEY (customer, farm_no) REFERENCES prospect_farm);
CREATE TABLE prospect_house (
  customer TEXT, farm_no INTEGER, house_no INTEGER, size_ft TEXT, model TEXT,
  link TEXT CHECK (link IN ('wired','cell')), power_delay_s INTEGER, other_delay_s INTEGER,
  heartbeat_min INTEGER, PRIMARY KEY (customer, farm_no, house_no),
  FOREIGN KEY (customer, farm_no) REFERENCES prospect_farm);
CREATE TABLE prospect_note (customer TEXT, note TEXT);
CREATE TABLE requirement (           -- the customer's service lines, as numbers
  customer TEXT, line TEXT, requirement TEXT, limit_value REAL, limit_unit TEXT,
  target_value REAL, target_unit TEXT, PRIMARY KEY (customer, line));

-- Answers.
CREATE TABLE sim_result (            -- one row per modelled storm set-up, averages over many runs
  scenario TEXT PRIMARY KEY, measured_on TEXT, farms_total INTEGER, farms_measured INTEGER,
  farms_down INTEGER, lines INTEGER, max_calls INTEGER, runs INTEGER,
  b1_pct REAL, b2_pct REAL, b1_low_pct REAL, b2_low_pct REAL,   -- low = 5 runs in 100 are below this
  b1_runs_pass_pct REAL, b2_runs_pass_pct REAL, calls_refused REAL, peak_lines INTEGER);
CREATE TABLE result (                -- every number in the memo
  n INTEGER PRIMARY KEY, line TEXT, measure TEXT, value REAL, unit TEXT,
  basis TEXT, source TEXT);          -- basis: measured | worked out | modelled | setting | count
