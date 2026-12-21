--
-- PostgreSQL database dump
--

-- Dumped from database version 14.13
-- Dumped by pg_dump version 14.13

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: audit; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA audit;


ALTER SCHEMA audit OWNER TO poolops_owner;

--
-- Name: billing; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA billing;


ALTER SCHEMA billing OWNER TO poolops_owner;

--
-- Name: edi; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA edi;


ALTER SCHEMA edi OWNER TO poolops_owner;

--
-- Name: gate; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA gate;


ALTER SCHEMA gate OWNER TO poolops_owner;

--
-- Name: mnr; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA mnr;


ALTER SCHEMA mnr OWNER TO poolops_owner;

--
-- Name: ops; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA ops;


ALTER SCHEMA ops OWNER TO poolops_owner;

--
-- Name: ref; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA ref;


ALTER SCHEMA ref OWNER TO poolops_owner;

--
-- Name: telem; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA telem;


ALTER SCHEMA telem OWNER TO poolops_owner;

--
-- Name: adminpack; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS adminpack WITH SCHEMA pg_catalog;


--
-- Name: EXTENSION adminpack; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION adminpack IS 'administrative functions for PostgreSQL';


--
-- Name: btree_gist; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS btree_gist WITH SCHEMA public;


--
-- Name: EXTENSION btree_gist; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION btree_gist IS 'support for indexing common datatypes in GiST';


--
-- Name: citext; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS citext WITH SCHEMA public;


--
-- Name: EXTENSION citext; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION citext IS 'data type for case-insensitive character strings';


--
-- Name: lo; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS lo WITH SCHEMA public;


--
-- Name: EXTENSION lo; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION lo IS 'Large Object maintenance';


--
-- Name: pg_cron; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_cron WITH SCHEMA public;


--
-- Name: EXTENSION pg_cron; Type: COMMENT; Schema: -; Owner:
--

COMMENT ON EXTENSION pg_cron IS 'Job scheduler for PostgreSQL';


--
-- Name: pg_stat_statements; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_stat_statements WITH SCHEMA public;


--
-- Name: EXTENSION pg_stat_statements; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION pg_stat_statements IS 'track execution statistics of all SQL statements executed';


--
-- Name: pg_trgm; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_trgm WITH SCHEMA public;


--
-- Name: EXTENSION pg_trgm; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION pg_trgm IS 'text similarity measurement and index searching based on trigrams';


--
-- Name: pgcrypto; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pgcrypto WITH SCHEMA public;


--
-- Name: EXTENSION pgcrypto; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION pgcrypto IS 'cryptographic functions';


--
-- Name: equip_status; Type: TYPE; Schema: ops; Owner: postgres
--

CREATE TYPE ops.equip_status AS ENUM (
    'AVAILABLE',
    'OUT_GATED',
    'ON_HOLD',
    'SHOP',
    'OFF_HIRE',
    'LOST'
);


ALTER TYPE ops.equip_status OWNER TO postgres;

--
-- Name: move_kind; Type: TYPE; Schema: ops; Owner: postgres
--

CREATE TYPE ops.move_kind AS ENUM (
    'IN',
    'OUT',
    'REPO',
    'SHOP',
    'XFER'
);


ALTER TYPE ops.move_kind OWNER TO postgres;

--
-- Name: scac_t; Type: DOMAIN; Schema: ref; Owner: postgres
--

CREATE DOMAIN ref.scac_t AS character varying(4) COLLATE pg_catalog."C";


ALTER DOMAIN ref.scac_t OWNER TO postgres;

--
-- Name: unit_no_t; Type: DOMAIN; Schema: ref; Owner: postgres
--

CREATE DOMAIN ref.unit_no_t AS character varying(11)
	CONSTRAINT unit_no_t_check CHECK (((VALUE)::text ~ '^[A-Z]{4}[0-9]{6,7}$'::text));


ALTER DOMAIN ref.unit_no_t OWNER TO postgres;

--
-- Name: log_row(); Type: FUNCTION; Schema: audit; Owner: poolops_owner
--

CREATE FUNCTION audit.log_row() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO audit.row_change(table_name, row_key, op, old_row) VALUES (TG_TABLE_NAME, coalesce(to_jsonb(OLD)->>TG_ARGV[0],'?'), left(TG_OP,1)::"char", to_jsonb(OLD));
  RETURN NULL;
END $$;


ALTER FUNCTION audit.log_row() OWNER TO poolops_owner;

--
-- Name: snapshot_privileges(); Type: FUNCTION; Schema: audit; Owner: poolops_owner
--

CREATE FUNCTION audit.snapshot_privileges() RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE n bigint;
BEGIN
  INSERT INTO audit.privilege_snapshot(schema_name, object_name, kind, acl)
  SELECT s.nspname, c.relname, c.relkind, c.relacl FROM pg_class c JOIN pg_namespace s ON s.oid = c.relnamespace
   WHERE s.nspname IN ('ref','ops','gate','telem','billing','edi','mnr') AND c.relacl IS NOT NULL;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION audit.snapshot_privileges() OWNER TO poolops_owner;

