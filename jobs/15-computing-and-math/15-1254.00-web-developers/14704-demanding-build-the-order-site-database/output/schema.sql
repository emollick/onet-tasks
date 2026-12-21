-- Calico Basin Event Rentals: order site database. SQLite 3.45, no extensions.
--
-- Conventions
--   Money is whole cents. *_utc is 'YYYY-MM-DD HH:MM:SS' in UTC. *_local is the
--   clock at the venue, 'YYYY-MM-DD HH:MM'. *_date is a Las Vegas calendar date.
--   Every period is half open: a piece ready at 14:00 can start loading at 14:00.
--
-- The stock rules (revision 6) are enforced by the triggers at the end of this
-- file, not by the pages. They raise sqlite3.IntegrityError.
--
-- The site's connection does not turn foreign keys on, so the triggers also
-- check the references that a page can get wrong.

PRAGMA foreign_keys = OFF;


-- ---------------------------------------------------------------- time zones
-- SQLite has no time zone data of its own. One row per change of offset.
-- To read a venue clock: take the last row with local_from <= the clock time.
--   A time that is skipped in March is read with the winter offset.
--   A time that happens twice in November is read as the first one for a
--   delivery and the second one for a pickup (local_from_late), so that the
--   pieces are never promised an hour too early.
CREATE TABLE tz_offset (
    tz              TEXT    NOT NULL,
    utc_from        TEXT    NOT NULL,
    local_from      TEXT    NOT NULL,
    local_from_late TEXT    NOT NULL,
    offset_min      INTEGER NOT NULL,
    PRIMARY KEY (tz, utc_from)
) STRICT, WITHOUT ROWID;

-- US rule since 2007: second Sunday in March to first Sunday in November, at
-- 02:00. Arizona does not change. If the law changes, change these rows.
INSERT INTO tz_offset
WITH RECURSIVE
    zone(tz, winter, changes) AS (
        VALUES ('America/Los_Angeles', -480, 1),
               ('America/Denver',      -420, 1),
               ('America/Phoenix',     -420, 0)),
    yr(y) AS (SELECT 2015 UNION ALL SELECT y + 1 FROM yr WHERE y < 2060),
    sunday(mar, nov) AS (
        SELECT date(y || '-03-01', 'weekday 0', '+7 days'),
               date(y || '-11-01', 'weekday 0')
        FROM yr)
SELECT tz, '0000-01-01 00:00:00', '0000-01-01 00:00', '0000-01-01 00:00', winter
FROM zone
UNION ALL
SELECT tz, datetime(mar || ' 02:00', (-winter) || ' minutes'),
       mar || ' 03:00', mar || ' 03:00', winter + 60
FROM zone, sunday WHERE changes
UNION ALL
SELECT tz, datetime(nov || ' 02:00', (-winter - 60) || ' minutes'),
       nov || ' 02:00', nov || ' 01:00', winter
FROM zone, sunday WHERE changes;


-- ------------------------------------------------------------ catalog, stock
CREATE TABLE category (
    category   TEXT PRIMARY KEY,
    turn_hours INTEGER NOT NULL CHECK (turn_hours >= 0)
) STRICT;

INSERT INTO category VALUES            -- stock rules, section 1
    ('Chairs', 4), ('Tables', 4), ('Bars', 4),
    ('Lighting', 6), ('Climate', 6),
    ('Lounge', 8),
    ('Staging', 12), ('Dance Floor', 12),
    ('China & Glass', 24), ('Tents', 24), ('Drape', 24),
    ('Linens', 48),
    ('Services', 0);

CREATE TABLE item (
    sku         TEXT PRIMARY KEY,
    name        TEXT    NOT NULL,
    category    TEXT    NOT NULL REFERENCES category,
    kind        TEXT    NOT NULL CHECK (kind IN ('item', 'kit', 'service')),
    active      INTEGER NOT NULL CHECK (active IN (0, 1)),
    rate_cents  INTEGER NOT NULL CHECK (rate_cents >= 0),
    counted_qty INTEGER CHECK (counted_qty >= 0),
    count_date  TEXT    CHECK (count_date IS date(count_date)),
    CHECK ((kind = 'item') = (counted_qty IS NOT NULL)),
    CHECK ((kind = 'item') = (count_date IS NOT NULL))
) STRICT;

