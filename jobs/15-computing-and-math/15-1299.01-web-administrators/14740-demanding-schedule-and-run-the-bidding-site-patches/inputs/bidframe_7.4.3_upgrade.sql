-- BidFrame 7.4.3 schema upgrade for PostgreSQL 13 to 17
-- Gavelworks Software, build 7.4.3.1187, 2026-03-06
-- Run by "bf upgrade:schema". Runs as one transaction.

BEGIN;

-- Section 1: bid identity --------------------------------------------------
ALTER TABLE bids
    ADD COLUMN bid_uuid uuid NOT NULL DEFAULT gen_random_uuid();

-- Section 2: bid channel (web, app, floor, phone, proxy, api) --------------
ALTER TABLE bids
    ADD COLUMN channel smallint NOT NULL DEFAULT 1;
ALTER TABLE bids
    ADD CONSTRAINT bids_channel_ck CHECK (channel BETWEEN 1 AND 6);

-- Section 3: lookup used by the rewritten export filter --------------------
CREATE INDEX bids_lot_amount_idx
    ON bids (lot_id, amount DESC, placed_at);
ALTER TABLE bidders
    ALTER COLUMN phone TYPE varchar(32);          -- was varchar(20)

-- Section 4: closing clock -------------------------------------------------
ALTER TABLE lots RENAME COLUMN close_at TO closes_at;
ALTER TABLE lots ADD COLUMN ledger_sig bytea;
UPDATE schema_version SET version = '7.4.3', applied_at = now();

COMMIT;