--
-- Name: accrue_day(date); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.accrue_day(p_day date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE n bigint;
BEGIN
  INSERT INTO billing.accrual_day(customer_id, equip_id, unit_no, accrual_date, daily_rate, billable)
  SELECT m.customer_id, e.equip_id, e.unit_no, p_day, coalesce(k.daily_rate, 0), coalesce(k.daily_rate, 0) > 0
    FROM ops.equipment e
    CROSS JOIN LATERAL (SELECT h.customer_id, h.kind FROM ops.move_history h
                         WHERE h.unit_no = e.unit_no AND h.move_ts < p_day + 1 ORDER BY h.move_ts DESC LIMIT 1) m
    LEFT JOIN ref.rate_lookup_cache k ON k.customer_id = m.customer_id AND k.equip_type = e.equip_type AND k.as_of = p_day
   WHERE m.kind = 'OUT' AND m.customer_id IS NOT NULL
  ON CONFLICT (equip_id, accrual_date, customer_id) DO NOTHING;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION billing.accrue_day(p_day date) OWNER TO poolops_owner;

--
-- Name: ach_batch(date); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.ach_batch(p_month date) RETURNS TABLE(customer_id integer, scac text, aba_no text, acct_no text, amount numeric)
    LANGUAGE sql STABLE
    AS $$
  SELECT c.customer_id, c.scac::text, b.aba_no::text, billing.get_bank_acct(c.customer_id), sum(i.total)
    FROM billing.invoice i JOIN ref.customer c USING (customer_id) JOIN ref.customer_bank b USING (customer_id)
   WHERE i.invoice_date >= p_month AND i.invoice_date < p_month + interval '1 month' AND i.status = 'POSTED'
   GROUP BY 1,2,3 ORDER BY 2 $$;


ALTER FUNCTION billing.ach_batch(p_month date) OWNER TO poolops_owner;

--
-- Name: get_bank_acct(integer); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.get_bank_acct(p_customer integer) RETURNS text
    LANGUAGE sql STABLE SECURITY DEFINER
    AS $$
  SELECT convert_from(public.decrypt(acct_enc, convert_to(current_setting('poolops.bank_key'),'UTF8'), 'bf'), 'UTF8') FROM ref.customer_bank WHERE customer_id = p_customer $$;


ALTER FUNCTION billing.get_bank_acct(p_customer integer) OWNER TO poolops_owner;

--
-- Name: open_statement(date); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.open_statement(p_month date) RETURNS refcursor
    LANGUAGE plpgsql
    AS $$
DECLARE
  c_stmt CURSOR (m date) FOR
    SELECT c.scac, i.invoice_no, i.invoice_date, i.due_date, i.po_ref, i.total
      FROM billing.invoice i JOIN ref.customer c USING (customer_id)
     WHERE i.invoice_date >= m AND i.invoice_date < m + interval '1 month'
     ORDER BY c.scac, i.invoice_no;
BEGIN
  OPEN c_stmt(p_month);
  RETURN c_stmt;
END $$;


ALTER FUNCTION billing.open_statement(p_month date) OWNER TO poolops_owner;

--
-- Name: set_bank_acct(integer, text, text); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.set_bank_acct(p_customer integer, p_aba text, p_acct text) RETURNS void
    LANGUAGE sql
    AS $$
  INSERT INTO ref.customer_bank(customer_id, aba_no, acct_enc)
  VALUES (p_customer, p_aba, public.encrypt(convert_to(p_acct,'UTF8'), convert_to(current_setting('poolops.bank_key'),'UTF8'), 'bf'))
  ON CONFLICT (customer_id) DO UPDATE SET aba_no = EXCLUDED.aba_no, acct_enc = EXCLUDED.acct_enc, updated_at = now() $$;


ALTER FUNCTION billing.set_bank_acct(p_customer integer, p_aba text, p_acct text) OWNER TO poolops_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: interchange; Type: TABLE; Schema: edi; Owner: poolops_owner
--

CREATE TABLE edi.interchange (
    interchange_id bigint NOT NULL,
    sender_id character varying(15) NOT NULL,
    receiver_id character varying(15) NOT NULL,
    control_no character varying(9) NOT NULL,
    doc_type character varying(3) NOT NULL,
    received_at timestamp with time zone DEFAULT now() NOT NULL,
    unit_list text[],
    file_sha bytea,
    status text DEFAULT 'NEW'::text NOT NULL
);


ALTER TABLE edi.interchange OWNER TO poolops_owner;

--
-- Name: find_by_unit(text); Type: FUNCTION; Schema: edi; Owner: poolops_owner
--

CREATE FUNCTION edi.find_by_unit(p_unit text) RETURNS SETOF edi.interchange
    LANGUAGE sql STABLE
    AS $$ SELECT * FROM edi.interchange WHERE unit_list @> ARRAY[p_unit] ORDER BY received_at DESC $$;


ALTER FUNCTION edi.find_by_unit(p_unit text) OWNER TO poolops_owner;

--
-- Name: purge_raw_segments(interval); Type: FUNCTION; Schema: edi; Owner: poolops_owner
--

CREATE FUNCTION edi.purge_raw_segments(p_keep interval DEFAULT '400 days'::interval) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE n bigint;
BEGIN
  DELETE FROM edi.raw_segment WHERE loaded_at < now() - p_keep;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION edi.purge_raw_segments(p_keep interval) OWNER TO poolops_owner;

--
-- Name: expire_reservations(); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.expire_reservations() RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE n int;
BEGIN
  DELETE FROM gate.reservation WHERE used_at IS NULL AND expires_at < now() - interval '2 days';
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION gate.expire_reservations() OWNER TO poolops_owner;

--
-- Name: log_move(); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.log_move() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO ops.move_history(unit_no, move_ts, kind, to_location_id, customer_id, eir_no)
  VALUES (NEW.unit_no, NEW.event_ts, CASE NEW.direction WHEN 'I' THEN 'IN'::ops.move_kind ELSE 'OUT'::ops.move_kind END, NEW.location_id, NEW.customer_id, NEW.eir_no)
  ON CONFLICT (unit_no, move_ts, kind) DO NOTHING;
  UPDATE ops.equipment SET status = CASE NEW.direction WHEN 'I' THEN 'AVAILABLE'::ops.equip_status ELSE 'OUT_GATED'::ops.equip_status END,
         last_location_id = NEW.location_id WHERE unit_no = NEW.unit_no;
  RETURN NEW;
END $$;


ALTER FUNCTION gate.log_move() OWNER TO poolops_owner;

--
-- Name: make_month_partition(date); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.make_month_partition(p_month date DEFAULT ((date_trunc('month'::text, now()) + '1 mon'::interval))::date) RETURNS text
    LANGUAGE plpgsql
    AS $$
DECLARE t text := 'gate_event_' || to_char(p_month, 'YYYY_MM');
BEGIN
  EXECUTE format('CREATE TABLE IF NOT EXISTS gate.%I PARTITION OF gate.gate_event FOR VALUES FROM (%L) TO (%L)', t, p_month, (p_month + interval '1 month')::date);
  EXECUTE format('GRANT SELECT, INSERT, UPDATE ON gate.%I TO yardline_app, edi_loader', t);
  RETURN t;
END $$;


ALTER FUNCTION gate.make_month_partition(p_month date) OWNER TO poolops_owner;

--
-- Name: next_eir(integer); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.next_eir(p_location integer) RETURNS text
    LANGUAGE sql
    AS $$ SELECT to_char(p_location,'FM000') || '-' || to_char(nextval('gate.eir_no_seq'),'FM000000000') $$;


ALTER FUNCTION gate.next_eir(p_location integer) OWNER TO poolops_owner;

--
-- Name: touch_lane(); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.touch_lane() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  UPDATE gate.lane_status SET current_eir = NEW.eir_no, state = 'BUSY', truck_at = NEW.event_ts, updated_at = now()
   WHERE location_id = NEW.location_id AND lane_no = NEW.lane_no;
  RETURN NEW;
END $$;


ALTER FUNCTION gate.touch_lane() OWNER TO poolops_owner;

--
-- Name: device_for(text); Type: FUNCTION; Schema: ops; Owner: poolops_owner
--

CREATE FUNCTION ops.device_for(p_unit text) RETURNS text
    LANGUAGE sql STABLE
    AS $$ SELECT device_sn FROM ops.equipment WHERE unit_no = p_unit $$;


ALTER FUNCTION ops.device_for(p_unit text) OWNER TO poolops_owner;

--
-- Name: equipment; Type: TABLE; Schema: ops; Owner: poolops_owner
--

CREATE TABLE ops.equipment (
    equip_id bigint NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    plate_state character(2),
    plate_no character varying(10),
    vin character varying(17) COLLATE pg_catalog."C",
    equip_type character varying(4) NOT NULL,
    status ops.equip_status DEFAULT 'AVAILABLE'::ops.equip_status NOT NULL,
    last_location_id integer,
    device_sn text,
    attrs jsonb DEFAULT '{}'::jsonb NOT NULL,
    in_service date,
    retired_at timestamp with time zone
);


ALTER TABLE ops.equipment OWNER TO poolops_owner;

--
-- Name: find_unit(text); Type: FUNCTION; Schema: ops; Owner: poolops_owner
--

CREATE FUNCTION ops.find_unit(p text) RETURNS SETOF ops.equipment
    LANGUAGE sql STABLE
    AS $$ SELECT * FROM ops.equipment WHERE ops.norm_unit(unit_no::text) = ops.norm_unit(p) $$;


ALTER FUNCTION ops.find_unit(p text) OWNER TO poolops_owner;

--
-- Name: norm_unit(text); Type: FUNCTION; Schema: ops; Owner: poolops_owner
--

CREATE FUNCTION ops.norm_unit(p text) RETURNS text
    LANGUAGE plpgsql IMMUTABLE
    AS $$
BEGIN
  -- "LPTZ 123456-7", "lptz1234567" and "LPTZ123456" all have to land on the same key
  RETURN strip_check_digit(upper(regexp_replace(p, '[^A-Za-z0-9]', '', 'g')));
END $$;


ALTER FUNCTION ops.norm_unit(p text) OWNER TO poolops_owner;

--
-- Name: strip_check_digit(text); Type: FUNCTION; Schema: ops; Owner: poolops_owner
--

CREATE FUNCTION ops.strip_check_digit(p text) RETURNS text
    LANGUAGE sql IMMUTABLE
    AS $_$ SELECT CASE WHEN p ~ '^[A-Z]{4}[0-9]{7}$' THEN left(p,10) ELSE p END $_$;


ALTER FUNCTION ops.strip_check_digit(p text) OWNER TO poolops_owner;

--
-- Name: free_days(integer, date); Type: FUNCTION; Schema: ref; Owner: poolops_owner
--

CREATE FUNCTION ref.free_days(p_customer integer, p_on date) RETURNS integer
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE v int;
BEGIN
  SELECT coalesce(max(r.free_days), c.free_days) INTO v
    FROM customer c LEFT JOIN rate r ON r.customer_id = c.customer_id AND r.effective @> p_on
   WHERE c.customer_id = p_customer GROUP BY c.free_days;
  RETURN coalesce(v, 0);
END $$;


ALTER FUNCTION ref.free_days(p_customer integer, p_on date) OWNER TO poolops_owner;

--
-- Name: rebuild_rate_cache(date, date); Type: FUNCTION; Schema: ref; Owner: poolops_owner
--

CREATE FUNCTION ref.rebuild_rate_cache(p_from date DEFAULT (CURRENT_DATE - 45), p_to date DEFAULT (CURRENT_DATE + 45)) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE n bigint;
BEGIN
  -- called by the YardLine rate screen on save. Cache rows are never written any other way.
  TRUNCATE ref.rate_lookup_cache;
  INSERT INTO ref.rate_lookup_cache
  SELECT r.customer_id, r.equip_type, d::date, r.daily_rate, r.free_days
    FROM ref.rate r CROSS JOIN generate_series(p_from, p_to, interval '1 day') d
   WHERE r.effective @> d::date;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION ref.rebuild_rate_cache(p_from date, p_to date) OWNER TO poolops_owner;

--
-- Name: make_quarter_partition(date); Type: FUNCTION; Schema: telem; Owner: poolops_owner
--

CREATE FUNCTION telem.make_quarter_partition(p_start date DEFAULT ((date_trunc('quarter'::text, now()) + '3 mons'::interval))::date) RETURNS text
    LANGUAGE plpgsql
    AS $$
DECLARE t text := 'ping_' || to_char(p_start, 'YYYY"q"Q');
BEGIN
  EXECUTE format('CREATE TABLE IF NOT EXISTS telem.%I PARTITION OF telem.ping FOR VALUES FROM (%L) TO (%L)', t, p_start, (p_start + interval '3 months')::date);
  RETURN t;
END $$;


ALTER FUNCTION telem.make_quarter_partition(p_start date) OWNER TO poolops_owner;

--
-- Name: privilege_snapshot; Type: TABLE; Schema: audit; Owner: poolops_owner
--

CREATE TABLE audit.privilege_snapshot (
    snap_id bigint NOT NULL,
    taken_at timestamp with time zone DEFAULT now() NOT NULL,
    schema_name name NOT NULL,
    object_name name NOT NULL,
    kind "char" NOT NULL,
    acl aclitem[]
);


ALTER TABLE audit.privilege_snapshot OWNER TO poolops_owner;

--
-- Name: privilege_snapshot_snap_id_seq; Type: SEQUENCE; Schema: audit; Owner: poolops_owner
--

ALTER TABLE audit.privilege_snapshot ALTER COLUMN snap_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME audit.privilege_snapshot_snap_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: row_change; Type: TABLE; Schema: audit; Owner: poolops_owner
--

CREATE TABLE audit.row_change (
    change_id bigint NOT NULL,
    table_name name NOT NULL,
    row_key text NOT NULL,
    op "char" NOT NULL,
    changed_by name DEFAULT CURRENT_USER NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    old_row jsonb
);


ALTER TABLE audit.row_change OWNER TO poolops_owner;

--
-- Name: row_change_change_id_seq; Type: SEQUENCE; Schema: audit; Owner: poolops_owner
--

ALTER TABLE audit.row_change ALTER COLUMN change_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME audit.row_change_change_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: accrual_day; Type: TABLE; Schema: billing; Owner: poolops_owner
--

CREATE TABLE billing.accrual_day (
    customer_id integer NOT NULL,
    equip_id bigint NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    accrual_date date NOT NULL,
    daily_rate numeric(9,2) NOT NULL,
    billable boolean DEFAULT true NOT NULL,
    invoice_id bigint
);


ALTER TABLE billing.accrual_day OWNER TO poolops_owner;

--
-- Name: dispute; Type: TABLE; Schema: billing; Owner: poolops_owner
--

CREATE TABLE billing.dispute (
    dispute_id integer NOT NULL,
    dispute_no character varying(12) NOT NULL,
    invoice_id bigint NOT NULL,
    opened_at timestamp with time zone DEFAULT now() NOT NULL,
    reason_code text,
    resolution text,
    closed_at timestamp with time zone
);


ALTER TABLE billing.dispute OWNER TO poolops_owner;

--
-- Name: dispute_dispute_id_seq; Type: SEQUENCE; Schema: billing; Owner: poolops_owner
--

ALTER TABLE billing.dispute ALTER COLUMN dispute_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME billing.dispute_dispute_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: invoice; Type: TABLE; Schema: billing; Owner: poolops_owner
--

CREATE TABLE billing.invoice (
    invoice_id bigint NOT NULL,
    invoice_no character varying(14) NOT NULL,
    customer_id integer NOT NULL,
    invoice_date date NOT NULL,
    due_date date NOT NULL,
    status text DEFAULT 'DRAFT'::text NOT NULL,
    po_ref text,
    total numeric(12,2) DEFAULT 0 NOT NULL
);


ALTER TABLE billing.invoice OWNER TO poolops_owner;

--
-- Name: invoice_invoice_id_seq; Type: SEQUENCE; Schema: billing; Owner: poolops_owner
--

ALTER TABLE billing.invoice ALTER COLUMN invoice_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME billing.invoice_invoice_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: invoice_line; Type: TABLE; Schema: billing; Owner: poolops_owner
--

CREATE TABLE billing.invoice_line (
    line_id bigint NOT NULL,
    invoice_id bigint NOT NULL,
    unit_no ref.unit_no_t,
    charge_type_id integer NOT NULL,
    charge_date date NOT NULL,
    qty numeric(8,2) NOT NULL,
    amount numeric(12,2) NOT NULL,
    description text,
    search_tsv tsvector GENERATED ALWAYS AS (to_tsvector('english'::regconfig, COALESCE(description, ''::text))) STORED
);


ALTER TABLE billing.invoice_line OWNER TO poolops_owner;

--
-- Name: invoice_line_line_id_seq; Type: SEQUENCE; Schema: billing; Owner: poolops_owner
--

ALTER TABLE billing.invoice_line ALTER COLUMN line_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME billing.invoice_line_line_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: mv_unit_days; Type: MATERIALIZED VIEW; Schema: billing; Owner: poolops_owner
--

CREATE MATERIALIZED VIEW billing.mv_unit_days AS
 SELECT a.unit_no,
    (date_trunc('month'::text, (a.accrual_date)::timestamp with time zone))::date AS month,
    a.customer_id,
    count(*) AS days_out,
    GREATEST((count(*) - ref.free_days(a.customer_id, (date_trunc('month'::text, (a.accrual_date)::timestamp with time zone))::date)), (0)::bigint) AS days_billable,
    sum(a.daily_rate) AS gross
   FROM billing.accrual_day a
  GROUP BY a.unit_no, ((date_trunc('month'::text, (a.accrual_date)::timestamp with time zone))::date), a.customer_id
  WITH NO DATA;


ALTER TABLE billing.mv_unit_days OWNER TO poolops_owner;

--
-- Name: v_unbilled; Type: VIEW; Schema: billing; Owner: poolops_owner
--

CREATE VIEW billing.v_unbilled AS
 SELECT accrual_day.customer_id,
    (date_trunc('month'::text, (accrual_day.accrual_date)::timestamp with time zone))::date AS month,
    count(*) AS unit_days,
    sum(accrual_day.daily_rate) AS amount
   FROM billing.accrual_day
  WHERE ((accrual_day.invoice_id IS NULL) AND accrual_day.billable)
  GROUP BY accrual_day.customer_id, ((date_trunc('month'::text, (accrual_day.accrual_date)::timestamp with time zone))::date);


ALTER TABLE billing.v_unbilled OWNER TO poolops_owner;

--
-- Name: ack; Type: TABLE; Schema: edi; Owner: poolops_owner
--

CREATE TABLE edi.ack (
    ack_id bigint NOT NULL,
    partner_id integer NOT NULL,
    control_no character varying(9) NOT NULL,
    ack_code character varying(2) NOT NULL,
    acked_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE edi.ack OWNER TO poolops_owner;

--
-- Name: ack_ack_id_seq; Type: SEQUENCE; Schema: edi; Owner: poolops_owner
--

ALTER TABLE edi.ack ALTER COLUMN ack_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME edi.ack_ack_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: interchange_interchange_id_seq; Type: SEQUENCE; Schema: edi; Owner: poolops_owner
--

ALTER TABLE edi.interchange ALTER COLUMN interchange_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME edi.interchange_interchange_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: partner; Type: TABLE; Schema: edi; Owner: poolops_owner
--

CREATE TABLE edi.partner (
    partner_id integer NOT NULL,
    isa_id character varying(15) NOT NULL COLLATE pg_catalog."C",
    name text NOT NULL,
    as2_url text,
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE edi.partner OWNER TO poolops_owner;

--
-- Name: raw_segment; Type: TABLE; Schema: edi; Owner: poolops_owner
--

CREATE TABLE edi.raw_segment (
    interchange_id bigint NOT NULL,
    seg_no integer NOT NULL,
    seg_tag character varying(3) NOT NULL,
    ref_val character varying(80),
    body text NOT NULL,
    loaded_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE edi.raw_segment OWNER TO poolops_owner;

--
-- Name: TABLE raw_segment; Type: COMMENT; Schema: edi; Owner: poolops_owner
--

COMMENT ON TABLE edi.raw_segment IS 'X12 segments as received, 400 days. Inserted by the loader, deleted by the purge job, never updated.';


--
-- Name: driver; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.driver (
    driver_id integer NOT NULL,
    lic_state character(2) NOT NULL,
    lic_no character varying(20) NOT NULL,
    full_name text NOT NULL,
    motor_carrier ref.scac_t,
    twic_expires date,
    barred boolean DEFAULT false NOT NULL
);


ALTER TABLE gate.driver OWNER TO poolops_owner;

--
-- Name: driver_driver_id_seq; Type: SEQUENCE; Schema: gate; Owner: poolops_owner
--

ALTER TABLE gate.driver ALTER COLUMN driver_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME gate.driver_driver_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: eir_no_seq; Type: SEQUENCE; Schema: gate; Owner: poolops_owner
--

CREATE SEQUENCE gate.eir_no_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE gate.eir_no_seq OWNER TO poolops_owner;

--
-- Name: gate_event_id_seq; Type: SEQUENCE; Schema: gate; Owner: poolops_owner
--

CREATE SEQUENCE gate.gate_event_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE gate.gate_event_id_seq OWNER TO poolops_owner;

--
-- Name: gate_event; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
)
PARTITION BY RANGE (event_ts);


ALTER TABLE gate.gate_event OWNER TO poolops_owner;

--
-- Name: TABLE gate_event; Type: COMMENT; Schema: gate; Owner: poolops_owner
--

COMMENT ON TABLE gate.gate_event IS 'Equipment interchange receipts (EIR). Legal record of condition at hand-over.';


--
-- Name: gate_event_2022; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2022 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2022 FOR VALUES FROM ('2022-01-01 00:00:00-05') TO ('2023-01-01 00:00:00-05');


ALTER TABLE gate.gate_event_2022 OWNER TO poolops_owner;

--
-- Name: gate_event_2023; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2023 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2023 FOR VALUES FROM ('2023-01-01 00:00:00-05') TO ('2024-01-01 00:00:00-05');


ALTER TABLE gate.gate_event_2023 OWNER TO poolops_owner;

--
-- Name: gate_event_2024; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2024 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2024 FOR VALUES FROM ('2024-01-01 00:00:00-05') TO ('2025-01-01 00:00:00-05');


ALTER TABLE gate.gate_event_2024 OWNER TO poolops_owner;

--
-- Name: gate_event_2025; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2025 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2025 FOR VALUES FROM ('2025-01-01 00:00:00-05') TO ('2026-01-01 00:00:00-05');


ALTER TABLE gate.gate_event_2025 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_01; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_01 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_01 FOR VALUES FROM ('2026-01-01 00:00:00-05') TO ('2026-02-01 00:00:00-05');


ALTER TABLE gate.gate_event_2026_01 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_02; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_02 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_02 FOR VALUES FROM ('2026-02-01 00:00:00-05') TO ('2026-03-01 00:00:00-05');


ALTER TABLE gate.gate_event_2026_02 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_03; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_03 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_03 FOR VALUES FROM ('2026-03-01 00:00:00-05') TO ('2026-04-01 00:00:00-04');


ALTER TABLE gate.gate_event_2026_03 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_04; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_04 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_04 FOR VALUES FROM ('2026-04-01 00:00:00-04') TO ('2026-05-01 00:00:00-04');


ALTER TABLE gate.gate_event_2026_04 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_05; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_05 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_05 FOR VALUES FROM ('2026-05-01 00:00:00-04') TO ('2026-06-01 00:00:00-04');


ALTER TABLE gate.gate_event_2026_05 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_06; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_06 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_06 FOR VALUES FROM ('2026-06-01 00:00:00-04') TO ('2026-07-01 00:00:00-04');


ALTER TABLE gate.gate_event_2026_06 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_07; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_07 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_07 FOR VALUES FROM ('2026-07-01 00:00:00-04') TO ('2026-08-01 00:00:00-04');


ALTER TABLE gate.gate_event_2026_07 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_08; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_08 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_08 FOR VALUES FROM ('2026-08-01 00:00:00-04') TO ('2026-09-01 00:00:00-04');


ALTER TABLE gate.gate_event_2026_08 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_09; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_09 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_09 FOR VALUES FROM ('2026-09-01 00:00:00-04') TO ('2026-10-01 00:00:00-04');


ALTER TABLE gate.gate_event_2026_09 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_10; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_10 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_10 FOR VALUES FROM ('2026-10-01 00:00:00-04') TO ('2026-11-01 00:00:00-04');


ALTER TABLE gate.gate_event_2026_10 OWNER TO poolops_owner;

--
-- Name: gate_event_2026_11; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.gate_event_2026_11 (
    event_id bigint DEFAULT nextval('gate.gate_event_id_seq'::regclass) NOT NULL,
    eir_no character varying(14) NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    direction "char" NOT NULL,
    location_id integer NOT NULL,
    lane_no smallint,
    driver_id integer,
    customer_id integer NOT NULL,
    container_no character varying(11),
    seal_nos text[],
    condition text
);
ALTER TABLE ONLY gate.gate_event ATTACH PARTITION gate.gate_event_2026_11 FOR VALUES FROM ('2026-11-01 00:00:00-04') TO ('2026-12-01 00:00:00-05');


ALTER TABLE gate.gate_event_2026_11 OWNER TO poolops_owner;

--
-- Name: lane_status; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.lane_status (
    location_id integer NOT NULL,
    lane_no smallint NOT NULL,
    state text NOT NULL,
    current_eir character varying(14),
    truck_at timestamp with time zone,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE gate.lane_status OWNER TO poolops_owner;

--
-- Name: reservation; Type: TABLE; Schema: gate; Owner: poolops_owner
--

CREATE TABLE gate.reservation (
    reservation_id uuid NOT NULL,
    pickup_no character varying(16) NOT NULL,
    customer_id integer NOT NULL,
    location_id integer NOT NULL,
    equip_type character varying(4) NOT NULL,
    qty smallint DEFAULT 1 NOT NULL,
    access_token text NOT NULL,
    expires_at timestamp with time zone NOT NULL,
    used_at timestamp with time zone
);


ALTER TABLE gate.reservation OWNER TO poolops_owner;

--
-- Name: location; Type: TABLE; Schema: ref; Owner: poolops_owner
--

CREATE TABLE ref.location (
    location_id integer NOT NULL,
    splc character(9) COLLATE pg_catalog."C",
    firms_code character varying(4) NOT NULL,
    name text NOT NULL,
    kind text DEFAULT 'TERMINAL'::text NOT NULL,
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE ref.location OWNER TO poolops_owner;

--
-- Name: v_lane_board; Type: VIEW; Schema: gate; Owner: poolops_owner
--

CREATE VIEW gate.v_lane_board AS
 SELECT l.location_id,
    o.name AS location,
    l.lane_no,
    l.state,
    l.current_eir,
    l.truck_at,
    (now() - l.truck_at) AS dwell
   FROM (gate.lane_status l
     JOIN ref.location o USING (location_id));


ALTER TABLE gate.v_lane_board OWNER TO poolops_owner;

--
-- Name: damage_photo; Type: TABLE; Schema: mnr; Owner: poolops_owner
--

CREATE TABLE mnr.damage_photo (
    photo_id bigint NOT NULL,
    wo_id bigint,
    eir_no character varying(14),
    image public.lo NOT NULL,
    taken_at timestamp with time zone NOT NULL,
    camera text,
    bytes integer
);


ALTER TABLE mnr.damage_photo OWNER TO poolops_owner;

--
-- Name: COLUMN damage_photo.image; Type: COMMENT; Schema: mnr; Owner: poolops_owner
--

COMMENT ON COLUMN mnr.damage_photo.image IS 'Large object OID. JPEG as uploaded from the gate tablet.';


--
-- Name: damage_photo_photo_id_seq; Type: SEQUENCE; Schema: mnr; Owner: poolops_owner
--

ALTER TABLE mnr.damage_photo ALTER COLUMN photo_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mnr.damage_photo_photo_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: repair_line; Type: TABLE; Schema: mnr; Owner: poolops_owner
--

CREATE TABLE mnr.repair_line (
    repair_id bigint NOT NULL,
    wo_id bigint NOT NULL,
    job_code character varying(6) NOT NULL,
    part_no character varying(20),
    qty numeric(6,2),
    labor_hrs numeric(6,2),
    amount numeric(10,2) NOT NULL,
    done_at timestamp with time zone
);


ALTER TABLE mnr.repair_line OWNER TO poolops_owner;

--
-- Name: repair_line_repair_id_seq; Type: SEQUENCE; Schema: mnr; Owner: poolops_owner
--

ALTER TABLE mnr.repair_line ALTER COLUMN repair_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mnr.repair_line_repair_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: work_order; Type: TABLE; Schema: mnr; Owner: poolops_owner
--

CREATE TABLE mnr.work_order (
    wo_id bigint NOT NULL,
    wo_no character varying(12) NOT NULL,
    equip_id bigint NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    location_id integer NOT NULL,
    opened_at timestamp with time zone DEFAULT now() NOT NULL,
    closed_at timestamp with time zone,
    vendor_ref text,
    status text DEFAULT 'OPEN'::text NOT NULL
);


ALTER TABLE mnr.work_order OWNER TO poolops_owner;

--
-- Name: work_order_wo_id_seq; Type: SEQUENCE; Schema: mnr; Owner: poolops_owner
--

ALTER TABLE mnr.work_order ALTER COLUMN wo_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mnr.work_order_wo_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: equipment_equip_id_seq; Type: SEQUENCE; Schema: ops; Owner: poolops_owner
--

ALTER TABLE ops.equipment ALTER COLUMN equip_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME ops.equipment_equip_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: equipment_hold; Type: TABLE; Schema: ops; Owner: poolops_owner
--

CREATE TABLE ops.equipment_hold (
    hold_id bigint NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    hold_period tstzrange NOT NULL,
    reason text,
    placed_by text NOT NULL
);


ALTER TABLE ops.equipment_hold OWNER TO poolops_owner;

--
-- Name: equipment_hold_hold_id_seq; Type: SEQUENCE; Schema: ops; Owner: poolops_owner
--

ALTER TABLE ops.equipment_hold ALTER COLUMN hold_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME ops.equipment_hold_hold_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: job_registry; Type: TABLE; Schema: ops; Owner: poolops_owner
--

CREATE TABLE ops.job_registry (
    job_code text NOT NULL,
    handler regprocedure NOT NULL,
    owner_email text,
    enabled boolean DEFAULT true NOT NULL,
    last_ok timestamp with time zone
);


ALTER TABLE ops.job_registry OWNER TO poolops_owner;

--
-- Name: move_history; Type: TABLE; Schema: ops; Owner: poolops_owner
--

CREATE TABLE ops.move_history (
    move_id bigint NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    move_ts timestamp with time zone NOT NULL,
    kind ops.move_kind NOT NULL,
    from_location_id integer,
    to_location_id integer,
    customer_id integer,
    eir_no character varying(14)
);


ALTER TABLE ops.move_history OWNER TO poolops_owner;

--
-- Name: move_history_move_id_seq; Type: SEQUENCE; Schema: ops; Owner: poolops_owner
--

ALTER TABLE ops.move_history ALTER COLUMN move_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME ops.move_history_move_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: unit_alias; Type: TABLE; Schema: ops; Owner: poolops_owner
--

CREATE TABLE ops.unit_alias (
    alias text,
    unit_no ref.unit_no_t NOT NULL,
    source text,
    seen_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE ops.unit_alias OWNER TO poolops_owner;

--
-- Name: TABLE unit_alias; Type: COMMENT; Schema: ops; Owner: poolops_owner
--

COMMENT ON TABLE ops.unit_alias IS 'Fat-fingered unit numbers the gate clerks have mapped by hand. alias can be blank when the plate was read but the prefix was not.';


--
-- Name: v_on_hold; Type: VIEW; Schema: ops; Owner: poolops_owner
--

CREATE VIEW ops.v_on_hold AS
 SELECT h.hold_id,
    h.unit_no,
    lower(h.hold_period) AS since,
    h.reason
   FROM ops.equipment_hold h
  WHERE (h.hold_period @> now());


ALTER TABLE ops.v_on_hold OWNER TO poolops_owner;

--
-- Name: charge_type; Type: TABLE; Schema: ref; Owner: poolops_owner
--

CREATE TABLE ref.charge_type (
    charge_type_id integer NOT NULL,
    code text NOT NULL,
    description text
);


ALTER TABLE ref.charge_type OWNER TO poolops_owner;

--
-- Name: customer; Type: TABLE; Schema: ref; Owner: poolops_owner
--

CREATE TABLE ref.customer (
    customer_id integer NOT NULL,
    scac ref.scac_t NOT NULL,
    name public.citext NOT NULL,
    billing_code text,
    terms_days smallint DEFAULT 30 NOT NULL,
    free_days smallint DEFAULT 0 NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE ref.customer OWNER TO poolops_owner;

--
-- Name: customer_bank; Type: TABLE; Schema: ref; Owner: poolops_owner
--

CREATE TABLE ref.customer_bank (
    customer_id integer NOT NULL,
    aba_no character(9) NOT NULL,
    acct_enc bytea NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE ref.customer_bank OWNER TO poolops_owner;

--
-- Name: customer_customer_id_seq; Type: SEQUENCE; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ref.customer ALTER COLUMN customer_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME ref.customer_customer_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: holiday; Type: TABLE; Schema: ref; Owner: poolops_owner
--

CREATE TABLE ref.holiday (
    holiday date NOT NULL,
    label text
);


ALTER TABLE ref.holiday OWNER TO poolops_owner;

--
-- Name: rate; Type: TABLE; Schema: ref; Owner: poolops_owner
--

CREATE TABLE ref.rate (
    rate_id integer NOT NULL,
    customer_id integer NOT NULL,
    equip_type character varying(4) NOT NULL,
    daily_rate numeric(9,2) NOT NULL,
    free_days smallint DEFAULT 0 NOT NULL,
    effective daterange NOT NULL
);


ALTER TABLE ref.rate OWNER TO poolops_owner;

--
-- Name: rate_lookup_cache; Type: TABLE; Schema: ref; Owner: poolops_owner
--

CREATE UNLOGGED TABLE ref.rate_lookup_cache (
    customer_id integer NOT NULL,
    equip_type character varying(4) NOT NULL,
    as_of date NOT NULL,
    daily_rate numeric(9,2) NOT NULL,
    free_days smallint NOT NULL
);


ALTER TABLE ref.rate_lookup_cache OWNER TO poolops_owner;

--
-- Name: TABLE rate_lookup_cache; Type: COMMENT; Schema: ref; Owner: poolops_owner
--

COMMENT ON TABLE ref.rate_lookup_cache IS 'Flattened rate table for the accrual job. UNLOGGED on purpose, see change log 2023-05.';


--
-- Name: rate_rate_id_seq; Type: SEQUENCE; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ref.rate ALTER COLUMN rate_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME ref.rate_rate_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: device_event; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.device_event (
    device_event_id bigint NOT NULL,
    device_sn character varying(16) NOT NULL,
    event_ts timestamp with time zone NOT NULL,
    fault_code character varying(8) NOT NULL,
    payload jsonb
);


ALTER TABLE telem.device_event OWNER TO poolops_owner;

--
-- Name: device_event_device_event_id_seq; Type: SEQUENCE; Schema: telem; Owner: poolops_owner
--

ALTER TABLE telem.device_event ALTER COLUMN device_event_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME telem.device_event_device_event_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: geofence_visit; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.geofence_visit (
    visit_id bigint NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    location_id integer NOT NULL,
    enter_ts timestamp with time zone NOT NULL,
    exit_ts timestamp with time zone
);


ALTER TABLE telem.geofence_visit OWNER TO poolops_owner;

--
-- Name: geofence_visit_visit_id_seq; Type: SEQUENCE; Schema: telem; Owner: poolops_owner
--

ALTER TABLE telem.geofence_visit ALTER COLUMN visit_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME telem.geofence_visit_visit_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: ping; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.ping (
    device_sn character varying(16) NOT NULL,
    ping_ts timestamp with time zone NOT NULL,
    lat numeric(8,5) NOT NULL,
    lon numeric(8,5) NOT NULL,
    speed_mph smallint,
    heading smallint,
    batt_mv integer
)
PARTITION BY RANGE (ping_ts);


ALTER TABLE telem.ping OWNER TO poolops_owner;

--
-- Name: ping_2025q1; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.ping_2025q1 (
    device_sn character varying(16) NOT NULL,
    ping_ts timestamp with time zone NOT NULL,
    lat numeric(8,5) NOT NULL,
    lon numeric(8,5) NOT NULL,
    speed_mph smallint,
    heading smallint,
    batt_mv integer
);
ALTER TABLE ONLY telem.ping ATTACH PARTITION telem.ping_2025q1 FOR VALUES FROM ('2025-01-01 00:00:00-05') TO ('2025-04-01 00:00:00-04');


ALTER TABLE telem.ping_2025q1 OWNER TO poolops_owner;

--
-- Name: ping_2025q2; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.ping_2025q2 (
    device_sn character varying(16) NOT NULL,
    ping_ts timestamp with time zone NOT NULL,
    lat numeric(8,5) NOT NULL,
    lon numeric(8,5) NOT NULL,
    speed_mph smallint,
    heading smallint,
    batt_mv integer
);
ALTER TABLE ONLY telem.ping ATTACH PARTITION telem.ping_2025q2 FOR VALUES FROM ('2025-04-01 00:00:00-04') TO ('2025-07-01 00:00:00-04');


ALTER TABLE telem.ping_2025q2 OWNER TO poolops_owner;

--
-- Name: ping_2025q3; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.ping_2025q3 (
    device_sn character varying(16) NOT NULL,
    ping_ts timestamp with time zone NOT NULL,
    lat numeric(8,5) NOT NULL,
    lon numeric(8,5) NOT NULL,
    speed_mph smallint,
    heading smallint,
    batt_mv integer
);
ALTER TABLE ONLY telem.ping ATTACH PARTITION telem.ping_2025q3 FOR VALUES FROM ('2025-07-01 00:00:00-04') TO ('2025-10-01 00:00:00-04');


ALTER TABLE telem.ping_2025q3 OWNER TO poolops_owner;

--
-- Name: ping_2025q4; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.ping_2025q4 (
    device_sn character varying(16) NOT NULL,
    ping_ts timestamp with time zone NOT NULL,
    lat numeric(8,5) NOT NULL,
    lon numeric(8,5) NOT NULL,
    speed_mph smallint,
    heading smallint,
    batt_mv integer
);
ALTER TABLE ONLY telem.ping ATTACH PARTITION telem.ping_2025q4 FOR VALUES FROM ('2025-10-01 00:00:00-04') TO ('2026-01-01 00:00:00-05');


ALTER TABLE telem.ping_2025q4 OWNER TO poolops_owner;

--
-- Name: ping_2026q1; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.ping_2026q1 (
    device_sn character varying(16) NOT NULL,
    ping_ts timestamp with time zone NOT NULL,
    lat numeric(8,5) NOT NULL,
    lon numeric(8,5) NOT NULL,
    speed_mph smallint,
    heading smallint,
    batt_mv integer
);
ALTER TABLE ONLY telem.ping ATTACH PARTITION telem.ping_2026q1 FOR VALUES FROM ('2026-01-01 00:00:00-05') TO ('2026-04-01 00:00:00-04');


ALTER TABLE telem.ping_2026q1 OWNER TO poolops_owner;

--
-- Name: ping_2026q2; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.ping_2026q2 (
    device_sn character varying(16) NOT NULL,
    ping_ts timestamp with time zone NOT NULL,
    lat numeric(8,5) NOT NULL,
    lon numeric(8,5) NOT NULL,
    speed_mph smallint,
    heading smallint,
    batt_mv integer
);
ALTER TABLE ONLY telem.ping ATTACH PARTITION telem.ping_2026q2 FOR VALUES FROM ('2026-04-01 00:00:00-04') TO ('2026-07-01 00:00:00-04');


ALTER TABLE telem.ping_2026q2 OWNER TO poolops_owner;

--
-- Name: ping_2026q3; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.ping_2026q3 (
    device_sn character varying(16) NOT NULL,
    ping_ts timestamp with time zone NOT NULL,
    lat numeric(8,5) NOT NULL,
    lon numeric(8,5) NOT NULL,
    speed_mph smallint,
    heading smallint,
    batt_mv integer
);
ALTER TABLE ONLY telem.ping ATTACH PARTITION telem.ping_2026q3 FOR VALUES FROM ('2026-07-01 00:00:00-04') TO ('2026-10-01 00:00:00-04');


ALTER TABLE telem.ping_2026q3 OWNER TO poolops_owner;

--
-- Name: ping_2026q4; Type: TABLE; Schema: telem; Owner: poolops_owner
--

CREATE TABLE telem.ping_2026q4 (
    device_sn character varying(16) NOT NULL,
    ping_ts timestamp with time zone NOT NULL,
    lat numeric(8,5) NOT NULL,
    lon numeric(8,5) NOT NULL,
    speed_mph smallint,
    heading smallint,
    batt_mv integer
);
ALTER TABLE ONLY telem.ping ATTACH PARTITION telem.ping_2026q4 FOR VALUES FROM ('2026-10-01 00:00:00-04') TO ('2027-01-01 00:00:00-05');


ALTER TABLE telem.ping_2026q4 OWNER TO poolops_owner;

--
-- Name: privilege_snapshot privilege_snapshot_pkey; Type: CONSTRAINT; Schema: audit; Owner: poolops_owner
--

ALTER TABLE ONLY audit.privilege_snapshot
    ADD CONSTRAINT privilege_snapshot_pkey PRIMARY KEY (snap_id);


--
-- Name: row_change row_change_pkey; Type: CONSTRAINT; Schema: audit; Owner: poolops_owner
--

ALTER TABLE ONLY audit.row_change
    ADD CONSTRAINT row_change_pkey PRIMARY KEY (change_id);


--
-- Name: dispute dispute_dispute_no_key; Type: CONSTRAINT; Schema: billing; Owner: poolops_owner
--

ALTER TABLE ONLY billing.dispute
    ADD CONSTRAINT dispute_dispute_no_key UNIQUE (dispute_no);


--
-- Name: dispute dispute_pkey; Type: CONSTRAINT; Schema: billing; Owner: poolops_owner
--

ALTER TABLE ONLY billing.dispute
    ADD CONSTRAINT dispute_pkey PRIMARY KEY (dispute_id);


--
-- Name: invoice_line invoice_line_pkey; Type: CONSTRAINT; Schema: billing; Owner: poolops_owner
--

ALTER TABLE ONLY billing.invoice_line
    ADD CONSTRAINT invoice_line_pkey PRIMARY KEY (line_id);


--
-- Name: invoice invoice_pkey; Type: CONSTRAINT; Schema: billing; Owner: poolops_owner
--

ALTER TABLE ONLY billing.invoice
    ADD CONSTRAINT invoice_pkey PRIMARY KEY (invoice_id);


--
-- Name: ack ack_pkey; Type: CONSTRAINT; Schema: edi; Owner: poolops_owner
--

ALTER TABLE ONLY edi.ack
    ADD CONSTRAINT ack_pkey PRIMARY KEY (ack_id);


--
-- Name: interchange interchange_pkey; Type: CONSTRAINT; Schema: edi; Owner: poolops_owner
--

ALTER TABLE ONLY edi.interchange
    ADD CONSTRAINT interchange_pkey PRIMARY KEY (interchange_id);


--
-- Name: partner partner_pkey; Type: CONSTRAINT; Schema: edi; Owner: poolops_owner
--

ALTER TABLE ONLY edi.partner
    ADD CONSTRAINT partner_pkey PRIMARY KEY (partner_id);


--
-- Name: driver driver_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.driver
    ADD CONSTRAINT driver_pkey PRIMARY KEY (driver_id);


--
-- Name: gate_event gate_event_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event
    ADD CONSTRAINT gate_event_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2022 gate_event_2022_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2022
    ADD CONSTRAINT gate_event_2022_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2023 gate_event_2023_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2023
    ADD CONSTRAINT gate_event_2023_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2024 gate_event_2024_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2024
    ADD CONSTRAINT gate_event_2024_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2025 gate_event_2025_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2025
    ADD CONSTRAINT gate_event_2025_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_01 gate_event_2026_01_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_01
    ADD CONSTRAINT gate_event_2026_01_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_02 gate_event_2026_02_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_02
    ADD CONSTRAINT gate_event_2026_02_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_03 gate_event_2026_03_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_03
    ADD CONSTRAINT gate_event_2026_03_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_04 gate_event_2026_04_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_04
    ADD CONSTRAINT gate_event_2026_04_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_05 gate_event_2026_05_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_05
    ADD CONSTRAINT gate_event_2026_05_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_06 gate_event_2026_06_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_06
    ADD CONSTRAINT gate_event_2026_06_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_07 gate_event_2026_07_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_07
    ADD CONSTRAINT gate_event_2026_07_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_08 gate_event_2026_08_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_08
    ADD CONSTRAINT gate_event_2026_08_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_09 gate_event_2026_09_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_09
    ADD CONSTRAINT gate_event_2026_09_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_10 gate_event_2026_10_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_10
    ADD CONSTRAINT gate_event_2026_10_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: gate_event_2026_11 gate_event_2026_11_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.gate_event_2026_11
    ADD CONSTRAINT gate_event_2026_11_pkey PRIMARY KEY (eir_no, event_ts);


--
-- Name: reservation reservation_pkey; Type: CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.reservation
    ADD CONSTRAINT reservation_pkey PRIMARY KEY (reservation_id);


--
-- Name: damage_photo damage_photo_pkey; Type: CONSTRAINT; Schema: mnr; Owner: poolops_owner
--

ALTER TABLE ONLY mnr.damage_photo
    ADD CONSTRAINT damage_photo_pkey PRIMARY KEY (photo_id);


--
-- Name: repair_line repair_line_pkey; Type: CONSTRAINT; Schema: mnr; Owner: poolops_owner
--

ALTER TABLE ONLY mnr.repair_line
    ADD CONSTRAINT repair_line_pkey PRIMARY KEY (repair_id);


--
-- Name: work_order work_order_pkey; Type: CONSTRAINT; Schema: mnr; Owner: poolops_owner
--

ALTER TABLE ONLY mnr.work_order
    ADD CONSTRAINT work_order_pkey PRIMARY KEY (wo_id);


--
-- Name: equipment_hold equipment_hold_no_overlap; Type: CONSTRAINT; Schema: ops; Owner: poolops_owner
--

ALTER TABLE ONLY ops.equipment_hold
    ADD CONSTRAINT equipment_hold_no_overlap EXCLUDE USING gist (unit_no WITH =, hold_period WITH &&);


--
-- Name: equipment_hold equipment_hold_pkey; Type: CONSTRAINT; Schema: ops; Owner: poolops_owner
--

ALTER TABLE ONLY ops.equipment_hold
    ADD CONSTRAINT equipment_hold_pkey PRIMARY KEY (hold_id);


--
-- Name: equipment equipment_pkey; Type: CONSTRAINT; Schema: ops; Owner: poolops_owner
--

ALTER TABLE ONLY ops.equipment
    ADD CONSTRAINT equipment_pkey PRIMARY KEY (equip_id);


--
-- Name: job_registry job_registry_pkey; Type: CONSTRAINT; Schema: ops; Owner: poolops_owner
--

ALTER TABLE ONLY ops.job_registry
    ADD CONSTRAINT job_registry_pkey PRIMARY KEY (job_code);


--
-- Name: move_history move_history_pkey; Type: CONSTRAINT; Schema: ops; Owner: poolops_owner
--

ALTER TABLE ONLY ops.move_history
    ADD CONSTRAINT move_history_pkey PRIMARY KEY (move_id);


--
-- Name: charge_type charge_type_code_key; Type: CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.charge_type
    ADD CONSTRAINT charge_type_code_key UNIQUE (code);


--
-- Name: charge_type charge_type_pkey; Type: CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.charge_type
    ADD CONSTRAINT charge_type_pkey PRIMARY KEY (charge_type_id);


--
-- Name: customer_bank customer_bank_pkey; Type: CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.customer_bank
    ADD CONSTRAINT customer_bank_pkey PRIMARY KEY (customer_id);


--
-- Name: customer customer_pkey; Type: CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.customer
    ADD CONSTRAINT customer_pkey PRIMARY KEY (customer_id);


--
-- Name: holiday holiday_pkey; Type: CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.holiday
    ADD CONSTRAINT holiday_pkey PRIMARY KEY (holiday);


--
-- Name: location location_pkey; Type: CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.location
    ADD CONSTRAINT location_pkey PRIMARY KEY (location_id);


--
-- Name: rate_lookup_cache rate_lookup_cache_pkey; Type: CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.rate_lookup_cache
    ADD CONSTRAINT rate_lookup_cache_pkey PRIMARY KEY (customer_id, equip_type, as_of);


--
-- Name: rate rate_pkey; Type: CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.rate
    ADD CONSTRAINT rate_pkey PRIMARY KEY (rate_id);


--
-- Name: device_event device_event_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.device_event
    ADD CONSTRAINT device_event_pkey PRIMARY KEY (device_event_id);


--
-- Name: geofence_visit geofence_visit_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.geofence_visit
    ADD CONSTRAINT geofence_visit_pkey PRIMARY KEY (visit_id);


--
-- Name: ping ping_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.ping
    ADD CONSTRAINT ping_pkey PRIMARY KEY (device_sn, ping_ts);


--
-- Name: ping_2025q1 ping_2025q1_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.ping_2025q1
    ADD CONSTRAINT ping_2025q1_pkey PRIMARY KEY (device_sn, ping_ts);


--
-- Name: ping_2025q2 ping_2025q2_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.ping_2025q2
    ADD CONSTRAINT ping_2025q2_pkey PRIMARY KEY (device_sn, ping_ts);


--
-- Name: ping_2025q3 ping_2025q3_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.ping_2025q3
    ADD CONSTRAINT ping_2025q3_pkey PRIMARY KEY (device_sn, ping_ts);


--
-- Name: ping_2025q4 ping_2025q4_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.ping_2025q4
    ADD CONSTRAINT ping_2025q4_pkey PRIMARY KEY (device_sn, ping_ts);


--
-- Name: ping_2026q1 ping_2026q1_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.ping_2026q1
    ADD CONSTRAINT ping_2026q1_pkey PRIMARY KEY (device_sn, ping_ts);


--
-- Name: ping_2026q2 ping_2026q2_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.ping_2026q2
    ADD CONSTRAINT ping_2026q2_pkey PRIMARY KEY (device_sn, ping_ts);


--
-- Name: ping_2026q3 ping_2026q3_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.ping_2026q3
    ADD CONSTRAINT ping_2026q3_pkey PRIMARY KEY (device_sn, ping_ts);


--
-- Name: ping_2026q4 ping_2026q4_pkey; Type: CONSTRAINT; Schema: telem; Owner: poolops_owner
--

ALTER TABLE ONLY telem.ping_2026q4
    ADD CONSTRAINT ping_2026q4_pkey PRIMARY KEY (device_sn, ping_ts);


--
-- Name: ix_row_change_key; Type: INDEX; Schema: audit; Owner: poolops_owner
--

CREATE INDEX ix_row_change_key ON audit.row_change USING btree (row_key, changed_at);


--
-- Name: ix_row_change_tab; Type: INDEX; Schema: audit; Owner: poolops_owner
--

CREATE INDEX ix_row_change_tab ON audit.row_change USING btree (table_name, changed_at);


--
-- Name: ix_accrual_day_unbilled; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE INDEX ix_accrual_day_unbilled ON billing.accrual_day USING btree (customer_id, accrual_date) WHERE (invoice_id IS NULL);


--
-- Name: ix_accrual_day_unit; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE INDEX ix_accrual_day_unit ON billing.accrual_day USING btree (unit_no, accrual_date);


--
-- Name: ix_invoice_cust_date; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE INDEX ix_invoice_cust_date ON billing.invoice USING btree (customer_id, invoice_date);


--
-- Name: ix_invoice_line_charge; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE INDEX ix_invoice_line_charge ON billing.invoice_line USING btree (charge_type_id, charge_date);


--
-- Name: ix_invoice_line_invoice; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE INDEX ix_invoice_line_invoice ON billing.invoice_line USING btree (invoice_id);


--
-- Name: ix_invoice_line_tsv; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE INDEX ix_invoice_line_tsv ON billing.invoice_line USING gin (search_tsv);


--
-- Name: ix_invoice_line_unit; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE INDEX ix_invoice_line_unit ON billing.invoice_line USING btree (unit_no, charge_date);


--
-- Name: ix_invoice_po_lower; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE INDEX ix_invoice_po_lower ON billing.invoice USING btree (lower(po_ref));


--
-- Name: ux_accrual_day; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_accrual_day ON billing.accrual_day USING btree (equip_id, accrual_date, customer_id);


--
-- Name: ux_invoice_no; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_invoice_no ON billing.invoice USING btree (invoice_no);


--
-- Name: ux_mv_unit_days; Type: INDEX; Schema: billing; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_mv_unit_days ON billing.mv_unit_days USING btree (unit_no, month, customer_id);


--
-- Name: ix_ack_ctl; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE INDEX ix_ack_ctl ON edi.ack USING btree (control_no, partner_id);


--
-- Name: ix_ack_partner_ts; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE INDEX ix_ack_partner_ts ON edi.ack USING btree (partner_id, acked_at);


--
-- Name: ix_interchange_recv_ts; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE INDEX ix_interchange_recv_ts ON edi.interchange USING btree (received_at);


--
-- Name: ix_interchange_sha; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE INDEX ix_interchange_sha ON edi.interchange USING btree (file_sha);


--
-- Name: ix_interchange_units; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE INDEX ix_interchange_units ON edi.interchange USING gin (unit_list);


--
-- Name: ix_raw_segment_intchg; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE INDEX ix_raw_segment_intchg ON edi.raw_segment USING btree (interchange_id, seg_no);


--
-- Name: ix_raw_segment_ref; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE INDEX ix_raw_segment_ref ON edi.raw_segment USING btree (seg_tag, ref_val);


--
-- Name: ix_raw_segment_tag_day; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE INDEX ix_raw_segment_tag_day ON edi.raw_segment USING btree (seg_tag COLLATE "C", loaded_at);


--
-- Name: ux_interchange_ctl; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_interchange_ctl ON edi.interchange USING btree (sender_id, receiver_id, control_no, doc_type);


--
-- Name: ux_partner_isa; Type: INDEX; Schema: edi; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_partner_isa ON edi.partner USING btree (isa_id COLLATE "en_US");


--
-- Name: ix_gate_event_cust; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX ix_gate_event_cust ON ONLY gate.gate_event USING btree (customer_id, event_ts);


--
-- Name: gate_event_2022_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2022_customer_id_event_ts_idx ON gate.gate_event_2022 USING btree (customer_id, event_ts);


--
-- Name: ix_gate_event_driver; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX ix_gate_event_driver ON ONLY gate.gate_event USING btree (driver_id, event_ts);


--
-- Name: gate_event_2022_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2022_driver_id_event_ts_idx ON gate.gate_event_2022 USING btree (driver_id, event_ts);


--
-- Name: ix_gate_event_unit; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX ix_gate_event_unit ON ONLY gate.gate_event USING btree (unit_no, event_ts);


--
-- Name: gate_event_2022_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2022_unit_no_event_ts_idx ON gate.gate_event_2022 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2023_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2023_customer_id_event_ts_idx ON gate.gate_event_2023 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2023_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2023_driver_id_event_ts_idx ON gate.gate_event_2023 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2023_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2023_unit_no_event_ts_idx ON gate.gate_event_2023 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2024_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2024_customer_id_event_ts_idx ON gate.gate_event_2024 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2024_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2024_driver_id_event_ts_idx ON gate.gate_event_2024 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2024_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2024_unit_no_event_ts_idx ON gate.gate_event_2024 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2025_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2025_customer_id_event_ts_idx ON gate.gate_event_2025 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2025_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2025_driver_id_event_ts_idx ON gate.gate_event_2025 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2025_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2025_unit_no_event_ts_idx ON gate.gate_event_2025 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_01_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_01_customer_id_event_ts_idx ON gate.gate_event_2026_01 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_01_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_01_driver_id_event_ts_idx ON gate.gate_event_2026_01 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_01_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_01_unit_no_event_ts_idx ON gate.gate_event_2026_01 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_02_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_02_customer_id_event_ts_idx ON gate.gate_event_2026_02 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_02_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_02_driver_id_event_ts_idx ON gate.gate_event_2026_02 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_02_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_02_unit_no_event_ts_idx ON gate.gate_event_2026_02 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_03_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_03_customer_id_event_ts_idx ON gate.gate_event_2026_03 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_03_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_03_driver_id_event_ts_idx ON gate.gate_event_2026_03 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_03_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_03_unit_no_event_ts_idx ON gate.gate_event_2026_03 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_04_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_04_customer_id_event_ts_idx ON gate.gate_event_2026_04 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_04_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_04_driver_id_event_ts_idx ON gate.gate_event_2026_04 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_04_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_04_unit_no_event_ts_idx ON gate.gate_event_2026_04 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_05_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_05_customer_id_event_ts_idx ON gate.gate_event_2026_05 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_05_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_05_driver_id_event_ts_idx ON gate.gate_event_2026_05 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_05_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_05_unit_no_event_ts_idx ON gate.gate_event_2026_05 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_06_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_06_customer_id_event_ts_idx ON gate.gate_event_2026_06 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_06_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_06_driver_id_event_ts_idx ON gate.gate_event_2026_06 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_06_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_06_unit_no_event_ts_idx ON gate.gate_event_2026_06 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_07_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_07_customer_id_event_ts_idx ON gate.gate_event_2026_07 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_07_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_07_driver_id_event_ts_idx ON gate.gate_event_2026_07 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_07_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_07_unit_no_event_ts_idx ON gate.gate_event_2026_07 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_08_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_08_customer_id_event_ts_idx ON gate.gate_event_2026_08 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_08_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_08_driver_id_event_ts_idx ON gate.gate_event_2026_08 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_08_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_08_unit_no_event_ts_idx ON gate.gate_event_2026_08 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_09_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_09_customer_id_event_ts_idx ON gate.gate_event_2026_09 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_09_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_09_driver_id_event_ts_idx ON gate.gate_event_2026_09 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_09_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_09_unit_no_event_ts_idx ON gate.gate_event_2026_09 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_10_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_10_customer_id_event_ts_idx ON gate.gate_event_2026_10 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_10_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_10_driver_id_event_ts_idx ON gate.gate_event_2026_10 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_10_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_10_unit_no_event_ts_idx ON gate.gate_event_2026_10 USING btree (unit_no, event_ts);


--
-- Name: gate_event_2026_11_customer_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_11_customer_id_event_ts_idx ON gate.gate_event_2026_11 USING btree (customer_id, event_ts);


--
-- Name: gate_event_2026_11_driver_id_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_11_driver_id_event_ts_idx ON gate.gate_event_2026_11 USING btree (driver_id, event_ts);


--
-- Name: gate_event_2026_11_unit_no_event_ts_idx; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX gate_event_2026_11_unit_no_event_ts_idx ON gate.gate_event_2026_11 USING btree (unit_no, event_ts);


--
-- Name: ix_driver_carrier; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX ix_driver_carrier ON gate.driver USING btree (motor_carrier);


--
-- Name: ix_driver_name_trgm; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX ix_driver_name_trgm ON gate.driver USING gin (full_name public.gin_trgm_ops);


--
-- Name: ix_reservation_cust_exp; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX ix_reservation_cust_exp ON gate.reservation USING btree (customer_id, expires_at);


--
-- Name: ix_reservation_token; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE INDEX ix_reservation_token ON gate.reservation USING hash (access_token);


--
-- Name: ux_driver_lic; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_driver_lic ON gate.driver USING btree (lic_state, lic_no);


--
-- Name: ux_reservation_pickup; Type: INDEX; Schema: gate; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_reservation_pickup ON gate.reservation USING btree (pickup_no);


--
-- Name: ix_damage_photo_eir; Type: INDEX; Schema: mnr; Owner: poolops_owner
--

CREATE INDEX ix_damage_photo_eir ON mnr.damage_photo USING btree (eir_no);


--
-- Name: ix_damage_photo_wo; Type: INDEX; Schema: mnr; Owner: poolops_owner
--

CREATE INDEX ix_damage_photo_wo ON mnr.damage_photo USING btree (wo_id);


--
-- Name: ix_repair_line_job; Type: INDEX; Schema: mnr; Owner: poolops_owner
--

CREATE INDEX ix_repair_line_job ON mnr.repair_line USING btree (job_code, part_no, done_at);


--
-- Name: ix_repair_line_wo; Type: INDEX; Schema: mnr; Owner: poolops_owner
--

CREATE INDEX ix_repair_line_wo ON mnr.repair_line USING btree (wo_id);


--
-- Name: ix_work_order_equip_id; Type: INDEX; Schema: mnr; Owner: poolops_owner
--

CREATE INDEX ix_work_order_equip_id ON mnr.work_order USING btree (equip_id);


--
-- Name: ix_work_order_open; Type: INDEX; Schema: mnr; Owner: poolops_owner
--

CREATE INDEX ix_work_order_open ON mnr.work_order USING btree (location_id, opened_at) WHERE (status = 'OPEN'::text);


--
-- Name: ix_work_order_unit; Type: INDEX; Schema: mnr; Owner: poolops_owner
--

CREATE INDEX ix_work_order_unit ON mnr.work_order USING btree (unit_no, opened_at);


--
-- Name: ux_work_order_no; Type: INDEX; Schema: mnr; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_work_order_no ON mnr.work_order USING btree (wo_no);


--
-- Name: ix_equipment_attrs; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE INDEX ix_equipment_attrs ON ops.equipment USING gin (attrs);


--
-- Name: ix_equipment_device_sn; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE INDEX ix_equipment_device_sn ON ops.equipment USING btree (device_sn);


--
-- Name: ix_equipment_plate; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE INDEX ix_equipment_plate ON ops.equipment USING btree (plate_state, plate_no);


--
-- Name: ix_equipment_status; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE INDEX ix_equipment_status ON ops.equipment USING btree (status, last_location_id);


--
-- Name: ix_equipment_unit_norm; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE INDEX ix_equipment_unit_norm ON ops.equipment USING btree (ops.norm_unit((unit_no)::text));


--
-- Name: ix_move_history_cust_ts; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE INDEX ix_move_history_cust_ts ON ops.move_history USING btree (customer_id, move_ts);


--
-- Name: ix_move_history_loc_ts; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE INDEX ix_move_history_loc_ts ON ops.move_history USING btree (to_location_id, move_ts) INCLUDE (unit_no);


--
-- Name: ix_move_history_unit_pfx; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE INDEX ix_move_history_unit_pfx ON ops.move_history USING btree (unit_no varchar_pattern_ops);


--
-- Name: ux_equipment_unit_no; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_equipment_unit_no ON ops.equipment USING btree (unit_no);


--
-- Name: ux_equipment_vin; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_equipment_vin ON ops.equipment USING btree (vin);


--
-- Name: ux_move_history_unit_ts; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_move_history_unit_ts ON ops.move_history USING btree (unit_no, move_ts, kind);


--
-- Name: ux_unit_alias; Type: INDEX; Schema: ops; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_unit_alias ON ops.unit_alias USING btree (alias);


--
-- Name: ix_location_splc; Type: INDEX; Schema: ref; Owner: poolops_owner
--

CREATE INDEX ix_location_splc ON ref.location USING btree (splc);


--
-- Name: ux_customer_name; Type: INDEX; Schema: ref; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_customer_name ON ref.customer USING btree (name);


--
-- Name: ux_customer_scac; Type: INDEX; Schema: ref; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_customer_scac ON ref.customer USING btree (scac);


--
-- Name: ux_location_firms; Type: INDEX; Schema: ref; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_location_firms ON ref.location USING btree (firms_code);


--
-- Name: ux_rate_cust_type_eff; Type: INDEX; Schema: ref; Owner: poolops_owner
--

CREATE UNIQUE INDEX ux_rate_cust_type_eff ON ref.rate USING btree (customer_id, equip_type, lower(effective));


--
-- Name: ix_device_event_fault; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ix_device_event_fault ON telem.device_event USING btree (fault_code, event_ts);


--
-- Name: ix_device_event_sn_ts; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ix_device_event_sn_ts ON telem.device_event USING btree (device_sn, event_ts);


--
-- Name: ix_geofence_visit_loc; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ix_geofence_visit_loc ON telem.geofence_visit USING btree (location_id, enter_ts);


--
-- Name: ix_geofence_visit_unit; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ix_geofence_visit_unit ON telem.geofence_visit USING btree (unit_no, enter_ts);


--
-- Name: ix_ping_ts; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ix_ping_ts ON ONLY telem.ping USING brin (ping_ts);


--
-- Name: ping_2025q1_ping_ts_idx; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ping_2025q1_ping_ts_idx ON telem.ping_2025q1 USING brin (ping_ts);


--
-- Name: ping_2025q2_ping_ts_idx; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ping_2025q2_ping_ts_idx ON telem.ping_2025q2 USING brin (ping_ts);


--
-- Name: ping_2025q3_ping_ts_idx; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ping_2025q3_ping_ts_idx ON telem.ping_2025q3 USING brin (ping_ts);


--
-- Name: ping_2025q4_ping_ts_idx; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ping_2025q4_ping_ts_idx ON telem.ping_2025q4 USING brin (ping_ts);


--
-- Name: ping_2026q1_ping_ts_idx; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ping_2026q1_ping_ts_idx ON telem.ping_2026q1 USING brin (ping_ts);


--
-- Name: ping_2026q2_ping_ts_idx; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ping_2026q2_ping_ts_idx ON telem.ping_2026q2 USING brin (ping_ts);


--
-- Name: ping_2026q3_ping_ts_idx; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ping_2026q3_ping_ts_idx ON telem.ping_2026q3 USING brin (ping_ts);


--
-- Name: ping_2026q4_ping_ts_idx; Type: INDEX; Schema: telem; Owner: poolops_owner
--

CREATE INDEX ping_2026q4_ping_ts_idx ON telem.ping_2026q4 USING brin (ping_ts);


--
-- Name: gate_event_2022_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2022_customer_id_event_ts_idx;


--
-- Name: gate_event_2022_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2022_driver_id_event_ts_idx;


--
-- Name: gate_event_2022_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2022_pkey;


--
-- Name: gate_event_2022_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2022_unit_no_event_ts_idx;


--
-- Name: gate_event_2023_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2023_customer_id_event_ts_idx;


--
-- Name: gate_event_2023_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2023_driver_id_event_ts_idx;


--
-- Name: gate_event_2023_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2023_pkey;


--
-- Name: gate_event_2023_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2023_unit_no_event_ts_idx;


--
-- Name: gate_event_2024_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2024_customer_id_event_ts_idx;


--
-- Name: gate_event_2024_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2024_driver_id_event_ts_idx;


--
-- Name: gate_event_2024_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2024_pkey;


--
-- Name: gate_event_2024_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2024_unit_no_event_ts_idx;


--
-- Name: gate_event_2025_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2025_customer_id_event_ts_idx;


--
-- Name: gate_event_2025_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2025_driver_id_event_ts_idx;


--
-- Name: gate_event_2025_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2025_pkey;


--
-- Name: gate_event_2025_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2025_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_01_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_01_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_01_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_01_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_01_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_01_pkey;


--
-- Name: gate_event_2026_01_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_01_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_02_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_02_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_02_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_02_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_02_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_02_pkey;


--
-- Name: gate_event_2026_02_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_02_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_03_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_03_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_03_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_03_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_03_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_03_pkey;


--
-- Name: gate_event_2026_03_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_03_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_04_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_04_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_04_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_04_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_04_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_04_pkey;


--
-- Name: gate_event_2026_04_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_04_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_05_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_05_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_05_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_05_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_05_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_05_pkey;


--
-- Name: gate_event_2026_05_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_05_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_06_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_06_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_06_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_06_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_06_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_06_pkey;


--
-- Name: gate_event_2026_06_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_06_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_07_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_07_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_07_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_07_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_07_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_07_pkey;


--
-- Name: gate_event_2026_07_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_07_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_08_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_08_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_08_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_08_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_08_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_08_pkey;


--
-- Name: gate_event_2026_08_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_08_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_09_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_09_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_09_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_09_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_09_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_09_pkey;


--
-- Name: gate_event_2026_09_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_09_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_10_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_10_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_10_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_10_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_10_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_10_pkey;


--
-- Name: gate_event_2026_10_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_10_unit_no_event_ts_idx;


--
-- Name: gate_event_2026_11_customer_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_cust ATTACH PARTITION gate.gate_event_2026_11_customer_id_event_ts_idx;


--
-- Name: gate_event_2026_11_driver_id_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_driver ATTACH PARTITION gate.gate_event_2026_11_driver_id_event_ts_idx;


--
-- Name: gate_event_2026_11_pkey; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.gate_event_pkey ATTACH PARTITION gate.gate_event_2026_11_pkey;


--
-- Name: gate_event_2026_11_unit_no_event_ts_idx; Type: INDEX ATTACH; Schema: gate; Owner: poolops_owner
--

ALTER INDEX gate.ix_gate_event_unit ATTACH PARTITION gate.gate_event_2026_11_unit_no_event_ts_idx;


--
-- Name: ping_2025q1_ping_ts_idx; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ix_ping_ts ATTACH PARTITION telem.ping_2025q1_ping_ts_idx;


--
-- Name: ping_2025q1_pkey; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ping_pkey ATTACH PARTITION telem.ping_2025q1_pkey;


--
-- Name: ping_2025q2_ping_ts_idx; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ix_ping_ts ATTACH PARTITION telem.ping_2025q2_ping_ts_idx;


--
-- Name: ping_2025q2_pkey; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ping_pkey ATTACH PARTITION telem.ping_2025q2_pkey;


--
-- Name: ping_2025q3_ping_ts_idx; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ix_ping_ts ATTACH PARTITION telem.ping_2025q3_ping_ts_idx;


--
-- Name: ping_2025q3_pkey; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ping_pkey ATTACH PARTITION telem.ping_2025q3_pkey;


--
-- Name: ping_2025q4_ping_ts_idx; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ix_ping_ts ATTACH PARTITION telem.ping_2025q4_ping_ts_idx;


--
-- Name: ping_2025q4_pkey; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ping_pkey ATTACH PARTITION telem.ping_2025q4_pkey;


--
-- Name: ping_2026q1_ping_ts_idx; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ix_ping_ts ATTACH PARTITION telem.ping_2026q1_ping_ts_idx;


--
-- Name: ping_2026q1_pkey; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ping_pkey ATTACH PARTITION telem.ping_2026q1_pkey;


--
-- Name: ping_2026q2_ping_ts_idx; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ix_ping_ts ATTACH PARTITION telem.ping_2026q2_ping_ts_idx;


--
-- Name: ping_2026q2_pkey; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ping_pkey ATTACH PARTITION telem.ping_2026q2_pkey;


--
-- Name: ping_2026q3_ping_ts_idx; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ix_ping_ts ATTACH PARTITION telem.ping_2026q3_ping_ts_idx;


--
-- Name: ping_2026q3_pkey; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ping_pkey ATTACH PARTITION telem.ping_2026q3_pkey;


--
-- Name: ping_2026q4_ping_ts_idx; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ix_ping_ts ATTACH PARTITION telem.ping_2026q4_ping_ts_idx;


--
-- Name: ping_2026q4_pkey; Type: INDEX ATTACH; Schema: telem; Owner: poolops_owner
--

ALTER INDEX telem.ping_pkey ATTACH PARTITION telem.ping_2026q4_pkey;


--
-- Name: invoice t_audit; Type: TRIGGER; Schema: billing; Owner: poolops_owner
--

CREATE TRIGGER t_audit AFTER DELETE OR UPDATE ON billing.invoice FOR EACH ROW EXECUTE FUNCTION audit.log_row('invoice_id');


--
-- Name: reservation t_audit; Type: TRIGGER; Schema: gate; Owner: poolops_owner
--

CREATE TRIGGER t_audit AFTER DELETE OR UPDATE ON gate.reservation FOR EACH ROW EXECUTE FUNCTION audit.log_row('reservation_id');


--
-- Name: gate_event t_gate_event_lane; Type: TRIGGER; Schema: gate; Owner: poolops_owner
--

CREATE TRIGGER t_gate_event_lane AFTER INSERT ON gate.gate_event FOR EACH ROW EXECUTE FUNCTION gate.touch_lane();


--
-- Name: gate_event t_gate_event_move; Type: TRIGGER; Schema: gate; Owner: poolops_owner
--

CREATE TRIGGER t_gate_event_move AFTER INSERT ON gate.gate_event FOR EACH ROW EXECUTE FUNCTION gate.log_move();


--
-- Name: damage_photo t_damage_photo_lo; Type: TRIGGER; Schema: mnr; Owner: poolops_owner
--

CREATE TRIGGER t_damage_photo_lo BEFORE DELETE OR UPDATE ON mnr.damage_photo FOR EACH ROW EXECUTE FUNCTION public.lo_manage('image');


--
-- Name: rate t_audit; Type: TRIGGER; Schema: ref; Owner: poolops_owner
--

CREATE TRIGGER t_audit AFTER DELETE OR UPDATE ON ref.rate FOR EACH ROW EXECUTE FUNCTION audit.log_row('rate_id');


--
-- Name: dispute dispute_invoice_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: poolops_owner
--

ALTER TABLE ONLY billing.dispute
    ADD CONSTRAINT dispute_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id);


--
-- Name: invoice invoice_customer_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: poolops_owner
--

ALTER TABLE ONLY billing.invoice
    ADD CONSTRAINT invoice_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES ref.customer(customer_id);


--
-- Name: invoice_line invoice_line_charge_type_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: poolops_owner
--

ALTER TABLE ONLY billing.invoice_line
    ADD CONSTRAINT invoice_line_charge_type_id_fkey FOREIGN KEY (charge_type_id) REFERENCES ref.charge_type(charge_type_id);


--
-- Name: invoice_line invoice_line_invoice_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: poolops_owner
--

ALTER TABLE ONLY billing.invoice_line
    ADD CONSTRAINT invoice_line_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id);


--
-- Name: ack ack_partner_id_fkey; Type: FK CONSTRAINT; Schema: edi; Owner: poolops_owner
--

ALTER TABLE ONLY edi.ack
    ADD CONSTRAINT ack_partner_id_fkey FOREIGN KEY (partner_id) REFERENCES edi.partner(partner_id);


--
-- Name: reservation reservation_customer_id_fkey; Type: FK CONSTRAINT; Schema: gate; Owner: poolops_owner
--

ALTER TABLE ONLY gate.reservation
    ADD CONSTRAINT reservation_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES ref.customer(customer_id);


--
-- Name: damage_photo damage_photo_wo_id_fkey; Type: FK CONSTRAINT; Schema: mnr; Owner: poolops_owner
--

ALTER TABLE ONLY mnr.damage_photo
    ADD CONSTRAINT damage_photo_wo_id_fkey FOREIGN KEY (wo_id) REFERENCES mnr.work_order(wo_id);


--
-- Name: repair_line repair_line_wo_id_fkey; Type: FK CONSTRAINT; Schema: mnr; Owner: poolops_owner
--

ALTER TABLE ONLY mnr.repair_line
    ADD CONSTRAINT repair_line_wo_id_fkey FOREIGN KEY (wo_id) REFERENCES mnr.work_order(wo_id);


--
-- Name: work_order work_order_equip_id_fkey; Type: FK CONSTRAINT; Schema: mnr; Owner: poolops_owner
--

ALTER TABLE ONLY mnr.work_order
    ADD CONSTRAINT work_order_equip_id_fkey FOREIGN KEY (equip_id) REFERENCES ops.equipment(equip_id);


--
-- Name: equipment equipment_last_location_id_fkey; Type: FK CONSTRAINT; Schema: ops; Owner: poolops_owner
--

ALTER TABLE ONLY ops.equipment
    ADD CONSTRAINT equipment_last_location_id_fkey FOREIGN KEY (last_location_id) REFERENCES ref.location(location_id);


--
-- Name: customer_bank customer_bank_customer_id_fkey; Type: FK CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.customer_bank
    ADD CONSTRAINT customer_bank_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES ref.customer(customer_id);


--
-- Name: rate rate_customer_id_fkey; Type: FK CONSTRAINT; Schema: ref; Owner: poolops_owner
--

ALTER TABLE ONLY ref.rate
    ADD CONSTRAINT rate_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES ref.customer(customer_id);


--
-- Name: SCHEMA audit; Type: ACL; Schema: -; Owner: poolops_owner
--

GRANT USAGE ON SCHEMA audit TO yardline_app;
GRANT USAGE ON SCHEMA audit TO rpt_ro;
GRANT USAGE ON SCHEMA audit TO billing_batch;
GRANT USAGE ON SCHEMA audit TO edi_loader;


--
-- Name: SCHEMA billing; Type: ACL; Schema: -; Owner: poolops_owner
--

GRANT USAGE ON SCHEMA billing TO yardline_app;
GRANT USAGE ON SCHEMA billing TO rpt_ro;
GRANT USAGE ON SCHEMA billing TO billing_batch;
GRANT USAGE ON SCHEMA billing TO edi_loader;


--
-- Name: SCHEMA edi; Type: ACL; Schema: -; Owner: poolops_owner
--

GRANT USAGE ON SCHEMA edi TO yardline_app;
GRANT USAGE ON SCHEMA edi TO rpt_ro;
GRANT USAGE ON SCHEMA edi TO billing_batch;
GRANT USAGE ON SCHEMA edi TO edi_loader;


--
-- Name: SCHEMA gate; Type: ACL; Schema: -; Owner: poolops_owner
--

GRANT USAGE ON SCHEMA gate TO yardline_app;
GRANT USAGE ON SCHEMA gate TO rpt_ro;
GRANT USAGE ON SCHEMA gate TO billing_batch;
GRANT USAGE ON SCHEMA gate TO edi_loader;


--
-- Name: SCHEMA mnr; Type: ACL; Schema: -; Owner: poolops_owner
--

GRANT USAGE ON SCHEMA mnr TO yardline_app;
GRANT USAGE ON SCHEMA mnr TO rpt_ro;
GRANT USAGE ON SCHEMA mnr TO billing_batch;
GRANT USAGE ON SCHEMA mnr TO edi_loader;


--
-- Name: SCHEMA ops; Type: ACL; Schema: -; Owner: poolops_owner
--

GRANT USAGE ON SCHEMA ops TO yardline_app;
GRANT USAGE ON SCHEMA ops TO rpt_ro;
GRANT USAGE ON SCHEMA ops TO billing_batch;
GRANT USAGE ON SCHEMA ops TO edi_loader;


--
-- Name: SCHEMA ref; Type: ACL; Schema: -; Owner: poolops_owner
--

GRANT USAGE ON SCHEMA ref TO yardline_app;
GRANT USAGE ON SCHEMA ref TO rpt_ro;
GRANT USAGE ON SCHEMA ref TO billing_batch;
GRANT USAGE ON SCHEMA ref TO edi_loader;


--
-- Name: SCHEMA telem; Type: ACL; Schema: -; Owner: poolops_owner
--

GRANT USAGE ON SCHEMA telem TO yardline_app;
GRANT USAGE ON SCHEMA telem TO rpt_ro;
GRANT USAGE ON SCHEMA telem TO billing_batch;
GRANT USAGE ON SCHEMA telem TO edi_loader;


--
-- Name: FUNCTION get_bank_acct(p_customer integer); Type: ACL; Schema: billing; Owner: poolops_owner
--

REVOKE ALL ON FUNCTION billing.get_bank_acct(p_customer integer) FROM PUBLIC;
GRANT ALL ON FUNCTION billing.get_bank_acct(p_customer integer) TO billing_batch;


--
-- Name: TABLE interchange; Type: ACL; Schema: edi; Owner: poolops_owner
--

GRANT SELECT ON TABLE edi.interchange TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE edi.interchange TO yardline_app;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE edi.interchange TO edi_loader;


--
-- Name: TABLE equipment; Type: ACL; Schema: ops; Owner: poolops_owner
--

GRANT SELECT ON TABLE ops.equipment TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ops.equipment TO yardline_app;


--
-- Name: TABLE privilege_snapshot; Type: ACL; Schema: audit; Owner: poolops_owner
--

GRANT SELECT ON TABLE audit.privilege_snapshot TO rpt_ro;


--
-- Name: SEQUENCE privilege_snapshot_snap_id_seq; Type: ACL; Schema: audit; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE audit.privilege_snapshot_snap_id_seq TO yardline_app;


--
-- Name: TABLE row_change; Type: ACL; Schema: audit; Owner: poolops_owner
--

GRANT SELECT ON TABLE audit.row_change TO rpt_ro;


--
-- Name: SEQUENCE row_change_change_id_seq; Type: ACL; Schema: audit; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE audit.row_change_change_id_seq TO yardline_app;


--
-- Name: TABLE accrual_day; Type: ACL; Schema: billing; Owner: poolops_owner
--

GRANT SELECT ON TABLE billing.accrual_day TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE billing.accrual_day TO yardline_app;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.accrual_day TO billing_batch;


--
-- Name: TABLE dispute; Type: ACL; Schema: billing; Owner: poolops_owner
--

GRANT SELECT ON TABLE billing.dispute TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE billing.dispute TO yardline_app;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.dispute TO billing_batch;


--
-- Name: SEQUENCE dispute_dispute_id_seq; Type: ACL; Schema: billing; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE billing.dispute_dispute_id_seq TO yardline_app;


--
-- Name: TABLE invoice; Type: ACL; Schema: billing; Owner: poolops_owner
--

GRANT SELECT ON TABLE billing.invoice TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE billing.invoice TO yardline_app;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.invoice TO billing_batch;


--
-- Name: SEQUENCE invoice_invoice_id_seq; Type: ACL; Schema: billing; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE billing.invoice_invoice_id_seq TO yardline_app;


--
-- Name: TABLE invoice_line; Type: ACL; Schema: billing; Owner: poolops_owner
--

GRANT SELECT ON TABLE billing.invoice_line TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE billing.invoice_line TO yardline_app;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.invoice_line TO billing_batch;


--
-- Name: SEQUENCE invoice_line_line_id_seq; Type: ACL; Schema: billing; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE billing.invoice_line_line_id_seq TO yardline_app;


--
-- Name: TABLE mv_unit_days; Type: ACL; Schema: billing; Owner: poolops_owner
--

GRANT SELECT ON TABLE billing.mv_unit_days TO rpt_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.mv_unit_days TO billing_batch;


--
-- Name: TABLE v_unbilled; Type: ACL; Schema: billing; Owner: poolops_owner
--

GRANT SELECT ON TABLE billing.v_unbilled TO rpt_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.v_unbilled TO billing_batch;


--
-- Name: TABLE ack; Type: ACL; Schema: edi; Owner: poolops_owner
--

GRANT SELECT ON TABLE edi.ack TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE edi.ack TO yardline_app;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE edi.ack TO edi_loader;


--
-- Name: SEQUENCE ack_ack_id_seq; Type: ACL; Schema: edi; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE edi.ack_ack_id_seq TO yardline_app;


--
-- Name: SEQUENCE interchange_interchange_id_seq; Type: ACL; Schema: edi; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE edi.interchange_interchange_id_seq TO yardline_app;


--
-- Name: TABLE partner; Type: ACL; Schema: edi; Owner: poolops_owner
--

GRANT SELECT ON TABLE edi.partner TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE edi.partner TO yardline_app;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE edi.partner TO edi_loader;


--
-- Name: TABLE raw_segment; Type: ACL; Schema: edi; Owner: poolops_owner
--

GRANT SELECT ON TABLE edi.raw_segment TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE edi.raw_segment TO yardline_app;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE edi.raw_segment TO edi_loader;


--
-- Name: TABLE driver; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.driver TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.driver TO yardline_app;


--
-- Name: SEQUENCE driver_driver_id_seq; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE gate.driver_driver_id_seq TO yardline_app;


--
-- Name: SEQUENCE eir_no_seq; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE gate.eir_no_seq TO yardline_app;


--
-- Name: SEQUENCE gate_event_id_seq; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE gate.gate_event_id_seq TO yardline_app;


--
-- Name: TABLE gate_event; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event TO yardline_app;


--
-- Name: TABLE gate_event_2022; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2022 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2022 TO yardline_app;


--
-- Name: TABLE gate_event_2023; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2023 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2023 TO yardline_app;


--
-- Name: TABLE gate_event_2024; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2024 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2024 TO yardline_app;


--
-- Name: TABLE gate_event_2025; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2025 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2025 TO yardline_app;


--
-- Name: TABLE gate_event_2026_01; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_01 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_01 TO yardline_app;


--
-- Name: TABLE gate_event_2026_02; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_02 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_02 TO yardline_app;


--
-- Name: TABLE gate_event_2026_03; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_03 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_03 TO yardline_app;


--
-- Name: TABLE gate_event_2026_04; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_04 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_04 TO yardline_app;


--
-- Name: TABLE gate_event_2026_05; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_05 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_05 TO yardline_app;


--
-- Name: TABLE gate_event_2026_06; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_06 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_06 TO yardline_app;


--
-- Name: TABLE gate_event_2026_07; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_07 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_07 TO yardline_app;


--
-- Name: TABLE gate_event_2026_08; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_08 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_08 TO yardline_app;


--
-- Name: TABLE gate_event_2026_09; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_09 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_09 TO yardline_app;


--
-- Name: TABLE gate_event_2026_10; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_10 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_10 TO yardline_app;


--
-- Name: TABLE gate_event_2026_11; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.gate_event_2026_11 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.gate_event_2026_11 TO yardline_app;


--
-- Name: TABLE lane_status; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.lane_status TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.lane_status TO yardline_app;


--
-- Name: TABLE reservation; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.reservation TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE gate.reservation TO yardline_app;


--
-- Name: TABLE location; Type: ACL; Schema: ref; Owner: poolops_owner
--

GRANT SELECT ON TABLE ref.location TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.location TO yardline_app;


--
-- Name: TABLE v_lane_board; Type: ACL; Schema: gate; Owner: poolops_owner
--

GRANT SELECT ON TABLE gate.v_lane_board TO rpt_ro;


--
-- Name: TABLE damage_photo; Type: ACL; Schema: mnr; Owner: poolops_owner
--

GRANT SELECT ON TABLE mnr.damage_photo TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE mnr.damage_photo TO yardline_app;


--
-- Name: SEQUENCE damage_photo_photo_id_seq; Type: ACL; Schema: mnr; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE mnr.damage_photo_photo_id_seq TO yardline_app;


--
-- Name: TABLE repair_line; Type: ACL; Schema: mnr; Owner: poolops_owner
--

GRANT SELECT ON TABLE mnr.repair_line TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE mnr.repair_line TO yardline_app;


--
-- Name: SEQUENCE repair_line_repair_id_seq; Type: ACL; Schema: mnr; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE mnr.repair_line_repair_id_seq TO yardline_app;


--
-- Name: TABLE work_order; Type: ACL; Schema: mnr; Owner: poolops_owner
--

GRANT SELECT ON TABLE mnr.work_order TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE mnr.work_order TO yardline_app;


--
-- Name: SEQUENCE work_order_wo_id_seq; Type: ACL; Schema: mnr; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE mnr.work_order_wo_id_seq TO yardline_app;


--
-- Name: SEQUENCE equipment_equip_id_seq; Type: ACL; Schema: ops; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE ops.equipment_equip_id_seq TO yardline_app;


--
-- Name: TABLE equipment_hold; Type: ACL; Schema: ops; Owner: poolops_owner
--

GRANT SELECT ON TABLE ops.equipment_hold TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ops.equipment_hold TO yardline_app;


--
-- Name: SEQUENCE equipment_hold_hold_id_seq; Type: ACL; Schema: ops; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE ops.equipment_hold_hold_id_seq TO yardline_app;


--
-- Name: TABLE job_registry; Type: ACL; Schema: ops; Owner: poolops_owner
--

GRANT SELECT ON TABLE ops.job_registry TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ops.job_registry TO yardline_app;


--
-- Name: TABLE move_history; Type: ACL; Schema: ops; Owner: poolops_owner
--

GRANT SELECT ON TABLE ops.move_history TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ops.move_history TO yardline_app;


--
-- Name: SEQUENCE move_history_move_id_seq; Type: ACL; Schema: ops; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE ops.move_history_move_id_seq TO yardline_app;


--
-- Name: TABLE unit_alias; Type: ACL; Schema: ops; Owner: poolops_owner
--

GRANT SELECT ON TABLE ops.unit_alias TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ops.unit_alias TO yardline_app;


--
-- Name: TABLE v_on_hold; Type: ACL; Schema: ops; Owner: poolops_owner
--

GRANT SELECT ON TABLE ops.v_on_hold TO rpt_ro;


--
-- Name: TABLE charge_type; Type: ACL; Schema: ref; Owner: poolops_owner
--

GRANT SELECT ON TABLE ref.charge_type TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.charge_type TO yardline_app;


--
-- Name: TABLE customer; Type: ACL; Schema: ref; Owner: poolops_owner
--

GRANT SELECT ON TABLE ref.customer TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.customer TO yardline_app;


--
-- Name: TABLE customer_bank; Type: ACL; Schema: ref; Owner: poolops_owner
--

GRANT SELECT ON TABLE ref.customer_bank TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.customer_bank TO yardline_app;


--
-- Name: SEQUENCE customer_customer_id_seq; Type: ACL; Schema: ref; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE ref.customer_customer_id_seq TO yardline_app;


--
-- Name: TABLE holiday; Type: ACL; Schema: ref; Owner: poolops_owner
--

GRANT SELECT ON TABLE ref.holiday TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.holiday TO yardline_app;


--
-- Name: TABLE rate; Type: ACL; Schema: ref; Owner: poolops_owner
--

GRANT SELECT ON TABLE ref.rate TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.rate TO yardline_app;


--
-- Name: TABLE rate_lookup_cache; Type: ACL; Schema: ref; Owner: poolops_owner
--

GRANT SELECT ON TABLE ref.rate_lookup_cache TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.rate_lookup_cache TO yardline_app;


--
-- Name: SEQUENCE rate_rate_id_seq; Type: ACL; Schema: ref; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE ref.rate_rate_id_seq TO yardline_app;


--
-- Name: TABLE device_event; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.device_event TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.device_event TO yardline_app;


--
-- Name: SEQUENCE device_event_device_event_id_seq; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE telem.device_event_device_event_id_seq TO yardline_app;


--
-- Name: TABLE geofence_visit; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.geofence_visit TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.geofence_visit TO yardline_app;


--
-- Name: SEQUENCE geofence_visit_visit_id_seq; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT USAGE ON SEQUENCE telem.geofence_visit_visit_id_seq TO yardline_app;


--
-- Name: TABLE ping; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.ping TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.ping TO yardline_app;


--
-- Name: TABLE ping_2025q1; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.ping_2025q1 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.ping_2025q1 TO yardline_app;


--
-- Name: TABLE ping_2025q2; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.ping_2025q2 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.ping_2025q2 TO yardline_app;


--
-- Name: TABLE ping_2025q3; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.ping_2025q3 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.ping_2025q3 TO yardline_app;


--
-- Name: TABLE ping_2025q4; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.ping_2025q4 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.ping_2025q4 TO yardline_app;


--
-- Name: TABLE ping_2026q1; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.ping_2026q1 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.ping_2026q1 TO yardline_app;


--
-- Name: TABLE ping_2026q2; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.ping_2026q2 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.ping_2026q2 TO yardline_app;


--
-- Name: TABLE ping_2026q3; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.ping_2026q3 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.ping_2026q3 TO yardline_app;


--
-- Name: TABLE ping_2026q4; Type: ACL; Schema: telem; Owner: poolops_owner
--

GRANT SELECT ON TABLE telem.ping_2026q4 TO rpt_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE telem.ping_2026q4 TO yardline_app;


--
-- PostgreSQL database dump complete
--