-- What is packed in a kit, and from when until when (both days included).
-- A repack closes the old row and adds a new one. Do not overwrite.
CREATE TABLE kit_component (
    kit_sku   TEXT    NOT NULL REFERENCES item,
    part_sku  TEXT    NOT NULL REFERENCES item,
    qty       INTEGER NOT NULL CHECK (qty > 0),
    from_date TEXT    NOT NULL CHECK (from_date IS date(from_date)),
    to_date   TEXT    NOT NULL DEFAULT '9999-12-31' CHECK (to_date IS date(to_date)),
    PRIMARY KEY (kit_sku, part_sku, from_date),
    CHECK (to_date >= from_date),
    CHECK (kit_sku <> part_sku)
) STRICT, WITHOUT ROWID;

-- The shop's log. ON ORDER is kept for reference and never counts as stock.
CREATE TABLE stock_log (
    log_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    ref       TEXT,                    -- SL- number from the shop's sheet
    log_date  TEXT    NOT NULL CHECK (log_date IS date(log_date)),
    sku       TEXT    NOT NULL REFERENCES item,
    kind      TEXT    NOT NULL CHECK (kind IN
                  ('RECEIVED', 'WRITE-OFF', 'SOLD', 'REPAIR', 'ON ORDER')),
    qty       INTEGER NOT NULL CHECK (qty > 0),
    back_date TEXT    CHECK (back_date IS date(back_date)),  -- NULL: not back
    note      TEXT    NOT NULL DEFAULT '',
    CHECK (back_date IS NULL OR kind = 'REPAIR'),
    CHECK (back_date IS NULL OR back_date >= log_date)
) STRICT;
CREATE INDEX stock_log_sku ON stock_log (sku, kind);


-- --------------------------------------------------------- venues, customers
CREATE TABLE venue (
    venue_id  INTEGER PRIMARY KEY,
    name      TEXT    NOT NULL,
    street    TEXT    NOT NULL DEFAULT '',
    city      TEXT    NOT NULL DEFAULT '',
    state     TEXT    NOT NULL DEFAULT '',
    zip       TEXT    NOT NULL DEFAULT '',
    tz        TEXT    NOT NULL CHECK (tz IN
                  ('America/Los_Angeles', 'America/Denver', 'America/Phoenix')),
    drive_min INTEGER NOT NULL CHECK (drive_min >= 0),       -- one way
    notes     TEXT    NOT NULL DEFAULT ''
) STRICT;

-- A login is a person. One per email, whatever the capitals.
-- Passwords are argon2id only. The old MD5 values were not brought over, so
-- every login starts as 'reset' with no password.
CREATE TABLE login (
    login_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    email         TEXT    NOT NULL UNIQUE
                  CHECK (email = lower(trim(email)) AND email LIKE '%_@_%'),
    password_hash TEXT    CHECK (password_hash LIKE '$argon2id$%'),
    login_state   TEXT    NOT NULL DEFAULT 'reset'
                  CHECK (login_state IN ('active', 'reset', 'locked')),
    mail_ok       INTEGER NOT NULL DEFAULT 0 CHECK (mail_ok IN (0, 1)),
    CHECK (login_state <> 'active' OR password_hash IS NOT NULL)
) STRICT;

-- An account is a company we bill. Several accounts can share one login.
CREATE TABLE account (
    cust_no       INTEGER PRIMARY KEY AUTOINCREMENT,
    login_id      INTEGER REFERENCES login,
    company       TEXT NOT NULL,
    phone         TEXT NOT NULL DEFAULT '',
    terms         TEXT NOT NULL,
    tax_exempt_no TEXT,
    notes         TEXT NOT NULL DEFAULT ''
) STRICT;
CREATE INDEX account_login ON account (login_id);

