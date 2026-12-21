-- Corlears Meter & Billing: billing database, all buildings
-- Runs from empty in SQLite 3.25 or later:   sqlite3 new.db < schema.sql
--
-- PART 1  tables (ordinary SQL)
-- PART 2  indexes
-- PART 3  triggers          (SQLite wording; Floyd rewrites these, see note there)
-- PART 4  views: the bill arithmetic and the questions people ask
-- PART 5  the calendar and the billing cycles, loaded from here to the end of 2032
--
-- THE TWO KINDS OF DATE
-- Every fact that can turn out wrong carries:
--   from_date / to_date   when it was true in the building. to_date is the first
--                         day it was no longer true. Empty = still true.
--   known_on / withdrawn_on  when we learned it, and when we stopped believing it.
-- Nobody types over a fact. To fix one, fill in withdrawn_on on the old row and
-- add a new row. That is how a bill can be worked out as the facts stood on any
-- day, and again as they stand now.
-- "As of day K" always means: known_on <= K and (withdrawn_on is null or withdrawn_on > K).
--
-- NOTES FOR THE MOVE TO SQL SERVER
--   * foreign keys: SQLite checks them only after PRAGMA foreign_keys = ON, which
--     must be sent on every connection. SQL Server always checks them.
--   * INTEGER PRIMARY KEY numbers itself in SQLite. Use INT IDENTITY there.
--   * interval_15min: SMALLDATETIME for end_utc, SMALLINT for utc_offset_min.
--   * Date functions (datetime, date, strftime, julianday) appear in one view
--     (v_interval), one trigger (interval_keep) and Part 5. Everything else avoids
--     date arithmetic by joining calendar.
--   * || joins text: use CONCAT. LENGTH is LEN. Only labels and one CHECK use them.
--   * The + 0.0000001 inside ROUND makes exact half cents round up despite binary
--     fractions. Keep it if the views run on FLOAT.
--   * Leave out the PRAGMA line.

PRAGMA foreign_keys = ON;

-- ============================================================ PART 1: TABLES

-- Where a fact came from: a line of Terry's log, a rate sheet, a workbook tab, an e-mail.
CREATE TABLE source (
    source_id     INTEGER      NOT NULL PRIMARY KEY,
    kind          VARCHAR(20)  NOT NULL CHECK (kind IN ('field log','rate sheet','workbook','portal','drawing','e-mail','bills file')),
    ref           VARCHAR(60)  NOT NULL UNIQUE,   -- WO-2324, Rate Sheet 15, ...
    written_on    DATE         NULL,              -- the date on the paper. For the log, the Friday.
    job_day       DATE         NULL,              -- the day the work was done. For the log, taken from the text.
    written_by    VARCHAR(40)  NULL,
    place         VARCHAR(40)  NULL,
    body          VARCHAR(1000) NULL
);

CREATE TABLE building (
    building_id   INTEGER      NOT NULL PRIMARY KEY,
    site_code     CHAR(4)      NOT NULL UNIQUE,   -- 0117
    name          VARCHAR(60)  NOT NULL,
    address       VARCHAR(120) NULL,
    live_since    VARCHAR(10)  NULL
);

-- A place that uses electricity: an apartment, a shop, the house load.
CREATE TABLE unit (
    unit_id       INTEGER      NOT NULL PRIMARY KEY,
    building_id   INTEGER      NOT NULL REFERENCES building (building_id),
    label         VARCHAR(20)  NOT NULL,          -- 6D, Store 1, Kiosk
    kind          VARCHAR(10)  NOT NULL CHECK (kind IN ('apartment','shop','house','service')),
    use_note      VARCHAR(60)  NULL,
    rooms         INTEGER      NULL CHECK (rooms > 0),
    UNIQUE (building_id, label)
);

-- A fixed position in the electric room or closet where a meter plugs in.
CREATE TABLE socket (
    socket_id     INTEGER      NOT NULL PRIMARY KEY,
    building_id   INTEGER      NOT NULL REFERENCES building (building_id),
    label         VARCHAR(20)  NOT NULL,          -- what the label on the panel says: 6D, B1, K1, M1
    keep_15min    INTEGER      NOT NULL DEFAULT 0 CHECK (keep_15min IN (0,1)), -- 1 = keep 15-minute data in this database
    UNIQUE (building_id, label)
);

-- What a socket really feeds, and which socket it hangs behind.
-- The label is not proof: 6C and 6D were crossed for four months.
CREATE TABLE wiring (
    wiring_id     INTEGER      NOT NULL PRIMARY KEY,
    socket_id     INTEGER      NOT NULL REFERENCES socket (socket_id),
    unit_id       INTEGER      NOT NULL REFERENCES unit (unit_id),      -- the unit whose load it carries
    behind_socket_id INTEGER   NULL REFERENCES socket (socket_id),      -- the meter upstream that also counts this load
    from_date     DATE         NOT NULL,
    to_date       DATE         NULL,
    from_at       DATETIME     NOT NULL,          -- clock time the job was finished, for half-hour demand
    to_at         DATETIME     NULL,
    from_basis    VARCHAR(12)  NOT NULL DEFAULT 'exact' CHECK (from_basis IN ('exact','year only','first seen','worked out')),
    known_on      DATE         NOT NULL,
    withdrawn_on  DATE         NULL,
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    CHECK (to_date > from_date),
    CHECK (withdrawn_on >= known_on),
    CHECK (behind_socket_id <> socket_id),
    CHECK (from_at >= from_date),
    CHECK ((to_date IS NULL AND to_at IS NULL) OR (to_date IS NOT NULL AND to_at >= to_date))
);

-- One physical meter. Serial alone is not enough: Dolan and Trivolt both have a 30417722.
CREATE TABLE meter (
    meter_id      INTEGER      NOT NULL PRIMARY KEY,
    make          VARCHAR(20)  NOT NULL,
    serial        VARCHAR(20)  NOT NULL,
    rolls_over_at INTEGER      NOT NULL DEFAULT 100000 CHECK (rolls_over_at > 0), -- five whole digits
    note          VARCHAR(200) NULL,
    UNIQUE (make, serial)
);

-- Which meter was in which socket, when, and its CT multiplier while it was there.
-- New CTs on the same meter = close this row, open another with the new multiplier.
CREATE TABLE install (
    install_id    INTEGER      NOT NULL PRIMARY KEY,
    meter_id      INTEGER      NOT NULL REFERENCES meter (meter_id),
    socket_id     INTEGER      NOT NULL REFERENCES socket (socket_id),
    multiplier    INTEGER      NOT NULL CHECK (multiplier > 0),
    from_date     DATE         NOT NULL,
    to_date       DATE         NULL,
    from_at       DATETIME     NOT NULL,
    to_at         DATETIME     NULL,
    from_basis    VARCHAR(12)  NOT NULL DEFAULT 'exact' CHECK (from_basis IN ('exact','year only','first seen','worked out')),
    known_on      DATE         NOT NULL,
    withdrawn_on  DATE         NULL,
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    CHECK (to_date > from_date),
    CHECK (withdrawn_on >= known_on),
    CHECK (from_at >= from_date),
    CHECK ((to_date IS NULL AND to_at IS NULL) OR (to_date IS NOT NULL AND to_at >= to_date))
);

