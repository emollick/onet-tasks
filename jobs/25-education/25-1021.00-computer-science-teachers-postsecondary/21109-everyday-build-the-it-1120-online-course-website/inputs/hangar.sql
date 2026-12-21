-- hangar.sql
-- Practice database for IT 1120, SQL and Relational Databases
-- Red Fork Technology Center, IT Programs
-- Mohawk Field Aero Services is a made-up repair shop. So are its customers, tail numbers and prices.
-- Load it in DB Browser for SQLite: File > Import > Database from SQL file...

BEGIN TRANSACTION;

DROP TABLE IF EXISTS wo_parts;
DROP TABLE IF EXISTS work_orders;
DROP TABLE IF EXISTS parts;
DROP TABLE IF EXISTS aircraft;
DROP TABLE IF EXISTS technicians;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
  customer_id  INTEGER PRIMARY KEY,
  name         TEXT NOT NULL,
  city         TEXT NOT NULL,
  state        TEXT NOT NULL,
  phone        TEXT
);

CREATE TABLE technicians (
  tech_id      INTEGER PRIMARY KEY,
  name         TEXT NOT NULL,
  cert         TEXT,              -- A&P, IA, Avionics, or NULL for apprentices
  hire_date    TEXT NOT NULL,     -- YYYY-MM-DD
  hourly_rate  REAL NOT NULL
);

CREATE TABLE aircraft (
  tail_no      TEXT PRIMARY KEY,
  customer_id  INTEGER NOT NULL REFERENCES customers(customer_id),
  make         TEXT NOT NULL,
  model        TEXT NOT NULL,
  year_built   INTEGER,
  total_hours  REAL
);

CREATE TABLE work_orders (
  wo_id        INTEGER PRIMARY KEY,
  tail_no      TEXT NOT NULL REFERENCES aircraft(tail_no),
  tech_id      INTEGER REFERENCES technicians(tech_id),   -- NULL until assigned
  opened       TEXT NOT NULL,
  closed       TEXT,                                      -- NULL while still in the shop
  description  TEXT NOT NULL,
  labor_hours  REAL
);

CREATE TABLE parts (
  part_no        TEXT PRIMARY KEY,
  description    TEXT NOT NULL,
  unit_cost      REAL NOT NULL,
  qty_on_hand    INTEGER NOT NULL,
  reorder_point  INTEGER NOT NULL
);

CREATE TABLE wo_parts (
  wo_id    INTEGER NOT NULL REFERENCES work_orders(wo_id),
  part_no  TEXT NOT NULL REFERENCES parts(part_no),
  qty      INTEGER NOT NULL CHECK (qty > 0),
  PRIMARY KEY (wo_id, part_no)
);

INSERT INTO customers VALUES
  (1, 'Osage Air Charter', 'Tulsa', 'OK', '918-555-0161'),
  (2, 'Verdigris Crop Care', 'Claremore', 'OK', '918-555-0162'),
  (3, 'Green Country Flight School', 'Jenks', 'OK', '918-555-0163'),
  (4, 'Delaney Ranch LLC', 'Pawhuska', 'OK', NULL),
  (5, 'Ozark Medflight', 'Fayetteville', 'AR', '479-555-0164'),
  (6, 'Prairie Survey Group', 'Wichita', 'KS', '316-555-0165'),
  (7, 'Turnpike Skydiving', 'Cushing', 'OK', '918-555-0166'),
  (8, 'Kaw Lake Flying Club', 'Ponca City', 'OK', '580-555-0167');

INSERT INTO technicians VALUES
  (1, 'Rosa', 'IA', '2009-04-13', 46.5),
  (2, 'Walt', 'A&P', '2014-08-04', 41.0),
  (3, 'Priya', 'Avionics', '2018-01-22', 43.25),
  (4, 'Otis', 'A&P', '2019-06-10', 37.5),
  (5, 'June', 'A&P', '2022-03-07', 34.0),
  (6, 'Hank', NULL, '2025-05-19', 22.0),
  (7, 'Dee', 'IA', '2025-12-15', 45.0);