-- Every customer number the old system ever gave out, as it was signed up, and
-- the account it belongs to now. Look here when paperwork quotes an old number.
CREATE TABLE old_customer (
    cust_no       INTEGER PRIMARY KEY,
    account_no    INTEGER NOT NULL REFERENCES account (cust_no),
    company       TEXT NOT NULL,
    email         TEXT NOT NULL,
    phone         TEXT NOT NULL,
    terms         TEXT NOT NULL,
    tax_exempt_no TEXT NOT NULL,
    mail_ok       TEXT NOT NULL,
    notes         TEXT NOT NULL
) STRICT;
CREATE INDEX old_customer_account ON old_customer (account_no);


-- -------------------------------------------------------------------- orders
CREATE TABLE orders (
    order_no       INTEGER PRIMARY KEY AUTOINCREMENT,
    cust_no        INTEGER NOT NULL REFERENCES account,
    venue_id       INTEGER NOT NULL REFERENCES venue,
    status         TEXT    NOT NULL DEFAULT 'quote' CHECK (status IN
                     ('quote', 'hold', 'confirmed', 'out', 'returned', 'cancelled')),
    hold_until_utc TEXT    CHECK (hold_until_utc IS datetime(hold_until_utc)),
    deliver_local  TEXT    NOT NULL
                     CHECK (deliver_local IS strftime('%Y-%m-%d %H:%M', deliver_local)),
    pickup_local   TEXT    NOT NULL
                     CHECK (pickup_local IS strftime('%Y-%m-%d %H:%M', pickup_local)),
    created_utc    TEXT    NOT NULL           -- when the job was first entered
                     CHECK (created_utc IS datetime(created_utc)),
    discount_cents INTEGER NOT NULL DEFAULT 0,
    delivery_cents INTEGER NOT NULL DEFAULT 0,
    tax_cents      INTEGER NOT NULL DEFAULT 0,
    -- Only the loader uses this: the difference, if any, between the total the
    -- old system billed and what its lines add up to. Normally 0.
    adjust_cents   INTEGER NOT NULL DEFAULT 0,
    notes          TEXT    NOT NULL DEFAULT '',
    old_version    TEXT    NOT NULL DEFAULT '', -- letter this job came from
    CHECK (pickup_local > deliver_local),
    CHECK ((status = 'hold') = (hold_until_utc IS NOT NULL))
) STRICT;
CREATE INDEX orders_cust   ON orders (cust_no, deliver_local);
CREATE INDEX orders_status ON orders (status, deliver_local);

-- The price agreed for a line is priced_total_cents for priced_qty pieces. The
-- total is always worked out from those two, so changing a quantity and
-- changing it back gives the same cents, and 0 can be undone.
CREATE TABLE order_line (
    line_id            INTEGER PRIMARY KEY AUTOINCREMENT,
    order_no           INTEGER NOT NULL REFERENCES orders,
    sku                TEXT    NOT NULL REFERENCES item,
    qty                INTEGER NOT NULL CHECK (qty >= 0),
    rate_cents         INTEGER NOT NULL CHECK (rate_cents >= 0),
    priced_qty         INTEGER NOT NULL CHECK (priced_qty >= 0),
    priced_total_cents INTEGER NOT NULL CHECK (priced_total_cents >= 0),
    line_total_cents   INTEGER NOT NULL GENERATED ALWAYS AS (
        CASE WHEN priced_qty = 0 THEN qty * rate_cents
             ELSE (2 * priced_total_cents * qty + priced_qty) / (2 * priced_qty)
        END) STORED,
    note               TEXT    NOT NULL DEFAULT ''
) STRICT;
CREATE INDEX order_line_order ON order_line (order_no);

-- Everything that takes pieces off the shelf, piece by piece, and for how long:
-- order lines and repairs. Kits are opened into their parts as packed on the
-- day the job was first entered. Written by triggers only. shelf_check is empty
-- when it is right.
CREATE TABLE off_shelf (
    line_id   INTEGER REFERENCES order_line,            -- an order line
    log_id    INTEGER UNIQUE REFERENCES stock_log,      -- or a repair
    order_no  INTEGER REFERENCES orders,
    sku       TEXT    NOT NULL REFERENCES item,
    each_qty  INTEGER NOT NULL CHECK (each_qty > 0),    -- pieces per unit
    qty       INTEGER NOT NULL CHECK (qty >= 0),        -- each_qty x line qty
    off_utc   TEXT    NOT NULL,                         -- loading starts
    ready_utc TEXT    NOT NULL,                         -- turn time is over
    UNIQUE (line_id, sku),
    CHECK ((line_id IS NULL) <> (log_id IS NULL)),
    CHECK ((line_id IS NULL) = (order_no IS NULL))
) STRICT;
CREATE INDEX off_shelf_sku   ON off_shelf (sku, ready_utc);
CREATE INDEX off_shelf_order ON off_shelf (order_no);
CREATE INDEX off_shelf_ready ON off_shelf (ready_utc);