-- What the face of the meter said. Belongs to the meter, not to the apartment.
CREATE TABLE reading (
    reading_id    INTEGER      NOT NULL PRIMARY KEY,
    meter_id      INTEGER      NOT NULL REFERENCES meter (meter_id),
    read_date     DATE         NOT NULL,          -- counts as the start of this day
    value         DECIMAL(9,2) NOT NULL CHECK (value >= 0),
    kind          VARCHAR(10)  NOT NULL CHECK (kind IN ('actual','estimate')),
    why           VARCHAR(40)  NOT NULL,          -- monthly, move-out, meter out, meter in, CT change ...
    known_on      DATE         NOT NULL,
    withdrawn_on  DATE         NULL,
    replaces_id   INTEGER      NULL REFERENCES reading (reading_id),
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    CHECK (known_on >= read_date),
    CHECK (withdrawn_on >= known_on)
);

-- 15-minute data as the portal sends it, once each. Multiplier NOT applied.
-- Only for sockets marked keep_15min. Everything else goes to daily_use and the file archive.
CREATE TABLE interval_15min (
    meter_id      INTEGER      NOT NULL REFERENCES meter (meter_id),
    seq           INTEGER      NOT NULL,          -- the meter's own counter. Tells the two 1 a.m. hours apart.
    end_utc       DATETIME     NOT NULL,          -- end of the interval, universal time
    utc_offset_min INTEGER     NOT NULL CHECK (utc_offset_min IN (-240,-300)), -- add to end_utc for New York wall clock
    kwh           DECIMAL(9,4) NOT NULL CHECK (kwh >= 0),
    PRIMARY KEY (meter_id, seq),                  -- a resent row cannot load twice
    UNIQUE (meter_id, end_utc)
);

-- kWh per meter per day, for every meter, from the nightly pull. Multiplier NOT applied.
CREATE TABLE daily_use (
    meter_id      INTEGER      NOT NULL REFERENCES meter (meter_id),
    day           DATE         NOT NULL REFERENCES calendar (day),
    kwh           DECIMAL(9,3) NOT NULL CHECK (kwh >= 0),
    intervals     INTEGER      NOT NULL CHECK (intervals BETWEEN 1 AND 100), -- 96 is a full day, 92 and 100 at the clock changes
    PRIMARY KEY (meter_id, day)
);

-- Whoever pays. The only table with names. Terry's login gets no rights to it.
CREATE TABLE holder (
    holder_code   VARCHAR(10)  NOT NULL PRIMARY KEY, -- H-207
    name          VARCHAR(100) NULL,
    phone         VARCHAR(30)  NULL,
    mail_to       VARCHAR(200) NULL,
    one_envelope  INTEGER      NOT NULL DEFAULT 0 CHECK (one_envelope IN (0,1))
);

CREATE TABLE account (
    account_no    VARCHAR(10)  NOT NULL PRIMARY KEY, -- OR-1200
    building_id   INTEGER      NOT NULL REFERENCES building (building_id),
    holder_code   VARCHAR(10)  NOT NULL REFERENCES holder (holder_code),
    rate_class    CHAR(1)      NOT NULL CHECK (rate_class IN ('A','B','C')),
    pays_for_empty INTEGER     NOT NULL DEFAULT 0 CHECK (pays_for_empty IN (0,1)), -- the owner's account
    opened_on     DATE         NOT NULL,
    file_closed_on DATE        NULL,              -- deposit returned and file put away. NOT the end of service.
    note          VARCHAR(200) NULL
);

