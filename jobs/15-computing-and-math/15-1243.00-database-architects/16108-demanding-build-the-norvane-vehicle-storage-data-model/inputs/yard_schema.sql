-- HPVS yard system (YMS) and billing: tables behind the July extract
-- PostgreSQL 15, database yms_prod, schema yard. Structure only, exported 2026-07-14.
-- Database, application servers and service accounts all run with TimeZone = 'UTC'.
-- Every *_ts column is "timestamp without time zone".

CREATE TABLE yard.event_code (event_cd varchar(4) PRIMARY KEY, event_name text NOT NULL);
INSERT INTO yard.event_code VALUES
 ('FPR','First place of rest after vessel discharge'),
 ('ING','In-gate by road or rail'),
 ('MOV','Move to another bay'),
 ('PDI','Pre-delivery inspection'),
 ('ACC','Accessory fitted'),
 ('WSH','Wash before loading'),
 ('OUT','Out-gate'),
 ('VOID','Cancels the event named in ref_event_id'),
 ('VINC','Corrects the VIN on the event named in ref_event_id; right VIN is in new_vin');

CREATE TABLE yard.yard_event (
  event_id      bigint PRIMARY KEY,
  vin           char(17) NOT NULL,          -- as scanned or keyed
  event_cd      varchar(4) NOT NULL REFERENCES yard.event_code,
  event_ts      timestamp NOT NULL,         -- when it happened
  recorded_ts   timestamp NOT NULL,         -- when the row reached the database
  ref_event_id  bigint REFERENCES yard.yard_event,
  new_vin       char(17),
  voyage_no     varchar(8),
  terminal_cd   varchar(4) NOT NULL,
  location_cd   varchar(8),
  device_id     varchar(8),
  user_id       varchar(16),
  cust_cd       varchar(4),                 -- looked up on voyage_manifest when the row is written
  remarks       text
);
COMMENT ON TABLE yard.yard_event IS
 'Insert only. Mistakes are corrected by a later VOID or VINC row, never by update.
  A VOID row can itself be voided, which restores the event it cancelled.
  Handhelds out of coverage send their scans when they reconnect.
  A repeat FPR scan while the unit is already on the terminal is ignored.';

CREATE TABLE yard.hold_code (hold_cd varchar(2) PRIMARY KEY, hold_name text NOT NULL, default_party varchar(1) NOT NULL);
INSERT INTO yard.hold_code VALUES
 ('QH','OEM quality hold','C'),
 ('CS','Campaign stop-sale','C'),
 ('PD','Pending dealer allocation','C'),
 ('DT','Damage, responsibility to be decided','C'),
 ('DP','Damage, terminal','P'),
 ('DV','Damage, vessel','K'),
 ('KY','Keys missing','P'),
 ('AW','Accessory parts wait','P'),
 ('CU','Customs exam','G');
-- party: C customer, P processor, K ocean carrier, G government

CREATE TABLE yard.hold (
  hold_id          integer PRIMARY KEY,
  vin              char(17) NOT NULL,
  hold_cd          varchar(2) NOT NULL REFERENCES yard.hold_code,
  resp_party       varchar(1) NOT NULL,     -- starts at hold_code.default_party, then as determined
  placed_ts        timestamp NOT NULL,
  released_ts      timestamp,
  created_ts       timestamp NOT NULL,
  created_by       varchar(16) NOT NULL,
  last_updated_ts  timestamp NOT NULL,
  last_updated_by  varchar(16) NOT NULL,
  remarks          text
);
COMMENT ON TABLE yard.hold IS 'One row per hold, updated in place. A unit may have several holds open at once, including two of the same code.';

CREATE TABLE yard.hold_audit (
  audit_id     integer PRIMARY KEY,
  hold_id      integer NOT NULL,            -- no foreign key: deleted holds stay here
  op           char(1) NOT NULL,            -- U update, D delete
  column_name  varchar(32) NOT NULL,        -- '*' for a delete; old_value is then the whole row as JSON
  old_value    text,
  new_value    text,
  changed_ts   timestamp NOT NULL,
  changed_by   varchar(16) NOT NULL
);
CREATE TRIGGER trg_hold_audit AFTER UPDATE OR DELETE ON yard.hold
  FOR EACH ROW EXECUTE FUNCTION yard.f_hold_audit();   -- CHG-4471, enabled 2026-05-18 13:00
  -- logs changes to resp_party, placed_ts, released_ts

CREATE TABLE yard.voyage_manifest (
  voyage_no varchar(8) NOT NULL, vessel_name text NOT NULL, pol_cd char(5) NOT NULL, pod_cd char(5) NOT NULL,
  arrival_dt date NOT NULL,
  vin char(17) PRIMARY KEY,                 -- from the shipper's file, not keyed at the terminal
  cust_cd varchar(4) NOT NULL, model_cd varchar(4) NOT NULL, model_name text NOT NULL, model_yr smallint NOT NULL,
  spec_cd char(2) NOT NULL,                 -- market the vehicle was built for
  order_type varchar(3) NOT NULL,           -- STK dealer stock, MIL military and diplomatic sales
  color text, dest_dealer text, bl_no varchar(12)
);

-- Billing tables (storage_tariff.xlsx has one sheet for each)
CREATE TABLE billing.storage_rate (
  rate_id integer PRIMARY KEY, cust_cd varchar(4) NOT NULL, size_class varchar(2) NOT NULL,
  from_day smallint NOT NULL, to_day smallint,            -- chargeable day numbers; blank to_day = no upper limit
  rate_usd numeric(7,2) NOT NULL, cost_floor_usd numeric(7,2),
  eff_from_dt date NOT NULL, entered_ts timestamp NOT NULL, entered_by varchar(16) NOT NULL, source_ref text NOT NULL
);
CREATE TABLE billing.free_time (
  free_id integer PRIMARY KEY, cust_cd varchar(4) NOT NULL, size_class varchar(2) NOT NULL, free_days smallint NOT NULL,
  eff_from_dt date NOT NULL, entered_ts timestamp NOT NULL, entered_by varchar(16) NOT NULL, source_ref text NOT NULL
);
CREATE TABLE billing.model_class (
  map_id integer PRIMARY KEY, cust_cd varchar(4) NOT NULL, model_cd varchar(4) NOT NULL, model_name text NOT NULL, size_class varchar(2) NOT NULL,
  eff_from_dt date NOT NULL, entered_ts timestamp NOT NULL, entered_by varchar(16) NOT NULL, source_ref text NOT NULL
);
COMMENT ON TABLE billing.storage_rate IS
 'Rows are added, never changed. A set of rows applies from eff_from_dt until a later set for the same customer takes over. Same for free_time and model_class.';

-- Storage invoice lines are written by job BILL_STG01 (account svc_billing) from yard_event, hold and the tables above,
-- one line per unit receipt with a charge in the month. The job runs at the cut-off and keeps no working tables.
