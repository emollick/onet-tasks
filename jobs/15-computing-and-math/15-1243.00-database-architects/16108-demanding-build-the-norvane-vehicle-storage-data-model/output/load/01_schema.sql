-- 01_schema.sql   Norvane vehicle storage database: tables, constraints and guard triggers
-- Engine: SQLite 3.35 or later. Runs on an empty file. Modeling standard: DM-07 rev 5.
--
-- Conventions
--   Timestamps (_ts) are UTC text 'YYYY-MM-DD HH:MM:SS'. Dates (_dt) are terminal local dates unless the column says otherwise.
--   Stored money is whole US cents in an INTEGER (_cent_amt), so no amount or rate is ever held in floating point.
--   History tables are insert-only. A correction is a new row, never a change to an old one.
--   SQLite checks REFERENCES only on connections that run PRAGMA foreign_keys = ON. The trg_*_insert triggers
--   repeat every reference check, so a bad code or VIN is refused on any connection, from any tool.

PRAGMA foreign_keys = ON;

-- One row per source system that supplies extracts.
CREATE TABLE source_system (
  source_system_cd TEXT NOT NULL PRIMARY KEY,
  source_system_name TEXT NOT NULL,
  hold_log_start_ts TEXT NOT NULL CHECK (hold_log_start_ts = strftime('%Y-%m-%d %H:%M:%S', hold_log_start_ts))
);

-- One row per extract loaded.
CREATE TABLE load_batch (
  load_batch_id INTEGER NOT NULL PRIMARY KEY,
  source_system_cd TEXT NOT NULL REFERENCES source_system,
  extract_ts TEXT NOT NULL UNIQUE CHECK (extract_ts = strftime('%Y-%m-%d %H:%M:%S', extract_ts))
);

-- One row per file in an extract.
CREATE TABLE load_file (
  load_batch_id INTEGER NOT NULL REFERENCES load_batch,
  file_name TEXT NOT NULL,
  row_qty INTEGER NOT NULL CHECK (typeof(row_qty) = 'integer' AND row_qty >= 0),
  sha256_text TEXT NOT NULL CHECK (length(sha256_text) = 64),
  PRIMARY KEY (load_batch_id, file_name)
);

-- One row per customer allowed in this database.
CREATE TABLE customer (
  cust_cd TEXT NOT NULL PRIMARY KEY,
  cust_name TEXT NOT NULL,
  report_from_dt TEXT NOT NULL CHECK (report_from_dt = date(report_from_dt))
);

-- One row per world manufacturer identifier (first three VIN characters) that a customer builds under.
CREATE TABLE vin_prefix (
  wmi_cd TEXT NOT NULL PRIMARY KEY CHECK (length(wmi_cd) = 3),
  cust_cd TEXT NOT NULL REFERENCES customer
);

-- One row per port. Key is the UN/LOCODE.
CREATE TABLE port (
  port_cd TEXT NOT NULL PRIMARY KEY CHECK (length(port_cd) = 5),
  port_name TEXT NOT NULL
);

-- One row per time zone used to close a day.
CREATE TABLE time_zone (
  time_zone_cd TEXT NOT NULL PRIMARY KEY,
  time_zone_name TEXT NOT NULL
);

-- One row per change of a time zone's offset from UTC.
CREATE TABLE time_zone_offset (
  time_zone_cd TEXT NOT NULL REFERENCES time_zone,
  offset_start_ts TEXT NOT NULL CHECK (offset_start_ts = strftime('%Y-%m-%d %H:%M:%S', offset_start_ts)),
  utc_offset_minute_qty INTEGER NOT NULL CHECK (typeof(utc_offset_minute_qty) = 'integer' AND utc_offset_minute_qty BETWEEN -840 AND 840),
  PRIMARY KEY (time_zone_cd, offset_start_ts)
);

-- One row per vehicle terminal.
CREATE TABLE terminal (
  terminal_cd TEXT NOT NULL PRIMARY KEY,
  terminal_name TEXT NOT NULL,
  port_cd TEXT NOT NULL REFERENCES port,
  time_zone_cd TEXT NOT NULL REFERENCES time_zone
);

-- One row per calendar date.
CREATE TABLE calendar_day (
  calendar_dt TEXT NOT NULL PRIMARY KEY CHECK (calendar_dt = date(calendar_dt))
);

-- One row per market a vehicle can be built for.
CREATE TABLE market_spec (
  spec_cd TEXT NOT NULL PRIMARY KEY,
  spec_name TEXT NOT NULL,
  vin_check_digit_flag INTEGER NOT NULL CHECK (typeof(vin_check_digit_flag) = 'integer' AND vin_check_digit_flag IN (0, 1))
);

-- One row per order type.
CREATE TABLE order_type (
  order_type_cd TEXT NOT NULL PRIMARY KEY,
  order_type_name TEXT NOT NULL
);

-- One row per size class in Schedule C.
CREATE TABLE size_class (
  size_class_cd TEXT NOT NULL PRIMARY KEY,
  size_class_name TEXT NOT NULL,
  load_batch_id INTEGER REFERENCES load_batch
);

-- One row per vehicle model.
CREATE TABLE model (
  model_cd TEXT NOT NULL PRIMARY KEY,
  cust_cd TEXT NOT NULL REFERENCES customer,
  model_name TEXT NOT NULL,
  load_batch_id INTEGER REFERENCES load_batch
);

-- One row per vessel voyage that discharged units.
CREATE TABLE voyage (
  voyage_no TEXT NOT NULL PRIMARY KEY,
  vessel_name TEXT NOT NULL,
  pol_cd TEXT NOT NULL REFERENCES port,
  pod_cd TEXT NOT NULL REFERENCES port,
  arrival_dt TEXT NOT NULL CHECK (arrival_dt = date(arrival_dt)),
  load_batch_id INTEGER NOT NULL REFERENCES load_batch
);

-- One row per vehicle, keyed by VIN.
CREATE TABLE unit (
  vin TEXT NOT NULL PRIMARY KEY CHECK (length(vin) = 17 AND vin NOT GLOB '*[^0-9A-HJ-NPR-Z]*'),
  cust_cd TEXT NOT NULL REFERENCES customer,
  voyage_no TEXT REFERENCES voyage,
  model_cd TEXT NOT NULL REFERENCES model,
  model_year_no INTEGER NOT NULL CHECK (typeof(model_year_no) = 'integer' AND model_year_no BETWEEN 2000 AND 2100),
  spec_cd TEXT NOT NULL REFERENCES market_spec,
  order_type_cd TEXT NOT NULL REFERENCES order_type,
  color_name TEXT,
  dealer_name TEXT,
  bl_no TEXT,
  load_batch_id INTEGER NOT NULL REFERENCES load_batch
);