-- Which account had which unit, by day. This, not file_closed_on, decides who is billed.
-- Nobody here on a day = the apartment was empty and the owner's account pays.
CREATE TABLE occupancy (
    occupancy_id  INTEGER      NOT NULL PRIMARY KEY,
    account_no    VARCHAR(10)  NOT NULL REFERENCES account (account_no),
    unit_id       INTEGER      NOT NULL REFERENCES unit (unit_id),
    from_date     DATE         NOT NULL,          -- first day of service
    to_date       DATE         NULL,              -- day service ended (that day is the next one's)
    known_on      DATE         NOT NULL,
    withdrawn_on  DATE         NULL,
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    CHECK (to_date > from_date),
    CHECK (withdrawn_on >= known_on)
);

-- One price, from a day on, until a later sheet replaces it. Revisions are new rows.
CREATE TABLE price (
    rate_class    CHAR(1)      NOT NULL CHECK (rate_class IN ('A','B','C')),
    charge        VARCHAR(10)  NOT NULL CHECK (charge IN ('energy','demand','customer')),
    effective_from DATE        NOT NULL,
    known_on      DATE         NOT NULL,          -- the day the sheet was issued
    amount        DECIMAL(8,4) NOT NULL CHECK (amount >= 0),
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    PRIMARY KEY (rate_class, charge, effective_from, known_on)
);

-- The 5th up to the next 5th, named for the month it ends in.
CREATE TABLE cycle (
    cycle         CHAR(7)      NOT NULL PRIMARY KEY, -- 2026-03
    from_date     DATE         NOT NULL UNIQUE,
    to_date       DATE         NOT NULL UNIQUE,
    days          INTEGER      NOT NULL CHECK (days BETWEEN 28 AND 31),
    CHECK (to_date > from_date)
);

-- One row per day. Lets every split by day be a plain join.
CREATE TABLE calendar (
    day           DATE         NOT NULL PRIMARY KEY,
    day_no        INTEGER      NOT NULL UNIQUE,
    cycle         CHAR(7)      NOT NULL REFERENCES cycle (cycle)
);

-- What the tenant got, to the cent. Never changed, never deleted.
CREATE TABLE bill (
    bill_no       VARCHAR(12)  NOT NULL PRIMARY KEY, -- OR2603-028
    cycle         CHAR(7)      NOT NULL REFERENCES cycle (cycle),
    issued_on     DATE         NOT NULL,
    account_no    VARCHAR(10)  NOT NULL REFERENCES account (account_no),
    unit_id       INTEGER      NOT NULL REFERENCES unit (unit_id),
    rate_class    CHAR(1)      NOT NULL CHECK (rate_class IN ('A','B','C')),
    from_date     DATE         NOT NULL,
    to_date       DATE         NOT NULL,
    kwh           DECIMAL(10,2) NOT NULL,
    kw            DECIMAL(7,1) NULL,
    energy        DECIMAL(10,2) NOT NULL,
    demand        DECIMAL(10,2) NOT NULL DEFAULT 0,
    customer      DECIMAL(10,2) NOT NULL,
    total         DECIMAL(10,2) NOT NULL,         -- this cycle's charges. Corrections are separate lines.
    pdf_file      VARCHAR(200) NULL,              -- the copy the auditors pull
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    UNIQUE (account_no, cycle, unit_id),
    CHECK (to_date > from_date),
    CHECK (rate_class <> 'C' OR kw IS NOT NULL),
    CHECK (ABS(total - energy - demand - customer) < 0.005)
);

-- A correction to a bill that has gone out. Its own line on a later bill, or a check.
-- Filled when the correction is sent or put to James. Nothing due is hidden meanwhile:
-- v_correction works it out fresh every time.
CREATE TABLE correction (
    correction_id INTEGER      NOT NULL PRIMARY KEY,
    corrects_bill_no VARCHAR(12) NOT NULL REFERENCES bill (bill_no),
    amount        DECIMAL(10,2) NOT NULL CHECK (amount <> 0), -- minus = we owe them
    words         VARCHAR(500) NOT NULL CHECK (LENGTH(words) >= 10), -- the explanation the tenant reads
    prepared_on   DATE         NOT NULL,
    approved_by   VARCHAR(40)  NULL,
    approved_on   DATE         NULL,
    sent_on       DATE         NULL,
    on_bill_no    VARCHAR(12)  NULL REFERENCES bill (bill_no),
    check_no      VARCHAR(20)  NULL,
    CHECK ((approved_by IS NULL AND approved_on IS NULL) OR (approved_by IS NOT NULL AND approved_on IS NOT NULL)),
    CHECK (on_bill_no IS NULL OR check_no IS NULL),
    CHECK (check_no IS NULL OR amount < 0),
    CHECK (on_bill_no <> corrects_bill_no),
    CHECK ((sent_on IS NULL AND on_bill_no IS NULL AND check_no IS NULL)
        OR (sent_on IS NOT NULL AND (on_bill_no IS NOT NULL OR check_no IS NOT NULL)))
);

-- The days the bill views work for. Add a day here to see every bill as the facts
-- stood that day. In SQL Server this can become a function parameter.
CREATE TABLE as_of (
    as_of         DATE         NOT NULL PRIMARY KEY,
    why           VARCHAR(80)  NOT NULL
);

-- =========================================================== PART 2: INDEXES

CREATE UNIQUE INDEX reading_one_live ON reading (meter_id, read_date) WHERE withdrawn_on IS NULL;
CREATE UNIQUE INDEX account_one_owner ON account (building_id) WHERE pays_for_empty = 1;
CREATE INDEX install_socket   ON install (socket_id, from_date);
CREATE INDEX install_meter    ON install (meter_id, from_date);
CREATE INDEX wiring_socket    ON wiring (socket_id, from_date);
CREATE INDEX wiring_behind    ON wiring (behind_socket_id);
CREATE INDEX occupancy_unit   ON occupancy (unit_id, from_date);
CREATE INDEX calendar_cycle   ON calendar (cycle, day);
CREATE INDEX bill_cycle       ON bill (cycle);
CREATE INDEX correction_bill  ON correction (corrects_bill_no);

-- ========================================================== PART 3: TRIGGERS
-- SQL Server: the same rules as AFTER INSERT, UPDATE triggers (INSTEAD OF DELETE for
-- the no-delete ones), joining to "inserted" and calling THROW 50001, '...', 1.

-- One meter per socket, and one socket per meter, on any day, in any version of the facts.
CREATE TRIGGER install_no_overlap BEFORE INSERT ON install
BEGIN
    SELECT RAISE(ABORT, 'install: that socket already has a meter, or that meter is already in a socket, on those dates')
     WHERE EXISTS (SELECT 1 FROM install x
                    WHERE (x.socket_id = NEW.socket_id OR x.meter_id = NEW.meter_id)
                      AND x.from_date < COALESCE(NEW.to_date, '9999-12-31')
                      AND COALESCE(x.to_date, '9999-12-31') > NEW.from_date
                      AND x.known_on < COALESCE(NEW.withdrawn_on, '9999-12-31')
                      AND COALESCE(x.withdrawn_on, '9999-12-31') > NEW.known_on);
END;

-- One answer to "what does this socket feed" on any day.
CREATE TRIGGER wiring_no_overlap BEFORE INSERT ON wiring
BEGIN
    SELECT RAISE(ABORT, 'wiring: that socket is already wired to something on those dates')
     WHERE EXISTS (SELECT 1 FROM wiring x
                    WHERE x.socket_id = NEW.socket_id
                      AND x.from_date < COALESCE(NEW.to_date, '9999-12-31')
                      AND COALESCE(x.to_date, '9999-12-31') > NEW.from_date
                      AND x.known_on < COALESCE(NEW.withdrawn_on, '9999-12-31')
                      AND COALESCE(x.withdrawn_on, '9999-12-31') > NEW.known_on);
END;

-- One account per unit on any day. An account may have many units.
CREATE TRIGGER occupancy_no_overlap BEFORE INSERT ON occupancy
BEGIN
    SELECT RAISE(ABORT, 'occupancy: that unit already has an account on those dates')
     WHERE EXISTS (SELECT 1 FROM occupancy x
                    WHERE x.unit_id = NEW.unit_id
                      AND x.from_date < COALESCE(NEW.to_date, '9999-12-31')
                      AND COALESCE(x.to_date, '9999-12-31') > NEW.from_date
                      AND x.known_on < COALESCE(NEW.withdrawn_on, '9999-12-31')
                      AND COALESCE(x.withdrawn_on, '9999-12-31') > NEW.known_on);
END;

-- A reading must fit on the dials.
CREATE TRIGGER reading_fits_dials BEFORE INSERT ON reading
BEGIN
    SELECT RAISE(ABORT, 'reading: more digits than the meter has')
     WHERE NEW.value >= (SELECT rolls_over_at FROM meter WHERE meter_id = NEW.meter_id);
END;

-- Facts are never typed over and never deleted. They are withdrawn, once.
CREATE TRIGGER reading_no_edit BEFORE UPDATE OF reading_id, meter_id, read_date, value, kind, why, known_on, replaces_id, source_id ON reading
BEGIN SELECT RAISE(ABORT, 'reading: do not type over it. Withdraw it and add the right one'); END;
CREATE TRIGGER reading_withdraw_once BEFORE UPDATE OF withdrawn_on ON reading WHEN OLD.withdrawn_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'reading: already withdrawn'); END;
CREATE TRIGGER reading_no_delete BEFORE DELETE ON reading
BEGIN SELECT RAISE(ABORT, 'reading: withdraw it, do not delete it'); END;

CREATE TRIGGER install_no_edit BEFORE UPDATE OF install_id, meter_id, socket_id, multiplier, from_date, to_date, from_at, to_at, from_basis, known_on, source_id ON install
BEGIN SELECT RAISE(ABORT, 'install: do not type over it. Withdraw it and add the right one'); END;
CREATE TRIGGER install_withdraw_once BEFORE UPDATE OF withdrawn_on ON install WHEN OLD.withdrawn_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'install: already withdrawn'); END;
CREATE TRIGGER install_no_delete BEFORE DELETE ON install
BEGIN SELECT RAISE(ABORT, 'install: withdraw it, do not delete it'); END;

CREATE TRIGGER wiring_no_edit BEFORE UPDATE OF wiring_id, socket_id, unit_id, behind_socket_id, from_date, to_date, from_at, to_at, from_basis, known_on, source_id ON wiring
BEGIN SELECT RAISE(ABORT, 'wiring: do not type over it. Withdraw it and add the right one'); END;
CREATE TRIGGER wiring_withdraw_once BEFORE UPDATE OF withdrawn_on ON wiring WHEN OLD.withdrawn_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'wiring: already withdrawn'); END;
CREATE TRIGGER wiring_no_delete BEFORE DELETE ON wiring
BEGIN SELECT RAISE(ABORT, 'wiring: withdraw it, do not delete it'); END;

