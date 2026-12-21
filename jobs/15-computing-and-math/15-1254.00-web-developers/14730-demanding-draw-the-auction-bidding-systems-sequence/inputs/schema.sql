-- Rostrum 4.6 schema, sale-day tables only.
-- pg_dump --schema-only, trimmed by hand. T. Wood, 8 June 2026
-- PostgreSQL 16, default_transaction_isolation = 'read committed'

CREATE TABLE lots (
    id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sale_id        text          NOT NULL,
    lot_no         integer       NOT NULL,
    title          text          NOT NULL,
    status         text          NOT NULL DEFAULT 'waiting'
                   CHECK (status IN ('waiting', 'open', 'sold', 'passed')),
    current_amount numeric(10,2) NOT NULL DEFAULT 0,
    leader_source  text          CHECK (leader_source IN ('floor', 'web', 'exchange')),
    leader_ref     text,
    leader_bidder  text,
    opened_at      timestamptz,
    hammer_at      timestamptz,
    updated_at     timestamptz   NOT NULL DEFAULT now(),
    UNIQUE (sale_id, lot_no)
);

CREATE TABLE bids (
    id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    lot_id     bigint        NOT NULL REFERENCES lots (id),
    source     text          NOT NULL CHECK (source IN ('floor', 'web', 'exchange')),
    bid_ref    text,
    bidder     text          NOT NULL,
    amount     numeric(10,2) NOT NULL,
    voided     boolean       NOT NULL DEFAULT false,
    created_at timestamptz   NOT NULL DEFAULT now()
);
CREATE INDEX bids_lot_idx ON bids (lot_id, id);
CREATE INDEX bids_ref_idx ON bids (bid_ref);

CREATE TABLE connect_bidders (
    sale_id      text        NOT NULL,
    bidder       text        NOT NULL,
    display_name text,
    approved_at  timestamptz NOT NULL,
    PRIMARY KEY (sale_id, bidder)
);

-- Bidding steps as printed in the Terms of Sale, paragraph 6.
CREATE FUNCTION next_bid(cur numeric) RETURNS numeric LANGUAGE sql IMMUTABLE AS $$
  SELECT cur + CASE
    WHEN cur <   100 THEN   10
    WHEN cur <   500 THEN   25
    WHEN cur <  1000 THEN   50
    WHEN cur <  2000 THEN  100
    WHEN cur <  5000 THEN  250
    WHEN cur < 10000 THEN  500
    ELSE 1000
  END
$$;