-- One row per kind of yard event, with what it does to a unit's presence.
CREATE TABLE event_code (
  event_cd TEXT NOT NULL PRIMARY KEY,
  event_name TEXT NOT NULL,
  gate_effect_qty INTEGER NOT NULL CHECK (typeof(gate_effect_qty) = 'integer' AND gate_effect_qty BETWEEN -1 AND 1),
  cancels_flag INTEGER NOT NULL CHECK (typeof(cancels_flag) = 'integer' AND cancels_flag IN (0, 1)),
  corrects_vin_flag INTEGER NOT NULL CHECK (typeof(corrects_vin_flag) = 'integer' AND corrects_vin_flag IN (0, 1))
);

-- One row per yard event exactly as the yard system wrote it, mistakes included.
CREATE TABLE yard_event (
  event_id INTEGER NOT NULL PRIMARY KEY,
  scanned_vin TEXT NOT NULL CHECK (length(scanned_vin) = 17),
  event_cd TEXT NOT NULL REFERENCES event_code,
  event_ts TEXT NOT NULL CHECK (event_ts = strftime('%Y-%m-%d %H:%M:%S', event_ts)),
  recorded_ts TEXT NOT NULL CHECK (recorded_ts = strftime('%Y-%m-%d %H:%M:%S', recorded_ts)),
  ref_event_id INTEGER REFERENCES yard_event CHECK (ref_event_id < event_id),
  corrected_vin TEXT CHECK (length(corrected_vin) = 17),
  voyage_no TEXT REFERENCES voyage,
  terminal_cd TEXT NOT NULL REFERENCES terminal,
  bay_no TEXT,
  device_no TEXT,
  cust_cd TEXT REFERENCES customer,
  remark_text TEXT,
  load_batch_id INTEGER NOT NULL REFERENCES load_batch,
  CHECK (recorded_ts >= event_ts)
);

-- One row per party that can answer for a hold.
CREATE TABLE party (
  party_cd TEXT NOT NULL PRIMARY KEY,
  party_name TEXT NOT NULL
);

-- One row per reason a unit can be held.
CREATE TABLE hold_code (
  hold_cd TEXT NOT NULL PRIMARY KEY,
  hold_name TEXT NOT NULL,
  default_party_cd TEXT NOT NULL REFERENCES party
);

-- One row per hold ever placed, including holds later deleted at source.
CREATE TABLE hold (
  hold_id INTEGER NOT NULL PRIMARY KEY,
  vin TEXT NOT NULL REFERENCES unit,
  hold_cd TEXT NOT NULL REFERENCES hold_code,
  created_ts TEXT NOT NULL CHECK (created_ts = strftime('%Y-%m-%d %H:%M:%S', created_ts)),
  remark_text TEXT,
  load_batch_id INTEGER NOT NULL REFERENCES load_batch
);

-- One row per state a hold has been in, from the moment that state was recorded.
CREATE TABLE hold_version (
  hold_id INTEGER NOT NULL REFERENCES hold,
  recorded_ts TEXT NOT NULL CHECK (recorded_ts = strftime('%Y-%m-%d %H:%M:%S', recorded_ts)),
  party_cd TEXT NOT NULL REFERENCES party,
  placed_ts TEXT NOT NULL CHECK (placed_ts = strftime('%Y-%m-%d %H:%M:%S', placed_ts)),
  released_ts TEXT CHECK (released_ts = strftime('%Y-%m-%d %H:%M:%S', released_ts)),
  deleted_flag INTEGER NOT NULL CHECK (typeof(deleted_flag) = 'integer' AND deleted_flag IN (0, 1)),
  inferred_flag INTEGER NOT NULL CHECK (typeof(inferred_flag) = 'integer' AND inferred_flag IN (0, 1)),
  audit_id INTEGER UNIQUE,
  load_batch_id INTEGER NOT NULL REFERENCES load_batch,
  PRIMARY KEY (hold_id, recorded_ts),
  CHECK (released_ts IS NULL OR released_ts >= placed_ts)
);

-- One row per rate tier of a Schedule C rate set.
CREATE TABLE storage_rate (
  rate_id INTEGER NOT NULL PRIMARY KEY,
  cust_cd TEXT NOT NULL REFERENCES customer,
  size_class_cd TEXT NOT NULL REFERENCES size_class,
  from_day_no INTEGER NOT NULL CHECK (typeof(from_day_no) = 'integer' AND from_day_no >= 1),
  to_day_no INTEGER CHECK (to_day_no >= from_day_no),
  rate_cent_amt INTEGER NOT NULL CHECK (typeof(rate_cent_amt) = 'integer' AND rate_cent_amt >= 0),
  effective_from_dt TEXT NOT NULL CHECK (effective_from_dt = date(effective_from_dt)),
  entered_ts TEXT NOT NULL CHECK (entered_ts = strftime('%Y-%m-%d %H:%M:%S', entered_ts)),
  source_ref_text TEXT NOT NULL,
  load_batch_id INTEGER NOT NULL REFERENCES load_batch,
  UNIQUE (cust_cd, size_class_cd, effective_from_dt, entered_ts, from_day_no)
);

-- One row per free-time allowance for a size class.
CREATE TABLE free_time (
  free_id INTEGER NOT NULL PRIMARY KEY,
  cust_cd TEXT NOT NULL REFERENCES customer,
  size_class_cd TEXT NOT NULL REFERENCES size_class,
  free_day_qty INTEGER NOT NULL CHECK (typeof(free_day_qty) = 'integer' AND free_day_qty >= 0),
  effective_from_dt TEXT NOT NULL CHECK (effective_from_dt = date(effective_from_dt)),
  entered_ts TEXT NOT NULL CHECK (entered_ts = strftime('%Y-%m-%d %H:%M:%S', entered_ts)),
  source_ref_text TEXT NOT NULL,
  load_batch_id INTEGER NOT NULL REFERENCES load_batch,
  UNIQUE (cust_cd, size_class_cd, effective_from_dt, entered_ts)
);

-- One row per assignment of a model to a size class.
CREATE TABLE model_class (
  map_id INTEGER NOT NULL PRIMARY KEY,
  cust_cd TEXT NOT NULL REFERENCES customer,
  model_cd TEXT NOT NULL REFERENCES model,
  size_class_cd TEXT NOT NULL REFERENCES size_class,
  effective_from_dt TEXT NOT NULL CHECK (effective_from_dt = date(effective_from_dt)),
  entered_ts TEXT NOT NULL CHECK (entered_ts = strftime('%Y-%m-%d %H:%M:%S', entered_ts)),
  source_ref_text TEXT NOT NULL,
  load_batch_id INTEGER NOT NULL REFERENCES load_batch,
  UNIQUE (cust_cd, model_cd, effective_from_dt, entered_ts)
);