CREATE TRIGGER occupancy_no_edit BEFORE UPDATE OF occupancy_id, account_no, unit_id, from_date, to_date, known_on, source_id ON occupancy
BEGIN SELECT RAISE(ABORT, 'occupancy: do not type over it. Withdraw it and add the right one'); END;
CREATE TRIGGER occupancy_withdraw_once BEFORE UPDATE OF withdrawn_on ON occupancy WHEN OLD.withdrawn_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'occupancy: already withdrawn'); END;
CREATE TRIGGER occupancy_no_delete BEFORE DELETE ON occupancy
BEGIN SELECT RAISE(ABORT, 'occupancy: withdraw it, do not delete it'); END;

CREATE TRIGGER price_no_edit BEFORE UPDATE ON price
BEGIN SELECT RAISE(ABORT, 'price: add a new sheet, do not change an old one'); END;
CREATE TRIGGER price_no_delete BEFORE DELETE ON price
BEGIN SELECT RAISE(ABORT, 'price: add a new sheet, do not delete an old one'); END;

-- A bill that has gone out is never changed. Only the link to its PDF may be filled in.
CREATE TRIGGER bill_no_edit BEFORE UPDATE OF bill_no, cycle, issued_on, account_no, unit_id, rate_class, from_date, to_date, kwh, kw, energy, demand, customer, total, source_id ON bill
BEGIN SELECT RAISE(ABORT, 'bill: it has gone out. Make a correction instead'); END;
CREATE TRIGGER bill_no_delete BEFORE DELETE ON bill
BEGIN SELECT RAISE(ABORT, 'bill: it has gone out. Make a correction instead'); END;

-- Who pays does not change under old bills. A new payer gets a new account.
CREATE TRIGGER account_same_holder BEFORE UPDATE OF account_no, building_id, holder_code, rate_class ON account
BEGIN SELECT RAISE(ABORT, 'account: open a new account for a new payer or a new class'); END;

-- Corrections: to the same payer, and over $100 back from one payer needs a sign-off first.
CREATE TRIGGER correction_send_new BEFORE INSERT ON correction WHEN NEW.sent_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'correction: save it first, then mark it sent, so the rules can be checked'); END;

CREATE TRIGGER correction_same_payer BEFORE UPDATE OF on_bill_no ON correction WHEN NEW.on_bill_no IS NOT NULL
BEGIN
    SELECT RAISE(ABORT, 'correction: that bill goes to somebody else')
     WHERE (SELECT a.holder_code FROM bill b JOIN account a ON a.account_no = b.account_no WHERE b.bill_no = NEW.on_bill_no)
        <> (SELECT a.holder_code FROM bill b JOIN account a ON a.account_no = b.account_no WHERE b.bill_no = NEW.corrects_bill_no);
END;

CREATE TRIGGER correction_over_100 BEFORE UPDATE OF sent_on, on_bill_no ON correction
    WHEN NEW.sent_on IS NOT NULL AND NEW.amount > 0 AND NEW.approved_on IS NULL
BEGIN
    SELECT RAISE(ABORT, 'correction: more than $100 back from this payer. The managing agent signs first')
     WHERE (SELECT SUM(c.amount)
              FROM correction c
              JOIN bill b ON b.bill_no = c.corrects_bill_no
              JOIN account a ON a.account_no = b.account_no
             WHERE c.amount > 0 AND c.approved_on IS NULL
               AND a.holder_code = (SELECT a2.holder_code FROM bill b2 JOIN account a2 ON a2.account_no = b2.account_no
                                     WHERE b2.bill_no = NEW.corrects_bill_no)) > 100;
END;

CREATE TRIGGER correction_no_edit BEFORE UPDATE ON correction WHEN OLD.sent_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'correction: it has been sent. Make another one'); END;
CREATE TRIGGER correction_fixed_words BEFORE UPDATE OF amount, words, corrects_bill_no ON correction WHEN OLD.approved_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'correction: it was approved as written. Make another one'); END;
CREATE TRIGGER correction_no_delete BEFORE DELETE ON correction WHEN OLD.sent_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'correction: it has been sent'); END;