-- Every change made after the job was entered. The old system kept a copy of
-- the whole order for this.
CREATE TABLE order_change (
    change_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    at_utc     TEXT    NOT NULL DEFAULT (datetime('now')),
    order_no   INTEGER NOT NULL,
    line_id    INTEGER,
    what       TEXT    NOT NULL,
    old_value  TEXT,
    new_value  TEXT
) STRICT;
CREATE INDEX order_change_order ON order_change (order_no);


-- ------------------------------------------------- history from the old system
-- Every version of every order, and every line, as exported. Card numbers are
-- taken out of the notes. fate says what became of each row.
CREATE TABLE old_order (
    old_order_no TEXT PRIMARY KEY,              -- with the letter
    order_no     INTEGER,
    version      TEXT NOT NULL,
    fate         TEXT NOT NULL,
    cust_no TEXT, venue_id TEXT, status TEXT, created TEXT, hold_until TEXT,
    deliver TEXT, pickup TEXT, bill_days TEXT, subtotal TEXT, discount TEXT,
    delivery_fee TEXT, tax TEXT, total TEXT, notes TEXT
) STRICT;
CREATE INDEX old_order_no ON old_order (order_no);

CREATE TABLE old_order_line (
    old_row      INTEGER PRIMARY KEY,           -- row in order_lines.csv
    line_id      TEXT,
    old_order_no TEXT,
    fate         TEXT NOT NULL,
    sku TEXT, qty TEXT, rate TEXT, line_total TEXT, line_note TEXT
) STRICT;
CREATE INDEX old_order_line_order ON old_order_line (old_order_no);

-- One row for each thing the loader changed, merged, set aside or left out.
CREATE TABLE load_issue (
    issue_id    INTEGER PRIMARY KEY,
    needs_check INTEGER NOT NULL CHECK (needs_check IN (0, 1)),
    action      TEXT NOT NULL CHECK (action IN
                    ('changed', 'merged', 'set aside', 'left out', 'kept, look at')),
    reason      TEXT NOT NULL,
    source_file TEXT NOT NULL,
    record      TEXT NOT NULL,
    detail      TEXT NOT NULL
) STRICT;


-- --------------------------------------------------------------------- views
CREATE VIEW clock AS SELECT datetime('now') AS now_utc;

-- Counted, plus what came in after the count, less what was written off or sold.
CREATE VIEW on_hand AS
SELECT i.sku,
       i.counted_qty + coalesce((
           SELECT sum(CASE g.kind WHEN 'RECEIVED' THEN g.qty ELSE -g.qty END)
           FROM stock_log g
           WHERE g.sku = i.sku
             AND g.kind IN ('RECEIVED', 'WRITE-OFF', 'SOLD')
             AND g.log_date > i.count_date), 0) AS qty
FROM item i
WHERE i.kind = 'item';

-- Kits opened all the way down, with the days each packing was good for.
CREATE VIEW kit_part AS
WITH RECURSIVE opened(kit_sku, part_sku, qty, from_date, to_date, depth) AS (
    SELECT kit_sku, part_sku, qty, from_date, to_date, 1 FROM kit_component
    UNION ALL
    SELECT o.kit_sku, c.part_sku, o.qty * c.qty,
           max(o.from_date, c.from_date), min(o.to_date, c.to_date), o.depth + 1
    FROM opened o
    JOIN kit_component c ON c.kit_sku = o.part_sku
    WHERE max(o.from_date, c.from_date) <= min(o.to_date, c.to_date)
      AND o.depth < 8)