-- One row per ruling on whether a party's holds make a storage day an Excluded Day.
CREATE TABLE excluded_party (
  excluded_party_id INTEGER NOT NULL PRIMARY KEY,
  cust_cd TEXT NOT NULL REFERENCES customer,
  party_cd TEXT NOT NULL REFERENCES party,
  excluded_flag INTEGER NOT NULL CHECK (typeof(excluded_flag) = 'integer' AND excluded_flag IN (0, 1)),
  effective_from_dt TEXT NOT NULL CHECK (effective_from_dt = date(effective_from_dt)),
  entered_ts TEXT NOT NULL CHECK (entered_ts = strftime('%Y-%m-%d %H:%M:%S', entered_ts)),
  source_ref_text TEXT NOT NULL,
  UNIQUE (cust_cd, party_cd, effective_from_dt, entered_ts)
);

-- One row per setting of the hours within which a returning unit continues its receipt.
CREATE TABLE reentry_window (
  reentry_window_id INTEGER NOT NULL PRIMARY KEY,
  cust_cd TEXT NOT NULL REFERENCES customer,
  reentry_hour_qty INTEGER NOT NULL CHECK (typeof(reentry_hour_qty) = 'integer' AND reentry_hour_qty >= 0),
  effective_from_dt TEXT NOT NULL CHECK (effective_from_dt = date(effective_from_dt)),
  entered_ts TEXT NOT NULL CHECK (entered_ts = strftime('%Y-%m-%d %H:%M:%S', entered_ts)),
  source_ref_text TEXT NOT NULL,
  UNIQUE (cust_cd, effective_from_dt, entered_ts)
);

-- One row per kind of charge invoiced.
CREATE TABLE charge_type (
  charge_type_cd TEXT NOT NULL PRIMARY KEY,
  charge_type_name TEXT NOT NULL
);

-- One row per line of an issued invoice, exactly as issued.
CREATE TABLE invoice_line (
  invoice_no TEXT NOT NULL REFERENCES invoice DEFERRABLE INITIALLY DEFERRED,
  line_no INTEGER NOT NULL CHECK (typeof(line_no) = 'integer' AND line_no >= 1),
  vin TEXT NOT NULL REFERENCES unit,
  model_cd TEXT NOT NULL REFERENCES model,
  size_class_cd TEXT NOT NULL REFERENCES size_class,
  receipt_dt TEXT NOT NULL CHECK (receipt_dt = date(receipt_dt)),
  chargeable_day_qty INTEGER NOT NULL CHECK (typeof(chargeable_day_qty) = 'integer' AND chargeable_day_qty >= 0),
  line_cent_amt INTEGER NOT NULL CHECK (typeof(line_cent_amt) = 'integer' AND line_cent_amt >= 0),
  load_batch_id INTEGER NOT NULL REFERENCES load_batch,
  PRIMARY KEY (invoice_no, line_no),
  UNIQUE (invoice_no, vin, receipt_dt)
);

-- One row per rate tier with days on an invoice line, exactly as issued.
CREATE TABLE invoice_line_tier (
  invoice_no TEXT NOT NULL,
  line_no INTEGER NOT NULL,
  tier_no INTEGER NOT NULL CHECK (typeof(tier_no) = 'integer' AND tier_no >= 1),
  day_qty INTEGER NOT NULL CHECK (typeof(day_qty) = 'integer' AND day_qty >= 1),
  load_batch_id INTEGER NOT NULL REFERENCES load_batch,
  PRIMARY KEY (invoice_no, line_no, tier_no),
  FOREIGN KEY (invoice_no, line_no) REFERENCES invoice_line
);

-- One row per issued invoice, exactly as issued. Inserted after its lines, which closes it.
CREATE TABLE invoice (
  invoice_no TEXT NOT NULL PRIMARY KEY,
  cust_cd TEXT NOT NULL REFERENCES customer,
  charge_type_cd TEXT NOT NULL REFERENCES charge_type,
  billing_month_dt TEXT NOT NULL CHECK (billing_month_dt = date(billing_month_dt, 'start of month')),
  cut_off_ts TEXT NOT NULL CHECK (cut_off_ts = strftime('%Y-%m-%d %H:%M:%S', cut_off_ts)),
  issued_dt TEXT NOT NULL CHECK (issued_dt = date(issued_dt)),
  line_qty INTEGER NOT NULL CHECK (typeof(line_qty) = 'integer' AND line_qty >= 0),
  total_cent_amt INTEGER NOT NULL CHECK (typeof(total_cent_amt) = 'integer' AND total_cent_amt >= 0),
  run_time_zone_cd TEXT NOT NULL REFERENCES time_zone,
  note_text TEXT,
  load_batch_id INTEGER NOT NULL REFERENCES load_batch
);

-- One row per credit or debit memo issued against an invoice.
CREATE TABLE memo (
  memo_no TEXT NOT NULL PRIMARY KEY,
  invoice_no TEXT NOT NULL REFERENCES invoice,
  issued_dt TEXT NOT NULL CHECK (issued_dt = date(issued_dt)),
  memo_cent_amt INTEGER NOT NULL CHECK (typeof(memo_cent_amt) = 'integer'),
  note_text TEXT
);

-- One row per past moment a user wants to look back to.
CREATE TABLE as_of_point (
  as_of_cd TEXT NOT NULL PRIMARY KEY CHECK (as_of_cd <> 'CURRENT' AND as_of_cd NOT LIKE '%/%'),
  as_of_name TEXT NOT NULL,
  record_ts TEXT NOT NULL CHECK (record_ts = strftime('%Y-%m-%d %H:%M:%S', record_ts))
);

-- One row per reason a charge can differ from its invoice line.
CREATE TABLE difference_cause (
  cause_cd TEXT NOT NULL PRIMARY KEY,
  step_no INTEGER NOT NULL UNIQUE CHECK (typeof(step_no) = 'integer' AND step_no BETWEEN 1 AND 5),
  cause_name TEXT NOT NULL,
  cause_text TEXT NOT NULL
);

-- One row per table and view in this database.
CREATE TABLE md_object (
  object_name TEXT NOT NULL PRIMARY KEY,
  object_type_text TEXT NOT NULL,
  purpose_text TEXT NOT NULL,
  grain_text TEXT NOT NULL,
  source_text TEXT NOT NULL
);