-- 15-minute data: no edits, and no deleting inside six years (two months' grace for the bill to go out).
CREATE TRIGGER interval_no_edit BEFORE UPDATE ON interval_15min
BEGIN SELECT RAISE(ABORT, 'interval: portal data is kept as received'); END;
CREATE TRIGGER interval_keep BEFORE DELETE ON interval_15min WHEN OLD.end_utc > datetime('now', '-74 months')
BEGIN SELECT RAISE(ABORT, 'interval: must be kept six years after the bill'); END;

-- ============================================================= PART 4: VIEWS

-- ---- Usage from the registers, day by day ----

-- Readings we believed on each as_of day. An estimate drops out once a later actual read is in.
CREATE VIEW v_reading_used AS
SELECT k.as_of, r.reading_id, r.meter_id, r.read_date, r.value, r.kind, c.day_no
  FROM as_of k
  JOIN reading r  ON r.known_on <= k.as_of AND (r.withdrawn_on IS NULL OR r.withdrawn_on > k.as_of)
  JOIN calendar c ON c.day = r.read_date
 WHERE r.kind = 'actual'
    OR NOT EXISTS (SELECT 1 FROM reading x
                    WHERE x.meter_id = r.meter_id AND x.kind = 'actual' AND x.read_date > r.read_date
                      AND x.known_on <= k.as_of AND (x.withdrawn_on IS NULL OR x.withdrawn_on > k.as_of));

-- From each reading to the next on the same meter. A lower number means the dials went past 99999.
CREATE VIEW v_span AS
SELECT s.as_of, s.meter_id, s.from_date, s.to_date, s.from_value, s.to_value, s.days,
       s.to_value - s.from_value + CASE WHEN s.to_value < s.from_value THEN m.rolls_over_at ELSE 0 END AS counted,
       CASE WHEN s.to_value < s.from_value THEN 1 ELSE 0 END AS rolled_over,
       s.to_kind
  FROM (SELECT as_of, meter_id, read_date AS from_date, value AS from_value,
               LEAD(read_date) OVER (PARTITION BY as_of, meter_id ORDER BY read_date) AS to_date,
               LEAD(value)     OVER (PARTITION BY as_of, meter_id ORDER BY read_date) AS to_value,
               LEAD(kind)      OVER (PARTITION BY as_of, meter_id ORDER BY read_date) AS to_kind,
               LEAD(day_no)    OVER (PARTITION BY as_of, meter_id ORDER BY read_date) - day_no AS days
          FROM v_reading_used) s
  JOIN meter m ON m.meter_id = s.meter_id
 WHERE s.to_date IS NOT NULL;

-- kWh through each socket each day: even from day to day, times the multiplier in force.
CREATE VIEW v_socket_day AS
SELECT s.as_of, c.day, c.cycle, i.socket_id, i.meter_id, w.unit_id, w.behind_socket_id,
       s.counted * 1.0 * i.multiplier / s.days AS kwh
  FROM v_span s
  JOIN calendar c ON c.day >= s.from_date AND c.day < s.to_date
  JOIN install i  ON i.meter_id = s.meter_id
                 AND i.from_date <= c.day AND (i.to_date IS NULL OR i.to_date > c.day)
                 AND i.known_on <= s.as_of AND (i.withdrawn_on IS NULL OR i.withdrawn_on > s.as_of)
  JOIN wiring w   ON w.socket_id = i.socket_id
                 AND w.from_date <= c.day AND (w.to_date IS NULL OR w.to_date > c.day)
                 AND w.known_on <= s.as_of AND (w.withdrawn_on IS NULL OR w.withdrawn_on > s.as_of);

-- The same, with anything metered behind each socket taken off (Terms 6).
-- For the Con Edison meter what is left over is the missing kWh.
CREATE VIEW v_socket_day_net AS
SELECT q.as_of, q.day, q.cycle, q.socket_id, MAX(q.unit_id) AS unit_id, SUM(q.kwh) AS kwh
  FROM (SELECT as_of, day, cycle, socket_id, unit_id, kwh FROM v_socket_day
        UNION ALL
        SELECT as_of, day, cycle, behind_socket_id, NULL, -kwh FROM v_socket_day WHERE behind_socket_id IS NOT NULL) q
 GROUP BY q.as_of, q.day, q.cycle, q.socket_id;

-- Who pays for each unit's kWh each day. vacant_unit_id is 0 except on the owner's account,
-- which gets one bill per empty apartment.
CREATE VIEW v_account_day AS
SELECT n.as_of, n.day, n.cycle, n.unit_id,
       COALESCE(o.account_no, own.account_no) AS account_no,
       CASE WHEN o.account_no IS NULL THEN n.unit_id ELSE 0 END AS vacant_unit_id,
       n.kwh
  FROM (SELECT as_of, day, cycle, unit_id, SUM(kwh) AS kwh FROM v_socket_day_net GROUP BY as_of, day, cycle, unit_id) n
  JOIN unit u ON u.unit_id = n.unit_id AND u.kind IN ('apartment','shop')
  LEFT JOIN occupancy o ON o.unit_id = n.unit_id
                 AND o.from_date <= n.day AND (o.to_date IS NULL OR o.to_date > n.day)
                 AND o.known_on <= n.as_of AND (o.withdrawn_on IS NULL OR o.withdrawn_on > n.as_of)
  LEFT JOIN account own ON own.building_id = u.building_id AND own.pays_for_empty = 1 AND u.kind = 'apartment'
 WHERE o.account_no IS NOT NULL OR own.account_no IS NOT NULL;

-- ---- Prices ----

-- The price in force each day: the latest effective date wins, then the latest sheet.
CREATE VIEW v_price_day AS
SELECT k.as_of, c.day, c.cycle, p.rate_class, p.charge, p.effective_from, p.amount, p.source_id
  FROM as_of k
  CROSS JOIN calendar c
  JOIN price p ON p.known_on <= k.as_of AND p.effective_from <= c.day
 WHERE NOT EXISTS (SELECT 1 FROM price x
                    WHERE x.rate_class = p.rate_class AND x.charge = p.charge
                      AND x.known_on <= k.as_of AND x.effective_from <= c.day
                      AND (x.effective_from > p.effective_from
                           OR (x.effective_from = p.effective_from AND x.known_on > p.known_on)));

-- The same as ranges inside each cycle: how many days each price was in force.
CREATE VIEW v_price_cycle AS
SELECT as_of, cycle, rate_class, charge, effective_from, MIN(amount) AS amount, MIN(source_id) AS source_id,
       MIN(day) AS first_day, MAX(day) AS last_day, COUNT(*) AS days
  FROM v_price_day
 GROUP BY as_of, cycle, rate_class, charge, effective_from;

-- ---- Demand from the 15-minute data ----

-- Wall clock and clock half hour for each interval. SQL Server: DATEADD(minute, ...).
-- New York is a whole number of hours from UTC, so a UTC half hour is a clock half hour.
-- The first interval of each half hour carries its starting time on the wall clock.
CREATE VIEW v_interval AS
SELECT meter_id, seq, kwh, end_utc, utc_offset_min,
       strftime('%Y-%m-%d %H:%M', end_utc, utc_offset_min || ' minutes')                AS end_local,
       date(end_utc, (utc_offset_min - 15) || ' minutes')                               AS day,
       strftime('%Y-%m-%d %H:%M', (CAST(strftime('%s', end_utc) AS INTEGER) + 900) / 1800 * 1800, 'unixepoch') AS half_hour_end_utc,
       CASE WHEN strftime('%M', end_utc) IN ('15','45')
            THEN strftime('%Y-%m-%d %H:%M', end_utc, (utc_offset_min - 15) || ' minutes') END AS half_hour_start_local,
       CASE WHEN strftime('%M', end_utc) IN ('15','45') THEN utc_offset_min END         AS half_hour_offset_min
  FROM interval_15min;

-- Average kW in each half hour for each Class C account: all its meters together,
-- less anything metered behind them. Each interval uses the multiplier and wiring at that
-- minute, not at the start of the day, so a CT change at 10:50 does not double the morning.
CREATE VIEW v_half_hour AS
SELECT q.as_of, q.cycle, q.half_hour_end_utc, MAX(q.half_hour_offset_min) AS utc_offset_min,
       MAX(q.half_hour_start_local) AS half_hour_start_local,
       q.account_no, SUM(q.kwh) * 2 AS kw, SUM(q.own_rows) AS intervals
  FROM (SELECT k.as_of, c.cycle, v.half_hour_end_utc, v.half_hour_start_local, v.half_hour_offset_min, o.account_no,
               v.kwh * i.multiplier * s.sign AS kwh,
               CASE WHEN s.sign = 1 THEN 1 ELSE 0 END AS own_rows
          FROM as_of k
          CROSS JOIN v_interval v
          JOIN calendar c ON c.day = v.day
          JOIN install i  ON i.meter_id = v.meter_id AND v.end_local > i.from_at AND (i.to_at IS NULL OR v.end_local <= i.to_at)
                         AND i.known_on <= k.as_of AND (i.withdrawn_on IS NULL OR i.withdrawn_on > k.as_of)
          JOIN wiring w   ON w.socket_id = i.socket_id AND v.end_local > w.from_at AND (w.to_at IS NULL OR v.end_local <= w.to_at)
                         AND w.known_on <= k.as_of AND (w.withdrawn_on IS NULL OR w.withdrawn_on > k.as_of)
          CROSS JOIN (SELECT 1 AS sign UNION ALL SELECT -1) s
          JOIN wiring pw  ON pw.socket_id = CASE WHEN s.sign = 1 THEN w.socket_id ELSE w.behind_socket_id END
                         AND v.end_local > pw.from_at AND (pw.to_at IS NULL OR v.end_local <= pw.to_at)
                         AND pw.known_on <= k.as_of AND (pw.withdrawn_on IS NULL OR pw.withdrawn_on > k.as_of)
          JOIN occupancy o ON o.unit_id = pw.unit_id AND o.from_date <= v.day AND (o.to_date IS NULL OR o.to_date > v.day)
                         AND o.known_on <= k.as_of AND (o.withdrawn_on IS NULL OR o.withdrawn_on > k.as_of)
          JOIN account a  ON a.account_no = o.account_no AND a.rate_class = 'C') q
 GROUP BY q.as_of, q.cycle, q.half_hour_end_utc, q.account_no;

CREATE VIEW v_demand AS
SELECT as_of, cycle, account_no, ROUND(MAX(kw) + 0.0000001, 1) AS kw
  FROM v_half_hour
 GROUP BY as_of, cycle, account_no;

-- ---- The bill ----

-- kWh and days for each price of each charge, for each account and cycle.
CREATE VIEW v_energy_line AS
SELECT d.as_of, d.cycle, d.account_no, d.vacant_unit_id, p.effective_from, p.amount AS price,
       MIN(d.day) AS first_day, MAX(d.day) AS last_day, SUM(d.kwh) AS kwh,
       ROUND(SUM(d.kwh) * p.amount + 0.0000001, 2) AS charge
  FROM v_account_day d
  JOIN account a ON a.account_no = d.account_no
  JOIN v_price_cycle p ON p.as_of = d.as_of AND p.cycle = d.cycle AND p.rate_class = a.rate_class AND p.charge = 'energy'
                      AND d.day BETWEEN p.first_day AND p.last_day
 GROUP BY d.as_of, d.cycle, d.account_no, d.vacant_unit_id, p.effective_from, p.amount;

-- One customer charge per account, by days served over days in the cycle. None for empty apartments.
CREATE VIEW v_customer_line AS
SELECT d.as_of, d.cycle, d.account_no, p.effective_from, p.amount AS price, COUNT(*) AS days,
       ROUND(p.amount * COUNT(*) / (y.days * 1.0) + 0.0000001, 2) AS charge
  FROM (SELECT DISTINCT as_of, cycle, day, account_no FROM v_account_day WHERE vacant_unit_id = 0) d
  JOIN account a ON a.account_no = d.account_no
  JOIN cycle y   ON y.cycle = d.cycle
  JOIN v_price_cycle p ON p.as_of = d.as_of AND p.cycle = d.cycle AND p.rate_class = a.rate_class AND p.charge = 'customer'
                      AND d.day BETWEEN p.first_day AND p.last_day
 GROUP BY d.as_of, d.cycle, d.account_no, p.effective_from, p.amount, y.days;

-- kW from the 15-minute data where we have it, otherwise the kW on the bill we sent.
CREATE VIEW v_kw_used AS
SELECT k.as_of, y.cycle, a.account_no, COALESCE(v.kw, b.kw) AS kw,
       CASE WHEN v.kw IS NOT NULL THEN '15-minute data' ELSE 'as billed' END AS kw_from
  FROM as_of k
  CROSS JOIN cycle y
  JOIN account a ON a.rate_class = 'C'
  LEFT JOIN v_demand v ON v.as_of = k.as_of AND v.cycle = y.cycle AND v.account_no = a.account_no
  LEFT JOIN (SELECT account_no, cycle, MAX(kw) AS kw FROM bill GROUP BY account_no, cycle) b
         ON b.cycle = y.cycle AND b.account_no = a.account_no
 WHERE v.kw IS NOT NULL OR b.kw IS NOT NULL;

CREATE VIEW v_demand_line AS
SELECT u.as_of, u.cycle, u.account_no, p.effective_from, p.amount AS price, u.kw, u.kw_from, p.days,
       ROUND(p.amount * u.kw * p.days / (y.days * 1.0) + 0.0000001, 2) AS charge
  FROM v_kw_used u
  JOIN cycle y ON y.cycle = u.cycle
  JOIN v_price_cycle p ON p.as_of = u.as_of AND p.cycle = u.cycle AND p.rate_class = 'C' AND p.charge = 'demand';

-- What each account should be charged for each cycle, as the facts stood on each as_of day.
CREATE VIEW v_charge AS
SELECT e.as_of, e.cycle, e.account_no, e.vacant_unit_id, a.rate_class, a.holder_code,
       e.first_day, e.last_day, e.kwh, d.kw, d.kw_from,
       e.energy, COALESCE(d.demand, 0) AS demand, COALESCE(c.customer, 0) AS customer,
       ROUND(e.energy + COALESCE(d.demand, 0) + COALESCE(c.customer, 0), 2) AS total
  FROM (SELECT as_of, cycle, account_no, vacant_unit_id, MIN(first_day) AS first_day, MAX(last_day) AS last_day,
               SUM(kwh) AS kwh, ROUND(SUM(charge), 2) AS energy
          FROM v_energy_line GROUP BY as_of, cycle, account_no, vacant_unit_id) e
  JOIN account a ON a.account_no = e.account_no
  LEFT JOIN (SELECT as_of, cycle, account_no, ROUND(SUM(charge), 2) AS customer
               FROM v_customer_line GROUP BY as_of, cycle, account_no) c
         ON c.as_of = e.as_of AND c.cycle = e.cycle AND c.account_no = e.account_no AND e.vacant_unit_id = 0
  LEFT JOIN (SELECT as_of, cycle, account_no, kw, kw_from, ROUND(SUM(charge), 2) AS demand
               FROM v_demand_line GROUP BY as_of, cycle, account_no, kw, kw_from) d
         ON d.as_of = e.as_of AND d.cycle = e.cycle AND d.account_no = e.account_no;

-- ---- Corrections ----

-- Every bill we sent beside what the facts of each as_of day say, less corrections already sent.
CREATE VIEW v_correction AS
SELECT v.as_of, b.bill_no, b.cycle, b.account_no, v.holder_code, u.label AS unit, b.issued_on,
       b.kwh AS kwh_billed, v.kwh AS kwh_now, b.kw AS kw_billed, v.kw AS kw_now,
       b.energy AS energy_billed, v.energy AS energy_now, b.demand AS demand_billed, v.demand AS demand_now,
       b.customer AS customer_billed, v.customer AS customer_now,
       b.total AS total_billed, v.total AS total_now,
       ROUND(v.total - b.total, 2) AS difference,
       COALESCE(s.sent, 0) AS already_corrected,
       ROUND(v.total - b.total - COALESCE(s.sent, 0), 2) AS still_due
  FROM bill b
  JOIN unit u ON u.unit_id = b.unit_id
  JOIN v_charge v ON v.account_no = b.account_no AND v.cycle = b.cycle
                 AND (v.vacant_unit_id = 0 OR v.vacant_unit_id = b.unit_id)
  LEFT JOIN (SELECT corrects_bill_no, SUM(amount) AS sent FROM correction WHERE sent_on IS NOT NULL GROUP BY corrects_bill_no) s
         ON s.corrects_bill_no = b.bill_no;

-- The next run: the first cycle with no bills in it yet.
CREATE VIEW v_next_cycle AS
SELECT MIN(y.cycle) AS cycle FROM cycle y
 WHERE y.cycle > (SELECT MAX(cycle) FROM bill);

-- One row per account: how much, and where it goes. An account has a next bill if its
-- service ran past the end of the last cycle we billed. The owner's account always does.
CREATE VIEW v_correction_route AS
SELECT t.as_of, t.account_no, t.holder_code, t.billed, t.now, t.still_due, h.back_from_holder,
       CASE WHEN n.account_no IS NULL THEN 0 ELSE 1 END AS has_next_bill,
       CASE WHEN t.still_due = 0 THEN 'nothing due'
            WHEN t.still_due < 0 AND n.account_no IS NOT NULL THEN 'credit on next bill'
            WHEN t.still_due < 0 THEN 'check'
            WHEN h.back_from_holder > 100 THEN 'wait: needs signature'
            WHEN n.account_no IS NOT NULL THEN 'charge on next bill'
            ELSE 'wait: no next bill' END AS route
  FROM (SELECT as_of, account_no, holder_code, ROUND(SUM(total_billed), 2) AS billed, ROUND(SUM(total_now), 2) AS now,
               ROUND(SUM(still_due), 2) AS still_due
          FROM v_correction GROUP BY as_of, account_no, holder_code) t
  JOIN (SELECT as_of, holder_code, SUM(CASE WHEN due > 0 THEN due ELSE 0 END) AS back_from_holder
          FROM (SELECT as_of, holder_code, account_no, ROUND(SUM(still_due), 2) AS due
                  FROM v_correction GROUP BY as_of, holder_code, account_no) z
         GROUP BY as_of, holder_code) h ON h.as_of = t.as_of AND h.holder_code = t.holder_code
  LEFT JOIN (SELECT DISTINCT k.as_of, a.account_no
               FROM as_of k
               CROSS JOIN account a
               LEFT JOIN occupancy o ON o.account_no = a.account_no
                                    AND o.known_on <= k.as_of AND (o.withdrawn_on IS NULL OR o.withdrawn_on > k.as_of)
              WHERE a.pays_for_empty = 1
                 OR (o.occupancy_id IS NOT NULL
                     AND (o.to_date IS NULL OR o.to_date > (SELECT MAX(y.to_date) FROM cycle y JOIN bill b ON b.cycle = y.cycle)))) n
         ON n.as_of = t.as_of AND n.account_no = t.account_no;

-- Facts that touch a bill and that we learned only after it went out.
CREATE VIEW v_late_fact AS
SELECT b.bill_no, 'price' AS fact, p.known_on AS learned_on, s.written_on, s.ref,
       p.charge || ' price ' || p.amount || ' from ' || p.effective_from AS what
  FROM bill b
  JOIN price p  ON p.rate_class = b.rate_class AND p.known_on > b.issued_on AND p.effective_from < b.to_date
  JOIN source s ON s.source_id = p.source_id
 WHERE NOT EXISTS (SELECT 1 FROM price x WHERE x.rate_class = p.rate_class AND x.charge = p.charge
                      AND x.effective_from > p.effective_from AND x.effective_from <= b.from_date)
UNION ALL
SELECT b.bill_no, 'wiring', w.known_on, s.written_on, s.ref,
       'socket ' || k.label || ' feeds ' || u.label || ', not ' || ou.label || ', from ' || w.from_date
  FROM bill b
  JOIN wiring w ON w.known_on > b.issued_on AND w.from_date < b.to_date AND (w.to_date IS NULL OR w.to_date > b.from_date)
  JOIN wiring o ON o.socket_id = w.socket_id AND o.withdrawn_on = w.known_on AND o.unit_id <> w.unit_id
               AND o.from_date < b.to_date AND (o.to_date IS NULL OR o.to_date > b.from_date)
               AND o.from_date <= w.from_date AND (o.to_date IS NULL OR o.to_date > w.from_date)
  JOIN source s ON s.source_id = w.source_id
  JOIN socket k ON k.socket_id = w.socket_id
  JOIN unit u   ON u.unit_id = w.unit_id
  JOIN unit ou  ON ou.unit_id = o.unit_id
 WHERE b.unit_id IN (w.unit_id, o.unit_id)
UNION ALL
SELECT b.bill_no, 'reading', r.known_on, s.written_on, s.ref,
       'read of ' || r.read_date || ' is ' || r.value || ', not ' || o.value
  FROM bill b
  JOIN reading r ON r.known_on > b.issued_on AND r.read_date BETWEEN b.from_date AND b.to_date
  JOIN reading o ON o.reading_id = r.replaces_id
  JOIN source s  ON s.source_id = r.source_id
  JOIN install i ON i.meter_id = r.meter_id AND i.withdrawn_on IS NULL AND i.from_date <= r.read_date AND (i.to_date IS NULL OR i.to_date >= r.read_date)
  JOIN wiring w  ON w.socket_id = i.socket_id AND w.withdrawn_on IS NULL AND w.from_date <= r.read_date AND (w.to_date IS NULL OR w.to_date >= r.read_date)
 WHERE w.unit_id = b.unit_id
UNION ALL
SELECT b.bill_no, 'reading', r.known_on, s.written_on, s.ref,
       'estimate ' || e.value || ' of ' || e.read_date || ' replaced by actual ' || r.value || ' of ' || r.read_date
  FROM bill b
  JOIN reading e ON e.kind = 'estimate' AND e.read_date BETWEEN b.from_date AND b.to_date
  JOIN reading r ON r.meter_id = e.meter_id AND r.kind = 'actual' AND r.withdrawn_on IS NULL AND r.known_on > b.issued_on
                AND r.read_date = (SELECT MIN(x.read_date) FROM reading x WHERE x.meter_id = e.meter_id AND x.kind = 'actual' AND x.withdrawn_on IS NULL AND x.read_date > e.read_date)
  JOIN source s  ON s.source_id = r.source_id
  JOIN install i ON i.meter_id = e.meter_id AND i.withdrawn_on IS NULL AND i.from_date <= e.read_date AND (i.to_date IS NULL OR i.to_date >= e.read_date)
  JOIN wiring w  ON w.socket_id = i.socket_id AND w.withdrawn_on IS NULL AND w.from_date <= e.read_date AND (w.to_date IS NULL OR w.to_date >= e.read_date)
 WHERE w.unit_id = b.unit_id;

-- ---- Questions people ask ----

-- Terry: where is this meter and where has it been. No names. Uses today's facts.
CREATE VIEW v_meter_life AS
SELECT m.meter_id, m.make, m.serial, k.label AS place, i.multiplier, i.from_date, i.from_basis, i.to_date
  FROM install i JOIN meter m ON m.meter_id = i.meter_id JOIN socket k ON k.socket_id = i.socket_id
 WHERE i.withdrawn_on IS NULL
UNION ALL
SELECT m.meter_id, m.make, m.serial, 'not in service', NULL, i.to_date, 'exact',
       (SELECT MIN(x.from_date) FROM install x WHERE x.meter_id = i.meter_id AND x.withdrawn_on IS NULL AND x.from_date >= i.to_date)
  FROM install i JOIN meter m ON m.meter_id = i.meter_id
 WHERE i.withdrawn_on IS NULL AND i.to_date IS NOT NULL
   AND NOT EXISTS (SELECT 1 FROM install x WHERE x.meter_id = i.meter_id AND x.withdrawn_on IS NULL AND x.from_date = i.to_date);

-- Yolanda: one row per socket as things stand today. Account, meter, multiplier, class. No names.
CREATE VIEW v_unit_now AS
SELECT b.site_code, u.label AS unit, u.kind, k.label AS socket, m.make, m.serial, i.multiplier,
       COALESCE(o.account_no, own.account_no) AS account_no,
       CASE WHEN o.account_no IS NULL AND own.account_no IS NOT NULL THEN 'empty' END AS empty,
       COALESCE(a.rate_class, own.rate_class) AS rate_class
  FROM unit u
  JOIN building b ON b.building_id = u.building_id
  JOIN wiring w   ON w.unit_id = u.unit_id AND w.withdrawn_on IS NULL AND w.to_date IS NULL
  JOIN socket k   ON k.socket_id = w.socket_id
  JOIN install i  ON i.socket_id = k.socket_id AND i.withdrawn_on IS NULL AND i.to_date IS NULL
  JOIN meter m    ON m.meter_id = i.meter_id
  LEFT JOIN occupancy o ON o.unit_id = u.unit_id AND o.withdrawn_on IS NULL AND o.to_date IS NULL
  LEFT JOIN account a   ON a.account_no = o.account_no
  LEFT JOIN account own ON own.building_id = u.building_id AND own.pays_for_empty = 1 AND u.kind = 'apartment' AND o.account_no IS NULL;

-- What a meter counted between two dates it was read, by place.
CREATE VIEW v_meter_life_kwh AS
SELECT s.as_of, l.make, l.serial, l.place, l.multiplier, l.from_date, l.from_basis, l.to_date,
       MIN(s.from_date) AS first_read_on, MAX(s.to_date) AS last_read_on,
       SUM(s.counted) AS dial_count, SUM(s.counted * COALESCE(l.multiplier, 1)) AS kwh
  FROM v_meter_life l
  JOIN v_span s ON s.meter_id = l.meter_id AND s.from_date >= l.from_date AND (l.to_date IS NULL OR s.to_date <= l.to_date)
 GROUP BY s.as_of, l.make, l.serial, l.place, l.multiplier, l.from_date, l.from_basis, l.to_date;

-- The service meter against everything directly behind it.
CREATE VIEW v_building_balance AS
SELECT q.as_of, q.cycle, b.name AS building, q.con_ed_kwh, q.our_kwh, q.con_ed_kwh - q.our_kwh AS missing_kwh,
       100.0 * (q.con_ed_kwh - q.our_kwh) / q.con_ed_kwh AS missing_pct
  FROM (SELECT d.as_of, d.cycle, k.building_id,
               SUM(CASE WHEN u.kind = 'service' THEN d.kwh ELSE 0 END) AS con_ed_kwh,
               SUM(CASE WHEN pu.kind = 'service' THEN d.kwh ELSE 0 END) AS our_kwh
          FROM v_socket_day d
          JOIN socket k ON k.socket_id = d.socket_id
          JOIN unit u   ON u.unit_id = d.unit_id
          LEFT JOIN wiring pw ON pw.socket_id = d.behind_socket_id AND pw.withdrawn_on IS NULL
                             AND pw.from_date <= d.day AND (pw.to_date IS NULL OR pw.to_date > d.day)
          LEFT JOIN unit pu ON pu.unit_id = pw.unit_id
         GROUP BY d.as_of, d.cycle, k.building_id) q
  JOIN building b ON b.building_id = q.building_id;

-- Things a person should look at before a run. Empty is good.
CREATE VIEW v_look_at AS
SELECT 'estimate still standing' AS problem, m.make || ' ' || m.serial AS item, r.read_date AS on_day, r.value || '' AS detail
  FROM reading r JOIN meter m ON m.meter_id = r.meter_id
 WHERE r.kind = 'estimate' AND r.withdrawn_on IS NULL
   AND NOT EXISTS (SELECT 1 FROM reading x WHERE x.meter_id = r.meter_id AND x.kind = 'actual' AND x.withdrawn_on IS NULL AND x.read_date > r.read_date)
UNION ALL
SELECT 'meter moved or CTs changed with no reading that day', m.make || ' ' || m.serial, i.from_date, k.label
  FROM install i JOIN meter m ON m.meter_id = i.meter_id JOIN socket k ON k.socket_id = i.socket_id
 WHERE i.withdrawn_on IS NULL AND i.from_basis <> 'year only'
   AND NOT EXISTS (SELECT 1 FROM reading r WHERE r.meter_id = i.meter_id AND r.read_date = i.from_date AND r.withdrawn_on IS NULL)
UNION ALL
SELECT 'counted more than a fifth of the dial between reads', m.make || ' ' || m.serial, s.to_date, s.from_value || ' to ' || s.to_value
  FROM v_span s JOIN meter m ON m.meter_id = s.meter_id
 WHERE s.as_of = (SELECT MAX(as_of) FROM as_of) AND s.counted > m.rolls_over_at / 5
UNION ALL
SELECT 'meter in service but not read on cycle day', m.make || ' ' || m.serial, y.to_date, k.label
  FROM cycle y
  JOIN install i ON i.withdrawn_on IS NULL AND i.from_date <= y.to_date AND (i.to_date IS NULL OR i.to_date > y.to_date)
  JOIN meter m ON m.meter_id = i.meter_id JOIN socket k ON k.socket_id = i.socket_id
 WHERE y.to_date > (SELECT MIN(read_date) FROM reading) AND y.to_date <= (SELECT MAX(as_of) FROM as_of)
   AND NOT EXISTS (SELECT 1 FROM reading r WHERE r.meter_id = i.meter_id AND r.read_date = y.to_date AND r.withdrawn_on IS NULL)
UNION ALL
SELECT 'day with 15-minute data missing', m.make || ' ' || m.serial, d.day, d.intervals || ' intervals'
  FROM daily_use d JOIN meter m ON m.meter_id = d.meter_id
 WHERE d.intervals < 92 OR (d.intervals > 92 AND d.intervals < 96)
UNION ALL
SELECT 'socket with no wiring row', k.label, NULL, NULL
  FROM socket k WHERE NOT EXISTS (SELECT 1 FROM wiring w WHERE w.socket_id = k.socket_id AND w.withdrawn_on IS NULL AND w.to_date IS NULL)
UNION ALL
SELECT 'shop with no account', u.label, NULL, NULL
  FROM unit u WHERE u.kind = 'shop' AND NOT EXISTS (SELECT 1 FROM occupancy o WHERE o.unit_id = u.unit_id AND o.withdrawn_on IS NULL AND o.to_date IS NULL);

-- ================================================= PART 5: CALENDAR AND CYCLES

-- November 2025 (the first cycle loaded) to the January 2033 cycle, which finishes 2032.
INSERT INTO cycle (cycle, from_date, to_date, days)
WITH RECURSIVE m (f) AS (SELECT '2025-10-05' UNION ALL SELECT date(f, '+1 month') FROM m WHERE f < '2032-12-05')
SELECT strftime('%Y-%m', f, '+1 month'), f, date(f, '+1 month'),
       CAST(julianday(f, '+1 month') - julianday(f) AS INTEGER)
  FROM m;

INSERT INTO calendar (day, day_no, cycle)
WITH RECURSIVE d (day, n) AS (SELECT '2025-10-05', 1 UNION ALL SELECT date(day, '+1 day'), n + 1 FROM d WHERE day < '2033-01-04')
SELECT d.day, d.n, y.cycle FROM d JOIN cycle y ON d.day >= y.from_date AND d.day < y.to_date;
