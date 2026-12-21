-- =====================================================================================
-- File:     fleet_model.sql
-- Purpose:  Creates the fleet schema: fleet discount agreements, their tiers, rows and
--           rates, site groups and tier postings, with the nightly feed, the any-day
--           lookup and the renewal list.
-- Author:   Austin Alvarez
-- Date:     2026-11-10
-- Database: ltcapp, PostgreSQL 16. Standard DA-STD-04 rev 7. Rule numbers (R1 to R14) are
--           from fleet_agreement_requirements v1.2.
--
-- Run order: core, then this script, then fleet_load.sql. This script needs btree_gist,
-- which every ltcapp database already has. On a scratch database run
-- CREATE EXTENSION btree_gist; first (DA-STD-04 3.3).
--
-- What to call
--   A  fleet.v_nightly_feed
--   B  fleet.fn_discount_lookup('013881', 103, 'ULSD2', DATE '2026-11-09')
--   C  fleet.v_renewal
--   A and B both read fleet.fn_discount_on(date). The pricing rules are written there and
--   nowhere else.
--
-- DECISIONS
--  1. In force means approved, signed on or before the day, and inside the agreement's
--     dates. The signed-date test matters only when a deal is signed after it starts. The
--     feed could not have carried it before then, so the lookup does not claim it did.
--  2. The no-overlap rule (R1) covers approved agreements only. A draft renewal may overlap
--     the deal it replaces; approving it while they still overlap is refused.
--  3. A discount row with no end_date runs as long as its agreement. Pricing always checks
--     the agreement's dates as well as the row's, so ending an agreement stops its rows
--     with nothing else to update (R12).
--  4. Scope is not a column. site_id filled = one store, site_group_id filled = a group,
--     both empty = every store (DA-STD-04 2.7).
--  5. Rates are one row per tier, so five tiers (R9) is five rows and no change here.
--     Tier 1 is stored with a threshold of 0 so a posting can point at it. Agreements
--     without tiers have no agreement_tier rows.
--  6. A pricing method is a row in discount_type. Its two flags say which amounts its rates
--     carry. A method built from the same two amounts is one new code row. A method with a
--     new kind of amount needs a column on discount_rate, a flag, and a feed field.
--  7. tier_no in A and B is the tier the fleet is on, even when the row carries fewer rates
--     and the price came from a lower one (R10).
--  8. Only the buying account's own open and close dates are tested (R14). If a parent
--     account closes, its agreement still covers its open terminals until it is ended.
--  9. Tiers are posted to the agreement, as in the workbook. A renewal therefore starts on
--     tier 1 until its own first posting (R11).
-- 10. Renewal list: end dates from today (0 days left) through today + 60, both included.
-- 11. The workbook's "Replaces" column is not stored. In all 16 cases it is the same
--     account's previous agreement by date, so it can be worked out (DA-STD-04 2.7).
-- 12. site_group is a working table, not a code table: the desk maintains it, and it has a
--     rank and dated members.
-- 13. Each amount must be under $3.00. The desk thinks in cents, and this refuses 38 typed
--     for 0.38. The smallest figure in the workbook, 3.5 cents, would be caught too.
-- 14. core keeps only today's ownership_code and parent_customer_id. If a store changes
--     hands or an account changes parent, lookups for earlier days use the new value.
-- 15. "Today" is the session's current_date. Set the time zone on the feed job so the date
--     does not turn over early on a server that runs in UTC.
--
-- LEFT TO THE APPLICATION (DA-STD-04 4.1)
--  a. Save a discount row and its rates in one transaction. They are checked together at
--     commit, by trigger, because a half-priced row would reach the pumps.
--  b. Rates are not typed over (R12). End the old row and add a new one. Do not back-date
--     rows, end dates or tier postings: the lookup would stop matching what the feed sent.
--  c. Keep a row's dates inside its agreement's (R12). A row outside them prices nothing.
--  d. Thresholds should rise with tier number, and a row should not carry a rate for a tier
--     its agreement lacks. Such a rate is never reached.
--  e. Ask for a reason when the posted tier is not the one the gallons earned (R11).
--  f. Offer only fleet accounts (customer_type_code FLT). Agreements on others price nothing.
--  g. Billing lookups start at June 1, 2026. Before that there are no postings, so a tiered
--     agreement would come back at tier 1.
--  h. To stop an agreement that has not started, clear its approver and signed date. An end
--     date before the start is refused.
--  i. Group ranks are not dated. Renumbering to fit in a new group is safe. Changing the
--     order of existing groups changes lookups for past days.
-- =====================================================================================

BEGIN;

-- -------------------------------------------------------------------------------------
-- Schema
-- -------------------------------------------------------------------------------------
CREATE SCHEMA fleet;