SELECT o.kit_sku, o.part_sku, o.qty, o.from_date, o.to_date
FROM opened o
JOIN item i ON i.sku = o.part_sku AND i.kind = 'item';

-- Two hours to load, the drive out, the drive back. Turn time is added later
-- because it depends on the piece.
CREATE VIEW order_time AS
SELECT o.order_no,
       datetime(o.deliver_local, (-v.drive_min - 120 - (
           SELECT z.offset_min FROM tz_offset z
           WHERE z.tz = v.tz AND z.local_from <= o.deliver_local
           ORDER BY z.utc_from DESC LIMIT 1)) || ' minutes') AS load_utc,
       datetime(o.pickup_local, (v.drive_min - (
           SELECT z.offset_min FROM tz_offset z
           WHERE z.tz = v.tz AND z.local_from_late <= o.pickup_local
           ORDER BY z.utc_from DESC LIMIT 1)) || ' minutes') AS back_utc,
       date(o.created_utc, (
           SELECT z.offset_min FROM tz_offset z
           WHERE z.tz = 'America/Los_Angeles' AND z.utc_from <= o.created_utc
           ORDER BY z.utc_from DESC LIMIT 1) || ' minutes') AS entered_date
FROM orders o
JOIN venue v ON v.venue_id = o.venue_id;

-- What off_shelf should hold for a line.
CREATE VIEW line_need AS
WITH part(line_id, sku, each_qty) AS (
    SELECT l.line_id, l.sku, 1
    FROM order_line l JOIN item i ON i.sku = l.sku AND i.kind = 'item'
    UNION ALL
    SELECT l.line_id, k.part_sku, sum(k.qty)
    FROM order_line l
    JOIN order_time t ON t.order_no = l.order_no
    JOIN kit_part k   ON k.kit_sku = l.sku
                     AND t.entered_date BETWEEN k.from_date AND k.to_date
    GROUP BY l.line_id, k.part_sku)
SELECT p.line_id, p.sku, l.order_no, p.each_qty, p.each_qty * l.qty AS qty,
       t.load_utc AS off_utc,
       datetime(t.back_utc, c.turn_hours || ' hours') AS ready_utc
FROM part p
JOIN order_line l ON l.line_id = p.line_id
JOIN order_time t ON t.order_no = l.order_no
JOIN item i       ON i.sku = p.sku
JOIN category c   ON c.category = i.category;

-- What off_shelf should hold for a repair: from the start of the day the pieces
-- went out to the start of the day they come back. No date back means not back.
CREATE VIEW repair_need AS
SELECT g.log_id, g.sku, g.qty,
       datetime(g.log_date, (
           SELECT -z.offset_min FROM tz_offset z
           WHERE z.tz = 'America/Los_Angeles' AND z.local_from <= g.log_date || ' 00:00'
           ORDER BY z.utc_from DESC LIMIT 1) || ' minutes') AS off_utc,
       coalesce(datetime(g.back_date, (
           SELECT -z.offset_min FROM tz_offset z
           WHERE z.tz = 'America/Los_Angeles' AND z.local_from <= g.back_date || ' 00:00'
           ORDER BY z.utc_from DESC LIMIT 1) || ' minutes'), '9999-12-31 00:00:00') AS ready_utc
FROM stock_log g
WHERE g.kind = 'REPAIR';

CREATE VIEW shelf_check AS
WITH right_now AS (
    SELECT line_id, NULL AS log_id, order_no, sku, each_qty, qty, off_utc, ready_utc
    FROM line_need
    UNION ALL
    SELECT NULL, log_id, NULL, sku, 1, qty, off_utc, ready_utc FROM repair_need)
SELECT 'not in off_shelf' AS problem, *
FROM (SELECT * FROM right_now EXCEPT SELECT * FROM off_shelf)
UNION ALL
SELECT 'should not be in off_shelf', *
FROM (SELECT * FROM off_shelf EXCEPT SELECT * FROM right_now);

-- The part of off_shelf that counts. until_utc is set for holds only: a row
-- counts while until_utc IS NULL OR until_utc > the moment you ask about.
-- A returned job is still here because its turn time may not be over.
CREATE VIEW in_use AS
SELECT s.sku, s.qty, s.off_utc, s.ready_utc, s.order_no, o.hold_until_utc AS until_utc
FROM off_shelf s
LEFT JOIN orders o ON o.order_no = s.order_no
WHERE s.qty > 0
  AND (s.order_no IS NULL OR o.status IN ('confirmed', 'out', 'returned', 'hold'));