-- One row per column of every table and view in this database.
CREATE TABLE md_column (
  object_name TEXT NOT NULL REFERENCES md_object,
  column_name TEXT NOT NULL,
  definition_text TEXT NOT NULL,
  unit_text TEXT NOT NULL,
  rule_text TEXT NOT NULL,
  additivity_text TEXT NOT NULL,
  PRIMARY KEY (object_name, column_name)
);

-- Indexes for the lookups the views make
CREATE INDEX ix_yard_event_ref ON yard_event (ref_event_id) WHERE ref_event_id IS NOT NULL;
CREATE INDEX ix_yard_event_vin ON yard_event (scanned_vin, event_ts);
CREATE INDEX ix_yard_event_code ON yard_event (event_cd, recorded_ts);
CREATE INDEX ix_hold_vin ON hold (vin);
CREATE INDEX ix_invoice_line_vin ON invoice_line (vin);

-- Guard triggers. trg_<table>_insert checks references and business rules on every connection.
-- Insert-only tables also refuse UPDATE, DELETE and INSERT OR REPLACE.

CREATE TRIGGER trg_source_system_no_delete BEFORE DELETE ON source_system BEGIN
  SELECT RAISE(ABORT, 'source_system: this row is in use')
   WHERE EXISTS (SELECT 1 FROM load_batch WHERE source_system_cd = OLD.source_system_cd);
END;

CREATE TRIGGER trg_source_system_no_rekey BEFORE UPDATE OF source_system_cd ON source_system WHEN NEW.source_system_cd <> OLD.source_system_cd BEGIN
  SELECT RAISE(ABORT, 'source_system.source_system_cd cannot be changed');
END;