-- -------------------------------------------------------------------------------------
-- Code tables
-- -------------------------------------------------------------------------------------
CREATE TABLE fleet.discount_type (
    discount_type_code      char(2)      NOT NULL,
    discount_type_name      varchar(40)  NOT NULL,
    uses_retail_minus_flag  char(1)      NOT NULL,
    uses_cost_plus_flag     char(1)      NOT NULL,
    sort_order              smallint     NOT NULL,
    active_flag             char(1)      NOT NULL DEFAULT 'Y'
);

-- -------------------------------------------------------------------------------------
-- Tables
-- -------------------------------------------------------------------------------------
CREATE TABLE fleet.site_group (
    site_group_id     bigint       GENERATED ALWAYS AS IDENTITY,
    site_group_code   varchar(8)   NOT NULL,
    site_group_name   varchar(60)  NOT NULL,
    rank_no           smallint     NOT NULL,
    established_date  date         NOT NULL,
    created_at        timestamptz  NOT NULL DEFAULT now(),
    created_by        varchar(63)  NOT NULL DEFAULT current_user,
    updated_at        timestamptz,
    updated_by        varchar(63)
);

CREATE TABLE fleet.site_group_member (
    site_group_member_id  bigint       GENERATED ALWAYS AS IDENTITY,
    site_group_id         bigint       NOT NULL,
    site_id               bigint       NOT NULL,
    effective_date        date         NOT NULL,
    end_date              date,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            varchar(63)  NOT NULL DEFAULT current_user,
    updated_at            timestamptz,
    updated_by            varchar(63)
);

CREATE TABLE fleet.agreement (
    agreement_id             bigint        GENERATED ALWAYS AS IDENTITY,
    agreement_no             varchar(12)   NOT NULL,
    customer_id              bigint        NOT NULL,
    rep_employee_id          bigint,
    effective_date           date          NOT NULL,
    end_date                 date,
    approved_by_employee_id  bigint,
    signed_date              date,
    note                     varchar(500),
    created_at               timestamptz   NOT NULL DEFAULT now(),
    created_by               varchar(63)   NOT NULL DEFAULT current_user,
    updated_at               timestamptz,
    updated_by               varchar(63)
);

CREATE TABLE fleet.agreement_tier (
    agreement_tier_id  bigint       GENERATED ALWAYS AS IDENTITY,
    agreement_id       bigint       NOT NULL,
    tier_no            smallint     NOT NULL,
    min_gallons        integer      NOT NULL,
    created_at         timestamptz  NOT NULL DEFAULT now(),
    created_by         varchar(63)  NOT NULL DEFAULT current_user,
    updated_at         timestamptz,
    updated_by         varchar(63)
);

CREATE TABLE fleet.tier_posting (
    tier_posting_id        bigint        GENERATED ALWAYS AS IDENTITY,
    agreement_id           bigint        NOT NULL,
    posted_date            date          NOT NULL,
    gallons_month          date          NOT NULL,
    gallons                integer       NOT NULL,
    tier_no                smallint      NOT NULL,
    posted_by_employee_id  bigint        NOT NULL,
    reason                 varchar(500),
    created_at             timestamptz   NOT NULL DEFAULT now(),
    created_by             varchar(63)   NOT NULL DEFAULT current_user,
    updated_at             timestamptz,
    updated_by             varchar(63)
);

CREATE TABLE fleet.discount (
    discount_id           bigint        GENERATED ALWAYS AS IDENTITY,
    agreement_id          bigint        NOT NULL,
    product_id            bigint        NOT NULL,
    site_group_id         bigint,
    site_id               bigint,
    discount_type_code    char(2)       NOT NULL,
    effective_date        date          NOT NULL,
    end_date              date,
    keyed_by_employee_id  bigint        NOT NULL,
    keyed_date            date          NOT NULL,
    note                  varchar(500),
    created_at            timestamptz   NOT NULL DEFAULT now(),
    created_by            varchar(63)   NOT NULL DEFAULT current_user,
    updated_at            timestamptz,
    updated_by            varchar(63)
);

CREATE TABLE fleet.discount_rate (
    discount_rate_id  bigint        GENERATED ALWAYS AS IDENTITY,
    discount_id       bigint        NOT NULL,
    tier_no           smallint      NOT NULL,
    retail_minus      numeric(9,4),
    cost_plus         numeric(9,4),
    created_at        timestamptz   NOT NULL DEFAULT now(),
    created_by        varchar(63)   NOT NULL DEFAULT current_user,
    updated_at        timestamptz,
    updated_by        varchar(63)
);

-- -------------------------------------------------------------------------------------
-- Constraints
-- -------------------------------------------------------------------------------------