CREATE VIEW in_use_now AS
SELECT sku, qty, off_utc, ready_utc, order_no
FROM in_use
WHERE until_utc IS NULL OR until_utc > (SELECT now_utc FROM clock);

-- Jobs that hold stock at this moment (stock rules, section 3).
CREATE VIEW job_holding AS
SELECT order_no FROM orders
WHERE status IN ('confirmed', 'out', 'returned')
   OR (status = 'hold' AND hold_until_utc > (SELECT now_utc FROM clock));

CREATE VIEW order_total AS
SELECT o.order_no,
       coalesce((SELECT sum(l.line_total_cents) FROM order_line l
                 WHERE l.order_no = o.order_no), 0)
       - o.discount_cents + o.delivery_cents + o.tax_cents + o.adjust_cents
       AS total_cents
FROM orders o;


-- ------------------------------------------------------------ triggers: stock
-- Refuse anything that puts more off the shelf than we have, by any route.
-- Never refuse a change that gives pieces back or leaves the load the same.
-- Repairs and write-offs are never refused.

-- The one place where the rule is written. Nothing is stored here: putting a
-- row in asks "may this job have this many of this piece, from off_utc to
-- ready_utc?" and fails if not. old_off_utc to old_ready_utc is the time for
-- which the job already had at least that many. It is not asked about again,
-- even if it is short. The two are equal if the job had nothing.
CREATE VIEW stock_check AS
SELECT NULL AS order_no, NULL AS sku, NULL AS qty, NULL AS off_utc, NULL AS ready_utc,
       NULL AS old_off_utc, NULL AS old_ready_utc
WHERE 0;

-- The number in use only goes up when something leaves, so it is enough to look
-- at the moment this job starts to load, the moment its old time ends, and each
-- moment in between when another job or a repair leaves.
CREATE TRIGGER stock_checked INSTEAD OF INSERT ON stock_check
BEGIN
    SELECT RAISE(ABORT, 'not enough stock')
    FROM (SELECT NEW.off_utc AS at_utc
          UNION
          SELECT NEW.old_ready_utc
          UNION
          SELECT p.off_utc FROM in_use_now p
          WHERE p.sku = NEW.sku AND p.ready_utc > NEW.off_utc
            AND p.off_utc > NEW.off_utc AND p.off_utc < NEW.ready_utc
            AND p.order_no IS NOT NEW.order_no) m
    WHERE m.at_utc >= NEW.off_utc AND m.at_utc < NEW.ready_utc
      AND NOT (m.at_utc >= NEW.old_off_utc AND m.at_utc < NEW.old_ready_utc)
      AND (SELECT h.qty FROM on_hand h WHERE h.sku = NEW.sku)
          < NEW.qty + coalesce((
              SELECT sum(u.qty) FROM in_use_now u
              WHERE u.sku = NEW.sku AND u.order_no IS NOT NEW.order_no
                AND u.off_utc <= m.at_utc AND u.ready_utc > m.at_utc), 0);
END;

CREATE TRIGGER line_added AFTER INSERT ON order_line
BEGIN
    SELECT RAISE(ABORT, 'no such order')
    WHERE NOT EXISTS (SELECT 1 FROM orders WHERE order_no = NEW.order_no);
    SELECT RAISE(ABORT, 'no such item, or we no longer rent it')
    WHERE NOT EXISTS (SELECT 1 FROM item WHERE sku = NEW.sku AND active = 1);

    INSERT INTO off_shelf (line_id, order_no, sku, each_qty, qty, off_utc, ready_utc)
    SELECT line_id, order_no, sku, each_qty, qty, off_utc, ready_utc
    FROM line_need WHERE line_id = NEW.line_id;

    SELECT RAISE(ABORT, 'kit has no parts listed for the day this job was entered')
    WHERE (SELECT kind FROM item WHERE sku = NEW.sku) <> 'service'
      AND NOT EXISTS (SELECT 1 FROM off_shelf WHERE line_id = NEW.line_id);

    INSERT INTO stock_check
    SELECT s.order_no, s.sku, sum(s.qty), s.off_utc, s.ready_utc, s.off_utc, s.off_utc
    FROM off_shelf s
    WHERE NEW.qty > 0
      AND EXISTS (SELECT 1 FROM job_holding WHERE order_no = NEW.order_no)
      AND s.order_no = NEW.order_no
      AND s.sku IN (SELECT sku FROM off_shelf WHERE line_id = NEW.line_id)
    GROUP BY s.sku;

    INSERT INTO order_change (order_no, line_id, what, new_value)
    VALUES (NEW.order_no, NEW.line_id, 'line added', NEW.qty || ' x ' || NEW.sku);