CREATE TRIGGER trg_load_batch_insert BEFORE INSERT ON load_batch BEGIN
  SELECT RAISE(ABORT, 'load_batch: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
  SELECT RAISE(ABORT, 'load_batch.source_system_cd: value not found in source_system; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM source_system WHERE source_system_cd = NEW.source_system_cd);
END;

CREATE TRIGGER trg_load_batch_no_update BEFORE UPDATE ON load_batch BEGIN
  SELECT RAISE(ABORT, 'load_batch is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_load_batch_no_delete BEFORE DELETE ON load_batch BEGIN
  SELECT RAISE(ABORT, 'load_batch is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_load_file_insert BEFORE INSERT ON load_file BEGIN
  SELECT RAISE(ABORT, 'load_file: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM load_file WHERE load_batch_id = NEW.load_batch_id AND file_name = NEW.file_name);
  SELECT RAISE(ABORT, 'load_file.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
END;

CREATE TRIGGER trg_load_file_no_update BEFORE UPDATE ON load_file BEGIN
  SELECT RAISE(ABORT, 'load_file is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_load_file_no_delete BEFORE DELETE ON load_file BEGIN
  SELECT RAISE(ABORT, 'load_file is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_customer_no_delete BEFORE DELETE ON customer BEGIN
  SELECT RAISE(ABORT, 'customer: this row is in use')
   WHERE EXISTS (SELECT 1 FROM vin_prefix WHERE cust_cd = OLD.cust_cd)
      OR EXISTS (SELECT 1 FROM model WHERE cust_cd = OLD.cust_cd)
      OR EXISTS (SELECT 1 FROM unit WHERE cust_cd = OLD.cust_cd)
      OR EXISTS (SELECT 1 FROM yard_event WHERE cust_cd = OLD.cust_cd)
      OR EXISTS (SELECT 1 FROM storage_rate WHERE cust_cd = OLD.cust_cd)
      OR EXISTS (SELECT 1 FROM free_time WHERE cust_cd = OLD.cust_cd)
      OR EXISTS (SELECT 1 FROM model_class WHERE cust_cd = OLD.cust_cd)
      OR EXISTS (SELECT 1 FROM excluded_party WHERE cust_cd = OLD.cust_cd)
      OR EXISTS (SELECT 1 FROM reentry_window WHERE cust_cd = OLD.cust_cd)
      OR EXISTS (SELECT 1 FROM invoice WHERE cust_cd = OLD.cust_cd);
END;

CREATE TRIGGER trg_customer_no_rekey BEFORE UPDATE OF cust_cd ON customer WHEN NEW.cust_cd <> OLD.cust_cd BEGIN
  SELECT RAISE(ABORT, 'customer.cust_cd cannot be changed');
END;

CREATE TRIGGER trg_vin_prefix_insert BEFORE INSERT ON vin_prefix BEGIN
  SELECT RAISE(ABORT, 'vin_prefix.cust_cd: value not found in customer; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
END;

CREATE TRIGGER trg_port_no_delete BEFORE DELETE ON port BEGIN
  SELECT RAISE(ABORT, 'port: this row is in use')
   WHERE EXISTS (SELECT 1 FROM terminal WHERE port_cd = OLD.port_cd)
      OR EXISTS (SELECT 1 FROM voyage WHERE pol_cd = OLD.port_cd)
      OR EXISTS (SELECT 1 FROM voyage WHERE pod_cd = OLD.port_cd);
END;

CREATE TRIGGER trg_port_no_rekey BEFORE UPDATE OF port_cd ON port WHEN NEW.port_cd <> OLD.port_cd BEGIN
  SELECT RAISE(ABORT, 'port.port_cd cannot be changed');
END;

CREATE TRIGGER trg_time_zone_no_delete BEFORE DELETE ON time_zone BEGIN
  SELECT RAISE(ABORT, 'time_zone: this row is in use')
   WHERE EXISTS (SELECT 1 FROM time_zone_offset WHERE time_zone_cd = OLD.time_zone_cd)
      OR EXISTS (SELECT 1 FROM terminal WHERE time_zone_cd = OLD.time_zone_cd)
      OR EXISTS (SELECT 1 FROM invoice WHERE run_time_zone_cd = OLD.time_zone_cd);
END;

CREATE TRIGGER trg_time_zone_no_rekey BEFORE UPDATE OF time_zone_cd ON time_zone WHEN NEW.time_zone_cd <> OLD.time_zone_cd BEGIN
  SELECT RAISE(ABORT, 'time_zone.time_zone_cd cannot be changed');
END;

CREATE TRIGGER trg_time_zone_offset_insert BEFORE INSERT ON time_zone_offset BEGIN
  SELECT RAISE(ABORT, 'time_zone_offset.time_zone_cd: value not found in time_zone; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM time_zone WHERE time_zone_cd = NEW.time_zone_cd);
END;

CREATE TRIGGER trg_terminal_insert BEFORE INSERT ON terminal BEGIN
  SELECT RAISE(ABORT, 'terminal.port_cd: value not found in port; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM port WHERE port_cd = NEW.port_cd);
  SELECT RAISE(ABORT, 'terminal.time_zone_cd: value not found in time_zone; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM time_zone WHERE time_zone_cd = NEW.time_zone_cd);
END;

CREATE TRIGGER trg_terminal_no_delete BEFORE DELETE ON terminal BEGIN
  SELECT RAISE(ABORT, 'terminal: this row is in use')
   WHERE EXISTS (SELECT 1 FROM yard_event WHERE terminal_cd = OLD.terminal_cd);
END;

CREATE TRIGGER trg_terminal_no_rekey BEFORE UPDATE OF terminal_cd ON terminal WHEN NEW.terminal_cd <> OLD.terminal_cd BEGIN
  SELECT RAISE(ABORT, 'terminal.terminal_cd cannot be changed');
END;

CREATE TRIGGER trg_calendar_day_insert BEFORE INSERT ON calendar_day BEGIN
  SELECT RAISE(ABORT, 'calendar_day: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM calendar_day WHERE calendar_dt = NEW.calendar_dt);
  SELECT RAISE(ABORT, 'calendar_day: dates must be added in order with no gap')
   WHERE EXISTS (SELECT 1 FROM calendar_day) AND NEW.calendar_dt <> date((SELECT MAX(calendar_dt) FROM calendar_day), '+1 day');
END;

CREATE TRIGGER trg_calendar_day_no_update BEFORE UPDATE ON calendar_day BEGIN
  SELECT RAISE(ABORT, 'calendar_day is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_calendar_day_no_delete BEFORE DELETE ON calendar_day BEGIN
  SELECT RAISE(ABORT, 'calendar_day is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_market_spec_no_delete BEFORE DELETE ON market_spec BEGIN
  SELECT RAISE(ABORT, 'market_spec: this row is in use')
   WHERE EXISTS (SELECT 1 FROM unit WHERE spec_cd = OLD.spec_cd);
END;

CREATE TRIGGER trg_market_spec_no_rekey BEFORE UPDATE OF spec_cd ON market_spec WHEN NEW.spec_cd <> OLD.spec_cd BEGIN
  SELECT RAISE(ABORT, 'market_spec.spec_cd cannot be changed');
END;

CREATE TRIGGER trg_order_type_no_delete BEFORE DELETE ON order_type BEGIN
  SELECT RAISE(ABORT, 'order_type: this row is in use')
   WHERE EXISTS (SELECT 1 FROM unit WHERE order_type_cd = OLD.order_type_cd);
END;

CREATE TRIGGER trg_order_type_no_rekey BEFORE UPDATE OF order_type_cd ON order_type WHEN NEW.order_type_cd <> OLD.order_type_cd BEGIN
  SELECT RAISE(ABORT, 'order_type.order_type_cd cannot be changed');
END;

CREATE TRIGGER trg_size_class_insert BEFORE INSERT ON size_class BEGIN
  SELECT RAISE(ABORT, 'size_class.load_batch_id: value not found in load_batch; add it there first')
   WHERE NEW.load_batch_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
END;

CREATE TRIGGER trg_size_class_no_delete BEFORE DELETE ON size_class BEGIN
  SELECT RAISE(ABORT, 'size_class: this row is in use')
   WHERE EXISTS (SELECT 1 FROM storage_rate WHERE size_class_cd = OLD.size_class_cd)
      OR EXISTS (SELECT 1 FROM free_time WHERE size_class_cd = OLD.size_class_cd)
      OR EXISTS (SELECT 1 FROM model_class WHERE size_class_cd = OLD.size_class_cd)
      OR EXISTS (SELECT 1 FROM invoice_line WHERE size_class_cd = OLD.size_class_cd);
END;

CREATE TRIGGER trg_size_class_no_rekey BEFORE UPDATE OF size_class_cd ON size_class WHEN NEW.size_class_cd <> OLD.size_class_cd BEGIN
  SELECT RAISE(ABORT, 'size_class.size_class_cd cannot be changed');
END;

CREATE TRIGGER trg_model_insert BEFORE INSERT ON model BEGIN
  SELECT RAISE(ABORT, 'model.cust_cd: value not found in customer; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
  SELECT RAISE(ABORT, 'model.load_batch_id: value not found in load_batch; add it there first')
   WHERE NEW.load_batch_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
END;

CREATE TRIGGER trg_model_no_delete BEFORE DELETE ON model BEGIN
  SELECT RAISE(ABORT, 'model: this row is in use')
   WHERE EXISTS (SELECT 1 FROM unit WHERE model_cd = OLD.model_cd)
      OR EXISTS (SELECT 1 FROM model_class WHERE model_cd = OLD.model_cd)
      OR EXISTS (SELECT 1 FROM invoice_line WHERE model_cd = OLD.model_cd);
END;

CREATE TRIGGER trg_model_no_rekey BEFORE UPDATE OF model_cd ON model WHEN NEW.model_cd <> OLD.model_cd BEGIN
  SELECT RAISE(ABORT, 'model.model_cd cannot be changed');
END;

CREATE TRIGGER trg_voyage_insert BEFORE INSERT ON voyage BEGIN
  SELECT RAISE(ABORT, 'voyage: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM voyage WHERE voyage_no = NEW.voyage_no);
  SELECT RAISE(ABORT, 'voyage.pol_cd: value not found in port; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM port WHERE port_cd = NEW.pol_cd);
  SELECT RAISE(ABORT, 'voyage.pod_cd: value not found in port; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM port WHERE port_cd = NEW.pod_cd);
  SELECT RAISE(ABORT, 'voyage.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
END;

CREATE TRIGGER trg_voyage_no_update BEFORE UPDATE ON voyage BEGIN
  SELECT RAISE(ABORT, 'voyage is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_voyage_no_delete BEFORE DELETE ON voyage BEGIN
  SELECT RAISE(ABORT, 'voyage is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_unit_insert BEFORE INSERT ON unit BEGIN
  SELECT RAISE(ABORT, 'unit: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM unit WHERE vin = NEW.vin);
  SELECT RAISE(ABORT, 'unit.cust_cd: value not found in customer; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
  SELECT RAISE(ABORT, 'unit.voyage_no: value not found in voyage; add it there first')
   WHERE NEW.voyage_no IS NOT NULL AND NOT EXISTS (SELECT 1 FROM voyage WHERE voyage_no = NEW.voyage_no);
  SELECT RAISE(ABORT, 'unit.model_cd: value not found in model; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM model WHERE model_cd = NEW.model_cd);
  SELECT RAISE(ABORT, 'unit.spec_cd: value not found in market_spec; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM market_spec WHERE spec_cd = NEW.spec_cd);
  SELECT RAISE(ABORT, 'unit.order_type_cd: value not found in order_type; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM order_type WHERE order_type_cd = NEW.order_type_cd);
  SELECT RAISE(ABORT, 'unit.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
  SELECT RAISE(ABORT, 'VIN check digit is wrong for a market that uses one')
   WHERE (SELECT vin_check_digit_flag FROM market_spec WHERE spec_cd = NEW.spec_cd) = 1
     AND substr('0123456789X', (
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 1, 1)) - 1) % 10 * 8 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 2, 1)) - 1) % 10 * 7 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 3, 1)) - 1) % 10 * 6 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 4, 1)) - 1) % 10 * 5 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 5, 1)) - 1) % 10 * 4 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 6, 1)) - 1) % 10 * 3 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 7, 1)) - 1) % 10 * 2 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 8, 1)) - 1) % 10 * 10 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 10, 1)) - 1) % 10 * 9 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 11, 1)) - 1) % 10 * 8 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 12, 1)) - 1) % 10 * 7 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 13, 1)) - 1) % 10 * 6 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 14, 1)) - 1) % 10 * 5 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 15, 1)) - 1) % 10 * 4 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 16, 1)) - 1) % 10 * 3 +
            (instr('0123456789.ABCDEFGH..JKLMN.P.R..STUVWXYZ', substr(NEW.vin, 17, 1)) - 1) % 10 * 2
         ) % 11 + 1, 1) <> substr(NEW.vin, 9, 1);
  SELECT RAISE(ABORT, 'VIN prefix does not belong to this customer')
   WHERE NOT EXISTS (SELECT 1 FROM vin_prefix WHERE wmi_cd = substr(NEW.vin, 1, 3) AND cust_cd = NEW.cust_cd);
