-- 02_reference.sql   Code lists and agreement terms that do not arrive in the monthly extract
-- Run once, after 01_schema.sql. Later additions (a hold code, a port, a terminal, an amendment) are further INSERTs of the
-- same form, run against the database. No table needs altering.

-- Hold changes have been logged at source since 18 May 2026 13:00 UTC (CHG-4471)
INSERT INTO source_system (source_system_cd, source_system_name, hold_log_start_ts) VALUES
  ('YMS', 'HPVS yard management and billing system', '2026-05-18 13:00:00');

-- The only customer this database accepts. Rows for anyone else are refused.
INSERT INTO customer (cust_cd, cust_name, report_from_dt) VALUES
  ('NORV', 'Norvane Motors of America, Inc.', '2026-04-01');

INSERT INTO vin_prefix (wmi_cd, cust_cd) VALUES
  ('YX7', 'NORV');

INSERT INTO port (port_cd, port_name) VALUES
  ('USBAL', 'Baltimore'),
  ('SEGOT', 'Gothenburg'),
  ('BEZEE', 'Zeebrugge');

INSERT INTO time_zone (time_zone_cd, time_zone_name) VALUES
  ('America/New_York', 'US Eastern time'),
  ('UTC', 'Coordinated Universal Time');

-- Second Sunday of March and first Sunday of November, 2:00 local, through 2034. Change these rows if Congress changes the rule.
INSERT INTO time_zone_offset (time_zone_cd, offset_start_ts, utc_offset_minute_qty) VALUES
  ('UTC', '2020-01-01 00:00:00', 0),
  ('America/New_York', '2025-03-09 07:00:00', -240),
  ('America/New_York', '2025-11-02 06:00:00', -300),
  ('America/New_York', '2026-03-08 07:00:00', -240),
  ('America/New_York', '2026-11-01 06:00:00', -300),
  ('America/New_York', '2027-03-14 07:00:00', -240),
  ('America/New_York', '2027-11-07 06:00:00', -300),
  ('America/New_York', '2028-03-12 07:00:00', -240),
  ('America/New_York', '2028-11-05 06:00:00', -300),
  ('America/New_York', '2029-03-11 07:00:00', -240),
  ('America/New_York', '2029-11-04 06:00:00', -300),
  ('America/New_York', '2030-03-10 07:00:00', -240),
  ('America/New_York', '2030-11-03 06:00:00', -300),
  ('America/New_York', '2031-03-09 07:00:00', -240),
  ('America/New_York', '2031-11-02 06:00:00', -300),
  ('America/New_York', '2032-03-14 07:00:00', -240),
  ('America/New_York', '2032-11-07 06:00:00', -300),
  ('America/New_York', '2033-03-13 07:00:00', -240),
  ('America/New_York', '2033-11-06 06:00:00', -300),
  ('America/New_York', '2034-03-12 07:00:00', -240),
  ('America/New_York', '2034-11-05 06:00:00', -300);

INSERT INTO terminal (terminal_cd, terminal_name, port_cd, time_zone_cd) VALUES
  ('HPT', 'Hawkins Point', 'USBAL', 'America/New_York');

-- Calendar through 2034. The load stops if an extract runs past the last date.
INSERT INTO calendar_day (calendar_dt)
WITH RECURSIVE d (dt) AS (SELECT '2026-01-01' UNION ALL SELECT date(dt, '+1 day') FROM d WHERE dt < '2034-12-31')
SELECT dt FROM d;

-- EU-built vehicles (military and diplomatic sales) carry 'Z' in VIN position 9, not a check digit.
INSERT INTO market_spec (spec_cd, spec_name, vin_check_digit_flag) VALUES
  ('US', 'Built for the United States', 1),
  ('EU', 'Built for the European Union', 0);

INSERT INTO order_type (order_type_cd, order_type_name) VALUES
  ('STK', 'Dealer stock'),
  ('MIL', 'Military and diplomatic sales');