INSERT INTO aircraft VALUES
  ('N118RF', 1, 'Beechcraft', 'King Air 350', 2008, 6240.5),
  ('N226RF', 1, 'Pilatus', 'PC-12', 2014, 4105.2),
  ('N301RF', 2, 'Air Tractor', 'AT-502B', 2011, 5120.0),
  ('N302RF', 2, 'Air Tractor', 'AT-502B', 2016, 3377.8),
  ('N410RF', 3, 'Cessna', '172S', 2004, 11890.3),
  ('N411RF', 3, 'Cessna', '172S', 2006, 10412.6),
  ('N412RF', 3, 'Piper', 'PA-28-181', 1998, 9975.1),
  ('N413RF', 3, 'Piper', 'PA-44-180', 1980, 8460.0),
  ('N507RF', 4, 'Cessna', '182T', 2007, 1288.4),
  ('N615RF', 5, 'Beechcraft', 'King Air 350', 2012, 7033.9),
  ('N722RF', 6, 'Cessna', 'T206H', 2001, 6650.7),
  ('N809RF', 7, 'Cessna', '208B', 1996, 14205.5);

INSERT INTO work_orders VALUES
  (1001, 'N410RF', 2, '2025-09-02', '2025-09-03', '100-hour inspection', 9.5),
  (1002, 'N301RF', 4, '2025-09-04', '2025-09-09', 'Replace left brake assembly', 6.0),
  (1003, 'N118RF', 1, '2025-09-08', '2025-09-19', 'Phase 2 inspection', 42.0),
  (1004, 'N411RF', 5, '2025-09-10', '2025-09-10', 'Oil and filter change', 1.5),
  (1005, 'N722RF', 3, '2025-09-15', '2025-09-18', 'Transponder fault, squawk 7', 5.5),
  (1006, 'N809RF', 2, '2025-09-22', '2025-09-24', 'Replace main tires', 4.0),
  (1007, 'N412RF', 5, '2025-09-25', '2025-09-29', '100-hour inspection', 10.0),
  (1008, 'N615RF', 1, '2025-10-01', '2025-10-10', 'Phase 1 inspection', 38.5),
  (1009, 'N226RF', 3, '2025-10-03', '2025-10-07', 'Autopilot drops off in climb', 8.0),
  (1010, 'N410RF', 2, '2025-10-06', '2025-10-07', '100-hour inspection', 9.0),
  (1011, 'N302RF', 4, '2025-10-09', '2025-10-15', 'End of season inspection', 16.0),
  (1012, 'N301RF', 4, '2025-10-13', '2025-10-20', 'End of season inspection', 18.5),
  (1013, 'N413RF', 5, '2025-10-16', '2025-10-17', 'Replace landing light', 1.0),
  (1014, 'N507RF', 2, '2025-10-21', '2025-10-31', 'Annual inspection', 21.0),
  (1015, 'N411RF', 5, '2025-10-27', '2025-10-28', '100-hour inspection', 9.5),
  (1016, 'N809RF', 4, '2025-11-03', '2025-11-06', 'Jump door roller binding', 3.5),
  (1017, 'N118RF', 3, '2025-11-05', '2025-11-12', 'Replace weather radar display', 12.0),
  (1018, 'N412RF', 5, '2025-11-10', '2025-11-10', 'Oil and filter change', 1.5),
  (1019, 'N410RF', 2, '2025-11-12', '2025-11-13', '100-hour inspection', 8.5),
  (1020, 'N722RF', 1, '2025-11-17', '2025-12-05', 'Annual inspection', 26.0),
  (1021, 'N615RF', 4, '2025-11-20', '2025-11-21', 'Replace main tires', 4.5),
  (1022, 'N413RF', 1, '2025-12-01', '2025-12-12', 'Annual inspection', 29.5),
  (1023, 'N226RF', 2, '2025-12-04', '2025-12-05', 'Oil and filter change', 2.0),
  (1024, 'N809RF', 5, '2025-12-08', NULL, 'Fuel smell in cabin, squawk 2', 7.0),
  (1025, 'N411RF', 2, '2025-12-10', NULL, 'Replace left brake assembly', 2.5),
  (1026, 'N302RF', 3, '2025-12-11', NULL, 'GPS will not hold a fix', 3.0),
  (1027, 'N118RF', NULL, '2025-12-17', NULL, 'Phase 3 inspection', NULL),
  (1028, 'N410RF', NULL, '2025-12-18', NULL, 'Nose strut leaking', NULL);