END;

CREATE TRIGGER line_qty_changed AFTER UPDATE OF qty ON order_line
WHEN NEW.qty <> OLD.qty
BEGIN
    UPDATE off_shelf SET qty = each_qty * NEW.qty WHERE line_id = NEW.line_id;

    INSERT INTO stock_check
    SELECT s.order_no, s.sku, sum(s.qty), s.off_utc, s.ready_utc, s.off_utc, s.off_utc
    FROM off_shelf s
    WHERE NEW.qty > OLD.qty
      AND EXISTS (SELECT 1 FROM job_holding WHERE order_no = NEW.order_no)
      AND s.order_no = NEW.order_no
      AND s.sku IN (SELECT sku FROM off_shelf WHERE line_id = NEW.line_id)
    GROUP BY s.sku;

    INSERT INTO order_change (order_no, line_id, what, old_value, new_value)
    VALUES (NEW.order_no, NEW.line_id, 'qty', OLD.qty, NEW.qty);
END;

-- New dates, a new venue, or a quote or hold that turns into a job. A hold that
-- has run out held nothing, so confirming or extending it is asked in full.
CREATE TRIGGER order_changed
AFTER UPDATE OF status, hold_until_utc, deliver_local, pickup_local, venue_id ON orders
BEGIN
    SELECT RAISE(ABORT, 'no such venue, or a date that cannot be read')
    WHERE NOT EXISTS (SELECT 1 FROM order_time
                      WHERE order_no = NEW.order_no
                        AND load_utc IS NOT NULL AND back_utc IS NOT NULL);

    -- off_shelf still has the old times at this point.
    INSERT INTO stock_check
    SELECT s.order_no, s.sku, sum(s.qty),
           t.load_utc, datetime(t.back_utc, c.turn_hours || ' hours'),
           s.off_utc,
           CASE WHEN OLD.status IN ('confirmed', 'out', 'returned')
                  OR (OLD.status = 'hold'
                      AND OLD.hold_until_utc > (SELECT now_utc FROM clock))
                THEN s.ready_utc ELSE s.off_utc END
    FROM off_shelf s
    JOIN order_time t ON t.order_no = s.order_no
    JOIN item i       ON i.sku = s.sku
    JOIN category c   ON c.category = i.category
    WHERE s.order_no = NEW.order_no AND s.qty > 0
      AND EXISTS (SELECT 1 FROM job_holding WHERE order_no = NEW.order_no)
    GROUP BY s.sku;

    UPDATE off_shelf
    SET off_utc   = (SELECT load_utc FROM order_time WHERE order_no = NEW.order_no),
        ready_utc = (SELECT datetime(t.back_utc, c.turn_hours || ' hours')
                     FROM order_time t
                     JOIN item i     ON i.sku = off_shelf.sku
                     JOIN category c ON c.category = i.category
                     WHERE t.order_no = NEW.order_no)
    WHERE order_no = NEW.order_no
      AND (NEW.deliver_local <> OLD.deliver_local
           OR NEW.pickup_local <> OLD.pickup_local
           OR NEW.venue_id <> OLD.venue_id);

    INSERT INTO order_change (order_no, what, old_value, new_value)
    SELECT NEW.order_no, 'status', OLD.status, NEW.status
    WHERE OLD.status <> NEW.status
    UNION ALL
    SELECT NEW.order_no, 'hold_until_utc', OLD.hold_until_utc, NEW.hold_until_utc
    WHERE OLD.hold_until_utc IS NOT NEW.hold_until_utc
    UNION ALL
    SELECT NEW.order_no, 'deliver_local', OLD.deliver_local, NEW.deliver_local
    WHERE OLD.deliver_local <> NEW.deliver_local
    UNION ALL
    SELECT NEW.order_no, 'pickup_local', OLD.pickup_local, NEW.pickup_local
    WHERE OLD.pickup_local <> NEW.pickup_local
    UNION ALL
    SELECT NEW.order_no, 'venue_id', OLD.venue_id, NEW.venue_id
    WHERE OLD.venue_id <> NEW.venue_id;