-- Primary keys
ALTER TABLE fleet.discount_type     ADD CONSTRAINT discount_type_pk     PRIMARY KEY (discount_type_code);
ALTER TABLE fleet.site_group        ADD CONSTRAINT site_group_pk        PRIMARY KEY (site_group_id);
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_pk PRIMARY KEY (site_group_member_id);
ALTER TABLE fleet.agreement         ADD CONSTRAINT agreement_pk         PRIMARY KEY (agreement_id);
ALTER TABLE fleet.agreement_tier    ADD CONSTRAINT agreement_tier_pk    PRIMARY KEY (agreement_tier_id);
ALTER TABLE fleet.tier_posting      ADD CONSTRAINT tier_posting_pk      PRIMARY KEY (tier_posting_id);
ALTER TABLE fleet.discount          ADD CONSTRAINT discount_pk          PRIMARY KEY (discount_id);
ALTER TABLE fleet.discount_rate     ADD CONSTRAINT discount_rate_pk     PRIMARY KEY (discount_rate_id);

-- Unique
ALTER TABLE fleet.site_group     ADD CONSTRAINT site_group_code_uq         UNIQUE (site_group_code);
-- Deferrable so the desk can renumber groups in one transaction without a temporary rank.
ALTER TABLE fleet.site_group     ADD CONSTRAINT site_group_rank_no_uq      UNIQUE (rank_no) DEFERRABLE INITIALLY IMMEDIATE;
ALTER TABLE fleet.agreement      ADD CONSTRAINT agreement_no_uq            UNIQUE (agreement_no);
ALTER TABLE fleet.agreement_tier ADD CONSTRAINT agreement_tier_tier_no_uq  UNIQUE (agreement_id, tier_no);
ALTER TABLE fleet.agreement_tier ADD CONSTRAINT agreement_tier_min_gallons_uq UNIQUE (agreement_id, min_gallons);
ALTER TABLE fleet.tier_posting   ADD CONSTRAINT tier_posting_posted_date_uq UNIQUE (agreement_id, posted_date);
ALTER TABLE fleet.discount_rate  ADD CONSTRAINT discount_rate_tier_no_uq   UNIQUE (discount_id, tier_no);

-- Foreign keys
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_site_group_fk
    FOREIGN KEY (site_group_id) REFERENCES fleet.site_group (site_group_id);
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_site_fk
    FOREIGN KEY (site_id) REFERENCES core.site (site_id);
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_customer_fk
    FOREIGN KEY (customer_id) REFERENCES core.customer (customer_id);
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_rep_fk
    FOREIGN KEY (rep_employee_id) REFERENCES core.employee (employee_id);
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_approved_by_fk
    FOREIGN KEY (approved_by_employee_id) REFERENCES core.employee (employee_id);
ALTER TABLE fleet.agreement_tier ADD CONSTRAINT agreement_tier_agreement_fk
    FOREIGN KEY (agreement_id) REFERENCES fleet.agreement (agreement_id);
-- Two columns, so a fleet cannot be posted to a tier its agreement does not have.
ALTER TABLE fleet.tier_posting ADD CONSTRAINT tier_posting_agreement_tier_fk
    FOREIGN KEY (agreement_id, tier_no) REFERENCES fleet.agreement_tier (agreement_id, tier_no);
