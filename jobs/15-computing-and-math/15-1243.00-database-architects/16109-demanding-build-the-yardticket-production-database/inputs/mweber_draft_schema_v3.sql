-- yardticket production schema, DRAFT v3
-- M. Weber, 2026-08-28. Not finished: no load, no close, grants to do.
-- Monthly partitions so we can drop old months when the seven years is up.

CREATE SCHEMA yt;
CREATE SCHEMA portal;
CREATE SCHEMA office;

CREATE TABLE yt.party (
    party_no    integer PRIMARY KEY,
    name        text NOT NULL,
    kind        text NOT NULL,
    town        text,
    tin         text,
    bank_acct   text
);

CREATE TABLE yt.lot_owner (
    lot_no      text NOT NULL,
    owner_no    integer NOT NULL REFERENCES yt.party,
    pct         numeric(5,2) NOT NULL CHECK (pct > 0 AND pct <= 100),
    owned_from  date NOT NULL,
    owned_to    date,
    PRIMARY KEY (lot_no, owner_no, owned_from)
);

CREATE TABLE yt.forester_agreement (
    forester_no integer NOT NULL REFERENCES yt.party,
    lot_no      text NOT NULL,
    owner_no    integer NOT NULL REFERENCES yt.party,
    from_date   date NOT NULL,
    to_date     date
);

CREATE TABLE yt.contract (
    contract_no    text PRIMARY KEY,
    lot_no         text NOT NULL,
    contractor_no  integer NOT NULL REFERENCES yt.party,
    authorised_mbf numeric(10,3) NOT NULL,
    start_date     date,
    end_date       date
);

CREATE TABLE yt.price (
    contract_no text NOT NULL REFERENCES yt.contract,
    pay_role    text NOT NULL,
    species     text NOT NULL,
    product     text NOT NULL,
    rate        numeric(9,2) NOT NULL,
    from_date   date NOT NULL,
    through     date
);
CREATE INDEX ON yt.price (contract_no, pay_role, species, product, from_date);

CREATE TABLE yt.ticket (
    ticket_id   bigserial,
    client_ref  uuid NOT NULL,
    yard        text NOT NULL,
    ticket_no   text NOT NULL,
    scaled_at   timestamptz NOT NULL,
    received_at timestamptz NOT NULL DEFAULT now(),
    station     text,
    scaler      text,
    contract_no text NOT NULL REFERENCES yt.contract,
    trucker_no  integer NOT NULL REFERENCES yt.party,
    net_bf      integer NOT NULL,
    status      text NOT NULL DEFAULT 'accepted',
    PRIMARY KEY (ticket_id, scaled_at),
    UNIQUE (client_ref, scaled_at)
) PARTITION BY RANGE (scaled_at);

CREATE TABLE yt.ticket_line (
    ticket_id   bigint NOT NULL,
    scaled_at   timestamptz NOT NULL,
    log_no      integer NOT NULL,
    species     text NOT NULL,
    product     text NOT NULL,
    length_ft   integer,
    dia_in      integer,
    gross_bf    integer,
    defect_bf   integer,
    net_bf      integer NOT NULL,
    PRIMARY KEY (ticket_id, scaled_at, log_no),
    FOREIGN KEY (ticket_id, scaled_at) REFERENCES yt.ticket (ticket_id, scaled_at)
) PARTITION BY RANGE (scaled_at);

DO $$
DECLARE m date;
BEGIN
  FOR m IN SELECT generate_series('2026-02-01'::date, '2027-12-01'::date, '1 month')::date LOOP
    EXECUTE format('CREATE TABLE yt.ticket_%s PARTITION OF yt.ticket FOR VALUES FROM (%L) TO (%L)',
                   to_char(m,'YYYYMM'), m, m + interval '1 month');
    EXECUTE format('CREATE TABLE yt.ticket_line_%s PARTITION OF yt.ticket_line FOR VALUES FROM (%L) TO (%L)',
                   to_char(m,'YYYYMM'), m, m + interval '1 month');
  END LOOP;
END $$;

CREATE TABLE yt.statement (
    statement_id bigserial PRIMARY KEY,
    week_ending  date NOT NULL,
    payee_no     integer NOT NULL REFERENCES yt.party,
    amount       numeric(12,2) NOT NULL
);

CREATE TABLE yt.statement_line (
    statement_id  bigint NOT NULL REFERENCES yt.statement,
    ticket_id     bigint NOT NULL,
    species       text NOT NULL,
    product       text NOT NULL,
    net_bf        integer NOT NULL,
    stumpage_rate numeric(9,2),
    logging_rate  numeric(9,2),
    trucking_rate numeric(9,2),
    amount        numeric(12,2) NOT NULL
);

-- contract volume, per W. Taylor
CREATE FUNCTION yt.check_volume() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE used bigint; cap numeric;
BEGIN
  SELECT coalesce(sum(net_bf),0) INTO used FROM yt.ticket
   WHERE contract_no = NEW.contract_no AND status <> 'void';
  SELECT authorised_mbf * 1000 INTO cap FROM yt.contract WHERE contract_no = NEW.contract_no;
  IF used + NEW.net_bf > cap THEN
    RAISE EXCEPTION 'contract % is over its authorised volume', NEW.contract_no;
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER check_volume BEFORE INSERT ON yt.ticket
  FOR EACH ROW EXECUTE FUNCTION yt.check_volume();

-- portal
CREATE FUNCTION yt.set_viewer(p_party_no integer) RETURNS void LANGUAGE sql AS $$
  SELECT set_config('yt.viewer', p_party_no::text, false);
$$;

ALTER TABLE yt.ticket ENABLE ROW LEVEL SECURITY;
CREATE POLICY viewer ON yt.ticket FOR SELECT USING (
     trucker_no = current_setting('yt.viewer')::int
  OR contract_no IN (SELECT contract_no FROM yt.contract
                      WHERE contractor_no = current_setting('yt.viewer')::int)
  OR contract_no IN (SELECT c.contract_no FROM yt.contract c JOIN yt.lot_owner o USING (lot_no)
                      WHERE o.owner_no = current_setting('yt.viewer')::int)
);

CREATE VIEW portal.my_tickets AS
SELECT ticket_id, yard, ticket_no, scaled_at, contract_no, trucker_no, net_bf, status
  FROM yt.ticket;

GRANT USAGE ON SCHEMA portal TO portal_app;
GRANT SELECT ON portal.my_tickets TO portal_app;

-- TODO foresters, statement lines, lot volume, close, loads, office views