INSERT INTO event_code (event_cd, event_name, gate_effect_qty, cancels_flag, corrects_vin_flag) VALUES
  ('FPR', 'First place of rest after vessel discharge', 1, 0, 0),
  ('ING', 'In-gate by road or rail', 1, 0, 0),
  ('MOV', 'Move to another bay', 0, 0, 0),
  ('PDI', 'Pre-delivery inspection', 0, 0, 0),
  ('ACC', 'Accessory fitted', 0, 0, 0),
  ('WSH', 'Wash before loading', 0, 0, 0),
  ('OUT', 'Out-gate', -1, 0, 0),
  ('VOID', 'Cancels the event named in ref_event_id', 0, 1, 0),
  ('VINC', 'Corrects the VIN on the event named in ref_event_id', 0, 0, 1);

INSERT INTO party (party_cd, party_name) VALUES
  ('C', 'Customer'),
  ('P', 'Processor'),
  ('K', 'Ocean carrier'),
  ('G', 'Government');

INSERT INTO hold_code (hold_cd, hold_name, default_party_cd) VALUES
  ('QH', 'OEM quality hold', 'C'),
  ('CS', 'Campaign stop-sale', 'C'),
  ('PD', 'Pending dealer allocation', 'C'),
  ('DT', 'Damage, responsibility to be decided', 'C'),
  ('DP', 'Damage, terminal', 'P'),
  ('DV', 'Damage, vessel', 'K'),
  ('KY', 'Keys missing', 'P'),
  ('AW', 'Accessory parts wait', 'P'),
  ('CU', 'Customs exam', 'G');

-- Agreement 6.4: a hold answered for by the Processor or the Ocean Carrier makes an Excluded Day
INSERT INTO excluded_party (excluded_party_id, cust_cd, party_cd, excluded_flag, effective_from_dt, entered_ts, source_ref_text) VALUES
  (1, 'NORV', 'P', 1, '2024-11-14', '2024-11-14 00:00:00', 'VSA-2024-017 s.6.4'),
  (2, 'NORV', 'K', 1, '2024-11-14', '2024-11-14 00:00:00', 'VSA-2024-017 s.6.4'),
  (3, 'NORV', 'C', 0, '2024-11-14', '2024-11-14 00:00:00', 'VSA-2024-017 s.6.4'),
  (4, 'NORV', 'G', 0, '2024-11-14', '2024-11-14 00:00:00', 'VSA-2024-017 s.6.4');

-- Agreement 6.2: back within 72 hours continues the same Receipt
INSERT INTO reentry_window (reentry_window_id, cust_cd, reentry_hour_qty, effective_from_dt, entered_ts, source_ref_text) VALUES
  (1, 'NORV', 72, '2024-11-14', '2024-11-14 00:00:00', 'VSA-2024-017 s.6.2');

INSERT INTO charge_type (charge_type_cd, charge_type_name) VALUES
  ('STORAGE', 'Storage');

-- The difference between an invoice line and today's charge is split by changing one thing at a time, in step order
INSERT INTO difference_cause (cause_cd, step_no, cause_name, cause_text) VALUES
  ('RUN', 1, 'Billing run not reproduced', 'What is left when the invoice is recalculated the way the billing run worked: records and terms held at the cut-off, days closed on the run''s own clock.'),
  ('DAY', 2, 'Day closed on the wrong clock', 'The billing run closed each day at midnight UTC (7 or 8 pm in Baltimore). Agreement 1.8 closes it at midnight in Baltimore. Receipt dates, storage days, free time and tiers all follow.'),
  ('YARD', 3, 'Yard record corrected after the cut-off', 'A gate event, a cancellation or a VIN correction reached the yard system after the invoice cut-off.'),
  ('HOLD', 4, 'Hold record corrected after the cut-off', 'A hold was entered, released, deleted or given a different responsible party after the invoice cut-off.'),
  ('TERMS', 5, 'Agreement terms entered after the cut-off', 'Rates, free time or size classes entered after the cut-off. For May 2026 this is Amendment 3.');