END;

CREATE TRIGGER trg_unit_no_update BEFORE UPDATE ON unit BEGIN
  SELECT RAISE(ABORT, 'unit is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_unit_no_delete BEFORE DELETE ON unit BEGIN
  SELECT RAISE(ABORT, 'unit is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_event_code_no_delete BEFORE DELETE ON event_code BEGIN
  SELECT RAISE(ABORT, 'event_code: this row is in use')
   WHERE EXISTS (SELECT 1 FROM yard_event WHERE event_cd = OLD.event_cd);
END;

CREATE TRIGGER trg_event_code_no_rekey BEFORE UPDATE OF event_cd ON event_code WHEN NEW.event_cd <> OLD.event_cd BEGIN
  SELECT RAISE(ABORT, 'event_code.event_cd cannot be changed');
END;

CREATE TRIGGER trg_yard_event_insert BEFORE INSERT ON yard_event BEGIN
  SELECT RAISE(ABORT, 'yard_event: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM yard_event WHERE event_id = NEW.event_id);
  SELECT RAISE(ABORT, 'yard_event.event_cd: value not found in event_code; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM event_code WHERE event_cd = NEW.event_cd);
  SELECT RAISE(ABORT, 'yard_event.ref_event_id: value not found in yard_event; add it there first')
   WHERE NEW.ref_event_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM yard_event WHERE event_id = NEW.ref_event_id);
  SELECT RAISE(ABORT, 'yard_event.voyage_no: value not found in voyage; add it there first')
   WHERE NEW.voyage_no IS NOT NULL AND NOT EXISTS (SELECT 1 FROM voyage WHERE voyage_no = NEW.voyage_no);
  SELECT RAISE(ABORT, 'yard_event.terminal_cd: value not found in terminal; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM terminal WHERE terminal_cd = NEW.terminal_cd);
  SELECT RAISE(ABORT, 'yard_event.cust_cd: value not found in customer; add it there first')
   WHERE NEW.cust_cd IS NOT NULL AND NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
  SELECT RAISE(ABORT, 'yard_event.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
  SELECT RAISE(ABORT, 'yard_event: scanned VIN prefix belongs to no customer in this database')
   WHERE NOT EXISTS (SELECT 1 FROM vin_prefix WHERE wmi_cd = substr(NEW.scanned_vin, 1, 3));
  SELECT RAISE(ABORT, 'yard_event: ref_event_id is required for a correcting event and not allowed on any other')
   WHERE (NEW.ref_event_id IS NOT NULL) <> (SELECT cancels_flag + corrects_vin_flag > 0 FROM event_code WHERE event_cd = NEW.event_cd);
  SELECT RAISE(ABORT, 'yard_event: corrected_vin is required for a VIN correction and not allowed on any other')
   WHERE (NEW.corrected_vin IS NOT NULL) <> (SELECT corrects_vin_flag FROM event_code WHERE event_cd = NEW.event_cd);
  SELECT RAISE(ABORT, 'yard_event: corrected_vin is not a known unit')
   WHERE NEW.corrected_vin IS NOT NULL AND NOT EXISTS (SELECT 1 FROM unit WHERE vin = NEW.corrected_vin);
END;

CREATE TRIGGER trg_yard_event_no_update BEFORE UPDATE ON yard_event BEGIN
  SELECT RAISE(ABORT, 'yard_event is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_yard_event_no_delete BEFORE DELETE ON yard_event BEGIN
  SELECT RAISE(ABORT, 'yard_event is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_party_no_delete BEFORE DELETE ON party BEGIN
  SELECT RAISE(ABORT, 'party: this row is in use')
   WHERE EXISTS (SELECT 1 FROM hold_code WHERE default_party_cd = OLD.party_cd)
      OR EXISTS (SELECT 1 FROM hold_version WHERE party_cd = OLD.party_cd)
      OR EXISTS (SELECT 1 FROM excluded_party WHERE party_cd = OLD.party_cd);
END;

CREATE TRIGGER trg_party_no_rekey BEFORE UPDATE OF party_cd ON party WHEN NEW.party_cd <> OLD.party_cd BEGIN
  SELECT RAISE(ABORT, 'party.party_cd cannot be changed');
END;

CREATE TRIGGER trg_hold_code_insert BEFORE INSERT ON hold_code BEGIN
  SELECT RAISE(ABORT, 'hold_code.default_party_cd: value not found in party; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM party WHERE party_cd = NEW.default_party_cd);
END;

CREATE TRIGGER trg_hold_code_no_delete BEFORE DELETE ON hold_code BEGIN
  SELECT RAISE(ABORT, 'hold_code: this row is in use')
   WHERE EXISTS (SELECT 1 FROM hold WHERE hold_cd = OLD.hold_cd);
END;

CREATE TRIGGER trg_hold_code_no_rekey BEFORE UPDATE OF hold_cd ON hold_code WHEN NEW.hold_cd <> OLD.hold_cd BEGIN
  SELECT RAISE(ABORT, 'hold_code.hold_cd cannot be changed');
END;

CREATE TRIGGER trg_hold_insert BEFORE INSERT ON hold BEGIN
  SELECT RAISE(ABORT, 'hold: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM hold WHERE hold_id = NEW.hold_id);
  SELECT RAISE(ABORT, 'hold.vin: value not found in unit; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM unit WHERE vin = NEW.vin);
  SELECT RAISE(ABORT, 'hold.hold_cd: value not found in hold_code; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM hold_code WHERE hold_cd = NEW.hold_cd);
  SELECT RAISE(ABORT, 'hold.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
END;

CREATE TRIGGER trg_hold_no_update BEFORE UPDATE ON hold BEGIN
  SELECT RAISE(ABORT, 'hold is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_hold_no_delete BEFORE DELETE ON hold BEGIN
  SELECT RAISE(ABORT, 'hold is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_hold_version_insert BEFORE INSERT ON hold_version BEGIN
  SELECT RAISE(ABORT, 'hold_version: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM hold_version WHERE hold_id = NEW.hold_id AND recorded_ts = NEW.recorded_ts);
  SELECT RAISE(ABORT, 'hold_version.hold_id: value not found in hold; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM hold WHERE hold_id = NEW.hold_id);
  SELECT RAISE(ABORT, 'hold_version.party_cd: value not found in party; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM party WHERE party_cd = NEW.party_cd);
  SELECT RAISE(ABORT, 'hold_version.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
  SELECT RAISE(ABORT, 'hold_version: an earlier state cannot be added behind a later one')
   WHERE EXISTS (SELECT 1 FROM hold_version WHERE hold_id = NEW.hold_id AND recorded_ts > NEW.recorded_ts);
  SELECT RAISE(ABORT, 'hold_version: state is dated before the hold was created')
   WHERE NEW.recorded_ts < (SELECT created_ts FROM hold WHERE hold_id = NEW.hold_id);
  SELECT RAISE(ABORT, 'hold_version: nothing can follow a deletion')
   WHERE EXISTS (SELECT 1 FROM hold_version WHERE hold_id = NEW.hold_id AND deleted_flag = 1);
END;

CREATE TRIGGER trg_hold_version_no_update BEFORE UPDATE ON hold_version BEGIN
  SELECT RAISE(ABORT, 'hold_version is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_hold_version_no_delete BEFORE DELETE ON hold_version BEGIN
  SELECT RAISE(ABORT, 'hold_version is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_storage_rate_insert BEFORE INSERT ON storage_rate BEGIN
  SELECT RAISE(ABORT, 'storage_rate: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM storage_rate WHERE rate_id = NEW.rate_id);
  SELECT RAISE(ABORT, 'storage_rate.cust_cd: value not found in customer; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
  SELECT RAISE(ABORT, 'storage_rate.size_class_cd: value not found in size_class; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM size_class WHERE size_class_cd = NEW.size_class_cd);
  SELECT RAISE(ABORT, 'storage_rate.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
  SELECT RAISE(ABORT, 'storage_rate: tiers of a set must start at day 1 and follow on without gap or overlap (insert in day order)')
   WHERE NEW.from_day_no <> COALESCE((SELECT MAX(COALESCE(r.to_day_no, 1000000)) FROM storage_rate r
         WHERE r.cust_cd = NEW.cust_cd AND r.size_class_cd = NEW.size_class_cd
           AND r.effective_from_dt = NEW.effective_from_dt AND r.entered_ts = NEW.entered_ts), 0) + 1;
END;

CREATE TRIGGER trg_storage_rate_no_update BEFORE UPDATE ON storage_rate BEGIN
  SELECT RAISE(ABORT, 'storage_rate is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_storage_rate_no_delete BEFORE DELETE ON storage_rate BEGIN
  SELECT RAISE(ABORT, 'storage_rate is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_free_time_insert BEFORE INSERT ON free_time BEGIN
  SELECT RAISE(ABORT, 'free_time: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM free_time WHERE free_id = NEW.free_id);
  SELECT RAISE(ABORT, 'free_time.cust_cd: value not found in customer; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
  SELECT RAISE(ABORT, 'free_time.size_class_cd: value not found in size_class; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM size_class WHERE size_class_cd = NEW.size_class_cd);
  SELECT RAISE(ABORT, 'free_time.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
END;

CREATE TRIGGER trg_free_time_no_update BEFORE UPDATE ON free_time BEGIN
  SELECT RAISE(ABORT, 'free_time is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_free_time_no_delete BEFORE DELETE ON free_time BEGIN
  SELECT RAISE(ABORT, 'free_time is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_model_class_insert BEFORE INSERT ON model_class BEGIN
  SELECT RAISE(ABORT, 'model_class: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM model_class WHERE map_id = NEW.map_id);
  SELECT RAISE(ABORT, 'model_class.cust_cd: value not found in customer; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
  SELECT RAISE(ABORT, 'model_class.model_cd: value not found in model; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM model WHERE model_cd = NEW.model_cd);
  SELECT RAISE(ABORT, 'model_class.size_class_cd: value not found in size_class; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM size_class WHERE size_class_cd = NEW.size_class_cd);
  SELECT RAISE(ABORT, 'model_class.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
END;

CREATE TRIGGER trg_model_class_no_update BEFORE UPDATE ON model_class BEGIN
  SELECT RAISE(ABORT, 'model_class is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_model_class_no_delete BEFORE DELETE ON model_class BEGIN
  SELECT RAISE(ABORT, 'model_class is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_excluded_party_insert BEFORE INSERT ON excluded_party BEGIN
  SELECT RAISE(ABORT, 'excluded_party: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM excluded_party WHERE excluded_party_id = NEW.excluded_party_id);
  SELECT RAISE(ABORT, 'excluded_party.cust_cd: value not found in customer; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
  SELECT RAISE(ABORT, 'excluded_party.party_cd: value not found in party; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM party WHERE party_cd = NEW.party_cd);
END;

CREATE TRIGGER trg_excluded_party_no_update BEFORE UPDATE ON excluded_party BEGIN
  SELECT RAISE(ABORT, 'excluded_party is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_excluded_party_no_delete BEFORE DELETE ON excluded_party BEGIN
  SELECT RAISE(ABORT, 'excluded_party is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_reentry_window_insert BEFORE INSERT ON reentry_window BEGIN
  SELECT RAISE(ABORT, 'reentry_window: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM reentry_window WHERE reentry_window_id = NEW.reentry_window_id);
  SELECT RAISE(ABORT, 'reentry_window.cust_cd: value not found in customer; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
END;

CREATE TRIGGER trg_reentry_window_no_update BEFORE UPDATE ON reentry_window BEGIN
  SELECT RAISE(ABORT, 'reentry_window is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_reentry_window_no_delete BEFORE DELETE ON reentry_window BEGIN
  SELECT RAISE(ABORT, 'reentry_window is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_charge_type_no_delete BEFORE DELETE ON charge_type BEGIN
  SELECT RAISE(ABORT, 'charge_type: this row is in use')
   WHERE EXISTS (SELECT 1 FROM invoice WHERE charge_type_cd = OLD.charge_type_cd);
END;

CREATE TRIGGER trg_charge_type_no_rekey BEFORE UPDATE OF charge_type_cd ON charge_type WHEN NEW.charge_type_cd <> OLD.charge_type_cd BEGIN
  SELECT RAISE(ABORT, 'charge_type.charge_type_cd cannot be changed');
END;

CREATE TRIGGER trg_invoice_line_insert BEFORE INSERT ON invoice_line BEGIN
  SELECT RAISE(ABORT, 'invoice_line: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM invoice_line WHERE invoice_no = NEW.invoice_no AND line_no = NEW.line_no);
  SELECT RAISE(ABORT, 'invoice_line.vin: value not found in unit; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM unit WHERE vin = NEW.vin);
  SELECT RAISE(ABORT, 'invoice_line.model_cd: value not found in model; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM model WHERE model_cd = NEW.model_cd);
  SELECT RAISE(ABORT, 'invoice_line.size_class_cd: value not found in size_class; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM size_class WHERE size_class_cd = NEW.size_class_cd);
  SELECT RAISE(ABORT, 'invoice_line.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
  SELECT RAISE(ABORT, 'invoice_line: this invoice is closed; correct it with a memo')
   WHERE EXISTS (SELECT 1 FROM invoice WHERE invoice_no = NEW.invoice_no);
END;

CREATE TRIGGER trg_invoice_line_no_update BEFORE UPDATE ON invoice_line BEGIN
  SELECT RAISE(ABORT, 'invoice_line is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_invoice_line_no_delete BEFORE DELETE ON invoice_line BEGIN
  SELECT RAISE(ABORT, 'invoice_line is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_invoice_line_tier_insert BEFORE INSERT ON invoice_line_tier BEGIN
  SELECT RAISE(ABORT, 'invoice_line_tier: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM invoice_line_tier WHERE invoice_no = NEW.invoice_no AND line_no = NEW.line_no AND tier_no = NEW.tier_no);
  SELECT RAISE(ABORT, 'invoice_line_tier.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
  SELECT RAISE(ABORT, 'invoice_line_tier: this invoice is closed; correct it with a memo')
   WHERE EXISTS (SELECT 1 FROM invoice WHERE invoice_no = NEW.invoice_no);
  SELECT RAISE(ABORT, 'invoice_line_tier: no such invoice line')
   WHERE NOT EXISTS (SELECT 1 FROM invoice_line WHERE invoice_no = NEW.invoice_no AND line_no = NEW.line_no);
END;

CREATE TRIGGER trg_invoice_line_tier_no_update BEFORE UPDATE ON invoice_line_tier BEGIN
  SELECT RAISE(ABORT, 'invoice_line_tier is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_invoice_line_tier_no_delete BEFORE DELETE ON invoice_line_tier BEGIN
  SELECT RAISE(ABORT, 'invoice_line_tier is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_invoice_insert BEFORE INSERT ON invoice BEGIN
  SELECT RAISE(ABORT, 'invoice: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM invoice WHERE invoice_no = NEW.invoice_no);
  SELECT RAISE(ABORT, 'invoice.cust_cd: value not found in customer; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM customer WHERE cust_cd = NEW.cust_cd);
  SELECT RAISE(ABORT, 'invoice.charge_type_cd: value not found in charge_type; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM charge_type WHERE charge_type_cd = NEW.charge_type_cd);
  SELECT RAISE(ABORT, 'invoice.run_time_zone_cd: value not found in time_zone; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM time_zone WHERE time_zone_cd = NEW.run_time_zone_cd);
  SELECT RAISE(ABORT, 'invoice.load_batch_id: value not found in load_batch; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM load_batch WHERE load_batch_id = NEW.load_batch_id);
  SELECT RAISE(ABORT, 'invoice: lines do not add up to the invoice total or count')
   WHERE NEW.line_qty <> (SELECT COUNT(*) FROM invoice_line WHERE invoice_no = NEW.invoice_no)
     OR NEW.total_cent_amt <> (SELECT COALESCE(SUM(line_cent_amt), 0) FROM invoice_line WHERE invoice_no = NEW.invoice_no);
  SELECT RAISE(ABORT, 'invoice: tier days do not add up to chargeable days on a line')
   WHERE EXISTS (SELECT 1 FROM invoice_line l WHERE l.invoice_no = NEW.invoice_no AND l.chargeable_day_qty <>
         (SELECT COALESCE(SUM(t.day_qty), 0) FROM invoice_line_tier t WHERE t.invoice_no = l.invoice_no AND t.line_no = l.line_no));
END;

CREATE TRIGGER trg_invoice_no_update BEFORE UPDATE ON invoice BEGIN
  SELECT RAISE(ABORT, 'invoice is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_invoice_no_delete BEFORE DELETE ON invoice BEGIN
  SELECT RAISE(ABORT, 'invoice is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_memo_insert BEFORE INSERT ON memo BEGIN
  SELECT RAISE(ABORT, 'memo: this row already exists and cannot be replaced')
   WHERE EXISTS (SELECT 1 FROM memo WHERE memo_no = NEW.memo_no);
  SELECT RAISE(ABORT, 'memo.invoice_no: value not found in invoice; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM invoice WHERE invoice_no = NEW.invoice_no);
END;

CREATE TRIGGER trg_memo_no_update BEFORE UPDATE ON memo BEGIN
  SELECT RAISE(ABORT, 'memo is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_memo_no_delete BEFORE DELETE ON memo BEGIN
  SELECT RAISE(ABORT, 'memo is insert-only: rows are never changed or removed');
END;

CREATE TRIGGER trg_md_object_no_delete BEFORE DELETE ON md_object BEGIN
  SELECT RAISE(ABORT, 'md_object: this row is in use')
   WHERE EXISTS (SELECT 1 FROM md_column WHERE object_name = OLD.object_name);
END;

CREATE TRIGGER trg_md_object_no_rekey BEFORE UPDATE OF object_name ON md_object WHEN NEW.object_name <> OLD.object_name BEGIN
  SELECT RAISE(ABORT, 'md_object.object_name cannot be changed');
END;

CREATE TRIGGER trg_md_column_insert BEFORE INSERT ON md_column BEGIN
  SELECT RAISE(ABORT, 'md_column.object_name: value not found in md_object; add it there first')
   WHERE NOT EXISTS (SELECT 1 FROM md_object WHERE object_name = NEW.object_name);
END;