ALTER TABLE fleet.tier_posting ADD CONSTRAINT tier_posting_posted_by_fk
    FOREIGN KEY (posted_by_employee_id) REFERENCES core.employee (employee_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_agreement_fk
    FOREIGN KEY (agreement_id) REFERENCES fleet.agreement (agreement_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_product_fk
    FOREIGN KEY (product_id) REFERENCES core.product (product_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_site_group_fk
    FOREIGN KEY (site_group_id) REFERENCES fleet.site_group (site_group_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_site_fk
    FOREIGN KEY (site_id) REFERENCES core.site (site_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_discount_type_fk
    FOREIGN KEY (discount_type_code) REFERENCES fleet.discount_type (discount_type_code);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_keyed_by_fk
    FOREIGN KEY (keyed_by_employee_id) REFERENCES core.employee (employee_id);
ALTER TABLE fleet.discount_rate ADD CONSTRAINT discount_rate_discount_fk
    FOREIGN KEY (discount_id) REFERENCES fleet.discount (discount_id);

-- Checks
ALTER TABLE fleet.discount_type ADD CONSTRAINT discount_type_flags_ck
    CHECK (uses_retail_minus_flag IN ('Y','N') AND uses_cost_plus_flag IN ('Y','N') AND active_flag IN ('Y','N'));
ALTER TABLE fleet.site_group ADD CONSTRAINT site_group_rank_ck
    CHECK (rank_no >= 1);
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_dates_ck
    CHECK (end_date >= effective_date);
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_dates_ck
    CHECK (end_date >= effective_date);
-- Approver and signed date arrive together or not at all (R3).
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_approval_ck
    CHECK ((approved_by_employee_id IS NULL) = (signed_date IS NULL));
ALTER TABLE fleet.agreement_tier ADD CONSTRAINT agreement_tier_threshold_ck
    CHECK ((tier_no = 1 AND min_gallons = 0) OR (tier_no > 1 AND min_gallons > 0));
ALTER TABLE fleet.tier_posting ADD CONSTRAINT tier_posting_gallons_ck
    CHECK (gallons >= 0);
ALTER TABLE fleet.tier_posting ADD CONSTRAINT tier_posting_gallons_month_ck
    CHECK (EXTRACT(DAY FROM gallons_month) = 1 AND gallons_month < posted_date);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_dates_ck
    CHECK (end_date >= effective_date);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_scope_ck
    CHECK (site_group_id IS NULL OR site_id IS NULL);
ALTER TABLE fleet.discount_rate ADD CONSTRAINT discount_rate_tier_no_ck
    CHECK (tier_no >= 1);
ALTER TABLE fleet.discount_rate ADD CONSTRAINT discount_rate_retail_minus_ck
    CHECK (retail_minus >= 0 AND retail_minus < 3);
ALTER TABLE fleet.discount_rate ADD CONSTRAINT discount_rate_cost_plus_ck
    CHECK (cost_plus >= 0 AND cost_plus < 3);

-- Exclusions
-- R1. Approved agreements only; see decision 2.
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_dates_ex
    EXCLUDE USING gist (customer_id WITH =,
                        daterange(effective_date, end_date, '[]') WITH &&)
    WHERE (approved_by_employee_id IS NOT NULL);
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_dates_ex
    EXCLUDE USING gist (site_group_id WITH =,
                        site_id WITH =,
                        daterange(effective_date, end_date, '[]') WITH &&);
-- One row at a time per agreement, product and location. COALESCE because two nulls never
-- count as equal, which would let two "every store" rows overlap.
ALTER TABLE fleet.discount ADD CONSTRAINT discount_dates_ex
    EXCLUDE USING gist (agreement_id WITH =,
                        product_id WITH =,
                        COALESCE(site_group_id, 0) WITH =,
                        COALESCE(site_id, 0) WITH =,
                        daterange(effective_date, end_date, '[]') WITH &&);

-- -------------------------------------------------------------------------------------
-- Indexes: foreign keys that no index above already leads with
-- -------------------------------------------------------------------------------------
CREATE INDEX site_group_member_site_ix  ON fleet.site_group_member (site_id);
-- agreement_dates_ex leads with customer_id but skips drafts, so it does not cover this.
CREATE INDEX agreement_customer_ix      ON fleet.agreement (customer_id);
CREATE INDEX agreement_rep_ix           ON fleet.agreement (rep_employee_id);
CREATE INDEX agreement_approved_by_ix   ON fleet.agreement (approved_by_employee_id);
CREATE INDEX tier_posting_posted_by_ix  ON fleet.tier_posting (posted_by_employee_id);
CREATE INDEX discount_product_ix        ON fleet.discount (product_id);
CREATE INDEX discount_site_group_ix     ON fleet.discount (site_group_id);
CREATE INDEX discount_site_ix           ON fleet.discount (site_id);
CREATE INDEX discount_discount_type_ix  ON fleet.discount (discount_type_code);
CREATE INDEX discount_keyed_by_ix       ON fleet.discount (keyed_by_employee_id);

-- -------------------------------------------------------------------------------------
-- Code rows
-- -------------------------------------------------------------------------------------
INSERT INTO fleet.discount_type
    (discount_type_code, discount_type_name, uses_retail_minus_flag, uses_cost_plus_flag, sort_order, active_flag)
VALUES
    ('RM', 'Off posted retail',       'Y', 'N', 10, 'Y'),
    ('CP', 'Over cost',               'N', 'Y', 20, 'Y'),
    ('BO', 'Better of the two',       'Y', 'Y', 30, 'Y'),
    ('ND', 'No discount here',        'N', 'N', 40, 'Y');

-- -------------------------------------------------------------------------------------
-- Functions
-- -------------------------------------------------------------------------------------

-- The pricing rules. Everything that needs a fleet's price for a day reads this.
CREATE FUNCTION fleet.fn_discount_on (p_date date)
RETURNS TABLE (
    customer_no    char(6),
    site_no        smallint,
    product_code   varchar(8),
    discount_type  char(2),
    retail_minus   numeric(9,4),
    cost_plus      numeric(9,4),
    agreement_no   varchar(12),
    tier_no        smallint
)
LANGUAGE sql
STABLE
AS $$
    WITH in_force AS (
        -- R1 to R3: at most one per account, guaranteed by agreement_dates_ex.
        SELECT a.agreement_id, a.agreement_no, a.customer_id
        FROM   fleet.agreement a
        WHERE  a.approved_by_employee_id IS NOT NULL
        AND    a.signed_date <= p_date
        AND    a.effective_date <= p_date
        AND    (a.end_date IS NULL OR a.end_date >= p_date)
    ),
    account_agreement AS (
        -- R4: the account's own agreement if it has one in force, otherwise its parent's.
        -- R14: the account is open.
        SELECT c.customer_no,
               COALESCE(own.agreement_id, par.agreement_id) AS agreement_id,
               COALESCE(own.agreement_no, par.agreement_no) AS agreement_no
        FROM   core.customer c
        LEFT JOIN in_force own ON own.customer_id = c.customer_id
        LEFT JOIN in_force par ON par.customer_id = c.parent_customer_id
        WHERE  c.customer_type_code = 'FLT'
        AND    c.opened_date <= p_date
        AND    (c.closed_date IS NULL OR c.closed_date >= p_date)
    ),
    winning_row AS (
        -- R5 to R8: every row that fits the store that day, best one kept. Single store,
        -- then lowest-ranked group, then every store. "No discount here" competes like
        -- any other row.
        SELECT DISTINCT ON (aa.customer_no, s.site_no, p.product_code)
               aa.customer_no, s.site_no, p.product_code,
               d.discount_id, d.discount_type_code, aa.agreement_id, aa.agreement_no
        FROM   account_agreement aa
        JOIN   fleet.discount d ON d.agreement_id = aa.agreement_id
                               AND d.effective_date <= p_date
                               AND (d.end_date IS NULL OR d.end_date >= p_date)
        JOIN   core.product p   ON p.product_id = d.product_id
        -- R13, R14: company stores, open that day.
        JOIN   core.site s      ON s.ownership_code = 'C'
                               AND s.opened_date <= p_date
                               AND (s.closed_date IS NULL OR s.closed_date >= p_date)
                               AND (d.site_id IS NULL OR d.site_id = s.site_id)
        LEFT JOIN fleet.site_group g ON g.site_group_id = d.site_group_id
        -- R7: in the group on the day.
        LEFT JOIN fleet.site_group_member m ON m.site_group_id = d.site_group_id
                               AND m.site_id = s.site_id
                               AND m.effective_date <= p_date
                               AND (m.end_date IS NULL OR m.end_date >= p_date)
        WHERE  d.site_group_id IS NULL OR m.site_group_member_id IS NOT NULL
        ORDER BY aa.customer_no, s.site_no, p.product_code,
                 CASE WHEN d.site_id IS NOT NULL       THEN 1
                      WHEN d.site_group_id IS NOT NULL THEN 2
                      ELSE 3 END,
                 g.rank_no
    )
    SELECT w.customer_no, w.site_no, w.product_code, w.discount_type_code,
           r.retail_minus, r.cost_plus, w.agreement_no, t.tier_no
    FROM   winning_row w
    -- R11: latest posting on or before the day, tier 1 if there is none.
    CROSS JOIN LATERAL (
        SELECT COALESCE((SELECT tp.tier_no
                         FROM   fleet.tier_posting tp
                         WHERE  tp.agreement_id = w.agreement_id
                         AND    tp.posted_date <= p_date
                         ORDER BY tp.posted_date DESC
                         LIMIT 1), 1::smallint) AS tier_no
    ) t
    -- R10: highest rate on the row that does not pass the fleet's tier. Left join because
    -- "no discount here" rows have no rates.
    LEFT JOIN LATERAL (
        SELECT dr.retail_minus, dr.cost_plus
        FROM   fleet.discount_rate dr
        WHERE  dr.discount_id = w.discount_id
        AND    dr.tier_no <= t.tier_no
        ORDER BY dr.tier_no DESC
        LIMIT 1
    ) r ON true
$$;

-- Output B.
CREATE FUNCTION fleet.fn_discount_lookup (
    p_customer_no   text,
    p_site_no       integer,
    p_product_code  text,
    p_date          date
)
RETURNS TABLE (
    customer_no    char(6),
    site_no        smallint,
    product_code   varchar(8),
    discount_type  char(2),
    retail_minus   numeric(9,4),
    cost_plus      numeric(9,4),
    agreement_no   varchar(12),
    tier_no        smallint
)
LANGUAGE sql
STABLE
AS $$
    SELECT f.customer_no, f.site_no, f.product_code, f.discount_type,
           f.retail_minus, f.cost_plus, f.agreement_no, f.tier_no
    FROM   fleet.fn_discount_on(p_date) f
    WHERE  f.customer_no  = p_customer_no
    AND    f.site_no      = p_site_no
    AND    f.product_code = p_product_code
$$;

-- Refuses a discount row whose rates do not fit its type. It spans two tables, and a miss
-- would send the pumps a row with no price on it.
CREATE FUNCTION fleet.fn_check_discount_rates ()
RETURNS trigger
LANGUAGE plpgsql
AS $$
DECLARE
    v_discount_ids  bigint[];
    v_bad           record;
BEGIN
    IF TG_OP <> 'DELETE' THEN
        v_discount_ids := array_append(v_discount_ids, NEW.discount_id);
    END IF;
    IF TG_OP <> 'INSERT' THEN
        v_discount_ids := array_append(v_discount_ids, OLD.discount_id);
    END IF;

    SELECT d.discount_id, dt.discount_type_code, dt.discount_type_name
    INTO   v_bad
    FROM   fleet.discount d
    JOIN   fleet.discount_type dt ON dt.discount_type_code = d.discount_type_code
    WHERE  d.discount_id = ANY (v_discount_ids)
    AND   (   -- a type that uses an amount needs a tier 1 rate
              ((dt.uses_retail_minus_flag = 'Y' OR dt.uses_cost_plus_flag = 'Y')
               AND NOT EXISTS (SELECT 1 FROM fleet.discount_rate r
                               WHERE  r.discount_id = d.discount_id AND r.tier_no = 1))
              -- every rate carries the amounts its type uses and no others
           OR EXISTS (SELECT 1 FROM fleet.discount_rate r
                      WHERE  r.discount_id = d.discount_id
                      AND   (   (r.retail_minus IS NOT NULL) <> (dt.uses_retail_minus_flag = 'Y')
                             OR (r.cost_plus    IS NOT NULL) <> (dt.uses_cost_plus_flag    = 'Y')
                             OR (dt.uses_retail_minus_flag = 'N' AND dt.uses_cost_plus_flag = 'N'))))
    LIMIT 1;

    IF FOUND THEN
        RAISE EXCEPTION 'Discount % is type % (%) and its rates do not fit that type',
              v_bad.discount_id, v_bad.discount_type_code, v_bad.discount_type_name
        USING ERRCODE = 'check_violation',
              HINT = 'RM needs retail_minus, CP needs cost_plus, BO needs both, all starting at tier 1. '
                     'ND has no rates. Save the row and its rates in one transaction.';
    END IF;
    RETURN NULL;
END
$$;

CREATE CONSTRAINT TRIGGER discount_rates_tg
    AFTER INSERT OR UPDATE ON fleet.discount
    DEFERRABLE INITIALLY DEFERRED
    FOR EACH ROW EXECUTE FUNCTION fleet.fn_check_discount_rates();

CREATE CONSTRAINT TRIGGER discount_rate_rates_tg
    AFTER INSERT OR UPDATE OR DELETE ON fleet.discount_rate
    DEFERRABLE INITIALLY DEFERRED
    FOR EACH ROW EXECUTE FUNCTION fleet.fn_check_discount_rates();

-- -------------------------------------------------------------------------------------
-- Views
-- -------------------------------------------------------------------------------------

-- Output A.
CREATE VIEW fleet.v_nightly_feed AS
SELECT f.customer_no, f.site_no, f.product_code, f.discount_type,
       f.retail_minus, f.cost_plus, f.agreement_no, f.tier_no
FROM   fleet.fn_discount_on(current_date) f
WHERE  f.discount_type <> 'ND';

-- Output C.
CREATE VIEW fleet.v_renewal AS
SELECT a.agreement_no,
       c.customer_no,
       c.customer_name,
       e.first_name || ' ' || e.last_name AS rep_name,
       a.end_date,
       a.end_date - current_date AS days_left
FROM   fleet.agreement a
JOIN   core.customer c ON c.customer_id = a.customer_id
LEFT JOIN core.employee e ON e.employee_id = a.rep_employee_id
WHERE  a.approved_by_employee_id IS NOT NULL
AND    a.end_date BETWEEN current_date AND current_date + 60
AND    (c.closed_date IS NULL OR c.closed_date >= current_date)
AND    NOT EXISTS (SELECT 1
                   FROM   fleet.agreement later
                   WHERE  later.customer_id = a.customer_id
                   AND    later.effective_date > a.effective_date);

-- -------------------------------------------------------------------------------------
-- Comments (audit columns exempt, DA-STD-04 6.1)
-- -------------------------------------------------------------------------------------
COMMENT ON SCHEMA fleet IS 'Fleet discount agreements. Feeds the pump controllers and answers billing.';

COMMENT ON TABLE  fleet.discount_type IS 'One row per way a discount row can price a product, including not at all.';
COMMENT ON COLUMN fleet.discount_type.discount_type_code IS 'Code sent in the feed: RM, CP, BO. ND appears in the lookup only.';
COMMENT ON COLUMN fleet.discount_type.discount_type_name IS 'Wording shown on the agreement screen.';
COMMENT ON COLUMN fleet.discount_type.uses_retail_minus_flag IS 'Y if rates of this type must carry retail_minus, N if they must not.';
COMMENT ON COLUMN fleet.discount_type.uses_cost_plus_flag IS 'Y if rates of this type must carry cost_plus, N if they must not.';
COMMENT ON COLUMN fleet.discount_type.sort_order IS 'Position in the drop-down, low to high.';
COMMENT ON COLUMN fleet.discount_type.active_flag IS 'N hides the type from new rows. Existing rows keep pricing.';

COMMENT ON TABLE  fleet.site_group IS 'One row per named set of stores that a discount row can point at.';
COMMENT ON COLUMN fleet.site_group.site_group_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.site_group.site_group_code IS 'Short name the desk uses, such as HOME or I80W.';
COMMENT ON COLUMN fleet.site_group.site_group_name IS 'What the group covers, in words.';
COMMENT ON COLUMN fleet.site_group.rank_no IS 'Decides between two groups that hold the same store. Lower number wins. Not dated.';
COMMENT ON COLUMN fleet.site_group.established_date IS 'Day the desk set the group up. For reference; pricing goes by member dates.';

COMMENT ON TABLE  fleet.site_group_member IS 'One row per unbroken stretch of days a store is in a site group.';
COMMENT ON COLUMN fleet.site_group_member.site_group_member_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.site_group_member.site_group_id IS 'The group.';
COMMENT ON COLUMN fleet.site_group_member.site_id IS 'The store. Franchise stores may be listed for the site map; they never price.';
COMMENT ON COLUMN fleet.site_group_member.effective_date IS 'First day the store counts as in the group.';
COMMENT ON COLUMN fleet.site_group_member.end_date IS 'Last day the store counts as in the group. Null while it is still in.';

COMMENT ON TABLE  fleet.agreement IS 'One row per fleet discount agreement with one account, approved or waiting.';
COMMENT ON COLUMN fleet.agreement.agreement_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.agreement.agreement_no IS 'Number the desk files the deal under, FA-yy-nnn.';
COMMENT ON COLUMN fleet.agreement.customer_id IS 'Account that holds the deal. Its terminals use it when they have none of their own in force.';
COMMENT ON COLUMN fleet.agreement.rep_employee_id IS 'Fleet sales rep. Null for a house account.';
COMMENT ON COLUMN fleet.agreement.effective_date IS 'First day the deal can price.';
COMMENT ON COLUMN fleet.agreement.end_date IS 'Last day the deal can price. Null runs until cancelled; cancelling means filling this in.';
COMMENT ON COLUMN fleet.agreement.approved_by_employee_id IS 'Who approved the deal. Null while it is waiting, and a waiting deal prices nothing.';
COMMENT ON COLUMN fleet.agreement.signed_date IS 'Day the deal was signed. Filled in together with the approver.';
COMMENT ON COLUMN fleet.agreement.note IS 'Desk notes on the deal. Nothing reads this for pricing.';

COMMENT ON TABLE  fleet.agreement_tier IS 'One row per volume tier on a tiered agreement. Agreements without tiers have none.';
COMMENT ON COLUMN fleet.agreement_tier.agreement_tier_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.agreement_tier.agreement_id IS 'The tiered agreement.';
COMMENT ON COLUMN fleet.agreement_tier.tier_no IS 'Tier number, 1 for the lowest volume. No upper limit.';
COMMENT ON COLUMN fleet.agreement_tier.min_gallons IS 'Gallons a month at which the tier is earned. 0 for tier 1.';

COMMENT ON TABLE  fleet.tier_posting IS 'One row per tier the desk posted to a tiered agreement. Holds from posted_date until the next posting.';
COMMENT ON COLUMN fleet.tier_posting.tier_posting_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.tier_posting.agreement_id IS 'The agreement whose tier was posted. Applies to terminals priced from it as well.';
COMMENT ON COLUMN fleet.tier_posting.posted_date IS 'First day the posted tier applies.';
COMMENT ON COLUMN fleet.tier_posting.gallons_month IS 'Month the gallons were bought in, held as the first of that month.';
COMMENT ON COLUMN fleet.tier_posting.gallons IS 'Gallons bought that month by the fleet and its terminals together.';
COMMENT ON COLUMN fleet.tier_posting.tier_no IS 'Tier the desk gave the fleet. May differ from the one the gallons earned.';
COMMENT ON COLUMN fleet.tier_posting.posted_by_employee_id IS 'Who on the desk posted it.';
COMMENT ON COLUMN fleet.tier_posting.reason IS 'Why the fleet was left on a tier its gallons did not earn. Null when the tier was earned.';

COMMENT ON TABLE  fleet.discount IS 'One row per discount line on an agreement: one product, at one store, one site group or every store, for a span of days.';
COMMENT ON COLUMN fleet.discount.discount_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.discount.agreement_id IS 'The agreement the line belongs to.';
COMMENT ON COLUMN fleet.discount.product_id IS 'The one product the line prices.';
COMMENT ON COLUMN fleet.discount.site_group_id IS 'Group the line applies to. Null when it is for one store or every store.';
COMMENT ON COLUMN fleet.discount.site_id IS 'Single store the line applies to. Null when it is for a group. Null with site_group_id also null means every store.';
COMMENT ON COLUMN fleet.discount.discount_type_code IS 'How the line prices. Decides which amounts its rates carry.';
COMMENT ON COLUMN fleet.discount.effective_date IS 'First day the line applies.';
COMMENT ON COLUMN fleet.discount.end_date IS 'Last day the line applies. Null runs as long as the agreement does.';
COMMENT ON COLUMN fleet.discount.keyed_by_employee_id IS 'Who on the desk keyed the line.';
COMMENT ON COLUMN fleet.discount.keyed_date IS 'Day the desk keyed the line.';
COMMENT ON COLUMN fleet.discount.note IS 'Desk notes on the line. Nothing reads this for pricing.';

COMMENT ON TABLE  fleet.discount_rate IS 'One row per tier rate on a discount line. A line can carry fewer rates than its agreement has tiers. "No discount here" lines have none.';
COMMENT ON COLUMN fleet.discount_rate.discount_rate_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.discount_rate.discount_id IS 'The discount line.';
COMMENT ON COLUMN fleet.discount_rate.tier_no IS 'Tier the rate starts at. Holds for higher tiers until a higher rate on the same line. 1 when there are no tiers.';
COMMENT ON COLUMN fleet.discount_rate.retail_minus IS 'Dollars per gallon taken off posted retail. Positive. Null when the type does not use it.';
COMMENT ON COLUMN fleet.discount_rate.cost_plus IS 'Dollars per gallon added to cost (rack plus freight). Positive. Null when the type does not use it.';

COMMENT ON FUNCTION fleet.fn_discount_on (date) IS 'One row per fleet account, store and product with a winning discount row on the given day, including "no discount here" (ND). Holds the pricing rules for the feed and the lookup.';
COMMENT ON FUNCTION fleet.fn_discount_lookup (text, integer, text, date) IS 'One row: what an account got at a store on a product on a day. Type ND means the deal says no discount there; no row means the account had nothing there. For days from June 1, 2026.';
COMMENT ON FUNCTION fleet.fn_check_discount_rates () IS 'Trigger check at commit that a discount line has the rates its type calls for.';

COMMENT ON VIEW   fleet.v_nightly_feed IS 'One row per fleet account, store and product that has a discount today. Read by the pump controller feed.';
COMMENT ON COLUMN fleet.v_nightly_feed.customer_no IS 'Six-digit account number of the buying account, even when the deal is its parent''s.';
COMMENT ON COLUMN fleet.v_nightly_feed.site_no IS 'Store number.';
COMMENT ON COLUMN fleet.v_nightly_feed.product_code IS 'Product code from core.product.';
COMMENT ON COLUMN fleet.v_nightly_feed.discount_type IS 'RM off retail, CP over cost, BO better of the two.';
COMMENT ON COLUMN fleet.v_nightly_feed.retail_minus IS 'Dollars per gallon off posted retail. Null for CP.';
COMMENT ON COLUMN fleet.v_nightly_feed.cost_plus IS 'Dollars per gallon over cost. Null for RM.';
COMMENT ON COLUMN fleet.v_nightly_feed.agreement_no IS 'Agreement the price came from.';
COMMENT ON COLUMN fleet.v_nightly_feed.tier_no IS 'Tier the fleet is on today. 1 when the agreement has no tiers.';

COMMENT ON VIEW   fleet.v_renewal IS 'One row per approved agreement ending within 60 days whose open account has no later agreement on file, approved or not.';
COMMENT ON COLUMN fleet.v_renewal.agreement_no IS 'Agreement that is about to end.';
COMMENT ON COLUMN fleet.v_renewal.customer_no IS 'Six-digit account number.';
COMMENT ON COLUMN fleet.v_renewal.customer_name IS 'Account name.';
COMMENT ON COLUMN fleet.v_renewal.rep_name IS 'Fleet sales rep to call. Null for a house account.';
COMMENT ON COLUMN fleet.v_renewal.end_date IS 'Last day the agreement prices.';
COMMENT ON COLUMN fleet.v_renewal.days_left IS 'Days from today to end_date. 0 when it ends today.';

COMMIT;