INSERT INTO parts VALUES
  ('OF-110', 'Oil filter, spin-on', 38.5, 22, 10),
  ('OIL-15W50', 'Engine oil, 15W-50, quart', 11.25, 96, 48),
  ('BRK-320L', 'Brake assembly, left', 685.0, 1, 2),
  ('BRK-LIN8', 'Brake lining set', 74.0, 6, 6),
  ('TIR-600', 'Tire, 6.00-6', 189.0, 8, 4),
  ('TIR-850', 'Tire, 8.50-10', 412.0, 3, 4),
  ('TUB-600', 'Tube, 6.00-6', 96.5, 7, 4),
  ('LMP-LED4', 'Landing light, LED', 248.0, 2, 2),
  ('SPK-38', 'Spark plug, fine wire', 92.0, 40, 24),
  ('STR-OR2', 'Strut O-ring kit', 17.75, 9, 5),
  ('FUL-GSK', 'Fuel selector gasket', 8.4, 3, 6),
  ('RLR-J12', 'Door roller, jump kit', 56.0, 0, 2),
  ('AVN-GPSA', 'GPS antenna', 575.0, 1, 1),
  ('RAD-DSP7', 'Radar display, 7 in', 6890.0, 0, 0),
  ('FLT-AIR3', 'Induction air filter', 64.0, 11, 6);

INSERT INTO wo_parts VALUES
  (1001, 'OF-110', 1),
  (1001, 'OIL-15W50', 8),
  (1001, 'FLT-AIR3', 1),
  (1002, 'BRK-320L', 1),
  (1002, 'BRK-LIN8', 1),
  (1003, 'FLT-AIR3', 2),
  (1004, 'OF-110', 1),
  (1004, 'OIL-15W50', 8),
  (1006, 'TIR-850', 2),
  (1007, 'OF-110', 1),
  (1007, 'OIL-15W50', 8),
  (1007, 'SPK-38', 8),
  (1010, 'OF-110', 1),
  (1010, 'OIL-15W50', 8),
  (1011, 'BRK-LIN8', 2),
  (1012, 'BRK-LIN8', 2),
  (1012, 'FUL-GSK', 1),
  (1013, 'LMP-LED4', 1),
  (1014, 'OF-110', 1),
  (1014, 'OIL-15W50', 9),
  (1014, 'TIR-600', 2),
  (1014, 'TUB-600', 2),
  (1015, 'OF-110', 1),
  (1015, 'OIL-15W50', 8),
  (1016, 'RLR-J12', 4),
  (1017, 'RAD-DSP7', 1),
  (1018, 'OF-110', 1),
  (1018, 'OIL-15W50', 8),
  (1019, 'OF-110', 1),
  (1019, 'OIL-15W50', 8),
  (1019, 'FLT-AIR3', 1),
  (1020, 'OF-110', 1),
  (1020, 'OIL-15W50', 11),
  (1020, 'SPK-38', 12),
  (1021, 'TIR-850', 4),
  (1022, 'OF-110', 2),
  (1022, 'OIL-15W50', 16),
  (1022, 'STR-OR2', 1),
  (1023, 'OIL-15W50', 6),
  (1024, 'FUL-GSK', 2),
  (1025, 'BRK-320L', 1);

COMMIT;