END;

-- Repairs go on the shelf table as soon as they are logged, put right or ended.
CREATE TRIGGER repair_logged AFTER INSERT ON stock_log WHEN NEW.kind = 'REPAIR'
BEGIN
    INSERT INTO off_shelf (log_id, sku, each_qty, qty, off_utc, ready_utc)
    SELECT log_id, sku, 1, qty, off_utc, ready_utc
    FROM repair_need WHERE log_id = NEW.log_id;
END;

CREATE TRIGGER repair_changed AFTER UPDATE ON stock_log
BEGIN
    DELETE FROM off_shelf WHERE log_id = OLD.log_id;
    INSERT INTO off_shelf (log_id, sku, each_qty, qty, off_utc, ready_utc)
    SELECT log_id, sku, 1, qty, off_utc, ready_utc
    FROM repair_need WHERE log_id = NEW.log_id;
END;

CREATE TRIGGER stock_log_kept BEFORE DELETE ON stock_log
BEGIN
    SELECT RAISE(ABORT, 'stock log entries are put right, not deleted');
END;

-- -------------------------------------------------------- triggers: integrity
CREATE TRIGGER order_added AFTER INSERT ON orders
BEGIN
    SELECT RAISE(ABORT, 'no such customer')
    WHERE NOT EXISTS (SELECT 1 FROM account WHERE cust_no = NEW.cust_no);
    SELECT RAISE(ABORT, 'no such venue, or a date that cannot be read')
    WHERE NOT EXISTS (SELECT 1 FROM order_time
                      WHERE order_no = NEW.order_no
                        AND load_utc IS NOT NULL AND back_utc IS NOT NULL);
END;

CREATE TRIGGER order_customer_changed AFTER UPDATE OF cust_no ON orders
WHEN NEW.cust_no <> OLD.cust_no
BEGIN
    SELECT RAISE(ABORT, 'no such customer')
    WHERE NOT EXISTS (SELECT 1 FROM account WHERE cust_no = NEW.cust_no);
    INSERT INTO order_change (order_no, what, old_value, new_value)
    VALUES (NEW.order_no, 'cust_no', OLD.cust_no, NEW.cust_no);
END;

CREATE TRIGGER order_fixed BEFORE UPDATE OF order_no, created_utc ON orders
WHEN NEW.order_no <> OLD.order_no OR NEW.created_utc <> OLD.created_utc
BEGIN
    SELECT RAISE(ABORT, 'the order number and the day it was entered do not change');
END;

CREATE TRIGGER line_fixed BEFORE UPDATE OF line_id, order_no, sku ON order_line
WHEN NEW.line_id <> OLD.line_id OR NEW.order_no <> OLD.order_no OR NEW.sku <> OLD.sku
BEGIN
    SELECT RAISE(ABORT, 'set the line to 0 and add a new one');
END;

CREATE TRIGGER order_kept BEFORE DELETE ON orders
BEGIN
    SELECT RAISE(ABORT, 'orders are cancelled, not deleted');
END;

CREATE TRIGGER line_kept BEFORE DELETE ON order_line
BEGIN
    SELECT RAISE(ABORT, 'lines are set to 0, not deleted');
END;

CREATE TRIGGER stock_logged BEFORE INSERT ON stock_log
BEGIN
    SELECT RAISE(ABORT, 'no such rental piece')
    WHERE NOT EXISTS (SELECT 1 FROM item WHERE sku = NEW.sku AND kind = 'item');
END;
